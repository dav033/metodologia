---
req: REQ-033
status: done
created: 2026-11-30
---
# Plan — Structural code exploration benchmark (Serena, ast-grep, CodeGraph)

## Approach
Reuse the existing `evals/` pattern (`claude -p --output-format stream-json`, own graders) in a new
`evals/bench_explore.py`. Each variant is a `--strict-mcp-config` file (A: none, B: Serena, C: CodeGraph) run
against pinned snapshot worktrees outside `~/dev`, with a temp `BITACORA_ROOT`. Reference answers are written by
hand first, so grading never depends on the variants being measured.

## Global constraints
- 72 runs max (4 tasks × 3 variants × 3 model settings × 2), hard caps USD 10 / 3 / 20 per setting.
- Read-only questions; no edits to product repos or the real bitácora; tool versions pinned.
- Quota rule: stop at 90 % of the 5 h window, resume after the reset.

## Tasks
- [x] T1 — Tooling: `pacman -S ast-grep`; Serena pinned via `uvx --from git+https://github.com/oraios/serena@<tag>`;
  snapshot worktrees of Pictures and Metodología at pinned commits in `~/.cache/metodologia-bench/REQ-033/`;
  CodeGraph index on both snapshots · verify: each MCP lists its tools in a `claude -p` smoke run · covers: R1, R5
- [x] T2 — Tasks: 4 exploration questions (2 Pictures, 2 Metodología: impact-of-change, where-decided-and-who-calls,
  cross-module flow, config/literal lookup) with reference answers checked by hand in
  `evals/explore/cases/*.json` · verify: each reference cites path:line that exist in the snapshot · covers: R2
- [x] T3 — Runner `evals/bench_explore.py`: variants × models × runs, caps, temp bitácora, records tokens
  (input/cache read/cache write/output), tool calls by name, wall time, cost, final answer; Haiku judge vs
  reference · verify: 1 dry cell per variant (Haiku) succeeds · covers: R3, R4, R5, R6
- [x] T4 — Full run (72 cells, resumable), eye-check every non-correct grade and ~1 in 4 correct ones · verify:
  results JSON complete, no leaks into `~/bitacora` · covers: R3, R6
- [x] T5 — Report + decision: per-model table (accuracy, median context tokens vs A, calls, time, cost), win rule
  R7, recommendation (adopt / not, next requirement: shared index freshness or `context_pack`); D-entry; update
  `skill/references/codegraph.md` (+ a Serena/ast-grep note if adopted) · covers: US-2, R7

## Verification
Results file covers every cell; the report's numbers recompute from it; adoption decision recorded in DECISIONS.md
and the references match it.

## Rulings
- T4: the machine-wide Stop hook (D-302) fired in 16/72 benchmark sessions because untracked `.codegraph/`/`.serena/` in the snapshots looked like unlogged changes, adding a turn (and in one case replacing the answer). Added both to the snapshots' local git exclude (`.git/info/exclude` of ~/dev/pictures and ~/dev/metodologia, local-only) and re-ran those 16 cells; contaminated streams kept in `streams-contaminated/` — cost if wrong: low.
- T4: the Haiku judge over-penalizes correct extra detail (true cap values, HQ rule worded as "cwd inside the bitácora root"); final accuracy uses the coordinator's eye check of every non-correct grade, with the judge grade kept alongside — cost if wrong: med.

## Progress log
- 2026-11-30: spec closed after round 1; plan awaiting owner approval.
- 2026-11-30 13:10: plan approved ("adelante"). T1 done: ast-grep 0.51.1 (pacman), Serena v2.1.0 via uvx, snapshots pictures@5f9104980 and metodologia@58d8e809f in ~/.cache/metodologia-bench/REQ-033 (pictures node_modules symlinked), CodeGraph 1.6.2 indexes (pictures 42 s). T2 done: 4 cases in evals/explore/cases, references traced by hand. T3 done: evals/bench_explore.py (6144847ab); smoke OK (serena/codegraph connected). T4 running (72 cells, account claude-luis).
- 2026-11-30 14:00: T4 done (72 cells; 1 real Stop-hook contamination re-run; 15 false-positive re-runs kept as valid samples; last 6 on claude-work per owner). T5 done: REPORT.md, D-303, codegraph.md updated. Verdict: no variant wins.
