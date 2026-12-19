# 현재 진행 상태

대상: Celecoxib (PubChem CID 2662, InChIKey `RZEKVGVHFLEQIL-UHFFFAOYSA-N`)

통합 run: `runs/celecoxib-20261214-experiment01-askcos-local/`

최신 분석: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment08/`

최종 Solar Pro 4 보고서: 아직 작성하지 않음.

## 보고서 작성 제어 상태

- 공식 활성 자료는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` 하나이며, 고정 요청은 `prompts/REPORT_IN_OPEN_CODE.md`다.
- `python scripts/current_report_handoff.py ensure`로 검증한다. 지침만 변경됐으면 검증 후 갱신하며 그 외 오류 시 과거 handoff로 fallback하지 않는다. 이전 자료는 `archive/historical_handoffs/`에 해시 대조하여 보존했다.
- 초안은 `report/staging/<session-id>/`에 둔다. 일반 보고서 작성·변환은 `preview-draft`로 내용·그림·페이지·서식 검사를 통과한 검토용 DOCX/PDF를 만든다. 별도 공식 게시 요청과 실제 검수 증거가 있을 때만 render-draft 및 approve-render를 사용한다.
- 실제 작성 증빙은 공식 게시에만 요구한다. 일반 보고서 작성용 preview-draft에서는 세션/검수 JSON 및 수동 해시 기록이 필요하지 않다. 준비용 runtime profile을 실제 작성 증거로 사용하지 않는다.
- 보고서가 아직 작성되지 않았으므로 최종 내용, 실제 제출 페이지 수와 제출 적합성은 미검증이다.

## 예측 결과

| 작업 | 현재 상태 | 근거 |
|---|---|---|
| AiZynthFinder 경로 | 실제 탐색·검토 완료. 대표 `AIz-R01-LITEXP`는 AI pyrazole 단계와 문헌 연결 Claisen 단계를 구분한 hybrid route | `results.json`, `analysis/experiment02/` |
| SynthEx | 오류와 부분 결과 보존, 교수 안내에 따라 추가 호출 중단 | `analysis/experiment01/`, SynthEx 원본·실패 기록 |
| Parrot 조건 | 두 단계 추론 완료, 온도 미제공 USPTO checkpoint | `raw/conditions/parrot/`, 단계별 CSV |
| ASKCOS FP 조건 | 두 단계 실제 추론 완료. 원본 온도는 K이며 Celsius 병기값을 검산 | `raw/conditions/askcos_context_recommender/`, `analysis/experiment02/` |
| Yield-BERT | raw standardized output만 보존, 대응 scaler 없음. 두 단계 AI 수율 null | `analysis/experiment02/yield_model_assessment.json` |
| DRFP + 기존 BH 회귀기 | 대상 반응에 out-of-domain | `analysis/experiment05/` |
| DRFP + 실험용 RandomForest | 학습·내부 holdout은 완료했으나 공식 split 복제와 낮은 지표/희소 반응군 때문에 Celecoxib 수율 미채택 | `analysis/experiment05/drfp_rf_metrics.json`, 보고서 |
| MOPAC PM6/COSMO | 기존 실행 결과와 재시도 유지. SCF/정상 종료는 성공했지만 GNORM≤0.1 구조는 없음 | `analysis/experiment02/mopac/`, `analysis/experiment03/` |

## 선택 분석 및 실행 환경

- **Discovery Studio:** `C:\Program Files\BIOVIA\Discovery Studio 2025\bin\DiscoveryStudio2025.exe`, Client 25.1.0 (build 24284)에서 기존 6-구조 SDF를 열고 3D/CPK 표시를 확인했다. 후속 작업에서 Celecoxib, diketone, 4-sulfamidophenylhydrazine 구조의 전체 화면 그림을 저장했다. Fit To Screen은 중간체 one-entry view에 사용했다. 좌표는 RDKit 시각화 conformer이며 분자 계산·반응 접근성 분석은 수행하지 않았다. 이미지와 해시는 `analysis/experiment06/experiment06_results.json`에 있다.
- **EPI Suite:** 기존 설치본 `C:\EPISUITE41\EPIWINNT.exe`를 재사용했다. Experiment06 Celecoxib 물 용해도와 기존 물성을 유지하고, Experiment07 4-methylacetophenone 및 Experiment08 ethyl trifluoroacetate, beta-diketone, neutral hydrazine free base의 MPBPWIN v1.43 출력을 추가했다. Experiment08의 입력·결과·화면 캡처 누락 사항은 해당 manifest에 기록한다. 값은 모델 예측치이며 실험 측정값이 아니다. hydrazine free base와 문헌 HCl 염을 혼동하지 않는다.
- **Pi:** 프로젝트 전용 npm prefix에 `@earendil-works/pi-coding-agent@1.10.0` 설치; npm lifecycle scripts 비활성 상태. `--version`/`--help` 성공. 모델 호출 없음.
- **Feynman:** 동일 prefix에 `@companion-ai/feynman@0.5.83` 설치; lifecycle scripts 비활성 상태. 버전 출력 0.5.83. `--help`는 종료되지 않아 제한 시간 후 중단했고 재시도하지 않았다. 모델 호출 없음.
- **공통 환경:** Experiment06 시작 시점 C: 여유 약 194 GiB, RAM 약 15.5 GiB 총량. CPU 우선, 신규 데이터·가중치 다운로드나 기존 추론 재실행 없음.

## Experiment 이력

| 단계 | 누적 내용 |
|---|---|
| Experiment01 | 통합 Celecoxib 경로·조건 모델 추론 및 SynthEx 기록 |
| Experiment02 | 수율 척도 검토, MOPAC PM6/COSMO 계산, 데이터 검산 |
| Experiment03 | GNORM 재시도, 기작·그림·학교 대체 환경 자료 |
| Experiment04 | 소스·환경 조사와 승인 대기 목록 |
| Experiment05 | 고정 USPTO data audit, 누출 점검, DRFP RF 탐색 평가. 수율 채택 없음 |
| Experiment06 | Discovery Studio Client 3D/CPK 전체 구조 시각화, EPI KOWWIN/MPBPWIN 기존 결과와 WSKOW 물 용해도 실제 GUI 추론, Pi/Feynman 격리 설치·CLI 점검, Skill 및 보고서 준비 갱신 |
| Experiment07 | EPI methylacetophenone MPBP, RDKit conformer 접근성 기술자, 기존 MOPAC 검토 |
| Experiment08 | EPI 세 추가 중성 물질 MPBP, 온도/순물질 상 범위 표·그림, RDKit 반응 중심 강조. DS 새 반응 중심 작업과 모델 하네스 비교는 미완료 |

Experiment01–07 원본과 보고서는 보존한다. Experiment06–08의 세부사항과 해시는 각각 해당 분석 폴더의 보고서와 결과 JSON/manifest에 연결한다.

## 보고서 준비 상태

경로·조건·수율(미산출 사유 포함)과 주요 분석 증거가 bundle에 연결되면 파일 준비 검사는 통과할 수 있다. `ready_for_report`는 기록/참조 충족 상태이며, 화학적 타당성이나 실험 검증을 뜻하지 않는다. Solar Pro 4 작성 전 문헌 인용, 그림 렌더링, DOCX 페이지 수와 출력을 다시 확인한다. EPI 값은 실제 추정 원본만 사용하고, 미실행 물성을 채워 넣지 않는다.


## Experiment07 (historical follow-up)

Historical Experiment07 snapshot: runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment07/. EPI MPBPWIN v1.43 was verified for 4-methylacetophenone only: estimated MP 7.85 °C and BP 209.72 °C; its EPI database reference fields are separate. The other three requested reactants were not obtained in that experiment due to the GUI modal; Experiment08 later calculated them. Existing Celecoxib EPI results were reused. RDKit conformer approach descriptors, indexed structures and CSV/figures were generated. MOPAC acid/base review reuses prior SCF/normal termination records while GNORM remains unmet. Harness comparison was prepared but not called; cost/model identity remain unverified. Accepted AI yields remain null. See Experiment07 report/status/manifest.


## Experiment08 — current latest follow-up (historical analysis, report artifacts updated 2026-12-17)

- Three additional EPI Suite EPI v4.10 / MPBPWIN v1.43 analyses returned exact-input matched outputs: ethyl trifluoroacetate MP -85.17 °C / BP 60.16 °C; beta-diketone 56.47 / 268.17 °C; neutral hydrazine free base 131.93 / 351.92 °C. Values are estimates. Existing Celecoxib and 4-methylacetophenone values are reused. The hydrazine hydrochloride literature salt was not calculated.
- ASKCOS S01 temperatures are -2.418, -3.176, -5.033 °C; S02 temperatures are 28.660, 25.955, 25.489 °C. Literature batch conditions remain 25 °C and 80 °C respectively. Parrot temperature is unavailable. The comparison is pure-component only and is not a reaction outcome prediction.
- New RDKit highlighted atom map, temperature/phase graphic, and full two-step 2D reaction scheme are in `analysis/experiment08/figures/`; the scheme is indexed in `figure_manifest.json`. Experiment07 accessibility calculation and Experiment06 DS CPK images are reused. Discovery Studio first showed `Set Up Discovery Studio`; after the user approved the setup prompt, the existing six-entry SDF loaded, but the Graphics viewport remained black. Fit-to-screen, reaction-center labels/distances, and new DS views were not completed.
- OpenCode/Pi/Feynman versions are recorded, but same-provider cost/quota could not be established; no harness model calls were made. No Solar Pro 4 call.
- AI yield remains null; no MOPAC execution; existing GNORM limitation is unchanged. Report and manifest preserve a missing per-molecule EPI result screenshot for the diketone even though its text summary is complete.
- See `analysis/experiment08/EXPERIMENT08_REPORT.md`, results, model status, and SHA-256 manifest. `ready_for_report` continues to mean linked evidence coverage only.

## Experiment08 Discovery Studio retry (2026-12-16)

After the user accepted the setup prompt, the existing Discovery Studio Client opened the `celecoxib_route_structures_3d` SDF and showed its six-molecule table. The Graphics view was enabled, but its viewport remained black. Fit-to-screen, reaction-center labels/distances, and new DS image export therefore remain uncompleted. Evidence and hashes are recorded in `analysis/experiment08/discovery_studio_retry.json`; existing Experiment06 DS images remain the only successful DS figures. This is a GUI rendering failure, not a molecular-analysis result.

## Report authoring workflow clarification (2026-12-18)

The active report workflow is model-independent: the user-selected author uses the same Skill, fixed `opencode/current` evidence, renderer, content/layout gates, human visual review, and quality approval. Solar Pro 4 remains the professor's course-submission requirement only; software quality approval does not assess submission eligibility. Older status lines above describe historical experiment decisions and are not model-selection gates.
