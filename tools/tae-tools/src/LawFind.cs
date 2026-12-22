// 법령 찾기 — 조문 창 안 낱말 찾기(3.13): 띄어쓰기 · 대소문자를 무시하고 찾는다.
using System;
using System.Collections.Generic;
using System.Text;

namespace TaeTools
{
    static class LawFind
    {
        /// <summary>찾는 말 → 띄어쓰기 빼고 소문자</summary>
        public static string Norm(string q)
        {
            var sb = new StringBuilder();
            foreach (char c in q ?? "") if (!char.IsWhiteSpace(c)) sb.Append(char.ToLowerInvariant(c));
            return sb.ToString();
        }

        /// <summary>글 t 안에서 찾은 곳들 { 시작, 길이 } — 글의 띄어쓰기 · 줄바꿈은 건너뛰고 견준다(「사례 금」 = 「사례금」)</summary>
        public static List<int[]> Matches(string t, string nq)
        {
            var res = new List<int[]>();
            if (string.IsNullOrEmpty(nq) || string.IsNullOrEmpty(t)) return res;
            var s = new StringBuilder(t.Length); var map = new List<int>(t.Length);
            for (int i = 0; i < t.Length; i++)
            {
                char c = t[i];
                if (char.IsWhiteSpace(c)) continue;
                s.Append(char.ToLowerInvariant(c)); map.Add(i);
            }
            string ss = s.ToString(); int p = 0;
            while (p <= ss.Length - nq.Length && (p = ss.IndexOf(nq, p, StringComparison.Ordinal)) >= 0)
            {
                int a = map[p], b = map[p + nq.Length - 1] + 1;
                res.Add(new[] { a, b - a });
                p += nq.Length;
            }
            return res;
        }
    }
}
