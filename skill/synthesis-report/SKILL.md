---
name: synthesis-report
description: 분자 이름 또는 SMILES를 받아 합성 경로, 단계별 반응 조건, 수율의 적용 가능성과 실패를 기록하고 Solar Pro 4로 한국어 보고서를 준비한다. 유기합성 기말 프로젝트의 준비, 학교 컴퓨터 예측 실행, 원본 결과 정리, 구조 그림 및 20쪽 이하 DOCX/PDF 보고서 재현에 사용한다.
---

# 합성 경로와 보고서 준비

이 Skill은 프로젝트 저장소의 일부이다. 저장소 루트에서 명령을 실행하라. `inputs/`, `config/`, `scripts/`, `runs/`를 함께 사용하라. Skill에 특정 약물의 결과를 하드코딩하지 말라.

## 모드와 입력 결정

## 현재 로컬/학교 실행 범위

- 기존 검증된 노트북 CPU 환경에서 AiZynthFinder, SynthEx, Parrot, Yield-BERT, DRFP를 실행할 수 있다. 모델 환경은 기존 것만 재사용하고 하나씩 실행한다.
- ASKCOS Context Recommender와 MOPAC, EPI Suite, Discovery Studio는 학교 환경에서만 실행한다. 학교 서버 주소·포트·버전은 확인된 정보만 사용한다.
- 모델 설치 검증 결과와 물질 본실험 결과를 다른 디렉터리와 상태로 기록한다. `INFERENCE_VERIFIED`는 setup 예제 검증이고 과제 물질의 추론 완료를 뜻하지 않는다.
- Colab, 노트북, 학교에서 생성된 원본은 각각 출처를 명시한다. 원본이 없는 실행은 수행 여부를 추정하지 않는다.
- SynthEx의 목표 구조 전용 자동 탐색과 기존 경로·문헌을 준 guided 실행은 분리한다. ReactionJSON 검증과 화학적 경로 검토를 통과하지 않은 연결을 합성 경로로 채택하지 않는다. Completion의 stock solved 표시는 반응 경로 완성의 증거가 아니다.
- 수율 체크포인트마다 데이터·반응 범위·기질·조건·출력 척도를 확인한다. 범위 밖 또는 범위 불명 출력은 별도 raw 탐색 자료이며 유효한 수율로 보고하지 않는다.

1. `config/project.json`, 대상 입력 JSON, `docs/STATUS.md`를 읽어라. 기본 예시는 세레콕시브이며 사용자 요청 없이 후보를 다시 고르지 말라.
2. 이름만 입력받으면 신뢰할 수 있는 구조 데이터베이스에서 구조를 확인하고 출처와 분자 형태를 기록하라. 염·수화물·입체이성질체가 모호하면 그 부분만 확인하라. 이미 정해진 구조를 다시 질문하지 말라.
3. 다른 물질은 `inputs/<target-id>.json`으로 만들고 `project.py`의 `--target` 옵션을 사용하라. 과제의 실제 대상 변경은 사용자 지시에 따라라.
4. **prepare**, **local-run**, **school-run**, **report**를 구분하라. 이미 검증된 노트북 CPU 환경의 추론은 허용한다. ASKCOS·MOPAC·EPI Suite·Discovery Studio는 실제 설치가 확인된 학교 환경에서만 사용한다.
5. 기존 환경과 체크포인트를 먼저 확인하고 모델을 순차 실행하라. 새 대규모 설치·재학습·데이터셋 다운로드를 하지 말라. 대상은 Celecoxib로 유지하고 사용자 지시 없이 변경하지 말라.
6. 최종 본문은 Solar Pro 4가 이 Skill을 읽고 작성해야 한다. setup 검증, 본실험 추론, 원격 SynthEx 호출, 보고서 작성은 서로 다른 실행으로 기록하라.

## 준비 확인

```bash
python scripts/project.py check
python scripts/project.py init-run --run-id celecoxib-001
```

Python이 이미 있는 경우에만 실행하라. 첫 명령은 입력 형식만 검사한다. 두 번째는 **모두 미실행인 빈 기록**을 만든다. 같은 실행 ID를 덮어쓰지 말라. 다른 입력에는 `--target inputs/<target-id>.json`을 추가하라.

`OPEN_CODE_START.md`의 기존 모델 연결과 Skill 읽기 절차를 사용하라. OpenCode 설치 여부만으로 Solar Pro 4를 사용할 수 있다고 단정하지 말라. `/models`에 실제로 표시되는 모델과 제공자를 확인하되 기존 인증·설정을 덮어쓰지 말라.

세레콕시브 입력에는 확인한 문헌 비교 자료 `literature/celecoxib_baseline.json`을 사용한다. 실행 폴더가 생긴 후 `python scripts/project.py attach-literature --run-dir runs/<run-id> --source literature/celecoxib_baseline.json`으로 별도 문헌 스냅샷을 붙인다. 다른 물질에는 해당 물질의 문헌을 확인하라. 문헌 첨부로 예측 상태를 완료 처리하지 말라.

## 학교에서 환경 확인

`SCHOOL_START.md`와 [모델별 실행·한계](references/models.md)를 읽어라. 기존 환경, 실제 실행 명령, 코드 커밋, 체크포인트, 학습 데이터 범위를 `templates/school_inventory.csv` 형식으로 기록하라. 가중치 해시는 학교에서 계산하라. 미확인 버전이나 학습 범위를 추측하지 말라.

AiZynthFinder 실행 도구와 `scripts/model_io.py`의 ASKCOS·Parrot 입출력 변환, 수율 적용 범위 기록 도구를 제공한다. [연결 안내](../../docs/MODEL_CONNECTIONS.md)와 `config/model_sources.json`에 확인한 upstream 소스와 실제 지원 형식을 기록한다. 이는 학교의 설치 버전과 실제 추론 연결 검증을 대신하지 않는다. SynthEx와 수율 회귀의 실제 진입점도 학교에서 확인하라. 기존 환경을 확인하지 않고 설치하거나 가짜 추론으로 대체하지 말라. 연결 미확인은 실행 실패가 아니다.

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
2. `scripts/model_io.py --help`? ?? ??? ?? ??? ?? ???? ??? ????. ?? ?? Parrot? ??? CPU ???? ??? ? ??. ?? ASKCOS? ?? endpoint?port?version? ??? ? ????. ?? ??? ??? ?? 3? ??? ???? ???? ?? ????????? ??? ???.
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
