#!/usr/bin/env python3
"""REQ-034 — lean exploration variants vs baseline A, reusing the REQ-033 harness (bench_explore.py, unchanged).

Variants (A is REQ-033's baseline, re-run in the same batch so every comparison is paired in time):
  A-builtin    default session, native tools
  H-lean       --tools Bash Read Grep Glob (fixed context 32.9k → 18.9k tokens, observed)
  E<n>         A + deterministic context pack of ≈n tokens in the prompt (evals/explore/context_pack.py)
  HE<n>        H + context pack
  F<n>         A + PreToolUse hook compacting Bash output to n lines, full output kept (evals/explore/compact/)

  python evals/bench_lean.py --stage pilot --model haiku --variants A-builtin H-lean E500 E1000 E2000 F120
  python evals/bench_lean.py --stage validate --cases holdout --model sonnet-medium --variants A-builtin H-lean
Guards: overall spend (REQ-033 + REQ-034, models + judge) ≤ --total-cap; stop when the account's weekly use ≥ 90 %.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "explore"))
import bench_explore as base
import context_pack

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
HOOK = HERE / "explore" / "compact" / "hook.py"
LEAN_TOOLS = ["--tools", "Bash", "Read", "Grep", "Glob"]
lock = threading.Lock()


def spent_total() -> float:
    seen, total = set(), 0.0  # every session once: REQ-033 originals + its re-runs + all REQ-034 stages
    for path in [RESULTS / "explore-REQ-033" / "results.before-rerun.jsonl", RESULTS / "explore-REQ-033" / "results.jsonl",
                 *RESULTS.glob("lean-REQ-034-*/results.jsonl")]:
        if path.exists():
            for line in path.read_text().splitlines():
                r = json.loads(line)
                key = (path.parent.name, r["cell"], r.get("cost"), r.get("seconds"))
                if key not in seen:
                    seen.add(key)
                    total += r.get("cost", 0) + ((r.get("verdict") or {}).get("judge_cost") or 0)
    return total


def weekly_pct(account_label: str) -> float | None:
    res = subprocess.run(["globalusage", "-f"], capture_output=True, text=True, timeout=120, check=False)
    text = re.sub(r"\x1b\[[0-9;]*m", "", res.stdout)
    block = text.split(account_label, 1)[1].split("\n\n", 1)[0] if account_label in text else ""
    m = re.search(r"semana\s+\S+\s+([\d.]+)%", block)
    return float(m.group(1)) if m else None


def run_cell(cell: dict, out: Path) -> dict:
    case, variant, model_key, run = cell["case"], cell["variant"], cell["model"], cell["run"]
    model, effort, _ = base.MODELS[model_key]
    repo = base.SNAP / case["repo"]
    tmp = Path(tempfile.mkdtemp(prefix="req034-"))
    (tmp / "mcp.json").write_text(json.dumps({"mcpServers": {}}))
    prompt_question, prep_s, pack_chars = case["question"], 0.0, 0
    budget = re.search(r"\d+$", variant)
    if variant.startswith(("E", "HE")):
        t0 = time.time()
        pack = context_pack.build(repo, int(budget.group()), case["question"])
        prep_s, pack_chars = round(time.time() - t0, 2), len(pack)
        prompt_question = f"{case['question']}\n\n{pack}"
    cmd = ["claude", "-p", base.PROMPT.format(question=prompt_question, hint=base.HINT["A-builtin"]),
           "--output-format", "stream-json", "--verbose", "--model", model, "--permission-mode", "bypassPermissions",
           "--strict-mcp-config", "--mcp-config", str(tmp / "mcp.json"), "--max-turns", "40",
           "--max-budget-usd", "1.5", "--disallowedTools", *base.DENY]
    if variant.startswith(("H", "HE")):
        cmd += LEAN_TOOLS
    env = base.child_env(tmp / "bitacora")
    if variant.startswith("F"):
        settings = {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [
            {"type": "command", "command": f"python3 {HOOK}", "timeout": 10}]}]}}
        (tmp / "settings.json").write_text(json.dumps(settings))
        cmd += ["--settings", str(tmp / "settings.json")]
        env["COMPACT_LINES"] = budget.group()
    if effort:
        cmd += ["--effort", effort]
    t0 = time.time()
    try:
        res = subprocess.run(cmd, cwd=repo, env=env, capture_output=True, text=True, timeout=900,
                             stdin=subprocess.DEVNULL, check=False)
        stream = res.stdout
    except subprocess.TimeoutExpired as exc:
        stream = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
    seconds = round(time.time() - t0, 1)
    name = f"{case['id']}__{variant}__{model_key}__r{run}"
    (out / "streams").mkdir(exist_ok=True)
    (out / "streams" / f"{name}.jsonl").write_text(stream)
    got = base.parse(stream)
    row = {"cell": name, "case": case["id"], "variant": variant, "model": model_key, "run": run, "seconds": seconds,
           "prep_s": prep_s, "pack_chars": pack_chars,
           **{k: got[k] for k in ("tools", "tool_result_chars", "usage", "cost", "turns", "error", "mcp_status")},
           "answer": got["final"], "status": "ok" if got["final"] else "infra-failure"}
    row["verdict"] = base.judge(case, got["final"]) if got["final"] else None
    shutil.rmtree(tmp, ignore_errors=True)
    with lock, (out / "results.jsonl").open("a") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"{name:<52} {row['status']:<6} {(row['verdict'] or {}).get('grade', '-'):<8} ${row['cost']:.3f} "
          f"{seconds}s prep {prep_s}s", flush=True)
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", required=True)
    ap.add_argument("--cases", default="cases", choices=["cases", "holdout"])
    ap.add_argument("--only", nargs="*", help="case ids")
    ap.add_argument("--model", required=True, choices=list(base.MODELS))
    ap.add_argument("--variants", nargs="+", required=True)
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--parallel", type=int, default=3)
    ap.add_argument("--total-cap", type=float, default=33.0)
    ap.add_argument("--account", default="claude-work")
    ap.add_argument("--weekly-stop", type=float, default=90.0)
    args = ap.parse_args()
    out = RESULTS / f"lean-REQ-034-{args.stage}"
    out.mkdir(parents=True, exist_ok=True)
    cases = [json.loads(p.read_text()) for p in sorted((HERE / "explore" / args.cases).glob("*.json"))]
    cases = [c for c in cases if not args.only or c["id"] in args.only]
    done = set()
    if (out / "results.jsonl").exists():
        done = {json.loads(x)["cell"] for x in (out / "results.jsonl").read_text().splitlines() if x.strip()}
    cells = [{"case": c, "variant": v, "model": args.model, "run": r} for r in range(1, args.runs + 1)
             for c in cases for v in args.variants if f"{c['id']}__{v}__{args.model}__r{r}" not in done]
    state = {"n": 0, "stop": None}

    def guarded(cell: dict) -> None:
        with lock:
            if state["stop"]:
                return
            if spent_total() >= args.total_cap:
                state["stop"] = f"total spend ≥ ${args.total_cap}"
                return
            state["n"] += 1
            check = state["n"] % 6 == 1
        if check:
            pct = weekly_pct(args.account)
            if pct is not None and pct >= args.weekly_stop:
                state["stop"] = f"{args.account} weekly at {pct}%"
                return
        run_cell(cell, out)

    print(f"{len(cells)} cells, spent so far ${spent_total():.2f}", flush=True)
    with ThreadPoolExecutor(args.parallel) as pool:
        list(pool.map(guarded, cells))
    print(f"STOPPED: {state['stop']}" if state["stop"] else "done", f"· total spent ${spent_total():.2f}", flush=True)


if __name__ == "__main__":
    main()
