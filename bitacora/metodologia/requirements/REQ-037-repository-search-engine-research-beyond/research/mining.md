# mining — vocabulary-gap task family from Pictures history (REQ-037 §5 + REQ-036 Phase 0)

Date: 2026-11-30. Phase 0 only: no `claude`/model command was run, no network, nothing pushed, `~/dev/pictures`
untouched. Everything private (prompts, gold, fix shas, hidden tests) lives in `~/dev/pictures-infra/req037-tasks/`
(not a repo). **This report deliberately carries no file paths, prompts, commit subjects or code from Pictures**
(private repo; this bitácora can be committed to a public repo). Task ids carry the first 7 chars of the fix sha only.

## 1. Key findings

1. **Frozen registry delivered: 28 accepted tasks + 5 spares** (16 edit + 12 read-only accepted; spares 2 edit + 3
   read-only). Split by commit date: held-out = newest 10 edit + 10 read-only, dev = 6 edit + 2 read-only. `registry.json`
   SHA-256 `f2d8fbb621cec2cff2c44207317a85e9b675ec667fe641ee32c50583ad85406e` (file `registry.sha256`). Evidence class 4
   (own measurement, deterministic, reproducible with the scripts below).
2. **Pool is small and mostly clean: 156 candidates out of 1,002 non-merge commits** (tournament estimate was ≈ 230;
   M2 used looser rule details).
   Largest rejections: not a fix (607), no test file (115), file count outside 2–8 (88), churn outside 10–300 (30).
3. **The oracle sensitivity check removes 36 % of the pool.** Of 156: 99 behavioral flips (fail at base for a
   behavioral reason, pass at fix), 26 interface-dependent (test fails at base only because a module/export does not
   exist — not solvable from a user prompt), 28 fail at the fix in a no-network sandbox (env/external), 3 never fail at
   base. A further screen drops 11 behavioral ones whose hidden test imports identifiers that do not exist at base, and
   1 whose test passes a new parameter (found by hand). Without these screens ≈ 1 in 5 of the apparent flips would be un-guessable from a prompt.
4. **All 18 edit tasks (16 + 2 spares) pass the end-to-end sensitivity check with the final `grade.py`:** base FAIL
   2× and base + gold non-test files PASS 2×, 72/72 runs (18 tasks × 4), deterministic (`check.jsonl`). Grading runs in a bubblewrap
   sandbox (no network, empty HOME, read-only dependencies).
5. **A real vocabulary gap exists, measured for free.** A BM25 baseline (identifier-split, accent-stripped, prompt as
   query, over the base tree) finds only **median 0.42 / mean 0.41 gold-file recall@10 on held-out edit tasks and
   median 0.50 / mean 0.43 on held-out read-only** (dev edit 0.50, dev read-only 0.00; n = 6/2 tiny). 7 of 18 edit tasks
   have recall@10 = 1.0 (easy), 7 have ≤ 0.25. G1's pass bar (≥ 0.80 median file recall at ≤ 12k chars) therefore has
   headroom to be both reachable and falsifiable. Evidence class 4.
6. **Leak check is mechanical and all 33 prompts pass it** (`leak.py`). It required rewriting most first drafts: the
   repo's identifiers are Spanish domain words, so a naive "no token equals an identifier part" rule rejects almost any
   Spanish bug report. I calibrated it (decision below) and report strata instead of hiding the overlap.
7. **Quality caveat (honest):** tasks are small (median fix churn ≈ 19 changed lines; 8/16 edit tasks touch 1 code file, 1
   directory for 14/16). They test *finding the right place from a symptom*, not multi-module design; REQ-036's
   "distributed context / look-alike" adversarial set is **not** covered by this family and still needs separate tasks.
8. **Held-out edit set is clustered:** 6 of 10 held-out edit tasks come from 2026-10-07…10-09 and 3 share one test
   file/one gold module family; dev edit tasks are all from 2026-09-15/16. Reported results must be stratified by
   area or this cluster can dominate.
9. **Underspecification risk stays:** prompts carry the behaviour that the hidden test asserts, but not exact names, and
   a few hidden tests assert exact error/warning strings (those prompts quote the string; tagged `ui_quote`). A task
   failing in the L arm may be a prompt-spec miss, not a search miss — compare paired arms, do not read absolute success.
10. **Cost for the next phase is bounded:** an end-to-end `check` of all 18 edit tasks takes < 10 min on 2 threads;
    the registry needs no further mining before G0/G1.

## 2. Source registry (local artefacts only; no external sources used)

| id | what | where | version | reproduces with |
|---|---|---|---|---|
| S1 | Pictures git history snapshot, full, 1,002 non-merge commits (2026-08-22…2026-10-15) | `~/.cache/metodologia-bench/REQ-033/pictures` | HEAD `5f9104980` | read-only `git log` |
| S2 | candidate pool (156) + rejection counts | `req037-tasks/pool.json` | `mine.py` | `python mine.py` |
| S3 | sensitivity verdicts for the 156 | `req037-tasks/verify.jsonl` (+ `verify.pass1.jsonl`, first partial pass) | `verify.py`, `sandbox.py` | `python verify.py` |
| S4 | new-symbol screen | `req037-tasks/newsym.json` | `newsym.py` | `python newsym.py` |
| S5 | final frozen registry, per-task gold | `registry.json`, `registry.sha256`, `tasks/*.gold.json` | `build.py`, `prompts.py`, `leak.py`, `gold.py`, `df.json` | `python build.py` (re-creates; hash must match) |
| S6 | end-to-end sensitivity of edit tasks | `check.jsonl` | `grade.py check` | `python grade.py check` |
| S7 | free lexical baseline | `lexical_baseline.json` | `lexbase.py` | `python lexbase.py` |

Evidence classes: all class 4 (isolated experiment on one repo, no independent replication).

## 3. Details

### 3.1 Mining (step 1) — `mine.py`
Rules (mechanical, no inference): non-merge commit, subject or body indicates a fix (regex on subject
`fix|hotfix|bugfix` or bug/corrige/arregla/regresión words; or a body line starting `fix`/`bug`), single parent, ≥ 1 changed
test/spec file (runnable `*.test.*`, `test-*.ts|py`, `tests/`, excluding fixtures and the `dorado` fixtures tree),
2–8 changed files in ≥ 2 directories, 10–300 changed non-test code lines (ts/tsx/js/py/css/sql).

| stage | n |
|---|---|
| non-merge commits in history | 1,002 |
| rejected: not a fix | 607 |
| rejected: no changed test file | 115 |
| rejected: file count outside 2–8 | 88 |
| rejected: code churn outside 10–300 | 30 |
| rejected: secret-like path (`.env`, secret, credential, .pem/.key) | 2 |
| rejected: test file name implies external service (e2e/docker/live/gpu…) | 3 |
| rejected: migration / `.sql` | 1 |
| rejected: customer-data path | 0 |
| rejected: single directory (after the others) | 0 (the 2–8 filter fires first; 156 survive with ≥ 2 dirs) |
| **pool** | **156** (35 with a Python test) |

Order of tests matters for the counts above (first failing rule is recorded). Network/DB/GPU needs are detected by
running (below), not by imports alone.

### 3.2 Sensitivity check (step 2) — `verify.py`, `sandbox.py`
Per candidate: worktree at the parent (`git worktree add --detach` under `/tmp/req037-mine/`, `node_modules` symlinked
from `~/dev/pictures`), hidden test files = all test files of the fix commit, placed at the fix version; run each runnable
test **2× at base** and **2× with the fix's non-test files**. Command per file taken from the `package.json` of the fix
commit (tsx/node flags, e.g. `tsx --conditions=react-server <file>`), fallback `tsx --conditions=react-server`;
Python tests via the repo venv `pytest`. Sandbox: `bwrap`, `--unshare-net`, empty HOME, `--clearenv`, deps bound
read-only, 150 s timeout.

| verdict | n | meaning |
|---|---|---|
| behavioral | 99 | stable pass at fix, fails at base on an assertion |
| fails_at_fix_env_or_external | 28 | does not pass at fix in the sandbox (needs network/DB/keys/browser) → rejected |
| interface_dependent | 26 | fails at base only on missing module/export/function → not guessable → rejected |
| does_not_fail_at_base | 3 | test does not detect the bug → rejected |
| flaky | 0 | none observed (2× runs always agreed) |

Operational note: the first full pass produced 32 `harness_error`s (git worktree races with a concurrent subagent and a
shared tmpfs at its quota: `Disk quota exceeded`); fixed by retries and 2 threads, all re-run, 0 harness errors left.

Second screen (`newsym.py` + manual review of signatures): of the 99, 11 hidden tests import an identifier that does not
exist anywhere at the base commit (e.g. a new helper or constant) and 1 calls an existing function with a new 5th
parameter → rejected as `new_symbol_in_test` / `new_signature_in_test` (an agent cannot guess either). The static check
is conservative toward accepting (name found anywhere at base counts as existing), so residual underspecification remains
possible for new object fields/keys; each accepted test was read for this at assertion level.

### 3.3 Selection (accepted set)
From the 87 remaining behavioral candidates I selected by (a) the symptom being describable in UI vocabulary, (b) the
hidden test asserting behaviour deducible from that description, (c) area diversity. Dropped after drafting a prompt
(underspecified or exact-structure tests): a cache/eval-run restructure test asserting a new JSON key, a garland filler
test needing five result lists, an alias-morphology test with a dozen exact cases, two prompt-wording tests asserting
exact prose, a furniture-tool error-message test. Read-only questions were taken from *any* verified commit with a clear
base-tree answer (not restricted to graded flips).

Accepted tasks (prompts omitted; `date` = fix commit date; gold = non-test code files/dirs of the fix; tags from `leak.py`;
R@10 = lexical baseline gold-file recall@10):

| id | kind | split | date | area (coarse) | gold files/dirs | churn ± | tags | strict tokens | R@10 |
|---|---|---|---|---|---|---|---|---|---|
| vg-e-48a1b62 | edit | dev | 09-15 | colour similarity ranking | 1/1 | 28 | pure_symptom | 1 | 1.00 |
| vg-e-62bb703 | edit | dev | 09-15 | purchase quantity by colour | 1/1 | 38 | ui_quote(in repo) | 1 | 0.00 |
| vg-e-250d1f1 | edit | dev | 09-15 | repeated-piece placement | 1/1 | 50 | ui_quote | 1 | 1.00 |
| vg-e-814d271 | edit | dev | 09-15 | colour constraint validation | 1/1 | 10 | ui_quote(in repo) | 2 | 1.00 |
| vg-e-482c228 | edit | dev | 09-15 | image caption / preflight | 2/1 | 25 | ui_quote | 0 | 0.00 |
| vg-e-47c4269 | edit | dev | 09-16 | catalogue colour substitution (TS+Python) | 2/2 | 22 | ui_quote(in repo) | 2 | 0.00 |
| vg-e-6d61674 | edit | held | 09-28 | editor async race | 1/1 | 8 | pure_symptom | 2 | 1.00 |
| vg-e-27a09a5 | edit | held | 09-28 | editor draft state | 1/1 | 11 | pure_symptom | 2 | 1.00 |
| vg-e-d61350b | edit | held | 09-29 | colour audit vs venue | 2/1 | 15 | ui_quote | 4 | 0.50 |
| vg-e-b91380d | edit | held | 10-07 | 3D column geometry | 1/1 | 11 | pure_symptom | 0 | 0.00 |
| vg-e-aad0a06 | edit | held | 10-09 | 3D organic edit semantics | 4/1 | 12 | ui_quote(in repo) | 1 | 0.25 |
| vg-e-60f32c0 | edit | held | 10-09 | photo→scene depth model | 2/1 | 36 | pure_symptom | 2 | 0.50 |
| vg-e-8ca2665 | edit | held | 10-09 | colour weights per zone | 1/1 | 10 | pure_symptom | 3 | 0.00 |
| vg-e-a3d0a53 | edit | held | 10-09 | photo→scene backdrops | 2/1 | 8 | ui_quote | 0 | 0.50 |
| vg-e-039096b | edit | held | 10-09 | foliage-name parsing | 3/1 | 49 | ui_quote(in repo) | 5 | 0.33 |
| vg-e-8b6b73d | edit | held | 10-09 | pedestal counting | 2/2 | 50 | pure_symptom | 1 | 0.00 |
| vg-r-f67d8c5 | read-only | dev | 09-08 | feature-flag single source | 3/2 | 17 | pure_symptom | 1 | 0.00 |
| vg-r-8cb31aa | read-only | dev | 09-08 | webhook error responses | 1/1 | 24 | pure_symptom | 1 | 0.00 |
| vg-r-dded213 | read-only | held | 09-09 | chat history truncation | 1/1 | 18 | pure_symptom | 1 | 0.00 |
| vg-r-61f58c5 | read-only | held | 09-28 | bouquet total in chat prompt | 1/1 | 36 | ui_quote | 3 | 1.00 |
| vg-r-7d36228 | read-only | held | 09-28 | eval cost accounting | 2/2 | 23 | pure_symptom | 1 | 0.50 |
| vg-r-550cd4c | read-only | held | 09-30 | Python↔Next contract loss | 2/2 | 17 | pure_symptom | 3 | 0.00 |
| vg-r-3977df2 | read-only | held | 10-06 | reference colour reading | 4/2 | 33 | ui_quote(in repo) | 3 | 1.00 |
| vg-r-f577775 | read-only | held | 10-06 | image-prompt colour vocabulary | 3/1 | 39 | ui_quote | 3 | 0.33 |
| vg-r-8c2c07e | read-only | held | 10-06 | guided-chat library filter | 3/3 | 38 | pure_symptom | 2 | 0.00 |
| vg-r-e3405ff | read-only | held | 10-06 | plan search filters | 4/4 | 40 | ui_quote(in repo) | 1 | 0.50 |
| vg-r-6d4d05b | read-only | held | 10-09 | request logging wrapper | 3/2 | 63 | pure_symptom | 2 | 0.50 |
| vg-r-390ac0a | read-only | held | 10-10 | tool-argument validation | 2/1 | 10 | ui_quote(in repo) | 2 | 0.50 |
| spares edit | vg-e-4df6ab3 (eval metrics, 09-28, R@10 1.00), vg-e-b69cdab (measured colours, 10-06, 1.00) | | | | | | | | |
| spares read-only | vg-r-a59eafd (mobile labels, 09-24, 0.00), vg-r-9e39fe1 (garland host validation, 09-28, 0.00), vg-r-e06b3e8 (upstream error translation, 10-06, 0.00) | | | | | | | | |

("held" = held-out. Tag `ui_quote` = the prompt quotes a UI/error string; `(in repo)` = that string occurs verbatim in
the base tree, so a string-matching bridge can solve it; `pure_symptom` = no quoted strings. Counts: edit held-out
pure_symptom 6 / ui_quote 4; read-only held-out pure_symptom 5 / ui_quote 5. Strata must be reported separately.)

### 3.4 Gold (step 3)
`registry.json` → `tasks[].gold` and `tasks/<id>.gold.json`: per non-test diff file, hunks (old and new line ranges),
declared symbols (declarations on changed lines), enclosing symbols (nearest declaration above each hunk, any
indentation, TS and Python), changed UPPER_CASE constants (comments and string literals ignored), added/removed
counts, plus `code_files` (ts/tsx/js/mjs/py) and `dirs`. Docs/config files stay in `gold.files` but not in recall.
Local `const/let/var` inside function bodies are not counted as symbols (they made the leak check reject prompts
for no reason).

### 3.5 Prompts and leakage (step 4) — `prompts.py`, `leak.py`
Prompts are Spanish, in the owner's bug-report voice, written from the fix commit message and the failing assertion;
they never cite the commit and carry the behaviour the test asserts (numbers, named examples) but no code names.
Edit prompts end with "Encuentra la causa y corrígela en el código. No modifiques las pruebas existentes."; read-only
prompts end with "Es solo una pregunta: no cambies ningún archivo. Responde con los archivos y funciones concretos…".

Leak rule as implemented (lowercase, accent-stripped, ≥ 4 chars, plural stemming):
- **HARD reject** (prompt rewritten until zero): token equals a compound symbol, file stem, hidden-test stem or
  directory name; or equals a split (camelCase/snake) part of a gold symbol, path component or test stem whose repo
  document frequency is **< 150 distinct identifiers** (df computed once over 75,164 identifiers at snapshot HEAD,
  `df.json`); or a ≥ 8-char identifier appears inside the text (snake_case forms).
- **Generic overlap** (tagged, not rejected): the same match when the part has df ≥ 150 (colour, plan, foto, lectura,
  escena, armado, guirnalda, …). These words are the owner's everyday vocabulary *and* the repo's; rejecting them would make
  every task unwritable. Count per task in `leak.generic_overlap`; `strict_token_count` = tokens that would be hard
  with no exemption (edit: median 1.5, max 5; read-only accepted: max 3).
- **Deviation from spec §5, recorded:** the spec says "any ≥ 4-char token equal to a split identifier part". I added the
  df ≥ 150 exemption and the local-variable exclusion after the literal rule rejected 31/33 first drafts on words like
  *lado*, *centro*, *izquierda*, *columnas*. Rare words (*pedestales*, *telones*, *anclajes*, *follaje*) are still
  rejected and were replaced by plain synonyms (*podios*, *bastidores*, *puntos de sujeción*, *adornos de plantas*).
  Consequence: some prompts use slightly unnatural synonyms; the vocabulary gap is deliberately widened.
- Strata for analysis: `ui_quote` vs `pure_symptom`, plus `strict_token_count` terciles.

### 3.6 Read-only oracle (step 4) — `registry.json` → `oracle`
Mechanical fact checklist per question, restricted to what exists at the **base** tree: gold code files, declared and
enclosing symbols present in the base file text, changed constants present at base, base-side hunk ranges (`path:line`),
and backticked identifiers from the commit body that exist in the gold files. Rubric fixed now:
`score = 0.5·file_recall + 0.3·symbol_recall + 0.2·range_hit` (answer cites a line within ±15 of a base hunk or quotes
the base excerpt); **critical failure** = no gold file mentioned, or any claimed file/symbol missing at base. Answers are
graded against the worktree at `base`, never at the fix. Per-question facts: 1–4 files, 2–10 symbols, 0–6 constants,
1–10 ranges. The rubric's blind LLM review half (REQ-036 protocol) is not built here — only the deterministic half.

### 3.7 Split and freeze (step 5)
Within each kind, tasks sorted by fix-commit date, spares excluded: newest 10 → `held_out`, rest → `dev`.
`registry.json` fields per task: id, kind, split, spare, repo, base, fix, date, prompt, `private_fix_subject` (for
maintainers only), leak block (hard_hits, generic_overlap, strict_token_count, quoted strings, quoted_in_repo_at_base,
tags), gold, and — edit — `grade` {cmd, tests, per-test cmds, hidden_files, hidden_new_at_base, ungraded_hidden, env}
and `sensitivity` {base_rc, fix_rc, base_fail_excerpt}, or — read-only — `oracle`. Registry is sorted-keys JSON,
SHA-256 in `registry.sha256`. **Never hand an agent anything except `prompt` and a worktree at `base`.**
Held-out tasks have not been used for any tuning; the lexical baseline above is the only look at held-out outcomes
and no prompt was edited afterwards (prompts were frozen before `lexbase.py` ran).

## 4. How to grade

```
cd ~/dev/pictures-infra/req037-tasks
python grade.py prepare <task-id> <dest-dir>      # detached worktree at `base`, node_modules symlink (new hidden tests are absent)
# ... agent edits <dest-dir> (prompt = registry.json tasks[].prompt only) ...
python grade.py grade   <task-id> <dest-dir>      # restores hidden tests from fix, runs grade.cmd in bwrap (no net), restores
python grade.py check   [task-id ...]             # sensitivity: base FAIL 2x, base+gold PASS 2x (all 18 edit tasks: 18/18 ok)
```
- Edit pass = every command in `grade.tests` exits 0 (tests are the fix commit's version of its own test files).
  Test files that already exist at base stay visible to the agent in their old version (they are the regression suite);
  new test files are absent until grading. `ungraded_hidden` lists hidden files not used for pass/fail (e.g. a Python
  test that cannot run in the sandbox; its half of the fix is then ungraded — only vg-e-47c4269).
- Commands are the repo's own (`tsx --conditions=react-server <file>`, `tsx <file>`); `PY` points to
  `services/ai-api/.venv/bin/python`. Dependencies and the repo venv are bound read-only; a run needs ≈ 5–40 s.
- Not gradeable here: a hidden test that depends on the wall clock, network, DB keys or a browser (none accepted).
- Same-account / time-window pairing, 5 h window limits and budgets are the runner's job (tournament §4), not this
  registry's.

## 5. What would change our decision / open questions

- **G1 is now computable offline** with this registry: P1 pack vs the BM25 baseline above (held-out edit recall@10
  median 0.42, read-only 0.50). If P1 cannot beat BM25 by a wide margin on the 9 low-recall edit tasks (recall ≤ 0.50) it
  does not bridge vocabulary, whatever the easy tasks show.
- **Prompt solvability is unmeasured.** The first G0 L runs will show the per-task success rate; tasks with 0/N success
  in both arms should be flagged `underspecified` and excluded from billed-per-correct metrics (not from tokens/calls).
  I did not pre-register such an exclusion rule beyond this note; decide before G0.
- **Single repo, small tasks.** Median gold churn ≈ 19 lines, 1 code file in 8/16 edit tasks. REQ-036 still needs the
  multi-module/misleading-name set; candidates exist in the 87-task behavioral pool (churn up to 300, 4–8 files) but were
  excluded here for prompt-solvability reasons, so a second mining pass with a different selection criterion is needed.
- **Prompt authorship is mine (a model) under the leak rule**; human owner phrasing may overlap code vocabulary more.
  If the owner supplies 5–10 real past bug reports for these same commits, comparing their overlap would calibrate
  how much the `strict_token_count ≥ 2` prompts understate natural overlap.
- **Exemption threshold (df 150) is a judgment call.** Re-running `leak.py` with 60 would reject several current prompts
  (rewrite needed); with no exemption, all. If P1's gain only appears on prompts with high generic overlap, report it as
  a lexical-bridge effect.
- **Cluster risk** (finding 8): consider swapping one of the three same-module held-out tasks for a spare before the
  registry is used (this changes the hash; do it before any run, not after).
- Open: dev read-only has n = 2 (spec-fixed), too small to tune on; tune P1 on dev edit + the existing 8 edit/6 explore
  tasks and treat dev read-only as a smoke test only.
