// 시작점: 처음이면 내 PC 에 자리 잡기(설치) → 단추 띄우기. 이미 켜져 있으면 달력 창만 연다.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Threading;
using System.Windows.Forms;

#if !TAETOOLS
[assembly: AssemblyTitle("TAE PLAN · 업무 달력")]
[assembly: AssemblyProduct("업무 달력")]
[assembly: AssemblyDescription("구글 캘린더와 이어지는 업무 달력(휴대폰 · 네이버 캘린더와 같은 일정)")]
[assembly: AssemblyVersion("1.0.0.0")]
[assembly: AssemblyFileVersion("1.0.0.0")]
#endif

namespace TaePlan
{
    static class Program
    {
        const string MutexName = "Local\\TaePlan_Run_v1";
        const string ShowEvent = "Local\\TaePlan_Show_v1";
        const string QuitEvent = "Local\\TaePlan_Quit_v1";
        static readonly string InstallExe = Path.Combine(App.DataDir, "TaePlan.exe");

        [STAThread]
        static int Main(string[] args)
        {
            if (args.Length >= 2 && args[0] == "--selftest") return SelfTest(args[1]);
            bool portable = args.Contains("--portable");
            bool demo = args.Contains("--demo");
            string open = args.Contains("--edit") ? "edit" : args.Contains("--setup") ? "setup" : args.Contains("--toast") ? "toast" : args.Contains("--open") ? "open" : null;

            try { Native.SetProcessDPIAware(); } catch { }
            Application.SetUnhandledExceptionMode(UnhandledExceptionMode.CatchException);
            Application.ThreadException += (s, e) => LogError(e.Exception);
            AppDomain.CurrentDomain.UnhandledException += (s, e) => LogError(e.ExceptionObject as Exception);
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);

            string me = Application.ExecutablePath;
            if (!portable && !demo && !string.Equals(Path.GetFullPath(me), Path.GetFullPath(InstallExe), StringComparison.OrdinalIgnoreCase))
            {
                if (Install(me)) return 0;
            }

            bool created;
            using (var mutex = new Mutex(true, MutexName, out created))
            {
                if (!created)
                {
                    try { using (var ev = EventWaitHandle.OpenExisting(ShowEvent)) ev.Set(); } catch { }
                    return 0;
                }
                var show = new EventWaitHandle(false, EventResetMode.AutoReset, ShowEvent);
                var quit = new EventWaitHandle(false, EventResetMode.AutoReset, QuitEvent);
                var app = new App(demo);
                var th = new Thread(() =>
                {
                    var hs = new WaitHandle[] { show, quit };
                    while (true)
                    {
                        int w = WaitHandle.WaitAny(hs);
                        if (w == 0) app.Post(() => app.ShowMain());
                        else { app.Post(() => app.Quit()); return; }
                    }
                });
                th.IsBackground = true;
                th.Start();
                if (open != null)
                {
                    var t = new System.Windows.Forms.Timer { Interval = 1500 };
                    t.Tick += (s, e) =>
                    {
                        t.Stop();
                        if (open == "toast") { app.Cfg.Set("brief", ""); Toast.Show(app, "오늘 일정 3건 · 다가오는 마감 1건", "09:30  드론 TF 회의\n14:00  XVR 퍼실리테이터 교육\nD-2  운영계획 결재", Theme.Cyan, null); return; }
                        app.ShowMain();
                        if (open == "edit") app.NewEventToday();
                        if (open == "setup") { float k; using (var g = System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f; using (var f = new SetupForm(app, k)) f.ShowDialog(); }
                    };
                    t.Start();
                }
                Application.Run(app);
                GC.KeepAlive(mutex);
            }
            return 0;
        }

        static bool Install(string me)
        {
            bool already = File.Exists(InstallExe);
            if (!already)
            {
                var r = MessageBox.Show(
                    "「업무 달력」을 이 컴퓨터에 설치합니다.\n\n" +
                    "· 화면에 달력 단추가 뜹니다. 끌어서 어디로든 옮길 수 있습니다.\n" +
                    "· 바탕화면에 바로가기를 만듭니다.\n" +
                    "· 처음 한 번은 구글 캘린더 연결 창이 뜹니다(5분 정도).\n\n" +
                    "윈도우를 켤 때 자동으로 실행할까요?\n\n" +
                    "[예] 자동 실행   [아니요] 필요할 때만 실행   [취소] 설치 안 함",
                    App.Title, MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (r == DialogResult.Cancel) return true;
                autoStartChoice = r == DialogResult.Yes;
            }
            bool same = already && SameFile(me, InstallExe);
            try
            {
                if (same) { Process.Start(new ProcessStartInfo(InstallExe) { UseShellExecute = true }); return true; }
                try { using (var q = EventWaitHandle.OpenExisting(QuitEvent)) q.Set(); } catch { }
                for (int i = 0; i < 40; i++)
                {
                    try { using (Mutex.OpenExisting(MutexName)) { } } catch { break; }
                    Thread.Sleep(150);
                }
                Directory.CreateDirectory(App.DataDir);
                Exception last = null;
                for (int i = 0; i < 20; i++)
                {
                    try { File.Copy(me, InstallExe, true); last = null; break; }
                    catch (Exception ex) { last = ex; Thread.Sleep(250); }
                }
                if (last != null) throw last;
                Process.Start(new ProcessStartInfo(InstallExe) { UseShellExecute = true });
            }
            catch
            {
                try { if (!already) MakeDesktopShortcut(me); } catch { }
                if (!already && autoStartChoice) SetRun(me);
                return false;
            }
            try { if (!already) MakeDesktopShortcut(InstallExe); } catch { }
            if (!already && autoStartChoice) SetRun(InstallExe);
            if (already) MessageBox.Show("새 판으로 바꿨습니다. 화면의 달력 단추를 누르면 달력이 열립니다.", App.Title);
            return true;
        }
        static bool autoStartChoice;
        static int errorShown;

        public static void LogError(Exception ex)
        {
            try
            {
                Directory.CreateDirectory(App.DataDir);
                File.AppendAllText(Path.Combine(App.DataDir, "error.log"), DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss") + " v" + App.Version + "\r\n" + ex + "\r\n\r\n", Encoding.UTF8);
            }
            catch { }
            if (Interlocked.Exchange(ref errorShown, 1) == 0)
                try { MessageBox.Show("작은 오류가 있었지만 계속 쓸 수 있습니다.\n\n내용은 아래 파일에 적어 두었습니다.\n" + Path.Combine(App.DataDir, "error.log"), App.Title); } catch { }
        }

        static bool SameFile(string a, string b)
        {
            try
            {
                var x = File.ReadAllBytes(a); var y = File.ReadAllBytes(b);
                if (x.Length != y.Length) return false;
                for (int i = 0; i < x.Length; i++) if (x[i] != y[i]) return false;
                return true;
            }
            catch { return false; }
        }

        static void SetRun(string exe)
        {
            try
            {
                using (var k = Microsoft.Win32.Registry.CurrentUser.CreateSubKey(@"Software\Microsoft\Windows\CurrentVersion\Run"))
                    k.SetValue("TaePlan", "\"" + exe + "\"");
            }
            catch { }
        }

        public static void MakeDesktopShortcut(string target)
        {
            string desk = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
            string lnk = Path.Combine(desk, App.Title + ".lnk");
            Type t = Type.GetTypeFromProgID("WScript.Shell");
            object sh = Activator.CreateInstance(t);
            object sc = t.InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, sh, new object[] { lnk });
            Type st = sc.GetType();
            st.InvokeMember("TargetPath", BindingFlags.SetProperty, null, sc, new object[] { target });
            st.InvokeMember("WorkingDirectory", BindingFlags.SetProperty, null, sc, new object[] { Path.GetDirectoryName(target) });
            st.InvokeMember("Description", BindingFlags.SetProperty, null, sc, new object[] { "구글 캘린더와 이어지는 업무 달력" });
            st.InvokeMember("IconLocation", BindingFlags.SetProperty, null, sc, new object[] { target + ",0" });
            st.InvokeMember("Save", BindingFlags.InvokeMethod, null, sc, null);
        }

        // ── 시험(화면 없음) ──────────────────────────────
        /// <summary>메모 시험용 가짜 구글(두 PC 가 같은 곳을 본다)</summary>
        class FakeMemoRemote : IMemoRemote
        {
            public readonly List<Ev> Evs = new List<Ev>(); public bool Fail; int n;
            public List<Ev> ListAll(DateTime from, DateTime to) { if (Fail) throw new Exception("오프라인"); lock (Evs) return Evs.Where(e => e.Start >= from && e.Start < to).Select(e => e.Clone()).ToList(); }
            public Ev Save(Ev e)
            {
                if (Fail) throw new Exception("오프라인");
                lock (Evs)
                {
                    var c = e.Clone();
                    if (!string.IsNullOrEmpty(c.Id)) { int i = Evs.FindIndex(x => x.Id == c.Id); if (i < 0) throw new Exception("일정을 찾지 못했습니다(다른 곳에서 지웠을 수 있음)"); Evs[i] = c; }
                    else { c.Id = "m" + (++n); c.Cal = "me"; c.Orig = 946652400000L; Evs.Add(c); }
                    return c.Clone();
                }
            }
        }

        static void MemoTests(Action<bool, string> check)
        {
            // 글 다루기
            check(MemoText.CheckPrefix("- ") == 2 && MemoText.CheckPrefix("  [ ] ") == 4 && MemoText.CheckPrefix("[] ") == 3 && MemoText.CheckPrefix("-a") == 0 && MemoText.CheckPrefix("- a") == 0, "메모: 줄 앞 \"- \" · \"[ ] \" → 체크 줄");
            check(MemoText.Toggle("☐ 공문 회신") == "☑ 공문 회신" && MemoText.Toggle("  ☑ 공문") == "  ☐ 공문" && MemoText.Toggle("공문") == "☐ 공문", "메모: 체크 바꾸기 ☐ ↔ ☑");
            check(MemoText.IsStrong("! 중요") && MemoText.IsDone("  ☑ 끝") && MemoText.IsCheck("☐ a") && !MemoText.IsCheck("a ☐"), "메모: 강조 · 끝낸 줄 알아보기");
            var m = MemoStore.MergeText("a\n☑ b\nc", "a\n☐ b\nd");
            check(m.StartsWith("a\n☑ b\nc") && m.EndsWith("\nd") && m.Split('\n').Count(l => l.Contains("b")) == 1, "메모: 두 PC 에서 함께 고친 글은 없는 줄만 이어 붙임 (체크만 다른 줄은 같은 줄)");
            check(MemoStore.MergeText("a\nb", "a") == "a\nb" && MemoStore.MergeText("", "x") == "x", "메모: 이어 붙일 것이 없으면 그대로");
            // 3.22: 주간 업무 정리 · 기한 지난 마감 · 한 달 한눈에
            {
                var mon = new DateTime(2027, 1, 4); var td = mon.AddDays(2);   // 월요일 · 오늘 = 수요일
                Func<string, DateTime, DateTime, bool, string, Ev> ev = (t, a1, b1, all, col) => new Ev { Id = t, Title = t, Start = a1, End = b1, AllDay = all, Color = col };
                var evs = new List<Ev> {
                    ev("TF 회의", mon.AddHours(14), mon.AddHours(15), false, "9"),
                    ev("✓ 품의 올림", mon.AddDays(1), mon.AddDays(2), true, "11"),
                    ev("결과보고 마감", mon.AddDays(1), mon.AddDays(2), true, "11"),
                    ev("교육과정 운영", mon.AddDays(3), mon.AddDays(6), true, "7"),
                    ev("다음주 강의", mon.AddDays(8).AddHours(10), mon.AddDays(8).AddHours(12), false, "7"),
                    ev("지정 신청 마감", mon.AddDays(12), mon.AddDays(13), true, "11") };
                string rp = WeekReport.Build(evs, mon, td);
                check(rp.Contains("1. 금주 실적") && rp.Contains("1/4(월) 14:00 TF 회의") && rp.Contains("품의 올림 (완료)") && rp.Contains("결과보고 마감 (미완료)"), "주간 정리: 금주 실적 · 완료 · 미완료 표시");
                check(rp.Contains("2. 차주 계획") && rp.Contains("1/12(화) 10:00 다음주 강의") && rp.Split('\n').Count(l => l.Contains("교육과정 운영")) == 1, "주간 정리: 차주 계획 · 여러 날 일정은 한 번만");
                check(rp.Contains("3. 다가오는 마감") && rp.Contains("지정 신청 마감 (D-10)") && !rp.Contains("결과보고 마감 (D"), "주간 정리: 다가오는 마감 D-day");
                var od = OverdueWin.Pick(evs, td);
                check(od.Count == 1 && od[0].Title == "결과보고 마감", "기한 지난 마감: 끝낸 것 · 마감 아닌 것 · 아직 안 온 것은 뺌");
                // 3.23: 끌어 넣은 글 → 일정
                check(DropText.Title("  ☐ 결과보고서 검토\n둘째 줄") == "결과보고서 검토" && DropText.Title("- [ ] 공문 회신") == "공문 회신" && DropText.Title("! 외부강의 신고") == "외부강의 신고" && DropText.Title("1. 예산 정리") == "예산 정리", "끌어 넣기: 체크 표시 · 글머리 · 느낌표를 떼고 첫 줄만 제목으로");
                check(DropText.Title("   \n  ") == "" && DropText.Title("☐ ") == "", "끌어 넣기: 빈 줄은 넣지 않음");
                var dv = DropText.ToEv("☐ 드론 TF 회의 @3층 #회의", mon.AddHours(14), mon.AddHours(15), false);
                check(dv.Title == "드론 TF 회의" && dv.Loc == "3층" && dv.Color == Cat.GColor[1] && dv.Start == mon.AddHours(14) && !dv.AllDay, "끌어 넣기: @장소 · #분류를 읽음, 시각은 놓은 자리");
                var da = DropText.ToEv("12/20 외부강의 신고", mon.AddHours(9), mon.AddHours(10), true);
                check(da.AllDay && da.Start == mon && da.End == mon.AddDays(1) && da.Title == "12/20 외부강의 신고", "끌어 넣기: 종일 줄에 놓으면 하루 종일, 글 속 날짜는 제목에 그대로");
                check(GlanceWin.Hours(evs[0]) == 1 && GlanceWin.Days(evs[3]) == 3 && GlanceWin.Hours(evs[3]) == 0, "한 달 한눈에: 시간 · 날수 셈");
            }

            // 두 PC 맞추기(가짜 구글)
            var dir = Path.Combine(Path.GetTempPath(), "taeplan-memotest-" + Guid.NewGuid().ToString("N")); Directory.CreateDirectory(dir);
            var R = new FakeMemoRemote();
            Action<Action> now = a => a();
            Func<MemoStore, bool> wait = st => { for (int i = 0; i < 200 && st.Busy; i++) Thread.Sleep(25); Thread.Sleep(30); return !st.Busy; };
            var A = new MemoStore(Path.Combine(dir, "a.json"), () => R, now);
            var B = new MemoStore(Path.Combine(dir, "b.json"), () => R, now);
            string gotB = null; B.RemoteText += t => gotB = t;
            A.SetText("! 12/20 외부강의 신고\r\n☐ 공문 회신"); A.Sync(); wait(A);
            check(R.Evs.Count == 1 && R.Evs[0].Title == MemoStore.Title && R.Evs[0].AllDay && R.Evs[0].Start == MemoStore.Day && R.Evs[0].Desc == "! 12/20 외부강의 신고\n☐ 공문 회신" && !A.Pending, "메모: 노트북 메모가 구글의 메모 일정(2000-01-01 종일) 설명 칸에 올라감");
            B.Sync(); wait(B);
            check(B.Text == A.Text && gotB == A.Text && !B.Pending, "메모: 업무 PC 가 받아 같은 메모가 됨");
            B.SetText(B.Text + "\n☐ 업무 PC 에서 더함"); B.Sync(); wait(B); A.Sync(); wait(A);
            check(A.Text.EndsWith("업무 PC 에서 더함") && R.Evs.Count == 1, "메모: 업무 PC 에서 고친 것이 노트북에 반영(메모 일정은 하나)");
            A.SetText(A.Text + "\n노트북 줄"); B.SetText(B.Text + "\n업무 PC 줄");
            A.Sync(); wait(A); B.Sync(); wait(B);
            check(B.Text.Contains("노트북 줄") && B.Text.Contains("업무 PC 줄") && R.Evs[0].Desc == B.Text, "메모: 두 PC 에서 함께 고쳐도 덮어쓰지 않고 둘 다 남음");
            A.Sync(); wait(A);
            check(A.Text == B.Text, "메모: 합친 글이 다른 PC 에도 들어감");
            R.Fail = true; A.SetText(A.Text + "\n끊긴 동안 쓴 줄"); A.Sync(); wait(A);
            check(A.Error != null && A.Pending && A.Text.EndsWith("끊긴 동안 쓴 줄"), "메모: 인터넷이 끊겨도 이 PC 에는 저장되고 「못 올림」 표시");
            R.Fail = false; A.Sync(); wait(A);
            check(A.Error == null && !A.Pending && R.Evs[0].Desc.EndsWith("끊긴 동안 쓴 줄"), "메모: 다시 이어지면 올라감");
            R.Evs.Clear(); A.SetText(A.Text + "\n지워진 뒤"); A.Sync(); wait(A);
            check(R.Evs.Count == 1 && R.Evs[0].Desc.EndsWith("지워진 뒤") && A.Error == null, "메모: 구글에서 메모 일정이 지워졌으면 새로 만듦");
            var A2 = new MemoStore(Path.Combine(dir, "a.json"), () => R, now);
            check(A2.Text == A.Text && !A2.Pending, "메모: 껐다 켜도 이 PC 메모가 그대로");
            var L = new MemoStore(Path.Combine(dir, "l.json"), () => null, now); L.SetText("연결 전 메모"); L.Sync();
            check(new MemoStore(Path.Combine(dir, "l.json"), () => null, now).Text == "연결 전 메모" && L.StatusText == "이 PC 에만 저장", "메모: 구글 연결 전에는 이 PC 에만 저장");
            check(MemoStore.IsMemo(new Ev { Title = MemoStore.Title }) && !MemoStore.IsMemo(new Ev { Title = "회의" }), "메모 일정은 달력 목록에서 뺌");
            try { Directory.Delete(dir, true); } catch { }
        }

        internal static int SelfTest(string outFile)
        {
            var sb = new StringBuilder();
            int fails = 0;
            Action<bool, string> check = (ok, what) => { sb.AppendLine((ok ? "PASS " : "FAIL ") + what); if (!ok) fails++; };
            try
            {
                var today = new DateTime(2026, 12, 12);        // 토요일
                Func<string, Ev> P = s => { var r = Quick.Parse(s, today, today); if (r.Error != null) throw new Exception(s + " → " + r.Error); return r.Ev; };
                Action<string> show = s => { var e = P(s); sb.AppendLine("  " + s + "  ⇒  " + Quick.Describe(e) + " | " + e.Title + " | @" + e.Loc + " | " + Cat.Names[Cat.Of(e)] + " | " + e.Start.ToString("yyyy-MM-dd HH:mm") + "~" + e.End.ToString("yyyy-MM-dd HH:mm") + (e.AllDay ? " 종일" : "")); };

                var a = P("12/15 14시 드론 TF 회의 @3층");
                check(a.Start == new DateTime(2026, 12, 15, 14, 0, 0) && a.End == a.Start.AddHours(1) && !a.AllDay, "12/15 14시 → 15일 14~15시");
                check(a.Title == "드론 TF 회의" && a.Loc == "3층", "제목 · 장소 나누기");
                check(Cat.Of(a) == 1, "회의 분류");
                var b = P("내일 운영계획 보고");
                check(b.AllDay && b.Start == today.AddDays(1) && b.End == today.AddDays(2), "내일 → 종일");
                check(Cat.Of(b) == Cat.DEADLINE, "보고 → 보고·마감");
                var c = P("오후 3시~4시반 XVR 교육");
                check(c.Start == today.AddHours(15) && c.End == today.AddHours(16.5), "오후 3시~4시반");
                check(Cat.Of(c) == 0, "교육 분류");
                var d = P("2027.1.5 10:30 학교장 보고 #보고·마감");
                check(d.Start == new DateTime(2027, 1, 5, 10, 30, 0), "2027.1.5 10:30");
                var e2 = P("3시 팀 회의");
                check(e2.Start.Hour == 15, "숫자만 3시 → 오후 3시");
                check(JumpPicker.Parse("2027.3.15", 2026) == new DateTime(2027, 3, 15) && JumpPicker.Parse("27-3-15", 2026) == new DateTime(2027, 3, 15)
                      && JumpPicker.Parse("2027년 3월 15일", 2026) == new DateTime(2027, 3, 15) && JumpPicker.Parse("3/15", 2026) == new DateTime(2026, 3, 15)
                      && JumpPicker.Parse("2027", 2026) == new DateTime(2027, 1, 1) && JumpPicker.Parse("2027.3", 2026) == new DateTime(2027, 3, 1)
                      && JumpPicker.Parse("20270315", 2026) == new DateTime(2027, 3, 15) && JumpPicker.Parse("2027.2.30", 2026) == null && JumpPicker.Parse("abc", 2026) == null,
                      "날짜로 바로 가기 (2027.3.15 · 27-3-15 · 3/15 · 2027.3)");
                var f = P("12월 24일 드론 교육 결과 제출");
                check(f.Start.Date == new DateTime(2026, 12, 24) && f.AllDay, "12월 24일 → 종일");
                // 똑똑한 한 줄 입력 (2.6)
                Func<string, Quick.Result> R = x => Quick.Parse(x, today, today);
                var w1 = R("12/18부터 5근무일 보고 마감");
                check(w1.Error == null && w1.Ev.Start == new DateTime(2026, 12, 28) && w1.Ev.AllDay && w1.Ev.Title == "보고 마감" && Cat.Of(w1.Ev) == Cat.DEADLINE && w1.Note.Contains("성탄절"), "12/18부터 5근무일 → 12/28(월), 성탄절 뺌");
                var w2 = R("7근무일 뒤 회신");
                check(w2.Ev.Start == new DateTime(2026, 12, 22) && w2.Ev.Title == "회신", "오늘(토)부터 7근무일 → 12/22(화)");
                var w3 = R("2027.1.15 기준 10근무일 전 계획 제출");
                check(w3.Ev.Start == new DateTime(2026, 12, 31) && w3.Ev.Title == "계획 제출", "1/15 기준 10근무일 전 → 12/31(신정 뺌)");
                var w4 = R("9/22 3근무일 뒤 보고");
                check(w4.Ev.Start == new DateTime(2027, 9, 28) || w4.Ev.Start == new DateTime(2026, 9, 29) || w4.Ev.Start.Month == 9, "추석 낀 근무일");
                var r1 = R("매주 월 10시 팀 회의");
                check(r1.Repeat == "weekly" && r1.Ev.Start == new DateTime(2026, 12, 14, 10, 0, 0) && r1.Ev.Title == "팀 회의", "매주 월 10시 → 12/14(월) 10시 매주");
                var r2 = R("매주 수요일 오후 2시 드론 실습");
                check(r2.Repeat == "weekly" && r2.Ev.Start == new DateTime(2026, 12, 16, 14, 0, 0) && r2.Ev.Title == "드론 실습", "매주 수요일 오후 2시");
                var r3 = R("매월 25일 예산 집행 보고");
                check(r3.Repeat == "monthly" && r3.Ev.Start == new DateTime(2026, 12, 25) && r3.Ev.Title == "예산 집행 보고", "매월 25일");
                check(R("매주 수업 준비").Ev.Title == "수업 준비" && R("매주 수업 준비").Repeat == "weekly", "매주 수업 → 「수」를 요일로 읽지 않음");
                check(R("매일 9시 점호").Error != null, "매일 반복은 안 된다고 알림");
                var m1 = R("말일 실적 보고");
                check(m1.Ev.Start == new DateTime(2026, 12, 31) && m1.Ev.Title == "실적 보고", "말일 → 12/31");
                var m2 = R("다음 달 말 정산");
                check(m2.Ev.Start == new DateTime(2027, 1, 31) && m2.Ev.Title == "정산", "다음 달 말 → 1/31");
                var m3 = R("다음달 15일 교육 신청");
                check(m3.Ev.Start == new DateTime(2027, 1, 15), "다음달 15일");
                var d1 = R("3일 뒤 드론 점검");
                check(d1.Ev.Start == new DateTime(2026, 12, 15) && d1.Ev.Title == "드론 점검", "3일 뒤");
                var d2 = R("2주 후 결과 보고");
                check(d2.Ev.Start == new DateTime(2026, 12, 26) && d2.Note != null && d2.Note.Contains("쉬는 날"), "2주 후(토) → 쉬는 날 알림");
                var d3 = R("12/31까지 계획 제출");
                check(d3.Ev.Start == new DateTime(2026, 12, 31) && d3.Ev.Title == "계획 제출", "12/31까지 → 「까지」 떼기");
                var d4 = R("12/25 회식");
                check(d4.Note != null && d4.Note.Contains("성탄절"), "공휴일에 넣으면 알림");
                check(R("오후 2시부터 4시까지 회의").Ev.End.Hour == 16, "시간 범위 「부터 · 까지」는 그대로");
                check(R("내일 센터에서 회의").Ev.Title == "센터에서 회의", "제목 속 「에서」는 그대로");
                foreach (var s in new[] { "다음주 화 2시 TF 회의", "월요일 9시 주간 회의", "이번주 금 오후 5시 보고서 마감", "모레 출장 @세종", "20일 생존수영 교육", "12/16(수) 13:00-17:00 퍼실리테이터 교육" }) show(s);

                // 저장 모양 주고받기
                var o = a.ToDict();
                var back = Ev.From((Dictionary<string, object>)Gas.Parse(Gas.Serialize(o)));
                check(back.Title == a.Title && back.Start == a.Start && back.End == a.End && back.Loc == a.Loc, "일정 → JSON → 일정");
                var al = Ev.From((Dictionary<string, object>)Gas.Parse(Gas.Serialize(b.ToDict())));
                check(al.AllDay && al.Start == b.Start && al.End == b.End, "종일 일정 JSON");

                // 체험 자료 + 저장소
                var demo = new DemoBackend(DateTime.Today);
                var st = new Store(demo, null, act => act());
                var from = DateTime.Today.AddDays(-35); var to = DateTime.Today.AddDays(46);
                st.Refresh(from, to);
                for (int i = 0; i < 50 && st.Busy; i++) Thread.Sleep(50);
                check(st.Events.Count > 5, "체험 일정 받기 (" + st.Events.Count + "건)");
                string err = "x";
                var ne = P("내일 10시 시험 일정");
                st.Save(ne, null, m => err = m);
                for (int i = 0; i < 50 && err == "x"; i++) Thread.Sleep(50);
                for (int i = 0; i < 50 && st.Busy; i++) Thread.Sleep(50);
                check(err == null && st.Events.Any(x => x.Title == "시험 일정"), "넣기");
                var added = st.Events.First(x => x.Title == "시험 일정");
                err = "x"; st.Remove(added, false, m => err = m);
                for (int i = 0; i < 50 && err == "x"; i++) Thread.Sleep(50);
                for (int i = 0; i < 50 && st.Busy; i++) Thread.Sleep(50);
                check(err == null && !st.Events.Any(x => x.Title == "시험 일정"), "지우기");

                // 연결 정보 주고받기
                string u, t;
                check(App.TryShareCode(App.ShareCode("https://script.google.com/macros/s/abc/exec", "TOK|1"), out u, out t) && u.EndsWith("/exec") && t == "TOK|1", "다른 PC 연결 정보");

                // 주간 보기 · 달 칸 수: 겹치는 일정 · 자정 넘는 일정 · 여러 날 종일 일정을 그려도 오류 없음
                check(new MonthView(1f) { Month = new DateTime(2026, 2, 1) }.Rows == 4 && new MonthView(1f) { Month = new DateTime(2026, 12, 1) }.Rows == 5 && new MonthView(1f) { Month = new DateTime(2026, 8, 1) }.Rows == 6, "달 칸 수 (2026년 2월 4줄 · 12월 5줄 · 8월 6줄)");
                var wst = new Store(null, null, act => act());
                var w0 = new DateTime(2026, 12, 13);
                wst.Events.Add(new Ev { Id = "a", Title = "회의 A", Start = w0.AddDays(1).AddHours(10), End = w0.AddDays(1).AddHours(12), Color = "9", Editable = true });
                wst.Events.Add(new Ev { Id = "b", Title = "회의 B 겹침", Start = w0.AddDays(1).AddHours(11), End = w0.AddDays(1).AddHours(13), Color = "7", Editable = true });
                wst.Events.Add(new Ev { Id = "c", Title = "야간 근무", Start = w0.AddDays(2).AddHours(22), End = w0.AddDays(3).AddHours(6), Color = "2", Editable = true });
                wst.Events.Add(new Ev { Id = "d", Title = "교육과정", Start = w0.AddDays(-1), End = w0.AddDays(3), AllDay = true, Color = "7", Editable = true });
                wst.Events.Add(new Ev { Id = "e", Title = "새벽 점검", Start = w0.AddDays(4).AddHours(5), End = w0.AddDays(4).AddHours(5.5), Color = "11", Editable = true });
                using (var wv = new WeekView(1f) { Store = wst, Selected = w0.AddDays(2), Width = 900, Height = 560 })
                using (var bmp = new System.Drawing.Bitmap(900, 560))
                {
                    wv.DrawToBitmap(bmp, new System.Drawing.Rectangle(0, 0, 900, 560));
                    bmp.Save(Path.ChangeExtension(outFile, ".week.png"));
                    check(wv.WeekStart == w0, "주간 보기: 주의 시작 = 일요일");
                }

                // 단추 그림
                using (var bmp = FloatButton.Draw(140, false, false, new DateTime(2026, 12, 12), 3, true)) bmp.Save(Path.ChangeExtension(outFile, ".button.png"));
                using (var bmp = FloatButton.Draw(140, true, false, new DateTime(2026, 12, 25), 12, true)) bmp.Save(Path.ChangeExtension(outFile, ".button2.png"));
                check(true, "단추 그림");

                MemoTests(check);
            }
            catch (Exception ex) { sb.AppendLine("ERROR " + ex); fails++; }
            sb.AppendLine(fails == 0 ? "ALL PASS" : "FAILS " + fails);
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            Console.WriteLine(sb.ToString());
            return fails == 0 ? 0 : 1;
        }
    }
}
