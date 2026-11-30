"""Isolated filesystem and Git fixtures for preserved workflow tests."""
import os
import subprocess
import tempfile
from pathlib import Path

TMP = Path(os.environ.get("BITACORA_TEST_ROOT") or tempfile.mkdtemp(prefix="direct-test-"))
os.environ.setdefault("BITACORA_TEST_ROOT", str(TMP))
os.environ.setdefault("BITACORA_ROOT", str(TMP / "bitacora"))
SCRIPTS = Path(__file__).resolve().parent.parent

def git(cwd, *args):
    done = subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@t", "-c", "core.hooksPath=/dev/null", *args],
                          cwd=str(cwd), capture_output=True, text=True, check=False)
    if done.returncode:
        raise RuntimeError(f"git {args}: {done.stderr}")
    return done.stdout.strip()

def make_repo(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    git(path, "init", "-q", "-b", "main")
    (path / "README.md").write_text("original\n")
    git(path, "add", "-A")
    git(path, "commit", "-q", "-m", "initial")
    return path

def evidence_for(tid):
    texts = {"complexity": "One module with a known pattern", "scope": "A single focused change to behaviour",
             "duration": "About half an hour of careful work", "risk": "Moderate: other code depends on it",
             "coupling": "Shares one contract with its neighbours", "confidence": "Similar changes were made before"}
    return {key: {"evidence": ["spec:SPEC.md"], "justification": f"{text} in {tid}"} for key, text in texts.items()}

def task(tid, after=(), kind="implement", paths=None, command="pytest -q", category="functional", **over):
    paths = paths if paths is not None else [f"src/{tid.lower()}.py"]
    if command == "pytest -q":
        command = f"pytest {paths[0]}"
    base = {"id": tid, "milestone_id": "M1", "title": f"Task {tid}", "objective": f"Deliver task {tid} completely",
            "repository": "app", "after": list(after), "complexity": "medium", "scope": "small_change",
            "estimated_minutes": 30, "risk": "medium", "coupling": "medium", "confidence": "medium",
            "estimate_rationale": "Known pattern in this module",
            "classification_evidence": evidence_for(tid),
            "expected_paths": paths, "shared_resources": ["contract"],
            "acceptance_criteria": [f"{tid} behaves as described"], "covers": ["R1"], "kind": kind,
            "verification": [{"type": "command", "value": command, "purpose": f"{tid} behaves as described",
                              "category": category}] if command else [{"type": "manual", "value": "look",
                                                                         "purpose": f"{tid} behaves as described"}]}
    base.update(over)
    return base

def plan(*tasks):
    return {"schema_version": "1.2.0", "plan_id": "REQ-X", "revision": 1, "spec_ref": "SPEC.md", "requirements": ["R1"],
            "milestones": [{"id": "M1", "title": "Base", "acceptance_criteria": ["Everything is delivered"]}],
            "tasks": list(tasks)}
