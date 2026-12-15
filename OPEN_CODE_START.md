# OpenCode에서 Solar Pro 4 보고서 작성 시작하기

최종 본문은 Solar Pro 4로 작성한다. 보고서 요청 전 이 저장소의 `skill/synthesis-report/SKILL.md`와 `references/` 전체, 최신 통합 `report_bundle.json`, linked raw evidence, Experiment02–06 보고서와 figure 목록을 읽게 한다.

## 시작 전 확인

1. OpenCode에서 `/models`를 열어 실제 `Solar Pro 4` 제공자와 모델 ID를 직접 확인한다. 설치명이나 provider alias만으로 연결 성공을 간주하지 않는다.
2. 현재 계정의 사용 권한·예상 비용·잔여 한도가 표시되거나 사용자가 확인한 경우에만 작성 호출을 시작한다. 확인되지 않으면 호출을 보류한다. 가능한 예산은 최종 보고서에 우선 사용한다.
3. `scripts/prepare_solar_pro4_request.py --help`와 `scripts/opencode_handoff.py --help`로 현재 인자를 확인하고 요청 파일을 생성한다. API 키는 입력/저장/로그하지 않는다.
4. 요청을 보낼 때 첨부 자료의 상대경로가 존재하고 Experiment06, 그림, 원본 조건 후보, null 수율 및 실패 기록이 포함됐는지 검증한다.

## 요청 메시지

```text
이 저장소의 skill/synthesis-report/SKILL.md와 그 references 전체를 먼저 읽고, 최신 runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json 및 모든 연결 원본/그림, analysis/experiment02부터 experiment06까지를 읽어라. Solar Pro 4로 한국어 학술 보고서를 작성하라. 총 20쪽 이하 DOCX가 제출 형식이다. 실제 AI 출력, 문헌 관측, 일반 화학 기작 해석, 미산출/실패를 분리하고, 구조 경로 그림과 단계별 조건·수율 상태를 포함하라. Yield-BERT 출력은 scaler가 없어 수율로 환산하지 말고, Experiment05 RandomForest의 split 중복과 약한 적용 범위를 반영하라. MOPAC GNORM 미달을 명시하고, EPI Suite의 KOWWIN/MPBPWIN/WSKOW 수치(물 용해도 4.341 mg/L, 25 °C)를 소프트웨어 추정값으로 모듈·단위·화면 원본과 함께 보고하라. `MP (exp database)` 158 °C는 예측값이 아닌 소프트웨어 표시 참고값으로 구분하고, 초기 잘린 Discovery Studio 캡처는 제외하고 후속 전체 구조 그림 3개를 사용하라. 세 번째 hydrazine 구조는 hydrochloride 염이 아닌 유리 염기 시각화이며, RDKit conformer를 표시한 것으로 최적화 결과가 아니다. SynthEx를 다시 호출하지 말라. 보고서 작성 중 새 모델/API 호출이나 결과 생성 없이 제공된 근거만 사용하라.
```

문체가 부자연스러우면 본문을 사람이 고치는 대신 `skill/synthesis-report/references/report-rules.md` 또는 작성 프롬프트를 고친 뒤 동일 자료로 Solar Pro 4에 재작성하게 한다. 모델 ID·호출 시각·입력 bundle hash·출력 파일·페이지 수·DOCX 검토 결과를 `opencode/`에 남긴다. 이번 설정에서는 Solar Pro 4 호출이나 보고서 본문 작성이 수행되지 않았다.
