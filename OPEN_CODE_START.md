# Solar Pro 4 보고서 작성 시작 — 단일 진입점

1. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 실행한다. 성공하지 않으면 작업을 중단한다. 이전 버전으로 fallback하지 않는다.
2. `skill/synthesis-report/SKILL.md`와 references 전체를 읽고, 검증된 고정 자료 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`의 prompt, bundle, manifest, runtime profile, review/session 템플릿을 확인한다. 고정 요청 파일은 `prompts/REPORT_IN_OPEN_CODE.md`다.
3. Solar Pro 4가 작성한 본문과 검수 기록은 `report/staging/<session-id>/`에만 저장한다. 실제 작성 세션의 provider/model/reasoning/context/output 설정 및 Skill 읽기 기록을 남기되 확인되지 않은 설정을 추정하지 않는다.
4. 공식 승인 절차는 `python scripts/finalize_report.py finalize --draft ... --review ... --session-record ...` 하나다. 이 절차는 current 자료, 내용 검수, 실제 Word/LibreOffice 페이지 수, 레이아웃 및 반환 파일 해시를 확인하고 모든 필수 조건을 통과한 파일만 `report/final/<release-id>/`에 게시한다. 검수 전 또는 실패 파일은 공식 최종본이 아니다.

이 안내만으로 모델 API 호출, 실험 재실행 또는 설치를 수행하지 않는다.
