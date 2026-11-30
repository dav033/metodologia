#!/usr/bin/env bash
# Launch one REQ-037 research agent on claude-personal (default config dir), bitácora isolated.
# Usage: lanzar.sh <name> <model> <effort>   (brief read from briefs/<name>.md)
set -u
D=$(cd "$(dirname "$0")" && pwd); name=$1; model=$2; effort=$3
bt=$(mktemp -d /tmp/req037-bt-XXXX)
env -u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT BITACORA_ROOT="$bt" BITACORA_ATTEMPT=1 \
  claude -p "$(cat "$D/briefs/$name.md")" --model "$model" --effort "$effort" --output-format stream-json --verbose \
  --permission-mode bypassPermissions --disallowedTools "Bash(sudo:*)" "Bash(sudo *)" \
  --max-budget-usd 15 </dev/null >"$D/raw/$name.jsonl" 2>"$D/raw/$name.err"
echo "$name exit=$? $(tail -c 400 "$D/raw/$name.jsonl" | grep -o '"total_cost_usd":[0-9.]*')"
