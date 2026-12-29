# 「껐다 켜도 늘 최신 판」 시험 — 실제 설치(체험판 아님)로, 사용자가 겪은 상황을 그대로 만들어 본다.
#  예전 판(3.7 · 또는 바로 앞 판)이 예전 자리에 깔려 있고, 자동 실행 · 시작 프로그램 바로가기가 받아 둔 예전 파일을 가리키는 상태에서
#  새 판을 열면 → 모두 새 판을 가리키는지, 켜면(재부팅 흉내) 새 판이 뜨는지, 예전 파일을 다시 열어도 새 판이 남는지,
#  예전 판이 먼저 켜져 있어도 새 판이 이어 받는지, 새 판 저절로 받기(확인값 맞음 · 틀림)가 되는지.
param([string]$New, [string]$Old)
$ErrorActionPreference = 'Continue'
$fails = 0
$newV = (Get-Item $New).VersionInfo.FileVersion; $oldV = (Get-Item $Old).VersionInfo.FileVersion
$guard = $oldV -ne '2.0.0.0'     # 3.8~ 은 더 새 판이 깔려 있으면 「예전 판입니다」 창을 띄우고 새 판을 연다
"LATESTTEST old=$oldV new=$newV"
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class LT {
  [DllImport("user32.dll")] public static extern bool IsWindow(IntPtr h);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr FindWindowEx(IntPtr p, IntPtr after, string c, string t);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string t);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, int m, IntPtr w, IntPtr l);
}
'@
# 「예전 판입니다」 안내 창의 [확인]을 누른다(사용자가 누르는 것과 같게)
function PressOk {
  $seen = $false
  for ($i = 0; $i -lt 60; $i++) {
    $w = [LT]::FindWindow('#32770', '태데스크')
    if ($w -eq [IntPtr]::Zero) { $w = [LT]::FindWindow('#32770', 'TAE 업무 도구') }  # 3.17 까지의 예전 판은 옛 이름으로 띄운다
    if ($w -ne [IntPtr]::Zero) { $seen = $true; Start-Sleep -Milliseconds 800; $b = [LT]::FindWindowEx($w, [IntPtr]::Zero, 'Button', [NullString]::Value); if ($b -ne [IntPtr]::Zero) { [LT]::PostMessage($b, 0x00F5, [IntPtr]::Zero, [IntPtr]::Zero) | Out-Null } else { [LT]::PostMessage($w, 0x0010, [IntPtr]::Zero, [IntPtr]::Zero) | Out-Null }; Start-Sleep -Milliseconds 700 }
    elseif ($seen) { return $true }
    else { Start-Sleep -Milliseconds 300 }
  }
  return $seen
}
function Check($ok, $what) { if ($ok) { "PASS $what" } else { "FAIL $what"; $script:fails++ } }
$data = Join-Path $env:LOCALAPPDATA 'TaeTools'
$app = Join-Path $data 'app\TaeTools.exe'
$legacy = Join-Path $data 'TaeTools.exe'
$runKey = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run'
$startup = [Environment]::GetFolderPath('Startup')
$desk = [Environment]::GetFolderPath('DesktopDirectory')
$sh = New-Object -ComObject WScript.Shell
function Lnk($path, $target) { $s = $sh.CreateShortcut($path); $s.TargetPath = $target; $s.Save() }
function LnkTarget($path) { $sh.CreateShortcut($path).TargetPath }
function KillAll { Get-Process | Where-Object { $_.ProcessName -like 'TaeTools*' } | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep 2 }
function Running { @(Get-Process | Where-Object { $_.ProcessName -like 'TaeTools*' -and $_.ProcessName -ne 'TaeToolsGuard' } | ForEach-Object { [pscustomobject]@{ Path = $_.Path; Ver = $_.MainModule.FileVersionInfo.FileVersion; Id = $_.Id } }) }
function Hash($p) { if (Test-Path $p) { (Get-FileHash $p -Algorithm SHA256).Hash } else { '' } }
function Show($tag) { "  [$tag] running: " + ((Running | ForEach-Object { "$($_.Ver) @ $($_.Path)" }) -join ' | ') }
# 설치 창 · 「새 판으로 바꿨습니다」 창을 띄운 채 남은 설치 프로세스(설치 자리 밖에서 도는 것)를 끈다
function KillInstallers { Get-Process | Where-Object { $_.ProcessName -like 'TaeTools*' -and $_.Path -ne $app } | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep 1 }
$newHash = Hash $New

KillAll
Remove-Item -Recurse -Force (Join-Path $data 'app'), $legacy, (Join-Path $data 'update'), (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force $data, 'C:\oldcopy', 'C:\dl', $desk, $startup | Out-Null   # 시험 컴퓨터에는 바탕화면 폴더가 없을 수 있다 · 영문 윈도우의 WScript 는 한글 이름 바로가기를 못 만들어 영문 이름으로
"desktop: $desk · startup: $startup"

# ── 1. 사용자의 지금 상태 만들기: 예전 판이 예전 자리에, 자동 실행은 받아 둔 예전 파일 ──
Copy-Item $Old $legacy -Force
Copy-Item $Old 'C:\oldcopy\TaeTools.exe' -Force
Copy-Item $New 'C:\dl\TaeTools.exe' -Force
Set-ItemProperty $runKey -Name TaeTools -Value '"C:\oldcopy\TaeTools.exe"'
Lnk (Join-Path $startup 'TAE old.lnk') 'C:\oldcopy\TaeTools.exe'
Lnk (Join-Path $desk 'TaeTools old.lnk') $legacy
Check ((LnkTarget (Join-Path $desk 'TaeTools old.lnk')) -ne '') 'setup: desktop shortcut to the old place made'
if ($guard) { New-Item -ItemType Directory -Force (Split-Path $app) | Out-Null; Copy-Item $Old $app -Force; Start-Process $app } else { Start-Process $legacy }
Start-Sleep 8
Show 'before'
Check ((Running).Count -eq 1 -and (Running)[0].Ver -eq $oldV) "setup: old version ($oldV) is running from the old place"

# ── 2. 새 판 파일을 연다(받은 곳: C:\dl) ──
Start-Process 'C:\dl\TaeTools.exe'; Start-Sleep 14
KillInstallers
Show 'after install'
$r = Running
Check ($r.Count -eq 1) 'install: exactly one TAE program runs'
Check ($r.Count -ge 1 -and $r[0].Path -eq $app -and $r[0].Ver -eq $newV) 'install: it is the new version from the install place'
Check ((Hash $app) -eq $newHash) 'install: install place holds the new file'
$rv = (Get-ItemProperty $runKey -Name TaeTools -ErrorAction SilentlyContinue).TaeTools
Check ($rv -eq "`"$app`"") "install: auto start points to the new place ($rv)"
Check (-not (Test-Path (Join-Path $startup 'TAE old.lnk'))) 'install: old startup shortcut removed'
$lt = LnkTarget (Join-Path $desk 'TaeTools old.lnk')
$ltFull = if ($lt -and (Test-Path $lt)) { (Get-Item $lt).FullName } else { $lt }
Check ($ltFull -eq (Get-Item $app).FullName) "install: desktop shortcut points to the new place ($lt)"
"--- update.log (install) ---"; Get-Content (Join-Path $data 'update.log') -Encoding utf8 -ErrorAction SilentlyContinue
Check ((Hash $legacy) -eq $newHash) 'install: old place now holds the new file too'

# ── 3. 껐다 켜기 흉내: 자동 실행에 적힌 것을 연다 ──
KillAll
$rv = ((Get-ItemProperty $runKey -Name TaeTools).TaeTools).Trim('"')
Start-Process $rv; Start-Sleep 8
Show 'reboot 1'
$r = Running
Check ($r.Count -eq 1 -and $r[0].Ver -eq $newV) 'reboot: new version starts'

# ── 4. 새 판이 켜진 채 예전에 받은 파일(3.7)을 다시 연다 ──
Start-Process 'C:\oldcopy\TaeTools.exe'; Start-Sleep 14
KillInstallers
Show 'old opened'
$r = Running
Check ($r.Count -eq 1 -and $r[0].Path -eq $app -and $r[0].Ver -eq $newV) 'old file opened: new version keeps running'
Check ((Hash $app) -eq $newHash) 'old file opened: install place still new'

# ── 5. 예전 판이 먼저 켜져 있을 때(예전 자리 파일이 예전 판으로 덮인 뒤) 새 판이 켜지면 이어 받는다 ──
#     (3.8~ 의 예전 판은 새 판이 깔려 있으면 켜지지 않고 안내 창 → [확인] → 새 판을 연다)
KillAll
if ($guard) {
  Copy-Item $Old $legacy -Force
  Start-Process $legacy
  Check (PressOk) 'old place (guarded old version): shows the "older version" notice'
  for ($t = 0; $t -lt 10; $t++) { Start-Sleep 1; if ($t % 3 -eq 0) { Show "guarded +$t s" } }
  KillInstallers
  Show 'guarded old -> new'
  $r = Running
  Check ($r.Count -eq 1 -and $r[0].Path -eq $app -and $r[0].Ver -eq $newV) 'old place (guarded old version): new version from the install place runs'
  KillAll
  Start-Process $app; Start-Sleep 10
  Check ((Hash $legacy) -eq $newHash) 'old place refilled with the new file on next start'
  Show 'after refill'
} else {
Copy-Item $Old $legacy -Force
Start-Process $legacy; Start-Sleep 8
Show 'old first'
Start-Process $app; Start-Sleep 14
Show 'new after old'
$r = Running
Check ($r.Count -eq 1 -and $r[0].Path -eq $app -and $r[0].Ver -eq $newV) 'old running first: new version takes over'
Check ((Hash $legacy) -eq $newHash) 'old running first: old place refilled with the new file'

# ── 6. 바탕화면 바로가기(예전 자리)를 눌러도 새 판 ──
KillAll
Start-Process $legacy; Start-Sleep 12
KillInstallers
Show 'legacy shortcut'
$r = Running
Check ($r.Count -eq 1 -and $r[0].Path -eq $app -and $r[0].Ver -eq $newV) 'old-place shortcut: new version from the install place'

}

# ── 7. 새 판 저절로 받기 ──
$srv = Join-Path $env:RUNNER_TEMP 'upd'; New-Item -ItemType Directory -Force $srv | Out-Null
Copy-Item $New (Join-Path $srv 'TaeTools.exe') -Force
$sha = (Get-FileHash $New -Algorithm SHA256).Hash.ToLower()
Set-Content (Join-Path $srv 'version.txt') "99.0`n$sha`n" -NoNewline -Encoding ascii
$py = Start-Process python -ArgumentList @('-m', 'http.server', '8765', '--bind', '127.0.0.1', '--directory', $srv) -PassThru -WindowStyle Hidden
Start-Sleep 3
$env:TAETOOLS_UPDATE_BASE = 'http://127.0.0.1:8765/'; $env:TAETOOLS_UPDATE_FIRST_MS = '3000'
KillAll
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Start-Process $app; Start-Sleep 50
$log = Get-Content (Join-Path $data 'update.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
"--- update.log (good) ---"; $log
Check ($log -match '확인값 맞음') 'auto update: newer version found, downloaded, checksum OK'
Check ($log -match '새 판으로 바꾸기 시작') 'auto update: applied when idle'
Check ((Running).Count -eq 1) 'auto update: still exactly one program'
# 확인값이 틀리면 바꾸지 않는다
Set-Content (Join-Path $srv 'version.txt') "99.0`n$('0' * 64)`n" -NoNewline -Encoding ascii
KillAll
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force (Join-Path $data 'update') -ErrorAction SilentlyContinue
Start-Process $app; Start-Sleep 25
$log = Get-Content (Join-Path $data 'update.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
"--- update.log (bad checksum) ---"; $log
Check ($log -match '확인값이 맞지 않아') 'auto update: wrong checksum is rejected'
Check (-not (Test-Path (Join-Path $data 'update\TaeTools.exe'))) 'auto update: rejected file not saved'
# 같은 판이면 아무것도 안 한다
Set-Content (Join-Path $srv 'version.txt') "$($newV -replace '\.0\.0$', '')`n$sha`n" -NoNewline -Encoding ascii
KillAll
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Start-Process $app; Start-Sleep 20
$log = Get-Content (Join-Path $data 'update.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
Check (-not ($log -match '새 판 있음')) 'auto update: same version does nothing'
Remove-Item Env:TAETOOLS_UPDATE_BASE, Env:TAETOOLS_UPDATE_FIRST_MS -ErrorAction SilentlyContinue
Stop-Process $py -Force -ErrorAction SilentlyContinue

# ── 8. 3.15 지킴이 · 화면 밖 단추 되돌리기 ──
function Main { @(Get-Process -Name 'TaeTools' -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $app }) }
function Guard { @(Get-Process -Name 'TaeToolsGuard' -ErrorAction SilentlyContinue) }
KillAll
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Start-Process $app; Start-Sleep 12
Check ((Main).Count -eq 1 -and (Guard).Count -eq 1) "guard: starts with the program (main=$((Main).Count) guard=$((Guard).Count))"
# 단추 프로그램만 강제로 끄면(오류로 꺼진 것과 같음) 지킴이가 다시 켠다
Main | Stop-Process -Force; Start-Sleep 2
Check ((Main).Count -eq 0) 'guard: main killed'
for ($i = 0; $i -lt 40 -and (Main).Count -eq 0; $i++) { Start-Sleep 1 }
Start-Sleep 6
$log = Get-Content (Join-Path $data 'update.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
Check ((Main).Count -eq 1 -and (Guard).Count -eq 1) "guard: program came back by itself after $i s (main=$((Main).Count) guard=$((Guard).Count))"
Check ($log -match '다시 켬') 'guard: logged the restart'
# 두 번 켜 두지 않는다(다시 켠 뒤에도 하나)
Start-Sleep 25
Check ((Main).Count -eq 1 -and (Guard).Count -eq 1) "guard: still exactly one program and one guard (main=$((Main).Count) guard=$((Guard).Count))"
# 끝내기(사용자가 고름)는 다시 켜지 않는다
Start-Process $app -ArgumentList '--quit'; Start-Sleep 6
Check ((Main).Count -eq 0 -and (Guard).Count -eq 0) "guard: quit stops both (main=$((Main).Count) guard=$((Guard).Count))"
Start-Sleep 30
Check ((Main).Count -eq 0) 'guard: after quit the program stays closed'
# 단추가 화면 밖에 있으면 화면 안으로 되돌린다(모니터를 뺐을 때와 같음)
$env:TAETOOLS_TRACE = '1'
Remove-Item (Join-Path $data 'trace.log') -ErrorAction SilentlyContinue
Start-Process $app -ArgumentList '--offscreen'; Start-Sleep 12
$tr = Get-Content (Join-Path $data 'trace.log') -Raw -ErrorAction SilentlyContinue
Check ($tr -match 'pushed offscreen' -and $tr -match 'heal offscreen \(\w+\) -5000,-5000 -> -?\d+,-?\d+') 'offscreen button is moved back onto the screen'
Remove-Item Env:TAETOOLS_TRACE -ErrorAction SilentlyContinue
Start-Process $app -ArgumentList '--quit'; Start-Sleep 5

# ── 9. 3.16 뒤쪽 스레드 오류: 오류 창(확인)을 띄우지 않고, 프로그램이 꺼지지 않는다(예전: [확인] 뒤 단추가 사라짐) ──
KillAll
Check (Test-Path ($app + '.config')) 'config file (legacyUnhandledExceptionPolicy) is next to the program'
Remove-Item (Join-Path $data 'error.log') -ErrorAction SilentlyContinue
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Start-Process $app -ArgumentList '--crashtest'; Start-Sleep 3
$pid0 = @(Main | ForEach-Object { $_.Id })
Start-Sleep 12
$el = Get-Content (Join-Path $data 'error.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
$ul = Get-Content (Join-Path $data 'update.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
$pid1 = @(Main | ForEach-Object { $_.Id })
Check ($el -match 'crashtest background') 'background error is written to error.log'
Check ($pid0.Count -eq 1 -and $pid1.Count -eq 1 -and $pid0[0] -eq $pid1[0]) "program keeps running (same process) after a background error (before=$pid0 after=$pid1)"
Check (-not ($ul -match '바로 다시 켬')) 'no restart was needed'
Check ([LT]::FindWindow('#32770', '태데스크') -eq [IntPtr]::Zero) 'no blocking error box'
"--- error.log (crashtest) ---"; $el
Start-Process $app -ArgumentList '--quit'; Start-Sleep 5

# ── 10. 3.17 화면 쪽 오류: 오류 창([확인]) 없이 단추가 그대로 보인다 ──
KillAll
Remove-Item (Join-Path $data 'error.log') -ErrorAction SilentlyContinue
Remove-Item (Join-Path $data 'update.log') -ErrorAction SilentlyContinue
Start-Process $app -ArgumentList '--crashtest-ui'; Start-Sleep 3
$pid0 = @(Main | ForEach-Object { $_.Id })
$box = $false; $seen = @()
$plog = @()
for ($i = 0; $i -lt 24; $i++) {
  if ([LT]::FindWindow('#32770', '태데스크') -ne [IntPtr]::Zero) { $box = $true }
  $seen += ('' + ($i / 2) + 's:' + ((Main | ForEach-Object { $_.Id }) -join ','))
  Get-CimInstance Win32_Process -Filter "Name like 'TaeTools%'" | ForEach-Object { $k = "$($_.ProcessId) parent=$($_.ParentProcessId) :: $($_.CommandLine)"; if ($plog -notcontains $k) { $plog += $k } }
  Start-Sleep -Milliseconds 500
}
$plog | ForEach-Object { "  [ui error] seen proc $_" }
"  [ui error] main pids over time: $($seen -join ' ')"
Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'TaeTools*' -or $_.Name -like 'Wer*' } | ForEach-Object { "  [ui error] proc $($_.ProcessId) parent=$($_.ParentProcessId) $($_.Name) :: $($_.CommandLine)" }
Get-WinEvent -FilterHashtable @{ LogName = 'Application'; StartTime = (Get-Date).AddMinutes(-1) } -ErrorAction SilentlyContinue | Where-Object { $_.Message -match 'TaeTools' } | Select-Object -First 4 | ForEach-Object { "  [ui error] event $($_.Id) $($_.ProviderName): " + ($_.Message -replace '\s+', ' ').Substring(0, [Math]::Min(600, ($_.Message -replace '\s+', ' ').Length)) }
"--- update.log (ui error) ---"; Get-Content (Join-Path $data 'update.log') -Encoding utf8 -ErrorAction SilentlyContinue
$el = Get-Content (Join-Path $data 'error.log') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
$pid1 = @(Main | ForEach-Object { $_.Id })
Check ($el -match 'crashtest ui') 'ui error is written to error.log'
Check (-not $box) 'ui error: no blocking error box'
Check ($pid0.Count -eq 1 -and $pid1.Count -eq 1 -and $pid0[0] -eq $pid1[0]) "ui error: program keeps running (before=$pid0 after=$pid1)"
Start-Process $app -ArgumentList '--quit'; Start-Sleep 5

# ── 11. 3.17 문서 안 글 읽기(윈도우 검색 필터)를 여러 번 — 메모리가 깨져 강제로 꺼지던 문제(0xc0000374) ──
$fdir = Join-Path $env:TEMP 'filtertest'; New-Item -ItemType Directory -Force $fdir | Out-Null
$big = (1..4000 | ForEach-Object { "줄 $_ 소방 드론 교육 훈련 현장지휘 Line text for the search filter $_" }) -join "`r`n"
Set-Content (Join-Path $fdir 'big.txt') $big -Encoding utf8
Set-Content (Join-Path $fdir 'big.rtf') ('{\rtf1\ansi ' + ((1..3000 | ForEach-Object { "Drone training line $_ \par" }) -join ' ') + '}') -Encoding ascii
$ffiles = @((Join-Path $fdir 'big.txt'), (Join-Path $fdir 'big.rtf'))
foreach ($c in @('taestep/media/promo-ryu-voucher-A4.pdf', 'tools/file-finder/test/body.pdf', 'tools/file-finder/test/sample.pdf', 'tools/file-finder/test/body.hwp', 'tools/file-finder/test/sample.hwp')) { if (Test-Path $c) { $ffiles += (Resolve-Path $c).Path } }
$fp = Start-Process $app -ArgumentList (@('--filtertest', '20') + ($ffiles | ForEach-Object { '"' + $_ + '"' })) -PassThru -Wait
$ft = Get-Content (Join-Path $env:TEMP 'filtertest.txt') -Raw -Encoding utf8 -ErrorAction SilentlyContinue
$ft
Check ($fp.ExitCode -eq 0 -and $ft -match 'FILTERTEST done') "document text reader (search filter) x20 per file does not crash (exit=$($fp.ExitCode))"
Check ($ft -match 'big\.txt chars=([1-9]\d+)') 'search filter really read the long text file'

KillAll
"--- error.log ---\"; Get-Content (Join-Path $data 'error.log') -ErrorAction SilentlyContinue
"LATESTTEST fails=$fails"
