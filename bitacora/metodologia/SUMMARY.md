# metodologia — Summary

## Current state
2026-12-04: REQ-038 (D-310, D-311, D-312) in progress — Executor experiments (Sonnet 5.5 high, gpt-6.1-terra high) on isolated Pictures. Skill screening done for Sonnet and nearly done for Terra; Sonnet selection done (success nearly saturated; minimal-instructions and ponytail configs look cheaper, preliminary); Claude spend USD 32.50 of 135; Owner relaunched Terra and moved the Claude report checkpoint to USD 60 (D-313); Terra then paused by the owner; gpt-6.2-sol medium tried (5 runs) and paused too; only Sonnet continues; ex-12 repetitions and 10 new audited discrimination tasks queued. No final comparison yet.

2026-11-23: owner-approved D-299 / REQ-032 removed Scheduler, durable/multi-agent execution and all methodology UI/API. Work executes directly in the current session. File-based requirements, approved plans, engineering, checks, memory and bitácora remain. Verification: 1004 tests pass (3 existing skips), direct smoke and package build pass; inherited lint findings remain. No commit/push.

## Purpose
David's file-based engineering working method: clarify requirements, approve a plan, execute directly, verify behavior and record durable project memory.

## Next
Continue normal work directly. Existing run records are historical and never authorize restarting removed engines. Disk cleanup of other project worktrees/dependencies is separate and has not been performed.
