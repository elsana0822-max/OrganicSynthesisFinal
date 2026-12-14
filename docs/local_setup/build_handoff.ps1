param([switch]$Replace)

$ErrorActionPreference = 'Stop'
$Workspace = [System.IO.Path]::GetFullPath('C:\OrganicSynthesisWorkspace').TrimEnd('\')
$Handoff = Join-Path $Workspace 'handoff'
$BuildId = [guid]::NewGuid().ToString('N')
$Stage = Join-Path $Handoff ('.OrganicSynthesis_LocalSetup_Handoff_contents_' + $BuildId)
$Zip = Join-Path $Handoff 'OrganicSynthesis_LocalSetup_Handoff.zip'
$ZipTemp = Join-Path $Handoff ('OrganicSynthesis_LocalSetup_Handoff_' + $BuildId + '.tmp.zip')
$ZipBackup = Join-Path $Handoff 'OrganicSynthesis_LocalSetup_Handoff.previous.zip'

if (Test-Path -LiteralPath $Zip) {
    if (-not $Replace) { throw "Refusing to overwrite existing handoff ZIP without -Replace: $Zip" }
    $existing = Get-Item -LiteralPath $Zip -Force
    if (($existing.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw 'Refusing to replace a reparse point.' }
}
if (Test-Path -LiteralPath $Stage) { throw "Refusing to overwrite existing staging directory: $Stage" }
if (-not ([System.IO.Path]::GetFullPath($Stage).StartsWith($Workspace + '\', [StringComparison]::OrdinalIgnoreCase))) { throw 'Staging directory escaped workspace.' }

New-Item -ItemType Directory -Path $Stage | Out-Null
foreach ($folder in @('installation', 'logs', 'verification')) {
    Copy-Item -LiteralPath (Join-Path $Workspace $folder) -Destination (Join-Path $Stage $folder) -Recurse
}
New-Item -ItemType Directory -Path (Join-Path $Stage 'models') | Out-Null
Copy-Item -LiteralPath (Join-Path $Workspace 'models\aizynth-data\config.yml') -Destination (Join-Path $Stage 'models\aizynth-data-config.yml')
Copy-Item -LiteralPath (Join-Path $Workspace 'models\aizynth-data\download-manifest.json') -Destination (Join-Path $Stage 'models\aizynth-download-manifest.json')
Copy-Item -LiteralPath (Join-Path $Workspace 'models\parrot\asset-manifest.json') -Destination (Join-Path $Stage 'models\parrot-asset-manifest.json')
Copy-Item -LiteralPath (Join-Path $Workspace 'models\parrot\extracted-asset-manifest.json') -Destination (Join-Path $Stage 'models\parrot-extracted-asset-manifest.json')
New-Item -ItemType Directory -Path (Join-Path $Stage 'github') | Out-Null
Copy-Item -LiteralPath (Join-Path $Workspace 'repositories\OrganicSynthesisFinal\docs\local_setup') -Destination (Join-Path $Stage 'github\local_setup') -Recurse

$secretPattern = 'x-amz-signature|AIza|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY|GEMINI_API_KEY\s*='
$geminiCredential = $env:GEMINI_API_KEY
foreach ($file in Get-ChildItem -LiteralPath $Stage -Recurse -File) {
    if ($file.Name -eq 'build_handoff.ps1') { continue }
    $content = [IO.File]::ReadAllText($file.FullName)
    if ([regex]::IsMatch($content, $secretPattern, [Text.RegularExpressions.RegexOptions]::IgnoreCase)) {
        throw "Credential-like text detected in $($file.FullName); archive not created."
    }
    if ($geminiCredential -and $content.Contains($geminiCredential)) {
        throw "The current Gemini credential is present in $($file.FullName); archive not created."
    }
}

if (Test-Path -LiteralPath $ZipTemp) { throw "Refusing to overwrite existing temp archive: $ZipTemp" }
Compress-Archive -Path (Join-Path $Stage '*') -DestinationPath $ZipTemp -CompressionLevel Optimal
if (Test-Path -LiteralPath $Zip) {
    if (Test-Path -LiteralPath $ZipBackup) { throw "Refusing to overwrite backup archive: $ZipBackup" }
    [IO.File]::Replace($ZipTemp, $Zip, $ZipBackup)
    Remove-Item -LiteralPath $ZipBackup -Force
} else {
    Move-Item -LiteralPath $ZipTemp -Destination $Zip
}
Remove-Item -LiteralPath $Stage -Recurse -Force
Write-Host "Handoff archive created: $Zip"
