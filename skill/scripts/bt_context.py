"""Direct-session project context and persistent learning."""
from __future__ import annotations

from bt_continuation import continuation_context
from bt_core import PYTHON, ROOT, SCRIPT, SKILL_DIR
from bt_learn import context_brief


def text(project: str | None) -> str:
    lines = ["# Methodology context", "Execute directly in the current session after plan approval.",
             "Preserve engineering standards, project memory and the file-based bitácora.",
             f'Script: "{PYTHON}" "{SCRIPT}"']
    for name in ("SKILL.md", "references/execution.md", "references/requirements.md", "references/agents.md"):
        path = SKILL_DIR / name
        if path.exists():
            lines.append(f"- Policy: `{path}`")
    for block in (context_brief(project), continuation_context(ROOT, project)):
        if block:
            lines.extend(("", block))
    if project:
        for name in ("SUMMARY.md", "ARCHITECTURE.md", "DECISIONS.md", "PENDING.md", "LEARNINGS.md", "TOOLS.md", "INDEX.md"):
            path = ROOT / project / name
            if path.exists():
                lines.append(f"- {name}: {path}")
    return "\n".join(lines)
