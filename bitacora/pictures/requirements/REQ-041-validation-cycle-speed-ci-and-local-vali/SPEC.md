---
id: REQ-041
status: in-progress
created: 2026-12-03
track: standard
---
# REQ-041 — Validation cycle speed: CI and local validation levels

## Problem & goal
The last cold full validation (`probar-local.sh --completo`, 604cb20e8) took 1 956 s wall and 169 user-CPU minutes (the
one before 1 788 s / 166 min). The engine suite alone grew from 342 s (8e148e2ce, 2026-12-02 05:42) to 1 004–1 155 s on
2026-12-03. Every step runs in series. The owner wants development speed back before the user-story work starts.
Owner brief (2026-12-03 evening, pasted): measure, experiment, implement and validate; recommendations alone are not enough.

**Success looks like (targets, not licence to drop guarantees):** L0 localized 30–90 s · L1 task 2–4 min · L2 integration
8–12 min · full pre-publication validation ≤ 15 min (aspiration < 10). Every number reported as demonstrated, estimated or
not reached.

## Context that changes the brief
- There is no remote CI today (D-176): `checks.yml` was removed; every push to main deploys perseo. The authoritative full
  gate is `probar-local.sh --completo` on the laptop (i7-11850H, 8 cores/16 threads, 30 GB, shared with other agents).
- Last remote CI (47092010384, advin-ci-1, 4-CPU cap): 2 687 s, engine suite 1 715 s.

## Requirements
- R1. Full validation keeps every check of today's `probar-local.sh --completo` (same steps, same strictness, cold path kept).
- R2. Any partition/parallel run executes exactly the same test files as the serial run (verified by file/test count).
- R3. Partial levels (L0/L1) never present themselves as full validation; the pre-publication gate is L2 cold on the exact SHA.
- R4. Selection widens to the full suite whenever the analysis is uncertain (existing `afectadas.ts` rules).
- R5. No test removed, no assertion weakened, no quarantine added, no reference regenerated, no time limit raised to hide load.
- R6. The 73-mutation bank v1 and REQ-038 guarantees are preserved (69/73 detected on af1f2833e).

## Out of scope
- A new general architectural migration; reintroducing GitHub CI (owner decision D-176) — designed and costed only.
- Push, deploy, paid runners.

## Constraints
Isolated branch `perf/p400-ciclo` (worktree `~/dev/pictures-wt/p400`); integration through `integrar-local.sh`; tooling
scripts live in `~/dev/pictures-infra/arquitectura/` (no new files in the repo unless they belong to the runner).

## Assumptions
- The pasted brief is the approved spec (owner rule: decide and act; stop only for push/deploy, prices, deleting files).
- Measurements on a shared laptop are noisy: each comparison records load, frequency, temperature and power profile.

## Phase 2 (owner, 2026-12-04, pasted brief + «autorizo a configurar CI remoto únicamente en advin; el CI de GitHub no va a ser tomado en cuenta»)
- R7. Integrate `perf/p400-ciclo` through the integrator (26f295f7) and run the full cold validation, step 06p included, on the
  integrated candidate. The 684 s is not the pipeline time until it includes 06p.
- R8. P-434: inventory of every test file (runner, environment, subsystem, level, state, exclusion reason); server, client and
  react-server separated; config errors fixed; each of the 12 red files investigated; every current test in a pipeline;
  removals only with REQ-038 evidence; an automatic inventory check rejects a test file without runner or justified exclusion.
- R9. Share the 431-scene build between references and `biblioteca-barrido` only where inputs, config and determinism allow;
  no shared mutable objects; measured before/after.
- R10. Explain why one localized edit selects 413/423; reduce L1 by decoupling test infrastructure from the tool registry and
  improving selector precision (no general engine migration); validate against the mutation bank and historic regressions.
- R11. Profile `resolver_colisiones` (init, run, caches, algorithm, power profile) and `opciones-aisladas` under controlled
  load; no limit raised.
- R12. Remote CI only on advin (GitHub-hosted runners out of scope); it must not starve production; push/deploy still need
  authorization.
- R13. Close with comparable, repeated, low-load measurements on the final SHA.
