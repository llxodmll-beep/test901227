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
        readonly Canvas header = new Canvas(), side = new Canvas();
        readonly Panel rightCol = new Panel();
        readonly Splitter memoSplit = new Splitter();
        MemoPanel memoPanel;
        readonly MonthView month;
        readonly WeekView week;
        bool weekMode;
        readonly SearchBox quick;
        readonly Font fYear, fMonth, fBody, fSmall, fBold, fSideHead, fBigDay;
        readonly ContextMenuStrip moreMenu = new ContextMenuStrip();
        readonly ToolTip tip = new ToolTip();
        string tipText;
        readonly ContextMenuStrip evMenu = new ContextMenuStrip(), dayMenu = new ContextMenuStrip();
        Ev menuEv; DateTime menuDay;
        bool reallyClose;
        // 머리 · 줄 위의 눌리는 곳
        readonly List<KeyValuePair<Rectangle, Action>> headHits = new List<KeyValuePair<Rectangle, Action>>();
        readonly List<KeyValuePair<Rectangle, Ev>> sideHits = new List<KeyValuePair<Rectangle, Ev>>();
        readonly List<KeyValuePair<Rectangle, Action>> sideBtns = new List<KeyValuePair<Rectangle, Action>>();
        int sideScroll;

        int S(float v) { return (int)Math.Round(v * k); }

        public MainForm(App app)
        {
            this.app = app;
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;
            Text = "태데스크 · 업무 달력";   // 3.21: 영어 이름(TAE PLAN) 대신
            Font = new Font("Malgun Gothic", 10f);
            fYear = new Font("Segoe UI", 11f);
            fMonth = new Font("Malgun Gothic", 17f, FontStyle.Bold);
            fBody = new Font("Malgun Gothic", 10f);
            fSmall = new Font("Malgun Gothic", 9f);
            fBold = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            fSideHead = new Font("Malgun Gothic", 10.5f, FontStyle.Bold);
            fBigDay = new Font("Segoe UI Light", 30f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            StartPosition = FormStartPosition.Manual;
            KeyPreview = true;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            Size = new Size(S(app.Cfg.GetInt("w", 1180)), S(app.Cfg.GetInt("h", 760)));
            var wa = Screen.PrimaryScreen.WorkingArea;
            // 노트북 화면 배율 150% 등에서 최소 크기가 화면보다 커져 아래가 잘리던 문제
            MinimumSize = new Size(Math.Min(S(860), wa.Width), Math.Min(S(560), wa.Height));
            if (Width > wa.Width) Width = wa.Width;
            if (Height > wa.Height) Height = wa.Height;
            Location = new Point(wa.Left + (wa.Width - Width) / 2, wa.Top + (wa.Height - Height) / 2);

            header.Dock = DockStyle.Top; header.Height = S(68); header.BackColor = Theme.Bg;
            header.Paint += PaintHeader; header.MouseUp += (s, e) => HitClick(headHits, e.Location);
            header.MouseMove += (s, e) =>
            {
                header.Cursor = headHits.Any(h => h.Key.Contains(e.Location)) ? Cursors.Hand : Cursors.Default;
                bool inT = titleHitR.Contains(e.Location);
                if (inT != hotTitle) { hotTitle = inT; header.Invalidate(); }
                bool inR = refreshR.Contains(e.Location);
                if (inR != hotRefresh) { hotRefresh = inR; header.Invalidate(refreshR); }
                string t = statusR.Contains(e.Location) || refreshR.Contains(e.Location) ? StatusTip() : null;
                if (t != tipText) { tipText = t; tip.SetToolTip(header, t); }
            };
            header.Resize += (s, e) => LayoutHeader();
            header.MouseLeave += (s, e) => { if (hotTitle) { hotTitle = false; header.Invalidate(); } };

            // 한 줄 입력(머리 줄 가운데)
            quick = new SearchBox(k) { Hint = "" };
            quick.Radius = 19;
            quick.Box.Font = new Font("Malgun Gothic", 11f);
            header.Controls.Add(quick);
            quick.Box.TextChanged += (s, e) => UpdatePreview();
            quick.Box.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; QuickAdd(); }
                else if (e.KeyCode == Keys.Escape) { e.SuppressKeyPress = true; if (quick.Box.Text != "") quick.Box.Text = ""; else Hide(); }
            };

            side.Dock = DockStyle.Fill; side.BackColor = Theme.Bg2;
            // 오른쪽 칸: 위 = 메모(높이 조절 · 접기), 아래 = 고른 날 일정 · 다가오는 마감
            rightCol.Dock = DockStyle.Right; rightCol.Width = S(300); rightCol.BackColor = Theme.Bg2;
            memoPanel = new MemoPanel(app.Memo, k) { Dock = DockStyle.Top };
            memoPanel.OpenHeight = S(Math.Max(120, Math.Min(600, app.Cfg.GetInt("memoH", 340))));
            memoPanel.Height = memoPanel.OpenHeight;
            memoSplit.Dock = DockStyle.Top; memoSplit.Height = S(6); memoSplit.BackColor = Theme.Bg2; memoSplit.MinSize = S(110); memoSplit.MinExtra = S(160);
            memoSplit.SplitterMoved += (s, e) => { if (!memoPanel.Folded) { memoPanel.OpenHeight = memoPanel.Height; app.Cfg.Set("memoH", (int)Math.Round(memoPanel.Height / k)); } };
            memoSplit.Paint += (s, e) => { using (var p = new Pen(Theme.Line)) e.Graphics.DrawLine(p, S(20), memoSplit.Height / 2, memoSplit.Width - S(20), memoSplit.Height / 2); };
            memoPanel.FoldChanged += () => { memoPanel.Height = memoPanel.Folded ? S(60) : memoPanel.OpenHeight; memoSplit.Enabled = !memoPanel.Folded; app.Cfg.Set("memoFold", memoPanel.Folded); };
            if (app.Cfg.GetBool("memoFold", false)) memoPanel.SetFold(true);
            rightCol.Controls.Add(side); rightCol.Controls.Add(memoSplit); rightCol.Controls.Add(memoPanel);
            side.Paint += PaintSide;
            side.MouseUp += SideClick;
            pins = new Pins(app.Demo ? null : app.Cfg);                // 체험판은 설정 파일에 남기지 않음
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

            // 주간 보기: 같은 날을 고르고 있고 ‹ › 는 한 주씩
            week = new WeekView(k) { Dock = DockStyle.Fill, Store = app.Store, Visible = false };
            week.DayClicked += d => { month.Selected = d; var m0 = new DateTime(d.Year, d.Month, 1); if (m0 != month.Month) month.Month = m0; sideScroll = 0; side.Invalidate(); header.Invalidate(); UpdatePreview(); };
            week.SlotDoubleClicked += t => NewEventAt(t);
            week.EventClicked += e => Edit(e);
            week.EventMovedTo += MoveEvTo;
            week.EventRetimed += Retime;
            week.RangeCreated += (a, b) => { DemoTrace.T("range " + a.ToString("yyyy-MM-dd HH:mm") + " " + b.ToString("HH:mm")); Edit(new Ev { AllDay = false, Start = a, End = b, Color = Cat.GColor[Cat.OTHER] }); };
            week.TextDropped += (t, a, b, all) => AddDropped(t, a, b, all);
            month.TextDropped += (t, d) => AddDropped(t, d, d.AddDays(1), true);
            memoPanel.DragOut += () => Note(weekMode ? "달력의 시간 칸에 놓으면 1시간 일정, 맨 위 「종일」 줄에 놓으면 하루 종일 일정이 됩니다" : "날짜 칸에 놓으면 그 날 일정이 됩니다(주간 보기에서는 시간 칸에)");
            week.EventMenu += (e, p) => { menuEv = e; ShowEvMenu(week, p); };
            week.DayMenu += (d, p) => { menuDay = d; dayMenu.Show(week, p); };
            week.MouseWheel += (s, e) => GoMonth(e.Delta > 0 ? -1 : 1);
            weekMode = app.Cfg.GetBool("week", false);

            Controls.Add(week);
            Controls.Add(month);
            Controls.Add(rightCol);
            Controls.Add(header);

            moreMenu.Items.Add("새 일정 넣기        Ctrl + N", null, (s, e) => NewEvent(month.Selected));
            moreMenu.Items.Add("일정 찾기        Ctrl + F", null, (s, e) => OpenFind(null));
            moreMenu.Items.Add(new ToolStripSeparator());
            moreMenu.Items.Add("주간 업무 정리 복사 (금주 실적 · 차주 계획)", null, (s, e) => CopyWeekReport(DateTime.Today));
            moreMenu.Items.Add("기한 지난 마감 정리…", null, (s, e) => OpenOverdue());
            moreMenu.Items.Add("이 달 한눈에 (분류별 건수 · 시간)", null, (s, e) => OpenGlance());
            moreMenu.Items.Add("업무 꾸러미로 한꺼번에 넣기…", null, (s, e) => OpenKit(month.Selected));
            moreMenu.Items.Add(new ToolStripSeparator());
            moreMenu.Items.Add("이번 주 일정 글로 복사 (단톡방용)", null, (s, e) => { var mon = DateTime.Today.AddDays(-(((int)DateTime.Today.DayOfWeek + 6) % 7)); CopyText(mon, mon.AddDays(6)); });
            moreMenu.Items.Add("다음 주 일정 글로 복사", null, (s, e) => { var mon = DateTime.Today.AddDays(7 - (((int)DateTime.Today.DayOfWeek + 6) % 7)); CopyText(mon, mon.AddDays(6)); });
            moreMenu.Items.Add(new ToolStripSeparator());
            moreMenu.Items.Add("새로 고침        F5", null, (s, e) => ManualRefresh());
            moreMenu.Items.Add("휴대폰 · 다른 PC 와 연결…", null, (s, e) => app.OpenSetup());
            var legend = new ToolStripMenuItem("분류 색");
            for (int i = 0; i < Cat.Names.Length; i++)
            {
                var bmp = new Bitmap(S(12), S(12));
                using (var g = Graphics.FromImage(bmp)) { g.SmoothingMode = SmoothingMode.AntiAlias; using (var b = new SolidBrush(Cat.ColorOfCat(i))) g.FillEllipse(b, 1, 1, bmp.Width - 2, bmp.Height - 2); }
                legend.DropDownItems.Add(new ToolStripMenuItem(Cat.Names[i] + "   (#" + Cat.Names[i].Split('·')[0] + ")", bmp) { Enabled = true });
            }
            moreMenu.Items.Add(legend);
            moreMenu.Items.Add("한 줄 입력 쓰는 법", null, (s, e) => MessageBox.Show(
                "위 칸에 한 줄로 쓰고 Enter 를 누르면 일정이 들어갑니다.\n\n" +
                "· 날짜: 오늘 · 내일 · 모레 · 12/15 · 12월 15일 · 다음주 화 · 금요일 · 말일 · 다음 달 15일\n" +
                "· 기한: 5근무일 뒤 · 12/18부터 5근무일 · 3일 뒤 · 2주 뒤 (근무일은 주말 · 공휴일 빼고 셈)\n" +
                "· 반복: 매주 월 · 매주 수요일 · 매월 25일 (매일 · 격주는 아직 안 됨)\n" +
                "· 시간: 14시 · 오후 2시반 · 10:30 · 10~12시 (안 쓰면 하루 종일)\n" +
                "· 장소: @3층   · 분류: #교육 #회의 #보고 #출장 #개인\n\n" +
                "예)  내일 14시 드론 TF 회의 @3층\n      12/18부터 5근무일 결과보고 마감\n      매주 월 10시 팀 회의\n\n" +
                "Enter 전에 칸 오른쪽에 들어갈 날짜가 미리 보입니다. 쉬는 날이면 주황으로 알려 줍니다.\n" +
                "날짜를 안 쓰면 달력에서 고른 날에 넣습니다.\n\n" +
                "[끌어서 넣기 · 주간 보기]\n" +
                "· 메모의 한 줄을 잡고 달력으로 끌어 놓으면 그 시각에 1시간 일정이 됩니다(맨 위 「종일」 줄 = 하루 종일).\n" +
                "· 빈 시간 칸을 누른 채 아래로 그으면 그 시간만큼 새 일정을 만듭니다.\n" +
                "· 일정의 아래 끝을 잡고 끌면 끝나는 시각이 바뀝니다.\n" +
                "· 일정을 「종일」 줄 ↔ 시간 칸으로 옮기면 하루 종일 ↔ 시간 일정으로 바뀝니다.\n\n" +
                "[D-day 고정]\n" +
                "· 일정을 마우스 오른쪽 단추로 눌러 「D-day 칸에 고정」을 고르면 오른쪽 칸 맨 위에 늘 보입니다(5개까지).\n" +
                "· 줄을 누르면 그 날로 가고, × 를 누르면 고정이 풀립니다. 지난 지 30일이 넘으면 저절로 빠집니다.\n\n" +
                "[업무 꾸러미]\n" +
                "· [⋯] → 「업무 꾸러미로 한꺼번에 넣기」 또는 날짜를 마우스 오른쪽 단추로 눌러 고릅니다.\n" +
                "· 기준일(교육 시작 · 회의 · 훈련 날)을 고르면 결재 · 공문 · 점검 · 결과보고 날짜를 근무일로 세어 한꺼번에 넣습니다.\n" +
                "· [꾸러미 고치기]로 할 일 · 날짜를 기관 일정에 맞게 바꿀 수 있습니다.", "업무 달력"));
            Theme.DarkMenu(moreMenu);
            moreMenu.Font = Font;

            evMenu.Items.Add("열기 · 고치기", null, (s, e) => Edit(menuEv));
            evMenu.Items.Add("끝낸 일로 표시 / 되돌리기", null, (s, e) => ToggleDone(menuEv));
            evMenu.Items.Add("다음 날로 미루기", null, (s, e) => MoveEv(menuEv, menuEv.Start.Date.AddDays(1)));
            evMenu.Items.Add("복사해서 같은 일정 만들기", null, (s, e) => { var c = menuEv.Clone(); c.Id = null; c.Series = false; c.Title = c.CleanTitle; Edit(c); });
            evMenu.Items.Add(pinItem);
            pinItem.Click += (s, e) => TogglePin(menuEv);
            evMenu.Items.Add(new ToolStripSeparator());
            evMenu.Items.Add("지우기", null, (s, e) => Delete(menuEv));
            Theme.DarkMenu(evMenu);
            dayMenu.Items.Add("이 날 일정 넣기", null, (s, e) => NewEvent(menuDay));
            dayMenu.Items.Add("이 날을 기준일로 업무 꾸러미 넣기…", null, (s, e) => OpenKit(menuDay));
            dayMenu.Items.Add("이 날 일정 글로 복사", null, (s, e) => CopyText(menuDay, menuDay));
            dayMenu.Items.Add("이 주 업무 정리 복사 (실적 · 계획)", null, (s, e) => CopyWeekReport(menuDay));
            Theme.DarkMenu(dayMenu);
            evMenu.Font = dayMenu.Font = Font;
            LayoutHeader();

            app.Store.Changed += () => { if (!app.Store.Busy) pins.Sync(app.Store.Events, DateTime.Today); if (DemoTrace.On && !app.Store.Busy) DemoTrace.T("day " + month.Selected.ToString("yyyy-MM-dd") + " " + string.Join(",", app.Store.OnDay(month.Selected).Where(x => !x.Holiday).Select(x => x.CleanTitle))); month.Invalidate(); week.Invalidate(); side.Invalidate(); header.Invalidate(); AfterSync(); };
            spinTimer.Tick += (s, e) => { spin = (spin + 14) % 360; header.Invalidate(refreshR); };
            SetWeekMode(weekMode, false);
            UpdatePreview();
        }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            Theme.DarkFrame(Handle);
            Native.SendMessage(quick.Box.Handle, 0x1501, (IntPtr)1, "예) 내일 14시 TF 회의");
        }

        protected override void OnVisibleChanged(EventArgs e)
        {
            base.OnVisibleChanged(e);
            if (!Visible) { memoPanel.Flush(); if (app.Memo.Pending) app.Memo.Sync(); }     // 창을 닫을 때 메모를 바로 올림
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
            if (keyData == (Keys.Control | Keys.F)) { OpenFind(null); return true; }
            if (keyData == (Keys.Control | Keys.L)) { quick.Box.Focus(); return true; }
            if (keyData == (Keys.Control | Keys.T)) { GoToday(); return true; }
            if (keyData == Keys.F5) { ManualRefresh(); return true; }
            if (!quick.Box.Focused && !memoPanel.Box.Focused)
            {
                if (keyData == (Keys.Control | Keys.PageUp)) { GoMonth(-12); return true; }
                if (keyData == (Keys.Control | Keys.PageDown)) { GoMonth(12); return true; }
                if (keyData == (Keys.Control | Keys.G)) { OpenJump(); return true; }
                if (keyData == Keys.W || keyData == Keys.M) { SetWeekMode(keyData == Keys.W, true); return true; }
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
            // 화면 밖(뗀 모니터 · 배율 변경)에 있으면 안으로
            if (WindowState == FormWindowState.Normal)
            {
                var wa = Screen.FromRectangle(Bounds).WorkingArea;
                if (!wa.IntersectsWith(new Rectangle(Left + S(40), Top, Math.Max(1, Width - S(80)), S(40))) || Width > wa.Width || Height > wa.Height)
                {
                    Width = Math.Min(Width, wa.Width); Height = Math.Min(Height, wa.Height);
                    Location = new Point(wa.Left + (wa.Width - Width) / 2, wa.Top + (wa.Height - Height) / 2);
                }
            }
            app.Memo.SyncSoon(30);
            if (!Visible) Theme.ShowAnimated(this, S(14));
            if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
            Activate();
            Native.SetForegroundWindow(Handle);
            quick.Box.Focus();
            app.Refresh(true);                 // 창을 열 때마다 휴대폰에서 넣은 일정까지 새로 받음
        }

        // ── 달 넘기기 ────────────────────────────────────
        void GoMonth(int d)
        {
            if (weekMode && Math.Abs(d) == 1) { Select(month.Selected.AddDays(7 * d)); return; }   // 주간 보기: 한 주씩
            month.Month = month.Month.AddMonths(d);
            if (month.Selected.Month != month.Month.Month || month.Selected.Year != month.Month.Year)
                month.Selected = month.Month.Year == DateTime.Today.Year && month.Month.Month == DateTime.Today.Month ? DateTime.Today : month.Month;
            week.Selected = month.Selected;
            month.Invalidate(); week.Invalidate(); side.Invalidate(); LayoutHeader();
            app.Refresh(false);
        }
        void GoToday() { month.Month = new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1); Select(DateTime.Today); app.Refresh(false); }
        void Select(DateTime d)
        {
            month.Selected = d.Date;
            var m = new DateTime(d.Year, d.Month, 1);
            if (m != month.Month) { month.Month = m; app.Refresh(false); }
            sideScroll = 0;
            week.Selected = month.Selected;
            month.Invalidate(); week.Invalidate(); side.Invalidate(); LayoutHeader(); UpdatePreview();
        }
        void SetWeekMode(bool on, bool remember)
        {
            weekMode = on;
            if (remember) app.Cfg.Set("week", on ? 1 : 0);
            week.Selected = month.Selected;
            week.Visible = on; month.Visible = !on;
            (on ? (Control)week : month).Focus();
            LayoutHeader();
        }
        public DateTime ViewFrom { get { var a = month.GridStart; return a < DateTime.Today ? a : DateTime.Today; } }
        public DateTime ViewTo { get { var b = month.GridEnd; var t = DateTime.Today.AddDays(46); return b > t ? b : t; } }

        // ── 그리기: 머리 ─────────────────────────────────
        Rectangle statusR, moreR, refreshR;
        float spin;
        bool hotRefresh;
        bool manual;                         // [새로 고침]을 눌러 받는 중
        readonly Timer spinTimer = new Timer { Interval = 40 };

        /// <summary>[새로 고침]: 휴대폰 · 네이버 · 다른 PC 에서 넣은 일정까지 지금 받아 온다</summary>
        void ManualRefresh()
        {
            if (!app.Connected) { app.OpenSetup(); return; }
            manual = true;
            app.Refresh(true);
            if (app.Store.Busy) spinTimer.Start();
            header.Invalidate();
        }

        void AfterSync()
        {
            var st = app.Store;
            if (st.Busy) { if (!spinTimer.Enabled) spinTimer.Start(); return; }
            spinTimer.Stop();
            if (!manual) return;
            manual = false;
            if (st.LastError != null) MessageBox.Show("새로 받지 못했습니다.\n\n" + st.LastError, "새로 고침");
            else Note("새로 받았습니다 · " + st.LastSync.ToString("H:mm") + "  (휴대폰 · 다른 PC 일정 포함)");
        }
        int headLeft;                        // 달 제목 · 넘기기 단추가 끝나는 곳
        Rectangle titleHitR; bool hotTitle;

        public void DemoWeek()
        {
            SetWeekMode(true, false);
            var t = new Timer { Interval = 1500 };
            t.Tick += (s, e) => { t.Stop(); t.Dispose(); DemoTrace.T(memoPanel.Geo(1)); week.Invalidate(); };
            t.Start();
        }
        public void DemoQuick(string t)
        {
            quick.Box.Text = t; quick.Box.Focus(); quick.Box.SelectionStart = t.Length; UpdatePreview();
            var c = quick.Box.PointToScreen(new Point(Math.Min(S(40), quick.Box.Width / 4), quick.Box.Height / 2));
            DemoTrace.T("quickgeo " + c.X + "," + c.Y);                 // 시험이 입력 칸을 눌러 초점을 확실히 준다
        }

        public void OpenJump()
        {
            var at = header.PointToScreen(new Point(titleHitR.Left, titleHitR.Bottom + S(6)));
            JumpPicker.Open(this, k, at, month.Month, d =>
            {
                // 달을 골랐는데 그 달이 이번 달이면 오늘을 고른다
                if (d.Day == 1 && d.Year == DateTime.Today.Year && d.Month == DateTime.Today.Month) d = DateTime.Today;
                Select(d);
            });
        }

        void LayoutHeader()
        {
            if (quick == null) return;
            int h = S(40);
            string mt = month.Month.Month + "월";
            int x = S(20) + S(34) + S(14) + TextRenderer.MeasureText(mt, fMonth).Width + TextRenderer.MeasureText(month.Month.Year.ToString(), fYear).Width + S(8) + S(10);
            headLeft = x + S(10) + S(30) * 2 + S(6) + S(56) + S(92);
            int right = header.Width - S(20) - S(36) - S(12) - S(220);
            int w = Math.Min(S(560), right - headLeft - S(28));
            if (w < S(220)) w = Math.Max(S(160), right - headLeft - S(16));
            quick.Bounds = new Rectangle(Math.Max(headLeft + S(20), (right + headLeft) / 2 - w / 2), (header.Height - h) / 2, w, h);
            header.Invalidate();
        }

        void PaintHeader(object sender, PaintEventArgs e)
        {
            var g = e.Graphics; headHits.Clear();
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int cy = header.Height / 2;
            // 로고
            int m = S(34);
            Theme.DrawLogo(g, new RectangleF(S(20), cy - m / 2f, m, m));
            // 달: 「12월 2026」
            int x = S(20) + m + S(14);
            int titleX = x;
            string mt = month.Month.Month + "월";
            var ms = TextRenderer.MeasureText(g, mt, fMonth, Size.Empty, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, mt, fMonth, new Point(x, cy - ms.Height / 2), Theme.Text, TextFormatFlags.NoPadding);
            x += ms.Width + S(6);
            string yt = month.Month.Year.ToString();
            var ys = TextRenderer.MeasureText(g, yt, fYear, Size.Empty, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, yt, fYear, new Point(x, cy - ys.Height / 2 + S(3)), Theme.Dim, TextFormatFlags.NoPadding);
            // 「12월 2026 ▾」을 누르면 해 · 달 · 날짜로 바로 가기
            var titleR = new Rectangle(titleX - S(6), cy - S(20), x + ys.Width + S(16) - titleX, S(40));
            if (hotTitle) using (var p = Theme.Round(titleR, S(10))) using (var b = new SolidBrush(Color.FromArgb(26, Theme.Cyan))) g.FillPath(b, p);
            TextRenderer.DrawText(g, "▾", fSmall, new Point(x + ys.Width + S(1), cy - S(6)), hotTitle ? Theme.Cyan : Theme.Dim, TextFormatFlags.NoPadding);
            headHits.Add(new KeyValuePair<Rectangle, Action>(titleR, OpenJump));
            titleHitR = titleR;
            x += ys.Width + S(12) + S(10);
            var prev = new Rectangle(x, cy - S(15), S(30), S(30));
            var next = new Rectangle(prev.Right + S(2), prev.Top, S(30), S(30));
            DrawRoundGlyph(g, prev, "‹"); DrawRoundGlyph(g, next, "›");
            headHits.Add(new KeyValuePair<Rectangle, Action>(prev, () => GoMonth(-1)));
            headHits.Add(new KeyValuePair<Rectangle, Action>(next, () => GoMonth(1)));
            bool atToday = month.Month == new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1) && month.Selected == DateTime.Today;
            var todayR = new Rectangle(next.Right + S(6), prev.Top, S(54), S(30));
            using (var p = Theme.Round(todayR, S(15)))
            {
                if (!atToday) using (var b = new SolidBrush(Color.FromArgb(40, Theme.Cyan))) g.FillPath(b, p);
                using (var pen = new Pen(atToday ? Theme.Line : Color.FromArgb(160, Theme.Cyan))) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, "오늘", fSmall, todayR, atToday ? Theme.Dim : Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            headHits.Add(new KeyValuePair<Rectangle, Action>(todayR, GoToday));
            // 「월 | 주」 바꾸기
            var segR = new Rectangle(todayR.Right + S(8), prev.Top, S(84), S(30));
            using (var p = Theme.Round(segR, S(15))) using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            var mR = new Rectangle(segR.X + S(3), segR.Y + S(3), segR.Width / 2 - S(3), segR.Height - S(6));
            var wR = new Rectangle(segR.X + segR.Width / 2, segR.Y + S(3), segR.Width / 2 - S(3), segR.Height - S(6));
            using (var p = Theme.Round(weekMode ? wR : mR, mR.Height / 2f)) using (var b = new SolidBrush(Color.FromArgb(56, Theme.Cyan))) g.FillPath(b, p);
            TextRenderer.DrawText(g, "월", fSmall, mR, weekMode ? Theme.Dim : Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            TextRenderer.DrawText(g, "주", fSmall, wR, weekMode ? Theme.Cyan : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            headHits.Add(new KeyValuePair<Rectangle, Action>(mR, () => SetWeekMode(false, true)));
            headHits.Add(new KeyValuePair<Rectangle, Action>(wR, () => SetWeekMode(true, true)));

            // 오른쪽: ⋯ 메뉴 · 상태
            moreR = new Rectangle(header.Width - S(20) - S(36), cy - S(18), S(36), S(36));
            DrawRoundGlyph(g, moreR, "⋯");
            headHits.Add(new KeyValuePair<Rectangle, Action>(moreR, () => moreMenu.Show(header, new Point(moreR.Right - moreMenu.GetPreferredSize(Size.Empty).Width, moreR.Bottom + S(4)))));
            var st = app.Store;
            if (!app.Connected)
            {
                string t = "휴대폰과 연결";
                var ts = TextRenderer.MeasureText(g, t, fSmall);
                var r = new Rectangle(moreR.Left - S(12) - ts.Width - S(30), cy - S(15), ts.Width + S(30), S(30));
                using (var p = Theme.Round(r, S(15)))
                {
                    using (var b = new SolidBrush(Color.FromArgb(36, Theme.Orange))) g.FillPath(b, p);
                    using (var pen = new Pen(Color.FromArgb(150, Theme.Orange))) g.DrawPath(pen, p);
                }
                using (var b = new SolidBrush(Theme.Orange)) g.FillEllipse(b, r.X + S(12), cy - S(3), S(7), S(7));
                TextRenderer.DrawText(g, t, fSmall, new Rectangle(r.X + S(22), r.Y, r.Width - S(24), r.Height), Theme.Orange, TextFormatFlags.VerticalCenter);
                statusR = r;
                headHits.Add(new KeyValuePair<Rectangle, Action>(r, () => app.OpenSetup()));
            }
            else
            {
                // [↻ 새로 고침] 단추: 휴대폰 · 다른 PC 에서 넣은 일정을 바로 받아 온다
                string bt = st.Busy ? "받는 중…" : "새로 고침";
                var bs = TextRenderer.MeasureText(g, bt, fBold, Size.Empty, TextFormatFlags.NoPadding);
                var rb = new Rectangle(moreR.Left - S(10) - (bs.Width + S(46)), cy - S(17), bs.Width + S(46), S(34));
                bool hotR = rb.Contains(header.PointToClient(Cursor.Position));
                using (var p = Theme.Round(rb, S(17)))
                {
                    using (var b = new SolidBrush(hotR ? Color.FromArgb(60, Theme.Cyan) : Color.FromArgb(28, Theme.Cyan))) g.FillPath(b, p);
                    using (var pen = new Pen(Color.FromArgb(st.Busy ? 220 : 160, Theme.Cyan), S(1.2f))) g.DrawPath(pen, p);
                }
                // 도는 화살표
                float ic = S(16), icx = rb.X + S(14) + ic / 2f, icy = cy;
                var state = g.Save();
                g.TranslateTransform(icx, icy);
                if (st.Busy) g.RotateTransform(spin);
                using (var pen = new Pen(Theme.Cyan, S(2f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                {
                    g.DrawArc(pen, -ic / 2f + S(1), -ic / 2f + S(1), ic - S(2), ic - S(2), -60, 290);
                    float a = (float)(-60 * Math.PI / 180), rr = ic / 2f - S(1);
                    var tip = new PointF((float)Math.Cos(a) * rr, (float)Math.Sin(a) * rr);
                    using (var b = new SolidBrush(Theme.Cyan))
                        g.FillPolygon(b, new[] { new PointF(tip.X + S(4), tip.Y - S(1)), new PointF(tip.X - S(2.5f), tip.Y - S(4)), new PointF(tip.X - S(1), tip.Y + S(4)) });
                }
                g.Restore(state);
                TextRenderer.DrawText(g, bt, fBold, new Point(rb.X + S(34), cy - bs.Height / 2), Theme.Cyan, TextFormatFlags.NoPadding);
                headHits.Add(new KeyValuePair<Rectangle, Action>(rb, ManualRefresh));
                refreshR = rb;

                // 마지막으로 맞춘 시각(또는 연결 오류)
                Color dot = st.LastError != null ? Theme.Hex("FF6B6B") : Theme.Cyan;
                string t = st.LastError != null ? "연결 안 됨" : st.LastSync > DateTime.MinValue ? st.LastSync.ToString("H:mm") + " 맞춤" : "";
                var ts = TextRenderer.MeasureText(g, t, fSmall, Size.Empty, TextFormatFlags.NoPadding);
                var r = new Rectangle(rb.Left - S(12) - ts.Width - S(16), cy - S(12), ts.Width + S(16), S(24));
                if (t != "")
                {
                    using (var b = new SolidBrush(dot)) g.FillEllipse(b, r.X + S(1), cy - S(3), S(6), S(6));
                    TextRenderer.DrawText(g, t, fSmall, new Point(r.X + S(14), cy - ts.Height / 2), st.LastError != null ? dot : Theme.Dim, TextFormatFlags.NoPadding);
                }
                statusR = r;
                headHits.Add(new KeyValuePair<Rectangle, Action>(r, () => { if (st.LastError != null) MessageBox.Show(st.LastError, "연결 상태"); else ManualRefresh(); }));
            }
            using (var lp = new Pen(Theme.Line)) g.DrawLine(lp, 0, header.Height - 1, header.Width, header.Height - 1);
        }

        string StatusTip()
        {
            var st = app.Store;
            if (!app.Connected) return "지금은 이 PC 에만 저장됩니다.\n누르면 구글 캘린더에 연결해 휴대폰 · 네이버 캘린더 · 다른 PC 와 같은 일정을 봅니다.";
            if (st.LastError != null) return "구글 캘린더에 닿지 못했습니다(누르면 자세히). 마지막으로 받은 일정을 보여 줍니다.";
            return "구글 캘린더와 맞춘 시각: " + (st.LastSync > DateTime.MinValue ? st.LastSync.ToString("M/d H:mm") : "-") + "\n[새로 고침] 또는 F5: 휴대폰 · 다른 PC 에서 넣은 일정을 지금 받아 옵니다.\n(가만히 두어도 5분마다, 달력 창을 열 때마다 저절로 받습니다)";
        }

        void DrawRoundGlyph(Graphics g, Rectangle r, string glyph)
        {
            using (var p = Theme.Round(r, r.Height / 2f))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
            if (glyph == "‹" || glyph == "›")
            {
                Theme.Chevron(g, r, glyph == "‹" ? -1 : 1, Theme.Text, Math.Max(1.6f, 1.8f * k), S(4));
                return;
            }
            using (var f = new Font("Segoe UI Semibold", glyph == "⋯" ? 12f : 13f))
                TextRenderer.DrawText(g, glyph, f, new Rectangle(r.X, r.Y - S(1), r.Width, r.Height), Theme.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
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
            int pad = S(20), w = side.Width - pad * 2;
            int y = S(18) - sideScroll;
            y = DrawPins(g, pad, y, w);
            DateTime d = month.Selected;
            bool isToday = d == DateTime.Today;
            // 고른 날: 큰 숫자 + 요일
            string dn = d.Day.ToString();
            var ds = TextRenderer.MeasureText(g, dn, fBigDay, Size.Empty, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, dn, fBigDay, new Point(pad - S(2), y), isToday ? Theme.Cyan : Theme.Text, TextFormatFlags.NoPadding);
            int tx = pad + ds.Width + S(10);
            var hol = MonthView.HolidayName(app.Store.OnDay(d));
            string wd = d.ToString("M월") + " " + "일월화수목금토"[(int)d.DayOfWeek] + "요일";
            TextRenderer.DrawText(g, wd, fBold, new Point(tx, y + S(8)), Theme.Text, TextFormatFlags.NoPadding);
            string sub = hol ?? (isToday ? "오늘" : RelDay(d));
            TextRenderer.DrawText(g, sub, fSmall, new Point(tx, y + S(30)), hol != null ? MonthView.Sun : isToday ? Theme.Cyan : Theme.Dim, TextFormatFlags.NoPadding);
            var plusR = new Rectangle(side.Width - pad - S(34), y + S(8), S(34), S(34));
            using (var p = Theme.Round(plusR, S(17)))
            using (var b = new SolidBrush(Theme.Cyan)) g.FillPath(b, p);
            using (var pen = new Pen(Theme.Bg2, S(2)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
            {
                g.DrawLine(pen, plusR.X + plusR.Width / 2f, plusR.Y + S(10), plusR.X + plusR.Width / 2f, plusR.Bottom - S(10));
                g.DrawLine(pen, plusR.X + S(10), plusR.Y + plusR.Height / 2f, plusR.Right - S(10), plusR.Y + plusR.Height / 2f);
            }
            sideBtns.Add(new KeyValuePair<Rectangle, Action>(plusR, () => NewEvent(d)));
            y += Math.Max(ds.Height, S(52)) + S(14);

            var list = app.Store.OnDay(d).Where(x => !x.Holiday).ToList();
            if (list.Count == 0)
            {
                var er = new Rectangle(pad, y, w, S(64));
                using (var p = Theme.Round(er, S(10))) using (var pen = new Pen(Theme.Line) { DashStyle = DashStyle.Dash }) g.DrawPath(pen, p);
                TextRenderer.DrawText(g, "일정 없음", fBody, new Rectangle(er.X, er.Y + S(10), er.Width, S(22)), Theme.Muted, TextFormatFlags.HorizontalCenter);
                TextRenderer.DrawText(g, "위 칸에 한 줄로 쓰거나 + 를 누르세요", fSmall, new Rectangle(er.X, er.Y + S(34), er.Width, S(20)), Theme.Dim, TextFormatFlags.HorizontalCenter);
                sideBtns.Add(new KeyValuePair<Rectangle, Action>(er, () => NewEvent(d)));
                y += er.Height + S(8);
            }
            foreach (var ev in list) y = DrawAgendaItem(g, ev, pad, y, w, true);

            // 다가오는 마감
            var dl = app.Store.Events.Where(x => Cat.IsDeadline(x) && !x.Done && x.End > DateTime.Today && x.Start < DateTime.Today.AddDays(45))
                        .GroupBy(x => x.Key).Select(gr => gr.First()).OrderBy(x => x.Start).Take(5).ToList();
            y += S(22);
            TextRenderer.DrawText(g, "다가오는 마감", fSideHead, new Point(pad, y), Theme.Text, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, "45일 안", fSmall, new Rectangle(pad, y + S(2), side.Width - pad * 2, S(20)), Theme.Dim, TextFormatFlags.Right | TextFormatFlags.NoPadding);
            y += S(30);
            // 3.22: 기한이 지났는데 끝낸 일로 표시하지 않은 마감(받아 둔 범위)
            int over = OverdueWin.Pick(app.Store.Events, DateTime.Today).Count;
            if (over > 0)
            {
                var orr = new Rectangle(pad, y, w, S(34));
                using (var p = Theme.Round(orr, S(8)))
                {
                    using (var b = new SolidBrush(Color.FromArgb(28, Theme.Orange))) g.FillPath(b, p);
                    using (var pen = new Pen(Color.FromArgb(110, Theme.Orange))) g.DrawPath(pen, p);
                }
                TextRenderer.DrawText(g, "기한 지난 마감 " + over + "건 · 정리하기 ›", fSmall, Rectangle.Inflate(orr, -S(12), 0), Theme.Orange, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                sideBtns.Add(new KeyValuePair<Rectangle, Action>(orr, OpenOverdue));
                y += orr.Height + S(10);
            }
            if (dl.Count == 0) { TextRenderer.DrawText(g, "가까운 마감이 없습니다", fSmall, new Point(pad, y), Theme.Dim, TextFormatFlags.NoPadding); y += S(26); }
            foreach (var ev in dl)
            {
                int dd = (ev.Start.Date - DateTime.Today).Days;
                string dday = dd <= 0 ? "D-day" : "D-" + dd;
                Color dc = dd <= 0 ? Theme.Hex("FF6B6B") : dd <= 3 ? Theme.Orange : Theme.Cyan;
                var r = new Rectangle(pad, y, w, S(42));
                var dr = new Rectangle(r.X, r.Y + S(9), S(54), S(24));
                using (var p = Theme.Round(dr, S(12)))
                {
                    using (var b = new SolidBrush(Color.FromArgb(38, dc))) g.FillPath(b, p);
                    using (var pen = new Pen(Color.FromArgb(120, dc))) g.DrawPath(pen, p);
                }
                TextRenderer.DrawText(g, dday, fSmall, dr, dc, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
                TextRenderer.DrawText(g, ev.CleanTitle, fBody, new Rectangle(dr.Right + S(12), r.Y + S(2), r.Right - dr.Right - S(12), S(22)), Theme.Text, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.NoPadding);
                TextRenderer.DrawText(g, ev.Start.ToString("M/d") + " (" + Quick.WdName(ev.Start) + ")", fSmall, new Rectangle(dr.Right + S(12), r.Y + S(22), S(140), S(18)), Theme.Dim, TextFormatFlags.NoPadding);
                sideHits.Add(new KeyValuePair<Rectangle, Ev>(r, ev));
                y += S(46);
            }
            y += S(10);
            if (note != null && DateTime.Now < noteUntil)
            {
                var nr = new Rectangle(pad, y, w, S(44));
                using (var p = Theme.Round(nr, S(10))) using (var b = new SolidBrush(Color.FromArgb(34, Theme.Cyan))) g.FillPath(b, p);
                TextRenderer.DrawText(g, "✓  " + note, fSmall, Rectangle.Inflate(nr, -S(10), 0), Theme.Cyan, TextFormatFlags.WordBreak | TextFormatFlags.VerticalCenter);
                y += S(50);
            }
            sideMax = Math.Max(0, y + sideScroll - side.Height);
            if (sideScroll > sideMax) { sideScroll = sideMax; }
        }

        static string RelDay(DateTime d)
        {
            int n = (d - DateTime.Today).Days;
            if (n == 1) return "내일"; if (n == 2) return "모레"; if (n == -1) return "어제";
            return n > 0 ? n + "일 뒤" : (-n) + "일 전";
        }

        int sideMax;
        string note; DateTime noteUntil;
        void Note(string s) { note = s; noteUntil = DateTime.Now.AddSeconds(5); side.Invalidate(); var t = new Timer { Interval = 5200 }; t.Tick += (a, b) => { t.Dispose(); side.Invalidate(); }; t.Start(); }

        int DrawAgendaItem(Graphics g, Ev ev, int x, int y, int w, bool hit)
        {
            var c = Cat.ColorOf(ev);
            bool hasLoc = !string.IsNullOrEmpty(ev.Loc);
            int h = hasLoc ? S(56) : S(42);
            var r = new Rectangle(x, y, w, h);
            using (var p = Theme.Round(r, S(10)))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Color.FromArgb(90, Theme.Line))) g.DrawPath(pen, p);
            }
            using (var p = Theme.Round(new RectangleF(r.X + S(6), r.Y + S(9), S(4), r.Height - S(18)), S(2)))
            using (var b = new SolidBrush(c)) g.FillPath(b, p);
            string time = ev.AllDay ? ((ev.End - ev.Start).TotalDays > 1 ? "~" + ev.End.AddDays(-1).ToString("M/d") : "종일") : ev.Start.ToString("HH:mm");
            TextRenderer.DrawText(g, time, fSmall, new Rectangle(r.X + S(14), r.Y + S(6), S(52), S(26)), ev.Done ? Theme.Dim : Theme.Muted, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            using (var f = ev.Done ? new Font(fBody, FontStyle.Strikeout) : null)
                TextRenderer.DrawText(g, ev.CleanTitle, f ?? fBody, new Rectangle(r.X + S(66), r.Y + S(6), r.Width - S(74), S(26)), ev.Done ? Theme.Dim : Theme.Text, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            if (hasLoc)
                TextRenderer.DrawText(g, "@ " + ev.Loc, fSmall, new Rectangle(r.X + S(66), r.Y + S(30), r.Width - S(74), S(18)), Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            if (hit) sideHits.Add(new KeyValuePair<Rectangle, Ev>(r, ev));
            return y + h + S(8);
        }

        /// <summary>고정한 D-day: 오른쪽 칸 맨 위. 누르면 그 날로, × 는 고정 풀기</summary>
        int DrawPins(Graphics g, int pad, int y, int w)
        {
            if (pins == null || pins.Items.Count == 0) return y;
            var today = DateTime.Today;
            TextRenderer.DrawText(g, "D-day", fSideHead, new Point(pad, y), Theme.Text, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, "고정 " + pins.Items.Count + "/" + Pins.Max, fSmall, new Rectangle(pad, y + S(2), w, S(20)), Theme.Dim, TextFormatFlags.Right | TextFormatFlags.NoPadding);
            y += S(28);
            var geo = new System.Text.StringBuilder("pingeo");
            foreach (var p in pins.Sorted(today))
            {
                int n = (p.Start.Date - today).Days;
                Color dc = n < 0 ? Theme.Dim : n == 0 ? Theme.Hex("FF6B6B") : n <= 3 ? Theme.Orange : Theme.Cyan;
                var r = new Rectangle(pad, y, w, S(44));
                using (var path = Theme.Round(r, S(10))) using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, path);
                using (var path = Theme.Round(new RectangleF(r.X + S(6), r.Y + S(10), S(4), r.Height - S(20)), S(2))) using (var b = new SolidBrush(Cat.ColorOf(new Ev { Color = p.Color, Title = p.Title }))) g.FillPath(b, path);
                string dt = Pins.DText(p.Start, today);
                var dr = new Rectangle(r.X + S(16), r.Y, S(64), r.Height);
                TextRenderer.DrawText(g, dt, fBold, dr, dc, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                var xr = new Rectangle(r.Right - S(32), r.Y + S(10), S(24), S(24));
                int tx = dr.Right + S(4), tw = xr.Left - tx - S(4);
                TextRenderer.DrawText(g, p.Title, fBody, new Rectangle(tx, r.Y + S(4), tw, S(20)), n < 0 ? Theme.Muted : Theme.Text, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
                TextRenderer.DrawText(g, p.Start.ToString("yyyy. M. d.") + " (" + Quick.WdName(p.Start) + ")" + (p.AllDay ? "" : " " + p.Start.ToString("H:mm")), fSmall, new Rectangle(tx, r.Y + S(24), tw, S(16)), Theme.Dim, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
                using (var pen = new Pen(Theme.Dim, Math.Max(1f, k * 1.4f)) { StartCap = LineCap.Round, EndCap = LineCap.Round })
                {
                    int c = S(5);
                    g.DrawLine(pen, xr.X + xr.Width / 2 - c, xr.Y + xr.Height / 2 - c, xr.X + xr.Width / 2 + c, xr.Y + xr.Height / 2 + c);
                    g.DrawLine(pen, xr.X + xr.Width / 2 + c, xr.Y + xr.Height / 2 - c, xr.X + xr.Width / 2 - c, xr.Y + xr.Height / 2 + c);
                }
                var pp = p;
                sideBtns.Add(new KeyValuePair<Rectangle, Action>(xr, () => { pins.Remove(pp); DemoTrace.T("pin x " + pp.Title + " n=" + pins.Items.Count); Note("D-day 칸에서 뺐습니다: " + pp.Title); side.Invalidate(); }));
                sideBtns.Add(new KeyValuePair<Rectangle, Action>(r, () => { Select(pp.Start.Date); DemoTrace.T("pin go " + month.Selected.ToString("yyyy-MM-dd")); }));
                if (DemoTrace.On) { var o = side.PointToScreen(Point.Empty); geo.Append(" " + p.Title.Replace(" ", "_") + "=" + (o.X + r.X + r.Width / 3) + "," + (o.Y + r.Y + r.Height / 2) + "," + (o.X + xr.X + xr.Width / 2) + "," + (o.Y + xr.Y + xr.Height / 2) + "," + dt + "," + p.Start.ToString("yyyy-MM-dd")); }
                y += r.Height + S(6);
            }
            if (DemoTrace.On) { var s = geo.ToString(); if (s != lastPinGeo) { lastPinGeo = s; DemoTrace.T(s); } }
            return y + S(14);
        }
        string lastPinGeo;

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

        // ── 3.25 D-day 고정 칸 ───────────────────────────
        Pins pins;
        readonly ToolStripMenuItem pinItem = new ToolStripMenuItem("D-day 칸에 고정");
        void TogglePin(Ev e)
        {
            if (e == null) return;
            bool had = pins.Has(e);
            if (!pins.Toggle(e)) { Note("D-day 칸은 " + Pins.Max + "개까지입니다. 하나를 풀고 다시 고정하세요(오른쪽 칸 맨 위 ×)"); return; }
            DemoTrace.T("pin " + (had ? "off " : "on ") + e.CleanTitle + " n=" + pins.Items.Count);
            Note(had ? "D-day 칸에서 뺐습니다: " + e.CleanTitle : "D-day 칸에 고정했습니다: " + e.CleanTitle + " (" + Pins.DText(e.Start, DateTime.Today) + ")");
            sideScroll = 0; side.Invalidate();
        }

        void ShowEvMenu(Control c, Point p)
        {
            bool ed = menuEv != null && menuEv.Editable;
            pinItem.Text = pins.Has(menuEv) ? "D-day 칸에서 빼기" : "D-day 칸에 고정";
            foreach (ToolStripItem it in evMenu.Items) if (!(it is ToolStripSeparator) && it != pinItem && it.Text != "열기 · 고치기" && !it.Text.StartsWith("복사")) it.Enabled = ed;
            evMenu.Show(c, p);
        }

        // ── 한 줄 입력 ───────────────────────────────────
        void UpdatePreview()
        {
            string t = quick.Box.Text.Trim();
            if (t == "") { quick.SetHint("", Theme.Dim, false); return; }
            var r = Quick.Parse(t, DateTime.Today, month.Selected);
            if (r.Error != null) { quick.SetHint(r.Error, Theme.Orange, false); return; }
            var e = r.Ev;
            string when = e.Start.ToString("M/d") + "(" + Quick.WdName(e.Start) + ") " + (e.AllDay ? "종일" : e.Start.ToString("H:mm"));
            string rep = r.Repeat == "weekly" ? " · 매주" : r.Repeat == "monthly" ? " · 매월" : r.Repeat == "lunar" ? " · 매년 음력(" + Lunar.Years + "년 치)" : "";
            quick.SetHint(when + rep + (r.Note != null ? " · " + r.Note : " · " + Cat.Names[Cat.Of(e)]) + "  ↵", r.Note != null && r.Note.Contains("쉬는 날") ? Theme.Orange : Theme.Cyan, true);
        }

        public void FlushMemo() { memoPanel.Flush(); }

        void QuickAdd()
        {
            string t = quick.Box.Text.Trim();
            if (t == "") return;
            var r = Quick.Parse(t, DateTime.Today, month.Selected);
            if (r.Error != null) return;
            if (!app.EnsureConnected()) return;
            quick.Box.Text = "";
            Select(r.Ev.Start.Date);
            app.Store.Save(r.Ev, r.Repeat, err => { if (err != null) MessageBox.Show("구글 캘린더에 넣지 못했습니다.\n\n" + err, "일정 넣기"); else Note("넣었습니다: " + r.Ev.Title + " · " + r.Ev.Start.ToString("M/d") + "(" + Quick.WdName(r.Ev.Start) + ")" + (r.Repeat == "weekly" ? " 매주" : r.Repeat == "monthly" ? " 매월" : r.Repeat == "lunar" ? " · 매년 음력 " + Lunar.Years + "년 치" : "")); });
        }

        // ── 일정 넣기 · 고치기 · 옮기기 · 지우기 ───────────
        void NewEventAt(DateTime t)
        {
            var e = new Ev { AllDay = false, Start = t, End = t.AddHours(1), Color = Cat.GColor[Cat.OTHER] };
            Edit(e);
        }
        /// <summary>주간 보기: 아래 끝을 끌어 길이 바꾸기 · 종일 줄 ↔ 시간 칸으로 옮기기</summary>
        void Retime(Ev e, DateTime s, DateTime en, bool all)
        {
            if (e == null || !e.Editable || !app.EnsureConnected()) return;
            var c = e.Clone();
            c.Start = s; c.End = en; c.AllDay = all;
            DemoTrace.T("retime " + c.CleanTitle + " " + (all ? "all " + s.ToString("yyyy-MM-dd") : s.ToString("yyyy-MM-dd HH:mm") + " " + en.ToString("HH:mm")));
            app.Store.Save(c, null, err =>
            {
                if (err != null) { Note("바꾸지 못했습니다: " + err); return; }
                Note(c.CleanTitle + " → " + c.Start.ToString("M/d") + "(" + Quick.WdName(c.Start) + ") " + (all ? "종일" : c.Start.ToString("H:mm") + "–" + c.End.ToString("H:mm")));
            });
        }

        /// <summary>메모 줄 · 다른 프로그램 글을 달력에 놓음 → 바로 일정(고치려면 일정을 누름)</summary>
        void AddDropped(string text, DateTime s, DateTime en, bool all)
        {
            if (!app.EnsureConnected()) return;
            var ev = DropText.ToEv(text, s, en, all);
            DemoTrace.T("drop " + ev.Title + " | " + (all ? "all " + ev.Start.ToString("yyyy-MM-dd") : ev.Start.ToString("yyyy-MM-dd HH:mm") + " " + ev.End.ToString("HH:mm")) + (ev.Loc != "" ? " @" + ev.Loc : ""));
            app.Store.Save(ev, null, err =>
            {
                if (err != null) { Note("넣지 못했습니다: " + err); return; }
                Note("「" + ev.Title + "」 → " + ev.Start.ToString("M/d") + "(" + Quick.WdName(ev.Start) + ") " + (all ? "종일" : ev.Start.ToString("H:mm") + "–" + ev.End.ToString("H:mm")) + " · 고치려면 일정을 누르세요");
            });
        }

        /// <summary>주간 보기에서 끌어 옮김: 시간 일정은 새 시작 시각으로(길이 그대로), 하루 종일은 새 날짜로</summary>
        void MoveEvTo(Ev e, DateTime to)
        {
            if (e == null || !e.Editable) return;
            if (e.AllDay) { MoveEv(e, to.Date); return; }
            if (!app.EnsureConnected()) return;
            var c = e.Clone();
            var shift = to - e.Start;
            c.Start = e.Start + shift; c.End = e.End + shift;
            app.Store.Save(c, null, err => { if (err != null) MessageBox.Show("옮기지 못했습니다.\n\n" + err, "일정"); else Note(c.CleanTitle + " → " + c.Start.ToString("M/d") + "(" + Quick.WdName(c.Start) + ") " + c.Start.ToString("H:mm")); });
        }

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
                else if (r == DialogResult.Abort && f.DeleteAll && !e.Series && Lunar.IsSeries(e.Desc))
                {
                    if (!app.EnsureConnected()) return;
                    Note("해마다 넣은 「" + e.CleanTitle + "」을(를) 찾아 지우는 중…");
                    app.Store.RemoveLunar(e, (n, err) => Note(err != null ? "다 지우지 못했습니다(" + n + "건 지움): " + err : "해마다 넣은 「" + e.CleanTitle + "」 " + n + "건을 지웠습니다"));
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
        // ── 3.22 찾기 · 주간 정리 · 기한 지난 마감 · 한 달 한눈에 ─────
        public void OpenFind(string q)
        {
            var f = new FindWin(app, k, d => { if (weekMode) SetWeekMode(false, false); Select(d); }, q);
            f.Show(this);
        }
        public void OpenOverdue()
        {
            var f = new OverdueWin(app, k, ev => { if (!ev.Done) ToggleDone(ev); }, ev => MoveEv(ev, DateTime.Today));
            f.FormClosed += (s, e) => side.Invalidate();
            f.Show(this);
        }
        public void OpenKit(DateTime baseDay)
        {
            DemoTrace.T("kit open " + baseDay.ToString("yyyy-MM-dd"));
            KitWin w;
            try { w = MakeKit(baseDay); }
            catch (Exception ex) { DemoTrace.T("kit error " + ex.GetType().Name + " " + ex.Message.Replace("\n", " ")); Program.LogError(ex); Note("업무 꾸러미 창을 열지 못했습니다: " + ex.Message); return; }
            w.Show(this);
        }
        KitWin MakeKit(DateTime baseDay)
        {
            return new KitWin(app, k, baseDay, (evs, name) =>
            {
                Note(name + " " + evs.Count + "건을 넣는 중…");
                app.Store.SaveMany(evs, "kit " + name.Replace(" ", "_"), err => Note(err ?? (name + " " + evs.Count + "건을 넣었습니다(" + evs.Min(x => x.Start).ToString("M/d") + " ~ " + evs.Max(x => x.Start).ToString("M/d") + ")")));
                Select(evs.Min(x => x.Start).Date);
            });
        }
        public void OpenGlance() { new GlanceWin(app, k, month.Month).Show(this); }
        public void CopyWeekReport(DateTime anyDay)
        {
            var mon = WeekReport.Monday(anyDay);
            Note("주간 업무 정리를 만드는 중…");
            Fetch.Range(app.Store, mon.AddDays(-1), mon.AddDays(22), this, (evs, err) =>
            {
                string t = WeekReport.Build(evs, mon, DateTime.Today);
                try { Clipboard.SetText(t); Note("주간 업무 정리를 복사했습니다" + (err != null ? "(받아 둔 일정으로만)" : "") + ". 한글 · 메일 · 단톡방에 Ctrl + V"); }
                catch { Note("복사하지 못했습니다. 다시 눌러 보세요."); }
            });
        }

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
