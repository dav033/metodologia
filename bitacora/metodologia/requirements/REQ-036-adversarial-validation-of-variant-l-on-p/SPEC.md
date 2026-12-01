---
id: REQ-036
status: in-progress
created: 2026-11-30
track: deep
---
# REQ-036 — Adversarial validation of variant L on Pictures

## Problem & goal
Owner brief (2026-11-30, session b44a8acc): try to break variant L before integrating it. Find the conditions in which
L loses correctness, quality, relevant information or architectural understanding versus the native baseline A, on
real, complex Pictures tasks. Priorities in strict order: functional correctness, task quality, no regressions,
architecture/business understanding, then tokens, cost, time, operations.

## What L is (frozen definition)
Claude Code session with only `--tools Bash Read Edit Write Grep Glob` (P1 runner `evals/bench_edit.py`, constant
`LEAN`; exploration form `--tools Bash Read Grep Glob`). No index, ranking or retrieval service. A uses the
native tool set. REQ-035 init events reported 26 tools for A, without Grep or Glob. Verify and freeze both actual
tool lists and the Claude Code version at experiment start. Both arms use empty MCP config
(`--strict-mcp-config`), deny sudo, load managed methodology (CLAUDE.md + SessionStart), and use the same
model, effort, prompt and limits within each pair. A tool-list change is a new variant.

## Adversarial focus (derived from the mechanism)
- Index staleness / invalidation (brief §7.8) does not apply: L has no index — documented as N/A, not simulated.
- Attack what L removes: subagent delegation (Task) on large multi-module work; WebSearch for external API/version
  facts; Skill/ToolSearch/MCP needs; Monitor/background for long builds/servers.
- Attack reasoning austerity: real multi-module Pictures tasks (cross-cutting features, far-from-symptom bugs,
  refactors preserving behaviour, business rules, diagnosis, integrations, tricky regressions, architecture),
  misleading names, distributed context, look-alike implementations, small details in large files, stale docs.
  Prior signal: exploration held-out p3, Sonnet H omitted route-level guards in 2/3 runs.

## Protocol (owner-mandated)
Phase 0 without inference (task mining from Pictures history with pre-fix commits, hidden oracles + rubric fixed in
advance, oracle sensitivity check, budget) → present design and budget → pilot 4–6 tasks (Sonnet medium and Sonnet
high, reported separately) → expansion → stress (long sessions) → independent held-out. Blind review, deterministic
validators first; same AI reviewer config for both arms; all attempts counted (failures, timeouts).
Acceptance (provisional): ≥25 % fewer tokens, ≥20 % lower cost per correct task, quality −3/100 at most, success
rate −3 pts at most, no extra critical failures; conditional adoption allowed.

## Constraints
- Isolated worktrees from Pictures snapshots; no production, no real customer data/credentials, no deploys.
- Accounts: run on claude-personal and/or claude-work, whichever has more headroom (owner); not claude-luis.
- Start after REQ-035 P1/P2 finish.

## Plan

See [pilot design and budget](PLAN.md). The existing G0 L runs are historical evidence. A fresh paired A/L
comparison on the approved accounts is required for the primary estimate.
