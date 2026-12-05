# 학교 컴퓨터에서 이어서 하기

먼저 아래 프롬프트를 학교 코딩 에이전트에 붙여 넣습니다. 모델 설치부터 반복하지 않습니다. 이 문서는 처음부터 끝까지 자동 연결이 검증된 실행 완료 기록이 아니라, 준비 파일을 실제 학교 환경에 연결하는 안내입니다.

## 첫 시작 프롬프트

```text
이 저장소는 OrganicSynthesisFinal이며 유기합성 기말 프로젝트 대상은 세레콕시브로 확정했다.
AGENTS.md, README.md, config/project.json, skill/synthesis-report/SKILL.md를 먼저 읽어라.
지금은 학교 컴퓨터이며 수업 프로그램은 이미 설치되어 있다.
우선 기존 Python/conda 환경, AiZynthFinder, ASKCOS, Parrot, 수율 체크포인트,
SynthEx와 Solar Pro 4의 실제 연결 상태를 확인하라. 전체 디스크를 재귀 탐색하거나
대용량 파일을 내려받지 말고 수업의 작업 폴더와 현재 환경부터 확인하라.
templates/school_inventory.csv 형식으로 확인한 사실과 미확인 항목을 기록하라.
기존 설치를 활용하여 경로→단계별 조건→수율 적용 가능성 검토를 진행하라.
실제 호출 방법이 확인된 조건/수율/SynthEx 연결 코드를 저장소에 추가하고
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
```

모두 미실행인 폴더가 만들어집니다. 동일 이름을 덮어쓰지 않습니다. 환경별 설치 버전과 모델 출처는 `runs/celecoxib-001/raw/school_inventory.csv`로 보관합니다. 경로 예측용 환경, 오래된 수율 모델용 환경을 하나로 무리하게 합치지 않습니다.

## 2. AiZynthFinder 실행

학교의 AiZynthFinder 환경을 활성화하고 실제 설정 경로를 사용합니다. 아래 `SCHOOL_CONFIG_PATH`는 실제 경로로 바꿀 자리입니다.

```bash
python scripts/run_aizynth.py --run-dir runs/celecoxib-001 --config SCHOOL_CONFIG_PATH --school
```

도구가 RDKit으로 SMILES와 InChIKey를 확인한 뒤 실행합니다. 검색은 100회/120초/최대 깊이 6, 반환 경로는 최대 3개로 제한합니다. 로딩까지 포함한 외부 제한은 600초입니다. 설정 원본은 보존하고 실행용 사본을 만듭니다. `aizynthcli`가 같은 환경의 실행 파일인지 확인합니다.

자동 설치·가중치 다운로드·재시도는 없습니다. custom stock/remote model 등 지원하지 않는 설정은 `blocked`로 기록합니다. 해당 설정이 수업 환경의 필수 구성이라면 실제 문서를 확인하고 어댑터를 수정합니다. 수정 후 재시도는 새 실행 ID로 한 번 기록합니다.

## 3. 실제 경로에 조건·수율 연결

`runs/celecoxib-001/results.json`의 실제 경로에서 대표 경로를 하나 고르고 선택 이유를 적습니다. 각 `R01/S01` 같은 ID를 유지하여 ASKCOS와 Parrot을 호출합니다. 원본 요청/응답, 상위 3개 후보, 명령을 저장합니다.

**이 부분은 현재 학교 버전의 실행 진입점 확인이 필요합니다.** [models.md](skill/synthesis-report/references/models.md)에 출처와 주의점을 마련했고, [result-contract.md](skill/synthesis-report/references/result-contract.md)에 통합 형식을 정했습니다. 에이전트가 학교의 실제 함수/API에 맞는 작은 실행·변환 코드를 추가하여 재현성을 완성합니다.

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
python scripts/solar_report.py --run-dir runs/celecoxib-001
```

여기까지는 API 요청을 보내지 않습니다. 미실행 단계가 남아 있거나 원본 연결이 없으면 보고서 요청 준비가 중단됩니다. 실제 실패/적용 불가를 기록한 경우에는 그 한계를 포함한 보고서를 준비할 수 있습니다. `ready_for_report`는 형식 확인이며 제출 가능 판정이 아닙니다.

## 6. Solar Pro 4가 본문 작성

학교에서 실제 사용하는 계정의 API 키를 **로컬 환경 변수 `UPSTAGE_API_KEY`에만** 설정합니다. 키를 이 파일, GitHub, 대화에 쓰지 않습니다. 스크립트가 `.env`를 자동으로 읽지는 않습니다.

```bash
python scripts/solar_report.py --run-dir runs/celecoxib-001 --execute --attempt v1
```

이 명령은 외부 API에 한 번 요청하므로 해당 계정의 API 사용량이 발생합니다. 공식 API 모델 `solar-pro-4`를 사용하고 전체 Skill과 보고서 규칙을 실제로 전달합니다. 요청·응답·모델 ID·해시와 본문을 `runs/celecoxib-001/report/v1/`에 보존합니다.

학교 게이트웨이에서 이름이 다르거나 날짜가 붙은 모델 ID를 반환하면 현재 코드는 그대로 채택하지 않습니다. 실제 Solar Pro 4임을 확인한 별칭 매핑을 코드와 근거에 기록합니다. 다른 모델로 자동 변경하지 않습니다. OpenCode 등에서 Solar Pro 4가 직접 Skill을 읽고 작성하는 경로도 가능하나 모델·하네스·Skill·입력 기록을 똑같이 남깁니다. 학교 OpenCode 버전을 확인하기 전에는 참고 저장소의 설정 파일을 그대로 복사하지 않습니다.

## 7. DOCX/PDF와 분량 확인

학교에 `python-docx`가 있는 문서 환경에서 실행합니다.

```bash
python scripts/render_report.py --markdown runs/celecoxib-001/report/v1/report.md --output runs/celecoxib-001/report/v1/report.docx --image-root runs/celecoxib-001
```

Word 또는 LibreOffice에서 PDF로 출력하고 20쪽 이내인지, 그림/표가 잘리지 않는지 확인합니다. 자동 DOCX 변환은 PDF 페이지 검사를 대신하지 않습니다. 최종 파일과 작성 기록을 검토한 뒤 `report/`에 넣습니다.

문체 수정은 Skill의 `references/report-rules.md` 수정 → `bundle` 재생성 → Solar `--attempt v2` 순서로 진행합니다. 합성 모델을 다시 돌릴 필요는 없습니다. 실제 결과가 바뀌었을 때만 해당 추론 결과를 새 실행으로 기록합니다.

## 8. 제출 전 재현

새 작업 폴더에서 저장소와 기록된 환경/체크포인트를 사용해 같은 입력을 처리합니다. 코드 커밋, 모델/stock/가중치 버전, 설정, raw 해시, Solar 응답 모델을 비교합니다. 확률적 모델이나 API는 문장·경로 순서가 항상 바이트 단위로 같지는 않으므로, 실행 재현과 원본 재사용 재현을 구분합니다.

추가점수는 기본 항목 뒤에 선택합니다. 하네스 비교는 `templates/harness_comparison.csv`, 양자·물성·3D 분석은 입력/출력/설정을 별도 보존합니다. 녹는점·끓는점만으로 용액 내 침전 여부를 확정하거나 한 3D 구조만으로 반응 수율을 단정하지 않습니다.
