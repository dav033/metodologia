You are a research subagent for REQ-037 ("repository search engine for coding agents, beyond tool pruning") of the
Metodología project. Work autonomously; do not ask questions. Reply language for your final message: English.

## Context you must read first (do not redo this work)
- ~/bitacora/metodologia/requirements/REQ-035-context-management-research-masking-comp/RESEARCH.md (verified sources,
  evidence classes, feasibility of Claude Code hooks) and REPORT.md (variant L results).
- ~/bitacora/metodologia/requirements/REQ-034-lean-exploration-reduce-information-reac/REPORT.md (lean tools H,
  deterministic context pack E1000/HE1000, output compaction F).
- ~/bitacora/metodologia/requirements/REQ-033-structural-code-exploration-benchmark-se/REPORT.md (Serena, CodeGraph).
Key known facts: in our Claude Code runs ~97-100 % of input tokens are cache reads; fixed context (system prompt +
tool schemas + managed instructions ~18-33k tokens) re-sent per API call = 64-78 % of cumulative input; tool outputs
~20-35 %; agents explore with Bash (`rg`, `cat`, `sed -n`), rarely Read; each extra API call costs ~18-30k input
tokens and ~5-7 s. Variant L = Claude Code `--tools Bash Read Edit Write Grep Glob` (−13…−42 % tokens vs default).
Any new "search engine" must beat L, not the default baseline.

## Rules
- Never invent references. Every source: title, authors, date, URL, repo + commit/version if any, method, models,
  sample size, task type, baseline, results, limitations, code/data availability, reproduction instructions,
  applicability to us. Evidence class: 1 independent reproducible, 2 academic with code+data, 3 vendor benchmark,
  4 isolated experiment, 5 anecdotal, 6 unverifiable. If you could not open a source, say so explicitly.
- Look for negative and contradicting results as hard as for positive ones.
- Clone public repos only under /tmp/req037-clones/ ; read code, do not run install scripts or external code.
- Do not modify anything under ~/dev or ~/bitacora except your own output file. Never send private code anywhere.
- Be efficient: depth and relevance over volume; stop a branch when it stops changing conclusions.

## Output
Write your report to ~/bitacora/metodologia/requirements/REQ-037-repository-search-engine-research-beyond/research/<NAME>.md
(Markdown, English, ≤ 450 lines): 1) key findings (≤ 12 bullets, each with source ids and evidence class),
2) source registry table, 3) details, 4) what would change our decision / open questions.
Your final chat message: ≤ 15 lines summarizing the key findings.

## Your assignment
