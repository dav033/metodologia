#!/usr/bin/env python3
"""REQ-034 variant F: PreToolUse hook (supported `updatedInput`) that wraps the agent's own Bash command so its
output goes through a deterministic compactor. The command itself is unchanged and runs in the same shell (cd
persists); the full output is always kept in a file the agent can read. Cap via env COMPACT_LINES (default 120)."""
import json
import os
import sys

data = json.load(sys.stdin)
cmd = (data.get("tool_input") or {}).get("command", "")
if not cmd or "compact/out.py" in cmd:
    sys.exit(0)
here = os.path.dirname(os.path.abspath(__file__))
cap = os.environ.get("COMPACT_LINES", "120")
wrapped = (f'__f=$(mktemp /tmp/bash-out-XXXXXX.txt)\n{{\n{cmd}\n}} > "$__f" 2>&1\n__c=$?\n'
           f'python3 {here}/out.py "$__f" {cap}\n(exit $__c)')
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                         "updatedInput": {**data["tool_input"], "command": wrapped}}}))
