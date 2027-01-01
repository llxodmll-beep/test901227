// 3.22 기능 더하기(레퍼런스: 구글 캘린더 찾기 · Time insights, Sunsama 「못 끝낸 일 넘기기」, 주간업무보고 양식)
//  · 일정 찾기(Ctrl + F) · 주간 업무 정리 복사 · 기한 지난 마감 정리 · 이번 달 한눈에
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace TaePlan
{
    /// <summary>받아 둔 범위 밖의 일정도 뒤에서 받아 온다(연결이 없으면 받아 둔 것만)</summary>
    static class Fetch
    {
        public static void Range(Store st, DateTime from, DateTime to, Control ui, Action<List<Ev>, string> done)
        {
            var have = st.Events.Where(e => e.End > from && e.Start < to).Select(e => e.Clone()).ToList();
            var b = st.Backend;
            if (b == null || !b.Ready) { done(have, null); return; }
            Task.Factory.StartNew(() =>
            {
                List<Ev> list = null; string err = null;
                try { list = b.List(from, to); } catch (Exception ex) { err = ex.Message; }
                try
                {
                    if (ui.IsDisposed) return;
                    ui.BeginInvoke((Action)(() => { if (!ui.IsDisposed) done(list ?? have, err); }));
                }
                catch { }
            });
        }

        /// <summary>같은 일정(반복 회차 포함)이 두 번 들어가지 않게</summary>
        public static List<Ev> Uniq(IEnumerable<Ev> evs)
        {
            return evs.Where(e => !e.Holiday && !MemoStore.IsMemo(e)).GroupBy(e => e.Key + "|" + e.Start.Ticks).Select(g => g.First()).ToList();
        }

        public static string When(Ev x)
        {
            if (x.AllDay) return (x.End - x.Start).TotalDays > 1 ? "~" + x.End.AddDays(-1).ToString("M/d") : "종일";
            return x.Start.ToString("HH:mm");
        }
        public static string Day(DateTime d) { return d.ToString("M/d") + "(" + Quick.WdName(d) + ")"; }
    }

    /// <summary>끌어 놓은 글(메모 줄 · 다른 프로그램의 글) → 일정 제목 · 장소 · 분류</summary>
    static class DropText
    {
        public const string Format = "TaePlan.MemoLine";

        public static string From(IDataObject d)
        {
            if (d == null) return null;
            string t = null;
            try
            {
                if (d.GetDataPresent(Format)) t = d.GetData(Format) as string;
                if (t == null && d.GetDataPresent(DataFormats.UnicodeText)) t = d.GetData(DataFormats.UnicodeText) as string;
                if (t == null && d.GetDataPresent(DataFormats.Text)) t = d.GetData(DataFormats.Text) as string;
            }
            catch { return null; }
            return t == null || Title(t) == "" ? null : t;
        }

        /// <summary>첫 줄에서 체크 표시 · 글머리 · 느낌표를 떼고 한 줄로</summary>
        public static string Title(string t)
        {
            if (t == null) return "";
            string line = t.Replace("\r", "").Split('\n').Select(l => l.Trim()).FirstOrDefault(l => l.Length > 0) ?? "";
            line = System.Text.RegularExpressions.Regex.Replace(line, @"^(?:[☐☑□■✓✔•·\-\*!]+\s*|\d{1,2}[.)]\s+|\[[ xX]?\]\s*)+", "");
            line = System.Text.RegularExpressions.Regex.Replace(line, @"\s+", " ").Trim();
            if (line.Length > 80) line = line.Substring(0, 79) + "…";
            return line;
        }

        /// <summary>새 일정 만들기: 제목 속 @장소 · #분류는 읽어 칸으로 옮김(날짜 · 시간 글은 그대로 둠 — 놓은 자리가 날짜)</summary>
        public static Ev ToEv(string text, DateTime s, DateTime e, bool all)
        {
            string t = " " + Title(text) + " ", loc = ""; int cat = -1;
            var m = System.Text.RegularExpressions.Regex.Match(t, @"\s@(\S+)");
            if (m.Success) { loc = m.Groups[1].Value; t = t.Remove(m.Index, m.Length).Insert(m.Index, " "); }
            m = System.Text.RegularExpressions.Regex.Match(t, @"\s#(\S+)");
            if (m.Success)
            {
                string c = m.Groups[1].Value;
                for (int i = 0; i < Cat.Names.Length; i++) if (Cat.Names[i].StartsWith(c) || (c == "보고" || c == "마감") && i == Cat.DEADLINE) cat = i;
                t = t.Remove(m.Index, m.Length).Insert(m.Index, " ");
            }
            t = System.Text.RegularExpressions.Regex.Replace(t, @"\s+", " ").Trim();
            if (t == "") t = Title(text);
            if (all) { s = s.Date; e = e.Date > s ? e.Date : s.AddDays(1); }
            return new Ev { Title = t, Loc = loc, AllDay = all, Start = s, End = e, Color = Cat.GColor[cat >= 0 ? cat : Cat.OTHER] };
        }
    }

    /// <summary>D-day 고정 칸(3.25): 고른 일정을 오른쪽 칸 맨 위에 늘 띄운다. 이 PC 의 설정 파일에 기억(구글 일정은 고치지 않음)</summary>
    class Pins
    {
        public class Pin { public string Key, Title, Color; public DateTime Start; public bool AllDay; }
        public const int Max = 5;
        public readonly List<Pin> Items = new List<Pin>();
        readonly Settings cfg;
        const char RS = '\u001e', FS = '\u001f';

        public Pins(Settings cfg)
        {
            this.cfg = cfg;
            foreach (var row in (cfg == null ? "" : cfg.Get("pins", "")).Split(RS))
            {
                var f = row.Split(FS); long t;
                if (f.Length < 5 || !long.TryParse(f[1], out t)) continue;
                Items.Add(new Pin { Key = f[0], Start = new DateTime(t), AllDay = f[2] == "1", Color = f[3], Title = f[4] });
            }
        }
        void Save() { if (cfg != null) cfg.Set("pins", string.Join(RS.ToString(), Items.Select(p => p.Key + FS + p.Start.Ticks + FS + (p.AllDay ? "1" : "0") + FS + (p.Color ?? "") + FS + (p.Title ?? "").Replace(FS, ' ').Replace(RS, ' ')))); }

        public bool Has(Ev e) { return e != null && Items.Any(p => p.Key == e.Key); }
        /// <summary>고정 ↔ 풀기. 꽉 찼으면 false</summary>
        public bool Toggle(Ev e)
        {
            var old = Items.FirstOrDefault(p => p.Key == e.Key);
            if (old != null) { Items.Remove(old); Save(); return true; }
            if (Items.Count >= Max) return false;
            Items.Add(new Pin { Key = e.Key, Title = e.CleanTitle, Color = e.Color, Start = e.Start, AllDay = e.AllDay });
            Save(); return true;
        }
        public void Remove(Pin p) { Items.Remove(p); Save(); }

        /// <summary>받은 일정에 같은 것이 있으면 제목 · 날짜를 맞추고, 지난 지 30일 넘은 것은 뺀다</summary>
        public bool Sync(IEnumerable<Ev> evs, DateTime today)
        {
            bool ch = false;
            foreach (var p in Items)
            {
                var e = evs.FirstOrDefault(x => x.Key == p.Key);
                if (e == null) continue;
                if (e.Start != p.Start || e.CleanTitle != p.Title || e.Color != p.Color) { p.Start = e.Start; p.Title = e.CleanTitle; p.Color = e.Color; p.AllDay = e.AllDay; ch = true; }
            }
            if (Items.RemoveAll(p => (today - p.Start.Date).Days > 30) > 0) ch = true;
            if (ch) Save();
            return ch;
        }

        public List<Pin> Sorted(DateTime today) { return Items.OrderBy(p => p.Start.Date < today ? 1 : 0).ThenBy(p => p.Start).ToList(); }

        public static string DText(DateTime d, DateTime today)
        {
            int n = (d.Date - today.Date).Days;
            return n == 0 ? "D-day" : n > 0 ? "D-" + n : "D+" + (-n);
        }
    }

    /// <summary>체험판(--demo) 시험 기록: %TEMP%\taeplan-demo-trace.log</summary>
    static class DemoTrace
    {
        public static bool On;
        public static void T(string s)
        {
            if (!On) return;
            try { System.IO.File.AppendAllText(System.IO.Path.Combine(System.IO.Path.GetTempPath(), "taeplan-demo-trace.log"), Environment.TickCount + " " + s + "\r\n", Encoding.UTF8); } catch { }
        }
    }

    /// <summary>주간 업무 정리: 금주 실적 · 차주 계획 · 다가오는 마감(개조식)</summary>
    static class WeekReport
    {
        public static DateTime Monday(DateTime d) { return d.Date.AddDays(-(((int)d.DayOfWeek + 6) % 7)); }

        public static string Build(List<Ev> evs, DateTime monday, DateTime today)
        {
            evs = Fetch.Uniq(evs);
            DateTime nextMon = monday.AddDays(7), nextEnd = monday.AddDays(14);
            var sb = new StringBuilder();
            sb.AppendLine("[주간 업무 정리] " + Fetch.Day(monday) + " ~ " + Fetch.Day(monday.AddDays(6)));
            Part(sb, "1. 금주 실적", evs, monday, nextMon, today, true);
            Part(sb, "2. 차주 계획", evs, nextMon, nextEnd, today, false);
            var dl = evs.Where(x => Cat.IsDeadline(x) && !x.Done && x.Start.Date >= today && x.Start.Date <= today.AddDays(21))
                        .OrderBy(x => x.Start).ToList();
            sb.AppendLine();
            sb.AppendLine("3. 다가오는 마감(3주 안)");
            if (dl.Count == 0) sb.AppendLine(" ○ 없음");
            foreach (var x in dl)
            {
                int dd = (x.Start.Date - today).Days;
                sb.AppendLine(" ○ " + Fetch.Day(x.Start) + " " + x.CleanTitle + " (" + (dd == 0 ? "D-day" : "D-" + dd) + ")");
            }
            return sb.ToString().TrimEnd();
        }

        static int Part(StringBuilder sb, string head, List<Ev> evs, DateTime a, DateTime b, DateTime today, bool past)
        {
            sb.AppendLine();
            sb.AppendLine(head + " (" + a.ToString("M/d") + " ~ " + b.AddDays(-1).ToString("M/d") + ")");
            int n = 0;
            for (var d = a; d < b; d = d.AddDays(1))
            {
                // 여러 날 일정은 시작한 날(또는 범위 첫날)에 한 번만
                var list = evs.Where(x => x.OnDay(d) && (x.Start.Date == d || (d == a && x.Start.Date < a)))
                              .OrderBy(x => x.AllDay ? 0 : 1).ThenBy(x => x.Start).ToList();
                foreach (var x in list)
                {
                    string tail = "";
                    if (past && x.Done) tail = " (완료)";
                    else if (past && Cat.IsDeadline(x) && x.Start.Date < today) tail = " (미완료)";
                    sb.AppendLine(" ○ " + Fetch.Day(d) + " " + Fetch.When(x) + " " + x.CleanTitle + (string.IsNullOrEmpty(x.Loc) ? "" : " @" + x.Loc) + tail);
                    n++;
                }
            }
            if (n == 0) sb.AppendLine(" ○ 일정 없음");
            return n;
        }
    }

    /// <summary>작은 도구 창의 공통 틀(어두운 바탕 · Esc 로 닫기)</summary>
    class ToolWin : Form
    {
        protected readonly float k;
        protected readonly Font fBody = new Font("Malgun Gothic", 10f), fSmall = new Font("Malgun Gothic", 9f),
                                fBold = new Font("Malgun Gothic", 10f, FontStyle.Bold), fHead = new Font("Malgun Gothic", 12f, FontStyle.Bold);
        protected int S(float v) { return (int)Math.Round(v * k); }

        public ToolWin(string title, float scale, int w, int h)
        {
            k = scale;
            Text = "태데스크 · " + title;
            Font = fBody; BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false; MinimizeBox = false; ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent; KeyPreview = true;
            ClientSize = new Size(S(w), S(h));
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
        }
        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }
        protected override void OnLoad(EventArgs e)
        {
            base.OnLoad(e);
            // 창 · 도구 창을 달력 창 가운데에(Show(owner) 는 CenterParent 를 따르지 않는다)
            if (Owner != null)
            {
                var o = Owner.Bounds; var wa = Screen.FromRectangle(o).WorkingArea;
                int x = o.Left + (o.Width - Width) / 2, y = o.Top + (o.Height - Height) / 2;
                Location = new Point(Math.Max(wa.Left, Math.Min(wa.Right - Width, x)), Math.Max(wa.Top, Math.Min(wa.Bottom - Height, y)));
            }
        }
        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { Close(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }
    }

    /// <summary>줄마다 직접 그리는 목록(누르기 · 마우스 올림 · 줄 안 단추)</summary>
    class RowList : Control
    {
        public class Row
        {
            public string Head;                // 구역 제목 줄이면 글
            public string Left, Title, Sub;
            public Color Mark = Theme.Cyan;
            public Ev Ev;
            public string[] Btns;              // 줄 오른쪽 단추 이름
            public bool Dim;
        }
        public List<Row> Rows = new List<Row>();
        public string Empty = "";
        public event Action<Row> Pick;
        public event Action<Row, int> Button;
        readonly float k;
        int scroll, hot = -1, hotBtn = -1, sel = -1;
        readonly List<Rectangle> rowR = new List<Rectangle>();
        readonly List<Rectangle[]> btnR = new List<Rectangle[]>();
        readonly Font fTitle = new Font("Malgun Gothic", 10f), fSub = new Font("Malgun Gothic", 9f), fHead = new Font("Malgun Gothic", 9f, FontStyle.Bold), fBtn = new Font("Malgun Gothic", 9f, FontStyle.Bold);
        int S(float v) { return (int)Math.Round(v * k); }

        public RowList(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
            BackColor = Theme.Bg; TabStop = true;
        }
        int RowH(Row r) { return r.Head != null ? S(34) : S(52); }
        int Total { get { return Rows.Sum(r => RowH(r)); } }
        public void Reset() { scroll = 0; sel = -1; hot = -1; Invalidate(); }
        public int Selected { get { return sel; } }
        public void SetSelected(int i)
        {
            if (Rows.Count == 0) { sel = -1; Invalidate(); return; }
            i = Math.Max(0, Math.Min(Rows.Count - 1, i));
            int dir = i >= sel ? 1 : -1;
            while (i >= 0 && i < Rows.Count && Rows[i].Head != null) i += dir;
            if (i < 0 || i >= Rows.Count) return;
            sel = i;
            int top = 0; for (int j = 0; j < i; j++) top += RowH(Rows[j]);
            if (top - scroll < 0) scroll = top;
            else if (top + RowH(Rows[i]) - scroll > Height) scroll = top + RowH(Rows[i]) - Height;
            Invalidate();
        }
        public void Activate() { if (sel >= 0 && sel < Rows.Count && Pick != null) Pick(Rows[sel]); }

        protected override void OnMouseWheel(MouseEventArgs e)
        {
            scroll = Math.Max(0, Math.Min(Math.Max(0, Total - Height), scroll - e.Delta / 2));
            Invalidate(); base.OnMouseWheel(e);
        }
        protected override void OnMouseMove(MouseEventArgs e)
        {
            int h = -1, hb = -1;
            for (int i = 0; i < rowR.Count; i++)
                if (rowR[i].Contains(e.Location))
                {
                    h = i;
                    var bs = btnR[i]; if (bs != null) for (int j = 0; j < bs.Length; j++) if (bs[j].Contains(e.Location)) hb = j;
                }
            if (h != hot || hb != hotBtn) { hot = h; hotBtn = hb; Invalidate(); }
            Cursor = h >= 0 && Rows[h].Head == null ? Cursors.Hand : Cursors.Default;
            base.OnMouseMove(e);
        }
        protected override void OnMouseLeave(EventArgs e) { hot = -1; hotBtn = -1; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnMouseClick(MouseEventArgs e)
        {
            Focus();
            for (int i = 0; i < rowR.Count; i++)
            {
                if (!rowR[i].Contains(e.Location) || Rows[i].Head != null) continue;
                var bs = btnR[i];
                if (bs != null) for (int j = 0; j < bs.Length; j++) if (bs[j].Contains(e.Location)) { if (Button != null) Button(Rows[i], j); return; }
                sel = i; Invalidate();
                if (Pick != null) Pick(Rows[i]);
                return;
            }
            base.OnMouseClick(e);
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(BackColor); rowR.Clear(); btnR.Clear();
            g.SmoothingMode = SmoothingMode.AntiAlias;
            if (Rows.Count == 0)
            {
                TextRenderer.DrawText(g, Empty, fTitle, new Rectangle(S(12), S(24), Width - S(24), S(60)), Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.WordBreak);
                return;
            }
            int y = -scroll, pad = S(6);
            for (int i = 0; i < Rows.Count; i++)
            {
                var r = Rows[i]; int h = RowH(r);
                var rr = new Rectangle(pad, y, Width - pad * 2, h);
                rowR.Add(rr); btnR.Add(null);
                if (y + h < 0 || y > Height) { y += h; continue; }
                if (r.Head != null)
                {
                    TextRenderer.DrawText(g, r.Head, fHead, new Rectangle(rr.X + S(6), rr.Y + S(10), rr.Width, S(20)), Theme.Muted, TextFormatFlags.NoPadding);
                    y += h; continue;
                }
                var card = new Rectangle(rr.X, rr.Y + S(3), rr.Width, h - S(6));
                if (i == hot || i == sel)
                    using (var p = Theme.Round(card, S(8))) using (var b = new SolidBrush(i == sel ? Theme.Sel : Theme.Surface)) g.FillPath(b, p);
                using (var p = Theme.Round(new RectangleF(card.X + S(6), card.Y + S(9), S(4), card.Height - S(18)), S(2))) using (var b = new SolidBrush(r.Mark)) g.FillPath(b, p);
                int lw = S(96);
                TextRenderer.DrawText(g, r.Left ?? "", fSub, new Rectangle(card.X + S(16), card.Y, lw, card.Height), r.Dim ? Theme.Dim : Theme.Muted, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding | TextFormatFlags.WordBreak);
                int right = card.Right - S(8);
                if (r.Btns != null)
                {
                    var bs = new Rectangle[r.Btns.Length];
                    for (int j = r.Btns.Length - 1; j >= 0; j--)
                    {
                        int bw = TextRenderer.MeasureText(r.Btns[j], fBtn).Width + S(14);
                        bs[j] = new Rectangle(right - bw, card.Y + (card.Height - S(30)) / 2, bw, S(30));
                        right = bs[j].Left - S(6);
                        bool hb = i == hot && j == hotBtn;
                        using (var p = Theme.Round(bs[j], S(15)))
                        {
                            using (var b = new SolidBrush(hb ? Theme.Sel : Theme.Bg2)) g.FillPath(b, p);
                            using (var pen = new Pen(hb ? Theme.Cyan : Theme.Line)) g.DrawPath(pen, p);
                        }
                        TextRenderer.DrawText(g, r.Btns[j], fBtn, bs[j], hb ? Theme.Cyan : Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                    }
                    btnR[i] = bs;
                }
                int tx = card.X + S(16) + lw + S(8), tw = right - tx - S(4);
                bool hasSub = !string.IsNullOrEmpty(r.Sub);
                TextRenderer.DrawText(g, r.Title ?? "", fTitle, new Rectangle(tx, card.Y + (hasSub ? S(5) : 0), tw, hasSub ? S(22) : card.Height), r.Dim ? Theme.Muted : Theme.Text,
                    (hasSub ? 0 : TextFormatFlags.VerticalCenter) | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
                if (hasSub)
                    TextRenderer.DrawText(g, r.Sub, fSub, new Rectangle(tx, card.Y + S(25), tw, S(18)), Theme.Dim, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
                y += h;
            }
        }
    }

    /// <summary>일정 찾기(Ctrl + F): 앞뒤 1년 일정에서 낱말로 찾고, 누르면 그 날로 간다</summary>
    class FindWin : ToolWin
    {
        readonly TextBox box = new TextBox();
        readonly Label stat = new Label();
        readonly RowList list;
        List<Ev> all = new List<Ev>();
        bool wide;                             // 앞뒤 1년을 다 받았는지
        readonly Action<DateTime> go;

        public FindWin(App app, float scale, Action<DateTime> go, string first) : base("일정 찾기", scale, 560, 600)
        {
            this.go = go;
            int x = S(20), w = ClientSize.Width - S(40);
            box.Font = new Font("Malgun Gothic", 12f);
            box.BackColor = Theme.Surface; box.ForeColor = Theme.Text; box.BorderStyle = BorderStyle.FixedSingle;
            box.Location = new Point(x, S(18)); box.Width = w;
            Controls.Add(box);
            stat.ForeColor = Theme.Dim; stat.Font = fSmall; stat.AutoSize = false;
            stat.Location = new Point(x, box.Bottom + S(8)); stat.Size = new Size(w, S(22));
            Controls.Add(stat);
            list = new RowList(scale) { Location = new Point(S(10), stat.Bottom + S(6)) };
            list.Size = new Size(ClientSize.Width - S(20), ClientSize.Height - list.Top - S(12));
            list.Empty = "찾을 낱말을 쓰세요.\n예) 드론 · 회의 · 3층 · 결과보고";
            Controls.Add(list);
            list.Pick += r => { if (r.Ev != null) { go(r.Ev.Start.Date); Close(); } };
            box.TextChanged += (s, e) => Filter();
            box.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Down) { e.SuppressKeyPress = true; list.SetSelected(list.Selected + 1); }
                else if (e.KeyCode == Keys.Up) { e.SuppressKeyPress = true; list.SetSelected(list.Selected - 1); }
                else if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; if (list.Selected < 0) list.SetSelected(0); list.Activate(); }
            };
            all = Fetch.Uniq(app.Store.Events);
            stat.Text = "받아 둔 일정에서 찾는 중 · 앞뒤 1년 일정을 받아 오는 중…";
            DateTime t = DateTime.Today;
            Fetch.Range(app.Store, t.AddDays(-366), t.AddDays(366), this, (evs, err) =>
            {
                all = Fetch.Uniq(evs); wide = err == null;
                if (err != null) stat.Text = "앞뒤 1년 일정을 받지 못해, 받아 둔 일정에서만 찾습니다.";
                Filter();
            });
            if (!string.IsNullOrEmpty(first)) box.Text = first;
            Shown += (s, e) => { box.Focus(); box.SelectionStart = box.Text.Length; };
            Filter();
        }

        static string Norm(string s) { return (s ?? "").Replace(" ", "").ToLowerInvariant(); }

        void Filter()
        {
            string q = Norm(box.Text);
            list.Rows.Clear(); list.Reset();
            if (q.Length == 0)
            {
                if (wide) stat.Text = "앞뒤 1년 일정 " + all.Count.ToString("N0") + "건에서 찾습니다. ↑↓ 로 고르고 Enter 를 누르면 그 날로 갑니다.";
                list.Invalidate(); return;
            }
            DateTime t = DateTime.Today;
            var hit = all.Where(e => Norm(e.CleanTitle).Contains(q) || Norm(e.Loc).Contains(q) || Norm(e.Desc).Contains(q)).ToList();
            var next = hit.Where(e => e.End > t).OrderBy(e => e.Start).Take(200).ToList();
            var past = hit.Where(e => e.End <= t).OrderByDescending(e => e.Start).Take(200).ToList();
            if (next.Count > 0) { list.Rows.Add(new RowList.Row { Head = "오늘 이후 일정 " + next.Count + "건" }); foreach (var e in next) list.Rows.Add(RowOf(e, false)); }
            if (past.Count > 0) { list.Rows.Add(new RowList.Row { Head = "지난 일정 " + past.Count + "건" }); foreach (var e in past) list.Rows.Add(RowOf(e, true)); }
            list.Empty = "「" + box.Text.Trim() + "」이(가) 든 일정이 없습니다.";
            stat.Text = hit.Count == 0 ? "찾은 일정 없음" : "찾은 일정 " + hit.Count + "건 · 누르거나 Enter 로 그 날로 갑니다" + (wide ? "" : " (받아 둔 범위에서만)");
            if (list.Rows.Count > 0) list.SetSelected(0);
            list.Invalidate();
        }

        static RowList.Row RowOf(Ev e, bool past)
        {
            string sub = string.IsNullOrEmpty(e.Loc) ? Cat.Names[Cat.Of(e)] : "@ " + e.Loc + " · " + Cat.Names[Cat.Of(e)];
            return new RowList.Row
            {
                Left = e.Start.ToString("yyyy. M. d.") + "\n" + Quick.WdName(e.Start) + " " + Fetch.When(e),
                Title = (e.Done ? "✓ " : "") + e.CleanTitle, Sub = sub, Mark = Cat.ColorOf(e), Ev = e, Dim = past || e.Done
            };
        }
    }

    /// <summary>기한 지난 마감 정리: 끝낸 일로 표시하거나 오늘로 옮긴다</summary>
    class OverdueWin : ToolWin
    {
        readonly RowList list;
        readonly Label stat = new Label();
        List<Ev> items = new List<Ev>();
        readonly Action<Ev> done, today;

        public static List<Ev> Pick(IEnumerable<Ev> evs, DateTime t)
        {
            return Fetch.Uniq(evs).Where(e => Cat.IsDeadline(e) && !e.Done && e.Editable && e.Start.Date < t && e.Start.Date >= t.AddDays(-60))
                                  .OrderByDescending(e => e.Start).ToList();
        }

        public OverdueWin(App app, float scale, Action<Ev> markDone, Action<Ev> toToday) : base("기한 지난 마감", scale, 560, 480)
        {
            done = markDone; today = toToday;
            int x = S(20), w = ClientSize.Width - S(40);
            var head = new Label { Text = "기한이 지났는데 끝낸 일로 표시하지 않은 마감(지난 60일)", Font = fBold, ForeColor = Theme.Text, AutoSize = false, Location = new Point(x, S(16)), Size = new Size(w, S(24)) };
            Controls.Add(head);
            stat.ForeColor = Theme.Dim; stat.Font = fSmall; stat.AutoSize = false; stat.Location = new Point(x, head.Bottom + S(2)); stat.Size = new Size(w, S(22));
            stat.Text = "받아 오는 중…";
            Controls.Add(stat);
            list = new RowList(scale) { Location = new Point(S(10), stat.Bottom + S(6)) };
            list.Size = new Size(ClientSize.Width - S(20), ClientSize.Height - list.Top - S(12));
            list.Empty = "기한 지난 마감이 없습니다.";
            Controls.Add(list);
            list.Button += (r, j) =>
            {
                if (r.Ev == null) return;
                if (j == 0) done(r.Ev); else today(r.Ev);
                items.RemoveAll(e => e.Key == r.Ev.Key && e.Start == r.Ev.Start);
                Show(items);
            };
            DateTime t = DateTime.Today;
            Show(Pick(app.Store.Events, t));
            Fetch.Range(app.Store, t.AddDays(-60), t.AddDays(1), this, (evs, err) => { Show(Pick(evs, t)); if (err != null) stat.Text += " (받아 둔 범위에서만)"; });
        }

        void Show(List<Ev> evs)
        {
            items = evs;
            list.Rows.Clear();
            foreach (var e in items)
            {
                int late = (DateTime.Today - e.Start.Date).Days;
                list.Rows.Add(new RowList.Row { Left = Fetch.Day(e.Start) + "\n" + late + "일 지남", Title = e.CleanTitle, Sub = e.Loc, Mark = Theme.Orange, Ev = e, Btns = new[] { "끝냄", "오늘로" } });
            }
            stat.Text = items.Count == 0 ? "모두 정리했습니다." : items.Count + "건 · [끝냄] 은 끝낸 일로 표시, [오늘로] 는 오늘 날짜로 옮깁니다.";
            list.Reset();
        }
    }

    /// <summary>이번 달 한눈에: 분류별 건수 · 시간, 지난달과 견주기</summary>
    class GlanceWin : ToolWin
    {
        readonly DateTime m1;
        List<Ev> cur, prev;
        string err;
        bool loading = true;

        public GlanceWin(App app, float scale, DateTime month) : base("한 달 한눈에", scale, 560, 470)
        {
            m1 = new DateTime(month.Year, month.Month, 1);
            DoubleBuffered = true;
            var pm = m1.AddMonths(-1);
            cur = In(app.Store.Events, m1); prev = new List<Ev>();
            Fetch.Range(app.Store, pm, m1.AddMonths(1), this, (evs, e) =>
            {
                cur = In(evs, m1); prev = In(evs, pm); err = e; loading = false; Invalidate();
            });
        }

        static List<Ev> In(IEnumerable<Ev> evs, DateTime m)
        {
            var end = m.AddMonths(1);
            return Fetch.Uniq(evs).Where(e => e.Start >= m && e.Start < end).ToList();
        }

        public static double Hours(Ev e)
        {
            if (e.AllDay) return 0;
            return Math.Max(0, Math.Min(24, (e.End - e.Start).TotalHours));
        }
        public static int Days(Ev e) { return e.AllDay ? Math.Max(1, (int)Math.Round((e.End - e.Start).TotalDays)) : 0; }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.SmoothingMode = SmoothingMode.AntiAlias;
            int x = S(24), w = ClientSize.Width - S(48), y = S(18);
            TextRenderer.DrawText(g, m1.Year + "년 " + m1.Month + "월 일정 한눈에", fHead, new Point(x, y), Theme.Text, TextFormatFlags.NoPadding);
            y += S(34);
            int n = cur.Count, np = prev.Count;
            double h = cur.Sum(Hours);
            string diff = loading ? "" : np == 0 ? "" : n > np ? "지난달보다 " + (n - np) + "건 많음" : n < np ? "지난달보다 " + (np - n) + "건 적음" : "지난달과 같음";
            string line = "일정 " + n + "건 · 시간 정한 일정 " + h.ToString("0.#") + "시간" + (diff == "" ? "" : " · " + diff);
            TextRenderer.DrawText(g, line, fBody, new Point(x, y), Theme.Muted, TextFormatFlags.NoPadding);
            y += S(34);
            // 분류별 막대: 건수(길이) · 시간/일수(오른쪽 글)
            int max = Math.Max(1, Enumerable.Range(0, Cat.Names.Length).Max(i => cur.Count(ev => Cat.Of(ev) == i)));
            int lw = S(84), rw = S(150), bw = w - lw - rw - S(12);
            for (int i = 0; i < Cat.Names.Length; i++)
            {
                var evs = cur.Where(ev => Cat.Of(ev) == i).ToList();
                int c = evs.Count;
                var col = Cat.ColorOfCat(i);
                TextRenderer.DrawText(g, Cat.Names[i], fBody, new Rectangle(x, y, lw, S(28)), Theme.Text, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                var track = new Rectangle(x + lw, y + S(8), bw, S(12));
                using (var p = Theme.Round(track, S(6))) using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                if (c > 0)
                {
                    var bar = new Rectangle(track.X, track.Y, Math.Max(S(12), (int)(track.Width * (double)c / max)), track.Height);
                    using (var p = Theme.Round(bar, S(6))) using (var b = new SolidBrush(col)) g.FillPath(b, p);
                }
                double hh = evs.Sum(Hours); int dd = evs.Sum(Days);
                string right = c + "건" + (hh > 0 ? " · " + hh.ToString("0.#") + "시간" : "") + (dd > 0 ? " · " + dd + "일" : "");
                TextRenderer.DrawText(g, right, fSmall, new Rectangle(track.Right + S(12), y, rw, S(28)), c > 0 ? Theme.Text : Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                y += S(36);
            }
            y += S(8);
            using (var pen = new Pen(Theme.Line)) g.DrawLine(pen, x, y, x + w, y);
            y += S(14);
            // 가장 바쁜 요일 · 바쁜 주
            if (n > 0)
            {
                var wd = cur.GroupBy(ev => (int)ev.Start.DayOfWeek).OrderByDescending(gr => gr.Count()).First();
                var wk = cur.GroupBy(ev => WeekReport.Monday(ev.Start)).OrderByDescending(gr => gr.Count()).First();
                TextRenderer.DrawText(g, "가장 많은 요일: " + "일월화수목금토"[wd.Key] + "요일(" + wd.Count() + "건)", fBody, new Point(x, y), Theme.Text, TextFormatFlags.NoPadding);
                y += S(26);
                TextRenderer.DrawText(g, "이 달에서 가장 바쁜 주: " + Fetch.Day(wk.Key) + " 주(" + wk.Count() + "건)", fBody, new Point(x, y), Theme.Text, TextFormatFlags.NoPadding);
                y += S(26);
            }
            string foot = loading ? "구글 캘린더에서 받아 오는 중…" : err != null ? "받지 못해 받아 둔 일정으로만 셈했습니다." : "시간은 시작 · 끝 시각을 정한 일정만 더합니다. 종일 일정은 날수로 셉니다.";
            TextRenderer.DrawText(g, foot, fSmall, new Rectangle(x, ClientSize.Height - S(34), w, S(22)), Theme.Dim, TextFormatFlags.NoPadding);
        }
    }
}
