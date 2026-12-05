# 모델 출처와 학교 실행 준비

이 문서는 도구별 역할과 기록 지침이다. 학교의 설치 버전·가중치·실행 가능 여부를 확인한 기록은 아직 없다. 수업에서 준비한 환경을 우선 사용한다.

## 공통 기록

`templates/school_inventory.csv`에 환경, Python/패키지 버전, Git 커밋, 체크포인트 출처·SHA256, 학습 범위, 실행 명령을 기록한다. 명령과 입력/원본/변환 코드를 함께 보관한다. 소스만 있고 가중치가 없으면 “실행 가능”이라고 쓰지 않는다. 새 학습 전에 공개/수업 체크포인트를 확인한다.

## AiZynthFinder — 경로

- 코드: https://github.com/MolecularAI/aizynthfinder
- 문서: https://molecularai.github.io/aizynthfinder/cli.html
- 설정: https://molecularai.github.io/aizynthfinder/configuration.html
- 입력: 목표 SMILES, stock, expansion policy, 선택적 filter policy.
- 실행: `scripts/run_aizynth.py`가 학교의 `aizynthcli`를 호출한다. 실제 설정·가중치 경로를 지정한다. 자동 다운로드는 없다.
- 출력: tree JSON, stdout/stderr, 설정·메타데이터, 정리된 경로/단계.
- 한계: 탐색 예산·stock·템플릿에 의존한다. stock으로 해결된 경로가 실제 실험 가능한 최적 경로라는 뜻은 아니다. 탐색 score는 수율이 아니다.

공식 README는 Python 3.10–3.12와 stock/policy 파일을 안내한다(2026-12-05 확인). 다른 버전이 설치되어 있으면 실제 버전을 기록하고 해당 버전의 문서/출력에 맞춰 검증한다.

## SynthEx — 추가 경로/추론 비교

- 수업 지정 코드: https://github.com/schwallergroup/synthex/tree/submission
- 실행: 학교 설치의 README와 진입점을 확인한다. 브랜치 접근·내부 모델·외부 도구/API도 기록한다.
- 출력: 추론/도구 로그와 실제 경로가 있으면 원본을 저장한다. 계획 문장만 나온 것과 구조를 포함한 경로를 구분한다.
- 한계: 문헌 경로를 입력한 재검토는 독립 탐색과 다르다. 내부 LLM과 최종 보고서 작성용 Solar Pro 4를 별도로 기록한다.

이 준비 단계에서 `submission`의 실행 연결은 미확인이다. 조회 실패만으로 모델이 삭제되었거나 실행 불가능하다고 단정하지 않는다.

## ASKCOS context recommender — 조건

- 코드: https://gitlab.com/mlpds_mit/askcosv2/context_recommender
- 입력: 각 단계의 반응 정보. 실제 학교 버전의 입력 스키마를 확인한다.
- 실행: 설치된 함수/API/스크립트와 체크포인트를 확인하여 호출하고 요청·응답·변환 코드를 저장한다.
- 출력: 상위 조건 후보, 시약·용매·온도와 score 등 실제 반환 항목.
- 해석: 온도가 K인지 °C인지 확인한다. K이면 원래 값과 °C = K − 273.15 변환을 함께 남긴다. 양(amount)의 단위·시약 역할이 없으면 추측하지 않는다. score를 성공 확률로 표시하지 않는다.

## Parrot — 조건 비교

- 코드: https://github.com/wangxr0526/Parrot
- 입력: 설치된 `inference.py`/설정이 요구하는 반응 SMILES와 사전학습 모델.
- 실행: 기존 Parrot 환경을 별도로 사용한다. 누락 파일의 다운로드·설치는 학교에서만 진행한다.
- 출력: catalyst/solvent/reagent 슬롯별 후보와 점수 등 반환 필드. top 3을 보존한다.
- 해석: 온도나 시간을 출력하지 않는 체크포인트의 빈칸을 문헌값으로 채워 모델 출력처럼 쓰지 않는다. ASKCOS와 점수 척도가 같다고 가정하지 않는다.

## Yield-BERT / rxn_yields — 수율

- 코드: https://github.com/rxn4chemistry/rxn_yields
- 데이터: https://rxn4chemistry.github.io/rxn_yields/data/
- 입력: 체크포인트 학습 방식에 맞춘 반응 SMILES·조건. 학습 시 포함한 시약·촉매 정보를 빠뜨리지 않는다.
- 실행 전: 학습 반응/데이터, 정규화·역변환 방식을 확인한다.
- 출력: 실제 수치와 적용 가능성. `value_percent`는 0–100의 수율일 때만 기록한다.
- 한계: 저장소가 여러 데이터셋을 다룬다고 개별 체크포인트가 모든 유기 반응에 적용되지는 않는다. 수업의 Buchwald–Hartwig 전용 모델을 다른 반응에 입력했다고 신뢰 가능한 수율이 되는 것은 아니다.

## DRFP + 회귀 — 수율

- 코드: https://github.com/reymond-group/drfp
- DRFP는 반응 SMILES를 지문으로 바꾸는 표현 도구이다. 수율에는 **별도의 학습된 회귀 모델**과 학습 데이터가 필요하다.
- 입력: 학습과 같은 SMILES 정리·지문 길이·반경 등 인코더 설정.
- 실행 전: 회귀 체크포인트, 학습 범위, 라이브러리 버전, 출력 단위 확인.
- 한계: 지문 계산 성공은 적용 범위에 들어온다는 뜻이 아니다. pickle은 수업/공식 출처를 확인한다. 학습 데이터가 다르면 Yield-BERT와 같은 조건의 성능 비교로 쓰지 않는다.

## Solar Pro 4 — 본문 작성

- 공식 문서: https://console.upstage.ai/docs/getting-started
- 공식 base URL: `https://api.upstage.ai/v1`, 요청 모델: `solar-pro-4`.
- `scripts/solar_report.py`는 Skill·보고서 규칙·결과를 보내고 응답 모델과 원문을 보존한다. 실제 호출 전까지 연결은 미확인이다.
- 학교 게이트웨이의 별칭은 공식 ID와 다를 수 있다. 실제 모델을 확인하고 변환 규칙을 기록한 뒤 어댑터를 수정한다. 다른 모델로 자동 대체하지 않는다.

## 세레콕시브 수율 검토

문헌의 한 경로에는 Claisen 축합과 고리화 축합이 포함된다([DOI](https://doi.org/10.1039/D0RE00346H)). 이를 실제 AI 출력으로 가정하지 않는다. 실제 반환된 경로의 각 반응을 기준으로 모델을 검토한다. 학습 범위 밖이면 숫자 대신 이유를 보고한다. 이것은 수율 검토 결과이며 약물을 다시 고를 자동 사유가 아니다.
