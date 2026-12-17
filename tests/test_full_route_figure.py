"""Verify the report-only figure is reproducible from the saved route record."""
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

from PIL import Image
from rdkit import Chem

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local"
FIGURE = RUN / "analysis/experiment08/figures/celecoxib_full_two_step_route.png"
FIGURE_MANIFEST = RUN / "analysis/experiment08/figure_manifest.json"


class FullRouteFigureTests(unittest.TestCase):
    def test_full_route_figure_uses_saved_reaction_structures_and_hashes(self):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/draw_full_route.py")],
                                cwd=ROOT, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = json.loads(FIGURE_MANIFEST.read_text(encoding="utf-8"))
        digest = hashlib.sha256(FIGURE.read_bytes()).hexdigest()
        self.assertEqual(manifest["figure_sha256"], digest)
        self.assertEqual(manifest["target_inchikey"], "RZEKVGVHFLEQIL-UHFFFAOYSA-N")
        self.assertEqual([step["step_id"] for step in manifest["source_steps"]],
                         ["AIZ-R01-S01", "AIZ-R01-S02"])
        self.assertEqual(manifest["source_steps"][0]["source_type"],
                         "literature_expansion_not_ai_prediction")
        self.assertTrue(any("[ClH]" in step["reaction_smiles"]
                            for step in manifest["source_steps"]))
        with Image.open(FIGURE) as image:
            self.assertEqual(image.size, (3000, 1740))
            self.assertEqual(image.format, "PNG")


if __name__ == "__main__":
    unittest.main()
