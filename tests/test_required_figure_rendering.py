"""Required report figures are deterministically inserted and source-bound."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_report import render
from finalize_report import verify_docx_package


class RequiredFigureRenderingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.current = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
        cls.manifest_path = cls.current / "required_figures.json"
        cls.manifest = json.loads(cls.manifest_path.read_text(encoding="utf-8"))
        cls.headings = [line[3:] for line in (cls.current / "report_outline.md").read_text(encoding="utf-8").splitlines()
                        if line.startswith("## ")]

    def markdown(self, headings=None):
        headings = self.headings if headings is None else headings
        return "# Renderer integration fixture\n\n" + "\n\n".join(
            f"## {heading}\n\nSynthetic test prose with figure context." for heading in headings)

    def test_all_ten_bound_figures_are_inserted_without_markdown_image_links(self):
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            source, output = temp / "test.md", temp / "test.docx"
            source.write_text(self.markdown(), encoding="utf-8")
            result = render(source, output, self.current, self.manifest_path)
            package = verify_docx_package(output, self.manifest_path)
        self.assertEqual(result["required_figures_inserted"], 10)
        self.assertEqual(package["embedded_images"], 10)
        self.assertEqual(set(package["required_figures_checked"]),
                         {x["id"] for x in self.manifest["figures"]})

    def test_missing_insertion_heading_blocks_render(self):
        with tempfile.TemporaryDirectory() as temp:
            source, output = Path(temp) / "test.md", Path(temp) / "test.docx"
            source.write_text(self.markdown(["Only a title"]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "anchors are missing"):
                render(source, output, self.current, self.manifest_path)

    def test_wrong_asset_hash_blocks_render(self):
        altered = json.loads(json.dumps(self.manifest))
        altered["figures"][0]["sha256"] = "0" * 64
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            mf = temp / "figures.json"
            mf.write_text(json.dumps(altered), encoding="utf-8")
            source, output = temp / "test.md", temp / "test.docx"
            source.write_text(self.markdown(), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                render(source, output, self.current, mf)

    def test_docx_with_no_drawing_objects_is_rejected(self):
        from docx import Document
        from docx.shared import Cm
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "none.docx"
            doc = Document()
            section = doc.sections[0]
            section.page_width, section.page_height = Cm(21), Cm(29.7)
            section.top_margin = section.bottom_margin = section.left_margin = section.right_margin = Cm(2)
            doc.add_paragraph("A figure caption is not a picture.")
            doc.save(path)
            with self.assertRaisesRegex(Exception, "no embedded figure"):
                verify_docx_package(path, self.manifest_path)


if __name__ == "__main__":
    unittest.main()
