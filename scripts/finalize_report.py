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
import subprocess
import sys
import tempfile
from pathlib import Path

from current_report_handoff import select_latest_verified_handoff
from project import ROOT, ValidationError, read_json
from render_report import render

RUN_ID = "celecoxib-20261214-experiment01-askcos-local"
RUN = ROOT / "runs" / RUN_ID
STAGING = (ROOT / "report/staging").resolve()
FINAL = (ROOT / "report/final").resolve()


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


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
    if record.get("harness") != "opencode" or record.get("provider_id") != "upstage" or record.get("model_id") != "solar-pro4":
        raise ValidationError("Verified session must record the actual OpenCode Upstage Solar Pro 4 identity")
    if not isinstance(record.get("opencode_version"), str) or not record["opencode_version"].strip():
        raise ValidationError("Actual OpenCode version is required")
    if not isinstance(record.get("reasoning_level"), str) or not record["reasoning_level"].strip():
        raise ValidationError("Actual reasoning setting must be recorded; do not substitute a recommendation")
    for key in ("context_window", "output_limit"):
        if not isinstance(record.get(key), int) or isinstance(record.get(key), bool) or record[key] <= 0:
            raise ValidationError(f"Actual {key} must be recorded as a positive integer")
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
        raise ValidationError("Review or actual Solar authorship is not verified")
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
    if review.get("submission_ready") is not True:
        raise ValidationError("Review record has not marked submission_ready")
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
        raise ValidationError("Content gate failed: " + "; ".join(result.get("failures", [])[:12]))
    return result


def run_layout_gate(docx: Path, outbase: Path, file_format: str) -> dict:
    proc = subprocess.run([sys.executable, str(ROOT / "scripts/report_layout_gate.py"),
                           str(docx), str(outbase), "--format", file_format],
                          cwd=ROOT, capture_output=True, text=True, timeout=300, check=False)
    layout_path = outbase.with_suffix(".layout.json")
    if proc.returncode != 0 or not layout_path.is_file():
        raise ValidationError(f"Layout/render gate failed (exit {proc.returncode}): {(proc.stderr or proc.stdout)[-3000:]}")
    result = json.loads(layout_path.read_text(encoding="utf-8"))
    if result.get("status") != "layout_gate_pass_visual_review_required":
        raise ValidationError("Layout gate did not pass")
    pages = result.get("rendered_pages")
    if not isinstance(pages, int) or not 1 <= pages <= 20:
        raise ValidationError("Actual rendered page count is missing or exceeds 20")
    if any(not isinstance(x.get("pages"), int) or x["pages"] > 20 for x in result.get("renderer_checks", [])):
        raise ValidationError("At least one renderer reports more than 20 pages")
    return result


def verify_docx_package(path: Path) -> dict:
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
        raise ValidationError("Released DOCX has no embedded chemical structure figure")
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
        raise ValidationError("Released DOCX contains byte-identical duplicate media")
    return {"sections": len(document.sections), "tables": len(document.tables),
            "embedded_images": len(document.inline_shapes), "a4_margin_11pt_checked": True}


def finalize(draft: Path, review_path: Path, session_record_path: Path,
             file_format: str = "both", run_layout=run_layout_gate,
             run_content=run_content_gate) -> dict:
    draft, review_path, session_record_path = (p.resolve() for p in (draft, review_path, session_record_path))
    session_id = session_id_for(draft)
    if not draft.read_text(encoding="utf-8-sig").strip():
        raise ValidationError("Draft Markdown is empty")
    selected = select_latest_verified_handoff(repo_root=ROOT)
    current = ROOT / selected["path"]
    handoff_manifest_path = current / "handoff_manifest.json"
    handoff_manifest = read_json(handoff_manifest_path)
    bundle_path = current / "report_bundle.json"
    bundle = read_json(bundle_path)
    session_record = validate_session_record(session_record_path, draft, session_id, bundle)
    validate_review(review_path, draft, session_id, session_record)

    session_dir = draft.parent
    generated_docx = session_dir / "solar-authored.docx"
    render(draft, generated_docx, RUN)
    normalized_base = session_dir / "verified-output.docx"
    # Always create and inspect the same normalized DOCX/PDF pair. The caller
    # may publish one format, but no requested format gets a weaker check.
    layout = run_layout(generated_docx, normalized_base, "both")
    if layout.get("status") != "layout_gate_pass_visual_review_required":
        raise ValidationError("Layout gate status is not PASS")
    pages = layout.get("rendered_pages")
    if not isinstance(pages, int) or not 1 <= pages <= 20:
        raise ValidationError("Actual rendered pages are missing or exceed 20")
    if any(not isinstance(row.get("pages"), int) or not 1 <= row["pages"] <= 20
           for row in layout.get("renderer_checks", [])):
        raise ValidationError("A renderer reports page count outside 1–20")
    normalized_docx = normalized_base
    generated_pdf = normalized_base.with_suffix(".pdf")
    if not normalized_docx.is_file() or not generated_pdf.is_file():
        raise ValidationError("Both verified DOCX and PDF must exist before official review")
    if sha(normalized_docx.read_bytes()) != layout.get("docx_sha256") or sha(generated_pdf.read_bytes()) != layout.get("pdf_sha256"):
        raise ValidationError("Layout gate output hashes do not match the rendered files")
    docx_checks = verify_docx_package(normalized_docx)
    content_subject = normalized_docx
    content_result_path = session_dir / "content_gate.json"
    content = run_content(content_subject, review_path, bundle_path, content_result_path)
    if content.get("status") != "PASS" or content.get("report_sha256") != sha(normalized_docx.read_bytes()):
        raise ValidationError("Content gate does not PASS on the exact normalized DOCX")
    docx_bytes = normalized_docx.read_bytes() if file_format in {"both", "docx"} else None
    pdf_bytes = generated_pdf.read_bytes() if file_format in {"both", "pdf"} else None
    layout_record = session_dir / "layout_gate.json"
    layout_record.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    release_hash = hashlib.sha256((sha(docx_bytes or b"") + sha(pdf_bytes or b"") + selected["bundle_sha256"]).encode()).hexdigest()[:16]
    FINAL.mkdir(parents=True, exist_ok=True)
    release = FINAL / release_hash
    if release.exists():
        raise ValidationError(f"Release path already exists; refusing overwrite: {release}")
    temp_release = Path(tempfile.mkdtemp(prefix=f".publish-{release_hash}-", dir=FINAL))
    try:
        published = {}
        if docx_bytes is not None:
            target = temp_release / "celecoxib_report.docx"
            target.write_bytes(docx_bytes)
            published[target.name] = sha(docx_bytes)
        if pdf_bytes is not None:
            target = temp_release / "celecoxib_report.pdf"
            target.write_bytes(pdf_bytes)
            published[target.name] = sha(pdf_bytes)
        # Only concise verification records and provenance accompany the final file.
        shutil.copy2(content_result_path, temp_release / "content_gate.json")
        shutil.copy2(layout_record, temp_release / "layout_gate.json")
        manifest = {
            "schema_version": 1, "status": "OFFICIAL_RELEASE_APPROVED",
            "release_id": release_hash, "session_id": session_id,
            "current_handoff_path": selected["path"],
            "current_handoff_manifest_sha256": sha(handoff_manifest_path.read_bytes()),
            "report_bundle_sha256": selected["bundle_sha256"],
            "request_prompt_sha256": selected["request_prompt_sha256"],
            "draft_sha256": sha(draft.read_bytes()),
            "review_sha256": sha(review_path.read_bytes()),
            "session_record_sha256": sha(session_record_path.read_bytes()),
            "content_gate_sha256": sha(content_result_path.read_bytes()),
            "layout_gate_sha256": sha(layout_record.read_bytes()),
            "actual_rendered_pages": layout["rendered_pages"],
            "renderer_checks": layout["renderer_checks"],
            "docx_package_checks": docx_checks,
            "published_files": published,
            "authorship_status": "session evidence recorded; underlying harness export remains subject to source inspection",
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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify-current", help="Verify only current handoff; no fallback")
    cmd = sub.add_parser("finalize", help="Release a verified Solar-authored staging draft")
    cmd.add_argument("--draft", type=Path, required=True)
    cmd.add_argument("--review", type=Path, required=True)
    cmd.add_argument("--session-record", type=Path, required=True)
    cmd.add_argument("--format", choices=("both", "docx", "pdf"), default="both")
    args = parser.parse_args(argv)
    try:
        result = select_latest_verified_handoff() if args.command == "verify-current" else finalize(
            args.draft, args.review, args.session_record, args.format)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValidationError, OSError, UnicodeError, KeyError, TypeError, ValueError,
            subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
