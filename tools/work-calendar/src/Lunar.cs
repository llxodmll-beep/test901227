// 음력 ↔ 양력 바꾸기와 「매년 음력 같은 날」 반복(3.24)
// 계산은 윈도우(.NET)에 들어 있는 한국 음력 달력(KoreanLunisolarCalendar)을 쓴다 — 공휴일 표(우주항공청 월력요항)의 설날 · 추석 · 부처님오신날과 맞는지 자체 시험에서 본다.
// 구글 캘린더에는 음력 반복이 없어서, 해마다 한 건씩 따로 넣고 설명 칸 끝에 「음력 반복: …」 한 줄을 남겨 한 묶음으로 알아본다.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;

namespace TaePlan
{
    static class Lunar
    {
        static readonly KoreanLunisolarCalendar Cal = new KoreanLunisolarCalendar();
        public const int Years = 10;                           // 한 번에 넣는 해 수
        public const string Mark = "음력 반복: 매년 ";

        public struct LDate { public int Year, Month, Day; public bool Leap; }

        public static bool InRange(DateTime d) { return d >= Cal.MinSupportedDateTime && d <= Cal.MaxSupportedDateTime.AddDays(-1); }

        /// <summary>양력 → 음력. 달력 밖이면 null</summary>
        public static LDate? Of(DateTime d)
        {
            d = d.Date;
            if (!InRange(d)) return null;
            int y = Cal.GetYear(d), idx = Cal.GetMonth(d), day = Cal.GetDayOfMonth(d);
            int L = Cal.GetLeapMonth(y, 1);                   // 윤달의 차례(0 = 윤달 없음). L 번째 달이 「윤 (L-1)월」
            return new LDate { Year = y, Month = L > 0 && idx >= L ? idx - 1 : idx, Day = day, Leap = L > 0 && idx == L };
        }

        /// <summary>음력 → 양력. 윤달이 없는 해면 평달, 30일이 없는 달이면 그 달 말일(29일)</summary>
        public static DateTime? ToSolar(int y, int m, int d, bool leap)
        {
            try
            {
                if (y < Cal.MinSupportedDateTime.Year || y >= Cal.MaxSupportedDateTime.Year || m < 1 || m > 12 || d < 1 || d > 30) return null;
                int L = Cal.GetLeapMonth(y, 1);
                int idx = leap && L == m + 1 ? m + 1 : (L > 0 && m >= L ? m + 1 : m);
                int dd = Math.Min(d, Cal.GetDaysInMonth(y, idx, 1));
                var r = Cal.ToDateTime(y, idx, dd, 0, 0, 0, 0, 1);
                return InRange(r) ? r : (DateTime?)null;
            }
            catch { return null; }
        }

        /// <summary>오늘 또는 그 뒤에 오는 가장 가까운 음력 m월 d일</summary>
        public static DateTime? Next(DateTime today, int m, int d, bool leap)
        {
            var t = Of(today); if (t == null) return null;
            for (int y = t.Value.Year - 1; y <= t.Value.Year + 2; y++)
            {
                var s = ToSolar(y, m, d, leap);
                if (s.HasValue && s.Value >= today.Date) return s;
            }
            return null;
        }

        public static string Label(LDate l) { return Label(l.Month, l.Day, l.Leap); }
        public static string Label(int m, int d, bool leap) { return "음력 " + (leap ? "윤" : "") + m + "월 " + d + "일"; }
        /// <summary>달력 칸에 쓰는 짧은 꼴: 음 8.15</summary>
        public static string Short(DateTime d) { var l = Of(d); return l == null ? "" : "음 " + (l.Value.Leap ? "윤" : "") + l.Value.Month + "." + l.Value.Day; }

        public static bool IsSeries(string desc) { return MarkerOf(desc) != null; }
        public static string MarkerOf(string desc)
        {
            if (string.IsNullOrEmpty(desc)) return null;
            return desc.Replace("\r", "").Split('\n').Select(x => x.Trim()).LastOrDefault(x => x.StartsWith(Mark));
        }

        /// <summary>해마다 한 건씩: 첫 건은 고른 날 그대로, 다음 해부터는 같은 음력 날(윤달이면 평달로)</summary>
        public static List<Ev> Series(Ev e, int years)
        {
            var list = new List<Ev>();
            var l = Of(e.Start.Date);
            if (l == null) return list;
            string marker = Mark + Label(l.Value);
            string desc = string.IsNullOrWhiteSpace(e.Desc) ? marker : e.Desc.TrimEnd() + "\n\n" + marker;
            for (int i = 0; i < years; i++)
            {
                DateTime? day = i == 0 ? e.Start.Date : ToSolar(l.Value.Year + i, l.Value.Month, l.Value.Day, false);
                if (day == null) break;
                var x = e.Clone(); x.Id = null;
                var shift = day.Value - e.Start.Date;
                x.Start = e.Start + shift; x.End = e.End + shift; x.Desc = desc;
                list.Add(x);
            }
            return list;
        }

        /// <summary>같은 묶음이 있을 수 있는 날들(지울 때 찾아볼 곳): 이 건 앞뒤로 Years 해</summary>
        public static List<DateTime> SeriesDays(Ev e)
        {
            var res = new List<DateTime>();
            var l = Of(e.Start.Date); if (l == null) return res;
            var m = System.Text.RegularExpressions.Regex.Match(MarkerOf(e.Desc) ?? "", @"음력 (윤)?(\d{1,2})월 (\d{1,2})일");
            int mo = m.Success ? int.Parse(m.Groups[2].Value) : l.Value.Month, da = m.Success ? int.Parse(m.Groups[3].Value) : l.Value.Day;
            for (int y = l.Value.Year - Years; y <= l.Value.Year + Years; y++)
                foreach (bool lp in new[] { false, true })
                {
                    var s = ToSolar(y, mo, da, lp);
                    if (s.HasValue && !res.Contains(s.Value)) res.Add(s.Value);
                }
            return res;
        }
    }
}
