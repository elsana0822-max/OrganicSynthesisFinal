---
name: synthesis-report
description: 분자 이름 또는 SMILES를 받아 합성 경로, 단계별 반응 조건, 수율의 적용 가능성과 실패를 기록하고 Solar Pro 4로 한국어 보고서를 준비한다. 유기합성 기말 프로젝트의 준비, 학교 컴퓨터 예측 실행, 원본 결과 정리, 구조 그림 및 20쪽 이하 DOCX/PDF 보고서 재현에 사용한다.
---

# 합성 경로와 보고서 준비

이 Skill은 프로젝트 저장소의 일부이다. 저장소 루트에서 명령을 실행하라. `inputs/`, `config/`, `scripts/`, `runs/`를 함께 사용하라. Skill에 특정 약물의 결과를 하드코딩하지 말라.

## 모드와 입력 결정

기존 run의 보고서 작성 모드에서는 아래 신규 실행 명령을 수행하지 않는다. 최신 통합 run 및 후속 분석을 먼저 읽고, 명시적으로 요청된 미완료 작업만 실행한다.

## 현재 로컬/학교 실행 범위

- 노트북의 기존 CPU 전용 모델 환경과, 설치 기록이 있는 ASKCOS v2 Context Recommender 전용 환경을 사용할 수 있다. ASKCOS는 공식 FP 모델을 CPU로 호출한다. 설치 상태와 실제 Celecoxib 추론 상태를 `docs/ASKCOS_LOCAL.md`, 실행 원본 및 manifest로 각각 확인한다.
- ASKCOS의 로컬 실행이 현재 기록상 `INFERENCE_VERIFIED`가 아닐 때만 학교 환경을 대안으로 고려한다. 학교 주소·포트·버전은 확인된 정보만 사용한다. 기존에 설치·무결성이 확인된 MOPAC CPU 실행 파일이 있고 사용자가 해당 계산을 요청하면 노트북에서 순차 실행할 수 있다. EPI Suite와 Discovery Studio는 학교에서 기존 설치·실행 가능성을 확인한다.
- 모델 설치 검증과 과제 대상 추론을 서로 다른 상태로 기록한다. Colab, Windows, WSL2, 학교 실행 원본은 출처·실행 환경·코드/체크포인트 버전으로 구분한다.
- 이미 검증된 실행 결과가 현재 물질·반응과 연결되어 있으면 기존 run을 재사용한다. 보고서 준비를 위해 `init-run`을 다시 실행하거나 완료된 AiZynthFinder, Parrot, ASKCOS를 반복하지 않는다. 미완료 학교 작업만 `SCHOOL_START.md`에 따라 처리한다.
- SynthEx는 교수님의 2026-12-14 안내에 따라 추가 실행하지 않는다. 기존 API 호출 및 실패 원본은 보존하고, 해결되지 않은 오류와 미완료 경로를 그대로 정리한다.
- 자동 경로와 문헌을 참고한 guided 또는 literature-expanded 경로를 구분한다. ASKCOS·Parrot의 실제 요청, 응답 JSON/CSV, 실행 로그, 응답 해시를 조건 후보와 연결한다. 모델에 없는 시약·촉매·온도·시간은 채워 넣지 않는다.
- ASKCOS 점수는 순위 점수이며 수율이나 반응 성공 확률이 아니다. 공식 출력 온도는 Kelvin 원본과 섭씨 환산값을 함께 남기고, 후보의 화학적 타당성은 모델 출력과 별도 해석으로 표시한다.
- 수율 모델은 체크포인트와 학습 범위가 해당 반응에 맞는지 확인한 경우에만 수치로 채택한다. 조건 예측, 지문 계산, OOD/unknown 추론은 실험 수율로 취급하지 않는다.

## 준비 확인

```bash
python scripts/project.py check
python scripts/project.py init-run --run-id celecoxib-001
```

Python이 이미 있는 경우에만 실행하라. 첫 명령은 입력 형식만 검사한다. 두 번째는 **모두 미실행인 빈 기록**을 만든다. 같은 실행 ID를 덮어쓰지 말라. 다른 입력에는 `--target inputs/<target-id>.json`을 추가하라.

`OPEN_CODE_START.md`의 기존 모델 연결과 Skill 읽기 절차를 사용하라. OpenCode 설치 여부만으로 Solar Pro 4를 사용할 수 있다고 단정하지 말라. `/models`에 실제로 표시되는 모델과 제공자를 확인하되 기존 인증·설정을 덮어쓰지 말라.

세레콕시브 입력에는 확인한 문헌 비교 자료 `literature/celecoxib_baseline.json`을 사용한다. 실행 폴더가 생긴 후 `python scripts/project.py attach-literature --run-dir runs/<run-id> --source literature/celecoxib_baseline.json`으로 별도 문헌 스냅샷을 붙인다. 다른 물질에는 해당 물질의 문헌을 확인하라. 문헌 첨부로 예측 상태를 완료 처리하지 말라.

## 학교 또는 선택 분석 환경 확인

노트북 ASKCOS FP가 실제 추론까지 `INFERENCE_VERIFIED`이면 조건 예측을 위해 학교 ASKCOS에 다시 연결하지 않는다. 로컬 실행이 `BLOCKED` 또는 `PARTIAL`이면 학교 배포 주소·포트·버전과 인증 방식을 실제 운영자에게 확인한 후에만 요청한다. 기존 검증된 MOPAC 실행 파일이 있는 경우 사용자의 요청 범위에서 CPU 계산을 순차 실행할 수 있다. 보안 프로그램이 격리한 선택적 바이너리를 복원·재다운로드·재추출·실행하거나 백신을 끄거나 예외를 추가하지 않는다. EPI Suite와 Discovery Studio는 설치된 학교 환경에서 확인하고 실행한다. 버전, 입력, 명령, 원본 결과를 기록한다. SynthEx는 교수님 안내에 따라 더 호출하지 않는다.

## 경로 예측

1. 사용 가능한 기존 RDKit 환경에서 목표 SMILES와 InChIKey를 확인하라. Colab·노트북·학교 결과의 출처를 구분하고 구조 불일치가 있으면 실행을 멈춰라.
2. AiZynthFinder에는 목표 SMILES와 실제 stock/policy 설정을 넣어라. `config/project.json`의 탐색 횟수·시간·깊이 상한을 사용하라.
3. `scripts/run_aizynth.py --help`를 확인하고 기존 노트북 CPU 환경 또는 학교 환경에서 실행하라. 원본 tree와 stdout/stderr를 보존하라. 모델 파일을 자동 다운로드하지 말라.
4. 반환된 경로를 최대 3개까지 비교하라. 원료가 모두 stock에 있는 완성 경로와 일부 전구체가 남은 경로를 구분하라. `solved`를 실험 성공으로 해석하지 말라.
5. 실제 출력에서 한 대표 경로를 선정하고 근거를 기록하라. 단계를 순방향 `reactants>agents>products`와 `route_id`, `step_id`로 정리하라. 분기 경로의 연결을 보존하라.
6. SynthEx에서는 목표 구조만 넣은 자동 탐색과 기존 경로·문헌을 참고한 guided 실험을 구분하라. upstream ReactionJSON이 허용하지 않는 방향족 편집을 우회 승인하지 말라. 브랜치·커밋·내부 LLM·도구·API 예산·실제 호출 수를 기록하라. completion의 stock solved 표시는 화학적으로 완성된 경로와 다르다.
7. 예산 내 미발견은 `no_route`, 실행 오류는 `failed_execution`, 설정 부족은 `blocked`로 남겨라. 로그를 보존하고 경로를 만들어 채우지 말라. 수정 가능한 환경 오류 재시도는 기록을 남겨 한 번으로 제한하라.

## 단계별 조건과 수율

1. [결과 형식](references/result-contract.md)을 읽어라. 대표 경로의 모든 단계에 조건·수율 상태를 연결하라.
2. `python scripts/model_io.py --help`로 실제 CLI 인자를 확인하라. 준비된 반응이 모델 입력 형식에 맞는지 확인한 뒤 Parrot 또는 ASKCOS를 해당 격리 CPU 환경에서 순차 실행하라. ASKCOS 요청 JSON에는 실제 endpoint, 실행 revision, 체크포인트 정보를 연결하고 상위 3개 후보와 전체 원본 응답을 보존하라.
3. 조건 후보의 시약 역할·기질 적합성·용매와 온도 등 모순을 검토하라. 모델 점수와 화학적 타당성을 따로 설명하라. 단위 변환은 원래 값/단위와 변환식을 함께 남겨라.
4. Yield-BERT 또는 DRFP 회귀 체크포인트의 **반응 종류·기질·조건·학습 데이터·출력 척도**를 확인하라. DRFP 지문만 계산하여 수율을 얻었다고 쓰지 말라.
5. 적용 범위 밖이면 `value_percent: null`, `applicability: out_of_domain`, 상태 `not_applicable`과 이유를 남겨라. 범위를 확인하지 못하면 `unknown`으로 남겨라. 적합성 근거가 있는 경우에만 수율 숫자를 사용하라. 실제 0%와 결측을 구분하라.
6. 문헌 수율은 `literature`와 별도 열에 출처·단계·조건·수율 유형을 포함해 적어라. 문헌을 AI 추론으로 표시하지 말라. 모델 수율이 없으면 총수율을 계산하지 말라. 분기 경로의 모든 수율을 무조건 곱하지 말라.
7. 데이터셋에서 평가한 성능과 본 과제의 단일 분자 결과를 구분하라. 실행 성공률을 예측 정확도라고 쓰거나 이 한 분자로 새 MAE/R²를 만들지 말라.
8. 대표 경로의 모든 단계에 계획한 각 모델의 실제 결과 또는 미산출 근거를 기록하라. `report_coverage.missing`을 문헌값으로 채워 없애지 말라. 적용 범위가 확인되지 않은 수율은 `unknown`이며, 학습 범위 밖으로 확인된 경우와 구별한다.

## 구조 그림과 원본 연결

`scripts/draw_structures.py`로 목표 구조와 반응 단계 그림을 생성하라. 실제 SMILES와 RDKit을 사용하라. 합성 구조를 생성형 이미지 모델로 그리지 말라.

경로/단계 ID를 그림·조건 표·수율 표에 공통으로 표시하라. 그림 아래에 해당 단계의 시약·용매·온도·시간·수율 또는 미제공 사유를 붙여라. 분자 이름만 나열하거나 한 화살표에 전체 경로 조건을 몰아 적지 말라. 존재하지 않는 그림을 링크하지 말라.

강의 `02_반응과_전자이동_개선_v2.pdf` 80쪽에 따라 각 단계의 새 결합·작용기 변화, 전자쌍의 출발/도착·형식전하, 조건 성분의 역할을 근거에 맞게 설명하라. 모델이 기작을 계산하지 않았다면 화학적 해석으로 표시하고 검증된 기작이라고 쓰지 말라. 원자 대응이 없는 반응에서 구체적인 원자 번호를 만들지 말라.

## Solar Pro 4 보고서 작성

1. 최종 본문을 작성할 모델이 **Solar Pro 4**인지 확인하라. GPT·Claude 등의 역할은 Skill·코드·검증 준비까지이다. 다른 모델이면 작성 요청과 증거를 준비하고 Solar 실행으로 연결하라.
2. [보고서 규칙](references/report-rules.md)을 읽어라. 실제 결과 또는 근거 있는 실패가 준비되어야 한다. 모든 항목이 미실행인 준비 파일을 최종 보고서로 만들지 말라.
3. `python scripts/project.py bundle --run-dir runs/<run-id>`로 결과·원본·Skill을 묶어라. `ready_for_report`는 형식상 준비 여부이며 화학 검증이나 제출 완료가 아니다.
4. 기본 작성 경로는 이미 설치된 **OpenCode + 연결된 Solar Pro 4**다. `OPEN_CODE_START.md`와 `prompts/REPORT_IN_OPEN_CODE.md`를 읽어라. `scripts/opencode_handoff.py prepare`로 전체 Skill·규칙·원본·문헌 스냅샷과 해시가 담긴 요청을 준비하라. `--mode report`는 미실행/기록 누락이면 중단한다. `auto`는 이 경우 준비용 요청만 만든다.
5. `/models`에서 실제 Solar Pro 4를 선택한 세션이 요청 파일을 읽고 본문을 작성하게 하라. 같은 Skill을 다른 모델이 읽었거나 SynthEx 내부에서 Solar를 호출했다는 사실만으로 최종 보고서 작성 조건을 충족하지 않는다. 보고서 본문 작성을 다른 모델에 위임하지 말라.
6. 하네스/버전/실제 제공자·모델 ID/설정, Skill과 입력 해시, 세션 export, 파일 작성 기록을 보존하라. `record`는 원문과 해시를 보관하며 모델 인증을 자동 완료하지 않는다. 실제 응답 메타데이터·Skill 읽기·본문 작성 기록을 대조하라. 프롬프트나 모델의 자기소개를 작성자 증거로 삼지 말라.
7. 직접 API는 선택 경로다. `python scripts/solar_report.py --run-dir runs/<run-id>`는 오프라인 요청 준비이며, `--execute --attempt v1`을 붙일 때만 실제 요청한다. 기존 원격 접근이 있으면 노트북에서도 가능하다. 공식 API 모델 ID는 `solar-pro-4`; 수업 게이트웨이 별칭은 실제 연결 근거와 함께 기록한다. 키를 대화·파일·로그에 기록하지 말고 다른 모델로 자동 대체하지 말라. 잘린 응답은 제출 원문으로 채택하지 말라.
8. Solar Markdown을 DOCX로 기계 변환하고 PDF로 출력하여 **20쪽 이내**인지 실제 확인하라. 그림·표·한글 폰트·쪽 잘림을 검토하라.
9. 문체가 어색하면 `references/report-rules.md`를 수정하고 같은 결과로 재생성하라. 사람이 본문을 직접 고치지 말라. 새 보고서 시도 ID와 프롬프트 변경 이력을 남겨라.

## 출처 — Skill과 함께 보존

- 경로: https://github.com/MolecularAI/aizynthfinder
- 경로: https://github.com/schwallergroup/synthex/tree/submission
- 조건: https://gitlab.com/mlpds_mit/askcosv2/context_recommender
- 조건: https://github.com/wangxr0526/Parrot
- 수율: https://github.com/rxn4chemistry/rxn_yields
- 수율 표현/모델: https://github.com/reymond-group/drfp

추가점수 분석은 기본 결과를 정리한 뒤 선택하라. 하네스 비교에서는 같은 Skill의 해시와 모델/입력/설정을 기록하라. 같은 원본으로 보고서만 비교했으면 글 작성 비교라고 명시하라. MOPAC·EPI Suite·3D 결과를 수율이나 반응 장벽의 증명으로 과장하지 말라.

MOPAC에서는 PM6와 `EPS=78.4`를 사용해 COSMO를 활성화한다. `COSMO`는 별도의 키워드가 아니다. 원자별 fractional charge는 `OUTPUT(Q)`로 출력하고, `CHARGES`는 Lewis 구조 진단 후 계산을 중단시키므로 계산 키워드로 쓰지 않는다. SCF 수렴·정상 종료·기하 최적화 기준(GNORM)은 각각 따로 보고한다. 종료 문구만으로 지정한 gradient 기준에 도달했다고 판단하지 않는다. 원본 `.mop`, `.out`, `.arc`, 실행 로그와 입력/출력 해시를 보존하고, MMFF 시작 구조와 MOPAC 좌표를 구분한다. MOPAC descriptor는 수율·반응 장벽·실험 성공의 증거가 아니다. O–H 기반 강의 pKa 절차는 O–H가 없는 분자에 적용하지 않는다.

MOPAC 실행 전에는 기존 `mopac.exe`와 필요한 지원 파일의 승인된 SHA-256을 확인한다. 보안 프로그램이 차단한 선택 실행 파일은 열기·복원·재다운로드·재추출·실행하지 않으며 보안 설정이나 예외를 바꾸지 않는다. `GNORM` target miss는 정상 종료/SCF 성공과 함께 `partial`로 표시하고 좌표 그림과 SDF에도 해당 상태를 연결한다. `LET`나 다른 최적화 키워드가 달라진 재시도는 별도 입력·출력·설정으로 기록하며 target을 낮추지 않는다.

## Experiment04 execution and approval gates

For the current Celecoxib project, reuse the latest integrated run and its source results. Experiment04 was a historical approval checkpoint; Experiment05 subsequently completed the approved USPTO and EPA downloads and local exploratory analysis. Do not repeat those downloads or training. Remaining approvals are action-specific; historical approvals do not authorize installation or remote calls. Consult `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment04/approval_queue.json`; proceed only after the user explicitly approves the relevant item. Keep Yield-BERT standardized values separate from percent yield; do not inverse-transform without the exact checkpoint split/scaler. The available DRFP/Buchwald–Hartwig model is out of domain for both target route steps. Do not train on a new dataset until license, train/test integrity, unit and domain checks are complete. Do not run MOPAC again for Experiment04 and never restore or execute `mopac-bz.exe`. Do not call Solar/OpenCode or any other remote model when usage cost/quota is unresolved. Keep notebook, school, and prior-run provenance distinct.


## Experiment05 accepted-yield gate

- Before fitting a reaction-yield model, compare canonical reaction structures and labels across every official split. If splits repeat, do not use their published validation/test results as independent performance evidence; construct a deduplicated split and document its limitations.
- Record the dataset license and upstream provenance separately. When license metadata conflicts, keep raw rows and fitted weights local and do not redistribute them until the rights basis is clear.
- Treat extracted yield labels outside 0–100% as suspect; retain source values for audit and document any filtering before training. Distinguish percentage points from normalized targets.
- A generic DRFP model is exploratory. Accept a target yield only when target-reaction class coverage, nearest-neighbor/domain evidence, validation performance, and relevant checkpoint/data provenance support it. Otherwise store `null`; never substitute literature yields.
- Preserve raw standardized Yield-BERT outputs separately. Do not inverse-transform without the exact checkpoint's matching scaler/training split and official transform.
- Do not execute downloaded software when official hash/signature or the required scan status is unavailable. Preserve files, report the missing evidence, and ask for a separate decision before execution. Never bypass antivirus controls.
- Keep raw external datasets, downloadable installers, model weights, and API credentials outside GitHub and handoff ZIPs.

## 최신 Celecoxib 보고서 증거 선택 (Experiment05 이후)

현재 대상에 한하여 `docs/STATUS.md`와 `runs/celecoxib-20261214-experiment01-askcos-local/`의 통합 결과 및 analysis/experiment02, experiment03, experiment04, experiment05의 각 EXPERIMENTxx_REPORT.md와 인접 원본·표·그림을 함께 읽는다. 후속 결과가 이전 상태를 대체하는 경우 최신 근거를 사용하되 역사적 실패 기록은 보존한다. 보고서 요청 묶음에 이 자료가 누락되면 추가하고 해시를 갱신한 후 Solar에 전달한다. 일반 입력에는 해당 입력의 최신 run을 사용한다.

- Experiment05의 USPTO 데이터 다운로드·중복 검산·DRFP RandomForest 탐색적 평가는 완료되었다. 공식 세 split의 행과 라벨이 동일하여 공식 독립 평가로 사용할 수 없다. 내부 holdout 성능과 baseline, 반응군 지원 및 유사도는 Experiment05 원본에서 읽는다. S01/S02 AI 수율은 여전히 null이며 총 AI 수율도 계산하지 않는다.
- EPI Suite 파일은 다운로드했으나 미서명, 공식 체크섬 부재, 최신 백신 검사 결과 미확인으로 추출·설치·실행하지 않았다. 재다운로드하지 말고 별도 승인과 보안 검증 또는 학교의 기존 설치를 확인한다. Discovery Studio는 미다운로드·미실행이다.
- Experiment03의 MOPAC 부분 결과를 사용하며 추가 실행하지 않는다. 이미 완료한 경로·조건 추론도 반복하지 않는다. Solar 작성 모델의 실제 ID와 사용 가능 여부는 확인 후 기록한다.
