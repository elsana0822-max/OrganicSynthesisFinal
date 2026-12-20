# Experiment07 추가 분석 결과

## 범위와 상태

대상 Celecoxib, 대표 경로 AIz-R01-LITEXP. 기존 Experiment01–06 자료와 추론은 재실행하지 않았다. EPI Suite MPBPWIN 한 구조 실행, 기존 MOPAC 해석, RDKit conformer 접근성 분석, 하네스 비교 준비를 수행했다. Solar Pro 4 호출이나 최종 보고서는 만들지 않았다.

## EPI Suite: MP/BP와 반응 온도

관찰한 EPI GUI는 v4.10, MPBPWIN은 v1.43이다. 4-methylacetophenone(CAS 122-00-9)의 MPBPWIN 추정 MP는 7.85 °C(Joback 6.90 °C, Gold–Ogle 8.79 °C의 평균), 추정 BP는 209.72 °C(Adapted Stein–Brown)다. 출력 상단의 실험 데이터베이스 구조 일치 MP 28 °C 및 BP 226 °C는 프로그램 내 참고값이며, 이 분석에서 별도 문헌 측정값으로 검증하지 않았다. 입력과 원본 출력은 raw/episuite에 보존했다. 아래 화면은 해당 물질의 실제 결과창 캡처다.

![4-methylacetophenone MPBPWIN 결과창](raw/episuite/mpbp_4_methylacetophenone_result_screen.png)

Ethyl trifluoroacetate, diketone 중간체와 4-sulfamidophenylhydrazine은 계산 완료 전 결과 확인 모달이 메인 폼을 비활성화해 미산출이다. 세레콕시브의 MP/BP 등 기존 EPI 값과 물 용해도 4.341 mg/L at 25 °C는 Experiment06을 재사용했다.

ASKCOS S01 온도 −2.418, −3.176, −5.033 °C는 4-methylacetophenone의 MPBPWIN 추정 MP 및 별도 EPI DB MP 참고값보다 낮다. 순물질이라면 고체일 가능성을 시사하지만, 용매·농도·혼합물·용해도를 반영하지 않아 반응성이나 수율을 단정할 수 없다. S02의 ASKCOS top 3는 25.489–28.660 °C이나 diketone과 hydrazine 물성은 미산출이다. Celecoxib의 MP 추정은 생성물 정보이지 S02 출발물질의 상 상태가 아니다. Parrot은 온도를 제공하지 않는다. 상세 CSV는 epi_temperature_property_comparison.csv, 그림은 figures/epi_s01_temperature_mp_comparison.png. EPI는 screening estimate이며 측정값이 존재할 때 측정값이 우선이다 ([EPA guide](https://www.epa.gov/sites/default/files/2015-05/documents/05.pdf)).

## MOPAC 적용 범위와 염기 적합성

기존 Experiment02 PM6/COSMO/water 출력을 재사용했다. 6개 계산은 SCF 수렴 및 정상 종료했으나 GNORM 0.1은 모두 미달했으므로 좌표를 완전 최적화로 부르지 않는다. 생성열, HOMO/LUMO 및 전하는 반응 장벽이나 수율로 해석하지 않는다.

공식 [MOPAC pKa 문서](https://openmopac.net/Manual/pka.html)의 pKa 방법은 산성 수소가 O에 붙은 경우만 기술한다. S01 C–H와 S02 N–H는 계산하지 않았다. DMSO 산성도 편람에는 p-methylacetophenone pKa 25.2와 methanol 29.0이 제시되어 있어 같은 용매의 비교값으로 methoxide의 α-탈양성자화 가능성을 정성적으로 검토할 수 있다 ([Reich–Bordwell compilation](https://medchem.unistra.fr/fileadmin/upload/DUN/umr7200/SOMP/Documents/pka-compilation-reich-bordwell.pdf)). 자료에서 확인되지 않은 H₂ pKa는 사용하지 않는다. NaH의 강염기성·수소 발생은 일반 반응성에 관한 해석이며 이 값으로 수치화하지 않는다. DMSO 값을 MTBE/MeOH 또는 THF 반응계에 직접 대입하지 않는다. S01의 실제 산성 C–H는 4-methylacetophenone의 α 탄소에 있고, ethyl trifluoroacetate의 CF3 탄소에는 α-H가 없다. Ethyl ester에는 통상 ethoxide가 ester 알콕시기와 대응하며 methoxide에서는 교환 가능성을 점검한다 ([Claisen mechanism reference](https://chemistry.ucr.edu/sites/default/files/2019-10/Chapter18.pdf#page=30)). HCl과 알콕사이드/NaH가 함께 있으면 중화될 수 있으나 모델의 Cl 토큰 역할은 확정되지 않았다.

S02에서는 적은 산이 carbonyl을 활성화할 수 있는 반면 과량 산은 hydrazine을 양성자화해 친핵성을 낮출 수 있다. 이는 일반 화학 해석이지 MOPAC의 기작 예측이 아니다. 관련 기존 계산 수치와 파일 해시는 mopac_review/existing_reactant_mopac_values.json에 보존했다.

## 반응 중심 3D 접근성

기존 3D SDF에서 인덱스를 확인하고 ETKDGv3 seed 20261216으로 각 구조 최대 40 conformer를 생성, MMFF 최소화 후 최소 에너지 +5 kcal/mol 안의 최대 12개를 분석했다. Carbonyl 공격 방향은 C=O에 107°를 이루는 두 Bürgi–Dunitz 면내 방향, alpha-C/N은 결합 벡터합 반대 방향의 기하 프록시로 두었다. 1.5–4.0 Å 접근 지점마다 반응 원자 및 직접 결합 원자를 제외한 최근접 비결합 중원자 거리와 2 Å 이내 중원자 수를 계산했다.

Diketone의 2.5 Å 접근 지점에서 aryl carbonyl C(index 5)의 양 방향 clearance 중앙값은 1.781 Å 및 3.297 Å, CF3-side carbonyl C(index 8)는 각 방향 2.666 Å였다. 방향과 conformer에 따른 차이가 있으므로 구조적 비교 근거로만 제시한다. 분자 간 encounter complex, 전자 효과, 용매, tautomer 및 전이상태를 모델링하지 않아 위치선택성·속도·수율 결론이 아니다. Discovery Studio는 이 계산을 수행하지 않았다. 원자 인덱스 그림, 대표 RDKit 3D 접근 벡터 도식, 실행 코드와 요약/원본 CSV는 accessibility와 figures에 저장했다.

![RDKit 기반 반응 중심 접근 벡터 도식](figures/reaction_center_approach_vectors_3d.png)

## 하네스 비교 및 수율

공통 입력 과제와 평가 기준을 harnesses에 준비했으나 OpenCode/Pi/Feynman의 동일 provider와 모델 권한, 비용 및 한도를 검증하지 못해 모델 호출을 하지 않았다. 하네스 자체 비교 결과는 미확보 상태다. Yield-BERT의 대응 scaler/split 부재와 DRFP 실험 모델의 제한된 데이터 적용성은 그대로이며 S01/S02 채택 AI 수율은 null이다. 문헌 수율은 별도로 표시한다.

## 실험 상태

- EPI MPBPWIN: 부분 완료 (4개 중 1개 구조 결과).
- MOPAC 해석: 기존 자료를 사용한 문헌·매뉴얼 검토 완료; 추가 pKa 계산 없음.
- RDKit 접근성: 정량 descriptors와 그림/CSV 생성 완료; 단순 기하 지표의 한계 명시.
- 하네스 비교: 실행 준비만 완료; 비용/권한 불확실로 미실행.
- 최종 보고서와 Solar Pro 4 호출: 미실행.
