# 실제 모델 입출력 연결

`scripts/model_io.py`는 **저장된 실제 경로에서 입력을 만들고, 학교에서 얻은 원본을 결과 형식에 연결하는 가벼운 도구**입니다. Python 표준 라이브러리만 사용합니다. 모델 실행·학습·패키지 설치·가중치 다운로드·API 호출은 하지 않습니다.

공식 소스의 입력 형식, 출력 필드, 커밋과 파일 해시는 [config/model_sources.json](../config/model_sources.json)에 기록했습니다. **검토한 공개 코드 버전과 학교에 설치된 버전은 서로 다를 수 있습니다.** 아래 파서를 실제 환경에서 검증했다고 해석하지 않습니다.

조건 원본을 가져올 때 코드와 함께 있는 이 파일의 SHA-256과 해당 모델 항목을 `provenance.json`에 복사합니다. 나중에 소스 목록이 바뀌더라도 당시 파서가 참고한 버전을 확인할 수 있습니다. 이 사본은 학교에서 실행한 코드·체크포인트의 기록과 구분합니다.

강의 근거: `w13_수율과_반응조건_코딩에이전트_활용_실습용 (1).pdf` 4–7쪽(조건 입력·출력), 10–16쪽(수율 적용 범위·원본·해석·Skill). 강의의 top-3 후보, 온도 단위, 적용 범위 확인, 실패 공개 원칙을 구현에 반영했습니다.

## 1. 지원 범위

| 역할 | 실제 사용 형식 | 지금 준비한 연결 | 학교에서 확인할 것 |
|---|---|---|---|
| Parrot | **입력 TXT**, 출력 CSV | 단계별 TXT와 공식 CSV 파서 | 기존 가상환경, 실제 체크포인트·설정·코드 버전, 실행 성공 여부 |
| ASKCOS v2 FP | `smiles`, `n_conditions` JSON → 후보 JSON 배열 | 노트북의 격리된 Ubuntu WSL2 CPU 환경에서 공식 FastAPI `/api/v2/condition/FP` 연결을 검증; 원본 입력·응답·manifest 보존 | [ASKCOS 로컬 실행 기록](ASKCOS_LOCAL.md)의 실제 상태. 실패 시에만 학교 배포 주소·버전 확인 |
| Yield-BERT | 실제 Python/노트북 실행 출력 | 적용 가능성 검토와 실제 출력의 프로젝트 기록 형식 | 체크포인트 학습 반응·기질·조건·표준화 계수 |
| DRFP + 회귀 모델 | DRFP 지문 + 별도 학습된 회귀 모델 | 적용 가능성 검토와 실제 출력의 프로젝트 기록 형식 | 회귀 모델의 존재, 학습 데이터와 지문 설정·출력 척도 |

**DRFP 지문만으로 수율을 만들지 않습니다.** 수율 검토 JSON은 이 프로젝트가 정한 증거 교환 형식입니다. 어느 저장소에서나 통하는 공식 수율 CSV/API가 있다고 주장하지 않습니다.

## 2. 대표 AI 경로의 입력 준비

학교에서 AiZynthFinder 또는 지원되는 실제 SynthEx 출력이 `results.json`에 저장된 뒤 실행합니다. 아직 경로가 없으면 이 명령은 입력을 만들어 내지 않고 멈춥니다. 문헌 경로를 AI 경로 칸에 넣어서 진행하지 않습니다.

```bash
python scripts/model_io.py prepare --run-dir runs/celecoxib-001 --route-id R01 --selection-reason "실제 반환 경로를 비교하여 확인한 선정 근거"
```

이유 문장은 실제 경로를 확인한 뒤 구체적으로 바꿉니다. 보고서의 최종 선정 설명은 이 근거를 읽은 Solar Pro 4가 작성합니다.

생성 파일은 `runs/celecoxib-001/inputs/conditions/R01/`에 놓입니다.

| 파일 | 내용 |
|---|---|
| `manifest.json` | 선택 경로, 경로 해시, 각 단계, 모델별 입력 경로와 SHA-256 |
| `step_mapping.csv` | `route_id`·`step_id`·반응 SMILES·모델 입력 파일 연결표 |
| `S01.parrot.txt` 등 | 해당 단계 반응 SMILES **한 줄**, 헤더 없음 |
| `S01.askcos.json` 등 | 실제 반응 SMILES와 `n_conditions: 3` 요청 |
| `S01.parrot.execution.template.json` 등 | 단계·모델별 미실행 기록 양식. 실제 모델 ID와 입력 해시만 미리 채움 |
| `S01.askcos_context_recommender.execution.template.json` 등 | ASKCOS용 동일 양식. 실행 여부 false, 명령 빈 배열, 나머지 실행 정보 null |

선택한 ID는 `results.selected_route_id`, 근거는 `selected_route_reason`, 입력 명세 경로는 `condition_request_manifest`에 남깁니다. 같은 실행에서 선택·입력을 조용히 덮어쓰지 않습니다. 준비 후 경로/입력이 바뀌면 원본에 대한 해시 검사가 가져오기를 차단합니다.

Parrot의 공식 `inference.py`는 입력을 canonicalize하고 잘못된 반응을 제외합니다. 여러 반응을 한 파일에 넣으면 제외된 행 때문에 단계 연결이 어긋날 수 있어 **이 프로젝트는 한 단계당 한 입력 파일**을 사용합니다. 공식 `caonicalize_rxn_smiles`는 가운데 agents 구간을 제외하고 반응물·생성물을 canonicalize합니다. 입력 SMILES와 반환된 canonical SMILES는 각각 남깁니다.

출처: [Parrot inference.py](https://github.com/wangxr0526/Parrot/blob/0fb2325567e21011589641544e32427c8244e2a9/inference.py), [models/utils.py](https://github.com/wangxr0526/Parrot/blob/0fb2325567e21011589641544e32427c8244e2a9/models/utils.py).

## 3. 학교에서 실행하고 원본 보존

### Parrot

공식 CLI의 실제 옵션은 다음과 같습니다. 아래는 **학교에서 기존 환경을 확인한 뒤 경로를 채워 사용하는 명령 형식**입니다. 이 저장소의 준비 명령이 대신 실행하지 않습니다.

```text
python inference.py --config_path <기존 Parrot YAML> --input_path <해당 단계.parrot.txt> --output_path <해당 단계 출력.csv> --num_workers 1 --gpu <확인한 장치>
```

해당 Parrot 저장소에서 실행해야 합니다. CPU는 공식 옵션 `--gpu -1`이며 학교의 사용 가능한 장치에 맞춥니다. 실행시간 상한을 정하고 stdout·stderr, 시작·종료 시각, 종료코드, 실제 명령, 입력·출력 해시를 보존합니다. 코드를 바꿔 재시도했다면 수정 내역도 남깁니다. 이 도구는 자동 재시도하지 않습니다.

USPTO 설정은 `use_temperature: false`입니다. 공개 출력 CSV의 필드는 아래와 같습니다.

```text
rxn_smiles,top-k,catalyst1,solvent1,solvent2,reagent1,reagent2,scores
```

온도 예측 설정은 `temperatures` 열이 추가될 수 있습니다. 원본 작성 함수는 반응 SMILES와 온도를 각 반응의 첫 행에만 적습니다. 후속 후보에 빈칸이 있다고 첫 행의 온도를 복사하지 않습니다. CSV 자체에 온도 단위가 없으므로 파서는 `temperature_unit: null`로 보존합니다. 현재 과제에서 사용하는 USPTO 체크포인트의 미제공 온도를 Reaxys 설정의 설명으로 채우지 않습니다.

출처: [공식 실행 안내](https://github.com/wangxr0526/Parrot/blob/0fb2325567e21011589641544e32427c8244e2a9/README.md), [USPTO 설정](https://github.com/wangxr0526/Parrot/blob/0fb2325567e21011589641544e32427c8244e2a9/configs/config_inference_use_uspto.yaml), [출력 함수](https://github.com/wangxr0526/Parrot/blob/0fb2325567e21011589641544e32427c8244e2a9/models/utils.py).

### ASKCOS v2 FP

노트북의 격리된 Ubuntu WSL2 환경에서는 upstream 직접 endpoint `POST /api/v2/condition/FP`를 localhost:9901에서 실제 검증했습니다. 학교 호스트·포트는 별개이며 현장에서 확인해야 합니다. 준비한 JSON을 요청 본문으로 사용합니다. ASKCOS 전체 시스템의 게이트웨이 응답은 이 직접 서비스 형식과 다를 수 있습니다. 실제 로컬 입력·응답은 [`ASKCOS_LOCAL.md`](ASKCOS_LOCAL.md)와 후속 run의 raw 자료를 참조합니다.

| 엔드포인트 | 파서에서 확인하는 실제 출력 |
|---|---|
| `condition/FP` | JSON 배열 안의 `agents`, `temperature`, `score`; agent에는 `smi_or_name`, 선택적 `role`, 선택적 `amt` |
| `predict/FP` | JSON 배열 안의 `reactants`, `reagents`, `temperature`, `reagents_score` |

v2 구현에서 온도는 **K**입니다. 원본 값과 단위를 함께 남기고 자동 섭씨 변환은 하지 않습니다. 별도 보고서 열에서 변환한다면 `°C = K − 273.15`라는 변환과 원본을 함께 적습니다. v1 출력에 같은 규칙을 적용하지 않습니다.

`condition/FP`는 반응물의 role을 `REACTANT`로 설정하지만, 추가 agent에는 role을 지정하지 않을 수 있습니다. 파서는 빠진 role을 소스 기본값인 `UNKNOWN`으로 유지합니다. 임의로 촉매·염기·용매를 배정하지 않습니다. `amt`에는 단위 필드가 없으므로 숫자는 보존하되 g·mL·당량 등을 붙이지 않습니다. `predict/FP`의 추가 reagent dictionary에도 같은 보수적 구분을 적용합니다.

출처: [요청 스키마](https://gitlab.com/mlpds_mit/askcosv2/context_recommender/-/blob/d3422bf7681d6dd62abec214ac2ddbb319d6031f/app/common/schemas/request.py), [조건 스키마](https://gitlab.com/mlpds_mit/askcosv2/context_recommender/-/blob/d3422bf7681d6dd62abec214ac2ddbb319d6031f/app/common/schemas/condition.py), [v2 엔드포인트](https://gitlab.com/mlpds_mit/askcosv2/context_recommender/-/blob/d3422bf7681d6dd62abec214ac2ddbb319d6031f/app/v2/api/endpoints.py), [Kelvin을 명시한 추천 구현](https://gitlab.com/mlpds_mit/askcosv2/context_recommender/-/blob/d3422bf7681d6dd62abec214ac2ddbb319d6031f/app/v2/services/recommender.py).

## 4. 조건 원본을 프로젝트에 연결

원본과 함께 학교 실행 기록 JSON을 준비합니다. 아래는 **작성해야 할 필드 안내**이며 실행 증거가 아닙니다. 실제 실행이 끝나기 전에는 `executed`를 true로 바꾸지 않습니다. API 키나 인증 헤더를 명령 기록에 넣지 않습니다.

`prepare`가 만든 단계·모델별 `*.execution.template.json`을 복사하여 실제 실행 후 채웁니다. 양식에는 준비한 입력의 해시가 이미 들어 있습니다. 미실행 양식은 그대로 가져올 수 없으며, 성공 실행 여부와 실제 응답 해시를 기존 검증이 확인합니다.

```json
{
  "format": "project-model-execution-v1",
  "model_id": "parrot",
  "executed": false,
  "exit_code": null,
  "source_revision": null,
  "checkpoint_identity": null,
  "checkpoint_sha256": null,
  "started_utc": null,
  "finished_utc": null,
  "argv": [],
  "input_sha256": null,
  "response_sha256": null
}
```

`source_revision`에는 실제 학교 코드 커밋 또는 확인한 배포 버전을 적습니다. `checkpoint_identity`에는 실제 모델·체크포인트를 구분할 이름을 적습니다. 해시를 못 구한 경우 `checkpoint_sha256`은 null로 두고, 가져온 결과는 재현성 한계가 있는 `partial`로 처리합니다. 이미 알려진 공개 저장소 커밋을 학교에서 확인한 커밋인 것처럼 채우지 않습니다.

`argv`에는 실제 실행 명령의 인수를 배열로 기록합니다. API를 직접 호출했으면 메서드와 실제 엔드포인트를 인수처럼 기록하고, 요청 본문은 준비된 파일로 연결합니다. `input_sha256`은 **실제 제출한 파일**의 해시, `response_sha256`은 **실제 받은 원본 파일**의 해시입니다. 다른 단계의 응답을 붙이거나 파일이 바뀌면 가져오기를 거부합니다. 성공 종료코드는 모델의 화학적 예측이 맞았다는 의미가 아닙니다.

```bash
python scripts/model_io.py import-conditions --run-dir runs/celecoxib-001 --route-id R01 --step-id S01 --model-id parrot --response <실제 출력.csv> --execution-record <실제 실행기록.json>
```

```bash
python scripts/model_io.py import-conditions --run-dir runs/celecoxib-001 --route-id R01 --step-id S01 --model-id askcos_context_recommender --response <실제 응답.json> --execution-record <실제 실행기록.json> --response-format askcos-v2-condition
```

`predict/FP` 원본이면 `--response-format askcos-v2-predict`를 사용합니다. 원본은 `raw/conditions/<model>/<route>/<step>/`에 바이트 그대로 보존하고, 조건 후보는 `results.conditions`에 연결합니다. 모델이 더 많이 반환하면 상위 3개까지만 요약하되 전체 원본은 남깁니다. 빈 score는 null이며 음수 score도 원본 그대로입니다. score를 수율이나 실험 성공 확률로 변환하지 않습니다.

**모델별 후보 한 묶음을 유지합니다.** ASKCOS 1위의 온도와 Parrot 1위의 시약을 합쳐 어떤 모델이 예측한 조건이라고 쓰지 않습니다. 화학적 검토에 따라 선택한 후보는 모델·rank·단계 ID를 명시합니다. 반응시간·당량·반응물 역할이 미제공이면 그 상태를 설명합니다.

## 5. 수율은 실행 전에 적용 범위부터 검토

각 단계에서 다음을 대조합니다.

1. 실제 AI 반응의 반응 종류·기질·선택한 조건.
2. 실제 체크포인트의 학습 반응·기질·조건과 학습 자료의 출처.
3. 체크포인트/회귀 모델의 정체와 출력 척도·전처리·역변환 방법.

강의의 Yield-BERT `FullCV_01`은 Buchwald–Hartwig 자료에 관한 예이며, DRFP+RF 실습은 AZ ELN 자료에 관한 예입니다. 강의 11쪽의 두 실습 범위는 아릴할라이드·아민의 Pd C–N 결합 형성입니다. 일반 저장소에 다른 반응의 실험도 있다는 사실만으로 현재 체크포인트가 그 반응에 적용된다고 보지 않습니다. **세레콕시브 문헌 경로를 기준으로 미리 결론짓지 않고, 실제로 반환된 경로의 각 단계와 실제 체크포인트를 비교합니다.**

검토는 `project-yield-review-v1` 형식으로 기록합니다. 이 형식은 upstream 실행 결과를 대신하지 않는 **프로젝트 전용 기록**입니다. 아래 빈 양식을 실제 단계별로 작성합니다.

```json
{
  "format": "project-yield-review-v1",
  "model_id": "rxn_yields",
  "route_id": "R01",
  "step_id": "S01",
  "reaction_smiles": null,
  "reaction_family": null,
  "training_reaction_family": null,
  "training_substrate_scope": null,
  "training_condition_scope": null,
  "checkpoint_identity": null,
  "checkpoint_sha256": null,
  "training_sources": [],
  "assessment": {
    "reaction_family_match": null,
    "substrate_scope_match": null,
    "condition_scope_match": null
  },
  "applicability": "unknown",
  "reason": null,
  "prediction": null
}
```

`training_sources`에는 해당 코드·논문·강의 페이지·실제 체크포인트 설명 등 판단 근거를 기록합니다. 확인하지 못한 범위는 그 항목에 **미확인**이라고 명시하고 `applicability: unknown`으로 둡니다. 모든 문자열을 상상해서 채우지 않습니다.

| 검토 결과 | 채택하는 수율 | 기록 |
|---|---|---|
| 적용 범위 밖 | `null` | `out_of_domain`, `not_applicable`, 구체적인 불일치 이유 |
| 범위 미확인 | `null` | `unknown`, `blocked`, 확인하지 못한 자료 |
| 범위 내, 추론 미실행 | `null` | `in_domain`, `blocked`, 아직 실제 예측이 없다는 이유 |
| 범위 내, 실제 실행·출력·척도 확인 | 실제 유한한 0–100% 값 | `in_domain`, `ok`, 원본·로그·체크포인트 해시 |

범위 밖 추론을 굳이 실행해서 숫자를 만들 필요가 없습니다. 이미 실행해 받은 범위 밖 숫자는 원본 로그에 보존할 수 있지만, `prediction`은 null로 두고 `reason`에 제외 근거를 적습니다. 이때 `applicable_as_yield_prediction`은 false입니다. 문헌 수율은 별도의 문헌 비교 자료에만 둡니다.

```bash
python scripts/model_io.py import-yield-review --run-dir runs/celecoxib-001 --route-id R01 --step-id S01 --review <해당 단계 실제 검토.json>
```

DRFP 회귀 모델에는 `model_id: drfp_regressor`를 사용합니다. 숫자를 채택하려면 `regressor` 객체에 실제 `class`와 `training_dataset`도 기록해야 합니다. `model_id: drfp` 또는 지문 벡터를 수율로 가져올 수 없습니다.

### 적용 범위 내에서 실제 수율을 얻은 경우

검토 JSON의 `prediction`에는 다음 필드를 갖춘 객체를 넣습니다. 이 역시 공식 모델 응답 스키마가 아닌 **실제 출력의 추출 기록**입니다.

| 필드 | 기록할 내용 |
|---|---|
| `format` | `project-recorded-yield-output-v1` |
| `scale` | `percent` |
| `raw_value` | 실제 원본의 숫자 |
| `value_percent` | 근거가 확인된 변환을 적용한 백분율 |
| `raw_path` | 실행 폴더 내부의 실제 출력 파일 경로 |
| `execution_log_path` | 실행 폴더 내부의 실제 실행 로그 경로 |
| `executed_input` | 모델에 실제로 넣은 반응 표현. 조건을 포함하거나 순서를 바꿨다면 그 내용도 보존 |
| `extraction` | 원본에서 어떤 항목을 어떻게 추출했는지. 학교에서 사용한 코드/명령과 위치 |
| `scale_conversion` | 아래의 확인된 변환 객체 |

`scale_conversion.kind`는 `identity_percent`, `fraction_to_percent`, `standardized_to_percent` 중 실제 구현에 맞는 값입니다. `source`에는 출력 척도를 확인한 코드·체크포인트 자료를 적습니다. 표준화된 값은 실제 체크포인트 학습의 `training_mean`, `training_std`가 추가로 필요합니다. 도구는 각각 원본, 원본×100, 원본×학습표준편차+학습평균을 계산하여 기록한 백분율과 대조합니다. 척도를 모르면 숫자를 채택하지 않습니다.

**수율의 `executed_input`은 실제 입력을 적는 문자열 필드이며, 저장된 AI 단계와 화학적으로 같은 반응인지 자동 검사하지 않습니다.** 학교의 추출 코드와 검토 기록에서 실제 입력·선택 조건·조건 첨가나 표현 변환·해당 원본 출력을 연결해 확인해야 합니다. 조건 모델에서 검사하는 준비 입력/응답 해시 결속을 이 수율 기록에도 구현했다고 해석하지 않습니다.

숫자를 채택하는 경우의 원본 출력과 실행 로그는 경로·SHA-256·전체 내용이 참조된 `provenance.json`에 함께 보존되어 보고서 결과 묶음에 포함됩니다. 문헌 경로, 문헌 표식이 있는 JSON/CSV, 이미 등록된 문헌 스냅샷 및 그 동일 내용 복사본은 모델 수율 원본이나 실행 로그로 사용할 수 없습니다. 이 구분 역시 실제 추론의 수행 사실을 자동으로 증명하는 장치는 아닙니다.

Yield-BERT의 공식 예제는 `predict(...)[0]` 다음에 학습 평균과 표준편차를 이용해 역변환합니다. 따라서 `.predict()` 반환값에 `%`만 붙이면 안 됩니다. 예제의 다른 분할이나 체크포인트에서 나온 평균·표준편차를 재사용하지 않습니다. 범위를 벗어난 출력은 0 또는 100으로 잘라내지 않고 채택을 거부합니다. 실제 0%는 0으로 보존합니다.

출처: [Yield-BERT 공식 학습·추론 노트북](https://github.com/rxn4chemistry/rxn_yields/blob/d9e6b87ce1b881978490d68bfc00021e3b48127a/nbs/05_model_training.ipynb), [DRFP 지문 사용법](https://github.com/reymond-group/drfp/blob/f3b713446a3c869d56d1f40ae4884e5ade796c83/README.md), [별도 RF 학습·예측 코드](https://github.com/reymond-group/drfp/blob/f3b713446a3c869d56d1f40ae4884e5ade796c83/scripts/training/yield_prediction_az_rf.py).

## 6. 실제 실패·미지원·선행 조건 부족

실행했지만 오류가 났다면 원본 로그를 붙여 기록합니다.

```bash
python scripts/model_io.py record-limitation --run-dir runs/celecoxib-001 --route-id R01 --step-id S01 --stage conditions --model-id parrot --status failed_execution --reason "실제 오류와 확인한 원인" --raw <원본 로그.txt>
```

실행하지 못한 구체적 설정 부족은 `blocked`, 설치 버전의 출력이 파서와 다른 경우는 `unsupported`로 구별합니다. 아직 실행할 차례가 오지 않은 항목은 실패라고 적지 않습니다. 수율의 `not_applicable`은 이 간단 명령이 아니라 **적용 범위 검토 JSON**으로 근거를 남깁니다.

원본을 가져오는 파서는 모르는 열·다른 API wrapper·불명확한 여러 반응 그룹·NaN/Infinity·입출력 해시 불일치 등을 조용히 무시하지 않습니다. 확인한 원본을 보존하고, 실제 설치 코드에 맞춘 별도 변환을 검토합니다. 파서 미지원과 화학 모델의 예측 실패는 서로 구분합니다.

기존 결과가 있는 단계·모델은 덮어쓰지 않습니다. 수정 가능한 환경 오류의 재시도는 프로젝트의 1회 상한을 따르고, 원본과 수정 이력을 유지하는 새 기록으로 남깁니다. 실패를 성공으로 보이게 바꾸기 위해 이미 저장된 행을 수동 수정하지 않습니다.

## 7. 검증한 것과 남은 것

오프라인 테스트는 임시 폴더의 **명시적 합성 테스트 자료**만 사용합니다. 시험 자료를 실제 `runs/`의 예측 결과로 저장하지 않습니다.

```bash
python -m unittest discover -s tests -p test_model_io.py -v
```

입력 TXT/JSON 형식, 단계 연결, 원본 보존, 누락·음수 score, ASKCOS K/UNKNOWN/미지정 단위, 여러 반응 그룹 거부, 경로 미실행·미발견 시 입력 생성 거부, 부분 완료 상태, 중복·변조 거부, 수율 도메인/척도/실제 0%/범위 초과/DRFP 회귀 모델 확인을 검증했습니다.

**학교 모델 로딩·추론, 환경 호환성, 조건의 화학적 타당성, 수율 적용 범위 판단의 과학적 정확성은 아직 검증하지 않았습니다.** 실행 메타데이터의 형식·해시가 맞는다고 실제 연구 실행이나 실험 성공이 자동 증명되는 것은 아닙니다. 보고서에서는 이 한계를 명시하고, 모델별 근거와 실제 확인 범위를 Solar Pro 4가 읽을 수 있게 보존합니다.

수율 기록은 실제 출력·로그의 보존과 백분율 변환을 검사하지만, `executed_input`과 AI 단계의 구조적 동일성 또는 조건 변환의 화학적 적절성을 판정하지 않습니다. 이 연결은 학교 실행·추출 과정에서 별도로 검토하고 기록해야 합니다.


## 본실험 1차 상태

Parrot USPTO 공식 inference.py를 기존 Python 3.9 CPU 환경에서 대표 경로의 두 순방향 reaction SMILES로 실행했다. 공식 CSV(각 15개 후보), 상위 3개 추출, 체크포인트 SHA-256, 코드 revision, 입력 해시 및 CPU 명령은 runs/celecoxib-20261214-experiment01/raw/parrot/에 있다. 이 체크포인트의 use_temperature=false이므로 온도는 제공되지 않았다.

USPTO Yield-BERT는 공개 자료상 특허 수율을 gram/milligram 질량 규모로 나눈 회귀 모델이다. 이 프로젝트는 단계의 모델 output이 표준화 척도인지 확인하고 정확한 체크포인트별 역정규화 통계를 확보하기 전까지 백분율로 변환하거나 보고하지 않는다. Buchwald-Hartwig/Suzuki HTE와 DRFP Buchwald-Hartwig 회귀는 Celecoxib 단계의 적용 근거가 확인되지 않으면 out_of_domain으로 표시한다.

## Experiment02: yield review and MOPAC

The existing Yield-BERT USPTO milligram checkpoint returns standardized regression values. Its matching random-split training mean and sample standard deviation are calculated by the upstream training script but are not bundled in the checkpoint, and the documented dataset download was unavailable during the recorded check. Do not apply the whole-dataset scaler or another split's values. The stored raw outputs are exploratory only and accepted percent yields remain `null`.

DRFP 2048-bit generation is a fingerprint feature step, not a yield regressor. The only local pretrained XGBoost model is Buchwald–Hartwig-specific and does not cover the Claisen or pyrazole-cyclocondensation route. The local AstraZeneca artifacts are training data/features; no eligible pretrained broad-domain model was identified and no model was trained.

For MOPAC use `scripts/prepare_experiment02_mopac.py`, `scripts/run_experiment02_mopac.ps1`, and `scripts/parse_experiment02_mopac.py`. The production keyword line is `PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)`: `EPS=78.4` activates COSMO, while `OUTPUT(Q)` prints fractional atom charges. Do not add the diagnostic `CHARGES` keyword to calculation inputs. Record SCF convergence, termination message and final gradient norm separately. Do not infer requested GNORM convergence from exit code 0 or “JOB ENDED NORMALLY.” Do not access or execute an antivirus-flagged optional binary, or bypass the scanner. MOPAC descriptors are not yields or reaction barriers.

The actual six-structure inputs, outputs, ARC geometries, execution metadata, charge table and derived figures are under `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/`. The flagged BZ executable was not restored or run. EPI Suite and Discovery Studio were not installed or executed.


## Experiment05 yield and optional software status

- DRFP feature generation was verified on the pinned local USPTO subset; an exploratory RandomForest was evaluated on a new train-only random holdout because the dataset's official train/validation/test rows and labels are identical. This model is not accepted for Celecoxib S01/S02; target yields remain null.
- Yield-BERT raw outputs remain standardized-only without their matching scaler/split; do not inverse-transform.
- EPA EPI Suite files were downloaded but not extracted, run, or installed because the installer is unsigned, the EPA page did not publish a hash, and the fresh AhnLab scan result was not available.
- Pi/Feynman packages were not installed because the local lecture source did not establish exact course identity. Solar Pro 4 was not called because cost/quota/provider mapping remain unknown.
