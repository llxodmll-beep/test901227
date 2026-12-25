#!/usr/bin/env python3
# 레퍼런스 024 · 잠깐 뜨는 알림과 아래 판 — 2026-12-25 (UI · UX 레퍼런스 교안 3회차 · 갈래 U3 상태 보여 주기 + U6 휴대폰 · 사용자 지시 「다음 회차는 바텀시트 · 토스트 · 스낵바」)
# 자료(2026-12-25 원문 읽음): KRDS 토스트 · 스낵바 · 바텀시트 · 모달 / Apple HIG Sheets · Alerts / Android Snackbar · Bottom sheets.
# 018(넓은 화면 길 찾기) · 021(휴대폰 탭 막대 · 뒤로 가기)과 겹치지 않게 「알리는 방법 네 가지」만. 견본은 모두 도형으로 직접 그림.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("024", "레퍼런스 024 · 잠깐 뜨는 알림과 아래 판 — 토스트 · 스낵바 · 바텀시트를 가르는 기준",
         "정부 디자인 시스템(KRDS) · Apple · Android 공식 안내서로 본 알림의 세기 네 단계 — 한 줄, 한 문장 + 단추 하나, 아래 판, 모달", "레퍼런스 024 · 잠깐 뜨는 알림과 아래 판")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; DIM = "#5B6577"; TOAST = "#22304A"
SRC = "[출처] KRDS(한국 디자인 시스템, krds.go.kr) 토스트 · 스낵바 · 바텀시트 · 모달 / Apple Human Interface Guidelines 「Sheets」 · 「Alerts」 / Android 개발자 문서 「Snackbar」 · 「Bottom sheets」 — 모두 2026-12-25 원문을 읽고 기준만 옮김(문장은 새로 씀)."
SCOPE = "[확인 범위] 기준은 위 원문. 견본 그림 · 예시 문구 · 「시킬 말」 · 우리 자료 풀이는 이 교안에서 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."
TABS5 = ["홈", "교육", "일정", "알림", "전체"]


def bars(p, x, y, w, n, gap=34, h=14, c=GRY2, **kw):
    ws = [1.0, 0.86, 0.94, 0.62, 0.9, 0.7, 0.8]
    return [S(p, x, y + i * gap, round(w * ws[i % 7]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


def panel(p, when, avoid, say):
    x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나", fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때", fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말", fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4),
            T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]


def tabbar(p, x, y, w, items, sel=0, h=84, badge=None, **kw):
    """아래 탭 막대 — 고른 칸은 채운 아이콘 + 위 표시 줄 + 굵은 이름"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x, y, w, h, WHITE, shape="rect", radius=0, **o), S(p, x, y, w, 2, GRY2, shape="rect", radius=0, **o)]
    cw = w / len(items)
    for k, t in enumerate(items):
        cx = round(x + k * cw); on = k == sel
        ix = round(cx + cw / 2 - 13)
        if on: els.append(S(p, round(cx + cw / 2 - 22), y, 44, 5, ORG, shape="rect", radius=2, **o))
        els.append(S(p, ix, y + 12, 26, 26, NAVY if on else WHITE, radius=7, stroke=NAVY if on else MUT, sw=3, **o))
        els.append(T(p, cx, y + 42, round(cw), 36, t, fs=24, color=NAVY if on else MUT, weight=900 if on else 500, align="center", lh=1.2, **o))
        if badge == k: els.append(S(p, ix + 18, y + 6, 16, 16, RED, shape="round", radius=8, **o))
    return els


def phone(p, x, y, h=506, w=360, title=None, back=False, tabs=None, sel=0, lines=5, close=False, badge=None, **kw):
    """휴대폰 견본 — 머리줄(뒤로 + 제목) · 본문 자리 · 아래 탭 막대"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x - 6, y - 6, w + 12, h + 12, NAVY, radius=34, **o), S(p, x, y, w, h, WHITE, radius=28, **o)]
    cy = y + 24
    if title:
        if back: els.append(T(p, x + 10, y + 16, 50, 56, "‹", fs=44, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, **o))
        els.append(T(p, x + (62 if back else 22), y + 16, w - 130, 56, title, fs=28, color=NAVY, weight=900, valign="middle", lh=1.0, **o))
        if close: els.append(T(p, x + w - 64, y + 16, 50, 56, "×", fs=38, color=NAVY, weight=700, align="center", valign="middle", lh=1.0, **o))
        els.append(S(p, x, y + 76, w, 2, GRY2, shape="rect", radius=0, **o)); cy = y + 100
    els += bars(p, x + 22, cy, w - 44, lines, gap=36, h=14, **o)
    if tabs: els += tabbar(p, x, y + h - 96, w, tabs, sel=sel, badge=badge, **kw) + [S(p, x + w // 2 - 50, y + h - 12, 100, 5, GRY, shape="rect", radius=3, **o)]
    return els


def cap(p, x, y, w, txt, ok=None, **kw):
    """견본 위 설명 — ok True = 좋은 예, False = 나쁜 예"""
    c = NAVY if ok is None else ("#1E6B4A" if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)


def num(p, x, y, n, txt, w=380, **kw):
    o = dict(step=1, anim="pop", dur=0.4); o.update(kw)
    return [T(p, x, y, 110, 56, n, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, **o),
            T(p, x + 122, y, w, 56, txt, fs=25, color=NAVY, weight=800, valign="middle", lh=1.2, **o)]


def toast(p, x, y, w, txt, **kw):
    """토스트 — 한 줄, 단추 없음"""
    o = dict(anim="rise", dur=0.4); o.update(kw)
    return [T(p, x, y, w, 52, txt, fs=24, color=WHITE, weight=700, align="center", valign="middle", fill=TOAST, radius=26, pad=0, lh=1.0, **o)]


def snack(p, x, y, w, txt, act="되돌리기", **kw):
    """스낵바 — 한 문장 + 글 단추 하나 + 닫기"""
    o = dict(anim="rise", dur=0.4); o.update(kw)
    return [S(p, x, y, w, 62, TOAST, radius=12, **o),
            T(p, x + 14, y, w - 170, 62, txt, fs=24, color=WHITE, weight=600, valign="middle", lh=1.0, **o),
            T(p, x + w - 150, y, 104, 62, act, fs=24, color="#FFB37A", weight=900, align="center", valign="middle", lh=1.0, **o),
            T(p, x + w - 42, y, 36, 62, "×", fs=28, color="#C9D3E3", weight=700, align="center", valign="middle", lh=1.0, **o)]


def sheet(p, x, y, w, h, title, opts, hp=506, **kw):
    """바텀시트 — 덮개 + 손잡이 + 제목 + 닫기 × + 고를 것. (x, y) = 휴대폰 화면 왼쪽 위"""
    o = dict(anim="fade"); o.update(kw)
    r = dict(o); r.update(anim="rise", dur=0.5)
    sy = y + hp - h
    els = [S(p, x, y, w, hp, DIM, radius=28, **o), S(p, x, sy, w, h, WHITE, radius=28, **r),
           S(p, x + w // 2 - 28, sy + 10, 56, 6, GRY, shape="rect", radius=3, **r),
           T(p, x + 22, sy + 26, w - 100, 52, title, fs=27, color=NAVY, weight=900, valign="middle", lh=1.0, **r),
           T(p, x + w - 62, sy + 26, 46, 52, "×", fs=36, color=NAVY, weight=700, align="center", valign="middle", lh=1.0, **r)]
    for k, t in enumerate(opts):
        on = k == 0
        els.append(T(p, x + 18, sy + 90 + k * 60, w - 36, 52, t, fs=25, color=WHITE if on else INK, weight=800 if on else 500, valign="middle", fill=NAVY if on else PALE, radius=10, pad=14, lh=1.0, **r))
    return els


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 024 · UI · UX · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1050, 380, "알릴 만큼만<br>끼어들고<br>스스로 물러나게", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1050, 100, "토스트 · 스낵바 · 바텀시트 · 모달 —<br>알림의 세기 네 단계를 공식 안내서 기준으로 가르기", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    els += phone(p, 1330, 210, h=640, w=380, title="교육 일정", tabs=TABS5, sel=2, lines=8, anim="rise", dur=0.7, delay=0.6)
    els += snack(p, 1344, 676, 352, "삭제했습니다", delay=1.3)
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 3회차. 갈래 U3 「상태 보여 주기」 + U6 「휴대폰」. 사용자 지시(2026-12-25): 다음 회차는 바텀시트 · 토스트 · 스낵바.\n"
        "[앞 회차와 다른 점] 018 은 넓은 화면의 길 찾기, 021 은 휴대폰 탭 막대와 뒤로 가기였다. 이 교안은 ‘무슨 일이 일어났는지 알리는 방법’ 네 가지를 끼어드는 세기 순으로 가른다.\n" + SRC + "\n" + SCOPE, tr="fade")


# ------------------------------------------------------------------ 2 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 알림의 세기 네 단계") + [D.H1(p, "알림은 네 단계, 약한 것부터 고릅니다")]
    cols = [("토스트", "한 줄", "2~3초 뒤 스스로 사라짐<br>단추 없음", "결과만 알릴 때", NAVY),
            ("스낵바", "한 문장 + 단추 1", "되돌리기 · 다시 시도<br>한 화면에 하나", "할 일이 하나 있을 때", NAVY),
            ("바텀시트", "아래에서 올라오는 판", "고를 것 · 덧붙일 정보<br>닫기 단추 필수", "잠깐 집중시킬 때", NAVY),
            ("모달", "화면을 막는 창", "확인 · 승인 · 급한 알림<br>마지막 수단", "멈춰 세워야 할 때", ORG)]
    for k, (name, key, d, when, col) in enumerate(cols):
        x = 110 + k * 430; hgt = 330 + k * 60; y = 800 - hgt; dl = round(k * 0.12, 2)
        els += [S(p, x, y, 410, hgt, col, radius=18, step=1, anim="rise", dur=0.55, delay=dl),
                T(p, x + 24, y + 18, 362, 40, "%d단계" % (k + 1), fs=24, color="#FFB37A" if col == NAVY else WHITE, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 58, 362, 60, name, fs=44, color=WHITE, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 126, 362, 44, key, fs=28, color=WHITE, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 180, 362, 90, d, fs=25, color="#E3E9F3" if col == NAVY else WHITE, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.2),
                T(p, x, 812, 410, 50, when, fs=26, color=NAVY, weight=800, align="center", valign="middle", lh=1.2, step=2, anim="fade", delay=dl)]
    els += D.band(p, "세기가 한 단계 오를 때마다 사람의 일을 더 크게 끊습니다 — 필요한 만큼만 올립니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 알림은 ‘얼마나 끼어드나’로 줄을 세울 수 있다. 계단이 높을수록 하던 일을 더 크게 끊는다.\n[클릭] 1 계단 네 칸, 2 쓰는 때, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 토스트: 사용자 행동의 결과를 잠깐 보여 주고 스스로 사라짐, 정보 2~3초 · 경고/오류 3~4초, 한 줄. KRDS 스낵바: 중요도가 낮은 피드백 + 되돌리기 · 다시 시도 같은 간단한 즉시 동작, 글 단추는 많아야 하나, 한 화면에 하나. KRDS 바텀시트: 휴대폰 화면 아래에 붙는 모달 꼴의 판, 짧고 일시적인 집중 · 고를 것에 쓴다, 보이는 닫기 단추 필수. KRDS 모달: 마지막 수단이라고 적혀 있다.\n"
        "[우리 판단] 네 가지를 ‘세기 1~4단계’ 계단으로 세운 것은 이 교안의 정리다(원문에는 서로 넘겨주는 기준 — 두 줄이면 스낵바, 두 문장이면 모달 — 만 있다).\n" + SRC + "\n" + SCOPE)


# ------------------------------------------------------------------ 3 토스트
@D.add
def s_toast(n, N):
    p = "ts"; els = D.chrome(n, N, "1단계 — 토스트") + [D.H1(p, "토스트는 한 줄, 2~3초 뒤 스스로 사라집니다")]
    els += mock(p, "견본 — 저장을 누른 직후")
    els.append(cap(p, 150, 300, 360, "한 줄 · 단추 없음", ok=True))
    els += phone(p, 150, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6)
    els += toast(p, 180, 690, 300, "저장했습니다", delay=0.4)
    els.append(cap(p, 560, 300, 360, "두 줄 · 할 일이 있다", ok=False, step=1))
    els += phone(p, 560, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6, step=1, anim="fade")
    els.append(T(p, 576, 650, 328, 92, "저장하지 못했습니다.<br>다시 시도해 주세요.", fs=24, color=WHITE, weight=600, align="center", valign="middle", fill=TOAST, radius=16, pad=0, lh=1.4, step=1, anim="rise", dur=0.4, delay=0.1))
    els += panel(p, "사용자가 방금 한 일의 결과를 잠깐 알릴 때. 정보는 2~3초, 경고 · 오류는 3~4초 보였다가 스스로 사라진다.",
                 "급하거나 중요한 알림, 두 문장 이상, 사용자가 무엇을 해야 하는 알림, 입력 칸마다의 오류(칸 아래 글로).",
                 "결과 알림은 토스트 한 줄로.\n정보 2~3초 · 오류 3~4초 뒤 사라지게.\n두 줄이 되면 스낵바로 바꿔 줘.")
    els += D.band(p, "토스트는 못 봐도 괜찮은 말만 싣습니다 — 놓치면 안 되는 말은 한 단계 올립니다", 3)
    return D.slide("toast", els, D.light_bg(n),
        "[말할 내용] 토스트(구운 빵이 튀어 오르듯 잠깐 뜬다는 뜻)는 가장 약한 알림이다. 사라지므로 놓쳐도 되는 말만 싣는다.\n[클릭] 1 나쁜 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 토스트 원문] 사용자 행동의 결과를 짧게 보여 주고 스스로 나타났다 사라진다. 시간: 정보 메시지 2~3초, 경고 · 오류 메시지 3~4초. 글: 한 줄, 짧은 문장. 두 줄 이상이거나 사용자 동작이 필요하면 스낵바. 급하거나 중요한 메시지에는 쓰지 않는다(긴급 공지 · 모달), 한 문장을 넘으면 모달, 입력 칸별 오류는 칸 옆 글로. 동작 단추는 없다.\n"
        "[확인 필요] 한 번에 몇 개까지 띄우는지, 화면 읽기 프로그램용 표시(role · aria-live)는 원문 쪽에서 찾지 못했다.\n"
        "[우리 판단] ‘못 봐도 괜찮은 말만’은 풀이. 견본 문구는 예시.\n" + SRC)


# ------------------------------------------------------------------ 4 스낵바
@D.add
def s_snack(n, N):
    p = "sn"; els = D.chrome(n, N, "2단계 — 스낵바") + [D.H1(p, "스낵바는 한 문장에 단추 하나만 붙입니다")]
    els += mock(p, "견본 — 지운 직후, 되돌릴 길")
    els.append(cap(p, 150, 300, 360, "한 문장 + 단추 하나", ok=True))
    els += phone(p, 150, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6)
    els += snack(p, 162, 684, 336, "삭제했습니다", delay=0.4)
    els.append(cap(p, 560, 300, 360, "겹쳐 쌓인 스낵바", ok=False, step=1))
    els += phone(p, 560, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6, step=1, anim="fade")
    for k, t in enumerate(["저장했습니다", "삭제했습니다", "보냈습니다"]):
        els += snack(p, 572, 548 + k * 68, 336, t, act="취소", step=1, delay=round(0.1 + k * 0.1, 2))
    els += panel(p, "중요도가 낮은 알림에 ‘되돌리기 · 다시 시도’ 같은 간단한 동작 하나를 붙일 때. 하던 일을 막지 않는다.",
                 "단추 둘 이상, 여러 개 겹쳐 쌓기(한 화면에 하나), 두 문장 이상의 중요한 내용(모달), 입력 칸 오류.",
                 "지운 뒤에는 스낵바 ‘삭제했습니다’\n+ 글 단추 ‘되돌리기’ 하나, 오른쪽에.\n한 번에 하나만, 닫기 × 도 달아 줘.")
    els += D.band(p, "‘정말 지울까요?’ 하고 미리 막는 것보다, 지운 뒤 ‘되돌리기’를 주는 쪽이 일을 덜 끊습니다", 3)
    return D.slide("snack", els, D.light_bg(n),
        "[말할 내용] 스낵바(간식처럼 가볍게 집는 알림)는 토스트에 ‘할 일 하나’가 붙은 것이다. 되돌리기가 대표.\n[클릭] 1 나쁜 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 스낵바 원문] 중요도가 낮은 피드백을 주되 되돌리기 · 다시 시도 같은 간단한 즉시 동작을 함께 줄 때, 주된 흐름을 방해하지 않는다. 구조: 컨테이너 · (선택) 아이콘 · 제목 · 본문과 글 링크 · (선택) 동작 단추 · 닫기 단추(보통 ×). 동작 단추는 글 단추 하나까지, 메시지 오른쪽. 한 화면에 스낵바는 하나, 겹치거나 쌓지 않는다. 메시지는 한 문장, 두 문장 이상의 중요한 정보는 모달. 급한 메시지 · 긴 설명 · 입력 칸별 오류에는 쓰지 않는다.\n"
        "[사실 — Android Snackbar 원문] 화면 아래에 잠깐 뜨는 알림, 몇 초 뒤 사라지고 단추로 닫을 수도 있다. 쓰임: 되돌리기가 붙은 동작 확인 · 네트워크 상태 · 자료 전송. 사라지지 않게(Indefinite) 둘 수도 있다.\n"
        "[사실 — Apple Alerts 원문] 흔하고 되돌릴 수 있는 동작에는(지우는 동작이라도) 알림창을 띄우지 않는다.\n"
        "[확인 필요] KRDS 스낵바 쪽에는 보이는 시간(초)이 없다. 단추가 있으니 토스트보다 길어야 한다는 것은 우리 판단이며 화면에 초를 적지 않았다.\n"
        "[우리 판단] 결론 띠(막기보다 되돌리기)는 Apple 원문의 방향을 풀어 쓴 것.\n" + SRC)


# ------------------------------------------------------------------ 5 자리
@D.add
def place(n, N):
    p = "pl"; els = D.chrome(n, N, "1 · 2단계 — 자리") + [D.H1(p, "토스트와 스낵바는 탭 막대 바로 위, 가운데 아래에 둡니다")]
    els += mock(p, "견본 — 아래 메뉴를 가리지 않게")
    els.append(cap(p, 150, 300, 360, "탭 막대 위에 떠 있다", ok=True))
    els += phone(p, 150, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6)
    els += snack(p, 162, 684, 336, "보냈습니다", act="보기", delay=0.3)
    els.append(cap(p, 560, 300, 360, "탭 막대를 덮었다", ok=False, step=1))
    els += phone(p, 560, 344, title="교육 일정", tabs=TABS5, sel=2, lines=6, step=1, anim="fade")
    els += snack(p, 572, 764, 336, "보냈습니다", act="보기", step=1, delay=0.1)
    els += panel(p, "화면 가운데 아래, 다른 요소보다 위 층에. 아래 탭 막대와 떠 있는 단추(＋ 같은 둥근 단추)를 가리지 않는 높이.",
                 "탭 막대 · 주 단추를 덮는 자리. 화면 한가운데(하던 일을 가린다). 뜰 때마다 달라지는 자리.",
                 "토스트 · 스낵바는 가운데 아래,\n탭 막대와 떠 있는 단추 위쪽에.\n아래 메뉴를 한 칸도 가리지 말 것.")
    els += D.band(p, "알림이 메뉴를 덮으면, 사라질 때까지 사람은 아무 데도 못 갑니다", 3)
    return D.slide("place", els, D.light_bg(n),
        "[말할 내용] 잠깐 뜨는 알림은 늘 같은 자리, 아래 메뉴 바로 위다. 메뉴를 덮으면 3초 동안 길이 막힌다.\n[클릭] 1 나쁜 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 토스트 · 스낵바 둘 다: 가운데 아래, 다른 요소 위에, 탭바나 플로팅 단추와 겹치지 않게. Android: 스낵바는 화면 아래에 뜬다.\n"
        "[우리 판단] ‘화면 한가운데 금지’ · ‘늘 같은 자리’ · 결론 띠는 풀이. 넓은 화면(PC)에서의 자리는 KRDS 모바일 항목에 없어 다루지 않았다.\n"
        "[함께 볼 것] 021(아래 탭 막대는 스크롤해도 고정).\n" + SRC)


# ------------------------------------------------------------------ 6 가르기
@D.add
def split(n, N):
    p = "sp"; els = D.chrome(n, N, "가르는 기준 — 글의 길이와 할 일") + [D.H1(p, "한 줄이면 토스트, 할 일이 붙으면 스낵바입니다")]
    rows = [("한 줄 · 할 일 없음", "‘저장했습니다’", "토스트", "2~3초(오류 3~4초) 뒤 사라짐", 0),
            ("한 문장 · 할 일 하나", "‘삭제했습니다’ + 되돌리기", "스낵바", "글 단추 하나 · 한 화면에 하나", 0),
            ("두 문장 이상 · 중요", "‘제출하면 고칠 수 없습니다…’", "모달", "읽고 골라야 넘어간다", 1),
            ("급한 알림", "‘훈련이 취소되었습니다’", "긴급 공지 · 모달", "토스트 · 스낵바로 흘리지 않는다", 1),
            ("입력 칸 하나의 오류", "‘연락처 형식이 맞지 않습니다’", "칸 아래 글", "그 칸 옆에, 사라지지 않게", 0)]
    for k, (cond, ex, part, rule, hot) in enumerate(rows):
        y = 246 + k * 128; dl = round(k * 0.1, 2)
        els += [S(p, 110, y, 640, 112, PALE, radius=12, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, 134, y + 12, 600, 44, cond, fs=29, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.05),
                T(p, 134, y + 60, 600, 40, ex, fs=25, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                L(p, 762, y + 56, 60, 0, stroke=ORG if hot else GRY, sw=5, step=2, anim="wipe", dur=0.3, delay=dl),
                S(p, 834, y + 14, 330, 84, ORG if hot else NAVY, radius=12, step=2, anim="rise", dur=0.45, delay=dl + 0.05),
                T(p, 834, y + 14, 330, 84, part, fs=29, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=2, anim="fade", delay=dl + 0.1),
                T(p, 1190, y + 14, 620, 84, rule, fs=26, color=INK, weight=500, valign="middle", lh=1.25, step=2, anim="fade", delay=dl + 0.15)]
    els += D.band(p, "먼저 글을 한 줄로 줄여 봅니다 — 줄지 않으면 그 말은 토스트에 실을 말이 아닙니다", 3)
    return D.slide("split", els, D.light_bg(n),
        "[말할 내용] 무엇을 쓸지는 꾸밈이 아니라 글의 길이와 ‘사람이 할 일이 있는가’로 갈린다.\n[클릭] 1 조건 다섯 줄, 2 쓸 것과 규칙, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 토스트: 한 줄 · 동작 없음, 두 줄 이상이거나 동작이 필요하면 스낵바. 스낵바: 한 문장 + 글 단추 하나, 두 문장 이상의 중요한 정보는 모달. 둘 다: 급하거나 중요한 메시지는 긴급 공지 · 모달, 입력 칸별 오류는 칸 옆(인라인) 글. 모달도 입력 칸별 오류에는 쓰지 않는다.\n"
        "[우리 판단] 다섯 줄 표로 묶은 것, 예시 문구, ‘한 줄로 줄여 본다’는 요령.\n[함께 볼 것] 오류 문구 쓰는 법은 U2 · U8 에서 따로 다룰 주제.\n" + SRC)


# ------------------------------------------------------------------ 7 바텀시트
@D.add
def s_sheet(n, N):
    p = "bs"; els = D.chrome(n, N, "3단계 — 바텀시트(아래에서 올라오는 판)") + [D.H1(p, "바텀시트는 화면을 떠나지 않고 잠깐 고르게 합니다")]
    els += mock(p, "견본 — ‘정렬’ 을 눌렀을 때")
    els.append(cap(p, 150, 300, 360, "뒤 화면이 보인 채 고른다"))
    els += phone(p, 150, 344, title="교육 일정", lines=9)
    els += sheet(p, 150, 344, 360, 300, "정렬", ["가까운 날짜순", "과정 이름순", "신청 인원순"], delay=0.3)
    for k, (t, yy) in enumerate([("덮개 — 뒤 화면을 눌러 둔다", 380), ("손잡이", 548), ("제목 + 닫기 ×", 592), ("고를 것 · 덧붙일 정보", 690)]):
        els += [S(p, 530, yy + 18, 26, 4, ORG, shape="rect", radius=2, step=1, anim="wipe", dur=0.3, delay=round(k * 0.08, 2)),
                T(p, 566, yy, 380, 40, t, fs=25, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=round(0.05 + k * 0.08, 2))]
    els += panel(p, "지금 화면의 맥락을 둔 채 고를 것 · 덧붙일 정보를 잠깐 보여 줄 때. 짧고 일시적인 집중에 쓴다.",
                 "늘 봐야 하는 정보, 여러 단계로 이어지는 절차, 오래 읽어야 하는 내용. 판 위에 판을 겹치는 것.",
                 "정렬 · 거르기는 아래 판으로.\n덮개 · 손잡이 · 제목 · 닫기 × 를 두고,\n고를 것은 다섯 줄 안쪽으로 짧게.")
    els += D.band(p, "아래 판은 ‘잠깐’ 입니다 — 오래 읽거나 여러 단계면 새 화면으로 보냅니다", 3)
    return D.slide("sheet", els, D.light_bg(n),
        "[말할 내용] 바텀시트(bottom sheet — 아래에서 올라오는 판)는 화면을 바꾸지 않고 잠깐 끼어든다. 엄지가 닿는 아래에 고를 것이 온다.\n[클릭] 1 구조 이름 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 바텀시트 원문] 휴대폰 화면 아래 가장자리에 붙어 모달 꼴로 뜬다. 주요 내용이나 고를 것에 짧게 · 일시적으로 집중시킬 때, 지금 맥락을 유지하면서 정보 · 선택지를 더할 때 쓴다. 늘 필요한 정보, 사용자 여정의 단계, 오래 살펴야 하는 내용에는 쓰지 않는다. 여러 장을 겹치지 않는다. 구조: 덮개(오버레이) · (선택) 머리 · 손잡이 · 본문 · 닫기 단추(보통 ×).\n"
        "[사실 — Apple Sheets 원문] 한 번에 한 장만. 복잡하거나 오래 걸리는 흐름은 전체 화면이나 새 창을 생각한다. 주고받음은 짧게. 높이는 큰 것(다 펼침)과 중간(그 절반쯤)이 있고, 크기가 바뀌는 판에는 손잡이(grabber)를 보인다.\n"
        "[확인 필요] KRDS 원문의 ‘손잡이’ 설명 문장은 범위 슬라이더의 손잡이 설명과 섞여 있어 그대로 옮기지 않았다. 높이 상한(화면의 몇 %)은 KRDS 원문에 없다.\n"
        "[우리 판단] ‘다섯 줄 안쪽’은 원문에 없는 우리 기준. 견본의 정렬 항목은 예시.\n" + SRC)


# ------------------------------------------------------------------ 8 닫기
@D.add
def s_close(n, N):
    p = "cl"; els = D.chrome(n, N, "3단계 — 바텀시트 닫기") + [D.H1(p, "닫는 길은 눈에 보이는 단추로 반드시 둡니다")]
    els += mock(p, "견본 — 닫는 길 세 가지")
    els += phone(p, 150, 300, h=550, title="교육 신청", lines=9)
    els += sheet(p, 150, 300, 360, 300, "교육 과정 고르기", ["드론 실무", "지휘훈련", "심폐소생술"], hp=550, delay=0.2)
    ways = [("1", "닫기 × 단추", "필수 — 보내는 판이면 ‘취소’ 구실도 한다", True),
            ("2", "아래로 밀기 · 손잡이 누름", "있어도 좋다 — 이것만 두지 않는다", False),
            ("3", "기기의 뒤로", "판만 닫히고 뒤 화면은 그대로(021)", False)]
    for k, (no, t, d, hot) in enumerate(ways):
        y = 310 + k * 170
        els += [T(p, 540, y, 56, 56, no, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if hot else NAVY, radius=28, pad=0, lh=1.0, step=1, anim="pop", dur=0.4, delay=round(k * 0.1, 2)),
                T(p, 608, y, 340, 56, t, fs=28, color=NAVY, weight=800, valign="middle", lh=1.15, step=1, anim="fade", delay=round(0.05 + k * 0.1, 2)),
                T(p, 540, y + 64, 410, 84, d, fs=25, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=round(0.1 + k * 0.1, 2))]
    els += panel(p, "모든 아래 판. 밀어서 닫기를 모르는 사람 · 글쇠로 쓰는 사람도 닫을 수 있게 × 를 보이게 둔다.",
                 "밀어서 닫기만 두기. 고치던 내용이 있는데 묻지 않고 닫기. 판을 닫으면 뒤 화면까지 나가 버리기.",
                 "아래 판에는 보이는 닫기 × 를 꼭.\n밀어 닫기는 덤으로만, 고친 내용이\n있으면 닫기 전에 확인해 줘.")
    els += D.band(p, "손짓은 아는 사람만 씁니다 — 보이는 단추가 있어야 모두가 닫습니다", 3)
    return D.slide("close", els, D.light_bg(n),
        "[말할 내용] 아래 판에서 가장 흔한 사고는 ‘못 닫는다’와 ‘닫았더니 다 날아갔다’. 둘 다 닫는 길의 문제다.\n[클릭] 1 닫는 길 셋 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 바텀시트 원문] 아래로 쓸어내리거나 위 손잡이를 눌러 닫을 수 있지만, 보이는 닫기(×) 단추가 필요하다(필수 · 권장으로 적힘). 판이 자료를 보내는 것이면 닫기 단추가 취소를 겸한다. 여러 장을 겹쳐야만 하면 지금 단계를 보여 주고, 닫을 때 이 판만 닫을지 모두 닫을지 고르게 한다.\n"
        "[사실 — Apple Sheets 원문] 밀어서 닫기를 지원한다. 저장하지 않은 변경이 있으면 확인을 받는다. ‘완료’만 두지 말고 ‘취소’와 짝지운다(취소 · 완료 · 뒤로를 한꺼번에 보이지 않는다).\n"
        "[사실 — KRDS 뒤로가기 버튼(021)] 앱 안 뒤로와 시스템 뒤로가 다른 결과를 내면 안 된다(한쪽은 팝업만 닫고 한쪽은 화면을 떠나는 것).\n"
        "[우리 판단] 세 길로 묶은 것, ‘기기의 뒤로 = 판만 닫힘’을 아래 판에 댄 것, 결론 띠.\n" + SRC)


# ------------------------------------------------------------------ 9 모달
@D.add
def s_modal(n, N):
    p = "md"; els = D.chrome(n, N, "4단계 — 모달(화면을 막는 창)") + [D.H1(p, "화면을 막는 창은 마지막 수단으로 남겨 둡니다")]
    els += mock(p, "견본 — 되돌릴 수 없는 일 앞에서")
    els += phone(p, 150, 300, h=550, title="교육 신청", lines=10)
    els += [S(p, 150, 300, 360, 550, DIM, radius=28, anim="fade", delay=0.2),
            S(p, 170, 440, 320, 280, WHITE, radius=16, anim="rise", dur=0.5, delay=0.3),
            T(p, 190, 456, 280, 84, "신청서를<br>제출할까요?", fs=30, color=NAVY, weight=900, lh=1.3, anim="fade", delay=0.4),
            T(p, 190, 548, 280, 76, "제출하면 고칠 수<br>없습니다.", fs=24, color=INK, weight=500, lh=1.4, anim="fade", delay=0.4),
            T(p, 190, 640, 132, 60, "취소", fs=25, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, anim="fade", delay=0.45),
            T(p, 334, 640, 136, 60, "제출", fs=25, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, anim="fade", delay=0.45)]
    pts = [("제목", "‘오류’ · ‘알림’ 말고 무슨 일인지"), ("단추", "한두 낱말 · 하는 일 이름(‘제출’)"), ("개수", "단추는 셋까지 — 고를 것이 많으면 아래 판"), ("여는 때", "사용자가 누른 뒤에만")]
    for k, (t, d) in enumerate(pts):
        y = 310 + k * 132
        els += [D.tag(p, 540, y, 130, t, fill=NAVY, step=1, anim="fade", delay=round(k * 0.08, 2)),
                T(p, 540, y + 48, 410, 76, d, fs=25, color=INK, weight=600, lh=1.35, step=1, anim="fade", delay=round(0.05 + k * 0.08, 2))]
    els += panel(p, "급하거나 중요한 알림, 사용자 행동의 확인, 넘어가기 전 승인. 읽고 골라야만 다음으로 가야 하는 때.",
                 "정보만 알리는 창, 되돌릴 수 있는 흔한 동작의 확인, 앱을 열자마자 뜨는 창, 창 안의 탭 · 긴 양식 · 여러 단계.",
                 "막는 창은 되돌릴 수 없는 일에만.\n제목은 무슨 일인지, 단추는 ‘제출 ·\n취소’처럼 하는 일 이름으로.")
    els += D.band(p, "자주 뜨는 창은 읽지 않고 닫게 됩니다 — 아껴야 정말 필요할 때 읽힙니다", 3)
    return D.slide("modal", els, D.light_bg(n),
        "[말할 내용] 모달은 가장 센 알림이다. 흔해지면 사람은 내용을 안 읽고 ‘확인’부터 누른다.\n[클릭] 1 제목 · 단추 기준 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 모달 원문] 네 가지 쓰임: 방해하지 않는 정보 / 급하거나 중요한 정보 / 사용자 행동의 확인 / 진행 전 승인(× 없이 반드시 고르게). 여러 단계 · 복잡한 흐름, 입력 칸별 오류에는 쓰지 않는다. 모달은 마지막 수단. 사용자 행동으로 연다(저절로 여는 것은 세션 만료나 첫 화면의 급한 알림뿐). 모달 안에 탭 · 아코디언 · 양식을 넣지 않는다. 초점은 창 안으로 옮기고 닫으면 연 단추로 돌려준다, 닫기 단추가 있으면 Esc 로 닫힌다.\n"
        "[사실 — Apple Alerts 원문] 아껴 쓴다. 정보만 주는 알림창 · 흔하고 되돌릴 수 있는 동작(지우는 동작이라도) · 앱을 켤 때는 피한다. 제목 + (선택) 설명 + 단추 셋까지. ‘Error’ 같은 뭉뚱그린 제목을 피하고 제목이 두 줄을 넘지 않게. 단추 이름은 한두 낱말, 되도록 동사, ‘OK’는 정보만 주는 창에서만, 취소는 늘 ‘Cancel’. 취소를 기본 단추로 두지 않는다. iOS 에서 고를 것이 여럿이면 알림창이 아니라 액션 시트.\n"
        "[우리 판단] ‘되돌릴 수 없는 일에만’으로 좁힌 것, 견본 문구, 결론 띠. 단추 좌우 자리는 견본의 배치일 뿐 기준으로 적지 않았다(플랫폼마다 다르다).\n"
        "[우리 것] TAE 업무 도구는 오류에 [확인] 창을 띄우지 않고 잠깐 뜨는 알림만 쓴다(3.17 — 저장소 기록). 같은 방향이다.\n" + SRC)


# ------------------------------------------------------------------ 10 고르는 표
@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "고르는 법 — 세 가지를 묻는다") + [D.H1(p, "놓쳐도 되는가, 할 일이 있는가, 멈춰야 하는가로 고릅니다")]
    qs = [("놓쳐도 되는가", "그렇다 → 스스로 사라지는 알림<br>아니다 → 남아 있는 알림"),
          ("사람이 할 일이 있는가", "없다 → 토스트<br>하나 있다 → 스낵바<br>골라야 한다 → 아래 판"),
          ("하던 일을 멈춰야 하는가", "아니다 → 위의 셋 가운데<br>그렇다 → 모달(마지막 수단)")]
    for k, (q, a) in enumerate(qs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 290, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if k == 2 else {})),
                T(p, x + 24, 258, 56, 56, str(k + 1), fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 2 else NAVY, radius=28, pad=0, lh=1.0, step=1, anim="pop", dur=0.4, delay=dl + 0.1),
                T(p, x + 94, 258, 440, 56, q, fs=31, color=NAVY, weight=800, valign="middle", lh=1.15, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, 334, 505, 180, a, fs=26, color=INK, weight=500, lh=1.5, step=1, anim="fade", delay=dl + 0.15)]
    ex = [("저장됨", "토스트"), ("지움", "스낵바 + 되돌리기"), ("정렬 고르기", "아래 판"), ("제출 확인", "모달"), ("칸 오류", "칸 아래 글")]
    els.append(T(p, 110, 552, 600, 40, "자주 만나는 다섯 가지", fs=24, color=MUT, weight=700, lh=1.2, step=2, anim="fade"))
    for k, (a, b) in enumerate(ex):
        x = 110 + k * 344; dl = round(k * 0.08, 2); hot = k == 3
        els += [S(p, x, 600, 324, 270, WHITE, radius=16, stroke=ORG if hot else LINE, sw=3 if hot else 2, step=2, anim="rise", dur=0.45, delay=dl),
                T(p, x + 20, 620, 284, 90, a, fs=34, color=NAVY, weight=900, align="center", valign="middle", lh=1.2, step=2, anim="fade", delay=dl + 0.05),
                L(p, x + 162, 716, 0, 44, stroke=ORG if hot else GRY, sw=5, step=2, anim="wipe", dur=0.3, delay=dl + 0.1),
                T(p, x + 20, 774, 284, 76, b, fs=27, color=WHITE, weight=800, align="center", valign="middle", fill=ORG if hot else NAVY, radius=12, pad=0, lh=1.15, step=2, anim="rise", dur=0.4, delay=dl + 0.15)]
    return D.slide("choose", els + D.band(p, "셋을 차례로 묻고, 답이 되는 가장 약한 것을 씁니다", 3, y=900), D.light_bg(n),
        "[말할 내용] 3~9장을 물음 셋으로 줄였다. 아래 다섯 칸은 우리 화면에서 자주 만나는 경우.\n[클릭] 1 물음 셋, 2 다섯 가지 예, 3 결론 띠.\n"
        "[사실 — 원문에 기대는 부분] 토스트는 동작이 없고 스스로 사라진다 / 스낵바는 동작 하나 / 바텀시트는 고를 것 · 덧붙일 정보 / 모달은 확인 · 승인 · 급한 알림이고 마지막 수단 / 입력 칸 오류는 칸 옆 글(모두 KRDS). 흔하고 되돌릴 수 있는 동작에는 알림창을 쓰지 않는다(Apple).\n"
        "[우리 판단] 물음 셋으로 묶은 것, ‘가장 약한 것을 쓴다’, 다섯 가지 예의 짝짓기.\n" + SRC)


# ------------------------------------------------------------------ 11 우리 자료
@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리 화면과 교안에는 이렇게 견주어 봅니다")]
    cols = [("TAESTEP · 업무 도구", [("저장 · 반영 알림", "‘반영하는 중 → 반영됐습니다’ 표시가 이미 있음 — 한 줄인지, 메뉴를 가리지 않는지가 점검 거리"), ("지우기", "교안 · 문서 지우기는 확인 창 뒤 휴지통 — 되돌릴 수 있는 것은 ‘되돌리기’ 알림도 견줘 볼 만함"), ("오류", "업무 도구는 [확인] 창 대신 잠깐 뜨는 알림(3.17)")], ORG),
            ("화면을 새로 만들 때", [("결과", "한 줄 토스트 — 2~3초, 탭 막대 위"), ("고르기", "정렬 · 거르기 · 공유는 아래 판 + 닫기 ×"), ("확인", "되돌릴 수 없는 일에만 막는 창, 단추는 하는 일 이름")], NAVY),
            ("교안 · 발표 화면", [("슬라이드 위 알림", "강의 중 뜨는 알림은 두지 않는다 — 발표자 도구에만"), ("교육생 화면", "제출 뒤 ‘제출했습니다’ 한 줄이면 충분"), ("시연 장", "알림 견본은 도형으로 그려 클릭으로 띄운다")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5),
                S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"),
                T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 332 + k * 180
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)),
                    T(p, x + 24, y + 50, 505, 122, d, fs=25, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "이미 있는 알림을 늘리지 않습니다 — 지금 뜨는 것이 한 줄인지, 메뉴를 가리는지부터 봅니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 기준을 우리 화면에 대 본다. 이 교안은 앱을 바꾸지 않는다.\n[클릭] 1 TAESTEP · 업무 도구, 2 새로 만들 때, 3 교안 · 발표, 4 결론 띠.\n"
        "[우리 판단 — 전부] 이 장은 원문이 아니라 우리 자료에 대 본 풀이다.\n"
        "[현재 상태 — 저장소 기록(CLAUDE.md)으로 확인] TAESTEP 은 게스트 폴더로 옮긴 뒤 화면 아래 「반영하는 중」 → 「반영됐습니다」 표시가 있다. 교안 지우기는 확인 창 → 저장소에서 삭제, DOC MASTER 지우기는 확인 창 → 휴지통(되살리기 가능). TAE 업무 도구는 3.17 부터 오류에 [확인] 창을 띄우지 않고 알림만 쓴다.\n"
        "[확인 필요] 그 알림들이 실제로 몇 초 보이는지, 휴대폰에서 메뉴 줄을 가리는지는 눌러 보지 않았다. 점검과 고침은 「TAESTEP 화면 정기 개선」 몫이고, 지우기 흐름을 바꾸는 것은 사용자가 정할 일이다.\n" + SCOPE)


# ------------------------------------------------------------------ 12 하지 말 것
@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "알림을 소음으로 만드는 여섯 가지는 넣지 않습니다")]
    xs = [("토스트에 실은 중요한 말", "3초 뒤 사라지면 다시 볼 길이 없다", "남는 알림 · 모달로"),
          ("겹쳐 쌓인 스낵바", "어느 것의 ‘되돌리기’인지 모른다", "한 화면에 하나"),
          ("메뉴를 덮는 알림", "사라질 때까지 아무 데도 못 간다", "탭 막대 위에"),
          ("닫기 단추 없는 아래 판", "밀어 닫기를 모르면 갇힌다", "보이는 × 를 꼭"),
          ("‘확인’ 하나뿐인 창", "읽지 않고 누르는 버릇이 든다", "정보는 토스트로"),
          ("칸 오류를 띄우는 알림", "어느 칸인지 찾는 사이 사라진다", "그 칸 아래 글로")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 92, 505, 84, why, fs=25, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "알림이 많을수록 사람은 덜 읽습니다 — 줄이는 것이 가장 좋은 알림 설계입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’ 가운데 가장 흔한 여섯.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — 원문] 급하거나 중요한 메시지는 토스트 · 스낵바로 쓰지 않는다 / 스낵바는 한 화면에 하나, 겹치거나 쌓지 않는다 / 탭바 · 플로팅 단추와 겹치지 않게 / 바텀시트는 보이는 닫기 단추 필수 / 입력 칸별 오류는 칸 옆 글(모두 KRDS). 정보만 주는 알림창은 피한다(Apple).\n"
        "[우리 판단] 각 칸의 까닭 문장, ‘대신 할 것’의 표현, 결론 띠.\n" + SRC)


# ------------------------------------------------------------------ 13 지시문
@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "알림을 맡길 때는 세기와 숫자를 함께 적습니다")]
    cs = [("결과를 알릴 때", "저장 · 전송 결과는 토스트 한 줄. 정보 2~3초, 오류 3~4초 뒤 사라지게.\n가운데 아래, 탭 막대와 떠 있는 단추를 가리지 않게."),
          ("되돌릴 수 있는 일", "지운 뒤에는 스낵바 한 문장 + 글 단추 ‘되돌리기’ 하나 + 닫기 ×.\n한 화면에 하나만, 새 것이 뜨면 앞의 것은 내려 줘."),
          ("고르게 할 때", "정렬 · 거르기 · 공유는 아래 판으로. 덮개 · 손잡이 · 제목 · 닫기 × 를 두고,\n판 위에 판을 겹치지 말 것. 고친 내용이 있으면 닫기 전에 확인."),
          ("점검을 맡길 때", "이 화면에서 뜨는 알림을 모두 찾아 종류 · 글 줄 수 · 보이는 시간 · 단추 수 ·\n메뉴를 가리는지를 표로 먼저 보여 줘. 기준: 한 줄 · 2~3초 · 단추 하나.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 300, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"),
                D.code(p, 430, y, 1380, 146, c, fs=26, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘알림 띄워 줘’가 아니라 ‘토스트 한 줄 · 3초 · 탭 막대 위’ — 종류와 숫자를 적어 시킵니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 복사해 쓰는 지시문 넷. 숫자는 3~8장의 원문 기준과 같다.\n[클릭] 1~4 지시문, 5 결론 띠.\n"
        "[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다. ‘새 것이 뜨면 앞의 것은 내려 줘’는 ‘한 화면에 하나’(KRDS)를 구현 쪽 말로 푼 것.\n"
        "[함께 볼 것] 021(휴대폰 탭 막대 · 뒤로 가기) · 012(요청서 여덟 칸).\n" + SRC)


# ------------------------------------------------------------------ 14 출처
@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준은 공식 안내서 원문, 견본과 풀이는 우리가 만들었습니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 토스트 · 스낵바 · 바텀시트 · 모달", NAVY),
            ("원문 읽음", "Apple Human Interface Guidelines 「Sheets」 · 「Alerts」 /<br>Android 개발자 문서 「Snackbar」 · 「Bottom sheets」", NAVY),
            ("원문에 없음", "스낵바가 보이는 시간(초) · 아래 판의 높이 상한 · 토스트를 한 번에 몇 개 ·<br>화면 읽기 프로그램용 표시 — 화면에 숫자를 넣지 않음", "#7C8AA3"),
            ("우리 판단", "견본 그림 전부 · 예시 문구 · ‘세기 네 단계’ 계단 · 물음 셋 · 11장 견주기 ·<br>하지 말 것의 까닭 문장 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)),
                D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 25. — 실제 휴대전화에서 본 것이 아닙니다. 쓰기 전에 기기에서 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n· KRDS: krds.go.kr/html/site/component/ — component_12_05(토스트) · 12_06(스낵바) · 12_03(바텀시트 — 첫 등록 2025-01-15, v1.0.0 표기) · 04_05(모달). 2026-12-25 읽음.\n"
        "· Apple: developer.apple.com/design/human-interface-guidelines/sheets · /alerts (자료 파일로 읽음 — Sheets 는 본문 앞 70%쯤을 글자 그대로, Alerts 는 전부).\n"
        "· Android: developer.android.com/develop/ui/compose/components/snackbar · /bottom-sheets.\n"
        "[확인하지 못한 것] KRDS 긴급 공지 항목(이름만 확인), Material Design 3 누리집의 스낵바 시간 기준, 화면 읽기 프로그램에서 토스트가 읽히는 방식, 실제 휴대전화 · 사파리 화면, TAESTEP 알림의 실제 보이는 시간.\n"
        "[다음에 볼 것] 긴급 공지 · 단계 표시기 · 스피너(KRDS — U3), 빈 화면 · 불러오는 중 · 실패 화면(U3), 확인 창과 오류의 말(U8).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
