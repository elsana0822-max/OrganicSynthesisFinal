"""DOCX delivery is independent of PDF export capability; no model calls."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import finalize_report as finalizer
import report_layout_gate as layout_gate
from report_evidence_tables import HEADINGS

CURRENT = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"


class PreviewDeliveryTests(unittest.TestCase):
    def setUp(self):
        finalizer.STAGING.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="preview_test_", dir=finalizer.STAGING)
        self.addCleanup(self.temp.cleanup)
        self.draft = Path(self.temp.name) / "report.md"
        self.draft.write_text("# Test\n\n" + "\n\n".join(
            "## " + h + "\n\n검증용 문장입니다." for h in HEADINGS), encoding="utf-8")
        self.selected = {"path": CURRENT.relative_to(ROOT).as_posix(), "bundle_sha256": "test-selection"}
        self.selection = patch.object(finalizer, "select_latest_verified_handoff", return_value=self.selected)
        self.selection.start()
        self.addCleanup(self.selection.stop)

    def no_renderer_layout(self, docx, output, file_format):
        self.assertEqual(file_format, "preview")
        with patch.object(layout_gate.shutil, "which", return_value=None), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(layout_gate.main([str(docx), str(output), "--allow-docx-only"]), 0)
        return json.loads(output.with_suffix(".layout.json").read_text(encoding="utf-8"))

    def test_bad_prose_stops_before_render_and_collects_diagnostics(self):
        with self.draft.open("a", encoding="utf-8") as stream:
            stream.write("\nBH(Bristol-Myers Squibb) 전용 모델이다.\n"
                         "S01과 S02 raw 표준화 출력은 0.0080과 0.0077이다.\n")
        with patch.object(finalizer, "render") as render:
            with self.assertRaisesRegex(finalizer.ValidationError, "Author prose checks failed"):
                finalizer.preview_draft(self.draft)
            render.assert_not_called()
        report = next(self.draft.parent.glob("previews/*/author_prose_check.json"))
        record = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(record["status"], "FAIL")
        self.assertCountEqual([x["code"] for x in record["findings"] if x["severity"] == "ERROR"],
                              ["BH_IDENTITY", "YIELDBERT_RAW"])
        self.assertFalse(record["scientific_review_verified"])

    def test_no_renderer_returns_verified_docx_without_pdf_or_page_claim(self):
        result = finalizer.preview_draft(self.draft, run_layout=self.no_renderer_layout)
        self.assertEqual(result["status"], "DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED")
        self.assertIsNone(result["pdf_path"])
        self.assertIsNone(result["pages"])
        self.assertFalse(result["page_count_verified"])
        self.assertFalse(result["publish_allowed"])
        self.assertEqual(result["docx_package_checks"]["embedded_images"], 10)
        self.assertTrue(result["content_preservation"]["unchanged"])
        self.assertEqual(result["content_preservation"]["tables"], 15)  # 14 data + DS panel
        self.assertEqual(result["content_preservation"]["table_rows"], 86)
        self.assertEqual(result["content_preservation"]["embedded_figures"], 10)
        dimensions = {x["id"]: x["width_mm"] for x in result["layout_policy"]["figures_after"]}
        self.assertAlmostEqual(dimensions["drfp_performance"], 130, places=1)
        self.assertAlmostEqual(dimensions["epi_s01_temperature"], 125, places=1)
        self.assertAlmostEqual(dimensions["route_full"], 160, places=1)
        docx = ROOT / result["docx_path"]
        self.assertTrue(docx.is_file())
        self.assertFalse(docx.with_suffix(".pdf").exists())
        self.assertEqual(finalizer.sha(docx.read_bytes()), result["docx_sha256"])
        self.assertTrue(result["pdf_unavailable_reason"])
        with patch.object(layout_gate.shutil, "which", return_value=None):
            with self.assertRaises(SystemExit):
                layout_gate.main([str(docx), str(docx.with_name("strict.docx"))])

    def test_delivery_verifies_exact_generated_docx_and_rejects_bypass(self):
        from docx import Document
        result = finalizer.preview_draft(self.draft, run_layout=self.no_renderer_layout)
        docx = ROOT / result["docx_path"]
        audit = finalizer.verify_preview(docx)
        self.assertEqual(audit["status"], "PASS_DELIVERY_ASSETS_ONLY")
        self.assertEqual(audit["data_tables"], 14)
        self.assertEqual(audit["embedded_images"], 10)
        self.assertTrue(audit["source_fact_cards_verified"])
        from report_fact_contract import fact_cards
        facts = json.loads((CURRENT / "report_facts.json").read_text(encoding="utf-8-sig"))
        self.assertEqual(audit["source_fact_cards"], len(fact_cards(facts, ROOT)))
        self.assertFalse(audit["page_count_verified"])
        self.assertTrue((docx.parent / "delivery_audit.json").is_file())
        # A manually produced prose-only DOCX may not masquerade as the output.
        bypass = docx.parent / "prose-only.docx"
        d = Document()
        d.add_paragraph("본문만 있는 파일")
        d.save(bypass)
        with self.assertRaisesRegex(finalizer.ValidationError, "actual review-copy"):
            finalizer.verify_preview(bypass)
        proof = docx.parent / "preview_proof.json"
        saved = proof.read_bytes()
        proof.unlink()
        with self.assertRaisesRegex(finalizer.ValidationError, "Missing preview_proof"):
            finalizer.verify_preview(docx)
        proof.write_bytes(saved)
        d.save(docx)
        with self.assertRaisesRegex(finalizer.ValidationError, "path/hash differs"):
            finalizer.verify_preview(docx)

    def test_export_error_returns_docx_but_known_page_limit_does_not(self):
        def fake_renderer(name):
            return "fake-soffice" if name == "soffice" else None
        def failed_export(*args):
            raise RuntimeError("simulated converter failure")
        def failure_layout(docx, output, file_format):
            with patch.object(layout_gate.shutil, "which", side_effect=fake_renderer), \
                 patch.object(layout_gate, "convert_libreoffice", side_effect=failed_export), \
                 contextlib.redirect_stdout(io.StringIO()):
                layout_gate.main([str(docx), str(output), "--allow-docx-only"])
            return json.loads(output.with_suffix(".layout.json").read_text(encoding="utf-8"))
        result = finalizer.preview_draft(self.draft, run_layout=failure_layout)
        self.assertIn("simulated converter failure", result["pdf_unavailable_reason"])
        docx = ROOT / result["docx_path"]
        target = docx.with_name("over-limit.docx")
        with patch.object(layout_gate.shutil, "which", side_effect=fake_renderer), \
             patch.object(layout_gate, "convert_libreoffice"), \
             patch.object(layout_gate, "pdf_pages", return_value=21), \
             patch.object(layout_gate, "assert_no_blank_pages"):
            with self.assertRaisesRegex(SystemExit, "REVISE"):
                layout_gate.main([str(docx), str(target), "--allow-docx-only"])
        self.assertFalse(target.exists())

    def test_real_over_limit_review_is_separate_and_hash_bound(self):
        if not (layout_gate.shutil.which("soffice") or layout_gate.shutil.which("libreoffice")):
            self.skipTest("No actual LibreOffice renderer available")
        # Long synthetic prose only: no chemistry modifications, real renderer,
        # all 14 tables/10 images and 21 verified cards still required.
        text=self.draft.read_text(encoding="utf-8")
        text=text.replace("검증용 문장입니다.", ("검증용 산문 문장입니다. "*400)+"\n\n", 11)
        self.draft.write_text(text,encoding="utf-8")
        with self.assertRaisesRegex(finalizer.ValidationError,"REVISE_DUPLICATION_FIRST"):
            finalizer.preview_draft(self.draft)
        result=finalizer.preview_draft(self.draft)
        self.assertEqual(result["status"],"OVER_LIMIT_REVIEW_NOT_FINAL")
        self.assertTrue(any(x["pages"]>20 for x in result["renderer_checks"]))
        docx=ROOT/result["docx_path"]
        self.assertEqual(docx.name,"OVER_LIMIT_NOT_FOR_SUBMISSION.docx")
        self.assertFalse((docx.parent/"review-copy.docx").exists())
        audit=finalizer.verify_preview(docx)
        self.assertEqual(audit["status"],"OVER_LIMIT_REVIEW_ONLY")
        self.assertFalse(audit["page_limit_met"])
        self.assertFalse(audit["publish_allowed"])
        self.assertEqual((audit["data_tables"],audit["embedded_images"],audit["source_fact_cards"]),(14,10,21))
        pdf=docx.with_suffix(".pdf")
        pdf.write_bytes(pdf.read_bytes()+b"changed")
        with self.assertRaisesRegex(finalizer.ValidationError,"unverified over-limit"):
            finalizer.verify_preview(docx)

    def test_real_renderer_if_available(self):
        if not (layout_gate.shutil.which("soffice") or layout_gate.shutil.which("libreoffice")):
            self.skipTest("No actual LibreOffice renderer available")
        result = finalizer.preview_draft(self.draft)
        self.assertEqual(result["status"], "LAYOUT_CHECKED_PREVIEW_NOT_FINAL")
        self.assertTrue((ROOT / result["docx_path"]).is_file())
        self.assertTrue((ROOT / result["pdf_path"]).is_file())
        self.assertTrue(1 <= result["pages"] <= 20)
        self.assertTrue(result["page_count_verified"])
        self.assertTrue(result["pdf_figure_checks"]["rendered_image_objects_verified"])
        self.assertEqual(result["pdf_figure_checks"]["visible_image_placements"], 10)
        self.assertTrue(result["pdf_figure_checks"]["image_page_bounds_checked"])
        audit = finalizer.verify_preview(ROOT / result["docx_path"])
        self.assertEqual(audit["status"], "PASS_DELIVERY_ASSETS_ONLY")
        self.assertTrue(audit["page_count_verified"])
        self.assertTrue(result["content_preservation"]["unchanged"])
        self.assertFalse(result["publish_allowed"])

if __name__ == "__main__":
    unittest.main()
