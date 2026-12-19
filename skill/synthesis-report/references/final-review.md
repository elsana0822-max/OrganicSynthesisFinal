# 최종 대조 및 전달 기준

## 본문 검수 — 실제 초안의 절·표 확인
report-rules.md의 11개 행마다 충족 여부를 기록한다. 아래는 이전 초안의 반복 오류에 관한 필수 확인이다. 단순 키워드 출현, 실패 설명, 원본 경로 나열로는 충족으로 간주하지 않는다.

| 확인 | 실패 판정 |
|---|---|
| 경로·기작 | R01–05 각각의 실제 전구체/절단/선정 근거, S01/S02 SMILES 2개, pyrazole 연결성 N1/N2/C3/C5 누락·오류 |
| 조건 | ASKCOS/Parrot 각 단계 top3 총 12개 중 누락, 다른 rank의 화학종·score·K/°C/amt 전사, 역할/당량 창작 |
| 수율 | raw 2개, null AI step/total, DRFP 공식 split 결함/내부 분할/699행/성능·baseline/95·14/유사도 누락, 문헌 전체 90%/20h 혼동 |
| 전자구조 | ΔHf/HOMO/LUMO/gap/GNORM 6종 초기·후속(염화수소 E02 재사용), 7개 전하/ID/시도, 산성도·염기 논의 누락 |
| 물성 | 5종 MP/BP, Celecoxib log Kow/용해도/log S/증기압 누락, 순물질과 용액·자유염기와 염산염 혼동 |
| 시각화 | DS 3종 실제 공간 관찰, RDKit atom index/거리 정의·두 방향/107° 근사·한계 누락, 거리 해석 반전 |
| 통합·서지 | S01/S02 각각의 상충 근거 및 판단 없음, 모델/학습 데이터·문헌 출처 오기, SynthEx 오류 및 harness 비교 미실행 은폐 |

실제 과학적 의미를 검토하고 새 근거를 창작하지 않는다. 눈으로 그림의 축·범례·분자 형태와 실제 캡션을 대조한다. 본문 및 표에서 중복된 오기가 있으면 모두 고친다. 원본상 미수행과 작성 중 누락은 다르다. 원본에 있는 필수 정보가 빠지면 FAIL. 내용이 완전하다면 15쪽 미만이어도 분량만으로 불합격은 아니다.

## 조립과 검토
정확한 Markdown 제목을 기준으로 코드가 그림을 삽입한다. 공식 preview-draft는 기존 내용·수치 자동 검사도 실행한다. 실패하면 preview_content.json의 전체 지적을 확인하고 해당 문단/표만 수정한다. 반환한 동일 DOCX/PDF를 확인한다. 실제 페이지 전부의 잘림, 글자 가독성, 표·캡션 및 그림 크기, 목차/공백을 확인한다. Word 미사용 시 Word 페이지 수는 미확인으로 명시한다. 20쪽 초과라면 중복·배치를 먼저 고치고 필수 결과를 삭제하지 않는다. Preview는 내용 검수와 사람 승인을 통과한 최종본이 아니다.

## 공식 최종 게시 (report/final/ 게시를 별도로 요청하고 실제 증빙을 확보한 경우에만)

일반 보고서 작성·변환·재생성에서는 이 절을 실행하지 않는다. preview-draft에는 review.json, session_record.json, 세션 증거 파일이 필요하지 않다.
current의 author_review.template.json과 session_record.template.json을 staging에 review.json, session_record.json으로 복사해 실제 작성 세션 기록/의미 검토만 작성한다. 관찰하지 않은 provider/model/reasoning 등은 unverified, 실제 읽기·쓰기 증빙과 사람 판단은 별도 기록한다. 기계적 해시·발췌·근거 연결은 코드가 계산한다. 검증된 기록의 해시를 문자 단위로 직접 전사하거나 추정하지 않는다. 실제 증빙이 없으면 공식 게시를 중단하고 검토용 파일을 유지한다. 완료한 것처럼 가장하지 않는다.

```sh
python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md
```

공식 gate 성공 시 해당 render의 DOCX/PDF와 render_proof.json을 보존한다. 사람이 전 페이지를 확인한 후 visual_review.template.json의 실제 승인 조건 및 해시를 visual_review.json에 기록하고 다음 명령을 실행한다.

```sh
python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>
```

공식 승인 기준은 변경되지 않았다. 실패 또는 미검증은 통과가 아니며 직접 report/final에 쓰지 않는다. 검토용 preview와 공식 승인본을 혼동하지 않는다. 검수 실패 시 진단을 읽어 해당 문단만 한 차례 수정한다. 시스템 오류·세션 증빙 미확보는 본문 오류가 아니므로 반복 변환하거나 허위 증빙을 만들지 않는다.
