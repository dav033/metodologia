---
id: REQ-034
status: done
created: 2026-11-30
track: standard
---
# REQ-034 — Lean exploration: reduce information reaching the agent

## Problem & goal
REQ-033 showed structural MCP tools add context. Its causal analysis: fixed context (~30k tokens re-sent on every
API call) is 64–78 % of cumulative input; tool output is ~25 %. New hypothesis (owner): efficiency comes from
reducing the information and operations that reach the agent, deterministically, without teaching it new tools.

**Success (per model, vs its own baseline A, paired tasks):** ≥ 20 % fewer total tokens, ≥ 10 % less total time,
≤ 3 points accuracy loss, lower cost per correct answer, consistent across tasks. A cheaper model that gains a lot
of accuracy is reported separately as model substitution, not as token saving.

## Scope (in)
- H — lean session: `--tools Bash Read Grep Glob` (supported CLI flag; fixed context 32.9k → 18.9k observed).
- E — deterministic pre-computed context pack (rg + static definitions/references + enclosing symbol), injected in
  the prompt, budgets 500 / 1,000 / 2,000 tokens; preparation time and cost counted.
- F — pilot only: PreToolUse hook (`updatedInput`, supported) wrapping Bash commands with a deterministic compactor
  (ANSI strip, dedupe, line cap with the full output saved to a file the agent can read). Offline ceiling ≈ −9 %.
- D — CodeGraph behind an output-budget proxy, only if E fails.
- Validation on 2 new held-out tasks (1 Pictures, 1 Metodología), references checked by hand.

## Out of scope
- G (compact retrieval interface), a full exploration engine, second-LLM compression, provider binary changes.

## Requirements
- R1. Every variant shall be compared with a baseline A run in the same session batch (same model, effort, snapshot).
- R2. Metrics per model × variant × task: accuracy, total/input/output tokens, peak and cumulative context, cost,
  total and preparation time, tool calls, result volume, retries, tool-use rate, cost/tokens/time per correct
  answer, with n and spread.
- R3. Stages: Haiku pilot (4 tuning tasks) → Sonnet medium on promising variants → validation on held-out tasks.
- R4. Overall spend including REQ-033 shall stay ≤ USD 33; account claude-work, stop at 90 % weekly.
- R5. Original outputs are always preserved (F saves full output; nothing hidden silently).

## Assumptions
- Sonnet medium is the working model for exploration; Sonnet high is not re-run (owner reallocated its budget).

## Clarifications
- Order? → H → E → F pilot → D. Budget? → redistribute the remaining total. Account? → claude-work only.
  Validation? → 2 new held-out tasks.
