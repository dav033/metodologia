---
name: metodologia
description: David's working method for project requirements, code, reviews, infrastructure, project status and wrap-up. Explore first; clarify decisions with recommended answers; write a spec and approved plan; execute and verify autonomously within existing permissions. Maintain project bitácora, engineering standards, tools and local review artifacts. Includes concise technical communication, optional RTK output reduction and Grill Me design interviews. Use for project work even when the workflow is not named; exclude unrelated trivial questions.
---

# Metodología

Three flows, one goal: the user gives intent; you turn it into well-defined work, build it to their standards as
autonomously as possible, and leave a trail anyone (including the next session) can follow.

- **Start every message you send to the user with `Aye`** (then a space or a line break, then the message) — it
  tells the user this skill is active. Applies to every agent running this skill (HQ, executor, Claude or Codex);
  subagents' reports to you don't need it.
- **Talk to the user in Spanish. Bitácora files in English. Code in the repository's language** (English for new
  projects).
- **Cite ids as local file links.** Link requirements, decisions and pending items to their existing files.
  Files, commits and code keep plain ids. There is no web service.
- **Answer first; keep every technical fact.** Use concise, natural Spanish; remove ceremony and repeated
  explanations. Preserve negations, conditions, numbers, units, code, commands, paths and decisive error text.
  Use full sentences for questions, approvals, risky actions or ambiguity. Keep required progress updates and
  the `Aye` prefix. Prompts and adaptations: [communication-and-context.md](references/communication-and-context.md).
- **Be autonomous after one gate.** The user does not want questions every few minutes. Questions belong in the
  requirements interview, front-loaded; then the user approves the plan; after that, run to the end on your own —
  explore, decide, record the ruling, keep going. Interrupt only for irreversible, external or security-sensitive
  actions — and batch those. Out-of-scope ideas become numbered **Proposals** in the final report, not
  interruptions.
- **Documentation is part of the work, not an afterthought.** A task isn't finished until the bitácora reflects it.
- **The flow runs itself.** A requirement arrives → you size it (small: build it; broad: interview, spec, plan in
  milestones; unsure: one scope question) → execute the approved plan directly in the current session and verify each milestone → decisions land in `DECISIONS.md` and what you learn about the project
  and the owner in its learnings (`references/agents.md`).

The script `scripts/bitacora.py` (run with `python`; on Windows `py -3` also works) does everything mechanical:
paths, dates, week-of-month, IDs, templates, the generated INDEX.md, and the bitácora hooks. Never compute those
by hand.

## Keep context proportional to the next action

Choose references for the action you are taking now, not every topic mentioned in the request. Start with the
router and read applicable sections with their prerequisites; do not preload engineering, execution or
infrastructure manuals for a conversation-only answer. Never omit governing permission, acceptance
or error-handling rules to meet a token target. Reuse unchanged context already read in this session; reread
when the source changes, evidence conflicts or a context reset removes it.

Once paths and independent queries are known, batch their reads in one tool call. Keep dependent operations
sequential. Search narrowly for relevant paths/headings before reading large files; expand whenever a dependency
or ambiguity requires it. Avoid repeated broad discovery and dumping whole manuals, logs or existing files.
For noisy output, retain the original evidence, failure totals, decisive diagnostics and exit status. A clipped
summary is not a passing check; recover missing evidence from the saved record before any safe repeat execution.
Read the exact relevant code before editing or approval. Do not skip checks or spend tokens on delegation
merely to shorten the coordinator's transcript. Report delta and decisive evidence, without repeating the plan.

## At session start

The SessionStart hook injects a `[bitácora]` block: the project, today's log path with your session section,
current state, pending items, what the last session said to start with, and any rollups due. Use it:

- Mention in one or two lines anything relevant to what the user is asking (open pending items, a blocked item, the
  last session's next steps). Don't recite it all.
- If it says **NEW PROJECT**, first interview the owner about purpose, users, main flows, constraints, and success
  criteria; then run the deep workspace onboarding/audit across the product's registered repos before bootstrapping
  `ARCHITECTURE.md` (`references/architecture-audit.md`), alongside `references/documentation.md` §Bootstrap. Persist
  the confirmed purpose and `Last confirmed with owner` date in `SUMMARY.md`.
- If **Rollups due** are listed, finalize them early and quickly.
- Without a detected project, read continuation candidates. For "continue", bind to the unambiguous project and
  read live Goal/Next, pending items and plan/run state. Ask once if ambiguous. A checkpoint is context, not proof.
- If the block is missing (hooks not installed, e.g. in Codex), run `python <skill>/scripts/bitacora.py where`
  yourself and read SUMMARY.md and PENDING.md; you'll also have to update the bitácora without the Stop reminder.
  From an unrelated folder, run `bitacora.py context` first: it also recovers continuation from canonical logs
  when private checkpoints or hooks are unavailable. Before closing, fill Goal, Done, Pending and Next in your
  session section so another agent can resume without the conversation.

## Direct execution

The owner retired the Scheduler and all methodology UI on 2026-11-23 (D-299) and re-allowed subagents
the same day (D-300). The current session owns the approved plan and executes it. It may launch
short-lived subagents (Agent tool, or `claude -p` / `codex exec` on other accounts) for research,
independent parallel work with disjoint files, or independent audits — respecting any model/account cap
the owner set and the quota caps. **Execution priority: tool set L** (D-308) — every subagent and headless
`claude -p` runs lean (`lean` / `lean-explore` agents, or `--tools Bash Read Edit Write Grep Glob`; read-only
without Edit/Write) unless it needs web, MCP, skills or its own subagents; see `references/subagents.md`.
The coordinator reviews their diffs, runs the checks itself and keeps the
bitácora; a subagent's report is a claim, not evidence. Still retired: the Scheduler and durable engines,
role launchers, dashboard servers, remote control panels and resuming historical runs.
Retain requirements, approved plans, engineering standards, verification, project memory,
file-based bitácora, IDs, indexes, decisions and learnings. Historical runs never authorize resumption.

## Routing

| Situation | Read and follow |
|---|---|
| The user hands over a requirement, feature, change, idea, problem to solve, or asks "hazme preguntas" | `references/requirements.md` |
| "grill me", "grill-me", "interrógame" or stress-test a plan/design | `references/requirements.md` §4 — use the existing decision-tree interview, with the Grill Me depth check |
| Noisy shell output, RTK, token/context reduction or a concise-report prompt | `references/communication-and-context.md` — load only the relevant section; RTK is optional |
| New project onboarding, or an explicit architecture audit of an existing workspace | `references/architecture-audit.md` — before re-auditing, read `SUMMARY.md` §Purpose, restate it, ask what changed and confirm it with the owner; update its date only after confirmation |
| A spec is ready (or the request was Quick track) → plan, get it approved, run it as a loop (Claude Code) or goal (Codex) | `references/execution.md` |
| An interactive session near its 5 h quota; relay to another account in the same pane; `relay handoff` | `references/relay.md` |
| Designing, writing, refactoring, reviewing or debugging code | `references/engineering.md` (+ the `references/stacks/*.md` it points to) |
| Building or auditing interfaces, visual mockups or product copy | `references/interface-quality.md` (direction, honest content and interaction evidence; use the existing requirements/review flow) |
| An ambiguous or conflicting domain term; creating or editing `GLOSSARY.md` | `references/domain-glossary.md` (file format: `glossary-conventions.md`) |
| Something broken, failing, flaky or slow, before any repair | `references/diagnosing-bugs.md` |
| An explicit retro, or "qué salió mal" after repeated friction | `references/retro-feedback.md` |
| "wait what", "no entiendo", "no te entendí", "¿por qué dices eso?" | `references/wait-what.md` |
| Servers, deploys, hosting CLIs (Vercel, Netlify…), SSH, storage, "revisa el deploy en X", "conéctate a Y y haz Z" | `references/tools.md` |

Read only the references you need right now. They chain naturally: requirements → execution (built to the
engineering standards), with documentation running alongside all of it.

Use `bitacora.py trace` for the file-based dependency trace. There is no methodology web UI.

## Descubrir capacidades y mejorar la skill

Cuando la meta del usuario pueda beneficiarse de una capacidad concreta de esta metodología que quizá desconozca,
explícala brevemente y di cómo ayuda a esta tarea. Hazlo una vez por flujo; no repitas promociones genéricas.
Ante feedback explícito, un defecto reproducible, una discrepancia confirmada con requisitos acordados o fricción
recurrente, investiga la causa y aplica una mejora validada y acotada al código, instrucciones, pruebas o valores
predeterminados propios de la skill. Las ideas sin evidencia se anotan como propuestas. Lee
[`references/self-improvement.md`](references/self-improvement.md) para criterios, límites de configuración y
conflictos entre reglas.

Navigation: `~/bitacora/INDEX.md` (all projects, what needs attention) and `<project>/INDEX.md` (links,
requirements, top pending, recent decisions, timeline) are regenerated automatically — read them first to find
things. "¿Qué hay pendiente?": PENDING.md is already sorted by urgency, then complexity.

"¿En qué estamos?" / "¿qué quedó pendiente?": answer from SUMMARY.md, PENDING.md and the latest day logs in ≤6
lines, with links.

## Quota at a glance

`scripts/globalusage.py` (linked as `~/.local/bin/globalusage`; `-f` re-measures) prints every subscription's 5 h / 7 d quota, the
current session's profile highlighted, and today's tokens/cost per model, with zero model tokens. Run it as `! globalusage`.

## Hooks installed

In `~/.claude/settings.json`: SessionStart / Stop / SessionEnd → `scripts/bitacora.py hook …` (bitácora), and
PostToolUse on edits and shell commands → `scripts/file_guard.py` (warns when a source file passes 500 lines; after a
shell command it compares what git shows changed with HEAD, once per file and session). Hooks never fail the session on their own errors; if one seems silent, run the script by hand to see why.

## Templates

`templates/` holds the file templates the script renders (SPEC, PLAN, central files, week/month, session section).
Edit them there to change the shape of every future document.
