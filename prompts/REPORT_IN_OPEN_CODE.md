# Solar Pro 4 보고서 작성 요청

저장소의 `skill/synthesis-report/SKILL.md`를 읽고 지시를 따른다. 유일한 준비 자료는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`이며, 고정 검증 명령은 `python scripts/finalize_report.py verify-current`이다. 검증이 실패하거나 자료가 없으면 이전 버전으로 대체하지 말고 중단한다.

현재 Skill과 current handoff를 확인한 뒤 Solar Pro 4가 한국어 보고서 초안을 `report/staging/<session-id>/`에 작성한다. 같은 초안에 `author_review.json`과 실제 작성 세션의 설정·Skill 읽기·파일 작성 근거를 기록한 `session_record.json`을 함께 준비한다. 본문은 A4, 사방 20 mm, 11 pt, 전체 20쪽 이하(권장 15–18쪽)로 한다.

공식 제출 파일은 `python scripts/finalize_report.py finalize --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/author_review.json --session-record report/staging/<session-id>/session_record.json`를 통과한 경우에만 생성된다. 초안, 검사 미실행/실패, 20쪽 초과 또는 해시 불일치 상태의 파일은 최종 산출물이 아니다. 최종 보고서 본문은 Solar Pro 4가 작성한다.
