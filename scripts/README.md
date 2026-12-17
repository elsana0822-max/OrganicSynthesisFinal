# Script entry points

Use the existing run and record artifacts first. Do not rerun chemistry inference that is already present.

## Current offline report-preparation flow

```powershell
python scripts/project.py check
python scripts/project.py bundle --run-dir runs/celecoxib-20261214-experiment01-askcos-local
python scripts/opencode_handoff.py select-latest
python scripts/opencode_handoff.py --help
python scripts/render_report.py --help
python scripts/report_layout_gate.py --help
```

`opencode_handoff.py select-latest` needs no version or attempt path. It scans the integrated run's numbered final-preflight handoffs from newest to oldest and selects the first whose manifest, report bundle, current instructions, source evidence, and figures still validate. It does not call a model. If no candidate passes, refresh the bundle and create a new immutable preparation handoff; do not rewrite old attempts.

`prepare_solar_pro4_request.py` is a compatibility pointer generator. It selects the latest verified immutable handoff and writes only its path/version/hash; it contains no experiment-specific claims and refuses to overwrite an existing pointer. Historical request files are not controlling instructions; use the latest selected immutable handoff and current Skill. After Solar authors the Markdown body, `render_report.py` converts that same prose to DOCX. `report_layout_gate.py` applies the A4/20 mm/11 pt layout, renders the same normalized DOCX to PDF for actual page counting, and writes only the requested output format(s) plus a hash-bearing layout JSON. On Windows it uses Microsoft Word COM; if Word is unavailable, an existing LibreOffice is required. Actual PDF page counting requires an already installed `pypdf` or PyMuPDF. No renderer, PDF parser, conversion failure, or over-limit output is allowed to complete successfully.

`build_experiment06_records.py` attaches the observed Experiment06 software and evidence state. It performs no model/API calls. `project.py bundle` validates local paths and hashes; `ready_for_report` only indicates record coverage. `render_report.py` uses an already available Python environment with `python-docx`; Experiment06 verified the temporary DOCX/table/image rendering smoke test with the existing Python 3.12 installation.

The project environment is notebook-first. Existing inference environments and the ASKCOS WSL2 service are isolated and should only be invoked for a new authorized target/experiment. SynthEx and MOPAC BZ are not to be re-invoked.

## Historical experiment builders

`build_experiment02_artifacts.py`, `build_experiment03_artifacts.py`, and `build_experiment05_records.py` are historical snapshot generators. They contain experiment-date-specific status text and can overwrite current summary files if rerun. Do not rerun them to refresh the current project. Keep their old experiment outputs as history; use the Experiment06 record builder and canonical `project.py bundle` for the latest run.
