import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "skill" / "scripts"))
import bt_hooks

class T(unittest.TestCase):
    def test_cache_and_others(self):
        self.assertTrue(bt_hooks._ephemeral(Path.home() / ".cache" / "x" / "repo"))
        self.assertTrue(bt_hooks._ephemeral(Path("/tmp/abc")))
        self.assertTrue(bt_hooks._ephemeral(Path.home() / "dev" / "scratchpad" / "r"))
        self.assertFalse(bt_hooks._ephemeral(Path.home() / "dev" / "pictures"))

if __name__ == "__main__":
    unittest.main()
