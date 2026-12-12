// 구글 캘린더 연결 안내 창: ① 코드 복사 → ② 구글에 붙여 넣고 배포 → ③ 주소 붙여 넣기 → 연결 시험
using System;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace TaePlan
{
    class SetupForm : Form
    {
        readonly App app;
        readonly float k;
        readonly TextBox url = new TextBox();
        readonly Label result = new Label();
        readonly Button test;
        public bool Saved;

        int S(float v) { return (int)Math.Round(v * k); }

        public SetupForm(App app, float scale)
        {
            this.app = app; k = scale;
            Text = "구글 캘린더 연결";
            Font = new Font("Malgun Gothic", 10f);
            BackColor = Theme.Bg; ForeColor = Theme.Text;
            FormBorderStyle = FormBorderStyle.FixedDialog; MaximizeBox = false; MinimizeBox = false;
            StartPosition = FormStartPosition.CenterScreen;
            ClientSize = new Size(S(680), S(640));
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); } catch { }

            int x = S(28), w = ClientSize.Width - S(56), y = S(22);
            var h = new Label { Text = "휴대폰 · 네이버 · 이 PC 가 같은 일정을 보도록 구글 캘린더에 연결합니다", Font = new Font("Malgun Gothic", 12f, FontStyle.Bold), ForeColor = Theme.Text, AutoSize = false, Location = new Point(x, y), Size = new Size(w, S(30)) };
            Controls.Add(h); y += S(40);

            y = Step(x, y, w, "1", "연결 코드를 복사합니다.", "이 코드는 내 구글 계정 안에서만 돌며, 내 캘린더만 읽고 씁니다.",
                Btn("코드 복사", Theme.Orange, Theme.Bg2, (s, e) => { Clipboard.SetText(app.ScriptCode()); Flash((Button)s, "복사됨 ✓"); }));
            y = Step(x, y, w, "2", "구글 Apps Script 를 열고 붙여 넣습니다.",
                "[새 프로젝트 열기] → 이미 있는 글을 모두 지우고(Ctrl+A) 붙여넣기(Ctrl+V) → 💾 저장",
                Btn("새 프로젝트 열기", Theme.Surface, Theme.Text, (s, e) => Open("https://script.google.com/home/projects/create")));
            y = Step(x, y, w, "3", "웹 앱으로 배포합니다.",
                "오른쪽 위 [배포] → [새 배포] → 톱니(⚙) → [웹 앱]\n· 다음 사용자 인증 정보로 실행: 나\n· 액세스 권한이 있는 사용자: 모든 사용자\n→ [배포] → [액세스 승인] → 내 계정 → [고급] → [… (안전하지 않음)으로 이동] → [허용]", null);
            y = Step(x, y, w, "4", "「웹 앱 URL」을 복사해 아래에 붙여 넣고 [연결 시험]을 누릅니다.", null, null);

            url.Location = new Point(x + S(40), y); url.Width = w - S(40) - S(120);
            url.BackColor = Theme.Surface; url.ForeColor = Theme.Text; url.BorderStyle = BorderStyle.FixedSingle;
            url.Text = app.Cfg.Get("url", "");
            Controls.Add(url);
            test = Btn("연결 시험", Theme.Cyan, Theme.Bg2, (s, e) => Test());
            test.Location = new Point(url.Right + S(10), y - S(4));
            Controls.Add(test);
            y += S(40);
            result.Location = new Point(x + S(40), y); result.Size = new Size(w - S(40), S(48)); result.ForeColor = Theme.Muted;
            Controls.Add(result);
            y += S(56);

            // 다른 PC
            var line = new Panel { BackColor = Theme.Line, Location = new Point(x, y), Size = new Size(w, 1) };
            Controls.Add(line); y += S(14);
            Controls.Add(new Label { Text = "다른 PC(노트북 ↔ 업무 PC)에서 쓰기", Font = new Font("Malgun Gothic", 10.5f, FontStyle.Bold), AutoSize = true, Location = new Point(x, y) });
            y += S(28);
            Controls.Add(new Label { Text = "연결된 PC 에서 [다른 PC 용 연결 정보 복사] → 카톡 '나와의 채팅' 등으로 보내기 →\n다른 PC 에서 이 창을 열고 위 4번 칸에 붙여 넣은 뒤 [연결 시험]. (1~3번은 다시 할 필요 없음)", ForeColor = Theme.Muted, AutoSize = false, Location = new Point(x, y), Size = new Size(w, S(44)) });
            y += S(50);
            var share = Btn("다른 PC 용 연결 정보 복사", Theme.Surface, Theme.Text, (s, e) =>
            {
                if (!app.Connected) { MessageBox.Show("먼저 이 PC 를 연결해 주세요.", Text); return; }
                Clipboard.SetText(App.ShareCode(app.Cfg.Get("url", ""), app.Cfg.Get("token", "")));
                Flash((Button)s, "복사됨 ✓ (다른 사람에게 보내지 마세요)");
            });
            share.Width = S(330); share.Location = new Point(x, y);
            Controls.Add(share);

            var close = Btn("닫기", Theme.Surface, Theme.Text, (s, e) => Close());
            close.Location = new Point(ClientSize.Width - S(28) - close.Width, y);
            Controls.Add(close);
            ClientSize = new Size(ClientSize.Width, y + close.Height + S(24));
        }

        protected override void OnHandleCreated(EventArgs e) { base.OnHandleCreated(e); Theme.DarkFrame(Handle); }

        int Step(int x, int y, int w, string n, string title, string desc, Button btn)
        {
            var num = new Label { Text = n, Font = new Font("Segoe UI Semibold", 11f), ForeColor = Theme.Bg2, BackColor = Theme.Cyan, TextAlign = ContentAlignment.MiddleCenter, Location = new Point(x, y), Size = new Size(S(28), S(28)) };
            Controls.Add(num);
            Controls.Add(new Label { Text = title, Font = new Font("Malgun Gothic", 10.5f, FontStyle.Bold), AutoSize = false, Location = new Point(x + S(40), y + S(3)), Size = new Size(w - S(40) - (btn != null ? S(170) : 0), S(24)) });
            int yy = y + S(30);
            if (btn != null) { btn.Width = S(160); btn.Location = new Point(x + w - btn.Width, y - S(2)); Controls.Add(btn); }
            if (desc != null)
            {
                int lines = desc.Split('\n').Length;
                int hh = S(22) * lines + S(4);
                Controls.Add(new Label { Text = desc, ForeColor = Theme.Muted, AutoSize = false, Location = new Point(x + S(40), yy), Size = new Size(w - S(40), hh) });
                yy += hh;
            }
            return yy + S(14);
        }

        Button Btn(string t, Color bg, Color fg, EventHandler click)
        {
            var b = new Button { Text = t, FlatStyle = FlatStyle.Flat, BackColor = bg, ForeColor = fg, Size = new Size(S(110), S(34)), Cursor = Cursors.Hand };
            b.FlatAppearance.BorderColor = Theme.Line;
            b.FlatAppearance.BorderSize = bg == Theme.Surface ? 1 : 0;
            b.Font = new Font("Malgun Gothic", 9.5f, FontStyle.Bold);
            if (click != null) b.Click += click;
            return b;
        }

        static void Flash(Button b, string t)
        {
            string old = b.Text; b.Text = t;
            var tm = new Timer { Interval = 2000 };
            tm.Tick += (s, e) => { b.Text = old; tm.Dispose(); };
            tm.Start();
        }

        static void Open(string u) { try { Process.Start(new ProcessStartInfo(u) { UseShellExecute = true }); } catch { } }

        void Test()
        {
            string u = url.Text.Trim(), token = app.Cfg.Get("token", "");
            string su, st;
            if (App.TryShareCode(u, out su, out st)) { u = su; token = st; url.Text = su; }
            if (!u.StartsWith("https://script.google.com/") || !u.Contains("/exec"))
            {
                result.ForeColor = Theme.Orange;
                result.Text = "주소가 맞지 않습니다. 「https://script.google.com/macros/s/…/exec」 모양의 웹 앱 URL 을 붙여 넣어 주세요.";
                return;
            }
            result.ForeColor = Theme.Muted; result.Text = "구글에 묻는 중…";
            test.Enabled = false;
            var g = new Gas { Url = u, Token = token };
            Task.Factory.StartNew(() => g.Call("ping", null)).ContinueWith(t =>
            {
                test.Enabled = true;
                if (t.IsFaulted)
                {
                    result.ForeColor = Theme.Orange;
                    result.Text = "연결하지 못했습니다: " + t.Exception.GetBaseException().Message;
                    return;
                }
                var d = t.Result as System.Collections.Generic.Dictionary<string, object>;
                string cal = d != null && d.ContainsKey("cal") ? Convert.ToString(d["cal"]) : "";
                app.Connect(u, token);
                Saved = true;
                result.ForeColor = Theme.Cyan;
                result.Text = "연결됐습니다 ✓  캘린더: " + cal + "\n이제 창을 닫고 달력을 쓰시면 됩니다.";
            }, TaskScheduler.FromCurrentSynchronizationContext());
        }
    }
}
