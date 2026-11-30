"""A worktree or temp clone must not evict a project's main checkout from its workspace."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "skill/scripts"))

import bt_workspace as ws  # noqa: E402


def git_repo(path: Path, remote: str) -> Path:
    path.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(path)], check=True)
    subprocess.run(["git", "-C", str(path), "remote", "add", "origin", remote], check=True)
    return path


class WorkspaceRegistrationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="ws-registration-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "bitacora"
        (self.root / "demo").mkdir(parents=True)

    def test_worktree_with_same_remote_keeps_existing_checkout(self):
        remote = "https://github.com/x/demo.git"
        main = git_repo(self.base / "demo", remote)
        worktree = git_repo(self.base / "demo-wt", remote)
        ws.add_repo(self.root, "demo", main, "app")
        ws.add_repo(self.root, "demo", worktree, "wt")
        self.assertEqual(set(ws.meta(self.root, "demo")["repos"]), {"app", "wt"})
        self.assertEqual(ws.project_for_path(self.root, main / "src"), "demo")

    def test_same_remote_replaces_checkout_that_no_longer_exists(self):
        remote = "https://github.com/x/demo.git"
        old = git_repo(self.base / "old", remote)
        ws.add_repo(self.root, "demo", old, "app")
        subprocess.run(["rm", "-rf", str(old)], check=True)
        ws.add_repo(self.root, "demo", git_repo(self.base / "new", remote), "app2")
        self.assertEqual(set(ws.meta(self.root, "demo")["repos"]), {"app2"})


if __name__ == "__main__":
    unittest.main()
