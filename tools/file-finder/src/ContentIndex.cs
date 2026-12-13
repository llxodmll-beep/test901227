// 본문 목록: 문서 파일(한글 · PDF · 워드 · 엑셀 · PPT · 글)의 안쪽 글을 이 PC 안에 압축해 모아 두고, 낱말로 찾는다.
// · 처음 한 번은 문서를 하나씩 읽느라 시간이 걸린다(뒤에서 천천히). 그다음부터는 바뀐 파일만 다시 읽는다.
// · 모은 글은 %LOCALAPPDATA%\QuickFind\content.bin 에만 둔다(인터넷으로 보내지 않음).
using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

namespace QuickFind
{
    class ContentIndex
    {
        class Doc { public string Path; public long Time, Size; public byte[] Z; }   // Z = 압축한 글(UTF-8). 읽지 못한 파일은 null
        readonly Dictionary<string, Doc> docs = new Dictionary<string, Doc>(StringComparer.OrdinalIgnoreCase);
        readonly object sync = new object();
        public volatile int Todo, Done;           // 이번에 읽을 것 · 읽은 것
        public volatile bool Busy;
        public int Count { get { lock (sync) return docs.Count; } }
        public int Readable { get { lock (sync) return docs.Values.Count(d => d.Z != null); } }
        public event Action Changed;
        readonly string file;
        int dirty;

        public ContentIndex(string file) { this.file = file; Load(); }

        // ── 저장 · 불러오기 ──
        void Load()
        {
            try
            {
                if (!File.Exists(file)) return;
                using (var fs = File.OpenRead(file))
                using (var r = new BinaryReader(fs, Encoding.UTF8))
                {
                    if (r.ReadInt32() != 0x54434631) return;      // "TCF1"
                    int n = r.ReadInt32();
                    for (int i = 0; i < n; i++)
                    {
                        var d = new Doc { Path = r.ReadString(), Time = r.ReadInt64(), Size = r.ReadInt64() };
                        int len = r.ReadInt32();
                        d.Z = len < 0 ? null : r.ReadBytes(len);
                        docs[d.Path] = d;
                    }
                }
            }
            catch { docs.Clear(); }
        }
        public void Save()
        {
            Doc[] all; lock (sync) { all = docs.Values.ToArray(); dirty = 0; }
            try
            {
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                string tmp = file + ".tmp";
                using (var fs = File.Create(tmp))
                using (var w = new BinaryWriter(fs, Encoding.UTF8))
                {
                    w.Write(0x54434631); w.Write(all.Length);
                    foreach (var d in all) { w.Write(d.Path); w.Write(d.Time); w.Write(d.Size); if (d.Z == null) w.Write(-1); else { w.Write(d.Z.Length); w.Write(d.Z); } }
                }
                if (File.Exists(file)) File.Delete(file);
                File.Move(tmp, file);
            }
            catch { }
        }

        static byte[] Pack(string s)
        {
            var b = Encoding.UTF8.GetBytes(s);
            using (var o = new MemoryStream())
            {
                using (var z = new DeflateStream(o, CompressionLevel.Fastest, true)) z.Write(b, 0, b.Length);
                return o.ToArray();
            }
        }
        static string Unpack(byte[] z)
        {
            using (var i = new MemoryStream(z))
            using (var d = new DeflateStream(i, CompressionMode.Decompress))
            using (var o = new MemoryStream()) { d.CopyTo(o); return Encoding.UTF8.GetString(o.ToArray()); }
        }

        /// <summary>파일 목록과 맞춘다: 없어진 것은 빼고, 새것 · 바뀐 것만 읽는다. cancel 이 true 면 멈춤</summary>
        public void Sync(FileIndex x, Func<bool> cancel)
        {
            if (Busy) return;
            Busy = true;
            try
            {
                var want = new List<Doc>();
                lock (x.Sync)
                {
                    for (int i = 0; i < x.Count; i++)
                    {
                        byte f = x.Flag[i];
                        if ((f & (FileIndex.DEL | FileIndex.DIR)) != 0 || x.Parent[i] < 0) continue;
                        string nm = x.Name[i]; int dot = nm.LastIndexOf('.');
                        if (dot < 0 || nm.StartsWith("~$")) continue;           // 열려 있는 오피스 임시 파일
                        string ext = nm.Substring(dot + 1);
                        if (!ContentText.Ext.Contains(ext) || x.Size[i] <= 0 || x.Size[i] > ContentText.MaxBytes(ext.ToLowerInvariant())) continue;
                        if (!x.Alive(i)) continue;
                        want.Add(new Doc { Path = x.FullPath(i), Time = x.Time[i], Size = x.Size[i] });
                    }
                }
                var keep = new HashSet<string>(want.Select(w => w.Path), StringComparer.OrdinalIgnoreCase);
                List<Doc> todo;
                lock (sync)
                {
                    foreach (var k in docs.Keys.Where(k => !keep.Contains(k)).ToList()) { docs.Remove(k); dirty++; }
                    todo = want.Where(w => { Doc d; return !docs.TryGetValue(w.Path, out d) || d.Time != w.Time || d.Size != w.Size; })
                               .OrderByDescending(w => w.Time).ToList();      // 최근 문서부터
                }
                Todo = todo.Count; Done = 0;
                if (todo.Count > 0) Fire();
                var lastSave = DateTime.Now; var lastFire = DateTime.Now;
                foreach (var w in todo)
                {
                    if (cancel()) break;
                    string t = null;
                    try { t = ContentText.Read(Path.DirectorySeparatorChar == '\\' ? w.Path : w.Path.Replace('\\', '/')); } catch { }   // 윈도우가 아닌 시험 환경용
                    w.Z = t == null ? null : Pack(t);
                    lock (sync) { docs[w.Path] = w; dirty++; }
                    Done++;
                    if ((DateTime.Now - lastFire).TotalSeconds > 1.5) { lastFire = DateTime.Now; Fire(); }
                    if ((DateTime.Now - lastSave).TotalSeconds > 60) { Save(); lastSave = DateTime.Now; }
                    Thread.Sleep(2);             // 다른 일을 방해하지 않게 숨 돌리기
                }
                if (dirty > 0) Save();
            }
            finally { Busy = false; Fire(); }
        }
        void Fire() { var c = Changed; if (c != null) try { c(); } catch { } }

        /// <summary>한 파일만 바로 다시 읽기(파일이 바뀌었다는 알림을 받았을 때)</summary>
        public void Refresh(string path, long time, long size)
        {
            string ext = Path.GetExtension(path).TrimStart('.');
            if (!ContentText.Ext.Contains(ext)) return;
            lock (sync) { Doc d; if (docs.TryGetValue(path, out d) && d.Time == time && d.Size == size) return; }
            string t = null; try { t = ContentText.Read(path); } catch { }
            lock (sync) { docs[path] = new Doc { Path = path, Time = time, Size = size, Z = t == null ? null : Pack(t) }; dirty++; }
        }

        public class Hit { public string Path; public string Snip; public int Count; }

        /// <summary>모든 낱말이 「이름 또는 본문」에 들어 있는 문서. 띄어쓰기가 달라도 찾는다(「드론교육」 ↔ 「드론 교육」)</summary>
        public List<Hit> Search(string[] terms, Func<string, bool> catOk, int max, CancellationToken ct)
        {
            Doc[] all; lock (sync) all = docs.Values.Where(d => d.Z != null).ToArray();
            var bag = new ConcurrentBag<Hit>();
            var lterms = terms.Select(t => t.ToLowerInvariant()).ToArray();
            var cterms = lterms.Select(Compact).ToArray();
            try
            {
                Parallel.ForEach(all, new ParallelOptions { CancellationToken = ct, MaxDegreeOfParallelism = Math.Max(1, Environment.ProcessorCount - 1) }, d =>
                {
                    if (!catOk(d.Path)) return;
                    string name = Path.GetFileName(d.Path).ToLowerInvariant();
                    string text = null, low = null, comp = null; int[] map = null;
                    int first = -1, firstLen = 0, cnt = 0; bool inBody = false;
                    for (int k = 0; k < lterms.Length; k++)
                    {
                        if (name.IndexOf(lterms[k], StringComparison.Ordinal) >= 0) continue;
                        if (text == null) { try { text = Unpack(d.Z); } catch { return; } low = text.ToLowerInvariant(); }
                        int at = low.IndexOf(lterms[k], StringComparison.Ordinal), len = lterms[k].Length;
                        if (at < 0 && cterms[k].Length > 0)
                        {
                            if (comp == null) comp = Compact(low, out map);
                            int c = comp.IndexOf(cterms[k], StringComparison.Ordinal);
                            if (c >= 0) { at = map[c]; len = map[c + cterms[k].Length - 1] - at + 1; }
                        }
                        if (at < 0) return;
                        inBody = true;
                        if (first < 0) { first = at; firstLen = len; }
                    }
                    if (!inBody) return;                     // 이름에만 있는 것은 이름 찾기가 이미 보여 줌
                    if (inBody && low != null)
                    {
                        int p = 0; string t0 = lterms[0];
                        while (cnt < 999 && (p = low.IndexOf(t0, p, StringComparison.Ordinal)) >= 0) { cnt++; p += t0.Length; }
                    }
                    bag.Add(new Hit { Path = d.Path, Snip = inBody ? Snip(text, first, firstLen) : null, Count = Math.Max(cnt, inBody ? 1 : 0) });
                });
            }
            catch (OperationCanceledException) { return null; }
            return bag.ToList();
        }
        static string Compact(string s) { int[] m; return Compact(s, out m); }
        static string Compact(string s, out int[] map)
        {
            var sb = new StringBuilder(s.Length); var m = new List<int>(s.Length);
            for (int i = 0; i < s.Length; i++) { char c = s[i]; if (c == ' ' || c == '\n') continue; sb.Append(c); m.Add(i); }
            map = m.ToArray(); return sb.ToString();
        }
        /// <summary>찾은 곳 앞뒤 글 한 줄</summary>
        static string Snip(string t, int at, int len)
        {
            int a = Math.Max(0, at - 28), b = Math.Min(t.Length, at + len + 60);
            for (int i = at - 1; i >= a; i--) if (t[i] == '\n') { a = i + 1; break; }
            string s = t.Substring(a, b - a).Replace('\n', ' ');
            return (a > 0 && t[a - 1] != '\n' ? "…" : "") + s.Trim() + (b < t.Length ? "…" : "");
        }

        /// <summary>시험용: 한 파일의 모아 둔 글</summary>
        public string TextOf(string path) { Doc d; lock (sync) if (!docs.TryGetValue(path, out d) || d.Z == null) return null; return Unpack(d.Z); }
    }
}
