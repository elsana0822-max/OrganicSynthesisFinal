$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $PSScriptRoot
$raw = Join-Path $base 'raw\episuite'
New-Item -ItemType Directory -Force -Path $raw | Out-Null
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class EpiWinApi {
 [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string c,string t);
 [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindowEx(IntPtr p,IntPtr c,string cn,string t);
 [DllImport("user32.dll")] public static extern IntPtr GetDlgItem(IntPtr h,int id);
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern IntPtr SendMessage(IntPtr h,uint m,IntPtr w,string l);
 [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
 [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int n);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h,out RECT r);
 [StructLayout(LayoutKind.Sequential)] public struct RECT {public int Left,Top,Right,Bottom;}
}
"@
$main = [EpiWinApi]::FindWindow('MyClass','EPI v4.10')
if ($main -eq [IntPtr]::Zero) { throw 'Existing EPI v4.10 main window not found; no new application started.' }
$targets = @(
 @{file='experiment08_diketone_epi_summary.txt'; image='experiment08_diketone_epi_screen.png'; smiles='Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1'},
 @{file='experiment08_sulfamidophenylhydrazine_freebase_epi_summary.txt'; image='experiment08_sulfamidophenylhydrazine_freebase_epi_screen.png'; smiles='NNc1ccc(S(N)(=O)=O)cc1'}
)
$records = @()
foreach ($t in $targets) {
 $start = (Get-Date).ToUniversalTime().ToString('o')
 $resOld = [EpiWinApi]::FindWindow('ChildClass','EPI Results')
 if ($resOld -ne [IntPtr]::Zero) { [void][EpiWinApi]::SendMessage($resOld,0x0010,[IntPtr]::Zero,[IntPtr]::Zero); Start-Sleep -Milliseconds 700 }
 $edit=[EpiWinApi]::GetDlgItem($main,101); $calc=[EpiWinApi]::GetDlgItem($main,2004)
 if ($edit -eq [IntPtr]::Zero -or $calc -eq [IntPtr]::Zero) { throw 'Expected EPI input/calculation controls absent.' }
 [void][EpiWinApi]::SendMessage($edit,0x000C,[IntPtr]::Zero,$t.smiles)
 # BM_CLICK must be posted asynchronously: the EPI main thread opens a modal dialog.
 [void][EpiWinApi]::PostMessage($calc,0x00F5,[IntPtr]::Zero,[IntPtr]::Zero)
 $dlg=[IntPtr]::Zero
 for($i=0;$i -lt 20 -and $dlg -eq [IntPtr]::Zero;$i++){Start-Sleep -Milliseconds 250;$dlg=[EpiWinApi]::FindWindow('#32770','Run Estimation Programs')}
 if($dlg -eq [IntPtr]::Zero){throw 'Run Estimation Programs modal did not appear; calculation not reported.'}
 $btn=[EpiWinApi]::FindWindowEx($dlg,[IntPtr]::Zero,'Button','START')
 if($btn -eq [IntPtr]::Zero){throw 'START button not found; calculation not reported.'}
 [void][EpiWinApi]::PostMessage($btn,0x00F5,[IntPtr]::Zero,[IntPtr]::Zero)
 $res=[IntPtr]::Zero
 for($i=0;$i -lt 120 -and $res -eq [IntPtr]::Zero;$i++){Start-Sleep -Milliseconds 500;$res=[EpiWinApi]::FindWindow('ChildClass','EPI Results')}
 if($res -eq [IntPtr]::Zero){throw 'EPI Results window did not appear.'}
 [void][EpiWinApi]::ShowWindow($res,9); [void][EpiWinApi]::SetForegroundWindow($res); Start-Sleep -Milliseconds 500
 [System.Windows.Forms.SendKeys]::SendWait('^a'); Start-Sleep -Milliseconds 200; [System.Windows.Forms.SendKeys]::SendWait('^c'); Start-Sleep -Milliseconds 500
 $txt=[System.Windows.Forms.Clipboard]::GetText()
 if(-not $txt.Contains($t.smiles)){ throw "Copied EPI output did not contain the current input SMILES: $($t.file)" }
 $dest=Join-Path $raw $t.file; [IO.File]::WriteAllText($dest,$txt,[Text.UTF8Encoding]::new($false))
 $rect=New-Object EpiWinApi+RECT; [void][EpiWinApi]::GetWindowRect($res,[ref]$rect)
 $w=$rect.Right-$rect.Left; $h=$rect.Bottom-$rect.Top
 if($w -lt 300 -or $h -lt 200){throw 'Result window dimensions invalid.'}
 $bmp=New-Object System.Drawing.Bitmap($w,$h); $g=[System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($rect.Left,$rect.Top,0,0,$bmp.Size); $img=Join-Path $raw $t.image; $bmp.Save($img,[System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose();$bmp.Dispose()
 $end=(Get-Date).ToUniversalTime().ToString('o')
 $records += [pscustomobject]@{input_smiles=$t.smiles;started_utc=$start;finished_utc=$end;summary_path=$dest;screenshot_path=$img;copied_chars=$txt.Length;contains_current_smiles=$true;module_line=($txt -split "`r?`n" | Where-Object {$_ -match 'MPBPWIN'} | Select-Object -First 1)}
}
$records | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 (Join-Path $raw 'experiment08_epi_gui_runs.json')
$records | Select-Object input_smiles,started_utc,finished_utc,copied_chars,contains_current_smiles,module_line | Format-List
