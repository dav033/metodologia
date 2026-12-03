# REQ-038 skill catalogue and static audit (2026-12-03)

Scope: BRIEF §5, §6, §7 and the configuration list of §9. Static reading only. Nothing downloaded was executed, installed or sourced. No model run backs any compatibility statement here.

## 0. Method and limits

- Shallow clones (partial and sparse for the large or alternative ones) in the private work area `req038-executor/skills/repos/`, with git hooks and symlinks disabled. Total with payloads: about 50 MB.
- Token counts are **estimates: characters / 4**. They are not tokenizer measurements. M3 should record real input-token deltas against E00.
- Popularity figures are GitHub API values on 2026-12-03 and are not evidence of effect.
- A text scan of the candidate skill directories (128 text files) found no hidden or bidirectional Unicode characters. Its risky-string patterns matched only two defensive lines in ECC `tdd-workflow`.
- Payload directories contain no `CLAUDE.md` or `AGENTS.md`. Observed during the audit: Claude Code auto-loaded a nested `CLAUDE.md` from a clone after a file in that tree was read (its content was only a pointer to `AGENTS.md`). Keep clones and unrelated payloads invisible to experimental sessions.

**Not read in full** (declared so no claim rests on it): Superpowers `writing-skills`, `subagent-driven-development/SKILL.md` and its prompts, `requesting-code-review/SKILL.md`; ECC `frontend-patterns`, `backend-patterns`, `api-design` (headings only), `bun-runtime` (start only), `scripts/lib/{utils,package-manager}.js` (partial plus grep); Vercel `composition-patterns/AGENTS.md` and non-React skills (main file or its start only); smallest-complete `elegant-architecture.md`, `evidence-calibrated-testing.md`, `casebook.md`; addyosmani `test-driven-development`, `code-simplification` (partial), shared references; Trail of Bits plugins other than `property-based-testing` and `patching-bugs` (descriptions and sizes), and its eval shell scripts (grep only); ponytail sub-skills and most hook code.

## 1. Sources pinned

| Repository | Commit | Commit date | License | Stars |
|---|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) (plugin 7.0.2) | `22f0b463e7a5e579904dd6211a520321035526f7` | 2026-11-03 | MIT | 332k |
| [mattpocock/skills](https://github.com/mattpocock/skills) (1.3.2) | `58af1d77d729302e277e034758973e42561a63f8` | 2026-12-03 | MIT | 339k |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) (2.2.3; repo and `skills/<name>/` paths verified) | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | 2026-11-19 | MIT | 316k |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `2c606141936f1eeef17fa3043a72095b4765b9c2` | 2026-04-20 | MIT declared; no LICENSE file | 238k |
| [trailofbits/skills](https://github.com/trailofbits/skills) (PBT plugin 1.2.3) | `149d7b21f4067765b82e67029730b42d228ef4b4` | 2026-11-12 | CC-BY-SA-4.0 | 8.6k |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `5a37a6329fbad3666c3207392a6a7c0110e92efb` | 2026-11-20 | MIT declared in README; no LICENSE file | 35k |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) (5.3.3), alternative | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` | 2026-11-22 | MIT | 204k |
| [alexei-led/coding-posture](https://github.com/alexei-led/coding-posture), alternative | `49b0b9093b532e4a2598a4f40395eb40179ecec9` | 2026-11-13 | MIT | 16 |
| [JetXu-LLM/smallest-complete](https://github.com/JetXu-LLM/smallest-complete), alternative | `5f8a928082ff3f5e1e9d7c6b5f7142b4b95b8826` | 2026-10-17 | MIT | 11 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), alternative | `57d90c8b288b6d87787e6451f24af6e095ef4488` | 2026-12-02 | MIT | 122k |

## 2. Verdicts

| Config | Skill | Family | Main / refs (est. tokens) | Verdict | Screen on |
|---|---|---|---|---|---|
| E02 | karpathy-guidelines | A (+E) | 626 / 0 | **Keep, trimmed** (588) | general implementation |
| E03 | superpowers test-driven-development | B | 2389 / 2053 | **Keep, trimmed** (2363 / 2046); strict arm, lower priority | testing tasks |
| E04 | mattpocock tdd | B | 905 / 924 | **Keep, trimmed** (789 / 924) | testing tasks |
| E05 | superpowers systematic-debugging | C | 2376 / 4871 | **Keep, trimmed** (1963 / 3812) | debugging tasks |
| E06 | mattpocock diagnosing-bugs | C | 2165 / 328 | **Keep, trimmed** (1942 / 0) | debugging tasks |
| E07 | superpowers verification-before-completion | D | 900 / 0 | **Keep, trimmed** (823); low expected delta | all families |
| E08 | ECC verification-loop | D | 992 / 0 | **Discard** | none |
| E09 | trailofbits property-based-testing | B (+F algorithms) | 1071 / 4163 (+3800 maintainer README) | **Keep, trimmed** (1070 / 4163) | property-eligible tasks only |
| E10 | ponytail | A | 874 / 0 | **Selected, trimmed** (748) | general implementation |

E02, E10 (and the E01 own instructions) are one family: separate arms, never loaded together. Same for E03/E04/E09 and E05/E06.

Trimmed results must be labelled as `E0X-trimmed`: trims delete (or minimally reword) human-approval, coordination, cross-skill and architecture text. Originals are kept for ablation. Exact edits are in each `TRIM.diff`.

## 3. Candidate records (E02–E10)

Common to all unless stated: tools needed are only native read/edit/shell; no network, credentials or extra permissions; no dependency installation. Model compatibility is **format-level only**; behaviour on `claude-sonnet-5-5` and `gpt-6.1-terra` is untested.

### E02 karpathy-guidelines — `skills/karpathy-guidelines/SKILL.md`
- **Purpose / behaviour targeted:** reduce silent assumptions, over-engineering, drive-by edits, unverifiable goals.
- **Cost:** 626. `EXAMPLES.md` (~3.7k) and root `CLAUDE.md` (~586, near-duplicate) are not referenced by the skill and are not included.
- **Dependencies / scripts:** none / none.
- **Mandatory:** surface assumptions; minimum code; no unrequested features, abstractions or configurability; touch only what is needed; remove orphans you created; define verifiable success criteria and loop. **Optional:** self-declared "for trivial tasks, use judgment"; brief step/verify plan on multi-step tasks.
- **Human approval:** "If uncertain, ask", "present them - don't pick silently", "stop... Ask". In a headless Executor this can end a run with a question.
- **Forced TDD:** soft ("fix the bug" becomes "write a reproducing test"). **Planning:** short only. **Coordination:** none.
- **Overlap:** E10, E01, native scope discipline of both harnesses (hypothesis); hygiene (family E).
- **Role overlap / contradictions:** asking vs. autonomous completion; "no error handling for impossible scenarios" depends on judging impossibility.
- **Risks:** under-implementation; stalls on ambiguity. **Published effect evidence:** none found (derived from a social post; README success signals are qualitative). EXAMPLES.md itself shows planning and clarification dialogues unsuited to this role.
- **Trim:** drop the three ask/stop lines.

### E03 test-driven-development (Superpowers)
- **Purpose:** force RED-GREEN-REFACTOR for every feature, fix, refactor or behaviour change.
- **Files:** `SKILL.md` + `writing-good-tests.md` (read it "when writing or changing any test", so effectively always loaded: ~4.4k total).
- **Dependencies:** `superpowers:writing-skills` pointer (not included). Needs a runnable test command.
- **Mandatory:** failing test before production code; watch it fail and pass; delete code written first; run the project's whole suite and name every failure; checklist of boxes. **Optional:** almost none.
- **Human approval:** exceptions (prototypes, generated code, config) "ask your human partner"; "no exceptions without permission". **Forced TDD:** yes, absolute. **Planning / coordination:** none.
- **Overlap:** E04, E09; verification (full suite, pristine output) overlaps E07; "minimal code" overlaps A.
- **Contradictions:** checklist "every new function/method has a test" vs. reference "trivial code... earns none"; listed exceptions vs. "No exceptions"; REFACTOR inside the loop vs. E04 which excludes it.
- **Risks:** trivial tests, token and time inflation, destructive "delete means delete" of the agent's own work, whole-suite runs that may not fit task budgets or sandbox services.
- **Evidence:** repository describes a separate behaviour-eval lab (not audited); no with/without effect on code correctness found in this repository.
- **Trim:** remove the three permission clauses and the `writing-skills` pointer. The strictness stays: it is the hypothesis (§16 strict vs. contextual TDD).

### E04 tdd (Matt Pocock)
- **Purpose:** keep tests behaviour-based at public seams, avoid tautological and implementation-coupled tests, work in vertical slices.
- **Files:** `SKILL.md`, `tests.md`, `mocking.md`, `agents/openai.yaml`. Not included: `codebase-design` (conditional call; ~1.5k + 1.3k refs, architecture, its `DESIGN-IT-TWICE.md` spawns 3+ sub-agents) and `code-review` (pointer; Validator).
- **Description triggers** only on "test-first / red-green-refactor / integration tests": native auto-invocation would often not fire, so load it explicitly.
- **Mandatory:** red before green; one slice at a time; tests only at pre-agreed seams. **Optional:** reading `GLOSSARY.md` / ADRs if present.
- **Human approval:** "No test is written at an unconfirmed seam" — blocking in headless runs. **Forced TDD:** yes once active. **Planning:** list seams. **Coordination:** none in the skill itself.
- **Overlap:** E03 (test quality sections are close). **Contradiction:** with E03 on refactoring. `mocking.md` nudges interface redesign for mockability (scope risk).
- **Evidence:** none found.
- **Trim:** agent chooses seams itself; remove both cross-skill references. The mockability design section of `mocking.md` is kept as part of the technique; candidate for ablation.

### E05 systematic-debugging (Superpowers)
- **Purpose:** root cause before fix; four phases; single hypothesis, one variable.
- **Files:** `SKILL.md` + `root-cause-tracing.md`, `defense-in-depth.md`, `condition-based-waiting.md` + `.ts` example, `find-polluter.sh`.
- **Scripts:** `find-polluter.sh <path> <pattern>` runs `npm test <file>` per matching test file and stops at the first that creates the path. No deletion or network; it does execute project tests and assumes `npm`. The `.ts` file imports types from another project and is illustrative only.
- **Dependencies:** `superpowers:test-driven-development`, `superpowers:verification-before-completion` (not included: other families).
- **Mandatory:** finish phase 1 before any fix; failing test before fix; after 3 failed fixes stop. **Optional:** supporting techniques.
- **Human approval:** "ask for help"; "discuss with your human partner" after 3 fixes. **Forced TDD:** for fixes. **Architecture:** question/refactor architecture after 3 failures (out of role).
- **Over-engineering:** `defense-in-depth.md` demands validation "at EVERY layer" plus permanent debug logging — conflicts with minimal change and hygiene. "No root cause" path adds monitoring.
- **Overlap:** E06 (**contradiction:** one hypothesis here vs. 3–5 ranked hypotheses there); E07; native debugging.
- **Risks:** instrumentation left behind (no explicit cleanup phase); example prints environment and keychain state (macOS, irrelevant here).
- **Evidence:** pressure-scenario files exist in `tests/`; no published effect size found.
- **Trim:** remove help/approval/architecture text, sibling-skill calls, monitoring line, `defense-in-depth.md` and its mentions.

### E06 diagnosing-bugs (Matt Pocock)
- **Purpose:** build a fast red-capable feedback loop, minimise, rank hypotheses, instrument, regression-test, clean up. Covers performance regressions.
- **Files:** `SKILL.md`, `scripts/hitl-loop.template.sh`, `agents/openai.yaml`.
- **Scripts:** interactive `read` prompts for a human; would hang or be useless headless. No other effects.
- **Mandatory:** no hypothesising before a command has gone red; 3–5 falsifiable hypotheses; tagged debug logs and their removal; redact secrets. **Optional:** headless browser, fuzz, bisect, differential loops; glossary/ADR reading.
- **Human approval:** ask the user for environment/artifacts; show ranked hypotheses; HITL. **Forced TDD:** regression test before fix only where a correct seam exists. **Planning / coordination:** none; commit/PR message mention.
- **Overlap:** E05, E07, family E (strongest cleanup checklist among candidates). **Contradiction:** vs. E05 on hypothesis count and on reading code first.
- **Risks:** long loop-building on easy bugs ("be aggressive, refuse to give up"); `git bisect` is meaningless on single-commit snapshots; suggested curl/browser loops need a running service.
- **Evidence:** none found.
- **Trim:** remove all user-asking and HITL text and the script; report instead of "flag for next phase".

### E07 verification-before-completion (Superpowers)
- **Purpose:** no success claim without fresh, complete command output.
- **Files:** one. **Dependencies / scripts:** none.
- **Mandatory:** identify, run, read, verify, then claim; applies to any expression of success. **Optional:** nothing.
- **Human approval / TDD / planning:** none, except red-green revert check for regression tests. **Coordination:** rows about verifying delegated agents (out of role).
- **Overlap:** native verification of both harnesses (hypothesis: likely large), E03, E01. Multiplies verification runs; no proportionality clause.
- **Risks:** repeated full runs; extra tokens with no behaviour change. Targets the §14 "false success claims" metric.
- **Evidence:** none found with effect sizes.
- **Trim:** remove the delegation rows/block. Conditional commit/push/PR trigger wording is left in place (it grants no action).

### E08 verification-loop (ECC) — discard
- Six fixed phases: build, `tsc`, lint, tests with coverage (**80 % target**), "security" grep, diff review; PASS/FAIL "READY for PR" report; re-run "every 15 minutes"; refers to a `/verify` command and hooks that are not part of the skill; includes a deployment "target acceptance" section.
- **Defects for this campaign:** `grep -rn "sk-" / "api_key" .` walks `node_modules` and can copy secret-looking strings into transcripts; `git diff HEAD~1` fails on single-commit snapshots and would expose earlier history elsewhere; hardcoded `npm`/`pnpm` commands ignore project contracts; coverage target invites unrequested tests.
- **Reason:** what survives trimming (run checks, read diff) duplicates E07 and E01; security scanning and PR readiness belong to Validator/Integrator. The §16 "rigid vs. proportional verification" question is better answered with own, controlled wording.
- `.agents/skills/verification-loop` (Codex variant, ~870) differs: `head` instead of `sed`, no `pipefail`, `npx tsc` without `--no-install` (can fetch from network). No payload materialised.

### E09 property-based-testing (Trail of Bits)
- **Purpose:** write/review/triage property tests (Hypothesis, fast-check, proptest, Echidna...), avoid tautological and vacuous properties.
- **Files:** `SKILL.md` + 5 references loaded on demand (`generating`, `refactoring`, `reviewing`, `interpreting-failures`, `libraries`), `agents/openai.yaml`, an SVG, and a `README.md` of maintainer eval notes inside the skill directory.
- **Dependencies:** a PBT library already in the project. Without it the skill leaves the decision to the user.
- **Critical:** frontmatter **`effort: low`**. Its own README states this overrides the session effort in both directions while active. As shipped via Claude Code's skill mechanism it would break "High held constant".
- **Mandatory:** strongest supported property; avoid the two empty-test patterns. **Optional:** everything in references.
- **Human approval:** dependency addition and production refactors are "the user's call". **Forced TDD / planning / coordination:** none. `reviewing.md` is partly Validator-style.
- **Overlap:** E03/E04 on assertion quality; unique capability otherwise. Solidity content is irrelevant but only loads on demand.
- **Risks:** property tests where examples suffice; slow runs.
- **Evidence (vendor, reproducible harness, small):** README reports ablation on `opus`, 3 runs per arm: dependency-left-to-user case 0.50 with vs. 0.00 without; over-trigger guard Δ0. Defect detection on one fixture 4/4 at low effort, no published no-skill number for it. The authors state it is **not** shown to produce better property tests. Not our models.
- **License:** share-alike; any published adaptation needs attribution and CC-BY-SA.
- **Trim:** remove `effort`, replace "offer it to the user" with "do not add it", drop README and SVG. One "ask the maintainer" row remains in `interpreting-failures.md`.

### E10 ponytail (selected alternative)
- **Purpose:** smallest complete change: skip unrequested scope, reuse code/stdlib/installed deps, fix root cause after grepping callers, leave one small check for non-trivial logic, report what was skipped.
- **Files:** one `SKILL.md`. Not included: `ponytail-{audit,debt,gain,help,review}` and all hooks.
- **Scripts:** none in the payload. The plugin's hooks (SessionStart, SubagentStart, UserPromptSubmit) write flag/config files under the Claude config directory, can spawn a detached importer that reads past session transcripts and writes a ledger under `~/.config`. **Never install the plugin.**
- **Mandatory:** the ladder and "never cut" safety list. **Optional:** lite/ultra levels (ask the user to pick / push back).
- **Human approval:** only in lite level. **Forced TDD:** no; explicit "trivial changes need none". **Planning / coordination:** none.
- **Overlap:** E02, E01. **Contradictions:** vs. E03 test checklist; adds `shortcut:` code comments, which some repositories may not want; "can it be one line?" may trade readability.
- **Risks:** under-delivery on vague tasks (it deliberately ships the smallest version).
- **Evidence (author-run, reproducible harness):** 2026-10-07 agentic benchmark, Opus 5.5, default effort, 39 tasks x 5 runs, no shell. Against no skill: lines -53 %, cost -26 % [-36, -16], time -41 %; hidden checks 87/90 vs. 86/90 (**no correctness difference**); test present where needed 98 % vs. 68 %, but injected bugs caught where a test exists 69 % vs. 77 %; unneeded tests 45 % vs. 36 %. Limits: author-run, rules iterated against the same tasks, not our models or High effort, no debugging. An earlier run of theirs had a contaminated baseline and was superseded.
- **Why E10:** the only audited implementation skill with a published paired with/without agentic comparison including hidden checks; small; single file; no dependencies. This is a reason to test it, not proof of effect.
- **Trim:** same rules as upstream "full" mode, without session switching: drop `argument-hint`, the levels sentence, the activation paragraph and the Levels table (including its one-line "full" row).
- **Reserve:** coding-posture (below) if a multi-mode proportional arm is wanted.

## 4. Other candidates (not materialised)

| Skill | Est. tokens | Findings | Verdict |
|---|---|---|---|
| Superpowers `executing-plans` | 4565, plus TDD, debugging, verification, worktrees 1701, finishing 1932, reviewer prompt 1609 and 6 shell scripts | Needs a plan file, ledger, per-task commits, worktree creation (can commit `.gitignore`, run `npm install`), final reviewer subagent, merge/PR menu. Scripts write `.superpowers/sdd/` in the repo and run the given test command. Strong autonomy rules, but inseparable from planning/coordination | Discard (§5 condition not met) |
| Superpowers `using-superpowers` + hook | 795 | SessionStart injects "even a 1% chance... you ABSOLUTELY MUST invoke"; routes to brainstorming | Never load |
| mattpocock `implement` | 163 | `disable-model-invocation`; tickets, commits, calls `tdd` and `code-review` (1669, parallel subagents) | Discard |
| mattpocock `implement-spec` | 720 | Subagent orchestration, branches, merges, PRs | Discard |
| mattpocock `codebase-design`, `code-review` | 1517+1312; 1669 | Architecture; Validator | Out of role |
| ECC `tdd-workflow` | 5759 (Codex variant 3851) | 80 % coverage, unit+integration+E2E, checkpoint commits, evidence report files in `docs/` or `.claude/`, plan hand-off with user approval, needs ECC detector script outside the skill (reads/writes package-manager config), mock-heavy examples that conflict with its own advice | Discard |
| ECC `coding-standards` | 3190 + `rules/common/coding-style.md` ~847 | Generic conventions; "ALWAYS immutability", API envelope and file-layout opinions can override project conventions; routes to sibling skills (~10k more) | Discard |
| Trail of Bits `patching-bugs` (+ `reproduce-bug`, `validate-bug`, `prove-patch`) | 1806 + 725 + 484 + 1119 | Multi-agent pipeline with records, manifests, `uv` scripts, commits, independent prover | Discard (orchestration/Validator) |
| Trail of Bits `sharp-edges`, `insecure-defaults`, `post-patch-validation`, `regression-hunt`, `mutation-testing` | 2953+ | Audit/validation tooling | Out of role |
| Trail of Bits `modern-python` | 2481 | Project tooling migration; hook prepends PATH shims that intercept `python`/`pip` | Discard |
| Vercel `react-best-practices` | 1813; compiled `AGENTS.md` 27053 (read in full) | 70 React/Next performance rules; permissive otherwise; suggests new dependencies (`swr`, `better-all`, `lru-cache`) and many micro-optimisations that risk scope creep; impact figures are unsupported claims in the file | Not now. Possible family-F arm only for React performance tasks |
| Vercel `composition-patterns` | 721 + 5651 | Component architecture | Excluded (architecture) |
| Vercel `web-design-guidelines`, `react-view-transitions`, `writing-guidelines`, `react-native-skills` | — | Design review, animation, prose, other platform | Excluded |
| Vercel `deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize` | — | Deploys; token skill greps `.env` and exports secrets; optimize needs an authenticated account | Excluded; never load |
| coding-posture | 2153 | One file, proportional modes (debug, fix, test-first, refactor, migrate...), explicit scope limits; asks only when material; spans A–D so it cannot isolate one family; eval harness present, no published results found in files read | Reserve alternative for E10 |
| smallest-complete | 5705 + refs (~14k in all) | Heavy; delegation and long-task coordination; states it has no published efficacy figures | Discard |
| addyosmani `incremental-implementation` / `debugging-and-error-recovery` / `code-simplification` / `test-driven-development` | 2333 / 2737 / 3418 / 4189 | Commit per slice, feature flags, shared references and sibling skills; debugging is redundant with E05/E06 | Discard |
| Other ECC skills (328 total) and other mattpocock skills | — | Surveyed by name only; not audited | Not evaluated |

## 5. Capability classification (§7)

| Capability | Surviving | Rejected or parked |
|---|---|---|
| A implementation discipline | E02, E10 | coding-posture (reserve), smallest-complete, addyosmani incremental/simplification, mattpocock implement, ECC coding-standards |
| B testing | E03 (strict TDD), E04 (behavioural TDD), E09 (properties) | ECC tdd-workflow, addyosmani TDD |
| C debugging | E05 (phased root cause), E06 (feedback loop) | addyosmani debugging, patching-bugs |
| D verification | E07 | E08 |
| E hygiene | no dedicated skill found; partial in E02 §3, E10, E06 phase 6 | cover in E01 own instructions |
| F specialisation | E09 (algorithms, serialisation) | Vercel React (parked); security skills are Validator; no suitable persistence/integration skill found |

## 6. Cross-skill conflicts to remember in ablation and combination

- Hypotheses: E05 one at a time vs. E06 3–5 ranked first.
- Refactoring: E03 inside the TDD loop vs. E04 outside it.
- Tests for trivial code: E03 checklist requires per-function tests; E03 reference and E10 say none.
- Verification: E07 fresh full runs vs. proportional policies (coding-posture, §16).
- Scope: E05 defense-in-depth (untrimmed) vs. E02/E10 minimal change.

## 7. Codex (gpt-6.1-terra) compatibility: what has to change

None of the surviving skills needs a Claude-only tool after trimming. To keep arms comparable across harnesses:

1. **Load explicitly, identically.** Strip YAML frontmatter, add the `SKILL.md` body to the Executor instructions (Claude: system prompt/agent definition; Codex: developer instructions in an isolated `CODEX_HOME`), copy the skill directory read-only outside the repository, and add one harness line giving its base path so relative references resolve. This does not measure auto-triggering; test that later (§16).
2. If native skill discovery is used instead, place the directory in the isolated Codex skills location (verify location and invocation with the installed CLI in M3), never in the real `~/.codex` or inside the repository. `agents/openai.yaml` is the Codex metadata where present (E04, E06, E09); Superpowers E03/E05/E07, E02 and E10 have none and need none to load.
3. Do not assume Codex honours Claude frontmatter (`effort`, `argument-hint`, `disable-model-invocation`). Stripping it also removes the E09 effort pin in Claude.
4. Originals only: "Skill tool" calls (E04), `superpowers:` names (E03, E05), "your human partner" wording (E03, E05, E07) have no Codex equivalent; trimmed variants remove the actionable ones. The quoted "human partner" phrasing left in trimmed text is descriptive.
5. ECC ships separate `.agents/` variants whose content differs from the Claude ones; irrelevant while ECC is discarded.

## 8. Payloads

Private: `req038-executor/skills/payloads/E0X/` (unmodified copy, `LICENSE` where the repository has one, `SOURCE.json` with repo, commit, path, license, SHA-256 and size per file) and `payloads/E0X-trimmed/` (variant, `TRIM.diff`, own `SOURCE.json`) for E02–E07, E09, E10. Load only the skill subdirectory, not `SOURCE.json`, `LICENSE` or `TRIM.diff`. Both E05 variants include the shell script `find-polluter.sh` (copied without running; the executable bit is not preserved); the E06 original includes the interactive template. All 50 payload files were checked against their `SOURCE.json` hashes, and original copies byte-for-byte against the clones.

## 9. Open points

- Whether the screen uses trimmed variants only (recommended) or also originals.
- E09 needs a PBT library in the task snapshot's dependencies, provisioned identically for E00; otherwise E09 can only write example tests.
- E03 and E07 demand broad/fresh runs; task budgets and available services must allow them for both arms.
- Superpowers behaviour evals (separate repository) were not audited; external research evidence (§4) is outside this document.
