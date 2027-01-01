# 업무 달력 메모에 「진짜 한글 입력기(Microsoft IME)」로 글을 쳐 보고, 저장된 글이 친 글과 똑같은지 본다.
# 키는 물리 키(두벌식)로 누른다: dkssud → 안녕. 빠르게 · 느리게 · 조합 중에 멈추기 · 줄 바꾸기 · "- " · "!" 를 섞는다.
param([string]$Exe, [int]$Rounds = 3, [string]$Tag = 'new', [string]$ShotDir = 'shots', [string]$Mode = 'memo')
# Mode: memo = 업무 달력 메모 · find = 파일 찾기 입력칸 · quick = 업무 달력 위 한 줄 입력칸 · law = 법령 찾기 입력칸 · lawfind = 조문 창 낱말 찾기 칸(3.13)
$ErrorActionPreference = 'Continue'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
if (-not ('K' -as [type])) {
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class K {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X, Y; }
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr FindWindow(string c, string t);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref PT p);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(int f, int x, int y, int d, int e);
  [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, int flags, int extra);
  [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint code, uint type);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr LoadKeyboardLayout(string id, uint flags);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, int m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern IntPtr GetKeyboardLayout(uint tid);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, IntPtr pid);
  [StructLayout(LayoutKind.Sequential)] public struct GUITHREADINFO { public int cbSize, flags; public IntPtr hwndActive, hwndFocus, hwndCapture, hwndMenuOwner, hwndMoveSize, hwndCaret; public RECT rc; }
  [DllImport("user32.dll")] public static extern bool GetGUIThreadInfo(uint tid, ref GUITHREADINFO g);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, System.Text.StringBuilder l);
  public static string FocusText() {
    var g = new GUITHREADINFO(); g.cbSize = Marshal.SizeOf(typeof(GUITHREADINFO));
    uint tid = GetWindowThreadProcessId(GetForegroundWindow(), IntPtr.Zero);
    if (!GetGUIThreadInfo(tid, ref g) || g.hwndFocus == IntPtr.Zero) return null;
    var sb = new System.Text.StringBuilder(4096); SendMessage(g.hwndFocus, 0x000D, (IntPtr)4096, sb); return sb.ToString();
  }
  public static void Key(byte vk, bool up) { keybd_event(vk, (byte)MapVirtualKey(vk, 0), up ? 2 : 0, 0); }
}
'@
}
$rnd = New-Object Random 7
function Shot($name) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  New-Item -ItemType Directory -Force $ShotDir | Out-Null; $bmp.Save("$ShotDir\$name.png"); $g.Dispose(); $bmp.Dispose()
}
function Tap([byte]$vk, [int]$ms) { [K]::Key($vk, $false); Start-Sleep -Milliseconds 15; [K]::Key($vk, $true); Start-Sleep -Milliseconds $ms }
# 두벌식 글쇠 줄: 글자(영문 자판)마다 누름. '~' = 0.4초, '#' = 2초 멈춤(조합 중 멈추기), '^' = Enter, '_' = 띄어쓰기, '-' = 빼기, '!' = Shift+1
function TypeKeys([string]$s, [int]$min, [int]$max) {
  foreach ($c in $s.ToCharArray()) {
    $d = $rnd.Next($min, $max + 1)
    switch ($c) {
      '~' { Start-Sleep -Milliseconds 400; continue }
      '#' { Start-Sleep -Milliseconds 2000; continue }
      '^' { Tap 0x0D $d; continue }
      '_' { Tap 0x20 $d; continue }
      '-' { Tap 0xBD $d; continue }
      '!' { [K]::Key(0x10, $false); Tap 0x31 10; [K]::Key(0x10, $true); Start-Sleep -Milliseconds $d; continue }
      default { Tap ([byte][char]([string]$c).ToUpper()) $d }
    }
  }
}
$memoFile = Join-Path $env:TEMP 'taeplan-demo-memo.json'
function MemoText { for ($i = 0; $i -lt 5; $i++) { try { return (Get-Content $memoFile -Raw -Encoding utf8 | ConvertFrom-Json).text } catch { Start-Sleep -Milliseconds 300 } }; '' }

$fails = 0; $runs = 0
function Check($ok, $what) { if ($ok) { "PASS [$Tag] $what" } else { "FAIL [$Tag] $what"; $script:fails++ } }

# 친 키 → 기대하는 글(두벌식)
$cases = @(
  @{ k = 'dkssudgktpdy';                    t = '안녕하세요';                min = 30; max = 90 },
  @{ k = 'dhlqnrkddml_tlsrh';               t = '외부강의 신고';             min = 10; max = 40 },
  @{ k = 'emfhs_rydbrwkd_gnqhwl_rjaxh';     t = '드론 교육장 후보지 검토';   min = 20; max = 160 },
  @{ k = 'dkssud#gktpdy';                   t = '안녕하세요';                min = 40; max = 80 },
  @{ k = 'ghldml_wkfy_wnsql~ghkrdls';       t = '회의 자료 준비확인';         min = 5;  max = 25 },
  @{ k = 'rufwo_dhffla_ghkrdls';            t = '결재 올림 확인';              min = 25; max = 70 }
)


if ($Mode -ne 'memo') {
  # 3.21~ 은 우리말 창 이름, 견주는 예전 판은 영어 이름
  $title = if ($Mode -eq 'find') { '태데스크 · 파일 찾기' } elseif ($Mode -eq 'law' -or $Mode -eq 'lawfind') { '태데스크 · 법령 찾기' } else { '태데스크 · 업무 달력' }
  $oldTitle = if ($Mode -eq 'find') { 'TAE FIND · 빠른 파일 찾기' } elseif ($Mode -eq 'law' -or $Mode -eq 'lawfind') { 'TAE LAW · 법령 찾기' } else { 'TAE PLAN · 업무 달력' }
  for ($round = 1; $round -le $Rounds; $round++) {
    Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
    if ($Mode -eq 'find') { Start-Process $Exe -ArgumentList @('--demo'); Start-Sleep 8; [K]::Key(0x11,$false); [K]::Key(0x12,$false); Tap 0x46 50; [K]::Key(0x12,$true); [K]::Key(0x11,$true); Start-Sleep 3 }
    elseif ($Mode -eq 'law') { Start-Process $Exe -ArgumentList @('--demo', '--law'); Start-Sleep 8 }
    elseif ($Mode -eq 'lawfind') { Start-Process $Exe -ArgumentList @('--demo', '--law', '"청탁금지법 10조"'); Start-Sleep 8 }
    else { Start-Process $Exe -ArgumentList @('--demo', '--cal'); Start-Sleep 9 }
    $h = [K]::FindWindow([NullString]::Value, $title)
    if ($h -eq [IntPtr]::Zero) { $h = [K]::FindWindow([NullString]::Value, $oldTitle) }
    if ($h -eq [IntPtr]::Zero) { Check $false "round $round window «$title»"; Shot "ime-$Mode-$Tag-nowin"; continue }
    [K]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 600
    if ($Mode -eq 'lawfind') {
      # 첫 줄(청탁금지법 제10조)을 열고, 조문을 받으면 Ctrl+F 로 찾기 칸
      Tap 0x0D 300; Start-Sleep 12
      [K]::Key(0x11, $false); Tap 0x46 100; [K]::Key(0x11, $true); Start-Sleep -Milliseconds 800
    }
    if ($Mode -eq 'quick') {
      $r = New-Object K+RECT; [K]::GetClientRect($h, [ref]$r) | Out-Null
      $o = New-Object K+PT; [K]::ClientToScreen($h, [ref]$o) | Out-Null
      [K]::SetCursorPos($o.X + [int]($r.R * 0.56), $o.Y + 65); Start-Sleep -Milliseconds 150
      [K]::mouse_event(2,0,0,0,0); Start-Sleep -Milliseconds 50; [K]::mouse_event(4,0,0,0,0); Start-Sleep -Milliseconds 400
    }
    $hkl = [K]::LoadKeyboardLayout('00000412', 1)
    [K]::PostMessage([K]::GetForegroundWindow(), 0x0050, [IntPtr]::Zero, $hkl) | Out-Null; Start-Sleep -Milliseconds 700
    function Clear-Box { Tap 0x23 40; [K]::Key(0x10,$false); Tap 0x24 40; [K]::Key(0x10,$true); Tap 0x2E 300 }
    Clear-Box
    TypeKeys 'dk_' 60 60; Start-Sleep 1
    $probe = [K]::FocusText()
    if ($probe -ne $null -and $probe.EndsWith('dk ')) { Clear-Box; Tap 0x15 300; TypeKeys 'dk_' 60 60; Start-Sleep 1; $probe = [K]::FocusText() }
    if ($probe -eq $null -or -not $probe.EndsWith('아 ')) { "SKIP [$Tag/$Mode] Korean IME not active (got «$probe»)"; Shot "ime-$Mode-$Tag-noime"; continue }
    $runs++
    foreach ($c in $cases) {
      Clear-Box
      # 파일 찾기는 손을 빨리 놀리는 경우를 더 (글자 사이 20~70ms)
      $min = if ($Mode -eq 'find' -or $Mode -eq 'law' -or $Mode -eq 'lawfind') { [Math]::Max(20, $c.min - 10) } else { $c.min }
      TypeKeys $c.k $min $c.max
      Start-Sleep -Milliseconds 1500
      $got = [K]::FocusText()
      Check ($got -eq $c.t) "round $round «$($c.t)»"
      if ($got -ne $c.t) { "  got   : «$got»" }
    }
    Shot "ime-$Mode-$Tag-r$round"
  }
  Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
  "IMETEST [$Tag/$Mode] rounds=$runs fails=$fails"
  return
}

for ($round = 1; $round -le $Rounds; $round++) {
  Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force; Start-Sleep 2
  Remove-Item $memoFile -ErrorAction SilentlyContinue
  Start-Process $Exe -ArgumentList @('--demo', '--cal'); Start-Sleep 9
  $h = [K]::FindWindow([NullString]::Value, '태데스크 · 업무 달력')
  if ($h -eq [IntPtr]::Zero) { $h = [K]::FindWindow([NullString]::Value, 'TAE PLAN · 업무 달력') }
  if ($h -eq [IntPtr]::Zero) { Check $false "round $round window"; continue }
  [K]::SetForegroundWindow($h) | Out-Null; Start-Sleep -Milliseconds 600
  $r = New-Object K+RECT; [K]::GetClientRect($h, [ref]$r) | Out-Null
  $o = New-Object K+PT; [K]::ClientToScreen($h, [ref]$o) | Out-Null
  [K]::SetCursorPos($o.X + $r.R - 150, $o.Y + 120 + 150); Start-Sleep -Milliseconds 150
  [K]::mouse_event(2,0,0,0,0); Start-Sleep -Milliseconds 50; [K]::mouse_event(4,0,0,0,0); Start-Sleep -Milliseconds 400
  # 한국어 입력기로 바꾸고 한글 모드 켜기
  $hkl = [K]::LoadKeyboardLayout('00000412', 1)
  [K]::PostMessage([K]::GetForegroundWindow(), 0x0050, [IntPtr]::Zero, $hkl) | Out-Null; Start-Sleep -Milliseconds 700
  [K]::Key(0x11, $false); Tap 0x23 30; [K]::Key(0x11, $true)      # Ctrl+End
  Tap 0x0D 200; Start-Sleep -Milliseconds 1500   # 줄바꿈이 파일에 저장될 때까지 기다림
  $base = MemoText
  # 한글 모드인지 보기: 'dk' + 띄어쓰기 → '아 ' 가 아니면 한/영 키
  TypeKeys 'dk_' 60 60; Start-Sleep 1
  $probe = MemoText
  if ($probe.EndsWith('dk ')) { Tap 0x08 60; Tap 0x08 60; Tap 0x08 60; Tap 0x15 300; TypeKeys 'dk_' 60 60; Start-Sleep 1; $probe = MemoText }
  $layout = '{0:X}' -f ([K]::GetKeyboardLayout([K]::GetWindowThreadProcessId([K]::GetForegroundWindow(), [IntPtr]::Zero)).ToInt64())
  if (-not $probe.EndsWith('아 ')) { "SKIP [$Tag] Korean IME not active (layout $layout, got «$($probe.Substring([Math]::Max(0,$probe.Length-6)))»)"; Shot "ime-$Tag-noime"; continue }
  Tap 0x08 60; Tap 0x08 60
  $runs++
  $expect = ''
  # 체크 줄 · 강조 줄 · 보통 줄을 섞어 친다
  $i = 0
  foreach ($c in $cases) {
    $prefix = @('-_', '!_', '')[$i % 3]
    $pre = @('☐ ', '! ', '')[$i % 3]
    TypeKeys ($prefix + $c.k) $c.min $c.max
    Tap 0x0D 120
    # 체크 줄에서 Enter 를 치면 다음 줄이 ☐ 로 시작하므로 한 번 더 눌러 지운다
    if ($i % 3 -eq 0) { Tap 0x0D 150 }
    $expect += $pre + $c.t + "`n"
    $i++
  }
  Start-Sleep 3
  $got = MemoText
  $tail = if ($got.Length -ge $base.Length) { $got.Substring($base.Length) } else { $got }
  $ok = $tail -eq $expect
  Check $ok "round $round typed text is exact"
  if (-not $ok) { "  expect: " + ($expect -replace "`n", ' / '); "  got   : " + ($tail -replace "`n", ' / ') }
  Shot "ime-$Tag-r$round"
}
Get-Process TaeTools -ErrorAction SilentlyContinue | Stop-Process -Force
"IMETEST [$Tag] rounds=$runs fails=$fails"
