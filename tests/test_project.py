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

    def test_target_specific_evidence_is_separate_and_not_leaked(self):
        evidence = self.root / "skill/synthesis-report/references/celecoxib-evidence.md"
        evidence.parent.mkdir(parents=True, exist_ok=True)
        evidence.write_text("Celecoxib-only synthetic fact.\n", encoding="utf-8")

        celecoxib_target = {"schema_version": 1, "target_id": "celecoxib", "smiles": "CCO"}
        project.write_json(self.root / "inputs/celecoxib.json", celecoxib_target)
        project.write_json(self.root / "config/project.json", {
            "schema_version": 1, "target_file": "inputs/celecoxib.json",
            "report": {"limit_pages": 20}})
        celecoxib_run = project.init_run("celecoxib-fixture", self.root)
        celecoxib_bundle = project.build_bundle(celecoxib_run, self.root)
        self.assertEqual([item["path"] for item in celecoxib_bundle["target_evidence"]],
                         ["skill/synthesis-report/references/celecoxib-evidence.md"])
        self.assertEqual(celecoxib_bundle["target_evidence"][0]["target_id"], "celecoxib")
        self.assertEqual(celecoxib_bundle["target_evidence"][0]["content"],
                         "Celecoxib-only synthetic fact.\n")
        self.assertNotIn("celecoxib-evidence.md",
                         [item["path"] for item in celecoxib_bundle["instructions"]])

        other_target = {"schema_version": 1, "target_id": "other", "smiles": "CCO"}
        project.write_json(self.root / "inputs/other.json", other_target)
        project.write_json(self.root / "config/project.json", {
            "schema_version": 1, "target_file": "inputs/other.json",
            "report": {"limit_pages": 20}})
        other_run = project.init_run("other-fixture", self.root)
        other_bundle = project.build_bundle(other_run, self.root)
        self.assertEqual(other_bundle["target_evidence"], [])
        self.assertNotIn("Celecoxib-only synthetic fact.", json.dumps(other_bundle))

    def test_bundle_indexes_figures_and_manifest_hashes(self):
        figure = self.run / "analysis/figures/route.png"
        figure.parent.mkdir(parents=True)
        figure.write_bytes(b"synthetic image bytes")
        figure_manifest = self.run / "analysis/figure_manifest.json"
        figure_manifest.write_text('{"figure":"analysis/figures/route.png"}\n', encoding="utf-8")
        bundle = project.build_bundle(self.run, self.root)
        self.assertEqual(bundle["figures"], [{
            "path": "analysis/figures/route.png", "bytes": len(b"synthetic image bytes"),
            "sha256": project.sha256_bytes(b"synthetic image bytes")}])
        self.assertEqual(bundle["figure_manifests"][0]["path"], "analysis/figure_manifest.json")
        self.assertEqual(bundle["figure_manifests"][0]["sha256"],
                         project.sha256_bytes(figure_manifest.read_text(encoding="utf-8").encode()))

    def test_bundle_text_hash_is_stable_across_crlf_and_lf(self):
        evidence_path = self.run / "raw/line_endings.txt"
        evidence_path.write_bytes(b"\xef\xbb\xbffirst\r\nsecond\r\n")
        first = project.evidence_entry(self.run, "raw/line_endings.txt")
        evidence_path.write_bytes(b"first\nsecond\n")
        second = project.evidence_entry(self.run, "raw/line_endings.txt")
        self.assertEqual(first["content"], "first\nsecond\n")
        self.assertEqual(first["sha256"], second["sha256"])
        self.assertEqual(first["hash_normalization"], "UTF-8 BOM removed; CRLF/CR normalized to LF")

        instruction = self.root / project.INSTRUCTION_FILES[0]
        instruction.write_bytes(b"skill line one\r\nskill line two\r\n")
        lf_bundle = project.build_bundle(self.run, self.root)
        lf_instruction = lf_bundle["instructions"][0]
        instruction.write_bytes(b"skill line one\nskill line two\n")
        normalized_bundle = project.build_bundle(self.run, self.root)
        normalized_instruction = normalized_bundle["instructions"][0]
        self.assertEqual(lf_instruction["content"], normalized_instruction["content"])
        self.assertEqual(lf_instruction["sha256"], normalized_instruction["sha256"])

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

    def literature_source(self):
        (self.root / "literature").mkdir(exist_ok=True)
        path = self.root / "literature/fixture.json"
        project.write_json(path, {
            "schema_version": 1, "target_id": "test", "evidence_type": "literature",
            "ai_inference_executed": False, "route_id": "LIT-FIXTURE",
            "source": {"source_id": "fixture-only", "url": "https://example.invalid/fixture"},
            "steps": [{"step_id": "LIT-FIXTURE-S1", "evidence_type": "literature",
                       "yield_percent": 90, "yield_scope": "step", "yield_type": "isolated"}],
        })
        return path

    def test_literature_is_snapshotted_without_promoting_stage_status(self):
        source = self.literature_source()
        snapshot = project.attach_literature(self.run, source, self.root)
        self.assertEqual(snapshot.read_bytes(), source.read_bytes())
        bundle = project.build_bundle(self.run, self.root)
        self.assertFalse(bundle["ready_for_report"])
        self.assertEqual(bundle["results"]["stage_status"], self.results["stage_status"])
        for stage in project.STAGES:
            self.assertEqual(bundle["results"][stage], [])
        self.assertEqual(len(bundle["evidence"]), 1)
        self.assertIn('"yield_percent": 90', bundle["evidence"][0]["content"])
        self.assertEqual(project.attach_literature(self.run, source, self.root), snapshot)
        self.assertEqual(len(project.read_json(self.run / "results.json")["literature"]), 1)

    def test_literature_wrong_target_and_changed_snapshot_are_rejected(self):
        source = self.literature_source()
        content = project.read_json(source)
        content["target_id"] = "other"
        project.write_json(source, content)
        with self.assertRaisesRegex(project.ValidationError, "target"):
            project.attach_literature(self.run, source, self.root)
        content["target_id"] = "test"
        project.write_json(source, content)
        snapshot = project.attach_literature(self.run, source, self.root)
        snapshot.write_text(snapshot.read_text() + " ", encoding="utf-8")
        with self.assertRaisesRegex(project.ValidationError, "hash mismatch"):
            project.build_bundle(self.run, self.root)

    def test_literature_cannot_be_used_as_predicted_yield(self):
        source = self.literature_source()
        self.add_route()
        project.write_json(self.run / "results.json", self.results)
        snapshot = project.attach_literature(self.run, source, self.root)
        results = project.read_json(self.run / "results.json")
        results["stage_status"]["yields"] = "ok"
        results["yields"] = [{
            "route_id": "R1", "step_id": "S1", "model_id": "fixture", "status": "ok",
            "raw_path": snapshot.relative_to(self.run).as_posix(),
            "value_percent": 90, "applicability": "in_domain",
        }]
        with self.assertRaisesRegex(project.ValidationError, "Literature evidence"):
            project.validate_results(results, self.target, self.run)
        # Renaming a literature-labelled file is not a valid model provenance conversion.
        copied = self.run / "raw/renamed.json"
        copied.write_bytes(snapshot.read_bytes())
        results["yields"][0]["raw_path"] = "raw/renamed.json"
        with self.assertRaisesRegex(project.ValidationError, "Literature-labelled"):
            project.validate_results(results, self.target, self.run)

    def test_partial_step_coverage_cannot_look_ready(self):
        self.add_route()
        second = dict(self.results["routes"][0]["steps"][0], step_id="S2")
        self.results["routes"][0]["steps"].append(second)
        for stage in ("conditions", "yields"):
            self.results["stage_status"][stage] = "ok"
        self.results["conditions"] = [{
            "route_id": "R1", "step_id": "S1", "model_id": "fixture", "status": "ok",
            "raw_path": "raw/route.json", "candidates": [{"rank": 1}],
        }]
        self.results["yields"] = [{
            "route_id": "R1", "step_id": "S1", "model_id": "fixture", "status": "ok",
            "raw_path": "raw/route.json", "value_percent": 0, "applicability": "in_domain",
        }]
        project.write_json(self.run / "results.json", self.results)
        bundle = project.build_bundle(self.run, self.root)
        self.assertFalse(bundle["ready_for_report"])
        self.assertEqual({x["step_id"] for x in bundle["report_coverage"]["missing"]}, {"S2"})
        for stage in ("conditions", "yields"):
            self.results["stage_status"][stage] = "partial"
            self.results["failures"].append({
                "stage": stage, "route_id": "R1", "step_id": "S2", "model_id": "fixture",
                "status": "blocked", "reason": "Synthetic fixture: this stage is unavailable.",
            })
        project.write_json(self.run / "results.json", self.results)
        self.assertTrue(project.build_bundle(self.run, self.root)["ready_for_report"])

    def test_configured_comparison_model_cannot_be_silently_omitted(self):
        self.add_route()
        self.results["failures"] = [
            {"stage": stage, "model_id": "primary", "status": "blocked", "reason": "fixture"}
            for stage in ("conditions", "yields")]
        config = {"conditions": {"primary_model": "primary", "comparison_model": "comparison"},
                  "yields": {"model_ids": ["primary"]}}
        coverage = project.report_coverage(self.results, config)
        self.assertFalse(coverage["complete"])
        self.assertEqual(len(coverage["missing"]), 1)
        self.assertEqual(coverage["missing"][0]["model_id"], "comparison")


if __name__ == "__main__":
    unittest.main()
