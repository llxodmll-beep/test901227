#!/usr/bin/env python3
# 레퍼런스 021 · 휴대폰 길 찾기 — 2026-12-25 (UI · UX 레퍼런스 교안 2회차 · 갈래 U6 휴대폰과 터치 · 사용자 지시 「다음 회차는 휴대폰 탭 막대 · 뒤로 가기」)
# 자료(2026-12-25 원문 읽음): KRDS 탭바 · 뒤로가기 버튼 · 헤더 · 메인 메뉴 / Apple HIG Tab bars / Android 「Principles of navigation」 · 「Predictive back」 · Compose Navigation bar.
# 018(길 찾기 부품 — 넓은 화면)과 겹치지 않게 휴대폰 쪽만. 견본 그림은 모두 도형으로 직접 그림.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("021", "레퍼런스 021 · 휴대폰 길 찾기 — 아래 탭 막대와 뒤로 가기의 기준",
         "정부 디자인 시스템(KRDS) · Apple · Android 공식 안내서로 본 탭 막대 다섯 칸과 뒤로 가기 세 가지 약속", "레퍼런스 021 · 휴대폰 길 찾기")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"
SRC = "[출처] KRDS(한국 디자인 시스템, krds.go.kr) 탭바 · 뒤로가기 버튼 · 헤더 / Apple Human Interface Guidelines 「Tab bars」 / Android 개발자 문서 「Principles of navigation」 · 「Predictive back」 · 「Navigation bar」 — 모두 2026-12-25 원문을 읽고 기준만 옮김(문장은 새로 씀)."
SCOPE = "[확인 범위] 기준은 위 원문. 견본 그림 · 예시 이름 · 「시킬 말」 · 우리 자료 풀이는 이 교안에서 새로 만든 것(우리 판단). 실제 휴대전화에서 눌러 본 것이 아니다."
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


# ------------------------------------------------------------------ 1 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 021 · UI · UX · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "엄지로 가고<br>한 번에<br>돌아오게", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1000, 100, "휴대폰 화면의 아래 탭 막대와 뒤로 가기 —<br>KRDS · Apple · Android 공식 안내서의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    els += phone(p, 1330, 210, h=640, w=380, title="교육 일정", back=True, tabs=TABS5, sel=2, lines=9, anim="rise", dur=0.7, delay=0.6)
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 2회차. 갈래 U6 「휴대폰과 터치」. 사용자 지시(2026-12-25): 다음 회차는 휴대폰 탭 막대 · 뒤로 가기.\n"
        "[앞 회차와 다른 점] 018 은 넓은 화면의 길 찾기 부품(메뉴 · 브레드크럼 · 탭 등)이었다. 이 교안은 018 에서 읽지 못한 KRDS 의 모바일 항목 둘(탭바 · 뒤로가기 버튼)과 Apple · Android 의 같은 주제 안내를 다룬다.\n" + SRC + "\n" + SCOPE, tr="fade")


# ------------------------------------------------------------------ 2 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 탭 막대 다섯 칸, 뒤로 가기 세 약속") + [D.H1(p, "탭 막대는 다섯 칸까지, 뒤로 가기는 세 가지를 약속합니다")]
    els += [D.card(p, 110, 240, 840, 630, anim="fade", dur=0.4), D.tag(p, 136, 262, 220, "아래 탭 막대", fill=NAVY, anim="fade")]
    a = [("5", "칸 이내", "KRDS · Android 는 3~5칸"), ("1~2", "낱말", "아이콘 + 이름, 자르지 않는다"), ("0", "번 숨김", "스크롤해도 아래에 그대로"), ("0", "개 끔", "내용이 없어도 칸을 끄지 않는다")]
    for k, (nn, u, d) in enumerate(a):
        y = 322 + k * 132; dl = round(k * 0.1, 2)
        els += [T(p, 136, y, 190, 110, nn, fs=76, color=ORG if k == 0 else NAVY, weight=900, lh=1.2, align="center", step=1, anim="fade", delay=dl),
                T(p, 346, y + 10, 560, 46, u, fs=32, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.05),
                T(p, 346, y + 60, 580, 44, d, fs=25, color=INK, weight=500, lh=1.3, step=1, anim="fade", delay=dl + 0.1)]
    els += [D.card(p, 970, 240, 840, 630, stroke=NAVY, sw=3, step=2, anim="rise", dur=0.6), D.tag(p, 996, 262, 200, "뒤로 가기", fill=ORG, step=2, anim="fade", delay=0.1)]
    b = [("1", "어디로 갈지 안다", "바로 앞 화면 또는 한 단계 위 — 왼쪽 위, 제목 옆"),
         ("2", "어느 뒤로든 같다", "화면의 ‹ 단추와 기기의 뒤로(손짓)가 같은 결과"),
         ("3", "쓰던 것은 묻는다", "입력하던 내용이 사라지면 나가기 전에 반드시 경고")]
    for k, (no, t, d) in enumerate(b):
        y = 330 + k * 172; dl = round(0.15 + k * 0.12, 2)
        els += [T(p, 996, y, 64, 64, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=32, pad=0, lh=1.0, step=2, anim="pop", dur=0.4, delay=dl),
                T(p, 1080, y + 4, 700, 56, t, fs=36, color=NAVY, weight=800, lh=1.2, step=2, anim="fade", delay=dl + 0.05),
                T(p, 1080, y + 68, 700, 80, d, fs=25, color=INK, weight=500, lh=1.4, step=2, anim="fade", delay=dl + 0.1)]
    els += D.band(p, "가는 길은 엄지 아래 다섯 칸, 돌아오는 길은 왼쪽 위 한 칸 — 둘 다 늘 같은 자리에", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 휴대폰에서 길 찾기는 두 가지다. 큰 화면 사이를 오가는 아래 탭 막대, 들어갔다 나오는 뒤로 가기.\n[클릭] 1 탭 막대 숫자 넷, 2 뒤로 가기 약속 셋, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 탭바: 항목 5개 이내, 아이콘 + 이름, 이름은 1~2 낱말이고 자르거나 말줄임하지 않는다, 아래에 고정하고 스크롤로 숨기거나 옮기지 않는다. Android Navigation bar: 같은 비중의 목적지 3~5개. Apple: 탭 단추를 끄거나 숨기지 않는다(내용이 없으면 그 화면에서 까닭을 알린다).\n"
        "KRDS 뒤로가기 버튼: 위 줄 왼쪽, 뒤로 + 지금 화면 제목, 가는 곳은 앞 화면 또는 위 단계, 예측 가능해야 함, 진행 중 내용이 사라지면 경고 필수, 앱 안 뒤로와 시스템 뒤로 · 손짓은 다른 결과를 내면 안 됨.\n"
        "[우리 판단] ‘세 가지 약속’으로 묶은 것, ‘0번 숨김 · 0개 끔’ 같은 숫자 표기는 이 교안의 정리다.\n" + SRC + "\n" + SCOPE)


# ------------------------------------------------------------------ 3 언제
@D.add
def when(n, N):
    p = "wn"; els = D.chrome(n, N, "탭 막대 1 — 쓰는 곳") + [D.H1(p, "아래 탭 막대는 좁은 화면의 메인 메뉴입니다")]
    els += mock(p, "견본 — 같은 메뉴, 화면 너비에 따라")
    els.append(cap(p, 150, 300, 360, "좁은 화면 — 아래 탭 막대"))
    els += phone(p, 150, 344, title="홈", tabs=TABS5, sel=0, lines=6)
    els.append(cap(p, 550, 300, 390, "넓은 화면 — 위쪽 메뉴", step=1))
    els += [S(p, 550, 344, 390, 250, WHITE, radius=12, stroke=NAVY, sw=4, step=1, anim="rise", dur=0.5),
            S(p, 550, 344, 390, 56, NAVY, shape="rect", radius=10, step=1, anim="fade", delay=0.1),
            T(p, 560, 344, 370, 56, "홈 &nbsp; 교육 &nbsp; 일정 &nbsp; 알림", fs=24, color=WHITE, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=0.15)]
    els += bars(p, 574, 426, 340, 4, gap=36, h=14, step=1, anim="fade", delay=0.2)
    els.append(T(p, 550, 620, 390, 120, "넓어지면 탭 막대를<br>두지 않고 메인 메뉴로", fs=26, color=NAVY, weight=800, align="center", lh=1.4, step=1, anim="fade", delay=0.25))
    els += panel(p, "휴대폰 · 태블릿처럼 좁은 화면에서, 가장 위 단계 화면 몇 개를 자주 오갈 때. 아래쪽은 한 손 엄지가 닿는 자리다.",
                 "화면이 충분히 넓을 때(메인 메뉴를 쓴다). 저장 · 삭제 같은 동작 단추 자리로 쓰지 않는다 — 탭은 이동만.",
                 "600px 아래에서는 아래 탭 막대,\n그보다 넓으면 위쪽 메뉴로.\n탭에는 이동만, 동작 단추는 넣지 말 것.")
    els += D.band(p, "탭 막대는 ‘가는 곳’만 담습니다 — ‘하는 일’은 그 화면 안의 단추가 맡습니다", 3)
    return D.slide("when", els, D.light_bg(n),
        "[말할 내용] 아래 탭 막대는 휴대폰용 메인 메뉴다. 넓은 화면에서 아래 막대를 그대로 두면 눈과 손이 멀리 오간다.\n[클릭] 1 넓은 화면 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS: 좁은 화면(모바일 · 태블릿)에서 몇 개의 최상위 화면에 빨리 가게 하는 아래 고정 메뉴, 아래 자리는 엄지가 닿기 좋다. 화면이 충분히 넓으면 쓰지 않고 메인 메뉴를 쓴다. Android: Navigation bar 는 좁은(compact) 창에 쓴다. Apple: 탭은 이동에 쓰고 동작에는 쓰지 않는다(지금 화면의 동작은 도구 막대).\n"
        "[우리 판단] ‘600px’ 경계는 원문에 없다 — TAESTEP 이 쓰는 휴대폰 경계(600px 미만)를 예로 든 것. 견본 메뉴 이름은 예시.\n" + SRC)


# ------------------------------------------------------------------ 4 다섯 칸
@D.add
def five(n, N):
    p = "fv"; els = D.chrome(n, N, "탭 막대 2 — 칸 수와 자리") + [D.H1(p, "칸은 다섯 개까지, 홈은 맨 왼쪽에 둡니다")]
    els += mock(p, "견본 — 다섯 칸과 일곱 칸")
    els.append(cap(p, 150, 300, 360, "다섯 칸 — 같은 너비", ok=True))
    els += phone(p, 150, 344, title="홈", tabs=TABS5, sel=0, lines=6)
    els.append(cap(p, 560, 300, 360, "일곱 칸 — 이름이 잘린다", ok=False, step=1))
    els += phone(p, 560, 344, title="홈", tabs=["홈", "교…", "일…", "알…", "자…", "설…", "전…"], sel=0, lines=6, step=1, anim="fade")
    els += panel(p, "가장 위 단계 화면이 3~5개일 때. 모든 칸은 같은 너비 · 높이. 홈은 맨 왼쪽, ‘전체 메뉴’ 칸은 맨 오른쪽.",
                 "여섯 칸 이상을 우겨 넣는 것. 넘치는 화면은 맨 끝 ‘전체’(더 보기) 칸 안으로 보낸다.",
                 "아래 탭 막대는 5칸 이내, 같은 너비.\n홈은 맨 왼쪽, 전체 메뉴는 맨 오른쪽.\n나머지 메뉴는 ‘전체’ 안에 넣어 줘.")
    els += D.band(p, "여섯째 메뉴가 생기면 칸을 늘리지 않습니다 — ‘전체’ 칸 하나가 나머지를 모두 맡습니다", 3)
    return D.slide("five", els, D.light_bg(n),
        "[말할 내용] 칸이 늘수록 한 칸이 좁아져 누르기 어렵고 이름이 잘린다. 다섯에서 멈추고 나머지는 ‘전체’로.\n[클릭] 1 일곱 칸 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS: 항목 5개 이내, 모든 항목 같은 너비 · 높이, 홈은 가장 왼쪽 · 전체 메뉴는 가장 오른쪽. Android: 같은 비중의 목적지 3~5개. Apple: 숫자 상한은 적지 않았으나 적을수록 쉽다고 하고, 자리가 모자라면 iOS 는 끝 칸이 ‘More(더 보기)’가 된다. iPad 에서 사용자가 탭을 고르게 할 때 기본 묶음은 5개 이하.\n"
        "[우리 판단] 일곱 칸 견본의 ‘교…’ 는 잘린 모습을 보이려고 그린 나쁜 예. 견본 이름은 예시.\n" + SRC)


# ------------------------------------------------------------------ 5 고른 칸 · 이름
@D.add
def selected(n, N):
    p = "sl"; els = D.chrome(n, N, "탭 막대 3 — 고른 칸과 이름") + [D.H1(p, "고른 칸은 모양으로 알리고, 이름은 자르지 않습니다")]
    els += mock(p, "견본 — 크게 본 탭 막대")
    els += [S(p, 140, 310, 800, 150, PALE, radius=12, anim="fade")]
    cw = 160
    for k, t in enumerate(TABS5):
        cx = 140 + k * cw; on = k == 1
        if on: els.append(S(p, cx + 40, 310, 80, 7, ORG, shape="rect", radius=3, step=1, anim="wipe", dur=0.4))
        els.append(S(p, cx + 58, 334, 44, 44, WHITE, radius=11, stroke=MUT, sw=4, anim="fade"))
        if on: els.append(S(p, cx + 58, 334, 44, 44, NAVY, radius=11, step=1, anim="pop", dur=0.4, delay=0.1))
        els.append(T(p, cx, 392, cw, 48, t, fs=30, color=NAVY if on else MUT, weight=900 if on else 500, align="center", lh=1.2, anim="fade"))
    els += [T(p, 140, 480, 800, 44, "안 고른 칸 = 선 아이콘 · 고른 칸 = 채운 아이콘 + 표시 줄", fs=25, color=INK, weight=700, lh=1.3, step=1, anim="fade", delay=0.2)]
    good = [("교육", True), ("내 일정", True), ("교육과정 안…", False)]
    for k, (t, ok) in enumerate(good):
        x = 140 + k * 270
        els += [T(p, x, 560, 250, 64, t, fs=28, color=NAVY if ok else RED, weight=800, align="center", valign="middle", fill=PALE if ok else "#FBEDEA", radius=10, pad=0, lh=1.0, step=1, anim="rise", dur=0.4, delay=round(0.25 + k * 0.08, 2)),
                cap(p, x, 632, 250, "한두 낱말" if ok else "자른 이름", ok=ok, step=1, delay=round(0.3 + k * 0.08, 2))]
    els += num(p, 140, 706, "1~2", "낱말 — 아이콘과 이름을 함께") + num(p, 140, 774, "붉은 점", "배지는 꼭 알릴 것이 있을 때만", delay=0.1)
    els += panel(p, "모든 칸에 아이콘 + 이름. 고른 칸은 채운 아이콘과 표시 줄을 함께 써서 색을 못 가려도 알게 한다.",
                 "아이콘만 두기, 이름 자르기 · 말줄임. 안 고른 칸 하나만 다른 색으로 튀게 하기. 칸마다 붙인 배지.",
                 "탭마다 아이콘 + 한두 낱말 이름.\n고른 칸은 채운 아이콘 + 표시 줄.\n이름을 자르지 말고 낱말을 바꿔 줘.")
    els += D.band(p, "이름이 칸에 안 들어가면 글자를 줄이지 말고, 더 짧은 낱말을 찾습니다", 3)
    return D.slide("selected", els, D.light_bg(n),
        "[말할 내용] 아이콘만으로는 뜻이 갈린다. 이름을 붙이고, 지금 칸은 모양(채움 · 줄)으로 알린다.\n[클릭] 1 고른 칸 표시 + 이름 견본 + 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS: 아이콘과 이름을 함께, 이름은 1~2 낱말, 자르거나 말줄임하지 않고 번역해도 들어가야 한다. 안 고른 칸은 선(라인) 아이콘, 고른 칸은 채운 아이콘이며 표시(인디케이터)를 더할 수 있다 — 둘 다 권장. 안 고른 칸 하나만 다른 색으로 두지 않는다. 배지는 새 정보나 필요한 행동을 알릴 때. 웹은 nav 영역과 지금 칸의 aria-current=\"page\".\n"
        "Apple: 이름을 붙이고 되도록 한 낱말, 채운 기호(SF Symbols) 권장, 배지는 꼭 필요한 정보에만(붉은 타원에 흰 숫자 · 느낌표).\n"
        "[우리 판단] ‘낱말을 바꾼다’는 풀이, 견본의 이름. 아이콘은 실제 그림 대신 네모로 그렸다.\n" + SRC)


# ------------------------------------------------------------------ 6 항상 보이게
@D.add
def visible(n, N):
    p = "vs"; els = D.chrome(n, N, "탭 막대 4 — 늘 같은 자리") + [D.H1(p, "스크롤해도 탭 막대는 사라지지 않습니다")]
    els += mock(p, "견본 — 목록 화면과 그 안쪽 화면")
    els.append(cap(p, 150, 300, 360, "내려 읽어도 아래에 그대로", ok=True))
    els += phone(p, 150, 344, title="교육", tabs=TABS5, sel=1, lines=7)
    els.append(cap(p, 560, 300, 360, "안쪽 화면 — 숨겨도 된다", step=1))
    els += phone(p, 560, 344, title="3기 일정", back=True, lines=9, step=1, anim="fade")
    els += panel(p, "가장 위 단계 화면에서는 늘 아래에 고정. 한 단계 들어간 안쪽 화면에서는 숨겨도 된다(뒤로 가기가 대신한다).",
                 "스크롤하면 사라지거나 자리를 옮기는 막대. 내용이 없다고 칸을 끄거나 감추기 — 칸은 두고 그 화면에서 까닭을 알린다.",
                 "탭 막대는 아래에 고정, 스크롤해도\n숨기지 말 것. 빈 화면도 칸은 그대로\n두고 ‘아직 없음 + 할 일’을 보여 줘.")
    els += D.band(p, "자리가 바뀌는 메뉴는 매번 다시 찾아야 합니다 — 같은 자리에 있어야 손이 기억합니다", 3)
    return D.slide("visible", els, D.light_bg(n),
        "[말할 내용] 스크롤하면 숨는 막대는 화면을 넓게 쓰는 대신 길을 감춘다. 공식 안내서는 셋 다 ‘보이게 둔다’ 쪽이다.\n[클릭] 1 안쪽 화면 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS: 아래에 고정하고 스크롤로 숨기거나 옮기지 않는다. 하위 단계 화면에서 숨기는 것은 괜찮다. Apple: 탭 막대는 보이게 둔다(예외 — 막대를 덮는 모달 화면). 탭 단추를 끄거나 숨기지 않는다, 내용이 없으면 그 구역이 왜 비었는지 설명한다. Android: 목적지는 앱 화면 전체에서 한결같아야 한다.\n"
        "[우리 판단] 결론 띠의 ‘손이 기억한다’는 풀이. 빈 화면에 ‘다음에 할 일’을 함께 두는 것은 TAESTEP 앱 꾸밈 기준 5번과 같은 방향.\n" + SRC)


# ------------------------------------------------------------------ 7 뒤로 자리
@D.add
def backpos(n, N):
    p = "bp"; els = D.chrome(n, N, "뒤로 가기 1 — 자리와 모양") + [D.H1(p, "뒤로 가기는 왼쪽 위, 화면 제목과 나란히 둡니다")]
    els += mock(p, "견본 — 뒤로와 닫기는 다른 단추")
    els.append(cap(p, 150, 300, 360, "뒤로 ‹ — 앞 화면으로"))
    els += phone(p, 150, 344, title="3기 일정", back=True, lines=9)
    els.append(S(p, 156, 356, 54, 64, "#FFF3EA", radius=12, stroke=ORG, sw=4, step=1, anim="pop", dur=0.4))
    els.append(T(p, 160, 360, 50, 56, "‹", fs=44, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade"))
    els.append(cap(p, 560, 300, 360, "닫기 × — 하던 일을 그만둠", step=1))
    els += phone(p, 560, 344, title="일정 추가", close=True, lines=9, step=1, anim="fade")
    els.append(S(p, 852, 354, 64, 68, "#FFF3EA", radius=12, stroke=ORG, sw=4, step=1, anim="pop", dur=0.4, delay=0.1))
    els.append(T(p, 856, 360, 50, 56, "×", fs=38, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.1))
    els += panel(p, "안쪽 화면에 들어갔을 때. 위 줄 왼쪽에 ‹ 와 지금 화면 제목을 함께 둔다. 가는 곳은 바로 앞 화면이나 한 단계 위.",
                 "뒤로와 닫기 · 취소를 한 단추로 겸하는 것. 앱을 처음 열면 나오는 시작 화면에 ‘위로’ 단추를 두는 것.",
                 "안쪽 화면 왼쪽 위에 ‹ + 화면 제목.\n닫기(×) · 취소와는 따로 두고,\n시작 화면에는 뒤로 단추를 두지 말 것.")
    els += D.band(p, "‹ 는 ‘돌아간다’, × 는 ‘그만둔다’ — 뜻이 다르니 자리도 모양도 다르게 둡니다", 3)
    return D.slide("backpos", els, D.light_bg(n),
        "[말할 내용] 뒤로 가기는 찾지 않아도 손이 가는 자리에 둔다. 닫기와 섞이면 눌렀을 때 무슨 일이 날지 모른다.\n[클릭] 1 표시 + 닫기 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 뒤로가기 버튼: 구성 = 뒤로 단추 + 지금 화면 제목, 항상 위 줄의 왼쪽, 기본 목적지는 앞에 본 화면 또는 위 단계, 닫기 · 취소 단추와 구실이 겹치지 않게 떼어 둔다. KRDS 헤더: 모바일은 내용 화면에 들어가면 왼쪽에 뒤로 단추. Android: ‘위로(Up)’ 단추는 시작 화면에 보이지 않는다(위로는 앱 밖으로 나가지 않는다).\n"
        "[우리 판단] ‘‹ = 돌아간다, × = 그만둔다’는 풀이. 닫기를 오른쪽에 그린 것은 견본의 배치(원문은 ‘떼어 둔다’까지만).\n" + SRC)


# ------------------------------------------------------------------ 8 같은 결과
@D.add
def same(n, N):
    p = "se"; els = D.chrome(n, N, "뒤로 가기 2 — 어느 뒤로든 같은 결과") + [D.H1(p, "화면의 ‹ 와 기기의 뒤로는 같은 곳으로 갑니다")]
    els.append(D.card(p, 110, 240, 1700, 420, anim="fade", dur=0.4))
    els.append(T(p, 136, 256, 900, 40, "팝업이 열린 화면에서 ‘뒤로’를 했을 때", fs=24, color=MUT, weight=700, anim="fade"))

    def box(x, y, t, c=PALE, tc=NAVY, **kw):
        return [T(p, x, y, 300, 76, t, fs=26, color=tc, weight=800, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.15, **kw)]
    rows = [("화면의 ‹ 단추", "팝업만 닫힌다", True, 1), ("기기의 뒤로 · 손짓", "팝업만 닫힌다", True, 1), ("기기의 뒤로 · 손짓", "화면째 나가 버린다", False, 2)]
    for k, (who, res, ok, st) in enumerate(rows):
        y = 312 + k * 108
        o = dict(step=st, anim="rise", dur=0.45, delay=round((k % 2) * 0.1, 2))
        els += [T(p, 150, y, 330, 76, who, fs=27, color=NAVY, weight=800, valign="middle", lh=1.2, **o)]
        els += box(490, y, "상세 + 팝업", **o)
        els.append(L(p, 806, y + 38, 110, 0, stroke=ORG if ok else RED, sw=5, **o))
        els += box(932, y, res, c="#E9F4EE" if ok else "#FBEDEA", tc="#1E6B4A" if ok else RED, **o)
        els.append(T(p, 1260, y, 520, 76, ("○ 같은 결과" if k < 2 else "× 단추와 다른 결과 — 어느 쪽을 눌러야 할지 모른다"), fs=26, color="#1E6B4A" if ok else RED, weight=800, valign="middle", lh=1.25, **o))
    pr = [("시작 화면은 하나", "앱을 열면 늘 같은 화면. 거기서 뒤로 = 앱 나가기"),
          ("‘위로’는 앱을 안 나간다", "앱 안에서는 위로와 뒤로가 같게 움직인다"),
          ("링크로 들어와도 길이 있다", "알림 · 링크로 안쪽에 바로 와도 뒤로 가면 시작 화면")]
    for k, (t, d) in enumerate(pr):
        x = 110 + k * 573
        els += [D.card(p, x, 680, 553, 190, step=3, anim="rise", dur=0.45, delay=round(k * 0.1, 2)),
                T(p, x + 24, 696, 505, 50, t, fs=30, color=NAVY, weight=800, lh=1.2, step=3, anim="fade", delay=round(0.1 + k * 0.1, 2)),
                T(p, x + 24, 752, 505, 100, d, fs=25, color=INK, weight=500, lh=1.4, step=3, anim="fade", delay=round(0.15 + k * 0.1, 2))]
    els += D.band(p, "뒤로 가기는 눌러 보기 전에 결과를 알 수 있어야 합니다 — 그래야 마음 놓고 들어갑니다", 4)
    return D.slide("same", els, D.light_bg(n),
        "[말할 내용] 사람은 화면의 ‹ 와 기기의 뒤로(안드로이드 뒤로 손짓 · 브라우저 뒤로)를 가려 쓰지 않는다. 둘의 결과가 다르면 한쪽은 ‘사고’가 된다.\n[클릭] 1 같은 결과 두 줄, 2 다른 결과(나쁜 예), 3 Android 의 원칙 셋, 4 결론 띠.\n"
        "[사실 — 원문] KRDS 뒤로가기 버튼: 가는 곳을 예측할 수 있어야 한다. 앱 안의 뒤로와 시스템 뒤로 · 손짓은 되도록 같게 움직여야 하고 서로 다른 결과를 내면 안 된다(원문의 예 — 한쪽은 팝업을 닫고 다른 쪽은 화면을 떠남).\n"
        "Android 「Principles of navigation」: 시작 목적지는 고정이고 거기서 뒤로 가면 앱을 나간다 / 위로(Up)와 뒤로(Back)는 앱 안에서 같게 움직인다 / 위로는 앱을 나가지 않는다(시작 화면에는 위로 단추가 없다) / 딥 링크로 들어오면 손으로 찾아 들어온 것처럼 뒤로 갈 길(시작 화면 + 그 화면)을 만들어 둔다.\n"
        "[우리 판단] 아래 세 칸의 우리말 이름과 풀이, 결론 띠. 브라우저 뒤로 단추를 같은 묶음으로 든 것은 우리 풀이(KRDS 원문은 ‘시스템 뒤로 · 제스처’).\n" + SRC)


# ------------------------------------------------------------------ 9 경고
@D.add
def warn(n, N):
    p = "wr"; els = D.chrome(n, N, "뒤로 가기 3 — 쓰던 것은 묻는다") + [D.H1(p, "쓰던 내용이 사라질 때는 나가기 전에 반드시 묻습니다")]
    els += mock(p, "견본 — 입력하다가 뒤로를 눌렀을 때")
    els += phone(p, 150, 300, h=550, title="교육 신청", back=True, lines=10)
    els.append(cap(p, 550, 300, 390, "‹ 를 누르면", step=1))
    els += [S(p, 550, 350, 390, 330, WHITE, radius=16, stroke=NAVY, sw=4, step=1, anim="rise", dur=0.5),
            T(p, 574, 370, 342, 96, "쓰던 내용이<br>사라집니다", fs=32, color=NAVY, weight=900, lh=1.3, step=1, anim="fade", delay=0.1),
            T(p, 574, 474, 342, 80, "신청서를 저장하지 않고<br>나갈까요?", fs=24, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=0.15),
            T(p, 574, 586, 164, 68, "나가기", fs=26, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=0.2),
            T(p, 752, 586, 164, 68, "계속 쓰기", fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=0.2),
            T(p, 550, 700, 390, 120, "기기의 뒤로 · 손짓에도<br>같은 창이 떠야 한다", fs=26, color=ORG, weight=800, align="center", lh=1.4, step=1, anim="fade", delay=0.3)]
    els += panel(p, "신청서 · 입력 칸처럼 진행 중인 내용이 뒤로 가면 사라지는 화면. 나가기 전에 알리는 것은 선택이 아니라 필수.",
                 "잃을 것이 없는 화면에서까지 묻는 것. ‘확인 / 취소’처럼 무슨 일이 나는지 모르는 단추 이름.",
                 "입력 중에 뒤로 가면 확인 창을 띄워 줘.\n단추는 ‘계속 쓰기 · 나가기’,\n기기의 뒤로 · 손짓에도 똑같이.")
    els += D.band(p, "한 번 날린 신청서는 다시 쓰지 않습니다 — 묻는 한 번이 가장 싼 안전장치입니다", 3)
    return D.slide("warn", els, D.light_bg(n),
        "[말할 내용] 뒤로 가기의 가장 큰 사고는 쓰던 내용을 잃는 것. KRDS 는 이 경고를 필수로 적었다.\n[클릭] 1 확인 창 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] KRDS 뒤로가기 버튼: 진행 중인 내용(신청 · 입력한 자료)을 잃게 되면 경고한다 — 경고는 필수. 앱 안 뒤로와 시스템 뒤로 · 손짓의 결과가 달라서는 안 된다.\n"
        "[우리 판단] 단추 이름(‘계속 쓰기 · 나가기’), ‘잃을 것이 없는 화면에서는 묻지 않는다’, 결론 띠는 이 교안의 풀이. 확인 창의 말은 U8(화면 글쓰기)에서 따로 다룰 주제.\n"
        "[우리 것] TAESTEP 실내 지도는 창을 닫을 때 경고가 있다(저장소 기록). 다른 입력 화면은 확인하지 않았다.\n" + SRC)


# ------------------------------------------------------------------ 10 미리 보이는 뒤로
@D.add
def predictive(n, N):
    p = "pd"; els = D.chrome(n, N, "뒤로 가기 4 — 미리 보이는 뒤로(안드로이드)") + [D.H1(p, "손을 떼기 전에 돌아갈 화면을 미리 보여 줍니다")]
    els += mock(p, "견본 — 화면 가장자리를 밀고 있는 동안")
    els.append(cap(p, 150, 300, 360, "밀기 전"))
    els += phone(p, 150, 344, title="3기 일정", back=True, lines=9)
    els.append(cap(p, 560, 300, 360, "미는 중 — 뒤 화면이 비친다", step=1))
    els += phone(p, 560, 344, title="교육", tabs=TABS5, sel=1, lines=7, step=1, anim="fade")
    els += [S(p, 606, 370, 324, 372, WHITE, radius=26, stroke=ORG, sw=5, step=1, anim="rise", dur=0.6, delay=0.2),
            T(p, 620, 384, 50, 56, "‹", fs=40, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.3),
            T(p, 668, 384, 240, 56, "3기 일정", fs=26, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=0.3)]
    els += bars(p, 628, 460, 280, 6, gap=36, h=14, step=1, anim="fade", delay=0.3)
    els += panel(p, "안드로이드 앱. 뒤로 손짓을 시작하면 지금 화면이 90%로 줄며 돌아갈 화면이 비친다 — 떼면 가고, 되돌리면 취소.",
                 "화면 양옆 손짓 자리에 단추 · 끌기 요소를 두는 것. 앱이 뒤로를 가로채 엉뚱한 곳으로 보내는 것.",
                 "안드로이드는 미리 보이는 뒤로를 켜 줘.\n화면 양옆 가장자리(손짓 자리)에는\n단추나 끌어 옮기는 것을 두지 말 것.")
    els += D.band(p, "뒤로 가기가 불안한 까닭은 ‘어디로 갈지 모름’ — 미리 보이면 그 불안이 사라집니다", 3)
    return D.slide("predictive", els, D.light_bg(n),
        "[말할 내용] 요즘 안드로이드는 뒤로 손짓을 하는 동안 돌아갈 곳을 미리 보여 준다(predictive back). 8장의 ‘예측 가능’을 기기가 눈으로 보여 주는 방식이다.\n[클릭] 1 미는 중 견본 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문 · Android 「Predictive back」] 사용자가 손을 떼어 확정하기 전에, 미는 동안 목적지를 보여 준다. 전체 화면은 나가는 쪽이 100% → 90% 로 줄고 들어오는 쪽이 110% → 100%, 진행 35% 지점에서 바뀌며, 취소하면 원래대로 돌아간다. 시스템 손짓 영역 아래에 누르는 자리를 두지 않는다. 앱 창을 닫는 것은 시스템만 한다.\n"
        "[우리 판단] 결론 띠의 ‘불안’ 풀이. 견본은 줄어든 화면과 비치는 뒤 화면을 도형으로 흉내 낸 것(실제 움직임 아님 — 지금 엔진에 손짓 시연이 없다).\n"
        "[확인 필요] iOS 의 가장자리 밀어 뒤로 가기는 이번에 원문을 읽지 않았다. 웹앱(PWA)에서 이 기능이 어떻게 보이는지도 확인하지 않았다.\n" + SRC)


# ------------------------------------------------------------------ 11 고르는 법
@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "고르는 법 — 휴대폰 화면을 짤 때") + [D.H1(p, "가장 위 화면의 수와 깊이로 휴대폰 메뉴를 정합니다")]
    rows = [("가장 위 화면이 3~5개", "아래 탭 막대", "같은 너비 · 홈은 왼쪽 · 스크롤해도 고정", 1),
            ("가장 위 화면이 6개 이상", "탭 4칸 + ‘전체’", "나머지는 전체 메뉴 안으로", 1),
            ("가장 위 화면이 1~2개", "탭 막대 없음", "머리줄의 제목과 단추로 충분", 0),
            ("한 단계 들어간 화면", "‹ + 화면 제목", "왼쪽 위 · 탭 막대는 숨겨도 됨", 0),
            ("입력 · 신청 화면", "‹ + 나가기 전 확인", "기기의 뒤로에도 같은 창", 1),
            ("겹쳐 뜬 판 · 팝업", "× 닫기", "뒤로를 누르면 판만 닫힌다", 0),
            ("화면이 넓어졌다", "위쪽 메인 메뉴", "탭 막대는 좁은 화면 전용", 0)]
    for k, (cond, part, rule, hot) in enumerate(rows):
        y = 244 + k * 92; dl = round(k * 0.08, 2)
        els += [S(p, 110, y, 560, 80, PALE, radius=12, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, 134, y, 520, 80, cond, fs=27, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.05),
                L(p, 682, y + 40, 60, 0, stroke=ORG if hot else GRY, sw=5, step=2, anim="wipe", dur=0.3, delay=dl),
                S(p, 754, y, 380, 80, ORG if hot else NAVY, radius=12, step=2, anim="rise", dur=0.45, delay=dl + 0.05),
                T(p, 754, y, 380, 80, part, fs=28, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=2, anim="fade", delay=dl + 0.1),
                T(p, 1160, y, 650, 80, rule, fs=26, color=INK, weight=500, valign="middle", lh=1.2, step=2, anim="fade", delay=dl + 0.15)]
    els += D.band(p, "먼저 가장 위 화면을 셉니다 — 다섯을 넘으면 칸을 늘리지 말고 ‘전체’ 하나에 모읍니다", 3)
    return D.slide("choose", els, D.light_bg(n),
        "[말할 내용] 3~10장을 한 장으로. 왼쪽 조건을 세고 오른쪽을 고른다.\n[클릭] 1 조건 일곱 줄, 2 고를 것과 규칙, 3 결론 띠.\n"
        "[사실 — 원문] 5개 이내 · 홈 왼쪽 · 전체 메뉴 오른쪽 · 고정 · 하위 화면에서는 숨김 가능 · 넓은 화면은 메인 메뉴(KRDS 탭바), 3~5개(Android), 왼쪽 위 뒤로 + 제목 · 경고 필수 · 팝업을 닫는 결과가 뒤로마다 같아야 함(KRDS 뒤로가기 버튼).\n"
        "[우리 판단] ‘6개 이상이면 4칸 + 전체’, ‘1~2개면 탭 막대 없음’은 원문 기준(5개 이내 · 3~5개)을 풀어 쓴 것. 일곱 줄로 묶은 표도 우리 정리.\n" + SRC)


# ------------------------------------------------------------------ 12 우리 자료
@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리 화면에는 이렇게 견주어 봅니다")]
    cols = [("TAESTEP 휴대폰 화면", [("메뉴 줄", "칸이 아홉 — 다섯을 넘으므로 아래 탭 막대로 바꾸지 않고, 옆으로 미는 줄 + ≡ 전체 메뉴 그대로"), ("뒤로", "각 화면 왼쪽 위에 있음 — 기기의 뒤로와 결과가 같은지는 점검할 거리"), ("경고", "실내 지도는 있음 · 다른 입력 화면은 확인 필요")], ORG),
            ("휴대폰 화면을 새로 만들 때", [("메뉴", "가장 위 화면 3~5개면 아래 탭 막대, 넘으면 4칸 + 전체"), ("뒤로", "왼쪽 위 ‹ + 제목 · 닫기 × 와 따로"), ("입력", "나가기 전 확인 창 — ‘계속 쓰기 · 나가기’")], NAVY),
            ("교육생에게 보내는 화면", [("한 화면으로", "안내 · 설문 링크는 들어갔다 나올 일이 없게"), ("이름 붙인 단추", "아이콘만 두지 않는다 — 한두 낱말"), ("아래쪽에 주 단추", "엄지가 닿는 자리에 ‘제출’ 하나")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5),
                S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"),
                T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 176
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)),
                    T(p, x + 24, y + 50, 505, 116, d, fs=25, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "기준에 맞추려고 메뉴를 줄이지는 않습니다 — 아홉 칸이면 탭 막대가 아니라 ‘전체 메뉴’가 답입니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 기준을 우리 화면에 대 본다. 이 교안은 앱을 바꾸지 않는다 — 견주어 본 결과만 적는다.\n[클릭] 1 TAESTEP, 2 새로 만들 때, 3 교육생 화면, 4 결론 띠.\n"
        "[우리 판단 — 전부] 이 장은 원문이 아니라 우리 자료에 대 본 풀이다.\n"
        "[TAESTEP 현재 상태 — 저장소 기록(CLAUDE.md)으로 확인] 위쪽 메뉴 줄은 [메뉴] 단추 + 홈 · 교안 · 드론 · 문서 · 지도 · 센터 · 전송 · 자료실(+ 스킨)이고, 600px 미만에서는 칸을 옆으로 민다. 각 화면 머리줄에 뒤로(a.back)가 있다. 실내 지도는 창을 닫을 때 경고한다. 사용자가 메뉴 순서 · 이름 · 칸 수를 바꾸지 말라고 정했으므로, 탭 막대 5칸 기준에 맞추자고 메뉴를 줄이는 제안은 하지 않는다.\n"
        "[확인 필요] 화면의 뒤로와 기기 뒤로의 결과가 같은지, 다른 입력 화면의 나가기 경고는 실제 휴대전화에서 눌러 보지 않았다. 점검은 「TAESTEP 화면 정기 개선」 몫.\n"
        "[교육생 화면] ‘아래쪽에 주 단추’는 KRDS 탭바의 ‘아래 자리는 엄지가 닿기 좋다’를 빌린 풀이.\n" + SCOPE)


# ------------------------------------------------------------------ 13 하지 말 것
@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "휴대폰에서 길을 잃게 하는 여섯 가지는 넣지 않습니다")]
    xs = [("스크롤하면 숨는 탭 막대", "길이 사라지고, 다시 올려야 나온다", "아래에 고정"),
          ("여섯 칸 넘는 탭 막대", "칸이 좁아져 잘못 누르고 이름이 잘린다", "4칸 + ‘전체’"),
          ("이름 없는 아이콘", "뜻을 저마다 다르게 읽는다", "아이콘 + 한두 낱말"),
          ("탭에 넣은 동작 단추", "이동인 줄 알고 눌렀는데 일이 벌어진다", "동작은 화면 안 단추로"),
          ("‹ 와 기기 뒤로가 다른 결과", "어느 쪽을 눌러야 할지 모른다", "둘 다 같은 곳으로"),
          ("묻지 않고 사라지는 입력", "한 번 날리면 다시 쓰지 않는다", "나가기 전 확인 창")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 92, 505, 84, why, fs=25, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "여섯 가지 모두 ‘다음에 무슨 일이 날지 모르게’ 만듭니다 — 휴대폰에서는 그것이 곧 길 잃음입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’ 가운데 가장 흔한 여섯.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — 원문] 스크롤로 숨기지 않는다 · 5개 이내 · 아이콘과 이름 함께 · 이름을 자르지 않는다(KRDS 탭바) / 탭은 이동용이지 동작용이 아니다(Apple) / 앱 안 뒤로와 시스템 뒤로가 다른 결과를 내면 안 된다 · 내용이 사라지면 경고 필수(KRDS 뒤로가기 버튼).\n"
        "[우리 판단] 각 칸의 까닭 문장과 ‘대신 할 것’의 표현, 결론 띠.\n" + SRC)


# ------------------------------------------------------------------ 14 지시문
@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "휴대폰 화면을 맡길 때는 이 네 문장을 붙입니다")]
    cs = [("탭 막대를 만들 때", "아래 탭 막대는 5칸 이내 · 같은 너비. 홈은 맨 왼쪽, 전체 메뉴는 맨 오른쪽.\n칸마다 아이콘 + 한두 낱말, 고른 칸은 채운 아이콘 + 표시 줄. 스크롤해도 고정."),
          ("뒤로 가기를 만들 때", "안쪽 화면 왼쪽 위에 ‹ + 화면 제목. 닫기(×)와는 따로.\n화면의 ‹ 와 기기의 뒤로 · 손짓이 같은 곳으로 가게 해 줘."),
          ("입력 화면일 때", "쓰던 내용이 있으면 나가기 전에 확인 창. 단추는 ‘계속 쓰기 · 나가기’.\n잃을 내용이 없으면 묻지 말고 바로 돌아가게."),
          ("점검을 맡길 때", "이 화면을 390×844 로 띄워 탭 칸 수 · 이름 잘림 · 스크롤 때 막대 위치 ·\n‹ 와 브라우저 뒤로의 결과 · 입력 중 나가기 경고를 표로 먼저 보여 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 300, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"),
                D.code(p, 430, y, 1380, 146, c, fs=26, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘모바일도 잘 되게’가 아니라 ‘5칸 · 왼쪽 위 ‹ · 나가기 전 확인’ — 기준을 적어 시킵니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 복사해 쓰는 지시문 넷. 기준은 2장과 같다.\n[클릭] 1~4 지시문, 5 결론 띠.\n"
        "[우리 판단] 문장은 모두 새로 쓴 것. 실제로 넣어 결과를 견줘 보지는 않았다. ‘390×844’는 저장소의 기기별 점검 크기(휴대폰 세로).\n"
        "[함께 볼 것] 018(넓은 화면의 길 찾기 부품) · 012(요청서 여덟 칸).\n" + SRC)


# ------------------------------------------------------------------ 15 출처
@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준은 공식 안내서 원문, 견본과 풀이는 우리가 만들었습니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 탭바 · 뒤로가기 버튼 · 헤더 · 메인 메뉴(모바일 부분)<br>Apple Human Interface Guidelines 「Tab bars」", NAVY),
            ("원문 읽음", "Android 개발자 문서 — 「Principles of navigation」 · 「Predictive back」 ·<br>Compose 「Navigation bar」", NAVY),
            ("못 읽음", "WCAG 2.2 누르는 자리 크기(누리집이 열리지 않음) · Material Design 3 누리집 ·<br>iOS 의 밀어서 뒤로 가기 — 인용하지 않음", "#7C8AA3"),
            ("우리 판단", "견본 그림 전부 · 예시 이름 · ‘세 가지 약속’ · 11장 고르는 표 · 12장 견주기 ·<br>하지 말 것의 까닭 문장 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)),
                D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 25. — 실제 휴대전화에서 눌러 본 것이 아닙니다. 쓰기 전에 기기에서 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n· KRDS: krds.go.kr/html/site/component/ — component_12_07(탭바) · 12_02(뒤로가기 버튼) · 02_03(헤더) · 03_02(메인 메뉴). 2026-12-25 읽음.\n"
        "· Apple: developer.apple.com/design/human-interface-guidelines/tab-bars (자료 파일로 읽음 — 본문의 약 4분의 3 을 글자 그대로 확인, 모범 사례 · 기기별 절 포함).\n"
        "· Android: developer.android.com/guide/navigation/principles · /design/ui/mobile/guides/patterns/predictive-back · /develop/ui/compose/components/navigation-bar.\n"
        "[확인하지 못한 것] WCAG 2.2 의 누르는 자리 최소 크기 원문(w3.org 가 열리지 않음 — 화면에 크기 숫자를 넣지 않았다), Material Design 3 누리집, iOS 밀어서 뒤로 가기, 실제 휴대전화 · 사파리 · 갤럭시탭 화면, TAESTEP 의 뒤로 가기 실제 동작.\n"
        "[다음에 볼 것] 아래 판(바텀시트) · 토스트 · 스낵바(KRDS 모바일 항목 — U3 · U6), 누르는 자리 크기(U6 — w3.org 가 열리면), 확인 창의 말(U8).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
