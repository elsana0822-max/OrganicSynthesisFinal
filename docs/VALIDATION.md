# Offline validation record

Validation is run with the existing Python environment; it does not call remote chemistry models or any report-authoring model. Tests may use clearly synthetic fixtures and must not be interpreted as chemical predictions.

## Experiment06 checks

- `scripts/build_experiment06_records.py` attaches the observed EPI Suite outputs, Discovery Studio partial GUI evidence, Pi/Feynman CLI state, resource measurements, and existing experiment references to the integrated run.
- `scripts/project.py check` validates project configuration and required files.
- `scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local` validates local evidence paths/hashes and assembles the report bundle. `ready_for_report` is a record-coverage check, not a chemistry validation or optional-analysis completion claim.
- `scripts/current_report_handoff.py prepare` refreshes the fixed, model-neutral current materials offline; it does not call any model. The older `prepare_solar_pro4_request.py` pointer is retained for compatibility and does not restrict the selected author model.
- The existing unit test suite covers project and model I/O invariants. The Experiment06 preparation must additionally verify the EPI transcribed values against the original screenshot, input structure identifiers against RDKit, all referenced figures/files, and that the route yield values remain null.
- `scripts/render_report.py` can be tested with a synthetic temporary Markdown document and image; do not create a mock final report in the real run folder.

## Scientific scope not asserted by offline validation

File existence, hashes, schema tests, CLI exit codes, and screenshot capture do not establish chemical correctness, experimental reproducibility, model-domain suitability, or measured properties. Actual model output remains linked to its original run logs. EPI Suite outputs are software estimates; the output's “MP (exp database)” entry is separately labeled and is not a prediction. MOPAC structures that missed GNORM 0.1 remain partial. Discovery Studio's cropped CPK capture is not used as a complete report structure image.

## Machine-specific items

Absolute paths are installation evidence only. For reuse elsewhere, resolve model environments, checkpoints, and local service endpoints using the new machine's installation records and `config/model_sources.json`. The report must identify the actual version used and record unverified items as unknown.
