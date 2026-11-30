# Research: reusable agent skills for Planner v0.1

Date: 2026-11-23. Method: `gh api repos/...` (raw SKILL.md, LICENSE, releases) and the web-fetch agent for agentskills.io.
Everything below was read in this session; items not read are marked **NOT READ**.

## 1. Sources and state

| Repo | Version | License | Last push | Evidence |
|---|---|---|---|---|
| obra/superpowers | latest release `v7.0.2` (2026-11-03); tags v7.0.2, v7.0.1, v7.0.0 | MIT, `Copyright (c) 2025 Jesse Vincent` | 2026-11-03 | `gh api repos/obra/superpowers`, `/releases/latest`, `/contents/LICENSE` |
| addyosmani/agent-skills | latest release `0.6.17` (2026-11-18); `plugin.json` version 0.6.17 | MIT, `Copyright (c) 2025 Addy Osmani` | 2026-11-18 | `gh api repos/addyosmani/agent-skills`, `/releases/latest`, `/contents/LICENSE`, `/contents/plugin.json` |

- superpowers skills (15) at `skills/`: brainstorming, diagnosing-superpowers, dispatching-parallel-agents, executing-plans, finishing-a-development-branch, receiving-code-review, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans, writing-skills.
- agent-skills (26) at `skills/`: accessibility-engineering, api-and-interface-design, browser-testing-with-devtools, ci-cd-and-automation, code-review-and-quality, code-simplification, constraint-driven-development, context-engineering, debugging-and-error-recovery, deprecation-and-migration, documentation-and-adrs, doubt-driven-development, frontend-ui-engineering, git-workflow-and-versioning, idea-refine, incremental-implementation, interview-me, observability-and-instrumentation, performance-optimization, planning-and-task-breakdown, security-and-hardening, shipping-and-launch, source-driven-development, spec-driven-development, test-driven-development, using-agent-skills. Plus top-level `agents/` (accessibility-auditor, code-reviewer, security-auditor, test-engineer, web-performance-auditor), `commands/*.toml`, `references/` (incl. `definition-of-done.md`, `orchestration-patterns.md`).
- Both repos' SKILL.md files use only `name` + `description` frontmatter (seen in every file read), so they already conform to the agentskills.io format.

## 2. SKILL.md format (https://agentskills.io/specification, + /what-are-skills)

- Skill = directory with at minimum `SKILL.md` (YAML frontmatter + Markdown body). Optional: `scripts/`, `references/`, `assets/`, any other files.
- `name` (required): 1-64 chars; lowercase alphanumerics and hyphens; must not start/end with `-`; no `--`; **must match the parent directory name**.
- `description` (required): 1-1024 chars, non-empty; should say what the skill does AND when to use it.
- Optional: `license` (name or bundled-file reference), `compatibility` (<=500 chars, only if env requirements), `metadata` (string->string map), `allowed-tools` (space-separated, **experimental**, support varies by agent).
- Body: no format restrictions; recommended: steps, examples, edge cases.
- Progressive disclosure: (1) name+description ~100 tokens loaded at startup; (2) body <5000 tokens recommended on activation; (3) `scripts/references/assets` on demand. "Keep SKILL.md under 500 lines"; references one level deep from SKILL.md.
- Validation: `skills-ref validate ./my-skill` (https://github.com/agentskills/agentskills/tree/main/skills-ref) — **repo not read**, only named by the spec page. `https://agentskills.io/llms.txt` exists but was not fetched.
- Minor spec inconsistency: `name` says "unicode lowercase alphanumeric" but lists only `a-z0-9`.
- Measured against the limits: all 10 skills read below have descriptions <=~600 chars (OK, <1024). Line counts: superpowers executing-plans 323, subagent-driven-development 339, brainstorming 316, writing-plans 204, verification 120; addy interview-me 235, spec-driven 307, planning 259, context-engineering 353, doubt-driven 245. Only executing-plans/SDD/brainstorming/context-eng/spec-driven are near or above ~300 lines; all are <500, so size-compliant, but well above the ~5000-token body recommendation in several cases (not measured in tokens).

## 3. Skill summaries (procedures)

### obra/superpowers — `skills/brainstorming/SKILL.md` (+ `builder-check-prompt.md`, `visual-companion.md`, `scripts/`)
- Gate: first ask "what do I know about what they want and why?". If everything is in the request, just do it; if something non-trivial is missing, converse.
- Mandatory order before implementing: (1) lay out approaches in their own message and have the human pick; (2) write the design doc; (3) get approval; (4) invoke writing-plans.
- "Look Before You Ask": read project/context first; never ask what the project already answers.
- First message: echo request back (~200 words), report findings that change the ask (constraint, conflict, cheaper path), ask one open question about the "why" (no options attached until the why is known), then, once known, sketch concrete choices with trade-offs and a pick.
- Questions only when the answer changes what gets built; one at a time; "state your call + reason as a proposal" otherwise.
- Ground to cover: kind of thing, why now / success, goals / non-goals / anti-goals, prior art, current state.
- Play back each understood chunk (200-300 words); only what the user said goes in as theirs, own fills labelled as proposals.
- Size the work (small change → short design; project → full design). Design doc: intent, goals/non-goals/anti-goals, constraints, approaches (2-3 with trade-offs, chosen one), decided parts, what is left to the builder. Saved to `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`.
- Builder check (projects): fresh subagent reads the doc with `builder-check-prompt.md` and reports only questions it could not answer without guessing; triage into answered / minor (mark as own call) / theirs (one batched message).
- `<HARD-GATE>`: nothing built until design approved. Contains a Red Flags table.

### obra/superpowers — `skills/writing-plans/SKILL.md`
- Plan for an engineer who has not seen the codebase; bite-sized tasks, DRY/YAGNI/TDD. Saves to `docs/superpowers/plans/YYYY-MM-DD-<feature>.md`.
- Scope check: if the spec spans independent subsystems, split into one plan each.
- Before tasks: file-structure map (one responsibility per file, follow existing patterns).
- Task right-sizing: smallest unit with its own test cycle worth a reviewer's gate; fold setup/docs into the task needing them.
- Mandatory header: Goal, Architecture, Tech Stack, Spec path, **Global Constraints** (verbatim from spec), **Review Focus** (5 input classes/failure modes the spec implies but no task tests; each gets a test in the owning task).
- Task structure: Files (create/modify/test), **Interfaces** (Consumes / Produces with exact signatures), steps with checkable result and `Expected:` output.
- "What a step contains": a step is done when exactly one reasonable implementation follows; no "TBD/handle edge cases"; no transcript of the code.
- Self-review (own checklist, no subagent): spec coverage, step scan, type consistency across tasks, Review Focus coverage, proportion (plan not several times longer than spec).
- Handoff: ask human to review; choose subagent-driven vs native execution with a recommendation.

### obra/superpowers — `skills/executing-plans/SKILL.md` (+ `scripts/`)
- Inline execution of an approved plan; no pauses between tasks; only four stops: irreversible/destructive op, security-sensitive action, side effect outside the worktree (merge/push/publish), plan so broken every path is a guess.
- Everything else is a **Ruling**: `Ruling: <decision> — <why> — <cost if wrong>` logged in a ledger.
- Setup: isolated worktree; per-plan workspace + **ledger** `progress.md` (first line names the plan; `Task N: complete` lines survive compaction); read plan + spec; **pre-flight scan** of interface conflicts between tasks (one ledger row per consumer/producer pair, or `Pre-flight: no shared interfaces`).
- Task loop: `scripts/task-start` (brief + BASE) → steps in order with TDD → compare each `Expected:` with real output → code wrong = systematic-debugging; plan wrong = rule + ledger → commit → **completion contract** (tests named exist and ran, final run passed, every Expected compared, every deviation has a Ruling) → `scripts/task-done` writes ledger line only if tests pass.
- Final: whole-branch review by a fresh reviewer on the most capable model (`requesting-code-review/code-reviewer.md`), re-grade by effect, Critical/Important → ONE fix pass with RED→GREEN each; Minor → ledger "deferred".
- Finish: list all `Ruling:` lines and deferred minors in the final message.

### obra/superpowers — `skills/verification-before-completion/SKILL.md` (120 lines)
- Iron law: no completion claim without fresh verification evidence in this message.
- Gate: IDENTIFY the command that proves the claim → RUN it fully → READ full output + exit code + failure count → VERIFY it confirms the claim → only then claim.
- Table claim → required evidence → insufficient evidence (e.g. "Requirements met" needs a line-by-line checklist, not "tests pass"; "Agent completed" needs the VCS diff, not the agent's report).
- Key patterns: red-green for regression tests; build ≠ linter; **requirements: re-read plan → checklist → verify each → report gaps**; agent delegation: check VCS diff, never trust the report.
- Red flags: "should/probably", premature satisfaction, partial checks.

### obra/superpowers — `skills/subagent-driven-development/SKILL.md` (+ `implementer-prompt.md`, `task-reviewer-prompt.md`, `re-review-prompt.md`, `references/{preflight,fix-loop,final-review,resuming,handling-reports,cannot-verify,batching}.md`, `scripts/`)
- Fresh implementer subagent per task, task review (spec compliance AND quality, both verdicts required), whole-branch review at end; never parallel implementers.
- Same ledger/workspace/four-stops/Ruling model as executing-plans; model-selection guidance (cheapest model for transcription tasks, most capable for final review; always set model explicitly).
- Dispatch contract: brief file path (exact values only there), global constraints, report file; implementer returns status DONE / DONE_WITH_CONCERNS / NEEDS_CONTEXT / BLOCKED; implementers never spawn subagents.
- Reviewer gets brief + report + diff package file; controller must not pre-judge findings ("do not flag" is forbidden).
- Fix loop with round cap and breaker (`references/fix-loop.md` — **not read**); `references/preflight.md` and `final-review.md` read (above).
- Relevance for us: a template for Explorer/Verifier subagent contracts; heavy for Planner v0.1 (execution-oriented).

### addyosmani/agent-skills — `skills/interview-me/SKILL.md` (235 lines)
- For underspecified asks; **not usable in non-interactive contexts** (explicit "Loading Constraints").
- Step 1 hypothesis in one sentence + confidence %, with reason if <70%.
- Step 2 one question at a time, each with a `GUESS:` attached (user reacts faster to a wrong guess).
- Step 3 detect "want vs should-want" answers (buzzwords, convention); probe: "If you didn't have to justify this to anyone, what would you actually want?".
- Step 4 restate: Outcome / User / Why now / Success / Constraint / **Out of scope** (non-negotiable).
- Step 5 needs explicit "yes" ("whatever you think", "sounds good" are not yes).
- Step 6 deliver and stop the turn. Stop test: can I predict the user's reaction to my next 3 questions (~95%).
- Includes Red Flags, Verification checklist.

### addyosmani/agent-skills — `skills/idea-refine/SKILL.md` (+ `frameworks.md`, `examples.md`, `refinement-criteria.md`, `scripts/idea-refine.sh`)
- Divergent/convergent ideation: "How Might We" restatement, 3-5 sharpening questions (AskUserQuestion), 5-8 variations via lenses (inversion, constraint removal, audience shift, simplification…), then converge and write a one-pager (Problem, Direction, Assumptions, MVP scope, Not Doing). Only first section read (≈190 lines of file read); rest NOT READ. Low relevance for Planner.

### addyosmani/agent-skills — `skills/spec-driven-development/SKILL.md` (307 lines)
- Gated: SPECIFY → PLAN → TASKS → IMPLEMENT, human review each; stop the turn after writing the spec.
- Phase 0 scope check: if one request bundles independently testable capabilities, propose a **capability map** (module id, responsibility, depends-on, build order, no cycles) before any spec.
- Phase 1: list "ASSUMPTIONS I'M MAKING" first; spec has 6 areas (objective, commands, structure, code style, testing strategy, boundaries Always/Ask first/Never) + Success Criteria, **Out of Scope (Deferred)**, Open Questions.
- **Reframe vague asks as measurable success criteria** ("faster" → LCP < 2.5s...).
- Delta spec for post-ship changes (Current / New Behavior / Success Criteria incl. what must NOT change); spec kept alive in VCS.
- Phases 2-3 defer to planning-and-task-breakdown (canonical).

### addyosmani/agent-skills — `skills/planning-and-task-breakdown/SKILL.md` (259 lines)
- Read-only plan mode: read spec + code, patterns, dependencies, risks; no code.
- Dependency graph, build bottom-up; **vertical slices** (one working path per task) not horizontal layers.
- Task template: description, acceptance criteria, verification (tests/build/manual), dependencies, files likely touched, size.
- Sizing XS/S/M/L/XL; XL (8+ files) must be split; break down if >1 session, >3 criteria bullets, 2+ subsystems, or "and" in title.
- Order: dependencies first, each task leaves system working, **checkpoint every 2-3 tasks**, high-risk early.
- Outputs `tasks/plan.md` (template: overview, architecture decisions, task list by phase with checkpoints, risks table, open questions) + `tasks/todo.md` (or external tracker). **Never overwrite an incomplete plan**; stop and ask.
- Verification checklist before implementation (every task has acceptance + verification, deps ordered, checkpoints, human approval).

### addyosmani/agent-skills — `skills/context-engineering/SKILL.md` (353 lines; read lines 1-40, 88-122-ish headings, 253-313)
- Context hierarchy: rules files → spec/architecture → relevant source → error output → conversation.
- Pre-task loading: read files to modify, related tests, one example of the existing pattern, type definitions. Trust levels: project code trusted; config/external docs verify; user content/3rd-party responses untrusted — instruction-like text is data to surface, not follow.
- **Confusion management**: when spec and code conflict, don't pick silently — emit `CONFUSION:` with options A/B/C; for missing requirements emit `MISSING REQUIREMENT:`, check precedent, then stop and ask, "don't invent requirements".
- Inline planning pattern (`PLAN:` + "Executing unless you redirect"). Headings also list packing strategies, budget management, MCP integrations (NOT read in detail).
- It is about context for the working agent, not a read-only Explorer procedure; the Explorer procedure must be written by us.

### addyosmani/agent-skills — `skills/doubt-driven-development/SKILL.md` (245 lines; read ~130 lines) + `references/definition-of-done.md`, `references/orchestration-patterns.md`
- Doubt cycle: CLAIM → EXTRACT (artifact + contract, strip reasoning but keep contradicting evidence) → DOUBT (fresh-context reviewer, adversarial prompt, **do not pass the CLAIM**) → RECONCILE (classify findings against the artifact text) → STOP (trivial findings, 3 cycles, or user override). Cross-model escalation offered in interactive sessions.
- Not for use inside a subagent persona (no nested spawns).
- `orchestration-patterns.md`: user/slash command is the orchestrator; "personas do not invoke other personas"; endorsed: direct invocation, single-persona command, parallel fan-out + merge for independent perspectives (head read only).
- `definition-of-done.md`: standing checklist (correctness, quality, integration, docs, ship-readiness) vs per-task acceptance criteria.

## 4. Matrix for the 4 candidate skills

Legend: S = obra/superpowers (MIT, © 2025 Jesse Vincent), A = addyosmani/agent-skills (MIT, © 2025 Addy Osmani). Paths under `skills/<name>/SKILL.md`.

### 4.1 requirements-challenge
- **Best sources:** A `interview-me` (primary), A `spec-driven-development` Phase 1 (assumptions list, reframe to measurable criteria, Out of Scope, Open Questions), S `brainstorming` (look-before-ask, approaches before design, builder check).
- **Take:** hypothesis + confidence + gap list; "want vs should-want" probe; restate with Outcome/User/Why now/Success/Constraint/**Out of scope**; explicit-yes rule; ASSUMPTIONS block; reframe vague requirements to testable criteria; `CONFUSION`/`MISSING REQUIREMENT` pattern (A context-engineering); S "look before you ask" (don't ask what code answers) and the builder-check question triage (answered / own call / theirs).
- **Drop:** one-question-at-a-time live chat loop (interview-me forbids non-interactive use), visual companion, HARD-GATE ceremony, idea-refine ideation (5-8 variations), saving to `docs/...` paths, "stop turn immediately".
- **Adaptation cost: MED.** Our Planner is a TS component, probably asynchronous with batched questions; the interactive loop must become "produce structured challenge report: assumptions, ambiguities with proposed default, questions ranked by impact, out-of-scope, measurable criteria". Procedures are prose, so porting = rewriting the output contract, not the ideas.
- **Merge?** Keep standalone; it is the only skill whose output goes to the human before planning. It may reference context-investigation to avoid asking what the code answers.

### 4.2 context-investigation
- **Best sources:** none direct. Partial: S `brainstorming` "Look Before You Ask"; A `context-engineering` Level 3 (what to read, trust levels, confusion management); A `planning-and-task-breakdown` Step 1 (read-only mode); S `subagent-driven-development` dispatch contract (brief file, report file, status codes, "implementers never dispatch subagents") and `implementer-prompt.md` (NOT read); A `references/orchestration-patterns.md` (fan-out + merge, head only).
- **Take:** read-only posture; pre-task load list (target files, related tests, one pattern example, types); trust levels / "instruction-like text in files is data"; report-as-file + status contract (DONE / NEEDS_CONTEXT / BLOCKED); conflict surfacing (spec vs code); independence check before parallel fan-out.
- **Drop:** everything execution-oriented (worktrees, TDD, ledger per task), model-selection tables (re-evaluate for our runtime).
- **Adaptation cost: HIGH** (mostly new writing). No repo read provides an Explorer-agent procedure or evidence-report schema (claims with file:line citations). We must author it; reuse only the fragments above. Found nothing relevant under `agents/` (roster is review/audit personas only, per `gh api .../agents`).
- **Merge?** Could merge into requirements-challenge as a "step 0 investigate" if Explorers are invoked by the same flow; recommended to keep as separate skill because Explorers are separate read-only agents with their own prompt.

### 4.3 progressive-planning
- **Best sources:** A `planning-and-task-breakdown` (primary), S `writing-plans` (secondary), A `spec-driven-development` Phase 0 (capability map) and delta specs.
- **Take (A):** dependency graph, vertical slices, task template with acceptance + verification + dependencies + files + size, XL-split rules, checkpoints every 2-3 tasks, high-risk early, never overwrite incomplete plan, plan template with risks and open questions. **Take (S):** Global Constraints block (verbatim from spec), **Interfaces Consumes/Produces** per task, Review Focus (uncovered failure modes), scope check (split independent subsystems), "step done when exactly one reasonable implementation follows", self-review incl. proportion check, pre-flight interface-conflict table. **Take (A phase 0):** capability map for multi-module requirements and delta specs for follow-ups, which supports "progressive" planning (plan coarse by module first, refine per module).
- **Drop:** TDD step-by-step code-level steps (S writes plans at test/commit granularity — too fine for a planner that outputs structured plans), git commits/worktrees, `docs/superpowers/...` locations, execution-method handoff question.
- **Adaptation cost: LOW-MED.** Both are close to our need; "progressive" (coarse → refined per milestone) is only implicit (A Phase 0 + checkpoints); we define the staged-refinement rule ourselves.
- **Merge?** Merge A planning + S writing-plans into one skill. Capability map goes in as the first stage.

### 4.4 plan-verification
- **Best sources:** S `verification-before-completion` (evidence gate; "requirements: re-read plan → checklist → verify each"), S `writing-plans` §Self-Review + `subagent-driven-development/references/preflight.md` (plan-level checks), A `planning-and-task-breakdown` §Verification checklist, A `doubt-driven-development` (fresh adversarial reviewer), A `references/definition-of-done.md`.
- **Take:** (a) plan self-review checklist: spec coverage, step scan (ambiguous or over-detailed), type/name consistency across tasks, uncovered failure modes, proportion; (b) pre-flight table: one row per producer/consumer pair, one row per task; "the scan is clean" without rows is not a scan; (c) evidence rule: no "plan verified" without running/recording each check (we run deterministic checks in TS: schema validity, dependency cycles, every requirement traced to a task, every task has acceptance + verification); (d) adversarial fresh-context reviewer given artifact + contract, **not** the author's claim, with stop rule (3 cycles); (e) "agent report ≠ evidence" for Explorer claims — verify cited files.
- **Drop:** code-test red-green (we verify plans, not code), review of diffs, cross-model CLI escalation (interactive only), model-selection tables.
- **Adaptation cost: MED.** Nothing in either repo verifies a *plan against requirements* as an independent skill; fragments exist (S self-review, S preflight). Much of it should be code (TS checks) plus a short reviewer prompt, rather than prose.
- **Merge?** Keep separate; it is the gate before "success". Needs a reviewer prompt distinct from the author's context.

## 5. Recommended minimum set

1. **requirements-challenge** — adapt A `interview-me` + A `spec-driven-development` Phase 1 + S `brainstorming` (look-before-ask, builder check). MED.
2. **progressive-planning** — merge A `planning-and-task-breakdown` + S `writing-plans` + A capability map. LOW-MED.
3. **plan-verification** — S `verification-before-completion` + S writing-plans self-review/preflight + A `doubt-driven-development`; implement mechanical parts as TS code. MED.
4. **context-investigation** — write ourselves, borrowing fragments (A context-engineering trust levels/confusion mgmt; S dispatch contract). HIGH; if budget is tight, ship v0.1 with Explorer instructions inline in the Planner prompt and skill later.

Do not adopt for v0.1: S `subagent-driven-development`, `executing-plans`, `finishing-a-development-branch`, worktrees (execution-side; our Planner stops at a verified plan); A `idea-refine`, `context-engineering` as a whole, `incremental-implementation`.

## 6. License obligations (both MIT)

- Text read in both LICENSE files: standard MIT ("Permission is hereby granted, free of charge… subject to the following conditions…"; the copyright notice and permission notice shall be included in all copies or substantial portions; software provided "AS IS"). Only the first lines/last paragraph were printed; standard MIT text assumed for the middle, verify with `gh api repos/<repo>/contents/LICENSE` before release.
- Verbatim copy or derived text ("substantial portions") must carry the copyright + permission notice. Recommended: keep upstream text in a `THIRD_PARTY_NOTICES.md` (or `LICENSE-obra-superpowers` / `LICENSE-addyosmani-agent-skills` inside each derived skill dir, referenced via the `license` frontmatter field per the agentskills spec) containing:
  - `Copyright (c) 2025 Jesse Vincent` + full MIT text (for anything derived from obra/superpowers).
  - `Copyright (c) 2025 Addy Osmani` + full MIT text (for anything derived from addyosmani/agent-skills).
- Suggested attribution line in each derived SKILL.md body (or `metadata`): `Adapted from obra/superpowers skills/<name> (MIT, © 2025 Jesse Vincent, v7.0.2) and addyosmani/agent-skills skills/<name> (MIT, © 2025 Addy Osmani, 0.6.17).` Pin versions/commit SHAs in the notice (SHAs not collected here).
- Ideas/procedures rewritten from scratch need no notice legally, but cite the inspiration anyway; verbatim phrases such as the Red Flags/Rationalizations tables fall under the notice requirement.
- Not checked: any CONTRIBUTING/trademark terms; patents; license of `skills-ref`.

## 7. Not fetched / open points

- `agentskills.io/llms.txt`, best-practices or client-implementation pages, `skills-ref` repo: not read.
- superpowers `implementer-prompt.md`, `task-reviewer-prompt.md`, `fix-loop.md`, `requesting-code-review`, `writing-skills`, `using-superpowers`: not read. agent-skills `idea-refine` (beyond ~190 lines), `code-review-and-quality`, `agents/*.md`, `incremental-implementation` body: not read.
- Commit SHAs of the two repos not recorded; pin before vendoring.
