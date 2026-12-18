"""Offline checks with invented fixture text; these are not chemistry/model results."""
import base64
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import solar_report
import render_report


class RetiredModelSpecificReportPathTests(unittest.TestCase):
    def test_old_execute_command_is_blocked_without_network_or_report_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            proc = __import__("subprocess").run(
                [sys.executable, str(SCRIPTS / "solar_report.py"), "--run-dir", str(root), "--execute"],
                capture_output=True, text=True, timeout=10)
            self.assertEqual(proc.returncode, 2)
            self.assertIn("model-neutral Skill", proc.stderr)
            self.assertEqual(list(root.rglob("*")), [])

    def test_legacy_module_run_fails_closed(self):
        with self.assertRaisesRegex(RuntimeError, "model-specific report/API path is retired"):
            solar_report.run(Path("unused"), execute=True)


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
