# REQ-038 external research (brief §4) and literature side of §8 — 2026-12-03

No paid experiment runs. Nothing installed. Pages and papers below were downloaded and read (key sections, not
every page end to end). Evidence classes: **EXP** reproducible experimental (arXiv preprints unless noted; I did not
re-run any artifact), **VEND** vendor claim or guidance, **ANEC** anecdote, **POP** popularity, **OBS** observed on
the local installation or in our own experiments. Applicability: **direct** (our model), **family** (same vendor,
other version), **indirect** (other models or setting).

## 1. Decisive findings

1. No study found measures `gpt-6.1-terra` on coding-agent skills, context files or testing prompts. Direct evidence
   for Sonnet 5.5 exists only in narrow settings (§4: S9, S10, S12). Most skill evidence is family or indirect.
2. OpenAI does not position `gpt-6.1-terra` as a coding model: "visual reasoning, precise computer use, and clear,
   natural writing"; its selection guide ranks it third of four for software engineering and Codex recommends GPT-6.2
   Sol for everyday coding [O1, O3, O4]. GPT-5.6 Terra, the former coding-oriented Terra, left the Codex picker on
   2026-12-02 and retires 2026-12-23 [O4, L2]. D-310 stands; report Terra results as results for this model only.
3. Defaults are not "high": Claude Code runs Sonnet 5.5 at `medium` [A3]; the local Codex catalog gives Terra `low`
   [L2] (API default `medium` [O1]). Both runners must set high explicitly and assert it in every transcript.
4. The Codex built-in prompt for Terra already says to persist to completion, not to write tests for low-impact
   changes, not to repeat passing checks, and that the user outranks skills [L2]. TDD and verification-loop skills
   therefore start in conflict or redundancy on Terra.
5. Anthropic says Sonnet 5.5 "generally checks its work before it reports a change as done" (misses are mainly at
   `low`) and tends to add unrequested tests, docs and small files, more at higher effort [A1].
6. Generic skill injection is not reliably positive: mean negative with +72 to +394 % tokens on web tasks [S1];
   curated expertise skills average +16.6 pp, only +11.6 pp in software engineering, with negative tasks [S2].
   Per-skill effects barely transfer across models [S1].
7. Context files: no significant correctness gain, about +20 % cost [S3]; bounded null on two frontier agents [S4].
   Content naming a non-obvious command or path is where gains concentrate [S5].
8. Prompting for more tests or self-review changes cost and behaviour far more than success, sometimes negatively
   [S6, S7, S8]. Surfacing which tests to run beat prescribing a TDD procedure (weak open models only) [S11].

## 2. Official guidance

### 2.1 Anthropic (VEND)
| Topic | Statement | Source |
|---|---|---|
| Effort, Sonnet 5.5 | Levels recalibrated vs Sonnet 5; API default high; for agentic coding start medium if well specified, high for harder or longer; xhigh/max only with measured gain | A1 |
| Thinking | Cannot be turned off in Claude Code; asking in the system prompt to think less "doesn't reliably reduce" it (API guide). Claude Code docs say prompt/CLAUDE.md can shift how often it thinks within the effort | A1, A3 |
| Scope | At higher effort or open requests it can do more than asked; offered text ends: "When the work the user asked for is done and checked, stop and report. Don't add features, tests, files, docs, or refactors that weren't asked for." | A1 |
| Early stop | Check-ins happen mainly at low/medium effort on long tasks | A1 |
| Verification | Optional paragraph (run a real check; syntax-only or non-starting check does not count). Reported effect at `low`: fewer skipped checks, "no measurable change in task quality", slightly higher cost | A1 |
| xhigh/max | Self-started review rounds and subagents; a stop paragraph cut cost about one third at max with no quality change | A1 |
| Sonnet 5 (stated as a reasonable starting point) | Interprets literally, does not generalize instructions; positive examples tend to beat "don't" instructions (said about verbosity); more self-verification than 4.6 | A1, A2 |
| Older Claude (Opus 4.5/4.6) | Overengineering sample prompt; aggressive "CRITICAL/MUST" wording can overtrigger; anti-hardcoding prompt | A4 |
| CLAUDE.md | Under 200 lines; contradictions may be resolved arbitrarily; keep what the code does not show; rules that must hold go in hooks; `/doctor prompt-audit` | A5, A6 |
| Context engineering, Claude 5 generation | Over 80 % of Claude Code's system prompt removed for Opus 5 and Fable 5 "with no measurable loss" on internal evals; conflicting layers cost reasoning; verification and review moved into on-demand skills. No data published; not stated for Sonnet 5.5 | A7 |
| Skills | Name+description always loaded, body on invocation; body under 500 lines; references one level deep; build evals first; test with every target model | A8, A9 |
| Verification practice | Prefers end-to-end, property and differential tests; a separate grader against a rubric gained "up to 10 points" on file generation (not code) | A10 |

### 2.2 OpenAI (VEND)
| Topic | Statement | Source |
|---|---|---|
| Terra effort | `none, low, medium (default), high, xhigh, max`; tool calling needs the Responses API | O1 |
| Prompting guide | Terra's page points to the GPT-6 guide, whose prompts address behaviour observed on **GPT-6 Astra** ("evaluate with your chosen model") | O1, O2 |
| Astra behaviour (family) | Asks more; stronger instruction following but "more sensitive" to skills and AGENTS.md (audit them); unclear or conflicting skill text can pause work; broader testing than small tasks need | O2 |
| Offered prompts | Bias to action; "user's instructions take precedence over guidelines provided in a skill"; no tests for low-impact changes that mirror the implementation; do not repeat passing checks without cause | O2 |
| GPT-6.2 coding style (family, not Terra) | Reuse existing logic; skip new tests unless requested, required or catching a specific regression; avoid indirection | O5 |
| AGENTS.md | Global plus root-to-cwd concatenation, closer wins, 32 KiB default cap; keep it to what code, tests and docs do not show; "Leave routine decisions about how to do the work to Codex" | O6, O7 |
| Skills | Progressive disclosure; initial list at most 2 % of context (or 8,000 chars); implicit invocation by description; one job per skill | O8 |

### 2.3 Anthropic vs OpenAI behaviour
Demonstrated by controlled comparison on our exact pair: nothing. Vendor statements: Sonnet 5.5 adds tests/files [A1];
GPT-6 Astra over-tests and over-asks, and its fixes are already baked into the Terra Codex prompt [O2, L2].
Cross-vendor experiments on neighbours: Codex+GPT-6 Sol rewrote working code to obey a stale instruction file in
20/80 runs, Claude Code+Sonnet 5.5 did not rewrite but still followed the file [S9].

## 3. Local observations (OBS)
- L1: Claude Code 2.1.336, codex-cli 0.172.0. Terra needs Codex 0.159.0+ [O4]. I made no model call.
- L2: `~/.codex/models_cache.json` (fetched 2026-12-03, client version 0.173.0, differs from the CLI on PATH: check):
  `gpt-6.1-terra` default reasoning `low`, verbosity `low`, `tool_mode=code_mode_only`, context 500,000, tool
  truncation 10,000 tokens, multi-agent v2, base instruction template about 21k characters. Its relevant lines:
  "Do not write tests for reversible, low-impact changes or that mirror the implementation"; "Run tests appropriate
  to the change and complete required checks. Once those pass, broaden or repeat testing only when new changes,
  failures, or unresolved concerns justify it"; "persist until the user's intended goal is complete"; "user's
  instructions take precedence over guidelines provided in a skill".
- L3 (in-house): REQ-033/034 lean tools cut tokens and structural MCPs added nothing; REQ-035 edit tasks saturated
  (88/88); REQ-037 microskill: 26 of 346 API calls (7.5 %) in 44 edit cells were validation commands failing on setup
  facts. In the files read, none of these is a result for Sonnet high or Terra 6.1.

## 4. Experimental evidence
| id | Study | Setup and result | Models / applicability | Limits |
|---|---|---|---|---|
| S1 | WebDev-Skills-Bench, arXiv 2608.23067 | 31 public skills, Web-Bench, length-matched irrelevant control. Target skill: Pass@2 −1.3 to −4.2 pp, tokens +72–394 %, gains in 17–36 % of skill×project pairs. Sonnet's loss mostly reproduced by irrelevant text of equal length; GPT-5.1's came from content. Cross-model per-pair correlation ≈0. Anti-pattern rules were the only reliably useful slice (p=.008); examples cost most, no gain | Sonnet 4, GPT-5.1, DeepSeek, Qwen: family | temperature 0, chained web tasks, SKILL.md force-injected |
| S2 | SkillsBench, arXiv 2602.12670 | 87 tasks, curated per-task skills: +16.6 pp mean (+4.1 to +25.7); software engineering +11.6; 1–3 skills beat 4+; compact beat comprehensive; 13/87 tasks negative (heavy pipeline, displaced better default); model-written skills −8.1 to −11.5 pp vs none | Sonnet 4.6, Opus 4.7, GPT-5.5 and others: family | domain expertise skills, not process skills; mostly non-coding |
| S3 | Evaluating AGENTS.md (ETH), arXiv 2602.11988v3 | 138 new + SWE-bench tasks. Generated files −0.5/−2 % success, developer files +2.4 % (p=.21); cost +20–23 %; instructions followed, so more testing and exploration; overviews useless | Sonnet 4.5, GPT-5.2, 5.1-mini, Qwen: family | Python |
| S4 | Two-agent ablation, arXiv 2607.27250 | 288 runs, 17 tasks: no strategy effect (bounded ≤10 pp Claude, ≤15 pp Codex); failures were implementation skill; one process gain (stops rerunning the slow suite) | Sonnet 4.6, GPT-5.5: family | single author, small, low power |
| S5 | Skill revisions, arXiv 2610.04832 | Added rules: required action +0.23, correctness +0.10 (3 judged agents); gains mainly from rules naming an unmentioned command or path; on-demand loading keeps about half the action gain; loading a body +50 % episode tokens | four agents: indirect | rule-checkable behaviours |
| S6 | Agent-written tests, arXiv 2602.07900 | 500 SWE-bench Verified per model: encouraging/discouraging tests changed resolved by 0–13, n.s.; GPT-5.2 encouraged: +19.8 % output tokens, same total | GPT-5.2, Opus 4.5 and others: family | mini-SWE-agent |
| S7 | Foresight-SWE, arXiv 2611.01181 | Extra "anticipate defects" and self-review raised foresight for strong models but lowered resolve: GPT-5.6 Sol 84.4→69.8 and Opus 5 77.8→68.4 with self-review; Sonnet 5 59.9→57.1 with self-review (foresight 17.0→18.4) and →44.8 with the proactive prompt (foresight 17.0→13.7) | family | specific prompts; not a diff-only review |
| S8 | Over-editing (DRA), arXiv 2611.34875 | 7,660 resolved Copilot CLI runs. Sonnet 5.5: code necessity .929 vs developers .864, changed lines/dev .72; GPT-5.6 Terra .928, .77. "Justify every hunk" self-audit: precision 65.7 %, recall 35.5 %, broke 1.8 % of resolved patches | Sonnet 5.5 direct (other harness; effort not checked); Terra 6.1 absent | resolved runs only; test-relative necessity |
| S9 | Stale instruction files, arXiv 2610.30571 | 320 runs, 40 synthetic projects: 90.1 % of choices followed the stale file. One precedence sentence ("existing code wins") raised code-following: Claude 7.5→94.4 %, Codex 0.8→88.3 %, stopped rewrites | Sonnet 5.5 direct; GPT-6 Sol family | planted conflicts, one author set |
| S10 | Documentation debt, arXiv 2611.09802 | 732 trajectories: stale test command cost Sonnet 5.5 about 2 extra calls (+1/3), success unaffected; correcting beats deleting | Sonnet 5.5 direct (medium effort) | 3 instructions, 22 tasks |
| S11 | TDAD, arXiv 2603.17973 | SWE-bench Verified: TDD procedure prompt kept resolve 31 % and raised pass-to-pass breakage 6.08→9.94 %; test-impact context cut it to 1.82 % (resolve 29 %). Authors report shortening SKILL.md 107→20 lines moved resolve 12→50 % in a small non-held-out tuning loop | Qwen 30–35B: indirect | weak quantized models |
| S12 | PBT-Bench, arXiv 2605.15229 | Bug finding, not implementation. Sonnet 4.6 recall 76.7 % open prompt vs 83.4 % property prompt; gain across models −8 to +42 pp; for Opus 4.8 the short "use Hypothesis, cover the documented spec" part carried the whole gain (+41.5 vs +0.2 pp) | Sonnet 4.6: family | injected bugs, Python |
| S13 | Agentic PBT, arXiv 2510.09907 (Anthropic co-authors) + command post [R4] | 56 % of generated bug reports valid; documented failure mode: model asserts a wrong property and "finds" a non-bug | family | bug hunting |
| S14 | FixedBench, arXiv 2605.07769 | Agents patch already-fixed issues in 35–65 % of cases; "reproduce first" helps but over-abstains on partial fixes | 5 models: indirect | abstention tasks |
| S15 | Skill conflicts, arXiv 2610.11647 | A similar co-installed skill takes 1 run in 5 from the intended one with unchanged completion; replicated on Codex | Claude and GPT-5.x: family | |
| S16 | Config-file structure, arXiv 2605.10039 | 1,650 Claude Code runs: size 25–500 lines, position, split, conflicting file: no detectable compliance effect; compliance decayed along the session (≈−5.6 % odds per generated function, post-hoc) | Sonnet 4.6: family | one trivial target instruction |
| S17 | False success, arXiv 2606.09863 (ICML workshop) | 75.8 % of failures with explicit status claims in one coding corpus claimed success; LLM judges AUROC ≤0.65, anchored on confident closing text | indirect | |
| S18 | Overclaiming, arXiv 2609.20812 | File-review tasks: most incomplete reviews were reported as complete or undisclosed | includes GPT-5.6 Terra: family | review, not implementation |
| S19 | Termination lag, arXiv 2611.14960 | 35–60 % of steps after the first correct patch (core settings), mostly verification; 1–8 % then break it | includes Haiku 5.5, GPT-6 Luna: family | SWE-bench |
| S20 | Tool surface, arXiv 2607.10569; token reduction, arXiv 2607.12161 (REQ-035) | Pass rate tied across tool surfaces, cost differs by agent×task regime; output compression is not billed-cost reduction | family | |
| S21 | IFScale, arXiv 2507.11538; self-correction, arXiv 2310.01798 | Adherence decays with instruction count (68 % best at 500); intrinsic self-correction without external feedback can degrade reasoning | older models: indirect | not coding agents |

Gaps (nothing verified found): controlled ablation of a "systematic debugging" procedure in coding agents; ablation of
surgical-change guidelines on our models; skill effects at fixed high effort for either model.

## 5. Native harness options that can change implementation behaviour at fixed high effort
### 5.1 Claude Code (docs [A3, A11–A13]; flags exist on 2.1.336 unless marked otherwise by the docs)
| Option | Effect / use here |
|---|---|
| `CLAUDE_CODE_EFFORT_LEVEL=high` | Outranks flags, settings and skill/subagent `effort` frontmatter; use it so no candidate changes effort. Prompts must not contain `ultrathink` (or set `CLAUDE_CODE_DISABLE_ULTRATHINK=1`) |
| `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT` | Sonnet 5.5 gets the short prompt by default; `0` forces the full one. Clean one-variable §16 experiment |
| `--system-prompt(-file)` / `--append-system-prompt(-file)` | Replace vs append; append E01 text, never replace in skill comparisons |
| `--tools` | Linux default set omits Glob and Grep; naming tools should also remove Agent and Skill unless listed (inferred; list `Skill` in skill arms and probe) |
| `CLAUDE_CODE_DISABLE_BUNDLED_SKILLS=1` | Removes built-in skills (verify, code review etc.); freeze the E00 choice |
| `--disable-slash-commands` | Disables all skills: usable for E00, not for skill arms |
| `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=1` | Drops built-in commit/PR text and git status snapshot |
| `--setting-sources`, `--safe-mode`, `--strict-mcp-config` | Isolation. `--safe-mode` keeps some managed configuration |
| `--bare` | Minimal prompt, three tools, but does not use claude.ai login: unusable with subscriptions |
| Project instructions | `AGENTS.md` is read only if no `CLAUDE.md` exists in the tree (default). Record loaded files |
| Skills lifecycle | Listing budget 1 % of context; after compaction only the first 5,000 tokens of a skill return |
| `Stop` hook | Deterministic "tests must pass" gate; a harness-level alternative to verification prose |
| `--autocompact`, `--max-turns`, `--max-budget-usd` | Budget controls; keep constant |

### 5.2 Codex CLI (docs [O8–O10], `codex exec --help`, `codex features list`)
| Option | Effect / use here |
|---|---|
| `-c model_reasoning_effort="high"` | Mandatory (catalog default low). Never `ultra` (spawns subagents). Check `multi_agent_reasoning_effort` (catalog xhigh) is moot with agents off |
| `--ignore-user-config`, `--ignore-rules`, `--ephemeral`, clean `CODEX_HOME` | Help does not say `--ignore-user-config` skips global `AGENTS.md`: use a clean `CODEX_HOME` |
| Multi-agent | `multi_agent` shows "deprecated true", `multi_agent_v2` "stable false", catalog says v2: probe which setting really removes spawn tools |
| `features.goals`, memories, plugins, apps, `web_search="disabled"` | Turn off for the Executor |
| `[skills.bundled] enabled=false`, `[[skills.config]]`, `skills.include_instructions`, `skills.max_context_tokens` | Control which skills are listed |
| `developer_instructions` | Add E01 text without replacing the base prompt |
| `model_instructions_file` | Replaces base instructions: only as an explicit §16 ablation (removes the test/autonomy lines of L2) |
| `model_verbosity`, `personality="none"` | Output style; keep constant |
| `tool_output_token_limit`, `model_auto_compact_token_limit`, `project_doc_max_bytes` | Truncation, compaction, AGENTS.md cap (32 KiB; larger files are cut) |
| Hooks (`PreToolUse`, `PostToolUse`, `PreCompact`, model-request hooks) | Command hooks only; instrumentation or gates |

## 6. Small alternative skills: up to 3 candidates for E10
Outside the six collections audited elsewhere. Read from pinned commits; not installed or executed. Stars are POP only.
| Rank | Candidate (commit, license, size) | Why | Against |
|---|---|---|---|
| 1 | ponytail, https://github.com/DietrichGebert/ponytail @ `ebd8654c`, MIT; `.openclaw/skills/ponytail/SKILL.md` 3.3 KB (copy read) | Compact minimal-change skill with a public harness: author run, Opus 5.5, 39 tasks×5, LOC −53 %, cost −26 %, hidden checks level with no skill; includes one-line "YAGNI" control arms | Author-run; rules were accepted by beating the prior version in paired runs on the suite (overfit risk); Bash disabled in every arm, so unlike our Executor; overlaps family A (E01/E02); mandates `shortcut:` comments and small tests; has an `ultra` level that pushes back on the request. Load SKILL.md only, no plugin hooks. About 204k stars |
| 2 | TDAD skill, https://github.com/pepealonso95/TDAD @ `73d1234d`; `tdad/SKILL.md` 2.1 KB, declares MIT (GitHub detects no repo license) | Distinct capability: regression-test selection from a prebuilt map; matches S11 | Python only; needs the `tdad` package and an index prepared in the snapshot (do not let the agent install it); evidence only on weak models; 17 stars; "never submit without running" rule |
| 3 (reserve) | Hypothesis agentic-PBT command, https://github.com/mmaaz-git/agentic-pbt @ `7ac6a15f`, `hypo.md` 12.9 KB (≈1,800 words) | Property-testing alternative to E09 with a paper behind it (S13) | No license detected; bug-hunting (Validator-like) goal; forces a todo list; Python only. Better source of a 3-line PBT instruction (S12) than a skill to load |

Rejected: slowdini/slow-powers (@ `163d2877`, MIT; eval-backed but its debugging and verification skills carry "iron
law" gates, skill prerequisites, review and hand-off phases). Recommendation: E10 = ponytail; TDAD only on Python tasks
with regression risk.

## 7. Testable per-model hypotheses (all are hypotheses; basis shown)
| id | Model | Hypothesis | Basis | Test | Falsified if |
|---|---|---|---|---|---|
| S-H1 | Sonnet | E00 already runs a real check before claiming done in ≥90 % of cells; E07/E08 add cost, not success | A1 VEND | E00 vs E07 on mixed tasks; mechanical claim-vs-command check | E00 skips checks often, or E07 raises success or lowers false claims clearly |
| S-H2 | Sonnet | E00 adds unrequested tests/docs/files; the A1 stop paragraph reduces diff size without losing hidden-test passes. S8 suggests the code part may already be lean | A1 VEND, S8 EXP | E00 vs E01(+paragraph); files and lines outside need | E00 diffs are already minimal, or success drops |
| S-H3 | Sonnet | Strict TDD (E03) raises tokens ≥25 % with no success gain; behavioural TDD (E04) costs less than E03 | S6, S11 | testing and regression tasks | E03 resolves more or regresses less |
| S-H4 | Sonnet | Extra "anticipate everything" or rigid self-review lowers or leaves unchanged success at high effort | S7, S8 | §16 self-review arm, diff-only version | paired success up with acceptable cost |
| S-H5 | Sonnet | Part of any skill effect is length: an equal-length irrelevant skill moves success/tokens comparably | S1 (Sonnet 4) | finalists vs length-matched control | control is flat while skill moves |
| S-H6 | Both | Two or three repo validation lines (exact test command, flags) beat generic process prose on tokens and setup failures | L3, S5, S10 | E00 vs E00+facts on tasks with non-obvious test commands | setup-failure calls do not drop |
| S-H7 | Both | A "task/code wins over stale instructions" sentence prevents out-of-scope rewrites when repo instructions are stale | S9 | planted-conflict tasks, with/without | no difference |
| S-H8 | Both | Property instruction helps only algorithm/geometry/rounding tasks; elsewhere pure overhead; some failures come from wrong properties | S12, S13 | E09 on pertinent tasks plus 2 non-pertinent | gains elsewhere or none on pertinent |
| S-H9 | Both | Debug skills (E05/E06) matter only on indirect-cause, state or concurrency bugs; neutral or costlier on easy reproducible ones | no direct evidence; S2 failure patterns | split debug tasks by type | uniform gain or none anywhere |
| T-H1 | Terra | E00 writes few new tests (base prompt); on tasks that require a regression test it misses more often than Sonnet | L2 OBS, A1 | testing family E00 | Terra adds adequate tests when asked by the task |
| T-H2 | Terra | E03 collides with the base prompt: low adherence or extra cost, no success gain; E04 is less conflicting | L2, O2 | E03/E04 vs E00; measure red-before-green order | full adherence and higher success |
| T-H3 | Terra | E07/E08 and autonomy prose are redundant (already native) | L2 | E00 vs E07 | premature stops or false claims drop clearly |
| T-H4 | Terra | Skills containing approval, plan or "ask first" gates cause stops in headless runs more than in Sonnet | O2 family VEND | count stops and cite causing line | no stops |
| T-H5 | Terra | Terra high resolves fewer hard tasks than Sonnet high, leaving more room for focused skills; or it is more distracted by them (direction unknown) | O3/O4 positioning; S2 vs S1 | baseline gap, then paired deltas | no baseline gap |

Not supported by any source and therefore not hypothesized: any claim about Terra context retention on long tasks,
test quality or error recovery. Baseline E00 must measure these first.

## 8. Implications for the campaign
**Controls to add before M3/M4**
- Assert model, effort, loaded instruction files, listed skills and skill invocation from each transcript. A skill arm
  where the skill never loaded is a delivery result, not a content result. Decide forced vs on-demand loading up front.
- Instruction parity: Claude prefers `CLAUDE.md` over `AGENTS.md`; Codex reads `AGENTS.md` and caps it at 32 KiB.
  Exclude managed and user instruction files in both harnesses and probe for it.
- Keep one skill per arm and no look-alike bundled skills (S15).
- State "no human is available" identically in every arm, including E00.
- Add metrics: pass-to-pass regressions, unneeded-hunk check (revert and rerun, S8), claim-vs-executed-check,
  validation setup failures, skill-caused stops. Hide the Executor's closing message from LLM judges (S17).
- Literature effect sizes (a few pp to about 16 pp) sit mostly below the planned 25 pp resolution: expect
  inconclusive success results and pre-register cost and hygiene as the likely separable outcomes.
- Prices for the ledger (per M tokens): Terra input 1, cached 0.05, cache write 1.25, output 5, higher above 272k
  input [O1]; Sonnet 5.5 input 2, cache read 0.20, write 2.50 (5 min) / 4 (1 h), output 10 [A14].

**E02–E10: redundant or risky** (content of external skills is the other agent's audit; this is literature only)
| Config | Judgement | Reason and suggestion |
|---|---|---|
| E02 Karpathy | Overlaps E01 and A1/A4 scope text | Screen E01 first; keep E02 if its audit shows distinct, non-conflicting rules; check for "ask first" gates |
| E03 Strict TDD | High risk, especially Terra | S6, S11, L2. Screen on testing/regression only; early stop on cost without gain |
| E04 Behavioral TDD | Same family as E03 | Keep as the lighter contrast |
| E05 / E06 Debuggers | Likely mutually redundant; reproduce-first can over-abstain (S14) | Only debug tasks of the harder types; drop the weaker after screening |
| E07 Verification-before-completion | Probably redundant for both | Cheap screen judged on false-success claims, not only success |
| E08 ECC verification loop | Most redundant and likely costly; conflicts with Terra "do not repeat passing checks" | Candidate for discard at Phase A if the audit confirms fixed multi-phase loops |
| E09 PBT | Narrow; confounded if the property library is absent (dependency install) | Preinstall in the snapshot for all arms; pertinent tasks only; check property validity |
| E10 ponytail | Third family-A arm | Run only if E01/E02 show a scope problem exists in E00; otherwise skip |

§16 experiments with the best evidence per cost: validation facts (S-H6), Claude short vs full system prompt, stale
instruction precedence (S-H7), positive vs prohibition wording (A2 favors positive for verbosity; S1 favors
anti-pattern rules: genuinely open).

## 9. Not verified
- OpenAI launch post for GPT-6.1 (URL guessed returned 404) and any official coding benchmark for Terra; third-party
  blog figures seen only in search results are not used.
- Whether the L2 base prompt is byte-identical to what codex-cli 0.172.0 sends; the Claude Code system prompt itself.
- Effort levels used in S7, S8, S9; peer-review status of most preprints; no artifact re-run.
- Vendor "no measurable loss/change" claims (A1, A7): no public data.
- Peer-reviewed evidence specific to these two models: none found. Searches were not exhaustive.
- ponytail per-task tables and its main `skills/` copy; TDAD and agentic-PBT code beyond the files named.

## Sources
Anthropic (VEND): A1 platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5 ·
A2 …/prompt-engineering/prompting-claude-sonnet-5 · A3 code.claude.com/docs/en/model-config ·
A4 …/prompt-engineering/claude-prompting-best-practices · A5 code.claude.com/docs/en/memory ·
A6 code.claude.com/docs/en/best-practices · A7 claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models ·
A8 code.claude.com/docs/en/skills · A9 platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices ·
A10 claude.dev/blog/how-the-claude-code-team-thinks-about-verification/ · A11 code.claude.com/docs/en/cli-reference ·
A12 code.claude.com/docs/en/env-vars · A13 platform.claude.com/docs/en/build-with-claude/effort ·
A14 claude.dev/blog/building-with-claude-sonnet-5-5/

OpenAI (VEND): O1 developers.openai.com/api/docs/models/gpt-6.1-terra ·
O2 developers.openai.com/api/docs/guides/latest-model/gpt-6-astra · O3 developers.openai.com/api/docs/guides/model-selection ·
O4 learn.chatgpt.com/docs/models · O5 developers.openai.com/api/docs/guides/latest-model ·
O6 learn.chatgpt.com/docs/agent-configuration/agents-md · O7 learn.chatgpt.com/guides/prompting-gpt-6-2-astra ·
O8 learn.chatgpt.com/docs/build-skills · O9 learn.chatgpt.com/docs/config-file/config-reference ·
O10 learn.chatgpt.com/docs/config-file/config-advanced

Papers (EXP): `https://arxiv.org/abs/<id>` with the ids in §4. R4: hypothesis.works/articles/claude-code-plugin/ (VEND/ANEC).
