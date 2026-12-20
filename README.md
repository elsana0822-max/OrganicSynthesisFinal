# OrganicSynthesisFinal

**AI 신약 유기합성 기말 프로젝트 · Celecoxib**

실험 근거와 재현 가능한 보고서 Skill을 관리하는 저장소다. 선택 모델은 11개 절의 학술 산문만 작성하고, `scripts/report_evidence_tables.py`가 검증 원본에서 표·SMILES·핵심 서지를 생성하며 공식 렌더러가 그림을 삽입한다. 자동 조립 결과는 실제 DOCX에서 다시 대조한다. 사용자가 선택한 모델이 공통 Skill과 검수·렌더링 절차를 사용한다. 교수님의 Solar Pro 4 조건은 과제 제출 자격 안내이며 소프트웨어 실행을 제한하지 않는다. 공식 DOCX/PDF는 공통 품질 검수와 사람의 시각 검토를 통과한 뒤에만 게시된다.

## 시작

**보고서 요청(GitHub 링크만 제공된 경우 포함)은 실제 터미널 실행 요청이다. 웹 열람 또는 본문 작성보다 먼저 다음 명령을 작성 모델의 터미널에서 실행한다. 사용자에게 대신 실행을 요구하지 않는다.**

```sh
python -c "import pathlib,tempfile,subprocess; p=pathlib.Path(tempfile.mkdtemp(prefix='OrganicSynthesisFinal-',dir=pathlib.Path.cwd())); subprocess.run(['git','clone','--config','core.autocrlf=false','--branch','main','https://github.com/elsana0822-max/OrganicSynthesisFinal.git',str(p)],check=True); print('CHECKOUT_DIR='+str(p))"
```

출력된 CHECKOUT_DIR의 [AGENTS.md](AGENTS.md)와 [SKILL.md](skill/synthesis-report/SKILL.md)를 로컬에서 읽고 같은 루트에서 아래 순서로 수행한다.

```sh
python scripts/report_pipeline.py prepare
```

준비 성공 및 `report/staging/authoring/run_source.json` 확인 → 새 학술 본문을 `report/staging/authoring/report.md`에 저장 → 즉시 다음 명령 실행:

```sh
python scripts/report_pipeline.py build
```

**PASS_DELIVERY_ASSETS_ONLY 후 build의 delivery_files 경로에 있는 실제 파일만 첨부한다.** 첫 실측 초과(REVISE_PAGE_LIMIT_ONCE)와 두 번째 초과(REVISE_PAGE_LIMIT_FINAL)에는 최대 두 차례 중복 산문만 조정한다. 세 번째에도 분량만 초과하고 다른 자동 검증을 통과하면 OVER_LIMIT_REVIEW_ONLY의 review_files(OVER_LIMIT_NOT_FOR_SUBMISSION DOCX/PDF)만 검토용으로 전달한다. 실제 페이지 수와 제출 불가를 명시한다. 정상 delivery_files 및 공식 게시 없음. `report/staging/authoring/delivery_files.json`은 코드가 생성하는 이번 실행의 전달 목록이다. 별도 DOCX/PDF 작성·표 이미지화·그림 크기 변경·Markdown 직접 변환 금지(페이지 초과 시에도 동일). PDF 변환이 불가능하면 검증된 DOCX와 미검증 사유를 전달한다. 준비 전 본문 출력 금지. 실행 불가 시 실제 명령·오류를 보고한다.

- 상태: `docs/STATUS.md`
- 필수 Skill: `skill/synthesis-report/SKILL.md` 및 `skill/synthesis-report/references/` 전체
- 단일 활성 자료: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- 단일 요청 파일: `prompts/REPORT_IN_OPEN_CODE.md`
- 일반 보고서는 위 prepare → 작성 → build 경로만 사용한다. build가 기존 preview-draft 및 verify-preview를 연속 호출하며, 원본 표 14개·그림 10개·사실 카드 21개와 실제 전달 파일을 동일하게 검사한다. MD는 중간 파일이다. 지침만 갱신된 경우 current 자동 갱신; 실험 재실행 없음.
- 별도 `report/final/` 게시 요청과 실제 검수 증거가 있을 때만 공식 렌더: `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json`
- 사람의 전체 페이지 검토 후 승인: `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id> --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json --visual-review report/staging/<session-id>/renders/<render-id>/visual_review.json`

과거 handoff와 요청문은 `archive/historical_handoffs/`에 보존하며 활성 작성·패키징에서는 제외한다. current 누락 또는 불일치 시 이전 자료로 fallback하지 않는다.

최종 문서는 한국어, 본문 11 pt, A4 사방 20 mm, 최대 20쪽이다. 실험 원본, AI 수율 미산출, 문헌 수율 및 모델 한계는 run 기록과 근거 문서를 기준으로 한다.

- 작성 전 prepare의 budget_plan에 따라 절별 산문 분량을 배분한다. build의 prose_budget.json에서 명백한 중복 위치와 보호 연구 주제를 검토한다. REVISE_DUPLICATION_FIRST는 큰 분량 초과 시 첫 렌더 전 한 차례 절 간 의미상 중복과 명백한 오류만 정리하라는 뜻이며 같은 build로 재시도한다. 새로운 비교·판단은 보존한다. 정상화 전 DOCX는 내부 임시 파일로만 생성·폐기되며 분량 초과 전용 검토본 예외 외 build 실패 시 DOCX/PDF는 전달하지 않는다. 핵심 내용과 11pt·그림 10개·표 14개를 보존하고 실제 19–20쪽 통과 시 추가 축소하지 않는다.

