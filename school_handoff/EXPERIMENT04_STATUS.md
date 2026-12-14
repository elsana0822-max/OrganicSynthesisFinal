# Experiment04 status for school handoff

Checked 2026-12-14 for the Celecoxib project. This is a status memo, not a request to repeat prior inference.

- AiZynthFinder, Parrot, and ASKCOS FP already have target experiment outputs. Do not rerun them. SynthEx stays closed at the preserved failure. MOPAC was not rerun in Experiment04; do not use `mopac-bz.exe`.
- Yield-BERT raw S01/S02 outputs remain standardized predictions with no matching checkpoint scaler; accepted AI yields remain null. The DRFP Buchwald–Hartwig regressor is out of domain. Do not substitute literature yields for AI values.
- A public 36,564-row USPTO candidate was metadata-audited, but its three raw Parquet files (14,327,237 bytes total) were not downloaded. Download/training requires user approval and license, duplicate, target-domain, and yield-label checks. See the project `analysis/experiment04/approval_queue.json`.
- EPI Suite is not installed. EPA official package files total 92,877,272 bytes; download/install is approval-gated and any administrator/.NET feature request must stop for a separate decision.
- Discovery Studio Visualizer is not installed. The current laptop is Windows 11 Home, outside the documented BIOVIA Discovery Studio 2023 SP1 client list (Windows 10/11 Professional or Enterprise). Use an existing supported school installation for actual CPK/ball-and-stick work.
- OpenCode 2.5.1 is present; Solar Pro 4 appears in the CLI model catalog but no model call was made because cost/quota/provider entitlement was not confirmed. Pi and Feynman are absent; the lecture source file is not present in the local repository, so confirm the exact course-assigned projects before considering installation.
- Do not write an AI yield number for S01/S02 unless future data/model evidence validates both the units/scaler and reaction domain.
