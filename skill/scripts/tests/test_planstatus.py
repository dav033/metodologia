"""Read-only plan status: derived difficulty, legacy and scheduler overlays, listing, fingerprint, no writes."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))

import bt_planstatus as ps  # noqa: E402


def contract_task(tid, milestone, complexity, after=()):
    return {"id": tid, "milestone_id": milestone, "title": f"Task {tid}", "objective": "x", "repository": "r",
            "after": list(after), "complexity": complexity, "scope": "small_change", "risk": "low",
            "coupling": "isolated", "confidence": "high", "estimated_minutes": 10, "kind": "implement"}


PLAN = {"schema_version": "1.0.0", "plan_id": "REQ-001", "revision": 2, "spec_ref": "SPEC.md",
        "milestones": [{"id": "M1", "title": "First", "acceptance_criteria": ["a"]},
                       {"id": "M2", "title": "Second", "acceptance_criteria": ["b"]}],
        "tasks": [contract_task("T1", "M1", "low"), contract_task("T2", "M1", "medium", ["T1"]),
                  contract_task("T3", "M2", "high", ["T2"]), contract_task("T4", "M2", "extreme", ["T3"])]}


def snapshot_tree(root: Path) -> dict[str, tuple[int, str]]:
    return {str(p): (p.stat().st_mtime_ns, hashlib.sha256(p.read_bytes()).hexdigest())
            for p in sorted(root.rglob("*")) if p.is_file()}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()


    def req(self, project="demo", name="REQ-001-demo", *, plan=True, md="status: approved", contract=PLAN):
        rdir = self.root / project / "requirements" / name
        rdir.mkdir(parents=True, exist_ok=True)
        if plan:
            (rdir / "PLAN.md").write_text(f"---\n{md}\n---\n# Plan — {name[:7]} — Demo title\n", encoding="utf-8")
        if contract is not None:
            (rdir / "PLAN.json").write_text(json.dumps(contract), encoding="utf-8")
        return rdir










class LegacyPlanMarkdown(Base):
    def test_plan_without_contract_falls_back_to_markdown(self):
        rdir = self.req(contract=None)
        (rdir / "PLAN.md").write_text(
            "---\nstatus: approved\n---\n# Plan — REQ-001 — Old\n### M1 — Start\n"
            "- [x] T1 — Do it · complexity: S\n- [ ] T2 — Next · after: T1\n### M2 — End\n- [ ] T3 — Last\n",
            encoding="utf-8")
        status = ps.plan_status("demo", rdir)
        self.assertFalse(status["plan"]["has_contract"])
        self.assertEqual([m["id"] for m in status["milestones"]], ["M1", "M2"])
        self.assertEqual(status["summary"]["tasks_done"], 1)
        self.assertEqual(status["milestones"][0]["difficulty"], "low")
        self.assertIsNone(status["milestones"][1]["difficulty"])
        self.assertEqual(status["milestones"][0]["tasks"][1]["after"], ["T1"])








if __name__ == "__main__":
    unittest.main()
