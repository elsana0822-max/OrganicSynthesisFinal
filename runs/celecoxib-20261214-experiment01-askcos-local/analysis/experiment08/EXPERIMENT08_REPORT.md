# Experiment08 — 추가 물성·반응 중심 시각화 및 제출 준비

작성 시각: 2026-12-15T17:13:47+00:00 UTC  
통합 실행: `runs/celecoxib-20261214-experiment01-askcos-local/`  
대상: Celecoxib, 대표 경로 `AIz-R01-LITEXP`

## 요약

기존 EPI Suite v4.10 / MPBPWIN v1.43 GUI에서 ethyl trifluoroacetate, β-diketone, 4-sulfamidophenylhydrazine **free base**의 실제 구조 문자열을 넣어 계산하고, 결과의 SMILES와 formula를 대조했다. 결과는 모델 추정값이며 실측값이 아니다. EPI 내부 DB 일치값은 별도 표시했다. 이전 EPI Celecoxib 및 4-methylacetophenone 결과는 재사용했다.

| 입력 물질 | CAS | EPI 추정 MP (°C) | EPI 추정 BP (°C) | EPI 내부 DB 참고값 (°C) |
|---|---:|---:|---:|---|
| 4-methylacetophenone (Exp07 재사용) | 122-00-9 | 7.85 | 209.72 | MP 28; BP 226 |
| Ethyl trifluoroacetate | 383-63-1 | -85.17 | 60.16 | BP 61 |
| 4,4,4-trifluoro-1-(4-methylphenyl)butane-1,3-dione | 720-94-5 | 56.47 | 268.17 | 없음 확인 |
| 4-sulfamidophenylhydrazine free base | 4392-54-5 | 131.93 | 351.92 | 없음 확인 |
| Celecoxib (Exp06 재사용) | 169590-42-5 | 212.62 | 500.04 | MP 158 |

EPI 값은 `epi_properties.csv`, 구조·모듈·원본 hash와 함께 `epi_properties.json`에 있다. ethyl trifluoroacetate의 BP=61 °C, log Kow DB match=1.18; 4-methylacetophenone의 MP/BP DB match=28/226 °C; celecoxib MP DB reference=158 °C는 EPI 출력 내부의 참고값이며 독립 문헌 실측값으로 확인한 값이 아니다. β-diketone 및 hydrazine free base에 해당 MPBP 실험 DB match는 이 출력에서 보이지 않았다.

## ASKCOS 및 문헌 온도와 비교

`epi_temperature_comparison.csv`에는 각 단계별 ASKCOS 세 후보와 문헌 batch 온도 두 종류를 따로 넣었다. S01 ASKCOS는 -2.418, -3.176, -5.033 °C이고 문헌 batch 조건은 absolute ethanol, in situ sodium ethoxide, 25 °C, 3 h, 저자 보고 분리 수율 100%다. 4-methylacetophenone의 EPI MP 추정 7.85 °C보다 ASKCOS 온도가 낮다(내장 DB 참고 MP는 28 °C). Ethyl trifluoroacetate의 MP 추정은 -85.17 °C, BP 추정 60.16 °C이므로 이 비교 온도에서는 모델상 융점과 끓점 사이에 해당한다.

S02 ASKCOS는 28.660, 25.955, 25.489 °C이며 문헌 batch 조건은 absolute ethanol, 80 °C, 17 h이고 저자 보고 분리 수율은 90%다. β-diketone의 EPI MP 추정 56.47 °C는 ASKCOS 후보보다 높고, 문헌 온도는 이 추정 MP보다 높다. 그러나 용매 속 용해/상태는 순물질 MP/BP로 결정할 수 없다. 실험 경로의 hydrazine은 hydrochloride 염이다. 이번 MPBP 입력은 neutral free base이므로 131.93/351.92 °C를 HCl 염 물성으로 읽지 않는다. 반응 혼합물, 절대 ethanol, 농도, 압력, 염 형성, 모델 불확실성을 고려해야 한다.

Parrot USPTO 모델이 온도를 내지 않아 모든 Parrot 온도 필드는 비어 있다. ASKCOS 온도도 반응 성공확률 또는 수율이 아니다. ASKCOS S01의 MTBE/NaOMe 및 HCl 표기와 Parrot의 ether/MTBE/THF, sodium methoxide 또는 sodium hydride 후보는 문헌의 NaOEt/absolute ethanol/25 °C와 다르다. S02 모델의 ethanol/HCl 후보와 문헌 hydrazine hydrochloride/ethanol/80 °C 조건은 부분적으로 맞지만 모델 점수는 검증된 반응확률이 아니다. SMILES `Cl`과 `[ClH]` 역할을 임의로 확정하지 않는다.

EPI v4.10 요약에는 MP/BP 외에도 WSKOWWIN v1.42 물 용해도 및 MPBPWIN 증기압 추정값이 있으나, 이는 추가적인 모델 결과일 뿐 용해 실측값이 아니다. 파일에 원값과 단위를 유지했다.

## Discovery Studio 및 구조 접근성

Experiment06 Discovery Studio 2025 Client (25.1.0.24284)의 Celecoxib, diketone, hydrazine free-base CPK 전체 구조 캡처를 재사용했다. Experiment08에서 기존 SDF를 넘겨 Client를 열려 했을 때 창 제목이 `Set Up Discovery Studio`였고 Client 작업공간이 표시되지 않았다. setup 조작은 하지 않았다. 따라서 **새 Discovery Studio 반응 중심 표시·거리 측정·접근방향 분석을 수행했다고 주장하지 않는다.**

대신 RDKit 2D 그림 `figures/reaction_center_atom_mapping.png`에서 기존 Experiment07 atom mapping으로 S01의 4-methylacetophenone α-C0와 ethyl trifluoroacetate carbonyl C3, S02 diketone carbonyl C5/C8 및 hydrazine N0/N1을 강조했다. 이는 구조 주석 그림이며 3D 접근성 계산이 아니다. Experiment07의 기존 conformer 분석과 수치는 재사용했고 새 conformer나 거리 계산은 만들지 않았다. 기존 결과는 10개 diketone conformer를 선별했고 2.5 Å 기준 두 방향의 중앙 접근 여유는 aryl 측 carbonyl에서 1.781/3.297 Å, CF3 측에서 각 2.666 Å였다. 이는 분리 분자 기하 지표이며 위치 선택성·속도·수율 예측이 아니다. 기존 3D 그림 `analysis/experiment07/figures/reaction_center_approach_vectors_3d.png`를 함께 참고한다.

## 하네스 비교와 수율 상태

OpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 CLI가 설치되어 있음을 확인했다. OpenCode auth 목록에 저장 provider 항목이 있음을 확인했지만 같은 model/provider를 세 하네스에서 사용할 수 있는지, 비용이 없고 잔여 quota가 충분한지 확인하지 못했다. 따라서 공통 과제와 rubric은 보존했지만 모델을 호출하지 않았다. 결과 차이 분석이나 성능 순위는 없다. Solar Pro 4는 호출하지 않았다.

AI 수율은 S01/S02 모두 `null`로 유지한다. Yield-BERT 출력은 scaler/domain 검증이 없고 DRFP는 해당 반응에 적합한 검증 수율 회귀기가 아니다. 실험 문헌의 100%와 90%는 authors-reported isolated yields로 별도 보존하며 AI 수율로 쓰지 않는다. MOPAC을 재실행하지 않았으며 GNORM 미달 상태도 바꾸지 않았다.

## 재현 및 파일

보고서 작성 전 준비 과정에서 통합 경로 구조도가 추가되었다. `figures/celecoxib_full_two_step_route.png`는 저장된 검증 순방향 reaction SMILES를 RDKit으로 그린 파생 그림이며, 새 모델 추론이나 화학 실험이 아니다. S01의 문헌 기반 경로 확장과 S02의 AiZynthFinder R01/문헌 일치를 구분하고, S02 입력의 별도 `[ClH]` 성분을 그대로 표현했다. 원본 SMILES와 그림 SHA-256은 `figure_manifest.json`에 기록한다.

- 입력/원본: `raw/episuite/` — summary text는 EPI 결과 pane의 Copy 기능으로 보존. 각 summary의 SMILES/formula를 검사.
- EPI 비교 table / structured output: `epi_properties.csv`, `epi_properties.json`, `epi_temperature_comparison.csv`.
- 시각화: `figures/celecoxib_full_two_step_route.png` (보고서 준비 파생물), `figures/askcos_temperature_epi_mp_comparison.png`, `figures/reaction_center_atom_mapping.png`.
- 코드: `scripts/build_experiment08.py`, `scripts/run_epi_suite_additional.ps1`.
- 하네스: `harnesses/common_task.md`, `harnesses/evaluation_rubric.csv`, `harnesses/run_plan.json`.
- 최신 작업 상태와 파일 hash: `experiment08_results.json`, `model_status.csv`, `experiment08_manifest.json`.

Experiment08은 EPI 세 화합물 추정값과 RDKit 반응 중심 그림 기준으로 부분 완료다. 물성 비교는 상 상태나 반응성 검증이 아니고, 새 DS GUI 분석 및 동일모델 하네스 비교는 미완료다. 최종 보고서 작성은 기존 원본·실패·한계를 포함해 진행할 수 있으나 모든 선택 분석이 완료된 것은 아니다. `ready_for_report`는 근거 기록 준비 상태일 뿐 타당성 인증이 아니다.

## Discovery Studio 재시도 기록 (2026-12-16T02:42:24+09:00)

사용자가 이전 설정 창을 승인한 뒤 Discovery Studio Visualizer Client가 실행되어 기존 `celecoxib_route_structures_3d` SDF 문서와 6개 구조의 데이터 표가 열려 있음을 확인했다. 그래픽 뷰를 활성화하고 데이터 표를 전환해 표시를 시도했으나, 그래픽 뷰포트가 검은 화면으로 남아 분자 구조가 렌더링되지 않았다. 따라서 화면 맞춤, 반응 중심 원자 표시, 거리 측정 및 새 DS 그림 내보내기는 완료하지 못했다. 이는 계산 결과가 아니며, RDKit 생성 그림과 구분한다.

- SDF가 열린 데이터 표 화면: `analysis/experiment08/raw/discovery_studio/experiment08_ds_sdf_open_table_retry.png`
- DS 그래픽 뷰포트가 검게 표시된 화면: `analysis/experiment08/raw/discovery_studio/experiment08_ds_blank_graphics_retry.png`
- 각 캡처 SHA-256: `dfd7461291ada5cbb86e66e1369654cb50de382d8c8b2a9b33fa1a450570715a`, `47957cd2429d0475a27b7421ab0d949c894af74eae74be8fd93b37a403ffdcc5`
- 기존 Experiment06 DS 이미지 3개는 계속 재사용한다. Experiment07의 RDKit 접근성 지표도 재실행하지 않았다.

## Checksum and line-ending note

`raw_summary_sha256` preserves the original captured-byte digest. `raw_summary_sha256_lf_normalized` is added for comparing the same UTF-8 text after CRLF/CR-to-LF normalization across Windows and Git checkouts. The Experiment08 manifest applies that normalized policy to text records; binary screenshots continue to use exact-byte SHA-256. ZIP manifest entries always hash the exact packaged bytes.
