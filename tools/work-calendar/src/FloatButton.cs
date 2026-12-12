// 화면 위에 떠 있는 달력 단추 — 로고 + 오늘 날짜 달력장 + 남은 일정 개수. 끌어서 옮기고, 누르면 달력 창
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Drawing.Text;
using System.Windows.Forms;

namespace TaePlan
{
    class FloatButton : Form
    {
        readonly App app;
        bool hover, pressed, dragging, wasActive;
        Point downScreen, downLoc;
        int px;
        readonly ToolTip tip = new ToolTip();
        readonly ContextMenuStrip menu = new ContextMenuStrip();
        ToolStripMenuItem miAuto, miAlarm, miSmall, miNormal, miLarge;
        const int HOTKEY_ID = 7201;
        public bool HotkeyOk;
        public static string HotkeyText = "Ctrl + Alt + D";

        public FloatButton(App app)
        {
            this.app = app;
            FormBorderStyle = FormBorderStyle.None;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.Manual;
            TopMost = true;
            Text = App.Title;
            px = Scale(SizeFor(app.Cfg.Get("size", "normal")));
            Size = new Size(px, px);
            Location = StartLocation();
            BuildMenu();
            tip.InitialDelay = 400;
        }

        static int SizeFor(string s) { return s == "small" ? 56 : s == "large" ? 90 : 70; }

        public static int Scale(int v)
        {
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) return (int)Math.Round(v * g.DpiX / 96f);
        }

        protected override CreateParams CreateParams
        {
            get { var cp = base.CreateParams; cp.ExStyle |= 0x80000 | 0x80 | 0x8; return cp; }
        }

        Point StartLocation()
        {
            int x = app.Cfg.GetInt("x", int.MinValue), y = app.Cfg.GetInt("y", int.MinValue);
            if (x != int.MinValue)
            {
                var r = new Rectangle(x, y, px, px);
                foreach (var s in Screen.AllScreens) if (s.WorkingArea.IntersectsWith(r)) return Clamp(new Point(x, y));
            }
            var wa = Screen.PrimaryScreen.WorkingArea;
            // 빠른 파일 찾기 단추(오른쪽 아래)와 겹치지 않게 그 위에 둔다
            return new Point(wa.Right - px - Scale(22), wa.Bottom - px - Scale(186));
        }

        Point Clamp(Point p)
        {
            var wa = Screen.FromPoint(new Point(p.X + px / 2, p.Y + px / 2)).WorkingArea;
            return new Point(Math.Max(wa.Left, Math.Min(wa.Right - px, p.X)), Math.Max(wa.Top, Math.Min(wa.Bottom - px, p.Y)));
        }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            HotkeyOk = Native.RegisterHotKey(Handle, HOTKEY_ID, 0x1 | 0x2 | 0x4000, (uint)Keys.D);
            Render();
        }

        protected override void OnFormClosed(FormClosedEventArgs e) { Native.UnregisterHotKey(Handle, HOTKEY_ID); base.OnFormClosed(e); }

        protected override void WndProc(ref Message m)
        {
            if (m.Msg == 0x0312 && m.WParam.ToInt32() == HOTKEY_ID) { app.ToggleMain(app.MainActive); return; }
            base.WndProc(ref m);
        }

        // ── 그리기 ───────────────────────────────────────
        public void Render()
        {
            if (!IsHandleCreated || IsDisposed) return;
            int n = app.TodayLeft;
            using (var bmp = Draw(px, hover || pressed, app.Store.Busy, DateTime.Today, n, app.Store.LastError == null))
                Native.SetLayeredBitmap(Handle, bmp, Left, Top);
            UpdateTip(n);
        }

        /// <summary>단추: 입체 로고 원 + 오른쪽 아래 달력장(오늘 날짜) + 오른쪽 위 주황 숫자(오늘 남은 일정)</summary>
        public static Bitmap Draw(int d, bool hot, bool busy, DateTime today, int count, bool ok)
        {
            var bmp = new Bitmap(d, d, PixelFormat.Format32bppArgb);
            using (var g = Graphics.FromImage(bmp))
            {
                g.SmoothingMode = SmoothingMode.AntiAlias;
                g.TextRenderingHint = TextRenderingHint.AntiAliasGridFit;
                g.Clear(Color.Transparent);
                float pad = d * 0.08f;
                var body = new RectangleF(pad, pad, d * 0.80f, d * 0.80f);
                for (int i = 4; i >= 1; i--)
                {
                    float grow = d * 0.016f * i;
                    using (var sh = new SolidBrush(Color.FromArgb(14, 0, 0, 0)))
                        g.FillEllipse(sh, body.X - grow, body.Y - grow + d * 0.03f, body.Width + grow * 2, body.Height + grow * 2);
                }
                if (hot)
                    for (int i = 3; i >= 1; i--)
                    {
                        float grow = d * 0.02f * i;
                        using (var gl = new SolidBrush(Color.FromArgb(28, Theme.Cyan)))
                            g.FillEllipse(gl, body.X - grow, body.Y - grow, body.Width + grow * 2, body.Height + grow * 2);
                    }
                Theme.DrawLogo(g, body);
                using (var rim = new Pen(hot ? Color.FromArgb(220, Theme.Cyan) : Color.FromArgb(110, 255, 255, 255), Math.Max(1f, d * (hot ? 0.028f : 0.014f))))
                    g.DrawEllipse(rim, body);
                if (busy)
                    using (var arc = new Pen(Theme.Orange, Math.Max(2f, d * 0.04f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                        g.DrawArc(arc, body.X + d * 0.01f, body.Y + d * 0.01f, body.Width - d * 0.02f, body.Height - d * 0.02f, (Environment.TickCount / 6) % 360, 90);

                // 달력장(오른쪽 아래)
                float cw = d * 0.44f, ch = d * 0.42f;
                var page = new RectangleF(d - cw - d * 0.015f, d - ch - d * 0.015f, cw, ch);
                using (var sp = Theme.Round(new RectangleF(page.X, page.Y + d * 0.02f, page.Width, page.Height), d * 0.07f))
                using (var sb = new SolidBrush(Color.FromArgb(90, 0, 0, 0))) g.FillPath(sb, sp);
                using (var pp = Theme.Round(page, d * 0.07f))
                {
                    using (var lg = new LinearGradientBrush(page, Color.White, Theme.Hex("DCE6F7"), 90f)) g.FillPath(lg, pp);
                    var top = new RectangleF(page.X, page.Y, page.Width, page.Height * 0.30f);
                    var clip = g.Clip; g.SetClip(pp);
                    using (var tb = new LinearGradientBrush(top, Theme.Hex("FF9A55"), Theme.Hex("E8702A"), 90f)) g.FillRectangle(tb, top);
                    g.Clip = clip;
                    using (var pen = new Pen(Color.FromArgb(150, Theme.Bg2), Math.Max(1f, d * 0.012f))) g.DrawPath(pen, pp);
                    // 고리 두 개
                    using (var rb = new SolidBrush(Theme.Bg2))
                        foreach (float fx in new[] { 0.30f, 0.70f })
                            g.FillEllipse(rb, page.X + page.Width * fx - d * 0.018f, page.Y - d * 0.012f, d * 0.036f, d * 0.05f);
                    string mon = today.Month + "월";
                    using (var fm = new Font("Malgun Gothic", Math.Max(5f, d * 0.085f), FontStyle.Bold, GraphicsUnit.Pixel))
                    using (var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
                        g.DrawString(mon, fm, Brushes.White, new RectangleF(top.X, top.Y + d * 0.008f, top.Width, top.Height), sf);
                    using (var fd = new Font("Segoe UI", Math.Max(6f, d * 0.20f), FontStyle.Bold, GraphicsUnit.Pixel))
                    using (var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
                    using (var db = new SolidBrush(Theme.Bg))
                        g.DrawString(today.Day.ToString(), fd, db, new RectangleF(page.X, page.Y + page.Height * 0.28f, page.Width, page.Height * 0.72f), sf);
                }

                // 남은 일정 개수(오른쪽 위)
                if (count > 0 || !ok)
                {
                    string t = !ok ? "!" : count > 9 ? "9+" : count.ToString();
                    float bd = d * 0.30f;
                    var br = new RectangleF(d - bd - d * 0.01f, d * 0.01f, bd, bd);
                    using (var b = new LinearGradientBrush(br, Theme.Hex("FF9A55"), Theme.Hex("E2621C"), 90f)) g.FillEllipse(b, br);
                    using (var pen = new Pen(Theme.Bg2, Math.Max(1.5f, d * 0.025f))) g.DrawEllipse(pen, br);
                    using (var f = new Font("Segoe UI", Math.Max(6f, d * (t.Length > 1 ? 0.13f : 0.16f)), FontStyle.Bold, GraphicsUnit.Pixel))
                    using (var sf = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
                        g.DrawString(t, f, Brushes.White, new RectangleF(br.X, br.Y + d * 0.005f, br.Width, br.Height), sf);
                }
            }
            return bmp;
        }

        void UpdateTip(int n)
        {
            string s = "TAE PLAN · 업무 달력\n";
            if (!app.Connected) s += "이 PC 에만 저장 중 · 오늘 남은 일정 " + n + "건\n";
            else if (app.Store.LastError != null) s += "연결 안 됨 — 마지막으로 받은 일정을 보여 줍니다\n";
            else s += "오늘 남은 일정 " + n + "건\n";
            s += "누르기: 달력 · 끌기: 옮기기 · 오른쪽 단추: 메뉴";
            if (HotkeyOk) s += "\n단축키: " + HotkeyText;
            tip.SetToolTip(this, s);
        }

        // ── 마우스 ───────────────────────────────────────
        protected override void OnMouseEnter(EventArgs e) { hover = true; Render(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hover = false; Render(); base.OnMouseLeave(e); }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left)
            {
                wasActive = app.MainActive;
                pressed = true; dragging = false;
                downScreen = Cursor.Position; downLoc = Location;
                Capture = true;
            }
            base.OnMouseDown(e);
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            if (pressed)
            {
                var c = Cursor.Position;
                int dx = c.X - downScreen.X, dy = c.Y - downScreen.Y;
                if (!dragging && (Math.Abs(dx) > Scale(4) || Math.Abs(dy) > Scale(4))) dragging = true;
                if (dragging) Location = new Point(downLoc.X + dx, downLoc.Y + dy);
            }
            base.OnMouseMove(e);
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left && pressed)
            {
                pressed = false; Capture = false;
                if (dragging) { Location = Clamp(Location); app.Cfg.Set("x", Left); app.Cfg.Set("y", Top); }
                else app.ToggleMain(wasActive);
                dragging = false;
                Render();
            }
            else if (e.Button == MouseButtons.Right)
            {
                miAuto.Checked = app.AutoStart;
                miAlarm.Checked = app.Alarms;
                string sz = app.Cfg.Get("size", "normal");
                miSmall.Checked = sz == "small"; miNormal.Checked = sz == "normal"; miLarge.Checked = sz == "large";
                menu.Show(this, e.Location);
            }
            base.OnMouseUp(e);
        }

        protected override void OnMouseDoubleClick(MouseEventArgs e) { }

        // ── 메뉴 ─────────────────────────────────────────
        void BuildMenu()
        {
            menu.Font = new Font("Malgun Gothic", 10f);
            menu.Items.Add("달력 열기   (" + HotkeyText + ")", null, (s, e) => app.ShowMain());
            menu.Items.Add("오늘 일정 넣기", null, (s, e) => app.NewEventToday());
            menu.Items.Add("구글 캘린더에서 새로 받기", null, (s, e) => app.Refresh(true));
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("구글 캘린더 연결 · 다른 PC 연결", null, (s, e) => app.OpenSetup());
            miAlarm = new ToolStripMenuItem("알림 (시작 10분 전 · 아침 요약)", null, (s, e) => app.Alarms = !app.Alarms);
            menu.Items.Add(miAlarm);
            var size = new ToolStripMenuItem("단추 크기");
            miSmall = new ToolStripMenuItem("작게", null, (s, e) => SetSize("small"));
            miNormal = new ToolStripMenuItem("보통", null, (s, e) => SetSize("normal"));
            miLarge = new ToolStripMenuItem("크게", null, (s, e) => SetSize("large"));
            size.DropDownItems.AddRange(new ToolStripItem[] { miSmall, miNormal, miLarge });
            menu.Items.Add(size);
            miAuto = new ToolStripMenuItem("윈도우 켤 때 자동 실행", null, (s, e) => app.AutoStart = !app.AutoStart);
            menu.Items.Add(miAuto);
            menu.Items.Add("바탕화면에 바로가기 만들기", null, (s, e) =>
            {
                try { Program.MakeDesktopShortcut(Application.ExecutablePath); MessageBox.Show("바탕화면에 「" + App.Title + "」 바로가기를 만들었습니다.", App.Title); }
                catch (Exception ex) { MessageBox.Show("바로가기를 만들지 못했습니다.\n" + ex.Message, App.Title); }
            });
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("정보 (판 " + App.Version + ")", null, (s, e) => MessageBox.Show(
                "TAE PLAN · " + App.Title + " 판 " + App.Version + "\n\n· 일정은 구글 캘린더에 저장됩니다. 휴대폰 · 네이버 캘린더 · 다른 PC 에서 같은 일정을 봅니다.\n· 단추는 끌어서 어디로든 옮길 수 있습니다.\n· 한 줄 입력 예: 12/15 14시 드론 TF 회의 @3층\n\n설정 위치: " + App.DataDir, App.Title));
            menu.Items.Add("끝내기", null, (s, e) => app.Quit());
            Theme.DarkMenu(menu);
        }

        void SetSize(string s)
        {
            app.Cfg.Set("size", s);
            var c = new Point(Left + px / 2, Top + px / 2);
            px = Scale(SizeFor(s));
            Size = new Size(px, px);
            Location = Clamp(new Point(c.X - px / 2, c.Y - px / 2));
            app.Cfg.Set("x", Left); app.Cfg.Set("y", Top);
            Render();
        }
    }
}
