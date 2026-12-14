[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$workspace = 'C:\OrganicSynthesisWorkspace'
$python = Join-Path $workspace 'environments\synthex-py311\python.exe'
$cli = Join-Path $workspace 'environments\synthex-py311\Scripts\synthex.exe'
$repo = Join-Path $workspace 'repositories\OrganicSynthesisFinal'
$install = Join-Path $workspace 'installation'
$verify = Join-Path $workspace 'verification\synthex'
$logs = Join-Path $workspace 'logs'
if (-not $env:GEMINI_API_KEY) { throw 'GEMINI_API_KEY is unavailable in this PowerShell process. No API request was sent.' }
$secret = $env:GEMINI_API_KEY
function Invoke-SanitizedCli([string[]]$Arguments, [string]$LogPath) {
  $captured = & $cli @Arguments 2>&1
  $code = $LASTEXITCODE
  foreach ($line in $captured) {
    $safe = ([string]$line).Replace($secret, '[REDACTED]')
    Add-Content -LiteralPath $LogPath -Value $safe -Encoding utf8
    Write-Output $safe
  }
  if ($code -ne 0) { throw "SynthEx CLI stage failed with exit code $code" }
}
$smoke = Join-Path $verify 'gemini_api_smoke.json'
$smokeResult = Get-Content -LiteralPath $smoke -Raw -Encoding utf8 | ConvertFrom-Json
if ($smokeResult.status -ne 'PASS') {
  & $python (Join-Path $install 'verify_synthex_gemini.py') $smoke
  if ($LASTEXITCODE -ne 0) { throw "Gemini API smoke test failed with exit code $LASTEXITCODE; route run skipped." }
  $smokeResult = Get-Content -LiteralPath $smoke -Raw -Encoding utf8 | ConvertFrom-Json
}
if ($smokeResult.status -ne 'PASS') { throw 'Gemini API smoke result is not PASS; route run skipped.' }
$targetJson = Get-Content -LiteralPath (Join-Path $repo 'inputs\celecoxib.json') -Raw
$smilesMatch = [regex]::Match($targetJson, '"smiles"\s*:\s*"([^"]+)"')
if (-not $smilesMatch.Success) { throw 'Could not extract target SMILES from project JSON.' }
$targetSmiles = $smilesMatch.Groups[1].Value
$runId = Get-Date -Format 'yyyyMMdd-HHmmss'
$out = Join-Path $verify "live-celecoxib-$runId"
$log = Join-Path $logs "synthex-live-$runId.log"
New-Item -ItemType Directory -Force -Path $logs | Out-Null
Push-Location (Join-Path $workspace 'repositories\synthex')
try {
  Invoke-SanitizedCli @('stage','strategies',$targetSmiles,'--target-id','celecoxib','--config',(Join-Path $install 'synthex-live-minimal.yml'),'--output',$out,'--strategy-count','1','--model','gemini-3.5-flash-lite') $log
  Invoke-SanitizedCli @('stage','routes',$out,'--route-steps','3','--edit-rounds','0','--model','gemini-3.5-flash-lite') $log
} finally { Pop-Location; Remove-Variable secret -ErrorAction SilentlyContinue }
Write-Output "Live SynthEx run output: $out"
Write-Output "Sanitized console log: $log"