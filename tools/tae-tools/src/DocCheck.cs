// 결재 전 문서 점검: 규칙으로 찾을 수 있는 기계적인 실수(날짜 · 요일, 번호, 빈칸, 괄호, 합계, 맞춤법 일부, 개인정보)
// 내용이 맞는지 · 근거가 정확한지는 보지 못한다(화면에도 그렇게 적는다).
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using System.Xml;

namespace TaeTools
{
    class Finding
    {
        public int Level;          // 0 꼭 고칠 것 · 1 확인 · 2 권고
        public string Kind;        // 짧은 이름: 「날짜 · 요일」
        public int Para;           // 문단 번호(0부터)
        public string Hit;         // 찾은 글(한글에서 Ctrl+F 로 찾을 글)
        public string Context;     // 앞뒤 글
        public string Message;     // 무엇이 문제인지
        public string Fix;         // 이렇게 고치면(없으면 null)
        public int HitStart = -1;  // Context 안의 Hit 위치
    }

    static class Checker
    {
        public static readonly string[] LevelNames = { "꼭 고칠 것", "확인", "권고" };
        static readonly string[] Wd = { "일", "월", "화", "수", "목", "금", "토" };
        const int CAP = 40;        // 한 종류에서 너무 많이 나오면 줄인다

        class Ctx
        {
            public List<string> P;
            public List<Finding> F = new List<Finding>();
            public DateTime Today;
            public int DocYear, NoYear;
            public Dictionary<string, int> Count = new Dictionary<string, int>();
        }

        static void Add(Ctx c, int level, string kind, int para, int idx, int len, string msg, string fix)
        {
            int n; c.Count.TryGetValue(kind, out n); c.Count[kind] = n + 1;
            if (n >= CAP) return;
            string p = c.P[para];
            idx = Math.Max(0, Math.Min(idx, p.Length)); len = Math.Max(0, Math.Min(len, p.Length - idx));
            int a = Math.Max(0, idx - 22), b = Math.Min(p.Length, idx + len + 22);
            string pre = a > 0 ? "…" : "";
            string ctx = pre + p.Substring(a, b - a) + (b < p.Length ? "…" : "");
            c.F.Add(new Finding
            {
                Level = level, Kind = kind, Para = para, Hit = p.Substring(idx, len).Trim(), Context = ctx.Replace('\t', ' '),
                HitStart = idx - a + pre.Length, Message = msg, Fix = fix
            });
        }

        public static List<Finding> Run(IList<string> paras, DateTime today)
        {
            var c = new Ctx { P = paras.Select(x => (x ?? "").Replace(' ', ' ').Replace('　', ' ')).ToList(), Today = today.Date };
            c.DocYear = GuessYear(c);
            c.NoYear = GuessNoYear(c);
            Safe(() => Dates(c));
            Safe(() => YearOdd(c));
            Safe(() => Blanks(c));
            Safe(() => Brackets(c));
            Safe(() => Numbering(c));
            Safe(() => Sums(c));
            Safe(() => Numbers(c));
            Safe(() => Privacy(c));
            Safe(() => Spelling(c));
            Safe(() => Spacing(c));
            Safe(() => Endings(c));
            Safe(() => Closing(c));
            // 많이 나온 종류는 「외 N곳」 한 줄
            foreach (var kv in c.Count.Where(k => k.Value > CAP))
            {
                var last = c.F.Last(f => f.Kind == kv.Key);
                last.Message += "  (같은 종류 " + (kv.Value - CAP) + "곳 더 있음)";
            }
            return c.F.OrderBy(f => f.Level).ThenBy(f => f.Para).ToList();
        }

        static void Safe(Action a) { try { a(); } catch { } }

        // ── 날짜 ─────────────────────────────────────────
        // 2026. 12. 15.(화) · 2026.12.15(화) · 12. 15.(화) · 12.15(화) · 12/15(화) · 2026년 12월 15일(화) · 12월 15일 (화요일)
        static readonly Regex reDateW = new Regex(
            @"(?<!\d)(?:(?<y>(?:19|20)\d{2}|'?\d{2})\s*(?:\.|년|-|/)\s*)?(?<m>\d{1,2})\s*(?:\.|월|/|-)\s*(?<d>\d{1,2})\s*(?:\.|일)?\s*\(\s*(?<w>[월화수목금토일])(?:요일)?\s*[,)·]",
            RegexOptions.Compiled);
        // 연 · 월 · 일이 다 있는 날짜(요일 없이도)
        static readonly Regex reDateFull = new Regex(
            @"(?<![\d.])(?<y>(?:19|20)\d{2})\s*(?:(?<s>\.)|년|-|/)\s*(?<m>\d{1,2})\s*(?:\.|월|-|/)\s*(?<d>\d{1,2})(?!\d)(?<end>\s*(?:\.|일))?",
            RegexOptions.Compiled);

        static int GuessYear(Ctx c)
        {
            var cnt = new Dictionary<int, int>();
            foreach (var p in c.P)
                foreach (Match m in reDateFull.Matches(p))
                {
                    int y = int.Parse(m.Groups["y"].Value);
                    int k; cnt.TryGetValue(y, out k); cnt[y] = k + 1;
                }
            if (cnt.Count == 0) return c.Today.Year;
            return cnt.OrderByDescending(k => k.Value).ThenByDescending(k => k.Key == c.Today.Year ? 1 : 0).First().Key;
        }

        /// <summary>연도 없이 쓴 「3. 2.(화)」들의 해: 문서에 나오는 해 · 올해 앞뒤 중 요일이 가장 많이 맞는 해
        /// (2027년 계획서인데 날짜를 2026년으로 보고 요일이 다 틀렸다고 하던 문제)</summary>
        static int GuessNoYear(Ctx c)
        {
            var cand = new HashSet<int> { c.DocYear, c.Today.Year - 1, c.Today.Year, c.Today.Year + 1, c.Today.Year + 2 };
            foreach (var p in c.P) foreach (Match m in Regex.Matches(p, @"((?:19|20)\d{2})\s*년")) cand.Add(int.Parse(m.Groups[1].Value));
            var ds = new List<int[]>();
            foreach (var p in c.P)
                foreach (Match m in reDateW.Matches(p))
                    if (!(m.Groups["y"].Success && m.Groups["y"].Value.Length > 0))
                        ds.Add(new[] { int.Parse(m.Groups["m"].Value), int.Parse(m.Groups["d"].Value), Array.IndexOf(Wd, m.Groups["w"].Value) });
            if (ds.Count == 0) return c.DocYear;
            int best = c.DocYear, bestN = -1;
            foreach (int y in cand.OrderBy(y => y == c.DocYear ? 0 : 1).ThenBy(y => Math.Abs(y - c.Today.Year)))
            {
                int n = 0; DateTime dt;
                foreach (var d in ds) if (TryDate(y, d[0], d[1], out dt) && (int)dt.DayOfWeek == d[2]) n++;
                if (n > bestN) { bestN = n; best = y; }
            }
            return best;
        }

        static int Year(string s, int def)
        {
            if (string.IsNullOrEmpty(s)) return def;
            s = s.TrimStart('\'');
            int y = int.Parse(s);
            return y < 100 ? 2000 + y : y;
        }

        static bool TryDate(int y, int m, int d, out DateTime dt)
        {
            dt = DateTime.MinValue;
            if (m < 1 || m > 12 || d < 1 || d > DateTime.DaysInMonth(Math.Max(1, Math.Min(9999, y)), m)) return false;
            dt = new DateTime(y, m, d); return true;
        }

        static string Formal(DateTime d, bool withYear) { return (withYear ? d.Year + ". " : "") + d.Month + ". " + d.Day + ".(" + Wd[(int)d.DayOfWeek] + ")"; }

        static void Dates(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                int lastYear = c.NoYear;
                var seen = new List<Tuple<int, DateTime>>();
                // 요일이 붙은 날짜
                foreach (Match m in reDateW.Matches(p))
                {
                    bool hasY = m.Groups["y"].Success && m.Groups["y"].Value.Length > 0;
                    // 「제3조(목)」 같은 것 · 「1.2(월)」 처럼 번호일 수 있는 것: 앞이 '제' 면 건너뜀
                    if (m.Index > 0 && p[m.Index - 1] == '제') continue;
                    int mo = int.Parse(m.Groups["m"].Value), d = int.Parse(m.Groups["d"].Value);
                    int y = hasY ? Year(m.Groups["y"].Value, lastYear) : lastYear;
                    // 「12. 28.(월) ~ 1. 2.(토)」 처럼 해를 넘기는 기간: 앞 날짜보다 달이 많이 작으면 다음 해
                    if (!hasY && seen.Count > 0 && mo + 6 < seen.Last().Item2.Month) y = seen.Last().Item2.Year + 1;
                    DateTime dt;
                    string hit = m.Value.TrimEnd(',', '·');
                    if (!hit.EndsWith(")")) hit = hit + "";
                    if (!TryDate(y, mo, d, out dt))
                    {
                        Add(c, 0, "없는 날짜", i, m.Index, m.Length, mo + "월 " + d + "일은 달력에 없는 날짜입니다.", null);
                        continue;
                    }
                    if (hasY) lastYear = y;
                    string w = m.Groups["w"].Value;
                    string real = Wd[(int)dt.DayOfWeek];
                    if (w != real)
                    {
                        string note = hasY ? "" : " (연도가 없어 " + y + "년으로 보고 셈)";
                        Add(c, 0, "날짜 · 요일", i, m.Index, m.Length,
                            mo + "월 " + d + "일은 " + real + "요일입니다" + note + ".",
                            Formal(dt, hasY));
                    }
                    else if (Holidays.NameOf(dt) != null && Holidays.Known(dt))
                        Add(c, 2, "공휴일 날짜", i, m.Index, m.Length, Formal(dt, true) + "은 공휴일(" + Holidays.NameOf(dt) + ")입니다. 의도한 날짜인지 확인하세요.", null);
                    seen.Add(Tuple.Create(m.Index, dt));
                }
                // 연 · 월 · 일 다 있는데 없는 날짜(2026. 2. 30.)
                foreach (Match m in reDateFull.Matches(p))
                {
                    int y = int.Parse(m.Groups["y"].Value), mo = int.Parse(m.Groups["m"].Value), d = int.Parse(m.Groups["d"].Value);
                    DateTime dt;
                    bool dotted = m.Groups["s"].Success;
                    if (!TryDate(y, mo, d, out dt))
                    {
                        if (mo >= 1 && mo <= 12 && d >= 1 && d <= 40 && !seen.Any(s => Math.Abs(s.Item1 - m.Index) < 3))
                            Add(c, 0, "없는 날짜", i, m.Index, m.Length, y + "년 " + mo + "월 " + d + "일은 달력에 없는 날짜입니다.", null);
                        continue;
                    }
                    // 공문 날짜 표기: 2026. 12. 15. (점 뒤 한 칸, 일 뒤에도 점)
                    if (dotted)
                    {
                        string v = m.Value;
                        bool tight = Regex.IsMatch(v, @"\.\S");
                        bool noEnd = !m.Groups["end"].Success;
                        // 소수(1.5)나 버전(v2026.1.3) · 파일 이름 같은 곳 피하기
                        bool fileLike = m.Index + m.Length < p.Length && Regex.IsMatch(p.Substring(m.Index + m.Length), @"^\.?[A-Za-z_]");
                        if ((tight || noEnd) && !fileLike)
                            Add(c, 2, "날짜 표기", i, m.Index, m.Length, "공문 날짜는 「" + dt.Year + ". " + dt.Month + ". " + dt.Day + ".」처럼 점 뒤를 한 칸 띄우고 일 뒤에도 점을 찍습니다.",
                                dt.Year + ". " + dt.Month + ". " + dt.Day + ".");
                    }
                }
                // 기간: 앞 날짜보다 뒤 날짜가 빠름(12. 15.(화) ~ 12. 12.(토))
                var all = new List<Tuple<int, int, DateTime>>();
                foreach (Match m in reDateW.Matches(p))
                {
                    bool hasY = m.Groups["y"].Success && m.Groups["y"].Value.Length > 0;
                    DateTime dt;
                    int mo2 = int.Parse(m.Groups["m"].Value);
                    int y = hasY ? Year(m.Groups["y"].Value, c.NoYear) : (all.Count > 0 ? all.Last().Item3.Year + (mo2 + 6 < all.Last().Item3.Month ? 1 : 0) : c.NoYear);
                    if (TryDate(y, int.Parse(m.Groups["m"].Value), int.Parse(m.Groups["d"].Value), out dt)) all.Add(Tuple.Create(m.Index, m.Length, dt));
                }
                for (int k = 1; k < all.Count; k++)
                {
                    var a = all[k - 1]; var b = all[k];
                    string between = p.Substring(a.Item1 + a.Item2, Math.Max(0, b.Item1 - a.Item1 - a.Item2));
                    if (!Regex.IsMatch(between, @"^[\s\d:시분]*[~∼〜\-–—][\s]*$") && !Regex.IsMatch(between, @"^\s*\d{1,2}:\d{2}\s*[~∼〜\-–—]\s*$")) continue;
                    if (b.Item3 < a.Item3 && !(b.Item3.Month < a.Item3.Month && a.Item3.Month == 12))   // 12월 ~ 1월 은 해 넘김
                        Add(c, 0, "기간 순서", i, a.Item1, b.Item1 + b.Item2 - a.Item1, "기간의 끝 날짜가 시작 날짜보다 앞입니다.", null);
                }
                // 존재하지 않는 「M월 D일」
                foreach (Match m in Regex.Matches(p, @"(?<!\d)(\d{1,2})월\s*(\d{1,2})일"))
                {
                    int mo = int.Parse(m.Groups[1].Value), d = int.Parse(m.Groups[2].Value);
                    if (mo < 1 || mo > 12) { Add(c, 0, "없는 날짜", i, m.Index, m.Length, mo + "월은 없습니다.", null); continue; }
                    if (d < 1 || d > DateTime.DaysInMonth(c.DocYear, mo))
                    {
                        if (seen.Any(s => Math.Abs(s.Item1 - m.Index) < 6)) continue;
                        Add(c, 0, "없는 날짜", i, m.Index, m.Length, mo + "월 " + d + "일은 달력에 없는 날짜입니다.", null);
                    }
                }
                // 시각: 오후 2시 → 14:00
                foreach (Match m in Regex.Matches(p, @"(오전|오후)\s*(\d{1,2})\s*시(?:\s*(\d{1,2})\s*분|\s*(반))?"))
                {
                    int h = int.Parse(m.Groups[2].Value);
                    if (h < 1 || h > 12) continue;
                    int mi = m.Groups[3].Success ? int.Parse(m.Groups[3].Value) : m.Groups[4].Success ? 30 : 0;
                    int hh = m.Groups[1].Value == "오후" ? (h == 12 ? 12 : h + 12) : (h == 12 ? 0 : h);
                    Add(c, 2, "시각 표기", i, m.Index, m.Length, "공문의 시각은 24시각제로 「" + hh.ToString("00") + ":" + mi.ToString("00") + "」처럼 씁니다.", hh.ToString("00") + ":" + mi.ToString("00"));
                }
            }
        }

        /// <summary>문서 대부분이 같은 해인데 한두 곳만 다른 해(지난 문서를 고쳐 쓴 흔적)</summary>
        static void YearOdd(Ctx c)
        {
            var hits = new List<Tuple<int, Match, int>>();
            for (int i = 0; i < c.P.Count; i++)
                foreach (Match m in reDateFull.Matches(c.P[i])) hits.Add(Tuple.Create(i, m, int.Parse(m.Groups["y"].Value)));
            int main = hits.Count(h => h.Item3 == c.DocYear);
            if (main < 3) return;
            // 「2025년 실적」 처럼 일부러 쓴 지난해는 많다 — 앞뒤에 실적 · 전년 · 대비 · 개정 · 시행 같은 말이 있으면 건너뜀
            Func<Tuple<int, Match, int>, bool> excused = h =>
            {
                string p = c.P[h.Item1];
                int a = Math.Max(0, h.Item2.Index - 15), b = Math.Min(p.Length, h.Item2.Index + h.Item2.Length + 15);
                if (h.Item2.Index > 0 && Regex.IsMatch(p.Substring(0, h.Item2.Index), @"[\d가-힣]\s*\(\s*$")) return true;   // 문서번호(2026. 11. 20.)
                return Regex.IsMatch(p.Substring(a, b - a), "실적|전년|대비|개정|시행|제정|공포|기준|현재|이후|이전|부터|작성|확인일|출처|회신|접수|발행|지난|작년|올해|내년|관련|문서|공문|호");
            };
            Func<Tuple<int, Match, int>, bool> inRange = h =>
            {
                string p = c.P[h.Item1];
                string after = p.Substring(h.Item2.Index + h.Item2.Length), before = p.Substring(0, h.Item2.Index);
                return Regex.IsMatch(after, @"^\s*[~∼〜\-–]") || Regex.IsMatch(before, @"[~∼〜\-–]\s*$");
            };
            var odd = hits.Where(h => h.Item3 < c.DocYear && !excused(h) && !inRange(h)).ToList();
            foreach (var h in odd)
            {
                int same = odd.Count(x => x.Item3 == h.Item3);
                if (same > 2 || same * 4 > main) continue;
                Add(c, 2, "연도", h.Item1, h.Item2.Index, h.Item2.Length,
                    "문서의 날짜는 대부분 " + c.DocYear + "년인데 이 날짜만 " + h.Item3 + "년입니다. 지난 문서를 고쳐 쓰다 남은 것인지 확인하세요.", null);
            }
        }

        // ── 빈칸 · 덜 채운 곳 ────────────────────────────
        static readonly Regex reBlank = new Regex(
            @"○○+|◯◯+|OO(?![A-Za-z])|ㅇㅇ+|△△+|□□+|☐☐+|XX(?![A-Za-z])|xx(?![A-Za-z])|＊＊+|(?<![\d\-*])\*\*\*+|(?<![\d,.])0{3,}(?=\s*(?:명|원|개|건|대|회|시간|일|천원|만원))|\(\s{0,3}\)|\[\s{0,3}\]|「\s*」|확인\s?필요|추후\s?기재|기재\s?예정|TBD|미입력|입력\s?필요|\?\?+",
            RegexOptions.Compiled);

        static void Blanks(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
                foreach (Match m in reBlank.Matches(c.P[i]))
                {
                    string v = m.Value;
                    string msg = v.StartsWith("(") || v.StartsWith("[") || v.StartsWith("「") ? "빈 괄호가 있습니다. 넣을 내용을 빠뜨렸는지 확인하세요."
                        : Regex.IsMatch(v, "확인|기재|TBD|입력") ? "「" + v + "」 표시가 남아 있습니다. 확인한 뒤 내용을 채우거나 지우세요."
                        : "아직 채우지 않은 자리(" + v + ")가 있습니다.";
                    Add(c, 0, "빈칸", i, m.Index, m.Length, msg, null);
                }
            for (int i = 0; i < c.P.Count; i++)
                foreach (Match m in Regex.Matches(c.P[i], @"미정|추후\s?결정|추후\s?통보"))
                    Add(c, 2, "미정", i, m.Index, m.Length, "「" + m.Value + "」으로 남은 곳입니다. 정해졌으면 채우세요.", null);
        }

        // ── 괄호 짝 ──────────────────────────────────────
        static readonly string Open = "([{「『“‘<《〈【";
        static readonly string Close = ")]}」』”’>》〉】";

        static void Brackets(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                // 1) · 가) · a) · ① 같은 번호의 닫는 괄호는 짝이 없어도 된다
                string s = Regex.Replace(p, @"[<>](?=\d)|(?<=\d)[<>]|<=|>=|->|<-|=>|<<|>>", m => new string('_', m.Length));   // 크기 비교 · 화살표
                var st = new Stack<Tuple<char, int>>();
                bool bad = false;
                for (int k = 0; k < s.Length && !bad; k++)
                {
                    char ch = s[k];
                    if (ch == '\'' || ch == '"') continue;
                    int o = Open.IndexOf(ch), cl = Close.IndexOf(ch);
                    if (ch == '’' && k > 0 && char.IsLetter(s[k - 1]) && k + 1 < s.Length && char.IsLetter(s[k + 1])) continue;   // it’s
                    if (o >= 0 && (ch != '<' || (k + 1 < s.Length && !char.IsWhiteSpace(s[k + 1])))) st.Push(Tuple.Create(ch, k));
                    else if (cl >= 0)
                    {
                        if (ch == '>' && st.All(x => x.Item1 != '<')) continue;
                        if (st.Count == 0 && ch == ')' && Regex.IsMatch(s.Substring(0, k), @"(^|\s)(\d{1,2}|[가-힣]|[a-zA-Z])$")) continue;   // 1) · 가) 같은 번호
                        if (st.Count == 0) { Add(c, 1, "괄호 짝", i, k, 1, "닫는 괄호 「" + ch + "」에 짝이 되는 여는 괄호가 없습니다.", null); bad = true; break; }
                        var top = st.Pop();
                        if (Open.IndexOf(top.Item1) != cl) { Add(c, 1, "괄호 짝", i, top.Item2, k - top.Item2 + 1, "「" + top.Item1 + "」로 열고 「" + ch + "」로 닫았습니다.", null); bad = true; }
                    }
                }
                if (!bad && st.Count > 0)
                {
                    var top = st.Last();
                    if (top.Item1 == '<') continue;
                    Add(c, 1, "괄호 짝", i, top.Item2, Math.Min(18, p.Length - top.Item2), "여는 괄호 「" + top.Item1 + "」를 닫지 않았습니다.", null);
                }
            }
        }

        // ── 항목 번호(1. → 가. → 1) → 가) → (1) → (가) → ① → ㉮) ─────────
        static readonly string Ga = "가나다라마바사아자차카타파하";
        static readonly string Circ = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳";
        static readonly string CircG = "㉮㉯㉰㉱㉲㉳㉴㉵㉶㉷㉸㉹㉺㉻";
        static readonly Regex[] reNum = {
            new Regex(@"^\s*(\d{1,2})\.\s"), new Regex(@"^\s*([가-하])\.\s"), new Regex(@"^\s*(\d{1,2})\)\s"), new Regex(@"^\s*([가-하])\)\s"),
            new Regex(@"^\s*\((\d{1,2})\)\s?"), new Regex(@"^\s*\(([가-하])\)\s?") };   // ①·㉮ 은 표 · 그림 안에서 띄엄띄엄 쓰는 일이 많아 보지 않음
        static readonly string[] NumNames = { "1.", "가.", "1)", "가)", "(1)", "(가)", "①", "㉮" };

        static int NumVal(int kind, string v)
        {
            switch (kind)
            {
                case 0: case 2: case 4: return int.Parse(v);
                case 1: case 3: case 5: return Ga.IndexOf(v[0]) + 1;
                case 6: return Circ.IndexOf(v[0]) + 1;
                default: return CircG.IndexOf(v[0]) + 1;
            }
        }
        static string NumText(int kind, int n)
        {
            if (n < 1) return "?";
            switch (kind)
            {
                case 0: return n + ".";
                case 1: return n <= Ga.Length ? Ga[n - 1] + "." : "?";
                case 2: return n + ")";
                case 3: return n <= Ga.Length ? Ga[n - 1] + ")" : "?";
                case 4: return "(" + n + ")";
                case 5: return n <= Ga.Length ? "(" + Ga[n - 1] + ")" : "?";
                case 6: return n <= Circ.Length ? Circ[n - 1].ToString() : "?";
                default: return n <= CircG.Length ? CircG[n - 1].ToString() : "?";
            }
        }

        static void Numbering(Ctx c)
        {
            var last = new int[6];
            bool attach = false;
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                if (p.Trim().Length == 0) continue;
                // 「붙임  1. … 2. …」 목록은 본문 번호와 따로
                if (Regex.IsMatch(p, @"^\s*붙\s*임")) { attach = true; continue; }
                if (attach) { if (Regex.IsMatch(p, @"^\s*\d{1,2}\.\s")) continue; attach = false; }
                // 날짜(12. 15.)로 시작하는 줄은 번호가 아니다
                if (Regex.IsMatch(p, @"^\s*\d{1,2}\.\s*\d{1,2}\.")) continue;
                // 표 칸처럼 아주 짧은 「1.」 한 글자 칸은 건너뜀
                for (int k = 0; k < reNum.Length; k++)
                {
                    var m = reNum[k].Match(p);
                    if (!m.Success) continue;
                    if (k == 0 && Regex.IsMatch(p, @"^\s*\d{1,2}\.\s*$")) break;
                    int v = NumVal(k, m.Groups[1].Value);
                    if (v <= 0) break;
                    int prev = last[k];
                    if (v == 1) { }
                    else if (prev == 0) { }   // 표 칸마다 이어 쓰는 번호가 많아 「1 없이 시작」은 보지 않음
                    else if (v == prev) Add(c, 1, "항목 번호", i, m.Index, m.Length, "「" + NumText(k, v) + "」가 두 번 나옵니다.", NumText(k, prev + 1));
                    else if (v > prev + 1) Add(c, 1, "항목 번호", i, m.Index, m.Length, "「" + NumText(k, prev) + "」 다음이 「" + NumText(k, v) + "」입니다(" + NumText(k, prev + 1) + " 빠짐).", NumText(k, prev + 1));
                    else if (v < prev && v != 1) Add(c, 1, "항목 번호", i, m.Index, m.Length, "「" + NumText(k, prev) + "」 다음에 「" + NumText(k, v) + "」가 왔습니다(순서 확인).", NumText(k, prev + 1));
                    last[k] = v;
                    for (int j = k + 1; j < last.Length; j++) last[j] = 0;   // 아래 단계 번호는 새로 시작
                    break;
                }
            }
        }

        // ── 합계: 총 30명(교육생 25명, 교관 5명) ─────────────
        static readonly Regex reSum = new Regex(@"(총|합계|계|모두)\s*[:：]?\s*(?<n>\d[\d,]*)\s*(?<u>천만원|백만원|만원|천원|억원|원|명|개소|개|건|대|회|시간|일|부|과정|기)\s*\((?<in>[^()]*)\)", RegexOptions.Compiled);

        static long Num(string s) { long n; return long.TryParse(s.Replace(",", ""), out n) ? n : -1; }

        static void Sums(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
                foreach (Match m in reSum.Matches(c.P[i]))
                {
                    string inner = m.Groups["in"].Value, u = m.Groups["u"].Value;
                    if (Regex.IsMatch(inner, @"(19|20)\d{2}\s*년|대비|증가|감소|증|감|↑|↓|%|평균|최대|최소|이상|이하|이내|초과|미만|당|별|중")) continue;
                    var items = Regex.Matches(inner, @"(?<![\d.])(\d[\d,]*)\s*" + Regex.Escape(u) + "(?![가-힣])");
                    var nums = new List<long>();
                    if (items.Count >= 2) foreach (Match x in items) nums.Add(Num(x.Groups[1].Value));
                    else if (items.Count == 0)
                    {
                        // (소방위 10, 소방장 20) 처럼 단위 없이 이름 + 숫자만
                        var parts = Regex.Split(inner, @"[,，·/]");
                        if (parts.Length < 2) continue;
                        foreach (var part in parts)
                        {
                            var pm = Regex.Match(part.Trim(), @"^[가-힣A-Za-z\s]{1,12}\s*[:：]?\s*(\d[\d,]*)$");
                            if (!pm.Success) { nums.Clear(); break; }
                            nums.Add(Num(pm.Groups[1].Value));
                        }
                    }
                    if (nums.Count < 2 || nums.Any(x => x < 0)) continue;
                    long total = Num(m.Groups["n"].Value), sum = nums.Sum();
                    if (total >= 0 && sum != total)
                        Add(c, 0, "합계", i, m.Index, m.Length, "합계가 " + total.ToString("N0") + u + "인데 괄호 안을 더하면 " + sum.ToString("N0") + u + "입니다.", null);
                }
        }

        // ── 숫자 표기 ────────────────────────────────────
        static void Numbers(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                foreach (Match m in Regex.Matches(p, @"(?<![\d,.\-/:A-Za-z])(\d{5,})(?![\d,.\-/:A-Za-z])"))
                {
                    string v = m.Value;
                    if (v.Length == 8 && (v.StartsWith("19") || v.StartsWith("20"))) continue;        // 20261215
                    if (v.StartsWith("0")) continue;                                                   // 번호 · 우편
                    string after = p.Substring(m.Index + m.Length);
                    if (!Regex.IsMatch(after, @"^\s*(원|명|개|건|대|천원|만원|㎡|m2|평|km|m|회|시간|kg|L|천|만|억)")) continue;   // 금액 · 수량에만
                    Add(c, 2, "숫자 쉼표", i, m.Index, m.Length, "큰 숫자는 세 자리마다 쉼표를 찍으면 읽기 쉽습니다.", long.Parse(v).ToString("N0"));
                }
                foreach (Match m in Regex.Matches(p, @"(?<![\d,])\d{1,3}(?:,\d{3})*,(?:\d{1,2}|\d{4,})(?!\d)"))
                {
                    // 「1, 2, 3」 같은 나열은 쉼표 뒤 띄어쓰기가 있으므로 여기에 안 걸린다
                    Add(c, 1, "숫자 쉼표", i, m.Index, m.Length, "쉼표 자리가 맞지 않습니다(세 자리마다).", null);
                }
            }
        }

        // ── 개인정보 ─────────────────────────────────────
        static void Privacy(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                foreach (Match m in Regex.Matches(p, @"(?<!\d)(\d{2})(\d{2})(\d{2})\s*-\s*([1-8])(\d{6}|\*{6}|\d\*{5})(?!\d)"))
                {
                    int mo = int.Parse(m.Groups[2].Value), d = int.Parse(m.Groups[3].Value);
                    if (mo < 1 || mo > 12 || d < 1 || d > 31) continue;
                    if (m.Groups[5].Value.Contains("*")) continue;     // 이미 가림
                    Add(c, 0, "개인정보", i, m.Index, m.Length, "주민등록번호로 보이는 숫자가 있습니다. 공개 · 외부 발송 문서라면 뒷자리를 가리세요.", m.Groups[1].Value + m.Groups[2].Value + m.Groups[3].Value + "-" + m.Groups[4].Value + "******");
                }
                foreach (Match m in Regex.Matches(p, @"(?<!\d)01[016789]\s*-?\s*\d{3,4}\s*-?\s*\d{4}(?!\d)"))
                    Add(c, 1, "개인정보", i, m.Index, m.Length, "휴대전화 번호가 있습니다. 외부로 나가는 문서라면 가리거나 사무실 번호로 바꾸세요.", null);
            }
        }

        // ── 맞춤법 · 다듬은 말(자주 틀리는 것만) ─────────────
        class Rule { public Regex Re; public string Fix, Msg; public int Level; }
        static readonly List<Rule> rules = new List<Rule>();
        static void R(int lv, string re, string fix, string msg) { rules.Add(new Rule { Level = lv, Re = new Regex(re, RegexOptions.Compiled), Fix = fix, Msg = msg }); }
        static Checker()
        {
            R(1, "몇\\s?일(?![간째])", "며칠", "「며칠」이 맞습니다.");
            R(1, "([할줄볼갈올될알릴])께(?=요|\\s|[.!,~]|$)", "$1게", "「~ㄹ게(요)」가 맞습니다.");
            R(1, "금새", "금세", "「금세」가 맞습니다.");
            R(1, "역활", "역할", "「역할」이 맞습니다.");
            R(1, "됬", "됐", "「됐」(되었)이 맞습니다.");
            R(1, "됄", "될", "「될」이 맞습니다.");
            R(1, "일일히", "일일이", "「일일이」가 맞습니다.");
            R(1, "깨끗히", "깨끗이", "「깨끗이」가 맞습니다.");
            R(1, "오랫만", "오랜만", "「오랜만」이 맞습니다.");
            R(1, "희안", "희한", "「희한」이 맞습니다.");
            R(1, "왠만", "웬만", "「웬만」이 맞습니다.");
            R(1, "웬지", "왠지", "「왠지」가 맞습니다.");
            R(1, "왠일", "웬일", "「웬일」이 맞습니다.");
            R(1, "어떻해", "어떡해", "「어떡해」가 맞습니다.");
            R(1, "(?<![가-힣])되요", "돼요", "「돼요」(되어요)가 맞습니다.");
            R(1, "안되요", "안 돼요", "「안 돼요」가 맞습니다.");
            R(1, "갯수", "개수", "「개수」가 맞습니다.");
            R(1, "댓가", "대가", "「대가」가 맞습니다.");
            R(1, "촛점", "초점", "「초점」이 맞습니다.");
            R(1, "내노라", "내로라", "「내로라」가 맞습니다.");
            R(1, "어의\\s?없", "어이없", "「어이없다」가 맞습니다.");
            R(1, "염두해", "염두에", "「염두에 두다」가 맞습니다.");
            R(1, "([있없았었였했됐겠])슴(?![가-힣])", "$1음", "「~음」이 맞습니다(있음 · 없음 · 하였음).");
            R(1, "읍니다", "습니다", "「~습니다」가 맞습니다.");
            R(1, "바램(?!이 불)", "바람", "「바람」(바라다)이 맞습니다.");
            R(1, "구지(?=\\s|[가-힣])", "굳이", "「굳이」가 맞습니다.");
            R(1, "설겆이", "설거지", "「설거지」가 맞습니다.");
            R(1, "결제\\s?(문서|권자|라인|를 받|를 올|올|요청|대기|상신)|전자\\s?결제", null, "승인 절차라면 「결재」입니다(「결제」는 돈을 치르는 것).");
            R(1, "(?<![가-힣])재가\\s?(를|받)", null, "「재가(裁可)」가 맞는지 확인하세요(결재 · 승인).");
            R(2, "(?<![가-힣])금번", "이번", "다듬은 말: 「이번」");
            R(2, "(?<![가-힣])익일", "다음 날", "다듬은 말: 「다음 날」");
            R(2, "(?<![가-힣])명일(?![가-힣])", "내일", "다듬은 말: 「내일」");
            R(2, "(?<![가-힣])금일(?![가-힣])", "오늘", "다듬은 말: 「오늘」");
            R(2, "(?<![가-힣])상기(?=\\s?(의|와|한|사항|내용|건|일정|계획|자료|기관|인원))", "위", "다듬은 말: 「위」");
            R(2, "(?<![가-힣])하기(?=\\s?(와|의|사항|내용)(?![가-힣]))", "아래", "다듬은 말: 「아래」");
            R(2, "가일층", "한층 더", "다듬은 말: 「한층 더」");
            R(2, "시건\\s?장치", "잠금장치", "다듬은 말: 「잠금장치」");
            R(2, "(?<![가-힣])차기(?=\\s?(회의|일정|교육))", "다음", "다듬은 말: 「다음」");
            R(2, "(?<![가-힣])기\\s?시행", "이미 시행", "다듬은 말: 「이미」");
        }

        static void Spelling(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                foreach (var r in rules)
                    foreach (Match m in r.Re.Matches(p))
                        Add(c, r.Level, r.Level == 2 ? "다듬은 말" : "맞춤법", i, m.Index, m.Length, r.Msg, r.Fix == null ? null : m.Result(r.Fix));
            }
        }

        static bool FinalL(char ch) { return ch >= '가' && ch <= '힣' && (ch - '가') % 28 == 8; }   // 받침 ㄹ
        static bool FinalN(char ch) { return ch >= '가' && ch <= '힣' && (ch - '가') % 28 == 4; }   // 받침 ㄴ
        static readonly HashSet<string> GeotWords = new HashSet<string> { "들것", "날것", "탈것", "별것", "온것", "이것", "그것", "저것", "요것", "고것", "아무것", "갖은것" };

        static void Spacing(Ctx c)
        {
            for (int i = 0; i < c.P.Count; i++)
            {
                string p = c.P[i];
                // 할수 있다 → 할 수 있다
                for (int k = 1; k + 1 < p.Length; k++)
                {
                    if (p[k] != '수' || !FinalL(p[k - 1])) continue;
                    int j = k + 1; while (j < p.Length && p[j] == ' ') j++;
                    if (j < p.Length && (p[j] == '있' || p[j] == '없'))
                    {
                        if (k >= 2 && p[k - 2] >= '가' && p[k - 2] <= '힣' && p[k - 1] == '할' && p[k - 2] == '마') continue;
                        Add(c, 2, "띄어쓰기", i, k - 1, j - k + 2, "「~ㄹ 수 있다/없다」는 띄어 씁니다.", p[k - 1] + " 수 " + p[j]);
                    }
                }
                // 하는것 · 할것 → 하는 것 · 할 것
                for (int k = 1; k < p.Length; k++)
                {
                    if (p[k] != '것') continue;
                    char a = p[k - 1];
                    if (!(FinalL(a) || FinalN(a) || a == '는')) continue;
                    string w = (k >= 2 ? p.Substring(k - 2, 3) : p.Substring(k - 1, 2));
                    if (GeotWords.Contains(p.Substring(k - 1, 2)) || GeotWords.Contains(w)) continue;
                    if (k >= 2 && p[k - 2] >= '가' && p[k - 2] <= '힣' && GeotWords.Contains(p.Substring(k - 2, 3))) continue;
                    Add(c, 2, "띄어쓰기", i, k - 1, 2, "「~는 것 · ~ㄹ 것」의 「것」은 띄어 씁니다.", a + " 것");
                }
                // 같은 낱말 두 번(「의 의」 「계획 계획」)
                foreach (Match m in Regex.Matches(p, @"(?<![가-힣A-Za-z0-9])([가-힣A-Za-z]{2,})\s+\1(?![가-힣A-Za-z0-9])"))
                    Add(c, 1, "겹친 낱말", i, m.Index, m.Length, "같은 낱말이 두 번 연달아 있습니다.", m.Groups[1].Value);
            }
        }

        // ── 개조식 문장 끝 ───────────────────────────────
        static readonly Regex reBullet = new Regex(@"^\s*(?:[○◦ㅇ□■▪▫◆◇•·\-–※➊-➓❶-❿]|\d{1,2}[.)]|[가-하][.)]|\(\d{1,2}\)|\([가-하]\)|[①-⑳])\s*\S", RegexOptions.Compiled);
        static readonly Regex reGaejo = new Regex(@"(함|임|음|됨|있음|없음|예정|필요|바람|요망|완료|추진|실시|검토|확인|요청|협조|계획|중)\s*[.。]?\s*$|[가-힣A-Za-z0-9)」』%]\s*$", RegexOptions.Compiled);
        static readonly Regex reSeosul = new Regex(@"(습니다|입니다|합니다|됩니다|했다|한다|이다|였다|하였다|된다|있다|없다)\s*[.。!]?\s*$", RegexOptions.Compiled);

        static void Endings(Ctx c)
        {
            var bullets = new List<int>();
            for (int i = 0; i < c.P.Count; i++)
                if (reBullet.IsMatch(c.P[i]) && c.P[i].Trim().Length >= 8 && !Regex.IsMatch(c.P[i], @"^\s*\d{1,2}\.\s")) bullets.Add(i);   // 공문 「1.」 문장은 서술형이 맞다
            if (bullets.Count < 6) return;
            var seosul = bullets.Where(i => reSeosul.IsMatch(c.P[i])).ToList();
            int gaejo = bullets.Count - seosul.Count;
            if (seosul.Count > 0 && seosul.Count * 5 <= bullets.Count && gaejo >= 5)
                foreach (int i in seosul)
                {
                    var m = reSeosul.Match(c.P[i]);
                    Add(c, 2, "개조식 끝맺음", i, m.Index, m.Length, "다른 항목은 개조식(~함 · ~임)인데 이 항목만 서술형(~다)입니다.", null);
                }
            // 끝에 마침표를 찍은 항목과 안 찍은 항목이 섞임
            var dot = bullets.Where(i => Regex.IsMatch(c.P[i], @"[가-힣]\.\s*$")).ToList();
            var nodot = bullets.Where(i => Regex.IsMatch(c.P[i], @"[가-힣]\s*$")).ToList();
            if (dot.Count > 0 && nodot.Count > 0 && Math.Min(dot.Count, nodot.Count) * 4 <= Math.Max(dot.Count, nodot.Count))
            {
                var few = (dot.Count < nodot.Count ? dot : nodot).Where(i => !(seosul.Count * 5 <= bullets.Count && seosul.Contains(i))).ToList();
                foreach (int i in few.Take(10))
                {
                    string p = c.P[i].TrimEnd();
                    Add(c, 2, "개조식 끝맺음", i, Math.Max(0, p.Length - 6), Math.Min(6, p.Length),
                        dot.Count < nodot.Count ? "다른 항목과 달리 끝에 마침표가 있습니다(통일)." : "다른 항목과 달리 끝에 마침표가 없습니다(통일).", null);
                }
            }
        }

        // ── 공문 끝 표시 ─────────────────────────────────
        static void Closing(Ctx c)
        {
            int n = c.P.Count;
            bool gongmun = c.P.Any(p => Regex.IsMatch(p, @"^\s*수\s*신\s*[:：]?\s*\S"));   // 「수신」 줄이 있는 공문만(보고서의 「붙임 1」 제목은 아님)
            bool hasEnd = c.P.Any(p => Regex.IsMatch(p, @"끝\s*\.\s*$"));
            if (gongmun && !hasEnd)
            {
                int last = Enumerable.Range(0, n).LastOrDefault(i => Regex.IsMatch(c.P[i], @"^\s*붙\s*임"));
                if (last == 0 && !Regex.IsMatch(c.P.Count > 0 ? c.P[0] : "", "붙")) last = Enumerable.Range(0, n).Last(i => c.P[i].Trim().Length > 0);
                Add(c, 1, "끝 표시", last, 0, Math.Min(20, c.P[last].Length), "공문 본문(또는 붙임) 끝에 「끝.」 표시가 없습니다.", null);
            }
            for (int i = 0; i < n; i++)
            {
                var m = Regex.Match(c.P[i], @"(\S)( ?)끝\s*\.\s*$");
                if (m.Success && m.Groups[2].Length < 2 && !Regex.IsMatch(c.P[i], @"(^|\s)끝\.\s*$") && m.Groups[1].Value != " ")
                    Add(c, 2, "끝 표시", i, m.Index, m.Length, "「끝」 앞은 두 칸(한 글자) 띄웁니다: 「…1부.  끝.」", m.Groups[1].Value + "  끝.");
                else if (m.Success && m.Groups[2].Length == 1)
                    Add(c, 2, "끝 표시", i, m.Index, m.Length, "「끝」 앞은 두 칸(한 글자) 띄웁니다: 「…1부.  끝.」", m.Groups[1].Value + "  끝.");
            }
        }

        // ── 글 꺼내기 ────────────────────────────────────
        /// <summary>파일에서 문단 글을 꺼낸다(hwpx · docx · txt). 못 읽으면 예외 메시지.</summary>
        public static List<string> Extract(string file)
        {
            string ext = Path.GetExtension(file).ToLowerInvariant();
            byte[] bytes;
            using (var fs = new FileStream(file, FileMode.Open, FileAccess.Read, FileShare.ReadWrite | FileShare.Delete))
            using (var ms = new MemoryStream()) { fs.CopyTo(ms); bytes = ms.ToArray(); }
            if (ext == ".hwpx" || ext == ".owpml") return FromZip(bytes, e => e.StartsWith("Contents/section", StringComparison.OrdinalIgnoreCase) && e.EndsWith(".xml", StringComparison.OrdinalIgnoreCase), "p", "t", "http://www.hancom.co.kr/hwpml/2011/paragraph");
            if (ext == ".docx") return FromZip(bytes, e => e == "word/document.xml", "p", "t", "http://schemas.openxmlformats.org/wordprocessingml/2006/main");
            if (ext == ".txt" || ext == ".csv" || ext == ".md") return Split(Decode(bytes));
            if (ext == ".hwp") throw new NotSupportedException("hwp(예전 한글 파일)는 바로 읽지 못합니다.\n한글에서 [파일 → 다른 이름으로 저장 → 파일 형식: 한글 표준 문서(*.hwpx)]로 저장해 넣거나,\n본문을 Ctrl+A → Ctrl+C 로 복사한 뒤 [복사한 글 점검]을 누르세요.");
            throw new NotSupportedException("이 파일 형식은 읽지 못합니다(hwpx · docx · txt 만).\n본문을 복사한 뒤 [복사한 글 점검]을 누르세요.");
        }

        public static List<string> Split(string text)
        {
            return (text ?? "").Replace("\r\n", "\n").Replace('\r', '\n').Split('\n').ToList();
        }

        static string Decode(byte[] b)
        {
            if (b.Length >= 3 && b[0] == 0xEF && b[1] == 0xBB && b[2] == 0xBF) return Encoding.UTF8.GetString(b, 3, b.Length - 3);
            if (b.Length >= 2 && b[0] == 0xFF && b[1] == 0xFE) return Encoding.Unicode.GetString(b, 2, b.Length - 2);
            try { return new UTF8Encoding(false, true).GetString(b); }
            catch { try { return Encoding.GetEncoding(949).GetString(b); } catch { return Encoding.Default.GetString(b); } }
        }

        static List<string> FromZip(byte[] bytes, Func<string, bool> pick, string pName, string tName, string ns)
        {
            var res = new List<string>();
            using (var ms = new MemoryStream(bytes))
            using (var zip = new ZipArchive(ms, ZipArchiveMode.Read))
            {
                var entries = zip.Entries.Where(e => pick(e.FullName.Replace('\\', '/'))).OrderBy(e => SectionNo(e.FullName)).ToList();
                if (entries.Count == 0) throw new InvalidDataException("문서 본문을 찾지 못했습니다.");
                foreach (var e in entries)
                    using (var s = e.Open())
                    {
                        var doc = new XmlDocument();
                        doc.Load(s);
                        Walk(doc.DocumentElement, pName, tName, ns, res);
                    }
            }
            return res;
        }

        static int SectionNo(string n) { var m = Regex.Match(n, @"(\d+)\.xml$"); return m.Success ? int.Parse(m.Groups[1].Value) : 0; }

        /// <summary>문단(p) 하나 = 한 줄. 표 · 글상자 안 문단도 각각 한 줄(바깥 문단 글에 섞지 않는다).</summary>
        static void Walk(XmlNode node, string pName, string tName, string ns, List<string> res)
        {
            foreach (XmlNode ch in node.ChildNodes)
            {
                if (ch.NodeType != XmlNodeType.Element) continue;
                if (ch.LocalName == pName && ch.NamespaceURI == ns) Para(ch, pName, tName, ns, res);
                else Walk(ch, pName, tName, ns, res);
            }
        }

        static void Para(XmlNode p, string pName, string tName, string ns, List<string> res)
        {
            var sb = new StringBuilder();
            var inner = new List<XmlNode>();
            Collect(p, pName, tName, ns, sb, inner);
            res.Add(sb.ToString());
            foreach (var n in inner)
            {
                if (n.LocalName == pName && n.NamespaceURI == ns) Para(n, pName, tName, ns, res);
                else Walk(n, pName, tName, ns, res);
            }
        }

        static void Collect(XmlNode node, string pName, string tName, string ns, StringBuilder sb, List<XmlNode> inner)
        {
            foreach (XmlNode ch in node.ChildNodes)
            {
                if (ch.NodeType == XmlNodeType.Text || ch.NodeType == XmlNodeType.SignificantWhitespace || ch.NodeType == XmlNodeType.Whitespace || ch.NodeType == XmlNodeType.CDATA)
                {
                    if (node.LocalName == tName) sb.Append(ch.Value);
                    continue;
                }
                if (ch.NodeType != XmlNodeType.Element) continue;
                if (ch.LocalName == "tbl") { inner.Add(ch); continue; }                          // 표: 칸 문단은 따로
                if (ch.LocalName == pName && ch.NamespaceURI == ns) { inner.Add(ch); continue; }  // 글상자 등 안쪽 문단
                if (ch.LocalName == "tab") { sb.Append('\t'); continue; }
                if (ch.LocalName == "lineBreak" || ch.LocalName == "br" || ch.LocalName == "cr") { sb.Append(' '); continue; }
                Collect(ch, pName, tName, ns, sb, inner);
            }
        }

        /// <summary>점검 결과를 글로(메일 · 메신저에 붙이기)</summary>
        public static string Report(string name, List<Finding> list, int paras)
        {
            var sb = new StringBuilder();
            sb.AppendLine("[결재 전 점검] " + name + " — " + DateTime.Now.ToString("yyyy. M. d. HH:mm"));
            sb.AppendLine("문단 " + paras + "개 · " + string.Join(" · ", Enumerable.Range(0, 3).Select(l => LevelNames[l] + " " + list.Count(f => f.Level == l))));
            sb.AppendLine();
            foreach (var f in list)
            {
                sb.Append("[" + LevelNames[f.Level] + "] " + f.Kind + " — " + f.Message);
                if (!string.IsNullOrEmpty(f.Fix)) sb.Append(" → " + f.Fix);
                sb.AppendLine();
                sb.AppendLine("    " + f.Context);
            }
            sb.AppendLine();
            sb.AppendLine("※ 규칙으로 찾는 기계 점검입니다. 내용 · 근거가 맞는지는 따로 확인하세요.");
            return sb.ToString();
        }
    }
}
