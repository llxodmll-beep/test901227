// TAE 업무 도구 시작점: 처음이면 내 PC 에 설치(따로 깔았던 빠른 파일 찾기 · 업무 달력은 이것으로 합침) → 로고 단추
using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;

[assembly: AssemblyTitle("TAE 업무 도구")]
[assembly: AssemblyProduct("TAE 업무 도구")]
[assembly: AssemblyDescription("센터 로고 단추 하나에서 파일 찾기 · 업무 달력")]
[assembly: AssemblyVersion("2.0.0.0")]
[assembly: AssemblyFileVersion("2.0.0.0")]

namespace TaeTools
{
    static class Program
    {
        const string MutexName = "Local\\TaeTools_Run_v1";
        const string ShowEvent = "Local\\TaeTools_Show_v1";
        const string QuitEvent = "Local\\TaeTools_Quit_v1";
        static readonly string InstallExe = Path.Combine(Host.DataDir, "TaeTools.exe");

        [STAThread]
        static int Main(string[] args)
        {
            if (args.Length >= 3 && args[0] == "--selftest") return SelfTest(args[1], args[2]);
            bool portable = args.Contains("--portable");
            bool demo = args.Contains("--demo");
            string query = null;
            int qi = Array.IndexOf(args, "--search");
            if (qi >= 0 && qi + 1 < args.Length) query = args[qi + 1];
            string open = args.Contains("--expand") ? "expand" : args.Contains("--cal") ? "cal" : args.Contains("--edit") ? "edit" : args.Contains("--setup") ? "setup" : args.Contains("--jump") ? "jump" : args.Contains("--snip") ? "snip" : args.Contains("--check") ? "check" : args.Contains("--due") ? "due" : null;

            try { QuickFind.Native.SetProcessDPIAware(); } catch { }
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
                CloseOldApps();
                var show = new EventWaitHandle(false, EventResetMode.AutoReset, ShowEvent);
                var quit = new EventWaitHandle(false, EventResetMode.AutoReset, QuitEvent);
                var host = new Host(demo, query);
                var th = new Thread(() =>
                {
                    var hs = new WaitHandle[] { show, quit };
                    while (true)
                    {
                        int w = WaitHandle.WaitAny(hs);
                        if (w == 0) host.Post(() => host.Dock.SetExpanded(true));
                        else { host.Post(() => host.Quit()); return; }
                    }
                });
                th.IsBackground = true;
                th.Start();
                if (open != null)
                {
                    var t = new System.Windows.Forms.Timer { Interval = 2000 };
                    t.Tick += (s, e) =>
                    {
                        t.Stop();
                        if (open == "expand") host.Dock.SetExpanded(true);
                        else if (open == "snip") host.ShowSnip();
                        else if (open == "check")
                        {
                            host.ShowCheck(false);
                            int fi = Array.IndexOf(args, "--check");
                            if (fi + 1 < args.Length && File.Exists(args[fi + 1])) host.CheckWin.CheckFile(args[fi + 1]);
                        }
                        else if (open == "due")
                        {
                            host.ShowDue();
                            int di = Array.IndexOf(args, "--due");
                            if (di + 1 < args.Length && !args[di + 1].StartsWith("--")) host.DueWin.Demo(args[di + 1]);
                        }
                        else
                        {
                            host.Plan.ShowMain();
                            if (open == "edit") host.Plan.NewEventToday();
                            if (open == "jump") host.Plan.OpenJump();
                            if (open == "setup") { float k; using (var g = System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f; using (var f = new TaePlan.SetupForm(host.Plan, k)) f.ShowDialog(); }
                        }
                    };
                    t.Start();
                }
                Application.Run(host);
                GC.KeepAlive(mutex);
            }
            return 0;
        }

        /// <summary>따로 켜져 있던 예전 단추(빠른 파일 찾기 · 업무 달력)를 끈다</summary>
        static void CloseOldApps()
        {
            foreach (var name in new[] { "Local\\QuickFind_Quit_v1", "Local\\TaePlan_Quit_v1" })
                try { using (var q = EventWaitHandle.OpenExisting(name)) q.Set(); } catch { }
        }

        /// <summary>예전에 따로 깐 두 프로그램의 자동 실행 · 바탕화면 바로가기를 정리한다(파일 목록 · 일정 · 설정은 그대로)</summary>
        static void MigrateOld()
        {
            try
            {
                using (var k = Registry.CurrentUser.OpenSubKey(@"Software\Microsoft\Windows\CurrentVersion\Run", true))
                    if (k != null) { k.DeleteValue("QuickFind", false); k.DeleteValue("TaePlan", false); }
            }
            catch { }
            string desk = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
            foreach (var n in new[] { "빠른 파일 찾기.lnk", "업무 달력.lnk" })
                try { var p = Path.Combine(desk, n); if (File.Exists(p)) File.Delete(p); } catch { }
        }

        static bool Install(string me)
        {
            bool already = File.Exists(InstallExe);
            if (!already)
            {
                var r = MessageBox.Show(
                    "「TAE 업무 도구」를 이 컴퓨터에 설치합니다.\n\n" +
                    "· 화면에 센터 로고 단추가 뜹니다. 누르면 「파일 찾기」 · 「업무 달력」 단추가 펼쳐집니다.\n" +
                    "· 로고 단추는 끌어서 어디로든 옮길 수 있습니다.\n" +
                    "· 따로 설치했던 「빠른 파일 찾기」 · 「업무 달력」 단추는 이것으로 합칩니다.\n" +
                    "  (파일 목록 · 일정 · 구글 연결은 그대로 이어집니다)\n\n" +
                    "윈도우를 켤 때 자동으로 실행할까요?\n\n" +
                    "[예] 자동 실행   [아니요] 필요할 때만 실행   [취소] 설치 안 함",
                    Host.Title, MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (r == DialogResult.Cancel) return true;
                autoStartChoice = r == DialogResult.Yes;
            }
            bool same = already && SameFile(me, InstallExe);
            try
            {
                if (same) { Process.Start(new ProcessStartInfo(InstallExe) { UseShellExecute = true }); return true; }
                try { using (var q = EventWaitHandle.OpenExisting(QuitEvent)) q.Set(); } catch { }
                CloseOldApps();
                for (int i = 0; i < 40; i++)
                {
                    try { using (Mutex.OpenExisting(MutexName)) { } } catch { break; }
                    Thread.Sleep(150);
                }
                Directory.CreateDirectory(Host.DataDir);
                Exception last = null;
                for (int i = 0; i < 20; i++)
                {
                    try { File.Copy(me, InstallExe, true); last = null; break; }
                    catch (Exception ex) { last = ex; Thread.Sleep(250); }
                }
                if (last != null) throw last;
                if (!already) MigrateOld();
                Process.Start(new ProcessStartInfo(InstallExe) { UseShellExecute = true });
            }
            catch
            {
                if (!already) MigrateOld();
                try { if (!already) MakeDesktopShortcut(me); } catch { }
                if (!already && autoStartChoice) SetRun(me);
                return false;
            }
            try { if (!already) MakeDesktopShortcut(InstallExe); } catch { }
            if (!already && autoStartChoice) SetRun(InstallExe);
            if (already) MessageBox.Show("새 판으로 바꿨습니다. 화면의 로고 단추를 누르면 파일 찾기 · 업무 달력이 펼쳐집니다.", Host.Title);
            return true;
        }
        static bool autoStartChoice;
        static int errorShown;

        public static void LogError(Exception ex)
        {
            try
            {
                Directory.CreateDirectory(Host.DataDir);
                File.AppendAllText(Path.Combine(Host.DataDir, "error.log"), DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss") + " v" + Host.Version + "\r\n" + ex + "\r\n\r\n", Encoding.UTF8);
            }
            catch { }
            if (Interlocked.Exchange(ref errorShown, 1) == 0)
                try { MessageBox.Show("작은 오류가 있었지만 계속 쓸 수 있습니다.\n\n내용은 아래 파일에 적어 두었습니다.\n" + Path.Combine(Host.DataDir, "error.log"), Host.Title); } catch { }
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
                using (var k = Registry.CurrentUser.CreateSubKey(@"Software\Microsoft\Windows\CurrentVersion\Run"))
                    k.SetValue("TaeTools", "\"" + exe + "\"");
            }
            catch { }
        }

        public static void MakeDesktopShortcut(string target)
        {
            string desk = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
            string lnk = Path.Combine(desk, Host.Title + ".lnk");
            Type t = Type.GetTypeFromProgID("WScript.Shell");
            object sh = Activator.CreateInstance(t);
            object sc = t.InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, sh, new object[] { lnk });
            Type st = sc.GetType();
            st.InvokeMember("TargetPath", BindingFlags.SetProperty, null, sc, new object[] { target });
            st.InvokeMember("WorkingDirectory", BindingFlags.SetProperty, null, sc, new object[] { Path.GetDirectoryName(target) });
            st.InvokeMember("Description", BindingFlags.SetProperty, null, sc, new object[] { "센터 로고 단추에서 파일 찾기 · 업무 달력" });
            st.InvokeMember("IconLocation", BindingFlags.SetProperty, null, sc, new object[] { target + ",0" });
            st.InvokeMember("Save", BindingFlags.InvokeMethod, null, sc, null);
        }

        // 시험: 두 기능의 시험을 모두 돌리고, 펼친 단추 그림을 남긴다
        static int SelfTest(string root, string outFile)
        {
            int a = QuickFind.Program.SelfTest(root, outFile + ".find.txt");
            int b = TaePlan.Program.SelfTest(outFile + ".plan.txt");
            int c = ToolsTest(outFile + ".tools.txt");
            var sb = new StringBuilder();
            sb.AppendLine("find: " + (a == 0 ? "ALL PASS" : "FAIL"));
            sb.AppendLine("plan: " + (b == 0 ? "ALL PASS" : "FAIL"));
            sb.AppendLine("tools: " + (c == 0 ? "ALL PASS" : "FAIL"));
            try
            {
                TaePlan.App.Hosted = true; QuickFind.App.Hosted = true;
                var host = new Host(true, null);
                Dock.SaveSample(host, Path.ChangeExtension(outFile, ".dock.png"));
                sb.AppendLine("dock: PASS");
            }
            catch (Exception ex) { sb.AppendLine("dock: ERROR " + ex); b = 1; }
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            Console.WriteLine(sb.ToString());
            return a == 0 && b == 0 && c == 0 ? 0 : 1;
        }

        /// <summary>새 도구(기한 계산 · 문서 점검 · 문구 칸) 시험 — 날짜는 2026-12-12(토) 기준으로 고정</summary>
        static int ToolsTest(string outFile)
        {
            var sb = new StringBuilder(); int fail = 0;
            var today = new DateTime(2026, 12, 12);
            Action<string, bool> T = (n, ok) => { sb.AppendLine((ok ? "PASS " : "FAIL ") + n); if (!ok) fail++; };
            Func<string, int, string, bool> Has = (text, lv, kind) => Checker.Run(Checker.Split(text), today).Any(f => f.Level == lv && f.Kind == kind);
            Func<string, int> Cnt = text => Checker.Run(Checker.Split(text), today).Count;
            // 기한
            T("근무일 5일: 12/18 → 12/28(성탄절 · 주말 건너뜀)", Deadline.AddWork(new DateTime(2026, 12, 18), 5).Date == new DateTime(2026, 12, 28));
            T("근무일 3일: 9/22 → 9/29(추석 연휴)", Deadline.AddWork(new DateTime(2026, 9, 22), 3).Date == new DateTime(2026, 9, 29));
            T("근무일 -10: 2027/1/15 → 2026/12/31(신정)", Deadline.AddWork(new DateTime(2027, 1, 15), -10).Date == new DateTime(2026, 12, 31));
            T("달력일 14일: 12/11 → 12/25 성탄절 → 12/28 로 미룸", Deadline.AddDays(new DateTime(2026, 12, 11), 14, true).Date == new DateTime(2026, 12, 28));
            T("노동절 2026-05-01 공휴일", Holidays.NameOf(new DateTime(2026, 5, 1)) != null);
            T("대체공휴일 2027-10-11(한글날)", Holidays.NameOf(new DateTime(2027, 10, 11)) != null);
            T("근무일 수 12/12 → 12/31 = 13", Deadline.WorkDaysBetween(today, new DateTime(2026, 12, 31)) == 13);
            T("한 줄: 1/15 -10근무일 → 2027년 기준", Deadline.Parse("1/15에서 10근무일 전", today).Base == new DateTime(2027, 1, 15));
            T("한 줄: 12/31까지 → 대상 날짜", Deadline.Parse("12/31까지", today).Target == new DateTime(2026, 12, 31));
            T("공문 날짜 꼴", Deadline.Formal(new DateTime(2026, 12, 21)) == "2026. 12. 21.(월)");
            // 문서 점검
            T("요일 틀림 찾기", Has("일시: 2026. 12. 15.(월) 14:00", 0, "날짜 · 요일"));
            T("요일 맞으면 조용", Cnt("일시: 2026. 12. 15.(화) 14:00") == 0);
            T("연도 없는 2027 계획 요일(3. 2.(화)) 은 맞게 봄", !Has("2027년 교육 계획\n3. 2.(화)~3. 12.(금)\n4. 19.(월)~4. 23.(금)", 0, "날짜 · 요일"));
            T("없는 날짜 2. 30.", Has("2026. 2. 30. 까지 제출", 0, "없는 날짜"));
            T("합계 틀림", Has("총 30명(교육생 25명, 교관 4명)", 0, "합계"));
            T("합계 맞음", !Has("총 30명(교육생 25명, 교관 5명)", 0, "합계"));
            T("빈칸 ○○", Has("담당: ○○○ 주무관", 0, "빈칸"));
            T("확인 필요 표시", Has("예산 확인 필요", 0, "빈칸"));
            T("번호 빠짐 2. → 4.", Has("1. 개요\n2. 현황\n4. 계획", 1, "항목 번호"));
            T("붙임 목록 번호는 따로", !Has("1. 개요\n2. 현황\n붙임  1. 계획 1부.\n      2. 명단 1부.  끝.", 1, "항목 번호"));
            T("괄호 안 닫음", Has("교육(드론 실기", 1, "괄호 짝"));
            T("1) 번호 괄호는 괜찮음", !Has("1) 첫째\n가) 둘째", 1, "괄호 짝"));
            T("주민번호", Has("900101-1234567", 0, "개인정보"));
            T("몇일 → 며칠", Has("몇일 걸림", 1, "맞춤법"));
            T("들것은 띄어쓰기 아님", !Has("들것으로 옮김", 2, "띄어쓰기"));
            T("할수 있음 → 띄어쓰기", Has("할수 있음", 2, "띄어쓰기"));
            T("공문 끝 표시 없음", Has("수신  내부결재\n붙임  계획 1부.", 1, "끝 표시"));
            T("공문 끝 표시 바름", !Has("수신  내부결재\n붙임  계획 1부.  끝.", 1, "끝 표시"));
            // 문구 칸
            T("문구 칸 목록", string.Join(",", SnipStore.Fields("{담당자} {오늘} {기한} {담당자}")) == "담당자,기한");
            T("문구 자동 칸 {오늘}", SnipStore.Expand("{오늘}", null, new DateTime(2026, 12, 12, 9, 0, 0)) == "2026. 12. 12.(토)");
            string shown;
            T("날짜 칸 7근무일 → 공문 날짜", SnipStore.DateHelp("7근무일", today, out shown) == "2026. 12. 22.(화)");
            T("날짜 칸 12/31 → 공문 날짜", SnipStore.DateHelp("12/31", today, out shown) == "2026. 12. 31.(목)");
            T("날짜 칸 내일 14시", SnipStore.DateHelp("내일 14시", today, out shown) == "2026. 12. 13.(일) 14:00");
            T("날짜 칸 글은 그대로", SnipStore.DateHelp("추후 안내", today, out shown) == "추후 안내");
            T("기본 문구 30개 안팎", SnipStore.Defaults().Count >= 25);
            var st = new SnipStore(Path.Combine(Path.GetTempPath(), "taetools-snip-test-" + Guid.NewGuid().ToString("N") + ".json"));
            T("초성 찾기 ㅂㅇ → 붙임", st.Find("ㅂㅇ", null).Any(x => x.Title.StartsWith("붙임")));
            T("두 낱말 찾기", st.Find("협조 요청", null).Count >= 1);
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            return fail == 0 ? 0 : 1;
        }
    }
}
