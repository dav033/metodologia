# Subagents (D-300)

Owner decision 2026-11-23: subagents are allowed again; the Scheduler and durable orchestration stay retired (D-299).

- The current session is the coordinator: it owns requirements, the approved plan, integration, checks and the bitácora.
- Launch subagents only for work that benefits: research across sources, independent slices with disjoint files,
  or an independent audit (ideally another provider). Do the trivial lookups yourself.
- Mechanisms: the Agent tool, or headless CLIs on other accounts (`claude -p --model ... --effort ...`,
  `codex exec --sandbox read-only|workspace-write -m ...` with `CODEX_HOME`). Respect the model/account cap the
  owner set for the task and the quota caps in memory.
- Brief each one fully (goal, files it owns, conventions, checks to run, report format); subagents never spawn
  subagents and never commit unless told.
- Short-lived: one task, then done. No role sessions, no background engines, no resuming historical runs.
- Verify: read the diff, run the tests yourself; a subagent's report is a claim, not evidence.
