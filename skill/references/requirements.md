> Owner override (2026-11-23, D-299/D-300): the current session executes the approved plan and may use short-lived subagents (references/subagents.md). The Scheduler, role profiles, methodology UI and remote API are retired. Keep file-based requirements, plans, approvals, engineering checks, memory and bitácora. Any legacy instruction below requiring those retired facilities is superseded.

# Requirements flow

Goal: turn a vague request into a spec precise enough that you can plan and build it without coming back to the
user. The user's time is the scarce resource — every question must earn its place.

## Entry and continuation revalidation (REQ-008)

At initial entry and `continue`, reread authoritative scope, requirements, limits, acceptance,
decisions and evidence. Retain settled decisions and approval when unchanged; ask only about
missing or contradictory material choices. A continuation checkpoint is not approval evidence.
Supervised child tasks inherit the approved contract: report drift to their orchestrator rather
than restarting the owner interview. Do not broaden permissions when recording a review.

During M1/M2 bootstrap, legacy plans keep their existing launch behavior. Opt in with PLAN
frontmatter `execution_contract: requirements-v1`, or record a snapshot (which also activates
enforcement). New-mode launch/run/handoff, including `--force` and resume, require the gate.
M2 owns default activation after terminal verification; do not claim the legacy path enforces it.

Run `bitacora.py --project <project> requirements-gate record REQ-NNN --review <review.json>`
after reviewing the live evidence; `requirements-gate check REQ-NNN` returns status/reasons and
exit 2 when revalidation is required. The JSON review requires nonempty strings `goal`, `scope`,
`requirements`, `limits`, `acceptance`, `approval` (each <=8000 characters), `evidence` (1–32
relative file paths resolved from the requirement directory, inside its project) and `unresolved` (0–32 decision or
contradiction descriptions, empty only when resolved). List entries are <=1000 characters;
source files and total persisted snapshot are bounded at 65536 bytes. Never include secrets or
full conversations; approval is a concise evidence reference, not a fabricated owner decision.

`REQUIREMENTS.json` schema 1 persists these facts, `reviewed_at` and SHA-256 fingerprints;
SPEC/PLAN are always included; canonical project `../../DECISIONS.md` is included when present. The
canonical decisions file is fingerprinted as a digest-only authority input in bounded-memory streaming;
it is not loaded as review evidence, while every explicitly supplied evidence source remains capped at
65536 bytes.
Additional authoritative files can be included as project-local evidence paths. PLAN/SPEC
status, task checkboxes and PLAN's `## Progress
log` prose and the generated `bitacora:status` block are operational; scope/task headings and
task lines remain fingerprinted. Keep new requirements outside Progress log. Missing/invalid evidence, unsupported versions, drift or
unresolved items fail closed. Removing the marker does not bypass an existing snapshot.
An unrelated DECISIONS addition triggers a conservative reread: refresh the snapshot while
retaining its approval reference if approved requirements are unchanged; do not ask again.

Public Python API: `bt_requirements_gate.record(rdir, review)` returns the stored snapshot;
`check(rdir)` returns `{status, reasons, snapshot}` with status `ready`, `needs_revalidation` or
explicit `legacy`; `require_ready(rdir)` raises `REQUIREMENTS_REVALIDATION_REQUIRED` on a blocked
gate; `entry_context(root, project)` renders safe entry diagnostics. T2 consumes the validated
snapshot returned by `check`, and must reject non-ready new-mode state before context creation.

If the user's goal directly matches a methodology capability that could change the approach or outcome, briefly
explain that capability in context before continuing. Avoid generic feature pitches and repeated explanations; see
[`self-improvement.md`](self-improvement.md).

## 1. Size the request

The interview is where questions belong: front-load them here so planning and execution can run without
interrupting the user. Not every request needs a full interview. Pick a track; when unsure, pick the heavier one.

| Track | When | What you do |
|---|---|---|
| **Quick** | One obvious change, no real decisions (rename, small bug with clear repro, copy change) | No interview. State your understanding in one line, log it in today's file, go build. |
| **Agile** | A mid-size technical change with a clear goal and few decisions (a contained feature, a bug with several causes, a refactor of one module) | No interview rounds and no PLAN.md. Write the objective and 2–5 acceptance criteria (one of them a command that can verify it) in today's log, ask only what blocks, then build directly or delegate single tasks (`delegate`, see `execution.md` §Agile). |
| **Standard** | A feature, a process change, anything with 2+ real decisions | Full flow below. |
| **Deep** | New product/system, cross-team process, money/security/data at stake, irreversible choices | Full flow + the extra lenses in §6 before closing. |

**Sizing is your call, made on your own and stated in one line** ("Standard: three decisions to settle"). Small and
clear → build it. Broad or with real decisions → interview, spec, plan in milestones. Unsure which → ask the user
one question about scope before anything else, then decide. Do not ask the user to pick the track.

The track (how much to specify) and the execution mode (how the work runs: `direct` in this session, `coordinated`
with a leader plus delegated tasks, or `scheduler`: `launch`/`handoff`) are different axes. Never start a scheduler run only because the track
is Deep, and never require an interview or a plan only because the work is delegated. Pick the mode from the plan:
a few hours or fewer tasks → direct/coordinated; days of independent work → scheduler.

## 2. Explore before asking

Finding facts is your job; making decisions is the user's. Before the first question:

- **Software:** read **every repo of the workspace** the request may touch (README, structure, related code, tests, configs), git log for the area, and the
  project's bitácora (`SUMMARY.md`, `ARCHITECTURE.md`, `DECISIONS.md`, `PENDING.md`). Inspect those sources directly in the current session.
- **Business / process:** read whatever exists — docs, spreadsheets, previous requirements, the bitácora — and, if
  useful, research the domain on the web (standard practice, regulations, competitors).

Never ask something you could have looked up. If a lookup is slow, send the questions that don't depend on it
meanwhile.

## 3. Coverage checklist

This defines "done". Keep it as a mental (or written) table, each topic marked **Clear / Partial / Missing /
Deferred**. Topics that don't apply are marked Clear with "n/a".

1. **Goal & problem** — what pain, for whom, why now; what success looks like (measurable when possible).
2. **Users / actors / stakeholders** — who uses it, who is affected, who approves.
3. **Scope** — what's in. Broken into capabilities or user stories.
4. **Out of scope** — what's explicitly NOT in (as important as scope; prevents creep).
5. **Flows & behavior** — main path, triggers, inputs → outputs. For processes: steps, handoffs, owners.
6. **Edge cases & errors** — empty, huge, invalid, concurrent, offline, partial failure, abuse, "what if X says no".
7. **Acceptance criteria** — how we'll verify it's done (Given/When/Then).
8. **Constraints** — tech stack, integrations, data, security/privacy, compliance, budget, people, tools.
9. **Priorities & phases** — MoSCoW; what's the MVP vs later.
10. **Timeline** — deadlines, dependencies on other work or people.

For business requirements also cover: KPIs, process owner, rollout/communication, what happens to the current way
of doing it.

When scope includes a user-facing UI/UX subplan, detect it during the interview and settle visual direction in
that same front-loaded round: audience, primary task, existing design system or brand, supported states and
accessibility constraints. Offer a recommended direction grounded in repository and owner evidence so the owner
can accept it directly; do not defer this decision to an implementer. When the project's `project.json` has no
`ui` key (a project built from scratch), the same round asks whether its UI is built from the component pool
`@bitacora/ui` — recommended «sí» (D-290) — and where its brand tokens live, if any (none: the pool's Catppuccin
default). A «sí» runs `bitacora.py components adopt <project> --role <ui repo role> [--from <tokens.css>]`: it
writes the opt-in and does the first sync, or the sync runs when `workspace add <role>` registers the repo later.
A «no» runs `components adopt <project> --off` (`"ui": {"sync": false}`), so it is not asked again. Existing
projects keep their explicit choice.

## 4. Ask in rounds

Think of the open decisions as a tree. A round contains the **frontier**: the questions whose prerequisites are
already settled. Questions that depend on an unanswered one wait for a later round — asking them now wastes the
user's time because the answer may make them moot.

- **Order by impact × uncertainty.** Scope and goal first; details last. Skip questions whose answer wouldn't change
  what gets built or how it's tested.
- **Max ~5 questions per round.** More than that and answers get sloppy.
- **On the collaborative flow (§8) the first rounds cover only what shapes the whole plan.** Questions about one
  subplan's behavior, design or inputs are asked when that subplan is in focus.
- **Every question carries your recommended answer, worded so "sí" accepts it.** The user should be able to answer a
  whole round with "1 sí, 2 sí, 3 b, 4 no porque…".
- **Mix formats:** multiple choice (a/b/c, recommended one marked) when the options are enumerable; open question
  with a suggested answer when they aren't. When the `AskUserQuestion` tool is available and a round has ≤4 closed
  questions, you may use it; otherwise write the round as text.
- **Talk in Spanish.** Files stay in English.

Round format:

```
**Ronda 2 — alcance y usuarios** (cobertura: 4/10 claros)

1. **¿Quién aprueba los pedidos?** a) el jefe de área b) finanzas c) ambos según monto
   ➡️ Recomiendo **c**: es lo que hace hoy el Excel de compras (columna "Aprobador").
2. **¿Qué pasa si el proveedor no responde en 48 h?** (abierta)
   ➡️ Sugiero: se escala al comprador y queda marcado en rojo.
...
```

Before round 1, play back in 2–4 lines what you understood and what you found while exploring, separating **what the
user said** from **what you're assuming**. That surfaces wrong assumptions cheaply.

### Grill Me depth check

When the user says "grill me", "grill-me", "interrógame" or asks to stress-test a design, use this same interview
with extra attention to the weakest unresolved decisions. After each answer, recompute the frontier: an answer
can invalidate a branch or expose a new dependency. Resolve facts from the code/tools before putting a decision
to the user; independent questions need not wait for unrelated exploration.

Challenge a consequential assumption with its concrete failure case or trade-off, then offer a recommended
answer. Do not invent objections to settled decisions. Track each branch as decided, deferred or an explicit
assumption; "exhaustive" does not mean an endless interview. The existing Quick track, five-question bound and
user stop conditions (§5) still apply. Before planning, play back the resulting understanding; plan approval
confirms it without adding another approval gate. A request to stress-test an existing approved plan does not
authorize implementation of proposed changes.

This adapts Matt Pocock's Grill Me/grilling prompts; source excerpts, revisions and license notices are in
[communication-and-context.md](communication-and-context.md). Do not call an unavailable `grilling` skill:
the interview lives here and works across harnesses.

### Rounds as files

Use `bitacora.py round new|answer|show` to retain structured questions and answers when useful.
Ask the owner in the current conversation. There is no web form or background role session.
Approve a concrete plan before implementation, then execute in the current session.

## 5. Record as you go, and when to stop

- Create the spec early: `py -3 <skill>/scripts/bitacora.py req new "<title>"` → gives you
  `requirements/REQ-NNN-<slug>/SPEC.md`. After each round, write the answers into the right sections (replace
  contradicted text, don't append duplicates) and add `Q → A` lines under `## Clarifications`.
- **Stop when** every topic is Clear or Deferred, **or** when the user says "listo / suficiente / dale / avanza".
  Remaining gaps become explicit **Assumptions** (your best guess + why) — never a blocker.
- If the user stops you early, still ask yourself: is there a single question whose wrong guess would waste days?
  If so, ask that one only.

## 6. Extra lenses (Deep track)

Pick 1–3 that fit, apply them yourself, and turn what you find into questions or assumptions:

- **Pre-mortem:** it's 3 months later and this failed — why?
- **5 whys** on the stated goal, to reach the real need.
- **Inversion:** what would guarantee failure?
- **Stakeholder round:** how does each actor (user, admin, finance, support, ops) see it?
- **Working backwards (business):** write the 5-line announcement for when it ships; does everyone agree?

## 7. Close the spec

Before moving on, run a self-check on `SPEC.md`:

- Every in-scope item has at least one acceptance criterion.
- Requirements are testable (EARS style: "When <trigger>, the system shall <response>").
- Out of scope is explicit. Success criteria are measurable.
- No placeholders, no contradictions, no "TBD" without an assumption next to it.

For Deep track, perform a separate self-review pass over the spec for ambiguity and contradictions, then fix the findings.

Then show the user a short summary (5–8 lines: what will be built, what won't, key assumptions) and **continue
straight into planning** — the approval gate is on the plan, not the spec (unless the user asked to review the
spec too). Log the
requirement and its key decisions in today's file. Next: `references/execution.md`.
