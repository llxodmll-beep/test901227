// 시작점: 처음이면 내 PC 에 자리 잡기(설치) → 단추 띄우기. 이미 켜져 있으면 검색창만 연다.
using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Text;
using System.Threading;
using System.Windows.Forms;

#if !TAETOOLS
[assembly: AssemblyTitle("TAE FIND · 빠른 파일 찾기")]
[assembly: AssemblyProduct("빠른 파일 찾기")]
[assembly: AssemblyDescription("파일 이름으로 컴퓨터 안의 파일을 바로 찾는 프로그램")]
[assembly: AssemblyVersion("1.1.0.0")]
[assembly: AssemblyFileVersion("1.1.0.0")]
#endif

namespace QuickFind
{
    static class Program
    {
        const string MutexName = "Local\\QuickFind_Run_v1";
        const string ShowEvent = "Local\\QuickFind_Show_v1";
        const string QuitEvent = "Local\\QuickFind_Quit_v1";
        static readonly string InstallExe = Path.Combine(App.DataDir, "QuickFind.exe");

        [STAThread]
        static int Main(string[] args)
        {
            if (args.Length >= 3 && args[0] == "--selftest") return SelfTest(args[1], args[2]);
            bool portable = Array.IndexOf(args, "--portable") >= 0;
            string demo = null;
            int di = Array.IndexOf(args, "--demo");
            if (di >= 0 && di + 1 < args.Length) demo = args[di + 1];

            try { Native.SetProcessDPIAware(); } catch { }
            Application.SetUnhandledExceptionMode(UnhandledExceptionMode.CatchException);
            Application.ThreadException += (s, e) => LogError(e.Exception);
            AppDomain.CurrentDomain.UnhandledException += (s, e) => LogError(e.ExceptionObject as Exception);
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);

            string me = Application.ExecutablePath;
            if (!portable && !string.Equals(Path.GetFullPath(me), Path.GetFullPath(InstallExe), StringComparison.OrdinalIgnoreCase))
            {
                if (Install(me)) return 0;          // 설치한 쪽을 켰으면 여기는 끝
                // 설치가 막힌 PC(업무용 등): 지금 자리에서 그대로 실행
            }

            bool created;
            using (var mutex = new Mutex(true, MutexName, out created))
            {
                if (!created)
                {
                    // 이미 켜져 있음 → 검색창만 열어 달라고 알림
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
                        if (w == 0) app.Post(() => app.ShowSearch());
                        else { app.Post(() => app.Quit()); return; }
                    }
                });
                th.IsBackground = true;
                th.Start();
                Application.Run(app);
                GC.KeepAlive(mutex);
            }
            return 0;
        }

        /// <summary>내 PC 의 고정된 자리(%LOCALAPPDATA%\QuickFind)로 옮겨 설치. 성공하면 true.</summary>
        static bool Install(string me)
        {
            bool already = File.Exists(InstallExe);
            if (!already)
            {
                var r = MessageBox.Show(
                    "「빠른 파일 찾기」를 이 컴퓨터에 설치합니다.\n\n" +
                    "· 화면에 동그란 검색 단추가 뜹니다. 끌어서 어디로든 옮길 수 있습니다.\n" +
                    "· 바탕화면에 바로가기를 만듭니다.\n" +
                    "· 처음 한 번은 파일 목록을 만드느라 몇 분 걸릴 수 있습니다.\n\n" +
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
                // 이미 켜져 있는 예전 판은 끄고, 다 꺼질 때까지 기다렸다가 바꿔 끼움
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
                // 복사나 실행이 막힘 → 지금 파일 자리에서 실행하고 바로가기도 여기로
                try { if (!already) MakeDesktopShortcut(me); } catch { }
                if (!already && autoStartChoice) SetRun(me);
                return false;
            }
            try { if (!already) MakeDesktopShortcut(InstallExe); } catch { }
            if (!already && autoStartChoice) SetRun(InstallExe);
            if (already)
                MessageBox.Show("새 판으로 바꿨습니다. 화면의 동그란 단추를 누르면 검색창이 열립니다.", App.Title);
            return true;
        }
        static bool autoStartChoice;
        static int errorShown;

        /// <summary>오류를 %LOCALAPPDATA%\\QuickFind\\error.log 에 남기고, 처음 한 번만 알린다.</summary>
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
                    k.SetValue("QuickFind", "\"" + exe + "\"");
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
            st.InvokeMember("Description", BindingFlags.SetProperty, null, sc, new object[] { "파일 이름으로 컴퓨터 안의 파일을 바로 찾습니다" });
            st.InvokeMember("IconLocation", BindingFlags.SetProperty, null, sc, new object[] { target + ",0" });
            st.InvokeMember("Save", BindingFlags.InvokeMethod, null, sc, null);
        }

        // ── 시험: 폴더 하나를 훑고 찾기 결과를 파일로 남긴다 (화면 없음) ──
        internal static int SelfTest(string root, string outFile)
        {
            var sb = new StringBuilder();
            int fails = 0;
            Action<bool, string> check = (ok, what) => { sb.AppendLine((ok ? "PASS " : "FAIL ") + what); if (!ok) fails++; };
            try
            {
                // 1) 초성 · 낱말 맞추기
                check(Finder.IndexOfTerm("드론교육 계획서.hwp", "ㄷㄹㄱㅇ", true) == 0, "초성 ㄷㄹㄱㅇ → 드론교육");
                check(Finder.IndexOfTerm("2026 드론교육.hwp", "ㄷㄹ", true) == 5, "초성 위치");
                check(Finder.IndexOfTerm("드론교육.hwp", "ㄷ론", true) == 0, "초성+글자 섞기");
                check(Finder.IndexOfTerm("Report.PDF", "report", false) == 0, "영문 대소문자 무시");
                check(Finder.IndexOfTerm("심폐소생술.pptx", "ㄷㄹ", true) < 0, "안 맞는 초성");

                // 2) 실제 폴더 훑기
                var sw = Stopwatch.StartNew();
                var x = new FileIndex(root.TrimEnd('\\').Length > 2);   // 드라이브 전체면 실제와 같게 시스템 폴더 뺌
                int ri = x.AddRoot(root);
                x.ScanTree(ri, root.TrimEnd('\\'), null, null, FileIndex.ScanThreads);
                sb.AppendLine("scan " + root + ": files=" + x.FileCount + " dirs=" + x.DirCount + " ms=" + sw.ElapsedMilliseconds);
                check(x.FileCount > 0, "파일을 찾음");

                // 3) 찾기 속도 · 결과
                foreach (var q in new[] { "readme", "ㄷㄹ", ".txt", "a b", "" })
                {
                    sw.Restart();
                    int total; var r = Finder.Search(x, q, 0, 3000, out total);
                    sb.AppendLine("search '" + q + "': total=" + total + " ms=" + sw.ElapsedMilliseconds + (r.Length > 0 ? " first=" + x.FullPath(r[0]) : ""));
                }

                // 3-1) 자주 연 파일 먼저 (시험용 임시 기록 파일)
                {
                    string tmpDir = Path.Combine(Path.GetTempPath(), "qf-usage-" + Guid.NewGuid().ToString("N"));
                    Directory.CreateDirectory(tmpDir);
                    var ux = new FileIndex(false);
                    int yr = ux.AddRoot(tmpDir);
                    foreach (var nm in new[] { "2026 드론교육 운영계획.hwpx", "드론교육 결과보고.hwpx", "드론 교육장 후보지.xlsx", "옛 드론교육 계획.hwp" })
                        File.WriteAllText(Path.Combine(tmpDir, nm), "x");
                    File.SetLastWriteTime(Path.Combine(tmpDir, "옛 드론교육 계획.hwp"), DateTime.Now.AddYears(-2));
                    ux.ScanTree(yr, tmpDir, null, null, 1);
                    string usageFile = Path.Combine(tmpDir, "opened.txt");
                    Usage.Load(usageFile);
                    int tt; Func<string, string> first = q => { var r = Finder.Search(ux, q, 0, 100, out tt); return r.Length > 0 ? ux.Name[r[0]] : ""; };
                    check(first("드론교육") != "옛 드론교육 계획.hwp", "기록 없으면 최근 수정 순");
                    Func<string, string> pathOf = nm => { var r = Finder.Search(ux, nm, 0, 10, out tt); return r.Length > 0 ? ux.FullPath(r[0]) : ""; };
                    string old = pathOf("옛 드론교육 계획.hwp");
                    Usage.Hit(new[] { old }); Usage.Hit(new[] { old });
                    check(first("드론교육") == "옛 드론교육 계획.hwp", "두 번 연 옛 파일이 맨 위로");
                    check(first("ㄷㄹ") == "옛 드론교육 계획.hwp", "초성으로 찾아도 맨 위");
                    check(first("") == "옛 드론교육 계획.hwp", "빈 칸이면 자주 연 파일부터");
                    Usage.Load(usageFile);
                    check(Usage.IsUsed(old) && first("드론교육") == "옛 드론교육 계획.hwp", "기록 저장 → 다시 불러오기");
                    string other = pathOf("드론교육 결과보고.hwpx");
                    Usage.Hit(new[] { other }); Usage.Hit(new[] { other }); Usage.Hit(new[] { other });
                    check(first("드론교육") == "드론교육 결과보고.hwpx", "더 자주 연 파일이 앞으로");
                    var realNow = Usage.Now; Usage.Now = () => DateTime.Now.AddDays(200);
                    Usage.Hit(new[] { old });     // 200일 뒤에 옛 파일을 다시 엶 → 그쪽이 최근
                    check(first("드론교육") == "옛 드론교육 계획.hwp", "오래 안 연 파일은 뒤로(최근성)");
                    Usage.Now = realNow;
                    Usage.Forget(new[] { old, other });
                    check(!Usage.IsUsed(old) && first("드론교육") != "옛 드론교육 계획.hwp", "자주 연 파일에서 빼기");
                    Usage.Load(null);
                    try { Directory.Delete(tmpDir, true); } catch { }
                }

                // 4) 저장 → 불러오기
                string cache = Path.Combine(Path.GetTempPath(), "qf-selftest.bin");
                x.Save(cache);
                var y = FileIndex.Load(cache);
                check(y != null && y.FileCount == x.FileCount && y.DirCount == x.DirCount, "저장 · 불러오기 개수 같음");
                File.Delete(cache);

                // 5) 바뀜 반영: 새 파일 → 찾힘 → 지움 → 안 찾힘
                string probe = Path.Combine(root, "qf_시험_드론교육_" + Guid.NewGuid().ToString("N").Substring(0, 6) + ".txt");
                File.WriteAllText(probe, "x");
                x.OnCreated(probe);
                int t1; Finder.Search(x, Path.GetFileName(probe), 0, 10, out t1);
                int t1b; Finder.Search(x, "ㅅㅎ ㄷㄹㄱㅇ", 0, 10, out t1b);
                File.Delete(probe);
                x.OnDeleted(probe);
                int t2; Finder.Search(x, Path.GetFileName(probe), 0, 10, out t2);
                check(t1 == 1 && t2 == 0, "새 파일 반영 · 지운 파일 빠짐 (" + t1 + "→" + t2 + ")");
                check(t1b >= 1, "초성 두 낱말 (ㅅㅎ ㄷㄹㄱㅇ)");

                // 5b) 미리보기: 그림 · 글(UTF-8 · 한글 코드) · hwpx 안 미리보기 · 없는 종류
                string pd = Path.Combine(Path.GetTempPath(), "qf_pv_" + Guid.NewGuid().ToString("N").Substring(0, 6));
                Directory.CreateDirectory(pd);
                try
                {
                    string png = Path.Combine(pd, "사진.png");
                    using (var bm = new System.Drawing.Bitmap(1600, 1200)) bm.Save(png, System.Drawing.Imaging.ImageFormat.Png);
                    string r1 = PreviewPane.Probe(png);
                    check(r1 == "img 900x675", "미리보기 그림 줄임 (" + r1 + ")");
                    string t8 = Path.Combine(pd, "메모.txt"); File.WriteAllText(t8, "드론 교육 계획\n둘째 줄", new UTF8Encoding(false));
                    string tk = Path.Combine(pd, "옛글.txt"); File.WriteAllBytes(tk, Encoding.GetEncoding(949).GetBytes("한글 코드 글"));
                    string r2 = PreviewPane.Probe(t8), r3 = PreviewPane.Probe(tk);
                    check(r2.StartsWith("txt"), "미리보기 UTF-8 글 (" + r2 + ")");
                    check(r3 == "txt 7", "미리보기 한글 코드(949) 글 (" + r3 + ")");
                    string hx = Path.Combine(pd, "보고서.hwpx");
                    using (var z = System.IO.Compression.ZipFile.Open(hx, System.IO.Compression.ZipArchiveMode.Create))
                    using (var w = new StreamWriter(z.CreateEntry("Preview/PrvText.txt").Open(), Encoding.UTF8)) w.Write("1. 추진 배경\r\n2. 추진 계획");
                    string r4 = PreviewPane.Probe(hx);
                    check(r4.StartsWith("txt"), "미리보기 hwpx 본문 (" + r4 + ")");
                    string r5 = PreviewPane.Probe(pd);
                    check(r5 == "dir 4", "미리보기 폴더 개수 (" + r5 + ")");
                }
                finally { try { Directory.Delete(pd, true); } catch { } }

                // 6) 단추 그림
                using (var b = FloatButton.Draw(112, false, true)) b.Save(Path.ChangeExtension(outFile, ".button.png"));
            }
            catch (Exception ex) { sb.AppendLine("FAIL exception " + ex); fails++; }
            sb.AppendLine(fails == 0 ? "ALL PASS" : "FAILS " + fails);
            File.WriteAllText(outFile, sb.ToString(), Encoding.UTF8);
            return fails == 0 ? 0 : 1;
        }
    }
}
