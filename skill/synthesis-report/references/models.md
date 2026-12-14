# 모델 출처와 학교 실행 준비

이 문서는 도구별 역할과 기록 지침이다. setup status는 `docs/local_setup/model_status.csv`, 본실험 상태·출력은 해당 run의 `model_status.csv`와 `results.json`에서 확인한다. 기존 노트북 CPU 환경은 재사용하고 모델을 순차 실행한다. ASKCOS는 격리된 기존 WSL2 CPU 환경에서 실행할 수 있다. MOPAC은 설치·해시가 확인된 기존 CPU 실행 파일을 사용자가 요청한 경우에만 실행한다. EPI Suite와 Discovery Studio는 학교에서 기존 설치·접근 가능성을 확인한다.

## 공통 기록

`templates/school_inventory.csv`에 환경, Python/패키지 버전, Git 커밋, 체크포인트 출처·SHA256, 학습 범위, 실행 명령을 기록한다. 명령과 입력/원본/변환 코드를 함께 보관한다. 소스만 있고 가중치가 없으면 “실행 가능”이라고 쓰지 않는다. 새 학습 전에 공개/수업 체크포인트를 확인한다.

입출력 변환 코드의 지원 형식·구체적 명령은 저장소 루트의 `docs/MODEL_CONNECTIONS.md`, 확인한 upstream 커밋/파일 해시는 `config/model_sources.json`에 있다. 이 커밋을 실제 학교 설치 버전으로 복사하지 않는다. 학교에 있는 버전을 확인한 후 실제 호출·성능/한계를 기록한다.

## AiZynthFinder — 경로

- 코드: https://github.com/MolecularAI/aizynthfinder
- 문서: https://molecularai.github.io/aizynthfinder/cli.html
- 설정: https://molecularai.github.io/aizynthfinder/configuration.html
- 입력: 목표 SMILES, stock, expansion policy, 선택적 filter policy.
- 실행: `scripts/run_aizynth.py` 또는 기존 실행 산출물을 사용한다. 이번 본실험은 setup 단계의 로컬 CPU 원본 tree 다섯 개를 재사용했으며 정확한 원래 CLI는 보존되지 않아 재구성하지 않았다. 자동 다운로드는 없다.
- 출력: tree JSON, stdout/stderr, 설정·메타데이터, 정리된 경로/단계.
- 한계: 탐색 예산·stock·템플릿에 의존한다. stock으로 해결된 경로가 실제 실험 가능한 최적 경로라는 뜻은 아니다. 탐색 score는 수율이 아니다.

공식 README는 Python 3.10–3.12와 stock/policy 파일을 안내한다(2026-12-05 확인). 다른 버전이 설치되어 있으면 실제 버전을 기록하고 해당 버전의 문서/출력에 맞춰 검증한다.

## SynthEx — 추가 경로/추론 비교

- 수업 지정 코드: https://github.com/schwallergroup/synthex/tree/submission
- 실행: 학교 설치의 README와 진입점을 확인한다. 브랜치 접근·내부 모델·외부 도구/API도 기록한다.
- 출력: 추론/도구 로그와 실제 경로가 있으면 원본을 저장한다. 계획 문장만 나온 것과 구조를 포함한 경로를 구분한다.
- 한계: 문헌 경로를 입력한 재검토는 독립 탐색과 다르다. 내부 LLM과 최종 보고서 작성용 Solar Pro 4를 별도로 기록한다.

이번 실제 target-only Gemini run은 strategy/route/review를 생성했지만 화학적으로 완결된 경로가 아니었다. 오류·false-positive critic 및 stock-only completion은 `raw/synthex_auto_20261214-144703/`에 보존한다. 안내된 자동 탐색과 문헌/AiZynth 참고 guided 실험은 구분한다.

## ASKCOS context recommender — 조건

- 코드: https://gitlab.com/mlpds_mit/askcosv2/context_recommender
- 입력: 확인한 v2 FP는 JSON의 `smiles`, 선택적 `reagents`, `n_conditions`. `model_io.py prepare`가 실제 AI 단계에서 요청을 만든다.
- 실행: 학교 서비스의 `POST /api/v2/condition/FP` 또는 `/api/v2/predict/FP`를 확인해 호출한다. `model_io.py import-conditions`가 해당 직접 응답 형식을 별도로 읽는다. 실제 요청·응답·명령을 보존한다. 준비/가져오기 명령 자체는 추론하지 않는다.
- 출력: 상위 조건 후보, 시약·용매·온도와 score 등 실제 반환 항목.
- 해석: 온도가 K인지 °C인지 확인한다. K이면 원래 값과 °C = K − 273.15 변환을 함께 남긴다. 양(amount)의 단위·시약 역할이 없으면 추측하지 않는다. score를 성공 확률로 표시하지 않는다.

## Parrot — 조건 비교

- 코드: https://github.com/wangxr0526/Parrot
- 입력: 공식 `inference.py`는 **헤더 없는 반응 SMILES TXT**를 읽는다. `model_io.py prepare`가 단계마다 한 TXT를 만들어 ID 변동을 줄인다. 현재 USPTO 체크포인트 `Parrot_train_in_USPTO_Condition_enhance`와 CPU 설정을 사용했다. 과제 단계 두 건의 top-15 원본과 상위 3개 결과는 run raw 파일에 있다.
- 실행: 기존 Parrot 환경을 별도로 사용한다. 검증된 노트북 기존 환경과 체크포인트만 재사용한다. 이 USPTO 설정은 temperature를 출력하지 않는다.
- 출력: CSV의 `rxn_smiles`, `top-k`, `catalyst1`, `solvent1/2`, `reagent1/2`, `scores`. `model_io.py import-conditions --model-id parrot`로 원본과 실행 기록을 연결하고 top 3을 요약한다.
- 해석: 온도나 시간을 출력하지 않는 체크포인트의 빈칸을 문헌값으로 채워 모델 출력처럼 쓰지 않는다. ASKCOS와 점수 척도가 같다고 가정하지 않는다.

## Yield-BERT / rxn_yields — 수율

- 코드: https://github.com/rxn4chemistry/rxn_yields
- 데이터: https://rxn4chemistry.github.io/rxn_yields/data/
- 입력: 체크포인트 학습 방식에 맞춘 반응 SMILES·조건. 학습 시 포함한 시약·촉매 정보를 빠뜨리지 않는다.
- 실행 전: 학습 반응/데이터, 정규화·역변환 방식을 확인한다.
- 연결: `model_io.py import-yield-review`의 프로젝트 전용 검토 JSON을 사용한다. 실제 학교 추론 원본을 따로 보존한다. 공식 예제의 표준화된 출력에는 해당 학습 평균·표준편차의 역변환이 필요하며 `.predict()` 숫자에 곧바로 `%`를 붙이지 않는다.
- 출력: 실제 수치와 적용 가능성. `value_percent`는 0–100의 수율일 때만 기록한다.
- 한계: 저장소가 여러 데이터셋을 다룬다고 개별 체크포인트가 모든 유기 반응에 적용되지는 않는다. 수업의 Buchwald–Hartwig 전용 모델을 다른 반응에 입력했다고 신뢰 가능한 수율이 되는 것은 아니다.

## DRFP + 회귀 — 수율

- 코드: https://github.com/reymond-group/drfp
- DRFP는 반응 SMILES를 지문으로 바꾸는 표현 도구이다. 수율에는 **별도의 학습된 회귀 모델**과 학습 데이터가 필요하다.
- 입력: 학습과 같은 SMILES 정리·지문 길이·반경 등 인코더 설정.
- 연결: 실제 학습된 regressor와 자료를 식별한 검토 JSON을 `model_id: drfp_regressor`로 가져온다. 적용 범위가 확인되기 전에는 숫자를 채택하지 않는다.
- 실행 전: 회귀 체크포인트, 학습 범위, 라이브러리 버전, 출력 단위 확인.
- 한계: 지문 계산 성공은 적용 범위에 들어온다는 뜻이 아니다. pickle은 수업/공식 출처를 확인한다. 학습 데이터가 다르면 Yield-BERT와 같은 조건의 성능 비교로 쓰지 않는다.

## Solar Pro 4 — 본문 작성

- 공식 문서: https://console.upstage.ai/docs/getting-started
- 공식 base URL: `https://api.upstage.ai/v1`, 요청 모델: `solar-pro-4`.
- 기본 경로: 기존 OpenCode에서 실제 Solar Pro 4를 선택하고 `scripts/opencode_handoff.py`가 준비한 전체 Skill/근거 요청을 읽힌다. 저장소 루트 `OPEN_CODE_START.md`를 따른다. 실제 결과가 있으면 노트북에서도 원격 작성할 수 있다.
- `scripts/solar_report.py`는 Skill·보고서 규칙·결과를 보내고 응답 모델과 원문을 보존한다. 실제 호출 전까지 연결은 미확인이다.
- 학교 게이트웨이의 별칭은 공식 ID와 다를 수 있다. 실제 모델을 확인하고 변환 규칙을 기록한 뒤 어댑터를 수정한다. 다른 모델로 자동 대체하지 않는다.

## 세레콕시브 수율 검토

문헌의 한 경로에는 Claisen 축합과 고리화 축합이 포함된다([DOI](https://doi.org/10.1039/D0RE00346H)). 이를 실제 AI 출력으로 가정하지 않는다. 실제 반환된 경로의 각 반응을 기준으로 모델을 검토한다. 학습 범위 밖이면 숫자 대신 이유를 보고한다. 이것은 수율 검토 결과이며 약물을 다시 고를 자동 사유가 아니다.
