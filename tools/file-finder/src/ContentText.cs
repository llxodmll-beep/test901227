// 본문 찾기 재료: 파일 안의 글을 꺼낸다 — 한글(hwp 본문 · hwpx) · 워드/엑셀/PPT(새 형식) · PDF · 글 파일
// 옛 형식(doc · xls · ppt · rtf)과 직접 못 읽은 PDF 는 윈도우에 깔린 검색 필터(IFilter)가 있으면 그것으로 읽는다.
using System;
using System.Collections.Generic;
using System.Globalization;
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
    public static class ContentText
    {
        public const int MaxChars = 150000;     // 파일 하나에서 담는 글 (A4 100쪽 남짓)
        public static readonly HashSet<string> Ext = new HashSet<string>(new[] { "hwp", "hwpx", "hwt", "docx", "xlsx", "xlsm", "pptx", "pdf", "txt", "md", "csv", "log", "doc", "xls", "ppt", "rtf" }, StringComparer.OrdinalIgnoreCase);
        public static long MaxBytes(string ext) { return ext == "pdf" ? 80L << 20 : ext == "txt" || ext == "csv" || ext == "log" || ext == "md" ? 8L << 20 : 60L << 20; }

        /// <summary>파일 안의 글. 읽을 수 없으면 null (암호 · 손상 · 그림만 있는 PDF 등)</summary>
        public static string Read(string path)
        {
            string ext = Path.GetExtension(path).TrimStart('.').ToLowerInvariant();
            string t = null;
            try
            {
                switch (ext)
                {
                    case "hwp": case "hwt": t = Hwp(path); break;
                    case "hwpx": t = Hwpx(path); break;
                    case "docx": t = Zip(path, e => e == "word/document.xml" || Regex.IsMatch(e, @"^word/(header|footer|footnotes)\d*\.xml$"), "t", "p"); break;
                    case "pptx": t = Zip(path, e => Regex.IsMatch(e, @"^ppt/(slides/slide|notesSlides/notesSlide)\d+\.xml$"), "t", "p"); break;
                    case "xlsx": case "xlsm": t = Zip(path, e => e == "xl/sharedStrings.xml" || Regex.IsMatch(e, @"^xl/worksheets/sheet\d+\.xml$"), "t", "si"); break;
                    case "pdf": t = PdfText.Read(path, MaxChars); break;
                    case "txt": case "md": case "csv": case "log": t = Plain(path); break;
                }
            }
            catch { t = null; }
            if (string.IsNullOrWhiteSpace(t) && (ext == "pdf" || ext == "doc" || ext == "xls" || ext == "ppt" || ext == "rtf" || ext == "hwp"))
                t = Filter.Read(path, MaxChars);
            return Tidy(t);
        }

        /// <summary>찾기 좋게: 빈칸 · 줄을 하나로, 보이지 않는 글자 빼기</summary>
        /// <summary>시험용: 윈도우 검색 필터로만 읽기</summary>
        public static string ReadWithFilter(string path, int max) { return Filter.Read(path, max); }

        public static string Tidy(string s)
        {
            if (string.IsNullOrEmpty(s)) return null;
            var sb = new StringBuilder(Math.Min(s.Length, MaxChars));
            bool sp = false, nl = false;
            foreach (char c0 in s)
            {
                char c = c0;
                if (c == '\r' || c == '\n' || c == '\u2028' || c == '\u2029') { nl = true; continue; }
                if (c == '\t' || c == '\u00A0' || c == '\u3000' || c == ' ' || c == '\u200B' || char.IsControl(c)) { sp = true; continue; }
                if (char.GetUnicodeCategory(c) == UnicodeCategory.PrivateUse) continue;
                if (sb.Length > 0) { if (nl) sb.Append('\n'); else if (sp) sb.Append(' '); }
                nl = sp = false;
                sb.Append(c);
                if (sb.Length >= MaxChars) break;
            }
            return sb.Length == 0 ? null : sb.ToString();
        }

        // ══ 한글 hwp 5.0: BodyText/Section* (압축 · 레코드) ══
        static string Hwp(string path)
        {
            var s = PreviewSources.Cfb(path, n => n == "FileHeader" || n.StartsWith("Section", StringComparison.OrdinalIgnoreCase) || n == "PrvText");
            byte[] fh;
            if (!s.TryGetValue("FileHeader", out fh) || fh == null || fh.Length < 40) return null;
            uint prop = BitConverter.ToUInt32(fh, 36);
            bool zipped = (prop & 1) != 0, locked = (prop & 2) != 0, dist = (prop & 4) != 0;
            byte[] prv; string prvText = s.TryGetValue("PrvText", out prv) && prv != null ? Encoding.Unicode.GetString(prv, 0, prv.Length & ~1) : null;
            if (locked || dist) return prvText;       // 암호 · 배포용 문서: 미리보기 글만
            var sb = new StringBuilder();
            foreach (var kv in s.Where(k => k.Key.StartsWith("Section", StringComparison.OrdinalIgnoreCase) && k.Value != null)
                                .OrderBy(k => { int n; int.TryParse(k.Key.Substring(7), out n); return n; }))
            {
                byte[] b = kv.Value;
                if (zipped) { try { b = Inflate(b, 0); } catch { continue; } }
                HwpRecords(b, sb);
                if (sb.Length >= MaxChars) break;
            }
            return sb.Length > 0 ? sb.ToString() : prvText;
        }
        static void HwpRecords(byte[] b, StringBuilder sb)
        {
            int p = 0;
            while (p + 4 <= b.Length && sb.Length < MaxChars)
            {
                uint h = BitConverter.ToUInt32(b, p); p += 4;
                int tag = (int)(h & 0x3FF); long size = h >> 20;
                if (size == 0xFFF) { if (p + 4 > b.Length) break; size = BitConverter.ToUInt32(b, p); p += 4; }
                if (size < 0 || p + size > b.Length) break;
                if (tag == 67) // HWPTAG_PARA_TEXT
                {
                    int end = p + (int)size;
                    for (int q = p; q + 1 < end;)
                    {
                        char c = (char)BitConverter.ToUInt16(b, q);
                        if (c >= 32) { sb.Append(c); q += 2; continue; }
                        // 글자 조절 문자: 1칸짜리(0 · 10 · 13 · 24~31) 와 8칸짜리(나머지)
                        if (c == 0 || c == 10 || c == 13 || c >= 24) { if (c == 10 || c == 13) sb.Append('\n'); else if (c >= 30) sb.Append(' '); q += 2; }
                        else { if (c == 9) sb.Append(' '); q += 16; }
                    }
                    sb.Append('\n');
                }
                p += (int)size;
            }
        }
        /// <summary>압축 풀기(zlib 머리 2바이트가 있으면 건너뜀)</summary>
        public static byte[] Inflate(byte[] b, int start)
        {
            if (b.Length - start > 2 && (b[start] & 0x0F) == 8 && ((b[start] << 8) | b[start + 1]) % 31 == 0) start += 2;
            using (var ms = new MemoryStream(b, start, b.Length - start))
            using (var z = new DeflateStream(ms, CompressionMode.Decompress))
            using (var o = new MemoryStream())
            {
                var buf = new byte[65536]; int r; long cap = 64L << 20;
                try { while ((r = z.Read(buf, 0, buf.Length)) > 0) { o.Write(buf, 0, r); if (o.Length > cap) break; } }
                catch (InvalidDataException) { if (o.Length == 0) throw; }     // 끝이 깨진 흐름: 읽은 데까지
                return o.ToArray();
            }
        }

        // ══ hwpx · 워드 · 엑셀 · PPT: zip 안 XML 의 글 ══
        static string Hwpx(string path)
        {
            return Zip(path, e => Regex.IsMatch(e, @"^Contents/section\d+\.xml$", RegexOptions.IgnoreCase), "t", "p");
        }
        static string Zip(string path, Func<string, bool> pick, string textTag, string paraTag)
        {
            var sb = new StringBuilder();
            using (var z = ZipFile.OpenRead(path))
                foreach (var e in z.Entries.Where(e => pick(e.FullName)).OrderBy(e => e.FullName.Length).ThenBy(e => e.FullName, StringComparer.Ordinal))
                {
                    if (e.Length > 200L << 20) continue;
                    using (var s = e.Open()) XmlText(s, textTag, paraTag, sb);
                    sb.Append('\n');
                    if (sb.Length >= MaxChars) break;
                }
            return sb.ToString();
        }
        static void XmlText(Stream s, string textTag, string paraTag, StringBuilder sb)
        {
            using (var r = XmlReader.Create(s, new XmlReaderSettings { DtdProcessing = DtdProcessing.Ignore, XmlResolver = null }))
            {
                r.Read();
                while (!r.EOF && sb.Length < MaxChars)
                {
                    if (r.NodeType == XmlNodeType.Element && r.LocalName == textTag && !r.IsEmptyElement) { sb.Append(r.ReadElementContentAsString()); continue; }
                    if (r.NodeType == XmlNodeType.Element && (r.LocalName == "tab" || r.LocalName == "c")) sb.Append(' ');
                    if (r.NodeType == XmlNodeType.EndElement && (r.LocalName == paraTag || r.LocalName == "br" || r.LocalName == "row")) sb.Append('\n');
                    r.Read();
                }
            }
        }

        // ══ 글 파일: BOM → UTF-8 → 한글 윈도우(949) ══
        static string Plain(string path)
        {
            byte[] b = File.ReadAllBytes(path);
            if (b.Length >= 2 && b[0] == 0xFF && b[1] == 0xFE) return Encoding.Unicode.GetString(b, 2, b.Length - 2);
            if (b.Length >= 2 && b[0] == 0xFE && b[1] == 0xFF) return Encoding.BigEndianUnicode.GetString(b, 2, b.Length - 2);
            try { return new UTF8Encoding(false, true).GetString(b); }
            catch { try { return Encoding.GetEncoding(949).GetString(b); } catch { return Encoding.UTF8.GetString(b); } }
        }

        // ══ 윈도우 검색 필터(IFilter): 옛 오피스 · 다른 PDF 읽개 ══
        static class Filter
        {
            [DllImport("query.dll", CharSet = CharSet.Unicode)] static extern int LoadIFilter(string path, IntPtr outer, out IntPtr filter);
            [StructLayout(LayoutKind.Sequential)] struct STAT_CHUNK { public uint idChunk; public int breakType; public int flags; public uint locale; public Guid guid; public uint ulKind; public IntPtr lpwstr; public uint idChunkSource; public uint cwcStartSource; public uint cwcLenSource; }
            [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int InitFn(IntPtr self, uint flags, uint cAttr, IntPtr attrs, out uint pFlags);
            [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int ChunkFn(IntPtr self, out STAT_CHUNK st);
            // 글을 받을 칸은 직접 잡은 메모리로 준다. 예전에는 char[] 를 넘겨 1바이트 글자 칸(8KB)으로 바뀌었는데
            // 필터는 2바이트 글자(16KB)를 써 넣어 메모리가 깨지고 프로그램이 강제로 꺼졌다(0xc0000374 · 2026-12-25 발견).
            [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int TextFn(IntPtr self, ref uint cwc, IntPtr buf);
            static T Slot<T>(IntPtr o, int i) where T : class { return Marshal.GetDelegateForFunctionPointer(Marshal.ReadIntPtr(Marshal.ReadIntPtr(o), i * IntPtr.Size), typeof(T)) as T; }
            public static string Read(string path, int max)
            {
                if (Environment.OSVersion.Platform != PlatformID.Win32NT) return null;
                string res = null;
                // 필터가 멈추는 일이 있어 따로 돌리고 20초를 넘기면 버린다
                var th = new Thread(QuickFind.Bg.Safe("text", () => { try { res = Run(path, max); } catch { res = null; } }));
                th.IsBackground = true; th.SetApartmentState(ApartmentState.MTA); th.Start();
                if (!th.Join(20000)) { try { th.Abort(); } catch { } return null; }
                return res;
            }
            static string Run(string path, int max)
            {
                IntPtr f;
                if (LoadIFilter(path, IntPtr.Zero, out f) != 0 || f == IntPtr.Zero) return null;
                try
                {
                    uint fl;
                    // IFILTER_INIT_CANON_PARAGRAPHS | HARD_LINE_BREAKS | CANON_HYPHENS | CANON_SPACES | APPLY_INDEX_ATTRIBUTES
                    if (Slot<InitFn>(f, 3)(f, 1 | 2 | 4 | 8 | 16, 0, IntPtr.Zero, out fl) < 0) return null;
                    var sb = new StringBuilder();
                    const int Cap = 8192;                                   // 글자 수
                    var buf = new char[Cap];
                    // 필터가 끝에 0 을 하나 더 쓰는 일이 있어 한 칸 넉넉히(+ 여유 64바이트)
                    IntPtr nbuf = Marshal.AllocHGlobal((Cap + 1) * 2 + 64);
                    try
                    {
                        var getChunk = Slot<ChunkFn>(f, 4); var getText = Slot<TextFn>(f, 5);
                        for (int guard = 0; guard < 100000 && sb.Length < max; guard++)
                        {
                            STAT_CHUNK st;
                            int hr = getChunk(f, out st);
                            if (hr != 0) break;                         // FILTER_E_END_OF_CHUNKS 등
                            if ((st.flags & 1) == 0) continue;           // CHUNK_TEXT 만
                            for (int g2 = 0; g2 < 100000 && sb.Length < max; g2++)
                            {
                                uint n = Cap;
                                int tr = getText(f, ref n, nbuf);
                                int got = (int)Math.Min(n, (uint)Cap);
                                if (got > 0) { Marshal.Copy(nbuf, buf, 0, got); sb.Append(buf, 0, got); }
                                if (tr != 0) break;                     // FILTER_S_LAST_TEXT · 오류 → 이 조각 끝
                            }
                            sb.Append('\n');
                        }
                    }
                    finally { Marshal.FreeHGlobal(nbuf); }
                    return sb.ToString();
                }
                finally { Marshal.Release(f); }
            }
        }
    }

    // ══ PDF 안의 글 (압축 · 글꼴 글자표 ToUnicode 까지) ══
    sealed class PdfText
    {
        struct Ref { public int N; public Ref(int n) { N = n; } }
        class PStr { public byte[] B; }
        class Obj { public object Val; public byte[] Raw; public Dictionary<string, object> Dict { get { return Val as Dictionary<string, object>; } } }
        class Font { public Dictionary<int, string> Map; public int W = 1; }

        public static string Read(string path, int max)
        {
            byte[] b;
            using (var fs = File.OpenRead(path)) { if (fs.Length > 80L << 20) return null; b = new byte[fs.Length]; int n = 0, r; while (n < b.Length && (r = fs.Read(b, n, b.Length - n)) > 0) n += r; }
            if (b.Length < 32) return null;
            var doc = new PdfText(b);
            if (doc.encrypted) return null;
            return doc.Text(max);
        }

        readonly byte[] b; readonly string L;
        readonly Dictionary<int, Obj> objs = new Dictionary<int, Obj>();
        readonly Dictionary<int, Font> fonts = new Dictionary<int, Font>();
        bool encrypted; object root;
        static readonly Encoding Latin = Encoding.GetEncoding(28591);

        PdfText(byte[] bytes)
        {
            b = bytes; L = Latin.GetString(b);
            int skipUntil = 0;
            foreach (Match m in Regex.Matches(L, @"(?<![0-9])(\d{1,7})\s+(\d{1,5})\s+obj\b"))
            {
                if (m.Index < skipUntil) continue;          // 압축된 흐름 안에 우연히 생긴 글자
                int num = int.Parse(m.Groups[1].Value), i = m.Index + m.Length;
                try
                {
                    int p = i; object v = Parse(L, ref p);
                    var o = new Obj { Val = v };
                    Skip(L, ref p);
                    if (string.CompareOrdinal(L, p, "stream", 0, 6) == 0)
                    {
                        p += 6; if (p < L.Length && L[p] == '\r') p++; if (p < L.Length && L[p] == '\n') p++;
                        int len = -1; var d = v as Dictionary<string, object>; object lv;
                        if (d != null && d.TryGetValue("Length", out lv) && lv is double) len = (int)(double)lv;
                        int end;
                        if (len >= 0 && p + len <= L.Length && L.IndexOf("endstream", p + len, Math.Min(32, L.Length - p - len), StringComparison.Ordinal) >= 0) end = p + len;
                        else { end = L.IndexOf("endstream", p, StringComparison.Ordinal); if (end < 0) continue; while (end > p && (L[end - 1] == '\n' || L[end - 1] == '\r')) end--; }
                        o.Raw = new byte[end - p]; Buffer.BlockCopy(b, p, o.Raw, 0, end - p); skipUntil = end;
                    }
                    objs[num] = o;        // 뒤에 고쳐 쓴 것이 이긴다
                }
                catch { }
            }
            // 묶음 객체(ObjStm) 풀기
            foreach (var o in objs.Values.ToList())
            {
                var d = o.Dict; if (d == null || o.Raw == null || Name(d, "Type") != "ObjStm") continue;
                try
                {
                    byte[] s = Decode(o); if (s == null) continue;
                    string t = Latin.GetString(s);
                    int n = (int)Num(d, "N"), first = (int)Num(d, "First"), p = 0;
                    var head = new List<int>();
                    for (int k = 0; k < n * 2; k++) { var x = Parse(t, ref p); head.Add((int)(double)x); }
                    for (int k = 0; k < n; k++)
                    {
                        int num = head[k * 2], at = first + head[k * 2 + 1];
                        if (objs.ContainsKey(num) || at >= t.Length) continue;
                        int q = at; objs[num] = new Obj { Val = Parse(t, ref q) };
                    }
                }
                catch { }
            }
            // 바깥 사전(trailer · xref 흐름)
            foreach (Match m in Regex.Matches(L, @"trailer\s*<<"))
            {
                int p = m.Index + 7; Skip(L, ref p);
                try { var tr = Parse(L, ref p) as Dictionary<string, object>; if (tr != null) { if (tr.ContainsKey("Encrypt")) encrypted = true; if (tr.ContainsKey("Root")) root = tr["Root"]; } } catch { }
            }
            foreach (var o in objs.Values) { var d = o.Dict; if (d != null && Name(d, "Type") == "XRef") { if (d.ContainsKey("Encrypt")) encrypted = true; if (d.ContainsKey("Root")) root = d["Root"]; } }
        }

        // ── 읽개 ──
        static void Skip(string s, ref int p)
        {
            while (p < s.Length)
            {
                char c = s[p];
                if (c == '%') { while (p < s.Length && s[p] != '\n' && s[p] != '\r') p++; continue; }
                if (c == ' ' || c == '\n' || c == '\r' || c == '\t' || c == '\f' || c == '\0') { p++; continue; }
                break;
            }
        }
        static bool Delim(char c) { return c == ' ' || c == '\n' || c == '\r' || c == '\t' || c == '\f' || c == '\0' || c == '/' || c == '[' || c == ']' || c == '<' || c == '>' || c == '(' || c == ')' || c == '{' || c == '}' || c == '%'; }
        /// <summary>값 하나: 숫자(double) · 이름("/X" → "X" 를 string 으로) · 글(PStr) · 배열(List) · 사전 · 참조(Ref) · 그 밖의 낱말(Op)</summary>
        class Op { public string S; }
        static object Parse(string s, ref int p)
        {
            Skip(s, ref p);
            if (p >= s.Length) throw new EndOfStreamException();
            char c = s[p];
            if (c == '/') { int a = ++p; while (p < s.Length && !Delim(s[p])) p++; return Unhash(s.Substring(a, p - a)); }
            if (c == '(') return LitStr(s, ref p);
            if (c == '<' && p + 1 < s.Length && s[p + 1] == '<')
            {
                p += 2; var d = new Dictionary<string, object>();
                while (true)
                {
                    Skip(s, ref p); if (p >= s.Length) break;
                    if (s[p] == '>' && p + 1 < s.Length && s[p + 1] == '>') { p += 2; break; }
                    var k = Parse(s, ref p) as string; if (k == null) continue;
                    d[k] = Parse(s, ref p);
                }
                return d;
            }
            if (c == '<') { int e = s.IndexOf('>', p); string h = Regex.Replace(s.Substring(p + 1, e - p - 1), @"[^0-9A-Fa-f]", ""); p = e + 1; if (h.Length % 2 == 1) h += "0"; var bb = new byte[h.Length / 2]; for (int i = 0; i < bb.Length; i++) bb[i] = Convert.ToByte(h.Substring(i * 2, 2), 16); return new PStr { B = bb }; }
            if (c == '[') { p++; var l = new List<object>(); while (true) { Skip(s, ref p); if (p >= s.Length) break; if (s[p] == ']') { p++; break; } l.Add(Parse(s, ref p)); } return l; }
            if (char.IsDigit(c) || c == '-' || c == '+' || c == '.')
            {
                int a = p; p++; while (p < s.Length && (char.IsDigit(s[p]) || s[p] == '.')) p++;
                double v; double.TryParse(s.Substring(a, p - a), NumberStyles.Float, CultureInfo.InvariantCulture, out v);
                // 참조 "12 0 R"
                int q = p; Skip(s, ref q); int a2 = q; while (q < s.Length && char.IsDigit(s[q])) q++;
                if (q > a2) { int q2 = q; Skip(s, ref q2); if (q2 < s.Length && s[q2] == 'R' && (q2 + 1 >= s.Length || Delim(s[q2 + 1]))) { p = q2 + 1; return new Ref((int)v); } }
                return v;
            }
            { int a = p; while (p < s.Length && !Delim(s[p])) p++; if (p == a) p++; return new Op { S = s.Substring(a, p - a) }; }
        }
        static string Unhash(string n) { return n.IndexOf('#') < 0 ? n : Regex.Replace(n, @"#([0-9A-Fa-f]{2})", m => ((char)Convert.ToInt32(m.Groups[1].Value, 16)).ToString()); }
        static PStr LitStr(string s, ref int p)
        {
            p++; var o = new List<byte>(); int depth = 1;
            while (p < s.Length)
            {
                char c = s[p++];
                if (c == '\\')
                {
                    if (p >= s.Length) break; char e = s[p++];
                    switch (e)
                    {
                        case 'n': o.Add(10); break; case 'r': o.Add(13); break; case 't': o.Add(9); break; case 'b': o.Add(8); break; case 'f': o.Add(12); break;
                        case '\r': if (p < s.Length && s[p] == '\n') p++; break;
                        case '\n': break;
                        default:
                            if (e >= '0' && e <= '7') { int v = e - '0'; for (int k = 0; k < 2 && p < s.Length && s[p] >= '0' && s[p] <= '7'; k++) v = v * 8 + (s[p++] - '0'); o.Add((byte)v); }
                            else o.Add((byte)e);
                            break;
                    }
                    continue;
                }
                if (c == '(') depth++;
                else if (c == ')' && --depth == 0) break;
                o.Add((byte)c);
            }
            return new PStr { B = o.ToArray() };
        }
        object Get(object v) { for (int k = 0; k < 8 && v is Ref; k++) { Obj o; if (!objs.TryGetValue(((Ref)v).N, out o)) return null; v = o.Val; } return v; }
        Obj GetObj(object v) { if (!(v is Ref)) return null; Obj o; objs.TryGetValue(((Ref)v).N, out o); return o; }
        object Item(Dictionary<string, object> d, string k) { object v; return d != null && d.TryGetValue(k, out v) ? Get(v) : null; }
        static string Name(Dictionary<string, object> d, string k) { object v; return d != null && d.TryGetValue(k, out v) ? v as string : null; }
        double Num(Dictionary<string, object> d, string k) { var v = Item(d, k); return v is double ? (double)v : 0; }

        byte[] Decode(Obj o)
        {
            if (o == null || o.Raw == null) return null;
            var f = Item(o.Dict, "Filter");
            var names = f is string ? new List<string> { (string)f } : f is List<object> ? ((List<object>)f).Select(x => Get(x) as string).ToList() : new List<string>();
            byte[] data = o.Raw;
            foreach (var n in names)
            {
                if (n == "FlateDecode" || n == "Fl") data = ContentText.Inflate(data, 0);
                else if (n == "ASCII85Decode" || n == "A85") data = A85(data);
                else if (n == "ASCIIHexDecode" || n == "AHx") { var h = Regex.Replace(Latin.GetString(data), @"[^0-9A-Fa-f]", ""); if (h.Length % 2 == 1) h += "0"; data = new byte[h.Length / 2]; for (int i = 0; i < data.Length; i++) data[i] = Convert.ToByte(h.Substring(i * 2, 2), 16); }
                else return null;     // 그림 압축 등 다른 방식: 글이 아님
            }
            return data;
        }

        static byte[] A85(byte[] d)
        {
            var o = new List<byte>(d.Length); uint acc = 0; int n = 0;
            for (int i = 0; i < d.Length; i++)
            {
                byte c = d[i];
                if (c == '~') break;
                if (c == 'z' && n == 0) { o.AddRange(new byte[4]); continue; }
                if (c < '!' || c > 'u') continue;
                acc = acc * 85 + (uint)(c - '!');
                if (++n == 5) { o.Add((byte)(acc >> 24)); o.Add((byte)(acc >> 16)); o.Add((byte)(acc >> 8)); o.Add((byte)acc); acc = 0; n = 0; }
            }
            if (n > 1) { for (int k = n; k < 5; k++) acc = acc * 85 + 84; for (int k = 0; k < n - 1; k++) o.Add((byte)(acc >> (24 - k * 8))); }
            return o.ToArray();
        }
        // ── 글꼴: ToUnicode 글자표 ──
        Font FontOf(object fref)
        {
            int key = fref is Ref ? ((Ref)fref).N : -1;
            Font ft;
            if (key >= 0 && fonts.TryGetValue(key, out ft)) return ft;
            ft = new Font();
            var d = Get(fref) as Dictionary<string, object>;
            if (d != null)
            {
                if (Name(d, "Subtype") == "Type0") ft.W = 2;
                object tu; if (d.TryGetValue("ToUnicode", out tu)) { var o = GetObj(tu); var s = o != null ? Decode(o) : null; if (s != null) CMap(Latin.GetString(s), ft); }
            }
            if (key >= 0) fonts[key] = ft;
            return ft;
        }
        static void CMap(string t, Font ft)
        {
            ft.Map = new Dictionary<int, string>();
            var cs = Regex.Match(t, @"begincodespacerange\s*<([0-9A-Fa-f]+)>");
            if (cs.Success) ft.W = Math.Max(1, cs.Groups[1].Value.Length / 2);
            foreach (Match blk in Regex.Matches(t, @"beginbfchar(.*?)endbfchar", RegexOptions.Singleline))
                foreach (Match m in Regex.Matches(blk.Groups[1].Value, @"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]*)>"))
                    ft.Map[Convert.ToInt32(m.Groups[1].Value, 16)] = U16(m.Groups[2].Value);
            foreach (Match blk in Regex.Matches(t, @"beginbfrange(.*?)endbfrange", RegexOptions.Singleline))
                foreach (Match m in Regex.Matches(blk.Groups[1].Value, @"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(<[0-9A-Fa-f]*>|\[[^\]]*\])"))
                {
                    int lo = Convert.ToInt32(m.Groups[1].Value, 16), hi = Convert.ToInt32(m.Groups[2].Value, 16);
                    if (hi - lo > 65535 || hi < lo) continue;
                    string dst = m.Groups[3].Value;
                    if (dst.StartsWith("["))
                    {
                        var parts = Regex.Matches(dst, @"<([0-9A-Fa-f]*)>"); int i = 0;
                        foreach (Match pm in parts) { if (lo + i > hi) break; ft.Map[lo + i] = U16(pm.Groups[1].Value); i++; }
                    }
                    else
                    {
                        string u = U16(dst.Trim('<', '>')); if (u.Length == 0) continue;
                        string pre = u.Substring(0, u.Length - 1); int last = u[u.Length - 1];
                        for (int c = lo; c <= hi; c++) ft.Map[c] = pre + (char)Math.Min(0xFFFF, last + (c - lo));
                    }
                }
        }
        static string U16(string h)
        {
            if (h.Length < 4) return h.Length == 2 ? ((char)Convert.ToInt32(h, 16)).ToString() : "";
            var sb = new StringBuilder();
            for (int i = 0; i + 4 <= h.Length; i += 4) sb.Append((char)Convert.ToInt32(h.Substring(i, 4), 16));
            return sb.ToString();
        }
        static string Show(byte[] s, Font f)
        {
            if (f == null || f.Map == null)
            {
                if (f != null && f.W == 2) return "";               // 글자표 없는 2바이트 글꼴: 알 수 없음
                var sb0 = new StringBuilder(); foreach (byte x in s) if (x >= 32) sb0.Append((char)x); return sb0.ToString();
            }
            var sb = new StringBuilder(); int w = Math.Max(1, Math.Min(4, f.W));
            for (int i = 0; i + w <= s.Length; i += w)
            {
                int code = 0; for (int k = 0; k < w; k++) code = (code << 8) | s[i + k];
                string u; if (f.Map.TryGetValue(code, out u)) sb.Append(u);
            }
            return sb.ToString();
        }

        // ── 쪽 · 본문 흐름 ──
        string Text(int max)
        {
            var pages = new List<Dictionary<string, object>>();
            var cat = Get(root) as Dictionary<string, object>;
            if (cat != null) Walk(Item(cat, "Pages") as Dictionary<string, object>, pages, null, 0);
            if (pages.Count == 0)
                foreach (var kv in objs.OrderBy(k => k.Key)) if (Name(kv.Value.Dict, "Type") == "Page") pages.Add(kv.Value.Dict);
            var sb = new StringBuilder();
            foreach (var pg in pages)
            {
                if (sb.Length >= max) break;
                var res = Item(pg, "Resources") as Dictionary<string, object>;
                object c; if (!pg.TryGetValue("Contents", out c)) continue;
                var parts = Get(c) is List<object> ? ((List<object>)Get(c)) : new List<object> { c };
                var all = new MemoryStream();
                foreach (var pr in parts) { var o = GetObj(pr); var d = o != null ? Decode(o) : null; if (d != null) { all.Write(d, 0, d.Length); all.WriteByte(10); } }
                Run(Latin.GetString(all.ToArray()), res, sb, max, 0);
                sb.Append('\n');
            }
            return sb.ToString();
        }
        void Walk(Dictionary<string, object> node, List<Dictionary<string, object>> pages, object inhRes, int depth)
        {
            if (node == null || depth > 40 || pages.Count > 5000) return;
            object r; if (node.TryGetValue("Resources", out r)) inhRes = r;
            var kids = Item(node, "Kids") as List<object>;
            if (kids == null || Name(node, "Type") == "Page")
            {
                if (!node.ContainsKey("Resources") && inhRes != null) { node = new Dictionary<string, object>(node); node["Resources"] = inhRes; }
                pages.Add(node); return;
            }
            foreach (var k in kids) Walk(Get(k) as Dictionary<string, object>, pages, inhRes, depth + 1);
        }
        void Run(string s, Dictionary<string, object> res, StringBuilder sb, int max, int depth)
        {
            var fontDict = Item(res, "Font") as Dictionary<string, object>;
            Font cur = null; var stack = new List<object>(); int p = 0; double lastY = double.NaN, y = 0;
            while (p < s.Length && sb.Length < max)
            {
                object t;
                try { t = Parse(s, ref p); } catch { break; }
                var op = t as Op;
                if (op == null) { stack.Add(t); if (stack.Count > 64) stack.RemoveAt(0); continue; }
                switch (op.S)
                {
                    case "Tf": { var fn = stack.Count >= 2 ? stack[stack.Count - 2] as string : null; object fr; cur = fn != null && fontDict != null && fontDict.TryGetValue(fn, out fr) ? FontOf(fr) : null; break; }
                    case "BT": y = 0; break;
                    case "Tm": if (stack.Count >= 6 && stack[stack.Count - 1] is double) y = (double)stack[stack.Count - 1]; break;
                    case "Td": case "TD": if (stack.Count >= 2 && stack[stack.Count - 1] is double) y += (double)stack[stack.Count - 1]; break;
                    case "T*": y -= 1; break;
                    case "Tj": case "'": case "\"":
                        {
                            var ps = stack.Count > 0 ? stack[stack.Count - 1] as PStr : null;
                            if (op.S != "Tj") y -= 1;
                            if (ps != null) Emit(sb, Show(ps.B, cur), ref lastY, y);
                            break;
                        }
                    case "TJ":
                        {
                            var arr = stack.Count > 0 ? stack[stack.Count - 1] as List<object> : null;
                            if (arr == null) break;
                            var piece = new StringBuilder();
                            foreach (var a in arr) { var ps = a as PStr; if (ps != null) piece.Append(Show(ps.B, cur)); else if (a is double && (double)a < -180) piece.Append(' '); }
                            Emit(sb, piece.ToString(), ref lastY, y);
                            break;
                        }
                    case "BI": { int e = s.IndexOf("EI", p, StringComparison.Ordinal); while (e > 0 && e + 2 < s.Length && !Delim(s[e + 2])) e = s.IndexOf("EI", e + 2, StringComparison.Ordinal); p = e < 0 ? s.Length : e + 2; break; }
                    case "Do":
                        {
                            if (depth > 3) break;
                            var xn = stack.Count > 0 ? stack[stack.Count - 1] as string : null;
                            var xd = Item(res, "XObject") as Dictionary<string, object>; object xr;
                            if (xn == null || xd == null || !xd.TryGetValue(xn, out xr)) break;
                            var xo = GetObj(xr); if (xo == null || Name(xo.Dict, "Subtype") != "Form") break;
                            var data = Decode(xo); if (data == null) break;
                            var xres = Item(xo.Dict, "Resources") as Dictionary<string, object> ?? res;
                            Run(Latin.GetString(data), xres, sb, max, depth + 1);
                            break;
                        }
                }
                stack.Clear();
            }
        }
        static void Emit(StringBuilder sb, string t, ref double lastY, double y)
        {
            if (string.IsNullOrEmpty(t)) return;
            if (!double.IsNaN(lastY) && Math.Abs(y - lastY) > 0.5) sb.Append('\n');
            lastY = y; sb.Append(t);
        }
    }
}
