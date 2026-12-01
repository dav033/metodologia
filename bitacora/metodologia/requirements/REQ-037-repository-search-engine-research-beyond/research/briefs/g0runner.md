NAME = g0runner. Build the paid-run harness for REQ-037 gate G0 and pre-register it. Read first: research/tournament.md
§4 (G0, P1 pilot), research/mining.md, research/auditor.md §4, ~/dev/pictures-infra/req037-tasks/{registry.json,
grade.py}, and the existing runner ~/dev/metodologia/evals/bench_edit.py (reuse its logic; DO NOT edit files under
~/dev/metodologia — it is a public repo; write everything under ~/dev/pictures-infra/req037-tasks/g0/).
1. Pre-registration (g0/PREREG.md, write BEFORE any run, then sha256 it into g0/PREREG.sha256): exclusion rule for
   under-specified tasks (decided mechanically and arm-independently, e.g. a task where L fails in all runs of both
   models is reported separately, never dropped silently), handling of the same-module held-out cluster, primary
   metrics (calls, billed = total_cost_usd and billing formula, tokens, wall time), the ceiling computation
   (copy ~/bitacora/metodologia/requirements/REQ-037-repository-search-engine-research-beyond/scripts/audit/ceiling.py
   and adapt it; keep1/all; used-range extraction from streams for gate G1), and the G0 pass rule (median keep1 billed
   ceiling ≥ 25 % read-only, ≥ 15 % edit, gated separately).
2. Runner g0/run_g0.py: variant L exactly as frozen (`--tools Bash Read Edit Write Grep Glob` for edit,
   `--tools Bash Read Grep Glob` for read-only), `--strict-mcp-config` with empty MCP, sudo denied, BITACORA_ROOT in a
   temp dir, BITACORA_ATTEMPT=1, `--max-budget-usd 3`, timeout 1500 s, worktrees under /tmp/req037-g0/ removed after
   grading, node_modules symlink as in bench_edit.prepare. Models: sonnet-medium (sonnet, effort medium) and
   sonnet-high. Account selection by env ACCOUNT=personal|work (personal = unset CLAUDE_CONFIG_DIR; work =
   CLAUDE_CONFIG_DIR=~/.claude-work); never claude-luis. Quota guard before each run with
   ~/dev/metodologia/skill/scripts/bt_quota_live.py read_row: stop when that account's five_hour ≥ 99 % or weekly ≥ 98 %
   (on http_429 reuse the last good reading); resumable (skip cells already in results.jsonl). Grading: edit tasks via
   grade.py (hidden tests restored after the session); read-only tasks via mechanical fact-checklist coverage from
   gold (plus store the answer for a later blind rubric). Results: g0/results.jsonl + streams/ + diffs/.
3. Smoke test: exactly ONE edit task × sonnet-medium on ACCOUNT=work, check grading and metrics end-to-end, fix bugs.
   Do not launch the full G0 (the coordinator does). Report: research/g0runner.md (≤ 120 lines) with the exact
   command to launch the full G0 and expected cost.
