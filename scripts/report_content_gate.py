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

from report_semantic_checks import REQUIRED_SEMANTIC_CHECKS, validate_semantic_review, _norm
from review_mechanics import populate_review_mechanics
from evidence_paths import EvidencePathError, evidence_path, evidence_sha256, relative_to_repo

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
    return _norm(value)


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
            paragraphs = []
            for paragraph in xml.findall(".//w:p", ns):
                value = "".join(t.text or "" for t in paragraph.findall(".//w:t", ns))
                style = paragraph.find("./w:pPr/w:pStyle", ns)
                style_name = style.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val", "") if style is not None else ""
                level = re.fullmatch(r"Heading([1-6])", style_name, re.IGNORECASE)
                if level and value:
                    value = "#" * int(level.group(1)) + " " + value
                paragraphs.append(value)
            text = "\n".join(paragraphs)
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
    repo_root = repo_root.resolve()
    body, embedded_media, table_rows = extract_report(report_path)
    body_n = norm(body)
    review = json.loads(review_path.read_text(encoding="utf-8-sig"))
    bundle = json.loads(bundle_path.read_text(encoding="utf-8-sig"))
    facts, facts_path, facts_hash = load_current_facts(repo_root, bundle_path, bundle)
    current = bundle_path.parent if bundle_path.parent.name == "current" else (
        repo_root / "runs" / bundle["run_id"] / "opencode" / "current" if bundle.get("run_id") else bundle_path.parent)
    required_figures_path = current / "required_figures.json"
    failures: list[str] = []
    mechanical_generated = False
    try:
        review = populate_review_mechanics(body, review, bundle, bundle_path, repo_root,
                                           required_figures_path, digest(report_path.read_bytes()))
        temp_review = review_path.with_suffix(review_path.suffix + ".tmp")
        temp_review.write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp_review.replace(review_path)
        mechanical_generated = True
    except (EvidencePathError, OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        failures.append(f"Mechanical review record generation/source resolution failed: {exc}")
    contract = review.get("content_review", {})
    criteria = contract.get("criteria", [])
    by_id = {row.get("id"): row for row in criteria if isinstance(row, dict)}
    required_ids = list(EXPECTED)
    if review.get("schema_version") != 3:
        failures.append("Review JSON schema_version must be 3")
    if set(by_id) != set(required_ids):
        failures.append("Review criteria IDs do not exactly match the required content gate")
    linked: dict[Path, dict] = {}
    try:
        for group in ("evidence", "target_evidence", "figures"):
            for item in bundle.get(group, []):
                if not isinstance(item, dict) or not isinstance(item.get("path"), str):
                    continue
                resolved = evidence_path(repo_root, bundle.get("run_id"), item["path"], bundle_path.parent)
                expected_hash = item.get("sha256")
                actual_hash = evidence_sha256(resolved, item.get("hash_normalization"))
                if isinstance(expected_hash, str) and actual_hash != expected_hash:
                    failures.append(f"Source SHA-256 mismatch: {item['path']}")
                linked[resolved] = item
    except (EvidencePathError, OSError, UnicodeError) as exc:
        failures.append(f"Bundle evidence path/hash validation failed: {exc}")
    linked_by_rel = {relative_to_repo(path, repo_root): (path, item) for path, item in linked.items()}
    for criterion_id, groups in EXPECTED.items():
        row = by_id.get(criterion_id)
        if not row:
            continue
        review_status = row.get("status")
        if review_status not in {"PASS", "NOT_AVAILABLE"}:
            failures.append(f"{criterion_id}: substantive section review must be PASS or justified NOT_AVAILABLE")
        reviewer_notes = row.get("reviewer_notes")
        if not isinstance(reviewer_notes, str) or not reviewer_notes.strip():
            failures.append(f"{criterion_id}: substantive reviewer notes are required")
        if review_status == "NOT_AVAILABLE" and len(reviewer_notes or "") < 30:
            failures.append(f"{criterion_id}: NOT_AVAILABLE requires a specific reason")
        numeric = row.get("numeric_check", {})
        if (not isinstance(numeric, dict) or numeric.get("status") != "AUTOMATED_NOT_SCIENTIFIC_PASS"
                or not numeric.get("method") or not numeric.get("notes")):
            failures.append(f"{criterion_id}: generated numeric-check record is missing or altered")
        excerpt = row.get("body_excerpt")
        excerpt_n = norm(excerpt) if isinstance(excerpt, str) else ""
        if len(excerpt_n) < 30 or excerpt_n not in body_n:
            failures.append(f"{criterion_id}: automatically extracted section excerpt is absent from the actual report")
        location = row.get("report_location")
        if not isinstance(location, str) or not location.strip() or norm(location) not in body_n:
            failures.append(f"{criterion_id}: an actual report heading could not be mapped")
        missing_groups = ["/".join(group) for group in groups
                          if not any(norm(term) in body_n for term in group)]
        if missing_groups and not (facts is not None and report_path.suffix.lower()==".docx"):
            failures.append(f"{criterion_id}: required report evidence is missing: {', '.join(missing_groups)}")
        sources = row.get("evidence_paths")
        if not isinstance(sources, list) or not sources:
            failures.append(f"{criterion_id}: no source evidence was linked automatically")
        else:
            for source in sources:
                try:
                    resolved = evidence_path(repo_root, bundle.get("run_id"), source, bundle_path.parent)
                    canonical = relative_to_repo(resolved, repo_root)
                    if canonical not in linked_by_rel:
                        failures.append(f"{criterion_id}: source is not linked in bundle: {source}")
                except (EvidencePathError, OSError, TypeError) as exc:
                    failures.append(f"{criterion_id}: evidence path is invalid or absent ({source}): {exc}")
        bindings = row.get("evidence_bindings", [])
        bindings_bad = not isinstance(bindings, list)
        for binding in bindings if isinstance(bindings, list) else []:
            if not isinstance(binding, dict) or binding.get("path") not in linked_by_rel:
                bindings_bad = True
                continue
            source_path, source_item = linked_by_rel[binding["path"]]
            if binding.get("sha256") != evidence_sha256(source_path, source_item.get("hash_normalization")):
                bindings_bad = True
        if bindings_bad:
            failures.append(f"{criterion_id}: generated evidence bindings do not match the current bundle")
        figure_paths = row.get("figure_paths", [])
        figure_refs = row.get("figure_refs", [])
        min_count = MIN_FIGURES.get(criterion_id, 0)
        if not isinstance(figure_paths, list) or len(figure_paths) < min_count:
            failures.append(f"{criterion_id}: fewer than {min_count} required figure sources are linked")
        if figure_paths:
            for figure_path in figure_paths:
                try:
                    resolved = evidence_path(repo_root, bundle.get("run_id"), figure_path, bundle_path.parent)
                    canonical = relative_to_repo(resolved, repo_root)
                    item = linked_by_rel.get(canonical, (None, None))[1]
                    if item is None or item not in bundle.get("figures", []):
                        failures.append(f"{criterion_id}: figure source is not indexed in the bundle: {figure_path}")
                        continue
                    actual_hash = evidence_sha256(resolved, item.get("hash_normalization"))
                    if actual_hash != item.get("sha256"):
                        failures.append(f"{criterion_id}: figure SHA-256 differs from bundle: {figure_path}")
                    if report_path.suffix.lower() == ".docx" and actual_hash not in embedded_media:
                        failures.append(f"{criterion_id}: indexed figure bytes are not embedded in DOCX: {figure_path}")
                except (EvidencePathError, OSError, UnicodeError) as exc:
                    failures.append(f"{criterion_id}: cannot verify figure source {figure_path}: {exc}")
            if report_path.suffix.lower() == ".docx":
                for reference in figure_refs:
                    if norm(reference) not in body_n:
                        failures.append(f"{criterion_id}: generated figure caption is absent from rendered DOCX")
    target_ids = {item.get("target_id") for item in bundle.get("target_evidence", [])
                  if isinstance(item, dict)}
    if "celecoxib" in target_ids:
        failures.extend(validate_semantic_review(review, body, table_rows, bundle, repo_root, facts,
                                                 bundle_path=bundle_path, automatic_exhibits=(facts is not None and report_path.suffix.lower()==".docx")))
    failures = list(dict.fromkeys(failures))
    failure_groups = {"report_content_or_completeness": [], "mechanical_record": [],
                      "source_or_system_integrity": [], "human_semantic_or_visual_review": []}
    for failure in failures:
        lowered = failure.casefold()
        if failure.startswith("semantic_review:"):
            bucket = "human_semantic_or_visual_review"
        elif any(term in lowered for term in ("sha-256", "evidence file not found", "bundle evidence path",
                                               "cannot verify evidence", "source is not linked", "source evidence",
                                               "figure source", "figure sha", "not indexed")):
            bucket = "source_or_system_integrity"
        elif any(term in lowered for term in ("automatically extracted", "report heading", "evidence bindings",
                                               "mechanical review", "source is not linked")):
            bucket = "mechanical_record"
        else:
            bucket = "report_content_or_completeness"
        failure_groups[bucket].append(failure)
    result = {
        "schema_version": 2,
        "status": "PASS" if not failures else "FAIL",
        "report": str(report_path),
        "report_sha256": digest(report_path.read_bytes()),
        "criteria_checked": len(by_id),
        "embedded_image_count": len(embedded_media),
        "structured_table_row_count": len(table_rows),
        "canonical_facts_path": facts_path,
        "canonical_facts_sha256": facts_hash,
        "mechanical_review_generated": mechanical_generated,
        "mechanical_review_field_count": sum(len(x.get("evidence_bindings", [])) + 5 for x in by_id.values()),
        "manual_semantic_checks_preserved": True,
        "failures": failures,
        "failure_groups": failure_groups,
        "max_author_revision_attempts": 2,
        "scope_note": "Automated source-bound numeric and coverage checks do not certify chemistry, literature accuracy, or human semantic/visual review.",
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

