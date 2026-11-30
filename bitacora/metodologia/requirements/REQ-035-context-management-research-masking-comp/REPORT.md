# REQ-035 — Results of paid pilots P1 and P2 (2026-11-30, account claude-work)

Research, feasibility and offline replays: [RESEARCH.md](RESEARCH.md). Runner `evals/bench_edit.py`; raw data
`evals/results/edit-REQ-035-{p1-haiku,p1-sonnet-medium,p1-sonnet-high,p1-holdout,p2-long}/` (results.jsonl, streams/,
diffs/). Grading: hidden tests copied into the worktree after the session (deterministic). Paired by (task, run).

## P1 — lean tool set (L = `--tools Bash Read Edit Write Grep Glob`) vs default (A), code-changing tasks
Tasks: 4 tuning (t1 bug far from symptom-free hint, t2 feature, t3 refactor, t4 diagnosis; Metodología + Pictures)
and 2 held-out (h1 bug, h2 feature). Every session of both arms passed its hidden tests (88/88).
| model | set | pairs | Δ tokens (median) | Δ cost | Δ time | pass A / L |
|---|---|---|---|---|---|---|
| Haiku | tuning | 8 | −40 % | −28 % | −8 % | 8/8 · 8/8 |
| Sonnet medium | tuning | 8 | −42 % (all pairs −26…−69 %) | −38 % (all pairs) | −3 % | 8/8 · 8/8 |
| Sonnet high | tuning | 8 | −33 % (7/8 pairs down) | −25 % | −1 % | 8/8 · 8/8 |
| Haiku | held-out | 6 | −13 % | −4 % | noisy | 6/6 · 6/6 |
| Sonnet medium | held-out | 6 | −36 % | −32 % | noisy | 6/6 · 6/6 |
| Sonnet high | held-out | 4 | −31 % | −14 % | noisy | 4/4 · 4/4 |
Mechanism (observed): fixed context 31k → 17k tokens per call; cache writes −35–40 %; calls and model time
(api_s) unchanged. L saves tokens, cost and (by proxy) quota — not time. Time outliers (6–10 min with equal calls)
come from slow test runs and machine load, not from the variant.

## P2 — compaction threshold (K5 = CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=5) and L, compound "long" tasks
| variant | pass | Δ tokens | Δ cost | Δ time | compactions |
|---|---|---|---|---|---|
| K5 | 4/4 | +11 % | +6 % | +11 % | 0 |
| L | 4/4 | −15 % | −16 % | +13 % | 0 |
| LK5 | 4/4 | −20 % | −15 % | 0 % | 0 |
**Inconclusive for compaction**: the compound tasks peaked at 26–38k context tokens (5 % of the 1M window = 50k),
so no session compacted; K5's +11 % is noise. Sessions were not long (15–90 s, 5–9 calls). Real long-session
evaluation needs much larger tasks — carried into REQ-036.

## Limitations
Small tasks (correct by every arm, so no quality differences could appear), 2–3 runs per cell, two repos, one
harness (Claude Code 2.1.332). Quota per task is not observable (account-level %); cost is API-equivalent.

## Recommendation
- **Integrate L conditionally**: scripted/non-interactive Claude Code sessions and subagents doing exploration or
  code changes that do not need skills, subagents, web or MCP. Expect ~−30–40 % tokens and −15–38 % cost.
- **Keep A** for interactive sessions and tasks that need Task/Skill/WebSearch/MCP.
- **Compaction threshold**: no evidence yet; do not change defaults.
- **Before general adoption**: REQ-036 adversarial validation on real, harder Pictures tasks (quality first).
