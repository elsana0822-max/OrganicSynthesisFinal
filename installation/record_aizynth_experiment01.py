from __future__ import annotations
import hashlib,json,shutil
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import inchi,rdMolDescriptors
from rdkit.Chem.MolStandardize import rdMolStandardize
w=Path(r"C:\OrganicSynthesisWorkspace"); repo=w/"repositories"/"OrganicSynthesisFinal"
run=repo/"runs"/"celecoxib-20261214-experiment01"; raw=run/"raw"/"aizynthfinder"; raw.mkdir(parents=True,exist_ok=True)
source=w/"verification"/"aizynth"/"celecoxib_local_search.json"
status=json.loads((w/"verification"/"aizynth"/"status.json").read_text(encoding="utf-8"))
trees=json.loads(source.read_text(encoding="utf-8"))
target_data=json.loads((repo/"inputs"/"celecoxib.json").read_text(encoding="utf-8"))
mol=Chem.MolFromSmiles(target_data["smiles"])
target_key=inchi.MolToInchiKey(mol)
if target_key!=target_data["inchikey"]: raise SystemExit("Target InChIKey mismatch")
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def walk(node):
    if node.get("type")=="reaction": yield node
    for child in node.get("children",[]) or []: yield from walk(child)
def leaves(node):
    if node.get("type")=="mol" and not node.get("children"): yield node
    for child in node.get("children",[]) or []: yield from leaves(child)
routes=[]
for i,tree in enumerate(trees,1):
    root=Chem.MolFromSmiles(tree["smiles"])
    if root is None or inchi.MolToInchiKey(root)!=target_key: raise SystemExit(f"tree {i} target mismatch")
    reactions=list(walk(tree)); leaf_nodes=list(leaves(tree))
    precursors=[x["smiles"] for x in leaf_nodes]
    routes.append({"route_id":f"AIz-R{i:02d}","raw_tree_index":i,
      "retrosynthetic_reaction_smiles":[x.get("smiles") for x in reactions],
      "mapped_reaction_smiles":[x.get("metadata",{}).get("mapped_reaction_smiles") for x in reactions],
      "precursors":[{"smiles":x["smiles"],"in_stock":x["in_stock"],
                     "inchikey":inchi.MolToInchiKey(Chem.MolFromSmiles(x["smiles"]))}
                    for x in leaf_nodes],
      "score":tree.get("scores"),"search_metadata":tree.get("metadata"),
      "template_metadata":[{k:v for k,v in x.get("metadata",{}).items() if k in
        ("policy_name","policy_probability","policy_probability_rank","template_code","classification","library_occurence","template_hash")}
        for x in reactions]})
# R01/R02 beta-diketone tautomers.
r01=routes[0]["precursors"][1]["smiles"]; r02=routes[1]["precursors"][1]["smiles"]
en=rdMolStandardize.TautomerEnumerator()
m1=Chem.MolFromSmiles(r01); m2=Chem.MolFromSmiles(r02)
tautomer_equal=Chem.MolToSmiles(en.Canonicalize(m1))==Chem.MolToSmiles(en.Canonicalize(m2))
formula_equal=rdMolDescriptors.CalcMolFormula(m1)==rdMolDescriptors.CalcMolFormula(m2)
if not tautomer_equal or not formula_equal: raise SystemExit("R01/R02 tautomer validation failed")
# Validate the two forward steps and product identity.
acetophenone="CC(=O)c1ccc(C)cc1"
etfa="CCOC(=O)C(F)(F)F"
dione="Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1"
hydrazine="NNc1ccc(S(N)(=O)=O)cc1"
hcl="[ClH]"
target=Chem.MolToSmiles(mol)
step1=f"{acetophenone}.{etfa}>>{dione}"
step2=f"{dione}.{hydrazine}.{hcl}>>{target}"
def parse_side(side):
    return [Chem.MolFromSmiles(x) for x in side.split(".")]
def formula_sum(side):
    from collections import Counter
    total=Counter()
    for m in parse_side(side):
        if m is None: raise SystemExit(f"Invalid SMILES in equation: {side}")
        formula=rdMolDescriptors.CalcMolFormula(m)
        import re
        for el,n in re.findall(r"([A-Z][a-z]?)(\d*)",formula): total[el]+=int(n or 1)
    return total
# Stoichiometric checks; S1 produces ethanol; S2 produces 2 waters and returns HCl.
s1_left=formula_sum(step1.split(">>")[0]); s1_right=formula_sum(dione+".CCO")
s2_left=formula_sum(step2.split(">>")[0]); s2_right=formula_sum(target+".O.O.[ClH]")
if s1_left!=s1_right or s2_left!=s2_right: raise SystemExit(f"Atom balance mismatch: {s1_left-s1_right}; {s2_left-s2_right}")
if inchi.MolToInchiKey(Chem.MolFromSmiles(target))!=target_data["inchikey"]: raise SystemExit("Expanded route product mismatch")
# Preserve existing original local-search artifacts byte for byte in this project run.
for src,dst in [(source,raw/"celecoxib_local_search.original.json"),
                (w/"verification"/"aizynth"/"status.json",raw/"local_search_status.original.json"),
                (w/"models"/"aizynth-data"/"config.yml",raw/"aizynth_config.original.yml")]:
    if dst.exists(): raise SystemExit(f"Refusing to overwrite {dst}")
    shutil.copy2(src,dst)
exec_record={
 "model_id":"aizynthfinder","source":"https://github.com/MolecularAI/aizynthfinder",
 "version":status["model"],"python":status["python"],"device":status["device"],
 "origin":"pre-existing local setup inference artifact reused for this project experiment; not rerun in this task",
 "command":None,"command_status":"not preserved in source artifact; do not invent exact argv",
 "exit_code":status["command_exit_code"],"search_seconds":status["search_seconds"],
 "iterations":status["iterations"],"nodes":status["nodes"],"routes":status["routes"],
 "solved_routes":status["solved_routes"],"raw_tree_count":len(trees),
 "config_path":"C:/OrganicSynthesisWorkspace/models/aizynth-data/config.yml",
 "config_sha256":digest(raw/"aizynth_config.original.yml"),
 "source_raw_path":"verification/aizynth/celecoxib_local_search.json",
 "source_raw_sha256":digest(source),
 "stock_and_policy":"Official local config uses USPTO/Ringbreaker ONNX expansion policies, USPTO filter, ZINC HDF5; R01-R05 leaves explicitly marked in stock in the raw trees.",
 "target_inchikey":target_key
}
(raw/"execution.json").write_text(json.dumps(exec_record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
route_record={
 "format":"celecoxib-route-reactions-v1","target_id":"celecoxib","target_smiles":target,
 "target_inchikey":target_key,"source_model":"AiZynthFinder 4.4.1",
 "source_revision":"local setup artifact; exact CLI commit is recorded separately in installation manifests",
 "source_raw_path":"raw/aizynthfinder/celecoxib_local_search.original.json",
 "source_raw_sha256":digest(raw/"celecoxib_local_search.original.json"),
 "route_search":{"iterations":status["iterations"],"nodes":status["nodes"],"routes":status["routes"],"solved_routes":status["solved_routes"],"device":"CPU","command_exit_code":status["command_exit_code"]},
 "route_comparison":routes,
 "selected_route_id":"AIz-R01-LITEXP",
 "selection_reason":"R01 is a one-step AiZynthFinder pyrazole cyclocondensation disconnection whose 1,3-diketone and hydrazine leaves are both flagged in stock. Unlike R03, it does not collapse the preparation of the diketone and ring closure into one three-precursor template. R01 has a direct literature match at its cyclocondensation; its diketone leaf is expanded by a separately labelled literature step.",
 "selected_route_source_type":"AiZynthFinder route with one literature-supported expansion of an AiZynthFinder-stock intermediate; not wholly AI-generated",
 "tautomer_analysis":{"R01_keto_smiles":r01,"R02_enol_smiles":r02,"same_formula":formula_equal,
  "same_rdkit_canonical_tautomer":tautomer_equal,"formula":rdMolDescriptors.CalcMolFormula(m1),
  "interpretation":"R01 and R02 differ only by beta-diketone keto/enol tautomer representation; count them as one chemical disconnection family, not independent route diversity."},
 "route_interpretation":{
  "ai_original_forward_reaction_smiles":f"{dione}.{hydrazine}>>{target}",
  "expanded_forward_steps":[
   {"route_id":"AIz-R01-LITEXP","step_id":"AIZ-R01-S01","source_type":"literature_expansion_of_AIz_stock_leaf",
    "reaction_smiles":step1,"balanced_equation":f"{acetophenone}.{etfa}>>{dione}.CCO",
    "reaction_class":"Claisen condensation","reactants":[acetophenone,etfa],"product_smiles":dione,
    "conditions":{"base":"sodium ethoxide in situ from sodium metal","base_equiv":1.4,
      "solvent":"absolute ethanol","temperature_c":25,"duration_h":3,"equiv":{"4-methylacetophenone":1.0,"ethyl trifluoroacetate":1.1},
      "concentration_m":0.71,"concentration_basis":"4-methylacetophenone"},
    "reported_yield":{"value_percent":100,"type":"isolated","source_id":"SR2021","note":"author-reported isolated yield; not remeasured or an AI prediction."}},
   {"route_id":"AIz-R01-LITEXP","step_id":"AIZ-R01-S02","source_type":"AiZynthFinder_R01; independently literature-matched",
    "reaction_smiles":step2,"balanced_equation":f"{dione}.{hydrazine}.{hcl}>>{target}.O.O.{hcl}",
    "parrot_model_input_reaction_smiles":f"{dione}.{hydrazine}.{hcl}>>{target}",
    "reaction_class":"pyrazole cyclocondensation",
    "reactants":[dione,hydrazine,hcl],"product_smiles":target,
    "conditions":{"reactant_salt":"4-sulfamidophenylhydrazine hydrochloride","equiv":{"diketone":1.1,"hydrazine_hydrochloride":1.0},
      "solvent":"absolute ethanol","temperature_c":80,"duration_h":17,"concentration_m":0.08,
      "concentration_basis":"diketone [5]","base":"not specified in selected protocol"},
    "reported_yield":{"value_percent":90,"type":"isolated","source_id":"SR2021","note":"author-reported step yield; hydrazine hydrochloride basis; not an AI prediction."}}
  ],
  "stoichiometric_validation":{"target_inchikey_matches":True,"step1_atom_balanced_with_ethanol":True,
    "step2_atom_balanced_with_two_waters_and_regenerated_hcl":True}
 },
 "interpretation_cautions":[
  "AIzynthFinder original R01 contains only the cyclocondensation because its diketone leaf is already in the configured stock.",
  "The expanded first step is taken from the selected paper and is not an AiZynthFinder prediction.",
  "R03 lists 4-methylacetophenone, ethyl trifluoroacetate and hydrazine as three co-precursors in one template. The selected paper reports a separate Claisen condensation and cyclocondensation; treat R03 as a compressed/telescoped-looking model representation, not proof of a one-step reaction.",
  "R04/R05 are alternative aryl-fluoride/aryl-bromide N-arylation disconnections and were not selected because their one-step reaction conditions and regioselective feasibility lack literature validation in the selected baseline.",
  "AiZynthFinder solved/in-stock flags are model-stock classifications, not experimental yield or route validation."
 ],
 "literature":{"source_id":"SR2021","doi":"10.1039/D0RE00346H","url":"https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h"}
}
out=raw/"route_reactions.json"
if out.exists(): raise SystemExit(f"Refusing to overwrite {out}")
out.write_text(json.dumps(route_record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
analysis="""# AiZynthFinder Celecoxib 경로 비교 및 대표 경로

## 원본 실행 자료

로컬 설치 확인 때 생성된 원본 tree를 재사용했다. 원본은 verification/aizynth/celecoxib_local_search.json이며, 프로젝트 실행 폴더에 바이트 그대로 복사하고 SHA-256을 기록했다. 대상 InChIKey는 RDKit에서 RZEKVGVHFLEQIL-UHFFFAOYSA-N으로 확인되어 입력과 일치한다. 설정은 기존 ONNX USPTO/Ringbreaker expansion, USPTO filter, ZINC HDF5 stock이다. 원본 tree 5개 모두 목표 구조가 같고 모든 최종 precursor leaf에 in_stock=true가 기록되어 있다. 원본 run의 정확한 argv/stdout은 보존 자료에서 찾지 못했으므로 새로 만들어 적지 않았다. Colab 원본 산출물은 프로젝트 작업공간에서 찾지 못해 대조 불가로 기록한다.

## 경로 간 비교

- AIz-R01: 4-methylphenyl-trifluoro-1,3-diketone + 4-sulfamidophenylhydrazine → celecoxib. 1 step, 2 leaves, 둘 다 stock. selected paper의 pyrazole cyclocondensation 단계와 일치한다.
- AIz-R02: R01의 diketone을 enol tautomer로 적은 같은 disconnection. 두 diketone의 분자식은 C11H9F3O2이며 RDKit canonical tautomer가 같다. 독립된 경로로 중복 계산하지 않는다.
- AIz-R03: 4-methylacetophenone + ethyl trifluoroacetate + hydrazine을 1개 template에서 바로 Celecoxib로 연결한다. selected paper는 diketone Claisen 형성과 hydrazine cyclocondensation을 별도 두 단계로 수행하므로, R03은 여러 화학 변환을 압축하거나 telescope한 표기일 가능성이 있다. 원본 출력만으로 실제 one-pot 가능성을 확정하지 않는다.
- AIz-R04/R05: pyrazole N-arylation disconnection을 각각 p-fluoro/p-bromobenzenesulfonamide로 나타낸다. stock에는 있으나 selected literature baseline에서 조건·선택성 근거를 확인하지 못했으므로 대표 경로로 선정하지 않았다.

모든 route state score는 0.9976287로 동일하지만 이는 검색 상태 점수이지 반응 성공확률이 아니다. template classification은 Unrecognized로 기록되어 있어 template 자체의 반응 분류 성능 증거도 아니다.

## 대표 경로와 문헌 확장 구분

대표 route ID는 AIz-R01-LITEXP이다. AIzynthFinder가 직접 예측한 부분은 S02 하나이며, diketone이 stock leaf였기 때문에 실제 공급 가능한 시작물질부터의 실험 계획을 위해 논문 문헌의 Claisen S01을 별도로 앞에 붙였다. S01을 AI 예측으로 표시하지 않는다.

문헌 S01: 4-methylacetophenone + ethyl trifluoroacetate, sodium ethoxide in situ, absolute ethanol, room temperature/25 °C, 3 h; 저자 보고 isolated 100%.
문헌에 대응하는 AI S02: diketone + 4-sulfamidophenylhydrazine hydrochloride, absolute ethanol, 80 °C, 17 h, 0.08 M; base unspecified; 저자 보고 isolated 90%.
원문은 batch route 총수율도 90%라고 결론에 보고한다. 본 분석에서는 개별 단계 결과를 다시 곱해 새로운 총수율을 만들지 않는다. 보고 수율은 문헌값이며, 모델 예측 또는 재현 보장이 아니다.

원본 AI 반응 구조와 literature-expanded 반응의 연결은 route_reactions.json에 저장했다. 두 단계 reaction SMILES는 RDKit 구조·원자식 balance 및 target InChIKey를 검사했다.
"""
(raw/"route_analysis.md").write_text(analysis,encoding="utf-8")
# Save the normalized route in the project schema, explicitly marking the literature expansion.
results_path=run/"results.json"; results=json.loads(results_path.read_text(encoding="utf-8"))
route_id="AIz-R01-LITEXP"
if any(x.get("route_id")==route_id for x in results["routes"]): raise SystemExit("route exists; refusing overwrite")
results["routes"].append({
 "route_id":route_id,"model_id":"aizynthfinder","status":"partial",
 "selection_reason":"R01 directly matches a literature-supported pyrazole cyclocondensation; its stock diketone leaf was expanded with a separately labelled literature Claisen step. R02 is the same diketone tautomer; R03 compresses several transformations; R04/R05 lack baseline condition validation.",
 "raw_path":"raw/aizynthfinder/route_reactions.json",
 "steps":[
  {"step_id":"AIZ-R01-S01","reaction_smiles":step1,"reactants":[acetophenone,etfa],"product_smiles":dione,
   "source_type":"literature_expansion_not_ai_prediction","literature_source":"SR2021",
   "literature_conditions":{"base":"sodium ethoxide in situ from sodium","equiv":1.4,"solvent":"absolute ethanol","temperature_c":25,"duration_h":3,"reactant_equiv":{"4-methylacetophenone":1.0,"ethyl trifluoroacetate":1.1}},
   "literature_yield":{"value_percent":100,"type":"isolated","not_ai_prediction":True}},
  {"step_id":"AIZ-R01-S02","reaction_smiles":step2,"reactants":[dione,hydrazine,hcl],"product_smiles":target,
   "source_type":"AiZynthFinder_R01_literature_matched","literature_source":"SR2021",
   "literature_conditions":{"reactant_salt":"4-sulfamidophenylhydrazine hydrochloride","reactant_equiv":{"diketone":1.1,"hydrazine_hydrochloride":1.0},
    "solvent":"absolute ethanol","temperature_c":80,"duration_h":17,"concentration_m":0.08,"base":"not specified"},
   "literature_yield":{"value_percent":90,"type":"isolated","not_ai_prediction":True}}
  ]
})
results["stage_status"]["routes"]="partial"
results["models"].append({"model_id":"aizynthfinder","status":"INFERENCE_VERIFIED","version":"4.4.1","python":"3.11.18","device":"CPU","raw_path":"raw/aizynthfinder/execution.json","reason":"Reused verified local search raw output: five Celecoxib trees, 100-iteration search, all five top leaves marked in stock. R01 selected; expanded stock diketone precursor with independent literature evidence."})
results["models"].append({"model_id":"synthex","status":"partial","version":"0.1.0+local-prompt-budget-patch","raw_path":"raw/synthex_auto_20261214-144703/manifest.json","reason":"Strategies/routes/reviewed_routes and local completion ran, but Analyst format validation failed; automatic route disconnections lack credible coupling handles. Completion reported solved stock leaf without adding steps; graph-valid is not chemically actionable."})
results["failures"].append({"stage":"analyses","model_id":"synthex","status":"failed_execution","reason":"Analyst exhausted three response attempts without required <reaction_conditions> section. Reviewed route also contained unsupported generic sulfonamide cleavage and bare-H N-arylation fragments; do not adopt as a chemical route.","raw_path":"raw/synthex_auto_20261214-144703/manifest.json"})
results["failures"].append({"stage":"routes","model_id":"synthex","status":"partial","reason":"ReactionJSON-valid exocyclic remove_group operations were not sufficient to represent chemically complete transformations: no aryl leaving group/coupling handle for N-arylation and generic C-S cleavage. Critic's satisfactory verdict was a false positive against these chemical constraints; retain raw route, reject as experimental plan.","raw_path":"raw/synthex_auto_20261214-144703/reviewed_routes.json"})
results_path.write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
# Update run manifest as observed executions, retaining the original run record fields.
manifest_path=run/"manifest.json"; manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
manifest["status"]="partial"; manifest["execution_profile"]="local_cpu_plus_remote_gemini"; manifest["models_executed"]=["AiZynthFinder 4.4.1 CPU (pre-existing verified artifact reused)","SynthEx 0.1.0 / Gemini gemini-3.5-flash-lite"]
manifest["note"]="AiZynthFinder raw tree is preserved. SynthEx is a separate live experiment; graph validity/stock solve flags are not experimental-route validation."
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"route_file":str(out),"target_inchikey":target_key,"tautomer_equal":tautomer_equal,"step1_balanced":True,"step2_balanced":True,"selected_route":route_id,"raw_tree_count":len(trees)},indent=2,ensure_ascii=False))