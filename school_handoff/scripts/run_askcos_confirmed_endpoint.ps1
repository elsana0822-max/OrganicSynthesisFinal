param(
    [Parameter(Mandatory = $true)]
    [ValidateNotNullOrEmpty()]
    [string]$BaseUrl,
    [hashtable]$Headers = @{}
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$inputDir = Join-Path $root 'inputs'
$outputDir = Join-Path $root 'results/askcos'
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
$base = $BaseUrl.TrimEnd('/')
if ($base -notmatch '^https?://') { throw 'BaseUrl must be the exact HTTPS/HTTP host supplied by the school administrator.' }
$endpoint = "$base/api/v2/condition/FP"
foreach ($stepId in @('AIZ-R01-S01', 'AIZ-R01-S02')) {
    $requestPath = Join-Path $inputDir "$stepId.askcos.json"
    $request = Get-Content -Raw -Encoding utf8 $requestPath | ConvertFrom-Json
    $response = Invoke-RestMethod -Method Post -Uri $endpoint -Headers $Headers -ContentType 'application/json' -Body ($request | ConvertTo-Json -Depth 10 -Compress)
    $response | ConvertTo-Json -Depth 20 | Set-Content -Encoding utf8 (Join-Path $outputDir "$stepId.response.json")
}
Write-Output 'Saved two raw ASKCOS v2 condition/FP responses. Confirm the deployed version and schema before importing.'
