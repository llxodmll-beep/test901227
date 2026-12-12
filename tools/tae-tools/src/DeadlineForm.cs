// 기한 계산 창: 「7」 「3주」 「12/31까지」 「1/15 -10」 → 공문 날짜 + 건너뛴 주말 · 공휴일 + 달력 그림, 업무 달력에 마감으로 넣기
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Linq;
using System.Text.RegularExpressions;
using System.Windows.Forms;
using Theme = QuickFind.Theme;
using TP = TaePlan;

namespace TaeTools
{
    class DeadlineForm : ToolForm
    {
        readonly Host host;
        readonly BoxEdit baseBox, input;
        readonly TBtn bToday, bCopy, bCal, bFmt;
        readonly QuickFind.Chip cWork, cDay, cFirst, cMove;
        readonly List<QuickFind.Chip> presets = new List<QuickFind.Chip>();
        readonly Label baseNote = new Label(), status = new Label();
        readonly ContextMenuStrip fmtMenu = new ContextMenuStrip();
        DateTime baseDate = DateTime.Today;
        bool work = true, firstIn = false, moveOff = true;
        // 결과
        DateTime? result, rangeFrom, rangeTo;
        string big, line1, line2, warn;
        readonly Font fHuge, fLine;
        Rectangle calR, cardR;
        public static string HotkeyText = "Ctrl + Alt + J";

        public DeadlineForm(Host host) : base("기한 계산", 760, 680)
        {
            this.host = host;
            fHuge = new Font("Malgun Gothic", 24f, FontStyle.Bold); fLine = new Font("Malgun Gothic", 10f);
            baseBox = new BoxEdit(k, false); baseBox.Box.Font = new Font("Malgun Gothic", 11f);
            input = new BoxEdit(k, false); input.Box.Font = new Font("Malgun Gothic", 13f);
            bToday = new TBtn("오늘"); bCopy = new TBtn("복사", true); bCal = new TBtn("업무 달력에 마감으로 넣기"); bFmt = new TBtn("다른 꼴 ▾");
            cWork = new QuickFind.Chip("근무일로 셈") { Font = fSmall }; cDay = new QuickFind.Chip("달력일로 셈") { Font = fSmall };
            cFirst = new QuickFind.Chip("기준일도 1일로") { Font = fSmall }; cMove = new QuickFind.Chip("끝날이 휴일이면 다음 근무일") { Font = fSmall };
            Controls.AddRange(new Control[] { baseBox, input, bToday, bCopy, bCal, bFmt, cWork, cDay, cFirst, cMove, baseNote, status });
            baseNote.ForeColor = Theme.Dim; baseNote.BackColor = Theme.Bg; baseNote.Font = fSmall; baseNote.AutoSize = false;
            status.ForeColor = Theme.Muted; status.BackColor = Theme.Bg; status.Font = fSmall; status.AutoEllipsis = true;
            string[] ps = { "3", "5", "7", "10", "14", "30", "1개월", "이달 말일", "12/31까지" };
            foreach (var p in ps)
            {
                string label = p == "1개월" ? "1개월 뒤" : p == "이달 말일" ? "이달 말일" : p.EndsWith("까지") ? "올해 끝까지" : "+" + p;
                var ch = new QuickFind.Chip(label) { Font = fSmall, Tag = p };
                ch.Click += (s, e) => { input.Box.Text = (string)((Control)s).Tag; input.Box.Focus(); input.Box.SelectAll(); };
                presets.Add(ch); Controls.Add(ch);
            }
            cWork.Click += (s, e) => { work = true; Sync(); };
            cDay.Click += (s, e) => { work = false; Sync(); };
            cFirst.Click += (s, e) => { firstIn = !firstIn; Sync(); };
            cMove.Click += (s, e) => { moveOff = !moveOff; Sync(); };
            bToday.Click += (s, e) => { baseDate = DateTime.Today; baseBox.Box.Text = Deadline.Formal(baseDate); Compute(); };
            baseBox.Box.Text = Deadline.Formal(baseDate);
            baseBox.Box.TextChanged += (s, e) =>
            {
                var d = Deadline.ParseDate(baseBox.Box.Text, DateTime.Today);
                if (d != null) { baseDate = d.Value; baseNote.Text = "기준일: " + Deadline.Formal(baseDate) + (Holidays.IsOff(baseDate) ? "  (쉬는 날)" : ""); baseNote.ForeColor = Theme.Dim; }
                else { baseNote.Text = "날짜를 알아보지 못했습니다(예: 12/15 · 2027.1.4)"; baseNote.ForeColor = Theme.Orange; }
                Compute();
            };
            input.Box.TextChanged += (s, e) => Compute();
            bCopy.Click += (s, e) => Copy(0);
            bFmt.Click += (s, e) => fmtMenu.Show(bFmt, new Point(0, bFmt.Height));
            bCal.Click += (s, e) => AddToCalendar();
            fmtMenu.Font = fBody;
            string[] fmts = { "2026. 12. 21.(월)", "12. 21.(월)", "12월 21일(월)", "2026-12-21", "D-day 문구" };
            for (int i = 0; i < fmts.Length; i++) { int j = i; fmtMenu.Items.Add(fmts[i], null, (s, e) => Copy(j)); }
            Theme.DarkMenu(fmtMenu);
            try { QuickFind.Native.SendMessage(input.Box.Handle, 0x1501, new IntPtr(1), "몇 일 뒤?  예: 7 · 3주 · 1개월 · 12/31까지 · -10(거꾸로) · 1/15 -10 · 12/1~12/31"); } catch { }
            Resize += (s, e) => DoLayout();
            Shown += (s, e) => { input.Box.Focus(); };
            Sync();
            DoLayout();
        }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            try { QuickFind.Native.SendMessage(input.Box.Handle, 0x1501, new IntPtr(1), "몇 일 뒤?  예: 7 · 3주 · 1개월 · 12/31까지 · -10(거꾸로) · 12/1~12/31"); } catch { }
        }

        void Sync()
        {
            cWork.On = work; cDay.On = !work; cFirst.On = firstIn; cMove.On = moveOff;
            cFirst.Visible = work; cMove.Visible = !work;
            foreach (var c in new[] { cWork, cDay, cFirst, cMove }) c.Invalidate();
            DoLayout();
            Compute();
        }

        void DoLayout()
        {
            int m = S(22), y = S(60), w = ClientSize.Width - m * 2;
            var tb = bToday.Measure();
            baseBox.Bounds = new Rectangle(m + S(64), y, S(230), S(40));
            bToday.Bounds = new Rectangle(baseBox.Right + S(8), y + (S(40) - tb.Height) / 2, tb.Width, tb.Height);
            baseNote.Bounds = new Rectangle(bToday.Right + S(14), y + S(10), m + w - bToday.Right - S(14), S(22));
            y += S(52);
            int x = m + S(64);
            foreach (var c in new[] { cWork, cDay }) { var sz = c.Measure(); c.Bounds = new Rectangle(x, y, sz.Width + S(4), sz.Height); x += sz.Width + S(10); }
            x += S(10);
            foreach (var c in new[] { cFirst, cMove }) { if (!c.Visible) continue; var sz = c.Measure(); c.Bounds = new Rectangle(x, y, sz.Width + S(4), sz.Height); x += sz.Width + S(10); }
            y += cWork.Height + S(16);
            input.Bounds = new Rectangle(m, y, w, S(50));
            y += S(60);
            x = m;
            foreach (var c in presets)
            {
                var sz = c.Measure();
                if (x + sz.Width > m + w) { x = m; y += sz.Height + S(6); }
                c.Bounds = new Rectangle(x, y, sz.Width, sz.Height); x += sz.Width + S(6);
            }
            y += presets[0].Height + S(16);
            // 결과 카드
            int ch = S(150);
            cardR = new Rectangle(m, y, w, ch);
            var bs = bCopy.Measure();
            int by = cardR.Bottom - bs.Height - S(16);
            int bx = cardR.Right - S(18);
            foreach (var b in new[] { bCal, bFmt, bCopy })
            {
                var sz = b.Measure(); b.Bounds = new Rectangle(bx - sz.Width - (b == bCopy ? S(10) : 0), by, sz.Width + (b == bCopy ? S(10) : 0), bs.Height); bx = b.Left - S(8);
            }
            y = cardR.Bottom + S(14);
            calR = new Rectangle(m, y, w, ClientSize.Height - y - S(40));
            status.Bounds = new Rectangle(m, ClientSize.Height - S(30), w, S(22));
            bool has = result != null;
            bCopy.Visible = bFmt.Visible = bCal.Visible = has;
            Invalidate();
        }

        // ── 계산 ─────────────────────────────────────────
        void Compute()
        {
            result = rangeFrom = rangeTo = null; big = line1 = line2 = warn = null;
            string s = (input.Box.Text ?? "").Trim();
            var today = DateTime.Today;
            try { ComputeCore(s, today); }
            catch { big = null; line1 = "계산하지 못했습니다. 예처럼 써 보세요."; }
            DoLayout();
        }

        void ComputeCore(string s, DateTime today)
        {
            if (s.Length == 0)
            {
                line1 = "위 칸에 숫자만 넣어도 됩니다(7 → " + (work ? "근무일" : "달력일") + " 7일 뒤).";
                line2 = "오늘은 " + Deadline.Formal(today) + (Holidays.NameOf(today) != null ? " · " + Holidays.NameOf(today) : "");
                rangeFrom = baseDate; rangeTo = baseDate;
                return;
            }
            // 기간: 12/1~12/31
            var rm = Regex.Match(s, @"^(.+?)\s*[~∼〜]\s*(.+)$");
            if (rm.Success)
            {
                var a = Deadline.ParseDate(rm.Groups[1].Value, today); var b = Deadline.ParseDate(rm.Groups[2].Value, a ?? today);
                if (a != null && b != null)
                {
                    if (b < a && !Regex.IsMatch(rm.Groups[2].Value, @"\d{4}")) b = b.Value.AddYears(1);
                    var hs = new List<string>();
                    int wd = Deadline.WorkDaysBetween(a.Value.AddDays(-1), b.Value, hs);
                    int days = (b.Value - a.Value).Days + 1;
                    result = b; rangeFrom = a; rangeTo = b;
                    big = Deadline.Short(a.Value) + " ~ " + Deadline.Short(b.Value);
                    line1 = "모두 " + days + "일 · 근무일 " + wd + "일 (첫날 · 끝날 포함)";
                    line2 = hs.Count > 0 ? "빠진 공휴일: " + string.Join(", ", hs) : "기간 안에 공휴일 없음";
                    Unknown(a.Value, b.Value);
                    return;
                }
            }
            // 말일
            if (Regex.IsMatch(s, "말일|월말|이달\\s*말"))
            {
                var d = new DateTime(baseDate.Year, baseDate.Month, DateTime.DaysInMonth(baseDate.Year, baseDate.Month));
                var lastWork = d; int guard = 0; while (Holidays.IsOff(lastWork) && guard++ < 10) lastWork = lastWork.AddDays(-1);
                result = d; rangeFrom = baseDate; rangeTo = d;
                big = Deadline.Formal(d);
                line1 = baseDate.Month + "월 말일 · " + DLabel(d);
                line2 = lastWork != d ? "이달 마지막 근무일은 " + Deadline.Formal(lastWork) + "입니다." : "말일이 근무일입니다.";
                return;
            }
            var p = Deadline.Parse(s, today);
            if (p == null) { line1 = "알아보지 못했습니다. 예: 7 · 3주 · 1개월 · 12/31까지 · -10 · 1/15 -10"; return; }
            DateTime from = p.HasBase ? p.Base : baseDate;
            if (p.Target != null)
            {
                var t = p.Target.Value;
                var hs = new List<string>();
                int wd = Deadline.WorkDaysBetween(from, t, hs);
                int days = (t - from).Days;
                result = t; rangeFrom = from < t ? from : t; rangeTo = from < t ? t : from;
                big = Deadline.Formal(t);
                if (days >= 0)
                {
                    line1 = (days == 0 ? "오늘(기준일)입니다" : Deadline.Short(from) + "부터 " + days + "일 남음 (D-" + days + ")") + " · 근무일 " + wd + "일";
                    line2 = "근무일은 기준일 다음 날부터 " + Deadline.Short(t) + "까지 셈" + (hs.Count > 0 ? " · 빠진 공휴일: " + string.Join(", ", hs.Take(4)) + (hs.Count > 4 ? " 외 " + (hs.Count - 4) : "") : "");
                }
                else
                {
                    line1 = (-days) + "일 지났습니다 (D+" + (-days) + ") · 근무일 " + (-wd) + "일";
                }
                if (Holidays.IsOff(t)) warn = "이날은 " + (Holidays.NameOf(t) ?? (t.DayOfWeek == DayOfWeek.Saturday ? "토요일" : "일요일")) + "입니다.";
                Unknown(from, t);
                return;
            }
            int n = p.Before ? -p.N : p.N;
            string unit = p.Unit == "" ? (work ? "work" : "day") : p.Unit;
            DeadlineResult r;
            string how;
            if (unit == "work")
            {
                bool first = firstIn && !Holidays.IsOff(from) && n != 0;
                r = Deadline.AddWork(from, first ? n - Math.Sign(n) : n);
                how = "근무일 " + Math.Abs(n) + "일 " + (n >= 0 ? "뒤" : "전") + (first ? " (기준일 포함)" : "");
            }
            else if (unit == "week") { r = Deadline.AddDays(from, 7 * n, moveOff); how = Math.Abs(n) + "주 " + (n >= 0 ? "뒤" : "전"); }
            else if (unit == "month") { r = Deadline.AddMonths(from, n, moveOff); how = Math.Abs(n) + "개월 " + (n >= 0 ? "뒤" : "전"); }
            else { r = Deadline.AddDays(from, n, moveOff); how = "달력일 " + Math.Abs(n) + "일 " + (n >= 0 ? "뒤" : "전"); }
            result = r.Date; rangeFrom = from < r.Date ? from : r.Date; rangeTo = from < r.Date ? r.Date : from;
            big = Deadline.Formal(r.Date);
            line1 = Deadline.Short(from) + " 기준 " + how + " · " + DLabel(r.Date);
            if (unit == "work")
            {
                var skip = new List<string>();
                if (r.Weekends > 0) skip.Add("주말 " + r.Weekends + "일");
                if (r.Holidays > 0) skip.Add("공휴일 " + r.Holidays + "일(" + string.Join(", ", r.HolidayNames.Take(3)) + (r.HolidayNames.Count > 3 ? " 외" : "") + ")");
                line2 = skip.Count > 0 ? "건너뛴 날: " + string.Join(" · ", skip) : "건너뛴 쉬는 날 없음";
                if (!p.HasBase && Holidays.IsOff(from)) line2 += " · 기준일이 쉬는 날이라 다음 근무일부터 셈";
            }
            else
            {
                line2 = r.Moved ? "끝날 " + r.MovedFrom + "이 쉬는 날이라 다음 근무일로 미룸" : (Holidays.IsOff(r.Date) ? "끝날이 쉬는 날입니다" : "끝날이 근무일입니다");
                if (!moveOff && Holidays.IsOff(r.Date)) warn = "끝날이 " + (Holidays.NameOf(r.Date) ?? (r.Date.DayOfWeek == DayOfWeek.Saturday ? "토요일" : "일요일")) + "입니다.";
            }
            Unknown(rangeFrom.Value, rangeTo.Value);
        }

        string DLabel(DateTime d)
        {
            int days = (d - DateTime.Today).Days;
            return days == 0 ? "오늘" : days > 0 ? "오늘부터 D-" + days : "D+" + (-days) + "(지난 날)";
        }

        void Unknown(DateTime a, DateTime b)
        {
            for (int y = Math.Min(a.Year, b.Year); y <= Math.Max(a.Year, b.Year); y++)
                if (!Holidays.KnownYears.Contains(y)) { warn = (warn == null ? "" : warn + " ") + y + "년 공휴일 자료가 없어 주말만 뺐습니다(구글 연결 시 달력의 공휴일은 반영)."; break; }
        }

        // ── 그리기 ───────────────────────────────────────
        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            DrawHeader(g, "기한 계산", HotkeyText + " · 주말 · 공휴일을 빼고 셉니다", S(22), S(16));
            TextRenderer.DrawText(g, "기준일", fBold, new Point(S(22), baseBox.Top + S(10)), Theme.Muted, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, "세는 법", fBold, new Point(S(22), cWork.Top + S(3)), Theme.Muted, TextFormatFlags.NoPadding);
            // 결과 카드
            using (var p = Theme.Round(cardR, S(14)))
            {
                using (var b = new LinearGradientBrush(cardR, Theme.Mix(Theme.Surface, Theme.Sel, 0.5f), Theme.Surface, 90f)) g.FillPath(b, p);
                using (var pen = new Pen(result != null ? Color.FromArgb(120, Theme.Cyan) : Theme.Line)) g.DrawPath(pen, p);
            }
            int x = cardR.X + S(22), y = cardR.Y + S(16);
            if (big != null) { TextRenderer.DrawText(g, big, fHuge, new Point(x - S(2), y), Theme.Text, TextFormatFlags.NoPadding); y += S(48); }
            if (line1 != null) { TextRenderer.DrawText(g, line1, fBold, new Rectangle(x, y, cardR.Width - S(44), S(22)), big != null ? Theme.Cyan : Theme.Muted, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis); y += S(24); }
            int lw = result != null ? bCal.Left - x - S(10) : cardR.Width - S(44);
            if (line2 != null) TextRenderer.DrawText(g, line2, fSmall, new Rectangle(x, y, lw, S(20)), Theme.Muted, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
            if (warn != null) TextRenderer.DrawText(g, "⚠ " + warn, fSmall, new Rectangle(x, y + S(22), lw, S(20)), Theme.Orange, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
            DrawCalendars(g);
        }

        void DrawCalendars(Graphics g)
        {
            if (calR.Height < S(120)) return;
            DateTime a = rangeFrom ?? baseDate, b = rangeTo ?? baseDate;
            var months = new List<DateTime>();
            var ma = new DateTime(a.Year, a.Month, 1); var mb = new DateTime(b.Year, b.Month, 1);
            if (ma == mb) months.Add(ma);
            else if (ma.AddMonths(1) == mb) { months.Add(ma); months.Add(mb); }
            else { months.Add(ma); months.Add(mb); }
            int gap = S(18);
            int mw = (calR.Width - gap * (months.Count - 1)) / months.Count;
            if (months.Count == 1) mw = Math.Min(calR.Width, S(420));
            for (int i = 0; i < months.Count; i++)
                DrawMonth(g, months[i], new Rectangle(calR.X + i * (mw + gap), calR.Y, mw, calR.Height), a, b);
            if (ma.AddMonths(1) < mb)
                TextRenderer.DrawText(g, "⋯", fBold, new Rectangle(calR.X + mw, calR.Y + S(4), gap, S(20)), Theme.Dim, TextFormatFlags.HorizontalCenter);
        }

        void DrawMonth(Graphics g, DateTime m, Rectangle r, DateTime a, DateTime b)
        {
            TextRenderer.DrawText(g, m.Year + "년 " + m.Month + "월", fBold, new Point(r.X, r.Y), Theme.Text, TextFormatFlags.NoPadding);
            int top = r.Y + S(28);
            string[] wd = { "일", "월", "화", "수", "목", "금", "토" };
            int cw = r.Width / 7;
            for (int i = 0; i < 7; i++)
                TextRenderer.DrawText(g, wd[i], fSmall, new Rectangle(r.X + i * cw, top, cw, S(18)), i == 0 ? Theme.Hex("FF7A7A") : i == 6 ? Theme.Hex("7FA8FF") : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.NoPadding);
            top += S(22);
            int first = (int)m.DayOfWeek, days = DateTime.DaysInMonth(m.Year, m.Month);
            int rows = (first + days + 6) / 7;
            int chh = Math.Min(S(34), (r.Bottom - top) / Math.Max(rows, 1));
            for (int d = 1; d <= days; d++)
            {
                var dt = new DateTime(m.Year, m.Month, d);
                int idx = first + d - 1, row = idx / 7, col = idx % 7;
                var cell = new RectangleF(r.X + col * cw + S(2), top + row * chh + S(2), cw - S(4), chh - S(4));
                bool inR = dt >= a && dt <= b;
                bool off = Holidays.IsOff(dt);
                string hn = Holidays.NameOf(dt);
                if (inR && !off && dt != a)
                    using (var p = Theme.Round(cell, S(6))) using (var br = new SolidBrush(Color.FromArgb(46, Theme.Cyan))) g.FillPath(br, p);
                if (inR && off && dt != a && dt != b)
                    using (var p = Theme.Round(cell, S(6))) using (var br = new SolidBrush(Color.FromArgb(30, Theme.Orange))) g.FillPath(br, p);
                if (result != null && dt == result.Value)
                    using (var p = Theme.Round(cell, S(6))) using (var br = new SolidBrush(Theme.Orange)) g.FillPath(br, p);
                if (dt == baseDate && (rangeFrom != null))
                    using (var p = Theme.Round(cell, S(6))) using (var pen = new Pen(Theme.Cyan, 1.6f * k)) g.DrawPath(pen, p);
                Color tc = result != null && dt == result.Value ? Color.White : hn != null ? Theme.Hex("FF8A8A") : col == 0 ? Theme.Hex("FF7A7A") : col == 6 ? Theme.Hex("7FA8FF") : inR ? Theme.Text : Theme.Muted;
                TextRenderer.DrawText(g, d.ToString(), dt == DateTime.Today ? fBold : fSmall, Rectangle.Round(cell), tc, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                if (hn != null && chh >= S(26))
                    using (var br = new SolidBrush(Theme.Hex("FF8A8A"))) g.FillEllipse(br, cell.X + cell.Width / 2 - S(2), cell.Bottom - S(6), S(4), S(4));
            }
            int ly = top + rows * chh + S(6);
            if (ly + S(18) < r.Bottom)
                TextRenderer.DrawText(g, "■ 센 근무일   ■ 건너뛴 쉬는 날   ● 공휴일   □ 기준일", fSmall, new Point(r.X, ly), Theme.Dim, TextFormatFlags.NoPadding);
        }

        // ── 쓰기 ─────────────────────────────────────────
        void Copy(int fmt)
        {
            if (result == null) return;
            var d = result.Value;
            string[] wd = { "일", "월", "화", "수", "목", "금", "토" };
            string t;
            switch (fmt)
            {
                case 1: t = Deadline.Short(d); break;
                case 2: t = d.Month + "월 " + d.Day + "일(" + wd[(int)d.DayOfWeek] + ")"; break;
                case 3: t = d.ToString("yyyy-MM-dd"); break;
                case 4: { int days = (d - DateTime.Today).Days; t = Deadline.Formal(d) + (days > 0 ? " (D-" + days + ")" : days == 0 ? " (오늘)" : ""); break; }
                default: t = Deadline.Formal(d); break;
            }
            if (rangeFrom != null && big != null && big.Contains("~") && fmt == 0) t = big;
            status.Text = Paster.SetClip(t) ? "「" + t + "」 복사했습니다. 붙일 곳에서 Ctrl + V." : "복사하지 못했습니다.";
        }

        void AddToCalendar()
        {
            if (result == null) return;
            var d = result.Value.Date;
            string title = Prompt("업무 달력에 넣을 마감 이름", "예: 드론 교육 계획 보고 마감", "");
            if (title == null) return;
            if (title.Trim().Length == 0) title = "마감";
            var ev = new TP.Ev { Title = title.Trim(), AllDay = true, Start = d, End = d.AddDays(1), Color = TP.Cat.GColor[TP.Cat.DEADLINE], Desc = "기한 계산: " + (input.Box.Text ?? "").Trim() + " (" + (line1 ?? "") + ")" };
            host.Plan.Store.Save(ev, null, err =>
            {
                status.Text = err == null ? "업무 달력에 넣었습니다: " + Deadline.Short(d) + " " + ev.Title + (host.Plan.Connected ? " (휴대폰 · 다른 PC 에도 보입니다)" : "") : "넣지 못했습니다: " + err;
            });
            host.Plan.Refresh(false);
        }

        string Prompt(string title, string hint, string def)
        {
            using (var f = new Form())
            {
                f.Text = title; f.Font = fBody; f.BackColor = Theme.Bg; f.ForeColor = Theme.Text;
                f.FormBorderStyle = FormBorderStyle.FixedDialog; f.MaximizeBox = f.MinimizeBox = false; f.ShowInTaskbar = false; f.StartPosition = FormStartPosition.CenterParent;
                f.ClientSize = new Size(S(440), S(150));
                var box = new BoxEdit(k, false) { Bounds = new Rectangle(S(18), S(18), S(404), S(40)) };
                box.Box.Text = def;
                var lab = new Label { Text = hint + "   ·   날짜: " + Deadline.Formal(result.Value), ForeColor = Theme.Dim, Font = fSmall, Bounds = new Rectangle(S(20), S(64), S(400), S(20)) };
                var ok = new TBtn("넣기", true); var no = new TBtn("취소");
                var bs = ok.Measure(); var ns = no.Measure();
                no.Bounds = new Rectangle(S(422) - ns.Width, S(98), ns.Width, bs.Height);
                ok.Bounds = new Rectangle(no.Left - S(8) - bs.Width - S(12), S(98), bs.Width + S(12), bs.Height);
                ok.Click += (s, e) => { f.DialogResult = DialogResult.OK; f.Close(); };
                no.Click += (s, e) => { f.DialogResult = DialogResult.Cancel; f.Close(); };
                f.Controls.AddRange(new Control[] { box, lab, ok, no });
                f.KeyPreview = true;
                f.KeyDown += (s, e) => { if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; f.DialogResult = DialogResult.OK; f.Close(); } else if (e.KeyCode == Keys.Escape) { f.DialogResult = DialogResult.Cancel; f.Close(); } };
                f.HandleCreated += (s, e) => Theme.DarkFrame(f.Handle);
                f.Shown += (s, e) => box.Box.Focus();
                return f.ShowDialog(this) == DialogResult.OK ? box.Box.Text : null;
            }
        }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == (Keys.Control | Keys.C) && !(input.Box.Focused && input.Box.SelectionLength > 0) && !(baseBox.Box.Focused && baseBox.Box.SelectionLength > 0)) { Copy(0); return true; }
            if (keyData == Keys.Enter && input.Box.Focused) { Copy(0); return true; }
            if (keyData == (Keys.Control | Keys.D)) { AddToCalendar(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        protected override bool OnEscape()
        {
            if (input.Box.TextLength > 0) { input.Box.Clear(); return true; }
            Hide(); return true;
        }

        public void Open(Rectangle anchor)
        {
            if (!Visible && baseDate != DateTime.Today && baseBox.Box.Text == Deadline.Formal(baseDate)) { }   // 지정한 기준일은 유지
            ShowNear(anchor);
            input.Box.Focus(); input.Box.SelectAll();
        }

        /// <summary>시험 · 화면용: 입력을 넣고 계산</summary>
        public void Demo(string s) { input.Box.Text = s; }
    }
}
