// 관공서 공휴일 표와 근무일 세기 — 한 줄 입력의 「5근무일 뒤」에 쓴다
using System;
using System.Collections.Generic;
using System.Text.RegularExpressions;

namespace TaePlan
{
    /// <summary>관공서 공휴일(대체공휴일 · 선거일 포함). 확인 기준: 우주항공청 월력요항 · 인사혁신처 발표(2026-12-12 확인).
    /// 표에 없는 해는 구글 휴일 달력에서 받은 공휴일(Extra)을 쓰고, 그것도 없으면 주말만 뺀다.</summary>
    static class Holidays
    {
        static readonly Dictionary<DateTime, string> table = new Dictionary<DateTime, string>();
        public static readonly HashSet<int> KnownYears = new HashSet<int> { 2025, 2026, 2027 };
        /// <summary>표에 없는 해의 공휴일 이름(구글 휴일 달력). 기념일(어버이날 등)은 거른다.</summary>
        public static Func<DateTime, string> Extra;
        static readonly Regex NotOff = new Regex("어버이|스승|식목|국군|발렌타인|화이트|빼빼로|동지|한식|단오|칠석|정월|이브|전날(?!.*연휴)|기념일");
        public static bool IsObservance(string title) { return NotOff.IsMatch(title ?? ""); }

        static void A(int y, int m, int d, string n) { table[new DateTime(y, m, d)] = n; }
        static Holidays()
        {
            // 2025
            A(2025, 1, 1, "신정"); A(2025, 1, 27, "임시공휴일"); A(2025, 1, 28, "설날 연휴"); A(2025, 1, 29, "설날"); A(2025, 1, 30, "설날 연휴");
            A(2025, 3, 1, "3·1절"); A(2025, 3, 3, "대체공휴일"); A(2025, 5, 5, "어린이날"); A(2025, 5, 6, "대체공휴일");
            A(2025, 6, 3, "대통령 선거일"); A(2025, 6, 6, "현충일"); A(2025, 8, 15, "광복절"); A(2025, 10, 3, "개천절");
            A(2025, 10, 5, "추석 연휴"); A(2025, 10, 6, "추석"); A(2025, 10, 7, "추석 연휴"); A(2025, 10, 8, "대체공휴일"); A(2025, 10, 9, "한글날"); A(2025, 12, 25, "성탄절");
            // 2026 (노동절 · 제헌절 공휴일 — 2026년부터)
            A(2026, 1, 1, "신정"); A(2026, 2, 16, "설날 연휴"); A(2026, 2, 17, "설날"); A(2026, 2, 18, "설날 연휴");
            A(2026, 3, 1, "3·1절"); A(2026, 3, 2, "대체공휴일"); A(2026, 5, 1, "노동절"); A(2026, 5, 5, "어린이날");
            A(2026, 5, 24, "부처님오신날"); A(2026, 5, 25, "대체공휴일"); A(2026, 6, 3, "지방선거일"); A(2026, 6, 6, "현충일");
            A(2026, 7, 17, "제헌절"); A(2026, 8, 15, "광복절"); A(2026, 8, 17, "대체공휴일");
            A(2026, 9, 24, "추석 연휴"); A(2026, 9, 25, "추석"); A(2026, 9, 26, "추석 연휴");
            A(2026, 10, 3, "개천절"); A(2026, 10, 5, "대체공휴일"); A(2026, 10, 9, "한글날"); A(2026, 12, 25, "성탄절");
            // 2027
            A(2027, 1, 1, "신정"); A(2027, 2, 6, "설날 연휴"); A(2027, 2, 7, "설날"); A(2027, 2, 8, "설날 연휴"); A(2027, 2, 9, "대체공휴일");
            A(2027, 3, 1, "3·1절"); A(2027, 5, 1, "노동절"); A(2027, 5, 3, "대체공휴일"); A(2027, 5, 5, "어린이날"); A(2027, 5, 13, "부처님오신날");
            A(2027, 6, 6, "현충일"); A(2027, 7, 17, "제헌절"); A(2027, 7, 19, "대체공휴일"); A(2027, 8, 15, "광복절"); A(2027, 8, 16, "대체공휴일");
            A(2027, 9, 14, "추석 연휴"); A(2027, 9, 15, "추석"); A(2027, 9, 16, "추석 연휴");
            A(2027, 10, 3, "개천절"); A(2027, 10, 4, "대체공휴일"); A(2027, 10, 9, "한글날"); A(2027, 10, 11, "대체공휴일");
            A(2027, 12, 25, "성탄절"); A(2027, 12, 27, "대체공휴일");
        }

        public static string NameOf(DateTime d)
        {
            d = d.Date;
            string n;
            if (table.TryGetValue(d, out n)) return n;
            if (KnownYears.Contains(d.Year) || Extra == null) return null;
            try { n = Extra(d); return string.IsNullOrEmpty(n) || IsObservance(n) ? null : n; } catch { return null; }
        }
        public static bool IsWeekend(DateTime d) { return d.DayOfWeek == DayOfWeek.Saturday || d.DayOfWeek == DayOfWeek.Sunday; }
        public static bool IsOff(DateTime d) { return IsWeekend(d) || NameOf(d) != null; }

        /// <summary>근무일 n일 뒤(n&lt;0 이면 전). 기준일은 세지 않는다. skipped 에 건너뛴 공휴일 이름.</summary>
        public static DateTime AddWork(DateTime from, int n, List<string> skipped)
        {
            var d = from.Date; int step = n >= 0 ? 1 : -1, left = Math.Abs(n), guard = 0;
            while (left > 0 && guard++ < 5000)
            {
                d = d.AddDays(step);
                if (IsWeekend(d)) continue;
                var hn = NameOf(d);
                if (hn != null) { if (skipped != null) skipped.Add(d.Month + "/" + d.Day + " " + hn); continue; }
                left--;
            }
            return d;
        }

        /// <summary>쉬는 날이면 다음 근무일로</summary>
        public static DateTime NextWork(DateTime d)
        {
            int guard = 0;
            while (IsOff(d) && guard++ < 60) d = d.AddDays(1);
            return d;
        }
    }
}
