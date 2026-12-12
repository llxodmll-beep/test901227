// 화면 위에 떠 있는 동그란 검색 단추 — 끌어서 어디든 옮김, 누르면 검색창
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.IO;
using System.Reflection;
using System.Windows.Forms;

namespace QuickFind
{
    class FloatButton : Form
    {
        readonly App app;
        bool hover, pressed, dragging;
        Point downScreen, downLoc;
        int px;                                   // 단추 지름(화면 점)
        readonly ToolTip tip = new ToolTip();
        readonly ContextMenuStrip menu = new ContextMenuStrip();
        ToolStripMenuItem miAll, miAuto, miSmall, miNormal, miLarge;
        const int HOTKEY_ID = 7101;
        public bool HotkeyOk;

        public static readonly Color Navy = Color.FromArgb(31, 58, 95);
        public static readonly Color NavyHover = Color.FromArgb(46, 84, 135);
        public static readonly Color Accent = Color.FromArgb(232, 122, 46);

        public FloatButton(App app)
        {
            this.app = app;
            FormBorderStyle = FormBorderStyle.None;
            ShowInTaskbar = false;
            StartPosition = FormStartPosition.Manual;
            TopMost = true;
            Text = App.Title;
            px = Scale(SizeFor(app.Cfg.Get("size", "normal")));
            if (app.Scanning) anim.Start();
            Size = new Size(px, px);
            Location = StartLocation();
            BuildMenu();
            app.Changed += () => { anim.Enabled = app.Scanning; Render(); UpdateTip(); };
            anim.Tick += (s, e) => { if (!app.Scanning) { anim.Stop(); Render(); return; } spin = (spin + 9) % 360; Render(); };
            tip.InitialDelay = 400;
        }

        static int SizeFor(string s) { return s == "small" ? 52 : s == "large" ? 84 : 66; }

        public int Scale(int v)
        {
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) return (int)Math.Round(v * g.DpiX / 96f);
        }

        protected override CreateParams CreateParams
        {
            get
            {
                var cp = base.CreateParams;
                cp.ExStyle |= 0x80000 /*LAYERED*/ | 0x80 /*TOOLWINDOW: 작업 표시줄 · Alt+Tab 에 안 나옴*/ | 0x8 /*TOPMOST*/;
                return cp;
            }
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
            return new Point(wa.Right - px - Scale(24), wa.Bottom - px - Scale(96));
        }

        Point Clamp(Point p)
        {
            var wa = Screen.FromPoint(new Point(p.X + px / 2, p.Y + px / 2)).WorkingArea;
            return new Point(Math.Max(wa.Left, Math.Min(wa.Right - px, p.X)), Math.Max(wa.Top, Math.Min(wa.Bottom - px, p.Y)));
        }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            HotkeyOk = Native.RegisterHotKey(Handle, HOTKEY_ID, 0x1 /*Alt*/ | 0x2 /*Ctrl*/ | 0x4000 /*반복 안 함*/, (uint)Keys.F);
            Render();
            UpdateTip();
        }

        protected override void OnFormClosed(FormClosedEventArgs e)
        {
            Native.UnregisterHotKey(Handle, HOTKEY_ID);
            base.OnFormClosed(e);
        }

        protected override void WndProc(ref Message m)
        {
            if (m.Msg == 0x0312 && m.WParam.ToInt32() == HOTKEY_ID) { app.ShowSearch(); return; }
            base.WndProc(ref m);
        }

        // ── 그리기 ───────────────────────────────────────
        public void Render()
        {
            if (!IsHandleCreated) return;
            using (var bmp = Draw(px, hover || pressed, app.Scanning, spin))
                Native.SetLayeredBitmap(Handle, bmp, Left, Top);
        }

        public static string HotkeyText = "Ctrl + Alt + F";
        float spin;                              // 목록 만드는 중 도는 고리
        readonly Timer anim = new Timer { Interval = 40 };

        /// <summary>단추 그림: 남색 원 + TAE FIND 상징. 마우스를 올리면 청록 빛 고리, 목록을 만드는 중이면 주황 고리가 돈다.</summary>
        public static Bitmap Draw(int d, bool hot, bool busy, float spinDeg = 0)
        {
            var bmp = new Bitmap(d, d, PixelFormat.Format32bppArgb);
            using (var g = Graphics.FromImage(bmp))
            {
                g.SmoothingMode = SmoothingMode.AntiAlias;
                g.Clear(Color.Transparent);
                float pad = d * 0.10f;
                var body = new RectangleF(pad, pad, d - pad * 2, d - pad * 2);
                // 그림자 (부드럽게 여러 겹)
                for (int i = 4; i >= 1; i--)
                {
                    float grow = d * 0.018f * i;
                    using (var sh = new SolidBrush(Color.FromArgb(14, 0, 0, 0)))
                        g.FillEllipse(sh, body.X - grow, body.Y - grow + d * 0.035f, body.Width + grow * 2, body.Height + grow * 2);
                }
                // 빛 고리 (마우스를 올렸을 때)
                if (hot)
                    for (int i = 3; i >= 1; i--)
                    {
                        float grow = d * 0.022f * i;
                        using (var gl = new SolidBrush(Color.FromArgb(28, Theme.Cyan)))
                            g.FillEllipse(gl, body.X - grow, body.Y - grow, body.Width + grow * 2, body.Height + grow * 2);
                    }
                // 상징 (원) — 돋보기 부분을 조금 키워 가운데로
                var inner = new RectangleF(body.X - body.Width * 0.06f, body.Y - body.Height * 0.06f, body.Width * 1.12f, body.Height * 1.12f);
                using (var clip = new GraphicsPath())
                {
                    clip.AddEllipse(body);
                    using (var b = new LinearGradientBrush(new PointF(body.Left, body.Top), new PointF(body.Left + body.Width * 0.6f, body.Bottom), Theme.MarkTop, Theme.MarkBottom))
                        g.FillEllipse(b, body);
                    var old = g.Clip; g.SetClip(clip);
                    DrawGlyph(g, inner);
                    g.Clip = old;
                }
                // 테두리
                using (var rim = new Pen(Color.FromArgb(hot ? 200 : 90, Theme.Cyan), Math.Max(1f, d * (hot ? 0.03f : 0.02f))))
                    g.DrawEllipse(rim, body);
                // 목록 만드는 중: 주황 고리가 돈다
                if (busy)
                    using (var arc = new Pen(Theme.Orange, Math.Max(2f, d * 0.045f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                        g.DrawArc(arc, body.X + d * 0.01f, body.Y + d * 0.01f, body.Width - d * 0.02f, body.Height - d * 0.02f, spinDeg, 90);
            }
            return bmp;
        }

        /// <summary>바탕 없이 돋보기 · 계단 · 손잡이만</summary>
        static void DrawGlyph(Graphics g, RectangleF r)
        {
            Func<float, float> X = v => r.Left + v * r.Width;
            Func<float, float> Y = v => r.Top + v * r.Height;
            float u = r.Width;
            using (var h = new Pen(Theme.Orange, u * 0.10f) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                g.DrawLine(h, X(0.60f), Y(0.60f), X(0.74f), Y(0.74f));
            float cx = X(0.45f), cy = Y(0.45f), rad = u * 0.235f - u * 0.036f;
            using (var ring = new Pen(Color.White, u * 0.072f)) g.DrawEllipse(ring, cx - rad, cy - rad, rad * 2, rad * 2);
            var steps = new[] { new PointF(0.300f, 0.478f), new PointF(0.400f, 0.410f), new PointF(0.500f, 0.342f) };
            for (int i = 0; i < 3; i++)
            {
                var sr = new RectangleF(X(steps[i].X), Y(steps[i].Y), u * 0.092f, u * 0.068f);
                using (var p = Theme.Round(sr, u * 0.02f))
                using (var b = new SolidBrush(i == 2 ? Theme.Cyan : Color.White)) g.FillPath(b, p);
            }
        }

        void UpdateTip()
        {
            var x = app.Index;
            string s = "TAE FIND · " + App.Title + "\n";
            if (app.Scanning) s += "파일 목록을 만드는 중… (" + app.ScanCount.ToString("N0") + "개)\n";
            else s += "파일 " + x.FileCount.ToString("N0") + "개 · 폴더 " + x.DirCount.ToString("N0") + "개\n";
            s += "누르기: 검색창 · 끌기: 옮기기 · 오른쪽 단추: 메뉴";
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
                if (dragging)
                {
                    Location = Clamp(Location);
                    app.Cfg.Set("x", Left); app.Cfg.Set("y", Top);
                }
                else app.ToggleSearch();
                dragging = false;
                Render();
            }
            else if (e.Button == MouseButtons.Right)
            {
                miAll.Checked = app.IncludeAll;
                miAuto.Checked = app.AutoStart;
                string sz = app.Cfg.Get("size", "normal");
                miSmall.Checked = sz == "small"; miNormal.Checked = sz == "normal"; miLarge.Checked = sz == "large";
                menu.Show(this, e.Location);
            }
            base.OnMouseUp(e);
        }

        // ── 메뉴 ─────────────────────────────────────────
        void BuildMenu()
        {
            menu.Font = new Font("Malgun Gothic", 10f);
            menu.ShowImageMargin = true;
            menu.Items.Add("검색창 열기   (Ctrl + Alt + F)", null, (s, e) => app.ShowSearch());
            menu.Items.Add("파일 목록 새로 만들기", null, (s, e) => app.StartScan(0));
            menu.Items.Add(new ToolStripSeparator());
            var size = new ToolStripMenuItem("단추 크기");
            miSmall = new ToolStripMenuItem("작게", null, (s, e) => SetSize("small"));
            miNormal = new ToolStripMenuItem("보통", null, (s, e) => SetSize("normal"));
            miLarge = new ToolStripMenuItem("크게", null, (s, e) => SetSize("large"));
            size.DropDownItems.AddRange(new ToolStripItem[] { miSmall, miNormal, miLarge });
            menu.Items.Add(size);
            miAll = new ToolStripMenuItem("시스템 · 프로그램 · 숨김 폴더도 찾기", null, (s, e) =>
            {
                bool on = !app.IncludeAll;
                if (on && MessageBox.Show("윈도우 · 프로그램 폴더와 숨김 파일까지 넣습니다.\n결과가 많아지고 목록을 새로 만드는 데 시간이 더 걸립니다.\n\n계속할까요?",
                    App.Title, MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
                app.SetIncludeAll(on);
            });
            menu.Items.Add(miAll);
            miAuto = new ToolStripMenuItem("윈도우 켤 때 자동 실행", null, (s, e) => app.AutoStart = !app.AutoStart);
            menu.Items.Add(miAuto);
            menu.Items.Add("바탕화면에 바로가기 만들기", null, (s, e) =>
            {
                try { Program.MakeDesktopShortcut(Application.ExecutablePath); MessageBox.Show("바탕화면에 「" + App.Title + "」 바로가기를 만들었습니다.", App.Title); }
                catch (Exception ex) { MessageBox.Show("바로가기를 만들지 못했습니다.\n" + ex.Message, App.Title); }
            });
            menu.Items.Add(new ToolStripSeparator());
            menu.Items.Add("정보 (판 " + App.Version + ")", null, (s, e) => MessageBox.Show(
                App.Title + " 판 " + App.Version + "\n\n· 동그란 단추를 누르면 검색창이 열립니다.\n· 단추는 끌어서 화면 어디로든 옮길 수 있습니다.\n· 초성으로도 찾습니다: ㄷㄹ → 드론\n· 띄어 쓴 낱말은 모두 들어간 이름만 찾습니다: 드론 계획\n\n파일 목록 위치: " + App.DataDir, App.Title));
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

        protected override void OnLocationChanged(EventArgs e)
        {
            base.OnLocationChanged(e);
        }
    }
}
