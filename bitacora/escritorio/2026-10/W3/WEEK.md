---
status: final
---
# escritorio — Week 2026-10 W3 (2026-10-12 → 2026-10-18)

_Rewritten at the end of each session that week. Set `status: final` once the week is over and rolled up._

## Highlights
- Standalone Firefox image-saving extension replaced Surfingkeys.
- Local Google Drive MCP service for Codex, Claude Code and Gemini CLI (REQ-004).
- Energy tab and resource dashboard in the Super launcher; better Rofi contrast.

## Done
- Extension, native messaging bridge and receiver; AMO validation 0 errors, 1 warning.
- workspace-mcp 1.29.0 on 127.0.0.1:8000, OAuth consent, privacy pages on Vercel.
- REQ-003 requirement and plan drafted.

## Decisions
- Keep the receiver token outside the extension package.
- Drive deletion means recoverable trash; local-path access disabled.

## Not done / dropped
- Signed XPI not saved or installed.
- OAuth stays External/Testing (no verified domain).
- REQ-003 implementation was awaiting plan approval in the 2026-10-13 log.
- Official Drive MCP authorization awaiting the owner decision.

## Carried over to next week
- P-002 (signed extension), P-003 (OAuth Production).
