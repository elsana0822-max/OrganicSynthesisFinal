[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [switch]$Execute,
    [switch]$IncludeRepositories
)

$ErrorActionPreference = 'Stop'
$Workspace = [System.IO.Path]::GetFullPath('C:\OrganicSynthesisWorkspace').TrimEnd('\')
$ProjectRepo = Join-Path $Workspace 'repositories\OrganicSynthesisFinal'

function Test-ContainedPath([string]$Candidate) {
    $full = [System.IO.Path]::GetFullPath($Candidate).TrimEnd('\')
    if (-not $full.StartsWith($Workspace + '\', [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Refusing path outside workspace: $full"
    }
    if ($full -eq $ProjectRepo) { throw "Refusing to remove the OrganicSynthesisFinal repository." }
    $item = Get-Item -LiteralPath $full -Force
    if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
        throw "Refusing reparse point or junction: $full"
    }
    $reparse = Get-ChildItem -LiteralPath $full -Force -Recurse -ErrorAction Stop | Where-Object {
        ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0
    } | Select-Object -First 1
    if ($reparse) { throw "Refusing tree containing reparse point: $($reparse.FullName)" }
    return $full
}

$targets = @(
    'environments', 'models', 'datasets', 'cache', 'logs', 'verification'
)
if ($IncludeRepositories) {
    $targets += @('repositories\aizynthfinder', 'repositories\synthex', 'repositories\Parrot', 'repositories\rxn_yields', 'repositories\drfp')
}

$resolved = foreach ($relative in $targets) {
    $candidate = Join-Path $Workspace $relative
    if (Test-Path -LiteralPath $candidate) { Test-ContainedPath $candidate }
}

Write-Host 'Dry run: the following project-managed paths are eligible for removal:'
$resolved | ForEach-Object { Write-Host "  $_" }
Write-Host "The OrganicSynthesisFinal repository is always preserved: $ProjectRepo"
if (-not $Execute) {
    Write-Host 'No files were removed. Pass -Execute only after backing up source/results to GitHub and elsewhere.'
    exit 0
}

$confirmation = Read-Host "Confirm that GitHub/source backups and experiment results are preserved. Type REMOVE $Workspace"
if ($confirmation -cne "REMOVE $Workspace") { throw 'Confirmation did not match; nothing was removed.' }
if ($IncludeRepositories) {
    $repoConfirmation = Read-Host 'Type REMOVE SOURCE CLONES to remove downloaded source clones (project repository remains protected)'
    if ($repoConfirmation -cne 'REMOVE SOURCE CLONES') { throw 'Source-clone confirmation did not match; nothing was removed.' }
}

foreach ($path in $resolved) {
    $safe = Test-ContainedPath $path
    if ($PSCmdlet.ShouldProcess($safe, 'Remove project-managed files')) {
        Remove-Item -LiteralPath $safe -Recurse -Force
        Write-Host "Removed $safe"
    }
}
