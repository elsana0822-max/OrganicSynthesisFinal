# FINAL_PREFLIGHT_REPORT - Report workflow efficiency

**Status:** READY_FOR_SOLAR (workflow readiness only; the unfinished draft tested below was rejected).
**Scope:** Offline maintenance and verification only. No experiment, model inference, paid API request, or report-body drafting was performed.

## Session-log findings

OpenCode's local SQLite history shows the recent writing activity started in the user-profile working directory and issued report commands against an older organic_synthesis/repo checkout rather than the canonical C:/OrganicSynthesisWorkspace/repositories/OrganicSynthesisFinal checkout. In the relevant session, logs recorded 17 render-draft command attempts, 11 review.json write/edit actions, and 8 manual hash-script actions. A copied staging draft was available; the original draft and review file were not modified.

The logs do not prove whether the writing session loaded the latest Skill/current bundle or whether the displayed context value changed from 187.9K to 252.0K. The latter was reported by the user; local session token totals are aggregate counters and are not the same as the UI context display.

## Changes

- Added shared evidence-path resolution for repository-root, run-root, and current-bundle paths. Unsafe, missing, escaping, or ambiguous paths fail closed; SHA-256 checks are performed against the resolved source.
- Fixed source selection to remove the run-ID prefix before matching evidence categories. This prevents askcos in the run ID from matching every file.
- The official render-draft path now derives body excerpts, actual heading locations, linked evidence paths/hashes, manifest figure IDs/captions, exact report hashes, and mechanical numeric-record metadata.
- Updated review.json generation to preserve semantic status, reviewer identity, manual-verification state, and human visual attestations. Automation cannot create a semantic or human PASS.
- Content-gate diagnostics are deduplicated and grouped into content/completeness, mechanical-record, source/system-integrity, and human semantic/visual-review findings.
- Two recorded content-gate failures in one staging session block a third render attempt. The Skill/handoff also tell the author to stop on system/API errors. Repository code cannot control a harness's internal transport retries or context compaction.
- Updated the authoring prompt and runbook so the model does not hand-edit mechanical review fields. Academic content and real semantic review remain with the selected model/reviewer.
- Added regression coverage for equivalent chemistry terms, number punctuation, path bases, missing/hash-mismatched evidence, generated excerpts, preservation of human decisions, and the retry cap.

## Verification

- Python compileall: passed.
- Full unit suite: 150/150 passed.
- python scripts/project.py check: preparation_valid.
- Current handoff verification: selected_current_verified; no fallback or model call.
- A copy of the recent incomplete staging draft failed the content gate with 84 findings and 0 embedded images. The original staging files remain unchanged. Mechanical metadata for 74 fields was derived; semantic/visual attestations were not passed automatically.
- Five offline runs of mechanical-field generation took 0.4503, 0.2076, 0.2264, 0.2256, and 0.5280 seconds (median 0.2264 s) on the copied draft/bundle.
- Previous session logs recorded 11 review-file edits and 8 manual hash-script actions; the official workflow now requires zero manual edits for those deterministic fields. API generation time/token savings were not measured because no model was called.
- Microsoft Word COM 16.0 rendered a test-only DOCX/PDF with all 10 required figures embedded and visible in the PDF. Actual page count: 5. A4, 20 mm margins, and 11 pt were verified. Renderer time: 7.45 s.
- Actual Word page-limit smoke tests: 20 pages passed; 21 pages blocked.
- LibreOffice was not found and was not used.
- Existing workflow checks do not certify the final report's scientific interpretation or human visual review; those remain required.

## Current materials

- Canonical active directory: runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/
- Current report bundle SHA-256: bad94a33ccb63c1c0763a608986471872567634432f0847daa834108a1d5fbea
- Skill SHA-256: f34f4a7d42e8fb3be05e85eaa329ae718ff7fc4da32d5b0879b11d696c8cb281
- report-rules.md SHA-256: 816fa207686aa317dfc40981c2cbe68f5205f4403c43929057cda97aa0f4ad6f
- Detailed machine-readable record: verification/report_authoring_efficiency/verification.json

The current preparation uses the model-independent workflow. Human/session evidence is still required, and no test draft is a deliverable report.

## Independent package verification

- The handoff ZIP generated from source commit `1ef5b4dbdb6ed1de3c69e911208171bc160b010a` was extracted outside the repository to `C:/OrganicSynthesisWorkspace/handoff/independent-efficiency-1ef5b4d/`.
- In that isolated copy, `python -m compileall -q scripts tests` passed; the complete suite passed 150/150; `project.py check` returned `preparation_valid`; both current-handoff verification commands returned `selected_current_verified`.
- ZIP CRC and all packaged entry SHA-256 values passed. The ZIP manifest confirms the root and current bundle are byte-identical.
- Package archive SHA-256: `064fb1c9e030810c3da519de8d99af2e03a45b27d11cb8bceb05b92cf979c028`. A refreshed archive is generated after this verification record is committed.
