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


## Follow-up: bounded authoring context, literal Markdown, and automatic hash binding

Date: 2026-12-18. Baseline GitHub commits `5341406a1475867e2ee799e93bbcb55aa1bca635` and `59b3413d41acee3d331c252596a5d1291f86fc1f` were present locally and the working tree had no tracked local changes before this follow-up. Existing untracked local material was preserved and excluded from staging.

### Incident evidence clarification

The image-less DOCX remains available as `C:\Users\elsan\Downloads\Celecoxib_Synthesis_Report.docx` (52,906 bytes; SHA-256 `d66a5b74353d0d8bd22650a56f1c5bb38de7fc5ff96470cc41820a466442139c`). The official package/required-figure check rejects it with `DOCX has no embedded figure objects`. The referenced Markdown draft at `C:\Users\elsan\home\celecoxib_report_draft.md` is not present now, so its exact text and whether it contained image links cannot be independently rechecked in this follow-up. The prior incident narrative above records the earlier investigation; this availability limitation is explicit. No report file was modified.

### Changes and deterministic authoring material

- `scripts/render_report.py` now preserves literal fenced code/SMILES and common Markdown used in the report (inline code/emphasis/links, escaped table pipes, lists, blockquotes, and hard breaks). Regression coverage checks exact reaction-SMILES text after conversion and all ten manifest figures in the same DOCX.
- `scripts/finalize_report.py` calculates and synchronizes the draft path/SHA-256 in adjacent review/session records. If previously bound bytes change, earlier review approvals are reset to pending and rendering is blocked until a fresh review. This updates hash metadata only; it does not create session evidence, authorship evidence, or PASS decisions. `render-draft --draft <path>` and `approve-render --render-dir <path>` now use documented adjacent-record defaults.
- `scripts/opencode_handoff.py` no longer embeds the full bundle, full reference text, source registry, and source corpus in the active model-facing report prompt. The active prompt is 4,911 bytes and points to the verified Skill/reference/facts files. The current report facts markdown is 23,898 bytes and contains selected route/conditions/yield status, DRFP metrics and caveats, distinct initial/follow-up MOPAC values, five-compound EPI MP/BP, Celecoxib WSKOWWIN facts, RDKit accessibility table, limitations, and source registry. The JSON remains section-queryable and binds 18 source files by relative path and SHA-256 (including the AiZynthFinder route comparison JSON and route-analysis record).
- The current manifest binds ten required figures. The active request remains the existing one-sentence user prompt; no Solar or other model was called.
- Four generated current-generation snapshots and the partial failed preparation were preserved locally. Original historical handoffs, experiment data, reports, and pre-existing untracked files were not deleted.

### Verification performed

- `python -m compileall -q scripts tests verification`: passed.
- `python -m unittest discover -s tests`: **129/129 passed** (includes the previous 122-test base plus regression checks). Word COM boundary tests passed at exactly 20 pages and blocked 21 and 32 pages; finalizer tests also block 21/32-page candidates and pass a reviewed 20-page fixture.
- `python scripts/project.py check`: `preparation_valid`.
- `python scripts/current_report_handoff.py verify`, `python scripts/opencode_handoff.py verify-current`, and `python scripts/finalize_report.py verify-current`: all selected the fixed `opencode/current` with no fallback. Root/current report bundle equality and instruction hashes passed.
- Integrated synthetic Markdown-to-DOCX/PDF smoke: Microsoft Word 16.0 rendered 6 pages. It verified Korean text/table, a fenced literal SMILES round-trip, A4, 20 mm margins, 11 pt, exactly ten required DOCX drawings, and ten rendered PDF image objects. Visual review remains required for a real report.
- Image-less DOCX gate: blocked as above. Its source Markdown was not available.
- Rate-limit limitation: Skill asks the agent to stop after one correction/rerender and stop immediately for rate limits, execution errors, or a second failure. A Skill cannot control OpenCode/provider transport retries or internal context-compaction behavior; this limitation remains documented.

### Current hashes

- Root/current report bundle SHA-256: `fcb78f23ed6eb60f4826ec957efcad5538a7fa07d8c7054ea6443dffa665e8a5`.
- Current handoff manifest SHA-256: `10238eeb0a55737677c2ee0eba821c057dd5da09fe2ead3c7c649943112ca41d`.
- Current `report_facts.json`: `2de666d28a7d2df2d120f223fd1d3657d80b7a987f32e719687851ac6b05398e`.
- Current `report_facts.md`: `6ea92e2b50641a579da8d444241e4a802e00e0a2d4ea896da6f122c94d843297`.
- Fixed request prompt SHA-256 is unchanged: `2b8ca421fa73d6a1248a779daffbf2835c0bf632c1c2c46d33a0a365750aff0a`.

### ZIP package and independent extraction test

The committed source at `4a3d46f4052affb311002c39d34502028688de57` was pushed to GitHub main before packaging. The packaging script confirmed local HEAD == remote main, wrote a 6,911,134-byte ZIP with 503 tracked payload files plus its internal manifest, and verified ZIP CRC and per-entry hashes. ZIP SHA-256: `0e05551546bd44a643cb7dc952f40e3ddff5bf8ce37813413cb937a8b413922c`. External manifest SHA-256: `a4c7132d902e85b179b3ca349ac7289993467eeae3bf860a6221c185a935951a`. Root and current report bundle in the ZIP both match SHA-256 `fcb78f23ed6eb60f4826ec957efcad5538a7fa07d8c7054ea6443dffa665e8a5`.

The first independent run exposed machine resource exhaustion rather than a package defect: 302 windowless Word `/Automation -Embedding` processes were present, free RAM was about 0.9 GiB, the route-figure test raised `MemoryError`, and two Word COM tests raised `COMException`. I terminated only those headless Word automation servers, preserved the single visible interactive Word window, and free RAM rose to about 4 GiB. The three affected tests then passed; a fresh full independent run passed **129/129 tests** in 41.1 seconds, including the Word 20-page pass and 21/32-page blocks. Independent `compileall`, `project.py check`, current handoff verification, and finalizer `verify-current` also passed. No generated report was included in the ZIP.

This ZIP was built from commit `4a3d46f`; this report update will be committed and the final ZIP/manifest regenerated from that resulting main revision before handoff.

## Follow-up synchronization ? section completion matrix (2026-12-18)

- Synchronized GitHub `main` from `50a99d1` to the requested Skill revision `bb4d1aa8f8d15bfa7cecfc846f9036c015b19a78` by fast-forward. No pre-existing tracked local edits were present; pre-existing untracked EPI outputs and historical snapshots were preserved.
- Compared the new Celecoxib section completion matrix with the exact 11 headings in `report_outline.md`. The headings match. Current facts already contain four condition groups with three candidates each, accepted AI yields null plus the Yield-BERT raw outputs, DRFP dataset/split/metrics/domain evidence, separate E02/E03 MOPAC data for six structures, EPI estimates for five route compounds, RDKit accessibility method/results, three Discovery Studio images/status, and harness non-comparison status.
- The comparison found the canonical route summary did not itself expose the full R01?R05 precursor/stock/score data, although the retained AiZynthFinder route source was available. Updated `scripts/build_report_authoring_materials.py` to bind `raw/aizynthfinder/route_reactions.json` and `route_analysis.md` with SHA-256 and include all five route IDs, precursor SMILES/InChIKeys/stock flags, mapped reaction proposal references, and state scores in canonical JSON/Markdown. This is a report-material linkage change only; experiment originals were not modified.
- Regenerated the fixed `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` handoff. It verifies with **18 source records** and **10 required figures**. The fixed report request is unchanged. Model/API was not called.
- Validation after the canonical material change: `python -m compileall -q scripts tests verification` passed; `python -m unittest discover -s tests` passed **129/129**; `python scripts/project.py check` returned `preparation_valid`; `python scripts/finalize_report.py verify-current` and `python scripts/opencode_handoff.py verify-current` both selected fixed `opencode/current` and verified root/current bundle and instruction hashes.
- Official integrated Markdown?DOCX/PDF smoke test passed using synthetic prose (no Solar call). Microsoft Word 16.0 rendered 6 pages; the DOCX contained all **10/10 required drawings**, the PDF contained 10/10 rendered image objects, and A4, 20 mm margins, 11 pt, Korean text/table, and fenced SMILES round-trip were checked. As before, the smoke result is not visual/content approval of a future authored report, and the 20-page cap remains enforced by the existing actual Word renderer gate.

### Current preparation hashes

- Root and current report bundle SHA-256: `b2383ae00b4bbd370ab3c5246f0136b9d2edee2bd12e917e73c9eea5f56de6bd`.
- Current handoff manifest SHA-256: `6a629359d36f2c44bd2c7685205bb89f3da48a5a2cac1383d67370caaf2c8c7b`.
- `report_facts.json`: `843d67ca688733e60509d12b3378e5ed6e0e21a18155ec9a7aceef6027e9e2cf`.
- `report_facts.md`: `fc38490c5989a7d56f2413437e6073def6fa20a21d1720c9c9ff30cd32fe427b`.
- Updated source-code file `scripts/build_report_authoring_materials.py`; figure manifest still lists 10 required figures and hashes are validated by the current handoff verifier.

`READY_FOR_SOLAR` remains appropriate for beginning a new Solar Pro 4 report session after this synchronization. It indicates verified preparation evidence only; the report must still pass actual content review, Word/PDF rendering, 11 pt and 20-page checks, and human visual review before approval.

## Final integration follow-up (2026-12-18, requested Skill revision c16a219)

- Fast-forwarded local `main` to `c16a219aa7c7e6f5d0601d4d4cdfef4aa7a1a095`. Pre-existing untracked archive snapshots and EPI GUI output captures were preserved. No Experiment01–08 raw experiment file was edited.
- Reconciled the c16a219 Skill/evidence corrections with raw records. E03 reactive-site charges match the retained `mopac_best_atomic_charges.csv` and associated retry outputs. EPI summaries identify WSKOWWIN v1.42 route-compound estimates (ETFA 8063, diketone 1388, neutral hydrazine free base 258800 mg/L at 25 °C); the record now explicitly labels them estimates, ties each to its own input SMILES/source hash, and prohibits applying the free-base value to the hydrochloride. Celecoxib remains 4.341 mg/L and log S −4.944.
- Canonical materials were regenerated with **18 source records** and **10 required figures**. Four condition groups carry three candidates each; ASKCOS raw K/amt/score and Parrot’s missing temperatures remain separate. Yield-BERT outputs remain raw with accepted AI yield `null`; initial/follow-up MOPAC values remain separate. Root/current bundle equality and instruction hashes verified.
- Added relationship-aware regression cases for molecular substitution, stoichiometric base wording, reagent SMILES/name mapping, chloride/HCl distinction, E03 atom/charge pairing, RDKit C5/C8 reversal and distance interpretation, solvent-specific pKa, EPI solubility/salt scope, exact primary citation metadata, DRFP figure visual review, and conclusion repetition of unverified values. Corrective and explicit limitation wording is tested as a passing case.
- `python -m compileall -q scripts tests verification`: passed. `python -m unittest discover -s tests`: **142/142 passed** (baseline 129 plus 13 new checks). The suite’s Microsoft Word COM integration test passed a rendered 20-page case and blocked 21- and 32-page cases.
- Actual prior-file regression evidence: `celecoxib_report_final_v14.docx` (SHA-256 `cef861a36481cad36be42958f58654f2e8aa194cb88a8b193caf8f9f09825a21`) is **32 pages** in Microsoft Word 16.0 and the page gate returns `word_page_gate_pass=false`. The 18-page 2026-12-18 generated DOCX has only **6 inline images**, and its accompanying Markdown produces **46 semantic failures**; its DOCX package check also fails on a page-splitting table row. Both external files were inspected read-only and remain unmodified. No exact 29-page file was found.
- The DRFP report figures were regenerated deterministically from retained Experiment05 metric/audit/domain JSON. The original Experiment05 plots remain unchanged. Visual inspection confirms the performance legend no longer overlaps its R²/split notes; the domain figure states that counts/similarity are not yield predictions.
- The official synthetic Markdown→DOCX/PDF smoke passed under Microsoft Word 16.0. The test rendered to 6 pages and verified Korean text, a table, fenced reaction SMILES, A4, 20 mm margins, 11 pt, all **10/10** required DOCX images, and **10/10** rendered PDF image objects. The three Discovery Studio figures are inserted as one readable three-column panel; required captions, image IDs/source hashes, table header repetition, and non-splitting row flags are checked. Human visual review of a future Solar-authored report remains required.
- `python scripts/project.py check` returned `preparation_valid`; `python scripts/finalize_report.py verify-current` and `python scripts/opencode_handoff.py verify-current` selected the fixed `opencode/current` path and passed. The synthetic smoke is a pipeline test, not a chemical report or final approval.

### Active preparation hashes after this run

- Root and current bundle SHA-256: `3fd1bf515352fb64d856ebe4beb7bb5002be88443ec5aeb69b9f9eec9050d5ef`.
- Current handoff manifest SHA-256: `1105d6fcf0d103d646a3e194ce152c7953cdb415fec99d01df737a050ce2defd`.
- `report_facts.json`: `843d67ca688733e60509d12b3378e5ed6e0e21a18155ec9a7aceef6027e9e2cf`.
- `report_facts.md`: `fc38490c5989a7d56f2413437e6073def6fa20a21d1720c9c9ff30cd32fe427b`.
- Required figure manifest: `c571440770e91be683457eb73e11376ac48c3555f913ec19cb93422bdac7dd66`.

`READY_FOR_SOLAR`: the fixed preparation and official rendering path are ready for a fresh Solar Pro 4 writing session. This does not approve an authored report. The new draft must pass current content checks and actual Word/PDF layout checks, then a human must inspect the exact rendered files before `approve-render`.

# 2026-12-18 completeness and comparison-render update

- Synced upstream `8baca046bf3cdfaa7eb702bccb5257fda75f83d9` by fast-forward. Existing untracked user archives and EPI output files were preserved.
- The user confirmed that the specific nine-page GPT Luna Medium report had been deleted. It was not recovered. Added `tests/fixtures/short_comparison_report.md` as a synthetic omissions fixture; it is not represented as the deleted report or as an actual nine-page render.
- Extended the existing semantic/content gate to bind report completeness to the SHA-256-verified current `report_facts.json`. It now checks the five route comparison rows, both exact forward reaction SMILES, all 12 individually identified model/step/rank/score candidate rows, and ASKCOS raw Kelvin/Celsius/amt coverage. Existing row-bound checks still enforce six paired MOPAC E02/E03 tuples and seven reactive charges, five EPI MP/BP rows, DRFP split/filtering/metrics, the chemistry error regressions, and manifest-bound figures. Added coverage for MOPAC units/HCl retained-attempt status and Celecoxib log Kow/vapor pressure.
- Added `render-draft --comparison`. A comparison author with observed session identity can use the same content gate, figure insertion, Word/PDF layout checks and 20-page limit. Comparison proofs are marked staging-only; `approve-render` rejects them. The submission path still requires observed Upstage Solar Pro 4 authorship. No minimum page count was added.
- Updated the Skill/reference instructions with the comparison-render command and the no-publication boundary.
- Focused content/finalizer suite: 42 tests passed. Full suite: 147 tests passed. `compileall` and `project.py check` passed. Current handoff verification passed with the updated Skill hashes.
- The synthetic short-report fixture was passed through the full report content gate using the active bundle and facts: it failed with 256 reported omissions across route/SMILES, condition candidates, MOPAC, EPI, DRFP, semantic review, and section coverage. This verifies that a short summary cannot pass by reviewer assertions alone.
- Word 16.0 integrated render smoke: 6 actual pages; A4, 20 mm margins, 11 pt; all 10 required figures embedded in DOCX and found as PDF image objects; fenced reaction SMILES round-tripped. Existing Word page-boundary tests retain 20-page acceptance and 21/32-page rejection. Smoke materials are synthetic and are not submission content.
- No experiment, model inference, Solar/API call, or installation was performed. Final package hashes and GitHub commit are recorded in the handoff manifest and completion response after final synchronization.

# Model-independent authoring and quality workflow (2026-12-18)

- Synchronized `main` at `5833a3fe2ebf70d9b4f1708ecb8b37f0c9679b0f`, including the model-independent authoring change. This section supersedes the earlier 2026-12-18 note that described a comparison-only render mode; that mode and author-model-based publication restrictions have been removed. Earlier historical experiment notes remain unchanged.
- The active procedure now uses one author-selected model and one path: verify fixed `opencode/current`, inspect the Skill/canonical evidence, author the Markdown draft, run the common content gate and official `render-draft`, render DOCX/PDF, inspect the actual rendered documents, then use the common `approve-render`. Quality approval does not determine the professor's separate Solar Pro 4 submission eligibility.
- Removed the Solar-only author identity gate and `--comparison` mode from the finalizer. The actual session harness/provider/model is preserved in evidence; no model is substituted or inferred. The legacy `solar_report.py` API entry point fails closed and performs no API call or report write. No Solar or other model was called and no report body was authored.
- Refreshed `config/project.json`, `docs/MODEL_CONNECTIONS.md`, and `docs/STATUS.md` so current preparation uses `current_report_handoff.py prepare`; historical Solar statements remain as historical facts. Root and current bundle SHA-256: `dd07b4cbc9944f7b164237387fd9036ca347f5260b9e4d8ac45d80f7e3d2dbc5`. Current handoff manifest SHA-256: `d800028a8cfb737c6d9058b140b06b2e4d175b732bf4c1f51a6e26fc7a1e8dbd`. The current package binds all 10 required figures and 18 source records; the actual request text is unchanged.
- `python -m compileall -q scripts tests verification` passed. `python -m unittest discover -s tests` passed **143/143**. Focused model-independent finalizer, required-figure and Word page-boundary tests passed **15/15**. The tests use synthetic session identities and never call a model. DOCX rendering verified all 10 required image objects; Word COM page-boundary tests accepted 20 pages and blocked 21 and 32 pages. The existing renderer/layout suite also exercises DOCX/PDF modes; no submitted report was rendered or approved.
- `python scripts/project.py check`, `python scripts/opencode_handoff.py check`, `python scripts/current_report_handoff.py verify`, `python scripts/finalize_report.py verify-current`, and `git diff --check` passed. Current verification selected only `opencode/current`; no archive fallback occurred.
- Pre-existing archive snapshots and untracked EPI outputs were left untouched. Experiment01?08 source results, prior reports, archives, and Git history were preserved.
- This establishes a common, model-independent quality workflow, not report content approval or course-submission eligibility. A human visual review of an authored report remains mandatory. The professor's Solar Pro 4 condition applies when selecting the report for submission.

## Unverified author identity handling (2026-12-18 follow-up)

A final schema review found that the session template used null identity fields while the finalizer required strings. That mismatch could obstruct quality approval when the selected model/provider/harness cannot be independently identified, despite the requirement to record unknown provenance as unverified. The finalizer and generated templates now accept and prefill the explicit value `unverified` for harness, provider, model, and runtime settings. This does not create authorship evidence or PASS states: the session/write/Skill evidence, content checks, actual render, and human visual review remain mandatory. A synthetic all-unverified identity followed the same finalizer path in regression tests.

The fixed current package was regenerated after this change. Root/current bundle SHA-256: `4809ff23447affd2f4d5cec020a3a7e1561a6ac8cfb587ceb10918d1b548e34d`; handoff manifest SHA-256: `f0ed47f69ffcf2b6d9b8fcb4d61d42f61a5213a0e4a176d26d1ec7062d07e01b`; fixed request prompt SHA-256 remains `2b8ca421fa73d6a1248a779daffbf2835c0bf632c1c2c46d33a0a365750aff0a`. All 10 required figures and 18 source records remain bound. After the identity-template change, `compileall` and the full suite again passed **143/143**; the complete active checks and independent ZIP verification are recorded in the final completion handoff.
