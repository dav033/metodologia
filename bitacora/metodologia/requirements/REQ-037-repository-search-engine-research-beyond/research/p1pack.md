# p1pack — P1 vocabulary-bridging task-start pack, free part of gate G1

Date 2026-11-30. Deterministic, no network, no model, no paid run. Code and data live in the private
`~/dev/pictures-infra/req037-tasks/p1/` (README there). This report carries no Pictures paths, prompts or commit
subjects. All evidence is class 4 (own measurement, one repo, n tiny, no replication).

## 1. Verdict (G1 free part)

**G1 FAILS on the pre-registered recall bar.** Held-out median gold-file recall at 12k chars is 0.71 (needed 0.80);
t1 (symptom-only, Spanish prompt on English code) is not reached at ≤ 12k. Per criterion:

| criterion (tournament §4 / brief) | result | verdict |
|---|---|---|
| held-out vocab-gap, ≤ 12k chars: median gold-file recall ≥ 0.80 | all 20: **0.71** (mean 0.62); edit 10: 0.62 (0.61); read-only 10: 0.71 (0.62); 8/20 tasks ≥ 0.8, 4/20 = 0 | **FAIL** |
| used-range recall ≥ 0.60 | not measurable until G0 streams exist. Preview, REQ-035 L streams of the 8 old tasks, 12k pack: median 0.25 (sonnet-medium) / 0.16 (sonnet-high) | **PENDING** (preview points to FAIL) |
| old t2/t3 recall stays 1.0 | t3 1.0 at 5/12/24k; t2 1.0 at 12k/24k, **0.5 at 5k** | PASS at ≥ 12k, FAIL at 5k |
| h1/t1/t4 file recall ≥ 0.67 | h1 1.0, t4 1.0 at every budget; **t1 0.0 at 5k/12k**, 1.0 at 24k (its gold ranks 21st) | **FAIL at ≤ 12k**, PASS at 24k |
| build ≤ 5 s, no cache | held-out median 2.1 s, max 3.5 s (494–2456 files, 51–721 commits); full Pictures snapshot (2736 files) 3.2 s with 8 workers, 5.8 s serial under load 7; old tasks max 4.4 s under load | PASS (parallel); serial is over |
| determinism | dev+old: 3 processes × PYTHONHASHSEED 1/22/333 → 1 hash per task (16/16); held-out and dev/old also rebuilt with 1, 3, 8 workers → identical | PASS |
| leak audit | history is cut at `<base>^` for all 36 tasks; `git rev-list` of that cut never contains the base, and the fix and later commits are not reachable from it | PASS |
| vs BM25 baseline (mining: R@10 median .42 edit / .50 read-only held-out) | P1 ranked-list R@10 held-out: edit mean .46 (BM25 .41), read-only .59 (.43), all .53 (.42); medians tie at .50; 7 tasks better, 11 equal, 2 worse | modest gain, below "wide margin" |

Not run: dense comparator C7 (outside this assignment), spares (kept untouched for the cluster swap mining suggested).
Held-out was touched once (`heldout_touched.json`, one invocation incl. the determinism rebuilds); config frozen before.

## 2. Key findings

1. **History bridge is the only component with a visible effect.** Switching it off on dev+old drops file recall at 12k
   from 0.740 to 0.531 (dev 0.604 → 0.375; old 0.875 → 0.688) [local ablation, class 4].
2. **P1 beats pure BM25 on vocabulary-gap tasks only slightly**: pure-symptom held-out (n 11) R@10 mean .36 vs .32,
   median .33 vs 0.0; quote-bearing prompts (n 9) .72 vs .55 [class 4]. The bar was set for a larger effect.
3. **Recall is not the binding limit; rank is.** Budget scaling 5k → 12k → 24k moves held-out file recall .45 → .62 →
   .68 (median .50 → .71 → .71); the misses are gold files ranked 15–150 or never scored, not truncated spans.
4. **Hunk recall is poor**: held-out hunk hit (span within ±5 lines of a gold hunk) 0.07 / 0.14 / 0.15 at 5/12/24k
   (±30 lines: 0.28 at 12k). On dev inspection the best-scoring symbol is often not the edited one even when the file is found.
5. **Cross-language gap is not bridged**: Spanish prompt over English code (old t1) keeps the gold file at rank 21; no
   source in history shares vocabulary. Cognate matching (sesion~session) did not help (see 6).
6. **Five plausible extras were negative on dev+old (n 16, 12k file recall; reference 0.72–0.74 at the time):** co-change
   expansion .47–.58, pseudo-relevance feedback .50–.62, char-bigram cognates .59–.66, reciprocal-rank fusion .53–.62
   (R@10 up to .68), hub penalty on votes .58–.68, term→file association .58–.65. All within the noise of n = 16 but
   none positive, so none ships (code kept in `p1pack_ablations.py`).
7. **Test files must be down-weighted**: test_factor 1.0 → dev recall 0.29 vs 0.60 at 0.5 (tests match the prompt
   words and crowd out code).
8. **Pack size is honest**: mean 4.9k / 11.9k / 23.8k chars used of the 5k/12k/24k budgets (cap 20/30/30 lines per span;
   brief allows ≤ 60). Strata F@12k: quote that also occurs in the base tree (n 5) 0.67, quote not in the tree (n 4) 0.92,
   pure symptom (n 11) mean 0.48 / median 0.50 — the split does not follow "string-matching solves it"; only pure symptoms are clearly worse.
9. **Dev split is too small to tune on** (6 edit + 2 read-only; one task = 12–17 points). Dev P1 R@10 is *below* BM25 on
   dev edit (mean .42 vs .50) and above on dev read-only (.17 vs 0.00); F@12k is the stable view, not R@10.

## 3. Source registry (local only; no external source was opened for this report)

| id | what | where | version |
|---|---|---|---|
| P1 | builder, harness, determinism, used-range scripts | `req037-tasks/p1/{p1pack,g1,det,used_range,tune}.py` | 2026-11-30 final config = `DEFAULT` in p1pack.py |
| R | frozen registry, gold, hunks, prompts | `req037-tasks/registry.json` | sha256 f2d8fbb6…406e (verified unchanged) |
| B | BM25 baseline | `req037-tasks/lexical_baseline.json` | mining S7 |
| O | gold of 8 old tasks | `p1/gold_old.json` (REQ-035 passing-run diffs) | files in ≥ half of passing runs |
| S | REQ-035 L streams (preview) | `~/dev/metodologia/evals/results/edit-REQ-035-p1-sonnet-{medium,high}/streams` | 12 runs, t3 opens no file via parseable commands |
| D | per-run outputs | `/tmp/req037-p1/{dev,old,held}_final.json` (tmp) | |

## 4. Details

**Design (as built).** Scoped corpus from git objects: tracked `.py/.ts/.tsx/.js/.mjs/.cjs`, tests included, no
vendor/fixtures/logs/artifacts/bitácora/results/public, ≤ 250 KB (494–2736 files). Per file: regex+indent symbol spans
(top-level declarations and class/def members, leading comments included), split-identifier tokens (accent-stripped,
light ES/EN stemming) in four fields (path ×4, symbol ×4, UI strings ×2, body ×1) → BM25F (k1 1.2, b .75). History:
`git log --no-merges -p -U0 <base>^` restricted to corpus files → per commit subject×2+body tokens, files and hunk-header
symbols; the task text retrieves the top-40 commits (BM25) and each votes for its files/symbols with sim²/√files.
Final = bm25f/max + 0.8·vote/max; +1.5 for a file named in the prompt, +0.5 for its imports (one hop), +0.6 for a
symbol matching a prompt identifier; tests ×0.5. Render: round-robin by file rank, best symbol first, ≤ 30 lines per
span (clipped around the densest window, signature kept), 30 files max, one-line completeness note with the next best
omitted paths. Stdlib only; ast-grep/rg are not needed; 8 forked workers, order-preserving merge.

**Dev and old results (12k, final config).** Dev (n 8): F mean .604, median .75; hunk5 .174; R@10 .354. Old (n 8): F
.875 (5k .771, 24k 1.0), hunk5 .671, R@10 .771; l1 and l2 (three-job prompts) 1.0 at 12k.
**Held-out (n 20, once).** F@5/12/24k median .50/.71/.71, mean .45/.62/.68; hunk5 .07/.14/.15; R@10 mean .53.
Edit/read-only F@12k mean .61/.62; strata above. Per-task rows are in D (ids only).

**Leakage and fairness.** Corpus and history are cut at each task's base; the old tasks' base is the pinned
snapshot with the task's setup mutation overlaid on the corpus (so line numbers match what the agent saw). The old
tasks' gold comes from model runs (REQ-035) and includes test files; `.env.example` is outside the corpus and ignored.
The history lexicon still contains earlier fix commits of the same area, which is realistic but makes held-out
(clustered: 6 of 10 edit tasks from 3 days) optimistic for tasks that follow a sibling fix.

**Used-range script.** `used_range.py --streams <dir> --group dev|held_out|old --variant L` parses stream-json: Read results
(line numbers), first command of each `&&`/`;` segment for `sed -n a,bp f`, `cat f`, `head -n N f`, edits; outputs used-range
recall (opened lines inside spans), used-file recall, edit-file recall, search-hit files. Limits: compound pipelines and
`rg -n` hits are not counted as opened; agents that read only through such commands (old t3) yield no data.

## 5. What would change the decision / open questions

- **Stop P1 as designed (recommended):** recall fails by 0.09 on the bar and used-range preview is far below 0.60. The
  weakness is ranking quality for pure-symptom prompts, which none of the six mechanical variants repaired.
- **Reopen only with a different signal**, not tuning: (a) a dense/semantic ranker run locally as the C7 comparator
  (needs code inspection and approval); (b) symbol-level history (blame/line-level co-change) to fix the 0.14 hunk recall;
  (c) a model-written query rewrite (a paid-run question, not G1's).
- **If P1 is kept anyway:** deploy at ≥ 24k only (t1 and t2 reach 1.0 there), read-only/symptom prompts, and treat the pack as
  a hint list with the omitted-files line, not as search; adoption (agent reads pack span vs re-searches) is untested.
- Open: G0 streams will show whether used ranges concentrate in files P1 finds (preview: 78–83 % of opened files had a
  span, but only 16–25 % of opened lines — agents read wider windows than 30-line spans). A 60-line cap was not tested for
  used-range recall.
- Open: a second repo; the held-out sets are small (10+10) with 6/10 edit tasks from three days; n too small for CIs.
