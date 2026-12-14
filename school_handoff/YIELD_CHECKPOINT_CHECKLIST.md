# 교수님 제공 수율 체크포인트 확인표

노트북에서 실행한 rxn_yields 결과 `0.0080288853` (S01), `0.0067261667` (S02)는 USPTO milligram random-train split 표준화 출력이다. 일치하는 train split과 평균/표본 표준편차를 확보하지 못해 역표준화하지 않았다. 두 값은 % 또는 수율 fraction이 아니며, 현재 인정 AI 수율은 모두 null이다. DRFP 2048-bit는 특징 표현이고, 로컬 XGBoost는 Buchwald–Hartwig 전용이라 두 대상 반응에는 OOD다. 같은 실패 조사나 다운로드를 반복하지 않는다.

## 체크포인트 식별

- [ ] 강의에서 받은 정확한 모델/체크포인트 이름과 학교 제공 경로
- [ ] 해당 체크포인트의 소스 저장소 URL, 버전/commit, 교수님 제공일
- [ ] 체크포인트 파일 목록과 SHA-256
- [ ] 실행 코드와 입력 schema, 정방향 reaction SMILES 예제
- [ ] 학습 반응 분류와 화학 범위: S01 Claisen condensation, S02 pyrazole cyclocondensation 각각 판정
- [ ] 필요한 조건 필드(촉매, 리간드, 염기, 시약, 용매, 온도, 농도)가 실제 입력으로 확인됨
- [ ] 모델이 예측하는 수율 종류(화학적 assay, isolated, patent reported 등)와 출력 단위
- [ ] 학습 label 전처리: %→fraction 변환, clipping/log 변환, standardization 순서
- [ ] 정확한 train/validation/test split 파일·seed·샘플 수
- [ ] 해당 checkpoint를 학습시킨 train split에서만 계산한 scaler 평균 및 표준편차와 `ddof`/표본 표준편차 여부
- [ ] 공식 추론 코드의 inverse transform 위치와 예제 출력 단위가 일치함
- [ ] split/test 분리 및 metric(R², MAE 등), validation 성능, 적용 영역 확인
- [ ] 알려진 in-domain 소규모 예제에서 모델 원본 출력과 역변환을 대조
- [ ] Celecoxib 단계별 반응 분류가 실제 학습 범위에 들어가는지 문서 근거를 보존

## 적용 모델 분기

| 체크포인트 종류 | 반드시 확인할 범위 | Celecoxib 경로 사용 판정 |
|---|---|---|
| Yield-BERT / USPTO | USPTO milligram 학습 subset, 정확한 random split 및 scaler, 출력 정규화 | split/scaler가 동일하고 검증된 전처리가 확인되어도 Claisen/pyrazole 도메인 적합성은 별도 판정. 알 수 없으면 `unknown`, AI 수율 null |
| Buchwald–Hartwig | C–N coupling 데이터·조건 및 모델 schema | 두 단계에 그대로 적용하지 말고 OOD. 숫자가 나와도 유효 수율 아님 |
| Suzuki–Miyaura | Suzuki coupling 데이터·조건 및 schema | 두 단계에 그대로 적용하지 말고 OOD |
| DRFP 회귀기 | DRFP 설정(2048-bit 및 옵션), 훈련 데이터 반응 범위, 학습된 회귀 가중치, target 척도와 metric | 지문만으로 수율 예측 아님. 대상 class를 포함하는 공개 검증 모델이 없으면 null |
| 기타 교수님 모델 | 실제 저장소/버전, train domain, units, scaler, 평가, 실행 입력/출력 | 근거가 모두 확인된 해당 단계만 채택 |

## 결과 기록 필수 항목

각 단계별로 모델 식별자, 체크포인트 SHA-256, input reaction SMILES, 실제 사용 조건, 원본 raw 출력, 종료 코드/로그, 실행시간, 원본 출력 단위, 적용 가능성 사유, 역변환 계산식 및 출처를 기록한다. 문헌 isolated yield 100% (S01), 90% (S02)는 AI 결과와 별도 표에 둔다. 적용 불가/미실행은 0%가 아니며 `null`과 명확한 상태를 유지한다.
