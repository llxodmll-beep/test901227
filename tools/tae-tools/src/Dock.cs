// 센터 로고 단추 하나 — 누르면 입체 단추 네 개(파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기)가
// 화면 안쪽으로 부채꼴로 펼쳐진다. 끌어서 어디든 옮김.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Drawing.Text;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Windows.Forms;
using QF = QuickFind;
using TP = TaePlan;
using Theme = QuickFind.Theme;
using Native = QuickFind.Native;

namespace TaeTools
{
    class Dock : Form
    {
        readonly Host host;
        int px;                                  // 로고 단추 지름
        Point mainLoc;                           // 로고 단추의 화면 위치(왼쪽 위)
        bool expanded;                           // 펼친 상태(목표)
        float t;                                 // 펼침 정도 0~1(그리는 중)
        int ringStart = -1;                      // 빛 고리를 시작한 시각(TickCount) — -1 = 없음(3.20 · 펼칠 때 한 번만)
        const int RingMs = 460;                  // 빛 고리가 퍼지며 사라지는 시간
        static readonly int RingFreeze = ParseFreeze();   // 시험용: 이 시각(ms)에서 고리를 멈춰 화면을 찍음(TAETOOLS_RING_FREEZE)
        int hover = -1;                          // 0 = 로고, 1 = 파일 찾기, 2 = 업무 달력, 3 = 파일 주고받기, 4 = 법령 찾기
        bool pressed, dragging, ignoreUp;
        int downHit = -1, downTick, lastToggleTick = -100000, lastClickToggleTick = -100000;
        Point lastClickPt;
        Point downScreen, downMain;
        readonly Timer topTimer = new Timer { Interval = 2000 };   // 다른 「맨 위」 창에 가려지지 않게 다시 올림
        readonly Timer tipTimer = new Timer { Interval = 650 };    // 풍선 도움말(가장자리에서도 단추를 가리지 않는 쪽에)
        bool tipShown;
        static readonly bool TraceOn = Environment.GetEnvironmentVariable("TAETOOLS_TRACE") == "1";
        static readonly bool TraceNoOpen = Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") == "1";
        readonly Timer anim = new Timer { Interval = 15 };
        readonly Timer busyTimer = new Timer { Interval = 60 };
        readonly Timer outside = new Timer { Interval = 50 };   // 펼친 동안 바깥 누름 · 오래 안 씀 살피기
        int idleSince;
        readonly ToolTip tip = new ToolTip();
        readonly ContextMenuStrip menu = new ContextMenuStrip();
        ToolStripMenuItem miAuto, miAlarm, miAll, miSmall, miNormal, miLarge;
        const int HK_FIND = 7301, HK_CAL = 7302, HK_SEND = 7306, HK_LAW = 7307;
        public bool HkFind, HkCal, HkSend, HkLaw;
        const int N = 4;                         // 펼치는 단추 수
        static Bitmap[] imgs;
        Rectangle win;                           // 지금 창의 화면 위치 · 크기
        readonly Rectangle[] itemR = new Rectangle[N + 1];   // 창 안에서 단추 자리(펼친 끝 기준)
        readonly Rectangle[] labelR = new Rectangle[N + 1];
        const bool ShowLabels = false;          // 펼친 단추 옆 이름표(사용자 결정 2026-12-12: 안 띄움)
        static readonly string[] Names = { "", "파일 찾기", "업무 달력", "파일 주고받기", "법령 찾기" };
        static readonly string[] Keys_ = { "", "Ctrl+Alt+F", "Ctrl+Alt+D", "Ctrl+Alt+S", "Ctrl+Alt+L" };
        static readonly string[] OpenNames = { "", "find", "cal", "send", "law" };
        Font fLabel, fKey;

        public Dock(Host host)
        {
            this.host = host;
            FormBorderStyle = FormBorderStyle.None;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.Manual;
            TopMost = true;
            Text = Host.Title;
            px = Scale(SizeFor(host.Cfg.Get("size", "normal")));
            mainLoc = StartLocation();
            win = new Rectangle(mainLoc, new Size(px, px));
            Bounds = win;
            fLabel = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            fKey = new Font("Segoe UI", 8f);
            if (imgs == null) imgs = new[] { null, Res("dock-search.png"), Res("dock-cal.png"), Res("dock-send.png"), Res("dock-law.png") };
            anim.Tick += (s, e) => Step();
            busyTimer.Tick += (s, e) => { if (!host.Busy) busyTimer.Stop(); Render(); };
            BuildMenu();
            tip.InitialDelay = 500;
            // 다른 창이 포커스를 가져가도(늦게 뜨는 브라우저 창 · 알림 등) 펼친 단추를 바로 접지 않는다 — 그러면 단추로 가는 사이에 접혀
            // 「안 눌림」이 된다. 바깥을 누르거나 Esc, 또는 마우스가 떠난 채 6초가 지나면 접는다.
            Deactivate += (s, e) =>
            {
                if (!expanded || pressed) return;
                // 바깥 창을 눌러 포커스가 넘어간 것이면(그 순간 마우스가 눌려 있음) 바로 접는다 — 50ms 살피기가 아주 짧은 누름을 놓치는 일이 있었음(2026-12-22 CI)
                var c = Cursor.Position; bool inWin = win.Contains(c) && HitAt(new Point(c.X - win.X, c.Y - win.Y)) != -1;
                if (!inWin && MouseDownSinceLast()) { Trace("deactivate click collapse"); outside.Stop(); SetExpanded(false); return; }
                Trace("deactivate (kept open)"); outside.Start();
            };
            outside.Tick += (s, e) =>
            {
                if (!expanded) { outside.Stop(); return; }
                // 다른 창을 누른 것은 이 프로그램의 키 상태(MouseButtons)에 안 잡힐 수 있어 화면 전체 상태(GetAsyncKeyState)로 본다.
                // 매번 읽어서 「지난번 뒤에 눌림」 표시를 비운다(단추 위에서 누른 것으로 나중에 접히지 않게).
                bool btn = MouseDownSinceLast();
                var c = Cursor.Position; bool inWin = win.Contains(c) && HitAt(new Point(c.X - win.X, c.Y - win.Y)) != -1;
                if (inWin || pressed || RingFreeze > 0) { idleSince = Environment.TickCount; return; }   // 시험 화면(고리 멈춤)에서는 저절로 접지 않음
                if (btn || Environment.TickCount - idleSince > 6000) { Trace("outside " + (btn ? "click" : "idle") + " collapse"); outside.Stop(); SetExpanded(false); }
            };
            topTimer.Tick += (s, e) => Heal("timer");
            topTimer.Start();
            // 모니터를 빼거나 해상도 · 배율이 바뀌거나 절전에서 깨어나면 단추가 화면 밖에 남아 「사라진」 것처럼 보였다(2026-12-23) → 화면 안으로
            Microsoft.Win32.SystemEvents.DisplaySettingsChanged += OnDisplay;
            Microsoft.Win32.SystemEvents.PowerModeChanged += OnPower;
            Microsoft.Win32.SystemEvents.SessionSwitch += OnSession;
            tipTimer.Tick += (s, e) => { tipTimer.Stop(); ShowTip(); };
        }

        // ── 맨 위 유지 · 시험 기록 ───────────────────────
        [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
        [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
        [DllImport("user32.dll")] static extern short GetAsyncKeyState(int vk);
        [DllImport("user32.dll")] static extern uint GetMessagePos();
        /// <summary>지금 처리하는 마우스 메시지가 생긴 순간의 화면 자리. 펼치며 창 크기 · 자리가 바뀐 직후에 밀려 온 누름도
        /// 창 기준 좌표(e.Location)로 보면 옛 창 자리 기준이라 엉뚱한 곳으로 읽힌다 — 화면 좌표로 판단한다.</summary>
        static Point MsgPos() { uint v = GetMessagePos(); return new Point((short)(v & 0xFFFF), (short)(v >> 16)); }
        Point Local(Point screen) { return new Point(screen.X - win.X, screen.Y - win.Y); }
        static bool MouseDownSinceLast() { bool any = false; foreach (int vk in new[] { 1, 2, 4 }) if ((GetAsyncKeyState(vk) & 0x8001) != 0) any = true; return any; }
        string WinRect() { RECT r; GetWindowRect(Handle, out r); return r.Left + "," + r.Top + "," + (r.Right - r.Left) + "x" + (r.Bottom - r.Top) + " want=" + win.X + "," + win.Y + "," + win.Width + "x" + win.Height; }
        void KeepOnTop() { try { SetWindowPos(Handle, new IntPtr(-1), 0, 0, 0, 0, 0x1 | 0x2 | 0x10); } catch { } }

        [StructLayout(LayoutKind.Sequential)]
        struct APPBARDATA { public int cbSize; public IntPtr hWnd; public uint uCallbackMessage; public uint uEdge; public RECT rc; public IntPtr lParam; }
        [StructLayout(LayoutKind.Sequential)] struct RECT { public int Left, Top, Right, Bottom; }
        [DllImport("shell32.dll")] static extern IntPtr SHAppBarMessage(uint msg, ref APPBARDATA d);

        /// <summary>시험용 기록(환경 변수 TAETOOLS_TRACE=1 일 때만) — %LOCALAPPDATA%\TaeTools\trace.log</summary>
        internal static void Trace(string s)
        {
            if (!TraceOn) return;
            try { File.AppendAllText(Path.Combine(Host.DataDir, "trace.log"), Environment.TickCount + " " + s + "\r\n"); } catch { }
        }
        void TraceLayout()
        {
            if (!TraceOn) return;
            var sb = new System.Text.StringBuilder("layout px=" + px + " main=" + C(new Rectangle(mainLoc, new Size(px, px))));
            for (int i = 1; i <= N; i++)
                sb.Append(" sat" + i + "=" + C(Off(itemR[i])) + " lab" + i + "=" + EdgePoint(i, 0.45, -0.6) + " gap" + i + "=" + EdgePoint(i, 0.72, 0.5));
            Trace(sb.ToString());
        }
        public Point Center { get { return new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2); } }
        Rectangle Off(Rectangle r) { return new Rectangle(r.X + win.X, r.Y + win.Y, r.Width, r.Height); }
        static string C(Rectangle r) { return (r.X + r.Width / 2) + "," + (r.Y + r.Height / 2) + "," + r.Width; }
        /// <summary>시험용: 단추 안쪽의 가장자리 쪽 점(반지름 비율 · 방향)</summary>
        string EdgePoint(int i, double rr, double ang)
        {
            var a = Off(itemR[i]);
            double r = a.Width / 2.0 * rr;
            return (int)Math.Round(a.X + a.Width / 2.0 + Math.Cos(ang) * r) + "," + (int)Math.Round(a.Y + a.Height / 2.0 + Math.Sin(ang) * r) + ",0";
        }

        static Bitmap Res(string name)
        {
            using (var s = Assembly.GetExecutingAssembly().GetManifestResourceStream(name)) return new Bitmap(s);
        }

        static int ParseFreeze() { int v; return int.TryParse(Environment.GetEnvironmentVariable("TAETOOLS_RING_FREEZE"), out v) && v > 0 && v < RingMs ? v : -1; }

        static int SizeFor(string s) { return s == "small" ? 56 : s == "large" ? 88 : 68; }
        public static int Scale(int v) { using (var g = Graphics.FromHwnd(IntPtr.Zero)) return (int)Math.Round(v * g.DpiX / 96f); }
        int Sat { get { return (int)(px * 0.86f); } }
        int Gap { get { return Math.Max(Scale(8), (int)(px * 0.16f)); } }

        protected override CreateParams CreateParams
        {
            get { var cp = base.CreateParams; cp.ExStyle |= 0x80000 | 0x80 | 0x8; return cp; }
        }

        Point StartLocation()
        {
            int x = host.Cfg.GetInt("x", int.MinValue), y = host.Cfg.GetInt("y", int.MinValue);
            if (x != int.MinValue)
            {
                var r = new Rectangle(x, y, px, px);
                foreach (var s in Screen.AllScreens) if (s.WorkingArea.IntersectsWith(r)) return Clamp(new Point(x, y));
            }
            var wa = Screen.PrimaryScreen.WorkingArea;
            return new Point(wa.Right - px - Scale(24), wa.Bottom - px - Scale(96));
        }

        Point Clamp(Point p)
        {
            var wa = SafeArea(new Point(p.X + px / 2, p.Y + px / 2));
            return new Point(Math.Max(wa.Left, Math.Min(wa.Right - px, p.X)), Math.Max(wa.Top, Math.Min(wa.Bottom - px, p.Y)));
        }

        /// <summary>단추를 둘 수 있는 곳: 작업 영역에서 가장자리 여백을 빼고,
        /// 「작업 표시줄 자동 숨기기」를 켰으면 작업 표시줄이 튀어나와 덮는 띠도 뺀다(모서리에서 안 눌리던 원인).</summary>
        Rectangle SafeArea(Point center)
        {
            var scr = Screen.FromPoint(center);
            var wa = scr.WorkingArea;
            int m = Scale(6);
            wa.Inflate(-m, -m);
            try
            {
                var d = new APPBARDATA(); d.cbSize = Marshal.SizeOf(typeof(APPBARDATA));
                long state = SHAppBarMessage(4, ref d).ToInt64();               // ABM_GETSTATE
                if ((state & 1) != 0 && SHAppBarMessage(5, ref d) != IntPtr.Zero)   // ABM_AUTOHIDE · ABM_GETTASKBARPOS
                {
                    var tb = Rectangle.FromLTRB(d.rc.Left, d.rc.Top, d.rc.Right, d.rc.Bottom);
                    var full = scr.Bounds;
                    if (Rectangle.Intersect(Rectangle.Inflate(tb, 4, 4), full) != Rectangle.Empty)
                    {
                        int th = d.uEdge == 0 || d.uEdge == 2 ? tb.Width : tb.Height;
                        if (th < Scale(24) || th > Scale(120)) th = Scale(48);
                        th += Scale(4);
                        if (d.uEdge == 0) { int l = Math.Max(wa.Left, full.Left + th); wa.Width -= l - wa.Left; wa.X = l; }
                        else if (d.uEdge == 1) { int t2 = Math.Max(wa.Top, full.Top + th); wa.Height -= t2 - wa.Top; wa.Y = t2; }
                        else if (d.uEdge == 2) wa.Width = Math.Min(wa.Width, full.Right - th - wa.Left);
                        else wa.Height = Math.Min(wa.Height, full.Bottom - th - wa.Top);
                    }
                }
            }
            catch { }
            return wa;
        }

        /// <summary>검색창 · 알림이 붙을 기준(로고 단추 자리)</summary>
        public Rectangle MainBounds { get { return new Rectangle(mainLoc, new Size(px, px)); } }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            HkFind = Native.RegisterHotKey(Handle, HK_FIND, 0x1 | 0x2 | 0x4000, (uint)Keys.F);
            HkCal = Native.RegisterHotKey(Handle, HK_CAL, 0x1 | 0x2 | 0x4000, (uint)Keys.D);
            HkSend = Native.RegisterHotKey(Handle, HK_SEND, 0x1 | 0x2 | 0x4000, (uint)Keys.S);
            HkLaw = Native.RegisterHotKey(Handle, HK_LAW, 0x1 | 0x2 | 0x4000, (uint)Keys.L);
            Render();
            Trace("ready main=" + C(new Rectangle(mainLoc, new Size(px, px))));
        }

        void OnDisplay(object sender, EventArgs e) { try { BeginInvoke(new Action(() => { Heal("display"); var t2 = new Timer { Interval = 1500 }; t2.Tick += (s2, e2) => { t2.Stop(); t2.Dispose(); Heal("display+1.5s"); }; t2.Start(); })); } catch { } }
        void OnPower(object sender, Microsoft.Win32.PowerModeChangedEventArgs e) { if (e.Mode == Microsoft.Win32.PowerModes.Resume) OnDisplay(sender, e); }
        void OnSession(object sender, Microsoft.Win32.SessionSwitchEventArgs e) { if (e.Reason == Microsoft.Win32.SessionSwitchReason.SessionUnlock || e.Reason == Microsoft.Win32.SessionSwitchReason.ConsoleConnect || e.Reason == Microsoft.Win32.SessionSwitchReason.RemoteConnect) OnDisplay(sender, e); }

        /// <summary>단추가 늘 보이게: 숨겨졌으면 다시 보이고, 화면(모니터) 밖에 있으면 가장 가까운 화면 안으로(저장한 자리는 그대로 — 모니터를 다시 꽂으면 다음 켤 때 제자리),
        /// 창이 단추 자리와 어긋났으면 다시 그리고, 다른 「맨 위」 창에 가려지지 않게 올린다.</summary>
        public void Heal(string why)
        {
            if (IsDisposed || !IsHandleCreated || pressed || dragging) return;
            try
            {
                if (!Visible) { Trace("heal show (" + why + ")"); Show(); }
                var r = new Rectangle(mainLoc, new Size(px, px));
                bool on = false;
                foreach (var sc in Screen.AllScreens)
                {
                    var x = Rectangle.Intersect(sc.WorkingArea, r);
                    if (x.Width >= px * 2 / 3 && x.Height >= px * 2 / 3) { on = true; break; }
                }
                if (!on)
                {
                    if (expanded) { anim.Stop(); expanded = false; t = 0; outside.Stop(); }
                    var old = mainLoc;
                    mainLoc = Clamp(mainLoc);
                    Trace("heal offscreen (" + why + ") " + old.X + "," + old.Y + " -> " + mainLoc.X + "," + mainLoc.Y);
                    Render();
                }
                else if (!expanded && t <= 0)
                {
                    RECT wr;
                    if (GetWindowRect(Handle, out wr) && (wr.Left != mainLoc.X || wr.Top != mainLoc.Y || wr.Right - wr.Left != px)) { Trace("heal redraw (" + why + ")"); Render(); }
                }
                KeepOnTop();
            }
            catch (Exception ex) { Trace("heal error " + ex.Message); }
        }

        /// <summary>시험용: 단추를 화면 밖으로 보내 놓기(--offscreen)</summary>
        public void PushOffscreen() { mainLoc = new Point(-5000, -5000); Render(); Trace("pushed offscreen"); }

        protected override void OnFormClosed(FormClosedEventArgs e)
        {
            try { Microsoft.Win32.SystemEvents.DisplaySettingsChanged -= OnDisplay; Microsoft.Win32.SystemEvents.PowerModeChanged -= OnPower; Microsoft.Win32.SystemEvents.SessionSwitch -= OnSession; } catch { }
            foreach (int id in new[] { HK_FIND, HK_CAL, HK_SEND, HK_LAW }) Native.UnregisterHotKey(Handle, id);
            base.OnFormClosed(e);
        }

        protected override void WndProc(ref Message m)
        {
            if (m.Msg == 0x0312)
            {
                int id = m.WParam.ToInt32();
                if (id == HK_FIND) { host.Find.ShowSearch(); return; }
                if (id == HK_CAL) { host.Plan.ToggleMain(host.Plan.MainActive); return; }
                if (id == HK_SEND) { host.OpenSend(Center); return; }
                if (id == HK_LAW) { host.ShowLaw(); return; }
            }
            base.WndProc(ref m);
        }

        // ── 펼치기 · 접기 ────────────────────────────────
        bool Up { get { var wa = Screen.FromPoint(new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2)).WorkingArea; return mainLoc.Y + px / 2 > wa.Top + wa.Height / 2; } }
        bool LabelLeft { get { var wa = Screen.FromPoint(new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2)).WorkingArea; return mainLoc.X + px / 2 > wa.Left + wa.Width / 2; } }

        /// <summary>펼쳤을 때의 창 크기 · 자리를 정한다(로고 단추는 화면에서 같은 자리).
        /// 다섯 단추를 화면 가운데 쪽으로 부채꼴(호)로 놓는다 — 세로 한 줄이면 화면 가운데 높이에서 위아래 어디로도 다 들어가지 않는다.
        /// 단추끼리 겹치지 않게 반지름을 정하고, 화면 밖으로 나가면 방향을 조금씩 돌려 다 들어가는 곳을 찾는다.</summary>
        void LayoutExpanded()
        {
            int sat = Sat, gap = Gap, pad = Scale(10);
            var c0 = new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2);
            var sa = SafeArea(c0);
            sa.Inflate(Scale(4), Scale(4));          // SafeArea 는 이미 여백을 뺐다 — 펼친 단추는 조금 더 가장자리까지
            var scr = Screen.FromPoint(c0).WorkingArea;
            double aim = Math.Atan2((scr.Top + scr.Height / 2) - c0.Y, (scr.Left + scr.Width / 2) - c0.X);
            Point[] best = null;
            foreach (double spreadDeg in new[] { 110.0, 96.0, 84.0, 140.0, 170.0 })
            {
                double spread = spreadDeg * Math.PI / 180, step = spread / (N - 1);
                double R = Math.Max(px / 2 + gap + sat / 2, (sat + gap * 0.9) / (2 * Math.Sin(step / 2)));
                for (int turn = 0; turn <= 36 && best == null; turn++)
                {
                    double off = (turn % 2 == 1 ? 1 : -1) * ((turn + 1) / 2) * (5 * Math.PI / 180);
                    double mid = aim + off;
                    var cs = new Point[N + 1];
                    bool ok = true;
                    for (int i = 1; i <= N; i++)
                    {
                        double ang = mid - spread / 2 + step * (i - 1);
                        cs[i] = new Point(c0.X + (int)Math.Round(Math.Cos(ang) * R), c0.Y + (int)Math.Round(Math.Sin(ang) * R));
                        if (cs[i].X - sat / 2 < sa.Left || cs[i].X + sat / 2 > sa.Right || cs[i].Y - sat / 2 < sa.Top || cs[i].Y + sat / 2 > sa.Bottom) { ok = false; break; }
                    }
                    if (ok) best = cs;
                }
                if (best != null) break;
            }
            if (best == null)
            {
                // 화면이 아주 작을 때: 가운데 쪽으로 그냥 펼치고 화면 안으로 밀어 넣는다
                best = new Point[N + 1];
                double R = px / 2 + gap + sat;
                for (int i = 1; i <= N; i++)
                {
                    double ang = aim - Math.PI / 2 + Math.PI * (i - 1) / (N - 1);
                    best[i] = new Point(Math.Max(sa.Left + sat / 2, Math.Min(sa.Right - sat / 2, c0.X + (int)(Math.Cos(ang) * R))),
                                        Math.Max(sa.Top + sat / 2, Math.Min(sa.Bottom - sat / 2, c0.Y + (int)(Math.Sin(ang) * R))));
                }
            }
            // 순서: 위쪽(같으면 왼쪽) 끝에서부터 1 · 2 · 3 … (어디에 두어도 파일 찾기가 맨 위 쪽)
            var ends = new[] { best[1], best[N] };
            if (best[N].Y < best[1].Y - 2 || (Math.Abs(best[N].Y - best[1].Y) <= 2 && best[N].X < best[1].X)) Array.Reverse(best, 1, N);
            var main = new Rectangle(mainLoc, new Size(px, px));
            var rects = new Rectangle[N + 1];
            rects[0] = main;
            var u = main;
            for (int i = 1; i <= N; i++) { rects[i] = new Rectangle(best[i].X - sat / 2, best[i].Y - sat / 2, sat, sat); u = Rectangle.Union(u, rects[i]); }
            u.Inflate(pad, pad);
            win = u;
            for (int i = 0; i <= N; i++)
            {
                itemR[i] = new Rectangle(rects[i].X - u.X, rects[i].Y - u.Y, rects[i].Width, rects[i].Height);
                if (i > 0) labelR[i] = new Rectangle(itemR[i].X + itemR[i].Width / 2, itemR[i].Y + itemR[i].Height / 2, 0, 0);
            }
        }

        public void SetExpanded(bool on)
        {
            if (on == expanded) return;
            expanded = on;
            lastToggleTick = Environment.TickCount;
            HideTip();
            if (on)
            {
                LayoutExpanded();
                hover = -1;
                idleSince = Environment.TickCount;
                MouseDownSinceLast();          // 펼친 그 누름은 비운다
                outside.Start();
                Activate();
                TraceLayout();
                ringStart = Environment.TickCount;
            }
            else ringStart = -1;               // 접을 때는 고리 없음
            Trace(on ? "expand" : "collapse");
            anim.Start();
        }

        public void Toggle() { SetExpanded(!expanded); }
        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape && expanded) { SetExpanded(false); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        void Step()
        {
            float target = expanded ? 1f : 0f;
            float speed = 0.085f;             // 3.20: 0.11 → 0.085 — 단추가 고리를 따라 나오도록 조금 천천히(누를 수 있게 되는 때 t ≥ 0.3 은 약 60ms 그대로 빠름)
            bool was = t == target;
            if (!was)
            {
                t += expanded ? speed : -speed * 1.6f;     // 접기는 지금처럼 빠르게
                if ((expanded && t >= 1) || (!expanded && t <= 0)) { t = target; Trace("anim done t=" + t + " win=" + WinRect()); }
            }
            if (!expanded && t <= 0) { win = new Rectangle(mainLoc, new Size(px, px)); itemR[0] = new Rectangle(0, 0, px, px); ringStart = -1; }
            if (t == target && RingP() < 0) { anim.Stop(); if (expanded) Trace("ring done"); }
            else if (RingFreeze > 0 && expanded && ringStart != -1 && Environment.TickCount - ringStart >= RingFreeze) { anim.Stop(); Trace("ring frozen t=" + t); }   // 시험 화면용: 중간에서 멈춤
            Render();
        }

        /// <summary>빛 고리의 진행 0~1(없거나 끝났으면 -1)</summary>
        float RingP()
        {
            if (ringStart == -1 || !expanded) return -1;
            int e = Environment.TickCount - ringStart;
            if (RingFreeze > 0 && e >= RingFreeze) return RingFreeze / (float)RingMs;
            if (e < 0 || e >= RingMs) { ringStart = -1; return -1; }
            return e / (float)RingMs;
        }

        /// <summary>펼칠 때 한 번: 로고 둘레에서 가는 하늘색 고리가 바깥으로 퍼지며 옅어진다.
        /// 그리기만 한다(누르는 자리 · 창 크기는 그대로). 창 끝에 닿는 쪽은 잘리지 않고 부드럽게 사라지게 조각마다 옅게 한다.</summary>
        void DrawRing(Graphics g)
        {
            float p = RingP();
            if (p < 0) return;
            try
            {
                var m = itemR[0];
                float cx = m.X + m.Width / 2f, cy = m.Y + m.Height / 2f;
                float r0 = m.Width * 0.40f;
                float far = 0;
                for (int i = 1; i <= N; i++)
                {
                    float dx = itemR[i].X + itemR[i].Width / 2f - cx, dy = itemR[i].Y + itemR[i].Height / 2f - cy;
                    far = Math.Max(far, (float)Math.Sqrt(dx * dx + dy * dy));
                }
                float r1 = far + Sat * 0.62f;                     // 단추 바깥까지 지나가 사라짐
                float rad = r0 + (r1 - r0) * Ease(p);
                float fade = (float)Math.Pow(1 - p, 1.4);
                float w = Math.Max(1.2f, px * 0.028f * (1 - 0.5f * p));
                float margin = w + Scale(2), soft = Scale(14);
                const int SEG = 90;
                float stepDeg = 360f / SEG;
                using (var pen = new Pen(Color.Transparent, w))
                    for (int k = 0; k < SEG; k++)
                    {
                        double a = (k + 0.5) * stepDeg * Math.PI / 180;
                        double ca = Math.Cos(a), sa = Math.Sin(a);
                        // 이 방향으로 창 끝까지의 거리
                        double edge = double.MaxValue;
                        if (ca > 1e-6) edge = Math.Min(edge, (win.Width - cx) / ca); else if (ca < -1e-6) edge = Math.Min(edge, -cx / ca);
                        if (sa > 1e-6) edge = Math.Min(edge, (win.Height - cy) / sa); else if (sa < -1e-6) edge = Math.Min(edge, -cy / sa);
                        double room = edge - rad - margin;
                        if (room <= 0) continue;
                        float f = (float)Math.Min(1, room / soft);
                        int alpha = (int)(210 * fade * f);
                        if (alpha < 3) continue;
                        pen.Color = Color.FromArgb(alpha, Theme.Cyan);
                        g.DrawArc(pen, cx - rad, cy - rad, rad * 2, rad * 2, k * stepDeg - 0.35f, stepDeg + 0.7f);
                    }
            }
            catch (Exception ex) { ringStart = -1; try { Program.LogError(ex, false); } catch { } }
        }

        // ── 그리기 ───────────────────────────────────────
        public void Render()
        {
            if (!IsHandleCreated || IsDisposed) return;
            // 펼치기 시작한 순간(t=0)에 다른 이유로 다시 그리면 창이 작은 크기로 되돌아가
            // 펼친 단추가 보이지도 눌리지도 않던 문제(「가끔 안 눌림」의 주원인) — 접힌 상태일 때만 줄인다
            if (!expanded && t <= 0) { win = new Rectangle(mainLoc, new Size(px, px)); itemR[0] = new Rectangle(0, 0, px, px); }
            if (host.Busy && !busyTimer.Enabled) busyTimer.Start();
            using (var bmp = new Bitmap(win.Width, win.Height, PixelFormat.Format32bppArgb))
            {
                using (var g = Graphics.FromImage(bmp))
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                    g.PixelOffsetMode = PixelOffsetMode.HighQuality;
                    g.TextRenderingHint = TextRenderingHint.AntiAliasGridFit;
                    g.Clear(Color.Transparent);
                    // 눈에 안 보이는 「누름 판」(알파 1): 투명한 틈으로 클릭이 뒤로 빠져나가지 않게
                    using (var pad = new SolidBrush(Color.FromArgb(1, 0, 0, 0)))
                    {
                        if (t > 0) g.FillRectangle(pad, 0, 0, win.Width, win.Height);
                        else g.FillEllipse(pad, itemR[0].X - 1, itemR[0].Y - 1, itemR[0].Width + 2, itemR[0].Height + 2);
                    }
                    if (t > 0) DrawRing(g);
                    if (t > 0) DrawItems(g);
                    DrawMain(g, itemR[0]);
                }
                Native.SetLayeredBitmap(Handle, bmp, win.X, win.Y);
            }
        }

        static float Ease(float x) { x = Math.Max(0, Math.Min(1, x)); return 1 - (float)Math.Pow(1 - x, 3); }

        void DrawItems(Graphics g)
        {
            var c0 = new PointF(itemR[0].X + itemR[0].Width / 2f, itemR[0].Y + itemR[0].Height / 2f);
            for (int i = N; i >= 1; i--)
            {
                // 하나씩 차례로(주르륵)
                float local = Ease((t - (i - 1) * 0.12f) / 0.64f);   // 3.20: 0.09 → 0.12 — 고리를 따라 하나씩 조금 늦게
                if (local <= 0) continue;
                var r = itemR[i];
                var c = new PointF(r.X + r.Width / 2f, r.Y + r.Height / 2f);
                float cx = c0.X + (c.X - c0.X) * local, cy = c0.Y + (c.Y - c0.Y) * local;
                float sc = 0.55f + 0.45f * local * (hover == i ? 1.06f : 1f);
                float d = r.Width * sc;
                var rr = new RectangleF(cx - d / 2, cy - d / 2, d, d);
                int alpha = (int)(255 * Math.Min(1, local * 1.4f));
                // 그림자
                for (int k = 3; k >= 1; k--)
                {
                    float grow = d * 0.03f * k;
                    using (var sh = new SolidBrush(Color.FromArgb(alpha * 18 / 255, 0, 0, 0)))
                        g.FillEllipse(sh, rr.X - grow, rr.Y - grow + d * 0.06f, rr.Width + grow * 2, rr.Height + grow * 2);
                }
                if (hover == i)
                    for (int k = 3; k >= 1; k--)
                    {
                        float grow = d * 0.03f * k;
                        using (var gl = new SolidBrush(Color.FromArgb(30, Theme.Cyan)))
                            g.FillEllipse(gl, rr.X - grow, rr.Y - grow, rr.Width + grow * 2, rr.Height + grow * 2);
                    }
                DrawImage(g, imgs[i], rr, alpha);
                if (i == 1 && host.Find.Scanning)
                    using (var arc = new Pen(Color.FromArgb(alpha, Theme.Orange), Math.Max(2f, d * 0.045f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                        g.DrawArc(arc, rr.X + d * 0.03f, rr.Y + d * 0.03f, d * 0.94f, d * 0.94f, (Environment.TickCount / 5) % 360, 90);
                if (i == 2) DrawCalFace(g, rr, alpha);
                // 이름표
                float la = ShowLabels ? Math.Max(0, (local - 0.55f) / 0.45f) : 0;
                if (la > 0)
                {
                    var lr = labelR[i];
                    int a2 = (int)(255 * la);
                    bool left = lr.X < r.X;
                    float slide = (1 - la) * Scale(10) * (left ? 1 : -1);
                    var lrf = new RectangleF(lr.X + slide, lr.Y, lr.Width, lr.Height);
                    using (var p = Theme.Round(lrf, lr.Height / 2f))
                    {
                        using (var b = new SolidBrush(Color.FromArgb(a2 * 235 / 255, hover == i ? Theme.Hex("173064") : Theme.Hex("0C1938")))) g.FillPath(b, p);
                        using (var pen = new Pen(Color.FromArgb(a2 * (hover == i ? 200 : 110) / 255, hover == i ? Theme.Cyan : Theme.Line))) g.DrawPath(pen, p);
                    }
                    using (var b = new SolidBrush(Color.FromArgb(a2, Theme.Text)))
                        g.DrawString(Names[i], fLabel, b, lrf.X + Scale(11), lrf.Y + (lrf.Height - fLabel.GetHeight(g)) / 2f);
                    float nw = g.MeasureString(Names[i], fLabel).Width;
                    using (var b = new SolidBrush(Color.FromArgb(a2, Theme.Dim)))
                        g.DrawString(Keys_[i], fKey, b, lrf.X + Scale(11) + nw, lrf.Y + (lrf.Height - fKey.GetHeight(g)) / 2f + Scale(1));
                }
            }
        }

        static void DrawImage(Graphics g, Image img, RectangleF r, int alpha)
        {
            if (alpha >= 255) { g.DrawImage(img, r); return; }
            using (var ia = new ImageAttributes())
            {
                var cm = new ColorMatrix { Matrix33 = alpha / 255f };
                ia.SetColorMatrix(cm);
                g.DrawImage(img, Rectangle.Round(r), 0, 0, img.Width, img.Height, GraphicsUnit.Pixel, ia);
            }
        }

        /// <summary>달력 구슬 위에 오늘 날짜 · 남은 일정 수</summary>
        void DrawCalFace(Graphics g, RectangleF r, int alpha)
        {
            // make_icons.py 의 PAGE = (0.25, 0.27, 0.75, 0.75), HEAD = 0.30
            var page = new RectangleF(r.X + r.Width * 0.25f, r.Y + r.Height * 0.27f, r.Width * 0.50f, r.Height * 0.48f);
            var head = new RectangleF(page.X, page.Y, page.Width, page.Height * 0.30f);
            var body = new RectangleF(page.X, head.Bottom, page.Width, page.Height - head.Height);
            var today = DateTime.Today;
            using (var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
            {
                if (r.Width >= Scale(80))      // 작은 단추에서는 「12월」 글자가 뭉개져 날짜 숫자만
                using (var f = new Font("Malgun Gothic", Math.Max(5f, r.Width * 0.085f), FontStyle.Bold, GraphicsUnit.Pixel))
                using (var b = new SolidBrush(Color.FromArgb(alpha, Color.White)))
                    g.DrawString(today.Month + "월", f, b, new RectangleF(head.X, head.Y + r.Height * 0.006f, head.Width, head.Height), sf);
                using (var f = new Font("Segoe UI", Math.Max(6f, r.Width * 0.20f), FontStyle.Bold, GraphicsUnit.Pixel))
                using (var b = new SolidBrush(Color.FromArgb(alpha, Theme.Bg)))
                    g.DrawString(today.Day.ToString(), f, b, new RectangleF(body.X, body.Y + r.Height * 0.005f, body.Width, body.Height), sf);
            }
            int n = host.Plan.TodayLeft;
            if (n > 0) Badge(g, new RectangleF(r.Right - r.Width * 0.30f, r.Y, r.Width * 0.30f, r.Width * 0.30f), n > 9 ? "9+" : n.ToString(), alpha);
        }

        void Badge(Graphics g, RectangleF br, string text, int alpha)
        {
            using (var b = new LinearGradientBrush(br, Color.FromArgb(alpha, Theme.Hex("FF9A55")), Color.FromArgb(alpha, Theme.Hex("E2621C")), 90f)) g.FillEllipse(b, br);
            using (var pen = new Pen(Color.FromArgb(alpha, Theme.Bg2), Math.Max(1.5f, br.Width * 0.09f))) g.DrawEllipse(pen, br);
            using (var f = new Font("Segoe UI", Math.Max(6f, br.Width * (text.Length > 1 ? 0.42f : 0.55f)), FontStyle.Bold, GraphicsUnit.Pixel))
            using (var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
            using (var b = new SolidBrush(Color.FromArgb(alpha, Color.White)))
                g.DrawString(text, f, b, new RectangleF(br.X, br.Y + br.Height * 0.03f, br.Width, br.Height), sf);
        }

        void DrawMain(Graphics g, Rectangle r)
        {
            int d = r.Width;
            float pad = d * 0.10f;
            var body = new RectangleF(r.X + pad, r.Y + pad, d - pad * 2, d - pad * 2);
            for (int i = 4; i >= 1; i--)
            {
                float grow = d * 0.018f * i;
                using (var sh = new SolidBrush(Color.FromArgb(14, 0, 0, 0)))
                    g.FillEllipse(sh, body.X - grow, body.Y - grow + d * 0.035f, body.Width + grow * 2, body.Height + grow * 2);
            }
            bool hot = hover == 0 || expanded;
            if (hot)
                for (int i = 3; i >= 1; i--)
                {
                    float grow = d * 0.022f * i;
                    using (var gl = new SolidBrush(Color.FromArgb(expanded ? 34 : 26, Theme.Cyan)))
                        g.FillEllipse(gl, body.X - grow, body.Y - grow, body.Width + grow * 2, body.Height + grow * 2);
                }
            Theme.DrawLogo(g, body);
            using (var rim = new Pen(hot ? Color.FromArgb(220, Theme.Cyan) : Color.FromArgb(120, 255, 255, 255), Math.Max(1f, d * (hot ? 0.03f : 0.015f))))
                g.DrawEllipse(rim, body);
            if (host.Find.Scanning && t <= 0)
                using (var arc = new Pen(Theme.Orange, Math.Max(2f, d * 0.045f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                    g.DrawArc(arc, body.X + d * 0.01f, body.Y + d * 0.01f, body.Width - d * 0.02f, body.Height - d * 0.02f, (Environment.TickCount / 5) % 360, 90);
            // 접혀 있을 때: 오늘 남은 일정 수
            int n = host.Plan.TodayLeft;
            if (n > 0 && t < 0.5f)
                Badge(g, new RectangleF(r.Right - d * 0.32f, r.Y, d * 0.30f, d * 0.30f), n > 9 ? "9+" : n.ToString(), (int)(255 * (1 - t * 2)));
        }

        // ── 마우스 ───────────────────────────────────────
        /// <summary>누른 자리 → 0 로고 · 1 파일 찾기 · 2 업무 달력 · -1 빈 곳.
        /// 단추 · 이름표 · 그 사이 틈을 한 줄로 묶어 넉넉히 잡는다(가장자리 · 터치패드에서 빗나가지 않게).</summary>
        int HitAt(Point p)
        {
            {
                var r = itemR[0];
                var c = new Point(r.X + r.Width / 2, r.Y + r.Height / 2);
                int dx = p.X - c.X, dy = p.Y - c.Y, rad = r.Width / 2 + Scale(2);
                if (dx * dx + dy * dy <= rad * rad) return 0;
            }
            if (!expanded || t < 0.3f) return -1;          // 접혔거나 접히는 중 · 막 펼치기 시작
            int bestI = -1, bestD = int.MaxValue;
            for (int i = 1; i <= N; i++)
            {
                var r = itemR[i];
                var c = new Point(r.X + r.Width / 2, r.Y + r.Height / 2);
                int dx = p.X - c.X, dy = p.Y - c.Y, rad = r.Width / 2 + Scale(4);
                if (dx * dx + dy * dy <= rad * rad && dx * dx + dy * dy < bestD) { bestD = dx * dx + dy * dy; bestI = i; }
            }
            if (bestI > 0) return bestI;      // 이웃 단추와 넉넉한 테가 겹치는 곳은 더 가까운 단추
            for (int i = 1; i <= N; i++)
            {
                var r = itemR[i];
                var c = new Point(r.X + r.Width / 2, r.Y + r.Height / 2);
                int dx = p.X - c.X, dy = p.Y - c.Y, rad = r.Width / 2 + Scale(4);
                if (dx * dx + dy * dy <= rad * rad) return i;
                var row = Rectangle.Union(new Rectangle(r.X, c.Y - labelR[i].Height / 2, r.Width, labelR[i].Height), labelR[i]);
                row.Inflate(Scale(3), Scale(4));
                if (row.Contains(p)) return i;
            }
            return -1;
        }

        int DragLimit { get { return Math.Max(Scale(8), Math.Max(SystemInformation.DragSize.Width, SystemInformation.DragSize.Height)); } }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            if (pressed && downHit == 0)
            {
                var c = Cursor.Position;
                int dx = c.X - downScreen.X, dy = c.Y - downScreen.Y;
                // 살짝 흔들린 클릭은 끌기가 아니다(터치패드 · 떨림): 여유 8px 이상
                if (!dragging && (Math.Abs(dx) > DragLimit || Math.Abs(dy) > DragLimit))
                {
                    dragging = true; HideTip();
                    if (expanded) { expanded = false; anim.Stop(); t = 0; }
                }
                if (dragging) { mainLoc = new Point(downMain.X + dx, downMain.Y + dy); Render(); }
            }
            else if (pressed) { }
            else
            {
                int h = HitAt(e.Location);
                if (h != hover)
                {
                    hover = h; Render();
                    Cursor = h >= 0 ? Cursors.Hand : Cursors.Default;
                    HideTip();
                    if (h == 0 && !expanded) tipTimer.Start();
                }
            }
            base.OnMouseMove(e);
        }

        string TipText()
        {
            string s = Host.Title + "\n누르기: 파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기\n끌기: 옮기기 · 오른쪽 단추: 메뉴";
            int n = host.Plan.TodayLeft;
            if (n > 0) s += "\n오늘 남은 일정 " + n + "건";
            if (host.Find.Scanning) s += "\n파일 목록을 만드는 중…";
            return s;
        }

        protected override void OnMouseLeave(EventArgs e) { HideTip(); if (!pressed && hover != -1) { hover = -1; Render(); } base.OnMouseLeave(e); }

        /// <summary>도움말은 단추를 가리지 않게 화면 안쪽 옆에 띄운다(구석에서 도움말이 단추를 덮어 클릭을 먹던 문제)</summary>
        void ShowTip()
        {
            if (pressed || expanded || hover != 0 || !Visible) return;
            string text = TipText();
            var sz = TextRenderer.MeasureText(text, SystemFonts.StatusFont);
            sz = new Size(sz.Width + Scale(24), sz.Height + Scale(16));
            var wa = Screen.FromPoint(new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2)).WorkingArea;
            int x = LabelLeft ? mainLoc.X - sz.Width - Scale(10) : mainLoc.X + px + Scale(10);
            int y = Math.Max(wa.Top, Math.Min(wa.Bottom - sz.Height, mainLoc.Y + px / 2 - sz.Height / 2));
            tip.Show(text, this, x - win.X, y - win.Y, 6000);
            tipShown = true;
        }
        void HideTip() { tipTimer.Stop(); if (tipShown) { try { tip.Hide(this); } catch { } tipShown = false; } }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            HideTip();
            if (e.Button == MouseButtons.Left)
            {
                var mp = MsgPos();
                downHit = hover = HitAt(Local(mp));
                pressed = true; dragging = false;
                downScreen = Cursor.Position; downMain = mainLoc; downTick = Environment.TickCount;
                // 로고를 두 번 빨리 누르면(더블클릭) 펼쳤다가 바로 접히지 않게: 두 번째 누름은 무시
                // (펼치면 창 크기가 바뀌어 윈도우가 더블클릭으로 못 알아챌 수 있으므로 시간 · 거리로 직접 판단)
                ignoreUp = downHit == 0 && expanded && (e.Clicks >= 2 ||
                    (Environment.TickCount - lastClickToggleTick < SystemInformation.DoubleClickTime &&
                     Math.Abs(downScreen.X - lastClickPt.X) <= DragLimit && Math.Abs(downScreen.Y - lastClickPt.Y) <= DragLimit));
                Capture = true;
                Trace("down hit=" + downHit + " clicks=" + e.Clicks + " at=" + mp.X + "," + mp.Y + (mp != new Point(e.X + win.X, e.Y + win.Y) ? " (client " + (e.X + win.X) + "," + (e.Y + win.Y) + ")" : ""));
            }
            base.OnMouseDown(e);
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left && pressed)
            {
                pressed = false; Capture = false;
                if (dragging)
                {
                    var c = MsgPos();   // 손을 뗀 그 순간의 화면 자리(마지막 움직임이 늦게 와도 그대로)
                    mainLoc = new Point(downMain.X + c.X - downScreen.X, downMain.Y + c.Y - downScreen.Y);
                    EndDrag();
                }
                else if (ignoreUp) { ignoreUp = false; Trace("up ignored(double)"); }
                else
                {
                    // 누른 단추 기준으로 판단(떼는 순간 살짝 빗나가도 누른 단추가 눌린다)
                    int h = downHit;
                    int up = HitAt(Local(MsgPos()));
                    var c = Cursor.Position;
                    bool near = Math.Abs(c.X - downScreen.X) <= DragLimit * 2 && Math.Abs(c.Y - downScreen.Y) <= DragLimit * 2;
                    if (up != h && !near) h = up == -1 ? -1 : -2;   // 다른 단추로 끌고 가서 뗌 → 아무것도 안 함
                    Trace("up hit=" + h);
                    if (h == 0) { Toggle(); if (expanded) { lastClickToggleTick = Environment.TickCount; lastClickPt = downScreen; } }
                    else if (h >= 1 && h <= N) { SetExpanded(false); Open(h); }
                    else if (h == -1) SetExpanded(false);
                }
            }
            else if (e.Button == MouseButtons.Right)
            {
                miAuto.Checked = host.AutoStart;
                miAlarm.Checked = host.Plan.Alarms;
                miAll.Checked = host.Find.IncludeAll;
                string sz = host.Cfg.Get("size", "normal");
                miSmall.Checked = sz == "small"; miNormal.Checked = sz == "normal"; miLarge.Checked = sz == "large";
                menu.Show(Cursor.Position);
            }
            base.OnMouseUp(e);
        }

        void Open(int i)
        {
            Trace("open " + OpenNames[i]);
            if (TraceNoOpen) return;
            switch (i)
            {
                case 1: host.Find.ShowSearch(); break;
                case 2: host.Plan.ShowMain(); break;
                case 3: host.OpenSend(Center); break;
                case 4: host.ShowLaw(); break;
            }
        }

        void EndDrag()
        {
            dragging = false;
            mainLoc = Clamp(mainLoc);
            host.Cfg.Set("x", mainLoc.X); host.Cfg.Set("y", mainLoc.Y);
            Trace("drag end main=" + C(new Rectangle(mainLoc, new Size(px, px))));
            Render();
        }

        /// <summary>마우스를 놓친 경우(다른 창이 가로챔 등) 눌림 상태가 남아 다음 클릭이 안 먹던 문제 방지</summary>
        protected override void OnMouseCaptureChanged(EventArgs e)
        {
            if (pressed && !Capture)
            {
                pressed = false; ignoreUp = false;
                if (dragging) EndDrag();
                Trace("capture lost");
            }
            base.OnMouseCaptureChanged(e);
        }

        // ── 메뉴 ─────────────────────────────────────────
        void BuildMenu()
        {
            menu.Font = new Font("Malgun Gothic", 10f);
            menu.Items.Add("파일 찾기        Ctrl + Alt + F", null, (s, e) => host.Find.ShowSearch());
            menu.Items.Add("업무 달력        Ctrl + Alt + D", null, (s, e) => host.Plan.ShowMain());
            menu.Items.Add("파일 주고받기    Ctrl + Alt + S", null, (s, e) => host.OpenSend(Center));
            menu.Items.Add("법령 찾기    Ctrl + Alt + L", null, (s, e) => host.ShowLaw());
            menu.Items.Add(new ToolStripSeparator());
            var find = new ToolStripMenuItem("파일 찾기 설정");
            find.DropDownItems.Add("파일 목록 새로 만들기", null, (s, e) => host.Find.StartScan(0));
            miAll = new ToolStripMenuItem("시스템 · 프로그램 · 숨김 폴더도 찾기", null, (s, e) =>
            {
                bool on = !host.Find.IncludeAll;
                if (on && MessageBox.Show("윈도우 · 프로그램 폴더와 숨김 파일까지 넣습니다.\n결과가 많아지고 목록을 새로 만드는 데 시간이 더 걸립니다.\n\n계속할까요?",
                    Host.Title, MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
                host.Find.SetIncludeAll(on);
            });
            find.DropDownItems.Add(miAll);
            menu.Items.Add(find);
            var plan = new ToolStripMenuItem("업무 달력 설정");
            plan.DropDownItems.Add("오늘 일정 넣기", null, (s, e) => host.Plan.NewEventToday());
            plan.DropDownItems.Add("휴대폰 · 다른 PC 와 연결(구글 캘린더)…", null, (s, e) => host.Plan.OpenSetup());
            plan.DropDownItems.Add("새로 받기", null, (s, e) => host.Plan.Refresh(true));
            miAlarm = new ToolStripMenuItem("알림 (시작 10분 전 · 아침 요약)", null, (s, e) => host.Plan.Alarms = !host.Plan.Alarms);
            plan.DropDownItems.Add(miAlarm);
            menu.Items.Add(plan);
            menu.Items.Add(new ToolStripSeparator());
            var size = new ToolStripMenuItem("단추 크기");
            miSmall = new ToolStripMenuItem("작게", null, (s, e) => SetSize("small"));
            miNormal = new ToolStripMenuItem("보통", null, (s, e) => SetSize("normal"));
            miLarge = new ToolStripMenuItem("크게", null, (s, e) => SetSize("large"));
            size.DropDownItems.AddRange(new ToolStripItem[] { miSmall, miNormal, miLarge });
            menu.Items.Add(size);
            miAuto = new ToolStripMenuItem("윈도우 켤 때 자동 실행", null, (s, e) => host.AutoStart = !host.AutoStart);
            menu.Items.Add(miAuto);
            menu.Items.Add("바탕화면에 바로가기 만들기", null, (s, e) =>
            {
                try { Program.MakeDesktopShortcut(File.Exists(Program.InstallExe) ? Program.InstallExe : Application.ExecutablePath); MessageBox.Show("바탕화면에 「" + Host.Title + "」 바로가기를 만들었습니다.", Host.Title); }
                catch (Exception ex) { MessageBox.Show("바로가기를 만들지 못했습니다.\n" + ex.Message, Host.Title); }
            });
            menu.Items.Add("새 판 확인", null, (s, e) => Updater.Check(true));
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("정보 (판 " + Host.Version + ")", null, (s, e) => MessageBox.Show(
                Host.Title + " 판 " + Host.Version + "\n\n" +
                "· 로고 단추를 누르면 네 단추가 펼쳐집니다(위에서부터 파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기).\n" +
                "· 로고 단추는 끌어서 화면 어디로든 옮길 수 있습니다.\n" +
                "· 새 판이 나오면 저절로 바뀝니다(쓰는 중이면 손을 뗄 때까지 기다림).\n" +
                "· 단축키: 파일 찾기 Ctrl+Alt+F · 업무 달력 Ctrl+Alt+D · 파일 주고받기 Ctrl+Alt+S · 법령 찾기 Ctrl+Alt+L\n" +
                HotkeyNote() + "\n" +
                "파일 목록: " + QF.App.DataDir + "\n일정 · 설정: " + TP.App.DataDir, Host.Title));
            menu.Items.Add("끝내기", null, (s, e) => { Program.StopGuard("menu"); host.Quit(); });
            Theme.DarkMenu(menu);
        }

        string HotkeyNote()
        {
            var bad = new List<string>();
            if (!HkFind) bad.Add("F"); if (!HkCal) bad.Add("D"); if (!HkSend) bad.Add("S"); if (!HkLaw) bad.Add("L");
            return bad.Count == 0 ? "" : "  (다른 프로그램이 이미 쓰고 있어 안 되는 단축키: Ctrl+Alt+" + string.Join(", ", bad) + " — 단추로 여세요)\n";
        }

        void SetSize(string s)
        {
            host.Cfg.Set("size", s);
            var c = new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2);
            px = Scale(SizeFor(s));
            mainLoc = Clamp(new Point(c.X - px / 2, c.Y - px / 2));
            host.Cfg.Set("x", mainLoc.X); host.Cfg.Set("y", mainLoc.Y);
            expanded = false; t = 0;
            Render();
        }

        /// <summary>시험용: 펼친 모습을 그림 파일로</summary>
        public static void SaveSample(Host host, string file)
        {
            var d = new Dock(host);
            d.mainLoc = new Point(400, 400);
            d.LayoutExpanded(); d.t = 1; d.expanded = true; d.hover = 3;
            using (var bmp = new Bitmap(d.win.Width, d.win.Height, PixelFormat.Format32bppArgb))
            {
                using (var g = Graphics.FromImage(bmp))
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias; g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                    g.Clear(Theme.Bg2);
                    d.DrawItems(g); d.DrawMain(g, d.itemR[0]);
                }
                bmp.Save(file);
            }
        }
    }
}
