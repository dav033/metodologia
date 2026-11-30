#!/usr/bin/env python3
"""Deterministic compactor: strip ANSI, collapse runs of identical lines, cap lines; errors past the cap are still
shown; the full output stays in the file and the notice says how to read it. Nothing is summarized."""
import re
import sys

path, cap = sys.argv[1], int(sys.argv[2])
with open(path, errors="replace") as fh:
    text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", fh.read())
lines, out = text.splitlines(), []
for line in lines:
    if out and line == out[-1][0]:
        out[-1][1] += 1
    else:
        out.append([line, 1])
rendered = [f"{l}  [×{n}]" if n > 1 else l for l, n in out]
if len(rendered) <= cap:
    print("\n".join(rendered))
else:
    print("\n".join(rendered[:cap]))
    rest = rendered[cap:]
    errors = [l for l in rest if re.search(r"error|exception|traceback|fail", l, re.IGNORECASE)][:20]
    if errors:
        print("[errors further down:]\n" + "\n".join(errors))
    print(f"[output cut at {cap} of {len(rendered)} lines; full output: {path} — read more with: sed -n '{cap + 1},{cap + 200}p' {path}]")
