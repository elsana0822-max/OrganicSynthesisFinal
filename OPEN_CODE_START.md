# Report writing entry point

Use the `synthesis-report` Skill. The user-selected model follows the same evidence, content, rendering, review, and quality-approval workflow. The professor's Solar Pro 4 requirement is assignment submission guidance only; it does not restrict this software workflow.

From the repository root, verify the fixed current handoff:

```powershell
python scripts/finalize_report.py verify-current
```

The only active material is `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/`. Read its `report_bundle.json`, canonical facts, outline, required figures, manifest, and bound hashes. Never scan the archive or fall back to older material.

The selected model writes Korean academic prose to `report/staging/<session-id>/report.md` using the exact outline headings. The renderer inserts all hash-bound required figures, preserves fenced SMILES/code, calculates draft hashes, and applies the shared content and layout gates. Record the actual harness/provider/model and observed runtime settings. Mark unavailable settings `unverified`; do not invent or copy preparation-time identity.

Use the same two commands for every author model:

```powershell
python scripts/finalize_report.py render-draft --draft report/staging/<session-id>/report.md
python scripts/finalize_report.py approve-render --render-dir report/staging/<session-id>/renders/<render-id>
```

`review.json` and `session_record.json` default beside the draft; `visual_review.json` defaults inside the render directory. Hash and content-review metadata synchronization is mechanical: the official flow derives body excerpts, section locations, evidence links/hashes, figure bindings, and numeric metadata from the actual draft/current bundle. It never creates authorship/session evidence, semantic approval, or a PASS decision. Do not hand-edit those fields; correct only real content errors. The prose correction/rerender cycle is limited to two attempts, after which preserve the draft and diagnostics. If already-bound draft bytes change, prior review approvals reset and the draft must be reviewed again.

The render command creates versioned staging DOCX/PDF and does not publish. A human must inspect every page of those exact files for clipping, figures, captions, and pagination, then complete the hash-bound visual review. Approval rechecks current sources and all gates before publishing. Never write directly to `report/final/`; an unreviewed draft is not approved. Quality approval and course submission eligibility are separate decisions.
