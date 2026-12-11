// 검색창: 글자를 넣는 즉시 결과가 뜨고, 두 번 누르면 열림
using System;
using System.Collections.Generic;
using System.Collections.Specialized;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace QuickFind
{
    class SearchForm : Form
    {
        const int MAX = 3000;
        readonly App app;
        readonly TextBox box = new TextBox();
        readonly ListView list = new ListView();
        readonly Label status = new Label();
        readonly FlowLayoutPanel cats = new FlowLayoutPanel();
        readonly List<CheckBox> catButtons = new List<CheckBox>();
        readonly Timer debounce = new Timer();
        readonly ImageList icons = new ImageList();
        readonly Dictionary<string, int> iconOf = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase);
        readonly ContextMenuStrip itemMenu = new ContextMenuStrip();
        int cat;
        int[] results = new int[0];
        FileIndex resIndex;
        int total, seq, shownVersion = -1;
        string shownQuery;
        bool reallyClose;
        float k = 1f;

        public SearchForm(App app)
        {
            this.app = app;
            Text = App.Title;
            Font = new Font("Malgun Gothic", 10f);
            BackColor = Color.White;
            StartPosition = FormStartPosition.Manual;
            KeyPreview = true;
            ShowInTaskbar = true;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            using (var g = CreateGraphics()) k = g.DpiX / 96f;
            Size = new Size(S(app.Cfg.GetInt("w", 760)), S(app.Cfg.GetInt("h", 520)));
            MinimumSize = new Size(S(460), S(300));

            // 위: 찾는 칸
            var top = new Panel { Dock = DockStyle.Top, Height = S(52), Padding = new Padding(S(12), S(10), S(12), S(4)), BackColor = Color.White };
            box.Font = new Font("Malgun Gothic", 13f);
            box.Dock = DockStyle.Fill;
            box.BorderStyle = BorderStyle.FixedSingle;
            top.Controls.Add(box);

            // 종류 단추
            cats.Dock = DockStyle.Top;
            cats.Height = S(38);
            cats.Padding = new Padding(S(10), S(2), S(10), S(2));
            cats.WrapContents = false;
            cats.AutoScroll = false;
            for (int i = 0; i < Finder.CatNames.Length; i++)
            {
                var b = new CheckBox
                {
                    Appearance = Appearance.Button, Text = Finder.CatNames[i], AutoSize = true, Tag = i,
                    FlatStyle = FlatStyle.Flat, Margin = new Padding(S(2), S(2), S(2), S(2)), Cursor = Cursors.Hand,
                    TextAlign = ContentAlignment.MiddleCenter, MinimumSize = new Size(S(44), S(28))
                };
                b.FlatAppearance.BorderColor = Color.FromArgb(200, 206, 214);
                b.FlatAppearance.CheckedBackColor = FloatButton.Navy;
                b.Click += (s, e) => SetCat((int)((CheckBox)s).Tag);
                catButtons.Add(b);
                cats.Controls.Add(b);
            }

            // 결과 목록
            list.Dock = DockStyle.Fill;
            list.View = View.Details;
            list.FullRowSelect = true;
            list.HideSelection = false;
            list.VirtualMode = true;
            list.BorderStyle = BorderStyle.None;
            list.HeaderStyle = ColumnHeaderStyle.Nonclickable;
            list.Columns.Add("이름", S(app.Cfg.GetInt("c0", 260)));
            list.Columns.Add("위치", S(app.Cfg.GetInt("c1", 300)));
            list.Columns.Add("크기", S(80), HorizontalAlignment.Right);
            list.Columns.Add("수정한 날", S(130));
            icons.ColorDepth = ColorDepth.Depth32Bit;
            icons.ImageSize = new Size(S(16), S(16));
            list.SmallImageList = icons;
            list.RetrieveVirtualItem += OnItem;
            list.DoubleClick += (s, e) => OpenSelected(false);
            list.KeyDown += OnListKey;
            list.ItemDrag += OnDrag;
            list.MouseUp += (s, e) => { if (e.Button == MouseButtons.Right && list.SelectedIndices.Count > 0) itemMenu.Show(list, e.Location); };

            itemMenu.Font = Font;
            itemMenu.Items.Add("열기   (Enter)", null, (s, e) => OpenSelected(false));
            itemMenu.Items.Add("들어 있는 폴더 열기   (Ctrl + Enter)", null, (s, e) => OpenSelected(true));
            itemMenu.Items.Add(new ToolStripSeparator());
            itemMenu.Items.Add("파일 복사 — 카톡 · 메일에 붙여넣기   (Ctrl + C)", null, (s, e) => CopyFiles());
            itemMenu.Items.Add("경로 복사", null, (s, e) => CopyPath());

            // 아래: 상태 줄
            status.Dock = DockStyle.Bottom;
            status.Height = S(28);
            status.Padding = new Padding(S(12), 0, S(12), 0);
            status.TextAlign = ContentAlignment.MiddleLeft;
            status.ForeColor = Color.FromArgb(80, 88, 100);
            status.BackColor = Color.FromArgb(244, 246, 249);

            var line = new Panel { Dock = DockStyle.Top, Height = 1, BackColor = Color.FromArgb(225, 229, 235) };
            Controls.Add(list);
            Controls.Add(line);
            Controls.Add(cats);
            Controls.Add(top);
            Controls.Add(status);

            debounce.Interval = 120;
            debounce.Tick += (s, e) => { debounce.Stop(); RunSearch(); };
            box.TextChanged += (s, e) => { debounce.Stop(); debounce.Start(); };
            box.KeyDown += OnBoxKey;
            app.Changed += OnIndexChanged;
            SetCat(0, false);
        }

        int S(int v) { return (int)Math.Round(v * k); }

        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            Native.SendMessage(box.Handle, 0x1501 /*EM_SETCUEBANNER*/, (IntPtr)1, "파일 이름 입력 · 초성도 됩니다 (예: ㄷㄹ 계획)");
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
                Show();
            }
            if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
            Activate();
            Native.SetForegroundWindow(Handle);
            box.Focus();
            box.SelectAll();
            if (shownVersion != app.Index.Version || shownQuery != box.Text) RunSearch();
        }

        public void SetQuery(string q) { box.Text = q; RunSearch(); }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (!reallyClose && e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); }
            app.Cfg.Set("w", (int)(Width / k)); app.Cfg.Set("h", (int)(Height / k));
            app.Cfg.Set("c0", (int)(list.Columns[0].Width / k)); app.Cfg.Set("c1", (int)(list.Columns[1].Width / k));
            base.OnFormClosing(e);
        }

        public new void Close() { reallyClose = true; base.Close(); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { Hide(); return true; }
            if (keyData == (Keys.Control | Keys.L) || keyData == (Keys.Control | Keys.F)) { box.Focus(); box.SelectAll(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        void SetCat(int c, bool run = true)
        {
            cat = c;
            for (int i = 0; i < catButtons.Count; i++)
            {
                catButtons[i].Checked = i == c;
                catButtons[i].ForeColor = i == c ? Color.White : Color.FromArgb(40, 48, 60);
                catButtons[i].BackColor = i == c ? FloatButton.Navy : Color.White;
            }
            if (run) { RunSearch(); box.Focus(); }
        }

        // ── 찾기 ─────────────────────────────────────────
        void RunSearch()
        {
            string q = box.Text;
            int c = cat, my = ++seq;
            var x = app.Index;
            int ver = x.Version;
            Task.Factory.StartNew(() =>
            {
                int t; var r = Finder.Search(x, q, c, MAX, out t);
                return new object[] { r, t };
            }).ContinueWith(task =>
            {
                if (my != seq || task.IsFaulted) return;
                results = (int[])task.Result[0]; total = (int)task.Result[1]; resIndex = x;
                shownVersion = ver; shownQuery = q;
                list.VirtualListSize = results.Length;
                list.SelectedIndices.Clear();
                if (results.Length > 0) { list.SelectedIndices.Add(0); list.EnsureVisible(0); }
                list.Invalidate();
                UpdateStatus();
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
            var x = app.Index;
            string s;
            if (string.IsNullOrWhiteSpace(box.Text))
                s = "최근 수정한 " + (cat == Finder.CAT_DIR ? "폴더" : "파일") + " " + Math.Min(total, MAX).ToString("N0") + "개";
            else
                s = "찾은 것 " + total.ToString("N0") + "개" + (total > MAX ? " (위에서 " + MAX.ToString("N0") + "개만 보임 — 낱말을 더 넣어 보세요)" : "");
            if (app.Scanning)
                s += "   ·   " + (x.Count == 0 || x.Version < 50 ? "처음 한 번 " : "") + "파일 목록을 만드는 중… " + app.ScanCount.ToString("N0") + "개";
            else
                s += "   ·   전체 파일 " + x.FileCount.ToString("N0") + "개";
            status.Text = s;
        }

        // ── 목록 칸 ──────────────────────────────────────
        void OnItem(object sender, RetrieveVirtualItemEventArgs e)
        {
            var x = resIndex;
            if (x == null || e.ItemIndex >= results.Length) { e.Item = new ListViewItem(new[] { "", "", "", "" }); return; }
            int i = results[e.ItemIndex];
            string name, folder, size = "", date;
            bool dir;
            long t;
            lock (x.Sync)
            {
                name = x.Name[i]; folder = x.FolderOf(i);
                dir = (x.Flag[i] & FileIndex.DIR) != 0;
                if (!dir) size = SizeText(x.Size[i]);
                t = x.Time[i];
            }
            date = "";
            try { if (t > 0) date = DateTime.FromFileTimeUtc(t).ToLocalTime().ToString("yyyy-MM-dd HH:mm"); } catch { }
            var item = new ListViewItem(new[] { name, folder, size, date });
            item.ImageIndex = IconFor(name, dir);
            e.Item = item;
        }

        static string SizeText(long b)
        {
            if (b < 1024) return b == 0 ? "0 KB" : "1 KB";
            if (b < 1024 * 1024) return (b / 1024.0).ToString("N0") + " KB";
            if (b < 1024L * 1024 * 1024) return (b / 1048576.0).ToString("N1") + " MB";
            return (b / 1073741824.0).ToString("N2") + " GB";
        }

        int IconFor(string name, bool dir)
        {
            string key;
            if (dir) key = "<dir>";
            else
            {
                int d = name.LastIndexOf('.');
                key = d < 0 ? "<none>" : name.Substring(d).ToLowerInvariant();
                if (key == ".exe" || key == ".lnk" || key == ".ico" || key == ".url") key = key + "#";
            }
            int idx;
            if (iconOf.TryGetValue(key, out idx)) return idx;
            idx = -1;
            try
            {
                var info = new Native.SHFILEINFO();
                string q = dir ? "folder" : (key.StartsWith(".") ? "x" + key.TrimEnd('#') : "x");
                IntPtr r = Native.SHGetFileInfo(q, dir ? 0x10u : 0x80u, ref info, (uint)System.Runtime.InteropServices.Marshal.SizeOf(info),
                    0x100 /*ICON*/ | 0x1 /*SMALL*/ | 0x10 /*USEFILEATTRIBUTES*/);
                if (r != IntPtr.Zero && info.hIcon != IntPtr.Zero)
                {
                    using (var ic = Icon.FromHandle(info.hIcon)) icons.Images.Add(ic.ToBitmap());
                    Native.DestroyIcon(info.hIcon);
                    idx = icons.Images.Count - 1;
                }
            }
            catch { }
            iconOf[key] = idx;
            return idx;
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

        void OpenSelected(bool folder)
        {
            var paths = SelectedPaths();
            if (paths.Count == 0 && results.Length > 0 && resIndex != null) lock (resIndex.Sync) paths.Add(resIndex.FullPath(results[0]));
            if (paths.Count > 5 && MessageBox.Show(paths.Count + "개를 한꺼번에 열까요?", App.Title, MessageBoxButtons.YesNo) != DialogResult.Yes) return;
            foreach (var p in paths)
            {
                try
                {
                    if (folder) Process.Start("explorer.exe", "/select,\"" + p + "\"");
                    else if (!File.Exists(p) && !Directory.Exists(p)) MessageBox.Show("파일이 없습니다. 옮겨졌거나 지워졌을 수 있습니다.\n\n" + p, App.Title);
                    else Process.Start(new ProcessStartInfo(p) { UseShellExecute = true });
                }
                catch (Exception ex) { MessageBox.Show("열지 못했습니다.\n" + p + "\n\n" + ex.Message, App.Title); }
            }
        }

        void CopyFiles()
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            var sc = new StringCollection();
            foreach (var p in paths) sc.Add(p);
            try { Clipboard.SetFileDropList(sc); status.Text = paths.Count + "개를 복사했습니다. 카톡 · 메일 · 폴더에서 Ctrl + V 로 붙여 넣으세요."; } catch { }
        }

        void CopyPath()
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            try { Clipboard.SetText(string.Join(Environment.NewLine, paths)); status.Text = "경로를 복사했습니다."; } catch { }
        }

        void OnDrag(object sender, ItemDragEventArgs e)
        {
            var paths = SelectedPaths();
            if (paths.Count == 0) return;
            list.DoDragDrop(new DataObject(DataFormats.FileDrop, paths.ToArray()), DragDropEffects.Copy);
        }

        // ── 글쇠 ─────────────────────────────────────────
        void OnBoxKey(object sender, KeyEventArgs e)
        {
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
