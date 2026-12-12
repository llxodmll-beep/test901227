// 업무 길라잡이: 한 업무 고치기 창 · 처리 기록 창 · 날짜 고르기 창
using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Windows.Forms;
using Theme = QuickFind.Theme;

namespace TaeTools
{
    /// <summary>어두운 작은 대화 창의 바탕</summary>
    class DarkDialog : Form
    {
        protected readonly float k;
        protected readonly Font fBody, fBold, fSmall;
        public DarkDialog(string title, int w, int h, float scale)
        {
            k = scale;
            Text = title;
            Font = fBody = new Font("Malgun Gothic", 10f);
            fBold = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 9f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = MinimizeBox = false;
            ShowInTaskbar = false; StartPosition = FormStartPosition.CenterParent; KeyPreview = true;
            ClientSize = new Size(S(w), S(h));
        }
        public int S(float v) { return (int)Math.Round(v * k); }
        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }
        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape) { DialogResult = DialogResult.Cancel; return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }
        protected Label Lab(string t, int x, int y, int w, bool dim = false)
        {
            var l = new Label { Text = t, Font = dim ? fSmall : fBold, ForeColor = dim ? Theme.Dim : Theme.Muted, BackColor = Theme.Bg, Location = new Point(x, y), AutoSize = false, Size = new Size(w, S(dim ? 20 : 22)), UseMnemonic = false };
            Controls.Add(l); return l;
        }
        protected BoxEdit Edit(string text, int x, int y, int w, int h, bool multi, Control parent = null)
        {
            var b = new BoxEdit(k, multi) { Location = new Point(x, y), Size = new Size(w, h) };
            b.Box.Font = fBody; b.Box.Text = text ?? "";
            (parent ?? this).Controls.Add(b); return b;
        }
        protected TBtn Btn(string t, bool primary, int x, int y, EventHandler h, Control parent = null)
        {
            var b = new TBtn(t, primary) { Font = primary ? fBold : fBody };
            var sz = b.Measure(); b.Bounds = new Rectangle(x, y, sz.Width + S(14), sz.Height); b.Click += h;
            (parent ?? this).Controls.Add(b); return b;
        }
    }

    class GuideEdit : DarkDialog
    {
        readonly GItem it; readonly GuideStore st;
        readonly BoxEdit eTitle, eSummary, eTags, eSteps, eSource, eNotes, eBlkTitle, eBlkText, eDueLabel, eDueN, eDueTitle;
        readonly ComboBox cCat = new ComboBox(), cDueUnit = new ComboBox(), cDueDir = new ComboBox();
        readonly ListBox lBlocks = new ListBox(), lFiles = new ListBox();
        readonly List<GBlock> blocks; readonly List<GFile> files;
        readonly Panel page = new Panel();
        int curBlk = -1; bool loading;

        public GuideEdit(GItem item, GuideStore store, float scale, bool isNew) : base(isNew ? "새 업무" : "업무 고치기", 860, 680, scale)
        {
            it = item; st = store;
            blocks = it.Blocks.Select(b => new GBlock { Title = b.Title, Text = b.Text }).ToList();
            files = it.Files.Select(f => new GFile { Title = f.Title, Path = f.Path, Form = f.Form }).ToList();
            page.AutoScroll = true; page.BackColor = Theme.Bg;
            page.Bounds = new Rectangle(0, 0, ClientSize.Width, ClientSize.Height - S(64));
            Controls.Add(page);
            int x = S(22), w = ClientSize.Width - S(64), y = S(16), half = (w - S(16)) / 2;

            y = L("업무 이름", "예) 외부강의 신고 · 특별휴가(경조사) 신청 · 출장 정산", x, y, w);
            eTitle = Edit(it.Title, x, y, half + S(80), S(40), false, page);
            Combo(cCat, GuideStore.Cats.Concat(st.Items.Select(i => i.Cat)).Distinct().ToArray(), it.Cat, eTitle.Right + S(12), y + S(4), w - (eTitle.Right + S(12) - x));
            cCat.DropDownStyle = ComboBoxStyle.DropDown;
            y += S(52);
            y = L("한 줄 설명", "목록에 함께 보입니다 — 언제 · 왜 하는 일인지", x, y, w);
            eSummary = Edit(it.Summary, x, y, w, S(40), false, page); y += S(52);
            y = L("절차", "한 줄에 한 단계 — 체크하며 따라 합니다", x, y, w);
            eSteps = Edit(string.Join("\r\n", it.Steps.Select(s => s.Text)), x, y, w, S(150), true, page); y += S(162);

            y = L("복사해서 쓰기", "공문 본문 · 메일 · 단톡 문구 · 시스템 입력값 — {오늘} 은 오늘 날짜로 바뀝니다", x, y, w);
            int lw = S(220);
            lBlocks.Bounds = new Rectangle(x, y, lw, S(170)); StyleList(lBlocks);
            lBlocks.SelectedIndexChanged += (s, e) => PickBlock(lBlocks.SelectedIndex);
            page.Controls.Add(lBlocks);
            eBlkTitle = Edit("", x + lw + S(12), y, w - lw - S(12), S(38), false, page);
            eBlkTitle.Box.TextChanged += (s, e) => { if (!loading && curBlk >= 0) { blocks[curBlk].Title = eBlkTitle.Box.Text; loading = true; lBlocks.Items[curBlk] = Show(blocks[curBlk]); loading = false; } };
            eBlkText = Edit("", x + lw + S(12), y + S(44), w - lw - S(12), S(126), true, page);
            eBlkText.Box.TextChanged += (s, e) => { if (!loading && curBlk >= 0) blocks[curBlk].Text = eBlkText.Box.Text; };
            y += S(178);
            int qx = Btn("+ 문구 더하기", false, x, y, (s, e) => { blocks.Add(new GBlock { Title = "새 문구", Text = Clip() }); FillBlocks(); lBlocks.SelectedIndex = blocks.Count - 1; eBlkTitle.Box.Focus(); eBlkTitle.Box.SelectAll(); }, page).Right + S(8);
            qx = Btn("빼기", false, qx, y, (s, e) => { if (curBlk < 0) return; blocks.RemoveAt(curBlk); curBlk = -1; FillBlocks(); }, page).Right + S(8);
            qx = Btn("위로", false, qx, y, (s, e) => MoveBlock(-1), page).Right + S(8);
            Btn("아래로", false, qx, y, (s, e) => MoveBlock(1), page);
            y += S(46);

            y = L("서식 · 참고 파일", "서식 = [새로 만들기]로 복사본을 여는 양식 · 참고 = 매뉴얼 · 지침 · 예시 문서 · 링크", x, y, w);
            lFiles.Bounds = new Rectangle(x, y, w, S(110)); StyleList(lFiles);
            lFiles.AllowDrop = true;
            lFiles.DragEnter += (s, e) => { e.Effect = e.Data.GetDataPresent(DataFormats.FileDrop) ? DragDropEffects.Copy : DragDropEffects.None; };
            lFiles.DragDrop += (s, e) => { var a = e.Data.GetData(DataFormats.FileDrop) as string[]; if (a != null) AddFiles(a, Control.ModifierKeys != Keys.Shift); };
            page.Controls.Add(lFiles);
            y += S(118);
            int bx = x;
            bx = Btn("+ 서식 파일", false, bx, y, (s, e) => Browse(true), page).Right + S(8);
            bx = Btn("+ 참고 파일", false, bx, y, (s, e) => Browse(false), page).Right + S(8);
            bx = Btn("+ 링크(인터넷 주소)", false, bx, y, (s, e) => AddLink(), page).Right + S(8);
            bx = Btn("서식 ↔ 참고", false, bx, y, (s, e) => { int i = lFiles.SelectedIndex; if (i < 0) return; files[i].Form = !files[i].Form; FillFiles(); lFiles.SelectedIndex = i; }, page).Right + S(8);
            Btn("빼기", false, bx, y, (s, e) => { int i = lFiles.SelectedIndex; if (i < 0) return; files.RemoveAt(i); FillFiles(); }, page);
            y += S(46);

            y = L("기한 (있으면)", "예) 「외부강의 마친 날」부터 「10일」 안 — [기한 → 업무 달력] 이 날짜를 세어 줍니다", x, y, w);
            var d = it.Due ?? new GDue { Label = "", N = 0, Unit = "day", Title = "" };
            eDueLabel = Edit(d.Label, x, y, S(250), S(40), false, page);
            eDueLabel.Placeholder = "기준 날 (예: 외부강의 마친 날)";
            eDueN = Edit(d.N == 0 ? "" : Math.Abs(d.N).ToString(), x + S(262), y, S(70), S(40), false, page);
            Combo(cDueUnit, new[] { "일", "근무일" }, d.Unit == "work" ? "근무일" : "일", x + S(342), y + S(4), S(90));
            Combo(cDueDir, new[] { "안(뒤)", "전" }, d.N < 0 ? "전" : "안(뒤)", x + S(442), y + S(4), S(86));
            eDueTitle = Edit(d.Title, x + S(540), y, w - S(540), S(40), false, page);
            y += S(46);
            Lab2("왼쪽부터: 기준 날 · 숫자 · 단위 · 방향 · 달력에 넣을 제목(비우면 「업무 이름 기한」)", x, y, w); y += S(30);

            y = L("근거 · 기준일", "법령 조문 · 지침 이름과 확인한 날 — 바뀔 수 있는 규정은 꼭 적어 두세요", x, y, w);
            eSource = Edit(it.Source, x, y, w, S(90), true, page); y += S(102);
            y = L("내 메모", "담당자 · 내선 · 시스템 메뉴 경로 · 지난번에 헷갈린 점", x, y, w);
            eNotes = Edit(it.Notes, x, y, w, S(90), true, page); y += S(102);
            y = L("꼬리표", "찾기에 쓰일 낱말 — 띄어 쓰기로 여러 개 (예: 강의 사례금 청탁금지법)", x, y, w);
            eTags = Edit(it.Tags, x, y, w, S(40), false, page); y += S(56);
            page.Controls.Add(new Label { Location = new Point(0, y), Size = new Size(1, 1) });

            // 아래 단추 줄
            int by = ClientSize.Height - S(50);
            var bSave = Btn("저장", true, 0, by, (s, e) => Commit());
            bSave.Left = ClientSize.Width - S(22) - bSave.Width;
            var bCancel = Btn("취소", false, 0, by, (s, e) => { DialogResult = DialogResult.Cancel; });
            bCancel.Left = bSave.Left - S(8) - bCancel.Width;
            if (!isNew) Btn("이 업무 지우기", false, S(22), by, (s, e) =>
            {
                if (MessageBox.Show(this, "「" + it.Title + "」를 지울까요?\n절차 · 문구 · 처리 기록이 함께 지워집니다. (서식 파일은 저장 폴더에 남습니다)", "지우기", MessageBoxButtons.YesNo, MessageBoxIcon.Warning, MessageBoxDefaultButton.Button2) == DialogResult.Yes)
                    DialogResult = DialogResult.Abort;
            });
            AcceptButton = null;
            FillBlocks(); FillFiles();
            if (blocks.Count > 0) lBlocks.SelectedIndex = 0; else PickBlock(-1);
            Shown += (s, e) => { eTitle.Box.Focus(); if (isNew) eTitle.Box.SelectAll(); };
        }

        int L(string head, string sub, int x, int y, int w)
        {
            var a = new Label { Text = head, Font = fBold, ForeColor = Theme.Cyan, BackColor = Theme.Bg, Location = new Point(x, y), AutoSize = true, UseMnemonic = false };
            page.Controls.Add(a);
            int hw = TextRenderer.MeasureText(head, fBold).Width;
            if (!string.IsNullOrEmpty(sub)) page.Controls.Add(new Label { Text = sub, Font = fSmall, ForeColor = Theme.Dim, BackColor = Theme.Bg, Location = new Point(x + hw + S(8), y + S(2)), Size = new Size(w - hw - S(8), S(20)), AutoEllipsis = true, UseMnemonic = false });
            return y + S(26);
        }
        void Lab2(string t, int x, int y, int w) { page.Controls.Add(new Label { Text = t, Font = fSmall, ForeColor = Theme.Dim, BackColor = Theme.Bg, Location = new Point(x, y), Size = new Size(w, S(20)), UseMnemonic = false }); }

        void Combo(ComboBox c, string[] items, string sel, int x, int y, int w)
        {
            c.DropDownStyle = ComboBoxStyle.DropDownList; c.FlatStyle = FlatStyle.Flat;
            c.BackColor = Theme.Surface; c.ForeColor = Theme.Text; c.Font = fBody;
            c.Items.AddRange(items); c.Bounds = new Rectangle(x, y, w, S(32));
            c.Text = sel; if (c.SelectedIndex < 0 && c.DropDownStyle == ComboBoxStyle.DropDownList && c.Items.Count > 0) { int i = Array.IndexOf(items, sel); c.SelectedIndex = i >= 0 ? i : 0; }
            page.Controls.Add(c);
        }
        void StyleList(ListBox l) { l.BackColor = Theme.Surface; l.ForeColor = Theme.Text; l.BorderStyle = BorderStyle.None; l.Font = fBody; l.IntegralHeight = false; }

        static string Show(GBlock b) { return string.IsNullOrWhiteSpace(b.Title) ? "(제목 없음)" : b.Title; }
        static string Clip() { try { return Clipboard.ContainsText() ? Clipboard.GetText() : ""; } catch { return ""; } }

        void FillBlocks()
        {
            loading = true;
            lBlocks.Items.Clear(); foreach (var b in blocks) lBlocks.Items.Add(Show(b));
            loading = false;
            if (curBlk >= blocks.Count) curBlk = -1;
            if (curBlk < 0) PickBlock(-1);
        }
        void PickBlock(int i)
        {
            if (loading) return;
            curBlk = i;
            loading = true;
            eBlkTitle.Box.Text = i >= 0 ? blocks[i].Title : ""; eBlkText.Box.Text = i >= 0 ? (blocks[i].Text ?? "").Replace("\r\n", "\n").Replace("\n", "\r\n") : "";
            eBlkTitle.Enabled = eBlkText.Enabled = i >= 0;
            loading = false;
        }
        void MoveBlock(int d)
        {
            int i = curBlk, j = i + d; if (i < 0 || j < 0 || j >= blocks.Count) return;
            var t = blocks[i]; blocks[i] = blocks[j]; blocks[j] = t; curBlk = -1; FillBlocks(); lBlocks.SelectedIndex = j;
        }

        void FillFiles()
        {
            lFiles.Items.Clear();
            foreach (var f in files) lFiles.Items.Add((f.Form ? "[서식] " : GuideStore.IsLink(f.Path) ? "[링크] " : "[참고] ") + f.Title + "   —   " + f.Path);
        }
        void Browse(bool form)
        {
            using (var d = new OpenFileDialog { Multiselect = true, Title = form ? "서식 파일 고르기 (hwpx · hwp · docx · xlsx …)" : "참고 파일 고르기" })
                if (d.ShowDialog(this) == DialogResult.OK) AddFiles(d.FileNames, form);
        }
        void AddFiles(string[] paths, bool form)
        {
            foreach (var p in paths)
            {
                if (!File.Exists(p)) continue;
                try { files.Add(new GFile { Title = Path.GetFileNameWithoutExtension(p), Path = st.AddFile(p), Form = form }); }
                catch (Exception ex) { MessageBox.Show(this, "넣지 못했습니다: " + p + "\n" + ex.Message, Text); }
            }
            FillFiles();
        }
        void AddLink()
        {
            using (var f = new LinkDialog(k))
                if (f.ShowDialog(this) == DialogResult.OK) { files.Add(new GFile { Title = f.Title2, Path = f.Url, Form = false }); FillFiles(); }
        }

        void Commit()
        {
            string title = eTitle.Box.Text.Trim();
            if (title == "") { MessageBox.Show(this, "업무 이름을 적어 주세요.", Text); eTitle.Box.Focus(); return; }
            int n = 0;
            if (eDueN.Box.Text.Trim() != "" && (!int.TryParse(eDueN.Box.Text.Trim(), out n) || n <= 0 || n > 3650)) { MessageBox.Show(this, "기한의 숫자를 1 이상으로 적어 주세요. (기한이 없으면 비워 두세요)", Text); eDueN.Box.Focus(); return; }
            it.Title = title;
            it.Cat = string.IsNullOrWhiteSpace(cCat.Text) ? "기타" : cCat.Text.Trim();
            it.Summary = eSummary.Box.Text.Trim();
            it.Tags = eTags.Box.Text.Trim();
            var old = it.Steps;
            it.Steps = eSteps.Box.Text.Replace("\r", "").Split('\n').Select(l => l.Trim()).Where(l => l != "")
                .Select(l => new GStep { Text = l, Done = old.Any(o => o.Text == l && o.Done) }).ToList();
            it.Blocks = blocks.Where(b => !string.IsNullOrWhiteSpace(b.Text) || !string.IsNullOrWhiteSpace(b.Title)).Select(b => new GBlock { Title = string.IsNullOrWhiteSpace(b.Title) ? "문구" : b.Title.Trim(), Text = (b.Text ?? "").Replace("\r\n", "\n") }).ToList();
            it.Files = files;
            it.Due = n > 0 ? new GDue { Label = string.IsNullOrWhiteSpace(eDueLabel.Box.Text) ? "기준 날" : eDueLabel.Box.Text.Trim(), N = cDueDir.Text == "전" ? -n : n, Unit = cDueUnit.Text == "근무일" ? "work" : "day", Title = eDueTitle.Box.Text.Trim() } : null;
            it.Source = eSource.Box.Text.Trim().Replace("\r\n", "\n");
            it.Notes = eNotes.Box.Text.Trim().Replace("\r\n", "\n");
            DialogResult = DialogResult.OK;
        }
    }

    class LinkDialog : DarkDialog
    {
        readonly BoxEdit eT, eU;
        public string Title2 { get { return eT.Box.Text.Trim(); } }
        public string Url { get { return eU.Box.Text.Trim(); } }
        public LinkDialog(float k) : base("링크 더하기", 520, 230, k)
        {
            Lab("이름", S(20), S(16), S(400)); eT = Edit("", S(20), S(40), S(480), S(38), false);
            Lab("인터넷 주소 (https://…)", S(20), S(88), S(400)); eU = Edit("https://", S(20), S(112), S(480), S(38), false);
            var ok = Btn("넣기", true, 0, S(170), (s, e) =>
            {
                if (!GuideStore.IsLink(Url) || Url.Length < 12) { MessageBox.Show(this, "https:// 로 시작하는 주소를 넣어 주세요.", Text); return; }
                if (Title2 == "") eT.Box.Text = Url;
                DialogResult = DialogResult.OK;
            });
            ok.Left = ClientSize.Width - S(20) - ok.Width;
        }
    }

    class LogDialog : DarkDialog
    {
        readonly DateTimePicker dp = new DateTimePicker();
        readonly BoxEdit eM;
        public DateTime Date { get { return dp.Value.Date; } }
        public string Memo { get { return eM.Box.Text.Trim().Replace("\r\n", "  "); } }
        public LogDialog(string title, float k) : base("처리 기록 — " + title, 560, 300, k)
        {
            Lab("처리한 날", S(20), S(16), S(300));
            dp.Format = DateTimePickerFormat.Long; dp.Font = fBody; dp.Bounds = new Rectangle(S(20), S(42), S(240), S(32)); dp.Value = DateTime.Today;
            Controls.Add(dp);
            Lab("무엇을 했나 — 문서번호 · 금액 · 상대 기관 · 특이사항", S(20), S(90), S(500));
            eM = Edit("", S(20), S(116), S(520), S(110), true);
            eM.Box.Text = "";
            var ok = Btn("기록", true, 0, S(242), (s, e) => { DialogResult = DialogResult.OK; });
            ok.Left = ClientSize.Width - S(20) - ok.Width;
            Shown += (s, e) => eM.Box.Focus();
        }
    }

    class DateDialog : DarkDialog
    {
        readonly MonthCalendar mc = new MonthCalendar();
        public DateTime Date { get { return mc.SelectionStart.Date; } }
        public DateDialog(string title, string prompt, float k) : base(title, 340, 330, k)
        {
            Lab(prompt, S(20), S(14), S(300));
            mc.MaxSelectionCount = 1; mc.Location = new Point(S(20), S(44)); mc.SetDate(DateTime.Today);
            mc.DateSelected += (s, e) => { };
            Controls.Add(mc);
            var ok = Btn("다음", true, 0, ClientSize.Height - S(50), (s, e) => { DialogResult = DialogResult.OK; });
            ok.Left = ClientSize.Width - S(20) - ok.Width;
            Btn("오늘", false, S(20), ClientSize.Height - S(50), (s, e) => mc.SetDate(DateTime.Today));
        }
    }
}
