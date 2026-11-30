NAME = microskill. Implement and gate prototype P2 (research/tournament.md §4 "P2 — Repo validation facts") and the
C2 probe, offline. Read research/tournament.md §3 C2, C8 and §4 P2 first.
1. Write a deterministic generator (~/dev/pictures-infra/req037-tasks/p2/validation_facts.py, stdlib only) that reads a
   repo (pytest.ini/pyproject [tool.pytest]/unittest layout/package.json scripts/tsx test scripts, installed modules
   such as whether pytest is importable) and emits ≤3 lines like "Tests: `python -m unittest discover -s tests -t .`;
   pytest is not installed." No model calls.
2. Gate G2: from the existing L streams in ~/dev/metodologia/evals/results/edit-REQ-035-*/streams, list the validation
   commands that failed for setup reasons (e.g. "No module named pytest") and the command that then succeeded, per
   task; check the generator output for worktrees of t1, h1, t3 (Metodología) and Pictures matches the succeeding
   command in 100 % of cases. Count affected calls / total calls. Measure the generator's token size (≈chars/4;
   must be ≤100 tokens). Create worktrees under /tmp/req037-p2/ from ~/dev/metodologia at commit af61f34e4 (sparse,
   skip bitacora/) and from ~/.cache/metodologia-bench/REQ-033/pictures at 5f9104980; remove them after.
3. C2 probe: single-call fixed-context probe on claude-personal (your own config; tiny cost): run
   `claude -p "di ok" --model haiku --output-format stream-json --verbose --strict-mcp-config --mcp-config <empty>`
   with `--tools Bash Read Edit Write Grep Glob` vs `--tools Bash Read Edit Write` (2 runs each), from an empty temp
   dir, and report the first-call input+cache tokens. Then compute expected Δ tokens/billed for L edit runs as in
   research/auditor.md finding 4.
Report: research/microskill.md (≤150 lines). Do not touch ~/dev/metodologia files.
