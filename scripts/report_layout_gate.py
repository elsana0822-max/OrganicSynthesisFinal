"""Normalize DOCX layout and fail closed on actual rendered page count.
Requires python-docx, pypdf and an existing LibreOffice installation.
Usage: python scripts/report_layout_gate.py draft.docx output.docx
No model calls; does not author or rewrite prose.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("draft", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--format", choices=["both","docx","pdf"], default="both")
    a = p.parse_args()
    from docx import Document
    from docx.shared import Mm, Pt
    from docx.oxml.ns import qn
    from pypdf import PdfReader
    if a.output.suffix.lower() != ".docx":
        raise SystemExit("Output must be a .docx base path")
    if a.draft.resolve() == a.output.resolve() or any(x.exists() for x in [a.output, a.output.with_suffix(".pdf"), a.output.with_suffix(".layout.json")]):
        raise SystemExit("Use a new output path; never overwrite.")
    renderer = shutil.which("soffice") or shutil.which("libreoffice")
    word_shell = shutil.which("powershell") or shutil.which("pwsh")
    word_script = Path(__file__).with_name("word_page_gate.ps1")
    if not renderer and not word_shell:
        raise SystemExit("UNVERIFIED: no renderer; no final output")
    d = Document(a.draft)
    for s in d.sections:
        s.page_width, s.page_height = Mm(210), Mm(297)
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Mm(20)
        s.gutter = Mm(0)
    normal = d.styles["Normal"]
    normal.font.size = Pt(11)
    normal.font.name = "Malgun Gothic"
    normal.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(4)
    for para in d.paragraphs:
        if para.style.name == "Normal":
            para.paragraph_format.line_spacing = 1.15
            para.paragraph_format.space_after = Pt(4)
            for run in para.runs:
                run.font.size = Pt(11)
    for table in d.tables:
        n = len(table.columns)
        if n > 6:
            raise SystemExit("REVISE: split wide table into compact tables (max 6 columns)")
        table.autofit = False
        weights = [1] * n
        for i in range(n):
            lengths = [len(row.cells[i].text) for row in table.rows if len(row.cells)>i]
            weights[i] = max(1, min(3, (max(lengths, default=1)/12)**0.5))
        for i, col in enumerate(table.columns):
            width = Mm(170 * weights[i]/sum(weights))
            col.width = width
            for cell in col.cells:
                cell.width = width
                for para in cell.paragraphs:
                    para.paragraph_format.space_after = Pt(2)
                    for run in para.runs:
                        run.font.size = Pt(11)
        for row in table.rows:
            if any(len(c.text)>160 for c in row.cells):
                raise SystemExit("REVISE: move long table commentary into prose")
    for shape in d.inline_shapes:
        scale = min(1, Mm(165)/max(1,shape.width), Mm(105)/max(1,shape.height))
        if scale < 1:
            shape.width, shape.height = int(shape.width*scale), int(shape.height*scale)
    if not d.inline_shapes:
        raise SystemExit("REVISE: no embedded inline figures")
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        draft = root / "candidate.docx"
        d.save(draft)
        pdf = root/"candidate.pdf"
        word = None
        if word_shell and __import__("os").name == "nt":
            wp = subprocess.run([word_shell,"-NoProfile","-File",str(word_script),"-Docx",str(draft),"-Pdf",str(pdf)],capture_output=True,text=True,timeout=180)
            if wp.returncode == 1:
                raise SystemExit("REVISE: Word page gate failed: "+wp.stdout)
            if wp.returncode == 0:
                word = json.loads(wp.stdout)
        if not pdf.is_file() and renderer:
            proc = subprocess.run([renderer, "-env:UserInstallation="+(root/"profile").as_uri(),
            "--headless","--convert-to","pdf","--outdir",str(root),str(draft)],
            capture_output=True,text=True,timeout=180)
            if proc.returncode:
                raise SystemExit("UNVERIFIED: rendering failed: "+proc.stderr)
        if not pdf.is_file():
            raise SystemExit("UNVERIFIED: no rendered PDF")
        pages = len(PdfReader(pdf).pages)
        print(json.dumps({"rendered_pages":pages,"renderer":renderer,
            "layout_gate_pass":0<pages<=20,"visual_review_required":True}))
        if not 0<pages<=20:
            raise SystemExit("REVISE: actual page count outside 1–20")
        a.output.parent.mkdir(parents=True,exist_ok=True)
        if a.format != "pdf":
            shutil.copyfile(draft,a.output)
        evidence = a.output.with_suffix(".pdf")
        shutil.copyfile(pdf,evidence)
        a.output.with_suffix(".layout.json").write_text(json.dumps({
            "rendered_pages":pages,"renderer":"Microsoft Word" if word else renderer,
            "word_verification":word,
            "docx_sha256":hashlib.sha256(draft.read_bytes()).hexdigest(),
            "docx_word_verified":bool(word),
            "requested_format":a.format,
            "pdf_sha256":hashlib.sha256(evidence.read_bytes()).hexdigest(),
            "layout_gate_pass":True,"visual_review_required":True},indent=2),encoding="utf-8")

if __name__ == "__main__":
    main()
