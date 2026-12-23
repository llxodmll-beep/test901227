// 자치법규(시 · 도 · 시 · 군 · 구의 조례 · 규칙) 찾기(3.14~)
//  - 인천광역시 본청의 조례 · 규칙 1,117개는 ordins.tsv 로 프로그램 안에 넣어 인터넷 없이도 이름을 바로 찾는다
//    (2026-12-22 국가법령정보센터 자치법규 검색: 인천광역시 · 본청).
//  - 그 밖의 자치법규(전국 · 인천 구 · 군 · 교육청)는 칠 때마다 국가법령정보센터 자치법규 이름 검색을 함께 돌려 더한다.
//  - 본문: 한글 주소(자치법규/이름) 화면의 ordinSeq → LSW/ordinInfoR.do 로 조문 HTML(법령과 같은 모양, 고리만 <a id="J1:0">).

using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;

namespace TaeTools
{
    static class OrdinBook
    {
        public static readonly List<RuleBook.Rule> All = new List<RuleBook.Rule>();
        public const string Word = "자치법규";

        static OrdinBook()
        {
            try
            {
                using (var st = typeof(OrdinBook).Assembly.GetManifestResourceStream("ordins.tsv"))
                using (var sr = new StreamReader(st, Encoding.UTF8))
                {
                    string line;
                    while ((line = sr.ReadLine()) != null)
                    {
                        var p = line.Split('\t');
                        if (p.Length < 4 || p[0].StartsWith("#")) continue;
                        All.Add(Make(p[0], p[1], p[2], p[3]));
                    }
                }
            }
            catch { }
        }

        public static RuleBook.Rule Make(string name, string kind, string org, string seq)
        {
            // 「인천 화재예방」처럼 줄여 쳐도 찾게: 지자체 이름의 앞 두 글자(인천 · 부산 · 경기 …)도 넣는다
            string extra = org.Length >= 2 ? " " + org.Substring(0, 2) : "";
            if (name.Contains("무인비행장치")) extra += " 드론"; else if (name.Contains("드론")) extra += " 무인비행장치";
            return new RuleBook.Rule { Name = name, Kind = kind, Org = org, Seq = seq, ByName = true, NameKey = LawBook.Norm(name), Hay = LawBook.Norm(name + " " + kind + " " + org + " " + Word + extra) };
        }

        public static string OrdinUrl(string name, string jo)
        {
            return LawBook.Base + Word + "/" + Uri.EscapeDataString(name) + (jo != null ? "/" + Uri.EscapeDataString(jo) : "");
        }
        public static string SearchUrl(string q) { return LawBook.Base + "LSW/ordinSc.do?menuId=3&subMenuId=27&tabMenuId=139&query=" + Uri.EscapeDataString(q); }
        public static string SearchPage(string q) { return LawBook.Base + "LSW/ordinSc.do?menuId=3&subMenuId=27&tabMenuId=139&outmax=150&pg=1&query=" + Uri.EscapeDataString(q); }

        public static RuleBook.Rule Find(string name)
        {
            string k = LawBook.Norm(name);
            return All.FirstOrDefault(r => r.NameKey == k);
        }

        /// <summary>「자치법규」라고 쳤는가(그러면 법령 · 행정규칙은 빼고 자치법규만)</summary>
        public static bool Asked(string q) { return (q ?? "").Split(new[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries).Contains(Word); }

        /// <summary>찾는 글에서 「자치법규」를 뺀 것</summary>
        public static string NamePart(string q)
        {
            return string.Join(" ", (q ?? "").Split(new[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries).Where(t => t != Word).ToArray());
        }

        public static List<RuleBook.Rule> Match(string q)
        {
            var toks = RuleBook.Tokens(NamePart(q));
            string all = string.Concat(toks);
            if (toks.Count == 0) return new List<RuleBook.Rule>();
            return All.Select(r => new { r, s = RuleBook.Score(toks, all, r.NameKey, r.Hay, null) })
                      .Where(x => x.s > 0).OrderByDescending(x => x.s).ThenBy(x => x.r.Name, StringComparer.Ordinal)
                      .Select(x => x.r).ToList();
        }

        /// <summary>자치법규 검색 결과 줄(번호 · 지자체 · 이름 · 종류 · 번호 · 공포일 · 구분)</summary>
        public static List<LiveHit> ParseList(string html, out int total)
        {
            var list = new List<LiveHit>();
            total = 0;
            if (html == null) return list;
            var t = Regex.Match(html, @"총\s*<span>\s*([\d,]+)");
            if (t.Success) int.TryParse(t.Groups[1].Value.Replace(",", ""), out total);
            foreach (Match m in Regex.Matches(html, @"<td class=""mBot"">(.*?)</td>\s*<td class=""tit"">\s*<a[^>]*ordinInfPop\('(\d+)'[^>]*>(.*?)</a>\s*</td>\s*<td class=""mTop"">(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>", RegexOptions.Singleline))
            {
                string day = Clean(m.Groups[6].Value).Replace("공포", "").Trim();
                list.Add(new LiveHit { Cat = "ordin", Org = Clean(m.Groups[1].Value), Seq = m.Groups[2].Value, Name = Clean(m.Groups[3].Value), Kind = Clean(m.Groups[4].Value), Si = day });
            }
            return list;
        }

        static string Clean(string h) { return Regex.Replace(System.Net.WebUtility.HtmlDecode(Regex.Replace(h ?? "", "<[^>]+>", "")), @"\s+", " ").Trim(); }
    }
}
