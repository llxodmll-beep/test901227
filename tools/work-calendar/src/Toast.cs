// 알림 창: 단추 옆에 잠깐 떴다가 12초 뒤 사라짐. 누르면 달력 창.
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Windows.Forms;

namespace TaePlan
{
    class Toast : Form
    {
        static Toast current;
        readonly string head, body;
        readonly Color accent;
        readonly Action click;
        readonly Font fHead, fBody;
        readonly Timer life = new Timer { Interval = 12000 };

        public static void Show(App app, string head, string body, Color accent, Action click)
        {
            try { if (current != null && !current.IsDisposed) current.Close(); } catch { }
            var t = new Toast(head, body, accent, click);
            var b = app.Anchor;
            var wa = Screen.FromRectangle(b).WorkingArea;
            int x = b.Left - t.Width - FloatButton.Scale(8);
            if (x < wa.Left) x = b.Right + FloatButton.Scale(8);
            x = Math.Max(wa.Left, Math.Min(wa.Right - t.Width, x));
            int y = Math.Max(wa.Top, Math.Min(wa.Bottom - t.Height, b.Top + b.Height / 2 - t.Height / 2));
            // 좁은 화면에서 알림이 로고 단추를 덮어 단추가 안 눌리지 않게 위 · 아래로 비킨다
            if (new Rectangle(x, y, t.Width, t.Height).IntersectsWith(b))
                y = b.Top - t.Height - FloatButton.Scale(8) >= wa.Top ? b.Top - t.Height - FloatButton.Scale(8) : Math.Min(wa.Bottom - t.Height, b.Bottom + FloatButton.Scale(8));
            t.Location = new Point(x, y);
            current = t;
            t.Show();
        }

        protected override bool ShowWithoutActivation { get { return true; } }
        protected override CreateParams CreateParams
        {
            get { var cp = base.CreateParams; cp.ExStyle |= 0x80 | 0x8 | 0x08000000 /*NOACTIVATE*/; return cp; }
        }

        Toast(string head, string body, Color accent, Action click)
        {
            this.head = head; this.body = body ?? ""; this.accent = accent; this.click = click;
            FormBorderStyle = FormBorderStyle.None; ShowInTaskbar = false; TopMost = true;
            StartPosition = FormStartPosition.Manual;
            DoubleBuffered = true;
            BackColor = Theme.Surface;
            fHead = new Font("Malgun Gothic", 10.5f, FontStyle.Bold);
            fBody = new Font("Malgun Gothic", 10f);
            int w = FloatButton.Scale(330);
            Size bs;
            using (var g = Graphics.FromHwnd(IntPtr.Zero))
                bs = TextRenderer.MeasureText(g, this.body, fBody, new Size(w - FloatButton.Scale(40), 1000), TextFormatFlags.WordBreak);
            Size = new Size(w, FloatButton.Scale(54) + (this.body == "" ? 0 : bs.Height + FloatButton.Scale(6)));
            using (var p = Theme.Round(new RectangleF(0, 0, Width, Height), FloatButton.Scale(12))) Region = new Region(p);
            Cursor = Cursors.Hand;
            life.Tick += (s, e) => Close();
            life.Start();
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            int s8 = FloatButton.Scale(8), s16 = FloatButton.Scale(16);
            using (var b = new SolidBrush(accent)) g.FillRectangle(b, 0, 0, FloatButton.Scale(5), Height);
            using (var p = new Pen(Theme.Line)) g.DrawRectangle(p, 0, 0, Width - 1, Height - 1);
            TextRenderer.DrawText(g, head, fHead, new Rectangle(s16 + s8 / 2, FloatButton.Scale(14), Width - s16 * 3, FloatButton.Scale(26)), Theme.Text, TextFormatFlags.EndEllipsis);
            TextRenderer.DrawText(g, "×", fHead, new Rectangle(Width - FloatButton.Scale(34), FloatButton.Scale(10), FloatButton.Scale(26), FloatButton.Scale(26)), Theme.Dim, TextFormatFlags.HorizontalCenter);
            if (body != "")
                TextRenderer.DrawText(g, body, fBody, new Rectangle(s16 + s8 / 2, FloatButton.Scale(44), Width - s16 * 2 - s8, Height - FloatButton.Scale(50)), Theme.Muted, TextFormatFlags.WordBreak);
        }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            bool closeOnly = e.X > Width - FloatButton.Scale(40) && e.Y < FloatButton.Scale(40);
            Close();
            if (!closeOnly && click != null) click();
        }

        protected override void OnFormClosed(FormClosedEventArgs e) { life.Stop(); if (current == this) current = null; base.OnFormClosed(e); }
    }
}
