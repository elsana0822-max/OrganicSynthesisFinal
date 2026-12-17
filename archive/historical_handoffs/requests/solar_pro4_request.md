# Solar Pro 4 report request — prepared, not executed

Run: `celecoxib-20261214-experiment01-askcos-local`  
Evidence bundle: `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`  
Skill: `skill/synthesis-report/SKILL.md`
OpenCode version observed: `opencode v2.5.1`

## Before writing

In OpenCode, inspect `/models` and select the actual Solar Pro 4 provider/model entry. This file does not assert a provider ID or prove a model is available. If Solar Pro 4 is not listed, stop before writing the report and retain this request. Record the exact selected provider/model ID and `opencode --version` in a new immutable `opencode_handoff.py prepare --mode report` handoff; do not call any alternative model.

## Request to paste into the verified OpenCode Solar Pro 4 session

Call/read the `synthesis-report` Skill and all references it requests. Read `runs/celecoxib-20261214-experiment01-askcos-local/report_bundle.json`, source raw outputs it links, `analysis/experiment02/EXPERIMENT02_REPORT.md`, and `analysis/experiment03/EXPERIMENT03_REPORT.md`. Prepare the final Korean project report from this evidence and the Skill rules. Use the existing Celecoxib route, conditions, partial/failed outcomes, model domains, and figures. Keep literature yields separate from AI yields; accepted AI yields are null. Report MOPAC calculations as partial because no best geometry met GNORM=0.1; do not call the Matplotlib/RDKit 3D image a Discovery Studio result. Distinguish the AI route from the literature-expanded S01 step, and label mechanism as chemical interpretation. State that `ready_for_report` checks evidence coverage only.

Save a draft only under this run's verified report handoff after the model identity and handoff are checked. Do not rerun chemistry models or change target compound. The report body must be authored by Solar Pro 4; style improvements should be made by revising the Skill prompt and regenerating, not by manually editing report prose. Final output remains limited to the course requirement (20 pages max, DOCX/PDF) and must not be marked submission-ready until page count and authorship evidence are reviewed.

## Preparation state

- Evidence coverage: complete (`ready_for_report` in the bundle is a record-coverage check only).
- Solar Pro 4 API/model call: not made.
- Final report body: not written.
- Exact OpenCode provider/model ID: pending `/models` confirmation.


최신 Experiment06 후속 증거를 우선한다. 초기 잘린 DS 캡처는 제외하고 전체 구조 그림 3개를 사용한다. 4-sulfamidophenylhydrazine은 유리 염기 시각화이며 실제 문헌 투입 hydrochloride와 구분한다. WSKOW v1.42 물 용해도 4.341 mg/L (25 °C)는 log Kow 3.47 입력, 녹는점 미입력 추정값이다.
