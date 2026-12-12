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
        public DateTime Month = new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1);
        public DateTime Selected = DateTime.Today;
        public Store Store;
        public event Action<DateTime> DayClicked, DayDoubleClicked;
        public event Action<Ev> EventClicked;
        public event Action<Ev, DateTime> EventMoved;
        public event Action<Ev, Point> EventMenu;
        public event Action<DateTime, Point> DayMenu;

        class Hit { public Rectangle R; public Ev E; public DateTime Day; }
        readonly List<Hit> hits = new List<Hit>();
        readonly List<KeyValuePair<Rectangle, DateTime>> moreHits = new List<KeyValuePair<Rectangle, DateTime>>();
        readonly float k;
        Font fNum, fChip, fHead, fSmall;
        Hit downHit; Point downPt; bool dragging; DateTime? dropDay;
        DateTime? hoverDay;
        protected override void OnMouseLeave(EventArgs e) { if (hoverDay != null) { hoverDay = null; Invalidate(); } base.OnMouseLeave(e); }

        public static readonly Color Sun = Theme.Hex("FF6B6B");
        public static readonly Color Sat = Theme.Hex("6FA8FF");

        public MonthView(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
            BackColor = Theme.Bg;
            fNum = new Font("Segoe UI Semibold", 10.5f);
            fChip = new Font("Malgun Gothic", 9f);
            fHead = new Font("Malgun Gothic", 9f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 8.5f);
        }

        int S(float v) { return (int)Math.Round(v * k); }

        public DateTime GridStart { get { return Month.AddDays(-(int)Month.DayOfWeek); } }
        public DateTime GridEnd { get { return GridStart.AddDays(42); } }

        int HeadH { get { return S(30); } }
        Rectangle Cell(int i)
        {
            int col = i % 7, row = i / 7;
            float cw = Width / 7f, ch = (Height - HeadH) / 6f;
            int x0 = (int)Math.Round(col * cw), x1 = (int)Math.Round((col + 1) * cw);
            int y0 = HeadH + (int)Math.Round(row * ch), y1 = HeadH + (int)Math.Round((row + 1) * ch);
            return new Rectangle(x0, y0, x1 - x0, y1 - y0);
        }

        public static string HolidayName(IEnumerable<Ev> evs) { var h = evs.FirstOrDefault(e => e.Holiday); return h == null ? null : h.Title; }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.Clear(Theme.Bg);
            g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
            hits.Clear(); moreHits.Clear();
            string[] wd = { "일", "월", "화", "수", "목", "금", "토" };
            for (int c = 0; c < 7; c++)
            {
                var r = Cell(c); r = new Rectangle(r.X, 0, r.Width, HeadH);
                TextRenderer.DrawText(g, wd[c], fHead, r, c == 0 ? Sun : c == 6 ? Sat : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            }
            using (var lp = new Pen(Color.FromArgb(60, Theme.Muted))) g.DrawLine(lp, 0, HeadH - 1, Width, HeadH - 1);

            DateTime today = DateTime.Today, start = GridStart;
            for (int i = 0; i < 42; i++)
            {
                DateTime d = start.AddDays(i);
                var r = Cell(i);
                int col = i % 7;
                bool inMonth = d.Month == Month.Month;
                var evs = Store == null ? new List<Ev>() : Store.OnDay(d).ToList();
                string hol = HolidayName(evs);
                // 바탕
                Color bg = Theme.Bg;
                if (d == Selected.Date) bg = Theme.Hex("0F2048");
                else if (hoverDay == d) bg = Theme.Hex("0D1B3D");
                if (dragging && dropDay == d) bg = Theme.Hex("163463");
                using (var b = new SolidBrush(bg)) g.FillRectangle(b, r);
                using (var lp = new Pen(Color.FromArgb(38, Theme.Muted))) { if (col < 6) g.DrawLine(lp, r.Right - 1, r.Top + S(6), r.Right - 1, r.Bottom - S(6)); g.DrawLine(lp, r.Left, r.Bottom - 1, r.Right, r.Bottom - 1); }

                // 날짜 숫자
                Color nc = hol != null || col == 0 ? Sun : col == 6 ? Sat : Theme.Text;
                if (!inMonth) nc = Color.FromArgb(80, nc);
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
                if (hol != null)
                    TextRenderer.DrawText(g, hol, fSmall, new Rectangle(nr.Right + S(8), nr.Y, r.Right - nr.Right - S(12), ns.Height),
                        Color.FromArgb(inMonth ? 255 : 110, Sun), TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding);
                // 고른 날 테두리
                if (d == Selected.Date)
                    using (var p = new Pen(Color.FromArgb(150, Theme.Cyan), Math.Max(1f, 1f * k))) g.DrawRectangle(p, r.X, r.Y, r.Width - 2, r.Height - 2);

                // 일정 막대
                int chipH = S(20), gap = S(2), y = r.Y + S(30);
                var list = evs.Where(x => !x.Holiday).ToList();
                int room = Math.Max(0, (r.Bottom - S(4) - y) / (chipH + gap));
                int show = list.Count <= room ? list.Count : Math.Max(0, room - 1);
                for (int j = 0; j < show; j++)
                {
                    var ev = list[j];
                    var cr = new Rectangle(r.X + S(4), y, r.Width - S(8), chipH);
                    DrawChip(g, ev, cr, d, col, inMonth);
                    hits.Add(new Hit { R = cr, E = ev, Day = d });
                    y += chipH + gap;
                }
                if (show < list.Count)
                {
                    var mr = new Rectangle(r.X + S(8), y, r.Width - S(12), chipH);
                    TextRenderer.DrawText(g, "+" + (list.Count - show) + "개 더", fSmall, mr, Theme.Muted, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                    moreHits.Add(new KeyValuePair<Rectangle, DateTime>(mr, d));
                }
            }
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
            int a = inMonth ? alpha : 120;
            bool first = !ev.AllDay || ev.Start.Date == d || col == 0;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            bool multi = ev.AllDay && (ev.End - ev.Start).TotalDays > 1;
            if (ev.AllDay)
            {
                // 하루 종일: 색을 채운 막대 (여러 날이면 이어지게)
                bool last = ev.End.Date.AddDays(-1) == d || col == 6;
                var rr = new RectangleF(cr.X - (first || !multi ? 0 : S(5)), cr.Y, cr.Width + (first || !multi ? 0 : S(5)) + (last || !multi ? 0 : S(5)), cr.Height);
                using (var p = Theme.Round(rr, first && last || !multi ? S(4) : 0))
                using (var b = new SolidBrush(Color.FromArgb(ev.Done ? a / 3 : a * 80 / 255, c))) g.FillPath(b, p);
                if (first)
                    using (var b = new SolidBrush(Color.FromArgb(a, c))) g.FillRectangle(b, rr.X, rr.Y, S(3), rr.Height);
            }
            else
            {
                using (var b = new SolidBrush(Color.FromArgb(a, c))) g.FillEllipse(b, cr.X + S(4), cr.Y + cr.Height / 2f - S(3), S(6), S(6));
            }
            g.SmoothingMode = SmoothingMode.Default;
            if (!first) return;
            string text = (ev.AllDay ? "" : ev.Start.ToString("H:mm") + " ") + ev.CleanTitle;
            var tr = new Rectangle(cr.X + (ev.AllDay ? S(7) : S(13)), cr.Y, cr.Width - (ev.AllDay ? S(9) : S(15)), cr.Height);
            var fc = ev.Done ? Theme.Dim : ev.AllDay ? Theme.Text : Theme.Muted;
            if (!inMonth) fc = Color.FromArgb(120, fc);
            using (var f = ev.Done ? new Font(fChip, FontStyle.Strikeout) : null)
                TextRenderer.DrawText(g, text, f ?? fChip, tr, fc, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
        }

        // ── 마우스 ───────────────────────────────────────
        DateTime? DayAt(Point p)
        {
            if (p.Y < HeadH) return null;
            for (int i = 0; i < 42; i++) if (Cell(i).Contains(p)) return GridStart.AddDays(i);
            return null;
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
                Cursor = HitAt(e.Location) != null ? Cursors.Hand : Cursors.Default;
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
