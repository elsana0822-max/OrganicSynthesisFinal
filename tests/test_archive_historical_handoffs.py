"""Archive inventory safety tests."""
import hashlib
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import archive_historical_handoffs as archive


class ArchiveHistoricalHandoffTests(unittest.TestCase):
    def test_single_prompt_file_inventory_includes_size_and_sha256(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "request.md"
            content = "legacy prompt\n".encode()
            path.write_bytes(content)
            self.assertEqual(archive.inventory(path), [{
                "relative_path": "request.md", "bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest(),
            }])


if __name__ == "__main__":
    unittest.main()
