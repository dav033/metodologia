NAME = harness. How Claude Code 2.1.x (official docs at code.claude.com / docs.claude.com, changelog, GitHub issues of
anthropics/claude-code) and other coding agents (Codex CLI, Aider, OpenHands, SWE-agent, Cline/Roo, Cursor and
Windsurf public engineering posts, Augment context engine, Sourcegraph Amp) perform repository search and manage
context. Investigate in Claude Code specifically, with doc citations: native Grep/Glob/Read implementation and limits
(ripgrep bundled? output caps, head_limit, output_mode), Explore subagent, hooks (UserPromptSubmit/SessionStart
additionalContext, PreToolUse updatedInput, PostToolUse updatedToolOutput), skills (progressive disclosure cost),
MCP tool-definition cost and deferred tool search (ToolSearch), CLAUDE.md, `--append-system-prompt`, prompt caching
(where the cache breakpoints are; what invalidates it; 5 m vs 1 h TTL), `--tools`/`--disallowedTools`, output
persistence of big Bash outputs. Determine the cheapest supported way to give an agent a better search WITHOUT
growing the fixed context: e.g. (a) a CLI on PATH documented by one line in the prompt, (b) a hook that rewrites
`rg` into a ranked/bounded variant, (c) a UserPromptSubmit hook injecting a pre-computed context pack, (d) a skill,
(e) compact MCP. For each give: fixed-context tokens added, per-use tokens, cache effects, failure modes.
Also check whether Anthropic or others published evidence on "agentic search (grep) vs vector index" for Claude Code
(e.g. Boris Cherny statements, Anthropic engineering blog) — classify the evidence level honestly.
