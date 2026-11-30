# REQ-037 / algorithms — deterministic local retrieval mechanisms (2026-11-30)

Scope: retrieval that runs locally without AI inference. No model calls were made for the measurements.
Evidence class: 1 independent reproducible, 2 academic with code+data, 3 vendor benchmark, 4 isolated experiment,
5 anecdotal, 6 unverifiable. "LOCAL" = measured here (class 4). External pages were read as extracted text
(selected passages, not cover to cover). The extraction dropped some formulas and numbers; gaps are marked.

## 1. Key findings

1. **At our scale latency does not justify an index** [L1, class 4]. `rg` warm: 12–17 ms (Pictures, 78 MB),
   22–47 ms (Metodología, 366 MB searchable); data-cold 51–132 ms. One model call costs ~5–7 s (REQ-033).
2. **Indexes work but cost more than they return here** [L1; S1, S2]. SQLite FTS5 trigram: 0.1–31 ms per
   query, no missed files on 11 tested literals, but 3.5–3.6× the indexed text on disk (zoekt documents ~3.5×).
3. **Result shaping saves bytes, not calls** [L2]. `rg -M 200` cut one query from 653 KB to 78 KB. Grouping
   hits by enclosing symbol cut 25 searched identifiers from 58 KB to 27 KB (−54 %). That is ~1 KB per query,
   against ~18–30k input tokens per extra call.
4. **"Return the bodies with the search result" has a low ceiling in our traces** [L3, class 4]. Even attaching
   *every* enclosing symbol body of *every* earlier hit (no budget, a perfect-recall upper case) would have fully
   covered only 6 % of later read turns (14 % covered ≥50 %); on turns made only of <400-line code ranges, 10 %
   (22 %). Cost: median +66 KB per run.
5. **Chaining is real but already partly batched** [L4]. In 80 baseline read-only runs (median 5 API calls),
   91 % of follow-up tool turns read files and 69 % read only/mostly files whose paths an earlier output had
   shown. 88 % of tool turns already chain or parallelise commands. Path discovery is rarely the bottleneck.
6. **The positive structural-index result bundles AI embeddings and is only partly reproducible** [S9, class 3].
   SuperAGI reports resolve 41.9→50.4 %, turns 36.2→28.3, $/cell unchanged (Opus 4.7). The index is vectors +
   BM25 + call graph, with no per-component ablation; its backend and harness are not released.
7. **Small-model study: embeddings, not the code graph, carried the gain** [S10, class 2 claimed]. Structural
   tools added +0.06–0.10 function Acc@10, +0.03 at 32B, mainly by showing gold code more often.
   Evidence against building a deterministic graph for strong models.
8. **Negative/neutral on the search tool itself** [S11, S12, class 2]. With the LLM fixed, a SWE-agent localized
   about the same with shell grep, BM25, dense or a router (any-hit differs by query type). In a preliminary
   LSP study grep needed fewer tokens than LSP for localization (Sonnet 606 vs 1,319; Opus 920 vs 971; Haiku
   reversed, 11,911 vs 8,799); LSP gave precision, not recall, and location-only LSP failed renames.
9. **Interface/composition can cut calls more than a better ranker** [S13, class 2]. Python CodeAct vs
   bash-only: −41.6 % steps, −56.3 % tokens, similar resolve (abstract). Sonnet 4.5: 80→55 steps, while total
   observation tokens barely moved (32.7k→28.9k). Finer-grained "atomic" tools cost *more* on Sonnet 4.5.
10. **More graph context can hurt; summarized search beats paged search** [S14, S15]. RepoGraph variants: 2-hop
    flattened (10.5k tok) resolved 26.0 vs 29.7 for 1-hop (2.3k). SWE-agent ablation: summarized search 18.0 %,
    no search tool 15.7 %, iterative (paged) search 12.0 % (GPT-4 Turbo, old).
11. **Lexical ranking is strong when the query holds rare identifiers, which agents write themselves**
    [S12, S16, S17]. BM25F with symbol/filename boost ×5: ~+20 % on Sourcegraph's internal evals (class 3).
    Locally, split-token BM25 produced false friends and, unscoped, ranked logs/patches/run artifacts first:
    **corpus scoping mattered more than the ranker** [L5].
12. **Bottom line.** No deterministic mechanism has evidence of beating variant L on calls for Claude-class
    models on repos of our size. The best local candidate remains a *task-start* pack (REQ-034 HE1000 vs H:
    −36 vs −26 % tokens Haiku, −43 vs −34 % Sonnet, but Haiku judge 64 vs 75 %; unproven on held-out). A new
    engine should be a **CLI called from Bash** (no tool schema), not an MCP, and must pass a call-count test.

## 2. Source registry (details and required fields in §3.5)

| id | source | date | class | read |
|---|---|---|---|---|
| L1–L5 | local measurements (this report §3.1–3.3) | 2026-11-30 | 4 | — |
| S1 | Cox, Regular Expression Matching with a Trigram Index | 2012-01 | 4 | passages |
| S2 | zoekt design doc + `gitindex/index.go` | HEAD a1aea72800f1 | 5 (design doc) | passages |
| S3 | GitHub, The technology behind GitHub's new code search (Blackbird) | 2023-02 | 3 | passages |
| S4 | Marti (Cursor), Fast regex search: indexing text for agent tools | 2026-03-23 | 3 | passages |
| S5 | Elhage, Regular Expression Search with Suffix Arrays | 2015-02-01 | 5 | passages |
| S6 | Aider repo-map post + `aider/repomap.py` | 2023-10-22; 5dc9490bb35f | 5 | passages + code |
| S7 | Salis et al., PyCG | 2021-02 (arXiv 2103.00587) | 2 | abstract |
| S8 | github/stack-graphs | archived 2025-09-09; fcb7705d5b38 | — | repo page |
| S9 | Bhola et al., Code Isn't Memory | 2026-06-21 | 3 | main sections |
| S10 | Bellam, How Much Do Structural Tools Help Small Coding Agents? | 2026-10-25, v2 11-09 | 2 (claimed) | abstract + limits |
| S11 | Xu P., Does a Language Server Save Tokens for Coding Agents? | 2026-06 | 2 (small) | main tables |
| S12 | Xue et al., Embeddings vs. Grep | 2026-11-16 | 2 | main + App. Q |
| S13 | Xu X. et al., The Devil Is in the Interface | 2026-08-11 | 2 | main + tables 7–8 |
| S14 | Ouyang et al., RepoGraph (ICLR 2025) | 2024-10, v2 2025-03 | 2 | partial |
| S15 | Yang et al., SWE-agent | 2024-05, v3 2024-11 | 2 | Table 3 |
| S16 | Chen et al., LocAgent (ACL 2025) | 2025-03, v2 04-29 | 2 | tables 6–7 |
| S17 | Tibshirani (Sourcegraph), Keeping it boring (and relevant) with BM25F | 2025-04-04 | 3 | passages |
| S18 | Rafiei Oskooei et al., Deep Agentic Search for Repo-Level Code QA | 2026-08-02 | 2 (code link not found) | partial |
| S19 | Qin & Xie, Agent Retrieval Bench (also in REQ-035) | 2026-07 | 2 | partial |
| S20 | Zhang et al., cAST | 2025-06, v2 10-02 | 2 | abstract only |
| S21 | Cormack, Clarke, Büttcher, Reciprocal Rank Fusion (SIGIR 2009) | 2009-07 | 2 | **not opened** (search listing) |

Abstract only, not load-bearing: arXiv 2607.11046 (code representations: LLM summaries, i.e. AI at index
time), 2605.15184 ("Is Grep All You Need?": conversational memory, not code), Antal et al. 2405.07206 (static
JS call-graph tools). Not opened: LSIF spec, OrcaLoca, CodexGraph. SCIP README and ctags manual were fetched
but not analysed; no claim rests on them. `SauravBellam/swe-benchmark-probing` (S10's link) returned
"repository not found" to `git ls-remote` today; the arXiv comment says release comes "in the near future".

## 3. Details

### 3.1 Local measurements (L1, L5)
Machine: 16 threads, 30 GiB, btrfs NVMe; ripgrep 15.2.0, ast-grep, SQLite 3.54.1; tree-sitter 0.27 wheels in a
temp venv. zoekt, ctags, tantivy are not installed (none installed). "Data-cold" = `posix_fadvise(DONTNEED)` on
every searched file; directory/inode caches stayed warm, so a true cold boot is slower. 3 cold, 11 warm runs.

| | Pictures snapshot @5f9104980 | Metodología working tree |
|---|---|---|
| files seen by rg / indexed (≤1 MB, text) | 4,112 / 4,032 | 5,514 / 5,429 |
| searchable bytes / indexed text | 77.8 MB / 50.6 M chars | 366 MB / 168 M chars (checkout 19 GB, mostly ignored bitácora data) |
| rg warm, selective query / `import` | 12–16 / 17 ms | 24–25 / 47 ms |
| rg data-cold | 51–60 ms | 109–132 ms |
| git grep `import` (tracked only) | 26 ms | 95 ms |
| ast-grep pattern over `src/` / outline 1 file | 242 / 37 ms | — |
| FTS5 trigram build / size / query | 6.3 s / 177 MB / 0.1–9 ms | 40.8 s / 612 MB / 0.1–31 ms |
| FTS5 BM25, camel/snake split: build / size / top-10 | 3.4 s / 69 MB / 0.2–1.8 ms | 17.6 s / 275 MB / 0.3–4 ms |
| tree-sitter symbol table (TS/JS/Py): build / size / lookup | 6.6 s / 5.6 MB (35k symbols) / <0.01 ms | 2.3 s / 2.0 MB (8.5k) / <0.01 ms |
| replace 1 file: trigram / BM25 / symbols | ~37 / 29 / 25 ms | ~58 / 60 / 27 ms |
| freshness check: stat all files / git status or ls-files -s | 5 ms / 7–9 ms (status) | 8 ms / 3–4 ms (ls-files -s) |

- Replace times for FTS5 include an unindexed path lookup (10–39 ms); a rowid map would remove it.
- Skipping files >1 MB or with NUL bytes means an index silently differs from rg (80–85 files here).
- The comparison favours the index: SQLite is queried in-process; an `rg` call includes process start. A CLI
  over the index pays Python start-up plus the stat check (not measured), comparable to rg itself.
- Extrapolation only (linear, not measured): rg would approach 1 s at several GB of searchable text. GitHub
  reports ~0.6 GB/s/core in memory [S3]; Cursor reports >15 s rg calls in large monorepos [S4].
- BM25 sanity (not a relevance benchmark): for `TOPE_FOTOS_POR_HORA` rank 1 was `tope-fotos-hora.ts`, which lacks
  the literal (definition file rank 2); for `generador-flux` rank 1 was right but 1/10 contained the literal; in
  Metodología, `def main` top-3 were `.diff`/fixture artifacts and `bm25` top-3 were this REQ's raw agent logs.

### 3.2 Result shaping (L2)
| query (Pictures) | rg plain | `-M 200` | `-l` |
|---|---|---|---|
| `presupuesto` | 653 KB (one 164 KB line) | 78 KB | 8.6 KB |
| `isAuthenticatedRequest` | 11.2 KB | 11.2 KB | 1.8 KB |
| `export (async )?function \w+` | 612 KB | 592 KB | 58 KB |

- `--heading` saves a further 2–22 % (path printed once). Claude Code's own limits (30k-char Bash spill, Grep
  caps, REQ-035) already contain the worst cases.
- Prototype on the 25 most-searched identifier-like names in 136 Pictures read-only sessions (all variants),
  baseline `rg -w -M 300`: grouped by file → enclosing symbol, import lines collapsed to line numbers, first
  matching line per symbol: 57.7 KB → 26.7 KB (−54 %; median ratio 0.49). Adding ≤2 definition bodies of
  ≤80 lines: 38.7 KB (−33 %). This is **lossy** (drops text of 2nd+ hits in a symbol), not lossless
  compression; REQ-035 notes aggressive compression broke edit anchors.
- Truly lossless options: heading mode, dedup of identical lines across copies/worktrees with a path list.

### 3.3 Can richer results cut calls? (L3, L4)
Data: stream-json traces in `evals/results/*/streams` (contaminated folder excluded); heuristics on command text.

| group | runs | median API calls | search+read turns | turns already batched | follow-up turns that read | …of already-shown paths (≥80 %) | re-reading a file |
|---|---|---|---|---|---|---|---|
| read-only, A | 80 | 5 | 84 % | 88 % | 91 % | 69 % | 42 % |
| read-only, lean | 56 | 6 | 46 % | 69 % | 73 % | 65 % | 21 % |
| read-only, pack | 64 | 5 | 58 % | 79 % | 83 % | 62 % | 28 % |
| edit, A / L-or-lean | 44 / 48 | 6 / 7 | 44 / 24 % | 74 / 65 % | 67 / 59 % | 48 / 46 % | 39 / 23 % |

Percentages of read/shown/re-read columns are over follow-up tool turns. "lean" mixes H and L in each task type.

- **Definition-inline replay:** of 320 read turns after a search (136 Pictures read-only sessions), 76 (24 %)
  touched the definition of a previously searched identifier, but only **12 (4 %) consisted solely of such
  reads**, the most a "return the definition too" feature could have removed (~0.1 call per run).
- **All-enclosing-bodies replay (upper case):** hits parsed from earlier `path:line:` outputs (all variants),
  expanded to enclosing top-level symbol. 283 read turns: 16 (6 %) ≥80 % covered, 40 (14 %) ≥50 %. Ranged
  (<400 lines) code reads only: 158 turns, 10 % / 22 % (`expand_v2*.py`; `cat | head`/`| sed` counted as ranges). Unbudgeted extra: median 65.7 KB/run (IQR 15–126 KB),
  roughly 16k tokens at 4 chars/token, then re-sent on every later call.
- Read shapes in the same sessions (977 file reads): whole file 418 (`cat` 256, Read without limit 162), `sed`
  <400 lines 308, `cat` piped to head/sed/grep 219, Read with limit 32. So ~43 % are whole-file reads.
- Caveats: only TS/JS/Py symbols as listed in `index_bench.py` (nothing for SQL, MD, JSON); in the 4 % figure a
  piped `cat` counts as a whole file, which is lenient (keeps it an upper bound); one repo; counterfactual agent behaviour unknown
  (a richer result may change what the agent asks next, in either direction). It bounds "same reads, fewer
  calls", not every possible effect.
- Floor: the median baseline run has 4 tool turns + 1 answer. Saving one call is ≈ −20 % calls, the size of the
  n=4 noise seen in REQ-035 (±15–20 %); it cannot go below ~2 calls.

### 3.4 Mechanism trade-offs
| mechanism | precision / recall | speed, memory | edits / branches / worktrees | could cut calls? |
|---|---|---|---|---|
| scan (`rg`, `git grep`) | exact regex; full recall within ignore rules | §3.1; no state | always fresh; `git grep <rev>` reads any commit with no checkout | no by itself; multi-pattern batching already used |
| trigram (Cox, zoekt, FTS5) | candidates, then verify: exact; needs ≥3 chars; weak regexes fall back to scan | ms; Cox ~20 % of corpus (document-level), zoekt ~3× index, ~3.5× shard, 1.2× RAM [S1, S2] | needs overlay; zoekt delta builds refuse submodules, changed branch sets, compound shards, too many shards [S2] | no: same results, faster |
| sparse n-grams | fewer, rarer lookups than trigrams; more index entries [S3, S4] | built for monorepo / 115 TB scale | Cursor: base commit + layer for user/agent changes [S4] | no |
| suffix array [S5] | exact substring, regex via ranges | in-memory structures much larger than text | costly to update; suits static corpora | no |
| BM25 / BM25F + code split [S12, S17] | ranked, not exhaustive; false friends from sub-tokens [L5] | ms; the §3.1 split-token index (stores its text) is ≈1.4–1.6× the indexed text | per-file replace is cheap; corpus statistics drift is minor | only if top-k replaces 2–3 exploratory greps; unmeasured |
| ctags / tree-sitter symbols | definitions good; references name-based, ambiguous | seconds; MBs | re-parse changed file ~25 ms incl. commit | `def`/outline: ≤4 % of read turns here (§3.3) |
| SCIP / LSIF / LSP | typed references, high precision; misses comments/strings [S11] | needs per-language indexer or live server, build config | index tied to a commit/build; dirty trees need re-index | refs-with-line-text cut follow-up reads in [S11]; no token saving for strong models |
| stack graphs | name resolution from tree-sitter | — | **archived 2025-09** [S8] | do not adopt |
| import graph | cheap, fairly precise for static imports; misses dynamic/DI/HTTP/queue links | seconds | incremental per file | answers "who imports X" in one call, which one `rg` already does |
| call graph | PyCG: ~99.2 % precision, ~69.9 % recall on its benchmark [S7]; TS dynamic dispatch not assessed here | seconds to minutes | invalidation spans files | LocAgent ablation: multi-hop traversal adds little vs search [S16] |
| PageRank / personalized PageRank (Aider) [S6] | heuristic file/symbol priority; no accuracy study opened for the ranking itself | small; tag cache by mtime | mtime cache is fine per checkout, weak across worktrees | possible at task start only |
| RRF [S21] | merges ranked lists without score calibration | trivial | — | no direct effect; S12 reports dense+BM25 fusion helps (needs embeddings) |
| identifier query expansion | the strong evidence is LLM-written identifiers [S12] (AI). Deterministic variants (case styles, split/join, co-occurrence) have no evidence opened | trivial | — | could avoid a "zero hits, retry" call; frequency unmeasured |
| AST chunking [S20] | +4.3 Recall@5 (RepoEval), +2.67 Pass@1 (SWE-bench generation) with RAG retrievers | build-time | per file | irrelevant without chunk retrieval; S12: whole-file BM25 beats chunked BM25 as a file-level baseline |
| outline → symbol → body | fewer bytes per step | trivial | — | **adds** calls unless the first answer suffices; agents here prefer whole files |
| result budget (`-M`, caps, grouping) | lossy unless totals + recovery handle are kept | trivial | — | no; paged search was worse than no search tool [S15] |

Robustness design if anything is built: key per-file artifacts (symbols, tokens, trigrams) by **git blob OID**
(`git ls-files -s`) so branches and worktrees share them; overlay for modified/untracked files from
`git status`; build the path→blob view per query; never answer from a stale entry; fall back to `rg`. This is a
design inference (zoekt and Cursor use related commit-plus-overlay/delta ideas), not a tested system.

### 3.5 Source records
Format: what / method, sample, baseline → result; limits; code+reproduce; applicability. No external code was
run. Commit ids are repo HEADs seen today (not necessarily the paper's version).

- **S1** Russ Cox. https://swtch.com/~rsc/regexp/regexp4.html · github.com/google/codesearch @74a12a911a79. Method:
  regex → trigram boolean query → verify. No models; one example (Linux 3.1.3, 420 MB → 77 MB index). Baseline:
  scan. Limits: 2012 hardware, no agents; indexer skips some files. Reproduce: `cindex`, `csearch`. Applies: design.
- **S2** zoekt maintainers (Sourcegraph). https://github.com/sourcegraph/zoekt/blob/main/doc/design.md @a1aea72800f1.
  Positional trigrams, ctags symbols, optional BM25. Size figures are the authors' rules of thumb; no benchmark,
  models or tasks. Code open; delta limits read in `gitindex/index.go` `prepareDeltaBuild`. Applies: only at scale.
- **S3** Timothy Clem (GitHub), 2023-02. https://github.blog/engineering/architecture-optimization/the-technology-behind-githubs-new-code-search/
  Sparse grams, commit-consistent results; 115 TB, cluster. Baseline: rg napkin math (13 GB file, 2.77 s, 8 cores).
  Vendor, no code to reproduce. Applies: shows the scale where scanning fails (≫ ours).
- **S4** Vicent Marti, Cursor. https://cursor.com/blog/fast-regex-search. Local sparse n-gram index, mmap lookup table,
  git-commit base + change layer. Motivation: rg >15 s on large monorepos. No agent task/call/token ablation found
  in the passages read; proprietary. Applies: only for very large repos; saves wall time, not calls.
- **S5** Nelson Elhage. https://blog.nelhage.com/2015/02/regular-expression-search-with-suffix-arrays/. livegrep design
  write-up; no controlled benchmark used here. Code: livegrep (not inspected). Applies: no.
- **S6** Aider project (post author not captured). https://aider.chat/2023/10/22/repomap.html; `aider/repomap.py` @5dc9490bb35f.
  tree-sitter tags → referencer→definer graph, edge ∝ √refs, ×10 mentioned identifier, ×10 snake/kebab/camel ≥8
  chars, ×0.1 `_private` or >5 definers, ×50 referencer in chat; personalized PageRank seeded by chat/mentioned
  files and path matches; token-budgeted render (post: default 1k); cache by mtime. Post has no ablation, sample
  or baseline. Independent retrieval-only evidence: S19. Applies: cheapest recipe for a query-seeded pack.
- **S7** Salis, Sotiropoulos, Louridas, Spinellis, Mitropoulos, "PyCG". https://arxiv.org/abs/2103.00587. Assignment-graph static analysis; micro +
  real-package benchmarks; 0.38 s/kLoC. Abstract only; repo not inspected. Python only. Applies: call-graph recall caveat.
- **S8** https://github.com/github/stack-graphs @fcb7705d5b38: "archived by the owner on Sep 9, 2025", unsupported.
- **S9** Bhola, Krishnan, Kurmala, Mukunda (SuperAGI). https://arxiv.org/abs/2606.22417; data
  github.com/TransformerOptimus/supercoder-eval @1127e1b29caf. SuperCoder with/without index tools; OpenCode
  cross-check. Opus 4.7; 91 SWE-PolyBench Verified + SWE-bench Pro instances (Go/Java/Python), 3 seeds.
  Resolve 50.4 vs 41.9 (off), OpenCode 45.3 (not significant); turns 28.3/36.2/36.0; $/cell 1.15/1.19/1.32;
  acc@5 84.5/44.3/75.3 (p-values lost in extraction). Limits: authors sell the harness; vector+BM25+graph bundled;
  harness internal, sandbox/backend unreleased (README: metrics DB + analysis, `analysis/stats.py`); no TS/JS.
  The ablated "off" arm localizes far worse than OpenCode, which suggests a weak baseline. Reported mean tokens
  (10.1k/11.1k) look too small to be cumulative input; definition unclear. Applies: low (not deterministic).
- **S10** Saurav Bellam (UT Austin). https://arxiv.org/abs/2610.33958. Pre-registered (OSF submitted after runs,
  before outputs were read, per paper); Qwen3 0.6–32B, Gemma 4; 500 held-out SWE-bench tasks, 4 tool sets +
  placebo, 5 seeds, 170,500 episodes; metric: function localization. Limits: Python, no model >32B, no
  resolution, embedding tool brings a second model. Code link unavailable today. Applies: direction only.
- **S11** Pengcheng Xu. https://arxiv.org/abs/2608.13568; github.com/Poytr1/lsp-vs-grep-token-study @2da85f26f9fb
  (README: `python harness/harness.py --arms A_grep,B_lsp,C_both,D_forced ...`, needs API key). Opus 4.8, Sonnet
  4.6, Haiku 4.5; requests, remeda, hono; ~6 tasks per class, 2–3 rollouts. Localization: LSP-only costs more for
  Opus/Sonnet, less for Haiku. References (Opus): F1 0.706 grep vs 0.778 LSP, precision 0.76 vs 1.00, recall
  0.67 vs 0.66, tokens 1,136 vs 1,347. Limits: tiny, small repos likely in training data, "tokens-to-success"
  is not our cumulative input; the author reports degraded web search while writing related work. Applies: yes.
- **S12** Xue, Zhang, Liao, Qin, Mu, Yu. https://arxiv.org/abs/2611.20455; github.com/hq-bench/repo-premium
  @9b0cb03ce146 + HF dataset (README: `scripts/run_retrieval.py`). File-level retrieval, six languages, PRs
  2022–2026, preregistered pool over 91 repos; BM25 vs 13 dense checkpoints. Dense lead shrinks against a fair
  whole-file BM25; LLM-added identifiers close it on Python; dense+generated-BM25 RRF is still best (table 3).
  Agent test: mini-swe-agent, open-weight LLM fixed: tool swap changes exact-match little, LLM choice matters
  more; no tests run; any-hit does differ by query type. Their first agent run was invalid because the fix was
  reachable via git history. Limits: labels = edited files; BM25 tuned on eval queries. Applies: high.
- **S13** X. Xu, Saghir, Wu, Côté, Wang, Lakkaraju, Pei, Zhang. https://arxiv.org/abs/2608.11386;
  github.com/XZ-X/tool-arch-study @fd3fbbe111f1 (`pip install -r scripts/requirements.txt`;
  `python scripts/reproduce_from_processed.py`). Six tool architectures, Qwen3Coder-30B / Kimi-K2.5 / Sonnet 4.5,
  11,700 trajectories, SWE-style issue fixing. Resolve similar across designs; structured tools more consistent;
  NL search raises recall, lowers precision; CodeAct fewer steps. Table 8 (Sonnet 4.5): out tokens
  27.2k→18.1k, observations 32.7k→28.9k. Limits: savings partly from fewer verbose writes, not search; not
  Claude Code. Applies: composition (one script doing search+filter+read) is the call lever; Bash already allows it.
- **S14** Ouyang, Yu, Ma, Xiao, Zhang, Jia, Han, Zhang, Yu. https://arxiv.org/abs/2410.14684;
  github.com/ozyyshr/RepoGraph @6c3977d87845 (reproduction not checked). Line-level def/ref graph, ego-graph
  retrieval as plug-in; SWE-bench Lite (300), CrossCodeEval; GPT-4/4o. Abstract claims gains in all four host
  methods (per-row deltas lost in extraction). Variant ablation above. Limits: old models, SWE-bench contamination.
- **S15** Yang, Jimenez, Wettig, Lieret, Yao, Narasimhan, Press. https://arxiv.org/abs/2405.15793;
  github.com/SWE-agent/SWE-agent @3ea751c087f3 (reproduction not re-checked). GPT-4 Turbo, SWE-bench Lite
  ablations: summarized 18.0, iterative 12.0, none 15.7; viewer 30/100/full lines 14.3/18.0/12.7. Limits: 2024
  model; differences of a few points. Applies: return one complete bounded result; don't force paging.
- **S16** Chen, Tang, Deng, Wu, Wu, Jiang, Prasanna, Cohan, Wang. https://arxiv.org/abs/2503.09089;
  github.com/gersteinlab/LocAgent @4935b557326c (reproduction not checked). Graph + BM25 tools, SWE-bench Lite
  (274 used) and LocBench. Qwen2.5-7B-ft ablation, file Acc@5 / func Acc@10: full 88.3/71.5; no traversal
  86.1/66.1; no BM25 75.2/60.2; no SearchEntity 69.0/53.3. On LocBench with Claude 3.5: LocAgent 83.4/59.3 vs
  OpenHands (shell) 79.8/59.1: function-level essentially tied. Limits: fine-tuned models, localization only.
- **S17** Julie Tibshirani. https://sourcegraph.com/blog/keeping-it-boring-and-relevant-with-bm25f. Filename and
  symbol matches counted ×5 in term frequency; "~20 %" on internal evals; sample, data and code of the eval not
  published (zoekt itself is open). Applies: ranking recipe if we ever rank.
- **S18** Rafiei Oskooei et al. https://arxiv.org/abs/2608.01507. SWE-QA, 15 repos, 720 questions, four
  models (price sheet names Gemini 2.5 Flash, 2.5 Pro, 3 Flash; fourth not captured); embedding search 65.2 % vs grep-by-subagent 46.2 %, <½ cost per correct; 41.8 % of subagent failures at
  hand-off. Confounded (tools and orchestration co-vary, authors say so); no study-specific code link found in the
  extract. Applies: warns against delegated search; says nothing about deterministic indexes.
- **S19** Bowen Qin, Yi Xie. https://arxiv.org/abs/2607.24882; github.com/eyuansu62/agent-retrieval-bench
  @9e4d68937f29, HF dataset (`pip install -e .`). 427 samples, 25 repos; lexical, BM25, RepoMap, embeddings. No
  family dominates; RepoMap best gold yield at 8k tokens (0.379); embeddings lead MRR/R@20; logged agents miss all
  gold files in 27–35 %. Seed pilot (45 samples, 1 run): retrieved seed beats random for file F1 with less later
  exploration. Limits: retrieval, not patch success.
- **S20** Yilin Zhang, Zhao, Wang, Yang, Wei, Wu. https://arxiv.org/abs/2506.15655. Abstract only; models, sample and code not checked.
- **S21** https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf — not opened; k=60 as commonly cited.

## 4. What would change the decision / open questions

**Decision now:** do not build or install an index. Keep `rg`/`git grep`. Variant L is the bar.

Which mechanisms could cut **calls** (ordered by plausibility, none proven against L):
1. **Task-start deterministic pack** (seed identifiers → defs + callers + import neighbours, query-seeded
   PageRank, ~1k tokens). Removes the orientation turn; existing evidence REQ-034 (~9–10 points over H, accuracy
   signal mixed) and S19's small seed pilot. Weak when the task names no identifiers.
2. **One composed command** (`ctx A B C` → defs, grouped references with line text, nearby tests, in one bounded
   answer). Rests on S13/S11; our replays say do not expect much from bodies alone, and agents already batch.
   Most plausible niche: rename / "who is affected" tasks, where line text avoids follow-up reads.
3. **Never-empty, never-flooded results** (case-variant fallback on zero hits; `-M`, totals, exclude
   logs/artifacts/fixtures by default, state what was omitted). Cheap hygiene; avoids some retries; unmeasured.

Not call levers: trigram/suffix/sparse-gram indexes, caching, byte compression, call-graph infrastructure.

**Evidence that would reverse this:**
- Repos in use reaching multi-GB searchable text or measured rg p95 > ~1 s (then trigram + blob-keyed overlay).
- An offline replay on long multi-file traces showing ≥20 % of tool turns removable by a concrete, budgeted,
  non-oracle response format (here the oracle-like version gave 6–15 %).
- A paired run against **L**, not A: L vs L + CLI (a few instruction lines, no MCP), 6+ held-out multi-file /
  impact tasks, pre-registered primary metric = API calls, then cumulative tokens and hidden-test/fact accuracy.
  Require ≥1 call saved at median with no accuracy loss; needs more than n=4 pairs (noise ±15–20 %).
- An independent, released ablation of a **non-embedding** index on Claude-class models showing fewer calls.
- Large unfamiliar repos, or weaker models: S10/S11 suggest tools help small models more.

**Open:** frequency of zero-hit retries; behaviour on long (>50-call) sessions (our traces are 5–7 calls, and
REQ-035 found 97–100 % cache reads); shared artifacts for N parallel agents; call-graph quality on TS; whether
S9's gain survives without embeddings.

**Reproduce the local part:** scripts in `~/.cache/req037-algorithms/` (`rg_lat.py`, `index_bench.py`, `peak.py`,
`traces.py`, `absorb.py`, `reads.py`, `expand_v2.py`, `expand_v2_ranged.py`; outputs `work/*.out`; fetched page texts in `web/`).
Run with `python -I` (index_bench: `venv/bin/python -I index_bench.py <repo> <outdir> <queries…>`; the venv and
SQLite files were deleted to free disk: recreate with `uv venv` + `tree-sitter tree-sitter-typescript
tree-sitter-python`). These scripts are outside version control.

**Incident:** `/tmp` (tmpfs, user quota) hit "Disk quota exceeded" during this work, losing one command's output.
I removed only my own `/tmp/req037-measure` and moved to `~/.cache`. `/tmp` still holds several GB of other
sessions' folders (including `/tmp/req037-clones`, 569 MB, not created by me); nothing else was touched.
