---
name: synthesis-report
description: 검증 원본 자동 조립과 학술 해석을 분리하여 Celecoxib 보고서를 작성한다.
---

# AI 신약 유기합성 보고서

**보고서 작성 요청은 전체 절차의 실행 요청이다. 작성 모델은 자기 터미널 도구로 clone부터 전달 검증까지 직접 실행한다. 사용자에게 명령 실행·CHECKOUT_DIR·로그 전달·준비 완료 확인을 요청하거나 계획·목차만 답하지 않는다. 준비 관문 통과 시 추가 확인 없이 즉시 본문 작성→조립→검증→전달까지 계속한다.** 터미널 도구가 실제로 없거나 실행이 차단된 경우에만 구체적인 장애를 보고한다.

**실행 지침이다. 선택된 모델은 학술적 판단과 설명만 작성한다. 원본 사실·수치 표·SMILES·그림·문헌 핵심 서지는 저장소 코드가 자동 생성하고 실제 DOCX에서 원본과 대조한다. 모든 모델에 동일한 절차를 적용한다.**

## 실행 관문 (순서 고정)

| 관문 | 실제 통과 조건 |
|---|---|
| 1. 저장소 확보 | 이번 세션의 clone 성공 및 CHECKOUT_DIR 확보 |
| 2. 작성 준비 | start_report 종료 0, READY_TO_AUTHOR_NOT_FINAL_REPORT, 원본 표 14·그림 10·사실 카드 21 |
| 3. 본문 작성 | 이번 세션의 새 report.md, 11개 절 |
| 4. 조립·검증 | preview-draft → verify-preview 종료 0, 실제 DOCX/PDF |
| 5. 전달 | delivery_audit 통과와 전달 파일 SHA 일치 |

**1–2가 통과하기 전에는 목차·본문·MD·DOCX를 작성하지 않는다.** 웹 열람은 실행이 아니다. 실패 시 실제 명령·종료 코드·오류를 확인하고 원인만 해결한다. 같은 오류 재시도 실패 시 중단하며 임의 변환·구버전·웹 자료로 우회하지 않는다.

1. **첫 도구 호출은 작성 모델 자신의 터미널에서 clone 실행이다(사용자에게 명령을 전달하지 않는다).** 저장소 밖의 쓰기 가능한 폴더에서 아래 명령을 실행한다. 이번 세션에서 성공한 같은 clone만 재사용할 수 있다.

```sh
python -c "import pathlib,tempfile,subprocess; p=pathlib.Path(tempfile.mkdtemp(prefix='OrganicSynthesisFinal-',dir=pathlib.Path.cwd())); subprocess.run(['git','clone','--config','core.autocrlf=false','--branch','main','https://github.com/elsana0822-max/OrganicSynthesisFinal.git',str(p)],check=True); print('CHECKOUT_DIR='+str(p))"
```

출력의 CHECKOUT_DIR 절대경로로 이동하여 이후 모든 명령·본문·출력을 그 루트에서 처리한다. 로컬 AGENTS.md와 이 SKILL.md를 읽는다. Python 3.10+ 및 report 패키지를 확인한다. 누락 시에만 같은 Python으로 `python -m pip install python-docx Pillow PyMuPDF` 실행(설치 제한 시 venv). Word/LibreOffice 미설치는 DOCX 생성 차단 사유가 아니다.

2. 다음 명령을 실행한다. 실제 HEAD=원격 main 확인, current ensure 및 fact-cards·필수 자산 검사를 한 번에 수행한다. 반환된 상태와 21개 카드를 확인해야 작성 가능하다. 줄바꿈만 달라진 원본 텍스트는 기록 SHA와 바이트 수가 정확히 일치할 때만 이번 clone에서 복원하며, 그 외 해시 불일치는 차단한다.

```sh
python scripts/start_report.py
```

새 실험, API, ZIP, push, 전체 테스트 불필요. 활성 자료는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` 하나다. 다음 파일을 실제로 읽고 필요한 값만 조회한다.

| 파일 | 역할 |
|---|---|
| [report-rules.md](references/report-rules.md) | 절별 학술 해석 요구사항 |
| [celecoxib-evidence.md](references/celecoxib-evidence.md) | 화학 오류 방지와 근거 |
| [models.md](references/models.md) | 실제 모델과 한계 |
| [result-contract.md](references/result-contract.md) | 결과 상태 및 출처 |
| current/report_facts.md | 검증값 요약·원본 안내 |
| current/report_outline.md | 정확한 11개 제목 |
| current/required_figures.json | 실제 그림·캡션 |
| [final-review.md](references/final-review.md) | 학술 검토 및 출력 기준 |

3. 준비 명령의 절별 사실 카드(원본·자동 삽입 문장·해석 과제)를 적용한다. 카드의 문장을 복사하지 말고 담당 절에서 의미와 상충·한계·판단 근거를 설명한다.

   `report/staging/<session-id>/report.md` 작성. 제목은 #, 절은 지정된 11개 ##만 허용(부제는 일반 문장). **산문만 작성: 표, 코드블록, forward SMILES, 이미지 링크/placeholder, 수동 캡션 금지.** 자동 사실 카드·표의 값과 그림을 반복 전사하지 말고 의미, 근거, 상충점, 한계를 설명한다. 필요한 핵심 수치의 인용 및 출처 표기는 가능하다. [report-rules.md](references/report-rules.md)의 모든 절을 검토한 후 저장한다. 한국어 학술문체, A4 20mm, 11pt, 그림 포함 최대 20쪽. 권장 15–18쪽이나 내용 없는 늘리기 금지.
4. **공식 조립 → 실제 전달 파일 검증 (둘 다 필수):**

```sh
python scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md
python scripts/finalize_report.py verify-preview --docx report/staging/<session-id>/previews/<render-id>/review-copy.docx
```

**반환된 실제 docx_path를 두 번째 명령에 사용한다.** 종료 코드 0 및 `delivery_audit.json`의 `PASS_DELIVERY_ASSETS_ONLY`(데이터 표 14개·그림 10개·source_fact_cards_verified=true·전달 DOCX SHA 일치)가 없으면 DOCX/PDF를 결과물로 제공하지 않는다. 직접 작성한 Word/Python/Node 변환, 이미지 개별 다운로드, placeholder 및 기존 파일로 우회 금지. 작성 준비 실패·터미널 부재 시 명령·오류만 보고하고 본문을 만들지 않는다. 준비 통과 후 렌더 실패가 해결되지 않은 때만 원인과 작성된 MD를 반환한다. MD는 중간 파일이다. 코드는 원본에서 자동 표·SMILES·서지·그림을 삽입한 실제 DOCX를 우선 생성·검사하고, Word/LibreOffice로 동일 DOCX의 PDF를 생성·검사한다. 렌더 전에 산문 오류를 검사한다. `author_prose_check.json` 실패 시 행 번호별 오류를 한꺼번에 수정한다. 결과의 `preview_content.json` 및 `preview_proof.json` 확인. 사실 카드별 해석 과제와 `analysis_review_findings`를 실제 해당 절과 대조한다. 자동 사실의 정확성과 별개로 해석 누락·모순·문헌 인용을 검토한다. 학술 검토 지적은 의미를 대조하고 실제 오류만 모아 한 차례 수정한다(숫자·키워드 반복 추가 금지). 원본/해시/시스템 오류는 본문 수정으로 숨기지 않는다. 두 번째 실패에는 MD와 진단을 반환한다. 결과의 상태에 따라 **실제 파일을 전달하고 종료**한다. `LAYOUT_CHECKED_PREVIEW_NOT_FINAL`이면 DOCX와 PDF 모두, `DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED`이면 검사된 DOCX만 전달하고 PDF 미생성 사유 및 실제 페이지 수 미검증을 알린다. 이 상태는 정상적인 환경 제한 대응이며 MD만 주거나 변환을 반복하지 않는다. 렌더러가 그림·표 배치를 먼저 압축하고 원문·원본 그림 보존을 검증한다. 실제 20쪽 초과·근거/그림 검사 실패는 승인하지 않는다. 일반 요청에서 review/session JSON 수작업, 자체 변환, 공식 게시 금지.

최종 제출 승인과 검토용 파일을 구분한다. 사람이 실제 파일의 과학적 의미·시각적 품질을 확인해야 한다. 공식 게시를 별도 요청받고 실증빙이 있는 경우만 final-review의 승인 경로를 사용한다. 교수의 Solar Pro 4 조건은 제출 안내이지 코드의 모델 강제 조건이 아니다.
