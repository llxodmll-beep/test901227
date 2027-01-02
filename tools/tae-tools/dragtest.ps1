# 업무 달력 주간 보기 끌기 시험(3.23) — 실제 마우스로
#  1) 빈 시간 칸을 그어 새 일정  2) 일정 아래 끝을 끌어 길이 바꾸기  3) 종일 → 시간 칸  4) 시간 → 종일 줄  5) 메모 줄을 달력으로 끌어 넣기
param([string]$Exe, [string]$ShotDir = 'shots')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class DM {
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, int dx, int dy, uint d, IntPtr e);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string t);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  public static void Down() { mouse_event(0x2, 0, 0, 0, IntPtr.Zero); }
  public static void Up() { mouse_event(0x4, 0, 0, 0, IntPtr.Zero); }
  public static void RDown() { mouse_event(0x8, 0, 0, 0, IntPtr.Zero); }
  public static void RUp() { mouse_event(0x10, 0, 0, 0, IntPtr.Zero); }
}
"@
$trace = Join-Path $env:TEMP 'taeplan-demo-trace.log'
Remove-Item $trace -ErrorAction SilentlyContinue
$script:pass = 0; $script:fail = 0; $script:mark = 0
$env:TAEPLAN_NOBRIEF = '1'   # 3.25: 아침 알림 창이 D-day 칸을 가렸다
function Lines { if (Test-Path $trace) { @(Get-Content $trace -Encoding UTF8) } else { @() } }
function Mark { $script:mark = (Lines).Count }
function WaitFor([string]$re, [int]$ms = 5000) {
  $sw = [Diagnostics.Stopwatch]::StartNew()
  while ($sw.ElapsedMilliseconds -lt $ms) {
    $all = @(Lines)
    if ($all.Count -gt $script:mark) { $hit = @($all[$script:mark..($all.Count - 1)] | Where-Object { $_ -match $re }); if ($hit.Count) { return $hit[-1] } }
    Start-Sleep -Milliseconds 80
  }
  return $null
}
function Last([string]$re) { $h = @(Lines | Where-Object { $_ -match $re }); if ($h.Count) { $h[-1] } else { $null } }
function Check([bool]$ok, [string]$what) { if ($ok) { " PASS $what"; $script:pass++ } else { " FAIL $what"; $script:fail++ } }
function Shot($name) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  New-Item -ItemType Directory -Force $ShotDir | Out-Null
  $bmp.Save("$ShotDir\$name.png"); $g.Dispose(); $bmp.Dispose()
}
# 누른 채 천천히 옮기기(끌기). $shot 이 있으면 놓기 직전에 찍는다
function Drag([int]$x1, [int]$y1, [int]$x2, [int]$y2, [string]$shot = '') {
  [void][DM]::SetCursorPos($x1, $y1); Start-Sleep -Milliseconds 250
  [DM]::Down(); Start-Sleep -Milliseconds 150
  $n = 14
  for ($i = 1; $i -le $n; $i++) { [void][DM]::SetCursorPos([int]($x1 + ($x2 - $x1) * $i / $n), [int]($y1 + ($y2 - $y1) * $i / $n)); Start-Sleep -Milliseconds 45 }
  Start-Sleep -Milliseconds 400
  if ($shot) { Shot $shot }
  [DM]::Up(); Start-Sleep -Milliseconds 700
}

Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
Start-Process $Exe -ArgumentList @('--demo', '--week')
$null = WaitFor 'memogeo' 20000
Start-Sleep 1
$h = [DM]::FindWindow([NullString]::Value, '태데스크 · 업무 달력')
Check ($h -ne [IntPtr]::Zero) 'calendar window found'
[DM]::SetForegroundWindow($h) | Out-Null; Start-Sleep 1

function Geo {
  $g = Last '^\d+ weekgeo '
  if (-not $g) { return $null }
  $o = @{}
  foreach ($k in 'ox', 'oy', 'gridtop', 'adtop', 'h0') { $o[$k] = [int]([regex]::Match($g, " $k=(-?\d+)").Groups[1].Value) }
  $o.hourh = [double]::Parse([regex]::Match($g, ' hourh=([\d.]+)').Groups[1].Value, [Globalization.CultureInfo]::InvariantCulture)
  $o.ws = [datetime]::ParseExact([regex]::Match($g, ' ws=(\S+)').Groups[1].Value, 'yyyy-MM-dd', $null)
  $o.cols = @([regex]::Match($g, ' cols=(\S+)').Groups[1].Value -split ';' | ForEach-Object { [int]$_ })
  $o.hits = @{}
  foreach ($m in [regex]::Matches($g, '\| hit=([^,]+),(\d),(-?\d+),(-?\d+),(\d+),(\d+)')) { $o.hits[$m.Groups[1].Value] = @([int]$m.Groups[2].Value, [int]$m.Groups[3].Value, [int]$m.Groups[4].Value, [int]$m.Groups[5].Value, [int]$m.Groups[6].Value) }
  return $o
}
$G = Geo
Check ($null -ne $G) 'week geometry traced'
if (-not $G) { return }
function X([int]$c) { $G.ox + [int](($G.cols[$c] + $G.cols[$c + 1]) / 2) }
function Y([double]$hour) { $G.oy + [int]($G.gridtop + ($hour - $G.h0) * $G.hourh) }
function Day([int]$c) { $G.ws.AddDays($c).ToString('yyyy-MM-dd') }
function HitOf([string]$title) { $G.hits[$title.Replace(' ', '_')] }
"week starts $($G.ws.ToString('yyyy-MM-dd')) h0=$($G.h0) hourh=$($G.hourh) hits=$($G.hits.Keys -join ', ')"

# 3.26: 시간 일정이 없는 칸을 고른다(오늘이 토요일이면 「오늘」 예시 일정이 토요일 칸에 놓여 빈 칸이 아니게 된다)
function FreeCol {
  foreach ($c in 6, 0, 5, 4, 3, 2, 1) {
    $busy = $false
    foreach ($h in $G.hits.Values) { if ($h[0] -eq 0 -and $h[1] + 2 -ge $G.cols[$c] -and $h[1] + 2 -lt $G.cols[$c + 1]) { $busy = $true } }
    if (-not $busy) { return $c }
  }
  return 6
}
$FC = FreeCol
"  free column $FC ($(Day $FC))"
# 1) 빈 칸 10:00 ~ 12:00 를 그어 새 일정
Mark
Drag (X $FC) ((Y 10) + 4) (X $FC) ((Y 11.5) + 4) 'drag-1-create'
$l = WaitFor '^\d+ range '
Check ($l -match ("range " + (Day $FC) + " 10:00 12:00")) "drag empty slot 10~12 opens new event (got «$l»)"
Start-Sleep 1; Shot 'drag-1b-form'
if ($l) { [System.Windows.Forms.SendKeys]::SendWait('{ESC}'); Start-Sleep 1 }   # 새 일정 창이 없으면 Esc 가 달력을 닫는다

# 2) 「XVR 퍼실리테이터 교육」(9~12시) 아래 끝을 끌어 13시까지
$G = Geo; $x = HitOf 'XVR 퍼실리테이터 교육'
Check ($null -ne $x) 'XVR event drawn'
if ($x) {
  $c = 0; for ($i = 0; $i -lt 7; $i++) { if ($x[1] -ge $G.cols[$i] -and $x[1] -lt $G.cols[$i + 1]) { $c = $i } }
  Mark
  Drag ($G.ox + $x[1] + [int]($x[3] / 2)) ($G.oy + $x[2] + $x[4] - 3) ($G.ox + $x[1] + [int]($x[3] / 2)) ((Y 13) + 2) 'drag-2-resize'
  $l = WaitFor '^\d+ retime '
  Check ($l -match ("retime XVR 퍼실리테이터 교육 " + (Day $c) + " 09:00 13:00")) "drag bottom edge 12 → 13 (got «$l»)"
}

# 3) 종일 「2027 운영계획(안) 학교장 보고」를 같은 날 15시 칸으로
Start-Sleep 1; $G = Geo; $a = HitOf '2027 운영계획(안) 학교장 보고'
Check ($null -ne $a -and $a[0] -eq 1) 'all-day report drawn'
if ($a) {
  $c = 0; for ($i = 0; $i -lt 7; $i++) { if ($a[1] + 8 -ge $G.cols[$i] -and $a[1] + 8 -lt $G.cols[$i + 1]) { $c = $i } }
  Mark
  Drag ($G.ox + $a[1] + 20) ($G.oy + $a[2] + [int]($a[4] / 2)) (X $c) ((Y 15) + 3) 'drag-3-to-time'
  $l = WaitFor '^\d+ retime '
  Check ($l -match ("retime 2027 운영계획\(안\) 학교장 보고 " + (Day $c) + " 15:00 16:00")) "all-day → 15:00 timed (got «$l»)"
}

# 4) 「드론 TF 회의」(14시)를 종일 줄로
Start-Sleep 1; $G = Geo; $t = HitOf '드론 TF 회의'
Check ($null -ne $t -and $t[0] -eq 0) 'timed TF meeting drawn'
if ($t) {
  $c = 0; for ($i = 0; $i -lt 7; $i++) { if ($t[1] -ge $G.cols[$i] -and $t[1] -lt $G.cols[$i + 1]) { $c = $i } }
  Mark
  Drag ($G.ox + $t[1] + 20) ($G.oy + $t[2] + 8) ($G.ox + $t[1] + 20) ($G.oy + $G.adtop + 8) 'drag-4-to-allday'
  $l = WaitFor '^\d+ retime '
  Check ($l -match ("retime 드론 TF 회의 all " + (Day $c))) "timed → all-day row (got «$l»)"
}

# 5) 메모 둘째 줄을 잡아 토요일 15시 칸으로
$mg = Last '^\d+ memogeo line=1'
Check ($null -ne $mg -and $mg -match 'text=☐_드론_교육장') "memo line 2 found (got «$mg»)"
if ($mg) {
  $mx = [int]([regex]::Match($mg, ' x=(-?\d+)').Groups[1].Value); $my = [int]([regex]::Match($mg, ' y=(-?\d+)').Groups[1].Value); $mh = [int]([regex]::Match($mg, ' h=(\d+)').Groups[1].Value)
  $G = Geo
  Mark
  Drag ($mx + 80) ($my + [int]($mh / 2)) (X $FC) ((Y 15) + 3) 'drag-5-memo'
  $l = WaitFor '^\d+ drop '
  Check ($l -match ("drop 드론 교육장 후보지 공문 회신 확인 \| " + (Day $FC) + " 15:00 16:00")) "memo line → Sat 15:00 (got «$l»)"
  Start-Sleep 1; Shot 'drag-5b-after'
  # 6) 종일 줄에 놓으면 하루 종일
  Mark
  Drag ($mx + 80) ($my + [int]($mh / 2)) (X 5) ($G.oy + $G.adtop + 10) 'drag-6-memo-allday'
  $l = WaitFor '^\d+ drop '
  Check ($l -match ("\| all " + (Day 5))) "memo line → all-day row (got «$l»)"
  $memo = try { (Get-Content (Join-Path $env:TEMP 'taeplan-demo-memo.json') -Raw -Encoding utf8 | ConvertFrom-Json).text } catch { '' }
  Check ($memo -like '*☐ 드론 교육장 후보지*') 'memo text unchanged after drag'
}
Start-Sleep 1; Shot 'drag-7-final'

# ── 3.25 D-day 고정 ─────────────────────────────
function RClick([int]$x, [int]$y) { [void][DM]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 200; [DM]::RDown(); Start-Sleep -Milliseconds 60; [DM]::RUp(); Start-Sleep -Milliseconds 700 }
function LClick([int]$x, [int]$y) { [void][DM]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 200; [DM]::Down(); Start-Sleep -Milliseconds 60; [DM]::Up(); Start-Sleep -Milliseconds 700 }
function PinMenu { [System.Windows.Forms.SendKeys]::SendWait('{DOWN}{DOWN}{DOWN}{DOWN}{DOWN}{ENTER}'); Start-Sleep 1 }
$G = Geo
$x = HitOf 'XVR 퍼실리테이터 교육'; $a = HitOf '주간 업무회의'
Check ($null -ne $x -and $null -ne $a) 'pin: two events found'
if ($x -and $a) {
  Mark; RClick ($G.ox + $x[1] + 20) ($G.oy + $x[2] + 20); Shot 'pin-0-menu'; PinMenu
  $l = WaitFor '^\d+ pin on XVR 퍼실리테이터 교육 n=1'
  Check ($null -ne $l) "pin: right-click → D-day 칸에 고정 (got «$l»)"
  Mark; RClick ($G.ox + $a[1] + 10) ($G.oy + $a[2] + 8); PinMenu
  $l = WaitFor '^\d+ pin on 주간 업무회의 n=2'
  Check ($null -ne $l) "pin: second event pinned (got «$l»)"
  $pg = WaitFor '^\d+ pingeo .*XVR' 4000
  if (-not $pg) { $pg = Last '^\d+ pingeo ' }
  $ok = $true
  foreach ($t in 'XVR_퍼실리테이터_교육', '주간_업무회의') {
    $v = @(([regex]::Match($pg, "$t=(\S+)").Groups[1].Value -split ','))
    if ($v.Count -lt 6) { $ok = $false; continue }
    $n = ([datetime]::ParseExact($v[5], 'yyyy-MM-dd', $null) - (Get-Date).Date).Days
    $want = if ($n -eq 0) { 'D-day' } elseif ($n -gt 0) { "D-$n" } else { "D+$(-$n)" }
    if ($v[4] -ne $want) { $ok = $false }
  }
  Check $ok "pin: side shows the right D-n / D+n for both (got «$pg»)"
  Shot 'pin-1-side'
  # 줄 누르기 → 그 날로
  $v = @(([regex]::Match($pg, 'XVR_퍼실리테이터_교육=(\S+)').Groups[1].Value -split ','))
  Mark; LClick ([int]$v[0]) ([int]$v[1])
  $l = WaitFor ('^\d+ pin go ' + $v[5]) 4000
  Check ($null -ne $l) "pin: click row → goes to that day (got «$l»)"
  # 다시 오른쪽 단추 → 「D-day 칸에서 빼기」
  $G = Geo; $x = HitOf 'XVR 퍼실리테이터 교육'
  Mark; RClick ($G.ox + $x[1] + 20) ($G.oy + $x[2] + 20); PinMenu
  $l = WaitFor '^\d+ pin off XVR 퍼실리테이터 교육 n=1'
  Check ($null -ne $l) "pin: right-click again → 빼기 (got «$l»)"
  # × 로 풀기
  Start-Sleep 1; $pg = Last '^\d+ pingeo '
  $v = @(([regex]::Match($pg, '주간_업무회의=(\S+)').Groups[1].Value -split ','))
  if ($v.Count -ge 4) { Mark; LClick ([int]$v[2]) ([int]$v[3]) }
  $l = WaitFor '^\d+ pin x 주간 업무회의 n=0'
  Check ($null -ne $l) "pin: × removes it (got «$l»)"
  Shot 'pin-2-empty'
}

# ── 3.24 음력 반복 ─────────────────────────────
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
# 1) 한 줄 입력: 매년 음력 8월 15일
Mark
Start-Process $Exe -ArgumentList @('--demo', '--quick', '"매년 음력 8월 15일 큰집 제사 #개인"')
Start-Sleep 12
$h = [DM]::FindWindow([NullString]::Value, '태데스크 · 업무 달력')
[DM]::SetForegroundWindow($h) | Out-Null; Start-Sleep 1
Shot 'lunar-1-hint'
$q = Last '^\d+ quickgeo '
if ($q) { $v = @((($q -split ' ')[-1]) -split ','); LClick ([int]$v[0]) ([int]$v[1]); [System.Windows.Forms.SendKeys]::SendWait('{END}') }
Start-Sleep -Milliseconds 500
[System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
$l = WaitFor '^\d+ lunar 큰집 제사 ' 8000
$ds = if ($l) { @(($l -split ' ')[-1] -split ',') } else { @() }
Check ($ds.Count -eq 10) "quick: 10 yearly events (got «$l»)"
Check ($ds.Count -gt 1 -and $ds[0] -eq '2027-09-15' -and $ds[1] -eq '2028-10-03') "quick: first = 2027 추석 9/15, next = 2028-10-03 (got «$($ds -join ',')»)"
$l = WaitFor '^\d+ day 2027-09-15 .*큰집 제사' 8000
Start-Sleep 1
$last = Last '^\d+ day '
Check ($null -ne $l -and $last -match '큰집 제사') "quick: calendar moves to 9/15 and shows it after refresh (last «$last»)"
Shot 'lunar-2-added'
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
# 2) 새 일정 창: 반복 → 「매년 음력 같은 날」
Mark
Start-Process $Exe -ArgumentList @('--demo', '--edit')
$g = WaitFor '^\d+ formgeo ' 20000
Check ($null -ne $g) "event form opened (got «$g»)"
if ($g) {
  $v = @(([regex]::Match($g, 'repeat=(\S+)').Groups[1].Value -split ',') | ForEach-Object { [int]$_ })
  [void][DM]::SetCursorPos($v[0] + [int]($v[2] / 2), $v[1] + [int]($v[3] / 2)); Start-Sleep -Milliseconds 200
  [DM]::Down(); Start-Sleep -Milliseconds 60; [DM]::Up(); Start-Sleep -Milliseconds 600
  [System.Windows.Forms.SendKeys]::SendWait('{DOWN}{DOWN}{DOWN}{ENTER}'); Start-Sleep 1
  $l = WaitFor '^\d+ lunarhint 3 ' 4000
  Check ($l -match 'lunarhint 3 음력 \d+월 \d+일 · \d{4}~\d{4}년 10건') "form: lunar repeat hint (got «$l»)"
  Shot 'lunar-3-form'
  [System.Windows.Forms.SendKeys]::SendWait('{ESC}'); Start-Sleep 1
}
# ── 3.26 업무 꾸러미 ─────────────────────────────
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
Mark
Start-Process $Exe -ArgumentList @('--demo', '--kit')
$kg = WaitFor '^\d+ kitgeo ' 15000
Check ($null -ne $kg) "kit: window opened (got «$kg»)"
if (-not $kg) { "  kit trace: " + ((Lines | Select-Object -Last 6) -join ' / '); "  procs: " + ((Get-Process Tae* -ErrorAction SilentlyContinue | ForEach-Object { $_.ProcessName + ':' + $_.Id }) -join ' '); Shot 'kit-0-fail' }
$kp = Last '^\d+ kitplan '
Check ($kp -match 'kitplan 교육과정_운영 2027-03-02 2027-01-28 2027-02-04 2027-02-18 2027-02-24 2027-03-02 2027-03-09$') "kit: 3/2 기준 날짜 = 1/28 · 2/4 · 2/18 · 2/24 · 3/2 · 3/9 (got «$kp»)"
if ($kg) {
  $pv = @(([regex]::Match($kg, 'prefix=(\S+)').Groups[1].Value -split ','))
  $gv = @(([regex]::Match($kg, 'go=(\S+)').Groups[1].Value -split ','))
  LClick ([int]$pv[0]) ([int]$pv[1]); [System.Windows.Forms.SendKeys]::SendWait('D3'); Start-Sleep 1
  Shot 'kit-1-plan'
  Mark; LClick ([int]$gv[0]) ([int]$gv[1])
  $l = WaitFor '^\d+ kit 교육과정_운영 ' 8000
  Check ($l -match 'kit 교육과정_운영 2027-01-28,2027-02-04,2027-02-18,2027-02-24,2027-03-02,2027-03-09') "kit: [달력에 넣기] → 6건 저장 (got «$l»)"
  $d = WaitFor '^\d+ day 2027-01-28 .*D3 교육 운영계획' 8000
  Check ($null -ne $d) "kit: calendar goes to first day and shows 「D3 교육 운영계획(안) 결재」 (got «$d»)"
  Start-Sleep 1; Shot 'kit-2-added'
}
"DRAGTEST pass=$($script:pass) fail=$($script:fail)"
"--- trace ---"; Lines | Where-Object { $_ -notmatch 'weekgeo' }
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
