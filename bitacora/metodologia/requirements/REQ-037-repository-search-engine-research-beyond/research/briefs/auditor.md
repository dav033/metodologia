NAME = auditor. You are the hostile evidence auditor. Five research reports were just written in
~/bitacora/metodologia/requirements/REQ-037-repository-search-engine-research-beyond/research/
(academic.md, github.md, algorithms.md, harness.md, traces.md). Their joint emerging conclusion: "no search engine
can materially beat variant L on edit tasks; the only lever is removing whole API calls; the perfect-oracle ceiling
on L edit tasks is ~−22 % tokens / ~−10 % billed; a realistic engine gets a fraction; candidates worth a test are an
oracle-context ceiling run, a task-start context pack for read-only tasks, and the zero-code `--tools Bash Read Edit
Write` variant". Try to invalidate this before money is spent on it. Specifically:
1. Re-derive the 3-4 most decision-relevant numbers yourself from raw data (e.g. traces.md ceilings and "HE1000 vs H"
   paired deltas from ~/dev/metodologia/evals/results/lean-REQ-034-*/results.jsonl + streams; use
   evals/explore/analyze.py run_metrics; scripts under /tmp/req037-audit/). Report agreement or discrepancy.
2. For the 4-5 external sources that most drive the conclusion (both directions: e.g. "Token Reduction Is Not Cost
   Reduction" 2607.12161, LightOn ColGrep, SuperAGI structural index, oracle-localization papers, SWE-agent ACI),
   open the primary source and check the quoted numbers, sample sizes, baselines, conflicts of interest. Flag any
   number you cannot find in the source, any misread, and any claim whose citation does not exist.
3. Look for biases in OUR setup that could hide a real search-engine benefit: tasks too short/easy, repos too small,
   tasks naming identifiers, cache effects, n too small, metrics (tokens vs billed) — and say what experiment would
   expose a benefit if one exists (e.g. large unfamiliar repo, tasks without identifiers, multi-agent re-exploration).
4. Output a verdict per claim: CONFIRMED / WEAKENED / REFUTED / UNVERIFIABLE, with reasons.
