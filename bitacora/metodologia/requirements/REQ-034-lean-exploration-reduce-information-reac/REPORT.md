# REQ-034 — Lean exploration: results (2026-11-30)

Scripts (repo `evals/`): `bench_lean.py` (runner, reuses REQ-033 harness unchanged), `explore/context_pack.py` (E),
`explore/compact/{hook.py,out.py}` (F), `explore/analyze.py` (causal), `explore/compare.py` (paired comparison).
Raw data: `evals/results/lean-REQ-034-{pilot,tune-sonnet,validate,combined}/` (results.jsonl, streams/, compare.md).
Account claude-work; overall spend REQ-033 + REQ-034 = USD 21.07 of 33 (API-equivalent, incl. judge).

## Method
- Paired design: every variant is compared with baseline A of the same batch, model, task and run index.
- Stages: Haiku pilot on the 4 tuning tasks (2 runs) → Sonnet medium on the survivors (2 runs) → validation on 2
  held-out tasks never used for tuning (m3 secret scan, p3 auth barrier; 3 runs, both models).
- total tokens = Σ per-call context + output (observed); time = session wall time + preparation; Δ = median of the
  per-pair ratio, 90 % bootstrap interval. Accuracy = Haiku judge (correct 1 / partial .5) and regex fact coverage.

## Haiku pilot (4 tuning tasks × 2 runs; n = 8 per variant)
| variant | Δ tokens [90 % CI] | Δ time [90 % CI] | judge acc (A 69 %) | verdict |
|---|---|---|---|---|
| H-lean (`--tools Bash Read Grep Glob`) | −30 % [−44, −20] | −15 % [−20, +3] | 81 % | keep |
| E500 | +10 % [−25, +28] | −6 % | 75 % | drop |
| E1000 | −25 % [−40, −9] | −15 % [−23, +1] | 75 % | keep |
| E2000 | −13 % [−23, +5] | −7 % | 81 % | drop (E1000 dominates) |
| F120 (Bash compaction hook) | +0 % [−19, +21] | −6 % | 75 % | drop — matches the offline ceiling (≈ −9 %) |
| HE1000 (H + E1000) | −49 % [−58, −32] | −25 % [−44, −9] | 75 % | keep |
D (CodeGraph behind an output budget) was not built: E already reduces calls without an MCP, and REQ-033 showed
the MCP's own cost; G deferred as agreed.

## Pooled result (tuning + held-out; n = 14 pairs per cell)
| model | variant | Δ tokens [90 % CI] | Δ time [90 % CI] | judge acc (A) | facts (A) | cost/correct vs A |
|---|---|---|---|---|---|---|
| haiku | H-lean | −26 % [−39, −10] | −7 % [−15, +7] | 75 % (64 %) | 100 % (97 %) | −33 % |
| haiku | HE1000 | −36 % [−49, −28] | −20 % [−24, +6] | 64 % (64 %) | 98 % (97 %) | −26 % |
| sonnet-medium | H-lean | −34 % [−43, −14] | +1 % [−9, +8] | 68 % (61 %) | 96 % (94 %) | −33 % |
| sonnet-medium | HE1000 | −43 % [−50, −30] | −5 % [−8, +3] | 68 % (61 %) | 93 % (94 %) | −24 % |

Held-out only (n = 6): Sonnet H −37 % tokens, HE1000 −24 %; Haiku HE1000 −24 %, H −13 % (CI crosses 0).

## Against the acceptance criteria
- ≥ 20 % fewer tokens: met by H and HE1000 for both models (pooled), CI upper bounds below −10 %.
- ≥ 10 % less time: **not met for Sonnet** (H +1 %, HE1000 −5 %); Haiku HE1000 −20 % median but CI reaches +6 %.
  Time tracks the number of calls and output, which change little; fewer input tokens are mostly cache reads.
- ≤ 3 points accuracy loss: not provable with n = 14 (one answer = 3.5–7 points). Judge and fact coverage show no
  drop; but on held-out p3 Sonnet H-lean omitted the route-level guards (isAuthenticatedRequest) in 2/3 runs vs 0/3
  for A — a possible loss of thoroughness to watch.
- Lower cost per correct answer: met (−24 % to −33 %).
- Consistency: tokens fall on every task for HE1000; H is flat on m3/Haiku (+5 %).

## Recommendation (per model and task type)
- **H-lean — integrate for read-only exploration/research sessions and subagents** (all models): one supported flag,
  no new tool for the agent to learn, −26 % to −34 % tokens, −33 % cost per correct answer. Not a time saver for Sonnet.
  Keep the full tool set for sessions that edit, use MCP or skills.
- **HE1000 — promising, not yet integrable**: best token reduction (−36 % / −43 %) and Haiku time −20 %, but the
  pack is weak when the question names no identifiers (m1) and the evidence is 2 held-out tasks. Next step: 4–6 more
  held-out tasks before wiring it into a launcher.
- **F (output compaction), E500, E2000 — discard** for exploration: no measurable gain; F's ceiling is low because
  tool output is only ~25 % of input. (RTK stays optional for noisy build/test logs, which were not measured here.)
- **Serena / CodeGraph — stay out of defaults** (REQ-033, D-303).
- Model substitution: no variant raised Haiku to clearly above Sonnet's accuracy; not a substitution case.

## Limitations
- 6 tasks total, 2–3 runs per cell; judge noise ±7 points; fact coverage near ceiling.
- Sonnet high not re-run (budget reallocated by the owner); results apply to Haiku and Sonnet medium.
- Fixed context includes this machine's managed methodology (SKILL.md + hooks, ~3k tokens) in every variant.
