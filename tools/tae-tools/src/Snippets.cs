// 문구 모음: 자주 쓰는 문장을 초성으로 찾아 Enter 한 번에 쓰던 곳(한글 · 카톡 · 메일)에 붙인다.
// 문구는 이 PC 의 %LOCALAPPDATA%\TaeTools\snippets.json 에만 저장한다(인터넷으로 보내지 않음).
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Linq;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.RegularExpressions;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Theme = QuickFind.Theme;

namespace TaeTools
{
    class Snip
    {
        public string Id, Cat, Title, Text;
        public int Uses;
        public long Last;      // 마지막으로 쓴 때(Ticks)
        public bool Pin;
    }

    class SnipStore
    {
        public static readonly string[] Cats = { "공문", "보고", "공지 · 안내", "메일", "인사 · 감사", "내 정보" };
        public List<Snip> Items = new List<Snip>();
        public Dictionary<string, string> Vars = new Dictionary<string, string>();   // {담당자} 등에 지난번 넣은 값
        readonly string file;
        public string LastError;

        public SnipStore(string file)
        {
            this.file = file;
            Load();
        }

        void Load()
        {
            try
            {
                if (File.Exists(file))
                {
                    var o = new JavaScriptSerializer { MaxJsonLength = 1 << 26 }.Deserialize<Dictionary<string, object>>(File.ReadAllText(file, Encoding.UTF8));
                    FromDict(o, false);
                    return;
                }
            }
            catch (Exception ex)
            {
                LastError = ex.Message;
                try { File.Copy(file, file + ".broken-" + DateTime.Now.ToString("yyyyMMddHHmmss"), true); } catch { }
            }
            Items = Defaults();
            Save();
        }

        /// <summary>파일 내용 → 문구. merge 면 같은 제목은 건너뛰고 새것만 더한다.</summary>
        public int FromDict(Dictionary<string, object> o, bool merge)
        {
            int added = 0;
            var list = o.ContainsKey("items") ? o["items"] as System.Collections.ArrayList : null;
            if (list == null) throw new InvalidDataException("문구 파일이 아닙니다.");
            if (!merge) Items.Clear();
            foreach (Dictionary<string, object> d in list)
            {
                var s = new Snip
                {
                    Id = Str(d, "id") ?? Guid.NewGuid().ToString("N"), Cat = Str(d, "cat") ?? "공문", Title = Str(d, "title") ?? "", Text = Str(d, "text") ?? "",
                    Uses = merge ? 0 : Int(d, "uses"), Last = merge ? 0 : Long(d, "last"), Pin = d.ContainsKey("pin") && d["pin"] is bool && (bool)d["pin"]
                };
                if (merge && Items.Any(x => x.Title == s.Title && x.Text == s.Text)) continue;
                if (merge && Items.Any(x => x.Id == s.Id)) s.Id = Guid.NewGuid().ToString("N");
                Items.Add(s); added++;
            }
            if (!merge && o.ContainsKey("vars") && o["vars"] is Dictionary<string, object>)
                foreach (var kv in (Dictionary<string, object>)o["vars"]) Vars[kv.Key] = Convert.ToString(kv.Value);
            return added;
        }

        static string Str(Dictionary<string, object> d, string k) { object v; return d.TryGetValue(k, out v) && v != null ? Convert.ToString(v) : null; }
        static int Int(Dictionary<string, object> d, string k) { object v; return d.TryGetValue(k, out v) && v != null ? Convert.ToInt32(v) : 0; }
        static long Long(Dictionary<string, object> d, string k) { object v; return d.TryGetValue(k, out v) && v != null ? Convert.ToInt64(v) : 0; }

        public string ToJson(bool withVars)
        {
            var o = new Dictionary<string, object>();
            o["kind"] = "tae-snippets"; o["ver"] = 1;
            o["items"] = Items.Select(s => new Dictionary<string, object> { { "id", s.Id }, { "cat", s.Cat }, { "title", s.Title }, { "text", s.Text }, { "uses", s.Uses }, { "last", s.Last }, { "pin", s.Pin } }).ToList();
            if (withVars) o["vars"] = Vars;
            return new JavaScriptSerializer { MaxJsonLength = 1 << 26 }.Serialize(o);
        }

        public void Save()
        {
            try
            {
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                string tmp = file + ".tmp";
                File.WriteAllText(tmp, ToJson(true), Encoding.UTF8);
                if (File.Exists(file)) File.Replace(tmp, file, null); else File.Move(tmp, file);
            }
            catch (Exception ex) { LastError = ex.Message; }
        }

        // ── 기본 문구 ────────────────────────────────────
        static Snip D(string cat, string title, string text) { return new Snip { Id = Guid.NewGuid().ToString("N"), Cat = cat, Title = title, Text = text }; }
        public static List<Snip> Defaults()
        {
            return new List<Snip> {
                D("공문", "붙임 끝맺음 (1건)", "붙임  {붙임 문서명} 1부.  끝."),
                D("공문", "붙임 끝맺음 (2건)", "붙임  1. {첫째 붙임} 1부.\r\n      2. {둘째 붙임} 1부.  끝."),
                D("공문", "관련 근거", "1. 관련: {관련 문서(기관-번호, 날짜)}"),
                D("공문", "협조 요청", "2. 위 호와 관련하여 {요청 내용}을(를) 아래와 같이 요청하오니 협조하여 주시기 바랍니다."),
                D("공문", "제출 · 회신 요청", "{제출 자료}을(를) {기한}까지 제출하여 주시기 바랍니다."),
                D("공문", "알림(통보)", "{알릴 내용}을(를) 아래와 같이 알려 드립니다."),
                D("공문", "붙임과 같이 제출", "{제출 자료}을(를) 붙임과 같이 제출합니다."),
                D("공문", "개요 틀 (가.~라.)", "  가. 일시: {일시}\r\n  나. 장소: {장소}\r\n  다. 대상: {대상}\r\n  라. 내용: {내용}"),
                D("공문", "개인정보 유의 문구", "※ 개인정보가 포함되어 있으니 업무 목적 외 사용을 금지하며, 사용 후 파기하여 주시기 바랍니다."),
                D("보고", "추진 개요", "□ 추진 개요\r\n ○ 기간: {기간}\r\n ○ 장소: {장소}\r\n ○ 대상: {대상}\r\n ○ 내용: {내용}"),
                D("보고", "회의 결과 틀", "□ 회의 개요\r\n ○ 일시: {오늘}\r\n ○ 장소: {장소}\r\n ○ 참석: {참석자}\r\n\r\n□ 주요 논의\r\n ○ \r\n\r\n□ 결정 사항\r\n ○ \r\n\r\n□ 후속 조치(담당 · 기한)\r\n ○ "),
                D("보고", "향후 계획", "□ 향후 계획\r\n ○ {일정}: {할 일} 예정"),
                D("보고", "협조 사항", "□ 협조 사항\r\n ○ {부서}: {협조 내용}"),
                D("보고", "건의 사항", "□ 건의 사항\r\n ○ {건의 내용}하고자 함"),
                D("보고", "안전관리 틀", "□ 안전관리\r\n ○ 교육 전: 안전교육 및 장비 점검\r\n ○ 교육 중: 안전요원 배치 및 비상 연락체계 유지\r\n ○ 교육 후: 장비 정리 및 이상 유무 확인"),
                D("공지 · 안내", "단톡방 공지", "[안내] {제목}\r\n\r\n■ 일시: {일시}\r\n■ 장소: {장소}\r\n■ 대상: {대상}\r\n■ 준비물: {준비물}\r\n\r\n문의: {이름} ({사무실 전화})"),
                D("공지 · 안내", "교육 안내 (교육생)", "안녕하세요. {과정명} 교육 안내드립니다.\r\n\r\n· 일시: {일시}\r\n· 장소: {장소}\r\n· 준비물: {준비물}\r\n· 유의사항: {유의사항}\r\n\r\n궁금하신 점은 {이름}({사무실 전화})에게 연락 주십시오. 감사합니다."),
                D("공지 · 안내", "자료 제출 부탁 (직원)", "{제출 자료}을(를) {기한}까지 제출 부탁드립니다. 양식은 첨부 파일을 참고해 주세요."),
                D("공지 · 안내", "회의 일정 공유", "{회의명} 일정 공유드립니다.\r\n· 일시: {일시}\r\n· 장소: {장소}\r\n· 안건: {안건}\r\n참석 부탁드립니다."),
                D("공지 · 안내", "일정 변경 안내", "안내드린 {일정명} 일정이 아래와 같이 바뀌었습니다.\r\n· 바뀌기 전: {바뀌기 전}\r\n· 바뀐 뒤: {바뀐 뒤}\r\n착오 없으시길 바랍니다."),
                D("메일", "메일 첫 인사", "안녕하십니까. {소속} {이름}입니다."),
                D("메일", "자료 보내기", "요청하신 {자료명}을(를) 첨부와 같이 보내 드립니다.\r\n확인 부탁드립니다."),
                D("메일", "회신 부탁 (정중)", "지난 {요청일}에 요청드린 {자료명} 관련하여 다시 연락드립니다. {기한}까지 회신 주시면 업무 진행에 큰 도움이 되겠습니다."),
                D("메일", "메일 끝인사", "바쁘신 가운데 검토해 주셔서 감사합니다.\r\n{소속} {이름} 드림\r\n(☎ {사무실 전화})"),
                D("인사 · 감사", "교관 · 강사 감사", "{행사명}에 함께해 주셔서 진심으로 감사드립니다. 덕분에 교육을 안전하고 알차게 마칠 수 있었습니다."),
                D("인사 · 감사", "협조 감사 (다른 부서)", "이번 {업무명} 추진에 적극 협조해 주셔서 감사합니다. 앞으로도 잘 부탁드립니다."),
                D("인사 · 감사", "수고 인사 (팀)", "오늘 {행사명} 준비부터 마무리까지 모두 고생 많으셨습니다. 덕분에 잘 마쳤습니다. 감사합니다!"),
                D("인사 · 감사", "전입 환영", "{상대 이름} 님, 전입을 진심으로 환영합니다. 함께 일하게 되어 기쁩니다."),
                D("인사 · 감사", "승진 축하", "{상대 이름} 님, 승진을 진심으로 축하드립니다. 앞으로의 활약도 응원하겠습니다."),
                D("내 정보", "내 연락처", "{소속} {이름}\r\n☎ {사무실 전화}"),
                D("내 정보", "오늘 날짜 (공문)", "{오늘}"),
                D("내 정보", "결재 부탁 메모", "검토 후 결재 부탁드립니다. ({오늘})"),
            };
        }

        // ── 찾기 ─────────────────────────────────────────
        /// <summary>낱말마다(띄어 쓴 것) 제목 · 분류 · 본문 어디든 들어 있으면. 초성(ㄱㅎ)도 된다. 제목에 맞으면 위로.</summary>
        public List<Snip> Find(string q, string cat)
        {
            var terms = (q ?? "").Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            var res = new List<Tuple<Snip, int>>();
            foreach (var s in Items)
            {
                if (cat != null && s.Cat != cat) continue;
                int score = 0; bool ok = true;
                foreach (var t in terms)
                {
                    bool jamo = t.Any(ch => ch >= 'ㄱ' && ch <= 'ㅎ');
                    int ti = QuickFind.Finder.IndexOfTerm(s.Title, t, jamo);
                    if (ti >= 0) { score += ti == 0 ? 0 : 1; continue; }
                    if (QuickFind.Finder.IndexOfTerm(s.Cat, t, jamo) >= 0) { score += 2; continue; }
                    if (QuickFind.Finder.IndexOfTerm(s.Text, t, jamo) >= 0) { score += 3; continue; }
                    ok = false; break;
                }
                if (ok) res.Add(Tuple.Create(s, score));
            }
            return res.OrderBy(x => x.Item1.Pin ? 0 : 1).ThenBy(x => terms.Length == 0 ? 0 : x.Item2)
                .ThenByDescending(x => x.Item1.Uses > 0 ? Math.Min(x.Item1.Uses, 20) * 1000 + (x.Item1.Last / TimeSpan.TicksPerDay) % 1000 : 0)
                .ThenBy(x => Array.IndexOf(Cats, x.Item1.Cat) < 0 ? 99 : Array.IndexOf(Cats, x.Item1.Cat))
                .Select(x => x.Item1).ToList();
        }

        // ── {칸} 채우기 ──────────────────────────────────
        static readonly string[] Wd = { "일", "월", "화", "수", "목", "금", "토" };
        public static readonly string[] Builtins = { "오늘", "날짜", "내일", "시각", "연도" };
        static readonly Regex reVar = new Regex(@"\{([^{}\r\n]{1,30})\}");

        public static string Builtin(string name, DateTime now)
        {
            switch (name)
            {
                case "오늘": return Deadline.Formal(now);
                case "날짜": return now.Year + ". " + now.Month + ". " + now.Day + ".";
                case "내일": return Deadline.Formal(now.AddDays(1));
                case "시각": return now.ToString("HH:mm");
                case "연도": return now.Year.ToString();
            }
            return null;
        }

        /// <summary>문구 안의 {칸} 중 물어봐야 할 것(자동 칸 제외, 나온 순서, 한 번씩)</summary>
        public static List<string> Fields(string text)
        {
            var list = new List<string>();
            foreach (Match m in reVar.Matches(text ?? ""))
            {
                string n = m.Groups[1].Value.Trim();
                if (n.Length == 0 || Builtins.Contains(n) || list.Contains(n)) continue;
                list.Add(n);
            }
            return list;
        }

        public static string Expand(string text, Dictionary<string, string> values, DateTime now)
        {
            return reVar.Replace(text ?? "", m =>
            {
                string n = m.Groups[1].Value.Trim();
                string b = Builtin(n, now);
                if (b != null) return b;
                string v;
                if (values != null && values.TryGetValue(n, out v)) return v;
                return m.Value;
            });
        }

        /// <summary>날짜 칸(기한 · 일시 · 날짜 …)에 「12/31」 「7근무일」 「+3」 처럼 쓰면 공문 날짜로 바꿔 준다</summary>
        public static bool IsDateField(string name) { return Regex.IsMatch(name, "기한|날짜|일자|요청일|마감|제출일|일시|기간"); }
        public static string DateHelp(string input, DateTime today, out string shown)
        {
            shown = null;
            if (string.IsNullOrWhiteSpace(input)) return input;
            string s = input.Trim();
            // 시각이 붙은 일시(12/15 14시, 12/15 14:00)
            string time = null;
            var tm = Regex.Match(s, @"\s+(\d{1,2})(?::(\d{2})|\s*시(?:\s*(\d{1,2})\s*분)?)\s*$");
            if (tm.Success)
            {
                int h = int.Parse(tm.Groups[1].Value), mi = tm.Groups[2].Success ? int.Parse(tm.Groups[2].Value) : tm.Groups[3].Success ? int.Parse(tm.Groups[3].Value) : 0;
                if (h <= 23 && mi <= 59) { time = " " + h.ToString("00") + ":" + mi.ToString("00"); s = s.Substring(0, tm.Index); }
            }
            DateTime? d = null;
            var only = Deadline.ParseDate(s, today);
            if (only != null && Regex.IsMatch(s, @"^\s*((\d{2,4}\s*[.\-/년]\s*)?\d{1,2}\s*[.\-/월]\s*\d{1,2}\s*일?\.?|오늘|내일|모레)\s*$")) d = only;
            else
            {
                var p = Deadline.Parse(s, today);
                if (p != null && p.Target == null && Regex.IsMatch(s, @"\d"))
                {
                    int n = p.Before ? -p.N : p.N;
                    if (p.Unit == "work" || p.Unit == "") d = Deadline.AddWork(p.Base, n).Date;
                    else if (p.Unit == "week") d = p.Base.AddDays(7 * n);
                    else if (p.Unit == "month") d = p.Base.AddMonths(n);
                    else d = Deadline.AddDays(p.Base, n, true).Date;
                }
            }
            if (d == null) return input;
            shown = Deadline.Formal(d.Value) + (time ?? "");
            return shown;
        }
    }

    // ── 붙여넣기(쓰던 창으로) ─────────────────────────────
    static class Paster
    {
        [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
        [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
        [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
        [DllImport("user32.dll")] static extern bool IsWindow(IntPtr h);
        [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
        [DllImport("user32.dll")] static extern bool IsIconic(IntPtr h);
        [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int cmd);
        [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);
        [DllImport("user32.dll")] static extern short GetAsyncKeyState(int vk);
        [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder sb, int n);

        static readonly uint myPid = (uint)Process.GetCurrentProcess().Id;
        static IntPtr lastOther;
        static Timer watch;

        /// <summary>다른 프로그램 창 중 마지막으로 쓰던 것을 0.25초마다 기억(로고 단추를 눌러도 붙일 곳을 잃지 않게)</summary>
        public static void Start()
        {
            if (watch != null) return;
            watch = new Timer { Interval = 250 };
            watch.Tick += (s, e) =>
            {
                var h = GetForegroundWindow();
                if (h == IntPtr.Zero) return;
                uint pid; GetWindowThreadProcessId(h, out pid);
                if (pid != myPid) lastOther = h;
            };
            watch.Start();
        }

        public static IntPtr Target { get { return lastOther != IntPtr.Zero && IsWindow(lastOther) && IsWindowVisible(lastOther) ? lastOther : IntPtr.Zero; } }
        public static string TargetTitle
        {
            get
            {
                var h = Target; if (h == IntPtr.Zero) return null;
                var sb = new StringBuilder(256); GetWindowText(h, sb, 256);
                string t = sb.ToString().Trim();
                return t.Length > 40 ? t.Substring(0, 40) + "…" : t;
            }
        }

        /// <summary>클립보드에 넣고 쓰던 창으로 돌아가 Ctrl+V. 예전 클립보드 글은 잠시 뒤 되돌린다.</summary>
        public static bool Paste(string text, Form from, Action<string> status)
        {
            IDataObject old = null;
            try { old = Clipboard.GetDataObject(); } catch { }
            string oldText = null; bool restorable = false;
            try { if (old != null && old.GetDataPresent(DataFormats.UnicodeText) && old.GetFormats().All(f => f.Contains("Text") || f == "Locale" || f == "OEMText" || f.StartsWith("System.String"))) { oldText = (string)old.GetData(DataFormats.UnicodeText); restorable = true; } } catch { }
            if (!SetClip(text)) { if (status != null) status("클립보드를 쓰지 못했습니다. 잠시 뒤 다시 해 보세요."); return false; }
            var h = Target;
            if (h == IntPtr.Zero) { if (status != null) status("붙일 창을 찾지 못해 복사만 했습니다. 붙일 곳에서 Ctrl+V 하세요."); return false; }
            from.Hide();
            if (IsIconic(h)) ShowWindow(h, 9);
            SetForegroundWindow(h);
            var t = new Timer { Interval = 120 };
            int step = 0;
            t.Tick += (s, e) =>
            {
                step++;
                if (step == 1)
                {
                    // 단축키를 누른 손이 아직 Ctrl · Alt · Shift 를 누르고 있으면 기다린다(Ctrl+Alt+V 가 되어 엉뚱한 기능이 뜨지 않게)
                    if ((GetAsyncKeyState(0x12) & 0x8000) != 0 || (GetAsyncKeyState(0x10) & 0x8000) != 0 || (GetAsyncKeyState(0x5B) & 0x8000) != 0) { step = 0; return; }
                    if (GetForegroundWindow() != h) SetForegroundWindow(h);
                    keybd_event(0x11, 0, 0, UIntPtr.Zero); keybd_event(0x56, 0, 0, UIntPtr.Zero);
                    keybd_event(0x56, 0, 2, UIntPtr.Zero); keybd_event(0x11, 0, 2, UIntPtr.Zero);
                    t.Interval = 1200;
                }
                else
                {
                    t.Stop(); t.Dispose();
                    if (restorable && oldText != null) SetClip(oldText);
                }
            };
            t.Start();
            return true;
        }

        public static bool SetClip(string text)
        {
            for (int i = 0; i < 6; i++)
            {
                try { Clipboard.SetDataObject(new DataObject(DataFormats.UnicodeText, text), true, 3, 60); return true; }
                catch { System.Threading.Thread.Sleep(60); }
            }
            return false;
        }

        public static string GetClipText()
        {
            try { return Clipboard.ContainsText() ? Clipboard.GetText() : null; } catch { return null; }
        }
    }
}
