# AiZynthFinder Celecoxib 경로 비교 및 대표 경로

## 원본 실행 자료

로컬 설치 확인 때 생성된 원본 tree를 재사용했다. 원본은 verification/aizynth/celecoxib_local_search.json이며, 프로젝트 실행 폴더에 바이트 그대로 복사하고 SHA-256을 기록했다. 대상 InChIKey는 RDKit에서 RZEKVGVHFLEQIL-UHFFFAOYSA-N으로 확인되어 입력과 일치한다. 설정은 기존 ONNX USPTO/Ringbreaker expansion, USPTO filter, ZINC HDF5 stock이다. 원본 tree 5개 모두 목표 구조가 같고 모든 최종 precursor leaf에 in_stock=true가 기록되어 있다. 원본 run의 정확한 argv/stdout은 보존 자료에서 찾지 못했으므로 새로 만들어 적지 않았다. Colab 원본 산출물은 프로젝트 작업공간에서 찾지 못해 대조 불가로 기록한다.

## 경로 간 비교

- AIz-R01: 4-methylphenyl-trifluoro-1,3-diketone + 4-sulfamidophenylhydrazine → celecoxib. 1 step, 2 leaves, 둘 다 stock. selected paper의 pyrazole cyclocondensation 단계와 일치한다.
- AIz-R02: R01의 diketone을 enol tautomer로 적은 같은 disconnection. 두 diketone의 분자식은 C11H9F3O2이며 RDKit canonical tautomer가 같다. 독립된 경로로 중복 계산하지 않는다.
- AIz-R03: 4-methylacetophenone + ethyl trifluoroacetate + hydrazine을 1개 template에서 바로 Celecoxib로 연결한다. selected paper는 diketone Claisen 형성과 hydrazine cyclocondensation을 별도 두 단계로 수행하므로, R03은 여러 화학 변환을 압축하거나 telescope한 표기일 가능성이 있다. 원본 출력만으로 실제 one-pot 가능성을 확정하지 않는다.
- AIz-R04/R05: pyrazole N-arylation disconnection을 각각 p-fluoro/p-bromobenzenesulfonamide로 나타낸다. stock에는 있으나 selected literature baseline에서 조건·선택성 근거를 확인하지 못했으므로 대표 경로로 선정하지 않았다.

모든 route state score는 0.9976287로 동일하지만 이는 검색 상태 점수이지 반응 성공확률이 아니다. template classification은 Unrecognized로 기록되어 있어 template 자체의 반응 분류 성능 증거도 아니다.

## 대표 경로와 문헌 확장 구분

대표 route ID는 AIz-R01-LITEXP이다. AIzynthFinder가 직접 예측한 부분은 S02 하나이며, diketone이 stock leaf였기 때문에 실제 공급 가능한 시작물질부터의 실험 계획을 위해 논문 문헌의 Claisen S01을 별도로 앞에 붙였다. S01을 AI 예측으로 표시하지 않는다.

문헌 S01: 4-methylacetophenone + ethyl trifluoroacetate, sodium ethoxide in situ, absolute ethanol, room temperature/25 °C, 3 h; 저자 보고 isolated 100%.
문헌에 대응하는 AI S02: diketone + 4-sulfamidophenylhydrazine hydrochloride, absolute ethanol, 80 °C, 17 h, 0.08 M; base unspecified; 저자 보고 isolated 90%.
원문은 batch route 총수율도 90%라고 결론에 보고한다. 본 분석에서는 개별 단계 결과를 다시 곱해 새로운 총수율을 만들지 않는다. 보고 수율은 문헌값이며, 모델 예측 또는 재현 보장이 아니다.

원본 AI 반응 구조와 literature-expanded 반응의 연결은 route_reactions.json에 저장했다. 두 단계 reaction SMILES는 RDKit 구조·원자식 balance 및 target InChIKey를 검사했다.
