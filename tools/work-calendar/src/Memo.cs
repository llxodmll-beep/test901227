// 업무 달력 「메모」 — 일정에 묶이지 않는 중요사항 메모장
// 저장: 이 PC(memo.json)에 바로 쓰고, 구글 캘린더가 연결되어 있으면 보이지 않는 메모 일정 하나(2000-01-01 종일)의 설명 칸에 올린다.
// 노트북 · 업무 PC 가 같은 구글 캘린더를 보므로 같은 메모가 된다. 두 PC 에서 함께 고치면 덮어쓰지 않고 아래에 이어 붙인다.
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

namespace TaePlan
{
    /// <summary>메모를 올리고 받을 곳(구글 연결 다리). 시험에서는 가짜를 쓴다.</summary>
    interface IMemoRemote
    {
        List<Ev> ListAll(DateTime from, DateTime to);
        Ev Save(Ev e);
    }

    class GasMemoRemote : IMemoRemote
    {
        readonly Gas g;
        public GasMemoRemote(Gas g) { this.g = g; }
        public List<Ev> ListAll(DateTime from, DateTime to) { return g.ListAll(from, to); }
        public Ev Save(Ev e) { return g.Save(e, null); }
    }

    class MemoStore
    {
        public const string Title = "📌 업무 달력 메모 (지우지 마세요)";
        public static readonly DateTime Day = new DateTime(2000, 1, 1);
        public static bool IsMemo(Ev e) { return e != null && e.Title == Title; }

        readonly string file;
        readonly Func<IMemoRemote> remote;      // 연결 안 됨 = null
        readonly Action<Action> post;           // 화면 줄로 넘기기

        public string Text = "";                // 지금 메모(화면과 같음)
        public string Base;                     // 마지막으로 구글과 맞춘 글(null = 아직 안 맞춤)
        string evId, evCal; long evOrig;
        public DateTime SyncedAt = DateTime.MinValue;
        public string Error;
        public bool Busy;
        int again;

        /// <summary>다른 PC 에서 고친 글을 받아 메모가 바뀜(화면에 넣을 글)</summary>
        public event Action<string> RemoteText;
        /// <summary>저장 · 맞춤 상태가 바뀜</summary>
        public event Action StatusChanged;
        /// <summary>화면의 지금 글(아직 저장 안 한 글 포함) — 맞추는 사이에 쓴 글을 덮어쓰지 않으려고</summary>
        public Func<string> Live;

        public MemoStore(string file, Func<IMemoRemote> remote, Action<Action> post)
        {
            this.file = file; this.remote = remote; this.post = post;
            Load();
        }

        public static string Norm(string s) { return (s ?? "").Replace("\r\n", "\n").Replace('\r', '\n'); }
        public bool Connected { get { return remote() != null; } }
        public bool Pending { get { return Connected && Text != (Base ?? ""); } }

        public string StatusText
        {
            get
            {
                if (!Connected) return "이 PC 에만 저장";
                if (Busy) return "맞추는 중…";
                if (Error != null) return "구글에 못 올림 · 다시 시도";
                if (Pending) return "저장됨 · 곧 구글에 올림";
                if (SyncedAt == DateTime.MinValue) return "";
                return "PC 끼리 맞춤 " + SyncedAt.ToString("H:mm");
            }
        }

        /// <summary>화면에서 고침 → 이 PC 에 바로 저장(구글에는 Sync 때)</summary>
        public void SetText(string t)
        {
            t = Norm(t);
            if (t == Text) return;
            Text = t; SaveLocal(); Fire();
        }

        /// <summary>창을 열 때 등: 맞춘 지 오래됐거나 올릴 것이 있으면 맞춘다</summary>
        public void SyncSoon(int staleSec) { if (Pending || Error != null || (DateTime.Now - SyncedAt).TotalSeconds > staleSec) Sync(); }

        void Fire() { var h = StatusChanged; if (h != null) post(() => h()); }

        // ── 구글과 맞추기(뒤에서) ───────────────────────────
        /// <summary>받아 보고 → 바뀐 쪽을 반영하고 → 필요하면 올린다. 이미 하는 중이면 끝난 뒤 한 번 더.</summary>
        public void Sync()
        {
            var r = remote();
            if (r == null) { Fire(); return; }
            if (Busy) { again = 1; return; }
            Busy = true; Fire();
            string local = Text, bas = Base;
            Task.Factory.StartNew(() =>
            {
                string err = null; string adopt = null; string pushed = null; Ev saved = null; string newBase = null; bool merged = false;
                try
                {
                    var found = r.ListAll(Day, Day.AddDays(1)).Where(IsMemo).OrderBy(e => e.Orig).ThenBy(e => e.Id).ToList();
                    var ev = found.FirstOrDefault();
                    // 처음에 두 PC 가 함께 만들어 메모 일정이 둘이면 글을 합쳐 본다
                    string rem = ev == null ? null : string.Join("\n\n", found.Select(e => Norm(e.Desc)).Where(s => s != "").Distinct());
                    if (ev != null) { evId = ev.Id; evCal = ev.Cal; evOrig = ev.Orig; } else { evId = null; evCal = null; evOrig = 0; }
                    string target = null;
                    if (rem == null) { if (local != "") target = local; else newBase = ""; }
                    else if (rem == local) newBase = rem;
                    else if (bas != null && rem == bas) target = local;                 // 이 PC 만 고침 → 올림
                    else if (bas != null && local == bas) { adopt = rem; newBase = rem; } // 다른 PC 만 고침 → 받음
                    else if (bas == null && local == "") { adopt = rem; newBase = rem; }  // 이 PC 는 처음 · 비어 있음 → 받음
                    else
                    {   // 둘 다 고침(또는 처음 맞추는데 둘 다 글이 있음) → 덮어쓰지 않고 이어 붙인다
                        target = MergeText(local, rem); adopt = target; merged = true;
                    }
                    if (target != null)
                    {
                        var e = new Ev { Id = evId, Cal = evCal, Orig = evOrig, Title = Title, AllDay = true, Start = Day, End = Day.AddDays(1), Desc = target, Color = "8" };
                        saved = r.Save(e);
                        pushed = target; newBase = target;
                    }
                }
                catch (Exception ex) { err = ex.Message; }
                post(() =>
                {
                    if (saved != null && !string.IsNullOrEmpty(saved.Id)) { evId = saved.Id; evCal = saved.Cal ?? evCal; if (saved.Orig != 0) evOrig = saved.Orig; }
                    if (err != null) { Error = err; }
                    else
                    {
                        Error = null; SyncedAt = DateTime.Now;
                        if (Live != null) { try { var cur = Norm(Live()); if (cur != Text) Text = cur; } catch { } }
                        if (adopt != null)
                        {
                            // 받는 사이에 이 PC 에서 또 고쳤으면 화면은 건드리지 않고 다음 번에 다시 맞춘다
                            if (Text == local) { Text = adopt; Base = newBase; var h = RemoteText; if (h != null) h(adopt); }
                            else if (merged) { Base = null; again = 1; }
                        }
                        else if (newBase != null) Base = newBase;
                    }
                    SaveLocal();
                    Busy = false;
                    var s = StatusChanged; if (s != null) s();
                    if (again == 1) { again = 0; Sync(); }
                });
            });
        }

        /// <summary>두 PC 에서 함께 고친 글: 이 PC 글 아래에 다른 PC 글 중 없는 줄만 이어 붙인다</summary>
        public static string MergeText(string mine, string other)
        {
            mine = Norm(mine); other = Norm(other);
            if (mine.Trim() == "") return other;
            if (other.Trim() == "") return mine;
            var have = new HashSet<string>(mine.Split('\n').Select(Key).Where(x => x != ""));
            var extra = other.Split('\n').Where(l => Key(l) != "" && !have.Contains(Key(l))).ToList();
            if (!extra.Any()) return mine;
            return mine.TrimEnd('\n') + "\n\n── 다른 PC 에서 고친 줄 (" + DateTime.Now.ToString("M/d H:mm") + ") ──\n" + string.Join("\n", extra);
        }
        // 체크 표시만 다른 줄은 같은 줄로 본다
        static string Key(string l) { l = l.Trim(); if (l.StartsWith("☐") || l.StartsWith("☑")) l = l.Substring(1).Trim(); return l; }

        // ── 이 PC 에 저장 ──────────────────────────────────
        void SaveLocal()
        {
            try
            {
                var o = new Dictionary<string, object> { { "text", Text }, { "base", Base }, { "id", evId }, { "cal", evCal }, { "orig", evOrig }, { "synced", SyncedAt == DateTime.MinValue ? "" : SyncedAt.ToString("o") } };
                var tmp = file + ".tmp";
                File.WriteAllText(tmp, Gas.Serialize(o), Encoding.UTF8);
                if (File.Exists(file)) File.Replace(tmp, file, null); else File.Move(tmp, file);
            }
            catch { }
        }

        void Load()
        {
            try
            {
                if (!File.Exists(file)) return;
                var o = Gas.Parse(File.ReadAllText(file, Encoding.UTF8)) as Dictionary<string, object>;
                if (o == null) return;
                object v;
                if (o.TryGetValue("text", out v) && v != null) Text = Norm(Convert.ToString(v));
                if (o.TryGetValue("base", out v) && v != null) Base = Norm(Convert.ToString(v));
                if (o.TryGetValue("id", out v) && v != null) evId = Convert.ToString(v);
                if (o.TryGetValue("cal", out v) && v != null) evCal = Convert.ToString(v);
                if (o.TryGetValue("orig", out v) && v != null) evOrig = Convert.ToInt64(v);
                if (o.TryGetValue("synced", out v) && v is string && (string)v != "") SyncedAt = DateTime.Parse((string)v);
            }
            catch { }
        }
    }
}
