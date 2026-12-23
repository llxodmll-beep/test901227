// 미리보기 재료 뽑기: PDF(윈도우 10·11 내장 PDF 엔진) · 옛 한글 hwp(안에 든 미리보기 그림 · 글) · 워드/엑셀/PPT 글 · zip 목록
using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Xml;

namespace QuickFind
{
    static class PreviewSources
    {
        // ══ PDF: Windows.Data.Pdf (WinRT) 를 COM 으로 직접 부른다 — 따로 설치할 것 없음 ══
        [DllImport("combase.dll")] static extern int RoInitialize(int type);
        [DllImport("combase.dll", CharSet = CharSet.Unicode)] static extern int WindowsCreateString(string s, int len, out IntPtr hs);
        [DllImport("combase.dll")] static extern int WindowsDeleteString(IntPtr hs);
        [DllImport("combase.dll")] static extern int RoGetActivationFactory(IntPtr cls, ref Guid iid, out IntPtr factory);
        [DllImport("combase.dll")] static extern int RoActivateInstance(IntPtr cls, out IntPtr inst);
        [DllImport("shcore.dll")] static extern int CreateStreamOverRandomAccessStream(IntPtr ras, ref Guid iid, out IntPtr stream);

        [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int FnPtrOut(IntPtr self, IntPtr a, out IntPtr o);
        [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int FnUintOut(IntPtr self, uint i, out IntPtr o);
        [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int FnOut(IntPtr self, out IntPtr o);
        [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int FnIntOut(IntPtr self, out int v);
        [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int FnNone(IntPtr self);

        static T Slot<T>(IntPtr obj, int i) where T : class
        {
            var vt = Marshal.ReadIntPtr(obj);
            return (T)(object)Marshal.GetDelegateForFunctionPointer(Marshal.ReadIntPtr(vt, i * IntPtr.Size), typeof(T));
        }
        static void Ok(int hr, string what) { if (hr < 0) throw new COMException(what, hr); }
        static void Rel(IntPtr p) { if (p != IntPtr.Zero) Marshal.Release(p); }

        static readonly Guid IID_IAsyncInfo = new Guid("00000036-0000-0000-C000-000000000046");
        static readonly Guid IID_IStorageFileStatics = new Guid("5984C710-DAF2-43C8-8BB4-A4D3EACFD03F");
        static readonly Guid IID_IPdfDocumentStatics = new Guid("433A0B5F-C007-4788-90F2-08143D922599");
        static readonly Guid IID_IRandomAccessStream = new Guid("905A0FE1-BC53-11DF-8C49-001E4FC686DA");
        static readonly Guid IID_IStream = new Guid("0000000c-0000-0000-C000-000000000046");

        static IntPtr Factory(string cls, Guid iid)
        {
            IntPtr hs; Ok(WindowsCreateString(cls, cls.Length, out hs), "string");
            try { IntPtr f; Ok(RoGetActivationFactory(hs, ref iid, out f), cls); return f; }
            finally { WindowsDeleteString(hs); }
        }

        /// <summary>WinRT 비동기 작업이 끝날 때까지 기다린 뒤 결과(없으면 Zero)를 받는다</summary>
        static IntPtr Await(IntPtr op, bool hasResult, int timeoutMs)
        {
            IntPtr info; var iid = IID_IAsyncInfo;
            Ok(Marshal.QueryInterface(op, ref iid, out info), "IAsyncInfo");
            try
            {
                var status = Slot<FnIntOut>(info, 7);           // IAsyncInfo.get_Status
                int st = 0, waited = 0;
                while (true)
                {
                    Ok(status(info, out st), "status");
                    if (st != 0) break;
                    if (waited > timeoutMs) { Slot<FnNone>(info, 9)(info); throw new TimeoutException("PDF 시간 초과"); }
                    Thread.Sleep(15); waited += 15;
                }
                if (st != 1) { int err; Slot<FnIntOut>(info, 8)(info, out err); throw new COMException("PDF 작업 실패", err); }
                IntPtr r = IntPtr.Zero;
                if (hasResult) Ok(Slot<FnOut>(op, 8)(op, out r), "GetResults");    // IAsyncOperation<T>.GetResults
                else { IntPtr dummy; Slot<FnOut>(op, 8)(op, out dummy); }
                Slot<FnNone>(info, 10)(info);                                         // Close
                return r;
            }
            finally { Rel(info); }
        }

        /// <summary>PDF 첫 쪽을 그림으로. 쪽 수도 돌려준다. 윈도우 8.1 이상</summary>
        public static Image Pdf(string path, out int pages)
        {
            pages = 0;
            Image result = null; int pc = 0; Exception fail = null;
            // WinRT 는 MTA 스레드에서 부른다(미리보기 스레드는 윈도우 썸네일 때문에 STA)
            var th = new Thread(QuickFind.Bg.Safe("pdf", () =>
            {
                IntPtr fs = IntPtr.Zero, opFile = IntPtr.Zero, file = IntPtr.Zero, ds = IntPtr.Zero, opDoc = IntPtr.Zero, doc = IntPtr.Zero,
                       page = IntPtr.Zero, msInsp = IntPtr.Zero, ras = IntPtr.Zero, opRender = IntPtr.Zero, istm = IntPtr.Zero, hs = IntPtr.Zero, cls = IntPtr.Zero;
                try
                {
                    RoInitialize(1);
                    fs = Factory("Windows.Storage.StorageFile", IID_IStorageFileStatics);
                    Ok(WindowsCreateString(path, path.Length, out hs), "string");
                    Ok(Slot<FnPtrOut>(fs, 6)(fs, hs, out opFile), "GetFileFromPathAsync");
                    file = Await(opFile, true, 8000);
                    ds = Factory("Windows.Data.Pdf.PdfDocument", IID_IPdfDocumentStatics);
                    Ok(Slot<FnPtrOut>(ds, 6)(ds, file, out opDoc), "LoadFromFileAsync");
                    doc = Await(opDoc, true, 15000);
                    int n; Ok(Slot<FnIntOut>(doc, 7)(doc, out n), "PageCount"); pc = n;
                    if (n <= 0) return;
                    Ok(Slot<FnUintOut>(doc, 6)(doc, 0, out page), "GetPage");
                    const string memCls = "Windows.Storage.Streams.InMemoryRandomAccessStream";
                    Ok(WindowsCreateString(memCls, memCls.Length, out cls), "string");
                    Ok(RoActivateInstance(cls, out msInsp), "InMemoryRandomAccessStream");
                    var iid = IID_IRandomAccessStream;
                    Ok(Marshal.QueryInterface(msInsp, ref iid, out ras), "IRandomAccessStream");
                    Ok(Slot<FnPtrOut>(page, 6)(page, ras, out opRender), "RenderToStreamAsync");
                    Await(opRender, false, 15000);
                    var iidS = IID_IStream;
                    Ok(CreateStreamOverRandomAccessStream(ras, ref iidS, out istm), "IStream");
                    var stm = (System.Runtime.InteropServices.ComTypes.IStream)Marshal.GetObjectForIUnknown(istm);
                    stm.Seek(0, 0, IntPtr.Zero);
                    var ms = new MemoryStream();
                    var buf = new byte[65536];
                    IntPtr pRead = Marshal.AllocHGlobal(4);
                    try
                    {
                        while (true)
                        {
                            stm.Read(buf, buf.Length, pRead);
                            int got = Marshal.ReadInt32(pRead);
                            if (got <= 0) break;
                            ms.Write(buf, 0, got);
                            if (ms.Length > 80L * 1024 * 1024) break;
                        }
                    }
                    finally { Marshal.FreeHGlobal(pRead); Marshal.ReleaseComObject(stm); }
                    ms.Position = 0;
                    result = Image.FromStream(ms);
                }
                catch (Exception ex) { fail = ex; }
                finally
                {
                    if (hs != IntPtr.Zero) WindowsDeleteString(hs);
                    if (cls != IntPtr.Zero) WindowsDeleteString(cls);
                    foreach (var p in new[] { istm, opRender, ras, msInsp, page, doc, opDoc, ds, file, opFile, fs }) Rel(p);
                }
            }));
            th.IsBackground = true;
            th.SetApartmentState(ApartmentState.MTA);
            th.Start();
            if (!th.Join(40000)) return null;
            pages = pc;
            if (fail != null) LastPdfError = fail.GetType().Name + " " + fail.Message;
            return result;
        }
        public static string LastPdfError;

        // ══ 옛 한글(.hwp) · 옛 오피스: 복합 문서(CFB) 읽기 ══
        /// <summary>복합 문서 안의 흐름(stream)을 이름으로 꺼낸다. 없으면 null</summary>
        public static Dictionary<string, byte[]> Cfb(string path, params string[] want)
        {
            return Cfb(path, n => want.Any(w => string.Equals(w, n, StringComparison.OrdinalIgnoreCase)));
        }
        public static Dictionary<string, byte[]> Cfb(string path, Func<string, bool> want)
        {
            var res = new Dictionary<string, byte[]>(StringComparer.OrdinalIgnoreCase);
            byte[] f;
            using (var fs = File.OpenRead(path))
            {
                if (fs.Length > 300L * 1024 * 1024) return res;
                f = new byte[fs.Length]; int n = 0, r;
                while (n < f.Length && (r = fs.Read(f, n, f.Length - n)) > 0) n += r;
            }
            if (f.Length < 512 || BitConverter.ToUInt64(f, 0) != 0xE11AB1A1E011CFD0UL) return res;
            int ss = 1 << BitConverter.ToUInt16(f, 30), mss = 1 << BitConverter.ToUInt16(f, 32);
            int nFat = BitConverter.ToInt32(f, 44), dirStart = BitConverter.ToInt32(f, 48);
            uint miniCut = BitConverter.ToUInt32(f, 56);
            int miniFatStart = BitConverter.ToInt32(f, 60), difStart = BitConverter.ToInt32(f, 68);
            Func<int, int> off = s => (s + 1) * ss;
            // FAT 자리 목록(DIFAT)
            var fatSecs = new List<int>();
            for (int i = 0; i < 109 && fatSecs.Count < nFat; i++) fatSecs.Add(BitConverter.ToInt32(f, 76 + i * 4));
            int dif = difStart, guard = 0;
            while (fatSecs.Count < nFat && dif >= 0 && off(dif) + ss <= f.Length && guard++ < 10000)
            {
                for (int i = 0; i < ss / 4 - 1 && fatSecs.Count < nFat; i++) fatSecs.Add(BitConverter.ToInt32(f, off(dif) + i * 4));
                dif = BitConverter.ToInt32(f, off(dif) + ss - 4);
            }
            var fat = new List<int>();
            foreach (var s in fatSecs) { if (s < 0 || off(s) + ss > f.Length) break; for (int i = 0; i < ss / 4; i++) fat.Add(BitConverter.ToInt32(f, off(s) + i * 4)); }
            Func<int, long, byte[]> chain = (start, size) =>
            {
                var ms = new MemoryStream(); int s = start, g = 0;
                while (s >= 0 && s < fat.Count && g++ < 2000000 && (size < 0 || ms.Length < size))
                {
                    if (off(s) + ss > f.Length) break;
                    ms.Write(f, off(s), ss); s = fat[s];
                }
                var b = ms.ToArray();
                if (size >= 0 && b.Length > size) Array.Resize(ref b, (int)size);
                return b;
            };
            var dir = chain(dirStart, -1);
            byte[] mini = null, miniFat = null;
            for (int e = 0; e + 128 <= dir.Length; e += 128)
            {
                int nl = BitConverter.ToUInt16(dir, e + 64); byte type = dir[e + 66];
                if (type == 0 || nl < 2 || nl > 64) continue;
                string name = Encoding.Unicode.GetString(dir, e, nl - 2);
                int start = BitConverter.ToInt32(dir, e + 116); long size = BitConverter.ToUInt32(dir, e + 120);
                if (type == 5) { mini = chain(start, size); miniFat = chain(miniFatStart, -1); continue; }
                if (type != 2 || !want(name)) continue;
                if (size > 64L * 1024 * 1024) continue;
                if (size >= miniCut) res[name] = chain(start, size);
                else res[name] = MiniRead(mini, miniFat, mss, start, size);
            }
            // 뿌리(type 5)가 뒤에 나오면 작은 흐름을 다시 읽는다
            if (res.Values.Any(v => v == null))
            {
                for (int e = 0; e + 128 <= dir.Length; e += 128)
                {
                    int nl = BitConverter.ToUInt16(dir, e + 64); byte type = dir[e + 66];
                    if (type != 2 || nl < 2 || nl > 64) continue;
                    string name = Encoding.Unicode.GetString(dir, e, nl - 2);
                    if (res.ContainsKey(name) && res[name] == null) res[name] = MiniRead(mini, miniFat, mss, BitConverter.ToInt32(dir, e + 116), BitConverter.ToUInt32(dir, e + 120));
                }
            }
            return res;
        }
        static byte[] MiniRead(byte[] mini, byte[] miniFat, int mss, int start, long size)
        {
            if (mini == null || miniFat == null) return null;
            var ms = new MemoryStream(); int s = start, g = 0;
            while (s >= 0 && ms.Length < size && g++ < 1000000)
            {
                if ((s + 1) * mss > mini.Length || s * 4 + 4 > miniFat.Length) break;
                ms.Write(mini, s * mss, mss);
                s = BitConverter.ToInt32(miniFat, s * 4);
            }
            var b = ms.ToArray();
            if (b.Length > size) Array.Resize(ref b, (int)size);
            return b;
        }

        /// <summary>한글(hwp 5.0): 안에 저장된 첫 쪽 그림(PrvImage)과 글(PrvText)</summary>
        public static void Hwp(string path, out Image img, out string text)
        {
            img = null; text = null;
            var s = Cfb(path, "PrvImage", "PrvText");
            byte[] b;
            if (s.TryGetValue("PrvImage", out b) && b != null && b.Length > 16)
                try { img = Image.FromStream(new MemoryStream(b)); } catch { img = null; }
            if (s.TryGetValue("PrvText", out b) && b != null && b.Length > 1)
                text = Encoding.Unicode.GetString(b, 0, b.Length & ~1).TrimEnd('\0');
        }

        // ══ 워드 · 엑셀 · PPT(새 형식): 안의 글 ══
        static string XmlText(Stream s, string textTag, string paraTag, int max)
        {
            var sb = new StringBuilder();
            using (var r = XmlReader.Create(s, new XmlReaderSettings { DtdProcessing = DtdProcessing.Ignore, XmlResolver = null }))
            {
                r.Read();
                while (!r.EOF && sb.Length < max)
                {
                    // 글 칸을 읽으면 읽개가 이미 다음 마디로 가 있으므로 Read 를 건너뛴다
                    if (r.NodeType == XmlNodeType.Element && r.LocalName == textTag && !r.IsEmptyElement) { sb.Append(r.ReadElementContentAsString()); continue; }
                    if (r.NodeType == XmlNodeType.Element && r.LocalName == "tab") sb.Append(' ');
                    if (r.NodeType == XmlNodeType.Element && r.LocalName == "br") sb.Append('\n');
                    if (r.NodeType == XmlNodeType.EndElement && r.LocalName == paraTag) sb.Append('\n');
                    r.Read();
                }
            }
            return sb.ToString();
        }

        public static string OfficeText(string path, out string info)
        {
            info = null;
            string ext = Path.GetExtension(path).ToLowerInvariant();
            using (var z = ZipFile.OpenRead(path))
            {
                if (ext.StartsWith(".doc"))
                {
                    var e = z.GetEntry("word/document.xml");
                    if (e == null) return null;
                    using (var s = e.Open()) return XmlText(s, "t", "p", 6000);
                }
                if (ext.StartsWith(".ppt"))
                {
                    var slides = z.Entries.Where(e => Regex.IsMatch(e.FullName, @"^ppt/slides/slide\d+\.xml$", RegexOptions.IgnoreCase))
                        .OrderBy(e => int.Parse(Regex.Match(e.Name, @"\d+").Value)).ToList();
                    info = slides.Count + "장";
                    var sb = new StringBuilder();
                    foreach (var sl in slides.Take(3))
                    {
                        using (var s = sl.Open()) sb.Append("— " + Regex.Match(sl.Name, @"\d+").Value + "장 —\n" + XmlText(s, "t", "p", 2500).Trim() + "\n\n");
                        if (sb.Length > 5000) break;
                    }
                    return sb.ToString();
                }
                if (ext.StartsWith(".xls"))
                {
                    var shared = new List<string>();
                    var se = z.GetEntry("xl/sharedStrings.xml");
                    if (se != null)
                        using (var s = se.Open())
                        using (var r = XmlReader.Create(s, new XmlReaderSettings { DtdProcessing = DtdProcessing.Ignore, XmlResolver = null }))
                        {
                            StringBuilder cur = null;
                            r.Read();
                            while (!r.EOF)
                            {
                                if (r.NodeType == XmlNodeType.Element && r.LocalName == "t" && cur != null && !r.IsEmptyElement) { cur.Append(r.ReadElementContentAsString()); continue; }
                                if (r.NodeType == XmlNodeType.Element && r.LocalName == "si") { cur = new StringBuilder(); if (r.IsEmptyElement) { shared.Add(""); cur = null; } }
                                else if (r.NodeType == XmlNodeType.EndElement && r.LocalName == "si" && cur != null) { shared.Add(cur.ToString()); cur = null; if (shared.Count > 200000) break; }
                                r.Read();
                            }
                        }
                    var sheets = z.Entries.Where(e => Regex.IsMatch(e.FullName, @"^xl/worksheets/sheet\d+\.xml$", RegexOptions.IgnoreCase))
                        .OrderBy(e => int.Parse(Regex.Match(e.Name, @"\d+").Value)).ToList();
                    if (sheets.Count == 0) return null;
                    info = "시트 " + sheets.Count + "개 · 첫 시트";
                    var sb = new StringBuilder();
                    int rows = 0;
                    using (var s = sheets[0].Open())
                    using (var r = XmlReader.Create(s, new XmlReaderSettings { DtdProcessing = DtdProcessing.Ignore, XmlResolver = null }))
                    {
                        var line = new List<string>(); string t = null; string val = null;
                        r.Read();
                        while (!r.EOF && rows < 40)
                        {
                            if (r.NodeType == XmlNodeType.Element && (r.LocalName == "v" || r.LocalName == "t") && !r.IsEmptyElement) { val = (val ?? "") + r.ReadElementContentAsString(); continue; }
                            if (r.NodeType == XmlNodeType.Element && r.LocalName == "c") { t = r.GetAttribute("t"); val = null; if (r.IsEmptyElement) line.Add(""); }
                            if (r.NodeType == XmlNodeType.EndElement && r.LocalName == "c")
                            {
                                string v = val ?? "";
                                int si;
                                if (t == "s" && int.TryParse(v, out si) && si >= 0 && si < shared.Count) v = shared[si];
                                line.Add(v.Replace('\n', ' '));
                            }
                            if (r.NodeType == XmlNodeType.EndElement && r.LocalName == "row")
                            {
                                while (line.Count > 0 && line[line.Count - 1] == "") line.RemoveAt(line.Count - 1);
                                if (line.Count > 0) { sb.AppendLine(string.Join("  |  ", line.Take(8))); rows++; }
                                line.Clear();
                            }
                            r.Read();
                        }
                    }
                    return sb.ToString();
                }
            }
            return null;
        }

        /// <summary>hwpx 에 미리보기가 없을 때: 본문(section*.xml) 글</summary>
        public static string HwpxText(string path)
        {
            using (var z = ZipFile.OpenRead(path))
            {
                var e = z.Entries.Where(x => Regex.IsMatch(x.FullName, @"^Contents/section\d+\.xml$", RegexOptions.IgnoreCase)).OrderBy(x => x.FullName).FirstOrDefault();
                if (e == null) return null;
                using (var s = e.Open()) return XmlText(s, "t", "p", 6000);
            }
        }

        /// <summary>zip 안 파일 목록</summary>
        public static string ZipList(string path, out string info)
        {
            info = null;
            Encoding enc; try { enc = Encoding.GetEncoding(949); } catch { enc = null; }     // 한글 윈도우에서 만든 zip 이름
            using (var z = enc != null ? ZipFile.Open(path, ZipArchiveMode.Read, enc) : ZipFile.OpenRead(path))
            {
                var files = z.Entries.Where(e => e.Name != "").ToList();
                info = "압축 안 " + files.Count.ToString("N0") + "개";
                var sb = new StringBuilder();
                foreach (var e in files.Take(60)) sb.AppendLine(e.FullName.Replace('/', '\\'));
                if (files.Count > 60) sb.AppendLine("… " + (files.Count - 60).ToString("N0") + "개 더");
                return sb.ToString();
            }
        }
    }
}
