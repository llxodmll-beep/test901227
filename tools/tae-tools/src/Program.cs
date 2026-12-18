// TAE 업무 도구 시작점: 처음이면 내 PC 에 설치(따로 깔았던 빠른 파일 찾기 · 업무 달력은 이것으로 합침) → 로고 단추
using System;
using System.Collections.Generic;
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
[assembly: AssemblyFileVersion(TaeTools.Host.Version + ".0.0")]   // 판 번호를 파일에 새겨 둔다(예전 판과 견주기)

namespace TaeTools
{
    static class Program
    {
        const string MutexName = "Local\\TaeTools_Run_v1";
        const string ShowEvent = "Local\\TaeTools_Show_v1";
        // 3.8 부터 끝내기 신호 이름을 바꿨다: 예전 판 exe 를 실수로 열어도 지금 판을 끄지 못하게
        const string QuitEvent = "Local\\TaeTools_Quit_v2";
        const string QuitOld = "Local\\TaeTools_Quit_v1";
        /// <summary>설치 자리(3.8~). 예전 판은 이 자리를 모르므로 덮어쓰지 못한다</summary>
        public static readonly string InstallExe = Path.Combine(Path.Combine(Host.DataDir, "app"), "TaeTools.exe");
        /// <summary>3.7 까지의 설치 자리 — 예전 바로가기가 가리킬 수 있어 지금 판으로 채워 둔다</summary>
        static readonly string LegacyExe = Path.Combine(Host.DataDir, "TaeTools.exe");
        public static readonly Version MyVersion = new Version(Host.Version + ".0.0");

        [STAThread]
        static int Main(string[] args)
        {
            if (args.Length >= 3 && args[0] == "--selftest") return SelfTest(args[1], args[2]);
            bool portable = args.Contains("--portable");
            bool demo = args.Contains("--demo");
            bool silent = args.Contains("--update");      // 자동 새 판: 묻지 않고 바꿈
            bool updated = args.Contains("--updated");
            string query = null;
            int qi = Array.IndexOf(args, "--search");
            if (qi >= 0 && qi + 1 < args.Length) query = args[qi + 1];
            string quickText = null;
            int ki = Array.IndexOf(args, "--quick");
            if (ki >= 0 && ki + 1 < args.Length) quickText = args[ki + 1];
            string lawText = null;
            int li = Array.IndexOf(args, "--law");
            if (li >= 0) lawText = li + 1 < args.Length && !args[li + 1].StartsWith("--") ? args[li + 1] : "";
            string open = lawText != null ? "law" : quickText != null ? "quick" : args.Contains("--expand") ? "expand" : args.Contains("--send") ? "send" : args.Contains("--week") ? "week" : args.Contains("--cal") ? "cal" : args.Contains("--edit") ? "edit" : args.Contains("--setup") ? "setup" : args.Contains("--jump") ? "jump" : null;

            int di = Array.IndexOf(args, "--lawdump");     // 점검용: 법령 하나를 실제로 받아 조문 수 · 한 조를 글로 찍음
            if (di >= 0 && di + 1 < args.Length)
            {
                string derr; var dd = LawText.Load(args[di + 1], args.Contains("--fresh"), out derr);
                var o = new StringBuilder();
                if (dd == null) o.AppendLine("LAWDUMP fail " + derr);
                else
                {
                    o.AppendLine("LAWDUMP ok " + dd.Name + " | " + dd.Info + " | n=" + dd.Arts.Count + (dd.Stale ? " stale" : ""));
                    int dn, ds; int ix = di + 2 < args.Length && LawText.ParseJo(args[di + 2], out dn, out ds) ? dd.Find(dn, ds) : 0;
                    if (ix >= 0 && ix < dd.Arts.Count) o.AppendLine("[" + dd.Arts[ix].Chapter + "]\n" + LawText.CopyText(dd, dd.Arts[ix]));
                    else o.AppendLine("no such jo");
                }
                string of = Array.IndexOf(args, "--out") >= 0 ? args[Array.IndexOf(args, "--out") + 1] : null;
                if (of != null) File.WriteAllText(of, o.ToString(), new UTF8Encoding(false)); else Console.Write(o.ToString());
                return dd == null ? 1 : 0;
            }
            try { QuickFind.Native.SetProcessDPIAware(); } catch { }
            Application.SetUnhandledExceptionMode(UnhandledExceptionMode.CatchException);
            Application.ThreadException += (s, e) => LogError(e.Exception);
            AppDomain.CurrentDomain.UnhandledException += (s, e) => LogError(e.ExceptionObject as Exception);
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);

            string me = Application.ExecutablePath;
            if (!portable && !demo && !string.Equals(Path.GetFullPath(me), Path.GetFullPath(InstallExe), StringComparison.OrdinalIgnoreCase))
            {
                if (Install(me, silent)) return 0;
            }

            bool created;
            using (var mutex = new Mutex(true, MutexName, out created))
            {
                if (!created && !demo && StopOlder())
                {
                    // 예전 판이 켜져 있었으면 끄고 이 판이 이어 받는다
                    try { created = mutex.WaitOne(8000); } catch (AbandonedMutexException) { created = true; }
                }
                if (!created)
                {
                    try { using (var ev = EventWaitHandle.OpenExisting(ShowEvent)) ev.Set(); } catch { }
                    return 0;
                }
                if (!demo && SamePath(me, InstallExe)) { try { Heal(); } catch (Exception ex) { LogError(ex, false); } }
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
                        else if (open == "send") host.OpenSend(host.Dock.Center);
                        else if (open == "law") { host.ShowLaw(); if (lawText.Length > 0) host.Law.SetQuery(lawText); }
                        else
                        {
                            host.Plan.ShowMain();
                            if (open == "edit") host.Plan.NewEventToday();
                            if (open == "jump") host.Plan.OpenJump();
                            if (open == "week") host.Plan.DemoWeek();
                            if (open == "quick") host.Plan.DemoQuick(quickText);
                            if (open == "setup") { float k; using (var g = System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f; using (var f = new TaePlan.SetupForm(host.Plan, k)) f.ShowDialog(); }
                        }
                    };
                    t.Start();
                }
                if (!demo && SamePath(me, InstallExe)) Updater.Start(host);
                if (updated)
                {
                    var tt = new System.Windows.Forms.Timer { Interval = 2500 };
                    tt.Tick += (s, e) => { tt.Stop(); try { TaePlan.Toast.Show(host.Plan, "새 판 " + Host.Version + " 로 바꿨습니다", "TAE 업무 도구가 저절로 최신 판이 되었습니다.", System.Drawing.Color.FromArgb(61, 147, 224), null); } catch { } };
                    tt.Start();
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

        static bool SamePath(string a, string b)
        {
            try { return string.Equals(Path.GetFullPath(a), Path.GetFullPath(b), StringComparison.OrdinalIgnoreCase); } catch { return false; }
        }

        /// <summary>exe 파일에 새겨진 판 번호(3.7 까지는 모두 2.0.0.0 — 예전 판으로 본다)</summary>
        public static Version FileVer(string path)
        {
            try { var v = FileVersionInfo.GetVersionInfo(path).FileVersion; return string.IsNullOrEmpty(v) ? new Version(0, 0) : new Version(v); }
            catch { return new Version(0, 0); }
        }

        /// <summary>이 PC 에서 돌고 있는 다른 TAE 업무 도구(이 프로그램 말고)</summary>
        static List<KeyValuePair<Process, Version>> Others()
        {
            var r = new List<KeyValuePair<Process, Version>>();
            int me = Process.GetCurrentProcess().Id;
            foreach (var p in Process.GetProcesses())
            {
                try
                {
                    if (p.Id == me || !p.ProcessName.StartsWith("TaeTools", StringComparison.OrdinalIgnoreCase)) continue;
                    r.Add(new KeyValuePair<Process, Version>(p, FileVer(p.MainModule.FileName)));
                }
                catch { }
            }
            return r;
        }

        /// <summary>켜져 있는 것이 모두 이 판보다 예전 판이면 끈다(끝내기 신호 → 안 꺼지면 강제로). 끈 것이 있으면 true</summary>
        static bool StopOlder()
        {
            var others = Others();
            if (others.Count == 0 || others.Any(o => o.Value >= MyVersion)) return false;
            foreach (var n in new[] { QuitEvent, QuitOld }) try { using (var q = EventWaitHandle.OpenExisting(n)) q.Set(); } catch { }
            foreach (var o in others) { try { if (!o.Key.WaitForExit(4000)) o.Key.Kill(); } catch { } }
            Log("예전 판을 끄고 이어 받음: " + string.Join(", ", others.Select(o => o.Value.ToString()).ToArray()));
            return true;
        }

        static void Start(string exe, string arg)
        {
            var psi = new ProcessStartInfo(exe) { UseShellExecute = true, WorkingDirectory = Path.GetDirectoryName(exe) };
            if (arg != null) psi.Arguments = arg;
            Process.Start(psi);
        }

        static bool Install(string me, bool silent)
        {
            bool hadApp = File.Exists(InstallExe), hadLegacy = File.Exists(LegacyExe);
            bool already = hadApp || hadLegacy;
            // 이미 더 새 판이 깔려 있으면 덮어쓰지 않는다(예전에 받은 파일을 열어도 예전으로 돌아가지 않게)
            if (hadApp && FileVer(InstallExe) > MyVersion)
            {
                if (!silent) MessageBox.Show("이 파일은 예전 판(" + Host.Version + ")입니다.\n이 컴퓨터에는 더 새 판(" + FileVer(InstallExe).ToString(2) + ")이 깔려 있어 그것을 엽니다.\n\n받아 둔 예전 파일은 지워도 됩니다.", Host.Title);
                try { Start(InstallExe, null); } catch { }
                return true;
            }
            if (!already && !silent)
            {
                var r = MessageBox.Show(
                    "「TAE 업무 도구」를 이 컴퓨터에 설치합니다.\n\n" +
                    "· 화면에 센터 로고 단추가 뜹니다. 누르면 「파일 찾기」 · 「업무 달력」 · 「파일 주고받기」 단추가 펼쳐집니다.\n" +
                    "· 로고 단추는 끌어서 어디로든 옮길 수 있습니다.\n" +
                    "· 새 판이 나오면 저절로 바뀝니다.\n\n" +
                    "윈도우를 켤 때 자동으로 실행할까요?\n\n" +
                    "[예] 자동 실행   [아니요] 필요할 때만 실행   [취소] 설치 안 함",
                    Host.Title, MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (r == DialogResult.Cancel) return true;
                autoStartChoice = r == DialogResult.Yes;
            }
            bool same = hadApp && SameFile(me, InstallExe);
            try
            {
                if (same) { Start(InstallExe, null); return true; }
                // 켜져 있는 것(예전 판 포함)을 모두 끈다
                foreach (var n in new[] { QuitEvent, QuitOld }) try { using (var q = EventWaitHandle.OpenExisting(n)) q.Set(); } catch { }
                CloseOldApps();
                for (int i = 0; i < 40; i++)
                {
                    try { using (Mutex.OpenExisting(MutexName)) { } } catch { break; }
                    Thread.Sleep(150);
                }
                foreach (var o in Others()) { try { if (!o.Key.WaitForExit(1500)) o.Key.Kill(); } catch { } }
                Directory.CreateDirectory(Path.GetDirectoryName(InstallExe));
                Exception last = null;
                for (int i = 0; i < 20; i++)
                {
                    try { File.Copy(me, InstallExe, true); last = null; break; }
                    catch (Exception ex) { last = ex; Thread.Sleep(250); }
                }
                if (last != null) throw last;
                if (hadLegacy) for (int i = 0; i < 8; i++) { try { File.Copy(me, LegacyExe, true); break; } catch { Thread.Sleep(250); } }
                if (!already) MigrateOld();
                Log("설치 " + Host.Version + (silent ? " (자동 새 판)" : "") + " ← " + me);
                Start(InstallExe, silent ? "--updated" : null);
            }
            catch (Exception ex)
            {
                LogError(ex, false);
                if (!already) MigrateOld();
                try { if (!already) MakeDesktopShortcut(me); } catch { }
                if (!already && autoStartChoice) SetRun(me);
                return false;
            }
            try { if (!already) MakeDesktopShortcut(InstallExe); } catch { }
            if (!already && autoStartChoice) SetRun(InstallExe);
            if (already && !silent) MessageBox.Show("새 판(" + Host.Version + ")으로 바꿨습니다. 화면의 로고 단추를 누르면 파일 찾기 · 업무 달력 · 파일 주고받기가 펼쳐집니다.\n\n앞으로 새 판은 저절로 바뀝니다.", Host.Title);
            return true;
        }

        /// <summary>켤 때마다: 자동 실행 · 바로가기 · 예전 설치 자리가 모두 지금 판을 가리키게 고친다</summary>
        static void Heal()
        {
            bool wantRun = false;
            // 시작 프로그램 폴더 · 바탕화면 · 작업 표시줄 고정의 바로가기 중 예전 자리를 가리키는 것
            string startup = Environment.GetFolderPath(Environment.SpecialFolder.Startup);
            string desk = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
            string pins = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), @"Microsoft\Internet Explorer\Quick Launch\User Pinned\TaskBar");
            foreach (var dir in new[] { startup, desk, pins })
            {
                string[] files;
                try { if (!Directory.Exists(dir)) continue; files = Directory.GetFiles(dir, "*.lnk"); } catch { continue; }
                foreach (var lnk in files)
                {
                    try
                    {
                        string t = LnkTarget(lnk);
                        if (string.IsNullOrEmpty(t)) continue;
                        string n = Path.GetFileName(t);
                        bool ours = n.StartsWith("TaeTools", StringComparison.OrdinalIgnoreCase) && n.EndsWith(".exe", StringComparison.OrdinalIgnoreCase);
                        bool oldApp = n.Equals("QuickFind.exe", StringComparison.OrdinalIgnoreCase) || n.Equals("TaePlan.exe", StringComparison.OrdinalIgnoreCase);
                        if (!ours && !oldApp) continue;
                        if (SamePath(t, InstallExe)) continue;
                        if (dir == startup) { File.Delete(lnk); wantRun = true; Log("시작 프로그램의 예전 바로가기를 지움: " + t); }
                        else if (ours) { Retarget(lnk, InstallExe); Log("바로가기를 지금 판으로: " + lnk); }
                    }
                    catch { }
                }
            }
            using (var k = Registry.CurrentUser.CreateSubKey(@"Software\Microsoft\Windows\CurrentVersion\Run"))
            {
                var v = k.GetValue("TaeTools") as string;
                if ((v != null || wantRun) && (v == null || !SamePath(v.Trim().Trim('"'), InstallExe)))
                {
                    k.SetValue("TaeTools", "\"" + InstallExe + "\"");
                    Log("자동 실행을 지금 판으로: " + (v ?? "(없음)") + " → " + InstallExe);
                }
                k.DeleteValue("QuickFind", false); k.DeleteValue("TaePlan", false);
            }
            if (File.Exists(LegacyExe) && !SameFile(InstallExe, LegacyExe))
                try { File.Copy(InstallExe, LegacyExe, true); Log("예전 설치 자리를 지금 판으로 채움"); } catch { }
        }

        static object Shortcut(string lnk)
        {
            Type t = Type.GetTypeFromProgID("WScript.Shell");
            object sh = Activator.CreateInstance(t);
            return t.InvokeMember("CreateShortcut", BindingFlags.InvokeMethod, null, sh, new object[] { lnk });
        }
        static string LnkTarget(string lnk)
        {
            var sc = Shortcut(lnk);
            return sc.GetType().InvokeMember("TargetPath", BindingFlags.GetProperty, null, sc, null) as string;
        }
        static void Retarget(string lnk, string target)
        {
            var sc = Shortcut(lnk); Type st = sc.GetType();
            st.InvokeMember("TargetPath", BindingFlags.SetProperty, null, sc, new object[] { target });
            st.InvokeMember("WorkingDirectory", BindingFlags.SetProperty, null, sc, new object[] { Path.GetDirectoryName(target) });
            st.InvokeMember("IconLocation", BindingFlags.SetProperty, null, sc, new object[] { target + ",0" });
            st.InvokeMember("Save", BindingFlags.InvokeMethod, null, sc, null);
        }

        /// <summary>설치 · 새 판 기록 — %LOCALAPPDATA%\TaeTools\update.log</summary>
        public static void Log(string line)
        {
            try
            {
                Directory.CreateDirectory(Host.DataDir);
                string f = Path.Combine(Host.DataDir, "update.log");
                try { if (File.Exists(f) && new FileInfo(f).Length > 200000) File.Delete(f); } catch { }
                File.AppendAllText(f, DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss") + " v" + Host.Version + " " + line + "\r\n", Encoding.UTF8);
            }
            catch { }
        }

        static bool autoStartChoice;
        static int errorShown;

        public static void LogError(Exception ex) { LogError(ex, true); }
        public static void LogError(Exception ex, bool show)
        {
            try
            {
                Directory.CreateDirectory(Host.DataDir);
                File.AppendAllText(Path.Combine(Host.DataDir, "error.log"), DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss") + " v" + Host.Version + "\r\n" + ex + "\r\n\r\n", Encoding.UTF8);
            }
            catch { }
            if (show && Interlocked.Exchange(ref errorShown, 1) == 0)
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
            int lawFail = LawTest(outFile + ".law.txt");
            int b = TaePlan.Program.SelfTest(outFile + ".plan.txt");
            var sb = new StringBuilder();
            sb.AppendLine("find: " + (a == 0 ? "ALL PASS" : "FAIL"));
            sb.AppendLine("plan: " + (b == 0 ? "ALL PASS" : "FAIL"));
            sb.AppendLine("law: " + (lawFail == 0 ? "ALL PASS" : "FAIL " + lawFail));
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
            return a == 0 && b == 0 && lawFail == 0 ? 0 : 1;
        }

        /// <summary>법령 찾기: 이름 · 약칭 · 조문을 알아보는지</summary>
        static int LawTest(string outFile)
        {
            var sb = new StringBuilder(); int fail = 0;
            var none = new List<string[]>();
            Action<bool, string> check = (ok, name) => { sb.AppendLine((ok ? "PASS " : "FAIL ") + name); if (!ok) fail++; };
            Func<string, LawRow> first = q => LawBook.Rows(q, none, none)[0];
            Func<string, string, string> url = (n, j) => LawBook.LawUrl(n, j);
            check(first("소방시설법 12조").Url == url("소방시설 설치 및 관리에 관한 법률", "제12조"), "약칭 + 조: 소방시설법 12조");
            check(first("소방시설법 시행령 15조의2").Url == url("소방시설 설치 및 관리에 관한 법률 시행령", "제15조의2"), "시행령 + 조의2");
            check(first("소방시설법령 제15조").Url == url("소방시설 설치 및 관리에 관한 법률 시행령", "제15조"), "약칭령");
            check(first("청탁금지법 10조").Url == url("부정청탁 및 금품등 수수의 금지에 관한 법률", "제10조"), "청탁금지법 10조");
            check(first("드론법").Url == url("드론 활용의 촉진 및 기반조성에 관한 법률", null), "드론법");
            check(first("드론법 시행규칙").Url == url("드론 활용의 촉진 및 기반조성에 관한 법률 시행규칙", null), "드론법 시행규칙");
            check(first("항공안전법 제 127 조").Url == url("항공안전법", "제127조"), "띄어 쓴 제 127 조");
            check(first("소방 기본법 16조 의 2 1항").Url == url("소방기본법", "제16조의2"), "띄어쓰기 · 항 무시");
            check(first("119구조구급에 관한 법률 3조").Url == url("119구조ㆍ구급에 관한 법률", "제3조"), "가운뎃점 없이");
            check(first("구조구급법").Url == url("119구조ㆍ구급에 관한 법률", null), "구조구급법");
            check(first("현장지휘").Url == url("긴급구조대응활동 및 현장지휘에 관한 규칙", null), "현장지휘 → 규칙");
            var r = LawBook.Rows("외부강의", none, none);
            check(r[0].Kind == "name" && r[1].Kind == "body" && r[1].Url == LawBook.BodySearchUrl("외부강의"), "모르는 낱말 → 이름 · 조문 내용 검색");
            r = LawBook.Rows("건축법 11조", none, none);
            check(r[0].Kind == "guess" && r[0].Url == url("건축법", "제11조"), "목록에 없는 법 + 조 → 그 이름으로 열기");
            r = LawBook.Rows("", none, none);
            check(r[0].Kind == "head" && r.Count(x => x.Kind == "law") == LawBook.All.Count, "빈 칸 → 법령 목록 전부");
            r = LawBook.Rows("", new List<string[]> { new[] { "즐찾", LawBook.Base + "법령/a" } }, none);
            check(r[0].Title == "즐겨찾기" && r[1].Title == "즐찾", "즐겨찾기 맨 위");
            check(LawBook.LawUrl("소방기본법", "제16조의2") == "https://www.law.go.kr/법령/%EC%86%8C%EB%B0%A9%EA%B8%B0%EB%B3%B8%EB%B2%95/%EC%A0%9C16%EC%A1%B0%EC%9D%982", "주소 모양");
            check(LawBook.All.Select(l => l.Name).Distinct().Count() == LawBook.All.Count, "법령 이름 겹침 없음");
            // 조문 받아 오기(3.10~): 국가법령정보센터 본문 HTML 모양(2026-12-18 실제 응답에서 줄인 것)
            string jn, jj;
            check(LawText.SplitUrl(url("소방시설 설치 및 관리에 관한 법률", "제12조의2"), out jn, out jj) && jn == "소방시설 설치 및 관리에 관한 법률" && jj == "제12조의2", "주소 → 법령 이름 · 조");
            check(LawText.SplitUrl(url("드론법", null), out jn, out jj) && jn == "드론법" && jj == null, "주소(조 없음) → 이름");
            int no, sub;
            check(LawText.ParseJo("제16조의2", out no, out sub) && no == 16 && sub == 2 && !LawText.ParseJo(null, out no, out sub), "조 번호 읽기");
            string page = "<html><title>소방시설 설치 및 관리에 관한 법률 &gt; 법령 &gt; 본문 | 국가법령정보센터</title>"
                + "<input type=\"hidden\" id=\"frm_lsiSeq\" name=\"lsiSeq\" value=\"236977\" /><input type=\"hidden\" id=\"frm_efYd\" name=\"efYd\" value=\"20241201\" />"
                + "<input type=\"hidden\" id=\"frm_ancYnChk \" name=\"ancYnChk\" value=\"0\" /><input type=\"hidden\" id=\"frm_nwJoYnInfo\" name=\"nwJoYnInfo\" value=\"Y\" />"
                + "<input type=\"hidden\" name=\"chrClsCd\" value=\"010202\" /></html>";
            string body = "<div>[시행 2024. 12. 1.] [법률 제18522호, 2021. 11. 30., 전부개정]</div>"
                + "<a name=\"pjuk:1\" id=\"pjuk:1\"></a><div class=\"pgroup\"><p class=\"gtit\" data-x=\"1\">   제1장 총칙 </p></div>"
                + "<a name=\"J1:0\" id=\"J1:0\"></a><div class=\"pgroup\"><ul class=\"lawico01\"><li><a href=\"#AJAX\"><img alt=\"연혁\"/> 연혁</a></li></ul>"
                + "<div class=\"lawcon\"><p class=\"pty1_p4\"><input name=\"joNoList\" id=\"Y000100\" type=\"checkbox\" value=\"1\" /> <span class=\"bl\"><label for=\"Y000100\"> 제1조(목적) </label> </span> 이 법은 <a class=\"link\" href=\"javascript:;\">「소방기본법」</a>에 따른다. </p><p></p></div></div>"
                + "<a name=\"pjuk:2\" id=\"pjuk:2\"></a><div class=\"pgroup\"><p class=\"gtit\">제2장 소방시설등의 설치ㆍ관리 및 방염</p></div>"
                + "<a name=\"pjuk:3\" id=\"pjuk:3\"></a><div class=\"pgroup\"><p class=\"gtit\">제1절 건축허가등의 동의 등</p></div>"
                + "<a name=\"J12:0\" id=\"J12:0\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p4\"><span class=\"bl\"><label for=\"Y001200\"> 제12조(특정소방대상물에 설치하는 소방시설의 관리 등) </label></span> ① 특정소방대상물의 관계인은 설치ㆍ관리하여야 한다. </p>"
                + "<p class=\"pty1_de2_1\">② 소방본부장이나 소방서장은 &lt;개정 2023. 1. 3.&gt; 명할 수 있다.</p><p class=\"pty1_de3\">1. 첫째</p>"
                + "<div class=\"rule_area\"><div class=\"btn_rule\"><a><img title=\"위임행정규칙\"/>위임행정규칙</a></div></div><p></p></div></div>"
                + "<a name=\"J12:2\" id=\"J12:2\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p><span class=\"bl\"><label for=\"Y001202\"> 제12조의2(둘) </label></span> 본문&nbsp;둘</p></div></div>"
                + "<!-- 부칙 영역 끝 --><div id=\"arDivArea\"><a name=\"arArea\"></a><a name=\"J9476443\" id=\"J9476443\"></a><p class=\"pty3_dep1\"><span class=\"bl\">제1조(시행일)</span> 부칙 글</p></div>";
            var fd = LawText.Fields(page);
            check(fd != null && fd["lsiSeq"] == "236977" && fd["efYd"] == "20241201" && fd["ancYnChk"] == "0" && fd["chrClsCd"] == "010202", "본문 받을 값 읽기");
            check(LawText.Fields("<title>법제처 국가법령정보센터</title>") == null, "없는 법령 화면 → 찾지 못함");
            var pd = LawText.Parse(body);
            check(pd.Arts.Count == 3, "조문 3개(부칙 빼고) (got " + pd.Arts.Count + ")");
            check(pd.Info == "[시행 2024. 12. 1.] [법률 제18522호, 2021. 11. 30., 전부개정]", "시행 정보 (got «" + pd.Info + "»)");
            var a12 = pd.Arts.Count > 1 ? pd.Arts[1] : new LawArticle();
            check(a12.Jo == "제12조" && a12.Title == "제12조(특정소방대상물에 설치하는 소방시설의 관리 등)", "조 제목 (got «" + a12.Title + "»)");
            check(a12.Body == "① 특정소방대상물의 관계인은 설치ㆍ관리하여야 한다.\n② 소방본부장이나 소방서장은 <개정 2023. 1. 3.> 명할 수 있다.\n1. 첫째", "조 본문 · 위임행정규칙 단추 빼기 (got «" + a12.Body.Replace("\n", "⏎") + "»)");
            check(a12.Chapter == "제2장 소방시설등의 설치ㆍ관리 및 방염 · 제1절 건축허가등의 동의 등", "장 · 절 (got «" + a12.Chapter + "»)");
            check(pd.Arts[0].Body == "이 법은 「소방기본법」에 따른다." && pd.Arts[0].Chapter == "제1장 총칙", "제1조 본문 · 연혁 단추 빼기 (got «" + pd.Arts[0].Body + "»)");
            check(pd.Arts.Count > 2 && pd.Arts[2].Jo == "제12조의2" && pd.Arts[2].Body == "본문 둘" && pd.Find(12, 2) == 2, "제12조의2 · &nbsp;");
            // 받아 오기 흐름(인터넷 대신 흉내): 화면 → 본문, 저장본, 받지 못할 때 저장본, 없는 법령
            string keepDir = LawText.CacheDir;
            LawText.CacheDir = Path.Combine(Path.GetTempPath(), "taelaw-test-" + Guid.NewGuid().ToString("N").Substring(0, 8));
            int calls = 0; string posted = null; bool down = false;
            LawText.HttpHook = (u, post, refr) =>
            {
                calls++;
                if (down) throw new System.Net.WebException("끊김");
                if (post == null) return u.Contains(Uri.EscapeDataString("없는법")) ? "<title>법제처 국가법령정보센터</title>" : page;
                posted = post + "|" + refr; return body;
            };
            try
            {
                string err;
                var d1 = LawText.Load("소방시설법", false, out err);
                check(d1 != null && d1.Arts.Count == 3 && d1.Name == "소방시설 설치 및 관리에 관한 법률" && !d1.Stale, "받아 오기 (err " + err + ")");
                check(posted != null && posted.StartsWith("lsiSeq=236977&efYd=20241201&efYn=Y&chrClsCd=010202&nwJoYnInfo=Y&ancYnChk=0&netPrivateYn=N|https://www.law.go.kr/법령/"), "보내는 값 (got «" + posted + "»)");
                int c1 = calls;
                var d2 = LawText.Load("소방시설법", false, out err);
                check(d2 == d1 && calls == c1, "두 번째는 다시 받지 않음");
                down = true;
                var d3 = LawText.Load("소방시설법", true, out err);
                check(d3 != null && d3.Stale && d3.Arts.Count == 3, "인터넷이 끊기면 저장본");
                var d4 = LawText.Load("청탁금지법", false, out err);
                check(d4 == null && err != null && err != "notfound", "저장본도 없으면 받지 못함 (err " + err + ")");
                down = false;
                var d5 = LawText.Load("없는법", false, out err);
                check(d5 == null && err == "notfound", "없는 법령 → notfound");
                check(LawText.CopyText(d1, d1.Arts[1]).StartsWith("「소방시설 설치 및 관리에 관한 법률」 제12조(특정소방대상물에 설치하는 소방시설의 관리 등)\n① "), "복사 글 모양");
            }
            finally { LawText.HttpHook = null; try { Directory.Delete(LawText.CacheDir, true); } catch { } LawText.CacheDir = keepDir; }
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            Console.Write(sb.ToString());
            return fail;
        }
    }
}
