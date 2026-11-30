import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "skill" / "scripts"))
import bt_workspace as ws

class T(unittest.TestCase):
    def test_pure_function(self):
        tmp = Path(tempfile.mkdtemp())
        live = tmp / "live"; live.mkdir()
        repos = {"same-path": {"remote": "", "hint": ws.to_hint(tmp / "new")},
                 "gone": {"remote": "https://github.com/x/r.git", "hint": ws.to_hint(tmp / "missing")},
                 "alive": {"remote": "https://github.com/x/r", "hint": ws.to_hint(live)},
                 "other": {"remote": "https://github.com/y/z.git", "hint": ws.to_hint(tmp / "missing2")}}
        got = ws._entries_to_replace(repos, tmp / "new", "https://github.com/x/r.git")
        self.assertEqual(sorted(got), ["gone", "same-path"])
        self.assertEqual(ws._entries_to_replace({}, tmp / "new", ""), [])

if __name__ == "__main__":
    unittest.main()
