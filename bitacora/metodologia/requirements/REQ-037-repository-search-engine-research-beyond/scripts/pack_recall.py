#!/usr/bin/env python3
"""REQ-037 offline: recall of the REQ-034 deterministic context pack on REQ-035 edit tasks (no model calls).

Gold = files/lines changed by passing runs (diffs/*.patch of edit-REQ-035-*), files changed in >= half the passing runs.
Recall: share of gold files present in the pack; hunk hit: pack has a line of a gold file within ±30 lines of a hunk.
"""
import json, re, subprocess, sys, tempfile, shutil
from collections import Counter, defaultdict
from pathlib import Path
EV = Path.home() / "dev/metodologia/evals"
sys.path.insert(0, str(EV)); sys.path.insert(0, str(EV / "explore"))
import bench_edit as be

RES = sorted(EV.glob("results/edit-REQ-035-*"))
tasks = {json.loads(p.read_text())["id"]: json.loads(p.read_text()) for d in ("tasks", "tasks-long") for p in (EV / "edit" / d).glob("*.json")}

def hunks(patch):
    out, f = defaultdict(list), None
    for l in patch.splitlines():
        if l.startswith("+++ b/"): f = l[6:]
        m = re.match(r"@@ -(\d+)(?:,(\d+))? ", l)
        if m and f: out[f].append(int(m.group(1)))
    return out

gold = {}
for tid in tasks:
    runs = [json.loads(l) for d in RES for l in open(d / "results.jsonl")]
    ok = [r for r in runs if r["task"] == tid and r["passed"]]
    cnt, lines = Counter(), defaultdict(set)
    for r in ok:
        p = next((d / "diffs" / f"{r['cell']}.patch" for d in RES if (d / "diffs" / f"{r['cell']}.patch").exists()), None)
        if not p: continue
        h = hunks(p.read_text())
        for f, ls in h.items():
            if f.startswith("hidden_"): continue
            cnt[f] += 1; lines[f] |= set(ls)
    n = len(ok)
    gold[tid] = {f: sorted(lines[f]) for f, c in cnt.items() if c * 2 >= n}

rows = []
for tid, t in sorted(tasks.items()):
    tmp = Path(tempfile.mkdtemp(prefix="req037-pack-"))
    wt = be.prepare(t, tmp)
    try:
        for budget in (1000, 2000, 4000, 8000):
            out = subprocess.run([sys.executable, str(EV / "explore/context_pack.py"), str(wt), str(budget), t["prompt"]],
                                 capture_output=True, text=True, timeout=120).stdout
            pl, cur = defaultdict(set), None
            for l in out.splitlines():
                if l.startswith("./"): cur = l[2:].strip(); pl[cur]; continue
                m = re.match(r"\s+(\d+)\s+\[", l)
                if m and cur: pl[cur].add(int(m.group(1)))
            g = gold[tid]
            fr = sum(f in pl for f in g) / max(1, len(g))
            hh = [any(abs(x - y) <= 30 for x in pl.get(f, ()) for y in [h]) for f, hs in g.items() for h in hs]
            rows.append((tid, budget, len(g), round(fr, 2), round(sum(hh) / max(1, len(hh)), 2), len(out)))
    finally:
        snap = be.SOURCES[t["repo"]][0]
        subprocess.run(["git", "-C", str(snap), "worktree", "remove", "--force", str(wt)], capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)
print("task budget gold_files file_recall hunk_recall pack_chars")
for r in rows: print(*r)
print(json.dumps(gold, indent=0)[:1500])
