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
            string quickText = null;
            int ki = Array.IndexOf(args, "--quick");
            if (ki >= 0 && ki + 1 < args.Length) quickText = args[ki + 1];
            string open = quickText != null ? "quick" : args.Contains("--expand") ? "expand" : args.Contains("--cal") ? "cal" : args.Contains("--edit") ? "edit" : args.Contains("--setup") ? "setup" : args.Contains("--jump") ? "jump" : args.Contains("--guide") ? "guide" : null;
            int gi = Array.IndexOf(args, "--guide");
            string guideSel = gi >= 0 && gi + 1 < args.Length && !args[gi + 1].StartsWith("--") ? args[gi + 1] : null;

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
                        else if (open == "guide") { var gw = host.ShowGuide(guideSel); if (args.Contains("--guide-edit")) gw.EditCurrent(); }
                        else
                        {
                            host.Plan.ShowMain();
                            if (open == "edit") host.Plan.NewEventToday();
                            if (open == "jump") host.Plan.OpenJump();
                            if (open == "quick") host.Plan.DemoQuick(quickText);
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
                    "· 화면에 센터 로고 단추가 뜹니다. 누르면 「파일 찾기」 · 「업무 달력」 · 「업무 길라잡이」 단추가 펼쳐집니다.\n" +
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
        /// <summary>업무 길라잡이 자료: 처음 자료 · 저장 · 다시 읽기 · 파일 넣기 · 서식 새로 만들기 · 내보내기/가져오기 · 기한 계산</summary>
        static int GuideTest(StringBuilder sb)
        {
            int fail = 0;
            Action<bool, string> check = (ok, name) => { sb.AppendLine((ok ? "  PASS " : "  FAIL ") + name); if (!ok) fail++; };
            string root = Path.Combine(Path.GetTempPath(), "taeguide-test-" + Guid.NewGuid().ToString("N").Substring(0, 6));
            try
            {
                var st = new GuideStore(Path.Combine(root, "a"), GuideSeed.Make);
                check(st.Items.Count >= 10, "처음 자료 " + st.Items.Count + "개");
                check(st.Items.Select(i => i.Id).Distinct().Count() == st.Items.Count, "Id 겹치지 않음");
                var ext = st.Items.FirstOrDefault(i => i.Title == "외부강의 신고");
                check(ext != null && ext.Due != null && ext.Due.N == 10 && ext.Steps.Count >= 6 && ext.Source.Contains("제10조"), "외부강의 신고: 절차 · 기한 10일 · 근거");
                var form = st.Items.First(i => i.Files.Any(f => f.Form));
                check(File.Exists(st.Resolve(form.Files[0])), "서식 견본 파일 꺼냄");
                // 고치고 저장 → 다시 읽기
                ext.Steps[0].Done = true; ext.Log.Add(new GLog { Date = "2026-12-01", Text = "시험 기록" }); st.Touch(ext);
                var st2 = new GuideStore(Path.Combine(root, "a"), GuideSeed.Make);
                var e2 = st2.Items.First(i => i.Id == ext.Id);
                check(e2.Steps[0].Done && e2.Log.Count == 1 && e2.LastDone == "2026-12-01" && e2.InProgress, "저장 후 다시 읽기(체크 · 기록 유지)");
                check(st2.Items.Count == st.Items.Count, "다시 열어도 처음 자료를 또 넣지 않음");
                // 파일 넣기(같은 내용은 하나로)
                string src = Path.Combine(root, "양식.txt"); File.WriteAllText(src, "양식 본문");
                string n1 = st.AddFile(src), n2 = st.AddFile(src);
                File.WriteAllText(src, "다른 본문"); string n3 = st.AddFile(src);
                check(n1 == "양식.txt" && n2 == n1 && n3 != n1, "파일 넣기: 같은 내용 한 번, 다른 내용은 새 이름");
                // 서식으로 새로 만들기: 원본 그대로, 복사본 두 번이면 이름 다르게
                var gf = new GFile { Title = "시험 서식", Path = n1, Form = true };
                string work = Path.Combine(root, "work");
                string m1 = st.MakeFromForm(gf, work), m2 = st.MakeFromForm(gf, work);
                check(File.Exists(m1) && File.Exists(m2) && m1 != m2 && Path.GetFileName(m1).StartsWith(DateTime.Now.ToString("yyMMdd") + "_시험 서식") && File.ReadAllText(st.Resolve(gf)) == "양식 본문", "새로 만들기: 원본 그대로 · 날짜_제목 복사본");
                // 내보내기 → 다른 자리로 가져오기
                string zip = Path.Combine(root, "x.zip"); st.Export(zip);
                var b = new GuideStore(Path.Combine(root, "b"), null);
                check(b.Items.Count == 0, "빈 자리는 비어 있음(처음 자료 없이)");
                int got = b.Import(zip);
                check(got == st.Items.Count && File.Exists(Path.Combine(b.FilesDir, n3)) && b.Items.First(i => i.Id == ext.Id).Log.Count == 1, "가져오기: 업무 · 파일 · 기록");
                // 같은 업무를 이쪽에서 더 최근에 고쳤으면 가져와도 덮어쓰지 않음
                var bi = b.Items.First(i => i.Id == ext.Id); bi.Summary = "내가 고침"; bi.Updated = "2099-01-01 00:00"; b.Save();
                b.Import(zip);
                check(b.Items.First(i => i.Id == ext.Id).Summary == "내가 고침", "가져오기: 더 최근에 고친 쪽 유지");
                // 기한 계산: 10일(끝날이 쉬는 날이면 다음 근무일), 근무일
                var dd = GuideForm.CalcDue(new GDue { N = 10, Unit = "day" }, new DateTime(2026, 12, 15));
                check(dd == new DateTime(2026, 12, 28), "12/15 + 10일 = 12/25(성탄절) → 12/28(월)");
                var dw = GuideForm.CalcDue(new GDue { N = 5, Unit = "work" }, new DateTime(2026, 12, 18));
                check(dw == new DateTime(2026, 12, 28), "12/18 + 5근무일 = 12/28");
                check(GuideForm.Expand("{오늘}").Length >= 10 && !GuideForm.Expand("{오늘}").Contains("{"), "{오늘} 바꾸기");
                // 찾기: 초성
                var all = st.Items.First(i => i.Title == "외부강의 신고").AllText();
                check(QuickFind.Finder.IndexOfTerm(all, "ㅇㅂㄱㅇ", true) >= 0, "초성 ㅇㅂㄱㅇ → 외부강의");
            }
            catch (Exception ex) { check(false, "예외 " + ex); }
            try { Directory.Delete(root, true); } catch { }
            sb.AppendLine("guide: " + (fail == 0 ? "ALL PASS" : "FAIL " + fail));
            return fail;
        }

        static int SelfTest(string root, string outFile)
        {
            int a = QuickFind.Program.SelfTest(root, outFile + ".find.txt");
            int b = TaePlan.Program.SelfTest(outFile + ".plan.txt");
            var sb = new StringBuilder();
            sb.AppendLine("find: " + (a == 0 ? "ALL PASS" : "FAIL"));
            sb.AppendLine("plan: " + (b == 0 ? "ALL PASS" : "FAIL"));
            int c = GuideTest(sb);
            if (c != 0) b = 1;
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
            return a == 0 && b == 0 ? 0 : 1;
        }
    }
}
