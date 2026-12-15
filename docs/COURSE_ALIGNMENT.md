# 강의 자료와 기말 과제의 반영 내역

확인일: 2026-12-05. 사용자가 제공한 과제 안내와 강의 PDF의 텍스트를 대조했다. 쪽수는 PDF 안의 페이지 번호다. 강의 PDF 원본과 예시 결과는 공개 저장소에 복사하지 않았다.

## 강의에서 확인한 기준

| 자료·쪽 | 확인한 내용 | 이 프로젝트의 반영 |
|---|---|---|
| `w13_수율과_반응조건_코딩에이전트_활용_실습용 (1).pdf`, 2–7쪽 | 단계별 반응 → 조건 → 수율; ASKCOS JSON/Parrot TXT; 온도·슬롯·점수 정의 | `model_io.py`, `MODEL_CONNECTIONS.md`, 원본 보존 |
| 같은 자료, 8쪽 | 조건 후보 성분끼리 반응할 수 있음 | 화학적 적합성과 모델 순위를 분리해 검토 |
| 같은 자료, 10–12쪽 | 수업 수율 체크포인트의 Buchwald–Hartwig 범위; 범위 밖 숫자는 수율로 사용 불가 | 실제 단계와 체크포인트 비교, 미적용 수율 null |
| 같은 자료, 13–16쪽 | 각 단계 top 3 조건, 수율 범위 먼저 검토, 원본/요약 분리, Skill에 입출력·실행·주의·저장소 | I/O 도구, 결과계약, Skill, 소스 manifest |
| 같은 자료, 17–21쪽 | 물성·양자·3D·하네스 비교는 추가점수 | MOPAC 결과와 EPI Suite 추정은 부분 확보; Discovery Studio는 전체 CPK 구조 이미지 확보까지, 하네스는 CLI 확인만 수행. 계산/동일 모델 비교가 없는 범위는 분명히 표시 |
| `03_합성경로_탐색과_해석_개선_v7.pdf`, 39–40·46–48쪽 | 프로프라놀롤 구조 변화와 경로 해석, 근거를 단 보고서 문단 | 그림·단계 ID·조건·수율/미산출 사유 연결 |
| 같은 자료, 50–52쪽 | 탐색 score, 최대 깊이, 전체 반응 수의 구별 | score를 성공률·수율로 변환하지 않고 분기 유지 |
| 같은 자료, 54–56쪽 | replay/실제 API, 실패 보존, SynthEx 내부 Solar와 보고서 작성 Solar 구분 | 실제 실행·원본·하네스·작성 모델 별도 기록 |
| `02_반응과_전자이동_개선_v2.pdf`, 34–39쪽 | 시약·촉매·용매와 구조 변화 연결 | 모델의 역할 슬롯과 화학적 해석 구분 |
| 같은 자료, 65·79–80쪽 | Pd C–N 반응의 정체; 새 결합·전자 이동·형식전하·조건 역할 | 근거 있는 단계 해석; 미계산 기작은 해석으로 표시 |

강의의 단순화된 예시나 가정 수율을 실제 실험값으로 채택하지 않는다. 온도·끓는점 비교는 용매 조성·압력·용해도 등을 고려해야 하며, 고체라는 이유만으로 용액 반응이 불가능하다고 결론 내리지 않는다.

## 기말 과제 요구와 진행 기준

- **정보 다양성 30점:** 경로, 조건, 수율을 모두 검토한다. 실패·미적용에는 원인을 연결한다.
- **가독성 30점:** 실제 구조 그림과 단계별 조건·수율 표를 같은 ID로 연결한다.
- **재현성 20점:** Skill, 대상, 소스/체크포인트, 설정, 원본, 작성 세션을 보존한다. 본문은 Solar Pro 4가 작성한다.
- **추가점수 20점:** MOPAC 및 EPI Suite 물성 추정 근거가 있고 Discovery Studio CPK view와 Pi/Feynman CLI 설치 상태를 확인했다. 동일 모델 하네스 비교와 Discovery Studio 계산·접근성 분석은 미수행이다.
- 제출은 **GitHub와 최대 20쪽 DOCX/PDF**다. 사용자 확정 서식은 본문 11pt이다.
- 실패는 그대로 보고한다. `not_run`을 실행 실패로 바꾸어 완료 처리하지 않는다.
- 문체 수정은 Skill 프롬프트 수정과 Solar 재생성으로 한다. 문체 때문에 화학 결과를 다시 계산하지 않는다.

## 프로프라놀롤 예시에서 가져온 것

결과를 소개하는 **방식**을 적용했다. 경로와 단계별 구조 변화를 보여 주고, 해당 단계의 조건 후보와 수율 적용 가능성을 붙이며, 설명에 원본 근거를 연결한다. 프로프라놀롤의 경로·조건·수율·추가 계산값은 세레콕시브 결과에 사용하지 않는다.

세레콕시브 문헌 비교표도 AI 예측과 별도로 보존한다. 실제 경로와 같다고 미리 가정하지 않는다.

2026-12-15 재대조: W13 17–21쪽의 가산점 분석은 물성-반응온도 비교, O–H pKa 기반 염기 검토, 반응 중심 접근 방향/거리 분석, 동일 Skill 하네스 비교이다. 기존 결과는 부분 수행이며 전체 가산점 충족으로 표시하지 않는다.

## Experiment08 update (2026-12-15 UTC)

Three more EPI MPBPWIN estimates were obtained for ethyl trifluoroacetate, the beta-diketone and neutral hydrazine free base, and compared with existing ASKCOS and literature batch temperatures. The comparison is a pure-component estimate, not proof of mixture phase or reaction performance. Discovery Studio CPK figures remain the Experiment06 output; Experiment08 adds an RDKit atom-map illustration but no new DS reaction-center analysis. The same-model OpenCode/Pi/Feynman comparison is still not run because provider, cost and quota were not verified. AI yield remains null. These findings add useful physical-property context but do not complete all optional-analysis criteria.


## Experiment07 status against the rubric

The experiment adds partial EPI physical-property context, MOPAC acid/base applicability review, and RDKit reaction-center accessibility descriptors. It does not add new accepted AI yield estimates or same-model harness comparison. At Experiment07 one new MPBPWIN analyte was verified; the remaining three were subsequently calculated in Experiment08. Figures and evidence are tied to input structures/step IDs and recorded in a hash manifest. Final reporting must retain these limits and keep the DOCX body at 11 pt and within 20 pages (about 15 pages is the target).

최종 우선순위: 기본 배점 80점 우선, Experiment08 이후 가산점 실험 종료. DS 후속 재시도는 SDF 로딩 후 검은 graphics viewport로 실패했으며 신규 DS 분석은 없다.
