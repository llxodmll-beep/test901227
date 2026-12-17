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
        public string Kind;      // head · law · name · body · guess
        public string Title, Sub, Url;
        public bool Selectable { get { return Kind != "head"; } }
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
        public static List<LawRow> Rows(string text, IList<string[]> favs, IList<string[]> recents)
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
                return rows;
            }
            string law, jo;
            Parse(q, out law, out jo);
            var hits = Match(law);
            foreach (var l in hits.Take(8))
                rows.Add(new LawRow { Kind = "law", Title = l.Name + (jo != null ? "  " + jo : ""), Url = LawUrl(l.Name, jo), Sub = Short(l) });
            // 목록에 없는 법령 이름 + 조문: 국가법령정보센터가 약칭도 알아보므로 친 이름 그대로 연다
            if (hits.Count == 0 && jo != null && Norm(law).Length >= 2)
                rows.Add(new LawRow { Kind = "guess", Title = "「" + law + "」 " + jo + " 열기", Url = LawUrl(law.Replace(" ", ""), jo), Sub = "목록에 없는 이름 — 국가법령정보센터에서 그 이름으로 엽니다" });
            string word = jo != null && law.Length > 0 ? law : q;
            rows.Add(new LawRow { Kind = "name", Title = "법령 이름에서 찾기:  " + word, Url = NameSearchUrl(word), Sub = "국가법령정보센터 · 현행 법령 이름 검색" });
            rows.Add(new LawRow { Kind = "body", Title = "조문 내용에서 찾기:  " + q, Url = BodySearchUrl(q), Sub = "예) 외부강의 · 비행승인 · 교육훈련 — 그 낱말이 든 조문" });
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

        int S(float v) { return (int)Math.Round(v * k); }

        public LawForm(Host host)
        {
            this.host = host;
            using (var g = Graphics.FromHwnd(IntPtr.Zero)) k = g.DpiX / 96f;
            Text = "TAE LAW · 법령 찾기";
            Font = new Font("Malgun Gothic", 10f);
            fTitle = new Font("Malgun Gothic", 10.5f);
            fSub = new Font("Malgun Gothic", 8.5f);
            fHead = new Font("Malgun Gothic", 8.5f, FontStyle.Bold);
            fBrand = new Font("Malgun Gothic", 12f, FontStyle.Bold);
            fNote = new Font("Malgun Gothic", 8.5f);
            fStar = new Font("Segoe UI Symbol", 13f);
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
                TextRenderer.DrawText(g, "국가법령정보센터 현행 법령", fNote, new Point(S(16) + w + S(4), S(16)), Theme.Dim);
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
                string t = note != null && DateTime.Now < noteUntil ? note : "예) 소방시설법 12조 · 청탁금지법 10조 · 외부강의      Enter 열기 · ☆ 즐겨찾기";
                TextRenderer.DrawText(e.Graphics, t, fNote, new Rectangle(S(12), 0, foot.Width - S(16), foot.Height), note != null && DateTime.Now < noteUntil ? Theme.Cyan : Theme.Dim, TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.Left);
            };

            list.Dock = DockStyle.Fill;
            list.BorderStyle = BorderStyle.None;
            list.BackColor = Theme.Bg; list.ForeColor = Theme.Text;
            list.DrawMode = DrawMode.OwnerDrawVariable;
            list.IntegralHeight = false;
            list.MeasureItem += (s, e) => { e.ItemHeight = e.Index >= 0 && e.Index < rows.Count && rows[e.Index].Kind == "head" ? S(30) : S(54); };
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

            Controls.Add(list); Controls.Add(foot); Controls.Add(head);

            // 찾는 칸: 글자만 읽는다(칸의 글 · 커서를 건드리지 않음 — 한글 조합이 깨지지 않게)
            box.TextChanged += (s, e) => { debounce.Stop(); debounce.Start(); };
            debounce.Tick += (s, e) => { debounce.Stop(); Refill(); };
            box.KeyDown += (s, e) =>
            {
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
                menu.Items.Add("열기", null, (a, b) => OpenRow(i, false));
                menu.Items.Add("보통 인터넷 창으로 열기", null, (a, b) => OpenRow(i, true));
                if (r.Kind == "law" || r.Kind == "guess")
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

        public void Refill()
        {
            rows = LawBook.Rows(box.Text, store.Favs, store.Recents);
            list.BeginUpdate();
            list.Items.Clear();
            foreach (var r in rows) list.Items.Add(r.Title);
            int f = FirstSel();
            if (f >= 0) list.SelectedIndex = f;
            if (f >= 0) list.TopIndex = 0;
            list.EndUpdate();
        }

        Rectangle StarRect(Rectangle b) { return new Rectangle(b.Right - S(46), b.Top + (b.Height - S(30)) / 2, S(34), S(30)); }

        void DrawRow(object sender, DrawItemEventArgs e)
        {
            if (e.Index < 0 || e.Index >= rows.Count) return;
            var g = e.Graphics; var r = rows[e.Index]; var b = e.Bounds;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var bg = new SolidBrush(Theme.Bg)) g.FillRectangle(bg, b);
            if (r.Kind == "head")
            {
                TextRenderer.DrawText(g, r.Title, fHead, new Rectangle(b.X + S(18), b.Y + S(8), b.Width - S(24), b.Height - S(8)), Theme.Cyan, TextFormatFlags.Left | TextFormatFlags.VerticalCenter);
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
            using (var mb = new SolidBrush(r.Kind == "law" ? Theme.Orange : r.Kind == "guess" ? Theme.Muted : Theme.Cyan)) g.FillRectangle(mb, mark);
            int x = (int)card.X + S(24);
            bool star = r.Kind == "law" || r.Kind == "guess";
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

        void OnListMouse(object sender, MouseEventArgs e)
        {
            int i = list.IndexFromPoint(e.Location);
            if (i < 0 || i >= rows.Count || !rows[i].Selectable) return;
            if (e.Button == MouseButtons.Right) { list.SelectedIndex = i; return; }
            if (e.Button != MouseButtons.Left) return;
            var r = rows[i];
            if ((r.Kind == "law" || r.Kind == "guess") && StarRect(list.GetItemRectangle(i)).Contains(e.Location))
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
            if (r.Kind == "law" || r.Kind == "guess") store.Saw(r.Title, r.Url);
            TaeTools.Dock.Trace("lawopen " + r.Kind + " " + r.Url);
            if (OpenHook != null) { OpenHook(r.Url); Say("열었습니다: " + r.Title); return; }
            Hide();
            host.OpenWeb(r.Url, plain);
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
            if (keyData == Keys.Escape) { Hide(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); return; }
            base.OnFormClosing(e);
        }
    }
}
