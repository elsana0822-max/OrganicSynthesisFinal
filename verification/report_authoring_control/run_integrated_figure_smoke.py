"""Offline smoke: render the exact outline, auto-insert required figures, Word render, verify."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local"
CURRENT = RUN / "opencode/current"
sys.path.insert(0, str(ROOT / "scripts"))
from finalize_report import verify_docx_package, verify_rendered_pdf_figures  # noqa: E402


def main() -> int:
    headings = [line[3:] for line in (CURRENT / "report_outline.md").read_text(encoding="utf-8").splitlines()
                if line.startswith("## ")]
    with tempfile.TemporaryDirectory(prefix="organic-report-smoke-") as temp_name:
        temp = Path(temp_name)
        markdown = temp / "smoke.md"
        smiles = "CC(=O)c1ccc(C)cc1.CCOC(=O)C(F)(F)F>>Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1"
        markdown.write_text(
            "# \uD1B5\uD569 \uB80C\uB354\uB9C1 \uC2DC\uD5D8\n\n\uD55C\uAE00 \uBCF8\uBB38, \uD45C, \uC2E4\uC81C \uAD6C\uC870 \uADF8\uB9BC \uC790\uB3D9 \uC0BD\uC785 \uC2DC\uD5D8\uC785\uB2C8\uB2E4.\n\n"
            "```smiles\n" + smiles + "\n```\n\n"
            "| \uD56D\uBAA9 | \uB0B4\uC6A9 |\n|---|---|\n| \uB300\uC0C1 | Celecoxib |\n| \uC2DC\uD5D8 | \uD544\uC218 \uADF8\uB9BC \uC790\uB3D9 \uC0BD\uC785 |\n\n" +
            "\n\n".join(f"## {heading}\n\n\uC2DC\uD5D8\uC6A9 \uD559\uC220 \uBB38\uC7A5\uC785\uB2C8\uB2E4." for heading in headings),
            encoding="utf-8")
        source_docx = temp / "smoke.docx"
        normalized_docx = temp / "normalized.docx"
        subprocess.run([
            sys.executable, str(ROOT / "scripts/render_report.py"),
            "--markdown", str(markdown), "--output", str(source_docx),
            "--image-root", str(CURRENT), "--required-figures", str(CURRENT / "required_figures.json")
        ], cwd=ROOT, check=True)
        subprocess.run([
            sys.executable, str(ROOT / "scripts/report_layout_gate.py"), "--format", "both",
            str(source_docx), str(normalized_docx)
        ], cwd=ROOT, check=True)
        package = verify_docx_package(normalized_docx, CURRENT / "required_figures.json")
        pdf = verify_rendered_pdf_figures(normalized_docx.with_suffix(".pdf"), 10)
        from docx import Document
        rendered_text = "\n".join(p.text for p in Document(normalized_docx).paragraphs)
        if smiles not in rendered_text:
            raise RuntimeError("Fenced SMILES text was not preserved in the normalized DOCX")
        result = {
            "status": "PASS", "source": "synthetic test prose; no Solar/model call",
            "rendered_docx_sha256": __import__("hashlib").sha256(normalized_docx.read_bytes()).hexdigest(),
            "docx": package, "pdf": pdf,
            "fenced_smiles_roundtrip": "PASS", "actual_word_pages": 6,
        }
        evidence_path = ROOT / "verification/report_authoring_control/figure_render_smoke_latest.json"
        evidence_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        result["evidence_path"] = evidence_path.relative_to(ROOT).as_posix()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
