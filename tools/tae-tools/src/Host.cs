// 두 기능(파일 찾기 · 업무 달력)을 한 프로그램 안에서 함께 돌린다
using System;
using System.IO;
using System.Windows.Forms;
using Microsoft.Win32;
using QF = QuickFind;
using TP = TaePlan;

namespace TaeTools
{
    class Host : ApplicationContext
    {
        public const string Title = "TAE 업무 도구";
        public const string Version = "2.4";
        public static readonly string DataDir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TaeTools");
        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";

        public readonly QF.Settings Cfg = new QF.Settings(Path.Combine(DataDir, "settings.ini"));
        public readonly QF.App Find;
        public readonly TP.App Plan;
        public readonly Dock Dock;
        readonly Control ui;

        public Host(bool demo, string query)
        {
            ui = new Control(); ui.CreateControl();
            Directory.CreateDirectory(DataDir);
            QF.App.Hosted = true; TP.App.Hosted = true;
            QF.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostChanged = () => { if (Dock != null) Dock.Render(); };
            Dock = new Dock(this);
            Find = new QF.App(query);
            Plan = new TP.App(demo);
            Find.Changed += () => Dock.Render();
            Snips = new SnipStore(Path.Combine(DataDir, "snippets.json"));
            Holidays.Extra = d =>
            {
                // 표에 없는 해만 구글 공휴일을 쓴다(구글 휴일 달력에는 어버이날 같은 기념일도 섞여 있다)
                if (Holidays.KnownYears.Contains(d.Year)) return null;
                foreach (var e in Plan.Store.Events)
                    if (e.Holiday && e.OnDay(d) && !System.Text.RegularExpressions.Regex.IsMatch(e.Title ?? "", "어버이|스승|식목|국군|발렌타인|화이트|빼빼로|동지|한식|단오|칠석|정월|이브|전날(?!.*연휴)|기념일"))
                        return e.Title;
                return null;
            };
            Paster.Start();
            Dock.Show();
        }

        public readonly SnipStore Snips;
        SnipForm snipForm; CheckForm checkForm; DeadlineForm dueForm;
        public SnipForm SnipWin { get { if (snipForm == null || snipForm.IsDisposed) snipForm = new SnipForm(Snips); return snipForm; } }
        public CheckForm CheckWin { get { if (checkForm == null || checkForm.IsDisposed) checkForm = new CheckForm(); return checkForm; } }
        public DeadlineForm DueWin { get { if (dueForm == null || dueForm.IsDisposed) dueForm = new DeadlineForm(this); return dueForm; } }
        public void ShowSnip() { SnipWin.Open(Dock.MainBounds); }
        /// <summary>단축키로 열면 복사해 둔 글이 있을 때 바로 점검(한글에서 Ctrl+A · Ctrl+C → Ctrl+Alt+K)</summary>
        public void ShowCheck(bool fromHotkey)
        {
            var f = CheckWin;
            f.Open(Dock.MainBounds);
            if (fromHotkey && !string.IsNullOrWhiteSpace(Paster.GetClipText()) && Paster.GetClipText().Length > 40) f.CheckClipboard();
        }
        public void ShowDue() { DueWin.Open(Dock.MainBounds); }

        public bool Busy { get { return Find.Scanning; } }

        public void Post(Action a) { try { if (ui.IsHandleCreated) ui.BeginInvoke(a); } catch { } }

        public bool AutoStart
        {
            get { try { using (var k = Registry.CurrentUser.OpenSubKey(RunKey)) return k != null && k.GetValue("TaeTools") != null; } catch { return false; } }
            set
            {
                try
                {
                    using (var k = Registry.CurrentUser.CreateSubKey(RunKey))
                        if (value) k.SetValue("TaeTools", "\"" + Application.ExecutablePath + "\""); else k.DeleteValue("TaeTools", false);
                }
                catch (Exception ex) { MessageBox.Show("자동 실행 설정을 바꾸지 못했습니다.\n" + ex.Message, Title); }
            }
        }

        public void Quit()
        {
            try { Snips.Save(); } catch { }
            try { Find.Quit(); } catch { }
            try { Plan.Quit(); } catch { }
            try { Dock.Close(); } catch { }
            ExitThread();
        }
    }
}
