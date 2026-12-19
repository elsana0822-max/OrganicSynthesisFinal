# OrganicSynthesisFinal project rules

- The target is the user's confirmed Celecoxib. Do not change it.
- Preserve Experiment01?08 originals, analysis, failures, prior reports, archives, and user files. Do not rerun completed chemistry or models unless explicitly requested.
- Keep AI estimates, literature observations, program database references, chemical interpretation, and missing/failed results distinct. Never turn a null yield into a number or a literature yield into an AI prediction.
- Do not restore, re-extract, re-download, or execute the quarantined `mopac-bz.exe`; do not change antivirus settings or exclusions.
- Report authoring is model-independent. The user's chosen model follows the same Skill, evidence, content checks, renderer, human visual review, and quality-approval path. The professor requires Solar Pro 4 for course submission; this is submission guidance, not a software gate.
- Use only the fixed `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` handoff. Verify it before writing. Never fall back to archived handoffs.
- For ordinary report writing, return the checked preview without generating session/review records or manually transcribing hashes. Never claim a model that was not used. Formal publication requires actual session evidence.
- Use `finalize_report.py preview-draft` for an ordinary layout-checked review copy. For delivery, run `finalize_report.py verify-preview --docx <returned docx_path>` and require exit 0, PASS_DELIVERY_ASSETS_ONLY, 14 data tables, 10 actual figures and matching delivered-file hashes. No manual DOCX or unchecked fallback; if tooling is unavailable, return the draft and actual failure only. Only when the user separately requests publication into `report/final/` and actual evidence is available, use `render-draft` then human review then `approve-render`. Never write directly to `report/final/`; do not use the disabled one-step finalize command.
- Preserve the Korean report contract: A4, 20 mm margins, 11 pt body, preferred 15?18 pages, maximum 20 pages, ten required figures, complete experiment findings, and all existing chemical semantic checks.
- Do not commit API keys, credentials, personal data, model weights, virtual environments, or redistribution-restricted datasets. Do not change external system settings without authorization.
