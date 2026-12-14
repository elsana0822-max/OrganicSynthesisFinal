# 현재 진행 상태

기준: 2026-12-14. 로컬 설치·예제 검증 원본은 `C:\OrganicSynthesisWorkspace`에 보존하고, 공개 가능한 요약·재현 자료는 [`docs/local_setup/`](local_setup/)에 둔다. 이 설정 검증은 제출용 Celecoxib 분석과 구분한다.

| 항목 | 상태 | 이어서 할 일 |
|---|---|---|
| 대상 물질 | 세레콕시브 확정 | 대상 유지 |
| 구조·출처 입력 | PubChem 식별자·구조 출처 기록 | 학교 RDKit으로 InChIKey 확인 |
| 강의·과제 대조 | 관련 기준과 페이지 반영 완료 | [COURSE_ALIGNMENT.md](COURSE_ALIGNMENT.md) 참고 |
| 문헌 비교 자료 | 1차 논문 batch 두 단계 정리 완료 | 실제 AI 경로와 대조 |
| Skill·보고서 규칙 | OpenCode/Solar·실패 처리 절차 준비 | 실제 작성 세션에서 사용 |
| 조건 모델 연결 | 공식 입출력 기반 준비·변환 코드 작성 | 학교 버전과 실제 추론 연결 검증 |
| 수율 검토·기록 | 범위/변환 도구 준비 | 실제 체크포인트 확인 |
| OpenCode 전달·기록 | 오프라인 요청·원문·해시 보존 준비 | 노트북의 실제 버전·모델 확인 |
| 로컬 AiZynthFinder | `INFERENCE_VERIFIED` | CPU CLI·정책·필터·stock 및 Celecoxib 탐색을 로컬 설정 smoke test로 확인; 원본은 workspace `verification/aizynth/` |
| 로컬 SynthEx | `PARTIAL` | submission 브랜치 설치와 오프라인 replay demo 확인; live Gemini API 인증 필요 |
| 로컬 Parrot | `INFERENCE_VERIFIED` | 공개 USPTO 체크포인트로 예제 3개 CPU 추론; Reaxys 온도 데이터는 미확보 |
| 로컬 Yield-BERT | `INFERENCE_VERIFIED` | 공개 Buchwald–Hartwig 및 Suzuki HTE 체크포인트 예제 CPU 추론 |
| 로컬 DRFP | `INFERENCE_VERIFIED` | 2048-bit DRFP 생성 및 공개 Buchwald–Hartwig XGBoost 예제 추론 |
| 통합 Celecoxib 조건·수율 분석 | 미실행 | 대표 경로 각 단계에 적용 범위를 확인한 후 실행. HTE 예제 출력을 Celecoxib 값으로 사용하지 않음 |
| 구조 그림 | 미생성 | 실제 경로를 얻은 후 RDKit 사용 |
| Solar Pro 4 작성 | 미실행·연결 미확인 | 통합 Celecoxib 결과가 모이면 Skill을 사용해 기존 연결에서 작성 |
| 최종 DOCX/PDF | 미작성 | Solar 본문 변환·20쪽/배치 확인 |
| 추가점수 분석 | 미실행·선택 | 기본 결과 후 선택 |

## 구현 범위와 검증 한계

대상/실행/결과 검사, AiZynthFinder 실행 연결, 조건 입출력 변환, 수율 범위 기록, 문헌 분리, 대표 경로의 단계별 기록 누락 검사, 구조 그림, OpenCode 요청·세션 보존, 선택적 직접 API 호출, DOCX 변환 도구를 제공한다.

코드·형식 smoke test와 별개로 로컬 전용 환경에서 위 모델의 setup 예제 추론을 수행했다. 그 결과를 실제 Celecoxib 보고서의 합성 조건·수율로 사용하지 않았으며 `runs/`의 과제 실행 자료로 복사하지 않았다. 사용자 OpenCode의 Solar 연결도 검증하지 않았다. 확인한 upstream 소스 커밋은 로컬 설치와 구분해 기록했다.

이번 로컬 환경 작업에서는 ASKCOS를 설치하지 않았다. Parrot USPTO, Yield-BERT HTE, DRFP Buchwald–Hartwig 체크포인트의 setup 예제는 별도 CPU 환경에서 실제 추론했다. 각 적용 범위 및 Windows 패치는 [로컬 설치 보고서](local_setup/INSTALLATION_REPORT.md)에 있다. 이 setup 예제는 project `runs/`의 통합 Celecoxib 실행·결과가 아니다.

문헌 첨부만으로 예측 상태가 바뀌지 않는다. 실제 실패는 보고서에 포함할 수 있으나 미실행을 실패로 표시하지 않는다. `ready_for_report`는 기록 검사이고, 실험 성공·작성자 인증·제출 완료를 뜻하지 않는다.
