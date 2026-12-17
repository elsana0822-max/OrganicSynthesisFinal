# OrganicSynthesisFinal 최종 사전검증 기록

- 확인 기준일: 2026-12-16 (Asia/Seoul)
- 통합 run: `runs/celecoxib-20261214-experiment01-askcos-local/`
- 대상/대표 경로: Celecoxib / `AIz-R01-LITEXP`
- 최종 보고서 본문: 아직 생성하지 않음

## GitHub 동기화

원격 `main`에서 `cf6b827edc69c9fd635b3dd88633cbb1aeb68d0f` 이후 변경사항을 확인하고 로컬 `main`을 fast-forward했다. 이전 로컬 작업과 미추적 파일은 삭제하지 않았다. 최종 검증 수정은 GitHub `main`에 반영했으며, 정확한 소스 커밋은 ZIP 외부 및 내부 manifest에 기록되어 있다.

## 패키징 import 오류 수정

`tests/test_aizynth_import.py`는 `scripts/run_aizynth.py`와 그 sibling 의존성인 `scripts/draw_structures.py`를 직접 import한다. `run_aizynth.py`의 트리 정규화·실행 보조는 표준 라이브러리 중심이며, 테스트는 모델 호출을 mocking한다. `scripts/solar_report.py`는 `project.py`와 `render_report.py`에 의존한다. 이 파일들은 패키지 대상에 포함한다. 패키징에서 테스트 파일이나 실패를 제외하지 않는다.

## 검증 결과

- 로컬 `python -m unittest discover -s tests`: **63개 통과, 0 실패**.
- 수정한 패키징 코드를 사용해 ZIP을 생성하고 저장소 외부의 새 임시 디렉터리에 압축 해제했다. 추출 폴더에서 `PYTHONPATH`를 비우고 동일한 unittest 명령을 실행해 **63개 통과, 0 실패**를 확인했다.
- 독립 추출 트리에서 `run_aizynth`, `draw_structures`, `solar_report`, `project`, `model_io`, `render_report`가 추출된 `scripts/`에서 로드됨을 확인했다. 원본 저장소가 `sys.path`에 없음을 검증했다.
- `python -m compileall -q scripts tests`: 성공.
- `python scripts/project.py check`: `preparation_valid`. 이 점검은 파일 준비 상태이며 화학 구조 검증 또는 모델 실행을 뜻하지 않는다.
- 기존 통합 run의 `project.py bundle` 재생성: `ready_for_report=True`. 최신 Skill과 참조 문서 4개가 삽입되며 내용 해시가 일치한다. 이 상태는 근거 기록 준비를 나타내며 화학적 타당성 보증이 아니다.
- 최신 OpenCode handoff 오프라인 검증: 성공. `model_called=false`; Solar Pro 4 요청은 준비 상태이며 실제 호출은 하지 않았다.
- DOCX smoke test: 한글 본문, Normal 스타일 11pt, 표 1개, 실제 RDKit 구조 그림 1개 삽입 확인.
- 문서 변환 메타데이터는 페이지 수를 미검증으로 표시한다. 최종 보고서가 아직 없으므로 최종 쪽수는 평가하지 않았다. 보고서 생성 후 DOCX를 PDF로 변환하여 모든 페이지를 확인하는 절차를 유지한다. 최대 20쪽 충족은 최종 파일 생성 후 판정한다.
- Experiment08 SHA-256 manifest 34개 파일과 참조 파일 경로 검산: 오류 없음. Discovery Studio 재시도 JSON과 두 화면 캡처의 경로 및 해시가 연결된다.
- 패키저는 포함 파일에서 API key/token 패턴을 검사하고, 모델 가중치·설치파일·가상환경·비밀정보를 제외하도록 설정되어 있다.

## Experiment01~08 근거와 미해결 한계

- 실험 원본과 과거 실패 기록을 유지했다. AiZynthFinder, ASKCOS, Parrot 결과는 기존 근거를 사용하고 추론을 반복하지 않았다. SynthEx는 실패 기록으로 보존한다.
- AI 수율은 유효한 적용 범위 및 척도 변환 근거가 없어 `null`이다. 문헌의 단계 분리수율 100% 및 90%는 AI 값과 분리한다.
- EPI Suite Experiment08 예측: ethyl trifluoroacetate MP/BP −85.17/60.16 °C; diketone 56.47/268.17 °C; sulfamidophenylhydrazine neutral free base 131.93/351.92 °C. 모두 모델 추정값이며, hydrazine hydrochloride 염의 값으로 해석하지 않는다. EPI의 기존 Celecoxib 및 4-methylacetophenone 결과는 재사용했다.
- Experiment06 Discovery Studio 전체 분자 이미지 3개와 Experiment07/08 RDKit 분석을 구분한다. 사용자가 Setup 창을 승인한 뒤 기존 SDF가 Client에서 열렸지만, 이번 재시도에서도 Graphics 뷰포트가 검게 남아 새 DS 분자 렌더링, Fit-to-screen, 반응 중심 라벨·거리 측정은 실패했다. `analysis/experiment08/discovery_studio_retry.json`과 캡처에 기록되어 있다.
- OpenCode/Pi/Feynman 동일 모델 비교는 provider·비용·quota를 검증하지 못해 미실행이다. MOPAC은 재실행하지 않았고 GNORM 미충족 상태를 유지한다.
- 교수님 강의자료 원본은 제공되지 않았다. 평가 기준은 저장소의 `docs/COURSE_ALIGNMENT.md` 및 사용자 제공 과제 요건을 기준으로 준비했으며, 강의자료를 직접 확인했다고 주장하지 않는다.

## 보고서 작성 직전 판정

보고서 생성 자료는 준비되었다. Solar Pro 4가 최신 Skill을 읽고 한국어 DOCX를 생성할 수 있다. 설정은 본문 11pt, 최대 20쪽, 이상적 목표 약 15쪽, 구조 그림 포함이며 사람이 보고서 문장을 직접 고치는 방식은 금지한다. 문체나 사실 오류가 있으면 지침 또는 근거를 수정하고 Solar Pro 4 재생성을 요청한다. 작성 모델·세션 및 사용 가능한 출력 이력은 handoff 절차에 따라 기록한다.

이번 기록은 검증 준비 상황을 설명한다. 성공하지 않은 DS 작업, AI 수율 미산출, GNORM 제한 및 하네스 비교 미수행을 성공으로 간주하지 않는다.

## CRLF/LF hash normalization

Windows working-tree files may use CRLF while Git blobs use LF, so their raw byte SHA-256 values can differ even when text is identical. `project.py` now removes a UTF-8 BOM and normalizes CRLF/CR line endings to LF before hashing text included in the report bundle. A regression test confirms equal bundle text and hashes for LF and CRLF inputs. Experiment08 keeps captured-byte EPI hashes and adds `raw_summary_sha256_lf_normalized` fields for portable text comparisons. Source files remain preserved; the ZIP manifest separately hashes the exact archived bytes.
## 2026-12-16 설정 동기화 후속 검증

GitHub `main`의 상태 정리 커밋 `48e8d8e9854053490c54e41b27630154981ae1c4`를 fast-forward로 반영했다. 과거 Experiment06–08 스냅샷은 이력으로 유지하고 현재 프로젝트 설정을 우선하도록 시작 안내서의 오래된 Discovery Studio 문구를 수정했다. 최신 report bundle을 재생성하고 OpenCode의 Solar Pro 4 요청 자료를 `final-preflight-prepared-v11`으로 오프라인 준비했다(`model_called=false`). 재검증 시 전체 63개 단위 테스트가 통과했고 `project.py check` 및 OpenCode 오프라인 점검은 `preparation_valid`였다. 이 상태는 보고서 근거 준비를 뜻하며 화학적 타당성이나 최종 DOCX 페이지 수의 검증은 아니다.

## 2026-12-16 requested v13 synchronization

The interim v13 changes from the previous task were reverted with normal commits; no history was rewritten. Based on the corrected request and current main through `455040bdb67bcf9787d0d179dfb2e2d9c7a0e681`, the report bundle and v13 OpenCode handoff were regenerated. The environment check found OpenCode 2.5.1, stored Upstage credential entries, and `upstage/solar-pro4` in the model catalog; no active default model is set. The v13 handoff records `max` as the recommended reasoning level while preserving the user's actual selection. It does not impose development/final stage settings. API credentials were not read and no model call was made.

The Upstage official API alias, endpoint, published limits, runtime observation, and source-document hashes are recorded in the v13 runtime profile. The actual model selected in the eventual report-writing session and whether its reasoning parameter is applied remain unverified until that session. This update is preparation only; it did not rerun experiments or author the final report.


## 2026-12-17 ?15 automatic preparation selection

GitHub main was fast-forwarded from `76cfc3b` to the latest fetched commit `56d12ae`, which adds Skill ?15 and aligns the report entry instructions. The integrated run bundle was regenerated. A no-argument offline selector (`python scripts/opencode_handoff.py select-latest`) now checks numbered preparations newest-first and validates each candidate's manifest artifacts, current report bundle, instructions, evidence sources, and figures before selection. It selected `final-preflight-prepared-v14` as the latest verified report handoff; no newer candidate was rejected, and no model/API call was made. The report bundle carried in v14 has SHA-256 `fcb333fdd8d34fbb76da35b980feb663ceadfb909602f531a58a66b274104baf`; its instruction hashes are recorded in the handoff manifest and runtime profile.

Validation: 65/65 unit tests pass locally and in an independent extraction of the handoff ZIP; `project.py check` returns `preparation_valid`; archive CRC, entry hashes, latest handoff inclusion, and the archived versus standalone run-bundle hash were verified. This evidence-coverage status does not certify chemical validity or report authorship. No chemistry experiment, model inference, or final report was run or written.


## 2026-12-17 report generation and page-gate preflight

Latest GitHub `main` was fast-forwarded through `ca3b2245b87f190491453b7596f9fc52f4f086ee`. The current Skill and references now specify A4, 20 mm margins, body 11 pt, default DOCX+PDF output from one normalized DOCX, a 14?16 page preference, and a strict 20-page cap. Historical handoff prompts no longer control current report generation. The offline handoff builder now states that the current Skill and bundle are authoritative; an old experiment-specific prompt generator was changed to a pointer to the latest verified handoff.

The layout pipeline defects found and fixed were: the PDF gate required unavailable `pypdf` despite PyMuPDF being installed; the 21-page Word exit code hid the actual page-count result; DOCX-only/PDF-only selections returned misleading hash fields and unintended artifacts; the Word COM script did not match its documented optional-PDF invocation; and the Markdown converter contained a damaged East Asian font name. The layout gate now uses the available PyMuPDF page parser, validates Word's output hash against the exact normalized DOCX, compares Word page count with the exported PDF, can also check LibreOffice when installed, respects requested output modes, writes accurate output hashes, and fails closed on renderer/conversion/page-limit errors. The same document pipeline and tests are included in handoff packaging.

Verification: `python -m unittest discover -s tests` ? **72 passed, 0 failed**; `python -m compileall -q scripts tests` ? passed; `python scripts/project.py check` ? `preparation_valid`. Tests actually generated DOCX/PDF with Microsoft Word COM 16.0: exactly 20 pages passed and 21 pages were blocked without output. DOCX-only, PDF-only, and both-format outputs were tested; PDF and DOCX hashes matched the layout JSON for returned files. A4, 20 mm, 11 pt, Malgun Gothic, image embedding, table width/content checks, missing/escaping image paths, overwrite protection, absent renderer, and conversion failure paths were tested. PyMuPDF was used; `pypdf` is absent. LibreOffice is not installed, so no LibreOffice comparison was possible.

No existing 51-page final Celecoxib report DOCX was found; only four historical DOCX smoke-test files exist. The final report itself does not yet exist, so its page count, final visual layout, and content review remain future checks. Latest current preparation handoff is `final-preflight-prepared-v15`, selected by `python scripts/opencode_handoff.py select-latest`; bundle, current instruction hashes, evidence paths, figures, and manifest were verified. No chemistry experiment, AI model/API call, final report writing, or additional installation occurred. Detailed machine-readable results are in `runs/celecoxib-20261214-experiment01-askcos-local/verification/report_layout_preflight_20261217.json`.
\n

The no-argument compatibility pointer `runs/celecoxib-20261214-experiment01-askcos-local/opencode/solar_pro4_request_preflight_v15.md` selects the same v15 handoff and records its path/hash; it does not call a model.

A separate one-page Word-rendered smoke sample using Korean text, a compact table, and the existing Celecoxib structure image was visually inspected; those elements were legible and unclipped. This does not certify the layout of the not-yet-created final report.
