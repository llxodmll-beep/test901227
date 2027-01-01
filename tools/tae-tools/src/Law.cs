// 법령 찾기 — 법령 이름 · 약칭 · 조문(「소방시설법 12조」) · 낱말을 치면 국가법령정보센터(law.go.kr)의 그 화면을 바로 연다.
// 열쇠(Open API 인증값) 없이 국가법령정보센터의 「한글 주소」(www.law.go.kr/법령/<법령 이름>/제<n>조)를 쓴다.
// 법령 이름은 2026-12-17 에 그 주소로 하나씩 열어 확인했다.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using System.Windows.Forms;
using Theme = QuickFind.Theme;
using Native = QuickFind.Native;

namespace TaeTools
{
    class LawRow
    {
        public string Kind;      // head · law · rule · ordin · live · name · body · rname · oname · guess · wait
        public string Title, Sub, Url;
        public string Seq, EfYd, Fallback;   // 검색 결과 · 목록에서 아는 번호(있으면 화면을 건너뛰고 바로 받음)
        public bool Opens { get { return Kind == "law" || Kind == "rule" || Kind == "ordin" || Kind == "live" || Kind == "guess"; } }
        public bool Starrable { get { return Opens || Kind == "rfile"; } }
        public bool Selectable { get { return Kind != "head" && Kind != "wait"; } }
    }

    static class LawBook
    {
        public const string Base = "https://www.law.go.kr/";
        public class Law { public string Name, Group, Type; public string[] Keys; public string[] Abbr; }
        public static readonly List<Law> All = new List<Law>();

        static void Add(string group, string name, string type, params string[] abbr)
        {
            All.Add(new Law { Name = name, Group = group, Type = type, Abbr = abbr, Keys = new[] { Norm(name) }.Concat(abbr.Select(Norm)).Distinct().ToArray() });
        }
        /// <summary>법 · 시행령 · 시행규칙을 함께 넣는다(약칭에 「시행령」 · 「령」 · 「시행규칙」 · 「규칙」을 붙인 이름도 알아봄)</summary>
        static void Three(string group, string name, bool rule, params string[] abbr)
        {
            Add(group, name, "법률", abbr);
            Add(group, name + " 시행령", "대통령령", abbr.SelectMany(a => new[] { a + " 시행령", a + "령" }).ToArray());
            if (rule) Add(group, name + " 시행규칙", "부령", abbr.SelectMany(a => new[] { a + " 시행규칙", a + "규칙" }).ToArray());
        }

        static LawBook()
        {
            const string F = "소방", P = "소방공무원", D = "드론 · 항공", G = "공무원 · 복무", C = "계약 · 행정";
            Three(F, "소방기본법", true);
            Three(F, "소방시설 설치 및 관리에 관한 법률", true, "소방시설법");
            Three(F, "화재의 예방 및 안전관리에 관한 법률", true, "화재예방법");
            Add(F, "위험물안전관리법", "법률", "위험물법");
            Add(F, "다중이용업소의 안전관리에 관한 특별법", "법률", "다중이용업소법");
            Add(F, "소방장비관리법", "법률", "장비관리법");
            Three(F, "119구조ㆍ구급에 관한 법률", true, "구조구급법", "119법");
            Three(F, "재난 및 안전관리 기본법", false, "재난안전법");
            Add(F, "긴급구조대응활동 및 현장지휘에 관한 규칙", "부령", "현장지휘규칙", "긴급구조규칙");
            Add(F, "응급의료에 관한 법률", "법률", "응급의료법");
            Add(P, "소방공무원법", "법률");
            Add(P, "소방공무원 임용령", "대통령령", "임용령");
            Add(P, "소방공무원 승진임용 규정", "대통령령", "승진임용규정", "승진규정");
            Add(P, "소방공무원 교육훈련규정", "대통령령", "교육훈련규정");
            Add(P, "소방공무원 복무규정", "대통령령");
            Add(P, "소방공무원 징계령", "대통령령", "징계령");
            Three(D, "드론 활용의 촉진 및 기반조성에 관한 법률", true, "드론법");
            Three(D, "항공안전법", true);
            Add(G, "국가공무원법", "법률");
            Add(G, "지방공무원법", "법률");
            Add(G, "국가공무원 복무규정", "대통령령", "복무규정");
            Add(G, "지방공무원 복무규정", "대통령령");
            Add(G, "공무원보수규정", "대통령령", "보수규정");
            Add(G, "공무원수당 등에 관한 규정", "대통령령", "수당규정");
            Add(G, "공무원 여비 규정", "대통령령", "여비규정");
            Add(G, "공무원 행동강령", "대통령령", "행동강령");
            Add(G, "부정청탁 및 금품등 수수의 금지에 관한 법률", "법률", "청탁금지법", "김영란법");
            Add(G, "공직자의 이해충돌 방지법", "법률", "이해충돌방지법");
            Add(G, "공무원 인재개발법", "법률", "인재개발법");
            Three(C, "지방자치단체를 당사자로 하는 계약에 관한 법률", false, "지방계약법");
            Add(C, "국가를 당사자로 하는 계약에 관한 법률", "법률", "국가계약법");
            Add(C, "개인정보 보호법", "법률", "개인정보법");
            Add(C, "행정절차법", "법률");
            Add(C, "행정업무의 운영 및 혁신에 관한 규정", "대통령령", "행정업무규정", "공문서규정");
        }

        /// <summary>견줄 때: 띄어쓰기 · 가운뎃점 · 따옴표를 빼고 소문자로</summary>
        public static string Norm(string s)
        {
            var sb = new StringBuilder();
            foreach (char c in s ?? "")
                if (!char.IsWhiteSpace(c) && "·ㆍ・.,「」『』\"'()".IndexOf(c) < 0) sb.Append(char.ToLowerInvariant(c));
            return sb.ToString();
        }

        static readonly Regex JoRx = new Regex(@"^(?<law>.*?)\s*(?:제\s*)?(?<jo>\d{1,4})\s*조(?:\s*의\s*(?<ui>\d{1,3}))?(?<rest>.*)$");

        /// <summary>「소방시설법 시행령 15조의2 1항」 → law = 소방시설법 시행령, 조 = 제15조의2</summary>
        public static void Parse(string q, out string law, out string jo)
        {
            q = (q ?? "").Trim();
            var m = JoRx.Match(q);
            if (m.Success)
            {
                law = m.Groups["law"].Value.Trim();
                jo = "제" + m.Groups["jo"].Value + "조" + (m.Groups["ui"].Success ? "의" + m.Groups["ui"].Value : "");
            }
            else { law = q; jo = null; }
        }

        public static string LawUrl(string name, string jo)
        {
            return Base + "법령/" + Uri.EscapeDataString(name) + (jo != null ? "/" + Uri.EscapeDataString(jo) : "");
        }
        public static string NameSearchUrl(string q) { return Base + "LSW/lsSc.do?menuId=1&subMenuId=15&tabMenuId=81&query=" + Uri.EscapeDataString(q); }
        public static string BodySearchUrl(string q) { return Base + "LSW/lsSc.do?menuId=1&subMenuId=15&tabMenuId=85&tabMenuIdx=3&outmax=15&query=" + Uri.EscapeDataString(q) + "&efCheck=Y"; }

        /// <summary>맞는 법령(점수 높은 순)</summary>
        public static List<Law> Match(string lawPart)
        {
            string q = Norm(lawPart);
            var res = new List<KeyValuePair<Law, double>>();
            if (q.Length == 0) return new List<Law>();
            for (int i = 0; i < All.Count; i++)
            {
                var l = All[i];
                double best = 0;
                foreach (var k in l.Keys)
                {
                    double s = 0;
                    if (k == q) s = 100;
                    else if (k.StartsWith(q)) s = 80 - Math.Min(20, (k.Length - q.Length) * 0.5);
                    else if (k.Contains(q)) s = 55 - Math.Min(15, (k.Length - q.Length) * 0.3);
                    if (s > best) best = s;
                }
                if (best > 0) res.Add(new KeyValuePair<Law, double>(l, best - i * 0.001));
            }
            return res.OrderByDescending(p => p.Value).Select(p => p.Key).ToList();
        }

        static string Short(Law l)
        {
            var parts = new List<string>();
            if (l.Abbr.Length > 0) parts.Add("약칭 " + l.Abbr[0]);
            parts.Add(l.Type);
            parts.Add(l.Group);
            return string.Join(" · ", parts.ToArray());
        }

        /// <summary>찾는 칸 글 → 목록 줄. 빈 칸이면 즐겨찾기 · 최근 본 것 · 자주 쓰는 법령.</summary>
        public static List<LawRow> Rows(string text, IList<string[]> favs, IList<string[]> recents) { return Rows(text, favs, recents, null, null); }

        static string RuleSub(RuleBook.Rule r) { return r.Kind + (r.Org.Length > 0 && !r.Kind.StartsWith(r.Org) ? " · " + r.Org : "") + " · 행정규칙"; }

        public static LawRow RuleRow(RuleBook.Rule r, string jo)
        {
            if (r.File) return new LawRow { Kind = "rfile", Title = r.Name, Url = RuleBook.RuleUrl(r.Name, null), Sub = RuleSub(r) + " · 본문이 파일이라 국가법령정보센터 화면으로 엽니다" };
            return new LawRow { Kind = "rule", Title = r.Name + (jo != null ? "  " + jo : ""), Url = RuleBook.RuleUrl(r.Name, jo), Sub = RuleSub(r), Seq = r.ByName ? null : r.Seq, Fallback = r.Seq };
        }

        public static LawRow OrdinRow(RuleBook.Rule r, string jo)
        {
            return new LawRow { Kind = "ordin", Title = r.Name + (jo != null ? "  " + jo : ""), Url = OrdinBook.OrdinUrl(r.Name, jo), Sub = r.Kind + " · " + r.Org + " · 자치법규", Fallback = r.Seq };
        }

        /// <summary>live = 국가법령정보센터 검색 결과(null = 아직), liveState = null(검색 안 함) · wait · fail · done</summary>
        public static List<LawRow> Rows(string text, IList<string[]> favs, IList<string[]> recents, List<LiveHit> live, string liveState)
        {
            var rows = new List<LawRow>();
            string q = (text ?? "").Trim();
            if (q.Length == 0)
            {
                if (favs.Count > 0)
                {
                    rows.Add(new LawRow { Kind = "head", Title = "즐겨찾기" });
                    foreach (var f in favs) rows.Add(new LawRow { Kind = "law", Title = f[0], Url = f[1], Sub = "★ 즐겨찾기" });
                }
                if (recents.Count > 0)
                {
                    rows.Add(new LawRow { Kind = "head", Title = "최근 본 법령" });
                    foreach (var f in recents) rows.Add(new LawRow { Kind = "law", Title = f[0], Url = f[1], Sub = "최근에 연 화면" });
                }
                string g = null;
                foreach (var l in All)
                {
                    if (l.Group != g) { g = l.Group; rows.Add(new LawRow { Kind = "head", Title = g }); }
                    rows.Add(new LawRow { Kind = "law", Title = l.Name, Url = LawUrl(l.Name, null), Sub = Short(l) });
                }
                rows.Add(new LawRow { Kind = "head", Title = "고시 · 훈령 · 예규 " + RuleBook.All.Count + "개 — 이름 일부를 치면 찾습니다(예: NFPC 101 · 현장지휘관 · 소방청 훈령)" });
                rows.Add(new LawRow { Kind = "head", Title = "자치법규 — 인천광역시 조례 · 규칙 " + OrdinBook.All.Count + "개 + 전국 검색(예: 인천 행정기구 · 화재예방 조례)" });
                return rows;
            }
            string law, jo;
            Parse(q, out law, out jo);
            bool kindWord = RuleBook.KindWords.Any(k => q.Split(' ').Contains(k));
            bool onlyOrdin = OrdinBook.Asked(q);
            if (onlyOrdin) law = OrdinBook.NamePart(law);
            var hits = kindWord || onlyOrdin ? new List<Law>() : Match(law);
            foreach (var l in hits.Take(8))
                rows.Add(new LawRow { Kind = "law", Title = l.Name + (jo != null ? "  " + jo : ""), Url = LawUrl(l.Name, jo), Sub = Short(l) });
            // 고시 · 훈령 · 예규(목록) — 친 낱말이 이름 · 종류 · 소관에 모두 들어 있는 것
            var rules = onlyOrdin ? new List<RuleBook.Rule>() : RuleBook.Match(law);
            if (rules.Count > 0)
            {
                int cap = LawBook.Norm(RuleBook.NamePart(law)).Length == 0 ? 40 : 12;   // 「훈령」「소방청 고시」만 치면 넉넉히
                rows.Add(new LawRow { Kind = "head", Title = "고시 · 훈령 · 예규" + (rules.Count > cap ? "  (" + rules.Count + "개 중 " + cap + "개 — 낱말을 더 치면 좁혀집니다)" : "") });
                foreach (var r in rules.Take(cap)) rows.Add(RuleRow(r, jo));
            }
            // 자치법규(인천광역시 조례 · 규칙 목록)
            var ords = kindWord ? new List<RuleBook.Rule>() : OrdinBook.Match(law);
            if (ords.Count > 0)
            {
                int cap = onlyOrdin && LawBook.Norm(law).Length == 0 ? 40 : 12;
                rows.Add(new LawRow { Kind = "head", Title = "자치법규 · 인천광역시 조례 · 규칙" + (ords.Count > cap ? "  (" + ords.Count + "개 중 " + cap + "개 — 낱말을 더 치면 좁혀집니다)" : "") });
                foreach (var r in ords.Take(cap)) rows.Add(OrdinRow(r, jo));
            }
            // 국가법령정보센터 이름 검색 결과(목록에 없는 법령 · 행정규칙)
            var shown = new HashSet<string>(hits.Take(8).Select(l => "law" + Norm(l.Name)).Concat(rules.Select(r => "rule" + r.NameKey)).Concat(ords.Select(r => "ordin" + r.NameKey)));
            var more = new List<LawRow>(); var moreO = new List<LawRow>();
            if (live != null)
                foreach (var h in live)
                {
                    string nk = Norm(h.Name);
                    if (!shown.Add(h.Cat + nk)) continue;
                    if (h.Cat == "rule" && RuleBook.All.Any(r => r.NameKey == nk && r.Org == h.Org)) continue;
                    if (h.Cat == "law" && All.Any(l => Norm(l.Name) == nk)) continue;
                    if (h.Cat == "ordin")
                    {
                        if (OrdinBook.All.Any(r => r.NameKey == nk)) continue;
                        if (moreO.Count < 10) moreO.Add(new LawRow { Kind = "live", Title = h.Name + (jo != null ? "  " + jo : ""), Url = OrdinBook.OrdinUrl(h.Name, jo), Sub = h.Kind + " · " + h.Org + " · 자치법규" + (h.Si.Length > 0 ? " · 공포 " + h.Si : ""), Seq = h.Seq });
                        continue;
                    }
                    if (onlyOrdin) continue;
                    more.Add(h.Cat == "law"
                        ? new LawRow { Kind = "live", Title = h.Name + (jo != null ? "  " + jo : ""), Url = LawUrl(h.Name, jo), Sub = h.Kind + " · " + h.Org + (h.Si.Length > 0 ? " · 시행 " + h.Si : ""), Seq = h.Seq, EfYd = h.EfYd }
                        : new LawRow { Kind = "live", Title = h.Name + (jo != null ? "  " + jo : ""), Url = RuleBook.RuleUrl(h.Name, jo), Sub = h.Kind + (h.Org.Length > 0 && !h.Kind.StartsWith(h.Org) ? " · " + h.Org : "") + (h.Si.Length > 0 ? " · 시행 " + h.Si : ""), Seq = h.Seq });
                    if (more.Count >= 12) break;
                }
            if (liveState == "wait") rows.Add(new LawRow { Kind = "wait", Title = "국가법령정보센터에서 더 찾는 중…" });
            else if (liveState == "fail") rows.Add(new LawRow { Kind = "wait", Title = "국가법령정보센터 검색을 하지 못했습니다 — 인터넷 연결을 확인해 주세요" });
            else
            {
                if (more.Count > 0) { rows.Add(new LawRow { Kind = "head", Title = "국가법령정보센터 검색 결과" }); rows.AddRange(more); }
                if (moreO.Count > 0) { rows.Add(new LawRow { Kind = "head", Title = "자치법규 검색 결과(전국)" }); rows.AddRange(moreO); }
            }
            // 목록에 없는 법령 이름 + 조문: 국가법령정보센터가 약칭도 알아보므로 친 이름 그대로 연다
            if (hits.Count == 0 && rules.Count == 0 && ords.Count == 0 && more.Count == 0 && moreO.Count == 0 && liveState != "wait" && !onlyOrdin && jo != null && Norm(law).Length >= 2)
                rows.Insert(0, new LawRow { Kind = "guess", Title = "「" + law + "」 " + jo + " 열기", Url = LawUrl(law.Replace(" ", ""), jo), Sub = "목록에 없는 이름 — 국가법령정보센터에서 그 이름으로 엽니다" });
            string word = jo != null && law.Length > 0 ? law : q;
            if (rows.Count > 0) rows.Add(new LawRow { Kind = "head", Title = "국가법령정보센터 화면에서 찾기" });
            rows.Add(new LawRow { Kind = "name", Title = "법령 이름에서 찾기:  " + word, Url = NameSearchUrl(word), Sub = "국가법령정보센터 · 현행 법령 이름 검색" });
            rows.Add(new LawRow { Kind = "body", Title = "조문 내용에서 찾기:  " + q, Url = BodySearchUrl(q), Sub = "예) 외부강의 · 비행승인 · 교육훈련 — 그 낱말이 든 조문" });
            rows.Add(new LawRow { Kind = "rname", Title = "행정규칙 이름에서 찾기:  " + RuleBook.NamePart(word), Url = RuleBook.SearchUrl(RuleBook.NamePart(word)), Sub = "국가법령정보센터 · 고시 · 훈령 · 예규 이름 검색" });
            rows.Add(new LawRow { Kind = "oname", Title = "자치법규 이름에서 찾기:  " + OrdinBook.NamePart(RuleBook.NamePart(word)), Url = OrdinBook.SearchUrl(OrdinBook.NamePart(RuleBook.NamePart(word))), Sub = "국가법령정보센터 · 전국 조례 · 규칙 이름 검색" });
            return rows;
        }
    }

    /// <summary>즐겨찾기 · 최근 본 것(이 PC 에만, 한 줄 = 이름 TAB 주소)</summary>
    class LawStore
    {
        readonly string favFile = Path.Combine(Host.DataDir, "law-fav.txt"), recFile = Path.Combine(Host.DataDir, "law-recent.txt");
        public readonly List<string[]> Favs, Recents;
        public LawStore() { Favs = Load(favFile); Recents = Load(recFile); }
        static List<string[]> Load(string f)
        {
            var r = new List<string[]>();
            try { if (File.Exists(f)) foreach (var line in File.ReadAllLines(f, Encoding.UTF8)) { var p = line.Split('\t'); if (p.Length == 2 && p[1].StartsWith(LawBook.Base)) r.Add(p); } } catch { }
            return r;
        }
        static void Save(string f, List<string[]> l)
        {
            try { Directory.CreateDirectory(Path.GetDirectoryName(f)); File.WriteAllLines(f, l.Select(p => p[0] + "\t" + p[1]).ToArray(), Encoding.UTF8); } catch { }
        }
        public bool IsFav(string url) { return Favs.Any(p => p[1] == url); }
        public void ToggleFav(string title, string url)
        {
            int i = Favs.FindIndex(p => p[1] == url);
            if (i >= 0) Favs.RemoveAt(i); else Favs.Add(new[] { Clean(title), url });
            Save(favFile, Favs);
        }
        public void Saw(string title, string url)
        {
            Recents.RemoveAll(p => p[1] == url);
            Recents.Insert(0, new[] { Clean(title), url });
            while (Recents.Count > 8) Recents.RemoveAt(Recents.Count - 1);
            Save(recFile, Recents);
        }
        static string Clean(string s) { return Regex.Replace(s ?? "", @"\s+", " ").Replace("\t", " ").Trim(); }
    }

    class LawForm : Form
    {
        readonly Host host;
        readonly LawStore store = new LawStore();
        readonly QuickFind.SearchBox search;
        readonly TextBox box;
        readonly ListBox list = new ListBox();
        readonly Panel head = new Panel(), foot = new Panel();
        readonly Timer debounce = new Timer { Interval = 90 };
        readonly ContextMenuStrip menu = new ContextMenuStrip();
        List<LawRow> rows = new List<LawRow>();
        readonly Font fTitle, fSub, fHead, fBrand, fNote, fStar;
        float k;
        string note; DateTime noteUntil;
        public static Action<string> OpenHook;     // 시험: 브라우저를 열지 않고 주소만 남김
        // 조문 읽기 칸(3.10~): 법령 줄을 누르면 인터넷 창 대신 이 창 안에 조문 원문을 보여 준다
        readonly Panel reader = new Panel(), rbar = new Panel();
        readonly RichTextBox rtb = new RichTextBox();
        QuickFind.Chip bBack, bPrev, bNext, bCopy, bWeb, bRetry, bByl, bFind, fPrev, fNext, fClose;
        // 조문 창 안 낱말 찾기(3.13)
        readonly Panel fbar = new Panel();
        QuickFind.SearchBox fsearch; TextBox fbox;
        readonly Timer fdeb = new Timer { Interval = 250 };
        string fq = ""; readonly List<int[]> occ = new List<int[]>(); int occPos = -1; LawDoc occDoc; bool fscroll; Rectangle cntR;
        [System.Runtime.InteropServices.DllImport("user32.dll", CharSet = System.Runtime.InteropServices.CharSet.Unicode, EntryPoint = "SendMessageW")] static extern IntPtr SendMsgStr(IntPtr h, int m, IntPtr w, string l);
        readonly ContextMenuStrip bylMenu = new ContextMenuStrip();
        // 시행령 · 시행규칙 함께 보기(3.12~): 법 · 영 · 규칙 세 문서(보고 있는 것 포함), 받는 중 표시
        LawDoc[] fam; string famBase; bool famWait; int famId; string lastMiss;
        LawDoc cur; int curIdx = -1; string curUrl, curName, curJo, curCat = "law", curSeq, curEf, curFb; int reqId;
        // 국가법령정보센터 이름 검색(3.11~): 치다가 0.35초 멈추면 뒤에서 돌리고, 오면 목록 아래에 더한다
        readonly Timer liveT = new Timer { Interval = 350 };
        readonly Dictionary<string, List<LiveHit>> liveCache = new Dictionary<string, List<LiveHit>>();
        readonly HashSet<string> liveFail = new HashSet<string>();
        string liveKey; int liveId;
        public static string LiveKeyOf(string text)
        {
            string law, jo; LawBook.Parse((text ?? "").Trim(), out law, out jo);
            string k = RuleBook.NamePart(law).Trim();
            return LawBook.Norm(k).Length >= 2 ? k : null;
        }
        readonly Font fRead, fReadB, fReadT, fReadS;
        [System.Runtime.InteropServices.DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, IntPtr l);
        public bool Reading { get { return reader.Visible; } }

        int S(float v) { return (int)Math.Round(v * k); }

        public LawForm(Host host)
        {
            this.host = host;
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;
            Text = "태데스크 · 법령 찾기";   // 3.21: 영어 이름(TAE LAW) 대신
            Font = new Font("Malgun Gothic", 10f);
            fTitle = new Font("Malgun Gothic", 10.5f);
            fSub = new Font("Malgun Gothic", 8.5f);
            fHead = new Font("Malgun Gothic", 8.5f, FontStyle.Bold);
            fBrand = new Font("Malgun Gothic", 12f, FontStyle.Bold);
            fNote = new Font("Malgun Gothic", 8.5f);
            fStar = new Font("Segoe UI Symbol", 13f);
            fRead = new Font("Malgun Gothic", 11f);
            fReadB = new Font("Malgun Gothic", 11f, FontStyle.Bold);
            fReadT = new Font("Malgun Gothic", 13f, FontStyle.Bold);
            fReadS = new Font("Malgun Gothic", 9f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            StartPosition = FormStartPosition.Manual;
            KeyPreview = true;
            ShowInTaskbar = true;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            Size = new Size(S(640), S(600));
            MinimumSize = new Size(S(460), S(380));

            head.Dock = DockStyle.Top; head.Height = S(104); head.BackColor = Theme.Bg;
            head.Paint += (s, e) =>
            {
                var g = e.Graphics; g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
                TextRenderer.DrawText(g, "법령 찾기", fBrand, new Point(S(16), S(12)), Theme.Text);
                int w = TextRenderer.MeasureText("법령 찾기", fBrand).Width;
                TextRenderer.DrawText(g, "국가법령정보센터 법령 · 고시 · 훈령 · 예규 · 자치법규", fNote, new Point(S(16) + w + S(4), S(16)), Theme.Dim);
            };
            search = new QuickFind.SearchBox(k) { Hint = "Ctrl+Alt+L" };
            box = search.Box;
            search.SetBounds(S(14), S(44), S(600), S(46));
            search.Anchor = AnchorStyles.Left | AnchorStyles.Top | AnchorStyles.Right;
            box.Font = new Font("Malgun Gothic", 12f);
            head.Controls.Add(search);
            head.Resize += (s, e) => search.Width = head.ClientSize.Width - S(28);

            foot.Dock = DockStyle.Bottom; foot.Height = S(30); foot.BackColor = Theme.Bg2;
            foot.Paint += (s, e) =>
            {
                string t = note != null && DateTime.Now < noteUntil ? note : reader.Visible ? (fbar.Visible ? "Enter 다음 · Shift+Enter 앞     PgUp · PgDn 앞 · 뒤 조문     Esc 찾기 닫기" : "Ctrl+F 낱말 찾기     PgUp · PgDn 앞 · 뒤 조     Ctrl+B 별표     Esc 목록") : "예) 소방시설법 12조 · NFPC 101 · 현장지휘관 · 외부강의      Enter 열기 · ☆ 즐겨찾기";
                TextRenderer.DrawText(e.Graphics, t, fNote, new Rectangle(S(12), 0, foot.Width - S(16), foot.Height), note != null && DateTime.Now < noteUntil ? Theme.Cyan : Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.Left);
            };

            list.Dock = DockStyle.Fill;
            list.BorderStyle = BorderStyle.None;
            list.BackColor = Theme.Bg; list.ForeColor = Theme.Text;
            list.DrawMode = DrawMode.OwnerDrawVariable;
            list.IntegralHeight = false;
            list.MeasureItem += (s, e) => { e.ItemHeight = e.Index >= 0 && e.Index < rows.Count && (rows[e.Index].Kind == "head" || rows[e.Index].Kind == "wait") ? S(30) : S(54); };
            list.DrawItem += DrawRow;
            list.MouseUp += OnListMouse;
            // 묶음 제목 줄(소방 · 즐겨찾기 …)은 고를 수 없다 — 눌러도 가까운 법령 줄로 옮긴다
            list.SelectedIndexChanged += (s, e) =>
            {
                int i = list.SelectedIndex;
                if (i < 0 || i >= rows.Count || rows[i].Selectable) return;
                for (int j = i + 1; j < rows.Count; j++) if (rows[j].Selectable) { list.SelectedIndex = j; return; }
                for (int j = i - 1; j >= 0; j--) if (rows[j].Selectable) { list.SelectedIndex = j; return; }
            };
            list.MouseMove += (s, e) => { int i = list.IndexFromPoint(e.Location); list.Cursor = i >= 0 && i < rows.Count && rows[i].Selectable ? Cursors.Hand : Cursors.Default; };
            list.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter) { OpenRow(list.SelectedIndex, e.Shift); e.Handled = e.SuppressKeyPress = true; }
                else if (e.KeyCode == Keys.Up && FirstSel() == list.SelectedIndex) { box.Focus(); e.Handled = true; }
            };
            list.HandleCreated += (s, e) => { try { Theme.SetWindowTheme(list.Handle, "DarkMode_Explorer", null); } catch { } };

            BuildReader();
            Controls.Add(list); Controls.Add(reader); Controls.Add(foot); Controls.Add(head);

            // 찾는 칸: 글자만 읽는다(칸의 글 · 커서를 건드리지 않음 — 한글 조합이 깨지지 않게)
            box.TextChanged += (s, e) => { if (reader.Visible) ShowList(false); debounce.Stop(); debounce.Start(); };
            debounce.Tick += (s, e) => { debounce.Stop(); Refill(); };
            liveT.Tick += (s, e) => { liveT.Stop(); RunLive(); };
            box.KeyDown += (s, e) =>
            {
                if (reader.Visible)
                {
                    if (ReaderKey(e.KeyCode, e.Shift)) e.Handled = e.SuppressKeyPress = true;
                    return;
                }
                if (e.KeyCode == Keys.Down || e.KeyCode == Keys.Up)
                {
                    if (debounce.Enabled) { debounce.Stop(); Refill(); }
                    Step(e.KeyCode == Keys.Down ? 1 : -1);
                    e.Handled = e.SuppressKeyPress = true;
                }
                else if (e.KeyCode == Keys.Enter)
                {
                    if (debounce.Enabled) { debounce.Stop(); Refill(); }
                    OpenRow(list.SelectedIndex, e.Shift);
                    e.Handled = e.SuppressKeyPress = true;
                }
            };

            Theme.DarkMenu(menu);
            menu.Opening += (s, e) =>
            {
                menu.Items.Clear();
                int i = list.SelectedIndex;
                if (i < 0 || i >= rows.Count || !rows[i].Selectable) { e.Cancel = true; return; }
                var r = rows[i];
                bool law = r.Opens;
                menu.Items.Add(law ? "조문 보기" : "열기", null, (a, b) => OpenRow(i, false));
                menu.Items.Add(law ? "국가법령정보센터 화면으로 열기" : "보통 인터넷 창으로 열기", null, (a, b) => OpenRow(i, true));
                if (r.Starrable)
                    menu.Items.Add(store.IsFav(r.Url) ? "즐겨찾기에서 빼기" : "즐겨찾기에 넣기", null, (a, b) => { store.ToggleFav(r.Title, r.Url); Refill(); });
                menu.Items.Add("주소 복사", null, (a, b) => { try { Clipboard.SetText(r.Url); Say("주소를 복사했습니다 — 문서에 붙여 넣으세요"); } catch { } });
            };
            list.ContextMenuStrip = menu;
            Refill();
        }

        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); try { Theme.DarkFrame(Handle); } catch { } }

        void Say(string s) { note = s; noteUntil = DateTime.Now.AddSeconds(4); foot.Invalidate(); var t = new Timer { Interval = 4100 }; t.Tick += (a, b) => { t.Stop(); t.Dispose(); foot.Invalidate(); }; t.Start(); }

        int FirstSel() { for (int i = 0; i < rows.Count; i++) if (rows[i].Selectable) return i; return -1; }

        void Step(int d)
        {
            int i = list.SelectedIndex;
            for (int j = i + d; j >= 0 && j < rows.Count; j += d)
                if (rows[j].Selectable) { list.SelectedIndex = j; return; }
        }

        public void Refill() { Refill(false); }

        /// <summary>keep = 검색 결과가 늦게 와서 다시 채울 때 — 고른 줄 · 보던 자리를 그대로 둔다</summary>
        void Refill(bool keep)
        {
            string key = LiveKeyOf(box.Text);
            List<LiveHit> live = null; string state = null;
            if (key != null)
            {
                if (liveCache.TryGetValue(key, out live)) state = "done";
                else if (liveFail.Contains(key)) state = "fail";
                else { state = "wait"; if (liveKey != key) { liveKey = key; liveT.Stop(); liveT.Start(); } }
            }
            else { liveKey = null; liveT.Stop(); }
            string selUrl = keep && list.SelectedIndex >= 0 && list.SelectedIndex < rows.Count ? rows[list.SelectedIndex].Url : null;
            // 검색 결과가 늦게 왔을 때: 저절로 골라 둔 맨 윗줄이 「이름에서 찾기」 같은 찾기 줄이면 놓아 두지 않고 새로 온 첫 결과를 고른다(Enter = 가장 맞는 것)
            if (selUrl != null && list.SelectedIndex == FirstSel() && !rows[list.SelectedIndex].Opens && rows[list.SelectedIndex].Kind != "rfile") selUrl = null;
            int top = list.TopIndex;
            rows = LawBook.Rows(box.Text, store.Favs, store.Recents, live, state);
            list.BeginUpdate();
            list.Items.Clear();
            foreach (var r in rows) list.Items.Add(r.Title);
            int f = FirstSel();
            int si = selUrl != null ? rows.FindIndex(r => r.Selectable && r.Url == selUrl) : -1;
            if (si >= 0) { list.SelectedIndex = si; list.TopIndex = Math.Min(top, Math.Max(0, rows.Count - 1)); }
            else if (f >= 0) { list.SelectedIndex = f; list.TopIndex = 0; }
            list.EndUpdate();
        }

        void RunLive()
        {
            string key = liveKey;
            if (key == null || liveCache.ContainsKey(key)) return;
            int id = ++liveId;
            TaeTools.Dock.Trace("lawlive ask " + key);
            System.Threading.ThreadPool.QueueUserWorkItem(_ =>
            {
                string err = null; List<LiveHit> hits = null;
                try { hits = LawLive.Search(key, out err); } catch (Exception ex) { err = ex.Message; }
                try
                {
                    BeginInvoke(new Action(() =>
                    {
                        if (hits != null) liveCache[key] = hits; else liveFail.Add(key);
                        TaeTools.Dock.Trace(hits != null ? "lawlive n=" + hits.Count + " " + key : "lawlive fail " + (err ?? "?").Replace('\n', ' '));
                        if (id == liveId && LiveKeyOf(box.Text) == key && !reader.Visible) Refill(true);
                    }));
                }
                catch { }
            });
        }

        Rectangle StarRect(Rectangle b) { return new Rectangle(b.Right - S(46), b.Top + (b.Height - S(30)) / 2, S(34), S(30)); }

        void DrawRow(object sender, DrawItemEventArgs e)
        {
            if (e.Index < 0 || e.Index >= rows.Count) return;
            var g = e.Graphics; var r = rows[e.Index]; var b = e.Bounds;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var bg = new SolidBrush(Theme.Bg)) g.FillRectangle(bg, b);
            if (r.Kind == "head" || r.Kind == "wait")
            {
                TextRenderer.DrawText(g, r.Title, r.Kind == "head" ? fHead : fSub, new Rectangle(b.X + S(18), b.Y + S(8), b.Width - S(24), b.Height - S(8)), r.Kind == "head" ? Theme.Cyan : Theme.Dim, TextFormatFlags.Left | TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis);
                return;
            }
            bool sel = (e.State & DrawItemState.Selected) != 0;
            var card = new RectangleF(b.X + S(8), b.Y + S(3), b.Width - S(16), b.Height - S(6));
            if (sel)
                using (var p = Theme.Round(card, S(10)))
                {
                    using (var sb = new SolidBrush(Theme.Sel)) g.FillPath(sb, p);
                    using (var pen = new Pen(Color.FromArgb(150, Theme.Cyan))) g.DrawPath(pen, p);
                }
            // 왼쪽 표시: 법령 = 주황 막대, 찾기 = 청록 돋보기 점
            var mark = new RectangleF(card.X + S(10), card.Y + card.Height / 2 - S(11), S(4), S(22));
            using (var mb = new SolidBrush(MarkColor(r))) g.FillRectangle(mb, mark);
            int x = (int)card.X + S(24);
            bool star = r.Starrable;
            int right = star ? S(52) : S(14);
            TextRenderer.DrawText(g, r.Title, fTitle, new Rectangle(x, (int)card.Y + S(6), (int)card.Right - right - x, S(24)), Theme.Text, TextFormatFlags.Left | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            TextRenderer.DrawText(g, r.Sub ?? "", fSub, new Rectangle(x, (int)card.Y + S(28), (int)card.Right - right - x, S(18)), Theme.Dim, TextFormatFlags.Left | TextFormatFlags.EndEllipsis | TextFormatFlags.NoPrefix);
            if (star)
            {
                bool on = store.IsFav(r.Url);
                var sr = StarRect(b);
                TextRenderer.DrawText(g, on ? "★" : "☆", fStar, sr, on ? Theme.Orange : Theme.Dim, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            }
        }

        static readonly Color RuleGreen = Color.FromArgb(0x6F, 0xD0, 0x8C), OrdinViolet = Color.FromArgb(0xB4, 0x9C, 0xFF);
        // 왼쪽 막대: 법령 = 주황, 고시 · 훈령 · 예규 = 초록, 자치법규 = 보라, 찾기 = 청록, 짐작 = 회색
        static Color MarkColor(LawRow r)
        {
            if (r.Kind == "guess") return Theme.Muted;
            if (r.Kind == "rfile") return RuleGreen;
            if (!r.Opens) return Theme.Cyan;
            string c, n, j;
            if (!LawText.SplitUrl(r.Url, out c, out n, out j)) return Theme.Orange;
            return c == "rule" ? RuleGreen : c == "ordin" ? OrdinViolet : Theme.Orange;
        }

        void OnListMouse(object sender, MouseEventArgs e)
        {
            int i = list.IndexFromPoint(e.Location);
            if (i < 0 || i >= rows.Count || !rows[i].Selectable) return;
            if (e.Button == MouseButtons.Right) { list.SelectedIndex = i; return; }
            if (e.Button != MouseButtons.Left) return;
            var r = rows[i];
            if (r.Starrable && StarRect(list.GetItemRectangle(i)).Contains(e.Location))
            {
                store.ToggleFav(r.Title, r.Url);
                Say(store.IsFav(r.Url) ? "즐겨찾기에 넣었습니다 — 빈 칸일 때 맨 위에 나옵니다" : "즐겨찾기에서 뺐습니다");
                if (box.Text.Trim().Length == 0) Refill(); else list.Invalidate();
                return;
            }
            OpenRow(i, ModifierKeys == Keys.Shift);
        }

        void OpenRow(int i, bool plain)
        {
            if (i < 0 || i >= rows.Count || !rows[i].Selectable) return;
            var r = rows[i];
            if (r.Starrable) store.Saw(r.Title, r.Url);
            TaeTools.Dock.Trace("lawopen " + r.Kind + " " + r.Url);
            string cat, nm, jo;
            if (!plain && r.Opens && LawText.SplitUrl(r.Url, out cat, out nm, out jo))
            {
                string fb = r.Fallback;
                if (cat == "rule" && fb == null) { var rb = RuleBook.Find(nm); if (rb != null) fb = rb.Seq; }   // 즐겨찾기 · 최근 줄
                if (cat == "ordin" && fb == null) { var ob = OrdinBook.Find(nm); if (ob != null) fb = ob.Seq; }
                ShowReader(r.Url, cat, nm, jo, r.Seq, r.EfYd, fb);
                return;
            }
            string web = r.Url;
            if (r.Opens && LawText.SplitUrl(r.Url, out cat, out nm, out jo) && cat == "rule") web = RuleBook.RuleUrl(nm, null);   // 행정규칙 화면은 조 주소가 없다
            if (OpenHook != null) { OpenHook(web); Say("열었습니다: " + r.Title); return; }
            Hide();
            host.OpenWeb(web, plain);
        }

        // ───────── 조문 읽기 칸 ─────────
        void BuildReader()
        {
            reader.Dock = DockStyle.Fill; reader.Visible = false; reader.BackColor = Theme.Bg;
            rbar.Dock = DockStyle.Top; rbar.Height = S(50); rbar.BackColor = Theme.Bg;
            rbar.Paint += (s, e) => { using (var pen = new Pen(Theme.Line)) e.Graphics.DrawLine(pen, S(12), rbar.Height - 1, rbar.Width - S(12), rbar.Height - 1); };
            Func<string, QuickFind.Chip> chip = t =>
            {
                var c = new QuickFind.Chip(t) { Font = new Font("Malgun Gothic", 9.5f) };
                var m = c.Measure(); c.Size = new Size(m.Width + S(6), S(32));
                rbar.Controls.Add(c);
                return c;
            };
            bBack = chip("← 목록"); bPrev = chip("◀ 앞 조"); bNext = chip("뒤 조 ▶"); bCopy = chip("복사"); bWeb = chip("원문 화면"); bRetry = chip("다시 받기"); bByl = chip("별표·서식"); bFind = chip("찾기");
            bFind.Click += (s, e) => { if (fbar.Visible) CloseFind(); else OpenFind(); };
            bRetry.Visible = false; bByl.Visible = false;
            bByl.Click += (s, e) => ShowBylMenu();
            Theme.DarkMenu(bylMenu);
            bBack.Click += (s, e) => ShowList(true);
            bPrev.Click += (s, e) => Go(-1);
            bNext.Click += (s, e) => Go(1);
            bCopy.Click += (s, e) => CopyNow();
            bWeb.Click += (s, e) => OpenWebNow();
            bRetry.Click += (s, e) => Fetch(true);
            rbar.Resize += (s, e) => LayoutBar();
            LayoutBar();

            rtb.Dock = DockStyle.Fill;
            rtb.ReadOnly = true; rtb.BorderStyle = BorderStyle.None;
            rtb.BackColor = Theme.Bg; rtb.ForeColor = Theme.Text; rtb.Font = fRead;
            rtb.DetectUrls = false; rtb.WordWrap = true; rtb.ShortcutsEnabled = true;
            rtb.ScrollBars = RichTextBoxScrollBars.Vertical;
            rtb.HandleCreated += (s, e) => { try { Theme.SetWindowTheme(rtb.Handle, "DarkMode_Explorer", null); } catch { } };
            rtb.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.PageUp || e.KeyCode == Keys.PageDown || e.KeyCode == Keys.Back || (e.KeyCode == Keys.B && e.Control)) { if (ReaderKey(e.KeyCode, e.Shift)) e.Handled = e.SuppressKeyPress = true; }
            };
            var pad = new Panel { Dock = DockStyle.Fill, BackColor = Theme.Bg, Padding = new Padding(S(18), S(10), S(8), S(6)) };
            pad.Controls.Add(rtb);
            BuildFind();
            reader.Controls.Add(pad); reader.Controls.Add(fbar); reader.Controls.Add(rbar);
        }

        // ───────── 조문 창 안 낱말 찾기 ─────────
        void BuildFind()
        {
            fbar.Dock = DockStyle.Top; fbar.Height = S(52); fbar.BackColor = Theme.Bg2; fbar.Visible = false;
            fsearch = new QuickFind.SearchBox(k) { Hint = "" };
            fbox = fsearch.Box;
            fbox.Font = new Font("Malgun Gothic", 11f);
            fbox.HandleCreated += (s, e) => { try { SendMsgStr(fbox.Handle, 0x1501, (IntPtr)1, "이 법령에서 낱말 찾기"); } catch { } };
            fbar.Controls.Add(fsearch);
            Func<string, QuickFind.Chip> fchip = t =>
            {
                var c = new QuickFind.Chip(t) { Font = new Font("Malgun Gothic", 9.5f) };
                var m = c.Measure(); c.Size = new Size(Math.Max(m.Width + S(6), S(36)), S(32));
                fbar.Controls.Add(c);
                return c;
            };
            fPrev = fchip("▲"); fNext = fchip("▼"); fClose = fchip("닫기");
            fPrev.Click += (s, e) => FindStep(-1);
            fNext.Click += (s, e) => FindStep(1);
            fClose.Click += (s, e) => CloseFind();
            fbar.Resize += (s, e) => LayoutFind();
            fbar.Paint += (s, e) =>
            {
                var g = e.Graphics; g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
                string t; Color c = Theme.Muted;
                if (fq.Length == 0) t = "";
                else if (occ.Count == 0) { t = "없음"; c = Theme.Orange; }
                else
                {
                    int arts = occ.Select(o => o[0]).Distinct().Count();
                    t = (occPos >= 0 ? (occPos + 1) + " / " : "") + occ.Count + "곳 · " + arts + "개 조";
                    c = Theme.Text;
                }
                TextRenderer.DrawText(g, t, fNote, cntR, c, TextFormatFlags.Left | TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis);
                using (var pen = new Pen(Theme.Line)) g.DrawLine(pen, 0, fbar.Height - 1, fbar.Width, fbar.Height - 1);
            };
            // 칸의 글은 읽기만 한다(글 · 커서를 건드리지 않음 — 한글 조합이 깨지지 않게)
            fbox.TextChanged += (s, e) => { fdeb.Stop(); fdeb.Start(); };
            fdeb.Tick += (s, e) => { fdeb.Stop(); FindQuery(); };
            fbox.KeyDown += (s, e) =>
            {
                if (e.KeyCode == Keys.Enter) { FindStep(e.Shift ? -1 : 1); e.Handled = e.SuppressKeyPress = true; }
                else if (e.KeyCode == Keys.Down) { FindStep(1); e.Handled = e.SuppressKeyPress = true; }
                else if (e.KeyCode == Keys.Up) { FindStep(-1); e.Handled = e.SuppressKeyPress = true; }
                else if (e.KeyCode == Keys.PageUp || e.KeyCode == Keys.PageDown) { ReaderKey(e.KeyCode, false); e.Handled = e.SuppressKeyPress = true; }
            };
            LayoutFind();
        }

        void LayoutFind()
        {
            if (fsearch == null) return;
            int x = fbar.ClientSize.Width - S(12);
            foreach (var c in new[] { fClose, fNext, fPrev }) { x -= c.Width; c.Location = new Point(x, (fbar.Height - c.Height) / 2); x -= S(6); }
            int cw = Math.Min(S(150), Math.Max(S(70), (fbar.ClientSize.Width - S(12)) / 4));
            cntR = new Rectangle(x - cw, 0, cw, fbar.Height);
            int h = S(40);
            fsearch.SetBounds(S(12), (fbar.Height - h) / 2, Math.Max(S(80), cntR.Left - S(8) - S(12)), h);
            fbar.Invalidate();
        }

        void OpenFind()
        {
            if (!reader.Visible) return;
            string sel = rtb.SelectionLength > 0 && rtb.SelectionLength <= 40 ? rtb.SelectedText.Trim() : "";
            if (sel.Length > 0 && sel.IndexOf('\n') < 0) fbox.Text = sel;
            if (!fbar.Visible) { fbar.Visible = true; LayoutFind(); }
            bFind.On = true; bFind.Invalidate(); foot.Invalidate();
            fbox.Focus(); fbox.SelectAll();
            fdeb.Stop(); FindQuery();
            TaeTools.Dock.Trace("lawfind open");
        }

        void CloseFind() { CloseFind(true); }

        void CloseFind(bool redraw)
        {
            if (!fbar.Visible && fq.Length == 0) return;
            fdeb.Stop();
            fbar.Visible = false; bFind.On = false; bFind.Invalidate(); foot.Invalidate();
            bool had = fq.Length > 0;
            fq = ""; occ.Clear(); occPos = -1; occDoc = null;
            if (redraw)
            {
                if (had && cur != null && reader.Visible) ShowDoc(lastMiss, true);
                if (reader.Visible) rtb.Focus();
            }
            TaeTools.Dock.Trace("lawfind close");
        }

        /// <summary>이 법령의 조문마다 찾은 곳 수(창에 보이는 글과 같은 글로 센다)</summary>
        void Recount()
        {
            occ.Clear(); occPos = -1; occDoc = cur;
            if (cur == null || fq.Length == 0) return;
            for (int i = 0; i < cur.Arts.Count; i++)
            {
                var tmp = new List<Run>(); Art(tmp, cur.Arts[i], true);
                int n = 0; foreach (var r in tmp) n += LawFind.Matches(r.T, fq).Count;
                for (int j = 0; j < n; j++) occ.Add(new[] { i, j });
            }
        }

        void FindQuery()
        {
            string nq = LawFind.Norm(fbox.Text);
            if (nq == fq && occDoc == cur) return;
            fq = nq; Recount();
            if (cur != null && reader.Visible)
            {
                if (curIdx >= 0) occPos = occ.FindIndex(o => o[0] == curIdx);
                fscroll = true; ShowDoc(lastMiss, true);
            }
            fbar.Invalidate();
            if (fq.Length > 0) TaeTools.Dock.Trace("lawfind q=" + fq + " n=" + occ.Count + " arts=" + occ.Select(o => o[0]).Distinct().Count());
        }

        void FindStep(int dir)
        {
            fdeb.Stop(); FindQuery();
            if (cur == null || fq.Length == 0) return;
            int n = occ.Count;
            if (n == 0) { Say("「" + fbox.Text.Trim() + "」 — 이 법령에는 없습니다"); return; }
            int p; bool wrap = false;
            if (occPos >= 0 && curIdx >= 0 && occ[occPos][0] == curIdx) p = occPos + dir;
            else if (curIdx < 0) p = dir > 0 ? 0 : n - 1;
            else { p = dir > 0 ? occ.FindIndex(o => o[0] > curIdx) : occ.FindLastIndex(o => o[0] < curIdx); if (p < 0) p = dir > 0 ? n : -1; }
            if (p >= n) { p = 0; wrap = true; }
            if (p < 0) { p = n - 1; wrap = true; }
            occPos = p;
            int ai = occ[p][0];
            bool moved = ai != curIdx;
            if (moved) SetArt(ai);
            fscroll = true;
            ShowDoc(moved ? null : lastMiss, !moved);
            if (wrap && n > 1) Say(dir > 0 ? "끝까지 찾아 처음부터 다시 찾습니다" : "처음까지 찾아 끝부터 다시 찾습니다");
            TaeTools.Dock.Trace("lawfind go " + cur.Arts[ai].Jo + " " + (p + 1) + "/" + n);
        }

        void LayoutBar()
        {
            if (bBack == null) return;
            int y = (rbar.Height - bBack.Height) / 2, gap = S(6);
            bBack.Location = new Point(S(12), y);
            int x = rbar.ClientSize.Width - S(12);
            // 창이 좁으면 긴 이름부터 차례로 줄인다(← 목록 단추와 겹치지 않게)
            var steps = new[] { new object[] { bByl, "별표·서식", "별표" }, new object[] { bWeb, "원문 화면", "원문" }, new object[] { bPrev, "◀ 앞 조", "◀" }, new object[] { bNext, "뒤 조 ▶", "▶" }, new object[] { bRetry, "다시 받기", "↻" }, new object[] { bBack, "← 목록", "←" } };
            Action<QuickFind.Chip, string> setText = (c, t) => { c.Text = t; var m = c.Measure(); c.Width = m.Width + S(6); };
            foreach (var st in steps) setText((QuickFind.Chip)st[0], (string)st[1]);
            Func<int> need = () => { int n = S(12) + bBack.Width + gap + S(12); foreach (var c in new[] { bWeb, bCopy, bFind, bByl, bNext, bPrev, bRetry }) if (c.Visible) n += c.Width + gap; return n; };
            for (int k2 = 0; k2 < steps.Length && need() > rbar.ClientSize.Width; k2++) setText((QuickFind.Chip)steps[k2][0], (string)steps[k2][2]);
            foreach (var c in new[] { bWeb, bCopy, bFind, bByl, bNext, bPrev, bRetry })
            {
                if (!c.Visible) continue;
                x -= c.Width; c.Location = new Point(x, y); x -= gap;
            }
            if (reader.Visible) TaeTools.Dock.Trace("lawbar " + (x + gap < bBack.Right ? "overlap" : "ok") + " w=" + rbar.ClientSize.Width);
        }

        void OpenWebNow()
        {
            if (curUrl == null) return;
            TaeTools.Dock.Trace("lawweb " + curUrl);
            if (OpenHook != null) { OpenHook(curUrl); Say("열었습니다"); } else host.OpenWeb(curUrl, false);
        }

        bool ReaderKey(Keys k, bool shift)
        {
            switch (k)
            {
                case Keys.PageUp: Go(-1); return true;
                case Keys.PageDown: Go(1); return true;
                case Keys.Down: SendMessage(rtb.Handle, 0x115, (IntPtr)1, IntPtr.Zero); return true;   // 한 줄 내리기
                case Keys.Up: SendMessage(rtb.Handle, 0x115, IntPtr.Zero, IntPtr.Zero); return true;
                case Keys.Enter: if (shift && curUrl != null) OpenWebNow(); return true;
                case Keys.B: if (ModifierKeys == Keys.Control) { ShowBylMenu(); return true; } return false;
                case Keys.Back: if (rtb.Focused) { ShowList(true); return true; } return false;
            }
            return false;
        }

        void ShowList(bool focusBox)
        {
            reqId++;
            CloseFind(false);
            reader.Visible = false; list.Visible = true;
            foot.Invalidate();
            if (focusBox) { box.Focus(); box.SelectAll(); }
            TaeTools.Dock.Trace("lawlist");
        }

        void ShowReader(string url, string cat, string name, string jo, string seq, string efYd, string fallback)
        {
            curUrl = url; curName = name; curJo = jo; cur = null; curIdx = -1;
            curCat = cat; curSeq = seq; curEf = efYd; curFb = fallback;
            if (cat == "rule") curUrl = RuleBook.RuleUrl(name, null);
            list.Visible = false; reader.Visible = true; reader.BringToFront();
            foot.Invalidate();
            var wa = Screen.FromControl(this).WorkingArea;
            if (Height < S(720) && wa.Height > S(760)) { Height = S(720); if (Bottom > wa.Bottom) Top = Math.Max(wa.Top, wa.Bottom - Height); }
            Fetch(false);
        }

        void Fetch(bool fresh)
        {
            int id = ++reqId;
            string name = curName, cat = curCat, seq = curSeq, ef = curEf, fb = curFb;
            bByl.Visible = false;
            bPrev.Enabled = bNext.Enabled = false; bRetry.Visible = false; LayoutBar();
            Render(new[] { new Run(name, fReadT, Theme.Text), new Run("\n\n국가법령정보센터에서 조문을 받아 오는 중…", fRead, Theme.Dim) });
            System.Threading.ThreadPool.QueueUserWorkItem(_ =>
            {
                string err; LawDoc d = null;
                try { d = LawText.Load(cat, name, seq, ef, fb, fresh, out err); } catch (Exception ex) { err = ex.Message; }
                try { BeginInvoke(new Action(() => { if (id == reqId && reader.Visible) Got(d, err); })); } catch { }
            });
        }

        void Got(LawDoc d, string err)
        {
            if (d == null)
            {
                TaeTools.Dock.Trace("lawread fail " + (err ?? "?").Replace('\n', ' '));
                bool nf = err == "notfound", fo = err == "fileonly";
                if (nf) curUrl = curCat == "rule" ? RuleBook.SearchUrl(curName) : curCat == "ordin" ? OrdinBook.SearchUrl(curName) : LawBook.NameSearchUrl(curName);
                bRetry.Visible = !nf && !fo; LayoutBar();
                if (fo)
                {
                    Render(new[] { new Run(curName, fReadT, Theme.Text),
                        new Run("\n\n이 행정규칙은 본문이 한글 · PDF 파일로만 올라와 있어 이 창에 글로 보여 드릴 수 없습니다.\n[원문 화면](또는 Shift + Enter)을 누르시면 국가법령정보센터 화면에서 바로 보입니다.", fRead, Theme.Muted) });
                    return;
                }
                Render(new[] {
                    new Run(curName + (curJo != null ? " " + curJo : ""), fReadT, Theme.Text),
                    new Run(nf ? "\n\n국가법령정보센터에 이 이름의 " + (curCat == "rule" ? "행정규칙(고시 · 훈령 · 예규)이" : curCat == "ordin" ? "자치법규(조례 · 규칙)가" : "법령이") + " 없습니다.\n이름을 다시 확인하시거나 [원문 화면]을 눌러 이름 찾기 화면을 여세요."
                               : "\n\n조문을 받아 오지 못했습니다 — 인터넷 연결을 확인하시고 [다시 받기]를 눌러 주세요.\n[원문 화면]을 누르면 국가법령정보센터 화면으로 엽니다.", fRead, Theme.Muted) });
                return;
            }
            cur = d;
            int no, sub; curIdx = -1;
            string miss = null;
            if (LawText.ParseJo(curJo, out no, out sub))
            {
                curIdx = d.Find(no, sub);
                if (curIdx < 0) miss = curJo + "는 이 법령에 없습니다 — 전체 조문을 보여 드립니다.";
            }
            TaeTools.Dock.Trace("lawread ok n=" + d.Arts.Count + " idx=" + curIdx + (curIdx >= 0 ? " " + d.Arts[curIdx].Jo : "") + (d.Stale ? " stale" : "") + " byl=" + d.Byl.Count);
            bByl.Visible = d.Byl.Count > 0; LayoutBar();
            StartFamily(d);
            ShowDoc(miss);
        }

        void Go(int dir)
        {
            if (cur == null || cur.Arts.Count == 0) return;
            int i = curIdx < 0 ? (dir > 0 ? 0 : cur.Arts.Count - 1) : curIdx + dir;
            if (i < 0 || i >= cur.Arts.Count) { Say(dir < 0 ? "첫 조문입니다" : "마지막 조문입니다"); return; }
            SetArt(i);
            TaeTools.Dock.Trace("lawmove " + curJo);
            ShowDoc(null);
        }

        void SetArt(int i)
        {
            curIdx = i; curJo = cur.Arts[i].Jo;
            string nmx = cur.Name.Length > 0 ? cur.Name : curName;
            curUrl = curCat == "rule" ? RuleBook.RuleUrl(nmx, null) : curCat == "ordin" ? OrdinBook.OrdinUrl(nmx, curJo) : LawBook.LawUrl(nmx, curJo);
        }

        void ShowDoc(string miss) { ShowDoc(miss, false); }

        void ShowDoc(string miss, bool keepScroll)
        {
            lastMiss = miss;
            var d = cur; var runs = new List<Run>();
            runs.Add(new Run(d.Name.Length > 0 ? d.Name : curName, fReadT, Theme.Text));
            string info = d.Info + (d.Stale ? (d.Info.Length > 0 ? "  ·  " : "") + "인터넷 연결이 안 돼 " + d.Got.ToString("yyyy-MM-dd") + " 에 받은 저장본입니다" : "");
            if (info.Length > 0) runs.Add(new Run("\n" + info, fReadS, d.Stale ? Theme.Orange : Theme.Dim));
            if (miss != null) runs.Add(new Run("\n" + miss, fReadS, Theme.Orange));
            if (fq.Length > 0 && occDoc != d) Recount();
            int mf = runs.Count, mt = -1, co = -1;
            if (curIdx >= 0)
            {
                Art(runs, d.Arts[curIdx], true);
                if (fq.Length > 0)
                {
                    if (occPos < 0 || occPos >= occ.Count || occ[occPos][0] != curIdx) occPos = occ.FindIndex(o => o[0] == curIdx);
                    if (occPos >= 0) co = occ[occPos][1];
                }
                mt = runs.Count;
                Related(runs, d.Arts[curIdx]);
            }
            else
            {
                occPos = -1;
                string ch = null;
                foreach (var a in d.Arts)
                {
                    if (a.Chapter.Length > 0 && a.Chapter != ch) { ch = a.Chapter; runs.Add(new Run("\n\n" + ch, fReadB, Theme.Cyan)); }
                    Art(runs, a, false);
                }
                mt = runs.Count;
            }
            bPrev.Enabled = curIdx != 0; bNext.Enabled = curIdx < 0 ? d.Arts.Count > 0 : curIdx < d.Arts.Count - 1;
            bPrev.Invalidate(); bNext.Invalidate();
            Render(runs.ToArray(), keepScroll, mf, mt, co);
            if (fbar.Visible) fbar.Invalidate();
        }

        // ───────── 시행령 · 시행규칙 함께 보기 ─────────
        void StartFamily(LawDoc d)
        {
            if (curCat != "law") { fam = null; famBase = null; famWait = false; return; }
            string nm = d.Name.Length > 0 ? d.Name : curName;
            string b = LawRel.BaseName(nm);
            int lv = LawRel.Level(nm);
            if (famBase == b && fam != null && !famWait) { fam[lv] = d; return; }
            famBase = b; fam = new LawDoc[3]; fam[lv] = d; famWait = true;
            int id = ++famId;
            var names = LawRel.Family(nm);
            System.Threading.ThreadPool.QueueUserWorkItem(_ =>
            {
                var got = new LawDoc[3];
                for (int i = 0; i < 3; i++)
                {
                    if (i == lv) continue;
                    try { string e2; got[i] = LawText.Load("law", names[i], null, null, null, false, out e2); } catch { got[i] = null; }
                }
                try
                {
                    BeginInvoke(new Action(() =>
                    {
                        if (id != famId || fam == null) return;
                        for (int i = 0; i < 3; i++) if (i != lv) fam[i] = got[i];
                        famWait = false;
                        TaeTools.Dock.Trace("lawfam " + string.Join(" ", Enumerable.Range(0, 3).Select(i => LawRel.LevelName[i] + "=" + (fam[i] == null ? "-" : fam[i].Arts.Count.ToString())).ToArray()));
                        if (reader.Visible && cur != null && curIdx >= 0) ShowDoc(lastMiss, true);
                    }));
                }
                catch { }
            });
        }

        void Related(List<Run> runs, LawArticle a)
        {
            if (curCat != "law" || fam == null) return;
            int lv = LawRel.Level(cur.Name.Length > 0 ? cur.Name : curName);
            if (famWait) { runs.Add(new Run("\n\n시행령 · 시행규칙에서 이 조와 이어진 조문을 찾는 중…", fReadS, Theme.Dim)); return; }
            var docs = (LawDoc[])fam.Clone(); docs[lv] = cur;
            bool others = Enumerable.Range(0, 3).Any(i => i != lv && docs[i] != null);
            if (!others) { TaeTools.Dock.Trace("lawrel none " + a.Jo); return; }   // 시행령 · 규칙이 없는 법령
            var hits = LawRel.Find(docs, lv, a);
            TaeTools.Dock.Trace("lawrel n=" + hits.Count + " " + a.Jo + (hits.Count > 0 ? " | " + string.Join(" | ", hits.Select(h => LawRel.LevelName[h.Level] + " " + h.Art.Jo).ToArray()) : ""));
            string head = lv == 0 ? "이 조를 따르는 시행령 · 시행규칙" : "이 조와 이어진 법 · 시행령 · 시행규칙";
            runs.Add(new Run("\n\n\n━━  " + head + "  ━━", fReadS, Theme.Cyan));
            if (hits.Count == 0)
            {
                runs.Add(new Run("\n조문 글에 이 조(「" + (lv == 0 ? "법" : lv == 1 ? "영" : "법 · 영") + " " + a.Jo + "」)를 적은 조문이 없습니다. 3단 비교는 [원문 화면]에서 보실 수 있습니다.", fReadS, Theme.Dim));
                return;
            }
            foreach (var h in hits)
            {
                runs.Add(new Run("\n\n[" + LawRel.LevelName[h.Level] + "]  ", fReadB, Theme.Cyan));
                runs.Add(new Run(h.Art.Title, fReadB, Theme.Orange));
                if (h.Art.Body.Length > 0)
                {
                    var sb = new StringBuilder();
                    foreach (var l in h.Art.Body.Split('\n'))
                    {
                        bool para = l.Length > 0 && l[0] >= '\u2460' && l[0] <= '\u2473';
                        sb.Append(para && sb.Length > 0 ? "\n\n" : "\n").Append(l);
                    }
                    runs.Add(new Run(sb.ToString(), fRead, Theme.Text));
                }
            }
            runs.Add(new Run("\n\n※ 조문 글에 적힌 「법 제○조」 · 「영 제○조」를 따라 찾은 것입니다. 빠진 것이 있으면 [원문 화면]의 3단 비교를 보세요.", fReadS, Theme.Dim));
        }

        // ───────── 별표 · 서식 ─────────
        void ShowBylMenu()
        {
            if (cur == null || cur.Byl.Count == 0) { Say("이 법령에는 별표 · 서식 파일이 없습니다"); return; }
            bylMenu.Items.Clear();
            var refs = curIdx >= 0 ? LawRel.BylRefs(cur.Arts[curIdx]) : new List<int>();
            var first = cur.Byl.Where(b => !b.IsForm && refs.Contains(b.No)).ToList();
            Func<LawAttach, bool, ToolStripMenuItem> item = (b, hwp) =>
            {
                string t = b.Title.Length > 70 ? b.Title.Substring(0, 68) + "…" : b.Title;
                var mi = new ToolStripMenuItem(t + ((hwp ? b.Hwp : b.Pdf) == null ? (hwp ? "  (PDF)" : "  (한글)") : ""));
                mi.Click += (s, e) => OpenByl(b, hwp);
                return mi;
            };
            if (first.Count > 0)
            {
                bylMenu.Items.Add(new ToolStripMenuItem("이 조에 나오는 별표") { Enabled = false });
                foreach (var b in first) bylMenu.Items.Add(item(b, false));
                bylMenu.Items.Add(new ToolStripSeparator());
                bylMenu.Items.Add(new ToolStripMenuItem("전체 별표 · 서식") { Enabled = false });
            }
            foreach (var b in cur.Byl.Take(60)) bylMenu.Items.Add(item(b, false));
            var hw = new ToolStripMenuItem("한글(HWP) 파일로 받기");
            foreach (var b in cur.Byl.Take(60).Where(x => x.Hwp != null)) hw.DropDownItems.Add(item(b, true));
            if (hw.DropDownItems.Count > 0) { bylMenu.Items.Add(new ToolStripSeparator()); bylMenu.Items.Add(hw); }
            Theme.DarkMenu(bylMenu);
            TaeTools.Dock.Trace("lawbyl menu n=" + cur.Byl.Count + " first=" + first.Count);
            bylMenu.Show(bByl.Visible ? (Control)bByl : rtb, new Point(0, bByl.Visible ? bByl.Height : 0));
        }

        void OpenByl(LawAttach b, bool hwp)
        {
            var d = cur;
            Say("받는 중… " + b.Title);
            System.Threading.ThreadPool.QueueUserWorkItem(_ =>
            {
                string err = null, path = null;
                try { path = LawText.SaveAttach(d, b, hwp, out err); } catch (Exception ex) { err = ex.Message; }
                try
                {
                    BeginInvoke(new Action(() =>
                    {
                        if (path == null)
                        {
                            TaeTools.Dock.Trace("lawbyl fail " + (err ?? "?").Replace('\n', ' '));
                            Say("파일을 받지 못했습니다 — [원문 화면]에서 받아 주세요");
                            return;
                        }
                        long len = 0; try { len = new System.IO.FileInfo(path).Length; } catch { }
                        TaeTools.Dock.Trace("lawbyl got " + System.IO.Path.GetExtension(path).TrimStart('.') + " " + len + " " + b.Title);
                        Say("열었습니다: " + b.Title);
                        if (OpenHook != null) { OpenHook(path); return; }
                        try { System.Diagnostics.Process.Start(path); }
                        catch { Say("파일을 열 프로그램이 없습니다 — 받은 곳: " + path); }
                    }));
                }
                catch { }
            });
        }

        void Art(List<Run> runs, LawArticle a, bool one)
        {
            if (one && a.Chapter.Length > 0) runs.Add(new Run("\n\n" + a.Chapter, fReadS, Theme.Cyan));
            runs.Add(new Run((one && a.Chapter.Length > 0 ? "\n" : "\n\n") + a.Title, fReadB, Theme.Orange));
            if (a.Body.Length == 0) return;
            var sb = new StringBuilder();
            foreach (var l in a.Body.Split('\n'))
            {
                bool para = l.Length > 0 && l[0] >= '\u2460' && l[0] <= '\u2473';   // ①~⑳ 은 문단 사이를 조금 띄운다
                sb.Append(para && sb.Length > 0 ? "\n\n" : "\n").Append(l);
            }
            runs.Add(new Run(sb.ToString(), fRead, Theme.Text));
        }

        struct Run { public string T; public Font F; public Color C; public Run(string t, Font f, Color c) { T = t; F = f; C = c; } }

        void Render(Run[] runs) { Render(runs, false, -1, -1, -1); }

        static readonly Color HiYellow = Color.FromArgb(255, 214, 92), HiOrange = Color.FromArgb(255, 150, 64), HiInk = Color.FromArgb(24, 26, 32);

        /// <summary>글을 그린다. 낱말 찾기 중이면 찾은 곳을 노랗게, 지금 곳(본 조문 runs[mainFrom..mainTo) 의 curOcc 번째)을 주황으로 칠한다.</summary>
        void Render(Run[] runs, bool keepScroll, int mainFrom, int mainTo, int curOcc)
        {
            int keep = 0;
            if (keepScroll) { try { keep = rtb.GetCharIndexFromPosition(new Point(2, 2)); } catch { keep = 0; } }
            // 글자 모양을 RTF 로 한 번에 넣는다(고르고 바꾸는 방식은 윈도우에서 색 · 굵기가 빠지는 일이 있었음 — 2026-12-18 CI 화면)
            var colors = new List<Color>();
            Func<Color, int> ci = c => { int i = colors.IndexOf(c); if (i < 0) { colors.Add(c); i = colors.Count - 1; } return i + 1; };
            var sb = new StringBuilder();
            int pos = 0, occK = 0, firstHit = -1, curHit = -1, hits = 0;
            Action<string, Font, Color, int> emit = (t, f, c, hl) =>
            {
                if (t.Length == 0) return;
                sb.Append("\\plain\\f0\\cf").Append(ci(hl > 0 ? HiInk : c)).Append("\\fs").Append((int)Math.Round(f.SizeInPoints * 2)).Append(f.Bold ? "\\b" : "");
                if (hl > 0) sb.Append("\\highlight").Append(ci(hl == 2 ? HiOrange : HiYellow));
                sb.Append(' ');
                foreach (char ch in t)
                {
                    if (ch == '\n') sb.Append("\\par ");
                    else if (ch == '\\' || ch == '{' || ch == '}') sb.Append('\\').Append(ch);
                    else if (ch < 128) sb.Append(ch);
                    else sb.Append("\\u").Append((int)(short)ch).Append('?');
                }
                pos += t.Length;
            };
            for (int ri = 0; ri < runs.Length; ri++)
            {
                var r = runs[ri];
                var ms = fq.Length > 0 ? LawFind.Matches(r.T, fq) : null;
                if (ms == null || ms.Count == 0) { emit(r.T, r.F, r.C, 0); continue; }
                bool main = ri >= mainFrom && ri < mainTo;
                int at = 0;
                foreach (var m in ms)
                {
                    emit(r.T.Substring(at, m[0] - at), r.F, r.C, 0);
                    bool isCur = main && occK == curOcc;
                    if (main) occK++;
                    if (firstHit < 0 && (mainFrom < 0 || main)) firstHit = pos;
                    if (isCur) curHit = pos;
                    hits++;
                    emit(r.T.Substring(m[0], m[1]), r.F, r.C, isCur ? 2 : 1);
                    at = m[0] + m[1];
                }
                emit(r.T.Substring(at), r.F, r.C, 0);
            }
            var head = new StringBuilder("{\\rtf1\\ansi\\deff0{\\fonttbl{\\f0\\fnil\\fcharset129 Malgun Gothic;}}{\\colortbl ;");
            foreach (var c in colors) head.Append("\\red").Append(c.R).Append("\\green").Append(c.G).Append("\\blue").Append(c.B).Append(';');
            head.Append("}\\uc1\\pard\\sl276\\slmult1 ");
            rtb.SuspendLayout();
            try { rtb.Rtf = head.ToString() + sb.ToString() + "}"; }
            catch { rtb.Clear(); foreach (var r in runs) rtb.AppendText(r.T); }
            int go = fscroll ? (curHit >= 0 ? curHit : firstHit) : -1;
            fscroll = false;
            if (fq.Length > 0)
            {
                string hl = "none";
                int at = curHit >= 0 ? curHit : firstHit;
                if (at >= 0 && at < rtb.TextLength)
                {
                    try { rtb.Select(at, 1); var bc = rtb.SelectionBackColor; hl = bc.R > 200 && bc.G > 120 && bc.B < 140 ? "ok" : "#" + bc.R.ToString("X2") + bc.G.ToString("X2") + bc.B.ToString("X2"); } catch { hl = "err"; }
                }
                TaeTools.Dock.Trace("lawfind show n=" + hits + " cur=" + (curHit >= 0 ? (curOcc + 1).ToString() : "-") + " hl=" + hl);
            }
            rtb.SelectionStart = 0; rtb.SelectionLength = 0;
            rtb.ScrollToCaret();
            if (go >= 0 && go < rtb.TextLength)
            {
                // 찾은 곳이 창 위쪽(세 줄 아래)에 오게
                rtb.SelectionStart = rtb.TextLength; rtb.ScrollToCaret();
                rtb.SelectionStart = go; rtb.ScrollToCaret();
                for (int i = 0; i < 3; i++) SendMessage(rtb.Handle, 0x115, IntPtr.Zero, IntPtr.Zero);
                rtb.SelectionStart = 0; rtb.SelectionLength = 0;
            }
            else if (keep > 0 && keep < rtb.TextLength)
            {
                // 받는 중 글이 바뀌어도 보던 자리 그대로(첫 줄이 같은 곳에 오게)
                rtb.SelectionStart = rtb.TextLength; rtb.ScrollToCaret();
                rtb.SelectionStart = keep; rtb.ScrollToCaret(); rtb.SelectionStart = 0; rtb.SelectionLength = 0;
            }
            rtb.ResumeLayout();
        }

        void CopyNow()
        {
            string t;
            if (rtb.SelectionLength > 0) t = rtb.SelectedText;
            else if (cur != null && curIdx >= 0) t = LawText.CopyText(cur, cur.Arts[curIdx]);
            else t = rtb.Text;
            if (string.IsNullOrEmpty(t)) return;
            try { Clipboard.SetText(t.Replace("\n", "\r\n")); Say(rtb.SelectionLength > 0 ? "고른 글을 복사했습니다" : curIdx >= 0 ? "조문을 복사했습니다 — 문서에 붙여 넣으세요" : "법령 전체를 복사했습니다"); TaeTools.Dock.Trace("lawcopy " + t.Length); }
            catch { Say("복사하지 못했습니다 — 다시 눌러 주세요"); }
        }

        public void ShowNear(Rectangle btn)
        {
            if (!Visible)
            {
                var wa = Screen.FromRectangle(btn).WorkingArea;
                int x = btn.Left + btn.Width / 2 > wa.Left + wa.Width / 2 ? btn.Left - Width - S(8) : btn.Right + S(8);
                int y = btn.Top + btn.Height / 2 - S(40);
                Location = new Point(Math.Max(wa.Left, Math.Min(wa.Right - Width, x)), Math.Max(wa.Top, Math.Min(wa.Bottom - Height, y)));
                Theme.ShowAnimated(this, S(10));
            }
            if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
            Activate();
            Native.SetForegroundWindow(Handle);
            box.Focus();
            box.SelectAll();
        }

        public void SetQuery(string q) { box.Text = q; debounce.Stop(); Refill(); }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { if (reader.Visible && fbar.Visible) CloseFind(); else if (reader.Visible) ShowList(true); else Hide(); return true; }
            if (keyData == (Keys.Control | Keys.F)) { if (reader.Visible) OpenFind(); else { box.Focus(); box.SelectAll(); } return true; }
            if ((keyData == Keys.F3 || keyData == (Keys.Shift | Keys.F3)) && reader.Visible) { if (!fbar.Visible) OpenFind(); else FindStep(keyData == Keys.F3 ? 1 : -1); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); return; }
            base.OnFormClosing(e);
        }
    }
}
