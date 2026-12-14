param(
    [Parameter(Mandatory = $true)]
    [string]$OutputRoot,
    [string]$ExecutablePath = 'C:\OrganicSynthesisWorkspace\tools\mopac-23.2.6\mopac-23.2.6-win\bin\mopac.exe',
    [string]$PreparationDirectory = 'runs\celecoxib-20261214-experiment01-askcos-local\analysis\experiment02\mopac\preparation_v4'
)

$ErrorActionPreference = 'Stop'
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ExpectedHash = '0ee4912349f32755b92808a362a4dea543dc7405e0f2f43995d3953f4e849967'
$ExeResolved = (Resolve-Path -LiteralPath $ExecutablePath).Path
$ActualHash = (Get-FileHash -LiteralPath $ExeResolved -Algorithm SHA256).Hash.ToLowerInvariant()
if ($ActualHash -ne $ExpectedHash) {
    throw "mopac.exe SHA-256 mismatch. Expected $ExpectedHash; got $ActualHash. No calculation started."
}

$PrepResolved = (Resolve-Path -LiteralPath (Join-Path $RepoRoot $PreparationDirectory)).Path
$Manifest = Get-Content -LiteralPath (Join-Path $PrepResolved 'preparation_manifest.json') -Raw -Encoding utf8 | ConvertFrom-Json
if ($Manifest.mopac_keywords -ne 'PM6 EPS=78.4 PRECISE GNORM=0.1 OUTPUT(Q)') {
    throw 'Unexpected MOPAC keyword line in preparation manifest. No calculation started.'
}

$OutputResolved = [IO.Path]::GetFullPath($OutputRoot)
$RunsRoot = [IO.Path]::GetFullPath((Join-Path $RepoRoot 'runs'))
$RunsBoundary = $RunsRoot.TrimEnd('\') + '\'
if (-not $OutputResolved.StartsWith($RunsBoundary, [StringComparison]::OrdinalIgnoreCase)) {
    throw "OutputRoot must be inside this repository's runs directory: $RunsRoot"
}
if (Test-Path -LiteralPath $OutputResolved) {
    throw "Refusing to overwrite an existing directory: $OutputResolved"
}
New-Item -ItemType Directory -Path $OutputResolved | Out-Null

$Jobs = @(
    @{ Source = '01_celecoxib.mop'; Name = '01_celecoxib' },
    @{ Source = '02_4_methylacetophenone.mop'; Name = '02_methylacetophenone' },
    @{ Source = '03_ethyl_trifluoroacetate.mop'; Name = '03_trifluoroacetate' },
    @{ Source = '04_4_4_4_trifluoro_1__4_methylphenyl_butane_1_3_dione.mop'; Name = '04_diketone' },
    @{ Source = '05_4_sulfamidophenylhydrazine.mop'; Name = '05_hydrazine' },
    @{ Source = '06_hydrogen_chloride.mop'; Name = '06_hcl' }
)
$Records = @()
foreach ($Job in $Jobs) {
    $SourcePath = Join-Path (Join-Path $PrepResolved 'inputs') $Job.Source
    if (-not (Test-Path -LiteralPath $SourcePath)) { throw "Missing prepared input: $SourcePath" }
    $JobDirectory = Join-Path $OutputResolved $Job.Name
    New-Item -ItemType Directory -Path $JobDirectory | Out-Null
    $ShortInput = "$($Job.Name).mop"
    Copy-Item -LiteralPath $SourcePath -Destination (Join-Path $JobDirectory $ShortInput)
    $InputPath = Join-Path $JobDirectory $ShortInput
    $Started = (Get-Date).ToString('o')
    $Timer = [Diagnostics.Stopwatch]::StartNew()
    $Process = Start-Process -FilePath $ExeResolved -ArgumentList $ShortInput -WorkingDirectory $JobDirectory -PassThru -Wait -NoNewWindow `
        -RedirectStandardOutput (Join-Path $JobDirectory 'stdout.txt') `
        -RedirectStandardError (Join-Path $JobDirectory 'stderr.txt')
    $Timer.Stop()
    $OutPath = Join-Path $JobDirectory "$($Job.Name).out"
    $OutText = if (Test-Path -LiteralPath $OutPath) { Get-Content -LiteralPath $OutPath -Raw } else { '' }
    $Record = [ordered]@{
        command = "mopac.exe $ShortInput"
        executable_sha256 = $ActualHash
        working_directory = $JobDirectory
        start_local = $Started
        elapsed_seconds = [Math]::Round($Timer.Elapsed.TotalSeconds, 3)
        exit_code = $Process.ExitCode
        scf_converged = $OutText.Contains('SCF FIELD WAS ACHIEVED')
        final_heat_present = $OutText.Contains('FINAL HEAT OF FORMATION')
        normal_termination = $OutText.Contains('JOB ENDED NORMALLY')
        mopac_bz_used = $false
        input_sha256 = (Get-FileHash -LiteralPath $InputPath -Algorithm SHA256).Hash.ToLowerInvariant()
        output_sha256 = if (Test-Path -LiteralPath $OutPath) { (Get-FileHash -LiteralPath $OutPath -Algorithm SHA256).Hash.ToLowerInvariant() } else { $null }
    }
    $Records += [pscustomobject]$Record
    $Records | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $OutputResolved 'execution_manifest.json') -Encoding utf8
    if (-not $Record.scf_converged -or -not $Record.final_heat_present -or -not $Record.normal_termination) {
        throw "Output validation failed for $($Job.Name); later jobs were not started. Inspect its saved output."
    }
}

Write-Output "Finished sequential PM6/COSMO calculations. Review execution_manifest.json and every .out GNORM value under $OutputResolved"
