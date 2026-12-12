// 세 기능(파일 찾기 · 업무 달력 · 업무 길라잡이)을 한 프로그램 안에서 함께 돌린다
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
        public const string Version = "2.8";
        public static readonly string DataDir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TaeTools");
        const string RunKey = @"Software\Microsoft\Windows\CurrentVersion\Run";

        public readonly QF.Settings Cfg = new QF.Settings(Path.Combine(DataDir, "settings.ini"));
        public readonly QF.App Find;
        public readonly TP.App Plan;
        public readonly Dock Dock;
        public GuideStore Guide;
        GuideForm guideWin;
        readonly bool demo;
        readonly Control ui;

        public Host(bool demo, string query)
        {
            this.demo = demo;
            ui = new Control(); ui.CreateControl();
            Directory.CreateDirectory(DataDir);
            QF.App.Hosted = true; TP.App.Hosted = true;
            QF.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostAnchor = () => Dock.MainBounds;
            TP.App.HostChanged = () => { if (Dock != null) Dock.Render(); };
            Dock = new Dock(this);
            if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE") == "1")
            {
                QF.SearchForm.Trace = Dock.Trace;
                if (Environment.GetEnvironmentVariable("TAETOOLS_TRACE_NOOPEN") == "1") QF.SearchForm.OpenHook = p => Dock.Trace("fileopen " + p);
                GuideForm.Trace = Dock.Trace;
            }
            Find = new QF.App(query);
            Plan = new TP.App(demo);
            Find.Changed += () => Dock.Render();
            Dock.Show();
        }

        public bool Busy { get { return Find.Scanning; } }

        /// <summary>길라잡이 자료 자리: 설정(동기화 폴더)이 있으면 그곳, 없으면 이 PC</summary>
        public string GuideDir
        {
            get
            {
                if (demo) return Path.Combine(Path.GetTempPath(), "TaeToolsDemoGuide");
                string d = Cfg.Get("guideDir", "");
                return string.IsNullOrEmpty(d) ? Path.Combine(DataDir, "guide") : d;
            }
        }

        public GuideForm ShowGuide(string select = null)
        {
            if (Guide == null)
            {
                try { Guide = new GuideStore(GuideDir, GuideSeed.Make); }
                catch (Exception ex)
                {
                    MessageBox.Show("길라잡이 자료 폴더를 열지 못했습니다.\n" + GuideDir + "\n\n" + ex.Message + "\n\n이 PC 의 기본 폴더로 엽니다.", Title);
                    Cfg.Set("guideDir", "");
                    Guide = new GuideStore(Path.Combine(DataDir, "guide"), GuideSeed.Make);
                }
            }
            else Guide.ReloadIfChanged();
            if (guideWin == null || guideWin.IsDisposed) guideWin = new GuideForm(this, Guide);
            guideWin.ShowNear(Dock.MainBounds);
            if (select != null) guideWin.SelectTitle(select);
            return guideWin;
        }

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
            try { Find.Quit(); } catch { }
            try { Plan.Quit(); } catch { }
            try { Dock.Close(); } catch { }
            ExitThread();
        }
    }
}
