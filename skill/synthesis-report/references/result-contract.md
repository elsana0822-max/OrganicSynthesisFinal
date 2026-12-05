# 결과 파일 형식

`python scripts/project.py init-run --run-id celecoxib-001`이 빈 `results.json`을 만든다. 실제 결과만 이 파일에 정리한다. 아래 필드 설명은 데이터 형식 안내이며 예측값이 아니다.

## 공통

- `schema_version`: `1`
- `target_id`, `target_smiles`: 해당 실행의 `target.json`과 일치
- `stage_status`: `routes`, `conditions`, `yields` 각각의 상태
- `routes`, `conditions`, `yields`, `failures`, `literature`, `models`: 리스트
- `raw_path`: `raw/모델/파일.json` 같은 실행 폴더 내부 상대 경로. 실제 파일이어야 한다.

| 상태 | 의미 |
|---|---|
| `not_run` | 아직 실행/검토하지 않음 |
| `ok` | 해당 범위의 실제 출력이 있음. 실험 성공을 뜻하지 않음 |
| `partial` | 출력이 있지만 미완성 경로나 일부 모델/단계의 한계가 있음 |
| `no_route` | 실제 탐색했지만 해당 예산에서 합성 단계가 반환되지 않음 |
| `failed_execution` | 실행 중 오류, 결과 생성/해석 실패 |
| `not_applicable` | 확인한 모델 범위에 적용 불가 |
| `blocked` | 설정·접근·선행 단계 부족으로 진행 불가 |
| `unsupported` | 실제 입출력/구성 형식을 현재 도구가 지원하지 않음 |

`ok/partial`에는 실제 원본이 필요하다. `no_route/failed_execution`에는 실행 로그가 필요하다. `blocked/not_applicable/unsupported`에는 구체적 사유가 필요하며 참고 근거도 저장한다. 전체 단계가 `partial`이면 출력과 한계 기록을 함께 넣는다. `not_run`을 실패와 같은 말로 쓰지 않는다.

## routes

경로 1개는 `route_id`, `model_id`, `status`(`ok/partial`), `raw_path`, `steps`를 포함한다. 단계는 `step_id`, `reaction_smiles`, `reactants`(SMILES 리스트), `product_smiles`를 포함한다. 분기에는 `depends_on`으로 앞선 단계 ID를 기록한다. 수율과 모델 score는 서로 다른 필드이다.

AiZynthFinder 도구는 실제 tree에서 이 형식으로 변환한다. 실패만 있으면 `routes`는 빈 리스트로 유지하고 `failures`에 기록한다.

## conditions

각 `(route_id, step_id, model_id)`당 기록 1개를 둔다.

- `status`: 실제 상태
- `candidates`: 실제 반환 후보 리스트, 최대 3개. 예측이 없으면 빈 리스트.
- 후보 필드: `rank`, `catalyst`, `reagents`, `solvents`, `temperature_original`, `temperature_unit`, `time_original`, `time_unit`, `score` 등 모델이 반환한 값.
- `raw_path`: 원본 응답 위치. 후보가 있으면 필수.
- `reason`: 미제공·오류·부분 출력의 구체적 이유.

학교용 변환 코드가 각 모델의 원본 형식을 위 형식에 연결한다. 실제 필드명/단위를 확인한다. 시약 역할이 없는 출력에서 임의로 역할을 배정하지 않는다.

## yields

각 `(route_id, step_id, model_id)`당 기록 1개를 둔다.

- `status`: 실제 상태
- `value_percent`: 실제 수율 백분율 또는 `null`. 결측을 0으로 바꾸지 않는다.
- `applicability`: `in_domain`, `out_of_domain`, `unknown`
- `raw_path`: 실제 예측 원본 또는 적용 가능성 검토 기록
- `reason`: 학습 반응·기질·조건과 비교한 판단 근거

숫자는 유한한 0–100 값이고 `in_domain`이어야 한다. 이는 이 프로젝트가 신뢰 가능한 수율로 채택하는 규칙이며 모든 모델 출력이 본래 그 범위라는 뜻은 아니다. 범위를 벗어난 원본 숫자를 임의로 0 또는 100으로 잘라내지 말고 원본에 보존한 뒤 채택하지 않은 이유를 남긴다.

## failures

`stage`, `model_id`, `status`, `reason`, `raw_path`를 기록한다. 단계별 실패면 `route_id`, `step_id`도 넣는다. stage 전체의 `not_applicable`, `blocked`, `partial` 등에는 요약 실패/한계 기록이 적어도 하나 있어야 한다.

상위 경로가 없어서 조건/수율 입력을 만들 수 없으면 하위 단계를 `blocked`로 기록하고 그 원인을 연결한다. 이는 실제 조건/수율 모델을 실행한 실패와 구별한다.

## models / literature

- `models`: `model_id`, 소스 URL, 버전/커밋, 체크포인트·해시, 학습 범위, 명령, 원본 위치. 다른 환경의 모델 버전을 한 환경에서 확인한 값으로 채우지 않는다.
- `literature`: `source_id`, DOI/URL, 문헌의 단계·표/스킴, 조건, 수율 유형과 값, 원본 메모 위치. 예측값과 분리한다.

## 검증 범위

`bundle`은 파일 연결·경로/단계 참조·상태·수율 범위·원본 해시를 확인한다. **화학적 타당성, 원본이 실제 연구 실행인지, 적용 범위 판단의 정확성까지 자동 증명하지 않는다.** 대표 경로 모든 단계의 조건/수율 상태가 있는지 사람/에이전트가 추가 확인한다.

원본 텍스트는 파일당 2 MiB, 전체 4 MiB까지만 묶는다. 큰 원본은 학교에 보존하고 재현 가능한 추출 코드로 필요한 부분을 별도 저장하며 원본 전체의 해시와 추출 방법을 남긴다. 분량을 줄이기 위해 불리한 결과나 오류만 제거하지 않는다.
