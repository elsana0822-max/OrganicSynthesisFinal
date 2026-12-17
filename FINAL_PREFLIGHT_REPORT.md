# 최종 보고서 작성 전 통합 검증 — 완료

- 검증일: 2026-12-17 (Asia/Seoul)
- 저장소: `elsana0822-max/OrganicSynthesisFinal`, `main`
- 기준 run: `runs/celecoxib-20261214-experiment01-askcos-local/`
- 대상/대표 경로: Celecoxib / `AIz-R01-LITEXP`
- 최종 판정: **READY_FOR_SOLAR** — 근거·준비자료·검증체계가 보고서 작성에 사용할 상태임을 뜻한다. 화학 결과의 타당성 전체나 아직 작성되지 않은 최종 보고서를 인증하지 않는다.
- 새 실험, 모델 재추론, 유료 API, Solar Pro 4 호출, 제출 본문 작성: 없음.

## 최신 원본 대조

- PubChem CID 2662의 입력 구조는 RDKit 분자식 `C17H14F3N3O2S`, InChIKey `RZEKVGVHFLEQIL-UHFFFAOYSA-N`와 일치한다. pyrazole은 N1=p-sulfamoylphenyl, C3=CF3, C5=p-tolyl, C4=H이며 S02 후 sulfonamide가 보존된다.
- RDKit이 해석한 `Cl`/`[ClH]`는 중성 HCl, `[Cl-]`는 chloride 음이온, `[Cl]`은 중성 radical chlorine atom이다. SMILES의 그래프 의미와 실제 투입 역할/당량은 분리한다.
- ASKCOS S01 원본 K 값 270.7319608659, 269.9738682568, 268.1166935921은 −2.418039, −3.176132, −5.033306 °C로 환산된다. S01 2순위는 270.00 K가 아니다. 1순위에는 methanol이 없고 2순위에는 있으며 3순위에는 Cl이 없다. S02 상위 3개도 각 원본 온도와 환산값을 대조했다. Parrot 상위 3개 점수와 조건 필드는 CSV와 일치하고 온도는 제공되지 않았다. 점수는 확률/수율이 아니며 모델 agent 숫자는 검증된 당량이 아니다.
- Scholtz & Riley 원문에서 *React. Chem. Eng.* 2021, 6, 138–146, DOI `10.1039/D0RE00346H`; S01 Na 1.4 eq로 in situ NaOEt 생성, 100% 분리수율; S02 90%; optimized batch 전체 20 h/90%를 확인했다. 단계 수율을 곱해 전체 수율로 재계산하지 않는다. FDA 최초 승인 날짜는 FDA 원 승인 PDF 본문을 이번 검사에서 추출하지 못했다. FDA 후속 공식 행정기록이 명시한 1998-12-31 및 NDA 20-998을 출처 범위와 함께 기록했다.
- DRFP Experiment05: `jablonkagroup/uspto_yield` revision `6dc5f59536eb7fa882bce73f3e3361452a2d2da0`; official split은 세 split 각 12,188행이 동일해 누출 평가에 부적합, 전체 36,564행. train 유효 11,955행, 내부 seed-42 holdout 9,564/2,391. MAE 19.9857102 %p, RMSE 23.8305928 %p, R² 0.0782459; mean baseline 20.9479256/24.8300645/−0.0006936. 근사 반응군 95/14, 목표 최대 Tanimoto 0.274/0.386. 두 성능/domain 그림의 경로를 검증했다. 적용 범위와 성능을 고려해 AI 수율은 null이다.
- MOPAC Experiment02/03의 같은 시도별 생성열, HOMO, LUMO, gap, GNORM을 대조하고 gap=LUMO−HOMO를 확인했다. 반응중심 전하 인덱스는 출발/후속 SDF 원자 순서가 같은 경우에 한해 구조에 매핑했다. 모든 GNORM은 0.1 기준을 충족하지 않는다. 전자구조·전하는 부분수렴 구조의 탐색적 지표이지 barrier/수율/확정 최적 구조가 아니다.
- EPI Suite Celecoxib WSKOWWIN 4.341 mg/L (25 °C), Experiment08 세 분자의 MPBPWIN 원본 요약 해시와 hydrazine 자유 염기 입력을 확인했다. EPI 모델 추정치·내부 DB 참고값·문헌값을 구분한다. Discovery Studio Experiment06의 CPK 이미지 3개는 실제 DS 화면 산출물이고, Experiment08의 검은 viewport는 별도 실패로 남겼다. RDKit 결과를 DS 출력으로 취급하지 않는다.

## 변경 파일과 검수 계약

- `skill/synthesis-report/SKILL.md`: §18에 Solar 작성 후 실제 본문 내용 게이트와 원본 기반 수동 검토 절차 추가.
- `skill/synthesis-report/references/report-rules.md`: 일곱 필수 내용 기준에 본문 위치/excerpt, 원본 경로, 수치 검산, 그림 삽입 및 판단 주체를 연결하고 자동 검수 한계를 명시.
- `skill/synthesis-report/references/celecoxib-evidence.md`: 대상 전용 구조/염소 표기, ASKCOS·Parrot 정밀값, DRFP 지표, MOPAC 전자구조/원자별 전하 대응, 문헌 조건과 출처 범위 보강. 실험 원본 변경 없음.
- `scripts/report_content_gate.py`: 실제 Markdown/DOCX 본문 excerpt와 기준 표식, bundle source, 숫자 확인 기록, figure manifest 및 DOCX 내 이미지 바이트를 확인. review template에 PASS만 표시해서는 통과할 수 없다. 구조/기작/학술적 해석은 이 도구가 인증하지 않으며 별도 원본 검토를 요구한다.
- `scripts/opencode_handoff.py`, `scripts/package_experiment08_handoff.py`: 내용 게이트 실행 흐름 및 handoff 패키징 반영.
- 신규 회귀 테스트: `tests/test_report_content_gate.py`, `tests/test_celecoxib_source_audit.py`; handoff template 시험은 `tests/test_opencode_handoff.py`에 추가.

## 실행 검증

- `python -m compileall -q scripts tests`: 로컬 및 독립 ZIP 폴더 모두 통과.
- `python -m unittest discover -s tests -v`: 로컬 **88/88 통과**, 독립 ZIP에서 **88/88 통과**.
- `python scripts/project.py check`: `preparation_valid` (파일 준비 검사만).
- 통합 run의 `project.py bundle`: 성공, `ready_for_report=true` (근거 기록 연결 상태일 뿐 화학적 검증은 아님).
- `opencode_handoff.py check` 및 버전 미지정 최신 자료 선택: 통과, v20 선택. 준비 과정 모델/API 호출 0회.
- 실제 Microsoft Word COM 16.0 시험: 20쪽 fixture 통과 및 PDF 내보냄, 21쪽 fixture는 실제 21쪽을 측정한 뒤 차단(exit 1, PDF 미생성).
- 실제 DOCX smoke test는 Solar 본문이 아닌 한글 fixture다. Markdown→DOCX, 표 및 저장된 전체 2단계 구조 그림 1개 삽입, Word 렌더링, DOCX-only/PDF-only/both 출력을 실행했다. PDF는 Word에서 생성됐고 실제 1쪽이었다. 한글 표시와 배치를 시각 확인했고 DOCX 내부 Normal 11pt, A4 210×297 mm, 사방 20 mm를 확인했다. 반환물과 layout JSON의 SHA-256 일치.
- LibreOffice를 찾지 못해 대조 렌더링은 미수행. `report/`에는 과거 51쪽 최종 문서가 없어 그 파일 검증은 불가했다. 실제 최종 Solar 보고서는 아직 없으므로 그 내용·페이지는 미검증.
- 첫 ZIP 추출 시 PowerShell `Expand-Archive`가 중첩 경로 삭제/생성 오류를 냈다. 파일을 삭제하거나 덮지 않고 짧은 독립 경로 `C:\OSV_test_1b172027`에 Python 표준 `zipfile`로 새로 풀어 검증했다. 압축 CRC 및 478개 패키지 파일 해시가 통과했다.

## 최신 Solar 준비자료

- handoff: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/final-preflight-prepared-v20/`
- 간단 요청 포인터: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/solar_pro4_request_preflight_v20.md`
- bundle: `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`
- root bundle과 v20 bundle 바이트가 동일하고 SHA-256은 `1bb85aa516913b5849188032f0cb11c1405da4d2969f3698dac40515b4b7058a` (419,581 bytes). Bundle은 evidence 47건, 그림 26건, figure manifest 1건을 포함한다.
- 정규화된 Skill/reference hash: SKILL `3f8c149e0d29c1b9cd2f72261b998c0982a4efcde1c8f392ef298b44b7681bfd`; report-rules `0f6b29af4e046b8e15b9500d73963a8aac8ce53ca9cb3e54ad3ebdb01f066cdf`; models `76550a6731de4e3684ddf3645f7d92653411627cb22cf66b3b3e501d7120bfe3`; result-contract `5372193270371c817e6950947d023adfd9cc8aa22c1efaf3285f69d679d80642`; Celecoxib evidence `8c54243d13a9bbf65fbf403e70db0442e54a7aa8be6d8aba59ee4ead595ca137`.
- ZIP은 최종 동기화된 원격 main의 `source_git_commit`을 외부 manifest에 기록한 뒤 생성하고, 별도 경로에서 CRC·파일 해시·compileall·전체 테스트를 다시 검증한다. 최종 archive SHA와 외부 manifest를 handoff 파일과 함께 제공한다.

## 보고서 작성 상태

최종 구조화된 근거와 offline preparation은 통과했다. Solar Pro 4가 v20을 선택하고 Skill 및 참조를 읽은 뒤 본문을 작성해도 된다. 실제 provider/model 설정과 저자 기록은 Solar 세션에서 확인해야 한다. 최종 DOCX/PDF의 내용·페이지 검수는 본문 생성 후 수행한다. DOCX 제출 기준은 한국어, 본문 11pt, 전체 최대 20쪽이다.

