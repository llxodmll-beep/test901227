# 파일 찾기 결과 클릭 시험 — 목록이 저절로 새로 고쳐지는 중에도 「누른 그 파일」이 열리는지 실제 마우스로 확인한다.
# 2.6 까지: 파일이 바뀌면 목록이 새로 고쳐지며 선택이 맨 위로 튀어, 두 번 누르면 맨 위 결과가 열렸다.
param([string]$Exe, [int]$Rounds = 5, [string]$ShotDir = 'shots')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class FM {
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, int dx, int dy, uint d, IntPtr e);
  public static void Down() { mouse_event(0x2, 0, 0, 0, IntPtr.Zero); }
  public static void Up() { mouse_event(0x4, 0, 0, 0, IntPtr.Zero); }
}
"@
$data = Join-Path $env:LOCALAPPDATA 'TaeTools'
$trace = Join-Path $data 'trace.log'
New-Item -ItemType Directory -Force $data | Out-Null
$env:TAETOOLS_TRACE = '1'; $env:TAETOOLS_TRACE_NOOPEN = '1'
$drop = Join-Path $env:USERPROFILE 'Documents\드론 교육'
New-Item -ItemType Directory -Force $drop | Out-Null

$script:pass = 0; $script:fail = 0; $script:fails = @(); $script:mark = 0
function Lines { if (Test-Path $trace) { @(Get-Content $trace -Encoding UTF8) } else { @() } }
function Mark { $script:mark = (Lines).Count }
function WaitFor([string]$re, [int]$ms = 4000) {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.ElapsedMilliseconds -lt $ms) {
    $all = @(Lines)
    if ($all.Count -gt $script:mark) { $hit = @($all[$script:mark..($all.Count - 1)] | Where-Object { $_ -match $re }); if ($hit.Count) { return $hit[-1] } }
    Start-Sleep -Milliseconds 60
  }
  return $null
}
function Check([string]$name, [bool]$ok, [string]$why = '') {
  if ($ok) { $script:pass++ } else { $script:fail++; $script:fails += "FAIL $name $why" }
}
function Rows([string]$line) {
  $rows = @()
  foreach ($m in [regex]::Matches($line, ' r(\d)=(-?\d+),(-?\d+),(.*?)(?= r\d=|$)')) { $rows += , @([int]$m.Groups[2].Value, [int]$m.Groups[3].Value, $m.Groups[4].Value) }
  return , $rows
}
function Click([int]$x, [int]$y) { [FM]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -Milliseconds 60; [FM]::Down(); Start-Sleep -Milliseconds 50; [FM]::Up() }
function DblClick([int]$x, [int]$y) { [FM]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -Milliseconds 60; [FM]::Down(); Start-Sleep -Milliseconds 40; [FM]::Up(); Start-Sleep -Milliseconds 90; [FM]::Down(); Start-Sleep -Milliseconds 40; [FM]::Up() }
$n = 0
function Churn([int]$count) { for ($i = 0; $i -lt $count; $i++) { $script:n++; "x" | Set-Content (Join-Path $drop "새 드론 메모 $($script:n).txt"); Start-Sleep -Milliseconds 250 } }

Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep -Milliseconds 600
Remove-Item $trace -ErrorAction SilentlyContinue
Start-Process $Exe -ArgumentList @('--demo', '--search', '드론')
$script:mark = 0
$first = WaitFor 'search n=([6-9]|\d\d)' 30000
Check 'search ready' ([bool]$first)
if (-not $first) { "trace: " + ((Lines | Select-Object -Last 5) -join ' | ') }
else {
  Start-Sleep 3
  $wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
  for ($round = 1; $round -le $Rounds; $round++) {
    $last = @(Lines | Where-Object { $_ -match 'search n=' })[-1]
    $rows = Rows $last
    if ($rows.Count -lt 4) { Check "rows r$round" $false "rows=$($rows.Count)"; break }
    $pick = [Math]::Min($rows.Count - 1, 1 + ($round % 3))   # 화면에 보이는 2 · 3 · 4번째 줄
    $want = $rows[$pick][2]
    # A) 한 번 눌러 고른 뒤 마우스를 치우고 파일이 바뀜 → 목록이 새로 고쳐져도 고른 파일 유지
    Click $rows[$pick][0] $rows[$pick][1]
    Start-Sleep -Milliseconds 300
    [FM]::SetCursorPos($wa.Left + 3, $wa.Bottom - 3) | Out-Null
    Start-Sleep -Milliseconds 3200            # 만진 뒤 3초가 지나야 자동 새로 고침
    Mark; Churn 3
    $kept = WaitFor 'search n=\d+ keep=True' 6000
    Check "auto refresh happened r$round" ([bool]$kept)
    if ($kept) {
      $sel = [regex]::Match($kept, 'sel=(.*?) r0=').Groups[1].Value
      Check "selection kept r$round" ($sel -eq $want) "want=$want got=$sel"
      $rows2 = Rows $kept
      $hit = @($rows2 | Where-Object { $_[2] -eq $want })
      if ($hit.Count) {
        Mark; DblClick $hit[0][0] $hit[0][1]
        $o = WaitFor 'fileopen ' 3000
        Check "dblclick opens kept file r$round" ($o -and $o.EndsWith($want)) "want=$want got=$o"
      }
    }
    Start-Sleep -Milliseconds 800
    # B) 마우스를 목록 위에 둔 채 파일이 계속 바뀜 → 그 사이 두 번 누른 줄이 그대로 열림(맨 위로 새지 않음)
    $last = @(Lines | Where-Object { $_ -match 'search n=' })[-1]
    $rows = Rows $last
    $pick = [Math]::Min($rows.Count - 1, 1 + ($round % 3))
    $want = $rows[$pick][2]
    [FM]::SetCursorPos($rows[$pick][0], $rows[$pick][1]) | Out-Null
    Mark
    $job = Start-Job -ScriptBlock { param($d, $k) for ($i = 0; $i -lt 6; $i++) { "x" | Set-Content (Join-Path $d "새 드론 메모 B$k-$i.txt"); Start-Sleep -Milliseconds 200 } } -ArgumentList $drop, $round
    Start-Sleep -Milliseconds 700
    DblClick $rows[$pick][0] $rows[$pick][1]
    $o = WaitFor 'fileopen ' 3000
    Check "dblclick while files change r$round" ($o -and $o.EndsWith($want)) "want=$want got=$o"
    $jumped = @(Lines | Select-Object -Skip $script:mark | Where-Object { $_ -match 'search n=\d+ keep=False' })
    Check "no jump to top r$round" ($jumped.Count -eq 0)
    Wait-Job $job | Out-Null; Remove-Job $job
    Start-Sleep -Milliseconds 600
  }
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  New-Item -ItemType Directory -Force $ShotDir | Out-Null
  $bmp.Save((Join-Path $ShotDir 'find-after.png')); $g.Dispose(); $bmp.Dispose()
}
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
Remove-Item (Join-Path $drop '새 드론 메모*') -ErrorAction SilentlyContinue
"FINDTEST pass=$($script:pass) fail=$($script:fail)"
$script:fails | Select-Object -First 30
"--- trace (search/open) ---"
Lines | Where-Object { $_ -match 'search n=|fileopen' } | Select-Object -Last 40 | ForEach-Object { $_.Substring(0, [Math]::Min(300, $_.Length)) }
if ($script:fail -gt 0) { exit 1 }
