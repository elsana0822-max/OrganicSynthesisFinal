$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$drive = Get-PSDrive -Name (Split-Path -Qualifier $root).TrimEnd(':')
$commands = @('python', 'python3', 'py', 'git', 'conda', 'mopac', 'mopac2016', 'opencode', 'pi', 'feynman', 'EPIWIN', 'discovery_studio')
$found = foreach ($name in $commands) {
    $item = Get-Command $name -ErrorAction SilentlyContinue | Select-Object -First 1
    [pscustomobject]@{ name = $name; path = if ($item) { $item.Source } else { $null } }
}
$python = Get-Command python -ErrorAction SilentlyContinue
$pythonVersion = $null
if ($python) { $pythonVersion = (& $python.Source --version 2>&1 | Out-String).Trim() }
[pscustomobject]@{
    captured_utc = [DateTime]::UtcNow.ToString('o')
    computer = $env:COMPUTERNAME
    os = [System.Environment]::OSVersion.VersionString
    workspace = $root
    free_bytes = [int64]$drive.Free
    python_version = $pythonVersion
    commands = @($found)
    note = 'Presence/path check only. OpenCode/pi/Feynman versions and model lists must be captured separately if used. No software, endpoint, checkpoint, credentials, or model was tested.'
} | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 (Join-Path $root 'school_environment_check.json')
Write-Output "Wrote school_environment_check.json under $root; environment presence only."
