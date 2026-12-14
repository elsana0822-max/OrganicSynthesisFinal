# Experiment06 — 노트북 후속 분석 및 보고서 준비

## 범위와 원칙

Experiment06은 기존 통합 실행 `celecoxib-20261214-experiment01-askcos-local`의 후속 기록이다. 기존 AiZynthFinder, ASKCOS, Parrot, Yield-BERT, DRFP, SynthEx 및 MOPAC 추론을 반복하지 않았다. 이번 단계에서 Solar Pro 4를 호출하거나 최종 보고서를 작성하지 않았다.

## Discovery Studio

BIOVIA Discovery Studio 2025 Client 25.1.0.24284를 기존 설치 경로에서 실행하고 `school_handoff/structures/celecoxib_route_structures_3d.sdf`의 6개 구조를 열었다. 이 SDF 좌표는 시각화를 위해 RDKit ETKDGv3/MMFF로 생성한 conformer이며 MOPAC 최적화 좌표가 아니다. 3D Graphics 뷰와 CPK 표시를 확인했다.

저장된 화면 캡처는 분자가 뷰포트에서 잘려 있어 완전한 구조 그림으로 사용할 수 없다. 결합 접근성, 분자 물성 또는 다른 계산은 수행하지 않았다. 해당 캡처는 프로그램에서 CPK 표시를 시도한 증거일 뿐이다. 보고서에는 기존의 완전한 RDKit 구조 그림을 사용할 수 있으나 Discovery Studio 산출물이라고 표시해서는 안 된다.

## EPI Suite

기존 EPA EPI Suite 설치 프로그램을 일반 GUI 절차로 추출한 뒤 `setup.exe`를 실행했다. `setup.exe`의 Authenticode 상태는 `NotSigned`로 기록됐다. 보안 경고, 관리자 권한 요청, Windows 기능 변경 또는 재부팅 요구는 나타나지 않았고 설치 진행창이 정상적으로 완료됐다. 이 작업에서 새로운 백신 검사는 하지 않았고, 백신 설정도 바꾸지 않았다. 프로그램은 `C:\EPISUITE41`에 설치되었다. 실행된 GUI 제목은 `EPI v4.10`으로, v4.11 설치 파일명만 근거로 실행 버전을 v4.11이라 부르지 않는다.

`C:\EPISUITE41\EPIWINNT.exe`에서 Celecoxib SMILES를 입력하고 CALCULATE를 실행했다. 확인 대화상자에서 KOWWIN을 실행했으며 EPI Summary 화면에 KOWWIN v1.68 및 MPBPWIN v1.43 결과가 표시됐다.

| 항목 | EPI 출력 | 구분 |
|---|---:|---|
| log Kow | 3.47 | KOWWIN v1.68 추정값 |
| 끓는점 | 500.04 °C | MPBPWIN v1.43, adapted Stein & Brown 추정값 |
| 녹는점 | 212.62 °C | MPBPWIN v1.43, weighted MP 평균 추정값 |
| 증기압 (25 °C) | 1.19×10⁻⁹ mmHg; 1.59×10⁻⁷ Pa | MPBPWIN, modified Grain 추정값 |
| 과냉각 액체 증기압 (25 °C) | 2.74×10⁻⁸ mmHg; 3.65×10⁻⁶ Pa | MPBPWIN Mod-Grain 추정값 |
| 물 용해도 | 미산출 | 이번 실행에서 해당 모델을 선택하지 않음 |

화면에는 별도로 `MP (exp database): 158 deg C`가 표시됐다. 이것은 프로그램이 실험 데이터베이스 값으로 표기한 참고값이지 예측값이 아니며, 본 작업에서 외부 실측 문헌으로 독립 검증하지 않았다. 원본 GUI 캡처와 사람이 읽을 수 있는 전사는 `analysis/experiment06/epi_suite/`에 있다. 이 값들은 모두 추정치이며 실험 측정값이나 합성 수율을 의미하지 않는다.

## 하네스 실행 가능성

Node.js v24.18.0 및 npm 11.16.0 환경에서 Pi coding agent 1.10.0과 Feynman 0.5.83을 프로젝트 전용 npm prefix에 설치했다. 설치 스크립트는 `--ignore-scripts`로 비활성화했다. Pi의 `--version` 및 `--help`는 종료 코드 0으로 확인했다. Feynman의 버전은 확인했으나 `--help`가 반환하지 않아 재시도 없이 중단했다. 두 도구 모두 모델/API 호출은 하지 않았다.

Solar Pro 4의 provider 연결, 사용 권한, 비용 및 잔여 한도를 검증하지 않았으므로 하네스 간 동일 모델 비교도 실행하지 않았다. 최종 보고서용 사용량을 보존한다.

## 기존 합성·조건·수율 결과와의 연결

대표 경로 `AIz-R01-LITEXP`는 AiZynthFinder의 pyrazole 형성 단계와 문헌 근거로 확장한 Claisen 단계가 결합된 경로다. 두 단계를 모두 독립적인 AI 자동 탐색 결과로 표현하지 않는다. 단계별 조건은 기존 ASKCOS FP 및 Parrot의 저장된 결과를 사용하며, 각 모델의 점수는 반응 성공 확률이나 수율이 아니다. ASKCOS 원본 온도 단위는 원자료에 보존된 Kelvin과 별도 변환한 섭씨값을 구분한다.

Celecoxib S01/S02에 채택 가능한 AI 수율은 없다. Yield-BERT 원시 출력은 대응하는 학습 split 및 scaler가 확보되지 않아 역표준화할 수 없다. DRFP와 RandomForest 탐색 결과는 데이터 split 간 동일 레코드 중복, 낮은 평가 성능 및 대상 반응과의 제한된 유사성 때문에 Celecoxib 수율로 채택하지 않는다. 두 단계의 AI 수율은 `null`로 유지하며, 문헌 수율 100% 및 90%는 별도 문헌값으로 표시한다.

MOPAC PM6/COSMO의 기존 여섯 구조는 정상 종료 및 SCF 수렴이 관찰됐지만 GNORM 0.1 기준을 충족한 구조가 없다. 에너지·전하·좌표는 계산 로그에 연결된 부분 수렴 결과이며 반응 수율, 반응 장벽 또는 완전 최적화의 증거로 해석하지 않는다. `mopac-bz.exe`는 사용하지 않았다.

SynthEx는 기존 오류와 부분 결과를 보존하고 교수 안내에 따라 추가 API 실행을 하지 않았다. ASKCOS/Parrot/AiZynthFinder 및 MOPAC 실행 결과는 이전 Experiment 기록을 재사용했다.

## 환경 및 자원

Experiment06은 기존 Python 환경을 사용했고 새 Python 환경, 모델 체크포인트 또는 데이터셋을 내려받지 않았다. 기존 컴퓨터 사양은 Windows 11 Home, Intel Core Ultra 5 226V, Intel Arc 130V(CUDA 미지원), 약 15.54 GiB RAM이다. Pi/Feynman 전용 npm prefix는 268,462,269 bytes, npm cache는 190,481,635 bytes다. EPI 추출 폴더는 74,526,720 bytes, 설치 폴더 `C:\EPISUITE41`은 121,081,717 bytes였으며 작업 후 C: 여유 공간은 약 193.72 GiB였다. EPI 설치 폴더는 프로젝트 workspace 밖이므로 workspace 전용 cleanup 스크립트 대상이 아니다.

## 최종 보고서 작성 준비 상태

기존 실행 자료와 Experiment06 상태를 보고서 bundle 및 Solar Pro 4 요청 파일에 연결한다. `ready_for_report`는 근거 파일과 기록 범위 확인 상태이며, 화학적 타당성이나 모든 추가 분석의 완료를 의미하지 않는다. Solar Pro 4는 Skill과 전체 reference를 읽고 DOCX 본문을 작성해야 한다. 최종 문서 분량은 20쪽 이하이며 DOCX 출력 및 페이지 수·그림 배치를 별도로 검사한다.

현재 남은 선택 사항은 EPI Suite의 다른 물성 모델 실행, Discovery Studio의 분자 전체가 보이는 구조 캡처, 그리고 비용·사용량이 확인된 경우에만 수행할 동일 모델 하네스 비교다. 이 항목은 보고서에서 실제 수행 범위만 밝힌다.
