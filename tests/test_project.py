"""Evidence integrity regression tests; fixtures are synthetic and temporary."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts/project.py"
SPEC = importlib.util.spec_from_file_location("project", MODULE_PATH)
project = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(project)


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "inputs").mkdir()
        (self.root / "config").mkdir()
        self.target = {"schema_version": 1, "target_id": "test", "smiles": "CCO"}
        project.write_json(self.root / "inputs/target.json", self.target)
        project.write_json(self.root / "config/project.json", {
            "schema_version": 1, "target_file": "inputs/target.json",
            "report": {"limit_pages": 20},
        })
        for name in project.REQUIRED_FILES:
            file = self.root / name
            if not file.exists():
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("Synthetic test instructions.\n", encoding="utf-8")
        self.run = project.init_run("test-run", self.root)
        self.results = project.read_json(self.run / "results.json")

    def tearDown(self):
        self.temp.cleanup()

    def add_route(self):
        (self.run / "raw/route.json").write_text('{"fixture": true}', encoding="utf-8")
        self.results["stage_status"]["routes"] = "ok"
        self.results["routes"] = [{
            "route_id": "R1", "model_id": "fixture", "status": "ok",
            "raw_path": "raw/route.json", "steps": [{
                "step_id": "S1", "reaction_smiles": "C.CO>>CCO",
                "reactants": ["C", "CO"], "product_smiles": "CCO",
            }],
        }]

    def test_new_run_is_not_ready_and_never_overwrites(self):
        bundle = project.build_bundle(self.run, self.root)
        self.assertFalse(bundle["ready_for_report"])
        self.assertEqual(bundle["evidence"], [])
        with self.assertRaises(project.ValidationError):
            project.init_run("test-run", self.root)

    def test_traversal_and_escape_rejected(self):
        with self.assertRaises(project.ValidationError):
            project.init_run("../escape", self.root)
        self.add_route()
        self.results["routes"][0]["raw_path"] = "../target.json"
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)

    def test_missing_evidence_not_accepted(self):
        self.add_route()
        (self.run / "raw/route.json").unlink()
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)

    def test_recorded_failure_is_reportable_but_requires_actual_log(self):
        self.results["stage_status"] = {
            "routes": "failed_execution", "conditions": "blocked", "yields": "blocked"}
        self.results["failures"] = [{
            "stage": stage, "model_id": "fixture", "status": status,
            "reason": "Synthetic fixture: upstream environment unavailable", "raw_path": None,
        } for stage, status in self.results["stage_status"].items()]
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)
        (self.run / "raw/failure.txt").write_text("fixture execution error\n", encoding="utf-8")
        self.results["failures"][0]["raw_path"] = "raw/failure.txt"
        project.write_json(self.run / "results.json", self.results)
        self.assertTrue(project.build_bundle(self.run, self.root)["ready_for_report"])

    def test_out_of_domain_numeric_yield_rejected_real_zero_allowed(self):
        self.add_route()
        (self.run / "raw/yield.json").write_text('{"fixture_percent": 0}', encoding="utf-8")
        self.results["stage_status"]["yields"] = "ok"
        self.results["yields"] = [{
            "route_id": "R1", "step_id": "S1", "model_id": "fixture", "status": "ok",
            "raw_path": "raw/yield.json", "value_percent": 0, "applicability": "out_of_domain",
        }]
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)
        self.results["yields"][0]["applicability"] = "in_domain"
        evidence = project.validate_results(self.results, self.target, self.run)
        self.assertEqual(len(evidence), 2)
        self.results["yields"][0]["value_percent"] = float("nan")
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)

    def test_unknown_step_not_accepted(self):
        self.add_route()
        self.results["conditions"] = [{
            "route_id": "R1", "step_id": "missing", "model_id": "fixture",
            "status": "ok", "candidates": [{"solvent": "unknown"}], "raw_path": "raw/route.json",
        }]
        self.results["stage_status"]["conditions"] = "ok"
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)

    def test_api_keys_not_bundled(self):
        self.add_route()
        (self.run / "raw/route.json").write_text(
            '"authorization: Bearer ' + "A" * 30 + '"', encoding="utf-8")
        with self.assertRaises(project.ValidationError):
            project.validate_results(self.results, self.target, self.run)

    def test_alternate_input_supported(self):
        alternate = dict(self.target, target_id="another", smiles="CC")
        project.write_json(self.root / "inputs/another.json", alternate)
        run = project.init_run("another-run", self.root, "inputs/another.json")
        self.assertEqual(project.read_json(run / "target.json")["target_id"], "another")
        self.assertEqual(project.check_project(self.root, "inputs/another.json")["target_id"], "another")


if __name__ == "__main__":
    unittest.main()
