// 일정 · 분류 · 구글 연결 · 한 줄 입력 읽기
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Net;
using System.Text;
using System.Text.RegularExpressions;
using System.Web.Script.Serialization;

namespace TaePlan
{
    class Ev
    {
        public string Id, Cal, CalName, CalColor, Title = "", Loc = "", Desc = "", Color = "";
        public bool AllDay, Series, Holiday, Editable = true;
        public DateTime Start, End;          // 하루 종일이면 End 는 다음 날 0시(끝 날 포함 안 함)
        public long Orig;                    // 구글이 아는 원래 시작 시각(반복 회차 찾기용)
        public string Key { get { return Id + "|" + Orig; } }
        public bool Done { get { return Title.StartsWith("✓ "); } }
        public string CleanTitle { get { return Done ? Title.Substring(2) : Title; } }

        public bool OnDay(DateTime d)
        {
            DateTime a = d.Date, b = a.AddDays(1);
            if (AllDay) return Start.Date <= a && End.Date > a;
            return Start < b && End > a || Start.Date == a;
        }

        public Ev Clone() { return (Ev)MemberwiseClone(); }

        static readonly DateTime Epoch = new DateTime(1970, 1, 1, 0, 0, 0, DateTimeKind.Utc);
        public static long ToMs(DateTime local) { return (long)(local.ToUniversalTime() - Epoch).TotalMilliseconds; }
        public static DateTime FromMs(long ms) { return Epoch.AddMilliseconds(ms).ToLocalTime(); }

        public static Ev From(Dictionary<string, object> o)
        {
            var e = new Ev();
            e.Id = S(o, "id"); e.Cal = S(o, "cal"); e.CalName = S(o, "calName"); e.CalColor = S(o, "calColor");
            e.Title = S(o, "title"); e.Loc = S(o, "loc"); e.Desc = S(o, "desc"); e.Color = S(o, "color");
            e.AllDay = B(o, "all"); e.Series = B(o, "series"); e.Holiday = B(o, "hol");
            e.Editable = !o.ContainsKey("edit") || B(o, "edit");
            e.Orig = L(o, "orig");
            if (e.AllDay)
            {
                e.Start = DateTime.ParseExact(S(o, "start"), "yyyy-MM-dd", CultureInfo.InvariantCulture);
                e.End = DateTime.ParseExact(S(o, "end"), "yyyy-MM-dd", CultureInfo.InvariantCulture);
            }
            else { e.Start = FromMs(L(o, "start")); e.End = FromMs(L(o, "end")); }
            return e;
        }

        public Dictionary<string, object> ToDict()
        {
            var o = new Dictionary<string, object>();
            if (Id != null) { o["id"] = Id; o["orig"] = Orig; }
            if (Cal != null) o["cal"] = Cal;
            o["title"] = Title; o["loc"] = Loc ?? ""; o["desc"] = Desc ?? ""; o["color"] = Color ?? "";
            o["all"] = AllDay;
            if (AllDay) { o["start"] = Start.ToString("yyyy-MM-dd"); o["end"] = End.ToString("yyyy-MM-dd"); }
            else { o["start"] = ToMs(Start); o["end"] = ToMs(End); }
            return o;
        }

        static string S(Dictionary<string, object> o, string k) { object v; return o.TryGetValue(k, out v) && v != null ? Convert.ToString(v, CultureInfo.InvariantCulture) : ""; }
        static bool B(Dictionary<string, object> o, string k) { object v; return o.TryGetValue(k, out v) && v is bool && (bool)v; }
        static long L(Dictionary<string, object> o, string k) { object v; return o.TryGetValue(k, out v) && v != null ? Convert.ToInt64(v, CultureInfo.InvariantCulture) : 0; }
    }

    /// <summary>분류 = 구글 일정 색. 휴대폰 · 네이버에서도 같은 색으로 보인다.</summary>
    static class Cat
    {
        public static readonly string[] Names = { "교육", "회의", "보고·마감", "출장", "개인", "기타" };
        public static readonly string[] GColor = { "7", "9", "11", "6", "2", "8" };
        public const int DEADLINE = 2, OTHER = 5;
        // 구글 일정 색 1~11 (화면용으로 조금 밝게)
        static readonly Dictionary<string, Color> G = new Dictionary<string, Color> {
            { "1", Theme.Hex("8E9BE0") }, { "2", Theme.Hex("3CC48A") }, { "3", Theme.Hex("A64FD0") }, { "4", Theme.Hex("EE8A80") },
            { "5", Theme.Hex("F6C34A") }, { "6", Theme.Hex("FF7A45") }, { "7", Theme.Hex("2FB4F0") }, { "8", Theme.Hex("8A94A6") },
            { "9", Theme.Hex("6C7EF0") }, { "10", Theme.Hex("2FA36B") }, { "11", Theme.Hex("F0504A") }
        };

        public static int Of(Ev e)
        {
            int i = Array.IndexOf(GColor, e.Color ?? "");
            if (i >= 0) return i;
            return Guess(e.Title);
        }

        public static int Guess(string t)
        {
            t = t ?? "";
            if (Regex.IsMatch(t, "마감|제출|보고(?!회)|결재|기한")) return 2;
            if (Regex.IsMatch(t, "회의|TF|협의|간담|면담|미팅|위원회")) return 1;
            if (Regex.IsMatch(t, "교육|훈련|강의|과정|실습|교안|수업|평가")) return 0;
            if (Regex.IsMatch(t, "출장|방문|견학|답사")) return 3;
            if (Regex.IsMatch(t, "휴가|병원|개인|생일|가족")) return 4;
            return 5;
        }

        public static Color ColorOf(Ev e)
        {
            Color c;
            if (e.Holiday) return Theme.Hex("FF6B6B");
            if (!string.IsNullOrEmpty(e.Color) && G.TryGetValue(e.Color, out c)) return c;
            if (!string.IsNullOrEmpty(e.CalColor) && e.CalColor.StartsWith("#") && e.CalColor.Length == 7) return Theme.Hex(e.CalColor.Substring(1));
            return G["8"];
        }

        public static Color ColorOfCat(int i) { return G[GColor[i]]; }

        public static bool IsDeadline(Ev e) { return !e.Holiday && Of(e) == DEADLINE; }
    }

    class GasException : Exception { public GasException(string m) : base(m) { } }

    /// <summary>구글 캘린더 연결 다리(Apps Script 웹 앱)와 이야기하기</summary>
    interface IBackend
    {
        bool Ready { get; }
        List<Ev> List(DateTime from, DateTime to);
        Ev Save(Ev e, string repeat);
        void Remove(Ev e, bool whole);
    }

    class Gas : IBackend
    {
        public string Url, Token;
        static readonly JavaScriptSerializer Json = new JavaScriptSerializer { MaxJsonLength = 64 * 1024 * 1024 };

        static Gas()
        {
            try { ServicePointManager.SecurityProtocol |= (SecurityProtocolType)3072; } catch { }   // TLS 1.2
        }

        public bool Ready { get { return !string.IsNullOrEmpty(Url) && !string.IsNullOrEmpty(Token); } }

        public object Call(string action, Dictionary<string, string> args, bool post = false, int timeoutMs = 45000)
        {
            if (!Ready) throw new GasException("구글 캘린더 연결이 아직 안 되어 있습니다.");
            var q = new StringBuilder();
            q.Append("action=").Append(Uri.EscapeDataString(action)).Append("&token=").Append(Uri.EscapeDataString(Token));
            if (args != null) foreach (var kv in args) q.Append('&').Append(kv.Key).Append('=').Append(Uri.EscapeDataString(kv.Value ?? ""));
            HttpWebRequest req;
            if (post)
            {
                req = (HttpWebRequest)WebRequest.Create(Url);
                req.Method = "POST";
                req.ContentType = "application/x-www-form-urlencoded; charset=utf-8";
            }
            else req = (HttpWebRequest)WebRequest.Create(Url + (Url.Contains("?") ? "&" : "?") + q);
            req.AllowAutoRedirect = true;
            req.Timeout = timeoutMs; req.ReadWriteTimeout = timeoutMs;
            req.UserAgent = "TaePlan/1.0";
            if (post)
            {
                var body = Encoding.UTF8.GetBytes(q.ToString());
                using (var s = req.GetRequestStream()) s.Write(body, 0, body.Length);
            }
            string text;
            try
            {
                using (var resp = (HttpWebResponse)req.GetResponse())
                using (var r = new StreamReader(resp.GetResponseStream(), Encoding.UTF8)) text = r.ReadToEnd();
            }
            catch (WebException ex)
            {
                if (ex.Response is HttpWebResponse && ((HttpWebResponse)ex.Response).StatusCode == HttpStatusCode.NotFound)
                    throw new GasException("연결 주소를 찾지 못했습니다. 웹 앱 주소를 다시 복사해 넣어 주세요.");
                throw new GasException("인터넷 연결을 확인해 주세요. (" + ex.Message + ")");
            }
            text = text.Trim();
            if (text.StartsWith("<"))
                throw new GasException("구글이 로그인 화면을 돌려줬습니다. 배포할 때 「액세스 권한이 있는 사용자」를 「모든 사용자」로 했는지 확인해 주세요.");
            var o = Json.DeserializeObject(text) as Dictionary<string, object>;
            if (o == null) throw new GasException("구글의 답을 읽지 못했습니다.");
            object ok; o.TryGetValue("ok", out ok);
            if (!(ok is bool) || !(bool)ok)
            {
                object err; o.TryGetValue("error", out err);
                string m = Convert.ToString(err);
                if (m == "token") throw new GasException("연결 암호가 맞지 않습니다. 구글에 붙여 넣은 코드와 이 PC 의 연결 정보가 같은지 확인해 주세요.");
                throw new GasException("구글 캘린더: " + m);
            }
            object data; o.TryGetValue("data", out data);
            return data;
        }

        /// <summary>달력에 보일 일정(메모 일정은 뺀다)</summary>
        public List<Ev> List(DateTime from, DateTime to) { return ListAll(from, to).Where(e => !MemoStore.IsMemo(e)).ToList(); }

        public List<Ev> ListAll(DateTime from, DateTime to)
        {
            var d = Call("list", new Dictionary<string, string> { { "from", from.ToString("yyyy-MM-dd") }, { "to", to.ToString("yyyy-MM-dd") } });
            var res = new List<Ev>();
            var arr = d as object[];
            if (arr != null) foreach (var x in arr) { var o = x as Dictionary<string, object>; if (o != null) try { res.Add(Ev.From(o)); } catch { } }
            return res;
        }

        public Ev Save(Ev e, string repeat)
        {
            var o = e.ToDict();
            if (!string.IsNullOrEmpty(repeat)) o["repeat"] = repeat;
            var d = Call("save", new Dictionary<string, string> { { "data", Json.Serialize(o) } }, true) as Dictionary<string, object>;
            return d != null && d.ContainsKey("title") ? Ev.From(d) : e;
        }

        public void Remove(Ev e, bool whole)
        {
            var o = e.ToDict();
            o["whole"] = whole;
            Call("remove", new Dictionary<string, string> { { "data", Json.Serialize(o) } }, true);
        }

        public static string Serialize(object o) { return Json.Serialize(o); }
        public static object Parse(string s) { return Json.DeserializeObject(s); }
    }

    /// <summary>한 줄 입력 읽기: "12/15 14시 드론 TF 회의 @3층" → 날짜 · 시간 · 제목 · 장소 · 분류</summary>
    static class Quick
    {
        public class Result { public Ev Ev; public bool HasDate, HasTime; public string Error; public string Repeat; public string Note; }

        static readonly string[] Wd = { "일", "월", "화", "수", "목", "금", "토" };
        public static string WdName(DateTime d) { return Wd[(int)d.DayOfWeek]; }

        public static Result Parse(string text, DateTime today, DateTime defaultDay)
        {
            var r = new Result();
            string s = " " + (text ?? "").Trim() + " ";
            DateTime? date = null;
            int? h1 = null, m1 = null, h2 = null, m2 = null;
            string loc = "";
            int cat = -1;
            Match m;

            // 장소 @...
            m = Regex.Match(s, @"\s@(\S+)");
            if (m.Success) { loc = m.Groups[1].Value; s = s.Remove(m.Index, m.Length).Insert(m.Index, " "); }
            // 분류 #...
            m = Regex.Match(s, @"\s#(\S+)");
            if (m.Success)
            {
                string c = m.Groups[1].Value;
                for (int i = 0; i < Cat.Names.Length; i++) if (Cat.Names[i].StartsWith(c) || (c == "보고" || c == "마감") && i == Cat.DEADLINE) cat = i;
                s = s.Remove(m.Index, m.Length).Insert(m.Index, " ");
            }

            Func<Match, string> cut = mm => { s = s.Remove(mm.Index, mm.Length).Insert(mm.Index, " "); return mm.Value; };

            // 날짜 뒤에 붙은 「부터 · 에서 · 까지 · 기준」은 떼고 읽는다: 12/18부터 · 오늘부터 · 12/31까지
            s = Regex.Replace(s, @"(?<=\d|\.|\)|오늘|내일|모레)(부터|에서|기준으로|기준|까지)(?=\s)", " ");
            s = Regex.Replace(s, @"(?<=(?:\d|\.|\)|오늘|내일|모레)\s+)(기준으로|기준|부터)(?=\s)", " ");

            // 음력: 음력 8월 15일 · 음력 8/15 · 음력 윤4월 3일 (+ 매년 · 해마다 = 해마다 음력 같은 날)
            if ((m = Regex.Match(s, @"(?<=\s)음력\s*(윤\s*)?(\d{1,2})\s*(?:월\s*(\d{1,2})\s*일|[./]\s*(\d{1,2})\.?)(?=\s)")).Success)
            {
                int lm = int.Parse(m.Groups[2].Value), ld = int.Parse(m.Groups[3].Success ? m.Groups[3].Value : m.Groups[4].Value);
                bool leap = m.Groups[1].Success;
                cut(m);
                date = Lunar.Next(today, lm, ld, leap);
                if (date == null) r.Error = "음력 날짜를 양력으로 바꾸지 못했습니다";
                else r.Note = Lunar.Label(lm, ld, leap) + (leap && Lunar.Of(date.Value).Value.Leap == false ? "(올해는 윤달 없어 평달)" : "");
                var yr = Regex.Match(s, @"(?<=\s)(매년|해마다)(?=\s)");
                if (yr.Success) { r.Repeat = "lunar"; cut(yr); }
            }
            else if (Regex.IsMatch(s, @"(?<=\s)(매년|해마다)(?=\s)"))
            { r.Error = "매년 반복은 음력만 됩니다(예: 매년 음력 8월 15일)"; }

            // 반복: 매주 (월) · 매월/매달
            int repWd = -1;
            if (Regex.IsMatch(s, @"(?<=\s)(매일|날마다|격주|평일마다)(?=\s)"))
            { r.Error = "반복은 매주 · 매월 · 매년 음력만 됩니다"; }
            if ((m = Regex.Match(s, @"(?<=\s)매주\s*(?:([일월화수목금토])(?:요일)?(?=\s|\d|오전|오후|아침|저녁))?")).Success)
            { r.Repeat = "weekly"; if (m.Groups[1].Success) repWd = Array.IndexOf(Wd, m.Groups[1].Value); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(매월|매달)(?=\s)")).Success)
            { r.Repeat = "monthly"; cut(m); }

            // 상대 날짜: 5근무일 뒤 · 3일 뒤 · 2주 뒤 · 1개월 뒤 (앞에 날짜가 있으면 그날 기준, 없으면 오늘)
            int relN = 0; string relU = null;
            if ((m = Regex.Match(s, @"(?<=\s)(?:근무일\s*)?(\d{1,3})\s*(?:근무일|영업일)(?:\s*(뒤|후|안|이내|째|만에|전))?(?=\s|에)")).Success
                || (m = Regex.Match(s, @"(?<=\s)근무일\s*(\d{1,3})\s*일(?:\s*(뒤|후|안|이내|째|전))?(?=\s|에)")).Success)
            { relN = int.Parse(m.Groups[1].Value) * (m.Groups[2].Value == "전" ? -1 : 1); relU = "work"; cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,3})\s*일\s*(뒤|후|전)(?=\s|에)")).Success)
            { relN = int.Parse(m.Groups[1].Value) * (m.Groups[2].Value == "전" ? -1 : 1); relU = "day"; cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,2})\s*주\s*(뒤|후|전)(?=\s|에)")).Success)
            { relN = int.Parse(m.Groups[1].Value) * 7 * (m.Groups[2].Value == "전" ? -1 : 1); relU = "day"; cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,2})\s*(?:개월|달)\s*(뒤|후|전)(?=\s|에)")).Success)
            { relN = int.Parse(m.Groups[1].Value) * (m.Groups[2].Value == "전" ? -1 : 1); relU = "month"; cut(m); }

            // 날짜
            if ((m = Regex.Match(s, @"(?<=\s)(\d{4})[./-](\d{1,2})[./-](\d{1,2})\.?(?=\s|\()")).Success)
            { date = SafeDate(int.Parse(m.Groups[1].Value), int.Parse(m.Groups[2].Value), int.Parse(m.Groups[3].Value)); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,2})\s*[./]\s*(\d{1,2})\.?(?=\s|\()")).Success)
            { date = Near(today, int.Parse(m.Groups[1].Value), int.Parse(m.Groups[2].Value)); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,2})\s*월\s*(\d{1,2})\s*일")).Success)
            { date = Near(today, int.Parse(m.Groups[1].Value), int.Parse(m.Groups[2].Value)); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(오늘|내일|모레|글피)(?=\s)")).Success)
            { date = today.AddDays(Array.IndexOf(new[] { "오늘", "내일", "모레", "글피" }, m.Groups[1].Value)); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(이번\s*주|다음\s*주|담주|다다음\s*주)\s*([일월화수목금토])(요일)?(?=\s)")).Success)
            {
                int add = m.Groups[1].Value.StartsWith("다다음") ? 2 : m.Groups[1].Value.StartsWith("이번") ? 0 : 1;
                int wd = Array.IndexOf(Wd, m.Groups[2].Value);
                // 주는 월요일 시작으로 본다
                int dow = ((int)today.DayOfWeek + 6) % 7;
                DateTime monday = today.AddDays(-dow);
                date = monday.AddDays(7 * add + (wd + 6) % 7);
                cut(m);
            }
            else if ((m = Regex.Match(s, @"(?<=\s)([일월화수목금토])요일(?=\s)")).Success)
            {
                int wd = Array.IndexOf(Wd, m.Groups[1].Value);
                int diff = (wd - (int)today.DayOfWeek + 7) % 7;
                date = today.AddDays(diff);
                cut(m);
            }
            else if ((m = Regex.Match(s, @"(?<=\s)(?:(이달|이번\s*달|다음\s*달|담달)\s*(?:말일|말)|말일|월말)(?=\s)")).Success)
            {
                var b = m.Groups[1].Success && !m.Groups[1].Value.StartsWith("이") ? today.AddMonths(1) : today;
                date = new DateTime(b.Year, b.Month, DateTime.DaysInMonth(b.Year, b.Month)); cut(m);
            }
            else if ((m = Regex.Match(s, @"(?<=\s)(다음\s*달|담달)\s*(\d{1,2})\s*일(?=\s)")).Success)
            { var b = today.AddMonths(1); date = SafeDate(b.Year, b.Month, int.Parse(m.Groups[2].Value)); cut(m); }
            else if ((m = Regex.Match(s, @"(?<=\s)(\d{1,2})\s*일(?=\s)")).Success)
            {
                int dd = int.Parse(m.Groups[1].Value);
                var cand = SafeDate(today.Year, today.Month, dd);
                if (cand.HasValue && cand.Value < today) cand = SafeDate(today.AddMonths(1).Year, today.AddMonths(1).Month, dd);
                date = cand; cut(m);
            }

            s = Regex.Replace(s, @"\(\s*[일월화수목금토]\s*\)", " ");

            // 매주 월 → 오늘부터 가장 가까운 월요일
            if (repWd >= 0 && !date.HasValue) date = today.AddDays((repWd - (int)today.DayOfWeek + 7) % 7);
            // 상대 날짜 적용
            if (relU != null)
            {
                var b0 = (date ?? today).Date;
                var skipped = new List<string>();
                if (relU == "work") { date = Holidays.AddWork(b0, relN, skipped); r.Note = Math.Abs(relN) + "근무일" + (skipped.Count > 0 ? ", " + string.Join("·", skipped.Take(2)) + (skipped.Count > 2 ? " 외" : "") + " 뺌" : ""); }
                else if (relU == "day") { date = b0.AddDays(relN); }
                else { date = b0.AddMonths(relN); }
            }
            if (date.HasValue && relU != "work" && Holidays.IsOff(date.Value) && r.Repeat == null)
            {
                string hn = Holidays.NameOf(date.Value);
                r.Note = (r.Note == null ? "" : r.Note + " · ") + "쉬는 날(" + (hn ?? WdName(date.Value) + "요일") + ")";
            }     // 날짜 뒤 (월) 같은 요일 표시는 버림

            // 시간: 오전/오후, 14시, 14:30, 2시반, 14~16시, 14시-16시
            string T = @"(?:(오전|오후|아침|저녁|밤)\s*)?(\d{1,2})(?:\s*[:시]\s*(\d{1,2}|반)?\s*분?)";
            m = Regex.Match(s, @"(?<=\s)" + T + @"\s*(?:~|-|부터)\s*" + T + @"(?:까지)?");
            if (!m.Success) m = Regex.Match(s, @"(?<=\s)(?:(오전|오후|아침|저녁|밤)\s*)?(\d{1,2})\s*(?:~|-)\s*()()(\d{1,2})\s*시()");
            if (m.Success && m.Groups.Count >= 7)
            {
                Hm(m.Groups[1].Value, m.Groups[2].Value, m.Groups[3].Value, out h1, out m1);
                string ap2 = m.Groups[4].Value == "" ? m.Groups[1].Value : m.Groups[4].Value;
                Hm(ap2, m.Groups[5].Value, m.Groups[6].Value, out h2, out m2);
                if (h1.HasValue && h2.HasValue && h2 < h1 && h2 + 12 <= 23 && m.Groups[4].Value == "") h2 += 12;   // 1시~3시 → 13~15 처럼
                cut(m);
            }
            else if ((m = Regex.Match(s, @"(?<=\s)" + T + @"(?=\s|에)")).Success)
            {
                Hm(m.Groups[1].Value, m.Groups[2].Value, m.Groups[3].Value, out h1, out m1);
                cut(m);
            }

            string title = Regex.Replace(s, @"\s+", " ").Trim();
            title = Regex.Replace(title, @"^(에|에서)\s+", "");
            if (title == "") { r.Error = "제목을 써 주세요"; title = ""; }

            var e = new Ev { Title = title, Loc = loc };
            DateTime d0 = (date ?? defaultDay).Date;
            if (h1.HasValue && h1.Value <= 23)
            {
                e.Start = d0.AddHours(h1.Value).AddMinutes(m1 ?? 0);
                e.End = h2.HasValue && h2.Value <= 24 ? d0.AddHours(h2.Value).AddMinutes(m2 ?? 0) : e.Start.AddHours(1);
                if (e.End <= e.Start) e.End = e.Start.AddHours(1);
                r.HasTime = true;
            }
            else { e.AllDay = true; e.Start = d0; e.End = d0.AddDays(1); }
            int ci = cat >= 0 ? cat : Cat.Guess(title);
            e.Color = Cat.GColor[ci];
            r.Ev = e; r.HasDate = date.HasValue;
            return r;
        }

        static void Hm(string ap, string h, string mi, out int? hh, out int? mm)
        {
            hh = null; mm = null;
            int H; if (!int.TryParse(h, out H)) return;
            int M = 0;
            if (mi == "반") M = 30; else if (mi != "") int.TryParse(mi, out M);
            if (ap == "오후" || ap == "저녁" || ap == "밤") { if (H < 12) H += 12; }
            else if (ap == "오전" || ap == "아침") { if (H == 12) H = 0; }
            else if (H >= 1 && H <= 7) H += 12;            // "2시" 처럼 오전/오후 없이 1~7시면 오후로 본다(업무 시간)
            if (H > 24 || M > 59) return;
            hh = H; mm = M;
        }

        static DateTime? SafeDate(int y, int mo, int d)
        {
            try { return new DateTime(y, mo, d); } catch { return null; }
        }

        /// <summary>월 · 일만 있으면 가까운 앞날(지난 달이면 내년)</summary>
        static DateTime? Near(DateTime today, int mo, int d)
        {
            var c = SafeDate(today.Year, mo, d);
            if (c.HasValue && c.Value < today.AddMonths(-2)) c = SafeDate(today.Year + 1, mo, d);
            return c;
        }

        public static string Describe(Ev e)
        {
            string d = e.Start.ToString("M월 d일") + "(" + WdName(e.Start) + ")";
            if (e.AllDay)
            {
                if ((e.End - e.Start).TotalDays > 1) d += " ~ " + e.End.AddDays(-1).ToString("M월 d일") + "(" + WdName(e.End.AddDays(-1)) + ")";
                d += " 하루 종일";
            }
            else d += " " + e.Start.ToString("HH:mm") + "–" + e.End.ToString("HH:mm");
            return d;
        }
    }
}
