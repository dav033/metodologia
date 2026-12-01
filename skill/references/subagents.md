# Subagents (D-300)

Owner decision 2026-11-23: subagents are allowed again; the Scheduler and durable orchestration stay retired (D-299).

- The current session is the coordinator: it owns requirements, the approved plan, integration, checks and the bitácora.
- Launch subagents only for work that benefits: research across sources, independent slices with disjoint files,
  or an independent audit (ideally another provider). Do the trivial lookups yourself.
- Mechanisms: the Agent tool, or headless CLIs on other accounts (`claude -p --model ... --effort ...`,
  `codex exec --sandbox read-only|workspace-write -m ...` with `CODEX_HOME`). Respect the model/account cap the
  owner set for the task and the quota caps in memory.
- **Execution priority: tool set L (D-308; evidence REQ-034/035/037).** Default every subagent and headless
  session to the lean tool set; it cuts the fixed context re-sent on every API call (~31k → ~17k tokens):
  −13…−42 % tokens and −16…−38 % cost with no measured quality loss; it does not save time.
  - Agent tool: `subagent_type: "lean"` (edits: Bash Read Edit Write Grep Glob) or `"lean-explore"` (read-only:
    Bash Read Grep Glob). Definitions live in each account's `agents/` (`~/.claude`, `~/.claude-work`,
    `~/.claude-luis`).
  - Headless: `claude -p … --tools Bash Read Edit Write Grep Glob` (read-only: `--tools Bash Read Grep Glob`);
    add `--strict-mcp-config --mcp-config '{"mcpServers":{}}'` when it needs no MCP.
  - Use the full set only when the task needs web (WebSearch/WebFetch), MCP servers, skills, notebooks or its own
    subagents — say why in the brief. Interactive sessions keep the full set.
  - Do not add search engines, indexes, MCP search or output-compression hooks on top: REQ-033/034/037 found no
    gain over L (D-303, D-307).
- Brief each one fully (goal, files it owns, conventions, checks to run, report format); subagents never spawn
  subagents and never commit unless told.
- Short-lived: one task, then done. No role sessions, no background engines, no resuming historical runs.
- Verify: read the diff, run the tests yourself; a subagent's report is a claim, not evidence.
