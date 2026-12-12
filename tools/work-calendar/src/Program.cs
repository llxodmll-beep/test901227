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

                // 단추 그림
                using (var bmp = FloatButton.Draw(140, false, false, new DateTime(2026, 12, 12), 3, true)) bmp.Save(Path.ChangeExtension(outFile, ".button.png"));
                using (var bmp = FloatButton.Draw(140, true, false, new DateTime(2026, 12, 25), 12, true)) bmp.Save(Path.ChangeExtension(outFile, ".button2.png"));
                check(true, "단추 그림");
            }
            catch (Exception ex) { sb.AppendLine("ERROR " + ex); fails++; }
            sb.AppendLine(fails == 0 ? "ALL PASS" : "FAILS " + fails);
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            Console.WriteLine(sb.ToString());
            return fails == 0 ? 0 : 1;
        }
    }
}
