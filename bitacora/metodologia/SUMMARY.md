# metodologia — Summary

## Current state
2026-12-03: REQ-038 (D-310) in progress — experimental optimization of the Executor (Sonnet 5.5 high, gpt-6.1-terra high) on isolated Pictures; research, skill audit, 22-task bank and isolated runner done; naked baseline on dev tasks running (looks near saturation); no skill comparison yet.

2026-11-23: owner-approved D-299 / REQ-032 removed Scheduler, durable/multi-agent execution and all methodology UI/API. Work executes directly in the current session. File-based requirements, approved plans, engineering, checks, memory and bitácora remain. Verification: 1004 tests pass (3 existing skips), direct smoke and package build pass; inherited lint findings remain. No commit/push.

## Purpose
David's file-based engineering working method: clarify requirements, approve a plan, execute directly, verify behavior and record durable project memory.

## Next
Continue normal work directly. Existing run records are historical and never authorize restarting removed engines. Disk cleanup of other project worktrees/dependencies is separate and has not been performed.
