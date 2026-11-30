# REQ-037 / tournament — architecture tournament for repository search beyond variant L (2026-11-30)

Role: experimental architect. Inputs: `academic.md`, `github.md`, `algorithms.md`, `harness.md`, `traces.md`,
`auditor.md`, `pack_recall.txt`, `../SPEC.md`, REQ-034/035 REPORTs, REQ-036 SPEC. No new research and no model calls.
I opened no external primary source: every contradiction below could be settled from the auditor's verified text.
Two local, read-only measurements were added: (M1) REQ-035 per-run CLI cost medians from
`evals/results/edit-REQ-035-*/streams` (`total_cost_usd`: Sonnet medium 0.084, Sonnet high 0.097, held-out 0.087,
P2 long 0.124 USD; both arms pooled); (M2) Pictures history (`~/dev/pictures`, `git log --since=2026-01-01
--no-merges`): 390 commits whose subject starts with "fix", 285 of them touching a `test`/`spec` path, 230 touching
2–8 files.
Citation format: `<report>:<id>` (e.g. `aud:A7`, `tr:S1`, `alg:L3`, `har:P5`, `gh:S2`, `acad:S12`); full source
records (authors, dates, URLs, commits, method, n, limitations, reproduction) are in that report's registry and are
not repeated. Classes: 1 independent reproducible · 2 academic code+data · 3 vendor · 4 isolated experiment ·
5 anecdotal · 6 unverifiable · DOC product documentation.

## 1. Key findings

1. **Only one lever exists: removing whole API calls at equal quality.** Output shaping, dedup, ranking and noise
   filtering are bounded at ≤ 2–6 % billed on L (halve search output −6 %, no repeated lines −1 %). [tr:S1 (4);
   aud:A2 (3, +6.8 % cost for −38 % tool output); har:P5 (2)]
2. **On the current edit tasks no engine can pass the SPEC bar.** Oracle keep1 ceiling on L edits is −18…−22 %
   tokens / −8…−10 % billed, −14 % / −5 % if agents keep reading before editing (they do: 71/71 Edits). The SPEC asks
   ≥ 15 % tokens and ≥ 10 % time; billed and time ceilings are below that. [tr:S1, aud:A1 (4)]
3. **The decisive untested variable is vocabulary.** Pack recall is 1.0 on tasks whose prompt names identifiers
   (t2, t3) and 0.0 at every budget 1k–8k on symptom-only tasks (h1, t1, t4) [pack_recall (4)]. LightOn's −34 %
   tokens / −40 % cost came from 39/52 vocabulary-gap questions [aud:A7 (3)]. No task of ours tests that condition.
4. **Sonnet gained nothing detectable from the existing pack on top of lean tools** (HE1000 vs H: tokens +10 %
   [−21, +12], billed +12 % [−12, +49], n = 14; MDE ≈ 19 % / 15 %). "No gain" means "< ~15–20 % ruled out", not zero.
   [tr:S1, aud:A1 (4)]
5. **Delivery must add no schema and must use the prompt, not a hook.** Hook text is capped at 10,000 chars
   (≈ 4.5k code tokens) [aud:A13 DOC]; a useful pack needs 5–18k tokens [tr:S1]; MCP/skill add fixed context and are
   unused (Serena 3/24, ast-grep 0/72) [har:O2 (4); gh:S3 (5)]; agents search through Bash [tr:S2 (4)].
6. **Selected for prototype (max 2): P1 = vocabulary-bridging task-start pack delivered in the prompt** (C3+C5), first
   for read-only subagents/questions, then vocabulary-gap edits; **P2 = repo "how to validate" facts** (C8), aimed at
   the ≈ 4 % of L calls lost to setup-failed test commands [aud:A1 (4); har:P5/aud:A12 micro-skills −11.8 % (2)].
7. **Discarded (kept with reasons, §3):** mid-task CLI search engine (C4), embedding search as a product (C7, kept
   only as an offline recall comparator), shared exploration cache (C6), hook rewriting/compression (C10),
   Explore-subagent policies (C9, moved to REQ-036). L-noGG (C2) is decided by a single-call probe, not a benchmark.
8. **Gates before money:** P1 must reach gold-file recall ≥ 0.80 and used-range recall ≥ 0.60 within ≤ 12k chars on
   the symptom-only tasks (today 0.0), and the new task family must show an L keep1 billed ceiling ≥ 25 % (read-only)
   or ≥ 15 % (edit). Either failure closes REQ-037 on "keep L". [this report, §4]
9. **Pilot sizing follows the auditor's MDE:** read-only 30 pairs per model cell (billed SD .36), edit 50 pairs per
   cell (billed SD .46). Estimated paid cost: ≈ USD 8 (P2) + USD 6 (ceiling runs) + USD 14 (P1 read-only) +
   USD 36 (P1 edit, only if read-only passes) ≈ **USD 65 maximum** (≈ 29 committed before the conditional edit cell), API-equivalent. [aud:A1 (4); M1]
10. **New vocabulary-gap task family: 16 edit + 12 read-only tasks from Pictures fix commits** (pool: 285 fix commits
    with tests, M2), oracles = fix-commit diff + its tests, mechanically checked for identifier leakage; shared with
    REQ-036 (same mining, same oracles; disjoint held-out). [§5]
11. **Time is the bar we will most likely miss.** Tools are ≈ 1 % of timed time [tr:S1]; LightOn's semantic arm was
    +66 % slower [aud:A7]; HE1000 vs H time −8 % Haiku, +1 % Sonnet. Pre-register time as "no worse than +5 %", and
    tell the owner the SPEC's −10 % time target is probably unreachable by retrieval alone.
12. **Settled contradictions:** paid oracle-ceiling run on current tasks (acad §4) → rejected as under-powered
    (aud §3.7 C6); L-noGG as paired benchmark (har §4.1) → probe instead (aud F4); Read-before-Edit inflating ceilings
    (tr §3.5) → refuted for 5.5 models (aud:A13); FastContext → withdrawn, dropped (aud:A11, class 6).

## 2. Source registry (sources this ruling depends on; full records in the cited report)

| id | source (short) | class | used for | where verified |
|---|---|---|---|---|
| tr:S1 / aud:A1 | Our REQ-033/034/035 streams (168 native runs, 40 P1 pairs) | 4 | ceilings, MDE, pack effect, setup failures | re-derived by auditor with independent scripts |
| tr:S2 | 22 long local sessions (5,410 calls) | 4 | Bash habit, chain shares, long-session ceilings | traces only |
| pack_recall | REQ-034 `context_pack` on 8 edit tasks × 4 budgets (`scripts/pack_recall.py`) | 4 | recall 0 on symptom-only tasks | file in `research/` |
| M1, M2 | REQ-035 cost medians; Pictures fix-commit counts (this report) | 4 | USD estimate, task pool | commands in header |
| aud:A2 | Weinberger, Hozez, "Token Reduction Is Not Cost Reduction", arXiv 2607.12161 v5 | 3 | compression ≠ cost | auditor opened PDF |
| aud:A3 / har:P2 | SuperAGI "Code Isn't Memory", arXiv 2606.22417 | 3 | index removes turns on 36-turn tasks, $/cell null | auditor |
| aud:A4 / acad:S7 | CodeScout, arXiv 2603.17829 | 2 | oracle localization −15 % input (30B), more steps (4B) | auditor |
| aud:A5 / acad:S8 | Loc2Repair, arXiv 2606.30963 | 2 | gold files: repair tokens +15 / +2.5 / −0.9 % | auditor |
| aud:A6 | SWE-agent ACI ablations, arXiv 2405.15793 | 2 | summarized search > none > paged | auditor |
| aud:A7 / gh:S4 | LightOn ColGrep-Agent blog, 2026-10-12 | 3 | −34 % tokens, −40 % cost, +66 % time, Q&A, vocab-gap | auditor |
| aud:A8 / acad:S2 | Hu et al., arXiv 2609.30725 (CodeGraph in CC) | 2− | graph tool raises cost +8 / +12 % | auditor |
| aud:A9 / acad:S9 | "Physical Cost of Context", arXiv 2610.34763 | 2 | preload: −36 % calls localization, −1.8 % patching | auditor |
| aud:A10 / acad:S10 | "The Recall Trap", arXiv 2608.14838 | 2 | pack recall effect vanishes with agentic Read | auditor |
| aud:A12 / har:P5 | TokenEconomizer, arXiv 2610.22732 | 2 | micro-skills −11.8 / −14.3 %, RepoMap neutral | auditor |
| aud:A13 / har:D1 | Claude Code docs hooks.md, tools-reference.md | DOC | 10k-char hook cap; read-before-edit rule | auditor |
| gh:S1 | semble retrieval benchmark | 3 | BM25 + code-aware ranking ≈ hybrid (0.838 vs 0.850) | github (not by auditor) |
| gh:S2 | user A/B semble vs grep subagents | 4 | calls −17 %, input tokens +9…+16 % | github |
| acad:S12 | BM25 vs dense with identifier expansion | 2 | lexical + LLM identifiers ≈ dense | academic (not by auditor) |
| alg:L1–L5 | local rg/FTS5/shaping/bodies measurements | 4 | latency irrelevant; bodies cover 6 % of later reads | algorithms |
| har:O1, O2 | our init events / tool adoption in REQ-033 | 4 | L adds Grep/Glob; tools ignored | harness |
| har:I1 | user transcripts: indexed MCP 3 % of discovery calls | 5 | adoption risk | harness |
| aud:A11 | FastContext arXiv 2606.14066 | 6 | **withdrawn** — supports nothing | auditor |

Not opened by anyone in REQ-037 and not used for any ruling: the LightOn eval set (not published), the
PointFive and SuperAGI code repositories (not cloned).

## 3. Candidates: defender, refuter, ruling

Common facts used below (vs L): each avoided API call saves ≈ 15–30k input tokens and ≈ 1.5–5 s of model time
[tr:S1, har:O1]; L edit runs have ~7.9 calls, 38 % classed explore; fixed context ≈ 15–17k on L.

### C1 — Keep L only (control and default outcome)
**Defender.** L already gives −13…−42 % tokens and −16…−38 % cost vs A at 100 % hidden-test pass (REQ-035 P1,
held-out included). Every external edit-task result with a strong model is null or small: SuperAGI $/cell null
(aud:A3, 3), gold files raise repair tokens on 2/3 backbones (aud:A5, 2), preload cuts patching calls 1.8 %
(aud:A9, 2), CodeGraph +8/+12 % cost in Claude Code (aud:A8). Zero build, zero operating cost, nothing to go stale.
**Refuter.** Our tasks are short (7–8 calls), identifier-anchored (4/6 edit prompts) and at a 100 % quality ceiling,
so they cannot show either call savings on long tasks (SuperAGI −22 % turns, −18 % time at 36 turns) or quality gains.
"Keep L" is proven only for the task family that hides the benefit (aud §3.6).
**Ruling: default and control arm of every comparison.** Revisit only if P1 passes its gates.

### C2 — L without Grep/Glob (`--tools Bash Read Edit Write`, "L-noGG")
**Observed problem:** L adds two schemas A lacks (har:O1); Grep was used 58× in L edit runs. **Defender.** Removing
~1.56k schema tokens from a ~16.9k fixed context gives −7.6 % tokens / −2 % billed by arithmetic (aud F4), at zero
code; agents already search through Bash (`grep` 67× in L). **Refuter.** −2 % billed is below every MDE; Grep's
`head_limit`/path scoping may be what kept L outputs small (median 2.4k), and the switch could add calls; harness
(§4.1) calls it untested in direction.
**Ruling: not a prototype, not a paired benchmark.** One `claude -p` first-call probe per arm to price the schemas
(≈ USD 0.05) + 3 smoke edits. Adopt only if probe ≥ 1.2k tokens saved and smoke edits pass with ≤ +1 call; else
keep L frozen. Contradiction har §4.1 vs aud F4 settled for the auditor: the expected effect cannot be resolved by
any affordable n (needs > 120 pairs).

### C3 — Task-start context pack in the prompt for read-only subagents/questions
**Observed problem:** read-only runs are 82–84 % exploration calls; keep1 ceiling vs H −54…−65 % tokens /
−25…−29 % billed (tr:S1, aud:A1; 4). **Defender.** The only niche with a large ceiling; preload cut localization
calls −36 %, prompt −34 %, wall −29 % (aud:A9, 2); HE1000 vs H on Haiku −11 % tokens, −17 % calls, −8 % time (CI
excludes 0); prompt delivery avoids the hook cap and adds no schema. **Refuter.** On Sonnet the same pack gave
+10 % tokens / +12 % billed vs H (n.s.) with 61–66 % of later-opened files outside the pack (tr:S1); bigger packs
(E2000) raised recall without lowering tokens; Recall Trap shows pack recall stops mattering once the agent can Read
(aud:A10, 2); Haiku judge fell .75 → .64; the pack is paid as cache write (2×) every run. Recall is 0 when the prompt
names nothing (pack_recall).
**Ruling: keep as the delivery route, but only with a better retrieval core (C5) and with bodies, not one-line
hits.** Standalone (today's identifier-seeded pack) it is discarded: it adds nothing measurable over H on Sonnet.

### C4 — CLI search on PATH via Bash, bounded ranked output (BM25F, symbol boost, enclosing-symbol grouping; rg + ast-grep/ctags)
**Observed problem:** follow-up searches hop on a just-seen term 43 % of the time (tr:S2); 57 % of explore runs are a
single call. **Defender.** Zero schema (Bash), deterministic, local; BM25 + code-aware ranking reaches ≈ hybrid
quality (gh:S1, 3: 0.838 vs 0.850 NDCG@10); symbol grouping −54 % bytes (alg:L2); summarized search beat no search
and paged search (aud:A6, 2); `rg --sort path` / `ast-grep -j 1` make it deterministic (gh M). **Refuter.** It works
mid-task, where the ceiling is chain→1: −20 % tokens / −9 % billed on L edits, −7 / −6 % code-only in long sessions
(tr:S2); attaching every enclosing body would cover only 6 % of later reads (alg:L3); snippet-rich tools cut calls
−17 % but raised input tokens +9…+16 % (gh:S2, 4); offered tools are ignored (Serena 3/24, ast-grep 0/72, indexed MCP
3 % — har:O2, I1); 98 % of search Bash calls are compound, so hook interception is fragile (har §1.3); latency is
irrelevant (rg 12–47 ms, alg:L1).
**Ruling: discarded as a product.** Its ranking/grouping code is reused inside P1's offline builder. Reopen only if
P1's long-session replay shows ≥ 20 % of tool turns removable by a concrete, budgeted response (alg §4).

### C5 — Query-time vocabulary bridging (identifier expansion from a symbol index + local lexicons)
Mechanism (deterministic, no inference): map user words to code identifiers through (a) split-identifier symbol
index (camel/snake → words, Spanish/English stems), (b) **commit-message lexicon** from git history (subject words →
files/symbols touched by that commit), (c) UI-visible string literals and route/i18n keys → enclosing component,
(d) test names. Output: ranked files/symbols that seed C3's pack. (b) and (c) are my design inference, not tested by
any source. **Observed problem:** pack recall 0 on h1/t1/t4 at any budget (pack_recall); 2/6 explore and 2/6 edit
prompts are symptom-only. **Defender.** The single plausible reason LightOn saw −34 % while we saw ~0 is the
vocabulary gap (aud F7, A7); acad:S12 (2) shows BM25 matches dense when the query is expanded with code identifiers;
commit history is a free, owner-vocabulary bridge in Pictures (390 fix commits since 2026, M2); it fixes the
retrieval core, not the delivery, and stays deterministic and private. **Refuter.** No source tests (b)/(c);
split-token BM25 produced false friends and ranked logs/patches first unless corpus was scoped (alg:L5); commit
lexicons leak the answer if the task's own fix commit is indexed (must index only pre-fix history); bridging cannot
help if agents still verify by reading (habitual reads; aud F5); value is zero on identifier-anchored tasks, which
are most of ours today.
**Ruling: selected, merged with C3 as prototype P1** — the cheapest thing that could make the pack work where it
fails today, testable fully offline before any money.

### C6 — Shared persisted exploration cache for multi-agent work
**Observed problem:** none observed: re-reads ≤ 2 % tokens in single-agent traces, 0 identical repeats in 168 bench
runs (tr:S1); sidechains were excluded from traces (unmeasured, aud §3.6 "Single agent"). **Defender.** The one
setting where a precomputed answer pays without per-agent recall: N subagents re-exploring the same subsystem each
pay discovery. **Refuter.** No external or internal evidence; staleness across worktrees and concurrent edits is
unstudied (acad open q. 4); L removes Task, so subagents are not part of L's target sessions; a cache that serves stale
spans is a correctness risk (critical failure invalidates a run, SPEC).
**Ruling: discarded for now.** Free gate: measure cross-sidechain read overlap in long-session transcripts with
subagents; reconsider if ≥ 30 % of subagent explore output duplicates a sibling's within the same session.

### C7 — Embedding/semantic search (ColGrep/next-plaid-like, local)
**Defender.** Best external positive: Claude Code + Sonnet 5.5, 624 sessions, −34 % tokens, −40 % cost, turns
5.5 → 3.9, accuracy −2.6 pp n.s., gains up to −40 % in 150–600k LOC (Pictures ≈ 532k) (aud:A7, 3); small-model study
says embeddings, not graphs, carried gains (alg:S10, 2). **Refuter.** Vendor, Q&A only, eval set unpublished, local
model tokens excluded, time +66 %; same benchmark gives the vendor tool 0.693 vs 0.850 depending on who runs it (gh F9);
lexical + ranking already ≈ hybrid (gh:S1); cloud variants violate privacy (gh F12); needs a model download, an index
to keep fresh and an MCP or CLI the agent may ignore (har:I1).
**Ruling: discarded as a product, kept as an offline comparator** in P1's gate (if inspected and run locally, offline,
on public or private code with no network egress): if dense top-k recall on the vocabulary-gap set beats P1's
deterministic recall by ≥ 0.20 absolute, P1's core is replaced by a hybrid before the pilot.

### C8 — Micro-skills: per-repo validation facts (test command, module path, runner)
**Observed problem:** ≈ 12 of 314 API calls (≈ 4 %) in 40 P1 L runs were test invocations that failed for setup
reasons (`No module named pytest` in unittest-based Metodología; wrong unittest module path) (aud §3.4, 4).
**Defender.** TokenEconomizer's mined micro-skills cut Claude Code cost −11.8 % (Sonnet 5) / −14.3 % (Opus 4.8) on top
of tool pruning, Pass@1 within 3 pts (aud:A12, 2); ~50 tokens of fixed context; no index, no staleness beyond the
repo's own test layout. **Refuter.** On our tasks the removable share is ≈ 3–4 % tokens, below any MDE; the TE number
bundles more than test hints; another line of fixed context on every call.
**Ruling: selected as prototype P2** because it is nearly free and attacks an observed failure; judged by a
mechanism metric (setup-failed validation calls), not by billed.

### C9 — Explore-subagent policies (delegate exploration to a cheap L-explore subagent, or forbid delegation)
**Defender.** CodeGraph displaced cheap Haiku subagents and cost rose (acad:S2), so the subagent policy moves cost
sharply; delegation keeps main-context small in long sessions. **Refuter.** L removes Task by definition; subagent
cost under subscription quota is unknown (acad open q. 2); no trace data on sidechains. **Ruling: out of REQ-037
scope → REQ-036** ("attack what L removes: Task"). If REQ-036 adds Task back, P1's pack is the natural payload for
that subagent's prompt.

### C10 — Hook-level rewriting of `rg`/`grep` or output compression
**Ruling: discarded (already rejected in REQ-035).** 98 % compound commands (har §1.3), cache-rewrite reports for
`additionalContext` (har:I2, 5), compression raises cost (aud:A2, 3), ceilings ≤ 6 % billed (tr:S1).

### Scorecard (1 = worst, 5 = best; "vs L" where relevant)

| criterion | C1 L | C2 noGG | C3 pack (as is) | C4 CLI | C5+C3 = P1 | C6 cache | C7 dense | C8 = P2 | C9 policy | C10 hooks |
|---|---|---|---|---|---|---|---|---|---|---|
| retrieval quality | 3 | 3 | 2 (0 on symptom tasks) | 3 | 4? (untested) | 3 | 4 (vendor) | n/a | 3 | 3 |
| resolution quality | 5 (100 %) | 4? | 3 (Haiku judge −11 pts) | 3 | 4? | 2 (stale risk) | 4 (−2.6 pp n.s.) | 5 | 3 | 3 |
| tokens vs L | 3 | 4 (−7.6 %) | 3 (Sonnet +10 % n.s.) | 2 (+9…16 % risk) | 4? read-only | 3 | 4? | 3 (−3…4 %) | 3 | 3 |
| time vs L | 3 | 3 | 3 | 3 | 3 | 3 | 1 (+66 %) | 3 | 2 | 3 |
| Claude Code compatibility | 5 | 5 | 4 (prompt) | 4 (Bash, adoption) | 4 | 2 | 2 (MCP/CLI) | 5 | 3 | 1 |
| reproducible evidence | 4 | 3 | 3 | 2 | 2 | 1 | 2 (class 3) | 3 (class 2) | 1 | 3 (negative) |
| operating cost | 5 | 5 | 4 | 4 | 4 | 2 | 2 | 5 | 3 | 3 |
| implementation complexity | 5 | 5 | 4 (exists) | 3 | 3 | 1 | 2 | 5 | 3 | 2 |
| maintenance | 5 | 5 | 4 | 3 | 3 | 1 | 2 | 4 | 3 | 2 |
| robustness to repo changes | 5 | 5 | 4 (built per task) | 4 | 4 (pre-fix history only) | 1 | 2 (reindex) | 4 | 4 | 3 |
| **ruling** | control | probe | route only | discard | **prototype** | discard | comparator | **prototype** | REQ-036 | discard |

"?" = expected, not measured. Scores are judgments from the cited evidence, not a weighted formula; quality first
(SPEC), so any 2 on resolution quality is disqualifying unless a gate removes the risk.

## 4. Selected prototypes, gates and pilots

### P1 — Vocabulary-bridging task-start pack, delivered in the prompt (C5 core + C3 route)
**Build (≈ 1 day, reuse):** extend `evals/explore/context_pack` (REQ-034) with: symbol index via `ast-grep`/ctags,
split-identifier BM25F (filename/symbol ×5, scoped corpus: tracked code + tests, no logs/artifacts), commit-message
lexicon from history **strictly before the task's base commit**, UI-string/route index, deterministic order
(`--sort path`, `-j 1`), output = ranked spans **with bodies** (enclosing symbol, ≤ 60 lines each) + a one-line
"completeness" note listing what was omitted. Budgets 5k / 12k / 24k chars. No network, no model.
**Offline gate G1 (free, before any paid run):**
- Data: current 8 edit tasks + 6 explore tasks + the 28 new vocabulary-gap tasks (§5), dev split only for tuning.
- Metrics: gold-file recall (fix-diff files), hunk recall, and **used-range recall** (line ranges the L agent actually
  read in its run, from the ceiling runs below), pack chars, build time, determinism (3 builds → 1 hash).
- **Pass:** on vocabulary-gap held-out tasks at ≤ 12k chars: median gold-file recall ≥ 0.80, used-range recall
  ≥ 0.60, no regression on identifier-anchored tasks (recall stays 1.0 on t2/t3), symptom-only h1/t1/t4 ≥ 0.67 file
  recall (today 0.0), build ≤ 5 s, deterministic. **Fail → stop P1, REQ-037 closes on L.**
- Comparator: C7 dense recall on the same tasks (only if it can run locally after code inspection); a gap ≥ 0.20 in
  favour of dense switches the core to hybrid, re-gate.
**Ceiling gate G0 (small paid, shared with REQ-036 pilot L arm):** 1 L run per new task per model (28 × 2 = 56 runs,
≈ USD 6 at ≈ 0.10 per run); compute keep1/all ceilings with `aud ceiling.py`. **Proceed only if median keep1 billed
ceiling ≥ 25 % on read-only and ≥ 15 % on edit** (aud §4). Read-only and edit cells are gated separately.
**Paid pilot (⛔ owner approval), L vs L+P1, paired, same account and time window per pair:**
- Read-only cell: 10 held-out vocabulary-gap questions × 3 runs = 30 pairs per model (explore billed SD .36 →
  MDE 15 % billed at 30 pairs; tokens SD .46 → 50 pairs for 15 %, so tokens are reported but billed + calls are
  primary). Models Sonnet medium and Sonnet high, reported separately: 2 × 30 × 2 = 120 runs × ≈ USD 0.10–0.12 ≈
  **USD 12–14**. Read-only uses `--tools Bash Read Grep Glob` (L exploration form).
- Edit cell (only if read-only passes and edit G0 passes): 10 held-out vocabulary-gap bugs × 5 runs = 50 pairs per
  model (edit billed SD .46 → MDE 15 %): 2 × 50 × 2 = 200 runs × ≈ USD 0.15–0.18 (≈ 1.5–2× REQ-035's 0.084/0.097,
  as tasks touch 2–8 files) ≈ **USD 30–36**.
- Accounts: claude-work and claude-personal only; split tasks across accounts, both arms of a pair on the same
  account back-to-back, arm order alternated; stop at 86 % of a 5 h window.
- Pre-registered primary: API calls and billed (CLI `total_cost_usd` + billing formula), paired median ratio with
  90 % bootstrap CI; secondary: tokens, wall time (must be ≤ +5 %), adoption (share of runs where the agent reads a
  pack span instead of re-searching). Quality: hidden tests (edit), fact checklist + blind rubric (read-only);
  critical failure = invalid run, counted against the arm.
- **Pilot pass:** billed −15 % or better with CI upper bound < 0, calls −1 at median, success rate ≥ L − 3 pts,
  rubric ≥ L − 3/100, no extra critical failures, on both Sonnet efforts or a stated conditional activation.

### P2 — Repo validation facts ("micro-skill"), 1–3 lines per repo
**Build (≈ 1 h):** a deterministic generator that reads the repo (test framework markers: `pytest.ini`/`pyproject`
`[tool.pytest]`, `unittest` discovery layout, `package.json` scripts) and emits e.g. "Tests: `python -m unittest
discover -s tests -t .`; pytest is not installed." Delivered in the launcher prompt / managed context, not as a file
inside repos (cerebro rule). **Offline gate G2 (free):** generator output matches the command that succeeded in the
existing L streams for 100 % of the 3 affected tasks (t1, h1, t3) and for Pictures; fixed-context increase ≤ 100
tokens. **Already met:** the problem exists (≈ 12/314 calls).
**Paid check (⛔, small):** 3 affected tasks + 3 unaffected (control for harm) × 4 runs = 24 pairs per model, Sonnet
medium + high: 2 × 24 × 2 = 96 runs × ≈ USD 0.09 ≈ **USD 8–9**. Primary (mechanism, low variance): setup-failed
validation calls per run, pass if ≥ 80 % fewer and 0 new failures; billed/tokens reported, no claim (below MDE).
Can share the P1 edit cell instead (factorial L / L+P2) if both run, saving the separate cost.

### Budget summary (API-equivalent USD; subscription quota is what is actually spent)
G0 ≈ 6 · P2 ≈ 9 · P1 read-only ≈ 14 · P1 edit ≈ 36 (conditional) · probe C2 ≈ 0.1 → **≈ 29 committed, ≈ 65 max**.

## 5. Vocabulary-gap task family (merged with REQ-036)

**Counts:** 16 edit (bug-fix) + 12 read-only tasks on Pictures; split 6+2 dev / 10+10 held-out (read-only: 2 dev,
10 held-out; edit: 6 dev, 10 held-out). Held-out = the most recent qualifying commits, frozen and hashed before any
P1 tuning. Optional +4 tasks from Metodología for a second repo.
**Mining (no inference):** candidates = Pictures commits with subject `fix…`, ≥ 1 changed test/spec file, 2–8 changed
files in ≥ 2 directories, 10–300 changed non-test lines (pool ≈ 230, M2). Exclude commits touching secrets, `.env`,
migrations with data, customer data paths, or tests needing network/DB/GPU (detected by imports and by running).
**Hidden oracles:** base = parent commit; gold files/hunks = fix-commit non-test diff; hidden test = the commit's
test files, removed from the worktree and restored at grading; **sensitivity check:** test fails at base, passes at
fix (deterministic run). Read-only oracles = mechanically extracted facts from the diff and gold files (symbols
touched, constants/values changed, route or handler names, file:line ranges) as a checklist; the rubric is fixed
before any run (REQ-036 protocol).
**Prompt constraints:** written in user/UI vocabulary from the commit message and failing assertion, by the
coordinator (human or model); then a **mechanical leakage check** rejects any prompt containing a path component, a
test name, or any ≥ 4-char token that is an identifier (or a split identifier part) of the gold diff's symbols.
Quoting UI-visible strings is allowed but tagged; results are reported by stratum (UI-quote / pure symptom), so a
bridge that only works by string matching is visible. Prompts never cite the commit.
**Index hygiene:** P1's commit lexicon is built from history before each task's base commit only; the task's own fix
and later commits are invisible (leakage would otherwise be total).
**Merge with REQ-036:** one mining pipeline, one oracle format and rubric, one task registry. REQ-036 uses the tasks
to attack L vs A (correctness first); REQ-037 uses the same tasks for L vs L+P1. G0's L runs double as REQ-036's L
pilot arm (same model/effort/limits). Held-out sets are shared and touched once; dev tasks may serve both tuning
uses. REQ-036's "misleading names / distributed context" tasks are a superset of this family's constraints, so the
leakage check is added to REQ-036's Phase 0 rather than duplicated.

## 6. What would change the decision / open questions

- **Close REQ-037 on "keep L" (+ P2 if it passes)** if G1 fails, or G0 shows keep1 billed ceilings < 25 % / < 15 %
  even on vocabulary-gap tasks (aud §4 "strengthen"). That is a valid SPEC outcome.
- **Promote P1 beyond read-only** only if the edit cell passes; otherwise conditional activation: read-only subagents
  and symptom-only prompts.
- **Reopen C4 (mid-task CLI)** if long-session replay shows ≥ 20 % removable tool turns with a budgeted response, or
  if Opus runs (highest billed per call, untested) show larger savings.
- **Reopen C7** if dense recall beats P1 by ≥ 0.20 offline, or LightOn publishes its eval set and it reproduces
  against an L-like baseline.
- **Reopen C6** if sidechain overlap ≥ 30 % (free measurement).
- Open: why LightOn's billed saving (−40 %) exceeds its token saving (−34 %) while our counterfactuals give billed ≈
  half of tokens — compact delivery plus less thinking is the likely cause; P1's pilot measures output tokens per run
  to test it. Subscription-quota weighting of cache reads (if not 0.1×, token results matter more). Whether agents
  stop exploring when given bodies + a completeness note (tr §4 (a)) — the core behavioural risk of P1; the adoption
  metric exists to expose it. Tool-output cost share 3.3 % (aud:A2) vs 15–39 % (tr:S1) remains unreconciled; it does
  not change any ruling.
- Not addressed: Codex traces, Haiku (excluded by the brief's model choice), time target (§1 F11).
