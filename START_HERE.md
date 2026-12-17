# Celecoxib 프로젝트 시작 안내

이 저장소는 Experiment01–08 결과와 재현 가능한 Skill을 바탕으로 Solar Pro 4 보고서를 작성하고, 내용·페이지 검수를 통과한 출력만 공식본으로 승인한다. 이번 환경 정비에서는 화학 실험이나 모델 호출, 최종 보고서 작성은 하지 않았다.

## 보고서 작성 진입점

1. 저장소 루트에서 `python scripts/finalize_report.py verify-current`를 실행한다. 실패하면 이전 자료로 대체하지 않고 중단한다.
2. `skill/synthesis-report/SKILL.md` 및 references 전체를 읽는다. 단일 활성 준비 자료는 `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`이고 고정 요청문은 `prompts/REPORT_IN_OPEN_CODE.md`다.
3. Solar Pro 4가 작성한 초안과 작성 세션·내용 검수 기록을 `report/staging/<session-id>/`에 둔다.
4. 공식 산출은 `python scripts/finalize_report.py finalize --draft ... --review ... --session-record ...`를 통해서만 가능하다. 검수 성공 후 DOCX/PDF와 SHA-256 manifest가 `report/final/<release-id>/`에 게시된다.

이 절차는 현재 bundle/Skill/원본 해시, 내용 게이트, 실제 Word 또는 LibreOffice 페이지 렌더, A4·20 mm·11 pt, 표와 그림, 출력 해시를 확인한다. 미검증, 실패, 20쪽 초과, 렌더러 부재 시 공식 최종 파일을 생성하지 않는다. 과거 handoff는 `archive/historical_handoffs/`에 보존되며 활성 자료로 선택하지 않는다.

## 실험 결과 상태

- 대표 경로 `AIz-R01-LITEXP`는 AiZynthFinder 탐색 단계와 문헌 근거 Claisen 단계를 결합한 hybrid 경로다.
- ASKCOS와 Parrot 조건은 모델별 원본 후보로 구분한다. Parrot 온도는 미제공이다.
- 신뢰 가능한 AI 수율은 확보되지 않아 null로 유지하며 문헌 분리수율과 구분한다.
- MOPAC GNORM 기준 미달, SynthEx 실패 및 추가 Discovery Studio GUI 실패 기록을 그대로 보존한다.
- Experiment01–08 모델 재추론이나 화학 실험은 반복하지 않는다.

## 주요 자료

| 경로 | 내용 |
|---|---|
| `skill/synthesis-report/` | 작성 절차와 검수 규칙 |
| `runs/celecoxib-20261214-experiment01-askcos-local/` | 원본 실험, 분석, 그림 및 bundle |
| `archive/historical_handoffs/` | 과거 handoff와 이전 current 세대의 무결성 보존 자료 |
| `scripts/` | 준비·검증·변환·공식 출력 스크립트 |

현재 보고서 준비와 렌더 검증은 저장소 루트 기준 상대경로를 사용한다. 최종 조건은 한국어 DOCX, 본문 11 pt, A4 사방 20 mm, 전체 최대 20쪽이다.
