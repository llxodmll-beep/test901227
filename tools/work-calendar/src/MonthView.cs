// 월간 달력 칸: 날짜 · 휴일 · 일정 막대를 직접 그리고, 일정을 끌어서 다른 날로 옮긴다
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Linq;
using System.Windows.Forms;

namespace TaePlan
{
    class MonthView : Control
    {
        DateTime month = new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1);
        /// <summary>보는 달. 바꾸면 옆으로 살짝 밀리며 넘어간다</summary>
        public DateTime Month
        {
            get { return month; }
            set
            {
                if (value == month) return;
                if (IsHandleCreated && Visible && Width > 0 && Height > 0 && !capturing) StartSlide(value > month ? 1 : -1);
                month = value;
            }
        }

        // ── 달 넘김 움직임 ──────────────────────────────
        Bitmap slideOld; int slideDir; int slideStart; bool capturing;
        readonly Timer slideTimer = new Timer { Interval = 15 };
        const int SlideMs = 220;
        void StartSlide(int dir)
        {
            try
            {
                var old = new Bitmap(Width, Height);
                capturing = true;
                using (var g = Graphics.FromImage(old)) PaintCore(g);
                capturing = false;
                if (slideOld != null) slideOld.Dispose();
                slideOld = old; slideDir = dir; slideStart = Environment.TickCount;
                slideTimer.Start();
            }
            catch { capturing = false; }
        }
        float SlideP { get { return Math.Min(1f, (Environment.TickCount - slideStart) / (float)SlideMs); } }
        public DateTime Selected = DateTime.Today;
        public Store Store;
        public event Action<DateTime> DayClicked, DayDoubleClicked;
        public event Action<Ev> EventClicked;
        public event Action<Ev, DateTime> EventMoved;
        public event Action<Ev, Point> EventMenu;
        public event Action<DateTime, Point> DayMenu;
        public event Action<string, DateTime> TextDropped;   // 메모 줄 · 다른 프로그램 글을 그 날(종일)로
        bool extDrop;

        class Hit { public Rectangle R; public Ev E; public DateTime Day; }
        readonly List<Hit> hits = new List<Hit>();
        readonly List<KeyValuePair<Rectangle, DateTime>> moreHits = new List<KeyValuePair<Rectangle, DateTime>>();
        readonly float k;
        Font fNum, fChip, fHead, fSmall, fTime;
        Hit downHit; Point downPt; bool dragging; DateTime? dropDay;
        DateTime? hoverDay;
        protected override void OnMouseLeave(EventArgs e) { if (hoverDay != null) { hoverDay = null; Invalidate(); } base.OnMouseLeave(e); }

        public static readonly Color Sun = Theme.Hex("FF6B6B");
        public static readonly Color Sat = Theme.Hex("6FA8FF");

        public MonthView(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
            BackColor = Theme.Bg; AllowDrop = true;
            fNum = new Font("Segoe UI Semibold", 10.5f);
            fChip = new Font("Malgun Gothic", 9.5f);
            fHead = new Font("Malgun Gothic", 9f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 8.5f);
            fTime = new Font("Segoe UI", 8.5f);
            slideTimer.Tick += (s, e) =>
            {
                if (SlideP >= 1f) { slideTimer.Stop(); if (slideOld != null) { slideOld.Dispose(); slideOld = null; } }
                Invalidate();
            };
        }

        int S(float v) { return (int)Math.Round(v * k); }

        public DateTime GridStart { get { return Month.AddDays(-(int)Month.DayOfWeek); } }
        public DateTime GridEnd { get { return GridStart.AddDays(42); } }

        int HeadH { get { return S(30); } }
        /// <summary>그 달에 필요한 주 수(4~6) — 빈 줄 없이 칸을 크게</summary>
        public int Rows { get { return (int)Math.Ceiling(((int)Month.DayOfWeek + DateTime.DaysInMonth(Month.Year, Month.Month)) / 7.0); } }
        Rectangle Cell(int i)
        {
            int col = i % 7, row = i / 7;
            float cw = Width / 7f, ch = (Height - HeadH) / (float)Rows;
            int x0 = (int)Math.Round(col * cw), x1 = (int)Math.Round((col + 1) * cw);
            int y0 = HeadH + (int)Math.Round(row * ch), y1 = HeadH + (int)Math.Round((row + 1) * ch);
            return new Rectangle(x0, y0, x1 - x0, y1 - y0);
        }

        public static string HolidayName(IEnumerable<Ev> evs) { var h = evs.FirstOrDefault(e => e.Holiday); return h == null ? null : h.Title; }

        protected override void OnPaint(PaintEventArgs e)
        {
            if (slideOld == null) { PaintCore(e.Graphics); return; }
            // 새 달은 옆에서 밀려 들어오고, 앞 달은 반대로 빠지며 흐려진다
            float p = SlideP, ease = 1 - (float)Math.Pow(1 - p, 3);
            using (var now = new Bitmap(Width, Height))
            {
                using (var g2 = Graphics.FromImage(now)) PaintCore(g2);
                var g = e.Graphics;
                g.Clear(Theme.Bg);
                int dist = S(46);
                int head = HeadH;
                // 요일 줄은 그대로
                g.DrawImage(now, new Rectangle(0, 0, Width, head), new Rectangle(0, 0, Width, head), GraphicsUnit.Pixel);
                g.SetClip(new Rectangle(0, head, Width, Height - head));
                DrawFaded(g, slideOld, -slideDir * dist * ease, 1 - ease);
                DrawFaded(g, now, slideDir * dist * (1 - ease), ease);
                g.ResetClip();
            }
        }

        static void DrawFaded(Graphics g, Bitmap b, float dx, float alpha)
        {
            if (alpha <= 0.01f) return;
            using (var ia = new System.Drawing.Imaging.ImageAttributes())
            {
                ia.SetColorMatrix(new System.Drawing.Imaging.ColorMatrix { Matrix33 = Math.Min(1f, alpha) });
                g.DrawImage(b, new Rectangle((int)dx, 0, b.Width, b.Height), 0, 0, b.Width, b.Height, GraphicsUnit.Pixel, ia);
            }
        }

        void PaintCore(Graphics g)
        {
            g.Clear(Theme.Bg);
            g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
            hits.Clear(); moreHits.Clear();
            string[] wd = { "일", "월", "화", "수", "목", "금", "토" };
            for (int c = 0; c < 7; c++)
            {
                var r = Cell(c); r = new Rectangle(r.X, 0, r.Width, HeadH);
                TextRenderer.DrawText(g, wd[c], fHead, r, c == 0 ? Color.FromArgb(200, Sun) : c == 6 ? Color.FromArgb(200, Sat) : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            }
            using (var lp = new Pen(Color.FromArgb(34, Theme.Muted))) g.DrawLine(lp, S(8), HeadH - 1, Width - S(8), HeadH - 1);

            DateTime today = DateTime.Today, start = GridStart;
            int cells = Rows * 7;
            for (int i = 0; i < cells; i++)
            {
                DateTime d = start.AddDays(i);
                var r = Cell(i);
                int col = i % 7;
                bool inMonth = d.Month == Month.Month;
                var evs = Store == null ? new List<Ev>() : Store.OnDay(d).ToList();
                string hol = HolidayName(evs);
                // 바탕
                // 칸: 선 대신 아주 옅은 줄, 고른 날 · 마우스 올린 날은 둥근 판
                using (var lp = new Pen(Color.FromArgb(20, Theme.Muted)))
                {
                    if (col < 6) g.DrawLine(lp, r.Right - 1, r.Top + S(10), r.Right - 1, r.Bottom - S(10));
                    if (i < cells - 7) g.DrawLine(lp, r.Left + S(10), r.Bottom - 1, r.Right - S(10), r.Bottom - 1);
                }
                var card = new Rectangle(r.X + S(3), r.Y + S(3), r.Width - S(6), r.Height - S(6));
                Color? fill = null;
                if (d == Selected.Date) fill = Theme.Hex("10224D");
                else if ((dragging || extDrop) && dropDay == d) fill = Theme.Hex("163463");
                else if (hoverDay == d) fill = Theme.Hex("0D1B3E");
                else if (d == today) fill = Theme.Hex("0C1A3C");
                if (fill != null)
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    using (var p = Theme.Round(card, S(10)))
                    {
                        using (var b = new SolidBrush(fill.Value)) g.FillPath(b, p);
                        if (d == Selected.Date) using (var pen = new Pen(Color.FromArgb(120, Theme.Cyan), Math.Max(1f, k))) g.DrawPath(pen, p);
                    }
                    g.SmoothingMode = SmoothingMode.Default;
                }

                // 날짜 숫자
                Color nc = hol != null || col == 0 ? Sun : col == 6 ? Sat : Theme.Text;
                if (!inMonth) nc = Color.FromArgb(60, nc);
                string num = d.Day == 1 ? d.Month + "/" + d.Day : d.Day.ToString();
                var ns = TextRenderer.MeasureText(g, num, fNum, Size.Empty, TextFormatFlags.NoPadding);
                var nr = new Rectangle(r.X + S(8), r.Y + S(6), ns.Width, ns.Height);
                if (d == today)
                {
                    int dia = Math.Max(ns.Width, ns.Height) + S(8);
                    var cr = new RectangleF(nr.X + ns.Width / 2f - dia / 2f, nr.Y + ns.Height / 2f - dia / 2f, dia, dia);
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    using (var b = new SolidBrush(Theme.Cyan))
                        if (d.Day == 1) using (var p = Theme.Round(cr.Width < ns.Width + S(10) ? new RectangleF(nr.X - S(5), cr.Y, ns.Width + S(10), dia) : cr, dia / 2)) g.FillPath(b, p);
                        else g.FillEllipse(b, cr);
                    g.SmoothingMode = SmoothingMode.Default;
                    nc = Theme.Bg2;
                }
                TextRenderer.DrawText(g, num, fNum, nr.Location, nc, TextFormatFlags.NoPadding);
                if (hol == null && inMonth)
                {
                    // 음력 초하루 · 보름만 작게(네이버 캘린더처럼 칸 오른쪽 위)
                    var lu = Lunar.Of(d);
                    if (lu != null && (lu.Value.Day == 1 || lu.Value.Day == 15))
                        TextRenderer.DrawText(g, Lunar.Short(d), fSmall, new Rectangle(nr.Right + S(6), nr.Y, r.Right - nr.Right - S(12), ns.Height), Theme.Dim, TextFormatFlags.Right | TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding);
                }
                if (hol != null)
                    TextRenderer.DrawText(g, hol, fSmall, new Rectangle(nr.Right + S(8), nr.Y, r.Right - nr.Right - S(12), ns.Height),
                        Color.FromArgb(inMonth ? 255 : 110, Sun), TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding);

                // 일정 막대
                int chipH = S(23), gap = S(3), y = r.Y + S(33);
                var list = evs.Where(x => !x.Holiday).ToList();
                int room = Math.Max(0, (r.Bottom - S(4) - y) / (chipH + gap));
                int show = list.Count <= room ? list.Count : Math.Max(0, room - 1);
                for (int j = 0; j < show; j++)
                {
                    var ev = list[j];
                    var cr = new Rectangle(r.X + S(6), y, r.Width - S(12), chipH);
                    DrawChip(g, ev, cr, d, col, inMonth);
                    hits.Add(new Hit { R = cr, E = ev, Day = d });
                    y += chipH + gap;
                }
                if (show < list.Count)
                {
                    var mr = new Rectangle(r.X + S(8), y, r.Width - S(12), chipH);
                    string more = "+" + (list.Count - show) + "개 더";
                    var msz = TextRenderer.MeasureText(g, more, fSmall, Size.Empty, TextFormatFlags.NoPadding);
                    mr = new Rectangle(r.X + S(6), y, Math.Min(r.Width - S(12), msz.Width + S(14)), chipH);
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    using (var p = Theme.Round(mr, chipH / 2f)) using (var b = new SolidBrush(Color.FromArgb(30, Theme.Cyan))) g.FillPath(b, p);
                    g.SmoothingMode = SmoothingMode.Default;
                    TextRenderer.DrawText(g, more, fSmall, mr, Theme.Cyan, TextFormatFlags.VerticalCenter | TextFormatFlags.HorizontalCenter | TextFormatFlags.NoPadding);
                    moreHits.Add(new KeyValuePair<Rectangle, DateTime>(mr, d));
                }
            }
            // 여러 날 일정의 제목: 이어진 띠 폭 전체에 한 번만(칸마다 잘리지 않게)
            foreach (var grp in barSegs.GroupBy(b => b.E))
            {
                var segs = grp.OrderBy(b => b.R.Y).ThenBy(b => b.R.X).ToList();
                for (int a = 0; a < segs.Count; a++)
                {
                    if (!segs[a].First) continue;
                    var u = segs[a].R;
                    for (int b2 = a + 1; b2 < segs.Count; b2++)
                    {
                        var nx = segs[b2].R;
                        if (nx.Y != u.Y || nx.X - u.Right > S(16) || segs[b2].First) break;
                        u = Rectangle.FromLTRB(u.Left, u.Top, nx.Right, u.Bottom);
                    }
                    var ev = segs[a].E; bool im = segs[a].InMonth;
                    var tr = new Rectangle(u.X + S(9), u.Y, u.Width - S(12), u.Height);
                    var fc = ev.Done ? Theme.Dim : Theme.Text;
                    if (!im) fc = Color.FromArgb(120, fc);
                    using (var f = ev.Done ? new Font(fChip, FontStyle.Strikeout) : null)
                        TextRenderer.DrawText(g, ev.CleanTitle, f ?? fChip, tr, fc, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine | TextFormatFlags.EndEllipsis);
                }
            }
            barSegs.Clear();
            // 끄는 중인 일정 그림자
            if (dragging && downHit != null)
            {
                var p = PointToClient(Cursor.Position);
                var gr = new Rectangle(p.X - downHit.R.Width / 2, p.Y - downHit.R.Height / 2, downHit.R.Width, downHit.R.Height);
                DrawChip(g, downHit.E, gr, downHit.E.Start.Date, 0, true, 200);
            }
        }

        void DrawChip(Graphics g, Ev ev, Rectangle cr, DateTime d, int col, bool inMonth, int alpha = 255)
        {
            var c = Cat.ColorOf(ev);
            int a = inMonth ? alpha : 110;
            bool first = !ev.AllDay || ev.Start.Date == d || col == 0;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            bool multi = ev.AllDay && (ev.End - ev.Start).TotalDays > 1;
            float rad = S(6);
            if (ev.AllDay)
            {
                // 하루 종일: 색 띠(여러 날이면 이어지게)
                bool last = ev.End.Date.AddDays(-1) == d || col == 6;
                // 이웃 칸과 겹치지 않게 칸 경계까지만 이어 그린다(겹치면 이음매가 진해 보임)
                int ext = S(6);
                var rr = new RectangleF(cr.X - (first || !multi ? 0 : ext), cr.Y, cr.Width + (first || !multi ? 0 : ext) + (last || !multi ? 0 : ext), cr.Height);
                if (multi && !(first && last)) g.SmoothingMode = SmoothingMode.None;
                using (var p = first && last || !multi ? Theme.Round(rr, rad) : SidesRound(rr, first ? rad : 0, last ? rad : 0))
                using (var b = new SolidBrush(Color.FromArgb(ev.Done ? a / 4 : a * 92 / 255, c))) g.FillPath(b, p);
                if (first)
                    using (var p = Theme.Round(new RectangleF(rr.X, rr.Y, S(4), rr.Height), S(2)))
                    using (var b = new SolidBrush(Color.FromArgb(a, c))) g.FillPath(b, p);
            }
            else
            {
                // 시간 일정: 옅은 색 판 + 색 점
                using (var p = Theme.Round(cr, rad))
                using (var b = new SolidBrush(Color.FromArgb(ev.Done ? a / 10 : a * 34 / 255, c))) g.FillPath(b, p);
                using (var b = new SolidBrush(Color.FromArgb(a, c))) g.FillEllipse(b, cr.X + S(6), cr.Y + cr.Height / 2f - S(3), S(6), S(6));
            }
            g.SmoothingMode = SmoothingMode.Default;
            if (multi && alpha == 255) { barSegs.Add(new BarSeg { E = ev, R = cr, First = first, InMonth = inMonth }); return; }
            if (!first) return;
            var tr = new Rectangle(cr.X + (ev.AllDay ? S(9) : S(16)), cr.Y, cr.Width - (ev.AllDay ? S(12) : S(19)), cr.Height);
            const TextFormatFlags F = TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine;
            var fc = ev.Done ? Theme.Dim : Theme.Text;
            if (!inMonth) fc = Color.FromArgb(120, fc);
            using (var f = ev.Done ? new Font(fChip, FontStyle.Strikeout) : null)
            {
                if (!ev.AllDay)
                {
                    // 시각은 흐리게, 제목은 또렷하게
                    string tm = ev.Start.ToString("H:mm");
                    var tsz = TextRenderer.MeasureText(g, tm, fTime, Size.Empty, TextFormatFlags.NoPadding);
                    if (tr.Width > tsz.Width + S(78))   // 좁으면 시각을 빼고 제목을 살린다
                    {
                        TextRenderer.DrawText(g, tm, fTime, new Rectangle(tr.X, tr.Y, tsz.Width, tr.Height), inMonth ? Theme.Muted : Color.FromArgb(110, Theme.Muted), F);
                        tr = new Rectangle(tr.X + tsz.Width + S(5), tr.Y, tr.Width - tsz.Width - S(5), tr.Height);
                    }
                }
                TextRenderer.DrawText(g, ev.CleanTitle, f ?? fChip, tr, fc, F | TextFormatFlags.EndEllipsis);
            }
        }

        /// <summary>왼쪽 · 오른쪽 끝만 둥근 막대(여러 날 일정의 시작 · 끝)</summary>
        static GraphicsPath SidesRound(RectangleF r, float left, float right)
        {
            var p = new GraphicsPath();
            if (left > 0) { p.AddArc(r.X, r.Y, left * 2, left * 2, 180, 90); } else p.AddLine(r.X, r.Y, r.X, r.Y);
            if (right > 0) { p.AddArc(r.Right - right * 2, r.Y, right * 2, right * 2, 270, 90); p.AddArc(r.Right - right * 2, r.Bottom - right * 2, right * 2, right * 2, 0, 90); }
            else { p.AddLine(r.Right, r.Y, r.Right, r.Bottom); }
            if (left > 0) p.AddArc(r.X, r.Bottom - left * 2, left * 2, left * 2, 90, 90); else p.AddLine(r.X, r.Bottom, r.X, r.Bottom);
            p.CloseFigure();
            return p;
        }

        // ── 밖에서 끌어 놓기 ───────────────────────────────
        protected override void OnDragEnter(DragEventArgs e) { OnDragOver(e); base.OnDragEnter(e); }
        protected override void OnDragOver(DragEventArgs e)
        {
            var d = DropText.From(e.Data) == null ? null : DayAt(PointToClient(new Point(e.X, e.Y)));
            e.Effect = d == null ? DragDropEffects.None : DragDropEffects.Copy;
            if (d != dropDay || extDrop != (d != null)) { dropDay = d; extDrop = d != null; Invalidate(); }
        }
        protected override void OnDragLeave(EventArgs e) { extDrop = false; dropDay = null; Invalidate(); base.OnDragLeave(e); }
        protected override void OnDragDrop(DragEventArgs e)
        {
            var t = DropText.From(e.Data); var d = DayAt(PointToClient(new Point(e.X, e.Y)));
            extDrop = false; dropDay = null; Invalidate();
            if (t != null && d.HasValue && TextDropped != null) TextDropped(t, d.Value);
            base.OnDragDrop(e);
        }

        // ── 마우스 ───────────────────────────────────────
        DateTime? DayAt(Point p)
        {
            if (p.Y < HeadH) return null;
            for (int i = 0; i < Rows * 7; i++) if (Cell(i).Contains(p)) return GridStart.AddDays(i);
            return null;
        }
        sealed class BarSeg { public Ev E; public Rectangle R; public bool First, InMonth; }
        readonly List<BarSeg> barSegs = new List<BarSeg>();
        readonly ToolTip tip = new ToolTip { InitialDelay = 450, ReshowDelay = 150, AutoPopDelay = 12000 };
        Ev tipEv;
        void ShowTip(Hit h)
        {
            var ev = h == null ? null : h.E;
            if (ev == tipEv) return;
            tipEv = ev;
            if (ev == null) { tip.SetToolTip(this, null); return; }
            string when = ev.AllDay
                ? ((ev.End - ev.Start).TotalDays > 1 ? ev.Start.ToString("M/d") + " ~ " + ev.End.AddDays(-1).ToString("M/d") : ev.Start.ToString("M/d (ddd)")) + " · 하루 종일"
                : ev.Start.ToString("M/d (ddd) H:mm") + " ~ " + ev.End.ToString("H:mm");
            string t = ev.CleanTitle + "\n" + when;
            if (!string.IsNullOrEmpty(ev.Loc)) t += "\n" + ev.Loc;
            tip.SetToolTip(this, t);
        }
        Hit HitAt(Point p) { return hits.LastOrDefault(h => h.R.Contains(p)); }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            Focus();
            downPt = e.Location; dragging = false;
            downHit = e.Button == MouseButtons.Left ? HitAt(e.Location) : null;
            base.OnMouseDown(e);
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            if (downHit != null && e.Button == MouseButtons.Left && downHit.E.Editable)
            {
                if (!dragging && (Math.Abs(e.X - downPt.X) > S(10) || Math.Abs(e.Y - downPt.Y) > S(10))) { dragging = true; Cursor = Cursors.SizeAll; }
                if (dragging) { dropDay = DayAt(e.Location); Invalidate(); }
            }
            else
            {
                var hh = HitAt(e.Location);
                Cursor = hh != null ? Cursors.Hand : Cursors.Default;
                ShowTip(hh);
                var hd = DayAt(e.Location);
                if (hd != hoverDay) { hoverDay = hd; Invalidate(); }
            }
            base.OnMouseMove(e);
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left)
            {
                if (dragging)
                {
                    var to = DayAt(e.Location);
                    var h = downHit; dragging = false; downHit = null; dropDay = null; Cursor = Cursors.Default; Invalidate();
                    if (to.HasValue && to.Value != h.Day) { if (EventMoved != null) EventMoved(h.E, h.E.Start.Date.AddDays((to.Value - h.Day).Days)); }
                    else if (to.HasValue && to.Value == h.Day && EventClicked != null) EventClicked(h.E);   // 같은 날에 놓음 = 그냥 누른 것
                }
                else
                {
                    var h = HitAt(e.Location) ?? downHit;     // 떼는 순간 살짝 빗나가도 누른 일정이 열린다
                    var more = moreHits.FirstOrDefault(m => m.Key.Contains(e.Location));
                    var day = DayAt(e.Location);
                    if (day.HasValue) { Selected = day.Value; Invalidate(); if (DayClicked != null) DayClicked(day.Value); }
                    if (h != null && more.Key.IsEmpty && EventClicked != null) EventClicked(h.E);
                }
                downHit = null;
            }
            else if (e.Button == MouseButtons.Right)
            {
                var h = HitAt(e.Location);
                var day = DayAt(e.Location);
                if (h != null && EventMenu != null) EventMenu(h.E, e.Location);
                else if (day.HasValue && DayMenu != null) { Selected = day.Value; Invalidate(); if (DayClicked != null) DayClicked(day.Value); DayMenu(day.Value, e.Location); }
            }
            base.OnMouseUp(e);
        }

        protected override void OnMouseDoubleClick(MouseEventArgs e)
        {
            if (HitAt(e.Location) == null)
            {
                var day = DayAt(e.Location);
                if (day.HasValue && DayDoubleClicked != null) DayDoubleClicked(day.Value);
            }
            base.OnMouseDoubleClick(e);
        }

        protected override bool IsInputKey(Keys k2) { return k2 == Keys.Left || k2 == Keys.Right || k2 == Keys.Up || k2 == Keys.Down || base.IsInputKey(k2); }
    }
}
