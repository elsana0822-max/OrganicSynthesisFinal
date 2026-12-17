# Report preparation and release commands

All commands run offline unless stated otherwise.

## Current preparation

```powershell
python scripts/current_report_handoff.py verify
python scripts/current_report_handoff.py prepare
```

`verify` checks only the fixed `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`. It never scans numbered versions or falls back. `prepare` refreshes the root bundle, archives a valid previous current generation by hash, and creates a new current handoff. It reads the installed OpenCode version only; it does not start a model session.

Historical handoffs are preserved in `archive/historical_handoffs/` and excluded from active selection and handoff packaging.

## Official report release

Solar-authored Markdown, `author_review.json`, and `session_record.json` belong in `report/staging/<session-id>/`. The only official publishing command is:

```powershell
python scripts/finalize_report.py finalize --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/author_review.json --session-record report/staging/<session-id>/session_record.json
```

It defaults to DOCX and PDF generated from one DOCX. The command checks the fixed current handoff, session evidence, content gate, actual Word/LibreOffice rendering, page count, document geometry, tables, images, and output hashes. Files enter `report/final/<release-id>/` only after every required gate passes. Renderer absence or any missing/failed check blocks publication. `render_report.py` and `report_layout_gate.py` refuse direct writes into `report/final/`.

Other useful offline checks:

```powershell
python scripts/project.py check
python -m unittest discover -s tests
python -m compileall -q scripts tests
```
