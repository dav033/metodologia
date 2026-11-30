# Planner v0.1 — hooks, CLI flags and deterministic libs (research)

Date: 2026-11-23. Machine: Node v24.21.0, Claude Code 2.1.331, codex-cli 0.171.0.
Method: `claude --help`, `codex exec --help`, `codex features list`, `npm view`, official docs downloaded with curl
(sources below) and **three real smoke runs** (marked `[VERIFIED]`). Everything not marked `[DOC]`/`[VERIFIED]` is inference.

Sources
- https://code.claude.com/docs/en/hooks (hooks reference), /docs/en/headless, /docs/en/cli-reference
- https://developers.openai.com/codex/hooks , /codex/noninteractive , /codex/agent-approvals-security
- https://nodejs.org/docs/latest-v24.x/api/sqlite.html

---------------------------------------------------------------------------------------------------

## 1. Claude Code (`claude -p`)

### 1.1 Hook events `[DOC]`
Names present in the hooks reference: SessionStart, Setup, UserPromptSubmit, UserPromptExpansion, **PreToolUse**,
PermissionRequest, PermissionDenied, **PostToolUse**, PostToolUseFailure, PostToolBatch, Notification,
**SubagentStart**, **SubagentStop**, TaskCreated, TaskCompleted, Stop, StopFailure, TeammateIdle, InstructionsLoaded,
ConfigChange, CwdChanged, FileChanged, WorktreeCreate/Remove, PreCompact, PostCompact, PreModelSwitch,
PostModelSwitch, Elicitation, ElicitationResult, SessionEnd, MessageDisplay, DirectoryAdded.

### 1.2 How a hook blocks `[DOC]`
- Command hook, **exit code 2** + reason on stderr → blocks (only on events that "Can block"). Table "Exit code 2
  behavior per event": PreToolUse = blocks the call; UserPromptSubmit = blocks prompt; Stop/SubagentStop = forces the
  agent to keep working; PostToolBatch = stops the loop; TaskCreated/TaskCompleted = rolls back.
  **Cannot block:** PostToolUse/PostToolUseFailure (tool already ran; stderr shown to Claude), SubagentStart (stderr to
  user only), SessionStart, SessionEnd, Notification, PermissionRequest (use JSON decision instead).
- Exit 0 + JSON on stdout: `{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"..."}}`
  (values allow/deny/ask/defer). Top-level `{"decision":"block","reason":"..."}` for UserPromptSubmit/PostToolUse/Stop/SubagentStop etc.
  Exit 2 on PreToolUse stays blocked even if JSON says "allow".
- **Fail-open by default:** exit 1 / crash / missing script / timeout = non-blocking error and the action proceeds.
  Docs: "If your hook is meant to enforce a policy, use exit 2." Add `"onFailure": "block"` on the hook
  (Claude Code ≥ 2.1.295) to fail closed. A timed-out PreToolUse hook does NOT block unless `onFailure:"block"`.
- Hook types: `command`, `http`, `prompt`, `agent`, `mcp_tool` (the last three are LLM/tool based = not deterministic).
- Inputs on stdin (JSON): session_id, transcript_path, cwd, permission_mode, hook_event_name, tool_name, tool_input, tool_use_id.

### 1.3 Hooks work in `claude -p` `[VERIFIED]`
Smoke test (cwd `/tmp/rs1/t`): `claude -p ... --settings /tmp/rs1/settings.json --setting-sources "" --tools "Read,Grep,Glob"
--permission-mode plan --max-turns 4 --max-budget-usd 0.30 --no-session-persistence --output-format json` with a
PreToolUse/Read hook (`exit 2`, `onFailure:"block"`). Result: the hook received the JSON, Read was blocked, the model
reported "BLOCKED by planner gate", `permission_denials` was populated, cost $0.0236, exit code 0 (**a blocked tool
call is NOT a process failure** — the planner must inspect `permission_denials`).
Notes:
- `--settings <file-or-json>` is additive; `--setting-sources ""` (empty) skips user/project/local settings
  (so the user's own hooks/permissions don't leak in), `--settings` still applies.
- `-p` skips the workspace trust dialog; settings-file hooks run under `-p` (trust rule in hooks doc §Workspace trust:
  non-interactive sessions run them). Project **subagent frontmatter** hooks do NOT run in -p unless trusted.
- stdin: pass `</dev/null` (otherwise "no stdin data received in 3s" warning/delay).
- `--bare` skips hooks AND does not read OAuth/keychain (strictly `ANTHROPIC_API_KEY`) → **unusable on a subscription**
  and defeats hooks. `--safe-mode` also disables hooks. Do not use either.
- `--restricted` (new): removes Bash/code-running tools and WebFetch, ignores user/project/local settings, confines file
  tools to the working dirs, refuses bypassPermissions. Not run here; candidate as an extra layer (unverified with OAuth).

### 1.4 Forcing a READ-ONLY Explorer `[DOC]+[VERIFIED]`
Layered, strongest first:
1. `--tools "Read,Grep,Glob"` — whitelist of **built-in tools available** (`""` = none). Edit/Write/Bash simply don't exist.
   (`--allowedTools` only means "run without prompting"; it does NOT remove tools. `--disallowedTools` removes/denies.)
2. `--permission-mode plan` (also `dontAsk` = deny anything not pre-approved) + `--permission-prompts none`
   (anything that would prompt is auto-denied; listed in `--help`).
3. `--disallowedTools "Bash Edit Write NotebookEdit WebFetch WebSearch Agent"` as belt-and-braces; deny rules win over allow.
4. `--strict-mcp-config` (with no `--mcp-config`) so no MCP server tools sneak in; `--disable-slash-commands`.
5. `--add-dir` only for dirs to be explored; cwd = the repo/worktree under analysis.
6. PreToolUse hook via `--settings` that allow-lists tool+path (e.g. Read only under the repo root) — deterministic
   code, exit 2, `onFailure:"block"`.
Caveat: if Bash is exposed, plan mode alone is a *permission prompt* policy, not an OS sandbox. Keep Bash out of
`--tools`. Claude Code has no OS-level read-only sandbox flag in `--help`.

### 1.5 Budget / turns / structured output `[DOC]+[VERIFIED]`
- `--max-turns N` and `--max-budget-usd X`: **print mode only**. Budget is a client-side estimate, "spend can pass the
  cap, so leave headroom"; subagent spend counts. On a subscription the cost is a notional estimate, not billing.
- `--json-schema '<json>'` (print only) + `--output-format json` → final object has `structured_output`
  `[VERIFIED: {"answer":"ok"}, subtype success, cost $0.0098]`. If the model fails to comply the field is **absent**
  → code must check it, then re-validate with zod (the CLI treats `format` as annotation only; no client-side format validation).
- `--output-format json` top-level keys observed `[VERIFIED]`: `type, subtype, is_error, result, structured_output(if schema),
  session_id, num_turns, duration_ms, duration_api_ms, stop_reason, terminal_reason, total_cost_usd, usage, modelUsage,
  permission_denials, subagent_stats, safety_stops, api_error_status, uuid, ...`.
  `modelUsage["claude-sonnet-5-5"]` = `{inputTokens, outputTokens, cacheReadInputTokens, cacheCreationInputTokens, costUSD, contextWindow, ...}`.
  Subtypes: `success`, and error ones (docs mention `error_max_*`; check `is_error`/`subtype`/`terminal_reason`).
- `--output-format stream-json` (+ `--verbose`, `--include-hook-events`) gives per-event NDJSON incl. `permission_denied`
  system messages and hook lifecycle — **observation** only.
- Other useful flags: `--model claude-sonnet-5-5`, `--effort`, `--fallback-model`, `--no-session-persistence`,
  `--session-id <uuid>`, `--exclude-dynamic-system-prompt-sections`, `--system-prompt`, `--append-system-prompt`.
- Gotcha: user-level `CLAUDE.md`/skills still load unless isolated (this machine's Aye/metodologia instructions
  leak into runs; Codex smoke reply came back as `"Aye ok"`). Use `--setting-sources ""`, `--disable-slash-commands`,
  and an explicit `--system-prompt`; verify CLAUDE.md leakage with a test before relying on it.

---------------------------------------------------------------------------------------------------

## 2. Codex CLI (`codex exec`, 0.171.0)

### 2.1 Flags `[VERIFIED via codex exec --help]`
`-m/--model`, `-s/--sandbox <read-only|workspace-write|danger-full-access>`, `-C/--cd <DIR>`, `--json` (JSONL events),
`--output-schema <FILE>` (file path, not inline), `-o/--output-last-message <FILE>`, `--ephemeral`, `--skip-git-repo-check`,
`--ignore-user-config`, `--ignore-rules`, `--strict-config`, `-c key=value` (TOML override), `-p/--profile`, `--enable/--disable <feature>`,
`--dangerously-bypass-hook-trust`, `--dangerously-bypass-approvals-and-sandbox`, `--approve-for-me`, `--trust`.
There is **no** max-turns / max-budget flag in `codex exec --help`; budget must be enforced by the planner (timeout + kill,
token accounting from `turn.completed.usage`).
Docs: "By default, codex exec runs in a read-only sandbox." (still pass `--sandbox read-only` explicitly). OS-enforced
sandbox (Seatbelt/Landlock/bwrap), network off by default `[DOC agent-approvals-security]`. This is a genuine
**enforcement** layer, stronger than Claude's.

### 2.2 Smoke run `[VERIFIED]`
`codex exec --ephemeral --skip-git-repo-check --sandbox read-only -m gpt-6.1-terra --json --output-schema schema.json -C /tmp/rs1/t "…" </dev/null`
→ exit 0; model `gpt-6.1-terra` accepted; JSONL events: `thread.started`, `turn.started`, `item.completed`
(`agent_message`, text = JSON string conforming to schema), `turn.completed{usage:{input_tokens,cached_input_tokens,
output_tokens,reasoning_output_tokens}}` (**no cost field**; compute from tokens or just count tokens). Docs also list
`turn.failed`, `error`, `item.*` (command_execution, etc.).
Gotchas seen: global `~/.codex/AGENTS.md` leaked ("Aye ok") → use `--ignore-user-config`/`--ignore-rules` (auth still
uses CODEX_HOME) and check; MCP 402 errors on stderr from the user's config are noise (`--ignore-user-config` avoids them).
Always `</dev/null` (else "Reading additional input from stdin...").

### 2.3 Codex hooks `[DOC]` (not executed here)
Yes, Codex has hooks (feature key `hooks`; `codex_hooks` alias). Events: **PreToolUse, PermissionRequest, PostToolUse,
PreCompact, PostCompact, UserPromptSubmit, SubagentStart, SubagentStop, Stop, SessionStart, SessionEnd, Interrupt,
PreModelRequest, PostModelRequest**. Config: `~/.codex/hooks.json`, `[hooks]` in config.toml, `.codex/hooks.json`
(trusted projects only), `/etc/codex/hooks.json`, `requirements.toml` (managed).
Blocking: PreToolUse returns `permissionDecision:"deny"` + reason (or `decision:"block"`, or **exit code 2** + stderr);
PostToolUse `continue:false` replaces the result. Covers Bash/unified exec, apply_patch, MCP tools.
Caveats: **non-managed hooks must be reviewed/trusted by hash** (skipped otherwise) →
`--dangerously-bypass-hook-trust` for automation or managed `requirements.toml`; docs state "A PreToolUse error,
timeout, or malformed response can let the tool run" (**fail-open**, no `onFailure` equivalent documented). Whether hooks
fire under `codex exec` specifically is not stated explicitly in the pages read; **test before relying on it**
(`--ignore-user-config` may also drop `$CODEX_HOME/hooks.json`; unknown).

---------------------------------------------------------------------------------------------------

## 3. Observation vs enforcement

| Mechanism | Claude | Codex | Class |
|---|---|---|---|
| `--tools` whitelist | removes tools from the model | n/a | **Enforcement** (capability removal) |
| `--sandbox read-only` | n/a | OS sandbox | **Enforcement** (OS level) |
| `--permission-mode plan/dontAsk`, `--permission-prompts none` | deny-by-policy | `approval_policy` | Enforcement of *permission prompts*, not an OS jail |
| `--max-turns`, `--max-budget-usd` | stops run; budget is an estimate, can overshoot | none | Enforcement (soft for budget) |
| `--json-schema` / `--output-schema` | schema-guided; field absent on failure | schema-guided final message | **Not trustworthy alone** → re-validate in code (observation + hint) |
| PreToolUse hook exit 2 / deny | blocks; fail-open unless `onFailure:"block"` | blocks; fail-open; needs trust | Enforcement *in-run*, only if hook is reliable |
| PostToolUse, SubagentStart/Stop(observe), SessionEnd, Notification | cannot block | PostToolUse can only replace result | **Observation** |
| `stream-json`/`--json` events, `total_cost_usd`, `usage`, `permission_denials` | yes | `turn.completed.usage` | **Observation** (post hoc audit/telemetry) |
| prompt/agent/mcp hooks | LLM judged | — | Non-deterministic; avoid for gates |

Key facts: (a) none of the CLI hooks can gate "launch the Explorer" or "publish the task" — those are *our* process
boundaries; (b) hooks are fail-open by default; (c) a blocked tool call yields exit code 0, so success ≠ compliance.

## 4. Our 3 gates — recommended placement

All three as **pure TypeScript functions in the planner process**, returning `{ok:true}|{ok:false,reasons[]}` and
throwing/aborting the pipeline on failure. CLI features are *defense in depth* and *telemetry*, never the gate.

1. **before_explorer_launch** (code only; no CLI equivalent):
   zod-validate the ExplorerRequest (provider, model ∈ {claude-sonnet-5-5, gpt-6.1-terra}, cwd inside allowed roots,
   prompt template id, budget/turn/timeout limits, allowed tool set from a code constant). Build argv from a typed
   builder (never string-concatenate): Claude → `--tools Read,Grep,Glob --permission-mode plan --permission-prompts none
   --setting-sources "" --settings <generated deny-hook json> --strict-mcp-config --max-turns N --max-budget-usd X
   --no-session-persistence --output-format json --json-schema …`; Codex → `--sandbox read-only --ignore-user-config
   --ignore-rules --ephemeral --json --output-schema file`. Spawn with `spawn(argv)`, no shell, `stdin=ignore`, hard
   wall-clock timeout + kill, minimal env. Check global concurrency/budget ledger before spawning.
   Delegated to CLI: tool removal, sandbox, turn/budget caps, an optional PreToolUse path allow-list hook (exit 2,
   `onFailure:"block"`, the hook script itself is our TS/Node file, reused for both gates logic).
2. **after_explorer_result** (code):
   check exit status, `is_error`, `subtype`, `terminal_reason`, `stop_reason`; **non-empty `permission_denials` ⇒ flag
   run**; parse `structured_output` (Claude) / last `agent_message` (Codex) and re-validate with the zod schema;
   verify evidence (file paths cited exist under cwd, line ranges valid, no write attempts in stream/JSONL, git
   status of the explored tree unchanged — cheap read-only-ness proof); record cost/usage into the ledger. Never
   trust the model's own claims of compliance.
3. **before_task_publish** (code):
   zod-validate the Task (ids unique, `dependsOn` exist, no cycles via Kahn, paths within the repo allow-list,
   acceptance criteria non-empty, estimated budget ≤ remaining, only from validated Explorer facts), plus
   authorization checks (project/risk class allowed to be queued). Publish through a single function that *requires* a
   `GateReceipt` produced by this check (type-level: `publish(task: Validated<Task>)`), so bypass is a compile error.

Also write each gate decision as an append-only audit record (the "observation" half), including the CLI's
`total_cost_usd`/`modelUsage`/Codex `usage`.

---------------------------------------------------------------------------------------------------

## 5. Deterministic libraries `[VERIFIED: npm view …]`

| Package | Version | License | Verdict |
|---|---|---|---|
| zod | 4.6.7 | MIT | **Use.** `z.toJSONSchema(schema,{io:'input'})` exists `[VERIFIED]` (draft-2020-12; `.strict()` ⇒ `additionalProperties:false`). One schema → runtime validation + JSON Schema for `--json-schema`/`--output-schema`. Zero runtime deps. |
| ajv | 8.20.0 | MIT | **Skip** (4 deps) — zod validates; only needed to validate against *foreign* JSON Schemas. |
| graphology | 0.26.0 | MIT | Skip (graph lib, 1 dep, overkill). |
| @dagrejs/graphlib | 4.0.7 | MIT | Skip (has `alg.topsort/isAcyclic`, but we need cycle *reporting* + determinism anyway). |
| toposort | 2.0.2 | MIT | Skip (unmaintained; ~60-line Kahn with sorted queue gives deterministic order and the cycle members). |
| vitest | 5.1.1 | MIT | **Use (dev).** engines node `^22.12 || ^24 || >=26`; peer `@types/node ^22 || >=24`, vite `^6.4–^8`. Brings vite + 13 deps (dev only). |
| typescript | 7.0.2 | Apache-2.0 | Dev. (v7 = new native compiler; verify toolchain compat, else pin 5.x/6.x.) |
| tsx | 4.23.15 | MIT | Optional dev runner; Node 24 can also run `.ts` natively with type stripping (erasable syntax only) — verify for your tsconfig. |
| @types/node | 26.6.6 | MIT | Dev — match to Node 24 line (`@types/node@24`). |
| write-file-atomic | 8.0.0 | ISC | Skip; atomic write = 8 lines (below). |
| better-sqlite3 | 13.2.0 | MIT | Skip (native addon). |

Kahn's algorithm (~40–60 LOC): in-degree map, queue sorted lexicographically for determinism, return
`{order}|{cycle: ids remaining}`; trivial to property-test with vitest. No graph dep needed.

### Persistence in Node 24
- `node:sqlite` `[VERIFIED]` `require('node:sqlite')` works on v24.21.0 **without flag and without a warning**
  (created `:memory:` `DatabaseSync`, ran `exec`). Docs (v24.x): **Stability 1.2 – Release candidate**; "no longer behind
  `--experimental-sqlite` but still experimental" (since v23.4/24 line). API: `DatabaseSync`, `StatementSync`, `Session`,
  `backup`. Synchronous, WAL possible, transactions give crash-safe atomicity + queryable audit/ledger.
- JSON files + atomic rename (write temp in same dir → `fh.sync()` → `rename`) are enough for small, single-writer state
  (current plan, ledger snapshots) and diff-friendly in git/bitácora.
- **Recommendation:** v0.1 = **JSON files (temp+fsync+rename) for plan/task state + append-only JSONL for the audit
  trail/gate decisions**, behind a tiny `Store` interface. Move to `node:sqlite` only if we need concurrent writers,
  queries over runs/cost, or the Scheduler queue lives in the same process. Keep `Store` interface so swap is local.

## 6. Minimum dependency set
- runtime: **zod** (only). Everything else = `node:` built-ins (`node:child_process` spawn, `node:fs/promises`,
  `node:crypto`, `node:test`-free).
- dev: **vitest**, **typescript**, **@types/node@24** (tsx optional).
- Hand-written: Kahn topo sort + cycle report, atomic JSON write, argv builders for both CLIs, JSONL/`stream-json` parser.

## 7. Open items to verify before coding (not done here)
1. Do Codex hooks fire under `codex exec`, and with `--ignore-user-config`? (smoke test with a PreToolUse deny hook +
   `--dangerously-bypass-hook-trust`).
2. `claude -p --restricted` on subscription OAuth (does it still authenticate? docs target eval harnesses).
3. Exact `subtype`/`terminal_reason` values for max-turns / max-budget hits (force a tiny `--max-turns 1`).
4. CLAUDE.md/skill leakage under `--setting-sources ""` (and Codex `~/.codex/AGENTS.md` under `--ignore-user-config`).
5. TypeScript 7 + vitest 5 compatibility on Node 24 in a fresh scaffold.
Test artifacts: `/tmp/rs1/` (hook.sh, settings.json, t/out.json, t/out2.json, t/cx.jsonl).
