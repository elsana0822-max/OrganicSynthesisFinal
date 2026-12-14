param([string]$OutputPath = (Join-Path (Split-Path -Parent $PSScriptRoot) 'OrganicSynthesis_School_Results.zip'))
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$results = Join-Path $root 'results'
if (-not (Test-Path $results)) { throw 'No results directory exists; save school outputs before packaging.' }
$resolvedRoot = [IO.Path]::GetFullPath($root + [IO.Path]::DirectorySeparatorChar)
$resolvedOutput = [IO.Path]::GetFullPath($OutputPath)
if (-not $resolvedOutput.StartsWith($resolvedRoot, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output ZIP must remain inside school_handoff.' }
if (Test-Path $resolvedOutput) { throw 'Output ZIP already exists; choose a new name to preserve the earlier archive.' }
Compress-Archive -Path (Join-Path $results '*') -DestinationPath $resolvedOutput
$zip = [IO.Compression.ZipFile]::OpenRead($resolvedOutput)
try { if ($zip.Entries.Count -eq 0) { throw 'Archive is empty.' } } finally { $zip.Dispose() }
Write-Output $resolvedOutput
