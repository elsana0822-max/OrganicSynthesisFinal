# Celecoxib 프로젝트 시작 안내

이 저장소는 Celecoxib 합성 경로, 반응 조건, 수율 적용 가능성 및 추가 분석 결과를 Solar Pro 4가 재현 가능한 근거에 기반해 한국어 보고서로 작성하도록 준비한다. 최종 제출물은 본문 11pt, 최대 20쪽 DOCX다. 이번 저장소 갱신에서는 최종 보고서 본문을 작성하거나 Solar Pro 4를 호출하지 않았다.

## 현재 상태

- 대표 경로 `AIz-R01-LITEXP`는 AiZynthFinder 결과를 문헌 경로의 Claisen 단계와 연결한 경로다. 모델 원본 결과와 문헌 보완 경로를 구분한다.
- ASKCOS FP와 Parrot은 두 단계의 조건 후보를 제공한다. 점수는 반응 성공 확률이나 수율이 아니다. Parrot 온도는 미제공 상태로 유지한다.
- AI 수율은 유효한 적용 범위와 척도 근거가 없어 두 단계 모두 `null`이다. 문헌 분리수율 100%, 90%는 AI 예측과 별개다.
- EPI Suite는 Celecoxib의 KOWWIN/MPBPWIN 및 WSKOW 물 용해도 추정과 경로 물질의 MPBPWIN 추정 결과를 보존한다. 예측, 프로그램 내부 DB 참고값, 문헌 측정값을 구분한다. Hydrazine 계산은 free base이며 문헌 반응물인 hydrochloride 염과 다르다.
- Discovery Studio Experiment06에는 Celecoxib, diketone 중간체, sulfamidophenylhydrazine의 전체 CPK 화면 이미지 3개가 있다. 이들은 RDKit 시각화 conformer를 표시하며 DS 계산이나 접근성 분석 결과가 아니다. Experiment08 재시도에서는 SDF 로딩 뒤 그래픽 뷰포트가 검게 남아 새 시각화에 실패했다. 별도 RDKit 접근성 분석과 그림은 DS 결과로 표시하지 않는다.
- MOPAC 결과는 SCF 수렴·정상 종료와 구조 최적화를 구분하며 GNORM 0.1 기준 미달을 유지한다. 적용 근거가 부족한 AI 수율은 만들지 않는다.
- 동일 모델 하네스 비교는 수행하지 않았다. SynthEx는 실패 근거를 보존하고 추가 호출하지 않는다. Experiment08에서 화학 실험을 종료했다.

## 보고서 작성 순서

1. `skill/synthesis-report/SKILL.md`와 `skill/synthesis-report/references/` 전체를 읽는다.
2. `docs/STATUS.md`와 통합 run `runs/celecoxib-20261214-experiment01-askcos-local/`의 `manifest.json`, `results.json`, `report_bundle.json`을 확인한다.
3. Experiment01~08의 원본 결과, 실패 기록, 표와 그림을 확인한다. 과거 상태 기록은 이력으로 읽고 현재 상태는 최신 Experiment08 결과 및 통합 config를 따른다.
4. 상대경로와 그림 존재 여부를 확인한다. 사전검증은 `python scripts/project.py check`, `python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`, 그리고 `python -m unittest discover -s tests`를 사용한다.
5. 실제 보고서 작성은 사용자가 OpenCode에서 Solar Pro 4를 선택해 내부 요청 파일 및 최신 bundle을 전달한 뒤 수행한다. 보고서 작성 후 DOCX 본문 11pt와 최종 페이지 수(20쪽 이하)를 검증한다. 문체·사실 수정은 본문을 사람이 직접 고치지 않고 Skill/근거를 수정한 뒤 Solar Pro 4가 재작성하도록 한다.

## 주요 자료

| 위치 | 내용 |
|---|---|
| `inputs/celecoxib.json` | 대상 구조 및 선정 정보 |
| `literature/` | 문헌 경로·조건·분리수율. AI 출력이 아님 |
| `runs/celecoxib-20261214-experiment01-askcos-local/` | 통합 실험 원본, 분석, 그림, 최신 bundle |
| `skill/synthesis-report/` | 범용 Skill, 모델·결과 계약·보고서 규칙 |
| `scripts/` | 결과 검증, bundle, handoff, Solar 요청 및 DOCX 변환 코드 |
| `report/` | Solar Pro 4가 작성할 최종 보고서 위치 |

## 다른 환경에서 재현

현재 노트북의 절대경로를 가정하지 않는다. Python 실행 파일, 프로그램 설치 위치 및 체크포인트는 각 환경에서 확인하고 실행 기록에는 상대경로, 버전, 명령과 종료 코드를 남긴다. `SCHOOL_START.md`는 선택적 대체 환경 안내이며 기본 실행 전제가 아니다. 이미 완료된 Experiment01~08 모델 추론과 화학 실험은 반복하지 않는다.
