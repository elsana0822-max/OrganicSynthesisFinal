"""Deterministically bind mechanical review fields to a report and its evidence."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from evidence_paths import evidence_path, evidence_sha256, relative_to_repo
from report_semantic_checks import REQUIRED_SEMANTIC_CHECKS


CRITERION_HINTS = {
    "structure_mechanism": ("합성 경로", "합성경로", "reaction pathway", "synthesis route", "mechanism"),
    "conditions": ("s01 조건", "s01 conditions", "conditions and", "반응 조건"),
    "yields_drfp": ("수율", "yield", "drfp"),
    "mopac": ("mopac",),
    "epi_ds_rdkit": ("물성", "physical properties", "구조 시각화", "structure visualization", "접근성"),
    "synthesis_integration": ("종합 논의", "통합 논의", "integrated discussion", "conclusion", "결론"),
    "references_scope": ("참고문헌", "references"),
}
SEMANTIC_HINTS = {
    "s02_connectivity": ("s02", "합성 경로", "pyrazole"),
    "s02_mechanism": ("s02", "mechanism", "반응 메커니즘"),
    "s01_accessibility_scope": ("s01", "접근성", "accessibility"),
    "atom_index_convention": ("mopac", "원자 번호", "atom index"),
    "physical_state_vs_temperature": ("s01 conditions", "s02 conditions", "physical properties", "s01 \uC870\uAC74", "s02 \uC870\uAC74", "\uBB3C\uC131"),
    "askcos_amount_semantics": ("s01 조건", "s02 조건", "askcos"),
    "epi_five_species_mp_bp": ("물성", "physical properties", "s01 조건"),
    "drfp_model_and_rf_settings": ("수율", "yield", "drfp"),
    "mopac_attempt_binding": ("mopac",),
    "mopac_reactive_charges": ("mopac",),
    "structure_substitution": ("synthesis route", "substitution", "\uD569\uC131 \uACBD\uB85C"),
    "stoichiometric_base": ("s01", "claisen"),
    "chemical_species_identity": ("s02", "s01", "화학종"),
    "rdkit_distance_interpretation": ("구조 시각화", "접근성", "accessibility"),
    "pka_solvent_scope": ("mopac", "산성도", "pka"),
    "epi_solubility_and_salt": ("물성", "physical properties", "s02 조건"),
    "reference_metadata": ("참고문헌", "references"),
    "figure_axis_caption_review": ("구조 시각화", "수율", "yield"),
    "drfp_visual_review": ("수율", "yield", "drfp"),
    "stage_integrated_discussion": ("종합 논의", "통합 논의", "integrated discussion"),
    "integrated_conclusion_consistency": ("결론", "conclusion"),
}
EVIDENCE_HINTS = {
    "structure_mechanism": ("route", "aizynth", "reaction", "literature", "structure_validation"),
    "conditions": ("condition", "askcos", "parrot"),
    "yields_drfp": ("yield", "drfp", "dataset", "metrics", "domain"),
    "mopac": ("mopac", "atomic_charges"),
    "epi_ds_rdkit": ("epi", "discovery_studio", "rdkit", "accessibility"),
    "synthesis_integration": ("results.json", "experiment08", "condition", "yield", "literature"),
    "references_scope": ("citation", "literature", "model_sources", "sources"),
}
SEMANTIC_EVIDENCE_GROUP = {
    "s02_connectivity": "structure_mechanism", "s02_mechanism": "structure_mechanism",
    "s01_accessibility_scope": "conditions", "atom_index_convention": "mopac",
    "physical_state_vs_temperature": "conditions", "askcos_amount_semantics": "conditions",
    "epi_five_species_mp_bp": "epi_ds_rdkit", "drfp_model_and_rf_settings": "yields_drfp",
    "mopac_attempt_binding": "mopac", "mopac_reactive_charges": "mopac",
    "structure_substitution": "structure_mechanism", "stoichiometric_base": "conditions",
    "chemical_species_identity": "conditions", "rdkit_distance_interpretation": "epi_ds_rdkit",
    "pka_solvent_scope": "mopac", "epi_solubility_and_salt": "epi_ds_rdkit",
    "reference_metadata": "references_scope", "figure_axis_caption_review": "epi_ds_rdkit",
    "drfp_visual_review": "yields_drfp", "stage_integrated_discussion": "synthesis_integration",
    "integrated_conclusion_consistency": "synthesis_integration",
}


def _norm(value: str) -> str:
    value = value.translate(str.maketrans({"−": "-", "–": "-", "—": "-", "﹣": "-", "，": ","}))
    value = re.sub(r"(?<=\d),(?=\d{3}(?:\D|$))", "", value)
    value = re.sub(r"\s+", " ", value).strip().casefold()
    for alias in ("설폰아마이드", "설폰아미드", "술폰아마이드", "술폰아미드"):
        value = value.replace(alias, "sulfonamide")
    return value


def _sections(text: str) -> list[tuple[str, str]]:
    lines = text.splitlines()
    matches = [(i, len(m.group(1)), m.group(2).strip())
               for i, line in enumerate(lines)
               if (m := re.match(r"^\s*(#{1,6})\s+(.+?)\s*#*\s*$", line))]
    sections = []
    for n, (start, level, heading) in enumerate(matches):
        end = len(lines)
        for next_start, next_level, _ in matches[n + 1:]:
            if next_level <= level:
                end = next_start
                break
        body = "\n".join(lines[start + 1:end]).strip()
        sections.append((heading, body))
    return sections


def _pick_section(sections: list[tuple[str, str]], hints: tuple[str, ...]) -> tuple[str | None, str | None]:
    for heading, body in sections:
        h = _norm(heading)
        if any(_norm(hint) in h for hint in hints):
            if len(_norm(body)) >= 30:
                return heading, body
    return None, None


def _excerpt(body: str | None, limit: int = 2400) -> str | None:
    if not body:
        return None
    compact = body.strip()
    if len(compact) > limit:
        compact = compact[:limit].rsplit(" ", 1)[0]
    return compact if len(_norm(compact)) >= 30 else None


def _bundle_entries(bundle: dict, repo_root: Path, bundle_path: Path,
                    current_dir: Path) -> list[dict]:
    run_id = bundle.get("run_id")
    entries = []
    for key in ("evidence", "target_evidence", "figures"):
        for item in bundle.get(key, []):
            if not isinstance(item, dict) or not isinstance(item.get("path"), str):
                continue
            path = evidence_path(repo_root, run_id, item["path"], bundle_path.parent)
            expected = item.get("sha256")
            actual = evidence_sha256(path, item.get("hash_normalization"))
            if isinstance(expected, str) and actual != expected:
                raise ValueError(f"Source SHA-256 mismatch: {item['path']}")
            run_prefix = f"runs/{run_id}/" if isinstance(run_id, str) else ""
            match_path = item["path"].replace("\\", "/")
            if run_prefix and match_path.startswith(run_prefix):
                match_path = match_path[len(run_prefix):]
            entries.append({"path": relative_to_repo(path, repo_root), "match_path": match_path.casefold(),
                            "sha256": actual, "id": item.get("id"), "kind": key,
                            "label": item.get("label", "")})
    return entries


def _select_sources(entries: list[dict], criterion_id: str) -> list[dict]:
    """Bind a small set of relevant files using paths relative to the run ID.

    Matching against the repository-relative path would let a run ID containing
    e.g. ``askcos`` spuriously match every file. Prefer direct result artifacts,
    then source-specific files; do not substitute an unrelated first file.
    """
    hints = EVIDENCE_HINTS.get(criterion_id, ())
    candidates = []
    for item in entries:
        if item["kind"] == "figures":
            continue
        path = item.get("match_path", item["path"]).casefold()
        matched = [hint for hint in hints if hint.casefold() in path]
        if not matched:
            continue
        score = sum(1 + min(len(hint), 12) / 24 for hint in matched)
        name = path.rsplit("/", 1)[-1]
        if criterion_id == "conditions" and name == "condition_candidates_comparison.csv":
            score += 8
        if criterion_id == "conditions" and path.startswith("raw/conditions/"):
            score += 5
        if criterion_id == "yields_drfp" and "drfp" in path:
            score += 3
        if criterion_id == "mopac" and path.endswith("mopac_results.json"):
            score += 3
        if criterion_id == "epi_ds_rdkit" and ("experiment08" in path or "accessibility" in path):
            score += 2
        candidates.append((score, item["path"], item))
    candidates.sort(key=lambda value: (-value[0], value[1]))
    unique = {}
    for _, _, item in candidates:
        unique.setdefault(item["path"], item)
    if not unique:
        # A compact isolated bundle may intentionally contain exactly one
        # generic source. Do not guess when multiple unrelated sources exist.
        only_sources = {}
        for item in entries:
            if item["kind"] != "figures":
                only_sources.setdefault(item["path"], item)
        if len(only_sources) == 1:
            return list(only_sources.values())
    return list(unique.values())[:8]



def _figure_ids_for_criterion(criterion_id: str, figures_by_id: dict) -> set[str]:
    """Select current manifest figure IDs; the evidence bundle stores path/hash only."""
    ids = {str(figure_id) for figure_id in figures_by_id}
    if criterion_id == "structure_mechanism":
        return {x for x in ids if "route" in x.casefold()}
    if criterion_id == "yields_drfp":
        return {x for x in ids if "drfp" in x.casefold()}
    if criterion_id == "conditions":
        return {x for x in ids if "epi_s01" in x.casefold() or "epi_s02" in x.casefold()}
    if criterion_id == "epi_ds_rdkit":
        return {x for x in ids if any(k in x.casefold() for k in ("epi", "ds", "rdkit"))}
    return set()



def populate_review_mechanics(report_text: str, review: dict, bundle: dict,
                              bundle_path: Path, repo_root: Path,
                              required_figures_path: Path | None = None,
                              report_sha256: str | None = None) -> dict:
    """Refresh only deterministic review fields; preserve all human decisions.

    No review status, reviewer identity, notes, manual verification, or PASS value
    is created or changed. Empty/missing report sections remain empty and fail
    the content gate.
    """
    entries = _bundle_entries(bundle, repo_root, bundle_path, bundle_path.parent)
    available = {item["path"]: item for item in entries}
    figure_manifest = {}
    if required_figures_path and required_figures_path.is_file():
        figure_manifest = json.loads(required_figures_path.read_text(encoding="utf-8-sig"))
    figures_by_id = {item.get("id"): item for item in figure_manifest.get("figures", [])
                     if isinstance(item, dict)}
    sections = _sections(report_text)
    contract = review.setdefault("content_review", {})
    criteria = contract.setdefault("criteria", [])
    by_id = {row.get("id"): row for row in criteria if isinstance(row, dict)}
    machine_rows = {}
    for criterion_id in CRITERION_HINTS:
        row = by_id.get(criterion_id)
        if row is None:
            continue
        heading, body = _pick_section(sections, CRITERION_HINTS[criterion_id])
        excerpt = _excerpt(body)
        sources = _select_sources(entries, criterion_id)
        figure_ids = _figure_ids_for_criterion(criterion_id, figures_by_id)
        figures = [figures_by_id[fid] for fid in sorted(figure_ids) if fid in figures_by_id]
        # Use canonical bundle paths, not model-entered paths. Figure captions
        # are inserted by the renderer and checked against the rendered DOCX.
        figure_paths = []
        figure_refs = []
        for figure in figures:
            source_path = figure.get("source_path")
            try:
                resolved = evidence_path(repo_root, bundle.get("run_id"), source_path, bundle_path.parent)
            except (ValueError, OSError, TypeError):
                continue
            canonical = relative_to_repo(resolved, repo_root)
            if canonical in available:
                figure_paths.append(canonical)
                caption = figure.get("caption")
                if isinstance(caption, str) and caption.strip():
                    figure_refs.append(caption.strip())
        if not figure_manifest:
            # Compatibility for isolated test bundles without a current figure manifest.
            for raw in row.get("figure_paths", []):
                try:
                    figure_paths.append(relative_to_repo(evidence_path(
                        repo_root, bundle.get("run_id"), raw, bundle_path.parent), repo_root))
                except (ValueError, OSError, TypeError):
                    continue
            figure_refs = list(row.get("figure_refs", []))
        row["report_location"] = heading
        row["body_excerpt"] = excerpt
        row["evidence_paths"] = [x["path"] for x in sources]
        row["evidence_bindings"] = [{"path": x["path"], "sha256": x["sha256"]} for x in sources]
        row["figure_paths"] = figure_paths
        row["figure_refs"] = figure_refs
        row["numeric_check"] = {
            "status": "AUTOMATED_NOT_SCIENTIFIC_PASS",
            "method": "Source-bound numeric and relationship checks are reported by report_content_gate.",
            "notes": "This generated field does not certify chemical interpretation or human review.",
        }
        machine_rows[criterion_id] = {
            "heading": heading,
            "excerpt_sha256": hashlib.sha256(excerpt.encode("utf-8")).hexdigest() if excerpt else None,
            "evidence": [{"path": x["path"], "sha256": x["sha256"]} for x in sources],
            "figures": [{"path": p, "caption": c} for p, c in zip(figure_paths, figure_refs)],
        }
    for semantic in review.get("semantic_review", {}).get("checks", []):
        if not isinstance(semantic, dict):
            continue
        check_id = semantic.get("id")
        hints = SEMANTIC_HINTS.get(check_id, ())
        _, body = _pick_section(sections, hints) if hints else (None, None)
        semantic["report_excerpt"] = _excerpt(body)
        group = SEMANTIC_EVIDENCE_GROUP.get(check_id)
        sources = _select_sources(entries, group) if group else []
        linked_figures = [x for x in entries if x["kind"] == "figures" and
                          ((check_id == "figure_axis_caption_review" and any(tag in (x["path"] + " " + str(x.get("id", ""))).casefold()
                                                                             for tag in ("discovery_studio", "ds"))) or
                           (check_id == "drfp_visual_review" and "drfp" in (x["path"] + " " + str(x.get("id", ""))).casefold()))]
        semantic["evidence_paths"] = [x["path"] for x in sources] + [x["path"] for x in linked_figures]
    review["mechanical_review_record"] = {
        "generator": "report_content_gate",
        "report_sha256": report_sha256,
        "criteria": machine_rows,
        "note": "Generated from the exact report and source-bound bundle; no manual decision or semantic PASS was created.",
    }
    return review
