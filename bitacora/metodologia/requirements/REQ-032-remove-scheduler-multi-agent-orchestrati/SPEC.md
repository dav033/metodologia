---
id: REQ-032
status: done
---
# Remove Scheduler, multi-agent orchestration and all methodology UI

## Goal
Keep the methodology and file-based bitácora while removing orchestration overhead.

## Owner scope
David requested removing Scheduler, multiple agents and related UI; clarified that ALL
methodology UI must go, while bitácora and other methodology functions remain.
He approved the presented removal plan with "dale" on 2026-11-23.

## Acceptance
- No Scheduler, durable engine, delegate, role launcher, UI or remote server CLI commands.
- No installed generated methodology role profiles or automatic engine/UI services.
- Preserve historical project logs, requirements, decisions, artifacts and unrelated changes.
- Keep file-based requirements, approvals, plan validation/progress, memory and hooks working.
- Update packaging, installation and operating instructions; verify with tests and build.

## Limits
No commits, pushes, project worktree cleanup or unrelated project modifications.
Preserve ongoing independent user work and historical run databases.
