"""Plan progress from project files; never reads retired execution engines."""
from __future__ import annotations

import json
import re
from pathlib import Path

from bt_core import ROOT, _front
from bt_planner.contract import validate

_TASK = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(T\d+(?:\.\d+)?[a-z]?)\s*(?:—|–|--|-|:)\s*(.+)$")
_MILESTONE = re.compile(r"^#{2,4}\s+(M\d+)\b\s*(?:—|–|--|-|:)?\s*(.*)$")


def _root(root: Path | None = None) -> Path:
    return ROOT if root is None else root


def plan_status(project: str, req_dir: Path) -> dict:
    path = Path(req_dir)
    plan = path / "PLAN.md"
    text = plan.read_text(encoding="utf-8") if plan.exists() else ""
    milestones, tasks = [], []
    mid = None
    for line in text.splitlines():
        match = _MILESTONE.match(line)
        if match:
            mid = match[1]
            milestones.append({"id": mid, "title": match[2]})
        match = _TASK.match(line)
        if match:
            title = match[3]
            complexity = re.search(r"\bcomplexity:\s*(S|M|L|low|medium|high|extreme)\b", title)
            after = re.search(r"\bafter:\s*([^·]+)", title)
            value = complexity[1] if complexity else None
            tasks.append({"id": match[2], "title": title.split("·")[0].strip(), "milestone_id": mid,
                          "complexity": {"S": "low", "M": "medium", "L": "high"}.get(value, value),
                          "after": re.findall(r"T\d+(?:\.\d+)?[a-z]?", after[1]) if after else [],
                          "state": "completed" if match[1].lower() == "x" else "pending"})
    contract = None
    if (path / "PLAN.json").exists():
        contract = json.loads((path / "PLAN.json").read_text(encoding="utf-8"))
        report = validate(contract)
        if not report.ok:
            raise ValueError("PLAN_INVALID: " + "; ".join(report.errors))
        states = {t["id"]: t["state"] for t in tasks}
        milestones = [{"id": m["id"], "title": m.get("title")} for m in contract["milestones"]]
        tasks = [{**t, "state": states.get(t["id"], "pending")} for t in contract["tasks"]]
    known = {m["id"] for m in milestones}
    for task in tasks:
        mid = task.get("milestone_id")
        if mid not in known:
            milestones.append({"id": mid, "title": "Tasks"})
            known.add(mid)
        task.update({"attempt": None, "attempts": 0})
    levels = ("low", "medium", "high", "extreme")
    for milestone in milestones:
        group = [t for t in tasks if t.get("milestone_id") == milestone["id"]]
        done = sum(t["state"] == "completed" for t in group)
        difficulties = [t.get("complexity") for t in group if t.get("complexity") in levels]
        milestone.update({"tasks": group, "progress": {"done": done, "total": len(group)},
                          "state": "completed" if group and done == len(group) else "pending",
                          "difficulty": max(difficulties, key=levels.index) if difficulties else None})
    return {"project": project, "req_id": "-".join(path.name.split("-")[:2]),
            "title": next((line[2:] for line in text.splitlines() if line.startswith("# ")), None),
            "plan": {"status": _front(plan, "status"), "has_contract": contract is not None},
            "run": {"authority": "files", "status": "direct", "active": False},
            "summary": {"tasks_total": len(tasks), "tasks_done": sum(t["state"] == "completed" for t in tasks),
                        "milestones_total": len(milestones), "difficulty": None,
                        "milestones_done": sum(m["state"] == "completed" for m in milestones)},
            "milestones": milestones, "design_subplans": []}


def list_plans(root: Path | None = None, include_inactive: bool = True) -> list[dict]:
    if not include_inactive:
        return []
    rows = []
    for path in sorted(_root(root).glob("*/requirements/REQ-*/PLAN.md")):
        value = plan_status(path.parents[2].name, path.parent)
        rows.append({"project": value["project"], "req_id": value["req_id"], "active": False,
                     "plan_status": value["plan"]["status"]})
    return rows
