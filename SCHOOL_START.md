# 학교 작업 시작 안내 — Celecoxib Experiment03

노트북에서 AiZynthFinder, Parrot, ASKCOS의 Celecoxib 경로/조건 추론은 완료되어 원본과 상위 후보가 저장되어 있다. 학교에서 이 세 모델을 다시 실행하지 않는다. SynthEx는 기존 실패 원본을 보존하고 교수님 안내에 따라 종료했다.

## 학교에서 남은 일

1. `school_handoff/scripts/check_school_environment.ps1`로 설치 여부만 확인하고, 실행 파일 경로·버전·환경·여유 공간을 기록한다. 기존 설치를 사용한다.
2. 강의에서 제공한 수율 모델·체크포인트를 확인한다. 실제 반응 범위에 맞고, 입력 형식 및 수율 척도·scaler가 확인될 때에만 S01/S02 실험 추론을 수행한다. 목록은 `school_handoff/YIELD_CHECKPOINT_CHECKLIST.md`.
3. 이미 설치된 EPI Suite에서 Celecoxib 녹는점/끓는점 예측을 시도하고 입력·버전·원본 출력을 저장한다. 미설치면 새 설치보다 학교 담당자의 안내를 받는다.
4. 이미 설치된 Discovery Studio Visualizer에서 `school_handoff/structures/celecoxib_route_structures_3d.sdf`를 열고 3D/CPK 표현과 정성적 입체 접근성을 기록한다. 이 판단은 한 conformer의 정성 분석이며 수율 예측이 아니다.
5. MOPAC 추가 검토가 필요할 때만 기존 설치와 안전 검사 결과를 확인한다. `mopac-bz.exe`는 사용하지 않는다. 노트북 PM6/COSMO 구조들은 모두 요청 GNORM 0.1 기준 미달인 부분 결과다.
6. 하네스 비교 점수를 추가할 경우 OpenCode, pi, Feynman의 설치/버전·사용 가능한 모델만 확인한다. 사용자 인증을 변경하거나 서로 다른 모델을 같은 모델로 표시하지 않는다.

## 실행할 요청

`school_handoff/SCHOOL_START_PROMPT_KO.txt`를 사용한다. 요청은 위 남은 작업만 다루고 기존 모델 결과를 다시 실행하지 않는다. ASKCOS endpoint/port/model version은 제공된 경우에만 기록한다.

## 입력 및 결과 수집

- 단계 SMILES 및 원본: `school_handoff/inputs/route_reactions.json`, `step_mapping.csv`
- 수율 체크: `school_handoff/YIELD_CHECKPOINT_CHECKLIST.md`
- 구조: `school_handoff/structures/`
- MOPAC 참고 입력: `school_handoff/mopac/celecoxib.mop` (현재 설정과 부분 수렴 이력을 함께 검토하고, 실행 필요성이 있을 때만 사용)
- 결과: 각 도구의 요청/응답, 전체 로그, 종료 코드, 날짜, 버전 및 출력 해시를 `school_handoff/results/`에 저장한다. 인증 키는 저장하지 않는다.
- 결과 ZIP: 결과가 기록된 뒤 `school_handoff/scripts/package_school_results.ps1` 실행. 기존 결과 ZIP을 덮어쓰지 않는다.

합성 AI 출력, 문헌 수율, 화학적 해석, 적용 불가 및 미실행 결과를 구분한다. 최종 보고서는 저장소 Skill을 읽은 Solar Pro 4가 작성한다. 문체 수정은 보고서 본문을 사람이 직접 고치는 대신 Skill 프롬프트를 고친 뒤 재생성한다.

## Experiment04 update

The outstanding work was reassessed for the current laptop. Do not rerun AiZynthFinder, ASKCOS or Parrot; SynthEx is closed; do not rerun MOPAC. The only candidate dataset and EPI Suite files remain pending explicit user approval. Discovery Studio Visualizer is not installed, and the current Windows 11 Home edition is outside the published Windows 10/11 Professional/Enterprise client list in the 2023 SP1 requirements. Use a supported school computer for that item unless a newer official compatibility statement is provided. Pi/Feynman are absent; do not install them before approval. Details and exact sources: `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment04/EXPERIMENT04_REPORT.md`.


## Experiment05 residual tasks

- Do not repeat AiZynthFinder, ASKCOS, Parrot, or SynthEx runs; their prior results remain in the existing run.
- Yield-BERT/DRFP provide no accepted Celecoxib step yields. Bring the exact course checkpoint, matching scaler/training split, and a license-cleared reaction yield dataset if the instructor provides one.
- EPI Suite installer/updates were downloaded to the laptop but not run: unsigned EXE, no official checksum, and no fresh scan confirmation. Do not run them until the user reviews the security evidence. Prefer a school-managed EPI Suite install.
- Confirm current free Discovery Studio Visualizer version and supported OS on a school workstation. No account was registered from the notebook.
- Confirm the exact Pi/Feynman projects from lecture slides before installing; no model calls were made.
