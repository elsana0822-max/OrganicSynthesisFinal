"""Offline checks with invented fixture text; these are not chemistry/model results."""
import hashlib
import base64
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import solar_report
import render_report


def fixture_bundle():
    instructions = []
    for path, text in (
        ("skill/synthesis-report/SKILL.md", "# Test Skill\nRead the evidence."),
        ("skill/synthesis-report/references/report-rules.md", "Do not invent a yield."),
    ):
        instructions.append({"path": path, "content": text, "sha256": hashlib.sha256(text.encode()).hexdigest()})
    return {
        "schema_version": 1, "target": {"target_id": "unit_test"},
        "config": {"route_search": {"iteration_limit": 100}},
        "manifest": {"git_commit": "fixture-commit-only"},
        "ready_for_report": True, "results": {"failures": []},
        "instructions": instructions, "evidence": [],
    }


def fixture_response(model="solar-pro-4", finish="stop", content="# 테스트\n\n실패 원인을 기록하였다.\n"):
    return {"id": "fixture-only", "model": model, "choices": [
        {"finish_reason": finish, "message": {"role": "assistant", "content": content}}
    ], "usage": {"total_tokens": 1}}


class ReportRequestTests(unittest.TestCase):
    def test_full_skill_and_prompt_are_sent(self):
        bundle = fixture_bundle()
        request = solar_report.build_request(bundle)
        self.assertEqual(request["model"], "solar-pro-4")
        for instruction in bundle["instructions"]:
            self.assertIn(instruction["content"], request["messages"][0]["content"])
        self.assertIn('"failures": []', request["messages"][1]["content"])
        self.assertIn('"iteration_limit": 100', request["messages"][1]["content"])
        self.assertIn('"git_commit": "fixture-commit-only"', request["messages"][1]["content"])

    def test_unexecuted_bundle_cannot_become_report_request(self):
        bundle = fixture_bundle()
        bundle["ready_for_report"] = False
        with self.assertRaisesRegex(ValueError, "not ready"):
            solar_report.build_request(bundle)

    def test_hash_mismatch_and_missing_prompt_are_rejected(self):
        bundle = fixture_bundle()
        bundle["instructions"][0]["content"] += " changed"
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            solar_report.build_request(bundle)
        bundle = fixture_bundle()
        bundle["instructions"].pop()
        with self.assertRaisesRegex(ValueError, "full Skill"):
            solar_report.build_request(bundle)

    def test_unexpected_model_or_partial_completion_is_rejected(self):
        for response in (fixture_response(model="solar-pro"), fixture_response(finish="length"), fixture_response(content=" ")):
            with self.subTest(response=response), self.assertRaises(ValueError):
                solar_report.validate_response(response)

    def test_default_preparation_never_calls_network(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "report_bundle.json").write_text(json.dumps(fixture_bundle()))
            with patch.object(solar_report, "load_current_bundle", return_value=fixture_bundle()), \
                    patch.object(solar_report.request, "urlopen", side_effect=AssertionError("Network must remain off")) as network:
                output = solar_report.run(run)
            network.assert_not_called()
            self.assertEqual(output.name, "report_request.json")
            self.assertFalse((run / "report").exists())
            status = json.loads((run / "report_request_metadata.json").read_text())
            self.assertEqual(status["status"], "prepared_not_sent")

    def test_bad_response_is_recorded_without_authoring_report(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "report_bundle.json").write_text(json.dumps(fixture_bundle()))
            with patch.object(solar_report, "load_current_bundle", return_value=fixture_bundle()), \
                    patch.dict(solar_report.os.environ, {"UPSTAGE_API_KEY": "test-secret-not-to-persist"}), \
                    patch.object(solar_report, "send_request", return_value=fixture_response(model="different-model")):
                with self.assertRaisesRegex(ValueError, "Returned model"):
                    solar_report.run(run, execute=True)
            target = run / "report" / "v1"
            self.assertTrue((target / "response.json").exists())
            self.assertFalse((target / "report.md").exists())
            self.assertEqual(json.loads((target / "provenance.json").read_text())["status"], "failed_report_generation")
            for file in run.rglob("*.json"):
                self.assertNotIn("test-secret-not-to-persist", file.read_text(encoding="utf-8"))

    def test_fixture_authorship_preserves_exact_text_and_attempt(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "report_bundle.json").write_text(json.dumps(fixture_bundle()))
            text = "# Fixture only\n\nExact  whitespace.\n"
            with patch.object(solar_report, "load_current_bundle", return_value=fixture_bundle()), \
                    patch.dict(solar_report.os.environ, {"UPSTAGE_API_KEY": "test-key"}), \
                    patch.object(solar_report, "send_request", return_value=fixture_response(content=text)) as send:
                output = solar_report.run(run, execute=True)
                self.assertEqual(output.read_bytes(), text.encode())
                with self.assertRaisesRegex(ValueError, "already exists"):
                    solar_report.run(run, execute=True)
                self.assertEqual(send.call_count, 1)


class RendererTests(unittest.TestCase):
    def test_external_or_escaping_image_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "report.md"
            for link in ("https://example.org/figure.png", "../outside.png", "/tmp/figure.png"):
                with self.subTest(link=link), self.assertRaises(ValueError):
                    render_report.resolve_image(link, source, root)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx is not installed; school renderer test deferred")
    def test_docx_keeps_prose_and_tables_and_reports_unknown_pages(self):
        from docx import Document
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "report.md"
            source.write_text("# 테스트\n\n**문헌값**과 예측값을 구분하였다.\n\n| 항목 | 결과 |\n| --- | --- |\n| 수율 | 미산출 |\n", encoding="utf-8")
            metadata = render_report.render(source, root / "report.docx")
            document = Document(root / "report.docx")
            text = "\n".join(p.text for p in document.paragraphs)
            self.assertIn("문헌값과 예측값을 구분하였다.", text)
            self.assertEqual(document.tables[0].rows[1].cells[1].text, "미산출")
            self.assertFalse(metadata["page_count_verified"])
            self.assertFalse(metadata["submission_ready"])
            with self.assertRaisesRegex(ValueError, "already exists"):
                render_report.render(source, root / "report.docx")

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx is not installed; school renderer test deferred")
    def test_figures_resolve_from_run_root_not_nested_report_directory(self):
        from docx import Document
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "figures").mkdir()
            (run / "report" / "v1").mkdir(parents=True)
            png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a8RUAAAAASUVORK5CYII=")
            (run / "figures" / "fixture.png").write_bytes(png)
            source = run / "report" / "v1" / "report.md"
            source.write_text("# Test fixture\n\n![Fixture image](figures/fixture.png)\n")
            output = source.with_suffix(".docx")
            metadata = render_report.render(source, output, image_root=run)
            self.assertEqual(len(Document(output).inline_shapes), 1)
            self.assertEqual(metadata["images"][0]["path"], "figures/fixture.png")


if __name__ == "__main__":
    unittest.main()
