// 시행령 · 시행규칙 함께 보기(3.12~)
//  법 제12조를 볼 때 → 시행령 중 「법 제12조」를 근거로 적은 조문, 시행규칙 중 「법 제12조」 또는 그 시행령 조문(「영 제○조」)을 적은 조문.
//  시행령 · 시행규칙을 볼 때 → 거꾸로 근거가 된 법 · 영 조문과, 그 조를 따르는 아래 단계 조문.
//  국가법령정보센터의 공식 3단 비교 표가 아니라 조문 글에 적힌 「법 제○조」 · 「영 제○조」를 따라가는 방식이다(근거를 적지 않은 조문은 빠질 수 있음).

using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

namespace TaeTools
{
    static class LawRel
    {
        public class Hit { public int Level; public LawArticle Art; }

        public static readonly string[] LevelName = { "법률", "시행령", "시행규칙" };

        /// <summary>0 = 법률, 1 = 시행령, 2 = 시행규칙</summary>
        public static int Level(string name)
        {
            name = (name ?? "").Trim();
            if (name.EndsWith(" 시행령") || name.EndsWith("시행령")) return 1;
            if (name.EndsWith(" 시행규칙") || name.EndsWith("시행규칙")) return 2;
            return 0;
        }

        /// <summary>「○○법 시행령」 → 「○○법」</summary>
        public static string BaseName(string name)
        {
            name = (name ?? "").Trim();
            foreach (var suf in new[] { " 시행령", " 시행규칙" })
                if (name.EndsWith(suf)) return name.Substring(0, name.Length - suf.Length).Trim();
            return name;
        }

        /// <summary>법령 이름 세 개(법 · 시행령 · 시행규칙)</summary>
        public static string[] Family(string name)
        {
            string b = BaseName(name);
            return new[] { b, b + " 시행령", b + " 시행규칙" };
        }

        // 「법 제12조」 · 「법 제12조의2」 · 「법 제 12 조 제1항」 — 앞이 글자이면(「건축법 제11조」 · 「같은 법 제3조」) 다른 법이므로 뺀다
        static Regex RefRx(string word)
        {
            return new Regex(@"(?<![가-힣A-Za-z0-9」])(?<!같은\s)(?<!같은)" + word + @"\s*제\s*(\d+)\s*조(?:\s*의\s*(\d+))?");
        }
        static readonly Regex LawRef = RefRx("법"), DecRef = RefRx("영");

        public static HashSet<long> Refs(string text, bool decree)
        {
            var set = new HashSet<long>();
            foreach (Match m in (decree ? DecRef : LawRef).Matches(text ?? ""))
                set.Add(Key(int.Parse(m.Groups[1].Value), m.Groups[2].Success ? int.Parse(m.Groups[2].Value) : 0));
            return set;
        }
        static long Key(int no, int sub) { return no * 1000L + sub; }
        static long Key(LawArticle a) { return Key(a.No, a.Sub); }
        static string Text(LawArticle a) { return a.Title + "\n" + a.Body; }

        /// <summary>docs[0..2] = 법 · 시행령 · 시행규칙(없으면 null), level = 보고 있는 조문의 단계, a = 그 조문</summary>
        public static List<Hit> Find(LawDoc[] docs, int level, LawArticle a, int cap = 8)
        {
            var hits = new List<Hit>();
            if (a == null || a.No <= 0 || docs == null) return hits;
            Func<int, IEnumerable<LawArticle>> arts = i => docs.Length > i && docs[i] != null ? docs[i].Arts.Where(x => x.No > 0) : Enumerable.Empty<LawArticle>();
            long me = Key(a);
            if (level == 0)
            {
                var dec = arts(1).Where(x => Refs(Text(x), false).Contains(me)).ToList();
                var decKeys = new HashSet<long>(dec.Select(Key));
                var rule = arts(2).Where(x => Refs(Text(x), false).Contains(me) || Refs(Text(x), true).Overlaps(decKeys)).ToList();
                hits.AddRange(dec.Take(cap).Select(x => new Hit { Level = 1, Art = x }));
                hits.AddRange(rule.Take(cap).Select(x => new Hit { Level = 2, Art = x }));
            }
            else if (level == 1)
            {
                var up = Refs(Text(a), false);
                hits.AddRange(arts(0).Where(x => up.Contains(Key(x))).Take(cap).Select(x => new Hit { Level = 0, Art = x }));
                hits.AddRange(arts(2).Where(x => Refs(Text(x), true).Contains(me)).Take(cap).Select(x => new Hit { Level = 2, Art = x }));
            }
            else
            {
                var upL = Refs(Text(a), false); var upD = Refs(Text(a), true);
                hits.AddRange(arts(0).Where(x => upL.Contains(Key(x))).Take(cap).Select(x => new Hit { Level = 0, Art = x }));
                hits.AddRange(arts(1).Where(x => upD.Contains(Key(x))).Take(cap).Select(x => new Hit { Level = 1, Art = x }));
            }
            return hits;
        }

        /// <summary>조문 글에 나오는 「별표 4」 번호들(그 법령 자신의 별표)</summary>
        public static List<int> BylRefs(LawArticle a)
        {
            var r = new List<int>();
            if (a == null) return r;
            foreach (Match m in Regex.Matches(Text(a), @"(?<![가-힣])(?<!」\s*)별표\s*(\d+)"))
            {
                // 「「소방시설법 시행령」 별표 4」처럼 다른 법령의 별표는 앞에 」 가 붙으므로 위에서 빠진다
                int n = int.Parse(m.Groups[1].Value);
                if (!r.Contains(n)) r.Add(n);
            }
            return r;
        }
    }
}
