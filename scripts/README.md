# Reproducible project and report tools

Run from the repository root. The code uses existing project outputs and does not call a chemistry model or a language model unless a separate experiment runner is explicitly invoked.

## Current report materials

```powershell
python scripts/finalize_report.py verify-current
```

The fixed report handoff is `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`. `current_report_handoff.py prepare` archives the previous current snapshot, regenerates the bundle and canonical report facts, stages the required figure manifest/assets, and verifies hashes offline. Archives are not searched as fallbacks.

`build_report_authoring_materials.py` derives the target-specific facts and ten required figures from retained source files. It creates no new chemical prediction. `render_report.py` automatically inserts every hash-bound required image after its exact outline heading. The report cannot be rendered if a required source, image, hash, or heading is missing. Solar does not need to author Markdown image links.

## Official report staging and approval

Solar's Korean Markdown draft, content review, and actual session record belong in `report/staging/<session-id>/`. The finalizer computes draft hashes; editing those hashes by hand is unnecessary. First render to a unique staging subdirectory:

```powershell
python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md
```

The command validates current materials, inserts required images, produces DOCX and PDF from one body, checks the required image relationships/captions, invokes an available real renderer, and verifies A4, 20 mm margins, 11 pt text, tables, and actual page limits. It returns `AWAITING_HUMAN_VISUAL_REVIEW` and never publishes.

A human inspects every page of the exact rendered DOCX/PDF and completes the render-hash-bound `visual_review.json`. Then run:

```powershell
python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>
```

Both commands default to `review.json` and `session_record.json` adjacent to the draft; approval also defaults to `visual_review.json` in the selected render directory. Draft changes after an earlier binding reset approvals and require a fresh review. The official render flow also derives body excerpts, section locations, evidence bindings, figure links, and numeric-record metadata from the exact draft and bundle. It never creates authorship/session evidence, semantic approval, human visual review, or PASS decisions. Do not hand-edit generated fields.

Only `approve-render` publishes the exact reviewed files under `report/final/<release-id>/`. The legacy single-phase `finalize` command is intentionally blocked. Do not write directly to `report/final/`. An external unverified DOCX may exist elsewhere, but it is not an approved deliverable.

Automated checks do not certify scientific interpretation or the truth of a human visual review. Keep manual chemistry/source review distinct from automated file and content coverage checks.
