# giga-orquestador — Decision log

_Append-only. Newest at the bottom. Never delete or rewrite an entry: when a decision changes, add a new one
with `Supersedes: D-xxx` and edit only the old entry's `Status` line to `Superseded by D-yyy`._

<!-- Entry format:
## D-001 — <short title>
- **Date:** YYYY-MM-DD · **Status:** Accepted | Superseded by D-xxx | Reverted
- **Context:** why this came up
- **Decision:** what we chose
- **Alternatives:** option — why rejected
- **Consequences:** + good / − cost or risk
- **Source:** [day log](YYYY-MM/Wn/YYYY-MM-DD.md) · REQ-xxx (if any)
-->

## D-001 — Planner v0.1 lives in a new isolated repo
- **Date:** 2026-11-23 · **Status:** Accepted
- **Context:** no existing Giga Orquestador repo; metodología removed its Scheduler today (D-299).
- **Decision:** `~/dev/giga-orquestador`, TypeScript on Node 24 (native type stripping), zod + vitest only; local git, no remote.
- **Alternatives:** Pi extension — ties v0.1 to Pi's lifecycle; inside metodología — contradicts D-299.
- **Consequences:** + no coupling; − not yet wired to a real Scheduler/Runner.
- **Source:** [day log](2026-11/W5/2026-11-23.md)

## D-002 — Gates are TypeScript code; CLI hooks/flags only defense in depth
- **Date:** 2026-11-23 · **Status:** Accepted
- **Context:** Claude/Codex hooks are fail-open by default and cannot see launch/publish boundaries.
- **Decision:** `before_explorer_launch`, `after_explorer_result`, `before_task_publish` in `src/gates.ts` with a deny-only hook registry; explorers run with tool removal (`--tools Read,Grep,Glob`) or `--sandbox read-only`.
- **Alternatives:** PreToolUse hooks as gates — fail-open, observation only for our boundaries.
- **Consequences:** + enforceable, testable; − real Scheduler must re-check receipts itself.
- **Source:** [research](research/hooks-and-tools.md)

## D-003 — Skills rewritten, not vendored
- **Date:** 2026-11-23 · **Status:** Accepted
- **Context:** obra/superpowers and addyosmani/agent-skills (MIT) are interactive/execution-oriented.
- **Decision:** four own skills (requirements-challenge, context-investigation, progressive-planning, plan-verification) adapted from them, attribution in THIRD_PARTY_NOTICES.md; mechanical verification in code.
- **Consequences:** + small, fit for batch planner; − no upstream updates.
- **Source:** [research](research/skills.md)
