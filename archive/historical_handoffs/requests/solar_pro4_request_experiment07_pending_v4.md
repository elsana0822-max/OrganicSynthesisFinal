# Solar Pro 4 report request — prepared, not executed

Run: `celecoxib-20261214-experiment01-askcos-local`

Evidence bundle: `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`

Skill: `skill/synthesis-report/SKILL.md`
OpenCode version observed: `v2.5.1`

## Before writing

In OpenCode, inspect `/models` and select the actual Solar Pro 4 provider/model entry. This file does not assert a provider ID or prove a model is available. If Solar Pro 4 is not listed, stop before writing the report and retain this request. Record the exact selected provider/model ID and `opencode --version` in a new immutable `opencode_handoff.py prepare --mode report` handoff; do not call any alternative model.

## Request to paste into the verified OpenCode Solar Pro 4 session

Call/read the `synthesis-report` Skill and every reference it requires. Read `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`, its linked raw evidence and figure manifest, plus `analysis/experiment02/EXPERIMENT02_REPORT.md`, `analysis/experiment03/EXPERIMENT03_REPORT.md`, `analysis/experiment04/EXPERIMENT04_REPORT.md`, `analysis/experiment05/EXPERIMENT05_REPORT.md`, and `analysis/experiment06/EXPERIMENT06_REPORT.md`, plus `analysis/experiment07/EXPERIMENT07_REPORT.md`, `analysis/experiment07/experiment07_results.json`, and `analysis/experiment07/experiment07_manifest.json`. Preserve the partial EPI MPBPWIN coverage (one new structure; three not obtained), RDKit-only approach descriptors, no new MOPAC pKa calculation, and unrun harness comparison. Prepare the Korean report only after checking every listed file and source. Use the verified Celecoxib route, conditions, partial/failed outcomes, model domains, and actual stored figures. Keep literature yields separate from AI yields; accepted AI yields are null. Report MOPAC calculations as partial because no best geometry met GNORM=0.1. The Experiment06 Discovery Studio figures show complete CPK structures from existing RDKit ETKDGv3/MMFF visualization conformers; do not call them optimized geometries or accessibility calculations. Distinguish the AiZynthFinder route from the literature-expanded S01 step, and label mechanism as chemical interpretation. State that `ready_for_report` checks evidence coverage only. Use the captured EPI Suite KOWWIN/MPBPWIN estimates and WSKOW v1.42 result with module, input, method, unit, and source evidence. WSKOW reports 4.341 mg/L water solubility at 25 C using the previously recorded log Kow 3.47 as user input and no melting-point input; describe it as a model estimate, not a measured value. Identify the displayed `MP (exp database)` separately as an unverified EPI database reference, not a model prediction. Do not claim EPI properties that were not run. Do not make additional model/API calls or rerun completed chemistry inference.

Save a draft only under this run's verified report handoff after the model identity and handoff are checked. Do not rerun chemistry models or change target compound. The report body must be authored by Solar Pro 4; style improvements should be made by revising the Skill prompt and regenerating, not by manually editing report prose. Set body text to 11 pt, aim for about 15 pages, and never exceed 20 pages; final output remains Korean DOCX (PDF may be a checked companion) and must not be marked submission-ready until page count and authorship evidence are reviewed.

## Preparation state

- Evidence coverage: complete (`ready_for_report` in the bundle is a record-coverage check only).
- Solar Pro 4 API/model call: not made.
- Final report body: not written.
- Exact OpenCode provider/model ID: pending `/models` confirmation.
