NAME = p1pack. Build prototype P1 (vocabulary-bridging task-start pack) and run the free part of gate G1. Read first:
research/tournament.md §3 C3/C5 and §4 P1, research/algorithms.md, research/github.md, research/mining.md,
research/pack_recall.txt, and ~/dev/metodologia/evals/explore/context_pack.py (REQ-034 pack; copy, don't edit — the
metodologia repo is public). Work only under ~/dev/pictures-infra/req037-tasks/p1/ ; worktrees under /tmp/req037-p1/.
Use ~/dev/pictures-infra/req037-tasks/registry.json (dev split ONLY for tuning; touch held-out once at the end, record
that) and ~/dev/metodologia/evals/edit/tasks*/ for the old 8 tasks.
Build (deterministic, no network, no model; allowed: rg, ast-grep 0.51 installed, python stdlib, a /tmp venv with pure
python libs if needed): symbol index (ast-grep/ctags-like), split-identifier BM25F with filename/symbol boost on a scoped
corpus (tracked code + tests; no logs/artifacts/lockfiles), Spanish↔code vocabulary bridge built ONLY from repo
history strictly before each task's base commit (commit subjects/bodies ↔ files/symbols they touched) plus UI strings
/ route names, deterministic order, output = ranked spans with enclosing-symbol bodies (≤ 60 lines each) + one-line
completeness note; budgets 5k/12k/24k chars; build ≤ 5 s per task.
G1 (free part): gold-file recall and hunk recall at each budget on dev, then once on held-out; no regression on the
old t2/t3 (stay 1.0); h1/t1/t4 file recall ≥ 0.67; determinism (3 builds → 1 hash); compare with the BM25 baseline
from mining (0.42/0.50). Used-range recall waits for G0 streams — leave a script ready for it.
Report: research/p1pack.md (≤ 150 lines) with PASS/FAIL per criterion. No paid runs.
