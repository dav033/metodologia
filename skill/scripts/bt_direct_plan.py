"""Validate and freeze file-based plans without an execution engine."""
from __future__ import annotations

from pathlib import Path

from bt_planner import cli, sync


def run(action: str, rdir: Path, **kwargs) -> int:
    return cli.run(action, rdir, **kwargs)


def check_approval(rdir: Path) -> None:
    if (rdir / "PLAN.json").exists():
        report = sync.check(rdir)
        if not report.ok:
            raise SystemExit("PLAN_INVALID: " + "; ".join(report.errors))


def freeze(rdir: Path) -> None:
    if (rdir / "PLAN.json").exists() and run("freeze", rdir) != 0:
        raise SystemExit("PLAN_FREEZE_FAILED: inspect plan-json check before retrying")
