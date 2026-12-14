# 현재 진행 상태

기준: 2026-12-14. setup 검증과 Celecoxib 본실험은 분리한다. 로컬 본실험 원본·재현 스크립트는 `runs/celecoxib-20261214-experiment01/`과 `installation/`에, 설정 검증 자료는 [`docs/local_setup/`](local_setup/)에 보존한다.

| 항목 | 상태 | 이어서 할 일 |
|---|---|---|
| 대상 물질 | 세레콕시브 확정 | 대상 유지 |
| 구조·출처 입력 | PubChem 식별자·구조 출처 기록 | 노트북 RDKit에서 목표 구조 확인 완료 |
| 강의·과제 대조 | 관련 기준과 페이지 반영 완료 | [COURSE_ALIGNMENT.md](COURSE_ALIGNMENT.md) 참고 |
| 문헌 비교 자료 | 1차 논문 batch 두 단계 정리 완료 | 실제 AI 경로와 대조 |
| Skill·보고서 규칙 | OpenCode/Solar·실패 처리 절차 준비 | 실제 작성 세션에서 사용 |
| 조건 모델 연결 | Parrot 공식 USPTO 모델 실행, 학교 ASKCOS 입력 준비 | Parrot CPU 본실험 완료; ASKCOS 학교 서버 정보 미확인 |
| 수율 검토·기록 | Yield-BERT raw 탐색 출력, DRFP 지문, domain review | 백분율 수율은 없음; USPTO 스케일·출력척도/도메인 불명, BH 전용 회귀 OOD |
| OpenCode 전달·기록 | 오프라인 요청·원문·해시 보존 준비 | 노트북의 실제 버전·모델 확인 |
| 로컬 AiZynthFinder | `INFERENCE_VERIFIED` + 본실험 경로 검토 | 5 trees 원본 보존; AIz-R01-LITEXP 혼합 대표 경로와 구조 그림 생성 |
| 로컬 SynthEx | `PARTIAL` | 목표 전용 Gemini 실행 11 calls/41,278 tokens; route review false positive·completion stock-only, 전체 경로 미확보 |
| 로컬 Parrot | setup `INFERENCE_VERIFIED`; 과제 경로 두 단계 추론 완료 | 각 단계 15 raw 후보, top-3, CPU 및 exit 0 기록; 온도 미지원 |
| 로컬 Yield-BERT | setup `INFERENCE_VERIFIED`; USPTO milligram 체크포인트 탐색 추론 | 실제 raw 표준화 출력은 보존; 적용범위 unknown, % 변환 불가로 채택 수율 없음 |
| 로컬 DRFP | setup `INFERENCE_VERIFIED`; 두 단계 2048-bit 특징 생성 | 기존 BH 회귀 모델은 OOD; 과제 수율 예측값 없음 |
| 통합 Celecoxib 조건·수율 분석 | Parrot 조건 후보와 미산출/범위 상태를 단계별로 기록 | literature와 모델 결과 비교는 run 결과 참고; 수율은 null |
| 구조 그림 | RDKit 경로 구조 gallery와 학교용 3D SDF 준비 | Discovery Studio/MOPAC 계산은 미실행 |
| Solar Pro 4 작성 | 미실행·연결 미확인 | 통합 Celecoxib 결과가 모이면 Skill을 사용해 기존 연결에서 작성 |
| 최종 DOCX/PDF | 미작성 | Solar 본문 변환·20쪽/배치 확인 |
| 추가점수 분석 | 미실행·선택 | 기본 결과 후 선택 |

## 구현 범위와 검증 한계

대상/실행/결과 검사, AiZynthFinder 실행 연결, 조건 입출력 변환, 수율 범위 기록, 문헌 분리, 대표 경로의 단계별 기록 누락 검사, 구조 그림, OpenCode 요청·세션 보존, 선택적 직접 API 호출, DOCX 변환 도구를 제공한다.

기존 로컬 설치 예제 추론은 setup 검증이다. 본실험은 별도 run ID로 관리한다. 사용자 OpenCode의 Solar 연결은 아직 검증하지 않았다. 확인한 upstream 소스 커밋과 실제 설치 revision은 구분해 기록했다.

ASKCOS는 로컬 설치/추론에서 제외했고 학교 주소·버전 확인 뒤 실행한다. Parrot·Yield-BERT·DRFP 본실험 기록은 run directory의 per-step raw outputs에 있다. Yield-BERT standardized output을 percent로 변환하지 않았고 DRFP BH regressor는 out-of-domain이다.

문헌 첨부만으로 예측 상태가 바뀌지 않는다. 실제 실패는 보고서에 포함할 수 있으나 미실행을 실패로 표시하지 않는다. `ready_for_report`는 기록 검사이고, 실험 성공·작성자 인증·제출 완료를 뜻하지 않는다.


## 본실험 1차 결과 (2026-12-14)

- AiZynthFinder 로컬 원본 tree 5개를 검토해 AIz-R01-LITEXP 혼합 대표 경로를 정리했다. 문헌 Claisen 단계와 AiZynthFinder의 pyrazole cyclocondensation disconnection은 출처를 분리했다. Colab 원본은 현재 저장소/작업공간에서 미확보다.
- SynthEx 목표 전용 Gemini 자동 탐색은 실행됐으나 ReactionJSON 제약과 화학 검토를 통과하는 완전 경로를 만들지 못했다. Analyst 형식 오류, critic false-positive 및 stock-only completion 원본을 보존했다. API 추가 사용량은 11 calls / 41,278 tokens.
- Parrot USPTO CPU 추론은 두 단계 모두 성공했으며 단계별 15 candidates 원본과 상위 3개를 보존했다. 설정상 온도 미지원. 조건의 화학적 채택 여부는 문헌과 별도 검토한다.
- Yield-BERT USPTO milligram CPU inference returned standardized outputs 0.0080288853 and 0.0067261667; applicability unknown and no percent yield adopted. DRFP produced 2048-bit fingerprints with 42/68 nonzero bits; the existing Buchwald-Hartwig regressor is out-of-domain.
- 학교 ASKCOS 및 MOPAC/EPI Suite/Discovery Studio는 본실험에서 실행하지 않았다. school_handoff에는 입력 준비물과 확인 절차를 보존한다.
