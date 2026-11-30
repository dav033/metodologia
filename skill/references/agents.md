# Accounts and single-session work

The current session coordinates the work. Durable multi-agent orchestration and installed role profiles
were removed on 2026-11-23 (D-299); short-lived subagents on any account are allowed (D-300,
references/subagents.md). Account profiles below are how a subagent runs on another account.

Preserved independent account utilities:
- `bitacora.py profiles list|doctor|check|add|gate|wrapper` manages account profiles and work gates.
- `bitacora.py usage show|poll` and `globalusage` report subscription usage without model calls.
- `bitacora.py metrics` reads historical telemetry; missing measurements remain unknown.
- `bitacora.py relay` continues one interactive session sequentially in another account.
- `bitacora.py learn` keeps evidence-backed project and owner learnings.

See references/relay.md for sequential account handoff. It is not a multi-agent executor.
Historical routing or audit reports do not authorize launching removed facilities.
