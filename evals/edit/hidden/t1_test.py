import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "skill" / "scripts"))
import bt_workspace as ws

class T(unittest.TestCase):
    def test_longest_prefix_wins_in_any_order(self):
        for order in ([("/x/app", "a"), ("/x/app/sub", "b")], [("/x/app/sub", "b"), ("/x/app", "a")]):
            root = Path(tempfile.mkdtemp()); (root / ".state").mkdir()
            (root / ".state" / "repos.json").write_text(json.dumps(dict(order)))
            self.assertEqual(ws.project_for_path(root, "/x/app/sub/src"), "b")
            self.assertEqual(ws.project_for_path(root, "/x/app/other"), "a")
            self.assertIsNone(ws.project_for_path(root, "/x/apple"))

if __name__ == "__main__":
    unittest.main()
