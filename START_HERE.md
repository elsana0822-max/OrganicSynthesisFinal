# Celecoxib 프로젝트 시작 안내

이 저장소는 Celecoxib 합성 경로·반응 조건·수율 검토와 Solar Pro 4 보고서 작성을 재현한다. 최종 제출물은 20쪽 이하 DOCX이며, 이 작업 단계에서는 Solar Pro 4를 호출하거나 보고서 본문을 작성하지 않는다.

## 현재 상태

- 실제 경로 탐색: AiZynthFinder 원본과 대표 경로 `AIz-R01-LITEXP`를 보존했다. 이 경로는 AiZynthFinder 경로에 문헌의 Claisen 단계를 연결한 hybrid 경로이므로 두 출처를 구분한다.
- 조건 예측: ASKCOS FP와 Parrot의 두 단계 원본·상위 후보를 보존했다. 모델 점수는 성공 확률이나 수율이 아니다.
- 수율: Yield-BERT의 척도를 복원할 정확한 scaler가 없고 DRFP 탐색 모델은 평가 누출·희소 반응군·낮은 적용 유사도로 인해 단계별 AI 수율은 미산출(null)이다. 문헌 수율과 구분한다.
- 추가 분석: Experiment03의 PM6/COSMO는 SCF 및 정상 종료와 GNORM 기준 통과를 별도로 기록했고, 여섯 구조 모두 GNORM 0.1 미달이다. Experiment06 EPI Suite GUI 결과에는 log Kow 3.47, 끓는점 500.04 °C, 녹는점 212.62 °C, 증기압 추정치가 있다. Discovery Studio CPK 캡처는 분자 프레임이 잘렸고 계산은 수행하지 않았다.
- SynthEx는 교수 안내에 따라 실패 원본을 보존하고 추가 호출하지 않는다.

## 재현 순서

1. `skill/synthesis-report/SKILL.md`와 그 `references/` 전체를 읽는다.
2. `docs/STATUS.md` 및 통합 run `runs/celecoxib-20261214-experiment01-askcos-local/`의 manifest, `results.json`, `report_bundle.json`을 읽는다.
3. `analysis/experiment02`부터 최신 Experiment06까지 각 보고서와 원본 근거를 읽는다. 완료된 추론은 재실행하지 않는다.
4. 구조·단계 ID·문헌/모델 구분·표/그림 경로를 검증한다. 오프라인 검증은 `python scripts/project.py check`, `python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`, 기존 단위 테스트에서 시작한다.
5. 보고서 직전 OpenCode에서 **Solar Pro 4**를 직접 선택하고 모델 ID/세션을 기록한다. `OPEN_CODE_START.md`와 생성된 요청 파일을 따른다. 비용·한도가 확인되지 않으면 API를 호출하지 않는다.

## 주요 자료

| 위치 | 내용 |
|---|---|
| `inputs/celecoxib.json` | 대상 구조와 선정 이유 |
| `literature/` | 문헌 경로·조건·분리수율. AI 출력이 아님 |
| `runs/celecoxib-20261214-experiment01-askcos-local/` | 실제 실행 원본·분석·표·그림·최신 보고서 bundle |
| `skill/synthesis-report/` | 범용 재현 Skill, 모델/스키마/보고서 규칙 |
| `scripts/` | 기존 결과 연결·검증·그림·Solar 요청·DOCX 변환 코드 |
| `report/` | Solar가 작성한 최종 문서만 보관 |

## 환경 차이

저장소를 다른 컴퓨터에서 열 때 절대경로를 가정하지 않는다. Python 실행 파일, 설치 폴더 및 체크포인트 경로는 해당 환경에서 다시 확인하고, 실행 기록에는 상대경로와 버전을 적는다. EPI Suite는 현재 노트북에서 실행했으며 설치 위치와 출력 버전은 Experiment06 기록에 있다. Discovery Studio Client는 열었으나 저장 가능한 완전한 구조 이미지는 확보하지 못했다. `SCHOOL_START.md`는 선택적 대체 환경 안내다.
