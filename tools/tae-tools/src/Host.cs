// 네 기능(파일 찾기 · 업무 달력 · 파일 주고받기 · 법령 찾기)을 한 프로그램 안에서 함께 돌린다
using System;
using System.IO;
using System.Windows.Forms;
using Microsoft.Win32;
using QF = QuickFind;
using TP = TaePlan;

namespace TaeTools
{
    class Host : ApplicationContext
    {
        public const string Title = "태데스크";
        public const string OldTitle = "TAE 업무 도구";
        public const string Version = "3.24";
        public static readonly string DataDir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TaeTools");
        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";

        public readonly QF.Settings Cfg = new QF.Settings(Path.Combine(DataDir, "settings.ini"));
        public readonly QF.App Find;
        public readonly TP.App Plan;
        public readonly Dock Dock;
        readonly Control ui;

        /// <summary>오류 알림을 띄울 곳</summary>
        public static Host Current;

        public Host(bool demo, string query)
        {
            ui = new Control(); ui.CreateControl();
            Current = this;
            Directory.CreateDirectory(DataDir);
            QF.App.Hosted = true; TP.App.Hosted = true;
            QF.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostChanged = () => { if (Dock != null) Dock.Render(); };
            Dock = new Dock(this);
            if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE") == "1")
            {
                QF.SearchForm.Trace = Dock.Trace;
                if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") == "1") QF.SearchForm.OpenHook = p => Dock.Trace("fileopen " + p);
                if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") == "1") LawForm.OpenHook = u => { };
            }
            Find = new QF.App(query);
            Plan = new TP.App(demo);
            Find.Changed += () => Dock.Render();
            Dock.Show();
        }

        public bool Busy { get { return Find.Scanning; } }

        // ── 법령 찾기 ─────────────────────────────────────
        LawForm law;
        public LawForm Law { get { if (law == null || law.IsDisposed) law = new LawForm(this); return law; } }
        public void ShowLaw() { Law.ShowNear(Dock.MainBounds); }

        /// <summary>인터넷 화면을 연다: 기본 브라우저가 크롬 계열이면 주소창 없는 넓은 앱 창, 아니면(또는 plain) 보통 창</summary>
        public void OpenWeb(string url, bool plain)
        {
            try
            {
                string exe = plain ? null : AppBrowser();
                if (exe != null)
                {
                    var wa = Screen.FromPoint(Dock.Center).WorkingArea;
                    int w = Math.Min(1180, wa.Width - 40), h = Math.Min(980, wa.Height - 40);
                    int x = wa.Left + (wa.Width - w) / 2, y = wa.Top + (wa.Height - h) / 2;
                    string args = "--app=\"" + url + "\" --window-size=" + w + "," + h + " --window-position=" + x + "," + y;
                    System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(exe, args) { UseShellExecute = false });
                    return;
                }
                System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(url) { UseShellExecute = true });
            }
            catch (Exception ex)
            {
                MessageBox.Show("인터넷 창을 열지 못했습니다.\n" + ex.Message + "\n\n인터넷 창에서 직접 여세요:\n" + url, Title);
            }
        }

        // ── 파일 주고받기: TAESTEP 전송함을 작은 앱 창으로 연다 ──────────────────
        // 전송함은 브라우저 안의 TAESTEP(관리자 로그인 · GitHub 연결이 그 브라우저에 저장됨)이 하므로,
        // 평소 쓰는 브라우저(기본 브라우저)가 크롬 · 엣지 · 웨일이면 주소창 없는 앱 창으로, 아니면 보통 창으로 연다.
        public const string SendUrl = "https://llxodmll-beep.github.io/test901227/taestep/send.html";
        public static string LastBrowser = "";
        public void OpenSend(System.Drawing.Point near)
        {
            string url = Cfg.Get("sendUrl", SendUrl);
            try
            {
                string exe = AppBrowser();
                LastBrowser = exe ?? "(기본 브라우저)";
                if (exe != null)
                {
                    var wa = Screen.FromPoint(near).WorkingArea;
                    int w = Math.Min(560, wa.Width - 40), h = Math.Min(860, wa.Height - 40);
                    // 로고 단추가 있는 쪽 화면에 붙여 띄운다(단추를 가리지 않게 단추 반대편으로 조금 비켜서)
                    int x = near.X > wa.Left + wa.Width / 2 ? Math.Max(wa.Left + 10, near.X - 140 - w) : Math.Min(wa.Right - 10 - w, near.X + 140);
                    int y = Math.Max(wa.Top + 10, Math.Min(wa.Bottom - 10 - h, near.Y - h / 2));
                    string args = "--app=\"" + url + "\" --window-size=" + w + "," + h + " --window-position=" + x + "," + y;
                    System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(exe, args) { UseShellExecute = false });
                    return;
                }
                System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(url) { UseShellExecute = true });
            }
            catch (Exception ex)
            {
                MessageBox.Show("전송함을 열지 못했습니다.\n" + ex.Message + "\n\n인터넷 창에서 직접 여세요:\n" + url, Title);
            }
        }

        /// <summary>기본 브라우저가 크롬 계열(크롬 · 엣지 · 웨일 · 브레이브)이면 그 실행 파일, 아니면 null</summary>
        static string AppBrowser()
        {
            try
            {
                string prog = Registry.GetValue(@"HKEY_CURRENT_USER\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\UserChoice", "ProgId", null) as string;
                if (string.IsNullOrEmpty(prog)) return null;
                string cmd = Registry.GetValue(@"HKEY_CLASSES_ROOT\" + prog + @"\shell\open\command", "", null) as string;
                if (string.IsNullOrEmpty(cmd)) return null;
                cmd = cmd.Trim();
                string exe = cmd.StartsWith("\"") ? cmd.Substring(1, Math.Max(0, cmd.IndexOf('"', 1) - 1)) : cmd.Split(' ')[0];
                string nm = Path.GetFileName(exe).ToLowerInvariant();
                if (File.Exists(exe) && (nm == "chrome.exe" || nm == "msedge.exe" || nm == "whale.exe" || nm == "brave.exe")) return exe;
            }
            catch { }
            return null;
        }

        public void Post(Action a) { try { if (ui.IsHandleCreated) ui.BeginInvoke(a); } catch { } }

        public bool AutoStart
        {
            get { try { using (var k = Registry.CurrentUser.OpenSubKey(RunKey)) return k != null && k.GetValue("TaeTools") != null; } catch { return false; } }
            set
            {
                try
                {
                    using (var k = Registry.CurrentUser.CreateSubKey(RunKey))
                        if (value) k.SetValue("TaeTools", "\"" + (File.Exists(Program.InstallExe) ? Program.InstallExe : Application.ExecutablePath) + "\""); else k.DeleteValue("TaeTools", false);
                }
                catch (Exception ex) { MessageBox.Show("자동 실행 설정을 바꾸지 못했습니다.\n" + ex.Message, Title); }
            }
        }

        public void Quit()
        {
            try { Find.Quit(); } catch { }
            try { Plan.Quit(); } catch { }
            try { if (law != null) { law.Dispose(); } } catch { }
            try { Dock.Close(); } catch { }
            ExitThread();
        }
    }
}
