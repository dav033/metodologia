"""Machine-wide install: every Claude Code / Codex account on this machine gets the skill, the bitácora hooks and
the always-on instructions from /etc, so a bare CLAUDE_CONFIG_DIR or CODEX_HOME works with nothing of its own.

Claude Code reads /etc/claude-code (managed-settings.d/*.json hooks, CLAUDE.md, .claude/skills) for any account;
Codex reads /etc/codex (requirements.toml managed hooks, skills). Managed CLAUDE.md does not expand @imports, so
it is a symlink to SKILL.md itself; Codex has no machine AGENTS.md, so its SessionStart hook injects the skill body.
Account-level copies of the same hooks/blocks are removed afterwards: Codex would run duplicated hooks twice.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

CLAUDE_ETC = Path("/etc/claude-code")
CODEX_ETC = Path("/etc/codex")
SETTINGS_DROPIN = CLAUDE_ETC / "managed-settings.d" / "50-metodologia.json"
GUARD_MATCHER = "Edit|Write|MultiEdit|Bash|PowerShell"
BLOCK = re.compile(r"\n*<!-- metodologia:start -->.*?<!-- metodologia:end -->\n?", re.DOTALL)


def supported(repo: Path | None = None) -> bool:
    """Machine-wide install only for the real user and a durable checkout. A throwaway HOME (tests, sandboxes) or a
    repo in a temp/scratch/cache folder must never become every account's skill: /etc would point at a folder that
    disappears and every session's hooks would fail (incident 2026-11-30, REQ-035)."""
    if os.name != "posix" or not Path("/etc").is_dir() or Path("/System/Library").exists():
        return False
    import pwd
    real_home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
    if Path(os.environ.get("HOME", real_home)).resolve() != real_home:
        return False
    if repo is not None:
        where = repo.resolve()
        temp_roots = [Path("/tmp"), Path("/var/tmp"), real_home / ".cache", real_home / ".local" / "tmp"]
        if "scratchpad" in where.parts or any(where.is_relative_to(r) for r in temp_roots):
            return False
    return True


def _hooks(skill: Path, python: str, relay_python: str, harness: str) -> dict[str, list[tuple[str, int, str | None]]]:
    """event → [(command, timeout, matcher)] for one harness."""
    script = f'"{skill}/scripts/bitacora.py"'
    suffix = " --harness codex" if harness == "codex" else ""
    relay = (f'"{relay_python}" {script} hook relay', 8, None)
    return {
        "SessionStart": [(f"{python} {script} hook start{suffix}", 20,
                          "startup|resume|clear|compact" if harness == "claude" else None)],
        "Stop": [(f"{python} {script} hook stop{suffix}", 20, None), relay],
        "SessionEnd": [(f"{python} {script} hook end", 15 if harness == "claude" else 3, None)],
        "PostToolUse": [(f'{python} "{skill}/scripts/file_guard.py"', 10,
                         GUARD_MATCHER if harness == "claude" else None), relay],
        "UserPromptSubmit": [relay],
    }


def claude_settings(skill: Path, python: str, relay_python: str) -> str:
    hooks: dict[str, list] = {}
    for event, entries in _hooks(skill, python, relay_python, "claude").items():
        for command, timeout, matcher in entries:
            group: dict = {"hooks": [{"type": "command", "command": command, "timeout": timeout}]}
            if matcher:
                group = {"matcher": matcher, **group}
            hooks.setdefault(event, []).append(group)
    return json.dumps({"hooks": hooks}, indent=2, ensure_ascii=False) + "\n"


def codex_requirements(skill: Path, python: str, relay_python: str, existing: str) -> str:
    def q(text: str) -> str:
        return text.replace("\\", "\\\\").replace('"', '\\"')
    lines = ["# metodologia:start — bitácora hooks for every CODEX_HOME (managed, trusted by policy)"]
    for event, entries in _hooks(skill, python, relay_python, "codex").items():
        for command, timeout, _ in entries:
            lines += ["", f"[[hooks.{event}]]", f"[[hooks.{event}.hooks]]", 'type = "command"',
                      f'command = "{q(command)}"', f"timeout = {timeout}"]
    lines.append("# metodologia:end")
    ours = "\n".join(lines) + "\n"
    kept = re.sub(r"# metodologia:start.*?# metodologia:end\n?", "", existing, flags=re.DOTALL).strip()
    return (kept + "\n\n" if kept else "") + ours


def _sudo(*args: str) -> None:
    prefix = [] if os.geteuid() == 0 else ["sudo", "-n"]
    subprocess.run([*prefix, *args], check=True)


def install(skill: Path, python: str, relay_python: str, backup: Path, dry_run: bool = False) -> list[str]:
    """Write /etc files (backing up what differs). Returns one line per path with its action."""
    requirements = CODEX_ETC / "requirements.toml"
    current = requirements.read_text(encoding="utf-8") if requirements.exists() else ""
    files = {SETTINGS_DROPIN: claude_settings(skill, python, relay_python),
             requirements: codex_requirements(skill, python, relay_python, current)}
    links = {CLAUDE_ETC / "CLAUDE.md": skill / "SKILL.md",
             CLAUDE_ETC / ".claude" / "skills" / "metodologia": skill,
             CODEX_ETC / "skills" / "metodologia": skill}
    report = []
    with tempfile.TemporaryDirectory(prefix="metodologia-etc-") as tmp:
        for target, text in files.items():
            same = target.exists() and target.read_text(encoding="utf-8") == text
            report.append(f"{'unchanged' if same else 'write':<9} {target}")
            if same or dry_run:
                continue
            if target.exists():
                (backup / target.relative_to("/")).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, backup / target.relative_to("/"))
            staged = Path(tmp) / target.name
            staged.write_text(text, encoding="utf-8")
            _sudo("install", "-D", "-m", "644", str(staged), str(target))
        for target, source in links.items():
            same = target.is_symlink() and Path(os.readlink(target)) == source
            report.append(f"{'unchanged' if same else 'link':<9} {target} → {source}")
            if same or dry_run:
                continue
            if target.exists() and not target.is_symlink():
                (backup / target.relative_to("/")).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, backup / target.relative_to("/"))
            _sudo("install", "-d", "-m", "755", str(target.parent))
            _sudo("ln", "-sfn", str(source), str(target))
    return report


def owned(group: dict) -> bool:
    return any("metodologia/" in (h.get("command") or "").replace("\\", "/") for h in group.get("hooks", []))


def clean_accounts(claude_dirs: list[Path], codex_dirs: list[Path], keep_links: set[Path], backup: Path,
                   dry_run: bool = False) -> list[str]:
    """Drop the account-level copies the machine install replaces (hooks, always-on blocks, skill links)."""
    report = []

    def save(path: Path) -> None:
        target = backup / "accounts" / path.relative_to(Path.home())
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)

    for path in [d / "settings.json" for d in claude_dirs] + [d / "hooks.json" for d in codex_dirs]:
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        hooks = {e: [g for g in gs if not owned(g)] for e, gs in data.get("hooks", {}).items()}
        hooks = {e: gs for e, gs in hooks.items() if gs}
        if hooks == data.get("hooks", {}):
            continue
        report.append(f"unhook    {path}")
        if dry_run:
            continue
        save(path)
        data.pop("hooks", None)
        if hooks:
            data["hooks"] = hooks
        if path.name == "hooks.json" and not data:
            path.unlink()
        else:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path in [d / "CLAUDE.md" for d in claude_dirs] + [d / "AGENTS.md" for d in codex_dirs]:
        real = path.resolve()
        if not real.exists() or "<!-- metodologia:start -->" not in real.read_text(encoding="utf-8"):
            continue
        report.append(f"unblock   {real}")
        if dry_run:
            continue
        save(real)
        text = BLOCK.sub("\n", real.read_text(encoding="utf-8")).strip()
        real.write_text(text + "\n", encoding="utf-8") if text else real.unlink()
    for config in claude_dirs:
        link = config / "skills" / "metodologia"
        if link.is_symlink() and link not in keep_links:
            report.append(f"unlink    {link}")
            if not dry_run:
                link.unlink()
    return report
