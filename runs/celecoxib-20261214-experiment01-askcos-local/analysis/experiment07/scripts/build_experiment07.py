from __future__ import annotations
import csv, hashlib, json, re
from pathlib import Path
from datetime import datetime, timezone
REPO=Path(__file__).resolve().parents[5]
RUN=REPO/'runs'/'celecoxib-20261214-experiment01-askcos-local'
OUT=RUN/'analysis'/'experiment07'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def writej(p,d): p.write_text(json.dumps(d,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
for n in ('ethyl_trifluoroacetate','diketone','4_sulfamidophenylhydrazine'):
 p=OUT/'raw'/'episuite'/f'mpbp_{n}_output.txt'
 if p.exists() and 'Results copied to clipboard' in p.read_text(encoding='utf-8-sig',errors='replace'): p.rename(p.with_name(p.stem+'_copy_notice_not_chemistry_result.txt'))
 p=OUT/'raw'/'episuite'/f'mpbp_{n}_result_screen.png'
 if p.exists(): p.rename(p.with_name(p.stem+'_stale_methylacetophenone_view.png'))
tmp=Path.home()/'AppData'/'Local'/'Temp'/'mpbp_result_front.png'
if tmp.exists(): (OUT/'raw'/'episuite'/'mpbp_4_methylacetophenone_result_screen.png').write_bytes(tmp.read_bytes())
mopac=json.loads((RUN/'analysis'/'experiment02'/'mopac'/'parsed'/'mopac_results.json').read_text(encoding='utf-8-sig'))
acc=json.loads((OUT/'accessibility'/'accessibility'/'atom_mapping_and_method.json').read_text(encoding='utf-8-sig')) if (OUT/'accessibility'/'accessibility'/'atom_mapping_and_method.json').exists() else json.loads((OUT/'accessibility'/'atom_mapping_and_method.json').read_text(encoding='utf-8-sig'))
raw=OUT/'raw'/'episuite'/'mpbp_4_methylacetophenone_output.txt'
text=raw.read_text(encoding='utf-8-sig')
def m(rx):
 z=re.search(rx,text,re.I|re.M)
 if not z: raise SystemExit('missing EPI output field '+rx)
 return z.group(1).strip()
epi={'status':'INFERENCE_VERIFIED_ONE_OF_FOUR; other requested compounds blocked by GUI modal','suite':'EPI v4.10 observed; MPBPWIN v1.43','tested_compound':{'name':'4-methylacetophenone','cas':'122-00-9','input_smiles':'CC(=O)C1=CC=C(C)C=C1','reported_smiles':m(r'^\s*SMILES\s*:\s*(.+)$'),'formula':m(r'^MOL FOR:\s*(.+)$'),'database_reference':{'name':m(r'^\s*Name\s*:\s*(.+)$'),'cas':m(r'^\s*CAS Num\s*:\s*(.+)$'),'mp_c':float(m(r'^\s*Exp MP \(deg C\):\s*([\d.-]+)')),'bp_c':float(m(r'^\s*Exp BP \(deg C\):\s*([\d.-]+)')),'classification':'EPI experimental database structure match, not independently verified as literature measurement'},'predictions':{'bp_c':float(m(r'^Boiling Point:\s*([\d.-]+) deg C')),'bp_method':m(r'^Boiling Point:\s*[\d.-]+ deg C \((.+)\)'),'mp_joback_c':float(m(r'^Melting Point:\s*([\d.-]+) deg C \(Adapted Joback Method\)')),'mp_gold_ogle_c':float(m(r'^Melting Point:\s*([\d.-]+) deg C \(Gold and Ogle Method\)')),'selected_mp_c':float(m(r'^\s*Selected MP:\s*([\d.-]+) deg C')),'selected_mp_method':'mean of Joback and Gold/Ogle estimates'},'raw':'analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_output.txt','screenshot':'analysis/experiment07/raw/episuite/mpbp_4_methylacetophenone_result_screen.png'},'not_run':[{'name':'ethyl trifluoroacetate','cas':'383-63-1','smiles':'CCOC(=O)C(F)(F)F','status':'blocked','reason':'MPBPWIN clipboard confirmation modal disabled main form; output not acquired.'},{'name':'4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione','cas':'720-94-5','smiles':'Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1','status':'not_run','reason':'Same GUI modal blocked independent calculation.'},{'name':'4-sulfamidophenylhydrazine neutral free base','cas':'4392-54-5','smiles':'NNc1ccc(S(N)(=O)=O)cc1','status':'not_run','reason':'Same GUI modal blocked independent calculation.'}],'celecoxib':'Experiment06 KOWWIN/MPBPWIN and WSKOWWIN 4.341 mg/L at 25 C reused, not rerun.','source':'https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf','limits':['screening estimate, not measurement','program database match values are not independently verified literature values','pure-component phase does not prove solubility or reaction outcome']}
writej(OUT/'raw'/'episuite'/'episuite_experiment07_results.json',epi)
ids=[
 {'name':'4-methylacetophenone','cas':'122-00-9','url':'https://pubchem.ncbi.nlm.nih.gov/compound/8500','smiles':'CC(=O)c1ccc(C)cc1','role':'S01 alpha-C enolate precursor'},
 {'name':'ethyl trifluoroacetate','cas':'383-63-1','url':'https://pubchem.ncbi.nlm.nih.gov/compound/9794','smiles':'CCOC(=O)C(F)(F)F','role':'S01 ester electrophile; no alpha-H on CF3 carbon'},
 {'name':'beta-diketone intermediate','cas':'720-94-5','url':'https://pubchem.ncbi.nlm.nih.gov/compound/550193','smiles':'Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1','role':'S02 electrophile, two non-equivalent carbonyls'},
 {'name':'4-sulfamidophenylhydrazine free base','cas':'4392-54-5','url':'https://pubchem.ncbi.nlm.nih.gov/compound/78105','smiles':'NNc1ccc(S(N)(=O)=O)cc1','role':'S02 nucleophile; neutral form matches SDF'},
 {'name':'Celecoxib','url':'https://pubchem.ncbi.nlm.nih.gov/compound/2662','smiles':'CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F','role':'target'}]
writej(OUT/'raw'/'identity'/'substrate_identities.json',{'source_sdf':'school_handoff/structures/celecoxib_route_structures_3d.sdf','source_sdf_sha256':sha(REPO/'school_handoff'/'structures'/'celecoxib_route_structures_3d.sdf'),'records':ids,'salt_note':'Hydrazine input is neutral free base, not hydrochloride.'})
cp=RUN/'analysis'/'experiment02'/'condition_candidates_comparison.csv'
with cp.open(encoding='utf-8-sig',newline='') as f: conds=list(csv.DictReader(f))
props={'4-methylacetophenone':(epi['tested_compound']['predictions']['selected_mp_c'],epi['tested_compound']['predictions']['bp_c'] if 'bp_c' in epi['tested_compound']['predictions'] else epi['tested_compound']['predictions']['bp_c'] if False else epi['tested_compound']['predictions']['bp_c']),'ethyl trifluoroacetate':(None,None),'beta-diketone':(None,None),'hydrazine':(None,None),'Celecoxib':(212.62,500.04)}
# use the already extracted output value for boiling point; keep property status explicit
props['4-methylacetophenone']=(epi['tested_compound']['predictions']['selected_mp_c'],epi['tested_compound']['predictions']['bp_c'] if 'bp_c' in epi['tested_compound']['predictions'] else epi['tested_compound']['predictions'].get('boiling_point_c'))
with (OUT/'epi_temperature_property_comparison.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['step_id','model_id','rank','score','temperature_original','temperature_unit_original','temperature_c','analyte','epi_predicted_mp_c','epi_predicted_bp_c','epi_database_mp_c','epi_database_bp_c','scope_note']);w.writeheader()
 for c in conds:
  analytes=['4-methylacetophenone','ethyl trifluoroacetate'] if c['step_id'].endswith('S01') else ['beta-diketone','hydrazine','Celecoxib']
  for name in analytes:
   mp,bp=props[name];r={'step_id':c['step_id'],'model_id':c['model_id'],'rank':c['rank'],'score':c['score_original'],'temperature_original':c.get('temperature_original') or '', 'temperature_unit_original':c.get('temperature_unit_original') or '', 'temperature_c':c.get('temperature_c') or '', 'analyte':name,'epi_predicted_mp_c':mp if mp is not None else '', 'epi_predicted_bp_c':bp if bp is not None else '', 'epi_database_mp_c':28 if name=='4-methylacetophenone' else '', 'epi_database_bp_c':226 if name=='4-methylacetophenone' else '', 'scope_note':'Parrot provides no temperature; fields left blank.' if c['model_id']=='parrot' else ('Celecoxib is the S02 product, not a reaction substrate.' if name=='Celecoxib' else ('EPI property not run for this analyte.' if mp is None else 'Pure-component reference only; solvent/concentration matter.'))}
   w.writerow(r)
import matplotlib.pyplot as plt
s01=[c for c in conds if c['step_id']=='AIZ-R01-S01' and c['model_id']=='askcos_context_recommender']
fig,ax=plt.subplots(figsize=(8,4.5));ts=[float(c['temperature_c']) for c in s01];ax.scatter(ts,[1]*len(ts),label='ASKCOS S01 top-3 temperatures',color='#236b8e');ax.axvline(7.85,color='#bc4b51',lw=2,label='MPBPWIN estimated MP 7.85 °C');ax.axvline(28,color='#d89b2b',lw=2,ls='--',label='EPI DB MP reference 28 °C');ax.set_yticks([1],['S01']);ax.set_xlabel('Temperature / melting point (°C)');ax.set_title('Pure-state context only; not a reaction outcome');ax.grid(axis='x',alpha=.25);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(OUT/'figures'/'epi_s01_temperature_mp_comparison.png',dpi=180);plt.close(fig)
moprows=[]
for r in mopac['results']:
 if r['structure_id'] in ('4-methylacetophenone','4-sulfamidophenylhydrazine','4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione') or r['canonical_smiles']=='CCOC(=O)C(F)(F)F':
  moprows.append({k:r[k] for k in ('structure_id','canonical_smiles','heat_of_formation_kcal_mol','homo_eV','lumo_eV','homo_lumo_gap_eV','gradient_norm_kcal_mol_A','gnorm_target_met','scf_converged','job_ended_normally','output_sha256','arc_sha256')})
writej(OUT/'mopac_review'/'existing_reactant_mopac_values.json',{'source':'analysis/experiment02/mopac/parsed/mopac_results.json','source_sha256':sha(RUN/'analysis'/'experiment02'/'mopac'/'parsed'/'mopac_results.json'),'repeated':False,'values':moprows,'pka_scope':{'official_manual':'https://openmopac.net/Manual/pka.html','documented_scope':'hydrogens bonded to oxygen only','C_H_N_H_in_this_project':'not calculated; course O-H method not applied'},'chemistry':{'S01':'DMSO compilation gives pKa 25.2 for p-methylacetophenone and 29.0 for methanol. These same-solvent analog values qualitatively support methoxide deprotonation of the ketone alpha C-H; NaH is stronger and releases H2, but no numerical pKa for H2 is asserted. DMSO values are not transferable to MTBE/MeOH/THF. NaH releases H2. Ethyl ester traditionally matches ethoxide; methoxide may cause alkoxy exchange. Ethyl trifluoroacetate has no alpha H on the CF3 carbon. HCl with alkoxide/hydride consumes base; the raw Cl model token role is unresolved.','S02':'Catalytic acid can activate the carbonyl, while excess acid protonates hydrazine and reduces nucleophilicity. This is chemical interpretation, not MOPAC mechanistic prediction.'},'literature':['https://medchem.unistra.fr/fileadmin/upload/DUN/umr7200/SOMP/Documents/pka-compilation-reich-bordwell.pdf','https://chemistry.ucr.edu/sites/default/files/2019-10/Chapter18.pdf#page=30'],'limitations':['DMSO analogue pKa are contextual only.','Do not interpret heat of formation or frontier orbitals as pKa, barrier, or yield.','All six existing MOPAC jobs converged SCF and ended normally but missed requested GNORM 0.1.']})
task='Use the identical Skill snapshot and specified evidence. Return compact structured output covering route/step provenance, top-three condition candidates and temperature availability, AI yield null rationale versus literature yields, Experiment06/07 analyses and limitations, and exact evidence paths for numbers. Do not infer missing values, call tools/models/APIs, or rerun inference.'
(OUT/'harnesses'/'common_task.md').write_text('# Common harness task — prepared, not executed\n\n'+task+'\n',encoding='utf-8')
(OUT/'harnesses'/'evaluation_rubric.csv').write_text('metric,scoring\nExecution success,0=not run or failed; 1=ran\nSkill compliance,0-2\nNumeric fidelity,0-2\nEvidence path accuracy,0-2\nUnsupported claims,0-2 reverse scored\nInformation omissions,0-2 reverse scored\nElapsed time,seconds if available\nTokens,captured only if provider reports\nCost,verified and authorized only\n',encoding='utf-8')
status=[['EPI MPBPWIN','partial','Valid output only for 4-methylacetophenone; 3 other requested structures blocked by modal.'],['MOPAC pKa/base review','complete','Existing outputs and official/manual literature used; no new execution.'],['RDKit approach accessibility','complete_with_limits','40 requested conformers; <=12 lowest within 5 kcal/mol selected per molecule; descriptors only.'],['Harness comparison','not_run','Same provider/model cost and quota not verified; no model call.'],['EPI temperature-property comparison','partial','ASKCOS six °C values preserved; Parrot temperature blank; three reactant properties unavailable.']]
with (OUT/'model_status.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['analysis','status','reason_or_scope']);w.writerows(status)
ar=json.loads((OUT/'accessibility'/'execution_result.json').read_text(encoding='utf-8-sig'))
result={'format':'experiment07-results-v1','experiment_id':'experiment07','target':'Celecoxib','inchikey':'RZEKVGVHFLEQIL-UHFFFAOYSA-N','parent_run_id':RUN.name,'created_utc':datetime.now(timezone.utc).isoformat(),'status':'partial_success','episuite':epi,'mopac_review':'Existing PM6/COSMO results reused; no suitable documented C-H/N-H pKa used.','rdkit_accessibility':ar,'harness_comparison':{'status':'not_run','reason':'same provider/model entitlement, cost and quota unverified'},'accepted_ai_yields':{'S01':None,'S02':None,'reason':'Experiment02/05 checkpoint scaler/split and DRFP scope/evaluation limitations persist; no validated in-domain estimate.'},'final_report_written':False,'solar_pro4_called':False}
writej(OUT/'experiment07_results.json',result)
report=f'''# Experiment07 추가 분석 결과

## 범위와 상태

대상 Celecoxib, 대표 경로 AIz-R01-LITEXP. 기존 Experiment01–06 자료와 추론은 재실행하지 않았다. EPI Suite MPBPWIN 한 구조 실행, 기존 MOPAC 해석, RDKit conformer 접근성 분석, 하네스 비교 준비를 수행했다. Solar Pro 4 호출이나 최종 보고서는 만들지 않았다.

## EPI Suite: MP/BP와 반응 온도

관찰한 EPI GUI는 v4.10, MPBPWIN은 v1.43이다. 4-methylacetophenone(CAS 122-00-9)의 MPBPWIN 추정 MP는 7.85 °C(Joback 6.90 °C, Gold–Ogle 8.79 °C의 평균), 추정 BP는 209.72 °C(Adapted Stein–Brown)다. 출력 상단의 실험 데이터베이스 구조 일치 MP 28 °C 및 BP 226 °C는 프로그램 내 참고값이며, 이 분석에서 별도 문헌 측정값으로 검증하지 않았다. 입력과 원본 출력은 raw/episuite에 보존했다. 아래 화면은 해당 물질의 실제 결과창 캡처다.

![4-methylacetophenone MPBPWIN 결과창](raw/episuite/mpbp_4_methylacetophenone_result_screen.png)

Ethyl trifluoroacetate, diketone 중간체와 4-sulfamidophenylhydrazine은 계산 완료 전 결과 확인 모달이 메인 폼을 비활성화해 미산출이다. 세레콕시브의 MP/BP 등 기존 EPI 값과 물 용해도 4.341 mg/L at 25 °C는 Experiment06을 재사용했다.

ASKCOS S01 온도 −2.418, −3.176, −5.033 °C는 4-methylacetophenone의 MPBPWIN 추정 MP 및 별도 EPI DB MP 참고값보다 낮다. 순물질이라면 고체일 가능성을 시사하지만, 용매·농도·혼합물·용해도를 반영하지 않아 반응성이나 수율을 단정할 수 없다. S02의 ASKCOS top 3는 25.489–28.660 °C이나 diketone과 hydrazine 물성은 미산출이다. Celecoxib의 MP 추정은 생성물 정보이지 S02 출발물질의 상 상태가 아니다. Parrot은 온도를 제공하지 않는다. 상세 CSV는 epi_temperature_property_comparison.csv, 그림은 figures/epi_s01_temperature_mp_comparison.png. EPI는 screening estimate이며 측정값이 존재할 때 측정값이 우선이다 ([EPA guide](https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf)).

## MOPAC 적용 범위와 염기 적합성

기존 Experiment02 PM6/COSMO/water 출력을 재사용했다. 6개 계산은 SCF 수렴 및 정상 종료했으나 GNORM 0.1은 모두 미달했으므로 좌표를 완전 최적화로 부르지 않는다. 생성열, HOMO/LUMO 및 전하는 반응 장벽이나 수율로 해석하지 않는다.

공식 [MOPAC pKa 문서](https://openmopac.net/Manual/pka.html)의 pKa 방법은 산성 수소가 O에 붙은 경우만 기술한다. S01 C–H와 S02 N–H는 계산하지 않았다. DMSO 산성도 편람에는 p-methylacetophenone pKa 25.2와 methanol 29.0이 제시되어 있어 같은 용매의 비교값으로 methoxide의 α-탈양성자화 가능성을 정성적으로 검토할 수 있다 ([Reich–Bordwell compilation](https://medchem.unistra.fr/fileadmin/upload/DUN/umr7200/SOMP/Documents/pka-compilation-reich-bordwell.pdf)). 자료에서 확인되지 않은 H₂ pKa는 사용하지 않는다. NaH의 강염기성·수소 발생은 일반 반응성에 관한 해석이며 이 값으로 수치화하지 않는다. DMSO 값을 MTBE/MeOH 또는 THF 반응계에 직접 대입하지 않는다. S01의 실제 산성 C–H는 4-methylacetophenone의 α 탄소에 있고, ethyl trifluoroacetate의 CF3 탄소에는 α-H가 없다. Ethyl ester에는 통상 ethoxide가 ester 알콕시기와 대응하며 methoxide에서는 교환 가능성을 점검한다 ([Claisen mechanism reference](https://chemistry.ucr.edu/sites/default/files/2019-10/Chapter18.pdf#page=30)). HCl과 알콕사이드/NaH가 함께 있으면 중화될 수 있으나 모델의 Cl 토큰 역할은 확정되지 않았다.

S02에서는 적은 산이 carbonyl을 활성화할 수 있는 반면 과량 산은 hydrazine을 양성자화해 친핵성을 낮출 수 있다. 이는 일반 화학 해석이지 MOPAC의 기작 예측이 아니다. 관련 기존 계산 수치와 파일 해시는 mopac_review/existing_reactant_mopac_values.json에 보존했다.

## 반응 중심 3D 접근성

기존 3D SDF에서 인덱스를 확인하고 ETKDGv3 seed 20261216으로 각 구조 최대 40 conformer를 생성, MMFF 최소화 후 최소 에너지 +5 kcal/mol 안의 최대 12개를 분석했다. Carbonyl 공격 방향은 C=O에 107°를 이루는 두 Bürgi–Dunitz 면내 방향, alpha-C/N은 결합 벡터합 반대 방향의 기하 프록시로 두었다. 1.5–4.0 Å 접근 지점마다 반응 원자 및 직접 결합 원자를 제외한 최근접 비결합 중원자 거리와 2 Å 이내 중원자 수를 계산했다.

Diketone의 2.5 Å 접근 지점에서 aryl carbonyl C(index 5)의 양 방향 clearance 중앙값은 1.781 Å 및 3.297 Å, CF3-side carbonyl C(index 8)는 각 방향 2.666 Å였다. 방향과 conformer에 따른 차이가 있으므로 구조적 비교 근거로만 제시한다. 분자 간 encounter complex, 전자 효과, 용매, tautomer 및 전이상태를 모델링하지 않아 위치선택성·속도·수율 결론이 아니다. Discovery Studio는 이 계산을 수행하지 않았다. 원자 인덱스 그림, 대표 RDKit 3D 접근 벡터 도식, 실행 코드와 요약/원본 CSV는 accessibility와 figures에 저장했다.

![RDKit 기반 반응 중심 접근 벡터 도식](figures/reaction_center_approach_vectors_3d.png)

## 하네스 비교 및 수율

공통 입력 과제와 평가 기준을 harnesses에 준비했으나 OpenCode/Pi/Feynman의 동일 provider와 모델 권한, 비용 및 한도를 검증하지 못해 모델 호출을 하지 않았다. 하네스 자체 비교 결과는 미확보 상태다. Yield-BERT의 대응 scaler/split 부재와 DRFP 실험 모델의 제한된 데이터 적용성은 그대로이며 S01/S02 채택 AI 수율은 null이다. 문헌 수율은 별도로 표시한다.

## 실험 상태

- EPI MPBPWIN: 부분 완료 (4개 중 1개 구조 결과).
- MOPAC 해석: 기존 자료를 사용한 문헌·매뉴얼 검토 완료; 추가 pKa 계산 없음.
- RDKit 접근성: 정량 descriptors와 그림/CSV 생성 완료; 단순 기하 지표의 한계 명시.
- 하네스 비교: 실행 준비만 완료; 비용/권한 불확실로 미실행.
- 최종 보고서와 Solar Pro 4 호출: 미실행.
'''
(OUT/'EXPERIMENT07_REPORT.md').write_text(report,encoding='utf-8')
files=[]
for p in sorted(OUT.rglob('*')):
 if p.is_file() and p.name!='experiment07_manifest.json' and '__pycache__' not in p.parts and p.suffix.lower()!='.pyc':files.append({'path':p.relative_to(REPO).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
for rel in ['analysis/experiment02/mopac/parsed/mopac_results.json','analysis/experiment02/condition_candidates_comparison.csv','analysis/experiment06/experiment06_results.json']:
 p=RUN/rel;files.append({'path':p.relative_to(REPO).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reused_source':True})
p=REPO/'school_handoff'/'structures'/'celecoxib_route_structures_3d.sdf';files.append({'path':p.relative_to(REPO).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p),'reused_source':True})
writej(OUT/'experiment07_manifest.json',{'format':'experiment07-manifest-v1','experiment_id':'experiment07','parent_run_id':RUN.name,'created_utc':datetime.now(timezone.utc).isoformat(),'status':'partial_success','evidence':files})
print(json.dumps({'status':result['status'],'files':len(files)+1,'epi_valid':1,'rdkit_rows':ar.get('detail_rows')},ensure_ascii=False,indent=2))
