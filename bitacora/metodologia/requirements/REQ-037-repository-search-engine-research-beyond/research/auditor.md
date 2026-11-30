# REQ-037 / auditor — hostile audit of the research conclusion (2026-11-30)

Target: the joint conclusion of `academic.md`, `github.md`, `algorithms.md`, `harness.md` and `traces.md`:
"no search engine can materially beat variant L on edit tasks; the only lever is removing whole API calls; the
perfect-oracle ceiling on L edit tasks is about −22 % tokens / −10 % billed; a realistic engine gets a fraction; worth
testing: an oracle-context ceiling run, a task-start context pack for read-only tasks, and the zero-code
`--tools Bash Read Edit Write` variant".

Method. (a) I re-derived the decision numbers from raw streams with my **own** scripts and an independent call
classifier and cost model. I reused only `evals/explore/analyze.py:run_metrics` for per-call context. Scripts are in
`/tmp/req037-audit/` (volatile): `he_vs_h.py`, `ceiling.py`, `mde.py` and `validate.py`. (b) I downloaded and read the
primary text of 10 external sources (arXiv PDFs through `pdftotext`, one blog page, two Claude Code doc pages) and
checked every quoted number with `grep`. (c) I measured the benchmark repositories and read the task prompts to look
for bias. I made no model calls, ran no third-party code and sent no private data out.
Classes: 1 independent reproducible · 2 academic with code+data · 3 vendor benchmark · 4 isolated experiment ·
5 anecdotal · 6 unverifiable.

## 1. Key findings

1. **The headline internal numbers reproduce.** HE1000 vs H, recomputed from raw streams, matches traces.md §3.6 to
   the percent. Sonnet: tokens +10 % [−21, +12], billed +12 % [−12, +49], 6 of 14 pairs cheaper. Haiku: tokens −11 %,
   billed −2 %. The CLI's own `total_cost_usd` gives the same picture as the billing formula. My independent edit-L
   oracle ceiling is **−18 % tokens / −8 % billed** (per-run median, one exploration call kept) and −33 % / −13 % with
   no exploration calls. traces.md reports −20 % / −9 % and −33 % / −15 %. [A1, class 4] → **CONFIRMED**.
2. **"HE1000 added nothing on top of H" really means "nothing detectable".** With 14 pairs per model the minimum
   detectable effect (MDE, 80 % power) is about 19 % on tokens and 15 % on billed. The Sonnet CI still includes −21 %.
   Edit tasks need about 50 pairs to detect a 15 % billed effect and about 120 for 10 %. All REQ-034/035 cells had
   8–16. [A1, 4] Every "no gain" verdict on our benchmarks is bounded by this.
3. **The proposed paid oracle-ceiling run on our current edit tasks is under-powered by design.** Its expected billed
   effect (−8…−10 %) is below the billed MDE at any affordable n. Only tokens and calls (expected −18…−22 %) would show,
   and the offline replay already gives those. Spend money on an oracle run only for a **new task family** whose
   offline ceiling is large (§4). [A1, 4]
4. **The zero-code `--tools Bash Read Edit Write` variant is a matter of arithmetic, not a benchmark.** Dropping the
   Grep and Glob schemas (~1.56k tokens, REQ-033 probe) on L edit runs (median fixed context 16.9k) gives **−7.6 %
   tokens and only −2 % billed**, if behaviour is unchanged. That is below every MDE. A single-call probe plus a
   smoke test settles it. A paired benchmark cannot. [A1, 4]
5. **The Read-before-Edit caveat in traces.md §3.5 is out of date.** The Claude Code docs say "Claude Opus 4.6,
   Claude Haiku 4.5, and older models always require the read. Newer models can edit an unread file…". Our runs used
   `claude-haiku-5-5` and `claude-sonnet-5-5`, so the rule does not bind and the ceilings are not inflated by it.
   Agents still read before editing out of habit: 71 of 71 Edit calls in L, 0 "not read" errors. If an oracle does not
   change that habit, the edit ceiling falls to about −14 % tokens / −5 % billed (median). [A13 DOC; A1, 4]
6. **"Our repositories are too small" is refuted as an excuse.** The Pictures snapshot has about 532k lines of
   py/ts/tsx/js/rs/go/sh code in 4,121 tracked files; Metodología about 102k. LightOn measured its largest token
   savings, −40 %, in exactly the 150–600k band. Repository size is therefore not why we see no search gain. [A1; A7 class 3]
7. **The likelier hidden variable is vocabulary: our prompts anchor the search.** Four of six edit prompts name an exact
   identifier, file or test path (`TOPES_DURABLES`, `APP_ORIGINS`, `bt_workspace.py`/`add_repo`,
   `scripts/test/test-proxy-matcher.ts`). Two of six exploration prompts do the same; the rest use the owner's own
   domain words, which also appear in the code. 39 of LightOn's 52 questions were written to require bridging a
   vocabulary gap ("custom attributes" vs `fieldDefinition`), on repos created in 2026. **No experiment of ours tests
   that condition.** [A1; A7]
8. **External evidence that exploration savings can be large exists, but only for read-only Q&A, and it was
   under-weighted.** LightOn (Sonnet 5.5 in Claude Code, 624 sessions): ColGrep-Agent tokens −34.3 % [28, 40] and
   cache-aware cost **−40 %** (7.3 → 4.4 ¢), with turns 5.5 → 3.9 and tokens per turn nearly flat. Accuracy −2.6 pp
   (CI −10.9 to +5.1), time **+66 %**. Savings come from **fewer turns**, and a turn's relative weight does not depend on
   the size of the fixed context. So, by our inference, a similar relative saving would survive on L. [A7, 3; vendor,
   eval set not released]
9. **External evidence on edit tasks agrees with the conclusion.** With perfect file or location oracles, per-backbone
   repair tokens went +15 %, +2.5 % and −0.9 % (Loc2Repair). The pooled "−37,835 tokens" headline does not match the
   per-backbone table. CodeScout with an oracle: 51.0 → 46.7 steps and −15 % input on Qwen3-30B, but 4B took *more*
   steps. Preloading top-10 results cut localization calls 35.7 % but patching calls only 1.8 %. The SuperAGI index
   cut turns −22 % and wall time −18 % on 36-turn tasks, yet $/cell moved only −3 % (p = 0.73). [A3–A5, A9; 2–3]
10. **Citation integrity: no invented sources found.** All 10 primary sources I opened exist and their quoted numbers
    match, with five flags. **FastContext (2606.14066) is withdrawn** by its first author (v4, 2026-06-30), and
    academic.md and harness.md do not say so. harness.md cites the 10,000-character hook cap to the API caching docs
    (D3); it is in the hooks docs. Loc2Repair's pooled token figure is internally inconsistent. academic.md's claim
    that PointFive "sells in this area" is not in the paper. SuperAGI states token deltas inconsistently (10.1 vs
    11.1k, but Δ −1.6k). [A2–A13]
11. **The 10,000-character hook cap limits task-start packs delivered by hook.** Real code tokenises at about
    2.1–2.2 chars per token (traces §3.1), so the cap is about 4.5k tokens. traces.md estimates a pack must carry 5–18k
    tokens to replace exploration. Above the cap, Claude Code writes the text to a file and shows a 2,000-character
    preview, which forces a Read call. A pack therefore has to travel in the **prompt** (launcher or subagent), not in a
    UserPromptSubmit hook. [A13 DOC; A1]
12. **A lever beyond search was missed: wasted validation calls.** In 40 P1 L edit runs, about 12 of 314 API calls
    (≈4 %) were test invocations that failed for setup reasons: `No module named pytest` in the unittest-based
    Metodología repo, or a wrong unittest module path. TokenEconomizer's "micro-skills" (mined durable repo facts such
    as the canonical test command) cut Claude Code cost −11.8 % (Sonnet 5) and −14.3 % (Opus 4.8), on top of the
    separate tool-pruning share (−13.2 / −17.7 %), with Pass@1 within 3 points. A one-line "how to test" note may be
    worth as much as any search engine on edit tasks. [A1, 4; A12, 2]

## 2. Source registry (sources opened by this audit)

| id | source | method · models · n · task | baseline → result (verified) | limitations / COI | code, data, repro | cl. |
|---|---|---|---|---|---|---|
| A1 | Our raw streams `~/dev/metodologia/evals/results/{lean-REQ-034-*, edit-REQ-035-*, explore-REQ-033}` @ repo HEAD 5e2ec2141; snapshots `~/.cache/metodologia-bench/REQ-033/*` | paired re-analysis; Haiku 5.5, Sonnet 5.5 (CC 2.1.332); 28 explore pairs, 44 L edit runs, 40 P1 pairs | see §3.1–3.4 | 6+6 tasks, 2 repos, one owner, small n | `/tmp/req037-audit/*.py` (volatile); formulas in §3 | 4 |
| A2 | Weinberger, Hozez (PointFive), "Token Reduction Is Not Cost Reduction", arXiv 2607.12161 v5, 2026-08-12 | paired, provider-billed Claude Code campaign; Haiku, Sonnet, Opus; 2,908 runs (2,848 analysed), 103 tasks, 7 repos | RTK-ML −38.4 % tool-output tokens → cost **+6.8 % [+2.8, +11.3]**; harness base + thinking ≈94 % of cost; all modifiable surfaces ≈6.0 %; tool outputs ≈3.3 % | authors affiliated with PointFive (disclosed); arms built by the authors; retrieval arms (lexical/embedding/structural) only component-level, "agent success not measured" | github.com/PointFiveLabs/ai-efficiency-benchmark (not cloned) | 3 |
| A3 | Bhola, Krishnan, Kurmala et al. (SuperAGI), "Code Isn't Memory", arXiv 2606.22417, 2026-06-21 | 3 arms (index on/off, OpenCode); Claude Opus 4.7; 91 instances × 3 seeds; SWE-PolyBench/Pro subsets | resolve 41.9 → 50.4 % (p = 0.003); vs OpenCode 45.3 % (p = 0.087); turns 36.2 → 28.3; wall 5.5 → 4.5 min; $/cell 1.19 → 1.15 (p = 0.73, null); $/solved 2.84 → 2.30 | vendor of the index; index = vectors + BM25 + call graph, no per-component ablation; token deltas inconsistent (10.1 vs 11.1k, "−1.6") | TransformerOptimus/supercoder-eval (per-cell DB; not cloned) | 3 |
| A4 | Sutawika, Soni et al., "CodeScout", arXiv 2603.17829 | RL-trained localizer; oracle-location arm in OpenHands; Qwen3-4B, Qwen3-Coder-30B-A3B; SWE-Bench Verified (n not checked) | 30B oracle: resolve 45.2 → 52.0 %, steps 51.0 → 46.7, input 1,596.7k → 1,358.6k (−14.9 %); 4B oracle: 13.4 → 19.6 %, steps 16.1 → **16.4**, input −4.8 % | open models only; 128k context, 100 steps | OpenHands/codescout | 2 |
| A5 | Al Awad, Ivanov, "Loc2Repair", arXiv 2606.30963 (IJCAI-ECAI 2026 workshop) | gold vs predicted vs no file hints; Gemma4-26B, GLM-4.7, Qwen3.5-35B; 500 Verified each | pooled resolve 44.7 → 52.4 % (gold), −154.45 s, "−37,835 tokens"; per-backbone gold repair input **+15.3 %, +2.5 %, −0.9 %** | pooled token figure contradicts table means (probably matched-subset; not explained) | mohammad-nour-alawad/Loc2Repair | 2 |
| A6 | Yang, Jimenez, Wettig et al., "SWE-agent", arXiv 2405.15793 (NeurIPS 2024) | ACI ablations; GPT-4 Turbo; SWE-bench Lite n = 300 | summarized search 18.0 %, no search tool 15.7 %, iterative 12.0 %; viewer 100 lines 18.0 %, 30 lines 14.3 %, full file 12.7 % | 2024 model; single runs per ablation; seed spread of the default 17.3–18.7 % | SWE-agent/SWE-agent | 2 |
| A7 | Lasbordes, Sourty et al. (LightOn), "ColGrep-Agent" blog, huggingface.co/blog/lightonai/colgrep-agent, 2026-10-12 | Claude Code + Sonnet 5.5; 52 questions × 13 repos (17k–1.8M LOC, created 2026) × 3 runs × 4 arms = 624 sessions; Opus 5.5 judge | tokens 142k → 107k (−24.6 %) / 93k (−34.3 %) / 112k; cost 7.3 → 6.0 / 4.4 / 5.1 ¢; correct 83.3 → 79.5 / 80.8 / 83.3 %; turns 5.5 → 4.3 / 3.9 / 4.3; time 13.0 → 15.0 / 21.6 / 17.7 s; savings 19 % (<50k LOC), 29 % (50–150k), 40 % (150–600k), 37–46 % (>1M) | vendor; Q&A only; local 2B model tokens excluded; questions written by Opus from reference chains; the 52-question set is not linked in the post | tool: lightonai/next-plaid; eval set not found | 3 |
| A8 | Hu, Jiang, Liang et al., arXiv 2609.30725 v3 | CC (Sonnet 4.6 + Haiku 4.5 subagents) and mini-SWE-agent; Verified-200, Pro-100 | CodeGraph cost in CC +8.30 % / +12.19 %; developer skills −13.94 % / −1.51 %; CodeGraph reduces cost robustly nowhere | per-setting cost noise floors 2.4–8.4 % | no artifact link found | 2− |
| A9 | Z. Yu, Ma, H. Yu et al., "The Physical Cost of Context", arXiv 2610.34763 v2 | preload top-10 dense hits vs on-demand; Qwen3.6-35B-A3B; 450 localization / 100 patch instances | localization: prompt −33.9 %, calls −35.7 %, wall −29.4 %; patching: prompt +2.2 %, calls −1.8 % | Qwen only; 32-call budget | sysevol-ai/CodeNib | 2 |
| A10 | Adkins, Trapaidze, "The Recall Trap", arXiv 2608.14838 | fixed-budget packs; gpt-5.6-sol, DeepSeek, Qwen; agentic arm claude CLI sonnet-5, n = 499 | single-shot +7.6 pp for the lower-recall config (p = 0.0003); agentic: −1.4 pp, p = 0.45 (powered null, MDE 4.5 pp) | pack-as-sole-context effect vanishes with an agent | Zenodo record (not opened) | 2 |
| A11 | S. Zhang et al., "FastContext", arXiv 2606.14066 | — | **withdrawn by the first author (v4, 2026-06-30)**; no PDF | must not support any claim | repo 404 (harness.md) | 6 |
| A12 | Li, Xu, Singh … Gao (Berkeley, Microsoft), "TokenEconomizer", arXiv 2610.22732 | adaptive controller; CC Sonnet 5 / Opus 4.8, Codex, Copilot; SWE-Bench, 3 seeds | RepoMap alone −1.4 / +6.5 %; raised cost in 15 of 30 cells; RTK −1.1 / −3.6 %; TE −23.6 / −30.9 %; ablation (CC): tool pruning −13.2 / −17.7 %, micro-skills −11.8 / −14.3 %; Pass@1 within 3 pts | controller uses extra LLM calls (accounted by the authors, not checked) | github.com/microsoft/TokenEconomizer (harness.md: 747b801) | 2 |
| A13 | Claude Code docs `hooks.md`, `tools-reference.md` (code.claude.com, fetched 2026-11-30) | product documentation | hook `additionalContext`/stdout capped at 10,000 chars; over the cap → file + 2,000-char preview; read-before-edit mandatory only for Opus 4.6 / Haiku 4.5 and older | describes behaviour, not benefit | — | DOC |

## 3. Details

### 3.1 Re-derivation 1: paired pack and lean deltas (REQ-034, `he_vs_h.py`)
Tokens = Σ per-call context + output (run_metrics). Billed = uncached + 0.1·read + 2·write(1 h) + 1.25·write(5 m) +
5·output, all from the CLI's `result.usage`. Cost = the CLI's `total_cost_usd`. Δ = median of per-pair ratios with a
bootstrap 90 % CI (2,000 resamples, seed 7, as in `compare.ci`).

| comparison | model, pairs | tokens | billed | CLI cost | calls | time | judge acc | pairs cheaper (tokens) |
|---|---|---|---|---|---|---|---|---|
| H vs A | Haiku 14 | −26 [−39, −10] | −26 [−31, −8] | −26 | +0 | −7 | .64 → .75 | 10/14 |
| H vs A | Sonnet med 14 | −34 [−43, −14] | −24 [−35, −17] | −23 | +0 | +1 | .61 → .68 | 13/14 |
| HE1000 vs A | Haiku 14 | −36 [−49, −28] | −22 [−30, −16] | −22 | −15 | −20 | .64 → .64 | 14/14 |
| HE1000 vs A | Sonnet med 14 | −43 [−50, −30] | −16 [−25, −9] | −13 | −20 | −5 | .61 → .68 | 14/14 |
| **HE1000 vs H** | Haiku 14 | −11 [−22, −1] | −2 [−7, +6] | −2 | −17 | −8 [−14, −6] | .75 → .64 | 10/14 |
| **HE1000 vs H** | Sonnet med 14 | +10 [−21, +12] | +12 [−12, +49] | +12 | +0 | +1 | .68 → .68 | 6/14 |
| E1000 vs A (pilot) | Haiku 8 | −25 [−40, −9] | −11 [−18, +1] | −11 | −27 | −15 | .69 → .75 | 7/8 |

Agreement with traces.md §3.6: exact on every cell checked. One remark: the Sonnet HE-vs-H median (+10 %) sits at
the top of its own CI. The distribution is bimodal, so "+10 %" is not a stable point estimate. Read it as no detectable
difference. On Haiku the pack cut time (−8 %, CI excludes 0) and calls (−17 %) but not billed, with a judge drop of
.75 → .64 (n = 14; one answer = 3.5–7 pts).

### 3.2 Re-derivation 2: oracle ceilings with an independent model (`ceiling.py`)
My model differs from traces.md in three ways:
- **Classifier.** A call is "explore" only if *every* tool use in it is Read/Grep/Glob or a Bash chain made only of
  read-only programs (rg, grep, cat, sed -n, ls, find, head, tail, wc…). traces.md classifies by majority. My
  classifier is stricter, so my ceilings are lower.
- **Counterfactual.** Removed calls lose their context and output. Their tool-result tokens (growth minus that call's
  output) are delivered at call 1. The final call is never removed.
- **Billing.** Idealised cache: each kept call reads the previous kept context at 0.1× and writes its new part at 2×;
  output at 5×. The first call keeps its observed cache-read split.

| set | (all) no explore calls | keep1 (one explore call kept) | keep1 + keep Reads of later-edited files | traces.md keep1 |
|---|---|---|---|---|
| edit L, 44 runs | −33 / −13 % (mean −32 / −15) | **−18 / −8 %** (mean −18 / −9) | −14 / −5 % (mean −12 / −6) | −20 / −9 % per-run median; −22 / −10 % pooled |
| edit A, 44 runs | — | −17 / −6 % | — | −20 / −7 % |
| explore H, 28 runs | −74 / −35 % | −54 / −26 % | — | −59 / −25 % median; −65 / −29 % pooled |
| explore A (REQ-034), 28 | −70 / −26 % | −51 / −20 % | — | −57 / −21 % (A pool) |
| explore A (REQ-033), 24 | −63 / −30 % | −47 / −23 % | — | (in the same A pool) |

Values are tokens / billed, per-run medians. Two caveats. My quote stripping fails on escaped quotes, so a few `rg`
calls with `\"` in the pattern count as "other"; this lowers my numbers slightly. A first bug in my own script
(double-counting the delivered content) produced +3 % billed; it was fixed before the values above were taken.
**Verdict: the ceiling numbers are robust to classifier and cost model, within about ±4 points.** The "billed is about
half the token ceiling" rule holds under the counterfactual's assumption that delivered content equals what the agent
read. It does **not** hold for delivery that is more compact than the agent's own reads: LightOn's billed saving
(−40 %) exceeded its token saving (−34 %).

### 3.3 Re-derivation 3: noise and power (`mde.py`)
SD of per-pair log ratios, with MDE = (z.95 + z.80)·SD/√n (one-sided 5 %, matching the 90 % two-sided CIs used):

| comparison | n | SD tokens | SD billed | MDE tokens / billed at n | pairs for 10 % / 15 % (tokens) | pairs for 10 % / 15 % (billed) |
|---|---|---|---|---|---|---|
| edit L vs A (P1 + holdout) | 40 | .33 | .46 | 12 % / 17 % | 62 / 26 | 119 / 50 |
| explore H vs A | 28 | .34 | .23 | 15 % / 10 % | 66 / 28 | 29 / 12 |
| explore HE1000 vs H | 28 | .46 | .36 | 19 % / 15 % | 118 / 50 | 71 / 30 |

Consequences. (1) The SPEC's success bar of ≥15 % tokens vs L needs at least 26–50 pairs per comparison. A billed
claim on edit tasks needs about 50 pairs at 15 % and about 120 at 10 %. (2) Every "no gain" in REQ-033/034/035 rules
out only effects larger than about 15–20 %. (3) The REQ-034 thoroughness signal (p3 guards missed 2/3 vs 0/3) and
judge differences of 7–11 points are inside noise in both directions.

### 3.4 Re-derivation 4: what L runs spend calls on that no search engine touches (`validate.py`)
In 40 P1 L runs (314 API calls), 76 calls (24 %) were pure validation. About 12 of them failed for setup reasons:
`/usr/bin/python: No module named pytest` (Metodología uses unittest; 9 cases across t1, h1 and t3), wrong unittest
module paths (`No module named 'tests'`, `'test_agents'`) and one pytest-availability probe. That is about 4 % of
calls, so about 3–4 % of tokens, removable with one line of repository instructions. It is the same order as what a
realistic search engine might deliver on these tasks, at zero cost. (Expected test failures before a fix, as in t4,
were excluded by reading each case.)

### 3.5 External claims checked against primary text

| claim as reported (report) | primary text | verdict |
|---|---|---|
| 2607.12161: −38 % tool output → +6.8 % billed; modifiable ≈6 %; tool output ≈3.3 %; 2,908 runs (academic, REQ-035) | abstract and §3: "38.4 %", "+6.8 %"; CI [+2.8, +11.3] over 103 tasks; "≈6.0 %", "≈3.3 % of cost"; 2,908 executed / 2,848 analysed | **CONFIRMED**. Not checkable: "authors' company sells in this area" (only the affiliation is disclosed). Unreconciled: traces.md attributes 15–39 % of billed to tool outputs including persistence. The paper's 94 % "harness base + thinking + replay residual" probably absorbs re-sent tool text. The two attributions differ; neither changes the decision. |
| SuperAGI: resolve 41.9 → 50.4 % (p = .003), turns 36.2 → 28.3, $/cell null, vs grep harness 45.3 % p = .087 (academic, algorithms, harness) | Tables IV–V match exactly; wall 5.5 → 4.5 min; $/cell 1.19 → 1.15, p = 0.73 | **CONFIRMED**. Add: −22 % turns and −18 % time on long tasks with Opus 4.7. This is evidence that on 36-turn tasks an index *does* remove calls; cost was still null. |
| CodeScout oracle: −15 % input, 51.0 → 46.7 steps (30B); −5 % (4B); +6.8 / +6.2 pp (academic) | Table 6 matches | **CONFIRMED**. Add: the 4B oracle took *more* steps (16.09 → 16.41). |
| Loc2Repair gold: +7.7 pp, −154 s, −38k tokens, "mixed sign per model" (academic) | pooled text matches; per-backbone repair input +15.3 % / +2.5 % / −0.9 % | **CONFIRMED but misleading**: the pooled −38k cannot be the mean of the table. Perfect *file* localization did not reduce tokens on 2 of 3 backbones. |
| SWE-agent: 18.0 / 15.7 / 12.0; viewer 18.0 / 14.3 / 12.7 (academic, algorithms, harness) | Table 3 matches; n = 300 Lite; GPT-4 Turbo | **CONFIRMED**. Effects of 2–6 pp on n = 300 with single runs (default seed spread 17.3–18.7) are modest evidence. |
| LightOn: −24.6 / −34.3 % tokens; 83.3 → 79.5 / 80.8 %; 13.0 → 15.0 / 21.6 s; Q&A only (github, academic) | Table 2 matches; size breakdown matches | **CONFIRMED**. Under-reported: cost −40 % (7.3 → 4.4 ¢), the claim of no repository overlap with training data, the 39 / 52 vocabulary-gap questions, and that the eval set is not published. |
| CodeGraph in CC +8.3 / +12.2 % cost; dev skills −13.9 / −1.5 % (academic) | Table 3 matches | **CONFIRMED**. |
| Preload: calls −35.7 %, prompt −33.9 %, wall −29.4 % (localization); patching +2.2 % prompt, −1.8 % calls (academic) | Tables 1–2 match; Qwen3.6-35B | **CONFIRMED**. |
| Recall Trap: −7.6 pp single-shot; agentic sonnet-5 n = 499 −1.4 pp p = .45 (academic) | matches (sign convention: dedup-ON vs OFF) | **CONFIRMED**. |
| FastContext −17…−26 % main-agent tokens (academic S15, harness P7) | **paper withdrawn** (arXiv v4, 2026-06-30) | **UNVERIFIABLE / must be dropped.** It was used only as a cautionary example, so the conclusion does not change. |
| TokenEconomizer RepoMap −1.4 / +6.5 %, 15/30 cells up (harness) | Table 1 and text match | **CONFIRMED**. Under-reported: micro-skills alone −11.8 / −14.3 % in CC. |
| Hook text capped at 10,000 chars [D3] (harness) | in hooks.md, not in the API caching docs | **CONFIRMED, wrong citation** (should be D1). |
| "Edit requires an earlier Read" (traces §3.5 caveat) | tools-reference: mandatory only for Opus 4.6 / Haiku 4.5 and older | **REFUTED for our models** (Haiku 5.5, Sonnet 5.5). |

### 3.6 Biases in our setup that could hide a real search-engine benefit

| bias | present? | evidence | direction |
|---|---|---|---|
| Repositories too small | **No** | Pictures ≈532k code lines (largest files 2–7k lines, e.g. `services/ai-api/app/plan.py` 6,992); Metodología ≈102k | not an excuse |
| Tasks name identifiers or paths | **Yes** | 4 of 6 edit prompts, 2 of 6 explore prompts; the rest use the owner's code vocabulary in Spanish (topes, fotos, bitácora) | hides benefit; LightOn's gains came from vocabulary-gap questions |
| Tasks too short or easy | **Yes** | edit runs 7–8 calls (2–3 exploratory); hidden tests 100 % in every arm; "long" P2 tasks lasted 15–90 s | hides benefit on two axes: call savings scale with length (SuperAGI 36 turns), and a quality gain (resolve +8 pp in SuperAGI) cannot appear at a 100 % ceiling, so cost per correct task equals cost |
| n too small | **Yes** | MDE 12–19 % tokens, 10–17 % billed (§3.3) | hides effects under ~15 % in either direction |
| Metric | partly | tokens overweight cache reads (−43 % tokens = −16 % billed for HE1000 Sonnet); billed is API-equivalent; subscription-quota weighting of cache reads unknown | the SPEC's token bar is easier to pass than a billed or quota bar; use calls + billed + time |
| Cache effects | minor | 1 h writes at 2×; warm global prefix on call 1; idealised replay 5 % below observed in long sessions (traces) | none hidden |
| Single agent | **Yes** | parallel or subagent re-exploration not measured (REQ-033 caveat; traces excluded sidechains) | could hide a shared-index benefit |
| Model mix | partly | no Opus runs; Opus has the most thinking per call, so a removed call saves more billed output | might hide a larger billed benefit on Opus |
| Prior knowledge | partly | private repos are unseen by the model, but prompts were written by the owner, who knows the code vocabulary | same as the identifier bias |
| In-repo architecture map | No | Pictures `AGENTS.md` (10.5k bytes) holds rules, not a code map | — |

### 3.7 Verdict per claim

| # | claim | verdict | reason |
|---|---|---|---|
| C1 | No search engine can materially beat L on edit tasks | **CONFIRMED for our task family; WEAKENED as a general claim** | Our ceiling is ≤ −10 % billed and external edit-task evidence agrees (A3, A4, A5, A9). But our tasks are short, identifier-anchored and at a quality ceiling; long multi-file edits in unfamiliar code are untested here, and A3 shows −22 % turns / −18 % time there. |
| C2 | The only lever is removing whole API calls | **CONFIRMED** for tokens, cost and time | A2, A7 (tokens per turn flat), A8 and our ceilings. Caveat: the *quality* lever (cost per solved) is untestable with 100 % pass rates. |
| C3 | Oracle ceiling on L edit ≈ −22 % tokens / −10 % billed | **CONFIRMED** (−18 / −8 independently; −33 / −13 with zero explore calls) | The Read-before-Edit caveat does not apply to 5.5 models, but habitual reads lower a realistic ceiling to about −14 / −5. |
| C4 | A realistic engine gets a fraction | **UNVERIFIABLE directly, consistent with evidence** | E1000 reached ~40–50 % of its ceiling on Haiku; oracles in A4 and A5 give small or mixed token effects. |
| C5 | HE1000 ≈ no gain over H (Sonnet) | **CONFIRMED as "not detected", not "zero"** | CI [−21, +12]; MDE 19 %. |
| C6 | Test: paid oracle-context ceiling run | **WEAKENED** | On current tasks the expected billed effect is below the MDE, and the offline replay already bounds it. Worth paying for only on a task family with a large offline ceiling, with calls and tokens as primary metrics. |
| C7 | Test: task-start pack for read-only tasks | **CONFIRMED as the best niche, with conditions** | Ceiling −54…−65 % tokens / −25…−29 % billed; A9 localization −36 % calls; but E1000 recall was poor and the hook cap rules out hook delivery. Needs an offline recall gate first. |
| C8 | Test: zero-code `--tools Bash Read Edit Write` | **WEAKENED as a benchmark item** | Expected −7.6 % tokens / −2 % billed, below the MDE; decide by probe and smoke test. Behaviour risk: Grep was used 58 times in L. |
| C9 | Compression, ranking, dedup and noise filtering are low value | **CONFIRMED** | A2 +6.8 % cost; A12 RTK and RepoMap neutral; traces redundancy ≤3.3 % billed. |
| C10 | "No source compares a search engine against a pruned tool set like L" (github) | **CONFIRMED with a nuance** | A12 is the closest: it measures tool pruning and a structural map (RepoMap) in the same Claude Code study, and TE + RepoMap saved *less* than TE alone in 4 of 5 settings. |

## 4. What would change the decision / open questions

**Would overturn "keep L, build nothing":** a paired L vs L+S result showing ≥15 % fewer **calls and billed**
(not only tokens) at equal accuracy, with ≥30 pairs per cell, on tasks that our current set does not cover. To expose a
benefit if one exists, run in this order (the first step is free):
1. **Offline ceiling on a new task family (no model calls for the ceiling itself).** Write 12–20 read-only questions
   and 8–10 edit bug reports. They must name no identifier, use user vocabulary that differs from the code, and
   require 2+ locations across folders. Use Pictures (532k lines) plus one public repo of ≥300k lines created after
   the models' training cut-off. Run L once per task (small paid cost) to get traces, then compute keep1/all ceilings
   with `ceiling.py`. **Proceed only if the keep1 billed ceiling is ≥25 % (read-only) or ≥15 % (edit).**
2. **Offline recall gate** (traces §4): the candidate's single bounded response (≤10k chars if it goes through a hook,
   larger only via the prompt) must contain ≥80 % of the line ranges the L agent actually used.
3. **Paid pilot** L vs L+S, where S is a CLI called from Bash with no tool schema. Use ≥30 pairs per cell, primary
   metrics calls, billed and time, accuracy by hidden tests plus rubric. Include one Opus cell, where billed per call is
   highest.
4. **Multi-agent variant:** 3 subagents exploring the same subsystem, with or without a shared, persisted exploration
   cache. This is the one unmeasured setting where a precomputed answer could pay off without per-agent recall.

**Would strengthen the current decision:** step 1 producing ceilings like today's (≤10 % billed) even on
vocabulary-gap tasks. Then no engine can pass the SPEC bar and the requirement can close on L.

**Cheaper levers to try before any engine (Proposals):**
(a) one line per repository with the canonical test and validation commands, aimed at the ≈4 % of calls lost to
`No module named pytest` and similar failures; A12 measured −12…−14 % for mined micro-skills.
(b) decide the `Bash Read Edit Write` variant by a fixed-context probe plus a smoke test, not a paired benchmark.
(c) for read-only subagents, deliver any pack in the prompt, never in a hook (cap of 10k chars).

**Open:**
- Why LightOn's billed saving exceeds its token saving while our counterfactuals give billed ≈ half of tokens. A
  likely cause is compact delivery plus less thinking, not modelled; worth one look at output tokens per removed call
  in our streams.
- Whether subscription quota weights cache reads like the API price (0.1×). If not, token-based results matter more
  than billed ones.
- The tool-output share of cost: 3.3 % (A2) vs 15–39 % (traces) is an attribution difference that nobody has reconciled.
- Opus behaviour; Codex traces (none analysed).
- The REQ-034 p3 thoroughness signal remains inside noise (§3.3).

Reproduce: `python3 /tmp/req037-audit/he_vs_h.py lean-REQ-034-combined A-builtin:H-lean H-lean:HE1000`;
`python3 /tmp/req037-audit/ceiling.py {all|keep1|keepread} {L|A}`; `python3 /tmp/req037-audit/mde.py`;
`python3 /tmp/req037-audit/validate.py`. Sources are under `/tmp/req037-audit/src/` (PDF → `pdftotext -layout`).
`/tmp` is volatile: copy the scripts if they must survive.
