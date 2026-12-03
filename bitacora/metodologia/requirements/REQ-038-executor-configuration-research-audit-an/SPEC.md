---
id: REQ-038
status: in-progress
created: 2026-12-03
track: deep
---
# REQ-038 — Executor configuration research, audit and experimental optimization (Sonnet High, Terra High) on isolated Pictures

The verbatim [owner brief](BRIEF.md) is the authority; this file only summarizes it and records decisions.

## Problem & goal
Find, with reproducible experiments, which instructions, skills, tools and execution strategies make the Executor
implement software better on Sonnet High and Terra High. A naked agent winning is a valid result.

**Success looks like:** per model, a recommended configuration (possibly naked) backed by paired runs against E00 on
tasks mined from Pictures, confirmed on a holdout never used for tuning, with uncertainty stated.

## Scope (in)
Brief §3–§18: recovery of prior evidence, external research, static audit of pinned skills, capability
classification, per-model hypotheses, configurations E00–E10, task bank with three partitions, adaptive campaign
(phases A–H), configuration experiments (§16), independent grading, deliverables (§18).

## Out of scope
Methodology architecture, automatic configuration selection, new Executor responsibilities, production or main-branch
changes in Pictures, new paid services, global installation of any candidate skill, a second benchmark system when
the existing one can be adapted.

## Acceptance
- Every audited skill has a catalogue entry with repository commit, license, token cost, risks and status.
- Every task has a base commit, hidden tests that fail at base and pass with the reference fix, and a frozen rubric.
- Isolation probe passes before any run: no host home, later history, bitácora, hidden tests or credentials readable.
- All attempts, including failures, caps and timeouts, are in the ledger; cost per success counts them all.
- Separate result tables for Sonnet High and Terra High, with per-task results and uncertainty.
- No winner is declared from one or two runs; holdout is run once on frozen finalists.

## Recovered facts (2026-12-03)
- REQ-033/034/035/037: lean tool set L cut tokens and cost; structural MCPs and search engines added nothing.
- REQ-035 edit tasks saturated (88/88 passed), so they cannot discriminate correctness. Harder tasks are required.
- REQ-036 (A vs L on harder tasks) was interrupted on 2026-12-01 after 6 cells; its runner, isolation and grader
  under `~/dev/pictures-infra/req037-tasks/` are reusable. The runner drives Claude Code only: a Codex adapter is new.
- Claude Code 2.1.336 (`claude-sonnet-5-5`); codex-cli 0.172.0 lists `gpt-6.1-terra` and `gpt-5.6-terra` (not smoke-tested).
- `/home` has 13 GB free (98 % used).

## Decisions
See [PLAN](PLAN.md) §Approved decisions.
