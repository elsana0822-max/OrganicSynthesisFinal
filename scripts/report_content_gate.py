#!/usr/bin/env python3
"""Check report body content against the structured post-draft review contract.

This is a coverage gate, not an automated chemistry or citation peer review. It
requires body evidence and linked source/figure assets; reviewer assertions by
themselves cannot make an absent section pass.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from report_semantic_checks import REQUIRED_SEMANTIC_CHECKS, validate_semantic_review

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "structure_mechanism": ("N1", "C3", "C5", "Claisen", "pyrazole", "sulfonamide"),
    "conditions": ("AIZ-R01-S01", "AIZ-R01-S02", "ASKCOS", "Parrot", "Kelvin", "°C"),
    "yields_drfp": ("DRFP", "19.9857", "23.8306", "0.0782", "baseline", "미산출"),
    "mopac": ("GNORM", "HOMO", "LUMO", "gap", "미수렴"),
    "epi_ds_rdkit": ("MPBPWIN", "WSKOWWIN", "Discovery Studio", "RDKit", "Bürgi-Dunitz"),
    "synthesis_integration": ("문헌", "100%", "90%", "AI", "우선 검토"),
    "references_scope": ("10.1039/D0RE00346H", "revision", "출처", "미실행"),
}
MIN_FIGURES = {"structure_mechanism": 1, "yields_drfp": 2, "epi_ds_rdkit": 3}
STATUS = {"PASS", "FAIL", "NOT_AVAILABLE", "PENDING"}
SEMANTIC_CHECK_IDS = REQUIRED_SEMANTIC_CHECKS


class GateError(ValueError):
    pass


def norm(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().casefold()


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_relative(root: Path, value: str) -> Path:
    p = Path(value)
    if p.is_absolute() or ".." in p.parts:
        raise GateError(f"Path must be repository relative: {value}")
    resolved = (root / p).resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise GateError(f"Path escapes repository: {value}")
    return resolved


def load_current_facts(repo_root: Path, bundle_path: Path, bundle: dict) -> tuple[dict | None, str | None, str | None]:
    """Load current report facts only when the active handoff binds their hash."""
    targets = {item.get("target_id") for item in bundle.get("target_evidence", [])
               if isinstance(item, dict)}
    if "celecoxib" not in targets:
        return None, None, None
    current = bundle_path.parent
    if current.name != "current":
        run_id = bundle.get("run_id")
        if not run_id:
            return None, None, None
        if not isinstance(run_id, str) or Path(run_id).name != run_id:
            raise GateError("Report bundle run ID is unsafe or missing")
        current = repo_root / "runs" / run_id / "opencode" / "current"
    facts_path = current / "report_facts.json"
    manifest_path = current / "handoff_manifest.json"
    if not facts_path.is_file() or not manifest_path.is_file():
        # Legacy isolated fixtures intentionally omit the current handoff.
        # A project bundle may not: it carries a run ID and is checked strictly.
        if bundle.get("run_id"):
            raise GateError("Canonical current facts or handoff manifest is missing")
        return None, None, None
    facts_hash = digest(facts_path.read_bytes())
    handoff = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    if handoff.get("authoring_materials", {}).get("facts") != facts_hash:
        raise GateError("Canonical current facts hash does not match its handoff manifest")
    facts = json.loads(facts_path.read_text(encoding="utf-8-sig"))
    if facts.get("target_id") != "celecoxib":
        raise GateError("Canonical current facts target is not Celecoxib")
    if bundle.get("run_id") and handoff.get("run_id") != bundle.get("run_id"):
        raise GateError("Canonical facts handoff run ID does not match report bundle")
    return facts, facts_path.relative_to(repo_root).as_posix(), facts_hash


def extract_report(path: Path) -> tuple[str, set[str], list[list[str]]]:
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt"}:
        text = path.read_text(encoding="utf-8-sig")
        rows: list[list[str]] = []
        for line in text.splitlines():
            if line.strip().startswith("|") and line.strip().endswith("|"):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if not cells or all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                    continue
                rows.append(cells)
        return text, set(), rows
    if suffix != ".docx":
        raise GateError("Report must be Markdown, TXT, or DOCX")
    try:
        with zipfile.ZipFile(path) as zf:
            xml = ET.fromstring(zf.read("word/document.xml"))
            ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
            text = "\n".join("".join(t.text or "" for t in p.findall(".//w:t", ns))
                              for p in xml.findall(".//w:p", ns))
            table_rows = [
                ["".join(t.text or "" for t in cell.findall(".//w:t", ns)).strip()
                 for cell in row.findall("w:tc", ns)]
                for row in xml.findall(".//w:tbl/w:tr", ns)
            ]
            text += "\n" + "\n".join(" | ".join(row) for row in table_rows)
            media = {digest(zf.read(name)) for name in zf.namelist()
                     if name.startswith("word/media/") and not name.endswith("/")}
            return text, media, table_rows
    except (KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        raise GateError(f"Cannot read DOCX body/media: {exc}") from exc


def run_gate(report_path: Path, review_path: Path, bundle_path: Path,
             repo_root: Path) -> dict:
    report_path, review_path, bundle_path = (p.resolve() for p in (report_path, review_path, bundle_path))
    body, embedded_media, table_rows = extract_report(report_path)
    body_n = norm(body)
    review = json.loads(review_path.read_text(encoding="utf-8-sig"))
    bundle = json.loads(bundle_path.read_text(encoding="utf-8-sig"))
    facts, facts_path, facts_hash = load_current_facts(repo_root, bundle_path, bundle)
    contract = review.get("content_review", {})
    criteria = contract.get("criteria", [])
    by_id = {row.get("id"): row for row in criteria if isinstance(row, dict)}
    failures: list[str] = []
    required_ids = list(EXPECTED)
    if review.get("schema_version") != 3:
        failures.append("Review JSON schema_version must be 3")
    if set(by_id) != set(required_ids):
        failures.append("Review criteria IDs do not exactly match the required content gate")
    evidence_paths = {x.get("path") for x in bundle.get("evidence", []) if isinstance(x, dict)}
    figure_entries = {x.get("path"): x for x in bundle.get("figures", []) if isinstance(x, dict)}
    for criterion_id, terms in EXPECTED.items():
        row = by_id.get(criterion_id)
        if not row:
            continue
        status = row.get("status")
        if status not in STATUS or status in {"PENDING", "FAIL"}:
            failures.append(f"{criterion_id}: status must be PASS or justified NOT_AVAILABLE")
        excerpt = row.get("body_excerpt")
        location = row.get("report_location")
        excerpt_n = norm(excerpt) if isinstance(excerpt, str) else ""
        if len(excerpt_n) < 50 or len(excerpt_n) > 2500 or excerpt_n not in body_n:
            failures.append(f"{criterion_id}: section-specific body excerpt (50–2500 chars) is missing from the actual report")
        if not isinstance(location, str) or not location.strip() or norm(location) not in body_n:
            failures.append(f"{criterion_id}: report location must identify a heading/label present in the report")
        missing_terms = [term for term in terms if norm(term) not in excerpt_n]
        if missing_terms:
            failures.append(f"{criterion_id}: section excerpt lacks required content markers: {', '.join(missing_terms)}")
        sources = row.get("evidence_paths")
        if not isinstance(sources, list) or not sources:
            failures.append(f"{criterion_id}: at least one source evidence path is required")
        else:
            for source in sources:
                if source not in evidence_paths and source not in figure_entries:
                    failures.append(f"{criterion_id}: source is not linked in bundle: {source}")
                else:
                    try:
                        if not safe_relative(repo_root, source).is_file():
                            failures.append(f"{criterion_id}: source file is absent: {source}")
                    except GateError as exc:
                        failures.append(str(exc))
        numeric = row.get("numeric_check", {})
        if not isinstance(numeric, dict) or numeric.get("status") not in {"PASS", "NOT_AVAILABLE"}:
            failures.append(f"{criterion_id}: numeric_check must be independently recorded as PASS or NOT_AVAILABLE")
        elif not numeric.get("method") or not numeric.get("notes"):
            failures.append(f"{criterion_id}: numeric_check requires method and notes")
        if not row.get("reviewer_notes"):
            failures.append(f"{criterion_id}: reviewer_notes are required; automatic checks do not validate chemistry")
        figure_paths = row.get("figure_paths", [])
        figure_refs = row.get("figure_refs", [])
        if len(figure_paths) < MIN_FIGURES.get(criterion_id, 0):
            failures.append(f"{criterion_id}: at least {MIN_FIGURES[criterion_id]} figure assets must be linked")
        if figure_paths and not figure_refs:
            failures.append(f"{criterion_id}: figure_refs must identify the actual in-report figure/caption")
        for figure_path in figure_paths:
            entry = figure_entries.get(figure_path)
            if not entry:
                failures.append(f"{criterion_id}: figure is not indexed in the bundle: {figure_path}")
                continue
            try:
                data = safe_relative(repo_root, figure_path).read_bytes()
                if digest(data) != entry.get("sha256"):
                    failures.append(f"{criterion_id}: figure SHA-256 differs from bundle: {figure_path}")
                if report_path.suffix.lower() == ".docx" and digest(data) not in embedded_media:
                    failures.append(f"{criterion_id}: indexed figure bytes are not embedded in DOCX: {figure_path}")
                if report_path.suffix.lower() in {".md", ".txt"} and figure_path not in body:
                    failures.append(f"{criterion_id}: figure path is not actually referenced in report source: {figure_path}")
                if not any(norm(ref) in body_n for ref in figure_refs if isinstance(ref, str)):
                    failures.append(f"{criterion_id}: no listed figure reference appears in report body")
            except (OSError, GateError) as exc:
                failures.append(f"{criterion_id}: cannot verify figure {figure_path}: {exc}")
        if status == "NOT_AVAILABLE" and not row.get("reviewer_notes"):
            failures.append(f"{criterion_id}: NOT_AVAILABLE requires a specific reason")
    target_ids = {item.get("target_id") for item in bundle.get("target_evidence", [])
                  if isinstance(item, dict)}
    if "celecoxib" in target_ids:
        failures.extend(validate_semantic_review(review, body, table_rows, bundle, repo_root, facts))
    result = {
        "schema_version": 1,
        "status": "PASS" if not failures else "FAIL",
        "report": str(report_path),
        "report_sha256": digest(report_path.read_bytes()),
        "criteria_checked": len(by_id),
        "embedded_image_count": len(embedded_media),
        "structured_table_row_count": len(table_rows),
        "canonical_facts_path": facts_path,
        "canonical_facts_sha256": facts_hash,
        "failures": failures,
        "scope_note": "Automated content coverage only; chemical interpretation, source validity, and scholarly correctness still require human review against originals.",
    }
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True)
    parser.add_argument("--review", required=True)
    parser.add_argument("--bundle", required=True)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        result = run_gate(Path(args.report), Path(args.review), Path(args.bundle), args.repo_root)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # Keep CLI output valid on Windows consoles that still use CP949;
        # the file written above remains UTF-8 with native Unicode text.
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0 if result["status"] == "PASS" else 2
    except (GateError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
