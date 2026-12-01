# REQ-037 / p2check — paid check of P2 "repo validation facts" (2026-11-30, budget D-306, cap USD 10)

**Verdict: PASS under the pre-registered rule, but fragile. Recommendation: do not adopt the block as tested; keep L.**
Cost: **USD 3.5488** API-equivalent (L 1.7201, L+P2 1.8288), 24/24 runs valid, 0 retries, account `personal`
(5 h window 5 → 30 %, weekly 48 → 50 %, as read before the first and last cell).

## 1. Key findings (all [S1], evidence class 4, isolated experiment; n = 2 runs per task per arm, sonnet-medium)
1. Primary: setup-failed validation calls on affected tasks (t1, t3, h1; 6 runs/arm) **L 3 → L+P2 0 (−100 %)**;
   0.50 → 0.00 per run. Hidden tests passed 24/24, so 0 new failures. [S1]
2. **No margin:** L = 3 is exactly the floor below which the result was pre-registered as INCONCLUSIVE. Only 2 of 6
   L runs had a counted failure (vs 0/6; Fisher one-sided p = 0.23, post hoc). Mechanism signal, not a proven effect.
3. Manual audit of the Bash results found 1 miss, in L: t1 r1 `uv run pytest` → "Failed to spawn: `pytest`". Corrected
   count 4 → 0 (3/6 runs, p = 0.09). No miss or false match found in L+P2. The verdict does not flip. [S1]
4. The base rate fell since REQ-035: sonnet-medium had 7 failures in 7 runs of t1/t3/h1; now 3–4 in 6. Control h2
   failed 3/3 then and 0/2 now: both L runs used `--conditions=react-server` from the first call. Cause not studied. [S2]
5. **Nothing was saved overall** (descriptive, below MDE, no claim): all 12 pairs, L+P2 vs L tokens **+9.1 %**, billed
   **+6.3 %**, API calls 85 → 88, wall 621 → 766 s. Affected: tokens +11.3 %, billed +8.0 %, calls 47 → 49. Mostly t1;
   t3 and h1 were cheaper with P2. [S1]
6. **Harm signal (post hoc):** `unittest discover` ran in **0/12 L runs** and **3/6 affected L+P2 runs** (t1 r1, t1 r2,
   h1 r2), plausibly from the block's "all `…discover -s tests`" clause. At this revision and sandbox that suite (496
   tests) shows 4 failures + 5 errors, also without the patch, so agents spent calls comparing against a base. Both t1
   L+P2 runs then ran `git archive HEAD` (includes `bitacora/`) and hit "Disk quota exceeded" on `/tmp`. Validation
   calls on affected tasks 13 → 19; t1 wall 68 → 315 s (two runs summed). [S1]
7. **Size is above the G2 gate:** first-call context grew **+111…127 tokens** (Metodología) and **+60…79** (Pictures),
   header included (paired deltas; a few tokens of noise from random paths). microskill.md's chars/4 said ≤ 100. [S1]
8. Controls: 0 setup failures in both arms, 6/6 passes each; tokens +6.7 %, billed +4.7 % (noise-level, no claim). [S1]

## 2. Source registry
No external source was opened; all internal, 2026-11-30 unless noted.

| id | artifact | method / sample | class | reproduce |
|---|---|---|---|---|
| S1 | `~/dev/pictures-infra/req037-tasks/p2/check/` (`results.jsonl`, `streams/`, `diffs/`) | paired L vs L+P2, 6 edit tasks × 2 runs, Claude Code 2.1.333, `sonnet` effort medium, hidden tests | 4 | `report.py`, `audit.py`; rerun: `ACCOUNT=personal python3 -B run_check.py run` with an empty `results.jsonl` (paid) |
| S2 | REQ-035 L streams `~/dev/metodologia/evals/results/edit-REQ-035-*` and `research/microskill.md` | 44 L cells; `calib.py` reproduces its 26 setup failures with the same per-task split | 4 | `python3 -B calib.py -v` (free) |

Code and data are private (not published). Revisions: Metodología `e7df9346a`, Pictures snapshot `5f9104980`.

## 3. Details
- Pre-registration: `PREREG.md`, sha256 `8552e3b6…1192` (`PREREG.sha256`), written 21:04 before any run; runner,
  classifier, frozen block, generator and tasks hashed in `FILES.sha256`; all verified unchanged after the runs.
- Arms: bench_edit's L command, `prepare()` and `grade()`; L+P2 appends `Validación del repo:` + the generator output
  without the `bt_planner` and `uv run` lines (2 lines Metodología, 270 chars; 1 line Pictures, 166 chars).
  Init events of all 24 runs: exactly the 6 L tools, no MCP. Order alternated; each task had both orders.
- Declared deviations (both arms): per-run budget cap USD 1 instead of 8 (never reached; max run 0.234); worktrees
  from remote-less shared clones in `/tmp/req037-p2c/src`, so no worktree or commit went into the real repositories.
- Control split is by assignment: h2 was historically affected (disclosed in PREREG §2). Counting t1+t3+h1+h2 gives
  the same 3 → 0.

Per task (sums of 2 runs; "L / P2"). Tokens = cumulative input + output. All but the failure counts are descriptive.

| task | role | hidden pass | setup-failed (manual) | API calls | tokens, k | billed USD | wall s |
|---|---|---|---|---|---|---|---|
| t1 nested-project | affected | 2/2 / 2/2 | 1 / 0 (2 / 0) | 17 / 22 | 485 / 711 | .328 / .444 | 68 / 315 |
| t3 refactor-dedupe | affected | 2/2 / 2/2 | 0 / 0 | 12 / 10 | 250 / 215 | .189 / .182 | 35 / 29 |
| h1 ephemeral-cache | affected | 2/2 / 2/2 | 2 / 0 | 18 / 17 | 509 / 459 | .343 / .303 | 97 / 140 |
| t2 topes-flag | control | 2/2 / 2/2 | 0 / 0 | 11 / 11 | 314 / 328 | .272 / .297 | 112 / 111 |
| t4 proxy-diagnosis | control | 2/2 / 2/2 | 0 / 0 | 12 / 14 | 346 / 440 | .265 / .304 | 182 / 104 |
| h2 origins-separators | control | 2/2 / 2/2 | 0 / 0 | 15 / 14 | 456 / 422 | .323 / .300 | 128 / 66 |
| **affected** | | 6/6 / 6/6 | **3 / 0** (4 / 0) | 47 / 49 | 1,244 / 1,384 | .860 / .929 | 199 / 484 |
| **all** | | 12/12 / 12/12 | 3 / 0 (4 / 0) | 85 / 88 | 2,359 / 2,574 | 1.720 / 1.829 | 621 / 766 |

Wall time is from sequential runs on a machine shared with other agents.

## 4. What would change the decision / open questions
- **Why not adopt despite PASS:** the primary metric measures only the targeted failure class. It moved, but by 3–4
  calls in 6 runs, while the block adds ≈ 70–120 tokens to every call and coincided with longer validation in t1.
  The data do not show a net gain, nor prove a net loss.
- **Candidate fix (untested):** keep runner + one-module forms and drop the "all `…discover`" clause (or say that the
  full suite has baseline failures). It needs its own pre-registration; these 24 runs cannot validate it.
- Evidence for adoption would need a net outcome (calls or billed) on ≈ 50 edit pairs (tournament.md MDE), which the
  3–4 avoidable calls per 6 affected runs seem too small to justify.
- Open: whether the lower base rate comes from model/harness changes or chance; whether full-suite runs have quality
  value (no hidden-test difference here: both arms passed everything); Opus, Codex, other efforts and repos untested.
- Bench hazard to fix separately: `git archive HEAD` in the sparse Metodología worktree extracts the committed
  `bitacora/` and can exhaust the `/tmp` quota shared with other agents.
