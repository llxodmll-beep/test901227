// 결재 전 점검 창: 파일을 끌어다 놓거나 복사한 글을 점검한다. 고쳐서 저장하면 자동으로 다시 점검.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Linq;
using System.Windows.Forms;
using Theme = QuickFind.Theme;

namespace TaeTools
{
    class CheckForm : ToolForm
    {
        static readonly Color[] LvColor = { Theme.Hex("FF5A5F"), Theme.Hex("FFB547"), Theme.Hex("5FD4FF") };
        readonly TBtn bOpen, bClip, bAgain, bCopy;
        readonly List<QuickFind.Chip> chips = new List<QuickFind.Chip>();
        readonly ListBox list = new ListBox();
        readonly Label status = new Label();
        readonly Timer reTimer = new Timer { Interval = 900 };
        FileSystemWatcher watcher;
        List<Finding> all = new List<Finding>(), shown = new List<Finding>();
        List<string> paras;
        string file, sourceName;
        int filter = -1, hoverIdx = -1;
        DateTime checkedAt;
        readonly Font fKind, fMsg, fCtx, fPill, fBig;
        public static string HotkeyText = "Ctrl + Alt + K";

        public CheckForm() : base("결재 전 점검", 900, 640)
        {
            fKind = new Font("Malgun Gothic", 10f, FontStyle.Bold); fMsg = new Font("Malgun Gothic", 10f); fCtx = new Font("Malgun Gothic", 9.5f);
            fPill = new Font("Malgun Gothic", 8.5f, FontStyle.Bold); fBig = new Font("Malgun Gothic", 13f, FontStyle.Bold);
            bOpen = new TBtn("파일 열기", true); bClip = new TBtn("복사한 글 점검  Ctrl+V"); bAgain = new TBtn("다시 점검"); bCopy = new TBtn("결과 복사");
            foreach (var b in new[] { bOpen, bClip, bAgain, bCopy }) Controls.Add(b);
            bOpen.Click += (s, e) => OpenFile();
            bClip.Click += (s, e) => CheckClipboard();
            bAgain.Click += (s, e) => Recheck();
            bCopy.Click += (s, e) => { if (all.Count == 0 && paras == null) return; Paster.SetClip(Checker.Report(sourceName, shown, paras == null ? 0 : paras.Count)); Status("점검 결과를 복사했습니다(메신저 · 메일에 붙일 수 있음)."); };
            string[] names = { "전체", "꼭 고칠 것", "확인", "권고" };
            for (int i = 0; i < 4; i++)
            {
                var ch = new QuickFind.Chip(names[i]) { Font = fSmall, On = i == 0, Tag = i - 1, Visible = false };
                ch.Click += (s, e) => { filter = (int)((Control)s).Tag; foreach (var x in chips) { x.On = x == s; x.Invalidate(); } Show_(); };
                chips.Add(ch); Controls.Add(ch);
            }
            list.DrawMode = DrawMode.OwnerDrawFixed; list.ItemHeight = S(78);
            list.BorderStyle = BorderStyle.None; list.BackColor = Theme.Bg; list.IntegralHeight = false; list.Visible = false;
            list.DrawItem += DrawItem;
            list.MouseMove += (s, e) => { int i = list.IndexFromPoint(e.Location); if (i != hoverIdx) { int o = hoverIdx; hoverIdx = i; Inv(o); Inv(i); list.Cursor = i >= 0 ? Cursors.Hand : Cursors.Default; } };
            list.MouseLeave += (s, e) => { int o = hoverIdx; hoverIdx = -1; Inv(o); };
            list.MouseClick += (s, e) => CopyHit();
            list.KeyDown += (s, e) => { if (e.KeyCode == Keys.Enter || e.KeyCode == Keys.C && e.Control) { CopyHit(); e.Handled = true; } };
            Controls.Add(list);
            status.ForeColor = Theme.Dim; status.BackColor = Theme.Bg; status.Font = fSmall; status.AutoEllipsis = true;
            Controls.Add(status);
            AllowDrop = true;
            DragEnter += (s, e) => { e.Effect = e.Data.GetDataPresent(DataFormats.FileDrop) || e.Data.GetDataPresent(DataFormats.UnicodeText) ? DragDropEffects.Copy : DragDropEffects.None; };
            DragDrop += (s, e) =>
            {
                var files = e.Data.GetData(DataFormats.FileDrop) as string[];
                if (files != null && files.Length > 0) { CheckFile(files[0]); return; }
                var t = e.Data.GetData(DataFormats.UnicodeText) as string;
                if (!string.IsNullOrEmpty(t)) CheckText(t, "끌어다 놓은 글");
            };
            reTimer.Tick += (s, e) => { reTimer.Stop(); if (file != null && File.Exists(file)) { CheckFile(file, true); } };
            Resize += (s, e) => DoLayout();
            DoLayout();
        }

        void Inv(int i) { if (i >= 0 && i < list.Items.Count) list.Invalidate(list.GetItemRectangle(i)); }

        bool HasResult { get { return paras != null; } }

        void DoLayout()
        {
            int m = S(20), y = S(58);
            int x = m;
            foreach (var b in new[] { bOpen, bClip })
            {
                var sz = b.Measure(); b.Bounds = new Rectangle(x, y, sz.Width + S(6), sz.Height); x += sz.Width + S(14);
            }
            int rx = ClientSize.Width - m;
            foreach (var b in new[] { bCopy, bAgain })
            {
                var sz = b.Measure(); b.Bounds = new Rectangle(rx - sz.Width, y, sz.Width, sz.Height); rx -= sz.Width + S(8);
                b.Visible = HasResult;
            }
            bAgain.Visible = HasResult && file != null;
            if (!bAgain.Visible) bCopy.Left = ClientSize.Width - m - bCopy.Width;
            y += bOpen.Height + S(66);
            x = m;
            foreach (var ch in chips) { var sz = ch.Measure(); ch.Bounds = new Rectangle(x, y, sz.Width + S(4), sz.Height); x += sz.Width + S(10); ch.Visible = HasResult; }
            y += chips[0].Height + S(10);
            list.Bounds = new Rectangle(m, y, ClientSize.Width - m * 2, ClientSize.Height - y - S(58));
            list.Visible = HasResult;
            status.Bounds = new Rectangle(m, ClientSize.Height - S(50), ClientSize.Width - m * 2, S(20));
            Invalidate();
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            DrawHeader(g, "결재 전 점검", HotkeyText + " · 날짜 · 요일, 빈칸, 번호, 합계, 맞춤법 일부", S(20), S(16));
            int m = S(20);
            // 아래 안내(늘)
            TextRenderer.DrawText(g, "규칙으로 찾는 기계 점검입니다. 내용 · 근거 · 숫자가 맞는지는 보지 못합니다.", fSmall,
                new Rectangle(m, ClientSize.Height - S(28), ClientSize.Width - m * 2, S(20)), Theme.Dim, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
            if (!HasResult)
            {
                var r = new RectangleF(m, bOpen.Bottom + S(22), ClientSize.Width - m * 2, ClientSize.Height - bOpen.Bottom - S(22) - S(66));
                using (var p = Theme.Round(r, S(16)))
                {
                    using (var b = new SolidBrush(Theme.Mix(Theme.Bg, Theme.Surface, 0.5f))) g.FillPath(b, p);
                    using (var pen = new Pen(Theme.Line, 1.6f * k) { DashStyle = DashStyle.Dash }) g.DrawPath(pen, p);
                }
                var c = new Rectangle((int)r.X, (int)(r.Y + r.Height / 2 - S(74)), (int)r.Width, S(36));
                TextRenderer.DrawText(g, "한글(hwpx) · 워드(docx) · 텍스트 파일을 여기에 끌어다 놓으세요", fBig, c, Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
                string[] lines = {
                    "예전 한글 파일(hwp)은 한글에서 본문을 Ctrl + A → Ctrl + C 한 뒤 [복사한 글 점검]",
                    "고쳐서 저장하면 자동으로 다시 점검합니다(창을 열어 두세요).",
                    "점검: 날짜와 요일 · 없는 날짜 · 기간 순서 · 빈칸(○○, 확인 필요) · 항목 번호 · 괄호 짝",
                    "합계(총 30명(…)) · 숫자 쉼표 · 개인정보 · 자주 틀리는 맞춤법 · 공문 날짜/시각 표기 · 「끝.」" };
                for (int i = 0; i < lines.Length; i++)
                    TextRenderer.DrawText(g, lines[i], fSmall, new Rectangle(c.X, c.Bottom + S(14) + i * S(24), c.Width, S(22)), i < 2 ? Theme.Muted : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.NoPadding);
                return;
            }
            // 결과 요약
            int y = bOpen.Bottom + S(16);
            string name = sourceName ?? "";
            TextRenderer.DrawText(g, name, fBig, new Rectangle(m, y, ClientSize.Width - m * 2 - S(10), S(28)), Theme.Text, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis | TextFormatFlags.PathEllipsis);
            int n0 = all.Count(f => f.Level == 0), n1 = all.Count(f => f.Level == 1), n2 = all.Count(f => f.Level == 2);
            string sum = all.Count == 0 ? "찾은 것이 없습니다 ✓  (문단 " + paras.Count + "개를 봤습니다)"
                : "꼭 고칠 것 " + n0 + "  ·  확인 " + n1 + "  ·  권고 " + n2 + "     문단 " + paras.Count + "개 · " + checkedAt.ToString("HH:mm:ss") + " 점검" + (file != null ? " · 저장하면 다시 점검" : "");
            TextRenderer.DrawText(g, sum, fSmall, new Point(m, y + S(30)), all.Count == 0 ? Theme.Cyan : (n0 > 0 ? LvColor[0] : Theme.Muted), TextFormatFlags.NoPadding);
            if (all.Count == 0)
            {
                var r = new Rectangle(m, list.Top, list.Width, S(80));
                TextRenderer.DrawText(g, "규칙으로 찾을 수 있는 실수는 없었습니다. 내용 · 숫자의 근거는 따로 확인하세요.", fMsg, r, Theme.Muted, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            }
        }

        void DrawItem(object sender, DrawItemEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var b = new SolidBrush(Theme.Bg)) g.FillRectangle(b, e.Bounds);
            if (e.Index < 0 || e.Index >= shown.Count) return;
            var f = shown[e.Index];
            bool sel = (e.State & DrawItemState.Selected) != 0, hot = e.Index == hoverIdx;
            var r = new RectangleF(e.Bounds.X + S(1), e.Bounds.Y + S(3), e.Bounds.Width - S(4), e.Bounds.Height - S(6));
            using (var p = Theme.Round(r, S(10)))
            {
                using (var b = new SolidBrush(sel ? Theme.Sel : hot ? Theme.Mix(Theme.Surface, Theme.Sel, 0.4f) : Theme.Surface)) g.FillPath(b, p);
                if (sel) using (var pen = new Pen(Color.FromArgb(140, Theme.Cyan))) g.DrawPath(pen, p);
            }
            var c = LvColor[f.Level];
            using (var b = new SolidBrush(c)) g.FillRectangle(b, r.X + S(1), r.Y + S(10), S(4), r.Height - S(20));
            int x = (int)r.X + S(16), y = (int)r.Y + S(8);
            // 등급 알약 + 종류
            string pill = Checker.LevelNames[f.Level];
            var ps = TextRenderer.MeasureText(g, pill, fPill, Size.Empty, TextFormatFlags.NoPadding);
            var pr = new RectangleF(x, y + S(1), ps.Width + S(14), S(20));
            using (var p = Theme.Round(pr, pr.Height / 2)) using (var b = new SolidBrush(Color.FromArgb(48, c))) g.FillPath(b, p);
            TextRenderer.DrawText(g, pill, fPill, Rectangle.Round(pr), c, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            int kx = (int)pr.Right + S(10);
            TextRenderer.DrawText(g, f.Kind, fKind, new Point(kx, y + S(1)), Theme.Text, TextFormatFlags.NoPadding);
            int kw = TextRenderer.MeasureText(g, f.Kind, fKind, Size.Empty, TextFormatFlags.NoPadding).Width;
            string msg = f.Message + (string.IsNullOrEmpty(f.Fix) ? "" : "   →  " + f.Fix);
            TextRenderer.DrawText(g, msg, fMsg, new Rectangle(kx + kw + S(12), y + S(1), (int)r.Right - (kx + kw + S(12)) - S(12), S(22)), Theme.Muted, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis | TextFormatFlags.SingleLine);
            // 본문(찾은 글은 주황)
            int cy = y + S(30), cx = x, right = (int)r.Right - S(70);
            string ctx = f.Context ?? "";
            int hs = Math.Max(0, Math.Min(f.HitStart, ctx.Length));
            int hl = string.IsNullOrEmpty(f.Hit) ? 0 : Math.Min(ctx.Length - hs, Math.Max(f.Hit.Length, 0));
            if (hl > 0 && ctx.Substring(hs).TrimStart().StartsWith(f.Hit)) { int ws = ctx.Substring(hs).Length - ctx.Substring(hs).TrimStart().Length; hs += ws; }
            var parts = new[] { Tuple.Create(ctx.Substring(0, hs), Theme.Dim), Tuple.Create(ctx.Substring(hs, Math.Min(hl, ctx.Length - hs)), Theme.Orange), Tuple.Create(ctx.Substring(Math.Min(ctx.Length, hs + hl)), Theme.Dim) };
            foreach (var pt in parts)
            {
                if (pt.Item1.Length == 0 || cx >= right) continue;
                int w = TextRenderer.MeasureText(g, pt.Item1, fCtx, Size.Empty, TextFormatFlags.NoPadding).Width;
                TextRenderer.DrawText(g, pt.Item1, fCtx, new Rectangle(cx, cy, right - cx, S(22)), pt.Item2, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis | TextFormatFlags.SingleLine);
                cx += w;
            }
            string para = (f.Para + 1) + "번째 문단";
            TextRenderer.DrawText(g, hot || sel ? "눌러서 복사" : para, fSmall, new Rectangle((int)r.Right - S(130), cy, S(118), S(22)), hot || sel ? Theme.Cyan : Theme.Dim, TextFormatFlags.Right | TextFormatFlags.NoPadding);
        }

        void Show_()
        {
            shown = filter < 0 ? all : all.Where(f => f.Level == filter).ToList();
            list.BeginUpdate(); list.Items.Clear();
            foreach (var f in shown) list.Items.Add(f.Kind);
            list.EndUpdate();
            string[] names = { "전체", "꼭 고칠 것", "확인", "권고" };
            for (int i = 0; i < 4; i++) chips[i].Text = names[i] + " " + (i == 0 ? all.Count : all.Count(f => f.Level == i - 1));
            DoLayout();
        }

        void CopyHit()
        {
            int i = list.SelectedIndex;
            if (i < 0 || i >= shown.Count) return;
            var f = shown[i];
            string hit = f.Hit;
            if (string.IsNullOrEmpty(hit)) return;
            if (Paster.SetClip(hit)) Status("「" + (hit.Length > 30 ? hit.Substring(0, 30) + "…" : hit) + "」 복사 — 한글에서 Ctrl + F (찾기) → Ctrl + V 로 그 자리를 찾을 수 있습니다.");
        }

        void Status(string s) { status.Text = s; status.ForeColor = Theme.Muted; }

        // ── 점검 ─────────────────────────────────────────
        void OpenFile()
        {
            using (var d = new OpenFileDialog { Filter = "문서 (*.hwpx;*.docx;*.txt)|*.hwpx;*.docx;*.txt|모든 파일|*.*" })
                if (d.ShowDialog(this) == DialogResult.OK) CheckFile(d.FileName);
        }

        public void CheckFile(string path, bool auto = false)
        {
            try
            {
                Cursor = Cursors.WaitCursor;
                var p = Checker.Extract(path);
                if (!auto || file != path) Watch(path);
                file = path; sourceName = Path.GetFileName(path);
                Run(p);
                Status(auto ? "저장한 내용으로 다시 점검했습니다(" + DateTime.Now.ToString("HH:mm:ss") + ")." : "점검했습니다. 항목을 누르면 그 글이 복사되어 한글에서 찾기(Ctrl + F)로 바로 갈 수 있습니다.");
            }
            catch (IOException) when (auto) { reTimer.Start(); }   // 한글이 아직 쓰는 중 — 조금 뒤 다시
            catch (Exception ex)
            {
                if (auto) { Status("다시 읽지 못했습니다: " + ex.Message); return; }
                MessageBox.Show(this, ex.Message, "결재 전 점검", MessageBoxButtons.OK, MessageBoxIcon.Information);
            }
            finally { Cursor = Cursors.Default; }
        }

        public void CheckClipboard()
        {
            string t = Paster.GetClipText();
            if (string.IsNullOrWhiteSpace(t)) { MessageBox.Show(this, "복사해 둔 글이 없습니다.\n\n한글에서 본문을 Ctrl + A(모두 선택) → Ctrl + C(복사)한 뒤 다시 누르세요.", "결재 전 점검"); return; }
            CheckText(t, "복사한 글 (" + DateTime.Now.ToString("HH:mm") + ")");
        }

        void CheckText(string t, string name)
        {
            Watch(null);
            file = null; sourceName = name;
            Run(Checker.Split(t));
            Status("점검했습니다. 항목을 누르면 그 글이 복사됩니다.");
        }

        void Recheck()
        {
            if (file != null) CheckFile(file);
            else CheckClipboard();
        }

        void Run(List<string> p)
        {
            paras = p;
            all = Checker.Run(p, DateTime.Today);
            checkedAt = DateTime.Now;
            filter = -1; foreach (var x in chips) { x.On = (int)x.Tag == -1; x.Invalidate(); }
            Show_();
            if (shown.Count > 0) list.SelectedIndex = -1;
            list.Focus();
        }

        void Watch(string path)
        {
            if (watcher != null) { watcher.EnableRaisingEvents = false; watcher.Dispose(); watcher = null; }
            if (path == null) return;
            try
            {
                watcher = new FileSystemWatcher(Path.GetDirectoryName(path)) { NotifyFilter = NotifyFilters.LastWrite | NotifyFilters.FileName | NotifyFilters.Size };
                string name = Path.GetFileName(path);
                FileSystemEventHandler h = (s, e) => { if (string.Equals(e.Name, name, StringComparison.OrdinalIgnoreCase)) BeginInvoke((Action)(() => { reTimer.Stop(); reTimer.Start(); })); };
                watcher.Changed += h; watcher.Created += h;
                watcher.Renamed += (s, e) => { if (string.Equals(e.Name, name, StringComparison.OrdinalIgnoreCase)) BeginInvoke((Action)(() => { reTimer.Stop(); reTimer.Start(); })); };
                watcher.EnableRaisingEvents = true;
            }
            catch { }
        }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == (Keys.Control | Keys.V)) { CheckClipboard(); return true; }
            if (keyData == (Keys.Control | Keys.O)) { OpenFile(); return true; }
            if (keyData == Keys.F5) { if (HasResult) Recheck(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        public void Open(Rectangle anchor) { ShowNear(anchor); }
    }
}
