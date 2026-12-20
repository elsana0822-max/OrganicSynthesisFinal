"""Page-budget diagnostics. Never trim authored content or estimate final pages."""
from __future__ import annotations
import hashlib
import re
from decimal import Decimal
from report_evidence_tables import HEADINGS, exhibits
from report_semantic_checks import analysis_review_findings

LIMIT = 14500
TARGETS = (800,1400,1400,1200,1350,1600,1350,1450,1300,650,1000)
NUMBER = re.compile(r"(?<![\d.])[-+−]?\d+\.\d+(?![\d.])")
PROTECTED = (
    "모델 원리·선정 이유·실제 학습 데이터/입력 및 실패 이유",
    "단계별 반응 메커니즘·조건·문헌 비교와 위치선택성 한계",
    "Yield-BERT checkpoint/적용 영역·DRFP label/필터/누출·성능·적용성",
    "MOPAC 산성도·전자구조·GNORM 및 RDKit 접근성의 의미와 한계",
    "근거 간 상충·후속 판단·본문 인용·그림 해석",
)

# Project-specific fact signatures, not a general semantic model. Synonyms
# identify the same claim across sections even if wording/order differs.
# Keep every occurrence as a review candidate; never delete or infer truth.
TOPICS = {
    "R01/R02 동일 연결성": (r"R0[12]", r"enol|tautomer|토토머|호변", r"동일|같은|중복|독립.{0,10}(?:아니|않)"),
    "R03 다중 변환 미검증": (r"R03", r"단계|edge|변환", r"미검증|검증.{0,12}(?:않|없)|확인.{0,12}(?:않|없)|불명"),
    "R04/R05 동일 N–H 전구체": (r"R04|R05", r"pyrazole|피라졸", r"공유|공통|동일|같은"),
    "S01 화학량론 염기 소비": (r"Claisen|클라이젠|S01|diketone|디케톤", r"염기|sodium|NaO", r"소비|화학량론|1[.]4|탈양성자화"),
    "S02 산 활성화와 친핵성": (r"hydrazine|히드라진|하이드라진", r"양성자화|protonat", r"친핵성|nucleophil"),
    "Yield-BERT scaler 부재": (r"Yield[- ]?BERT", r"scaler|mean/std|평균.{0,15}표준편차|역변환", r"부재|미확인|없|미확보|불가|못"),
    "DRFP 낮은 성능·미채택": (r"DRFP|holdout", r"성능|유사도|R²|MAE|희소|누출", r"낮|부족|미채택|신뢰|채택.{0,10}(?:않|못)|제한"),
    "MOPAC GNORM 미충족": (r"GNORM|기울기", r"0[.]1|수렴|기준|목표", r"미충족|충족.{0,10}(?:못|않)|실패|초과|미달|불완전"),
    "용매별 pKa 비교 한계": (r"pKa|산성도", r"DMSO|용매", r"직접.{0,12}(?:불가|없|않|못)|같은|동일|차이|제한"),
    "RDKit 접근성 한계": (r"probe|접근성|기하|차폐", r"수율|선택성|속도|반응성", r"증명|입증|단정|예측|근거"),
    "하네스 비교 미실행": (r"하네스|harness|Feynman|OpenCode", r"비교|동일.{0,10}모델", r"미실행|미수행|않|못|없|미확인"),
    "AI 수율 미채택과 문헌 구분": (r"수율|yield", r"문헌|literature", r"null|미채택|미산출|예측.{0,15}(?:않|못)|별개|구분"),
}

def semantic_candidates(paragraphs):
    matches = {}
    for lineno, section, line in paragraphs:
        # Paragraph-level matching allows a paraphrased claim to span sentences.
        for topic, patterns in TOPICS.items():
            if all(re.search(pattern,line,re.I) for pattern in patterns):
                matches.setdefault(topic,[]).append((lineno,section,line))
    owners = dict(zip(TOPICS, (HEADINGS[2], HEADINGS[2], HEADINGS[2], HEADINGS[3], HEADINGS[4], HEADINGS[5], HEADINGS[5], HEADINGS[6], HEADINGS[6], HEADINGS[7], HEADINGS[1], HEADINGS[5])))
    result = []
    for topic, items in matches.items():
        if len({section for _,section,_ in items}) < 2:
            continue
        first = next((item for item in items if item[1] == owners[topic]), items[0])
        for lineno, section, line in items:
            if section == first[1]:
                continue
            result.append({"line":lineno,"section":section,"kind":"CROSS_SECTION_TOPIC",
                           "topic":topic,"previous_line":first[0],"previous_section":first[1],"preferred_section":owners[topic],
                           "previous_excerpt":first[2][:210],"excerpt":line[:210],
                           "action":"같은 주장인지 의미를 비교; 담당 절에 상세 근거를 두고 다른 절의 새로운 비교·상충·판단은 반드시 유지"})
    return result


def plan():
    return {"target_chars": [13500, LIMIT], "section_targets": dict(zip(HEADINGS,TARGETS)),
            "protected_content": list(PROTECTED), "page_limit": 20,
            "note": "자동 표/그림/카드는 제외한 산문 예산. 실제 페이지 수는 렌더링만 판정."}

def num(s):
    return Decimal(s.replace("−","-"))

def diagnose(source, facts, root):
    _, tables, literals = exhibits(facts, root)
    sections = {h: {"chars": 0, "target": t, "excess": 0} for h,t in zip(HEADINGS,TARGETS)}
    values = {h: set() for h in HEADINGS}
    for t in tables:
        values[t["section"]].update(num(n) for r in t["rows"] for c in r for n in NUMBER.findall(c))
    candidates, seen, paragraphs = [], {}, []
    section = None
    for lineno, line in enumerate(source.splitlines(),1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section not in sections or line.startswith("#"):
            continue
        sections[section]["chars"] += len(line.strip())
        if section == HEADINGS[-1]:
            continue
        paragraphs.append((lineno, section, line))
        found = set()
        for token in NUMBER.findall(line):
            v = num(token)
            if any(abs(v-x) <= Decimal(10)**v.as_tuple().exponent/2 for x in values[section]):
                found.add(v)
        if len(found)>=6:
            candidates.append({"line":lineno,"section":section,"kind":"TABLE_NUMBER_LIST","matched_values":len(found),
                "excerpt":line[:210],"action":"표가 제공하는 수치 재나열만 제거; 해석과 비교에 필요한 수치는 보존"})
        for sentence in re.split(r"(?<=[.!?])\s+",line):
            sentence = sentence.strip()
            if len(sentence)<65:
                continue
            if sentence in seen:
                candidates.append({"line":lineno,"section":section,"kind":"EXACT_REPEAT","previous_line":seen[sentence],
                    "excerpt":sentence[:210],"action":"동일 문장 반복만 정리; 새 해석은 유지"})
            seen.setdefault(sentence,lineno)
    candidates.extend(semantic_candidates(paragraphs))
    for v in sections.values():
        v["excess"]=max(0,v["chars"]-v["target"])
    total=sum(v["chars"] for v in sections.values())
    return {**plan(),"authored_chars":total,"sections":sections,
            "automatic_literal_chars":sum(map(len,literals)),
            "redundancy_candidates":candidates,
            "protected_review":analysis_review_findings(source),
            "substantial_over_budget_with_repetition":total>LIMIT+1000 and len({c["line"] for c in candidates})>=2,
            "substantial_over_budget":total>LIMIT+1000,
            "draft_sha256":hashlib.sha256(source.encode("utf-8")).hexdigest(),
            "scientific_review_verified":False}
