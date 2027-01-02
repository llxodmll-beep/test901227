// 일정 보관: 구글에서 받아 와 화면에 주고, 인터넷이 끊겨도 마지막 받은 일정은 보여 준다
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

namespace TaePlan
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
                    foreach (var line in File.ReadAllLines(file, Encoding.UTF8))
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
                File.WriteAllLines(file, v.Select(p => p.Key + "=" + p.Value).ToArray(), Encoding.UTF8);
            }
            catch { }
        }
    }

    /// <summary>구글에 연결하기 전: 이 PC 에만 저장하는 달력(설치하자마자 바로 쓰기). 연결하면 구글로 올린다.</summary>
    class LocalBackend : IBackend
    {
        readonly string file;
        List<Ev> evs = new List<Ev>();
        public bool Ready { get { return true; } }
        public LocalBackend(string file)
        {
            this.file = file;
            try
            {
                if (File.Exists(file))
                {
                    var arr = Gas.Parse(File.ReadAllText(file, Encoding.UTF8)) as object[];
                    if (arr != null) evs = arr.Select(x => Ev.From((Dictionary<string, object>)x)).ToList();
                }
            }
            catch { evs = new List<Ev>(); }
        }
        public int Count { get { lock (evs) return evs.Count; } }
        public List<Ev> All() { lock (evs) return evs.Select(e => e.Clone()).ToList(); }
        void Write()
        {
            try
            {
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                var arr = evs.Select(x => { var d = x.ToDict(); d["id"] = x.Id; d["orig"] = x.Orig; d["series"] = x.Series; d["calName"] = "이 PC"; d["edit"] = true; return d; }).ToArray();
                File.WriteAllText(file, Gas.Serialize(arr), Encoding.UTF8);
            }
            catch { }
        }
        public void Clear() { lock (evs) { evs.Clear(); Write(); } }
        public List<Ev> List(DateTime from, DateTime to)
        {
            lock (evs) return evs.Where(e => e.Start < to && e.End > from).Select(e => e.Clone()).ToList();
        }
        public Ev Save(Ev e, string repeat)
        {
            lock (evs)
            {
                var c = e.Clone();
                c.Cal = "local"; c.CalName = "이 PC"; c.Editable = true;
                if (c.Id == null)
                {
                    c.Id = "L" + DateTime.Now.Ticks;
                    if (repeat == "weekly" || repeat == "monthly")
                    {
                        // 반복: 주간 1년 · 월간 2년치를 미리 만들어 둔다(구글로 올릴 때는 한 건씩)
                        int n = repeat == "weekly" ? 52 : 24;
                        for (int i = 0; i < n; i++)
                        {
                            var x = c.Clone(); x.Series = true;
                            x.Start = repeat == "weekly" ? c.Start.AddDays(7 * i) : c.Start.AddMonths(i);
                            x.End = x.Start + (c.End - c.Start);
                            x.Orig = Ev.ToMs(x.Start);
                            evs.Add(x);
                        }
                        Write();
                        return c;
                    }
                    c.Orig = Ev.ToMs(c.Start);
                }
                else evs.RemoveAll(x => x.Key == c.Key);
                evs.Add(c);
                Write();
                return c.Clone();
            }
        }
        public void Remove(Ev e, bool whole)
        {
            lock (evs) { evs.RemoveAll(x => whole ? x.Id == e.Id : x.Key == e.Key); Write(); }
        }
    }

    /// <summary>시험 · 화면 확인용 가짜 캘린더(인터넷 안 씀)</summary>
    class DemoBackend : IBackend
    {
        readonly List<Ev> evs = new List<Ev>();
        int n;
        public bool Ready { get { return true; } }
        public DemoBackend(DateTime today)
        {
            DateTime mon = today.AddDays(-(((int)today.DayOfWeek + 6) % 7));
            Add("드론 교육과정 2기 운영", mon, mon.AddDays(5), true, "7", "교육장");
            Add("드론 TF 회의", mon.AddDays(1).AddHours(14), mon.AddDays(1).AddHours(15.5), false, "9", "3층 회의실");
            Add("XVR 퍼실리테이터 교육", mon.AddDays(2).AddHours(9), mon.AddDays(2).AddHours(12), false, "7", "지휘훈련실");
            Add("2027 운영계획(안) 학교장 보고", mon.AddDays(3), mon.AddDays(4), true, "11", "");
            Add("주간 업무회의", mon.AddHours(9), mon.AddHours(10), false, "9", "");
            Add("드론 교육 결과보고서 검토", today.AddHours(10), today.AddHours(11), false, "11", "");
            Add("XVR 운영교관 회의", today.AddHours(15), today.AddHours(16), false, "9", "지휘훈련실");
            Add("✓ 장비 구매 품의", mon.AddDays(-2), mon.AddDays(-1), true, "11", "");
            Add("실기교육장 후보지 답사", mon.AddDays(8).AddHours(13), mon.AddDays(8).AddHours(17), false, "6", "");
            Add("심폐소생술 강의", mon.AddDays(10).AddHours(10), mon.AddDays(10).AddHours(12), false, "7", "");
            Add("예산 집행 현황 제출", mon.AddDays(12), mon.AddDays(13), true, "11", "");
            Add("소방 장비 점검 결과 제출", today.AddDays(-3), today.AddDays(-2), true, "11", "");   // 3.22 시험: 기한 지난 마감
            Add("전문교육기관 지정 신청 마감", mon.AddDays(20), mon.AddDays(21), true, "11", "");
            Add("연가", mon.AddDays(15), mon.AddDays(17), true, "2", "");
            Add("현장지휘관 평가", mon.AddDays(4).AddHours(13), mon.AddDays(4).AddHours(18), false, "7", "");
            Add("교관 회의", mon.AddDays(4).AddHours(10), mon.AddDays(4).AddHours(11), false, "9", "");
            Add("팀 회식", mon.AddDays(4).AddHours(18.5), mon.AddDays(4).AddHours(20), false, "2", "");
            var h = Add("성탄절", new DateTime(today.Year, 12, 25), new DateTime(today.Year, 12, 26), true, "", ""); h.Holiday = true; h.Editable = false;
            var h2 = Add("신정", new DateTime(today.Year + 1, 1, 1), new DateTime(today.Year + 1, 1, 2), true, "", ""); h2.Holiday = true; h2.Editable = false;
        }
        Ev Add(string t, DateTime a, DateTime b, bool all, string color, string loc)
        {
            var e = new Ev { Id = "d" + (++n), Cal = "demo", CalName = "내 캘린더", Title = t, Start = a, End = b, AllDay = all, Color = color, Loc = loc };
            e.Orig = Ev.ToMs(a);
            evs.Add(e);
            return e;
        }
        public List<Ev> List(DateTime from, DateTime to)
        {
            Thread.Sleep(150);
            lock (evs) return evs.Where(e => e.Start < to && e.End > from).Select(e => e.Clone()).ToList();
        }
        public Ev Save(Ev e, string repeat)
        {
            lock (evs)
            {
                var c = e.Clone();
                if (c.Id == null) { c.Id = "d" + (++n); c.Cal = "demo"; }
                evs.RemoveAll(x => x.Id == c.Id);
                c.Orig = Ev.ToMs(c.Start);
                evs.Add(c);
                return c.Clone();
            }
        }
        public void Remove(Ev e, bool whole) { lock (evs) evs.RemoveAll(x => x.Id == e.Id); }
    }

    class Store
    {
        public IBackend Backend;
        public List<Ev> Events = new List<Ev>();
        public DateTime From, To;                // 받아 둔 범위
        public DateTime LastSync = DateTime.MinValue;
        public string LastError;
        public bool Busy;
        public event Action Changed;
        readonly string cacheFile;
        readonly Action<Action> post;
        int seq;

        public Store(IBackend b, string cacheFile, Action<Action> post)
        {
            Backend = b; this.cacheFile = cacheFile; this.post = post;
            LoadCache();
        }

        void Fire() { var h = Changed; if (h != null) post(() => h()); }

        public IEnumerable<Ev> OnDay(DateTime d)
        {
            return Events.Where(e => e.OnDay(d)).OrderBy(e => e.Holiday ? 0 : e.AllDay ? 1 : 2).ThenBy(e => e.Start).ThenBy(e => e.Title);
        }

        /// <summary>구글에서 범위의 일정을 새로 받아 온다(뒤에서)</summary>
        public void Refresh(DateTime from, DateTime to)
        {
            if (Backend == null || !Backend.Ready) return;
            int my = Interlocked.Increment(ref seq);
            wantFrom = from; wantTo = to;
            Busy = true; Fire();
            Task.Factory.StartNew(() =>
            {
                try
                {
                    var list = Backend.List(from, to);
                    post(() =>
                    {
                        if (my != seq) return;
                        Events = list; From = from; To = to; LastSync = DateTime.Now; LastError = null; Busy = false;
                        SaveCache();
                        var h = Changed; if (h != null) h();
                    });
                }
                catch (Exception ex)
                {
                    post(() => { if (my != seq) return; LastError = ex.Message; Busy = false; var h = Changed; if (h != null) h(); });
                }
            });
        }

        // 마지막으로 달라고 한 범위(받는 중이어도). 다른 달로 넘어가며 저장하면 그 달을 다시 받아야 한다 — 3.24 전에는 받아 둔 옛 범위를 받아 새 달 일정이 안 보였다
        DateTime wantFrom = DateTime.MinValue, wantTo;
        public void RefreshAgain() { if (wantFrom != DateTime.MinValue) Refresh(wantFrom, wantTo); else if (From != DateTime.MinValue) Refresh(From, To); }

        /// <summary>저장(새로 만들기 · 고치기). 화면에는 바로 반영하고 구글에 보낸 뒤 다시 받는다.</summary>
        public void Save(Ev e, string repeat, Action<string> done)
        {
            if (repeat == "lunar" && e.Id == null) { SaveLunar(e, done); return; }
            var old = e.Id == null ? null : Events.FirstOrDefault(x => x.Key == e.Key);
            var shown = e.Clone();
            if (old != null) Events.Remove(old);
            if (shown.Id == null) shown.Id = "new" + DateTime.Now.Ticks;
            Events.Add(shown);
            Fire();
            Task.Factory.StartNew(() =>
            {
                try
                {
                    Backend.Save(e, repeat);
                    post(() => { if (done != null) done(null); RefreshAgain(); });
                }
                catch (Exception ex)
                {
                    post(() =>
                    {
                        Events.Remove(shown); if (old != null) Events.Add(old);
                        var h = Changed; if (h != null) h();
                        if (done != null) done(ex.Message);
                    });
                }
            });
        }

        /// <summary>여러 건을 한꺼번에 넣는다(업무 꾸러미). 화면에는 바로 보이고, 구글에는 뒤에서 한 건씩</summary>
        public void SaveMany(List<Ev> list, string trace, Action<string> done)
        {
            if (list == null || list.Count == 0) return;
            var shown = list.Select((x, i) => { var c = x.Clone(); c.Id = "new" + DateTime.Now.Ticks + "_" + i; return c; }).ToList();
            Events.AddRange(shown); Fire();
            DemoTrace.T(trace + " " + string.Join(",", list.Select(x => x.Start.ToString("yyyy-MM-dd"))));
            Task.Factory.StartNew(() =>
            {
                int bad = 0; string msg = null;
                foreach (var x in list) { try { Backend.Save(x, null); } catch (Exception ex) { bad++; msg = ex.Message; } }
                post(() =>
                {
                    if (bad == list.Count) { foreach (var s in shown) Events.Remove(s); var h = Changed; if (h != null) h(); }
                    if (done != null) done(bad == 0 ? null : bad + "건을 넣지 못했습니다: " + msg);
                    RefreshAgain();
                });
            });
        }

        /// <summary>매년 음력 같은 날: 해마다 한 건씩 넣는다(구글 캘린더에는 음력 반복이 없음)</summary>
        void SaveLunar(Ev e, Action<string> done)
        {
            var list = Lunar.Series(e, Lunar.Years);
            if (list.Count == 0) { if (done != null) done("음력으로 바꿀 수 없는 날짜입니다"); return; }
            var shown = list.Select((x, i) => { var c = x.Clone(); c.Id = "new" + DateTime.Now.Ticks + "_" + i; return c; }).ToList();
            Events.AddRange(shown); Fire();
            DemoTrace.T("lunar " + e.CleanTitle + " " + string.Join(",", list.Select(x => x.Start.ToString("yyyy-MM-dd"))));
            Task.Factory.StartNew(() =>
            {
                int bad = 0; string msg = null;
                foreach (var x in list) { try { Backend.Save(x, null); } catch (Exception ex) { bad++; msg = ex.Message; } }
                post(() =>
                {
                    if (bad == list.Count) { foreach (var s in shown) Events.Remove(s); var h = Changed; if (h != null) h(); }
                    if (done != null) done(bad == 0 ? null : bad + "건을 넣지 못했습니다: " + msg);
                    RefreshAgain();
                });
            });
        }

        /// <summary>음력 반복 묶음 모두 지우기: 같은 제목 · 같은 「음력 반복」 줄을 가진 일정</summary>
        public void RemoveLunar(Ev e, Action<int, string> done)
        {
            string mk = Lunar.MarkerOf(e.Desc), title = e.Title;
            Func<Ev, bool> same = x => x.Title == title && Lunar.MarkerOf(x.Desc) == mk && x.Editable;
            var removed = Events.Where(same).ToList();
            foreach (var x in removed) Events.Remove(x);
            Fire();
            var days = Lunar.SeriesDays(e);
            Task.Factory.StartNew(() =>
            {
                int n = 0; string err = null;
                try
                {
                    var seen = new HashSet<string>();
                    foreach (var d in days)
                        foreach (var x in Backend.List(d, d.AddDays(1)).Where(same))
                        {
                            if (!seen.Add(x.Key + "|" + x.Start.Ticks)) continue;
                            Backend.Remove(x, false); n++;
                        }
                }
                catch (Exception ex) { err = ex.Message; }
                DemoTrace.T("lunar-remove " + title + " n=" + n);
                post(() => { if (done != null) done(n, err); RefreshAgain(); });
            });
        }

        public void Remove(Ev e, bool whole, Action<string> done)
        {
            var removed = Events.Where(x => whole ? x.Id == e.Id : x.Key == e.Key).ToList();
            foreach (var x in removed) Events.Remove(x);
            Fire();
            Task.Factory.StartNew(() =>
            {
                try { Backend.Remove(e, whole); post(() => { if (done != null) done(null); RefreshAgain(); }); }
                catch (Exception ex)
                {
                    post(() => { Events.AddRange(removed); var h = Changed; if (h != null) h(); if (done != null) done(ex.Message); });
                }
            });
        }

        // ── 마지막 받은 일정 기억 ─────────────────────────
        void SaveCache()
        {
            if (cacheFile == null) return;
            try
            {
                var arr = Events.Select(x => { var d = x.ToDict(); d["calName"] = x.CalName ?? ""; d["calColor"] = x.CalColor ?? ""; d["series"] = x.Series; d["hol"] = x.Holiday; d["edit"] = x.Editable; d["id"] = x.Id; d["orig"] = x.Orig; return d; }).ToArray();
                var o = new Dictionary<string, object> { { "from", From.ToString("yyyy-MM-dd") }, { "to", To.ToString("yyyy-MM-dd") }, { "at", LastSync.ToString("o") }, { "events", arr } };
                File.WriteAllText(cacheFile, Gas.Serialize(o), Encoding.UTF8);
            }
            catch { }
        }

        void LoadCache()
        {
            if (cacheFile == null || !File.Exists(cacheFile)) return;
            try
            {
                var o = Gas.Parse(File.ReadAllText(cacheFile, Encoding.UTF8)) as Dictionary<string, object>;
                var arr = o["events"] as object[];
                Events = arr.Select(x => Ev.From((Dictionary<string, object>)x)).ToList();
                From = DateTime.Parse((string)o["from"]); To = DateTime.Parse((string)o["to"]);
                LastSync = DateTime.Parse((string)o["at"]);
            }
            catch { Events = new List<Ev>(); }
        }
    }
}
