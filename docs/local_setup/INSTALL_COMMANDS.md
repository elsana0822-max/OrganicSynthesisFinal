# Installation commands recorded from this setup

Run commands from PowerShell with model-specific environments and the dedicated workspace. Define this variable for the environment creation commands below, or replace it with the executable for your existing Conda installation:

```powershell
$Conda = Join-Path $env:USERPROFILE 'anaconda3\Scripts\conda.exe'
```

For future installs, dot-source `set_project_env.ps1` first so package/model caches stay under the workspace for that PowerShell process. Versions reflect the actual successful setup; optional additions in upstream READMEs were not installed unless required for the verified inference path. During this setup, pip/Conda reused their pre-existing shared caches; these are recorded as external shared caches and intentionally excluded from cleanup.

## AiZynthFinder

```powershell
& $Conda create -y -p C:\OrganicSynthesisWorkspace\environments\aizynth-py311 python=3.11 pip
& C:\OrganicSynthesisWorkspace\environments\aizynth-py311\python.exe -m pip install "aizynthfinder[all]==4.4.1"
# The optional [all] command stalled >10 min and was stopped. Successful base install:
& C:\OrganicSynthesisWorkspace\environments\aizynth-py311\python.exe -m pip install "aizynthfinder==4.4.1" "numpy==1.26.4" "pyarrow==19.0.1"
```

The script `download_aizynth_public_data.py` uses the official Zenodo/Figshare URLs, checks file sizes and SHA-256, and writes under `models/aizynth-data/`. `models/aizynth-data/config.yml` references the downloaded policies, filter, and stock.

## SynthEx

```powershell
& $Conda create -y -p C:\OrganicSynthesisWorkspace\environments\synthex-py311 python=3.11 pip
& C:\OrganicSynthesisWorkspace\environments\synthex-py311\python.exe -m pip install -e "C:\OrganicSynthesisWorkspace\repositories\synthex[manuscript]"
& C:\OrganicSynthesisWorkspace\environments\synthex-py311\python.exe -m pip install "pyarrow==19.0.1"
```

`run_synthex_demo.ps1` executes the offline replay demo. A real Gemini request needs an API key passed only to that process; no key is stored in this workspace.

## Parrot

The upstream `envs_cpu.yaml` is Linux-specific and did not provide a usable Windows environment. The successful Windows environment is Python 3.9.25, created with Conda under `environments/parrot-py39-cpu`, then populated with the CPU PyTorch 1.13.1 wheel from the official PyTorch CPU wheel index and the pinned packages recorded in `environment_versions.txt`. The official Parrot checkpoint/data files and their hashes are in `models/parrot/asset-manifest.json` and `models/parrot/extracted-asset-manifest.json`. The command wrapper and local patch are included alongside this file.

## Yield-BERT

The official package pins in `repositories/rxn_yields/settings.ini` were installed in Python 3.8.20. PyTorch was explicitly installed from the official CPU wheel index:

```powershell
& $Conda create -y -p C:\OrganicSynthesisWorkspace\environments\yields-py38-cpu python=3.8 pip
& C:\OrganicSynthesisWorkspace\environments\yields-py38-cpu\python.exe -m pip install "torch==1.5.1+cpu" -f https://download.pytorch.org/whl/torch_stable.html
$env:PYTHONUTF8='1'
& C:\OrganicSynthesisWorkspace\environments\yields-py38-cpu\python.exe -m pip install -e C:\OrganicSynthesisWorkspace\repositories\rxn_yields --no-deps
```

The exact tested dependency versions are in `environment_versions.txt`; `verify_yields.py` reruns the upstream B?밐 and Suzuki examples. The environment's old NumPy version is deliberate for upstream compatibility.

## DRFP

```powershell
& $Conda create -y -p C:\OrganicSynthesisWorkspace\environments\drfp-py311-cpu python=3.11 pip
& C:\OrganicSynthesisWorkspace\environments\drfp-py311-cpu\python.exe -m pip install drfp==0.3.7
```

The source checkout includes the official B?밐 XGBoost model. `verify_drfp.py` creates the 2048-bit DRFP input and runs the model on one HTE example. The model is limited to its B?밐 training domain.

