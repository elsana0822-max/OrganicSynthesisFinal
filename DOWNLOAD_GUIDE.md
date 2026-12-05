# 다운로드 묶음 안내

**전달받은 전체 ZIP 하나만 다운로드하면 됩니다. 인계서 PDF와 Markdown을 따로 받을 필요는 없습니다.** 압축을 풀면 이 프로젝트의 코드·Skill·설정·문헌 정리 자료와 인계서가 한 폴더에 모입니다.

## 처음 열 때

1. ZIP을 원하는 위치에 저장하고 압축을 풉니다. 이미 작업 중인 폴더가 있다면 덮어쓰지 말고 새 폴더에 풉니다.
2. 압축을 푼 `OrganicSynthesisFinal` 폴더 안에서 이 안내를 읽습니다. GitHub의 Download ZIP을 사용했다면 폴더 이름에 브랜치명이나 커밋이 붙을 수 있습니다.
3. 전체 진행 상황은 아래 인계서에서 확인합니다.

| 목적 | 읽을 파일 |
|---|---|
| 사람이 진행 상황을 읽을 때 | [인계서 PDF](docs/handoff/OrganicSynthesisFinal_Handoff_2026-12-05.pdf) |
| 다른 AI에게 작업을 넘길 때 | [인계서 Markdown](docs/handoff/OrganicSynthesisFinal_Handoff_2026-12-05.md). 9절에 바로 사용할 요청문이 있습니다. |
| 노트북에서 준비를 이어갈 때 | [START_HERE.md](START_HERE.md), [OPEN_CODE_START.md](OPEN_CODE_START.md) |
| 학교에서 실제 예측을 시작할 때 | [SCHOOL_START.md](SCHOOL_START.md) |

Markdown은 `.md`로 끝나는 텍스트 문서입니다. 기존 메모장·편집기나 GitHub에서 읽을 수 있으며 별도 프로그램을 설치할 필요는 없습니다.

다른 AI에는 인계서와 함께 이 프로젝트 폴더 또는 [GitHub 저장소](https://github.com/elsana0822-max/OrganicSynthesisFinal)를 제공합니다. 작업 전에 `AGENTS.md`, `README.md`, `config/project.json`, `skill/synthesis-report/SKILL.md`, `docs/STATUS.md`를 읽게 합니다. Skill은 주변 코드·입력·설정과 함께 사용하므로 해당 파일 하나만 떼어 옮기지 않습니다.

## 현재 단계와 사용 범위

- 대상은 **세레콕시브**입니다. 준비 파일과 코드 검증은 완료했고, 실제 화학 모델 예측과 Solar Pro 4의 최종 보고서 작성은 아직 진행 전입니다.
- ZIP 다운로드와 압축 해제는 작은 프로젝트 파일을 복사하는 작업입니다. 프로그램 설치·모델 다운로드·계산을 자동 실행하지 않습니다.
- 노트북에서는 문서·코드 확인과 기존 도구를 이용한 준비를 진행합니다. 새 설치·모델 가중치/데이터 다운로드·로컬 화학 계산은 학교 컴퓨터에서 진행합니다.
- 학교의 실제 결과 또는 근거 있는 실패 기록을 모은 뒤 Solar Pro 4가 Skill을 읽고 제출용 본문을 작성해야 합니다. 인계서는 제출용 합성 보고서가 아닙니다.
- 모델 가중치·데이터셋·실제 인증키·가상환경·강의 원문은 이 프로젝트 묶음에 포함하지 않습니다. 강의 적용 기준은 `docs/COURSE_ALIGNMENT.md`에 정리되어 있습니다.

## 버전과 인계 기록

인계서의 **47개 파일 및 커밋 `eb501bc0cec690d9904081aef0599a40abce73d6`**은 인계서 작성 당시의 기록입니다. 그 뒤 인계서 두 파일, 이 안내와 README 링크를 추가했으므로 묶음의 파일 수와 GitHub 최신 커밋은 달라질 수 있습니다. 원본 인계서는 당시 진행 상태를 보존하기 위해 그대로 두었습니다.

ChatGPT에서 전달한 ZIP에는 `PACKAGE_INFO.json`이 함께 있으며, 실제 묶은 GitHub 커밋과 각 파일의 해시를 기록합니다. GitHub 자체 Download ZIP에는 이 별도 포장 기록이 없습니다. 어느 경로로 받았든 ZIP은 파일 묶음이며 Git 이력·원격 연결이 설정된 클론은 아닙니다. 이어받는 AI는 `git pull`이 가능한 폴더라고 가정하지 말고 현재 폴더 상태부터 확인해야 합니다.

이전의 초기 준비용 patch를 다시 적용할 필요는 없습니다. 이 묶음 또는 이후의 최신 GitHub를 기준으로 이어가면 됩니다. GitHub가 나중에 수정되어도 내려받은 ZIP은 자동 갱신되지 않으므로, 다음 작업을 시작할 때 변경 사항을 확인합니다.
