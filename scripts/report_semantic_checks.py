"""Target-specific relationship checks for the Celecoxib report.

These checks validate explicit report-table relationships against the saved
evidence contract. They do not prove reaction mechanism or citation truth.
Those items remain an explicit human review requirement.
"""
from __future__ import annotations

import re
from pathlib import Path
import hashlib

REQUIRED_SEMANTIC_CHECKS = (
    "s02_connectivity", "s02_mechanism", "s01_accessibility_scope",
    "atom_index_convention", "physical_state_vs_temperature",
    "askcos_amount_semantics", "epi_five_species_mp_bp",
    "drfp_model_and_rf_settings", "mopac_attempt_binding",
    "figure_axis_caption_review", "stage_integrated_discussion",
)

EPI_ROWS = {
    "4-methylacetophenone": ("7.85", "209.72"),
    "ethyl trifluoroacetate": ("-85.17", "60.16"),
    "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione": ("56.47", "268.17"),
    "4-sulfamidophenylhydrazine": ("131.93", "351.92"),
    "celecoxib": ("212.62", "500.04"),
}

MOPAC_GNORM = {
    "celecoxib": ("6.35967", "0.59832"),
    "4-methylacetophenone": ("0.30596", "0.24989"),
    "ethyl trifluoroacetate": ("0.88204", "0.41486"),
    "diketone": ("1.26959", "0.50798"),
    "hydrazine": ("9.28653", "1.34845"),
    "hcl": ("1.80826", "1.80826"),
}
MOPAC_TUPLES = {
    "celecoxib": (("-173.31626", "-9.477", "-1.319", "8.158", "6.35967"),
                  ("-173.21660", "-9.488", "-1.318", "8.170", "0.59832")),
    "4-methylacetophenone": (("-37.40077", "-9.810", "-0.720", "9.090", "0.30596"),
                             ("-37.32308", "-9.808", "-0.717", "9.091", "0.24989")),
    "ethyl trifluoroacetate": (("-250.89123", "-11.948", "-0.610", "11.338", "0.88204"),
                               ("-250.89355", "-11.947", "-0.610", "11.337", "0.41486")),
    "diketone": (("-220.72638", "-9.945", "-1.157", "8.788", "1.26959"),
                 ("-221.68246", "-9.953", "-1.133", "8.820", "0.50798")),
    "hydrazine": (("-60.33245", "-8.858", "-0.546", "8.312", "9.28653"),
                  ("-60.62200", "-8.839", "-0.583", "8.256", "1.34845")),
    # Experiment03's selected best record for HCl retains the Experiment02
    # result; the separate retry is worse and is not the selected tuple.
    "hcl": (("-36.23526", "-11.744", "2.561", "14.305", "1.80826"),
            ("-36.23526", "-11.744", "2.561", "14.305", "1.80826")),
}


def _norm(value: str) -> str:
    value = value.replace("−", "-").replace("–", "-")
    return re.sub(r"\s+", " ", value).strip().casefold()


def _sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?。])\s+|\n+", text) if part.strip()]


def _has_any(text: str, choices: tuple[str, ...]) -> bool:
    value = _norm(text)
    return any(_norm(item) in value for item in choices)


def _number_present(text: str, value: str) -> bool:
    return re.search(rf"(?<![\d.]){re.escape(value)}(?![\d.])", text) is not None


def _is_corrective(text: str) -> bool:
    return _has_any(text, ("not assigned", "not mapped", "not associated", "does not map", "not the correct", "not an experimental",
                          "not validated", "incorrect mapping", "잘못된 배정", "배정하지 않", "귀속하지 않",
                          "해당하지 않", "아니다", "아님", "아니며", "검증된 당량 아님"))


def check_celecoxib_report(text: str, table_rows: list[list[str]]) -> list[str]:
    """Return factual/coverage failures using row-local evidence, not word bans."""
    failures: list[str] = []
    rows = [[_norm(cell) for cell in row] for row in table_rows]
    joined_rows = [" | ".join(row) for row in rows]
    all_text = _norm(text)

    # Required direct atom-to-atom map must occur within the same table row.
    n2_c3 = [r for r in joined_rows if "s02" in r and "n2" in r and "c3" in r and
             _has_any(r, ("bond", "결합", "→"))]
    n1_c5 = [r for r in joined_rows if "s02" in r and "n1" in r and "c5" in r and
             _has_any(r, ("bond", "결합", "→"))]
    if not n2_c3 or not n1_c5:
        failures.append("s02_connectivity: report table must map S02 terminal N2→CF3-side C3 and aryl-bound N1→aryl-side C5 in row-local assignments")
    if any("s02" in r and "n2" in r and "c5" in r and "n1" in r and "c3" in r and not _is_corrective(r)
           for r in joined_rows):
        failures.append("s02_connectivity: a structured S02 row contains the reversed N/C assignments")

    # S02 loses water in cyclocondensation. Detect a positive, local claim of
    # alcohol/ethoxide loss; allow explicit correction/negation statements.
    for sentence in _sentences(text):
        s = _norm(sentence)
        if ("s02" in s or "pyrazole" in s or "cyclocondensation" in s) and _has_any(s, ("탈알코올화", "dealkoxylation", "ethoxide leaves", "ethoxide elimination", "ethanol elimination", "ethanol loss")):
            if not _has_any(s, ("탈알코올화가 아니다", "탈알코올화가 아니", "not dealkoxylation",
                                "not an ethoxide", "incorrectly described as", "incorrect description",
                                "not a dealkoxylation", "doesn't proceed by dealkoxylation",
                                "잘못된 설명", "탈알코올화가 아니라", "탈알코올화는 아니", "탈알코올화가 아닌", "오류라고 지적")):
                failures.append("s02_mechanism: positive S02 alcohol/ethoxide-elimination claim conflicts with the reported dehydration pathway")
                break
    if not _has_any(all_text, ("s02",)) or not _has_any(all_text, ("탈수", "dehydration")):
        failures.append("s02_mechanism: S02 dehydration must be stated; S01 ester ethoxide loss is a distinct step")

    # Accessibility distances belong to the two diketone carbonyls in S02,
    # not the S01 acetophenone. Check table row associations.
    probe_values = ("1.781", "3.297", "2.666")
    for row in joined_rows:
        has_probe = any(_number_present(row, number) for number in probe_values)
        if (has_probe and "s01" in row and _has_any(row, ("4-methylacetophenone", "4-map", "acetophenone"))
                and not _is_corrective(row)):
            failures.append("s01_accessibility_scope: S02 diketone probe distances are assigned to the S01 4-methylacetophenone row")
            break
    if not any("s02" in r and ("diketone" in r or "β-diketone" in r or "beta-diketone" in r)
               and _has_any(r, ("aryl-side", "aryl side", "아릴 측")) and "c5" in r
               and "1.781" in r and "3.297" in r for r in joined_rows):
        failures.append("s01_accessibility_scope: aryl-side diketone C5 probe distances 1.781/3.297 Å are not bound to an S02 diketone row")
    if not any("s02" in r and ("diketone" in r or "β-diketone" in r or "beta-diketone" in r)
               and "2.666" in r and _has_any(r, ("cf3", "c8")) for r in joined_rows):
        failures.append("s01_accessibility_scope: CF3-side diketone C8 probe distance 2.666 Å is not bound to an S02 diketone row")

    # Atom numbering is explicitly qualified and kept separate by toolkit.
    if not (_has_any(all_text, ("rdkit 0-based", "rdkit zero-based")) and
            _has_any(all_text, ("mopac 1-based", "mopac one-based"))):
        failures.append("atom_index_convention: explicitly distinguish RDKit 0-based from MOPAC 1-based indices")
    for row in joined_rows:
        if "rdkit" in row and "0-based" in row and re.search(r"atom\s*6\b", row) and _has_any(row, ("aryl-side carbonyl c5", "c5 carbonyl")) and not _is_corrective(row):
            failures.append("atom_index_convention: RDKit 0-based C5 carbonyl is incorrectly assigned MOPAC atom 6")
        if "rdkit" in row and "0-based" in row and re.search(r"atom\s*9\b", row) and _has_any(row, ("cf3-side carbonyl c8", "c8 carbonyl")) and not _is_corrective(row):
            failures.append("atom_index_convention: RDKit 0-based C8 carbonyl is incorrectly assigned MOPAC atom 9")

    # Check MP/BP values and the S01 phase relation in structured rows.
    for substance, (mp, bp) in EPI_ROWS.items():
        matching = [r for r in joined_rows if substance in r and _number_present(r, mp) and _number_present(r, bp)
                    and "epi" in r and _has_any(r, ("°c", "deg c", "℃"))]
        if not matching:
            failures.append(f"epi_five_species_mp_bp: missing correctly paired MP/BP row for {substance} ({mp}/{bp} °C)")
    for raw_row in table_rows:
        normalized_cells = [_norm(cell) for cell in raw_row]
        row = " | ".join(normalized_cells)
        if ("4-methylacetophenone" in row or "4-map" in row) and "7.85" in row:
            low = any(_number_present(row, n) for n in ("-5.03", "-3.18", "-2.42"))
            phase_cells = [cell for cell in normalized_cells if _has_any(cell, ("liquid", "액체"))]
            positive_liquid = any(
                not _has_any(cell, ("not liquid", "liquid is not", "liquid assignment is not", "not expected liquid",
                                    "solution", "mixture", "reaction medium", "액체 아님", "액체로 단정할 수 없다", "액체가 아니다"))
                for cell in phase_cells
            )
            if low and positive_liquid and not _is_corrective(row):
                failures.append("physical_state_vs_temperature: S01 candidate temperature below 4-methylacetophenone MP is labeled liquid")
    if not any(("4-methylacetophenone" in r or "4-map" in r) and "7.85" in r and
               _has_any(r, ("solid", "고체")) for r in joined_rows):
        failures.append("physical_state_vs_temperature: S01 4-methylacetophenone row must identify the pure substance as expected solid below its estimated MP")

    # The ASKCOS model output field is not an experimental equivalent.
    for row in joined_rows:
        if "askcos" in row and "amount" in row and re.search(r"\b(eq|equiv|당량)\b", row):
            if not _has_any(row, ("not experimental", "not validated", "not equivalent", "not be called equivalents", "does not mean equivalent", "not stoichiometric", "실험 당량 아님", "검증된 당량 아님", "당량이라고 부를 수 없")):
                failures.append("askcos_amount_semantics: ASKCOS amount is labeled as an experimental equivalent")
                break

    # DRFP/XGBoost family distinction and RF reproducibility settings.
    rf_lines = [line for line in text.splitlines() if "random forest" in _norm(line) or "randomforest" in _norm(line)]
    rf_text = _norm(" ".join(rf_lines))
    for token in ("experiment05", "jablonkagroup/uspto_yield", "6dc5f59536eb7fa882bce73f3e3361452a2d2da0",
                  "36564", "11955", "9564", "2391", "drfp 2048", "radius=3", "min_radius=0", "rings=true",
                  "120", "20", "3", "sqrt", "mae", "19.9857", "rmse", "23.8306", "r²", "0.0782",
                  "baseline", "20.9479", "24.8301", "-0.0007"):
        if token not in rf_text:
            failures.append(f"drfp_model_and_rf_settings: Experiment05 Random Forest line is missing required setting/result {token}")
    xgb_lines = [line for line in text.splitlines() if "xgboost" in _norm(line)]
    if not any(_has_any(line, ("buchwald", "hartwig")) for line in xgb_lines) or not rf_lines:
        failures.append("drfp_model_and_rf_settings: distinguish Buchwald–Hartwig XGBoost from the Experiment05 DRFP Random Forest")

    # Each substance's GNORM E02/E03 pair must appear together in one row.
    aliases = {"celecoxib": ("celecoxib",), "4-methylacetophenone": ("4-methylacetophenone", "4-map"),
               "ethyl trifluoroacetate": ("ethyl trifluoroacetate", "etfa"), "diketone": ("diketone", "β-diketone", "beta-diketone"),
               "hydrazine": ("hydrazine",), "hcl": ("hcl", "hydrogen chloride")}
    for substance, (expected_e02, expected_e03) in MOPAC_TUPLES.items():
        candidates = [r for r in joined_rows if any(alias in r for alias in aliases[substance])]
        paired = False
        for row in candidates:
            cells = [cell.strip() for cell in row.split("|")]
            labels = {cell.upper(): index for index, cell in enumerate(cells)}
            e02_index = next((i for i, cell in enumerate(cells) if cell.startswith("e02")), None)
            e03_index = next((i for i, cell in enumerate(cells) if cell.startswith("e03")), None)
            if e02_index is None or e02_index + 1 >= len(cells):
                continue
            e02_values = tuple(re.findall(r"-?\d+\.\d+", cells[e02_index + 1]))
            if e02_values[:5] != expected_e02:
                continue
            if e03_index is None or e03_index + 1 >= len(cells):
                continue
            e03_values = tuple(re.findall(r"-?\d+\.\d+", cells[e03_index + 1]))
            if e03_values[:5] != expected_e03:
                continue
            paired = True
            break
        if not paired:
            failures.append(f"mopac_attempt_binding: {substance} E02/E03 selected-best heat/HOMO/LUMO/gap/GNORM tuples must be paired in the same material row using the source order; distinguish a retained earlier attempt from a retry")

    # Stage-integrated discussion is required in addition to individual result
    # tables. This is a coverage test; reviewer still judges the chemistry.
    for step in ("s01", "s02"):
        sentences = [_norm(s) for s in _sentences(text) if step in _norm(s)]
        if not any(_has_any(s, ("문헌", "literature")) and _has_any(s, ("조건", "condition")) and
                   _has_any(s, ("ai 수율", "ai yield")) and _has_any(s, ("null", "미산출")) for s in sentences):
            failures.append(f"stage_integrated_discussion: {step.upper()} needs a same-step synthesis judgment connecting literature, conditions, and null AI yield")

    return failures


def validate_semantic_review(review: dict, text: str, table_rows: list[list[str]],
                             bundle: dict, repo_root) -> list[str]:
    failures = check_celecoxib_report(text, table_rows)
    semantic = review.get("semantic_review")
    if not isinstance(semantic, dict) or semantic.get("schema_version") != 1 or semantic.get("target_id") != "celecoxib":
        return failures + ["semantic_review: Celecoxib semantic review schema/target is missing"]
    entries = semantic.get("checks", [])
    by_id = {row.get("id"): row for row in entries if isinstance(row, dict)}
    if set(by_id) != set(REQUIRED_SEMANTIC_CHECKS):
        failures.append("semantic_review: required semantic check IDs are missing or unexpected")
    evidence_paths = {x.get("path") for x in bundle.get("evidence", []) if isinstance(x, dict)}
    evidence_paths.update(x.get("path") for x in bundle.get("target_evidence", []) if isinstance(x, dict))
    figure_paths = {x.get("path") for x in bundle.get("figures", []) if isinstance(x, dict)}
    figure_entries = {x.get("path"): x for x in bundle.get("figures", []) if isinstance(x, dict)}
    for check_id in REQUIRED_SEMANTIC_CHECKS:
        row = by_id.get(check_id)
        if not row:
            continue
        excerpt = row.get("report_excerpt")
        if not isinstance(excerpt, str) or len(excerpt.strip()) < 30 or _norm(excerpt) not in _norm(text):
            failures.append(f"semantic_review:{check_id}: actual report excerpt is missing")
        if row.get("status") != "PASS":
            failures.append(f"semantic_review:{check_id}: must be reviewed PASS; pending/claimed status is not accepted")
        if row.get("manually_verified") is not True or not row.get("reviewer_id") or not row.get("review_method"):
            failures.append(f"semantic_review:{check_id}: actual semantic review requires reviewer identity, method, and explicit completion")
        paths = row.get("evidence_paths", [])
        if not isinstance(paths, list) or not paths:
            failures.append(f"semantic_review:{check_id}: evidence paths are required")
        for path in paths if isinstance(paths, list) else []:
            if path not in evidence_paths and path not in figure_paths:
                failures.append(f"semantic_review:{check_id}: evidence is not linked in report bundle: {path}")
                continue
            try:
                candidate = Path(path)
                if candidate.is_absolute() or ".." in candidate.parts:
                    raise ValueError("path must stay repository relative")
                resolved = (repo_root / candidate).resolve()
                if not resolved.is_relative_to(repo_root.resolve()):
                    raise ValueError("path escapes repository")
                if not resolved.is_file():
                    failures.append(f"semantic_review:{check_id}: evidence file is absent: {path}")
                elif path in figure_entries and hashlib.sha256(resolved.read_bytes()).hexdigest() != figure_entries[path].get("sha256"):
                    failures.append(f"semantic_review:{check_id}: figure hash differs from bundle: {path}")
            except (OSError, ValueError) as exc:
                failures.append(f"semantic_review:{check_id}: cannot verify evidence path {path}: {exc}")
        if check_id == "figure_axis_caption_review":
            visual = row.get("visual_inspection", {})
            if not isinstance(visual, dict) or not visual.get("reviewer_id") or not all(
                    visual.get(k) is True for k in ("axes_checked", "legend_checked", "caption_checked")):
                failures.append("semantic_review:figure_axis_caption_review: actual visual inspection of axes, legend, and caption is required")
            visual_path = visual.get("figure_path") if isinstance(visual, dict) else None
            if visual_path not in figure_paths or visual_path not in paths:
                failures.append("semantic_review:figure_axis_caption_review: reviewed figure must be indexed in bundle")
            caption = visual.get("caption_excerpt") if isinstance(visual, dict) else None
            if not isinstance(caption, str) or len(caption.strip()) < 10 or _norm(caption) not in _norm(text):
                failures.append("semantic_review:figure_axis_caption_review: checked caption excerpt must occur in report")
        if not row.get("reviewer_notes") or len(str(row.get("reviewer_notes"))) < 30:
            failures.append(f"semantic_review:{check_id}: review rationale must explain the decision")
    return failures
