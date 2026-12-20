"""Deterministic Celecoxib exhibits from verified canonical facts and linked originals.
The author owns scientific interpretation, not transcription. No model/API calls.
"""
import csv
import hashlib
import io
import json
import math
import re
from pathlib import Path

HEADINGS = (
    "선정 이유와 연구 질문", "모델과 연구 방법", "합성 경로와 반응 메커니즘",
    "S01 조건 및 물성 검토", "S02 조건 및 물성 검토", "수율 모델 성능과 적용 범위",
    "MOPAC 전자구조 분석", "구조 시각화와 반응 중심 접근성", "종합 논의", "결론", "참고문헌",
)
NAMES = {
    "4-methylacetophenone": "4-MAP", "ethyl trifluoroacetate": "ETFA",
    "4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione": "diketone",
    "4-sulfamidophenylhydrazine": "hydrazine", "hydrogen chloride": "HCl",
}
def short(s):
    return NAMES.get(s, s)

def fmt(x, n=6):
    return "미확인" if x is None else (f"{x:.{n}g}" if isinstance(x, float) else str(x))

def linked(root, path, digest):
    p = (root / path).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError("Evidence path escapes repository")
    data = p.read_bytes()
    if digest not in (hashlib.sha256(data).hexdigest(), hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest(), hashlib.sha256(data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")).hexdigest()):
        raise ValueError(f"Evidence hash mismatch: {path}")
    return data

# Presentation only: remove a repeated value only if the original statement
# and the corresponding source-derived table both match. The complete cards
# remain unchanged in authoring_cards.json and the source proof.
_CARD_DISPLAY = {
    "TEMP_S01": (
        "S01 ASKCOS의 온도 범위는 -5.033–-2.418 °C이며 Parrot은 온도를 출력하지 않았다.",
        "S01 온도 후보는 ASKCOS 표에 제시했으며 Parrot은 온도를 출력하지 않았다.",
        "모델별 조건 후보", ("-5.033 °C", "-2.418 °C")),
    "TEMP_S02": (
        "S02 ASKCOS의 온도 범위는 25.489–28.660 °C이며 Parrot은 온도를 출력하지 않았다.",
        "S02 온도 후보는 ASKCOS 표에 제시했으며 Parrot은 온도를 출력하지 않았다.",
        "모델별 조건 후보", ("25.489 °C", "28.660 °C")),
    "WSKOW_INPUT": (
        "Celecoxib WSKOWWIN의 입력 log Kow는 기존 KOWWIN 추정값 3.47이며, 출력 물 용해도는 4.341 mg/L(25 °C)이다. EPI 예측과 내부 DB 참고값은 실측과 구분된다.",
        "Celecoxib WSKOWWIN에는 기존 KOWWIN 추정 log Kow를 입력했다. EPI 예측과 내부 DB 참고값은 실측과 구분된다.",
        "Celecoxib EPI 추가 물성", ("3.47", "4.341 mg/L (25 °C)")),
    "DRFP_DATA": (
        "yield는 CalculatedYield와 TextMinedYield의 산술평균으로 특허 추출 불확실성이 있으며 검증된 실험 수율이 아니다. 0–100% 범위 밖 label을 제외했다. 공식 split 전체의 범위 밖 label 699행은 반복 split을 포함한 행 수이지 독립 반응 수가 아니다. 내부 모델의 지문 설정은 DRFP 2048-bit, default min_radius=0 radius=3 rings=true이다. 데이터 카드(CC0)와 상위 ChemPile-LIFT 카드(CC BY-NC-SA 4.0)의 라이선스 표기가 달라 비상업적 학술 분석으로 한정했다.",
        "yield는 CalculatedYield와 TextMinedYield의 산술평균으로 특허 추출 불확실성이 있으며 검증된 실험 수율이 아니다. 0–100% 범위 밖 label을 제외했다. 공식 split 전체의 범위 밖 label 699행은 반복 split을 포함한 행 수이지 독립 반응 수가 아니다. 데이터 카드(CC0)와 상위 ChemPile-LIFT 카드(CC BY-NC-SA 4.0)의 라이선스 표기가 달라 비상업적 학술 분석으로 한정했다.",
        "데이터 감사 및 모델 설정", ("DRFP 2048-bit, default min_radius=0 radius=3 rings=true",)),
    "CHARGE_LIMIT": (
        "선택 구조의 aryl-side carbonyl C(+0.652541 e)는 CF₃-side C(+0.560169 e)보다 양전하가 크고 말단 N(-0.430976 e)은 aryl-bound N(-0.324624 e)보다 음전하가 크다. 이 전하 분포만으로 말단 N의 CF₃-side 공격이나 실제 반응 순서를 지지한다고 볼 수 없다.",
        "선택 구조의 aryl-side carbonyl C는 CF₃-side C보다 양전하가 크고 말단 N은 aryl-bound N보다 음전하가 크다. 이 전하 분포만으로 말단 N의 CF₃-side 공격이나 실제 반응 순서를 지지한다고 볼 수 없다.",
        "선택 E03 MOPAC 반응 중심 전하", ("0.652541", "0.560169", "-0.430976", "-0.324624")),
    "S01_GEOMETRY": (
        "S01의 2.5 Å probe에서 4-MAP α-C outward 중앙값은 4.758 Å, ETFA carbonyl 양방향은 3.052/3.053 Å이다. 서로 다른 방향 모델의 분자 내 차폐 지표이며 반응성의 직접 비교는 아니다.",
        "S01의 2.5 Å probe에서 4-MAP α-C outward와 ETFA carbonyl 양방향의 거리 중앙값은 서로 다른 방향 모델의 분자 내 차폐 지표이며 반응성의 직접 비교는 아니다.",
        "RDKit 0-based", ("4.758", "3.052", "3.053")),
}


def display_card_text(card, tables):
    rule = _CARD_DISPLAY.get(card["id"])
    if rule and card["text"] == rule[0]:
        _, compact, title, tokens = rule
        for table in tables:
            if table["section"] == card["section"] and title in table["title"]:
                cells = [cell for row in table["rows"] for cell in row]
                if all(any(re.search(r"(?<![\d.])" + re.escape(token) + r"(?![\d.])", cell)
                           for cell in cells) for token in tokens):
                    return compact
    return card["text"]


def exhibits(f, root):
    blocks = {h: [] for h in HEADINGS}
    tables, literals = [], []
    def prose(sec, s):
        blocks[HEADINGS[sec]].append(s)
        literals.append(s)
    def table(sec, title, headers, rows):
        rows = [[str(c) for c in r] for r in [headers, *rows]]
        if any(len(r) != len(headers) for r in rows):
            raise ValueError(title)
        tables.append({"title": title, "section": HEADINGS[sec], "rows": rows})
        def line(r):
            return "| " + " | ".join("`"+c+"`" for c in r) + " |"
        blocks[HEADINGS[sec]].append(title + "\n\n" + line(rows[0]) + "\n| " +
            " | ".join("---" for _ in headers) + " |\n" + "\n".join(map(line, rows[1:])))
    route = f["route"]
    steps = route["route_interpretation"]["expanded_forward_steps"]
    if len(steps)!=2 or len(route["route_comparison"])!=5:
        raise ValueError("Expected two expanded steps and five source candidates")
    table(2, "표: AiZynthFinder 원본 경로 후보 (stock은 공급원 분류, 점수는 수율 아님)",
          ["경로", "전구체 SMILES (stock)", "state score"], [
              [r["route_id"], "; ".join(p["smiles"]+" ("+("Y" if p["in_stock"] else "N")+")" for p in r["precursors"]),
               fmt(r["score"]["state score"], 9)] for r in route["route_comparison"]])
    aliases = dict(zip([*steps[0]["reactants"], steps[0]["product_smiles"], steps[1]["reactants"][1]],
                       ["4-MAP", "ETFA", "diketone", "hydrazine"]))
    prose(2,"약어: 4-MAP = 4-methylacetophenone; ETFA = ethyl trifluoroacetate; diketone = 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione; hydrazine = 4-sulfamidophenylhydrazine (free base).")
    for step in steps:
        prose(2,step["step_id"]+" 정방향 반응 SMILES")
        blocks[HEADINGS[2]].append("```\n"+step["reaction_smiles"]+"\n```")
        literals.append(step["reaction_smiles"])
    table(2,"표: 생성물 결합 및 치환 위치 (문헌 경로 구조 해석)",["단계","결합","생성물 위치"],[
        ["S02","terminal N2 → CF3-side C3","C3/CF3"],
        ["S02","aryl-bound N1 → aryl-side C5","N1/sulfamoylphenyl; C5/p-tolyl"]])
    prose(2,"모델 화학종 표기: Cl/[ClH]은 중성 HCl 그래프; CCO=ethanol, CCOCC=diethyl ether, COC(C)(C)C=MTBE, C1CCOC1=THF, CO=methanol, O=water, CO[Na]/C[O-].[Na+]=sodium methoxide, [H-].[Na+]=sodium hydride, CCOC(C)=O=ethyl acetate.")
    for index, step in enumerate(steps):
        sec=3+index
        c=step["conditions"]
        table(sec,"표: "+step["step_id"]+" 문헌 batch 조건 (SR2021)",["항목","문헌 보고값"],[
            ["시약 당량","; ".join(f"{short(k)} {v}" for k,v in c["equiv"].items())],
            ["염기",c["base"]+(f"; {c['base_equiv']} eq (화학량론적 염기)" if "base_equiv" in c else "")],
            ["용매 / 온도 / 시간",f"{c['solvent']}; {c['temperature_c']} °C; {c['duration_h']} h"],
            ["농도",f"{c['concentration_m']} M ({c['concentration_basis']})"],
            ["분리수율",f"{step['reported_yield']['value_percent']}% (문헌, AI 아님)"]])
        groups=[g for g in f["conditions"] if g["step_id"]==step["step_id"]]
        if len(groups)!=2 or any(len(g["candidates"])!=3 for g in groups):
            raise ValueError("Missing condition candidates")
        rows=[]
        for g in groups:
            for a in g["candidates"]:
                if "agents" in a:
                    agents="; ".join(f"{aliases.get(v['smi_or_name'],v['smi_or_name'])} ({'R' if v['role']=='REACTANT' else v['role'][0]}; {fmt(v['amt'])})" for v in a["agents"])
                    t=a["temperature_original"]
                    temp=f"{t:.3f} K / {t-273.15:.3f} °C" if t is not None else "미제공"
                    model="ASKCOS"
                else:
                    agents="용매: "+", ".join(a["solvents"])+"; 시약: "+(", ".join(a["reagents"]) or "미제공")
                    model="Parrot"; temp="미제공"
                rows.append([model, a["rank"], f"{a['score_name']} {fmt(a['score'],8)}",temp,agents])
        table(sec,"표: 모델별 조건 후보 (R=REACTANT, U=UNKNOWN; ASKCOS amt 단위 미확인, 당량 아님)",
              ["모델","순위","원점수","온도 (Kelvin/°C)","화학종 (role; amt)"],rows)
    epi=f["epi_suite"]["compounds"]
    if len(epi)!=5: raise ValueError("Missing EPI compounds")
    table(4,"표: EPI Suite MPBPWIN 및 WSKOWWIN 추정과 내부 DB (순물질, °C; 용해도 mg/L, 25 °C)",
          ["물질","MP 추정","BP 추정","DB MP/BP","WSKOWWIN"],[
           [("hydrazine (free base)" if "hydrazine free base" in x["name"] else short(x["name"])),fmt(x["predicted_mp_c"]),fmt(x["predicted_bp_c"]),
            fmt(x.get("epi_internal_database_mp_c"))+" / "+fmt(x.get("epi_internal_database_bp_c")),
            ("추가 물성 표 참조" if x["name"] == "Celecoxib" and x.get("wskowwin_water_solubility_mg_l_25c") is None
             else fmt(x.get("wskowwin_water_solubility_mg_l_25c")))] for x in epi])
    p=f["epi_suite"]["celecoxib_experiment06"]["predicted_properties"]
    mw=f["epi_suite"]["celecoxib_experiment06"]["input_formula_and_mw_as_reported"]["molecular_weight"]
    sol=p["water_solubility"]["value"]
    table(4,"표: Celecoxib EPI 추가 물성 (실측값 아님)",["항목","값"],[
          ["KOWWIN log Kow",fmt(p["log_kow"]["value"])],
          ["WSKOWWIN / 환산 logS",f"{sol} mg/L (25 °C); {math.log10(sol/1000/mw):.3f} (mol/L 기준)"],
          ["증기압 (25 °C)",f"{p['vapor_pressure_25C'][0]['value']:.3g} mm Hg"]])
    d=f["drfp_experiment05"]; m=d["metrics"]; a=d["dataset_audit"]; dom=d["domain_summary"]
    table(5,"표: 수율 모델 원출력과 채택 여부",["단계","Yield-BERT 표준화 원출력","AI 수율","DRFP 최대 Tanimoto"],[
          [x["step_id"],fmt(x["normalized_output"],9),"null (미채택)",fmt(dom["target_domain"][x["step_id"][-3:]]["max_similarity"],6)]
          for x in f["yieldbert"]["raw_outputs"]])
    table(5,"표: Experiment05 DRFP Random Forest 검증 (MAE/RMSE: %p)",["구분","MAE","RMSE","R²"],[
          ["RF",fmt(m["test"]["MAE_percentage_points"]),fmt(m["test"]["RMSE_percentage_points"]),fmt(m["test"]["R2"])],
          ["train mean",fmt(m["baseline_test"]["MAE_percentage_points"]),fmt(m["baseline_test"]["RMSE_percentage_points"]),fmt(m["baseline_test"]["R2"])]])
    table(5,"표: 데이터 감사 및 모델 설정",["항목","원기록"],[
          ["데이터 출처 / revision",a["source_dataset"]+"; "+a["revision"]],
          ["원자료/공식 split",f"{a['rows']}; "+", ".join(f"{k}={v}" for k,v in a["rows_by_split"].items())],
          ["공식 split 중복",str(a["cross_split_overlap_unique_reactions"]["train"])+" (공식 split 동일)"],
          ["범위 밖 yield / 내부 pool",f"{a['labels']['yield']['outside_0_100']} / {dom['train_pool_rows']}"],
          ["내부 holdout",f"train {m['rows']['train']}; test {m['rows']['test']}"],
          ["coarse screen",f"Claisen {a['class_screens']['claisen']['train']}; pyrazole {a['class_screens']['pyrazole_cyclocondensation']['train']}"],
          ["DRFP",m["fingerprint"]],
          ["RF 설정",", ".join(f"{k}={v}" for k,v in m["settings"].items())]])
    initial={x["structure_id"]:x for x in f["mopac"]["initial_experiment02"]}
    follow=f["mopac"]["followup_experiment03"]
    if len(initial)!=6 or len(follow)!=6: raise ValueError("Missing MOPAC structures")
    rows=[]; charge_rows=[]
    keys=("heat_of_formation_kcal_mol","homo_eV","lumo_eV","homo_lumo_gap_eV","gradient_norm_kcal_mol_A")
    best=("best_heat_of_formation_kcal_mol","best_homo_eV","best_lumo_eV","best_gap_eV","best_gradient_norm_kcal_mol_A")
    sites={"4-MAP": [(1,"α-C"),(2,"carbonyl C")],"ETFA":[(4,"carbonyl C")],
           "diketone":[(6,"aryl-side C"),(9,"CF3-side C")],"hydrazine":[(1,"terminal N"),(2,"aryl N")]}
    for x in follow:
        n=short(x["structure_id"]); prev=initial[x["structure_id"]]
        rows.append([n, "; ".join(fmt(prev[k],9) for k in keys), "; ".join(fmt(x[k],9) for k in best),
                     x["best_attempt"],"yes" if x["gnorm_target_met"] else "no"])
        matches=[v for v in x["attempts"] if all(math.isclose(v[k],x[b],abs_tol=1e-8) for k,b in zip(keys,best))]
        if n in sites:
            if len(matches)!=1: raise ValueError("Ambiguous selected MOPAC attempt: "+n)
            charges={v["atom_index_1based"]:v["net_charge_e"] for v in matches[0]["charges"]}
            for i,label in sites[n]: charge_rows.append([n,label,i,f"{charges[i]:.6f}"])
    table(6,"표: E02/E03 선택 결과 (순서: ΔHf kcal/mol; HOMO, LUMO, gap eV; GNORM kcal/mol/Å; HCl E02 유지)",
          ["물질","E02","E03","선택 기록","GNORM 목표"], rows)
    prose(6, "MOPAC E02/E03: SCF 및 정상 종료와 GNORM 목표 충족 여부는 별개. E03 목표 GNORM은 "+fmt(follow[0]["gnorm_target"])+" kcal/mol/Å.")
    table(6,"표: 선택 E03 MOPAC 반응 중심 전하 (1-based, e)",["물질","위치","atom","charge"],charge_rows)
    sr=f["source_records"]["accessibility"]
    csv_bytes=linked(root,sr["path"],sr["sha256"])
    rdmap={"4-methylacetophenone":"S01 4-MAP C0","ethyl_trifluoroacetate":"S01 ETFA C3",
           "4-sulfamidophenylhydrazine":"S02 hydrazine", "diketone":"S02 diketone"}
    rows=[]
    for x in csv.DictReader(io.StringIO(csv_bytes.decode("utf-8-sig"))):
        if float(x["path_distance_A"])!=2.5: continue
        n=rdmap[x["molecule"]]; site=x["reactive_site"]
        if x["molecule"]=="diketone": n+=" C5 aryl" if site.endswith("_1") else " C8 CF3"
        if x["molecule"]=="4-sulfamidophenylhydrazine": n+=" N0" if site.endswith("_1") else " N1"
        rows.append([n,x["approach_model"],x["n_conformer_directions"],x["median_nearest_heavy_atom_A"],x["min_nearest_heavy_atom_A"],x["median_heavy_atom_count_within_2A"]])
    if len(rows)!=9: raise ValueError("Missing RDKit probe rows")
    table(7,"표: RDKit 0-based, probe 거리 2.5 Å (최근접 중원자 거리 Å)",["반응 중심","방향","n","중앙값","최소","2 Å 내 수"],rows)
    rec=route["literature_records"][0]
    runbase=Path(sr["path"]).parts[:2]
    lit=json.loads(linked(root,Path(*runbase)/rec["raw_path"],rec["sha256"]))
    z=lit["reported_route_summary"]
    prose(8,f"SR2021 문헌 batch 요약: 분리수율 {z['yield_percent']}%, 총 반응 유지시간 {z['total_reaction_duration_h']} h (논문 보고값; 프로젝트 실측 또는 AI 예측 아님).")
    citation=lit["source"]
    prose(10,"[SR2021] "+", ".join(citation["authors"])+". "+citation["title"]+". "+citation["journal"]+f", {citation['year']}, {citation['volume']}, {citation['pages']}. DOI: {citation['doi']}")
    # Source-bound factual paragraphs are verified by the same literal
    # preservation mechanism as SMILES and bibliographic evidence.
    from report_fact_contract import fact_cards
    grouped = {h: [] for h in HEADINGS}
    for card in fact_cards(f, root):
        display = display_card_text(card, tables)
        if card["section"] == HEADINGS[10]:
            prose(10, display)
        else:
            grouped[card["section"]].append(display)
            literals.append(display)
    for section, displays in grouped.items():
        if displays:
            blocks[section].append(" ".join(displays))
    return blocks,tables,literals

def assemble(source, facts, root):
    blocks,tables,literals=exhibits(facts,root)
    if re.search(r"(?m)^\s*\||^\s*(?:```|~~~)|^.*\|\s*:?-{3,}:?\s*(?:\||$)|!\[|>>",source):
        raise ValueError("Author draft must contain prose only; tables, SMILES and images are automatic")
    matches=list(re.finditer(r"(?m)^##\s+(.+?)\s*$",source))
    if [m.group(1) for m in matches]!=list(HEADINGS):
        raise ValueError("Use exact 11 outline headings")
    from report_fact_contract import fact_cards
    displayed = {h: [] for h in HEADINGS}
    for card in fact_cards(facts, root):
        if card["section"] != HEADINGS[10]:
            displayed[card["section"]].append(display_card_text(card, tables))
    output=[source[:matches[0].start()].strip()]
    for i,m in enumerate(matches):
        body=source[m.end():matches[i+1].start() if i+1<len(matches) else len(source)].strip()
        if not body: raise ValueError("Empty author section: "+m.group(1))
        section = m.group(1)
        section_blocks = list(blocks[section])
        cards = displayed[section]
        if cards:
            # The exact complete display must already occur in this section.
            # Never infer semantic equivalence or remove author prose.
            if section_blocks[-1] != " ".join(cards):
                raise ValueError("Automatic fact-card display order changed")
            remaining = [c for c in cards if c not in body]
            section_blocks = section_blocks[:-1] + ([" ".join(remaining)] if remaining else [])
        output.extend([m.group(0).strip(),body,*section_blocks])
    return "\n\n".join(output)+"\n",tables,literals

def verify_rendered(body, rows, facts, root):
    _,tables,literals=exhibits(facts,root)
    failures=[]; pos=0
    for t in tables:
        wanted=t["rows"]
        if t["title"] not in body: failures.append("automatic table caption missing/changed: "+t["title"])
        found=next((i for i in range(pos,len(rows)) if rows[i:i+len(wanted)]==wanted),None)
        if found is None: failures.append("automatic evidence table missing/changed: "+t["title"])
        else: pos=found+len(wanted)
    for s in literals:
        if s not in body: failures.append("automatic evidence text missing/changed: "+s[:100])
    return failures
