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
    seen_sentences = {}
    bibliography_ids = set()
    for lineno, line in enumerate(source.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        lower = line.casefold()
        # Only author-written references are inspected here, before the five
        # source-bound references are automatically inserted by the assembler.
        if section == "참고문헌" and not line.startswith("## "):
            automatic_refs = (
                r"10\.1039/D0RE00346H|Scholtz.{0,100}Riley|Improved batch and flow syntheses",
                r"Reich.{0,35}Bordwell|pka-compilation-reich-bordwell",
                r"MOPAC\s*pKa\s*(?:문서|documentation|manual)|openmopac\.net/Manual/pka\.html",
                r"Claisen mechanism reference|chemistry\.ucr\.edu.{0,100}Chapter18",
                r"github\.com/schwallergroup/synthex|schwallergroup/synthex|SynthEx.{0,100}(?:upstream repository|GitHub)",
            )
            if any(re.search(pattern, line, re.I) for pattern in automatic_refs):
                add("AUTO_REFERENCE_DUPLICATION", lineno,
                    "자동 삽입되는 SR2021·Reich–Bordwell·MOPAC pKa·Claisen·SynthEx 저장소 서지를 산문에서 재기재하지 않는다.")
            else:
                ids = {re.sub(r"^https?://(?:dx\.)?doi\.org/", "", x.rstrip(".,;)]").casefold())
                       for x in re.findall(r"10\.\d{4,9}/[^\s<>]+|https?://[^\s<>]+", line, re.I)}
                if bibliography_ids & ids:
                    add("REFERENCE_DUPLICATION", lineno, "동일 DOI/URL의 중복 참고문헌을 한 항목으로 통합한다.")
                bibliography_ids.update(ids)
        # Exact repeated long sentences are review signals, not page limits
        # or mandatory phrase counts. Do not flag short necessary terminology.
        if section and section != "참고문헌" and not line.startswith("## "):
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                key = re.sub(r"\s+", " ", sentence.strip()).casefold()
                if len(key) >= 55:
                    if key in seen_sentences:
                        add("REPEATED_PROSE", lineno,
                            f"{seen_sentences[key]}행과 같은 긴 문장. 담당 절에 한 번만 설명할 수 있는지 검토.", "REVIEW")
                    else:
                        seen_sentences[key] = lineno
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
            # Parenthetical atom mapping can precede the actual claims:
            # "(N0 말단, N1 aryl-bound) ... 말단 질소의 중앙값 ...".
            # Bound each value to the closest explicit atom or chemical-site
            # subject, not to the last index mentioned in a mapping legend.
            atoms = list(re.finditer(
                r"(?<![A-Za-z0-9])N[01](?![A-Za-z0-9])|"
                r"말단\s*(?:질소|N)(?![0-9])|terminal\s+(?:nitrogen|N)(?![0-9])|"
                r"aryl[- ](?:bound|결합)\s*(?:질소|nitrogen|N)(?![0-9])",
                line, re.I))
            for idx, atom in enumerate(atoms):
                span = line[atom.end():atoms[idx+1].start() if idx+1 < len(atoms) else len(line)]
                v = re.search(r"(?:중앙값|median)[^;\n]{0,35}?(\d+\.\d{2,})\s*Å", span, re.I)
                if not v:
                    continue
                label = atom.group().upper()
                name = label if label in medians else "N0" if label.startswith(("말단", "TERMINAL")) else "N1"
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
        # The submitted report used these unambiguous shared-temperature
        # phrasings even after explaining the Parrot limitation elsewhere.
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if re.search(r"ASKCOS\s*(?:와|과|및|/|·|,)\s*Parrot\)?(?:이|은|의|가)?", sentence, re.I):
                if (re.search(r"Parrot\)?(?:이|은|가)?\s*(?:제시한|추천한)\s*저온|Parrot의\s*온도\s*범위|모두.{0,30}(?:저온|온도를)\s*(?:제시|추천)", sentence, re.I)
                        and not re.search(r"미제공|제공하지|온도.{0,15}없|저온.{0,15}아니|온도.{0,15}불가|ASKCOS만", sentence)
                        and not any(x["code"] == "PARROT_TEMPERATURE" and x["line"] == lineno for x in findings)):
                    add("PARROT_TEMPERATURE", lineno, "Parrot에는 온도가 없다. ASKCOS 온도를 공동 예측으로 서술하지 않는다.")
            if re.search(r"(?:O가|O는|O를|물\(O\)).{0,45}산소\s*원자(?:\(O\))?\s*(?:이지|이다|임|로 해석된다|로 해석한다)", sentence):
                add("WATER_SPECIES", lineno, "조건 SMILES O는 물(H2O)이며 단일 산소 원자가 아니다. O2는 산소 분자, 오존은 O3.")
            if re.search(r"Discovery Studio.*25\.1\.0\.25284", sentence, re.I):
                add("DS_VERSION", lineno, "실제 Experiment06 Client 버전은 25.1.0.24284이다.")
        if re.search(r"(?:전체 2D 반응식은|핵심 서지는|표·SMILES·핵심 서지는).{0,60}(?:코드가 삽입|코드에서 자동 삽입|원본에서 생성|자동 삽입된다)|입증했다고 쓰지 않는다|DS 정량 계산을 했다고 쓰지 않는다|후보 우선 판단의 이유와 불확실성을 명시한다|실제 확인된 출처만 기재한다|실제 관찰되는 공간 배치를.{0,25}기술하되|실제 축·범례를 준용하여 삽입|(?:DS|Discovery Studio).{0,70}수행했다고 기술하지 않는다", line):
            add("INSTRUCTION_LEAK", lineno, "보고서 본문에 작성 지침/자동 조립 안내를 넣지 않는다. 실제 연구 결과와 해석만 서술.")
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if (re.search(r"R03", sentence, re.I)
                    and re.search(r"(?<![\w-])acetophenone|아세토페논", sentence, re.I)
                    and not re.search(r"p[-– ]methyl|4[-– ]methyl|4-MAP|(?:4|p)[-– ]?메틸|아니|않", sentence, re.I)):
                add("R03_PRECURSOR", lineno, "R03 ketone은 p-methylacetophenone(4-MAP)이다.")
            if (re.search(r"말단\s*N|terminal\s*N", sentence, re.I)
                    and re.search(r"CF[₃3]", sentence, re.I)
                    and re.search(r"전하.{0,70}(?:정합|일치|지지|입증)|(?:정합|일치|지지|입증).{0,40}전하", sentence)
                    and not re.search(r"않|없|아니|불가|단정|상충|별개|불일치|한계|반면", sentence)):
                add("CHARGE_INFERENCE", lineno, "선택 전하만으로 말단 N의 CF3-side 공격을 지지할 수 없다. 문헌 연결성과 접근성을 구분.")
            if re.search(r"(?:scaler|정규화 정보|mean/std).{0,20}(?:불일치|일치하지 않)", sentence, re.I) and not re.search(r"미확인|부재|확보|없|아니", sentence):
                add("YIELDBERT_SCALER", lineno, "일치하는 checkpoint scaler가 확보되지 않았으며 불일치 자체를 검증한 것이 아니다.")
        # Narrow explicit conflicts; complex chemistry is a review item, not
        # a keyword-count requirement. Every rule permits correct caveats.
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if (re.search(r"후처리(?:에서|시|에| 과정에서).{0,24}탈양성자화(?:되|한|하는|한다|된다|함)", sentence)
                    and not re.search(r"아니|않|구분|잘못", sentence)):
                add("CLAISEN_WORKUP", lineno,
                    "Claisen형 생성물 탈양성자화는 염기성 반응 중 일어난다. 실제 문헌 후처리와 구분한다.")
            if (re.search(r"전체\s*(?:2D\s*)?(?:반응식|합성\s*경로)\s*(?:그림)?\s*\(그림\s*9\)|그림\s*9(?:[은는이가의]|\s).{0,25}전체\s*(?:2D\s*)?(?:반응식|합성\s*경로)", sentence, re.I)
                    and not re.search(r"아니|않|별개|구분", sentence)):
                add("FIGURE_9_MAPPING", lineno, "그림 1은 전체 합성 경로, 그림 9는 반응 중심 원자 매핑, 그림 10은 접근 방향이다.")
            if (re.search(r"R05.{0,100}다른\s*(?:pyrazole|피라졸)\s*(?:유도체|전구체)", sentence, re.I)
                    and not re.search(r"아니|않|동일|같은", sentence)):
                add("R45_PRECURSOR", lineno, "R04/R05 피라졸 전구체는 동일하며 aryl F/Br이 다르다.")
            if (re.search(r"(?:NaOMe|sodium methoxide|메톡사이드)(?:\s*\([^)]*\))?(?:는|은|이|가)?\s*(?:약염기|약한 염기)", sentence, re.I)
                    and not re.search(r"아니|않|상대적|NaH보다", sentence)):
                add("METHOXIDE_BASE", lineno, "NaOMe는 강염기이자 친핵체; 실제 enolate 평형은 용매와 산성도에 따라 평가.")
            if re.search(r"산 활성화\s*\(hydrazinium 형성", sentence, re.I):
                add("ACID_ACTIVATION", lineno, "carbonyl 산 활성화와 hydrazine 양성자화에 따른 친핵성 감소는 구분한다.")
            if re.search(r"생성열.{0,40}분자의 상대적 안정성", sentence):
                add("HEAT_REFERENCE", lineno, "조성이 다른 분자의 생성열을 단순 안정성 순위로 비교하지 않는다.", "REVIEW")
            if re.search(r"중성 HCl.{0,60}chloride.{0,60}단정할 수 없", sentence, re.I):
                add("CL_ROLE_REVIEW", lineno, "Cl/[ClH]의 그래프는 중성 HCl이며 불확실한 것은 반응 내 역할·당량이다.", "REVIEW")
            if re.search(r"실제 픽셀·축·범례.{0,80}확인.{0,30}서술|모델이 단순히 도구 이름을 나열", sentence):
                add("INSTRUCTION_LEAK", lineno, "작성 지시 대신 실제 그림에서 관찰한 내용과 한계를 기술.", "REVIEW")
        # Positive inference from a pure-component melting point is not
        # evidence of dissolution. Check the local inference, not all MP text.
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            if re.search(r"녹는점|(?<![A-Za-z0-9])MP(?![A-Za-z0-9])", sentence, re.I) and re.search(r"보다\s*높|초과", sentence):
                if re.search(r"용액\s*상태.{0,20}(?:가능성이?\s*높|존재|예상)", sentence) and not re.search(r"단정|확정할 수 없|입증하지|아니", sentence):
                    add("MELTING_NOT_DISSOLUTION", lineno, "순물질 MP 초과로 용액 상태/용해 가능성이 높다고 결론 내릴 수 없다.")
                elif re.search(r"(?:보다\s*높아|초과하여)\s*[^,.;]{0,20}용해\s*가능성이?\s*(?:더\s*)?(?:크나|크다|높으나|높다)", sentence):
                    add("MELTING_NOT_DISSOLUTION", lineno, "순물질 MP 초과가 용해 가능성을 높인다는 근거가 아니다. 이어지는 단서도 이 인과 오류를 해소하지 않는다.")
        if (re.search(r"R01\s*(?:tree|트리)에서.{0,100}S01.{0,100}retrosynthetic\s+edit", line, re.I)
                and not re.search(r"아니|없|미포함|않|별도", line)):
            add("R01_SCOPE", lineno, "R01은 S02 절단과 stock diketone만; S01은 문헌 확장 단계이며 R01 tree 추론이 아니다.")
        if section in ("S01 조건 및 물성 검토", "S02 조건 및 물성 검토") and re.match(r"\s*[123]순위\s*\(", line):
            repeated_rows += 1
    if repeated_rows >= 3:
        add("AUTO_TABLE_DUPLICATION", None, "조건 후보별 상세 수치 나열을 자동 표 참조로 줄이고 후보 우선 판단·근거·상충점은 유지.", "REVIEW")
    return findings
