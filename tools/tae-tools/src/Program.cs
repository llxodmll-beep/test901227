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
[assembly: AssemblyDescription("센터 로고 단추 하나에서 파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기")]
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
        // 3.15~ 지킴이: 로고 단추 프로그램이 저절로 꺼지면(오류 · 새 판 바꾸기 실패 · 강제 종료) 다시 켠다. 끝내기를 누르면 같이 끝난다
        const string GuardMutex = "Local\\TaeTools_Guard_v1";
        const string GuardQuit = "Local\\TaeTools_GuardQuit_v1";
        public const string GuardName = "TaeToolsGuard";
        public static string GuardExe { get { return Path.Combine(Path.GetDirectoryName(InstallExe), GuardName + ".exe"); } }
        /// <summary>설치 자리(3.8~). 예전 판은 이 자리를 모르므로 덮어쓰지 못한다</summary>
        public static readonly string InstallExe = Path.Combine(Path.Combine(Host.DataDir, "app"), "TaeTools.exe");
        /// <summary>3.7 까지의 설치 자리 — 예전 바로가기가 가리킬 수 있어 지금 판으로 채워 둔다</summary>
        static readonly string LegacyExe = Path.Combine(Host.DataDir, "TaeTools.exe");
        public static readonly Version MyVersion = new Version(Host.Version + ".0.0");

        [STAThread]
        static int Main(string[] args)
        {
            if (args.Length >= 3 && args[0] == "--selftest") return SelfTest(args[1], args[2]);
            if (args.Contains("--guard")) return GuardMain();
            if (args.Contains("--quit")) { StopGuard("--quit"); foreach (var n in new[] { QuitEvent, QuitOld }) try { using (var q = EventWaitHandle.OpenExisting(n)) q.Set(); } catch { } return 0; }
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
            string findText = null;
            int fi = Array.IndexOf(args, "--find");
            if (fi >= 0) findText = fi + 1 < args.Length && !args[fi + 1].StartsWith("--") ? args[fi + 1] : "";
            string open = lawText != null ? "law" : quickText != null ? "quick" : findText != null ? "find" : args.Contains("--overdue") ? "overdue" : args.Contains("--glance") ? "glance" : args.Contains("--kit") ? "kit" : args.Contains("--expand") ? "expand" : args.Contains("--send") ? "send" : args.Contains("--week") ? "week" : args.Contains("--cal") ? "cal" : args.Contains("--edit") ? "edit" : args.Contains("--setup") ? "setup" : args.Contains("--jump") ? "jump" : null;

            int lvi = Array.IndexOf(args, "--lawlive");     // 점검용: 국가법령정보센터 이름 검색을 실제로 돌려 결과를 찍음
            if (lvi >= 0 && lvi + 1 < args.Length)
            {
                string lerr; var lh = LawLive.Search(args[lvi + 1], out lerr);
                var o = new StringBuilder();
                o.AppendLine(lh == null ? "LAWLIVE fail " + lerr : "LAWLIVE ok n=" + lh.Count + " " + args[lvi + 1]);
                if (lh != null) foreach (var h in lh.Take(15)) o.AppendLine("  " + h.Cat + " | " + h.Name + " | " + h.Kind + " | " + h.Org + " | " + h.Seq);
                string lf = Array.IndexOf(args, "--out") >= 0 ? args[Array.IndexOf(args, "--out") + 1] : null;
                if (lf != null) File.WriteAllText(lf, o.ToString(), new UTF8Encoding(false)); else Console.Write(o.ToString());
                return lh == null ? 1 : 0;
            }
            int di = Array.IndexOf(args, "--lawdump");     // 점검용: 법령 하나를 실제로 받아 조문 수 · 한 조를 글로 찍음
            if (di >= 0 && di + 1 < args.Length)
            {
                string derr, dn0 = args[di + 1];
                bool drule = dn0.StartsWith("rule:");          // rule:<행정규칙 이름>
                if (drule) dn0 = dn0.Substring(5);
                var drb = drule ? RuleBook.Find(dn0) : null;
                var dd = LawText.Load(drule ? "rule" : "law", dn0, null, null, drb != null ? drb.Seq : null, args.Contains("--fresh"), out derr);
                var o = new StringBuilder();
                if (dd == null) o.AppendLine("LAWDUMP fail " + derr);
                else
                {
                    o.AppendLine("LAWDUMP ok " + dd.Name + " | " + dd.Info + " | n=" + dd.Arts.Count + (dd.Stale ? " stale" : ""));
                    int dn, ds; int ix = di + 2 < args.Length && LawText.ParseJo(args[di + 2], out dn, out ds) ? dd.Find(dn, ds) : 0;
                    if (ix >= 0 && ix < dd.Arts.Count) o.AppendLine("[" + dd.Arts[ix].Chapter + "]\n" + LawText.CopyText(dd, dd.Arts[ix]));
                    else o.AppendLine("no such jo");
                    o.AppendLine("BYL n=" + dd.Byl.Count + (dd.Byl.Count > 0 ? " | " + string.Join(" | ", dd.Byl.Take(3).Select(x => x.Title + (x.Pdf != null ? " [pdf]" : "") + (x.Hwp != null ? " [hwp]" : "")).ToArray()) : ""));
                    if (args.Contains("--byl") && dd.Byl.Count > 0)
                    {
                        string berr; var bp = LawText.SaveAttach(dd, dd.Byl[0], false, out berr);
                        o.AppendLine(bp == null ? "BYLGET fail " + berr : "BYLGET ok " + Path.GetExtension(bp) + " " + new FileInfo(bp).Length);
                    }
                    if (args.Contains("--rel") && ix >= 0 && ix < dd.Arts.Count && !drule)
                    {
                        var names = LawRel.Family(dd.Name); int lv = LawRel.Level(dd.Name);
                        var docs = new LawDoc[3]; docs[lv] = dd;
                        for (int i = 0; i < 3; i++) if (i != lv) { string e3; docs[i] = LawText.Load("law", names[i], null, null, null, false, out e3); }
                        var hits = LawRel.Find(docs, lv, dd.Arts[ix]);
                        o.AppendLine("REL fam=" + string.Join(",", docs.Select(x => x == null ? "-" : x.Arts.Count.ToString()).ToArray()) + " n=" + hits.Count);
                        foreach (var hh in hits) o.AppendLine("  " + LawRel.LevelName[hh.Level] + " " + hh.Art.Title);
                    }
                }
                string of = Array.IndexOf(args, "--out") >= 0 ? args[Array.IndexOf(args, "--out") + 1] : null;
                if (of != null) File.WriteAllText(of, o.ToString(), new UTF8Encoding(false)); else Console.Write(o.ToString());
                return dd == null ? 1 : 0;
            }
            if (args.Length >= 3 && args[0] == "--filtertest")
            {
                // 시험용: 윈도우 검색 필터로 문서 안 글을 여러 번 읽어 본다(메모리가 깨지면 프로그램이 강제로 꺼짐)
                int times = int.Parse(args[1]); var o = new StringBuilder();
                for (int a2 = 2; a2 < args.Length; a2++)
                {
                    int len = -1;
                    for (int k = 0; k < times; k++) { var t = QuickFind.ContentText.ReadWithFilter(args[a2], 200000); len = t == null ? -1 : t.Length; }
                    o.AppendLine("FILTERTEST " + Path.GetFileName(args[a2]) + " chars=" + len);
                }
                GC.Collect(); GC.WaitForPendingFinalizers();
                o.AppendLine("FILTERTEST done");
                Console.Write(o.ToString());
                try { File.WriteAllText(Path.Combine(Path.GetTempPath(), "filtertest.txt"), o.ToString(), new UTF8Encoding(false)); } catch { }
                return 0;
            }
            try { QuickFind.Native.SetProcessDPIAware(); } catch { }
            Application.SetUnhandledExceptionMode(UnhandledExceptionMode.CatchException);
            Application.ThreadException += (s, e) => { LogError(e.Exception); AfterUiError(); };
            // 화면 쪽이 아닌 스레드의 오류: 예전에는 오류 창 → [확인] 뒤 프로그램이 꺼져 단추가 사라졌다(2026-12-23).
            // 이제는 창을 띄우지 않고 적어만 둔다. 설정 파일(legacyUnhandledExceptionPolicy)이 있으면 프로그램은 그대로 돌고,
            // 그래도 꺼지는 경우라면 바로 다시 켠다.
            AppDomain.CurrentDomain.UnhandledException += (s, e) =>
            {
                LogError(e.ExceptionObject as Exception ?? new Exception("알 수 없는 오류"), false);
                if (e.IsTerminating && !args.Contains("--demo") && !args.Contains("--guard")) Revive();
            };
            QuickFind.Bg.Report = (n, ex) => LogError(new Exception("뒤에서 도는 일(" + n + ")에서 오류 — 계속 돌아감", ex), false);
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
                if (!created && args.Contains("--revived"))
                {
                    // 오류로 꺼지는 중인 판이 아직 자리를 쥐고 있음 → 놓을 때까지 기다린다
                    try { created = mutex.WaitOne(20000); } catch (AbandonedMutexException) { created = true; }
                }
                if (!created)
                {
                    try { using (var ev = EventWaitHandle.OpenExisting(ShowEvent)) ev.Set(); } catch { }
                    return 0;
                }
                if (!demo && SamePath(me, InstallExe)) { WriteConfig(InstallExe); try { Heal(); } catch (Exception ex) { LogError(ex, false); } }
                CloseOldApps();
                var show = new EventWaitHandle(false, EventResetMode.AutoReset, ShowEvent);
                var quit = new EventWaitHandle(false, EventResetMode.AutoReset, QuitEvent);
                var host = new Host(demo, query);
                var th = new Thread(QuickFind.Bg.Safe("signals", () =>
                {
                    var hs = new WaitHandle[] { show, quit };
                    while (true)
                    {
                        int w = WaitHandle.WaitAny(hs);
                        if (w == 0) host.Post(() => host.Dock.SetExpanded(true));
                        else { Log("끝내기 신호를 받아 끝냄"); host.Post(() => host.Quit()); return; }
                    }
                }));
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
                            if (open == "find") host.Plan.OpenFind(findText);
                            if (open == "overdue") host.Plan.OpenOverdue();
                            if (open == "glance") host.Plan.OpenGlance();
                            if (open == "kit") host.Plan.DemoKit(new DateTime(2027, 3, 2));
                            if (open == "setup") { float k; using (var g = System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f; using (var f = new TaePlan.SetupForm(host.Plan, k)) f.ShowDialog(); }
                        }
                    };
                    t.Start();
                }
                if (!demo && SamePath(me, InstallExe)) { Updater.Start(host); RenameShortcut(); try { StartGuard(); } catch (Exception ex) { Log("지킴이 켜기 실패: " + ex.Message); } }
                if (args.Contains("--revived"))
                {
                    var tr = new System.Windows.Forms.Timer { Interval = 2500 };
                    tr.Tick += (s, e) => { tr.Stop(); try { TaePlan.Toast.Show(host.Plan, Host.Title + "를 다시 켰습니다", "잠깐 오류로 꺼졌다가 저절로 다시 켜졌습니다. 하던 일은 그대로 쓰시면 됩니다.", System.Drawing.Color.FromArgb(61, 147, 224), null); } catch { } };
                    tr.Start();
                }
                if (args.Contains("--crashtest"))
                {
                    // 시험용: 감싸지 않은 뒤쪽 스레드에서 오류를 내 본다(프로그램이 꺼지지 않아야 함)
                    var tc = new System.Windows.Forms.Timer { Interval = 4000 };
                    tc.Tick += (s, e) => { tc.Stop(); var bt = new Thread(() => { throw new InvalidOperationException("crashtest background"); }); bt.IsBackground = true; bt.Start(); };
                    tc.Start();
                }
                if (args.Contains("--crashtest-ui"))
                {
                    // 시험용: 화면 쪽에서 오류를 내 본다(오류 창 없이, 단추가 그대로 남아야 함)
                    var tu = new System.Windows.Forms.Timer { Interval = 4000 };
                    tu.Tick += (s, e) => { tu.Stop(); throw new InvalidOperationException("crashtest ui"); };
                    tu.Start();
                }
                if (args.Contains("--offscreen")) { var to = new System.Windows.Forms.Timer { Interval = 3000 }; to.Tick += (s, e) => { to.Stop(); host.Dock.PushOffscreen(); }; to.Start(); }
                if (updated)
                {
                    var tt = new System.Windows.Forms.Timer { Interval = 2500 };
                    tt.Tick += (s, e) => { tt.Stop(); try { TaePlan.Toast.Show(host.Plan, "새 판 " + Host.Version + " 로 바꿨습니다", "TAE 업무 도구가 저절로 최신 판이 되었습니다.", System.Drawing.Color.FromArgb(61, 147, 224), null); } catch { } };
                    tt.Start();
                }
                AppDomain.CurrentDomain.ProcessExit += (s, e) => { if (!quitLogged) Log("프로그램 끝남 (코드 " + Environment.ExitCode + ")"); };
                Application.Run(host);
                quitLogged = true; Log("프로그램 끝남 (보통 끝내기)");
                GC.KeepAlive(mutex);
            }
            return 0;
        }

        /// <summary>화면 쪽 오류 뒤: 단추가 보이는지 다시 맞추고, 단추 창이 망가졌으면 새로 켠다(2026-12-24)</summary>
        static void AfterUiError()
        {
            var h = Host.Current;
            if (h == null) return;
            h.Post(() =>
            {
                try
                {
                    var d = h.Dock;
                    if (d == null || d.IsDisposed || !d.IsHandleCreated) { Log("오류 뒤 단추 창이 없어 다시 켬"); Revive(); Environment.Exit(3); return; }
                    d.Heal("error");
                    Log("화면 쪽 오류 뒤 단추 다시 맞춤 (보임=" + d.Visible + ")");
                }
                catch (Exception ex) { LogError(ex, false); }
            });
        }

        static volatile bool quitLogged;
        static int revivedOnce;
        /// <summary>오류로 꺼지기 직전: 설치된 판을 바로 다시 켠다(새 판은 이 판이 자리를 놓을 때까지 기다림)</summary>
        static void Revive()
        {
            if (Interlocked.Exchange(ref revivedOnce, 1) == 1) return;
            try
            {
                string exe = File.Exists(InstallExe) ? InstallExe : Application.ExecutablePath;
                Log("오류로 꺼지는 중 — 바로 다시 켬");
                Start(exe, "--revived");
            }
            catch { }
        }

        const string Cfg = "<?xml version=\"1.0\" encoding=\"utf-8\"?>\r\n<configuration>\r\n  <runtime>\r\n    <legacyUnhandledExceptionPolicy enabled=\"1\" />\r\n  </runtime>\r\n</configuration>\r\n";
        /// <summary>exe 옆 설정 파일: 뒤쪽 스레드 오류가 프로그램 전체를 끄지 않게(다음에 켤 때부터 적용)</summary>
        static void WriteConfig(string exe)
        {
            try
            {
                string f = exe + ".config";
                if (File.Exists(f) && File.ReadAllText(f) == Cfg) return;
                File.WriteAllText(f, Cfg, new UTF8Encoding(false));
            }
            catch { }
        }

        /// <summary>끝내기(사용자가 고름): 지킴이도 끝내 다시 켜지 않게</summary>
        public static void StopGuard(string why)
        {
            try { using (var q = EventWaitHandle.OpenExisting(GuardQuit)) q.Set(); } catch { }
            Log("지킴이 끝냄 (" + why + ")");
        }

        /// <summary>단추 프로그램이 켜질 때: 켜져 있는 지킴이(예전 판일 수 있음)를 끝내고 지금 판으로 새로 켠다</summary>
        static void StartGuard()
        {
            try { using (var q = EventWaitHandle.OpenExisting(GuardQuit)) q.Set(); } catch { }
            for (int i = 0; i < 60; i++) { try { using (Mutex.OpenExisting(GuardMutex)) { } } catch { break; } Thread.Sleep(100); }
            string g = GuardExe;
            if (!File.Exists(g) || !SameFile(InstallExe, g))
            {
                Exception last = null;
                for (int i = 0; i < 10; i++) { try { File.Copy(InstallExe, g, true); last = null; break; } catch (Exception ex) { last = ex; Thread.Sleep(200); } }
                if (last != null && !File.Exists(g)) throw last;
            }
            WriteConfig(g);
            Process.Start(new ProcessStartInfo(g, "--guard") { UseShellExecute = false, CreateNoWindow = true, WorkingDirectory = Path.GetDirectoryName(g) });
        }

        /// <summary>지킴이: 창 없이 돌며 1초마다 단추 프로그램이 켜져 있는지 본다.
        /// 꺼진 채 20초(새 판으로 바꾸는 중이면 90초)가 지나면 다시 켠다. 10분에 3번 넘게 다시 켜야 하면(켜자마자 꺼짐) 그만둔다.
        /// 윈도우를 끄거나 로그아웃할 때 · 끝내기를 눌렀을 때는 다시 켜지 않는다.</summary>
        static int GuardMain()
        {
            bool mine;
            using (var gm = new Mutex(true, GuardMutex, out mine))
            {
                if (!mine) return 0;
                var quit = new EventWaitHandle(false, EventResetMode.ManualReset, GuardQuit);
                quit.Reset();
                bool ending = false;
                Microsoft.Win32.SystemEvents.SessionEnding += (s, e) => { ending = true; };
                var revived = new List<DateTime>();
                DateTime? goneSince = null;
                var ctx = new ApplicationContext();
                var tm = new System.Windows.Forms.Timer { Interval = 1000 };
                tm.Tick += (s, e) =>
                {
                    if (quit.WaitOne(0) || ending || Environment.HasShutdownStarted) { tm.Stop(); ctx.ExitThread(); return; }
                    bool alive; try { using (Mutex.OpenExisting(MutexName)) { } alive = true; } catch { alive = false; }
                    if (alive) { goneSince = null; return; }
                    if (goneSince == null) { goneSince = DateTime.Now; return; }
                    double wait = Updating() ? 90 : 20;
                    if ((DateTime.Now - goneSince.Value).TotalSeconds < wait) return;
                    revived.RemoveAll(d => (DateTime.Now - d).TotalMinutes > 10);
                    if (revived.Count >= 3) { Log("지킴이: 켜자마자 꺼지는 일이 되풀이되어 그만둠"); tm.Stop(); ctx.ExitThread(); return; }
                    if (!File.Exists(InstallExe)) { tm.Stop(); ctx.ExitThread(); return; }
                    revived.Add(DateTime.Now); goneSince = null;
                    Log("지킴이: 단추 프로그램이 꺼져 있어 다시 켬");
                    try { Start(InstallExe, "--revived"); } catch (Exception ex) { Log("지킴이: 다시 켜기 실패 " + ex.Message); }
                };
                tm.Start();
                Application.Run(ctx);
                GC.KeepAlive(gm);
            }
            return 0;
        }

        /// <summary>새 판으로 바꾸는 중인가(2분 안에 바꾸기를 시작함)</summary>
        static bool Updating()
        {
            try { var f = Path.Combine(Host.DataDir, "updating.flag"); return File.Exists(f) && (DateTime.Now - File.GetLastWriteTime(f)).TotalMinutes < 2; } catch { return false; }
        }
        public static void MarkUpdating() { try { File.WriteAllText(Path.Combine(Host.DataDir, "updating.flag"), DateTime.Now.ToString("o")); } catch { } }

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
                    if (p.ProcessName.Equals(GuardName, StringComparison.OrdinalIgnoreCase)) continue;   // 지킴이는 단추 프로그램이 아님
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
                    "「" + Host.Title + "」(TAE DESK)를 이 컴퓨터에 설치합니다.\n\n" +
                    "· 화면에 센터 로고 단추가 뜹니다. 누르면 「파일 찾기」 · 「업무 달력」 · 「파일 주고받기」 · 「법령 찾기」 단추가 펼쳐집니다.\n" +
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
                WriteConfig(InstallExe);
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
            if (already && !silent) MessageBox.Show("새 판(" + Host.Version + ")으로 바꿨습니다. 화면의 로고 단추를 누르면 파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기가 펼쳐집니다.\n\n앞으로 새 판은 저절로 바뀝니다.", Host.Title);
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
            {
                // 막는 창([확인] 단추)은 띄우지 않는다 — 잠깐 뜨는 알림만. 단추 프로그램이 아직 안 떴으면(지킴이 · 설치 중) 적어만 둔다
                try
                {
                    var h = Host.Current;
                    if (h != null) h.Post(() => { try { TaePlan.Toast.Show(h.Plan, "작은 오류가 있었지만 계속 쓸 수 있습니다", "내용은 " + Path.Combine(Host.DataDir, "error.log") + " 에 적어 두었습니다.", System.Drawing.Color.FromArgb(224, 123, 46), null); } catch { } });
                }
                catch { }
            }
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

        /// <summary>이름 바꿈(3.18 · 태데스크): 바탕화면에 예전 이름 바로가기가 있으면 새 이름으로 바꾼다</summary>
        static void RenameShortcut()
        {
            try
            {
                string desk = Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory);
                string old = Path.Combine(desk, Host.OldTitle + ".lnk");
                if (!File.Exists(old)) return;
                MakeDesktopShortcut(InstallExe);
                if (File.Exists(Path.Combine(desk, Host.Title + ".lnk"))) { File.Delete(old); Log("바탕화면 바로가기 이름을 " + Host.Title + " 로 바꿈"); }
            }
            catch (Exception ex) { Log("바로가기 이름 바꾸기 실패: " + ex.Message); }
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
            st.InvokeMember("Description", BindingFlags.SetProperty, null, sc, new object[] { "태데스크 — 파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기" });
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

        /// <summary>별표 · 서식, 시행령 · 시행규칙 함께 보기(3.12~)</summary>
        static void FindWordTest(Action<bool, string> check)
        {
            // 조문 창 낱말 찾기(3.13): 띄어쓰기 · 줄바꿈 · 대소문자 무시
            var m = LawFind.Matches("외부 강의등의 사례금을 받는", LawFind.Norm("외부강의"));
            check(m.Count == 1 && m[0][0] == 0 && m[0][1] == 5, "찾기: 「외부강의」 = 「외부 강의」");
            m = LawFind.Matches("외부강의등의 사례금\n사례\n금", LawFind.Norm("사례 금"));
            check(m.Count == 2 && m[0][0] == 7 && m[0][1] == 3 && m[1][1] == 4, "찾기: 「사례 금」 두 곳(줄바꿈 건너 포함)");
            m = LawFind.Matches("NFPC 101 · nfpc101", LawFind.Norm("nfpc 101"));
            check(m.Count == 2, "찾기: 대소문자 무시");
            check(LawFind.Matches("aaaa", "aa").Count == 2 && LawFind.Matches("가나다", "").Count == 0 && LawFind.Matches("", "가").Count == 0 && LawFind.Matches("가", "가나").Count == 0, "찾기: 겹치지 않게 · 빈 말");
        }

        static void RelTest(Action<bool, string> check)
        {
            // 법령 본문 끝의 별표 모양(2026-12-19 소방시설법 시행령 응답에서 줄인 것)
            string lawByl = "<a name=\"arArea\"></a><p>부칙</p><input type=\"hidden\" id=\"bylLnkDpYn\" value=\"0\" /><a name=\"byl\"></a><ul class=\"pconfile\">"
                + "<li><span class=\"pcf_cover \"><a name=\"J18481233\" id=\"J18481233\"></a><a class=\"blu\" onclick=\"bylInfoDiv('18481233');\" href=\"#AJAX\"><img alt=\"별표\" src=\"x.svg\" /></a><a class=\"blu\" onclick=\"bylInfoDiv('18481233');\" href=\"#AJAX\"> [별표 1] 소방시설(제3조 관련) </a>"
                + "<a href=\"flDownload.do?gubun=&amp;flSeq=169556541&amp;bylClsCd=110201\"> <img alt=\"HWP파일 다운로드\" src=\"h.svg\" /> </a><a href=\"flDownload.do?gubun=&amp;flSeq=169556543&amp;bylClsCd=110201\"> <img alt=\"PDF파일 다운로드\" src=\"p.svg\" /> </a><a href=\"flDownload.do?gubun=&amp;flSeq=1&amp;bylClsCd=110201\"> <img alt=\"점자파일 다운로드\" /> </a></span></li>"
                + "<li><span><a class=\"blu\" onclick=\"bylInfoDiv('18481234');\" href=\"#AJAX\"> [별표 4] 특정소방대상물의 관계인이 설치ㆍ관리해야 하는 소방시설(제11조 관련) </a><a href=\"flDownload.do?gubun=&amp;flSeq=2&amp;bylClsCd=110201\"> <img alt=\"PDF파일 다운로드\" /> </a></span></li>"
                + "<li><span><a class=\"blu\" onclick=\"bylInfoDiv('18481299');\" href=\"#AJAX\"> [별지 제1호서식] 신고서 </a><a href=\"flDownload.do?gubun=&amp;flSeq=3&amp;bylClsCd=120201\"> <img alt=\"HWP파일 다운로드\" /> </a></span></li></ul>";
            var by = LawText.ParseByl(lawByl);
            check(by.Count == 3 && by[0].Title == "[별표 1] 소방시설(제3조 관련)" && by[0].No == 1 && !by[0].IsForm
                && by[0].Pdf == "https://www.law.go.kr/LSW/flDownload.do?gubun=&flSeq=169556543&bylClsCd=110201" && by[0].Hwp.Contains("flSeq=169556541"), "별표 목록 읽기(법령) (got " + by.Count + " «" + (by.Count > 0 ? by[0].Title + "|" + by[0].Pdf : "") + "»)");
            check(by.Count == 3 && by[1].No == 4 && by[1].Hwp == null && by[1].Pdf != null && by[2].IsForm && by[2].Pdf == null && by[2].Hwp != null, "별표 4 · 서식(한글만)");
            string ruleByl = "<a name=\"byl\"></a><ul><li><a id=\"J3094481\"></a><a class=\"blu\" onclick=\"bylInfoDiv('3094481');\" href=\"#AJAX\"> <img name=\"bylbtns\" alt=\"펼침\" src=\"b.svg\" /> [별표 1] 현장대응부서(제8조제1호 관련) </a>"
                + "<drag id=\"dragsearch\"></drag> <a href=\"flDownload.do?flSeq=158512139&amp;flNm=x&amp;bylClsCd=200201\"> <img alt=\"HWP파일 다운로드\" /> </a><drag></drag> <a href=\"flDownload.do?flSeq=158512143&amp;flNm=x&amp;bylClsCd=200201\"> <img alt=\"PDF파일 다운로드\" /> </a></li></ul>";
            var rb = LawText.ParseByl(ruleByl);
            check(rb.Count == 1 && rb[0].Title == "[별표 1] 현장대응부서(제8조제1호 관련)" && rb[0].Pdf.EndsWith("flSeq=158512143&flNm=x&bylClsCd=200201"), "별표 목록 읽기(행정규칙)");
            check(LawText.ParseByl("<p>별표 없음</p>").Count == 0 && LawText.Parse(lawByl).Byl.Count == 3, "별표 없는 본문 · Parse 가 별표를 함께 담음");
            // 파일 받기: PDF 는 저장, 오류 화면(HTML)은 열지 않음
            var dd = new LawDoc { Name = "소방시설 설치 및 관리에 관한 법률 시행령" };
            try
            {
                LawText.BytesHook = u => System.Text.Encoding.ASCII.GetBytes("%PDF-1.4 test");
                string err; var path = LawText.SaveAttach(dd, by[0], false, out err);
                check(path != null && path.EndsWith(".pdf") && File.Exists(path) && Path.GetFileName(path).StartsWith("[별표 1] 소방시설(제3조 관련)"), "별표 PDF 받아 저장 (got «" + path + "» err " + err + ")");
                LawText.BytesHook = u => System.Text.Encoding.UTF8.GetBytes("<html>오류</html>");
                path = LawText.SaveAttach(dd, by[1], false, out err);
                check(path == null && err != null, "파일이 아닌 응답은 열지 않음");
                string got = null; LawText.BytesHook = u => { got = u; return new byte[] { 0xD0, 0xCF, 0x11, 0xE0, 0, 0, 0, 0, 0 }; };
                path = LawText.SaveAttach(dd, by[0], true, out err);
                check(path != null && path.EndsWith(".hwp") && got == by[0].Hwp, "한글 파일로 받기");
            }
            finally { LawText.BytesHook = null; }
            // 시행령 · 시행규칙 함께 보기
            Func<int, int, string, string, LawArticle> art = (no, sub, title, body) => new LawArticle { No = no, Sub = sub, Title = title, Body = body, Chapter = "" };
            var law = new LawDoc { Name = "가나법" }; law.Arts.Add(art(12, 0, "제12조(관리)", "본문")); law.Arts.Add(art(12, 2, "제12조의2(특례)", "본문"));
            var dec = new LawDoc { Name = "가나법 시행령" };
            dec.Arts.Add(art(11, 0, "제11조(소방시설)", "① 법 제12조제1항 전단에 따라 설치해야 하는 소방시설은 별표 4와 같다."));
            dec.Arts.Add(art(13, 0, "제13조(특례)", "법 제12조의2에 따른 특례는 다음과 같다."));
            dec.Arts.Add(art(14, 0, "제14조(다른 법)", "「건축법」 제12조 및 같은 법 제12조에 따른 것과 건축법 제12조"));
            var rul = new LawDoc { Name = "가나법 시행규칙" };
            rul.Arts.Add(art(5, 0, "제5조(서식)", "영 제11조에 따른 신고는 별지 제1호서식에 따른다."));
            rul.Arts.Add(art(6, 0, "제6조(직접)", "법 제 12 조에 따른 보고"));
            rul.Arts.Add(art(7, 0, "제7조(무관)", "영 제14조"));
            var docs = new[] { law, dec, rul };
            var h0 = LawRel.Find(docs, 0, law.Arts[0]);
            check(h0.Count == 3 && h0[0].Level == 1 && h0[0].Art.No == 11 && h0[1].Level == 2 && h0[1].Art.No == 5 && h0[2].Art.No == 6, "법 제12조 → 시행령 제11조 · 시행규칙 제5조(영 거쳐) · 제6조 (got " + string.Join(",", h0.Select(x => x.Level + ":" + x.Art.No).ToArray()) + ")");
            check(!h0.Any(x => x.Art.No == 13 || x.Art.No == 14), "제12조의2 · 다른 법(「건축법」 · 같은 법 · 건축법) 은 빼기");
            var h2 = LawRel.Find(docs, 0, law.Arts[1]);
            check(h2.Count == 1 && h2[0].Art.No == 13, "법 제12조의2 → 시행령 제13조");
            var h1 = LawRel.Find(docs, 1, dec.Arts[0]);
            check(h1.Count == 2 && h1[0].Level == 0 && h1[0].Art.No == 12 && h1[0].Art.Sub == 0 && h1[1].Level == 2 && h1[1].Art.No == 5, "시행령 제11조 → 법 제12조 · 시행규칙 제5조");
            var h3 = LawRel.Find(docs, 2, rul.Arts[0]);
            check(h3.Count == 1 && h3[0].Level == 1 && h3[0].Art.No == 11, "시행규칙 제5조 → 시행령 제11조");
            check(LawRel.Find(new[] { law, null, null }, 0, law.Arts[0]).Count == 0, "시행령 · 규칙이 없으면 빈 목록");
            check(LawRel.Level("가나법 시행령") == 1 && LawRel.Level("가나법 시행규칙") == 2 && LawRel.Level("가나법") == 0 && LawRel.BaseName("가나법 시행규칙") == "가나법" && LawRel.Family("가나법 시행령")[2] == "가나법 시행규칙", "법 · 영 · 규칙 이름");
            check(string.Join(",", LawRel.BylRefs(dec.Arts[0]).ToArray()) == "4" && LawRel.BylRefs(art(1, 0, "제1조", "「가나법 시행령」 별표 2 및 별표 3")).SequenceEqual(new[] { 3 }), "조문에 나오는 별표 번호(다른 법령 별표는 빼기)");
        }

        /// <summary>고시 · 훈령 · 예규(3.11~): 목록 찾기 · 국가법령정보센터 검색 결과 읽기 · 조문 받아 오기</summary>
        static void OrdinTest(Action<bool, string> check, List<string[]> none)
        {
            Func<string, List<LawRow>> rows = q => LawBook.Rows(q, none, none);
            Func<string, LawRow> firstO = q => rows(q).FirstOrDefault(x => x.Kind == "ordin");
            check(OrdinBook.All.Count >= 1000, "자치법규 목록 (n=" + OrdinBook.All.Count + ")");
            check(OrdinBook.All.Select(x => x.NameKey).Distinct().Count() == OrdinBook.All.Count, "자치법규 이름 겹침 없음");
            check(OrdinBook.All.All(x => System.Text.RegularExpressions.Regex.IsMatch(x.Seq, @"^\d{5,}$") && x.Kind.Length > 0 && x.Org.Length > 0), "자치법규 번호 · 종류 · 지자체 모두 있음");
            var a = firstO("인천광역시 행정기구 설치 조례 시행규칙");
            check(a != null && a.Title == "인천광역시 행정기구 설치 조례 시행규칙" && a.Fallback == "2181733", "전체 이름 → 그 시행규칙 맨 앞");
            a = firstO("인천 행정기구 시행규칙");
            check(a != null && a.Title == "인천광역시 행정기구 설치 조례 시행규칙", "줄여 친 이름(인천 행정기구 시행규칙)");
            a = firstO("화재예방 조례");
            check(a != null && a.Title == "인천광역시 화재예방 조례", "화재예방 조례 → 인천광역시 화재예방 조례 (got «" + (a == null ? "-" : a.Title) + "»)");
            check(rows("의용소방대").Count(x => x.Kind == "ordin") >= 3, "의용소방대 → 조례 · 시행규칙 여러 개");
            var r3 = rows("인천 행정기구 3조");
            check(r3.Any(x => x.Kind == "ordin" && x.Url.EndsWith("/" + Uri.EscapeDataString("제3조")) && x.Url.Contains("/자치법규/")), "자치법규 + 조 → 그 조 주소");
            var only = rows("자치법규 소방");
            check(only.Any(x => x.Kind == "ordin") && !only.Any(x => x.Kind == "law" || x.Kind == "rule"), "「자치법규」라고 치면 조례 · 규칙만");
            check(rows("소방시설법").FirstOrDefault(x => x.Opens).Kind == "law", "법령 이름은 여전히 법령이 맨 앞");
            check(rows("현장지휘관").FirstOrDefault(x => x.Opens).Kind == "rule", "행정규칙 이름은 여전히 행정규칙이 맨 앞");
            check(rows("외부강의").Any(x => x.Kind == "oname"), "자치법규 이름 검색 줄");
            string cat, nm, jo;
            check(LawText.SplitUrl(OrdinBook.OrdinUrl("인천광역시 화재예방 조례", "제3조"), out cat, out nm, out jo) && cat == "ordin" && nm == "인천광역시 화재예방 조례" && jo == "제3조", "자치법규 주소 나누기");
            // 국가법령정보센터 자치법규 검색 결과(2026-12-22 실제 화면에서 줄인 모양)
            string oh = "총 <span>2</span>건"
                + "<tr><td>1</td><td class=\"mBot\">부산광역시</td><td class=\"tit\"> <a href=\"#\" onclick=\"ordinInfPop('1999001','ELIS','0','Y'); return false;\"> <strong class=\"tbl_tx_type\">부산광역시</strong> 화재예방 조례 </a> </td><td class=\"mTop\">조례</td> <td class=\"mTop\">제7000호</td> <td><span class=\"mBlock\">공포</span>2025. 3. 5.</td> <td>일부개정</td></tr>"
                + "<tr><td>2</td><td class=\"mBot\">인천광역시 남동구</td><td class=\"tit\"> <a href=\"#\" onclick=\"ordinInfPop('2169273','ELIS','1','Y'); return false;\"> 남동구 행정기구 설치 조례 시행규칙 </a> </td><td class=\"mTop\">규칙</td> <td class=\"mTop\">제900호</td> <td><span class=\"mBlock\">공포</span>2026. 7. 1.</td> <td>일부개정</td></tr>";
            int tot; var po = OrdinBook.ParseList(oh, out tot);
            check(tot == 2 && po.Count == 2 && po[0].Name == "부산광역시 화재예방 조례" && po[0].Org == "부산광역시" && po[0].Seq == "1999001" && po[0].Kind == "조례" && po[0].Si == "2025. 3. 5." && po[1].Org == "인천광역시 남동구", "자치법규 검색 결과 읽기 (got «" + (po.Count > 0 ? po[0].Name + "|" + po[0].Si : "-") + "»)");
            LawLive.HttpHook = u => u.Contains("ordinSc.do") ? oh : "총 <span>0</span>건";
            try
            {
                string err; var hits = LawLive.Search("화재예방", out err);
                check(hits != null && hits.Count == 1 && hits[0].Cat == "ordin" && hits[0].Name == "부산광역시 화재예방 조례", "검색: 자치법규 결과도 받음(친 낱말 없는 것은 뺌)");
                var lr = LawBook.Rows("화재예방", none, none, hits, "done");
                var lv = lr.FirstOrDefault(x => x.Kind == "live");
                check(lv != null && lv.Title == "부산광역시 화재예방 조례" && lv.Seq == "1999001" && lv.Url.Contains("/자치법규/") && lr.Any(x => x.Kind == "head" && x.Title.StartsWith("자치법규 검색 결과")), "검색 결과: 다른 지역 조례 줄(번호로 엶)");
                var dup = LawLive.Search("행정기구", out err);
                var lr2 = LawBook.Rows("행정기구", none, none, dup, "done");
                check(lr2.Count(x => x.Kind == "live" && x.Title.StartsWith("남동구")) == 1, "검색 결과: 구 조례도 나옴");
            }
            finally { LawLive.HttpHook = null; }
            // 자치법규 본문(ordinInfoR.do) 모양 — 고리가 id, 장 · 조 · 조의2 · 부칙 · 별표
            string body = "<h2>인천광역시 화재예방 조례</h2><div class=\"subtit1\">[시행 2026. 8. 24.] [인천광역시조례 제7776호, 2026. 8. 13., 일부개정]</div>"
                + "<a id=\"JP0:0\"></a><div class=\"pgroup\"><p class=\"gtit\">제1장 총칙<br /></p></div>"
                + "<a id=\"J1:0\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p2\"> <input name=\"joNoList\" id=\"Y000100\" type=\"checkbox\" value=\"1:0\" /> <span class=\"bl\"><label for=\"Y000100\">제1조(목적)</label></span> 이 조례는 화재예방에 관하여 필요한 사항을 규정한다.</p></div></div>"
                + "<a id=\"J11:2\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p2\"><span class=\"bl\"><label for=\"Y001102\">제11조의2(소방서)</label></span> 소방서를 둔다.</p><p class=\"pty1_de2\">① 첫째 항</p></div></div>"
                + "<a name=\"arArea\"></a><div>부칙 글</div>"
                + "<a name=\"byl\"></a><ul class=\"pconfile pb30\"><li> <a id=\"J22382965\"></a> <a class=\"blu\" onclick=\"bylInfoDiv('22382965');\" href=\"javascript:void(0)\"> [별표 2] 소방서의 명칭ㆍ위치 및 관할구역(제29조제2항 관련) </a> <a href=\"flDownload.do?gubun=ELIS&amp;flSeq=168190981&amp;flNm=x\"><img alt=\"HWP파일 다운로드\" /></a> </li></ul>";
            var od = LawText.Parse(body);
            check(od.Arts.Count == 2 && od.Arts[0].Jo == "제1조" && od.Arts[0].Title == "제1조(목적)" && od.Arts[0].Chapter == "제1장 총칙" && od.Arts[0].Body.StartsWith("이 조례는"), "자치법규 본문 → 조 (got «" + (od.Arts.Count > 0 ? od.Arts[0].Jo + "|" + od.Arts[0].Body : "-") + "» n=" + od.Arts.Count + ")");
            check(od.Arts.Count == 2 && od.Arts[1].Jo == "제11조의2" && od.Arts[1].Body.Contains("① 첫째 항"), "자치법규 조의2(J11:2)");
            check(!od.Arts.Any(x => x.Body.Contains("부칙 글")), "부칙은 조에 섞이지 않음");
            check(od.Byl.Count == 1 && od.Byl[0].Title.Contains("별표 2"), "자치법규 별표 목록 (n=" + od.Byl.Count + ")");
            string real = Environment.GetEnvironmentVariable("TAE_ORDIN_HTML");
            if (!string.IsNullOrEmpty(real) && File.Exists(real))
            {
                var rd = LawText.Parse(File.ReadAllText(real, System.Text.Encoding.UTF8));
                check(rd.Arts.Count >= 30 && rd.Arts[0].Jo == "제1조" && rd.Byl.Count >= 2, "실제 행정기구 설치 조례 본문 (n=" + rd.Arts.Count + " byl=" + rd.Byl.Count + " name=" + rd.Name + ")");
            }
            // 받아 오기: 한글 주소 화면 → ordinSeq → ordinInfoR.do, 화면을 못 받으면 목록 번호로
            string keepDir = LawText.CacheDir;
            LawText.CacheDir = Path.Combine(Path.GetTempPath(), "taelaw-otest-" + Guid.NewGuid().ToString("N").Substring(0, 8));
            string posted = null; bool pageDown = false;
            LawText.HttpHook = (u, post, refr) =>
            {
                if (post == null) { if (pageDown) throw new System.Net.WebException("끊김"); return "<title>인천광역시 화재예방 조례 &gt; 자치법규</title><input type=\"hidden\" id=\"ordinSeq\" value=\"1917405\" />"; }
                posted = post + "|" + u; return body;
            };
            try
            {
                string err;
                var d = LawText.Load("ordin", "인천광역시 화재예방 조례", null, null, "1000001", false, out err);
                check(d != null && d.Arts.Count == 2 && d.Name == "인천광역시 화재예방 조례" && d.Info.Contains("인천광역시조례") && posted == "ordinSeq=1917405&chrClsCd=010202&gubun=ELIS|https://www.law.go.kr/LSW/ordinInfoR.do", "자치법규 받기: 이름 화면 → 번호 → 본문 (got «" + posted + "»)");
                pageDown = true;
                d = LawText.Load("ordin", "다른 조례", null, null, "1000001", false, out err);
                check(d != null && posted.StartsWith("ordinSeq=1000001&"), "자치법규: 화면을 못 받으면 목록 번호로");
                pageDown = false;
                d = LawText.Load("ordin", "부산광역시 화재예방 조례", "1999001", null, null, false, out err);
                check(d != null && posted.StartsWith("ordinSeq=1999001&"), "자치법규: 검색 결과 번호는 바로 씀");
                var c1 = LawText.Load("law", "인천광역시 화재예방 조례", "1", "20250101", null, false, out err);
                check(c1 == null || !object.ReferenceEquals(c1, LawText.Load("ordin", "인천광역시 화재예방 조례", null, null, null, false, out err)), "법령 · 자치법규 저장본이 섞이지 않음");
            }
            finally { LawText.HttpHook = null; try { Directory.Delete(LawText.CacheDir, true); } catch { } LawText.CacheDir = keepDir; }
        }

        static void RuleTest(Action<bool, string> check, List<string[]> none)
        {
            Func<string, List<LawRow>> rows = q => LawBook.Rows(q, none, none);
            Func<string, LawRow> firstRule = q => rows(q).FirstOrDefault(x => x.Kind == "rule");
            Func<string, string, bool> top = (q, name) => { var x = firstRule(q); return x != null && x.Title == name; };
            check(RuleBook.All.Count >= 400, "행정규칙 목록 (n=" + RuleBook.All.Count + ")");
            check(RuleBook.All.Select(x => x.NameKey).Distinct().Count() == RuleBook.All.Count, "행정규칙 이름 겹침 없음");
            check(RuleBook.All.All(x => System.Text.RegularExpressions.Regex.IsMatch(x.Seq, @"^\d{5,}$") && x.Kind.Length > 0 && x.Org.Length > 0), "번호 · 종류 · 소관 모두 있음");
            check(top("NFPC 101", "소화기구 및 자동소화장치의 화재안전성능기준(NFPC 101)"), "NFPC 101 → 성능기준 맨 앞");
            check(top("nftc101", "소화기구 및 자동소화장치의 화재안전기술기준(NFTC 101)"), "nftc101(붙여 · 소문자) → 기술기준");
            check(top("현장지휘관", "현장지휘관 자격인증제 운영규정"), "현장지휘관 → 자격인증제 운영규정");
            check(top("현장지휘관 자격", "현장지휘관 자격인증제 운영규정"), "현장지휘관 자격");
            var tr = rows("소방청 훈령 현장지휘");
            check(tr.Any(x => x.Kind == "rule") && tr.Where(x => x.Kind == "rule").All(x => x.Sub.Contains("소방청훈령")), "소방청 훈령 현장지휘 → 소방청 훈령만");
            check(!tr.Any(x => x.Kind == "law"), "종류 낱말(훈령)이 있으면 법령 줄은 안 섞음");
            var hr = rows("훈령");
            check(hr.Count(x => x.Kind == "rule") == 40 && hr.Where(x => x.Kind == "rule").All(x => x.Sub.Contains("훈령")), "훈령만 → 훈령 40개");
            check(rows("화재안전기준 스프링클러").Count(x => x.Kind == "rule") >= 3, "화재안전기준 스프링클러 → 성능 · 기술기준 여러 개");
            check(rows("무인비행장치").Count(x => x.Kind == "rule") >= 5, "무인비행장치 → 운용 규정들");
            check(top("소방청 훈령 드론", "소방 무인비행장치 운용규정"), "소방청 훈령 드론 → 소방 무인비행장치 운용규정(드론 = 무인비행장치)");
            check(top("특별비행 승인", "무인비행장치 특별비행을 위한 안전기준 및 승인절차에 관한 기준"), "특별비행 승인 → 국토부 고시");
            check(top("소방 공무원 복무", "소방공무원 복무규정 시행규칙") || top("소방 공무원 복무", "소방공무원 복무관리 규정") || (firstRule("소방 공무원 복무") != null && firstRule("소방 공무원 복무").Title.Contains("복무")), "띄어 쓴 소방 공무원 복무 (got «" + (firstRule("소방 공무원 복무") == null ? "-" : firstRule("소방 공무원 복무").Title) + "»)");
            check(rows("제연설비 3조").Any(x => x.Kind == "rule" && x.Url.EndsWith("/" + Uri.EscapeDataString("제3조"))), "행정규칙 + 조 → 그 조 주소");
            check(rows("외부강의")[0].Kind == "name", "모르는 낱말은 전처럼 이름 검색이 맨 위");
            var ex = rows("");
            check(ex.Count > 2 && ex[ex.Count - 2].Kind == "head" && ex[ex.Count - 2].Title.Contains("고시") && ex.Last().Title.Contains("자치법규"), "빈 칸 끝에 고시 · 훈령 · 자치법규 안내");
            string cat, nm, jo;
            check(LawText.SplitUrl(RuleBook.RuleUrl("현장지휘관 자격인증제 운영규정", "제3조"), out cat, out nm, out jo) && cat == "rule" && nm == "현장지휘관 자격인증제 운영규정" && jo == "제3조", "행정규칙 주소 → 이름 · 조");
            check(!LawText.SplitUrl(RuleBook.RuleUrl("가", null), out nm, out jo), "법령용 SplitUrl 은 행정규칙 주소를 받지 않음");
            // 국가법령정보센터 검색 결과(2026-12-19 실제 화면에서 줄인 모양)
            string rh = "총 <span>3</span>건"
                + "<tr><td>1</td><td class=\"tl\"><a href=\"#\" onclick=\"lawInfPop('2100000268544')\"> 현장지휘관 자격인증제 운영규정 </a></td><td>소방청훈령</td><td><p>제123호</p></td><td><span>발령</span> 2025. 9. 1.</td><td><span>시행</span> 2025. 9. 1.</td><td>일부개정</td><td class=\"tl\"><p>소방청</p></td></tr>"
                + "<tr><td>2</td><td class=\"tl\"><a href=\"#\" onclick=\"lawInfPop('2100000111111')\"> 하이브리드 차량 지침 </a></td><td>환경부고시</td><td><p>제1호</p></td><td><span>발령</span> 2020. 1. 1.</td><td><span>시행</span> 2020. 1. 1.</td><td>제정</td><td class=\"tl\"><p>환경부</p></td></tr>"
                + "<tr><td>3</td><td class=\"tl\"><a href=\"#\" onclick=\"lawInfPop('2100000222222')\"> 경기도 현장지휘관 교육 지침 </a></td><td>경기도소방재난본부훈령</td><td><p>제9호</p></td><td><span>발령</span> 2024. 3. 1.</td><td><span>시행</span> 2024. 3. 1.</td><td>제정</td><td class=\"tl\"><p>경기도</p></td></tr>";
            int tot; var pr = LawLive.ParseRules(rh, out tot);
            check(tot == 3 && pr.Count == 3 && pr[0].Seq == "2100000268544" && pr[0].Name == "현장지휘관 자격인증제 운영규정" && pr[0].Kind == "소방청훈령" && pr[0].Org == "소방청" && pr[0].Si == "2025. 9. 1.", "행정규칙 검색 결과 읽기");
            string lh = "총 <span>1</span>건<tr><td>1</td><td class=\"tl\"><a href=\"#\" onclick=\"lawInfoPop('255555','20250101','','');return false;\"> 소방공무원 보건안전 및 복지 기본법 </a></td><td class=\"1\">2024. 1. 1.</td><td class=\"2\"><p>법률</p></td><td class=\"3\"><p>제1호</p></td><td> 2025. 1. 1. </td><td>일부개정</td><td><p>소방청</p></td></tr>";
            var pl = LawLive.ParseLaws(lh, out tot);
            check(pl.Count == 1 && pl[0].Seq == "255555" && pl[0].EfYd == "20250101" && pl[0].Name == "소방공무원 보건안전 및 복지 기본법" && pl[0].Kind == "법률", "법령 검색 결과 읽기");
            LawLive.HttpHook = u => u.Contains("admRulSc.do") ? rh : lh;
            try
            {
                string err; var hits = LawLive.Search("현장지휘관", out err);
                check(hits != null && hits.Count == 2 && hits.All(h => h.Name.Contains("현장지휘관")), "검색: 친 낱말이 없는 엉뚱한 결과(하이브리드)는 뺌");
                var lr = LawBook.Rows("현장지휘관", none, none, hits, "done");
                check(lr.Count(x => x.Kind == "live") == 1 && lr.First(x => x.Kind == "live").Title == "경기도 현장지휘관 교육 지침" && lr.First(x => x.Kind == "live").Seq == "2100000222222", "검색 결과: 목록에 이미 있는 것은 겹치지 않음");
                check(LawBook.Rows("현장지휘관", none, none, null, "wait").Any(x => x.Kind == "wait" && !x.Selectable), "찾는 중 표시(고를 수 없음)");
                check(LawForm.LiveKeyOf("소방청 훈령 현장지휘 3조") == "소방청 현장지휘" && LawForm.LiveKeyOf("훈령") == null && LawForm.LiveKeyOf("a") == null, "검색에 보낼 글(종류 낱말 · 조 빼기)");
                LawLive.HttpHook = u => { throw new System.Net.WebException("끊김"); };
                check(LawLive.Search("현장지휘관", out err) == null && err != null, "검색 못 하면 null");
            }
            finally { LawLive.HttpHook = null; }
            // 행정규칙 본문(admRulLsInfoR.do) 모양 — 장 · 조 · 이어지는 조각 · 전문형
            string body = "<div class=\"subtit1\">현장지휘관 자격인증제 운영규정</div><div class=\"subtit2\">[시행 2025. 9. 1.] [소방청훈령 제123호, 2025. 9. 1., 일부개정]</div>"
                + "<a name=\"JP1-0:0\" id=\"JP1-0:0\"></a><div class=\"pgroup\"><p class=\"gtit\"> 제1장 총칙 </p></div>"
                + "<a name=\"J1-0:0\" id=\"J1-0:0\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p4\"><input type=\"checkbox\" value=\"1\" /><span class=\"bl\"><label for=\"Y0001000000\">제1조(목적)</label></span> 이 훈령은 <a class=\"link\" onclick=\"fncLawPop()\">「소방기본법」</a>에 따른다.</p></div></div>"
                + "<a name=\"J2-1:0\" id=\"J2-1:0\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p4\"><span class=\"bl\"><label for=\"Y0002001000\">제2조의1(정의)</label></span> 첫 조각</p></div></div>"
                + "<a name=\"J2-1:2\" id=\"J2-1:2\"></a><div class=\"pgroup\"><div class=\"lawcon\"><p class=\"pty1_p4\">이어지는 조각</p></div></div>";
            var rd = LawText.Parse(body);
            check(rd.Arts.Count == 2 && rd.Arts[0].Jo == "제1조" && rd.Arts[0].Title == "제1조(목적)" && rd.Arts[0].Chapter == "제1장 총칙" && rd.Arts[0].Body == "이 훈령은 「소방기본법」에 따른다.", "행정규칙 조문 읽기 (got «" + (rd.Arts.Count > 0 ? rd.Arts[0].Jo + "|" + rd.Arts[0].Title + "|" + rd.Arts[0].Body : "-") + "»)");
            check(rd.Arts.Count == 2 && rd.Arts[1].Jo == "제2조의1" && rd.Arts[1].Body.Contains("첫 조각") && rd.Arts[1].Body.Contains("이어지는 조각"), "이어지는 조각은 같은 조에 붙임");
            var pd0 = LawText.Parse("<a name=\"J0-0:0\" id=\"J0-0:0\"></a><div class=\"lawcon\"><p class=\"pty1_p4\"><b>1. 일반사항</b><br /></p><p class=\"pty1_p4\">1.1 적용범위</p></div>");
            check(pd0.Arts.Count == 1 && pd0.Arts[0].Jo == "본문" && pd0.Arts[0].Body.Contains("1. 일반사항") && pd0.Arts[0].Body.Contains("1.1 적용범위"), "전문형(기술기준) → 본문 한 덩어리");
            var hd = LawText.Parse("<a name=\"JP0-0:0\" id=\"JP0-0:0\"></a><div class=\"pgroup\"><p class=\"gtit\"> 우리는 공무원이다.<br />하나. 청렴하게 일한다. </p></div><div id=\"arDivArea\"><a name=\"arArea\"></a><p>부칙</p></div>");
            check(hd.Arts.Count == 1 && hd.Arts[0].Jo == "본문" && hd.Arts[0].Body == "우리는 공무원이다.\n하나. 청렴하게 일한다.", "조 없는 규칙(공무원 헌장) → 본문 (got «" + (hd.Arts.Count > 0 ? hd.Arts[0].Body : "-") + "»)");
            check(RuleBook.All.Count(x => x.File) >= 3 && LawBook.Rows("공무원보수 등의 업무지침", none, none).Any(x => x.Kind == "rfile"), "본문이 파일인 규칙은 원문 화면 줄로");
            // 받아 오기: 이름 화면 → 번호 → 본문, 이름 화면을 못 받으면 목록 번호로
            string keepDir = LawText.CacheDir;
            LawText.CacheDir = Path.Combine(Path.GetTempPath(), "taelaw-rtest-" + Guid.NewGuid().ToString("N").Substring(0, 8));
            string posted = null; bool pageDown = false;
            LawText.HttpHook = (u, post, refr) =>
            {
                if (post == null) { if (pageDown) throw new System.Net.WebException("끊김"); return "<title>x</title><input type=\"hidden\" id=\"frm_admRulSeq\" value=\"2100000999999\" />"; }
                posted = post + "|" + u; return body;
            };
            try
            {
                string err;
                var d = LawText.Load("rule", "현장지휘관 자격인증제 운영규정", null, null, "2100000268544", false, out err);
                check(d != null && d.Arts.Count == 2 && d.Name == "현장지휘관 자격인증제 운영규정" && d.Info.Contains("소방청훈령") && posted == "admRulSeq=2100000999999&chrClsCd=010202|https://www.law.go.kr/LSW/admRulLsInfoR.do", "행정규칙 받기: 이름 화면의 최신 번호로 (got «" + posted + "» err " + err + ")");
                pageDown = true;
                d = LawText.Load("rule", "다른 규정", null, null, "2100000268544", false, out err);
                check(d != null && posted.StartsWith("admRulSeq=2100000268544&"), "이름 화면을 못 받으면 목록 번호로");
                d = LawText.Load("rule", "또 다른 규정", null, null, null, false, out err);
                check(d == null && err != null && err != "notfound", "번호도 없고 못 받으면 실패");
                pageDown = false;
                d = LawText.Load("rule", "검색 규정", "2100000222222", null, null, false, out err);
                check(d != null && posted.StartsWith("admRulSeq=2100000222222&"), "검색 결과 번호는 바로 씀");
            }
            finally { LawText.HttpHook = null; try { Directory.Delete(LawText.CacheDir, true); } catch { } LawText.CacheDir = keepDir; }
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
            RuleTest(check, none);
            OrdinTest(check, none);
            RelTest(check);
            FindWordTest(check);
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            Console.Write(sb.ToString());
            return fail;
        }
    }
}
