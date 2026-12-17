param([Parameter(Mandatory=$true)][string]$Docx, [string]$Pdf)
$ErrorActionPreference = 'Stop'
$path = (Resolve-Path -LiteralPath $Docx).Path
$before = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
$word = $null; $doc = $null
try {
  $word = New-Object -ComObject Word.Application
  $word.Visible = $false
  $word.DisplayAlerts = 0
  $doc = $word.Documents.Open($path, $false, $true)
  $doc.Repaginate()
  $pages = $doc.ComputeStatistics(2)
  $version = $word.Version
  if ($Pdf -and $pages -ge 1 -and $pages -le 20) { $doc.ExportAsFixedFormat($Pdf, 17) }
} finally {
  if ($null -ne $doc) { $doc.Close(0) }
  if ($null -ne $word) { $word.Quit(0) }
}
$after = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
$pass = ($before -eq $after -and $pages -ge 1 -and $pages -le 20)
[ordered]@{renderer='Microsoft Word';version=$version;pages=$pages;docx_sha256=$after.ToLowerInvariant();word_page_gate_pass=$pass} | ConvertTo-Json
if (-not $pass) { exit 1 }
