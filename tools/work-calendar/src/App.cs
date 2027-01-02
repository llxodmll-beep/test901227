// 프로그램 전체 흐름: 단추 · 달력 창 · 구글 연결 · 자동으로 다시 받기 · 알림
using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Windows.Forms;
using Microsoft.Win32;

namespace TaePlan
{
    class App : ApplicationContext
    {
        public const string Title = "업무 달력";
        public const string Version = "1.0";
        public static readonly string DataDir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TaePlan");
        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";

        public readonly Settings Cfg = new Settings(Path.Combine(DataDir, "settings.ini"));
        public readonly Store Store;
        public readonly MemoStore Memo;
        public readonly bool Demo;
        public FloatButton Button;
        public static bool Hosted;
        public static Func<Rectangle> HostAnchor;
        public static Action HostChanged;           // 오늘 일정 개수 등이 바뀌면 합친 프로그램의 단추를 다시 그림
        public Rectangle Anchor { get { return Hosted && HostAnchor != null ? HostAnchor() : Button.Bounds; } }
        void Redraw() { if (Hosted) { if (HostChanged != null) HostChanged(); } else if (Button != null) Button.Render(); }
        MainForm main;
        readonly Control ui;
        readonly Timer syncTimer = new Timer(), alarmTimer = new Timer();
        readonly HashSet<string> alarmed = new HashSet<string>();
        DateTime lastRefresh = DateTime.MinValue;

        public App(bool demo)
        {
            Demo = demo; DemoTrace.On = demo;
            ui = new Control(); ui.CreateControl();
            Directory.CreateDirectory(DataDir);
            IBackend b;
            local = new LocalBackend(Path.Combine(DataDir, "local.json"));
            var gas = new Gas { Url = Cfg.Get("url", ""), Token = Cfg.Get("token", "") };
            if (demo) b = new DemoBackend(DateTime.Today);
            else if (gas.Ready) b = gas;
            else b = local;                                   // 연결 전: 이 PC 에만 저장하며 바로 쓴다
            Store = new Store(b, demo ? null : Path.Combine(DataDir, "cache.json"), Post);
            // 표(2025~2027)에 없는 해의 공휴일은 구글 휴일 달력에서 받은 것으로 센다(근무일 계산용)
            Holidays.Extra = d => { foreach (var e in Store.Events.ToArray()) if (e.Holiday && e.OnDay(d)) return e.Title; return null; };
            Store.Changed += Redraw;
            // 메모: 이 PC 에 저장 + 구글이 연결되어 있으면 보이지 않는 메모 일정으로 PC 끼리 맞춘다(체험판은 따로)
            Memo = new MemoStore(demo ? Path.Combine(Path.GetTempPath(), "taeplan-demo-memo.json") : Path.Combine(DataDir, "memo.json"),
                () => { var g = Store.Backend as Gas; return !demo && g != null && g.Ready ? new GasMemoRemote(g) : null; }, Post);
            if (demo) { Memo.Text = ""; Memo.SetText("! 외부강의 신고 잊지 말기\n☐ 드론 교육장 후보지 공문 회신 확인\n☑ 1기 수료증 발급\n☐ XVR 시스템 점검 요청 (정보통신팀)\n교관 연락처는 공유 폴더 참고"); }

            if (!Hosted) { Button = new FloatButton(this); Button.Show(); }

            syncTimer.Interval = 5 * 60 * 1000;               // 5분마다 구글에서 다시 받기(휴대폰에서 넣은 일정 반영)
            syncTimer.Tick += (s, e) => { Refresh(true); Memo.Sync(); };
            syncTimer.Start();
            alarmTimer.Interval = 30 * 1000;
            alarmTimer.Tick += (s, e) => CheckAlarms();
            alarmTimer.Start();
            // 날짜가 바뀌면 단추의 날짜 · 개수도 바뀌도록 1분마다 다시 그림
            var tick = new Timer { Interval = 60 * 1000 };
            tick.Tick += (s, e) => Redraw();
            tick.Start();

            Refresh(true);
            Memo.Sync();
        }

        public void Post(Action a)
        {
            try { if (ui.IsHandleCreated) ui.BeginInvoke(a); } catch { }
        }

        readonly LocalBackend local;
        /// <summary>구글 캘린더에 이어져 있는가(아니면 이 PC 에만 저장)</summary>
        public bool Connected { get { return Demo || Store.Backend is Gas; } }

        public bool AutoStart
        {
            get { try { using (var k = Registry.CurrentUser.OpenSubKey(RunKey)) return k != null && k.GetValue("TaePlan") != null; } catch { return false; } }
            set
            {
                try
                {
                    using (var k = Registry.CurrentUser.CreateSubKey(RunKey))
                        if (value) k.SetValue("TaePlan", "\"" + Application.ExecutablePath + "\""); else k.DeleteValue("TaePlan", false);
                }
                catch { }
            }
        }

        public bool Alarms { get { return Cfg.GetBool("alarm", true); } set { Cfg.Set("alarm", value); } }

        // ── 창 ───────────────────────────────────────────
        MainForm Main { get { if (main == null || main.IsDisposed) main = new MainForm(this); return main; } }
        public bool MainVisible { get { return main != null && !main.IsDisposed && main.Visible; } }
        public void ShowMain() { Main.ShowWindow(); }
        public bool MainActive { get { return MainVisible && Native.GetForegroundWindow() == main.Handle; } }
        public void ToggleMain(bool wasActive) { if (wasActive && MainVisible) main.Hide(); else ShowMain(); }
        public void DemoKit(DateTime d) { ShowMain(); main.OpenKit(d); }
        public void NewEventToday() { ShowMain(); main.NewEvent(DateTime.Today); }
        public void OpenJump() { ShowMain(); main.OpenJump(); }
        public void DemoWeek() { ShowMain(); main.DemoWeek(); }
        public void OpenFind(string q) { ShowMain(); main.OpenFind(q); }
        public void OpenOverdue() { ShowMain(); main.OpenOverdue(); }
        public void OpenGlance() { ShowMain(); main.OpenGlance(); }
        public string WeekReportText() { return WeekReport.Build(Store.Events, WeekReport.Monday(DateTime.Today), DateTime.Today); }
        /// <summary>시험 화면용: 한 줄 입력칸에 글을 넣고 미리보기를 띄운다</summary>
        public void DemoQuick(string t) { ShowMain(); main.DemoQuick(t); }

        /// <summary>범위: 달력 창이 보고 있는 달 + 오늘부터 46일(마감 목록 · 알림용)</summary>
        public void Refresh(bool force)
        {
            DateTime from, to;
            if (main != null && !main.IsDisposed) { from = main.ViewFrom; to = main.ViewTo; }
            else
            {
                var m1 = new DateTime(DateTime.Today.Year, DateTime.Today.Month, 1);
                from = m1.AddDays(-(int)m1.DayOfWeek); to = DateTime.Today.AddDays(46);
                if (to < from.AddDays(42)) to = from.AddDays(42);
            }
            bool covered = Store.From != DateTime.MinValue && Store.From <= from && Store.To >= to;
            if (!force && covered && (DateTime.Now - lastRefresh).TotalSeconds < 60) return;
            lastRefresh = DateTime.Now;
            Store.Refresh(from, to);
        }

        // ── 구글 연결 ─────────────────────────────────────
        public void OpenSetup()
        {
            if (Demo) { MessageBox.Show("체험판(--demo)에서는 연결하지 않습니다.", Title); return; }
            float k; using (var g = System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;
            using (var f = new SetupForm(this, k)) f.ShowDialog(MainVisible ? (IWin32Window)main : null);
            if (main != null && !main.IsDisposed) main.Invalidate(true);
        }

        /// <summary>연결 전에도 이 PC 에 저장되므로 언제나 넣을 수 있다</summary>
        public bool EnsureConnected() { return true; }

        public void Connect(string url, string token)
        {
            Cfg.Set("url", url); Cfg.Set("token", token);
            var g = Store.Backend as Gas;
            if (g == null) { g = new Gas(); Store.Backend = g; }
            g.Url = url; g.Token = token;
            UploadLocal(g);
            Memo.Sync();
            Refresh(true);
        }

        /// <summary>연결 전에 이 PC 에 넣어 둔 일정을 구글 캘린더로 올린다</summary>
        void UploadLocal(Gas g)
        {
            if (Demo || local.Count == 0) return;
            var list = local.All();
            if (MessageBox.Show("연결하기 전에 이 PC 에 넣어 둔 일정 " + list.Count + "건을 구글 캘린더로 올릴까요?\n(올리면 휴대폰 · 네이버 캘린더에서도 보입니다)", Title, MessageBoxButtons.YesNo) != DialogResult.Yes) return;
            System.Threading.Tasks.Task.Factory.StartNew(() =>
            {
                int ok = 0; string err = null;
                foreach (var e in list)
                {
                    try { var c = e.Clone(); c.Id = null; c.Series = false; c.Cal = null; g.Save(c, null); ok++; }
                    catch (Exception ex) { err = ex.Message; break; }
                }
                Post(() =>
                {
                    if (err == null) { local.Clear(); Refresh(true); MessageBox.Show(ok + "건을 구글 캘린더로 올렸습니다.", Title); }
                    else MessageBox.Show(ok + "건을 올리다가 멈췄습니다. 남은 일정은 이 PC 에 그대로 있습니다.\n\n" + err, Title);
                });
            });
        }

        string Token
        {
            get
            {
                string t = Cfg.Get("token", "");
                if (t.Length < 20)
                {
                    var bytes = new byte[24];
                    using (var r = RandomNumberGenerator.Create()) r.GetBytes(bytes);
                    t = Convert.ToBase64String(bytes).Replace('+', 'A').Replace('/', 'B').TrimEnd('=');
                    Cfg.Set("token", t);
                }
                return t;
            }
        }

        /// <summary>구글 Apps Script 에 붙여 넣을 코드(이 PC 의 연결 암호가 들어감)</summary>
        public string ScriptCode()
        {
            using (var s = Assembly.GetExecutingAssembly().GetManifestResourceStream("Code.gs"))
            using (var r = new StreamReader(s, Encoding.UTF8))
                return r.ReadToEnd().Replace("__TOKEN__", Token);
        }

        public static string ShareCode(string url, string token)
        {
            return "TAEPLAN1:" + Convert.ToBase64String(Encoding.UTF8.GetBytes(url + "|" + token));
        }

        public static bool TryShareCode(string s, out string url, out string token)
        {
            url = token = null;
            s = (s ?? "").Trim();
            if (!s.StartsWith("TAEPLAN1:")) return false;
            try
            {
                var t = Encoding.UTF8.GetString(Convert.FromBase64String(s.Substring(9)));
                int i = t.IndexOf('|');
                if (i <= 0) return false;
                url = t.Substring(0, i); token = t.Substring(i + 1);
                return true;
            }
            catch { return false; }
        }

        // ── 오늘 일정 개수(단추에 표시) ─────────────────────
        public int TodayLeft
        {
            get
            {
                var now = DateTime.Now;
                return Store.OnDay(DateTime.Today).Count(e => !e.Holiday && !e.Done && (e.AllDay || e.End > now));
            }
        }

        public List<Ev> TodayList() { return Store.OnDay(DateTime.Today).Where(e => !e.Holiday).ToList(); }

        // ── 알림: 시작 10분 전 · 아침 첫 실행 때 오늘 요약 ─────
        void CheckAlarms()
        {
            if (!Alarms || Store.Events.Count == 0) return;
            var now = DateTime.Now;
            foreach (var e in Store.OnDay(DateTime.Today).ToList())
            {
                if (e.Holiday || e.AllDay || e.Done) continue;
                double min = (e.Start - now).TotalMinutes;
                string key = e.Key + "@" + e.Start.Ticks;
                if (min <= 10 && min > -1 && alarmed.Add(key))
                    Toast.Show(this, "곧 시작 · " + e.Start.ToString("tt h:mm"), e.CleanTitle + (string.IsNullOrEmpty(e.Loc) ? "" : "\n@ " + e.Loc), Cat.ColorOf(e), () => ShowMain());
            }
            string today = DateTime.Today.ToString("yyyy-MM-dd");
            // 시험(TAEPLAN_NOBRIEF=1)에서는 아침 알림이 단추 · 칸을 가려 마우스 시험을 막으므로 띄우지 않는다
            if (Cfg.Get("brief", "") != today && Store.LastSync.Date == DateTime.Today && Environment.GetEnvironmentVariable("TAEPLAN_NOBRIEF") != "1")
            {
                Cfg.Set("brief", today);
                var list = TodayList().Where(e => !e.Done).ToList();
                var dl = Store.Events.Where(e => Cat.IsDeadline(e) && !e.Done && e.Start.Date > DateTime.Today && e.Start.Date <= DateTime.Today.AddDays(3))
                    .GroupBy(e => e.Key).Select(g => g.First()).OrderBy(e => e.Start).ToList();
                if (list.Count == 0 && dl.Count == 0) return;
                var sb = new StringBuilder();
                foreach (var e in list.Take(4)) sb.AppendLine((e.AllDay ? "종일" : e.Start.ToString("HH:mm")) + "  " + e.CleanTitle);
                if (list.Count > 4) sb.AppendLine("… 외 " + (list.Count - 4) + "건");
                foreach (var e in dl.Take(2)) sb.AppendLine("D-" + (e.Start.Date - DateTime.Today).Days + "  " + e.CleanTitle);
                Toast.Show(this, "오늘 일정 " + list.Count + "건" + (dl.Count > 0 ? " · 다가오는 마감 " + dl.Count + "건" : ""), sb.ToString().TrimEnd(), Theme.Cyan, () => ShowMain());
            }
        }

        /// <summary>메모 칸에 치던 글을 바로 저장(새 판으로 바꾸기 · 끝내기 전에)</summary>
        public void FlushAll() { try { if (main != null && !main.IsDisposed) main.FlushMemo(); } catch { } }

        public void Quit()
        {
            FlushAll();
            syncTimer.Stop(); alarmTimer.Stop();
            try { if (main != null && !main.IsDisposed) main.ReallyClose(); } catch { }
            try { if (Button != null) Button.Close(); } catch { }
            if (!Hosted) ExitThread();
        }
    }
}
