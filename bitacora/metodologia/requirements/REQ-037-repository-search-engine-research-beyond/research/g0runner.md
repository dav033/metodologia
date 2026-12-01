# g0runner — G0 paid-run harness, pre-registered and smoke-tested

Date 2026-11-30. All code and data live in `~/dev/pictures-infra/req037-tasks/g0/` (private; nothing under
`~/dev/metodologia` was touched). No literature was consulted: this is infrastructure, not a source survey.

## 1. Key findings
- **Harness ready, G0 not launched.** `run_g0.py` (runner), `g0lib.py` (stream metrics + auditor ceiling model +
  clusters), `grade_ro.py` (mechanical read-only rubric), `ceiling_g0.py` (ceilings, verdict, used ranges),
  `PREREG.md` (+ `PREREG.sha256`, `FILES.sha256`). 56 cells = 28 non-spare tasks (16 edit + 12 read-only) × sonnet-medium /
  sonnet-high, variant L only.
- **Pre-registered before any run** (hash `387c6459…` of the original; Amendment 1 → `1c9997e4…`, both in
  `PREREG.sha256`): validity/exclusion rule, cluster handling, metrics, billing formula, ceiling, pass rule, held-out
  firewall, quota stops.
- **Exclusion rule** is mechanical and arm-independent: a task is flagged `underspecified-candidate` only when every
  valid L run of both models fails (0/2). It is listed, **never dropped** from calls/billed/tokens/wall (ITT), excluded
  only from success-conditional metrics, with a sensitivity table. Infra-invalid cells are retried once and reported.
- **Same-module clusters** are frozen: 6 clusters / 15 tasks (largest E5 = 5 held-out edit tasks of 2026-10-09; the
  one read-only cluster R1 = 2 tasks), 19 clusters over 28 tasks. Verdict uses cluster units AND the unweighted task
  median; disagreement = MARGINAL, not PASS.
- **Auditor ceiling reproduced exactly:** `g0lib.ceiling` over the 44 REQ-035 L streams gives keep1 tokens −18.3 % /
  billed −8.2 % — identical to `scripts/audit/ceiling.py keep1 L` (reported there as negative deltas).
- **Smoke (1 edit task × sonnet-medium × work, outside G0 data in `smoke/`):** vg-e-48a1b62 PASS (hidden test), USD
  0.114, 7 calls, 32 s, 1 file / +19 −3, init tools = exactly the 6 L tools, MCP empty, worktree removed, quota guard
  read 40 % / 93 %. Its keep1 billed ceiling is +10.1 % (tokens +36 %): one cell says nothing about the median, but it
  is the same order as the 15 % edit bar, so the edit gate is not a foregone conclusion either way.
- **Leak guard added (deviation from bench_edit):** the workspace is a `--shared` clone checked out at `base` with every
  other ref deleted, so `git log --all`/`rev-list --all` cannot reach the fix or later history (162 commits before
  base stay visible); the runner asserts the fix sha is unreachable. Unreachable objects remain by sha in the shared
  object store; an agent would have to go looking for the snapshot path. Cost: ≈ 1.7 s per workspace, 320 MB in /tmp.
- **Operational blockers right now (read before launching):** `claude-personal` 5 h window is at **100 %** until
  **21:00** (weekly 48 % → ample); `claude-work` weekly is at **94 %** (stop at 98 %), so it can take almost nothing
  (the quota guard will stop it after a few cells). `/tmp` is a 16 GB tmpfs shared with other agents (3.4 GB free at
  the time of writing; the runner stops below 1.2 GB free).

## 2. Command to launch the full G0 (coordinator)
```fish
cd ~/dev/pictures-infra/req037-tasks/g0
tail -1 PREREG.sha256 | sha256sum -c          # line 1 = original hash, last line = with Amendment 1
sha256sum -c FILES.sha256                     # code frozen as reviewed
ACCOUNT=personal python3 run_g0.py run --parallel 2 2>&1 | tee -a g0.log   # after 21:00 (5 h reset)
python3 run_g0.py status                       # valid / invalid / pending
python3 ceiling_g0.py report --json report.json
python3 ceiling_g0.py ranges --splits dev      # used ranges for P1 tuning (held_out needs --final, PREREG §4)
```
Resumable: re-running skips cells in `results.jsonl`; it also resumes on the other account (`ACCOUNT=work`) when
that account has quota. Do not run two launches with the same `--out` at once. Stops by itself on: quota
(five_hour ≥ 99 % / seven_day ≥ 98 %), a CLI-reported usage limit, or < 1.2 GB free in /tmp.

## 3. Expected cost and time
- ≈ **USD 6–8 API-equivalent** (range 5–10): 32 edit cells × ≈ 0.12–0.18 + 24 read-only cells × ≈ 0.08–0.12, from the
  smoke cell (0.114) and REQ-035/033 per-run costs. Hard cap USD 3 per cell. Subscription cost is a few % of the 7-day
  window of one account (cache reads dominate the tokens).
- Wall time ≈ 45–70 min with `--parallel 2` (30–120 s per cell). Parallel cells share the machine, so wall time is
  descriptive only (PREREG §8).

## 4. How it works (what a reviewer should check)
- **Variant L as frozen:** edit `--tools Bash Read Edit Write Grep Glob --max-turns 150`; read-only `--tools Bash
  Read Grep Glob --max-turns 40` + REQ-033/034 prompt and deny list; both `--strict-mcp-config` with an empty MCP
  file, `--disallowedTools Bash(sudo:*) Bash(sudo *)`, `--max-budget-usd 3`, 1500 s timeout (process group killed),
  `BITACORA_ROOT` temp dir, `BITACORA_ATTEMPT=1`, `CLAUDE_CODE_*`/`CLAUDECODE`/`CLAUDE_EFFORT`/`BITACORA_*` stripped.
  `ACCOUNT=work` → `CLAUDE_CONFIG_DIR=~/.claude-work`; `personal` → unset; claude-luis cannot be selected.
- **Grading:** edit = `grade.py` (hidden tests restored from `fix`, bwrap, no network; the diff is saved *before*
  grading; base fails and fix passes were already verified by `grade.py check`). Read-only = registry rubric computed
  mechanically (0.5 file + 0.3 symbol + 0.2 range ±15; critical = no gold file or a cited path that does not exist at
  base; tested with synthetic good / wrong / empty answers: 1.0 / 0 critical / 0 critical); the full final answer is
  stored for the later blind rubric. A read-only cell that modified files is flagged (`modified`).
- **Rows** (`results.jsonl`): cell, task, kind, split, stratum, cluster, model, account, attempt, calls, cost
  (`total_cost_usd`), cum_input, output, thinking, cache r/w, billing-formula units, tools, dup/full reads, seconds,
  api_s, passed + test tails or rubric, diffstat, answer, quota_before, code_sha. `streams/`, `diffs/` per cell;
  `invalid.jsonl` for infra-invalid attempts (retried once; a usage-limit message stops the run).
- **Infra-failure path tested** with a deliberately wrong model name: logged invalid (1 call, USD 0), not scored as an L
  failure. This found a gap in my first rule (keyword-only) → Amendment 1 (≤ 1-call error = infra).
- **Report** (`ceiling_g0.py report`): keep1/all × tokens/billed per cell → task mean over models → cluster mean →
  median; per-model and pooled; PASS / MARGINAL / FAIL / "PASS conditional on model X"; fragility flag (median
  without the largest cluster); strata (`pure_symptom`/`ui_quote`), split, account; Spearman(calls, ceiling); L
  success; underspecified candidates; truncated cells; formula sanity `cost/(units·1e-6)` (smoke: 1.80; PREREG flags
  "unvalidated" outside 1.0–3.0).
- **Used ranges** (`ranges`): per cell and repo-relative file: `read` ranges (Read offset/limit or result line numbers,
  `sed -n a,bp`, `head`, `tail`, `cat`), `seen` hit lines (Grep / `rg -n` / `grep -n` output) and `edited` (tool +
  diff). `read` ∪ `edited` is the strict used-range set for G1; `seen` the loose one. Dev-only by default.

## 5. Decisions I took that you may want to override
1. Spares are not run (kept for replacement); no swap inside the same-module cluster before G0 (it would change the
   registry hash). Cluster-collapsing handles it instead.
2. Billing formula is the auditor's (0.1 read, 2× 1 h write, 5× output) and is used only for counterfactual ceilings;
   reported cost is always `total_cost_usd`. The smoke ratio 1.80 is consistent across REQ-035 cells (median 1.78),
   but its tail (up to 27× on very short runs) is why the sanity flag exists.
3. Quota guard uses `bt_quota_live.read_row` through a subprocess with `BITACORA_ROOT=~/bitacora` (the profiles live
   there; with a temp BITACORA_ROOT the profile lookup fails). It is a read of the usage endpoint, no writes.
4. Default `--parallel 2` (bench_edit used 3) to limit /tmp use (320 MB per workspace) and CPU contention in grading.

## 6. What would change this / open questions
- If the first ≈ 10 cells show frequent invalid rows or `modified` read-only cells, stop and inspect before spending more.
- The ceiling model assumes perfect delivery and counts only explore-only calls (Bash with `sed -n`, `rg`, `cat`...). An
  agent that explores with `python`/`node` one-liners is classified "other" and lowers the ceiling.
- Held-out outcomes are touched here for the first time; per the firewall, P1 code must be frozen before
  `ranges --splits held_out --final` or any held-out answer/diff is read.
- Opus, Codex and a second repo are not covered (SPEC/tournament open items).
