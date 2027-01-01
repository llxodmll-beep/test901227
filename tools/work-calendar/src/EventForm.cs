// 일정 넣기 · 고치기 창
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Globalization;
using System.Linq;
using System.Windows.Forms;

namespace TaePlan
{
    class EventForm : Form
    {
        public Ev Result;
        public string Repeat;            // null · weekly · monthly
        public bool DeleteThis, DeleteAll;
        readonly Ev src;
        readonly float k;
        readonly TextBox title = new TextBox(), loc = new TextBox(), memo = new TextBox();
        readonly DateTimePicker d1 = new DateTimePicker(), d2 = new DateTimePicker();
        readonly Label lunarHint = new Label();
        readonly ComboBox t1 = new ComboBox(), t2 = new ComboBox(), repeat = new ComboBox();
        readonly CheckBox allDay = new CheckBox(), done = new CheckBox();
        readonly List<Chip> chips = new List<Chip>();
        int cat;

        int S(float v) { return (int)Math.Round(v * k); }

        public EventForm(Ev e, float scale)
        {
            src = e; k = scale;
            bool isNew = e.Id == null;
            Text = isNew ? "새 일정" : (e.Editable ? "일정 고치기" : "일정 보기");
            Font = new Font("Malgun Gothic", 10f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false; MinimizeBox = false; ShowInTaskbar = false;
            StartPosition = FormStartPosition.CenterParent;
            KeyPreview = true;
            ClientSize = new Size(S(520), S(isNew ? 520 : 500));
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }

            int x = S(24), w = ClientSize.Width - S(48), y = S(20);
            Func<string, int, Label> label = (s, yy) =>
            {
                var l = new Label { Text = s, ForeColor = Theme.Muted, AutoSize = false, Location = new Point(x, yy), Size = new Size(S(70), S(28)), TextAlign = ContentAlignment.MiddleLeft };
                Controls.Add(l); return l;
            };
            Action<TextBox> style = tb => { tb.BackColor = Theme.Surface; tb.ForeColor = Theme.Text; tb.BorderStyle = BorderStyle.FixedSingle; };

            title.Font = new Font("Malgun Gothic", 13f);
            style(title);
            title.Location = new Point(x, y); title.Width = w;
            title.Text = e.CleanTitle;
            Controls.Add(title);
            y += title.Height + S(16);

            // 날짜 · 시간
            label("날짜", y);
            foreach (var dp in new[] { d1, d2 })
            {
                dp.Format = DateTimePickerFormat.Custom;
                dp.CustomFormat = "yyyy-MM-dd (ddd)";
                dp.Width = S(150);
            }
            d1.Location = new Point(x + S(76), y); d1.Value = e.Start.Date;
            var tilde = new Label { Text = "~", ForeColor = Theme.Muted, AutoSize = true, Location = new Point(x + S(232), y + S(4)) };
            d2.Location = new Point(x + S(252), y);
            d2.Value = e.AllDay ? e.End.Date.AddDays(-1) : e.End.Date;
            if (d2.Value < d1.Value) d2.Value = d1.Value;
            Controls.Add(d1); Controls.Add(tilde); Controls.Add(d2);
            y += S(36);

            label("시간", y);
            for (int i = 0; i < 48; i++) { string s = (i / 2).ToString("00") + ":" + (i % 2 == 0 ? "00" : "30"); t1.Items.Add(s); t2.Items.Add(s); }
            foreach (var cb in new[] { t1, t2 })
            {
                cb.DropDownStyle = ComboBoxStyle.DropDown; cb.Width = S(90); cb.MaxDropDownItems = 12;
                cb.BackColor = Theme.Surface; cb.ForeColor = Theme.Text; cb.FlatStyle = FlatStyle.Flat;
            }
            t1.Location = new Point(x + S(76), y); t2.Location = new Point(x + S(186), y);
            var tl2 = new Label { Text = "~", ForeColor = Theme.Muted, AutoSize = true, Location = new Point(x + S(170), y + S(4)) };
            DateTime st = e.AllDay ? e.Start.Date.AddHours(9) : e.Start, en = e.AllDay ? e.Start.Date.AddHours(10) : e.End;
            t1.Text = st.ToString("HH:mm"); t2.Text = en.ToString("HH:mm");
            allDay.Text = "하루 종일"; allDay.ForeColor = Theme.Text; allDay.AutoSize = true; allDay.Location = new Point(x + S(300), y + S(3));
            allDay.Checked = e.AllDay;
            allDay.CheckedChanged += (s, a) => SyncTime();
            t1.TextChanged += (s, a) =>
            {
                // 시작을 바꾸면 끝도 같은 길이만큼 따라감
                DateTime a1, a2, b2;
                if (TryTime(t1.Text, out a1) && TryTime(lastT1, out a2) && TryTime(t2.Text, out b2) && t1.Focused)
                    t2.Text = b2.Add(a1 - a2).ToString("HH:mm");
                lastT1 = t1.Text;
            };
            lastT1 = t1.Text;
            Controls.Add(t1); Controls.Add(tl2); Controls.Add(t2); Controls.Add(allDay);
            y += S(40);

            // 분류
            label("분류", y);
            cat = Cat.Of(e);
            int cx = x + S(76);
            var cf = new Font("Malgun Gothic", 9.5f);
            for (int i = 0; i < Cat.Names.Length; i++)
            {
                var c = new Chip(Cat.Names[i]) { Font = cf, Tag = i, Dot = Cat.ColorOfCat(i) };
                c.Size = c.Measure(); c.Width += S(12);
                if (cx + c.Width > x + w) { cx = x + S(76); y += c.Height + S(6); }
                c.Location = new Point(cx, y + S(2));
                c.Click += (s, a) => { cat = (int)((Chip)s).Tag; foreach (var cc in chips) { cc.On = (int)cc.Tag == cat; cc.Invalidate(); } };
                c.On = i == cat;
                chips.Add(c); Controls.Add(c);
                cx += c.Width + S(6);
            }
            y += S(40);

            label("장소", y);
            style(loc); loc.Location = new Point(x + S(76), y); loc.Width = w - S(76); loc.Text = e.Loc;
            Controls.Add(loc);
            y += S(38);

            label("메모", y);
            style(memo); memo.Multiline = true; memo.ScrollBars = ScrollBars.Vertical;
            memo.Location = new Point(x + S(76), y); memo.Size = new Size(w - S(76), S(90)); memo.Text = (e.Desc ?? "").Replace("\n", "\r\n").Replace("\r\r", "\r");
            Controls.Add(memo);
            y += S(102);

            if (isNew)
            {
                label("반복", y);
                repeat.DropDownStyle = ComboBoxStyle.DropDownList;
                repeat.Items.AddRange(new object[] { "반복 안 함", "매주 같은 요일", "매월 같은 날", "매년 음력 같은 날" });
                repeat.SelectedIndex = 0; repeat.Width = S(160); repeat.Location = new Point(x + S(76), y);
                repeat.BackColor = Theme.Surface; repeat.ForeColor = Theme.Text; repeat.FlatStyle = FlatStyle.Flat;
                Controls.Add(repeat);
                // 음력: 고른 날짜의 음력과 넣을 해를 바로 보여 줌
                lunarHint.ForeColor = Theme.Muted; lunarHint.AutoSize = true; lunarHint.Location = new Point(repeat.Right + S(12), y + S(4));
                Controls.Add(lunarHint);
                Action hint = () =>
                {
                    var l = Lunar.Of(d1.Value.Date);
                    if (repeat.SelectedIndex != 3) { lunarHint.Text = l == null ? "" : Lunar.Label(l.Value); lunarHint.ForeColor = Theme.Dim; return; }
                    var ser = Lunar.Series(new Ev { Start = d1.Value.Date, End = d1.Value.Date.AddDays(1) }, Lunar.Years);
                    lunarHint.ForeColor = Theme.Cyan;
                    lunarHint.Text = l == null || ser.Count == 0 ? "음력으로 바꿀 수 없는 날짜" : Lunar.Label(l.Value) + " · " + ser[0].Start.Year + "~" + ser[ser.Count - 1].Start.Year + "년 " + ser.Count + "건";
                };
                repeat.SelectedIndexChanged += (s2, e2) => { hint(); DemoTrace.T("lunarhint " + repeat.SelectedIndex + " " + lunarHint.Text); };
                Shown += (s2, e2) => { if (DemoTrace.On) { var rr = repeat.RectangleToScreen(repeat.ClientRectangle); DemoTrace.T("formgeo repeat=" + rr.X + "," + rr.Y + "," + rr.Width + "," + rr.Height); } };
                d1.ValueChanged += (s2, e2) => hint();
                hint();
                y += S(40);
            }
            else
            {
                done.Text = "끝낸 일로 표시 (제목 앞에 ✓)"; done.ForeColor = Theme.Text; done.AutoSize = true;
                done.Location = new Point(x + S(76), y); done.Checked = e.Done;
                Controls.Add(done);
                string info = (e.Series ? "반복 일정 · " : Lunar.IsSeries(e.Desc) ? Lunar.MarkerOf(e.Desc).Replace("음력 반복: ", "") + " · " : "") + (string.IsNullOrEmpty(e.CalName) ? "" : e.CalName);
                if (info != "")
                    Controls.Add(new Label { Text = info, ForeColor = Theme.Dim, AutoSize = true, Location = new Point(x + S(330), y + S(3)) });
                y += S(40);
            }

            // 단추
            var save = Btn("저장", Theme.Cyan, Theme.Bg2);
            var cancel = Btn("닫기", Theme.Surface, Theme.Text);
            save.Location = new Point(ClientSize.Width - S(24) - save.Width, ClientSize.Height - S(20) - save.Height);
            cancel.Location = new Point(save.Left - S(10) - cancel.Width, save.Top);
            save.Click += (s, a) => DoSave();
            cancel.Click += (s, a) => { DialogResult = DialogResult.Cancel; Close(); };
            Controls.Add(save); Controls.Add(cancel);
            AcceptButton = null; CancelButton = cancel;
            if (!isNew && e.Editable)
            {
                var del = Btn("삭제", Theme.Hex("3A1820"), Theme.Hex("FF8A8A"));
                del.Location = new Point(S(24), save.Top);
                del.Click += (s, a) => DoDelete();
                Controls.Add(del);
            }
            if (!e.Editable)
            {
                save.Enabled = false;
                foreach (Control c in Controls) if (c is TextBox) ((TextBox)c).ReadOnly = true;
                Controls.Add(new Label { Text = e.Holiday ? "공휴일은 고칠 수 없습니다" : "이 캘린더는 고칠 수 없습니다", ForeColor = Theme.Dim, AutoSize = true, Location = new Point(S(24), save.Top + S(8)) });
            }
            SyncTime();
            ClientSize = new Size(ClientSize.Width, Math.Max(ClientSize.Height, y + S(70)));
            save.Top = cancel.Top = ClientSize.Height - S(20) - save.Height;
            foreach (Control c in Controls) if (c is Button && c.Text == "삭제") c.Top = save.Top;
        }
        string lastT1;

        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }
        protected override void OnShown(EventArgs e) { base.OnShown(e); title.Focus(); title.SelectionStart = title.Text.Length; }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == (Keys.Control | Keys.Enter) || keyData == (Keys.Control | Keys.S)) { DoSave(); return true; }
            if (keyData == Keys.Enter && ActiveControl == title) { DoSave(); return true; }
            return base.ProcessCmdKey(ref msg, keyData);
        }

        Button Btn(string t, Color bg, Color fg)
        {
            var b = new Button { Text = t, FlatStyle = FlatStyle.Flat, BackColor = bg, ForeColor = fg, Size = new Size(S(96), S(38)), Cursor = Cursors.Hand };
            b.FlatAppearance.BorderColor = Theme.Line;
            b.FlatAppearance.BorderSize = bg == Theme.Surface ? 1 : 0;
            b.Font = new Font("Malgun Gothic", 10f, FontStyle.Bold);
            return b;
        }

        void SyncTime() { t1.Enabled = t2.Enabled = !allDay.Checked; }

        static bool TryTime(string s, out DateTime t)
        {
            return DateTime.TryParseExact((s ?? "").Trim(), new[] { "H:mm", "HH:mm", "H", "HHmm" }, CultureInfo.InvariantCulture, DateTimeStyles.None, out t);
        }

        void DoSave()
        {
            if (!src.Editable) return;
            string tt = title.Text.Trim();
            if (tt == "") { title.Focus(); return; }
            var e = src.Clone();
            e.Title = (done.Checked ? "✓ " : "") + tt;
            e.Loc = loc.Text.Trim(); e.Desc = memo.Text.Replace("\r\n", "\n");
            e.Color = Cat.GColor[cat];
            e.AllDay = allDay.Checked;
            DateTime a = d1.Value.Date, b = d2.Value.Date;
            if (b < a) b = a;
            if (e.AllDay) { e.Start = a; e.End = b.AddDays(1); }
            else
            {
                DateTime ta, tb;
                if (!TryTime(t1.Text, out ta)) { t1.Focus(); return; }
                if (!TryTime(t2.Text, out tb)) { t2.Focus(); return; }
                e.Start = a.Add(ta.TimeOfDay); e.End = b.Add(tb.TimeOfDay);
                if (e.End <= e.Start) e.End = e.Start.AddHours(1);
            }
            if (src.Id == null && repeat.SelectedIndex > 0) Repeat = repeat.SelectedIndex == 1 ? "weekly" : repeat.SelectedIndex == 2 ? "monthly" : "lunar";
            Result = e;
            DialogResult = DialogResult.OK;
            Close();
        }

        void DoDelete()
        {
            if (!src.Series && Lunar.IsSeries(src.Desc))
            {
                var r = MessageBox.Show("매년 음력으로 넣은 일정입니다(" + Lunar.MarkerOf(src.Desc).Replace("음력 반복: ", "") + ").\n\n[예] 이 해 것만 지우기\n[아니요] 해마다 넣은 것 모두 지우기", "삭제", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (r == DialogResult.Cancel) return;
                if (r == DialogResult.Yes) DeleteThis = true; else DeleteAll = true;
            }
            else if (src.Series)
            {
                var r = MessageBox.Show("반복 일정입니다.\n\n[예] 이 날 것만 지우기\n[아니요] 반복 전체 지우기", "삭제", MessageBoxButtons.YesNoCancel, MessageBoxIcon.Question);
                if (r == DialogResult.Cancel) return;
                if (r == DialogResult.Yes) DeleteThis = true; else DeleteAll = true;
            }
            else
            {
                if (MessageBox.Show("「" + src.CleanTitle + "」 일정을 지울까요?\n휴대폰 · 네이버 캘린더에서도 지워집니다.", "삭제", MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
                DeleteThis = true;
            }
            DialogResult = DialogResult.Abort;
            Close();
        }
    }
}
