Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName UIAutomationClient
Add-Type -AssemblyName UIAutomationTypes
Add-Type @"
using System;using System.Runtime.InteropServices;public class EpiWin{
[DllImport("user32.dll")]public static extern bool ShowWindow(IntPtr h,int n);
[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")]public static extern IntPtr SetFocus(IntPtr h);
[DllImport("user32.dll")]public static extern IntPtr SendMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
[DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
}
"@
$rootDir=(Resolve-Path "$PSScriptRoot\..").Path
$raw=Join-Path $rootDir 'raw\episuite';$null=New-Item -ItemType Directory -Force $raw
$terminal=[IntPtr]262502;$main=[IntPtr]1508692;$edit=[IntPtr]1706350;$calc=[IntPtr]459426
$molecules=@(
 @{name='ethyl_trifluoroacetate';smiles='CCOC(=O)C(F)(F)F'},
 @{name='diketone';smiles='Cc1ccc(C(=O)CC(=O)C(F)(F)F)cc1'},
 @{name='4_sulfamidophenylhydrazine';smiles='NNc1ccc(S(N)(=O)=O)cc1'}
)
foreach($m in $molecules){
  [EpiWin]::ShowWindow($terminal,6)|Out-Null;Start-Sleep -Milliseconds 200
  [EpiWin]::SetForegroundWindow($main)|Out-Null;Start-Sleep -Milliseconds 250
  [EpiWin]::SetFocus($edit)|Out-Null
  [Windows.Forms.SendKeys]::SendWait('{HOME}{DELETE 200}')
  [Windows.Forms.Clipboard]::SetText($m.smiles)
  [Windows.Forms.SendKeys]::SendWait('^v')
  Start-Sleep -Milliseconds 250
  [void][EpiWin]::SendMessage($calc,0x00F5,[IntPtr]::Zero,[IntPtr]::Zero)
  Start-Sleep -Milliseconds 1500
  $deadline=(Get-Date).AddSeconds(12);$resultHwnd=[IntPtr]::Zero
  while((Get-Date)-lt $deadline){
    $wins=[System.Windows.Automation.AutomationElement]::RootElement.FindAll([System.Windows.Automation.TreeScope]::Children,[System.Windows.Automation.Condition]::TrueCondition)
    foreach($w in $wins){if($w.Current.ProcessId -eq 3056 -and $w.Current.Name -eq 'MpBp Results'){$resultHwnd=[IntPtr]$w.Current.NativeWindowHandle;break}}
    if($resultHwnd -ne [IntPtr]::Zero){break};Start-Sleep -Milliseconds 250
  }
  if($resultHwnd -eq [IntPtr]::Zero){"NO_RESULT $($m.name)";continue}
  [EpiWin]::SetForegroundWindow($resultHwnd)|Out-Null;Start-Sleep -Milliseconds 250
  $bmp=New-Object Drawing.Bitmap([Windows.Forms.Screen]::PrimaryScreen.Bounds.Width,[Windows.Forms.Screen]::PrimaryScreen.Bounds.Height)
  $g=[Drawing.Graphics]::FromImage($bmp);$g.CopyFromScreen(0,0,0,0,$bmp.Size);$bmp.Save((Join-Path $raw "mpbp_$($m.name)_result_screen.png"));$g.Dispose();$bmp.Dispose()
  [Windows.Forms.SendKeys]::SendWait('^a');[Windows.Forms.SendKeys]::SendWait('^c');Start-Sleep -Milliseconds 250
  if([Windows.Forms.Clipboard]::ContainsText()){$txt=[Windows.Forms.Clipboard]::GetText();$txt | Set-Content (Join-Path $raw "mpbp_$($m.name)_output.txt") -Encoding utf8;"SAVED $($m.name) chars=$($txt.Length)"}else{"EMPTY_CLIPBOARD $($m.name)"}
  [EpiWin]::PostMessage($resultHwnd,0x0010,[IntPtr]::Zero,[IntPtr]::Zero)|Out-Null;Start-Sleep -Milliseconds 300
}
