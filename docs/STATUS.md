# 현재 진행 상태

기준일: 2026-12-14. 모델 설치 검증과 대상 물질 본실험 결과를 분리하고, 모델의 원본 출력과 화학적 판단을 각각 보존한다.

| 항목 | 상태 | 근거 및 한계 |
|---|---|---|
| 대상 물질 | Celecoxib 확정 | `inputs/celecoxib.json`; 주제 변경 없음 |
| AiZynthFinder | `INFERENCE_VERIFIED`; 대표 경로 부분 검토 | 기존 검색 tree 5개 재사용. 대표 경로 `AIz-R01-LITEXP`는 AI 검색 diketone 단계에 문헌 Claisen 단계를 확장한 경로이며 순수 AI 예측과 구분 |
| SynthEx | `PARTIAL_NO_VALID_COMPLETE_ROUTE`; 교수 안내에 따라 추가 호출 중단 | 자동 경로 검토 및 completion 결과는 있으나 신뢰 가능한 완전 경로 미확보. API 원본/실패 보존, 후속 시도 없음 |
| Parrot USPTO | `INFERENCE_VERIFIED` | 대표 경로 두 단계 CPU 추론, 단계별 15 후보 원본. 온도 예측 미지원 |
| ASKCOS v2 Context Recommender FP | `INFERENCE_VERIFIED` | 공식 예제 및 Celecoxib 두 단계 모두 HTTP 200, 각 상위 3개. [`ASKCOS_LOCAL.md`](ASKCOS_LOCAL.md), follow-on run과 raw manifest 참조 |
| Yield-BERT | `EXPLORATORY_RAW_ONLY` | 두 단계 출력은 표준화 값이고 반응 범위와 역정규화 통계 미확인. % 수율로 채택하지 않음 |
| DRFP / XGBoost | `PARTIAL_FINGERPRINT_ONLY` | 두 단계의 2048-bit 지문 생성. 보유 Buchwald–Hartwig 회귀기는 대상 반응과 범위가 달라 OOD |
| AI 예측 수율 | 미채택 | 유효성·도메인이 확인된 적용 가능 수율 모델 없음. 문헌 수율과 구분 |
| 문헌 비교 | 완료 | RSC 2021 DOI 10.1039/D0RE00346H; S01 100%, S02 90% isolated yield는 문헌 결과 |
| 추가 분석 | 부분 완료 | MOPAC v23.2.6 PM6/COSMO 6개 구조 계산을 기존 검증된 mopac.exe로 수행. 요청 GNORM=0.1 기준은 6개 모두 미달하여 부분 결과로 표시. EPI Suite·Discovery Studio 미설치·미실행 |
| Solar Pro 4 최종 보고서 | 미작성 | 통합 run evidence를 사용하여 이후 Skill 절차에 따라 작성 |

## ASKCOS 로컬 본실험

공식 저장소 revision `d3422bf7681d6dd62abec214ac2ddbb319d6031f`에서 전용 Ubuntu WSL2 CPU 환경을 구성했다. Python 3.8.17, TensorFlow CPU 2.7.4, RDKit 2020.09.5 환경에서 의존성 검사와 import를 통과했다. 공식 v2 체크포인트 archive의 SHA-256은 `128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc`이다. 공식 FP API의 모델 초기화가 GRAPH 가중치도 적재하지만 GRAPH 추론 endpoint는 실행하지 않았다.

공식 README 예제와 `AIZ-R01-S01`, `AIZ-R01-S02`가 각각 HTTP 200과 세 후보를 반환했다. 이는 추론 성공이지 화학적 조건 검증이나 수율 예측이 아니다. S01의 `Cl` 토큰과 비현실적으로 낮은 온도, S02의 문헌 온도와의 차이를 검토 기록했다. RDKit은 bare `Cl`을 implicit H를 가진 중성 HCl로 해석한다. 모델 역할 표시는 그대로 보존하며 chloride로 단정하지 않는다. 모델 score는 수율/성공확률이 아니고 Parrot 점수와 직접 비교하지 않는다. 상세 결과와 정확한 원본 경로는 [`ASKCOS_LOCAL.md`](ASKCOS_LOCAL.md), `runs/celecoxib-20261214-experiment01-askcos-local/`을 참조한다.

설치 전 C: 가용 공간은 207.43 GiB, 실행 후 199.20 GiB로 100 GiB 안전 기준을 유지했다. 실행 중 process tree 최대 RSS 3.766 GiB, Windows 가용 메모리 최저 표본 약 1.08 GiB였다. CPU 서비스는 순차 사용한다. 신규 WSL/Docker, 관리자 설치는 없었다.

## 결과 출처와 다음 단계

- 부모 run `runs/celecoxib-20261214-experiment01/`의 기존 ASKCOS blocked 기록을 변경하지 않았다. 실제 로컬 응답은 분리된 `runs/celecoxib-20261214-experiment01-askcos-local/`에 이어 붙였다.
- SynthEx 실패는 보존하고 추가 호출하지 않는다. 교수님 2026-12-14 안내에 맞춘다.
- 학교에서는 수업용 수율 체크포인트와 EPI Suite/Discovery Studio의 설치 여부를 확인한다. MOPAC 로컬 결과는 GNORM 미달을 포함해 검토한다. 노트북 ASKCOS 결과가 충분하면 학교에서 중복 호출하지 않는다.
- 보고서 작성 모델은 Solar Pro 4로 유지한다. 근거가 모이면 저장소 Skill을 읽혀 20쪽 이하 DOCX/PDF를 작성하고, 사람이 본문을 직접 수정하지 말고 Skill prompt를 조정한다.

## Experiment02 후속 분석 (2026-12-14)

- `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/EXPERIMENT02_REPORT.md`에 Yield-BERT scaler/domain 검토, DRFP 모델 범위, 온도·조건 비교, 구조 검산, MOPAC 결과를 정리했다.
- Yield-BERT USPTO milligram 체크포인트의 출력은 standardized regression values다. 체크포인트에 일치하는 split scaler와 학습 데이터가 확보되지 않아 역표준화하지 않았다. S01/S02 채택 AI 수율은 `null`이다.
- DRFP fingerprints are features; the available Buchwald–Hartwig regressor is out-of-domain for both route steps. No eligible broad-domain pretrained regressor was found in existing artifacts; no training or download was performed.
- MOPAC 23.2.6 PM6 `EPS=78.4` runs were carried out for Celecoxib, two Claisen starting materials, the diketone, sulfamidophenylhydrazine, and separately represented HCl. Only the verified `mopac.exe` was used. The alert-targeted `mopac-bz.exe` was not restored or executed. All six SCF calculations produced outputs, but none reached the requested final gradient norm ≤0.1 kcal mol⁻¹ Å⁻¹; treat geometries/descriptors as partial and do not present them as converged to that threshold.
- RDKit verified the target formula and InChIKey. MOPAC ARC atom order/count matched the input SDF for all six records. Figures and charge tables are in the Experiment02 analysis folder. EPI Suite and Discovery Studio remain school tasks; they were not installed or run.
- The follow-on manifest and bundle now identify the follow-on run. `ready_for_report` is a record-coverage flag only, not chemical validation or completed experiments. The final Solar Pro 4 report has not been written.
- On resume, free C: space was 199.14 GiB in the previous recorded check; the current observation is 198.72 GiB. No software or model checkpoint was downloaded during Experiment02; the space difference is not attributed solely to the MOPAC outputs.

### Updated next steps

- At school, check the course yield checkpoint and existing EPI Suite/Discovery Studio access. Do not rerun ASKCOS or Parrot: local target inference already exists. Review the MOPAC results with the unmet gradient criterion clearly stated; if the course requires tighter optimization, use a new school run with separately documented settings.

## Experiment03 보완 (2026-12-14)

- MOPAC `mopac.exe`, `mopac.dll`, `libiomp5md.dll`, `mopac-param.exe`, `mopac-makpol.exe`의 실행 직전 SHA-256을 이전 공식 릴리스 검증 해시와 다시 대조했다. BZ 파일은 해시/실행하지 않았다.
- 여섯 분자를 검증된 직전 ARC 최종 좌표로 재시작해 `BFGS`를 각 1회 실행했고, 이전 신뢰반경 종료를 보인 비-HCl 5개는 `EF LET DDMIN=0`을 각 2차이자 마지막 추가 시도로 실행했다. HCl은 MOPAC 이원자 최적화의 GNORM 예외를 고려해 두 번째 시도는 하지 않았다. 두 배치의 추가 계산 시간은 약 44초이며 60분 상한 이내다.
- 여섯 분자 모두 SCF 수렴 및 정상 종료를 보였지만 가장 낮은 GNORM도 기준 0.1보다 높다. Celecoxib 0.59832, 4-methylacetophenone 0.24989, ethyl trifluoroacetate 0.41486, β-diketone 0.50798, sulfamidophenylhydrazine 1.34845 kcal mol⁻¹ Å⁻¹; HCl 원 실행 출력은 1.80826이며 재시도하지 않았다. 어느 좌표도 완전 GNORM 수렴으로 표기하지 않는다.
- best ARC 좌표, 조건부 descriptor, 원자 전하, 비교표, 부분 상태 SDF 및 추가 figure는 `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment03/`에 있다. 생성된 2D 구조/반응 경로, 조건 비교표, AI 수율 상태표, GNORM 및 3D 미리보기는 RDKit/Matplotlib 결과이며 Discovery Studio 결과가 아니다.
- `AIz-R01-LITEXP`의 반응기작 설명은 일반 유기화학 해석과 문헌 반응 분류를 구별했다. 위치이성질체 선택성 및 단계별 100%/90%는 Scholtz & Riley RSC 2021 문헌 출처이며 AI의 기작/수율 출력이 아니다.
- Yield-BERT/DRFP 추가 다운로드나 모델 추론은 하지 않았다. AI 수율은 계속 null이며, 학교에서 확인할 checkpoint·scaler·반응 범위 요구를 `school_handoff/YIELD_CHECKPOINT_CHECKLIST.md`에 상세화했다.
- 학교 남은 작업은 교수님 체크포인트 검증, 기존 EPI Suite/Discovery Studio 사용, 필요한 경우의 MOPAC 추가 확인, OpenCode/pi/Feynman 하네스 설치/모델 확인이다. 완료된 AiZynthFinder/Parrot/ASKCOS를 반복하지 않는다. 통합 프롬프트는 `school_handoff/SCHOOL_START_PROMPT_KO.txt`.
- 보고서 준비는 기존 run을 재사용한다. `ready_for_report=true`는 기록 충족 여부일 뿐 화학적 검증/보고서 완성을 의미하지 않는다. Solar Pro 4 API를 호출하지 않았고 최종 보고서 본문도 작성하지 않았다.
- `scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`와 Solar 요청 파일 준비를 검증했다. Windows PowerShell shim을 거쳐 OpenCode `v2.5.1`을 확인하도록 `opencode_handoff.py version`을 보완했고 실제로 검증했다. 정확한 Solar Pro 4 provider/model ID는 `/models`에서 확인하지 않았다. 검증되지 않은 ID를 가장하지 않도록 immutable report handoff 생성은 보류했고, `runs/.../opencode/solar_pro4_request.md`에 요청을 준비했다.

## Experiment04 ? notebook work and explicit approval gates (2026-12-14)

- Existing Experiment03 results remain the source record; MOPAC was not rerun and the BZ executable remains prohibited. AiZynthFinder, ASKCOS FP and Parrot were not rerun; SynthEx remains closed at its documented failure.
- No new software, package, checkpoint or dataset was downloaded or installed. Free disk was 198.76 GiB.
- Yield-BERT outputs remain raw standardized values with accepted AI yields `null`; exact split/scaler and applicability to Claisen/pyrazole remain unavailable. DRFP/Buchwald?Hartwig remains out of domain.
- Public USPTO candidate metadata and checksums were inspected only; the three raw Parquet splits total 14,327,237 bytes and require explicit approval before download. Dataset/parent license labels need reconciliation. Existing environments contain the parser/training dependencies in a sequentially usable arrangement.
- EPA EPI Suite and BIOVIA Visualizer are not installed. Their official sizes/terms and limitations are in `analysis/experiment04/approval_queue.json`; the notebook is Windows 11 Home, which is outside the published BIOVIA 2023 SP1 client OS list.
- OpenCode v2.5.1 is installed and its model catalog lists Solar Pro 4 identifiers, but provider entitlement/cost was not verified and no API request was made. Pi and Feynman are absent. Exact lecture implementation is not present in the local project files.
- See `analysis/experiment04/EXPERIMENT04_REPORT.md`. Final report and Solar Pro 4 generation remain unperformed.


## Experiment05 — approved local yield-data audit and pending software gates (2026-12-14)

- Downloaded the pinned USPTO yield Parquet files and EPA EPI Suite v4.11 files to dedicated workspace folders; dataset size/hash checks passed. Raw dataset, installers, and local feature matrix are excluded from GitHub and handoff ZIP.
- All official USPTO split rows and labels are duplicated across train/validation/test. Official split metrics are unusable. A new train-only DRFP RandomForest exploratory holdout gives MAE 19.99 pp, RMSE 23.83 pp, R² 0.078 versus train-mean baseline MAE 20.95 pp, RMSE 24.83 pp, R² -0.001. S01/S02 accepted AI yields remain null.
- EPI installer is unsigned, EPA did not publish a checksum, and a fresh AhnLab scan result could not be confirmed; EPI was not extracted or run. Separate decision and a scan result are required.
- No BIOVIA registration/download, Pi/Feynman installation, or Solar Pro 4 model call was performed. See the Experiment05 report for reasons.
