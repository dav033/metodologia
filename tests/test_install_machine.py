"""Machine-wide install renders valid managed config and strips account-level duplicates."""
from __future__ import annotations

import json
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "skill/scripts"))

import bt_install_machine as machine

SKILL = Path("/opt/m/skill")


class MachineInstallTests(unittest.TestCase):
    def test_claude_dropin_has_every_bitacora_hook(self):
        data = json.loads(machine.claude_settings(SKILL, "/usr/bin/python", "/r/python"))
        self.assertEqual(set(data["hooks"]), {"SessionStart", "Stop", "SessionEnd", "PostToolUse",
                                              "UserPromptSubmit"})
        start = data["hooks"]["SessionStart"][0]
        self.assertEqual(start["matcher"], "startup|resume|clear|compact")
        self.assertIn('"/opt/m/skill/scripts/bitacora.py" hook start', start["hooks"][0]["command"])

    def test_codex_requirements_keep_foreign_content_and_replace_ours(self):
        foreign = 'allow_managed_hooks_only = false\n'
        first = machine.codex_requirements(SKILL, "/usr/bin/python", "/r/python", foreign)
        again = machine.codex_requirements(SKILL, "/usr/bin/python", "/r/python", first)
        self.assertEqual(first, again)
        data = tomllib.loads(again)
        self.assertFalse(data["allow_managed_hooks_only"])
        self.assertIn("--harness codex", data["hooks"]["SessionStart"][0]["hooks"][0]["command"])
        self.assertEqual(len(data["hooks"]["Stop"]), 2)

    def test_clean_accounts_removes_only_owned_parts(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            claude, codex = home / "claude", home / "codex"
            (claude / "skills").mkdir(parents=True)
            codex.mkdir()
            mine = {"hooks": [{"type": "command", "command": "python /x/skills/metodologia/scripts/bitacora.py"}]}
            other = {"hooks": [{"type": "command", "command": "notify-send done"}]}
            (claude / "settings.json").write_text(json.dumps({"theme": "dark", "hooks": {"Stop": [mine, other]}}))
            (codex / "hooks.json").write_text(json.dumps({"hooks": {"Stop": [mine]}}))
            (claude / "CLAUDE.md").write_text("mine\n<!-- metodologia:start -->\nx\n<!-- metodologia:end -->\n")
            (codex / "AGENTS.md").write_text("<!-- metodologia:start -->\nx\n<!-- metodologia:end -->\n")
            (claude / "skills" / "metodologia").symlink_to(home)
            original_home = Path.home
            Path.home = staticmethod(lambda: home)
            try:
                machine.clean_accounts([claude], [codex], set(), home / "backup")
            finally:
                Path.home = original_home
            settings = json.loads((claude / "settings.json").read_text())
            self.assertEqual(settings, {"theme": "dark", "hooks": {"Stop": [other]}})
            self.assertFalse((codex / "hooks.json").exists())
            self.assertEqual((claude / "CLAUDE.md").read_text(), "mine\n")
            self.assertFalse((codex / "AGENTS.md").exists())
            self.assertFalse((claude / "skills" / "metodologia").is_symlink())
            self.assertTrue((home / "backup" / "accounts" / "claude" / "settings.json").exists())


if __name__ == "__main__":
    unittest.main()
