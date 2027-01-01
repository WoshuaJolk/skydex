import hashlib
import json
import unittest
from pathlib import Path

CORE = Path(__file__).resolve().parent.parent / "scripts/dexcore"


class CoreCopyTests(unittest.TestCase):
    def test_the_shared_code_was_not_edited_here(self):
        """Change dexes-core and install it again, so every dex gets the same fix."""
        lock = json.loads((CORE / "lock.json").read_text())
        have = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in CORE.glob("*.py")}
        self.assertEqual(have, lock["files"])
