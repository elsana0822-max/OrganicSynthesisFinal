---
name: synthesis-report
description: Celecoxib 실험 근거에 기반한 한국어 유기합성 기말 보고서 DOCX 및 가능한 PDF를 직접 생성·검증한다. 상세 사용자 프롬프트는 필요하지 않다.
---

# AI 신약 유기합성 보고서

**실행 순서: prepare → report.md 산문 저장 → build → 정상 delivery_files 또는 분량 초과 전용 review_files만 첨부. 모델의 작성 대상은 MD 하나이며 DOCX/PDF를 직접 만들지 않는다.**

## 0. 시작 — 실제 도구 실행

**GitHub 링크와 보고서 작성 요청을 받으면 다음 행동은 아래 명령의 터미널 도구 호출이다.** 웹 열람은 시작 지침 확인용이다. 채팅에 명령·목차·본문을 출력하거나 사용자에게 실행을 맡기지 않는다. 작성 방식·준비 완료를 되묻지 않는다.

```sh
python -c "import pathlib,tempfile,subprocess; p=pathlib.Path(tempfile.mkdtemp(prefix='OrganicSynthesisFinal-',dir=pathlib.Path.cwd())); subprocess.run(['git','clone','--config','core.autocrlf=false','--branch','main','https://github.com/elsana0822-max/OrganicSynthesisFinal.git',str(p)],check=True); print('CHECKOUT_DIR='+str(p))"
```

이번 세션의 실제 clone 성공과 CHECKOUT_DIR만 사용한다. 그 루트의 AGENTS.md와 이 SKILL.md를 로컬에서 다시 읽고 같은 루트에서 모든 작업을 실행한다. Python 3.10+와 필요한 보고서 패키지만 확인한다. 누락 시 같은 Python에서 `python -m pip install -r requirements-report.txt` 실행(설치 제한 시 venv). Word/LibreOffice 미설치는 DOCX 생성 차단 사유가 아니다. 새 실험, API, ZIP, push, 전체 테스트 불필요.

| 단계 | 실행 및 통과 조건 |
|---|---|
| 1. 준비 | `python scripts/report_pipeline.py prepare` 종료 0 + READY_TO_AUTHOR_NOT_FINAL_REPORT + 이번 실행의 run_source.json |
| 2. 작성 | 지정 경로에 이번 모델이 새 report.md 저장 |
| 3. 조립·검증 | `python scripts/report_pipeline.py build` 종료 0 + PASS_DELIVERY_ASSETS_ONLY 또는 OVER_LIMIT_REVIEW_ONLY |
| 4. 전달 | 정상 delivery_files 또는 분량 초과 전용 review_files에 지정된 파일만 전달 |

실패하면 실제 명령·종료 코드·오류를 확인하고 원인만 해결한다. 같은 오류 재시도 실패 시 중단한다. **준비 완료 전 본문을 작성하지 않는다.** 이미 웹 기반 작성·임의 변환을 시작했다면 중단하고 위 clone 단계로 복귀한다. 구버전·기존 보고서·웹 기반 DOCX·placeholder 사용 금지. python-docx/Pandoc 등 자체 DOCX/PDF 생성, 표 이미지화, 그림 재생성·일괄 축소 금지. 터미널 부재 또는 준비 실패 시 실제 장애만 보고한다.

## 1. 준비

```sh
python scripts/report_pipeline.py prepare
```

코드가 최신 HEAD, current 원본 해시 및 필수 표 14개·그림 10개·사실 카드 21개를 검사한다. 줄바꿈만 달라진 원본은 기존 SHA와 바이트 수가 정확히 일치할 때만 복원하며 그 외 불일치는 차단한다. `report/staging/authoring/run_source.json`이 없으면 아직 작성 단계가 아니다. 성공 시 추가 확인 없이 진행한다.

활성 근거는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` 하나다. 다음 파일을 실제로 읽고 필요한 원본 값을 확인한다.

| 파일 | 역할 |
|---|---|
| [report-rules.md](references/report-rules.md) | 절별 학술 해석 요구사항 |
| [celecoxib-evidence.md](references/celecoxib-evidence.md) | 화학 오류 방지와 근거 |
| [models.md](references/models.md) | 실제 모델과 한계 |
| [result-contract.md](references/result-contract.md) | 결과 상태 및 출처 |
| report/staging/authoring/authoring_cards.json | 21개 검증 사실 카드·해석 과제 |
| current/report_facts.md / report_facts.json | 검증값 요약·단계/모델/순위별 원본 연결 |
| current/report_outline.md | 정확한 11개 제목 |
| current/required_figures.json | 실제 그림·캡션 |
| [final-review.md](references/final-review.md) | 학술 검토·출력 기준 |

## 2. 본문 작성

준비가 지정한 **`report/staging/authoring/report.md`**에 새 학술 산문을 직접 저장한다. 채팅창에 본문을 출력하지 않는다. 이전 초안 재사용 금지. 카드별 의미·상충·한계·판단 근거를 담당 절에서 설명하고 카드 문장을 복사하지 않는다. 전체 사실 카드는 검증에 보존되며 표와 중복되는 수치만 조립 시 자동 정리한다.

제목은 #, 절은 지정된 11개 ##만 허용(부제는 일반 문장). **산문만 작성:** 표, 코드블록, forward SMILES, 이미지 링크/placeholder, 수동 캡션 금지. 조건 12개, 전하·GNORM·EPI·DRFP 수치는 자동 표가 제공한다. 산문에 전체 목록을 되풀이하지 말고 비교에 필요한 핵심값과 해석·근거·상충·한계만 쓴다. 필요한 핵심 수치의 인용 및 출처 표기는 가능하다. report-rules.md의 절별 기준 및 final-review.md의 오류·누락 목록을 대조한다. 후보의 화학종·역할·수치를 해당 단계/모델/순위 원본과 확인하고, 그림·표·문헌은 실제 해석 문장에 연결한 후 저장한다. 자동 근거·서지 반복을 제거하되 필수 해석은 보존한다. 이번 prepare의 required_figures.json 번호만 참조한다. 한국어 학술문체, A4 20mm, 11pt, 그림 포함 최대 20쪽. prepare의 budget_plan 절별 자수부터 배분한다. 산문 권장 13,500–14,500자(자동 근거 제외), 최종 목표 16–18쪽; 글자 수는 권고이며 실제 페이지 검사가 기준이다.

## 3. 공식 파일 조립·검증

본문 저장이 끝나면 설명이나 사용자 확인 없이 즉시 실행한다.

```sh
python scripts/report_pipeline.py build
```

build가 원본 표·SMILES·서지·그림을 조립하고 공식 레이아웃과 실제 DOCX/PDF를 검사한다. 진단(prose_budget.json, author_prose_check.json, preview_content.json)을 실제 산문과 대조하여 명백한 오류 및 중복만 수정한다. REVIEW는 삭제 명령이 아니며 필수 원리·학습 범위/label·화학 해석·상충/한계는 반드시 보존한다.
- REVISE_DUPLICATION_FIRST: 첫 렌더 전 큰 초과의 중복·오류를 한 번 점검한다. 중복이 없다면 그대로 build한다.
- REVISE_PAGE_LIMIT_ONCE: 공식 레이아웃 적용 후 실측 20쪽 초과 시 중복된 방법/종합/결론·수치 나열만 한 차례 정리하고 build한다. REVISE_PAGE_LIMIT_FINAL이면 남은 의미 중복·절별 배분만 한 차례 더 검토하고 build한다. 삭제할 불필요한 내용이 없으면 원문을 유지한다. 세 번째에도 분량만 초과하면 OVER_LIMIT_REVIEW_ONLY로 종료한다.
- 실제 20쪽 이내 검증 통과 시 추가 압축 금지. 모든 표·그림·11pt 유지. 다른 오류는 기존처럼 차단하고 실제 진단을 반환한다. 원본/해시/시스템 오류를 산문 수정으로 숨기지 않는다. [final-review.md](references/final-review.md)의 학술 검토를 적용한다.

## 4. 전달

**완료 조건은 이번 build의 PASS_DELIVERY_ASSETS_ONLY 및 실제 전달 DOCX의 SHA 일치(데이터 표 14개·그림 10개·사실 카드 21개 검증)이다.** 이번 build가 생성한 delivery_files.json의 절대경로 파일만 그대로 첨부한다. 정상화 이전 DOCX는 코드 내부 임시 파일로만 생성·폐기된다. 예외: 종료 0 + OVER_LIMIT_REVIEW_ONLY이면 over_limit_review_files.json의 OVER_LIMIT_NOT_FOR_SUBMISSION DOCX/PDF만 검토본으로 첨부하고 실제 렌더러별 쪽수·20쪽 초과·제출 불가를 명시한다. delivery_files는 비어 있으며 최종본이 아니다. 그 외 build 실패 또는 해당 목록 부재 시 DOCX/PDF 첨부 금지(별도 파일 생성 금지). PDF 가능 시 같이 제공한다. DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED이면 검증된 DOCX만 제공하고 PDF 미생성 사유와 페이지 미검증을 알린다. MD는 중간 파일이며 렌더 실패가 해결되지 않은 경우에만 원인과 함께 반환한다.

일반 요청에서 review/session JSON 수작업, 자체 변환, 공식 게시 금지. 실제 파일의 학술적 의미·시각적 품질은 별도 확인한다. 공식 게시를 별도로 요청받고 실증빙이 있는 경우만 final-review의 승인 경로를 사용한다. 교수의 Solar Pro 4 조건은 제출 안내이지 코드의 모델 강제 조건이 아니다.
