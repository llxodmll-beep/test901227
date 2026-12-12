// 업무 달력 창: 위 = 머리 · 달 넘기기 · 한 줄 입력, 가운데 = 월간 달력, 오른쪽 = 고른 날 일정 · 다가오는 마감
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Linq;
using System.Text;
using System.Windows.Forms;

namespace TaePlan
{
    class Canvas : Panel
    {
        public Canvas() { DoubleBuffered = true; ResizeRedraw = true; }
    }

    class MainForm : Form
    {
        readonly App app;
        readonly float k;
        readonly Canvas header = new Canvas(), bar = new Canvas(), side = new Canvas();
        readonly MonthView month;
        readonly SearchBox quick;
        readonly Label preview = new Label();
        readonly Font fBrand, fSub, fMonth, fBody, fSmall, fBold, fSideHead;
        readonly ContextMenuStrip evMenu = new ContextMenuStrip(), dayMenu = new ContextMenuStrip();
        Ev menuEv; DateTime menuDay;
        bool reallyClose;
        // 머리 · 줄 위의 눌리는 곳
        readonly List<KeyValuePair<Rectangle, Action>> barHits = new List<KeyValuePair<Rectangle, Action>>();
        readonly List<KeyValuePair<Rectangle, Action>> headHits = new List<KeyValuePair<Rectangle, Action>>();
        readonly List<KeyValuePair<Rectangle, Ev>> sideHits = new List<KeyValuePair<Rectangle, Ev>>();
        readonly List<KeyValuePair<Rectangle, Action>> sideBtns = new List<KeyValuePair<Rectangle, Action>>();
        int sideScroll;

        int S(float v) { return (int)Math.Round(v * k); }

        public MainForm(App app)
        {
            this.app = app;
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;
            Text = "TAE PLAN · 업무 달력";
            Font = new Font("Malgun Gothic", 10f);
            fBrand = new Font("Segoe UI Semibold", 14f);
            fSub = new Font("Malgun Gothic", 9f);
            fMonth = new Font("Malgun Gothic", 15f, FontStyle.Bold);
            fBody = new Font("Malgun Gothic", 10f);
            fSmall = new Font("Malgun Gothic", 9f);
            fBold = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            fSideHead = new Font("Malgun Gothic", 11f, FontStyle.Bold);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            StartPosition = FormStartPosition.Manual;
            KeyPreview = true;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            Size = new Size(S(app.Cfg.GetInt("w", 1180)), S(app.Cfg.GetInt("h", 760)));
            MinimumSize = new Size(S(860), S(560));
            var wa = Screen.PrimaryScreen.WorkingArea;
            if (Width > wa.Width) Width = wa.Width;
            if (Height > wa.Height) Height = wa.Height;
            Location = new Point(wa.Left + (wa.Width - Width) / 2, wa.Top + (wa.Height - Height) / 2);

            header.Dock = DockStyle.Top; header.Height = S(58); header.BackColor = Theme.Bg;
            header.Paint += PaintHeader; header.MouseUp += (s, e) => HitClick(headHits, e.Location);
            header.MouseMove += (s, e) => header.Cursor = headHits.Any(h => h.Key.Contains(e.Location)) ? Cursors.Hand : Cursors.Default;

            // 한 줄 입력
            quick = new SearchBox(k) { Dock = DockStyle.Fill, Hint = "Enter 넣기" };
            quick.Box.Font = new Font("Malgun Gothic", 12f);
            var quickWrap = new Panel { Dock = DockStyle.Top, Height = S(54), Padding = new Padding(S(18), S(4), S(18), S(6)), BackColor = Theme.Bg };
            quickWrap.Controls.Add(quick);
            preview.Dock = DockStyle.Top; preview.Height = S(24); preview.ForeColor = Theme.Dim; preview.BackColor = Theme.Bg;
            preview.Padding = new Padding(S(34), 0, S(18), 0); preview.Font = fSmall; preview.TextAlign = ContentAlignment.MiddleLeft;
            quick.Box.TextChanged += (s, e) => UpdatePreview();
            quick.Box.KeyDown += (s, e) => { if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; QuickAdd(); } };

            bar.Dock = DockStyle.Top; bar.Height = S(50); bar.BackColor = Theme.Bg;
            bar.Paint += PaintBar; bar.MouseUp += (s, e) => HitClick(barHits, e.Location);
            bar.MouseMove += (s, e) => bar.Cursor = barHits.Any(h => h.Key.Contains(e.Location)) ? Cursors.Hand : Cursors.Default;

            side.Dock = DockStyle.Right; side.Width = S(330); side.BackColor = Theme.Bg2;
            side.Paint += PaintSide;
            side.MouseUp += SideClick;
            side.MouseMove += (s, e) => side.Cursor = sideHits.Any(h => h.Key.Contains(e.Location)) || sideBtns.Any(h => h.Key.Contains(e.Location)) ? Cursors.Hand : Cursors.Default;
            side.MouseWheel += (s, e) => { sideScroll = Math.Max(0, sideScroll - e.Delta / 120 * S(40)); side.Invalidate(); };
            side.MouseEnter += (s, e) => side.Focus();

            month = new MonthView(k) { Dock = DockStyle.Fill, Store = app.Store };
            month.DayClicked += d => { sideScroll = 0; side.Invalidate(); UpdatePreview(); };
            month.DayDoubleClicked += d => NewEvent(d);
            month.EventClicked += e => Edit(e);
            month.EventMoved += MoveEv;
            month.EventMenu += (e, p) => { menuEv = e; ShowEvMenu(month, p); };
            month.DayMenu += (d, p) => { menuDay = d; dayMenu.Show(month, p); };
            month.MouseWheel += (s, e) => GoMonth(e.Delta > 0 ? -1 : 1);

            var line = new Panel { Dock = DockStyle.Top, Height = 1, BackColor = Theme.Line };
            Controls.Add(month);
            Controls.Add(side);
            Controls.Add(line);
            Controls.Add(bar);
            Controls.Add(preview);
            Controls.Add(quickWrap);
            Controls.Add(header);

            evMenu.Items.Add("열기 · 고치기", null, (s, e) => Edit(menuEv));
            evMenu.Items.Add("끝낸 일로 표시 / 되돌리기", null, (s, e) => ToggleDone(menuEv));
            evMenu.Items.Add("다음 날로 미루기", null, (s, e) => MoveEv(menuEv, menuEv.Start.Date.AddDays(1)));
            evMenu.Items.Add("복사해서 같은 일정 만들기", null, (s, e) => { var c = menuEv.Clone(); c.Id = null; c.Series = false; c.Title = c.CleanTitle; Edit(c); });
            evMenu.Items.Add(new ToolStripSeparator());
            evMenu.Items.Add("지우기", null, (s, e) => Delete(menuEv));
            Theme.DarkMenu(evMenu);
            dayMenu.Items.Add("이 날 일정 넣기", null, (s, e) => NewEvent(menuDay));
            dayMenu.Items.Add("이 날 일정 글로 복사", null, (s, e) => CopyText(menuDay, menuDay));
            Theme.DarkMenu(dayMenu);
            evMenu.Font = dayMenu.Font = Font;

            app.Store.Changed += () => { month.Invalidate(); side.Invalidate(); header.Invalidate(); };
            UpdatePreview();
        }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            Theme.DarkFrame(Handle);
            Native.SendMessage(quick.Box.Handle, 0x1501, (IntPtr)1, "한 줄로 일정 넣기 — 예: 12/15 14시 드론 TF 회의 @3층 · 내일 운영계획 보고");
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (!reallyClose && e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); }
            if (WindowState == FormWindowState.Normal) { app.Cfg.Set("w", (int)(Width / k)); app.Cfg.Set("h", (int)(Height / k)); }
            base.OnFormClosing(e);
        }
        public void ReallyClose() { reallyClose = true; Close(); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { Hide(); return true; }
            if (keyData == (Keys.Control | Keys.N)) { NewEvent(month.Selected); return true; }
            if (keyData == (Keys.Control | Keys.L)) { quick.Box.Focus(); return true; }
            if (keyData == (Keys.Control | Keys.T)) { GoToday(); return true; }
            if (keyData == Keys.F5) { app.Refresh(true); return true; }
            if (!quick.Box.Focused)
            {
                if (keyData == Keys.PageUp) { GoMonth(-1); return true; }
                if (keyData == Keys.PageDown) { GoMonth(1); return true; }
                int dd = keyData == Keys.Left ? -1 : keyData == Keys.Right ? 1 : keyData == Keys.Up ? -7 : keyData == Keys.Down ? 7 : 0;
                if (dd != 0) { Select(month.Selected.AddDays(dd)); return true; }
                if (keyData == Keys.Enter) { NewEvent(month.Selected); return true; }
            }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        public void ShowWindow()
        {
            if (!Visible) Show();
            if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
            Activate();
            Native.SetForegroundWindow(Handle);
            quick.Box.Focus();
            app.Refresh(false);
        }

        // ── 달 넘기기 ────────────────────────────────────
        void GoMonth(int d)
        {
            month.Month = month.Month.AddMonths(d);
            if (month.Selected.Month != month.Month.Month || month.Selected.Year != month.Month.Year)
                month.Selected = month.Month.Year == DateTime.Today.Year && month.Month.Month == DateTime.Today.Month ? DateTime.Today : month.Month;
            month.Invalidate(); bar.Invalidate(); side.Invalidate();
            app.Refresh(false);
        }
        void GoToday() { month.Month = new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1); Select(DateTime.Today); app.Refresh(false); }
        void Select(DateTime d)
        {
            month.Selected = d.Date;
            var m = new DateTime(d.Year, d.Month, 1);
            if (m != month.Month) { month.Month = m; app.Refresh(false); }
            sideScroll = 0;
            month.Invalidate(); bar.Invalidate(); side.Invalidate(); UpdatePreview();
        }
        public DateTime ViewFrom { get { var a = month.GridStart; return a < DateTime.Today ? a : DateTime.Today; } }
        public DateTime ViewTo { get { var b = month.GridEnd; var t = DateTime.Today.AddDays(46); return b > t ? b : t; } }

        // ── 그리기: 머리 ─────────────────────────────────
        void PaintHeader(object sender, PaintEventArgs e)
        {
            var g = e.Graphics; headHits.Clear();
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int m = S(38);
            Theme.DrawLogo(g, new RectangleF(S(16), (header.Height - m) / 2f + S(2), m, m));
            int x = S(16) + m + S(10);
            var bs = TextRenderer.MeasureText(g, "TAE PLAN", fBrand, Size.Empty, TextFormatFlags.NoPadding);
            int by = (header.Height - bs.Height) / 2 + S(2);
            TextRenderer.DrawText(g, "TAE", fBrand, new Point(x, by), Theme.Text, TextFormatFlags.NoPadding);
            int tw = TextRenderer.MeasureText(g, "TAE", fBrand, Size.Empty, TextFormatFlags.NoPadding).Width;
            TextRenderer.DrawText(g, "PLAN", fBrand, new Point(x + tw + S(4), by), Theme.Orange, TextFormatFlags.NoPadding);
            int fx = x + bs.Width + S(14);
            using (var p = new Pen(Theme.Line)) g.DrawLine(p, fx - S(6), header.Height / 2 - S(7), fx - S(6), header.Height / 2 + S(9));
            TextRenderer.DrawText(g, "업무 달력", fSub, new Point(fx + S(2), header.Height / 2 - fSub.Height / 2 + S(2)), Theme.Muted, TextFormatFlags.NoPadding);

            // 오른쪽: 연결 상태 + 새로 고침 + 설정
            var st = app.Store;
            string text; Color dot;
            if (!app.Connected) { text = "구글 캘린더 연결이 필요합니다 — 눌러서 연결"; dot = Theme.Orange; }
            else if (st.Busy) { text = "구글 캘린더에서 받는 중…"; dot = Theme.Orange; }
            else if (st.LastError != null) { text = "연결 안 됨 · 마지막으로 받은 일정을 보여 줍니다"; dot = Theme.Hex("FF6B6B"); }
            else if (st.LastSync > DateTime.MinValue) { text = "구글 캘린더와 맞춤 · " + st.LastSync.ToString("tt h:mm"); dot = Theme.Cyan; }
            else { text = "준비 중"; dot = Theme.Dim; }
            int rx = header.Width - S(18);
            // 설정 단추
            var setR = new Rectangle(rx - S(34), header.Height / 2 - S(15) + S(2), S(34), S(30));
            DrawIconBtn(g, setR, "⚙");
            headHits.Add(new KeyValuePair<Rectangle, Action>(setR, () => app.OpenSetup()));
            rx = setR.Left - S(6);
            var refR = new Rectangle(rx - S(34), setR.Top, S(34), S(30));
            DrawIconBtn(g, refR, "↻");
            headHits.Add(new KeyValuePair<Rectangle, Action>(refR, () => app.Refresh(true)));
            rx = refR.Left - S(12);
            var ts = TextRenderer.MeasureText(g, text, fSmall, Size.Empty, TextFormatFlags.NoPadding);
            var tr = new Rectangle(rx - ts.Width, header.Height / 2 - ts.Height / 2 + S(2), ts.Width, ts.Height);
            TextRenderer.DrawText(g, text, fSmall, tr.Location, Theme.Muted, TextFormatFlags.NoPadding);
            using (var b = new SolidBrush(dot)) g.FillEllipse(b, tr.X - S(14), header.Height / 2f - S(4) + S(2), S(8), S(8));
            if (!app.Connected || st.LastError != null)
                headHits.Add(new KeyValuePair<Rectangle, Action>(Rectangle.Inflate(tr, S(20), S(6)), () => { if (st.LastError != null && app.Connected) MessageBox.Show(st.LastError, "연결 상태"); else app.OpenSetup(); }));
        }

        void DrawIconBtn(Graphics g, Rectangle r, string glyph)
        {
            using (var p = Theme.Round(r, S(8)))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, glyph, new Font("Segoe UI Symbol", 11f), r, Theme.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
        }

        // ── 그리기: 달 넘기기 줄 ─────────────────────────
        void PaintBar(object sender, PaintEventArgs e)
        {
            var g = e.Graphics; barHits.Clear();
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int x = S(18), cy = bar.Height / 2;
            var prev = new Rectangle(x, cy - S(16), S(34), S(32));
            DrawIconBtn(g, prev, "‹");
            barHits.Add(new KeyValuePair<Rectangle, Action>(prev, () => GoMonth(-1)));
            string title = month.Month.ToString("yyyy년 M월");
            var ts = TextRenderer.MeasureText(g, title, fMonth);
            var tr = new Rectangle(prev.Right + S(8), cy - ts.Height / 2, ts.Width + S(4), ts.Height);
            TextRenderer.DrawText(g, title, fMonth, tr, Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            var next = new Rectangle(tr.Right + S(8), prev.Top, S(34), S(32));
            DrawIconBtn(g, next, "›");
            barHits.Add(new KeyValuePair<Rectangle, Action>(next, () => GoMonth(1)));
            var todayR = new Rectangle(next.Right + S(12), prev.Top, S(64), S(32));
            using (var p = Theme.Round(todayR, S(16)))
            {
                using (var pen = new Pen(Theme.Cyan)) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, "오늘", fBold, todayR, Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            barHits.Add(new KeyValuePair<Rectangle, Action>(todayR, GoToday));
            var addR = new Rectangle(todayR.Right + S(8), prev.Top, S(96), S(32));
            using (var p = Theme.Round(addR, S(16)))
            using (var b = new SolidBrush(Theme.Orange)) g.FillPath(b, p);
            TextRenderer.DrawText(g, "+ 새 일정", fBold, addR, Theme.Bg2, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            barHits.Add(new KeyValuePair<Rectangle, Action>(addR, () => NewEvent(month.Selected)));

            // 오른쪽: 분류 색 안내
            int rx = bar.Width - S(18);
            for (int i = Cat.Names.Length - 1; i >= 0; i--)
            {
                var ns = TextRenderer.MeasureText(g, Cat.Names[i], fSmall, Size.Empty, TextFormatFlags.NoPadding);
                int w = ns.Width + S(16);
                if (rx - w < addR.Right + S(20)) break;
                rx -= w;
                using (var b = new SolidBrush(Cat.ColorOfCat(i))) g.FillEllipse(b, rx, cy - S(4), S(8), S(8));
                TextRenderer.DrawText(g, Cat.Names[i], fSmall, new Point(rx + S(12), cy - ns.Height / 2), Theme.Muted, TextFormatFlags.NoPadding);
                rx -= S(10);
            }
        }

        void HitClick(List<KeyValuePair<Rectangle, Action>> hits, Point p)
        {
            var h = hits.FirstOrDefault(x => x.Key.Contains(p));
            if (h.Value != null) h.Value();
        }

        // ── 그리기: 오른쪽 칸 ────────────────────────────
        void PaintSide(object sender, PaintEventArgs e)
        {
            var g = e.Graphics; sideHits.Clear(); sideBtns.Clear();
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int pad = S(18), w = side.Width - pad * 2;
            int y = S(16) - sideScroll;
            DateTime d = month.Selected;
            // 고른 날
            string head = d == DateTime.Today ? "오늘 · " + d.ToString("M월 d일") + " (" + Quick.WdName(d) + ")" : d.ToString("M월 d일") + " (" + Quick.WdName(d) + ")";
            TextRenderer.DrawText(g, head, fSideHead, new Point(pad, y), Theme.Text, TextFormatFlags.NoPadding);
            var hol = MonthView.HolidayName(app.Store.OnDay(d));
            var plusR = new Rectangle(side.Width - pad - S(28), y - S(4), S(28), S(28));
            using (var p = Theme.Round(plusR, S(14))) using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            TextRenderer.DrawText(g, "+", fBold, plusR, Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            sideBtns.Add(new KeyValuePair<Rectangle, Action>(plusR, () => NewEvent(d)));
            y += S(30);
            if (hol != null) { TextRenderer.DrawText(g, hol, fSmall, new Point(pad, y - S(4)), MonthView.Sun, TextFormatFlags.NoPadding); y += S(20); }
            var list = app.Store.OnDay(d).Where(x => !x.Holiday).ToList();
            if (list.Count == 0)
            {
                TextRenderer.DrawText(g, "일정이 없습니다. 위 칸에 한 줄로 쓰거나\n날짜를 두 번 눌러 넣으세요.", fSmall, new Rectangle(pad, y, w, S(44)), Theme.Dim, TextFormatFlags.WordBreak);
                y += S(52);
            }
            foreach (var ev in list) y = DrawAgendaItem(g, ev, pad, y, w, true);

            // 다가오는 마감
            y += S(14);
            using (var lp = new Pen(Theme.Line)) g.DrawLine(lp, pad, y, side.Width - pad, y);
            y += S(14);
            TextRenderer.DrawText(g, "다가오는 마감 · 보고", fSideHead, new Point(pad, y), Theme.Text, TextFormatFlags.NoPadding);
            y += S(30);
            var dl = app.Store.Events.Where(x => Cat.IsDeadline(x) && !x.Done && x.End > DateTime.Today && x.Start < DateTime.Today.AddDays(45))
                        .OrderBy(x => x.Start).Take(8).ToList();
            if (dl.Count == 0) { TextRenderer.DrawText(g, "45일 안에 마감이 없습니다.", fSmall, new Point(pad, y), Theme.Dim, TextFormatFlags.NoPadding); y += S(26); }
            foreach (var ev in dl)
            {
                int dd = (ev.Start.Date - DateTime.Today).Days;
                string dday = dd <= 0 ? "D-day" : "D-" + dd;
                Color dc = dd <= 0 ? Theme.Hex("FF6B6B") : dd <= 3 ? Theme.Orange : Theme.Cyan;
                var r = new Rectangle(pad, y, w, S(40));
                using (var p = Theme.Round(r, S(8))) using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                var dr = new Rectangle(r.X + S(8), r.Y + S(8), S(56), S(24));
                using (var p = Theme.Round(dr, S(12))) using (var b = new SolidBrush(Color.FromArgb(50, dc))) g.FillPath(b, p);
                TextRenderer.DrawText(g, dday, fBold, dr, dc, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
                TextRenderer.DrawText(g, ev.CleanTitle, fBody, new Rectangle(dr.Right + S(10), r.Y, r.Right - dr.Right - S(16), S(22) + S(2)), Theme.Text, TextFormatFlags.Bottom | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
                TextRenderer.DrawText(g, ev.Start.ToString("M/d") + "(" + Quick.WdName(ev.Start) + ")", fSmall, new Rectangle(dr.Right + S(10), r.Y + S(22), S(120), S(16)), Theme.Dim, TextFormatFlags.Top | TextFormatFlags.NoPadding);
                sideHits.Add(new KeyValuePair<Rectangle, Ev>(r, ev));
                y += S(46);
            }

            // 공유
            y += S(12);
            using (var lp = new Pen(Theme.Line)) g.DrawLine(lp, pad, y, side.Width - pad, y);
            y += S(14);
            var b1 = new Rectangle(pad, y, w, S(38));
            DrawWideBtn(g, b1, "이번 주 일정 글로 복사 (단톡방용)");
            sideBtns.Add(new KeyValuePair<Rectangle, Action>(b1, () => { var mon = DateTime.Today.AddDays(-(((int)DateTime.Today.DayOfWeek + 6) % 7)); CopyText(mon, mon.AddDays(6)); }));
            y += S(46);
            var b2 = new Rectangle(pad, y, w, S(38));
            DrawWideBtn(g, b2, "다음 주 일정 글로 복사");
            sideBtns.Add(new KeyValuePair<Rectangle, Action>(b2, () => { var mon = DateTime.Today.AddDays(7 - (((int)DateTime.Today.DayOfWeek + 6) % 7)); CopyText(mon, mon.AddDays(6)); }));
            y += S(50);
            if (note != null && DateTime.Now < noteUntil)
                TextRenderer.DrawText(g, note, fSmall, new Rectangle(pad, y, w, S(40)), Theme.Cyan, TextFormatFlags.WordBreak);
            y += S(40);
            sideMax = Math.Max(0, y + sideScroll - side.Height);
            if (sideScroll > sideMax) { sideScroll = sideMax; }
        }
        int sideMax;
        string note; DateTime noteUntil;
        void Note(string s) { note = s; noteUntil = DateTime.Now.AddSeconds(5); side.Invalidate(); var t = new Timer { Interval = 5200 }; t.Tick += (a, b) => { t.Dispose(); side.Invalidate(); }; t.Start(); }

        int DrawAgendaItem(Graphics g, Ev ev, int x, int y, int w, bool hit)
        {
            var c = Cat.ColorOf(ev);
            bool hasLoc = !string.IsNullOrEmpty(ev.Loc);
            int h = hasLoc ? S(54) : S(40);
            var r = new Rectangle(x, y, w, h);
            using (var p = Theme.Round(r, S(8))) using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
            using (var b = new SolidBrush(c)) g.FillRectangle(b, r.X, r.Y + S(8), S(4), r.Height - S(16));
            string time = ev.AllDay ? ((ev.End - ev.Start).TotalDays > 1 ? "~" + ev.End.AddDays(-1).ToString("M/d") : "종일") : ev.Start.ToString("HH:mm");
            TextRenderer.DrawText(g, time, fSmall, new Rectangle(r.X + S(14), r.Y + S(6), S(52), S(26)), ev.Done ? Theme.Dim : Theme.Muted, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            using (var f = ev.Done ? new Font(fBody, FontStyle.Strikeout) : null)
                TextRenderer.DrawText(g, ev.CleanTitle, f ?? fBody, new Rectangle(r.X + S(66), r.Y + S(6), r.Width - S(74), S(26)), ev.Done ? Theme.Dim : Theme.Text, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            if (hasLoc)
                TextRenderer.DrawText(g, "@ " + ev.Loc, fSmall, new Rectangle(r.X + S(66), r.Y + S(30), r.Width - S(74), S(18)), Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            if (hit) sideHits.Add(new KeyValuePair<Rectangle, Ev>(r, ev));
            return y + h + S(6);
        }

        void DrawWideBtn(Graphics g, Rectangle r, string t)
        {
            using (var p = Theme.Round(r, S(10)))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, t, fBody, r, Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
        }

        void SideClick(object sender, MouseEventArgs e)
        {
            var b = sideBtns.FirstOrDefault(x => x.Key.Contains(e.Location));
            if (b.Value != null) { b.Value(); return; }
            var h = sideHits.FirstOrDefault(x => x.Key.Contains(e.Location));
            if (h.Value == null) return;
            if (e.Button == MouseButtons.Right) { menuEv = h.Value; ShowEvMenu(side, e.Location); }
            else Edit(h.Value);
        }

        void ShowEvMenu(Control c, Point p)
        {
            bool ed = menuEv != null && menuEv.Editable;
            foreach (ToolStripItem it in evMenu.Items) if (!(it is ToolStripSeparator) && it.Text != "열기 · 고치기" && !it.Text.StartsWith("복사")) it.Enabled = ed;
            evMenu.Show(c, p);
        }

        // ── 한 줄 입력 ───────────────────────────────────
        void UpdatePreview()
        {
            string t = quick.Box.Text.Trim();
            if (t == "") { preview.Text = "날짜를 안 쓰면 고른 날(" + month.Selected.ToString("M/d") + ")에 넣습니다 · 시간: 14시, 오후 2시반, 10~12시 · 장소: @3층 · 분류: #교육 #회의 #보고"; preview.ForeColor = Theme.Dim; return; }
            var r = Quick.Parse(t, DateTime.Today, month.Selected);
            if (r.Error != null) { preview.Text = "→ " + r.Error; preview.ForeColor = Theme.Orange; return; }
            var e = r.Ev;
            preview.Text = "→ " + Quick.Describe(e) + "   ·   " + Cat.Names[Cat.Of(e)] + "   ·   " + e.Title + (e.Loc != "" ? "   @" + e.Loc : "") + "      Enter 로 넣기";
            preview.ForeColor = Theme.Cyan;
        }

        void QuickAdd()
        {
            string t = quick.Box.Text.Trim();
            if (t == "") return;
            var r = Quick.Parse(t, DateTime.Today, month.Selected);
            if (r.Error != null) return;
            if (!app.EnsureConnected()) return;
            quick.Box.Text = "";
            Select(r.Ev.Start.Date);
            app.Store.Save(r.Ev, null, err => { if (err != null) MessageBox.Show("구글 캘린더에 넣지 못했습니다.\n\n" + err, "일정 넣기"); else Note("넣었습니다: " + r.Ev.Title); });
        }

        // ── 일정 넣기 · 고치기 · 옮기기 · 지우기 ───────────
        public void NewEvent(DateTime d)
        {
            var e = new Ev { AllDay = false, Start = d.Date.AddHours(9), End = d.Date.AddHours(10), Color = Cat.GColor[Cat.OTHER] };
            Edit(e);
        }

        void Edit(Ev e)
        {
            if (e == null) return;
            using (var f = new EventForm(e, k))
            {
                var r = f.ShowDialog(this);
                if (r == DialogResult.OK && f.Result != null)
                {
                    if (!app.EnsureConnected()) return;
                    app.Store.Save(f.Result, f.Repeat, err => { if (err != null) MessageBox.Show("저장하지 못했습니다.\n\n" + err, "일정"); });
                    Select(f.Result.Start.Date);
                }
                else if (r == DialogResult.Abort && (f.DeleteThis || f.DeleteAll))
                {
                    if (!app.EnsureConnected()) return;
                    app.Store.Remove(e, f.DeleteAll, err => { if (err != null) MessageBox.Show("지우지 못했습니다.\n\n" + err, "일정"); });
                }
            }
        }

        void MoveEv(Ev e, DateTime newDay)
        {
            if (e == null || !e.Editable) return;
            if (!app.EnsureConnected()) return;
            var c = e.Clone();
            var shift = newDay.Date - e.Start.Date;
            c.Start = e.Start + shift; c.End = e.End + shift;
            app.Store.Save(c, null, err => { if (err != null) MessageBox.Show("옮기지 못했습니다.\n\n" + err, "일정"); else Note(c.CleanTitle + " → " + c.Start.ToString("M/d") + "(" + Quick.WdName(c.Start) + ")"); });
        }

        void ToggleDone(Ev e)
        {
            if (e == null || !e.Editable || !app.EnsureConnected()) return;
            var c = e.Clone();
            c.Title = e.Done ? e.CleanTitle : "✓ " + e.Title;
            app.Store.Save(c, null, err => { if (err != null) MessageBox.Show(err, "일정"); });
        }

        void Delete(Ev e)
        {
            if (e == null || !e.Editable) return;
            bool whole = false;
            if (e.Series)
            {
                var r = MessageBox.Show("반복 일정입니다.\n\n[예] 이 날 것만 지우기\n[아니요] 반복 전체 지우기", "삭제", MessageBoxButtons.YesNoCancel);
                if (r == DialogResult.Cancel) return;
                whole = r == DialogResult.No;
            }
            else if (MessageBox.Show("「" + e.CleanTitle + "」 일정을 지울까요?\n휴대폰 · 네이버 캘린더에서도 지워집니다.", "삭제", MessageBoxButtons.YesNo) != DialogResult.Yes) return;
            if (!app.EnsureConnected()) return;
            app.Store.Remove(e, whole, err => { if (err != null) MessageBox.Show("지우지 못했습니다.\n\n" + err, "일정"); });
        }

        // ── 단톡방용 글 ──────────────────────────────────
        void CopyText(DateTime a, DateTime b)
        {
            var sb = new StringBuilder();
            sb.AppendLine(a == b ? "[" + a.ToString("M/d") + "(" + Quick.WdName(a) + ") 일정]" : "[일정] " + a.ToString("M/d") + "(" + Quick.WdName(a) + ") ~ " + b.ToString("M/d") + "(" + Quick.WdName(b) + ")");
            int count = 0;
            for (var d = a.Date; d <= b.Date; d = d.AddDays(1))
            {
                var list = app.Store.OnDay(d).Where(x => !x.Holiday && !x.Done).ToList();
                var hol = MonthView.HolidayName(app.Store.OnDay(d));
                if (list.Count == 0 && hol == null) continue;
                sb.AppendLine();
                sb.AppendLine("■ " + d.ToString("M/d") + "(" + Quick.WdName(d) + ")" + (hol != null ? " " + hol : ""));
                foreach (var x in list)
                {
                    string t = x.AllDay ? ((x.End - x.Start).TotalDays > 1 ? "(~" + x.End.AddDays(-1).ToString("M/d") + ")" : "(종일)") : x.Start.ToString("HH:mm");
                    sb.AppendLine(" · " + t + " " + x.CleanTitle + (string.IsNullOrEmpty(x.Loc) ? "" : " @" + x.Loc));
                    count++;
                }
            }
            if (count == 0) sb.AppendLine("\n일정 없음");
            try { Clipboard.SetText(sb.ToString().TrimEnd()); Note("복사했습니다(" + count + "건). 단톡방에 Ctrl + V 로 붙여 넣으세요."); } catch { }
        }
    }
}
