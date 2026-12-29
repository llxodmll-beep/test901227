#!/usr/bin/env python3
# 「119 소방 AI 스튜디오」 레퍼런스 묶음(050~) 공통 도구 — 2026-12-29 사용자 요청
# 「119-ai-studio.kr 에 있는 것을 제복이든 영상이든 3D 든 분야별 레퍼런스 교안으로, 놓치지 말고」.
# lib.py 위에 이 묶음이 함께 쓰는 장 틀(표지 · 카드 · 줄 · 표 · 요청문 · 견줌 · 색 칩 · 출처)을 더한다.
# 사이트의 그림은 옮기지 않는다(화면마다 이용 조건이 달라 주소로 가리킨다). 견본은 도형과 글로 직접 그린다.
from lib import *
import math

GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; RED = "#C0392B"; SOFT = "#C9D3E3"; AMB = "#FFB37A"; GRN = "#1E8E5A"
DAY = "2026. 12. 29."
SITE = "https://119-ai-studio.kr/"
BASE = ("[바탕] 119 소방 AI 스튜디오(119-ai-studio.kr) — 만든 곳은 인천소방본부 119종합상황실 정보기획팀(소방청이 아님). "
        "소프트웨어와 문서는 MIT License, 외부 자료 · 상표 · 공모전 수상작 · 소방청 캐릭터는 각 권리자의 조건. 읽은 날 2026. 12. 29. "
        "사이트는 계속 바뀌므로 중요한 일에는 원문을 다시 연다. 우리 규칙(CLAUDE.md · 「소방 그림」 레퍼런스)이 먼저다.")


def f(st, dl=0): return dict(step=st, anim="fade", delay=dl) if st else dict(anim="fade", delay=dl)
def r(st, dl=0): return dict(step=st, anim="rise", dur=0.5, delay=dl) if st else dict(anim="rise", dur=0.5, delay=dl)


def seq(els):
    """휴대폰 세로 「읽기 보기」의 글 차례 = 적은 차례"""
    k = 0
    for e in els:
        if e.get("y", 0) >= 190 and e.get("type") in ("text", "shape", "table") and e.get("html", "x") != "":
            k += 1; e["rk"] = k
    return els


class Fas(Deck):
    """D = Fas('050', 파일 이름, 설명, 목록 제목, kind='소방 그림', pages='fire-uniforms.html')"""
    def __init__(self, no, title, subtitle, name, kind, pages):
        super().__init__(no, title, subtitle, name, name=name)
        self.kind = kind; self.pages = pages
        self.SRC = BASE + "\n[읽은 쪽] " + pages

    # ---- 공통 조각 ----
    def _note(self, clicks, body):
        return "[클릭] %s\n%s\n%s" % (clicks, body, self.SRC)

    def _ask(self, p, ask, step):
        """맨 아래 결론 띠 위 한 줄 — Claude 에게 시킬 말"""
        if not ask: return []
        return [self.T(p, 110, 826, 190, 60, "시킬 말", fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, **f(step)),
                self.T(p, 312, 826, 1498, 60, "“" + ask + "”", fs=26, color=INK, weight=600, valign="middle", fill=PALE, radius=10, pad=20, lh=1.2, **f(step, .1))]

    def _fin(self, sid, n, p, els, band, ask, last, notes, clicks):
        els += self._ask(p, ask, last)
        els += self.band(p, band, last)
        return self.slide(sid, seq(els), self.light_bg(n), self._note(clicks + ", %d 결론 띠." % last, notes))

    def _bottom(self, ask): return 806 if ask else 868

    # ---- 표지 ----
    def cover(self, big, sub, items, day=DAY):
        D = self
        @D.add
        def _cover(n, N):
            p = "cv"; T, S = D.T, D.S
            els = [T(p, 110, 150, 900, 44, "레퍼런스 · %s · %s · %s" % (D.kind, D.no, day), fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
                   T(p, 110, 220, 940, 400, big, fs=88, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
                   T(p, 110, 650, 900, 170, sub, fs=34, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
                   S(p, 1090, 150, 720, 780, "#12294C", radius=18, stroke="#2A4572", sw=2, anim="fade", delay=0.3),
                   T(p, 1130, 180, 640, 50, "이 편에 든 것", fs=28, color=AMB, weight=800, lh=1.2, anim="fade", delay=0.4)]
            hh = min(96, 660 // max(1, len(items)))
            for k, t in enumerate(items):
                els += [T(p, 1130, 250 + k * hh, 60, hh, "%02d" % (k + 1), fs=26, color=AMB, weight=800, valign="middle", lh=1.0, tnum=True, anim="fade", delay=0.5 + k * .05),
                        T(p, 1200, 250 + k * hh, 580, hh, t, fs=28, color=WHITE, weight=600, valign="middle", lh=1.25, anim="fade", delay=0.5 + k * .05)]
            els.append(T(p, 110, 930, 940, 80, "바탕 자료: 119 소방 AI 스튜디오 · 인천소방본부 119종합상황실 정보기획팀<br>인천소방학교 지휘역량강화센터 · 업무 참고", fs=24, color=SOFT, weight=600, lh=1.5, anim="fade", delay=0.8))
            return D.slide("cover", els, {"fill": "#0B1B33"}, "[표지] " + D.subtitle + "\n" + D.SRC, tr="fade")

    # ---- 카드 격자 ----
    def cards(self, sid, kicker, h1, items, band, notes, cols=3, ask=None, fs=28, tfs=34, by="card"):
        """items: (제목, 본문[, hot]) — 카드마다 클릭(by='card') 또는 줄마다(by='row') 또는 한 번에(by='all')"""
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            rows = math.ceil(len(items) / cols); gap = 24; top = 246; bot = D._bottom(ask)
            w = (1700 - gap * (cols - 1)) / cols; h = (bot - top - gap * (rows - 1)) / rows
            last = 0; bf = fs + 6 if rows == 1 else fs; tf = tfs + 6 if rows == 1 else tfs
            for k, it in enumerate(items):
                t, b = it[0], it[1]; hot = len(it) > 2 and it[2]
                cx = 110 + (k % cols) * (w + gap); cy = top + (k // cols) * (h + gap)
                st = k + 1 if by == "card" else (k // cols + 1 if by == "row" else 1); last = max(last, st)
                th = 56 if h < 220 else 64
                els += [D.card(p, round(cx), round(cy), round(w), round(h), **(dict(stroke=ORG, sw=3) if hot else {}), **r(st)),
                        T(p, round(cx + 28), round(cy + 18), round(w - 56), th, t, fs=tf, color=ORG if hot else NAVY, weight=800, valign="middle", lh=1.15, **f(st, .1)),
                        T(p, round(cx + 28), round(cy + 18 + th + (30 if rows == 1 else 6)), round(w - 56), round(h - th - (64 if rows == 1 else 40)), b, fs=bf, color=INK, weight=500, lh=1.45, **f(st, .15))]
            return D._fin(sid, n, p, els, band, ask, last + 1, notes, "1~%d 카드" % last)

    # ---- 이름표 + 설명 줄 ----
    def rows(self, sid, kicker, h1, rows, band, notes, ask=None, lw=300, fs=30, lead=None, lfs=32):
        """rows: (이름표, 설명[, hot])"""
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = D._bottom(ask)
            if lead:
                els.append(T(p, 110, top, 1700, 64, lead, fs=28, color=MUT, weight=600, valign="middle", lh=1.3)); top += 76
            gap = 14; h = (bot - top - gap * (len(rows) - 1)) / len(rows)
            for k, it in enumerate(rows):
                a, b = it[0], it[1]; hot = len(it) > 2 and it[2]; y = round(top + k * (h + gap))
                els += [S(p, 110, y, lw, round(h), ORG if hot else NAVY, a, fs=lfs, radius=12, weight=800, **r(k + 1)),
                        T(p, 110 + lw + 18, y, 1700 - lw - 18, round(h), b, fs=fs, color=INK, weight=700 if hot else 600, valign="middle", fill=TINT if hot else WHITE, stroke=ORG if hot else LINE, sw=2, radius=12, pad=24, lh=1.3, **f(k + 1, .12))]
            return D._fin(sid, n, p, els, band, ask, len(rows) + 1, notes, "1~%d 줄" % len(rows))

    # ---- 표 ----
    def table(self, sid, kicker, h1, rows, band, notes, ask=None, fs=28, lead=None, foot=None):
        D = self
        @D.add
        def _s(n, N):
            p = sid; T = D.T
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = D._bottom(ask)
            if lead:
                els.append(T(p, 110, top, 1700, 60, lead, fs=28, color=MUT, weight=600, valign="middle", lh=1.3)); top += 70
            if foot: bot -= 66
            els.append(dict(id=D.nid(p), type="table", x=110, y=top, w=1700, h=bot - top, rows=rows, head=True, stripe=True, fs=fs, **r(1)))
            if foot: els.append(T(p, 110, bot + 8, 1700, 56, foot, fs=26, color=ORG, weight=700, valign="middle", lh=1.3, **f(2)))
            last = 3 if foot else 2
            return D._fin(sid, n, p, els, band, ask, last, notes, "1 표" + (", 2 덧붙임" if foot else ""))

    # ---- 요청문(그대로 복사) + 옆 설명 ----
    def prompt(self, sid, kicker, h1, code, side, band, notes, ask=None, fs=24, cw=1040, tag="복사해 쓰는 요청문"):
        """side: (제목, 설명) 2~3개"""
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = D._bottom(ask)
            els += [D.tag(p, 110, top, 300, tag), D.code(p, 110, top + 52, cw, bot - top - 52, code, fs=fs)]
            x = 110 + cw + 30; w = 1810 - x; gap = 18; h = (bot - top - gap * (len(side) - 1)) / len(side)
            for k, (a, b) in enumerate(side):
                y = round(top + k * (h + gap))
                els += [D.card(p, x, y, w, round(h), **r(k + 1)), T(p, x + 26, y + 14, w - 52, 52, a, fs=30, color=ORG if k == len(side) - 1 else NAVY, weight=800, valign="middle", lh=1.15, **f(k + 1, .1)),
                        T(p, x + 26, y + 70, w - 52, round(h - 84), b, fs=26, color=INK, weight=500, lh=1.42, **f(k + 1, .15))]
            return D._fin(sid, n, p, els, band, ask, len(side) + 1, notes, "1~%d 옆 설명" % len(side))

    # ---- 두 칸 견줌 ----
    def two(self, sid, kicker, h1, L, R, band, notes, ask=None, fs=29):
        """L, R: (머리, [줄 …], 색)"""
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = D._bottom(ask)
            for k, (head, lines, c) in enumerate((L, R)):
                x = 110 + k * 862; st = k + 1
                els += [D.card(p, x, top, 838, bot - top, **(dict(stroke=c, sw=3) if k else {}), **r(st)), S(p, x, top, 838, 76, c, head, fs=32, radius=18, weight=800, **f(st, .1))]
                lh = (bot - top - 96) / max(1, len(lines))
                for j, t in enumerate(lines):
                    els.append(T(p, x + 30, round(top + 86 + j * lh), 778, round(lh), "· " + t, fs=fs, color=INK, weight=600, valign="middle", lh=1.3, **f(st, .15 + j * .05)))
            return D._fin(sid, n, p, els, band, ask, 3, notes, "1 왼쪽, 2 오른쪽")

    # ---- 색 칩 격자(종류가 많은 목록) ----
    def chips(self, sid, kicker, h1, items, band, notes, cols=4, ask=None, fs=26, tfs=28, lead=None, by="row"):
        """items: (이름, 덧말, 색 또는 None)"""
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = D._bottom(ask)
            if lead:
                els.append(T(p, 110, top, 1700, 60, lead, fs=28, color=MUT, weight=600, valign="middle", lh=1.3)); top += 70
            rows = math.ceil(len(items) / cols); gap = 16
            w = (1700 - gap * (cols - 1)) / cols; h = (bot - top - gap * (rows - 1)) / rows; last = 0
            big = h > 200 and w > 380; bf = fs + 4 if big else fs; tf = tfs + 4 if big else tfs
            for k, (a, b, c) in enumerate(items):
                cx = round(110 + (k % cols) * (w + gap)); cy = round(top + (k // cols) * (h + gap))
                st = (k // cols + 1) if by == "row" else 1; last = max(last, st)
                sw = 20 if c else 0
                els.append(D.card(p, cx, cy, round(w), round(h), radius=12, **r(st, (k % cols) * .04)))
                if c: els.append(S(p, cx, cy, sw, round(h), c, shape="rect", radius=0, stroke="#8894A8", sw=1, **f(st, .05)))
                if b:
                    els += [T(p, cx + sw + 18, cy + 8, round(w) - sw - 30, round(h * .42), a, fs=tf, color=NAVY, weight=800, valign="middle", lh=1.15, **f(st, .08)),
                            T(p, cx + sw + 18, cy + round(h * .44), round(w) - sw - 30, round(h * .52), b, fs=bf, color=MUT, weight=600, lh=1.3, **f(st, .1))]
                else:
                    els.append(T(p, cx + sw + 18, cy, round(w) - sw - 30, round(h), a, fs=tfs, color=NAVY, weight=800, valign="middle", lh=1.2, **f(st, .08)))
            return D._fin(sid, n, p, els, band, ask, last + 1, notes, "1~%d 줄" % last)

    # ---- 언제 쓰나 · 시킬 말 ----
    def asks(self, sid, h1, pairs, band, notes, kicker="언제 쓰나 · Claude 에게 시킬 말"):
        D = self
        @D.add
        def _s(n, N):
            p = sid; T, S = D.T, D.S
            els = D.chrome(n, N, kicker) + [D.H1(p, h1)]
            top = 246; bot = 868; gap = 14; h = (bot - top - gap * (len(pairs) - 1)) / len(pairs)
            for k, (a, b) in enumerate(pairs):
                y = round(top + k * (h + gap))
                els += [T(p, 110, y, 520, round(h), a, fs=28, color=NAVY, weight=800, valign="middle", fill=WHITE, stroke=LINE, sw=2, radius=12, pad=22, lh=1.3, **r(k + 1)),
                        T(p, 648, y, 1162, round(h), "“" + b + "”", fs=26, color=INK, weight=600, valign="middle", fill=PALE, radius=12, pad=24, lh=1.35, **f(k + 1, .12))]
            return D._fin(sid, n, p, els, band, None, len(pairs) + 1, notes, "1~%d 줄(왼쪽 = 이런 때, 오른쪽 = 시킬 말)" % len(pairs))

    # ---- 출처 · 확인 범위 ----
    def source(self, facts, ours, gaps, band="사이트 자료는 보태는 자료이고, 판단과 책임은 우리 기준과 원문에 둡니다"):
        D = self
        @D.add
        def _s(n, N):
            p = "src"; T, S = D.T, D.S
            els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 것, 우리가 정리한 것, 확인하지 못한 것을 나눠 둡니다")]
            cols = [("사이트에 적힌 것(사실)", facts, NAVY), ("우리 정리 · 판단", ours, MUT), ("확인하지 못한 것", gaps, ORG)]
            for k, (h, ls, c) in enumerate(cols):
                x = 110 + k * 575
                els += [D.card(p, x, 246, 550, 622, **(dict(stroke=ORG, sw=3) if k == 2 else {}), **r(k + 1)), S(p, x, 246, 550, 70, c, h, fs=28, radius=18, weight=800, **f(k + 1, .1)),
                        T(p, x + 24, 330, 502, 524, "<br>".join("· " + t for t in ls), fs=24, color=INK, weight=500, lh=1.5, **f(k + 1, .15))]
            els += D.band(p, band, 4)
            return D.slide("source", seq(els), D.light_bg(n), "[클릭] 1 사실, 2 우리 판단, 3 확인하지 못한 것, 4 결론 띠.\n" + D.SRC)
