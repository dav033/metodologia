# REQ-035 — Context-management research (2026-11-30): evidence, feasibility, candidates, budget

Phases done without new inference: external research (4 read-only research subagents, sources below), feasibility
audit of Claude Code 2.1.332 / Codex 0.172 hooks, offline replays on captured traces (REQ-033/034 streams and 30 long
local Claude Code sessions). No paid run yet. Evidence classes: ACAD (academic, public code+data), IND (independent
reproducible benchmark), VEND (vendor/sponsor benchmark), ISO (isolated compression test), ANEC (anecdotal), UNV.

## 1. Verified inventory
| ref | exists | what it really is | class |
|---|---|---|---|
| arXiv 2508.21433 "The Complexity Trap" (JetBrains/TUM, DL4C@NeurIPS'25) | yes | Observation masking (keep last M=10 tool observations, older → "N lines omitted"; reasoning/actions kept) ≈ LLM summarization at ~50 % lower cost on SWE-bench Verified (500 tasks, SWE-agent, Qwen3/Gemini Flash; no Claude/GPT); solve rate unchanged in 4/5 setups, −4 pts Gemini thinking. Cost vs an uncached raw baseline; cache invalidation not measured (repo comment: every history change re-caches everything). | ACAD |
| github JetBrains-Research/the-complexity-trap | yes (MIT, SWE-agent fork, 4 commits) | history processor rewriting the message list before every LLM call — needs ownership of the request loop | ACAD code |
| JetBrains blog 2025-12 | yes | write-up of the same study | VEND/ACAD |
| mksglu/context-mode | yes (Elastic-2.0, Node ≥24) | MCP (9 `ctx_*` tools) + SessionStart/PreToolUse/PostToolUse hooks; large outputs to SQLite FTS5, retrieved by search; only new outputs. Claims 99 % bytes saved (bytes, not bill). token-bench (anonymous, small n): mixed (cheaper on 3 SWE tasks; worse pass rates on 2 others). Issues: 1.2 GB db, cache rewrite from resume hint. | ISO / ANEC |
| daseinlabs/parsec | yes (MIT, Rust proxy, Jul 2026) | local HTTP proxy between client and model API that prunes context + hooks. −39 % cost, 62 vs 57/100 solved on Dasein's own bench (sponsor = maker, 1 run). Proxy ⇒ needs API base URL/key; subscription use unverified; issues with parallel tool calls and subagents. | VEND |
| rtk-ai/rtk | yes (Apache/BUSL, very active) | PreToolUse Bash rewriter. Vendor 60–90 % output reduction (bytes/4). Dasein bench +13 % cost; arXiv 2607.12161 −2.7 % billed (CI −5.6…−0.1). | VEND vs IND: ≈ neutral |
| headroomlabs-ai/headroom | yes (Apache) | HTTP proxy + reversible compression + MCP retrieve. Dasein +44 % cost; 2607.12161 +48 % billed on Claude Code (cache rewrites); −12 % on a small Codex replication. | IND: negative on Claude Code |
| daseinlabs/code-compression-bench | yes | 100 SWE-bench Verified, Sonnet 4.6, cache-aware billing, 1 run per arm; operator sponsors Parsec | IND with conflict of interest |
| optexai/token-bench | yes (0 stars, anonymous) | Harbor harness; numbers only in images/CSV | UNV/ANEC |
| arXiv 2602.05892 ContextBench | yes | retrieval quality of coding agents: agents explore more context than they use; scaffolding gains marginal | ACAD (retrieval, not cost) |
| arXiv 2602.11988 Evaluating AGENTS.md | yes | LLM-generated context files −2 pts success, +20 % cost; overviews don't help | ACAD |
| arXiv 2609.20804 Harness design for coding agents | yes | rule-based elision first, summarization later = cheapest in 7/8 panels; recall of elided content unused; **Bash-only on strong model −53 % cost, +3.6 pts**; local open models, no API caching | ACAD |
| agent-retrieval-bench.github.io | yes (authors unidentified) | retriever comparison; RepoMap best gold coverage at 8k budget | IND (retrieval only) |
| extra: arXiv 2607.12161 "Token Reduction Is Not Cost Reduction" | yes (read via alphaxiv) | 2,908 paired Claude Code runs, Haiku/Sonnet/Opus: cache reads+writes ≈ 80 % of the bill, tool output ≈ 3.3 % ⇒ visible-output compression ≤ ~5 % billed; tool-output cut 38 % → bill +6.8 %; aggressive compression broke edit anchors (patches 27→15/40) | ACAD-ish preprint |

## 2. Distinctions that decide the outcome
Response size ≠ context window ≠ cumulative tokens ≠ billed tokens ≠ quota ≠ cost per correct task. In our
REQ-034 sessions 97–100 % of input is cache reads; in 30 long local sessions the median cache-read share is 99 %.
Hence: shrinking a tool output saves little billed cost; changing an earlier part of the prompt re-writes the cache
(1 h write = 2× base, read = 0.1×) and can cost more than it saves. Quota per task is not observable per session
(subscription meters are account-level, 5 h / weekly %); only API-equivalent cost and tokens are per session.

## 3. Feasibility audit (documented unless marked [inferred])
| capability | Claude Code 2.1.332 | Codex 0.172 |
|---|---|---|
| intercept tool call | PreToolUse, all tools | PreToolUse |
| modify new tool result | **PostToolUse `updatedToolOutput`** (built-in + MCP; must match tool output shape) | no (only `decision: block` replaces with a message) |
| rewrite tool input | PreToolUse `updatedInput` (allow/ask) | PreToolUse `updatedInput` (allow; Bash needs `command`) |
| store original externally | yes (hook writes it; Bash > 30k chars is already persisted to a file by Claude Code with a 2k preview) | via wrapped command [inferred] |
| recover earlier results | native tools on saved files | same |
| delete old observations (masking) | **no** — no hook edits history | **no** |
| modify active-session context | only via compaction | only via compaction |
| control compaction | PreCompact (block / instructions), `/compact`, `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`, `DISABLE_AUTO_COMPACT` | `model_auto_compact_token_limit`, PreCompact can stop |
| preserve cache | changes to earlier context invalidate from that point (docs) | [inferred same] |
| instrumentation | stream-json per-call usage (observed), OTel `api_request`/`tool_result` with duration, PostToolUse `duration_ms` | OTel, hooks PreModelRequest/PostModelRequest |
| API context editing `clear_tool_uses` | exists in the API; not exposed by the CLI docs; subscription use unverified | n/a |
Proxies (Parsec, Headroom) need the client to talk to a local base URL; with subscriptions that is unverified and
may conflict with subscription terms — excluded. Owning the loop (Agent SDK / API) needs API billing — outside the
current subscriptions.

## 4. Offline evidence (no model calls)
- REQ-033/034 traces: fixed context × calls = 64–78 % of cumulative input; tool outputs ~25 %; Bash compaction
  ceiling −9 % tokens; REQ-034 pilot F120 = +0 %.
- 30 long local sessions (219–1,240 calls; behaviour held fixed, so upper bounds; observation sizes estimated):
  | masking policy | Δ cumulative tokens (median [IQR]) | Δ billed-equivalent input (median [IQR]; worst) |
  |---|---|---|
  | sliding, keep 10 (JetBrains) | −36 % [−41, −29] | **+28 % [+17, +33]; +62 %** |
  | sliding, keep 30 | −33 % | **+132 % [+93, +152]; +229 %** |
  | batched (≥40k maskable), keep 10 | −32 % [−36, −24] | **−26 % [−29, −16]; −5 %** |
  | batched, keep 30 | −30 % | −21 % [−24, −15]; −3 % |
  Redundancy: 187 re-reads of unchanged files and 25 identical Bash outputs across 30 sessions — small.
- Caveats: placeholder/agent reaction not simulated (re-reads after masking would add calls); image tokens estimated.

## 5. Hypotheses — status
- H1 masking: true per-turn masking is **not implementable** in our CLIs and, under prefix caching, the replay says
  it would raise billed cost (+28 %). The cache-friendly form (batched) bounds at −26 % billed but exists in the CLI
  only as compaction (LLM summary), controllable by threshold/instructions.
- H2 deterministic compaction: feasible in Claude Code (`updatedToolOutput`); evidence says ≤ 5–9 % (2607.12161,
  our replay, F120 = 0 %); risk of breaking edit anchors. Low priority.
- H3 external storage: Claude Code already persists large Bash outputs; context-mode adds MCP cost and small,
  mixed evidence. Low priority.
- H4 transparent > MCP: supported by REQ-033 (MCP adds cost) and REQ-034 (lean tool set −26/−34 %), and by
  2609.20804 (Bash-only −53 % cost on a strong model).
- H5 per model: REQ-034 shows Haiku gains time, Sonnet medium not; Sonnet high untested.
- H6 caching: confirmed as the decisive factor (sliding masking +28 % billed; Headroom +44/48 %).

## 6. Candidates selected for paid pilots (claude-work only)
1. **P1 — Lean tool set beyond exploration** (`--tools` with only the tools a task needs: Bash Read Edit Write
   Grep Glob for code changes): bug fix / feature / refactor / diagnosis tasks with tests, Haiku → Sonnet medium
   → Sonnet high, paired A vs lean. Strongest evidence (ours + 2609.20804), zero code, reversible.
2. **P2 — Batched compaction threshold for long sessions** (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` lower vs default,
   plus PreCompact instructions keeping decisions/errors): the only supported, cache-friendly history reduction.
   Needs long tasks — expensive; propose 2 long tasks × 2 arms × 1 run on Sonnet medium after P1.
3. Not piloted now: sliding masking (not implementable; replay predicts higher bill), Parsec/Headroom (proxy,
   subscription-incompatible / negative), context-mode (MCP cost, Elastic license, small mixed evidence), RTK
   (≈ neutral in two benchmarks), deterministic `updatedToolOutput` compaction (≤ 5–9 % ceiling) — kept as
   documented options; G redundancy (rare in our traces).

## 7. Protocol and budget estimate (API-equivalent USD, from REQ-033/034 per-run costs)
- P1 tasks: 4 tuning (2 Pictures, 2 Metodología: 1 bug fix with failing test, 1 small feature, 1 refactor with
  tests, 1 diagnosis) + 2 held-out; graded by running the tests (deterministic) + diff check.
- Stages: Haiku 4 tasks × 2 arms × 2 runs ≈ USD 1.5 → Sonnet medium same ≈ USD 8 → Sonnet high 4 × 2 × 1 ≈ USD 6
  → held-out Sonnet medium 2 × 2 × 3 ≈ USD 6. P1 total ≈ USD 21.
- P2: 2 long tasks × 2 arms × 1 run, Sonnet medium ≈ USD 15–25 (long sessions).
- Early stop: an arm with ≥ 2 test failures more than A in a stage, or Δ tokens > 0 on Haiku, stops.
- Guards: claude-work weekly ≥ 90 % stops (now 84 % — P1 alone may reach it; P2 should wait for the Saturday reset
  or another work account).
