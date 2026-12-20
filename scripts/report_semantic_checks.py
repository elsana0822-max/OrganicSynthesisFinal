"""Target-specific relationship checks for the Celecoxib report.

These checks validate explicit report-table relationships against the saved
evidence contract. They do not prove reaction mechanism or citation truth.
Those items remain an explicit human review requirement.
"""
from __future__ import annotations

import re
from pathlib import Path
import hashlib
from evidence_paths import EvidencePathError, evidence_path, evidence_sha256

REQUIRED_SEMANTIC_CHECKS = (
    "s02_connectivity", "s02_mechanism", "s01_accessibility_scope",
    "atom_index_convention", "physical_state_vs_temperature",
    "askcos_amount_semantics", "epi_five_species_mp_bp",
    "drfp_model_and_rf_settings", "mopac_attempt_binding",
    "mopac_reactive_charges", "structure_substitution", "stoichiometric_base",
    "chemical_species_identity", "rdkit_distance_interpretation", "pka_solvent_scope",
    "epi_solubility_and_salt", "reference_metadata", "figure_axis_caption_review",
    "drfp_visual_review", "stage_integrated_discussion", "integrated_conclusion_consistency",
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

# E03 selected attempt, MOPAC one-based atom IDs and net partial charges (e).
MOPAC_REACTIVE_CHARGES_E03 = {
    ("4-methylacetophenone", "alpha carbon", "1"): "-0.659809",
    ("4-methylacetophenone", "carbonyl carbon", "2"): "0.658777",
    ("ethyl trifluoroacetate", "carbonyl carbon", "4"): "0.587136",
    ("diketone", "aryl-side carbonyl", "6"): "0.652541",
    ("diketone", "cf3-side carbonyl", "9"): "0.560169",
    ("hydrazine", "terminal nitrogen", "1"): "-0.430976",
    ("hydrazine", "aryl-bound nitrogen", "2"): "-0.324624",
}

def _norm(value: str) -> str:
    """Normalize typography and equivalent Korean/English chemistry labels.

    This is used for lexical matching only; it does not make a chemical claim
    valid without the relationship checks below.
    """
    value = value.translate(str.maketrans({"\u2212": "-", "\u2013": "-", "\u2014": "-", "\uFE63": "-", "\uFF0C": ","}))
    value = re.sub(r"(?<=\d),(?=\d{3}(?:\D|$))", "", value)
    value = re.sub(r"\s+", " ", value).strip().casefold()
    for alias in ("\uC124\uD3F0\uC544\uB9C8\uC774\uB4DC", "\uC124\uD3F0\uC544\uBBF8\uB4DC", "\uC220\uD3F0\uC544\uB9C8\uC774\uB4DC", "\uC220\uD3F0\uC544\uBBF8\uB4DC"):
        value = value.replace(alias, "sulfonamide")
    return value


def _sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?。])\s+|\n+", text) if part.strip()]


def _has_any(text: str, choices: tuple[str, ...]) -> bool:
    value = _norm(text)
    return any(_norm(item) in value for item in choices)


def misstates_stoichiometric_base(sentence: str) -> bool:
    """Reject explicit affirmative catalyst assignments, not the word itself."""
    s = _norm(sentence)
    if not ("s01" in s or "claisen" in s) or not _has_any(s, (
            "sodium ethoxide", "naoet", "sodium 1.4", "소듐 에톡사이드", "나트륨 에톡사이드")):
        return False
    # Keep the negation local to each claim; an unrelated correct clause
    # must not automatically excuse an incorrect catalyst assignment.
    pattern = (r"(?:단순\s*)?촉매(?:로(?:서|만)?\s*(?:사용|작용|기능|투입|간주|쓰였|쓰이|썼)|"
               r"량(?:으로\s*(?:사용|투입)|만\s*(?:사용|투입))|이다|였다|이며|라고\s*(?:설명|간주))"
               r"|(?:\bas\s+(?:a\s+)?|\b(?:is|was|are|were)\s+(?:a\s+)?)"
               r"(?:(?:simple|mere|base|only|ordinary)\s+)*catalyst\b"
               r"|\b(?:used|added|charged|employed)\s+(?:in\s+)?(?:a\s+)?catalytic amount\b")
    for match in re.finditer(pattern, s):
        before = s[max(0, match.start()-35):match.start()]
        after = s[match.end():match.end()+30]
        if re.search(r"(?:\bnot\s+(?:(?:merely|only|used|employed|added|regarded)\s+)*|rather than\s+|instead of\s+)$", before):
            continue
        if re.match(r"\s*(?:하지\s*않|하지\s*못|된\s*것(?:이|은|도)?\s*아니|한\s*것(?:이|은|도)?\s*아니|되지\s*않|한\s*것(?:이|은|도)?\s*없|했다고\s*(?:볼\s*수\s*없|보기\s*어렵)|지\s*않|으로\s*보기\s*어렵)", after):
            continue
        return True
    return False


def _number_present(text: str, value: str) -> bool:
    normalized_text = _norm(text)
    normalized_value = _norm(value)
    return re.search(rf"(?<![\d.]){re.escape(normalized_value)}(?![\d.])", normalized_text) is not None


def _numeric_values(text: str) -> list[float]:
    return [float(value.replace(",", "")) for value in
            re.findall(r"(?<![\w])[-+]?\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?", text)]


def _contains_number_near(text: str, expected: float, tolerance: float = 0.0001) -> bool:
    return any(abs(value - expected) <= tolerance for value in _numeric_values(text))


def check_report_completeness(text: str, table_rows: list[list[str]], facts: dict) -> list[str]:
    """Require the data-bearing rows promised by current Celecoxib facts.

    This checks coverage and row association, not chemical interpretation. The
    semantic review still requires a human for mechanistic and visual judgment.
    """
    failures: list[str] = []
    rows = [" | ".join(str(cell) for cell in row) for row in table_rows]
    normalized_rows = [_norm(row) for row in rows]
    compact_text = re.sub(r"\s+", "", _norm(text))

    # All five alternative AiZynthFinder disconnections must be represented in
    # a route-comparison table with row-local information beyond the route ID.
    route_requirements = {
        "AIz-R01": ("diketone", "stock", "hydrazine", "β-diketone", "beta-diketone"),
        "AIz-R02": ("enol", "tautomer", "keto", "diketone"),
        "AIz-R03": ("compressed", "three-precursor", "one-step", "acetophenone", "ethyl trifluoroacetate"),
        "AIz-R04": ("fluoro", "fluoride", "n-arylation", "arylation"),
        "AIz-R05": ("bromo", "bromide", "n-arylation", "arylation"),
    }
    for route_id, markers in route_requirements.items():
        route_rows = [row for row in normalized_rows if route_id.casefold() in row.casefold()]
        if not route_rows or not any(_has_any(row, markers) for row in route_rows):
            failures.append(f"route_completeness:{route_id}: route ID and its candidate-specific precursor/disconnection rationale must appear together in a table row")

    # Both verified forward transformations are literal evidence, not a
    # paraphrased two-step summary.
    for step in facts.get("route", {}).get("route_interpretation", {}).get("expanded_forward_steps", []):
        step_id = str(step.get("step_id", ""))
        reaction = re.sub(r"\s+", "", str(step.get("reaction_smiles", "")))
        if not step_id or not reaction or step_id.casefold() not in compact_text or reaction.casefold() not in compact_text:
            failures.append(f"forward_reaction_smiles:{step_id or 'unknown'}: exact verified forward reaction SMILES is missing from the report body")

    # Every one of the 4 x 3 model outputs must be individually identifiable
    # by step, model, rank, and that candidate's own score in a report table.
    groups = facts.get("conditions", [])
    for group in groups:
        step_id = str(group.get("step_id", ""))
        model = str(group.get("model_id", "")).casefold()
        for candidate in group.get("candidates", []):
            rank = candidate.get("rank")
            score = candidate.get("score")
            score_name = str(candidate.get("score_name", "score")).casefold()
            candidate_rows = []
            for raw, row in zip(rows, normalized_rows):
                cells = [cell.strip() for cell in raw.split("|")]
                rank_cell = any(re.fullmatch(rf"(?:rank\s*)?{rank}(?:st|nd|rd|th|위)?", _norm(cell)) for cell in cells)
                has_rank = rank_cell or re.search(rf"\b(?:rank|순위)\s*{rank}\b|\b{rank}(?:st|nd|rd|th)\b|{rank}위", row) is not None
                model_present = model in row or (model.startswith("askcos") and "askcos" in row)
                if (step_id.casefold() in row and model_present and has_rank and
                        score_name in row and _contains_number_near(raw, float(score), 0.00015)):
                    candidate_rows.append(raw)
            if not candidate_rows:
                failures.append(f"condition_candidate_completeness:{step_id}:{model}:rank{rank}: candidate must be individually tabulated with its own {score_name} score")
                continue
            if model.startswith("askcos"):
                temperature = candidate.get("temperature_original")
                temperature_c = float(temperature) - 273.15 if temperature is not None else None
                amt_agents = [agent for agent in candidate.get("agents", [])
                              if agent.get("amt") is not None]
                row = candidate_rows[0]
                if temperature is None or not _contains_number_near(row, float(temperature), 0.015):
                    failures.append(f"condition_candidate_completeness:{step_id}:askcos:rank{rank}: raw Kelvin temperature is missing")
                if temperature_c is None or not _contains_number_near(row, temperature_c, 0.03):
                    failures.append(f"condition_candidate_completeness:{step_id}:askcos:rank{rank}: Celsius conversion is missing or mismatched")
                if not amt_agents or not any(_contains_number_near(row, float(agent["amt"]), 0.002)
                                             for agent in amt_agents):
                    failures.append(f"condition_candidate_completeness:{step_id}:askcos:rank{rank}: raw amt field is missing")

    # Existing exact-value checks cover the paired six-compound MOPAC table,
    # seven reaction-center charges, five EPI MP/BP rows, and DRFP settings.
    # Here ensure the complete DRFP data-flow and support counts are visible,
    # so a short overview cannot pass on metrics alone.
    drfp_text = _norm(text)
    for token in ("36564", "12188", "11955", "9564", "2391", "95", "14",
                  "0.274194", "0.386207"):
        if not _number_present(drfp_text, token):
            failures.append(f"drfp_completeness: dataset flow, reaction-family support, or target similarity value {token} is absent")
    for metric in ("19.9857", "23.8306", "0.0782", "20.9479", "24.8301", "-0.0007"):
        # Accept source precision as well as a correctly rounded display value.
        if not _contains_number_near(drfp_text, float(metric), 0.0001):
            failures.append(f"drfp_completeness: model/baseline metric {metric} is absent")
    if not (_has_any(drfp_text, ("official split", "공식 split", "공식 분할")) and
            _has_any(drfp_text, ("identical", "duplicate", "leakage", "중복", "누출")) and
            _has_any(drfp_text, ("internal holdout", "내부 holdout", "내부 홀드아웃"))):
        failures.append("drfp_completeness: explain the duplicated official split and the separately evaluated internal holdout")
    mopac_labels = _norm(" ".join(rows))
    if not ("homo" in mopac_labels and "lumo" in mopac_labels and "gnorm" in mopac_labels and
            _has_any(mopac_labels, ("heat of formation", "Δhf", "생성열")) and
            _has_any(mopac_labels, ("kcal/mol", "kcal mol")) and "ev" in mopac_labels):
        failures.append("mopac_completeness: the six-compound E02/E03 table must label heat of formation, HOMO, LUMO, gap, GNORM, and their units")
    if not (_has_any(drfp_text, ("hcl", "hydrogen chloride", "염화수소")) and
            _has_any(drfp_text, ("e02 retained", "e02 result retained", "earlier result retained",
                                 "experiment02 결과를 유지", "기존 e02 결과를 유지", "재계산하지 않",
                                 "not retried", "not recalculated"))):
        failures.append("mopac_completeness: state that HCl's selected value is retained from E02 and was not a new retry")

    epi = facts.get("epi_suite", {}).get("celecoxib_experiment06", {}).get("predicted_properties", {})
    log_kow = epi.get("log_kow", {}).get("value")
    vapor = epi.get("vapor_pressure_25c", [])
    if log_kow is not None and not any("celecoxib" in row and "kowwin" in row and
                                       _contains_number_near(row, float(log_kow), 0.005)
                                       for row in normalized_rows):
        failures.append("epi_completeness: Celecoxib KOWWIN log Kow estimate is absent from a paired row")
    vapor_mm = next((item.get("value") for item in vapor if item.get("unit", "").casefold() == "mm hg"), None)
    if vapor_mm is not None and not any("celecoxib" in row and "mm hg" in row and
                                        _contains_number_near(row, float(vapor_mm), max(1e-12, abs(float(vapor_mm))*0.03))
                                        for row in normalized_rows):
        failures.append("epi_completeness: Celecoxib 25 °C vapor-pressure estimate and unit are absent from a paired row")
    return failures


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
    # Methods, settings and metrics may be in separate adjacent paragraphs/tables.
    # Restrict to the dedicated yield section when present, rather than force all
    # fields into a single artificial sentence containing the model name.
    rf_section = re.search(r"(?ms)^#{1,6}\s+수율 모델 성능과 적용 범위\s*\n(.*?)(?=^#{1,6}\s|\Z)", text)
    rf_text = _norm(rf_section.group(1) if rf_section else " ".join(rf_lines))
    for token in ("experiment05", "jablonkagroup/uspto_yield", "6dc5f59536eb7fa882bce73f3e3361452a2d2da0",
                  "36564", "11955", "9564", "2391", "drfp 2048", "radius=3", "min_radius=0", "rings=true",
                  "120", "20", "3", "sqrt", "mae", "19.9857", "rmse", "23.8306", "r²", "0.0782",
                  "baseline", "20.9479", "24.8301", "-0.0007"):
        if token not in rf_text:
            failures.append(f"drfp_model_and_rf_settings: Experiment05 Random Forest section is missing required setting/result {token}")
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

    # Product substitution: CF3 is on pyrazole C3, not on the para position of
    # the p-tolyl phenyl ring. A sentence that explicitly corrects the wrong
    # description is allowed; a positive structure assignment is not.
    for sentence in _sentences(text):
        s = _norm(sentence)
        wrong_substitution = re.search(r"(?:p[- ]?)?cf3[- ]phenyl|4[- ]\(trifluoromethyl\)phenyl|para[- ]trifluoromethylphenyl|파라[- ]?(?:cf3|트리플루오로메틸)[- ]?페닐|p[- ]?cf3[- ]?페닐", s)
        if wrong_substitution and ("celecoxib" in s or "pyrazole" in s or "product" in s):
            prefix = s[max(0, wrong_substitution.start() - 55):wrong_substitution.start()]
            if not re.search(r"\bnot\b|incorrect|wrong|misassign|아니|아닌|오류|잘못", prefix):
                failures.append("structure_substitution: CF3 is assigned to para-CF3-phenyl rather than pyrazole C3")
                break
    structure_rows = [r for r in joined_rows if "celecoxib" in r or "product" in r or "생성물" in r]
    if not any("n1" in r and _has_any(r, ("4-sulfamoylphenyl", "sulfamidophenyl", "sulfamoylphenyl")) and
               "c3" in r and "cf3" in r and "c5" in r and _has_any(r, ("p-tolyl", "4-methylphenyl"))
               for r in structure_rows):
        failures.append("structure_substitution: a row must bind N1/sulfamoylphenyl, C3/CF3, and C5/p-tolyl in Celecoxib")

    # Sodium is used at 1.4 equivalents in the literature preparation of
    # sodium ethoxide. Avoid reducing this to a catalytic-base description.
    for sentence in _sentences(text):
        if misstates_stoichiometric_base(sentence):
            failures.append("stoichiometric_base: the literature 1.4-equivalent sodium/base charge is described as a simple catalyst")
            break
    if not any("s01" in r and "1.4" in r and _has_any(r, ("stoichiometric", "화학량론적"))
               for r in joined_rows):
        failures.append("stoichiometric_base: S01 literature sodium/base charge must be shown as 1.4 equivalents, not a catalytic amount")

    # Verify names against the explicit structures in the condition tables.
    species_pairs = (
        ("ccocc", "diethyl ether"),
        ("coc(c)(c)c", "mtbe"), ("co", "methanol"), ("cco", "ethanol"),
        ("ccoc(=o)c", "ethyl acetate"), ("cc(=o)o", "acetic acid"),
    )
    wrong_names = {
        "ccocc": ("methanol", "ethanol", "mtbe", "methyl tert-butyl ether", "메탄올", "에탄올", "메틸 tert-부틸 에테르"),
        "coc(c)(c)c": ("diethyl ether", "methanol", "ethanol", "디에틸 에테르", "메탄올", "에탄올"),
        "co": ("diethyl ether", "mtbe", "ethanol", "ethyl acetate", "acetic acid", "디에틸 에테르", "에탄올", "에틸 아세테이트", "아세트산"),
        "cco": ("diethyl ether", "mtbe", "methanol", "ethyl acetate", "acetic acid", "디에틸 에테르", "메탄올", "에틸 아세테이트", "아세트산"),
        "ccoc(=o)c": ("acetic acid", "ethanol", "diethyl ether", "아세트산", "에탄올", "디에틸 에테르"),
        "cc(=o)o": ("ethyl acetate", "ethanol", "diethyl ether", "에틸 아세테이트", "에탄올", "디에틸 에테르"),
    }
    for raw_row, row in zip(rows, joined_rows):
        cells_compact = [re.sub(r"\s+", "", cell) for cell in raw_row]
        for smiles, _ in species_pairs:
            token = re.sub(r"\s+", "", smiles)
            if not any(cell == token or cell.startswith(token + "(") for cell in cells_compact):
                continue
            if any(re.search(rf"(?<![a-z]){re.escape(_norm(name))}(?![a-z])", row)
                   for name in wrong_names.get(smiles, ())) and not _is_corrective(row):
                failures.append(f"chemical_species_identity: SMILES/name pairing is inconsistent for {smiles}")
                break
        if "[cl-]" in row and _has_any(row, ("hcl", "hydrogen chloride", "[clh]")) and not _is_corrective(row):
            failures.append("chemical_species_identity: chloride anion is conflated with neutral HCl")
        if ("[clh]" in row or re.search(r"(?<![a-z])cl(?![a-z])", row)) and \
                _has_any(row, ("chloride ion", "chlorine radical", "염화 이온", "염소 라디칼")) and \
                not (_has_any(row, ("not chloride", "not a chloride", "not radical", "염화 이온이 아니", "라디칼이 아니")) or _is_corrective(row)):
            failures.append("chemical_species_identity: neutral Cl/[ClH] graph is promoted to chloride/radical without evidence")

    # ASKCOS `amt` is a raw model field; it is not experimental equivalents.
    for row in joined_rows:
        has_amt = "askcos" in row and re.search(r"\b(?:amt|amount)\b", row)
        if has_amt and re.search(r"\b(?:eq|equiv|equivalents?|당량)\b", row):
            if not _has_any(row, ("not experimental", "not validated", "not equivalent", "not be called equivalents",
                                  "does not mean equivalent", "not stoichiometric", "실험 당량 아님",
                                  "검증된 당량 아님", "당량이라고 부를 수 없", "단위 미확인")):
                failures.append("askcos_amount_semantics: raw ASKCOS amt/amount is labeled as experimental equivalents")
                break

    # The selected E03 reactive-center charge mapping is an explicit structured
    # requirement. Values, atom IDs, compound, and attempt must share a row.
    charge_aliases = {
        "4-methylacetophenone": ("4-methylacetophenone", "4-map"),
        "ethyl trifluoroacetate": ("ethyl trifluoroacetate", "etfa"),
        "diketone": ("diketone", "β-diketone", "beta-diketone"),
        "hydrazine": ("hydrazine",),
    }
    for (substance, site, atom_id), charge in MOPAC_REACTIVE_CHARGES_E03.items():
        aliases_for_row = charge_aliases[substance]
        candidates = [r for r in joined_rows if any(alias in r for alias in aliases_for_row)
                      and ("e03" in r or "experiment03" in r or "follow-up" in r or "후속" in r)]
        atom_marked = [r for r in candidates if re.search(rf"(?:mopac\s*)?(?:atom|원자|id)\s*{atom_id}\b", r)]
        site_marked = [r for r in atom_marked if _has_any(r, tuple(site.split("-")) + (site,))]
        if not any(_number_present(r, charge) and _has_any(r, ("charge", "partial charge", "전하"))
                   for r in site_marked):
            failures.append(f"mopac_reactive_charges: E03 {substance} {site} must bind MOPAC atom {atom_id} to {charge} e in one row")
    suspect_charges = ("-0.265", "0.732", "0.730", "0.674", "-0.641", "-0.508")
    for row in joined_rows:
        if _has_any(row, ("mopac", "partial charge", "전하")) and any(_number_present(row, value) for value in suspect_charges):
            if not _has_any(row, ("unverified", "incorrect", "wrong", "미확인", "오류", "잘못")):
                failures.append("mopac_reactive_charges: known unverified charge value appears as a result")
                break

    # RDKit C5 is the aryl-side carbonyl and C8 is the CF3-side carbonyl.
    for row in joined_rows:
        if "s02" not in row or "diketone" not in row and "β-diketone" not in row and "beta-diketone" not in row:
            continue
        if ("c5" in row and _has_any(row, ("cf3-side", "cf3 side"))) or \
                ("c8" in row and _has_any(row, ("aryl-side", "aryl side"))):
            failures.append("rdkit_atom_mapping: S02 aryl-side/C5 and CF3-side/C8 assignments are reversed")
            break
    for sentence in _sentences(text):
        s = _norm(sentence)
        if _has_any(s, ("distance", "거리")) and _has_any(s, ("shorter", "짧은", "짧을수록")) and \
                _has_any(s, ("easier access", "more accessible", "접근이 쉽", "접근 용이")):
            if not _has_any(s, ("not", "아니", "아님", "반대", "혼잡")):
                failures.append("rdkit_distance_interpretation: shorter nearest-neighbor distance is treated as easier access")
                break

    # pKa values from different solvents are not directly comparable without
    # an explicit solvent-specific caveat.
    solvent_names = ("water", "aqueous", "dmso", "acetonitrile", "thf", "ethanol", "methanol", "물", "수용액")
    for sentence in _sentences(text):
        s = _norm(sentence)
        present = [name for name in solvent_names if name in s]
        if len(present) >= 2 and _has_any(s, ("pka", "pkₐ")) and \
                _has_any(s, ("higher", "lower", "more acidic", "less acidic", "greater acidity", "더 강한 산", "산성이 더", "높다", "낮다")):
            if not _has_any(s, ("not directly comparable", "cannot be directly compared", "solvent-dependent",
                                "different solvent scales", "직접 비교할 수 없", "직접 비교 불가", "용매 의존")):
                failures.append("pka_solvent_scope: pKa values in different solvents are compared without a scope caveat")
                break

    # Celecoxib water solubility and logS are paired outputs; EPI free-base
    # estimates must not be assigned to the hydrochloride salt.
    if not any("celecoxib" in r and "wskowwin" in r and _number_present(r, "4.341") and
               _number_present(r, "-4.944") for r in joined_rows):
        failures.append("epi_solubility_and_salt: Celecoxib WSKOWWIN 4.341 mg/L and dimensionless logS -4.944 must be paired")
    if any(_has_any(row, ("hydrazine hydrochloride", "hydrochloride salt", "hydrazine hcl")) and
           any(_number_present(row, value) for value in ("131.93", "351.92")) and not _is_corrective(row)
           for row in joined_rows):
        failures.append("epi_solubility_and_salt: hydrazine free-base MP/BP is assigned to hydrochloride")
    if any("celecoxib" in row and _has_any(row, ("solubility", "wskow", "water solubility")) and
           any(_number_present(row, value) for value in ("8063", "1388", "258800")) and not _is_corrective(row)
           for row in joined_rows):
        failures.append("epi_solubility_and_salt: an unverified solubility value is assigned to Celecoxib")
    if not any("4-sulfamidophenylhydrazine" in r and "free base" in r and
               _number_present(r, "131.93") and _number_present(r, "351.92") for r in joined_rows):
        failures.append("epi_solubility_and_salt: hydrazine EPI estimate must be labeled as free base")

    # Bibliographic fields are checked together to prevent an incorrect or
    # abbreviated citation from silently passing as the primary source.
    citation_line_ok = False
    for line in text.splitlines():
        citation_line = _norm(line)
        has_pages = re.search(r"\b138\s*[-–—]\s*146\b", citation_line) is not None
        has_volume = bool(re.search(r"(?:volume\s*)?6\s*,?\s*(?:pages?\s*)?138\s*[-–—]\s*146", citation_line))
        if (all(_norm(item) in citation_line for item in (
                "scholtz", "riley", "improved batch and flow syntheses",
                "reaction chemistry & engineering", "2021", "10.1039/d0re00346h"))
                and has_pages and has_volume):
            citation_line_ok = True
            break
    if not citation_line_ok:
        failures.append("reference_metadata: primary Celecoxib synthesis citation lacks verified author/title/journal/year/volume/pages/DOI fields")

    lines = text.splitlines()
    conclusion_start = next((i for i, line in enumerate(lines)
                             if _has_any(line, ("## 결론", "## conclusion"))), len(lines))
    conclusion = "\n".join(lines[conclusion_start:])
    for sentence in _sentences(conclusion):
        if any(_number_present(_norm(sentence), value) for value in suspect_charges + ("8063", "1388", "258800")) and \
                not _has_any(sentence, ("unverified", "incorrect", "not adopted", "미확인", "오류", "사용하지 않")):
            failures.append("integrated_conclusion_consistency: a known incorrect/unverified value is repeated as a conclusion")
            break

    return failures


def check_automatic_report(text, table_rows, facts, repo_root):
    """Verify regenerated exhibits; preserve contradiction detection, not old
    row-local duplicate-token rules. Human review assesses interpretation."""
    from report_evidence_tables import verify_rendered
    failures = verify_rendered(text, table_rows, facts, repo_root)
    contradiction_signals = (
        "reversed", "positive S02", "are assigned to the S01", "incorrectly assigned",
        "is labeled liquid", "is labeled as", "is assigned to para", "described as a simple catalyst",
        "is inconsistent for", "is conflated", "is promoted", "known unverified charge",
        "treated as easier access", "without a scope caveat", "is assigned to hydrochloride",
        "an unverified solubility", "repeated as a conclusion",
    )
    # This list selects contradiction findings from the legacy checker, not
    # format or coverage findings that the source-derived exhibits replace.
    failures += [x for x in check_celecoxib_report(text, table_rows)
                 if any(signal in x for signal in contradiction_signals)]
    return list(dict.fromkeys(failures))


def analysis_review_findings(text):
    """Advisory topic coverage for prose, not a certification or exact-string gate."""
    topics = {
        "선정 이유와 연구 질문": [("COX-2", "cox-2"), ("연구 질문", "핵심 질문", "목적", "목표")],
        "모델과 연구 방법": [("SynthEx", "synthex"), ("재현성", "비교", "하네스", "OpenCode", "Pi", "Feynman")],
        "합성 경로와 반응 메커니즘": [("Claisen", "claisen", "클라이젠"), ("탈수", "dehydration"), ("R02", "r02"), ("R03", "r03"), ("R04", "r04"), ("R05", "r05")],
        "S01 조건 및 물성 검토": [("고체", "solid"), ("당량", "화학량론"), ("문헌",)],
        "S02 조건 및 물성 검토": [("염산염", "hydrochloride"), ("자유염기", "자유 염기", "free base", "유리염기"), ("문헌",), ("ethyl acetate", "에틸 아세테이트", "아세트산 에틸", "CCOC(C)=O")],
        "수율 모델 성능과 적용 범위": [("중복", "누출"), ("XGBoost", "xgboost"), ("Buchwald", "Hartwig", "BH"), ("표준화", "scaler"), ("유사도", "도메인"), ("699", "범위 밖"), ("fingerprint", "지문", "핑거프린트")],
        "MOPAC 전자구조 분석": [("GNORM", "gnorm"), ("수렴",), ("전하",), ("HCl", "hcl", "염화수소"), ("pKa", "pKₐ", "산성도"), ("염기", "enolate", "탈양성자화"), ("DMSO", "같은 용매", "동일 용매")],
        "구조 시각화와 반응 중심 접근성": [("Discovery Studio", "discovery studio"), ("RDKit", "rdkit"), ("차폐", "혼잡"), ("선택성", "한계"), ("conformer", "컨포머", "배좌"), ("중앙값", "median")],
        "종합 논의": [("S01", "s01"), ("S02", "s02"), ("한계", "불확실"), ("전자구조", "전하", "HOMO", "MOPAC"), ("접근성", "RDKit", "차폐", "입체"), ("우선", "선호", "채택", "후보 선택")],
    }
    sections = re.split(r"(?m)^##\s+(.+?)\s*$", text)
    by_heading = dict(zip(sections[1::2], sections[2::2]))
    findings = [heading+": 검토할 해석 주제 — "+"/".join(group)
            for heading, groups in topics.items() for group in groups
            if not any(term.casefold() in by_heading.get(heading,"").casefold() for term in group)]
    # These are review topics, not hard requirements to repeat facts or use
    # exact words. Cite the shared yield decision once in its primary section.
    route = by_heading.get("합성 경로와 반응 메커니즘", "")
    if not any(re.search(r"R0[45]", sentence, re.I) and re.search(r"(?:동일|공통|같은|공유).{0,35}(?:pyrazole|피라졸)|(?:pyrazole|피라졸).{0,35}(?:동일|공통|같은|공유)", sentence, re.I)
               for sentence in re.split(r"(?<=[.!?])\s+", route)):
        findings.append("합성 경로: R04/R05의 동일 pyrazole 전구체와 F/Br 차이를 의미상 비교했는지 검토")
    if not all(v in text for v in ("4.10", "4.11")):
        findings.append("EPI: 관찰 실행 v4.10과 EPA 배포 v4.11 구분을 한 곳에서 검토")
    if not re.search(r"AI\s*수율|미산출|미채택|null", by_heading.get("수율 모델 성능과 적용 범위", ""), re.I):
        findings.append("수율: 단계 및 총 수율 미채택 판단을 수율 절에서 검토(다른 절에 반복할 필요 없음)")
    # Meaning-review prompts, not additional gates or a quota of words.
    # Check multiple distinct pieces of evidence in the responsible section;
    # adding the missing word alone does not demonstrate a scientific argument.
    targeted = [
        ("모델과 연구 방법", ("MCTS","Monte Carlo","몬테카를로"), ("template","템플릿"), ("OpenCode",), ("Pi",), ("Feynman",), ("미실행","수행하지","비교하지","비교 불가"), "목표→stock 탐색 방식 및 실제 harness 확인/동일 모델 비교 미실행"),
        ("S02 조건 및 물성 검토", ("0.08",), ("저용해","용해성","용해도"), ("ethyl acetate","아세트산 에틸","에틸 아세테이트"), ("분리","workup","work-up"), "염산염의 ethanol 저용해성에 따른 문헌 농도 선택과 ethyl acetate 분리 개선"),
        ("수율 모델 성능과 적용 범위", ("milligram","밀리그램"), ("HCl","[ClH]","염산염"), ("CalculatedYield",), ("TextMinedYield",), ("산술평균","산술 평균","arithmetic mean"), ("특허","patent"), ("699","범위 밖"), "Yield-BERT 실제 checkpoint/염산염 없는 S02 입력, DRFP label 평균과 699행 제외를 누출과 구분"),
        ("MOPAC 전자구조 분석", ("78.4",), ("재시도","후속"), ("HCl","염화수소"), ("DMSO","같은 용매","동일 용매"), "COSMO 유전율 및 HCl 재시도에서 E02 유지 이유와 동일 용매 산성도 해석"),
        ("구조 시각화와 반응 중심 접근성", ("4-MAP","메틸아세토페논","methylacetophenone"), ("ETFA","ethyl trifluoroacetate"), ("4.758","alpha_C","α-C"), ("3.052","3.053","ester carbonyl","에스터 카보닐"), "S01 α-C/ETFA 자체 접근성 자료와 DS 세 구조에서 실제 관찰한 배치(수치 전수 반복 불필요)"),
        ("S01 조건 및 물성 검토", ("MTBE",), ("NaOMe","methoxide","메톡사이드"), ("THF",), ("NaH",), ("알콕시","교환","transesterification","에스터 교환"), ("우선","검토","후보"), "두 rank3 후보의 산중화/강염기·친핵성·용매 및 물성 비교"),
        ("S02 조건 및 물성 검토", ("에탄올","ethanol"), ("양성자화","protonation","친핵성 감소"), ("탈수","평형"), ("고체","solid","MP보다 낮","MP 이하"), ("분리","work-up"), "EtOH 공통성, 온도/염형, 산 활성화와 N 양성자화, 물, 순물질 MP 및 문헌 분리 개선"),
        ("S02 조건 및 물성 검토", ("log Kow","logKow","분배"), ("logS","log S","수용해도"), ("증기압","vapor pressure"), ("끓는점","BP","boiling"), "Celecoxib EPI 물성의 의미와 분리/실측 한계"),
        ("수율 모델 성능과 적용 범위", ("MAE",), ("RMSE",), ("R²","R2"), ("SMARTS","반응군"), ("Tanimoto","타니모토"), ("그림","그래프"), "두 DRFP 그림의 막대/주석 및 반응군 표본 수·최대 유사도 해석"),
        ("MOPAC 전자구조 분석", ("4-MAP","메틸아세토페논"), ("ETFA","트리플루오로아세테이트"), ("pKa","pKₐ","산성도"), ("methanol","메탄올"), ("enolate","엔올레이트"), ("탈양성자화",), "S01 전하/동일 용매 pKa와 염기 선택·생성물 탈양성자화의 연결"),
        ("구조 시각화와 반응 중심 접근성", ("C5","aryl-side","aryl"), ("C8","CF3","CF₃"), ("N0",), ("N1",), ("양방향","두 방향","방향별"), ("차폐",), "2.5 Å 기준 aryl/CF3 양방향 및 N0/N1의 상대적 차폐·최소값 구분"),
    ]
    for heading, *groups, question in targeted:
        body = by_heading.get(heading,"").casefold()
        if not all(any(term.casefold() in body for term in group) for group in groups):
            findings.append(heading+": 실제 논증 재검토 — "+question)
    if not all(re.search(p, route, re.I) for p in (r"hydrazine|하이드라진|히드라진", r"축합|condensation", r"고리화|고리축합|cycliz", r"탈수|dehydration")):
        findings.append("합성 메커니즘: S02 hydrazine–diketone 축합·고리화·탈수의 기작과 생성물 연결성/실제 공격 순서의 불확실성을 설명")
    model_method = by_heading.get("모델과 연구 방법", "")
    yield_method = by_heading.get("수율 모델 성능과 적용 범위", "")
    if not re.search(r"transformer|트랜스포머|attention|어텐션", model_method, re.I):
        findings.append("모델과 연구 방법: Parrot의 transformer 조건 슬롯 예측 원리 및 선정 이유")
    if not re.search(r"\bBERT\b|트랜스포머|사전학습|pretrain", yield_method + " " + model_method, re.I):
        findings.append("수율 모델: Yield-BERT 반응 SMILES 기반 회귀 원리·선정 이유")
    if not re.search(r"probe.{0,60}(?:비결합|주변|중원자)|(?:비결합|주변).{0,40}중원자", by_heading.get("구조 시각화와 반응 중심 접근성",""), re.I):
        findings.append("구조 접근성: probe와 비결합 중원자 사이 거리의 의미 및 N 자체 위치와 구분")
    discussion = by_heading.get("종합 논의","")
    for step in ("S01","S02"):
        paragraphs = [p for p in re.split(r"\n\s*\n",discussion) if step in p.upper()]
        stage = " ".join(paragraphs).casefold()
        groups = (("문헌","literature"),("조건","condition"),("전자","전하","pka","산성도"),("접근성","차폐","rdkit"),("물성","녹는점","mp"),("우선","채택","검토","후속"))
        if not all(any(term in stage for term in group) for group in groups):
            findings.append("종합 논의: "+step+" 자체 단락에서 조건·문헌·전자/산성도·물성·기하의 상충과 다음 판단을 연결했는지 검토")
    references = by_heading.get("참고문헌", "").casefold()
    if not ("10.1007/s00894-007-0233-4" in references or "stewart" in references or "pm6" in references):
        findings.append("참고문헌: PM6 방법 출처 확인 (자동 pKa 문서와 다름)")
    if not ("10.1021/acs.jcim.0c00025" in references or "etkdg" in references or "rdkit" in references):
        findings.append("참고문헌: RDKit/ETKDG 방법 출처 확인")
    if not ("pubchem" in references or "2662" in references):
        findings.append("참고문헌: Celecoxib 구조 CID 2662 출처(PubChem)를 선정 이유와 연결")
    if not ("fda" in references or "20998" in references or "20-998" in references):
        findings.append("참고문헌: FDA 승인 자료를 선정 이유와 연결(승인/출시 구별)")
    all_prose = " ".join(v for k,v in by_heading.items() if k != "참고문헌")
    if not re.search(r"Scholtz|Riley|SR2021|Scholtz.{0,30}2021", all_prose, re.I):
        findings.append("본문 인용: 문헌 조건·분리율·위치선택성 판단에 SR2021 또는 저자-연도 인용 연결")
    if not re.search(r"Genheden|Wang\s+et al|Schwaller|Probst|Stewart|Reich.{0,20}Bordwell", all_prose, re.I):
        findings.append("본문 인용: 모델/방법 출처를 참고문헌 목록뿐 아니라 해당 설명과 연결")
    return findings

def validate_semantic_review(review: dict, text: str, table_rows: list[list[str]],
                              bundle: dict, repo_root, facts: dict | None = None,
                              bundle_path: Path | None = None, automatic_exhibits: bool = False) -> list[str]:
    if automatic_exhibits:
        failures = check_automatic_report(text, table_rows, facts, repo_root)
    else:
        failures = check_celecoxib_report(text, table_rows)
        if facts is not None:
            failures.extend(check_report_completeness(text, table_rows, facts))
    semantic = review.get("semantic_review")
    if not isinstance(semantic, dict) or semantic.get("schema_version") != 1 or semantic.get("target_id") != "celecoxib":
        return failures + ["semantic_review: Celecoxib semantic review schema/target is missing"]
    entries = semantic.get("checks", [])
    by_id = {row.get("id"): row for row in entries if isinstance(row, dict)}
    if set(by_id) != set(REQUIRED_SEMANTIC_CHECKS):
        failures.append("semantic_review: required semantic check IDs are missing or unexpected")
    run_id = bundle.get("run_id")
    bundle_dir = bundle_path.parent if bundle_path else None
    linked: dict[Path, dict] = {}
    try:
        for key in ("evidence", "target_evidence", "figures"):
            for item in bundle.get(key, []):
                if not isinstance(item, dict) or not isinstance(item.get("path"), str):
                    continue
                resolved = evidence_path(repo_root, run_id, item["path"], bundle_dir)
                expected = item.get("sha256")
                if isinstance(expected, str) and evidence_sha256(resolved, item.get("hash_normalization")) != expected:
                    failures.append(f"semantic_review: source SHA-256 mismatch: {item['path']}")
                linked[resolved] = item
    except (EvidencePathError, OSError, UnicodeError) as exc:
        return failures + [f"semantic_review: evidence path verification failed: {exc}"]
    figure_entries = {path: item for path, item in linked.items()
                      if item in bundle.get("figures", [])}
    figure_paths = set(figure_entries)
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
        resolved_paths = set()
        for raw_path in paths if isinstance(paths, list) else []:
            try:
                resolved = evidence_path(repo_root, run_id, raw_path, bundle_dir)
                resolved_paths.add(resolved)
                if resolved not in linked:
                    failures.append(f"semantic_review:{check_id}: evidence is not linked in report bundle: {raw_path}")
            except (EvidencePathError, OSError, TypeError) as exc:
                failures.append(f"semantic_review:{check_id}: cannot verify evidence path {raw_path}: {exc}")
        if check_id == "figure_axis_caption_review":
            visual = row.get("visual_inspection", {})
            if not isinstance(visual, dict) or not visual.get("reviewer_id") or not all(
                    visual.get(k) is True for k in ("axes_checked", "legend_checked", "caption_checked")):
                failures.append("semantic_review:figure_axis_caption_review: actual visual inspection of axes, legend, and caption is required")
            visual_path = visual.get("figure_path") if isinstance(visual, dict) else None
            try:
                visual_resolved = evidence_path(repo_root, run_id, visual_path, bundle_dir)
            except (EvidencePathError, OSError, TypeError):
                visual_resolved = None
            if visual_resolved not in figure_paths or visual_resolved not in resolved_paths:
                failures.append("semantic_review:figure_axis_caption_review: reviewed figure must be indexed in bundle")
            caption = visual.get("caption_excerpt") if isinstance(visual, dict) else None
            if not isinstance(caption, str) or len(caption.strip()) < 10 or _norm(caption) not in _norm(text):
                failures.append("semantic_review:figure_axis_caption_review: checked caption excerpt must occur in report")
        if check_id == "drfp_visual_review":
            required_drfp_paths = {
                path for path, item in figure_entries.items()
                if item.get("id") in {"drfp_performance", "drfp_domain"}
            }
            visual = row.get("visual_inspection", {})
            reviewed_paths = set()
            for raw_path in visual.get("figure_paths", []) if isinstance(visual, dict) else []:
                try:
                    reviewed_paths.add(evidence_path(repo_root, run_id, raw_path, bundle_dir))
                except (EvidencePathError, OSError, TypeError):
                    pass
            if len(required_drfp_paths) != 2 or not required_drfp_paths.issubset(reviewed_paths):
                failures.append("semantic_review:drfp_visual_review: both indexed DRFP performance/domain figures must be visually reviewed")
            if not isinstance(visual, dict) or not visual.get("reviewer_id") or not all(
                    visual.get(key) is True for key in ("axes_checked", "legend_checked", "captions_checked")):
                failures.append("semantic_review:drfp_visual_review: actual axis, legend, and caption inspection is required")
            if not required_drfp_paths.issubset(resolved_paths):
                failures.append("semantic_review:drfp_visual_review: both reviewed figures must be linked as check evidence")
        if not row.get("reviewer_notes") or len(str(row.get("reviewer_notes"))) < 30:
            failures.append(f"semantic_review:{check_id}: review rationale must explain the decision")
    return failures

