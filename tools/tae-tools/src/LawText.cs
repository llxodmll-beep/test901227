// 법령 조문 받아 오기 — 국가법령정보센터 화면은 「법령정보」 빈 틀을 먼저 띄우고 본문을 따로 받아 와서
// 느리거나 받지 못하면 빈 화면만 보인다(2026-12-18 사용자 보고). 그래서 본문을 이 프로그램이 직접 받아 창 안에 보여 준다.
//   1) 한글 주소(www.law.go.kr/법령/<이름>) 화면에서 법령 번호(lsiSeq) · 시행일(efYd)을 읽고
//   2) 그 화면이 본문을 받을 때 쓰는 주소(LSW/lsInfoR.do)에 같은 값을 보내 조문 HTML 을 받는다.
// 받은 본문은 이 PC 의 TaeTools\lawcache 에 하루 동안 두고(다시 열면 바로 뜸), 받지 못하면 예전에 받은 것을 「저장본」으로 보여 준다.

using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Net;
using System.Text;
using System.Text.RegularExpressions;

namespace TaeTools
{
    class LawArticle
    {
        public int No, Sub;               // 제12조의2 → 12, 2
        public string Title = "", Body = "", Chapter = "";
        public string Jo { get { return No == 0 ? "본문" : "제" + No + "조" + (Sub > 0 ? "의" + Sub : ""); } }
    }

    /// <summary>별표 · 서식(붙임) 한 개 — 한글 · PDF 파일 주소(국가법령정보센터 flDownload)</summary>
    class LawAttach
    {
        public string Title = "", Hwp, Pdf;
        public int No = -1;              // [별표 4] → 4 (서식이면 -1)
        public bool IsForm;              // 서식
    }

    class LawDoc
    {
        public string Name = "", Info = "";
        public List<LawArticle> Arts = new List<LawArticle>();
        public List<LawAttach> Byl = new List<LawAttach>();
        public DateTime Got;
        public bool Stale;                // 인터넷에서 받지 못해 예전 저장본을 보여 주는 중
        public int Find(int no, int sub) { return Arts.FindIndex(a => a.No == no && a.Sub == sub); }
    }

    static class LawText
    {
        public static string CacheDir = Path.Combine(Host.DataDir, "lawcache");
        public static Func<string, string, string, string> HttpHook;   // 시험: (주소, 보낼 글, 참조) → 받은 글
        static readonly Dictionary<string, LawDoc> mem = new Dictionary<string, LawDoc>();
        static readonly object gate = new object();

        /// <summary>한글 주소 → 법령 이름 · 조(「제12조의2」 없으면 null)</summary>
        public static bool SplitUrl(string url, out string name, out string jo) { string cat; return SplitUrl(url, out cat, out name, out jo) && cat == "law"; }

        /// <summary>한글 주소 → 종류(law · rule · ordin) · 이름 · 조</summary>
        public static bool SplitUrl(string url, out string cat, out string name, out string jo)
        {
            name = jo = cat = null;
            if (url == null) return false;
            string rest = null;
            foreach (var kv in new[] { new[] { "법령", "law" }, new[] { "행정규칙", "rule" }, new[] { "자치법규", "ordin" } })
            {
                foreach (var pre in new[] { LawBook.Base + kv[0] + "/", LawBook.Base + Uri.EscapeDataString(kv[0]) + "/" })
                    if (url.StartsWith(pre)) { rest = url.Substring(pre.Length); cat = kv[1]; break; }
                if (rest != null) break;
            }
            if (rest == null) return false;
            var parts = rest.Split('/');
            try { name = Uri.UnescapeDataString(parts[0]).Trim(); } catch { return false; }
            if (parts.Length > 1 && parts[1].Length > 0) { try { jo = Uri.UnescapeDataString(parts[1]).Trim(); } catch { } }
            return name.Length > 0;
        }

        /// <summary>「제12조의2」 → 12, 2</summary>
        public static bool ParseJo(string jo, out int no, out int sub)
        {
            no = sub = 0;
            if (string.IsNullOrEmpty(jo)) return false;
            var m = Regex.Match(jo, @"(\d+)\s*조(?:\s*의\s*(\d+))?");
            if (!m.Success) return false;
            no = int.Parse(m.Groups[1].Value);
            if (m.Groups[2].Success) sub = int.Parse(m.Groups[2].Value);
            return true;
        }

        static string Key(string name) { return LawBook.Norm(name); }
        static string Key(string cat, string name) { return (cat == "rule" ? "r:" : cat == "ordin" ? "o:" : "") + LawBook.Norm(name); }

        static string CacheFile(string key)
        {
            using (var sha = System.Security.Cryptography.SHA1.Create())
            {
                var h = sha.ComputeHash(Encoding.UTF8.GetBytes(key));
                return Path.Combine(CacheDir, BitConverter.ToString(h).Replace("-", "").Substring(0, 16).ToLowerInvariant() + ".txt");
            }
        }

        /// <summary>법령 하나를 받아 온다(같은 실행 안 → 하루 안 저장본 → 인터넷 → 예전 저장본). 받지 못하면 null 과 까닭.</summary>
        public static LawDoc Load(string name, bool fresh, out string err) { return Load("law", name, null, null, null, fresh, out err); }

        /// <summary>cat = law(법령) · rule(행정규칙). seq 를 알면(검색 결과) 한글 주소 화면을 건너뛴다. fallbackSeq = 이름으로 못 찾을 때 쓸 번호.</summary>
        public static LawDoc Load(string cat, string name, string seq, string efYd, string fallbackSeq, bool fresh, out string err)
        {
            err = null;
            string k = Key(cat, name) + (cat != "law" && seq != null ? "#" + seq : "");
            lock (gate) { LawDoc d; if (!fresh && mem.TryGetValue(k, out d)) return d; }
            string file = CacheFile(k);
            LawDoc old = null;
            try { if (File.Exists(file)) old = FromCache(File.ReadAllText(file, Encoding.UTF8)); } catch { old = null; }
            if (!fresh && old != null && (DateTime.Now - old.Got).TotalHours < 24) { lock (gate) mem[k] = old; return old; }

            bool rule = cat == "rule", ordin = cat == "ordin";
            string pageUrl = rule ? RuleBook.RuleUrl(name, null) : ordin ? OrdinBook.OrdinUrl(name, null) : LawBook.LawUrl(name, null);
            string page = null, body = null;
            try
            {
                if (ordin)
                {
                    if (seq == null)
                    {
                        try { page = Http(pageUrl, null, null); } catch { if (fallbackSeq == null) throw; page = null; }
                        seq = page == null ? null : Attr(page, "ordinSeq", null) ?? Attr(page, "frm_ordinSeq", null);
                        if (seq == null || !Regex.IsMatch(seq, @"^\d+$")) seq = fallbackSeq;
                        if (seq == null) { err = "notfound"; return null; }
                    }
                    body = Http(LawBook.Base + "LSW/ordinInfoR.do", "ordinSeq=" + seq + "&chrClsCd=010202&gubun=ELIS", pageUrl);
                }
                else if (rule)
                {
                    if (seq == null)
                    {
                        // 이름(한글 주소)으로 열면 늘 최신판 번호가 나온다. 그 화면을 못 받으면 목록에 적어 둔 번호로 연다
                        try { page = Http(pageUrl, null, null); } catch { if (fallbackSeq == null) throw; page = null; }
                        seq = page == null ? null : Attr(page, "frm_admRulSeq", null) ?? Attr(page, "admRulSeq", null);
                        if (seq == null || !Regex.IsMatch(seq, @"^\d+$")) seq = fallbackSeq;
                        if (seq == null) { err = "notfound"; return null; }
                    }
                    body = Http(LawBook.Base + "LSW/admRulLsInfoR.do", "admRulSeq=" + seq + "&chrClsCd=010202", pageUrl);
                }
                else
                {
                    string post;
                    if (seq != null && efYd != null)
                        post = "lsiSeq=" + seq + "&efYd=" + efYd + "&efYn=Y&chrClsCd=010202&nwJoYnInfo=Y&ancYnChk=0&netPrivateYn=N";
                    else
                    {
                        page = Http(pageUrl, null, null);
                        var f = Fields(page);
                        if (f == null) { err = "notfound"; return null; }
                        post = "lsiSeq=" + f["lsiSeq"] + "&efYd=" + f["efYd"] + "&efYn=Y&chrClsCd=" + f["chrClsCd"]
                            + "&nwJoYnInfo=" + f["nwJoYnInfo"] + "&ancYnChk=" + f["ancYnChk"] + "&netPrivateYn=N";
                    }
                    body = Http(LawBook.Base + "LSW/lsInfoR.do", post, pageUrl);
                }
                var doc = Parse(body);
                if (doc.Arts.Count == 0 && rule && Attr(body, "admRulBodyFileYn", "N") == "Y") { err = "fileonly"; return null; }   // 본문이 한글 · PDF 파일로만 있음
                if (doc.Arts.Count == 0) throw new Exception("조문이 없는 응답");
                if (doc.Name.Length == 0 && page != null) doc.Name = TitleOf(page);
                if (doc.Name.Length == 0 && ordin) { var h2 = Regex.Match(body, "<h2[^>]*>(.*?)</h2>", RegexOptions.Singleline); if (h2.Success) doc.Name = Plain(h2.Groups[1].Value); }
                if (doc.Name.Length == 0) doc.Name = name;
                if (doc.Info.Length == 0 && page != null) doc.Info = InfoOf(page);
                doc.Got = DateTime.Now;
                try { Directory.CreateDirectory(CacheDir); File.WriteAllText(file, "TAELAW1\t" + doc.Name.Replace("\t", " ") + "\t" + doc.Info.Replace("\t", " ") + "\t" + doc.Got.Ticks + "\n" + body, new UTF8Encoding(false)); } catch { }
                lock (gate) mem[k] = doc;
                return doc;
            }
            catch (Exception ex)
            {
                if (old != null) { old.Stale = true; lock (gate) mem[k] = old; return old; }
                err = ex.Message;
                return null;
            }
        }

        static LawDoc FromCache(string s)
        {
            int nl = s.IndexOf('\n');
            if (nl < 0 || !s.StartsWith("TAELAW1\t")) return null;
            var h = s.Substring(0, nl).Split('\t');
            if (h.Length < 4) return null;
            var d = Parse(s.Substring(nl + 1));
            if (d.Arts.Count == 0) return null;
            if (h[1].Length > 0) d.Name = h[1];
            if (h[2].Length > 0) d.Info = h[2];
            long t; d.Got = long.TryParse(h[3], out t) ? new DateTime(t) : DateTime.MinValue;
            return d;
        }

        static string Http(string url, string post, string referer) { return Http(url, post, referer, 3, 15000); }

        public static string Http(string url, string post, string referer, int tries, int timeout)
        {
            if (HttpHook != null) return HttpHook(url, post, referer);
            try { ServicePointManager.SecurityProtocol |= (SecurityProtocolType)3072; } catch { }   // TLS 1.2
            Exception last = null;
            for (int t = 0; t < tries; t++)
            {
                try
                {
                    var rq = (HttpWebRequest)WebRequest.Create(url);
                    rq.Timeout = timeout; rq.ReadWriteTimeout = timeout * 2;
                    rq.UserAgent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) TaeTools/" + Host.Version;
                    rq.AutomaticDecompression = DecompressionMethods.GZip | DecompressionMethods.Deflate;
                    rq.Accept = "text/html, */*";
                    try { var px = WebRequest.DefaultWebProxy; if (px != null) { px.Credentials = CredentialCache.DefaultCredentials; rq.Proxy = px; } } catch { }
                    if (referer != null) { try { rq.Referer = new Uri(referer).AbsoluteUri; } catch { } }   // 한글은 %xx 로(머리글에 한글을 넣으면 거부됨)
                    if (post != null)
                    {
                        rq.Method = "POST";
                        rq.ContentType = "application/x-www-form-urlencoded; charset=UTF-8";
                        rq.Headers.Add("X-Requested-With", "XMLHttpRequest");
                        var b = Encoding.UTF8.GetBytes(post);
                        rq.ContentLength = b.Length;
                        using (var st = rq.GetRequestStream()) st.Write(b, 0, b.Length);
                    }
                    using (var rs = rq.GetResponse())
                    using (var st = rs.GetResponseStream())
                    using (var sr = new StreamReader(st, Encoding.UTF8))
                        return sr.ReadToEnd();
                }
                catch (Exception ex) { last = ex; if (t + 1 < tries) System.Threading.Thread.Sleep(600 * (t + 1)); }
            }
            throw last ?? new Exception("받지 못함");
        }

        static string Attr(string html, string idOrNameRx, string fallback)
        {
            var m = Regex.Match(html, "<input[^>]*\\b(?:id|name)=\"" + idOrNameRx + "\\s*\"[^>]*>", RegexOptions.IgnoreCase);
            if (!m.Success) return fallback;
            var v = Regex.Match(m.Value, "\\bvalue=\"([^\"]*)\"", RegexOptions.IgnoreCase);
            return v.Success && v.Groups[1].Value.Trim().Length > 0 ? v.Groups[1].Value.Trim() : fallback;
        }

        /// <summary>한글 주소 화면에서 본문을 받는 데 필요한 값. 법령을 찾지 못한 화면이면 null.</summary>
        public static Dictionary<string, string> Fields(string page)
        {
            if (page == null) return null;
            string seq = Attr(page, "frm_lsiSeq", null);
            if (seq == null || !Regex.IsMatch(seq, @"^\d+$")) return null;
            var f = new Dictionary<string, string>();
            f["lsiSeq"] = seq;
            f["efYd"] = Attr(page, "frm_efYd", "");
            f["chrClsCd"] = Attr(page, "chrClsCd", "010202");
            f["nwJoYnInfo"] = Attr(page, "frm_nwJoYnInfo", "Y");
            f["ancYnChk"] = Attr(page, "frm_ancYnChk", "0");
            foreach (var k in new List<string>(f.Keys)) f[k] = Uri.EscapeDataString(f[k]);
            return f;
        }

        static string TitleOf(string page)
        {
            var m = Regex.Match(page ?? "", "<title>\\s*([^<]*?)\\s*(?:&gt;|>|\\|)", RegexOptions.IgnoreCase);
            return m.Success ? WebUtility.HtmlDecode(m.Groups[1].Value).Trim() : "";
        }

        static string InfoOf(string html)
        {
            var m = Regex.Match(html ?? "", @"\[\s*시행\s*[^\]]{4,40}\]\s*\[[^\]]{4,80}\]");
            return m.Success ? Regex.Replace(m.Value, @"\s+", " ").Trim() : "";
        }

        /// <summary>조문 HTML → 조문 목록(장 · 절 이름 포함). 부칙은 넣지 않는다.</summary>
        public static LawDoc Parse(string html)
        {
            var d = new LawDoc();
            if (string.IsNullOrEmpty(html)) return d;
            d.Info = InfoOf(html);
            var anchors = Regex.Matches(html, "<a\\s+name=\"([^\"]+)\"");
            // 자치법규는 조 고리가 <a id="J1:0"> 이다(법령 · 행정규칙은 name). 이름 고리에 조가 하나도 없을 때만 id 고리도 함께 본다
            bool anyJ = false; foreach (Match a0 in anchors) if (Regex.IsMatch(a0.Groups[1].Value, @"^J\d+(?:-\d+)?:\d+$")) { anyJ = true; break; }
            if (!anyJ) anchors = Regex.Matches(html, "<a\\s+(?:name|id)=\"([^\"]+)\"");
            string chap = "", sect = "";
            var heads = new List<string>();     // 조가 없는 규칙(공무원 헌장 등)은 글이 제목 칸(gtit)에만 있다
            for (int i = 0; i < anchors.Count; i++)
            {
                var a = anchors[i];
                string nm = a.Groups[1].Value;
                int from = a.Index + a.Length;
                int to = i + 1 < anchors.Count ? anchors[i + 1].Index : html.Length;
                if (nm == "arArea") break;                           // 여기부터 부칙
                string chunk = html.Substring(from, to - from);
                if (nm.StartsWith("pjuk") || nm.StartsWith("JP"))
                {
                    var g = Regex.Match(chunk, "<p[^>]*class=\"gtit\"[^>]*>(.*?)</p>", RegexOptions.Singleline);
                    if (!g.Success) continue;
                    heads.Add(Plain(g.Groups[1].Value, true));
                    string t = Plain(g.Groups[1].Value);
                    if (Regex.IsMatch(t, @"^제\s*\d+\s*(편|장)")) { chap = t; sect = ""; }
                    else sect = t;
                    continue;
                }
                // 법령 J12:2 = 제12조의2 · 행정규칙 J12-2:0 = 제12조의2(뒤 :n 은 같은 조의 이어진 조각)
                var jm = Regex.Match(nm, @"^J(\d+)(?:-(\d+))?:(\d+)$");
                if (!jm.Success) continue;
                bool dash = jm.Groups[2].Success;
                int cut = chunk.IndexOf("<div class=\"rule_area\"", StringComparison.Ordinal);
                if (cut >= 0) chunk = chunk.Substring(0, cut);
                int lc = chunk.IndexOf("class=\"lawcon\"", StringComparison.Ordinal);
                if (lc >= 0) { int gt = chunk.IndexOf('>', lc); chunk = gt >= 0 ? chunk.Substring(gt + 1) : chunk; }
                var art = new LawArticle { No = int.Parse(jm.Groups[1].Value), Sub = int.Parse(dash ? jm.Groups[2].Value : jm.Groups[3].Value) };
                int part = dash ? int.Parse(jm.Groups[3].Value) : 0;
                var lab = Regex.Match(chunk, "<label[^>]*>(.*?)</label>", RegexOptions.Singleline);
                if (lab.Success)
                {
                    art.Title = Plain(lab.Groups[1].Value);
                    chunk = chunk.Remove(lab.Index, lab.Length);
                    var lm = Regex.Match(art.Title, @"^제\s*(\d+)\s*조(?:\s*의\s*(\d+))?");
                    if (lm.Success) { art.No = int.Parse(lm.Groups[1].Value); art.Sub = lm.Groups[2].Success ? int.Parse(lm.Groups[2].Value) : 0; }
                }
                string body = Plain(chunk, true);
                int have = d.Find(art.No, art.Sub);
                if (have >= 0 && (part > 0 || !lab.Success))
                {
                    if (body.Length > 0) d.Arts[have].Body += (d.Arts[have].Body.Length > 0 ? "\n" : "") + body;   // 같은 조의 이어진 조각
                    continue;
                }
                if (art.No == 0 && art.Title.Length == 0) art.Title = "본문";
                if (art.Title.Length == 0)
                {
                    int nl = body.IndexOf('\n');
                    art.Title = nl > 0 ? body.Substring(0, nl) : body;
                    body = nl > 0 ? body.Substring(nl + 1) : "";
                }
                art.Body = body;
                art.Chapter = chap + (sect.Length > 0 ? (chap.Length > 0 ? " · " : "") + sect : "");
                if (d.Find(art.No, art.Sub) < 0) d.Arts.Add(art);
            }
            d.Byl = ParseByl(html);
            if (d.Arts.Count == 0 && heads.Count > 0 && heads.Sum(h => h.Length) > 0)
                d.Arts.Add(new LawArticle { No = 0, Sub = 0, Title = "본문", Body = string.Join("\n", heads.Where(h => h.Length > 0).ToArray()), Chapter = "" });
            return d;
        }

        /// <summary>별표 · 서식 목록(본문 끝 &lt;a name="byl"&gt; 뒤). 법령 · 행정규칙 모양이 조금 달라 제목 고리(bylInfoDiv)마다 다음 고리까지를 한 덩어리로 본다.</summary>
        public static List<LawAttach> ParseByl(string html)
        {
            var list = new List<LawAttach>();
            if (string.IsNullOrEmpty(html)) return list;
            int at = html.IndexOf("name=\"byl\"", StringComparison.Ordinal);
            if (at < 0) return list;
            string h = html.Substring(at);
            var ms = Regex.Matches(h, @"<a[^>]*onclick=""bylInfoDiv\('(\d+)'\);?""[^>]*>(.*?)</a>", RegexOptions.Singleline);
            var seen = new Dictionary<string, LawAttach>();
            for (int i = 0; i < ms.Count; i++)
            {
                string id = ms[i].Groups[1].Value;
                string t = Plain(ms[i].Groups[2].Value);
                int from = ms[i].Index + ms[i].Length;
                int to = h.Length;
                for (int j = i + 1; j < ms.Count; j++) if (ms[j].Groups[1].Value != id) { to = ms[j].Index; break; }
                LawAttach a;
                if (!seen.TryGetValue(id, out a)) { a = new LawAttach(); seen[id] = a; list.Add(a); }
                if (t.Length > 0 && a.Title.Length == 0)
                {
                    a.Title = t;
                    var nm = Regex.Match(t, @"^\[\s*(별표|별지|서식)[^\]]*?(\d+)");
                    if (nm.Success) { a.No = nm.Groups[1].Value == "별표" ? int.Parse(nm.Groups[2].Value) : -1; a.IsForm = nm.Groups[1].Value != "별표"; }
                }
                foreach (Match f in Regex.Matches(h.Substring(from, Math.Max(0, Math.Min(to, h.Length) - from)), @"<a\s+href=""(flDownload\.do\?[^""]+)""[^>]*>\s*<img[^>]*alt=""(HWP|PDF)파일", RegexOptions.Singleline))
                {
                    string u = LawBook.Base + "LSW/" + WebUtility.HtmlDecode(f.Groups[1].Value);
                    if (f.Groups[2].Value == "PDF") { if (a.Pdf == null) a.Pdf = u; } else if (a.Hwp == null) a.Hwp = u;
                }
            }
            list.RemoveAll(x => x.Title.Length == 0 || (x.Pdf == null && x.Hwp == null));
            return list;
        }

        public static Func<string, byte[]> BytesHook;      // 시험: 파일 주소 → 받은 바이트

        /// <summary>별표 파일을 받아 임시 폴더(TaeLaw)에 두고 그 경로를 준다</summary>
        public static string SaveAttach(LawDoc d, LawAttach a, bool hwp, out string err)
        {
            err = null;
            string url = hwp ? (a.Hwp ?? a.Pdf) : (a.Pdf ?? a.Hwp);
            if (url == null) { err = "파일 없음"; return null; }
            bool isPdf = url == a.Pdf;
            byte[] b = null; Exception last = null;
            if (BytesHook != null) b = BytesHook(url);
            else
            {
                try { ServicePointManager.SecurityProtocol |= (SecurityProtocolType)3072; } catch { }
                for (int t = 0; t < 3 && b == null; t++)
                {
                    try
                    {
                        var rq = (HttpWebRequest)WebRequest.Create(url);
                        rq.Timeout = 20000; rq.ReadWriteTimeout = 40000;
                        rq.UserAgent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) TaeTools/" + Host.Version;
                        rq.Referer = LawBook.Base;
                        try { var px = WebRequest.DefaultWebProxy; if (px != null) { px.Credentials = CredentialCache.DefaultCredentials; rq.Proxy = px; } } catch { }
                        using (var rs = rq.GetResponse())
                        using (var st = rs.GetResponseStream())
                        using (var ms = new MemoryStream()) { st.CopyTo(ms); b = ms.ToArray(); }
                    }
                    catch (Exception ex) { last = ex; if (t < 2) System.Threading.Thread.Sleep(700 * (t + 1)); }
                }
            }
            if (b == null || b.Length < 8) { err = last != null ? last.Message : "빈 파일"; return null; }
            // 받은 것이 정말 PDF · 한글 파일인지(오류 화면이면 열지 않음)
            bool pdfSig = b[0] == '%' && b[1] == 'P' && b[2] == 'D' && b[3] == 'F';
            bool hwpSig = (b[0] == 0xD0 && b[1] == 0xCF) || (b[0] == 'P' && b[1] == 'K');
            if (!pdfSig && !hwpSig) { err = "파일이 아닌 응답"; return null; }
            string dir = Path.Combine(Path.GetTempPath(), "TaeLaw");
            Directory.CreateDirectory(dir);
            string nm = Regex.Replace(a.Title + " (" + (d.Name.Length > 0 ? d.Name : "법령") + ")", @"[\\/:*?""<>|\r\n\t]", " ").Trim();
            if (nm.Length > 120) nm = nm.Substring(0, 120).Trim();
            string path = Path.Combine(dir, nm + (pdfSig ? ".pdf" : b[0] == 'P' ? ".hwpx" : ".hwp"));
            try { File.WriteAllBytes(path, b); }
            catch { path = Path.Combine(dir, Guid.NewGuid().ToString("N").Substring(0, 8) + (pdfSig ? ".pdf" : ".hwp")); File.WriteAllBytes(path, b); }   // 이미 열려 있어 못 쓰면 다른 이름
            return path;
        }

        /// <summary>HTML 조각 → 글(문단마다 줄바꿈)</summary>
        public static string Plain(string h, bool lines = false)
        {
            if (h == null) return "";
            h = Regex.Replace(h, @"<(script|style)\b.*?</\1>", "", RegexOptions.Singleline | RegexOptions.IgnoreCase);
            h = Regex.Replace(h, @"<ul\s+class=""lawico[^""]*"".*?</ul>", "", RegexOptions.Singleline);
            if (lines) h = Regex.Replace(h, @"</p>|<br\s*/?>|</li>|</div>", "\n", RegexOptions.IgnoreCase);
            h = Regex.Replace(h, @"</?(p|div|li|ul|ol|tr|td|th|table|br|input|img)\b[^>]*>", " ", RegexOptions.IgnoreCase);   // 칸 · 문단 경계는 띄움
            h = Regex.Replace(h, @"<[^>]+>", "");                                                                                // 글 안의 링크(「법령」 · 대통령령)는 붙여 둠
            h = WebUtility.HtmlDecode(h).Replace('\u00a0', ' ');
            var sb = new StringBuilder();
            foreach (var raw in h.Split('\n'))
            {
                string l = Regex.Replace(raw, @"[ \t\r\f\v]+", " ").Trim();
                if (l.Length == 0) continue;
                if (sb.Length > 0) sb.Append('\n');
                sb.Append(l);
            }
            string s = sb.ToString();
            if (!lines) s = s.Replace('\n', ' ');
            return s;
        }

        /// <summary>문서에 붙여 넣을 글: 「법령」 제12조(제목) + 본문</summary>
        public static string CopyText(LawDoc d, LawArticle a)
        {
            return "「" + d.Name + "」 " + a.Title + "\n" + a.Body + (d.Info.Length > 0 ? "\n" + d.Info : "");
        }
    }
}
