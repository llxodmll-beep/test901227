// 파일 목록(색인): 컴퓨터 안의 파일 이름을 메모리에 담아 두고 바로 찾는다.
using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.IO;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

namespace QuickFind
{
    class FileIndex
    {
        public const byte DIR = 1, DEL = 2;
        public readonly object Sync = new object();
        public string[] Name = new string[1 << 16];
        public int[] Parent = new int[1 << 16];
        public long[] Size = new long[1 << 16];
        public long[] Time = new long[1 << 16];
        public byte[] Flag = new byte[1 << 16];
        public int[] FirstChild = new int[1 << 16];
        public int[] NextSib = new int[1 << 16];
        public int Count;
        public int Version;                 // 내용이 바뀔 때마다 올라감
        public int FileCount, DirCount;
        public readonly Dictionary<string, int> Dirs = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase);
        public readonly bool IncludeAll;    // 시스템 · 프로그램 · 숨김 폴더도 넣었는지

        public FileIndex(bool includeAll) { IncludeAll = includeAll; }

        // ── 넣기 ─────────────────────────────────────────
        public int Add(string name, int parent, long size, long time, byte flag, string dirPath)
        {
            if (Count == Name.Length) Grow();
            int i = Count++;
            Name[i] = name; Parent[i] = parent; Size[i] = size; Time[i] = time; Flag[i] = flag;
            FirstChild[i] = -1;
            if (parent >= 0) { NextSib[i] = FirstChild[parent]; FirstChild[parent] = i; } else NextSib[i] = -1;
            if ((flag & DIR) != 0) { DirCount++; if (dirPath != null) Dirs[dirPath] = i; } else FileCount++;
            Version++;
            return i;
        }

        void Grow()
        {
            int n = Name.Length * 2;
            Array.Resize(ref Name, n); Array.Resize(ref Parent, n); Array.Resize(ref Size, n);
            Array.Resize(ref Time, n); Array.Resize(ref Flag, n); Array.Resize(ref FirstChild, n); Array.Resize(ref NextSib, n);
        }

        public static string Key(string path)
        {
            return path.TrimEnd('\\');
        }

        public string FullPath(int i)
        {
            if (Parent[i] < 0) return Name[i] + "\\";
            var parts = new List<string>();
            for (int p = i; p >= 0; p = Parent[p]) parts.Add(Name[p]);
            parts.Reverse();
            return string.Join("\\", parts);
        }

        public string FolderOf(int i)
        {
            int p = Parent[i];
            return p < 0 ? "" : FullPath(p);
        }

        /// <summary>자기와 위 폴더가 모두 지워지지 않았는가</summary>
        public bool Alive(int i)
        {
            for (int p = i; p >= 0; p = Parent[p]) if ((Flag[p] & DEL) != 0) return false;
            return true;
        }

        public int FindChild(int parent, string name)
        {
            for (int c = FirstChild[parent]; c >= 0; c = NextSib[c])
                if ((Flag[c] & DEL) == 0 && string.Equals(Name[c], name, StringComparison.OrdinalIgnoreCase)) return c;
            return -1;
        }

        // ── 무엇을 뺄지 ───────────────────────────────────
        static readonly HashSet<string> RootSkip = new HashSet<string>(StringComparer.OrdinalIgnoreCase) {
            "Windows", "Program Files", "Program Files (x86)", "ProgramData", "$Recycle.Bin", "System Volume Information",
            "Recovery", "$WinREAgent", "PerfLogs", "Config.Msi", "MSOCache", "$SysReset", "$Windows.~BT", "$Windows.~WS",
            "Windows.old", "OneDriveTemp"
        };

        public bool SkipEntry(int parent, string name, uint attr)
        {
            if (IncludeAll) return false;
            if ((attr & Native.ATTR_HIDDEN) != 0) return true;
            if (parent >= 0 && Parent[parent] < 0 && (attr & Native.ATTR_DIR) != 0 && RootSkip.Contains(name)) return true;
            return false;
        }

        /// <summary>바뀜 알림이 온 경로를 무시할지 (빠른 1차 거름)</summary>
        public bool SkipPath(string path)
        {
            if (IncludeAll) return false;
            if (path.IndexOf("\\AppData\\", StringComparison.OrdinalIgnoreCase) >= 0) return true;
            if (path.IndexOf("\\$Recycle.Bin", StringComparison.OrdinalIgnoreCase) >= 0) return true;
            if (path.IndexOf("\\System Volume Information", StringComparison.OrdinalIgnoreCase) >= 0) return true;
            int a = path.IndexOf('\\');
            if (a < 0) return false;
            int b = path.IndexOf('\\', a + 1);
            string first = b < 0 ? path.Substring(a + 1) : path.Substring(a + 1, b - a - 1);
            return RootSkip.Contains(first);
        }

        // ── 훑기 ─────────────────────────────────────────
        struct Found { public string Name; public uint Attr; public long Size, Time; }

        static bool IsWindows = Environment.OSVersion.Platform == PlatformID.Win32NT;

        static List<Found> ListDir(string path)
        {
            var list = new List<Found>();
            if (IsWindows)
            {
                Native.WIN32_FIND_DATA d;
                string p = path.StartsWith("\\\\") ? path : "\\\\?\\" + path;
                IntPtr h = Native.FindFirstFileExW(p.TrimEnd('\\') + "\\*", 1, out d, 0, IntPtr.Zero, 2);
                if (h == new IntPtr(-1)) return list;
                try
                {
                    do
                    {
                        string n = d.cFileName;
                        if (n == "." || n == "..") continue;
                        uint a = d.dwFileAttributes;
                        // 다른 폴더로 이어지는 연결 폴더(정션 · 심볼릭 링크)는 건너뜀 → 같은 파일이 두 번 나오거나 끝없이 도는 일 방지
                        if ((a & Native.ATTR_DIR) != 0 && (a & Native.ATTR_REPARSE) != 0 &&
                            (d.dwReserved0 == Native.TAG_MOUNT || d.dwReserved0 == Native.TAG_SYMLINK)) continue;
                        Found f;
                        f.Name = n; f.Attr = a;
                        f.Size = ((long)d.nFileSizeHigh << 32) | d.nFileSizeLow;
                        f.Time = d.ftLastWriteTime;
                        list.Add(f);
                    } while (Native.FindNextFileW(h, out d));
                }
                finally { Native.FindClose(h); }
            }
            else
            {
                // 윈도우가 아닌 곳(시험용)
                try
                {
                    foreach (var e in new DirectoryInfo(path.Replace('\\', '/')).EnumerateFileSystemInfos())
                    {
                        Found f; f.Name = e.Name;
                        bool dir = (e.Attributes & FileAttributes.Directory) != 0;
                        if (dir && (e.Attributes & FileAttributes.ReparsePoint) != 0) continue;
                        f.Attr = (uint)e.Attributes;
                        f.Size = dir ? 0 : ((FileInfo)e).Length;
                        f.Time = e.LastWriteTimeUtc.ToFileTimeUtc();
                        list.Add(f);
                    }
                }
                catch { }
            }
            return list;
        }

        /// <summary>폴더 하나와 그 아래를 모두 훑어 넣는다. threads 개가 함께 읽는다(SSD 에서 빨라짐).</summary>
        public void ScanTree(int dirIdx, string dirPath, Action<int> progress, Func<bool> cancel, int threads = 1)
        {
            var stack = new Stack<KeyValuePair<int, string>>();
            stack.Push(new KeyValuePair<int, string>(dirIdx, dirPath));
            var qlock = new object();
            int pending = 1;            // 줄에 있거나 읽는 중인 폴더 수
            int seen = 0;
            bool stop = false;
            ThreadStart work = () =>
            {
                while (true)
                {
                    KeyValuePair<int, string> top;
                    lock (qlock)
                    {
                        while (stack.Count == 0 && pending > 0 && !stop) Monitor.Wait(qlock);
                        if (stack.Count == 0 || stop) { Monitor.PulseAll(qlock); return; }
                        top = stack.Pop();
                    }
                    var subdirs = new List<KeyValuePair<int, string>>();
                    if (!(cancel != null && cancel()))
                    {
                        var items = ListDir(top.Value);
                        string basePath = top.Value.TrimEnd('\\');
                        lock (Sync)
                        {
                            foreach (var f in items)
                            {
                                bool isDir = (f.Attr & Native.ATTR_DIR) != 0;
                                if (SkipEntry(top.Key, f.Name, f.Attr)) continue;
                                string full = basePath + "\\" + f.Name;
                                int i = Add(f.Name, top.Key, isDir ? 0 : f.Size, f.Time, isDir ? DIR : (byte)0, isDir ? full : null);
                                if (isDir) subdirs.Add(new KeyValuePair<int, string>(i, full));
                            }
                        }
                        if (progress != null && Interlocked.Add(ref seen, items.Count) > 2000) { seen = 0; progress(Count); }
                    }
                    else stop = true;
                    lock (qlock)
                    {
                        for (int k = subdirs.Count - 1; k >= 0; k--) stack.Push(subdirs[k]);
                        pending += subdirs.Count - 1;
                        Monitor.PulseAll(qlock);
                    }
                }
            };
            int n = Math.Max(1, threads);
            var ts = new Thread[n - 1];
            for (int t = 0; t < ts.Length; t++) { ts[t] = new Thread(QuickFind.Bg.Safe("scan-worker", work)); ts[t].IsBackground = true; ts[t].Priority = ThreadPriority.BelowNormal; ts[t].Start(); }
            work();
            foreach (var t in ts) t.Join();
            if (progress != null) progress(Count);
        }

        public static int ScanThreads { get { return Math.Max(2, Math.Min(8, Environment.ProcessorCount)); } }

        public int AddRoot(string root)
        {
            string name = root.TrimEnd('\\');
            lock (Sync) return Add(name, -1, 0, 0, DIR, name);
        }

        // ── 바뀜 반영 ────────────────────────────────────
        public int FindPath(string path, out int parent)
        {
            parent = -1;
            string dir = Path.GetDirectoryName(path);
            if (dir == null) return -1;
            if (!Dirs.TryGetValue(Key(dir), out parent)) { parent = -1; return -1; }
            return FindChild(parent, Path.GetFileName(path));
        }

        public void OnDeleted(string path)
        {
            lock (Sync)
            {
                int parent; int i = FindPath(path, out parent);
                if (i < 0) return;
                Flag[i] |= DEL; Version++;
                if ((Flag[i] & DIR) != 0) { Dirs.Remove(Key(path)); DirCount--; } else FileCount--;
            }
        }

        public void OnCreated(string path)
        {
            if (SkipPath(path)) return;
            FileSystemInfo info;
            try
            {
                if (Directory.Exists(path)) info = new DirectoryInfo(path);
                else if (File.Exists(path)) info = new FileInfo(path);
                else return;
            }
            catch { return; }
            bool isDir = info is DirectoryInfo;
            int idx; string full;
            lock (Sync)
            {
                int parent; int old = FindPath(path, out parent);
                if (parent < 0 || !Alive(parent)) return;
                uint attr = (uint)info.Attributes;
                if (SkipEntry(parent, info.Name, attr)) return;
                if (old >= 0)
                {
                    if (!isDir) { Size[old] = ((FileInfo)info).Length; Time[old] = info.LastWriteTimeUtc.ToFileTimeUtc(); Version++; }
                    return;
                }
                full = Key(path);
                idx = Add(info.Name, parent, isDir ? 0 : ((FileInfo)info).Length, info.LastWriteTimeUtc.ToFileTimeUtc(), isDir ? DIR : (byte)0, isDir ? full : null);
            }
            if (isDir) ScanTree(idx, full, null, null);   // 통째로 옮겨 온 폴더 안도 넣음
        }

        public void OnChanged(string path)
        {
            if (SkipPath(path)) return;
            lock (Sync)
            {
                int parent; int i = FindPath(path, out parent);
                if (i < 0 || (Flag[i] & DIR) != 0) return;
                try
                {
                    var fi = new FileInfo(path);
                    if (!fi.Exists) return;
                    Size[i] = fi.Length; Time[i] = fi.LastWriteTimeUtc.ToFileTimeUtc(); Version++;
                }
                catch { }
            }
        }

        // ── 저장 · 불러오기 (다음에 켤 때 바로 찾을 수 있게) ──────────
        const string MAGIC = "QF1";

        public void Save(string file)
        {
            string tmp = file + ".tmp";
            lock (Sync)
            {
                var map = new int[Count];
                using (var w = new BinaryWriter(new BufferedStream(File.Create(tmp), 1 << 16), Encoding.UTF8))
                {
                    w.Write(MAGIC); w.Write(IncludeAll);
                    int k = 0;
                    for (int i = 0; i < Count; i++)
                    {
                        map[i] = -1;
                        if ((Flag[i] & DEL) != 0) continue;
                        int p = Parent[i];
                        if (p >= 0 && map[p] < 0) continue;     // 지운 폴더 안
                        map[i] = k++;
                    }
                    w.Write(k);
                    for (int i = 0; i < Count; i++)
                    {
                        if (map[i] < 0) continue;
                        w.Write(Name[i]);
                        w.Write(Parent[i] < 0 ? -1 : map[Parent[i]]);
                        w.Write(Size[i]); w.Write(Time[i]); w.Write(Flag[i]);
                    }
                }
            }
            if (File.Exists(file)) File.Delete(file);
            File.Move(tmp, file);
        }

        public static FileIndex Load(string file)
        {
            using (var r = new BinaryReader(new BufferedStream(File.OpenRead(file), 1 << 16), Encoding.UTF8))
            {
                if (r.ReadString() != MAGIC) return null;
                var x = new FileIndex(r.ReadBoolean());
                int n = r.ReadInt32();
                var paths = new string[n];
                for (int i = 0; i < n; i++)
                {
                    string name = r.ReadString(); int p = r.ReadInt32();
                    long size = r.ReadInt64(), time = r.ReadInt64(); byte flag = r.ReadByte();
                    string path = null;
                    if ((flag & DIR) != 0) path = p < 0 ? name : paths[p] + "\\" + name;
                    paths[i] = path;
                    x.Add(name, p, size, time, flag, path);
                }
                return x;
            }
        }
    }

    // ── 찾기 ─────────────────────────────────────────────
    static class Finder
    {
        public static readonly string[] CatNames = { "전체", "한글", "PDF", "엑셀", "PPT", "워드", "그림", "영상", "폴더" };
        static readonly string[][] CatExt = {
            null,
            new[] { "hwp", "hwpx", "hwt", "hml" },
            new[] { "pdf" },
            new[] { "xls", "xlsx", "xlsm", "csv", "cell" },
            new[] { "ppt", "pptx", "pps", "ppsx", "show" },
            new[] { "doc", "docx", "rtf", "txt", "odt" },
            new[] { "jpg", "jpeg", "png", "gif", "bmp", "heic", "webp", "tif", "tiff", "svg" },
            new[] { "mp4", "mov", "avi", "wmv", "mkv", "m4v", "webm", "mts" },
            null
        };
        public const int CAT_DIR = 8;
        static readonly HashSet<string>[] CatSet = BuildSets();
        static HashSet<string>[] BuildSets()
        {
            var s = new HashSet<string>[CatExt.Length];
            for (int i = 0; i < s.Length; i++) if (CatExt[i] != null) s[i] = new HashSet<string>(CatExt[i], StringComparer.OrdinalIgnoreCase);
            return s;
        }

        public static bool CatOkFile(string name, int cat) { return cat != CAT_DIR && CatOk(name, false, cat); }
        static bool CatOk(string name, bool isDir, int cat)
        {
            if (cat == 0) return true;
            if (cat == CAT_DIR) return isDir;
            if (isDir) return false;
            int d = name.LastIndexOf('.');
            if (d < 0) return false;
            return CatSet[cat].Contains(name.Substring(d + 1));
        }

        // 초성: ㄱ ㄲ ㄴ ㄷ ㄸ ㄹ ㅁ ㅂ ㅃ ㅅ ㅆ ㅇ ㅈ ㅉ ㅊ ㅋ ㅌ ㅍ ㅎ
        static readonly char[] Cho = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ".ToCharArray();
        static bool IsJamo(char c) { return c >= 'ㄱ' && c <= 'ㅎ'; }
        public static char ChoOf(char c)
        {
            if (c >= '가' && c <= '힣') return Cho[(c - '가') / 588];
            return c;
        }
        static bool HasJamo(string t) { foreach (char c in t) if (IsJamo(c)) return true; return false; }

        static bool MatchAt(string name, int pos, string term)
        {
            for (int k = 0; k < term.Length; k++)
            {
                char tc = term[k], nc = name[pos + k];
                if (IsJamo(tc)) { if (ChoOf(nc) != tc && nc != tc) return false; }
                else if (char.ToLowerInvariant(tc) != char.ToLowerInvariant(nc)) return false;
            }
            return true;
        }

        public static int IndexOfTerm(string name, string term, bool jamo)
        {
            if (!jamo) return name.IndexOf(term, StringComparison.OrdinalIgnoreCase);
            for (int pos = 0; pos + term.Length <= name.Length; pos++) if (MatchAt(name, pos, term)) return pos;
            return -1;
        }

        const long MAXT = (1L << 58) - 1;

        /// <summary>찾기. 띄어 쓴 낱말은 모두 들어 있어야 한다. 내가 자주 · 최근에 연 파일 → 앞에서 맞는 이름 → 최근 수정 순.</summary>
        public static int[] Search(FileIndex x, string query, int cat, int max, out int total)
        {
            string[] terms = (query ?? "").Split(new[] { ' ', '\t', '　' }, StringSplitOptions.RemoveEmptyEntries);
            var jamo = new bool[terms.Length];
            for (int t = 0; t < terms.Length; t++) jamo[t] = HasJamo(terms[t]);
            var used = Usage.Snapshot();
            lock (x.Sync)
            {
                int n = x.Count;
                const int CH = 1 << 15;
                var bag = new ConcurrentBag<List<int>>();
                Parallel.For(0, (n + CH - 1) / CH, c =>
                {
                    var l = new List<int>();
                    int end = Math.Min(n, (c + 1) * CH);
                    for (int i = c * CH; i < end; i++)
                    {
                        byte f = x.Flag[i];
                        if ((f & FileIndex.DEL) != 0 || x.Parent[i] < 0) continue;
                        string nm = x.Name[i];
                        bool isDir = (f & FileIndex.DIR) != 0;
                        if (!CatOk(nm, isDir, cat)) continue;
                        if (terms.Length == 0 && isDir && cat != CAT_DIR) continue;   // 빈 칸이면 최근 파일만
                        bool ok = true;
                        for (int t = 0; t < terms.Length; t++) if (IndexOfTerm(nm, terms[t], jamo[t]) < 0) { ok = false; break; }
                        if (ok && x.Alive(i)) l.Add(i);
                    }
                    if (l.Count > 0) bag.Add(l);
                });
                var all = new List<int>();
                foreach (var l in bag) all.AddRange(l);
                var arr = all.ToArray();
                total = arr.Length;
                var keys = new long[arr.Length];
                for (int k = 0; k < arr.Length; k++)
                {
                    int i = arr[k];
                    long rank = 2;
                    if (terms.Length > 0 && IndexOfTerm(x.Name[i], terms[0], jamo[0]) == 0) rank = 1;
                    long tm = Math.Max(0, Math.Min(MAXT, x.Time[i]));
                    if (used.HasName(x.Name[i]))
                    {
                        double sc = used.Score(x.FullPath(i));
                        if (sc > 0) { keys[k] = (long)((100 - Math.Min(99, sc)) * 1e9); continue; }   // 0번 층: 연 점수 높은 순
                    }
                    keys[k] = (terms.Length == 0 ? 1L << 58 : rank << 58) + (MAXT - tm);
                }
                Array.Sort(keys, arr);
                if (arr.Length > max) Array.Resize(ref arr, max);
                return arr;
            }
        }
    }
}
