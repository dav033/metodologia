# REQ-032 — Verified removal

Owner approved removing Scheduler, multi-agent orchestration and ALL methodology UI while retaining file-based methodology.

## Delivered
- Removed Scheduler M1–M6, durable/composition/supervisor execution, delegated role launchers, local/remote UI/API and component-gallery source.
- Removed associated CLI commands and startup hooks; direct plans, requirements, approvals, rounds, indexes, memory and subscription/sequential relay tools remain.
- Stopped, disabled and removed seven local user unit definitions (web, remote API, tunnel, durable engine, retention service/timer and old Pictures monitor).
- Removed 40 generated installed role definitions across configured accounts, preserving other agent tools and independent user sessions.
- Rebuilt editable local installation; it exposes eight retained executables. DBOS and its dependency chain were removed from the lockfile and project environment.
- Preserved historical bitácora/run data and unrelated user edits. No commit or push.

## Verification
- `python -m unittest discover -s tests`: PASS, 1004 tests, 3 existing skips, 88.215 s. Includes preserved planner tests; historical minimum test-count floor retained.
- Direct workflow smoke after final import ordering: PASS, 5 tests, 3.242 s.
- `uv build`: PASS, wheel and sdist generated.
- Python syntax/compile checks: PASS.
- Ruff for newly authored implementation and direct test/fixture files: PASS.
- Existing-file lint has pre-existing findings; baseline before modification was 57 findings across inspected files, reduced to 39 after removing four introduced import-order findings. This is not a repository-wide lint-clean claim.
- `git diff --check`: PASS.
- Local retired services and installed Scheduler/role executable entry points: absent.

## Test migration
Tests exclusively exercising removed facilities were retired with those facilities. Mixed files retain file-based CLI, package/install, hooks, subscription, audit evidence and memory checks; obsolete UI/role assertions were replaced by explicit absence checks. Preserved behavior regressions found during migration (Markdown complexity/dependency parsing) were fixed rather than weakening their assertions.

## Boundaries
No project worktree/dependency cleanup, provider change or external deployment was performed. Historical release copies, run databases and project evidence remain intact. Existing unrelated project agents were not interrupted.
