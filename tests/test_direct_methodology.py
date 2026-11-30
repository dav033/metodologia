"""Preserved file-based workflow and absence of retired execution facilities."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CLI = REPO / "skill/scripts/bitacora.py"


class DirectMethodologyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="direct-methodology-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.env = {**os.environ, "BITACORA_ROOT": str(self.root / "bitacora"),
                    "BITACORA_PROJECT": "demo", "PYTHONPATH": str(CLI.parent)}

    def cli(self, *args, stdin=None):
        result = subprocess.run([sys.executable, str(CLI), "--project", "demo", *args],
                                cwd=self.root, env=self.env, input=stdin, text=True,
                                capture_output=True, timeout=30, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_retired_commands_are_rejected(self):
        for command in ("web", "serve", "serve-remote", "components", "graph", "scheduler-run",
                        "scheduler-watch", "delegate", "launch", "run", "handoff", "planner", "stage", "sessions"):
            with self.subTest(command=command):
                result = subprocess.run([sys.executable, str(CLI), command], env=self.env,
                                        capture_output=True, text=True, timeout=30, check=False)
                self.assertEqual(result.returncode, 2)
                self.assertIn("invalid choice", result.stderr)

    def test_requirements_approval_and_progress_need_only_files(self):
        self.cli("init")
        spec = Path(self.cli("req", "new", "Direct work").strip())
        rid = "-".join(spec.parent.name.split("-")[:2])
        plan = Path(self.cli("req", "plan", rid).strip())
        plan.write_text("---\nstatus: draft\n---\n# Direct work\n\n### M1 — Work\n"
                        "- [x] T1 — Inspect\n- [ ] T2 — Implement\n", encoding="utf-8")
        self.assertIn("approved", self.cli("plan", "approve", rid))
        status = json.loads(self.cli("plan-status", rid, "--json"))
        self.assertEqual(status["summary"]["tasks_done"], 1)
        self.assertEqual(status["summary"]["tasks_total"], 2)
        self.assertEqual(status["run"]["authority"], "files")
        self.assertFalse((spec.parent / "RUN.json").exists())
        self.cli("index")
        index = (spec.parents[2] / "INDEX.md").read_text()
        self.assertIn(rid, index)
        self.assertNotIn("http://127.0.0.1", index)

    def test_question_round_answers_remain_available_in_cli(self):
        self.cli("init")
        spec = Path(self.cli("req", "new", "Questions").strip())
        rid = "-".join(spec.parent.name.split("-")[:2])
        question = self.root / "round.json"
        question.write_text(json.dumps({"title": "Scope", "questions": [
            {"id": "q1", "text": "Purpose?", "type": "open"}]}))
        self.cli("round", "new", rid, "--file", str(question))
        answers = self.root / "answers.json"
        answers.write_text(json.dumps({"q1": {"text": "Keep the bitácora"}}))
        self.cli("round", "answer", rid, "--file", str(answers))
        self.assertIn("Keep the bitácora", self.cli("round", "show", rid))

    def test_hooks_do_not_require_ui_or_orchestrator_modules(self):
        self.cli("init")
        raw = self.cli("hook", "start", "--harness", "codex",
                       stdin=json.dumps({"cwd": str(self.root), "session_id": "direct-test"}))
        self.assertIn("file-based bitácora", json.loads(raw)["hookSpecificOutput"]["additionalContext"])
        result = subprocess.run([sys.executable, "-c", ("import bitacora,sys,json; "
                                 "print(json.dumps([m for m in sys.modules if m.startswith("
                                 "('bt_scheduler','bt_durable','bt_server','bt_delegate','bt_design'))]))")],
                                env=self.env, capture_output=True, text=True, timeout=30, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_retired_source_and_ui_are_absent(self):
        for folder in ("remote", "skill/ui", "skill/agents", "skill/assets",
                       "skill/scripts/bt_scheduler_core", "skill/scripts/bt_durable"):
            self.assertFalse((REPO / folder).exists(), folder)


if __name__ == "__main__":
    unittest.main()
