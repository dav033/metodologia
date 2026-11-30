# Direct execution

Owner decisions, 2026-11-23: the Scheduler and durable multi-agent engines are retired (D-299);
short-lived subagents are allowed again under the coordinator's control (D-300, see references/subagents.md).

1. Inspect affected code, consumers, repository instructions, git status/diff and project memory.
2. For substantial work, agree on requirements and obtain approval of a concrete plan.
3. Implement in the current session. Subagents may take research, independent slices with disjoint
   files or independent audits (references/subagents.md); never start autonomous engines or a Scheduler.
4. Verify behavior with regression tests, lint, type checks and build as appropriate.
5. Preserve unrelated edits and historical records. Old runs never authorize resumption.
6. Record decisions, work, pending items and next steps in the file-based bitácora.
7. Report actual results and limitations. Commit only when requested.

There is no methodology UI, dashboard, server or remote API in this flow.
