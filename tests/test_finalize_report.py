"""Fail-closed publication pipeline tests; synthetic content only."""
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import finalize_report as finalizer


def digest(data):
    return hashlib.sha256(data).hexdigest()


class FinalizeReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.staging = self.root / "report/staging"
        self.final = self.root / "report/final"
        self.session = self.staging / "sess_001"
        self.session.mkdir(parents=True)
        self.draft = self.session / "report.md"
        self.draft.write_text("# Korean test report\n\nSynthetic body.\n", encoding="utf-8")
        self.review = self.session / "author_review.json"
        self.review.write_text(json.dumps({
            "schema_version": 3, "review_status": "PASS", "authorship_verified": True,
            "session_id": "sess_001", "observed_provider_id": "upstage", "observed_model_id": "solar-pro4",
            "draft_path": "report/staging/sess_001/report.md",
            "draft_sha256": digest(self.draft.read_bytes()),
            "submission_ready": True, "visual_review": {"status": "PASS", "all_pages_inspected": True},
        }), encoding="utf-8")
        self.export = self.session / "session-export.json"
        self.export.write_text('{"synthetic": true}\n', encoding="utf-8")
        self.record = self.session / "session_record.json"
        instruction = {"path": "skill/synthesis-report/SKILL.md", "sha256": "a" * 64}
        self.bundle = {"instructions": [instruction]}
        self.current = self.root / "runs/test/opencode/current"
        self.current.mkdir(parents=True)
        (self.current / "report_bundle.json").write_text(json.dumps(self.bundle), encoding="utf-8")
        (self.current / "handoff_manifest.json").write_text("{}", encoding="utf-8")
        self.selected = {"path": "runs/test/opencode/current", "bundle_sha256": digest((self.current / "report_bundle.json").read_bytes()),
                         "request_prompt_sha256": "b" * 64, "manifest_sha256": "c" * 64}
        self._patches = [
            patch.object(finalizer, "ROOT", self.root),
            patch.object(finalizer, "RUN", self.root / "runs/test"),
            patch.object(finalizer, "STAGING", self.staging.resolve()),
            patch.object(finalizer, "FINAL", self.final.resolve()),
            patch.object(finalizer, "select_latest_verified_handoff", return_value=self.selected),
        ]
        for item in self._patches:
            item.start()
        self.record.write_text(json.dumps({
            "schema_version": 1, "session_id": "sess_001", "harness": "opencode",
            "opencode_version": "2.5.1", "provider_id": "upstage", "model_id": "solar-pro4",
            "reasoning_level": "max", "context_window": 32000, "output_limit": 8000,
            "draft_path": self.draft.relative_to(self.root).as_posix(), "draft_sha256": digest(self.draft.read_bytes()),
            "evidence_files": [
                {"kind": kind, "path": self.export.relative_to(self.root).as_posix(), "sha256": digest(self.export.read_bytes())}
                for kind in ("session_metadata", "skill_read_events", "report_write_event")],
            "skill_reads": [instruction], "report_write_event": "verified",
        }), encoding="utf-8")

    def tearDown(self):
        for item in reversed(self._patches):
            item.stop()
        self.temp.cleanup()

    def fake_render(self, md, out, image_root):
        from docx import Document
        from docx.shared import Cm, Pt
        from PIL import Image
        image = self.session / "molecule.png"
        Image.new("RGB", (60, 40), "white").save(image)
        doc = Document()
        for section in doc.sections:
            section.page_width = Cm(21); section.page_height = Cm(29.7)
            section.top_margin = section.bottom_margin = Cm(2)
            section.left_margin = section.right_margin = Cm(2)
        doc.add_paragraph("Synthetic Korean structure figure report")
        doc.add_picture(str(image), width=Cm(3))
        for run in doc.paragraphs[0].runs:
            run.font.size = Pt(11)
        doc.save(out)
        return {"docx_sha256": digest(out.read_bytes())}

    def fake_layout(self, docx, outbase, file_format):
        import report_layout_gate
        from docx import Document
        from docx.oxml.ns import qn
        document = Document(docx)
        report_layout_gate.set_layout(document)
        normalized = outbase
        document.save(normalized)
        pdf = outbase.with_suffix(".pdf")
        pdf.write_bytes(b"%PDF-synthetic-render\n")
        return {"status": "layout_gate_pass_visual_review_required", "rendered_pages": self.pages,
                "renderer_checks": [{"renderer": "Synthetic Word COM fixture", "pages": self.pages}],
                "docx_sha256": digest(normalized.read_bytes()), "pdf_sha256": digest(pdf.read_bytes())}

    @property
    def pages(self):
        return getattr(self, "_pages", 20)

    @pages.setter
    def pages(self, value):
        self._pages = value

    def fake_content(self, docx, review, bundle, output):
        result = {"status": "PASS", "report_sha256": digest(docx.read_bytes()), "failures": []}
        output.write_text(json.dumps(result), encoding="utf-8")
        return result

    def finalize(self):
        return finalizer.finalize(self.draft, self.review, self.record, "both",
                                  run_layout=self.fake_layout, run_content=self.fake_content)

    def test_valid_20_page_release_is_published_with_identical_hashes(self):
        with patch.object(finalizer, "render", side_effect=self.fake_render):
            result = self.finalize()
        self.assertEqual(result["status"], "OFFICIAL_RELEASE_APPROVED")
        release = self.root / result["path"]
        manifest = json.loads((release / "release_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["actual_rendered_pages"], 20)
        for name, expected in manifest["published_files"].items():
            self.assertEqual(digest((release / name).read_bytes()), expected)

    def test_21_and_32_page_files_are_blocked_before_publication(self):
        for pages in (21, 32):
            self.pages = pages
            with patch.object(finalizer, "render", side_effect=self.fake_render):
                with self.assertRaisesRegex(finalizer.ValidationError, "exceed 20|outside 1"):
                    self.finalize()
            self.assertFalse(self.final.exists())

    def test_content_review_failure_and_layout_hash_mismatch_block_publication(self):
        def failed_content(docx, review, bundle, output):
            result = {"status": "FAIL", "report_sha256": digest(docx.read_bytes()), "failures": ["synthetic required content missing"]}
            output.write_text(json.dumps(result), encoding="utf-8")
            return result

        with patch.object(finalizer, "render", side_effect=self.fake_render):
            with self.assertRaisesRegex(finalizer.ValidationError, "Content gate does not PASS"):
                finalizer.finalize(self.draft, self.review, self.record, "both",
                                   run_layout=self.fake_layout, run_content=failed_content)
        self.assertFalse(self.final.exists())

        def bad_hash_layout(docx, outbase, file_format):
            result = self.fake_layout(docx, outbase, file_format)
            result["docx_sha256"] = "0" * 64
            return result

        with patch.object(finalizer, "render", side_effect=self.fake_render):
            with self.assertRaisesRegex(finalizer.ValidationError, "output hashes"):
                finalizer.finalize(self.draft, self.review, self.record, "both",
                                   run_layout=bad_hash_layout, run_content=self.fake_content)
        self.assertFalse(self.final.exists())

    def test_unverified_current_and_wrong_model_record_are_blocked(self):
        with patch.object(finalizer, "select_latest_verified_handoff", side_effect=finalizer.ValidationError("current corrupt")), \
             patch.object(finalizer, "render", side_effect=self.fake_render):
            with self.assertRaisesRegex(finalizer.ValidationError, "current corrupt"):
                self.finalize()
        record = json.loads(self.record.read_text(encoding="utf-8")); record["model_id"] = "old-model"
        self.record.write_text(json.dumps(record), encoding="utf-8")
        with patch.object(finalizer, "render", side_effect=self.fake_render):
            with self.assertRaisesRegex(finalizer.ValidationError, "Solar Pro 4 identity"):
                self.finalize()
        self.assertFalse(self.final.exists())


if __name__ == "__main__":
    unittest.main()
