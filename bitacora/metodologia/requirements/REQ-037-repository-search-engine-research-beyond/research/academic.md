# REQ-037 research — academic literature (2026-11-30)

Scope: code retrieval, localization, agentic search, context selection/compression, token-efficient agents.
How sources were read: arXiv PDFs converted with `pdftotext`; I read abstracts plus the result/ablation/limitation
passages relevant here, not every paper end to end. No code was run or cloned; "code available" means the link is
in the paper and, where a commit is given, `git ls-remote HEAD` answered on 2026-11-30. Repo content, licences and
reproduction READMEs were **not** inspected. Classes: 2 = academic with code+data, 3 = vendor/conflicted benchmark,
4 = isolated experiment (no artifact found or very small). **No source reached class 1** (none independently
reproduced). All 2026 arXiv items are preprints unless a venue is stated.

## 1. Key findings

1. **Not demonstrated: better retrieval cuts total tokens/time of a Claude-class agent on edit tasks.** I found three
   controlled Claude edit-task results about search/retrieval, and they disagree: structural index on Opus 4.7, fewer
   turns and −1.0 min, cost null (S1, cl.3); CodeGraph in Claude Code, cost +8.3 % / +12.2 % (S2, cl.2); learned
   read-pruning on Sonnet 4.5 in a weak harness, −23 % tokens (S3, cl.2). None uses a lean tool set like our L.
2. **Fewer tool calls ≠ fewer tokens.** CodeGraph cut LLM calls −20/−23 % and tool calls −27/−31 % in Claude Code,
   but each query returned 8-17× more tokens than other retrieval; total tokens −1.7/−0.4 %. It also displaced cheap
   Haiku subagents, so cost rose. In mini-SWE-agent it was often *added* to grep: tokens +9…+29 % (S2, cl.2).
3. **Gains shrink as the model gets stronger, and shift from accuracy to compute.** Localizer findings: +8…+12 pp on
   mid Qwen models; flat on Qwen3-Coder-480B with −10…−48 % tokens; −4…−5 pp on MiniMax-M2.5 (S4, cl.2). LSP saved
   tokens only on Haiku (−26 %); Opus +6 %, Sonnet +118 % (S5, cl.4). Tools add little at 32B (S6, cl.2).
4. **Perfect localization has a modest token ceiling.** Oracle files/functions: −15 % input tokens, 51.0→46.7 steps
   (Qwen3-30B), −5 % (4B); resolve +6.8 / +6.2 pp (S7, cl.2). Gold files on three open backbones: +7.7 pp pooled,
   −154 s, −38k tokens, with per-model token effects of mixed sign (S8, cl.2). No Claude oracle study found.
5. **Pre-injected retrieval saves on localization-only tasks, not on the edit task.** Top-10 preload: calls −35.7 %,
   prompt tokens −33.9 %, wall −29.4 % for localization; on SWE-bench patching: prompt +2.2 %, calls −1.8 %, 29 vs
   30 resolved. Masking old observations: prompt −33 % but uncached prefill +609 % (S9, cl.2; Qwen only).
6. **Retrieval metrics are an unreliable proxy.** Higher file recall *lowered* resolve (−7.6 pp gpt-5.6-sol) in fixed
   packs; with Read available (sonnet-5, n=499) the difference vanished (−1.4 pp, p=.45) (S10, cl.2). BM25 injection
   inflated tokens +21 %; dense −7 %; only a precise trained retriever gave −15…−19 % (S11, cl.4).
7. **"Dense beats grep" is partly a benchmark artifact.** With whole-file BM25, fair labels and LLM-written code
   identifiers added to the query, BM25 matches dense on every Python pool; BM25+dense fusion is still best; in a
   96-task agent run the search tool changed exact-match by ≤0.04 while the LLM changed it a lot (S12, cl.2).
   Counter-evidence: for small open models the embedding index, not the graph, carries localization gains (S6).
8. **"Agentic search beats classical retrieval" holds for one-shot retrieval over raw issue text**: BM25/TF-IDF
   HitFile 0.08-0.14 vs Claude Code 0.67, Codex 0.65; general agents behave alike; line recall stays 0.15-0.19 (S13,
   cl.2). Agents over-explore; richer scaffolds add little retrieval quality; Sonnet 4.5 is balanced (S14, cl.2).
9. **Large "token saved" headlines often exclude or relocate cost.** FastContext's −17…−26 % (GPT-5.4 edit tasks)
   counts **main-agent tokens only**, with *more* turns (S15, cl.2). ColGrep-Agent's −34 % in Claude Code Sonnet 5.5
   is on **Q&A, not edits**, excludes the local 2B model, is vendor-run, accuracy −2.6 pp (n.s.), and time went
   **13.0→21.6 s** (S16, cl.3).
10. **Output compression is not cost reduction in Claude Code**: −38 % tool output → +6.8 % billed; modifiable
    surfaces ≈6 % of cost, tool output ≈3.3 % (S17, cl.3: authors' company sells in this area). SWE-agent's ablation
    shows search UI matters, and a bad one (one-hit-at-a-time) is worse than none (S18, cl.2).
11. **Behaviour and interface rival retrieval engines.** Seven generic "state a hypothesis, reuse context" rules:
    Claude Code cost −13.9 % (Verified) but only −1.5 % (Pro, noise) (S2). Bash-only on a strong open model: cost
    −53 %, +3.6 pp (S19, cl.2). Sonnet 4.5 with CodeAct-Python: steps 80→55 (S20, cl.2). Same direction as L.
12. **Implication.** Beat L only by avoiding whole API calls, with bounded output, no new fixed schema and
    *replacement* of grep rounds. Literature ceiling on edits for strong agents: about 0-20 %, sometimes negative.
    Run an oracle-context ceiling test on L before building any engine (section 4).

## 2. Source registry

All URLs are `https://arxiv.org/abs/<id>` unless stated. Hash = repo HEAD (10 chars) seen 2026-11-30.

| id | source (authors; date; arXiv) | repo @ HEAD | cl. |
|---|---|---|---|
| S1 | Code Isn't Memory: structural codebase index in a coding agent (Bhola, Krishnan, Kurmala et al.; 2026-06-21; 2606.22417) | TransformerOptimus/supercoder-eval @1127e1b29c | 3 |
| S2 | Analyzing and Mitigating Cost-Inefficient Behaviors in Coding Agents (Hu, Jiang, Liang et al.; 2026-09-25, v3; 2609.30725) | no artifact link found in PDF | 2* |
| S3 | SWE-Pruner (Y. Wang, Shi, Yang et al.; 2026-01-23, v4; 2601.16746) | Ayanami1314/swe-pruner @96171b5f3e | 2 |
| S4 | SHERLOC (Tamoyan, Narenthiran, Arakelyan et al., NVIDIA; 2026-06-23, v2; 2606.24820) | NVIDIA-NeMo/Skills `recipes/sherloc` (HEAD not checked) | 2 |
| S5 | Does a Language Server Save Tokens? (Pengcheng Xu; 2026-06-29; 2608.13568) | Poytr1/lsp-vs-grep-token-study @2da85f26f9 | 4 |
| S6 | How Much Do Structural Tools Help Small Coding Agents? (Bellam; 2026-10-25; 2610.33958v2; pre-registered) | link truncated in PDF, my guess unreachable | 2 |
| S7 | CodeScout (Sutawika, Soni, Sriraam et al.; 2026-03-18; 2603.17829) | OpenHands/codescout @f25decf9f7 | 2 |
| S8 | Loc2Repair (Al Awad, Ivanov; 2026-06-29; 2606.30963; GeCoIn workshop at IJCAI-ECAI 2026) | mohammad-nour-alawad/Loc2Repair @399b4dca53 | 2 |
| S9 | The Physical Cost of Context (Z. Yu, Ma, H. Yu et al.; 2026-10-26; 2610.34763v2) | sysevol-ai/CodeNib @fc65ebae27 | 2 |
| S10 | The Recall Trap (Adkins, Trapaidze; 2026-08-14; 2608.14838) | Zenodo 10.5281/zenodo.21879550 (not opened) | 2 |
| S11 | CodeGrep (W. Chen, Yang, Cao et al.; 2026-08-06; 2608.05886) | release only promised | 4 |
| S12 | Embeddings vs. Grep (Xue, Zhang, Liao et al., Ant Group; 2026-11-16; 2611.20455) | hq-bench/repo-premium @9b0cb03ce1 + HF dataset | 2 |
| S13 | SWE-Explore (S. Zhang, Wang, Liang et al.; 2026-06-05; 2606.07297) | Qiushao-E/SWE-Explore-Bench @5602f031f2 + HF dataset | 2 |
| S14 | ContextBench (Li, Zhu, Zhang et al.; 2026-02-05, v3; 2602.05892) | repo link not extracted | 2 |
| S15 | FastContext (S. Zhang, M. Wang, Shi et al., Microsoft/SJTU; 2026-06-12; 2606.14066, read v1+v3; v4 is latest) | microsoft/fastcontext: **unreachable** 2026-11-30 | 2? |
| S16 | ColGrep-Agent blog (Lasbordes, Sourty et al., LightOn; 2026-10-12; https://huggingface.co/blog/lightonai/colgrep-agent). Companion paper 2610.05099 | lightonai/next-plaid cited by paper (not checked) | 3 |
| S17 | Token Reduction Is Not Cost Reduction (Weinberger, Hozez, PointFive; 2026-07-13, v5; 2607.12161) | PointFiveLabs/ai-efficiency-benchmark @b2d9eae84a | 3 |
| S18 | SWE-agent / ACI (Yang, Jimenez, Wettig et al.; 2024-05-06, v3; 2405.15793; NeurIPS 2024) | SWE-agent/SWE-agent (not checked) | 2 |
| S19 | Empirical Study of Harness Design (Fan, Zhang, Ma et al.; 2026-09-17; 2609.20804) | not extracted (see REQ-035) | 2 |
| S20 | The Devil Is in the Interface (Xu, Saghir, Wu et al.; 2026-08-11; 2608.11386; COLM 2026) | XZ-X/tool-arch-study @fd3fbbe111 | 2 |
| S21 | CodeCompass (Paipuru; 2026-02-23; 2602.20048) | tpaip607/research-codecompass @05f55296cb | 4 |
| S22 | LocAgent (Z. Chen, Tang, Deng et al.; 2025-03-12; 2503.09089; ACL 2025) | gersteinlab/LocAgent @4935b55732 | 2 |
| S23 | SweRank (Reddy, Suresh, Doo et al.; 2025-05-07; 2505.07849) | SalesforceAIResearch/SweRank @d3df508848 | 2 |
| S24 | CoRNStack (Suresh, Reddy, Xu et al.; 2024-12-01; 2412.01007; ICLR 2025) | HF datasets nomic-ai/cornstack-* | 2 |
| S25 | RepoGraph (Ouyang, Yu, Ma et al.; 2024-10-03; 2410.14684; ICLR 2025) | ozyyshr/RepoGraph @6c3977d878 | 2 |
| S26 | OrcaLoca (Z. Yu, Zhang, Zhao et al.; 2025-02-01; 2502.00350) | fishmingyu/OrcaLoca @cbaf265f87 | 2 |
| S27 | LongCodeZip (Shi, Qian, Zhang et al.; 2025-10-01; 2510.00446) | YerbaPage/LongCodeZip @617a30b4e6 | 2 |
| S28 | Long Code Arena (Bogomolov, Eliseeva, Galimzyanov et al.; 2024-06-17; 2406.11612) | JetBrains-Research/lca-baselines @5b1b5640dd | 2 |
| S29 | RepoBench (Liu, Xu, McAuley; 2023-06-05; 2306.03091); CrossCodeEval (Ding, Wang, Ahmad et al.; 2023-10; 2310.11248) | not checked | 2 |
| S30 | CodeRAG-Bench (Wang, Asai, Yu et al.; 2024-06-20; 2406.14497; Findings NAACL 2025) — search summary only for results | not checked | 2 |
| S31 | Is Grep All You Need? (Sen, Kasturi, Lumer et al., PwC; 2026-05-14; 2605.15184) — **abstract/intro only**; not a code task | none found | 4 |
| S32 | Agentless (Xia, Deng, Dunn et al.; 2024-07; 2407.01489); AutoCodeRover (Zhang, Ruan, Fan et al.; 2024-04; 2404.05427; ISSTA 2024) — abstracts only | not checked | 2 |

\* S2 is marked 2 for academic design and size, but I found no released data; treat as 2-minus.

Not opened / not verified: Moatless Tools (known to me only as a baseline inside S22; no paper opened); RepoMap
(Aider: no academic ablation found; see REQ-035 retriever benchmark); LLMLingua-on-code has no dedicated paper I
read (only third-party rows in S3/S27); RepoMem 2510.01003, SpIDER 2512.16956, TraceLite 2610.28612, CoACT
2607.02911 appeared in searches only and support no claim here. AGENTS.md study 2602.11988: see REQ-035.

## 3. Details

Format per source: method · models · n · task · baseline → results · limits · fit for us. "Repro" = follow the repo
README (not inspected) unless noted.

### 3.1 Claude-class evidence

**S1 SuperCoder index.** Same open harness with/without `codebase_search`+`codebase_graph` (embedding + lexical +
call graph); third arm OpenCode (grep) · Opus 4.7 · 91 instances (Go/Java/Python; SWE-PolyBench Verified, SWE-bench
Pro), 3 seeds, leak-audited · edit. ON vs OFF: resolve 50.4 vs 41.9 % (p=.003); acc@5 84.5 vs 44.3; turns 28.3 vs
36.2; wall 4.5 vs 5.5 min (no p shown); $/cell 1.15 vs 1.19 (p=.73). ON vs OpenCode: resolve 50.4 vs 45.3 (p=.087),
$/cell 1.15 vs 1.32, wall 4.5 vs 5.4. Limits: authors' company ships the harness; the OFF arm localizes far worse
than the grep-based OpenCode, so it looks like a weak grep baseline; cross-harness comparison confounds prompts;
"LLM input+output tokens" of 10-14k per run is implausible for ~30 turns on Opus (probably excludes cache) — do not
use their token column; index build cost not weighed here. Fit: best positive Claude evidence; supports resolve and
turns more than cost.

**S2 Cost-inefficient behaviours.** 1,200 trajectories to diagnose, >10k to mitigate · Claude Code (Sonnet 4.6 main,
Haiku 4.5 subagents; PDF cites CC v2.1.169) and mini-SWE-agent with Sonnet 4.6, MiniMax-M3, Qwen3.5+ · edit,
SWE-bench Verified-200 held out and Pro-100 (CodeGraph on 87), repeated runs. CodeGraph in CC: Pass@1 −0.83/+1.92 pp
(noise); cost +8.30 % / +12.19 % (Pro robust); tokens −1.70/−0.36 %; main-agent Sonnet calls −0.4/+8.2 %, Haiku
subagent calls fell to 0; CodeGraph output ≈5.2k tokens/call vs 313-643 for other retrieval. Developer-written
behaviour rules: CC cost −13.94 % / −1.51 %; mini-SWE+Sonnet −41.7 / −33.0 %. Limits: one retrieval tool/version;
preprint under review; no artifact seen. Fit: closest to our setup and consistent with our REQ-033 CodeGraph result.
Also: subsumed re-reads, similar scripts and test reruns affect 79-98 % of tasks, up to 22.75 % of cost.

**S3 SWE-Pruner.** 0.6B "skimmer" prunes lines of read outputs given an agent-written focus question · Sonnet 4.5,
GLM-4.6 on mini-SWE-agent · SWE-bench Verified 500. Sonnet: tokens 0.911→0.701M (−23.1 %), rounds 51.0→41.7, cost
0.504→0.369, resolved 353→360. n=50 comparison: vanilla 62 % / 0.972M; LLMLingua2 54 % / 0.856M; RAG 50 % / 0.771M;
LongCodeZip 54 % / 0.889M; LLM summary 56 % / 0.794M; SWE-Pruner 64 % / 0.670M. Their analysis: reads = 76.1 % of
Sonnet's tokens (in *their* harness). Limits: authors evaluate their own method; 51-round mini-SWE-agent is far more
verbose than Claude Code; I did not verify cache accounting. Fit: shows generic compression (LLMLingua2, LongCodeZip,
RAG) can hurt agentic repair; our read/output share is ~20-35 % (REQ-035), so the ceiling is much lower.

**S10 boundary arm.** Packs + Read/Edit/Write, no search, ≤10 turns, `claude` CLI: sonnet-5 fusion packs n=499,
dedup-ON 65.9 vs OFF 64.5 % (p=.45, MDE 4.5 pp). The authors withdrew an earlier +18.2 pp result caused by a
model-mismatch bug. Compares two packs, not pack vs no pack.

**S5 LSP vs grep.** Five-arm ablation · Opus 4.8, Sonnet 4.6, Haiku 4.5 · small sets (3 rollouts per cell), Python
requests + two TS repos · localization, reference finding, edits graded by tests. Localization: LSP-only +6 % tokens
(Opus), +118 % (Sonnet), −26 % (Haiku); free-choice LSP use 0-6 %. References: precision 1.00 vs 0.76 at +19 %
tokens; agents chose LSP 45-57 % there. Renames: grep solved all; location-only LSP failed 3/4; LSP returning line
text recovered most (≈5× fewer follow-up reads), not all (comments/strings). Limits: single author, preliminary,
very small. Fit: a search result must carry the line text; route by task type.

**S21 CodeCompass.** Graph MCP vs vanilla vs BM25-prepended · Claude Code Sonnet 4.5 · 30 tasks on one FastAPI
example app, 258 trials. File coverage: 76.2→99.4 % on hidden-dependency tasks; BM25 100 vs 90 % on keyword-findable;
graph *worse* on import-chain tasks (76.4 vs 79.7). Tool adoption low until forced. No token/time results seen; the
metric is files touched, not tests. Weak, narrow evidence.

**S16 ColGrep-Agent (vendor).** Claude Code + Sonnet 5.5 · 52 questions on 13 repos (39 multi-location, written by
Opus 5.5), 3 runs, 4 arms, Opus judge. Grep / ColGrep / ColGrep-Agent / Balanced: tokens 142k / 107k (−24.6 %) /
93k (−34.3 %, CI 28-40) / 112k (−21.2 %); cost 7.3 / 6.0 / 4.4 / 5.1 ¢; correct 83.3 / 79.5 / 80.8 / 83.3 %; turns
5.5 / 4.3 / 3.9 / 4.3; time 13.0 / 15.0 / 21.6 / 17.7 s. ≈23k tokens re-sent per turn (matches our 18-30k). Savings
19 % below 50k LOC, 40 % at 150-600k. Companion paper (small models): −29.1 % tokens, latency −10.6 % GPU / −44.1 %
CPU for the *small* searcher itself. Limits: vendor of the search tool; Q&A only; question set built by them. Fit:
the most relevant mechanism result: savings = fewer turns, grows with repo size; not shown on edits.

**S14 ContextBench.** 1,136 tasks, 66 repos, 8 languages, human gold context · mini-SWE-agent, Lite subset.
File recall/precision, line F1, Pass@1: Sonnet 4.5 .720/.665, .344, .530; GPT-5 .682/.709, .312, .472; Gemini 2.5
Pro .587/.752, .311, .364; Devstral 2 .660/.693, .332, .402. Context recall correlates with success (correlational).
Frontier models already put ~70 % of gold files in context without special tools.

**S20 interface ablation.** 6 tool architectures with equal information, 11,700 trajectories · Qwen3Coder-30B,
Kimi K2.5, Sonnet 4.5 · 65 issue instances. Structured atomic tools improve run consistency; NL-search subagent
raises relevant-file recall (+4.6 pp Qwen) and lowers precision; Python CodeAct vs bash: steps −41.6 %, abstract
reports tokens −56.3 % for one comparison; Sonnet 4.5 steps 80→55, output 27.2k→18.1k. Limit: small instance set.
Fit: composing several searches in one call is a lever independent of retrieval quality.

### 3.2 Localization → resolution and cost (non-Claude)

**S4 SHERLOC.** Localizer (reasoning LLM + view/search/tree/import-graph tools) whose files + diagnosis are injected
· localizer Qwen3-235B; repair: Qwen3-Coder-30B/Next/480B, Qwen3-Next-80B, MiniMax-M2.5 × SWE-agent, OpenHands ·
SWE-bench Verified 500. Recall@1 81.27 %. Averages: localization tokens −36.7 %, total −23.1 % (per-setting "total
pipeline" rows include localizer tokens). Extremes: 80B 617k→318k and 38.8→49.4 %; Next/OpenHands total +1.4 %;
MiniMax resolve −4/−5 pp with −12…−23 % tokens; 480B flat resolve. Weaker 30B findings: total −1…−17 %, and one cell
49.4→42.2 %. Shuffled (wrong) findings hurt in 9/10 cells: **bad retrieval is harmful**. The "Oracle GPT-5.2" arm
(+15…+30 pp) is a diagnosis written knowing the gold patch, so it is not a localization ceiling. Masking file paths
in issues changed localization tokens −12…+11 % except one +23 % cell. Baseline runs of 0.6-3.2M tokens show very
inefficient agents compared with ours.

**S7 CodeScout** (OpenHands, SWE-bench Verified). Vanilla / +CodeScout-14B / oracle. Qwen3-4B: resolve 13.4/17.2/19.6;
steps 16.1/13.9/16.4; input 344k/284k/328k. Qwen3-Coder-30B: 45.2/46.0/52.0; 51.0/48.1/46.7; 1597k/1512k/1359k.
Oracle is ground-truth files/modules/functions declared exhaustive. Searcher tokens: not verified as included. Their
trained searchers converge on `rg` and `sed` only (no static-analysis tools) and still localize competitively.

**S8 Loc2Repair.** 500 Verified × Gemma4, GLM-4.7, Qwen3.5 backbones; arms none / Qwen4B files / Gemma4E4B files /
gold files. Resolve pooled 44.7 / 48.9 / 49.1 / 52.4 %. Time −101 / −52 / −154 s; tokens −7.4k / +20.2k / −37.8k;
GLM sometimes slower; Gemma4 input +61k and +128k with predicted files. No multiple-test correction. Gold arm still
fails ~40-50 %: localization is not the only bottleneck.

**S11 CodeGrep.** 14B RL searcher injects top-2 files into frozen OpenHands + 30B, 500 Verified. Baseline/BM25/Jina/
CodeGrep-v3: resolve 25.8/25.2/25.8/27.0 %; rounds 23.0/22.9/23.2/19.6; tokens per resolved 631k/763k/587k/514k.
On the 96 jointly resolved: rounds −9 %, tokens −15 % (pooled −19 % partly selection). Retriever time/cost not in
these columns as far as I read; weak backbone; artifacts only promised.

**S15 FastContext.** Explorer subagent (4B-30B or GPT-5.4) on mini-SWE-agent. GPT-5.4 main agent, Multilingual:
457k→338-379k, score 71.7→73.3-75.0, turns 17.7→18.2-18.3; Pro: 818k→689-703k, 46.0→47.0-51.5, turns 20.7→23.2-23.7;
SWE-QA: 418k→166-213k, turns 15.7→9.8-11.6. GLM-5.1 and Kimi-K2.6 edit tasks −9…−29 %. **Main-agent tokens only.**
Q&A gains are 2-3× the edit gains.

**Small-effect localizers → repair.** S22 LocAgent: Pass@10 33.6 % (Agentless localization) → 37.6 %; Acc@5 58.4→73.4;
no token result for repair. LocAgent file Acc@5 on SWE-bench Lite: BM25 61.7, CodeRankEmbed 84.7, SWE-agent+Claude
3.5 90.2, LocAgent+Qwen32B-ft 92.7; localization cost ~$0.66-0.79 per issue with Claude 3.5 vs $0.05-0.09 ft.
S23 SweRank (SWE-Fixer): file Acc@1 69.7→83.2 gives Pass@1 21.0→24.5; oracle 100 % gives 25.9; reranker cost
$0.011-0.015 per issue. S24: better embed+rerank improves function localization over Agentless; no agent-cost result.
S26 OrcaLoca: +6.33 pp resolve on SWE-bench Lite; editing ≈$0.90 of $1.77 per instance. S25 RepoGraph (GPT-4/4o):
+2.0…+2.7 pp resolve, but tokens **up**: RAG +32 %, Agentless +12 %, AutoCodeRover +17 %, SWE-agent +4 %.

**S6 pre-registered small-model study.** 9 open models 0.6-32B, 500 non-Verified SWE tasks, 5 seeds, 170,500
episodes; arms grep / +embeddings / +graph / both / placebo returning random entities. Acc@10 +0.06…+0.10 for
Qwen ≤14B, +0.03 at 32B (misses correction); random tool output *harms* two small models; embeddings, not graph,
carry the gain; "4B+tools ≈ 32B without" fails. Mostly an exposure effect. Localization only.

### 3.3 Context delivery, compression, caching

**S9.** Qwen3.6-35B on vLLM; localization quality gate on 450 issues, resources on 100 tasks × 3 (cache off); patch
study 100 Verified tasks, 32-call cap. Localization: grep vs eager preload: recall@5 .470→.478; calls 13.0→8.4;
prompt 136.8k→90.5k; wall 68→48 s. Patching (mini-SWE): none/preload/mask-5: resolved 30/29/26; prompt
220.7/225.6/150.5k; calls 26.1/25.7/26.3; uncached 9.8/10.0/70.8k; wall 120/123/168 s. A "compact the candidate
list" variant added calls and saved nothing. Independently agrees with REQ-035 (history edits break cache).

**S10 main arm.** Packs only, no tools, 500 instances: keeping fewer files but deeper chunks +7.6 pp (gpt-5.6-sol),
+6.2 (DeepSeek), +3.6 (Qwen); reversed with BM25 (−3.2 pp). Measure the task, not recall@k.

**S17.** 2,908 paired Claude Code runs, 103 tasks, 7 repos, Haiku/Sonnet/Opus. Cache write+read ≈80 % of bill;
system prompt+tool schemas and hidden thinking ≈94 % of attributed cost; layer-modifiable ≈6 %. In their families,
Headroom +36…+82 % on lexical/symbol/semantic search tasks; RTK variants within a few % or flipping sign. Does not
test replacing the search method. Conflict: commercial research programme. Details/repro: REQ-035 and their repo.

**S19.** 176 settings, SWE-bench Verified and Terminal-Bench 2.1, open models. Bash-only on Nemotron-3 550B: +3.6 pp,
cost −53 %, calls −32 %; but **hurts** weaker models (Mistral: full tools +23.2 pp on SWE-bench). Matches L's logic
that the best tool surface depends on model strength.

**S18 SWE-agent ACI ablation** (GPT-4 Turbo, SWE-bench Lite): summarized search 18.0 %, no search tool 15.7 %,
iterative one-by-one search 12.0 %; viewer 30 / 100 / full-file lines 14.3 / 18.0 / 12.7 %; last-5-observations 18.0
vs full history 15.0 %. Old model; direction (bounded, complete result lists) still useful design guidance.

**S27 LongCodeZip.** Function- then block-level perplexity compression; completion, summarization, Q&A including
GPT-4o and Claude 3.7 Sonnet; reports up to 5.6× compression without degradation. Not agentic. In S3's agent test
(third party, but a competitor) it lost 8 pp for −9 % tokens. Do not transfer single-turn compression results.

### 3.4 Retrieval benchmarks (BM25 vs dense, agentic vs classical)

**S12.** 1,265 queries over 10 SWE-bench Verified repos + multi-language and a pre-registered 91-repo pool; PRs
2022-2026; file labels. Dense advantage comes from chunked BM25, counting edited tests as relevant, and queries
without rare identifiers. LLM-generated identifiers ("generate-then-grep") close the gap on Python; no classifier or
LLM judge predicts per query which retriever wins (AUROC .47-.54); fuse rather than route. Limits: BM25 tuned on
eval queries; agent check measures edited-file match (0.03-0.30), no tests; one repo per non-Python language.
**S13.** 848 issues, 10 languages, 203 repos; gold = lines read by successful agents (favours agent-like explorers).
HitFile/line-recall: BM25 .079/.021, TF-IDF .140/.049, Claude Code .667/.154, Codex .649/.194, CoSIL .544/.788.
Restricted-context repair (GPT-5.4): Claude Code context 48.0 %, Codex 50.3, CoSIL 59.3, oracle 59.7, BM25 12.7;
context efficiency correlates best with resolve (r=.95 across explorers). Line coverage, not file finding, is the
open gap for strong agents.
**S28.** Bug localization MAP: BM25 .21 (via llama-index), TF-IDF+BPE .28, GTE .33, GPT-4 .39 — an example of how
much tokenizer/index choice moves a "lexical baseline". **S29.** Completion only: CrossCodeEval finds BM25 strong,
often above UniXcoder (OpenAI ada often better); RepoBench-R finds UniXcoder above Jaccard/edit-style lexical
baselines. **S30:** good retrieved context helps code generation; retrievers often fail to find it. **S31:** grep
generally beats vector search on a 116-question conversational-memory benchmark across harnesses including Claude
Code; results depend heavily on harness; **not code**. **S32:** Agentless shows a fixed localize→repair→validate
pipeline could match agents of 2024 at lower cost; AutoCodeRover uses AST-aware search; both predate current models.

### 3.5 The question: does better retrieval reduce tokens/time of a Claude-class agent on edits?

| evidence | model | task | tokens / cost | time | quality |
|---|---|---|---|---|---|
| S1 index on/off | Opus 4.7 | edit | cost −3 % (null) | −1.0 min | +8.5 pp |
| S1 vs grep harness | Opus 4.7 | edit | cost −13 % per cell (confounded) | −0.9 min | +5.1 pp (p=.087) |
| S2 CodeGraph in CC | Sonnet 4.6 | edit | tokens −0.4…−1.7 %; cost +8…+12 % | not read | flat |
| S3 read pruning | Sonnet 4.5 | edit | −23 % tokens, −27 % cost | not read | +1.4 pp |
| S10 pack policy | sonnet-5 | edit | not read | not read | flat |
| S16 semantic agent | Sonnet 5.5 | **Q&A** | −34 % tokens, −40 % cost | +66 % | −2.6 pp n.s. |
| S5 LSP | Opus/Sonnet | localization | +6 / +118 % | not read | equal |

Answer: **Partly for localization/Q&A; not established for edit tasks.** Where savings on edits are large, they come
from weaker models or verbose harnesses (S3, S4, S7, S11), exclude helper-model tokens (S15), or are single
unreplicated studies. For capable agents the measurable benefit of better localization is sometimes more resolved
tasks or fewer turns, rather than cheaper runs. No study compares against a lean-tool baseline, so every published
saving may overlap with what L already gets (L removes fixed context; retrieval removes calls — plausibly
additive, but untested).

## 4. What would change the decision / open questions

**Cheapest decisive test (recommended before building anything):** on our edit tasks, L vs L + *oracle context*
(gold files + line ranges, with line text, injected once in the prompt), Sonnet medium and high, paired, tests as
grader; count all tokens, calls, wall time. This is the ceiling for any search engine used as pre-injection.
- Oracle saves <15 % tokens over L (CI includes 0) → do not build for token savings; consider only quality goals.
- Oracle saves ≥25 % → build the thinnest engine: a CLI called through Bash (no new schema), hybrid lexical with
  identifier query expansion (S12), one call returning ranked file:line **with text** (S5), hard output budget (S2,
  S13), and measure *replacement* of rg rounds, not addition (S2).
- Task mix matters: edit prompts that name identifiers leave little to gain (S5, S12; our REQ-034 pack was weak only
  when none were named). Include vague, behaviour-described tasks and a large repo (S16: gains grow with LOC).

Evidence that would change the conclusion: an independent paired Claude study, edit tasks graded by tests, lean-tool
baseline, all helper tokens and indexing time included, showing ≥20 % fewer tokens at equal resolve; or a
replication of S1 against a strong grep arm in the same harness.

Open questions: (1) Are retrieval savings additive with L? (2) Does delegating search to a cheaper model/subagent
pay off under subscription quota (S2 shows subagent displacement changes cost sharply)? (3) How much of our edit-task
token total is pre-first-edit exploration? S4 reports 48 % of turns for open models; measure it on our traces before
assuming it. (4) Index freshness during edits and in multi-worktree use: no paper I read evaluates it. (5) S1's token
definition and S15's missing repo would need author clarification.
