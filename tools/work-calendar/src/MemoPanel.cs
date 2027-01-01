// 업무 달력 오른쪽 위 「메모」 칸: 메모장처럼 적으면 저장된다
// - 줄 앞에 "- " 를 쓰면 체크 줄(☐), ☐ 를 누르면 ☑ 로 바뀌며 흐려짐 · Ctrl + D 로도 바꿈
// - "!" 로 시작하는 줄은 주황 강조
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Linq;
using System.Runtime.InteropServices;
using System.Windows.Forms;

namespace TaePlan
{
    /// <summary>메모 글 다루기(화면 없이 시험할 수 있게 따로)</summary>
    static class MemoText
    {
        public const char Box = '☐', Done = '☑';
        public static int Indent(string line) { int i = 0; while (i < line.Length && (line[i] == ' ' || line[i] == '\t')) i++; return i; }
        public static bool IsCheck(string line) { int i = Indent(line); return i < line.Length && (line[i] == Box || line[i] == Done); }
        public static bool IsDone(string line) { int i = Indent(line); return i < line.Length && line[i] == Done; }
        public static bool IsStrong(string line) { int i = Indent(line); return i < line.Length && line[i] == '!'; }
        /// <summary>줄 앞(들여쓰기 뒤)이 "- " · "[] " · "[ ] " 이면 그 길이, 아니면 0</summary>
        public static int CheckPrefix(string lineToCaret)
        {
            int i = Indent(lineToCaret); string r = lineToCaret.Substring(i);
            foreach (var p in new[] { "- ", "[] ", "[ ] " }) if (r == p) return p.Length;
            return 0;
        }
        /// <summary>체크 표시 바꾸기: ☐ ↔ ☑, 표시가 없는 줄은 ☐ 를 붙인다</summary>
        public static string Toggle(string line)
        {
            int i = Indent(line);
            if (i < line.Length && line[i] == Box) return line.Substring(0, i) + Done + line.Substring(i + 1);
            if (i < line.Length && line[i] == Done) return line.Substring(0, i) + Box + line.Substring(i + 1);
            return line.Substring(0, i) + Box + " " + line.Substring(i);
        }
    }

    /// <summary>Ctrl + Z · Ctrl + Y 를 직접 다루는 글 칸(글씨 색 바꾸기가 되돌리기에 섞이지 않게)</summary>
    class MemoBox : RichTextBox
    {
        public Func<Keys, bool> Cmd;
        [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, IntPtr l);
        protected override void OnHandleCreated(EventArgs e)
        {
            base.OnHandleCreated(e);
            if (Environment.OSVersion.Platform != PlatformID.Win32NT) return;
            try { Theme.SetWindowTheme(Handle, "DarkMode_Explorer", null); } catch { }   // 어두운 스크롤 막대
            // 한글 입력: 글 칸이 키보드(한/영) · 글꼴을 멋대로 바꾸지 않게 하고, 조합이 끊겨도 쓰던 글자는 버리지 않고 확정한다
            try
            {
                int o = (int)SendMessage(Handle, 0x0479, IntPtr.Zero, IntPtr.Zero);              // EM_GETLANGOPTIONS
                o &= ~(0x0001 | 0x0002 | 0x0080);                                                 // IMF_AUTOKEYBOARD · IMF_AUTOFONT · IMF_DUALFONT 끔
                o |= 0x0004;                                                                      // IMF_IMECANCELCOMPLETE
                SendMessage(Handle, 0x0478, IntPtr.Zero, (IntPtr)o);                              // EM_SETLANGOPTIONS
            }
            catch { }
        }
        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (Cmd != null && Cmd(keyData)) return true;
            return base.ProcessCmdKey(ref msg, keyData);
        }
    }

    class MemoPanel : Panel
    {
        readonly float k;
        readonly MemoStore memo;
        public readonly MemoBox Box = new MemoBox();
        readonly Font fHead, fSmall, fText, fStrong, fDone, fMark;
        readonly Timer styleT = new Timer { Interval = 700 }, pushT = new Timer { Interval = 4000 }, saveT = new Timer { Interval = 400 };
        DateTime lastKey = DateTime.MinValue;
        string pendingRemote, flushed;
        bool styling;
        readonly List<KeyValuePair<string, int>> undo = new List<KeyValuePair<string, int>>(), redo = new List<KeyValuePair<string, int>>();
        string lastText; DateTime lastSnap;
        Rectangle foldR, headR;
        public bool Folded;
        public int OpenHeight;
        public event Action FoldChanged;
        public event Action DragOut;                 // 메모 줄을 달력 쪽으로 끌어 내기 시작함
        string dragLine; Point dragDown; int dragCaret;

        int S(float v) { return (int)Math.Round(v * k); }
        const int HEAD = 44;

        [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, IntPtr l);
        [DllImport("imm32.dll")] static extern IntPtr ImmGetContext(IntPtr h);
        [DllImport("imm32.dll")] static extern bool ImmReleaseContext(IntPtr h, IntPtr c);
        [DllImport("imm32.dll", CharSet = CharSet.Unicode)] static extern int ImmGetCompositionStringW(IntPtr c, int i, IntPtr buf, int len);
        [DllImport("imm32.dll")] static extern bool ImmNotifyIME(IntPtr c, int act, int idx, int val);
        static readonly bool Win = Environment.OSVersion.Platform == PlatformID.Win32NT;

        /// <summary>한글 등을 조합하는 중인가(조합 중에 글 칸을 건드리면 글자가 깨진다)</summary>
        bool Composing()
        {
            if (!Win || !Box.IsHandleCreated) return false;
            try { var c = ImmGetContext(Box.Handle); if (c == IntPtr.Zero) return false; try { return ImmGetCompositionStringW(c, 0x0008, IntPtr.Zero, 0) > 0; } finally { ImmReleaseContext(Box.Handle, c); } }
            catch { return false; }
        }
        /// <summary>조합 중인 글자를 먼저 확정한다(체크 바꾸기 · 달력에 넣기 전에)</summary>
        void CommitIme()
        {
            if (!Win || !Box.IsHandleCreated) return;
            try { var c = ImmGetContext(Box.Handle); if (c == IntPtr.Zero) return; try { ImmNotifyIME(c, 0x0015, 0x0001, 0); } finally { ImmReleaseContext(Box.Handle, c); } } catch { }
        }
        /// <summary>지금 글을 치는 중인가(조합 중이거나 방금 키를 눌렀음)</summary>
        bool Typing(double sec) { return Composing() || (Box.Focused && (DateTime.Now - lastKey).TotalSeconds < sec); }
        [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h, int m, IntPtr w, ref Point l);

        public MemoPanel(MemoStore memo, float k)
        {
            this.memo = memo; this.k = k;
            DoubleBuffered = true; BackColor = Theme.Bg2;
            fHead = new Font("Malgun Gothic", 10.5f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 8.5f);
            fText = new Font("Malgun Gothic", 10.5f);
            fStrong = new Font("Malgun Gothic", 10.5f, FontStyle.Bold);
            fDone = new Font("Malgun Gothic", 10.5f, FontStyle.Strikeout);
            fMark = new Font("Segoe UI Symbol", 11f);                    // ☐ ☑ 를 같은 모양 · 같은 크기로(색 그림 글자 말고)

            Box.BorderStyle = BorderStyle.None; Box.BackColor = Theme.Bg; Box.ForeColor = Theme.Text; Box.Font = fText;
            Box.DetectUrls = false; Box.ScrollBars = RichTextBoxScrollBars.Vertical; Box.AcceptsTab = true; Box.Multiline = true;
            Box.WordWrap = true; Box.HideSelection = false;
            Controls.Add(Box);
            styling = true; Box.Text = memo.Text; styling = false; lastText = Box.Text; flushed = MemoStore.Norm(Box.Text);
            Restyle();

            Box.TextChanged += (s, e) => OnEdit();
            Box.KeyDown += (s, e) => { lastKey = DateTime.Now; OnKey(s, e); };
            Box.KeyPress += (s, e) => lastKey = DateTime.Now;
            Box.KeyUp += (s, e) => lastKey = DateTime.Now;
            Box.MouseDown += OnBoxMouse;
            // 3.23: 한 줄을 잡고 메모 칸 밖(달력)으로 끌어 내면 그 줄이 일정이 된다
            Box.MouseDown += (s, e) =>
            {
                dragLine = null;
                if (e.Button != MouseButtons.Left || Box.TextLength == 0 || Composing()) return;
                int idx = Box.GetCharIndexFromPosition(e.Location);
                int ls = LineStart(idx); string line = LineFrom(ls);
                var lp = Box.GetPositionFromCharIndex(ls);
                if (e.Y < lp.Y - S(4) || DropText.Title(line) == "") return;
                dragLine = line; dragDown = e.Location; dragCaret = Box.SelectionStart;
            };
            Box.MouseMove += (s, e) =>
            {
                if (dragLine == null || e.Button != MouseButtons.Left) return;
                if (Box.ClientRectangle.Contains(e.Location)) return;          // 칸 안에서는 글 고르기 그대로
                var line = dragLine; dragLine = null;
                Box.Capture = false; Box.Select(dragCaret, 0);
                var d = new DataObject();
                d.SetData(DropText.Format, line);
                d.SetData(DataFormats.UnicodeText, DropText.Title(line));
                if (DragOut != null) DragOut();
                Box.DoDragDrop(d, DragDropEffects.Copy);
            };
            Box.MouseUp += (s, e) => dragLine = null;
            Box.LostFocus += (s, e) => { Flush(); if (memo.Pending) memo.Sync(); Invalidate(); };
            Box.GotFocus += (s, e) => Invalidate();
            Box.Cmd = keys =>
            {
                if (keys == (Keys.Control | Keys.Z)) { Undo(); return true; }
                if (keys == (Keys.Control | Keys.Y) || keys == (Keys.Control | Keys.Shift | Keys.Z)) { Redo(); return true; }
                return false;
            };
            // 글씨 꾸미기 · 저장 · 올리기는 모두 「치는 중이 아닐 때」만 한다(한글 조합을 깨뜨리지 않게)
            styleT.Tick += (s, e) => { if (Typing(1.2)) return; styleT.Stop(); Restyle(); TryApplyRemote(); };
            saveT.Tick += (s, e) => { if (Composing()) return; saveT.Stop(); Flush(); };
            pushT.Tick += (s, e) => { if (Typing(2)) return; pushT.Stop(); Flush(); memo.Sync(); };
            memo.Live = () => { if (Composing()) return memo.Text; Flush(); return Box.Text; };
            memo.StatusChanged += () => Invalidate(headR);
            memo.RemoteText += t => { pendingRemote = t; TryApplyRemote(); };
            MouseUp += (s, e) => { if (foldR.Contains(e.Location) || (e.Y < S(HEAD) && e.X < S(120))) SetFold(!Folded); };
            MouseMove += (s, e) => Cursor = foldR.Contains(e.Location) || (e.Y < S(HEAD) && e.X < S(120)) ? Cursors.Hand : Cursors.Default;
        }

        public void SetFold(bool f)
        {
            if (Folded == f) return;
            Folded = f; Box.Visible = !f;
            var h = FoldChanged; if (h != null) h();
            Invalidate();
        }

        protected override void OnResize(EventArgs e) { base.OnResize(e); LayoutBox(); Invalidate(); }
        void LayoutBox()
        {
            int pad = S(20), top = S(HEAD);
            Box.Bounds = new Rectangle(pad + S(10), top + S(8), Math.Max(10, Width - pad * 2 - S(20)), Math.Max(10, Height - top - S(26)));
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            base.OnPaint(e);
            var g = e.Graphics; g.SmoothingMode = System.Drawing.Drawing2D.SmoothingMode.AntiAlias;
            int pad = S(20), top = S(HEAD);
            headR = new Rectangle(0, 0, Width, top);
            TextRenderer.DrawText(g, "메모", fHead, new Point(pad, S(16)), Theme.Text, TextFormatFlags.NoPadding);
            // 접기 표시(▾ · ▸)
            foldR = new Rectangle(pad + S(40), S(14), S(22), S(22));
            using (var p = new Pen(Theme.Muted, Math.Max(1.5f, 1.6f * k)))
            {
                float cx = foldR.X + foldR.Width / 2f, cy = foldR.Y + foldR.Height / 2f, a = S(4);
                if (Folded) g.DrawLines(p, new[] { new PointF(cx - a / 2, cy - a), new PointF(cx + a / 2, cy), new PointF(cx - a / 2, cy + a) });
                else g.DrawLines(p, new[] { new PointF(cx - a, cy - a / 2), new PointF(cx, cy + a / 2), new PointF(cx + a, cy - a / 2) });
            }
            string st = memo.StatusText;
            var col = memo.Error != null ? Theme.Orange : memo.Connected && !memo.Pending && !memo.Busy ? Theme.Cyan : Theme.Dim;
            TextRenderer.DrawText(g, st, fSmall, new Rectangle(pad + S(70), S(17), Width - pad * 2 - S(70), S(20)), col, TextFormatFlags.Right | TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
            if (Folded)
            {
                string first = (memo.Text ?? "").Split('\n').Select(l => l.Trim()).FirstOrDefault(l => l != "") ?? "";
                if (first != "") TextRenderer.DrawText(g, first, fSmall, new Rectangle(pad, S(36), Width - pad * 2, S(18)), Theme.Dim, TextFormatFlags.NoPadding | TextFormatFlags.EndEllipsis);
                return;
            }
            // 글 칸 테두리(둥근 사각) + 비었을 때 안내
            var r = new Rectangle(pad, top, Width - pad * 2, Height - top - S(10));
            using (var path = Theme.Round(r, S(10)))
            using (var b = new SolidBrush(Theme.Bg))
            using (var p = new Pen(Box.Focused ? Theme.Cyan : Theme.Line, Math.Max(1f, k)))
            { g.FillPath(b, path); g.DrawPath(p, path); }
            if (Box.TextLength == 0 && !Box.Focused)
                TextRenderer.DrawText(g, "중요사항을 자유롭게 적어 두세요\n- 로 시작하면 체크 줄 · ! 로 시작하면 강조", fSmall,
                    new Rectangle(r.X + S(10), r.Y + S(36), r.Width - S(20), S(70)), Theme.Dim, TextFormatFlags.WordBreak | TextFormatFlags.NoPadding);
        }

        // ── 고칠 때 ───────────────────────────────────────
        void OnEdit()
        {
            if (styling) return;
            lastKey = DateTime.Now;
            if (Composing()) { saveT.Stop(); saveT.Start(); styleT.Stop(); styleT.Start(); pushT.Stop(); pushT.Start(); return; }
            // "- " 를 줄 앞에 쓰면 체크 줄로(띄어쓰기를 친 순간 · 조합 중 아님)
            int caret = Box.SelectionStart;
            int ls = LineStart(caret);
            if (caret >= ls && caret - ls <= 6)
            {
                string upto = Box.Text.Substring(ls, caret - ls);
                int n = MemoText.CheckPrefix(upto);
                if (n > 0)
                {
                    int ind = MemoText.Indent(upto);
                    styling = true; Box.Select(ls + ind, n); Box.SelectedText = MemoText.Box + " "; styling = false;
                    Box.SelectionStart = ls + ind + 2;
                }
            }
            // 저장 · 꾸미기 · 올리기는 잠시 뒤에(치는 동안에는 글 칸을 읽지도 고치지도 않는다)
            saveT.Stop(); saveT.Start();
            styleT.Stop(); styleT.Start();
            pushT.Stop(); pushT.Start();
        }

        /// <summary>글 칸의 글을 메모에 넣고 이 PC 에 저장(되돌리기 기록도 이때)</summary>
        public void Flush()
        {
            if (styling) return;
            saveT.Stop();
            Snapshot();
            memo.SetText(Box.Text);
            flushed = MemoStore.Norm(Box.Text);
            Invalidate();
            TryApplyRemote();
        }

        /// <summary>다른 PC 에서 받은 글: 치는 중이 아닐 때 넣는다. 그 사이 이 PC 에서 더 쓴 줄은 살린다.</summary>
        void TryApplyRemote()
        {
            if (pendingRemote == null) return;
            if (Typing(2)) { styleT.Stop(); styleT.Start(); return; }
            string t = pendingRemote; pendingRemote = null;
            string cur = MemoStore.Norm(Box.Text);
            if (cur != flushed) t = MemoStore.MergeText(cur, t);      // 받는 사이 이 PC 에서 더 쓴 글이 있으면 살린다
            SetTextKeepCaret(t);
            memo.SetText(t);
        }

        void Snapshot()
        {
            if (lastText == Box.Text) return;
            // 1초 안에 이어 친 글은 한 번에 되돌린다
            if (undo.Count == 0 || (DateTime.Now - lastSnap).TotalSeconds > 1) { undo.Add(new KeyValuePair<string, int>(lastText, Math.Min(Box.SelectionStart, lastText.Length))); if (undo.Count > 200) undo.RemoveAt(0); }
            redo.Clear(); lastText = Box.Text; lastSnap = DateTime.Now;
        }
        void Undo() { CommitIme(); Flush(); if (undo.Count == 0) return; var u = undo[undo.Count - 1]; undo.RemoveAt(undo.Count - 1); redo.Add(new KeyValuePair<string, int>(Box.Text, Box.SelectionStart)); Apply(u); }
        void Redo() { CommitIme(); Flush(); if (redo.Count == 0) return; var u = redo[redo.Count - 1]; redo.RemoveAt(redo.Count - 1); undo.Add(new KeyValuePair<string, int>(Box.Text, Box.SelectionStart)); Apply(u); }
        void Apply(KeyValuePair<string, int> u)
        {
            styling = true; Box.Text = u.Key; styling = false; lastText = u.Key; lastSnap = DateTime.MinValue;
            Box.SelectionStart = Math.Min(u.Value, Box.TextLength);
            memo.SetText(Box.Text); flushed = MemoStore.Norm(Box.Text); Restyle(); pushT.Stop(); pushT.Start();
        }

        /// <summary>다른 PC 에서 고친 메모를 받았을 때: 글을 바꾸되 커서 자리는 되도록 그대로</summary>
        void SetTextKeepCaret(string t)
        {
            if (Box.Text == t) return;
            int sel = Box.SelectionStart;
            styling = true; Box.Text = t; styling = false; lastText = t; flushed = MemoStore.Norm(t);
            Box.SelectionStart = Math.Min(sel, Box.TextLength);
            Restyle(); Invalidate();
        }

        // 줄 = 줄바꿈으로 나뉜 한 줄(화면에서 접혀 보이는 줄이 아님)
        int LineStart(int idx) { var t = Box.Text; idx = Math.Max(0, Math.Min(idx, t.Length)); return idx == 0 ? 0 : t.LastIndexOf('\n', idx - 1) + 1; }
        string LineFrom(int ls) { var t = Box.Text; int e = t.IndexOf('\n', ls); return e < 0 ? t.Substring(ls) : t.Substring(ls, e - ls); }

        void ReplaceLine(int ls, string text)
        {
            string old = LineFrom(ls);
            int caret = Box.SelectionStart;
            lastSnap = DateTime.MinValue;                              // 체크 바꾸기는 따로 되돌린다
            Box.Select(ls, old.Length); Box.SelectedText = text;          // TextChanged → 저장 · 되돌리기 기록
            Box.SelectionStart = Math.Max(ls, Math.Min(caret + (text.Length - old.Length), ls + text.Length));
            Restyle();
        }

        void OnKey(object sender, KeyEventArgs e)
        {
            // 보통 글자 · 조합 중인 키는 손대지 않는다(글 칸을 읽지도 않음)
            bool ctrlD = e.Control && e.KeyCode == Keys.D;
            bool enter = e.KeyCode == Keys.Return && !e.Control && !e.Shift && !e.Alt;
            if (!ctrlD && !enter) return;
            if (Composing()) CommitIme();                               // 조합 중이던 글자를 먼저 확정
            if (ctrlD) Flush();
            int li = LineStart(Box.SelectionStart);
            if (e.Control && e.KeyCode == Keys.D) { e.SuppressKeyPress = true; ReplaceLine(li, MemoText.Toggle(LineFrom(li))); return; }
            if (enter && Box.SelectionLength == 0)
            {
                // 체크 줄에서 Enter: 다음 줄도 체크 줄 · 빈 체크 줄에서 Enter 는 표시를 지움
                string line = LineFrom(li);
                if (!MemoText.IsCheck(line)) return;
                int ind = MemoText.Indent(line);
                e.SuppressKeyPress = true;
                if (line.Substring(ind + 1).Trim() == "") { ReplaceLine(li, line.Substring(0, ind)); return; }
                Box.SelectedText = "\n" + line.Substring(0, ind) + MemoText.Box + " ";
            }
        }

        /// <summary>체험판 시험용: n 번째 줄(0부터) 글자 자리를 화면 좌표로</summary>
        public string Geo(int n)
        {
            var t = Box.Text; int ls = 0;
            for (int i = 0; i < n && ls >= 0; i++) { ls = t.IndexOf('\n', ls); if (ls >= 0) ls++; }
            if (ls < 0) return "memogeo none";
            var p = Box.PointToScreen(Box.GetPositionFromCharIndex(ls));
            return "memogeo line=" + n + " x=" + p.X + " y=" + p.Y + " h=" + Box.Font.Height + " text=" + LineFrom(ls).Replace(" ", "_");
        }

        void OnBoxMouse(object sender, MouseEventArgs e)
        {
            if (e.Button != MouseButtons.Left || Box.TextLength == 0) return;
            int idx = Box.GetCharIndexFromPosition(e.Location);
            if (idx < 0 || idx > Box.TextLength) return;
            // 표시의 오른쪽 절반을 누르면 다음 글자가 잡히므로 앞 글자도 본다
            var t = Box.Text; int hit = -1;
            foreach (int i in new[] { idx, idx - 1 })
            {
                if (i < 0 || i >= t.Length || (t[i] != MemoText.Box && t[i] != MemoText.Done)) continue;
                var p = Box.GetPositionFromCharIndex(i);
                if (e.X >= p.X - S(3) && e.X <= p.X + S(20) && e.Y >= p.Y - S(3) && e.Y <= p.Y + S(26)) { hit = i; break; }
            }
            if (hit < 0) return;
            idx = hit;
            int ls = LineStart(idx);
            string line = LineFrom(ls);
            if (idx - ls != MemoText.Indent(line)) return;              // 줄 맨 앞의 표시만
            BeginInvoke(new Action(() => ReplaceLine(ls, MemoText.Toggle(LineFrom(ls)))));
        }

        // ── 글씨 꾸미기: 끝낸 줄 흐리게 · 느낌표 줄 주황 · 체크 표시 청록 ─────
        public void Restyle()
        {
            styling = true;
            int ss = Box.SelectionStart, sl = Box.SelectionLength;
            var sp = new Point();
            bool win = Box.IsHandleCreated && Environment.OSVersion.Platform == PlatformID.Win32NT;
            if (win) { SendMessage(Box.Handle, 0x04DD, IntPtr.Zero, ref sp); SendMessage(Box.Handle, 0x000B, IntPtr.Zero, IntPtr.Zero); }
            try
            {
                Box.SelectAll(); Box.SelectionColor = Theme.Text; Box.SelectionFont = fText;
                var text = Box.Text; int ls = 0;
                foreach (var l in text.Split('\n'))
                {
                    int here = ls; ls += l.Length + 1;
                    if (l.Trim() == "") continue;
                    int ind = MemoText.Indent(l);
                    if (MemoText.IsDone(l)) { Box.Select(here + ind, l.Length - ind); Box.SelectionColor = Theme.Dim; Box.SelectionFont = fDone; Box.Select(here + ind, 1); Box.SelectionFont = fMark; Box.SelectionColor = Theme.Cyan; }
                    else if (MemoText.IsCheck(l)) { Box.Select(here + ind, 1); Box.SelectionColor = Theme.Cyan; Box.SelectionFont = fMark; }
                    else if (MemoText.IsStrong(l)) { Box.Select(here + ind, l.Length - ind); Box.SelectionColor = Theme.Orange; Box.SelectionFont = fStrong; }
                    else if (l.TrimStart().StartsWith("──")) { Box.Select(here, l.Length); Box.SelectionColor = Theme.Dim; }
                }
            }
            finally
            {
                Box.Select(Math.Min(ss, Box.TextLength), sl);
                if (win)
                {
                    SendMessage(Box.Handle, 0x00CD, IntPtr.Zero, IntPtr.Zero);   // 글 칸 자체의 되돌리기는 비움(직접 다룸)
                    SendMessage(Box.Handle, 0x04DE, IntPtr.Zero, ref sp);
                    SendMessage(Box.Handle, 0x000B, (IntPtr)1, IntPtr.Zero); Box.Invalidate();
                }
                styling = false;
            }
        }
    }
}
