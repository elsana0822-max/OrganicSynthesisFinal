param(
  [Parameter(Mandatory=$true)][string]$Docx,
  [string]$Pdf,
  [switch]$AllowOverLimitReview
)
$ErrorActionPreference = 'Stop'
$word = $null
$doc = $null
$version = $null
$pages = $null
try {
  $path = (Resolve-Path -LiteralPath $Docx).Path
  $pdfPath = $null
  if (-not [string]::IsNullOrWhiteSpace($Pdf)) {
    $pdfPath = [System.IO.Path]::GetFullPath($Pdf)
    if (Test-Path -LiteralPath $pdfPath) { throw 'PDF output already exists.' }
  }
  $before = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  try {
    $word = New-Object -ComObject Word.Application
  } catch [System.Runtime.InteropServices.COMException] {
    if ($_.Exception.HResult -eq -2147221164) {
      [Console]::Out.WriteLine('Microsoft Word COM is not registered.')
      exit 3
    }
    throw
  }
  $word.Visible = $false
  $word.DisplayAlerts = 0
  $doc = $word.Documents.Open($path, $false, $true)
  $doc.Repaginate()
  $pages = [int]$doc.ComputeStatistics(2)
  $version = [string]$word.Version
  if ($pdfPath -and $pages -ge 1 -and ($pages -le 20 -or $AllowOverLimitReview)) {
    try {
      $doc.ExportAsFixedFormat($pdfPath, 17)
    } catch {
      [Console]::Error.WriteLine("Word PDF export failed: $($_.Exception.GetType().Name)")
      if ($pages -gt 20) { exit 2 }
      exit 4
    }
  }
  $after = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $pdfExists = if ($pdfPath) { Test-Path -LiteralPath $pdfPath } else { $false }
  $pdfCheck = (-not $pdfPath) -or $pdfExists
  $pass = ($before -eq $after -and $pages -ge 1 -and $pages -le 20 -and $pdfCheck)
  [ordered]@{
    renderer='Microsoft Word'; version=$version; pages=$pages
    docx_sha256=$after; word_page_gate_pass=$pass; pdf_exported=$pdfExists
  } | ConvertTo-Json -Compress
  if (-not $pass) { exit 1 }
} catch {
  [Console]::Error.WriteLine("Word page gate error: $($_.Exception.GetType().Name)")
  exit 2
} finally {
  if ($null -ne $doc) { try { $doc.Close(0) } catch {} }
  if ($null -ne $word) { try { $word.Quit(0) } catch {} }
  if ($null -ne $doc) { [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($doc) }
  if ($null -ne $word) { [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) }
}

