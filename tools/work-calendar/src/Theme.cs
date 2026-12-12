// TAE FIND 모양: TAESTEP 과 같은 남색 · 청록 · 주황, 계단 상자 상징
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Runtime.InteropServices;
using System.Windows.Forms;

namespace TaePlan
{
    static class Theme
    {
        public static readonly Color Bg = Hex("0A1530");        // 바탕
        public static readonly Color Bg2 = Hex("060E22");       // 머리 · 아래 띠
        public static readonly Color Surface = Hex("12234A");   // 찾는 칸
        public static readonly Color Line = Hex("22386A");
        public static readonly Color Sel = Hex("173064");
        public static readonly Color Text = Hex("EAF1FF");
        public static readonly Color Muted = Hex("9FB1D3");
        public static readonly Color Dim = Hex("7186AD");
        public static readonly Color Cyan = Hex("5FD4FF");
        public static readonly Color Orange = Hex("FF8A3D");
        public static readonly Color MarkTop = Hex("1A3668");
        public static readonly Color MarkBottom = Hex("050C1F");

        static Bitmap logo;
        /// <summary>지휘역량강화센터 패치 (exe 안에 넣어 둔 logo.png)</summary>
        public static Bitmap Logo
        {
            get
            {
                if (logo == null)
                {
                    try
                    {
                        using (var st = typeof(Theme).Assembly.GetManifestResourceStream("logo.png"))
                            if (st != null) logo = new Bitmap(st);
                    }
                    catch { }
                }
                return logo;
            }
        }

        /// <summary>로고를 원 안에 그린다(없으면 예전 상징)</summary>
        public static void DrawLogo(Graphics g, RectangleF r)
        {
            var lg = Logo;
            if (lg == null) { DrawMark(g, r, true); return; }
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.InterpolationMode = InterpolationMode.HighQualityBicubic;
            g.PixelOffsetMode = PixelOffsetMode.HighQuality;
            g.DrawImage(lg, r);
        }

        public static Color Hex(string h)
        {
            return Color.FromArgb(Convert.ToInt32(h.Substring(0, 2), 16), Convert.ToInt32(h.Substring(2, 2), 16), Convert.ToInt32(h.Substring(4, 2), 16));
        }

        public static GraphicsPath Round(RectangleF r, float rad)
        {
            var p = new GraphicsPath();
            float d = Math.Min(rad * 2, Math.Min(r.Width, r.Height));
            if (d <= 0) { p.AddRectangle(r); return p; }
            p.AddArc(r.X, r.Y, d, d, 180, 90);
            p.AddArc(r.Right - d, r.Y, d, d, 270, 90);
            p.AddArc(r.Right - d, r.Bottom - d, d, d, 0, 90);
            p.AddArc(r.X, r.Bottom - d, d, d, 90, 90);
            p.CloseFigure();
            return p;
        }

        /// <summary>상징 그리기: 바탕(둥근 사각 또는 원) + 흰 돋보기 + 계단 상자 3개 + 주황 손잡이</summary>
        public static void DrawMark(Graphics g, RectangleF r, bool circle)
        {
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var path = circle ? Ellipse(r) : Round(r, r.Width * 0.23f))
            using (var b = new LinearGradientBrush(new PointF(r.Left, r.Top), new PointF(r.Left + r.Width * 0.6f, r.Bottom), MarkTop, MarkBottom))
                g.FillPath(b, path);
            Func<float, float> X = v => r.Left + v * r.Width;
            Func<float, float> Y = v => r.Top + v * r.Height;
            float u = r.Width;
            using (var h = new Pen(Orange, u * 0.095f) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                g.DrawLine(h, X(0.60f), Y(0.60f), X(0.765f), Y(0.765f));
            float cx = X(0.44f), cy = Y(0.44f), rad = u * 0.225f - u * 0.034f;
            using (var ring = new Pen(Color.White, u * 0.068f))
                g.DrawEllipse(ring, cx - rad, cy - rad, rad * 2, rad * 2);
            var steps = new[] { new PointF(0.292f, 0.468f), new PointF(0.392f, 0.400f), new PointF(0.492f, 0.332f) };
            for (int i = 0; i < 3; i++)
            {
                var sr = new RectangleF(X(steps[i].X), Y(steps[i].Y), u * 0.090f, u * 0.066f);
                using (var p = Round(sr, u * 0.018f))
                using (var b = new SolidBrush(i == 2 ? Cyan : Color.White)) g.FillPath(b, p);
            }
        }

        static GraphicsPath Ellipse(RectangleF r) { var p = new GraphicsPath(); p.AddEllipse(r); return p; }

        // ── 윈도우 창틀을 어둡게 · 둥글게 (윈도우 11) ──────────
        [DllImport("dwmapi.dll")] static extern int DwmSetWindowAttribute(IntPtr hwnd, int attr, ref int val, int size);
        [DllImport("uxtheme.dll", CharSet = CharSet.Unicode)] public static extern int SetWindowTheme(IntPtr hwnd, string app, string idList);

        /// <summary>창을 살짝 떠오르며 나타나게 (0.17초)</summary>
        public static void ShowAnimated(Form f, int rise)
        {
            if (f.Visible) return;
            if (f.WindowState != FormWindowState.Normal) { f.Show(); return; }
            int top = f.Top;
            try { f.Opacity = 0; } catch { f.Show(); return; }
            f.Top = top + rise;
            f.Show();
            int start = Environment.TickCount;
            var t = new Timer { Interval = 15 };
            t.Tick += (s, e) =>
            {
                float p = Math.Min(1f, (Environment.TickCount - start) / 170f);
                float k = 1 - (float)Math.Pow(1 - p, 3);
                if (f.IsDisposed) { t.Stop(); t.Dispose(); return; }
                f.Opacity = p >= 1 ? 1.0 : k;
                f.Top = top + (int)Math.Round(rise * (1 - k));
                if (p >= 1) { t.Stop(); t.Dispose(); }
            };
            t.Start();
        }

        /// <summary>또렷한 꺾쇠(‹ ›) — 글자 대신 선으로. dir -1 왼쪽 · 1 오른쪽, twice = 겹꺾쇠(« »)</summary>
        public static void Chevron(Graphics g, RectangleF r, int dir, Color c, float width, float half, bool twice = false)
        {
            var old = g.SmoothingMode; g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var p = new Pen(c, width) { StartCap = LineCap.Round, EndCap = LineCap.Round, LineJoin = LineJoin.Round })
            {
                float cx = r.X + r.Width / 2f, cy = r.Y + r.Height / 2f;
                float[] offs = twice ? new[] { -half * 0.55f, half * 0.55f } : new[] { 0f };
                foreach (var o in offs)
                {
                    float x = cx + o + dir * half * 0.35f;
                    g.DrawLines(p, new[] { new PointF(x - dir * half * 0.8f, cy - half), new PointF(x, cy), new PointF(x - dir * half * 0.8f, cy + half) });
                }
            }
            g.SmoothingMode = old;
        }

        public static Color Mix(Color a, Color b, float t)
        {
            return Color.FromArgb(a.A, (int)(a.R + (b.R - a.R) * t), (int)(a.G + (b.G - a.G) * t), (int)(a.B + (b.B - a.B) * t));
        }

        public static void DarkFrame(IntPtr hwnd)
        {
            try
            {
                int on = 1;
                if (DwmSetWindowAttribute(hwnd, 20, ref on, 4) != 0) DwmSetWindowAttribute(hwnd, 19, ref on, 4);   // 어두운 제목 줄
                int round = 2; DwmSetWindowAttribute(hwnd, 33, ref round, 4);                                    // 둥근 모서리
                int cap = ColorRef(Bg); DwmSetWindowAttribute(hwnd, 35, ref cap, 4);                             // 제목 줄 색 = 앱 바탕(이음매 없이)
                int border = ColorRef(Line); DwmSetWindowAttribute(hwnd, 34, ref border, 4);                     // 테두리 색
                int txt = ColorRef(Text); DwmSetWindowAttribute(hwnd, 36, ref txt, 4);                           // 제목 글자 색
            }
            catch { }
        }

        static int ColorRef(Color c) { return c.R | (c.G << 8) | (c.B << 16); }

        // ── 오른쪽 단추 메뉴도 어둡게 ─────────────────────
        public static void DarkMenu(ToolStrip m)
        {
            m.Renderer = new ToolStripProfessionalRenderer(new MenuColors()) { RoundedEdges = false };
            m.BackColor = Surface;
            m.ForeColor = Text;
            foreach (ToolStripItem it in m.Items) Paint(it);
        }

        static void Paint(ToolStripItem it)
        {
            it.ForeColor = Text;
            var mi = it as ToolStripMenuItem;
            if (mi != null)
            {
                mi.DropDown.BackColor = Surface;
                if (mi.DropDown is ToolStripDropDownMenu) ((ToolStripDropDownMenu)mi.DropDown).Renderer = new ToolStripProfessionalRenderer(new MenuColors());
                foreach (ToolStripItem c in mi.DropDownItems) Paint(c);
            }
        }

        class MenuColors : ProfessionalColorTable
        {
            public override Color ToolStripDropDownBackground { get { return Surface; } }
            public override Color ImageMarginGradientBegin { get { return Surface; } }
            public override Color ImageMarginGradientMiddle { get { return Surface; } }
            public override Color ImageMarginGradientEnd { get { return Surface; } }
            public override Color MenuBorder { get { return Line; } }
            public override Color MenuItemBorder { get { return Sel; } }
            public override Color MenuItemSelected { get { return Sel; } }
            public override Color MenuItemSelectedGradientBegin { get { return Sel; } }
            public override Color MenuItemSelectedGradientEnd { get { return Sel; } }
            public override Color SeparatorDark { get { return Line; } }
            public override Color SeparatorLight { get { return Surface; } }
            public override Color CheckBackground { get { return Sel; } }
            public override Color CheckSelectedBackground { get { return Sel; } }
            public override Color CheckPressedBackground { get { return Sel; } }
        }
    }

    /// <summary>둥근 종류 단추(칩)</summary>
    class Chip : Control
    {
        public bool On;
        public Color Dot = Color.Empty;     // 앞에 찍을 색 점(분류 색)
        bool hot;
        public Chip(string text)
        {
            Text = text;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.SupportsTransparentBackColor, true);
            Cursor = Cursors.Hand;
            BackColor = Theme.Bg;
        }
        protected override void OnMouseEnter(EventArgs e) { hot = true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hot = false; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.Clear(Parent != null ? Parent.BackColor : Theme.Bg);
            var r = new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f);
            using (var p = Theme.Round(r, r.Height / 2))
            {
                if (On) using (var b = new SolidBrush(Theme.Cyan)) g.FillPath(b, p);
                else
                {
                    if (hot) using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                    using (var pen = new Pen(hot ? Theme.Dim : Theme.Line)) g.DrawPath(pen, p);
                }
            }
            var tr = ClientRectangle;
            if (Dot != Color.Empty)
            {
                float dd = Font.Height * 0.45f;
                var ts = TextRenderer.MeasureText(Text, Font);
                float x0 = (Width - ts.Width - dd - 4) / 2f;
                using (var b = new SolidBrush(On ? Theme.Bg2 : Dot)) g.FillEllipse(b, x0, Height / 2f - dd / 2, dd, dd);
                tr = new Rectangle((int)(x0 + dd + 4), 0, ts.Width + 2, Height);
            }
            TextRenderer.DrawText(g, Text, Font, tr, On ? Theme.Bg2 : (hot ? Theme.Text : Theme.Muted),
                (Dot != Color.Empty ? TextFormatFlags.Left : TextFormatFlags.HorizontalCenter) | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
        }
        public Size Measure()
        {
            var s = TextRenderer.MeasureText(Text, Font);
            return new Size(s.Width + Font.Height + 4, Font.Height + Font.Height * 3 / 4);
        }
    }

    /// <summary>찾는 칸: 둥근 틀 + 돋보기 + 글 상자 + 단축키 표시</summary>
    class SearchBox : Control
    {
        public readonly TextBox Box = new TextBox();
        public string Hint = "Ctrl + Alt + F";
        public Color HintColor = Theme.Dim;
        public bool HintBorder = true;
        public float Radius = 12;
        public void SetHint(string h, Color c, bool border) { Hint = h; HintColor = c; HintBorder = border; PerformLayout(); Invalidate(); }
        float k;
        public SearchBox(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg;
            Box.BorderStyle = BorderStyle.None;
            Box.BackColor = Theme.Surface;
            Box.ForeColor = Theme.Text;
            Controls.Add(Box);
            Box.GotFocus += (s, e) => Invalidate();
            Box.LostFocus += (s, e) => Invalidate();
            Cursor = Cursors.IBeam;
        }
        protected override void OnClick(EventArgs e) { Box.Focus(); base.OnClick(e); }
        // 미리보기가 길어도 입력한 글을 가리지 않게 칸의 절반까지만 쓴다(넘치면 … 으로 줄임)
        int HintW { get { return string.IsNullOrEmpty(Hint) ? 0 : Math.Min(TextRenderer.MeasureText(Hint, HintFont).Width + (int)(22 * k), Math.Max((int)(120 * k), Width / 2)); } }
        Font hintFont;
        Font HintFont { get { return hintFont ?? (hintFont = new Font("Malgun Gothic", 9f)); } }
        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            int left = (int)(46 * k), right = HintW + (int)(10 * k);
            Box.Location = new Point(left, (Height - Box.Height) / 2 + 1);
            Box.Width = Math.Max(40, Width - left - right);
        }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.Clear(Parent != null ? Parent.BackColor : Theme.Bg);
            var r = new RectangleF(1, 1, Width - 2.5f, Height - 2.5f);
            bool focus = Box.Focused;
            using (var p = Theme.Round(r, Radius * k))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(focus ? Theme.Cyan : Theme.Line, focus ? 1.6f * k : 1f)) g.DrawPath(pen, p);
            }
            // 돋보기
            float cx = 24 * k, cy = Height / 2f - 1.5f * k, rad = 7 * k;
            using (var pen = new Pen(focus ? Theme.Cyan : Theme.Muted, 2.2f * k) { StartCap = LineCap.Round, EndCap = LineCap.Round })
            {
                g.DrawEllipse(pen, cx - rad, cy - rad, rad * 2, rad * 2);
                g.DrawLine(pen, cx + rad * 0.72f, cy + rad * 0.72f, cx + rad * 1.45f, cy + rad * 1.45f);
            }
            // 단축키 표시
            if (!string.IsNullOrEmpty(Hint))
            {
                var ts = TextRenderer.MeasureText(Hint, HintFont);
                float hw = Math.Min(ts.Width + 14 * k, HintW - 8 * k);
                var hr = new RectangleF(Width - HintW - 2 * k, (Height - ts.Height - 8 * k) / 2, hw, ts.Height + 8 * k);
                hr.X = Width - hr.Width - 12 * k;
                if (HintBorder)
                    using (var p = Theme.Round(hr, 6 * k))
                    using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
                TextRenderer.DrawText(g, Hint, HintFont, Rectangle.Round(hr), HintColor, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.SingleLine);
            }
        }
    }

    /// <summary>깜박임 없이 직접 그리는 결과 목록</summary>
    class DarkList : ListView
    {
        public DarkList()
        {
            DoubleBuffered = true;
            OwnerDraw = true;
            SetStyle(ControlStyles.OptimizedDoubleBuffer | ControlStyles.AllPaintingInWmPaint, true);
        }
        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            Theme.SetWindowTheme(Handle, "DarkMode_Explorer", null);          // 어두운 스크롤 막대
            IntPtr header = Native.SendMessage(Handle, 0x101F /*LVM_GETHEADER*/, IntPtr.Zero, null);
            if (header != IntPtr.Zero) Theme.SetWindowTheme(header, "DarkMode_ItemsView", null);
        }
    }
}
