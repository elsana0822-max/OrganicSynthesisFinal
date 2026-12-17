# OrganicSynthesisFinal

**AI 신약 유기합성 기말 프로젝트 · Celecoxib**

실험 근거와 재현 가능한 보고서 Skill을 관리하는 저장소다. 최종 본문은 Solar Pro 4가 작성하며, 공식 DOCX/PDF는 검수 통과 후에만 게시된다.

## 시작

- 상태: `docs/STATUS.md`
- 필수 Skill: `skill/synthesis-report/SKILL.md` 및 `skill/synthesis-report/references/` 전체
- 단일 활성 자료: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- 단일 요청 파일: `prompts/REPORT_IN_OPEN_CODE.md`
- current 검증: `python scripts/finalize_report.py verify-current`
- 공식 렌더: `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json`
- 사람의 전체 페이지 검토 후 승인: `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id> --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json --visual-review report/staging/<session-id>/renders/<render-id>/visual_review.json`

과거 handoff와 요청문은 `archive/historical_handoffs/`에 보존하며 활성 작성·패키징에서는 제외한다. current 누락 또는 불일치 시 이전 자료로 fallback하지 않는다.

최종 문서는 한국어, 본문 11 pt, A4 사방 20 mm, 최대 20쪽이다. 실험 원본, AI 수율 미산출, 문헌 수율 및 모델 한계는 run 기록과 근거 문서를 기준으로 한다.
