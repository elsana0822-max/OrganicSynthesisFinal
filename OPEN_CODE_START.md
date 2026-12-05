# 노트북에서 OpenCode로 시작하기

**노트북에 OpenCode와 이 저장소 폴더가 이미 있다면 지금 파일 점검과 준비 작업을
할 수 있다. 실제 모델 결과와 Solar Pro 4 연결이 준비되면 같은 노트북에서 보고서를
작성할 수 있다.** 합성 경로·조건·수율
모델의 가중치를 노트북에 받을 필요는 없다. 그 계산은 학교 컴퓨터에서 수행한다.

로컬 저장소 폴더가 없다면 지금 자동으로 clone하거나 다운로드하지 않고 GitHub에서
준비된 파일을 읽어도 된다. 아래 로컬 명령은 해당 폴더가 이미 있는 경우의 안내다.

OpenCode는 파일을 읽고 도구를 실행하는 프로그램(하네스)이고, Solar Pro 4는 연결된
제공자를 통해 선택하는 언어 모델이다. OpenCode가 설치되어 있다는 사실만으로
Solar Pro 4 연결이 확인되는 것은 아니다. 기존 학교·노트북의 provider와 인증 설정을
그대로 사용한다. [OpenCode 모델 선택](https://opencode.ai/docs/models/),
[제공자 설명](https://opencode.ai/docs/providers/)

## 1. 지금 할 일: 버전 확인과 준비 프롬프트

`OrganicSynthesisFinal` 폴더에서 터미널을 열어 먼저 실행한다.

```text
opencode --version
```

이 명령은 설치·업데이트·합성 계산 명령이 아니다. 나온 버전을 그대로 기록한다.
이 저장소를 준비한 ChatGPT 실행 환경은 사용자의 노트북과 다르므로, 여기서 사용자의
설치 버전이나 로그인 상태를 확인했다고 가정하지 않는다.

이어서 기존 OpenCode를 연다.

```text
opencode
```

OpenCode 안에서 `/models`를 열어 실제로 제공되는 모델을 본다. Solar Pro 4가 있으면
그 항목을 선택하고 **화면에 표시된 제공자와 모델 ID**를 남긴다. `Solar Pro`와
`Solar Pro 4`를 같은 이름으로 취급하지 않는다. 항목이 없다면 현재는 연결 미확인으로
남기고 파일 준비 작업을 계속한다. 기존 인증 설정을 지우거나 다른 모델로 제출용
보고서를 대신 작성하지 않는다. 공식 문서도 ID를 추측하지 말고 목록에서 선택하도록
안내한다. [모델 선택과 기본값 동작](https://opencode.ai/docs/models/)

준비 작업은 다음 한 문장을 OpenCode에 입력하면 시작할 수 있다.

```text
prompts/LAPTOP_PREPARE.md를 읽고 이 저장소의 세레콕시브 기말 프로젝트를 준비 모드로 점검해줘. synthesis-report Skill을 실제로 읽고, 설치·다운로드·화학 모델 실행 없이 지금 가능한 파일 준비 작업을 진행해줘.
```

이 요청은 기존에 선택된 원격 언어 모델을 사용한다. 합성 예측 모델을 노트북에서
구동하지 않는다. **아직 원문 추론 결과가 없으므로 제출용 보고서 본문은 만들지 않는다.**
준비 단계에는 최종 보고서와 같은 모델 제한을 강제하지 않지만, 보고서 작성 단계에는
반드시 Solar Pro 4를 선택해야 한다.

기존 Python이 있다면 가벼운 검사도 가능하다.

```text
python scripts/opencode_handoff.py check
```

Windows에서 이미 사용하는 명령이 `py`라면 `python` 대신 `py`를 사용한다.
Python이 없다면 지금 설치하지 않고 OpenCode의 파일 읽기 점검만 진행한다.
검사 성공은 파일 구성이 맞다는 뜻이며, 모델 실행 성공이나 화학적 타당성을 뜻하지 않는다.

## 2. Skill을 찾지 못할 때만 적용할 설정

원본 Skill은 `skill/synthesis-report/SKILL.md`다. Skill 이름은 `synthesis-report`이며,
본문에서 지시하는 참고 파일도 함께 읽어야 한다. 문법은 설치된 OpenCode 버전에 맞춘다.

| 확인한 버전 | 참고할 예시 파일 | 추가할 Skill 경로 형식 |
|---|---|---|
| OpenCode 1.x | `config/opencode.v1.example.json` | `"skills": {"paths": ["./skill"]}` |
| OpenCode 2.x | `config/opencode.v2.example.json` | `"skills": ["./skill"]` |
| 버전을 확인하지 못함 | 먼저 `opencode --version` 확인 | 버전을 추측해 설정하지 않음 |

두 예시에는 **Skill 위치만** 있다. 제공자·API 키·모델 ID는 넣지 않았다.
이미 프로젝트 루트에 `opencode.json` 또는 `opencode.jsonc`가 있다면 파일 전체를
덮어쓰지 말고 해당 Skill 경로만 기존 설정에 합친다. 이미 Skill을 찾는다면 변경하지 않는다.
설정이 없는 경우에만 해당 버전의 예시를 프로젝트 루트의 `opencode.json`으로 사용한다.
프로젝트 루트에서 OpenCode를 실행해야 `./skill`이 의도한 위치를 가리킨다.

OpenCode 2는 지원되는 기존 v1 설정을 읽어 호환 처리하므로, 지금 작업을 위해 기존 설정을
일괄 변환하거나 OpenCode를 업그레이드할 필요가 없다.
[공식 v1→v2 Skill 설정 설명](https://opencode.ai/docs/migrate-v1/#skills),
[v2 Skill 탐색](https://opencode.ai/docs/skills/),
[v1 Skill 탐색](https://opencode.ai/v1/docs/skills/)

## 3. 실제 결과가 모인 뒤: 보고서 요청 파일 만들기

학교 컴퓨터에서 실행한 원문 결과와 실패 로그를 `runs/<실행명>/raw/`에 보관하고,
`results.json`에 정리한다. 합성 경로는 단계 ID로 연결하고, 조건·수율도 같은 단계 ID에
연결한다. 실행하지 않은 단계를 실패로 바꾸거나 문헌값을 예측값으로 채우지 않는다.
구체적인 계산 순서는 `SCHOOL_START.md`를 따른다.

준비된 문헌 비교 자료는 `project.py attach-literature`로 실행 폴더에 연결할 수 있다.
문헌의 스냅샷이 함께 보관되며 예측값으로 변환되지 않는다.

```text
python scripts/project.py attach-literature --run-dir runs/celecoxib-001 --source literature/celecoxib_baseline.json
```

`opencode_handoff.py prepare`는 다음을 **로컬 파일 작업만으로** 수행한다.

- `project.py`의 현재 검사로 대상과 결과·원문 근거의 연결을 다시 확인한다.
- 전체 Skill, 전체 보고서 지침, 대상 정보, 실제 원문 근거, 파일 이름과 SHA-256을
  포함하는 `prompt.md`와 `report_bundle.json`을 만든다.
- 구조 그림 파일이 있으면 경로와 해시를 기록한다. 없는 그림을 만들거나 첨부했다고
  표시하지 않는다.
- 버전과 요청 모델 ID를 기록하며, 실제 실행 모델이 검증됐다고 표시하지 않는다.
- 이미 존재하는 시도 폴더를 덮어쓰지 않는다.

다음은 **인수 형식을 보여주는 예시**다. `ACTUAL_PROVIDER/ACTUAL_SOLAR_PRO4_ID`와
`ACTUAL_VERSION`은 1단계에서 확인한 실제 값으로 바꾼다. 실행명도 실제 폴더 이름으로
바꾼다. 자리표시자를 그대로 쓰면 실행을 거부한다.

```text
python scripts/opencode_handoff.py prepare --run-dir runs/celecoxib-001 --attempt opencode-01 --mode report --model "ACTUAL_PROVIDER/ACTUAL_SOLAR_PRO4_ID" --opencode-version "ACTUAL_VERSION"
```

기본 모드 `--mode auto`에서는 미실행 단계가 남아 있으면 **준비·분석용 요청**을 만든다.
이 경우 보고서 작성은 금지된다. `--mode report`는 미실행 단계가 있으면 요청 생성을
거부한다. 실제 실행 실패·적용 불가·차단 사유가 모두 기록된 경우에는 실패를 포함한
보고서를 작성할 수 있다. 여기서 “준비됨”은 결과 기록의 구조 검사이며 실험적 검증이 아니다.

생성되는 파일은 다음과 같다.

| 파일 | 역할 |
|---|---|
| `runs/<실행명>/opencode/<시도명>/prompt.md` | OpenCode에 읽힐 전체 요청 |
| `report_bundle.json` | 당시 대상·지침·모델 결과·근거 스냅샷 |
| `handoff_manifest.json` | 버전, 요청 모델, 입력·그림·요청 파일 해시 |
| `author_review.template.json` | 세션의 실제 모델·Skill 읽기·본문 작성 기록 검토 양식 |

이 명령은 OpenCode를 시작하거나 API를 부르지 않는다. `version` 하위 명령을 사용한
경우에만 설치된 `opencode --version`을 최대 5초 동안 실행한다.

## 4. Solar Pro 4에 보고서 작성 맡기기

보고서용 새 OpenCode 세션에서 `/models`를 열어 **실제 Solar Pro 4 항목**을 선택한다.
기본 모델 설정만 믿지 않는다. OpenCode 공식 문서는 설정된 기본 모델이 사용 불가할 때
다른 사용 가능한 모델로 선택이 바뀔 수 있음을 설명한다.
[모델 기본값](https://opencode.ai/docs/models/#defaults)

`prompts/REPORT_IN_OPEN_CODE.md`의 짧은 요청을 사용하여 방금 생성한 `prompt.md`를
읽게 한다. Solar Pro 4가 실제 Skill과 결과를 읽고 같은 시도 폴더에 `report.md`를
작성하도록 한다. 모델에게 보고서 본문 작성을 다른 모델로 위임시키지 않는다.

Upstage 공식 직접 API의 현재 예시 ID는 `solar-pro-4`다. 수업 환경이나 학교의 중계
서버가 다른 별칭을 표시할 수 있으므로 이 ID를 기존 OpenCode 설정에 억지로 넣지 않는다.
`solar-pro4-260806`처럼 수업에서 쓰는 ID를 사용한다면 실제 선택 ID와 해당 별칭이
Solar Pro 4를 뜻한다는 설정·수업 근거를 함께 남긴다. 공개 API ID와 OpenCode의
`provider/model` 표기는 서로 같은 필드가 아니다.
[Upstage 공식 예시](https://console.upstage.ai/docs/getting-started),
[OpenCode 모델 ID와 제공자 매핑](https://opencode.ai/docs/providers/#models)

## 5. 실제 작성 모델과 원문을 기록하기

**“나는 Solar Pro 4다”라는 답변은 실행 정보가 아니다.** 이 문장은 어떤 언어 모델도
작성할 수 있다. `/models`의 선택 기록과 함께 실제 보고서 작성 세션을 export하여,
응답의 모델 메타데이터와 Skill 읽기·보고서 파일 쓰기 기록을 확인해야 한다.

세션 목록에서 보고서 작성에 사용한 세션 ID를 찾는다.

```text
opencode session list
```

아래 명령의 `SESSION_ID`와 실행 폴더를 실제 값으로 바꾼다. **버전에 맞는 명령 하나만**
사용한다. 같은 이름의 원본 export가 있으면 새 이름으로 보관한다.

| 버전 | 세션 JSON 보관 명령 |
|---|---|
| v1 | `opencode export SESSION_ID > runs/celecoxib-001/opencode/opencode-01/session.export.json` |
| v2 | `opencode session export SESSION_ID > runs/celecoxib-001/opencode/opencode-01/session.export.json` |

버전별 공식 명령: [v1 export](https://opencode.ai/v1/docs/cli/#export),
[v2 session export](https://opencode.ai/docs/cli/commands/#session).
`auth export`는 인증정보 내보내기 명령이므로 이 작업에 사용하지 않는다.
구형 Windows PowerShell에서 리디렉션한 JSON이 UTF-16으로 저장되면 UTF-8로 저장한
사본을 사용한다. UTF-8 파일로 읽히는지는 아래 기록 명령이 검사한다.

```text
python scripts/opencode_handoff.py record --handoff-dir runs/celecoxib-001/opencode/opencode-01 --session-export runs/celecoxib-001/opencode/opencode-01/session.export.json
```

이 명령은 당시 입력과 요청의 해시를 다시 확인하고, `report.md`와 export 파일의
해시를 `provenance.json`에 남긴다. 준비 이후 Skill·근거·그림이 변경됐다면 새 시도를
만들도록 중단한다. **이 명령은 export JSON을 읽었다는 이유만으로 작성 모델을 인증하지
않는다.** v1/v2 공통의 안정된 export 스키마를 가정하지 않아
`authorship_verified: false`, `submission_ready: false`를 유지한다.

실제 기록을 열어 다음을 대조한다.

1. 보고서를 작성한 assistant 응답의 제공자·모델 메타데이터가 선택한 Solar Pro 4와
   일치하는가? 표시용 별칭이면 모델 매핑 근거가 있는가?
2. 같은 세션에서 지정한 Skill·보고서 요청 파일을 읽었는가?
3. 같은 세션의 파일 쓰기 기록이 저장된 `report.md`를 작성했는가? 다른 모델로 전환되거나
   다른 모델에 본문 작성을 위임한 기록은 없는가?
4. 생성 이후 본문을 직접 수정하지 않았는가? 보관한 원문과 최종 변환 입력이 같은가?

`author_review.template.json`은 이 대조 결과를 남기는 양식이다. 확인하지 않은 항목은
미확인으로 둔다. 모델 식별 정보가 export에 없거나 본문 작성과 연결되지 않으면 작성자
검증은 미완료다. JSON 안의 요청 프롬프트나 본문의 모델 이름은 증거로 사용하지 않는다.
공유할 세션에 불필요한 인증정보나 개인 정보가 포함되었는지도 확인한다.

## 6. DOCX/PDF 변환과 문체 수정

Solar Pro 4가 만든 `report.md`의 내용은 그대로 두고 변환한다.
`python-docx`가 이미 설치된 환경에서 다음을 실행할 수 있다.

```text
python scripts/render_report.py --markdown runs/celecoxib-001/opencode/opencode-01/report.md --output runs/celecoxib-001/opencode/opencode-01/report.docx --image-root runs/celecoxib-001
```

필요한 라이브러리가 노트북에 없다면 이 변환도 학교 컴퓨터에서 한다. DOCX/PDF에서
구조식과 화살표·조건·수율 표가 읽히는지, 최대 20쪽인지 실제로 확인한다.
문체가 어색하면 `skill/synthesis-report/references/report-rules.md` 등 Skill의 지침을
수정하고, 새 시도 이름으로 요청을 생성하여 Solar Pro 4가 다시 작성하게 한다.
직접 본문을 고쳐서 최종 보고서로 제출하지 않는다.

이 안내는 OpenCode 사용 경로를 위한 것이다. `scripts/solar_report.py`의 직접 API
경로는 별도 선택지이며, 이미 연결된 OpenCode로 작업하기 위해 새 API 키를 만들 필요는 없다.

확인 기준일: 2026-12-05. 실제 실행 버전과 모델 연결 상태는 사용 기기에서 기록한다.
