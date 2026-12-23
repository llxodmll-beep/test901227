param([string]$Exe, [string]$ShotDir = 'shots')
# 법령 찾기 창: 글쇠 · 마우스로 실제로 눌러 보고, 연 주소가 맞는지 기록(trace.log)으로 확인한다(브라우저는 열지 않음)
$ErrorActionPreference = 'Continue'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class L {
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string t);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref PT p);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(int f, int x, int y, int d, int e);
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, int flags, int extra);
  [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint c, uint t);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int hh, bool repaint);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X, Y; }
  public static void Key(byte vk, bool up) { keybd_event(vk, (byte)MapVirtualKey(vk, 0), up ? 2 : 0, 0); }
}
'@
$env:TAETOOLS_TRACE = '1'; $env:TAETOOLS_TRACE_NOOPEN = '1'
$data = Join-Path $env:LOCALAPPDATA 'TaeTools'
$trace = Join-Path $data 'trace.log'
$script:pass = 0; $script:fail = 0
function Check($ok, $name) { if ($ok) { $script:pass++; "PASS $name" } else { $script:fail++; "FAIL $name" } }
function Tap($vk) { [L]::Key($vk, $false); Start-Sleep -Milliseconds 40; [L]::Key($vk, $true); Start-Sleep -Milliseconds 250 }
function Lines { if (Test-Path $trace) { @(Get-Content $trace -Encoding UTF8) } else { @() } }
function Mark { $script:mark = @(Lines).Count }
function WaitFor($rx, $ms = 4000) { $t = 0; while ($t -lt $ms) { $l = @(Lines); for ($i = $script:mark; $i -lt $l.Count; $i++) { if ($l[$i] -match $rx) { return $l[$i] } }; Start-Sleep -Milliseconds 100; $t += 100 }; return $null }
function U($name, $jo) { $u = 'https://www.law.go.kr/법령/' + [Uri]::EscapeDataString($name); if ($jo) { $u += '/' + [Uri]::EscapeDataString($jo) }; $u }
function Shot($name) {
  New-Item -ItemType Directory -Force $ShotDir | Out-Null
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height; $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size); $bmp.Save("$ShotDir\$name.png"); $g.Dispose(); $bmp.Dispose()
}
function ClickAt($x, $y) { [L]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 120; [L]::mouse_event(2, 0, 0, 0, 0); Start-Sleep -Milliseconds 60; [L]::mouse_event(4, 0, 0, 0, 0); Start-Sleep -Milliseconds 400 }

Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
Remove-Item $trace, (Join-Path $data 'law-fav.txt'), (Join-Path $data 'law-recent.txt') -ErrorAction SilentlyContinue
$title = 'TAE LAW · 법령 찾기'
Start-Process $Exe -ArgumentList @('--demo', '--law', '"소방시설법 12조"')
$h = [IntPtr]::Zero
for ($i = 0; $i -lt 40 -and $h -eq [IntPtr]::Zero; $i++) { Start-Sleep -Milliseconds 300; $h = [L]::FindWindow([NullString]::Value, $title) }
Check ($h -ne [IntPtr]::Zero) 'law window opens'
if ($h -eq [IntPtr]::Zero) { Shot 'law-nowin'; "LAWTEST pass=$($script:pass) fail=$($script:fail)"; return }
Start-Sleep 1
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 500
Shot 'law-1-query'

function Back($why) { Mark; Tap 0x1B; $b = WaitFor '\blawlist$' 2000; Check ($b -and [L]::IsWindowVisible($h)) "Esc in reader → back to list ($why)" }
# 1) Enter → 첫 줄(소방시설법 제12조) → 창 안에 조문 원문(3.10~: 인터넷 창을 열지 않음)
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l.EndsWith(' ' + (U '소방시설 설치 및 관리에 관한 법률' '제12조'))) "Enter opens 소방시설법 제12조 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=(\d+) idx=\d+ 제12조' -and [int]$Matches[1] -gt 40) "reader shows 제12조 text (got «$rd»)"
Check (-not (WaitFor 'lawweb ' 300)) 'reader does not open a browser'
# 3.12: 법 제12조 아래에 시행령 · 시행규칙 조문이 함께 붙는다
$rl = WaitFor 'lawrel (n=\d+|none) 제12조' 60000
Check ($rl -and $rl -match 'lawrel n=(\d+) 제12조' -and [int]$Matches[1] -ge 1 -and $rl.Contains('시행령 제11조')) "법 제12조 → 시행령 제11조 함께 보기 (got «$rl»)"
Start-Sleep -Milliseconds 600; Shot 'law-5-reader'
# 조문 끝(함께 보는 시행령 · 시행규칙)까지 내려 화면으로 본다
$r0 = New-Object L+RECT; [L]::GetClientRect($h, [ref]$r0) | Out-Null
$o0 = New-Object L+PT; [L]::ClientToScreen($h, [ref]$o0) | Out-Null
$k0 = [System.Drawing.Graphics]::FromHwnd([IntPtr]::Zero).DpiX / 96
ClickAt ($o0.X + [int](200 * $k0)) ($o0.Y + [int](300 * $k0))
[L]::Key(0x11, $false); Tap 0x23; [L]::Key(0x11, $true); Start-Sleep -Milliseconds 500
Shot 'law-12-rel'
Mark; Tap 0x22
$mv = WaitFor 'lawmove ' 2000
Check ($mv -and $mv.EndsWith('lawmove 제13조')) "PgDn → 제13조 (got «$mv»)"
Mark; Tap 0x21; Tap 0x21
$mv = WaitFor 'lawmove 제11조' 2000
Check ($mv) "PgUp x2 → 제11조"
Shot 'law-6-move'
Back 'first'
# 1-1) 조문을 보는 중에 글을 치면 목록으로 돌아가고, Shift+Enter 는 국가법령정보센터 화면
Mark; Tap 0x0D; WaitFor 'lawread ' 40000 | Out-Null
Tap 0x23; Mark; Tap 0x20
Check (WaitFor '\blawlist$' 2000) 'typing in reader → list again'
Tap 0x08; Start-Sleep -Milliseconds 400
Mark; [L]::Key(0x10, $false); Tap 0x0D; [L]::Key(0x10, $true)
$l = WaitFor 'lawopen '
Check ($l -and -not (WaitFor 'lawread ' 1500)) "Shift+Enter → web, not reader (got «$l»)"
# 2) ↓ + Enter → 둘째 줄(시행령 제12조)
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
Mark; Tap 0x28; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l.EndsWith(' ' + (U '소방시설 설치 및 관리에 관한 법률 시행령' '제12조'))) "Down+Enter opens 시행령 제12조 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=\d+ idx=\d+ 제12조') "reader shows 시행령 제12조 (got «$rd»)"
Check ($rd -and $rd -match 'byl=(\d+)' -and [int]$Matches[1] -ge 5) "시행령 별표 목록 (got «$rd»)"
$rl = WaitFor 'lawrel (n=\d+|none) 제12조' 60000
Check ($rl -and $rl -match 'lawrel n=\d+ 제12조' -and $rl.Contains('법률 제12조')) "시행령 제12조 → 근거 법 제12조 (got «$rl»)"
# 3.12: Ctrl+B → 별표 · 서식 목록 → 첫 별표 PDF 받기
Mark; [L]::Key(0x11, $false); Tap 0x42; [L]::Key(0x11, $true)
$bm = WaitFor 'lawbyl menu n=' 3000
Check ($bm -and $bm -match 'lawbyl menu n=(\d+)' -and [int]$Matches[1] -ge 5) "Ctrl+B → 별표 · 서식 목록 (got «$bm»)"
Start-Sleep -Milliseconds 500; Shot 'law-10-byl'
Mark; Tap 0x28; Tap 0x0D
$bg = WaitFor 'lawbyl (got|fail)' 60000
Check ($bg -and $bg -match 'lawbyl got pdf (\d+)' -and [int]$Matches[1] -gt 10000) "별표 PDF 받기 (got «$bg»)"
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
# 좁은 창(최소 폭)에서도 단추가 겹치지 않는지 화면으로 본다
$wr = New-Object L+RECT; [L]::GetWindowRect($h, [ref]$wr) | Out-Null
$kk = [System.Drawing.Graphics]::FromHwnd([IntPtr]::Zero).DpiX / 96
Mark; [L]::MoveWindow($h, $wr.L, $wr.T, [int](460 * $kk), $wr.B - $wr.T, $true) | Out-Null; Start-Sleep -Milliseconds 700
Shot 'law-11-narrow'
Check (-not (WaitFor 'lawbar overlap' 300)) '좁은 창에서 단추가 겹치지 않음'
[L]::MoveWindow($h, $wr.L, $wr.T, $wr.R - $wr.L, $wr.B - $wr.T, $true) | Out-Null; Start-Sleep -Milliseconds 500
Back 'second'

# 3) 마우스: 첫 줄 글자 쪽을 누르면 열림, 오른쪽 ☆ 을 누르면 즐겨찾기
$r = New-Object L+RECT; [L]::GetClientRect($h, [ref]$r) | Out-Null
$o = New-Object L+PT; [L]::ClientToScreen($h, [ref]$o) | Out-Null
$k = [System.Drawing.Graphics]::FromHwnd([IntPtr]::Zero).DpiX / 96
$rowY = $o.Y + [int](104 * $k + 27 * $k)
Mark; ClickAt ($o.X + [int](200 * $k)) $rowY
$l = WaitFor 'lawopen '
Check ($l -and $l.EndsWith(' ' + (U '소방시설 설치 및 관리에 관한 법률' '제12조'))) "mouse click row 1 opens (got «$l»)"
WaitFor 'lawread ' 40000 | Out-Null
Back 'mouse'
Mark; ClickAt ($o.X + $r.R - [int](29 * $k)) $rowY
Start-Sleep -Milliseconds 500
$fav = Join-Path $data 'law-fav.txt'
Check ((Test-Path $fav) -and ((Get-Content $fav -Encoding UTF8 -Raw) -match [regex]::Escape((U '소방시설 설치 및 관리에 관한 법률' '제12조')))) 'star click adds favorite'
Check (-not (WaitFor 'lawopen ' 800)) 'star click does not open'
Shot 'law-2-star'

# 4) 칸을 비우면 즐겨찾기 · 최근 본 법령이 맨 위
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
[L]::Key(0x11, $false); Tap 0x41; [L]::Key(0x11, $true); Tap 0x2E; Start-Sleep -Milliseconds 600
Shot 'law-3-empty'
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l.EndsWith(' ' + (U '소방시설 설치 및 관리에 관한 법률' '제12조'))) "empty box: Enter opens the favorite (got «$l»)"
WaitFor 'lawread ' 40000 | Out-Null
Back 'favorite'

# 5) Esc → 숨김, Ctrl+Alt+L → 다시 뜸
Tap 0x1B; Start-Sleep -Milliseconds 500
Check (-not [L]::IsWindowVisible($h)) 'Esc hides'
[L]::Key(0x11, $false); [L]::Key(0x12, $false); Tap 0x4C; [L]::Key(0x12, $true); [L]::Key(0x11, $true); Start-Sleep 1
Check ([L]::IsWindowVisible($h)) 'Ctrl+Alt+L shows again'
# 6) 영문 · 숫자만(조문 내용 찾기 줄) — 낱말 칸 Enter 는 이름 찾기
[L]::Key(0x11, $false); Tap 0x41; [L]::Key(0x11, $true)
foreach ($c in 'CPR'.ToCharArray()) { Tap ([byte][char]$c) }
Start-Sleep -Milliseconds 400
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match '^\S+ lawopen name https://www\.law\.go\.kr/LSW/lsSc\.do\?.*tabMenuId=81.*query=cpr') "word → name search (got «$l»)"
Mark; Tap 0x28; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen body .*tabMenuId=85') "Down → body search (got «$l»)"
Shot 'law-4-word'

# 7) 고시 · 훈령 · 예규(3.11~): 이름 일부 → 목록의 행정규칙 → 창 안에 조문, 국가법령정보센터 이름 검색 결과가 뒤에 붙음
function Paste($text) { Set-Clipboard -Value $text; Start-Sleep -Milliseconds 200; [L]::Key(0x11, $false); Tap 0x41; Tap 0x56; [L]::Key(0x11, $true); Start-Sleep -Milliseconds 500 }
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
Mark; Paste '현장지휘관 3조'
$lv = WaitFor 'lawlive (n=\d+ 현장지휘관|fail)' 40000
Check ($lv -and $lv -match 'lawlive n=\d+ 현장지휘관') "live search runs (got «$lv»)"
Shot 'law-7-rules'
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
$ru = 'https://www.law.go.kr/행정규칙/' + [Uri]::EscapeDataString('현장지휘관 자격인증제 운영규정') + '/' + [Uri]::EscapeDataString('제3조')
Check ($l -and $l -match 'lawopen rule ' -and $l.EndsWith(' ' + $ru)) "rule row first: 현장지휘관 자격인증제 운영규정 제3조 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=(\d+) idx=\d+ 제3조' -and [int]$Matches[1] -gt 20) "rule reader shows 제3조 (got «$rd»)"
Start-Sleep -Milliseconds 600; Shot 'law-8-rule-reader'
Mark; Tap 0x22
Check (WaitFor 'lawmove 제4조' 2000) 'rule PgDn → 제4조'
Back 'rule'
# 7-1) 영문 약칭(NFPC 101) — 성능기준(조문형)
[L]::Key(0x11, $false); Tap 0x41; [L]::Key(0x11, $true)
foreach ($c in 'NFPC 101'.ToCharArray()) { Tap ([byte][char]$c) }
Start-Sleep -Milliseconds 500
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen rule ' -and $l.Contains('NFPC%20101')) "NFPC 101 → 성능기준 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=(\d+)' -and [int]$Matches[1] -ge 5) "NFPC 101 reader (got «$rd»)"
Back 'nfpc'
# 7-2) 종류 낱말만(훈령) → 행정규칙만, 즐겨찾기 ☆ 도 됨
Mark; Paste '소방청 훈령 드론'
WaitFor 'lawlive (n=\d+ 소방청 드론|fail)' 40000 | Out-Null; Start-Sleep -Milliseconds 400
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen (rule|live) ') "소방청 훈령 드론 → rule row (got «$l»)"
WaitFor 'lawread ' 40000 | Out-Null
Back 'kind'

# 7-3) 3.14 자치법규(조례 · 규칙): 목록(인천광역시) → 창 안에 조문 · 낱말 찾기 · 별표, 조 이동, 다른 지역은 검색 결과로
function OU($name, $jo) { $u = 'https://www.law.go.kr/자치법규/' + [Uri]::EscapeDataString($name); if ($jo) { $u += '/' + [Uri]::EscapeDataString($jo) }; $u }
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
Mark; Paste '인천광역시 행정기구 설치 조례 시행규칙'
WaitFor 'lawlive (n=\d+|fail)' 40000 | Out-Null; Start-Sleep -Milliseconds 400
Shot 'law-16-ordin-list'
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen ordin ' -and $l.EndsWith(' ' + (OU '인천광역시 행정기구 설치 조례 시행규칙' $null))) "ordin row first: 인천광역시 행정기구 설치 조례 시행규칙 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=(\d+) idx=-?\d+' -and [int]$Matches[1] -ge 5) "ordin reader shows the text (got «$rd»)"
Start-Sleep -Milliseconds 600; Shot 'law-17-ordin-reader'
Mark; Tap 0x22
$mv = WaitFor 'lawmove 제\d+조' 2000; Check $mv "ordin PgDn → next 조 (got «$mv»)"
Mark; [L]::Key(0x11, $false); Tap 0x46; [L]::Key(0x11, $true); Start-Sleep -Milliseconds 300; Paste '소방'
$fq = WaitFor 'lawfind q=소방 n=(\d+)' 4000
Check ($fq -and $fq -match 'n=(\d+)' -and [int]$Matches[1] -ge 1) "ordin Ctrl+F 소방 (got «$fq»)"
Start-Sleep -Milliseconds 400; Shot 'law-18-ordin-find'
Tap 0x1B
Back 'ordin'
Mark; Paste '인천 화재예방 조례 3조'; Start-Sleep -Milliseconds 500
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen ordin ' -and $l.EndsWith(' ' + (OU '인천광역시 화재예방 조례' '제3조'))) "인천 화재예방 조례 3조 → 그 조 (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=\d+ idx=\d+ 제3조') "ordin reader jumps to 제3조 (got «$rd»)"
Start-Sleep -Milliseconds 600; Shot 'law-20-ordin-jo'
Back 'ordin-jo'
Mark; Paste '부산광역시 화재예방 조례'
$lv = WaitFor 'lawlive (n=\d+|fail)' 40000
Check ($lv -and $lv -match 'lawlive n=([1-9]\d*)') "ordin live search (other region) (got «$lv»)"
Start-Sleep -Milliseconds 400; Shot 'law-19-ordin-live'
Mark; Tap 0x0D
$l = WaitFor 'lawopen '
Check ($l -and $l -match 'lawopen live https://www\.law\.go\.kr/자치법규/') "other-region ordin opens from search (got «$l»)"
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=(\d+)' -and [int]$Matches[1] -ge 3) "other-region ordin reader (got «$rd»)"
Back 'ordin-live'

# 8) 3.13 조문 창 낱말 찾기: 청탁금지법 제10조 → Ctrl+F → 「사례금」 → 노란 표시 · Enter 다음 조 · Esc 두 번
[L]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 300
Mark; Paste '청탁금지법 10조'; Start-Sleep -Milliseconds 500; Tap 0x0D
$rd = WaitFor 'lawread ' 40000
Check ($rd -and $rd -match 'lawread ok n=\d+ idx=\d+ 제10조') "청탁금지법 제10조 opens (got «$rd»)"
Start-Sleep -Milliseconds 600
Mark; [L]::Key(0x11, $false); Tap 0x46; [L]::Key(0x11, $true)
Check (WaitFor 'lawfind open' 2000) 'Ctrl+F opens find bar'
Mark; Paste '사례 금'
$fq = WaitFor 'lawfind q=사례금 ' 3000
Check ($fq -and $fq -match 'n=(\d+) arts=(\d+)' -and [int]$Matches[1] -ge 3 -and [int]$Matches[2] -ge 2) "「사례 금」 → 여러 조문에서 찾음 (got «$fq»)"
$fs = WaitFor 'lawfind show ' 3000
Check ($fs -and $fs -match 'lawfind show n=[1-9]\d* cur=1 hl=ok') "제10조 안 첫 곳 주황 표시 (got «$fs»)"
Start-Sleep -Milliseconds 500; Shot 'law-13-find'
$jo1 = $null
for ($i = 0; $i -lt 15; $i++) {
  Mark; Tap 0x0D
  $g = WaitFor 'lawfind go ' 3000
  if ($g -and $g -notmatch 'go 제10조 ') { $jo1 = $g; break }
}
Check ($jo1 -and $jo1 -match 'lawfind go 제(\d+)조' -and [int]$Matches[1] -ne 10) "Enter → 다음 조문으로 넘어감(끝이면 처음으로) (got «$jo1»)"
$fs = WaitFor 'lawfind show ' 3000
Check ($fs -and $fs -match 'hl=ok') "넘어간 조문에서도 표시 (got «$fs»)"
Start-Sleep -Milliseconds 500; Shot 'law-14-find-next'
Mark; [L]::Key(0x10, $false); Tap 0x0D; [L]::Key(0x10, $true)
Check (WaitFor 'lawfind go ' 3000) 'Shift+Enter → 앞 곳'
Mark; Paste 'ㅋㅋ없는말ㅋㅋ'
Check (WaitFor 'lawfind q=ㅋㅋ없는말ㅋㅋ n=0' 3000) '없는 말 → 0곳'
Mark; Paste '사례금'; WaitFor 'lawfind q=사례금' 3000 | Out-Null
# 좁은 창: 찾기 줄 · 단추 줄이 겹치지 않음
$wr = New-Object L+RECT; [L]::GetWindowRect($h, [ref]$wr) | Out-Null
Mark; [L]::MoveWindow($h, $wr.L, $wr.T, [int](460 * $kk), $wr.B - $wr.T, $true) | Out-Null; Start-Sleep -Milliseconds 700
Shot 'law-15-find-narrow'
Check (-not (WaitFor 'lawbar overlap' 300)) '좁은 창 + 찾기 단추: 겹치지 않음'
[L]::MoveWindow($h, $wr.L, $wr.T, $wr.R - $wr.L, $wr.B - $wr.T, $true) | Out-Null; Start-Sleep -Milliseconds 500
# PgDn 해도 찾기는 그대로
Mark; Tap 0x22
Check (WaitFor 'lawfind show ' 2000) 'PgDn 뒤에도 찾은 곳 표시'
# Esc 한 번 = 찾기만 닫힘(창 그대로), 두 번 = 목록
Mark; Tap 0x1B
Check ((WaitFor 'lawfind close' 2000) -and -not (WaitFor '\blawlist$' 500)) 'Esc 1 → 찾기만 닫힘'
Back 'find'
# 찾기 단추(마우스)로도 열림 — 글을 고른 채 Ctrl+F 면 고른 낱말로
Mark; Paste '청탁금지법 10조'; Start-Sleep -Milliseconds 500; Tap 0x0D
WaitFor 'lawread ' 40000 | Out-Null; Start-Sleep -Milliseconds 500
Mark; [L]::Key(0x11, $false); Tap 0x46; [L]::Key(0x11, $true)
$fo = WaitFor 'lawfind open' 2000
$fq = WaitFor 'lawfind q=' 1500
Check ($fo -and $fq -and $fq.Contains('q=사례금')) "다시 열면 앞 낱말 그대로 (got «$fq»)"
Mark; Tap 0x1B; WaitFor 'lawfind close' 2000 | Out-Null
Back 'find2'

Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
"LAWTEST pass=$($script:pass) fail=$($script:fail)"
