// 내가 연 파일 기억하기 — 자주 · 최근에 연 파일을 검색 결과 맨 위로
// 기록은 이 PC 의 %LOCALAPPDATA%\QuickFind\opened.txt 에만 남는다(인터넷으로 보내지 않음).
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Text;

namespace QuickFind
{
    static class Usage
    {
        class Rec { public int N; public DateTime Last; }
        static readonly object sync = new object();
        static readonly Dictionary<string, Rec> map = new Dictionary<string, Rec>(StringComparer.OrdinalIgnoreCase);
        static readonly Dictionary<string, int> names = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase);
        static string file;
        const int MAXREC = 3000;
        /// <summary>시험용: 지금 시각을 바꿔 끼운다</summary>
        public static Func<DateTime> Now = () => DateTime.Now;

        public static void Load(string path)
        {
            lock (sync)
            {
                file = path; map.Clear(); names.Clear();
                try
                {
                    if (path == null || !File.Exists(path)) return;
                    foreach (var line in File.ReadAllLines(path, Encoding.UTF8))
                    {
                        var a = line.Split('\t');
                        if (a.Length < 3) continue;
                        int n; long t;
                        if (!int.TryParse(a[0], out n) || !long.TryParse(a[1], out t)) continue;
                        Put(a[2], new Rec { N = n, Last = new DateTime(t) });
                    }
                }
                catch { }
            }
        }

        static void Put(string path, Rec r)
        {
            if (!map.ContainsKey(path)) { string nm = NameOf(path); int c; names.TryGetValue(nm, out c); names[nm] = c + 1; }
            map[path] = r;
        }

        static string NameOf(string path) { string t = path.TrimEnd('\\', '/'); int k = Math.Max(t.LastIndexOf('\\'), t.LastIndexOf('/')); return k >= 0 ? t.Substring(k + 1) : t; }

        static void Drop(string path)
        {
            if (!map.Remove(path)) return;
            string nm = NameOf(path); int c;
            if (names.TryGetValue(nm, out c)) { if (c <= 1) names.Remove(nm); else names[nm] = c - 1; }
        }

        /// <summary>열기 · 폴더 열기 · 복사 · 끌기 때 부른다</summary>
        public static void Hit(IEnumerable<string> paths)
        {
            lock (sync)
            {
                foreach (var p in paths)
                {
                    if (string.IsNullOrEmpty(p)) continue;
                    Rec r;
                    if (map.TryGetValue(p, out r)) { r.N++; r.Last = Now(); }
                    else Put(p, new Rec { N = 1, Last = Now() });
                }
                if (map.Count > MAXREC)
                    foreach (var k in map.OrderBy(kv => ScoreOf(kv.Value)).Take(map.Count - MAXREC).Select(kv => kv.Key).ToList()) Drop(k);
                Save();
            }
        }

        public static void Forget(IEnumerable<string> paths) { lock (sync) { foreach (var p in paths) Drop(p); Save(); } }
        public static void Clear() { lock (sync) { map.Clear(); names.Clear(); Save(); } }
        public static int Count { get { lock (sync) return map.Count; } }

        static void Save()
        {
            if (file == null) return;
            try
            {
                var sb = new StringBuilder();
                foreach (var kv in map) sb.Append(kv.Value.N).Append('\t').Append(kv.Value.Last.Ticks.ToString(CultureInfo.InvariantCulture)).Append('\t').Append(kv.Key).Append('\n');
                string tmp = file + ".tmp";
                File.WriteAllText(tmp, sb.ToString(), Encoding.UTF8);
                if (File.Exists(file)) File.Delete(file);
                File.Move(tmp, file);
            }
            catch { }
        }

        /// <summary>연 횟수 × 최근성. 오늘 연 것 1.0, 1주 0.8, 1달 0.5, 3달 0.25, 그 뒤 0.1</summary>
        static double ScoreOf(Rec r)
        {
            double days = (Now() - r.Last).TotalDays;
            double w = days <= 1 ? 1.0 : days <= 7 ? 0.8 : days <= 30 ? 0.5 : days <= 90 ? 0.25 : 0.1;
            return (1 + Math.Log(Math.Min(r.N, 50), 2)) * w;
        }

        /// <summary>검색 한 번 동안 쓰는 사본(검색은 다른 실에서 돈다)</summary>
        public class Snap
        {
            public HashSet<string> Names;
            public Dictionary<string, double> Scores;
            public bool HasName(string n) { return Names.Contains(n); }
            public double Score(string path) { double s; return Scores.TryGetValue(path, out s) ? s : 0; }
        }

        public static Snap Snapshot()
        {
            lock (sync)
            {
                var s = new Snap { Names = new HashSet<string>(names.Keys, StringComparer.OrdinalIgnoreCase), Scores = new Dictionary<string, double>(StringComparer.OrdinalIgnoreCase) };
                foreach (var kv in map) s.Scores[kv.Key] = ScoreOf(kv.Value);
                return s;
            }
        }

        public static bool IsUsed(string path) { lock (sync) return map.ContainsKey(path); }
    }
}
