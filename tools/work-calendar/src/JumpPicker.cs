// 달 제목(「12월 2026」)을 누르면 뜨는 작은 창 — 해 넘기기 · 달 고르기 · 날짜 바로 가기
using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Text.RegularExpressions;
using System.Windows.Forms;

namespace TaePlan
{
    class JumpPicker : Form
    {
        readonly float k;
        readonly Action<DateTime> go;
        int year;
        readonly DateTime cur;                 // 지금 보고 있는 달
        readonly TextBox box = new TextBox();
        readonly Font fYear, fMonth, fSmall, fBtn;
        Rectangle prevR, nextR, prev10R, next10R, todayR, goR, boxR, msgR;
        readonly Rectangle[] monthR = new Rectangle[12];
        int hot = -100;                        // 0~11 달, -1 ‹, -2 ›, -3 «, -4 », -5 오늘, -6 이동
        string msg;

        int S(float v) { return (int)Math.Round(v * k); }

        public static void Open(Form owner, float k, Point screenAt, DateTime current, Action<DateTime> go)
        {
            var p = new JumpPicker(k, current, go);
            var wa = Screen.FromPoint(screenAt).WorkingArea;
            p.Location = new Point(Math.Max(wa.Left, Math.Min(wa.Right - p.Width, screenAt.X)), Math.Max(wa.Top, Math.Min(wa.Bottom - p.Height, screenAt.Y)));
            p.Show(owner);
            p.Activate();
        }

        JumpPicker(float k, DateTime current, Action<DateTime> go)
        {
            this.k = k; this.go = go; cur = new DateTime(current.Year, current.Month, 1); year = current.Year;
            FormBorderStyle = FormBorderStyle.None; ShowInTaskbar = false; StartPosition = FormStartPosition.Manual;
            KeyPreview = true; DoubleBuffered = true;
            BackColor = Theme.Surface;
            fYear = new Font("Segoe UI Semibold", 15f);
            fMonth = new Font("Malgun Gothic", 10.5f, FontStyle.Bold);
            fSmall = new Font("Malgun Gothic", 9f);
            fBtn = new Font("Malgun Gothic", 9.5f, FontStyle.Bold);
            ClientSize = new Size(S(320), S(372));

            int pad = S(16), w = ClientSize.Width - pad * 2;
            // 위: « ‹ 2026 › »
            prev10R = new Rectangle(pad, S(14), S(34), S(34));
            prevR = new Rectangle(prev10R.Right + S(4), S(14), S(34), S(34));
            next10R = new Rectangle(ClientSize.Width - pad - S(34), S(14), S(34), S(34));
            nextR = new Rectangle(next10R.Left - S(4) - S(34), S(14), S(34), S(34));
            // 달 4 × 3
            int gx = pad, gy = S(62), cw = (w - S(8) * 3) / 4, ch = S(42);
            for (int i = 0; i < 12; i++)
                monthR[i] = new Rectangle(gx + (i % 4) * (cw + S(8)), gy + (i / 4) * (ch + S(8)), cw, ch);
            int y = monthR[11].Bottom + S(18);
            // 날짜 바로 가기
            boxR = new Rectangle(pad, y + S(22), w - S(70), S(36));
            goR = new Rectangle(boxR.Right + S(8), boxR.Top, S(62), S(36));
            msgR = new Rectangle(pad, boxR.Bottom + S(4), w, S(20));
            todayR = new Rectangle(pad, ClientSize.Height - S(14) - S(30), w, S(30));

            box.BorderStyle = BorderStyle.None;
            box.BackColor = Theme.Bg; box.ForeColor = Theme.Text;
            box.Font = new Font("Segoe UI", 11f);
            box.Bounds = new Rectangle(boxR.X + S(12), boxR.Y + (boxR.Height - box.PreferredHeight) / 2, boxR.Width - S(24), box.PreferredHeight);
            box.KeyDown += (s, e) => { if (e.KeyCode == Keys.Enter) { e.SuppressKeyPress = true; GoText(); } };
            box.TextChanged += (s, e) => { if (msg != null) { msg = null; Invalidate(msgR); } };
            Controls.Add(box);
            Deactivate += (s, e) => { if (!IsDisposed) Close(); };
        }

        protected override CreateParams CreateParams { get { var cp = base.CreateParams; cp.ClassStyle |= 0x20000; /* 그림자 */ return cp; } }

        protected override bool ProcessCmdKey(ref Message m, Keys keyData)
        {
            if (keyData == Keys.Escape) { Close(); return true; }
            if (keyData == Keys.PageUp) { year--; Invalidate(); return true; }
            if (keyData == Keys.PageDown) { year++; Invalidate(); return true; }
            return base.ProcessCmdKey(ref m, keyData);
        }

        /// <summary>「2027.3.15」 「27-3-15」 「2027년 3월 15일」 「3/15」(올해) 「2027」(그해 1월) 「2027.3」</summary>
        public static DateTime? Parse(string s, int baseYear)
        {
            var n = Regex.Matches(s ?? "", @"\d+");
            try
            {
                if (n.Count == 0) return null;
                int a = int.Parse(n[0].Value);
                if (n.Count == 1)
                {
                    if (n[0].Value.Length == 8) return new DateTime(a / 10000, a / 100 % 100, a % 100);   // 20270315
                    if (n[0].Value.Length == 4 && a >= 1900) return new DateTime(a, 1, 1);
                    return null;
                }
                int b = int.Parse(n[1].Value);
                if (n.Count == 2)
                {
                    if (a >= 1900 || n[0].Value.Length == 4) return new DateTime(a, b, 1);           // 2027.3
                    return new DateTime(baseYear, a, b);                                             // 3/15
                }
                int c = int.Parse(n[2].Value);
                if (a < 100) a += 2000;
                return new DateTime(a, b, c);
            }
            catch { return null; }
        }

        void GoText()
        {
            var d = Parse(box.Text, year);
            if (d == null || d.Value.Year < 1900 || d.Value.Year > 2200) { msg = "날짜를 알아보지 못했습니다 · 예: 2027.3.15"; Invalidate(msgR); box.Focus(); return; }
            Done(d.Value);
        }

        void Done(DateTime d) { var g = go; Close(); g(d); }

        int HitAt(Point p)
        {
            for (int i = 0; i < 12; i++) if (monthR[i].Contains(p)) return i;
            if (prevR.Contains(p)) return -1; if (nextR.Contains(p)) return -2;
            if (prev10R.Contains(p)) return -3; if (next10R.Contains(p)) return -4;
            if (todayR.Contains(p)) return -5; if (goR.Contains(p)) return -6;
            return -100;
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            int h = HitAt(e.Location);
            if (h != hot) { hot = h; Cursor = h != -100 ? Cursors.Hand : Cursors.Default; Invalidate(); }
            base.OnMouseMove(e);
        }
        protected override void OnMouseLeave(EventArgs e) { if (hot != -100) { hot = -100; Invalidate(); } base.OnMouseLeave(e); }
        protected override void OnMouseWheel(MouseEventArgs e) { year += e.Delta > 0 ? -1 : 1; Invalidate(); base.OnMouseWheel(e); }

        protected override void OnMouseUp(MouseEventArgs e)
        {
            if (e.Button != MouseButtons.Left) return;
            int h = HitAt(e.Location);
            if (h >= 0) Done(new DateTime(year, h + 1, 1));
            else if (h == -1) { year--; Invalidate(); }
            else if (h == -2) { year++; Invalidate(); }
            else if (h == -3) { year -= 10; Invalidate(); }
            else if (h == -4) { year += 10; Invalidate(); }
            else if (h == -5) Done(DateTime.Today);
            else if (h == -6) GoText();
            base.OnMouseUp(e);
        }

        void Pill(Graphics g, Rectangle r, string t, Font f, bool hotOn, bool on, Color fore)
        {
            using (var p = Theme.Round(r, S(10)))
            {
                Color fill = on ? Theme.Cyan : hotOn ? Theme.Hex("1B3366") : Theme.Hex("0F1E42");
                using (var b = new SolidBrush(fill)) g.FillPath(b, p);
                if (!on) using (var pen = new Pen(hotOn ? Color.FromArgb(170, Theme.Cyan) : Theme.Line)) g.DrawPath(pen, p);
            }
            TextRenderer.DrawText(g, t, f, r, on ? Theme.Bg : fore, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
        }

        protected override void OnPaint(PaintEventArgs e)
        {
            var g = e.Graphics;
            g.SmoothingMode = SmoothingMode.AntiAlias;
            using (var pen = new Pen(Theme.Line)) g.DrawRectangle(pen, 0, 0, ClientSize.Width - 1, ClientSize.Height - 1);
            Pill(g, prev10R, "", fBtn, hot == -3, false, Theme.Muted);
            Pill(g, prevR, "", fBtn, hot == -1, false, Theme.Text);
            Pill(g, nextR, "", fBtn, hot == -2, false, Theme.Text);
            Pill(g, next10R, "", fBtn, hot == -4, false, Theme.Muted);
            float cw = Math.Max(1.6f, 1.8f * k);
            Theme.Chevron(g, prev10R, -1, Theme.Muted, cw, S(4), true);
            Theme.Chevron(g, prevR, -1, Theme.Text, cw, S(4));
            Theme.Chevron(g, nextR, 1, Theme.Text, cw, S(4));
            Theme.Chevron(g, next10R, 1, Theme.Muted, cw, S(4), true);
            var yr = Rectangle.FromLTRB(prevR.Right, prevR.Top - S(2), nextR.Left, prevR.Bottom);
            TextRenderer.DrawText(g, year + "년", fYear, yr, year == DateTime.Today.Year ? Theme.Cyan : Theme.Text, TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter);
            for (int i = 0; i < 12; i++)
            {
                bool on = year == cur.Year && i + 1 == cur.Month;
                bool today = year == DateTime.Today.Year && i + 1 == DateTime.Today.Month;
                Pill(g, monthR[i], (i + 1) + "월", fMonth, hot == i, on, today ? Theme.Cyan : Theme.Text);
            }
            TextRenderer.DrawText(g, "날짜로 바로 가기  (예: 2027.3.15 · 3/15)", fSmall, new Point(boxR.X, boxR.Y - S(20)), Theme.Muted);
            using (var p = Theme.Round(boxR, S(10)))
            {
                using (var b = new SolidBrush(Theme.Bg)) g.FillPath(b, p);
                using (var pen = new Pen(box.Focused ? Color.FromArgb(170, Theme.Cyan) : Theme.Line)) g.DrawPath(pen, p);
            }
            Pill(g, goR, "이동", fBtn, hot == -6, false, Theme.Cyan);
            if (msg != null) TextRenderer.DrawText(g, msg, fSmall, msgR, Theme.Orange, TextFormatFlags.VerticalCenter);
            Pill(g, todayR, "오늘로", fBtn, hot == -5, false, Theme.Muted);
        }

        protected override void OnShown(EventArgs e) { base.OnShown(e); box.GotFocus += (s, a) => Invalidate(boxR); box.LostFocus += (s, a) => Invalidate(boxR); }
    }
}
