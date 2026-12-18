# Model-independent report writing request

Write the Korean organic-synthesis course report from the latest verified evidence using the model selected by the user. Every model uses the same Skill, evidence, content checks, renderer, human review, and quality approval path. The professor's Solar Pro 4 requirement is assignment submission guidance only; it does not restrict this workflow. The handoff-tool model field `unselected` and OpenCode `unverified` are preparation metadata only, not author identity. Record the actual session harness, provider, model, and observed settings; use `unverified` where a setting cannot be confirmed.

First read and follow the current repository `skill/synthesis-report/SKILL.md` and every referenced document. The current Skill and current report bundle are authoritative. Historical prompts, old handoff text, and statuses captured during earlier experiments are history only; they cannot override the current Skill or bundle. If the bundle is stale or a hash check fails, stop writing and use the Skill's offline refresh procedure.

Target `celecoxib`, run `celecoxib-20261214-experiment01-askcos-local`. This is the sole active handoff at `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`; do not search for or open any historical handoff or report. First verify the fixed request prompt, this handoff manifest, the root report bundle, canonical `report_facts.json`, `required_figures.json`, `report_outline.md`, and all bound source hashes. Any missing file or mismatch means stop with no fallback. Canonical facts are the single-value selection map derived from retained originals; initial and follow-up calculations remain separate. Use the exact headings from `report_outline.md`. The official renderer inserts each required figure after its specified heading; do not substitute, omit, duplicate, or relabel figures. Do not rerun experiments or make model/API calls. Separate AI estimates, literature observations, embedded program references, chemical interpretation, failures, and missing values. Never invent numerical results, conditions, citations, or figures. `ready_for_report` is record coverage, not chemical validation.

Save the selected-model Markdown and completed review/session records only under `report/staging/<session-id>/`. Use `scripts/finalize_report.py` as the sole official release path; it independently verifies current handoff, content review, actual Word/LibreOffice rendering, page count, format, and output hashes. Never write to `report/final/` directly. Any failed gate blocks quality approval; do not fallback. For Celecoxib, retain all chemical semantic checks, correct molecule/step/atom mapping, distinct model outputs, and manual figure/mechanism review. Automated gates do not certify chemistry. The finalizer produces requested formats from one DOCX body, with both DOCX and PDF as default. The finalizer and content gate derive body excerpts, section locations, evidence paths and hashes, figure bindings, draft hashes, and numeric-record metadata from the actual draft and current bundle. Do not hand-edit those mechanical review fields. The content gate batches and categorizes findings; fix only actual body/content errors. A prose correction and rerender may be attempted at most twice. Mechanical/path/hash failures are system findings: do not change prose or review attestations to hide them; preserve the draft and diagnostics and stop. Course submission eligibility is assessed separately from quality approval.

## Read only the bounded authoring set

- `skill/synthesis-report/SKILL.md`
- `skill/synthesis-report/references/report-rules.md`
- `skill/synthesis-report/references/celecoxib-evidence.md` (only for this target)
- `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/report_facts.md`
- `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/report_outline.md`
- `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/required_figures.json`

Also read these current hash-bound instruction/reference files (the verifier checks their SHA-256):
- `skill/synthesis-report/SKILL.md`
- `skill/synthesis-report/references/report-rules.md`
- `skill/synthesis-report/references/models.md`
- `skill/synthesis-report/references/result-contract.md`
Target-specific references, when applicable:
- `skill/synthesis-report/references/celecoxib-evidence.md` (only when target is `celecoxib`)

Use `report_facts.json` by querying only the section named in the facts index. Do not read or paste the complete run bundle, raw source corpus, all model logs, or every original output into the writing context. Open a linked original only to resolve a specific missing fact, discrepancy, calculation, or citation. The handoff verifier has already checked all bound paths and SHA-256 values; if a source changes afterward, stop and refresh current.

The prepared report outline contains the exact figure anchors. The renderer inserts every manifest figure; author no image links and do not repeat figure paths, hashes, or captions as a technical appendix. Keep prose within the Skill's 15–18 page target and 20-page limit without omitting required chemistry, numerical results, or limitations.

On an API rate limit, context/resource limit, execution-environment failure, or code error, stop the report attempt and preserve the current draft/error. The Skill limits author-directed prose correction and rerender to at most two attempts, but cannot control OpenCode's transport-layer retries or internal context compaction. Never retry indefinitely. Do not make an automatic API retry if the harness is rate-limited.
