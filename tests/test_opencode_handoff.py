"""Offline handoff invariants; all chemistry/session data here are synthetic."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import project

SPEC = importlib.util.spec_from_file_location("opencode_handoff", SCRIPTS / "opencode_handoff.py")
handoff = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(handoff)


class OpenCodeHandoffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "inputs").mkdir()
        (self.root / "config").mkdir()
        project.write_json(self.root / "inputs/target.json", {
            "schema_version": 1, "target_id": "fixture", "smiles": "CCO"})
        project.write_json(self.root / "config/project.json", {
            "schema_version": 1, "target_file": "inputs/target.json",
            "report": {"limit_pages": 20}})
        for name in project.REQUIRED_FILES:
            path = self.root / name
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"Synthetic instruction for {name}\n", encoding="utf-8")
        self.run = project.init_run("fixture-run", self.root)

    def tearDown(self):
        self.temp.cleanup()

    def make_ready_failure(self):
        results = project.read_json(self.run / "results.json")
        results["stage_status"] = {
            "routes": "failed_execution", "conditions": "blocked", "yields": "blocked"}
        (self.run / "raw/failure.txt").write_text("Synthetic execution error.\n", encoding="utf-8")
        results["failures"] = [{
            "stage": stage, "status": status, "model_id": "fixture-model",
            "reason": "Synthetic fixture; upstream execution unavailable.",
            "raw_path": "raw/failure.txt" if stage == "routes" else None,
        } for stage, status in results["stage_status"].items()]
        project.write_json(self.run / "results.json", results)

    def prepare(self, name="v1", **kwargs):
        return handoff.prepare_handoff(self.run, name, "fixture-provider/solar-pro-4",
                                       "2.0.21", self.root, **kwargs)

    def save_opaque_session_and_report(self, output):
        # Deliberately NOT a real OpenCode export fixture: the collector must not
        # elevate any arbitrary JSON or an assistant self-claim into verified authorship.
        path = output / "session.export.json"
        project.write_json(path, {"synthetic": True, "text": "I am Solar Pro 4"})
        (output / "report.md").write_text("# Synthetic test report\n", encoding="utf-8")
        return path

    def test_not_run_auto_creates_preparation_prompt_and_report_mode_refuses(self):
        output = self.prepare()
        self.assertEqual((self.run / "report_bundle.json").read_bytes(),
                         (output / "report_bundle.json").read_bytes())
        manifest = project.read_json(output / "handoff_manifest.json")
        self.assertEqual(manifest["mode"], "preparation_handoff")
        prompt = (output / "prompt.md").read_text(encoding="utf-8")
        self.assertIn("offline preparation handoff", prompt)
        self.assertIn("Current required instruction", prompt)
        self.assertFalse((output / "report.md").exists())
        review = project.read_json(output / "author_review.template.json")
        self.assertEqual(review["schema_version"], 3)
        self.assertEqual(review["content_review"]["report_path"], "report.md")
        self.assertEqual({x["id"] for x in review["content_review"]["criteria"]},
                         {"structure_mechanism", "conditions", "yields_drfp", "mopac",
                          "epi_ds_rdkit", "synthesis_integration", "references_scope"})
        self.assertTrue(all(x["status"] == "PENDING" for x in review["content_review"]["criteria"]))
        semantic = review["semantic_review"]
        self.assertEqual(semantic["schema_version"], 1)
        self.assertEqual(semantic["target_id"], "fixture")
        self.assertIn("s02_connectivity", {x["id"] for x in semantic["checks"]})
        self.assertTrue(all(x["status"] == "PENDING" for x in semantic["checks"]))
        self.assertTrue(all(x["manually_verified"] is False for x in semantic["checks"]))
        with self.assertRaisesRegex(project.ValidationError, "not_run"):
            self.prepare("report", mode="report")
        session = self.save_opaque_session_and_report(output)
        with self.assertRaisesRegex(project.ValidationError, "Preparation handoff"):
            handoff.collect_record(output, session, self.root)

    def test_documented_failure_includes_full_instructions_and_evidence(self):
        self.make_ready_failure()
        output = self.prepare(mode="report")
        prompt = (output / "prompt.md").read_text(encoding="utf-8")
        bundle = project.read_json(output / "report_bundle.json")
        for instruction in bundle["instructions"]:
            self.assertIn(instruction["content"].replace("\r\n", "\n"), prompt)
            self.assertIn(instruction["sha256"], prompt)
        self.assertIn("Synthetic execution error.", prompt)
        self.assertIn("raw/failure.txt", prompt)
        manifest = project.read_json(output / "handoff_manifest.json")
        self.assertEqual(manifest["mode"], "report_handoff")
        self.assertFalse(manifest["model_called"])
        self.assertFalse(manifest["authorship_verified"])

    def test_target_evidence_is_present_with_bound_hash_and_correct_scope(self):
        evidence_path = self.root / "skill/synthesis-report/references/celecoxib-evidence.md"
        evidence_path.parent.mkdir(parents=True, exist_ok=True)
        evidence_path.write_text("Target-scoped fact for fixture test.\n", encoding="utf-8")
        project.write_json(self.root / "inputs/celecoxib.json", {
            "schema_version": 1, "target_id": "celecoxib", "smiles": "CCO"})
        project.write_json(self.root / "config/project.json", {
            "schema_version": 1, "target_file": "inputs/celecoxib.json",
            "report": {"limit_pages": 20}})
        self.run = project.init_run("celecoxib-fixture", self.root)
        self.make_ready_failure()
        output = self.prepare("target-evidence")
        prompt = (output / "prompt.md").read_text(encoding="utf-8")
        bundle = project.read_json(output / "report_bundle.json")
        entry = bundle["target_evidence"][0]
        self.assertIn("Target-specific evidence for `celecoxib`", prompt)
        self.assertIn(entry["sha256"], prompt)
        self.assertIn("Target-scoped fact for fixture test.", prompt)
        manifest = project.read_json(output / "handoff_manifest.json")
        self.assertIn("skill/synthesis-report/references/celecoxib-evidence.md",
                      [item["path"] for item in manifest["source_files"]])

    def test_existing_attempt_and_path_traversal_are_rejected(self):
        self.prepare()
        with self.assertRaisesRegex(project.ValidationError, "already exists"):
            self.prepare()
        with self.assertRaises(project.ValidationError):
            self.prepare("../outside")
        with self.assertRaises(project.ValidationError):
            handoff.validate_model_reference("ACTUAL_PROVIDER/ACTUAL_SOLAR_PRO4_ID")

    def test_rechecks_current_sources_and_prompt_before_recording(self):
        self.make_ready_failure()
        output = self.prepare()
        session = self.save_opaque_session_and_report(output)
        (self.run / "raw/failure.txt").write_text("Changed evidence.\n", encoding="utf-8")
        with self.assertRaisesRegex(project.ValidationError, "changed after preparation"):
            handoff.collect_record(output, session, self.root)
        (self.run / "raw/failure.txt").write_text("Synthetic execution error.\n", encoding="utf-8")
        (output / "prompt.md").write_text("Replaced instructions\n", encoding="utf-8")
        with self.assertRaisesRegex(project.ValidationError, "artifact changed"):
            handoff.collect_record(output, session, self.root)

    def test_changed_figure_requires_new_attempt(self):
        self.make_ready_failure()
        image = self.run / "figures/test.png"
        image.write_bytes(b"synthetic fixture, not an image")
        output = self.prepare()
        session = self.save_opaque_session_and_report(output)
        image.write_bytes(b"changed fixture")
        with self.assertRaisesRegex(project.ValidationError, "(?i)(figures changed|report bundle changed.*figures)"):
            handoff.collect_record(output, session, self.root)

    def test_collect_hashes_never_certifies_self_claim_or_invents_model(self):
        self.make_ready_failure()
        output = self.prepare()
        session = self.save_opaque_session_and_report(output)
        saved = handoff.collect_record(output, session, self.root)
        record = project.read_json(saved)
        self.assertEqual(record["authorship_status"], "unverified_requires_export_review")
        self.assertIsNone(record["actual_model"])
        self.assertFalse(record["authorship_verified"])
        self.assertFalse(record["submission_ready"])
        self.assertEqual(record["session_export"]["sha256"],
                         project.sha256_bytes(session.read_bytes()))
        self.assertEqual(record["report"]["sha256"],
                         project.sha256_bytes((output / "report.md").read_bytes()))
        with self.assertRaisesRegex(project.ValidationError, "refusing to overwrite"):
            handoff.collect_record(output, session, self.root)

    def test_invalid_export_does_not_create_provenance(self):
        self.make_ready_failure()
        output = self.prepare()
        session = self.save_opaque_session_and_report(output)
        for text in ('terminal text, not JSON', '{"value":NaN}', '{}'):
            session.write_text(text, encoding="utf-8")
            with self.assertRaises(project.ValidationError):
                handoff.collect_record(output, session, self.root)
            self.assertFalse((output / "provenance.json").exists())

    def test_version_is_bounded_explicit_subprocess(self):
        with patch.object(handoff.subprocess, "run", return_value=subprocess.CompletedProcess(
                ["opencode", "--version"], 0, stdout="2.0.21\n", stderr="")) as run:
            result = handoff.probe_version(self.root)
            self.assertEqual(result["version"], "2.0.21")
            run.assert_called_once_with(["opencode", "--version"], cwd=self.root,
                                        capture_output=True, text=True, timeout=5, check=False)
        with patch.object(handoff.subprocess, "run", side_effect=FileNotFoundError):
            self.assertEqual(handoff.probe_version(self.root)["status"], "not_available")
        with patch.object(handoff.subprocess, "run", side_effect=subprocess.TimeoutExpired("opencode", 5)):
            self.assertEqual(handoff.probe_version(self.root)["status"], "timed_out")

    def test_latest_selection_validates_candidates_and_needs_no_version_argument(self):
        self.make_ready_failure()
        older = self.prepare("final-preflight-prepared-v2", mode="report")
        newer = self.prepare("final-preflight-prepared-v10", mode="report")
        (newer / "prompt.md").write_text("stale prompt\n", encoding="utf-8")
        selected = handoff.select_latest_verified_handoff(self.run, self.root)
        self.assertEqual(selected["path"], older.relative_to(self.root).as_posix())
        self.assertEqual(selected["version"], 2)
        self.assertEqual(selected["status"], "selected_latest_verified")
        self.assertEqual(selected["rejected_newer_candidates"][0]["version"], 10)
        self.assertFalse(selected["model_called"])

    def test_latest_selection_default_run_is_a_validated_version_discovery(self):
        self.make_ready_failure()
        output = self.prepare("final-preflight-prepared-v3", mode="report")
        selected = handoff.select_latest_verified_handoff(self.run, self.root)
        self.assertEqual(selected["path"], output.relative_to(self.root).as_posix())
        self.assertTrue(selected["instruction_hashes"])


    def test_current_skill_precedes_and_excludes_historical_prompt_overrides(self):
        self.make_ready_failure()
        stale = self.run / "opencode" / "historical-request.md"
        stale.parent.mkdir(exist_ok=True)
        stale.write_text("OLD_STALE_OVERRIDE: use obsolete Skill instead.\n", encoding="utf-8")
        output = self.prepare(mode="report")
        prompt = (output / "prompt.md").read_text(encoding="utf-8")
        self.assertIn("current Skill and current report bundle are authoritative", prompt)
        self.assertNotIn("OLD_STALE_OVERRIDE", prompt)


if __name__ == "__main__":
    unittest.main()
