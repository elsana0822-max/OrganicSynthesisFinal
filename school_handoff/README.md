# 학교 컴퓨터 실행 패키지

## 목적과 범위

이 패키지는 노트북에서 보존한 Celecoxib 대표 경로를 학교 컴퓨터로 전달합니다. 대표 경로는 AiZynthFinder R01과 문헌 기반 Claisen 선행 단계를 결합한 **혼합 경로**입니다. S01은 논문 단계이지 AiZynthFinder 예측이 아닙니다. S02는 모델의 역합성 연결을 문헌 경로와 대조했습니다. 경로·단계 식별자와 순방향 reaction SMILES는 `inputs/route_reactions.json` 및 `inputs/step_mapping.csv`를 사용하십시오.

노트북의 ASKCOS v2 FP 로컬 설치·추론 상태는 [docs/ASKCOS_LOCAL.md](../docs/ASKCOS_LOCAL.md)와 run 원본에서 확인하십시오. 이 학교용 요청 패키지는 로컬 실행이 막힌 경우의 대안입니다. 학교 endpoint·포트·버전은 담당자가 제공한 배포 정보로 확인하기 전에는 임의로 입력하지 마십시오. 요청 JSON 준비는 ASKCOS 실행을 의미하지 않습니다.

## 포함 파일

- `inputs/route_reactions.json`: 원본 raw tree 근거와 대표 경로 단계
- `inputs/AIZ-R01-S01.askcos.json`, `AIZ-R01-S02.askcos.json`: 단계별 상위 3 조건 요청
- `inputs/step_mapping.csv`: route/step ID와 Parrot·ASKCOS 입력 매핑
- `structures/`: Discovery Studio에서 열 수 있는 SDF/MOL 구조(생성 후 추가)
- `mopac/celecoxib.mop`: MOPAC 작업 입력 템플릿; 실제 MOPAC 계산은 미실행
- `scripts/`: 환경 확인, 학교 ASKCOS 실행 기록 및 결과 ZIP 수집 스크립트

## 학교에서 시작

`SCHOOL_START_PROMPT_KO.txt`를 에이전트에 제공하십시오. 학교 환경 목록 `templates/school_inventory.csv`에 실제 버전·경로·커밋·체크포인트를 기록하십시오. 추론 원본, 콘솔 출력, 종료 코드, 실행 날짜를 `results/` 아래 저장하십시오. 학교 endpoint가 알려지지 않으면 실행을 보류하고 담당자에게 확인하십시오.

MOPAC/EPI Suite/Discovery Studio 파일은 분석 준비 자료이며 해당 프로그램에서 실행한 결과가 아닙니다. EPI Suite 입력 구조는 `inputs/celecoxib.smi`를 사용합니다. 물성 계산값을 만들거나 분자구조만으로 고체·기체 상태를 단정하지 마십시오.
