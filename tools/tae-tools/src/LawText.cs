// 법령 조문 받아 오기 — 국가법령정보센터 화면은 「법령정보」 빈 틀을 먼저 띄우고 본문을 따로 받아 와서
// 느리거나 받지 못하면 빈 화면만 보인다(2026-12-18 사용자 보고). 그래서 본문을 이 프로그램이 직접 받아 창 안에 보여 준다.
//   1) 한글 주소(www.law.go.kr/법령/<이름>) 화면에서 법령 번호(lsiSeq) · 시행일(efYd)을 읽고
//   2) 그 화면이 본문을 받을 때 쓰는 주소(LSW/lsInfoR.do)에 같은 값을 보내 조문 HTML 을 받는다.
// 받은 본문은 이 PC 의 TaeTools\lawcache 에 하루 동안 두고(다시 열면 바로 뜸), 받지 못하면 예전에 받은 것을 「저장본」으로 보여 준다.

using System;
using System.Collections.Generic;
using System.IO;
using System.Net;
using System.Text;
using System.Text.RegularExpressions;

namespace TaeTools
{
    class LawArticle
    {
        public int No, Sub;               // 제12조의2 → 12, 2
        public string Title = "", Body = "", Chapter = "";
        public string Jo { get { return "제" + No + "조" + (Sub > 0 ? "의" + Sub : ""); } }
    }

    class LawDoc
    {
        public string Name = "", Info = "";
        public List<LawArticle> Arts = new List<LawArticle>();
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
        public static bool SplitUrl(string url, out string name, out string jo)
        {
            name = jo = null;
            string pre = LawBook.Base + "법령/";
            if (url == null) return false;
            string rest;
            if (url.StartsWith(pre)) rest = url.Substring(pre.Length);
            else if (url.StartsWith(LawBook.Base + Uri.EscapeDataString("법령") + "/")) rest = url.Substring((LawBook.Base + Uri.EscapeDataString("법령") + "/").Length);
            else return false;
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

        static string CacheFile(string name)
        {
            using (var sha = System.Security.Cryptography.SHA1.Create())
            {
                var h = sha.ComputeHash(Encoding.UTF8.GetBytes(Key(name)));
                return Path.Combine(CacheDir, BitConverter.ToString(h).Replace("-", "").Substring(0, 16).ToLowerInvariant() + ".txt");
            }
        }

        /// <summary>법령 하나를 받아 온다(같은 실행 안 → 하루 안 저장본 → 인터넷 → 예전 저장본). 받지 못하면 null 과 까닭.</summary>
        public static LawDoc Load(string name, bool fresh, out string err)
        {
            err = null;
            string k = Key(name);
            lock (gate) { LawDoc d; if (!fresh && mem.TryGetValue(k, out d)) return d; }
            string file = CacheFile(name);
            LawDoc old = null;
            try { if (File.Exists(file)) old = FromCache(File.ReadAllText(file, Encoding.UTF8)); } catch { old = null; }
            if (!fresh && old != null && (DateTime.Now - old.Got).TotalHours < 24) { lock (gate) mem[k] = old; return old; }

            string pageUrl = LawBook.LawUrl(name, null);
            string page = null, body = null;
            try
            {
                page = Http(pageUrl, null, null);
                var f = Fields(page);
                if (f == null)
                {
                    err = "notfound";
                    return null;
                }
                string post = "lsiSeq=" + f["lsiSeq"] + "&efYd=" + f["efYd"] + "&efYn=Y&chrClsCd=" + f["chrClsCd"]
                    + "&nwJoYnInfo=" + f["nwJoYnInfo"] + "&ancYnChk=" + f["ancYnChk"] + "&netPrivateYn=N";
                body = Http(LawBook.Base + "LSW/lsInfoR.do", post, pageUrl);
                var doc = Parse(body);
                if (doc.Arts.Count == 0) throw new Exception("조문이 없는 응답");
                if (doc.Name.Length == 0) doc.Name = TitleOf(page);
                if (doc.Info.Length == 0) doc.Info = InfoOf(page);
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

        static string Http(string url, string post, string referer)
        {
            if (HttpHook != null) return HttpHook(url, post, referer);
            try { ServicePointManager.SecurityProtocol |= (SecurityProtocolType)3072; } catch { }   // TLS 1.2
            Exception last = null;
            for (int t = 0; t < 3; t++)
            {
                try
                {
                    var rq = (HttpWebRequest)WebRequest.Create(url);
                    rq.Timeout = 15000; rq.ReadWriteTimeout = 30000;
                    rq.UserAgent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) TaeTools/" + Host.Version;
                    rq.AutomaticDecompression = DecompressionMethods.GZip | DecompressionMethods.Deflate;
                    rq.Accept = "text/html, */*";
                    try { var px = WebRequest.DefaultWebProxy; if (px != null) { px.Credentials = CredentialCache.DefaultCredentials; rq.Proxy = px; } } catch { }
                    if (referer != null) rq.Referer = referer;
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
                catch (Exception ex) { last = ex; System.Threading.Thread.Sleep(600 * (t + 1)); }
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
            string chap = "", sect = "";
            for (int i = 0; i < anchors.Count; i++)
            {
                var a = anchors[i];
                string nm = a.Groups[1].Value;
                int from = a.Index + a.Length;
                int to = i + 1 < anchors.Count ? anchors[i + 1].Index : html.Length;
                if (nm == "arArea") break;                           // 여기부터 부칙
                string chunk = html.Substring(from, to - from);
                if (nm.StartsWith("pjuk"))
                {
                    var g = Regex.Match(chunk, "<p[^>]*class=\"gtit\"[^>]*>(.*?)</p>", RegexOptions.Singleline);
                    if (!g.Success) continue;
                    string t = Plain(g.Groups[1].Value);
                    if (Regex.IsMatch(t, @"^제\s*\d+\s*(편|장)")) { chap = t; sect = ""; }
                    else sect = t;
                    continue;
                }
                var jm = Regex.Match(nm, @"^J(\d+):(\d+)$");
                if (!jm.Success) continue;
                int cut = chunk.IndexOf("<div class=\"rule_area\"", StringComparison.Ordinal);
                if (cut >= 0) chunk = chunk.Substring(0, cut);
                int lc = chunk.IndexOf("class=\"lawcon\"", StringComparison.Ordinal);
                if (lc >= 0) { int gt = chunk.IndexOf('>', lc); chunk = gt >= 0 ? chunk.Substring(gt + 1) : chunk; }
                var art = new LawArticle { No = int.Parse(jm.Groups[1].Value), Sub = int.Parse(jm.Groups[2].Value) };
                var lab = Regex.Match(chunk, "<label[^>]*>(.*?)</label>", RegexOptions.Singleline);
                if (lab.Success)
                {
                    art.Title = Plain(lab.Groups[1].Value);
                    chunk = chunk.Remove(lab.Index, lab.Length);
                }
                string body = Plain(chunk, true);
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
            return d;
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
