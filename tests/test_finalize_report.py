"""Two-phase fail-closed report release tests; fixtures are synthetic only."""
import hashlib
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import finalize_report as finalizer


def digest(data):
    return hashlib.sha256(data).hexdigest()


class FinalizeReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.staging = (self.root / "report/staging").resolve()
        self.final = (self.root / "report/final").resolve()
        self.session = self.staging / "sess_001"
        self.session.mkdir(parents=True)
        self.draft = self.session / "report.md"
        self.draft.write_text("# Korean test report\n\nSynthetic body.\n", encoding="utf-8")
        self.current = self.root / "runs/test/opencode/current"
        self.current.mkdir(parents=True)
        self.bundle = {"instructions": [{"path": "skill/synthesis-report/SKILL.md", "sha256": "a" * 64}]}
        (self.current / "report_bundle.json").write_text(json.dumps(self.bundle), encoding="utf-8")
        (self.current / "handoff_manifest.json").write_text("{}", encoding="utf-8")
        from PIL import Image
        image = self.current / "figure.png"
        Image.new("RGB", (60, 40), "white").save(image)
        self.figure_hash = digest(image.read_bytes())
        self.caption = "Synthetic required figure caption."
        self.figures = {"schema_version": 1, "required_count": 1, "figures": [{
            "id": "fixture-route", "path": "figure.png", "sha256": self.figure_hash,
            "source_path": "synthetic/source.png", "source_sha256": self.figure_hash,
            "insertion_heading": "Test section", "caption": self.caption,
            "max_width_cm": 4.0, "alt_text": "report-figure:fixture-route",
        }]}
        (self.current / "required_figures.json").write_text(json.dumps(self.figures), encoding="utf-8")
        self.fact_files = {}
        for name, text in (("report_facts.json", "{}"), ("report_facts.md", "facts"),
                           ("report_outline.md", "## Test section")):
            p = self.current / name; p.write_text(text, encoding="utf-8")
            self.fact_files[name] = digest(p.read_bytes())
        self.fact_files["required_figures.json"] = digest((self.current / "required_figures.json").read_bytes())
        self.selected = {"path": "runs/test/opencode/current",
                         "bundle_sha256": digest((self.current / "report_bundle.json").read_bytes()),
                         "request_prompt_sha256": "b" * 64, "manifest_sha256": "c" * 64}
        self.review = self.session / "review.json"
        self.review.write_text(json.dumps({
            "schema_version": 3, "review_status": "PASS", "authorship_verified": True,
            "session_id": "sess_001", "observed_provider_id": "upstage", "observed_model_id": "solar-pro4",
            "draft_path": "report/staging/sess_001/report.md", "draft_sha256": digest(self.draft.read_bytes()),
            "submission_ready": False, "visual_review": {"status": "PENDING", "all_pages_inspected": False},
            "current_authoring_materials": self.fact_files,
            "required_figure_review": [{"id": "fixture-route", "status": "PASS"}],
        }), encoding="utf-8")
        self.export = self.session / "session-export.json"
        self.export.write_text('{"synthetic": true}\n', encoding="utf-8")
        self.record = self.session / "session_record.json"
        instruction = self.bundle["instructions"][0]
        self.record.write_text(json.dumps({
            "schema_version": 1, "session_id": "sess_001", "harness": "opencode",
            "harness_version": "2.5.1", "provider_id": "upstage", "model_id": "solar-pro4",
            "reasoning_level": "max", "context_window": 32000, "output_limit": 8000,
            "draft_path": self.draft.relative_to(self.root).as_posix(), "draft_sha256": digest(self.draft.read_bytes()),
            "evidence_files": [{"kind": kind, "path": self.export.relative_to(self.root).as_posix(),
                                "sha256": digest(self.export.read_bytes())}
                               for kind in ("session_metadata", "skill_read_events", "report_write_event")],
            "skill_reads": [instruction], "report_write_event": "verified",
        }), encoding="utf-8")
        self.patches = [
            patch.object(finalizer, "ROOT", self.root),
            patch.object(finalizer, "RUN", self.root / "runs/test"),
            patch.object(finalizer, "STAGING", self.staging),
            patch.object(finalizer, "FINAL", self.final),
            patch.object(finalizer, "select_latest_verified_handoff", return_value=self.selected),
        ]
        for p in self.patches: p.start()

    def tearDown(self):
        for p in reversed(self.patches): p.stop()
        self.temp.cleanup()

    @property
    def pages(self): return getattr(self, "_pages", 20)
    @pages.setter
    def pages(self, value): self._pages = value

    def fake_render(self, md, out, image_root, required_figures_path):
        from docx import Document
        from docx.shared import Cm, Pt
        from docx.oxml.ns import qn
        doc = Document()
        sec = doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7)
        sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Cm(2)
        doc.add_heading("Test section", level=2)
        actual_record=json.loads(self.record.read_text(encoding="utf-8"))
        doc.add_paragraph(f"Synthetic test author identity: {actual_record['provider_id']}/{actual_record['model_id']}")
        p = doc.add_paragraph(); shape = p.add_run().add_picture(str(self.current / "figure.png"), width=Cm(4))
        shape._inline.docPr.set("title", "fixture-route")
        shape._inline.docPr.set("descr", f"report-figure:fixture-route;source-sha256:{self.figure_hash}")
        doc.add_paragraph(self.caption, style="Caption")
        for para in doc.paragraphs:
            for run in para.runs: run.font.size=Pt(11); run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"),"Malgun Gothic")
        doc.save(out)
        return {"docx_sha256": digest(out.read_bytes()), "required_figures_inserted": 1}

    def fake_layout(self, docx, outbase, file_format):
        import shutil
        import report_layout_gate
        from docx import Document
        document=Document(docx); report_layout_gate.set_layout(document); document.save(outbase)
        pdf=outbase.with_suffix(".pdf"); pdf.write_bytes(b"%PDF-synthetic-render\n")
        return {"status":"layout_gate_pass_visual_review_required","rendered_pages":self.pages,
                "renderer_checks":[{"renderer":"Synthetic Word COM fixture","pages":self.pages}],
                "docx_sha256":digest(outbase.read_bytes()),"pdf_sha256":digest(pdf.read_bytes())}

    def fake_content(self, docx, review, bundle, output):
        result={"status":"PASS","report_sha256":digest(docx.read_bytes()),"failures":[]}
        output.write_text(json.dumps(result),encoding="utf-8"); return result

    def run_render(self, run_content=None, run_layout=None):
        with patch.object(finalizer, "assemble_report", return_value=self.draft), \
             patch.object(finalizer, "render", side_effect=self.fake_render), \
             patch.object(finalizer, "verify_rendered_pdf_figures", return_value={"rendered_image_objects_verified": True}):
            return finalizer.render_draft(self.draft,self.review,self.record,
                    run_layout=run_layout or self.fake_layout,run_content=run_content or self.fake_content)

    def test_render_is_pending_then_hash_bound_visual_review_can_publish(self):
        rendered=self.run_render()
        self.assertEqual(rendered["status"],"AWAITING_HUMAN_VISUAL_REVIEW")
        self.assertFalse(self.final.exists())
        render_dir=self.root/rendered["render_dir"]
        proof=json.loads((render_dir/"render_proof.json").read_text(encoding="utf-8"))
        visual=render_dir/"visual_review.json"
        visual.write_text(json.dumps({"schema_version":1,"status":"PASS","reviewer_id":"human-reviewer",
            "all_pages_inspected":True,"clipping_checked":True,"captions_and_figure_content_checked":True,
            "render_proof_sha256":digest((render_dir/"render_proof.json").read_bytes()),
            "docx_sha256":proof["docx_sha256"],"pdf_sha256":proof["pdf_sha256"],"pages":20}),encoding="utf-8")
        with patch.object(finalizer,"verify_rendered_pdf_figures",return_value={"rendered_image_objects_verified":True}):
            result=finalizer.approve_render(render_dir,self.review,self.record,visual,self.fake_content)
        release=self.root/result["path"]
        self.assertEqual(result["status"],"OFFICIAL_RELEASE_APPROVED")
        release_manifest=json.loads((release/"release_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(release_manifest["actual_rendered_pages"],20)
        self.assertEqual(release_manifest["quality_approval"],"PASS")
        self.assertEqual(release_manifest["course_submission_eligibility"],"NOT_ASSESSED_BY_QUALITY_GATE")
        self.assertEqual(digest((release/"celecoxib_report.docx").read_bytes()),proof["docx_sha256"])

    def test_distinct_actual_model_identities_use_same_render_and_approval_path(self):
        for harness, version, provider, model in (
                ("opencode", "2.5.1", "upstage", "solar-pro4"),
                ("codex", "1.0-test", "openai", "gpt-luna-medium"),
                ("unverified", "unverified", "unverified", "unverified")):
            with self.subTest(harness=harness, provider=provider, model=model):
                # Each synthetic identity is test-only; no model/API is called.
                record=json.loads(self.record.read_text(encoding="utf-8"))
                record.update({"harness": harness, "harness_version": version,
                               "opencode_version": None, "provider_id": provider, "model_id": model})
                self.record.write_text(json.dumps(record),encoding="utf-8")
                review=json.loads(self.review.read_text(encoding="utf-8"))
                review.update({"observed_provider_id": provider, "observed_model_id": model})
                self.review.write_text(json.dumps(review),encoding="utf-8")
                rendered=self.run_render()
                self.assertEqual(rendered["status"],"AWAITING_HUMAN_VISUAL_REVIEW")
                render_dir=self.root/rendered["render_dir"]
                proof=json.loads((render_dir/"render_proof.json").read_text(encoding="utf-8"))
                self.assertEqual(proof["author_identity"],
                                 {"harness": harness, "provider_id": provider, "model_id": model})
                visual=render_dir/"visual_review.json"
                visual.write_text(json.dumps({"schema_version":1,"status":"PASS",
                    "reviewer_id":"human-reviewer","all_pages_inspected":True,
                    "clipping_checked":True,"captions_and_figure_content_checked":True,
                    "render_proof_sha256":digest((render_dir/"render_proof.json").read_bytes()),
                    "docx_sha256":proof["docx_sha256"],"pdf_sha256":proof["pdf_sha256"],"pages":20}),
                    encoding="utf-8")
                with patch.object(finalizer,"verify_rendered_pdf_figures",return_value={"rendered_image_objects_verified":True}):
                    result=finalizer.approve_render(render_dir,self.review,self.record,visual,self.fake_content)
                self.assertEqual(result["status"],"OFFICIAL_RELEASE_APPROVED")
                released=json.loads((self.root/result["path"]/"release_manifest.json").read_text(encoding="utf-8"))
                self.assertEqual(released["session_record_sha256"],digest(self.record.read_bytes()))
                self.assertEqual(released["authoring_session"]["provider_id"],provider)
                self.assertEqual(released["authoring_session"]["model_id"],model)
                self.assertEqual(released["actual_rendered_pages"],20)

    def test_changed_draft_rebinds_hash_and_invalidates_prior_approvals(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        review["semantic_checks"] = [{"id": "chemistry", "status": "PASS", "manually_verified": True}]
        self.review.write_text(json.dumps(review), encoding="utf-8")
        record_before = json.loads(self.record.read_text(encoding="utf-8"))
        export_hash = record_before["evidence_files"][0]["sha256"]
        self.draft.write_text("# Korean test report\n\nChanged after review.\n", encoding="utf-8")
        with self.assertRaisesRegex(finalizer.ValidationError, "bytes changed"):
            finalizer.synchronize_draft_bindings(self.review, self.record, self.draft)
        updated = json.loads(self.review.read_text(encoding="utf-8"))
        record = json.loads(self.record.read_text(encoding="utf-8"))
        self.assertEqual(updated["draft_sha256"], digest(self.draft.read_bytes()))
        self.assertEqual(record["draft_sha256"], digest(self.draft.read_bytes()))
        self.assertEqual(updated["review_status"], "PENDING")
        self.assertFalse(updated["authorship_verified"])
        self.assertFalse(updated["submission_ready"])
        self.assertEqual(updated["semantic_checks"][0]["status"], "PENDING")
        self.assertFalse(updated["semantic_checks"][0]["manually_verified"])
        self.assertEqual(record["evidence_files"][0]["sha256"], export_hash)
        self.assertEqual(record["skill_reads"], record_before["skill_reads"])

    def test_first_hash_binding_is_deterministic_without_creating_pass(self):
        review = json.loads(self.review.read_text(encoding="utf-8"))
        review["review_status"] = "PENDING"
        review["authorship_verified"] = False
        review["draft_sha256"] = None
        review["draft_path"] = None
        self.review.write_text(json.dumps(review), encoding="utf-8")
        record = json.loads(self.record.read_text(encoding="utf-8"))
        record["draft_sha256"] = None
        record["draft_path"] = None
        self.record.write_text(json.dumps(record), encoding="utf-8")
        self.assertFalse(finalizer.synchronize_draft_bindings(self.review, self.record, self.draft))
        updated = json.loads(self.review.read_text(encoding="utf-8"))
        self.assertEqual(updated["draft_sha256"], digest(self.draft.read_bytes()))
        self.assertEqual(updated["review_status"], "PENDING")
        self.assertFalse(updated["authorship_verified"])

    def test_two_failed_content_gate_attempts_stop_further_render_retries(self):
        renders = self.session / "renders"
        for index in range(2):
            attempt = renders / f"attempt-{index}"
            attempt.mkdir(parents=True)
            (attempt / "content_gate.json").write_text(json.dumps({
                "status": "FAIL", "failures": ["fixture failure"]}), encoding="utf-8")
        self.assertEqual(finalizer.failed_content_gate_count(self.session), 2)
        with self.assertRaisesRegex(finalizer.ValidationError, "Two content-gate attempts"):
            finalizer.render_draft(self.draft, self.review, self.record)

    def test_21_and_32_page_renders_never_publish(self):
        for page_count in (21,32):
            self.pages=page_count
            with self.assertRaisesRegex(finalizer.ValidationError,"exceeds 20"):
                self.run_render()
        self.assertFalse(self.final.exists())

    def test_failed_content_and_layout_hash_block_render(self):
        def fail_content(docx,review,bundle,output):
            result={"status":"FAIL","report_sha256":digest(docx.read_bytes()),"failures":["missing content"]}
            output.write_text(json.dumps(result),encoding="utf-8"); return result
        with self.assertRaisesRegex(finalizer.ValidationError,"Content gate failed"):
            self.run_render(run_content=fail_content)
        def bad_layout(docx,outbase,fmt):
            result=self.fake_layout(docx,outbase,fmt); result["docx_sha256"]="0"*64; return result
        with self.assertRaisesRegex(finalizer.ValidationError,"hash"):
            self.run_render(run_layout=bad_layout)
        self.assertFalse(self.final.exists())

    def test_single_phase_finalize_is_disabled(self):
        with self.assertRaisesRegex(finalizer.ValidationError,"Single-phase finalize is disabled"):
            finalizer.finalize(self.draft,self.review,self.record)

    def test_model_specific_comparison_flag_is_not_part_of_official_cli(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            finalizer.main(["render-draft", "--draft", str(self.draft), "--comparison"])
        self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__": unittest.main()

