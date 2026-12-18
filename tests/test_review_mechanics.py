import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from evidence_paths import EvidencePathError, evidence_path, evidence_sha256, linked_evidence
from report_semantic_checks import _norm
from review_mechanics import populate_review_mechanics
import finalize_report
from unittest.mock import patch


class ReviewMechanicsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.run = self.root / "runs" / "demo-run"
        self.run.mkdir(parents=True)
        self.source = self.run / "conditions_source.json"
        self.source.write_text('{"verified":true}\n', encoding="utf-8")
        self.bundle_dir = self.run / "opencode" / "current"
        self.bundle_dir.mkdir(parents=True)
        self.bundle_path = self.bundle_dir / "report_bundle.json"
        self.bundle = {
            "run_id": "demo-run",
            "evidence": [{"path": "conditions_source.json", "sha256": hashlib.sha256(self.source.read_bytes()).hexdigest()}],
            "target_evidence": [], "figures": [],
        }
        self.bundle_path.write_text(json.dumps(self.bundle), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_equivalent_terms_punctuation_and_unicode_minus_normalize(self):
        korean_a = "\uC124\uD3F0\uC544\uB9C8\uC774\uB4DC"
        korean_b = "\uC220\uD3F0\uC544\uBBF8\uB4DC"
        self.assertEqual(_norm(korean_a), _norm("sulfonamide"))
        self.assertEqual(_norm(korean_b), _norm("sulfonamide"))
        self.assertEqual(_norm("1,234.50"), _norm("1234.50"))
        self.assertEqual(_norm("\u22124.944"), _norm("-4.944"))
        self.assertEqual(_norm("4.341 mg/L"), _norm("4.341   mg/L"))

    def test_repository_relative_and_run_relative_paths_resolve_same_file(self):
        repo_relative = "runs/demo-run/conditions_source.json"
        run_relative = "conditions_source.json"
        self.assertEqual(evidence_path(self.root, "demo-run", repo_relative, self.bundle_dir), self.source)
        self.assertEqual(evidence_path(self.root, "demo-run", run_relative, self.bundle_dir), self.source)
        self.assertEqual(linked_evidence(self.root, "demo-run", self.bundle, self.bundle_dir)[self.source]["path"], run_relative)

    def test_missing_and_hash_mismatched_sources_are_rejected(self):
        with self.assertRaises(FileNotFoundError):
            evidence_path(self.root, "demo-run", "missing.json", self.bundle_dir)
        self.bundle["evidence"][0]["sha256"] = "0" * 64
        with self.assertRaisesRegex(EvidencePathError, "SHA-256"):
            linked_evidence(self.root, "demo-run", self.bundle, self.bundle_dir)

    def test_mechanical_fields_are_derived_but_human_decisions_remain_pending(self):
        report = """## Conditions and pathway
A section with a real discussion of the reaction conditions and source-backed interpretation.
"""
        review = {
            "content_review": {"criteria": [{"id": "conditions", "status": "PENDING", "reviewer_notes": "not reviewed"}]},
            "semantic_review": {"checks": [{"id": "askcos_amount_semantics", "status": "PENDING",
                "manually_verified": False, "reviewer_id": None, "reviewer_notes": None,
                "visual_inspection": {"reviewer_id": None, "axes_checked": False}}]},
        }
        result = populate_review_mechanics(report, review, self.bundle, self.bundle_path, self.root,
                                          required_figures_path=None,
                                          report_sha256=hashlib.sha256(report.encode()).hexdigest())
        row = result["content_review"]["criteria"][0]
        semantic = result["semantic_review"]["checks"][0]
        self.assertEqual(row["status"], "PENDING")
        self.assertEqual(row["reviewer_notes"], "not reviewed")
        self.assertIn("Conditions and pathway", row["report_location"])
        self.assertIn("real discussion", row["body_excerpt"])
        self.assertEqual(row["evidence_bindings"][0]["sha256"], hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.assertIs(semantic["manually_verified"], False)
        self.assertIsNone(semantic["reviewer_id"])
        self.assertIsNone(semantic["reviewer_notes"])
        self.assertEqual(result["mechanical_review_record"]["report_sha256"], hashlib.sha256(report.encode()).hexdigest())

    def test_finalizer_refreshes_mechanical_fields_without_approving_review(self):
        draft = self.bundle_dir / "report.md"
        draft.write_text("## Conditions and pathway\nA specific discussion of supported experimental conditions and interpretation.\n",
                         encoding="utf-8")
        review_path = self.bundle_dir / "review.json"
        review = {"content_review": {"criteria": [{"id": "conditions", "status": "PENDING"}]},
                  "semantic_review": {"checks": [{"id": "askcos_amount_semantics", "status": "PENDING",
                      "manually_verified": False, "reviewer_id": None, "reviewer_notes": None}]}}
        review_path.write_text(json.dumps(review), encoding="utf-8")
        with patch.object(finalize_report, "ROOT", self.root):
            updated = finalize_report.synchronize_mechanical_review(
                review_path, draft, self.bundle_path, self.bundle_dir)
        self.assertTrue(updated["content_review"]["criteria"][0]["body_excerpt"])
        self.assertEqual(updated["content_review"]["criteria"][0]["status"], "PENDING")
        self.assertIs(updated["semantic_review"]["checks"][0]["manually_verified"], False)
        self.assertIsNone(updated["semantic_review"]["checks"][0]["reviewer_id"])

    def test_excerpt_cannot_be_generated_for_absent_section(self):
        review = {"content_review": {"criteria": [{"id": "conditions", "status": "PENDING"}]}}
        result = populate_review_mechanics("No headings or conditions section.", review, self.bundle,
                                           self.bundle_path, self.root, report_sha256="abc")
        self.assertIsNone(result["content_review"]["criteria"][0]["body_excerpt"])
        self.assertIsNone(result["content_review"]["criteria"][0]["report_location"])


if __name__ == "__main__":
    unittest.main()
