# REQ-037 / traces — where exploration costs tokens and time in our own agent traces (2026-11-30)

No model calls were made for this analysis. Basis: saved benchmark streams (REQ-033/034/035) and 22 long local
Claude Code sessions (aggregates only). **Observed** = usage fields, timestamps, tool arguments and results.
**Derived** = arithmetic or heuristics on them. **Ceiling** = counterfactual with agent behaviour held fixed. It is an
upper bound, not a forecast.

## 1. Key findings

1. **The target must beat L/H, and what is left is mostly extra round trips.** Ceiling for an ideal context pack that
   still leaves one exploration call: read-only tasks on H (the read-only analogue of L) **−65 % tokens / −29 %
   billed**. Edit tasks on L **−22 % / −10 %** (per-run median −20 % / −9 %). Long interactive sessions **−18 % / −17 %**,
   or **−10 % / −9 %** if only code exploration is addressable. [S1, S2; class 4]
2. **Billed ceilings are about half the token ceilings or less in short tasks.** The pack must still be written to cache
   (2×) and the answer or edit is still generated (5×). For read-only A, removing 82 % of calls gives −79 % tokens but
   only −28 % billed. Delivering half the content raises this to −44 %. [S1; 4]
3. **E1000 achieved part of the ceiling; on top of H the pack added about nothing for Sonnet.** E1000 vs A (Haiku,
   n=8): −25 % tokens, −11 % billed (CI crosses 0), against a −61 % / −23 % ceiling. HE1000 vs **H**: Haiku −11 % tokens
   [−22,−1] / −2 % billed; Sonnet medium **+10 %** [−21,+12] / **+12 %** [−12,+49] (n=14 each). Most of HE1000's
   published −36/−43 % came from H. [S1; 4]
4. **Pack recall is the visible gap.** In E1000/HE1000 runs, on average 61–66 % of the files the agent then opened
   were **not in the pack**. Only 2–5 % (median) of later tool-output characters repeated pack lines, so agents mostly
   did not re-fetch what they were given; they needed other material. [S1; 4]
5. **Smaller search output has a low realistic ceiling.** Halving every search-only output saves 6–7 % tokens and
   5–8 % billed on H/L, and **<2 %** in long sessions. Capping all explore outputs at 2k chars gives 12–17 % tokens
   and 11–22 % billed, assuming no follow-up call. One extra call erases much of that. [S1, S2; 4]
6. **Redundant reading is nearly irrelevant.** Repeated lines are 4–9 % of explore characters. Removing them all saves
   **only 0.4–2.0 % tokens and 0.4–3.3 % billed**. Fully contained range re-reads: 1.7 % of file reads in benchmarks, 4.7 %
   in long sessions. There were 0 identical repeated calls in the 168 native-tool benchmark runs. [S1, S2; 4]
7. **Failed or noisy searches are rare.** Entirely empty search-only calls: 11/366 (3.0 %) and 15/540 (2.8 %). Lines
   from node_modules, lock or minified files: about 1.7k chars in 1,240 benchmark tool calls and 1.0k in 5,372
   long-session calls. Outputs over 25k chars: 2/1,240 and 15/5,372, none of them search-only. [S1, S2; 4]
8. **Search chains are real, but mostly "follow what was just found" or narrowing.** In long sessions, 43 % of
   follow-up searches use a term first seen in earlier output (a hop), 32 % share a term with an earlier pattern, 22 %
   use only earlier terms, and 3.5 % use wholly new terms. Yet 377 of 662 exploration runs (57 %) are a **single
   call**, which a mid-task retriever cannot collapse. Replacing each chain with one call saves only 11 % tokens /
   10 % billed (code only: **7 % / 6 %**). [S2; 4]
9. **In long sessions, exploration is a minority.** It is 24 % of API calls, 20 % of cumulative input, 20 % of billed
   and about 9 % of timed model+tool time. Git/process/server/log inspection (26 % of calls) and editing (22 %) are each
   comparable or larger. Mean context is about 283–295k per call, so **call count** dominates: cache reads are 78 % of
   billed-equivalent. [S2; 4]
10. **Search is done through Bash even when native tools exist.** Long sessions: `grep` 2,156 ops, `ls` 941, `sed -n`
    749, `cat` 707, `tail` 394, versus `Read` 272. In default A explore runs: `rg` 409, `cat` 196, `sed` 168,
    `Read` 12. Under H/L, Read and Grep take over. A new search tool must work or intercept in this habit; in REQ-033,
    CodeGraph runs still used grep (136 ops vs 44 MCP calls). [S1, S2; 4]
11. **Time:** in short read-only runs exploration is 43–47 % of timed model time, and tools are about 1 % of
    model+tool time. A faster index therefore saves nothing measurable; only fewer model calls do. In edit and long
    sessions exploration is 2–9 % of timed model+tool time. [S1, S2; 4]
12. **Verdict:** a "better search engine" aimed at output size, noise or re-reads cannot materially beat L here. The
    only sizeable lever is **removing model round trips with high-recall, up-front or multi-hop retrieval**. Its value
    is concentrated in read-only research tasks. For edit and long sessions a perfect one is worth about 9–17 % billed,
    and a realistic one probably a fraction of that (our inference, not a measurement). [S1, S2; 4]

## 2. Source registry

All internal sources are class 4 (isolated experiment: one machine, our tasks and accounts, small n). The code and
data are local and private, so none is independently reproducible by third parties.

| id | source | data / n | models | task type | baseline | limitations | code/data, reproduction |
|---|---|---|---|---|---|---|---|
| S1 | Our REQ-033/034/035 benchmark streams; authors: Metodología agents (owner David); 2026-11-30; no URL; repo `~/dev/metodologia/evals` (REQ-035 pinned e7df9346a; commit for the others not checked) | `results/{explore-REQ-033, lean-REQ-034-pilot, lean-REQ-034-combined, edit-REQ-035-*}`. Native arms: explore A 52, explore H 28, edit A 44, edit L 44 runs (168 runs, 1,153 API calls) | Haiku, Sonnet medium/high | read-only code questions; small edits with hidden tests | A (default tools) | 6 explore tasks and few edit tasks on two repos; short sessions (6–8 calls); the combined set contains the pilot's A/H/HE Haiku cells, counted once | `/tmp/req037-traces/run_bench.py`, `pack_overlap.py` |
| S2 | 22 long interactive Claude Code transcripts from this machine; private | ≥100 calls, ≥10 edit and ≥10 explore calls; 6 Metodología (incl. HQ), 16 Pictures; main chain only; 5,410 calls; duplicate or forked copies removed by call overlap | Opus 5.5 (13 sessions, 4,055 calls), Sonnet 5.5 (9, 1,355) | real engineering and ops work | observed session | the most recent qualifying ones per project (not random); subagent sidechains excluded; includes ops and bitácora work | `pick.py` → `long.json`, `run_long.py`, `code_only.py`; transcripts not shareable |
| S3 | REQ-034 `REPORT.md` (same authors, 2026-11-30) | paired pack/lean results | Haiku, Sonnet medium | read-only | A | n=8–14 pairs | `evals/bench_lean.py`, `explore/compare.py` |
| S4 | REQ-035 `RESEARCH.md` / `REPORT.md` (same, 2026-11-30) | L results; masking replay | — | — | — | — | `evals/bench_edit.py` |

External works are **not re-opened in this task**. I rely only on what S4 records, so authors, versions, sample details
and reproduction are not re-verified here: E1 arXiv 2607.12161 "Token Reduction Is Not Cost Reduction"
(https://arxiv.org/abs/2607.12161; S4: 2,908 paired Claude Code runs, preprint) and E2 arXiv 2602.05892 ContextBench
(https://arxiv.org/abs/2602.05892; S4: retrieval quality; agents explore more than they use). No new external search
was done; this assignment is trace analysis.

## 3. Details

### 3.1 Method
- Parser: one record per unique assistant message id. Context = input + cache read + cache write. Metrics were
  cross-loaded with `explore/analyze.py:run_metrics`; paired intervals use `compare.ci`. Neither file was edited.
- Each tool call is classified from its arguments. Bash is split on `; && || newline`, and the first program of each
  pipeline decides. API-call precedence: edit > validate > vcs-write > explore (search/read of repo files, majority of
  ops) > inspect-state (git, processes, logs, /tmp, ssh, curl) > script > other. This is heuristic. A script that
  only reads files counts as "script", so exploration may be slightly undercounted.
- **Chars per token = 2.14** (regression of context growth on tool-result chars, 2,900 steps, R² 0.98; median 2.0 for
  steps over 8k chars). 2.2 is used. The usual chars/4 estimate understates tokens by about 2×. In particular,
  "E1000" was ≈4,000 chars ≈ **1.9k real tokens**.
- Persistence cost of t tokens added after call k, with m later calls in the segment: tokens = t·m;
  billed = 2t + 0.1t·(m−1). A drop in context above 30 % starts a new segment (long sessions: median 1, max 2).
- Billed-equivalent = uncached input 1×, cache read 0.1×, 1 h write 2× (5 min 1.25×), output 5×. In streams the
  per-call output is partial, so the run's total output is split by visible-text and argument chars (hidden thinking
  is therefore allocated approximately). The input billing formula matches the observed value within 0.01 % on streams.
  The idealised cache model used for counterfactuals gives 203.4M vs 213.3M observed on long sessions (−5 %: cache
  misses or expiry), so counterfactuals there are compared with the idealised base.
- Time: model = previous input timestamp → last event of the call (the first call of a stream has no previous
  timestamp and is **not timed**); tool = tool_use → result (gaps over 900 s model / 3,600 s tool are dropped).
  Long-session tool time includes sleeps, monitors and background waits.

### 3.2 Share by call class (derived)
Cells: % of API calls / % of cumulative input / % of billed.

| set | explore | edit | validate | inspect-state | answer/text | tool-output share (tokens / billed) |
|---|---|---|---|---|---|---|
| explore A (52 runs, 5.8 calls) | 82/79/79 | 0 | 0 | 0/0/0 | 17/21/20 | 26 / 36 % |
| explore H (28, 6.2) | 84/81/76 | 0 | 0 | 0 | 16/19/24 | 30 / 39 % |
| edit A (44, 7.5) | 36/32/48 | 23/23/19 | 21/24/20 | 4/4/4 | 14/14/9 | 14 / 15 % |
| edit L (44, 7.9) | 38/31/42 | 18/18/21 | 25/29/23 | 4/5/4 | 13/14/9 | 27 / 28 % |
| long (22, median 147 calls) | 24/20/20 | 22/23/24 | 4/4/4 | 26/25/27 | 10/13/11 | 38 / 34 % |

Long sessions also have script 8/8/8 and vcs-write plus other about 7/7/7. Per-session explore share of calls: median
28 % [IQR 19–30]; of cumulative input: 24 % [15–27]. Fixed context × calls is 70 % / 64 % / 81 % / 66 % / **15 %** of
cumulative input in the five sets. Cache-read share of input is 85–91 % in these short pools and 99.1 % in long
sessions. The short-run figure is lower than the ~97–100 % quoted in earlier reports because the first call's cache
write weighs heavily in 6-call runs.

Long-session context growth (10.1M tokens, derived): model output 39 %, tool text 41 % (explore 21, inspect 10,
edit 4, script 4), and other (user messages, reminders, images, estimation residual) 20 %. **Exploration output is only
about a fifth of what makes the context grow.**

Long-session explore calls by target (1,277): code only 771, code+docs 114, docs/bitácora only 252, images 58,
other 82. By chars, about 79 % involves code. 1,178 of 1,277 explore calls carry a single tool call. That call may
itself be a Bash chain, but parallel tool_use blocks are rare.

Time (explore as % of timed model time / of timed model+tool time): explore A 43 / ≈44; H 47 / ≈48; edit A 11 / 4;
edit L 23 / 6; long 17 / 9. Median latency of an explore call (model only): A 3.2 s, H 2.1 s, L-edit 1.5 s, long
3.6 s. Median context at an explore call: 36k, 24k, 19k, 229k tokens.

### 3.3 Commands and output sizes (observed)
Counts are per sub-command, so one Bash chain counts several times.
- explore A: rg 409 (`-n` 404, `-g/--glob` 244, `-i` 48, `-l` 19, `-A` 19), cat 196 (`-n` 182), `sed -n` 168,
  ls 48, grep 12, Read 12, find 5.
- explore H: Read 86 (ranged 46, full 40), Grep 71, rg 63, sed 38, cat 32, grep 29, ls 15, Glob 11. Grep usually had a
  `path` (63) and `content` mode (59); `head_limit` appeared 18 times.
- edit L: Read 69 (ranged 54), grep 67, Grep 58, ls 41, cat 21, sed 14 (+4 `sed -i`).
- long: grep 2,156 (`-n` 1,483, `-r` 572, `-E` 368, `-A` 296, `--include` 286, `-l` 166), ls 941, sed 749, cat 707,
  tail 394, Read 272 (mostly full), wc 127, find about 42+. The inspection side is mainly git log/diff/status/show,
  sleep, systemctl, df, curl, ps and ssh.

Output chars per call, as median / p90 / p99:

| kind | explore A | explore H | edit L | long |
|---|---|---|---|---|
| search-only | 2.7k / 14.5k / 25.6k | 1.9k / 8.1k / 13.8k | 2.1k / 7.5k / 14.0k | 0.9k / 3.5k / 9.8k |
| read-only | 7.3k / 18.1k / 20.7k | 2.4k / 7.8k / 18.6k | 1.8k / 6.4k / 16.1k | 1.5k / 12.4k / 29.2k |
| search+read chain | 5.9k / 17.6k / 24.7k | 5.0k / 11.4k / 19.0k | 1.6k / 6.2k / 6.2k | 2.8k / 9.6k / 20.4k |

Explore characters per run: A 38.9k (≈18k tokens), H 28.3k (≈13k tokens), edit L 11.5k, edit A 7.0k. **A pack that
truly replaces exploration must deliver roughly 5–18k real tokens, or be much more selective than the agent.**

### 3.4 Redundancy, follow-ups, noise, unused reads

| metric | 168 native bench runs | 22 long sessions |
|---|---|---|
| file reads parsed (cat/sed/head/Read) | 721 | 1,503 |
| same file read again (same segment, no intervening edit reset) | 82 (11 %) | 171 (11 %) |
| — fully contained / overlapping / disjoint ranges | 12 / 12 / 58 | 70 / 27 / 74 |
| identical repeated tool call (any kind / explore) | 0 / 0 | 53 / 25 |
| empty search-only calls | 11/366 | 15/540 |
| explore calls flagged as errors | 8 | 16 |
| exploration steps with a search, followed by another such step | 292/526 | 360/927 |
| outputs >10k / >25k / persisted to file by the CLI | 106 / 2 / 14 | 168 / 15 / 26 |
| calls with node_modules/lock/min lines (chars) | 17 (1.7k) | 16 (1.0k) |

- Of the long-session identical explore repeats checked in order, 23 returned the same output (only 1 with no edit
  call in between) and 2 had changed output. Most were probably legitimate re-checks after edits.
- Most same-file re-reads are **disjoint ranges** (paging), not waste. Range parsing misses reads done inside scripts.
  A Bash-based edit resets all tracked ranges, so re-reads can be undercounted.
- Search-chain categories (identifier tokens of ≥4 chars; lexical heuristic, so "narrowing" does **not** mean
  failure). Native bench follow-ups (411): hop 43 %, shares a term 45 %, earlier terms only 9 %, new 2 %. Long (1,373):
  43 / 32 / 22 / 3.5 %. Empty outputs hidden inside multi-command chains cannot be detected.
- Read but unused (basename neither edited nor in the final answer): explore A 8/267 files, H 5/121; edit A 20/81,
  edit L 26/94. In long sessions 433/1,079 files (40 %) were never edited nor named later in assistant text or
  non-read commands. This is only a weak "unused" proxy: reading can rule a file out or inform without being named.
  It matches the direction E2 reports, but is **not** removable waste unless a retriever can predict it beforehand.

### 3.5 Ceilings (counterfactual; same decisions, same final answer or edits, no failures)
Definitions. **keep1**: all exploration calls except one are removed; all their content is delivered up front.
**all**: no exploration calls at all. **half**: same, with only 50 % of the content. **piggyback**: content arrives
exactly when needed at zero extra round trips (long sessions). **chain→1**: each consecutive explore run becomes one
call. "Removed calls" never include a segment's last call. Savings are tokens / billed.

| ceiling | explore A | explore H | edit A | edit L | long | long, code only |
|---|---|---|---|---|---|---|
| calls classed as explore | 82 % | 84 % | 36 % | 38 % | 24 % | 16 % |
| (1) keep1 | −61 / −23 % | −65 / −29 % | −21 / −9 % | −22 / −10 % | −18 / −17 % | −10 / −9 % |
| (1) all | −79 / −28 % | −81 / −35 % | −33 / −14 % | −33 / −15 % | −19 / −18 % | — |
| (1) half | −83 / −44 % | −85 / −52 % | −37 / −19 % | −41 / −25 % | −31 / −28 % | — |
| (1) piggyback | = all | = all | −33 / −14 % | −33 / −15 % | −26 / −24 % | −16 / −14 % |
| (1) chain→1 | −67 / −24 % | −71 / −30 % | −19 / −8 % | −20 / −9 % | −11 / −10 % | −7 / −6 % |
| (2) halve search-only output | −5 / −6 % | −7 / −8 % | −2 / −2 % | −6 / −6 % | −2 / −2 % | — |
| (2) cap explore outputs at 8k chars | −8 / −11 % | −4 / −5 % | −1 / −1 % | −3 / −3 % | −5 / −4 % | — |
| (2) cap at 2k chars | −19 / −26 % | −17 / −22 % | −5 / −4 % | −12 / −11 % | −13 / −12 % | — |
| (2) all explore output → 0 (absurd bound) | −26 / −36 % | −30 / −39 % | −9 / −10 % | −22 / −22 % | −21 / −19 % | — |
| (3) no repeated lines | −2.0 / −3.3 % | −1.9 / −3.1 % | −0.4 / −0.4 % | −0.9 / −1.0 % | −0.8 / −0.7 % | — |

- (1), (2) and (3) overlap; **do not add them**.
- Per-run keep1 medians [IQR], tokens | billed: A explore 57 [50–65] | 21 [15–27]; H 59 [52–70] | 25 [20–30];
  edit A 20 | 7 [5–12]; edit L 20 [15–28] | 9 [6–12]. Per long session: keep1 19.5 [14–28] | 17 [13.5–24]; piggyback
  32 [22–35] | 28 [19–31]; chain→1 16 [7–17] | 13 [7–15]. Per-session medians differ from pooled values because one
  1,071-call session weighs heavily in the pool.
- Optimism built in: the oracle knows exactly what is needed; it also removes the output and thinking spent choosing
  searches; it adds no retriever tool schema, prompt text or MCP (REQ-033 showed these cost real tokens); and quality
  does not change.
- Non-ceiling caveat: "half" assumes the agent never needed the other half. Nothing in our data shows that is safe.
- Edit constraint (product behaviour as we know it, not tested here): the Edit tool requires an earlier read of the
  file in the session, so injected pack text may not remove the Read before an Edit. That makes edit-task ceilings
  more optimistic.
- Not every explore call is replaceable by static retrieval: 25 % or more of long-session explore calls only touch
  docs, images or other targets. Inspect-state (26 % of long calls) is outside any repository index.

### 3.6 What E1000/HE1000 actually achieved (recomputed from S1; median paired ratio, 90 % bootstrap)

| comparison | model, pairs | tokens | billed | calls | explore calls | time |
|---|---|---|---|---|---|---|
| E1000 vs A | Haiku, 8 | −25 [−40,−9] | −11 [−18,+1] | −27 | −31 [−41,−12] | −15 [−23,+1] |
| HE1000 vs A | Haiku, 14 | −36 [−49,−28] | −22 [−30,−16] | −15 | −18 | −20 [−24,+6] |
| HE1000 vs A | Sonnet med, 14 | −43 [−50,−30] | −16 [−25,−9] | −20 | −25 | −5 [−8,+3] |
| H vs A | Haiku, 14 | −26 [−39,−10] | −26 [−31,−8] | 0 | 0 | −7 |
| H vs A | Sonnet med, 14 | −34 [−43,−14] | −24 [−35,−17] | 0 | 0 | +1 |
| **HE1000 vs H** | Haiku, 14 | −11 [−22,−1] | −2 [−7,+6] | −17 | −20 | −8 [−14,−6] |
| **HE1000 vs H** | Sonnet med, 14 | +10 [−21,+12] | +12 [−12,+49] | 0 | 0 | +1 |

(All values are %.) New observation: on **billed** terms HE1000 was not clearly better than H alone (Sonnet: HE1000
vs A −16 %, H vs A −24 %; Haiku −22 % vs −26 %). REQ-034 reported tokens and cost per correct answer; keep this in
mind before treating the pack as a gain.

Pack content (regenerated with the same deterministic `context_pack.build` on the benchmark snapshot; size within
≤161 chars of the recorded pack, not byte-verified):

| variant | pack chars | pack files (median) | later opened files that were in the pack (mean) | later output chars already in pack (median) |
|---|---|---|---|---|
| E500 | 2.1k | 3 | 13 % | 2 % |
| E1000 | 4.0k | 6 | 39 % | 5 % |
| E2000 | 8.0k | 15.5 | 66 % | 5 % |
| HE1000 | 4.0k | 6 | 34 % | 2 % |

E2000 had better file recall but no better token result than E1000 (S3). The pack gives one-line hits, not the bodies
the agent needs, so recall of **files** did not turn into fewer calls (our interpretation).

### 3.7 Commonly claimed problems that do NOT (materially) occur here
Scope: these traces, these two repositories, Claude Code and these models.
- **Search output flooded by vendored, generated or lock files:** no (≈1–2k chars in total). rg's ignore rules and the
  agents' globs suffice.
- **Huge search dumps blowing up the context:** rare. No search-only output over 25k chars in the long sessions; the
  CLI persisted a few large outputs; compaction almost never triggered in S2.
- **Constant re-reading of the same code:** no (≤2.0 % of tokens, ≤3.3 % billed, even if all of it were removed).
- **Frequent empty or failed searches:** no (≈3 %).
- **Search tool execution latency:** no (tools ≈1 % of timed time in read-only runs; the time is model calls).
- **Tool output dominating the bill:** not at the level of "compress the output". All tool outputs, including
  persistence, are 34–39 % of billed in explore and long sets and 15–28 % in edit sets (our allocation). That is far
  above the ~3.3 % S4 records for E1, but E1 measures a different setup and attribution, and we did **not** reproduce
  or reconcile it. Realistic compression remains single-digit (halving search output).
- **Retrieval as the dominant activity of real sessions:** no. It is about a quarter of calls and a fifth of cost;
  operational inspection and editing are comparable or larger.
- Does occur, in line with S4's summary of E2: multi-step search chains, and files read that never show up in the
  result (3 % in explore tasks, ~25–28 % in edit tasks, ≤40 % in long sessions, by a weak proxy).

## 4. What would change the decision / open questions

Decision suggested by this data: do **not** build an engine whose value is ranking, compression, deduplication or
noise filtering. If anything is built, judge it by **API calls removed vs L/H at equal quality**, in billed terms.
- **Kill criterion (proposed):** on paired runs, ≥15 % billed saving vs H/L with no loss of hidden-test, judge or
  fact scores. On small edit tasks this exceeds even the keep1 ceiling (~10 %), so edit tasks alone cannot justify an
  engine. Read-only research and subagent exploration (ceiling ≈29 % keep1, 35 % with no explore call) is the only
  clearly viable niche, and there a retriever would need to realise more than half of the ceiling.
- **Cheap offline gate before any paid run:** replay S1 questions and measure whether a candidate's single response
  at a fixed budget (real tokens: 2k / 5k / 10k) contains the line ranges the agent actually used. If recall of used
  ranges is well below ~80 % (a proposed threshold), agents will keep searching, as with E1000.
- What would raise the value: (a) evidence that agents stop exploring when given spans with bodies and a completeness
  signal; (b) one call returning a multi-hop closure (definition + callers + tests), since 43 % of follow-up searches
  hop on a term just seen; (c) larger or unfamiliar repositories, with more empty or noisy searches and longer chains;
  (d) weaker models; (e) a delivery path that adds no schema tokens (a CLI via Bash or hook injection, given REQ-033
  and finding 10).
- What would lower it: if a realistic retriever's response is as large as the agent's own reads, billed savings
  shrink to the avoided re-sends only (compare the "all" and "half" rows).
- Not established: how much exploration is **verification** an agent repeats even with perfect context (REQ-034 p3
  hints that thoroughness matters); subagent sidechain exploration (excluded); line-level usefulness of reads; Codex
  traces (none analysed).
- Bigger levers in long sessions, outside this requirement: calls spent on inspect-state and waiting (26 % of calls),
  and context size per call (about 290k mean).

Reproduce (local only; **/tmp is volatile**, copy the scripts if they must survive):
`cd /tmp/req037-traces && python3 calibrate.py; python3 run_bench.py; python3 pick.py && python3 run_long.py;
python3 -B code_only.py; python3 -B pack_overlap.py` (code: `lib.py`, `measure.py`; saved outputs: `bench.txt`,
`long.txt`). `pick.py` selects by recency, so rerunning it later can change the long sample; `long.json` pins it.
