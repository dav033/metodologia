# REQ-041 — Plan

Branch `perf/p400-ciclo` from origin/main `604cb20e8`, worktree `~/dev/pictures-wt/p400`. Measurement tools and raw data in
`~/dev/pictures-infra/arquitectura/ciclo/`. No push, no deploy.

## M1 — Baseline and critical path (measure first)
- Cold suite with per-test times, `/usr/bin/time -v`, load/frequency/temperature samples (`ciclo/medir-suite.sh`).
- Per-file diff against the 2026-12-02 night timings (342 s suite) to explain the 3× regression.
- Hardware record: CPU, power profile, memory/swap, concurrent load.
- Acceptance: a table of where the 1 956 s go, with the step graph and the critical path.

## M2 — Remove duplicated / wasted work (no guarantee touched)
- Candidates: per-run transpile cache instead of no transpile cache (cold per run, shared by the ~420 test processes);
  references process count; serial steps that do not depend on each other.
- Acceptance: same files/tests/references run, same results, measured wall/CPU before and after.

## M3 — Costliest files and concurrency
- Top-20 files by CPU; fix only evidence-backed hot spots (shared fixtures, repeated builds) with identical outputs.
- Concurrency sweep (8/12/16) for the suite on the same commit.
- Acceptance: per-file before/after; the mutation bank still detects 69/73.

## M4 — Parallel pipeline + levels
- `probar-local.sh`: independent lanes (suite | references | tsc→lint→build | python), performance budgets last on a quiet
  machine; a test-count check that the run executed exactly the discovered set.
- Levels L0/L1/L2/L3 as named entry points; L0/L1 print that they are partial.
- Acceptance: L2 cold wall measured twice; L0/L1 timed on real recent commits; selection checked against the mutation bank.

## M5 — Report
- `ciclo/INFORME.md`: before/after, demonstrated vs estimated, discarded experiments, hardware limits, residual risks;
  GitHub Actions matrix design and runner-minute cost (not enabled: D-176).
