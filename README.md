# OrganicSynthesisFinal

**AI 신약 유기합성 기말 프로젝트 · 대상 약물: 세레콕시브(Celecoxib)**

분자 정보를 입력받아 합성 경로를 탐색하고, 각 반응 단계의 조건·수율·한계를 모아 **Solar Pro 4가 보고서를 작성**하도록 준비한 프로젝트입니다. 제출물은 이 저장소와 **20쪽 이하 DOCX/PDF 보고서**입니다.

## 지금 시작하기

**전체 파일을 받은 경우:** [다운로드 묶음 안내](DOWNLOAD_GUIDE.md)를 먼저 읽습니다. 작업 인계서는 [PDF](docs/handoff/OrganicSynthesisFinal_Handoff_2026-12-05.pdf) 또는 [Markdown](docs/handoff/OrganicSynthesisFinal_Handoff_2026-12-05.md)으로 볼 수 있습니다.

1. **노트북:** [START_HERE.md](START_HERE.md)를 읽습니다. 문헌 비교 자료와 코드 준비가 끝나 있으며, 기존 OpenCode 사용은 [OPEN_CODE_START.md](OPEN_CODE_START.md)로 이어집니다.
2. **학교 컴퓨터:** [SCHOOL_START.md](SCHOOL_START.md)의 시작 프롬프트를 사용합니다. 기존 설치와 모델 파일부터 확인합니다.
3. **재현용 Skill:** [skill/synthesis-report/SKILL.md](skill/synthesis-report/SKILL.md)를 에이전트가 읽게 합니다.

로컬 모델 설치 검증과 별도로 Celecoxib 본실험을 수행했습니다. AiZynthFinder 경로 검토, Parrot 및 ASKCOS 조건 추론, Yield-BERT·DRFP 수율 적용 범위는 후속 run에 보존되어 있습니다. Yield-BERT 출력 척도를 복원할 데이터가 확보되지 않았고, DRFP의 보유 Buchwald–Hartwig 회귀 모델은 대상 반응과 범위가 달라 AI 수율은 채택하지 않았습니다. SynthEx는 제한된 Gemini 자동 실행에서 완전하고 화학적으로 타당한 경로를 만들지 못해 교수님 안내에 따라 추가 호출하지 않습니다. MOPAC 후속 재시도에서도 여섯 구조의 SCF/정상 종료는 성공했으나 GNORM 0.1 기준은 모두 미달해 최적화 결과는 부분 상태입니다. 보안 탐지 대상 BZ 프로그램은 계속 제외했습니다. EPI Suite와 Discovery Studio는 학교에 이미 설치된 경우에만 사용합니다. 최종 Solar Pro 4 보고서는 아직 작성하지 않았습니다. 현재 상태는 [docs/STATUS.md](docs/STATUS.md), Experiment02는 [`runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/EXPERIMENT02_REPORT.md`](runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/EXPERIMENT02_REPORT.md), Experiment03은 [`runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment03/EXPERIMENT03_REPORT.md`](runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment03/EXPERIMENT03_REPORT.md)를 확인합니다.

## 파일 안내

| 위치 | 용도 |
|---|---|
| `START_HERE.md` | 지금 노트북에서 할 일 |
| `OPEN_CODE_START.md`, `prompts/` | 기존 OpenCode 모델 선택, Skill 읽기, 준비/보고서 요청, 작성 기록 |
| `SCHOOL_START.md` | 이미 완료한 추론을 반복하지 않고 학교 잔여 작업을 확인하는 순서 |
| `literature/`, `docs/LITERATURE_BASELINE.md` | 출처를 확인한 문헌의 단계별 조건·수율; 모델 결과와 분리 |
| `docs/COURSE_ALIGNMENT.md` | 강의 페이지와 과제 요구사항을 반영한 위치 |
| `inputs/celecoxib.json` | 확인할 분자 구조, 식별자, 선정 이유와 출처 |
| `config/project.json` | 탐색 횟수·시간·보고서 분량 등 작업 범위 |
| `skill/synthesis-report/` | 재현용 Skill, 모델 설명, 결과 형식, 보고서 문체 지시 |
| `scripts/` | 준비 확인, 문헌 첨부, 경로 실행, 조건 입출력/수율 범위 기록, 그림, OpenCode 전달, 선택적 Solar API, DOCX 변환 |
| `config/model_sources.json`, `docs/MODEL_CONNECTIONS.md` | 변환 코드가 확인한 upstream 소스와 지원 입출력 형식 |
| `templates/` | 단계별 조건·수율, 실패, 학교 환경 기록용 빈 표 |
| `runs/` | 실행별 입력·설정·원본·결과·그림·Solar 작성 기록; 본실험 로컬 결과도 포함 |
| `report/` | 검토를 마친 제출용 DOCX/PDF를 둘 위치 |
| `docs/local_setup/` | 이번 Windows CPU 환경의 설치·예제 추론 기록과 재현 자료 |

## 모델 구성

| 역할 | 우선 진행 | 추가 비교 / 적용 가능성 확인 |
|---|---|---|
| 경로 | AiZynthFinder | SynthEx `submission` 브랜치 |
| 반응 조건 | ASKCOS context recommender | Parrot |
| 수율 | 학교 체크포인트의 학습 범위부터 확인 | Yield-BERT(`rxn_yields`), DRFP + 학습된 회귀 모델 |
| 보고서 본문 | **Solar Pro 4** | 다른 모델이 대신 쓴 글을 제출용으로 표시하지 않음 |

정확한 저장소 주소와 한계는 [모델 안내](skill/synthesis-report/references/models.md)에 있습니다. 여섯 저장소가 제시되었다는 이유로 여섯 모델 전부의 성공을 과제 조건으로 추가하지 않습니다. 수율 예측 가능 여부는 **실제로 나온 반응과 실제 체크포인트**를 확인한 뒤 판단합니다.

## 실행 범위

세레콕시브 한 물질로 진행합니다. 기본 경로 탐색은 100회 반복 또는 탐색 120초, 최대 깊이 6단계로 제한합니다. 이 수치는 프로젝트의 시작 설정이며 교수님이 지정한 조건은 아닙니다. 전체 로딩·실행 제한은 별도로 두며 성능 평가용 여러 반복 실험으로 확대하지 않습니다. 결과가 없으면 예산 내 탐색 실패로 기록합니다.

반환된 경로는 최대 3개까지 정리하고, 우선 1개 대표 경로의 각 단계를 조건·수율 검토에 연결합니다. 환경 오류를 고칠 수 있으면 수정 내용을 기록하여 한 번 재시도합니다. 후보 약물을 다시 고르거나 성공할 때까지 무한 반복하지 않습니다.

## 가벼운 확인 명령 — 선택 사항

이미 Python 3.10 이상이 있는 컴퓨터에서만 사용할 수 있습니다. 없으면 지금 설치할 필요가 없습니다.

```bash
python scripts/project.py check
```

준비·입출력 변환·OpenCode 전달 도구는 Python 표준 라이브러리를 사용합니다. 이미 검증된 노트북 CPU 모델 환경은 `C:\OrganicSynthesisWorkspace`에서 재사용할 수 있습니다. 검증된 로컬 MOPAC 바이너리로 PM6/COSMO 실험을 기록했고, EPI Suite·Discovery Studio는 학교 환경에서 확인합니다. 모델 가중치·학습 데이터·환경은 GitHub에 포함하지 않습니다.

## 결과를 읽는 원칙

- **미실행 / 실행 오류 / 경로 미발견 / 적용 범위 밖**을 구분합니다.
- 모델 점수는 모델이 정의한 점수로 보존합니다. 수율이나 실험 성공 확률로 바꾸지 않습니다.
- 문헌의 경로·조건·수율은 문헌 비교 자료로 표시합니다. AI가 예측한 결과 칸에 옮겨 적지 않습니다.
- 최종 보고서의 문체를 고칠 때는 Skill의 [보고서 규칙](skill/synthesis-report/references/report-rules.md)을 수정하고 같은 결과로 Solar를 다시 호출합니다.
- 구조 그림은 RDKit 등으로 실제 SMILES에서 만듭니다. 단계 ID로 반응 그림과 조건·수율 표를 연결합니다.

저장소 구성은 같은 계정의 [DeeplearningFinal](https://github.com/elsana0822-max/DeeplearningFinal)을 참고했습니다. 그 강의의 BRAF 분석·11pt 서식 등의 별도 조건은 가져오지 않았습니다.

### Experiment04 status

The laptop-first follow-up has completed source and environment checks only. Yield-BERT AI yields stay null, DRFP's available Buchwald?Hartwig model stays out of domain, and new USPTO data/software downloads are approval-gated. See `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment04/EXPERIMENT04_REPORT.md` and `approval_queue.json`.


## Experiment05 notebook update

The pinned USPTO yield subset was audited and a local-only exploratory DRFP RandomForest was evaluated. Official split leakage was detected; Celecoxib step yields remain `null`. EPI Suite files were downloaded for security review but not executed because the installer is unsigned and no publisher checksum or fresh antivirus scan result was available. See `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment05/EXPERIMENT05_REPORT.md`. Raw Parquet files, installers, and model weights are kept outside GitHub.
