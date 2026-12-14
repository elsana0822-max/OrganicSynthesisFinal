# Local setup and reproduction notes

Dedicated root: `C:\OrganicSynthesisWorkspace`. Do not run project commands from the system Python or the existing Anaconda base environment. Environments are isolated under `environments/`; model weights and downloaded data stay under the workspace or the official source clone.

For any future installation in this workspace, first dot-source `installation/set_project_env.ps1` in the active PowerShell process to set project-local pip, Conda, and Hugging Face caches. This task also reused existing shared pip/Conda caches outside the workspace; they are recorded in the manifest and intentionally excluded from cleanup.

## CPU checks

```powershell
& C:\OrganicSynthesisWorkspace\environments\aizynth-py311\Scripts\aizynthcli.exe --help
& C:\OrganicSynthesisWorkspace\environments\aizynth-py311\python.exe -c "import aizynthfinder, numpy, pyarrow; print(aizynthfinder.__version__, numpy.__version__, pyarrow.__version__)"
& C:\OrganicSynthesisWorkspace\environments\parrot-py39-cpu\python.exe C:\OrganicSynthesisWorkspace\repositories\Parrot\inference.py --help
& C:\OrganicSynthesisWorkspace\environments\parrot-py39-cpu\python.exe C:\OrganicSynthesisWorkspace\repositories\Parrot\inference.py --config C:\OrganicSynthesisWorkspace\installation\parrot_uspto_cpu.yaml --input C:\OrganicSynthesisWorkspace\verification\parrot\input_demo.txt --output C:\OrganicSynthesisWorkspace\verification\parrot\rerun.csv --gpu -1 --num_workers 2 --inference_batch_size 8
& C:\OrganicSynthesisWorkspace\environments\yields-py38-cpu\python.exe C:\OrganicSynthesisWorkspace\installation\verify_yields.py
& C:\OrganicSynthesisWorkspace\environments\drfp-py311-cpu\python.exe C:\OrganicSynthesisWorkspace\installation\verify_drfp.py
& C:\OrganicSynthesisWorkspace\environments\synthex-py311\Scripts\synthex.exe --help
& C:\OrganicSynthesisWorkspace\installation\run_synthex_demo.ps1
```

AiZynthFinder local search was run with the official public USPTO expansion policy, Ringbreaker policy, filter, and ZINC stock config in `models/aizynth-data/config.yml`; details and output are saved under `verification/aizynth/`. Parrot's example run uses the official USPTO checkpoint and three upstream demo reactions. Yield-BERT and DRFP smoke tests use the upstream HTE sample datasets and are not predictions for Celecoxib.

## SynthEx live Gemini API verification

The SynthEx API and route-stage check is documented in examples/synthex-live-celecoxib/live-verification.md. The process/user environment variable must be available to the launched process; do not put its value in project files, command arguments, logs, or GitHub.

The minimal Gemini smoke command is in verify_synthex_gemini.py. To reproduce the constrained one-step route-stage run, run run_synthex_seeded_route.py from the SynthEx Python 3.11 environment. Its strategy constraint is provided explicitly and is not a model-generated strategy. The automatic strategy failure and the partial constrained result are both retained in examples/synthex-live-celecoxib/; neither is an experimental procedure.

Live outputs demonstrate API connection and partial route generation only. Automatic route generation attempted invalid aromatic-bond cleavage. The constrained route's leaves are not in stock and its coupling conditions are generic. Do not treat the result as a complete synthesis route or validated experimental condition.

## Deliberate compatibility adjustments

- AiZynthFinder 4.4.1 base install is pinned to NumPy 1.26.4 and PyArrow 19.0.1; `pip install[all]` was attempted but stalled for over ten minutes, and the base install sufficed for the verified CLI/search. The first `pyarrow` selection (26.0.1) was incompatible with NumPy 1.26.4 at import time.
- Parrot uses its CPU-only `torch==1.13.1+cpu` stack in Python 3.9. Its upstream environment file targets Linux and old Python. Python 3.10 failed on upstream `collections.Iterable`; the Windows clone has a one-line module-level function patch to avoid Pandarallel lambda pickling. See `git diff` in the clone and the installation report.
- Yield-BERT uses Python 3.8.20, CPU PyTorch 1.5.1, SimpleTransformers 0.34.4, Transformers 2.11.0, Tokenizers 0.7.0, NumPy 1.23.5, SciPy 1.4.1, and scikit-learn 0.23.1. These are old project-era dependencies. In the verified Suzuki sample, normalized output was denormalized using the training split mean and standard deviation, as in the upstream notebook.
- DRFP 0.3.7 fingerprints a 2048-bit reaction vector. The official repository's Buchwald–Hartwig XGBoost model was loaded and exercised. The older XGBoost JSON loaded with an upstream compatibility warning under XGBoost 3.2.0.
- SynthEx's offline demo is a replay with simulated LLM responses. Gemini API authentication and a constrained live route stage were verified; the automatic route failure and partial constrained output are documented in examples/synthex-live-celecoxib/live-verification.md. The local Windows-only artifact-writing patch is also recorded in the installation report.

Never interpret smoke-test predictions as the Celecoxib route's actual isolated yield. The Yield-BERT checkpoint is for Suzuki–Miyaura HTE; the DRFP checkpoint is for Buchwald–Hartwig HTE. The Parrot checkpoint is USPTO condition data and does not include licensed Reaxys temperature model assets.
