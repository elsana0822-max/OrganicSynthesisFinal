# Final pre-report verification

Date: 2026-12-15

This is an offline consistency and document-generation check for the existing integrated run `runs/celecoxib-20261214-experiment01-askcos-local`. No chemistry model was run, no software was installed, and Solar Pro 4 was not called.

## Results checked

- The report bundle embeds the current `synthesis-report` Skill and all three report references. Their embedded content SHA-256 values match the current source files.
- All 29 bundle evidence records resolve to files and match their recorded SHA-256 values. All 81 path references found in `results.json`, `manifest.json`, and the Experiment06 record resolve relative to the repository or integrated run.
- The bundle figure manifest contains eight figures; every referenced file exists and its byte hash matches. The three final Discovery Studio viewport figures are also linked from the Experiment06 follow-up record and have matching hashes.
- The WSKOW v1.42 follow-up is recorded as 4.341 mg/L at 25 °C (log S −4.944 mol/L), with log Kow 3.47 passed as user input and melting point left blank. The original `.dat`, screenshot, Experiment06 JSON, report, integrated results, and bundle preserve this as a model estimate, not a measurement. Earlier KOWWIN/MPBPWIN records still describe only their initial run.
- Discovery Studio is recorded as visualization only: three complete CPK viewport figures from existing RDKit ETKDGv3/MMFF conformers; no structure optimization, calculation, or accessibility analysis. The earlier clipped screenshot remains identified as an initial capture.
- Accepted Celecoxib AI yields remain null; blocked/out-of-domain statuses and the exploratory Yield-BERT/DRFP results are not converted to yield percentages.

## Executed checks

- `python scripts/project.py check`: `preparation_valid`. This is a project-file check, not chemical-structure or model validation.
- `python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local`: succeeded; `ready_for_report=True` means evidence-coverage checks passed.
- `python -m unittest discover -s tests -q`: 62 tests passed.
- `python scripts/opencode_handoff.py check`: `preparation_valid`; `version`: OpenCode `v2.5.1`. No model was called.
- `scripts/prepare_solar_pro4_request.py` generated `runs/celecoxib-20261214-experiment01-askcos-local/opencode/solar_pro4_request_preflight_20261215_final2.md`; the request records `model_called: false` and `model_identity_pending: true`.
- DOCX renderer smoke test used Korean test Markdown, a table, and the existing Celecoxib Discovery Studio figure. The DOCX ZIP passed integrity validation and contained one table, one embedded image, 57 Hangul characters, and Malgun Gothic/East Asian font declarations. Word/LibreOffice visual pagination and final page count were not verified. The test document is not a submission report.

## Solar Pro 4 handoff boundary

The evidence bundle and static report request are prepared. The actual provider/model identifier has not been confirmed from the user's available `/models` list, so a provider-specific OpenCode handoff was not created. No model identifier was guessed, and no Solar Pro 4 call or final report body was produced. `ready_for_report` is an evidence-coverage status only; the rendered report still needs layout inspection and a page-count check after Solar Pro 4 authors it.
