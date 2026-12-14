# 현재 진행 상태

기준일: 2026-12-14. 모델 설치 검증과 대상 물질 본실험 결과를 분리하고, 모델의 원본 출력과 화학적 판단을 각각 보존한다.

| 항목 | 상태 | 근거 및 한계 |
|---|---|---|
| 대상 물질 | Celecoxib 확정 | `inputs/celecoxib.json`; 주제 변경 없음 |
| AiZynthFinder | `INFERENCE_VERIFIED`; 대표 경로 부분 검토 | 기존 검색 tree 5개 재사용. 대표 경로 `AIz-R01-LITEXP`는 AI 검색 diketone 단계에 문헌 Claisen 단계를 확장한 경로이며 순수 AI 예측과 구분 |
| SynthEx | `PARTIAL_NO_VALID_COMPLETE_ROUTE`; 교수 안내에 따라 추가 호출 중단 | 자동 경로 검토 및 completion 결과는 있으나 신뢰 가능한 완전 경로 미확보. API 원본/실패 보존, 후속 시도 없음 |
| Parrot USPTO | `INFERENCE_VERIFIED` | 대표 경로 두 단계 CPU 추론, 단계별 15 후보 원본. 온도 예측 미지원 |
| ASKCOS v2 Context Recommender FP | `INFERENCE_VERIFIED` | 공식 예제 및 Celecoxib 두 단계 모두 HTTP 200, 각 상위 3개. [`ASKCOS_LOCAL.md`](ASKCOS_LOCAL.md), follow-on run과 raw manifest 참조 |
| Yield-BERT | `EXPLORATORY_RAW_ONLY` | 두 단계 출력은 표준화 값이고 반응 범위와 역정규화 통계 미확인. % 수율로 채택하지 않음 |
| DRFP / XGBoost | `PARTIAL_FINGERPRINT_ONLY` | 두 단계의 2048-bit 지문 생성. 보유 Buchwald–Hartwig 회귀기는 대상 반응과 범위가 달라 OOD |
| AI 예측 수율 | 미채택 | 유효성·도메인이 확인된 적용 가능 수율 모델 없음. 문헌 수율과 구분 |
| 문헌 비교 | 완료 | RSC 2021 DOI 10.1039/D0RE00346H; S01 100%, S02 90% isolated yield는 문헌 결과 |
| 학교 전용 추가 분석 | 대기 | MOPAC, EPI Suite, Discovery Studio는 노트북에서 실행하지 않음 |
| Solar Pro 4 최종 보고서 | 미작성 | 통합 run evidence를 사용하여 이후 Skill 절차에 따라 작성 |

## ASKCOS 로컬 본실험

공식 저장소 revision `d3422bf7681d6dd62abec214ac2ddbb319d6031f`에서 전용 Ubuntu WSL2 CPU 환경을 구성했다. Python 3.8.17, TensorFlow CPU 2.7.4, RDKit 2020.09.5 환경에서 의존성 검사와 import를 통과했다. 공식 v2 체크포인트 archive의 SHA-256은 `128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc`이다. 공식 FP API의 모델 초기화가 GRAPH 가중치도 적재하지만 GRAPH 추론 endpoint는 실행하지 않았다.

공식 README 예제와 `AIZ-R01-S01`, `AIZ-R01-S02`가 각각 HTTP 200과 세 후보를 반환했다. 이는 추론 성공이지 화학적 조건 검증이나 수율 예측이 아니다. S01의 염소 원자 표기와 비현실적으로 낮은 온도, S02의 문헌 온도와의 차이를 검토 기록했다. 모델 score는 수율/성공확률이 아니고 Parrot 점수와 직접 비교하지 않는다. 상세 결과와 정확한 원본 경로는 [`ASKCOS_LOCAL.md`](ASKCOS_LOCAL.md), `runs/celecoxib-20261214-experiment01-askcos-local/`을 참조한다.

설치 전 C: 가용 공간은 207.43 GiB, 실행 후 199.20 GiB로 100 GiB 안전 기준을 유지했다. 실행 중 process tree 최대 RSS 3.766 GiB, Windows 가용 메모리 최저 표본 약 1.08 GiB였다. CPU 서비스는 순차 사용한다. 신규 WSL/Docker, 관리자 설치는 없었다.

## 결과 출처와 다음 단계

- 부모 run `runs/celecoxib-20261214-experiment01/`의 기존 ASKCOS blocked 기록을 변경하지 않았다. 실제 로컬 응답은 분리된 `runs/celecoxib-20261214-experiment01-askcos-local/`에 이어 붙였다.
- SynthEx 실패는 보존하고 추가 호출하지 않는다. 교수님 2026-12-14 안내에 맞춘다.
- 학교에서는 설치된 MOPAC/EPI Suite/Discovery Studio와 수업용 수율 체크포인트를 확인한다. 노트북 ASKCOS 결과가 충분하면 학교에서 중복 호출하지 않는다.
- 보고서 작성 모델은 Solar Pro 4로 유지한다. 근거가 모이면 저장소 Skill을 읽혀 20쪽 이하 DOCX/PDF를 작성하고, 사람이 본문을 직접 수정하지 말고 Skill prompt를 조정한다.
