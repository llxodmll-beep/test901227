#!/usr/bin/env python3
# 레퍼런스 012 · 디자인 요청 말 사전(심화) — 2026-12-25 (사용자 요청)
# 같은 용어집을 다룬 기본 사전이 레퍼런스 009 다. 이 교안은 009 · 010 과 겹치지 않는 다음 단계만 싣는다.
# 사용자가 준 기본 용어집(design.duonhub.kr/glossary.html — 조립 공식 5칸 · 말 바꾸기 10 · 용어 63)에 없는 것만 다룬다.
# 갈래 C(화면 디자인) + B · D · F 를 걸친 말 사전. 용어마다 직접 그린 시연 + 그대로 쓰는 요청 문장.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("012", "레퍼런스 012 · 디자인 요청 말 사전 심화 — 이름 다음은 숫자 · 기준 · 검수",
         "기본 용어집 · 레퍼런스 009 다음 단계 · 심화 용어 48개와 그대로 쓰는 요청 문장", "레퍼런스 012 · 디자인 요청 말 사전(심화)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; SAY = "#FFF1E6"
SRCNOTE = ("[확인 범위] 바탕 자료(디자인스킨 허브 「디자인 용어집」)는 원문 · 자료 파일을 직접 읽음(2026-12-25). "
           "숫자 기준(WCAG 누르는 크기, F 모양 읽기)은 검색 요약(W3C · NN/g 원문 전체 미열람). "
           "그 밖의 용어 풀이 · 요청 문장 · 우리 기준 숫자는 Claude 가 정리한 것(판단)이다.")


def term_slide(sid, kicker, title, terms, band, notes):
    """용어 4개(2 × 2) — 클릭 1 = 윗줄, 2 = 아랫줄, 3 = 결론 띠. terms = [(우리말, 영어, 풀이, 요청 문장, 시연 함수)]"""
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, (ko, en, easy, say, demo) in enumerate(terms):
            r, c = divmod(k, 2); x = 110 + c * 860; y = 236 + r * 326; st = r + 1; dl = c * 0.15
            rx = x + 324
            els += [D.card(p, x, y, 840, 312, step=st, anim="rise", dur=0.55, delay=dl),
                    S(p, x + 20, y + 20, 280, 272, PALE, radius=12, step=st, anim="fade", delay=dl + 0.1)]
            els += demo(Demo(p, x + 20, y + 20, st, dl + 0.25))
            els += [T(p, rx, y + 16, 496, 48, ko, fs=34, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=dl + 0.15),
                    T(p, rx, y + 62, 496, 34, en, fs=24, color=MUT, weight=600, font="mono", lh=1.2, step=st, anim="fade", delay=dl + 0.15),
                    T(p, rx, y + 100, 496, 70, easy, fs=24, color=INK, weight=500, lh=1.4, step=st, anim="fade", delay=dl + 0.2),
                    S(p, rx, y + 176, 6, 116, ORG, shape="rect", radius=0, step=st, anim="fade", delay=dl + 0.3),
                    T(p, rx + 6, y + 176, 490, 116, say, fs=24, color=NAVY, weight=700, lh=1.36, fill=SAY, pad=10, radius=0, valign="middle", step=st, anim="fade", delay=dl + 0.3)]
        els += D.band(p, band, 3)
        return D.slide(sid, els, D.light_bg(n),
                       "[클릭] 1 윗줄 두 용어, 2 아랫줄 두 용어, 3 결론 띠. 카드 왼쪽 = 시연, 오른쪽 주황 칸 = 그대로 쓰는 요청 문장.\n" + notes + "\n" + SRCNOTE)
    D.add(fn)


class Demo:
    """시연 칸(280 × 272) 안에서 쓰는 그리기 도구 — 좌표는 칸 왼쪽 위 기준"""
    def __init__(self, p, bx, by, step, delay):
        self.p = p; self.bx = bx; self.by = by; self.step = step; self.d0 = delay
    def R(self, x, y, w, h, fill=NAVY, d=0.0, **kw):
        o = dict(shape="rect", radius=6, step=self.step, anim="fade", dur=0.5, delay=self.d0 + d); o.update(kw)
        return S(self.p, self.bx + x, self.by + y, w, h, fill, **o)
    def C(self, x, y, s, fill=NAVY, d=0.0, **kw):
        return self.R(x, y, s, s, fill, d, shape="ellipse", **kw)
    def X(self, x, y, w, h, html, fs=24, color=MUT, weight=700, d=0.0, **kw):
        o = dict(step=self.step, anim="fade", dur=0.5, delay=self.d0 + d, align="center", lh=1.2); o.update(kw)
        return T(self.p, self.bx + x, self.by + y, w, h, html, fs=fs, color=color, weight=weight, **o)
    def Ln(self, x, y, w, h=0, d=0.0, **kw):
        o = dict(step=self.step, anim="wipe", dur=0.6, delay=self.d0 + d, sw=3, arrow="none"); o.update(kw)
        return L(self.p, self.bx + x, self.by + y, w, h, **o)


# ───────── 시연 48개 ─────────
def d_spacing(g):
    return [g.R(30, 36 + i * 36, w * 3, 20, NAVY if i < 4 else ORG, i * 0.08, anim="wipe") for i, w in enumerate([8, 16, 24, 32, 48])] + [g.X(0, 226, 280, 34, "8 · 16 · 24 · 32 · 48")]
def d_prox(g):
    e = []
    for c, x in enumerate((28, 168)):
        e += [g.R(x, 70 + i * 34, 84, 24, NAVY if c == 0 else GRY, c * 0.2) for i in range(3)]
    return e + [g.X(0, 200, 280, 34, "묶음 2개로 읽힘")]
def d_optical(g):
    return [g.C(22, 50, 108, GRY2), g.R(58, 86, 36, 36, MUT, shape="triangle", rot=90, radius=0), g.X(22, 170, 108, 34, "수치 가운데"),
            g.C(150, 50, 108, NAVY, 0.2), g.R(194, 86, 36, 36, WHITE, 0.2, shape="triangle", rot=90, radius=0), g.X(150, 170, 108, 34, "눈 가운데", color=ORG, d=0.2)]
def d_density(g):
    e = [g.R(22, 40 + i * 22, 104, 10, GRY, radius=3) for i in range(8)]
    e += [g.R(154, 40, 104, 20, NAVY, 0.2), g.R(154, 84, 104, 122, ORG, 0.3, radius=10), g.X(22, 222, 104, 34, "높음"), g.X(154, 222, 104, 34, "낮음", color=ORG, d=0.2)]
    return e
def d_zpath(g):
    pts = [(32, 36), (188, 36), (32, 168), (188, 168)]; e = []
    for i, (x, y) in enumerate(pts):
        e.append(g.X(x, y, 60, 60, str(i + 1), fs=30, color=WHITE, weight=800, d=i * 0.25, fill=ORG if i == 3 else NAVY, radius=30, pad=0, valign="middle", anim="pop"))
    return e + [g.Ln(98, 66, 84, 0, 0.15, stroke=GRY), g.Ln(98, 198, 84, 0, 0.65, stroke=GRY), g.X(96, 104, 88, 40, "Z", fs=34, color=GRY, weight=900, d=0.4)]
def d_focal(g):
    e = []
    for i in range(9):
        r, c = divmod(i, 3)
        if i == 5: e.append(g.C(170, 108, 64, ORG, 0.4, anim="pop", idle="glow", idleC="232,89,12", idleP=3))
        else: e.append(g.C(44 + c * 76 + 12, 44 + r * 76 + 12, 28, GRY2, i * 0.03))
    return e
def d_thirds(g):
    return [g.R(20, 46, 240, 160, NAVY, radius=10), g.R(100, 46, 2, 160, "#7F93B5", 0.2, radius=0), g.R(180, 46, 2, 160, "#7F93B5", 0.2, radius=0),
            g.R(20, 99, 240, 2, "#7F93B5", 0.2, radius=0), g.R(20, 152, 240, 2, "#7F93B5", 0.2, radius=0),
            g.C(161, 80, 40, ORG, 0.5, anim="pop"), g.X(0, 220, 280, 34, "주제는 3분의 1 선에")]
def d_asym(g):
    return [g.R(24, 50, 140, 150, NAVY, radius=10, anim="rise"), g.R(196, 144, 56, 56, ORG, 0.3, radius=10, anim="rise"), g.R(24, 212, 232, 3, GRY, 0.1, radius=0)]
def d_keepall(g):
    return [g.X(16, 26, 248, 76, "지휘역량강화센<br>터 운영", fs=26, color=GRY, weight=700, align="left", lh=1.35), g.X(214, 26, 50, 40, "✕", fs=28, color=GRY, weight=900),
            g.R(16, 120, 248, 2, GRY2, radius=0), g.X(16, 140, 248, 76, "지휘역량강화센터<br>운영", fs=26, color=NAVY, weight=800, align="left", lh=1.35, d=0.3), g.X(214, 140, 50, 40, "○", fs=28, color=ORG, weight=900, d=0.3)]
def d_balance(g):
    return [g.R(20, 52, 240, 22, GRY), g.R(20, 86, 44, 22, GRY), g.X(190, 112, 70, 34, "✕", fs=26, color=GRY, weight=900),
            g.R(20, 160, 150, 22, NAVY, 0.3, anim="wipe"), g.R(20, 194, 132, 22, NAVY, 0.4, anim="wipe"), g.X(190, 220, 70, 34, "○", fs=26, color=ORG, weight=900, d=0.4)]
def d_tabular(g):
    return [g.X(40, 40, 190, 180, "12.5<br>8.0<br>104.2<br>0.7", fs=34, color=NAVY, weight=700, align="right", font="mono", lh=1.32), g.R(238, 40, 3, 180, ORG, 0.3, radius=0, anim="wipe")]
def d_measure(g):
    return [g.X(16, 34, 200, 80, "3 ~ 5일<br>3-5 일", fs=28, color=GRY, weight=700, align="left", lh=1.4), g.X(214, 34, 50, 40, "✕", fs=28, color=GRY, weight=900),
            g.R(16, 132, 248, 2, GRY2, radius=0), g.X(16, 150, 200, 80, "3~5일<br>3~5일", fs=28, color=NAVY, weight=800, align="left", lh=1.4, d=0.3), g.X(214, 150, 50, 40, "○", fs=28, color=ORG, weight=900, d=0.3)]
def d_sizecon(g):
    return [g.X(16, 34, 248, 96, "제목", fs=78, color=NAVY, weight=900, align="left", lh=1.1), g.X(16, 140, 248, 40, "본문은 이 크기", fs=24, color=INK, weight=500, align="left"),
            g.X(150, 204, 114, 44, "× 2.5 ↑", fs=24, color=WHITE, weight=800, d=0.4, fill=ORG, radius=22, pad=0, valign="middle", anim="pop")]
def d_eyebrow(g):
    return [g.R(20, 66, 40, 5, ORG, radius=0, anim="wipe"), g.X(20, 80, 240, 34, "2부 · 실습 안내", color=MUT, align="left", d=0.15),
            g.X(20, 120, 240, 110, "여섯 레인이<br>함께 돕니다", fs=36, color=NAVY, weight=800, align="left", lh=1.25, d=0.3)]
def d_bignum(g):
    return [g.X(10, 44, 180, 130, '<span data-count="80">80</span>', fs=120, color=ORG, weight=900, align="right", lh=1.0), g.X(196, 112, 70, 56, "명", fs=44, color=NAVY, weight=800, align="left"),
            g.X(0, 190, 280, 34, "한 기수 교육생(예시)", color=MUT)]
def d_rhythm(g):
    return [g.R(24, 30, 150, 18, NAVY), g.R(24, 56, 232, 10, GRY, 0.1, radius=3), g.R(24, 74, 200, 10, GRY, 0.1, radius=3),
            g.R(24, 108, 232, 10, GRY, 0.2, radius=3), g.R(24, 126, 180, 10, GRY, 0.2, radius=3),
            g.R(24, 192, 150, 18, NAVY, 0.35), g.R(24, 218, 232, 10, GRY, 0.4, radius=3),
            g.X(182, 138, 90, 44, "8·24·56", fs=24, color=ORG, weight=800, d=0.4)]
def d_603010(g):
    return [g.R(20, 40, 240, 190, "#0B1B33", radius=10), g.X(36, 60, 208, 50, "순백 글자", fs=28, color="#FFFFFF", weight=800, align="left"),
            g.X(36, 112, 208, 50, "낮춘 흰색", fs=28, color="#DCE4F0", weight=800, align="left", d=0.25), g.R(36, 178, 90, 30, "#FF8A3D", 0.45, radius=6), g.X(132, 174, 120, 40, "밝게", fs=24, color="#FFB37A", weight=700, align="left", d=0.45)]
def d_token(g):
    rows = [(WHITE, "바탕"), (INK, "글자"), (ORG, "강조")]; e = []
    for i, (c, n) in enumerate(rows):
        e += [g.R(36, 40 + i * 68, 52, 52, c, i * 0.12, radius=10, stroke=LINE, sw=2), g.X(104, 48 + i * 68, 150, 40, n, fs=28, color=NAVY, weight=800, align="left", d=i * 0.12)]
    return e
def d_ramp(g):
    cols = ["#0B1B33", "#1F3A66", "#4A6FA5", "#9DB4D6", "#E3EAF5"]
    return [g.R(18 + i * 50, 70, 44, 110, c, i * 0.1, radius=8, anim="rise") for i, c in enumerate(cols)] + [g.X(0, 198, 280, 34, "한 색 · 밝기 다섯 단계")]
def d_tinted(g):
    return [g.R(26, 56, 104, 104, "#8C8C8C", radius=12), g.X(26, 170, 104, 34, "순수 회색"), g.R(150, 56, 104, 104, "#7C89A1", 0.25, radius=12), g.X(140, 170, 124, 34, "남색 기운", color=NAVY, d=0.25)]
def d_contrast3(g):
    e = []
    for k in range(3):
        x = 16 + k * 86; e += [g.R(x, 56, 76, 120, WHITE, k * 0.2, radius=6, stroke=LINE, sw=2), g.R(x + 10, 70, 40, 10, NAVY, k * 0.2, radius=3), g.R(x + 10, 90, 54, 8, GRY, k * 0.2, radius=3),
                               g.R(x + 10, 106, 46, 8, GRY, k * 0.2, radius=3), g.C(x + 10, 140, 22, ORG, k * 0.2 + 0.15, anim="pop")]
    return e + [g.X(0, 192, 280, 34, "주황 = 늘 ‘주의’")]
def d_redundant(g):
    return [g.R(20, 40, 240, 150, "#FCE3D2", radius=10), g.X(36, 56, 150, 40, "넓은 면은 옅게", color=NAVY, align="left"),
            g.R(190, 136, 54, 38, ORG, 0.35, radius=8, anim="pop"), g.X(0, 204, 280, 34, "진한 색은 작은 곳에", d=0.35)]
def d_scrim(g):
    return [g.R(20, 36, 240, 200, "#8FA7C9", radius=10), g.C(170, 60, 54, "#F4D9A8"),
            g.R(20, 116, 240, 40, "#06101F", 0.3, radius=0, alpha=0.35), g.R(20, 156, 240, 80, "#06101F", 0.3, radius=0, alpha=0.8),
            g.X(36, 170, 210, 50, "글자는 여기", fs=28, color=WHITE, weight=800, align="left", d=0.5)]
def d_duotone(g):
    return [g.R(20, 60, 112, 140, "#1F3A66", radius=10), g.C(50, 86, 52, "#9DB4D6"), g.R(40, 150, 72, 50, "#0B1B33", radius=0),
            g.R(148, 60, 112, 140, "#1F3A66", 0.25, radius=10), g.R(164, 96, 80, 104, "#0B1B33", 0.25, radius=0), g.C(196, 74, 30, "#9DB4D6", 0.25),
            g.X(0, 212, 280, 34, "두 색만 · 한 벌처럼")]
def d_hairline(g):
    return [g.R(30, 50, 220, 150, WHITE, radius=8, stroke=LINE, sw=2), g.R(50, 74, 110, 16, NAVY), g.R(50, 104, 180, 10, GRY, radius=3), g.R(50, 124, 150, 10, GRY, radius=3),
            g.R(30, 150, 220, 2, LINE, 0.3, radius=0, anim="wipe"), g.R(50, 166, 70, 18, ORG, 0.4), g.X(0, 214, 280, 34, "그림자 없이 선 하나")]
def d_radius(g):
    return [g.R(30, 40, 220, 150, WHITE, radius=32, shape="round", stroke=NAVY, sw=3), g.R(46, 56, 188, 118, NAVY, 0.25, radius=16, shape="round"),
            g.X(0, 206, 280, 40, "32 − 16 = 16", fs=28, color=ORG, weight=800, d=0.4)]
def d_separate(g):
    return [g.R(20, 44, 50, 34, NAVY), g.R(98, 44, 50, 34, NAVY), g.X(170, 44, 100, 34, "여백", color=NAVY, align="left"),
            g.R(20, 116, 50, 34, NAVY, 0.15), g.R(83, 110, 2, 46, MUT, 0.15, radius=0), g.R(98, 116, 50, 34, NAVY, 0.15), g.X(170, 116, 100, 34, "가는 선", align="left", d=0.15),
            g.R(12, 180, 144, 50, GRY2, 0.3, radius=8), g.R(20, 188, 50, 34, NAVY, 0.3), g.R(98, 188, 50, 34, NAVY, 0.3), g.X(170, 188, 100, 34, "옅은 면", align="left", d=0.3)]
def d_solid(g):
    e = [g.R(20, 40 + i * 30, 240, 14, ORG if i % 2 else GRY, radius=3) for i in range(7)]
    return e + [g.R(50, 66, 180, 140, WHITE, 0.3, radius=10, alpha=0.92, stroke=LINE, sw=2, anim="rise"), g.X(50, 110, 180, 50, "읽히는 글", fs=28, color=NAVY, weight=800, d=0.4)]
def d_stagger(g):
    return [g.R(30 + i * 58, 60, 46, 150, NAVY if i < 3 else ORG, i * 0.14, radius=8, anim="rise", dur=0.6) for i in range(4)] + [g.X(0, 222, 280, 34, "0.14초씩 차례로")]
def d_overshoot(g):
    return [g.X(60, 86, 160, 80, "신규", fs=40, color=WHITE, weight=900, d=0.3, fill=ORG, radius=40, pad=0, valign="middle", anim="pop", ease="back", dur=0.7), g.X(0, 196, 280, 34, "넘쳤다 제자리로")]
def d_mask(g):
    return [g.X(10, 76, 260, 70, "닦아 내기", fs=44, color=NAVY, weight=900, d=0.3, anim="mask", dur=0.9), g.R(50, 160, 180, 5, ORG, 0.9, radius=0, anim="wipe")]
def d_kinetic(g):
    return [g.X(10, 76, 260, 70, "한 글자씩", fs=48, color=ORG, weight=900, d=0.3, anim="chars", dur=0.9), g.X(0, 170, 280, 34, "핵심 낱말 하나에만")]
def d_morph(g):
    return [g.R(20, 60, 240, 130, WHITE, radius=10, stroke=LINE, sw=2), g.R(150, 76, 96, 98, NAVY, 0.4, radius=8, anim="right", dur=0.7), g.Ln(40, 124, 90, 0, 0.2, stroke=ORG, sw=4, arrow="end", rev=True),
            g.X(0, 204, 280, 34, "다음은 오른쪽에서")]
def d_enterexit(g):
    return [g.X(16, 44, 250, 34, "들어올 때 0.3초", color=NAVY, align="left"), g.R(16, 84, 216, 22, NAVY, 0.1, anim="wipe", dur=0.9),
            g.X(16, 140, 250, 34, "나갈 때 0.2초", color=ORG, align="left", d=0.3), g.R(16, 180, 144, 22, ORG, 0.4, anim="wipe", dur=0.6)]
def d_idle(g):
    return [g.C(90, 70, 100, ORG, 0.2, anim="pop", idle="ripple", idleC="232,89,12", idleP=3), g.C(36, 196, 22, GRY2), g.C(74, 196, 22, GRY2), g.C(206, 196, 22, GRY2), g.X(100, 190, 100, 34, "한 곳만")]
def d_choreo(g):
    return [g.R(20, 30, 240, 212, WHITE, 0, radius=10, stroke=LINE, sw=2), g.R(38, 50, 140, 20, NAVY, 0.4, anim="wipe"),
            g.R(38, 92, 204, 12, GRY, 0.8, radius=3, anim="rise"), g.R(38, 114, 180, 12, GRY, 0.9, radius=3, anim="rise"), g.R(38, 136, 196, 12, GRY, 1.0, radius=3, anim="rise"),
            g.R(38, 188, 204, 36, ORG, 1.5, radius=6, anim="wipe")]
def d_direct(g):
    rows = [("가", 31, ORG), ("나", 24, GRY), ("다", 18, GRY)]; e = []
    for i, (n, v, c) in enumerate(rows):
        w = round(150 * v / 31)
        e += [g.R(20, 54 + i * 60, w, 34, c, i * 0.12, anim="wipe"), g.X(20 + w + 10, 54 + i * 60, 100, 34, "%s %d" % (n, v), fs=26, color=NAVY if i == 0 else MUT, weight=800, align="left", d=0.2 + i * 0.12)]
    return e
def d_spark(g):
    hs = [18, 26, 22, 34, 30, 44, 40, 58]
    return [g.X(10, 60, 120, 90, "27", fs=76, color=NAVY, weight=900, lh=1.0)] + [g.R(140 + i * 15, 138 - h, 10, h, ORG if i == 7 else GRY, i * 0.06, radius=2, anim="rise") for i, h in enumerate(hs)] + [g.X(0, 180, 280, 34, "숫자 옆 작은 추세")]
def d_multiples(g):
    e = []
    for k in range(3):
        x = 16 + k * 86; e.append(g.R(x, 60, 76, 120, WHITE, k * 0.15, radius=6, stroke=LINE, sw=2))
        for i, h in enumerate([(40, 60, 80), (70, 50, 30), (30, 80, 50)][k]):
            e.append(g.R(x + 10 + i * 20, 172 - h, 14, h, ORG if i == k else GRY, k * 0.15 + 0.1, radius=2, anim="rise"))
    return e + [g.X(0, 196, 280, 34, "같은 축 · 같은 크기")]
def d_annot(g):
    hs = [40, 48, 44, 110, 96]; e = [g.R(26 + i * 48, 220 - h, 34, h, ORG if i == 3 else GRY, i * 0.08, radius=4, anim="rise") for i, h in enumerate(hs)]
    return e + [g.X(60, 62, 200, 40, "여기서 급증", fs=26, color=ORG, weight=800, d=0.6)]
def d_copyspace(g):
    return [g.R(20, 46, 240, 170, NAVY, radius=10), g.C(176, 96, 64, ORG, 0.2), g.R(36, 80, 104, 16, WHITE, 0.4, radius=3, anim="wipe"), g.R(36, 108, 84, 10, "#9DB4D6", 0.5, radius=3, anim="wipe"),
            g.R(28, 62, 124, 138, NAVY, 0.3, radius=6, stroke="#9DB4D6", sw=2, dash=True, alpha=0.01), g.X(0, 224, 280, 34, "왼쪽은 글자 자리")]
def d_shot(g):
    e = []
    for k, (hd, bw, bh) in enumerate([(16, 16, 40), (34, 52, 44), (66, 0, 0)]):
        x = 14 + k * 88; e.append(g.R(x, 56, 78, 110, WHITE, k * 0.15, radius=6, stroke=NAVY, sw=3))
        cy = {0: 86, 1: 78, 2: 78}[k]
        e.append(g.C(x + 39 - hd // 2, cy, hd, NAVY, k * 0.15 + 0.1))
        if bw: e.append(g.R(x + 39 - bw // 2, 166 - bh - 3, bw, bh, NAVY, k * 0.15 + 0.1, radius=4))
    return e + [g.X(0, 184, 280, 34, "전신 · 허리 위 · 얼굴")]
def d_light(g):
    return [g.C(92, 62, 124, ORG, 0.3), g.C(102, 62, 124, NAVY, 0), g.Ln(16, 124, 60, 0, 0.5, stroke=ORG, sw=4, arrow="end"), g.X(0, 204, 280, 34, "뒤 왼쪽에서 테두리 빛")]
def d_dof(g):
    return [g.C(20, 40, 90, GRY2, 0, alpha=0.7), g.C(150, 30, 110, GRY2, 0.1, alpha=0.5), g.C(96, 110, 80, GRY2, 0.1, alpha=0.6),
            g.C(112, 84, 56, NAVY, 0.35), g.R(98, 146, 84, 80, NAVY, 0.35, radius=14), g.X(182, 196, 90, 34, "선명", color=ORG, d=0.5)]
def d_states(g):
    rows = [("기본", NAVY, 1, None), ("올림", "#2B4F8A", 1, None), ("누름", "#06101F", 1, None), ("초점", NAVY, 1, ORG), ("비활성", GRY, 0.6, None)]; e = []
    for i, (n, c, a, st) in enumerate(rows):
        r, cc = divmod(i, 2)
        if st: e.append(g.R(18 + cc * 128 - 6, 34 + r * 76 - 6, 128, 64, PALE, i * 0.1, radius=14, shape="round", stroke=st, sw=4))
        e.append(g.X(18 + cc * 128, 34 + r * 76, 116, 52, n, fs=24, color=WHITE, weight=800, d=i * 0.1, fill=c, radius=10, pad=0, valign="middle", alpha=a))
    return e
def d_variant(g):
    return [g.X(50, 36, 180, 54, "주 단추", fs=24, color=WHITE, weight=800, fill=NAVY, radius=10, pad=0, valign="middle"),
            g.R(50, 110, 180, 54, WHITE, 0.15, radius=10, shape="round", stroke=NAVY, sw=3), g.X(50, 110, 180, 54, "보조", fs=24, color=NAVY, weight=800, d=0.15, valign="middle"),
            g.X(50, 184, 180, 54, "<u>글자만</u>", fs=24, color=NAVY, weight=800, d=0.3, valign="middle")]
def d_squint(g):
    return [g.R(20, 40, 150, 40, NAVY, radius=20, alpha=0.9), g.R(20, 100, 220, 22, GRY2, 0.1, radius=11), g.R(20, 134, 190, 22, GRY2, 0.1, radius=11),
            g.R(20, 180, 96, 44, ORG, 0.3, radius=22, alpha=0.9, idle="glow", idleC="232,89,12", idleP=3), g.X(130, 186, 140, 34, "먼저 보이나", d=0.4)]
def d_stress(g):
    return [g.R(30, 44, 170, 170, WHITE, radius=10, stroke=LINE, sw=2), g.R(46, 70, 222, 22, ORG, 0.3, anim="wipe", dur=0.8), g.R(46, 110, 120, 12, GRY, radius=3), g.R(46, 132, 100, 12, GRY, radius=3),
            g.X(196, 104, 80, 40, "넘침", fs=24, color=ORG, weight=800, d=0.8), g.X(0, 224, 280, 34, "가장 긴 제목 넣어 보기")]


# ───────── 장 ─────────
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 012 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "이름을 아는 것 다음은<br>숫자 · 기준 · 검수입니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "디자인 요청 말 사전 심화 — 기본 용어집 · 레퍼런스 009 다음 단계<br>심화 용어 48개 · 요청서 여덟 칸 · 느낌 말 바꾸기 12개", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    lv = [("1", "이름", "“벤토 그리드로”", "#5E7399"), ("2", "숫자", "“8의 배수 · 0.3초 · 4.5:1”", "#5E7399"), ("3", "기준 · 검수", "“지킬 것 · 하지 말 것 · 확인 방법”", ORG)]
    for k, (no, t, ex, c) in enumerate(lv):
        x = 110 + k * 570
        els += [S(p, x, 690 - k * 40, 540, 190 + k * 40, c, radius=14, anim="rise", dur=0.7, delay=0.9 + k * 0.18),
                T(p, x + 30, 706 - k * 40, 200, 70, no + "단계", fs=30, color="#FFFFFF", weight=700, lh=1.2, anim="fade", delay=1.2 + k * 0.18),
                T(p, x + 30, 752 - k * 40, 480, 70, t, fs=48, color=WHITE, weight=900, lh=1.2, anim="fade", delay=1.2 + k * 0.18),
                T(p, x + 30, 826 - k * 40, 490, 44, ex, fs=26, color=WHITE, weight=600, lh=1.2, anim="fade", delay=1.3 + k * 0.18)]
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 문서 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 계단 세 칸 — 1단계 이름(기본 용어집이 다루는 곳), 2단계 숫자, 3단계 기준 · 검수(이 교안이 다루는 곳).\n"
        "[이 교안] 사용자 요청(2026-12-25): 디자인스킨 허브 「디자인 용어집」(design.duonhub.kr/glossary.html)은 기본이고, 그 이상의 레퍼런스를 만든다. 그 용어집의 63개 용어 · 말 바꾸기 10개, 그리고 같은 용어집을 다룬 레퍼런스 009(지시어 사전) · 010(색과 대비)과 겹치지 않는 것만 실었다.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "이 교안이 다루는 곳 · 한 장 요약") + [D.H1(p, "기본은 ‘무엇’의 이름, 심화는 ‘얼마나 · 어디까지 · 어떻게 확인’")]
    items = [("기본 용어집 · 레퍼런스 009", "이름을 안다", "여백 · 격자 · 정렬 · 행간<br>대비 · 카드 · 등장 · 분위기 …<br><b>용어집 63개 · 009 의 48개</b><br>애매한 말 바꾸기<br>조립 다섯 칸(+ 009 의 두 칸)", NAVY),
             ("이 교안 ①", "숫자와 규칙으로 말한다", "간격 8의 배수 · 크기 2.5배<br>낱말 줄바꿈 · 소수점 맞춤<br>차례로 0.1초 · 넘쳤다 돌아오기<br><b>심화 용어 48개</b><br>(용어마다 시연 + 요청 문장)", NAVY),
             ("이 교안 ②", "기준 · 제약 · 검수까지 말한다", "누가 어디서 보나<br>지킬 것 · 하지 말 것<br>어떤 화면에서 어떻게 확인하나<br><b>요청서 여덟 칸</b><br>느낌 말 바꾸기 12개", ORG)]
    for k, (kk, t, d, c) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6, stroke=c if k == 2 else LINE, sw=3 if k == 2 else 2),
                T(p, x + 40, 282, 460, 40, kk, fs=26, color=ORG if k else MUT, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 330, 470, 110, t, fs=40, color=NAVY, weight=800, lh=1.25, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 470, 480, 350, d, fs=30, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "이름만 말하면 AI 가 정도를 정합니다. 정도 · 범위 · 확인 방법까지 말해야 결과가 같습니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 기본 용어집과 레퍼런스 009, 2 · 3 이 교안, 4 결론 띠.\n[앞 단계] 레퍼런스 009 「디자인 지시어 사전」이 같은 용어집을 바탕으로 말 바꾸기 14쌍 · 낱말 48개 · 일곱 칸 조립을 다뤘다. 이 교안은 그다음이다.\n[바탕 자료] 디자인스킨 허브 「디자인 용어집」 — 조립 공식 다섯 칸, 말 바꾸기 사전 10개, 용어 63개(레이아웃 10 · 타이포 7 · 컬러 8 · 컴포넌트 11 · 인터랙션 7 · 반응형 · 상태 7 · 접근성 5 · 무드 8). 원문과 자료 파일을 직접 읽어 센 숫자(2026-12-25).\n"
        "[판단] ‘이름 → 숫자 → 기준 · 검수’ 세 단계 구분은 Claude 가 정리한 틀이다.\n" + SRCNOTE)


@D.add
def brief8(n, N):
    p = "b8"; els = D.chrome(n, N, "요청서 — 다섯 칸에서 여덟 칸으로") + [D.H1(p, "모양 다섯 칸 앞뒤에 ‘누가 보나’와 ‘어떻게 확인하나’를 붙입니다")]
    slots = [("1", "독자 · 목적", "학교장 보고 · 7분<br>결정 하나 받기", 1), ("2", "보는 곳", "회의실 화면 1920<br>+ 휴대폰 가로", 1),
             ("3", "구조", "한 장 = 메시지 하나<br>맨 아래 결론 띠", 2), ("4", "숫자 기준", "글자 24 이상<br>간격 8의 배수", 2),
             ("5", "지킬 것", "기존 양식 · 용어<br>확정된 숫자", 3), ("6", "하지 말 것", "그라데이션 · 빛 번짐<br>이모지 · 새 색", 3),
             ("7", "참고 기준", "이 교안 12장처럼<br>붙인 양식 그대로", 4), ("8", "검수", "네 화면 크기 캡처<br>넘침 · 대비 확인", 4)]
    for k, (no, t, ex, st) in enumerate(slots):
        r, c = divmod(k, 4); x = 110 + c * 430; y = 236 + r * 220
        new = k in (0, 1, 4, 5, 6, 7)
        els += [D.card(p, x, y, 410, 204, step=st, anim="rise", dur=0.5, delay=(k % 2) * 0.12, stroke=ORG if new else LINE, sw=3 if new else 2),
                T(p, x + 24, y + 18, 60, 60, no, fs=44, color=ORG if new else GRY, weight=900, lh=1.0, step=st, anim="fade", delay=0.1 + (k % 2) * 0.12),
                T(p, x + 84, y + 22, 310, 50, t, fs=34, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.1 + (k % 2) * 0.12),
                T(p, x + 24, y + 96, 370, 90, ex, fs=26, color=INK, weight=500, lh=1.4, step=st, anim="fade", delay=0.15 + (k % 2) * 0.12)]
    els.append(D.code(p, 110, 690, 1700, 190, "학교장 보고 7분용 · 회의실 화면과 휴대폰 가로에서 본다. 한 장에 메시지 하나, 맨 아래 결론 띠. 글자는 24 이상, 간격은 8의 배수. "
               "붙인 양식의 제목 체계 · 용어 · 숫자는 그대로 두고, 그라데이션 · 빛 번짐 · 이모지 · 새 색은 쓰지 마. 12장과 같은 모양으로 만들고, "
               "네 가지 화면 크기로 띄워 넘침과 대비를 확인한 뒤 캡처와 함께 알려 줘.", fs=29, step=5, anim="fade"))
    els += D.band(p, "주황 테두리 여섯 칸이 새로 더한 칸 — 모양보다 ‘쓰임 · 제약 · 확인’이 결과를 가릅니다", 6)
    return D.slide("brief8", els, D.light_bg(n),
        "[클릭] 1~4 칸 두 개씩, 5 한 문단으로 이은 요청문, 6 결론 띠.\n[말할 내용] 기본 용어집의 조립 공식은 무드 · 레이아웃 · 컬러 · 타이포 · 인터랙션 다섯 칸으로, 모두 ‘모양’이다. 레퍼런스 009 는 여기에 ‘누가 어디서’ · ‘하지 말 것’ 두 칸을 더했다. 여기서는 모양 다섯을 3 구조 · 4 숫자 기준 두 칸에 모으고, 지킬 것 · 참고 기준 · 검수까지 붙여 여덟 칸으로 했다.\n"
        "[판단] 여덟 칸 구성과 예문은 Claude 가 사용자의 작업 방식(양식 우선 · 수정 범위 지키기 · 기기별 확인)에 맞춰 정리한 것이다.\n" + SRCNOTE)


def rephrase_slide(sid, kicker, title, rows, band, notes):
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, (vague, why, better) in enumerate(rows):
            y = 232 + k * 108; st = k // 2 + 1; dl = (k % 2) * 0.15
            els += [D.card(p, 110, y, 1700, 98, step=st, anim="rise", dur=0.5, delay=dl, radius=12),
                    T(p, 134, y, 380, 98, "✕ “" + vague + "”", fs=28, color=MUT, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=dl + 0.1),
                    T(p, 520, y, 400, 98, why, fs=24, color=INK, weight=500, valign="middle", lh=1.35, step=st, anim="fade", delay=dl + 0.15),
                    S(p, 940, y + 10, 6, 78, ORG, shape="rect", radius=0, step=st, anim="fade", delay=dl + 0.2),
                    T(p, 946, y + 10, 850, 78, better, fs=24, color=NAVY, weight=700, valign="middle", lh=1.35, fill=SAY, pad=12, radius=0, step=st, anim="fade", delay=dl + 0.2)]
        els += D.band(p, band, 4)
        return D.slide(sid, els, D.light_bg(n), "[클릭] 1~3 두 줄씩(왼쪽 = 흔들리는 말, 가운데 = 까닭, 오른쪽 = 바꾼 말), 4 결론 띠.\n" + notes + "\n" + SRCNOTE)
    D.add(fn)


rephrase_slide("rp1", "느낌 말 바꾸기 ① — 화면을 보고 드는 느낌", "느낌은 맞습니다. 다만 무엇을 바꿀지로 옮겨 말합니다", [
    ("밋밋해", "색이 모자란 것이 아니라<br>크기 차이가 없다는 뜻입니다", "색을 더하지 말고, 제목과 본문의 크기 차이를 2.5배로 벌리고 한 곳만 강조색으로 해 줘."),
    ("뭔가 허전해", "빈 곳이 아니라 초점이<br>없는 경우가 많습니다", "요소를 더하지 말고, 핵심 숫자 하나를 지금의 두 배로 키워 초점을 만들어 줘."),
    ("답답해", "양이 많거나 간격이<br>좁다는 뜻입니다", "항목을 다섯에서 셋으로 줄이고, 묶음 사이 간격을 48로 넓혀 줘. 글자는 줄이지 말고."),
    ("촌스러워", "색 수 · 굵기 수 · 테두리가<br>많을 때 그렇게 보입니다", "색은 무채색에 강조색 하나, 글자 굵기는 두 가지만, 테두리 · 그림자는 빼 줘."),
    ("산만해", "시작선과 크기가<br>제각각이라는 뜻입니다", "모든 요소의 왼쪽 시작선을 하나로 맞추고, 글자 크기를 세 단계로만 줄여 줘."),
    ("어딘가 어색해", "대개 시작선 · 간격 · 굵기<br>가운데 하나가 어긋났습니다", "시작선 · 간격 · 굵기 가운데 어긋난 곳을 찾아 목록으로 알려 주고, 고치기 전에 보여 줘.")],
    "느낌 말 다음에 ‘무엇을 · 얼마나’를 한 줄 붙이면 됩니다",
    "[말할 내용] 기본 용어집의 말 바꾸기 10개(예쁘게 · 깔끔하게 · 고급스럽게 · 눈에 띄게 · 요즘 스타일로 · 가독성 좋게 · 모바일도 잘 되게 · 색 좀 바꿔줘 · 좀 더 심플하게 · 역동적으로)와 그리고 레퍼런스 009 의 14쌍과 겹치지 않는 표현만 골랐다.\n[판단] 까닭과 바꾼 말은 Claude 가 정리한 것.")

rephrase_slide("rp2", "느낌 말 바꾸기 ② — 고쳐 달라고 할 때", "고칠 때는 범위 · 그대로 둘 것 · 확인 방법을 함께 말합니다", [
    ("저번처럼", "어느 자료의 무엇을<br>따를지 가리켜야 합니다", "레퍼런스 003 의 7장처럼 — 배치와 색만 따르고, 글은 지금 것을 그대로 써 줘."),
    ("더 전문적으로", "전문성은 꾸밈이 아니라<br>근거와 일관성에서 나옵니다", "용어를 원문 그대로 통일하고, 숫자마다 출처와 기준일을 붙이고, 꾸밈 요소는 빼 줘."),
    ("여기만 살짝", "‘살짝’의 크기와 건드리지<br>않을 곳을 정해야 합니다", "이 카드의 안쪽 여백만 16에서 24로. 다른 카드와 글자 크기는 건드리지 마."),
    ("다른 안도 보여 줘", "무엇을 달리할지 정하지<br>않으면 전부 달라집니다", "배치만 다른 두 안을 같은 크기 화면으로 나란히 보여 줘. 색과 글은 같게."),
    ("일단 빨리", "무엇을 뒤로 미룰지<br>정해 주면 됩니다", "꾸밈과 움직임은 빼고 구조와 글만 먼저 보여 줘. 확인한 뒤에 다듬자."),
    ("원래대로", "어느 때의 원래인지<br>가리켜야 합니다", "방금 바꾼 색만 되돌리고 간격 수정은 그대로 둬. 되돌린 뒤 화면을 다시 보여 줘.")],
    "수정 요청 한 줄 = 어디를 + 무엇을 + 그대로 둘 것 + 확인 방법",
    "[앞 단계] 범위 · 자리 · 수치 · 전후로 말하기는 레퍼런스 009 의 17장에서 다뤘다. 여기는 그 뒤에 자주 나오는 말이다.\n[판단] 수정 요청의 네 요소(범위 · 바꿀 것 · 유지 · 확인)는 Claude 가 정리한 틀. 사용자의 작업 지침(‘이 부분만 수정’이면 그 범위만)과 맞췄다.")


term_slide("t01", "배치 ① — 간격과 묶음", "간격은 감으로 띄우지 않고, 정해 둔 단계에서 고릅니다", [
    ("간격 체계", "Spacing scale · 8pt grid", "띄우는 값을 8의 배수 몇 개로 정해 두고 그 안에서만 고르는 약속", "간격은 8의 배수로만 써 줘. 묶음 안은 16, 묶음 사이는 48.", d_spacing),
    ("근접성", "Proximity", "가까이 놓인 것은 선이 없어도 한 묶음으로 읽힙니다", "관련된 것끼리 붙이고 묶음 사이는 세 배로 벌려 줘. 구분선은 빼고.", d_prox),
    ("광학 정렬", "Optical alignment", "숫자상 가운데가 아니라 눈에 가운데로 보이게 맞추는 것", "세모 · 둥근 아이콘은 눈으로 봐서 가운데 오게 조금 밀어 줘.", d_optical),
    ("밀도", "Density", "한 화면에 담는 양. 발표용은 낮게, 나눠 주는 표는 높게", "발표용이니 밀도를 낮춰 줘. 이 장 내용의 절반은 노트로 옮겨 줘.", d_density)],
    "선 · 상자로 나누기 전에 간격부터 — 간격이 맞으면 선이 필요 없습니다",
    "[출처 · 확인] 8의 배수 간격은 널리 쓰는 실무 관행(구글 머티리얼 디자인 등)이나 원문은 이번에 열어 보지 않았다. 근접성은 게슈탈트 원리. ‘묶음 안 16 · 사이 48’ · ‘세 배’는 우리 기준(판단).")

term_slide("t02", "배치 ② — 눈이 가는 길", "먼저 볼 곳을 하나 정하고, 눈이 가는 길 위에 놓습니다", [
    ("시선 흐름", "Reading path · Z / F pattern", "눈은 왼쪽 위에서 시작합니다. 그 길에 중요한 것을 차례로 놓습니다", "왼쪽 위 제목 → 오른쪽 핵심 숫자 → 맨 아래 결론 순서로 눈이 가게 놓아 줘.", d_zpath),
    ("초점 하나", "Focal point", "한 장에서 가장 먼저 보일 한 곳. 둘이면 둘 다 약해집니다", "이 장에서 먼저 볼 것은 숫자 하나야. 나머지는 회색으로 낮춰 줘.", d_focal),
    ("삼분할", "Rule of thirds", "사진을 가로 · 세로 세 칸으로 나눈 선 위에 주제를 두는 구도", "사진의 주제는 오른쪽 3분의 1 선에 두고 왼쪽은 글 자리로 비워 줘.", d_thirds),
    ("비대칭 균형", "Asymmetric balance", "가운데로 모으지 않고 큰 것 하나와 작은 것 하나로 무게를 맞춥니다", "가운데 정렬 대신 왼쪽에 큰 제목, 오른쪽 아래 작은 그림 하나로 맞춰 줘.", d_asym)],
    "초점은 한 장에 하나 — 둘을 강조하면 아무것도 강조되지 않습니다",
    "[출처 · 확인] 닐슨 노먼 그룹(NN/g)은 2006년 눈 추적 연구에서 웹 글을 F 모양으로 훑는 경향을 보고했고, 이는 읽을 단서가 없을 때 나오는 기본 훑기라서 좋은 구성으로 막아야 한다고 설명한다(검색 요약). Z 모양 · 삼분할은 널리 알려진 구도 관행(원문 미확인).")

term_slide("t03", "글자 ① — 한글 줄바꿈과 표기", "한글은 낱말에서 끊고, 숫자와 부호는 표기를 맞춥니다", [
    ("낱말 단위 줄바꿈", "word-break: keep-all", "한글이 낱말 중간에서 끊기지 않게 하는 설정. 제목에서 특히 중요합니다", "한글은 낱말 중간에서 끊기지 않게 해 줘. 한 글자만 다음 줄에 남기지 말고.", d_keepall),
    ("제목 줄 균형", "text-wrap: balance", "두세 줄 제목의 줄 길이를 비슷하게 나누는 것", "두 줄 제목은 줄 길이가 비슷하게 나누고, 끝줄에 낱말 하나만 남기지 마.", d_balance),
    ("소수점 맞춤", "Decimal alignment", "표의 숫자를 소수 자릿수까지 통일해 소수점이 한 줄에 서게 하는 것", "표의 숫자는 오른쪽 정렬하고 소수 자릿수를 하나로 통일해 줘.", d_tabular),
    ("부호 표기 통일", "Punctuation consistency", "물결표 · 가운뎃점 · 괄호 앞뒤 띄어쓰기를 문서 전체에서 한 가지로 맞추는 것", "물결표 · 가운뎃점 · 괄호의 띄어쓰기를 문서 전체에서 한 가지로 통일해 줘.", d_measure)],
    "줄바꿈은 엔진에 맡기지 말고 제목마다 끊을 자리를 정해 줍니다",
    "[출처 · 확인] text-wrap: balance 는 CSS Text Level 4 의 값으로, 브라우저가 줄 길이를 고르게 나눈다(크롬 개발자 문서 — 여섯 줄 이하의 짧은 글에만 적용, 검색 요약). word-break: keep-all 은 CSS 표준 속성이나 이번에 원문을 열어 보지 않았다.\n[이어 보기] 줄 길이 · 숫자 줄 맞춤은 레퍼런스 009 의 8장에서 다뤘다.\n[판단] 부호 표기를 어느 쪽으로 통일할지는 기관의 문서 기준을 따른다(여기서는 ‘한 가지로’만 말한다 — 공문서 규정 원문은 확인하지 않음).")

term_slide("t04", "글자 ② — 크기의 위계", "크기 차이는 어중간하게 두지 않고 확실하게 벌립니다", [
    ("크기 대비", "Size contrast", "제목과 본문의 크기 배율. 1.2배는 실수처럼, 2.5배는 의도처럼 보입니다", "제목은 본문의 2.5배 이상으로 키워 줘. 어중간한 크기는 쓰지 말고.", d_sizecon),
    ("작은 머리말", "Eyebrow · kicker", "제목 위에 놓는 작은 한 줄. 지금 어느 구역인지 알려 줍니다", "제목 위에 구역 이름을 작은 회색 글자로 두고, 제목은 단정형 한 문장으로.", d_eyebrow),
    ("주인공 숫자", "Hero number · big stat", "숫자 하나를 가장 크게, 단위는 작게, 설명은 한 줄로 붙이는 구성", "핵심 숫자 하나를 120 크기로, 단위는 그 절반, 설명은 아래 한 줄로.", d_bignum),
    ("세로 리듬", "Vertical rhythm", "제목 아래 · 문단 사이 · 구역 사이 간격을 세 단계로 구분하는 것", "제목 아래 8, 문단 사이 24, 구역 사이 56 — 세 단계 간격으로만 써 줘.", d_rhythm)],
    "크기는 세 단계면 충분합니다 — 가장 큰 것 · 읽는 것 · 곁들이는 것",
    "[판단] 배율 2.5배 · 숫자 크기 120 · 간격 8 · 24 · 56 은 1920 × 1080 발표 화면을 기준으로 한 우리 기준이다. 시연의 ‘80명’은 예시 숫자.")

term_slide("t05", "색 ① — 색을 고르는 규칙", "색은 고르는 것이 아니라 역할을 나눠 주는 것입니다", [
    ("색 역할", "Color role · design token", "색에 ‘바탕 · 글자 · 강조’ 같은 이름표를 붙여 그 이름으로만 쓰는 것", "색을 직접 적지 말고 바탕 · 카드 · 글자 · 선 · 강조 역할로 정해 두고 써 줘.", d_token),
    ("밝기 단계", "Tonal ramp", "한 색을 밝기만 달리해 여러 단계로 늘어놓은 것", "남색 하나를 밝기 다섯 단계로 만들어 바탕 · 선 · 글자에 나눠 써 줘.", d_ramp),
    ("기운 도는 회색", "Tinted neutral", "순수 회색 대신 주 색의 기운을 조금 섞은 회색. 화면이 한 벌로 묶입니다", "회색은 순수 회색 말고 남색 기운이 살짝 도는 회색으로 통일해 줘.", d_tinted),
    ("어두운 바탕 보정", "Dark surface tuning", "어두운 장에서는 순백 글자가 눈부십니다. 흰색은 낮추고 강조색은 밝힙니다", "어두운 장에서는 글자를 순백 대신 조금 낮춘 흰색으로, 강조색은 한 단계 밝게.", d_603010)],
    "새 색이 필요해 보이면 색을 더하지 말고 같은 색의 밝기를 바꿉니다",
    "[이어 보기] 60 · 30 · 10 과 대비 계산은 레퍼런스 009 · 010 에서 다뤘다.\n[출처 · 확인] 디자인 토큰 · 색 역할은 디자인 시스템에서 널리 쓰는 말.\n[참고] TAESTEP 의 색 이름표(title · fg · muted · accent · ink · bg2 · card · line)가 바로 색 역할이다.")

term_slide("t06", "색 ② — 색을 쓰는 자리", "색 하나에 뜻 하나, 넓은 곳일수록 옅게 씁니다", [
    ("색의 뜻 고정", "Color meaning lock", "한 번 뜻을 준 색은 끝까지 그 뜻으로만 쓰는 것. 꾸밈에 쓰면 뜻이 흐려집니다", "주황은 끝까지 ‘주의’ 뜻으로만 쓰고, 꾸밈에는 쓰지 말아 줘.", d_contrast3),
    ("넓으면 옅게", "Tint for large areas", "넓은 면에는 옅은 색, 좁은 곳에만 진한 색을 쓰는 것", "넓은 면은 강조색을 옅게 푼 색으로, 진한 강조색은 작은 표시에만 써 줘.", d_redundant),
    ("글자 덮개", "Scrim · overlay", "사진 위 글자 뒤에만 까는 어두운 반투명 면", "글자 뒤에만 아래가 진한 어두운 덮개를 깔아 줘. 사진 전체는 어둡게 하지 말고.", d_scrim),
    ("두 색 사진", "Duotone", "사진을 두 색으로만 바꾸는 처리. 서로 다른 사진이 한 벌이 됩니다", "사진들을 남색 한 톤으로 맞춰 서로 다른 사진이 한 벌처럼 보이게 해 줘.", d_duotone)],
    "색을 꾸밈에 쓰기 시작하면 그 색의 뜻이 사라집니다",
    "[이어 보기] 대비 숫자(4.5 · 3 · 7) · 색과 모양 함께 쓰기 · 색각 이상은 레퍼런스 010(색 스킨과 대비)에서 다뤘다.\n[판단] 네 용어의 풀이와 문장은 Claude 가 정리한 것(원문 미확인). 글자 덮개는 이 저장소의 규칙(글자는 그림의 어두운 면 안에만)과 같은 생각이다.")

term_slide("t07", "면과 선 — 나누는 방법", "나누는 방법은 한 화면에 하나만, 가장 가벼운 것부터 씁니다", [
    ("가는 선", "Hairline", "그림자 대신 1px 선 하나로 영역을 나누는 방식. 인쇄물처럼 단정합니다", "카드는 그림자 없이 1px 가는 선으로만 나누고, 선은 바탕보다 한 단계만 진하게.", d_hairline),
    ("모서리 규칙", "Radius scale · nested radius", "모서리 값을 하나로 정하고, 안쪽 상자는 바깥 값에서 여백을 뺍니다", "모서리는 8 하나로 통일하고, 안쪽 상자는 바깥 모서리에서 여백만큼 뺀 값으로.", d_radius),
    ("구분 세 가지", "Separation · space, line, tint", "영역을 나누는 세 방법 — 여백, 가는 선, 옅은 면", "구분은 여백 → 가는 선 → 옅은 면 순서로 고르고, 한 화면에 한 방법만 써 줘.", d_separate),
    ("반투명 단색", "Solid tint · no glass", "뒤를 흐리는 유리 효과 대신 불투명에 가까운 단색 면을 쓰는 것", "유리 흐림은 쓰지 마. 필요하면 90% 불투명한 단색 면으로 대신해 줘.", d_solid)],
    "여백으로 되면 선을 긋지 않고, 선으로 되면 면을 칠하지 않습니다",
    "[판단] 구분 방법의 순서(여백 → 선 → 면)와 ‘유리 효과 대신 단색’은 이 저장소의 앱 화면 기준(카드에 그림자 없음 · 모서리 8px 안팎 · 유리 흐림은 움직이는 배경 위에서 끊김 — 2026-12-14 · 12-17 사용자 결정)에 맞춘 우리 기준이다. 안쪽 모서리 = 바깥 모서리 − 여백은 널리 쓰는 계산법(원문 미확인).")

term_slide("t08", "움직임 ① — 나타나는 방식", "움직임마다 이름이 있습니다 — 이름으로 시키면 그대로 나옵니다", [
    ("차례로 등장", "Stagger", "여러 요소가 조금씩 시차를 두고 나타나는 것. 읽는 순서를 알려 줍니다", "카드 네 장은 0.1초 간격으로 차례로 떠오르게, 전체는 0.6초 안에 끝나게.", d_stagger),
    ("넘쳤다 돌아오기", "Overshoot · spring", "목표보다 살짝 더 갔다가 제자리로 돌아오는 탄력 있는 움직임", "배지는 살짝 넘쳤다가 제자리로 돌아오게. 본문 글에는 쓰지 말고.", d_overshoot),
    ("가렸다 열기", "Mask reveal", "가려 둔 것을 한쪽에서 닦아 내듯 드러내는 것", "제목은 왼쪽에서 닦아 내듯 0.7초에 드러나게 해 줘.", d_mask),
    ("글자 하나씩", "Kinetic type · per-character", "글자가 한 자씩 차례로 나타나는 것. 낱말 하나를 힘주어 말할 때", "핵심 낱말 하나만 글자마다 차례로 나오게. 문장 전체에는 쓰지 말고.", d_kinetic)],
    "탄력 · 글자 효과는 한 장에 한 곳 — 나머지는 조용히 떠오르기만",
    "[시연] 네 칸 모두 이 엔진의 실제 효과다 — 차례로 = 요소마다 delay, 넘쳤다 돌아오기 = anim pop + ease back, 가렸다 열기 = anim mask, 글자 하나씩 = anim chars(지시어 표는 docs/TAESTEP-모션-레퍼런스.md).\n[이어 보기] 길이 · 가속 곡선은 레퍼런스 002(모션 타이밍)에서 다뤘다. ‘0.1초 간격 · 0.6초 안’은 그 교안의 우리 기준.")

term_slide("t09", "움직임 ② — 순서와 이어짐", "무엇이 먼저 움직일지 정하면 움직임이 설명이 됩니다", [
    ("들어오는 방향", "Directional consistency", "다음은 오른쪽에서, 이전은 왼쪽에서. 방향이 앞뒤를 알려 줍니다", "다음 내용은 오른쪽에서, 돌아갈 때는 왼쪽에서 들어오게. 위아래와 섞지 말고.", d_morph),
    ("들고 나는 빠르기", "Enter / exit asymmetry", "나타날 때보다 사라질 때를 더 빠르게 하는 것. 기다림이 줄어듭니다", "나타날 때는 0.3초로 천천히 멈추게, 사라질 때는 0.2초로 더 빠르게.", d_enterexit),
    ("살아 있는 대기", "Idle motion", "멈춘 화면에서 한 곳만 은은하게 계속 움직이는 것", "멈춘 화면에서도 핵심 한 곳만 3초에 한 번 은은하게 숨 쉬게. 나머지는 가만히.", d_idle),
    ("움직임 순서", "Choreography", "여러 요소가 움직이는 차례. 바탕 → 제목 → 내용 → 결론", "움직이는 순서는 바탕, 제목, 내용, 결론. 한 번에 한 묶음만 움직이게.", d_choreo)],
    "방향 · 빠르기 · 순서가 늘 같으면 움직임은 눈에 띄지 않고 뜻만 남습니다",
    "[시연] 들어오는 방향 = anim right · left, 살아 있는 대기 = 요소의 idle(ripple · glow), 화살 위 빛 점 = idle travel.\n[이어 보기] 이어 움직이기(모핑)는 레퍼런스 004 · 009 에서 다뤘다.\n[판단] 0.3초 · 0.2초 · 3초는 우리 기준(사라질 때를 더 짧게 두는 것은 널리 쓰는 관행 — 원문 미확인).")

term_slide("t10", "숫자와 그래프", "그래프 안에 말을 적어 넣으면 범례와 설명이 필요 없습니다", [
    ("직접 라벨", "Direct labeling", "범례를 따로 두지 않고 막대 · 선 끝에 이름과 값을 바로 적는 것", "범례를 없애고 막대 옆 · 선 끝에 이름과 값을 직접 적어 줘.", d_direct),
    ("작은 추세선", "Sparkline", "숫자 옆에 붙이는 축 · 눈금 없는 아주 작은 그래프", "숫자 옆에 축과 눈금 없는 작은 추세 그래프를 붙이고 마지막 값만 강조색으로.", d_spark),
    ("같은 틀 여러 개", "Small multiples", "같은 축 · 같은 크기의 작은 그래프를 나란히 놓아 견주는 것", "기수별로 같은 축 · 같은 크기의 작은 그래프를 나란히 놓아 줘.", d_multiples),
    ("그래프 속 한마디", "Annotation · callout", "눈여겨볼 지점 바로 옆에 적는 짧은 설명", "꺾이는 지점 바로 옆에 짧은 설명을 적고, 그 막대만 강조색으로 해 줘.", d_annot)],
    "그래프 한 장 = 문장 하나 — 그 문장을 그래프 안에 적어 둡니다",
    "[출처 · 확인] 스파크라인 · 같은 틀 여러 개(small multiples)는 에드워드 터프티가 널리 알린 개념으로 알려져 있다(원문 미확인). 시연의 숫자는 모두 가상 예시.\n[이어 보기] 그래프 고르기 · 덜어내기는 레퍼런스 003(그래프와 도표)에서 다뤘다.")

term_slide("t11", "사진과 AI 그림", "그림을 시킬 때는 사진가의 말로 — 거리 · 빛 · 초점 · 빈자리", [
    ("글자 자리", "Negative space · copy space", "그림 안에 글자를 놓으려고 일부러 비워 둔 단순한 면", "주제는 오른쪽에 두고, 왼쪽 절반은 글자를 놓을 어둡고 단순한 여백으로 남겨 줘.", d_copyspace),
    ("샷 크기", "Shot size", "인물이 화면에 담기는 범위 — 전신 · 허리 위 · 얼굴", "허리 위까지 담고 눈높이에서, 인물은 화면 오른쪽 3분의 1에 세워 줘.", d_shot),
    ("빛의 방향", "Lighting · rim light", "빛이 들어오는 쪽. 뒤에서 오는 빛은 윤곽을 밝혀 인물을 떼어 냅니다", "왼쪽 뒤에서 들어오는 테두리 빛, 얼굴은 부드러운 정면 빛으로 밝혀 줘.", d_light),
    ("얕은 초점", "Shallow depth of field", "주제만 선명하고 배경은 흐린 상태. 배경이 복잡할 때 씁니다", "인물에 초점을 맞추고 배경은 흐리게. 85mm 렌즈로 찍은 느낌으로.", d_dof)],
    "복장 · 차량 · 계급장은 말로 설명하지 않고 기준 그림을 붙입니다",
    "[말할 내용] 전면 배경 그림은 글자 자리부터 정한다 — 이 저장소의 규칙(글자는 그림의 어두운 면 안에만)과 같다.\n[참고] 소방 복장 · 차량 · 계급장은 TAESTEP 교안 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」과 기동복 참고 그림이 기준이다(사용자 지침). 영상의 카메라 말은 레퍼런스 001 에서 다뤘다.\n[판단] 용어 풀이와 예문은 사진 · 영상에서 널리 쓰는 말을 Claude 가 정리한 것(원문 미확인).")

term_slide("t12", "부품과 검수", "만든 뒤 무엇을 확인할지도 요청에 넣습니다", [
    ("상태 한 벌", "State set", "단추 하나의 다섯 모습 — 기본 · 올림 · 누름 · 초점 · 비활성", "단추마다 기본 · 올림 · 누름 · 초점 · 비활성 다섯 상태를 모두 만들어 줘.", d_states),
    ("단추 세 종류", "Variant · primary, secondary, text", "쓰임에 따라 나눈 단추 모양 — 채운 것 · 테두리만 · 글자만", "단추는 채움 · 테두리 · 글자만 세 종류로. 한 화면에 채운 단추는 하나만.", d_variant),
    ("실눈 검사", "Squint test", "화면을 흐리게 보고도 핵심이 가장 먼저 보이는지 확인하는 것", "화면을 흐리게 만든 캡처로, 가장 먼저 보이는 것이 핵심인지 확인해 줘.", d_squint),
    ("넘침 검사", "Stress test · overflow", "가장 긴 글 · 가장 큰 숫자 · 빈 값을 넣어 깨지는지 보는 것", "가장 긴 제목과 빈 값을 넣어 보고, 네 가지 화면 크기에서 넘치는지 확인해 줘.", d_stress)],
    "“확인하고 캡처와 함께 알려 줘” — 이 한마디가 결과를 바꿉니다",
    "[출처 · 확인] 누르는 크기: WCAG 2.2 의 2.5.8(AA)은 24 × 24 CSS 픽셀 이상(간격 예외 있음), 2.5.5(AAA)는 44 × 44. 애플은 44pt, 구글 머티리얼은 48dp 를 권장한다(검색 요약). 기본 용어집의 44px 은 이 가운데 권장 쪽 숫자다.\n[참고] 네 가지 화면 크기 = 1920 × 1080 · 1366 × 768 · 844 × 390 · 390 × 844(이 저장소의 기기별 시인성 점검).")


@D.add
def examples(n, N):
    p = "ex"; els = D.chrome(n, N, "바로 쓰는 요청문 — 여덟 칸을 한 문단으로") + [D.H1(p, "세 가지 일에 그대로 붙여 넣는 요청문입니다")]
    rows = [("교안 한 장", "소방안전관리자 교육생 80명이 강의실 화면으로 보는 장이야. 메시지 하나에 주인공 숫자 하나(120), 맨 아래 결론 띠. 글자 24 이상, 간격 8의 배수. "
             "사진은 그대로 두고 글자는 사진의 어두운 면에만. 그라데이션 · 이모지 금지. 네 화면 크기로 띄워 겹침을 확인하고 캡처를 보여 줘."),
            ("한 장 보고서", "학교장 결재용 A4 한 장이야. 결론과 요청 사항을 맨 위에, 근거는 표로. 남색 · 회색만 쓰고 강조는 한 곳. 붙인 양식의 제목 체계와 용어는 그대로. "
             "자료에 없는 숫자는 넣지 말고 ‘확인 필요’로. 표의 숫자는 오른쪽 정렬 · 고정폭. 본문 · 표 · 붙임의 숫자가 서로 맞는지 대조해 줘."),
            ("앱 화면", "관리자가 노트북과 휴대폰에서 쓰는 목록 화면이야. 단색 바탕, 강조색 하나, 카드는 그림자 없이 가는 선, 모서리 8. 단추는 다섯 상태를 모두. "
             "빈 화면 · 찾는 것이 없을 때 · 불러오지 못했을 때를 따로 만들고 다음 할 일을 보여 줘. 가장 긴 제목을 넣어 여섯 화면 크기에서 확인해 줘.")]
    for k, (t, s) in enumerate(rows):
        y = 236 + k * 216
        els += [D.tag(p, 110, y + 6, 220, t, fill=ORG if k == 0 else NAVY, step=k + 1, anim="rise", dur=0.5),
                D.code(p, 350, y, 1460, 200, s, fs=26, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "칸을 다 채우지 않아도 됩니다 — 독자 · 하지 말 것 · 검수 세 칸만 더해도 달라집니다", 4)
    return D.slide("examples", els, D.light_bg(n),
        "[클릭] 1 교안, 2 보고서, 3 앱 화면, 4 결론 띠.\n[말할 내용] 세 예문 모두 3장의 여덟 칸(독자 · 보는 곳 · 구조 · 숫자 기준 · 지킬 것 · 하지 말 것 · 참고 기준 · 검수)을 한 문단으로 이은 것이다. 숫자(80명 · 120 등)는 예시.\n"
        "[판단] 예문은 Claude 가 사용자의 지침(양식 우선 · 없는 숫자 금지 · 기기별 확인 · 앱 화면 꾸밈 기준)에 맞춰 쓴 것이다.\n" + SRCNOTE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것 — 요청문에 미리 적어 두는 금지 목록", dark=True) + [D.H1(p, "빼 달라는 말이 넣어 달라는 말보다 결과를 더 바꿉니다", color=WHITE)]
    L_ = [("꾸밈", "보라 · 파랑 그라데이션<br>빛 번짐 · 유리 흐림<br>이모지 · 반짝이 장식"),
          ("글자", "굵기 네 가지 이상<br>24보다 작은 설명<br>뜻 없는 영어 꼬리표"),
          ("색", "카드마다 다른 색<br>강조색 두 가지 이상<br>색으로만 나눈 상태"),
          ("움직임", "모든 요소에 탄력<br>문장 전체 글자 효과<br>1초 넘는 등장")]
    for k, (t, d) in enumerate(L_):
        x = 110 + k * 430
        els += [S(p, x, 250, 410, 310, "#13294C", radius=14, stroke="#35507F", sw=2, step=k + 1, anim="rise", dur=0.5),
                T(p, x + 30, 276, 350, 56, t, fs=38, color="#FFB37A", weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 30, 350, 360, 200, d, fs=30, color=WHITE, weight=600, lh=1.7, step=k + 1, anim="fade", delay=0.15)]
    els.append(T(p, 110, 590, 1700, 280, "그라데이션 · 빛 번짐 · 유리 효과 · 이모지는 쓰지 마. 색은 무채색에 강조색 하나, 글자 굵기는 두 가지, "
                 "글자는 24 이상. 탄력 있는 움직임은 한 장에 한 곳만, 등장은 0.6초 안에 끝나게.", fs=34, color=WHITE, weight=600, font="mono", fill="#13294C", radius=10, pad=26, lh=1.6, valign="middle", step=5, anim="fade"))
    els += D.band(p, "금지 목록은 한 번 써 두고 요청마다 끝에 붙입니다", 6)
    return D.slide("donts", els, D.dark_bg(),
        "[클릭] 1~4 갈래, 5 붙여 쓰는 금지 문단, 6 결론 띠.\n[판단] 이 목록은 이 저장소의 앱 화면 꾸밈 기준(「AI 티」 없애기 — 2026-12-17 사용자 지시)과 슬라이드 품질 기준(글자 24 이상)을 요청문에 붙이는 말로 옮긴 것이다. 숫자(굵기 두 가지 · 0.6초)는 우리 기준.\n" + SRCNOTE)


@D.add
def apply(n, N):
    p = "ap"; els = D.chrome(n, N, "TAESTEP 에 넣는 법 — 말과 설정 잇기") + [D.H1(p, "이 사전의 말은 TAESTEP 설정 한 줄로 바로 옮겨집니다")]
    rows = [("차례로 등장", "요소마다 delay 0.1씩", "글자 하나씩", "anim: chars"),
            ("넘쳤다 돌아오기", "anim: pop + ease: back", "작은 추세선", "작은 막대 도형으로 직접"),
            ("가렸다 열기", "anim: mask 또는 wipe", "살아 있는 대기", "idle: glow · ripple"),
            ("들어오는 방향", "anim: left · right", "움직임 순서", "요소의 step · delay"),
            ("주인공 숫자", "data-count 로 세어 올리기", "글자 덮개", "bg 의 tone · dim"),
            ("색 역할", "색 이름표(accent · muted …)", "직접 라벨 · 강조 하나", "chart 의 values · hi")][:5]
    for k, (a, b, c, d) in enumerate(rows):
        y = 240 + k * 124; st = k // 2 + 1
        for j, (t, v) in enumerate(((a, b), (c, d))):
            x = 110 + j * 860
            els += [D.card(p, x, y, 840, 110, step=st, anim="rise", dur=0.5, delay=j * 0.1 + (k % 2) * 0.1, radius=12),
                    T(p, x + 28, y, 320, 110, t, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=0.1 + j * 0.1),
                    T(p, x + 350, y + 22, 466, 66, v, fs=24, color=INK, weight=600, font="mono", fill=PALE, radius=8, pad=10, valign="middle", lh=1.2, step=st, anim="fade", delay=0.15 + j * 0.1)]
    els += D.band(p, "말로 시켜도, 설정 이름으로 시켜도 같습니다 — 편한 쪽으로", 4, y=880)
    return D.slide("apply", els, D.light_bg(n),
        "[클릭] 1~3 두 줄씩, 4 결론 띠.\n[말할 내용] 왼쪽 굵은 글 = 이 사전의 말, 회색 칸 = TAESTEP 교안 파일의 설정 이름. 효과 코드(A1 · E3 …)로 시켜도 된다 — 표는 docs/TAESTEP-모션-레퍼런스.md, 견본은 「슬라이드 모션 · 효과 레퍼런스」 교안.\n"
        "[엔진에 없는 것] 낱말 단위 줄바꿈 · 제목 줄 균형 · 고정폭 숫자를 요소마다 켜고 끄는 설정은 지금 없다(제목은 <br> 로 끊을 자리를 직접 정한다) — 필요하면 사용자가 고른 뒤 넣는다.\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "직접 읽은 것 · 검색 요약 · 우리 판단을 나눠 적습니다")]
    cols = [("직접 읽음", NAVY, "디자인스킨 허브 「디자인 용어집」<br>design.duonhub.kr/glossary.html<br>— 조립 공식 5칸 · 말 바꾸기 10<br>· 용어 63 (2026. 12. 25. 원문 · 자료 파일)<br><br>레퍼런스 009 · 010(겹침 대조)<br>이 저장소의 작업 규칙"),
            ("검색 요약", SKY, "W3C WCAG 2.2 — 누르는 크기<br>2.5.8(24 × 24) · 2.5.5(44 × 44)<br><br>닐슨 노먼 그룹 — F 모양 훑어 읽기<br><br>크롬 개발자 문서 — text-wrap: balance<br><br>애플 44pt · 머티리얼 48dp(2차 자료)"),
            ("우리 판단 · 원문 미확인", ORG, "용어 48개의 풀이와 요청 문장<br>요청서 여덟 칸 · 느낌 말 바꾸기 12개<br><br>숫자 기준 — 2.5배 · 120 · 간격 8 · 24<br>· 56 · 0.1초 · 0.3초 · 0.2초<br><br>8의 배수, 삼분할, 터프티의 용어<br>(널리 알려진 내용 · 원문 미확인)")]
    for k, (t, c, d) in enumerate(cols):
        x = 110 + k * 580
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.5),
                D.tag(p, x + 30, 264, 320, t, fill=c, step=k + 1, anim="fade", delay=0.1),
                T(p, x + 30, 330, 490, 510, d, fs=27, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "숫자 기준은 출발점입니다 — 실제 화면에 띄워 보고 고칩니다", 4, y=884)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 직접 읽음, 2 검색 요약, 3 우리 판단, 4 결론 띠.\n[출처 주소] 바탕 자료: https://design.duonhub.kr/glossary.html (자료 파일 data/glossary-data.js) · W3C: w3.org/WAI/WCAG22/Understanding/target-size-minimum · NN/g: nngroup.com/articles/f-shaped-pattern-reading-web-content · 크롬: developer.chrome.com/docs/css-ui/css-text-wrap-balance\n"
        "[확인하지 못한 것] W3C · NN/g · 크롬 문서는 검색 결과 요약으로만 확인했고 원문 전체는 읽지 않았다. 8의 배수 간격, 삼분할, 터프티의 용어는 이번에 출처를 따로 확인하지 않았다.\n"
        "[겹침 점검] 이 교안의 용어 48개 · 말 바꾸기 12개는 바탕 용어집(63 · 10)과 레퍼런스 009(48 · 14) · 010 과 겹치지 않게 골랐다(누르는 크기는 009 가 확인 못 한 숫자를 보탬).")


if __name__ == "__main__":
    D.save()
