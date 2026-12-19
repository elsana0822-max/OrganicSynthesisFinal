---
name: synthesis-report
description: 기존 실험 근거를 읽고 실제 10개 그림이 삽입된 유기합성 학술 보고서를 작성·검사한다.
---

# AI 신약 유기합성 보고서 작성

**이 Skill은 실행 지시다. 요약하거나 계획만 답하지 말고 다음 순서대로 실제 파일을 만든다.** 현재 선택된 AI가 학술 본문을 작성하고 저장소 코드가 그림 삽입·DOCX 조립·렌더링·기계 검사를 담당한다. 모든 모델에 동일한 절차가 적용된다.

## 1. 준비
GitHub main의 동일 revision으로 작업한다. 터미널에 저장소가 없으면 clone하고 루트에서 명령을 실행한다. 다른 복제본·과거 보고서·archive와 혼용하지 않는다.

```sh
python scripts/current_report_handoff.py ensure
```

이 명령은 current를 검증하고 지침만 바뀐 경우 기존 원본/그림이 그대로인지 확인한 뒤 준비 자료만 자동 갱신한다. 이는 로컬 오프라인 작업이며 새 실험·새 모델 호출·ZIP·GitHub push·전체 테스트는 불필요하다. 다른 무결성 오류나 실행 실패가 계속되면 중단한다.

## 2. 필수 읽기 — 역할 분리
활성 자료는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` 하나다.

| 자료 | 사용 목적 |
|---|---|
| [report-rules.md](references/report-rules.md) | 11개 절별 필수 산출물·과제 요구사항 |
| [celecoxib-evidence.md](references/celecoxib-evidence.md) | 구조·기작·화학종·수치·출처와 이전 오류 판정 |
| [models.md](references/models.md) | 실제 모델의 역할·입출력·한계 |
| [result-contract.md](references/result-contract.md) | 원본 데이터 상태·출처 해석 |
| current/report_facts.md | 실제 실험 수치와 원본 연결 |
| current/report_outline.md | 정확한 절 제목·순서 |
| current/required_figures.json | 실제 그림 10개, 캡션·배치 |
| [final-review.md](references/final-review.md) | 초안 대조·완료 조건 |

**위 파일 전부를 실제로 읽고 적용한 뒤 작성한다.** report_facts.json은 필요한 객체만 조회한다. 수치·인용 충돌만 해당 원본에서 해결하며 번들 전체·이미지 base64·원본 로그를 프롬프트나 셸 명령에 넣지 않는다.

## 3. 학술 본문 작성 및 검수
`report/staging/<session-id>/report.md`에 새 Markdown을 작성한다. outline의 11개 제목과 순서를 그대로 사용한다. report-rules의 각 행은 읽기 목록이 아니라 실제 본문·표의 합격 조건이다. 근거 수치/구조, 해석, 한계를 함께 설명한다. 두 forward SMILES, R01–R05 비교, 두 단계의 모델별 top3, MOPAC 6종/7전하, EPI 5종, DRFP 검증, 구조 분석 누락 금지. final-review 기준을 각 실제 절과 대조하고 오류만 수정한다.
본문은 한국어 학술 문체, 11pt, A4 사방 20mm, 그림 포함 권장 15–18쪽/최대 20쪽. 글자 수를 맞추려고 필수 결과를 삭제하지 않는다. 그림 링크·placeholder·수동 캡션·이미지 크기 지정·별도 변환 코드를 **작성하지 않는다.** 실제 그림은 코드가 자동 삽입한다.

## 4. 공식 조립 및 전달
**모든 보고서 작성·변환·재생성 요청(최종 보고서 작성 포함)은 먼저 아래 명령으로 실제 DOCX/PDF를 생성한다.** 이때 `review.json`, `session_record.json`, 세션 증거 파일을 생성·수정하거나 SHA-256을 직접 옮겨 적지 않는다. <session-id>는 자신이 만든 세션 폴더명으로 치환한다.

```sh
python scripts/finalize_report.py preview-draft --draft report/staging/<session-id>/report.md
```

종료 0, 자동 내용·수치 검사, 실제 그림 10개·물리 크기·11pt·실제 렌더 페이지 ≤20 확인 후 결과의 DOCX/PDF 경로를 전달한다. 이 단계는 **검토용이며 과학·제출 승인이 아니다.** 본문 또는 분량 오류는 모아 한 번 수정·재렌더링한다. 시스템/원본/권한 오류는 본문 압축이나 자체 변환으로 우회하지 않는다. 두 번째 실패 시 MD와 진단만 전달한다.

사용자가 별도로 `report/final/` 공식 게시를 요청하고 실제 검수 증거가 확보된 경우에만 final-review의 승인 절차를 따른다. 일반 보고서 작성 요청에서는 실행하지 않는다. 실제 작성 모델 및 증빙을 기록하되 확인되지 않은 값·사람 승인·검수 PASS를 만들지 않는다. 교수의 Solar Pro 4 요구는 제출 조건이며 프로그램 실행이나 비교 모델의 품질 승인 조건이 아니다.

새 대상 실험 요청은 기존 Celecoxib와 분리하고 models.md, result-contract.md 및 docs/MODEL_CONNECTIONS.md를 따른다. 기존 실험 및 격리된 실행 파일은 건드리지 않는다.
