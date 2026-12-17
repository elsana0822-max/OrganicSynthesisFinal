# OrganicSynthesisFinal report-authoring preflight

Date: 2026-12-17
Scope: report generation reproducibility, canonical evidence, required figure insertion, and fail-closed release checks. No chemical experiment, model inference, paid API call, Solar Pro 4 call, or final report authoring was performed.

## Incident findings

The latest available image-less report is `C:\Users\elsan\Downloads\Celecoxib_Synthesis_Report.docx` (SHA-256 `d66a5b74353d0d8bd22650a56f1c5bb38de7fc5ff96470cc41820a466442139c`). It contains zero inline drawing objects. The corresponding Markdown at `home/celecoxib_report_draft.md` contained no image links, and the local converter `home/convert_md_to_docx.py` did not implement image insertion. The actual session ran from `C:\Users\elsan`, used a custom converter, and did not call the repository's official `render_report.py` / `finalize_report.py` release path. Available session records show Upstage `solar-pro4`, variant `medium`, and fetches of Skill/current-like material, but no hash-bound proof that the canonical `opencode/current` bundle was read. The exact materials loaded into the writing context therefore remain unverified.

The report's asserted `v14` relationship is not supported by the available logs: this 15-page file does not itself establish that it used the old v14 handoff. It is distinct from the older `celecoxib_report_final_v14.docx` incident, whose recorded original hash is `cef861a36481cad36be42958f58654f2e8aa194cb88a8b193caf8f9f09825a21` and whose Word COM 16.0 count was 32 pages. Reasoning for omitting later MOPAC follow-up values cannot be determined from surviving records.

The direct cause of missing images in the 15-page report is confirmed: the Markdown supplied to the used converter had no image references, and that converter had no image insertion implementation. It did not pass through the official renderer or any final approval gate. Whether all latest chemical instructions were read is unverified. The report was not modified during this investigation. The current required-figure gate rejects it with `DOCX has no embedded figure objects`; its hash and inspection evidence are in `verification/report_authoring_control/image_less_report_gate.json`.

## Canonical evidence and figures

`scripts/build_report_authoring_materials.py` deterministically assembles `report_facts.json`, `report_facts.md`, `report_outline.md`, and `required_figures.json` from retained Experiment01-08 records. It binds 16 original evidence files by relative path and SHA-256, separates initial and follow-up MOPAC results, keeps accepted AI yield null, and records allowed and forbidden interpretations. It does not copy a prior report or run a model.

The manifest binds 10 figures: full two-step reaction scheme; DRFP performance and domain plots; S01 and S02 EPI temperature comparisons; three Discovery Studio structure images; RDKit atom mapping; and RDKit approach vectors. The official renderer inserts each exact asset after its designated outline heading, validates its source hash, embeds an ID/source digest in the DOCX drawing metadata, and writes a caption. Solar Markdown does not need to contain image links. Missing anchors, assets, hashes, or duplicate required figures block rendering.

The synthetic integration smoke rendered the current outline with no Markdown image links. Microsoft Word 16.0 produced a 6-page DOCX/PDF pair. The DOCX contains all 10 required drawing objects; the rendered PDF contains 10 image objects. DOCX checks confirmed A4, 20 mm margins, and 11 pt body style. Evidence is in `verification/report_authoring_control/figure_render_smoke_latest.json`. This is a document-pipeline test, not the final Celecoxib report.

## Active and historical paths

- Sole active handoff: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`
- Sole fixed author request: `prompts/REPORT_IN_OPEN_CODE.md`
- Historical current generations and earlier handoffs: `archive/historical_handoffs/`
- Drafts and review records: `report/staging/<session-id>/`
- Official approved releases only: `report/final/<release-id>/`

Each current refresh first copies the previous current tree into a dated archive generation, compares file paths, sizes, and SHA-256 values, then creates the new current handoff. The current selector validates only the fixed path and has no historical fallback. Archives are excluded from active bundle and handoff package selection. No prior experiment, original report, or scratch MOPAC/EPI file was deleted. The only official publication path is `scripts/finalize_report.py approve-render`; the legacy one-step finalizer is disabled.

## Official report flow

1. Verify fixed current, Skill/reference hashes, root/current bundle equality, canonical fact/figure hashes.
2. Solar Pro 4 writes a Markdown draft and review record under staging using the short Skill request.
3. The content gate checks the actual draft against the bound review and evidence.
4. `render-draft` generates versioned staging DOCX/PDF, automatically inserts the required figures, and performs actual Word/LibreOffice layout checks. It records hashes and remains pending human visual review.
5. A reviewer inspects the exact rendered files and records page count, clipping, captions, and image content against the render proof and file hashes.
6. `approve-render` repeats current/content/package/layout/hash checks, requires an actual renderer result and <=20 pages, and only then publishes the same reviewed files.

The 20-page limit is enforced against actual renderer output. Regression tests use Word COM to verify an exact 20-page document passes and 21/32-page documents fail. The official path requires human visual review; it does not synthesize a PASS. The gate cannot stop a model from writing an unofficial file outside the repository, but that file cannot be published as the official release without passing the gate.

## Verification

- `python -m compileall -q scripts tests verification/report_authoring_control`: passed.
- `python -m unittest discover -s tests`: **122/122 passed** on the latest source state.
- `python scripts/project.py check`: `preparation_valid`; it confirms file readiness only, not chemical validation.
- `python scripts/opencode_handoff.py verify-current`: passed; selected fixed `opencode/current`, no fallback.
- `python scripts/finalize_report.py verify-current`: passed; Skill/reference, manifest, root/current bundle, request, evidence, and figure bindings verified.
- Current handoff: `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`; manifest SHA-256 `478131e3b97ec4383daf53567d9b7a4c401203ccf71d8d161e89cd91d362d681`; root and current bundle SHA-256 `0f52d7a0d4909cc0c2b7efcca7a682ed236b26d91010153a8d512edc8ab9e91e`; fixed request SHA-256 `2b8ca421fa73d6a1248a779daffbf2835c0bf632c1c2c46d33a0a365750aff0a`.
- Required-figure integration: 10/10 DOCX drawing objects and 10/10 rendered PDF image objects; Word 16.0 reported 6 pages for the synthetic smoke document.
- The image-less report above failed the actual DOCX package gate as expected.
- Microsoft Word COM tests verified exact 20 pages pass, 21 and 32 pages fail; the 20-page PDF page count and output hashes matched the layout verification record.
- LibreOffice was not installed; Word COM was available and used.
- Historical current generations and source records are preserved. The distributable ZIP is `C:\OrganicSynthesisWorkspace\handoff\OrganicSynthesis_Final_Handoff.zip`; it contains the active current handoff and excludes historical archives, temporary files, and final report bodies. Its ZIP CRC and packaged-file SHA-256 values passed; its source commit and remote `main` matched at packaging.
- The ZIP was extracted to `C:\OrganicSynthesisWorkspace\handoff\extracted_d8ed8f3` (separate from the repository). There, `compileall`, `project.py check`, `opencode_handoff.py verify-current`, `finalize_report.py verify-current`, and the full regression suite all passed; the suite result was **122/122**.

## Limits and readiness

Automated gates establish file, source-binding, formatting, figure, and rendering checks. They do not certify chemical meaning, citation quality, or the Solar-authored prose. A human must review those items and visually inspect every page. The actual Solar report has not yet been regenerated, so its content and page count are not claimed as verified.

**READY_FOR_SOLAR — authoring preparation only.** Use the one-sentence request in `prompts/REPORT_IN_OPEN_CODE.md`; the Skill leads the writer through the fixed current materials. The official report remains a draft until the exact Solar-authored output passes content review, actual rendering, human visual review, and the official finalizer. The matching ZIP manifest records the exact final ZIP digest and packaged-file digests.
