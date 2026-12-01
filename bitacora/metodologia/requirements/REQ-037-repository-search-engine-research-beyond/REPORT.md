# REQ-037 — Repository search engine beyond tool pruning: results (2026-11-30)

**Verdict: keep variant L and the native tools. No search architecture justified building beyond a prototype.**
P1 (the best candidate) failed its pre-registered offline gate; the measured oracle ceilings on new, harder,
vocabulary-gap tasks are below or at the SPEC bar even for a *perfect* retriever. P2 (repo validation facts) passed
its paid check only on the floor (setup-failed validation calls 3 → 0, n = 6 runs/arm) while total cost rose
(+6.3 % billed, +9.1 % tokens) and the block induced extra full-suite runs: **not adopted as tested**.

## Where everything is
- Research (sources, evidence classes, registry per track): `research/{academic,github,algorithms,harness,traces}.md`;
  hostile audit `research/auditor.md`; architecture tournament `research/tournament.md`; prototypes
  `research/{mining,microskill,g0runner,p1pack}.md`; offline pack recall `research/pack_recall.txt`.
- Scripts kept: `scripts/` (pack_recall, audit/, traces/). Private Pictures-derived data and code (tasks, hidden
  oracles, runner, raw G0 streams): `~/dev/pictures-infra/req037-tasks/` (registry sha f2d8fbb6…; PREREG + 3 amendments).
- Frozen L: git tag `variant-L-v1` (af61f34e4) in ~/dev/metodologia; definition in [SPEC](SPEC.md).

## 1. State of the art (verified; detail and classes in research/*.md)
- No public study compares a search engine against a pruned tool set like L (github, auditor C10).
- Strong-model edit tasks: better retrieval/localization gives 0–20 % token change, sometimes negative; oracle
  localization moved repair tokens +15 / +2.5 / −0.9 % per backbone (Loc2Repair), −15 % input (CodeScout 30B).
- Large savings exist only for read-only Q&A with vocabulary gaps (LightOn ColGrep: −34 % tokens, −40 % cost, time
  +66 %, vendor, class 3). Output compression ≠ cost reduction in Claude Code (2607.12161: −38 % output → +6.8 % bill).
- FastContext (2606.14066) is withdrawn; no source reached class 1.

## 2. Our traces (no model calls)
- The only material lever is removing whole API calls; output shaping/dedup/noise ≤ 2–6 % billed; rg 12–47 ms (no
  index needed at our scale); redundant reads 0.4–3 %; in long sessions exploration is ~20 % of billed.
- The REQ-034 context pack added nothing detectable on top of lean tools (HE1000 vs H, Sonnet +10 % [−21, +12]).

## 3. Tournament → selection
10 candidates with defender/refuter (tournament.md). Selected P1 (vocabulary-bridging task-start pack in the prompt)
and P2 (repo validation facts). Discarded with reasons: mid-task CLI engine, embeddings, shared exploration cache,
hook rewriting/compression, Explore-subagent policies; L-without-Grep/Glob decided by arithmetic (−7.6 % tokens,
−2 % billed expected, below any MDE).

## 4. Offline gate G1 — P1 FAILS (pre-registered)
Held-out vocabulary-gap tasks, ≤ 12k chars: median gold-file recall 0.71 (needed 0.80), 4/20 tasks at 0; symptom-only
old task t1 not reached at ≤ 12k; used-range recall preview 0.16–0.25 (needed 0.60); only modest gain over BM25
(R@10 0.53 vs 0.42). Deterministic, ≤ 5 s, leak-free. Per the tournament rule, no paid P1 pilot was run (saved ≈ USD 50).

## 5. G0 — oracle ceiling of L on 28 new Pictures vocabulary-gap tasks (paid, claude-luis, 56 cells, USD 21.22)
L itself (frozen): edit 22/32 passed (4 tasks under-specified: L failed in every run of both models), read-only 24/24.
Median per cell: edit USD 0.43–0.50, 13 calls, 133–153 s; read-only USD 0.30–0.32, 7–8 calls, 41–46 s.
| kind | keep1 billed ceiling (perfect retriever, one exploration call kept) | bar | verdict |
|---|---|---|---|
| read-only | pooled +15.8 % (task median +18.7 %); Sonnet medium +16.9 %, high +18.4 % | ≥ 25 % | **FAIL** |
| edit | pooled +16.8 % (task +17.6 %); Sonnet medium +10.7 %, Sonnet high +15.7 % | ≥ 15 % | PASS only Sonnet high, marginal |
Token ceilings are higher (keep1 ≈ +24…+28 %), billed is what matters (cache reads dominate). Pure-symptom edit tasks
have the *lowest* edit ceiling (+7.5 %). A realistic retriever reaches a fraction of these ceilings (P1 recall 0.71,
used-range ≤ 0.25), so the expected L+S gain is ≈ 3–8 % billed — below the ≥ 15 % tokens / ≥ 10 % time SPEC bar.
Time: tools are ≈ 1 % of wall time; no retrieval change can deliver −10 %.

## 6. Recommendation and integration
1. **Keep L** (D-304/D-305) as the efficiency mechanism; no search engine, index, MCP or hook in Metodología.
2. **P2 — repo validation facts: not adopted** (research/p2check.md, USD 3.55, 24/24 valid): primary metric PASS
   at the inconclusive floor (3 → 0 setup failures), but no overall saving (+6.3 % billed) and a harm signal — the
   "run the whole suite" clause made agents run `unittest discover` in 3/6 affected runs (0/12 in L), t1 wall 68 → 315 s;
   real size +111–127 tokens (above the 100-token gate). A narrower one-line hint (exact single-test command only,
   no suite) could be retried later; not worth paid runs now.
3. Revisit only if: tasks move to much larger/unfamiliar repos, Opus-class cost per call, or multi-agent
   re-exploration of the same subsystem — the three untested settings where a precomputed answer could pay off.

## 7. Limitations / open questions
One private repo (Pictures) for new tasks, prompts written by the coordinator (vocabulary overlap may be
under-estimated), Sonnet only (no Opus/Codex), n per cell small (MDE ≈ 15–19 %), ceilings assume perfect delivery.
G0 had harness incidents unrelated to L (tmpfs full, quota endpoint http_429) — invalid cells archived and re-run,
documented in PREREG amendments 2–3. Spend: G0 USD 21.22 + P2 check 3.55 + smoke 0.11 + research agents on subscription quota.
