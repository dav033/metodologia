---
status: approved
approved: 2026-12-03
---
# REQ-038 plan

## Approved decisions (owner, 2026-12-03, session 4cb8a5ce, D-310)
1. **Terra** = latest Terra, `gpt-6.1-terra`, effort high. Sonnet = `claude-sonnet-5-5`, effort high.
2. **Naked agents belong to Metodología.** Owner: the naked Explorer should be part of Metodología as a managed agent,
   but naked. Reading applied here: E00 Executor is a Metodología agent definition with a minimal prompt and none of the
   methodology skill, hooks, user configuration, MCP or extra skills; the repository's own `AGENTS.md`/`CLAUDE.md` stay.
   M3 also probes whether the installed `explorer` agent really runs without the managed policy file.
3. **Budget**: all three Claude accounts, ceiling **USD 135 API-equivalent** for experiment runs and judges, report at
   USD 40. claude-personal stops near 68 % of 5 h (never above 80 %, production depends on it) and 85 % weekly;
   claude-luis pauses at 86 % of 5 h; claude-work stops at 95 % weekly. Weekly stops are coordinator assumptions.
   Terra: three codex accounts, each stops at 75 % weekly, no quota resets. No new spend.
   Coordinator and build/research subagents consume subscription quota outside the USD 135 ledger.
4. **REQ-036 stays paused**; its infrastructure is reused.

## Fixed tool surface
E00 uses each harness's native tools as shipped. Tool pruning is already measured for Claude (D-308); it enters this
campaign only as a §16 harness-configuration experiment, never mixed with a skill comparison.

## Isolation
Single-commit snapshot at the pre-fix commit, bubblewrap with no host home, provider-only network tunnel, empty MCP,
read-only shared dependencies, disposable database container for persistence tasks. Private tasks, oracles and raw
streams live in `~/dev/pictures-infra/req038-executor/` (never in the public repo). Worktrees are removed after
grading (patch and transcript kept); the campaign stops below 5 GB free.

## Milestones
| M | Work | Check before moving on | Inference |
|---|---|---|---|
| M1 | External research (§4) and static audit of pinned candidates (§5–§8); discard list with reasons | catalogue complete; scripts read before any execution | coordinator + subagents |
| M2 | Task bank from Pictures: about 8 development, 6 selection, 8 holdout; families of §10 | oracle sensitivity (fail at base, pass with reference), leak check, hashes frozen | none for grading |
| M3 | Adapt runner: Codex driver, configuration loader, ledger, metrics; isolation probes | positive and negative grader fixtures; probe in both harnesses | smoke only |
| M4 | Phase B baseline E00, both models, development tasks, 2 repetitions | cost, variance, saturation; replace tasks E00 always solves | checkpoint + report |
| M5 | Phase C screening of surviving E01–E10 on relevant tasks, paired with E00 | drop clear losers only; ties stay inconclusive | paid/quota |
| M6 | Phase D confirmation (≥3 repetitions), E ablation, F combinations, §16 experiments by priority | paired deltas with intervals | paid/quota |
| M7 | Phases G–H: freeze per-model finalists, holdout once vs E00, small generalization sample from the Metodología repo | no retuning afterwards | paid/quota |
| M8 | §18 deliverables, published comparison and ablation reports | claims traced to ledger rows | judges |

## Size and statistics (honest limits)
Estimated 300–400 cells in total. With this sample only large effects (roughly 25 points of success rate or more) are
likely to be separable; smaller differences will be reported as inconclusive. If budget runs short, order of cuts:
§16 experiments, combinations, ablation breadth, then screening breadth. Holdout and baselines are never cut.

## Verification of results
Deterministic hidden tests first; blind LLM review (configuration and model hidden, fixed rubric) only for quality,
hygiene and disagreements. The coordinator re-runs checks itself; subagent reports are claims.

## Schedule
Spans several 5 h windows and probably several days. Quota watchers live in the session and must be re-armed after a
restart; the ledger makes the campaign resumable.

## Amendment 1 — behaviour instrumentation (D-311, owner, 2026-12-03)
[Addendum](BRIEF-2.md). Running campaigns continue; metrics are recovered from existing logs, no run is repeated only
for telemetry. Six extra deliverables (§9) and a per-model Executor usage section in the final report. Pictures-derived
rows, excerpts and transcripts stay private in `~/dev/pictures-infra/req038-executor/analysis/`; the bitácora gets
aggregates. Host load is sampled from 2026-12-03 ~20:50 (`results/host-samples.jsonl`); earlier runs only have
concurrency reconstructed from the ledger. Speed claims need a serial, low-load subset (planned with M6) because two
campaigns and other host work share the machine (load average ≈20–28 on 16 CPUs observed).

## Amendment 2 — model specialization (D-312, owner, 2026-12-03)
[Addendum](BRIEF-3.md). Extends D-311; running campaigns continue; same approved budget and accounts. No orchestrator
or automatic escalation is built.

Order: planned cells → analysis of existing transcripts → ex-03 repetitions (E00 and E01, both models, reps 2–5,
serial, after screening, waiting for a quieter host) → coverage gaps → confirm promising configurations →
discriminating tasks and difficulty variants → escalation strategies if budget remains → holdout/generalization.
Core comparison set: E00, E01, E10; other configurations only with measured value or a stated hypothesis.

Task taxonomy is assigned by a classifier blind to results. It postdates the E00 development runs and part of
screening wave 1, which the coordinator has seen; the classifier has not.

Decision rules fixed now, per family, config and paired tasks (90 % bootstrap interval over distinct tasks):
- demonstrated preference: success-rate difference interval excludes 0 with ≥5 distinct tasks;
- equivalence: interval entirely within ±15 points with ≥8 distinct tasks; cost equivalence within ±20 %;
- configuration-dependent: preference changes sign across E00/E01/E10 under the rule above;
- otherwise: insufficient evidence. Repetitions of one task or related difficulty variants count as one task.
Expect most families to end as insufficient evidence with the current bank and budget.

## Amendment 3 — priorities after selection (D-313, owner, 2026-12-04)
[Addendum](BRIEF-4.md). Claude report checkpoint moves from USD 40 to USD 60 cumulative (ceiling 135 unchanged).
Order: (1) Terra: 2 pending screening cells, ex-03 repetitions, the six selection tasks with E00/E01/E10, one campaign at
a time; (2) Sonnet keeps E00, E01, E10; no winner declared; ex-12 repetitions (reps 2–3) after Terra, same per-cell
cap and criteria, plus forensics of rep 1; (3) new discriminating tasks, chosen before results, including simple ones
for Terra's cost sweet spot; ex-15..ex-22 stay the untouched final holdout. TDD, Karpathy and verification suspended
as general configurations. The six D-311 deliverables are refreshed. No routing mechanism. At USD 60: report and
remaining experiments ordered by information value.

## Amendment 4 — add gpt-6.2-sol at medium effort (D-314, owner, 2026-12-04)
Owner: "haz prubeas con sol 6.2 medium". Sol runs through `runner/run_sol.py` (no runner_sha change) on codex-1 with its
own frozen native surface (one tool more than Terra). Same configs (E00, E01, E10), tasks and criteria. Effort differs
(medium vs high for Sonnet and Terra): any difference mixes model and effort. Order: ex-03 repetitions, selection,
then the pending Sonnet ex-12 repetitions and discrimination tasks (Sol E00 first), development E00 last. Codex weekly
stop 75 %, no resets, no extra spend.

## Amendment 5 — Terra paused (D-315, owner, 2026-12-04)
Owner: "pausa terra ya tenemos suficiente informacinon prelikminar". The running selection campaign was interrupted
(partial: E00 1/4, E01 3/5, E10 2/4); Terra discrimination is not run. Terra data stays preliminary. Sol and Sonnet continue.

## Amendment 6 — second Codex account for Sol (D-316, owner, 2026-12-04)
Owner: "suma luis". Sol may also use codex-luis (same stops: weekly 75 %, no resets) after codex-1; its smoke matched
the Sol native surface.

## Amendment 7 — Sol paused (D-317, owner, 2026-12-04)
Owner: "pausalo". Sol runs stopped after five measured runs; only Sonnet work continues (ex-12 repetitions and
discrimination tasks) up to the USD 60 checkpoint.
