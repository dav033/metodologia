# REQ-037 / harness — how coding agents search a repository and manage context (2026-11-30)

Scope: Claude Code 2.1.332 (installed here; newest changelog entry fetched today) and other agents. No paid
inference. Local analysis reused the REQ-033/034/035 stream logs. Prior sources: REQ-035 RESEARCH.md.
Classes: 1 independent reproducible · 2 academic, code+data · 3 vendor benchmark · 4 isolated experiment ·
5 anecdotal · 6 unverifiable. **DOC** = product spec or source code: it shows what the tool does, not that it helps.
"[inf]" = my inference; "[est]" = my estimate, not measured.

## 1. Key findings

1. **L is not "default minus tools" for search.** On Linux/macOS native builds the default set has no Grep or Glob;
   `grep` and `find` in Bash are embedded `ugrep` and `bfs`. Naming Grep/Glob in `--tools` restores them [D1, D2:
   DOC]. Our REQ-035 traces agree: A listed 26 tools without either; L listed 6 with both and used Grep 58 times
   (Read: 69, vs 15 in A) [O1: 4]. **`--tools Bash Read Edit Write` is an untested, zero-code baseline** that a new
   engine should also have to beat. Which direction it moves tokens is unknown.
2. **Search output is already small, so ranking or truncating it has little room.** REQ-035 A: 146 search-containing
   Bash results, median 1,619 chars (~400 tok), p90 5,338, max 13,709. L's Grep tool: median 2,382, p90 8,273. None
   passed 30k [O1: 4]. First-call context on Sonnet 5.5 was 29.2k (A) and 15.4k (L) [O1: 4]. Halving search output
   saves about 2 % of a short run's cumulative input [est]; one avoided API call saves ≥ 15–18k tokens. **A better
   search wins only by removing calls** (search plus follow-up reads). These are short tasks on few repositories.
3. **Rewriting `rg` in a hook is fragile on our traffic.** 909 of 925 search-bearing Bash calls in REQ-033/034
   (98 %) and 240 of 249 in REQ-035 were compound or piped (regex count, quoted text masked). REQ-033/034 used `rg`
   625 and `grep` 343 times; REQ-035 used `grep` 245 times and `rg` never (non-exclusive counts) [O1: 4].
4. **Offering a tool does not make the agent use it.** Local: Serena was called in 3/24 runs, ast-grep in 0/72
   (REQ-033; I did not check how the prompt advertised ast-grep) [O2: 4]. One user's transcripts: an indexed MCP got
   3 % of discovery calls; extra context moved a guarded setup only from 27 % to 28 %; stricter denial reached 79 %
   in a single session [I1: 5]. LSP paper: semantic-tool use 0–6 % on symbol-named localization, 45–57 % on
   reference tasks [P3: 2, preliminary].
5. **Interface shape can change success, in either direction.** SWE-agent on SWE-bench Lite: summarized search
   18.0 %, no search tool 15.7 %, iterative result-by-result search 12.0 %; 100-line viewer 18.0 % vs 30 lines
   14.3 % and full file 12.7 % [P6: 2; 2024, GPT-4 Turbo]. A worse search tool can be worse than shell only.
6. **Index vs agentic search is contested; no source settles it for Claude Code.** For indexes: Cursor +12.5 % QA
   accuracy, but only +0.3 % code retention online (+2.6 % on repos ≥ 1,000 files) [V1: 3]; SWE-QA semantic 65.2 %
   vs delegated grep 46.2 % [P4: 4]; structural index vs same harness without it, resolve 50.4 % vs 41.9 %
   (p = 0.003), but vs a grep harness 50.4 % vs 45.3 % (p = 0.087, n.s.) [P2: 3].
7. **Pro-grep evidence is weaker than its popularity.** Cherny: early Claude Code used RAG plus a local vector DB
   and "agentic search generally works better" (X, 2026-02-01); no data [V2: 5]. Anthropic's context-engineering
   post gives a design rationale, states that runtime exploration is slower, publishes no comparison [V3: 6 for any
   superiority claim]. "Is Grep All You Need?" tests conversation memory, not code [P1: 4].
8. **Fixed injected maps and output compressors are about neutral on cost.** TokenEconomizer's fixed baselines,
   cost vs default: RepoMap −1.4 % (CC Sonnet 5), +6.5 % (CC Opus 4.8), −6.1…+3.1 % elsewhere; RTK −8.9…+4.5 %;
   RepoMap alone raised cost in 15/30 repo×setting cells [P5: 2]. This agrees with REQ-035's rejection of RTK.
9. **Our best local evidence for "better search" is the context pack (REQ-034 HE1000), still only a hint.** Pooled
   vs A: Sonnet −43 % tokens vs −34 % for lean tools alone; Haiku −36 % vs −26 %, with Haiku accuracy 64 % vs 75 %
   for lean tools. The ~9–10 point gap is a difference of two medians vs A, not a paired HE-vs-H test; read-only
   tasks, not L edit tasks; weak when the question names no identifier [O2: 4].
10. **Zero-fixed-cost delivery exists, but each route has a cache or reliability catch.** Hook text is capped at
    10,000 chars. `updatedInput` replaces the whole input; `updatedToolOutput` is silently ignored unless it matches
    the tool's output shape [D3: DOC; I3: 5]. An open issue reports that Pre/PostToolUse `additionalContext`
    rewrote a ~22k cached prefix at the next user turn (2.1.223); for UserPromptSubmit one commenter measured
    full rewrites at 0.81 % vs 0.06 % of user turns on ≥ 2.1.237, mechanism unknown [I2: 5].
11. **Under L, skills and deferred MCP are not free add-ons.** L has no Skill and no ToolSearch tool [O1]; so a
    skill needs one more tool, and MCP tools would likely load upfront [inf; not tested]. `--tools` does not filter
    MCP tools [D2: DOC]. CodeGraph cost ~2,080 fixed tok, Serena ~200 (REQ-033) [O2: 4].
12. **Cheapest supported order to try:** (0) L without Grep/Glob; (a) one CLI on PATH, one prompt line, returning
    bounded definitions with line ranges so one call replaces search + read; (c) a deterministic pack from
    UserPromptSubmit when the prompt names identifiers. Not recommended: hook rewriting, skill, MCP [inf from 1–11].

## 2. Source registry

| id | source (date) | class | opened |
|---|---|---|---|
| D1 | Claude Code tools reference, prompt caching, hooks, skills, MCP, sub-agents, memory, CLI, env vars | DOC | raw .md |
| D2 | anthropics/claude-code CHANGELOG.md, through 2.1.332 | DOC | raw |
| D3 | Claude API prompt-caching docs | DOC | raw |
| D4 | Source of Codex, Aider, SWE-agent, OpenHands SDK, Cline | DOC | selected files |
| O1 | This analysis of REQ-033/034/035 streams and of the Bash shim here (2026-11-30) | 4 | local |
| O2 | REQ-033 and REQ-034 reports (2026-11-30) | 4 | local |
| P1 | Sen et al., "Is Grep All You Need?", arXiv 2605.15184 (2026-05-14) | 4 | PDF |
| P2 | Bhola et al., "Code Isn't Memory", arXiv 2606.22417 (2026-06-21) | 3 | PDF |
| P3 | Xu, "Does a Language Server Save Tokens…", arXiv 2608.13568 (2026-06-29 stamp) | 2 | PDF |
| P4 | Rafiei Oskooei et al., "Deep Agentic Search for Repo-Level Code QA", arXiv 2608.01507 (2026-08-02) | 4 | PDF, parts |
| P5 | Li et al., "TokenEconomizer", arXiv 2610.22732 (2026-10-15) | 2 | PDF, parts |
| P6 | Yang et al., "SWE-agent", arXiv 2405.15793 (2024-05) | 2 | PDF, parts |
| P7 | Microsoft/SJTU, "FastContext", arXiv 2606.14066v1 (2026-06-12) | 4 | PDF, parts |
| V1 | Cursor, "Improving agent with semantic search" (2025-11-06) | 3 | yes |
| V2 | B. Cherny, X post (2026-02-01) | 5 | yes |
| V3 | Anthropic, "Effective context engineering for AI agents" | 6 (superiority) | yes |
| V4 | Anthropic, "Introducing advanced tool use" | 3 | excerpts |
| V5 | Cognition, "Introducing SWE-grep and SWE-grep-mini" | 3 | yes |
| V6 | Augment, "Context Engine MCP now live" (2026-02) | 3 | excerpts |
| V7 | Cursor, "Fast regex search: indexing text for agent tools" | DOC/design | excerpts |
| V8 | Amp, "Handoff (No More Compaction)" (2025-10-23) | 6 (no data) | excerpt |
| I1 | octacity-org/codebase-memory-mcp issue #200 (2026-11-28, closed) | 5 | yes |
| I2 | anthropics/claude-code #83913 (open, 2026-08-04), #91514 (open, 2026-09-02) | 5 | body/comment excerpts |
| I3 | claude-code #68951, #86753 (`updatedToolOutput` ignored) | 5 | #68951; #86753 title only |
| I4 | claude-code #78700, #82230, #54394, #86942 (ugrep OOM), #88402, #89496, #82606 | 5 | mostly titles/state |

**Not opened / not examined:** Latent Space transcript; Cursor forum post said to retire semantic search (6, do not
cite); Windsurf Fast Context docs (search summary only); Amp search-subagent docs (the manual page had no detail);
Roo Code (my clone hit the /tmp quota and I removed it); Codex runtime behaviour; mgrep/ColGREP/semble evaluations
(none found in one search; sibling REQ-037 tracks may cover engines).

## 3. Details

### 3.1 Claude Code native search and limits [D1, D2]
URLs: `https://code.claude.com/docs/en/<page>` for tools-reference, prompt-caching, hooks, skills, mcp, sub-agents,
memory, cli-reference, env-vars, costs. Changelog: github.com/anthropics/claude-code/blob/main/CHANGELOG.md.

| surface | documented behaviour |
|---|---|
| Grep/Glob availability | Absent by default on macOS/Linux/WSL native (changelog 2.1.117; npm and Windows builds unchanged). Back if named in `--tools`/`--allowedTools`, if Bash is removed, or for a subagent listing them without Bash |
| Grep | Built on ripgrep. Modes `files_with_matches` (default), `content`, `count`; `head_limit`/`offset`; `glob`, `type`, `multiline`; respects .gitignore. 2.1.327: content/count sorted by path, paging fixed. The page gives no default `head_limit` |
| Glob | ≤ 100 files, mtime order, truncation flag; ignores .gitignore unless `CLAUDE_CODE_GLOB_NO_IGNORE=false` |
| ripgrep binary | Built in; `USE_BUILTIN_RIPGREP=0` selects system `rg`. In this shell `rg` resolved to `/usr/bin/rg` |
| Read | ≤ 25,000 tok per call (`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS`), whole file > 256 KB refused; `offset`/`limit`; docs mention `allow_large` from "v2.1.296" |
| Bash, success | Inline to ~30,000 chars; above: file path + preview ≤ 2,000. `bashOutputMaxChars` (≥ 2.1.261) up to 128,000; `BASH_MAX_OUTPUT_LENGTH` is only the read-back window (≤ 150,000) |
| Bash, failure | ~10,000-char head+tail excerpt, **no file path**. Exit 1 of grep/rg/find/git grep counts as success |
| MCP output | 25,000 tok default (`MAX_MCP_OUTPUT_TOKENS`); text > 50,000 chars saved to file |
| Explore subagent | Own context and cache; skips CLAUDE.md and git status; since 2.1.198 inherits the main model (capped at Opus; Fable cases differ) instead of Haiku. A user agent named `Explore` with `model: haiku` overrides it. Disable with `CLAUDE_CODE_DISABLE_EXPLORE_PLAN_AGENTS=1` |

Embedded shim [O1]: the `grep` function observed here runs the claude binary as `ugrep -G --ignore-files --hidden -I`
with VCS directories excluded, and falls back to system grep for some flags; `find` runs it as `bfs`. In this research
session a pattern with a large bounded repeat (`.{0,250}`) failed with "exceeds complexity limits", where I had
intended plain grep. Issues report host OOM on such patterns [I4]; #82230 and #89496 are closed "completed", #78700,
#54394, #88402, #82606 "not planned" (some by the stale bot, so closure is not proof of a fix). #88402 says `find`
ignores .gitignore and walks `.claude/worktrees`; its statement that grep skips hidden files conflicts with the
`--hidden` flag seen here.

Subagents for search: the docs present Explore as context isolation, not as a measured saving. A fresh subagent
cannot read the parent's cache and gets a 5-minute TTL even on a subscription [D1]. P4 found delegated search both
less accurate and costlier than index retrieval (41.8 % of its failures at the planner↔subagent hand-off); P7 found
the opposite sign for trained explorers. Neither measures Claude Code's Explore.

### 3.2 Context, cache and fixed cost [D1, D3]
- Request order is `tools` → `system` → `messages`; prefix match is exact; ≤ 4 breakpoints; 20-block lookback [D3].
  Claude Code describes three layers (system prompt + tool definitions; CLAUDE.md/memory; conversation). **The docs
  I read do not publish where Claude Code puts its breakpoints.**
- Price multipliers: 5-minute write 1.25×, 1-hour write 2×, read 0.1× (the API page notes per-model exceptions).
- TTL defaults: subscription within plan, main conversation 1 h, subagents and most side requests 5 min; usage
  credits or API key 5 min. Overrides `promptCacheTtl`, `subagentPromptCacheTtl`, `FORCE_PROMPT_CACHING_5M`.
- Invalidates: model switch; effort change on some models/providers (not Opus/Sonnet/Haiku 5.5 or Fable ≥ 5.1 on
  subscription/API key); fast-mode toggle; tool definitions changing (upfront MCP; deny of a whole tool without
  tool search); compaction (conversation layer); dropping old images; often a Claude Code upgrade.
- Keeps: file edits, mid-session CLAUDE.md edits, permission mode, skill invocation (appended as a message), spawning
  subagents, rewind. Deferred MCP connect/disconnect keeps the tool list stable.
- CLAUDE.md is a user message after the system prompt, loaded every session, so re-sent on every call; imports do not
  reduce it. Target < 200 lines. MEMORY.md loads up to 200 lines / 25 KB.
- `--append-system-prompt` adds to the system prompt: constant text caches normally inside a session; different text
  makes a different prefix across sessions [inf]. A resumed conversation keeps its recorded prompt by default.
- `--tools` limits built-ins only. A bare `--disallowedTools` name removes the tool; a scoped rule such as
  `Bash(rm *)` leaves the schema in. `--bare` also skips hooks, CLAUDE.md and skills and does not read OAuth
  (`CLAUDE_CODE_SIMPLE` text), so it does not fit our subscription runs. `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT` selects a
  shorter prompt (already the default on newer models, per env-vars).
- Skills: names + descriptions listed at start (≤ 1,536 chars each; listing budget 1 % of the window); body enters on
  invocation and stays; after compaction 5k tok per skill, 25k combined. `disable-model-invocation: true` removes
  the description, but then the model cannot invoke it.
- MCP tool search (default on supported models): only tool names and server instructions (cut at 4,096 chars) load;
  descriptions fetched on demand (≤ 16,384). `alwaysLoad` forces upfront. Vendor figure: ~85 % less tool-definition
  context on large catalogs, with an added search step [V4: 3]. Irrelevant to a one-tool engine except that the
  search step costs a call [inf]. #91514 reports full cache rewrites seen after ToolSearch/Skill/tool results (5).
- The costs page itself recommends CLI tools over MCP (no per-tool listing), LSP plugins for typed languages, and
  hooks that preprocess output. These are recommendations without published measurements; P3 and O2 disagree with a
  blanket LSP-saves-tokens claim (P3: on symbol-named localization +6 % tokens Opus, +118 % Sonnet; −26 % Haiku).

### 3.3 Delivery options for a better search (compared against L)
Token figures are **[est]** unless marked measured. A fixed block is re-sent every call: F × N calls.

| option | fixed tok added | per-use tok | cache effect | main failure modes |
|---|---|---|---|---|
| (a) CLI on PATH + one line (`--append-system-prompt` or CLAUDE.md) | ~40–150 | command ~30–60 + output; budget ≤ 1–2k | stable, append-only; none mid-session | ignored in favour of grep (finding 4); model guesses flags; stale index; exit ≠ 0 trims output to 10k excerpt; not in agents lacking Bash |
| (b) PreToolUse rewrites `rg`/`grep` (or PostToolUse re-ranks) | 0 | same call; output as designed | rewrite alone adds nothing earlier; adding Pre/Post `additionalContext` has the #83913 risk | 98 % compound/piped; pipes consume the new format (`wc`, `xargs`, `head`); semantics differ (ranked/bounded ≠ exhaustive, dangerous for renames, cf. P3); whole input must be returned; auto mode may deny a changed call without `allow`; matching hooks run in parallel, so another rewriter may collide [inf]; wrong output shape silently ignored |
| (c) UserPromptSubmit pack (or SessionStart) | 0 in tools/system; pack stays in history: ~1k per later call (measured design: E1000) | 0 extra calls | appended with the prompt; reported rare full rewrites (I2) | irrelevant pack when no identifier is named (REQ-034); paid even if useless; > 10,000 chars becomes file + 2k preview; adds hook latency; does not help later sub-questions |
| (d) skill wrapping the CLI | listing ~50–400, plus the Skill tool schema under L (size not measured) | invocation call (≥ 15k cum input) + body | append-only | extra call can erase the gain; model may not invoke it; unavailable in current L |
| (e) compact MCP (1 tool) | upfront ~200–2,000 (measured: Serena ~200, CodeGraph ~2,080) or names + instructions if deferred | output ≤ 25k tok cap unless self-bounded; deferred adds a ToolSearch step | upfront server changes invalidate; deferred does not | low adoption; startup/connect; L likely lacks ToolSearch [inf]; prior local result: no net saving |

PostToolUse `updatedToolOutput` is the safer half of (b), because the command runs unchanged, but it only shrinks
output (finding 2), must return `{stdout, stderr, interrupted, isImage}` for Bash, and does not fire as a rewrite of
failed calls (feature request #97278). #68951 reported it ignored for Bash; a later commenter attributes that to
payload shape. Test it on 2.1.332 before relying on it.

Design notes for (a), inferred from findings 2 and 5: print a *complete* summary (files with hit counts) before
detail; mark truncation explicitly; return `path:start-end` of the enclosing definition; accept several queries per
call (V5 argues parallel/batched search saves turns; vendor claim); keep exit 0 on "no result" and print so.

### 3.4 Other agents [D4]
| agent, pinned version | search and bounds (read from code) |
|---|---|
| Codex `rust-v0.172.0` (3d86e43) | no grep/read tool found in the handler file list; search via shell. Model-catalog instructions say to reach first for `rg` / `rg --files` and to parallelize reads. Catalog entries seen use `truncation_policy` 10,000 tokens, middle truncation (`utils/string/src/truncate.rs`); `tool_output_token_limit`, `model_auto_compact_token_limit` configurable; deferred `tool_search` uses BM25 |
| Aider 5dc9490 (2026-05-22) | `repomap.py`: tree-sitter tags → file graph → personalized PageRank; weights ×10 mentioned or long compound identifiers, ×0.1 `_private` or defined in > 5 files, ×50 from chat files; binary search to a token budget (1,024–4,096 = window/8; ×8 with no files in chat); tag disk cache |
| SWE-agent 3ea751c | `search_dir` returns files with match counts, refuses > 100 files; `search_file` refuses > 100 matched lines; windowed viewer; history processors include `LastNObservations`; default config uses `cache_control` only |
| OpenHands SDK 4845439 (2026-11-30) | grep tool: `rg -l -i --sortr=modified`, ≤ 100 paths, fallbacks to grep/Python; terminal output 30,000 chars; text limit 50,000 with persisted-full-output notice; LLM summarizing condenser |
| Cline d92f939 (2026-11-28) | SDK search executor: `rg --json --context --max-count=1 -i`, max 100 results, 2 context lines, 5 s timeout, regex fallback; caps 48,000 chars search/read/command, 2,000 lines read, 2,000 chars/line |
| Cursor [V1, V7] | grep plus semantic search with its own embedding model; separate post on a local n-gram regex index, motivated by `rg` > 15 s on very large monorepos (latency, not agent outcome) |
| Windsurf/Cognition [V5] | Fast Context subagent: RL-trained SWE-grep, ≤ 8 parallel grep/glob/read calls × 4 turns, returns files + line ranges |
| Augment [V6] | semantic index served over MCP |
| Amp [V8] | replaced compaction with "handoff" to a new thread with a generated prompt and file list |
Reproduce: fetch `raw.githubusercontent.com/<repo>/<sha>/<path>` for the paths named. A code bound shows intent; it
says nothing about outcome. Line-level behaviour of other tools in these repositories was not audited.

### 3.5 Studies and vendor posts
Fields: method / models / n / task / baseline → result; limits; availability and reproduction; use to us.

- **P1** (PwC: Sen, Kasturi, Lumer, Gulati, Subbiah) https://arxiv.org/abs/2605.15184. Grep vs vector scripts in a
  custom harness and Claude Code/Codex/Gemini CLIs; Opus 4.6, Haiku 4.5, GPT-5.4, Gemini 3.1; 116 LongMemEval-S
  questions. Inline grep ≥ inline vector in all 10 pairs (Claude Code Opus 76.7 vs 75.0; Haiku 55.2 vs 44.0);
  file-delivered results reverse it in several pairs (CC Opus 68.1 grep vs 79.3 vector). Same Opus 4.6: 93.1 custom
  vs 76.7 Claude Code. Limits: conversational memory; authors do not claim general superiority; incomplete rows.
  No code link found in the PDF → not reproducible by us. Use: harness and delivery matter; not code evidence.
- **P2** (SuperAGI: Bhola, Krishnan, Kurmala, Mukunda; tests the authors' own product) https://arxiv.org/abs/2606.22417.
  Opus 4.7; 91 SWE-PolyBench Verified / SWE-bench Pro instances (Go, Java, Python) × 3 seeds; SuperCoder with vs
  without `codebase_search`+`codebase_graph`, plus OpenCode. Resolve 50.4 / 41.9 / 45.3 %; acc@5 84.5 / 44.3 /
  75.3 %; $/solved 2.30 / 2.84 / 2.92; $/cell 1.15 / 1.19 / 1.32. The without-index arm is weaker than OpenCode, so
  the ablation may overstate the gain [inf]; reported "tokens 10.1k/cell" is hard to reconcile with $1.15 (check the
  accounting before use). github.com/TransformerOptimus/supercoder-eval (1127e1b): metrics DB, reference scoring and
  analysis scripts; generation harness and traces are not released. Use: index may pay on multi-file work.
- **P3** (Pengcheng Xu, single author, preprint) https://arxiv.org/abs/2608.13568. Five tool arms in one loop; Opus
  4.8, Sonnet 4.6, Haiku 4.5; ~6 localization, 5–6 reference, 6 edit, 6 rename tasks, 2–3 rollouts; requests, hono,
  remeda. On reference completeness LSP precision 1.00 vs 0.76 for ~+19 % tokens; location-only LSP failed ~3/4 of
  renames that grep solved. Limits: tiny, small known repos, cumulative not billed tokens, Python+TS.
  github.com/Poytr1/lsp-vs-grep-token-study (2da85f2); README: Python 3.11+, Node 18+, API access,
  `python harness/harness.py --arms ... --rollouts 3` (not run). Use: route by task; never rank-and-drop for renames.
- **P4** (Rafiei Oskooei et al.) https://arxiv.org/abs/2608.01507. LangChain agents: vector retrieval vs
  planner+search-subagent "deep" grep; Gemini 2.5 Flash/Pro, Gemini 3 Flash, Qwen3-235B; SWE-QA, 15 Python repos ×
  48 = 720 questions; LLM judge checked on 800 human-rated answers. Abstract: 65.2 vs 46.2 % at < half the cost per
  correct answer. Gaps range 5.6 (2.5 Flash) to 49.6 points (3 Flash). Limits: paradigm bundle (delegation and index
  confounded), one framework, one benchmark, no Claude. No code link found. Use: warns against delegated search; it
  does **not** compare index with inline grep.
- **P5** (Li, Xu, Singh, Chen, Inala, Siska, Tamersoy, Yu, Stoica, Galley, Gao; UC Berkeley + Microsoft)
  https://arxiv.org/abs/2610.22732. Claude Code (Sonnet 5, Opus 4.8), Codex, Copilot CLI; SWE-bench, six-repo task
  streams, 3 seeds (60 tasks in the profiling part; I did not confirm n of the main table); baseline high effort;
  cache-aware cost incl. overhead. Results in finding 8; their adaptive controller (micro-skills, **tool pruning**,
  loop intervention) −18.4…−30.9 % cost with similar Pass@1. Limits: sequential-task setting; authors promote their
  controller. github.com/microsoft/TokenEconomizer (747b801), README "Reproducing the experiments" (not run).
- **P6** (Yang, Jimenez, Wettig, Lieret, Yao, Narasimhan, Press) https://arxiv.org/abs/2405.15793,
  github.com/SWE-agent/SWE-agent (paper-era code differs from 3ea751c). SWE-bench Lite, 300 instances, GPT-4 Turbo,
  one-factor ablations (Table 3, finding 5; last-5 observations 18.0 vs full history 15.0). Limits: old model.
- **P7** FastContext https://arxiv.org/abs/2606.14066. Explorer subagent (4B–30B trained, or same model) in
  Mini-SWE-Agent; GPT-5.4, GLM-5.1, Kimi-K2.6; SWE-bench Multilingual, Pro, SWE-QA. GPT-5.4 with same-model
  explorer: main-agent tokens −17.1 / −14.1 / −60.3 %. **"Tokens" in Table 1 are main-agent only**; subagent tokens
  are separate (the paper's cost audit adds them for the small model: $282 → $213). No Claude main agent. The stated
  repo github.com/microsoft/fastcontext returned 404 via the GitHub API today → class 4.
- **V1** (Heule, Jia, Jain) https://cursor.com/blog/semsearch. Offline "Cursor Context Bench" +12.5 % (6.5–23.5);
  A/B: retention +0.3 % (+2.6 % large repos), dissatisfied follow-ups +2.2 % without it. Private data, no n, CIs,
  tokens or cost. Conclusion: grep + semantic is best.
- **V2** https://x.com/bcherny/status/2017824286489383315. One sentence of internal experience plus operational
  reasons (simplicity, security, privacy, staleness, reliability). No method, n or numbers.
- **V3** https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Describes Claude Code as
  hybrid (CLAUDE.md up front, glob/grep just in time); says hybrid up-front retrieval can suit some settings.
- **V4** https://www.anthropic.com/engineering/advanced-tool-use. Tool search: 85 % token reduction example; MCP eval
  accuracy Opus 4.5 79.5 → 88.1 %. Internal evals.
- **V5** https://cognition.ai/blog/swe-grep. Internal CodeSearch Eval (weighted F1, latency); claims frontier-level
  retrieval ~10× faster; 8 parallel calls cut search turns 6 → 4. Private data; models not usable by us.
- **V6** https://augmentcode.com/blog/context-engine-mcp-now-live. 300 Elasticsearch PRs × 3 prompts; claims
  30–80 % quality gains (CC Opus 4.5 +80 %) with lower token cost. One repository, vendor metric, not reproducible.
- **I1** https://github.com/octacity-org/codebase-memory-mcp/issues/200. 73 / 5 / 17 / 1 sessions, one user, two
  machines. Also claims auto mode tells Claude to search via Bash (not verified). Bypass prefix became the default
  (185/210 searches); 11 of 14 post-denial bypasses followed wrong denials.
- **I2** https://github.com/anthropics/claude-code/issues/83913 and /91514. UserPromptSubmit sample: 674 sessions,
  versions 2.1.156–2.1.272, observational.

### 3.6 Local reproduction (O1)
Streams: `~/dev/metodologia/evals/results/*/streams/*.jsonl`. For REQ-035 (A and L, 44 runs each; K5/LK5 4 each):
read the `system/init` `tools` array; count unique `tool_use` ids; first-call context = input + cache_read +
cache_creation of the first assistant message (median A/L: Sonnet 29,226/15,448, n=30 each; Haiku 31,130/17,359,
n=14 each); result sizes = chars of `tool_result` for Bash commands matching `grep|rg|find` at a command position
(a result may include other commands' output) or for the Grep tool. Bash search calls: A 146, L 84 + 58 Grep.
The throwaway scripts lived in /tmp and are not part of the repo. The L-vs-A comparison is observational with
respect to *why* tool use differs: L changes many tools at once.

## 4. What would change the decision / open questions

1. **Cheapest next experiment:** L vs L-noGG (`--tools Bash Read Edit Write`), paired, same REQ-035 tasks, plus a
   first-call context probe to price the Grep+Glob schemas. If L-noGG wins, it is the baseline for any engine.
2. **Gate before building an engine:** from existing traces, count runs of ≥ 2 consecutive search/read calls that
   one definition-aware query could have answered. If < 1 avoidable call per task, stop: output shaping cannot pay.
3. Test (a) and (c) against the best L baseline on larger repositories (≥ 1,000 files, where V1 saw most of its
   online effect), with prompts that do **not** name identifiers, multi-file edits and one rename trap (P3). Report
   adoption rate, calls per task, billed cost with cache split, and hidden-test pass rate.
4. A paired HE-vs-H run on held-out edit tasks would confirm or kill finding 9.
5. Measure cache rewrites (`cache_read` collapse) in any hook arm on 2.1.332 (I2).
6. Would justify an index/MCP: an independent, code-task, same-harness ablation with a Claude model showing fewer
   billed dollars per solved task. None was found. P2 comes closest but is vendor-run and partly released.
7. Would justify hook rewriting: our traces turning mostly into simple single `rg` calls, or Claude Code exposing a
   search-backend setting (none found in the pages read).
8. Unknown: Grep default `head_limit`; Claude Code's exact cache breakpoints; schema size of Grep, Glob, Skill,
   ToolSearch; whether L loads MCP upfront; whether `updatedToolOutput` works for Bash on 2.1.332.

Housekeeping: `/tmp` (tmpfs) hit its disk quota while several clones ran in parallel; I removed only my partial
`/tmp/req037-clones/roo`. Other clones there appeared to lack `.git` when checked, so I read pinned raw files.
Local copies of docs and papers are in `/tmp/req037-docs-harness` and `/tmp/req037-papers`.
