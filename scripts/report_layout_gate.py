"""Normalize a model-authored DOCX and fail closed on actual rendered pages.

No model call or prose authoring occurs. Requires python-docx and either
Microsoft Word on Windows or an existing LibreOffice installation. PDF page
counting uses pypdf or PyMuPDF when present.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pdf_pages(path: Path) -> int:
    """Return a parsed PDF page count; never infer it from DOCX metadata."""
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(path)).pages)
    except ImportError:
        try:
            import pymupdf
        except ImportError as exc:
            raise RuntimeError("PDF page-count verification requires pypdf or PyMuPDF") from exc
        with pymupdf.open(path) as pdf:
            if pdf.is_encrypted:
                raise RuntimeError("Rendered PDF is encrypted; page count cannot be verified")
            return pdf.page_count


def assert_no_blank_pages(path: Path) -> None:
    """Reject rendered pages with no text and no images."""
    try:
        import pymupdf
    except ImportError:
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("Blank-page verification requires PyMuPDF or pypdf") from exc
        for number, page in enumerate(PdfReader(str(path)).pages, 1):
            if not (page.extract_text() or "").strip():
                raise RuntimeError(f"Rendered PDF contains an empty page: {number}")
        return
    with pymupdf.open(path) as pdf:
        for number, page in enumerate(pdf, 1):
            if not page.get_text().strip() and not page.get_images(full=True):
                raise RuntimeError(f"Rendered PDF contains an empty page: {number}")


class PDFExportUnavailable(RuntimeError):
    """PDF export unavailable without a known content or page-limit violation."""


def run_word(shell: str, script: Path, docx: Path, pdf: Path, allow_over_limit_review=False) -> dict:
    before = sha(docx.read_bytes())
    proc = subprocess.run(
        [shell, "-NoProfile", "-NonInteractive", "-File", str(script),
         "-Docx", str(docx), "-Pdf", str(pdf)] + (["-AllowOverLimitReview"] if allow_over_limit_review else []),
        capture_output=True, text=True, timeout=240, check=False,
    )
    if proc.returncode == 4:
        if sha(docx.read_bytes()) != before:
            raise RuntimeError("Microsoft Word changed DOCX bytes during failed PDF export")
        raise PDFExportUnavailable(proc.stderr.strip() or "Microsoft Word PDF export failed")
    if proc.returncode == 3:
        raise FileNotFoundError(proc.stdout.strip() or "Microsoft Word COM is unavailable")
    try:
        result = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        detail = proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}"
        raise RuntimeError(f"Microsoft Word page gate failed or returned invalid JSON: {detail}") from exc
    if not isinstance(result.get("pages"), int):
        raise RuntimeError("Microsoft Word page gate did not verify the DOCX")
    if result.get("docx_sha256") != sha(docx.read_bytes()):
        raise RuntimeError("Microsoft Word page gate DOCX hash does not match the rendered input")
    if proc.returncode == 1 and result["pages"] > 20:
        if allow_over_limit_review and (not result.get("pdf_exported") or not pdf.is_file()):
            raise RuntimeError("Word exceeded page limit but did not provide a review PDF")
        return result
    if proc.returncode != 0:
        detail = proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}"
        raise RuntimeError(f"Microsoft Word page gate failed: {detail}")
    if not 1 <= result["pages"] <= 20:
        return result
    if result.get("word_page_gate_pass") is not True:
        raise RuntimeError("Microsoft Word page gate failed its hash or PDF export check")
    if not pdf.is_file() or pdf.stat().st_size < 8 or not pdf.read_bytes().startswith(b"%PDF-"):
        raise PDFExportUnavailable("Microsoft Word did not produce a valid PDF export")
    return result


# Physical width caps for the known report exhibits; never upscale or
# resample their original media. Keep reaction structures and atom labels large.
FIGURE_WIDTH_MM = {
    "route_full": 160, "rdkit_atom_map": 150, "rdkit_access_vectors": 140,
    "drfp_performance": 130, "drfp_domain": 130,
    "epi_s01_temperature": 125, "epi_s02_temperature": 125,
    "ds_celecoxib": 52.5, "ds_diketone": 52.5, "ds_hydrazine": 52.5,
}


def content_snapshot(document) -> dict:
    """Fingerprint ordered body text, table structure and embedded image bytes.
    Excludes only formatting; paragraph breaks, cell boundaries and figure
    anchors are preserved. Does not certify scientific or visual correctness.
    """
    from docx.oxml.ns import qn
    structural = {qn("w:"+tag) for tag in ("p", "tbl", "tr", "tc")}
    literal = {qn("w:"+tag) for tag in ("t", "tab", "br", "cr", "instrText")}
    tokens = []
    figures = []
    def walk(node):
        if node.tag in structural:
            tokens.append(("start", node.tag))
        if node.tag in literal:
            tokens.append(("literal", node.tag, node.text, node.get(qn("w:type"))))
        if node.tag == qn("wp:inline"):
            props = node.find(qn("wp:docPr"))
            media = []
            for blip in node.xpath(".//a:blip"):
                rel = blip.get(qn("r:embed"))
                if rel is None:
                    raise ValueError("Layout preservation requires embedded, not linked, figures")
                media.append(sha(document.part.related_parts[rel].blob))
            record = (props.get("title", ""), props.get("descr", ""), tuple(media))
            figures.append(record)
            tokens.append(("figure", record))
        for child in node:
            walk(child)
        if node.tag in structural:
            tokens.append(("end", node.tag))
    walk(document.element.body)
    return {
        "payload_sha256": sha(json.dumps(tokens, ensure_ascii=False).encode("utf-8")),
        "tables": len(document.tables),
        "table_rows": sum(len(table.rows) for table in document.tables),
        "embedded_figures": len(figures),
    }


def verify_layout_preservation(before: dict, document) -> dict:
    after = content_snapshot(document)
    if before != after:
        raise ValueError("REVISE: layout changed body text, table structure, figure anchors or image bytes")
    return {**after, "unchanged": True}


def figure_dimensions(document) -> list[dict]:
    from docx.shared import Mm
    return [{"id": shape._inline.docPr.get("title", ""),
             "width_mm": round(shape.width / Mm(1), 3),
             "height_mm": round(shape.height / Mm(1), 3)}
            for shape in document.inline_shapes]


def set_layout(document) -> None:
    from docx.oxml.ns import qn
    from docx.shared import Mm, Pt

    appendix_titles = []
    for paragraph in document.paragraphs:
        title = re.sub(r"\s+", " ", paragraph.text).strip().casefold()
        is_heading = paragraph.style.name.startswith("Heading") or paragraph.style.name.startswith("제목")
        if is_heading and re.match(r"^(?:appendix|부록)(?:\s|$)", title):
            appendix_titles.append(title)
    duplicate_appendices = sorted({title for title in appendix_titles if appendix_titles.count(title) > 1})
    if duplicate_appendices:
        raise ValueError("REVISE: duplicate appendix heading(s): " + ", ".join(duplicate_appendices))

    for section in document.sections:
        section.page_width, section.page_height = Mm(210), Mm(297)
        section.top_margin = section.bottom_margin = Mm(20)
        section.left_margin = section.right_margin = Mm(20)
        section.gutter = Mm(0)

    for style in document.styles:
        if style.type == 1:  # WD_STYLE_TYPE.PARAGRAPH
            style.font.size = Pt(11)
            style.font.name = "Malgun Gothic"
            style.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Malgun Gothic")
    normal = document.styles["Normal"]
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(2)
    # Ordinary body text stays 11 pt / 1.15. Only paragraph and exhibit
    # whitespace are tightened; never use fixed row heights or tiny fonts.
    for name in ("Title", "Heading 1", "Heading 2", "Heading 3"):
        style = document.styles[name]
        style.paragraph_format.space_before = Pt(6 if name != "Title" else 0)
        style.paragraph_format.space_after = Pt(2)
    caption = document.styles["Caption"].paragraph_format
    caption.space_before = Pt(1)
    caption.space_after = Pt(2)
    caption.line_spacing = 1.05
    caption.keep_with_next = False

    for paragraph in document.paragraphs:
        if paragraph.style.name == "Normal":
            paragraph.paragraph_format.line_spacing = 1.15
            paragraph.paragraph_format.space_after = Pt(2)
            for run in paragraph.runs:
                run.font.size = Pt(11)
        if paragraph.text.startswith("표:"):
            paragraph.paragraph_format.keep_with_next = True
            paragraph.paragraph_format.space_before = Pt(2)
            paragraph.paragraph_format.space_after = Pt(1)
        if paragraph._p.xpath(".//wp:inline"):
            paragraph.paragraph_format.space_before = Pt(0)
            paragraph.paragraph_format.space_after = Pt(1)
            paragraph.paragraph_format.line_spacing = 1.0

    all_paragraphs = list(document.paragraphs) + [
        paragraph for table in document.tables for row in table.rows
        for cell in row.cells for paragraph in cell.paragraphs
    ]
    for paragraph in all_paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(11)
            run.font.name = "Malgun Gothic"
            run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Malgun Gothic")

    for table in document.tables:
        count = len(table.columns)
        if count > 6:
            raise ValueError("REVISE: split wide table into compact tables (maximum six columns)")
        if count == 0:
            raise ValueError("REVISE: table has no columns")
        table.autofit = False
        # Keep data rows intact across page breaks and repeat the first row as
        # a header. Word honors these OOXML flags during repagination.
        from docx.oxml import OxmlElement
        # Moderate cell padding, not automatic font shrinking. Keep room
        # for 11 pt Korean characters and long chemical structures.
        tbl_pr = table._tbl.tblPr
        margins = tbl_pr.find(qn("w:tblCellMar"))
        if margins is None:
            margins = OxmlElement("w:tblCellMar")
            tbl_pr.insert_element_before(margins, "w:tblLook")
        for side, width in (("top", 20), ("bottom", 20), ("left", 80), ("right", 80)):
            value = margins.find(qn("w:"+side))
            if value is None:
                value = OxmlElement("w:"+side)
                margins.append(value)
            value.set(qn("w:w"), str(width))
            value.set(qn("w:type"), "dxa")
        for row_index, row in enumerate(table.rows):
            tr_pr = row._tr.get_or_add_trPr()
            cant_split = tr_pr.find(qn("w:cantSplit"))
            if cant_split is None:
                tr_pr.append(OxmlElement("w:cantSplit"))
            if row_index == 0:
                tbl_header = tr_pr.find(qn("w:tblHeader"))
                if tbl_header is None:
                    tbl_header = OxmlElement("w:tblHeader")
                    tbl_header.set(qn("w:val"), "true")
                    tr_pr.append(tbl_header)
        headers = [re.sub(r"\s+", " ", cell.text).strip().casefold()
                   for cell in table.rows[0].cells]
        weights = []
        for index in range(count):
            lengths = [len(row.cells[index].text) for row in table.rows if len(row.cells) > index]
            header = headers[index]
            semantic_weight = None
            if any(key in header for key in ("rank", "순위", "순번")):
                semantic_weight = 0.58
            elif any(key in header for key in ("화학종", "smiles", "agent", "reagent", "chemical", "species", "구조")):
                semantic_weight = 2.35
            elif any(key in header for key in ("score", "점수", "r²", "r2", "mae", "rmse", "당량", "amt")):
                semantic_weight = 0.82
            elif any(key in header for key in ("temperature", "온도", "temperature k", "temperature °c")):
                semantic_weight = 1.12
            elif any(key in header for key in ("smiles", "agent", "reagent", "chemical", "species", "시약", "화학종", "구조")):
                semantic_weight = 2.35
            elif any(key in header for key in ("role", "역할")):
                semantic_weight = 1.25
            elif any(key in header for key in ("model", "모델", "step", "단계")):
                semantic_weight = 1.05
            if semantic_weight is None:
                semantic_weight = max(0.85, min(1.7, (max(lengths, default=1) / 20) ** 0.45))
            # Increase a semantic column modestly when its actual entries are
            # longer, without allowing one chemistry field to squeeze every
            # numeric/rank column to unreadable widths.
            content_factor = max(0.9, min(1.35, (max(lengths, default=1) / 24) ** 0.2))
            weights.append(semantic_weight * content_factor)
        # The three Discovery Studio cells contain pictures, not text columns.
        # Equal widths prevent a longer caption from squeezing an adjacent image.
        image_panel = count == 3 and len(table.rows) == 1 and all(
                cell._tc.xpath(".//wp:inline") for cell in table.rows[0].cells)
        if image_panel:
            weights = [1, 1, 1]
        elif headers == ["모델", "순위", "원점수", "온도 (kelvin/°c)", "화학종 (role; amt)"]:
            # Long decimal scores should not wrap across lines. Preserve
            # sufficient width for the species and temperature columns.
            weights = [23, 12, 27, 31, 77]
        elif headers == ["경로", "전구체 smiles (stock)", "state score"]:
            weights = [14, 128, 28]
        elif headers[0] == "항목" and count == 2 and headers[1] in {"문헌 보고값", "값", "원기록"}:
            weights = [54, 116]
        for index, column in enumerate(table.columns):
            width = Mm(170 * weights[index] / sum(weights))
            column.width = width
            for cell in column.cells:
                cell.width = width
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.space_before = Pt(0)
                    paragraph.paragraph_format.space_after = Pt(1 if image_panel else 0)
                    paragraph.paragraph_format.line_spacing = 1.0 if not image_panel else 1.05
                    # Cell paragraphs must not chain an entire multi-page
                    # table together with the following body paragraph.
                    paragraph.paragraph_format.keep_with_next = False
                    for run in paragraph.runs:
                        run.font.size = Pt(11)
        for row in table.rows:
            if any(len(cell.text) > 160 for cell in row.cells):
                raise ValueError("REVISE: move long table commentary into prose")

    from docx.shared import Mm
    for shape in document.inline_shapes:
        figure_id = shape._inline.docPr.get("title", "")
        width_cap = FIGURE_WIDTH_MM.get(figure_id, 165)
        if shape.width <= 0 or shape.height <= 0:
            raise ValueError("REVISE: figure has nonpositive dimensions")
        scale = min(1, Mm(width_cap) / shape.width, Mm(105) / shape.height)
        if scale < 1:
            width, height = int(shape.width * scale), int(shape.height * scale)
            shape.width, shape.height = width, height


def convert_libreoffice(renderer: str, docx: Path, pdf: Path, profile: Path) -> None:
    # LibreOffice always derives the output basename from the input DOCX.
    actual = pdf.parent / (docx.stem + ".pdf")
    if actual.exists() or pdf.exists():
        raise RuntimeError("Refusing to overwrite an existing PDF render")
    proc = subprocess.run(
        [renderer, "-env:UserInstallation=" + profile.as_uri(), "--headless",
         "--convert-to", "pdf", "--outdir", str(pdf.parent), str(docx)],
        capture_output=True, text=True, timeout=240, check=False,
    )
    if proc.returncode or not actual.is_file():
        detail = proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}"
        raise RuntimeError(f"LibreOffice PDF rendering failed: {detail}")
    if actual != pdf:
        actual.replace(pdf)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("output", type=Path, help="New .docx base path; PDF uses the same stem")
    parser.add_argument("--format", choices=("both", "docx", "pdf"), default="both")
    parser.add_argument("--allow-docx-only", action="store_true",
                        help="Preview only: preserve normalized DOCX if PDF export is unavailable; never certify pages")
    parser.add_argument("--allow-over-limit-review", action="store_true",
                        help="Preview only: keep actual rendered files with a distinct page-limit failure status")
    args = parser.parse_args(argv)

    if not args.draft.is_file():
        raise SystemExit(f"UNVERIFIED: draft DOCX not found: {args.draft}")
    if args.output.suffix.lower() != ".docx":
        raise SystemExit("Output must be a .docx base path")
    repo_root = Path(__file__).resolve().parents[1]
    if args.output.resolve().is_relative_to((repo_root / "report/final").resolve()):
        raise SystemExit("Direct writes to report/final are blocked; use scripts/finalize_report.py")
    if args.draft.resolve() == args.output.resolve():
        raise SystemExit("Use a new output path; never overwrite the draft.")

    docx_out = args.output
    pdf_out = args.output.with_suffix(".pdf")
    layout_out = args.output.with_suffix(".layout.json")
    wanted = (args.format in {"both", "docx"}, args.format in {"both", "pdf"})
    if (wanted[0] and docx_out.exists()) or (wanted[1] and pdf_out.exists()) or layout_out.exists():
        raise SystemExit("Use new output paths; existing files are never overwritten.")

    renderer = shutil.which("soffice") or shutil.which("libreoffice")
    shell = shutil.which("powershell.exe") or shutil.which("powershell") or shutil.which("pwsh")
    word_script = Path(__file__).with_name("word_page_gate.ps1")
    can_try_word = os.name == "nt" and bool(shell) and word_script.is_file()
    if args.allow_over_limit_review and args.format != "both":
        raise SystemExit("--allow-over-limit-review requires --format both")
    if args.allow_docx_only and args.format != "both":
        raise SystemExit("--allow-docx-only requires --format both")
    if not renderer and not can_try_word and not args.allow_docx_only:
        raise SystemExit("UNVERIFIED: no supported Word or LibreOffice renderer is available")

    try:
        from docx import Document
    except ImportError as exc:
        raise SystemExit("UNVERIFIED: python-docx is not installed") from exc

    try:
        document = Document(args.draft)
        original_payload = content_snapshot(document)
        figures_before = figure_dimensions(document)
        set_layout(document)
        verify_layout_preservation(original_payload, document)
        if not document.inline_shapes:
            raise ValueError("REVISE: report requires at least one embedded chemical structure figure")
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(str(exc)) from exc

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="report-layout-gate-") as temp:
        root = Path(temp)
        normalized = root / "normalized.docx"
        document.save(normalized)
        normalized_document = Document(normalized)
        preservation = verify_layout_preservation(original_payload, normalized_document)
        layout_policy = {"name": "exhibit_compact_v2", "body_font_pt": 11,
                         "body_line_spacing": 1.15, "margin_mm": 20,
                         "figures_before": figures_before,
                         "figures_after": figure_dimensions(normalized_document)}
        normalized_hash = sha(normalized.read_bytes())
        def docx_only(reason: str) -> int:
            if not args.allow_docx_only:
                raise SystemExit(f"UNVERIFIED: conversion/rendering failed: {reason}")
            data = normalized.read_bytes()
            if sha(data) != normalized_hash:
                raise SystemExit("UNVERIFIED: normalized DOCX bytes changed during PDF conversion")
            layout = {
                "schema_version": 1,
                "status": "docx_only_preview_pages_unverified",
                "requested_format": args.format,
                "rendered_pages": None,
                "renderer_checks": [],
                "word_verification": None,
                "input_draft_sha256": sha(args.draft.read_bytes()),
                "docx_output": docx_out.name,
                "docx_sha256": sha(data),
                "normalized_docx_sha256": sha(data),
                "pdf_output": None, "pdf_sha256": None,
                "verification_pdf_sha256": None,
                "pdf_unavailable_reason": reason,
                "layout_policy": layout_policy, "content_preservation": preservation,
                "visual_review_required": True, "content_review_required": True,
            }
            # No placeholder PDF, no fabricated page count, no approval.
            with docx_out.open("xb") as handle:
                handle.write(data)
            with layout_out.open("x", encoding="utf-8") as handle:
                handle.write(json.dumps(layout, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps(layout, ensure_ascii=False, indent=2))
            return 0

        if not renderer and not can_try_word:
            return docx_only("No supported Word or LibreOffice renderer is available")
        word_result = None
        primary_pdf = root / "word.pdf"
        renderer_used = None
        if can_try_word:
            try:
                word_result = run_word(shell, word_script, normalized, primary_pdf, allow_over_limit_review=True) if args.allow_over_limit_review else run_word(shell, word_script, normalized, primary_pdf)
                renderer_used = "Microsoft Word"
                word_pages = int(word_result["pages"])
                if 1 <= word_pages <= 20 or (args.allow_over_limit_review and word_pages > 20):
                    exported_pages = pdf_pages(primary_pdf)
                    if word_pages != exported_pages:
                        raise RuntimeError(f"Word page count ({word_pages}) differs from exported PDF ({exported_pages})")
                    assert_no_blank_pages(primary_pdf)
            except FileNotFoundError:
                if not renderer:
                    return docx_only("Microsoft Word is not available and LibreOffice is absent")
                word_result = None
            except (PDFExportUnavailable, subprocess.TimeoutExpired) as exc:
                if not args.allow_docx_only:
                    raise SystemExit(f"UNVERIFIED: conversion/rendering failed: {exc}") from exc
                if not renderer:
                    return docx_only(f"Microsoft Word PDF export unavailable: {exc}")
                word_result = None
            except RuntimeError as exc:
                # Integrity, page-count and blank-page errors are not conversion unavailability.
                raise SystemExit(f"UNVERIFIED: Word verification failed: {exc}") from exc

        if word_result is None:
            primary_pdf = root / "primary.pdf"
            try:
                convert_libreoffice(renderer, normalized, primary_pdf, root / "lo-profile-primary")
            except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
                return docx_only(f"LibreOffice PDF export failed: {exc}")
            primary_pages = pdf_pages(primary_pdf)
            assert_no_blank_pages(primary_pdf)
            renderer_used = "LibreOffice"
        else:
            primary_pages = int(word_result["pages"])

        renderer_checks = [{"renderer": renderer_used, "pages": primary_pages}]
        if primary_pages < 1 or (primary_pages > 20 and not args.allow_over_limit_review):
            raise SystemExit(f"REVISE: actual rendered page count is outside 1–20 ({renderer_used}: {primary_pages}); compact exhibit layout already applied; body and exhibits unchanged")
        if renderer and word_result is not None:
            lo_pdf = root / "libreoffice.pdf"
            try:
                convert_libreoffice(renderer, normalized, lo_pdf, root / "lo-profile-secondary")
                lo_pages = pdf_pages(lo_pdf)
                assert_no_blank_pages(lo_pdf)
            except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
                raise SystemExit(f"UNVERIFIED: secondary LibreOffice check failed: {exc}") from exc
            renderer_checks.append({"renderer": "LibreOffice", "pages": lo_pages})

        over_limit = any(check["pages"] > 20 for check in renderer_checks)
        if any(check["pages"] < 1 for check in renderer_checks) or (over_limit and not args.allow_over_limit_review):
            raise SystemExit(f"REVISE: at least one actual rendered page count is outside 1–20 ({renderer_checks}); compact exhibit layout already applied; body and exhibits unchanged")

        # If both renderers exist, return the Word export (the preferred Windows
        # rendering) while retaining both actual counts in the validation record.
        pdf_bytes = primary_pdf.read_bytes()
        docx_bytes = normalized.read_bytes()
        if sha(docx_bytes) != normalized_hash:
            raise SystemExit("UNVERIFIED: normalized DOCX bytes changed during PDF conversion")
        outputs = {}
        if wanted[0]:
            outputs[docx_out] = docx_bytes
        if wanted[1]:
            outputs[pdf_out] = pdf_bytes
        for path, data in outputs.items():
            if path.exists():
                raise SystemExit(f"Use a new output path; refusing overwrite: {path}")

        layout = {
            "schema_version": 1,
            "status": "layout_gate_over_limit_review_only" if over_limit else "layout_gate_pass_visual_review_required",
            "requested_format": args.format,
            "rendered_pages": primary_pages,
            "renderer_checks": renderer_checks,
            "word_verification": word_result,
            "input_draft_sha256": sha(args.draft.read_bytes()),
            "docx_output": docx_out.name if wanted[0] else None,
            "docx_sha256": sha(docx_bytes) if wanted[0] else None,
            "normalized_docx_sha256": sha(docx_bytes),
            "pdf_output": pdf_out.name if wanted[1] else None,
            "pdf_sha256": sha(pdf_bytes) if wanted[1] else None,
            "verification_pdf_sha256": sha(pdf_bytes),
            "layout_policy": layout_policy, "content_preservation": preservation,
            "visual_review_required": True,
            "content_review_required": True,
        }
        for path, data in outputs.items():
            path.write_bytes(data)
        layout_out.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(layout, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as exc:
        raise SystemExit(f"UNVERIFIED: {exc}") from exc

