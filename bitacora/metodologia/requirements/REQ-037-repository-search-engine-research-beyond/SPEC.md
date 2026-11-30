---
id: REQ-037
status: in-progress
created: 2026-11-30
track: deep
---
# REQ-037 — Repository search engine research beyond tool pruning

## Problem & goal
Owner brief (2026-11-30, session a382bed0, pasted mission "Investigación autónoma y desarrollo de un motor de
búsqueda eficiente"): discover, by research and reproducible experiments, whether any repository-search architecture
reduces tokens, time and cost per correct task **beyond what tool pruning (variant L) already gives**, without
quality loss. No architecture is pre-decided; "keep L and native tools" is an acceptable outcome.

**Success looks like (provisional, vs L):** ≥ 15 % fewer tokens, ≥ 10 % less total time, lower cost per correct
task, quality −3/100 at most, success rate −3 pts at most, no extra critical failures, benefit on held-out tasks.
Conditional activation (per model / task type / repo) allowed.

## Frozen reference: variant L (tool pruning) — not a search engine
- Definition: Claude Code 2.1.332, `claude -p … --tools Bash Read Edit Write Grep Glob` (exploration-only form:
  `--tools Bash Read Grep Glob`). Constant `LEAN` in `~/dev/metodologia/evals/bench_edit.py`; git tag
  **`variant-L-v1`** → af61f34e4 in `~/dev/metodologia` (bench_edit.py sha256 f6c8cd2a400ff13d…).
- Tool set verified from stream `init` events (P1 Sonnet medium): A has 26 tools — Bash, CronCreate/Delete/List,
  DesignSync, Edit, EnterWorktree, ExitWorktree, ListAgents, McpTaskCheck, Monitor, NotebookEdit, PublishPlugin,
  PushNotification, Read, RemoteTrigger, ReportFindings, ScheduleWakeup, SendMessage, ShareOnboardingGuide, Skill,
  Task, TaskStop, ToolSearch, WebSearch, Write. L has 6: Bash, Edit, Glob, Grep, Read, Write. So L **removes 22**
  and **adds Grep and Glob**, which A does not expose in this build (A searches through Bash).
- Shared harness for A and L: `--strict-mcp-config` with no MCP, sudo denied, `BITACORA_ATTEMPT=1`, managed
  methodology loaded, same model/effort/prompt/limits.
- Results kept: REQ-034 REPORT (exploration), REQ-035 REPORT (edit P1/P2). Activated independently of any searcher:
  a searcher variant is always "L + S<n>", compared first against L.

## Variants
A (default tools) · L (frozen) · S<n> (searcher without L, only when needed to isolate) · L+S<n> (main comparison).
Prior candidate already measured: E1000 context pack (REQ-034) — HE1000 −43 % tokens vs A on Sonnet medium
exploration, i.e. ≈ −10…−15 % vs H; never tested on edit tasks.

## Phases (autonomous unless marked ⛔ = needs owner approval)
0. Freeze L (done), research (6 tracks: academic, GitHub, deterministic algorithms, harness, our traces; evidence
   audit afterwards), source registry under `research/`.
1. Architecture tournament (defender/refuter per candidate), selection with explicit criteria; discarded kept.
2. Minimal prototypes reusing existing tools; offline evaluation on historical queries and real repo states
   (recall, output size, latency, index cost, staleness: new/deleted/renamed files, worktrees).
3. ⛔ Paid pilot L vs L+S on existing edit/exploration tasks (claude-work / claude-personal only) — budget asked first.
4. ⛔ Adversarial validation on Pictures (merged with REQ-036 design: hidden oracles, rubric, held-out), Sonnet
   medium + Sonnet high.
5. Report: deliverables 1–17 of the brief, recommendation, integration strategy.

## Constraints
- Paid runs never on claude-luis. Research agents run on claude-personal (`research/lanzar.sh`).
- claude-luis (coordinator) pauses at 86 % of its 5 h window (`~/dev/pictures-infra/cuota/vigilar-luis.sh`).
- No production, no customer data, no private Pictures code to unauthorized providers; external code inspected
  before running; supported Claude Code mechanisms only (no binary patches, no private auth).
- Quality first: a critical failure invalidates a run regardless of savings.
