# Solar Pro 4 report writing entry point

Use the synthesis-report Skill. A short request is sufficient; the Skill is the controlling instruction. From the repository root, verify the fixed current handoff:

```powershell
python scripts/finalize_report.py verify-current
```

The only active material is `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`. Read `report_bundle.json`, `report_facts.json`, `report_facts.md`, `report_outline.md`, `required_figures.json` and their bound hashes. Never search archives or fall back to an older handoff.

Solar Pro 4 writes Korean academic prose to `report/staging/<session-id>/report.md`, using every exact heading in the outline. The official renderer automatically inserts the required figures from the hash-bound manifest after each specified heading; Solar does not need to write image links.

Record provider, model, reasoning and Skill-read/write events from the actual authoring session. Do not copy preparation-time settings as session facts.

The official release path has two steps:

```powershell
python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json
python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id> --review report/staging/<session-id>/review.json --session-record report/staging/<session-id>/session_record.json --visual-review report/staging/<session-id>/renders/<render-id>/visual_review.json
```

`render-draft` creates a versioned staging DOCX/PDF and records real page/layout checks. It does not publish. A human must inspect every page of those exact files for clipping, image display and captions, then complete the hash-bound visual review. `approve-render` rechecks current sources and all gates before publishing. Never write directly to `report/final/`; an unreviewed draft is not an approved report.

For details, follow the Skill and its references. Solar authors the report body; deterministic code inserts figures and applies document formatting without rewriting prose.
