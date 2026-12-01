---
status: approved
approved: 2026-12-01
---

# REQ-036 pilot plan

## Phase 0 and historical evidence

Reuse the private REQ-037 registry, case-mining pool, sensitivity evidence, sandboxed grader and G0 result format.
The G0 registry checksum, latest preregistration checksum and all eight file-manifest checksums match. There are 56
unique valid historical L cells and all ran on claude-luis. Preserve them as a separate descriptive stratum.
Pooling them with fresh A cells would confound tool set with account, configuration and time. Prior G0 held-out
cases are exposed to the previous program. The independent REQ-036 holdout needs fresh cases.

## Pilot

- Six cases. Use one existing development read-only case as a calibration bridge, four new multi-module edit
  cases from the verified historical pool, and one new cross-layer architecture diagnosis. The case identities
  and sensitivity evidence stay in the private infrastructure directory.
- Freeze the task prompts, base commits, hidden tests, read-only factual checklist, critical failures, grading
  rubric, selection rules and tool configurations before any model run. For edits, require two behavioral failures
  at base and two passes with the reference fix. For diagnoses, verify the cited facts against the base and reject
  deliberately incomplete or incorrect answers in the rubric smoke check. Retain positive regression checks.
  Carry forward matching verified sensitivity evidence and rerun only on effective grader or dependency changes.
- Run 6 cases × 2 efforts (Sonnet medium and high) × 2 arms (native A and lean L) = 24 scheduled cells. Pair
  each case and effort on the same account and in the same window, alternating A-first and L-first in a frozen
  order. Select claude-personal or claude-work by current headroom. Pin the CLI and verify the resolved model,
  init tool list and configuration for every cell. Pause on inconclusive quota, if a pair cannot finish in the
  same window, or if the spend reservation for the next pair cannot be made.
- Provision fresh private snapshots containing only base history. Restrict the agent runtime to the checkout
  and approved dependencies, with hidden tests, later commits, production and personal files outside its
  reach. Verify isolation before sending a task. Use equivalent fixtures and runner limits for both arms.
  Validate deterministic behavior first, then blind-review randomized artifacts with arm metadata removed,
  using the same reviewer and frozen rubric for both arms. Report correctness, regressions, quality,
  architecture and business understanding before tokens, cost, time and operational friction.
- Keep all attempts in the ledger, including infrastructure failures, caps and timeouts. A verified
  infrastructure failure may be retried once within budget; incomplete pairs stay visible. Task failures,
  timeouts and caps count in success and cost. Report paired results per effort and a historical comparison
  for the calibration case separately.

## Budget and stop

**USD 40 API-equivalent ceiling for the pilot only.** Reserve USD 1.50 per primary cell (24 × 1.50 = USD 36),
USD 2 for blind review and USD 2 for bounded preflight or retry. Historical G0 averaged USD 0.38 per cell and
USD 0.40 on development cells. Harder tasks can cost more. Keep the ledger on billed cost with reservation
before launch and halt on a cost-limit signal. Any unused allocation remains unspent unless needed within
the approved pilot ceiling and stated purpose.

A repeatable L-only critical regression pauses expansion for diagnosis. Six cases give an early failure signal
and an estimate of cost, completeness and quality. Expansion, long-session stress, tests of workflows requiring
external capabilities, and independent held-out evaluation follow in the owner-mandated order and need a budget
grounded in the pilot. MCP is outside the frozen comparison, and an external-capability scenario would require
an explicitly defined environment. The final decision applies the specification's provisional thresholds by
effort and reports uncertainty. A pilot pass is not an adoption finding.

## Approval and execution status

David approved the six-case paired pilot and USD 40 ceiling on 2026-12-01. The private offline draft now
contains the prompts, case bases, oracle provenance, scored source ranges, pair order and grading criteria.
The preflight validated eight historical edit checks and launched Claude Code 2.1.333 inside an offline
namespace with the host home and private probe file absent.

The quota endpoint returned HTTP 429 on both accounts. David confirmed available quota and selected
claude-personal. Native Claude Code authenticated in the isolated process and emitted a current quota
window on the first case. A live Bash probe confirmed the credential file, host home and outbound tunnel
socket were unavailable to Bash. The pilot runs on the approved account with an Anthropic-only TLS tunnel,
fresh single-commit snapshots and empty MCP. The current native A init reports 22 tools under this runtime.
The reviewer scores randomized artifacts without the arm or effort labels. Its positive and two negative
calibration fixtures were checked during the opening cases, before scoring the architecture diagnosis.
