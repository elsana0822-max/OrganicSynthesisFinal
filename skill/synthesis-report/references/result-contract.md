# 결과 파일 형식

`python scripts/project.py init-run --run-id celecoxib-001`이 빈 `results.json`을 만든다. 실제 결과만 이 파일에 정리한다. 아래 필드 설명은 데이터 형식 안내이며 예측값이 아니다.

## 공통

- `schema_version`: `1`
- `target_id`, `target_smiles`: 해당 실행의 `target.json`과 일치
- `stage_status`: `routes`, `conditions`, `yields` 각각의 상태
- `routes`, `conditions`, `yields`, `failures`, `literature`, `models`: 리스트
- `raw_path`: `raw/모델/파일.json` 같은 실행 폴더 내부 상대 경로. 실제 파일이어야 한다.
- `selected_route_id`, `selected_route_reason`: 실제 반환 경로에서 선택한 대표 경로와 근거. `model_io.py prepare`가 기록한다.
- `condition_request_manifest`: 단계·모델별 입력 경로와 해시를 보존한 JSON 위치.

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

`scripts/model_io.py`가 모델별 원본을 프로젝트 결과로 연결한다. 기존 실행이 아닌 다른 환경에서 실행하면 실제 필드명/단위를 확인한다. 시약 역할이 없는 출력에서 임의로 역할을 배정하지 않는다.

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
- `literature`: `source_id`, `evidence_type: literature`, `target_id`, `literature_route_id`, `doi`/`url`, `scope`, `step_ids`, `raw_path`, `sha256`, `ai_inference_executed: false`. 실제 조건·수율·유형·원문 위치는 연결한 스냅샷에 보존한다. `project.py attach-literature`로 별도 첨부한다.

문헌 첨부는 `routes/conditions/yields`와 상태를 바꾸지 않는다. 문헌 raw 파일을 실제 예측 원본으로 참조하면 거부한다. 문헌 `LIT-...`와 AI 단계는 자동 연결하지 않는다. 같은 반응인지 실제 구조·염 형태·조건을 확인한 뒤 비교 근거를 별도로 남긴다.

## supplementary_analyses

선택 분석은 `results.supplementary_analyses`에 기록한다. 각 프로그램 항목은 관찰한 `status`, 상대 `raw_path` 또는 `report_path`, 있으면 `figure_paths`, 예측/계산 결과, 미실행 범위와 한계를 포함할 수 있다. `project.py bundle`은 연결한 작은 텍스트 파일과 그림의 존재·경로·해시를 확인한다.

EPI Suite 물성 추정은 프로그램/모듈 버전, 입력 구조, 출력 방법, 단위, 원본 화면과 transcription을 보존한다. EPI 출력에 표시된 데이터베이스 참고값을 모델 추정값으로 분류하지 않는다. 실행하지 않은 속성은 null로 기록한다. Discovery Studio GUI 열기/표시만 수행한 경우 계산 상태로 기록하지 않으며, 캡처의 프레임이 잘렸다면 전체 구조 그림으로 표시하지 않는다. MOPAC 출력은 정상 종료, SCF 수렴, GNORM 수렴을 별도로 기록한다. 이 분석은 경로·조건·수율 기록을 대체하지 않는다.

## 검증 범위

`report_bundle.json`은 공통 절차/규칙을 `instructions`, target ID에 한정된 사실 메모를 `target_evidence`, 실험에서 실제 연결한 원본을 `evidence`로 분리한다. 대상별 근거 항목에는 target ID, 상대경로 및 정규화된 SHA-256이 연결된다. report figure 목록은 run 상대경로·크기·바이트 SHA-256을 기록하고, figure manifest도 내용과 해시를 포함한다. handoff 생성 및 검사 과정은 이 모든 항목을 source record에 묶어 최신 bundle과 대조한다. 다른 대상의 근거 문서를 현재 대상 bundle에 포함하거나 적용하지 않는다.

`bundle`은 파일 연결·경로/단계 참조·상태·수율 범위·문헌 유형/해시를 확인한다. `report_coverage`는 대표 경로의 각 단계와 설정한 조건/수율 모델에 실제 결과 또는 구체적인 미산출 근거가 있는지 검사한다. 누락은 `report_coverage.missing`에 남기며 `ready_for_report`를 false로 유지한다. 복수 경로이면 대표 경로를 선택해야 한다. 실제 경로가 없을 때는 상위 실행 실패와 하위 차단 사유를 검사한다.

**화학적 타당성, 원본이 실제 연구 실행인지, 적용 범위 판단의 정확성까지 자동 증명하지 않는다.** 기록 검사를 통과해도 구조·조건·수율 해석과 실제 Solar 작성 기록, 최종 그림·분량 검토는 필요하다.

원본 텍스트는 파일당 2 MiB, 전체 4 MiB까지만 묶는다. 큰 원본은 원래 실행 환경에 보존하고 재현 가능한 추출 코드로 필요한 부분을 별도 저장하며 원본 전체의 해시와 추출 방법을 남긴다. Experiment01–08 기록은 보존하고 후속 결과를 `results.supplementary_analyses` 아래의 개별 Experiment 키로 연결한다. 분량을 줄이기 위해 불리한 결과나 오류만 제거하지 않는다.


## Experiment07 follow-up

Link additional evidence through results.supplementary_analyses.experiment07 using raw_path, report_path, evidence_paths, and figure_paths. Bundle assembly validates all linked text files, stores their SHA-256 and content, and indexes figures with path/hash/size. The experiment manifest also hashes reused upstream sources. Do not convert blocked GUI steps to success; empty/unavailable values remain null or blank. Preserve EPI estimate vs EPI internal database reference vs independent measurement labels. Keep MOPAC convergence flags separate and numeric AI yields null unless an in-domain checkpoint with valid scale is evidenced.


## Experiment08 contract

Link `results.supplementary_analyses.experiment08` to its JSON/report, evidence and figure paths. Keep EPI estimates separate from EPI internal references and literature measurements. Validate each EPI raw summary's current SMILES against the intended analyte; represent the hydrazine input as free base and state the literature hydrochloride mismatch. Missing screenshot evidence stays missing. The RDKit reaction-center illustration is not Discovery Studio output. A not-run harness experiment and missing AI yields remain explicit. Preserve Experiment01–08 records.
