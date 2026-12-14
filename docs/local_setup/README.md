# Windows local setup record

The full local record is rooted at `C:\OrganicSynthesisWorkspace`; this directory contains the reviewable, portable subset committed to GitHub. No model weights, stock databases, virtual environments, large datasets, caches, API keys, or raw machine identifiers are included.

- [Installation report](INSTALLATION_REPORT.md): model status, CPU smoke tests, corrections, limits, and available disk space.
- [Model status CSV](model_status.csv): machine-readable verification states.
- [Reproduction notes](README_LOCAL_SETUP.md): exact local commands and compatibility choices.
- [Recorded install commands](INSTALL_COMMANDS.md).
- [Process-scoped cache environment](set_project_env.ps1) for future installs.
- [Version inventory](environment_versions.txt): installed package versions.
- [Sanitized system summary](system_summary.json): hardware, OS, storage, and tool versions without machine/user paths. The private full `system_before.json`/`system_after.json` stay in the handoff ZIP.
- [Checkpoint hashes](checkpoint_sha256.json): selected official weight hashes.
- [Installation manifest](installation_manifest.json): managed paths, source revisions, verification outputs, and cleanup behavior.
- [Dry-run cleanup script](cleanup.ps1): double confirmation is required for deletion; it protects the project repository.
- [Handoff ZIP builder](build_handoff.ps1): packages records and verified examples while excluding large weights and credentials.
- [Local patch records](synthex-local-patch.diff), [Parrot Windows patch](parrot-local-patch.diff).
- [Rerun scripts](verify_yields.py), [DRFP script](verify_drfp.py), [Parrot CPU config](parrot_uspto_cpu.yaml).
- [Setup-only example outputs](examples/): B–H/Suzuki Yield-BERT, B–H DRFP, and Parrot's upstream demo.

Verification inputs and outputs are included only as small example JSON/CSV artifacts and are explicitly labelled as HTE/demo examples, not Celecoxib model conclusions. Full logs and all model data remain in the local workspace.
