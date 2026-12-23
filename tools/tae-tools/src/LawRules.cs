// 고시 · 훈령 · 예규(행정규칙) 찾기 + 국가법령정보센터 이름 검색(3.11~)
//  - 자주 쓰는 행정규칙(소방청 · 국립소방연구원 · 중앙소방학교 · 중앙119구조본부 전부, 드론 · 무인비행장치, 공무원 복무 · 인사 · 보수,
//    재난 · 민방위)은 rules.tsv 로 프로그램 안에 넣어 두어 인터넷 없이도 바로 찾는다(2026-12-19 국가법령정보센터에서 모아 이름으로 열리는지 확인).
//  - 목록에 없는 것은 칠 때마다 국가법령정보센터의 행정규칙 · 법령 이름 검색을 함께 돌려 결과를 목록에 더한다.
//    그 검색은 두 글자 낱말을 낱글자로 쪼개 엉뚱한 결과를 섞어 주므로(「드론」 → 「하이브리드」), 친 낱말이 모두 이름에 든 것만 남긴다.

using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Net;
using System.Text;
using System.Text.RegularExpressions;

namespace TaeTools
{
    static class RuleBook
    {
        public class Rule
        {
            public string Name, Kind, Org, Seq;
            public bool ByName;          // 한글 주소(이름)로 열림 — 늘 최신판. 아니면 Seq(번호)로 연다
            public bool File;            // 본문이 한글 · PDF 파일로만 올라와 있음 → 국가법령정보센터 화면으로 바로 연다
            public string NameKey, Hay;
        }
        public static readonly List<Rule> All = new List<Rule>();
        public static readonly string[] KindWords = { "행정규칙", "훈령", "고시", "예규", "공고", "지침" };
        static readonly HashSet<string> Fire = new HashSet<string> { "소방청", "국립소방연구원", "중앙소방학교", "중앙119구조본부" };

        static RuleBook()
        {
            try
            {
                using (var st = typeof(RuleBook).Assembly.GetManifestResourceStream("rules.tsv"))
                using (var sr = new StreamReader(st, Encoding.UTF8))
                {
                    string line;
                    while ((line = sr.ReadLine()) != null)
                    {
                        var p = line.Split('\t');
                        if (p.Length < 5 || p[0].StartsWith("#")) continue;
                        var r = Make(p[0], p[1], p[2], p[3], p[4] == "1");
                        r.File = p.Length > 5 && p[5] == "1";
                        All.Add(r);
                    }
                }
            }
            catch { }
        }

        public static Rule Make(string name, string kind, string org, string seq, bool byName)
        {
            string extra = Regex.IsMatch(name, @"화재안전(성능|기술)기준") ? " 화재안전기준" : "";
            if (name.Contains("무인비행장치")) extra += " 드론";            // 같은 뜻: 드론 ↔ 무인비행장치
            else if (name.Contains("드론")) extra += " 무인비행장치";
            return new Rule { Name = name, Kind = kind, Org = org, Seq = seq, ByName = byName, NameKey = LawBook.Norm(name), Hay = LawBook.Norm(name + " " + kind + " " + org + extra) };
        }

        public static string RuleUrl(string name, string jo)
        {
            return LawBook.Base + "행정규칙/" + Uri.EscapeDataString(name) + (jo != null ? "/" + Uri.EscapeDataString(jo) : "");
        }
        public static string SeqUrl(string seq) { return LawBook.Base + "LSW/admRulLsInfoP.do?admRulSeq=" + seq; }
        public static string SearchUrl(string q) { return LawBook.Base + "LSW/admRulSc.do?menuId=5&subMenuId=41&tabMenuId=183&query=" + Uri.EscapeDataString(q); }

        public static Rule Find(string name)
        {
            string k = LawBook.Norm(name);
            return All.FirstOrDefault(r => r.NameKey == k);
        }

        /// <summary>찾는 글 → 낱말(정규화). 「행정규칙」은 뺀다(모두 해당).</summary>
        public static List<string> Tokens(string q)
        {
            return (q ?? "").Split(new[] { ' ', '\t', ',', '·' }, StringSplitOptions.RemoveEmptyEntries)
                .Select(LawBook.Norm).Where(t => t.Length > 0 && t != "행정규칙").ToList();
        }

        /// <summary>낱말이 모두 들어 있으면 점수(높을수록 앞), 아니면 0</summary>
        public static double Score(List<string> toks, string qAll, string nameKey, string hay, string org)
        {
            if (toks.Count == 0) return 0;
            foreach (var t in toks) if (!hay.Contains(t)) return 0;
            double s = 30;
            if (nameKey == qAll) s = 100;
            else if (nameKey.StartsWith(qAll)) s = 85;
            else if (nameKey.Contains(qAll)) s = 70;
            else if (nameKey.StartsWith(toks[0])) s = 55;
            else if (toks.All(t => nameKey.Contains(t))) s = 45;
            if (org != null && Fire.Contains(org)) s += 6;
            return s - Math.Min(10, nameKey.Length * 0.05);
        }

        public static List<Rule> Match(string q)
        {
            var toks = Tokens(q);
            string all = string.Concat(toks);
            if (toks.Count == 0) return new List<Rule>();
            return All.Select(r => new { r, s = Score(toks, all, r.NameKey, r.Hay, r.Org) })
                      .Where(x => x.s > 0).OrderByDescending(x => x.s).ThenBy(x => x.r.Name, StringComparer.Ordinal)
                      .Select(x => x.r).ToList();
        }

        /// <summary>법령 쪽 이름 찾기에 넘길 글: 「훈령 · 고시 …」 같은 종류 낱말을 뺀 것</summary>
        public static string NamePart(string q)
        {
            var w = (q ?? "").Split(new[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries)
                .Where(t => !KindWords.Contains(t)).ToArray();
            return string.Join(" ", w);
        }
    }

    class LiveHit
    {
        public string Cat;               // rule · law · ordin(자치법규)
        public string Name, Kind, Org, Seq, EfYd, Si;
    }

    static class LawLive
    {
        public static Func<string, string> HttpHook;      // 시험: 주소 → 받은 글

        static string Get(string url)
        {
            if (HttpHook != null) return HttpHook(url);
            return LawText.Http(url, null, LawBook.Base, 2, 12000);
        }

        static string Clean(string h) { return Regex.Replace(WebUtility.HtmlDecode(Regex.Replace(h ?? "", "<[^>]+>", "")), @"\s+", " ").Trim(); }

        /// <summary>행정규칙 검색 결과 줄(번호 · 이름 · 종류 · 발령번호 · 발령일 · 시행일 · 구분 · 소관)</summary>
        public static List<LiveHit> ParseRules(string html, out int total)
        {
            var list = new List<LiveHit>();
            total = 0;
            if (html == null) return list;
            var t = Regex.Match(html, @"총\s*<span>\s*([\d,]+)");
            if (t.Success) int.TryParse(t.Groups[1].Value.Replace(",", ""), out total);
            foreach (Match m in Regex.Matches(html, @"lawInfPop\('(\d+)'\)""\s*>(.*?)</a>\s*</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>", RegexOptions.Singleline))
            {
                string si = Clean(m.Groups[6].Value).Replace("시행", "").Trim();
                list.Add(new LiveHit { Cat = "rule", Seq = m.Groups[1].Value, Name = Clean(m.Groups[2].Value), Kind = Clean(m.Groups[3].Value), Org = Clean(m.Groups[8].Value), Si = si });
            }
            return list;
        }

        /// <summary>법령 검색 결과 줄(이름 · 공포일 · 종류 · 번호 · 시행일 · 구분 · 소관)</summary>
        public static List<LiveHit> ParseLaws(string html, out int total)
        {
            var list = new List<LiveHit>();
            total = 0;
            if (html == null) return list;
            var t = Regex.Match(html, @"총\s*<span>\s*([\d,]+)");
            if (t.Success) int.TryParse(t.Groups[1].Value.Replace(",", ""), out total);
            foreach (Match m in Regex.Matches(html, @"lawInfoPop\('(\d+)','(\d*)'[^""]*""\s*>(.*?)</a>\s*</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>", RegexOptions.Singleline))
            {
                list.Add(new LiveHit { Cat = "law", Seq = m.Groups[1].Value, EfYd = m.Groups[2].Value, Name = Clean(m.Groups[3].Value), Kind = Clean(m.Groups[5].Value), Org = Clean(Regex.Replace(m.Groups[9].Value, "</p>\\s*<p>", " · ")), Si = Clean(m.Groups[7].Value) });
            }
            return list;
        }

        public static string RuleSearchPage(string q, int pg) { return LawBook.Base + "LSW/admRulSc.do?menuId=5&subMenuId=41&tabMenuId=183&tabMenuIdx=1&outmax=150&pg=" + pg + "&query=" + Uri.EscapeDataString(q); }
        public static string LawSearchPage(string q) { return LawBook.Base + "LSW/lsSc.do?menuId=1&subMenuId=15&tabMenuId=81&outmax=100&pg=1&query=" + Uri.EscapeDataString(q); }

        /// <summary>국가법령정보센터 이름 검색(행정규칙 + 법령). 친 낱말이 모두 든 것만, 맞는 순서로. 받지 못하면 null.</summary>
        public static List<LiveHit> Search(string q, out string err)
        {
            err = null;
            string name = OrdinBook.NamePart(RuleBook.NamePart(q));
            var toks = RuleBook.Tokens(q);
            if (LawBook.Norm(name).Length < 2 || toks.Count == 0) return new List<LiveHit>();
            string all = string.Concat(toks);
            List<LiveHit> rules = null, laws = null, ordins = null; Exception e1 = null, e2 = null, e3 = null;
            var th3 = new System.Threading.Thread(() =>
            {
                try { int tot; ordins = OrdinBook.ParseList(Get(OrdinBook.SearchPage(name)), out tot); }
                catch (Exception ex) { e3 = ex; }
            }) { IsBackground = true };
            th3.Start();
            var th = new System.Threading.Thread(() =>
            {
                try
                {
                    int tot; rules = ParseRules(Get(RuleSearchPage(name, 1)), out tot);
                    for (int pg = 2; pg <= 3 && tot > (pg - 1) * 150; pg++) { int t2; rules.AddRange(ParseRules(Get(RuleSearchPage(name, pg)), out t2)); }
                }
                catch (Exception ex) { e1 = ex; }
            }) { IsBackground = true };
            th.Start();
            try { int tot; laws = ParseLaws(Get(LawSearchPage(name)), out tot); } catch (Exception ex) { e2 = ex; }
            th.Join(40000); th3.Join(40000);
            if (rules == null && laws == null && ordins == null) { err = (e1 ?? e2 ?? e3 ?? new Exception("받지 못함")).Message; return null; }
            var hits = new List<KeyValuePair<LiveHit, double>>();
            var seen = new HashSet<string>();
            foreach (var h in (laws ?? new List<LiveHit>()).Concat(rules ?? new List<LiveHit>()).Concat(ordins ?? new List<LiveHit>()))
            {
                string nk = LawBook.Norm(h.Name);
                if (!seen.Add(h.Cat + nk + h.Org)) continue;
                string hay = h.Cat == "ordin" ? OrdinBook.Make(h.Name, h.Kind, h.Org, h.Seq).Hay : LawBook.Norm(h.Name + " " + h.Kind + " " + h.Org);
                double s = RuleBook.Score(toks, all, nk, hay, h.Org);
                if (s <= 0) continue;
                if (h.Cat == "law") s += 3;
                if (h.Cat == "ordin" && h.Org.StartsWith("인천광역시")) s += 2;
                hits.Add(new KeyValuePair<LiveHit, double>(h, s));
            }
            return hits.OrderByDescending(p => p.Value).ThenBy(p => p.Key.Name, StringComparer.Ordinal).Select(p => p.Key).ToList();
        }
    }
}
