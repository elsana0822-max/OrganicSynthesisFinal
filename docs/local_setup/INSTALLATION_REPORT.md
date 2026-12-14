# Organic Synthesis Local Setup Report

Captured 2026-12-14 (Asia/Seoul). This report records local environment setup and example inference only. It is not the Celecoxib synthesis report and does not claim actual experimental yield or validated conditions.

## Machine and storage

- Windows 11 Home, build 26300; Intel Core Ultra 5 226V (8 cores / 8 logical processors), Intel Arc 130V, RAM 16 GiB. No NVIDIA CUDA is available or used.
- Dedicated workspace: `C:\OrganicSynthesisWorkspace`.
- C: free before setup: 239,426,105,344 bytes (about 223.0 GiB). After setup: 223,153,602,560 bytes (about 207.8 GiB), a decrease of about 15.2 GiB. More than 100 GiB remains free.
- Existing system Python 3.12.10, Git 2.54.0, and Anaconda/Conda 25.11.1 were detected. The system Python and Conda base were not modified. New Conda environments are under the workspace.
- Pip and Conda reused their pre-existing shared caches outside the workspace during initial environment creation. Their contents may also serve other projects, so they are documented and excluded from cleanup. `set_project_env.ps1` sets process-scoped workspace cache locations for future installs without changing persistent Windows settings.

## Results by model

| Model | State | What was actually verified | Scope / unresolved limits |
|---|---|---|---|
| AiZynthFinder | `INFERENCE_VERIFIED` | Version 4.4.1 imports and CLI work; official USPTO and Ringbreaker expansion policies, USPTO filter, and ZINC stock loaded (17,422,831 compounds). A CPU Celecoxib search completed successfully in 24.44 s and wrote `verification/aizynth/celecoxib_local_search.json`. | Local search success proves runtime readiness, not route validity. Routes and precursors still need literature and chemist review. |
| SynthEx | `PARTIAL` | Submission branch `e4ff392...` installed; upstream offline demo completed using its five simulated LLM responses. Windows-only patch fixes LF hash/write mismatch and is saved as `installation/synthex-local-patch.diff`. | Live Gemini inference is blocked because no `GEMINI_API_KEY` was present. The demo is not a live model result. Upstream documentation describes macOS/Ubuntu testing; the patched clone is local only. |
| Parrot | `INFERENCE_VERIFIED` | Official USPTO checkpoint loaded and inference ran on the three official example reactions with CPU (`--gpu -1`), returning 15 ranked condition candidates per reaction. Output: `verification/parrot/predicted_conditions.csv`; command exited 0. | USPTO model verified. Reaxys temperature assets require licensed data and were not obtained. Python 3.10 failed in upstream SimpleTransformers on `collections.Iterable`; the working isolated env uses Python 3.9.25. A Windows lambda pickling compatibility patch is recorded. |
| rxn_yields / Yield-BERT | `INFERENCE_VERIFIED` | Official CPU checkpoint inference succeeded on held-out HTE examples: Buchwald–Hartwig C–N coupling (38.07% dataset yield; 46.34% predicted) and Suzuki–Miyaura (12.93% dataset yield; 13.75% predicted). See `verification/rxn_yields/`. | These are smoke tests against matching HTE domains, not evidence that the model predicts Celecoxib route yields. The repository contains B–H, Suzuki, and USPTO checkpoints. |
| DRFP | `INFERENCE_VERIFIED` | DRFP 0.3.7 generated a 2048-bit vector (180 active bits) and the official B–H XGBoost model loaded and returned 69.87% for an HTE reaction. Command exited 0. | DRFP alone is a fingerprint generator. The included regressor is B–H domain-specific; the example is not a held-out performance evaluation and may overlap the model's fit data. It is not a universal yield model. XGBoost 3.2 emitted a backwards-compatibility warning for the old official JSON. |

All saved test inputs and outputs are explicitly labelled as example/setup verification and are separate from future Celecoxib condition/yield analysis. ASKCOS Context Recommender was excluded as requested. No Docker, WSL2, CUDA, or model training was used.

## Installed versions and official revisions

- AiZynthFinder 4.4.1 (`v4.4.1`, tag commit `9859f5bc6c04c342b828aff20001504c238d7ac1`), Python 3.11.18, NumPy 1.26.4, PyArrow 19.0.1. Checkpoint SHA-256 values and official URLs are in `models/aizynth-data/download-manifest.json` (temporary signed URLs were removed).
- SynthEx submission `e4ff392ef0e9bdd58799922444901d6e76e5e6fd`, Python 3.11.18, editable package 0.1.0. Local source patch is not upstream committed.
- Parrot `0fb2325567e21011589641544e32427c8244e2a9`, Python 3.9.25, CPU PyTorch 1.13.1, Transformers 4.18.0, SimpleTransformers 0.63.6, RDKit 2023.09.6. Checkpoint archive SHA-256 `ecd8d06cf76a66f8d59cc0259d90f9a8083f0851ff693fda4d09554b8b35610c`; checkpoint weight SHA-256 `f226fcea2f9bbb510e9a2053991f50374fd3a2427391bdc0b4c7e0b59974f816`.
- rxn_yields `d9e6b87ce1b881978490d68bfc00021e3b48127a`, Python 3.8.20, CPU PyTorch 1.5.1, SimpleTransformers 0.34.4, Transformers 2.11.0, Tokenizers 0.7.0, NumPy 1.23.5, RDKit 2023.09.6. The official example checkpoint SHA-256 is in `installation/checkpoint_sha256.json`.
- DRFP source `f3b713446a3c869d56d1f40ae4884e5ade796c83`, PyPI `drfp==0.3.7`, Python 3.11.18, NumPy 2.4.6, RDKit 2026.09.3, XGBoost 3.2.0. Official regressor SHA-256 is in `installation/checkpoint_sha256.json`.

See `environment_versions.txt` for exact `pip freeze` output and `model_status.csv` for the state table. `installation_manifest.json` records locations, hashes, and managed paths.

## Failures and corrections

1. AiZynthFinder's optional `[all]` installation exceeded ten minutes; it was stopped and the official base package was installed. Initial PyArrow 26.0.1 failed with NumPy 1.26.4; pinning the Colab-compatible PyArrow 19.0.1 fixed import and execution.
2. SynthEx's replay demo initially failed because Windows text newline conversion changed bytes after its SHA-256 was computed. A local UTF-8 byte-write patch fixed the demo. Live model access remains unavailable without a Gemini credential.
3. Parrot's supplied CPU environment is Linux-oriented. The initial Python 3.10 environment failed because upstream SimpleTransformers refers to removed `collections.Iterable`. A Python 3.9 CPU-only environment succeeded. The official inference lambda also failed in a Windows spawned worker; passing the module-level canonicalization function fixed that issue.
4. Yield-BERT's first editable install used the Korean Windows default codec and failed to decode the upstream README; setting UTF-8 for the install process fixed it. Its old code needs NumPy 1.23.5 (`np.typeDict` was removed in NumPy 1.24). A modern tokenizer resolver attempted an unavailable Rust build dependency, so the upstream-era Tokenizers 0.7.0 wheel was pinned. Both the B–H and Suzuki checkpoints then loaded and returned output.
5. DRFP's official XGBoost regressor was initially tried through `XGBRegressor` (which requires scikit-learn); using the XGBoost `Booster` API directly avoided an unnecessary dependency. Prediction succeeded; XGBoost warned that the repository model predates 1.6.

Full command output is retained in `logs/`. Some pip warnings are expected for legacy dependencies, but the verified inference scripts returned exit code 0.

## Reproduce and cleanup

Commands are in `README_LOCAL_SETUP.md`; exact scripts and configs are under `installation/`. The cleanup script defaults to dry-run and never removes `repositories/OrganicSynthesisFinal`; source clones require the extra `-IncludeRepositories` option. Installation records and the handoff ZIP are intentionally retained by the script. Read `CLEANUP_GUIDE.md` before an eventual cleanup. The cleanup script was not executed.

## GitHub status

Local source repository: `repositories/OrganicSynthesisFinal`; starting revision `d1ca05175146ea5fbc87860aa0550d8dbafd3b00`. Review-safe setup records were pushed to `main` (setup publication commit `56fb777`; latest setup-record revision `898ff47e0649edd3437b8a350970cf6a5016d0bc`). Large model files, virtual environments, caches, stock databases, and credentials are excluded from Git.
