# ASKCOS v2 Context Recommender — 로컬 설치 및 본실험

Experiment02 후속 조건 비교와 온도 환산 검산은 `runs/celecoxib-20261214-experiment01-askcos-local/analysis/experiment02/EXPERIMENT02_REPORT.md` 및 `askcos_literature_temperature_comparison.png`에 기록했다. 원본 Kelvin을 보존하고 `°C = K − 273.15`로 변환했다. RDKit 2023.09.6은 모델의 bare `Cl` SMILES를 중성 HCl 표현(암묵적 H 1개)으로 해석한다. 원본 역할을 보존하고 chloride `[Cl-]`로 바꾸어 부르지 않는다. AI 출력은 문헌 조건이나 실험 검증과 별도다.

업데이트: 2026-12-14. 공식 v2 FP endpoint를 기존 Ubuntu WSL2의 CPU 환경에서 실행했다. 공식 README 예제와 Celecoxib 대표 경로의 두 반응 모두 HTTP 200, 조건 후보 3개를 반환했다. 이 기록은 모델 출력과 화학적 검토를 구분하며 Solar Pro 4 최종 보고서는 작성하지 않는다.

## 출처와 설치

- 공식 저장소: [mlpds_mit/askcosv2/context_recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender), revision `d3422bf7681d6dd62abec214ac2ddbb319d6031f`. 공식 안내는 [standalone deployment 문서](https://askcos-docs.mit.edu/guide/4-Deployment/4.2-Standalone-deployment-of-individual-modules.html) 및 저장소 README다. README는 코드와 모델에 MIT 라이선스를 명시한다.
- 기존 Ubuntu WSL2를 재사용했다. 신규 WSL, Docker Desktop, 관리자 권한 설치는 하지 않았다. 공식 배포 예시는 Docker/Singularity 기반이며 Windows 네이티브 실행을 보장하지 않는다. 아래 실행은 upstream 앱을 WSL2에서 직접 실행한 CPU 실험으로, 컨테이너 배포 검증은 아니다.
- 격리 환경: `/home/elsan/OrganicSynthesisWorkspace/mamba/envs/askcos-v2-fp`; micromamba root `/home/elsan/OrganicSynthesisWorkspace/mamba`. 소스: `C:\OrganicSynthesisWorkspace\repositories\context_recommender`; 모델: `C:\OrganicSynthesisWorkspace\models\askcos-v2\v2`.
- 주요 버전: Python 3.8.17, TensorFlow CPU 2.7.4, RDKit 2020.09.5, NumPy 1.22.4, SciPy 1.7.3, FastAPI 0.95.1, scikit-learn 1.0.2, Uvicorn 0.21.1. 의존성 조정 뒤 `pip check` 통과. TensorFlow 장치 확인은 CPU 1개, GPU 0개였다.
- 설치 중 NumPy 1.24.4가 SciPy 1.7.3 요구 범위와 충돌했고 TensorBoard 2.14가 공식 Protobuf 핀과 충돌했다. Python 환경에서 NumPy 1.22.4, TensorBoard 2.7.0, `typing_extensions` 4.13.2로 맞춘 뒤 해결했다. 코드 및 체크포인트는 수정하지 않았다. 로그와 재현 스크립트는 `installation/askcos/`, `logs/askcos/`, `scripts/install_askcos_fp_wsl.sh`에 있다.

## 체크포인트 및 모델 범위

- 공식 다운로드 스크립트가 제공하는 v2 archive만 받았다. 크기 2,233,152,940 bytes, SHA-256 `128fa5ef4a03f7bae971c1b72be563dfe3c8b7f0636c46a873d7b1d6431e82bc`. v1 archive는 받지 않았다. v2 archive 56개 항목에서 27개 파일(총 3,128,613,535 bytes)을 추출했고 경로 안전성과 필수 FP 파일을 확인했다.
- 사용 설정은 `fp-small-20191118`, Morgan fingerprint 2048-bit, radius 3이다. upstream API의 `get_models`가 FP 요청에도 GRAPH 모델 객체를 함께 초기화하므로 공식 endpoint를 그대로 쓰기 위해 v2 archive 안의 GRAPH 파일도 필요했다. GRAPH endpoint는 실행하지 않았고 ASKCOS 전체 플랫폼 및 다른 모듈도 설치하지 않았다.
- 파일별 checkpoint 해시와 archive 검증은 외부 workspace의 `installation/askcos/checkpoint_manifest.json` 및 `models/askcos-v2/archive_manifest.json`에 기록했다. 대형 archive/가중치는 GitHub 및 handoff ZIP에 포함하지 않는다.

## 실행 및 자원 사용

- upstream `app.main:app`를 공식 소스 디렉터리에서 Uvicorn으로 실행하고 `app_V2_DIR`로 v2 모델 폴더를 지정했다. CPU thread 제한은 TensorFlow intra/inter-op 2/1, OpenBLAS 1이었다. API: `POST http://127.0.0.1:9901/api/v2/condition/FP`; 프로세스 종료 코드 0.
- 정확한 명령, 요청·응답 파일, 해시 및 요청별 시간은 `runs/celecoxib-20261214-experiment01-askcos-local/raw/askcos_local/run_manifest.json`에 있다. 실행 runner는 `scripts/run_askcos_fp_local.py`다.
- 모델 로딩을 포함한 첫 공식 예제는 76.336초였다. 준비된 모델에서 S01은 0.315초, S02는 0.210초였다. process tree 최대 RSS 3.766 GiB, WSL 가용 메모리 최저 3.404 GiB. Windows 메모리 표본은 실행 중 최저 약 1.08 GiB, 실행 후 5.09 GiB 가용이었다.
- C: 여유 공간은 설치 전 207.43 GiB, 설치·실험 후 199.17 GiB로 100 GiB 기준을 넘었다. 모델 archive와 추출물 합계는 5,361,766,475 bytes(약 4.99 GiB), WSL micromamba root는 2,279,466,015 bytes(약 2.12 GiB)다. 실제 스냅샷은 외부 `installation/askcos/system_before.json` 및 `system_after.json`이다.

## 공식 예제 결과

README의 입력 `CC(=O)O.Fc1ccccc1Nc1cccc2ccccc12>>Cc1c2cccc(F)c2nc2c1ccc1ccccc12`를 변경 없이 요청했다. HTTP 200, 후보 3개를 받았다.

| 순위 | 예측 agent | 온도 K (°C) | 점수 |
|---:|---|---:|---:|
| 1 | 없음 | 326.29 (53.14) | 0.16961774 |
| 2 | `O` (role UNKNOWN) | 318.91 (45.76) | 0.06638716 |
| 3 | `Cl` (role UNKNOWN) | 317.55 (44.40) | 0.05614690 |

## Celecoxib 조건 결과

입력은 기존 `school_handoff/inputs/AIZ-R01-S01.askcos.json` 및 `AIZ-R01-S02.askcos.json`을 재사용했다. 조건 후보와 응답 원본은 후속 run의 `results.json` 및 `raw/askcos_local/`에 보존했다. 모델의 온도는 upstream 코드가 Kelvin으로 반환한다. °C는 K−273.15로 별도 환산했다. `amt`에는 단위가 없어 당량, 질량 또는 몰수로 해석하지 않는다. 반환된 agent role은 `UNKNOWN`; 촉매와 시간은 반환되지 않았다.

| 단계 | 순위 | 후보 agent (SMILES) | 온도 K (°C) | 점수 |
|---|---:|---|---:|---:|
| S01 | 1 | `Cl`; MTBE `COC(C)(C)C`; sodium methoxide `CO[Na]` | 270.73 (-2.42) | 0.03480021 |
| S01 | 2 | methanol `CO`; `Cl`; MTBE; sodium methoxide | 269.97 (-3.18) | 0.03012143 |
| S01 | 3 | MTBE; sodium methoxide | 268.12 (-5.03) | 0.01423248 |
| S02 | 1 | ethanol `CCO` | 301.81 (28.66) | 0.28865942 |
| S02 | 2 | ethanol; ethyl acetate `CCOC(C)=O` | 299.11 (25.96) | 0.03330038 |
| S02 | 3 | ethanol; water `O` | 298.64 (25.49) | 0.03227581 |

점수는 후보 순위용 원점수이며 성공 확률이나 수율이 아니다. `Cl` 토큰은 RDKit의 실제 SMILES 파싱 결과와 원본 모델 역할을 함께 검토하며, 자동 제안 전체를 실험 조건으로 채택하지 않았다. (후속 RDKit 검산은 아래 Experiment02 비교 기록 참조.)

## Parrot 및 문헌과 비교

상세 순위표는 [단계별 비교 문서](../runs/celecoxib-20261214-experiment01-askcos-local/analysis/askcos_condition_comparison.md)에 있다. 문헌 조건은 RSC 2021, DOI [10.1039/D0RE00346H](https://pubs.rsc.org/en/content/articlehtml/2021/re/d0re00346h)다.

- S01 문헌 조건은 sodium ethoxide를 sodium으로 in situ 생성, absolute ethanol, 25 °C, 3 h, 문헌 isolated yield 100%다. Parrot rank 1은 diethyl ether와 `Cl`, sodium methoxide를 반환했고 온도는 지원하지 않았다. ASKCOS rank 1은 MTBE, sodium methoxide, `Cl` 및 −2.42 °C를 반환했다. 문헌 조건과 용매·온도가 맞지 않아 모델 조건을 채택하지 않았다. RDKit bare `Cl`의 해석은 후속 Experiment02에서 확인했다.
- S02 문헌은 4-sulfamidophenylhydrazine hydrochloride를 absolute ethanol에서 80 °C, 17 h 반응해 isolated yield 90%를 보고한다. ASKCOS와 Parrot 모두 ethanol을 상위 1 용매로 제안했지만 ASKCOS 온도는 28.66 °C이며 Parrot은 온도를 주지 않았다. ASKCOS의 추가 용매 후보는 문헌에 없는 제안이다.
- ASKCOS와 Parrot 점수는 척도가 달라 직접 비교하지 않는다. 여기의 100%/90%는 문헌 산출율이며 AI 예측 수율이 아니다. 새 합성 실험은 수행하지 않았다.

## 한계와 재현

- Windows native 설치 지원은 공식 문서에 명시되지 않았다. 기존 WSL2에서 upstream 앱과 알고리즘을 수정하지 않고 성공적으로 추론했으나 공식 Docker/Singularity 배포와 동등한 지원을 주장하지 않는다.
- FP endpoint가 GRAPH 가중치도 메모리에 올린다. CPU 추론은 성공했지만 16 GB RAM 환경에서 순간 여유 메모리가 낮아졌다. 다른 대형 모델과 동시 실행하지 않는다.
- ASKCOS 결과는 조건 추천일 뿐, 반응 성공/수율을 예측하지 않는다. 이상한 agent, 저온, role 누락, 단위 없는 양, 촉매/시간 미제공을 검토 없이 실험 조건으로 바꾸지 않는다.
- SynthEx는 2026-12-14 교수 안내에 따라 추가 실행하지 않았다. 기존 실패 결과는 그대로 보존했다. 최종 보고서 작성 모델은 Solar Pro 4이며 이번 작업에서는 작성하지 않았다.
- 재현: 저장소 루트에서 기존 WSL 환경을 사용해 실행한다. 아래 명령은 **새 output 경로**를 지정해야 하며 기존 raw 폴더를 덮어쓰지 않는다.

  ```powershell
  wsl -d Ubuntu -- /home/elsan/OrganicSynthesisWorkspace/mamba/envs/askcos-v2-fp/bin/python /mnt/c/OrganicSynthesisWorkspace/repositories/OrganicSynthesisFinal/scripts/run_askcos_fp_local.py --repo /mnt/c/OrganicSynthesisWorkspace/repositories/OrganicSynthesisFinal --upstream /mnt/c/OrganicSynthesisWorkspace/repositories/context_recommender --models /mnt/c/OrganicSynthesisWorkspace/models/askcos-v2/v2 --output /mnt/c/OrganicSynthesisWorkspace/repositories/OrganicSynthesisFinal/runs/<새-run-id>/raw/askcos_local
  ```

  환경이 없는 새 Ubuntu WSL 설치에서는 `bash scripts/install_askcos_fp_wsl.sh`가 필요하지만, 이 helper는 환경 생성/다운로드를 수행하므로 기존 설치본에서 검증 용도로 반복 실행하지 않는다. 설치/정리 기록과 전체 원본은 인수인계 ZIP에 포함한다.
