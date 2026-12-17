"""The compact authoring facts must carry all report-critical values and limits."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"


class CanonicalAuthoringFactsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.facts = json.loads((CURRENT / "report_facts.json").read_text(encoding="utf-8"))
        cls.md = (CURRENT / "report_facts.md").read_text(encoding="utf-8")

    def test_route_conditions_yields_and_failure_evidence_are_indexed(self):
        facts = self.facts
        self.assertEqual(facts["route"]["selected_route_id"], "AIz-R01-LITEXP")
        self.assertEqual([x["step_id"] for x in facts["route"]["reaction_steps"]],
                         ["AIZ-R01-S01", "AIZ-R01-S02"])
        for step in ("AIZ-R01-S01", "AIZ-R01-S02"):
            for model in ("askcos_context_recommender", "parrot"):
                result = next(x for x in facts["conditions"] if x["step_id"] == step and x["model_id"] == model)
                self.assertEqual(len(result["candidates"]), 3)
        self.assertTrue(all(x is None for x in facts["yieldbert"]["accepted_yield_percent"].values()))
        self.assertTrue(any(x.get("model_id") == "synthex" for x in facts["route"]["synth_ex"]))
        self.assertIn("not an AI prediction", self.md)

    def test_drfp_mopac_and_all_five_route_compound_properties_are_present(self):
        facts = self.facts
        metrics = facts["drfp_experiment05"]["metrics"]
        self.assertEqual(metrics["rows"], {"train": 9564, "test": 2391})
        self.assertIn("MAE_percentage_points", metrics["test"])
        self.assertIn("baseline_test", metrics)
        self.assertEqual(len(facts["mopac"]["initial_experiment02"]), 6)
        self.assertEqual(len(facts["mopac"]["followup_experiment03"]), 6)
        self.assertTrue(all(x.get("best_attempt") for x in facts["mopac"]["followup_experiment03"]))
        self.assertEqual(len(facts["epi_suite"]["compounds"]), 5)
        celecoxib = facts["epi_suite"]["celecoxib_experiment06"]["predicted_properties"]
        self.assertEqual(celecoxib["water_solubility"]["value"], 4.341)
        self.assertIn("DRFP", self.md)
        self.assertIn("GNORM", self.md)
        self.assertIn("4.341", self.md)

    def test_accessibility_values_and_all_ten_figure_assets_are_available(self):
        with (ROOT / self.facts["rdkit_accessibility"]["summary_csv"]).open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 30)
        self.assertTrue(any(x["reactive_site"] == "carbonyl_C_1" for x in rows))
        manifest = json.loads((CURRENT / "required_figures.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["required_count"], 10)
        for figure in manifest["figures"]:
            asset = CURRENT / figure["path"]
            self.assertTrue(asset.is_file(), figure["id"])
            self.assertEqual(__import__("hashlib").sha256(asset.read_bytes()).hexdigest(), figure["sha256"])


if __name__ == "__main__":
    unittest.main()
