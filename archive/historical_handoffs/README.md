# Historical report handoffs

This directory preserves every inactive OpenCode report handoff and request prompt that was formerly stored directly under `runs/celecoxib-20261214-experiment01-askcos-local/opencode/`.

- `opencode/` contains the original prepared handoff directories, including v4 through v23 and Experiment08 follow-ups.
- `requests/` contains the original Solar request prompt files.
- `archive_manifest.json` records each original relative path, byte count, and SHA-256. The archive migration script compares these values after moving files.
- `verification/report_authoring_control/archive_integrity.json` records a later independent inventory and the exact verification coverage. The historical handoff directories have byte-for-byte pre/post hashes. The initial migration inventory omitted pre-move hashes for 21 leaf request prompts; these were moved by same-volume rename and their current SHA-256 values are recorded, but the missing pre-move comparisons are explicitly not claimed. Six of the 27 prompts were independently matched to a read-only checkout or Git-history blob.

These materials are historical records. They are excluded from current report selection, current bundle generation, and active handoff ZIP packaging. The sole active report writing entry point is `runs/celecoxib-20261214-experiment01-askcos-local/opencode/current/` with `prompts/REPORT_IN_OPEN_CODE.md`.
