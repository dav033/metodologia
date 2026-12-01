# REQ-037 / microskill — P2 "repo validation facts" generator, gate G2, and the C2 probe (2026-11-30)

Scope: implement and gate prototype P2 (tournament.md §4) and the C2 probe, offline. No external sources were
opened; every number comes from our own artifacts (evidence class 4, isolated experiment) and was re-derived by
scripts in `~/dev/pictures-infra/req037-tasks/p2/`. No model call was made except the 4 one-line C2 probe calls.
Nothing under `~/dev` or `~/bitacora` was changed except this file.

## 1. Key findings

1. **The generator exists, is deterministic and stdlib-only** (`validation_facts.py`, 201 lines, no model calls,
   same bytes on repeated runs, 0.15–0.6 s per repo). It emits ≤3 lines from `pytest.ini`/`pyproject`/`setup.cfg`/
   `tox.ini`, the unittest layout (main suite = directory with most files; sibling-import → "cd into the dir"; `-t .`
   only if `__init__.py` exists), `package.json` (vitest/jest, `tsx` scripts, `--conditions=react-server`) and a
   `find_spec("pytest")` probe of the target interpreter. [class 4]
2. **Gate G2 size: passed with no margin.** Metodología output = 387 chars ≈ **97 tokens** by chars/4; Pictures =
   253 chars ≈ 64 tokens. Code-heavy text tokenizes worse than chars/4 (real count probably 110–130), so the ≤100 gate
   is met only by the stated measure. Cost on every call: +0.41 % tokens, +0.14 % billed (warm cache) over the 44 L
   cells (D = 97; 0.55 % / 0.19 % at D = 130). [class 4]
3. **Gate G2 accuracy: functional match 100 %, textual match lower.** Every test module the L agents validated
   with in t1/h1/t3/l1 (16 modules over 3 test roots) passes when run in the generator's stated form (16/16, sandbox,
   no network). Pictures: all 4 test files used by h2/t2/t4/l2 pass in the generator's flag form. Textual identity with
   the agent's own succeeding command is lower (§3.3): the generator is strictly safer than the agents' forms in two
   places, but it is not a copy of them. [class 4]
4. **The problem is real and larger than tournament.md said.** 26 of 346 API calls (**7.5 %**) in the 44 L edit cells
   were validation calls that failed for a setup reason a repo fact would have prevented: `No module named pytest`
   ×12, `server-only` thrown by `tsx` without `--conditions=react-server` ×9, wrong unittest module path/cwd/`-t .`
   ×5. Metodología 17/200 (8.5 %), Pictures 9/146 (6.2 %). tournament.md C8 had ≈12/314 (3.8 %): it counted only
   Metodología/pytest. 22 of 44 cells had at least one. [class 4]
5. **Gross saving is 6–8 % tokens, 3–5 % billed, on these task families** (§3.4): messages carrying a setup-failed
   call = 8.0 % of cumulative tokens and 5.4 % of billed-weighted cost; the 19 messages that contain *only* the failed
   call = 6.3 % / 2.9 %. Net of the +0.4 % / +0.14 % overhead: −6…−8 % tokens, −3…−5 % billed, −5.5…−7.5 % calls.
   This is below the billed MDE (≈15 % at n = 14 pairs), so it can only be shown by the mechanism metric. [class 4]
6. **Two repo facts are non-obvious and worth the line**: (a) Metodología has three test roots and the 58-file main
   suite is in `skill/scripts/tests`, not in root `tests/`; running `discover -s tests` from the repo root runs the
   slow migration set (it exceeded 120 s here); (b) `--conditions=react-server` is needed for most Pictures tests
   but **breaks** UI tests (`test-ui-armado-arco.ts` fails with the flag, passes without), so the rule must be
   "flag unless package.json runs that file without it", not "always flag". [class 4]
7. **C2 probe: dropping Grep+Glob saves 1,571 tokens per call** (first-call input+cache: 13,077/13,073 with 6 tools
   vs 11,502/11,506 with 4; 2 runs each, haiku, ~USD 0.0016 per call). That passes the tournament gate (≥1.2k) and
   matches the REQ-033 estimate (1.56k). [class 4]
8. **Expected C2 effect on the 44 L cells: −7.8 % tokens, −2.3 % billed** with a warm cache (reproduces auditor F4:
   −7.6 % / −2 %), up to −9.5 % billed if the first call of every run writes the 1 h cache (cold). Sonnet cells −8.0 %
   tokens, Haiku −5.8 %. Behaviour change is not measured (Grep was used 58× in L runs); smoke edits are still
   required by the gate and were **not** run here. [class 4]
9. **P2 and C2 overlap in effect size, not in mechanism**: P2 removes whole calls (and their context re-send);
   C2 shrinks every call by 1.57k. They are additive in principle (factorial L / L+P2 / L-noGG) but each is below MDE
   on billed. [class 4]
10. **Generator limits (honest):** reads only the repo root `package.json`; monorepos with nested workspaces give
    nothing (`maros`, `lotm`: empty output) or a weak line (`trainingapp`: `npm test` → workspaces). Deep test roots
    are shown by path (a non-git copy printed a 6-level `uv run` path). Pictures' Python line (`uv run --frozen
    pytest`) and the Metodología `bt_planner` line were not exercised by any stream; one `bt_planner` module was run
    and passed, `uv run` was not run (offline). [class 4]

## 2. Source registry (all internal)

| id | artifact | what it gave | class |
|---|---|---|---|
| S1 | `~/dev/metodologia/evals/results/edit-REQ-035-*/streams/*__L__*.jsonl` (44 L cells, 346 API calls) + `results.jsonl` | validation-call outcomes, per-call usage, billed cost | 4 |
| S2 | `evals/bench_edit.py`, `evals/edit/tasks/*.json` | Metodología pinned at `e7df9346a` for the streams; Pictures at REQ-033 snapshot HEAD (= `5f9104980`) | 4 |
| S3 | worktrees of `af61f34e4` (brief) and `e7df9346a` (streams) of `~/dev/metodologia`, sparse, no `bitacora/`; `5f9104980` of the Pictures snapshot | generator runs and oracle runs; **both Metodología commits give the same output** | 4 |
| S4 | `research/tournament.md` §3 C2/C8, §4 P2; `research/auditor.md` F4 | gates and the arithmetic reproduced here | – |
| S5 | `p2/probe/*.jsonl`, `run_probe.sh` | C2 probe raw streams | 4 |
| S6 | TokenEconomizer (aud:A12) and SuperAGI (aud:A3) | **not opened by me**; I rely on tournament.md's summary only | – |

## 3. Details

### 3.1 Generator (`~/dev/pictures-infra/req037-tasks/p2/validation_facts.py`)
Output on `af61f34e4` / `e7df9346a` (identical):
```
unittest only (pytest not installed). `skill/scripts/tests` 48 files: all `cd skill/scripts && python -m unittest discover -s tests`; one `cd skill/scripts/tests && python -m unittest <test_mod>`.
`skill/scripts/bt_planner/tests` 29 files: one `cd skill/scripts/bt_planner/tests && python -m unittest <test_mod>`.
`tests` 17 files: one `python -m unittest tests.<test_mod>` at repo root.
```
Pictures `5f9104980`:
```
TS tests are plain scripts (no vitest/jest): `npx tsx --conditions=react-server <test-file>`; drop the flag only if package.json runs that file without it (UI tests).
Python tests under `services/ai-api/`: `cd services/ai-api && uv run --frozen pytest`.
```
It never imports or runs repo code; subprocesses are `git ls-files` and the `find_spec("pytest")` probe started in a
neutral temp dir with `-P`. A first version ranked directories by depth and showed root `tests/` (5 files) as the main
suite; the stream data showed the 58-file suite is the real one, so ranking is now by file count and nested test
directories are grouped under their `tests` ancestor. A first version also read every file in the tree before checking
its name (31 s on a 20k-file non-git tree); fixed (0.6 s) and bounded (depth 6, 20k files).

### 3.2 Setup failures in the L streams (S1), by task
Rule-based classifier over each Bash validation call's full result text; classes: `pytest-missing`, `unittest-modpath`
(`No module named 'test_…'`, `Start directory is not importable` from `-t .`, wrong cwd), `server-only-flag`.
Excluded as not addressable by a fact: 2 `Ran 0 tests` calls (agent's own `-p` pattern) and genuine failures
(t4's pre-fix assertion, base-copy failures).

| task | cells | API calls | setup-failed calls | cells affected | failing → succeeding command (examples) |
|---|---|---|---|---|---|
| t1 nested-project | 6 | 71 | 8 (6 pytest, 2 modpath) | 6 | `python -m pytest …` → `python -m unittest tests.test_workspace_registration`; `discover -s tests -t .` → `discover -s tests` |
| h1 ephemeral-cache | 8 | 92 | 8 (6 pytest, 2 modpath) | 6 | `pytest tests/…` → `unittest`; `unittest tests.test_onboarding tests.test_cold_start tests.test_install` → `cd skill/scripts/tests && python -m unittest test_onboarding test_cold_start test_install` |
| t3 refactor-dedupe | 6 | 23 | 1 (modpath) | 1 | `cd skill && python -m unittest tests.test_workspace_registration` → same from repo root |
| l1 metodologia-trio | 2 | 14 | 0 | 0 | – |
| h2 origins-separators | 8 | 59 | 7 (server-only) | 7 | `npx tsx scripts/test/test-origen-pedido.ts` → `npx tsx --conditions=react-server …` |
| l2 pictures-trio | 2 | 18 | 2 (server-only) | 2 | same; one agent used `NODE_OPTIONS=--conditions=react-server` |
| t2, t4 | 12 | 69 | 0 | 0 | t2 tests pass with and without the flag; t4 failures are the bug under diagnosis |
| **total** | **44** | **346** | **26** (+2 not addressable) | **22** | Metodología 17/200 = 8.5 %, Pictures 9/146 = 6.2 % |

Check by task: t1, h1, t3 (the three the brief names) are all affected; Pictures is affected through h2 and l2.

### 3.3 Match against the succeeding command (G2 accuracy)
Oracle runs (bubblewrap, no network, tmpfs HOME, `e7df9346a` worktree; Pictures with the snapshot's `node_modules`
linked read-only):
- Metodología, 16 modules the agents validated with, in the generator's form: root `tests.test_workspace_registration`,
  `tests.test_install_machine`, `tests.migration.test_entrypoint_parity` (root form) and 13 modules of
  `skill/scripts/tests` through `cd skill/scripts/tests && python -m unittest <mod>`: **16/16 green**
  (e.g. 102 tests for `test_continuation test_relay`). Negative controls fail as predicted: `python -m pytest` → "No
  module named pytest"; `discover -s tests -t .` from `skill/scripts` → "Start directory is not importable".
- Pictures, 9 files run with and without `--conditions=react-server`: `test-origen-pedido` needs it (fails
  without); `test-topes-rutas`, `test-topes-durables`, `test-proxy-matcher`, `test-modo-vista`, `test-contraste-tema`,
  `test-chat-historial` pass both ways; `test-ui-armado-arco` passes only **without**; `test-hoja-armado-ui` fails
  both ways in the sandbox (unrelated). So the package.json-based rule is required and the "always flag" shortcut is wrong.
- Textual agreement of the generator form with the agents' final succeeding command: Pictures h2/l2 10/10 (the flag is
  the same, 2 via `node --conditions`/`NODE_OPTIONS`), t4 6/6 (no flag), t2 2 of 4 cells with a validation (2 agents
  ran `test-topes-rutas` without the flag, which also passes; the generator says "flag"). Metodología: runner agrees in
  every succeeded command (all `unittest`); cwd/module form differs where agents ran `tests.<mod>` from `skill/scripts`
  (works for modules without sibling imports; fails for `test_onboarding`/`test_cold_start`/`test_install` together,
  which is where the generator's "cd into the dir" form is stricter). So "100 %" holds as **functional** match
  (the generator's command passes for every target the agent validated), not as string identity.
- Not in G2 and not claimed: whether a model *follows* the line (that is the paid check).

### 3.4 Cost of the affected messages (S1, billing weights input 1 / cache-read 0.1 / cache-write 2.0 / output 5,
calibrated: Sonnet cost per 1M weighted tokens = USD 2.00 ± 0.12 over 30 cells)
| set | messages | share of API calls | share of tokens | share of billed |
|---|---|---|---|---|
| any message with an addressable setup-failed call | 26/346 | 7.5 % | 8.0 % | 5.4 % (USD 0.147 of 2.733) |
| messages that contain only that call | 19/346 | 5.5 % | 6.3 % | 2.9 % (USD 0.079) |
Upper bound = first row (the call disappears and the existing retry stays); lower bound = second row (the others
share a message with useful work). Savings are real only if the model obeys the line; with a 22-cell/44-cell base the
interval is wide, so this stays a mechanism claim.

### 3.5 C2 probe (S5)
`claude -p "di ok" --model haiku --output-format stream-json --verbose --strict-mcp-config --mcp-config <empty>`,
empty temp dir, isolated `BITACORA_ROOT`, tools flag varied, 2 runs each. **Deviation:** the personal account was at
its 5-hour limit (the same limit that cut attempt 1: `You've hit your 5-hour limit`), so I ran on the work config
dir (`~/.claude-work`; allowed by `lanzar.sh`, USD ≈ 0.0016 per call). The delta between arms does not depend on the
account; the absolute fixed context (≈ 11.5–13.1k) is lower than the REQ-035 median of 16.9k because the probe has no
task prompt or project files.

| arm | tools in init | first-call input+cache tokens |
|---|---|---|
| L (`Bash Read Edit Write Grep Glob`) | 6 | 13,077 / 13,073 |
| noGG (`Bash Read Edit Write`) | 4 | 11,502 / 11,506 |
| Δ | 2 | **1,575 / 1,567 (mean 1,571)** |

Expected effect on the 44 L cells = per-call Δ × calls, over cumulative tokens/billed (as auditor F4):

| cache state of first call | tokens | billed | Σ saved on 44 cells |
|---|---|---|---|
| warm (prefix cached by earlier runs) | −7.8 % median (Sonnet −8.0 %, Haiku −5.8 %) | −2.3 % | USD 0.068 of 2.733 (2.5 %) |
| cold (first call writes the 1 h cache) | same | −9.1 % median, −9.5 % pooled | USD 0.259 (9.5 %) |
Warm is the realistic case for sequential runs and for interactive sessions; cold applies to the first turn of each
fresh run. Gate "≥1.2k saved": met (1.57k). Gate "smoke edits pass with ≤ +1 call": **not run** (3 paid edits).

## 4. What would change the decision / open questions
- **P2 verdict at G2: PASS** on size (97 ≤ 100 by chars/4, fragile), problem exists (7.5 % of calls, bigger than the
  3.8 % assumed) and functional accuracy (16/16 + Pictures). Recommend the paid check as designed
  (≈ USD 8–9), measuring setup-failed calls per run (mechanism). If it shares the P1 edit cell, no extra cost.
- **Trim before the paid run:** drop Pictures' `uv run` line (never used by any stream, ~20 tokens) and the
  `bt_planner` line unless the task touches it; that brings Metodología to ≈ 70 tokens and removes the size-gate
  fragility. A tokenizer count (API `count_tokens`) would replace the chars/4 estimate; I did not send the text out.
- **Counter-risk to test in the paid run:** another line of fixed context may change behaviour on the 3 "unaffected"
  tasks (t2, t4, l1: 0 setup failures); harm check = 3 control tasks × 4 runs as planned.
- **C2:** probe passes; the open item is the smoke edit (do agents replace Grep by a looping `rg`/`grep -r`?
  Grep was 58× in L, `grep` via Bash 67×). A −2.3 % billed effect is unmeasurable by any affordable benchmark, so
  adoption is a cost-of-risk call, not a statistical one.
- **Would change the P2 plan:** (a) the model ignoring the line in the paid check (then gains = 0 and overhead stays);
  (b) a repo whose layout the generator mis-reads (monorepo with nested packages: empty output today).
- **Open:** the two Metodología commits in play (`af61f34e4` for this gate, `e7df9346a` pinned in the streams) have
  the same test layout, so the result transfers; Pictures was checked at one commit only.
- Reproduce: `python p2/g2_streams.py L && python p2/g2_gate.py && python p2/g2_cost.py`; oracles `g2_meto_modules.py`
  (needs a worktree at `/tmp/req037-p2/meto-e7df`), `c2_expected.py warm|cold`; probe `probe/run_probe.sh`.
  Worktrees were removed after use.
