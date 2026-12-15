# 최신 Celecoxib 결과를 Solar Pro 4 보고서 직전까지 검증

이 문서는 기존 추론을 반복하지 않는 오프라인 준비 프롬프트다. 먼저 저장소의 `skill/synthesis-report/SKILL.md`와 그 references 전부, `docs/STATUS.md`, 통합 run의 manifest/results/report_bundle, Experiment02–06 보고서·원본을 읽어라.

- 대상은 Celecoxib, route는 `AIz-R01-LITEXP`, 두 단계 ID는 기존 원본과 동일하게 유지한다.
- AiZynthFinder, SynthEx, ASKCOS, Parrot를 재실행하지 않는다. SynthEx는 추가 호출을 하지 않는다.
- Yield-BERT standardized output을 %로 바꾸지 않는다. DRFP RF는 Exploratory/OOD 한계를 포함한다. AI 수율은 null이며 문헌 수율과 구분한다.
- MOPAC GNORM 미달, EPI Suite의 KOWWIN/MPBPWIN 추정과 WSKOW 물 용해도(4.341 mg/L at 25 °C, 이전 log Kow 3.47 입력), Discovery Studio 전체 구조 시각화와 계산 미실행, Pi/Feynman의 같은 모델 비교 미실행을 현재 결과 JSON과 일치시킨다.
- 원본 수치, 구조 ID, 단계 ID, 이미지 경로, 파일 해시와 문서 요약을 오프라인으로 검증한다. 실제 결과만 수정하고 기존 Experiment01–05 원본은 유지한다.
- report bundle과 Solar 요청 파일을 재생성하되 Solar Pro 4를 호출하거나 최종 보고서 본문을 쓰지 않는다.
- 보고서 작성 전에 필요한 추가 사용자 조작이 남아 있으면 마지막에 항목별로 기록한다.
