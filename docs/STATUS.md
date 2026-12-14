# 현재 진행 상태

대상: Celecoxib (PubChem CID 2662, InChIKey `RZEKVGVHFLEQIL-UHFFFAOYSA-N`)

통합 run: `runs/celecoxib-20261214-experiment01-askcos-local/`

최신 분석: `analysis/experiment06/`

최종 Solar Pro 4 보고서: 아직 작성하지 않음.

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

- **Discovery Studio:** `C:\Program Files\BIOVIA\Discovery Studio 2025\bin\DiscoveryStudio2025.exe`, Client 25.1.0 (build 24284) 실행 확인. 기존 6-구조 SDF를 열고 3D Graphics 창과 CPK 표시를 확인했다. Experiment06 캡처 프레임은 전체 구조가 잘리지 않게 정리되지 않아 제출용 구조 그림으로 채택하지 않는다. 분자 계산이나 반응 접근성 분석은 수행하지 않았다. 필요하면 기존 RDKit 구조 그림을 사용하되 DS 결과라고 부르지 않는다.
- **EPI Suite:** 일반 절차로 설치 후 `C:\EPISUITE41\EPIWINNT.exe`를 실행했다. GUI에 표시된 EPI v4.10, KOWWIN v1.68, MPBPWIN v1.43의 Celecoxib 결과를 저장했다: log Kow 3.47, BP 500.04 °C, MP 212.62 °C, 25 °C VP 1.19×10⁻⁹ mmHg (1.59×10⁻⁷ Pa). `MP (exp database) 158 °C`는 별도 프로그램 표시 참고값이며 독립 확인되지 않은 데이터베이스 수치다. 물 용해도 미실행. 백신 설정은 바꾸지 않았다. 원본 화면·전사: `analysis/experiment06/epi_suite/`.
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
| Experiment06 | Discovery Studio Client CPK view, EPI KOWWIN/MPBPWIN 실제 GUI 추론, Pi/Feynman 격리 설치·CLI 점검, Skill 및 보고서 준비 갱신 |

Experiment01–05 원본과 보고서는 보존한다. 최신 세부사항, 해시, 실행 시간, 미완료 원인은 `analysis/experiment06/EXPERIMENT06_REPORT.md`와 `experiment06_results.json`에 연결한다.

## 보고서 준비 상태

경로·조건·수율(미산출 사유 포함)과 주요 분석 증거가 bundle에 연결되면 파일 준비 검사는 통과할 수 있다. `ready_for_report`는 기록/참조 충족 상태이며, 화학적 타당성이나 실험 검증을 뜻하지 않는다. Solar Pro 4 작성 전 문헌 인용, 그림 렌더링, DOCX 페이지 수와 출력을 다시 확인한다. EPI 값은 실제 추정 출력만 사용하고 추가 물성은 미실행 상태로 유지한다.
