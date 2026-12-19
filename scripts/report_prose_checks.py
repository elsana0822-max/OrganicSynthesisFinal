"""Small, evidence-bound preflight for explicit claims in author prose.
No model calls; no forced repetition of automatic table values. Ambiguous
scientific interpretations remain review items, not string-matching failures.
"""
from __future__ import annotations
import csv
import io
import re
from decimal import Decimal
from report_evidence_tables import HEADINGS, linked


def rounded_equal(value: str, original: float | str) -> bool:
    """Accept rounding at the precision actually displayed, not arbitrary error."""
    v = Decimal(value)
    return abs(v - Decimal(str(original))) <= Decimal(10) ** v.as_tuple().exponent / 2


def check_author_prose(source, facts, root):
    findings = []
    def add(code, line, message, severity="ERROR"):
        findings.append({"code": code, "line": line, "severity": severity, "message": message})
    headings = [(i, m.group(1).strip()) for i, line in enumerate(source.splitlines(), 1)
                if (m := re.match(r"^##\s+(.+?)\s*$", line))]
    if [h for _, h in headings] != list(HEADINGS):
        add("OUTLINE", next((i for i, h in headings if h not in HEADINGS), None),
            "11개 ## 절 제목만 순서대로 사용. 부제목은 일반 문장 또는 굵은 글씨로 작성.")
    outputs = {x["step_id"][-3:].upper(): x["normalized_output"]
               for x in facts["yieldbert"]["raw_outputs"]}
    rec = facts["source_records"]["accessibility"]
    data = linked(root, rec["path"], rec["sha256"]).decode("utf-8-sig")
    medians = {"N0" if x["reactive_site"] == "hydrazine_N_1" else "N1": x["median_nearest_heavy_atom_A"]
               for x in csv.DictReader(io.StringIO(data))
               if x["molecule"] == "4-sulfamidophenylhydrazine"
               and x["reactive_site"] in {"hydrazine_N_1", "hydrazine_N_2"}
               and float(x["path_distance_A"]) == 2.5}
    section = ""
    repeated_rows = 0
    for lineno, line in enumerate(source.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        lower = line.casefold()
        # Scoped raw-output claims only; do not require any number to be repeated.
        if re.search(r"표준화|standardized|raw\s*출력|원출력", lower):
            stages = list(dict.fromkeys(re.findall(r"(?<![A-Za-z0-9])S0[12](?![A-Za-z0-9])", line, re.I)))
            stages = [s.upper() for s in stages]
            nums = re.findall(r"(?<![\d.])0\.00\d+(?![\d.])", line)
            if stages and len(stages) == len(nums) and len(stages) <= 2:
                for step, val in zip(stages, nums):
                    if step in outputs and not rounded_equal(val, outputs[step]):
                        add("YIELDBERT_RAW", lineno,
                            f"{step} 표준화 원출력 {val} ≠ 원본 {outputs[step]:.10g}. 자동 표를 참조하거나 정확히 수정.")
        # Check explicit medians for named, 0-based hydrazine atoms at 2.5 Å.
        if ("hydrazin" in lower or "히드라진" in line or "하이드라진" in line) and re.search(r"2\.5\s*Å", line):
            atoms = list(re.finditer(r"(?<![A-Za-z0-9])N[01](?![A-Za-z0-9])", line, re.I))
            for idx, atom in enumerate(atoms):
                span = line[atom.end():atoms[idx+1].start() if idx+1 < len(atoms) else len(line)]
                v = re.search(r"(?:중앙값|median)[^;\n]{0,35}?(\d+\.\d{2,})\s*Å", span, re.I)
                if v and atom.group().upper() in medians:
                    name = atom.group().upper()
                    if not rounded_equal(v.group(1), medians[name]):
                        add("RDKIT_N_MEDIAN", lineno,
                            f"hydrazine {name} 2.5 Å 중앙값 {v.group(1)} ≠ 원본 {medians[name]} Å. 최소값과 구분.")
        if re.search(r"\bBH\s*\(\s*Bristol[-– ]Myers", line, re.I):
            add("BH_IDENTITY", lineno, "BH는 Buchwald–Hartwig C–N coupling 반응군이며 기업명 약어가 아니다.")
        # Only explicit shared-temperature claims; valid comparisons and
        # explicit absence statements are not forbidden by keyword counts.
        if "parrot" in lower and "askcos" in lower:
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                if re.search(r"(?:두\s*(?:경우|모델)|양\s*모델|모두|공통점)", sentence) and re.search(r"저온|온도|°C", sentence):
                    if re.search(r"모두\s*저온|저온.{0,45}공통점|공통.{0,25}온도|두\s*모델.{0,25}모두.{0,20}(?:온도|°C)|모두.{0,65}제안\s*온도", sentence):
                        if not re.search(r"미제공|제공하지|없|아니|불가|단정", sentence):
                            add("PARROT_TEMPERATURE", lineno, "Parrot 온도 미출력: 두 모델의 공통 저온 조건으로 설명할 수 없다.")
        # Positive inference from a pure-component melting point is not
        # evidence of dissolution. Check the local inference, not all MP text.
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if re.search(r"녹는점|(?<![A-Za-z0-9])MP(?![A-Za-z0-9])", sentence, re.I) and re.search(r"보다\s*높|초과", sentence):
                if re.search(r"용액\s*상태.{0,20}(?:가능성이?\s*높|존재|예상)", sentence) and not re.search(r"단정|확정할 수 없|입증하지|아니", sentence):
                    add("MELTING_NOT_DISSOLUTION", lineno, "순물질 MP 초과로 용액 상태/용해 가능성이 높다고 결론 내릴 수 없다.")
        if (re.search(r"R01\s*(?:tree|트리)에서.{0,100}S01.{0,100}retrosynthetic\s+edit", line, re.I)
                and not re.search(r"아니|없|미포함|않|별도", line)):
            add("R01_SCOPE", lineno, "R01은 S02 절단과 stock diketone만; S01은 문헌 확장 단계이며 R01 tree 추론이 아니다.")
        if section in ("S01 조건 및 물성 검토", "S02 조건 및 물성 검토") and re.match(r"\s*[123]순위\s*\(", line):
            repeated_rows += 1
    if repeated_rows >= 3:
        add("AUTO_TABLE_DUPLICATION", None, "조건 후보별 상세 수치 나열을 자동 표 참조로 줄이고 후보 우선 판단·근거·상충점은 유지.", "REVIEW")
    return findings
