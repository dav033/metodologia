#!/usr/bin/env python3
"""REQ-035 P1 — code-changing tasks: default session (A) vs lean tool set (L), graded by hidden tests.

Each cell gets a fresh git worktree of the pinned snapshot with the task's setup applied and committed, runs one
`claude -p` session (account from CLAUDE_CONFIG_DIR), then copies the hidden test in and runs the grade command.
Metrics come from the saved stream (evals/explore/analyze.py). The Stop bitácora hook is neutralised for every arm
alike (BITACORA_ATTEMPT=1) so it cannot add turns; SessionStart context is kept.

  python evals/bench_edit.py --stage p1-haiku --model haiku --split tune --variants A L --runs 2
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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "explore"))
import bench_explore as base
import bench_lean
from analyze import run_metrics

TASKS = HERE / "edit" / "tasks"
RESULTS = HERE / "results"
RUNS = Path(tempfile.gettempdir()) / "req035-runs"  # sparse checkouts are small; /tmp avoids the near-full disk
# Metodología is pinned at the commit that guards install.py against temp checkouts (an agent running the test
# suite must not be able to rewrite /etc); Pictures uses the REQ-033 snapshot.
SOURCES = {"metodologia": (Path.home() / "dev" / "metodologia", "e7df9346acf3814b3a543c2dde27905e29704287"),
           "pictures": (base.SNAP / "pictures", "HEAD")}
LEAN = ["--tools", "Bash", "Read", "Edit", "Write", "Grep", "Glob"]
SUFFIX = ("\n\nTrabaja en el repositorio del directorio actual (sin hacer commits). Puedes ejecutar los tests que "
          "necesites. Al terminar, resume en dos líneas qué cambiaste.")
lock = threading.Lock()


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=False)


def prepare(task: dict, where: Path) -> Path:
    snap, rev = SOURCES[task["repo"]]
    wt = where / "wt"
    sparse = task["repo"] == "metodologia"  # skip bitacora/ (~0.5 GB of artifacts): keeps runs small and off the full disk
    res = git(snap, "worktree", "add", "-q", "--detach", *(["--no-checkout"] if sparse else []), str(wt), rev)
    if res.returncode:
        raise RuntimeError(res.stderr)
    if sparse:
        git(wt, "sparse-checkout", "set", "--no-cone", "/*", "!/bitacora/")
        res = git(wt, "checkout", "-q", "--detach", rev)
        if res.returncode:
            raise RuntimeError(res.stderr)
    if task["repo"] == "pictures":
        (wt / "node_modules").symlink_to(Path.home() / "dev" / "pictures" / "node_modules")
    for rel, old, new in task["setup"]:
        f = wt / rel
        text = f.read_text()
        if old not in text:
            raise RuntimeError(f"setup string not found in {rel}")
        f.write_text(text.replace(old, new, 1))
    if task["setup"]:
        git(wt, "-c", "user.email=bench@local", "-c", "user.name=bench", "commit", "-q", "-am", "task setup")
    return wt


def grade(task: dict, wt: Path) -> dict:
    hidden = task.get("hidden") or []
    for rel in [hidden] if isinstance(hidden, str) else hidden:
        src = HERE / "edit" / rel
        shutil.copy(src, wt / f"hidden_{src.name}")
    t0 = time.time()
    res = subprocess.run(["bash", "-c", task["grade"]], cwd=wt, capture_output=True, text=True, timeout=300, check=False)
    diff = git(wt, "diff", "HEAD", "--stat").stdout.strip().splitlines()
    return {"passed": res.returncode == 0, "grade_s": round(time.time() - t0, 1),
            "grade_tail": (res.stdout + res.stderr)[-600:], "diffstat": diff[-1] if diff else "",
            "patch": git(wt, "diff", "HEAD").stdout}


def run_cell(cell: dict, out: Path) -> dict:
    task, variant, model_key, run = cell["task"], cell["variant"], cell["model"], cell["run"]
    model, effort, _ = base.MODELS[model_key]
    RUNS.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="req035-", dir=RUNS))
    name = f"{task['id']}__{variant}__{model_key}__r{run}"
    t0 = time.time()
    wt = prepare(task, tmp)
    prep_s = round(time.time() - t0, 1)
    (tmp / "mcp.json").write_text(json.dumps({"mcpServers": {}}))
    cmd = ["claude", "-p", task["prompt"] + SUFFIX, "--output-format", "stream-json", "--verbose", "--model", model,
           "--permission-mode", "bypassPermissions", "--strict-mcp-config", "--mcp-config", str(tmp / "mcp.json"),
           "--max-turns", "150", "--max-budget-usd", "8", "--disallowedTools", "Bash(sudo:*)", "Bash(sudo *)"]
    if variant.startswith("L"):
        cmd += LEAN
    if effort:
        cmd += ["--effort", effort]
    env = base.child_env(tmp / "bitacora")
    env["BITACORA_ATTEMPT"] = "1"
    compact = re.search(r"K(\d+)$", variant)  # K<n>: auto-compact at n % of the context window (supported env var)
    if compact:
        env["CLAUDE_AUTOCOMPACT_PCT_OVERRIDE"] = compact.group(1)
    t0 = time.time()
    try:
        stream = subprocess.run(cmd, cwd=wt, env=env, capture_output=True, text=True, timeout=1500,
                                stdin=subprocess.DEVNULL, check=False).stdout
    except subprocess.TimeoutExpired as exc:
        stream = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
    seconds = round(time.time() - t0, 1)
    (out / "streams").mkdir(exist_ok=True)
    (out / "diffs").mkdir(exist_ok=True)
    sp = out / "streams" / f"{name}.jsonl"
    sp.write_text(stream)
    got = base.parse(stream)
    g = grade(task, wt)
    (out / "diffs" / f"{name}.patch").write_text(g.pop("patch"))
    m = run_metrics(sp)
    compactions = sum(1 for line in stream.splitlines() if '"compact_boundary"' in line or '"subtype":"compact' in line)
    row = {"cell": name, "task": task["id"], "kind": task["kind"], "split": task["split"], "variant": variant,
           "model": model_key, "run": run, "seconds": seconds, "prep_s": prep_s, **g,
           "cost": got["cost"], "error": got["error"], "usage": got["usage"], "tools": got["tools"],
           "answer": got["final"][-1500:], "compactions": compactions,
           **{k: m[k] for k in ("calls", "fixed_ctx", "peak_ctx", "cum_input", "output", "thinking", "cache_read",
                                "cache_write", "dup_calls", "full_reads", "api_s")}}
    git(SOURCES[task["repo"]][0], "worktree", "remove", "--force", str(wt))
    shutil.rmtree(tmp, ignore_errors=True)
    with lock, (out / "results.jsonl").open("a") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"{name:<44} {'PASS' if g['passed'] else 'fail'} ${row['cost']:.3f} {seconds}s calls {row['calls']} "
          f"cum {row['cum_input']:,}", flush=True)
    return row


def five_hour_pct(account: str) -> float | None:
    res = subprocess.run(["globalusage"], capture_output=True, text=True, timeout=120, check=False)
    text = re.sub(r"\x1b\[[0-9;]*m", "", res.stdout)
    block = text.split(account, 1)[1].split("\n\n", 1)[0] if account in text else ""
    m = re.search(r"5 horas\s+\S+\s+([\d.]+)%", block)
    return float(m.group(1)) if m else None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stage", required=True)
    ap.add_argument("--model", required=True, choices=list(base.MODELS))
    ap.add_argument("--split", default="tune", choices=["tune", "holdout", "long", "all"])
    ap.add_argument("--tasks-dir", default="tasks")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--variants", nargs="+", default=["A", "L"])
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--parallel", type=int, default=3)
    ap.add_argument("--account", default="claude-work")
    ap.add_argument("--weekly-stop", type=float, default=98.0)
    ap.add_argument("--five-hour-stop", type=float, default=97.0)
    args = ap.parse_args()
    out = RESULTS / f"edit-REQ-035-{args.stage}"
    out.mkdir(parents=True, exist_ok=True)
    tasks = [json.loads(p.read_text()) for p in sorted((HERE / "edit" / args.tasks_dir).glob("*.json"))]
    tasks = [t for t in tasks if (args.split == "all" or t["split"] == args.split) and (not args.only or t["id"] in args.only)]
    done = set()
    if (out / "results.jsonl").exists():
        done = {json.loads(x)["cell"] for x in (out / "results.jsonl").read_text().splitlines() if x.strip()}
    cells = [{"task": t, "variant": v, "model": args.model, "run": r} for r in range(1, args.runs + 1)
             for t in tasks for v in args.variants if f"{t['id']}__{v}__{args.model}__r{r}" not in done]
    state = {"n": 0, "stop": None}

    def guarded(cell: dict) -> None:
        with lock:
            if state["stop"]:
                return
            state["n"] += 1
            check = state["n"] % 4 == 1
        if check:
            week, five = bench_lean.weekly_pct(args.account), five_hour_pct(args.account)
            if week is not None and week >= args.weekly_stop:
                state["stop"] = f"{args.account} weekly {week}%"
            if five is not None and five >= args.five_hour_stop:
                state["stop"] = f"{args.account} 5h {five}%"
            if state["stop"]:
                return
        try:
            run_cell(cell, out)
        except Exception as exc:  # noqa: BLE001 — a broken setup must not kill the batch; it is printed
            print(f"ERROR {cell['task']['id']} {cell['variant']}: {exc}", flush=True)

    print(f"{len(cells)} cells", flush=True)
    with ThreadPoolExecutor(args.parallel) as pool:
        list(pool.map(guarded, cells))
    print(f"STOPPED: {state['stop']}" if state["stop"] else "done", flush=True)


if __name__ == "__main__":
    main()
