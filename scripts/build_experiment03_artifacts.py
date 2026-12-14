#!/usr/bin/env python3
"""Build Experiment03 analyses and missing figures from preserved project evidence."""
from __future__ import annotations
import csv, hashlib, json, math, re
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import Draw, rdMolDescriptors
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

ROOT=Path(__file__).resolve().parents[1]
RUN=ROOT/'runs'/'celecoxib-20261214-experiment01-askcos-local'
E2=RUN/'analysis'/'experiment02'
E3=RUN/'analysis'/'experiment03'
FIG=E3/'figures'
MOP=E2/'mopac'
G1=E3/'mopac'/'retries_from_arc_bfgs'
G2=E3/'mopac'/'retries2_from_arc_ef_let'
FLOAT=r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[EeDd][-+]?\d+)?'

def digest(p:Path)->str:
 return hashlib.sha256(p.read_bytes()).hexdigest()
def num(s):return float(s.replace('D','E').replace('d','e'))
def find(pattern,text):
 m=re.search(pattern,text,re.I|re.M)
 return num(m.group(1)) if m else None
def output_stats(out:Path):
 txt=out.read_text(errors='replace')
 orb=re.search(rf'HOMO LUMO ENERGIES \(EV\)\s*=\s*({FLOAT})\s+({FLOAT})',txt,re.I)
 gr=re.search(rf'GRADIENT NORM\s*=\s*({FLOAT})\s*=\s*({FLOAT})\s+PER ATOM',txt,re.I)
 charges=[]
 sec=re.search(r'NET ATOMIC CHARGES AND DIPOLE CONTRIBUTIONS(.*?)(?:DIPOLE\s+X\s+Y\s+Z)',txt,re.I|re.S)
 if sec:
  for m in re.finditer(rf'^\s*(\d+)\s+([A-Z][a-z]?)\s+({FLOAT})',sec.group(1),re.M):
   charges.append({'atom_index_1based':int(m.group(1)),'element':m.group(2),'net_charge_e':num(m.group(3))})
 return {'heat_of_formation_kcal_mol':find(rf'FINAL HEAT OF FORMATION\s*=\s*({FLOAT})\s*KCAL/MOL',txt),
  'homo_eV':num(orb.group(1)) if orb else None,'lumo_eV':num(orb.group(2)) if orb else None,
  'homo_lumo_gap_eV':round(num(orb.group(2))-num(orb.group(1)),6) if orb else None,
  'gradient_norm_kcal_mol_A':num(gr.group(1)) if gr else None,
  'gradient_norm_per_atom_kcal_mol_A':num(gr.group(2)) if gr else None,
  'max_geometry_cycle':max([int(x) for x in re.findall(r'CYCLE:\s*(\d+)',txt,re.I)] or [0]),
  'scf_converged':'SCF FIELD WAS ACHIEVED' in txt,'job_ended_normally':'JOB ENDED NORMALLY' in txt,
  'charges':charges,'output_sha256':digest(out)}
def parse_arc(path:Path):
 lines=path.read_text(errors='replace').splitlines()
 ix=[i for i,x in enumerate(lines) if 'FINAL GEOMETRY OBTAINED' in x]
 rx=re.compile(r'^\s*([A-Z][a-z]?)\s+('+FLOAT+r')\s+[+\-]?\d+\s+('+FLOAT+r')\s+[+\-]?\d+\s+('+FLOAT+r')\s+[+\-]?\d+\s*$')
 atoms=[]
 for line in lines[ix[-1]+1:]:
  m=rx.match(line)
  if m:atoms.append((m.group(1),num(m.group(2)),num(m.group(3)),num(m.group(4))))
  elif atoms:break
 return atoms

def main():
 FIG.mkdir(parents=True,exist_ok=True)
 old=json.loads((MOP/'parsed'/'mopac_results.json').read_text(encoding='utf8'))
 initial={x['structure_id']:x for x in old['results']}
 attempts1=json.loads((G1/'execution_manifest.json').read_text(encoding='utf8'))
 attempts2=json.loads((G2/'execution_manifest.json').read_text(encoding='utf8'))
 a1={x['structure_id']:x for x in attempts1['jobs']};a2={x['structure_id']:x for x in attempts2['jobs']}
 labels=[x['structure_id'] for x in old['results']]
 old_dirs={'celecoxib':'01_celecoxib_retry_output_q','4-methylacetophenone':'02_4_methylacetophenone','ethyl trifluoroacetate':'03_ethyl_trifluoroacetate','4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione':'04_diketone','4-sulfamidophenylhydrazine':'05_hydrazine','hydrogen chloride':'06_hcl'}
 records=[]; bestarcs={}
 for sid in labels:
  steps=[('Experiment02',MOP/'calculations'/old_dirs[sid]/(old_dirs[sid]+'.out'),MOP/'calculations'/old_dirs[sid]/(old_dirs[sid]+'.arc'),0)]
  if sid in a1:
   j=a1[sid];folder=G1/Path(j['working_directory']).name
   inp=next(folder.glob('*.mop'));steps.append(('ARC BFGS retry 1',inp.with_suffix('.out'),inp.with_suffix('.arc'),j['elapsed_seconds']))
  if sid in a2:
   j=a2[sid];folder=G2/Path(j['working_directory']).name
   inp=next(folder.glob('*.mop'));steps.append(('ARC EF retry 2 (LET DDMIN=0)',inp.with_suffix('.out'),inp.with_suffix('.arc'),j['elapsed_seconds']))
  vals=[]
  for label,out,arc,elapsed in steps:
   s=output_stats(out) if out.exists() else {}
   if s:
    s.update({'attempt_label':label,'structure_id':sid,'elapsed_seconds':elapsed,'arc_path':arc.relative_to(ROOT).as_posix() if arc.exists() else None,'arc_sha256':digest(arc) if arc.exists() else None,'gnorm_target':0.1,'gnorm_target_met':bool(s.get('gradient_norm_kcal_mol_A') is not None and s['gradient_norm_kcal_mol_A']<=.1)})
    vals.append(s)
  best=min((x for x in vals if x.get('gradient_norm_kcal_mol_A') is not None),key=lambda x:x['gradient_norm_kcal_mol_A'])
  arc=ROOT/best['arc_path'];bestarcs[sid]=arc
  records.append({'structure_id':sid,'formula':initial[sid]['formula'],'attempts':vals,'best_attempt':best['attempt_label'],'best_gradient_norm_kcal_mol_A':best['gradient_norm_kcal_mol_A'],'best_output_max_geometry_cycle':best['max_geometry_cycle'],'gnorm_target':0.1,'gnorm_target_met':best['gnorm_target_met'],'normal_termination':best['job_ended_normally'],'scf_converged':best['scf_converged'],'best_heat_of_formation_kcal_mol':best['heat_of_formation_kcal_mol'],'best_homo_eV':best['homo_eV'],'best_lumo_eV':best['lumo_eV'],'best_gap_eV':best['homo_lumo_gap_eV'],'best_output_sha256':best['output_sha256'],'best_arc':best['arc_path'],'best_arc_sha256':best['arc_sha256'],'best_charge_count':len(best['charges'])})
 outdata={'format':'experiment03-mopac-comparison-v1','conditions':'PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q); retries preserve target GNORM; all non-HCl atoms/Cartesian coordinates optimized','maximum_additional_attempts_per_molecule':2,'total_additional_cpu_wall_seconds':round(sum(j['elapsed_seconds'] for j in attempts1['jobs'])+sum(j['elapsed_seconds'] for j in attempts2['jobs']),3),'total_budget_seconds':3600,'structures':records,'interpretation':'Normal job termination and SCF convergence are separately recorded from meeting GNORM. No best structure meets GNORM 0.1. Electronic quantities are configuration/geometry-dependent and are not reaction yields or barriers. HCl was not retried: diatomic GNORM handling is exceptional in MOPAC.'}
 (E3/'mopac_best_results.json').write_text(json.dumps(outdata,indent=2,ensure_ascii=False),encoding='utf8')
 with (E3/'mopac_best_atomic_charges.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=['structure_id','attempt_label','atom_index_1based','element','net_charge_e']);w.writeheader()
  for rec in records:
   best=next(a for a in rec['attempts'] if a['attempt_label']==rec['best_attempt'])
   for q in best['charges']:w.writerow({'structure_id':rec['structure_id'],'attempt_label':best['attempt_label'],**q})
 report=['# Experiment03 — MOPAC 보완, 반응 해석 및 학교 작업 준비','',
 '기준 실행: `celecoxib-20261214-experiment01-askcos-local` · 대표 경로 `AIz-R01-LITEXP`. 이 문서는 모델 원본·문헌 사실·화학적 해석을 나눈 보완 기록이며 Solar Pro 4 최종 보고서 본문이 아니다.','',
 '## MOPAC 재시도와 종료 판정','',
 '보안 확인: 두 실행 전 `mopac.exe` SHA-256은 기존 검증값 `0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967`와 일치했다. `mopac.dll`, `libiomp5md.dll`, `mopac-param.exe`, `mopac-makpol.exe`도 기존 공식 archive 기준 SHA-256과 일치했다. 탐지 대상 `mopac-bz.exe`는 이 작업에서 열거나 해시 확인·실행하지 않았고, 복원·다운로드·재추출하지 않았다. BZ를 호출하지 않았다.','',
 '공식 MOPAC 매뉴얼은 `GNORM=n`을 계산된 gradient norm이 기준 아래로 내려갈 때 적용하는 최적화 기준으로 정의한다. 기본 `EF`는 100개 미만 변수에서, 100개 이상에서는 기본 `L-BFGS`를 사용하며 `BFGS`를 명시할 수 있다. 이전 출력은 Celecoxib에서 L-BFGS와 별도 EF/BFGS 시도를, 다른 다섯 구조에서 EF를 사용했음을 보였다. `GNORM`을 지정하면 문서상 기본 `DELHOF`/Herbert 및 일부 geometry 종료 검사가 일반 종료 조건으로 쓰이지 않는다. 다만 실제 BFGS 출력은 `HERBERTS TEST WAS SATISFIED IN BFGS` 문구와 최종 gradient 6.35967을 함께 보였다. 이 문구를 cutoff 달성으로 읽지 않고 최종 수치와 정상 종료를 따로 기록했다. 기존 출력 일부는 `TRUST RADIUS NOW LESS THAN 0.00010`로 끝났다. 여섯 ARC 마지막 Cartesian 좌표에서 `BFGS`를 각 1회 실행한 뒤, HCl을 제외한 다섯 비-HCl 구조에 두 번째이자 마지막으로 `EF LET DDMIN=0`을 실행했다. 이는 작은 trust-radius 종료에 대한 공식 안내를 따른 것이며 GNORM 기준은 0.1로 유지했다. 모든 원자의 x/y/z 좌표 최적화 flag는 1이었다. MMFF94 시작 conformer와 ARC 재시작 conformer는 국소 최적화 출발점일 뿐 global minimum의 증거가 아니다. HCl 이원자 분자는 MOPAC 매뉴얼상 선형 최적화에서 GNORM 예외이므로 두 번째 시도를 하지 않았다.','',
 '정상 종료(exit 0/`JOB ENDED NORMALLY`), SCF 수렴, GNORM 통과는 별도 판정이다. 재시도 계산은 SCF 수렴과 정상 종료를 보였지만 최선의 GNORM이 0.1 이하인 분자는 없었다. 따라서 요청한 gradient 기준에서 모든 구조 최적화는 부분 수렴이다. 원본 입력·출력·ARC와 해시 및 각 시도 시간은 `mopac/retries*/execution_manifest.json`에 있다. 두 배치의 MOPAC 프로세스 시간 합계는 '+outdata['total_additional_cpu_wall_seconds'].__str__()+'초, runner 전체 경과 시간은 43.969초였으며 3,600초 상한 이내였다.','',
 '| 분자 | 최선 시도 | GNORM kcal mol⁻¹ Å⁻¹ | ΔHf kcal/mol | HOMO eV | LUMO eV | gap eV | SCF/정상 종료 | GNORM≤0.1 |',
 '|---|---|---:|---:|---:|---:|---:|---|---|']
 for r in records:
  report.append(f"| {r['structure_id']} | {r['best_attempt']} | {r['best_gradient_norm_kcal_mol_A']:.5f} | {r['best_heat_of_formation_kcal_mol']:.5f} | {r['best_homo_eV']:.3f} | {r['best_lumo_eV']:.3f} | {r['best_gap_eV']:.3f} | {r['scf_converged']}/{r['normal_termination']} | 아니오 |")
 report += ['', '`CYCLES=n`은 지정하지 않았다. 공식 기본 시간은 `T=2D`; runner는 개별 300초와 전체 3,600초 외부 제한을 걸었고 어떤 job도 timeout되지 않았다. 각 최선 출력의 마지막 `CYCLE:` 값은 다음과 같다. `PRECISE`의 L-BFGS 60 cycle은 최저 에너지 구조 bookkeeping 구간이지 전체 geometry cycle cap이 아니다.', '', '| 구조 | 최선 출력의 마지막 geometry cycle |', '|---|---:|']
 for r in records:report.append(f"| {r['structure_id']} | {r['best_output_max_geometry_cycle']} |")
 report += ['', '최선 ARC 좌표의 원자 전하는 `mopac_best_atomic_charges.csv`, 여섯 분자의 구조는 `mopac_best_arc_geometries_partial.sdf`에 있다. 이 에너지/궤도/전하는 기재된 중성 성분 표현과 단일 구조에 대한 PM6/COSMO 결과다. 반응 장벽, 수율, 반응 가능성, pKa, 실험 용해도를 뜻하지 않는다. MOPAC 3D 이미지는 Matplotlib 투영이며 Discovery Studio 결과가 아니다.', '',
 '## 문헌 확장 경로와 반응 해석','',
 'AiZynthFinder 원본 검색에서 AIz-R01은 stock으로 표시된 diketone + sulfamidophenylhydrazine disconnection을 제시했다. 대표 `AIz-R01-LITEXP`는 공급 가능한 두 원료부터의 실험 경로를 위해 문헌 Claisen S01을 앞에 붙인 경로다. S01은 AiZynthFinder 예측이 아니다. 원본 route 그림은 parent run `../raw/aizynthfinder/route_structures.png`; 두 단계 구조 그림은 `figures/representative_two_step_route.png`다.', '',
 '**S01, Claisen condensation (문헌 보완).** 4-methylacetophenone의 acetyl methyl proton을 ethoxide가 제거해 enolate를 만든다. 탄소 enolate가 ethyl trifluoroacetate의 ester carbonyl을 공격하고, 사면체 중간체가 ethoxide를 제거해 β-diketone enolate를 형성한다. 작업 과정의 양성자 이동/산성 workup 이후 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione을 얻는다. Ethoxide는 염기이자 ester의 leaving group과 짝이 맞는 염기 선택에 기여한다. 이 전자 이동은 모델이 산출한 기작이 아니라 고전 Claisen 반응에 따른 화학적 해석이다. 문헌 조건은 NaOEt in situ, absolute ethanol, 25 °C, 3 h, 저자 보고 분리 수율 100%.', '',
 '**S02, pyrazole cyclocondensation.** β-diketone의 서로 다른 두 carbonyl 중 하나와 terminal NH₂ nitrogen이 축합해 hydrazone/imino intermediate를 만들고, 물이 제거된다. Ar–NH nitrogen이 다른 carbonyl 탄소를 분자 내 공격해 5원 고리를 닫고, proton transfer와 추가 탈수/방향족화로 pyrazole을 형성한다. 이것은 일반적인 축합 기작을 이용한 해석이며 실제 중간체/속도결정단계는 이 AI 모델들이 계산하지 않았다. 비대칭 β-diketone은 반대 방향 고리화로 regioisomer가 생길 수 있다. 문헌은 hydrazine hydrochloride 사용이 1,5-diarylpyrazole 선택성과 연결된 기존 결과를 설명하고, 선택 경로에서 N1-(4-sulfamoylphenyl), C5-(4-methylphenyl), C3-CF₃ 형태의 Celecoxib를 분리했다. 선택성은 AI 경로 하나만으로 독립 증명된 것이 아니라 문헌 보고로 근거를 둔다. 선택한 문헌 조건은 hydrazine hydrochloride, absolute ethanol, 80 °C, 17 h, 저자 보고 분리 수율 90%.','',
 'RSC 논문: Scholtz & Riley, “Improved batch and flow syntheses … celecoxib,” DOI [10.1039/D0RE00346H](https://doi.org/10.1039/D0RE00346H). 문헌의 100%와 90%는 실제 실험에서 보고된 분리 수율이며 AI 예측값이 아니다.', '',
 '## 조건 결과 검토','',
 'Parrot USPTO는 S01 상위 후보에서 THF/NaH 조합을, S02 상위 후보에서 ethanol을 제시했다. NaH는 enolate 형성 염기로 화학적으로 가능하지만 문헌 NaOEt/EtOH 프로토콜과 다른 조건이고, 모델 점수만으로 우수성을 판단할 수 없다. S02 ethanol은 문헌 용매와 맞지만 모델의 상위 조건이 온도·시간·수율을 제공하지 않는다. ASKCOS FP S01 top-1은 270.73196 K(−2.41804 °C), S02는 301.81008 K(28.66008 °C)이며 원본은 K로 보존했다. S02 온도는 문헌 80 °C보다 낮다. ASKCOS agent role은 다수 `UNKNOWN`이며 `Cl`의 역할/종은 원본 출력 이상의 의미로 확정하지 않는다. 출력에 보이는 `CO[Na]`는 sodium methoxide 후보 표현이지 선택한 문헌 sodium ethoxide와 같다고 간주하지 않는다. Parrot에는 온도 출력이 없다. 점수들은 모델별 순위 점수이며 서로 비교할 확률이나 수율이 아니다. 상세 후보는 `../experiment02/condition_candidates_comparison.csv`, 원본 JSON은 `../../raw/askcos_local/` 및 `../../raw/conditions/` 아래의 manifest 참조.', '',
 '## 수율 판단과 추가 분석 상태','',
 'Yield-BERT의 0.0080289/0.0067262는 USPTO milligram random-train scaler가 없는 표준화 출력이다. 대응 train split, split 고정 scaler, inverse transform을 확인하지 못해 두 단계 AI 수율은 `null`. DRFP는 2048-bit fingerprint이며 자체 수율 회귀기는 아니다. 가진 XGBoost 회귀기는 Buchwald–Hartwig 전용으로 두 반응에 OOD다. AZ ELN features는 데이터/feature 자료이지 대상 반응에 적용 가능한 사전학습 회귀 체크포인트가 아니다. 재학습·추가 데이터 다운로드는 하지 않았다. 문헌 수율은 분리해 유지한다. 학교 확인 항목은 `school_handoff/YIELD_CHECKPOINT_CHECKLIST.md`에 구체화했다.', '',
 'EPI Suite 녹는점·끓는점과 Discovery Studio CPK/접근성 평가는 학교에 이미 설치된 프로그램이 있을 때 수행한다. 이번 작업에서 설치하지 않았고, RDKit/Matplotlib 이미지를 해당 프로그램 결과로 표시하지 않는다. SynthEx는 기존 실패 원본을 유지하고 교수 안내에 따라 종료했다.', '',
 '## 재현·원본','',
 '- 최적화 종료 신호와 GNORM 관계, `LET DDMIN=0` 안전 동작, default cycle/time 제한 및 원본 optimizer 선택은 `MOPAC_OPTIMIZER_NOTES.md`에 별도로 정리했다.',
 '- MOPAC 실행: `python scripts/run_experiment03_mopac_arc_retries.py`, 이후 `python scripts/run_experiment03_mopac_retry2_ef_let.py` (기존 `aizynth-py311` 환경; 각 스크립트가 실행 파일/지원 DLL 해시를 검사).',
 '- 분석·그림·부분 수렴 SDF: `python scripts/build_experiment03_artifacts.py`.',
 '- 설치/학습 가중치/모델 재실행·외부 다운로드는 포함하지 않는다. AiZynthFinder, Parrot, ASKCOS 원본은 그대로 사용한다.',
 '- 시각 자료는 `analysis/experiment03/figures/figure_inventory.json` 해시 목록을 참조한다.', '',
 '### 매뉴얼','',
 '- [GNORM keyword](https://openmopac.net/Manual/gnorm.html), [geometric optimization criteria](https://openmopac.net/Manual/Geometry_criteria.html), [CYCLES](https://openmopac.net/Manual/cycles.html), [EF](https://openmopac.net/Manual/ef.html), [BFGS](https://openmopac.net/Manual/bfgs.html), [L-BFGS](https://openmopac.net/Manual/lbfgs.html), [PRECISE](https://openmopac.net/Manual/precise.html), [LET](https://openmopac.net/Manual/let.html), [geometry considerations](https://openmopac.net/Manual/Geometry_considerations.html), [precision](https://openmopac.net/Manual/precision.html), [MOPAC basic input/ARC files](https://openmopac.net/guides/basics/).']
 (E3/'EXPERIMENT03_REPORT.md').write_text('\n'.join(report)+'\n',encoding='utf8')
 cols=['structure_id','formula','attempt_label','gradient_norm_kcal_mol_A','gradient_norm_per_atom_kcal_mol_A','max_geometry_cycle','gnorm_target_met','scf_converged','job_ended_normally','heat_of_formation_kcal_mol','homo_eV','lumo_eV','homo_lumo_gap_eV','elapsed_seconds','output_sha256','arc_sha256']
 with (E3/'mopac_retry_comparison.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
  for x in records:
   for v in x['attempts']:w.writerow({'structure_id':x['structure_id'],'formula':x['formula'],**{k:v.get(k) for k in cols if k in v}})
 # Build a structure- and atom-order-checked SDF set from the best ARC coordinate for each species.
 name_to_file={'celecoxib':'01_celecoxib.sdf','4-methylacetophenone':'02_4_methylacetophenone.sdf','ethyl trifluoroacetate':'03_ethyl_trifluoroacetate.sdf','4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione':'04_4_4_4_trifluoro_1__4_methylphenyl_butane_1_3_dione.sdf','4-sulfamidophenylhydrazine':'05_4_sulfamidophenylhydrazine.sdf','hydrogen chloride':'06_hydrogen_chloride.sdf'}
 writer=Chem.SDWriter(str(E3/'mopac_best_arc_geometries_partial.sdf'))
 mols={}
 for rec in records:
  sid=rec['structure_id'];sdf=MOP/'preparation_v4'/'starting_structures_mmff94'/name_to_file[sid]
  ms=[m for m in Chem.SDMolSupplier(str(sdf),removeHs=False) if m]
  if len(ms)!=1:raise RuntimeError(f'Expected one source SDF record for {sid}')
  mol=Chem.Mol(ms[0]);atoms=parse_arc(bestarcs[sid])
  if len(atoms)!=mol.GetNumAtoms() or [a[0] for a in atoms]!=[a.GetSymbol() for a in mol.GetAtoms()]:raise RuntimeError(f'Atom mapping failed for {sid}')
  conf=mol.GetConformer()
  for i,(_,x,y,z) in enumerate(atoms):conf.SetAtomPosition(i,(x,y,z))
  mol.SetProp('structure_id',sid);mol.SetProp('geometry_status','partial; GNORM 0.1 not reached' if not rec['gnorm_target_met'] else 'GNORM target reached')
  mol.SetProp('best_attempt',rec['best_attempt']);mol.SetProp('best_GNORM_kcal_mol_A',str(rec['best_gradient_norm_kcal_mol_A']))
  mol.SetProp('heat_of_formation_kcal_mol',str(rec['best_heat_of_formation_kcal_mol']))
  mol.SetProp('HOMO_eV',str(rec['best_homo_eV']));mol.SetProp('LUMO_eV',str(rec['best_lumo_eV']))
  writer.write(mol);mols[sid]=mol
 writer.close()
 # Celecoxib 2D and a 3D projection from best partial MOPAC ARC geometry.
 target_data=json.loads((RUN/'target.json').read_text(encoding='utf-8'))
 target=Chem.MolFromSmiles(target_data.get('canonical_smiles') or target_data.get('smiles') or target_data.get('canonical_isomeric_smiles'))
 Chem.rdDepictor.Compute2DCoords(target)
 Draw.MolToFile(target,str(FIG/'celecoxib_2d_structure.png'),size=(1300,850),legend='Celecoxib | PubChem CID 2662 | structure verified against target InChIKey')
 # reaction route diagram
 interp=json.loads((RUN/'raw'/'aizynthfinder'/'route_reactions.json').read_text(encoding='utf-8'))['route_interpretation']['expanded_forward_steps']
 mol_info=[]
 for smi,label in [(interp[0]['reactants'][0],'4-Methylacetophenone'),(interp[0]['reactants'][1],'Ethyl trifluoroacetate'),(interp[0]['product_smiles'],'β-Diketone'),(interp[1]['reactants'][1],'4-Sulfamidophenylhydrazine·HCl'),(interp[1]['product_smiles'],'Celecoxib')]:
  m=Chem.MolFromSmiles(smi);Chem.rdDepictor.Compute2DCoords(m);mol_info.append((m,label))
 fig,ax=plt.subplots(figsize=(18,6));ax.set_axis_off()
 xpositions=[.07,.25,.47,.70,.92]; widths=[.13,.14,.15,.16,.17]
 for (mol,label),x,w in zip(mol_info,xpositions,widths):
  im=Draw.MolToImage(mol,size=(520,300),kekulize=True)
  axin=fig.add_axes([x-w/2,.37,w,.41]);axin.imshow(im);axin.axis('off');ax.text(x,.31,label,ha='center',va='top',fontsize=9.5,wrap=True)
 ax.text(.16,.56,'+',ha='center',va='center',fontsize=31,color='#222',transform=ax.transAxes)
 ax.annotate('',xy=(.425,.56),xytext=(.385,.56),xycoords='axes fraction',arrowprops=dict(arrowstyle='->',lw=1.8,color='#222'))
 ax.text(.355,.56,'→',ha='center',va='center',fontsize=25,color='#222',transform=ax.transAxes)
 ax.text(.585,.56,'+',ha='center',va='center',fontsize=31,color='#222',transform=ax.transAxes)
 ax.annotate('',xy=(.89,.56),xytext=(.84,.56),xycoords='axes fraction',arrowprops=dict(arrowstyle='->',lw=1.8,color='#222'))
 ax.text(.815,.56,'→',ha='center',va='center',fontsize=25,color='#222',transform=ax.transAxes)
 ax.text(.25,.97,'S01 • Claisen condensation (literature-expanded)',ha='center',fontsize=11,weight='bold',transform=ax.transAxes)
 ax.text(.25,.88,'NaOEt in situ • absolute EtOH • 25 °C • 3 h • 100% isolated (literature)',ha='center',fontsize=9,transform=ax.transAxes)
 ax.text(.75,.97,'S02 • Pyrazole cyclocondensation (AiZ R01 + literature)',ha='center',fontsize=11,weight='bold',transform=ax.transAxes)
 ax.text(.75,.88,'Hydrazine·HCl • absolute EtOH • 80 °C • 17 h • 90% isolated (literature)',ha='center',fontsize=9,transform=ax.transAxes)
 ax.text(.50,.08,'S01 is a literature expansion of an AiZynthFinder stock leaf. S02 is the original AI disconnection matched to the literature route.',ha='center',fontsize=9,color='#444',transform=ax.transAxes)
 fig.savefig(FIG/'representative_two_step_route.png',dpi=180,bbox_inches='tight');plt.close(fig)
 # Yield availability table
 fig,ax=plt.subplots(figsize=(10,2.8));ax.axis('off')
 cells=[['Route step','Literature isolated yield','Yield-BERT','DRFP/XGBoost','Accepted AI yield'],['AIZ-R01-S01 • Claisen','100%','raw standardized 0.00803; scaler unresolved','Buchwald–Hartwig model; OOD','null'],['AIZ-R01-S02 • pyrazole','90%','raw standardized 0.00673; scaler unresolved','Buchwald–Hartwig model; OOD','null']]
 tab=ax.table(cellText=cells[1:],colLabels=cells[0],cellLoc='center',loc='center',colWidths=[.22,.19,.26,.22,.11]);tab.auto_set_font_size(False);tab.set_fontsize(9);tab.scale(1,2.1)
 ax.set_title('Yield evidence status — literature values are not AI predictions',fontweight='bold',pad=18)
 fig.savefig(FIG/'yield_evidence_status.png',dpi=180,bbox_inches='tight');plt.close(fig)
 # Condition comparison table based on top-1 only; score meanings kept model-specific.
 with (E2/'condition_candidates_comparison.csv').open(encoding='utf-8-sig',newline='') as f:conditions=list(csv.DictReader(f))
 fig,ax=plt.subplots(figsize=(12,3.4));ax.axis('off')
 table=[['Step','Source','Top-ranked actual output','Temperature','Assessment'],
 ['S01 Claisen','Literature','NaOEt in situ; absolute EtOH','25 °C','reported isolated yield 100%'],
 ['S01 Claisen','Parrot USPTO','THF; NaH in candidate','not output','base/solvent differ; inspect plausibility'],
 ['S01 Claisen','ASKCOS FP','agents include sodium methoxide; roles partly unknown','−2.42 °C (from K)','not a reaction-success score'],
 ['S02 pyrazole','Literature','hydrazine·HCl; absolute EtOH','80 °C','reported isolated yield 90%'],
 ['S02 pyrazole','Parrot USPTO','ethanol','not output','solvent agrees; incomplete context'],
 ['S02 pyrazole','ASKCOS FP','agents include hydrazine, HCl, ethanol','28.66 °C (from K)','temperature differs from literature']]
 t=ax.table(cellText=table[1:],colLabels=table[0],cellLoc='left',loc='center',colWidths=[.14,.13,.31,.18,.24]);t.auto_set_font_size(False);t.set_fontsize(8.5);t.scale(1,1.65)
 ax.set_title('Top-ranked condition candidates versus selected literature protocol',fontweight='bold',pad=16)
 fig.savefig(FIG/'condition_candidates_comparison_table.png',dpi=180,bbox_inches='tight');plt.close(fig)
 # GNORM trajectory and quantitative descriptor panels from best-run outputs.
 fig,axs=plt.subplots(1,2,figsize=(14,5.5))
 x=list(range(len(records)));w=.24
 for k,(label,color) in enumerate([('Experiment02','#78909c'),('ARC BFGS retry 1','#ef8a17'),('ARC EF retry 2','#168c82')]):
  vals=[]
  for rec in records:
   match=next((a for a in rec['attempts'] if a['attempt_label']==label),None);vals.append(match['gradient_norm_kcal_mol_A'] if match else float('nan'))
  axs[0].bar([i+(k-1)*w for i in x],vals,width=w,label=label,color=color)
 axs[0].axhline(.1,color='#be123c',linestyle='--',label='GNORM target 0.1')
 axs[0].set_yscale('log');axs[0].set_ylabel('Final GNORM (kcal mol⁻¹ Å⁻¹, log scale)');axs[0].set_xticks(x,[r['structure_id'].replace('4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione','β-diketone').replace('4-sulfamidophenylhydrazine','hydrazine').replace('4-methylacetophenone','4-MAP').replace('ethyl trifluoroacetate','ETFA').replace('hydrogen chloride','HCl') for r in records],rotation=35,ha='right');axs[0].legend(fontsize=8)
 bestvals=[min(a['gradient_norm_kcal_mol_A'] for a in r['attempts']) for r in records]
 axs[1].bar(x,[r['best_heat_of_formation_kcal_mol'] for r in records],color='#4c78a8',label='ΔHf (kcal/mol)')
 ax2=axs[1].twinx();ax2.plot(x,[r['best_gap_eV'] for r in records],marker='o',color='#e45756',label='HOMO–LUMO gap (eV)')
 axs[1].set_xticks(x,['Celecoxib','4-MAP','ETFA','β-diketone','hydrazine','HCl'],rotation=30,ha='right');axs[1].set_ylabel('Heat of formation (kcal mol⁻¹)');ax2.set_ylabel('HOMO–LUMO gap (eV)')
 axs[1].set_title('Best recorded partial-geometry descriptors; not reaction metrics')
 fig.tight_layout();fig.savefig(FIG/'mopac_experiment03_best_descriptors_and_gnorm.png',dpi=180);plt.close(fig)
 # Consolidated state table with precise distinction between route/condition/yield stages.
 status_rows=[
  ['AiZynthFinder','ROUTE_REVIEWED_PARTIAL','five stored trees; S01 is literature expansion'],
  ['SynthEx','PARTIAL_NO_VALID_COMPLETE_ROUTE','failure preserved; no retry'],
  ['Parrot USPTO','INFERENCE_VERIFIED','two route steps; no temperature output'],
  ['ASKCOS v2 FP','INFERENCE_VERIFIED','official example + both route steps; top 3'],
  ['Yield-BERT','EXPLORATORY_RAW_ONLY','raw standardized values; accepted yield null'],
  ['DRFP/XGBoost','PARTIAL_FINGERPRINT_ONLY','2048-bit features; BH regressor OOD'],
  ['MOPAC PM6/COSMO','PARTIAL_GNORM_NOT_MET','SCF/normal exit; 0/6 best geometries meet 0.1'],
  ['EPI Suite','NOT_RUN','school task; use existing installation only'],
  ['Discovery Studio','NOT_RUN','school task; use existing installation only']]
 fig,ax=plt.subplots(figsize=(12,4.4));ax.axis('off')
 t=ax.table(cellText=status_rows,colLabels=['Model/tool','Verified project state','Evidence and limitation'],cellLoc='left',loc='center',colWidths=[.2,.28,.52]);t.auto_set_font_size(False);t.set_fontsize(8.6);t.scale(1,1.55)
 status_colors={'INFERENCE_VERIFIED':'#d8f3dc','ROUTE_REVIEWED_PARTIAL':'#fff0c2','PARTIAL_NO_VALID_COMPLETE_ROUTE':'#ffd9d9','EXPLORATORY_RAW_ONLY':'#ffe4c4','PARTIAL_FINGERPRINT_ONLY':'#ffe4c4','PARTIAL_GNORM_NOT_MET':'#ffd9d9','NOT_RUN':'#e9ecef'}
 for i,row in enumerate(status_rows,1):t[(i,1)].set_facecolor(status_colors.get(row[1],'white'))
 ax.set_title('Model and analysis evidence states for this Celecoxib project',fontweight='bold',pad=16)
 fig.savefig(FIG/'model_and_analysis_status.png',dpi=180,bbox_inches='tight');plt.close(fig)
 # Latest best Celecoxib 3D coordinate figure.
 m=mols['celecoxib'];conf=m.GetConformer();xyz=[conf.GetAtomPosition(i) for i in range(m.GetNumAtoms())]
 fig=plt.figure(figsize=(8,6));ax=fig.add_subplot(111,projection='3d')
 colors={'C':'#555555','N':'#3059a5','O':'#d83b32','S':'#c8a800','F':'#57a65a','H':'#eeeeee'}
 for i,a in enumerate(m.GetAtoms()):
  p=xyz[i];ax.scatter(p.x,p.y,p.z,s=8 if a.GetSymbol()=='H' else 30,c=colors.get(a.GetSymbol(),'#999'),depthshade=True)
  if a.GetSymbol()!='H':ax.text(p.x,p.y,p.z,a.GetSymbol(),fontsize=7)
 for b in m.GetBonds():
  p,q=xyz[b.GetBeginAtomIdx()],xyz[b.GetEndAtomIdx()];ax.plot([p.x,q.x],[p.y,q.y],[p.z,q.z],color='#555',linewidth=1.1)
 ax.set_title(f"Celecoxib • MOPAC PM6/COSMO best ARC • GNORM {next(r for r in records if r['structure_id']=='celecoxib')['best_gradient_norm_kcal_mol_A']:.5f} > 0.1\nPartial geometry only; Matplotlib 3D rendering, not Discovery Studio")
 ax.set_axis_off();fig.tight_layout();fig.savefig(FIG/'celecoxib_mopac_experiment03_best_arc_3d.png',dpi=190,bbox_inches='tight');plt.close(fig)
 # Existing reference figure inventory and image checks.
 pathraw=ROOT/'runs'/'celecoxib-20261214-experiment01'/'raw'/'aizynthfinder'/'route_structures.png'
 target_png=FIG/'celecoxib_2d_structure.png'
 inventory={'format':'experiment03-figure-inventory-v1','figures':[]}
 for label,p,description in [
  ('Celecoxib 2D',target_png,'New RDKit depiction of verified target structure'),
  ('AiZynthFinder raw routes',pathraw,'Existing saved raw-route structure diagram; original model routes'),
  ('Representative literature-expanded two-step route',FIG/'representative_two_step_route.png','New diagram; step 1 literature expansion, step 2 AIz R01 disconnection'),
  ('Condition comparison table',FIG/'condition_candidates_comparison_table.png','New top-ranked output table; scores not merged'),
  ('Temperature comparison graph',E2/'askcos_literature_temperature_comparison.png','Existing Kelvin→Celsius plot, data retained'),
  ('Yield availability table',FIG/'yield_evidence_status.png','New; accepted AI yields null'),
  ('MOPAC initial descriptor figure',E2/'mopac_descriptors_and_convergence.png','Existing original outputs'),
  ('MOPAC Experiment03 GNORM and descriptors',FIG/'mopac_experiment03_best_descriptors_and_gnorm.png','New retry comparison; no result meets target'),
  ('Model execution/partial/failure status table',FIG/'model_and_analysis_status.png','New; distinguishes successful inference, partial, OOD, and not-run work'),
  ('MOPAC Experiment02 final geometry preview',E2/'celecoxib_pm6_cosmo_final_geometry_preview.png','Existing ARC rendering from Experiment02; partial GNORM status'),
  ('MOPAC Experiment03 best ARC 3D',FIG/'celecoxib_mopac_experiment03_best_arc_3d.png','New Matplotlib projection of best ARC coordinates; partial, not Discovery Studio')]:
  inventory['figures'].append({'label':label,'path':p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else None,'exists':p.is_file(),'size_bytes':p.stat().st_size if p.is_file() else None,'sha256':digest(p) if p.is_file() else None,'description':description})
 (E3/'figure_inventory.json').write_text(json.dumps(inventory,indent=2,ensure_ascii=False),encoding='utf8')
 print(json.dumps({'mopac_best':[{k:r[k] for k in ('structure_id','best_attempt','best_gradient_norm_kcal_mol_A','gnorm_target_met')} for r in records],'figures':len(inventory['figures']),'all_figures_exist':all(x['exists'] for x in inventory['figures'])},indent=2,ensure_ascii=False))

if __name__=='__main__':main()
