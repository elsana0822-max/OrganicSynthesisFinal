"""Offline integration checks for Markdown-to-DOCX and the real page gate."""
import importlib.util
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import render_report

SPEC = importlib.util.spec_from_file_location("report_layout_gate", SCRIPTS / "report_layout_gate.py")
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


class ReportLayoutGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docx_available = importlib.util.find_spec("docx") is not None
        cls.pymupdf_available = importlib.util.find_spec("pymupdf") is not None
        cls.word_available = sys.platform == "win32" and Path(
            r"C:\Program Files\Microsoft Office\Root\Office16\WINWORD.EXE").exists()
        cls.renderer_available = cls.word_available or any(
            __import__("shutil").which(name) for name in ("soffice", "libreoffice"))

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def make_png(self):
        from PIL import Image
        path = self.root / "structure.png"
        Image.new("RGB", (160, 90), "white").save(path)
        return path

    def make_docx(self, pages=1):
        from docx import Document
        path = self.root / f"draft-{pages}.docx"
        doc = Document()
        doc.add_paragraph("Celecoxib layout verification")
        doc.add_picture(str(self.make_png()))
        for index in range(pages - 1):
            doc.add_page_break()
            doc.add_paragraph(f"Page {index + 2}")
        doc.save(path)
        return path

    def run_gate(self, draft, output, file_format="both"):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "report_layout_gate.py"), str(draft), str(output),
             "--format", file_format], cwd=ROOT, text=True, capture_output=True, timeout=180)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_markdown_docx_has_korean_font_11pt_a4_margins_table_and_image(self):
        image = self.make_png()
        source = self.root / "smoke.md"
        source.write_text(
            "# 세레콕시브 검증\n\n한국어 본문입니다.\n\n"
            "| 항목 | 값 |\n|---|---|\n| 물질 | Celecoxib |\n\n"
            "![분자 구조](structure.png)\n", encoding="utf-8")
        output = self.root / "smoke.docx"
        metadata = render_report.render(source, output, self.root)
        from docx import Document
        doc = Document(output)
        section = doc.sections[0]
        self.assertAlmostEqual(section.page_width / 36000, 210, places=1)
        self.assertAlmostEqual(section.page_height / 36000, 297, places=1)
        for margin in (section.top_margin, section.bottom_margin, section.left_margin, section.right_margin):
            self.assertAlmostEqual(margin / 36000, 20, places=2)
        self.assertEqual(doc.styles["Normal"].font.size.pt, 11)
        self.assertEqual(doc.styles["Normal"].font.name, "Malgun Gothic")
        self.assertEqual(doc.styles["Normal"]._element.rPr.rFonts.get(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia"), "Malgun Gothic")
        self.assertEqual(len(doc.tables), 1)
        self.assertEqual(len(doc.inline_shapes), 1)
        self.assertEqual(len(metadata["images"]), 1)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_markdown_converter_rejects_missing_and_escaping_images(self):
        source = self.root / "bad.md"
        source.write_text("![missing](missing.png)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing"):
            render_report.render(source, self.root / "missing.docx", self.root)
        source.write_text("![escape](../outside.png)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "escapes"):
            render_report.render(source, self.root / "escape.docx", self.root)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_markdown_converter_rejects_duplicate_image_bytes_and_final_path(self):
        image = self.make_png()
        source = self.root / "duplicate.md"
        source.write_text("![first](structure.png)\n\n![same bytes](structure.png)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate figure bytes"):
            render_report.render(source, self.root / "duplicate.docx", self.root)
        final_path = ROOT / "report/final/test-must-not-exist.docx"
        with self.assertRaisesRegex(ValueError, "Direct writes to report/final"):
            render_report.render(self.root / "unused.md", final_path, self.root)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_markdown_converter_rejects_tables_over_six_columns(self):
        source = self.root / "wide.md"
        source.write_text("| A | B | C | D | E | F | G |\n|---|---|---|---|---|---|---|\n| 1 | 2 | 3 | 4 | 5 | 6 | 7 |\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "maximum six"):
            render_report.render(source, self.root / "wide.docx", self.root)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_gate_table_width_and_long_cell_fail_closed(self):
        from docx import Document
        from docx.shared import Pt
        wide = Document()
        table = wide.add_table(rows=1, cols=7)
        with self.assertRaisesRegex(ValueError, "maximum six"):
            gate.set_layout(wide)
        long = Document()
        table = long.add_table(rows=1, cols=1)
        table.cell(0, 0).text = "x" * 161
        with self.assertRaisesRegex(ValueError, "long table commentary"):
            gate.set_layout(long)
        compact = Document()
        custom = compact.styles.add_style("UnusualBody", 1)
        custom.font.size = Pt(9)
        paragraph = compact.add_paragraph("Body content", style="UnusualBody")
        paragraph.runs[0].font.size = Pt(8)
        table = compact.add_table(rows=1, cols=6)
        gate.set_layout(compact)
        total = sum(column.width for column in table.columns)
        self.assertAlmostEqual(total / 36000, 170, delta=0.1)
        self.assertEqual(custom.font.size.pt, 11)
        self.assertEqual(paragraph.runs[0].font.size.pt, 11)

        from docx.oxml.ns import qn
        self.assertIsNotNone(table.rows[0]._tr.trPr.find(qn("w:cantSplit")))
        self.assertIsNotNone(table.rows[0]._tr.trPr.find(qn("w:tblHeader")))

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_tighter_whitespace_preserves_text_and_image_dimensions(self):
        from docx import Document
        from docx.oxml.ns import qn
        doc = Document()
        para = doc.add_paragraph("필수 학술 해석")
        table = doc.add_table(rows=2, cols=2)
        table.cell(0,0).text = "항목"
        table.cell(1,0).text = "원본 수치"
        doc.add_picture(str(self.make_png()))
        gate.set_layout(doc)
        before = gate.content_snapshot(doc)
        dimensions = gate.figure_dimensions(doc)
        gate.set_layout(doc)
        self.assertEqual(before, gate.content_snapshot(doc))
        self.assertEqual(dimensions, gate.figure_dimensions(doc))
        self.assertEqual(para.paragraph_format.space_after.pt, 2)
        self.assertEqual(para.paragraph_format.line_spacing, 1.15)
        self.assertEqual(para.runs[0].font.size.pt, 11)
        self.assertEqual(table.cell(1,0).paragraphs[0].paragraph_format.space_after.pt, 0)
        self.assertEqual(table._tbl.tblPr.find(qn("w:tblCellMar")).find(qn("w:top")).get(qn("w:w")), "20")

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_condition_table_gives_chemical_species_and_temperature_readable_width(self):
        from docx import Document
        document = Document()
        table = document.add_table(rows=2, cols=6)
        headers = ["Rank", "Score/amt", "SMILES / chemical species", "Role", "Temperature (K)", "Model"]
        values = ["1", "0.83 / 1.0", "CCOC(=O)C(F)(F)F; sodium ethoxide; long reagent names", "solvent/reagent", "353.15 K / 80 °C", "ASKCOS FP"]
        for col, value in enumerate(headers):
            table.cell(0, col).text = value
            table.cell(1, col).text = values[col]
        gate.set_layout(document)
        widths_mm = [table.columns[index].width / 36000 for index in range(6)]
        self.assertGreater(widths_mm[2], widths_mm[0] * 2)
        self.assertGreater(widths_mm[4], widths_mm[1])
        self.assertAlmostEqual(sum(widths_mm), 170, delta=0.1)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_compact_exhibits_preserve_structure_bytes_and_readable_size(self):
        from docx import Document
        from docx.shared import Mm
        from docx.oxml.ns import qn
        doc = Document()
        doc.add_heading("본문", level=2)
        doc.add_paragraph("필수 설명과 수치 0.006726")
        table = doc.add_table(rows=2, cols=2)
        for row, values in zip(table.rows, (("물질", "값"), ("Celecoxib", "4.341 mg/L"))):
            for cell, value in zip(row.cells, values):
                cell.text = value
        picture = doc.add_picture(str(self.make_png()), width=Mm(155))
        picture._inline.docPr.set("title", "drfp_performance")
        doc.add_paragraph("그림 2. 원본 캡션", style="Caption")
        small = doc.add_picture(str(self.make_png()), width=Mm(50))
        small._inline.docPr.set("title", "ds_celecoxib")
        ratio = picture.width / picture.height
        before = gate.content_snapshot(doc)
        gate.set_layout(doc)
        self.assertTrue(gate.verify_layout_preservation(before, doc)["unchanged"])
        self.assertAlmostEqual(picture.width / Mm(1), 130, places=1)
        self.assertAlmostEqual(picture.width / picture.height, ratio, places=5)
        self.assertAlmostEqual(small.width / Mm(1), 50, places=1)
        self.assertEqual(doc.styles["Normal"].font.size.pt, 11)
        self.assertEqual(doc.styles["Normal"].paragraph_format.line_spacing, 1.15)
        self.assertEqual(table.cell(1, 1).paragraphs[0].runs[0].font.size.pt, 11)
        self.assertIsNone(table.rows[1].height)
        self.assertIsNotNone(table.rows[1]._tr.trPr.find(qn("w:cantSplit")))
        path = self.root / "compact.docx"
        doc.save(path)
        self.assertTrue(gate.verify_layout_preservation(before, Document(path))["unchanged"])
        table.cell(1, 1).text = "changed"
        with self.assertRaisesRegex(ValueError, "layout changed"):
            gate.verify_layout_preservation(before, doc)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_condition_score_width_and_caption_keep_preserve_data(self):
        from docx import Document
        from docx.shared import Mm
        doc = Document()
        caption = doc.add_paragraph("표: 모델별 조건 후보")
        table = doc.add_table(rows=2, cols=5)
        for row, values in zip(table.rows, (
                ("모델", "순위", "원점수", "온도 (Kelvin/°C)", "화학종 (role; amt)"),
                ("ASKCOS", "2", "score 0.030121427", "269.974 K / -3.176 °C", "4-MAP; ETFA; NaOMe"))):
            for cell, value in zip(row.cells, values):
                cell.text = value
        before = gate.content_snapshot(doc)
        gate.set_layout(doc)
        self.assertTrue(caption.paragraph_format.keep_with_next)
        self.assertAlmostEqual(table.columns[2].width/Mm(1), 27, places=1)
        self.assertAlmostEqual(table.columns[4].width/Mm(1), 77, places=1)
        self.assertTrue(gate.verify_layout_preservation(before, doc)["unchanged"])

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_preservation_rejects_removed_prose_and_figure(self):
        from docx import Document
        doc = Document()
        paragraph = doc.add_paragraph("필수 설명")
        shape = doc.add_picture(str(self.make_png()))
        before = gate.content_snapshot(doc)
        paragraph.text = ""
        with self.assertRaisesRegex(ValueError, "layout changed"):
            gate.verify_layout_preservation(before, doc)
        paragraph.text = "필수 설명"
        shape._inline.getparent().remove(shape._inline)
        with self.assertRaisesRegex(ValueError, "layout changed"):
            gate.verify_layout_preservation(before, doc)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_duplicate_appendix_headings_are_rejected(self):
        from docx import Document
        document = Document()
        document.add_heading("Appendix A — MOPAC", level=1)
        document.add_heading("Appendix A — MOPAC", level=1)
        with self.assertRaisesRegex(ValueError, "duplicate appendix"):
            gate.set_layout(document)

    @unittest.skipUnless(importlib.util.find_spec("pymupdf"), "PyMuPDF unavailable")
    def test_blank_rendered_pdf_page_is_rejected(self):
        import pymupdf
        path = self.root / "blank.pdf"
        document = pymupdf.open()
        document.new_page()
        document.save(path)
        document.close()
        with self.assertRaisesRegex(RuntimeError, "empty page"):
            gate.assert_no_blank_pages(path)

    @unittest.skipUnless(importlib.util.find_spec("pymupdf"), "PyMuPDF unavailable")
    def test_pdf_figure_placement_outside_page_is_rejected(self):
        import pymupdf
        from finalize_report import verify_rendered_pdf_figures, ValidationError
        path = self.root / "clipped.pdf"
        with pymupdf.open() as doc:
            page = doc.new_page()
            page.insert_image(pymupdf.Rect(-35, 40, 100, 150), filename=str(self.make_png()))
            doc.save(path)
        with self.assertRaisesRegex(ValidationError, "exceeds page bounds"):
            verify_rendered_pdf_figures(path, 1)

    @unittest.skipUnless(importlib.util.find_spec("docx") and importlib.util.find_spec("pymupdf"),
                         "python-docx/PyMuPDF unavailable")
    @unittest.skipUnless(sys.platform == "win32", "Word COM integration requires Windows")
    def test_word_exact_20_pages_passes_and_21_pages_is_blocked(self):
        twenty = self.run_gate(self.make_docx(20), self.root / "twenty.docx", "both")
        self.assertEqual(twenty.returncode, 0, twenty.stdout + twenty.stderr)
        layout = json.loads((self.root / "twenty.layout.json").read_text(encoding="utf-8"))
        self.assertEqual(layout["rendered_pages"], 20)
        self.assertEqual(layout["renderer_checks"][0]["renderer"], "Microsoft Word")
        import pymupdf
        with pymupdf.open(self.root / "twenty.pdf") as pdf:
            self.assertEqual(pdf.page_count, 20)
        self.assertEqual(gate.sha((self.root / "twenty.docx").read_bytes()), layout["docx_sha256"])
        self.assertEqual(gate.sha((self.root / "twenty.pdf").read_bytes()), layout["pdf_sha256"])

        twenty_one = self.run_gate(self.make_docx(21), self.root / "twenty-one.docx", "both")
        self.assertNotEqual(twenty_one.returncode, 0)
        self.assertIn("outside 1", twenty_one.stderr + twenty_one.stdout)
        self.assertFalse((self.root / "twenty-one.docx").exists())
        self.assertFalse((self.root / "twenty-one.pdf").exists())
        self.assertFalse((self.root / "twenty-one.layout.json").exists())

        thirty_two = self.run_gate(self.make_docx(32), self.root / "thirty-two.docx", "both")
        self.assertNotEqual(thirty_two.returncode, 0)
        self.assertIn("outside 1", thirty_two.stderr + thirty_two.stdout)
        self.assertFalse((self.root / "thirty-two.docx").exists())
        self.assertFalse((self.root / "thirty-two.pdf").exists())
        self.assertFalse((self.root / "thirty-two.layout.json").exists())

    @unittest.skipUnless(importlib.util.find_spec("docx") and importlib.util.find_spec("pymupdf"),
                         "python-docx/PyMuPDF unavailable")
    @unittest.skipUnless(sys.platform == "win32", "Word COM integration requires Windows")
    def test_docx_pdf_and_both_formats_and_overwrite_protection(self):
        for file_format in ("docx", "pdf", "both"):
            stem = self.root / f"format-{file_format}"
            result = self.run_gate(self.make_docx(1), stem.with_suffix(".docx"), file_format)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(stem.with_suffix(".docx").exists(), file_format in ("docx", "both"))
            self.assertEqual(stem.with_suffix(".pdf").exists(), file_format in ("pdf", "both"))
            layout = json.loads(stem.with_suffix(".layout.json").read_text(encoding="utf-8"))
            self.assertEqual(layout["requested_format"], file_format)
            self.assertEqual(layout["rendered_pages"], 1)
            if file_format in ("docx", "both"):
                self.assertEqual(hashlib.sha256(stem.with_suffix(".docx").read_bytes()).hexdigest(),
                                 layout["docx_sha256"])
            else:
                self.assertIsNone(layout["docx_sha256"])
            if file_format in ("pdf", "both"):
                self.assertEqual(hashlib.sha256(stem.with_suffix(".pdf").read_bytes()).hexdigest(),
                                 layout["pdf_sha256"])
            else:
                self.assertIsNone(layout["pdf_sha256"])

        protected = self.root / "protected.docx"
        protected.with_suffix(".pdf").write_bytes(b"preserve")
        before = protected.with_suffix(".pdf").read_bytes()
        denied = self.run_gate(self.make_docx(1), protected, "both")
        self.assertNotEqual(denied.returncode, 0)
        self.assertEqual(protected.with_suffix(".pdf").read_bytes(), before)

    @unittest.skipUnless(importlib.util.find_spec("docx"), "python-docx unavailable")
    def test_renderer_absence_and_conversion_error_never_create_outputs(self):
        draft = self.make_docx(1)
        output = self.root / "no-renderer.docx"
        with patch.object(gate.shutil, "which", return_value=None):
            with self.assertRaisesRegex(SystemExit, "no supported Word or LibreOffice renderer"):
                gate.main([str(draft), str(output)])
        self.assertFalse(output.exists())

        output = self.root / "failed-conversion.docx"
        with patch.object(gate.shutil, "which", side_effect=lambda name: "soffice" if name == "soffice" else None), \
             patch.object(gate, "convert_libreoffice", side_effect=RuntimeError("synthetic render failure")):
            with self.assertRaisesRegex(SystemExit, "conversion/rendering failed"):
                gate.main([str(draft), str(output)])
        self.assertFalse(output.exists())
        self.assertFalse(output.with_suffix(".pdf").exists())


if __name__ == "__main__":
    unittest.main()

