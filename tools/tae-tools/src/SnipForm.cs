// 문구 모음 창: 찾기 → Enter 로 쓰던 창에 붙이기
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Theme = QuickFind.Theme;

namespace TaeTools
{
    class SnipForm : ToolForm
    {
        readonly SnipStore store;
        readonly QuickFind.SearchBox search;
        readonly List<QuickFind.Chip> chips = new List<QuickFind.Chip>();
        readonly ListBox list = new ListBox();
        readonly RichTextBox preview = new RichTextBox();
        readonly TBtn bPaste, bCopy, bEdit, bNew, bMore;
        readonly Label status = new Label();
        readonly ContextMenuStrip more = new ContextMenuStrip();
        readonly ContextMenuStrip itemMenu = new ContextMenuStrip();
        List<Snip> shown = new List<Snip>();
        string cat;              // null = 전체
        int hoverIdx = -1;
        readonly Font fItem, fItemB, fTag;
        public static string HotkeyText = "Ctrl + Alt + M";

        public SnipForm(SnipStore store) : base("문구 모음", 880, 560)
        {
            this.store = store;
            fItem = new Font("Malgun Gothic", 9f); fItemB = new Font("Malgun Gothic", 10.5f, FontStyle.Bold); fTag = new Font("Malgun Gothic", 8.5f);
            search = new QuickFind.SearchBox(k) { Hint = "Enter 붙이기" };
            search.Box.Font = new Font("Malgun Gothic", 12f);
            Controls.Add(search);
            AddChip(null, "전체");
            foreach (var c in SnipStore.Cats) AddChip(c, c);
            list.DrawMode = DrawMode.OwnerDrawFixed;
            list.ItemHeight = S(54);
            list.BorderStyle = BorderStyle.None;
            list.BackColor = Theme.Bg; list.ForeColor = Theme.Text;
            list.IntegralHeight = false;
            list.DrawItem += DrawItem;
            list.MouseMove += (s, e) => { int i = list.IndexFromPoint(e.Location); if (i != hoverIdx) { int o = hoverIdx; hoverIdx = i; Inv(o); Inv(i); } };
            list.MouseLeave += (s, e) => { int o = hoverIdx; hoverIdx = -1; Inv(o); };
            list.SelectedIndexChanged += (s, e) => ShowPreview();
            list.DoubleClick += (s, e) => Use(false);
            list.MouseDown += (s, e) => { if (e.Button == MouseButtons.Right) { int i = list.IndexFromPoint(e.Location); if (i >= 0) { list.SelectedIndex = i; itemMenu.Show(list, e.Location); } } };
            Controls.Add(list);
            preview.ReadOnly = true; preview.BorderStyle = BorderStyle.None; preview.BackColor = Theme.Surface; preview.ForeColor = Theme.Text;
            preview.Font = new Font("Malgun Gothic", 10.5f); preview.DetectUrls = false; preview.TabStop = false; preview.ScrollBars = RichTextBoxScrollBars.Vertical;
            Controls.Add(preview);
            bPaste = new TBtn("붙이기  Enter", true); bCopy = new TBtn("복사만  Ctrl+Enter"); bEdit = new TBtn("고치기"); bNew = new TBtn("+ 새 문구"); bMore = new TBtn("⋯");
            foreach (var b in new[] { bPaste, bCopy, bEdit, bNew, bMore }) Controls.Add(b);
            bPaste.Click += (s, e) => Use(false);
            bCopy.Click += (s, e) => Use(true);
            bEdit.Click += (s, e) => EditSel();
            bNew.Click += (s, e) => NewSnip();
            bMore.Click += (s, e) => more.Show(bMore, new Point(0, bMore.Height));
            status.ForeColor = Theme.Dim; status.BackColor = Theme.Bg; status.Font = fSmall; status.AutoEllipsis = true;
            Controls.Add(status);
            BuildMenus();
            search.Box.TextChanged += (s, e) => Fill(true);
            search.Box.KeyDown += SearchKey;
            Activated += (s, e) => { UpdateStatus(); search.Box.Focus(); };
            Resize += (s, e) => DoLayout();
            Fill(true);
            DoLayout();
        }

        void Inv(int i) { if (i >= 0 && i < list.Items.Count) list.Invalidate(list.GetItemRectangle(i)); }

        void AddChip(string c, string text)
        {
            var ch = new QuickFind.Chip(text) { Font = fSmall, On = c == null, Tag = c };
            ch.Click += (s, e) => { cat = (string)((Control)s).Tag; foreach (var x in chips) { x.On = x == s; x.Invalidate(); } Fill(true); search.Box.Focus(); };
            chips.Add(ch); Controls.Add(ch);
        }

        void BuildMenus()
        {
            more.Font = fBody;
            more.Items.Add("복사해 둔 글로 새 문구 만들기", null, (s, e) => NewSnip());
            more.Items.Add(new ToolStripSeparator());
            more.Items.Add("문구 내보내기(다른 PC 로 옮길 파일)…", null, (s, e) => Export());
            more.Items.Add("문구 가져오기(파일에서 더하기)…", null, (s, e) => Import());
            more.Items.Add(new ToolStripSeparator());
            more.Items.Add("기본 문구 다시 넣기(지운 것만)", null, (s, e) =>
            {
                int n = 0;
                foreach (var d in SnipStore.Defaults()) if (!store.Items.Any(x => x.Title == d.Title)) { store.Items.Add(d); n++; }
                store.Save(); Fill(false); Status(n > 0 ? "기본 문구 " + n + "개를 다시 넣었습니다." : "기본 문구가 모두 있습니다.");
            });
            more.Items.Add("쓰는 법", null, (s, e) => MessageBox.Show(this,
                "· 찾기: 제목 · 내용 · 초성(ㄱㅂ)으로 찾습니다. 띄어 쓰면 낱말이 모두 든 문구만.\n" +
                "· Enter: 쓰던 창(한글 · 카톡 · 메일)에 바로 붙입니다.\n" +
                "· Ctrl + Enter: 복사만 합니다(붙일 곳에서 Ctrl + V).\n" +
                "· {담당자} 처럼 중괄호로 쓴 칸은 붙일 때 물어봅니다. 넣은 값은 다음에도 기억합니다.\n" +
                "· {오늘} {날짜} {내일} {시각} {연도} 는 자동으로 바뀝니다.\n" +
                "· {기한} {일시} 같은 날짜 칸에는 「12/31」 「7근무일」 「+3」 처럼 써도 공문 날짜로 바꿉니다.\n" +
                "· Ctrl + N 새 문구 · Ctrl + E 고치기 · Ctrl + P 맨 위 고정 · Delete 지우기\n\n" +
                "문구는 이 PC 에만 저장됩니다: " + Path.Combine(Host.DataDir, "snippets.json"), "문구 모음 쓰는 법"));
            Theme.DarkMenu(more);
            itemMenu.Font = fBody;
            itemMenu.Items.Add("붙이기", null, (s, e) => Use(false));
            itemMenu.Items.Add("복사만", null, (s, e) => Use(true));
            itemMenu.Items.Add("고치기", null, (s, e) => EditSel());
            itemMenu.Items.Add("맨 위 고정 / 풀기", null, (s, e) => TogglePin());
            itemMenu.Items.Add("복제", null, (s, e) => { var c = Sel; if (c == null) return; var n = new Snip { Id = Guid.NewGuid().ToString("N"), Cat = c.Cat, Title = c.Title + " (복사)", Text = c.Text }; store.Items.Add(n); store.Save(); Fill(false); Select(n); });
            itemMenu.Items.Add(new ToolStripSeparator());
            itemMenu.Items.Add("지우기", null, (s, e) => DeleteSel());
            Theme.DarkMenu(itemMenu);
        }

        void DoLayout()
        {
            int m = S(20), y = S(58);
            int w = ClientSize.Width - m * 2;
            search.Bounds = new Rectangle(m, y, w, S(46));
            y += S(56);
            int x = m;
            foreach (var ch in chips) { var sz = ch.Measure(); ch.Bounds = new Rectangle(x, y, sz.Width, sz.Height); x += sz.Width + S(6); }
            y += (chips.Count > 0 ? chips[0].Height : S(26)) + S(12);
            int bottom = ClientSize.Height - S(36);
            int lw = (int)(w * 0.44f);
            list.Bounds = new Rectangle(m, y, lw, bottom - y);
            int px = m + lw + S(16), pw = ClientSize.Width - m - px;
            int bh = bPaste.Measure().Height;
            preview.Bounds = new Rectangle(px + S(14), y + S(12), pw - S(28), bottom - y - bh - S(40));
            int bx = px, by = bottom - bh;
            foreach (var b in new[] { bPaste, bCopy, bEdit })
            {
                var sz = b.Measure(); b.Bounds = new Rectangle(bx, by, sz.Width, bh); bx += sz.Width + S(8);
            }
            var nsz = bMore.Measure(); bMore.Bounds = new Rectangle(ClientSize.Width - m - bh - S(6), by, bh + S(6), bh);
            var nw = bNew.Measure(); bNew.Bounds = new Rectangle(bMore.Left - nw.Width - S(8), by, nw.Width, bh);
            if (bNew.Left < bx + S(4)) { bNew.Visible = false; } else bNew.Visible = true;
            status.Bounds = new Rectangle(m, ClientSize.Height - S(30), w, S(22));
            Invalidate();
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            DrawHeader(g, "문구 모음", HotkeyText + " · 자주 쓰는 문장을 Enter 한 번에", S(20), S(16));
            // 미리보기 판
            var r = new RectangleF(preview.Left - S(14), list.Top, preview.Width + S(28), preview.Height + S(24));
            using (var p = Theme.Round(r, S(12)))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
        }

        // ── 목록 ─────────────────────────────────────────
        public void Fill(bool selectFirst)
        {
            var keep = Sel;
            shown = store.Find(search.Box.Text, cat);
            list.BeginUpdate();
            list.Items.Clear();
            foreach (var s in shown) list.Items.Add(s.Title);
            list.EndUpdate();
            if (shown.Count > 0)
            {
                int i = !selectFirst && keep != null ? shown.IndexOf(keep) : 0;
                list.SelectedIndex = Math.Max(0, i);
            }
            ShowPreview();
            UpdateStatus();
        }

        Snip Sel { get { int i = list.SelectedIndex; return i >= 0 && i < shown.Count ? shown[i] : null; } }
        void Select(Snip s) { int i = shown.IndexOf(s); if (i >= 0) list.SelectedIndex = i; }

        void DrawItem(object sender, DrawItemEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var b = new SolidBrush(Theme.Bg)) g.FillRectangle(b, e.Bounds);
            if (e.Index < 0 || e.Index >= shown.Count) return;
            var s = shown[e.Index];
            bool sel = (e.State & DrawItemState.Selected) != 0;
            var r = new RectangleF(e.Bounds.X + S(2), e.Bounds.Y + S(3), e.Bounds.Width - S(6), e.Bounds.Height - S(6));
            if (sel || e.Index == hoverIdx)
                using (var p = Theme.Round(r, S(10)))
                {
                    using (var b = new SolidBrush(sel ? Theme.Sel : Theme.Mix(Theme.Bg, Theme.Surface, 0.6f))) g.FillPath(b, p);
                    if (sel) using (var pen = new Pen(Color.FromArgb(150, Theme.Cyan), 1.2f)) g.DrawPath(pen, p);
                }
            int x = (int)r.X + S(12);
            int tagW = TextRenderer.MeasureText(g, s.Cat, fTag).Width + S(12);
            string title = (s.Pin ? "★ " : "") + s.Title;
            TextRenderer.DrawText(g, title, fItemB, new Rectangle(x, (int)r.Y + S(5), (int)r.Width - S(24) - tagW, S(22)), s.Pin ? Theme.Orange : Theme.Text, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
            string one = Regex.Replace(s.Text, @"\s+", " ").Trim();
            TextRenderer.DrawText(g, one, fItem, new Rectangle(x, (int)r.Y + S(27), (int)r.Width - S(24), S(18)), Theme.Dim, TextFormatFlags.EndEllipsis | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
            var tr = new RectangleF(r.Right - tagW - S(8), r.Y + S(6), tagW, S(19));
            using (var p = Theme.Round(tr, tr.Height / 2)) using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            TextRenderer.DrawText(g, s.Cat, fTag, Rectangle.Round(tr), Theme.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
        }

        void ShowPreview()
        {
            var s = Sel;
            preview.Clear();
            bPaste.Enabled = bCopy.Enabled = bEdit.Enabled = s != null;
            if (s == null)
            {
                preview.SelectionColor = Theme.Dim;
                preview.AppendText(store.Items.Count == 0 ? "문구가 없습니다. [+ 새 문구]로 만들어 보세요." : "찾는 문구가 없습니다.\n\n[+ 새 문구]로 바로 만들 수 있습니다.");
                return;
            }
            // {칸} 은 청록, 자동 칸은 바뀔 값을 주황으로
            string t = s.Text;
            int pos = 0;
            foreach (Match m in Regex.Matches(t, @"\{([^{}\r\n]{1,30})\}"))
            {
                Append(t.Substring(pos, m.Index - pos), Theme.Text);
                string b = SnipStore.Builtin(m.Groups[1].Value.Trim(), DateTime.Now);
                string v;
                if (b != null) Append(b, Theme.Orange);
                else if (store.Vars.TryGetValue(m.Groups[1].Value.Trim(), out v) && !string.IsNullOrEmpty(v)) Append(m.Value + "", Theme.Cyan);
                else Append(m.Value, Theme.Cyan);
                pos = m.Index + m.Length;
            }
            Append(t.Substring(pos), Theme.Text);
            var f = SnipStore.Fields(t);
            if (f.Count > 0)
            {
                Append("\n\n", Theme.Text);
                Append("붙일 때 물어볼 칸: " + string.Join(" · ", f), Theme.Dim);
            }
            preview.SelectionStart = 0;
        }

        void Append(string s, Color c) { preview.SelectionStart = preview.TextLength; preview.SelectionLength = 0; preview.SelectionColor = c; preview.AppendText(s); }

        void UpdateStatus()
        {
            string t = Paster.TargetTitle;
            Status(t != null ? "붙일 곳: " + t + "   ·   문구 " + store.Items.Count + "개" : "붙일 곳을 아직 모릅니다 — 붙일 창을 한 번 누른 뒤 여세요   ·   문구 " + store.Items.Count + "개");
        }
        void Status(string s) { status.Text = s; }

        void SearchKey(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.Down) { if (list.SelectedIndex < list.Items.Count - 1) list.SelectedIndex++; e.Handled = true; }
            else if (e.KeyCode == Keys.Up) { if (list.SelectedIndex > 0) list.SelectedIndex--; e.Handled = true; }
            else if (e.KeyCode == Keys.PageDown) { list.SelectedIndex = Math.Min(list.Items.Count - 1, list.SelectedIndex + 6); e.Handled = true; }
            else if (e.KeyCode == Keys.PageUp) { if (list.Items.Count > 0) list.SelectedIndex = Math.Max(0, list.SelectedIndex - 6); e.Handled = true; }
            if (e.Handled) e.SuppressKeyPress = true;
        }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            switch (keyData)
            {
                case Keys.Enter: if (ActiveControl == search || ActiveControl == list || search.ContainsFocus) { Use(false); return true; } break;
                case Keys.Control | Keys.Enter: Use(true); return true;
                case Keys.Control | Keys.N: NewSnip(); return true;
                case Keys.Control | Keys.E: EditSel(); return true;
                case Keys.Control | Keys.P: TogglePin(); return true;
                case Keys.Control | Keys.F: search.Box.Focus(); search.Box.SelectAll(); return true;
                case Keys.Delete: if (search.Box.TextLength == 0 || ActiveControl == list) { DeleteSel(); return true; } break;
            }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        protected override bool OnEscape()
        {
            if (search.Box.TextLength > 0) { search.Box.Clear(); return true; }
            Hide(); return true;
        }

        // ── 쓰기 ─────────────────────────────────────────
        void Use(bool copyOnly)
        {
            var s = Sel; if (s == null) return;
            var fields = SnipStore.Fields(s.Text);
            Dictionary<string, string> vals = null;
            if (fields.Count > 0)
            {
                using (var f = new FillForm(s, fields, store.Vars, k))
                {
                    if (f.ShowDialog(this) != DialogResult.OK) return;
                    vals = f.Values;
                    foreach (var kv in f.Raw) store.Vars[kv.Key] = kv.Value;
                }
            }
            string text = SnipStore.Expand(s.Text, vals, DateTime.Now);
            s.Uses++; s.Last = DateTime.Now.Ticks;
            store.Save();
            if (copyOnly)
            {
                Status(Paster.SetClip(text) ? "복사했습니다. 붙일 곳에서 Ctrl + V 하세요." : "복사하지 못했습니다. 다시 해 보세요.");
                return;
            }
            Paster.Paste(text, this, Status);
            search.Box.Clear();
        }

        void NewSnip()
        {
            string clip = Paster.GetClipText();
            if (clip != null && (clip.Length > 4000 || clip.Trim().Length == 0)) clip = null;
            var s = new Snip { Id = Guid.NewGuid().ToString("N"), Cat = cat ?? "공문", Title = "", Text = clip ?? "" };
            using (var f = new SnipEdit(s, true, clip != null, k))
            {
                var r = f.ShowDialog(this);
                if (r != DialogResult.OK) return;
                store.Items.Add(s); store.Save();
                search.Box.Clear();
                Fill(false); Select(s);
                Status("「" + s.Title + "」을(를) 저장했습니다.");
            }
        }

        void EditSel()
        {
            var s = Sel; if (s == null) return;
            using (var f = new SnipEdit(s, false, false, k))
            {
                var r = f.ShowDialog(this);
                if (r == DialogResult.Abort) { Delete(s); return; }
                if (r != DialogResult.OK) return;
                store.Save(); Fill(false); Select(s);
            }
        }

        void TogglePin() { var s = Sel; if (s == null) return; s.Pin = !s.Pin; store.Save(); Fill(false); Select(s); Status(s.Pin ? "맨 위에 고정했습니다." : "고정을 풀었습니다."); }

        void DeleteSel() { var s = Sel; if (s != null) Delete(s); }
        void Delete(Snip s)
        {
            if (MessageBox.Show(this, "「" + s.Title + "」 문구를 지울까요?", "문구 모음", MessageBoxButtons.YesNo, MessageBoxIcon.Question, MessageBoxButtons.YesNo == MessageBoxButtons.YesNo ? MessageBoxDefaultButton.Button2 : MessageBoxDefaultButton.Button1) != DialogResult.Yes) return;
            int i = list.SelectedIndex;
            store.Items.Remove(s); store.Save(); Fill(false);
            if (list.Items.Count > 0) list.SelectedIndex = Math.Min(Math.Max(0, i), list.Items.Count - 1);
            Status("지웠습니다.");
        }

        void Export()
        {
            using (var d = new SaveFileDialog { Filter = "문구 파일 (*.json)|*.json", FileName = "TAE 문구 모음 " + DateTime.Now.ToString("yyyy-MM-dd") + ".json" })
            {
                if (d.ShowDialog(this) != DialogResult.OK) return;
                try { File.WriteAllText(d.FileName, store.ToJson(false), Encoding.UTF8); Status("내보냈습니다. 이 파일을 다른 PC 의 [⋯ → 문구 가져오기]로 넣으세요."); }
                catch (Exception ex) { MessageBox.Show(this, "저장하지 못했습니다.\n" + ex.Message, "문구 모음"); }
            }
        }

        void Import()
        {
            using (var d = new OpenFileDialog { Filter = "문구 파일 (*.json)|*.json" })
            {
                if (d.ShowDialog(this) != DialogResult.OK) return;
                try
                {
                    var o = new JavaScriptSerializer { MaxJsonLength = 1 << 26 }.Deserialize<Dictionary<string, object>>(File.ReadAllText(d.FileName, Encoding.UTF8));
                    int n = store.FromDict(o, true);
                    store.Save(); Fill(false);
                    Status(n > 0 ? "새 문구 " + n + "개를 더했습니다(같은 문구는 건너뜀)." : "더할 새 문구가 없습니다(모두 이미 있음).");
                }
                catch (Exception ex) { MessageBox.Show(this, "가져오지 못했습니다.\n" + ex.Message, "문구 모음"); }
            }
        }

        public void Open(Rectangle anchor)
        {
            search.Box.Clear();
            Fill(true);
            ShowNear(anchor);
            search.Box.Focus();
        }
    }

    /// <summary>{칸} 채우기</summary>
    class FillForm : Form
    {
        public Dictionary<string, string> Values = new Dictionary<string, string>();   // 붙일 값(날짜는 바꾼 값)
        public Dictionary<string, string> Raw = new Dictionary<string, string>();      // 기억할 값(쓴 그대로)
        readonly List<Tuple<string, BoxEdit, Label>> rows = new List<Tuple<string, BoxEdit, Label>>();
        readonly float k;
        int S(float v) { return (int)Math.Round(v * k); }

        public FillForm(Snip s, List<string> fields, Dictionary<string, string> last, float k)
        {
            this.k = k;
            Text = "칸 채우기 — " + s.Title;
            Font = new Font("Malgun Gothic", 10f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = MinimizeBox = false; ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            KeyPreview = true;
            int y = S(16), w = S(460);
            var hint = new Label { Text = "칸을 채우고 Enter 를 누르세요. 비워 두면 {칸} 그대로 붙습니다.", ForeColor = Theme.Dim, AutoSize = false, Bounds = new Rectangle(S(18), y, w, S(22)), Font = new Font("Malgun Gothic", 9f) };
            Controls.Add(hint); y += S(30);
            foreach (var f in fields)
            {
                var lab = new Label { Text = f, ForeColor = Theme.Muted, AutoSize = false, Bounds = new Rectangle(S(18), y + S(9), S(120), S(22)), AutoEllipsis = true };
                var box = new BoxEdit(k, false) { Bounds = new Rectangle(S(142), y, w - S(124), S(38)) };
                string v; if (last.TryGetValue(f, out v)) box.Box.Text = v;
                Controls.Add(lab); Controls.Add(box);
                Label conv = null;
                y += S(42);
                if (SnipStore.IsDateField(f))
                {
                    conv = new Label { ForeColor = Theme.Dim, AutoSize = false, Bounds = new Rectangle(S(146), y - S(2), w - S(124), S(20)), Font = new Font("Malgun Gothic", 8.5f) };
                    Controls.Add(conv); y += S(20);
                    var c2 = conv; var b2 = box;
                    EventHandler upd = (o, e) =>
                    {
                        string shown; SnipStore.DateHelp(b2.Box.Text, DateTime.Today, out shown);
                        c2.Text = shown != null ? "→ " + shown : "예: 12/31 · 7근무일 · +3 · 내일 14시  (공문 날짜로 바꿔 넣음)";
                        c2.ForeColor = shown != null ? Theme.Cyan : Theme.Dim;
                    };
                    box.Box.TextChanged += upd; upd(null, null);
                }
                rows.Add(Tuple.Create(f, box, conv));
            }
            y += S(8);
            var ok = new TBtn("붙이기", true); var cancel = new TBtn("취소");
            var bs = ok.Measure(); var cs = cancel.Measure();
            cancel.Bounds = new Rectangle(S(18) + w - cs.Width, y, cs.Width, bs.Height);
            ok.Bounds = new Rectangle(cancel.Left - S(8) - bs.Width - S(10), y, bs.Width + S(10), bs.Height);
            ok.Click += (o, e) => Done();
            cancel.Click += (o, e) => { DialogResult = DialogResult.Cancel; Close(); };
            Controls.Add(ok); Controls.Add(cancel);
            ClientSize = new Size(w + S(36), y + bs.Height + S(18));
            Shown += (o, e) => { if (rows.Count > 0) { rows[0].Item2.Box.Focus(); rows[0].Item2.Box.SelectAll(); } };
        }

        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { DialogResult = DialogResult.Cancel; Close(); return true; }
            if (keyData == Keys.Enter)
            {
                int i = rows.FindIndex(r => r.Item2.Box.Focused);
                if (i >= 0 && i < rows.Count - 1) { rows[i + 1].Item2.Box.Focus(); rows[i + 1].Item2.Box.SelectAll(); return true; }
                Done(); return true;
            }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        void Done()
        {
            foreach (var r in rows)
            {
                string v = r.Item2.Box.Text;
                Raw[r.Item1] = v;
                if (string.IsNullOrEmpty(v)) continue;
                string shown;
                Values[r.Item1] = SnipStore.IsDateField(r.Item1) ? SnipStore.DateHelp(v, DateTime.Today, out shown) : v;
            }
            DialogResult = DialogResult.OK; Close();
        }
    }

    /// <summary>문구 만들기 · 고치기</summary>
    class SnipEdit : Form
    {
        readonly Snip s;
        readonly BoxEdit title, text;
        readonly ComboBox cat = new ComboBox();
        readonly float k;
        int S(float v) { return (int)Math.Round(v * k); }

        public SnipEdit(Snip s, bool isNew, bool fromClip, float k)
        {
            this.s = s; this.k = k;
            Text = isNew ? "새 문구" : "문구 고치기";
            Font = new Font("Malgun Gothic", 10f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.Sizable; MaximizeBox = MinimizeBox = false; ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            ClientSize = new Size(S(620), S(470)); MinimumSize = new Size(S(480), S(380));
            KeyPreview = true;
            title = new BoxEdit(k, false); title.Box.Text = s.Title;
            text = new BoxEdit(k, true); text.Box.Text = s.Text; text.Box.Font = new Font("Malgun Gothic", 10.5f);
            foreach (var c in SnipStore.Cats) cat.Items.Add(c);
            if (!cat.Items.Contains(s.Cat)) cat.Items.Add(s.Cat);
            cat.DropDownStyle = ComboBoxStyle.DropDownList; cat.SelectedItem = s.Cat;
            cat.FlatStyle = FlatStyle.Flat; cat.BackColor = Theme.Surface; cat.ForeColor = Theme.Text;
            var lt = new Label { Text = "제목", ForeColor = Theme.Muted, AutoSize = true };
            var lc = new Label { Text = "분류", ForeColor = Theme.Muted, AutoSize = true };
            var lx = new Label { Text = "내용", ForeColor = Theme.Muted, AutoSize = true };
            var help = new Label
            {
                Text = (fromClip ? "복사해 둔 글을 넣었습니다. " : "") + "{담당자} 처럼 중괄호로 쓴 칸은 붙일 때 물어봅니다. {오늘} {날짜} {내일} {시각} {연도}는 자동.",
                ForeColor = fromClip ? Theme.Cyan : Theme.Dim, AutoSize = false, Font = new Font("Malgun Gothic", 9f)
            };
            var ok = new TBtn("저장", true); var cancel = new TBtn("취소"); var del = new TBtn("지우기");
            ok.Click += (o, e) => Save();
            cancel.Click += (o, e) => { DialogResult = DialogResult.Cancel; Close(); };
            del.Click += (o, e) => { DialogResult = DialogResult.Abort; Close(); };
            del.Visible = !isNew;
            Controls.AddRange(new Control[] { lt, lc, lx, title, cat, text, help, ok, cancel, del });
            Action lay = () =>
            {
                int m = S(18), w = ClientSize.Width - m * 2, y = S(16);
                lt.Location = new Point(m, y + S(10)); title.Bounds = new Rectangle(m + S(48), y, w - S(48) - S(170), S(38));
                lc.Location = new Point(title.Right + S(12), y + S(10)); cat.Bounds = new Rectangle(lc.Right + S(6), y + S(5), m + w - lc.Right - S(6), S(28));
                y += S(50);
                lx.Location = new Point(m, y);
                y += S(24);
                var bs = ok.Measure();
                int by = ClientSize.Height - bs.Height - S(14);
                help.Bounds = new Rectangle(m, by - S(46), w, S(40));
                text.Bounds = new Rectangle(m, y, w, help.Top - y - S(6));
                var cs = cancel.Measure(); var ds = del.Measure();
                cancel.Bounds = new Rectangle(m + w - cs.Width, by, cs.Width, bs.Height);
                ok.Bounds = new Rectangle(cancel.Left - S(8) - bs.Width - S(16), by, bs.Width + S(16), bs.Height);
                del.Bounds = new Rectangle(m, by, ds.Width, bs.Height);
            };
            Resize += (o, e) => lay();
            lay();
            Shown += (o, e) => { if (title.Box.TextLength == 0) title.Box.Focus(); else text.Box.Focus(); };
        }

        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { DialogResult = DialogResult.Cancel; Close(); return true; }
            if (keyData == (Keys.Control | Keys.S) || keyData == (Keys.Control | Keys.Enter)) { Save(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        void Save()
        {
            string t = title.Box.Text.Trim(), x = text.Box.Text;
            if (x.Trim().Length == 0) { MessageBox.Show(this, "내용을 넣어 주세요.", Text); text.Box.Focus(); return; }
            if (t.Length == 0) { t = Regex.Replace(x, @"\s+", " ").Trim(); if (t.Length > 24) t = t.Substring(0, 24) + "…"; }
            s.Title = t; s.Text = x.Replace("\r\n", "\n").Replace("\n", "\r\n"); s.Cat = (string)cat.SelectedItem ?? "공문";
            DialogResult = DialogResult.OK; Close();
        }
    }
}
