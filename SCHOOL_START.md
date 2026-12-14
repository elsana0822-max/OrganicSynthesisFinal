# 학교 컴퓨터에서 이어서 하기

> 업데이트(2026-12-14): 노트북의 기존 CPU 모델 환경을 사용합니다. ASKCOS v2 Context Recommender FP는 공식 소스로 별도 CPU 환경에 설치했고 공식 예제와 Celecoxib 두 단계 추론을 검증했습니다. 결과는 [ASKCOS 로컬 실행 기록](docs/ASKCOS_LOCAL.md)과 후속 run `runs/celecoxib-20261214-experiment01-askcos-local/`에서 확인합니다. Yield-BERT 역표준화와 DRFP 수율 회귀는 적용 근거가 부족해 AI 수율을 채택하지 않았습니다. MOPAC PM6/COSMO는 로컬에서 6개 구조를 실행했지만 GNORM=0.1 기준에 도달하지 않아 부분 결과로 기록했습니다. EPI Suite/Discovery Studio와 수업 체크포인트만 학교에서 확인합니다. 학교 ASKCOS는 로컬 검증 결과가 충분하지 않을 때만 대안으로 사용하며 주소·포트·버전은 실제 배포에서 확인합니다. SynthEx는 교수님 안내에 따라 추가 실행하지 않습니다.


먼저 아래 프롬프트를 학교 코딩 에이전트에 붙여 넣습니다. 모델 설치부터 반복하지 않습니다. 이 문서는 처음부터 끝까지 자동 연결이 검증된 실행 완료 기록이 아니라, 준비 파일을 실제 학교 환경에 연결하는 안내입니다.

## 첫 시작 프롬프트

```text
이 저장소는 OrganicSynthesisFinal이며 유기합성 기말 프로젝트 대상은 세레콕시브로 확정했다.
AGENTS.md, README.md, config/project.json, skill/synthesis-report/SKILL.md를 먼저 읽어라.
지금은 학교 컴퓨터이며 수업 프로그램은 이미 설치되어 있다.
우선 기존 학교 Python/conda 환경, 수업 수율 체크포인트, EPI Suite 및 Discovery Studio의 기존 설치 여부를 확인하라. MOPAC 로컬 결과는 `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/mopac/`에 있고, GNORM 기준 미달이므로 수업에서 요구하는 정밀도와 비교하되 기존 결과를 덮어쓰지 말라. 노트북 ASKCOS가 INFERENCE_VERIFIED면 ASKCOS를 다시 호출하지 말라. 로컬 ASKCOS가 BLOCKED/PARTIAL일 때만 서비스 endpoint/version을 확인하라. SynthEx는 교수님 안내에 따라 추가 호출하지 말라. 노트북에서 완료된 CPU 모델 결과를 다시 덮어쓰지 말라. 전체 디스크를 재귀 탐색하거나
대용량 파일을 내려받지 말고 수업의 작업 폴더와 현재 환경부터 확인하라.
templates/school_inventory.csv 형식으로 확인한 사실과 미확인 항목을 기록하라.
기존 설치를 활용하여 경로→단계별 조건→수율 적용 가능성 검토를 진행하라.
docs/MODEL_CONNECTIONS.md와 config/model_sources.json을 읽고 준비된 입출력 코드를 활용하라.
학교에서 실제 실행한 조건/수율 분석 코드와 결과는 저장소에 보존하고
버전·입력·명령·원본·실패를 보존하라. 미확인 부분을 작동한다고 가정하지 말라.
config/project.json의 범위로 제한하고 성공할 때까지 반복하지 말라.
최종 보고서 본문은 Solar Pro 4가 이 Skill을 읽고 작성해야 한다.
먼저 준비 검사와 환경 확인 결과를 보여 주고 다음 실행을 이어가라.
```

학교에서 저장소가 아직 없다면 GitHub에서 이 작은 프로젝트만 가져옵니다. 큰 가중치·데이터는 저장소에 포함되어 있지 않습니다. 기존 작업 폴더가 있으면 새 복사본을 여러 개 만들지 말고 최신 파일인지 확인합니다.

## 1. 준비 검사와 실행 ID 생성

저장소 루트, Python 3.10 이상 환경에서 실행합니다. `python`이 `python3` 또는 Windows `py`인 환경은 해당 명령으로 바꿉니다.

```bash
python scripts/project.py check
python scripts/project.py init-run --run-id celecoxib-001
python scripts/project.py attach-literature --run-dir runs/celecoxib-001 --source literature/celecoxib_baseline.json
```

모두 미실행인 폴더가 만들어집니다. 동일 이름을 덮어쓰지 않습니다. 환경별 설치 버전과 모델 출처는 `runs/celecoxib-001/raw/school_inventory.csv`로 보관합니다. 경로 예측용 환경, 오래된 수율 모델용 환경을 하나로 무리하게 합치지 않습니다.

문헌 첨부는 비교 자료를 별도 스냅샷으로 보존하며 모델 결과나 실행 상태를 채우지 않습니다.

## 2. AiZynthFinder 실행

학교의 AiZynthFinder 환경을 활성화하고 실제 설정 경로를 사용합니다. 아래 `SCHOOL_CONFIG_PATH`는 실제 경로로 바꿀 자리입니다.

```bash
python scripts/run_aizynth.py --run-dir runs/celecoxib-001 --config SCHOOL_CONFIG_PATH --school
```

도구가 RDKit으로 SMILES와 InChIKey를 확인한 뒤 실행합니다. 검색은 100회/120초/최대 깊이 6, 반환 경로는 최대 3개로 제한합니다. 로딩까지 포함한 외부 제한은 600초입니다. 설정 원본은 보존하고 실행용 사본을 만듭니다. `aizynthcli`가 같은 환경의 실행 파일인지 확인합니다.

자동 설치·가중치 다운로드·재시도는 없습니다. custom stock/remote model 등 지원하지 않는 설정은 `blocked`로 기록합니다. 해당 설정이 수업 환경의 필수 구성이라면 실제 문서를 확인하고 어댑터를 수정합니다. 수정 후 재시도는 새 실행 ID로 한 번 기록합니다.

## 3. 실제 경로에 조건·수율 연결

`runs/celecoxib-001/results.json`의 실제 경로에서 대표 경로를 하나 고릅니다. 아래 `R01`은 실제 반환된 ID로 바꾸고 선택 이유도 실제 근거로 작성합니다.

```bash
python scripts/model_io.py prepare --run-dir runs/celecoxib-001 --route-id R01 --selection-reason "실제 경로를 검토한 선택 이유"
```

각 단계의 ASKCOS 요청 JSON, Parrot 헤더 없는 TXT, ID 매핑, 실행 기록 양식이 생성됩니다. [MODEL_CONNECTIONS.md](docs/MODEL_CONNECTIONS.md)에 실제 입력 전달과 `import-conditions`, `import-yield-review`, `record-limitation`의 사용 예를 정리했습니다. 입력 생성/원본 변환은 추론 실행이 아닙니다.

**학교의 실제 버전과 체크포인트 확인은 여전히 필요합니다.** [models.md](skill/synthesis-report/references/models.md), [result-contract.md](skill/synthesis-report/references/result-contract.md)를 읽고 공식 소스와 다른 형식이면 변경 근거를 기록합니다. 조건 원본과 실행 명령을 보존하고, 모델별 상위 3개 후보를 같은 단계 ID에 연결합니다.

수율은 체크포인트 학습 범위를 먼저 확인합니다. 적용 범위 밖인 반응은 `null`과 이유를 기록합니다. DRFP만 설치된 상태에서 수율을 계산했다고 쓰지 않습니다. 문헌값은 별도 문헌 열에 둡니다. 실제 경로가 없으면 조건/수율은 경로 부재로 `blocked`임을 기록합니다.

## 4. 구조 그림 생성

RDKit이 있는 학교 환경에서 실행합니다.

```bash
python scripts/draw_structures.py --run-dir runs/celecoxib-001 --school
```

목표 구조와 반응 단계 PNG, 생성 근거가 저장됩니다. 각 그림과 조건/수율 표에 같은 단계 ID를 표시합니다. `--whole-route`는 AiZynthFinder의 전체 경로 이미지 기능도 사용할 때만 추가합니다. 그림의 조건 캡션은 실제 결과 표를 바탕으로 Solar가 작성합니다.

## 5. 결과를 검사하고 Solar 요청 준비

```bash
python scripts/project.py bundle --run-dir runs/celecoxib-001
```

여기까지는 API 요청을 보내지 않습니다. 미실행 단계, 누락된 원본, 대표 경로의 단계·모델별 기록 누락을 확인합니다. `report_coverage.missing`을 실제 결과 또는 구체적인 미산출 근거로 해결합니다. 문헌값으로 대신 채우지 않습니다. 실제 실패/적용 불가가 기록되면 그 한계를 포함한 보고서를 준비할 수 있습니다. `ready_for_report`는 기록 검사이며 제출 가능 판정이 아닙니다.

## 6. Solar Pro 4가 본문 작성 — 학교 또는 노트북

기본은 [OPEN_CODE_START.md](OPEN_CODE_START.md)의 **기존 OpenCode 연결**을 사용합니다. 실제 결과와 구조 그림이 있는 실행 폴더로 `opencode_handoff.py prepare --mode report`를 수행하고, Solar Pro 4 세션이 요청 파일을 읽고 본문을 작성하게 합니다. 명령의 모델 ID·버전은 실제 확인값을 사용합니다. 세션 export와 본문 파일 쓰기 기록을 보존합니다.

합성 계산이 끝난 뒤 이 작성 작업은 노트북에서도 가능합니다. 문체 수정 때문에 화학 모델을 다시 돌리지 않습니다. 기존 OpenCode 연결이 있다면 직접 API 키를 새로 만들 필요가 없습니다.

### 선택: 직접 Upstage API

직접 API 경로를 선택한 경우에만 실제 사용하는 계정의 키를 **로컬 환경 변수 `UPSTAGE_API_KEY`에만** 설정합니다. 키를 이 파일, GitHub, 대화에 쓰지 않습니다. 스크립트가 `.env`를 자동으로 읽지는 않습니다.

```bash
python scripts/solar_report.py --run-dir runs/celecoxib-001 --execute --attempt v1
```

이 명령은 외부 API에 한 번 요청하므로 해당 계정의 API 사용량이 발생합니다. 공식 API 모델 `solar-pro-4`를 사용하고 전체 Skill과 보고서 규칙을 실제로 전달합니다. 요청·응답·모델 ID·해시와 본문을 `runs/celecoxib-001/report/v1/`에 보존합니다.

학교 게이트웨이에서 이름이 다르거나 날짜가 붙은 모델 ID를 반환하면 현재 코드는 그대로 채택하지 않습니다. 실제 Solar Pro 4임을 확인한 별칭 매핑을 코드와 근거에 기록합니다. 다른 모델로 자동 변경하지 않습니다. OpenCode 등에서 Solar Pro 4가 직접 Skill을 읽고 작성하는 경로도 가능하나 모델·하네스·Skill·입력 기록을 똑같이 남깁니다. 학교 OpenCode 버전을 확인하기 전에는 참고 저장소의 설정 파일을 그대로 복사하지 않습니다.

## 7. DOCX/PDF와 분량 확인

`python-docx`가 이미 있는 문서 환경에서 실행합니다. 노트북에 없다면 학교에서 변환합니다. 아래는 직접 API 경로의 예시이며, OpenCode에서는 해당 시도의 `opencode/<시도명>/report.md` 경로를 사용합니다.

```bash
python scripts/render_report.py --markdown runs/celecoxib-001/report/v1/report.md --output runs/celecoxib-001/report/v1/report.docx --image-root runs/celecoxib-001
```

Word 또는 LibreOffice에서 PDF로 출력하고 20쪽 이내인지, 그림/표가 잘리지 않는지 확인합니다. 자동 DOCX 변환은 PDF 페이지 검사를 대신하지 않습니다. 최종 파일과 작성 기록을 검토한 뒤 `report/`에 넣습니다.

문체 수정은 Skill의 `references/report-rules.md` 수정 → `bundle` 재생성 → Solar `--attempt v2` 순서로 진행합니다. 합성 모델을 다시 돌릴 필요는 없습니다. 실제 결과가 바뀌었을 때만 해당 추론 결과를 새 실행으로 기록합니다.

## 8. 제출 전 재현

새 작업 폴더에서 저장소와 기록된 환경/체크포인트를 사용해 같은 입력을 처리합니다. 코드 커밋, 모델/stock/가중치 버전, 설정, raw 해시, Solar 응답 모델을 비교합니다. 확률적 모델이나 API는 문장·경로 순서가 항상 바이트 단위로 같지는 않으므로, 실행 재현과 원본 재사용 재현을 구분합니다.

추가점수는 기본 항목 뒤에 선택합니다. 하네스 비교는 `templates/harness_comparison.csv`, 양자·물성·3D 분석은 입력/출력/설정을 별도 보존합니다. 녹는점·끓는점만으로 용액 내 침전 여부를 확정하거나 한 3D 구조만으로 반응 수율을 단정하지 않습니다.
