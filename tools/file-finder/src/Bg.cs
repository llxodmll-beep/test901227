// 뒤에서 도는 일(목록 훑기 · 미리보기 · 새 판 확인 …)에서 난 오류가 프로그램 전체를 끄지 않게 감싼다(2026-12-23).
// .NET 은 화면 쪽이 아닌 스레드에서 오류가 그대로 올라오면 「확인」 뒤에 프로그램을 끈다 — 단추가 사라지던 원인.
using System;
using System.Threading;

namespace QuickFind
{
    public static class Bg
    {
        /// <summary>오류를 적어 둘 곳(TAE 업무 도구가 error.log 로 이어 줌)</summary>
        public static Action<string, Exception> Report;

        public static ThreadStart Safe(string name, ThreadStart body)
        {
            return () =>
            {
                try { body(); }
                catch (ThreadAbortException) { }
                catch (Exception ex) { Tell(name, ex); }
            };
        }

        public static TimerCallback Safe(string name, TimerCallback body)
        {
            return st =>
            {
                try { body(st); }
                catch (Exception ex) { Tell(name, ex); }
            };
        }

        public static void Tell(string name, Exception ex)
        {
            try { var r = Report; if (r != null) r(name, ex); } catch { }
        }
    }
}
