"""Small, evidence-bound preflight for explicit claims in author prose.
No model calls; no forced repetition of automatic table values. Ambiguous
scientific interpretations remain review items, not string-matching failures.
"""
from __future__ import annotations
import csv
import io
import json
import re
from decimal import Decimal
from difflib import SequenceMatcher
from report_evidence_tables import HEADINGS, linked, exhibits, display_card_text
from report_claim_checks import source_conditions, condition_claims, explicit_science_conflicts, rdkit_site_claims, recorded_execution_conflicts


def rounded_equal(value: str, original: float | str) -> bool:
    """Accept rounding at the precision actually displayed, not arbitrary error."""
    v = Decimal(value)
    return abs(v - Decimal(str(original))) <= Decimal(10) ** v.as_tuple().exponent / 2


def figure_numbers(manifest):
    """Caption numbers from this prepared manifest, never a historical order."""
    return {item["id"]: int(m.group(1)) for item in manifest.get("figures", [])
            if (m := re.match(r"그림\s*(\d+)\.", item.get("caption", "")))}


def figure_reference_conflicts(sentence, numbers):
    """Only explicit single-figure/topic claims; combined comparisons need review."""
    refs = list(re.finditer(r"그림\s*(\d+)(?!\d|\s*[-–~·,/]\s*\d)", sentence))
    for i, ref in enumerate(refs):
        span = sentence[ref.end():refs[i+1].start() if i+1 < len(refs) else len(sentence)]
        if not span.strip(" .)"):
            span = sentence[refs[i-1].end() if i else 0:ref.start()]
        patterns = {
            "drfp_performance": r"R[²2]|MAE\s*/\s*RMSE|train[- ]mean|baseline",
            "rdkit_atom_map": r"원자\s*(?:인덱스|매핑)|atom[- ]index",
            "rdkit_access_vectors": r"(?:접근|approach)\s*(?:방향|벡터|vectors)",
            "drfp_domain": r"(?:표본\s*수|반응군\s*수).{0,30}(?:유사도|Tanimoto)|최대\s*(?:DRFP\s*)?Tanimoto",
            "epi_s01_temperature": r"S01.{0,25}(?:반응\s*온도|온도\s*비교|MP/BP)",
            "epi_s02_temperature": r"S02.{0,25}(?:반응\s*온도|온도\s*비교|MP/BP)",
        }
        matched = [fid for fid, pattern in patterns.items() if re.search(pattern, span, re.I)]
        if len(matched) == 1 and (expected := numbers.get(matched[0])) and int(ref.group(1)) != expected:
            yield int(ref.group(1)), expected, matched[0]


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
    access_rows = list(csv.DictReader(io.StringIO(data)))
    medians = {"N0" if x["reactive_site"] == "hydrazine_N_1" else "N1": x["median_nearest_heavy_atom_A"]
               for x in access_rows
               if x["molecule"] == "4-sulfamidophenylhydrazine"
               and x["reactive_site"] in {"hydrazine_N_1", "hydrazine_N_2"}
               and float(x["path_distance_A"]) == 2.5}
    section = ""
    repeated_rows = 0
    seen_sentences = {}
    bibliography_ids = set()
    manifest_path = root / "runs" / facts["integrated_run_id"] / "opencode/current/required_figures.json"
    numbers = figure_numbers(json.loads(manifest_path.read_text(encoding="utf-8-sig"))) if manifest_path.is_file() else {}
    authored_chars = sum(len(s.strip()) for s in source.splitlines() if not s.startswith("#"))
    if authored_chars > 14500:
        add("PROSE_BUDGET", None, f"작성 산문 {authored_chars:,}자: 권장 13,500–14,500자 초과. 자동 근거 반복/종합·결론 재나열부터 정리; 필수 해석 보존. 실제 페이지 수는 별도 검사.", "REVIEW")
    from report_fact_contract import fact_cards
    def norm(s):
        return re.sub(r"\s+", " ", s.strip()).casefold()
    _, tables, _ = exhibits(facts, root)
    auto_sentences = {norm(s) for c in fact_cards(facts, root) if c["section"] != "참고문헌"
                      for form in (c["text"], display_card_text(c, tables))
                      for s in re.split(r"(?<=[.!?])\s+", form) if len(norm(s)) >= 55}
    decimal_pattern = r"(?<![\d.])[-+−]?\d+\.\d+(?![\d.])"
    table_numbers = {}
    for table in tables:
        table_numbers.setdefault(table["section"], set()).update(
            n.lstrip("+").replace("−", "-") for row in table["rows"] for cell in row
            for n in re.findall(decimal_pattern, cell))
    def similar(a, b):
        if min(len(a), len(b)) < 55 or min(len(a), len(b)) / max(len(a), len(b)) < .8:
            return False
        matcher = SequenceMatcher(None, a, b, autojunk=False)
        return matcher.quick_ratio() >= .9 and matcher.ratio() >= .88
    s02_rank2 = next((c for g in facts["conditions"] if g["step_id"].endswith("S02")
                      and g["model_id"] == "askcos_context_recommender" for c in g["candidates"] if c["rank"] == 2), {})
    condition_records = source_conditions(facts, root)
    for lineno, line in enumerate(source.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        lower = line.casefold()
        if section != "참고문헌" and not line.startswith("#"):
            for code, message in condition_claims(line, section, condition_records):
                add(code, lineno, message)
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                for code, message in explicit_science_conflicts(sentence, section):
                    add(code, lineno, message)
                for code, message in recorded_execution_conflicts(sentence, facts):
                    add(code, lineno, message)
                for code, message in rdkit_site_claims(sentence, access_rows):
                    add(code, lineno, message)
            if re.search(r"자동\s*표에\s*보존된다|(?:염기\s*소비|단계.{0,45}구분|반응.{0,35}구분).{0,20}(?:명시|보고|서술)해야\s*한다|구분하여\s*보고하여야\s*한다|(?:원자\s*번호|계산\s*시도.{0,15}ID).{0,35}명시하여\s*보고해야\s*한다|O[–-]H.{0,70}적용하는\s*것은\s*금지된다|별도의\s*단락으로\s*논의한\s*뒤\s*종합한다", line):
                add("INSTRUCTION_LEAK", lineno, "작성 지시/자동 조립 문구 대신 실제 연구 사실을 서술한다.")
            if re.search(r"(?<![가-힣])표\s*\d+", line):
                add("TABLE_REFERENCE_REVIEW", lineno, "자동 표에는 번호가 없다. 실제 절과 표 제목으로 참조한다.", "REVIEW")

        if section in ("종합 논의", "결론") and len(set(re.findall(r"(?<![\w.])[-−]?\d+\.\d+", line))) >= 3:
            add("REPEATED_NUMERICAL_SUMMARY", lineno, "종합·결론에서 여러 상세 계산값 재나열 여부 검토. 상충/판단에 필요한 값만 유지.", "REVIEW")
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
                if len(re.findall(r"https?://", line, re.I)) >= 3:
                    add("REFERENCE_GROUPING", lineno, "서로 다른 모델 출처를 한 항목에 몰아넣지 말고 각각 간결한 서지로 분리.", "REVIEW")
        # Explicit regressions from the delivered review copy. Ambiguous
        # role/interpretation statements remain review items.
        if section == "참고문헌":
            wrong_titles = (
                ("10.34133/research.0231", r"Parrot:\s*a transformer-based approach"),
                ("10.1021/acs.jcim.0c00025", r"Anonymous spatio-temporal"),
                ("10.1007/s00894-007-0233-4", r"Optimization of parameters for semiempirical methods\."),
            )
            for doi, bad_title in wrong_titles:
                if doi in lower and re.search(bad_title, line, re.I):
                    add("REFERENCE_TITLE", lineno, f"{doi}: models.md의 확인된 정확한 원논문 제목으로 수정.")
            if re.search(r"github\.com/rxn4chemistry/rxnyields\b", line, re.I):
                add("YIELDBERT_REPO_URL", lineno, "정확한 구현 저장소 github.com/rxn4chemistry/rxn_yields.")
            if re.search(r"accessdata\.fda\.gov/drugsatfdadocs/nda/98/20998APappltr", line, re.I):
                add("FDA_REFERENCE_URL", lineno, "FDA 승인 URL은 celecoxib-evidence.md의 drugsatfda_docs/nda/98/20998AP_appltr.pdf.")
        elif section:
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                if (re.search(r"(?:아릴|aryl)[- ]?(?:결합|bound)\s*(?:N|질소).{0,35}말단\s*(?:N|질소).{0,25}반응\s*중심에\s*더\s*가까", sentence, re.I)
                        and not re.search(r"아니|않|없|단정|입증", sentence)):
                    add("RDKIT_PROBE_MEANING", lineno, "probe와 주변 비결합 중원자의 거리이다. 질소 자체가 반응 중심에 더 가까운 것이 아니다.")
                if re.search(r"1\.5\s*/\s*2(?:\.0)?\s*/\s*2(?:\.0)?\s*/\s*2\.5", sentence):
                    add("RDKIT_PROBE_GRID", lineno, "실제 probe 거리 1.5/2/2.5/3/4 Å (5개, 중복 없음).")
                if (re.search(r"ASKCOS", sentence, re.I) and re.search(r"(?:ethanol|에탄올).{0,35}공통\s*용매", sentence, re.I)
                        and not re.search(r"UNKNOWN|미지정|해석|가능성|추정|미확정", sentence, re.I)):
                    add("ASKCOS_ETHANOL_ROLE", lineno, "ASKCOS ethanol은 UNKNOWN 조건 성분이며 용매로 해석 가능; Parrot의 용매 슬롯과 구분.", "REVIEW")
                if (re.search(r"S02.{0,40}(?:20\s*(?:시간|h\b)).{0,12}(?:반응|유지)", sentence, re.I)
                        and not re.search(r"총|전체|합계|S01|아니|않", sentence)):
                    add("S02_DURATION", lineno, "SR2021 S02는 17 h, S01 3 h이며 전체 문헌 batch 유지시간이 20 h이다.")
                if re.search(r"자동\s*표에\s*제공되며|실제\s*표시\s*모드는\s*기록과\s*이미지\s*대조를\s*통해\s*확인", sentence):
                    add("INSTRUCTION_LEAK", lineno, "자동 조립 또는 작성 지시 대신 실제 관찰과 연구 판단을 서술.")
        # Exact repeated long sentences are review signals, not page limits
        # or mandatory phrase counts. Do not flag short necessary terminology.
        if section and section != "참고문헌" and not line.startswith("## "):
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                key = re.sub(r"\s+", " ", sentence.strip()).casefold()
                if len(key) >= 55:
                    if key in auto_sentences or any(similar(key, a) for a in auto_sentences):
                        add("AUTO_FACT_DUPLICATION", lineno, "자동 사실 카드와 같거나 유사한 긴 문장. 새로운 해석·한계가 있다면 보존한다.", "REVIEW")
                    previous = seen_sentences.get(key)
                    if previous is None:
                        previous = next((n for a,n in seen_sentences.items() if similar(key,a)), None)
                    if previous is not None:
                        add("REPEATED_PROSE", lineno,
                            f"{previous}행과 같거나 유사한 긴 문장. 고유한 해석이 아닌 반복만 정리할지 검토.", "REVIEW")
                    seen_sentences.setdefault(key, lineno)
            repeated_values = {n.lstrip("+").replace("−", "-") for n in re.findall(decimal_pattern, line)}
            if len(repeated_values & table_numbers.get(section, set())) >= 4:
                add("AUTO_TABLE_VALUES_REVIEW", lineno, "이 절 자동 표의 상세 수치 4개 이상이 반복된다. 비교·판단에 필요한 수치는 유지하고 단순 나열만 줄인다.", "REVIEW")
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
        elif re.search(r"각각\s*별도(?:의)?\s*단락으로\s*종합한다|(?:원자\s*번호|인덱스)와\s*함께\s*서술하고|(?:실제\s*)?확인한.{0,100}출처만.{0,30}인용하고.{0,50}만들지 않는다|(?:자동\s*삽입\s*서지\s*외에|자동\s*표에\s*보존한다)|(?:수행|계산)했다고\s*쓰지 않는다|(?:캡션에서\s*명시한다|그림.{0,35}중복\s*전사하지 않는다)", line):
            add("INSTRUCTION_LEAK", lineno, "작성 절차·지시문 대신 실제 결과와 판단을 학술문체로 작성한다.")
        for sentence in re.split(r"(?<=[.!?])\s+", line):
            for observed, expected, fid in figure_reference_conflicts(sentence, numbers):
                add("FIGURE_REFERENCE", lineno, f"그림 {observed} 참조 내용은 이번 manifest의 그림 {expected} ({fid})이다.")
            if (section == "S02 조건 및 물성 검토" or "S02" in sentence) and "askcos" in sentence.casefold() and "CCOC(C)=O" in s02_rank2.get("unassigned_agents", []):
                # S02 ASKCOS rank 2 has acetate as an extra UNKNOWN agent;
                # [ClH] is already a reactant in all three. Parrot differs.
                for clause in re.split(r"(?=Parrot)|[,;]", sentence, flags=re.I):
                    if re.search(r"Parrot", clause, re.I):
                        break
                    if (re.search(r"(?:2\s*순위|rank\s*2)(?:는|은|:)?\s*(?:에탄올|ethanol|CCO)\s*\+\s*(?:\[ClH\]|Cl\b|HCl\b|염산)", clause, re.I)
                            and not re.search(r"ethyl acetate|아세트산\s*에틸|CCOC\(C\)=O|아니|않", clause, re.I)):
                        add("S02_ASKCOS_RANK2", lineno, "S02 ASKCOS 2순위 추가 화학종은 ethanol+ethyl acetate; [ClH]는 모든 후보의 REACTANT. Parrot 2순위와 혼동 금지.")
                        break
            if (claim := re.search(r"(?:α[- ]?(?:탄소|C)|알파\s*탄소).{0,130}(?:전하|부호).{0,70}(?:enolate|엔올레이트).{0,40}(?:부합|지지|뒷받침|입증)", sentence, re.I)) and not re.search(r"않|아니|없|못|불가|구분", claim.group() + sentence[claim.end():claim.end()+12]):
                add("ENOLATE_CHARGE_REVIEW", lineno, "중성 4-MAP 전하와 enolate 생성 평형은 별개; 동일 용매 pKa만 정성적 산성도 비교에 사용.", "REVIEW")
            if re.search(r"Discovery Studio(?:는|은)\s*(?:정량\s*)?계산.{0,20}(?:도구가|도구는)\s*아니", sentence, re.I):
                add("DS_SCOPE", lineno, "이번 Discovery Studio 실행에서 정량 계산하지 않은 사실과 도구 자체 기능을 구분한다.")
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
            if re.search(r"R03", sentence, re.I) and re.search(r"(?<![A-Za-z-])hydrazine(?![A-Za-z-])|(?<!페닐)하이드라진", sentence, re.I) and not re.search(r"sulfamido|sulfamoyl|설팜|설폰아미드|aryl|아릴", sentence, re.I):
                add("R03_HYDRAZINE_REVIEW", lineno, "R03의 N 전구체는 원본 NNc1ccc(S(N)(=O)=O)cc1 (4-sulfamidophenylhydrazine)이다. hydrazine 자체와 구별한다.", "REVIEW")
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
        if section in ("S01 조건 및 물성 검토", "S02 조건 및 물성 검토") and "askcos" in lower:
            if re.search(r"상위\s*3개\s*후보|(?:1|2|3)순위.{0,30}(?:점수|온도)", line) and re.search(r"용매|염기|시약", line) and not re.search(r"UNKNOWN|미지정|역할.{0,12}(?:불명|미확정|미지정)|화학적 해석|추정", line, re.I):
                add("ASKCOS_ROLE_REVIEW", lineno, "원본 ASKCOS agents의 추가 화학종 role은 UNKNOWN이다. 용매·염기 등은 화학적 해석으로 구분하고 자동 후보 표와 대조한다.", "REVIEW")
            if section.startswith("S01"):
                rank2 = re.search(r"(?:2\s*순위|rank\s*2)(.*?)(?=(?:3\s*순위|rank\s*3)|$)", line, re.I)
                c = condition_records["S01", "askcos", 2][0]
                if rank2 and re.search(r"methanol|메탄올", rank2.group(1), re.I) and re.search(r"점수|온도", rank2.group(1)) and any(a["smi_or_name"] == "Cl" for a in c["agents"]) and not re.search(r"(?<![A-Za-z])Cl(?![A-Za-z])|HCl|염산", rank2.group(1), re.I):
                    add("S01_RANK2_REVIEW", lineno, "S01 ASKCOS rank2에는 methanol뿐 아니라 Cl도 포함된다. 자동 표를 참조하고 완전한 후보 목록처럼 부정확하게 나열하지 않는다.", "REVIEW")
        if section in ("S01 조건 및 물성 검토", "S02 조건 및 물성 검토") and re.match(r"\s*[123]순위\s*\(", line):
            repeated_rows += 1
    if repeated_rows >= 3:
        add("AUTO_TABLE_DUPLICATION", None, "조건 후보별 상세 수치 나열을 자동 표 참조로 줄이고 후보 우선 판단·근거·상충점은 유지.", "REVIEW")
    return findings
