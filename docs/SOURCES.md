# 출처와 읽을 자료

현재 대상과 도구를 준비하고 실제 실행을 해석하기 위한 출처입니다. 문헌의 수치가 이 저장소의 모델 예측값으로 들어가 있지는 않습니다. 실제 사용한 소스 커밋·모델 버전·가중치 해시는 통합 run과 Experiment06에 기록합니다.

| ID | 자료 | 사용할 위치 |
|---|---|---|
| PUBCHEM-2662 | [Celecoxib, CID 2662](https://pubchem.ncbi.nlm.nih.gov/compound/2662) | 이름·SMILES·InChIKey·분자식 확인 |
| LIT-01 | Scholtz C, Riley DL. *Improved batch and flow syntheses of the nonsteroidal anti-inflammatory COX-2 inhibitor celecoxib*. React. Chem. Eng. 2021, 6, 138–146. [DOI](https://doi.org/10.1039/D0RE00346H) | AI 경로와 비교할 문헌 경로 및 단계별 조건·수율 |
| MODEL-AIZ | Genheden S, Thakkar A, Chadimová V, Reymond J-L, Engkvist O, Bjerrum E. *AiZynthFinder: a fast, robust and flexible open-source software for retrosynthetic planning*. J. Cheminform. 2020, 12, 70. [DOI](https://doi.org/10.1186/s13321-020-00472-1) | 역합성 탐색 알고리즘 배경; 이번 실행 버전과 원본 결과는 manifest/raw 기록을 우선 |
| MODEL-PARROT | Wang X, et al. *Generic Interpretable Reaction Condition Predictions with Open Reaction Condition Datasets and Unsupervised Learning of Reaction Center*. Research. 2023, 6, 0231. [DOI](https://doi.org/10.34133/research.0231) | Parrot 조건 예측 방법; 실행 체크포인트와 USPTO 설정은 `config/model_sources.json` 및 run provenance |
| MODEL-YIELDBERT | Schwaller P, Vaucher AC, Laino T, Reymond J-L. *Prediction of chemical reaction yields using deep learning*. Mach. Learn.: Sci. Technol. 2021, 2, 015016. [DOI](https://doi.org/10.1088/2632-2153/abc81d) | Yield-BERT 방법 및 USPTO data limitations; 저장된 checkpoint output scale/scaler review remains controlling for this run |
| MODEL-DRFP | Probst D, Schwaller P, Reymond J-L. *Reaction classification and yield prediction using the differential reaction fingerprint DRFP*. Digital Discovery. 2022, 1, 91–97. [DOI](https://doi.org/10.1039/D1DD00006C) | DRFP 지문 배경; 회귀 모델과 평가 데이터는 별도로 확인 |
| MODEL-ASKCOS | ASKCOS project source [Context Recommender](https://gitlab.com/mlpds_mit/askcosv2/context_recommender); Gao H, Struble TJ, Coley CW, et al. *ASKCOS: Open-Source, Data-Driven Synthesis Planning*. Acc. Chem. Res. 2025, 58(11), 1764–1775. [DOI](https://doi.org/10.1021/acs.accounts.5c00155) | 플랫폼 및 조건 권고 맥락. 이 프로젝트의 FP code revision, checkpoint hash, CPU request/response는 `config/model_sources.json`과 run의 실제 실행 증거를 인용 |
| AIZ-CLI | [AiZynthFinder CLI](https://molecularai.github.io/aizynthfinder/cli.html) | 실제 실행 명령과 원본 결과 형식 |
| AIZ-CONFIG | [AiZynthFinder configuration](https://molecularai.github.io/aizynthfinder/configuration.html) | 탐색 예산과 stock/policy 설정 |
| UPSTAGE | [Upstage getting started](https://console.upstage.ai/docs/getting-started) | 공식 Solar Pro 4 모델 ID와 API |
| YIELD-DATA | [rxn_yields data](https://rxn4chemistry.github.io/rxn_yields/data/) | 수율 학습 데이터·반응 범위 확인 |
| EPI-11 | [EPA EPI Suite v4.11 download page](https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411) | Experiment06에서 설치한 배포 파일의 출처; 실제 GUI 창은 v4.10을 표시했으므로 그 관찰 버전을 기록 |
| BIOVIA-DS | [Discovery Studio Visualization](https://www.3ds.com/products/biovia/discovery-studio/visualization/) | 기존 Client의 3D/CPK 시각화 기능 설명; 이번 캡처 프레임은 불완전 |

모델 저장소 6개는 [models.md](../skill/synthesis-report/references/models.md)에 모았습니다. 문헌 수율을 옮길 때는 **반응 단계, 출발물질, 조건, isolated/assay 구분, 표·스킴 번호**까지 기록합니다. 전체 경로 수율을 특정 한 단계의 수율로 옮기지 않습니다.

세레콕시브 논문의 단계별 batch 조건·분리수율·원문 위치는 [문헌 비교 안내](LITERATURE_BASELINE.md)와 [문헌 JSON](../literature/celecoxib_baseline.json)에 정리했습니다. BibTeX는 [references.bib](../literature/references.bib)입니다. 공개 소스의 확인 커밋·blob ID와 지원 형식은 [model_sources.json](../config/model_sources.json)에 보존합니다.

OpenCode는 [모델 선택](https://opencode.ai/docs/models/), [Skill](https://opencode.ai/docs/skills/), [v1→v2 설정 호환](https://opencode.ai/docs/migrate-v1/), [v2 CLI](https://opencode.ai/docs/cli/commands/), [v1 CLI](https://opencode.ai/v1/docs/cli/)를 확인했습니다. 실제 사용자 설치 버전이나 Solar 연결을 확인한 기록은 아닙니다.

## 수업 자료

사용자가 제공한 과제 안내와 다음 수업 자료를 참고 대상으로 기록합니다. 강의 PDF 원본은 이 공개 저장소에 재업로드하지 않습니다.

- `w13_수율과_반응조건_코딩에이전트_활용_실습용 (1).pdf`
- `03_합성경로_탐색과_해석_개선_v7.pdf`
- `02_반응과_전자이동_개선_v2.pdf`

프로프라놀롤 예시는 보고서 표현 방식의 참고입니다. 그 물질의 반응·조건·수율을 세레콕시브 결과로 재사용하지 않습니다.

확인한 강의 페이지와 반영 위치는 [COURSE_ALIGNMENT.md](COURSE_ALIGNMENT.md)에 기록합니다.
