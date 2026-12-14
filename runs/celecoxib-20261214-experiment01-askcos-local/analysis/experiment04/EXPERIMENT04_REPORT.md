# Experiment04 — 노트북 잔여 항목 조사 및 승인 대기 기록

작성 기준: 2026-12-14
대상: Celecoxib, PubChem CID 2662
통합 run: `runs/celecoxib-20261214-experiment01-askcos-local`
부모 커밋: `d1e02fcc2ce925814f2e28d24de38b53a84db2e5`

## 요약

기존 MOPAC 계산과 실험 결과는 다시 실행하거나 변경하지 않았다. 새 소프트웨어·패키지·체크포인트·데이터 파일도 다운로드하거나 설치하지 않았다. 현재 C: 드라이브 여유 공간은 198.76 GiB로, 사용자가 지정한 100 GiB 기준을 넘는다.

이번 단계에서 가능한 읽기 전용 조사와 현재 설치 환경 확인을 완료했다. 대상 반응 수율을 유효하게 예측할 수 있는 신규 AI 수율값은 확보되지 않았다. EPI Suite, Discovery Studio, 새 데이터 파일, Pi/Feynman 설치 및 유료 가능성이 있는 Solar Pro 4 모델 호출은 승인/실행 대기 상태다.

## 수율 모델과 데이터

### Yield-BERT

기존 USPTO milligram checkpoint의 저장 원본 값은 S01 `0.0080288853`, S02 `0.0067261667`이다. 이 값은 Yield-BERT 학습 절차의 standardized regression output이며 수율 퍼센트나 fraction이 아니다. 일치하는 학습 split/scaler가 현재 checkpoint metadata에 없고, 공식 rxn_yields 안내 데이터의 과거 IBM Box 링크는 기존 조사에서 404였다. 재표준화 근거를 찾지 못했으므로 역변환하지 않고, 인정 AI 수율은 계속 `null`로 둔다.

공식 `rxn_yields` 설명은 USPTO 수율이 반응 규모에 따라 분포가 달라지고 특허 수율 자체에도 품질 한계가 있음을 밝힌다. 동일한 통계량으로 복원할 수 없는 값에 임의 평균·표준편차를 곱하지 않는다. 공식 데이터 설명의 gram/milligram 분리, label 생성 및 split 코드는 [rxn_yields USPTO 데이터 문서](https://rxn4chemistry.github.io/rxn_yields/uspto_data_exploration/)를 참조한다.

### DRFP 기반 학습 후보

공개 Hugging Face 데이터셋 `jablonkagroup/uspto_yield`의 `raw_data` 설정은 metadata상 36,564개 기록(각각 train/val/test 12,188개), 3개 Parquet 합계 14,327,237 bytes다. raw schema에는 반응 SMILES, `CalculatedYield`, `TextMinedYield`, `WithinTolerance`, `MeanYield`, `yield`, split 필드가 있다고 기록되어 있다. Dataset card 검색 결과는 CC0를 표시하지만 ChemPile-LIFT 상위 자료는 CC BY-NC-SA 4.0을 표시한다. 변환본 카드의 license 필드는 비어 있어 재배포/모델 공유 적용 조건이 완전히 일치한다고 단정할 수 없다. 승인 전에는 다운로드하거나 학습에 쓰지 않는다.

이것은 기존 Yield-BERT 체크포인트의 정확한 데이터 split이 아니므로 scaler 복원 자료가 아니다. 추후 승인이 나면 먼저 화학 구조를 검증하고, yield 단위 및 null/ambiguous 값, 중복과 split 누출, 반응 superclass 및 단계별 nearest-neighbor coverage를 검사한다. Claisen/pyrazole 표본이 충분하지 않으면 모델을 일반 USPTO exploratory baseline으로만 표시하고 Celecoxib 수율 채택값은 `null`로 유지한다.

로컬에는 Parquet/XGBoost 처리가 가능한 환경 조합이 확인되었다. AiZynthFinder 환경은 `pyarrow`, pandas, scikit-learn을, DRFP 환경은 `drfp`, RDKit, XGBoost를 갖고 있다. 환경을 추가 수정하지 않고 두 기존 환경 사이에서 정제 CSV/NumPy 배열을 교환하는 방식이 가능하다. DRFP는 특징 표현이지 회귀 모델이 아니므로, 승인 후 모델 fit/evaluation 및 데이터 중복 검사를 거쳐야만 별도 연구용 예측치를 검토한다.

## 소프트웨어 확인

### EPA EPI Suite

EPA 공식 다운로드 페이지는 Windows용 EPI Suite 4.11 실행 압축파일 70.37 MB와 2017 업데이트 ZIP 18.2 MB를 순서대로 설치해야 한다고 안내한다. 확인된 실제 Content-Length는 각각 73,789,440 bytes와 19,087,832 bytes(합계 92,877,272 bytes, 약 88.6 MiB)다. 설치 페이지에는 공개 SHA-256 또는 Authenticode 서명 지문이 게시되어 있지 않다. 사용 허가는 EPA 저작권/이용 조건에 따르며 개인·사업 컴퓨터에서 사용 가능하다고 명시되어 있다. Windows 10 이상에서 문제 발생 시 .NET Framework 3.5 기능 활성화와 재부팅을 안내하며 관리자 암호가 필요할 수 있다. 현재 계정은 관리자 권한이 없고 EPI Suite는 설치되어 있지 않다.

공식 자료: [EPA EPI Suite v4.11 다운로드·설치 안내](https://www.epa.gov/tsca-screening-tools/download-epi-suitetm-estimation-program-interface-v411), [EPI411.exe](https://www.epa.gov/sites/default/files/2015-09/episetup_v411_3.exe), [2017 update ZIP](https://www.epa.gov/sites/default/files/2017-10/epi_2017_july19_update_files.zip). 두 설치 파일은 승인 후에만 다운로드한다. 설치 단계에서 관리자 권한/.NET 변경이 요구되면 중단한다.

### BIOVIA Discovery Studio Visualizer

BIOVIA는 Visualizer를 무료 분자 시각화 도구로 제공하며 등록 후 다운로드하는 공식 페이지가 있다. 확인된 공식 Discovery Studio 2023 SP1 시스템 요구 문서는 Windows 10/11 **Professional 또는 Enterprise 64-bit**를 기재하고 Client 설치 공간을 약 1 GB로 안내한다. 이 노트북은 Windows 11 Home이므로 해당 문서상 지원 목록에 없다. 공식 제품 소개는 small-molecule 3D 시각화/이미지 기능을 설명한다. CPK 및 ball-and-stick 표시 항목은 BIOVIA 브랜딩 교육자료에서 확인했으나, 설치된 현지 버전에서의 실제 출력은 아직 검증하지 않았다.

공식 자료: [BIOVIA Visualizer 제품/다운로드 안내](https://www.3ds.com/products/biovia/discovery-studio/visualization/), [공식 다운로드 등록 페이지](https://discover.3ds.com/discovery-studio-visualizer-download), [공식 2023 SP1 시스템 요구사항 PDF](https://www.3ds.com/fileadmin/PRODUCTS-SERVICES/BIOVIA/PDF/biovia-system-requirements-discovery-studio-2023.pdf). 등록 과정은 사용자의 이메일/개인정보 입력이 필요할 수 있다. 로그인 없이 installer URL/용량/해시를 확인할 수 없었고 다운로드하지 않았다. Windows Home 지원이 문서상 확인되지 않으므로 학교의 지원 OS를 쓰는 편이 현재 근거에 맞다.

### 실행 하네스

현재 `opencode v2.5.1`이 있고 CLI 모델 catalog에서 `factchat/solar-pro4`와 `opencode/solar-pro4` 문자열을 확인했다. `opencode auth list`는 OpenCode 계정 항목들을 표시했지만, provider credential 상태만으로 유료 호출 비용/한도나 실제 Solar 추론 성공을 입증하지 않는다. 모델 호출은 하지 않았다.

`pi`와 `feynman` 명령은 현재 PATH에 없다. 강의자료 원본이 이 저장소/작업공간에서 발견되지 않아 교수님이 의미한 정확한 구현 및 버전은 확정할 수 없다. 현재 프로젝트 이름에 맞는 공식 후보는 [Pi coding agent](https://github.com/earendil-works/pi) 및 [Feynman research agent](https://github.com/Companion-Inc/feynman)다.

현재 npm metadata(파일 미다운로드): Pi `@earendil-works/pi-coding-agent@1.10.0`, MIT, Node >=22.19, unpacked 25,424,320 bytes, tarball `https://registry.npmjs.org/@earendil-works/pi-coding-agent/-/pi-coding-agent-1.10.0.tgz`, npm SHA-512 integrity `9300XHCA+1ZeRH8QeDhA2JVKhDhRAtyUZ5/goIzDMy0dfmNH+K4/wtLZczrSy10KyULW3c2a6E8XLmHqr6rArg==`. Feynman `@companion-ai/feynman@0.5.83`, MIT, Node >=22.22, Pi 1.10.0 peer packages, unpacked direct package 696,316 bytes, tarball `https://registry.npmjs.org/@companion-ai/feynman/-/feynman-0.5.83.tgz`, npm SHA-512 integrity `+DVxb0beIH4wPLf97P0mIpRYGKUHE9xxcja8TEewaFYmTm04OhxewqXCzoZoMg8rtcuOo5bnCC22fqw9aZhr7A==`. Transitive install size는 아직 계산되지 않았고 설치하지 않았다. 노트북 Node v24.18.0은 두 엔진 최소 버전보다 높다. npm global install은 기존 사용자 설정 경로를 변경하므로 승인 후 프로젝트별 격리 prefix로 설치를 설계한다.

모든 하네스에 같은 Solar Pro 4 provider/model이 연결되는지 확인되지 않았으므로 비교 실험은 미실행이다. 비용/호출 한도가 확인되지 않은 OpenCode/Solar API 호출도 하지 않았다. Pi/Feynman 공식 저장소는 이 기록에 후보로만 남기며, 교수님 강의자료에서 지정 프로젝트를 확인한 뒤 동일 모델/동일 입력 조건이 성립할 때만 비교한다.

## 이전 실험과 구분

- AiZynthFinder, ASKCOS FP, Parrot 추론은 재실행하지 않았다.
- SynthEx는 교수님 지시에 따라 기존 실패 기록을 유지하고 추가 실행하지 않았다.
- MOPAC 계산/재시도는 수행하지 않았고 Experiment03의 부분 GNORM 결과를 그대로 유지했다.
- AI 수율 채택값은 S01/S02 모두 `null`; 문헌 수율은 별도 evidence다.
- EPI Suite/MPBPWIN 및 Discovery Studio 실행 결과는 아직 없다.
- Solar Pro 4 API 호출과 최종 보고서 본문은 수행하지 않았다.

## 다음 진행 조건

`approval_queue.json`의 세 항목(USPTO raw_data split 다운로드 및 비상업 라이선스 조건 확인, EPI Suite 설치, Discovery Studio 설치/OS 적합성)을 각각 승인/거절하면 된다. 하네스 비교는 현재 대화에 강의자료가 제공되지 않은 점과 API 비용 상태를 확인한 뒤 결정한다. 승인이 오기 전에는 해당 자산을 받거나 설치하지 않는다.
