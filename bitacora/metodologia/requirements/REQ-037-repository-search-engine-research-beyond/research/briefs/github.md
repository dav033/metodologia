NAME = github. Find and inspect existing open-source implementations we could reuse for repository search by
coding agents (local, deterministic preferred). Candidates to inspect (and find others, including small unknown
ones): Aider repo-map (tree-sitter + PageRank), zoekt, livegrep, ripgrep-all, probe (buger/probe), ast-grep,
semgrep, ctags/universal-ctags, scip/scip-typescript, sourcegraph tools, tree-sitter-graph, stack-graphs, codemap/
repomix/gitingest, claude-context (zilliz), code-index-mcp, mcp-server-tree-sitter, serena (already tested), codegraph
(tested), bloop, sweep, greptile-like OSS, cline/roo search tools, OpenHands/SWE-agent search ACI, Codex CLI, Cursor
public write-ups, tantivy-based code search, "semtools", "ck" (semantic grep), "mgrep", "grepai", "colgrep".
For each: architecture, source code pointers (actually read the core retrieval code), license, dependencies,
activity (last commit, stars, open issues), benchmarks and their quality, scripts, technical limits, how it would be
exposed to Claude Code (CLI via Bash vs MCP vs hook) and its context cost. Clone under /tmp/req037-clones only;
record commit hashes. Rank the top 5 reusable building blocks for a deterministic, CLI-exposed, low-output search.
