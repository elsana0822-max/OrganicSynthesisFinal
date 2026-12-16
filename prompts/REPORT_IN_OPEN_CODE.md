# Solar Pro 4 보고서 요청 지침

먼저 `skill/synthesis-report/SKILL.md`, references 전체, 최신 통합 run의 `report_bundle.json`, Experiment01–08 원본과 그림을 읽는다. 실험 근거 없는 값을 만들지 말고, 부족/미완료 결과를 상태와 이유로 기록한다. Experiment08 EPI estimates, EPI embedded DB reference values, literature measurements, AI predictions, and chemical interpretation must remain distinct. The hydrazine estimate is for free base while the literature uses hydrochloride. Cite Experiment06 Discovery Studio CPK screenshots only as DS output; Experiment08 reaction-center drawing is RDKit. Parrot temperature and accepted AI yields remain null.

작성 조건: Celecoxib, 한국어 학술 문체, DOCX, 본문 11 pt, 총 20쪽 이하(약 15쪽 목표), 실제 경로 구조도·단계별 조건/수율·모델 역할/한계·추가 분석·실패·참고문헌 포함. `ready_for_report`는 근거 연결 상태다.

현재 파일은 내부 작성 지침이며, Solar Pro 4 호출이나 최종 보고서 본문을 포함하지 않는다.

상세 외부 프롬프트 없이도 Skill §14 및 references/report-rules.md의 필수 작성·검증 규칙을 모두 적용한다. 현재 Solar Pro 4 provider/model ID, reasoning, context/output 설정 및 확인 수준을 기록한다. 현재 OpenCode 환경에 저장된 Upstage 인증 항목과 `upstage/solar-pro4` 모델 목록을 확인했으나 기본 선택 모델은 고정되어 있지 않으므로, 실제 실행 화면과 응답의 모델 ID를 다시 확인한다. Upstage 공식 API alias는 `solar-pro-4`이며 기존 `solar-pro4` alias도 지원된다. 개발·문서 준비 중에는 reasoning medium을 사용하고, 최종 보고서 재현 검증에는 max를 권장한다. 사용자가 실제 선택한 설정을 임의 변경하지 않고 전달·적용 여부를 기록한다. 과거 provider 기록을 현재 실행값으로 사용하지 않는다. 실제 DOCX와 검증 기록을 report에 저장한다.
