# 절별 학술 작성 계약

과제 배점: 정보 다양성 30, 가독성 30, Solar Pro 4 재현성 20, 추가 분석 20. 11개 제목 고정. 별도 표지·목차·초록·기술 부록 금지. 자동 데이터 표가 근거를 제시하므로 산문은 분석에 집중한다. 수치의 종류(문헌/예측/프로그램 추정/내부 DB/해석/미실행)를 명확히 구분한다.

| 절 | 모델이 반드시 작성할 학술 해석 |
|---|---|
| 선정 이유와 연구 질문 | Celecoxib 구조와 COX-2 배경, S01 4-MAP acetyl α-H, S02 비대칭 diketone의 고리화 위치선택성, 문헌 비교·수율 적용성의 연구 질문. |
| 모델과 연구 방법 | 각 모델 역할·입출력·실행 상태를 한 번씩. AiZynthFinder는 목표→stock 전구체 MCTS/template policy(역합성). SynthEx 실패와 불완전 화학, 설치와 실행 차이. OpenCode 및 Pi CLI 실제 버전 확인, Feynman version 확인/help 시간 초과, 동일 모델 harness 비교 미실행. |
| 합성 경로와 반응 메커니즘 | R01–R05 자동 비교 결과의 선택 이유: R02 tautomer, R03은 4-MAP(acetophenone 자체 아님)·ETFA·4-sulfamidophenylhydrazine(자유 염기)을 묶은 압축 경로, R04/R05 동일 pyrazole 전구체·aryl F/Br N–aryl 대안. R01은 S02 AI 절단 및 stock diketone 종결; S01은 별도 문헌 확장. Claisen α-H(ETFA CF3에는 없음), enolate 공격/아실치환/반응 중 생성물 탈양성자화·염기 소비(후처리와 구분). S02 고리화·탈수와 N2→C3, N1→C5 연결 의미; 연결성으로 실제 반응 순서·선택성이 입증된 것은 아니다. |
| S01 조건 및 물성 검토 | 자동 후보의 score·role·온도 해석, ASKCOS rank3 MTBE/NaOMe 대 Parrot rank3 THF/NaH 비교, NaOMe의 강염기/친핵체 성격·Cl 포함 후보의 산 중화·NaH 수분 민감성·용매 적합성(3순위 Cl 없음; Parrot 온도 미제공이므로 ASKCOS 저온 물성을 적용하지 않음), 문헌 화학량론적 염기와 분리수율. 4-MAP 순물질 저온 고체 예상, ETFA 액체 범위/휘발성; 용액·혼합상 단정 금지. ASKCOS amt 단위 불명, 저온 수치는 ASKCOS만 해당(Parrot 온도 없음). 문헌 대비 두 후보별 우선 검토 이유와 한계, AI 수율 미채택을 연결(최적 확정 아님). |
| S02 조건 및 물성 검토 | 에탄올 일치와 온도 격차, ASKCOS rank2 ethanol+ethyl acetate([ClH]는 모든 후보 REACTANT; Parrot rank2 ethanol+Cl과 구분), rank3 water(O=H₂O, O₂/O₃와 구분)는 축합수로 평형에 영향; ethyl acetate는 UNKNOWN 후보이며 문헌에서는 분리 용매(축합 생성물 아님), Cl/[ClH]와 chloride 구분, hydrochloride/free base 구분. carbonyl 산 활성화 대 hydrazine 양성자화에 따른 친핵성 감소, diketone 순물질 MP 아래 후보, 80°C에서 MP 초과는 순물질 상태만 시사하며 용액·용해를 입증하지 않음. 문헌 염산염의 ethanol 저용해성으로 0.08 M 선택, 위치선택성에 관한 문헌 관찰 및 분리 개선의 의미. EPI log Kow·용해도·logS·증기압의 물리화학적 의미(수용해도/분배성, 실측 아님) 및 내부 DB와 추정의 차이. ethanol rank1 우선 검토 이유와 온도·염형 한계, AI 수율 미채택 연결. |
| 수율 모델 성능과 적용 범위 | Yield-BERT USPTO milligram random split, scaler 부재·적용 영역 미확인(null만으로 OOD 확정 금지)·S02 실제 입력 HCl 없음(문헌과 구별), AI 단계/총 수율 null≠0. BH(Buchwald–Hartwig C–N coupling) XGBoost와 DRFP fingerprint/RF 구분. 공식 split 중복 누출과 별개인 yield=CalculatedYield/TextMinedYield 산술평균·특허 추출 불확실성, 범위 밖 label 699행(반복 포함) 제외와 유효 train pool·내부 holdout·baseline 대비 성능·fingerprint 설정·coarse screen 및 유사도 해석, 두 그래프 실제 축/범례. 문헌 90%/20h는 논문 자체 요약. |
| MOPAC 전자구조 분석 | E02/E03 선택값 및 HCl 재시도 GNORM 악화(1.80826→2.15326)로 E02 유지, 6종 SCF/정상 종료 확인과 GNORM 목표 실패 구분. 반응 중심 전하의 질적 해석(중성 ketone 전하/부호로 enolate 평형을 지지하지 않음), PM6/COSMO(E02 ε=78.4, 실제 반응 용매와 다름) 한계(조성이 다른 분자의 생성열로 안정성 순위 단정 금지), 기록된 동일 용매 산성도 근거로 염기 선택·enolate 평형·생성물 탈양성자화를 설명(서로 다른 용매 pKa 직접 비교 금지, O–H 방식 C–H/N–H 적용 금지). 반응 장벽이나 선택성 입증 아님. |
| 구조 시각화와 반응 중심 접근성 | DS 세 구조 화면의 실제 표시 모드 및 공간 관찰을 짧게 제시(Celecoxib 치환기/두 carbonyl/두 N); 이번 viewer 실행 범위 및 black viewport retry 실패(도구 자체 기능 일반화 금지). 그림 번호는 이번 prepare manifest의 ID·캡션 확인. RDKit 0-based와 MOPAC 1-based 구분, conformer 선택·probe 범위·107° 모델과 N/alpha-C 방향 근사, S01 4-MAP α-C/ETFA carbonyl 및 S02 aryl/CF3 두 방향과 N0 말단/N1 aryl-bound 접근성 비교(중앙값과 최소값 구분). 작은 최근접 거리=차폐 가능성, 반응 속도·선택성 증거 아님. |
| 종합 논의 | S01/S02 별도 단락: 조건·문헌·전자/산성도·물성·기하를 연결하여 후보별 우선 검토 이유 도출. S02 aryl-side 전하 우세와 방향별 차폐/CF3 양방향 중앙값·N 접근성 및 문헌 연결성을 비교. 상충·불확실성·다음 검증. 최적 조건 단정 금지. |
| 결론 | 연구 질문에 답하고 hybrid route, AI 수율 미채택, 문헌 기준, 실험/모델 한계 정리. |
| 참고문헌 | SR2021·Reich–Bordwell·MOPAC pKa·UCR Claisen·SynthEx 저장소 자동 서지 중복 금지. 실제 EPI 실행 v4.10과 EPA 배포 v4.11 구분. models.md의 확인된 원논문·RDKit/MOPAC 방법론·dataset 출처/revision 및 license 불확실성·EPI, FDA 승인 및 PubChem CID 2662 출처를 개별 간결 서지와 해당 본문 인용으로 연결(불명 서지 추정 금지). |

## 자동 삽입 계약 — 모델은 만들지 않는다
`scripts/report_evidence_tables.py`가 원본 기반 R01–05·forward SMILES·연결성, 문헌 레시피, 조건 12개, EPI 5종 및 추가 물성, Yield-BERT/DRFP 감사·성능·설정, MOPAC 6종 E02/E03·7개 전하, RDKit 2.5 Å probe, SR2021 서지를 조립한다. 기존 renderer가 manifest 그림 10개를 삽입한다. 자동 표의 상세 숫자나 그림을 산문으로 반복하지 않는다. 조건의 구조와 UNKNOWN 역할을 구분하고 ASKCOS role을 용매/염기/시약으로 확정하지 않는다. 숫자 인용이 필요한 해석만 근거에 맞춰 쓴다. 본문의 후보별 이름/역할/수치에는 해당 step·model·rank 원본을 사용한다(Cl/[ClH]=HCl, CO=methanol, CCOCC=diethyl ether; 명칭을 추측하지 않음). 표 참조는 실제 절·표 제목(번호 없음), 그림은 manifest 번호. 자동 표 외의 산성도, 실험 한계와 참고문헌 등은 생략하지 않는다. 실제 화학종 해석은 celecoxib-evidence.md를 따른다.

## 분량 및 산문의 역할
- 준비된 자동 사실 카드와 표에는 정확한 수치·설정·구조·실패 상태·핵심 서지가 이미 들어간다. 산문에는 의사결정에 필요한 최소 수치만 인용하고 해석을 새로 쓴다. 전체 21개 카드는 검증용으로 유지하고 표가 이미 보장하는 중복 수치는 자동 표시에서만 줄인다. 산문은 표/카드의 단순 재나열 대신 비교와 학문적 판단을 담당한다.
- 산문 권장 13,500–14,500자(제목·자동 근거 제외, 수동 참고문헌 포함). 19쪽 검토본 약 15,175자, 22쪽 초과본 약 19,172자 기준의 여유 목표이며 강제 하한/상한이 아니다. 절별 권장 자수: 800/1400/1400/1200/1350/1600/1350/1450/1300/650/1000(11개 절 순서). 내용상 필요에 따라 배분한다.
- 경로 비교는 합성 경로 절, 조건·물성은 S01/S02, 계산 결과와 방법은 각 분석 절에 집중한다. 종합 논의는 근거 간 상충·후속 검증 판단만, 결론은 연구 질문 답만 남긴다. 방법 절의 Pi/Feynman·SynthEx 중복, 표/카드의 수치·GNORM·전하·probe 반복, 결론의 재나열부터 제거한다. 실제 20쪽 이하가 기준이며 필수 해석·그림·표·11pt는 유지한다.
- 작성 전과 전달 전 final-review.md의 실제 오류·누락 대조를 수행한다. 숫자/키워드 추가·삭제로 검사를 피하지 말고 실제 문장 의미를 수정한다. S01의 예: 문헌은 sodium 1.4당량을 투입하여 in situ 생성된 NaOEt를 화학량론적 염기로 사용했다(단순 촉매량 투입이 아님). 정상적인 부정 표현을 지우지 않는다. 중복 REVIEW는 고유 해석이 없을 때만 정리한다. 지시형 문장·자동 삽입 안내를 제출 문서에 남기지 않는다.
