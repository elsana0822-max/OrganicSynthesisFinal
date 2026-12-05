# 유기합성학 기말 프로젝트 작업 인계서

**대상: 세레콕시브(Celecoxib)**  
**기준일: 2026-12-05, 한국 시간**  
**문서 성격: 진행 기록과 후속 작업 안내. 최종 제출용 합성 보고서는 아님.**

이 문서는 오늘까지 사용자가 결정한 사항, ChatGPT가 준비하여 GitHub에 반영한 작업, 실제로 남은 실행을 다른 사람이나 AI에게 전달하기 위한 자료다. 본 인계서는 ChatGPT가 작성했다. 과제의 최종 보고서 본문은 별도로 Solar Pro 4가 Skill을 읽고 작성해야 한다.

## 1. 현재 위치와 최종 도착점

### 현재 상태를 한 문장으로

**세레콕시브를 대상으로 한 실행 전 준비와 코드 검증은 완료했으며, 실제 합성 경로·조건·수율 검토의 학교 실행과 Solar Pro 4의 최종 보고서 작성은 아직 진행하지 않았다.**

작업은 ChatGPT의 별도 작업 환경에서 파일을 작성·검사한 뒤, 사용자의 기존 GitHub 저장소에 올리는 방식으로 진행했다. 사용자 노트북에 원격 접속하거나 파일을 다운로드하거나 프로그램을 설치·실행한 것은 아니다. 새 GitHub 저장소를 만든 것도 아니다.

| 구분 | 현재 확인된 상태 |
|---|---|
| 프로젝트 | AI 신약 유기합성 기말 프로젝트 |
| 확정 대상 | 세레콕시브 1개. 사용자 요청 없이 후보 선정으로 돌아가지 않음 |
| GitHub 계정·저장소 | `elsana0822-max/OrganicSynthesisFinal` |
| 사용자 노트북 | 프로젝트 폴더 유무, OpenCode 실제 버전과 Solar 연결은 미확인. 이 대화에서 다운로드·설치하지 않음 |
| 학교 컴퓨터 | 수업 프로그램이 설치되어 있다는 사용자 설명이 있음. 버전·환경·가중치·서비스 주소는 아직 현장 확인 전 |
| GitHub 파일 | 47개, 331,402 bytes, 약 0.33MB. 모델 가중치·학습 데이터 없음 |
| 실제 예측 결과 | 없음. `runs/`에는 안내 파일만 있음 |
| 최종 보고서 | 없음. `report/`에는 안내 파일만 있음 |
| 오늘 검증 | 62개 오프라인 코드 테스트 통과. 실제 화학 모델·Solar 연결 성공을 뜻하지 않음 |

저장소: [OrganicSynthesisFinal](https://github.com/elsana0822-max/OrganicSynthesisFinal)  
이 문서의 기준 버전: [게시된 커밋 eb501bc](https://github.com/elsana0822-max/OrganicSynthesisFinal/commit/eb501bc0cec690d9904081aef0599a40abce73d6)

### 최종적으로 해야 하는 일

실제 환경에서 경로를 예측하고, 선택한 경로의 각 단계에 조건·수율 결과 또는 근거 있는 미산출 사유를 연결한다. 실제 구조 그림과 원본을 모은 다음 Solar Pro 4가 Skill을 읽고 종합 보고서를 작성한다. 그 본문을 DOCX/PDF로 변환해 최대 20쪽과 가독성을 확인하고, 재현용 파일과 최종 보고서를 GitHub에 정리하면 제출 단계에 도달한다.

**모든 예측이 성공해야만 끝낼 수 있는 과제는 아니다.** 실제 실패와 적용 한계를 정직하게 기록할 수 있다. 다만 아직 실행하지 않은 것을 실행 실패로 바꾸거나, 준비 파일만으로 과제를 완료했다고 표시해서는 안 된다.

<!-- PAGEBREAK -->

## 2. 과제의 필수 조건과 이미 결정된 범위

### 최종 제출물과 평가 기준

| 항목 | 과제에서 요구하는 내용 |
|---|---|
| GitHub | 물질 정보를 받아 경로 예측과 보고서 작성을 이어갈 Skill, 사용하는 코드, 모델 저장소 정보, 재현에 필요한 기록 |
| 보고서 | 합성 경로·합성 조건·수율을 정리한 최대 20쪽 DOCX/PDF. 자유 양식 |
| 필수 본문 | 대상과 선정 이유, 경로·조건·수율 결과, 모델 성능과 한계·실패, 결과를 취합한 합성에 관한 결론 |
| 정보 다양성 30점 | 경로·조건·수율 세 범주를 검토 |
| 가독성 30점 | 구조 정보를 이미지로 제시하고 단계별 조건·수율과 연결 |
| 재현성 20점 | Solar Pro 4가 업로드된 Skill을 읽고 보고서 작성. 교수자가 같은 Skill로 재현할 수 있도록 준비 |
| 추가점수 20점 | 동일 Skill의 하네스 비교, MOPAC, EPI Suite 물성, Discovery Studio 3D 등 선택적 추가 분석 |

Skill과 코드는 다른 AI가 만들 수 있다. 최종 본문은 Solar Pro 4가 작성해야 하며, 문체 수정은 본문을 사람이 고치는 대신 Skill의 프롬프트를 다듬어 Solar로 재생성한다. SynthEx 내부에서 Solar를 호출한 사실만으로 최종 보고서 작성 조건이 충족되지는 않는다.

**필수 조건으로 추가하지 않은 것:** 새로운 약물·합성법 발견, 제시된 여섯 모델의 전부 성공, 모든 추가점수 분석 수행, 다른 강의의 11pt 서식. `DeeplearningFinal`은 파일 구성만 참고했으며 그 강의의 BRAF·딥러닝 과제 조건을 가져오지 않았다.

### 대상 물질 입력

| 필드 | 기록된 값 |
|---|---|
| 이름 | Celecoxib / 세레콕시브 |
| 분자 형태 | 중성 모체, `neutral_parent` |
| PubChem CID | 2662 |
| 분자식 | C17H14F3N3O2S |
| InChIKey | `RZEKVGVHFLEQIL-UHFFFAOYSA-N` |
| 구조의 현장 검증 | 아직 미실행. 학교 RDKit으로 SMILES와 InChIKey 확인 필요 |

```text
CC1=CC=C(C=C1)C2=CC(=NN2C3=CC=C(C=C3)S(=O)(=O)N)C(F)(F)F
```

선정 이유는 구조와 합성 문헌을 확인할 수 있고, AI의 경로·조건·수율 적용 가능성을 문헌과 비교하며 전체 흐름의 재현성을 검토할 수 있다는 준비 메모다. 현재 문장을 최종 본문으로 확정하지 않았으며, 실제 결과와 함께 Solar가 최종 표현을 작성한다.

근거: [대상 입력 파일](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/inputs/celecoxib.json), [PubChem CID 2662](https://pubchem.ncbi.nlm.nih.gov/compound/2662), [과제 대조표](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/docs/REQUIREMENTS.md).

<!-- PAGEBREAK -->

## 3. 오늘 무엇을 했고, 어떤 방식으로 확인했는가

### 완료한 작업

| 작업 | 실제로 한 내용과 남긴 파일 |
|---|---|
| 강의·과제 대조 | 강의 3개의 관련 기준을 읽고 페이지별 반영 위치를 `docs/COURSE_ALIGNMENT.md`에 기록 |
| 문헌 자료 정리 | 1차 논문의 batch 두 단계 조건·분리수율·출처 위치를 JSON/CSV/BibTeX와 설명 문서로 정리 |
| Skill 보완 | 준비·학교 실행·보고서 작성 모드, 실패 구분, 모델 출처, 문체·그림·근거 규칙을 반영 |
| 모델 입출력 코드 | 공개 소스를 확인해 ASKCOS 요청/응답, Parrot TXT/CSV, 수율 검토 기록 도구 작성 |
| 증거 분리·누락 검사 | 문헌을 별도 스냅샷으로 보존하고 AI 결과로 섞이지 않도록 검사. 대표 경로의 단계·모델별 기록 누락 확인 |
| OpenCode 인계 | 버전별 Skill 설정 예시, 준비/보고서 프롬프트, 전체 근거 묶음, 세션·원문·해시 보존 도구 마련 |
| 코드 검증·게시 | 62개 테스트, 형식·링크·Skill 검사 후 기존 GitHub `main`에 반영하고 원격 파일 해시 확인 |

오늘의 게시 변경은 32개 파일에 걸친 추가·수정이다. 게시 후 저장소 전체는 47개 파일이다. 추론 결과를 미리 만들어 넣거나 최종 보고서를 대신 작성하지 않았다.

### 검증은 어디까지 했는가

코드 테스트는 임시 폴더의 시험 자료와 모의 응답으로 수행했다. 파일 연결, 실제 0%와 결측 구분, 범위 밖 수율 배제, 조건의 단위·역할 보존, 원본 누락, 덮어쓰기, 단계별 누락, 다른 모델·잘린 보고서 응답 거절 등을 검사했다.

실제 준비 파일을 복사한 별도 오프라인 검사에서는 문헌 첨부 후 전체 Skill·참고 지침·문헌 근거가 OpenCode 준비 요청에 들어가는지 확인했다. 이때 세 화학 단계는 계속 `not_run`이고, `ready_for_report=false`, 최종 `report.md` 미생성임을 확인했다.

검토 중 발견한 중첩 문헌 원본의 수율 입력 우회, 미실행 수율 검토에 숫자용 체크포인트 해시를 요구하던 문제를 수정했다. 수율의 실제 실행 입력과 AI 단계 사이 화학적 동일성은 현재 자동 증명하지 않는다는 한계도 문서화했다.

### 강의에서 특히 반영한 부분

- W13 4-7쪽: ASKCOS/Parrot 입력·출력과 온도·역할·점수의 의미.
- W13 10-16쪽: 학습 범위 안에서만 수율 채택, 단계별 top 3 조건, 원본/요약 분리, Skill에 모델별 입출력·주의·출처.
- 합성경로 자료 47·54-56쪽: 근거를 단 보고서 문단, replay와 실제 호출 구분, SynthEx 내부 Solar와 보고서 작성자 구분.
- 반응과 전자이동 자료 80쪽: 단계별 새 결합·작용기·전자 이동·형식전하·조건 역할 설명.

근거: [검증 기록](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/docs/VALIDATION.md), [강의 반영 내역](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/docs/COURSE_ALIGNMENT.md).

<!-- PAGEBREAK -->

## 4. 문헌 비교 자료와 모델 구성

### 준비된 문헌 경로

Scholtz와 Riley의 2021년 논문에서 batch 조건을 확인했다. 아래는 **문헌에서 보고된 결과**이며, 이 프로젝트의 AI 경로·예측 수율 또는 자체 실험 결과가 아니다.

| 문헌 단계 | 변환과 주요 조건 | 보고된 분리수율 |
|---|---|---:|
| LIT-SR2021-BATCH-S1 | 4-methylacetophenone + ethyl trifluoroacetate → 다이케톤. NaOEt, 무수 EtOH, 25°C, 3시간 | 100% |
| LIT-SR2021-BATCH-S2 | 다이케톤 + 4-sulfamidophenylhydrazine hydrochloride → 세레콕시브. 무수 EtOH, 80°C, 17시간 | 90% |

논문의 표·실험부 위치, 당량 기준, 반응 용매와 후처리 용매를 별도로 기록했다. Hydrazine hydrochloride는 이 비교 경로의 투입물이며 그 제조 수율을 두 단계에 합산하지 않았다. 논문의 flow 조건과 batch 조건도 섞지 않았다.

100%는 저자의 단계 분리수율 보고값이며 순도나 성공 확률이 아니다. AI 경로의 S1/S2와 번호가 같아도 같은 반응으로 자동 연결하지 않는다. 실제 반응물·생성물·염 형태·조건·수율 정의를 검토한 후 비교한다. 조건이 다른 문헌 수율과 예측값의 차이를 바로 모델 오차라고 부르지 않는다.

출처: [논문 DOI 10.1039/D0RE00346H](https://doi.org/10.1039/D0RE00346H), [문헌 상세 자료](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/literature/celecoxib_baseline.json).

### 사용할 모델과 준비 상태

| 역할 | 모델 | 현재 마련한 연결과 남은 확인 |
|---|---|---|
| 경로 우선 | AiZynthFinder | 실제 CLI를 호출하는 학교용 도구 준비. 학교 설정·stock·가중치로 실행 필요 |
| 경로 추가 비교 | SynthEx submission | 출처·실패/추론 기록 규칙 마련. 학교 진입점과 내부 LLM·도구 확인 필요 |
| 조건 | ASKCOS v2 FP | 단계별 요청 JSON, 직접 서비스 응답 파서 준비. 학교 서비스 확인 필요 |
| 조건 비교 | Parrot | 헤더 없는 반응 SMILES TXT, 공식 출력 CSV 파서 준비. 실제 설정·체크포인트 확인 필요 |
| 수율 | Yield-BERT / rxn_yields | 적용 범위·척도·실제 출력의 프로젝트 기록 도구 준비. 학교 추론 진입점 확인 필요 |
| 수율 | DRFP + 회귀 | 지문과 별도 학습된 회귀 모델을 구분. 실제 regressor·학습 범위 확인 필요 |
| 본문 작성 | Solar Pro 4 | OpenCode 전달/기록과 선택적 직접 API 도구 준비. 실제 모델 연결·작성 미실행 |

공개 코드에서 확인한 버전은 `config/model_sources.json`에 있다. **그 값을 학교에 설치된 버전으로 복사해서는 안 된다.** `model_io.py`는 입력 준비·출력 변환 도구이며 화학 모델을 직접 실행하지 않는다. 수율 검토 JSON은 프로젝트 전용 기록 규약이다.

근거: [모델 연결 안내](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/docs/MODEL_CONNECTIONS.md), [확인한 공개 소스 목록](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/config/model_sources.json).

<!-- PAGEBREAK -->

## 5. 실행에 걸어 둔 조건과 결과 처리 원칙

### 프로젝트 운영 설정

아래 수치 중 탐색·재시도·권장 분량은 작업 범위를 제한하기 위한 **현재 프로젝트 설정**이다. 교수님이 지정한 필수 수치로 설명하지 않는다. 과제에서 요구한 분량 상한은 20쪽이다.

| 설정 | 현재 값 |
|---|---|
| 기본 모드 / 무거운 작업 위치 | `prepare` / 학교 컴퓨터 |
| 경로 탐색 | 반복 상한 100회, 탐색 시간 120초, 최대 역합성 깊이 6 |
| 외부 실행 제한 | 로딩 등을 포함해 600초 |
| 비교할 경로 / 상세 검토 | 반환 경로 최대 3개 / 대표 경로 1개 |
| 조건 후보 | 모델별·단계별 상위 3개 |
| 조건 모델 ID | `askcos_context_recommender`, `parrot` |
| 수율 검토 모델 ID | `rxn_yields`, `drfp_regressor` |
| 재시도 | 자동 0회. 기록을 남긴 환경 수정 후 최대 1회 |
| 보고서 | Solar Pro 4, 한국어, 최대 20쪽. 12-16쪽은 구성 제안 |
| 노트북 원격 작성 | 기존 OpenCode/Solar 연결이 있으면 허용 |
| 문체 수정 | Skill 수정 후 새 작성 시도로 재생성. 화학 모델 재실행 불필요 |
| 추가 분석 | 하네스 비교·MOPAC·EPI·3D 모두 기본값 미실행, 선택 사항 |

노트북에서는 새 패키지·모델·데이터 다운로드, 학습, 로컬 화학 추론, GPU 계산을 진행하지 않는다. 브라우저의 파일 확인, 기존 Python의 작은 검사, 기존 OpenCode의 원격 모델 사용은 가능하다. 로컬 명령을 쓰려면 해당 프로젝트 파일이 실제 기기에 있어야 한다. 현재 그 폴더 유무는 확인하지 않았다.

### 상태를 정확히 구분

| 상태 | 뜻 |
|---|---|
| `not_run` | 아직 실행·검토하지 않음 |
| `ok` | 해당 범위의 실제 출력이 있음. 실험 성공을 뜻하지 않음 |
| `partial` | 출력은 있으나 일부 단계·모델·재현 기록의 한계가 있음 |
| `no_route` | 실제 탐색했지만 정해진 범위에서 경로가 반환되지 않음 |
| `failed_execution` | 실제 실행 중 오류. 원본 로그 필요 |
| `not_applicable` | 체크포인트 학습 범위를 확인한 결과 해당 반응에 적용 불가 |
| `blocked` | 설정·접근·선행 결과 부족으로 진행할 수 없음 |
| `unsupported` | 설치된 출력 형식 등을 현재 연결 코드가 지원하지 않음 |

경로가 없어서 조건 입력을 만들 수 없으면 하위 단계는 `blocked`로 기록한다. 조건 모델을 실행해 실패한 것처럼 쓰지 않는다. 수율의 범위 밖 또는 미확인은 숫자 대신 `null`과 근거를 남긴다. 실제 0%와 결측은 구분한다. 모델 점수는 수율·성공 확률로 바꾸지 않고, ASKCOS와 Parrot의 후보를 섞어 한 모델의 예측이라고 표시하지 않는다.

근거: [프로젝트 설정](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/config/project.json), [결과 형식](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/skill/synthesis-report/references/result-contract.md).

<!-- PAGEBREAK -->

## 6. 다음 담당자가 읽을 파일과 학교에서 할 일

### 먼저 읽을 순서

`AGENTS.md` → `README.md` → `config/project.json` → `skill/synthesis-report/SKILL.md` → `docs/STATUS.md`를 읽는다. 실행은 `SCHOOL_START.md`, 모델 연결은 `docs/MODEL_CONNECTIONS.md`, 노트북·보고서 작성은 `OPEN_CODE_START.md`를 따른다.

| 위치 | 역할 |
|---|---|
| `inputs/celecoxib.json` | 고정된 대상과 구조 출처, 선정 이유 메모 |
| `skill/synthesis-report/` | 실제 Skill과 모델 설명·결과계약·보고서 문체 규칙 |
| `literature/` | 문헌 JSON/CSV/BibTeX. AI 결과와 분리 |
| `scripts/` | 준비·경로 실행·조건 입출력·수율 기록·그림·Solar 전달·문서 변환 |
| `templates/` | 학교 환경·실패·반응 결과·하네스 비교 기록 양식 |
| `runs/<run-id>/` | 앞으로 생길 실제 입력·설정·원본·그림·작성 기록 |
| `report/` | 검토를 끝낸 최종 제출 파일 위치 |

### 학교 실행 순서

**1. 기존 환경 확인.** 학교의 현재 작업 폴더와 설치 환경부터 확인한다. Python/conda, 코드 버전, 실행 명령, AiZynthFinder stock/policy, ASKCOS 주소, Parrot 설정, 수율 체크포인트와 학습 범위를 기록한다. 재설치나 전체 디스크 재귀 탐색부터 시작하지 않는다. 미확인 값은 추측하지 않는다.

**2. 실행 폴더와 문헌 스냅샷 준비.** 아래 명령은 저장소 루트에서 기존 Python 3.10 이상으로 실행한다. 같은 ID가 있으면 덮어쓰지 말고 새 ID를 정한다.

```text
python scripts/project.py check
python scripts/project.py init-run --run-id celecoxib-001
python scripts/project.py attach-literature --run-dir runs/celecoxib-001 --source literature/celecoxib_baseline.json
```

**3. 경로 실제 실행.** `SCHOOL_CONFIG_PATH`를 확인한 학교 설정 파일 경로로 바꾼다. 원본 tree·stdout/stderr·설정을 보존한다.

```text
python scripts/run_aizynth.py --run-dir runs/celecoxib-001 --config SCHOOL_CONFIG_PATH --school
```

**4. 실제 경로에서 대표 경로 선택.** `R01`은 실제 반환된 ID로 바꾸고 선택 이유도 실제 근거로 쓴다. 경로가 없다면 이 명령을 억지로 진행하지 않는다.

```text
python scripts/model_io.py prepare --run-dir runs/celecoxib-001 --route-id R01 --selection-reason "실제 경로를 검토한 선택 근거"
```

이 명령은 각 단계의 ASKCOS JSON, Parrot TXT, ID 매핑, 미실행 실행기록 양식을 만든다. **모델 추론은 하지 않는다.**

<!-- PAGEBREAK -->

## 7. 학교 결과를 보고서 근거로 완성하기

**5. 조건 모델 호출과 가져오기.** 학교의 실제 Parrot CLI/ASKCOS 서비스를 확인하고 준비된 각 단계 입력으로 호출한다. 실행기록 양식의 `executed`, 종료코드, 실제 명령, 시각, 소스·체크포인트, 입력·출력 해시는 실제 실행 후에 채운다. `import-conditions`로 원본을 단계에 연결한다. 정확한 명령과 지원 형식은 `docs/MODEL_CONNECTIONS.md`에 있다.

ASKCOS v2 FP의 온도는 K로 보존하고 변환 시 원래 값과 식을 남긴다. 없는 agent 역할·amount 단위를 추정하지 않는다. Parrot 공개 USPTO 설정에서 제공하지 않은 온도·시간을 문헌값으로 채우지 않는다. 조건 후보의 화학적 적합성은 모델 순위와 별도로 검토한다.

**6. 수율 적용 범위 확인.** 실제 AI 단계의 반응·기질·선택 조건을 실제 체크포인트의 학습 범위와 대조한다. DRFP에는 별도 학습된 회귀 모델이 필요하다. 수업의 Buchwald-Hartwig 체크포인트를 다른 반응에 입력했다고 일반적인 수율 예측이 되는 것은 아니다.

범위 밖은 `out_of_domain/not_applicable/null`, 범위 미확인은 `unknown/blocked/null`로 이유와 근거를 남긴다. 범위 내에서 실제 수치가 있을 때만 원본·로그·출력 척도를 확인해 채택한다. 표준화된 출력은 해당 체크포인트의 학습 평균·표준편차로 역변환해야 한다.

현재 수율 도구는 `executed_input`과 저장된 반응의 화학 구조 동일성을 자동 검증하지 않는다. 학교 실행·추출 코드가 실제 입력, 조건 첨가 또는 표현 변환, 해당 원본 출력의 연결을 확인해야 한다. 확인한 공개 파서 버전과 학교 설치 버전도 구분한다.

**7. 구조 그림 생성.** 실제 SMILES와 RDKit을 이용한다. 생성형 이미지로 화학 구조를 대신 그리지 않는다. 경로·단계 ID를 그림과 조건·수율 표에 공통으로 쓴다.

```text
python scripts/draw_structures.py --run-dir runs/celecoxib-001 --school
python scripts/project.py bundle --run-dir runs/celecoxib-001
```

**8. 누락을 확인.** `report_coverage.missing`을 읽고 대표 경로의 모든 단계·계획 모델에 실제 결과 또는 구체적 미산출 근거가 있는지 확인한다. 문헌값을 넣어 누락을 없애지 않는다. `ready_for_report`는 기록 구조의 통과 여부이며 화학적 타당성·작성자 인증·제출 완료 판정은 아니다.

### 반드시 보존할 기록

- 실제 대상·설정·코드 커밋·실행 ID, 모델/stock/체크포인트의 확인값.
- 모델에 실제 넣은 입력, 실행 명령, 원본 응답·오류 로그, 해시.
- 조건 후보와 선택 근거, 수율의 적용 범위·척도·미산출 이유.
- 구조 그림과 생성 근거, 문헌 스냅샷과 단계 비교 근거.

API 키·인증 헤더·가중치·가상환경·대용량 데이터는 GitHub에 올리지 않는다. 큰 원본은 학교에 보존하고 필요한 추출본을 만들 때 원본 해시와 추출 방법을 기록한다. 불리한 결과만 제거해서는 안 된다.

근거: [학교 시작 안내](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/SCHOOL_START.md), [모델별 절차](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/docs/MODEL_CONNECTIONS.md).

<!-- PAGEBREAK -->

## 8. Solar Pro 4 작성부터 제출까지

### 노트북에서 가능한 작성

OpenCode는 작업 프로그램이고 Solar Pro 4는 연결된 제공자를 통해 선택하는 모델이다. OpenCode 설치만으로 Solar Pro 4 접근이 확인되지는 않는다. 기존 설치와 계정 설정을 유지하고 `opencode --version`, OpenCode의 `/models`에서 실제 버전·제공자·모델 ID를 확인한다. 지금 이 대화에서 사용자의 연결 상태를 확인한 것은 아니다.

실제 학교 결과와 구조 그림이 준비되면 노트북 또는 학교의 기존 OpenCode에서 Solar Pro 4로 본문을 작성할 수 있다. Solar 가중치를 노트북에 받는 방식이 아니다. 사용 가능한 원격 계정 연결과 모델 사용량 조건은 해당 환경을 따른다.

### 보고서 작성 절차

1. 실제 결과 폴더로 `opencode_handoff.py prepare --mode report`를 실행한다. 전체 Skill·참고 지침·설정·원본·문헌·그림 목록이 담긴 요청을 만든다.
2. 실제 Solar Pro 4를 선택한 새 세션이 그 요청을 읽고 같은 시도의 `report.md`를 작성하게 한다. 다른 모델에 본문 작성을 위임하지 않는다.
3. 실제 세션을 export하고 Skill 읽기, 응답 모델 메타데이터, 파일 쓰기 기록을 대조한다. `record`는 원문과 해시를 보존하며 자동으로 작성자를 인증하지 않는다.
4. 본문을 기계적으로 DOCX/PDF로 변환하고 구조식·표·한글·쪽 수를 확인한다. 문체가 어색하면 Skill을 수정하고 새 시도에서 Solar로 재생성한다.

```text
python scripts/opencode_handoff.py prepare --run-dir runs/celecoxib-001 --attempt opencode-01 --mode report --model "ACTUAL_PROVIDER/ACTUAL_SOLAR_PRO4_ID" --opencode-version "ACTUAL_VERSION"
```

위 `ACTUAL_...`는 자리표시자다. 그대로 실행하지 말고 실제 확인값으로 바꾼다. `--mode auto`는 미실행 또는 근거 누락이 있으면 준비 요청만 만들며 최종 보고서를 작성하지 않는다. 실제 실패를 기록한 보고서는 가능하지만 미실행을 실패로 바꾸지 않는다.

세션 내보내기는 v1 `opencode export SESSION_ID`, v2 `opencode session export SESSION_ID`다. 정확한 경로·원문 기록·변환 예시는 `OPEN_CODE_START.md`를 따른다. 직접 Upstage API는 선택 경로이며 기존 OpenCode 사용을 위해 새 키를 만들 필요는 없다.

### 제출 완료로 보기 위한 확인

- 대상과 선정 이유, 경로·단계별 조건·수율 또는 미산출 이유, 모델 성능·한계·실패, 종합 결론이 있다.
- 실제 구조 이미지가 존재하고 같은 단계의 조건·수율과 연결된다.
- 문헌 관측, AI 출력, 화학적 해석을 구분하고 원본·출처를 연결했다.
- Solar Pro 4가 해당 Skill과 자료를 읽고 본문을 작성한 기록을 보존했다.
- DOCX/PDF를 열어 최대 20쪽과 실제 배치를 확인했다.
- GitHub에 최종 보고서와 재현 파일을 정리하고, 확인한 환경·실행법을 기록했다.
- 동일 입력의 실제 재실행과 저장 원본을 이용한 보고서 재생성을 구분해 재현을 확인했다. 확률적 출력의 문장·경로 순서가 항상 같다고 보장하지 않는다.

근거: [OpenCode 시작 안내](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/OPEN_CODE_START.md), [보고서 작성 규칙](https://github.com/elsana0822-max/OrganicSynthesisFinal/blob/eb501bc0cec690d9904081aef0599a40abce73d6/skill/synthesis-report/references/report-rules.md).

<!-- PAGEBREAK -->

## 9. 다음 사람·AI에게 바로 전달할 요청문

### 공통 인계 요청문

```text
이 문서를 작업 인계 기준으로 읽고 유기합성 기말 프로젝트를 이어서 진행해줘.
저장소는 elsana0822-max/OrganicSynthesisFinal이고 대상은 세레콕시브로 확정했다.
기준 GitHub 커밋은 eb501bc0cec690d9904081aef0599a40abce73d6이다.
먼저 실제 최신 파일과 이 인계 시점 이후의 변경을 확인하고, 기존 작업을 덮어쓰지 마.
AGENTS.md, README.md, config/project.json, Skill, docs/STATUS.md를 읽어.
준비 파일과 코드 검사는 완료됐지만 실제 화학 모델 추론과 Solar 보고서는 아직 없다.
62개 테스트 통과나 문헌 표를 실제 모델 실행 결과로 표현하지 마.
이 대화에서는 사용자 노트북에 파일 다운로드나 프로그램 설치를 하지 않았다.
학교 프로그램 설치 완료는 사용자 설명이며 실제 환경·가중치·주소는 확인해야 한다.
대상 재선정, 새로운 합성법 발견, 전 모델 성공 같은 조건을 추가하지 마.
노트북에서는 새 설치·모델/데이터 다운로드·로컬 화학 계산을 진행하지 마.
학교에서는 기존 설치를 먼저 확인하고, 설정된 탐색·재시도 범위를 지켜 진행해.
실제 결과 또는 근거 있는 실패만 기록하고, 문헌값과 예측값을 분리해.
최종 본문은 실제 Solar Pro 4가 같은 Skill을 읽고 작성해야 한다.
문체는 본문을 직접 고치지 말고 Skill을 수정한 후 새 Solar 시도로 재생성해.
지금 사용할 수 있는 환경에서 다음 작업부터 실제로 처리하고 수행 범위를 기록해줘.
```

### 지금 노트북에서 준비 작업만 이어갈 때

```text
현재는 노트북 준비 모드다.
로컬 프로젝트 폴더가 있는지 먼저 확인하고 없으면 이미 있다고 가정하지 마.
prompts/LAPTOP_PREPARE.md와 synthesis-report Skill을 실제로 읽어.
기존 도구만 사용해 파일·자료·입출력 연결을 점검하고 새 설치·다운로드는 하지 마.
OpenCode의 실제 버전과 선택 가능한 Solar Pro 4를 확인할 수 있으면 기록해.
확인할 수 없는 계정·기기 상태는 미확인으로 남겨.
실제 추론 결과가 아직 없으므로 제출용 보고서 본문을 만들지 마.
```

### 학교에서 실제 실행을 시작할 때

```text
현재는 학교 컴퓨터다. SCHOOL_START.md의 기존 환경 확인부터 시작해.
실제 환경·명령·가중치·stock·서비스 주소를 기록하고 이미 있는 설치를 활용해.
새 실행 ID를 만들고 경로 → 각 단계 조건 → 수율 적용 가능성 검토를 진행해.
모델 입출력 형식이 확인한 공개 버전과 다르면 원본을 보존하고 연결 코드를 수정해.
경로가 없으면 하위 단계를 차단 사유로 기록하고 가짜 경로를 만들지 마.
성공할 때까지 반복하지 말고 설정된 예산과 기록된 재시도 1회 상한을 지켜.
```

### 이어받는 사람이 아직 확인해야 할 정보

실제 노트북 OpenCode와 로컬 프로젝트 폴더, 학교 환경 이름·모델 파일 위치·서비스 주소, 사용할 실제 체크포인트, Solar의 제공자·정확한 모델 ID·계정 접근, 제출 기한과 교수자의 별도 추가 지시는 이 기록에서 확정하지 않았다. 확인되지 않은 항목을 이미 준비되었다고 적지 않는다. 파일과 코드로 먼저 확인할 수 있는 부분을 처리한 후 꼭 필요한 정보만 사용자에게 묻는다.

<!-- PAGEBREAK -->

## 10. 출처·버전과 인계 시 주의사항

### 재현 기준

- GitHub 저장소: `elsana0822-max/OrganicSynthesisFinal`.
- 게시 기준 커밋: `eb501bc0cec690d9904081aef0599a40abce73d6`.
- 게시 파일 트리: `040eac1379d00b41d9c157e265a97ba88a4e5219`.
- 문서 작성 시점에 GitHub `main`이 위 커밋임을 다시 확인했다.
- 인계 문서 작성 시 프로젝트 코드나 실제 실행 결과를 추가 변경하지 않았다.

이 문서는 위 버전의 진행 상태를 보존한 기록이다. 이후 작업자는 최신 GitHub와 비교해 변경분을 확인해야 한다. 이전에 제공된 초기 `OrganicSynthesisFinal-preparation.patch`만으로 현재 상태를 복원하지 않는다. 최신 게시 파일을 기준으로 이어간다.

### 강의·과제 근거

1. 사용자가 대화에 제공한 「AI 신약 유기합성 기말 프로젝트」 안내.
2. 「w13_수율과_반응조건_코딩에이전트_활용_실습용 (1).pdf」, 21쪽. 조건·수율 모델, 적용 범위, 기록 및 Skill 요건.
3. 「03_합성경로_탐색과_해석_개선_v7.pdf」, 56쪽. 경로 해석, 프로프라놀롤 보고서 예시, 실패·재현·Solar 역할 구분.
4. 「02_반응과_전자이동_개선_v2.pdf」, 100쪽. 결합·전자 이동·조건 역할, 특히 79-80쪽의 보고서 해석 기준.

강의 원문은 공개 GitHub에 재업로드하지 않았다. 다음 담당자는 저장소의 대조표로 적용 기준을 확인할 수 있고, 원문 그림이나 상세 설명이 필요한 경우 사용자가 제공한 원본을 참고한다. 예시 물질의 수치와 가정값을 세레콕시브 결과로 가져오지 않는다.

### 모델 원본 저장소

| 역할 | 원본 |
|---|---|
| 경로 | [MolecularAI/aizynthfinder](https://github.com/MolecularAI/aizynthfinder) |
| 경로 비교 | [schwallergroup/synthex, submission](https://github.com/schwallergroup/synthex/tree/submission) |
| 조건 | [ASKCOS context_recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender) |
| 조건 비교 | [wangxr0526/Parrot](https://github.com/wangxr0526/Parrot) |
| 수율 | [rxn4chemistry/rxn_yields](https://github.com/rxn4chemistry/rxn_yields) |
| 반응 지문·수율 회귀 구성 | [reymond-group/drfp](https://github.com/reymond-group/drfp) |

OpenCode 및 Solar의 확인 자료: [OpenCode 모델](https://opencode.ai/docs/models/), [Skill 설정](https://opencode.ai/docs/skills/), [v1/v2 설정 호환](https://opencode.ai/docs/migrate-v1/), [Upstage 공식 API 안내](https://console.upstage.ai/docs/getting-started). 실제 설치 버전과 계정 연결의 증거는 해당 기기에서 별도로 남긴다.

### 다음 담당자가 특히 피해야 할 오해

1. GitHub에 파일이 있다는 사실을 노트북에 다운로드·설치됐다는 뜻으로 해석하지 않는다.
2. 코드 검증 완료를 실제 경로·조건·수율 예측 완료로 바꾸지 않는다.
3. 문헌의 두 단계와 100%·90%를 AI가 예측했다고 쓰지 않는다.
4. OpenCode 설치나 모델의 자기소개만으로 Solar Pro 4 작성 요건을 충족했다고 판단하지 않는다.
5. 실제 실패가 허용된다는 이유로 미실행을 실패 처리하거나 과제를 완료했다고 표시하지 않는다.

