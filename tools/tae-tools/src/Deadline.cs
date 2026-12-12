// 기한 계산: 근무일(주말 · 공휴일 빼기) / 달력일 더하기 · 빼기, 남은 날 세기
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Text.RegularExpressions;

namespace TaeTools
{
    /// <summary>관공서 공휴일(대체공휴일 · 선거일 포함). 확인 기준: 우주항공청 월력요항 · 인사혁신처 발표(2026-12-12 확인).
    /// 표에 없는 해는 주말만 뺀다(Known 으로 알림). 구글 캘린더의 공휴일도 함께 쓴다(Extra).</summary>
    static class Holidays
    {
        static readonly Dictionary<DateTime, string> table = new Dictionary<DateTime, string>();
        public static readonly HashSet<int> KnownYears = new HashSet<int> { 2025, 2026, 2027 };
        /// <summary>업무 달력(구글)에서 받은 공휴일 — 표에 없는 임시공휴일까지</summary>
        public static Func<DateTime, string> Extra;

        static void A(int y, int m, int d, string n) { table[new DateTime(y, m, d)] = n; }
        static Holidays()
        {
            // 2025
            A(2025, 1, 1, "신정"); A(2025, 1, 27, "임시공휴일"); A(2025, 1, 28, "설날 연휴"); A(2025, 1, 29, "설날"); A(2025, 1, 30, "설날 연휴");
            A(2025, 3, 1, "3·1절"); A(2025, 3, 3, "대체공휴일(3·1절)"); A(2025, 5, 5, "어린이날 · 부처님오신날"); A(2025, 5, 6, "대체공휴일");
            A(2025, 6, 3, "대통령 선거일"); A(2025, 6, 6, "현충일"); A(2025, 8, 15, "광복절"); A(2025, 10, 3, "개천절");
            A(2025, 10, 5, "추석 연휴"); A(2025, 10, 6, "추석"); A(2025, 10, 7, "추석 연휴"); A(2025, 10, 8, "대체공휴일(추석)"); A(2025, 10, 9, "한글날"); A(2025, 12, 25, "성탄절");
            // 2026 (노동절 · 제헌절 공휴일 — 2026년부터)
            A(2026, 1, 1, "신정"); A(2026, 2, 16, "설날 연휴"); A(2026, 2, 17, "설날"); A(2026, 2, 18, "설날 연휴");
            A(2026, 3, 1, "3·1절"); A(2026, 3, 2, "대체공휴일(3·1절)"); A(2026, 5, 1, "노동절"); A(2026, 5, 5, "어린이날");
            A(2026, 5, 24, "부처님오신날"); A(2026, 5, 25, "대체공휴일(부처님오신날)"); A(2026, 6, 3, "지방선거일"); A(2026, 6, 6, "현충일");
            A(2026, 7, 17, "제헌절"); A(2026, 8, 15, "광복절"); A(2026, 8, 17, "대체공휴일(광복절)");
            A(2026, 9, 24, "추석 연휴"); A(2026, 9, 25, "추석"); A(2026, 9, 26, "추석 연휴");
            A(2026, 10, 3, "개천절"); A(2026, 10, 5, "대체공휴일(개천절)"); A(2026, 10, 9, "한글날"); A(2026, 12, 25, "성탄절");
            // 2027
            A(2027, 1, 1, "신정"); A(2027, 2, 6, "설날 연휴"); A(2027, 2, 7, "설날"); A(2027, 2, 8, "설날 연휴"); A(2027, 2, 9, "대체공휴일(설날)");
            A(2027, 3, 1, "3·1절"); A(2027, 5, 1, "노동절"); A(2027, 5, 3, "대체공휴일(노동절)"); A(2027, 5, 5, "어린이날"); A(2027, 5, 13, "부처님오신날");
            A(2027, 6, 6, "현충일"); A(2027, 7, 17, "제헌절"); A(2027, 7, 19, "대체공휴일(제헌절)"); A(2027, 8, 15, "광복절"); A(2027, 8, 16, "대체공휴일(광복절)");
            A(2027, 9, 14, "추석 연휴"); A(2027, 9, 15, "추석"); A(2027, 9, 16, "추석 연휴");
            A(2027, 10, 3, "개천절"); A(2027, 10, 4, "대체공휴일(개천절)"); A(2027, 10, 9, "한글날"); A(2027, 10, 11, "대체공휴일(한글날)");
            A(2027, 12, 25, "성탄절"); A(2027, 12, 27, "대체공휴일(성탄절)");
        }

        public static string NameOf(DateTime d)
        {
            d = d.Date;
            string n;
            if (table.TryGetValue(d, out n)) return n;
            if (Extra != null) { try { n = Extra(d); if (!string.IsNullOrEmpty(n)) return n; } catch { } }
            return null;
        }
        public static bool IsWeekend(DateTime d) { return d.DayOfWeek == DayOfWeek.Saturday || d.DayOfWeek == DayOfWeek.Sunday; }
        public static bool IsOff(DateTime d) { return IsWeekend(d) || NameOf(d) != null; }
        public static bool Known(DateTime d) { return KnownYears.Contains(d.Year); }
    }

    class DeadlineResult
    {
        public DateTime Date;
        public int Weekends, Holidays;               // 건너뛴 날 수
        public List<string> HolidayNames = new List<string>();
        public bool Moved;                           // 마지막 날이 쉬는 날이라 다음 근무일로 미룸
        public string MovedFrom;
        public bool Unknown;                         // 공휴일 표가 없는 해를 지남
    }

    static class Deadline
    {
        static readonly string[] Wd = { "일", "월", "화", "수", "목", "금", "토" };
        public static string Day(DateTime d) { return Wd[(int)d.DayOfWeek]; }
        /// <summary>공문 날짜 표기: 2026. 12. 21.(월)</summary>
        public static string Formal(DateTime d) { return d.Year + ". " + d.Month + ". " + d.Day + ".(" + Day(d) + ")"; }
        public static string Short(DateTime d) { return d.Month + ". " + d.Day + ".(" + Day(d) + ")"; }

        /// <summary>근무일 n일 뒤(n&lt;0 이면 전). 기준일은 세지 않는다.</summary>
        public static DeadlineResult AddWork(DateTime from, int n)
        {
            var r = new DeadlineResult();
            var d = from.Date; int step = n >= 0 ? 1 : -1, left = Math.Abs(n);
            int guard = 0;
            while (left > 0 && guard++ < 5000)
            {
                d = d.AddDays(step);
                if (!Holidays.Known(d)) r.Unknown = true;
                if (Holidays.IsWeekend(d)) { r.Weekends++; continue; }
                var hn = Holidays.NameOf(d);
                if (hn != null) { r.Holidays++; r.HolidayNames.Add(Short(d) + " " + hn); continue; }
                left--;
            }
            r.Date = d;
            return r;
        }

        /// <summary>달력일 n일 뒤(전). moveOff: 마지막 날이 토 · 일 · 공휴일이면 그다음 근무일로(민법 제161조 방식).</summary>
        public static DeadlineResult AddDays(DateTime from, int n, bool moveOff)
        {
            var r = new DeadlineResult { Date = from.Date.AddDays(n) };
            if (!Holidays.Known(r.Date)) r.Unknown = true;
            if (moveOff && Holidays.IsOff(r.Date))
            {
                r.MovedFrom = Formal(r.Date) + (Holidays.NameOf(r.Date) != null ? " " + Holidays.NameOf(r.Date) : "");
                var d = r.Date;
                int guard = 0;
                while (Holidays.IsOff(d) && guard++ < 60) d = d.AddDays(1);
                r.Date = d; r.Moved = true;
            }
            return r;
        }

        public static DeadlineResult AddMonths(DateTime from, int n, bool moveOff)
        {
            var r = new DeadlineResult { Date = from.Date.AddMonths(n) };
            if (moveOff && Holidays.IsOff(r.Date))
            {
                r.MovedFrom = Formal(r.Date);
                var d = r.Date; int guard = 0;
                while (Holidays.IsOff(d) && guard++ < 60) d = d.AddDays(1);
                r.Date = d; r.Moved = true;
            }
            return r;
        }

        /// <summary>from(제외) 다음 날부터 to(포함)까지 근무일 수. to 가 앞이면 음수.</summary>
        public static int WorkDaysBetween(DateTime from, DateTime to, List<string> holidaysOut = null)
        {
            from = from.Date; to = to.Date;
            if (to == from) return 0;
            int sign = to > from ? 1 : -1, n = 0;
            var a = sign > 0 ? from.AddDays(1) : to; var b = sign > 0 ? to : from.AddDays(-1);
            for (var d = a; d <= b; d = d.AddDays(1))
            {
                if (Holidays.IsWeekend(d)) continue;
                var hn = Holidays.NameOf(d);
                if (hn != null) { if (holidaysOut != null) holidaysOut.Add(Short(d) + " " + hn); continue; }
                n++;
            }
            return n * sign;
        }

        // ── 한 줄로 쓰기 ─────────────────────────────────
        public class Parsed
        {
            public DateTime Base;                // 기준일
            public DateTime? Target;             // 「12/31까지」
            public int N; public string Unit;    // work · day · week · month
            public bool Before;                  // 전
            public bool HasBase;
        }

        static readonly Regex reDate = new Regex(@"(?:(\d{4}|\d{2})\s*[.\-/년]\s*)?(\d{1,2})\s*[.\-/월]\s*(\d{1,2})\s*일?\.?", RegexOptions.Compiled);

        public static DateTime? ParseDate(string s, DateTime today)
        {
            if (string.IsNullOrWhiteSpace(s)) return null;
            s = s.Trim();
            if (s == "오늘") return today.Date;
            if (s == "내일") return today.Date.AddDays(1);
            if (s == "모레") return today.Date.AddDays(2);
            var m = reDate.Match(s);
            if (!m.Success) return null;
            try
            {
                int mo = int.Parse(m.Groups[2].Value), d = int.Parse(m.Groups[3].Value);
                int y = today.Year;
                bool hasY = m.Groups[1].Success && m.Groups[1].Value.Length > 0;
                if (hasY) { y = int.Parse(m.Groups[1].Value); if (y < 100) y += 2000; }
                var r = new DateTime(y, mo, d);
                // 연도 없이 쓴 날짜가 석 달 넘게 지났으면 내년(12월에 「1/15」라고 쓰면 다음 해 1월)
                if (!hasY && r < today.Date.AddMonths(-3)) r = r.AddYears(1);
                return r;
            }
            catch { return null; }
        }

        /// <summary>「근무일 7일 뒤」 「7근무일」 「3주 뒤」 「1개월 후」 「12/31까지」 「1/15에서 10근무일 전」 「2027.1.15 -5」</summary>
        public static Parsed Parse(string s, DateTime today)
        {
            if (string.IsNullOrWhiteSpace(s)) return null;
            s = s.Trim();
            var p = new Parsed { Base = today.Date };
            // 기준일
            var dm = reDate.Match(s);
            string rest = s;
            if (dm.Success)
            {
                var d = ParseDate(dm.Value, today);
                if (d == null) return null;
                rest = s.Remove(dm.Index, dm.Length);
                if (Regex.IsMatch(rest, @"^\s*(까지|까지\s*남은|남은|$)") && !Regex.IsMatch(rest, @"\d")) { p.Target = d; return p; }
                p.Base = d.Value; p.HasBase = true;
            }
            else if (Regex.IsMatch(s, @"^(오늘|내일|모레)"))
            {
                var w = Regex.Match(s, @"^(오늘|내일|모레)").Value;
                p.Base = ParseDate(w, today).Value; p.HasBase = w != "오늘";
                rest = s.Substring(w.Length);
            }
            var nm = Regex.Match(rest, @"([+\-]?)\s*(\d{1,4})\s*(근무일|영업일|평일|일|주|개월|달)?");
            if (!nm.Success) return null;
            p.N = int.Parse(nm.Groups[2].Value);
            string u = nm.Groups[3].Value;
            bool work = Regex.IsMatch(rest, "근무일|영업일|평일|근무\\s*일");
            p.Unit = work ? "work" : u == "주" ? "week" : (u == "개월" || u == "달") ? "month" : u == "일" ? "day" : "";   // "" = 화면에서 고른 방식(근무일/달력일)
            p.Before = nm.Groups[1].Value == "-" || Regex.IsMatch(rest, "전|앞|이전|빼");
            return p;
        }
    }
}
