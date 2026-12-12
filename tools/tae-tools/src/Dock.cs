// 센터 로고 단추 하나 — 누르면 입체 단추(파일 찾기 · 업무 달력)가 주르륵 펼쳐진다. 끌어서 어디든 옮김.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Drawing.Text;
using System.IO;
using System.Reflection;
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
        int hover = -1;                          // 0 = 로고, 1 = 파일 찾기, 2 = 업무 달력
        bool pressed, dragging;
        Point downScreen, downMain;
        readonly Timer anim = new Timer { Interval = 15 };
        readonly Timer busyTimer = new Timer { Interval = 60 };
        readonly ToolTip tip = new ToolTip();
        readonly ContextMenuStrip menu = new ContextMenuStrip();
        ToolStripMenuItem miAuto, miAlarm, miAll, miSmall, miNormal, miLarge;
        const int HK_FIND = 7301, HK_CAL = 7302;
        public bool HkFind, HkCal;
        static Bitmap imgSearch, imgCal;
        Rectangle win;                           // 지금 창의 화면 위치 · 크기
        readonly Rectangle[] itemR = new Rectangle[3];   // 창 안에서 단추 자리(펼친 끝 기준)
        readonly Rectangle[] labelR = new Rectangle[3];
        static readonly string[] Names = { "", "파일 찾기", "업무 달력" };
        static readonly string[] Keys_ = { "", "Ctrl+Alt+F", "Ctrl+Alt+D" };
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
            if (imgSearch == null) { imgSearch = Res("dock-search.png"); imgCal = Res("dock-cal.png"); }
            anim.Tick += (s, e) => Step();
            busyTimer.Tick += (s, e) => { if (!host.Busy) busyTimer.Stop(); Render(); };
            BuildMenu();
            tip.InitialDelay = 500;
            Deactivate += (s, e) => { if (expanded && !pressed) SetExpanded(false); };
        }

        static Bitmap Res(string name)
        {
            using (var s = Assembly.GetExecutingAssembly().GetManifestResourceStream(name)) return new Bitmap(s);
        }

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
            var wa = Screen.FromPoint(new Point(p.X + px / 2, p.Y + px / 2)).WorkingArea;
            return new Point(Math.Max(wa.Left, Math.Min(wa.Right - px, p.X)), Math.Max(wa.Top, Math.Min(wa.Bottom - px, p.Y)));
        }

        /// <summary>검색창 · 알림이 붙을 기준(로고 단추 자리)</summary>
        public Rectangle MainBounds { get { return new Rectangle(mainLoc, new Size(px, px)); } }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            HkFind = Native.RegisterHotKey(Handle, HK_FIND, 0x1 | 0x2 | 0x4000, (uint)Keys.F);
            HkCal = Native.RegisterHotKey(Handle, HK_CAL, 0x1 | 0x2 | 0x4000, (uint)Keys.D);
            Render();
        }

        protected override void OnFormClosed(FormClosedEventArgs e)
        {
            Native.UnregisterHotKey(Handle, HK_FIND); Native.UnregisterHotKey(Handle, HK_CAL);
            base.OnFormClosed(e);
        }

        protected override void WndProc(ref Message m)
        {
            if (m.Msg == 0x0312)
            {
                int id = m.WParam.ToInt32();
                if (id == HK_FIND) { host.Find.ShowSearch(); return; }
                if (id == HK_CAL) { host.Plan.ToggleMain(host.Plan.MainActive); return; }
            }
            base.WndProc(ref m);
        }

        // ── 펼치기 · 접기 ────────────────────────────────
        bool Up { get { var wa = Screen.FromPoint(new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2)).WorkingArea; return mainLoc.Y + px / 2 > wa.Top + wa.Height / 2; } }
        bool LabelLeft { get { var wa = Screen.FromPoint(new Point(mainLoc.X + px / 2, mainLoc.Y + px / 2)).WorkingArea; return mainLoc.X + px / 2 > wa.Left + wa.Width / 2; } }

        /// <summary>펼쳤을 때의 창 크기 · 자리를 정한다(로고 단추는 화면에서 같은 자리)</summary>
        void LayoutExpanded()
        {
            int sat = Sat, gap = Gap, pad = Scale(10);
            int dir = Up ? -1 : 1;
            bool left = LabelLeft;
            var cs = new Point[3];
            var main = new Rectangle(mainLoc, new Size(px, px));
            cs[0] = new Point(main.X + px / 2, main.Y + px / 2);
            for (int i = 1; i <= 2; i++)
                cs[i] = new Point(cs[0].X, cs[0].Y + dir * (px / 2 + gap + sat / 2 + (i - 1) * (sat + gap)));
            var rects = new Rectangle[3];
            rects[0] = main;
            for (int i = 1; i <= 2; i++) rects[i] = new Rectangle(cs[i].X - sat / 2, cs[i].Y - sat / 2, sat, sat);
            // 이름표
            var lab = new Rectangle[3];
            using (var g = Graphics.FromHwnd(IntPtr.Zero))
                for (int i = 1; i <= 2; i++)
                {
                    int tw = TextRenderer.MeasureText(g, Names[i], fLabel).Width + TextRenderer.MeasureText(g, Keys_[i], fKey).Width + Scale(22);
                    int lh = Scale(30);
                    int lx = left ? rects[i].Left - Scale(10) - tw : rects[i].Right + Scale(10);
                    lab[i] = new Rectangle(lx, cs[i].Y - lh / 2, tw, lh);
                }
            var u = main;
            for (int i = 1; i <= 2; i++) { u = Rectangle.Union(u, rects[i]); u = Rectangle.Union(u, lab[i]); }
            u.Inflate(pad, pad);
            win = u;
            for (int i = 0; i <= 2; i++)
            {
                itemR[i] = new Rectangle(rects[i].X - u.X, rects[i].Y - u.Y, rects[i].Width, rects[i].Height);
                if (i > 0) labelR[i] = new Rectangle(lab[i].X - u.X, lab[i].Y - u.Y, lab[i].Width, lab[i].Height);
            }
        }

        public void SetExpanded(bool on)
        {
            if (on == expanded) return;
            expanded = on;
            if (on)
            {
                LayoutExpanded();
                hover = -1;
                Activate();
            }
            anim.Start();
        }

        public void Toggle() { SetExpanded(!expanded); }

        void Step()
        {
            float target = expanded ? 1f : 0f;
            float speed = 0.11f;
            t += expanded ? speed : -speed * 1.3f;
            if ((expanded && t >= 1) || (!expanded && t <= 0)) { t = target; anim.Stop(); }
            if (!expanded && t <= 0) { win = new Rectangle(mainLoc, new Size(px, px)); itemR[0] = new Rectangle(0, 0, px, px); }
            Render();
        }

        // ── 그리기 ───────────────────────────────────────
        public void Render()
        {
            if (!IsHandleCreated || IsDisposed) return;
            if (t <= 0) { win = new Rectangle(mainLoc, new Size(px, px)); itemR[0] = new Rectangle(0, 0, px, px); }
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
            for (int i = 2; i >= 1; i--)
            {
                // 하나씩 차례로(주르륵)
                float local = Ease((t - (i - 1) * 0.18f) / 0.82f);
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
                DrawImage(g, i == 1 ? imgSearch : imgCal, rr, alpha);
                if (i == 1 && host.Find.Scanning)
                    using (var arc = new Pen(Color.FromArgb(alpha, Theme.Orange), Math.Max(2f, d * 0.045f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                        g.DrawArc(arc, rr.X + d * 0.03f, rr.Y + d * 0.03f, d * 0.94f, d * 0.94f, (Environment.TickCount / 5) % 360, 90);
                if (i == 2) DrawCalFace(g, rr, alpha);
                // 이름표
                float la = Math.Max(0, (local - 0.55f) / 0.45f);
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
        int HitAt(Point p)
        {
            for (int i = 0; i <= 2; i++)
            {
                if (i > 0 && t < 0.6f) continue;
                var r = itemR[i];
                var c = new Point(r.X + r.Width / 2, r.Y + r.Height / 2);
                int dx = p.X - c.X, dy = p.Y - c.Y, rad = r.Width / 2;
                if (dx * dx + dy * dy <= rad * rad) return i;
                if (i > 0 && labelR[i].Contains(p)) return i;
            }
            return -1;
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            if (pressed && hover == 0)
            {
                var c = Cursor.Position;
                int dx = c.X - downScreen.X, dy = c.Y - downScreen.Y;
                if (!dragging && (Math.Abs(dx) > Scale(4) || Math.Abs(dy) > Scale(4)))
                {
                    dragging = true;
                    if (expanded) { expanded = false; anim.Stop(); t = 0; }
                }
                if (dragging) { mainLoc = new Point(downMain.X + dx, downMain.Y + dy); Render(); }
            }
            else
            {
                int h = HitAt(e.Location);
                if (h != hover)
                {
                    hover = h; Render();
                    Cursor = h >= 0 ? Cursors.Hand : Cursors.Default;
                    tip.SetToolTip(this, h == 0 ? TipText() : null);
                }
            }
            base.OnMouseMove(e);
        }

        string TipText()
        {
            string s = "TAE 업무 도구\n누르기: 파일 찾기 · 업무 달력 펼치기\n끌기: 옮기기 · 오른쪽 단추: 메뉴";
            int n = host.Plan.TodayLeft;
            if (n > 0) s += "\n오늘 남은 일정 " + n + "건";
            if (host.Find.Scanning) s += "\n파일 목록을 만드는 중…";
            return s;
        }

        protected override void OnMouseLeave(EventArgs e) { if (!pressed && hover != -1) { hover = -1; Render(); } base.OnMouseLeave(e); }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left)
            {
                hover = HitAt(e.Location);
                pressed = true; dragging = false;
                downScreen = Cursor.Position; downMain = mainLoc;
                Capture = true;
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
                    mainLoc = Clamp(mainLoc);
                    host.Cfg.Set("x", mainLoc.X); host.Cfg.Set("y", mainLoc.Y);
                    dragging = false;
                    Render();
                }
                else
                {
                    int h = HitAt(e.Location);
                    if (h == 0) Toggle();
                    else if (h == 1) { SetExpanded(false); host.Find.ShowSearch(); }
                    else if (h == 2) { SetExpanded(false); host.Plan.ShowMain(); }
                    else SetExpanded(false);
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

        // ── 메뉴 ─────────────────────────────────────────
        void BuildMenu()
        {
            menu.Font = new Font("Malgun Gothic", 10f);
            menu.Items.Add("파일 찾기        Ctrl + Alt + F", null, (s, e) => host.Find.ShowSearch());
            menu.Items.Add("업무 달력        Ctrl + Alt + D", null, (s, e) => host.Plan.ShowMain());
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
                try { Program.MakeDesktopShortcut(Application.ExecutablePath); MessageBox.Show("바탕화면에 「" + Host.Title + "」 바로가기를 만들었습니다.", Host.Title); }
                catch (Exception ex) { MessageBox.Show("바로가기를 만들지 못했습니다.\n" + ex.Message, Host.Title); }
            });
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("정보 (판 " + Host.Version + ")", null, (s, e) => MessageBox.Show(
                Host.Title + " 판 " + Host.Version + "\n\n" +
                "· 로고 단추를 누르면 「파일 찾기」 · 「업무 달력」 단추가 펼쳐집니다.\n" +
                "· 로고 단추는 끌어서 화면 어디로든 옮길 수 있습니다.\n" +
                "· 단축키: 파일 찾기 Ctrl + Alt + F · 업무 달력 Ctrl + Alt + D\n\n" +
                "파일 목록: " + QF.App.DataDir + "\n일정 · 설정: " + TP.App.DataDir, Host.Title));
            menu.Items.Add("끝내기", null, (s, e) => host.Quit());
            Theme.DarkMenu(menu);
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
            d.LayoutExpanded(); d.t = 1; d.expanded = true; d.hover = 2;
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
