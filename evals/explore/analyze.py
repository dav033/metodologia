#!/usr/bin/env python3
"""REQ-033 causal analysis of exploration cost — no model calls, only the saved stream-json files.

Per run (observed = read from usage fields; derived = arithmetic on observed values; estimated = chars/4):
  calls              API calls (unique assistant message ids)                                   observed
  fixed_ctx          context of the 1st call = system prompt + tool definitions + instructions  observed
                     + task prompt (nothing explored yet)
  peak_ctx           largest single-call context (≈ context-window occupancy at the end)        observed
  cum_input          Σ per-call context (input + cache read + cache write): what is processed   observed
  output / thinking  output tokens / of which thinking                                          observed
  cache_read/_write  split of cum_input                                                          observed
  growth             peak_ctx − fixed_ctx: what exploration added to the window                 derived
  step_tokens[tool]  per step, ctx(k+1) − ctx(k) − output(k), attributed to the tools of call k derived
  result_chars[tool] raw tool-result characters                                                  observed
  dup_calls          tool calls whose (name, input) repeats an earlier call in the same run      observed
  full_reads         Read calls without offset/limit                                             observed

  python evals/explore/analyze.py [results_dir]   → analysis.json + analysis.md next to results.jsonl
"""
from __future__ import annotations

import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "results" / "explore-REQ-033"


def ctx(u: dict) -> int:
    return int(u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0))


def run_metrics(stream: Path) -> dict:
    calls, order, tools_of = {}, [], defaultdict(list)
    results, seen_inputs = {}, Counter()
    m = {"result_chars": Counter(), "tool_calls": Counter(), "dup_calls": 0, "full_reads": 0, "init_tools": 0,
         "mcp_tools": 0, "biggest": []}
    pending: dict[str, tuple[str, str]] = {}
    for line in stream.read_text().splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        t = e.get("type")
        if t == "system" and e.get("subtype") == "init":
            m["init_tools"] = len(e.get("tools", []))
            m["mcp_tools"] = sum(1 for x in e.get("tools", []) if x.startswith("mcp__"))
        elif t == "assistant":
            msg = e["message"]
            if msg["id"] not in calls:
                calls[msg["id"]] = msg.get("usage") or {}
                order.append(msg["id"])
            for c in msg.get("content") or []:
                if c.get("type") == "tool_use":
                    name, inp = c.get("name", ""), json.dumps(c.get("input") or {}, sort_keys=True)
                    tools_of[msg["id"]].append(name)
                    m["tool_calls"][name] += 1
                    key = (name, inp)
                    m["dup_calls"] += seen_inputs[key] > 0
                    seen_inputs[key] += 1
                    if name == "Read" and not {"offset", "limit"} & set(c.get("input") or {}):
                        m["full_reads"] += 1
                    pending[c["id"]] = (name, inp[:160])
        elif t == "user":
            content = e["message"]["content"]
            for c in content if isinstance(content, list) else []:
                if c.get("type") == "tool_result":
                    body = c.get("content")
                    size = len(body if isinstance(body, str) else json.dumps(body, ensure_ascii=False))
                    name, inp = pending.get(c.get("tool_use_id"), ("?", ""))
                    m["result_chars"][name] += size
                    results[c.get("tool_use_id")] = size
                    m["biggest"].append((size, name, inp))
        elif t == "result":
            u = e.get("usage") or {}
            m.update(output=u.get("output_tokens", 0),
                     thinking=(u.get("output_tokens_details") or {}).get("thinking_tokens", 0),
                     cache_read=u.get("cache_read_input_tokens", 0), cache_write=u.get("cache_creation_input_tokens", 0),
                     cost=e.get("total_cost_usd", 0), duration_s=round(e.get("duration_ms", 0) / 1000, 1),
                     api_s=round(e.get("duration_api_ms", 0) / 1000, 1))
    seq = [calls[i] for i in order]
    m["calls"] = len(seq)
    m["fixed_ctx"] = ctx(seq[0]) if seq else 0
    m["peak_ctx"] = max((ctx(u) for u in seq), default=0)
    m["cum_input"] = sum(ctx(u) for u in seq)
    m["growth"] = m["peak_ctx"] - m["fixed_ctx"]
    m["step_tokens"] = Counter()
    for k in range(len(seq) - 1):
        added = ctx(seq[k + 1]) - ctx(seq[k]) - int(seq[k].get("output_tokens", 0))
        names = tools_of[order[k]] or ["(text)"]
        for name in names:
            m["step_tokens"][name] += added / len(names)
    m["biggest"] = sorted(m["biggest"], reverse=True)[:3]
    return m


def tool_family(name: str) -> str:
    return "mcp" if name.startswith("mcp__") else name


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    rows = [json.loads(x) for x in (out / "results.jsonl").read_text().splitlines() if x.strip()]
    for r in rows:
        r["m"] = run_metrics(out / "streams" / f"{r['cell']}.jsonl")
    med = statistics.median
    groups = defaultdict(list)
    for r in rows:
        groups[(r["model"], r["variant"])].append(r)
    lines = ["## Per model × variant (medians over n runs; tokens observed unless noted)", "",
             ("| model | variant | n | calls | fixed ctx | peak ctx | growth | cum input | output | thinking | "
             "result chars | dup calls | full reads | api s | cost |"), "|" + "---|" * 15]
    for (model, variant), rs in sorted(groups.items()):
        g = [r["m"] for r in rs]
        lines.append(f"| {model} | {variant} | {len(rs)} | {med(x['calls'] for x in g):.0f} | "
                     f"{med(x['fixed_ctx'] for x in g):,.0f} | {med(x['peak_ctx'] for x in g):,.0f} | "
                     f"{med(x['growth'] for x in g):,.0f} | {med(x['cum_input'] for x in g):,.0f} | "
                     f"{med(x['output'] for x in g):,.0f} | {med(x['thinking'] for x in g):,.0f} | "
                     f"{med(sum(x['result_chars'].values()) for x in g):,.0f} | {sum(x['dup_calls'] for x in g)} | "
                     f"{sum(x['full_reads'] for x in g)} | {med(x['api_s'] for x in g):.0f} | "
                     f"{sum(x['cost'] for x in g):.2f} |")
    # Decompose the cum_input increase of each variant vs A, paired by (model, case, run).
    lines += ["", "## Where the extra cumulative input comes from (paired runs, vs A of the same model/task/run)", "",
              ("incorporation = (fixed_ctx_variant − fixed_ctx_A) × calls_variant  (paying the tool definitions on "
              "every call); usage = the rest (different exploration path, results, extra calls). Derived."), "",
              "| model | variant | pairs | Δ cum input (median) | incorporation | usage | Δ calls | Δ fixed ctx |",
              "|---|---|---|---|---|---|---|---|"]
    base = {(r["model"], r["case"], r["run"]): r["m"] for r in rows if r["variant"] == "A-builtin"}
    for (model, variant), rs in sorted(groups.items()):
        if variant == "A-builtin":
            continue
        d = []
        for r in rs:
            a = base.get((r["model"], r["case"], r["run"]))
            if not a:
                continue
            m = r["m"]
            inc = (m["fixed_ctx"] - a["fixed_ctx"]) * m["calls"]
            d.append((m["cum_input"] - a["cum_input"], inc, m["cum_input"] - a["cum_input"] - inc,
                      m["calls"] - a["calls"], m["fixed_ctx"] - a["fixed_ctx"]))
        if d:
            lines.append(f"| {model} | {variant} | {len(d)} | {med(x[0] for x in d):+,.0f} | {med(x[1] for x in d):+,.0f} "
                         f"| {med(x[2] for x in d):+,.0f} | {med(x[3] for x in d):+.0f} | {med(x[4] for x in d):+,.0f} |")
    # Which tools add the context growth.
    lines += ["", "## Context added per tool family (derived step tokens, Σ over runs ÷ runs)", "",
              "| model | variant | " + "Bash | Read | Grep | Glob | mcp | ToolSearch | (text)" + " |",
              "|---|---|" + "---|" * 7]
    for (model, variant), rs in sorted(groups.items()):
        fam = Counter()
        for r in rs:
            for name, v in r["m"]["step_tokens"].items():
                fam[tool_family(name)] += v
        lines.append(f"| {model} | {variant} | " + " | ".join(
            f"{fam[k] / len(rs):,.0f}" for k in ["Bash", "Read", "Grep", "Glob", "mcp", "ToolSearch", "(text)"]) + " |")
    lines += ["", "## Largest single tool results (chars, observed)", ""]
    big = sorted(((b, r["cell"]) for r in rows for b in r["m"]["biggest"]), reverse=True)[:12]
    lines += [f"- {size:,} chars · {name} · {cell} · `{inp[:110]}`" for (size, name, inp), cell in big]
    (out / "analysis.md").write_text("\n".join(lines) + "\n")
    (out / "analysis.json").write_text(json.dumps(
        [{"cell": r["cell"], **{k: (dict(v) if isinstance(v, Counter) else v) for k, v in r["m"].items()}} for r in rows],
        ensure_ascii=False, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
