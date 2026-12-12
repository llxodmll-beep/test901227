// 업무 길라잡이 창: 왼쪽 목록(찾기 · 분류) / 오른쪽 한 업무의 절차 · 복사 문구 · 서식 · 근거 · 메모 · 처리 기록
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Text;
using System.IO;
using System.Linq;
using System.Windows.Forms;
using Theme = QuickFind.Theme;
using TP = TaePlan;

namespace TaeTools
{
    class GuideForm : ToolForm
    {
        readonly Host host;
        readonly GuideStore st;
        readonly QuickFind.SearchBox search;
        readonly List<QuickFind.Chip> chips = new List<QuickFind.Chip>();
        readonly ListBox list = new ListBox();
        readonly Panel detail = new Panel();
        readonly TBtn bNew, bMore;
        readonly ContextMenuStrip moreMenu = new ContextMenuStrip();
        readonly Label status = new Label();
        int view;                                   // 0 전체 · 1 서식 모음 · 2 진행 중 · 3 고정
        GItem cur;
        readonly List<object> rows = new List<object>();   // string = 분류 머리, GItem = 업무
        static readonly string[] Views = { "전체", "서식 모음", "진행 중", "고정" };
        public static Action<string> Trace;

        public GuideForm(Host host, GuideStore store) : base("업무 길라잡이", 1040, 700)
        {
            this.host = host; st = store;
            search = new QuickFind.SearchBox(k) { Hint = "" };
            search.Box.Font = new Font("Malgun Gothic", 11f);
            search.Box.TextChanged += (s, e) => Fill(true);
            search.Box.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Down) { MoveSel(1); e.Handled = e.SuppressKeyPress = true; }
                else if (e.KeyCode == Keys.Up) { MoveSel(-1); e.Handled = e.SuppressKeyPress = true; }
            };
            Controls.Add(search);
            for (int i = 0; i < Views.Length; i++)
            {
                var c = new QuickFind.Chip(Views[i]) { On = i == 0, Font = fSmall };
                int v = i; c.Click += (s, e) => { view = v; foreach (var x in chips) { x.On = x == c; x.Invalidate(); } Fill(true); };
                chips.Add(c); Controls.Add(c);
            }
            list.DrawMode = DrawMode.OwnerDrawVariable;
            list.BorderStyle = BorderStyle.None;
            list.BackColor = Theme.Bg; list.ForeColor = Theme.Text;
            list.IntegralHeight = false;
            list.MeasureItem += (s, e) => { e.ItemHeight = e.Index >= 0 && e.Index < rows.Count && rows[e.Index] is string ? S(34) : S(58); };
            list.DrawItem += DrawRow;
            list.SelectedIndexChanged += (s, e) => { var it = list.SelectedIndex >= 0 && list.SelectedIndex < rows.Count ? rows[list.SelectedIndex] as GItem : null; if (it != null && it != cur) Show(it); };
            list.MouseMove += (s, e) => { int i = list.IndexFromPoint(e.Location); list.Cursor = i >= 0 && i < rows.Count && rows[i] is GItem ? Cursors.Hand : Cursors.Default; };
            Controls.Add(list);
            detail.AutoScroll = true; detail.BackColor = Theme.Bg;
            detail.AllowDrop = true;
            detail.DragEnter += (s, e) => { e.Effect = cur != null && e.Data.GetDataPresent(DataFormats.FileDrop) ? DragDropEffects.Copy : DragDropEffects.None; };
            detail.DragDrop += (s, e) => DropFiles(e.Data.GetData(DataFormats.FileDrop) as string[]);
            Controls.Add(detail);
            bNew = new TBtn("+ 새 업무", true) { Font = fBold }; bNew.Click += (s, e) => NewItem();
            bMore = new TBtn("⋯") { Font = fBold }; bMore.Click += (s, e) => moreMenu.Show(bMore, new Point(bMore.Width - moreMenu.Width, bMore.Height));
            Controls.Add(bNew); Controls.Add(bMore);
            status.ForeColor = Theme.Dim; status.Font = fSmall; status.BackColor = Theme.Bg; status.TextAlign = ContentAlignment.MiddleLeft;
            Controls.Add(status);

            BuildMenu();
            st.Changed += () => { if (IsHandleCreated) BeginInvoke(new Action(() => { var keep = cur; Fill(false); if (keep != null) Select(st.Items.FirstOrDefault(x => x.Id == keep.Id)); })); };
            Activated += (s, e) => st.ReloadIfChanged();
            Fill(true);
            PerformLayout();
        }

        protected override void OnShown(EventArgs e)
        {
            base.OnShown(e);
            QuickFind.Native.SendMessage(search.Box.Handle, 0x1501, (IntPtr)1, "찾기 — 업무 이름 · 절차 · 문구 안의 글자, 초성(ㅇㅂㄱㅇ)도 됨");
            search.Box.Focus();
        }

        protected override bool OnEscape()
        {
            if (search.Box.Text != "") { search.Box.Text = ""; return true; }
            Hide(); return true;
        }

        // ── 배치 ─────────────────────────────────────────
        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            if (list == null || detail == null || bMore == null || bNew == null || search == null || chips.Count < Views.Length || status == null) return;   // 바탕 틀 만드는 중(글꼴 정할 때)에도 불림
            int m = S(20), top = S(70), lw = Math.Max(S(270), Math.Min(S(330), ClientSize.Width / 3));
            var ms = bMore.Measure(); var ns = bNew.Measure();
            bMore.Bounds = new Rectangle(ClientSize.Width - m - ms.Width - S(8), S(18), ms.Width + S(8), ns.Height);
            bNew.Bounds = new Rectangle(bMore.Left - S(8) - ns.Width - S(14), S(18), ns.Width + S(14), ns.Height);
            search.Bounds = new Rectangle(m, top, lw, S(42));
            int x = m, y = search.Bottom + S(10);
            foreach (var c in chips) { var sz = c.Measure(); c.Bounds = new Rectangle(x, y, sz.Width, sz.Height); x += sz.Width + S(6); }
            int ly = chips[0].Bottom + S(10);
            status.Bounds = new Rectangle(m, ClientSize.Height - S(30), lw, S(24));
            list.Bounds = new Rectangle(m, ly, lw, status.Top - ly - S(4));
            detail.Bounds = new Rectangle(list.Right + S(18), top, ClientSize.Width - list.Right - S(18) - S(6), ClientSize.Height - top - S(8));
            if (cur != null) Render();
            else RenderEmpty();
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            DrawHeader(e.Graphics, "업무 길라잡이", "Ctrl + Alt + G · 가끔 하는 업무의 절차 · 서식 · 복사 문구", S(20), S(20));
            using (var p = new Pen(Theme.Line)) e.Graphics.DrawLine(p, list.Right + S(8), S(70), list.Right + S(8), ClientSize.Height - S(12));
        }

        // ── 목록 ─────────────────────────────────────────
        static bool HasJamo(string t) { foreach (char c in t) if (c >= 'ㄱ' && c <= 'ㅎ') return true; return false; }
        static bool Match(GItem it, string[] terms)
        {
            if (terms.Length == 0) return true;
            string all = it.AllText();
            foreach (var t in terms) if (QuickFind.Finder.IndexOfTerm(all, t, HasJamo(t)) < 0) return false;
            return true;
        }

        void Fill(bool selectFirst)
        {
            var terms = search.Box.Text.Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            IEnumerable<GItem> q = st.Items.Where(it => Match(it, terms));
            if (view == 1) q = q.Where(it => it.Files.Any(f => f.Form) || it.Cat == "서식 모음");
            else if (view == 2) q = q.Where(it => it.InProgress);
            else if (view == 3) q = q.Where(it => it.Pinned);
            var items = q.ToList();
            rows.Clear();
            var pinned = items.Where(i => i.Pinned).OrderBy(i => i.Title).ToList();
            if (pinned.Count > 0 && view != 3) { rows.Add("★ 고정"); rows.AddRange(pinned); }
            var cats = GuideStore.Cats.ToList();
            foreach (var c in items.Select(i => i.Cat).Distinct()) if (!cats.Contains(c)) cats.Insert(cats.Count - 1, c);
            foreach (var c in cats)
            {
                var inCat = items.Where(i => i.Cat == c && !(i.Pinned && view != 3 && pinned.Count > 0)).OrderBy(i => i.Title).ToList();
                if (inCat.Count == 0) continue;
                rows.Add(c); rows.AddRange(inCat);
            }
            list.BeginUpdate();
            list.Items.Clear();
            foreach (var r in rows) list.Items.Add(r is string ? (object)r : ((GItem)r).Title);
            list.EndUpdate();
            status.Text = items.Count + "개" + (st.Items.Count != items.Count ? " (전체 " + st.Items.Count + ")" : "") + "  ·  저장: " + ShortDir(st.Dir);
            if (st.LastError != null) { status.Text = st.LastError; status.ForeColor = Theme.Orange; } else status.ForeColor = Theme.Dim;
            if (selectFirst)
            {
                var first = rows.OfType<GItem>().FirstOrDefault();
                if (first != null && (terms.Length > 0 || cur == null || !rows.Contains(cur))) Select(first);
                else if (cur != null && rows.Contains(cur)) Select(cur);
                else { cur = null; RenderEmpty(); }
            }
        }

        static string ShortDir(string d)
        {
            string la = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            return d.StartsWith(la, StringComparison.OrdinalIgnoreCase) ? "이 PC" : d;
        }

        void Select(GItem it)
        {
            if (it == null) { cur = null; RenderEmpty(); return; }
            int i = rows.IndexOf(it);
            if (i >= 0 && list.SelectedIndex != i) list.SelectedIndex = i;
            if (cur != it) Show(it);
        }

        public void SelectTitle(string title)
        {
            var it = st.Items.FirstOrDefault(x => x.Title.Contains(title));
            if (it != null) Select(it);
        }

        public void EditCurrent() { if (cur != null) { var it = cur; BeginInvoke(new Action(() => EditItem(it))); } }

        void MoveSel(int d)
        {
            int i = list.SelectedIndex;
            for (int n = 0; n < rows.Count; n++)
            {
                i += d;
                if (i < 0 || i >= rows.Count) return;
                if (rows[i] is GItem) { list.SelectedIndex = i; return; }
            }
        }

        void DrawRow(object sender, DrawItemEventArgs e)
        {
            if (e.Index < 0 || e.Index >= rows.Count) return;
            var g = e.Graphics;
            g.TextRenderingHint = TextRenderingHint.ClearTypeGridFit;
            using (var b = new SolidBrush(Theme.Bg)) g.FillRectangle(b, e.Bounds);
            var r = rows[e.Index];
            if (r is string)
            {
                var hr = new Rectangle(e.Bounds.X + S(4), e.Bounds.Y + S(10), e.Bounds.Width - S(8), e.Bounds.Height - S(10));
                TextRenderer.DrawText(g, (string)r, fBold, hr, Theme.Cyan, TextFormatFlags.Left | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPrefix);
                return;
            }
            var it = (GItem)r;
            bool sel = (e.State & DrawItemState.Selected) != 0;
            var card = new Rectangle(e.Bounds.X, e.Bounds.Y + S(2), e.Bounds.Width - S(4), e.Bounds.Height - S(4));
            if (sel)
            {
                g.SmoothingMode = SmoothingMode.AntiAlias;
                using (var p = Theme.Round(card, S(10)))
                {
                    using (var fb = new SolidBrush(Theme.Hex("15295A"))) g.FillPath(fb, p);
                    using (var pen = new Pen(Color.FromArgb(110, Theme.Cyan))) g.DrawPath(pen, p);
                }
                g.SmoothingMode = SmoothingMode.Default;
            }
            int x = card.X + S(12), w = card.Width - S(24);
            string badge = it.InProgress ? "진행 " + it.DoneCount + "/" + it.Steps.Count : null;
            int bw = 0;
            if (badge != null)
            {
                var bs = TextRenderer.MeasureText(g, badge, fSmall, Size.Empty, TextFormatFlags.NoPadding);
                bw = bs.Width + S(14);
                var br = new Rectangle(card.Right - S(10) - bw, card.Y + S(8), bw, bs.Height + S(4));
                g.SmoothingMode = SmoothingMode.AntiAlias;
                using (var p = Theme.Round(br, S(8))) using (var fb = new SolidBrush(Color.FromArgb(60, Theme.Orange))) g.FillPath(fb, p);
                g.SmoothingMode = SmoothingMode.Default;
                TextRenderer.DrawText(g, badge, fSmall, br, Theme.Orange, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            }
            TextRenderer.DrawText(g, it.Title, fBold, new Rectangle(x, card.Y + S(8), w - bw - S(6), S(22)), Theme.Text, TextFormatFlags.Left | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
            string sub = it.Summary;
            if (it.LastDone != null) sub = "마지막 " + ShortDate(it.LastDone) + (string.IsNullOrEmpty(sub) ? "" : " · " + sub);
            TextRenderer.DrawText(g, sub, fSmall, new Rectangle(x, card.Y + S(31), w, S(20)), sel ? Theme.Muted : Theme.Dim, TextFormatFlags.Left | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
        }

        static string ShortDate(string ymd)
        {
            DateTime d;
            if (DateTime.TryParse(ymd, out d)) return (d.Year == DateTime.Today.Year ? "" : d.ToString("yy") + ". ") + d.Month + ". " + d.Day + ".";
            return ymd;
        }
        public static string Formal(DateTime d) { return d.Year + ". " + d.Month + ". " + d.Day + ".(" + "일월화수목금토"[(int)d.DayOfWeek] + ")"; }

        // ── 오른쪽: 한 업무 ───────────────────────────────
        void Show(GItem it) { cur = it; detail.AutoScrollPosition = Point.Empty; Render(); if (Trace != null) Trace("guide show " + it.Title); }

        void RenderEmpty()
        {
            detail.SuspendLayout();
            Clear();
            int w = detail.ClientSize.Width - S(24);
            AddText(st.Items.Count == 0 ? "아직 넣은 업무가 없습니다.\n오른쪽 위 [+ 새 업무] 를 눌러 첫 업무를 넣어 보세요." : "왼쪽에서 업무를 고르세요.\n\n찾는 칸에 낱말이나 초성을 넣으면 업무 이름 · 절차 · 복사 문구 안의 글까지 찾습니다.", fBody, Theme.Muted, S(8), S(40), w);
            detail.ResumeLayout();
        }

        void Clear()
        {
            var old = detail.Controls.Cast<Control>().ToList();
            detail.Controls.Clear();
            foreach (var c in old) c.Dispose();
        }

        int AddText(string text, Font f, Color c, int x, int y, int w)
        {
            if (string.IsNullOrEmpty(text)) return y;
            var sz = TextRenderer.MeasureText(text, f, new Size(w, int.MaxValue), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
            var l = new Label { Text = text, Font = f, ForeColor = c, BackColor = Theme.Bg, Location = new Point(x, y), Size = new Size(w, sz.Height + S(2)), UseMnemonic = false };
            detail.Controls.Add(l);
            return y + sz.Height + S(2);
        }

        int AddHead(string text, string right, int y, int w)
        {
            y += S(18);
            var h = new SectionHead(text, right, fBold, fSmall, k) { Location = new Point(S(4), y), Size = new Size(w, S(30)) };
            detail.Controls.Add(h);
            return y + S(36);
        }

        void Render()
        {
            if (cur == null) { RenderEmpty(); return; }
            var it = cur;
            var pos = detail.AutoScrollPosition;
            detail.SuspendLayout();
            Clear();
            int w = Math.Max(S(300), detail.ClientSize.Width - S(28)), x = S(4), y = S(2);
            // 제목 · 분류 · 요약
            y = AddText(it.Title, fTitle, Theme.Text, x, y, w);
            string meta = it.Cat + (it.LastDone != null ? "  ·  마지막 처리 " + ShortDate(it.LastDone) : "") + (string.IsNullOrEmpty(it.Updated) ? "" : "  ·  고친 날 " + ShortDate(it.Updated.Split(' ')[0]));
            y = AddText(meta, fSmall, Theme.Dim, x, y + S(2), w);
            if (!string.IsNullOrEmpty(it.Summary)) y = AddText(it.Summary, fBody, Theme.Muted, x, y + S(6), w);
            // 단추 줄
            y += S(12);
            int bx = x;
            Func<string, bool, EventHandler, TBtn> Btn = (t, p, h) =>
            {
                var b = new TBtn(t, p) { Font = fBody }; var sz = b.Measure();
                if (bx + sz.Width + S(14) > x + w) { bx = x; y += sz.Height + S(8); }
                b.Bounds = new Rectangle(bx, y, sz.Width + S(14), sz.Height); b.Click += h; detail.Controls.Add(b); bx = b.Right + S(8); return b;
            };
            Btn("고치기", true, (s, e) => EditItem(it));
            Btn("처리 기록 남기기", false, (s, e) => AddLog(it));
            if (it.Due != null && it.Due.N != 0) Btn("기한 → 업무 달력", false, (s, e) => DueToCalendar(it));
            Btn(it.Pinned ? "★ 고정 풀기" : "☆ 고정", false, (s, e) => { it.Pinned = !it.Pinned; st.Touch(it); });
            y += new TBtn("x").Measure().Height;

            // 절차
            if (it.Steps.Count > 0)
            {
                y = AddHead("절차", it.DoneCount > 0 ? "체크 지우기" : null, y, w);
                var head = detail.Controls[detail.Controls.Count - 1] as SectionHead;
                if (head != null) head.RightClick += () => { foreach (var s in it.Steps) s.Done = false; st.Touch(it); };
                for (int i = 0; i < it.Steps.Count; i++)
                {
                    var stp = it.Steps[i];
                    var row = new StepRow(i + 1, stp.Text, stp.Done, fBody, k) { Location = new Point(x, y), Width = w };
                    row.Height = row.Measure(w);
                    row.Toggled += () => { stp.Done = !stp.Done; st.Touch(it); };
                    detail.Controls.Add(row);
                    y += row.Height + S(4);
                }
            }
            // 복사 문구
            if (it.Blocks.Count > 0)
            {
                y = AddHead("복사해서 쓰기", "누르면 복사 · {오늘} 은 오늘 날짜로", y, w);
                foreach (var b in it.Blocks)
                {
                    var card = new BlockCard(b.Title, b.Text, fBold, fBody, fSmall, k) { Location = new Point(x, y), Width = w };
                    card.Height = card.Measure(w);
                    var blk = b;
                    card.Copy += () => CopyText(blk);
                    detail.Controls.Add(card);
                    y += card.Height + S(8);
                }
            }
            // 서식 · 참고 파일
            y = AddHead("서식 · 참고 파일", "파일을 이 창에 끌어다 놓으면 들어갑니다", y, w);
            if (it.Files.Count == 0) y = AddText("아직 없음 — 서식(hwpx 등)이나 매뉴얼 파일을 끌어다 놓으세요.", fSmall, Theme.Dim, x + S(4), y, w);
            foreach (var f in it.Files)
            {
                var fl = f;
                string full = st.Resolve(f);
                bool link = GuideStore.IsLink(f.Path);
                bool exists = link || (full != null && File.Exists(full));
                var row = new FileRow(f.Title, link ? "링크" : Path.GetExtension(f.Path ?? "").TrimStart('.').ToUpperInvariant(), f.Form ? "서식 — [새로 만들기]는 원본을 두고 복사본을 엽니다" : link ? f.Path : (exists ? "참고 파일" : "파일이 없습니다: " + f.Path), exists, fBold, fSmall, k) { Location = new Point(x, y), Width = w, Height = S(58) };
                if (f.Form) row.AddButton("새로 만들기", true, () => MakeNew(fl));
                row.AddButton(f.Form ? "원본 보기" : "열기", !f.Form, () => OpenFile(fl));
                if (!link) row.AddButton("폴더", false, () => ShowInFolder(fl));
                detail.Controls.Add(row);
                y += row.Height + S(6);
            }
            // 근거 · 메모 · 기록
            if (!string.IsNullOrEmpty(it.Source)) { y = AddHead("근거 · 기준일", null, y, w); y = AddCard(it.Source, x, y, w); }
            if (it.Due != null && it.Due.N != 0)
            {
                y = AddHead("기한", null, y, w);
                y = AddText("「" + it.Due.Label + "」부터 " + Math.Abs(it.Due.N) + (it.Due.Unit == "work" ? "근무일" : "일") + (it.Due.N < 0 ? " 전" : " 안") + " — [기한 → 업무 달력] 으로 날짜를 계산해 달력에 넣습니다.", fBody, Theme.Muted, x + S(4), y, w);
            }
            if (!string.IsNullOrEmpty(it.Notes)) { y = AddHead("내 메모", null, y, w); y = AddCard(it.Notes, x, y, w); }
            y = AddHead("처리 기록", it.Log.Count > 0 ? it.Log.Count + "건" : null, y, w);
            if (it.Log.Count == 0) y = AddText("아직 없음 — 이 업무를 마치면 [처리 기록 남기기] 로 날짜 · 문서번호 · 특이사항을 남겨 두세요. 다음에 할 때 그대로 참고됩니다.", fSmall, Theme.Dim, x + S(4), y, w);
            foreach (var l in it.Log.OrderByDescending(l => l.Date))
            {
                DateTime d; string ds = DateTime.TryParse(l.Date, out d) ? Formal(d) : l.Date;
                var lr = new LogRow(ds, l.Text, fBold, fBody, k) { Location = new Point(x, y), Width = w };
                lr.Height = lr.Measure(w);
                var ll = l;
                lr.Remove += () => { if (MessageBox.Show(this, "이 기록을 지울까요?\n\n" + ds + "  " + ll.Text, "처리 기록", MessageBoxButtons.YesNo, MessageBoxIcon.Question, MessageBoxDefaultButton.Button2) == DialogResult.Yes) { it.Log.Remove(ll); st.Touch(it); } };
                detail.Controls.Add(lr);
                y += lr.Height + S(4);
            }
            detail.Controls.Add(new Label { Location = new Point(0, y + S(30)), Size = new Size(1, 1), BackColor = Theme.Bg });
            detail.ResumeLayout();
            try { detail.AutoScrollPosition = new Point(-pos.X, -pos.Y); } catch { }
        }

        int AddCard(string text, int x, int y, int w)
        {
            var c = new TextCard(text, fBody, k) { Location = new Point(x, y), Width = w };
            c.Height = c.Measure(w);
            detail.Controls.Add(c);
            return y + c.Height;
        }

        // ── 동작 ─────────────────────────────────────────
        public static string Expand(string t)
        {
            var d = DateTime.Today;
            return (t ?? "").Replace("{오늘}", d.Year + ". " + d.Month + ". " + d.Day + ".").Replace("{올해}", d.Year.ToString());
        }

        void CopyText(GBlock b)
        {
            try { Clipboard.SetText(Expand(b.Text)); Note("「" + b.Title + "」 복사했습니다 — 붙여 넣을 곳에서 Ctrl + V"); if (Trace != null) Trace("guide copy " + b.Title); }
            catch (Exception ex) { MessageBox.Show(this, "복사하지 못했습니다.\n" + ex.Message, Text); }
        }

        void Note(string s) { status.Text = s; status.ForeColor = Theme.Cyan; var t = new Timer { Interval = 4000 }; t.Tick += (a, b) => { t.Stop(); t.Dispose(); Fill(false); }; t.Start(); }

        string WorkDir
        {
            get { string d = host.Cfg.Get("guideWork", ""); return string.IsNullOrEmpty(d) || !Directory.Exists(d) ? Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory) : d; }
        }

        void MakeNew(GFile f)
        {
            try
            {
                string p = st.MakeFromForm(f, WorkDir);
                if (Trace != null) Trace("guide make " + p);
                if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") != "1") Process.Start(new ProcessStartInfo(p) { UseShellExecute = true });
                Note("새 문서를 만들었습니다: " + Path.GetFileName(p) + " (" + (WorkDir == Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory) ? "바탕화면" : WorkDir) + ")");
            }
            catch (Exception ex) { MessageBox.Show(this, "새 문서를 만들지 못했습니다.\n\n" + ex.Message, Text); }
        }

        void OpenFile(GFile f)
        {
            string p = st.Resolve(f);
            try
            {
                if (p == null || (!GuideStore.IsLink(p) && !File.Exists(p) && !Directory.Exists(p))) { MessageBox.Show(this, "파일이 없습니다. 옮겨졌거나 지워졌을 수 있습니다.\n\n" + p, Text); return; }
                if (f.Form && MessageBox.Show(this, "서식 원본을 엽니다. 원본을 고쳐 저장하면 다음에도 고친 내용으로 나옵니다.\n새 문서를 쓰려면 [새로 만들기]를 쓰세요.\n\n원본을 열까요?", Text, MessageBoxButtons.YesNo, MessageBoxIcon.Information) != DialogResult.Yes) return;
                if (Trace != null) Trace("guide open " + p);
                if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") != "1") Process.Start(new ProcessStartInfo(p) { UseShellExecute = true });
            }
            catch (Exception ex) { MessageBox.Show(this, "열지 못했습니다.\n" + p + "\n\n" + ex.Message, Text); }
        }

        void ShowInFolder(GFile f)
        {
            string p = st.Resolve(f);
            try { if (File.Exists(p)) Process.Start("explorer.exe", "/select,\"" + p + "\""); else Process.Start("explorer.exe", "\"" + st.FilesDir + "\""); } catch { }
        }

        void DropFiles(string[] files)
        {
            if (cur == null || files == null || files.Length == 0) return;
            var r = MessageBox.Show(this, files.Length + "개 파일을 「" + cur.Title + "」에 넣습니다.\n\n[예] 서식으로 — 새로 만들기로 복사본을 엶\n[아니요] 참고 파일로 — 매뉴얼 · 지침 · 예시 문서", "파일 넣기", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
            if (r == DialogResult.Cancel) return;
            foreach (var f in files)
            {
                if (!File.Exists(f)) continue;
                try { cur.Files.Add(new GFile { Title = Path.GetFileNameWithoutExtension(f), Path = st.AddFile(f), Form = r == DialogResult.Yes }); }
                catch (Exception ex) { MessageBox.Show(this, "넣지 못했습니다: " + f + "\n" + ex.Message, Text); }
            }
            st.Touch(cur);
        }

        void AddLog(GItem it)
        {
            using (var f = new LogDialog(it.Title, k))
            {
                if (f.ShowDialog(this) != DialogResult.OK) return;
                it.Log.Add(new GLog { Date = f.Date.ToString("yyyy-MM-dd"), Text = f.Memo });
                if (it.Steps.Any(s => s.Done) && MessageBox.Show(this, "기록을 남겼습니다. 다음에 다시 쓰도록 절차 체크를 지울까요?", Text, MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes)
                    foreach (var s in it.Steps) s.Done = false;
                st.Touch(it);
            }
        }

        public static DateTime CalcDue(GDue due, DateTime from)
        {
            if (due.Unit == "work") return TP.Holidays.AddWork(from, due.N, null);
            var d = from.Date.AddDays(due.N);
            return due.N > 0 ? TP.Holidays.NextWork(d) : d;      // 「○일 이내」의 끝날이 쉬는 날이면 다음 근무일(민법 제161조)
        }

        void DueToCalendar(GItem it)
        {
            var due = it.Due;
            using (var f = new DateDialog("기한 계산", "「" + due.Label + "」을 고르세요", k))
            {
                if (f.ShowDialog(this) != DialogResult.OK) return;
                var d = CalcDue(due, f.Date);
                string title = string.IsNullOrWhiteSpace(due.Title) ? it.Title + " 기한" : due.Title;
                if (MessageBox.Show(this, due.Label + " " + Formal(f.Date) + "부터 " + Math.Abs(due.N) + (due.Unit == "work" ? "근무일" : "일") + (due.N < 0 ? " 전" : "") + "\n\n→ " + Formal(d) + "  「" + title + "」\n\n업무 달력에 넣을까요?", "기한 → 업무 달력", MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
                var ev = new TP.Ev { Title = title, AllDay = true, Start = d, End = d.AddDays(1), Color = TP.Cat.GColor[TP.Cat.DEADLINE] };
                host.Plan.Store.Save(ev, null, err => { if (err != null) MessageBox.Show("업무 달력에 넣지 못했습니다.\n\n" + err, Text); else Note("업무 달력에 넣었습니다: " + Formal(d) + " " + title); });
            }
        }

        void NewItem()
        {
            var it = new GItem { Cat = cur != null ? cur.Cat : "기타" };
            using (var f = new GuideEdit(it, st, k, true))
            {
                if (f.ShowDialog(this) != DialogResult.OK) return;
                st.Items.Add(it); st.Touch(it);
                search.Box.Text = ""; view = 0; foreach (var c in chips) { c.On = c == chips[0]; c.Invalidate(); }
                Fill(false); Select(it);
            }
        }

        void EditItem(GItem it)
        {
            using (var f = new GuideEdit(it, st, k, false))
            {
                var r = f.ShowDialog(this);
                if (r == DialogResult.Abort) { st.Remove(it); cur = null; Fill(true); return; }
                if (r == DialogResult.OK) st.Touch(it);
            }
        }

        // ── ⋯ 메뉴 ───────────────────────────────────────
        void BuildMenu()
        {
            moreMenu.Font = fBody;
            moreMenu.Items.Add("서식으로 새 문서를 만들 곳…", null, (s, e) =>
            {
                using (var d = new FolderBrowserDialog { Description = "[새로 만들기] 로 만든 문서를 둘 폴더를 고르세요. (지금: " + WorkDir + ")", SelectedPath = WorkDir })
                    if (d.ShowDialog(this) == DialogResult.OK) { host.Cfg.Set("guideWork", d.SelectedPath); Note("새 문서는 이제 여기에 만듭니다: " + d.SelectedPath); }
            });
            moreMenu.Items.Add(new ToolStripSeparator());
            moreMenu.Items.Add("노트북 · 업무 PC 같이 쓰기 (저장 위치 바꾸기)…", null, (s, e) => ChangeDir());
            moreMenu.Items.Add("저장 폴더 열기", null, (s, e) => { try { Process.Start("explorer.exe", "\"" + st.Dir + "\""); } catch { } });
            moreMenu.Items.Add("파일로 내보내기 (백업 · 다른 PC 로 옮기기)…", null, (s, e) =>
            {
                using (var d = new SaveFileDialog { Filter = "길라잡이 묶음 (*.zip)|*.zip", FileName = "업무 길라잡이 " + DateTime.Today.ToString("yyMMdd") + ".zip" })
                    if (d.ShowDialog(this) == DialogResult.OK) { try { st.Export(d.FileName); Note("내보냈습니다: " + d.FileName); } catch (Exception ex) { MessageBox.Show(this, ex.Message, Text); } }
            });
            moreMenu.Items.Add("파일에서 가져오기…", null, (s, e) =>
            {
                using (var d = new OpenFileDialog { Filter = "길라잡이 묶음 (*.zip)|*.zip" })
                    if (d.ShowDialog(this) == DialogResult.OK) { try { int n = st.Import(d.FileName); Fill(true); Note("가져왔습니다: 업무 " + n + "개 더하거나 새로 바꿈"); } catch (Exception ex) { MessageBox.Show(this, ex.Message, Text); } }
            });
            moreMenu.Items.Add(new ToolStripSeparator());
            moreMenu.Items.Add("쓰는 법", null, (s, e) => MessageBox.Show(this,
                "· 업무 하나 = 절차(체크) + 복사 문구 + 서식 · 참고 파일 + 근거 + 메모 + 처리 기록\n" +
                "· [+ 새 업무] 로 만들고 [고치기] 로 채웁니다. 처음엔 제목과 절차만 적어도 충분합니다.\n" +
                "· 서식: 파일을 창에 끌어다 놓고 [예]. [새로 만들기]를 누르면 원본은 두고 바탕화면에 「날짜_제목」 복사본을 만들어 엽니다.\n" +
                "· 복사 문구: 카드를 누르면 복사됩니다. {오늘} 은 오늘 날짜로 바뀝니다.\n" +
                "· 업무를 마치면 [처리 기록 남기기] — 날짜 · 문서번호 · 특이사항. 다음 해에 그대로 참고됩니다.\n" +
                "· 기한이 있는 업무는 [기한 → 업무 달력] 으로 마감일을 계산해 달력에 넣습니다(주말 · 공휴일 반영).\n" +
                "· 노트북과 업무 PC 에서 같은 자료를 보려면 ⋯ → [노트북 · 업무 PC 같이 쓰기] 에서 구글 드라이브(PC용) · OneDrive 폴더를 고르세요.\n\n" +
                "자료는 이 PC(또는 고른 폴더)에만 저장되고 인터넷으로 보내지 않습니다.\n법령 · 규정은 바뀔 수 있으니 [근거 · 기준일] 을 보고 최신 원문을 한 번 더 확인하세요.", "업무 길라잡이 — 쓰는 법"));
            Theme.DarkMenu(moreMenu);
        }

        void ChangeDir()
        {
            MessageBox.Show(this, "노트북과 업무 PC 가 같은 자료를 보게 하려면, 두 PC 모두에 있는 동기화 폴더를 고르세요.\n\n예) 구글 드라이브(PC용)의 「내 드라이브」 안 새 폴더, 또는 OneDrive 안 새 폴더\n\n· 고른 폴더에 자료가 없으면 지금 자료를 그곳으로 옮겨 씁니다.\n· 이미 자료가 있으면(다른 PC 에서 먼저 옮긴 경우) 그 자료를 씁니다.\n· 업무망 PC 에서 그 폴더를 쓸 수 없으면 ⋯ → [파일로 내보내기 / 가져오기] 로 옮기세요.", "같이 쓰기");
            using (var d = new FolderBrowserDialog { Description = "길라잡이 자료를 둘 폴더(동기화 폴더 권장)", SelectedPath = st.Dir })
            {
                if (d.ShowDialog(this) != DialogResult.OK) return;
                string to = d.SelectedPath;
                if (string.Equals(Path.GetFullPath(to).TrimEnd('\\'), Path.GetFullPath(st.Dir).TrimEnd('\\'), StringComparison.OrdinalIgnoreCase)) return;
                try
                {
                    bool has = File.Exists(Path.Combine(to, "guide.json"));
                    if (!has)
                    {
                        st.Save();
                        Directory.CreateDirectory(Path.Combine(to, "files"));
                        File.Copy(Path.Combine(st.Dir, "guide.json"), Path.Combine(to, "guide.json"));
                        foreach (var f in Directory.GetFiles(st.FilesDir)) { string dst = Path.Combine(to, "files", Path.GetFileName(f)); if (!File.Exists(dst)) File.Copy(f, dst); }
                    }
                    host.Cfg.Set("guideDir", to);
                    st.Open(to); cur = null; Fill(true);
                    MessageBox.Show(this, (has ? "그 폴더에 있던 자료를 씁니다." : "지금 자료를 그 폴더로 옮겼습니다.") + "\n\n다른 PC 에서도 ⋯ → [노트북 · 업무 PC 같이 쓰기] 에서 같은 폴더를 고르세요.\n(예전 자리의 자료는 지우지 않고 그대로 둡니다)", "같이 쓰기");
                }
                catch (Exception ex) { MessageBox.Show(this, "옮기지 못했습니다.\n\n" + ex.Message, "같이 쓰기"); }
            }
        }
    }

    // ── 오른쪽에 쌓는 작은 부품들 ───────────────────────────
    class SectionHead : Control
    {
        readonly string right; readonly Font f, fs; readonly float k;
        public event Action RightClick;
        Rectangle rr;
        public SectionHead(string text, string right, Font f, Font fs, float k)
        {
            Text = text; this.right = right; this.f = f; this.fs = fs; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg;
        }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            TextRenderer.DrawText(g, Text, f, new Point(0, 0), Theme.Cyan, TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix);
            int y = Height - 4;
            using (var p = new Pen(Theme.Line)) g.DrawLine(p, 0, y, Width, y);
            if (!string.IsNullOrEmpty(right))
            {
                var sz = TextRenderer.MeasureText(g, right, fs, Size.Empty, TextFormatFlags.NoPadding);
                rr = new Rectangle(Width - sz.Width - 2, 2, sz.Width, sz.Height);
                TextRenderer.DrawText(g, right, fs, rr.Location, RightClick != null ? Theme.Muted : Theme.Dim, TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix);
            }
        }
        protected override void OnMouseMove(MouseEventArgs e) { Cursor = RightClick != null && rr.Contains(e.Location) ? Cursors.Hand : Cursors.Default; base.OnMouseMove(e); }
        protected override void OnMouseClick(MouseEventArgs e) { if (RightClick != null && rr.Contains(e.Location)) RightClick(); base.OnMouseClick(e); }
    }

    class StepRow : Control
    {
        readonly int no; readonly bool done; readonly Font f; readonly float k; bool hot;
        public event Action Toggled;
        public StepRow(int no, string text, bool done, Font f, float k)
        {
            this.no = no; Text = text; this.done = done; this.f = f; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg; Cursor = Cursors.Hand;
        }
        int S(float v) { return (int)Math.Round(v * k); }
        public int Measure(int w) { return Math.Max(S(34), TextRenderer.MeasureText(Text, f, new Size(w - S(56), int.MaxValue), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix).Height + S(14)); }
        protected override void OnMouseEnter(EventArgs e) { hot = true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hot = false; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnMouseClick(MouseEventArgs e) { if (e.Button == MouseButtons.Left && Toggled != null) Toggled(); base.OnMouseClick(e); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            if (hot) using (var p = Theme.Round(new RectangleF(0, 0, Width - 1, Height - 1), S(8))) using (var b = new SolidBrush(Theme.Hex("0E1C40"))) g.FillPath(b, p);
            var c = new RectangleF(S(10), S(7), S(22), S(22));
            if (done)
            {
                using (var b = new SolidBrush(Theme.Cyan)) g.FillEllipse(b, c);
                using (var p = new Pen(Theme.Bg, 2.2f * k) { StartCap = LineCap.Round, EndCap = LineCap.Round, LineJoin = LineJoin.Round })
                    g.DrawLines(p, new[] { new PointF(c.X + c.Width * 0.27f, c.Y + c.Height * 0.52f), new PointF(c.X + c.Width * 0.44f, c.Y + c.Height * 0.68f), new PointF(c.X + c.Width * 0.74f, c.Y + c.Height * 0.34f) });
            }
            else
            {
                using (var p = new Pen(Theme.Muted, 1.5f * k)) g.DrawEllipse(p, c);
                TextRenderer.DrawText(g, no.ToString(), new Font("Segoe UI", 8f, FontStyle.Bold), Rectangle.Round(c), Theme.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            }
            g.SmoothingMode = SmoothingMode.Default;
            TextRenderer.DrawText(g, Text, f, new Rectangle(S(44), S(8), Width - S(56), Height - S(8)), done ? Theme.Dim : Theme.Text, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
        }
    }

    class BlockCard : Control
    {
        readonly string title; readonly Font fb, f, fs; readonly float k; bool hot;
        public event Action Copy;
        const int MaxLines = 9;
        public BlockCard(string title, string text, Font fb, Font f, Font fs, float k)
        {
            this.title = title; Text = text ?? ""; this.fb = fb; this.f = f; this.fs = fs; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg; Cursor = Cursors.Hand;
        }
        int S(float v) { return (int)Math.Round(v * k); }
        string Shown { get { var lines = GuideForm.Expand(Text).Replace("\r", "").Split('\n'); return lines.Length > MaxLines ? string.Join("\n", lines.Take(MaxLines)) + "\n… (" + (lines.Length - MaxLines) + "줄 더 — 복사하면 모두 들어감)" : string.Join("\n", lines); } }
        public int Measure(int w) { return S(46) + TextRenderer.MeasureText(Shown, f, new Size(w - S(36), int.MaxValue), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix).Height + S(14); }
        protected override void OnMouseEnter(EventArgs e) { hot = true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hot = false; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnMouseClick(MouseEventArgs e) { if (e.Button == MouseButtons.Left && Copy != null) Copy(); base.OnMouseClick(e); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var p = Theme.Round(new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f), S(12)))
            {
                using (var b = new SolidBrush(hot ? Theme.Hex("15295A") : Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(hot ? Color.FromArgb(140, Theme.Cyan) : Theme.Line)) g.DrawPath(pen, p);
            }
            var pill = new Rectangle(Width - S(84), S(10), S(70), S(26));
            using (var p = Theme.Round(pill, S(13))) using (var b = new SolidBrush(hot ? Theme.Cyan : Theme.Hex("1B3366"))) g.FillPath(b, p);
            g.SmoothingMode = SmoothingMode.Default;
            TextRenderer.DrawText(g, "복사", fs, pill, hot ? Theme.Bg : Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, title, fb, new Rectangle(S(16), S(12), Width - S(110), S(24)), Theme.Text, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
            TextRenderer.DrawText(g, Shown, f, new Rectangle(S(18), S(44), Width - S(36), Height - S(50)), Theme.Muted, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
        }
    }

    class FileRow : Control
    {
        readonly string title, tag, sub; readonly bool ok; readonly Font fb, fs; readonly float k;
        readonly List<TBtn> btns = new List<TBtn>();
        public FileRow(string title, string tag, string sub, bool ok, Font fb, Font fs, float k)
        {
            this.title = title; this.tag = string.IsNullOrEmpty(tag) ? "파일" : tag; this.sub = sub; this.ok = ok; this.fb = fb; this.fs = fs; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg;
        }
        int S(float v) { return (int)Math.Round(v * k); }
        public void AddButton(string text, bool primary, Action a)
        {
            var b = new TBtn(text, primary) { Font = fs }; b.Click += (s, e) => a();
            btns.Add(b); Controls.Add(b); PerformLayout();
        }
        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            int x = Width - S(12);
            for (int i = btns.Count - 1; i >= 0; i--)
            {
                var sz = btns[i].Measure();
                btns[i].Bounds = new Rectangle(x - sz.Width - S(10), (Height - sz.Height) / 2, sz.Width + S(10), sz.Height);
                x = btns[i].Left - S(6);
            }
        }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var p = Theme.Round(new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f), S(12)))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
            Color c = tag == "HWPX" || tag == "HWP" ? Theme.Hex("2F80ED") : tag == "PDF" ? Theme.Hex("E5484D") : tag.StartsWith("XLS") || tag == "CSV" ? Theme.Hex("2DA44E") : tag.StartsWith("PPT") ? Theme.Hex("F2994A") : tag.StartsWith("DOC") ? Theme.Hex("4C6EF5") : tag == "링크" ? Theme.Hex("17A2B8") : Theme.Hex("6B7A99");
            var br = new Rectangle(S(12), (Height - S(36)) / 2, S(36), S(36));
            using (var p = Theme.Round(br, S(9))) using (var b = new SolidBrush(ok ? c : Theme.Mix(c, Theme.Bg, 0.6f))) g.FillPath(b, p);
            g.SmoothingMode = SmoothingMode.Default;
            string t = tag.Length > 4 ? tag.Substring(0, 4) : tag;
            TextRenderer.DrawText(g, t, new Font("Segoe UI", tag == "링크" ? 8f : 7.5f, FontStyle.Bold), br, Color.White, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            int tx = br.Right + S(12), tw = (btns.Count > 0 ? btns[0].Left : Width) - tx - S(10);
            TextRenderer.DrawText(g, title, fb, new Rectangle(tx, S(9), tw, S(22)), ok ? Theme.Text : Theme.Dim, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
            TextRenderer.DrawText(g, sub, fs, new Rectangle(tx, S(32), tw, S(20)), ok ? Theme.Dim : Theme.Orange, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine);
        }
    }

    class TextCard : Control
    {
        readonly Font f; readonly float k;
        public TextCard(string text, Font f, float k)
        {
            Text = text; this.f = f; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg;
        }
        int S(float v) { return (int)Math.Round(v * k); }
        public int Measure(int w) { return TextRenderer.MeasureText(Text, f, new Size(w - S(32), int.MaxValue), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix).Height + S(24); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var p = Theme.Round(new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f), S(12))) using (var b = new SolidBrush(Theme.Hex("0E1C40"))) g.FillPath(b, p);
            g.SmoothingMode = SmoothingMode.Default;
            TextRenderer.DrawText(g, Text, f, new Rectangle(S(16), S(12), Width - S(32), Height - S(16)), Theme.Muted, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
        }
    }

    class LogRow : Control
    {
        readonly string date; readonly Font fb, f; readonly float k; bool hot;
        public event Action Remove;
        public LogRow(string date, string text, Font fb, Font f, float k)
        {
            this.date = date; Text = text ?? ""; this.fb = fb; this.f = f; this.k = k;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg;
        }
        int S(float v) { return (int)Math.Round(v * k); }
        public int Measure(int w) { return Math.Max(S(32), TextRenderer.MeasureText(Text, f, new Size(w - S(190), int.MaxValue), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix).Height + S(12)); }
        Rectangle Del { get { return new Rectangle(Width - S(30), S(6), S(22), S(22)); } }
        protected override void OnMouseEnter(EventArgs e) { hot = true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hot = false; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnMouseMove(MouseEventArgs e) { Cursor = Del.Contains(e.Location) ? Cursors.Hand : Cursors.Default; base.OnMouseMove(e); }
        protected override void OnMouseClick(MouseEventArgs e) { if (Del.Contains(e.Location) && Remove != null) Remove(); base.OnMouseClick(e); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics; g.Clear(Theme.Bg);
            using (var b = new SolidBrush(Theme.Orange)) g.FillEllipse(b, S(8), S(12), S(8), S(8));
            TextRenderer.DrawText(g, date, fb, new Point(S(24), S(6)), Theme.Text, TextFormatFlags.NoPadding);
            TextRenderer.DrawText(g, Text, f, new Rectangle(S(160), S(6), Width - S(196), Height - S(6)), Theme.Muted, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
            if (hot) TextRenderer.DrawText(g, "✕", f, Del, Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
        }
    }
}
