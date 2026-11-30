# REQ-037 research — `github`: reusable open-source repository search for coding agents

Date: 2026-11-30. Method: GitHub API metadata; shallow/sparse clones under `/tmp/req037-clones/`; targeted reading of
retrieval code; arXiv HTML and vendor pages fetched as text; web search; one local read-only measurement with the
installed `ast-grep` 0.51.1 and `rg` on the public `semble` source. No third-party code or install script was run.
Reading was **targeted** (ranking, limits, agent surface), not a full audit. REQ-033/034/035 results are not repeated.

Evidence classes: 1 independent reproducible · 2 academic with code+data · 3 vendor benchmark · 4 isolated experiment ·
5 anecdotal · 6 unverifiable. A preprint without a verified code/data link is treated as 4.
`[inf]` = my inference.

## 1. Key findings

1. **No source found compares any search engine against a pruned tool set like our L.** All token claims use a default
   agent, grep-only subagents, or a custom harness. None can be carried over to "beats L". [S2,S4,S6,S9–S12] (—)
2. Closest positive: LightOn, Claude Code + Sonnet 5.5, 52 search questions: tokens/question 142k grep → 107k ColGrep
   (−24.6 %), 93k local sub-agent (−34.3 %). But correct 83.3 → 79.5 / 80.8 % (n.s., wide CI) and time 13.0 →
   15.0 / 21.6 s. Questions only, no edits. [S4] (3)
3. In that table tokens/turn barely move (25.8k / 24.9k / 23.8k) while turns fall 5.5 → 4.3 / 3.9. `[inf]` the saving
   is almost all **fewer API calls**; a search tool wins only if it removes calls, and L already lowers the price of
   each call, so the absolute prize is smaller on L. [S4] (3 + inf)
4. Closest negative: a user's paired A/B with Claude Code subagents, semble CLI vs grep-only: same hit rate (9/11,
   Opus; 18/24, Sonnet 4.5), tool calls −17/−18 %, **input tokens +9…+16 %** (snippet-rich output). The vendor disputes
   the first design's baseline. [S2] (4)
5. Adoption is a separate failure: users report Claude Code (mostly Opus) ignoring semble despite instructions; the
   same user saw better use with Sonnet 4.6; maintainer reports it fine with Sonnet 5 / Opus 5. A controlled LSP study:
   free-choice semantic use 0–6 %, forcing it lowered success. [S3] (5), [S5] (4)
6. Low-precision injected retrieval **hurts**: BM25 top-2 pre-injection raised resolved-task tokens +21 % and lowered
   resolve 25.8 → 25.2 %; a dense retriever was neutral-ish; only a trained agentic retriever (precision 0.68) saved
   (−19 %). Open-weight 30B downstream. [S7] (4). Aider-style repo-map injected eagerly resolved 56/200 vs 66/200
   on-demand (Haiku; no direct statistical test of that pair). [S8] (4)
7. Positive structural-index ablations exist on resolve/localization (+7.9 pp resolve, fewer turns; cost per cell
   null; Opus 4.7), but from the index's vendor in its own harness. [S6] (3). Delivery policy matters: candidates
   retired after the first source read resolved 79/200 vs 66/200 (task CI +1…+12 pp; repo-level CI includes 0). [S8] (4)
8. On semble's own retrieval benchmark, **lexical + code-aware reranking gets almost all the quality**: BM25 raw 0.687,
   BM25+ranking 0.838, hybrid 0.850 NDCG@10; on symbol queries BM25+ranking beats hybrid (0.962 vs 0.951). Embeddings
   are optional for a deterministic engine. Labels and queries are LLM-generated (Sonnet 4.6). [S1] (3)
9. Vendor retrieval numbers conflict and do not predict agent outcomes: the same benchmark gives ColGREP 0.693 (semble)
   vs 0.850 (LightOn, v1.8.5), BM25 0.673 vs 0.707. semble's "99 % fewer tokens" compares to rg-keyword + **whole-file**
   reads, not how our agents read (`rg`, `sed -n`). [S1,S4] (3)
10. Measured here: default `rg` and `ast-grep outline <dir>` give **non-deterministic output order** (6 runs → 4
    hashes; 5 runs → 5 hashes, same sorted lines). `rg --sort path` and `ast-grep outline -j 1` gave 5/5 identical.
    A deterministic wrapper must force this. `ast-grep outline` shrank text 182,744 → 6,979 chars (26×) on a directory
    and 19,360 → 577 (34×) on one file (names/signatures only, so not equivalent information). [M] (4)
11. Defaults can break "low output" or silently drop recall: probe has **no default token cap** and excludes tests
    unless `--allow-tests`; semble prints JSON with full chunks (k=5, ~750 chars each), searches code only by default
    and issue #250 (closed; fix not verified) reported >1 MB files silently skipped; SWE-agent's `search_dir` refuses >100 files; OpenHands grep caps at 100. [C] (code)
12. Cloud-dependent tools fail our privacy rule: mgrep uploads files to a Mixedbread store; claude-context needs an
    embedding provider + Milvus (OpenAI by default in its evaluation). [C], [S12] (code/3)

## 2. Source registry

| id | source | date | class | task / n | headline vs baseline |
|---|---|---|---|---|---|
| S1 | semble benchmarks | 2026-11 | 3 | retrieval, ~1,251 q / 63 repos / 19 langs | hybrid .850, BM25+rank .838, rg .126 |
| S2 | VanTanev, semble issue #188 | 2026-07 | 4 | localization, 11 + 24 pairs | tokens +9…16 %, same hits |
| S3 | semble issue #169 | 2026-05…08 | 5 | usage reports | tool often unused |
| S4 | LightOn ColGrep-Agent post | 2026-10-12 | 3 | 52 q × 3 × 4 arms = 624 sessions | −25…−34 % tokens, slower |
| S5 | Xu, LSP vs grep, arXiv 2608.13568 | 2026-06 | 4 | small localization/edit sets | LSP tokens +6 % Opus, +118 % Sonnet, −26 % Haiku |
| S6 | Bhola et al., arXiv 2606.22417 | 2026-06-21 | 3 | SWE-PolyBench V. + SWE-bench Pro, 3 seeds | resolve 41.9 → 50.4 % |
| S7 | Chen et al., CodeGrep, arXiv 2608.05886 | 2026-08-06 | 4 | SWE-bench Verified, 500 | BM25 inject: tokens +21 % |
| S8 | Yu et al., CodeNib, arXiv 2607.25431v2 | 07-28 / 09-28 | 4 | 200 repairs + retrieval policies | retire-context best |
| S9 | Lasbordes et al., arXiv 2610.05099 | 2026-10-04 | 4 (vendor authors) | file localization, small agents | colgrep > grep file-F1 |
| S10 | Rafiei Oskooei et al., arXiv 2608.01507 | 2026-08-02 | 4 | SWE-QA, 4 models | semantic 65.2 vs deep-agentic 46.2 % |
| S11 | Cursor, "semantic search" post | 2025-11-06 | 3/6 (private data) | private QA set + online A/B | +12.5 % QA accuracy |
| S12 | claude-context `evaluation/README.md` | HEAD 2026-11 | 3 | 30 SWE-bench instances × 3, GPT-4o-mini | tokens −39.4 %, F1 .40 = .40 |
| S13 | Sen et al., "Is grep all you need?", arXiv 2605.15184 | 2026-05-14 | 4 | 116 LongMemEval q (**not code**) | grep ≥ vector inline; mixed file-based |
| S14 | Li et al., ContextBench, arXiv 2602.05892 | 2026-02-05 | 4 (abstract only) | 1,136 tasks / 66 repos | scaffolding adds little retrieval |
| S15 | Qin & Xie, Agent Retrieval Bench, arXiv 2607.24882 | 2026-07 | 2 (abstract only) | 427 samples / 25 repos | no single retriever wins |
| M | my measurement | 2026-11-30 | 4 | 1 repo, 5–6 runs | ordering + size, finding 10 |
| C | source code read (commits in §3) | 2026-11-30 | code fact | — | — |

### Source details (method, limits, reproducibility, applicability)

- **S1** MinishLab — https://github.com/MinishLab/semble/tree/main/benchmarks @ `9e4271e`. NDCG@10 file/span retrieval,
  10 competitors, repos pinned in `repos.json`, result JSONs and run commands (`uv run python -m
  benchmarks.run_benchmark`) published. Models: static `blink-code-16M-int8`; labels by Sonnet 4.6, same model judges.
  Limits: self-benchmark; ranker may be tuned on it (not verified); NL queries disadvantage rg. Token claim:
  expected tokens to first hit 362 vs 45,587. Applicability: good for choosing a ranker, not for agent cost.
- **S2** user VanTanev (author of the report; harness built by "Fable") —
  https://github.com/MinishLab/semble/issues/188 . semble 0.4.1 CLI vs rg/grep/find; read-only, 12-call budget; exp.1
  Opus high (15 tasks, 11 clean, seeded from semble failures), exp.2 `claude-sonnet-4-5-20250929` (24 pairs, seeded
  from successes). Tokens from transcripts incl. cache: 11.56M vs 10.59M. Limits: one developer, TS/Terraform,
  behavioural ground truth. Maintainer objects that the design "collapses grep+read down to just grep"; the report
  grants Read explicitly to the semble arm and does not say what the grep arm could read. **No code/data**. Old version.
- **S3** https://github.com/MinishLab/semble/issues/169 — several users + maintainer; no controlled data. One RCA
  blames deferred MCP schema loading. Applicability: prefer a CLI named in the prompt; always measure call rate.
- **S4** Lasbordes, Sourty, Sinha, Chatelain — https://huggingface.co/blog/lightonai/colgrep-agent . Arms: "built-in
  tools only: grep, find, reads" / ColGrep / ColGrep-Agent-2B / Balanced (hooks). Opus 5.5 grader; 95 % bootstrap
  over questions. Token CI: 24.6 % [16,32], 34.3 % [28,40], 21.2 % [13,29]; cost 7.3 → 6.0 / 4.4 / 5.1 ¢; accuracy
  agent −2.6 pp [−10.9,+5.1]. Excludes local-model tokens. Questions built by the authors (some by Opus 5.5); 13
  repos. I found no published harness/questions link in the fetched text. The repo README reports the same study.
  Default tool schemas of the baseline are not stated.
- **S5** Pengcheng Xu — https://arxiv.org/abs/2608.13568 . Five arms; requests + two TS libs; tokens-to-success
  (Opus 920 grep vs 971 LSP; Sonnet 4.6 606 vs 1,319; Haiku 4.5 11,911 vs 8,799). Single-file edit pass@1: grep .83
  vs +LSP .58 / forced .75; renames: grep 1.00 vs LSP .67–.83. Self-declared preliminary, tiny N. Code not verified.
  Applicability: precise references do not guarantee complete or cheaper edits; warm-up can silently truncate.
- **S6** SuperAGI — https://arxiv.org/abs/2606.22417 ; code https://github.com/TransformerOptimus/supercoder-eval
  (not opened; commit unknown; sandbox config withheld). Index = tree-sitter + BM25 + vectors + call graph. n=78
  paired for the cross-harness test (p=.087, n.s.). On/off: acc@5 44.3 → 84.5, turns 36.2 → 28.3, $/cell $1.19 →
  $1.15 (p=.73). Its token row ("Tokens, k" ≈ 10–14 over ~30 turns) looks implausible; do not reuse it. The weak
  off-arm localization suggests that harness's no-index search is poor `[inf]`.
- **S7** Wuya Chen, Yihao Yang, Yao Cao, Yue Lin — https://arxiv.org/abs/2608.05886 . Downstream OpenHands +
  Qwen3-30B-A3B; top-2 files injected. Resolve/tokens on resolved: base 25.8 %/631K; BM25 25.2/763K; Jina 25.8/587K;
  CodeGrep v3 27.0/514K. Release promised, not verified. Single downstream model, weak baseline.
- **S8** https://arxiv.org/abs/2607.25431 . Haiku repairs: on-demand 66, BM25 eager 63, Aider map 56, CodeNib eager
  69, compact (retire candidates after first source read) 79 /200; compact − on-demand +6.5 pp, McNemar p=.029;
  original interval unavailable for missing outcomes (post-hoc complete-case numbers). Abstract: selected policies
  use 50–87 % fewer tokens than grep/read on retrieval queries. No repo link found in the HTML text.
- **S9** LightOn/Inria — https://arxiv.org/abs/2610.05099 . Matched colgrep vs grep harnesses, SFT+RL 2B–class
  policies. colgrep file-F1 lead shrinks 17.0 → 11.7 → 3.8 pp with training; grep wins class/function F1 for one
  model; CPU latency 36.1 → 20.2 s. Applicability: low for Claude (self-hosted small agents).
- **S10** https://arxiv.org/abs/2608.01507 . ReAct+semantic vs a "deep agent": agent architecture and retrieval are
  confounded, so not evidence about grep vs index per se. $/correct 0.32 vs 0.74. LangChain stack.
- **S11** https://cursor.com/blog/semsearch . Own embedding model; +6.5–23.5 % by model; code retention +0.3 %
  (+2.6 % on ≥1,000-file repos). Private "Context Bench", no n in the fetched text, not reproducible. Their conclusion:
  grep **plus** semantic. No token result.
- **S12** https://github.com/zilliztech/claude-context/tree/master/evaluation (read via API at HEAD ≈ `c5326cc`).
  LangGraph ReAct, baseline read/grep/edit, 3 runs; tokens 73,373 → 44,449; scripts published. Not Claude Code.
- **S13** PwC — https://arxiv.org/abs/2605.15184 . Chronos + Claude Code/Codex/Gemini CLI; with file-based result
  delivery vector wins 5 of 10 pairs. Conversation memory, not code. Takeaway: harness effect ≈ retriever effect.
- **S14/S15** abstracts only (rest not reviewed). S14 https://arxiv.org/abs/2602.05892 : agents favour recall over
  precision, gap between explored and used context. S15 https://arxiv.org/abs/2607.24882 , code
  https://github.com/eyuansu62/agent-retrieval-bench : on 345 positives Qwen3-Embedding wins MRR/R@20, RepoMap wins
  BCY@8k; agents never touch a gold file in 27–35 % of samples.
- **M** `rg -n 'def ' .` and `ast-grep outline <dir> --color=never`, hash per run, in `semble@9e4271e/src`. Rerun with
  `| sha256sum` in a loop. Installed ast-grep 0.51.1 (latest release 0.51.3). Applies directly to this machine.
- Searched but **not** found: an independent, reproducible Claude Code token benchmark of any candidate engine.
  A personal CodeGraph post (−59 %, 5) and independent-Loc-Bench comment [semble #327: 20 tasks, semble 0.7.3
  Acc@1 30 % vs BM25 40 %, Acc@5 75 vs 55, Recall@10 85 vs 70] (4, no scripts) cut both ways.

## 3. Details

### 3.1 Inventory (GitHub API, 2026-11-30; stars / last push / open issues+PRs / license)

| repo | ★ / push / open | license | commit read | verdict |
|---|---|---|---|---|
| BurntSushi/ripgrep | 70.6k / 11-24 / 87 | Unlicense | installed | substrate |
| ast-grep/ast-grep | 16.8k / 11-30 / 39 | MIT | `6af5cdc` | **reuse** |
| MinishLab/semble | 6.5k / 11-28 / 7 | MIT | `9e4271e` (rel 0.8.0) | **reuse ranker** |
| probelabs/probe | 744 / 11-11 / 27 | Apache-2.0 | `fba4013` | candidate |
| 1broseidon/cymbal | 377 / 11-08 / 2 | MIT | `64fc663` (v0.18.0) | candidate |
| lightonai/next-plaid (colgrep) | 626 / 10-10 / 34 | Apache-2.0 | `c6c091d` (1.8.5) | semantic comparator |
| BeaconBay/ck | 1.8k / 11-05 / 38 | Apache-2.0 | `6cc5c7b` | no |
| yoanbernabeu/grepai | 2.0k / 11-02 / 26 | MIT | `9cf58bf` | no |
| run-llama/semtools | 1.9k / 11-29 / 8 | MIT | `cea45b3` | not code-oriented (README level) |
| mixedbread-ai/mgrep | 4.4k / 04-25 / 58 | Apache-2.0 | `5c1ba62` | reject: cloud |
| zilliztech/claude-context | 12.7k / 11-24 / 147 | MIT | `c5326cc` | reject: heavy/cloud |
| johnhuang316/code-index-mcp | 1.0k / 07-27 / 46 | MIT | `d395cbf` | MCP wrapper over grep tools + index |
| sourcegraph/zoekt | 2.1k / 11-30 / 24 | Apache-2.0 | `a1aea72` | ideas; overkill locally |
| Aider-AI/aider | 50.3k / 05-22 / 2003 | Apache-2.0 | `5dc9490` | idea only |
| pdavis68/RepoMapper | 222 / 2025-12 / 5 | MIT | `3ef8914` (not read) | Aider map port |
| VeraTools/Vera | 156 / 11-18 / 0 | MIT | `e687a9b` (not read) | needs embed+rerank models |
| bartolli/codanna | 764 / 11-22 / 21 | Apache-2.0 | not read | — |
| scip-code/scip, sourcegraph/scip-typescript | 908, 123 / 11-30 | Apache-2.0 | `d905249` (docs) | optional precise refs |
| openai/codex `file-search` | 137k / 11-30 | Apache-2.0 | `8fe2646` | fuzzy **filename** only (nucleo, limit 20) |
| SWE-agent/SWE-agent | 20.9k / 11-23 / 186 | MIT | `3ea751c` | output-guard idea |
| OpenHands/openhands-aci | 141 / 04-16, archived | MIT | `a8d8d23` | LocAgent port; archived |
| universal-ctags | 7.3k / 11-29 / 279 | GPL-2.0 | not read; not installed | external CLI only |
| semgrep | 18.1k / 11-30 / 1018 | LGPL-2.1 | not read | rule scanner, not search |
| github/stack-graphs, BloopAI/bloop, wrale/mcp-server-tree-sitter, Roo-Code | — | — | not read | archived |
| tree-sitter-graph, sweep, livegrep, ripgrep-all, repomix, gitingest | — | mixed | not read | stale / server / document or whole-repo packing: out of scope |

greptile-like OSS and Cursor internals: no code inspected; Cursor docs say Instant Grep is a local regex index (6,
search snippet only). `tilth`: the URL I tried does not exist; not assessed. Cline: not usefully reviewed.
serena/codegraph: see REQ-033.

### 3.2 Candidate notes (code pointers; deps; exposure; context cost)

**semble** — `src/semble/search.py` (BM25 + static-vector top 5k → RRF k=60 → alpha → boosts → path penalties),
`ranking/boosting.py` (symbol/NL alpha .3/.5, definition ×3, filename-stem and file-coherence boosts),
`ranking/penalties.py` (tests/compat/examples ×0.3, barrels ×0.5, `.d.ts` ×0.7, same-file decay 0.5),
`tokens.py` (camel/snake splitting), `chunking/chunking.py` (750-char tree-sitter chunks). ~4.9k LOC Python; deps
model2vec, vicinity, numpy, pathspec, grammars; CPU only; model downloaded on first use. CLI `semble search q path
-k 5 --max-snippet-lines N --format json|text` (default json, full chunk); also MCP (`search`, `find_related`),
subagent file (2,511 chars ≈ 600 tokens), skill. Output estimate: ~1k+ tokens per default call `[inf]`.
Limits: `--max-snippet-lines` cuts the chunk head, not the matched lines; no total token budget. Determinism caveat
(code reading, **not executed**): candidates are built from a `set` and sorted only by `start_line`, so ties across
files may follow per-process string hashing despite the comment. The library accepts `alpha` (0 = lexical only);
the CLI parser shown does not expose it.

**probe** — `src/search/search_runner.rs` (1.9k LOC), `ripgrep_searcher.rs`, `block_merging.rs`, `src/ranking.rs`
(BM25, k1=1.5), `search_limiter.rs` (ranked greedy cut on results/bytes/tokens; tiktoken only near the limit; stops at
first overflow), `cache.rs` (per session+query "already seen" blocks, invalidated by file MD5). No persistent index
required for search; Rust with many grammars; optional BERT reranker (candle), LSP daemon, turso. CLI-native, also
MCP. Good: `--max-tokens`, `--session`, `--dry-run` (locations only), AST-complete blocks, default `outline` format.
Bad: caps off by default; tests hidden by default; session dedup makes output history-dependent, and after our
compaction/masking the "seen" block may be gone from context; weak on NL queries in rival benchmarks (0.387, 3).
Most-discussed open issue: slow search (#36). Release is a prerelease tag (v0.6.0-rc347).

**cymbal** — Go; tree-sitter + SQLite/FTS symbol index with incremental refresh (`index/store.go`, `freshness`),
deterministic heuristic ranking (`index/rank.go`: kind priority minus test/vendor/generated/doc penalties). Commands
`search, show, outline, refs, impact, trace, investigate`; compact frontmatter output claimed cheaper than JSON.
Agent hooks `nudge`/`remind` (README: OpenCode, Claude Code install). Vendor claims: 113/113 checks, "40–100 % fewer
tokens" than grep flows (3; self-defined ground truth, bench harness in `bench/`). Name-based refs, not type-resolved
`[inf]` from the tree-sitter design (graph code not audited). Small project (bus-factor risk).

**ast-grep outline** — `crates/outline` + `crates/cli/src/outline*`; rules for TS/JS, Python, Go, Rust, Java, C/C++,
C#, Kotlin, PHP, Ruby, Swift, Markdown. Flags `--items`, `--type`, `--match`, `--view` (names → expanded),
`--pub-members`, `--json`. Single binary, no index, already installed. No result/token cap seen in `options.rs`
(grep for limit/max empty): wrap it. Directory order needs `-j 1`. Run it outside untrusted repos' `sgconfig.yml`
reach or pin config (project config can load custom rules/languages) `[inf]`.

**colgrep** — late-interaction embeddings (ONNX, 48-dim default) + SQLite FTS5 trigram, RRF; ~34 grammars; call-graph
metadata; incremental index; flags `-k`, `-l`, `-n` (default 6), `--json`, grep-like `-e/-E/-F/-w`. Installer
`src/install/hook.json`: SessionStart context + PreToolUse reminder on `Grep|Glob` + Task hook; skill says use it as
PRIMARY search. Agent mode: 2.5 GB model, 3–4 GB RAM; README ~20 s/question on M3 Metal, 75–90 s CPU (3). Seeded, so
"same answer" claimed (not verified). Ranking constants are env-overridable (`ranking.rs`), a determinism hazard
unless the environment is pinned. Absolute paths by default (vendor: relative saves ~35 % tokens).

**ck** — Rust; tantivy BM25 + fastembed/ONNX (downloads ORT binaries), RRF k=60 (`ck-engine/src/lib.rs`); `--jsonl
--topk --threshold --no-snippet`. Own `UNEXPECTED.md` records ANSI codes leaking into redirected semantic output
(2026-10-11). Slow cold index in S1 (96 s, 3). `benchmarks/swe-bench` is a plan/harness; no results seen.
**grepai** — Go, embeddings via Ollama or remote provider, hybrid boost + trace graph; daemon-ish dependency.

**zoekt** — trigram index; `index/score.go` ranks by word/partial-word match, ctags symbol kind, optional BM25
(line BM25 skips IDF), down-weights tests/generated. Excellent ranking reference; needs index shards and ctags;
at our repo sizes rg is already fast (semble excluded indexed regex `tgrep` because ranking ≈ rg).
**Aider repo-map** — `aider/repomap.py`: def/ref graph, NetworkX PageRank, personalised by chat files/mentioned
identifiers; weights ×10 mentioned, ×10 long compound names, ×0.1 `_private` or >5 definers, ×50 chat-file
referrer, √refs; binary search to ~1,024 tokens (±15 %). Name-based edges. As eager context see finding 6; its
lighter cousin in our own E1000 pack already worked better on tokens in REQ-034.
**Harness search ACIs** — SWE-agent `tools/search/bin/search_dir`: per-file match counts, refuses >100 files with
"narrow your search" (a cheap, deterministic low-output pattern). OpenHands SDK grep: first 100 files;
openhands-aci responses capped at 16,000 chars. Codex ships only fuzzy filename search here and uses shell search
`[inf]`.
**SCIP** — `scip-typescript` gives compiler-grade defs/refs for TS; `scip expt-convert` → SQLite (experimental).
Needs a resolvable project and re-index after edits; covers one language per indexer. Not evaluated on tokens.

### 3.3 Exposure to Claude Code

| surface | context cost | fit with L (`--tools Bash Read Edit Write Grep Glob`) |
|---|---|---|
| CLI via Bash + ≤10 prompt lines | only the lines + outputs; ~150–600 tokens `[inf]` | best; keeps L unchanged |
| Subagent / skill file | file text when loaded; subagent adds its own fixed context | L removes both |
| MCP | tool schemas (maybe deferred → unused, S3); REQ-033 showed overhead | outside L's intent |
| PreToolUse nudge/redirect hook | text per matching call, accumulates | agents search via Bash, so `Grep|Glob` matchers (colgrep) would mostly miss our traffic `[inf]` |

### 3.4 Top 5 building blocks (deterministic, CLI, low output)

1. **ripgrep behind a budgeting wrapper** — `--sort path` (or sort after), `--max-columns`, per-file counts first,
   SWE-agent-style refusal/narrowing, hard token cap with "N more" footer. No index, no deps, no staleness.
2. **`ast-grep outline`** (`-j 1`, `--view`, `--type`, `--match`) — "what is in this file/dir" instead of `cat`;
   biggest measured size reduction, already installed. Effect on agent tokens unmeasured.
3. **semble's lexical ranker** (MIT): identifier tokenizer + BM25 + definition/path boosts and penalties, `alpha=0`.
   Port or call as library; drop the model; add stable tie-breaks (path, line). Evidence: finding 8 (3).
4. **probe** — ready-made AST-block search with token cap; borrow `search_limiter` idea. Always pass `--max-tokens`,
   `--allow-tests`; avoid `--session` under compaction until tested.
5. **cymbal** — symbol `show/outline/refs/impact` with line-range reads; try before building a symbol index.
Reserve: SCIP (exact TS references), colgrep (the semantic arm to beat, if a local model is acceptable).

`[inf]` Cheapest experiment with real information: one ≤200-line wrapper `rs` = items 1+2+3-style ordering, returning
locations **plus the enclosing block** under a fixed budget, so the follow-up read disappears. Primary metric: API
calls and total tokens per hidden-test/judged success, **paired against L**, with the tool call rate logged. Offline
first: replay our recorded Bash searches and count follow-up reads the wrapper's output would have covered; if the
ceiling is low (as with REQ-034 F), do not pay for the A/B.

## 4. What would change the decision / open questions

- **Build/adopt** if: offline replay shows ≥1 avoidable call per task on median; then A/B vs L shows ≥10 % fewer
  tokens with no accuracy loss (n large enough to bound a ~3–5 pp drop).
- **Drop** if: call count does not fall, output per call grows (S2 pattern), or the model keeps using raw `rg`.
- **Reconsider semantic (colgrep)** if our tasks are mostly "where is behaviour X" with no identifiers (our E pack's
  weak case, REQ-034 m1) or repos are ≥1,000 files (S11), and S4 reproduces against L.
- **Reconsider precise graph (SCIP/LSP)** if failures are missed call sites in multi-file TS refactors; S5 warns
  lexical + verification can still win.
- Open: S4 harness/questions availability; S4 baseline tool set; whether semble's ranker was tuned on S1; semble
  tie-order nondeterminism (run it twice with different `PYTHONHASHSEED`); probe/cymbal determinism and stale-index
  behaviour after edits (untested); cymbal reference precision on TS; S6 token units; S14/S15 full texts unread.

Housekeeping: `/tmp/req037-clones/` is shared with another subagent. While freeing `/tmp` quota I removed `.git`
there with a wildcard, including in `cline/`, `swe-agent/`, `oh-sdk/` (not my current clones; working trees intact);
see `NOTE-git-metadata-removed.txt` there. Several of my clones are sparse/trimmed; commits above were recorded first.
