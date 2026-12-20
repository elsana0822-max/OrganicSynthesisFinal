import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import report_pipeline as pipeline
from project import ValidationError


class ReportPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.work = self.root / pipeline.WORK
        self.state = {"status": pipeline.STATUS, "checkout_dir": str(self.root),
                      "head_sha": "a" * 40, "current_path": "run/current",
                      "bundle_sha256": "b" * 64, "data_tables": 14,
                      "required_figures": 10, "source_fact_cards": 21,
                      "cards": [{"id": str(i)} for i in range(21)]}
        self.selected = {"status": "selected_current_verified",
                         "bundle_sha256": self.state["bundle_sha256"],
                         "path": self.state["current_path"]}

    def prepare(self):
        with patch.object(pipeline, "prepare_authoring", return_value=self.state):
            result = pipeline.prepare(self.root)
        self.assertTrue((self.work / "run_source.json").is_file())
        self.assertEqual(result["draft_path"], str(self.work / "report.md"))
        self.assertFalse((self.work / "report.md").exists())

    def test_prepare_failure_does_not_create_workspace(self):
        with patch.object(pipeline, "prepare_authoring", side_effect=ValidationError("blocked")):
            with self.assertRaises(ValidationError):
                pipeline.prepare(self.root)
        self.assertFalse(self.work.exists())

    def test_receipt_and_no_overwrite(self):
        self.prepare()
        with self.assertRaises(ValidationError):
            pipeline.prepare(self.root)

    def test_build_without_prepare_blocks(self):
        with patch.object(pipeline, "preview_draft") as render:
            with self.assertRaisesRegex(ValidationError, "Missing run_source"):
                pipeline.build(self.root)
        render.assert_not_called()

    def test_build_without_draft_or_changed_cards_blocks(self):
        self.prepare()
        with patch.object(pipeline, "check_checkout", return_value=self.state["head_sha"]), \
             patch.object(pipeline, "select_latest_verified_handoff", return_value=self.selected), \
             patch.object(pipeline, "preview_draft") as render:
            with self.assertRaisesRegex(ValidationError, "new authored report.md"):
                pipeline.build(self.root)
            (self.work / "authoring_cards.json").write_text("changed")
            with self.assertRaisesRegex(ValidationError, "fact cards missing or changed"):
                pipeline.build(self.root)
        render.assert_not_called()

    def test_build_uses_exact_render_and_verifies_once(self):
        self.prepare()
        draft = self.work / "report.md"
        draft.write_text("synthetic test prose", encoding="utf-8")
        docx = self.work / "previews" / "new" / "review-copy.docx"
        docx.parent.mkdir(parents=True)
        docx.write_bytes(b"test document")
        rel = docx.relative_to(self.root).as_posix()
        audit = {"status": "PASS_DELIVERY_ASSETS_ONLY", "docx_path": rel,
                 "docx_sha256": pipeline.digest(docx), "pdf_path": None,
                 "data_tables": 14, "embedded_images": 10,
                 "source_fact_cards": 21, "source_fact_cards_verified": True}
        with patch.object(pipeline, "check_checkout", return_value=self.state["head_sha"]), \
             patch.object(pipeline, "select_latest_verified_handoff", return_value=self.selected), \
             patch.object(pipeline, "preview_draft", return_value={"docx_path": rel}) as render, \
             patch.object(pipeline, "verify_preview", return_value=audit) as verify:
            result = pipeline.build(self.root)
            render.assert_called_once_with(draft)
            verify.assert_called_once_with(docx)
            self.assertEqual(result["docx_path"], str(docx))
            self.assertIsNone(result["pdf_path"])
            ready = pipeline.read_json(self.work / "delivery_files.json")
            self.assertEqual(ready["status"], "PASS_DELIVERY_ASSETS_ONLY")
            self.assertEqual(ready["files"], [{"path": str(docx), "sha256": pipeline.digest(docx)}])
            self.assertEqual(ready["draft_sha256"], pipeline.digest(draft))
            self.assertEqual(result["delivery_files"], ready["files"])
            audit["embedded_images"] = 0
            with self.assertRaisesRegex(ValidationError, "delivery verification"):
                pipeline.build(self.root)
            self.assertFalse((self.work / "delivery_files.json").exists())

    def test_over_limit_two_retries_then_separate_review_receipt(self):
        self.prepare()
        draft=self.work/"report.md"
        draft.write_text("test",encoding="utf-8")
        out=self.work/"previews"/"first"
        out.mkdir(parents=True)
        docx=out/"OVER_LIMIT_NOT_FOR_SUBMISSION.docx"
        pdf=docx.with_suffix(".pdf")
        docx.write_bytes(b"docx")
        pdf.write_bytes(b"pdf")
        audit={"status":"OVER_LIMIT_REVIEW_ONLY","docx_path":docx.relative_to(self.root).as_posix(),
               "docx_sha256":pipeline.digest(docx),"pdf_path":pdf.relative_to(self.root).as_posix(),
               "pdf_sha256":pipeline.digest(pdf),"data_tables":14,"embedded_images":10,"source_fact_cards":21,
               "source_fact_cards_verified":True,"page_limit_met":False,"page_count_verified":True,
               "renderer_checks":[{"renderer":"test","pages":21}],"publish_allowed":False}
        with patch.object(pipeline,"check_checkout",return_value=self.state["head_sha"]), \
             patch.object(pipeline,"select_latest_verified_handoff",return_value=self.selected), \
             patch.object(pipeline,"preview_draft",return_value={"docx_path":audit["docx_path"]}), \
             patch.object(pipeline,"verify_preview",return_value=audit):
            with self.assertRaisesRegex(ValidationError,"REVISE_PAGE_LIMIT_ONCE"):
                pipeline.build(self.root)
            self.assertFalse((self.work/"delivery_files.json").exists())
            self.assertFalse((self.work/"over_limit_review_files.json").exists())
            (out.parent/"second").mkdir()
            with self.assertRaisesRegex(ValidationError,"REVISE_PAGE_LIMIT_FINAL"):
                pipeline.build(self.root)
            self.assertFalse((self.work/"over_limit_review_files.json").exists())
            (out.parent/"third").mkdir()
            result=pipeline.build(self.root)
            self.assertEqual(result["delivery_files"],[])
            self.assertFalse(result["submission_eligible"])
            self.assertEqual(len(result["review_files"]),2)
            self.assertFalse((self.work/"delivery_files.json").exists())
            self.assertEqual(pipeline.read_json(self.work/"over_limit_review_files.json")["status"],"OVER_LIMIT_REVIEW_ONLY")
            audit["embedded_images"]=9
            with self.assertRaises(ValidationError):
                pipeline.build(self.root)
            self.assertFalse((self.work/"over_limit_review_files.json").exists())

    def test_changed_current_blocks_even_with_draft(self):
        self.prepare()
        (self.work / "report.md").write_text("test")
        with patch.object(pipeline, "check_checkout", return_value=self.state["head_sha"]), \
             patch.object(pipeline, "select_latest_verified_handoff", return_value={**self.selected, "bundle_sha256": "changed"}), \
             patch.object(pipeline, "preview_draft") as render:
            with self.assertRaisesRegex(ValidationError, "differs from preparation"):
                pipeline.build(self.root)
        render.assert_not_called()

    def test_integrated_real_assembly_and_delivery_with_stored_assets(self):
        import contextlib
        import io
        import finalize_report as finalizer
        import report_layout_gate as layout
        from report_evidence_tables import HEADINGS
        from report_fact_contract import render_cards

        root = pipeline.ROOT
        current_path = "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
        facts = pipeline.read_json(root / current_path / "report_facts.json")
        state = {**self.state, "checkout_dir": str(root), "current_path": current_path,
                 "cards": render_cards(facts, root)["cards"]}
        selected = {**self.selected, "path": current_path}
        finalizer.STAGING.mkdir(parents=True, exist_ok=True)
        # The prepared directory must be absent; use a unique test-only name.
        with tempfile.TemporaryDirectory(prefix="pipeline_test_", dir=finalizer.STAGING) as temp:
            # Actual finalizer requires the session directly under STAGING.
            work = Path(temp)
            rel = work.relative_to(root).as_posix()
            work.rmdir()
            def no_converter(docx, output, file_format):
                with patch.object(layout.shutil, "which", return_value=None), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(layout.main([str(docx), str(output), "--allow-docx-only"]), 0)
                return pipeline.read_json(output.with_suffix(".layout.json"))
            actual_preview = finalizer.preview_draft
            with patch.object(pipeline, "WORK", rel), \
                 patch.object(pipeline, "prepare_authoring", return_value=state), \
                 patch.object(pipeline, "check_checkout", return_value=state["head_sha"]), \
                 patch.object(pipeline, "select_latest_verified_handoff", return_value=selected), \
                 patch.object(finalizer, "select_latest_verified_handoff", return_value=selected), \
                 patch.object(pipeline, "preview_draft", side_effect=lambda d: actual_preview(d, run_layout=no_converter)):
                pipeline.prepare(root)
                (work / "report.md").write_text("# Test\n\n" + "\n\n".join(
                    "## " + h + "\n\n검증용 문장입니다." for h in HEADINGS), encoding="utf-8")
                result = pipeline.build(root)
            self.assertEqual(result["status"], "PASS_DELIVERY_ASSETS_ONLY")
            self.assertEqual((result["data_tables"], result["embedded_images"], result["source_fact_cards"]), (14, 10, 21))
            self.assertTrue(Path(result["docx_path"]).is_file())
            self.assertFalse(list(work.rglob("assembled.docx")))
            self.assertFalse(result["page_count_verified"])
            self.assertIsNone(result["pdf_path"])
