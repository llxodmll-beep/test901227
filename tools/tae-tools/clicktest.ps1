# 로고 단추 클릭 시험 — 화면 네 모서리 · 가장자리 × 단추 크기 3가지에서 마우스를 실제로 눌러 본다.
# 프로그램이 남기는 기록(TAETOOLS_TRACE=1 → trace.log)으로 눌림이 제대로 잡혔는지 확인한다.
param([string]$Exe, [int]$Rounds = 3, [string]$ShotDir = 'shots', [string[]]$Sizes = @('small', 'normal', 'large'), [string[]]$Only = @())
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class M {
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X, Y; }
  [DllImport("user32.dll")] public static extern IntPtr WindowFromPoint(PT p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern int GetClassName(IntPtr h, System.Text.StringBuilder s, int n);
  public static string At(int x, int y) { var p = new PT { X = x, Y = y }; var h = WindowFromPoint(p); uint pid; GetWindowThreadProcessId(h, out pid); var sb = new System.Text.StringBuilder(256); GetClassName(h, sb, 256); return h + " pid=" + pid + " class=" + sb; }
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, int dx, int dy, uint d, IntPtr e);
  // 실제 마우스처럼 입력으로 움직이기(절대 좌표 0~65535)
  [DllImport("user32.dll")] public static extern int GetSystemMetrics(int i);
  public static void MoveTo(int x, int y) {
    int w = GetSystemMetrics(0), h = GetSystemMetrics(1);
    mouse_event(0x8001, (int)Math.Round(x * 65535.0 / (w - 1)), (int)Math.Round(y * 65535.0 / (h - 1)), 0, IntPtr.Zero);
  }
  public static void Down() { mouse_event(0x2, 0, 0, 0, IntPtr.Zero); }
  public static void Up() { mouse_event(0x4, 0, 0, 0, IntPtr.Zero); }
}
"@
$data = Join-Path $env:LOCALAPPDATA 'TaeTools'
$trace = Join-Path $data 'trace.log'
$ini = Join-Path $data 'settings.ini'
$planIni = Join-Path $env:LOCALAPPDATA 'TaePlan\settings.ini'
New-Item -ItemType Directory -Force $data, (Split-Path $planIni) | Out-Null
'alarm=0' | Set-Content $planIni     # 시험 중 알림 창이 끼어들지 않게
$env:TAETOOLS_TRACE = '1'; $env:TAETOOLS_TRACE_NOOPEN = '1'

$script:mark = 0
$script:pass = 0; $script:fail = 0; $script:fails = @()
function Lines { if (Test-Path $trace) { @(Get-Content $trace) } else { @() } }
function Mark { $script:mark = (Lines).Count }
function WaitFor([string]$re, [int]$ms = 2500) {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.ElapsedMilliseconds -lt $ms) {
    $l = @(Lines)
    for ($i = $script:mark; $i -lt $l.Count; $i++) { if ($l[$i] -match $re) { return $l[$i] } }
    Start-Sleep -Milliseconds 40
  }
  return $null
}
function Check([string]$name, [bool]$ok) {
  if ($ok) { $script:pass++ } else {
    $script:fail++; $script:fails += "$($script:ctx) :: $name"; Write-Host "FAIL $($script:ctx) :: $name"
    Write-Host ("   under cursor before down: " + $script:lastAt + " | taetools pid=" + ((Get-Process TaeTools -ErrorAction SilentlyContinue).Id -join ','))
    $all = @(Lines); Write-Host ("   trace: " + (@($all[[Math]::Max(0, $script:mark - 2)..($all.Count - 1)]) -join ' | '))
  }
}
function Click([int]$x, [int]$y) { [M]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -Milliseconds 60; $script:lastAt = "($x,$y) " + [M]::At($x, $y); [M]::Down(); Start-Sleep -Milliseconds 70; [M]::Up() }
function Jitter([int]$x, [int]$y) { [M]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -Milliseconds 60; [M]::Down(); Start-Sleep -Milliseconds 40; [M]::SetCursorPos($x + 5, $y + 4) | Out-Null; Start-Sleep -Milliseconds 40; [M]::SetCursorPos($x + 6, $y - 3) | Out-Null; Start-Sleep -Milliseconds 40; [M]::Up() }
function DblClick([int]$x, [int]$y) { [M]::SetCursorPos($x, $y) | Out-Null; Start-Sleep -Milliseconds 60; [M]::Down(); Start-Sleep -Milliseconds 40; [M]::Up(); Start-Sleep -Milliseconds 90; [M]::Down(); Start-Sleep -Milliseconds 40; [M]::Up() }
function Drag([int]$x, [int]$y, [int]$tx, [int]$ty) {
  [M]::MoveTo($x, $y); Start-Sleep -Milliseconds 80; [M]::Down(); Start-Sleep -Milliseconds 60
  for ($k = 1; $k -le 12; $k++) { [M]::MoveTo([int]($x + ($tx - $x) * $k / 12), [int]($y + ($ty - $y) * $k / 12)); Start-Sleep -Milliseconds 25 }
  Start-Sleep -Milliseconds 60; [M]::Up()
}
function P([string]$s) { $a = $s.Split(','); return @([int]$a[0], [int]$a[1], [int]$a[2]) }
function Layout {
  $l = WaitFor '^-?\d+ layout ' 2500
  if (-not $l) { return $null }
  $h = @{}
  foreach ($m in [regex]::Matches($l, '(\w+)=([\-\d,]+)')) { $h[$m.Groups[1].Value] = $m.Groups[2].Value }
  return $h
}
function Shot($name) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  New-Item -ItemType Directory -Force $ShotDir | Out-Null
  $bmp.Save((Join-Path $ShotDir "$name.png")); $g.Dispose(); $bmp.Dispose()
}
function Expand($mx, $my) { Mark; Click $mx $my; $e = WaitFor '^-?\d+ expand' ; $lay = Layout; WaitFor 'anim done t=1' 2000 | Out-Null; return @($e, $lay) }
function Collapsed { WaitFor 'anim done t=0' 2000 | Out-Null; Start-Sleep -Milliseconds 60 }

$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
"working area: $wa"
$spots = [ordered]@{
  'TL' = @(($wa.Left - 20), ($wa.Top - 20));
  'TR' = @(($wa.Right - 10), ($wa.Top - 20));
  'BL' = @(($wa.Left - 20), ($wa.Bottom - 10));
  'BR' = @(($wa.Right - 10), ($wa.Bottom - 10));
  'R-mid' = @(($wa.Right - 10), ($wa.Top + $wa.Height / 2));
  'L-mid' = @(($wa.Left - 10), ($wa.Top + $wa.Height / 2));
  'T-mid' = @(($wa.Left + $wa.Width / 2), ($wa.Top - 10));
  'B-mid' = @(($wa.Left + $wa.Width / 2), ($wa.Bottom - 10));
  'center' = @(($wa.Left + $wa.Width / 2 - 170), ($wa.Top + $wa.Height / 2 - 150));
  'q1' = @(($wa.Left + $wa.Width / 4), ($wa.Top + $wa.Height / 4));
  'q4' = @(($wa.Left + $wa.Width * 3 / 4), ($wa.Top + $wa.Height * 3 / 4));
}
$totalClicks = 0
foreach ($size in $Sizes) {
  foreach ($spot in $spots.Keys) {
    if ($Only.Count -and -not ($Only -contains $spot)) { continue }
    # 앞 판을 끄고 완전히 사라질 때까지 기다린다(끝나는 중인 프로그램이 실행 표시를 쥐고 있으면 새로 켠 것이 바로 끝난다)
    Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
    for ($w = 0; $w -lt 50 -and @(Get-Process TaeTools -ErrorAction SilentlyContinue).Count; $w++) { Start-Sleep -Milliseconds 100 }
    Start-Sleep -Milliseconds 400
    Remove-Item $trace -ErrorAction SilentlyContinue
    "size=$size", "x=$($spots[$spot][0])", "y=$($spots[$spot][1])" | Set-Content $ini
    $script:mark = 0
    Start-Process $Exe -ArgumentList '--demo'
    $ready = WaitFor '^-?\d+ ready main=' 15000
    $script:ctx = "$size/$spot"
    Check 'ready' ([bool]$ready)
    if (-not $ready) { "trace: " + ((Lines | Select-Object -Last 5) -join ' | '); "procs: " + (@(Get-Process TaeTools -ErrorAction SilentlyContinue).Count); continue }
    $m = P ([regex]::Match($ready, 'main=([\-\d,]+)').Groups[1].Value)
    $mx = $m[0]; $my = $m[1]; $r = [int]($m[2] / 2)
    Check 'inside screen' ($mx - $r -ge $wa.Left -and $mx + $r -le $wa.Right -and $my - $r -ge $wa.Top -and $my + $r -le $wa.Bottom)
    Start-Sleep -Milliseconds 400
    for ($round = 1; $round -le $Rounds; $round++) {
      $script:ctx = "$size/$spot/r$round"
      # 1) 가운데 누르기 → 펼침 → 파일 찾기 단추
      $res = Expand $mx $my; $totalClicks++
      Check 'center click expands' ([bool]$res[0])
      $lay = $res[1]
      if (-not $lay) { Check 'layout' $false; continue }
      $sat = @{}; $lab = @{}; $gap = @{}
      $nSat = @(1..4 | Where-Object { $lay["sat$_"] }).Count     # 예전 판(단추 3개)도 같은 시험으로
      for ($k = 1; $k -le $nSat; $k++) { $sat[$k] = P $lay["sat$k"]; $lab[$k] = P $lay["lab$k"]; $gap[$k] = P $lay["gap$k"] }
      $s1 = $sat[1]; $s2 = $sat[2]; $g1 = $gap[1]; $g2 = $gap[2]
      for ($k = 1; $k -le $nSat; $k++) {
        $q = $sat[$k]; $h = [int]($q[2] / 2)
        Check "sat$k fully on screen" ($q[0] - $h -ge $wa.Left -and $q[0] + $h -le $wa.Right -and $q[1] - $h -ge $wa.Top -and $q[1] + $h -le $wa.Bottom)
        Check "sat$k clear of logo" ([Math]::Sqrt([Math]::Pow($q[0] - $mx, 2) + [Math]::Pow($q[1] - $my, 2)) -ge $r + $h)
        for ($j = $k + 1; $j -le $nSat; $j++) { $o = $sat[$j]; Check "sat$k/sat$j no overlap" ([Math]::Sqrt([Math]::Pow($q[0] - $o[0], 2) + [Math]::Pow($q[1] - $o[1], 2)) -ge $h + [int]($o[2] / 2)) }
      }
      if ($round -eq 1 -and $size -ne 'normal') { Shot "click-$size-$spot" }
      $names = @{1 = 'find'; 2 = 'cal'; 3 = 'send'; 4 = 'law' }
      Mark; Click $s1[0] $s1[1]; $totalClicks++; Check 'satellite find' ([bool](WaitFor 'open find')); Collapsed
      # 2) 둥근 가장자리(대각선 4곳, 반지름 85%) 누르기 → 펼침 → 업무 달력 이름표
      $kk = 1
      foreach ($ang in 45, 135, 225, 315) {
        $kk++
        $rad = $ang * [Math]::PI / 180
        $ex = [int]($mx + [Math]::Cos($rad) * $r * 0.85); $ey = [int]($my + [Math]::Sin($rad) * $r * 0.85)
        $res = Expand $ex $ey; $totalClicks++
        Check "edge click $ang" ([bool]$res[0])
        $ki = (($kk - 2) % $nSat) + 1
        $t = $lab[$ki]; Mark; Click $t[0] $t[1]; $totalClicks++; Check "sat edge-zone $($names[$ki]) after edge $ang" ([bool](WaitFor "open $($names[$ki])")); Collapsed
      }
      # 3) 흔들린 클릭(누른 채 5~6px 움직임) → 끌기가 아니라 펼침 → 단추와 이름표 사이 틈 누르기
      Mark; Jitter $mx $my; $totalClicks++
      Check 'jitter click expands (not drag)' ([bool](WaitFor '^-?\d+ expand'))
      Check 'jitter no drag' (-not [bool](WaitFor 'drag end' 300))
      WaitFor 'anim done t=1' 2000 | Out-Null
      Mark; Click $g1[0] $g1[1]; $totalClicks++; Check 'gap click opens find' ([bool](WaitFor 'open find')); Collapsed
      # 4) 더블클릭 → 펼친 채로 남아야 함
      Mark; DblClick $mx $my; $totalClicks += 2
      Check 'double click expands' ([bool](WaitFor '^-?\d+ expand'))
      Start-Sleep -Milliseconds 500
      $all = @(Lines); $after = @($all[$script:mark..($all.Count - 1)] | Where-Object { $_ -match ' (expand|collapse)$' })
      Check 'double click stays open' ($after.Count -ge 1 -and $after[-1] -match 'expand$')
      Mark; Click $g2[0] $g2[1]; $totalClicks++; Check 'gap click opens cal' ([bool](WaitFor 'open cal')); Collapsed
      # 4-2) 아주 빠른 더블클릭(쉬지 않고 눌렀다 떼기 두 번 — 프로그램이 첫 누름을 처리하기 전에 두 번째가 쌓이는 상황) → 펼친 채
      [M]::SetCursorPos($mx, $my) | Out-Null; Start-Sleep -Milliseconds 80
      Mark; [M]::Down(); [M]::Up(); [M]::Down(); [M]::Up(); $totalClicks += 2
      Start-Sleep -Milliseconds 700
      $all = @(Lines); $after = @($all[$script:mark..($all.Count - 1)] | Where-Object { $_ -match ' (expand|collapse)$' })
      Check 'burst double click stays open' ($after.Count -ge 1 -and $after[-1] -match 'expand$')
      Mark; Click $s1[0] $s1[1]; $totalClicks++; Check 'satellite find after burst double click' ([bool](WaitFor 'open find')); Collapsed
      # 5) 빠른 클릭(펼치자마자 0.12초 뒤 달력 단추)
      Mark; Click $mx $my; Start-Sleep -Milliseconds 120; Click $s2[0] $s2[1]; $totalClicks += 2
      Check 'fast satellite click' ([bool](WaitFor 'open cal')); Collapsed
      # 6) 펼친 뒤 로고 다시 누르기 → 접힘
      $res = Expand $mx $my; $totalClicks++
      Start-Sleep -Milliseconds 550   # 더블클릭 시간(0.5초)이 지난 뒤
      Mark; Click $mx $my; $totalClicks++; Check 'click main collapses' ([bool](WaitFor '^-?\d+ collapse')); Collapsed
      # 7) 끌어서 안쪽으로 → 다시 바깥 끝으로(화면 밖까지) → 화면 안 여백에 멈춰야 함
      $cx = [int]($wa.Left + $wa.Width / 2); $cy = [int]($wa.Top + $wa.Height / 2)
      Mark; Drag $mx $my $cx $cy; $totalClicks++
      $d1 = WaitFor 'drag end main=' 2500; Check 'drag to center' ([bool]$d1)
      if ($d1) {
        $c1 = P ([regex]::Match($d1, 'main=([\-\d,]+)').Groups[1].Value)
        Check 'drag moved' ([Math]::Abs($c1[0] - $cx) -le 3 -and [Math]::Abs($c1[1] - $cy) -le 3)
        $ox = if ($mx -gt $cx) { $wa.Right + 300 } else { $wa.Left - 300 }; $oy = if ($my -gt $cy) { $wa.Bottom + 300 } else { $wa.Top - 300 }
        Mark; Drag $c1[0] $c1[1] $ox $oy; $totalClicks++
        $d2 = WaitFor 'drag end main=' 2500; Check 'drag back to corner' ([bool]$d2)
        if ($d2) {
          $c2 = P ([regex]::Match($d2, 'main=([\-\d,]+)').Groups[1].Value)
          $mx = $c2[0]; $my = $c2[1]
          Check 'clamped inside with margin' ($mx - $r -ge $wa.Left + 4 -and $mx + $r -le $wa.Right - 4 -and $my - $r -ge $wa.Top + 4 -and $my + $r -le $wa.Bottom - 4)
        }
      }
      Start-Sleep -Milliseconds 300
      # 8) 끌고 난 자리에서 바로 누르기 → 펼침 → 달력
      $res = Expand $mx $my; $totalClicks++
      Check 'click after drag expands' ([bool]$res[0])
      if ($res[1]) { $q = P $res[1]["sat$(($round % 3) + 1)"]; $nm = $names[($round % 3) + 1]; Mark; Click $q[0] $q[1]; $totalClicks++; Check "satellite $nm after drag" ([bool](WaitFor "open $nm")); Collapsed }
      # 9) 펼친 뒤 다른 창이 포커스를 가져감(늦게 뜨는 브라우저 · 메모장 등) → 그래도 단추가 눌려야 함
      $k9 = (($round + 1) % 3) + 1
      $res = Expand $mx $my; $totalClicks++
      if ($res[1]) {
        $q = P $res[1]["sat$k9"]
        $np = Start-Process notepad -PassThru -ErrorAction SilentlyContinue
        Start-Sleep -Milliseconds 900
        Mark; Click $q[0] $q[1]; $totalClicks++
        Check "satellite $($names[$k9]) after focus stolen" ([bool](WaitFor "open $($names[$k9])"))
        if ($np) { Stop-Process -Id $np.Id -Force -ErrorAction SilentlyContinue }
        Collapsed
      }
      # 10) 펼친 뒤 바깥(화면 반대쪽 빈 곳)을 누르면 접힘
      $res = Expand $mx $my; $totalClicks++
      $fx = if ($mx -gt $wa.Left + $wa.Width / 2) { $wa.Left + 60 } else { $wa.Right - 60 }; $fy = if ($my -gt $wa.Top + $wa.Height / 2) { $wa.Top + 60 } else { $wa.Bottom - 60 }
      Mark; Click $fx $fy; $totalClicks++
      Check 'outside click collapses' ([bool](WaitFor '^-?\d+ collapse'))
      Collapsed
      # 11) 사람처럼: 로고 누르고 0.25~0.6초 뒤 마우스를 천천히 옮겨 네 단추를 차례로(매번 다시 펼침)
      for ($k = 1; $k -le $nSat; $k++) {
        Mark; Click $mx $my; $totalClicks++
        Start-Sleep -Milliseconds (180 + 90 * $k)
        $lay2 = Layout
        if (-not $lay2) { Check 'layout (human)' $false; continue }
        $q = P $lay2["sat$k"]
        for ($s = 1; $s -le 8; $s++) { [M]::MoveTo([int]($mx + ($q[0] - $mx) * $s / 8), [int]($my + ($q[1] - $my) * $s / 8)); Start-Sleep -Milliseconds 18 }
        Mark; [M]::Down(); Start-Sleep -Milliseconds 80; [M]::Up(); $totalClicks++
        Check "human-like $($names[$k])" ([bool](WaitFor "open $($names[$k])"))
        Collapsed
      }
    }
    $miss = @(Lines | Where-Object { $_ -match 'capture lost' }).Count
    if ($miss) { "note: capture lost x$miss in $size/$spot" }
  }
}
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
"CLICKTEST clicks=$totalClicks checks pass=$($script:pass) fail=$($script:fail)"
$script:fails | Select-Object -First 40
if ($script:fail -gt 0) { exit 1 }
