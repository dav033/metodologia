# Metodología

File-based working method for David: requirements, approved plans, direct execution,
engineering standards, verification, project memory and bitácora.

As approved on 2026-11-23, the Scheduler, multi-agent orchestration, installed role
profiles, web UI, component gallery and remote UI/API have been removed.
Historical bitácora records remain available as files and do not authorize old runs.

```bash
uv sync
uv run bt --help
uv run bt --project PROJECT where
uv run bt --project PROJECT req new "Requirement title"
uv run bt --project PROJECT req plan REQ-NNN
uv run bt --project PROJECT plan approve REQ-NNN
uv run bt --project PROJECT index
```

Work directly in the current session after approval. See `skill/SKILL.md` and
`skill/references/execution.md`. `python install.py` installs the skill and hooks;
it does not install agent roles, servers or UI watchers.

Check the package with `uv build`; run tests with `python -m unittest discover -s tests`.
