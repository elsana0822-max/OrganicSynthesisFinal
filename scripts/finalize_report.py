#!/usr/bin/env python3
"""Fail-closed official report release gate.

Drafts and review evidence stay in report/staging/<session-id>. Only this
command can publish into report/final, and only after current handoff,
content, layout, renderer, session-record, and byte-hash checks pass.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import secrets
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from current_report_handoff import select_latest_verified_handoff
from project import ROOT, ValidationError, read_json
from render_report import render
from review_mechanics import populate_review_mechanics

RUN_ID = "celecoxib-20261214-experiment01-askcos-local"
RUN = ROOT / "runs" / RUN_ID
STAGING = (ROOT / "report/staging").resolve()
FINAL = (ROOT / "report/final").resolve()


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_json(path: Path, value: dict) -> None:
    """Atomically persist deterministic draft bindings without fabricating review evidence."""
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temp, path)


def _invalidate_draft_approvals(review: dict) -> None:
    """Revoke approvals tied to earlier bytes; retain evidence and identity fields."""
    review["review_status"] = "PENDING"
    review["authorship_verified"] = False
    review["submission_ready"] = False
    for key in ("criteria", "numeric_checks", "semantic_checks", "required_figure_review"):
        rows = review.get(key)
        if isinstance(rows, list):
            for row in rows:
                if isinstance(row, dict):
                    row["status"] = "PENDING"
                    if "manually_verified" in row:
                        row["manually_verified"] = False
    visual = review.get("visual_review")
    if isinstance(visual, dict):
        visual["status"] = "PENDING"
        visual["all_pages_inspected"] = False


def synchronize_draft_bindings(review_path: Path, session_record_path: Path,
                               draft: Path) -> bool:
    """Bind current draft bytes; invalidate prior review if a previously bound draft changed.

    Returns True when a prior hash mismatch was detected. Hashes are mechanical
    metadata only: this function never creates authorship/session evidence or PASS states.
    """
    if not draft.is_file():
        raise ValidationError("Draft is missing")
    draft_path = draft.relative_to(ROOT).as_posix()
    draft_hash = sha(draft.read_bytes())
    records = []
    changed = False
    for path, is_review in ((review_path, True), (session_record_path, False)):
        if not path.is_file():
            raise ValidationError(f"Required draft record is missing: {path.name}")
        value = json.loads(path.read_text(encoding="utf-8-sig"))
        prior_hash = value.get("draft_sha256")
        prior_path = value.get("draft_path")
        mismatch = ((prior_hash is not None and prior_hash != draft_hash) or
                    (prior_path is not None and prior_path != draft_path))
        changed = changed or mismatch
        value["draft_path"] = draft_path
        value["draft_sha256"] = draft_hash
        records.append((path, value, is_review))
    if changed:
        for _, value, is_review in records:
            if is_review:
                _invalidate_draft_approvals(value)
    for path, value, _ in records:
        _write_json(path, value)
    if changed:
        raise ValidationError("Draft bytes changed since prior binding; hash updated and prior review approvals reset. Re-review the draft before rendering.")
    return False


def synchronize_mechanical_review(review_path: Path, draft: Path, bundle_path: Path,
                                   current_dir: Path) -> dict:
    """Refresh deterministic review metadata before pre-render validation.

    Human review states, author/session evidence, and PASS fields are preserved
    exactly; this only binds the actual draft text to verified current sources.
    """
    review = json.loads(review_path.read_text(encoding="utf-8-sig"))
    bundle = json.loads(bundle_path.read_text(encoding="utf-8-sig"))
    figures_path = current_dir / "required_figures.json"
    report_text = draft.read_text(encoding="utf-8-sig")
    try:
        updated = populate_review_mechanics(
            report_text, review, bundle, bundle_path, ROOT, figures_path,
            report_sha256=sha(draft.read_bytes()))
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        raise ValidationError(f"Cannot generate source-bound mechanical review fields: {exc}") from exc
    _write_json(review_path, updated)
    return updated


def failed_content_gate_count(session_dir: Path) -> int:
    """Count recorded content-gate failures in this staging session only."""
    renders = session_dir / "renders"
    if not renders.is_dir():
        return 0
    count = 0
    for result_path in renders.glob("*/content_gate.json"):
        try:
            result = json.loads(result_path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError, UnicodeError):
            continue
        if result.get("status") == "FAIL":
            count += 1
    return count


def within(path: Path, base: Path) -> bool:
    try:
        path.resolve().relative_to(base.resolve())
        return True
    except ValueError:
        return False


def session_id_for(path: Path) -> str:
    if not path.is_file() or not within(path, STAGING):
        raise ValidationError("Draft must be inside report/staging/<session-id>/")
    session_dir = path.resolve().parent
    if session_dir.parent != STAGING or not re.fullmatch(r"[A-Za-z0-9_-]{4,80}", session_dir.name):
        raise ValidationError("Draft must be directly under report/staging/<session-id>/")
    return session_dir.name


def validate_session_record(record_path: Path, draft: Path, session_id: str,
                            bundle: dict) -> dict:
    if not record_path.is_file() or record_path.parent.resolve() != draft.parent.resolve():
        raise ValidationError("session_record.json must be in the same staging session directory")
    record = json.loads(record_path.read_text(encoding="utf-8-sig"))
    if record.get("schema_version") != 1 or record.get("session_id") != session_id:
        raise ValidationError("Session record schema/session ID mismatch")
    identity = (record.get("harness"), record.get("provider_id"), record.get("model_id"))
    if any(not isinstance(value, str) or not value.strip() for value in identity):
        raise ValidationError("Record each authoring identity field or use the explicit value 'unverified'")
    harness_version = record.get("harness_version", record.get("opencode_version"))
    if not isinstance(harness_version, str) or not harness_version.strip():
        raise ValidationError("Record the actual harness version or an explicit 'unverified' value")
    # Model/runtime settings are provenance, not eligibility gates. Keep the
    # explicit observed/unverified value without guessing or blocking release.
    for key in ("reasoning_level", "context_window", "output_limit"):
        value = record.get(key)
        if value is None or value == "":
            raise ValidationError(f"Record {key} as observed or explicitly 'unverified'")
    for key in ("context_window", "output_limit"):
        value = record.get(key)
        if value != "unverified" and (not isinstance(value, int) or isinstance(value, bool) or value <= 0):
            raise ValidationError(f"{key} must be a positive observed integer or 'unverified'")
    if record.get("draft_path") != draft.relative_to(ROOT).as_posix() or record.get("draft_sha256") != sha(draft.read_bytes()):
        raise ValidationError("Session record does not bind the submitted draft bytes")
    source_files = record.get("evidence_files")
    if not isinstance(source_files, list) or not source_files:
        raise ValidationError("Session record must bind exported session/read/write evidence files")
    checked = {}
    evidence_kinds = set()
    for item in source_files:
        rel = item.get("path") if isinstance(item, dict) else None
        expected = item.get("sha256") if isinstance(item, dict) else None
        p = (ROOT / rel).resolve() if isinstance(rel, str) else None
        if p is None or not within(p, draft.parent) or not p.is_file() or sha(p.read_bytes()) != expected:
            raise ValidationError(f"Session evidence file missing or hash-mismatched: {rel}")
        checked[rel] = expected
        if isinstance(item.get("kind"), str):
            evidence_kinds.add(item["kind"])
    if not {"session_metadata", "skill_read_events", "report_write_event"}.issubset(evidence_kinds):
        raise ValidationError("Session evidence must bind metadata, Skill-read, and report-write event exports")
    reads = record.get("skill_reads")
    expected_instructions = {x["path"]: x["sha256"] for x in bundle.get("instructions", [])}
    if not isinstance(reads, list):
        raise ValidationError("Session record must list the Skill/reference files read")
    actual_reads = {x.get("path"): x.get("sha256") for x in reads if isinstance(x, dict)}
    if actual_reads != expected_instructions:
        raise ValidationError("Recorded Skill/reference reads do not exactly match the current bundle")
    if record.get("report_write_event") != "verified":
        raise ValidationError("Report write event is not recorded as verified")
    return record


def validate_review(review_path: Path, draft: Path, session_id: str,
                    session_record: dict) -> dict:
    if not review_path.is_file() or review_path.parent.resolve() != draft.parent.resolve():
        raise ValidationError("review.json must be in the same staging session directory")
    review = json.loads(review_path.read_text(encoding="utf-8-sig"))
    if review.get("schema_version") != 3:
        raise ValidationError("Review must use content-gate schema v3")
    if review.get("review_status") != "PASS" or review.get("authorship_verified") is not True:
        raise ValidationError("Review or actual author/session evidence is not verified")
    if review.get("session_id") != session_id:
        raise ValidationError("Review record belongs to another writing session")
    if review.get("observed_provider_id") != session_record["provider_id"] or review.get("observed_model_id") != session_record["model_id"]:
        raise ValidationError("Review model/provider differs from the bound session record")
    contract_path = review.get("draft_path")
    if contract_path != draft.relative_to(ROOT).as_posix() or review.get("draft_sha256") != sha(draft.read_bytes()):
        raise ValidationError("Review record points to a different draft")
    visual = review.get("visual_review", {})
    if visual.get("status") != "PASS" or visual.get("all_pages_inspected") is not True:
        raise ValidationError("Human visual review of every rendered page is required")
    return review


def validate_draft_review(review_path: Path, draft: Path, session_id: str,
                          session_record: dict) -> dict:
    """Validate author/content review before rendering; visual review stays pending."""
    if not review_path.is_file() or review_path.parent.resolve() != draft.parent.resolve():
        raise ValidationError("review.json must be next to the staged draft")
    review = json.loads(review_path.read_text(encoding="utf-8-sig"))
    if review.get("schema_version") != 3 or review.get("review_status") != "PASS":
        raise ValidationError("A completed content review (schema v3) is required before rendering")
    if review.get("authorship_verified") is not True or review.get("session_id") != session_id:
        raise ValidationError("Actual author/session review is not verified")
    if review.get("observed_provider_id") != session_record["provider_id"] or review.get("observed_model_id") != session_record["model_id"]:
        raise ValidationError("Review model/provider differs from the bound session record")
    if review.get("draft_path") != draft.relative_to(ROOT).as_posix() or review.get("draft_sha256") != sha(draft.read_bytes()):
        raise ValidationError("Content review does not bind the current draft bytes")
    visual = review.get("visual_review", {})
    if visual.get("status") == "PASS" or visual.get("all_pages_inspected") is True:
        raise ValidationError("Visual review cannot pass before the render-draft phase")
    selected = select_latest_verified_handoff(repo_root=ROOT)
    current = ROOT / selected["path"]
    expected_materials = {name: sha((current / name).read_bytes()) for name in
                          ("report_facts.json", "report_facts.md", "report_outline.md", "required_figures.json")}
    if review.get("current_authoring_materials") != expected_materials:
        raise ValidationError("Review is not bound to the current canonical report facts/figures")
    expected_ids = {item["id"] for item in read_json(current / "required_figures.json")["figures"]}
    figure_rows = review.get("required_figure_review")
    if not isinstance(figure_rows, list) or {x.get("id") for x in figure_rows if isinstance(x, dict)} != expected_ids:
        raise ValidationError("Content review must enumerate every current required figure ID")
    return review


def run_content_gate(docx: Path, review: Path, bundle: Path, output: Path) -> dict:
    proc = subprocess.run([sys.executable, str(ROOT / "scripts/report_content_gate.py"),
                           "--report", str(docx), "--review", str(review),
                           "--bundle", str(bundle), "--repo-root", str(ROOT), "--output", str(output)],
                          cwd=ROOT, capture_output=True, text=True, timeout=240, check=False)
    if not output.is_file():
        raise ValidationError(f"Content gate did not write a result (exit {proc.returncode}): {proc.stderr[-2000:]}")
    result = json.loads(output.read_text(encoding="utf-8"))
    if proc.returncode != 0 or result.get("status") != "PASS":
        groups = result.get("failure_groups", {})
        summary = []
        for category in ("report_content_or_completeness", "mechanical_record",
                         "source_or_system_integrity", "human_semantic_or_visual_review"):
            rows = groups.get(category, []) if isinstance(groups, dict) else []
            if rows:
                summary.append(f"{category} ({len(rows)}): " + " | ".join(rows[:4]))
        if not summary:
            summary = result.get("failures", [])[:12]
        raise ValidationError("Content gate failed: " + " ; ".join(summary))
    return result


def run_layout_gate(docx: Path, outbase: Path, file_format: str) -> dict:
    preview = file_format == "preview"
    cmd = [sys.executable, str(ROOT / "scripts/report_layout_gate.py"),
           str(docx), str(outbase), "--format", "both" if preview else file_format]
    if preview:
        cmd.extend(["--allow-docx-only", "--allow-over-limit-review"])
    proc = subprocess.run(cmd,
                          cwd=ROOT, capture_output=True, text=True, timeout=300, check=False)
    layout_path = outbase.with_suffix(".layout.json")
    if proc.returncode != 0 or not layout_path.is_file():
        raise ValidationError(f"Layout/render gate failed (exit {proc.returncode}): {(proc.stderr or proc.stdout)[-3000:]}")
    result = json.loads(layout_path.read_text(encoding="utf-8"))
    if result.get("content_preservation", {}).get("unchanged") is not True:
        raise ValidationError("Layout gate did not verify unchanged body, tables and figure payload")
    if preview and result.get("status") == "docx_only_preview_pages_unverified":
        if (result.get("rendered_pages") is not None or result.get("pdf_sha256") is not None
                or result.get("renderer_checks") or not result.get("pdf_unavailable_reason")):
            raise ValidationError("Invalid DOCX-only preview status")
        return result
    if preview and result.get("status") == "layout_gate_over_limit_review_only":
        counts = result.get("renderer_checks", [])
        if (not counts or any(type(x.get("pages")) is not int or x["pages"] < 1 for x in counts)
                or not any(x["pages"] > 20 for x in counts) or type(result.get("rendered_pages")) is not int
                or result["rendered_pages"] != counts[0]["pages"]):
            raise ValidationError("Invalid over-limit review status")
        return result
    if result.get("status") != "layout_gate_pass_visual_review_required":
        raise ValidationError("Layout gate did not pass")
    pages = result.get("rendered_pages")
    if not isinstance(pages, int) or not 1 <= pages <= 20:
        raise ValidationError("Actual rendered page count is missing or exceeds 20")
    if any(not isinstance(x.get("pages"), int) or x["pages"] > 20 for x in result.get("renderer_checks", [])):
        raise ValidationError("At least one renderer reports more than 20 pages")
    return result


def verify_docx_package(path: Path, required_figures_path: Path | None = None) -> dict:
    from docx import Document
    from docx.shared import Mm
    from docx.oxml.ns import qn
    document = Document(path)
    for section in document.sections:
        if abs(section.page_width - Mm(210)) > Mm(0.5) or abs(section.page_height - Mm(297)) > Mm(0.5):
            raise ValidationError("Released DOCX is not A4")
        for margin in (section.top_margin, section.bottom_margin, section.left_margin, section.right_margin):
            if abs(margin - Mm(20)) > Mm(0.5):
                raise ValidationError("Released DOCX margins are not 20 mm")
    paragraphs = list(document.paragraphs) + [p for t in document.tables for row in t.rows for cell in row.cells for p in cell.paragraphs]
    if not document.inline_shapes:
        raise ValidationError("DOCX has no embedded figure objects")
    for shape in document.inline_shapes:
        if not (0 < shape.width <= Mm(165) and 0 < shape.height <= Mm(105)):
            raise ValidationError("DOCX figure exceeds physical page bounds (165 x 105 mm)")
    for paragraph in paragraphs:
        for run in paragraph.runs:
            if run.font.size is not None and abs(run.font.size.pt - 11) > 0.01:
                raise ValidationError("Released DOCX contains a run that is not 11 pt")
    for table in document.tables:
        if len(table.columns) > 6:
            raise ValidationError("Released DOCX contains a table wider than six columns")
        for index, row in enumerate(table.rows):
            tr_pr = row._tr.trPr
            if tr_pr is None or tr_pr.find(qn("w:cantSplit")) is None:
                raise ValidationError("Released DOCX table row may split across pages")
            if index == 0 and tr_pr.find(qn("w:tblHeader")) is None:
                raise ValidationError("Released DOCX table header is not repeated")
    import zipfile
    with zipfile.ZipFile(path) as zf:
        media = [zf.read(name) for name in zf.namelist() if name.startswith("word/media/")]
    if len(media) != len({sha(item) for item in media}):
        raise ValidationError("DOCX contains byte-identical duplicate media")
    figures_checked = []
    if required_figures_path is not None:
        manifest = json.loads(required_figures_path.read_text(encoding="utf-8-sig"))
        expected = {item["id"]: item for item in manifest.get("figures", [])}
        if len(document.inline_shapes) != len(expected):
            raise ValidationError(f"Expected exactly {len(expected)} embedded figures, got {len(document.inline_shapes)}")
        observed = {}
        for shape in document.inline_shapes:
            docpr = shape._inline.docPr
            descr = docpr.get("descr", "")
            title = docpr.get("title", "")
            figure_id = title if title in expected else None
            if not figure_id:
                match = re.search(r"report-figure:([A-Za-z0-9_-]+)", descr)
                figure_id = match.group(1) if match else None
            if figure_id:
                observed.setdefault(figure_id, []).append(shape)
        for figure_id, item in expected.items():
            shapes = observed.get(figure_id, [])
            if len(shapes) != 1:
                raise ValidationError(f"Required figure {figure_id} must be embedded exactly once; found {len(shapes)}")
            shape = shapes[0]
            if shape.width > Mm(10 * float(item.get("max_width_cm", 16.5))) + Mm(0.1):
                raise ValidationError(f"Figure exceeds manifest width: {figure_id}")
            descr = shape._inline.docPr.get("descr", "")
            blip = shape._inline.graphic.graphicData.pic.blipFill.blip
            rel_id = blip.embed
            blob = document.part.related_parts[rel_id].blob
            if sha(blob) != item["sha256"]:
                raise ValidationError(f"Embedded media does not match required figure asset: {figure_id}")
            if item["caption"] not in "\n".join(p.text for p in paragraphs):
                raise ValidationError(f"Required figure caption is absent from DOCX body: {figure_id}")
            if f"source-sha256:{item['sha256']}" not in descr:
                raise ValidationError(f"DOCX figure source metadata mismatch: {figure_id}")
            figures_checked.append(figure_id)
        unexpected = set(observed) - set(expected)
        if unexpected:
            raise ValidationError("DOCX contains unmanifested report-figure IDs: " + ", ".join(sorted(unexpected)))
    return {"sections": len(document.sections), "tables": len(document.tables),
            "embedded_images": len(document.inline_shapes), "required_figures_checked": figures_checked,
            "a4_margin_11pt_checked": True}


def verify_rendered_pdf_figures(path: Path, required_count: int) -> dict:
    """Verify required DOCX artwork survived actual PDF rendering as image XObjects."""
    try:
        import pymupdf
    except ImportError as exc:
        raise ValidationError("PyMuPDF is required to verify rendered PDF image objects") from exc
    with pymupdf.open(path) as pdf:
        xrefs = {image[0] for page in pdf for image in page.get_images(full=True)}
        if len(xrefs) < required_count:
            raise ValidationError(f"Rendered PDF shows only {len(xrefs)} image objects; expected at least {required_count}")
        # XObjects alone may include unused image definitions. Check actual
        # placements as well, and reject images extending off the rendered page.
        visible = 0
        for number, page in enumerate(pdf, 1):
            bounds = page.rect
            for info in page.get_image_info():
                box = pymupdf.Rect(info["bbox"])
                if (box.is_empty or box.x0 < bounds.x0 - 2 or box.y0 < bounds.y0 - 2
                        or box.x1 > bounds.x1 + 2 or box.y1 > bounds.y1 + 2):
                    raise ValidationError(f"Rendered PDF image exceeds page bounds on page {number}")
                visible += 1
        if visible < required_count:
            raise ValidationError(f"Rendered PDF displays only {visible} image placements; expected at least {required_count}")
        return {"rendered_pdf_image_xrefs": len(xrefs), "required_count": required_count,
                "rendered_image_objects_verified": True, "visible_image_placements": visible,
                "image_page_bounds_checked": True}


def assemble_report(draft: Path, current: Path, out: Path) -> Path:
    from report_evidence_tables import assemble
    from report_prose_checks import check_author_prose
    from report_semantic_checks import analysis_review_findings
    facts_path = current / "report_facts.json"
    source = draft.read_text(encoding="utf-8-sig")
    facts = read_json(facts_path)
    findings = check_author_prose(source, facts, ROOT)
    errors = [item for item in findings if item["severity"] == "ERROR"]
    _write_json(out / "author_prose_check.json", {
        "status": "FAIL" if errors else "PASS_TARGETED_CHECKS_ONLY",
        "draft_sha256": sha(draft.read_bytes()), "facts_sha256": sha(facts_path.read_bytes()),
        "findings": findings, "analysis_review_findings": analysis_review_findings(source),
        "scientific_review_verified": False,
    })
    if errors:
        raise ValidationError(f"Author prose checks failed ({len(errors)}); see {out / 'author_prose_check.json'}")
    from report_fact_contract import fact_cards
    cards = fact_cards(facts, ROOT)
    assembled, tables, literals = assemble(source, facts, ROOT)
    path = out / "assembled.md"
    path.write_text(assembled, encoding="utf-8")
    _write_json(out / "automatic_evidence.json", {
        "schema_version": 1, "facts_sha256": sha(facts_path.read_bytes()),
        "author_draft_sha256": sha(draft.read_bytes()),
        "assembled_sha256": sha(path.read_bytes()), "tables": tables,
        "literal_evidence": literals, "fact_cards": cards,
    })
    return path


def preview_draft(draft: Path, run_layout=run_layout_gate) -> dict:
    """Create a layout-checked review copy using the same renderer, without
    impersonating a human reviewer or publishing a final release."""
    draft = draft.resolve()
    session_id_for(draft)
    preview_root = draft.parent / "previews"
    if preview_root.is_dir() and sum(1 for p in preview_root.iterdir() if p.is_dir()) >= 3:
        raise ValidationError("Three preview attempts already exist; preserve draft and diagnostics and stop.")
    source = draft.read_text(encoding="utf-8-sig")
    selected = select_latest_verified_handoff(repo_root=ROOT)
    current = ROOT / selected["path"]
    outline = (current / "report_outline.md").read_text(encoding="utf-8-sig")
    expected = re.findall(r"^##\s+(.+?)\s*$", outline, re.M)
    from report_evidence_tables import HEADINGS
    if expected != list(HEADINGS):
        raise ValidationError("Current outline does not match the automatic assembly contract")
    manifest = current / "required_figures.json"
    # Give the author a single focused duplication correction BEFORE consuming
    # any of the three rendering attempts. No absolute character-count gate; only the
    # actual page check decides length after this preflight.
    from report_budget import diagnose
    preflight_facts = read_json(current / "report_facts.json")
    budget = diagnose(source, preflight_facts, ROOT)
    from report_prose_checks import check_author_prose
    # Report known factual errors and duplicate/omission review topics in the
    # same pre-render correction, not a subsequent wasted render attempt.
    budget["author_findings"] = check_author_prose(source, preflight_facts, ROOT)
    budget_path = draft.parent / "prose_budget.json"
    first = draft.parent / "prose_budget_first.json"
    blocked = budget["substantial_over_budget"] and not first.exists()
    if blocked:
        _write_json(first, budget)
    # The second call may retain the same draft if all remaining content is
    # essential. Do not force arbitrary changes to satisfy a character quota.
    budget["status"] = "REVISE_DUPLICATION_FIRST" if blocked else "REVIEW_ONLY"
    _write_json(budget_path, budget)
    if blocked:
        raise ValidationError(f"REVISE_DUPLICATION_FIRST: see {budget_path}; review cross-section duplication and factual errors (no automatic deletion); preserve protected content, then build again (no render attempt consumed)")
    render_id = f"{sha(draft.read_bytes())[:12]}-{secrets.token_hex(4)}"
    out = draft.parent / "previews" / render_id
    out.mkdir(parents=True)
    # The unnormalized DOCX is an internal transient, never a report candidate.
    with tempfile.TemporaryDirectory(prefix="internal-layout-") as temporary:
        raw = Path(temporary) / "assembled.docx"
        assembled = assemble_report(draft, current, out)
        render(assembled, raw, current, manifest)
        shutil.copy2(raw.with_suffix(".render.json"), out / "internal-render.json")
        from report_content_gate import extract_report
        from report_semantic_checks import check_automatic_report, analysis_review_findings
        body, _, rows = extract_report(raw)
        facts = read_json(current / "report_facts.json")
        failures = check_automatic_report(body, rows, facts, ROOT)
        advisory = analysis_review_findings(source)
        content_check = {"status": "FAIL" if failures else "PASS_AUTOMATED_CONTENT_ONLY",
                         "failures": failures, "analysis_review_findings": advisory,
                         "author_prose_check_sha256": sha((out / "author_prose_check.json").read_bytes()),
                         "scientific_review_verified": False}
        (out / "preview_content.json").write_text(json.dumps(content_check, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if failures:
            raise ValidationError(f"Preview content checks failed ({len(failures)}); see {out / 'preview_content.json'}")
        docx = out / "review-copy.docx"
        layout = run_layout(raw, docx, "preview")
    pdf = docx.with_suffix(".pdf")
    partial = layout.get("status") == "docx_only_preview_pages_unverified"
    over_limit = layout.get("status") == "layout_gate_over_limit_review_only"
    if not docx.is_file() or sha(docx.read_bytes()) != layout.get("docx_sha256"):
        raise ValidationError("Preview DOCX hash does not match the exact normalized file")
    if partial:
        if pdf.exists() or layout.get("pdf_sha256") is not None or layout.get("rendered_pages") is not None:
            raise ValidationError("DOCX-only preview must not claim a PDF or verified pages")
    elif (layout.get("status") not in ("layout_gate_pass_visual_review_required", "layout_gate_over_limit_review_only")
          or not pdf.is_file() or sha(pdf.read_bytes()) != layout.get("pdf_sha256")):
        raise ValidationError("Preview PDF is missing, unverified or hash-mismatched")
    body, _, rows = extract_report(docx)
    failures = check_automatic_report(body, rows, facts, ROOT)
    if failures:
        raise ValidationError("Normalized DOCX changed automatic evidence: "+str(failures))
    checks = verify_docx_package(docx, manifest)
    pdf_checks = None if partial else verify_rendered_pdf_figures(pdf, len(read_json(manifest)["figures"]))
    if over_limit:
        # Rename only after all non-page checks pass. The document bytes and
        # rendered PDF are identical; over-limit outputs cannot look final.
        original_layout = docx.with_suffix(".layout.json")
        target = out / "OVER_LIMIT_NOT_FOR_SUBMISSION.docx"
        docx.rename(target)
        pdf.rename(target.with_suffix(".pdf"))
        docx, pdf = target, target.with_suffix(".pdf")
        layout["docx_output"], layout["pdf_output"] = docx.name, pdf.name
        _write_json(docx.with_suffix(".layout.json"), layout)
        original_layout.unlink()
    result = {
        "status": ("OVER_LIMIT_REVIEW_NOT_FINAL" if over_limit else
                   "DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED" if partial else "LAYOUT_CHECKED_PREVIEW_NOT_FINAL"),
        "docx_path": docx.relative_to(ROOT).as_posix(),
        "pdf_path": None if partial else pdf.relative_to(ROOT).as_posix(),
        "pdf_unavailable_reason": layout.get("pdf_unavailable_reason") if partial else None,
        "page_count_verified": not partial,
        "draft_path": draft.relative_to(ROOT).as_posix(),
        "draft_sha256": sha(draft.read_bytes()),
        "bundle_sha256": selected["bundle_sha256"],
        "pages": layout["rendered_pages"],
        "renderer_checks": layout["renderer_checks"],
        "layout_policy": layout.get("layout_policy"),
        "content_preservation": layout.get("content_preservation"),
        "docx_sha256": layout["docx_sha256"], "pdf_sha256": layout["pdf_sha256"],
        "docx_package_checks": checks, "pdf_figure_checks": pdf_checks,
        "automated_content_check": content_check["status"],
        "automatic_evidence_sha256": sha((out / "automatic_evidence.json").read_bytes()),
        "preview_content_sha256": sha((out / "preview_content.json").read_bytes()),
        "layout_record_sha256": sha(docx.with_suffix(".layout.json").read_bytes()),
        "author_prose_check_sha256": sha((out / "author_prose_check.json").read_bytes()),
        "analysis_review_findings": advisory,
        "scientific_review_verified": False, "human_visual_review_required": True,
        "publish_allowed": False,
    }
    (out / "preview_proof.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def verify_preview(docx: Path) -> dict:
    """Delivery-only verification. Never generates, edits or rerenders a report."""
    from docx import Document
    from report_content_gate import extract_report
    from report_evidence_tables import exhibits
    from report_semantic_checks import check_automatic_report
    from report_layout_gate import content_snapshot, pdf_pages

    docx = docx.resolve()
    if not docx.is_file() or docx.name not in ("review-copy.docx", "OVER_LIMIT_NOT_FOR_SUBMISSION.docx"):
        raise ValidationError("Deliver only the actual review-copy.docx path returned by preview-draft")
    out = docx.parent
    if out.parent.name != "previews" or out.parent.parent.parent != STAGING:
        raise ValidationError("Delivery requires an actual session preview path, not an independently created DOCX")
    proof_path = out / "preview_proof.json"
    if not proof_path.is_file():
        raise ValidationError("Missing preview_proof.json: preview-draft has not completed")
    proof = read_json(proof_path)
    selected = select_latest_verified_handoff(repo_root=ROOT)
    current = ROOT / selected["path"]
    if proof.get("bundle_sha256") != selected["bundle_sha256"]:
        raise ValidationError("Preview was not built from the active verified handoff")
    if proof.get("docx_path") != docx.relative_to(ROOT).as_posix() or proof.get("docx_sha256") != sha(docx.read_bytes()):
        raise ValidationError("Delivery DOCX path/hash differs from preview proof")
    draft = (ROOT / proof["draft_path"]).resolve()
    session_id_for(draft)
    if draft.parent != out.parent.parent or proof.get("draft_sha256") != sha(draft.read_bytes()):
        raise ValidationError("Delivery is not bound to the exact authored draft")
    for filename, key in (("automatic_evidence.json", "automatic_evidence_sha256"),
                          ("author_prose_check.json", "author_prose_check_sha256"),
                          ("preview_content.json", "preview_content_sha256"),
                          (docx.with_suffix(".layout.json").name, "layout_record_sha256")):
        path = out / filename
        if not path.is_file() or proof.get(key) != sha(path.read_bytes()):
            raise ValidationError("Missing or changed preview audit: " + filename)
    prose = read_json(out / "author_prose_check.json")
    content = read_json(out / "preview_content.json")
    layout = read_json(docx.with_suffix(".layout.json"))
    facts_path = current / "report_facts.json"
    if (prose.get("status") != "PASS_TARGETED_CHECKS_ONLY"
            or prose.get("draft_sha256") != proof["draft_sha256"]
            or prose.get("facts_sha256") != sha(facts_path.read_bytes())
            or content.get("status") != "PASS_AUTOMATED_CONTENT_ONLY"
            or content.get("failures")
            or layout.get("docx_sha256") != proof["docx_sha256"]):
        raise ValidationError("Delivery requires successful, bound prose/content/layout checks")
    manifest = current / "required_figures.json"
    facts = read_json(facts_path)
    checks = verify_docx_package(docx, manifest)
    document = Document(docx)
    _, tables, _ = exhibits(facts, ROOT)
    from report_fact_contract import fact_cards
    cards = fact_cards(facts, ROOT)
    if read_json(out / "automatic_evidence.json").get("fact_cards") != cards:
        raise ValidationError("Delivery fact-card record missing or changed")
    # The image panel is the only non-data table, and all three cells
    # contain actual pictures. Every data table must match in order.
    actual = [[[c.text for c in row.cells] for row in t.rows] for t in document.tables
              if not (len(t.rows) == 1 and len(t.columns) == 3
                      and all(c._tc.xpath(".//wp:inline") for c in t.rows[0].cells))]
    if actual != [t["rows"] for t in tables] or len(document.tables) != len(tables) + 1:
        raise ValidationError("Delivery DOCX data tables are missing, changed or not in source order")
    body, _, rows = extract_report(docx)
    failures = check_automatic_report(body, rows, facts, ROOT)
    if failures:
        raise ValidationError("Delivery DOCX evidence check failed: " + str(failures))
    preservation = layout.get("content_preservation", {})
    if preservation != proof.get("content_preservation") or preservation != {**content_snapshot(document), "unchanged": True}:
        raise ValidationError("Delivery DOCX does not preserve the verified layout payload")
    pdf = docx.with_suffix(".pdf")
    over_limit = proof.get("status") == "OVER_LIMIT_REVIEW_NOT_FINAL"
    if over_limit != (docx.name == "OVER_LIMIT_NOT_FOR_SUBMISSION.docx"):
        raise ValidationError("Preview filename and page-limit status disagree")
    if proof.get("status") == "DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED":
        if (layout.get("status") != "docx_only_preview_pages_unverified"
                or pdf.exists() or proof.get("pdf_path") is not None
                or proof.get("pdf_sha256") is not None or proof.get("pages") is not None
                or proof.get("page_count_verified") is not False
                or not proof.get("pdf_unavailable_reason")):
            raise ValidationError("Invalid DOCX-only delivery status")
    elif proof.get("status") == "LAYOUT_CHECKED_PREVIEW_NOT_FINAL":
        if (layout.get("status") != "layout_gate_pass_visual_review_required"
                or not pdf.is_file() or proof.get("pdf_path") != pdf.relative_to(ROOT).as_posix()
                or proof.get("pdf_sha256") != sha(pdf.read_bytes())
                or proof["pdf_sha256"] != layout.get("pdf_sha256")
                or proof.get("page_count_verified") is not True
                or not 1 <= pdf_pages(pdf) == proof.get("pages") == layout.get("rendered_pages") <= 20):
            raise ValidationError("Delivery PDF is absent, changed or outside the page limit")
        verify_rendered_pdf_figures(pdf, len(read_json(manifest)["figures"]))
    elif over_limit:
        counts = layout.get("renderer_checks", [])
        if (layout.get("status") != "layout_gate_over_limit_review_only"
                or layout.get("docx_output") != docx.name or layout.get("pdf_output") != pdf.name
                or not counts or counts != proof.get("renderer_checks")
                or any(type(row.get("pages")) is not int or row["pages"] < 1 for row in counts)
                or not any(row["pages"] > 20 for row in counts)
                or not pdf.is_file() or proof.get("pdf_path") != pdf.relative_to(ROOT).as_posix()
                or proof.get("pdf_sha256") != sha(pdf.read_bytes())
                or proof["pdf_sha256"] != layout.get("pdf_sha256")
                or proof.get("page_count_verified") is not True
                or not 1 <= pdf_pages(pdf) == proof.get("pages") == layout.get("rendered_pages") == counts[0]["pages"]):
            raise ValidationError("Invalid or unverified over-limit review assets")
        from report_layout_gate import assert_no_blank_pages
        assert_no_blank_pages(pdf)
        verify_rendered_pdf_figures(pdf, len(read_json(manifest)["figures"]))
    else:
        raise ValidationError("Preview status does not permit delivery")
    result = {"status": "OVER_LIMIT_REVIEW_ONLY" if over_limit else "PASS_DELIVERY_ASSETS_ONLY", "preview_status": proof["status"],
              "docx_path": proof["docx_path"], "docx_sha256": proof["docx_sha256"],
              "pdf_path": proof.get("pdf_path"), "pdf_sha256": proof.get("pdf_sha256"),
              "data_tables": len(tables), "embedded_images": checks["embedded_images"],
              "source_fact_cards": len(cards), "source_fact_cards_verified": True,
              "pages": proof.get("pages"), "page_count_verified": proof.get("page_count_verified"),
              "renderer_checks": proof.get("renderer_checks"),
              "page_limit_met": False if over_limit else (True if proof.get("page_count_verified") else None),
              "pdf_unavailable_reason": proof.get("pdf_unavailable_reason"),
              "preview_proof_sha256": sha(proof_path.read_bytes()),
              "human_visual_review_required": True, "scientific_review_verified": False,
              "publish_allowed": False}
    _write_json(out / "delivery_audit.json", result)
    return result


def render_draft(draft: Path, review_path: Path, session_record_path: Path,
                 run_layout=run_layout_gate, run_content=run_content_gate) -> dict:
    draft, review_path, session_record_path = (p.resolve() for p in (draft, review_path, session_record_path))
    session_id = session_id_for(draft)
    if failed_content_gate_count(draft.parent) >= 2:
        raise ValidationError("Two content-gate attempts have already failed in this session; preserve the draft and diagnostics and stop.")
    if not draft.read_text(encoding="utf-8-sig").strip():
        raise ValidationError("Draft Markdown is empty")
    synchronize_draft_bindings(review_path, session_record_path, draft)
    selected = select_latest_verified_handoff(repo_root=ROOT)
    current = ROOT / selected["path"]
    handoff_manifest_path = current / "handoff_manifest.json"
    handoff_manifest = read_json(handoff_manifest_path)
    bundle_path = current / "report_bundle.json"
    bundle = read_json(bundle_path)
    synchronize_mechanical_review(review_path, draft, bundle_path, current)
    session_record = validate_session_record(session_record_path, draft, session_id, bundle)
    review = validate_draft_review(review_path, draft, session_id, session_record)
    session_dir = draft.parent
    current_figures = current / "required_figures.json"
    if not current_figures.is_file():
        raise ValidationError("Current required figure manifest is missing; no fallback is allowed")
    render_root = session_dir / "renders"
    render_root.mkdir(exist_ok=True)
    render_id = f"{sha(draft.read_bytes())[:12]}-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{secrets.token_hex(3)}"
    render_dir = render_root / render_id
    render_dir.mkdir()
    generated_docx = render_dir / "model-authored.docx"
    assembled = assemble_report(draft, current, render_dir)
    render(assembled, generated_docx, current, current_figures)
    normalized_base = render_dir / "verified-output.docx"
    layout = run_layout(generated_docx, normalized_base, "both")
    if layout.get("status") != "layout_gate_pass_visual_review_required":
        raise ValidationError("Layout gate status is not PASS")
    pages = layout.get("rendered_pages")
    if not isinstance(pages, int) or not 1 <= pages <= 20:
        raise ValidationError("Actual rendered pages are missing or exceeds 20-page limit")
    if any(not isinstance(row.get("pages"), int) or not 1 <= row["pages"] <= 20
           for row in layout.get("renderer_checks", [])):
        raise ValidationError("A renderer reports page count outside 1–20")
    normalized_docx = normalized_base
    generated_pdf = normalized_base.with_suffix(".pdf")
    if not normalized_docx.is_file() or not generated_pdf.is_file():
        raise ValidationError("Both verified DOCX and PDF must exist before official review")
    if sha(normalized_docx.read_bytes()) != layout.get("docx_sha256") or sha(generated_pdf.read_bytes()) != layout.get("pdf_sha256"):
        raise ValidationError("Layout gate output hashes do not match the rendered files")
    docx_checks = verify_docx_package(normalized_docx, current_figures)
    pdf_figure_checks = verify_rendered_pdf_figures(generated_pdf,
        len(read_json(current_figures).get("figures", [])))
    content_subject = normalized_docx
    content_result_path = render_dir / "content_gate.json"
    content = run_content(content_subject, review_path, bundle_path, content_result_path)
    if content.get("status") != "PASS" or content.get("report_sha256") != sha(normalized_docx.read_bytes()):
        raise ValidationError("Content gate failed on the exact normalized DOCX")
    proof = {
        "schema_version": 1,
        "status": "AWAITING_HUMAN_VISUAL_REVIEW",
        "author_identity": {key: session_record[key] for key in ("harness", "provider_id", "model_id")},
        "session_id": session_id, "render_id": render_id,
        "draft_path": draft.relative_to(ROOT).as_posix(), "draft_sha256": sha(draft.read_bytes()),
        "docx_path": normalized_docx.relative_to(ROOT).as_posix(), "docx_sha256": sha(normalized_docx.read_bytes()),
        "pdf_path": generated_pdf.relative_to(ROOT).as_posix(), "pdf_sha256": sha(generated_pdf.read_bytes()),
        "bundle_sha256": selected["bundle_sha256"], "handoff_manifest_sha256": selected["manifest_sha256"],
        "review_sha256": sha(review_path.read_bytes()), "session_record_sha256": sha(session_record_path.read_bytes()),
        "content_gate_path": content_result_path.relative_to(ROOT).as_posix(),
        "content_gate_sha256": sha(content_result_path.read_bytes()),
        "layout": layout, "docx_package_checks": docx_checks,
        "pdf_figure_checks": pdf_figure_checks,
        "visual_review_template": "visual_review.template.json",
        "note": "This is a staged render, not an approved final. Quality approval is model-independent; course submission eligibility is a separate instructor requirement. A human must inspect the exact DOCX/PDF and fill a hash-bound visual review.",
    }
    proof_path = render_dir / "render_proof.json"
    proof_path.write_text(json.dumps(proof, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (render_dir / "visual_review.template.json").write_text(json.dumps({
        "schema_version": 1, "status": "PENDING", "reviewer_id": None,
        "all_pages_inspected": False, "clipping_checked": False,
        "captions_and_figure_content_checked": False,
        "render_proof_sha256": sha(proof_path.read_bytes()),
        "docx_sha256": proof["docx_sha256"], "pdf_sha256": proof["pdf_sha256"],
        "pages": layout["rendered_pages"], "notes": None,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"status": proof["status"], "render_dir": render_dir.relative_to(ROOT).as_posix(),
            "docx_sha256": proof["docx_sha256"], "pdf_sha256": proof["pdf_sha256"],
            "pages": layout["rendered_pages"], "embedded_images": docx_checks["embedded_images"],
            "human_visual_review_required": True, "publish_allowed": False}


def approve_render(render_dir: Path, review_path: Path, session_record_path: Path,
                   visual_review_path: Path, run_content=run_content_gate) -> dict:
    render_dir, review_path, session_record_path, visual_review_path = (
        p.resolve() for p in (render_dir, review_path, session_record_path, visual_review_path))
    if not within(render_dir, STAGING) or render_dir.name == "renders":
        raise ValidationError("Render directory must be a specific staging/renders/<render-id> directory")
    proof_path = render_dir / "render_proof.json"
    if not proof_path.is_file():
        raise ValidationError("Render proof is missing")
    proof = json.loads(proof_path.read_text(encoding="utf-8-sig"))
    if proof.get("status") != "AWAITING_HUMAN_VISUAL_REVIEW":
        raise ValidationError("Render proof is not awaiting review")
    if proof.get("render_id") != render_dir.name:
        raise ValidationError("Render directory name does not match its proof")
    draft = (ROOT / proof["draft_path"]).resolve()
    synchronize_draft_bindings(review_path, session_record_path, draft)
    session_id = session_id_for(draft)
    if render_dir.parent.parent.resolve() != draft.parent.resolve():
        raise ValidationError("Render directory belongs to another staging session")
    selected = select_latest_verified_handoff(repo_root=ROOT)
    if selected["bundle_sha256"] != proof.get("bundle_sha256") or selected["manifest_sha256"] != proof.get("handoff_manifest_sha256"):
        raise ValidationError("Current Skill/bundle changed after render; rerender from current sources")
    current = ROOT / selected["path"]
    bundle_path = current / "report_bundle.json"
    handoff_manifest_path = current / "handoff_manifest.json"
    bundle = read_json(bundle_path)
    record = validate_session_record(session_record_path, draft, session_id, bundle)
    review = validate_draft_review(review_path, draft, session_id, record)
    if sha(review_path.read_bytes()) != proof.get("review_sha256"):
        raise ValidationError("Content review changed after the rendered content gate; rerender and review again")
    visual = json.loads(visual_review_path.read_text(encoding="utf-8-sig"))
    if visual.get("schema_version") != 1 or visual.get("status") != "PASS":
        raise ValidationError("Human visual review has not passed")
    if visual.get("all_pages_inspected") is not True or visual.get("clipping_checked") is not True or visual.get("captions_and_figure_content_checked") is not True:
        raise ValidationError("Human visual review must cover every page, clipping, captions, and figure content")
    if visual.get("reviewer_id") is None or not str(visual["reviewer_id"]).strip():
        raise ValidationError("Reviewer identity is required")
    if visual.get("render_proof_sha256") != sha(proof_path.read_bytes()):
        raise ValidationError("Visual review is not bound to this render proof")
    docx_path, pdf_path = ROOT / proof["docx_path"], ROOT / proof["pdf_path"]
    if not docx_path.is_file() or not pdf_path.is_file():
        raise ValidationError("Rendered DOCX/PDF is missing")
    if sha(docx_path.read_bytes()) != proof["docx_sha256"] or sha(pdf_path.read_bytes()) != proof["pdf_sha256"]:
        raise ValidationError("Rendered output changed after review")
    if visual.get("docx_sha256") != proof["docx_sha256"] or visual.get("pdf_sha256") != proof["pdf_sha256"]:
        raise ValidationError("Visual review hashes do not match rendered outputs")
    layout = proof["layout"]
    pages = layout.get("rendered_pages")
    if not isinstance(pages, int) or pages < 1 or pages > 20:
        raise ValidationError("Actual rendered page count is not within the 20-page limit")
    if visual.get("pages") != pages:
        raise ValidationError("Visual review page count differs from the actual rendered page count")
    if any(not isinstance(x.get("pages"), int) or x["pages"] > 20 for x in layout.get("renderer_checks", [])):
        raise ValidationError("At least one active renderer exceeds 20 pages")
    figure_manifest = current / "required_figures.json"
    package_checks = verify_docx_package(docx_path, figure_manifest)
    pdf_figure_checks = verify_rendered_pdf_figures(pdf_path, len(read_json(figure_manifest).get("figures", [])))
    content_result_path = render_dir / "content_gate_approved.json"
    content = run_content(docx_path, review_path, bundle_path, content_result_path)
    if content.get("status") != "PASS" or content.get("report_sha256") != sha(docx_path.read_bytes()):
        raise ValidationError("Final content gate failed on the exact reviewed DOCX")
    layout_record = render_dir / "layout_gate.json"
    layout_record.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    release_hash = hashlib.sha256((proof["docx_sha256"] + proof["pdf_sha256"] + selected["bundle_sha256"]).encode()).hexdigest()[:16]
    FINAL.mkdir(parents=True, exist_ok=True)
    release = FINAL / release_hash
    if release.exists():
        raise ValidationError(f"Release path already exists; refusing overwrite: {release}")
    temp_release = Path(tempfile.mkdtemp(prefix=f".publish-{release_hash}-", dir=FINAL))
    try:
        published = {}
        for source, name in ((docx_path, "celecoxib_report.docx"), (pdf_path, "celecoxib_report.pdf")):
            shutil.copy2(source, temp_release / name)
            published[name] = sha((temp_release / name).read_bytes())
        # Only concise verification records and provenance accompany the final file.
        shutil.copy2(content_result_path, temp_release / "content_gate.json")
        shutil.copy2(proof_path, temp_release / "render_proof.json")
        shutil.copy2(visual_review_path, temp_release / "visual_review.json")
        shutil.copy2(layout_record, temp_release / "layout_gate.json")
        manifest = {
            "schema_version": 1, "status": "OFFICIAL_RELEASE_APPROVED",
            "quality_approval": "PASS",
            "course_submission_eligibility": "NOT_ASSESSED_BY_QUALITY_GATE",
            "release_id": release_hash, "session_id": session_id,
            "current_handoff_path": selected["path"],
            "current_handoff_manifest_sha256": sha(handoff_manifest_path.read_bytes()),
            "report_bundle_sha256": selected["bundle_sha256"],
            "request_prompt_sha256": selected["request_prompt_sha256"],
            "draft_sha256": sha(draft.read_bytes()),
            "review_sha256": sha(review_path.read_bytes()),
            "visual_review_sha256": sha(visual_review_path.read_bytes()),
            "session_record_sha256": sha(session_record_path.read_bytes()),
            "content_gate_sha256": sha(content_result_path.read_bytes()),
            "layout_gate_sha256": sha(layout_record.read_bytes()),
            "actual_rendered_pages": layout["rendered_pages"],
            "renderer_checks": layout["renderer_checks"],
            "docx_package_checks": package_checks,
            "pdf_figure_checks": pdf_figure_checks,
            "published_files": published,
            "authorship_status": "session evidence recorded; underlying harness export remains subject to source inspection",
            "authoring_session": {key: record[key] for key in (
                "harness", "provider_id", "model_id", "harness_version",
                "reasoning_level", "context_window", "output_limit")},
            "model_called_by_finalizer": False,
        }
        (temp_release / "release_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for name, expected in published.items():
            if sha((temp_release / name).read_bytes()) != expected:
                raise ValidationError(f"Release copy hash mismatch: {name}")
        os.replace(temp_release, release)
    except Exception:
        if temp_release.exists():
            shutil.rmtree(temp_release)
        raise
    return {"status": "OFFICIAL_RELEASE_APPROVED", "path": release.relative_to(ROOT).as_posix(),
            "pages": layout["rendered_pages"], "published_files": published,
            "bundle_sha256": selected["bundle_sha256"]}


def finalize(*args, **kwargs) -> dict:
    raise ValidationError("Single-phase finalize is disabled. Use render-draft, inspect the exact render, then approve-render.")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify-current", help="Verify only current handoff; no fallback")
    sub.add_parser("fact-cards", help="Read current source-bound facts and section interpretation tasks before writing")
    preview_cmd = sub.add_parser("preview-draft", help="Build DOCX review copy and PDF when renderable; no publication")
    preview_cmd.add_argument("--draft", type=Path, required=True)
    delivery_cmd = sub.add_parser("verify-preview", help="Verify exact preview output and assets before delivery, without rerendering")
    delivery_cmd.add_argument("--docx", type=Path, required=True)
    draft_cmd = sub.add_parser("render-draft", help="Render a reviewed draft to versioned staging; never publishes")
    draft_cmd.add_argument("--draft", type=Path, required=True)
    draft_cmd.add_argument("--review", type=Path)
    draft_cmd.add_argument("--session-record", type=Path)
    approve_cmd = sub.add_parser("approve-render", help="Publish only a hash-bound render after human page review")
    approve_cmd.add_argument("--render-dir", type=Path, required=True)
    approve_cmd.add_argument("--review", type=Path)
    approve_cmd.add_argument("--session-record", type=Path)
    approve_cmd.add_argument("--visual-review", type=Path)
    cmd = sub.add_parser("finalize", help="Disabled single-phase release; use render-draft then approve-render")
    cmd.add_argument("--draft", type=Path, required=True)
    cmd.add_argument("--review", type=Path, required=True)
    cmd.add_argument("--session-record", type=Path, required=True)
    cmd.add_argument("--format", choices=("both", "docx", "pdf"), default="both")
    args = parser.parse_args(argv)
    try:
        if args.command == "verify-current":
            result = select_latest_verified_handoff()
        elif args.command == "fact-cards":
            from report_fact_contract import render_cards
            selected = select_latest_verified_handoff()
            result = render_cards(read_json(ROOT / selected["path"] / "report_facts.json"), ROOT)
        elif args.command == "preview-draft":
            result = preview_draft(args.draft)
        elif args.command == "verify-preview":
            result = verify_preview(args.docx)
        elif args.command == "render-draft":
            result = render_draft(args.draft,
                                  args.review or args.draft.parent / "review.json",
                                  args.session_record or args.draft.parent / "session_record.json")
        elif args.command == "approve-render":
            session_dir = args.render_dir.parent.parent
            result = approve_render(args.render_dir,
                                    args.review or session_dir / "review.json",
                                    args.session_record or session_dir / "session_record.json",
                                    args.visual_review or args.render_dir / "visual_review.json")
        else:
            result = finalize(args.draft, args.review, args.session_record, args.format)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, UnicodeError, KeyError, TypeError, ValueError,
            subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

