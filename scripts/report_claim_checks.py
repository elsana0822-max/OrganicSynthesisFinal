"""Targeted evidence-bound claim checks, not a general chemistry parser.

The immutable integrated results bind the condition rows; each rank is also
compared to the original ASKCOS JSON or Parrot CSV response. Only clearly attributed candidate claims
are checked; omissions, comparisons and ambiguous phrasing are not hard gates.
"""
from __future__ import annotations

import csv
import io
import json
import re
from decimal import Decimal
from report_evidence_tables import linked

# Names are synonyms for the observed graph, not inferred reagent roles.
# Extra wrong alternatives are included so a mistranslation can be identified.
SPECIES = {
    "Cl": ("HCl", r"염산|hydrogen chloride|(?<![\w])HCl(?![\w])|\[ClH\]|(?<![\w\[])Cl(?![\w\]])"),
    "[Cl-]": ("chloride", r"염화\s*이온|염화물\s*이온|\bchloride\b|\[Cl-\]"),
    "CCl": ("chloromethane", r"클로로메탄|염화\s*메틸|chloromethane|methyl chloride"),
    "COC(C)(C)C": ("MTBE", r"\bMTBE\b|(?:tert[- ]?부틸\s*메틸|메틸\s*tert[- ]?부틸)\s*에테르|tert[- ]butyl methyl ether|methyl tert[- ]butyl ether"),
    "CC(C)OC(C)C": ("diisopropyl ether", r"(?:다이|디)?(?:아이소|이소)프로필\s*에테르|(?:di)?isopropyl ether"),
    "CCOCC": ("diethyl ether", r"(?:다이|디)에틸\s*에테르|diethyl ether"),
    "CCOC(C)=O": ("ethyl acetate", r"에틸\s*아세테이트|아세트산\s*에틸|ethyl acetate"),
    "CC(=O)C": ("acetone", r"아세톤|\bacetone\b"),
    "CO": ("methanol", r"메탄올|\bmethanol\b"),
    "CCO": ("ethanol", r"에탄올|\bethanol\b"),
    "[C-]#[O+]": ("carbon monoxide", r"일산화\s*탄소|carbon monoxide"),
    "O": ("water", r"물\s*\(\s*O\s*\)|\bwater\b|H[₂2]O|(?<![가-힣])물(?!질|리|성|론)"),
    "[O]": ("oxygen atom", r"산소\s*원자|oxygen atom"),
    "O=O": ("oxygen molecule", r"산소\s*분자|oxygen molecule|\bO[₂2]\b"),
    "C1CCOC1": ("THF", r"\bTHF\b|테트라하이드로퓨란|tetrahydrofuran"),
    "CO[Na]": ("NaOMe", r"\bNaOMe\b|(?:소듐|나트륨)\s*메톡사이드|sodium methoxide"),
    "[H-].[Na+]": ("NaH", r"\bNaH\b|수소화\s*나트륨|sodium hydride"),
    "CCO[Na]": ("NaOEt", r"\bNaOEt\b|(?:소듐|나트륨)\s*에톡사이드|sodium ethoxide"),
    "CC(=O)c1ccc(C)cc1": ("4-MAP", r"4[- ]?MAP|4[- ]?메틸아세토페논|p[- ]methylacetophenone"),
    "CCOC(=O)C(F)(F)F": ("ETFA", r"\bETFA\b|에틸\s*트리플루오로아세테이트|ethyl trifluoroacetate"),
    "Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1": ("diketone", r"\bdiketone\b|디케톤"),
    "NNc1ccc(S(N)(=O)=O)cc1": ("hydrazine", r"\bhydrazine\b|(?:하이드라진|히드라진)"),
}
EQUIVALENT = {"[ClH]": "Cl", "C[O-].[Na+]": "CO[Na]", "CCOC(=O)C": "CCOC(C)=O"}
RANK = r"(?<!\d)(?:rank\s*([123])|([123])\s*순위)(?!\d)"
MARKERS = re.compile(r"(?P<model>ASKCOS|Parrot|파라트|패럿|파롯)|(?P<step>S0[12])|(?P<rank>"+RANK+r")", re.I)
# Longest chemical phrase wins (e.g. ethyl acetate, not ethanol).
ALIASES = re.compile("|".join("(?P<c%d>%s)" % (i, pattern) for i, (_, pattern) in enumerate(SPECIES.values())), re.I)


def source_conditions(facts, root):
    record = facts["source_records"]["conditions"]
    raw = json.loads(linked(root, record["path"], record["sha256"]))
    if raw["conditions"] != facts["conditions"]:
        raise ValueError("Condition facts differ from the hash-bound integrated source")
    run = (root / record["path"]).resolve().parent
    records = {}
    for group in raw["conditions"]:
        model = "askcos" if group["model_id"].startswith("askcos") else group["model_id"].casefold()
        response = (run / group["raw_path"]).resolve()
        if not response.is_relative_to(run):
            raise ValueError("Condition raw response path escapes run")
        text = response.read_text(encoding="utf-8-sig")
        if model == "askcos":
            raw_rows = {i+1: row for i,row in enumerate(json.loads(text))}
        elif model == "parrot":
            raw_rows = {int(row["top-k"].removeprefix("top-")): row for row in csv.DictReader(io.StringIO(text))}
        else:
            raise ValueError("Unexpected condition model: "+model)
        for c in group["candidates"]:
            rank = int(c["rank"])
            row = raw_rows[rank]
            if model == "askcos":
                def agents(items):
                    return [(v["smi_or_name"],v.get("role","UNKNOWN"),v.get("amt")) for v in items]
                agrees = (agents(c["agents"]) == agents(row["agents"]) and
                          c["temperature_original"] == row["temperature"] and c["score"] == row["score"])
            else:
                agrees = (c["solvents"] == [row[k] for k in ("solvent1","solvent2") if row[k]] and
                          c["reagents"] == [row[k] for k in ("reagent1","reagent2") if row[k]] and
                          c["catalyst"] == (row["catalyst1"] or None) and c["score"] == float(row["scores"]) and
                          c["temperature_original"] is None)
            if not agrees:
                raise ValueError(f"Condition raw response differs from verified source: {group['raw_path']} rank {rank}")
            key = (group["step_id"][-3:].upper(),model,rank)
            if key in records:
                raise ValueError("Duplicate condition source key: "+str(key))
            records[key] = (c,group["raw_path"])
    return records



def decimal_matches(value, expected):
    v = Decimal(value.replace("−", "-"))
    return abs(v - Decimal(str(expected))) <= Decimal(10) ** v.as_tuple().exponent / 2


def condition_claims(line, section, records):
    """Bind candidate clauses to stage, model and rank; do not demand a list."""
    step = "S01" if section.startswith("S01 ") else "S02" if section.startswith("S02 ") else None
    model = None
    for sentence in re.split(r"(?<=[.!?])\s+", line):
        marks = list(MARKERS.finditer(sentence))
        for i, m in enumerate(marks):
            if m.group("step"):
                step = m.group("step").upper()
                continue
            if m.group("model"):
                model = "parrot" if m.group("model") in ("파라트","패럿","파롯") else m.group("model").casefold()
                continue
            rank = int(re.search(r"[123]", m.group("rank")).group())
            if (step, model, rank) not in records:
                continue
            span = sentence[m.end():marks[i+1].start() if i+1 < len(marks) else len(sentence)]
            # A mere mention in an interpretation is not a candidate list.
            if not re.search(r"^\s*(?:로|는|은|:|의|에\s*나타난)|제안|추천|포함|조합|용매|시약|score|점수|°C|\d\s*K", span, re.I):
                continue
            # Cut off literature/interpretive comparisons, not the candidate.
            span = re.split(r"문헌|반면|비교하|비교할|와\s*달리|과\s*달리|가능성|민감성|우려", span, maxsplit=1)[0]
            c, raw_path = records[step, model, rank]
            allowed = {EQUIVALENT.get(s, s) for s in [a["smi_or_name"] for a in c.get("agents", [])] + c.get("solvents", []) + c.get("reagents", [])}
            prefix = f"{step} {model.upper()} rank {rank} (원본 {raw_path})"
            checked = set()
            assigned = {EQUIVALENT.get(a["smi_or_name"], a["smi_or_name"]): a for a in c.get("agents", [])}
            for match in ALIASES.finditer(span):
                idx = int(match.lastgroup[1:])
                key = list(SPECIES)[idx]
                name = SPECIES[key][0]
                # Local negation permits correct absence and contrasts. A
                # different correct clause cannot excuse an affirmative error.
                after = span[match.end():match.end()+25]
                before = span[max(0,match.start()-14):match.start()]
                if re.match(r"\s*(?:\)?\s*)?(?:와|과|나|이나|이|가|은|는|을|를)?\s*(?:아니|아닌|없|미포함|불포함|제외|부재|구별|포함하지|사용하지|제안하지|없이)", after) or re.search(r"(?:not|rather than)\s*$", before, re.I):
                    continue
                if re.match(r"\s*(?:분자)?(?:나|및|와|과)\s*[^,.;]{0,18}구별", after):
                    continue
                # Parrot output slots omit the input reactants. Do not treat
                # an input mention as an erroneously predicted additive.
                if model == "parrot" and key in {"CC(=O)c1ccc(C)cc1","CCOC(=O)C(F)(F)F","Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1","NNc1ccc(S(N)(=O)=O)cc1"}:
                    continue
                if key not in allowed:
                    # Legacy specialized S02 rank2 checker supplies a more
                    # precise diagnostic for an ethanol+Cl-only statement.
                    if step == "S02" and model == "askcos" and rank == 2 and key == "Cl":
                        continue
                    if key not in checked:
                        checked.add(key)
                        yield "CONDITION_SPECIES", f"{prefix}: {name}은 해당 후보의 기록에 없다. 실제 화학종: {', '.join(sorted(allowed))}."
                elif key in assigned:
                    # Check only explicitly labelled amount or raw role next
                    # to the same chemical identity, not incidental numbers.
                    agent = assigned[key]
                    amount = re.match(r"\s*\(?(?:amt|amount)\s*[=:]\s*([-−+]?\d+(?:\.\d+)?)", after, re.I)
                    if amount and agent.get("amt") is not None and not decimal_matches(amount.group(1), agent["amt"]):
                        yield "CONDITION_AMOUNT", f"{prefix}: {name} amt {amount.group(1)} ≠ 원본 {agent['amt']}."
                    role = re.match(r"\s*\(?\s*(?:role\s*[=:]\s*)?(REACTANT|UNKNOWN|SOLVENT|REAGENT|CATALYST|BASE)(?![A-Za-z])", after,re.I)
                    if role and (role.group(1).upper() in ("REACTANT", "UNKNOWN") or re.match(r"\s*(?:\(|role\s*[=:])", after, re.I)) and role.group(1).upper() != agent["role"]:
                        yield "CONDITION_ROLE", f"{prefix}: {name} role {role.group(1)} ≠ 원본 {agent['role']}."
            for match in re.finditer(r"(?:SMILES\s*[:=]\s*|`)([^`\s,;]+?)(?:`|(?=\s|[,;]|$))",span):
                token = match.group(1).rstrip(".")
                key = EQUIVALENT.get(token,token)
                if key in SPECIES and key not in allowed and key not in checked:
                    checked.add(key)
                    yield "CONDITION_SPECIES", f"{prefix}: SMILES {token}은 해당 후보의 기록에 없다."
            for match in re.finditer(r"(?<![\w.])([-−+]?\d+(?:\.\d+)?)\s*(°\s*C|K\b)", span, re.I):
                value, unit = match.groups()
                t = c.get("temperature_original")
                if t is None or not decimal_matches(value, t if unit.upper()=="K" else t-273.15):
                    yield "CONDITION_TEMPERATURE", f"{prefix}: {value} {unit}은 원본 온도({t if t is not None else '미제공'} K)와 불일치."
            for match in re.finditer(r"(?:score|점수)\s*[:=]?\s*([-−+]?\d+\.\d+)|([-−+]?\d+\.\d+)\s*점", span, re.I):
                value = match.group(1) or match.group(2)
                if not decimal_matches(value, c["score"]):
                    yield "CONDITION_SCORE", f"{prefix}: 점수 {value} ≠ 원본 {c['score']}."


def explicit_science_conflicts(sentence, section):
    """Narrow explicit errors observed in review; no generic keyword bans."""
    s = sentence
    rules = [
        ("S02_ACID_ROLE", r"\[ClH\].{0,35}(?:별도\s*(?:산|염산)\s*첨가|독립\s*첨가\s*산).{0,12}(?:제안|추천|확정)", "S02 [ClH]는 모든 ASKCOS 후보 REACTANT이며 염산염 분리 성분 표현이다. 독립된 첨가 산 단정 금지."),
        ("AIZYNTH_ORIGIN", r"(?:Chematica|Synthia).{0,40}(?:발전한|후속|계승|derived from)", "AiZynthFinder는 MCTS·신경망 template policy 기반 역합성 도구이다(Chematica의 직접 후속이라는 근거 없음)."),
        ("AIZYNTH_DIRECTION", r"(?:주식|stock|구매\s*가능한\s*전구체).{0,70}(?:출발|시작).{0,50}(?:목표|Celecoxib).{0,25}(?:도달|생성)", "역합성 탐색은 목표에서 stock 전구체로 분해한다. stock은 구매 가능 전구체 목록이며 주식이 아니다."),
        ("R03_WRONG_SUBJECT", r"R03.{0,70}(?:4[- ]?(?:메틸아세토페논|methylacetophenone)|4-MAP).{0,12}(?:자체가?\s*)?아닌\s*(?:아세틸기|acetyl)", "R03 원본의 전구체는 4-MAP 자체이며 acetyl 단편이 아니다."),
        ("S02_ACETATE_PRODUCT", r"(?:에틸\s*아세테이트|아세트산\s*에틸|ethyl acetate).{0,50}(?:축합\s*생성물|탈수\s*생성물)(?:로서|이다|이며|로\s*생성)", "S02 축합 탈수 생성물은 물이다. ASKCOS ethyl acetate는 UNKNOWN 추가 화학종이며 문헌에서는 분리 용매이다."),
        ("ENOLATE_REGIO", r"(?:어느\s*쪽|두\s*(?:쪽|위치)|경쟁\s*위치).{0,25}(?:엔올레이트|enolate).{0,35}(?:우세|위치선택|형성될)", "S01 4-MAP의 enolate 위치는 acetyl α-C이며 ETFA CF3에는 α-H가 없다. 경쟁적 enolate 위치선택을 전제하지 않는다."),
        ("YIELD_NULL_DOMAIN", r"(?:null|미채택|미산출).{0,100}(?:모델의?\s*)?적용\s*(?:가능\s*)?영역\s*밖.{0,15}(?:나타낸|의미한|입증한|확정한)", "null은 채택할 % 미산출이다. Yield-BERT 적용 영역 미확인과 BH 전용 모델의 확인된 OOD를 구분한다."),
        ("DRFP_LEAK_CAUSE", r"(?:중복\s*누출|split\s*누출).{0,100}(?:산술평균|추출\s*불확실성).{0,25}(?:기인|원인|때문)", "공식 split 동일 반응 중복과 특허 추출/평균 label 품질은 별개 문제이다."),
        ("RD_ACCESS_DIRECTION", r"(?:작은|짧은|더\s*작은|더\s*짧은)\s*(?:최근접\s*)?(?:거리|중앙값).{0,45}(?:접근\s*가능성이?\s*(?:상대적으로\s*)?높|접근이?\s*더\s*용이)", "최근접 거리의 작은 값은 분자 내 차폐 가능성을 시사한다. 방향별/기준별 비교 없이 접근 우세를 단정하지 않는다."),
        ("RDKIT_ATOM_MAPPING", r"(?:MOPAC|원자).{0,55}(?:6.{0,15}9).{0,50}(?:C5.{0,15}C8).{0,35}(?:동일|같은)\s*(?:탄소|원자)(?:가|이)?\s*아니", "diketone MOPAC 1-based C6/C9는 RDKit 0-based C5/C8과 동일 물리적 원자이다."),
        ("YIELDBERT_RAW_NULL", r"(?:Yield[- ]?BERT).{0,30}(?:표준화\s*출력|standardized\s*output|normalized\s*output)(?:값)?(?:은|이|는|가|의)?\s*(?:[:=]\s*)?null", "Yield-BERT 표준화 raw 두 값은 존재한다. scaler 부재로 채택 가능한 % 수율만 null이다."),
        ("S01_TEMP_RANGE", r"(?:ASKCOS|온도).{0,70}영하\s*수십\s*(?:°\s*C|도)", "S01 ASKCOS 실제 상위 3개는 약 −5.03~−2.42 °C이다. 영하 수십 도가 아니다."),
        ("S01_CLAISEN_CATALYTIC", r"(?:염기\s*촉매|base[- ]cataly[sz]ed)\s*Claisen", "S01은 염기 매개 Claisen 축합. 문헌 sodium 1.4당량 및 생성물 탈양성자화로 염기가 소비된다."),
        ("R01_WRONG_RING", r"pyrrole\s*(?:유사\s*)?고리\s*(?:열림|절단|개환)", "R01은 pyrazole의 역합성적 절단/고리화 역변환이며 pyrrole 고리가 아니다."),
        ("CELECOXIB_SUBSTITUTION", r"1\s*,\s*5\s*[-–]?\s*(?:이치환(?:된)?|disubstituted)\s*pyrazole", "Celecoxib은 N1/C3/C5 삼치환 pyrazole (1,5-diaryl, C3-CF3)."),
        ("S01_WORKUP", r"후처리\s*중화\s*단계", "SR2021 S01 batch에는 별도 산성 중화 후처리가 명시되지 않았다. 생성물 탈양성자화와 실제 분리 작업을 구분한다."),
    ]
    # Explicit regressions in the latest generated report. Keep correct
    # negative/contrast statements valid; the geometry finding is advisory
    # unless an affirmative overall openness claim is actually made.
    if re.search(r"R01.{0,100}(?:알데하이드|aldehyde).{0,35}(?:하이드라진|hydrazine|히드라진)", s, re.I) and not re.search(r"아니|아닌|않|구별", s):
        yield "R01_ALDEHYDE", "R01 stock 전구체는 β-diketone과 4-sulfamidophenylhydrazine이며 aldehyde가 아니다."
    if re.search(r"(?:diketone|다이케톤|디케톤).{0,35}(?:MP|녹는점).{0,35}ASKCOS.{0,20}(?:후보|온도).{0,35}보다\s*낮", s, re.I) and not re.search(r"낮지|아니|않|ASKCOS.{0,25}보다\s*높", s, re.I):
        yield "S02_MP_DIRECTION", "diketone MP 56.47 °C는 ASKCOS S02 25.489–28.660 °C보다 높고 문헌 80 °C보다 낮다."
    if re.search(r"(?:짧은|작은)\s*(?:최근접\s*)?거리.{0,55}차폐.{0,25}(?:적을|적다|낮을|낮다|작을|작다)", s, re.I) and not re.search(r"아니|않", s):
        yield "RD_SHIELDING_REVERSED", "짧은 probe-주변 비결합 중원자 최근접 거리는 더 큰 차폐 가능성을 시사한다."
    if re.search(r"(?:MP|녹는점).{0,40}(?:높아|초과하여|초과하므로).{0,25}(?:용액\s*반응|용해).{0,20}(?:가능하게|보장|입증)", s, re.I) and not re.search(r"아니|않|없", s):
        yield "MP_SOLUTION_INFERENCE", "순물질 MP 초과는 용액 형성이나 반응 가능성을 입증하지 않는다."
    if re.search(r"aryl[- ]side.{0,35}(?:더\s*개방|더\s*열려|접근이?\s*더\s*용이|접근성이?\s*더\s*높)", s, re.I) and not re.search(r"개방(?:되었다고|됐다고|되어 있다고).{0,15}(?:단정|말할).{0,10}(?:없|않)|개방(?:되지|된 것은)\s*(?:않|아니)|더\s*개방적이지\s*않", s):
        yield "RDKIT_ARYL_OPENNESS", "C5 1.781/3.297 Å와 C8 2.666/2.666 Å는 방향 비대칭/대칭 관찰이다. aryl-side 전체가 더 개방됐다는 근거가 아니다."
    if re.search(r"ASKCOS.{0,35}Parrot.{0,20}(?:모두|공통).{0,25}(?:에탄올|ethanol).{0,25}용매로\s*(?:제안|추천|예측)", s, re.I) and not re.search(r"UNKNOWN|미지정|추정|아니|않", s, re.I):
        yield "ASKCOS_ETHANOL_SLOT", "ASKCOS ethanol은 UNKNOWN, Parrot ethanol은 용매 슬롯이다. 두 모델이 명시적으로 용매를 추천했다고 단정하지 않는다."
    if re.search(r"Parrot.{0,30}(?:Cl|염화수소).{0,30}ASKCOS.{0,30}\[ClH\].{0,20}(?:구조가\s*다르|다른\s*화학종)", s, re.I) and not re.search(r"다르지\s*않|다르다는\s*(?:것은\s*)?아니|다른\s*화학종이\s*아니", s):
        yield "HCL_GRAPH_EQUIVALENCE", "Cl과 [ClH]는 원문 토큰은 다르지만 동일한 중성 HCl 그래프이다. 역할/염형과 분리해 해석한다."
    for code, pattern, message in rules:
        m = re.search(pattern, s, re.I)
        if not m:
            continue
        if code == "S01_CLAISEN_CATALYTIC" and (not (section.startswith("S01") or "S01" in s) or re.search(r"아니|않|일반적으로|일반적인|엄밀히",s)):
            continue
        if code == "YIELDBERT_RAW_NULL" and re.search(r"null\s*(?:이\s*)?(?:아니|아닌)",s,re.I):
            continue
        if code == "S02_ACETATE_PRODUCT" and not (section.startswith("S02") or "S02" in s or section == "종합 논의"):
            continue
        if code == "RD_ACCESS_DIRECTION" and section != "구조 시각화와 반응 중심 접근성" and not re.search(r"RDKit|probe|차폐",s,re.I):
            continue
        if code == "ENOLATE_REGIO" and not (section == "선정 이유와 연구 질문" or re.search(r"S01|4-MAP|4-메틸아세토페논",s,re.I)):
            continue
        # Do not reject correct negative statements; for an erroneous
        # assignment followed by an unrelated caveat, keep the finding.
        tail = s[m.end():m.end()+22]
        if re.match(r"\s*(?:지\s*않|는\s*아니|이\s*아니|하지\s*않|는\s*없|할\s*수\s*없|고\s*볼\s*수\s*없|하지\s*못)",tail):
            continue
        if code in ("RD_ACCESS_DIRECTION", "S01_WORKUP") and re.search(r"않|아니|미확인|명시되지|단정할 수 없",s):
            continue
        yield code, message


def recorded_execution_conflicts(sentence, facts):
    """Explicit statements about execution, grounded in the selected records."""
    if re.search(r"(?<![A-Za-z])HCl(?![A-Za-z])|염화수소", sentence, re.I):
        hcl = next((r for r in facts["mopac"]["followup_experiment03"]
                    if r["structure_id"] == "hydrogen chloride"), {})
        attempts = hcl.get("attempts", [])
        if len(attempts) > 1 and re.search(
                r"(?:재시도|후속\s*계산)(?:를|는|가|이)?\s*(?:없이|없었|하지\s*않|수행하지\s*않|미실행)", sentence):
            yield "MOPAC_HCL_RETRY", (
                f"HCl은 재시도도 수행했다. GNORM {attempts[0]['gradient_norm_kcal_mol_A']:.5f} → "
                f"{attempts[-1]['gradient_norm_kcal_mol_A']:.5f}로 악화되어 E02 값을 유지했다.")
    # Distinguish the prediction from its use as the WSKOWWIN input.
    if ((claim := re.search(r"(?<![A-Za-z])KOWWIN[^,;]{0,45}log\s*Kow[^,;]{0,35}(?:사용자\s*입력|직접\s*입력|수동\s*입력)", sentence, re.I))
            and not re.search(r"WSKOW(?:WIN)?|아니|않|별개", claim.group(), re.I)):
        props = facts["epi_suite"]["celecoxib_experiment06"]["predicted_properties"]
        yield "EPI_KOWWIN_INPUT", (
            f"KOWWIN의 log Kow {props['log_kow']['value']}는 산출 추정값이며 "
            "WSKOWWIN에 사용자 입력한 값이다.")


def rdkit_site_claims(sentence, rows):
    """Compare explicitly labelled hydrazine site/probe observations to CSV."""
    site = re.search(r"hydrazine_?N_?([12])\b", sentence, re.I)
    probe = re.search(r"(\d+(?:\.\d+)?)\s*Å\s*probe", sentence, re.I)
    if not site or not probe:
        return
    distance = float(probe.group(1))
    group = {x["reactive_site"][-1]: x for x in rows if x["molecule"]=="4-sulfamidophenylhydrazine"
             and float(x["path_distance_A"])==distance and x["reactive_site"] in ("hydrazine_N_1","hydrazine_N_2")}
    if site.group(1) not in group:
        return
    row = group[site.group(1)]
    for label, column in (("중앙값|median","median_nearest_heavy_atom_A"),("최소값?|minimum","min_nearest_heavy_atom_A")):
        m = re.search(r"(?:"+label+r")[^,.;]{0,22}?(\d+\.\d+)\s*Å",sentence,re.I)
        if m and not decimal_matches(m.group(1),row[column]):
            yield "RDKIT_SITE_VALUE", f"{row['reactive_site']} {distance:g} Å probe {label}: {m.group(1)} ≠ 원본 {row[column]} Å."
    other = group.get("1" if site.group(1)=="2" else "2")
    if other and float(row["median_nearest_heavy_atom_A"]) < float(other["median_nearest_heavy_atom_A"]) and re.search(r"접근\s*가능성이?\s*상대적으로\s*높|접근이?\s*더\s*용이",sentence) and not re.search(r"않|아니|단정|불가|없",sentence):
        yield "RD_ACCESS_DIRECTION", f"{row['reactive_site']} {distance:g} Å probe 중앙값 {row['median_nearest_heavy_atom_A']}는 다른 N의 {other['median_nearest_heavy_atom_A']} Å보다 짧다. 분자 내 차폐 가능성이지 접근 우세 근거가 아니다."
