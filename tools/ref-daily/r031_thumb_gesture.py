#!/usr/bin/env python3
# 레퍼런스 031 · 엄지와 손짓 — 2026-12-27 (UI · UX 레퍼런스 교안 8회차 · 갈래 U6 휴대폰과 터치 · 사용자 지정)
# 원문 읽음(2026-12-27): KRDS 플로팅 버튼 · 캐러셀 · 표 / Apple HIG Designing for iOS · Gestures · Accessibility · Context menus · Layout · Toolbars,
#   UIKit interactivePopGestureRecognizer · interactiveContentPopGestureRecognizer, SwiftUI swipeActions / Android 손짓 탐색 · 길게 누르기 · 화면 방향.
#   후버(UXmatters 2013 · 2017) · 닐슨 노먼 그룹(contextual swipe) · W3C WCAG 2.2 해설(1.3.4 · 2.5.1) · Apple 지원(한 손으로 위쪽 닿기) — 모두 원문.
# 겹침 대조: 021(탭 막대 · 뒤로 단추 · 안드로이드 미리 보이는 뒤로) · 024(아래 판) · 030(눌리는 크기 · 끌어 놓기)은 다시 다루지 않는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("031", "레퍼런스 031 · 엄지와 손짓 — 닿는 자리에 두고, 손짓은 지름길로만",
         "한 손으로 쥔 휴대폰에서 무엇을 어디에 두고, 밀기 · 길게 누르기를 언제 쓰는지 정하는 기준", "레퍼런스 031 · 엄지와 손짓")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"
SRC = "[출처] 원문 읽음(2026-12-27): KRDS(krds.go.kr) 플로팅 버튼 · 캐러셀 · 표 / Apple Human Interface Guidelines 「Designing for iOS」 「Gestures」 「Accessibility」 「Context menus」 「Layout」 「Toolbars」, 개발 문서 interactivePopGestureRecognizer · interactiveContentPopGestureRecognizer · swipeActions / Android 개발자 문서(손짓 탐색 · 누르기와 길게 누르기 · 화면 방향)."
SUM = "[출처 — 원문 읽음] Steven Hoober, UXmatters 2013. 2.(쥐는 법 관찰) · 2017. 3.(Design for Fingers, Touch, and People 1) / Nielsen Norman Group 「Contextual Swipe」 / W3C WCAG 2.2 해설 1.3.4 · 2.5.1 / Apple 지원 「한 손으로 iPhone 화면 위쪽에 닿기」."
SCOPE = "[확인 범위] 견본은 모두 도형으로 그린 그림이라 실제로 밀리지 않는다. 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."
_PN = [0]


def panel(p, when, avoid, say):
    # 휴대폰 세로 「읽기 보기」가 되풀이되는 꼬리표를 빼지 않게 폭 없는 글자를 장마다 다르게 붙인다
    _PN[0] += 1; z = "\u200b" * _PN[0]; x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나" + z, fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때" + z, fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말" + z, fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]


def cap(p, x, y, w, txt, ok=None, **kw):
    c = NAVY if ok is None else (GRN if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)


def phone(p, x, y, w, h, **kw):
    """휴대폰 틀 — 테두리 + 흰 화면"""
    o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, NAVY, radius=34, **o), S(p, x + 10, y + 10, w - 20, h - 20, WHITE, radius=26, **o)]


def hand(p, x, y, **kw):
    o = dict(anim="pop", dur=0.35); o.update(kw)
    return [S(p, x - 34, y - 34, 68, 68, "#FFD9BF", shape="ellipse", radius=0, **o), S(p, x - 16, y - 16, 32, 32, ORG, shape="ellipse", radius=0, **o)]


def arr(p, x, y, w, left=False, **kw):
    """미는 방향 — 가운데가 y 인 화살 블록"""
    o = dict(anim="fade", rd=0); o.update(kw)
    if left: o["rot"] = 180
    return S(p, x, y - 20, w, 40, ORG, shape="arrow", radius=0, **o)


def row(p, x, y, w, t, h=64, fill=WHITE, c=INK, st=LINE, **kw):
    o = dict(anim="fade", rd=0); o.update(kw)
    return [T(p, x, y, w, h, t, fs=25, color=c, weight=700, valign="middle", fill=fill, radius=8, pad=16, lh=1.0, **o)] if st is None else [S(p, x, y, w, h, fill, radius=8, stroke=st, sw=2, **o), T(p, x + 16, y, w - 24, h, t, fs=25, color=c, weight=700, valign="middle", lh=1.0, **o)]


def btn(p, x, y, w, t, f=NAVY, c=WHITE, h=56, fs=25, **kw):
    o = dict(anim="fade", rd=0); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=800, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 031 · UI · UX · 2026. 12. 27.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "엄지가<br>닿는 곳에<br>둡니다", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 900, 100, "엄지와 손짓 —<br>닿는 자리에 두고, 손짓은 지름길로만", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    x, y = 1280, 130
    els += [S(p, x, y, 420, 780, "#2A3B57", radius=48, anim="rise", dur=0.6, delay=0.4), S(p, x + 14, y + 14, 392, 752, "#F6F8FC", radius=36, anim="rise", dur=0.6, delay=0.4)]
    for k, (t, f, c, h) in enumerate([("가끔 쓰는 것", GRY2, INK, 190), ("읽고 고르는 것", "#FFD9BF", INK, 270), ("자주 누르는 것", ORG, WHITE, 230)]):
        yy = y + 32 + [0, 202, 484][k]
        els.append(T(p, x + 32, yy, 356, h, t, fs=36, color=c, weight=900, align="center", valign="middle", fill=f, radius=22, pad=0, lh=1.0, anim="fade", delay=round(0.8 + k * 0.25, 2)))
    els += hand(p, 1640, 830, delay=1.7) + [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 8회차. 갈래 U6 「휴대폰과 터치」 — 사용자가 지정한 주제다.\n[앞 회차와 다른 점] 021 은 아래 탭 막대와 뒤로 가기 단추, 024 는 아래에서 올라오는 판, 030 은 눌리는 크기와 끌어 놓기를 다뤘다. 여기서는 손이 닿는 자리, 손짓, 가로로 돌렸을 때만 본다.\n[우리 판단] 표지의 세 칸 나눔.\n"
        + SRC + "\n" + SUM + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 자리 · 손짓 · 방향") + [D.H1(p, "자리는 엄지에, 큰길은 단추에 맡깁니다")]
    cols = [("자리", "가운데와 아래", "어디에 둘까", ["자주 하는 일은 가운데 · 아래", "떠 있는 단추는 오른쪽 아래", "지우기는 떼어 놓고 되묻기"], NAVY),
            ("손짓", "지름길로만", "어떻게 하게 할까", ["보이는 단추를 먼저 둔다", "길게 누르기는 덤으로", "화면 왼쪽 끝은 비워 둔다"], ORG),
            ("방향", "둘 다 되게", "돌리면 어떻게 되나", ["세로로 묶어 두지 않는다", "가로에서는 양옆이 엄지 자리", "카메라 구멍 · 모서리를 피한다"], NAVY)]
    for k, (t, key, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                D.tag(p, x + 28, 266, 130, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 510, 90, key, fs=56, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 424, 497, 50, d, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 440, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "손짓을 몰라도 할 일을 끝낼 수 있으면 된 화면입니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 휴대폰을 꺼내 한 손으로 쥐어 보게 한다. 엄지가 편하게 가는 곳과 억지로 뻗는 곳을 직접 느끼게 한다.\n[클릭] 1 세 갈래, 2 기준 셋씩, 3 결론 띠.\n"
        "[사실 — Apple Designing for iOS 원문] 화면 가운데나 아래에 있는 것이 대체로 더 쉽고 편하게 닿는다.\n[사실 — Apple Accessibility 원문] 핵심 기능은 한 가지 몸짓에만 기대지 않는다. 손짓에는 화면에 보이는 다른 길을 함께 둔다.\n[우리 판단] 세 갈래 틀과 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def grip(n, N):
    p = "gr"; els = D.chrome(n, N, "자리 1 — 쥐는 법") + [D.H1(p, "쥐는 법은 하나가 아니고, 자꾸 바뀝니다")]
    cs = [("한 손", "49", "쥔 손의 엄지로 누른다", [(160, 260)], ORG), ("받치고", "36", "두 손으로 받치고 한 손만 누른다", [(100, 170)], NAVY), ("두 손", "15", "양쪽 엄지로 누른다", [(38, 260), (162, 260)], NAVY)]
    for k, (t, v, d, hs, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 440, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if k == 0 else {}))] + phone(p, x + 30, 270, 200, 370, delay=dl)
        for j in range(3): els.append(S(p, x + 58, 316 + j * 44, 144 - j * 26, 14, GRY2, shape="rect", radius=7, anim="fade", delay=dl))
        for hx, hy in hs: els += hand(p, x + 30 + hx, 270 + hy + 40, delay=dl + 0.3)
        els += [T(p, x + 256, 276, 280, 52, t, fs=38, color=c, weight=900, lh=1.2, anim="fade", delay=dl), T(p, x + 256, 346, 280, 130, v + '<span style="font-size:44px">%</span>', fs=100, color=c, weight=900, lh=1.1, step=1, anim="fade", delay=dl),
                T(p, x + 256, 500, 280, 130, d, fs=28, color=INK, weight=600, lh=1.4, anim="fade", delay=dl)]
    els += [S(p, 110, 704, 1700, 166, SOFT, radius=16, stroke="#F2C9AE", sw=2, step=2, anim="rise", dur=0.45),
            T(p, 140, 722, 1640, 130, "읽는 법 — 2013년까지 두 달 동안 길 · 역 · 카페에서 화면을 만지던 780명을 눈으로 본 관찰입니다.<br>비율을 외우기보다 <b>‘쥐는 법은 몇 초마다도 바뀐다’</b>를 가져옵니다.", fs=29, color=INK, weight=600, valign="middle", lh=1.5, step=2, anim="fade", delay=0.1)]
    els += D.band(p, "한 가지 쥐는 법에 맞추지 말고, 어느 손으로도 되는지 봅니다", 3)
    return D.slide("grip", els, D.light_bg(n),
        "[말할 내용] 숫자보다 ‘바뀐다’가 핵심이다. 걸을 때 · 앉았을 때 · 무전기를 들었을 때 모두 다르게 쥔다.\n[클릭] 1 비율, 2 읽는 법, 3 결론 띠.\n[언제 쓰나] 휴대폰 화면의 배치를 처음 정할 때. [피할 때] 이 숫자를 ‘지금 우리 교육생의 비율’로 말하기.\n"
        "[사실 — 후버 2013 원문] 2013. 1. 8.까지 두 달 동안 거리 · 공항 · 정류장 · 카페 · 열차에서 1,333번 관찰했고, 그 가운데 화면을 만지던 사람이 780명이다. 한 손 49%, 받치고 36%(그중 엄지 72% · 손가락 28%), 두 손 15%. 쥐는 법은 가만히 있지 않고 때로는 몇 초마다 바뀐다.\n"
        "[읽을 때 조심 — 같은 글] 태블릿은 빠졌고 가장 큰 기기가 갤럭시 노트 2였다. 글쓴이도 궁극의 연구로 여기지 않는다고 적었다. 집 · 사무실은 관찰하지 못했다.\n"
        "[사실 — 후버 2017 원문] 사람은 화면 가운데를 보고 누르기를 좋아하고, 가운데를 더 정확히 누른다.\n[사실 — Apple Designing for iOS 원문] 한 손이나 두 손으로 쥐고, 세로와 가로를 오간다.\n[우리 판단] 그림의 손 위치, 결론 띠.\n" + SUM)


@D.add
def reach(n, N):
    p = "rc"; els = D.chrome(n, N, "자리 2 — 닿는 곳") + [D.H1(p, "자주 하는 일은 가운데와 아래에 둡니다")]
    els += mock(p, "견본 — 오른손 한 손으로 쥐었을 때(단순하게 그린 그림)")
    els += phone(p, 160, 310, 320, 540)
    Z = ["222", "211", "100", "100", "210"]; C = {"0": MINT, "1": "#FFF0D6", "2": "#F6D9D5"}
    for r, zs in enumerate(Z):
        for c, z in enumerate(zs): els.append(S(p, 178 + c * 95, 328 + r * 101, 92, 98, C[z], shape="rect", radius=4, anim="fade", delay=round(0.1 + r * 0.06, 2)))
    els += hand(p, 414, 640, delay=0.6)
    for k, (t, d, f, st) in enumerate([("쉬움", "가운데 · 오른쪽 아래", MINT, GRN), ("보통", "조금 뻗는 곳", "#FFF0D6", "#A66A00"), ("어려움", "맨 위 · 반대쪽 구석", "#F6D9D5", RED)]):
        y = 340 + k * 110
        els += [S(p, 530, y, 60, 60, f, shape="rect", radius=6, stroke=st, sw=3, anim="fade", delay=0.3), T(p, 610, y - 8, 340, 40, t, fs=30, color=st, weight=900, lh=1.2, anim="fade", delay=0.3), T(p, 610, y + 32, 350, 40, d, fs=25, color=INK, weight=600, lh=1.2, anim="fade", delay=0.3)]
    els += [T(p, 520, 690, 430, 150, "왼손으로 쥐면 좌우가 뒤집힙니다.<br>양쪽 다 쉬운 곳은 <b>가운데 띠</b>입니다.", fs=26, color=NAVY, weight=700, valign="middle", lh=1.5, fill=PALE, radius=12, pad=18, step=1, anim="fade")]
    els += panel(p, "휴대폰으로 신청 · 확인 · 기록하는 화면. 가장 자주 누르는 것 하나를 먼저 정해 아래쪽에 두고, 읽을 것은 가운데에 둔다.",
                 "위쪽 구석에 [저장] · [다음] 두기. ‘아래가 좋다’며 단추를 모두 아래에 몰아 본문을 가리기.",
                 "390×844 화면에서 가장 자주 누르는 단추를 아래쪽 가운데나 오른쪽에 둬 줘. 왼손으로도 닿게 폭을 넓게 잡아 줘.")
    els += D.band(p, "맨 위 구석의 [저장]은 매번 손을 고쳐 쥐게 합니다", 3)
    return D.slide("reach", els, D.light_bg(n),
        "[말할 내용] 자기 휴대폰을 한 손으로 쥐고 맨 위 왼쪽 구석을 눌러 보게 한다.\n[클릭] 1 언제 · 피할 때 + 왼손 이야기, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Designing for iOS 원문] 가운데나 아래쪽에 있는 것이 대체로 더 쉽고 편하게 닿는다.\n[사실 — KRDS 플로팅 버튼 원문] 대부분의 사용자가 오른손 엄지로 조작하므로 우측 하단에 두는 것이 가장 안정적이다. 탭 막대가 있으면 겹치지 않게 그 위 오른쪽에 둔다.\n"
        "[갈리는 점] KRDS 는 오른쪽 아래, 후버(2017 원문)는 ‘첫째 내용은 가운데, 둘째 동작은 위 · 아래 가장자리’로 본다. 닿기 그림을 그대로 믿고 ‘왼쪽 위는 못 누른다’고 여기는 것도 틀렸다고 한다 → 넓은 단추를 아래 가운데에 두면 둘 다 만족한다(우리 판단).\n"
        "[알아 둘 것 — Apple 지원 원문] 아이폰에는 화면 위쪽 절반을 엄지 쪽으로 내려 주는 기능이 있다(설정 → 손쉬운 사용 → 터치). 켜야 쓸 수 있으니 이것만 믿고 위에 두지 않는다.\n[우리 판단] 열다섯 칸 그림은 이해를 돕는 단순 그림이고, 후버가 그대로 믿지 말라고 한 바로 그런 그림이다 — ‘못 닿는다’가 아니라 ‘고쳐 쥐게 된다’로 읽는다. 손 크기 · 휴대폰 크기마다 다르며 잰 값이 아니다.\n" + SRC + "\n" + SUM)


@D.add
def zones(n, N):
    p = "zn"; els = D.chrome(n, N, "자리 3 — 세 칸으로 나누기") + [D.H1(p, "위는 알림, 가운데는 내용, 아래는 할 일입니다")]
    rows = [("위", "보기만 하는 것", "제목 · 지금 상태 · 가끔 쓰는 설정", "[저장] · [다음]처럼 매번 누르는 것", NAVY, 190),
            ("가운데", "읽고 고르는 것", "목록 · 지도 · 사진 · 본문 — 줄 전체가 눌리게", "본문을 가리는 떠 있는 단추", NAVY, 190),
            ("아래", "가장 자주 하는 것", "가장 중요한 단추 하나 · 탭 막대 · 고르는 판", "큰 단추 바로 옆의 [지우기] · [나가기]", ORG, 190)]
    for k, (t, key, good, bad, c, h) in enumerate(rows):
        y = 240 + k * 214; dl = round(k * 0.1, 2)
        els += [D.card(p, 110, y, 1700, 200, anim="rise", dur=0.45, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                T(p, 110, y, 220, 200, t, fs=44, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=18, pad=0, lh=1.0, anim="fade", delay=dl),
                T(p, 366, y, 400, 200, key, fs=38, color=c, weight=900, valign="middle", lh=1.25, anim="fade", delay=dl),
                D.tag(p, 800, y + 30, 90, "둘 것" + "\u200b" * k, fill=GRN, step=1, anim="fade", delay=dl), T(p, 910, y + 24, 880, 56, good, fs=30, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=dl),
                D.tag(p, 800, y + 128, 90, "뺄 것" + "\u200b" * k, fill=RED, step=2, anim="fade", delay=dl), T(p, 910, y + 122, 880, 56, bad, fs=30, color=INK, weight=700, valign="middle", lh=1.2, step=2, anim="fade", delay=dl)]
    els += D.band(p, "지우기는 먼 구석에 숨기지 말고, 떼어 놓고 한 번 더 묻습니다", 3)
    return D.slide("zones", els, D.light_bg(n),
        "[말할 내용] 화면을 그리기 전에 종이에 세 칸을 긋고 할 일을 나눠 적으면 빠르다.\n[클릭] 1 둘 것, 2 뺄 것, 3 결론 띠.\n[언제 쓰나] 새 휴대폰 화면의 첫 스케치. [피할 때] 지도 · 사진 편집처럼 화면 전체를 손으로 다루는 화면에 떠 있는 단추를 얹기.\n"
        "[Claude 에게 시킬 말] 이 화면의 할 일을 ‘보기만 · 고르기 · 자주 누르기’로 나눈 표를 먼저 보여 주고, 위 · 가운데 · 아래에 배치해 줘. 지우기는 가장 자주 누르는 단추 바로 옆에 두지 말고, 누르면 한 번 더 물어봐 줘.\n"
        "[사실 — KRDS 플로팅 버튼 원문] 지도 · 캘린더 · 이미지 편집처럼 손짓이 많은 화면에서는 떠 있는 단추가 손동작이나 내용을 가려 적합하지 않다.\n[사실 — Apple Layout 원문] 중요한 것은 위쪽 · 앞쪽에 두어 읽는 차례를 따른다. — 읽을 것의 차례이고, 누를 것의 자리와는 다른 이야기다(우리 풀이).\n"
        "[사실 — 후버 2013 원문] 위험하거나 덜 중요한 기능을 닿기 어려운 왼쪽 위에 두는 방법은 권하지 않는다 — 쥐는 법이 바뀌면 그 자리도 쉬운 자리가 되기 때문이다.\n[우리 판단] 세 칸 나눔, 둘 것 · 뺄 것, 떼어 놓고 되묻기.\n[함께 볼 것] 지우기의 세기와 되돌리기는 030.\n" + SRC)


@D.add
def vocab(n, N):
    p = "vc"; els = D.chrome(n, N, "손짓 1 — 다들 아는 뜻") + [D.H1(p, "아는 손짓은 아는 뜻으로만 씁니다")]
    G = [("누르기", "고른다 · 연다", "어디서나", "tap"), ("밀기", "넘긴다 · 줄의 숨은 단추", "목록 · 사진", "swipe"), ("끌기", "옮긴다", "차례 바꾸기 · 지도", "drag"),
         ("길게 누르기", "더 할 수 있는 일", "사진 · 글 · 줄", "long"), ("두 번 누르기", "크게 본다", "사진 · 지도", "dbl"), ("벌리기 · 오므리기", "키우고 줄인다", "사진 · 지도 · 도면", "pinch")]
    for k, (t, d, w, kd) in enumerate(G):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 240 + r * 320; dl = round(k * 0.08, 2); cx, cy = x + 110, y + 118; o = dict(delay=dl + 0.15)
        els += [D.card(p, x, y, 553, 300, anim="rise", dur=0.45, delay=dl), S(p, x + 24, y + 30, 172, 176, PALE, radius=14, anim="fade", delay=dl)]
        if kd == "tap": els += hand(p, cx, cy, **o)
        if kd in ("swipe", "drag"):
            if kd == "drag": els.append(S(p, cx - 66, cy - 34, 60, 68, WHITE, radius=8, stroke=NAVY, sw=3, anim="fade", **o))
            els += [arr(p, cx + 2, cy, 76, delay=dl + 0.4)] + hand(p, cx - 40, cy, **o)
        if kd == "long": els += [S(p, cx - 60, cy - 60, 120, 120, "#FFE8D9", shape="ellipse", radius=0, stroke=ORG, sw=4, anim="zoom", dur=0.6, delay=dl + 0.3)] + hand(p, cx, cy, **o)
        if kd == "dbl": els += [T(p, cx - 60, cy - 78, 120, 40, "2번", rd=0, fs=26, color=ORG, weight=900, align="center", lh=1.2, anim="fade", **o)] + hand(p, cx, cy + 14, **o)
        if kd == "pinch": els += hand(p, cx - 40, cy + 40, **o) + hand(p, cx + 40, cy - 40, **o)
        els += [T(p, x + 216, y + 34, 326, 50, t, fs=33, color=NAVY, weight=900, lh=1.2, anim="fade", delay=dl), T(p, x + 216, y + 96, 326, 100, d, fs=28, color=ORG, weight=800, lh=1.35, step=1, anim="fade", delay=dl),
                T(p, x + 24, y + 226, 505, 48, "쓰는 곳 — " + w, fs=26, color=INK, weight=600, valign="middle", lh=1.2, step=1, anim="fade", delay=dl)]
    els += D.band(p, "새 손짓을 만들면, 그 손짓을 가르치는 일도 함께 생깁니다", 2)
    return D.slide("vocab", els, D.light_bg(n),
        "[말할 내용] 여섯 가지면 거의 모든 화면이 된다. 일곱 번째가 필요하면 먼저 단추로 할 수 없는지 본다.\n[클릭] 1 뜻과 쓰는 곳, 2 결론 띠.\n[언제 쓰나] 화면에 손짓을 넣기 전 고를 때. [피할 때] 밀기에 우리만의 뜻 붙이기, 손가락 셋 이상을 쓰는 손짓 만들기.\n"
        "[Claude 에게 시킬 말] 이 화면에 쓰인 손짓을 모두 표로 뽑고, 흔히 아는 뜻과 다르게 쓰인 것을 표시해 줘.\n"
        "[사실 — Apple Gestures 원문] 누르기 · 밀기 같은 익숙한 손짓을 그 앱만의 동작에 쓰지 말고, 흔한 동작에 새 손짓을 만들지 않는다. 새 손짓은 꼭 필요할 때만, 찾을 수 있고 · 하기 쉽고 · 다른 손짓과 구분되고 · 중요한 일을 하는 유일한 길이 아니어야 한다.\n"
        "[사실 — Apple Accessibility 원문] 자주 하는 일에는 가장 쉬운 손짓을 쓰고, 여러 손가락 · 두 손을 쓰는 새 손짓은 피한다.\n[사실 — Android 원문] 사진은 두 번 눌러 크게 볼 수 있게 하는 것이 좋다.\n[우리 판단] 여섯 가지로 추린 것, 뜻풀이, 결론 띠.\n" + SRC)


@D.add
def shortcut(n, N):
    p = "sc"; els = D.chrome(n, N, "손짓 2 — 큰길과 지름길") + [D.H1(p, "보이는 단추가 큰길, 손짓은 지름길입니다")]
    els += mock(p, "견본 — 교육 신청 목록의 한 줄(가상)")
    els.append(cap(p, 140, 306, 800, "밀어야만 나온다 — 모르면 못 한다", False))
    for j in range(2): els += row(p, 170, 356 + j * 74, 740, ["드론 기초 과정 · 신청함", "현장지휘 과정 · 신청함"][j])
    els += [arr(p, 710, 388, 116, True, delay=0.6)] + hand(p, 868, 388, delay=0.4)
    els.append(cap(p, 140, 530, 800, "⋯ 단추로도 되고, 밀어도 된다", True, step=1))
    els += row(p, 170, 580, 740, "드론 기초 과정 · 신청함", step=1) + [btn(p, 838, 584, 64, "⋯", f=PALE, c=NAVY, fs=34, step=1)]
    els += [S(p, 600, 654, 310, 196, WHITE, radius=12, stroke=NAVY, sw=3, step=1, anim="rise", dur=0.4, delay=0.3)]
    for j, (t, c) in enumerate([("일정 보기", INK), ("시간 바꾸기", INK), ("신청 취소", RED)]): els.append(T(p, 624, 664 + j * 60, 270, 56, t, rd=0, fs=26, color=c, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=0.4))
    els += [T(p, 170, 676, 400, 150, "‘⋯’ = 모두를 위한 길<br>밀기 = 자주 쓰는 사람을<br>위한 빠른 길", fs=26, color=NAVY, weight=800, valign="middle", lh=1.45, step=1, anim="fade", delay=0.3)]
    els += panel(p, "밀기 · 길게 누르기 · 끌기를 넣는 모든 곳. 같은 일을 하는 단추나 메뉴를 먼저 만들고, 손짓은 그다음에 얹는다.",
                 "손짓으로만 되는 일. ‘밀어 보세요’ 안내 한 번으로 끝냈다고 여기기 — 배운 사람도 이따금 잊는다.",
                 "이 화면에서 손짓으로만 되는 일을 모두 찾아, 같은 일을 하는 보이는 단추나 ⋯ 메뉴를 함께 넣어 줘.")
    els += D.band(p, "장갑을 끼거나 손이 불편한 날에는 누구나 큰길이 필요합니다", 3)
    return D.slide("shortcut", els, D.light_bg(n),
        "[말할 내용] 위 견본을 보여 주고 ‘신청을 취소하려면?’이라고 물어본다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Gestures 원문] 지름길 손짓은 표준 방법을 돕는 것이지 대신하는 것이 아니다. 한두 번 더 누르더라도 쉽고 익숙한 길이 있어야 한다.\n[사실 — Apple Accessibility 원문] 예: 밀어서 화면을 닫게 했다면 누를 수 있는 단추도 둔다.\n"
        "[사실 — KRDS 원문] 캐러셀(옆으로 넘기는 칸)은 탐색 단추가 있어도 밀어서도 넘길 수 있게 하고, 옆으로 미는 표는 단추를 누르는 단순한 동작만으로도 움직이게 한다. — 두 길을 다 두라는 뜻으로 읽었다.\n"
        "[사실 — 닐슨 노먼 그룹 원문] 보이는 표시가 없으면 어디서 밀 수 있는지 알기 어렵고, 배운 사람도 이따금 잊는다. 중요한 동작을 밀기 뒤에 숨기지 않는다.\n[사실 — WCAG 2.5.1 해설 원문] 여러 손가락이나 정해진 길로 긋는 손짓으로 되는 기능은, 꼭 그래야 하는 경우가 아니면 한 점 누르기로도 되어야 한다. 지도의 + · − 단추, 옆으로 넘기는 칸의 앞 · 뒤 단추를 예로 든다.\n[우리 판단] 견본, 장갑 이야기, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def swipe(n, N):
    p = "sp"; els = D.chrome(n, N, "손짓 3 — 줄 밀기") + [D.H1(p, "밀면 단추가 보이고, 눌러야 지워집니다")]
    els += mock(p, "견본 — 줄 하나를 왼쪽으로 미는 세 순간")
    x, w = 170, 740
    els += [T(p, x, 312, w, 38, "1  밀기 전", fs=26, color=NAVY, weight=800, lh=1.2, anim="fade")] + row(p, x, 354, w, "12. 27. 훈련 사진 24장", h=84)
    els += [T(p, x, 462, w, 38, "2  조금 밀면 — 이름이 있는 단추가 나온다", fs=26, color=NAVY, weight=800, lh=1.2, step=1, anim="fade")]
    els += [S(p, x, 504, w, 84, GRY2, radius=8, step=1, anim="fade")] + row(p, x, 504, 420, "12. 27. 훈련 사진…", h=84, step=1) + [btn(p, x + 428, 504, 150, "옮기기", f="#44516A", h=84, step=1, delay=0.2), btn(p, x + 586, 504, 154, "지우기", f=RED, h=84, step=1, delay=0.3)] + hand(p, x + 420, 546, step=1, delay=0.4)
    els += [T(p, x, 612, w, 38, "3  지운 뒤 — 되돌릴 길을 남긴다", fs=26, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.5)]
    els += [S(p, x, 654, w, 84, NAVY, radius=10, step=1, anim="rise", dur=0.4, delay=0.6), T(p, x + 24, 654, 460, 84, "사진 묶음을 지웠습니다", rd=0, fs=27, color=WHITE, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=0.6), T(p, x + 520, 654, 196, 84, "되돌리기", rd=0, fs=28, color="#FFB37A", weight=900, align="right", valign="middle", lh=1.0, step=1, anim="fade", delay=0.6)]
    els += [T(p, x, 762, w, 84, "끝까지 밀면 바로 실행되는 기능은 기본으로 켜져 있기도 합니다 — 지우기에는 끕니다", fs=26, color=RED, weight=800, valign="middle", lh=1.4, step=1, anim="fade", delay=0.7)]
    els += panel(p, "같은 모양의 줄이 이어지고, 줄마다 하는 일이 한두 가지로 같을 때. 앱 안에서는 어느 목록이든 같은 방향이 같은 일을 하게 한다.",
                 "옆으로 넘기는 사진 · 표 안의 줄. 끝까지 밀면 바로 지워지기. 밀었을 때 무엇을 지우는지 이름이 가려지기.",
                 "줄을 왼쪽으로 밀면 [옮기기] [지우기]가 보이게. 끝까지 밀어도 바로 지우지 말고, 지운 뒤에는 되돌리기를 보여 줘.")
    els += D.band(p, "미는 것은 쉬워서, 실수로도 밀립니다", 3)
    return D.slide("swipe", els, D.light_bg(n),
        "[말할 내용] 메일을 지우려다 엉뚱한 줄을 민 경험을 물어본다.\n[클릭] 1 두 · 세 번째 순간 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple swipeActions 원문] 줄을 밀어 나오는 단추는 이름과 역할(지우기 등)을 정할 수 있고, 끝까지 밀면 첫 동작이 바로 실행되는 것이 기본값이다. 방향마다 끌 수 있다.\n[사실 — Apple Designing for iOS 원문] 밀어서 뒤로 가거나 목록 줄에서 일을 시작하게 하는 것은 손에 쥐는 방식에 맞아 특히 중요하다.\n[사실 — Android 원문] 밀어서 지우거나 상태를 바꾸는 부품이 따로 있다.\n"
        "[사실 — 닐슨 노먼 그룹 원문] 밀기는 쉬워서 이따금 뜻하지 않게 지운다. 되묻거나 쉽게 되돌릴 수 있어야 하며, [지우기] 단추 하나를 더 누르게 하는 것으로도 된다. 무엇을 지우는지 이름이 계속 보여야 하고, 한 앱 안에서 뜻이 같아야 한다.\n[갈리는 점] 닐슨 노먼 그룹은 밀기를 지우기 같은 동작에만 쓰라고 하고, Apple 은 여러 단추를 둘 수 있게 한다. 견본은 단추 둘까지로 잡았다(우리 판단).\n[갈리는 점] Apple 기본값은 ‘끝까지 밀면 실행’이지만, 우리는 지우기에 한해 끄는 쪽을 권한다(우리 판단).\n[함께 볼 것] 되돌리기 알림은 024, 지우기의 세기는 030.\n" + SRC + "\n" + SUM)


@D.add
def longpress(n, N):
    p = "lp"; els = D.chrome(n, N, "손짓 4 — 길게 누르기") + [D.H1(p, "길게 눌러 나오는 것은 다른 곳에도 있어야 합니다")]
    els += mock(p, "견본 — 자료실의 사진 하나를 길게 누름(가상)")
    els += phone(p, 150, 312, 330, 540)
    for r in range(3):
        for c in range(2): els.append(S(p, 176 + c * 142, 372 + r * 150, 134, 138, GRY2 if (r, c) != (1, 0) else "#8FA3C2", radius=8, anim="fade"))
    els += [S(p, 176, 522, 134, 138, "#8FA3C2", radius=8, stroke=ORG, sw=5, step=1, anim="zoom", dur=0.4)] + hand(p, 243, 591, step=1, delay=0.1)
    els += [S(p, 520, 330, 410, 268, WHITE, radius=14, stroke=NAVY, sw=3, step=1, anim="rise", dur=0.4, delay=0.35)]
    for j, (t, c) in enumerate([("크게 보기", INK), ("보내기", INK), ("이름 바꾸기", INK), ("지우기", RED)]): els.append(T(p, 548, 344 + j * 60, 360, 58, t, rd=0, fs=28, color=c, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=0.45))
    els += [T(p, 520, 620, 410, 220, "차례 — 자주 쓰는 것 위로,<br><b style=\"color:%s\">지우기는 맨 아래 · 붉게</b><br><br>손끝에 짧은 떨림으로<br>‘알아챘다’고 답한다" % RED, fs=26, color=NAVY, weight=700, valign="middle", lh=1.4, fill=PALE, radius=12, pad=18, step=1, anim="fade", delay=0.5)]
    els += panel(p, "사진 · 글 · 줄 하나를 두고 할 수 있는 일을 빨리 꺼낼 때. 항목은 적게, 지금 할 수 있는 것만 넣는다.",
                 "여기에만 있는 기능. 할 수 없는 항목을 흐리게 늘어놓기. 누르기와 길게 누르기가 전혀 다른 일을 하기.",
                 "길게 누르면 메뉴가 뜨게 하되, 같은 항목을 사진을 연 화면의 단추로도 넣어 줘. 지우기는 맨 아래에 붉게.")
    els += D.band(p, "길게 누르기는 보이지 않습니다 — 없어도 되는 것만 맡깁니다", 3)
    return D.slide("longpress", els, D.light_bg(n),
        "[말할 내용] 우리 발표 화면도 길게 누르면 메뉴 막대가 나온다. 아는 사람만 안다.\n[클릭] 1 메뉴 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Context menus 원문] 이 메뉴는 평소 숨어 있어 있는 줄 모를 수 있다. 항목은 주 화면에도 반드시 둔다. 항목 수는 적게. 할 수 없는 항목은 흐리게 두지 말고 숨긴다. 자료가 사라지는 항목은 맨 끝에 두고 위험하다고 표시한다.\n"
        "[사실 — Android 원문] 길게 누를 때는 손끝에 떨림을 주는 것이 좋다.\n[우리 판단] 견본, ‘없어도 되는 것만’이라는 결론 띠. 몇 초를 길게로 볼지는 기기 기본값을 따르는 것이 안전하다(숫자는 확인하지 않음).\n" + SRC)


@D.add
def edge(n, N):
    p = "ed"; els = D.chrome(n, N, "손짓 5 — 화면 끝") + [D.H1(p, "화면 양 끝은 ‘뒤로 가기’에 내어 줍니다")]
    els += mock(p, "견본 — 끝에서 안쪽으로 밀면 앞 화면으로")
    for k, (t, both) in enumerate([("아이폰", False), ("안드로이드", True)]):
        x = 160 + k * 410; o = dict(delay=round(0.1 + k * 0.1, 2))
        els += [T(p, x, 304, 340, 44, t, fs=30, color=NAVY, weight=900, align="center", lh=1.2, anim="fade", **o)] + phone(p, x + 40, 354, 260, 400, **o)
        els += [S(p, x + 50, 392, 40, 330, "#FFD9BF", shape="rect", radius=0, anim="fade", **o)] + ([S(p, x + 250, 392, 40, 330, "#FFD9BF", shape="rect", radius=0, anim="fade", **o)] if both else [])
        els += [arr(p, x + 112, 540, 84, delay=0.6)] + hand(p, x + 70, 540, delay=0.4)
        if both: els += [arr(p, x + 146, 640, 84, True, delay=0.8)] + hand(p, x + 270, 640, delay=0.6)
        els += [T(p, x - 10, 772, 360, 80, "왼쪽 끝에서 안으로" if not both else "왼쪽 · 오른쪽<br>어느 끝에서나 안으로", fs=26, color=ORG, weight=800, align="center", valign="middle", lh=1.35, anim="fade", **o)]
    els += panel(p, "옆으로 미는 것을 넣을 때마다 확인한다. 사진 넘기기 · 옆 메뉴 · 밀대(슬라이더)는 화면 끝에서 띄우고, ‹ 단추도 함께 둔다.",
                 "왼쪽 끝을 밀어 여는 옆 메뉴. 끝까지 붙은 밀대. 글을 쓰는 화면에서 묻지 않고 뒤로 가기.",
                 "옆으로 미는 부품은 화면 양 끝에서 띄워 줘. 끝에서 밀 때는 앞 화면으로 가게 두고, 왼쪽 위 ‹ 단추도 남겨 줘.")
    els += D.band(p, "끝에서 미는 손짓은 앱의 것이 아니라 휴대폰의 것입니다", 3)
    return D.slide("edge", els, D.light_bg(n),
        "[말할 내용] 사진을 넘기려다 앞 화면으로 나간 경험을 떠올리게 한다.\n[클릭] 1 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple 개발 문서 원문] 화면 묶음(내비게이션)은 앞쪽 끝에서 옆으로 밀면 맨 위 화면을 걷어 내고 앞 화면으로 돌아간다. 화면 끝이 아닌 내용 자리에서 밀어도 돌아가게 하는 것도 따로 있다(앱과 iOS 판에 따라 다름).\n"
        "[사실 — Apple Gestures 원문] 끝에서 미는 지름길을 두더라도 위쪽의 뒤로 단추는 계속 둔다. 휴대폰이 쓰는 손짓과 부딪히는 손짓은 만들지 않는다.\n"
        "[사실 — Android 원문] 뒤로 손짓은 왼쪽이나 오른쪽 끝에서 안으로 미는 것이라 그 자리의 부품과 부딪힐 수 있다. 꼭 필요한 부분만 골라 예외로 둘 수 있다.\n"
        "[정확히] 앞쪽 끝 = 우리말처럼 왼쪽에서 읽는 화면의 왼쪽. 아이폰의 이 손짓은 휴대폰 전체가 아니라 앱의 화면 묶음이 하는 일이라, 결론 띠는 뜻을 풀어 쓴 것이다.\n"
        "[구분] 021 은 뒤로 단추의 자리와 안드로이드의 ‘미리 보이는 뒤로’를 다뤘다.\n[우리 판단] 주황 띠의 너비는 보기 좋게 그린 것이고 실제 폭이 아니다.\n" + SRC)


@D.add
def landscape(n, N):
    p = "ls"; els = D.chrome(n, N, "방향 — 가로로 돌리면") + [D.H1(p, "가로에서는 양옆이 엄지 자리가 됩니다")]
    els += mock(p, "견본 — 같은 영상 조종 화면(가상)")
    els.append(cap(p, 140, 300, 800, "세로 화면을 그대로 늘림 — 아래 막대가 내용을 눌러 버린다", False))
    els += phone(p, 260, 346, 560, 226) + [S(p, 290, 368, 500, 84, "#8FA3C2", radius=6, anim="fade"), T(p, 290, 368, 500, 84, "영상", rd=0, fs=26, color=WHITE, weight=800, align="center", valign="middle", lh=1.0, anim="fade")]
    els += [btn(p, 290 + k * 170, 466, 160, t, h=76, f="#44516A") for k, t in enumerate(["찍기", "멈춤", "기록"])]
    els.append(cap(p, 140, 590, 800, "양옆으로 옮김 — 두 엄지가 바로 닿는다", True, step=1))
    els += phone(p, 260, 634, 560, 226, step=1) + [S(p, 396, 654, 290, 186, "#8FA3C2", radius=6, step=1, anim="fade"), T(p, 396, 654, 290, 186, "영상", rd=0, fs=30, color=WHITE, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    els += [btn(p, 292, 718, 92, "멈춤", f="#44516A", h=80, step=1, delay=0.2), btn(p, 698, 664, 92, "찍기", f=ORG, h=80, step=1, delay=0.2), btn(p, 698, 756, 92, "기록", f="#44516A", h=76, step=1, delay=0.2)]
    els += hand(p, 268, 806, step=1, delay=0.5) + hand(p, 812, 726, step=1, delay=0.5)
    els += panel(p, "영상 · 지도 · 도면 · 발표처럼 가로로 돌려 볼 까닭이 있는 화면. 높이가 모자라니 막대를 양옆으로 옮긴다.",
                 "‘세로로 돌려 주세요’만 띄우기. 휠체어에 고정해 쓰는 사람은 못 돌린다. 카메라 구멍 · 둥근 모서리 밑에 단추 두기.",
                 "844×390 가로 화면에서는 아래 막대를 좌우로 옮기고, 카메라 구멍과 둥근 모서리를 피해 줘. 세로에서 쓰던 내용은 그대로 남겨 줘.")
    els += D.band(p, "돌렸을 때 쓰던 것이 그대로 있어야 합니다", 3)
    return D.slide("landscape", els, D.light_bg(n),
        "[말할 내용] 가로 휴대폰의 높이는 390 안팎이다. 위아래 막대를 하나씩만 둬도 절반이 사라진다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Layout 원문] 돌려도 익숙한 모습이어야 하고, 배치는 기기 이름이나 방향이 아니라 실제로 남은 크기를 보고 정한다. 안전 영역(카메라 · 막대에 가리지 않는 자리)을 지킨다. 한 방향으로 고정한 앱도 크기 변화에는 맞춰야 한다.\n"
        "[사실 — Android 원문] Android 16 을 겨냥한 앱은 짧은 변이 600dp 이상인 큰 화면(태블릿 등)에서 화면 방향 고정이 무시된다. 대부분의 휴대폰은 해당하지 않고 게임 등 예외가 있다.\n"
        "[사실 — WCAG 1.3.4 해설 원문] 꼭 필요한 경우가 아니면 한 방향으로 묶지 않는다. 전동 휠체어 팔걸이에 기기를 고정해 쓰는 사람이 있다. 방향을 잠그는 것(F97)과 기기를 돌리라는 안내를 띄우는 것(F100)을 흔한 실패로 든다. 수표 촬영 · 피아노 앱은 예외의 예다.\n"
        "[우리 판단] ‘양옆이 엄지 자리’와 견본, 결론 띠 — 두 손으로 가로로 쥔 모습에서 나온 풀이이고 잰 자료를 찾은 것은 아니다.\n" + SRC + "\n" + SUM)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "교육생은 우리 자료를 휴대폰으로 엽니다")]
    cols = [("안내문 · 신청 화면", [("신청 단추는 아래 넓게", "맨 위 링크 하나로 끝내지 않는다"), ("손짓을 시키지 않기", "‘옆으로 넘겨 보세요’ 대신 쪽 번호와 단추"), ("한 손 시험", "보내기 전에 한 손으로 끝까지 해 본다")], ORG),
            ("교안 · 강의", [("손짓은 글로도", "‘밀기(또는 [다음])’처럼 두 길을 함께 적는다"), ("시연은 손끝 표시와", "어디서 어디로 미는지 점과 화살표로"), ("도면 · 사진은 가로로", "돌리라고 말로 알려 준다")], NAVY),
            ("TAESTEP 발표 화면", [("이미 두 길", "세로에서 [이전 · 다음] 단추 + 옆으로 밀기"), ("이미 두 길", "메뉴 막대 = 아래 손잡이 + 길게 누르기"), ("점검 거리", "왼쪽 끝에서 밀 때 ‘이전 장’과 ‘앞 화면’이 부딪히는지")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), T(p, x, 240, 553, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, fill=col, radius=18, pad=24, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=ORG if t == "점검 거리" else NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "만든 사람은 두 손으로, 받은 사람은 한 손으로 봅니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 앱을 만들지 않더라도 안내문과 신청서는 모두 휴대폰에서 열린다.\n[클릭] 1 안내문, 2 교안, 3 TAESTEP, 4 결론 띠.\n"
        "[확인한 것 — 저장소, 2026-12-27] taestep/ts/play.js: 옆으로 60px 넘게 밀면 이전 · 다음 장, 약 0.6초 길게 누르면 메뉴 막대와 짧은 떨림, 화면 아래에서 밀어 올리면 메뉴 막대. 휴대폰 세로에는 [이전] [다음] 단추가 함께 있다.\n"
        "[확인 필요] 왼쪽 끝에서 밀 때 브라우저의 뒤로 손짓과 부딪히는지는 실제 휴대폰에서 봐야 안다. 코드만 읽었고 앱은 바꾸지 않았다.\n[우리 판단] 세 칸의 내용과 결론 띠. 교육생의 기기 비율을 잰 자료는 없다.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "엄지를 헤매게 하는 여섯은 뺍니다")]
    xs = [("맨 위 구석의 [저장]", "누를 때마다 고쳐 쥔다", "아래 넓은 단추로"), ("손짓으로만 되는 일", "모르면 못 하고, 이따금 잊는다", "보이는 단추를 함께"), ("끝까지 밀면 바로 삭제", "스친 것도 지워진다", "단추를 눌러야 지우기"),
          ("왼쪽 끝을 쓰는 메뉴", "뒤로 가기와 부딪힌다", "≡ 단추로 열기"), ("‘세로로 돌려 주세요’", "못 돌리는 사람이 있다", "가로에서도 되게"), ("우리만의 새 손짓", "가르치는 일이 더 크다", "아는 손짓 여섯 안에서")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "단추를 숨겨 깔끔해진 화면은, 할 일도 숨긴 화면입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’를 모았다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[우리는 쓰지 않음] 단추를 모두 없애고 손짓만 남기는 화면 — 깔끔해 보이지만 처음 쓰는 사람이 막힌다고 본다(우리 판단). 앱 화면은 바꾸지 않는다.\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "휴대폰 화면은 ‘한 손으로’라고 말해 줍니다")]
    cs = [("자리", "휴대폰을 한 손으로 쥐고 쓰는 화면이야. 가장 자주 누르는 단추 하나를 아래에 넓게 두고, 지우기 · 나가기는 거기서 떼어 놓고 한 번 더 물어봐 줘."),
          ("손짓", "밀기와 길게 누르기는 지름길로만 써 줘. 같은 일을 하는 보이는 단추를 꼭 함께 두고, 화면 양 끝은 뒤로 가기에 비워 줘."),
          ("방향", "세로 390×844 와 가로 844×390 둘 다 만들어 줘. 가로에서는 막대를 양옆으로 옮기고, 돌려도 쓰던 내용이 남게 해 줘."),
          ("점검", "손짓으로만 되는 일, 맨 위 구석에 있는 자주 쓰는 단추, 화면 끝에 붙은 미는 부품을 표로 뽑아 주고 고친 뒤 두 방향 캡처를 보여 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘모바일로 만들어 줘’에는 손이 빠져 있습니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 넷을 차례로 붙이면 한 화면이 정리된다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 021(탭 막대 · 뒤로 단추) · 024(아래 판) · 030(눌리는 크기 · 끌어 놓기).\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "근거는 원문에서, 배치는 우리 판단에서 왔습니다")]
    rows = [("공식 안내서", "KRDS 한국 디자인 시스템 — 플로팅 버튼 · 캐러셀 · 표<br>Apple 안내서 6건 · 개발 문서 3건 / Android 개발자 문서 — 손짓 탐색 · 길게 누르기 · 화면 방향", NAVY),
            ("연구 · 기준", "스티븐 후버의 쥐는 법 관찰(2013 · 2017) · 닐슨 노먼 그룹(줄 밀기)<br>W3C 웹 접근성 기준 WCAG 2.2 해설(화면 방향 · 손짓)", NAVY),
            ("갈리는 점", "좋은 자리: KRDS 오른쪽 아래 · Apple 가운데와 아래 · 후버 가운데<br>끝까지 밀기: Apple 은 바로 실행이 기본, 닐슨 노먼 그룹은 한 번 더 누르기 → 우리는 지우기에 한해 끔", "#7C8AA3"),
            ("우리 판단", "자리 · 손짓 · 방향으로 나눈 틀 · 닿는 곳 그림 · 세 칸 나눔 · 가로의 양옆 배치 ·<br>견본 전부 · 옮기는 법 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 27. — 실제 휴대전화로 재 본 것이 아닙니다. 한 손으로 쥐고 해 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/component/component_05_03(플로팅 버튼) · 04_09(캐러셀) · 04_11(표) / developer.apple.com/design/human-interface-guidelines/designing-for-ios · gestures · accessibility · context-menus · layout · toolbars / developer.apple.com/documentation/uikit/uinavigationcontroller/interactivepopgesturerecognizer · interactivecontentpopgesturerecognizer · /documentation/swiftui/view/swipeactions(edge:allowsfullswipe:content:) / developer.android.com/develop/ui/views/touch-and-input/gestures/gesturenav · /develop/ui/compose/touch-input/pointer-input/tap-and-press · /develop/ui/compose/touch-input/user-interactions/swipe-to-dismiss · /develop/ui/compose/layouts/adaptive/app-orientation-aspect-ratio-resizability.\n"
        "[출처 주소 — 원문, 이어서] uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php · /2017/03/design-for-fingers-touch-and-people-part-1.php / nngroup.com/articles/contextual-swipe / w3.org/WAI/WCAG22/Understanding/pointer-gestures · /orientation / support.apple.com/en-us/guide/iphone/iph145eba8e9/ios.\n"
        "[다음에 볼 것] 태블릿과 접는 휴대폰, 진동 · 소리 반응.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
