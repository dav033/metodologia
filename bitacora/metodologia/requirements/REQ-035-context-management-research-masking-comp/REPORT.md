# REQ-035 — Results and recommendation (2026-11-30)

Raw data: `~/dev/metodologia/evals/results/edit-REQ-035-{p1-haiku,p1-sonnet-medium,p1-sonnet-high,p1-holdout,p2-long}/`
(results.jsonl, streams/, diffs/). Runner `evals/bench_edit.py`; methodology pinned at e7df9346a; Pictures snapshot
from `~/.cache/metodologia-bench/REQ-033/pictures`. Account: claude-work. All runs graded by hidden tests.

## P1 — lean tool set (L = `--tools Bash Read Edit Write Grep Glob`) vs A (default tools), edit tasks
Paired per (task, run); Δ = median of per-pair ratio. Every run passed its hidden tests in both arms.
| stage | Δ tokens (cum input + output) | Δ cost | Δ time |
|---|---|---|---|
| Haiku (tuning) | −40 % | −28 % | noisy, no gain |
| Sonnet medium (tuning) | −42 % | −38 % | noisy, no gain |
| Sonnet high (tuning) | −33 % | −25 % | noisy; t1 L outliers 6–10 min to inspect |
| held-out (Haiku / Sonnet medium / Sonnet high) | −13 % / −36 % / −31 % | — | — |

## P2 — "long" tasks l1/l2 × {A, K5, L, LK5} × 2 runs, Sonnet medium (16/16 PASS)
| variant | Δ tokens | Δ cost | Δ time | per-pair Δ tokens |
|---|---|---|---|---|
| K5 (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=5`) | +11 % | +6 % | +11 % | +47, +16, +5, −3 |
| L | −15 % | −16 % | +13 % | −23, 0, −12, −17 |
| LK5 | −20 % | −15 % | +0 % | −22, +1, −41, −17 |

- **Compaction never fired** (0 `compact_boundary` events in all K5/LK5 streams): the "long" tasks last 15–90 s,
  ~5–9 calls. K5 is therefore A with a different env var; its +11 % is the noise floor of n = 4 pairs (≈ ±15–20 %).
- P2 does **not** answer the compaction-threshold question. It does confirm L's direction on multi-step edits
  (−15 % tokens/cost, smaller than P1 because the fixed-context share is lower in longer sessions).

## Recommendation
- **L: integrate** for code-edit and exploration sessions/subagents that need no MCP, skills, web or subagents —
  Haiku, Sonnet medium and Sonnet high. Saves 13–42 % tokens and 16–38 % cost with no observed quality loss
  (hidden tests 100 % both arms). Not a time saver. Watch item: REQ-034 p3 thoroughness signal → REQ-036.
- **Compaction threshold (K5): no evidence either way**; needs genuinely long sessions (>100 calls, context above
  the threshold). Not worth a paid run until a real long-session task exists; the offline replay (RESEARCH §4)
  remains the best estimate (batched ≈ −26 % billed upper bound).
- Rejected (unchanged from RESEARCH §6): sliding masking, proxies, context-mode, RTK as default, output compaction.

## Limitations
Small n (2 runs per cell); time is noisy; long tasks were short; single machine/account; managed methodology in the
fixed context of every arm.
