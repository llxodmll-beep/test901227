// 새 판 저절로 받기: 켠 뒤 1분, 그 뒤 4시간마다 배포 주소의 version.txt 를 보고, 더 새 판이 있으면
// exe 를 받아 SHA-256 을 맞춰 본 뒤 조용히 바꾼다(창을 쓰는 중이면 손을 뗄 때까지 미룬다).
using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Net;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Text;
using System.Threading;
using System.Windows.Forms;

namespace TaeTools
{
    static class Updater
    {
        const string DefaultBase = "https://llxodmll-beep.github.io/test901227/install/";
        /// <summary>시험용으로만 바꾼다(환경 변수 TAETOOLS_UPDATE_BASE)</summary>
        static string Base
        {
            get
            {
                var b = Environment.GetEnvironmentVariable("TAETOOLS_UPDATE_BASE");
                if (string.IsNullOrEmpty(b)) return DefaultBase;
                return b.EndsWith("/") ? b : b + "/";
            }
        }
        static System.Windows.Forms.Timer timer;
        static int busy;
        static Host host;

        public static void Start(Host h)
        {
            host = h;
            int first = 60000;
            int.TryParse(Environment.GetEnvironmentVariable("TAETOOLS_UPDATE_FIRST_MS") ?? "", out first);
            if (first <= 0) first = 60000;
            timer = new System.Windows.Forms.Timer { Interval = first };
            timer.Tick += (s, e) => { timer.Interval = 4 * 3600 * 1000; Check(false); };
            timer.Start();
        }

        /// <summary>version.txt: 첫 줄 판 번호, 둘째 줄 TaeTools.exe 의 SHA-256</summary>
        public static bool Parse(string txt, out Version ver, out string sha)
        {
            ver = null; sha = null;
            if (txt == null) return false;
            var lines = txt.Replace("\r", "").Split('\n').Select(l => l.Trim()).Where(l => l != "").ToArray();
            if (lines.Length < 2) return false;
            try { ver = new Version(lines[0].Count(c => c == '.') == 1 ? lines[0] + ".0.0" : lines[0]); } catch { return false; }
            sha = lines[1].ToLowerInvariant();
            return sha.Length == 64 && sha.All(c => (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f'));
        }

        public static void Check(bool manual)
        {
            if (Interlocked.Exchange(ref busy, 1) == 1) return;
            var th = new Thread(QuickFind.Bg.Safe("update", () =>
            {
                string msg = null;
                try
                {
                    try { ServicePointManager.SecurityProtocol |= (SecurityProtocolType)3072; } catch { }   // TLS 1.2
                    long t = DateTime.UtcNow.Ticks;
                    Version ver; string sha;
                    if (!Parse(Encoding.UTF8.GetString(Get(Base + "version.txt?t=" + t)), out ver, out sha)) { Program.Log("새 판 확인: version.txt 를 읽지 못함"); msg = "새 판 정보를 읽지 못했습니다. 잠시 뒤 다시 해 보세요."; return; }
                    if (ver <= Program.MyVersion) { if (manual) msg = "지금 판(" + Host.Version + ")이 최신입니다."; return; }
                    Program.Log("새 판 있음: " + ver.ToString(2) + " — 받는 중");
                    var data = Get(Base + "TaeTools.exe?t=" + t);
                    string got;
                    using (var h = SHA256.Create()) got = string.Concat(h.ComputeHash(data).Select(b => b.ToString("x2")).ToArray());
                    if (got != sha) { Program.Log("새 판 받기: 파일 확인값이 맞지 않아 바꾸지 않음 (" + got + ")"); msg = "새 판을 받다가 끊겼습니다. 잠시 뒤 다시 해 보세요."; return; }
                    string dir = Path.Combine(Host.DataDir, "update");
                    Directory.CreateDirectory(dir);
                    string exe = Path.Combine(dir, "TaeTools.exe");
                    File.WriteAllBytes(exe, data);
                    Program.Log("새 판 " + ver.ToString(2) + " 받음 · 확인값 맞음");
                    host.Post(() => ApplyWhenIdle(exe, manual));
                }
                catch (Exception ex)
                {
                    Program.Log("새 판 확인 실패: " + ex.GetType().Name + " " + ex.Message);
                    if (manual) msg = "새 판을 확인하지 못했습니다(인터넷 연결을 확인해 주세요).\n\n" + ex.Message;
                }
                finally
                {
                    Interlocked.Exchange(ref busy, 0);
                    if (msg != null && manual) { var m = msg; host.Post(() => MessageBox.Show(m, Host.Title)); }
                }
            }));
            th.IsBackground = true;
            th.Start();
        }

        static byte[] Get(string url)
        {
            var rq = (HttpWebRequest)WebRequest.Create(url);
            rq.Timeout = 30000; rq.ReadWriteTimeout = 120000;
            rq.UserAgent = "TaeTools/" + Host.Version;
            try { var px = WebRequest.DefaultWebProxy; if (px != null) { px.Credentials = CredentialCache.DefaultCredentials; rq.Proxy = px; } } catch { }
            rq.Headers.Add("Cache-Control", "no-cache");
            using (var rs = rq.GetResponse())
            using (var st = rs.GetResponseStream())
            using (var ms = new MemoryStream())
            {
                st.CopyTo(ms);
                return ms.ToArray();
            }
        }

        [StructLayout(LayoutKind.Sequential)] struct LASTINPUTINFO { public uint cbSize; public uint dwTime; }
        [DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LASTINPUTINFO p);
        static double IdleSec()
        {
            var li = new LASTINPUTINFO { cbSize = (uint)Marshal.SizeOf(typeof(LASTINPUTINFO)) };
            if (!GetLastInputInfo(ref li)) return 999;
            return unchecked((uint)Environment.TickCount - li.dwTime) / 1000.0;
        }

        /// <summary>창(파일 찾기 · 업무 달력)을 쓰고 있지 않고 30초 넘게 손을 뗐을 때 바꾼다. 직접 누른 확인이면 바로</summary>
        static void ApplyWhenIdle(string exe, bool manual)
        {
            bool windowsOpen = Application.OpenForms.Cast<Form>().Any(f => f.Visible && !(f is Dock) && f.GetType().Name != "Toast");
            if (!manual && (windowsOpen || IdleSec() < 30))
            {
                var t = new System.Windows.Forms.Timer { Interval = 60000 };
                t.Tick += (s, e) => { t.Stop(); t.Dispose(); ApplyWhenIdle(exe, false); };
                t.Start();
                return;
            }
            try
            {
                try { host.Plan.FlushAll(); } catch { }
                Program.Log("새 판으로 바꾸기 시작");
                Program.MarkUpdating();
                Process.Start(new ProcessStartInfo(exe, "--update") { UseShellExecute = true, WorkingDirectory = Path.GetDirectoryName(exe) });
            }
            catch (Exception ex) { Program.Log("새 판 바꾸기 실패: " + ex.Message); }
        }
    }
}
