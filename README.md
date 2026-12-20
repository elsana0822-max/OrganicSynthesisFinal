# OrganicSynthesisFinal

**AI 신약 유기합성 기말 프로젝트 · Celecoxib**

실험 근거와 재현 가능한 보고서 Skill을 관리하는 저장소다. 선택 모델은 11개 절의 학술 산문만 작성하고, `scripts/report_evidence_tables.py`가 검증 원본에서 표·SMILES·핵심 서지를 생성하며 공식 렌더러가 그림을 삽입한다. 자동 조립 결과는 실제 DOCX에서 다시 대조한다. 사용자가 선택한 모델이 공통 Skill과 검수·렌더링 절차를 사용한다. 교수님의 Solar Pro 4 조건은 과제 제출 자격 안내이며 소프트웨어 실행을 제한하지 않는다. 공식 DOCX/PDF는 공통 품질 검수와 사람의 시각 검토를 통과한 뒤에만 게시된다.

## 시작

- 상태: `docs/STATUS.md`
- 필수 Skill: `skill/synthesis-report/SKILL.md` 및 `skill/synthesis-report/references/` 전체
- 단일 활성 자료: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- 단일 요청 파일: `prompts/REPORT_IN_OPEN_CODE.md`
- 먼저 Skill의 명령으로 최신 GitHub를 clone하고, 같은 루트에서 `python scripts/start_report.py` 실행. 종료 0 및 READY_TO_AUTHOR_NOT_FINAL_REPORT 확인 후에만 본문 작성. 지침만 변경된 경우 current 자동 갱신, 실험 재실행 없음.
- 검토용 실제 조립: `python scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md` (일반 보고서 작성·변환은 이 명령을 사용; 원본 표·SMILES·실제 그림·페이지·서식 검사, 세션 증빙이나 수동 해시 기록 불필요, 최종 승인 아님). 실제 DOCX와 동일 DOCX의 PDF 전달이 기본이며, PDF 변환 불가 시 검증된 DOCX만 전달하고 실제 페이지 수 미검증을 명시한다. MD는 중간 산출물이다. 전달 전에 `python scripts/finalize_report.py verify-preview --docx <실제 docx_path>` 실행 후 PASS_DELIVERY_ASSETS_ONLY를 확인한다.
- 별도 `report/final/` 게시 요청과 실제 검수 증거가 있을 때만 공식 렌더: `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json`
- 사람의 전체 페이지 검토 후 승인: `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id> --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json --visual-review report/staging/<session-id>/renders/<render-id>/visual_review.json`

과거 handoff와 요청문은 `archive/historical_handoffs/`에 보존하며 활성 작성·패키징에서는 제외한다. current 누락 또는 불일치 시 이전 자료로 fallback하지 않는다.

최종 문서는 한국어, 본문 11 pt, A4 사방 20 mm, 최대 20쪽이다. 실험 원본, AI 수율 미산출, 문헌 수율 및 모델 한계는 run 기록과 근거 문서를 기준으로 한다.

