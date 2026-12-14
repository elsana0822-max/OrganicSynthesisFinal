$ErrorActionPreference = 'Stop'
$workspace = 'C:\OrganicSynthesisWorkspace'
$repository = Join-Path $workspace 'repositories\synthex'
$python = Join-Path $workspace 'environments\synthex-py311\python.exe'
$output = Join-Path $workspace 'verification\synthex\demo-run-windows-patched'
$log = Join-Path $workspace 'verification\synthex\offline-demo-windows-patched.txt'
if (Test-Path -LiteralPath $output) { throw "Output exists; choose a new path: $output" }
$env:PYTHONUTF8 = '1'
Push-Location $repository
try { & $python 'demo\run_demo.py' --output $output *> $log; $code=$LASTEXITCODE; Get-Content -Raw -Encoding UTF8 $log; exit $code }
finally { Pop-Location }
