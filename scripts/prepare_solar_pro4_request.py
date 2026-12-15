#!/usr/bin/env python3
"""Prepare an OpenCode request after evidence coverage; makes no API/model call."""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from project import build_bundle, resolve_run, ValidationError

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--run-dir',required=True)
 p.add_argument('--output-name',default='solar_pro4_request_pending.md')
 p.add_argument('--opencode-version',default='not verified')
 a=p.parse_args()
 folder=resolve_run(a.run_dir,ROOT);bundle=build_bundle(a.run_dir,ROOT)
 if not bundle['ready_for_report']:
  raise SystemExit('Evidence coverage incomplete; inspect report_coverage.missing before report writing.')
 outdir=folder/'opencode';outdir.mkdir(exist_ok=True)
 out=outdir/a.output_name
 if out.exists():raise SystemExit(f'Refusing to overwrite existing request: {out}')
 rel=folder.relative_to(ROOT).as_posix()
 text=f'''# Solar Pro 4 report request — prepared, not executed

Run: `{bundle['run_id']}`

Evidence bundle: `{rel}/report_bundle.json`

Skill: `skill/synthesis-report/SKILL.md`
OpenCode version observed: `{a.opencode_version}`

## Before writing

In OpenCode, inspect `/models` and select the actual Solar Pro 4 provider/model entry. This file does not assert a provider ID or prove a model is available. If Solar Pro 4 is not listed, stop before writing the report and retain this request. Record the exact selected provider/model ID and `opencode --version` in a new immutable `opencode_handoff.py prepare --mode report` handoff; do not call any alternative model.

## Request to paste into the verified OpenCode Solar Pro 4 session

Call/read the `synthesis-report` Skill and every reference it requires. Read `{rel}/report_bundle.json`, its linked raw evidence and figure manifest, plus `analysis/experiment02/EXPERIMENT02_REPORT.md`, `analysis/experiment03/EXPERIMENT03_REPORT.md`, `analysis/experiment04/EXPERIMENT04_REPORT.md`, `analysis/experiment05/EXPERIMENT05_REPORT.md`, and `analysis/experiment06/EXPERIMENT06_REPORT.md`, plus `analysis/experiment07/EXPERIMENT07_REPORT.md`, `analysis/experiment07/experiment07_results.json`, and `analysis/experiment07/experiment07_manifest.json`. Preserve the partial EPI MPBPWIN coverage (one new structure; three not obtained), RDKit-only approach descriptors, no new MOPAC pKa calculation, and unrun harness comparison. Prepare the Korean report only after checking every listed file and source. Use the verified Celecoxib route, conditions, partial/failed outcomes, model domains, and actual stored figures. Keep literature yields separate from AI yields; accepted AI yields are null. Report MOPAC calculations as partial because no best geometry met GNORM=0.1. The Experiment06 Discovery Studio figures show complete CPK structures from existing RDKit ETKDGv3/MMFF visualization conformers; do not call them optimized geometries or accessibility calculations. Distinguish the AiZynthFinder route from the literature-expanded S01 step, and label mechanism as chemical interpretation. State that `ready_for_report` checks evidence coverage only. Use the captured EPI Suite KOWWIN/MPBPWIN estimates and WSKOW v1.42 result with module, input, method, unit, and source evidence. WSKOW reports 4.341 mg/L water solubility at 25 C using the previously recorded log Kow 3.47 as user input and no melting-point input; describe it as a model estimate, not a measured value. Identify the displayed `MP (exp database)` separately as an unverified EPI database reference, not a model prediction. Do not claim EPI properties that were not run. Do not make additional model/API calls or rerun completed chemistry inference.

Save a draft only under this run's verified report handoff after the model identity and handoff are checked. Do not rerun chemistry models or change target compound. The report body must be authored by Solar Pro 4; style improvements should be made by revising the Skill prompt and regenerating, not by manually editing report prose. Set body text to 11 pt, aim for about 15 pages, and never exceed 20 pages; final output remains Korean DOCX (PDF may be a checked companion) and must not be marked submission-ready until page count and authorship evidence are reviewed.

## Preparation state

- Evidence coverage: complete (`ready_for_report` in the bundle is a record-coverage check only).
- Solar Pro 4 API/model call: not made.
- Final report body: not written.
- Exact OpenCode provider/model ID: pending `/models` confirmation.
'''
 out.write_text(text,encoding='utf-8')
 print(json.dumps({'request_file':str(out),'ready_for_report':bundle['ready_for_report'],'model_called':False,'model_identity_pending':True},indent=2))
if __name__=='__main__':main()
