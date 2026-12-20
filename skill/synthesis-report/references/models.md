# 모델 출처·역할·재현 정보

모델 설치 상태와 실제 Celecoxib 실행 상태는 다르다. 설치·버전은 `docs/local_setup/`와 installation manifest, 본실험은 통합 run의 `manifest.json`, `results.json`, `raw/`, `analysis/`에서 확인한다. 실행을 재현할 때에는 저장소의 상대경로를 기준으로 각 환경의 실제 Python/프로그램 경로, 버전, 체크포인트 해시, CPU 설정을 다시 확인한다.

| 역할 | 모델 및 upstream | Celecoxib 프로젝트 상태와 사용 기준 |
|---|---|---|
| 역합성 | [AiZynthFinder](https://github.com/MolecularAI/aizynthfinder) | Colab 및 노트북의 저장된 원본을 사용한다. 목표에서 stock(구매 가능 전구체 목록, 주식 아님)으로 분해하는 MCTS와 neural-network template policy. Chematica의 직접 후속이라는 근거 없이 계보를 단정하지 않는다. 원본 AI route와 문헌 연결 hybrid route를 분리한다. |
| 추가 경로 | [SynthEx](https://github.com/schwallergroup/synthex/tree/submission) | 현재 기록은 제한된 API 자동 시도의 오류/부분 결과다. 교수 안내에 따라 추가 호출하지 않는다. |
| 조건 | [ASKCOS Context Recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender) | 노트북의 격리 WSL2 FP 모델 실제 출력, request/response JSON, 모델 설정을 재사용한다. API/서비스 포트를 추정해 만들지 않는다. |
| 조건 | [Parrot](https://github.com/wangxr0526/Parrot) | 기존 CPU 체크포인트의 공식 CSV inference 출력을 사용한다. 현재 USPTO 모델은 temperature를 주지 않는다. |
| 수율 | [rxn_yields / Yield-BERT](https://github.com/rxn4chemistry/rxn_yields) | 저장된 두 standardized output은 원값일 뿐이다. 일치하는 checkpoint split와 mean/std가 없으므로 % 수율로 복원하지 않는다. |
| 지문·탐색 회귀 | [DRFP](https://github.com/reymond-group/drfp) | DRFP 자체는 회귀 예측기가 아니다. BH 회귀기는 OOD이며, Experiment05 RF 실험은 낮은 성능·split leakage·희소 반응군 때문에 대상값을 채택하지 않는다. |
| 물성 추정 | [EPA EPI Suite](https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411) | 관찰 GUI EPI v4.10. 기존 KOWWIN v1.68, MPBPWIN v1.43 값을 보존하고 후속 WSKOW v1.42에서 Celecoxib의 물 용해도 4.341 mg/L (25 °C), log S = −4.944 (log10[S/(mol/L)])를 추정했다. 기존 log Kow 3.47을 사용자 입력했고 녹는점은 입력하지 않았다. 원본 .dat·화면을 확인한다. `MP (exp database)`는 독립 검증하지 않은 별도 참고값이다. |
| 3D viewer | [BIOVIA Discovery Studio](https://www.3ds.com/products/biovia/discovery-studio/visualization/) | Client 2025 v25.1.0.24284에서 기존 6-entry SDF를 열고 CPK 화면을 확인했다. Celecoxib와 diketone 및 4-sulfamidophenylhydrazine 반응물의 전체 화면 이미지를 저장했다. 좌표는 RDKit ETKDGv3/MMFF 시각화 conformer이며 계산·접근성 분석은 없다. |
| 실행 harness | Pi coding agent 1.10.0; Feynman 0.5.83 | 프로젝트 전용 npm prefix. Pi CLI 검증, Feynman version만 확인. 모델 호출과 동일 모델 비교 없음. |
| Final report author | User-selected model | Every author model uses the same Skill, evidence, content gate, renderer and approval flow. The professor requires Solar Pro 4 for assignment submission; this is not a workflow restriction. Record the actual session identity. |

## 기록 필수 항목

- 코드 저장소 URL, tag/commit, Python 및 주요 라이브러리 버전
- checkpoint 파일명·경로·출처·SHA-256, 학습 데이터/반응 범위와 출력 단위
- 실제 입력, 명령/옵션, 실행 종료 코드·시간, stdout/stderr 또는 API request/response
- 설치 검증, import, 모델 로딩, 소규모 예제 추론, 과제 실제 추론을 구분
- AI 원본, 문헌 데이터, 화학적 해석, 탐색용 실험 모델 구분

체크포인트 없이 코드만 확보한 경우 실행 성공으로 쓰지 않는다. 모델 score를 수율·성공확률로 환산하지 않는다. 범위 불명은 `unknown`, 명백한 반응 클래스/조건 불일치는 `out_of_domain`, 원본 결과가 없는 상태는 `null`로 기록한다.

## 기존 원본을 가져오기

조건은 `scripts/model_io.py import-conditions`를, 수율 검토는 `import-yield-review`를 사용해 기존 원본에 연결한다. 최신 실행에서 완료된 AiZynthFinder/ASKCOS/Parrot 추론은 다시 실행하지 않는다. 모델별 실행 예시는 `docs/MODEL_CONNECTIONS.md`와 해당 analysis 보고서를 읽는다. 현재 작성 자료 갱신은 `python scripts/current_report_handoff.py prepare`를 사용하며 특정 작성 모델을 선택하거나 요구하지 않는다. 이전 offline 요청 포인터 도구가 필요하면 `scripts/prepare_solar_pro4_request.py --help`를 참고하되, 이 도구는 작성 모델을 제한하지 않는다.

## 모델별 실행 계약 (W13 16쪽)
- AiZynthFinder: 목표 SMILES, stock/config/checkpoint → scripts/run_aizynth.py의 현재 --help와 저장된 실행 명령 → raw route trees → 분기·score·문헌 확장 구분.
- SynthEx: 목표 구조와 실제 API 요청 → 저장된 실행 기록만 재사용 → raw response/error → 불완전 bond edit는 경로 아님, 재호출 금지.
- ASKCOS FP: 정방향 반응 SMILES, reagents, n_conditions → scripts/run_askcos_fp_local.py 및 실제 WSL 서비스 설정 → request/response JSON → agents role/amt 미정의, K, score는 수율 아님.
- Parrot: 단계별 TXT SMILES → upstream inference.py와 기록된 CPU checkpoint/명령 → CSV → 슬롯 보존, 온도 미제공, beam score는 수율 아님.
- Yield-BERT: 조건 포함 반응 SMILES → 기록된 checkpoint 실행 명령 → raw standardized output → split/scaler 및 반응군 확인 전 % 금지.
- DRFP: 조건 포함 반응 SMILES → 2048-bit fingerprint 및 별도 회귀기 (Experiment05 scripts) → fingerprint/평가 JSON·CSV → 학습 범위와 검증 성능 확인, 지문 자체는 수율 아님.
실제 명령과 버전은 docs/MODEL_CONNECTIONS.md 및 run 원본을 사용하고 임의 인자를 만들지 않는다.


## Experiment07: EPI Suite and local analyses

EPI v4.10 / MPBPWIN v1.43 was actually run for 4-methylacetophenone only (MP estimate 7.85 °C; BP 209.72 °C). Three other requested route structures were not obtained because the GUI confirmation modal blocked the form. The EPI experimental-database match fields (28 °C MP, 226 °C BP) are not independent literature verification. Experiment06 Celecoxib KOWWIN/MPBPWIN and WSKOW 4.341 mg/L are reused, not rerun.

MOPAC Experiment02/03 values are historical evidence; all six structures missed GNORM 0.1. The official pKa documentation describes O-H hydrogens only, so no C-H/N-H pKa is claimed. RDKit Experiment07 access geometry is a separate descriptor analysis, not Discovery Studio or model inference. Harness model comparison was not run because provider/cost/quota were unverified.


## Experiment08 additions

- EPI Suite v4.10 / MPBPWIN v1.43: new actual GUI summary outputs for ethyl trifluoroacetate, the beta-diketone, and neutral hydrazine free base are in the Experiment08 raw folder. EPI estimates are not measurements; internal database matches are separate fields. Hydrazine free base is not the hydrochloride reactant used in the literature.
- Discovery Studio 2025 Client: only Experiment06 CPK images are direct DS evidence. Experiment08's new highlighted atom image is RDKit 2D; no new DS chemistry/geometry calculation.
- OpenCode 2.5.1, Pi 1.10.0, Feynman 0.5.83 were locally available. Same-model comparison was not run because shared provider, cost and quota could not be verified.
- AI yield remains null. Existing MOPAC calculations are not repeated and still miss the recorded GNORM criterion.

## 확인된 방법론 서지 (자동 서지 5건과 별도)
아래는 모델/알고리즘의 방법 출처이며 이 프로젝트의 성능 또는 실행 checkpoint를 증명하지 않는다. 산문 해당 절에서 인용하고 참고문헌에 출처별 한 줄로 기재한다. 위 저장소 주소는 실제 구현 식별용이며 부정확하게 전사하지 않는다.

- AiZynthFinder: Genheden et al., J. Cheminform. 12, 70 (2020), DOI 10.1186/s13321-020-00472-1.
- ASKCOS: 공식 condition recommender 안내 https://askcos.mit.edu/forward (실제 V2 FP 기록은 위 코드와 원본 참조).
- Parrot: Wang et al., Generic Interpretable Reaction Condition Predictions with Open Reaction Condition Datasets and Unsupervised Learning of Reaction Center. Research 6, 0231 (2023), DOI 10.34133/research.0231. 논문의 온도 모델과 이번 USPTO checkpoint 미제공을 구분.
- Yield-BERT: Schwaller et al., Prediction of chemical reaction yields using deep learning. Mach. Learn.: Sci. Technol. 2, 015016 (2021), DOI 10.1088/2632-2153/abc81d (reaction yield prediction).
- DRFP: Probst, Schwaller & Reymond, Digital Discovery 1, 91–97 (2022), DOI 10.1039/D1DD00006C.
- PM6: Stewart, Optimization of parameters for semiempirical methods V: Modification of NDDO approximations and application to 70 elements. J. Mol. Model. 13, 1173–1213 (2007), DOI 10.1007/s00894-007-0233-4.
- RDKit ETKDGv3: Wang, Witek, Landrum & Riniker, Improving Conformer Generation for Small Rings and Macrocycles Based on Distance Geometry and Experimental Torsional-Angle Preferences. J. Chem. Inf. Model. 60, 2044–2058 (2020), DOI 10.1021/acs.jcim.0c00025. 자체 접근성 probe 계산은 이 문헌에서 검증한 결과가 아님.
