# 학술 검토 및 전달

## 모델의 검토
report-rules.md의 11개 절 요구사항을 실제 산문에 대조한다. 자동 표 수치 전사는 하지 않는다. 문헌/AI/추정/DB/미실행 구분, 정확한 화학종과 반응 연결, 근거에 맞는 단계별 해석, 결론의 과장 여부를 검토한다. 그림의 실제 축·범례·분자 형태를 확인하고 산문에 근거가 있는 해석을 쓴다. 실패/미실행을 숨기지 않는다.

### 이번 검토본 재발 방지 (실제 산문 대조)
- Celecoxib은 1,3,5-삼치환 pyrazole이며 두 aryl기와 C3-CF₃를 구별한다. 작은 probe 최근접 거리는 차폐가 클 가능성이지 차폐가 적다는 뜻이 아니다. 순물질 MP 초과는 용액 반응 또는 용해의 증거가 아니다. 문헌 sodium 금속을 ethanol에 투입해 NaOEt를 생성한 것이며 sodium 자체를 생성한 것이 아니다. Parrot의 Transformer 및 비지도 학습 용어를 정확히 사용한다. EPI log Kow·낮은 수용해도·낮은 증기압은 분배·분리 고려사항 및 낮은 휘발성에 연결하되 실제 분리 성능을 단정하지 않는다.
- 합성: MCTS 목표→stock, 경쟁적 S01 enolate 위치선택 전제 금지, R03 4-MAP 자체·ETFA·4-sulfamidophenylhydrazine, R04/R05 동일 pyrazole, 생성물 탈양성자화는 염기성 반응 중(후처리 단계 아님). S01 Cl 포함 1/2순위와 rank3(Cl 없음), NaOMe 강염기·친핵체, Parrot 온도 미제공 및 ASKCOS UNKNOWN 역할을 구분. S02 ASKCOS rank2 ethyl acetate와 Parrot rank2 Cl 구분, 순물질 MP를 용해도 증거로 쓰지 않음. 본문 화학종·온도·점수·명시적 amt/role은 원본 step/model/rank와 대조한다. S02 ethyl acetate는 문헌 분리 용매이며 축합 생성물 아님.
- 해석: S01/S02 후보별 우선 검토 이유, 문헌 염산염 위치선택성·0.08 M 선정 및 ethyl acetate 분리 개선을 구별, Yield-BERT 실제 입력/학습 영역 차이, DRFP label/필터·MOPAC HCl 재시도 악화 후 E02 유지·수렴/용매 한계, 중성 전하≠enolate 평형, R04/R05 공통 전구체, EPI 버전/물성 해석을 확인한다.
- 그림: 이번 prepare의 required_figures.json에서 ID별 실제 캡션 번호 확인(현행 1 경로, 2/3 온도, 4/5 DRFP, 6–8 DS, 9 매핑, 10 방향). 이전 manifest 번호 복사 금지. DS 세 구조의 실제 표시 모드와 관찰을 쓰고 지시문·추가 계산 주장 금지. probe와 비결합 중원자 거리로 N 자체의 위치를 해석하지 않으며, 1.5/2/2.5/3/4 Å 중복 금지. 각 그림을 실제 해석에 연결(4/5 DRFP, 6–10 구조); 표는 절·제목으로 참조. 짧은 최근접 거리는 차폐 가능성. S01/S02 각각 조건·전자/산성도·물성·접근성·문헌을 비교해 우선 검토와 한계를 설명한다.
- 참고문헌: 자동 삽입 5건과 같은 논문·저장소·문서 재기재 금지. models.md의 정확한 원논문 제목(Parrot, ETKDGv3, PM6 포함)/방법론/데이터셋을 개별 서지와 본문 인용으로 연결한다. FDA 주소는 celecoxib-evidence.md 그대로 확인. 자동 삽입 안내(“자동 표에 보존된다”)·'별도 단락으로 종합한다'·'쓰지 않는다/서술한다' 같은 작성 지시를 실제 결과·판단으로 대체한다.
- 분량: 이미 표·사실 카드가 제공한 수치/설정/실패 서술을 자동 근거에 맡긴다. 산문 권장 13,500–14,500자. prepare budget_plan 활용, build가 작성된 산문의 절별 예산·중복 위치·보호 주제를 prose_budget.json에 기록(명백한 본문 오류도 함께 제공). 완전히 같은 사실 카드 문장이 소속 절 산문에 있을 때만 자동 재삽입을 생략하며, 원본 카드 전체와 제출 문서의 실제 문자 검증은 그대로 유지한다. 유사 표현은 자동 삭제하지 않는다. 큰 초과(15,500자 초과)인 초기 초안은 정확한 반복 검출 유무와 무관하게 렌더링 전 한 차례 중복을 검토한다. 절 간 주제 일치 진단은 의미 중복 후보이지 삭제 명령이 아니다. 동일 근거의 반복 설명만 담당 절에 통합하고, 새로운 해석이나 상충은 보존한다. 실제 오류도 같은 수정에서 해결하고, 실제 19–20쪽 통과본은 재축소하지 않는다. Yield-BERT milligram 범위, DRFP label 산술평균·특허 추출·0–100% 필터, 모델 원리 및 논증은 삭제 금지. 반복 경로 개관, 조건 수치, 계산 설명, 결론의 재나열을 통합한다. 산문의 근거표 재나열·종합·결론 반복만 줄이고, 전체 사실 카드 21개, 필수 해석, 11pt/그림 10개/표 14개 및 실제 20쪽 기준을 보존한다.

- 최신 검토 재발 방지: R01 aldehyde 오류, S02 MP 후보보다 높음/문헌보다 낮음, aryl-side 방향 비대칭≠전체 개방성, ethanol UNKNOWN 및 Cl/[ClH] 동일 그래프. S02 축합·고리화·탈수, Parrot Transformer/Yield-BERT SMILES 회귀 원리, EPI 증기압·BP/분배·실행 버전, 정확한 방법 서지와 원문 URL을 담당 절에서 보존한다.

## 코드의 검토
일반 보고서는 `python scripts/report_pipeline.py build` 한 명령이 아래 두 기존 검사를 연속 실행한다. preview-draft는 원본으로부터 표·SMILES·핵심 서지·그림을 조립한다. 전달 전 verify-preview는 실제 동일 DOCX/PDF의 해시와 데이터 표 14개·실제 그림 10개를 검사하며 delivery_audit.json의 PASS_DELIVERY_ASSETS_ONLY가 필수다. 이번 build의 delivery_files.json에 적힌 실제 파일만 그대로 전달한다. 오직 페이지 초과만 남고 기존 내용·그림·표·해시·PDF 검증을 통과한 세 번째 시도는 OVER_LIMIT_REVIEW_ONLY로 구분되며 over_limit_review_files.json에 기록된 OVER_LIMIT_NOT_FOR_SUBMISSION DOCX/PDF만 검토용으로 전달한다. 실제 렌더러별 쪽수와 제출 불가를 명시하며 정상 전달 목록/공식 게시를 생성하지 않는다. 표 이미지화·그림 9cm 일괄 축소·별도 DOCX/PDF 변환은 금지한다. author_prose_check.json은 해시 검증된 통합 원본과 실제 ASKCOS JSON/Parrot CSV의 순위별 필드를 재대조하고 명시적 본문 이름·수치·역할을 검사한 행별 진단(전수 학술 검증 아님), automatic_evidence.json은 조립 근거, preview_content.json은 실제 DOCX와 원본의 대조 및 학술 검토 주제, preview_proof.json은 렌더 출력의 증거다. 기계적 검사와 학술 검토 주제는 다르다. 산성도와 염기, 단계별 조건·전자구조·접근성의 연결은 실제 논증을 읽고 검토한다. 학술 주제 안내는 실제 산문이 의미상 충족하는지 판단한다. 자동 검사 통과가 화학적 진실이나 사람 검수 승인을 의미하지 않는다.
수치 표/그림 오류는 코드·원본 오류로 구분하고 모델이 수동 재작성하지 않는다. 산문 오류만 한 차례 수정한다. 정상적인 화학적 부정문에서 검사 회피 목적으로 단어를 제거하지 않고, 실제 의미와 진단을 대조한다. PDF 변환기가 없거나 변환할 수 없는 경우 `DOCX_ONLY_PREVIEW_PAGES_UNVERIFIED` 상태의 정규화·검사된 DOCX를 전달한다. MD는 중간 파일이며 DOCX를 대체하지 않는다. PDF가 생성·검증되면 동일 DOCX와 함께 전달한다. 페이지 수를 추정하지 않으며 PDF 미생성 사유와 실제 페이지 미검증을 알린다. 반환 DOCX/PDF의 전 페이지를 가능한 환경에서 열어 잘림·가독성·그림·캡션을 검토한다. Word 미사용 시 Word 페이지 수는 미확인이다. 렌더러의 자동 그림·표 배치 최적화를 먼저 적용한다. 20쪽 초과 시 지시문/자동 표·카드 중복→종합·결론 재나열→모델 설명 중복 순으로 최대 두 차례 수정하며 필수 내용·표·그림은 제거하지 않는다. 정상화 전 assembled.docx는 코드 내부 임시 파일로만 생성·폐기한다. 페이지 초과 전용 검토본 예외 이외의 실패 시 MD 및 진단만 반환하며 DOCX/PDF는 전달하지 않는다.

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

