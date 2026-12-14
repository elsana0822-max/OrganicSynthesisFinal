# 수율 체크포인트 확인 목록 (학교 실습)

- [ ] 강의에서 사용한 모델 이름과 upstream URL
- [ ] 모델 종류: Buchwald–Hartwig / Suzuki–Miyaura / USPTO 또는 기타 실제 표기
- [ ] 학습 데이터와 반응·기질·조건 범위 문서
- [ ] 체크포인트 디렉터리, 실제 SHA-256, 파일 크기
- [ ] 입력 스키마: reaction SMILES, conditions 포함 여부, atom mapping 요구 여부
- [ ] 출력 원척도 (표준화값, 0–1, 또는 percent)와 역변환 mean/std 또는 단위
- [ ] Python, torch/transformers/SimpleTransformers, RDKit, XGBoost 버전
- [ ] CPU/GPU와 실행 명령, 원본 로그·예제 입력/출력
- [ ] Celecoxib 단계 반응군·기질·조건의 적용 범위 검토

Buchwald–Hartwig 또는 Suzuki 전용 모델의 raw 출력은 pyrazole cyclocondensation/Claisen 반응에 유효한 수율로 사용할 수 없습니다. 표준화 출력에 % 기호를 임의로 붙이지 마십시오.
