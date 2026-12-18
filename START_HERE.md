# OrganicSynthesisFinal ? Start Here

This repository preserves Experiment01?08 evidence and a reusable report Skill. The user-selected model follows one model-independent authoring, rendering, content-review, human-review, and quality-approval workflow. The professor's Solar Pro 4 requirement applies to course submission eligibility; it is not a software execution gate. No experiments or report body were created during this workflow update.

## Report workflow

1. From the repository root, run `python scripts/finalize_report.py verify-current`. On any failure, stop; do not use archived material as fallback.
2. Read `skill/synthesis-report/SKILL.md`, all required references, and the fixed `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` bundle and facts.
3. The selected author model writes the draft and actual session evidence under `report/staging/<session-id>/`. Record the real harness/provider/model. Mark unavailable runtime settings `unverified`; never copy preparation metadata.
4. Run `python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md`.
5. A human inspects the exact rendered DOCX/PDF and completes its hash-bound visual review. Then run `python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>`.

Only the common quality gate publishes to `report/final/<release-id>/`. Do not use the disabled single-step `finalize` command or write directly into the final directory. Quality approval does not certify course submission eligibility.

## Current project evidence

- Representative route: `AIz-R01-LITEXP`; AI and literature-expanded steps are distinguished in the evidence.
- Accepted AI yields remain null; literature yields are separate.
- Existing partial/failure states, including MOPAC GNORM, SynthEx, and Discovery Studio limits, are retained.
- Experiment01?08 are complete; do not repeat model inference or chemistry experiments unless explicitly requested.
