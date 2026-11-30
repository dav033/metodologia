NAME = tournament. You are the experimental architect running the architecture tournament for REQ-037. Inputs (read
all): research/academic.md, github.md, algorithms.md, harness.md, traces.md, auditor.md, pack_recall.txt (offline
recall of the REQ-034 context pack on our 8 edit tasks: 1.0 when the prompt names identifiers, 0 on symptom-only
tasks) in ~/bitacora/metodologia/requirements/REQ-037-repository-search-engine-research-beyond/research/, plus SPEC.md
one level up. Do not repeat research; you may open primary sources only to settle a contradiction.
Task:
1. Enumerate 6–10 candidate architectures (include at least: keep L only; L without Grep/Glob; task-start pack in
   prompt for read-only subagents; CLI search on PATH via Bash with bounded ranked output (BM25F/symbol boost/
   enclosing-symbol grouping, e.g. built on rg + ast-grep/ctags); query-time vocabulary bridging (identifier
   expansion from a symbol index); shared persisted exploration cache for multi-agent; embedding/semantic search
   (e.g. ColGrep-like) as a comparison; micro-skills/test-command hints per repo; Explore-subagent policies).
2. For each, write a DEFENDER paragraph (strongest evidence-based case) and a REFUTER paragraph (strongest
   counter-evidence), then your ruling. Justify every component by: observed problem in OUR traces, evidence (with
   class), implementation cost, operating cost, expected benefit vs L (tokens, billed, time, calls), risks, and the
   cheapest validation (offline gate first). Score on the SPEC criteria table (retrieval quality, resolution quality,
   tokens, time, Claude Code compatibility, reproducible evidence, operating cost, implementation complexity,
   maintenance, robustness to repo changes).
3. Select at most 2 candidates that justify a prototype, each with an explicit offline gate (pass/fail numbers) and
   a paid-pilot design (tasks, n pairs per cell from the auditor's MDE, models Sonnet medium + Sonnet high, accounts
   claude-work/claude-personal, USD estimate from REQ-035 per-run costs ≈ USD 0.07–0.09 Sonnet L edit runs). Keep the
   discarded ones with reasons. Also specify the new vocabulary-gap task family (counts, constraints, how hidden
   oracles are built from Pictures history without inference) and how it merges with REQ-036.
Write to research/tournament.md (≤ 350 lines).
