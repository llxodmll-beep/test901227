// 결과 오른쪽 미리보기: 그림 · 한글(hwpx 안 미리보기 그림 · 글) · 오피스 썸네일 · 글 파일 · 윈도우가 아는 썸네일(PDF · 영상 · hwp 등)
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Windows.Forms;

namespace QuickFind
{
    class PreviewPane : Control
    {
        readonly float k;
        readonly Font fName, fBody, fSmall, fText, fBtn;
        string path; bool isDir;
        Image thumb; string text; string kindNote; string info; bool loading;
        long size = -1; DateTime? modified, created; int dirCount = -1;
        int seq;
        int multi;
        readonly List<KeyValuePair<Rectangle, Action>> btns = new List<KeyValuePair<Rectangle, Action>>();
        Rectangle hotBtn;
        public Action<string> Open, OpenFolder;
        public Action Copy;
        readonly System.Windows.Forms.Timer delay = new System.Windows.Forms.Timer { Interval = 140 };
        string pending;

        public PreviewPane(float scale)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            BackColor = Theme.Bg2;
            fName = new Font("Malgun Gothic", 11f, FontStyle.Bold);
            fBody = new Font("Malgun Gothic", 9.5f);
            fSmall = new Font("Malgun Gothic", 9f);
            fText = new Font("Malgun Gothic", 9f);
            fBtn = new Font("Malgun Gothic", 9.5f, FontStyle.Bold);
            delay.Tick += (s, e) => { delay.Stop(); Load(pending); };
        }
        int S(float v) { return (int)Math.Round(v * k); }

        /// <summary>고른 파일을 보여 준다(잠깐 기다렸다가 — 화살표로 빨리 넘길 때 헛일을 줄임)</summary>
        public void Display(string p, int count)
        {
            multi = count;
            if (count > 1) { pending = null; delay.Stop(); Clear(); Invalidate(); return; }
            delay.Stop();
            if (p == path && p != null) { pending = p; return; }      // 이미 보이는 것 — 앞서 걸어 둔 비우기도 취소
            pending = p; delay.Start();
        }

        void Clear()
        {
            seq++;
            path = null; if (thumb != null) { thumb.Dispose(); thumb = null; }
            text = null; kindNote = null; info = null; size = -1; modified = created = null; dirCount = -1; loading = false;
        }

        void Load(string p)
        {
            Clear();
            path = p;
            if (p == null) { Invalidate(); return; }
            int my = seq;
            try
            {
                isDir = Directory.Exists(p);
                if (isDir) { var di = new DirectoryInfo(p); modified = di.LastWriteTime; created = di.CreationTime; }
                else { var fi = new FileInfo(p); if (fi.Exists) { size = fi.Length; modified = fi.LastWriteTime; created = fi.CreationTime; } else kindNote = "파일이 없습니다 (옮겨졌거나 지워짐)"; }
            }
            catch { }
            loading = true;
            Invalidate();
            var th = new Thread(QuickFind.Bg.Safe("preview", () =>
            {
                Image img = null; string txt = null, note = null, inf = null; int cnt = -1;
                try { Make(p, isDir, ref img, ref txt, ref note, ref cnt, ref inf); } catch (Exception ex) { note = "미리 볼 수 없음 (" + ex.GetType().Name + ")"; }
                try
                {
                    if (IsHandleCreated) BeginInvoke(new Action(() =>
                    {
                        if (my != seq) { if (img != null) img.Dispose(); return; }
                        thumb = img; text = txt; if (note != null) kindNote = note; info = inf; dirCount = cnt; loading = false; Invalidate();
                    }));
                    else if (img != null) img.Dispose();
                }
                catch { if (img != null) img.Dispose(); }
            }));
            th.IsBackground = true;
            th.SetApartmentState(ApartmentState.STA);     // 윈도우 썸네일(COM)은 STA 필요
            th.Start();
        }

        static readonly HashSet<string> ImgExt = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".ico" };
        static readonly HashSet<string> TxtExt = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".txt", ".md", ".log", ".csv", ".json", ".xml", ".ini", ".cfg", ".bat", ".ps1", ".cs", ".js", ".html", ".htm", ".css", ".py", ".srt" };
        static readonly HashSet<string> OoxExt = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".docx", ".xlsx", ".pptx", ".docm", ".xlsm", ".pptm" };

        const int MaxPx = 900;

        static readonly HashSet<string> CfbExt = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".hwp", ".hwt" };

        static void Make(string p, bool dir, ref Image img, ref string txt, ref string note, ref int cnt, ref string info)
        {
            if (dir)
            {
                try
                {
                    int n = 0;
                    foreach (var _ in Directory.EnumerateFileSystemEntries(p)) { if (++n >= 5000) break; }
                    cnt = n;
                }
                catch { note = "폴더 안을 볼 수 없음"; }
                return;
            }
            if (!File.Exists(p)) return;
            string ext = Path.GetExtension(p).ToLowerInvariant();
            Exception why = null;
            try
            {
                if (ImgExt.Contains(ext)) { img = LoadImage(p); if (img != null) return; }
                if (ext == ".pdf")
                {
                    int pages;
                    var b = PreviewSources.Pdf(p, out pages);
                    if (pages > 0) info = "PDF · " + pages + "쪽";
                    if (b != null) { img = Fit(b); return; }
                }
                if (ext == ".hwpx" || ext == ".hwtx")
                {
                    using (var z = ZipFile.OpenRead(p))
                    {
                        var pe = z.GetEntry("Preview/PrvImage.png");
                        if (pe != null) using (var s = pe.Open()) img = Fit(ReadImage(s));
                        var te = z.GetEntry("Preview/PrvText.txt");
                        if (te != null) using (var s = te.Open()) txt = Clip(ReadAll(s, 6000));
                    }
                    if (img == null && txt == null) txt = Clip(PreviewSources.HwpxText(p));
                    if (img != null || !string.IsNullOrWhiteSpace(txt)) return;
                }
                if (CfbExt.Contains(ext))
                {
                    Image b; string t;
                    PreviewSources.Hwp(p, out b, out t);
                    if (b != null) img = Fit(b);
                    if (!string.IsNullOrWhiteSpace(t)) txt = Clip(t);
                    if (img != null || txt != null) return;
                    info = "암호가 걸렸거나 미리보기를 저장하지 않은 한글 파일";
                }
                if (OoxExt.Contains(ext))
                {
                    using (var z = ZipFile.OpenRead(p))
                    {
                        var te = z.Entries.FirstOrDefault(e => e.FullName.StartsWith("docProps/thumbnail", StringComparison.OrdinalIgnoreCase) && (e.Name.EndsWith(".jpeg") || e.Name.EndsWith(".jpg") || e.Name.EndsWith(".png")));
                        if (te != null) using (var s = te.Open()) img = Fit(ReadImage(s));
                    }
                    string inf;
                    var t = PreviewSources.OfficeText(p, out inf);
                    info = inf;
                    if (img != null) return;
                    if (!string.IsNullOrWhiteSpace(t)) { txt = Clip(t); return; }
                }
                if (ext == ".zip")
                {
                    string inf; txt = Clip(PreviewSources.ZipList(p, out inf)); info = inf;
                    if (txt != null) return;
                }
                if (TxtExt.Contains(ext))
                {
                    using (var s = File.OpenRead(p)) txt = Clip(ReadAll(s, 6000));
                    return;
                }
            }
            catch (Exception ex) { why = ex; }
            // 그 밖: 윈도우가 만드는 썸네일(영상 · 옛 오피스 등) → 없으면 큰 아이콘
            img = ShellThumb(p, 512, true);
            if (img == null) img = ShellThumb(p, 256, false);
            if (img == null || why != null)
                note = why != null ? "내용을 읽지 못했습니다 (" + why.GetType().Name + ")" : "이 종류는 내용 미리보기가 없습니다";
            if (img != null && why == null && !ThumbIsContent) note = "이 종류는 내용 미리보기가 없습니다";
        }
        [ThreadStatic] static bool ThumbIsContent;

        static Image ReadImage(Stream s)
        {
            var ms = new MemoryStream();
            s.CopyTo(ms); ms.Position = 0;
            return Image.FromStream(ms);
        }

        static Image LoadImage(string p)
        {
            try
            {
                using (var fs = File.OpenRead(p))
                using (var src = Image.FromStream(fs, false, false))
                {
                    var b = Fit(src, false);
                    // 사진의 방향 정보(EXIF 0x0112)대로 돌림
                    if (src.PropertyIdList.Contains(0x0112))
                    {
                        int o = src.GetPropertyItem(0x0112).Value[0];
                        var r = o == 3 ? RotateFlipType.Rotate180FlipNone : o == 6 ? RotateFlipType.Rotate90FlipNone : o == 8 ? RotateFlipType.Rotate270FlipNone : RotateFlipType.RotateNoneFlipNone;
                        if (r != RotateFlipType.RotateNoneFlipNone) b.RotateFlip(r);
                    }
                    return b;
                }
            }
            catch { return null; }
        }

        /// <summary>너무 큰 그림은 줄여서 들고 있는다</summary>
        static Image Fit(Image src, bool dispose = true)
        {
            if (src == null) return null;
            float f = Math.Min(1f, Math.Min(MaxPx / (float)src.Width, MaxPx / (float)src.Height));
            int w = Math.Max(1, (int)(src.Width * f)), h = Math.Max(1, (int)(src.Height * f));
            var b = new Bitmap(w, h);
            using (var g = Graphics.FromImage(b)) { g.InterpolationMode = InterpolationMode.HighQualityBicubic; g.DrawImage(src, 0, 0, w, h); }
            if (dispose) src.Dispose();
            return b;
        }

        static string ReadAll(Stream s, int max)
        {
            var buf = new byte[max]; int n = 0, r;
            while (n < max && (r = s.Read(buf, n, max - n)) > 0) n += r;
            // UTF-8(BOM · 엄격) → 안 되면 한글 윈도우 코드(949)
            int off = n >= 3 && buf[0] == 0xEF && buf[1] == 0xBB && buf[2] == 0xBF ? 3 : 0;
            if (n >= 2 && buf[0] == 0xFF && buf[1] == 0xFE) return Encoding.Unicode.GetString(buf, 2, n - 2);
            try { return new UTF8Encoding(false, true).GetString(buf, off, CutUtf8(buf, off, n)); }
            catch { try { return Encoding.GetEncoding(949).GetString(buf, 0, n); } catch { return Encoding.Default.GetString(buf, 0, n); } }
        }
        static int CutUtf8(byte[] b, int off, int n)   // 끝에 잘린 한 글자는 뺀다
        {
            int end = n;
            for (int i = 1; i <= 3 && end - i >= off; i++)
            {
                byte c = b[end - i];
                if ((c & 0xC0) == 0x80) continue;
                int need = c >= 0xF0 ? 4 : c >= 0xE0 ? 3 : c >= 0xC0 ? 2 : 1;
                if (need > i) end -= i;
                break;
            }
            return end - off;
        }
        static string Clip(string t)
        {
            if (t == null) return null;
            t = t.Replace("\r\n", "\n").Replace('\r', '\n').Replace("\t", "   ");
            var lines = t.Split('\n').Select(l => l.TrimEnd()).ToList();
            while (lines.Count > 0 && lines[lines.Count - 1] == "") lines.RemoveAt(lines.Count - 1);
            return string.Join("\n", lines.Take(60));
        }

        // ── 윈도우 썸네일(IShellItemImageFactory) ───────────
        [ComImport, Guid("bcc18b79-ba16-442f-80c4-8a59c30c463b"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
        interface IShellItemImageFactory { [PreserveSig] int GetImage(Native.SIZE size, int flags, out IntPtr phbm); }
        [DllImport("shell32.dll", CharSet = CharSet.Unicode, PreserveSig = false)]
        static extern void SHCreateItemFromParsingName(string path, IntPtr pbc, [MarshalAs(UnmanagedType.LPStruct)] Guid riid, [MarshalAs(UnmanagedType.Interface)] out IShellItemImageFactory ppv);

        static Image ShellThumb(string p, int px, bool thumbOnly)
        {
            IShellItemImageFactory f = null;
            try
            {
                SHCreateItemFromParsingName(p, IntPtr.Zero, typeof(IShellItemImageFactory).GUID, out f);
                IntPtr hb;
                // 0x8 = 썸네일만(아이콘으로 대신하지 않음) · 0x1 = 더 커도 됨
                if (f.GetImage(new Native.SIZE(px, px), (thumbOnly ? 0x8 : 0x0) | 0x1, out hb) != 0 || hb == IntPtr.Zero) return null;
                ThumbIsContent = thumbOnly;
                try { return FromHBitmap(hb); } finally { Native.DeleteObject(hb); }
            }
            catch { return null; }
            finally { if (f != null) Marshal.ReleaseComObject(f); }
        }
        /// <summary>HBITMAP → 투명도까지 살린 그림(Image.FromHbitmap 은 투명을 검게 만든다)</summary>
        static Image FromHBitmap(IntPtr hb)
        {
            var b = Image.FromHbitmap(hb);
            if (Image.GetPixelFormatSize(b.PixelFormat) < 32) return b;
            var r = new Rectangle(0, 0, b.Width, b.Height);
            var data = b.LockBits(r, System.Drawing.Imaging.ImageLockMode.ReadOnly, b.PixelFormat);
            try
            {
                var a = new Bitmap(b.Width, b.Height, data.Stride, System.Drawing.Imaging.PixelFormat.Format32bppArgb, data.Scan0);
                bool anyAlpha = false;
                for (int y = 0; y < a.Height && !anyAlpha; y += Math.Max(1, a.Height / 16)) for (int x = 0; x < a.Width; x += Math.Max(1, a.Width / 16)) if (a.GetPixel(x, y).A != 0) { anyAlpha = true; break; }
                var outp = anyAlpha ? new Bitmap(a) : new Bitmap(b);
                a.Dispose();
                return outp;
            }
            finally { b.UnlockBits(data); b.Dispose(); }
        }

        // ── 그리기 ─────────────────────────────────────────
        static string SizeText(long n)
        {
            if (n < 0) return "";
            if (n < 1024) return n + " B";
            if (n < 1024 * 1024) return (n / 1024.0).ToString("0.#") + " KB";
            if (n < 1024L * 1024 * 1024) return (n / 1048576.0).ToString("0.#") + " MB";
            return (n / 1073741824.0).ToString("0.##") + " GB";
        }
        static string When(DateTime? d)
        {
            if (d == null) return "";
            var v = d.Value;
            return v.ToString("yyyy. M. d.") + " (" + "일월화수목금토"[(int)v.DayOfWeek] + ") " + v.ToString("H:mm");
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.Clear(Theme.Bg2);
            btns.Clear();
            using (var lp = new Pen(Theme.Line)) g.DrawLine(lp, 0, 0, 0, Height);
            int pad = S(18), w = Width - pad * 2, y = S(16);
            if (multi > 1)
            {
                TextRenderer.DrawText(g, multi + "개를 골랐습니다", fName, new Rectangle(pad, y, w, S(26)), Theme.Text, TextFormatFlags.NoPadding);
                TextRenderer.DrawText(g, "Ctrl + C 로 한꺼번에 복사하거나\n카톡 창으로 끌어다 놓을 수 있습니다.", fBody, new Rectangle(pad, y + S(34), w, S(60)), Theme.Muted, TextFormatFlags.WordBreak | TextFormatFlags.NoPadding);
                return;
            }
            if (path == null)
            {
                TextRenderer.DrawText(g, "미리보기", fName, new Rectangle(pad, y, w, S(26)), Theme.Muted, TextFormatFlags.NoPadding);
                TextRenderer.DrawText(g, "결과를 하나 고르면\n여기에 내용이 보입니다.\n\n그림 · 한글(hwpx) · 글 파일은 바로,\nPDF · 영상 · hwp 는 윈도우가\n보여 줄 수 있을 때 보입니다.", fBody, new Rectangle(pad, y + S(34), w, S(200)), Theme.Dim, TextFormatFlags.WordBreak | TextFormatFlags.NoPadding);
                return;
            }
            g.SmoothingMode = SmoothingMode.AntiAlias;
            // 1) 미리보기 판
            int boxH = Math.Max(S(140), Math.Min(S(380), (int)(Height * 0.46)));
            // 아래 정보 · 단추가 들어갈 자리를 먼저 빼고 그림 칸 높이를 정한다(겹치지 않게)
            int nRows = (info != null ? 1 : 0) + (!isDir && size >= 0 ? 1 : 0) + (modified != null ? 1 : 0)
                      + (created != null && (modified == null || Math.Abs((created.Value - modified.Value).TotalMinutes) > 1) ? 1 : 0);
            int below = S(14) + S(46) + nRows * S(24) + S(54) + S(16) + S(34) + S(14);
            if (y + boxH + below > Height) boxH = Math.Max(S(110), Height - y - below);
            var box = new Rectangle(pad, y, w, boxH);
            using (var p = Theme.Round(box, S(12)))
            {
                using (var b = new SolidBrush(Theme.Hex("0D1A38"))) g.FillPath(b, p);
                using (var pen = new Pen(Theme.Line)) g.DrawPath(pen, p);
            }
            if (thumb != null)
            {
                var inner = Rectangle.Inflate(box, -S(10), -S(10));
                if (kindNote != null) inner.Height -= S(26);
                float f = Math.Min(1.0f * k * 2, Math.Min(inner.Width / (float)thumb.Width, inner.Height / (float)thumb.Height));
                int tw = (int)(thumb.Width * f), th = (int)(thumb.Height * f);
                var tr = new Rectangle(inner.X + (inner.Width - tw) / 2, inner.Y + (inner.Height - th) / 2, tw, th);
                g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                using (var sh = new SolidBrush(Color.FromArgb(70, 0, 0, 0))) g.FillRectangle(sh, tr.X + S(2), tr.Y + S(3), tr.Width, tr.Height);
                g.DrawImage(thumb, tr);
                if (kindNote != null)
                    TextRenderer.DrawText(g, kindNote, fSmall, new Rectangle(box.X, box.Bottom - S(30), box.Width, S(22)), Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.EndEllipsis);
            }
            else if (text != null)
            {
                var inner = Rectangle.Inflate(box, -S(14), -S(12));
                TextRenderer.DrawText(g, text, fText, inner, Theme.Muted, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix | TextFormatFlags.EndEllipsis | TextFormatFlags.TextBoxControl);
            }
            else
            {
                string msg = loading ? "불러오는 중…" : isDir ? (dirCount >= 0 ? "폴더 · 안에 " + (dirCount >= 5000 ? "5,000개 넘게" : dirCount.ToString("N0") + "개") : "폴더") : (kindNote ?? "");
                string ext = isDir ? "폴더" : Path.GetExtension(path).TrimStart('.').ToUpperInvariant();
                using (var big = new Font("Segoe UI Semibold", ext.Length > 4 ? 18f : 24f))
                    TextRenderer.DrawText(g, ext == "" ? "?" : ext, isDir ? new Font("Malgun Gothic", 20f, FontStyle.Bold) : big, new Rectangle(box.X, box.Y, box.Width, box.Height - S(30)), Theme.Line, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
                TextRenderer.DrawText(g, msg, fSmall, new Rectangle(box.X, box.Bottom - S(46), box.Width, S(24)), Theme.Dim, TextFormatFlags.HorizontalCenter);
            }
            if (text != null && thumb != null) { }   // 한글: 그림만(글은 공간 부족)
            y = box.Bottom + S(14);
            g.SmoothingMode = SmoothingMode.Default;

            // 2) 이름 · 정보
            string name = Path.GetFileName(path.TrimEnd('\\'));
            if (name == "") name = path;
            var ns = TextRenderer.MeasureText(g, name, fName, new Size(w, S(60)), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
            TextRenderer.DrawText(g, name, fName, new Rectangle(pad, y, w, Math.Min(ns.Height, S(52))), Theme.Text, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix | TextFormatFlags.EndEllipsis);
            y += Math.Min(ns.Height, S(52)) + S(10);
            var rows = new List<KeyValuePair<string, string>>();
            if (info != null) rows.Add(new KeyValuePair<string, string>("내용", info));
            if (!isDir && size >= 0) rows.Add(new KeyValuePair<string, string>("크기", SizeText(size)));
            if (modified != null) rows.Add(new KeyValuePair<string, string>("고친 날", When(modified)));
            if (created != null && (modified == null || Math.Abs((created.Value - modified.Value).TotalMinutes) > 1)) rows.Add(new KeyValuePair<string, string>("만든 날", When(created)));
            int lw = S(56);
            foreach (var r in rows)
            {
                TextRenderer.DrawText(g, r.Key, fSmall, new Point(pad, y), Theme.Dim, TextFormatFlags.NoPadding);
                TextRenderer.DrawText(g, r.Value, fBody, new Rectangle(pad + lw, y - S(1), w - lw, S(22)), Theme.Muted, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
                y += S(24);
            }
            string dir = Path.GetDirectoryName(path.TrimEnd('\\')) ?? "";
            TextRenderer.DrawText(g, "위치", fSmall, new Point(pad, y), Theme.Dim, TextFormatFlags.NoPadding);
            var dsz = TextRenderer.MeasureText(g, dir, fSmall, new Size(w - lw, S(54)), TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix);
            TextRenderer.DrawText(g, dir, fSmall, new Rectangle(pad + lw, y, w - lw, Math.Min(dsz.Height, S(54))), Theme.Dim, TextFormatFlags.WordBreak | TextFormatFlags.NoPrefix | TextFormatFlags.EndEllipsis);
            y += Math.Min(dsz.Height, S(54)) + S(16);

            // 3) 단추
            int bh = S(34), gap = S(8);
            int bw = (w - gap * 2) / 3;
            if (y + bh > Height - S(12)) y = Height - S(12) - bh;
            Btn(g, new Rectangle(pad, y, bw, bh), "열기", true, () => { if (Open != null) Open(path); });
            Btn(g, new Rectangle(pad + bw + gap, y, bw, bh), "폴더", false, () => { if (OpenFolder != null) OpenFolder(path); });
            Btn(g, new Rectangle(pad + (bw + gap) * 2, y, w - (bw + gap) * 2, bh), "복사", false, () => { if (Copy != null) Copy(); });
        }

        void Btn(Graphics g, Rectangle r, string t, bool primary, Action a)
        {
            g.SmoothingMode = SmoothingMode.AntiAlias;
            bool hot = r == hotBtn;
            using (var p = Theme.Round(r, r.Height / 2f))
            {
                Color fill = primary ? (hot ? Theme.Mix(Theme.Cyan, Color.White, 0.18f) : Theme.Cyan) : (hot ? Theme.Surface : Theme.Bg2);
                using (var b = new SolidBrush(fill)) g.FillPath(b, p);
                if (!primary) using (var pen = new Pen(hot ? Theme.Dim : Theme.Line)) g.DrawPath(pen, p);
            }
            g.SmoothingMode = SmoothingMode.Default;
            TextRenderer.DrawText(g, t, fBtn, r, primary ? Theme.Bg2 : Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding);
            btns.Add(new KeyValuePair<Rectangle, Action>(r, a));
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            var h = btns.FirstOrDefault(b => b.Key.Contains(e.Location)).Key;
            Cursor = h != Rectangle.Empty ? Cursors.Hand : Cursors.Default;
            if (h != hotBtn) { hotBtn = h; Invalidate(); }
            base.OnMouseMove(e);
        }
        protected override void OnMouseLeave(EventArgs e) { if (hotBtn != Rectangle.Empty) { hotBtn = Rectangle.Empty; Invalidate(); } base.OnMouseLeave(e); }
        protected override void OnMouseClick(MouseEventArgs e)
        {
            var h = btns.FirstOrDefault(b => b.Key.Contains(e.Location));
            if (h.Value != null && e.Button == MouseButtons.Left) h.Value();
            base.OnMouseClick(e);
        }
        protected override void OnMouseDoubleClick(MouseEventArgs e)
        {
            if (path != null && !btns.Any(b => b.Key.Contains(e.Location)) && Open != null) Open(path);
            base.OnMouseDoubleClick(e);
        }

        protected override void Dispose(bool disposing) { if (disposing) { Clear(); delay.Dispose(); } base.Dispose(disposing); }

        // 시험용: 미리보기를 만들 수 있는지(그림 · 글 · hwpx)
        public static string Probe(string p)
        {
            Image img = null; string txt = null, note = null, inf = null; int cnt = -1;
            Make(p, Directory.Exists(p), ref img, ref txt, ref note, ref cnt, ref inf);
            string r = img != null ? "img " + img.Width + "x" + img.Height : txt != null ? "txt " + txt.Length : cnt >= 0 ? "dir " + cnt : "none " + note;
            if (inf != null) r += " [" + inf + "]";
            if (txt != null) { var t1 = txt.Replace("\n", " / "); r += " «" + t1.Substring(0, Math.Min(70, t1.Length)) + "»"; }
            if (img != null) img.Dispose();
            return r;
        }
    }
}
