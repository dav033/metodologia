NAME = traces. Analyze our own historical agent traces (no model calls) to find where exploration wastes tokens and
time. Data: ~/dev/metodologia/evals/results/{explore-REQ-033,lean-REQ-034-*,edit-REQ-035-*}/ (results.jsonl +
streams/*.jsonl, stream-json from `claude -p`), variants A (default), B Serena, C CodeGraph, H/L lean, E context
pack, F compaction, K5. Helpers: ~/dev/metodologia/evals/explore/analyze.py (run_metrics), compare.py — import them,
do not edit them; put any script you write under /tmp/req037-traces/. Also sample real long interactive sessions:
transcripts under ~/.claude-work/projects/, ~/.claude-luis/projects/, ~/.claude/projects/ (*.jsonl) — pick ~20 long
sessions that do code work (Pictures, Metodología); treat their content as private (report only aggregates/commands).
Determine, with numbers: which search commands agents use (rg/grep/find/cat/sed/Read/Grep/Glob, flags); output size
distribution per call; reads per task; redundant reads (same file/range re-read, overlapping ranges); searches that
return nothing or need a follow-up search (successive refinements); noisy results (huge outputs, node_modules, lock
files); files read but never used in the final edit/answer; share of API calls, tokens and wall time spent in
exploration vs editing vs validation (classify calls); calls that a perfect retriever could have removed.
Estimate the theoretical ceiling of savings for: (1) fewer exploration calls via an oracle context pack, (2) smaller
search outputs, (3) no redundant reads — in cumulative tokens AND in billed-equivalent terms (cache reads 0.1×,
writes 2× for 1 h). Compare with what E1000/HE1000 actually achieved. Say clearly which literature-documented
problems do NOT occur in our environment.
