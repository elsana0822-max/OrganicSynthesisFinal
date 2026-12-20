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
    candidates, seen = [], {}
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
    for v in sections.values():
        v["excess"]=max(0,v["chars"]-v["target"])
    total=sum(v["chars"] for v in sections.values())
    return {**plan(),"authored_chars":total,"sections":sections,
            "automatic_literal_chars":sum(map(len,literals)),
            "redundancy_candidates":candidates,
            "protected_review":analysis_review_findings(source),
            "substantial_over_budget_with_repetition":total>LIMIT+1000 and len({c["line"] for c in candidates})>=2,
            "draft_sha256":hashlib.sha256(source.encode("utf-8")).hexdigest(),
            "scientific_review_verified":False}
