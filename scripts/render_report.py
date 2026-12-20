#!/usr/bin/env python3
"""Render existing report Markdown to DOCX without rewriting its prose.

Requires python-docx in the selected local report environment. This script
does not install packages, call a language model or certify a page count.
Supported blocks: headings, paragraphs, fenced literal text, lists, blockquotes,
pipe tables, inline emphasis/code/links, and standalone local PNG/JPEG images.
Supply --image-root runs/RUN for figures/... links.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table_cells(line: str) -> list[str]:
    """Split a Markdown table row while respecting escaped pipes and code spans."""
    cells: list[str] = []
    current: list[str] = []
    code_ticks = 0
    index = 0
    while index < len(line):
        char = line[index]
        if char == "\\" and index + 1 < len(line):
            following = line[index + 1]
            current.append("|" if following == "|" else "\\" + following)
            index += 2
            continue
        if char == "`":
            end = index
            while end < len(line) and line[end] == "`":
                end += 1
            count = end - index
            if not code_ticks:
                code_ticks = count
            elif code_ticks == count:
                code_ticks = 0
            current.extend("`" * count)
            index = end
            continue
        if char == "|" and not code_ticks:
            cells.append("".join(current).strip())
            current.clear()
        else:
            current.append(char)
        index += 1
    cells.append("".join(current).strip())
    if line.lstrip().startswith("|") and cells and not cells[0]:
        cells.pop(0)
    if line.rstrip().endswith("|") and cells and not cells[-1]:
        cells.pop()
    return cells


def is_table_separator(line: str) -> bool:
    cells = table_cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def resolve_image(link: str, markdown: Path, image_root: Path) -> Path:
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", link) or link.startswith("//"):
        raise ValueError("Only local report images are supported")
    path = Path(link)
    if path.is_absolute():
        raise ValueError("Use relative image paths, not absolute machine-specific paths")
    resolved = (image_root / path).resolve()
    if not resolved.is_relative_to(image_root.resolve()):
        raise ValueError("Image path escapes --image-root")
    if resolved.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        raise ValueError("Convert structure figures to PNG/JPEG before rendering")
    if not resolved.is_file() or resolved.stat().st_size > 10 * 1024 * 1024:
        raise ValueError("Image is missing or exceeds 10 MiB")
    return resolved


def add_inline(paragraph, text: str) -> None:
    """Render common inline Markdown while preserving visible text verbatim."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.opc.constants import RELATIONSHIP_TYPE
    token_re = re.compile(
        r"(?P<escape>\\[\\`*_{}\[\]()#+\-.!|>])"
        r"|(?P<link>\[([^\]]+)\]\(((?:https?://|mailto:)[^\s)]+)\))"
        r"|(?P<code>`+)(.+?)(?P=code)"
        r"|(?P<strong>\*\*|__)(?=\S)(.+?\S)(?P=strong)"
        r"|(?P<strike>~~)(?=\S)(.+?\S)(?P=strike)"
        r"|(?P<italic>\*|_)(?=\S)(.+?\S)(?P=italic)"
        r"|(?P<url>https?://[^\s<>]+)"
    )
    cursor = 0
    for match in token_re.finditer(text):
        if match.start() > cursor:
            paragraph.add_run(text[cursor:match.start()])
        token = match.group(0)
        if match.group("escape"):
            paragraph.add_run(token[1:])
        elif match.group("link"):
            label, target = match.group(3), match.group(4)
            rel = paragraph.part.relate_to(target, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
            hyperlink = OxmlElement("w:hyperlink")
            hyperlink.set(qn("r:id"), rel)
            run = OxmlElement("w:r")
            props = OxmlElement("w:rPr")
            color = OxmlElement("w:color")
            color.set(qn("w:val"), "0563C1")
            props.append(color)
            run.append(props)
            node = OxmlElement("w:t")
            node.text = label
            run.append(node)
            hyperlink.append(run)
            paragraph._p.append(hyperlink)
        elif match.group("code"):
            run = paragraph.add_run(match.group(6))
            run.font.name = "Consolas"
        elif match.group("strong"):
            run = paragraph.add_run(match.group(8))
            run.bold = True
        elif match.group("strike"):
            run = paragraph.add_run(match.group(10))
            run.font.strike = True
        elif match.group("italic"):
            run = paragraph.add_run(match.group(12))
            run.italic = True
        else:
            paragraph.add_run(token)
        cursor = match.end()
    if cursor < len(text):
        paragraph.add_run(text[cursor:])


def render(markdown: Path, output: Path, image_root: Path | None = None,
           required_figures_path: Path | None = None) -> dict:
    if output.suffix.lower() != ".docx":
        raise ValueError("Output must have a .docx extension")
    repo_root = Path(__file__).resolve().parents[1]
    final_root = (repo_root / "report/final").resolve()
    if output.resolve().is_relative_to(final_root):
        raise ValueError("Direct writes to report/final are blocked; use scripts/finalize_report.py")
    if output.exists() or output.with_suffix(".render.json").exists():
        raise ValueError("Output or render record already exists; select a new filename")
    if markdown.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("Report Markdown exceeds 2 MiB")
    source = markdown.read_text(encoding="utf-8-sig")
    if re.search(r"</?(?:html|table|script|iframe|div)\b", source, re.I):
        raise ValueError("Unsupported Markdown block; refine the Skill prompt and regenerate without HTML")
    try:
        from docx import Document
        from docx.shared import Cm, Pt
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
    except ImportError as exc:
        raise ValueError("python-docx is not installed in the selected report environment.") from exc

    markdown = markdown.resolve()
    image_root = (image_root or markdown.parent).resolve()
    required_figures = []
    if required_figures_path is not None:
        required_path = required_figures_path.resolve()
        data = json.loads(required_path.read_text(encoding="utf-8-sig"))
        if data.get("schema_version") != 1 or not isinstance(data.get("figures"), list):
            raise ValueError("Required figure manifest has an unsupported schema")
        required_figures = data["figures"]
        ids = [item.get("id") for item in required_figures]
        if not ids or len(ids) != len(set(ids)):
            raise ValueError("Required figure IDs must be nonempty and unique")
        for item in required_figures:
            asset = resolve_image(item.get("path", ""), markdown, image_root)
            if sha256(asset) != item.get("sha256"):
                raise ValueError(f"Required figure hash mismatch: {item.get('id')}")
            if not item.get("insertion_heading") or not item.get("caption") or not item.get("alt_text"):
                raise ValueError(f"Required figure metadata is incomplete: {item.get('id')}")
    document = Document()
    section = document.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin = section.bottom_margin = Cm(2)
    section.left_margin = section.right_margin = Cm(2)
    for style_name in ("Normal", "Title", "Heading 1", "Heading 2", "Heading 3", "Caption"):
        style = document.styles[style_name]
        style.font.name = "Malgun Gothic"
        style.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Malgun Gothic")
        style.font.size = Pt(11)
    document.styles["Normal"].font.size = Pt(11)
    document.styles["Normal"].paragraph_format.space_after = Pt(6)
    document.styles["Normal"].paragraph_format.line_spacing = 1.15
    images = []
    image_hashes: set[str] = set()
    inserted_required: set[str] = set()

    def insert_required(anchor_paragraph, heading_text: str) -> None:
        matches = [item for item in required_figures
                   if item["insertion_heading"] == heading_text]
        ds_ids = {"ds_celecoxib", "ds_diketone", "ds_hydrazine"}
        ds_matches = [item for item in matches if item.get("id") in ds_ids]
        cursor = anchor_paragraph._p
        if ds_matches:
            if {item.get("id") for item in ds_matches} != ds_ids:
                raise ValueError("The three Discovery Studio figures must be present together for the comparison panel")
            panel = document.add_table(rows=1, cols=3)
            panel.autofit = False
            panel.style = "Table Grid"
            panel_width = Cm(16.5 / 3)
            for cell, item in zip(panel.rows[0].cells, ds_matches):
                path = resolve_image(item["path"], markdown, image_root)
                image_hash = sha256(path)
                if image_hash in image_hashes:
                    raise ValueError(f"Duplicate image content in required figure manifest: {item['id']}")
                image_hashes.add(image_hash)
                cell.width = panel_width
                paragraph = cell.paragraphs[0]
                paragraph.alignment = 1
                shape = paragraph.add_run().add_picture(str(path), width=Cm(float(item["max_width_cm"])))
                if shape.height > Cm(7.0):
                    ratio = Cm(7.0) / shape.height
                    shape.width, shape.height = round(shape.width * ratio), Cm(7.0)
                shape._inline.docPr.set("descr", f"{item['alt_text']};source-sha256:{item['sha256']}")
                shape._inline.docPr.set("title", item["id"])
                caption = cell.add_paragraph(style="Caption")
                caption.alignment = 1
                caption.add_run(item["caption"])
                images.append({"id": item["id"], "path": item["path"], "sha256": image_hash,
                               "caption": item["caption"], "insertion_heading": heading_text,
                               "source_path": item.get("source_path"),
                               "source_sha256": item.get("source_sha256"),
                               "layout": "three-column Discovery Studio panel"})
                inserted_required.add(item["id"])
            panel_row_pr = panel.rows[0]._tr.get_or_add_trPr()
            panel_row_pr.append(OxmlElement("w:cantSplit"))
            panel_header = OxmlElement("w:tblHeader")
            panel_header.set(qn("w:val"), "true")
            panel_row_pr.append(panel_header)
            cursor.addnext(panel._tbl)
            cursor = panel._tbl
            matches = [item for item in matches if item.get("id") not in ds_ids]
        for item in matches:
            path = resolve_image(item["path"], markdown, image_root)
            image_hash = sha256(path)
            if image_hash in image_hashes:
                raise ValueError(f"Duplicate image content in required figure manifest: {item['id']}")
            image_hashes.add(image_hash)
            figure_paragraph = document.add_paragraph()
            run = figure_paragraph.add_run()
            shape = run.add_picture(str(path), width=Cm(float(item["max_width_cm"])))
            max_height = Cm(13)
            if shape.height > max_height:
                ratio = max_height / shape.height
                shape.width, shape.height = round(shape.width * ratio), max_height
            shape._inline.docPr.set("descr", f"{item['alt_text']};source-sha256:{item['sha256']}")
            shape._inline.docPr.set("title", item["id"])
            figure_paragraph.alignment = 1
            figure_paragraph.paragraph_format.keep_with_next = True
            cursor.addnext(figure_paragraph._p)
            cursor = figure_paragraph._p
            caption = document.add_paragraph(style="Caption")
            caption.add_run(item["caption"])
            cursor.addnext(caption._p)
            cursor = caption._p
            images.append({"id": item["id"], "path": item["path"], "sha256": image_hash,
                           "caption": item["caption"], "insertion_heading": heading_text,
                           "source_path": item.get("source_path"),
                           "source_sha256": item.get("source_sha256")})
            inserted_required.add(item["id"])
    lines = source.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
            continue
        fence = re.fullmatch(r"(`{3,}|~{3,})[^\n]*", line)
        if fence:
            marker = fence.group(1)
            index += 1
            literal_lines = []
            while index < len(lines):
                if re.fullmatch(re.escape(marker[0]) + "{" + str(len(marker)) + ",}", lines[index].strip()):
                    break
                literal_lines.append(lines[index])
                index += 1
            if index == len(lines):
                raise ValueError("Unclosed Markdown code fence")
            paragraph = document.add_paragraph()
            literal_run = paragraph.add_run("\n".join(literal_lines))
            literal_run.font.name = "Consolas"
            index += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            paragraph = document.add_heading(level=min(len(heading.group(1)), 3))
            add_inline(paragraph, heading.group(2))
            insert_required(paragraph, heading.group(2))
            index += 1
            continue
        image = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line)
        if image:
            if required_figures_path is not None:
                raise ValueError("Manifest rendering inserts all figures automatically; remove manual image links")
            path = resolve_image(image.group(2), markdown, image_root)
            image_hash = sha256(path)
            if image_hash in image_hashes:
                raise ValueError("Duplicate figure bytes are not allowed; use the image once and refer to it in prose")
            image_hashes.add(image_hash)
            shape = document.add_picture(str(path), width=Cm(16))
            if shape.height > Cm(13):
                ratio = Cm(13) / shape.height
                shape.width, shape.height = round(shape.width * ratio), Cm(13)
            if image.group(1):
                document.add_paragraph(image.group(1), style="Caption")
            images.append({"path": image.group(2), "sha256": image_hash})
            index += 1
            continue
        if "![" in line:
            raise ValueError("Put every image on its own Markdown line")
        if index + 1 < len(lines) and "|" in line and is_table_separator(lines[index + 1]):
            headers = table_cells(line)
            if len(table_cells(lines[index + 1])) != len(headers):
                raise ValueError("Table header and separator column counts differ")
            if len(headers) > 6:
                raise ValueError("Split wide table into compact tables (maximum six columns)")
            table = document.add_table(rows=1, cols=len(headers))
            table.style = "Table Grid"
            header_pr = table.rows[0]._tr.get_or_add_trPr()
            header_pr.append(OxmlElement("w:tblHeader"))
            header_pr[-1].set(qn("w:val"), "true")
            header_pr.append(OxmlElement("w:cantSplit"))
            for cell, text in zip(table.rows[0].cells, headers):
                add_inline(cell.paragraphs[0], text)
            index += 2
            while index < len(lines) and "|" in lines[index] and lines[index].strip():
                cells = table_cells(lines[index])
                if len(cells) != len(headers):
                    raise ValueError("Table row column count differs from header")
                row = table.add_row()
                row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
                for cell, text in zip(row.cells, cells):
                    add_inline(cell.paragraphs[0], text)
                index += 1
            continue
        if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", line):
            index += 1
            continue
        unordered = re.match(r"^\s*([-*+])\s+(.*)$", lines[index])
        ordered = re.match(r"^\s*(\d+)[.)]\s+(.*)$", lines[index])
        quote = re.match(r"^\s*>\s?(.*)$", lines[index])
        if unordered:
            paragraph = document.add_paragraph(style="List Bullet")
            add_inline(paragraph, unordered.group(2))
            index += 1
            continue
        if ordered:
            paragraph = document.add_paragraph()
            add_inline(paragraph, f"{ordered.group(1)}. {ordered.group(2)}")
            index += 1
            continue
        if quote:
            paragraph = document.add_paragraph(style="Quote")
            add_inline(paragraph, quote.group(1))
            index += 1
            continue
        paragraph_lines = [(line, lines[index])]
        index += 1
        while index < len(lines) and lines[index].strip():
            following = lines[index].strip()
            if re.match(r"^(?:#{1,6}\s|!\[|[-*+]\s|\d+[.)]\s|>\s*|`{3,}|~{3,}|(?:-{3,}|\*{3,}|_{3,})$)", following):
                break
            if "|" in following and index + 1 < len(lines) and is_table_separator(lines[index + 1]):
                break
            paragraph_lines.append((following, lines[index]))
            index += 1
        paragraph = document.add_paragraph()
        for line_index, (visible, raw) in enumerate(paragraph_lines):
            hard_break = raw.endswith("  ") or raw.endswith("\\")
            if hard_break:
                visible = raw.rstrip()
                if raw.endswith("\\"):
                    visible = visible[:-1].rstrip()
            add_inline(paragraph, visible)
            if line_index < len(paragraph_lines) - 1:
                if hard_break:
                    paragraph.add_run().add_break()
                else:
                    paragraph.add_run(" ")

    missing = {item["id"] for item in required_figures} - inserted_required
    if missing:
        raise ValueError("Required figure insertion anchors are missing from Markdown: " + ", ".join(sorted(missing)))

    # Set direct run properties as well as styles so Markdown emphasis, links,
    # table cells, headings, and captions all retain the required 11 pt size.
    for paragraph in list(document.paragraphs) + [p for table in document.tables for row in table.rows for cell in row.cells for p in cell.paragraphs]:
        for run in paragraph.runs:
            run.font.size = Pt(11)
            if run.font.name != "Consolas":
                run.font.name = "Malgun Gothic"
                run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Malgun Gothic")

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(".docx.tmp")
    if temporary.exists():
        raise ValueError("A temporary output already exists; inspect it before retrying")
    try:
        document.save(str(temporary))
        temporary.replace(output)
    finally:
        if temporary.exists():
            temporary.unlink()
    metadata = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "rendered_page_count_unverified",
        "source_markdown": markdown.name, "source_sha256": sha256(markdown),
        "docx_file": output.name, "docx_sha256": sha256(output), "images": images,
        "prose_rewritten": False, "writer_identity_verified_by_renderer": False,
        "page_count_verified": False, "submission_ready": False,
        "required_figure_ids": sorted(inserted_required),
        "required_figures_inserted": len(inserted_required),
        "next_action": "Run the official finalizer render-draft phase, then visually inspect the exact rendered DOCX/PDF before approval.",
    }
    output.with_suffix(".render.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return metadata


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--markdown", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--image-root", type=Path, help="Resolve image paths under this run directory; default: Markdown's directory")
    parser.add_argument("--required-figures", type=Path, help="Hash-bound manifest; all figures are automatically inserted at exact headings")
    args = parser.parse_args(argv)
    try:
        metadata = render(args.markdown, args.output, args.image_root, args.required_figures)
        print(f"DOCX saved: {args.output}; {len(metadata['images'])} images. PDF page count still needs checking.")
        return 0
    except (OSError, ValueError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
