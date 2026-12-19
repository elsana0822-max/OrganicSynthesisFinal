# 절별 학술 작성 계약

과제 배점: 정보 다양성 30, 가독성 30, Solar Pro 4 재현성 20, 추가 분석 20. 11개 제목 고정. 별도 표지·목차·초록·기술 부록 금지. 자동 데이터 표가 근거를 제시하므로 산문은 분석에 집중한다. 수치의 종류(문헌/예측/프로그램 추정/내부 DB/해석/미실행)를 명확히 구분한다.

| 절 | 모델이 반드시 작성할 학술 해석 |
|---|---|
| 선정 이유와 연구 질문 | Celecoxib 구조와 COX-2 배경, 두 반응 유형과 비대칭 diketone의 위치선택성, 문헌 비교·수율 적용성의 연구 질문. |
| 모델과 연구 방법 | 각 실제 모델 역할·입출력·실행 상태. SynthEx 실패와 불완전 화학, 설치와 실행 차이. OpenCode/Pi CLI 확인, Feynman 패키지만 확인/CLI timeout, 동일 모델 harness 비교 미실행. |
| 합성 경로와 반응 메커니즘 | R01–R05 자동 비교 결과의 선택 이유: R02 tautomer, R03 압축 경로, R04/R05 N–aryl 대안. R01 S01 문헌 확장/S02 AI 절단. Claisen α-H(ETFA CF3에는 없음), enolate 공격/아실치환/생성물 탈양성자화·염기 소비. S02 고리화·탈수와 N2→C3, N1→C5 연결 의미; 연결성으로 실제 반응 순서·선택성이 입증된 것은 아니다. |
| S01 조건 및 물성 검토 | 자동 후보의 score·role·온도 해석, rank3 MTBE/NaOMe 대 THF/NaH 비교, 산·염기/용매 적합성, 문헌 화학량론적 염기와 분리수율. 4-MAP 순물질 저온 고체 예상, ETFA 액체 범위/휘발성; 용액·혼합상 단정 금지. ASKCOS amt 단위 불명, Parrot 온도 없음. 문헌 조건과 AI 수율 미채택을 연결. |
| S02 조건 및 물성 검토 | 에탄올 일치와 온도 격차, rank3 water(O, O2 아님), Cl/[ClH]와 chloride 구분, hydrochloride/free base 구분. 산 활성화 대 hydrazine 양성자화, diketone 순물질 MP 아래 후보, 혼합상과 분리의 한계. EPI log Kow·용해도·logS·증기압 및 내부 DB와 추정의 차이. 문헌 조건과 AI 수율 미채택 연결. |
| 수율 모델 성능과 적용 범위 | 원출력 표준화(Yield-BERT scaler 없음), AI 단계/총 수율 null≠0. BH XGBoost과 DRFP fingerprint/RF 구분. 공식 split 중복 누출·범위 밖 label·내부 holdout·baseline 대비 성능·coarse screen 및 유사도 해석, 두 그래프 실제 축/범례. 문헌 90%/20h는 논문 자체 요약. |
| MOPAC 전자구조 분석 | E02/E03 선택값 및 HCl E02 유지, SCF/정상종료와 GNORM 목표 실패 구분. 반응 중심 전하의 질적 해석(중성 ketone은 enolate 아님), PM6/COSMO 한계, 기록된 산성도·염기 비교(용매별 pKa 직접 비교 금지, O–H 방식 C–H/N–H 적용 금지). 반응 장벽이나 선택성 입증 아님. |
| 구조 시각화와 반응 중심 접근성 | DS 세 실제 이미지 공간 관찰, viewer/black viewport retry 실패. RDKit 0-based와 MOPAC 1-based 구분, conformer 선택·probe 범위·107° 모델과 N/alpha-C 방향 근사, aryl/CF3 두 방향 차이. 작은 최근접 거리=차폐 가능성, 반응 속도·선택성 증거 아님. |
| 종합 논의 | S01/S02 별도 단락: 조건·문헌·전자/산성도·물성·기하 근거 연결, 후보 우선 판단과 반증·불확실성·다음 검증. 최적 조건 단정 금지. |
| 결론 | 연구 질문에 답하고 hybrid route, AI 수율 미채택, 문헌 기준, 실험/모델 한계 정리. |
| 참고문헌 | SR2021 핵심 서지는 자동 삽입된다. 모델 논문·저장소·dataset 및 license 불확실성·EPI·산성도 출처 중 실제 확인한 것만 서지 기재. |

## 자동 삽입 계약 — 모델은 만들지 않는다
`scripts/report_evidence_tables.py`가 원본 기반 R01–05·forward SMILES·연결성, 문헌 레시피, 조건 12개, EPI 5종 및 추가 물성, Yield-BERT/DRFP 감사·성능·설정, MOPAC 6종 E02/E03·7개 전하, RDKit 2.5 Å probe, SR2021 서지를 조립한다. 기존 renderer가 manifest 그림 10개를 삽입한다. 자동 표의 상세 숫자나 그림을 산문으로 반복하지 않는다. 숫자 인용이 필요한 해석만 근거에 맞춰 쓴다. 자동 표 외의 산성도, 실험 한계와 참고문헌 등은 생략하지 않는다. 실제 화학종 해석은 celecoxib-evidence.md를 따른다.
