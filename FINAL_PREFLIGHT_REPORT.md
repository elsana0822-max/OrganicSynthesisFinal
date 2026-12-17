# OrganicSynthesisFinal report-authoring preflight

Date: 2026-12-17
Scope: report-writing controls, historical handoff preservation, release gating, and offline verification. No chemistry experiment, model inference, paid API call, Solar Pro 4 call, or final report authoring was performed.

## v14 incident

The available OpenCode logs confirm the report session ran from a stale user-profile checkout, explicitly read its `final-preflight-prepared-v14` prompt and bundle, and rendered `celecoxib_report_final_v14.docx` with `scripts/render_report.py`. That checkout was not the canonical workspace repository and lacked `skill/synthesis-report/references/celecoxib-evidence.md`. The renderer recorded `rendered_page_count_unverified`; no content, layout, or Word page-gate invocation appears in the available session logs.

Read-only Microsoft Word COM 16.0 repagination confirmed 32 pages. The original file hash is `cef861a36481cad36be42958f58654f2e8aa194cb88a8b193caf8f9f09825a21`. The report-content gate failed with 152 findings across seven semantic criteria. The DOCX was not modified. Session metadata confirms OpenCode 2.5.1, Upstage, model ID `solar-pro4`, variant `medium`; context and output limits were not recorded. Details are preserved in `verification/report_authoring_control/incident_v14.json` and `v14_content_gate.json`.

Confirmed cause: the session used an older checkout and v14 materials while v23 existed in the canonical clone, and no enforced final-output gate was used. The logs cannot establish whether every instruction was read, or recover the session context/output limits. See the incident JSON for the full confirmed/unconfirmed split.

## Active and archived paths

- Sole active handoff: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- Sole fixed authoring request: `prompts/REPORT_IN_OPEN_CODE.md`
- Historical handoffs and old request prompts: `archive/historical_handoffs/`
- Drafts/reviews: `report/staging/<session-id>/`
- Official releases: `report/final/<release-id>/`

The selector validates only `opencode/current`; it does not scan or fall back to archived versions. Missing/corrupt current files, instruction-hash mismatch, bundle mismatch, or request mismatch fail closed. Historical materials remain in GitHub but are excluded from active selection and the handoff ZIP. `.gitattributes` preserves archive and current-handoff bytes so the recorded hashes survive checkout.

The archive migration contains 52 move entries and 130 historical files. The latest audit verified pre/post hashes for 108 files (all 103 files in prepared handoff directories and five request prompts). For 22 leaf request prompts the original pre-move hashes were not captured because the initial inventory helper treated a file as a directory. A same-volume rename was used and their present hashes are recorded; equality to a missing baseline is not claimed. Five prompts matched an independent read-only checkout or Git-history blob. All five archived current generations independently match their six-file preservation manifests. The limitation is recorded in `verification/report_authoring_control/archive_integrity.json` and the archive manifest.

## Official release gate

`scripts/finalize_report.py` is the only supported publisher into `report/final/`. It requires a verified current handoff, bound draft/session/review records, current Skill hashes, content review, A4/20 mm/11 pt document checks, <=6 table columns, non-splitting/repeating table headers, embedded non-duplicated images, actual Word/LibreOffice rendering, and <=20 rendered pages. DOCX and PDF are produced from the same normalized DOCX. Publication occurs only after all gates pass and the reviewed/returned file hashes match. Direct rendering into `report/final/` is rejected.

The gate cannot prevent a model from creating an unreviewed file outside the official release path. It blocks official approval/publication unless the required checks and evidence are present. It also cannot cryptographically authenticate exported external-session logs or independently prove chemical correctness; the required human/source-based semantic review remains necessary.

## Retained academic and chemistry review rules

- Solar Pro 4 authors the Korean report body; no report was generated in this preflight.
- A4, 20 mm margins, 11 pt body, target 15–18 pages, hard maximum 20 pages.
- Existing Celecoxib-specific semantic checks and row-local molecule/step/atom/evidence bindings remain enabled.
- S01/S02 mechanism and pyrazole substitution checks, salt/SMILES distinctions, ASKCOS/Parrot candidates and units, Yield-BERT/DRFP limits, MOPAC run/GNORM bindings, EPI Suite states, Discovery Studio/RDKit distinctions, figure/caption review, and failed/unavailable outcomes remain in the Skill and content review template.
- AI yield remains null; literature yields are separate. Partial MOPAC optimization is not described as full convergence or a reaction barrier.
- Automated checks are not presented as complete chemical validation. The reviewer must record actual report locations and inspect figures and chemistry.

## Verification performed

- Full local regression suite: **118/118 passed**.
- Independent handoff ZIP extraction (Windows `tar` to a short path): **118/118 passed**; `compileall`, `project.py check`, fixed-current selection, and finalizer current verification passed. ZIP CRC and every packaged-file SHA-256 passed. The ZIP excludes archive history and final reports.
- Word COM 16.0 layout test: an actual 20-page generated DOCX passed; 21-page and 32-page documents were blocked. The test also checked Word-exported PDF page count for the 20-page case. The actual v14 report measured 32 pages and failed content review.
- Python `compileall -q scripts tests`: passed locally and in the independent ZIP extraction.
- `project.py check`: `preparation_valid`; this is a file/readiness check, not chemical or model validation.
- `opencode_handoff.py verify-current` and `finalize_report.py verify-current`: selected only the fixed current path and verified the manifest, bundle, request, Skill references, and figure hashes.
- `verify_historical_handoffs.py`: passed with the explicit 22-file pre-move hash gap above.
- LibreOffice was not found; Word COM was available and used.

At the time of this verification record, the current root/current handoff bundle SHA-256 is `9f80ef585e22883e45411920ed4d77a8224a00d24597ec37ca9cd22d8dda3b5a`; current handoff manifest SHA-256 is `707c4e410f812151afc77116aafaa24a8e3d9ad1ebafce4a22878f761e5b941e`; fixed request SHA-256 is `6619fb42072f7ad2289bead2c273974c1ad67c35e7c2756d6fd3d5089a4b8502`. Skill/reference hashes are recorded in the current handoff manifest.

The independent ZIP build tested here was sourced from GitHub-synchronized commit `aa457f3499f6a74cf697d9f1e7bd2bf35782179f`. The final package is regenerated after this preflight record is committed; its exact SHA-256 and source commit are recorded in the external handoff manifest and final completion message.

After this report was committed at `1e8eeefdd174cac39586037c1798e1a6dd213063`, the regenerated final ZIP was independently extracted to `C:\OH3`. In that exact package, `compileall`, `project.py check`, fixed-current selection, finalizer current verification, and the full suite all passed; the full suite reported **118/118**. The ZIP had 484 verified entries, passed CRC and entry SHA-256 checks, excluded archive history and final reports, and contained byte-identical root/current bundles. Its SHA-256 is `f393f42a3f36fe56edd6721ad4f4449936626807ef9c738b01c16e0b6f5f8d19`; the external manifest binds the package to source commit `1e8eeefdd174cac39586037c1798e1a6dd213063`.

## Readiness decision

**READY_FOR_SOLAR (authoring preparation only).** Use the sole fixed paths above. Before writing, OpenCode must verify the current manifest and hashes, read the current Skill/references, confirm the actual Solar Pro 4 provider/model/settings for that session, and write only into staging. The report is not approved until the official finalizer passes. No claim is made about the content or page count of a not-yet-written final report.
