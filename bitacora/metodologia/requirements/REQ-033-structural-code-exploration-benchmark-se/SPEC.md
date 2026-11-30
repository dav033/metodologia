---
id: REQ-033
status: done
created: 2026-11-30
track: standard
---
# REQ-033 — Structural code exploration benchmark (Serena, ast-grep, CodeGraph)

## Problem & goal
Agents rediscover code structure by listing, grepping and reading whole files; with parallel agents coming soon the
same exploration will be paid several times. The owner proposed deterministic structural exploration (LSP, syntax
search, code graph, `context_pack`). The only prior measurement (CodeGraph on maros-nest, 2026-10-08, see
`skill/references/codegraph.md`) was neutral on accuracy and spent 20–60 % *more* context tokens. Before building
anything, measure on real repos which existing tool actually reduces exploration cost without losing accuracy.

**Success looks like:** a small, reproducible benchmark with a per-variant table (accuracy, context tokens, tool
calls, wall time, cost) per model, and a recorded decision on which tools (if any) Metodología adopts next.

## Users / actors / stakeholders
- Owner (David): decides adoption from the results.
- Future parallel agents (Claude Sonnet/Haiku sessions and subagents): the consumers of the chosen tools.

## Scope (in)
### US-1 (P1, Must) — Exploration benchmark
As the owner, I want 4 exploration questions with known answers run against 3 exploration variants and 3 model
settings, so that I can see whether structural tools pay off before building on them.
**Acceptance:**
- Given pinned snapshots of Pictures and Metodología, when the benchmark runs, then every (task × variant × model ×
  run) cell is recorded with accuracy grade, input/cache/output tokens, tool calls, wall time and cost.
- Given the results, when they are reported, then each variant's accuracy and median context tokens are compared to
  the baseline per model, with the raw run files kept.

### US-2 (P1, Must) — Adoption decision
As the owner, I want the benchmark to end in an explicit recommendation (adopt / don't adopt per tool, and whether
`context_pack` or a shared index is worth building next), recorded as a decision and reflected in the skill
references.

## Out of scope
- Building `context_pack`, a custom index, impact analysis or test selection (phases 4–6 of the proposal).
- Aider repo map (deferred; add only if all three variants disappoint).
- Index freshness under concurrent worktrees (the hard parallel problem) — next requirement, informed by results.
- Code edits by the benchmark agents: questions only, read-only.

## Requirements
- R1. The benchmark shall compare variants A (built-in tools: Grep/Glob/Read/Bash with `rg`), B (A + Serena MCP),
  C (A + CodeGraph MCP); `ast-grep` is installed and allowed through Bash in all variants.
- R2. The benchmark shall use 4 exploration questions (2 Pictures, 2 Metodología) whose reference answers are written
  and checked by hand before any run, against pinned commits.
- R3. Each task × variant shall run 2 times under each model setting: Sonnet medium, Haiku, Sonnet high
  (owner chose all three) — 72 runs total.
- R4. The runner shall enforce hard cost caps per model setting (Sonnet medium USD 10, Haiku USD 3, Sonnet high
  USD 20; USD 33 overall, API-equivalent) and stop a setting when its cap is reached.
- R5. Runs shall never touch the real bitácora or the real repos: `BITACORA_ROOT` points to a temp dir and the code
  lives in snapshot worktrees outside `~/dev`.
- R6. Each answer shall be graded against its reference (correct / partial / wrong) by a Haiku judge, and every
  non-"correct" grade plus a sample of "correct" ones shall be checked by eye by the coordinator.
- R7. When a variant reaches ≥ baseline accuracy with ≥ 25 % lower median context tokens for a model, the report
  shall mark it as a win for that model; otherwise neutral or loss.

## Edge cases & errors
- MCP server fails to start or index → record the run as `infra-failure`, fix once, rerun; never count it as a loss.
- Agent answers without exploring (guessing) → judged on accuracy as is; tool-call count exposes it.
- Quota: stop at the account's 5 h / weekly caps (90 % 5 h rule), resume later.

## Constraints
- Subscription accounts (claude -p); the USD figures are the API-equivalent cost the CLI reports.
- No files inside product repos: snapshots in `~/.cache/metodologia-bench/REQ-033/`; benchmark code in
  `~/dev/metodologia/evals/` (the skill's own repo).
- Pin Serena and ast-grep versions.

## Priorities & phases
MVP = US-1 + US-2. Later (separate requirements): freshness/shared index for parallel agents, `context_pack`.

## Timeline & dependencies
- Depends on available quota; no deadline.

## Assumptions
- Exploration questions (not edits) are representative of what Explorers did — owner accepted.
- 2 runs per cell are enough to see a clear win/loss; noise is reported, not hidden.
- Sonnet high = `--effort high`; Sonnet medium = `--effort medium`.

## Clarifications
- Variants? → 3: baseline, Serena, CodeGraph (ast-grep available in all).
- Size? → 4 tasks × 2 runs.
- Task type? → exploration questions with known answers.
- Model and budget? → test all three proposed settings (Sonnet medium USD 10, Haiku USD 3, Sonnet high USD 20).
- Parallel agents? → coming soon; shared-index freshness deferred to the next requirement.

## Coverage
| Topic | State |
|---|---|
| Goal & problem | Clear |
| Users / actors | Clear |
| Scope | Clear |
| Out of scope | Clear |
| Flows & behavior | Clear |
| Edge cases | Clear |
| Acceptance | Clear |
| Constraints | Clear |
| Priorities | Clear |
| Timeline | Clear (n/a) |
