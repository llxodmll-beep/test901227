// 검색창: 글자를 넣는 즉시 결과가 뜨고, 두 번 누르면 열림
using System;
using System.Linq;
using System.Text;
using System.Collections.Generic;
using System.Collections.Specialized;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace QuickFind
{
    /// <summary>직접 그리는 판(깜박임 없음)</summary>
    class Canvas : Panel
    {
        public Canvas() { DoubleBuffered = true; ResizeRedraw = true; }
    }

    class SearchForm : Form
    {
        const int MAX = 3000;
        readonly App app;
        readonly SearchBox search;
        readonly TextBox box;
        readonly DarkList list = new DarkList();
        readonly Canvas header = new Canvas();
        readonly Canvas status = new Canvas();
        readonly Label empty = new Label();
        readonly List<Chip> catButtons = new List<Chip>();
        readonly Timer debounce = new Timer();
        readonly Dictionary<string, Bitmap> iconOf = new Dictionary<string, Bitmap>(StringComparer.OrdinalIgnoreCase);
        readonly ContextMenuStrip itemMenu = new ContextMenuStrip();
        ToolStripMenuItem forgetItem;
        readonly PreviewPane preview;
        bool pvOn;
        Rectangle pvToggle;
        readonly Font fName, fSmall, fBrand, fBrandSub, fHead, fStar, fTag;
        int cat;
        int[] results = new int[0];
        bool bodyOn;                       // 본문도 찾기
        Chip bodyChip;
        Dictionary<int, string> snipOf = new Dictionary<int, string>();   // 본문에서 찾은 줄: 파일 → 찾은 곳 앞뒤 글
        int bodyCount;
        System.Threading.CancellationTokenSource cts;
        FileIndex resIndex;
        int total, seq, shownVersion = -1;
        string shownQuery;
        string[] hiTerms = new string[0];
        string note;                       // 상태 줄에 잠깐 띄울 말
        DateTime noteUntil;
        bool reallyClose;
        float k = 1f;

        public SearchForm(App app)
        {
            this.app = app;
            Text = "TAE FIND · " + App.Title;
            Font = new Font("Malgun Gothic", 10f);
            fName = new Font("Malgun Gothic", 10.5f);
            fSmall = new Font("Malgun Gothic", 9f);
            fTag = new Font("Malgun Gothic", 7.5f, FontStyle.Bold);
            fStar = new Font("Segoe UI Symbol", 6.5f, FontStyle.Bold);
            fHead = new Font("Malgun Gothic", 9f, FontStyle.Bold);
            fBrand = new Font("Segoe UI Semibold", 14f);
            fBrandSub = new Font("Malgun Gothic", 9f);
            BackColor = Theme.Bg;
            ForeColor = Theme.Text;
            StartPosition = FormStartPosition.Manual;
            KeyPreview = true;
            ShowInTaskbar = true;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;   // 창을 만들기 전에 화면 배율만 읽음
            int w0 = app.Cfg.GetInt("w2", 1120);
            if (!app.Cfg.GetBool("pvSized", false)) { w0 = Math.Max(w0, 1120); app.Cfg.Set("pvSized", 1); }
            Size = new Size(S(w0), S(app.Cfg.GetInt("h2", 600)));
            MinimumSize = new Size(S(600), S(380));

            // 머리: 상징 + TAE FIND + 상태
            header.Dock = DockStyle.Top;
            header.Height = S(58);
            header.BackColor = Theme.Bg;
            header.Paint += PaintHeader;

            // 찾는 칸
            search = new SearchBox(k);
            box = search.Box;
            box.Font = new Font("Malgun Gothic", 13f);
            var searchWrap = new Panel { Dock = DockStyle.Top, Height = S(58), Padding = new Padding(S(18), S(4), S(18), S(8)), BackColor = Theme.Bg };
            search.Dock = DockStyle.Fill;
            searchWrap.Controls.Add(search);

            // 종류 칩
            var cats = new FlowLayoutPanel { Dock = DockStyle.Top, Height = S(42), Padding = new Padding(S(16), S(2), S(16), S(6)), WrapContents = false, BackColor = Theme.Bg };
            for (int i = 0; i < Finder.CatNames.Length; i++)
            {
                var c = new Chip(Finder.CatNames[i]) { Font = new Font("Malgun Gothic", 9.5f), Tag = i, Margin = new Padding(S(2), 0, S(4), 0) };
                c.Size = c.Measure();
                c.Click += (s2, e2) => SetCat((int)((Chip)s2).Tag);
                catButtons.Add(c);
                cats.Controls.Add(c);
            }
            // 본문도 찾기: 문서 안의 글까지 (한글 · PDF · 워드 · 엑셀 · PPT · 글 파일)
            bodyOn = app.Cfg.GetBool("body", true);
            bodyChip = new Chip("본문도 찾기") { Font = new Font("Malgun Gothic", 9.5f), On = bodyOn, OnColor = Theme.Slate, Margin = new Padding(S(14), 0, S(4), 0) };
            bodyChip.Size = new Size(bodyChip.Measure().Width + S(14), bodyChip.Measure().Height);
            bodyChip.Text = (bodyOn ? "✓ " : "") + "본문도 찾기";
            bodyChip.Click += (s2, e2) => SetBody(!bodyOn);
            new ToolTip().SetToolTip(bodyChip, "파일 이름뿐 아니라 문서 안의 글자로도 찾습니다 (Ctrl+B)");
            cats.Controls.Add(bodyChip);

            // 결과 목록 (직접 그림)
            list.Dock = DockStyle.Fill;
            list.View = View.Details;
            list.FullRowSelect = true;
            list.HideSelection = false;
            list.VirtualMode = true;
            list.BorderStyle = BorderStyle.None;
            list.BackColor = Theme.Bg;
            list.ForeColor = Theme.Text;
            list.Font = fName;
            list.HeaderStyle = ColumnHeaderStyle.None;          // 한 줄 카드 모양이라 칸 제목 없음
            list.Columns.Add("이름", S(app.Cfg.GetInt("c0", 300)));
            list.Columns.Add("위치", S(app.Cfg.GetInt("c1", 300)));
            list.Columns.Add("크기", S(86), HorizontalAlignment.Right);
            list.Columns.Add("수정한 날", S(150));
            list.SmallImageList = new ImageList { ImageSize = new Size(1, S(54)) };   // 줄 높이(이름 + 위치 두 줄)
            list.RetrieveVirtualItem += OnItem;
            list.DrawColumnHeader += OnDrawHeader;
            list.DrawItem += (s2, e2) => { };
            list.DrawSubItem += OnDrawSub;
            // 두 번 누르면 「누른 그 줄」을 연다(선택이 바뀌었거나 비어 있어도 맨 위 결과로 새지 않게)
            list.MouseDoubleClick += (s2, e2) =>
            {
                if (e2.Button != MouseButtons.Left) return;
                var hi = list.HitTest(e2.Location);
                if (hi.Item == null) return;
                if (!list.SelectedIndices.Contains(hi.Item.Index)) { list.SelectedIndices.Clear(); list.SelectedIndices.Add(hi.Item.Index); }
                OpenSelected(false, true);
            };
            list.MouseDown += (s2, e2) => Touch();
            list.MouseWheel += (s2, e2) => Touch();
            list.KeyDown += (s2, e2) => Touch();
            list.KeyDown += OnListKey;
            list.ItemDrag += OnDrag;
            list.Resize += (s2, e2) => { FitColumns(); PlaceEmpty(); };
            list.ColumnWidthChanged += (s2, e2) => { if (!fitting) FitColumns(); };
            list.MouseMove += (s2, e2) =>
            {
                Touch();
                var hi = list.HitTest(e2.Location);
                int idx = hi.Item != null ? hi.Item.Index : -1;
                if (idx != hoverIdx) { int old = hoverIdx; hoverIdx = idx; InvalidateRow(old); InvalidateRow(idx); }
            };
            list.MouseLeave += (s2, e2) => { int old = hoverIdx; hoverIdx = -1; InvalidateRow(old); };
            list.MouseUp += (s2, e2) => { if (e2.Button == MouseButtons.Right && list.SelectedIndices.Count > 0) itemMenu.Show(list, e2.Location); };

            empty.AutoSize = false;
            empty.TextAlign = ContentAlignment.MiddleCenter;
            empty.ForeColor = Theme.Dim;
            empty.BackColor = Theme.Bg;
            empty.Font = new Font("Malgun Gothic", 11f);
            empty.Visible = false;
            list.Controls.Add(empty);

            itemMenu.Font = Font;
            itemMenu.Items.Add("열기   (Enter)", null, (s2, e2) => OpenSelected(false));
            itemMenu.Items.Add("들어 있는 폴더 열기   (Ctrl + Enter)", null, (s2, e2) => OpenSelected(true));
            itemMenu.Items.Add(new ToolStripSeparator());
            itemMenu.Items.Add("파일 복사 — 카톡 · 메일에 붙여넣기   (Ctrl + C)", null, (s2, e2) => CopyFiles());
            itemMenu.Items.Add("경로 복사", null, (s2, e2) => CopyPath());
            itemMenu.Items.Add(new ToolStripSeparator());
            forgetItem = (ToolStripMenuItem)itemMenu.Items.Add("자주 연 파일에서 빼기", null, (s2, e2) => { var ps = SelectedPaths(); Usage.Forget(ps); Note("자주 연 파일에서 뺐습니다."); RunSearch(); });
            itemMenu.Opening += (s2, e2) => { forgetItem.Visible = SelectedPaths().Any(Usage.IsUsed); };
            Theme.DarkMenu(itemMenu);

            // 아래 띠
            status.Dock = DockStyle.Bottom;
            status.Height = S(34);
            status.BackColor = Theme.Bg2;
            status.Paint += PaintStatus;

            // 오른쪽 미리보기 칸 (F3 으로 켜고 끔)
            preview = new PreviewPane(k) { Dock = DockStyle.Right, Width = S(340) };
            preview.Open = p => OpenSelected(false, true);
            preview.OpenFolder = p => OpenSelected(true, true);
            preview.Copy = () => CopyFiles();
            pvOn = app.Cfg.GetBool("preview", true);
            list.SelectedIndexChanged += (s2, e2) => UpdatePreview();
            list.MouseUp += (s2, e2) => UpdatePreview();
            list.KeyUp += (s2, e2) => UpdatePreview();
            list.VirtualItemsSelectionRangeChanged += (s2, e2) => UpdatePreview();
            status.MouseClick += (s2, e2) => { if (pvToggle.Contains(e2.Location)) TogglePreview(); };
            status.MouseMove += (s2, e2) => { status.Cursor = pvToggle.Contains(e2.Location) ? Cursors.Hand : Cursors.Default; };
            Resize += (s2, e2) => FitPreview();

            var line = new Panel { Dock = DockStyle.Top, Height = 1, BackColor = Theme.Line };
            Controls.Add(list);
            Controls.Add(preview);
            Controls.Add(line);
            Controls.Add(cats);
            Controls.Add(searchWrap);
            Controls.Add(header);
            Controls.Add(status);
            FitPreview();

            debounce.Interval = 120;
            debounce.Tick += (s2, e2) =>
            {
                debounce.Stop();
                // 같은 검색어의 자동 새로 고침은 목록을 만지는 동안(마우스를 올리거나 누른 뒤 3초) 미룬다
                bool auto = box.Text == shownQuery && cat == shownCat;
                if (auto && Busy()) { debounce.Start(); return; }
                RunSearch();
            };
            box.TextChanged += (s2, e2) => { debounce.Stop(); debounce.Start(); };
            box.KeyDown += OnBoxKey;
            app.Changed += OnIndexChanged;
            SetCat(0, false);
        }

        int S(int v) { return (int)Math.Round(v * k); }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            Theme.DarkFrame(Handle);
            if (box == null) return;
            Native.SendMessage(box.Handle, 0x1501 /*EM_SETCUEBANNER*/, (IntPtr)1, "파일 이름을 입력하세요 · 초성도 됩니다 (ㄷㄹ 계획)");
            search.Hint = FloatButton.HotkeyText;
            search.Invalidate();
        }

        // ── 머리 · 아래 띠 그리기 ─────────────────────────
        void PaintHeader(object sender, PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
            int m = S(38);
            var mr = new RectangleF(S(16), (header.Height - m) / 2f + S(2), m, m);
            Theme.DrawLogo(g, mr);
            int x = (int)mr.Right + S(10);
            var bs = TextRenderer.MeasureText(g, "TAE FIND", fBrand, Size.Empty, TextFormatFlags.NoPadding);
            int by = (header.Height - bs.Height) / 2 + S(2);
            TextRenderer.DrawText(g, "TAE", fBrand, new Point(x, by), Theme.Text, TextFormatFlags.NoPadding);
            int tw = TextRenderer.MeasureText(g, "TAE", fBrand, Size.Empty, TextFormatFlags.NoPadding).Width;
            TextRenderer.DrawText(g, "FIND", fBrand, new Point(x + tw + S(4), by), Theme.Cyan, TextFormatFlags.NoPadding);
            int fx = x + bs.Width + S(14);
            using (var p = new Pen(Theme.Line)) g.DrawLine(p, fx - S(6), header.Height / 2 - S(7), fx - S(6), header.Height / 2 + S(9));
            TextRenderer.DrawText(g, "빠른 파일 찾기", fBrandSub, new Point(fx + S(2), header.Height / 2 - fBrandSub.Height / 2 + S(2)), Theme.Muted, TextFormatFlags.NoPadding);

            // 오른쪽: 목록 상태
            var xi = app.Index;
            string st = app.Scanning ? "목록 만드는 중 · " + app.ScanCount.ToString("N0") : "파일 " + xi.FileCount.ToString("N0") + "개 준비됨";
            var ci = app.Content;
            if (!app.Scanning && ci != null && bodyOn)
                st += ci.Busy && ci.Todo > 0 ? "  ·  본문 읽는 중 " + ci.Done.ToString("N0") + " / " + ci.Todo.ToString("N0") : "  ·  문서 " + ci.Readable.ToString("N0") + "개 본문 준비됨";
            var ss = TextRenderer.MeasureText(g, st, fSmall, Size.Empty, TextFormatFlags.NoPadding);
            int rx = header.Width - S(20) - ss.Width;
            int ry = header.Height / 2 - ss.Height / 2 + S(2);
            TextRenderer.DrawText(g, st, fSmall, new Point(rx, ry), Theme.Muted, TextFormatFlags.NoPadding);
            float d = S(8);
            using (var b = new SolidBrush(app.Scanning ? Theme.Orange : Theme.Cyan))
                g.FillEllipse(b, rx - d - S(8), header.Height / 2f - d / 2 + S(2), d, d);
        }

        void PaintStatus(object sender, PaintEventArgs e)
        {
            var g = e.Graphics;
            string left;
            if (note != null && DateTime.Now < noteUntil) left = note;
            else if (string.IsNullOrWhiteSpace(box.Text))
                left = (Usage.Count > 0 ? "★ 자주 연 파일이 맨 위  ·  그다음 " : "") + "최근 수정한 " + (cat == Finder.CAT_DIR ? "폴더" : "파일") + " " + Math.Min(total, MAX).ToString("N0") + "개";
            else
                left = "찾은 것 " + total.ToString("N0") + "개" + (bodyCount > 0 ? " (본문에서 " + bodyCount.ToString("N0") + "개)" : "") + (total > MAX ? "  ·  위에서 " + MAX.ToString("N0") + "개만 보임 — 낱말을 더 넣어 보세요" : "");
            var lr = new Rectangle(S(20), 0, status.Width - S(40), status.Height);
            TextRenderer.DrawText(g, left, fSmall, lr, Theme.Muted, TextFormatFlags.VerticalCenter | TextFormatFlags.Left | TextFormatFlags.EndEllipsis);
            // 오른쪽 끝: 미리보기 켜고 끄기 단추
            string pv = (pvOn ? "미리보기 끄기" : "미리보기 켜기") + "  F3";
            int pw = TextRenderer.MeasureText(g, pv, fSmall).Width + S(24);
            pvToggle = new Rectangle(status.Width - S(14) - pw, S(5), pw, status.Height - S(10));
            g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
            using (var gp = Theme.Round(pvToggle, pvToggle.Height / 2f)) using (var pen = new Pen(pvOn ? Theme.Line : Theme.Cyan)) g.DrawPath(pen, gp);
            g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.Default;
            TextRenderer.DrawText(g, pv, fSmall, pvToggle, pvOn ? Theme.Muted : Theme.Cyan, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            lr.Width = pvToggle.X - lr.X - S(16);
            string right = "Enter 열기   ·   Ctrl+Enter 폴더   ·   끌어서 카톡으로";
            int lw = TextRenderer.MeasureText(g, left, fSmall).Width, rw = TextRenderer.MeasureText(g, right, fSmall).Width;
            if (lw + rw + S(60) < lr.Width)
                TextRenderer.DrawText(g, right, fSmall, lr, Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.Right);
        }

        void Note(string s) { note = s; noteUntil = DateTime.Now.AddSeconds(4); status.Invalidate(); }
        /// <summary>검색 중 오류 알림(시험용으로 따로 둠)</summary>
        public void FailNote() { Note("찾는 중 문제가 생겼습니다. 다시 찾아 보세요(기록: error.log)"); }

        // ── 목록 그리기 ──────────────────────────────────
        bool fitting;
        int hoverIdx = -1;
        void InvalidateRow(int i)
        {
            if (i < 0 || i >= list.VirtualListSize) return;
            try { list.Invalidate(list.GetItemRect(i)); } catch { }
        }
        /// <summary>한 칸이 줄 전체를 그린다(이름 · 위치 · 날짜 · 크기를 카드 한 장에)</summary>
        void FitColumns()
        {
            if (list.Columns.Count < 4) return;
            fitting = true;
            list.Columns[0].Width = Math.Max(S(100), list.Width - SystemInformation.VerticalScrollBarWidth - S(6));   // 세로 막대 자리를 늘 비워 둬야 가로 막대가 안 생김
            for (int c = 1; c < 4; c++) if (list.Columns[c].Width != 0) list.Columns[c].Width = 0;
            fitting = false;
        }

        class RowInfo { public bool Dir; public DateTime? When; public bool Used; public string Snip; }

        static string WhenText(DateTime? w)
        {
            if (w == null) return "";
            var d = w.Value; var today = DateTime.Today;
            if (d.Date == today) return "오늘 " + d.ToString("H:mm");
            if (d.Date == today.AddDays(-1)) return "어제 " + d.ToString("H:mm");
            if (d.Year == today.Year) return d.Month + "월 " + d.Day + "일";
            return d.ToString("yyyy.M.d");
        }

        /// <summary>파일 종류 꼬리표: 글자 · 색</summary>
        static void Badge(string name, bool dir, out string label, out Color color)
        {
            if (dir) { label = "폴더"; color = Theme.Hex("D99A2B"); return; }
            int d = name.LastIndexOf('.');
            string x = d < 0 ? "" : name.Substring(d + 1).ToLowerInvariant();
            switch (x)
            {
                case "hwp": case "hwpx": case "hwt": label = "HWP"; color = Theme.Hex("2F7BEA"); return;
                case "pdf": label = "PDF"; color = Theme.Hex("E5484D"); return;
                case "xls": case "xlsx": case "xlsm": case "csv": case "cell": label = "XLS"; color = Theme.Hex("1F9D63"); return;
                case "ppt": case "pptx": case "show": label = "PPT"; color = Theme.Hex("EE7A2F"); return;
                case "doc": case "docx": case "rtf": label = "DOC"; color = Theme.Hex("4569E0"); return;
                case "jpg": case "jpeg": case "png": case "gif": case "bmp": case "webp": case "heic": case "tif": case "tiff": label = "IMG"; color = Theme.Hex("9466E8"); return;
                case "mp4": case "mov": case "avi": case "mkv": case "wmv": case "m4v": label = "VID"; color = Theme.Hex("D6458C"); return;
                case "mp3": case "wav": case "m4a": case "aac": case "flac": label = "AUD"; color = Theme.Hex("16A2B8"); return;
                case "zip": case "7z": case "rar": case "egg": case "alz": label = "ZIP"; color = Theme.Hex("8A7356"); return;
                case "txt": case "md": case "log": label = "TXT"; color = Theme.Hex("6A7A9C"); return;
                case "exe": case "msi": case "lnk": case "bat": label = x == "lnk" ? "LNK" : "EXE"; color = Theme.Hex("56688F"); return;
            }
            label = x.Length == 0 ? "—" : x.Length > 4 ? x.Substring(0, 4).ToUpperInvariant() : x.ToUpperInvariant();
            color = Theme.Hex("46577A");
        }

        void DrawBadge(Graphics g, Rectangle r, string label, Color c)
        {
            g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
            using (var p = Theme.Round(r, S(9)))
            {
                // 단색(3.19 — 광택 · 그라데이션 뺌)
                using (var b = new SolidBrush(Theme.Mix(c, Theme.Bg2, 0.12f))) g.FillPath(b, p);
            }
            g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.Default;
            using (var f = new Font(label.Length >= 4 || label == "폴더" ? "Malgun Gothic" : "Segoe UI", label.Length >= 4 ? 6.5f : 7.5f, FontStyle.Bold))
                TextRenderer.DrawText(g, label, f, r, Color.White, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
        }

        void PlaceEmpty()
        {
            int top = S(36);
            empty.Bounds = new Rectangle(0, top, list.ClientSize.Width, Math.Max(S(80), list.ClientSize.Height - top));
        }

        void OnDrawHeader(object sender, DrawListViewColumnHeaderEventArgs e)
        {
            var g = e.Graphics;
            using (var b = new SolidBrush(Theme.Bg)) g.FillRectangle(b, e.Bounds);
            using (var p = new Pen(Theme.Line)) g.DrawLine(p, e.Bounds.Left, e.Bounds.Bottom - 1, e.Bounds.Right, e.Bounds.Bottom - 1);
            var r = new Rectangle(e.Bounds.X + S(e.ColumnIndex == 0 ? 20 : 10), e.Bounds.Y, e.Bounds.Width - S(e.ColumnIndex == 0 ? 30 : 20), e.Bounds.Height);
            var f = TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | (e.ColumnIndex == 2 ? TextFormatFlags.Right : TextFormatFlags.Left);
            TextRenderer.DrawText(g, e.Header.Text, fHead, r, Theme.Dim, f);
        }

        void OnDrawSub(object sender, DrawListViewSubItemEventArgs e)
        {
            if (e.ColumnIndex != 0) return;
            var g = e.Graphics;
            bool sel = e.Item.Selected, hot = e.ItemIndex == hoverIdx;
            var b = e.Item.Bounds;
            b = new Rectangle(0, b.Y, list.ClientSize.Width, b.Height);
            using (var br = new SolidBrush(Theme.Bg)) g.FillRectangle(br, b);
            var card = new Rectangle(b.X + S(10), b.Y + S(3), b.Width - S(20), b.Height - S(6));
            if (sel || hot)
            {
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
                using (var p = Theme.Round(card, S(10)))
                {
                    using (var fb = new SolidBrush(sel ? Theme.Hex("15295A") : Theme.Hex("0E1C40"))) g.FillPath(fb, p);
                    if (sel) using (var pen = new Pen(Color.FromArgb(110, Theme.Cyan))) g.DrawPath(pen, p);
                }
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.Default;
            }
            var info = e.Item.Tag as RowInfo;
            string name = e.Item.SubItems[0].Text, folder = e.Item.SubItems.Count > 1 ? e.Item.SubItems[1].Text : "";
            string size = e.Item.SubItems.Count > 2 ? e.Item.SubItems[2].Text : "";
            string label; Color bc;
            Badge(name, info != null && info.Dir, out label, out bc);
            int bs = S(36);
            var br2 = new Rectangle(card.X + S(12), card.Y + (card.Height - bs) / 2, bs, bs);
            DrawBadge(g, br2, label, bc);
            if (info != null && info.Used)
            {
                // 자주 연 파일: 꼬리표 오른쪽 위에 작은 청록 별
                int sd = S(15);
                var sr = new Rectangle(br2.Right - sd + S(5), br2.Y - S(5), sd, sd);
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
                using (var sb = new SolidBrush(Theme.Bg)) g.FillEllipse(sb, Rectangle.Inflate(sr, S(1), S(1)));
                using (var sb = new SolidBrush(Theme.Cyan)) g.FillEllipse(sb, sr);
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.Default;
                TextRenderer.DrawText(g, "★", fStar, sr, Theme.Bg, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            }
            // 오른쪽: 날짜 · 크기
            int rw = S(118);
            var rr = new Rectangle(card.Right - S(14) - rw, card.Y, rw, card.Height);
            string when = WhenText(info == null ? null : info.When);
            int half = card.Height / 2;
            TextRenderer.DrawText(g, when, fSmall, new Rectangle(rr.X, card.Y + S(6), rr.Width, half - S(4)), sel ? Theme.Text : Theme.Muted,
                TextFormatFlags.Right | TextFormatFlags.Bottom | TextFormatFlags.SingleLine | TextFormatFlags.NoPadding);
            if (size.Length > 0)
                TextRenderer.DrawText(g, size, fSmall, new Rectangle(rr.X, card.Y + half + S(3), rr.Width, half - S(6)), Theme.Dim,
                    TextFormatFlags.Right | TextFormatFlags.Top | TextFormatFlags.SingleLine | TextFormatFlags.NoPadding);
            // 가운데: 이름(찾은 글자 강조) · 위치
            int tx = br2.Right + S(14);
            int tw = rr.X - S(14) - tx;
            var nr = new Rectangle(tx, card.Y + half - fName.Height - S(1), tw, fName.Height + S(2));
            DrawHighlighted(g, name, nr, sel, fName, Theme.Text);
            var pr = new Rectangle(tx, card.Y + half + S(3), tw, fSmall.Height + S(2));
            if (info != null && info.Snip != null)
            {
                // 본문에서 찾음: 「본문」 표 + 찾은 곳 앞뒤 글(찾은 낱말은 주황)
                string tag = "본문";
                var ts = TextRenderer.MeasureText(g, tag, fTag, Size.Empty, TextFormatFlags.NoPadding);
                var tr = new Rectangle(pr.X, pr.Y + (fSmall.Height - ts.Height) / 2 - S(1), ts.Width + S(10), ts.Height + S(2));
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
                using (var gp = Theme.Round(tr, S(4))) using (var tb = new SolidBrush(Color.FromArgb(60, Theme.Slate))) g.FillPath(tb, gp);
                g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.Default;
                TextRenderer.DrawText(g, tag, fTag, tr, Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
                var sr2 = new Rectangle(tr.Right + S(8), pr.Y, pr.Right - tr.Right - S(8), pr.Height);
                DrawHighlighted(g, info.Snip, sr2, sel, fSmall, sel ? Theme.Text : Theme.Muted);
            }
            else
                TextRenderer.DrawText(g, folder, fSmall, pr, sel ? Theme.Muted : Theme.Dim,
                    TextFormatFlags.Left | TextFormatFlags.Top | TextFormatFlags.SingleLine | TextFormatFlags.NoPrefix | TextFormatFlags.PathEllipsis | TextFormatFlags.NoPadding);
        }

        /// <summary>이름을 쓰되 찾은 낱말은 주황으로</summary>
        void DrawHighlighted(Graphics g, string text, Rectangle r, bool sel, Font font, Color baseColor)
        {
            const TextFormatFlags F = TextFormatFlags.NoPadding | TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine;
            var mark = new bool[text.Length];
            bool any = false;
            foreach (var t in hiTerms)
            {
                bool jamo = false; foreach (char c in t) if (c >= 'ㄱ' && c <= 'ㅎ') jamo = true;
                for (int at = Finder.IndexOfTerm(text, t, jamo), n = 0; at >= 0 && n < 20; n++)
                {
                    any = true; for (int i = at; i < at + t.Length && i < mark.Length; i++) mark[i] = true;
                    if (jamo || at + t.Length >= text.Length) break;
                    at = text.IndexOf(t, at + t.Length, StringComparison.OrdinalIgnoreCase);
                }
            }
            int full = TextRenderer.MeasureText(g, text, font, Size.Empty, F).Width;
            int y = r.Y + (r.Height - font.Height) / 2;
            if (!any || (full > r.Width && font == fName))
            {
                TextRenderer.DrawText(g, text, font, r, baseColor, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | F);
                return;
            }
            var old = g.Clip; g.SetClip(r);
            int x = r.X, i0 = 0;
            while (i0 < text.Length)
            {
                int i1 = i0; bool m = mark[i0];
                while (i1 < text.Length && mark[i1] == m) i1++;
                string part = text.Substring(i0, i1 - i0);
                int w = TextRenderer.MeasureText(g, part, font, Size.Empty, F).Width;
                if (x >= r.Right - S(4)) break;
                int room = r.Right - x;                 // TextRenderer 는 g.Clip 을 따르지 않는다 → 칸 폭으로 자른다
                if (m)
                    using (var hb = new SolidBrush(Color.FromArgb(sel ? 70 : 45, Theme.Orange)))
                        g.FillRectangle(hb, x - 1, y, Math.Min(w + 2, room), font.Height);
                TextRenderer.DrawText(g, part, font, new Rectangle(x, y, room, font.Height + S(2)), m ? Theme.Orange : baseColor, F | (w > room ? TextFormatFlags.EndEllipsis : 0));
                x += w; i0 = i1;
            }
            g.Clip = old;
        }

        public void ShowNear(Rectangle btn)
        {
            if (!Visible)
            {
                var wa = Screen.FromRectangle(btn).WorkingArea;
                int x = btn.Left + btn.Width / 2 > wa.Left + wa.Width / 2 ? btn.Left - Width - S(8) : btn.Right + S(8);
                int y = btn.Top + btn.Height / 2 - S(40);
                x = Math.Max(wa.Left, Math.Min(wa.Right - Width, x));
                y = Math.Max(wa.Top, Math.Min(wa.Bottom - Height, y));
                Location = new Point(x, y);
                Theme.ShowAnimated(this, S(10));
            }
            if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
            Activate();
            Native.SetForegroundWindow(Handle);
            box.Focus();
            box.SelectAll();
            if (shownVersion != app.Index.Version || shownQuery != box.Text) RunSearch();
        }

        public void SetQuery(string q) { box.Text = q; RunSearch(); }
        public void DemoPick(int n) { if (n < list.VirtualListSize) { list.SelectedIndices.Clear(); list.SelectedIndices.Add(n); list.Focus(); UpdatePreview(); } }
        /// <summary>시험 화면용: n번째 결과를 「연 것」으로 치고 다시 찾는다(체험 모드는 기록 파일에 쓰지 않음)</summary>
        public void DemoUse(int n)
        {
            if (resIndex == null || results.Length <= n) return;
            string p; lock (resIndex.Sync) p = resIndex.FullPath(results[n]);
            Usage.Hit(new[] { p, p }); RunSearch();
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (!reallyClose && e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); }
            app.Cfg.Set("w2", (int)(Width / k)); app.Cfg.Set("h2", (int)(Height / k));
            app.Cfg.Set("c0", (int)(list.Columns[0].Width / k)); app.Cfg.Set("c1", (int)(list.Columns[1].Width / k));
            base.OnFormClosing(e);
        }

        public new void Close() { reallyClose = true; base.Close(); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { Hide(); return true; }
            if (keyData == (Keys.Control | Keys.L) || keyData == (Keys.Control | Keys.F)) { box.Focus(); box.SelectAll(); return true; }
            if (keyData == Keys.F3) { TogglePreview(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        void SetBody(bool on)
        {
            bodyOn = on; app.Cfg.Set("body", on);
            bodyChip.On = on; bodyChip.Text = (on ? "✓ " : "") + "본문도 찾기"; bodyChip.Invalidate();
            RunSearch(); box.Focus();
        }

        void SetCat(int c, bool run = true)
        {
            cat = c;
            for (int i = 0; i < catButtons.Count; i++) { catButtons[i].On = i == c; catButtons[i].Invalidate(); }
            if (run) { RunSearch(); box.Focus(); }
        }

        // ── 찾기 ─────────────────────────────────────────
        DateTime lastTouch = DateTime.MinValue;
        int shownCat = -1;
        void Touch() { lastTouch = DateTime.Now; }
        /// <summary>시험용(TAE 업무 도구의 기록 모드에서만 채워짐)</summary>
        public static Action<string> Trace, OpenHook;
        void TraceList(bool keep)
        {
            if (Trace == null) return;
            var sb = new StringBuilder("search n=" + results.Length + " keep=" + keep + " sel=" + string.Join("|", SelectedPaths()));
            try
            {
                // 화면에 다 보이는 줄만 r0~r5 로(보던 자리를 지키느라 목록이 내려가 있을 수 있음)
                int k = 0;
                int start = list.TopItem != null ? list.TopItem.Index : 0;
                for (int r = start; r < results.Length && k < 6; r++)
                {
                    var rc = list.GetItemRect(r);
                    if (rc.Top < 0 || rc.Bottom > list.ClientSize.Height) continue;
                    var pt = list.PointToScreen(new Point(rc.X + rc.Width / 2, rc.Y + rc.Height / 2));
                    sb.Append(" r" + k + "=" + pt.X + "," + pt.Y + "," + PathAt(r)); k++;
                }
            }
            catch { }
            Trace(sb.ToString());
        }
        bool Busy()
        {
            if (!Visible || !list.IsHandleCreated) return false;
            if ((DateTime.Now - lastTouch).TotalSeconds < 3) return true;
            if (Control.MouseButtons != MouseButtons.None && list.ClientRectangle.Contains(list.PointToClient(Control.MousePosition))) return true;
            return list.ClientRectangle.Contains(list.PointToClient(Control.MousePosition));
        }

        string PathAt(int row) { if (resIndex == null || row < 0 || row >= results.Length) return null; lock (resIndex.Sync) return resIndex.FullPath(results[row]); }

        void RunSearch()
        {
            string q = box.Text;
            int c = cat, my = ++seq;
            var x = app.Index;
            int ver = x.Version;
            if (cts != null) cts.Cancel();
            var my_cts = cts = new System.Threading.CancellationTokenSource();
            bool body = bodyOn && c != Finder.CAT_DIR;
            var content = app.Content;
            Task.Factory.StartNew(() =>
            {
                int t; var r = Finder.Search(x, q, c, MAX, out t);
                var snips = new Dictionary<int, string>(); int nb = 0;
                string[] terms = q.Split(new[] { ' ', '\t', '　' }, StringSplitOptions.RemoveEmptyEntries);
                if (body && content != null && terms.Length > 0 && terms.All(s => s.Any(ch => ch < 'ㄱ' || ch > 'ㅎ')))
                {
                    var hits = content.Search(terms, p => c == 0 || Finder.CatOkFile(Path.GetFileName(p), c), MAX, my_cts.Token);
                    if (hits != null && hits.Count > 0)
                    {
                        var have = new HashSet<int>(r);
                        var add = new List<KeyValuePair<int, long>>();
                        lock (x.Sync)
                            foreach (var h in hits)
                            {
                                int par, i = x.FindPath(h.Path, out par);
                                if (i < 0 || have.Contains(i) || !x.Alive(i)) continue;
                                have.Add(i); snips[i] = h.Snip;
                                add.Add(new KeyValuePair<int, long>(i, ((long)Math.Min(h.Count, 999) << 50) + Math.Max(0, Math.Min((1L << 50) - 1, x.Time[i] >> 14))));
                            }
                        nb = add.Count;
                        // 본문에서 찾은 것: 이름에서 찾은 것 뒤에, 많이 나온 · 최근 문서 순
                        var tail = add.OrderByDescending(kv => kv.Value).Select(kv => kv.Key);
                        r = r.Concat(tail).Take(MAX).ToArray();
                        t += nb;
                    }
                }
                return new object[] { r, t, snips, nb };
            }).ContinueWith(task =>
            {
                if (my != seq) return;
                if (task.IsFaulted)
                {
                    // 3.19: 조용히 멈추지 않는다 — error.log 에 적고 아래 띠에 짧게 알림(MessageBox 쓰지 않음)
                    var err = task.Exception != null ? task.Exception.GetBaseException() : new Exception("알 수 없는 오류");
                    Bg.Tell("파일 찾기 검색", err);
                    FailNote();
                    return;
                }
                // 같은 검색어를 새로 고칠 때는 고른 줄 · 보던 자리를 그대로 둔다(맨 위로 튀지 않게)
                bool keep = q == shownQuery && c == shownCat && results.Length > 0;
                List<string> keepSel = keep ? SelectedPaths() : null;
                string keepTop = null, keepFocus = null;
                if (keep)
                {
                    try { if (list.TopItem != null) keepTop = PathAt(list.TopItem.Index); } catch { }
                    try { if (list.FocusedItem != null) keepFocus = PathAt(list.FocusedItem.Index); } catch { }
                }
                results = (int[])task.Result[0]; total = (int)task.Result[1]; resIndex = x; snipOf = (Dictionary<int, string>)task.Result[2]; bodyCount = (int)task.Result[3];
                shownVersion = ver; shownQuery = q; shownCat = c;
                hiTerms = q.Split(new[] { ' ', '\t', '　' }, StringSplitOptions.RemoveEmptyEntries);
                list.VirtualListSize = results.Length;
                list.SelectedIndices.Clear();
                if (keep)
                {
                    var want = new HashSet<string>(keepSel, StringComparer.OrdinalIgnoreCase);
                    int top = -1, foc = -1;
                    lock (x.Sync)
                        for (int r = 0; r < results.Length; r++)
                        {
                            string p = x.FullPath(results[r]);
                            if (want.Contains(p)) list.SelectedIndices.Add(r);
                            if (top < 0 && keepTop != null && string.Equals(p, keepTop, StringComparison.OrdinalIgnoreCase)) top = r;
                            if (foc < 0 && keepFocus != null && string.Equals(p, keepFocus, StringComparison.OrdinalIgnoreCase)) foc = r;
                        }
                    try { if (foc >= 0) list.FocusedItem = list.Items[foc]; } catch { }
                    try { if (top >= 0) list.TopItem = list.Items[top]; } catch { }
                }
                else if (results.Length > 0) { list.SelectedIndices.Add(0); list.EnsureVisible(0); }
                TraceList(keep);
                list.Invalidate();
                UpdateStatus();
                UpdatePreview();          // 가상 목록은 코드로 고른 것을 알려 주지 않을 때가 있어 직접 맞춘다
            }, TaskScheduler.FromCurrentSynchronizationContext());
        }

        void OnIndexChanged()
        {
            UpdateStatus();
            // 목록이 바뀌면(새 파일 · 다 훑음) 보이는 결과도 새로
            if (Visible && !debounce.Enabled && app.Index.Version != shownVersion) { debounce.Stop(); debounce.Start(); }
        }

        void UpdateStatus()
        {
            header.Invalidate();
            status.Invalidate();
            var x = app.Index;
            if (results.Length == 0)
            {
                if (app.Scanning && x.FileCount < 1000) empty.Text = "처음 한 번 컴퓨터 안의 파일 목록을 만드는 중입니다\n잠시만 기다려 주세요";
                else if (!string.IsNullOrWhiteSpace(box.Text)) empty.Text = "「" + box.Text.Trim() + "」 이(가) 들어간 " + (bodyOn ? "이름 · 문서 본문이" : "이름이") + " 없습니다\n" + (bodyOn ? "낱말을 줄이거나 초성으로 찾아 보세요" + (app.Content != null && app.Content.Busy ? "\n(문서 본문을 아직 읽는 중입니다)" : "") : "낱말을 줄이거나, [본문도 찾기]를 켜 보세요");
                else empty.Text = "찾을 파일 이름을 입력하세요";
                PlaceEmpty();
                empty.Visible = true;
            }
            else empty.Visible = false;
        }

        // ── 목록 칸 ──────────────────────────────────────
        void OnItem(object sender, RetrieveVirtualItemEventArgs e)
        {
            var x = resIndex;
            if (x == null || e.ItemIndex >= results.Length) { e.Item = new ListViewItem(new[] { "", "", "", "" }); return; }
            int i = results[e.ItemIndex];
            string name, folder, size = "", date, full;
            bool dir;
            long t;
            lock (x.Sync)
            {
                name = x.Name[i]; folder = x.FolderOf(i); full = x.FullPath(i);
                dir = (x.Flag[i] & FileIndex.DIR) != 0;
                if (!dir) size = SizeText(x.Size[i]);
                t = x.Time[i];
            }
            date = "";
            try { if (t > 0) date = DateTime.FromFileTimeUtc(t).ToLocalTime().ToString("yyyy-MM-dd HH:mm"); } catch { }
            var item = new ListViewItem(new[] { name, folder, size, date });
            DateTime? when = null;
            try { if (t > 0) when = DateTime.FromFileTimeUtc(t).ToLocalTime(); } catch { }
            string snip; snipOf.TryGetValue(i, out snip);
            item.Tag = new RowInfo { Dir = dir, When = when, Used = Usage.IsUsed(full), Snip = snip };
            e.Item = item;
        }

        static string SizeText(long b)
        {
            if (b < 1024) return b == 0 ? "0 KB" : "1 KB";
            if (b < 1024 * 1024) return (b / 1024.0).ToString("N0") + " KB";
            if (b < 1024L * 1024 * 1024) return (b / 1048576.0).ToString("N1") + " MB";
            return (b / 1073741824.0).ToString("N2") + " GB";
        }

        Bitmap IconFor(string name, bool dir)
        {
            string key;
            if (dir) key = "<dir>";
            else
            {
                int d = name.LastIndexOf('.');
                key = d < 0 ? "<none>" : name.Substring(d).ToLowerInvariant();
            }
            Bitmap bmp;
            if (iconOf.TryGetValue(key, out bmp)) return bmp;
            bmp = null;
            try
            {
                var info = new Native.SHFILEINFO();
                string q = dir ? "folder" : (key.StartsWith(".") ? "x" + key : "x");
                bool big = k > 1.2f;
                IntPtr r = Native.SHGetFileInfo(q, dir ? 0x10u : 0x80u, ref info, (uint)System.Runtime.InteropServices.Marshal.SizeOf(info),
                    0x100 /*ICON*/ | (big ? 0u : 0x1u) /*SMALL*/ | 0x10 /*USEFILEATTRIBUTES*/);
                if (r != IntPtr.Zero && info.hIcon != IntPtr.Zero)
                {
                    using (var ic = Icon.FromHandle(info.hIcon)) bmp = ic.ToBitmap();
                    Native.DestroyIcon(info.hIcon);
                }
            }
            catch { }
            iconOf[key] = bmp;
            return bmp;
        }

        // ── 열기 · 복사 · 끌어 놓기 ───────────────────────
        List<string> SelectedPaths()
        {
            var paths = new List<string>();
            var x = resIndex;
            if (x == null) return paths;
            foreach (int s in list.SelectedIndices)
                if (s < results.Length) lock (x.Sync) paths.Add(x.FullPath(results[s]));
            return paths;
        }

        void OpenSelected(bool folder) { OpenSelected(folder, false); }
        void OpenSelected(bool folder, bool byMouse)
        {
            var paths = SelectedPaths();
            // 아무것도 안 골랐을 때 맨 위 결과를 여는 것은 검색칸에서 Enter 를 눌렀을 때만
            if (paths.Count == 0 && !byMouse && results.Length > 0 && resIndex != null) lock (resIndex.Sync) paths.Add(resIndex.FullPath(results[0]));
            if (paths.Count > 5 && MessageBox.Show(paths.Count + "개를 한꺼번에 열까요?", App.Title, MessageBoxButtons.YesNo) != DialogResult.Yes) return;
            foreach (var p in paths)
            {
                try
                {
                    if (File.Exists(p) || Directory.Exists(p)) Usage.Hit(new[] { p });
                    if (folder) Process.Start("explorer.exe", "/select,\"" + p + "\"");
                    else if (!File.Exists(p) && !Directory.Exists(p)) MessageBox.Show("파일이 없습니다. 옮겨졌거나 지워졌을 수 있습니다.\n\n" + p, App.Title);
                    else if (OpenHook != null) OpenHook(p);
                    else Process.Start(new ProcessStartInfo(p) { UseShellExecute = true });
                }
                catch (Exception ex) { MessageBox.Show("열지 못했습니다.\n" + p + "\n\n" + ex.Message, App.Title); }
            }
        }

        // ── 미리보기 ─────────────────────────────────────
        void TogglePreview()
        {
            pvOn = !pvOn; app.Cfg.Set("preview", pvOn ? 1 : 0);
            FitPreview(); status.Invalidate();
            Note(pvOn ? "미리보기를 켰습니다 (F3 으로 끄기)" : "미리보기를 껐습니다 (F3 으로 켜기)");
        }
        /// <summary>창이 좁으면 미리보기를 숨겨 목록을 지킨다</summary>
        void FitPreview()
        {
            if (preview == null) return;
            bool show = pvOn && ClientSize.Width >= S(760);
            preview.Width = Math.Max(S(280), Math.Min(S(400), (int)(ClientSize.Width * 0.32)));
            if (preview.Visible != show) { preview.Visible = show; if (show) UpdatePreview(); }
        }
        void UpdatePreview()
        {
            if (preview == null || !preview.Visible) return;
            int n = list.SelectedIndices.Count;
            string p = null;
            if (n == 1) { var ps = SelectedPaths(); if (ps.Count == 1) p = ps[0]; }
            preview.Display(p, n);
        }
        public string PreviewPathForTest { get { return preview != null && preview.Visible ? "on" : "off"; } }

        void CopyFiles()
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            var sc = new StringCollection();
            foreach (var p in paths) sc.Add(p);
            Usage.Hit(paths);
            try { Clipboard.SetFileDropList(sc); Note(paths.Count + "개를 복사했습니다. 카톡 · 메일 · 폴더에서 Ctrl + V 로 붙여 넣으세요."); } catch { }
        }

        void CopyPath()
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            try { Clipboard.SetText(string.Join(Environment.NewLine, paths)); Note("경로를 복사했습니다."); } catch { }
        }

        void OnDrag(object sender, ItemDragEventArgs e)
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            if (list.DoDragDrop(new DataObject(DataFormats.FileDrop, paths.ToArray()), DragDropEffects.Copy) != DragDropEffects.None) Usage.Hit(paths);
        }

        // ── 글쇠 ─────────────────────────────────────────
        void OnBoxKey(object sender, KeyEventArgs e)
        {
            if (e.Control && e.KeyCode == Keys.B) { SetBody(!bodyOn); e.Handled = true; e.SuppressKeyPress = true; return; }
            if (e.KeyCode == Keys.Down || e.KeyCode == Keys.PageDown)
            {
                if (results.Length > 0)
                {
                    list.Focus();
                    int at = Math.Min(results.Length - 1, list.SelectedIndices.Count > 0 && list.SelectedIndices[0] == 0 ? 1 : 0);
                    list.SelectedIndices.Clear(); list.SelectedIndices.Add(at);
                    list.FocusedItem = list.Items[at];
                    list.EnsureVisible(at);
                }
                e.Handled = true; e.SuppressKeyPress = true;
            }
            else if (e.KeyCode == Keys.Enter)
            {
                debounce.Stop();
                OpenSelected(e.Control);
                e.Handled = true; e.SuppressKeyPress = true;
            }
        }

        void OnListKey(object sender, KeyEventArgs e)
        {
            if (e.KeyCode == Keys.Enter) { OpenSelected(e.Control); e.Handled = true; e.SuppressKeyPress = true; }
            else if (e.KeyCode == Keys.C && e.Control) { CopyFiles(); e.Handled = true; }
            else if (e.KeyCode == Keys.Up && list.SelectedIndices.Count > 0 && list.SelectedIndices[0] == 0) { box.Focus(); e.Handled = true; }
            else if (e.KeyCode == Keys.Back) { box.Focus(); if (box.Text.Length > 0) { box.Text = box.Text.Substring(0, box.Text.Length - 1); box.SelectionStart = box.Text.Length; } e.Handled = true; }
        }
    }
}
