NAME = p2check. Run the small paid check of prototype P2 (repo validation facts) — owner-approved budget (D-306),
hard cap USD 10 for this check. Read: research/microskill.md, research/tournament.md §4 P2, research/g0runner.md, and
the runners ~/dev/metodologia/evals/bench_edit.py (old tasks t1,t3,h1 = affected Metodología tasks; t2,t4,h2 =
controls) and ~/dev/pictures-infra/req037-tasks/g0/run_g0.py (quota guard, account handling). Do NOT edit files under
~/dev/metodologia (public repo); write a runner under ~/dev/pictures-infra/req037-tasks/p2/check/ that imports
bench_edit's prepare/grade and runs paired arms: L (frozen, exactly bench_edit's L) vs L+P2 (same, with the
generator's output from p2/validation_facts.py — trimmed per microskill.md recommendations — appended to the prompt
as a short "Validación del repo:" block). Pre-register (PREREG.md + sha256) before any run: primary metric =
setup-failed validation calls per run (pass if ≥ 80 % fewer in L+P2 on affected tasks and 0 new hidden-test failures
on all tasks); billed/tokens/calls reported descriptively (below MDE, no claim).
Design: 6 tasks × 2 arms × 2 runs × sonnet-medium = 24 runs, arm order alternated, both arms same account back to
back. Account: ACCOUNT=personal (unset CLAUDE_CONFIG_DIR); stop at 99 % five_hour; if personal is exhausted, use
ACCOUNT=luis (CLAUDE_CONFIG_DIR=~/.claude-luis) but stop at 84 % five_hour. Never claude-work (weekly ≥ 94 %).
Worktrees under /tmp/req037-p2c/, removed after grading; stop if /tmp < 1.5 GB free.
Report: research/p2check.md (≤ 100 lines) with PASS/FAIL, per-task table and the exact cost.
