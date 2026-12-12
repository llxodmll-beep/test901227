// 새 도구(문구 모음 · 문서 점검 · 기한 계산)가 함께 쓰는 화면 부품: 둥근 단추 · 도구 창 틀
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Text;
using System.Windows.Forms;
using Theme = QuickFind.Theme;

namespace TaeTools
{
    /// <summary>둥근 단추: Primary(청록) · Accent(주황) · 기본(테두리만)</summary>
    class TBtn : Control
    {
        public bool Primary, Accent;
        bool hot, down;
        public TBtn(string text, bool primary = false)
        {
            Text = text; Primary = primary;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
            Cursor = Cursors.Hand;
            Font = new Font("Malgun Gothic", 9.5f, primary ? FontStyle.Bold : FontStyle.Regular);
            TabStop = false;
        }
        public Size Measure()
        {
            var s = TextRenderer.MeasureText(Text, Font);
            return new Size(s.Width + Font.Height * 2, Font.Height * 2 + 2);
        }
        protected override void OnMouseEnter(EventArgs e) { hot = true; Invalidate(); base.OnMouseEnter(e); }
        protected override void OnMouseLeave(EventArgs e) { hot = false; down = false; Invalidate(); base.OnMouseLeave(e); }
        protected override void OnMouseDown(MouseEventArgs e) { down = true; Invalidate(); base.OnMouseDown(e); }
        protected override void OnMouseUp(MouseEventArgs e) { down = false; Invalidate(); base.OnMouseUp(e); }
        protected override void OnEnabledChanged(EventArgs e) { Invalidate(); base.OnEnabledChanged(e); }
        protected override void OnTextChanged(EventArgs e) { Invalidate(); base.OnTextChanged(e); }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.Clear(Parent != null ? Parent.BackColor : Theme.Bg);
            var r = new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f);
            Color fill, line, text;
            if (!Enabled) { fill = Theme.Bg; line = Theme.Line; text = Theme.Dim; }
            else if (Primary) { fill = down ? Theme.Mix(Theme.Cyan, Theme.Bg, 0.25f) : hot ? Theme.Mix(Theme.Cyan, Color.White, 0.18f) : Theme.Cyan; line = fill; text = Theme.Bg2; }
            else if (Accent) { fill = down ? Theme.Mix(Theme.Orange, Theme.Bg, 0.25f) : hot ? Theme.Mix(Theme.Orange, Color.White, 0.15f) : Theme.Orange; line = fill; text = Color.White; }
            else { fill = down ? Theme.Sel : hot ? Theme.Surface : Theme.Bg; line = hot ? Theme.Dim : Theme.Line; text = hot ? Theme.Text : Theme.Muted; }
            using (var p = Theme.Round(r, Math.Min(r.Height / 2, 10)))
            {
                using (var b = new SolidBrush(fill)) g.FillPath(b, p);
                using (var pen = new Pen(line)) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, Text, Font, ClientRectangle, text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.NoPadding | TextFormatFlags.SingleLine);
        }
    }

    /// <summary>도구 창 틀: 남색 바탕 · 어두운 제목 줄 · Esc 로 숨김 · 로고 단추 옆에 뜸</summary>
    class ToolForm : Form
    {
        protected readonly float k;
        protected readonly Font fTitle, fBody, fSmall, fBold;
        public ToolForm(string title, int w, int h)
        {
            using (var g = CreateGraphics()) k = g.DpiX / 96f;
            Text = title;
            Font = fBody = new Font("Malgun Gothic", 10f);
            fTitle = new Font("Malgun Gothic", 15f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 9f);
            fBold = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.Sizable;
            StartPosition = FormStartPosition.Manual;
            ShowInTaskbar = true;
            KeyPreview = true;
            ClientSize = new Size(S(w), S(h));
            MinimumSize = new Size(S(Math.Min(w, 560)), S(Math.Min(h, 420)));
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }
            SetStyle(ControlStyles.OptimizedDoubleBuffer | ControlStyles.AllPaintingInWmPaint | ControlStyles.ResizeRedraw, true);
        }
        public int S(float v) { return (int)Math.Round(v * k); }
        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }
        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            if (e.CloseReason == CloseReason.UserClosing) { e.Cancel = true; Hide(); return; }
            base.OnFormClosing(e);
        }
        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.Escape && OnEscape()) return true;
            return base.ProcessCmdKey(ref msg, keyData);
        }
        protected virtual bool OnEscape() { Hide(); return true; }

        /// <summary>로고 단추 근처(화면 안쪽)에 띄운다. 이미 떠 있으면 앞으로.</summary>
        public void ShowNear(Rectangle anchor)
        {
            if (Visible)
            {
                if (WindowState == FormWindowState.Minimized) WindowState = FormWindowState.Normal;
                Activate(); return;
            }
            var wa = Screen.FromRectangle(anchor).WorkingArea;
            var sz = Size;
            sz = new Size(Math.Min(sz.Width, wa.Width - S(16)), Math.Min(sz.Height, wa.Height - S(16)));
            Size = sz;
            int x = anchor.X + anchor.Width / 2 > wa.Left + wa.Width / 2 ? anchor.Left - sz.Width - S(14) : anchor.Right + S(14);
            int y = anchor.Y + anchor.Height / 2 - sz.Height / 2;
            if (x < wa.Left || x + sz.Width > wa.Right) x = wa.Left + (wa.Width - sz.Width) / 2;
            x = Math.Max(wa.Left + S(8), Math.Min(wa.Right - sz.Width - S(8), x));
            y = Math.Max(wa.Top + S(8), Math.Min(wa.Bottom - sz.Height - S(8), y));
            Location = new Point(x, y);
            Theme.ShowAnimated(this, S(12));
            Activate();
        }

        /// <summary>제목 + 작은 설명(머리)</summary>
        protected void DrawHeader(Graphics g, string title, string sub, int x, int y)
        {
            g.TextRenderingHint = TextRenderingHint.ClearTypeGridFit;
            TextRenderer.DrawText(g, title, fTitle, new Point(x, y), Theme.Text, TextFormatFlags.NoPadding);
            if (!string.IsNullOrEmpty(sub))
            {
                int tw = TextRenderer.MeasureText(g, title, fTitle, Size.Empty, TextFormatFlags.NoPadding).Width;
                int th = TextRenderer.MeasureText(g, title, fTitle, Size.Empty, TextFormatFlags.NoPadding).Height;
                var sh = TextRenderer.MeasureText(g, sub, fSmall, Size.Empty, TextFormatFlags.NoPadding).Height;
                TextRenderer.DrawText(g, sub, fSmall, new Point(x + tw + S(10), y + th - sh - S(2)), Theme.Dim, TextFormatFlags.NoPadding);
            }
        }

        public static void DarkText(TextBox t)
        {
            t.BorderStyle = BorderStyle.None; t.BackColor = Theme.Surface; t.ForeColor = Theme.Text;
        }
    }

    /// <summary>둥근 테두리 안의 글 상자(여러 줄 가능)</summary>
    class BoxEdit : Control
    {
        public readonly TextBox Box = new TextBox();
        public string Placeholder;
        float k;
        public BoxEdit(float scale, bool multi)
        {
            k = scale;
            SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.UserPaint | ControlStyles.ResizeRedraw, true);
            ToolForm.DarkText(Box);
            Box.Multiline = multi;
            if (multi) { Box.ScrollBars = ScrollBars.Vertical; Box.AcceptsReturn = true; Box.WordWrap = true; }
            Controls.Add(Box);
            Box.GotFocus += (s, e) => Invalidate();
            Box.LostFocus += (s, e) => Invalidate();
            Box.TextChanged += (s, e) => Invalidate();
            Cursor = Cursors.IBeam;
        }
        protected override void OnClick(EventArgs e) { Box.Focus(); base.OnClick(e); }
        protected override void OnLayout(LayoutEventArgs e)
        {
            base.OnLayout(e);
            int px = (int)(12 * k);
            if (Box.Multiline) Box.Bounds = new Rectangle(px, (int)(9 * k), Width - px * 2 + (int)(4 * k), Height - (int)(18 * k));
            else { Box.Width = Width - px * 2; Box.Location = new Point(px, (Height - Box.Height) / 2 + 1); }
        }
        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.Clear(Parent != null ? Parent.BackColor : Theme.Bg);
            var r = new RectangleF(1, 1, Width - 2.5f, Height - 2.5f);
            bool f = Box.Focused;
            using (var p = Theme.Round(r, 10 * k))
            {
                using (var b = new SolidBrush(Theme.Surface)) g.FillPath(b, p);
                using (var pen = new Pen(f ? Theme.Cyan : Theme.Line, f ? 1.6f * k : 1f)) g.DrawPath(pen, p);
            }
        }
    }
}
