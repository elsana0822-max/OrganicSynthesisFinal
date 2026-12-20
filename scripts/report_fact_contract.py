"""Source-bound, compact academic facts, distinct from model-authored interpretation.

Canonical facts are already bound to the current bundle. Supplementary E07
literature notes are pinned to their retained source bytes (LF or CRLF).
No model calls, no new calculations or claims of experimental validation.
"""
import csv
import io
import json
import re
from pathlib import Path

E07_SHA = "d1e95b54817e5b87be1506cc1a22a6170ac6cbc799c9a33b2cf64c2acd86bfe6"

def fact_cards(f, root):
    from report_evidence_tables import HEADINGS, linked
    cards = []
    def add(id, section, text, sources, interpretation):
        cards.append(dict(id=id, section=HEADINGS[section], text=text,
                          sources=sources, interpretation=interpretation))
    def rec(key):
        return f["source_records"][key]["path"]
    def load(key):
        r=f["source_records"][key]
        return json.loads(linked(root,r["path"],r["sha256"]))
    run = Path(*Path(rec("experiment06")).parts[:2])
    note_path = run/"analysis/experiment07/EXPERIMENT07_REPORT.md"
    note = linked(root,note_path,E07_SHA).decode("utf-8-sig")
    pka = re.search(r"p-methylacetophenone pKa (\d+\.\d+)와 methanol (\d+\.\d+)",note)
    if not pka or "DMSO" not in note or "C–H와 S02 N–H는 계산하지 않았다" not in note:
        raise ValueError("E07 acidity evidence is missing or ambiguous")
    e6,e8=load("experiment06"),load("experiment08")
    h=e6["harnesses"]; v=e8["harnesses"]["versions"]
    if e8["harnesses"]["model_calls"] != 0 or h["pi"]["model_call"] or h["feynman"]["model_call"]:
        raise ValueError("Harness record changed; review fact contract")
    if h["pi"]["help_exit_code"] != 0 or h["feynman"]["version_exit_code"] != 0 or h["feynman"]["help_exit_code"] is not None:
        raise ValueError("Harness verification scope changed")
    add("HARNESS",1,f"기록된 OpenCode {v['OpenCode']}, Pi {h['pi']['version']}, Feynman {h['feynman']['version']} 가운데 Pi는 CLI version/help, Feynman은 version만 확인했으며 help는 시간 초과로 중단했다. 동일 모델의 하네스 비교 호출은 0회로 비교 결과가 없다.",
        [rec("experiment06"),rec("experiment08")],"설치/확인과 실제 호출을 구분하고 재현성 비교의 제약을 설명.")
    sx=[x for x in f["route"]["synth_ex"] if x["model_id"]=="synthex"]
    if {x["status"] for x in sx}!={"failed_execution","partial"}: raise ValueError("SynthEx scope changed")
    add("SYNTHEX",1,"SynthEx의 자동 시도는 필수 반응조건 응답 실패와 불완전한 결합 편집(이탈기 없는 N-arylation 및 일반 C–S 절단) 때문에 채택하지 않았다.",
        [rec("integrated_results")],"Critic 통과와 화학적 완전성을 구분.")
    r03=next(x for x in f["route"]["route_comparison"] if x["route_id"]=="AIz-R03")
    if not any(p["smiles"]=="CC(=O)c1ccc(C)cc1" for p in r03["precursors"]): raise ValueError("R03 precursor changed")
    add("R03",2,"R03의 ketone 전구체는 p-methylacetophenone(4-MAP)이며 acetophenone 자체가 아니다. R01의 stock diketone 이전 S01은 문헌 확장이다.",
        [rec("aizynthfinder_routes"),rec("integrated_results")],"다섯 경로의 구조 차이와 선택 이유, S01·S02 메커니즘을 연결.")
    for step,sec in (("S01",3),("S02",4)):
        group=[g for g in f["conditions"] if g["step_id"].endswith(step)]
        ask=next(g for g in group if g["model_id"].startswith("askcos"))
        par=next(g for g in group if g["model_id"]=="parrot")
        if any(c["temperature_original"] is not None for c in par["candidates"]): raise ValueError("Parrot temperature scope changed")
        t=[c["temperature_original"]-273.15 for c in ask["candidates"]]
        add("TEMP_"+step,sec,f"{step} ASKCOS의 온도 범위는 {min(t):.3f}–{max(t):.3f} °C이며 Parrot은 온도를 출력하지 않았다.",
            [rec("conditions")],"문헌 온도 및 순물질 MP/BP와 차이를 해석. 혼합물 상태 단정 금지.")
    groups={ (g["step_id"][-3:],g["model_id"]):g for g in f["conditions"]}
    def third(step,model):
        return next(c for c in groups[(step,model)]["candidates"] if c["rank"]==3)
    if not {"COC(C)(C)C","CO[Na]"}.issubset({a["smi_or_name"] for a in third("S01","askcos_context_recommender")["agents"]}) or not {"C1CCOC1","[H-].[Na+]"}.issubset(set(third("S01","parrot")["solvents"]+third("S01","parrot")["reagents"])):
        raise ValueError("S01 rank-3 chemistry changed")
    if "O" not in {a["smi_or_name"] for a in third("S02","askcos_context_recommender")["agents"]}:
        raise ValueError("S02 rank-3 water changed")
    add("PHASE_S01",3,"4-MAP의 ASKCOS 저온 후보는 순물질 MP 추정보다 낮아 고체 가능성을 시사하고 ETFA는 MP와 BP 사이이다. 혼합물·용해·반응성은 이 비교만으로 확인되지 않는다.",
        [rec("epi_temperature"),rec("experiment08")],"ETFA 휘발성·4-MAP 상 상태와 용매 선택을 연결.")
    add("S01_OPTIONS",3,"S01 ASKCOS 3순위는 MTBE/NaOMe, Parrot 3순위는 THF/NaH이다. HCl과 염기의 중화 및 methoxide의 ethyl ester 알콕시기 교환 가능성이 있으며, Cl의 역할은 확정되지 않았다.",
        [rec("conditions"),str(note_path)],"문헌 ethoxide와 비교하여 우선 검증 후보와 이유, NaH의 수분 민감성, α-H 및 염기 소비를 논의.")
    add("PHASE_S02",4,"Diketone의 추정 MP는 ASKCOS 후보보다 높고 문헌 80 °C보다 낮다. EPI 계산은 neutral hydrazine free base 대상이며 문헌 hydrochloride의 물성으로 대체할 수 없다.",
        [rec("epi_temperature"),rec("experiment08")],"순물질 MP와 실제 반응 혼합물의 차이 및 분리 한계.")
    ask_s02=groups[("S02","askcos_context_recommender")]["candidates"]
    if any(not any(a["smi_or_name"]=="CCO" and a["role"]=="UNKNOWN" for a in c["agents"]) for c in ask_s02):
        raise ValueError("S02 ASKCOS ethanol scope changed")
    add("S02_OPTIONS",4,"S02 ASKCOS의 ethanol은 UNKNOWN 조건 성분(용매 가능성)이며 Parrot 1순위의 용매 슬롯과 구분된다. S02 ASKCOS 3순위의 O는 물(H₂O)이다. 산에 의한 carbonyl 활성화와 hydrazine 양성자화는 상충하며 물은 축합·탈수 평형에 영향을 줄 수 있다.",
        [rec("conditions"),str(note_path)],"에탄올 공통성, 산량/물/온도 후보 우선순위, free base와 hydrochloride 물성 차이 및 후속 검증.")
    sol=f["epi_suite"]["celecoxib_experiment06"]["predicted_properties"]["water_solubility"]
    add("WSKOW_INPUT",4,f"Celecoxib WSKOWWIN의 입력 log Kow는 기존 KOWWIN 추정값 {sol['input_log_kow']}이며, 출력 물 용해도는 {sol['value']} mg/L(25 °C)이다. EPI 예측과 내부 DB 참고값은 실측과 구분된다.",
        [rec("experiment06"),rec("epi")],"증기압·용해도·순물질 상 및 용매/분리에 대한 제한적 해석.")
    d=f["drfp_experiment05"]; a=d["dataset_audit"]; m=d["metrics"]
    yraw=load("yieldbert_raw")
    if "USPTO milligram subset, random test split" not in yraw["checkpoint_scope"] or any(x["applicability"] != "unknown" for x in yraw["outputs"]):
        raise ValueError("Yield-BERT checkpoint scope changed")
    add("YIELD_SCOPE",5,"Yield-BERT는 USPTO milligram random split checkpoint를 사용했으며, 대상 반응군 및 실제 실험 규모에 대한 적용성은 미확인이다. 일치하는 checkpoint의 label mean/std(scaler)가 없어 표준화 원출력을 %로 환산하지 않았다. BH(Buchwald–Hartwig C–N coupling) 전용 XGBoost는 S01/S02 적용 범위 밖이며, DRFP fingerprint와 별도 USPTO Random Forest는 서로 다른 구성요소이다. 채택 AI 수율 null은 0%가 아니다.",
        [rec("yieldbert_raw"),rec("integrated_results"),rec("drfp_metrics")],"문헌 수율과 예측을 구분하고 두 모델의 적용 범위·미채택 이유 설명.")
    if "CC0" not in a["license_note"] or "CC BY-NC-SA 4.0" not in a["license_note"]:
        raise ValueError("Dataset license note changed")
    audit=load("drfp_audit")
    if (audit["labels"]["yield_semantics"]["mean_yield_matches_arithmetic_mean_count"] != audit["rows"]
            or audit["model_candidate"]["yield_filter"] != "[0,100] percent inclusive; preserve raw source elsewhere; exploratory training only"):
        raise ValueError("DRFP label semantics changed")
    add("DRFP_DATA",5,f"yield는 CalculatedYield와 TextMinedYield의 산술평균으로 특허 추출 불확실성이 있으며 검증된 실험 수율이 아니다. 0–100% 범위 밖 label을 제외했다. 공식 split 전체의 범위 밖 label {a['labels']['yield']['outside_0_100']}행은 반복 split을 포함한 행 수이지 독립 반응 수가 아니다. 내부 모델의 지문 설정은 {m['fingerprint']}이다. 데이터 카드(CC0)와 상위 ChemPile-LIFT 카드(CC BY-NC-SA 4.0)의 라이선스 표기가 달라 비상업적 학술 분석으로 한정했다.",
        [rec("drfp_metrics"),rec("drfp_audit")],"실제 두 그래프의 축·범례, baseline 대비 성능·유사도·screen 한계 해석.")
    add("ACIDITY",6,f"Reich–Bordwell 편람의 DMSO pKa는 p-methylacetophenone {pka[1]}, methanol {pka[2]}이다. 동일 용매 비교는 methoxide의 α-H 탈양성자화를 정성적으로 뒷받침하지만 MTBE/THF에 직접 대입할 수 없다. MOPAC pKa 방법은 O–H 대상이며 C–H/N–H pKa는 계산하지 않았다.",
        [str(note_path)],"enolate 평형·생성물 탈양성자화 및 NaH 비교. 확인되지 않은 H₂ pKa 금지.")
    follow={x["structure_id"]:x for x in f["mopac"]["followup_experiment03"]}
    dk=follow["4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione"]
    ns=follow["4-sulfamidophenylhydrazine"]
    def charges(x):
        matched=[v for v in x["attempts"] if abs(v["gradient_norm_kcal_mol_A"]-x["best_gradient_norm_kcal_mol_A"])<1e-8 and abs(v["heat_of_formation_kcal_mol"]-x["best_heat_of_formation_kcal_mol"])<1e-8]
        if len(matched)!=1:raise ValueError("Ambiguous MOPAC charge attempt")
        return {v["atom_index_1based"]:v["net_charge_e"] for v in matched[0]["charges"]}
    c,n=charges(dk),charges(ns)
    add("CHARGE_LIMIT",6,f"선택 구조의 aryl-side carbonyl C({c[6]:+.6f} e)는 CF₃-side C({c[9]:+.6f} e)보다 양전하가 크고 말단 N({n[1]:+.6f} e)은 aryl-bound N({n[2]:+.6f} e)보다 음전하가 크다. 이 전하 분포만으로 말단 N의 CF₃-side 공격이나 실제 반응 순서를 지지한다고 볼 수 없다.",
        [rec("mopac_followup")],"고리 연결성과 전하/접근성의 상충을 구분. PM6/COSMO, GNORM, HCl E02 유지 한계.")
    rd=f["rdkit_accessibility"]["method"]
    counts="/".join(str(x["selected_conformers"]) for x in rd["molecule_atom_maps"])
    distances="/".join(f"{x:g}" for x in rd["distance_grid_A"])
    add("RDKIT_METHOD",7,f"ETKDGv3 {rd['requested_conformers']}개 요청 후 MMFF 최소 에너지 +5 kcal/mol 이내에서 최대 12개를 선별했다(4-MAP/ETFA/diketone/hydrazine 실제 {counts}개). probe 거리 {distances} Å, carbonyl 107° 양방향 및 α-C/N 근사 outward를 사용했다. 반응 중심과 직접 결합 원자를 제외한 분자 내 중원자의 최근접 거리와 {rd['heavy_atom_count_radius_A']:g} Å 이내 개수를 비교했다.",
        [rec("atom_mapping"),rec("accessibility")],"S01 α-C/ETFA 및 S02 C5/C8·N0/N1의 표 중앙값·최소값 해석. 속도/선택성 입증 아님.")
    sr=f["source_records"]["accessibility"]
    rows=[x for x in csv.DictReader(io.StringIO(linked(root,sr["path"],sr["sha256"]).decode("utf-8-sig"))) if float(x["path_distance_A"])==2.5]
    def med(name):
        return "/".join(x["median_nearest_heavy_atom_A"] for x in rows if x["molecule"]==name)
    add("S01_GEOMETRY",7,f"S01의 2.5 Å probe에서 4-MAP α-C outward 중앙값은 {med('4-methylacetophenone')} Å, ETFA carbonyl 양방향은 {med('ethyl_trifluoroacetate')} Å이다. 서로 다른 방향 모델의 분자 내 차폐 지표이며 반응성의 직접 비교는 아니다.",
        [rec("accessibility")],"S01 enolate 형성과 ester 공격의 기하적 근사 한계를 설명.")
    ds=e6["discovery_studio"]
    add("DS_SCOPE",7,f"Discovery Studio {ds['version']}에서 Experiment06의 CPK 구조를 관찰했다. Experiment08은 검은 graphics viewport로 새 시각화·계산에 실패했으며 정량 접근성은 별도 RDKit 분석이다.",
        [rec("experiment06"),rec("experiment08")],"Celecoxib, diketone, hydrazine 세 그림 각각에서 실제 보이는 공간 배치를 설명.")
    # Bibliography is extracted from the retained acidity review, not a guessed DOI.
    for id, label in (("REF_PKA","Reich–Bordwell compilation"),("REF_MOPAC","MOPAC pKa 문서"),("REF_CLAISEN","Claisen mechanism reference")):
        match=re.search(r"\["+re.escape(label)+r"\]\((https?://[^)]+)\)",note)
        if not match: raise ValueError("Missing literature link: "+label)
        add(id,10,label+". "+match[1],[str(note_path)],"본문 인용과 실제 문헌 근거 연결.")
    # Upstream source already recorded in the project's model reference.
    add("REF_SYNTHEX",10,"SynthEx upstream repository. https://github.com/schwallergroup/synthex/tree/submission",
        ["skill/synthesis-report/references/models.md"],"프로젝트에 기록된 실제 도구 출처, 모델 논문의 별도 서지는 확인된 것만 사용.")
    return cards

def render_cards(f,root):
    return {"status":"SOURCE_FACTS_READY_NOT_SCIENTIFIC_APPROVAL","cards":fact_cards(f,root)}
