#!/usr/bin/env python3
"""REQ-033 — exploration benchmark: built-in tools vs Serena (LSP) vs CodeGraph (code graph).

Each cell = one read-only `claude -p` session answering one question from evals/explore/cases against a pinned
snapshot (~/.cache/metodologia-bench/REQ-033/<repo>), graded against a hand-written reference by a Haiku judge.

  python evals/bench_explore.py --smoke              # 1 Haiku cell per variant (tool wiring check)
  python evals/bench_explore.py                      # full matrix, resumable (skips finished cells)
  python evals/bench_explore.py --out <dir> --report # recompute the summary table from results.jsonl
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import statistics
import subprocess
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = HERE / "explore" / "cases"
SNAP = Path.home() / ".cache" / "metodologia-bench" / "REQ-033"
SERENA = "git+https://github.com/oraios/serena@v2.1.0"
MODELS = {  # name: (model, effort, cap USD)
    "sonnet-medium": ("sonnet", "medium", 10.0),
    "haiku": ("haiku", None, 3.0),
    "sonnet-high": ("sonnet", "high", 20.0),
}
VARIANTS = ("A-builtin", "B-serena", "C-codegraph")
SERENA_WRITE = ["create_text_file", "replace_content", "replace_in_files", "replace_symbol_body", "insert_after_symbol",
                "insert_before_symbol", "rename_symbol", "safe_delete_symbol", "write_memory", "edit_memory",
                "delete_memory", "rename_memory", "onboarding"]
DENY = ["Edit", "Write", "NotebookEdit", "Agent", "Task", "WebFetch", "WebSearch",
        *[f"mcp__serena__{t}" for t in SERENA_WRITE]]
HINT = {
    "A-builtin": "Usa las herramientas que prefieras (Grep, Glob, Read, Bash con rg o ast-grep).",
    "B-serena": "Además de las herramientas normales tienes Serena (MCP, servidor de lenguaje): búsqueda de símbolos, "
                "referencias y resúmenes de archivos sin leerlos completos. Úsalo cuando te ahorre lectura.",
    "C-codegraph": "Además de las herramientas normales tienes CodeGraph (MCP, grafo de código): símbolos, llamadores, "
                   "llamados e impacto. Úsalo cuando te ahorre lectura.",
}
PROMPT = ("Pregunta sobre el repositorio del directorio actual (solo lectura: no edites nada).\n\n{question}\n\n{hint}\n"
          "Responde en español, conciso, citando archivo:línea de cada afirmación.")
lock = threading.Lock()


def mcp_config(variant: str, repo: Path) -> dict:
    if variant == "B-serena":
        return {"mcpServers": {"serena": {"command": shutil.which("uvx"), "args": [
            "--from", SERENA, "serena", "start-mcp-server", "--context", "claude-code", "--mode", "no-onboarding",
            "--mode", "no-memories", "--project", str(repo), "--enable-web-dashboard", "false",
            "--open-web-dashboard", "false", "--log-level", "WARNING"]}}}
    if variant == "C-codegraph":
        return {"mcpServers": {"codegraph": {"command": shutil.which("codegraph"),
                                             "args": ["serve", "--mcp", "--path", str(repo), "--no-watch"]}}}
    return {"mcpServers": {}}


def child_env(bt_root: Path) -> dict:
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("BITACORA_", "CLAUDE_CODE_", "CLAUDECODE", "CLAUDE_EFFORT"))}
    env["BITACORA_ROOT"] = str(bt_root)
    return env


def parse(stream: str) -> dict:
    out = {"final": "", "tools": {}, "tool_result_chars": 0, "usage": {}, "cost": 0.0, "turns": 0, "error": None,
           "mcp_status": None}
    texts = []
    for line in stream.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            out["mcp_status"] = {s.get("name"): s.get("status") for s in e.get("mcp_servers") or []}
        for c in (e.get("message") or {}).get("content") or [] if isinstance(e.get("message"), dict) else []:
            if not isinstance(c, dict):
                continue
            if c.get("type") == "tool_use":
                out["tools"][c.get("name", "")] = out["tools"].get(c.get("name", ""), 0) + 1
            elif c.get("type") == "tool_result":
                body = c.get("content")
                out["tool_result_chars"] += len(body if isinstance(body, str) else json.dumps(body, ensure_ascii=False))
            elif c.get("type") == "text" and e.get("type") == "assistant":
                texts.append(c.get("text", ""))
        if e.get("type") == "result":
            out["final"] = e.get("result") or (texts[-1] if texts else "")
            out["usage"] = e.get("usage") or {}
            out["cost"] = float(e.get("total_cost_usd") or 0)
            out["turns"] = e.get("num_turns", 0)
            if e.get("is_error") or e.get("subtype") != "success":
                out["error"] = e.get("subtype")
    if not out["final"] and texts:
        out["final"] = texts[-1]
    return out


def judge(case: dict, answer: str) -> dict:
    prompt = (
        "You grade an answer about a codebase against a reference. Reply with ONLY a JSON object "
        '{"grade": "correct"|"partial"|"wrong", "missing": [short strings], "errors": [short strings]}.\n'
        "correct = every MUST point is present and nothing materially false; partial = some MUST points missing "
        "or minor errors; wrong = mostly missing or a material false claim. Line numbers may be off by a few.\n\n"
        f"QUESTION:\n{case['question']}\n\nREFERENCE:\n{case['reference']}\n\nMUST:\n- " + "\n- ".join(case["must"])
        + f"\n\nANSWER:\n{answer}\n")
    res = subprocess.run(["claude", "-p", prompt, "--model", "haiku", "--output-format", "json", "--strict-mcp-config",
                          "--max-turns", "1", "--disallowedTools", "Bash", "Read", "Grep", "Glob"],
                         env=child_env(Path(tempfile.mkdtemp(prefix="judge-bt-"))), capture_output=True, text=True,
                         timeout=300, cwd=tempfile.gettempdir(), check=False)
    try:
        outer = json.loads(res.stdout)
        text = outer.get("result", "")
        verdict = json.loads(text[text.index("{"): text.rindex("}") + 1])
        verdict["judge_cost"] = float(outer.get("total_cost_usd") or 0)
        return verdict
    except (ValueError, KeyError):
        return {"grade": "judge-error", "raw": res.stdout[-500:] + res.stderr[-300:]}


def run_cell(cell: dict, out_dir: Path) -> dict:
    case, variant, model_key, run = cell["case"], cell["variant"], cell["model"], cell["run"]
    model, effort, _ = MODELS[model_key]
    repo = SNAP / case["repo"]
    tmp = Path(tempfile.mkdtemp(prefix="req033-"))
    cfg = tmp / "mcp.json"
    cfg.write_text(json.dumps(mcp_config(variant, repo)))
    cmd = ["claude", "-p", PROMPT.format(question=case["question"], hint=HINT[variant]), "--output-format",
           "stream-json", "--verbose", "--model", model, "--permission-mode", "bypassPermissions",
           "--strict-mcp-config", "--mcp-config", str(cfg), "--max-turns", "40", "--max-budget-usd", "1.5",
           "--disallowedTools", *DENY]
    if effort:
        cmd += ["--effort", effort]
    t0 = time.time()
    try:
        res = subprocess.run(cmd, cwd=repo, env=child_env(tmp / "bitacora"), capture_output=True, text=True,
                             timeout=900, stdin=subprocess.DEVNULL, check=False)
        stream = res.stdout
    except subprocess.TimeoutExpired as exc:
        stream = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
    seconds = round(time.time() - t0, 1)
    name = f"{case['id']}__{variant}__{model_key}__r{run}"
    (out_dir / "streams").mkdir(exist_ok=True)
    (out_dir / "streams" / f"{name}.jsonl").write_text(stream)
    got = parse(stream)
    want = {"B-serena": "serena", "C-codegraph": "codegraph"}.get(variant)
    infra = (want and (got["mcp_status"] or {}).get(want) != "connected") or not got["final"]
    row = {"cell": name, "case": case["id"], "variant": variant, "model": model_key, "run": run, "seconds": seconds,
           **{k: got[k] for k in ("tools", "tool_result_chars", "usage", "cost", "turns", "error", "mcp_status")},
           "answer": got["final"], "status": "infra-failure" if infra else "ok"}
    row["verdict"] = judge(case, got["final"]) if not infra else None
    shutil.rmtree(tmp, ignore_errors=True)
    with lock, (out_dir / "results.jsonl").open("a") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"{name:<55} {row['status']:<13} {(row['verdict'] or {}).get('grade', '-'):<8} "
          f"${row['cost']:.3f} {seconds}s", flush=True)
    return row


def load(out_dir: Path) -> list[dict]:
    path = out_dir / "results.jsonl"
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []


def context_tokens(row: dict) -> int:
    u = row["usage"]
    return int(u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0))


def report(out_dir: Path) -> str:
    rows = [r for r in load(out_dir) if r["status"] == "ok"]
    score = {"correct": 1.0, "partial": 0.5}
    header = ("| model | variant | n | accuracy | median context tok | Δ vs A | median tool-result chars | "
              "median tool calls | median s | cost USD |")
    lines = [header, "|---|---|---|---|---|---|---|---|---|---|"]
    for model in MODELS:
        base = None
        for variant in VARIANTS:
            sel = [r for r in rows if r["model"] == model and r["variant"] == variant]
            if not sel:
                continue
            acc = sum(score.get((r["verdict"] or {}).get("grade"), 0.0) for r in sel) / len(sel)
            ctx = statistics.median(context_tokens(r) for r in sel)
            base = ctx if variant == "A-builtin" else base
            delta = f"{(ctx - base) / base:+.0%}" if base else "—"
            lines.append(f"| {model} | {variant} | {len(sel)} | {acc:.0%} | {ctx:,.0f} | {delta} | "
                         f"{statistics.median(r['tool_result_chars'] for r in sel):,.0f} | "
                         f"{statistics.median(sum(r['tools'].values()) for r in sel):.0f} | "
                         f"{statistics.median(r['seconds'] for r in sel):.0f} | {sum(r['cost'] for r in sel):.2f} |")
    text = "\n".join(lines)
    (out_dir / "summary.md").write_text(text + "\n")
    return text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=HERE / "results" / "explore-REQ-033")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--parallel", type=int, default=3)
    ap.add_argument("--model", action="append", choices=list(MODELS))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.report:
        print(report(args.out))
        return
    cases = [json.loads(p.read_text()) for p in sorted(CASES.glob("*.json"))]
    if args.smoke:
        out = args.out / "smoke"
        out.mkdir(exist_ok=True)
        cells = [{"case": cases[0], "variant": v, "model": "haiku", "run": 0} for v in VARIANTS]
        with ThreadPoolExecutor(3) as pool:
            for row in pool.map(lambda c: run_cell(c, out), cells):
                print(json.dumps({k: row[k] for k in ("variant", "mcp_status", "tools", "status")}))
        return
    done = {r["cell"] for r in load(args.out) if r["status"] == "ok"}
    spent = {m: sum(r["cost"] for r in load(args.out) if r["model"] == m) for m in MODELS}
    for model in args.model or list(MODELS):
        cells = [{"case": c, "variant": v, "model": model, "run": run}
                 for run in range(1, args.runs + 1) for c in cases for v in VARIANTS
                 if f"{c['id']}__{v}__{model}__r{run}" not in done]
        cap = MODELS[model][2]

        def guarded(cell: dict, model: str = model, cap: float = cap) -> dict | None:
            with lock:
                if spent[model] >= cap:
                    return None
            row = run_cell(cell, args.out)
            with lock:
                spent[model] += row["cost"]
            return row

        with ThreadPoolExecutor(args.parallel) as pool:
            list(pool.map(guarded, cells))
        print(f"== {model}: spent ${spent[model]:.2f} of ${cap:.0f}", flush=True)
    print(report(args.out))


if __name__ == "__main__":
    main()
