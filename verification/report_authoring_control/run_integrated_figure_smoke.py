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
        markdown.write_text(
            "# 통합 렌더링 시험\n\n한글 본문, 표, 구조 그림 자동 삽입 시험입니다.\n\n"
            "|항목|내용|\n|---|---|\n|대상|Celecoxib|\n|시험|렌더링|\n\n" +
            "\n\n".join(f"## {heading}\n\n시험용 학술 문장입니다." for heading in headings),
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
        result = {
            "status": "PASS", "source": "synthetic test prose; no Solar/model call",
            "rendered_docx_sha256": __import__("hashlib").sha256(normalized_docx.read_bytes()).hexdigest(),
            "docx": package, "pdf": pdf,
        }
        evidence_path = ROOT / "verification/report_authoring_control/figure_render_smoke_latest.json"
        evidence_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        result["evidence_path"] = evidence_path.relative_to(ROOT).as_posix()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
