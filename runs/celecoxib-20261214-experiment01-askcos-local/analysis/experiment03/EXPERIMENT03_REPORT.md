# Experiment03 — MOPAC 보완, 반응 해석 및 학교 작업 준비

기준 실행: `celecoxib-20261214-experiment01-askcos-local` · 대표 경로 `AIz-R01-LITEXP`. 이 문서는 모델 원본·문헌 사실·화학적 해석을 나눈 보완 기록이며 Solar Pro 4 최종 보고서 본문이 아니다.

## MOPAC 재시도와 종료 판정

보안 확인: 두 실행 전 `mopac.exe` SHA-256은 기존 검증값 `0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967`와 일치했다. `mopac.dll`, `libiomp5md.dll`, `mopac-param.exe`, `mopac-makpol.exe`도 기존 공식 archive 기준 SHA-256과 일치했다. 탐지 대상 `mopac-bz.exe`는 이 작업에서 열거나 해시 확인·실행하지 않았고, 복원·다운로드·재추출하지 않았다. BZ를 호출하지 않았다.

공식 MOPAC 매뉴얼은 `GNORM=n`을 계산된 gradient norm이 기준 아래로 내려갈 때 적용하는 최적화 기준으로 정의한다. 기본 `EF`는 100개 미만 변수에서, 100개 이상에서는 기본 `L-BFGS`를 사용하며 `BFGS`를 명시할 수 있다. 이전 출력은 Celecoxib에서 L-BFGS와 별도 EF/BFGS 시도를, 다른 다섯 구조에서 EF를 사용했음을 보였다. `GNORM`을 지정하면 문서상 기본 `DELHOF`/Herbert 및 일부 geometry 종료 검사가 일반 종료 조건으로 쓰이지 않는다. 다만 실제 BFGS 출력은 `HERBERTS TEST WAS SATISFIED IN BFGS` 문구와 최종 gradient 6.35967을 함께 보였다. 이 문구를 cutoff 달성으로 읽지 않고 최종 수치와 정상 종료를 따로 기록했다. 기존 출력 일부는 `TRUST RADIUS NOW LESS THAN 0.00010`로 끝났다. 여섯 ARC 마지막 Cartesian 좌표에서 `BFGS`를 각 1회 실행한 뒤, HCl을 제외한 다섯 비-HCl 구조에 두 번째이자 마지막으로 `EF LET DDMIN=0`을 실행했다. 이는 작은 trust-radius 종료에 대한 공식 안내를 따른 것이며 GNORM 기준은 0.1로 유지했다. 모든 원자의 x/y/z 좌표 최적화 flag는 1이었다. MMFF94 시작 conformer와 ARC 재시작 conformer는 국소 최적화 출발점일 뿐 global minimum의 증거가 아니다. HCl 이원자 분자는 MOPAC 매뉴얼상 선형 최적화에서 GNORM 예외이므로 두 번째 시도를 하지 않았다.

정상 종료(exit 0/`JOB ENDED NORMALLY`), SCF 수렴, GNORM 통과는 별도 판정이다. 재시도 계산은 SCF 수렴과 정상 종료를 보였지만 최선의 GNORM이 0.1 이하인 분자는 없었다. 따라서 요청한 gradient 기준에서 모든 구조 최적화는 부분 수렴이다. 원본 입력·출력·ARC와 해시 및 각 시도 시간은 `mopac/retries*/execution_manifest.json`에 있다. 두 배치의 MOPAC 프로세스 시간 합계는 43.748초, runner 전체 경과 시간은 43.969초였으며 3,600초 상한 이내였다.

| 분자 | 최선 시도 | GNORM kcal mol⁻¹ Å⁻¹ | ΔHf kcal/mol | HOMO eV | LUMO eV | gap eV | SCF/정상 종료 | GNORM≤0.1 |
|---|---|---:|---:|---:|---:|---:|---|---|
| celecoxib | ARC EF retry 2 (LET DDMIN=0) | 0.59832 | -173.21660 | -9.488 | -1.318 | 8.170 | True/True | 아니오 |
| 4-methylacetophenone | ARC EF retry 2 (LET DDMIN=0) | 0.24989 | -37.32308 | -9.808 | -0.717 | 9.091 | True/True | 아니오 |
| ethyl trifluoroacetate | ARC BFGS retry 1 | 0.41486 | -250.89355 | -11.947 | -0.610 | 11.337 | True/True | 아니오 |
| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | ARC EF retry 2 (LET DDMIN=0) | 0.50798 | -221.68246 | -9.953 | -1.133 | 8.820 | True/True | 아니오 |
| 4-sulfamidophenylhydrazine | ARC EF retry 2 (LET DDMIN=0) | 1.34845 | -60.62200 | -8.839 | -0.583 | 8.256 | True/True | 아니오 |
| hydrogen chloride | Experiment02 | 1.80826 | -36.23526 | -11.744 | 2.561 | 14.305 | True/True | 아니오 |

`CYCLES=n`은 지정하지 않았다. 공식 기본 시간은 `T=2D`; runner는 개별 300초와 전체 3,600초 외부 제한을 걸었고 어떤 job도 timeout되지 않았다. 각 최선 출력의 마지막 `CYCLE:` 값은 다음과 같다. `PRECISE`의 L-BFGS 60 cycle은 최저 에너지 구조 bookkeeping 구간이지 전체 geometry cycle cap이 아니다.

| 구조 | 최선 출력의 마지막 geometry cycle |
|---|---:|
| celecoxib | 55 |
| 4-methylacetophenone | 24 |
| ethyl trifluoroacetate | 13 |
| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | 132 |
| 4-sulfamidophenylhydrazine | 73 |
| hydrogen chloride | 27 |

최선 ARC 좌표의 원자 전하는 `mopac_best_atomic_charges.csv`, 여섯 분자의 구조는 `mopac_best_arc_geometries_partial.sdf`에 있다. 이 에너지/궤도/전하는 기재된 중성 성분 표현과 단일 구조에 대한 PM6/COSMO 결과다. 반응 장벽, 수율, 반응 가능성, pKa, 실험 용해도를 뜻하지 않는다. MOPAC 3D 이미지는 Matplotlib 투영이며 Discovery Studio 결과가 아니다.

## 문헌 확장 경로와 반응 해석

AiZynthFinder 원본 검색에서 AIz-R01은 stock으로 표시된 diketone + sulfamidophenylhydrazine disconnection을 제시했다. 대표 `AIz-R01-LITEXP`는 공급 가능한 두 원료부터의 실험 경로를 위해 문헌 Claisen S01을 앞에 붙인 경로다. S01은 AiZynthFinder 예측이 아니다. 원본 route 그림은 parent run `../raw/aizynthfinder/route_structures.png`; 두 단계 구조 그림은 `figures/representative_two_step_route.png`다.

**S01, Claisen condensation (문헌 보완).** 4-methylacetophenone의 acetyl methyl proton을 ethoxide가 제거해 enolate를 만든다. 탄소 enolate가 ethyl trifluoroacetate의 ester carbonyl을 공격하고, 사면체 중간체가 ethoxide를 제거해 β-diketone enolate를 형성한다. 작업 과정의 양성자 이동/산성 workup 이후 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione을 얻는다. Ethoxide는 염기이자 ester의 leaving group과 짝이 맞는 염기 선택에 기여한다. 이 전자 이동은 모델이 산출한 기작이 아니라 고전 Claisen 반응에 따른 화학적 해석이다. 문헌 조건은 NaOEt in situ, absolute ethanol, 25 °C, 3 h, 저자 보고 분리 수율 100%.

**S02, pyrazole cyclocondensation.** β-diketone의 서로 다른 두 carbonyl 중 하나와 terminal NH₂ nitrogen이 축합해 hydrazone/imino intermediate를 만들고, 물이 제거된다. Ar–NH nitrogen이 다른 carbonyl 탄소를 분자 내 공격해 5원 고리를 닫고, proton transfer와 추가 탈수/방향족화로 pyrazole을 형성한다. 이것은 일반적인 축합 기작을 이용한 해석이며 실제 중간체/속도결정단계는 이 AI 모델들이 계산하지 않았다. 비대칭 β-diketone은 반대 방향 고리화로 regioisomer가 생길 수 있다. 문헌은 hydrazine hydrochloride 사용이 1,5-diarylpyrazole 선택성과 연결된 기존 결과를 설명하고, 선택 경로에서 N1-(4-sulfamoylphenyl), C5-(4-methylphenyl), C3-CF₃ 형태의 Celecoxib를 분리했다. 선택성은 AI 경로 하나만으로 독립 증명된 것이 아니라 문헌 보고로 근거를 둔다. 선택한 문헌 조건은 hydrazine hydrochloride, absolute ethanol, 80 °C, 17 h, 저자 보고 분리 수율 90%.

RSC 논문: Scholtz & Riley, “Improved batch and flow syntheses … celecoxib,” DOI [10.1039/D0RE00346H](https://doi.org/10.1039/D0RE00346H). 문헌의 100%와 90%는 실제 실험에서 보고된 분리 수율이며 AI 예측값이 아니다.

## 조건 결과 검토

Parrot USPTO는 S01 상위 후보에서 THF/NaH 조합을, S02 상위 후보에서 ethanol을 제시했다. NaH는 enolate 형성 염기로 화학적으로 가능하지만 문헌 NaOEt/EtOH 프로토콜과 다른 조건이고, 모델 점수만으로 우수성을 판단할 수 없다. S02 ethanol은 문헌 용매와 맞지만 모델의 상위 조건이 온도·시간·수율을 제공하지 않는다. ASKCOS FP S01 top-1은 270.73196 K(−2.41804 °C), S02는 301.81008 K(28.66008 °C)이며 원본은 K로 보존했다. S02 온도는 문헌 80 °C보다 낮다. ASKCOS agent role은 다수 `UNKNOWN`이며 `Cl`의 역할/종은 원본 출력 이상의 의미로 확정하지 않는다. 출력에 보이는 `CO[Na]`는 sodium methoxide 후보 표현이지 선택한 문헌 sodium ethoxide와 같다고 간주하지 않는다. Parrot에는 온도 출력이 없다. 점수들은 모델별 순위 점수이며 서로 비교할 확률이나 수율이 아니다. 상세 후보는 `../experiment02/condition_candidates_comparison.csv`, 원본 JSON은 `../../raw/askcos_local/` 및 `../../raw/conditions/` 아래의 manifest 참조.

## 수율 판단과 추가 분석 상태

Yield-BERT의 0.0080289/0.0067262는 USPTO milligram random-train scaler가 없는 표준화 출력이다. 대응 train split, split 고정 scaler, inverse transform을 확인하지 못해 두 단계 AI 수율은 `null`. DRFP는 2048-bit fingerprint이며 자체 수율 회귀기는 아니다. 가진 XGBoost 회귀기는 Buchwald–Hartwig 전용으로 두 반응에 OOD다. AZ ELN features는 데이터/feature 자료이지 대상 반응에 적용 가능한 사전학습 회귀 체크포인트가 아니다. 재학습·추가 데이터 다운로드는 하지 않았다. 문헌 수율은 분리해 유지한다. 학교 확인 항목은 `school_handoff/YIELD_CHECKPOINT_CHECKLIST.md`에 구체화했다.

EPI Suite 녹는점·끓는점과 Discovery Studio CPK/접근성 평가는 학교에 이미 설치된 프로그램이 있을 때 수행한다. 이번 작업에서 설치하지 않았고, RDKit/Matplotlib 이미지를 해당 프로그램 결과로 표시하지 않는다. SynthEx는 기존 실패 원본을 유지하고 교수 안내에 따라 종료했다.

## 재현·원본

- 최적화 종료 신호와 GNORM 관계, `LET DDMIN=0` 안전 동작, default cycle/time 제한 및 원본 optimizer 선택은 `MOPAC_OPTIMIZER_NOTES.md`에 별도로 정리했다.
- MOPAC 실행: `python scripts/run_experiment03_mopac_arc_retries.py`, 이후 `python scripts/run_experiment03_mopac_retry2_ef_let.py` (기존 `aizynth-py311` 환경; 각 스크립트가 실행 파일/지원 DLL 해시를 검사).
- 분석·그림·부분 수렴 SDF: `python scripts/build_experiment03_artifacts.py`.
- 설치/학습 가중치/모델 재실행·외부 다운로드는 포함하지 않는다. AiZynthFinder, Parrot, ASKCOS 원본은 그대로 사용한다.
- 시각 자료는 `analysis/experiment03/figures/figure_inventory.json` 해시 목록을 참조한다.

### 매뉴얼

- [GNORM keyword](https://openmopac.net/Manual/gnorm.html), [geometric optimization criteria](https://openmopac.net/Manual/Geometry_criteria.html), [CYCLES](https://openmopac.net/Manual/cycles.html), [EF](https://openmopac.net/Manual/ef.html), [BFGS](https://openmopac.net/Manual/bfgs.html), [L-BFGS](https://openmopac.net/Manual/lbfgs.html), [PRECISE](https://openmopac.net/Manual/precise.html), [LET](https://openmopac.net/Manual/let.html), [geometry considerations](https://openmopac.net/Manual/Geometry_considerations.html), [precision](https://openmopac.net/Manual/precision.html), [MOPAC basic input/ARC files](https://openmopac.net/guides/basics/).
