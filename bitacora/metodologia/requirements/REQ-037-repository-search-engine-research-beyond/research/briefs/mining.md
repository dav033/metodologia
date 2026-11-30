NAME = mining. Phase 0 (no model inference beyond your own session) for REQ-037 + REQ-036: build the
vocabulary-gap task family from Pictures history. Read first: research/tournament.md §4–§5 (the spec you implement)
and ~/bitacora/metodologia/requirements/REQ-036-adversarial-validation-of-variant-l-on-p/SPEC.md.
Source repo (read-only, full history): ~/.cache/metodologia-bench/REQ-033/pictures (git). Create worktrees only under
/tmp/req037-mine/ with `git worktree add --detach` and remove them when done; symlink node_modules from
~/dev/pictures/node_modules like evals/bench_edit.py prepare() does. NEVER push, never modify ~/dev/pictures, never copy
anything into ~/dev/metodologia (it is a PUBLIC repo; Pictures is private). All outputs go to
~/dev/pictures-infra/req037-tasks/ (private, not a repo).
Steps:
1. Mine candidates mechanically (script mine.py): commits whose subject/body indicates a fix, with ≥1 changed
   test/spec file, 2–8 changed files in ≥2 directories, 10–300 changed non-test lines. Exclude secrets/.env, data
   migrations, customer-data paths, tests needing network/DB/GPU/external APIs. Record pool size.
2. For each candidate (most promising first, stop at 28 accepted + 4 spare): base = parent; hidden test = the commit's
   test files (removed from the worktree at base, restored at grading); sensitivity check: the test runs
   deterministically, FAILS at base and PASSES at the fix (run 2× each). Record the exact grade command (the repo uses
   tsx scripts under scripts/test and node test runners — discover how tests are run, see evals/edit/tasks/*.json in
   ~/dev/metodologia for the existing format and grade commands). Reject flaky or env-dependent ones.
3. Gold = non-test diff files + hunks + touched symbols (store as gold.json per task).
4. Write each task prompt in Spanish user/UI vocabulary (as the owner would report a bug or ask a question), from the
   commit message and the failing assertion, WITHOUT identifiers. Then run a mechanical leakage check (leak.py):
   reject a prompt containing a path component, test name, or any ≥4-char token equal to an identifier or a split
   identifier part (camelCase/snake) of the gold diff's symbols; tag prompts that quote UI-visible strings. Rewrite
   until it passes. 16 edit tasks + 12 read-only questions (read-only oracle = mechanical fact checklist from the diff:
   symbols touched, constants changed, routes/handlers, file:line ranges).
5. Split: by commit date, the most recent 10 edit + 10 read-only are held-out; the rest dev. Freeze: write
   registry.json (task id, kind, split, base, fix commit, prompt, grade cmd, hidden files, gold, leak tags) and a
   SHA256 of registry.json in registry.sha256.
Output report: research/mining.md (pool size, rejections by reason, accepted tasks table without prompts' code
details, sensitivity-check evidence, how to grade). Do not run any `claude` / model command.
