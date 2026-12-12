// 업무 길라잡이 — 가끔 하는 업무의 절차 · 복사 문구 · 서식 · 처리 기록을 한곳에
// 자료는 이 PC(또는 사용자가 고른 동기화 폴더)의 guide.json + files\ 에만 둔다. 인터넷으로 보내지 않는다.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Text;
using System.Web.Script.Serialization;

namespace TaeTools
{
    class GStep { public string Text { get; set; } public bool Done { get; set; } }
    class GBlock { public string Title { get; set; } public string Text { get; set; } }
    /// <summary>파일(files\ 안의 이름) 또는 링크(http…) · 바깥 파일 경로. Form = 서식(새로 만들기로 복사본을 엶)</summary>
    class GFile { public string Title { get; set; } public string Path { get; set; } public bool Form { get; set; } }
    class GLog { public string Date { get; set; } public string Text { get; set; } }
    /// <summary>기한: 「Label」 로부터 N 근무일(또는 달력일) 뒤 → 업무 달력에 Title 로</summary>
    class GDue { public string Label { get; set; } public int N { get; set; } public string Unit { get; set; } public string Title { get; set; } }

    class GItem
    {
        public string Id { get; set; }
        public string Title { get; set; }
        public string Cat { get; set; }
        public string Summary { get; set; }
        public string Tags { get; set; }
        public List<GStep> Steps { get; set; }
        public List<GBlock> Blocks { get; set; }
        public List<GFile> Files { get; set; }
        public string Source { get; set; }       // 근거 · 기준일
        public string Notes { get; set; }        // 내 메모(담당자 · 시스템 메뉴 경로 등)
        public List<GLog> Log { get; set; }
        public GDue Due { get; set; }
        public bool Pinned { get; set; }
        public string Updated { get; set; }
        public GItem()
        {
            Id = "g" + DateTime.Now.Ticks.ToString(CultureInfo.InvariantCulture);
            Title = ""; Cat = "기타"; Summary = ""; Tags = ""; Source = ""; Notes = "";
            Steps = new List<GStep>(); Blocks = new List<GBlock>(); Files = new List<GFile>(); Log = new List<GLog>();
        }
        public bool InProgress { get { return Steps != null && Steps.Any(s => s.Done) && Steps.Any(s => !s.Done); } }
        public int DoneCount { get { return Steps == null ? 0 : Steps.Count(s => s.Done); } }
        public string LastDone { get { return Log == null || Log.Count == 0 ? null : Log.Max(l => l.Date); } }
        /// <summary>찾기용 글 전체</summary>
        public string AllText()
        {
            var sb = new StringBuilder();
            sb.Append(Title).Append('\n').Append(Cat).Append('\n').Append(Summary).Append('\n').Append(Tags).Append('\n').Append(Notes).Append('\n').Append(Source).Append('\n');
            foreach (var s in Steps ?? new List<GStep>()) sb.Append(s.Text).Append('\n');
            foreach (var b in Blocks ?? new List<GBlock>()) sb.Append(b.Title).Append('\n').Append(b.Text).Append('\n');
            foreach (var f in Files ?? new List<GFile>()) sb.Append(f.Title).Append('\n');
            return sb.ToString();
        }
    }

    class GuideData { public int Ver { get; set; } public List<GItem> Items { get; set; } public GuideData() { Ver = 1; Items = new List<GItem>(); } }

    class GuideStore
    {
        public static readonly string[] Cats = { "복무 · 휴가", "청렴 · 신고", "회계 · 계약", "교육 운영", "문서 · 보고", "서식 모음", "기타" };
        public string Dir { get; private set; }
        public string FilesDir { get { return Path.Combine(Dir, "files"); } }
        string JsonPath { get { return Path.Combine(Dir, "guide.json"); } }
        public List<GItem> Items = new List<GItem>();
        public string LastError;
        DateTime loadedStamp;
        public event Action Changed;
        readonly Func<GuideData> seed;
        static readonly JavaScriptSerializer Json = new JavaScriptSerializer { MaxJsonLength = 64 * 1024 * 1024 };

        public GuideStore(string dir, Func<GuideData> seed) { this.seed = seed; Open(dir); }

        public void Open(string dir)
        {
            Dir = dir;
            Directory.CreateDirectory(Dir); Directory.CreateDirectory(FilesDir);
            if (!File.Exists(JsonPath) && seed != null)
            {
                var d = seed();
                foreach (var it in d.Items) Fix(it);
                Items = d.Items; Save();
                GuideSeed.ExtractFiles(FilesDir);
            }
            Load();
        }

        public void Load()
        {
            try
            {
                if (!File.Exists(JsonPath)) { Items = new List<GItem>(); return; }
                var d = Json.Deserialize<GuideData>(File.ReadAllText(JsonPath, Encoding.UTF8));
                Items = d != null && d.Items != null ? d.Items : new List<GItem>();
                foreach (var it in Items) Fix(it);
                loadedStamp = File.GetLastWriteTimeUtc(JsonPath);
                LastError = null;
            }
            catch (Exception ex) { LastError = "길라잡이 자료를 읽지 못했습니다: " + ex.Message; }
        }

        static void Fix(GItem it)
        {
            if (it.Steps == null) it.Steps = new List<GStep>();
            if (it.Blocks == null) it.Blocks = new List<GBlock>();
            if (it.Files == null) it.Files = new List<GFile>();
            if (it.Log == null) it.Log = new List<GLog>();
            if (string.IsNullOrEmpty(it.Id)) it.Id = "g" + Guid.NewGuid().ToString("N");
            if (it.Title == null) it.Title = ""; if (it.Cat == null) it.Cat = "기타";
            if (it.Summary == null) it.Summary = ""; if (it.Tags == null) it.Tags = "";
            if (it.Source == null) it.Source = ""; if (it.Notes == null) it.Notes = "";
        }

        /// <summary>다른 PC(동기화 폴더)에서 고쳤으면 다시 읽는다</summary>
        public bool ReloadIfChanged()
        {
            try
            {
                if (File.Exists(JsonPath) && File.GetLastWriteTimeUtc(JsonPath) != loadedStamp) { Load(); Fire(); return true; }
            }
            catch { }
            return false;
        }

        public bool Save()
        {
            try
            {
                Directory.CreateDirectory(Dir);
                var d = new GuideData { Items = Items };
                string tmp = JsonPath + ".tmp";
                File.WriteAllText(tmp, Json.Serialize(d), new UTF8Encoding(false));
                if (File.Exists(JsonPath)) File.Copy(JsonPath, Path.Combine(Dir, "guide.bak.json"), true);   // 바로 앞 판 하나는 남겨 둠
                if (File.Exists(JsonPath)) File.Delete(JsonPath);
                File.Move(tmp, JsonPath);
                loadedStamp = File.GetLastWriteTimeUtc(JsonPath);
                LastError = null;
                return true;
            }
            catch (Exception ex) { LastError = "저장하지 못했습니다: " + ex.Message; return false; }
        }

        public void Touch(GItem it) { it.Updated = DateTime.Now.ToString("yyyy-MM-dd HH:mm"); Save(); Fire(); }
        public void Fire() { var h = Changed; if (h != null) h(); }

        public void Remove(GItem it) { Items.Remove(it); Save(); Fire(); }

        /// <summary>파일을 files\ 로 복사해 넣고 그 이름을 돌려준다</summary>
        public string AddFile(string src)
        {
            Directory.CreateDirectory(FilesDir);
            string name = Path.GetFileName(src), dst = Path.Combine(FilesDir, name);
            int n = 2;
            while (File.Exists(dst))
            {
                if (SameFile(src, dst)) return name;
                name = Path.GetFileNameWithoutExtension(src) + " (" + n++ + ")" + Path.GetExtension(src);
                dst = Path.Combine(FilesDir, name);
            }
            File.Copy(src, dst);
            return name;
        }
        static bool SameFile(string a, string b)
        {
            try { var fa = new FileInfo(a); var fb = new FileInfo(b); if (fa.Length != fb.Length) return false; return File.ReadAllBytes(a).SequenceEqual(File.ReadAllBytes(b)); } catch { return false; }
        }

        public static bool IsLink(string p) { return p != null && (p.StartsWith("http://", StringComparison.OrdinalIgnoreCase) || p.StartsWith("https://", StringComparison.OrdinalIgnoreCase)); }

        /// <summary>파일의 실제 위치(files\ 안 이름이면 합치고, 바깥 경로 · 링크면 그대로)</summary>
        public string Resolve(GFile f)
        {
            if (f == null || string.IsNullOrEmpty(f.Path)) return null;
            if (IsLink(f.Path) || System.IO.Path.IsPathRooted(f.Path)) return f.Path;
            return System.IO.Path.Combine(FilesDir, f.Path);
        }

        /// <summary>서식으로 새 문서 만들기: 원본은 두고 작업 폴더에 「260312_제목.hwpx」로 복사</summary>
        public string MakeFromForm(GFile f, string workDir)
        {
            string src = Resolve(f);
            if (src == null || !File.Exists(src)) throw new FileNotFoundException("서식 파일이 없습니다.", src);
            Directory.CreateDirectory(workDir);
            string ext = System.IO.Path.GetExtension(src);
            string baseName = DateTime.Now.ToString("yyMMdd") + "_" + Safe(string.IsNullOrWhiteSpace(f.Title) ? System.IO.Path.GetFileNameWithoutExtension(src) : f.Title);
            string dst = System.IO.Path.Combine(workDir, baseName + ext);
            int n = 2;
            while (File.Exists(dst)) dst = System.IO.Path.Combine(workDir, baseName + " (" + n++ + ")" + ext);
            File.Copy(src, dst);
            try { File.SetAttributes(dst, File.GetAttributes(dst) & ~FileAttributes.ReadOnly); } catch { }
            return dst;
        }
        static string Safe(string s) { foreach (char c in System.IO.Path.GetInvalidFileNameChars()) s = s.Replace(c, ' '); return s.Trim(); }

        // ── 내보내기 · 가져오기(다른 PC 로 옮기기 · 백업) ─────────────
        public void Export(string zipPath)
        {
            Save();
            if (File.Exists(zipPath)) File.Delete(zipPath);
            using (var fs = File.Create(zipPath))
            using (var z = new ZipArchive(fs, ZipArchiveMode.Create))
            {
                Add(z, JsonPath, "guide.json");
                if (Directory.Exists(FilesDir))
                    foreach (var f in Directory.GetFiles(FilesDir)) Add(z, f, "files/" + System.IO.Path.GetFileName(f));
            }
        }
        static void Add(ZipArchive z, string file, string name)
        {
            var e = z.CreateEntry(name, CompressionLevel.Optimal);
            using (var w = e.Open()) using (var r = File.OpenRead(file)) r.CopyTo(w);
        }

        /// <summary>가져오기: 같은 업무(Id)는 더 최근에 고친 쪽을, 없는 업무는 더한다. 파일은 없는 것만 넣는다.</summary>
        public int Import(string zipPath)
        {
            int added = 0;
            using (var z = ZipFile.OpenRead(zipPath))
            {
                var je = z.GetEntry("guide.json");
                if (je == null) throw new InvalidDataException("길라잡이 내보내기 파일이 아닙니다.");
                GuideData d;
                using (var r = new StreamReader(je.Open(), Encoding.UTF8)) d = Json.Deserialize<GuideData>(r.ReadToEnd());
                foreach (var e in z.Entries)
                {
                    if (!e.FullName.StartsWith("files/") || e.Name == "") continue;
                    string dst = System.IO.Path.Combine(FilesDir, e.Name);
                    if (!File.Exists(dst)) using (var w = File.Create(dst)) using (var r = e.Open()) r.CopyTo(w);
                }
                foreach (var it in d.Items ?? new List<GItem>())
                {
                    Fix(it);
                    var mine = Items.FirstOrDefault(x => x.Id == it.Id);
                    if (mine == null) { Items.Add(it); added++; }
                    else if (string.CompareOrdinal(it.Updated ?? "", mine.Updated ?? "") > 0) { Items[Items.IndexOf(mine)] = it; added++; }
                }
            }
            Save(); Fire();
            return added;
        }
    }
}
