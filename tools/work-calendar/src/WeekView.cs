// 주간 달력: 7일 × 시간 칸. 시간이 겹치는 일정은 나란히, 끌어서 다른 날 · 시각으로(30분 단위) 옮긴다
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Linq;
using System.Windows.Forms;

namespace TaePlan
{
    class WeekView : Control
    {
        public DateTime Selected = DateTime.Today;
        public Store Store;
        public event Action<DateTime> DayClicked;
        public event Action<DateTime> SlotDoubleClicked;          // 빈 칸 두 번 누름 → 그 시각에 새 일정
        public event Action<Ev> EventClicked;
        public event Action<Ev, DateTime> EventMovedTo;            // 새 시작 시각(하루 종일이면 날짜)
        public event Action<Ev, Point> EventMenu;
        public event Action<DateTime, Point> DayMenu;

        readonly float k;
        readonly Font fDay, fNum, fChip, fTime, fHour, fSmall;
        readonly Timer nowTimer = new Timer { Interval = 60000 };

        class Hit { public RectangleF R; public Ev E; public DateTime Day; public bool AllDay; }
        readonly List<Hit> hits = new List<Hit>();
        Hit downHit; Point downPt; bool dragging; DateTime? dropAt; int grabOffsetMin;
        DateTime? hoverDay;

        public WeekView(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
            BackColor = Theme.Bg;
            fDay = new Font("Malgun Gothic", 9f, FontStyle.Bold);
            fNum = new Font("Segoe UI Semibold", 13f);
            fChip = new Font("Malgun Gothic", 9f, FontStyle.Bold);
            fTime = new Font("Segoe UI", 8.5f);
            fHour = new Font("Segoe UI", 8.5f);
            fSmall = new Font("Malgun Gothic", 8.5f);
            nowTimer.Tick += (s, e) => Invalidate();
            nowTimer.Start();
        }
        int S(float v) { return (int)Math.Round(v * k); }

        public DateTime WeekStart { get { var d = Selected.Date; return d.AddDays(-(int)d.DayOfWeek); } }

        // ── 칸 나누기 ───────────────────────────────────
        int Gutter { get { return S(54); } }
        int HeadH { get { return S(58); } }
        const int AllDayMax = 3;
        int allRows;                          // 하루 종일 줄 수(그릴 때 정함)
        int AllDayH { get { return S(8) + Math.Max(1, Math.Min(allRows, AllDayMax)) * S(24) + (allRows > AllDayMax ? S(18) : 0); } }
        int GridTop { get { return HeadH + AllDayH + S(6); } }
        int h0 = 7, h1 = 21;                  // 보이는 시간대(일정이 밖에 있으면 넓힘)
        float HourH { get { return Math.Max(S(18), (Height - GridTop - S(8)) / (float)(h1 - h0)); } }
        float ColX(int c) { return Gutter + (Width - Gutter - S(10)) * c / 7f; }
        float ColW { get { return (Width - Gutter - S(10)) / 7f; } }
        float YOf(DateTime t, DateTime day) { return GridTop + (float)((t - day.Date).TotalHours - h0) * HourH; }

        List<Ev> DayEvents(DateTime d) { return Store == null ? new List<Ev>() : Store.OnDay(d).ToList(); }

        void FitHours(List<List<Ev>> week)
        {
            int a = 7, b = 21;
            for (int c = 0; c < 7; c++)
            {
                var d = WeekStart.AddDays(c);
                foreach (var e in week[c].Where(x => !x.AllDay && !x.Holiday))
                {
                    var s = e.Start < d ? d : e.Start;
                    var en = e.End > d.AddDays(1) ? d.AddDays(1) : e.End;
                    a = Math.Min(a, s.Hour);
                    b = Math.Max(b, en.Minute > 0 || en.Second > 0 ? en.Hour + 1 : (en.Date > d ? 24 : en.Hour));
                }
            }
            h0 = Math.Max(0, a); h1 = Math.Min(24, Math.Max(b, h0 + 6));
        }

        // ── 그리기 ──────────────────────────────────────
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.Clear(Theme.Bg);
            g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
            hits.Clear();
            var ws = WeekStart;
            var week = new List<List<Ev>>();
            for (int c = 0; c < 7; c++) week.Add(DayEvents(ws.AddDays(c)));
            FitHours(week);

            // 하루 종일 일정: 줄 나누기(여러 날 일정은 이어지게)
            var allDay = week.SelectMany(x => x).Where(x => x.AllDay && !x.Holiday).Distinct().OrderBy(x => x.Start).ThenByDescending(x => (x.End - x.Start).TotalDays).ToList();
            var rowEnd = new List<DateTime>(); var rowOf = new Dictionary<Ev, int>();
            foreach (var ev in allDay)
            {
                int r = rowEnd.FindIndex(t => t <= ev.Start);
                if (r < 0) { rowEnd.Add(ev.End); r = rowEnd.Count - 1; } else rowEnd[r] = ev.End;
                rowOf[ev] = r;
            }
            allRows = rowEnd.Count;

            DateTime today = DateTime.Today;
            string[] wd = { "일", "월", "화", "수", "목", "금", "토" };
            // 머리: 요일 + 날짜 (오늘은 청록 동그라미)
            for (int c = 0; c < 7; c++)
            {
                var d = ws.AddDays(c);
                float x = ColX(c), w = ColW;
                string hol = MonthView.HolidayName(week[c]);
                Color dc = hol != null || c == 0 ? MonthView.Sun : c == 6 ? MonthView.Sat : Theme.Dim;
                var card = new RectangleF(x + S(3), S(4), w - S(6), Height - S(8));
                Color? fill = d == Selected.Date ? Theme.Hex("0E1F47") : hoverDay == d ? Theme.Hex("0C1A3C") : (Color?)null;
                if (fill != null)
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    using (var p = Theme.Round(card, S(10))) using (var b = new SolidBrush(fill.Value)) g.FillPath(b, p);
                    g.SmoothingMode = SmoothingMode.Default;
                }
                TextRenderer.DrawText(g, wd[c], fDay, new Rectangle((int)x, S(8), (int)w, S(18)), Color.FromArgb(210, dc), TextFormatFlags.HorizontalCenter | TextFormatFlags.NoPadding);
                string num = d.Day == 1 ? d.Month + "/1" : d.Day.ToString();
                var ns = TextRenderer.MeasureText(g, num, fNum, Size.Empty, TextFormatFlags.NoPadding);
                var nr = new Rectangle((int)(x + w / 2 - ns.Width / 2f), S(27), ns.Width, ns.Height);
                Color nc = hol != null || c == 0 ? MonthView.Sun : c == 6 ? MonthView.Sat : Theme.Text;
                if (d == today)
                {
                    float dia = Math.Max(ns.Width, ns.Height) + S(8);
                    var cr = new RectangleF(nr.X + ns.Width / 2f - dia / 2f, nr.Y + ns.Height / 2f - dia / 2f, dia, dia);
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    using (var b = new SolidBrush(Theme.Cyan)) using (var p = Theme.Round(cr.Width < ns.Width + S(10) ? new RectangleF(nr.X - S(5), cr.Y, ns.Width + S(10), dia) : cr, dia / 2)) g.FillPath(b, p);
                    g.SmoothingMode = SmoothingMode.Default;
                    nc = Theme.Bg2;
                }
                TextRenderer.DrawText(g, num, fNum, nr.Location, nc, TextFormatFlags.NoPadding);
                if (hol != null && w > S(70))
                    TextRenderer.DrawText(g, hol, fSmall, new Rectangle((int)x + S(4), HeadH - S(3), (int)w - S(8), S(16)), Color.FromArgb(200, MonthView.Sun), TextFormatFlags.HorizontalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding);
            }

            // 하루 종일 줄
            int adTop = HeadH + S(6);
            TextRenderer.DrawText(g, "종일", fSmall, new Rectangle(0, adTop + S(4), Gutter - S(8), S(18)), Theme.Dim, TextFormatFlags.Right | TextFormatFlags.NoPadding);
            var hidden = new int[7];
            foreach (var ev in allDay)
            {
                int r = rowOf[ev];
                int c0 = Math.Max(0, (ev.Start.Date - ws).Days), c1 = Math.Min(6, (ev.End.Date.AddDays(-1) - ws).Days);
                if (c1 < c0) c1 = c0;
                if (r >= AllDayMax) { for (int c = c0; c <= c1; c++) hidden[c]++; continue; }
                var rr = new RectangleF(ColX(c0) + S(5), adTop + r * S(24), ColX(c1 + 1) - ColX(c0) - S(10), S(21));
                DrawBar(g, ev, rr, true, ev.Start.Date >= ws);
                hits.Add(new Hit { R = rr, E = ev, Day = ws.AddDays(c0), AllDay = true });
            }
            for (int c = 0; c < 7; c++)
                if (hidden[c] > 0)
                    TextRenderer.DrawText(g, "+" + hidden[c] + "개", fSmall, new Rectangle((int)ColX(c) + S(8), adTop + AllDayMax * S(24) - S(2), (int)ColW - S(10), S(16)), Theme.Cyan, TextFormatFlags.NoPadding);
            using (var lp = new Pen(Color.FromArgb(40, Theme.Muted))) g.DrawLine(lp, S(8), GridTop - S(3), Width - S(8), GridTop - S(3));

            // 시간 줄
            float hh = HourH;
            using (var lp = new Pen(Color.FromArgb(22, Theme.Muted)))
            using (var half = new Pen(Color.FromArgb(10, Theme.Muted)) { DashStyle = DashStyle.Dot })
                for (int h = h0; h <= h1; h++)
                {
                    float y = GridTop + (h - h0) * hh;
                    g.DrawLine(lp, Gutter - S(4), y, Width - S(10), y);
                    if (h < h1 && hh >= S(30)) g.DrawLine(half, Gutter, y + hh / 2, Width - S(10), y + hh / 2);
                    bool crowded = hh < S(22);
                    if ((h < h1 || h == 24) && (!crowded || h % 2 == 0))
                    {
                        string t = h + "시";
                        if (h == 0 || h == 24) t = "자정";
                        TextRenderer.DrawText(g, t, fSmall, new Rectangle(0, (int)y - S(8), Gutter - S(8), S(16)), Theme.Dim, TextFormatFlags.Right | TextFormatFlags.NoPadding);
                    }
                }
            using (var lp = new Pen(Color.FromArgb(16, Theme.Muted)))
                for (int c = 1; c < 7; c++) g.DrawLine(lp, ColX(c), GridTop, ColX(c), GridTop + (h1 - h0) * hh);

            // 시간 일정: 겹치면 나란히
            for (int c = 0; c < 7; c++)
            {
                var d = ws.AddDays(c);
                var tl = week[c].Where(x => !x.AllDay && !x.Holiday).OrderBy(x => x.Start).ThenByDescending(x => x.End).ToList();
                foreach (var cluster in Clusters(tl, d))
                {
                    var lanes = new List<DateTime>(); var laneOf = new Dictionary<Ev, int>();
                    foreach (var ev in cluster)
                    {
                        var st = Clip(ev.Start, d);
                        int l = lanes.FindIndex(t => t <= st);
                        if (l < 0) { lanes.Add(ClipEnd(ev, d)); l = lanes.Count - 1; } else lanes[l] = ClipEnd(ev, d);
                        laneOf[ev] = l;
                    }
                    int n = lanes.Count;
                    foreach (var ev in cluster)
                    {
                        float x = ColX(c) + S(4), w = (ColW - S(8)) / n;
                        float y0 = YOf(Clip(ev.Start, d), d), y1 = YOf(ClipEnd(ev, d), d);
                        var rr = new RectangleF(x + laneOf[ev] * w, y0 + S(1), w - S(2), Math.Max(S(20), y1 - y0 - S(2)));
                        DrawBar(g, ev, rr, false, true);
                        hits.Add(new Hit { R = rr, E = ev, Day = d });
                    }
                }
            }

            // 지금 시각 줄
            var now = DateTime.Now;
            int tc = (today - ws).Days;
            if (tc >= 0 && tc < 7 && now.Hour >= h0 && now.Hour < h1)
            {
                float y = YOf(now, today);
                g.SmoothingMode = SmoothingMode.AntiAlias;
                using (var pen = new Pen(Theme.Orange, Math.Max(1.5f, k * 1.5f))) g.DrawLine(pen, ColX(tc), y, ColX(tc + 1), y);
                using (var b = new SolidBrush(Theme.Orange)) g.FillEllipse(b, ColX(tc) - S(4), y - S(4), S(8), S(8));
                g.SmoothingMode = SmoothingMode.Default;
            }

            // 끄는 중: 놓일 자리
            if (dragging && downHit != null && dropAt.HasValue)
            {
                var ev = downHit.E;
                int c = (dropAt.Value.Date - ws).Days;
                RectangleF gr;
                if (ev.AllDay) gr = new RectangleF(ColX(c) + S(5), adTop, ColW - S(10), S(21));
                else
                {
                    var dur = ev.End - ev.Start; if (dur.TotalMinutes < 30) dur = TimeSpan.FromMinutes(30);
                    float y0 = YOf(dropAt.Value, dropAt.Value.Date);
                    gr = new RectangleF(ColX(c) + S(4), y0, ColW - S(8), Math.Max(S(20), (float)dur.TotalHours * HourH));
                }
                g.SmoothingMode = SmoothingMode.AntiAlias;
                using (var p = Theme.Round(gr, S(6)))
                {
                    using (var b = new SolidBrush(Color.FromArgb(60, Cat.ColorOf(ev)))) g.FillPath(b, p);
                    using (var pen = new Pen(Theme.Cyan, Math.Max(1f, k)) { DashStyle = DashStyle.Dash }) g.DrawPath(pen, p);
                }
                g.SmoothingMode = SmoothingMode.Default;
                if (!ev.AllDay)
                    TextRenderer.DrawText(g, dropAt.Value.ToString("H:mm") + " 로", fChip, new Rectangle((int)gr.X + S(6), (int)gr.Y + S(3), (int)gr.Width - S(8), S(18)), Theme.Cyan, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
            }
        }

        static DateTime Clip(DateTime t, DateTime d) { return t < d ? d : t; }
        static DateTime ClipEnd(Ev e, DateTime d) { var en = e.End <= e.Start ? e.Start.AddMinutes(30) : e.End; return en > d.AddDays(1) ? d.AddDays(1) : en; }
        static IEnumerable<List<Ev>> Clusters(List<Ev> evs, DateTime d)
        {
            var cur = new List<Ev>(); DateTime end = DateTime.MinValue;
            foreach (var e in evs)
            {
                var s = Clip(e.Start, d);
                if (cur.Count > 0 && s >= end) { yield return cur; cur = new List<Ev>(); end = DateTime.MinValue; }
                cur.Add(e); var en = ClipEnd(e, d); if (en > end) end = en;
            }
            if (cur.Count > 0) yield return cur;
        }

        void DrawBar(Graphics g, Ev ev, RectangleF r, bool allDay, bool showTitle)
        {
            var c = Cat.ColorOf(ev);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var p = Theme.Round(r, S(6)))
            {
                using (var b = new SolidBrush(Color.FromArgb(ev.Done ? 26 : allDay ? 92 : 60, c))) g.FillPath(b, p);
                if (!allDay) using (var pen = new Pen(Color.FromArgb(ev.Done ? 40 : 90, c))) g.DrawPath(pen, p);
            }
            using (var p = Theme.Round(new RectangleF(r.X, r.Y, S(4), r.Height), S(2))) using (var b = new SolidBrush(Color.FromArgb(ev.Done ? 90 : 255, c))) g.FillPath(b, p);
            g.SmoothingMode = SmoothingMode.Default;
            if (!showTitle || r.Width < S(16)) return;
            var fc = ev.Done ? Theme.Dim : Theme.Text;
            const TextFormatFlags F = TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix | TextFormatFlags.EndEllipsis;
            using (var f = ev.Done ? new Font(fChip, FontStyle.Strikeout) : null)
            {
                if (allDay)
                {
                    TextRenderer.DrawText(g, ev.CleanTitle, f ?? fChip, new Rectangle((int)r.X + S(9), (int)r.Y, (int)r.Width - S(12), (int)r.Height), fc, F | TextFormatFlags.VerticalCenter | TextFormatFlags.SingleLine);
                    return;
                }
                var tr = new Rectangle((int)r.X + S(8), (int)r.Y + S(3), (int)r.Width - S(10), (int)r.Height - S(5));
                string tm = ev.Start.ToString("H:mm") + (ev.End > ev.Start && ev.End.Date == ev.Start.Date ? "–" + ev.End.ToString("H:mm") : "");
                bool twoLines = tr.Height >= S(34);
                if (twoLines)
                {
                    TextRenderer.DrawText(g, tm, fTime, new Rectangle(tr.X, tr.Y, tr.Width, S(15)), Theme.Muted, F | TextFormatFlags.SingleLine);
                    var body = new Rectangle(tr.X, tr.Y + S(16), tr.Width, tr.Height - S(16));
                    string t = ev.CleanTitle + (string.IsNullOrEmpty(ev.Loc) ? "" : "\n@" + ev.Loc);
                    TextRenderer.DrawText(g, t, f ?? fChip, body, fc, F | TextFormatFlags.WordBreak | TextFormatFlags.TextBoxControl);
                }
                else
                {
                    var ts = TextRenderer.MeasureText(g, ev.Start.ToString("H:mm"), fTime, Size.Empty, TextFormatFlags.NoPadding);
                    var lr = new Rectangle(tr.X, (int)r.Y, tr.Width, (int)r.Height);
                    if (tr.Width > ts.Width + S(36))
                    {
                        TextRenderer.DrawText(g, ev.Start.ToString("H:mm"), fTime, new Rectangle(lr.X, lr.Y, ts.Width, lr.Height), Theme.Muted, F | TextFormatFlags.VerticalCenter | TextFormatFlags.SingleLine);
                        lr = new Rectangle(lr.X + ts.Width + S(5), lr.Y, lr.Width - ts.Width - S(5), lr.Height);
                    }
                    TextRenderer.DrawText(g, ev.CleanTitle, f ?? fChip, lr, fc, F | TextFormatFlags.VerticalCenter | TextFormatFlags.SingleLine);
                }
            }
        }

        // ── 마우스 ──────────────────────────────────────
        int ColAt(int x) { if (x < Gutter) return -1; for (int c = 0; c < 7; c++) if (x < ColX(c + 1)) return c; return -1; }
        DateTime? DayAt(Point p) { int c = ColAt(p.X); return c < 0 ? (DateTime?)null : WeekStart.AddDays(c); }
        /// <summary>그 자리의 시각(30분 단위로 맞춤). 시간 칸 밖이면 null</summary>
        DateTime? TimeAt(Point p, int offsetMin = 0)
        {
            var d = DayAt(p);
            if (d == null || p.Y < GridTop - S(2)) return null;
            double hrs = h0 + (p.Y - GridTop) / HourH - offsetMin / 60.0;
            int m = (int)Math.Round(hrs * 2) * 30;
            m = Math.Max(0, Math.Min(24 * 60 - 30, m));
            return d.Value.AddMinutes(m);
        }
        Hit HitAt(Point p) { return hits.LastOrDefault(h => h.R.Contains(p)); }

        protected override void OnMouseDown(MouseEventArgs e)
        {
            Focus();
            downPt = e.Location; dragging = false;
            downHit = e.Button == MouseButtons.Left ? HitAt(e.Location) : null;
            if (downHit != null && !downHit.AllDay)
            {
                // 일정 안 어디를 잡았는지 기억(잡은 자리 그대로 따라오게)
                var at = h0 + (e.Y - GridTop) / HourH;
                grabOffsetMin = (int)Math.Max(0, (at - (downHit.E.Start - downHit.Day).TotalHours) * 60);
                if (downHit.E.Start < downHit.Day) grabOffsetMin = 0;
            }
            base.OnMouseDown(e);
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            if (downHit != null && e.Button == MouseButtons.Left && downHit.E.Editable)
            {
                if (!dragging && (Math.Abs(e.X - downPt.X) > S(10) || Math.Abs(e.Y - downPt.Y) > S(10))) { dragging = true; Cursor = Cursors.SizeAll; }
                if (dragging)
                {
                    DateTime? to = downHit.AllDay || downHit.E.AllDay ? DayAt(e.Location) : TimeAt(e.Location, grabOffsetMin);
                    if (to != dropAt) { dropAt = to; Invalidate(); }
                }
            }
            else
            {
                Cursor = HitAt(e.Location) != null ? Cursors.Hand : Cursors.Default;
                var hd = DayAt(e.Location);
                if (hd != hoverDay) { hoverDay = hd; Invalidate(); }
            }
            base.OnMouseMove(e);
        }
        protected override void OnMouseLeave(EventArgs e) { if (hoverDay != null) { hoverDay = null; Invalidate(); } base.OnMouseLeave(e); }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left)
            {
                if (dragging)
                {
                    var h = downHit; var to = dropAt;
                    dragging = false; downHit = null; dropAt = null; Cursor = Cursors.Default; Invalidate();
                    if (to.HasValue)
                    {
                        if (h.E.AllDay) { var nd = h.E.Start.Date.AddDays((to.Value.Date - h.Day).Days); if (nd != h.E.Start.Date && EventMovedTo != null) EventMovedTo(h.E, nd); else if (EventClicked != null) EventClicked(h.E); }
                        else if (to.Value != h.E.Start && EventMovedTo != null) EventMovedTo(h.E, to.Value);
                        else if (EventClicked != null) EventClicked(h.E);
                    }
                }
                else
                {
                    var h = HitAt(e.Location) ?? downHit;
                    var day = DayAt(e.Location) ?? (h != null ? h.Day : (DateTime?)null);
                    if (day.HasValue) { Selected = day.Value; Invalidate(); if (DayClicked != null) DayClicked(day.Value); }
                    if (h != null && EventClicked != null) EventClicked(h.E);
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
                var t = TimeAt(e.Location);
                if (t == null) { var d = DayAt(e.Location); if (d.HasValue) t = d.Value.AddHours(9); }
                else t = t.Value.AddMinutes(-(t.Value.Minute % 60));          // 정각에서 시작
                if (t.HasValue && SlotDoubleClicked != null) SlotDoubleClicked(t.Value);
            }
            base.OnMouseDoubleClick(e);
        }

        protected override bool IsInputKey(Keys k2) { return k2 == Keys.Left || k2 == Keys.Right || k2 == Keys.Up || k2 == Keys.Down || base.IsInputKey(k2); }
        protected override void Dispose(bool disposing) { if (disposing) nowTimer.Dispose(); base.Dispose(disposing); }
    }
}
