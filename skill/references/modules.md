# Preserved modules

- Core CLI: project files, identifiers, indexes, requirements, plan approval and hooks.
- `bt_planner`: pure PLAN.json validation, classification, revisions and quality checks.
- `bt_knowledge`: persistent project knowledge, ingestion, queries and exports.
- Account, subscription and sequential relay utilities remain independent of project orchestration.

Scheduler M1–M6, composition runtime, durable execution, delegated role sessions and methodology UI/API
were removed by owner-approved D-299 / REQ-032 on 2026-11-23. Do not restore them implicitly.
