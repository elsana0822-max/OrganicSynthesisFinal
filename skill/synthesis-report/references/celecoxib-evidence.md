# Celecoxib 보고서 근거 및 검토 메모

FDA 승인서는 직접 확인한 외부 근거이다. 나머지는 기존 실험 기록 및 초안 검토에서 추출한 탐색적 검토 메모이며, 최종 수치는 해당 원본을 우선한다. 아래 내용은 보고서 본문 초안이 아니며 다른 대상에 적용하지 않는다.

- FDA 원 승인서: 1998-12-31, NDA 20-998, Celebrex (celecoxib). 출처: FDA CDER Approval Package, https://www.accessdata.fda.gov/drugsatfda_docs/nda/98/20998AP_appltr.pdf (표지 및 승인서, 2026-12-17 확인). 승인 연도와 출시 연도를 구분한다.
- S01은 케톤 α-H 제거→enolate→에스터 carbonyl 친핵성 공격→사면체 중간체→ethoxide 이탈→β-dicarbonyl 탈양성자화 및 후처리이다. 문헌의 1.4당량 sodium ethoxide를 단순 염기 촉매로 부르지 않는다. S02 비대칭 diketone의 위치이성질체 가능성과 CF3 전자효과, 두 질소의 차이를 정성적으로 논의하되 위치선택성을 계산으로 입증했다고 쓰지 않는다.
- 합성 경로 절에 검증된 단계별 forward SMILES로 RDKit 2D 반응식을 생성하여 실제 삽입한다. S01 출발물질→diketone, S02 diketone+hydrazine hydrochloride→Celecoxib가 모두 보여야 한다. 원자 강조 그림이나 3D CPK로 대체 금지. 염산염 표기는 원본과 일치시킨다. R01–R05 원본 tree에서 실제 구조/변환 및 배제 이유를 확인하고 모르는 내용은 추정하지 않는다.
- 조건 top3 모두 유지하고 단계별 우선 검토 후보와 이유를 명시한다. S01 ASKCOS 3순위 및 Parrot 3순위는 각각 산·염기 중화 우려 감소 및 enolate 형성 가능성 관점에서 검토하되 저온·용매·수분 한계를 함께 논의한다. S02 양 모델 1순위의 ethanol 일치와 온도/산 조건 한계를 비교한다. 최적 조건이나 실험 성공으로 단정하지 않는다.
- Experiment05 공식 split의 동일 행 문제와 별도 내부 holdout을 분리한다. 데이터셋 이름/버전, 원본 36564행, train 유효 11955행, 9564/2391 분할, seed42, 수율 범위 필터, MAE19.99/RMSE23.83 %p/R²0.078 및 baseline20.95/24.83/−0.001을 원본에서 검산한다. 반응군 95/14, 최대 유사도 0.274/0.386의 정의와 적용 한계 및 AI 수율 null을 유지한다. 기존 DRFP 성능 및 domain 그림을 활용한다.
- MOPAC은 Experiment02 초기값과 Experiment03 후속 최저 GNORM을 물질별로 비교한다. 원본 확인 기준 Celecoxib 0.59832, 4-methylacetophenone 0.24989, ethyl trifluoroacetate 0.41486, diketone 0.50798, hydrazine 1.34845, HCl 1.80826이다. 초기값만 제시하지 않는다. HCl은 재시도 개선으로 표시하지 않는다. 생성열/궤도/전하/GNORM은 동일 실행의 값만 묶는다. SCF 수렴과 GNORM≤0.1 미달을 구분한다.
- EPI log S는 log10(S/(1 mol/L))로 무차원이다. 4.341 mg/L→−4.944 검산. 내부 DB 참고값은 추정값과 구분하고 4-methylacetophenone MP 7.85°C 대 DB 28°C 차이를 논의한다. 저온 후보의 용해·혼합·물질전달 가능성, ester 휘발 가능성을 순물질 추정값의 한계 내에서 설명한다. Celecoxib BP 추정값은 열분해 없는 가열 가능성을 뜻하지 않는다. 자유 염기와 염산염 구분 유지.
- 실제 ASKCOS 온도 그림은 점과 수평 기준선인지 원본을 보고 캡션을 작성한다. DS 세 CPK 그림은 단일 conformer의 aryl/CF3/sulfonamide, 두 carbonyl, 두 질소 주변 구조를 정성적으로 설명한다. DS 계산으로 과장하지 않는다. RDKit carbonyl 접근만 Bürgi–Dunitz 107°이고 α-C 및 hydrazine N은 결합 벡터합 반대 방향 근사이다. 2.5Å probe aryl C5 1.781/3.297Å, CF3 C8 2.666/2.666Å를 원본과 대조하고 방향별 기하학적 차이를 설명하되 반응 속도·위치선택성을 단정하지 않는다.
- 문헌 DOI 10.1039/D0RE00346H의 제목/저널/권/페이지/조건을 원문 대조한다. FDA, SynthEx, DRFP 방법론 및 실제 데이터셋, 모델 원논문을 확인 가능한 범위에서 인용한다. 공식 벤치마크와 자체 평가를 구분하며 확인되지 않은 성능·서지를 만들지 않는다.
