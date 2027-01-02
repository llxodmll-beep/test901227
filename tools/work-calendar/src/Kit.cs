// 업무 꾸러미(3.26): 기준일(교육 시작 · 회의 · 훈련 날)을 고르면 준비 일정을 근무일로 거꾸로 세어 한꺼번에 넣는다.
// 참고: Asana · monday.com 의 「상대 기한이 있는 프로젝트 템플릿」. 꾸러미 내용은 이 PC 설정 파일에 글로 저장(고칠 수 있음).
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using System.Windows.Forms;

namespace TaePlan
{
    static class Kits
    {
        public class Step { public int N; public bool Work; public string Title; public int Cat; public string Raw; }
        public class Kit { public string Name; public List<Step> Steps = new List<Step>(); }
        public class Item { public DateTime Day; public Step Step; public string Note; }

        /// <summary>처음 주는 꾸러미(예시 — 기관 일정에 맞게 고쳐 쓰도록)</summary>
        public const string Default =
            "## 교육과정 운영\n" +
            "-20근무일 | 교육 운영계획(안) 결재 | 보고·마감\n" +
            "-15근무일 | 교육 안내 공문 발송 | 보고·마감\n" +
            "-7근무일 | 교육생 명단 확정 | 보고·마감\n" +
            "-3근무일 | 교관 · 장비 · 교육장 점검 | 교육\n" +
            "0 | 교육 시작 | 교육\n" +
            "+5근무일 | 교육 결과보고 | 보고·마감\n" +
            "## 회의 개최\n" +
            "-7근무일 | 회의 계획 결재 | 보고·마감\n" +
            "-5근무일 | 참석 요청 공문 발송 | 보고·마감\n" +
            "-1근무일 | 회의 자료 · 회의실 확인 | 회의\n" +
            "0 | 회의 | 회의\n" +
            "+3근무일 | 회의 결과보고 | 보고·마감\n" +
            "## 훈련 · 평가\n" +
            "-15근무일 | 훈련 계획(안) 결재 | 보고·마감\n" +
            "-10근무일 | 협조 공문 발송 | 보고·마감\n" +
            "-3근무일 | 사전 점검 · 안전 점검 | 교육\n" +
            "0 | 훈련 실시 | 교육\n" +
            "+5근무일 | 훈련 결과보고 | 보고·마감\n";

        static readonly Regex StepRe = new Regex(@"^\s*(?:D\s*)?([+-]?\s*\d{1,3})\s*(근무일|영업일|일|주)?\s*(?:[뒤후전])?\s*\|\s*([^|]+?)\s*(?:\|\s*(.+?)\s*)?$");

        /// <summary>글 → 꾸러미들. 못 읽은 줄은 bad 에(줄 번호 · 글)</summary>
        public static List<Kit> Parse(string text, List<string> bad)
        {
            var list = new List<Kit>(); Kit cur = null; int ln = 0;
            foreach (var raw in (text ?? "").Replace("\r", "").Split('\n'))
            {
                ln++;
                var s = raw.Trim();
                if (s == "" || s.StartsWith("//")) continue;
                if (s.StartsWith("#")) { cur = new Kit { Name = s.TrimStart('#').Trim() }; if (cur.Name == "") cur.Name = "꾸러미 " + (list.Count + 1); list.Add(cur); continue; }
                var m = StepRe.Match(s);
                if (!m.Success || cur == null) { if (bad != null) bad.Add(ln + "번째 줄: " + s); continue; }
                int n = int.Parse(m.Groups[1].Value.Replace(" ", ""));
                string u = m.Groups[2].Value;
                if (u == "주") n *= 7;
                int c = Array.IndexOf(Cat.Names, m.Groups[4].Value.Replace(" ", "").Replace("·", "·"));
                if (c < 0) c = Array.FindIndex(Cat.Names, x => x.Replace("·", "") == m.Groups[4].Value.Replace(" ", "").Replace("·", ""));
                var title = m.Groups[3].Value.Trim();
                cur.Steps.Add(new Step { N = n, Work = u == "근무일" || u == "영업일", Title = title, Cat = c >= 0 ? c : Cat.Guess(title), Raw = s });
            }
            list.RemoveAll(k => k.Steps.Count == 0);
            return list;
        }

        /// <summary>기준일로 날짜를 셈. 달력 일수로 센 날이 쉬는 날이면 앞(기준일 전) · 뒤(기준일 뒤) 근무일로 옮긴다</summary>
        public static List<Item> Plan(Kit k, DateTime baseDay)
        {
            var r = new List<Item>();
            foreach (var st in k.Steps)
            {
                DateTime d; string note = null;
                if (st.N == 0) d = baseDay.Date;
                else if (st.Work) d = Holidays.AddWork(baseDay, st.N, null);
                else
                {
                    d = baseDay.Date.AddDays(st.N);
                    if (Holidays.IsOff(d))
                    {
                        var o = d; int g = 0;
                        while (Holidays.IsOff(d) && g++ < 30) d = d.AddDays(st.N < 0 ? -1 : 1);
                        note = (st.N < 0 ? "쉬는 날이라 앞당김" : "쉬는 날이라 미룸") + "(" + o.ToString("M/d") + ")";
                    }
                }
                r.Add(new Item { Day = d, Step = st, Note = note });
            }
            return r.OrderBy(x => x.Day).ThenBy(x => x.Step.N).ToList();
        }

        public static string Label(Step s)
        {
            if (s.N == 0) return "기준일";
            return "D" + (s.N < 0 ? "-" : "+") + Math.Abs(s.N) + (s.Work ? "근무일" : "일");
        }

        public static Ev ToEv(Item it, string prefix, string kitName, DateTime baseDay)
        {
            string t = (string.IsNullOrWhiteSpace(prefix) ? "" : prefix.Trim() + " ") + it.Step.Title;
            return new Ev
            {
                Title = t, Start = it.Day, End = it.Day.AddDays(1), AllDay = true, Color = Cat.GColor[it.Step.Cat],
                Desc = "업무 꾸러미: " + kitName + " · 기준일 " + baseDay.ToString("yyyy. M. d.") + " (" + Label(it.Step) + ")"
            };
        }
    }

    class KitWin : ToolWin
    {
        readonly App app;
        readonly ComboBox pick = new ComboBox();
        readonly DateTimePicker day = new DateTimePicker();
        readonly TextBox prefix = new TextBox(), editor = new TextBox();
        readonly CheckedListBox list = new CheckedListBox();
        readonly Label stat = new Label(), hint = new Label();
        readonly Button go, edit, reset;
        List<Kits.Kit> kits = new List<Kits.Kit>();
        List<Kits.Item> items = new List<Kits.Item>();
        readonly Action<List<Ev>, string> add;
        bool editing;

        public KitWin(App app, float scale, DateTime baseDay, Action<List<Ev>, string> addAll) : base("업무 꾸러미", scale, 600, 600)
        {
            this.app = app; add = addAll;
            int x = S(20), w = ClientSize.Width - S(40), lw = S(84);
            Action<string, int> label = (lt, ly) => Controls.Add(new Label { Text = lt, ForeColor = Theme.Muted, AutoSize = false, Location = new Point(x, ly + S(4)), Size = new Size(lw, S(22)) });
            Controls.Add(new Label { Text = "기준일을 고르면 준비 일정을 근무일로 거꾸로 세어 한꺼번에 넣습니다.", Font = fBold, ForeColor = Theme.Text, AutoSize = false, Location = new Point(x, S(14)), Size = new Size(w, S(24)) });
            int y = S(50);
            label("꾸러미", y);
            pick.DropDownStyle = ComboBoxStyle.DropDownList; pick.FlatStyle = FlatStyle.Flat; pick.BackColor = Theme.Surface; pick.ForeColor = Theme.Text;
            pick.Location = new Point(x + lw, y); pick.Width = S(250);
            Controls.Add(pick);
            edit = Btn("꾸러미 고치기", Theme.Surface, Theme.Text); edit.Size = new Size(S(124), S(30)); edit.Location = new Point(x + w - S(124), y - S(2));
            Controls.Add(edit);
            y += S(40);
            label("기준일", y);
            day.Format = DateTimePickerFormat.Custom; day.CustomFormat = "yyyy-MM-dd (ddd)"; day.Width = S(170);
            day.Location = new Point(x + lw, y); day.Value = baseDay.Date;
            Controls.Add(day);
            hint.ForeColor = Theme.Dim; hint.Font = fSmall; hint.AutoSize = false; hint.Location = new Point(x + lw + S(180), y + S(5)); hint.Size = new Size(w - lw - S(180), S(20));
            Controls.Add(hint);
            y += S(40);
            label("앞말", y);
            prefix.BackColor = Theme.Surface; prefix.ForeColor = Theme.Text; prefix.BorderStyle = BorderStyle.FixedSingle;
            prefix.Location = new Point(x + lw, y); prefix.Width = w - lw;
            Controls.Add(prefix);
            prefix.HandleCreated += (s, e) => Native.SendMessage(prefix.Handle, 0x1501, (IntPtr)1, "예) 드론 3기  →  「드론 3기 교육 안내 공문 발송」");
            y += S(42);
            int listH = ClientSize.Height - y - S(100);
            list.BackColor = Theme.Surface; list.ForeColor = Theme.Text; list.BorderStyle = BorderStyle.FixedSingle; list.CheckOnClick = true;
            list.Font = fBody; list.IntegralHeight = false;
            list.Location = new Point(x, y); list.Size = new Size(w, listH);
            Controls.Add(list);
            editor.Multiline = true; editor.ScrollBars = ScrollBars.Vertical; editor.AcceptsReturn = true; editor.WordWrap = false;
            editor.BackColor = Theme.Surface; editor.ForeColor = Theme.Text; editor.BorderStyle = BorderStyle.FixedSingle; editor.Font = fBody;
            editor.Location = list.Location; editor.Size = list.Size; editor.Visible = false;
            Controls.Add(editor);
            y += listH + S(8);
            stat.ForeColor = Theme.Dim; stat.Font = fSmall; stat.AutoSize = false; stat.Location = new Point(x, y); stat.Size = new Size(w, S(40));
            Controls.Add(stat);
            go = Btn("달력에 넣기", Theme.Cyan, Theme.Bg2); go.Size = new Size(S(150), S(38));
            var close = Btn("닫기", Theme.Surface, Theme.Text);
            reset = Btn("처음 꾸러미로", Theme.Surface, Theme.Text); reset.Size = new Size(S(130), S(38)); reset.Visible = false;
            int by = ClientSize.Height - S(52);
            go.Location = new Point(x + w - go.Width, by); close.Location = new Point(go.Left - S(8) - close.Width, by); reset.Location = new Point(x, by);
            Controls.Add(go); Controls.Add(close); Controls.Add(reset);
            close.Click += (s, e) => Close();
            AcceptButton = null;

            Load(app.Cfg.Get("kits", "").Replace("\u001e", "\n"));
            pick.SelectedIndexChanged += (s, e) => Recalc();
            day.ValueChanged += (s, e) => Recalc();
            prefix.TextChanged += (s, e) => Recalc();
            list.ItemCheck += (s, e) => { if (IsHandleCreated) BeginInvoke(new Action(Count)); };   // 창이 뜨기 전(처음 채울 때)은 Recalc 가 센다
            edit.Click += (s, e) => ToggleEdit();
            reset.Click += (s, e) => { editor.Text = Kits.Default.Replace("\n", "\r\n"); };
            go.Click += (s, e) => Insert();
            Shown += (s, e) =>
            {
                if (!DemoTrace.On) return;
                Func<Control, string> c = ct => { var p = ct.PointToScreen(new Point(ct.Width / 2, ct.Height / 2)); return p.X + "," + p.Y; };
                DemoTrace.T("kitgeo go=" + c(go) + " prefix=" + c(prefix) + " edit=" + c(edit));
            };
            Recalc();
        }

        new void Load(string text)
        {
            var bad = new List<string>();
            kits = Kits.Parse(string.IsNullOrWhiteSpace(text) ? Kits.Default : text, bad);
            if (kits.Count == 0) kits = Kits.Parse(Kits.Default, null);
            string keep = pick.SelectedItem as string;
            pick.Items.Clear();
            foreach (var k in kits) pick.Items.Add(k.Name);
            int i = keep == null ? 0 : Math.Max(0, pick.Items.IndexOf(keep));
            pick.SelectedIndex = i;
            if (bad.Count > 0) stat.Text = "읽지 못한 줄 " + bad.Count + "개: " + bad[0];
        }

        string Text0 { get { var t = app.Cfg.Get("kits", ""); return t == "" ? Kits.Default : t.Replace("\u001e", "\n"); } }

        void ToggleEdit()
        {
            if (!editing)
            {
                editor.Text = Text0.Replace("\n", "\r\n");
                editing = true; editor.Visible = true; list.Visible = false; reset.Visible = true; go.Enabled = false;
                edit.Text = "고친 것 저장";
                stat.Text = "한 줄에 하나: 날짜 | 할 일 | 분류.  예) -15근무일 | 안내 공문 발송 | 보고·마감\n「## 이름」 줄로 꾸러미를 나눕니다. 날짜는 -3근무일 · +5근무일 · -14일 · -2주 · 0(기준일).";
                editor.Focus();
                return;
            }
            var bad = new List<string>();
            var parsed = Kits.Parse(editor.Text, bad);
            if (parsed.Count == 0) { stat.Text = "꾸러미를 읽지 못했습니다. 「## 이름」 줄과 「-3근무일 | 할 일」 줄이 있어야 합니다."; return; }
            var t = editor.Text.Replace("\r", "").Trim() + "\n";
            app.Cfg.Set("kits", t == Kits.Default ? "" : t.Replace("\n", "\u001e"));
            DemoTrace.T("kit saved " + parsed.Count + " bad=" + bad.Count);
            editing = false; editor.Visible = false; list.Visible = true; reset.Visible = false; go.Enabled = true;
            edit.Text = "꾸러미 고치기";
            Load(t);
            Recalc();
            if (bad.Count > 0) stat.Text = "저장했습니다. 읽지 못한 줄 " + bad.Count + "개는 뺐습니다: " + bad[0];
        }

        void Recalc()
        {
            if (editing || pick.SelectedIndex < 0) return;
            var k = kits[pick.SelectedIndex];
            var bd = day.Value.Date;
            hint.Text = Holidays.IsOff(bd) ? "쉬는 날입니다(" + (Holidays.NameOf(bd) ?? "주말") + ")" : "";
            hint.ForeColor = Holidays.IsOff(bd) ? Theme.Orange : Theme.Dim;
            items = Kits.Plan(k, bd);
            list.BeginUpdate();
            list.Items.Clear();
            foreach (var it in items)
            {
                string t = it.Day.ToString("yyyy. M. d.") + " (" + Quick.WdName(it.Day) + ")   " + Kits.Label(it.Step).PadRight(8) + "  " +
                           (string.IsNullOrWhiteSpace(prefix.Text) ? "" : prefix.Text.Trim() + " ") + it.Step.Title + (it.Note != null ? "  · " + it.Note : "");
                list.Items.Add(t, it.Day >= DateTime.Today);
            }
            list.EndUpdate();
            Count();
            var geo = new StringBuilder("kitplan " + k.Name.Replace(" ", "_") + " " + bd.ToString("yyyy-MM-dd"));
            foreach (var it in items) geo.Append(" " + it.Day.ToString("yyyy-MM-dd"));
            DemoTrace.T(geo.ToString());
        }

        void Count()
        {
            int n = list.CheckedIndices.Count, past = items.Count(i => i.Day < DateTime.Today);
            go.Text = "달력에 넣기 (" + n + "건)"; go.Enabled = n > 0 && !editing;
            stat.Text = "넣을 것에 체크하세요. 지난 날짜" + (past > 0 ? " " + past + "건" : "") + "는 처음에 빼 두었습니다." +
                        "\n근무일은 주말 · 공휴일을 빼고 셉니다(기준일은 세지 않음). 기관 일정에 맞게 [꾸러미 고치기]로 바꿔 쓰세요.";
        }

        void Insert()
        {
            var k = kits[pick.SelectedIndex];
            var evs = new List<Ev>();
            for (int i = 0; i < items.Count; i++) if (list.GetItemChecked(i)) evs.Add(Kits.ToEv(items[i], prefix.Text, k.Name, day.Value.Date));
            if (evs.Count == 0) return;
            add(evs, k.Name);
            Close();
        }

        Button Btn(string t, Color bg, Color fg)
        {
            var b = new Button { Text = t, FlatStyle = FlatStyle.Flat, BackColor = bg, ForeColor = fg, Size = new Size(S(96), S(38)), Cursor = Cursors.Hand };
            b.FlatAppearance.BorderColor = Theme.Line;
            b.FlatAppearance.BorderSize = bg == Theme.Surface ? 1 : 0;
            b.Font = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            return b;
        }
    }
}
