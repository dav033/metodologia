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

    def test_machine_mode_refuses_fake_home_and_temp_checkouts(self):
        import os
        from unittest import mock
        with mock.patch.dict(os.environ, {"HOME": "/tmp/fake-home"}):
            self.assertFalse(machine.supported())
        self.assertFalse(machine.supported(Path("/tmp/x/metodologia")))
        self.assertFalse(machine.supported(Path.home() / ".cache" / "bench" / "metodologia"))
        self.assertFalse(machine.supported(Path.home() / "work" / "scratchpad" / "metodologia"))

    def test_install_script_with_throwaway_home_never_touches_etc(self):
        import os
        import subprocess
        before = {p: p.read_bytes() for p in [Path("/etc/claude-code/managed-settings.d/50-metodologia.json"),
                                               Path("/etc/codex/requirements.toml")] if p.exists()}
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / ".claude").mkdir()
            (home / ".codex").mkdir()
            env = {"PATH": os.environ["PATH"], "HOME": str(home), "BITACORA_ROOT": str(home / "bit")}
            res = subprocess.run([sys.executable, str(REPO / "install.py"), "--core-only"], env=env, cwd=tmp,
                                 capture_output=True, text=True, timeout=120, check=False)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertNotIn("machine-wide", res.stdout)
        for path, data in before.items():
            self.assertEqual(path.read_bytes(), data)


if __name__ == "__main__":
    unittest.main()
