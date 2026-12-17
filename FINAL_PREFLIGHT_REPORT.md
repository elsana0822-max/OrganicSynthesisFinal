# 최종 보고서 작성 전 통합 검증 — 3차 보완

- 검증일: 2026-12-17 (Asia/Seoul)
- 대상: Celecoxib / `AIz-R01-LITEXP`
- 기준 run: `runs/celecoxib-20261214-experiment01-askcos-local/`
- 검증 범위: Skill, 자동 내용 게이트, 문서 레이아웃, 최신 준비자료 및 기존 회귀 테스트
- 화학 실험·모델 재추론·Solar Pro 4 호출·최종 보고서 작성: 수행하지 않음
- 판정: **READY_FOR_SOLAR**. 이는 보고서 작성 근거와 오프라인 준비의 상태를 의미한다. 아직 생성되지 않은 보고서의 내용, 화학적 해석 또는 제출 적합성을 인증하지 않는다.

## 변경 사항

- `scripts/report_semantic_checks.py` 추가: 보고서의 실제 표 행과 문장을 Celecoxib의 대상별 구조화 근거에 연결하는 조건부 검사를 구현했다. S02 pyrazole N/C 연결 및 탈알코올화 오류, S01/S02 반응 중심 귀속 혼동, RDKit/MOPAC 원자 번호 기준 혼동, MP 미만의 순물질 액체 주장, ASKCOS amount를 검증된 실험 당량으로 오인하는 표현, 5개 물질 EPI MP/BP 누락, DRFP RF/XGBoost 혼동 및 RF 설정 누락, 서로 다른 MOPAC 실행 수치 혼합, 단계 종합 논의 누락을 검출한다.
- `scripts/report_content_gate.py`: DOCX 표 셀까지 실제 본문으로 파싱하고 schema v3의 의미 검수 기록을 요구한다. 11개 대상별 의미 검수 항목은 실제 본문 발췌·근거 경로·검수자·방법 기록을 요구하며, 체크리스트만으로 통과하지 않는다.
- `scripts/report_layout_gate.py`, `scripts/render_report.py`: 6열 제한, 긴 표 설명 분리, 행 분할 방지, 반복 머리글, 중복 부록 차단, 빈 PDF 페이지 확인, 누락/외부 이미지 경로 차단과 6열 초과 입력 차단을 보강했다.
- `scripts/opencode_handoff.py`, `scripts/package_experiment08_handoff.py`: 최신 handoff template 및 패키징 대상에 의미 검수 구조와 새 검수 모듈을 포함했다.
- `skill/synthesis-report/SKILL.md`, `skill/synthesis-report/references/report-rules.md`: 오래된 버전 번호 및 2차 검수 명칭을 정리하고 구조화 자동 검사와 수동 의미 검수의 경계를 명확히 했다.
- 회귀 테스트를 확장하고 통합 bundle을 최신 지침 해시로 재생성했다. Experiment01~08 원본과 `celecoxib-evidence.md`의 화학 결과는 변경하지 않았다.

## 오류 유형별 검수 계약

회귀 테스트는 잘못된 pyrazole N 연결, S02 탈알코올화 설명, S01 반응물에 S02 접근성 수치 연결, RDKit/MOPAC 인덱스 혼동, MP보다 낮은 온도에서 순물질을 액체라 단정, ASKCOS amount를 eq로 확정, EPI 물질 행 누락, DRFP 회귀기·설정 혼동, MOPAC 시도 간 수치 혼합 및 단계 통합 논의 누락을 실패시켰다. 해당 오류를 명시적으로 정정하거나 용액 상태와 순물질 상태를 구분한 정상 사례는 거짓 차단되지 않았다.

그림의 축·범례·캡션과 실제 이미지 내용, 상세 반응기작 및 화학적 타당성은 자동 검수로 완전히 판정할 수 없다. 11개 의미 검수 항목과 그림 시각 검수 기록은 Solar 작성 후 사람이 실제 본문과 원본을 대조해야 한다. 검수자가 실제 검토하지 않은 항목은 PASS로 기록할 수 없다.

## 실행 검증

- `python -m compileall -q scripts tests`: 통과.
- `python -m unittest discover -s tests -v`: **109/109 통과, 실패 0, 오류 0, skip 0**. 기존 테스트를 삭제하거나 skip하지 않았다. Windows Word COM 20/21쪽 시험도 포함된다.
- `python scripts/project.py check`: `preparation_valid`. 체크는 파일 준비만 확인하며 구조나 모델 검증을 주장하지 않는다.
- `python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`: 성공, `ready_for_report=true` (근거 기록 커버리지 상태).
- `python scripts/opencode_handoff.py check`: `preparation_valid`.
- `python scripts/opencode_handoff.py select-latest`: v23 선택, 실패한 더 최신 후보 0건, 모델/API 호출 없음.
- Microsoft Word COM 16.0: 정확히 20쪽 fixture 통과 및 Word PDF 20쪽 확인. 21쪽 fixture는 Word가 실제 21쪽으로 재페이지화한 후 차단했으며 DOCX/PDF/layout JSON을 만들지 않았다.
- 한글, 표, 기존 Celecoxib 2D 구조 PNG가 든 별도 smoke test: Markdown→DOCX→Word COM/PDF 완료. DOCX에서 본문 Normal 11pt, Malgun Gothic, A4 210×297mm, 사방 20mm, 표 1개, 실제 구조 이미지 1개를 확인했다. Word와 PDF 모두 1쪽이며 출력 파일 SHA-256과 검증 JSON이 일치했다.
- DOCX-only, PDF-only, 동시 출력, 기존 출력 덮어쓰기 방지, 렌더러 부재 및 변환 실패 차단은 109개 전체 테스트에서 실행 검증했다.
- LibreOffice는 사용 가능한 명령/렌더러를 찾지 못해 비교 미실행. Word COM을 실제 렌더러로 사용했다.
- 최종 Solar 보고서가 없으므로 최종 본문의 의미 검수나 실제 제출본 페이지 검증은 아직 수행할 대상이 없다.

## 최신 준비 자료

- 통합 bundle: `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`
- handoff v23: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/final-preflight-prepared-v23/`
- Solar 요청 파일: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/solar_pro4_request_preflight_v23.md`
- bundle SHA-256: `bd97ae9bc3e662879ea6887aae641f64e98b247229d1aed74ed090cde0c46322` (root와 v23 bundle 바이트 동일)
- handoff manifest SHA-256: `a36d929b356c4a3f52a2693c50bae4e235104bb570a75de7b227946e28b5f810`
- 요청 파일 SHA-256: `888b23cae2e7727fa7988c672441654e81867f184706f827145e74b0f6b18120`
- Skill SHA-256: `ebe301a6f716e319b5c9bd002e1b4874d78fab0c846ececf41c564a8bcb97f8e`
- report-rules SHA-256: `6036ca477038442ee6e7869140d9f868208a5e9625c98182ccc724c4b8ac2f0d`
- 대상별 근거 `celecoxib-evidence.md`는 report bundle의 target evidence 경로 및 해시 기록에 포함된다. 실험 원본 경로와 그림 해시는 handoff manifest에 수록된다.
- 요청 모델은 handoff 메타데이터 `upstage/solar-pro-4`로 기록했다. 이는 실제 provider 연결, Solar 호출, 세션 모델 확인 또는 저자 인증을 뜻하지 않는다.

## GitHub 및 인수인계

- 검수 코드·Skill·테스트 커밋 `f67b40003a62a036b507aa89445f8eb63344925f`와 handoff/report 커밋 `dcfddb72b701cf6d66e957aac9190aa950904578`를 main에 push했고, 두 시점 모두 원격 SHA를 확인했다.
- v23이 선택된 상태로 handoff ZIP을 만들었다. 첫 패키지는 479개 추적 파일, 5,925,210 bytes였고 내부 CRC 및 개별 SHA-256을 검증했다. root와 ZIP handoff bundle SHA 일치도 패키저에서 검사했다.
- 첫 ZIP을 별도 임시 경로 `C:\Users\elsan\AppData\Local\Temp\OSF_independent_dcfddb7_wmly705c`에 풀었다. `PYTHONPATH` 제거 상태에서 manifest 479개 파일 해시 확인, compileall, 전체 **109/109 테스트**가 통과했다.
- 이 결과를 포함한 최종 ZIP을 최신 원격 main과 일치하는 소스로 다시 생성했다. 479개 파일의 CRC 및 manifest SHA-256 검증이 통과했다. 최종 아카이브를 별도 경로 `C:\Users\elsan\AppData\Local\Temp\OSF_independent_dcfddb7_r99d9lli`에 다시 풀어 compileall 및 **109/109 전체 테스트**를 통과했다(PYTHONPATH 미설정). 이후에는 실행 코드·테스트·bundle을 바꾸지 않았다.
- 최종 ZIP: 5,925,476 bytes, SHA-256 `fabb755c194587b85ab755418ea245307b737c3d78c92c9ca90dafb8f6011ff5`. 외부 manifest SHA-256 `0bcdbad8f432f328ac2076e40e26e52b0e6be0844ea01244b10f41bbc27432f5`. 이 문서만 후속 갱신할 경우 ZIP을 재생성하고 해시를 다시 확인한다.
- ZIP 출력 경로: `C:\OrganicSynthesisWorkspace\handoff\OrganicSynthesis_Final_Handoff.zip`; 외부 manifest: `C:\OrganicSynthesisWorkspace\handoff\OrganicSynthesis_Final_Handoff.manifest.json`.

## 보고서 작성 상태와 한계

현재 준비자료는 Solar Pro 4가 최신 Skill, 참조 문서 및 v23 bundle을 읽고 새 보고서 작성을 시작할 수 있는 상태다. 제출 DOCX는 한국어, 본문 11pt, 전체 최대 20쪽 기준을 유지한다. 모델/화학 결과의 사실성은 보고서 작성 뒤 원본 대조 및 의미 검수로 확정해야 한다. Word 페이지 시험은 fixture에 대한 검증이며 최종 보고서 페이지 수를 보증하지 않는다.