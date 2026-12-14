# Dot-source this file in the current PowerShell session before future installs.
# It does not persist variables to Windows and does not change global PATH/config.
$Workspace = 'C:\OrganicSynthesisWorkspace'
$env:PIP_CACHE_DIR = Join-Path $Workspace 'cache\pip'
$env:HF_HOME = Join-Path $Workspace 'cache\huggingface'
$env:TRANSFORMERS_CACHE = Join-Path $Workspace 'cache\huggingface\transformers'
$env:CONDA_PKGS_DIRS = Join-Path $Workspace 'cache\conda-pkgs'
New-Item -ItemType Directory -Force -Path $env:PIP_CACHE_DIR,$env:HF_HOME,$env:CONDA_PKGS_DIRS | Out-Null
Write-Host "Project-scoped caches active in this PowerShell process: $Workspace\cache"
