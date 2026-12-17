# Report authoring control: final preflight

Date: 2026-12-17
Scope: report-writing control, content/layout gates, historical handoff preservation, and offline validation only. No chemistry experiment, model inference, paid API call, or final report authoring was performed.

## Incident investigation

Available OpenCode history confirms that the report-writing session used an old user-profile checkout and explicitly read its `final-preflight-prepared-v14` handoff, prompt, and bundle. That checkout was not the canonical workspace clone and lacked `skill/synthesis-report/references/celecoxib-evidence.md`. The session rendered a DOCX with `scripts/render_report.py`; the renderer marks page count as unverified. No `report_content_gate.py`, `report_layout_gate.py`, or `word_page_gate.ps1` invocation was observed in the available session history.

The returned v14 DOCX was independently opened read-only by Microsoft Word COM 16.0 and repaginated to 32 pages. Its SHA-256 was `cef861a36481cad36be42958f58654f2e8aa194cb88a8b193caf8f9f09825a21`. The current report content gate, run against that DOCX with the pending review template and current bundle, returned FAIL with 152 failures. The report was not modified. Session metadata confirms OpenCode 2.5.1, Upstage provider, `solar-pro4` model ID, and `medium` variant. Context and output limits were absent and remain unverified.

Confirmed causes and unconfirmed details are recorded in `verification/report_authoring_control/incident_v14.json`; the actual gate failure record is `verification/report_authoring_control/v14_content_gate.json`.

## Current-only repository structure

- Active preparation: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- Sole user-facing request: `prompts/REPORT_IN_OPEN_CODE.md`
- Historical inactive handoffs and request prompts: `archive/historical_handoffs/`
- Author drafts and reviews: `report/staging/<session-id>/`
- Official approved releases: `report/final/<release-id>/`

The active selector validates only the fixed current path and does not enumerate or fall back to old versions. Current-generation updates archive the previous current folder after recording every file's SHA-256. Historical material is included in GitHub but excluded from active selection and handoff ZIP packaging.

The migration moved 52 entries containing 130 files. Exact pre/post SHA-256 comparison passed for 109 files: all 103 files within historical handoff directories and 6 prompt leaves matched to Git history or a separate read-only clone. Separately, all 18 files across three current-generation archives match their preservation manifests. The initial migration inventory failed to hash 21 leaf request prompts before moving them. The move was a same-volume rename and post-move SHA-256 values are recorded, but equality to an uncaptured pre-move hash is not claimed. This limitation is detailed in `verification/report_authoring_control/archive_integrity.json` and `archive/historical_handoffs/archive_manifest.json`.

## Fail-closed official release path

Only `scripts/finalize_report.py finalize` can publish into `report/final/`. It verifies current handoff and bundle hashes, the staged draft and session record, Solar identity/settings and Skill-read evidence, content review, normalized document geometry, actual Word/LibreOffice pages, PDF generation, and output hashes. It publishes by atomic directory rename only after all checks pass. Render/layout scripts reject direct writes to `report/final/`.

The finalizer's automated checks do not prove that an external session export is authentic or that chemistry is correct. They enforce a recorded evidence chain and require the review record to state that each rendered page and semantic item was actually inspected. Chemical correctness remains a source-based review responsibility.

## Report constraints retained

- Korean report, Solar Pro 4 authored body.
- A4, 20 mm margins, 11 pt body, maximum 20 pages; target 15–18 pages.
- Default DOCX and PDF are generated from one normalized DOCX.
- Existing 11 Celecoxib semantic checks and model/step/molecule/atom binding rules remain enabled.
- AI yield stays null; literature yield is kept separate. MOPAC GNORM limitations and all failures remain visible.

## Verification records

The final run records below are generated after the complete regression suite and GitHub synchronization. `READY_FOR_SOLAR` applies only to the report-writing preparation controls; it does not mean a report has been written or its final contents/pages have been verified.
