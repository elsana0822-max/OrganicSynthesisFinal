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

    def test_smiles_fences_inline_markdown_lists_quotes_and_escaped_table_pipes(self):
        from docx import Document
        smiles = "CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1"
        second = "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1.NNc1ccc(S(N)(=O)=O)cc1>>Celecoxib"
        body = (
            "# Literal Markdown integration\n\n"
            + f"## {self.headings[0]}\n\n"
            + "SMILES: `" + smiles + "` and **bold**, *italic*, ~~removed~~, "
              "[source](https://example.org/source).\n\n"
            + "```smiles\n" + smiles + "\n" + second + "\n```\n\n"
            + "| token | value |\n|---|---|\n| `A|B` | left\\|right |\n\n"
            + "- bullet item\n1. numbered item\n> quoted line\n\n"
            + "\n\n".join(f"## {heading}\n\nContext." for heading in self.headings[1:])
        )
        with tempfile.TemporaryDirectory() as temp:
            source, output = Path(temp) / "literal.md", Path(temp) / "literal.docx"
            source.write_text(body, encoding="utf-8")
            result = render(source, output, self.current, self.manifest_path)
            document = Document(output)
        self.assertEqual(result["required_figures_inserted"], 10)
        self.assertTrue(any(smiles in p.text for p in document.paragraphs))
        self.assertTrue(any(second in p.text for p in document.paragraphs))
        self.assertIn("SMILES: " + smiles + " and bold, italic, removed, source.",
                      [p.text for p in document.paragraphs])
        self.assertIn("bullet item", [p.text for p in document.paragraphs])
        self.assertIn("1. numbered item", [p.text for p in document.paragraphs])
        self.assertIn("quoted line", [p.text for p in document.paragraphs])
        self.assertEqual(len(document.tables), 2)  # one Markdown table plus the three-image Discovery Studio panel
        escaped_table = next(table for table in document.tables if len(table.columns) == 2)
        self.assertEqual([c.text for c in escaped_table.rows[1].cells], ["A|B", "left|right"])
        self.assertEqual(len(document.inline_shapes), 10)

    def test_bare_url_preserves_underscores(self):
        from docx import Document
        from render_report import add_inline
        p = Document().add_paragraph()
        url = "https://www.accessdata.fda.gov/drugsatfda_docs/nda/98/20998AP_appltr.pdf"
        add_inline(p, "FDA: " + url + "; _italic_")
        self.assertEqual(p.text, "FDA: " + url + "; italic")
        self.assertTrue(p.runs[-1].italic)

    def test_unclosed_code_fence_is_rejected_without_partial_docx(self):
        with tempfile.TemporaryDirectory() as temp:
            source, output = Path(temp) / "unclosed.md", Path(temp) / "unclosed.docx"
            source.write_text("# Test\n\n```smiles\nCC>>N\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unclosed Markdown code fence"):
                render(source, output, self.current, None)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
