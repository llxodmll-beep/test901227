// 프로그램 전체 흐름: 목록 만들기 · 바뀜 따라가기 · 단추와 검색창 · 설정
using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;

namespace QuickFind
{
    class Settings
    {
        readonly string file;
        readonly Dictionary<string, string> v = new Dictionary<string, string>();
        public Settings(string file)
        {
            this.file = file;
            try
            {
                if (File.Exists(file))
                    foreach (var line in File.ReadAllLines(file))
                    {
                        int e = line.IndexOf('=');
                        if (e > 0) v[line.Substring(0, e)] = line.Substring(e + 1);
                    }
            }
            catch { }
        }
        public string Get(string k, string d) { string s; return v.TryGetValue(k, out s) ? s : d; }
        public int GetInt(string k, int d) { int n; return int.TryParse(Get(k, ""), out n) ? n : d; }
        public bool GetBool(string k, bool d) { string s = Get(k, ""); return s == "" ? d : s == "1"; }
        public void Set(string k, object val)
        {
            v[k] = val is bool ? ((bool)val ? "1" : "0") : Convert.ToString(val);
            try
            {
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                File.WriteAllLines(file, v.Select(p => p.Key + "=" + p.Value).ToArray());
            }
            catch { }
        }
    }

    class App : ApplicationContext
    {
        public const string Title = "빠른 파일 찾기";
        public const string Version = "1.1";
        public static readonly string DataDir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "QuickFind");
        static readonly string CacheFile = Path.Combine(DataDir, "index.bin");
        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";

        public readonly Settings Cfg = new Settings(Path.Combine(DataDir, "settings.ini"));
        public volatile FileIndex Index;
        public ContentIndex Content;               // 본문 목록(문서 안 글)
        volatile bool quitting;
        public volatile bool Scanning;
        public int ScanCount;
        public event Action Changed;              // 목록 상태가 바뀌면 (화면 글 갱신용)

        public FloatButton Button;
        public SearchForm Search;
        /// <summary>합친 프로그램(TAE 업무 도구) 안에서 돌 때: 단추는 그쪽이 그리고, 검색창은 그쪽 단추 옆에 뜬다</summary>
        public static bool Hosted;
        public static Func<Rectangle> HostAnchor;
        readonly Control ui;                      // 화면 쪽 일 넘기기용
        readonly List<FileSystemWatcher> watchers = new List<FileSystemWatcher>();
        readonly ConcurrentQueue<KeyValuePair<char, string>> events = new ConcurrentQueue<KeyValuePair<char, string>>();
        readonly System.Threading.Timer applyTimer;
        int dirtyVersion = -1;
        DateTime lastSave = DateTime.Now;
        DateTime lastOverflowScan = DateTime.MinValue;
        int scanToken;

        public App(string demoQuery)
        {
            ui = new Control(); ui.CreateControl();
            Directory.CreateDirectory(DataDir);
            Usage.Load(demoQuery != null ? null : Path.Combine(DataDir, "opened.txt"));   // 체험(시험)할 때는 기록하지 않음
            Index = new FileIndex(IncludeAll);
            try { if (File.Exists(CacheFile)) { var c = FileIndex.Load(CacheFile); if (c != null && c.IncludeAll == IncludeAll) Index = c; } }
            catch { }
            dirtyVersion = Index.Version;
            Content = new ContentIndex(Path.Combine(DataDir, "content.bin"));
            Content.Changed += FireChanged;
            StartContentLoop(demoQuery != null);

            Search = new SearchForm(this);
            if (!Hosted) { Button = new FloatButton(this); Button.Show(); }
            applyTimer = new System.Threading.Timer(QuickFind.Bg.Safe("apply", _ => ApplyEvents()), null, 1500, 1500);

            // 처음에는 저장해 둔 목록으로 바로 찾고, 뒤에서 새로 훑어 최신으로 바꾼다
            StartScan(Index.Count == 0 ? 0 : 2500);
            if (demoQuery != null) ui.BeginInvoke(new Action(() =>
            {
                ShowSearch(); Search.SetQuery(demoQuery);
                var pick = Environment.GetEnvironmentVariable("TAETOOLS_DEMO_PICK");
                if (pick != null)
                {
                    var t2 = new System.Windows.Forms.Timer { Interval = 4000 };
                    t2.Tick += (s, e) => { t2.Stop(); Search.SetQuery(demoQuery); Search.DemoPick(int.Parse(pick)); };
                    t2.Start();
                }
                if (Environment.GetEnvironmentVariable("TAETOOLS_DEMO_USED") != null)
                {
                    var t = new System.Windows.Forms.Timer { Interval = 3000 };
                    t.Tick += (s, e) => { t.Stop(); Search.DemoUse(2); };
                    t.Start();
                }
            }));
        }

        public bool IncludeAll { get { return Cfg.GetBool("includeAll", false); } }

        public void Post(Action a)
        {
            try { if (ui.IsHandleCreated) ui.BeginInvoke(a); } catch { }
        }
        void FireChanged() { Post(() => { var h = Changed; if (h != null) h(); }); }

        // ── 목록 만들기 ──────────────────────────────────
        public static List<string> Roots()
        {
            var list = new List<string>();
            foreach (var d in DriveInfo.GetDrives())
            {
                try
                {
                    if ((d.DriveType == DriveType.Fixed || d.DriveType == DriveType.Removable) && d.IsReady) list.Add(d.Name);
                }
                catch { }
            }
            return list;
        }

        public void StartScan(int delayMs)
        {
            int token = Interlocked.Increment(ref scanToken);
            var th = new Thread(QuickFind.Bg.Safe("scan", () =>
            {
                if (delayMs > 0) Thread.Sleep(delayMs);
                if (token != scanToken) return;
                Scanning = true; ScanCount = 0; FireChanged();
                var fresh = new FileIndex(IncludeAll);
                bool firstTime = Index.Count == 0 || Index.IncludeAll != fresh.IncludeAll;
                if (firstTime) Index = fresh;           // 처음이면 훑는 대로 바로 찾을 수 있게
                var roots = Roots();
                StopWatchers();
                StartWatchers(roots);                    // 훑는 동안 바뀐 것은 줄에 쌓였다가 끝나면 반영
                var lastUi = DateTime.Now;
                // 드라이브마다 따로, 드라이브 안에서도 여러 폴더를 함께 읽음
                var drives = new List<Thread>();
                foreach (var r in roots)
                {
                    string root = r;
                    int ri = fresh.AddRoot(root);
                    var dt = new Thread(QuickFind.Bg.Safe("scan-drive", () => fresh.ScanTree(ri, root.TrimEnd('\\'), n =>
                    {
                        ScanCount = n;
                        if ((DateTime.Now - lastUi).TotalMilliseconds > 400) { lastUi = DateTime.Now; FireChanged(); }
                    }, () => token != scanToken, FileIndex.ScanThreads)));
                    dt.IsBackground = true; dt.Priority = ThreadPriority.BelowNormal; dt.Start();
                    drives.Add(dt);
                }
                foreach (var dt in drives) dt.Join();
                if (token != scanToken) return;
                Index = fresh;
                Scanning = false;
                ApplyEvents();
                SaveNow();
                FireChanged();
            }));
            th.IsBackground = true;
            th.Priority = ThreadPriority.BelowNormal;
            th.Start();
        }

        /// <summary>본문 목록: 파일 목록을 다 만든 뒤 뒤에서 천천히 문서를 읽고, 그 뒤로는 3분마다 바뀐 문서만 다시 읽는다</summary>
        void StartContentLoop(bool demo)
        {
            if (Environment.GetEnvironmentVariable("TAETOOLS_NO_BODY") != null) return;
            var th = new Thread(QuickFind.Bg.Safe("content", () =>
            {
                Thread.Sleep(demo ? 500 : 8000);
                int seen = -1;
                while (!quitting)
                {
                    try
                    {
                        var x = Index;
                        if (!Scanning && x.Count > 0 && x.Version != seen)
                        {
                            seen = x.Version;
                            Content.Sync(x, () => quitting || Scanning || x != Index);
                        }
                    }
                    catch { }
                    for (int i = 0; i < (demo ? 10 : 180) && !quitting; i++) Thread.Sleep(1000);
                }
            }));
            th.IsBackground = true; th.Priority = ThreadPriority.Lowest; th.Start();
        }

        public void SaveNow()
        {
            try { var x = Index; x.Save(CacheFile); dirtyVersion = x.Version; lastSave = DateTime.Now; } catch { }
        }

        // ── 바뀜 따라가기 ────────────────────────────────
        void StartWatchers(List<string> roots)
        {
            foreach (var r in roots)
            {
                try
                {
                    var w = new FileSystemWatcher(r);
                    w.IncludeSubdirectories = true;
                    w.InternalBufferSize = 64 * 1024;
                    w.NotifyFilter = NotifyFilters.FileName | NotifyFilters.DirectoryName | NotifyFilters.LastWrite | NotifyFilters.Size;
                    w.Created += (s, e) => { try { events.Enqueue(new KeyValuePair<char, string>('C', e.FullPath)); } catch { } };
                    w.Deleted += (s, e) => { try { events.Enqueue(new KeyValuePair<char, string>('D', e.FullPath)); } catch { } };
                    w.Changed += (s, e) => { try { events.Enqueue(new KeyValuePair<char, string>('M', e.FullPath)); } catch { } };
                    w.Renamed += (s, e) =>
                    {
                        try { events.Enqueue(new KeyValuePair<char, string>('D', e.OldFullPath)); events.Enqueue(new KeyValuePair<char, string>('C', e.FullPath)); } catch { }
                    };
                    w.Error += (s, e) =>
                    {
                        // 한꺼번에 너무 많이 바뀌면 알림을 놓칠 수 있음 → 다시 훑기 (10분에 한 번까지)
                        try { if (!Scanning && (DateTime.Now - lastOverflowScan).TotalMinutes > 10) { lastOverflowScan = DateTime.Now; StartScan(5000); } } catch { }
                    };
                    w.EnableRaisingEvents = true;
                    lock (watchers) watchers.Add(w);
                }
                catch { }
            }
        }

        void StopWatchers()
        {
            lock (watchers) { foreach (var w in watchers) { try { w.Dispose(); } catch { } } watchers.Clear(); }
        }

        int applying;
        void ApplyEvents()
        {
            if (Scanning) return;
            if (Interlocked.Exchange(ref applying, 1) == 1) return;
            try
            {
                var x = Index;
                bool any = false;
                KeyValuePair<char, string> ev;
                int budget = 20000;
                while (budget-- > 0 && events.TryDequeue(out ev))
                {
                    any = true;
                    try
                    {
                        if (ev.Key == 'C') x.OnCreated(ev.Value);
                        else if (ev.Key == 'D') x.OnDeleted(ev.Value);
                        else x.OnChanged(ev.Value);
                    }
                    catch { }
                }
                if (any) FireChanged();
                if (x.Version != dirtyVersion && (DateTime.Now - lastSave).TotalMinutes > 10) SaveNow();
            }
            finally { applying = 0; }
        }

        // ── 화면 ─────────────────────────────────────────
        public void ShowSearch()
        {
            Search.ShowNear(Hosted && HostAnchor != null ? HostAnchor() : Button.Bounds);
        }

        public void ToggleSearch()
        {
            if (Search.Visible && Search.ContainsFocus) Search.Hide();
            else ShowSearch();
        }

        public bool AutoStart
        {
            get
            {
                try { using (var k = Registry.CurrentUser.OpenSubKey(RunKey)) return k != null && k.GetValue("QuickFind") != null; }
                catch { return false; }
            }
            set
            {
                try
                {
                    using (var k = Registry.CurrentUser.CreateSubKey(RunKey))
                    {
                        if (value) k.SetValue("QuickFind", "\"" + Application.ExecutablePath + "\"");
                        else k.DeleteValue("QuickFind", false);
                    }
                }
                catch (Exception ex) { MessageBox.Show("자동 실행 설정을 바꾸지 못했습니다.\n" + ex.Message, Title); }
            }
        }

        public void SetIncludeAll(bool on)
        {
            Cfg.Set("includeAll", on);
            Index = new FileIndex(on);
            StartScan(0);
        }

        public void Quit()
        {
            quitting = true;
            StopWatchers();
            try { applyTimer.Dispose(); } catch { }
            if (!Scanning && Index.Version != dirtyVersion) SaveNow();
            if (Button != null) Button.Close();
            Search.Close();
            if (!Hosted) ExitThread();
        }
    }
}
