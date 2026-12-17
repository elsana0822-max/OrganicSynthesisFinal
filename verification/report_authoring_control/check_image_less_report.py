"""Record that the known image-less Solar report fails the current required-figure gate."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = Path.home() / "Downloads/Celecoxib_Synthesis_Report.docx"
CURRENT = ROOT / "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
sys.path.insert(0, str(ROOT / "scripts"))
from finalize_report import verify_docx_package  # noqa: E402


def main() -> int:
    evidence: dict = {"report_path": str(REPORT), "checked_without_modification": True}
    if not REPORT.is_file():
        evidence.update(status="NOT_AVAILABLE", reason="known image-less report was not found")
    else:
        data = REPORT.read_bytes()
        evidence.update(report_sha256=hashlib.sha256(data).hexdigest(), report_bytes=len(data))
        try:
            result = verify_docx_package(REPORT, CURRENT / "required_figures.json")
            evidence.update(status="UNEXPECTED_PASS", package=result)
        except Exception as exc:
            evidence.update(status="BLOCKED_AS_EXPECTED", gate_error=str(exc))
        try:
            from docx import Document
            document = Document(REPORT)
            evidence["python_docx_inline_shapes"] = len(document.inline_shapes)
            evidence["paragraph_count"] = len(document.paragraphs)
            evidence["table_count"] = len(document.tables)
        except Exception as exc:
            evidence["inspection_error"] = f"{type(exc).__name__}: {exc}"
    output = ROOT / "verification/report_authoring_control/image_less_report_gate.json"
    output.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(evidence, ensure_ascii=False, indent=2))
    return 0 if evidence["status"] in {"BLOCKED_AS_EXPECTED", "NOT_AVAILABLE"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
