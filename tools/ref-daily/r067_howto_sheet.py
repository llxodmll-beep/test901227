#!/usr/bin/env python3
# 레퍼런스 067 · 따라 하는 사용법 한 장 — 2026-12-30 (UI · UX 레퍼런스 교안 22회차 · 갈래 U9 처음 쓰는 사람 2편: 종이 · 화면으로 주는 사용법)
# 초록만: Frantz(1994), van Hooijdonk · Krahmer(2008), Fisk 외(1986), Carroll 외(1987), Lazonder · van der Meij(1994), Jones 외(2020), Blackler 외(2014), Novick · Ward(2006).
# 검색 요약: Microsoft 문서 작성 안내(단계별 설명 쓰기), WordPress 문서 안내(절차). 원문은 열리지 않았다.
# 겹침 대조: 036(화면 안 도움말 — 12장 줄글을 순서로), 046(점검표 — 아는 사람이 확인), 029(그림 가까이 글). 여기는 처음 하는 사람이 보고 따라 하는 종이 한 장.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("067", "레퍼런스 067 · 따라 하는 사용법 한 장 — 한 줄에 한 동작, 주의는 그 단계 안에",
         "할 일 하나 · 준비물과 끝난 모습 · 한 줄 한 동작 · 어디서 먼저 · 주의 넣을 자리 · 그림 고르기 · 막히면 할 일 · 시켜 보고 고치기 · 큰 화면에 띄우기 견본", "레퍼런스 067 · 따라 하는 사용법 한 장",
         name="화면 만들기 — 따라 하는 사용법 한 장 만들기 (067)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"
SRC = "[출처] 연구는 모두 초록만: Frantz(1994) · van Hooijdonk와 Krahmer(2008) · Fisk 외(1986) · Carroll 외(1987) · Lazonder와 van der Meij(1994) · Jones 외(2020) · Blackler 외(2014) · Novick과 Ward(2006). 검색 요약: Microsoft · WordPress 문서 작성 안내."
SCOPE = "[확인 범위] 연구는 방수제 · 스트레칭 · 컴퓨터 · 주사약 안내에서 잰 것이다. 드론이나 소방 장비 사용법에서 잰 것이 아니다. 견본의 장비 · 단자 · 단추 이름은 모두 가상이다."
_PN = [0]


def panel(p, when, avoid, say):
    # 휴대폰 세로 「읽기 보기」가 되풀이되는 꼬리표를 빼지 않게 폭 없는 글자를 장마다 다르게 붙인다
    _PN[0] += 1; z = "\u200b" * _PN[0]; x = 1000
    els = [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나" + z, fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때" + z, fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말" + z, fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]
    for k, e in enumerate(els): e["rk"] = 30 + k  # 휴대폰 읽기 보기: 견본 다음에
    return els


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]

def last(els):
    """휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk = 읽는 차례)"""
    for e in els: e["rk"] = 99
    return els


def tx(p, x, y, w, h, t, fs=26, c=INK, wt=700, **kw):
    o = dict(rd=0, anim="fade", valign="middle", lh=1.4); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, **o)


def rt(p, x, y, w, h, t, rk, f=None, c=INK, fs=30, wt=800, al="left", **kw):
    """견본 안의 글 — 휴대폰 읽기 보기에도 나온다(rk = 차례)"""
    o = dict(anim="fade", valign="middle", lh=1.3); o.update(kw)
    if f: o.update(fill=f, radius=10, pad=16 if al == "left" else 4)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, align=al, rk=rk, **o)


def table(p, x, y, cw, rh, rows, hl=None, fs=28, **kw):
    """견본 표 — 첫 줄 · 첫 열은 머리. hl = 돋보일 열 번호. 칸이 (글, 바탕, 글자색)이면 그 색으로"""
    o = dict(rd=0, anim="fade"); o.update(kw); els = []; yy = y
    for r, row in enumerate(rows):
        h = rh[r] if isinstance(rh, list) else rh; xx = x
        for c, v in enumerate(row):
            t, f, k = v if isinstance(v, tuple) else (v, None, None)
            if f is None: f, k0 = (NAVY, WHITE) if r == 0 and c else (PALE, NAVY) if c == 0 else (SOFT, NAVY) if c == hl else (WHITE, INK); k = k or k0
            els.append(T(p, xx, yy, cw[c] - 6, h - 6, t, fs=fs, color=k, weight=900 if r == 0 or c == 0 else 700, align="center", valign="middle", fill=f, radius=6, pad=4, lh=1.2, **o)); xx += cw[c]
        yy += h
    return els


def msg(p, x, y, w, h, t, ok=None, fs=30, **kw):
    """주고받은 글 한 덩이 — 나쁜 예 붉은 테, 바른 예 초록 테"""
    c = GRY2 if ok is None else (GRN if ok else RED); f = WHITE if ok is None else (MINT if ok else PINK); o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, f, radius=16, stroke=c, sw=3, rd=0, **{k: v for k, v in o.items() if k != "rk"}), T(p, x + 22, y + 8, w - 44, h - 16, t, fs=fs, color=INK, weight=600, valign="middle", lh=1.45, **o)]


def hd(p, y, t, c, **kw):
    o = dict(anim="fade"); o.update(kw)
    return T(p, 136, y, 808, 48, t, fs=30, color=c, weight=900, valign="middle", lh=1.0, **o)


def bar(p, y, name, val, w, c, h=84, **kw):
    """막대 한 줄 — 이름 · 막대 · 값. 막대 길이는 0에서 시작하는 실제 비율"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, 250, h, name, fs=28, color=NAVY, weight=800, valign="middle", lh=1.25, **o), S(p, 396, y + 12, w, h - 24, c, shape="rect", radius=4, rd=0, **dict(o, anim="wipe", dur=0.6)),
            T(p, 396 + w + 16, y, 170, h, val, fs=36, color=c if c == ORG else MUT, weight=900, valign="middle", lh=1.0, **o)]


def mon(p, x, y, w, on, **kw):
    """모니터 — on 이면 드론 영상(산 능선)이 떠 있다"""
    o = dict(rd=0, anim="fade"); o.update(kw); h = round(w * 0.6)
    e = [S(p, x, y, w, h, "#22314A", radius=12, **o), S(p, x + 12, y + 12, w - 24, h - 24, "#BFD3EA" if on else "#0E1830", radius=4, **o),
         S(p, x + w // 2 - 16, y + h, 32, 22, "#22314A", shape="rect", radius=0, **o), S(p, x + w // 2 - 60, y + h + 22, 120, 10, "#22314A", radius=4, **o)]
    if on: e += scene(p, x + 12, y + 12, w - 24, h - 24, **o)
    return e


def scene(p, x, y, w, h, **o):
    return [S(p, x, y + round(h * .58), w, h - round(h * .58), "#6E9A76", shape="rect", radius=0, **o), S(p, x + round(w * .14), y + round(h * .36), round(w * .24), round(h * .36), "#F4F1EA", shape="rect", radius=0, **o),
            S(p, x + round(w * .14), y + round(h * .28), round(w * .24), round(h * .09), "#B5563F", shape="rect", radius=0, **o), S(p, x + round(w * .56), y + round(h * .48), round(w * .3), round(h * .3), "#3F6E50", shape="ellipse", radius=0, **o)]


def rc(p, x, y, w, on=True, **kw):
    """화면 달린 조종기"""
    o = dict(rd=0, anim="fade"); o.update(kw); h = round(w * 0.52)
    e = [S(p, x, y, w, h, "#4A5568", radius=22, **o), S(p, x + round(w * .2), y + 14, round(w * .6), h - 28, "#BFD3EA" if on else "#0E1830", radius=4, **o)]
    if on: e += scene(p, x + round(w * .2), y + 14, round(w * .6), h - 28, **o)
    for a in (.1, .9): e.append(S(p, round(x + w * a - w * .055), y + round(h * .3), round(w * .11), round(w * .11), "#1C2636", shape="ellipse", radius=0, **o))
    return e


def steps(p, y, rows, h=70, gap=8, fs=30, c=NAVY, rk=1, **kw):
    """번호 붙은 단계 — 번호 칸 + 글"""
    o = dict(anim="fade"); o.update(kw); e = []
    for k, t in enumerate(rows):
        yy = y + k * (h + gap); d = round(k * 0.07, 2)
        e += [T(p, 136, yy, 66, h, str(k + 1), fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, rd=0, delay=d, **o), T(p, 212, yy, 732, h, t, fs=fs, color=INK, weight=700, valign="middle", fill=PALE, radius=12, pad=16, lh=1.3, rk=rk + k, delay=d, **o)]
    return e


@D.add
def cover(n, N):
    p = "cv"; els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 067 · 2026. 12. 30.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 900, 270, "따라 하는<br>사용법 한 장", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "한 줄에 한 동작만 적고,<br>주의는 그 단계 안에 넣습니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    els += [S(p, 1070, 170, 700, 740, WHITE, radius=14, rd=0, anim="rise", dur=0.6), T(p, 1106, 196, 630, 64, "영상을 큰 화면에 띄우는 법", fs=40, color=NAVY, weight=900, valign="middle", lh=1.0, rd=0, anim="fade"), S(p, 1106, 268, 628, 5, ORG, shape="rect", radius=0, rd=0, anim="wipe")]
    for k, t in enumerate(["모니터를 켭니다", "검은 선을 모니터에 꽂습니다", "반대쪽을 조종기에 꽂습니다", "리모컨에서 HDMI 1을 고릅니다"]):
        els += [T(p, 1106, 296 + k * 80, 62, 62, str(k + 1), fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=31, pad=0, lh=1.0, rd=0, anim="pop", dur=0.35, delay=round(0.2 + k * 0.12, 2)), T(p, 1186, 296 + k * 80, 548, 62, t, fs=33, color=INK, weight=700, valign="middle", lh=1.0, rd=0, anim="fade", delay=round(0.25 + k * 0.12, 2))]
    els += mon(p, 1290, 636, 300, True, delay=0.8) + [T(p, 1106, 860, 628, 40, "견본(가상)", fs=24, color=MUT, weight=700, align="right", valign="middle", lh=1.0, rd=0, anim="fade")]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 같은 것을 자꾸 물어 온다면 사람이 아니라 사용법을 먼저 고친다.\n[함께 볼 것] 화면 안 도움말은 036, 아는 사람이 빠뜨리지 않게 보는 점검표는 046. 이 편은 처음 하는 사람이 보고 따라 하는 종이 한 장이다.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "좋은 사용법은 읽히는 글이 아니라 따라 하는 글입니다")]
    G = [("쓰기 전", NAVY, ["할 일 하나만 정하기", "준비물 먼저 적기", "끝난 모습 보여 주기"]), ("쓸 때", ORG, ["한 줄에 한 동작", "어디서, 무엇을 차례로", "주의는 그 단계 안에"]), ("쓴 뒤", GRN, ["그림이 필요한 곳 고르기", "막히면 할 일 적기", "처음 보는 사람에게 시켜 보기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "옆에서 말해 주지 않아도 끝까지 가면 잘 쓴 사용법입니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘주의는 그 단계 안에’다.\n[클릭] 1 쓰기 전, 2 쓸 때, 3 쓴 뒤, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것, 제목, 결론 띠.\n" + SRC)


@D.add
def noread(n, N):
    p = "nr"; els = D.chrome(n, N, "왜 한 장인가") + [D.H1(p, "설명서는 많은 사람이 읽지 않습니다")]
    A = [("170명 · 7년", "생활용품 설문", "대다수가 설명서를 읽지 않았다", "젊은 사람과 많이 배운 사람이 덜 읽었다", NAVY), ("25명", "컴퓨터 쓰는 사람 면담", "옆 사람에게 묻거나 혼자 눌러 본다", "무슨 말로 찾아야 할지 모르고, 찾아도 설명이 모자랐다", ORG)]
    for k, (a, b, c, d, f) in enumerate(A):
        x = 110 + k * 860; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 840, 380, anim="rise", dur=0.45, **o), S(p, x, 244, 12, 380, f, shape="rect", radius=0, rd=0, anim="fade", **o), T(p, x + 44, 264, 470, 90, a, fs=60, color=f, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 5 + 1, **o), T(p, x + 500, 274, 316, 76, b, fs=28, color=MUT, weight=700, align="right", valign="middle", lh=1.0, anim="fade", rk=k * 5 + 2, **o),
                T(p, x + 44, 376, 772, 90, c, fs=40, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", rk=k * 5 + 3, **o), T(p, x + 44, 482, 772, 110, d, fs=31, color=INK, weight=600, valign="middle", lh=1.4, anim="fade", rk=k * 5 + 4, **o)]
    for k, (a, b) in enumerate([("찾는 말", "제목을 사람이 묻는 말로"), ("두께", "할 일 하나에 한 장"), ("자리", "그 일을 하는 곳에 붙여")]):
        x = 110 + k * 573; o = dict(step=3, delay=round(k * 0.08, 2))
        els += [T(p, x, 650, 553, 70, a, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=14, pad=0, lh=1.0, anim="fade", rk=20 + k * 2, **o), T(p, x, 730, 553, 130, b, fs=36, color=NAVY, weight=800, align="center", valign="middle", fill=MINT, radius=14, pad=14, lh=1.25, anim="fade", rk=21 + k * 2, **o)]
    els += last(D.band(p, "읽으라고 하지 말고, 필요한 때 그 자리에서 보이게 합니다", 4))
    return D.slide("noread", els, D.light_bg(n), "[말할 내용] 집에 있는 전자레인지 설명서를 끝까지 읽은 사람이 있는지 손을 들게 한다.\n[클릭] 1 설문, 2 면담, 3 그래서 할 것, 4 결론 띠.\n"
        "[사실 · 초록] Blackler 외(2014) — 170명에게 7년에 걸쳐 설문하고 15명을 여섯 달씩 따라가 보았다. 대다수가 설명서를 읽지 않았고, 젊은 사람은 중년 · 노년보다, 많이 배운 사람은 덜 배운 사람보다 덜 썼다. 초록에 비율은 없다.\n"
        "[사실 · 초록] Novick과 Ward(2006) — 25명 면담. 종이와 화면 도움말을 모두 피했다. 동료에게 묻거나 혼자 해 본다는 답이 화면 도움말을 본다는 답만큼 많았다. 찾을 말을 고르기 어렵고 설명 수준에 실망했다고 했다.\n"
        "[우리 판단] 초록 세 칸과 결론 띠. 소방 장비 교육에서도 그런지는 재지 않았다.\n" + SRC)


@D.add
def onejob(n, N):
    p = "oj"; els = D.chrome(n, N, "할 일 하나") + [D.H1(p, "제목은 기능 이름이 아니라 하려는 일로 답니다")] + mock(p, "견본(가상) — 교육장에 붙일 사용법의 제목")
    els += [hd(p, 306, "× 기계가 가진 것", RED, rk=1)] + msg(p, 136, 362, 808, 76, "조종기 외부 출력 기능 안내", False, 33, rk=2) + msg(p, 136, 450, 808, 76, "배터리 관리 요령", False, 33, rk=3)
    els += [hd(p, 562, "○ 사람이 하려는 일", GRN, step=1, rk=4)]
    for k, t in enumerate(["영상을 큰 화면에 띄우는 법", "비행 뒤 배터리를 충전하는 법", "찍은 사진을 노트북으로 옮기는 법"]): els += msg(p, 136, 618 + k * 80, 808, 70, t, True, 33, step=1, delay=round(k * 0.08, 2), rk=5 + k)
    els += panel(p, "같은 질문을 두 번 넘게 받았을 때. 물어본 말을 그대로 제목으로 씁니다", "기능을 모두 담으려 할 때. 한 장에 두 가지 일이 들어가면 두 장으로 나눕니다", "이 설명서에서 교육생이 실제로 하려는 일을 다섯 가지 뽑아 줘. ‘○○하는 법’으로 제목을 달고, 자주 할 것부터 차례로 놓아 줘")
    els += last(D.band(p, "제목만 보고 ‘내가 찾던 것’인지 알 수 있어야 합니다", 3))
    return D.slide("onejob", els, D.light_bg(n), "[말할 내용] 붉은 제목 둘을 보여 주고, 큰 화면에 띄우려는 사람이 이것을 펼칠지 묻는다.\n[클릭] 처음 기능 이름, 1 하려는 일과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Carroll 외(1987) — 짧게 줄이고, 화면과 책을 오가기 쉽게 하고, 잘못했을 때 알아채고 돌아오는 법을 넣은 설명서가 시중에 파는 것과 견줘 배우는 속도가 나았다(실험 두 번, 컴퓨터 프로그램).\n"
        "[우리 판단] 제목을 ‘○○하는 법’으로 바꾸는 것과 견본. 제목만 바꾼 효과를 잰 연구는 찾지 못했다. ‘두 번 넘게’는 우리가 정한 눈금이다.\n" + SRC)


@D.add
def ready(n, N):
    p = "rd"; els = D.chrome(n, N, "준비물과 끝난 모습") + [D.H1(p, "첫 줄 전에 준비물과 끝난 모습을 보여 줍니다")] + mock(p, "견본(가상) — 영상을 큰 화면에 띄우는 법")
    els += [T(p, 136, 310, 396, 52, "준비물", fs=32, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1), T(p, 548, 310, 396, 52, "다 되면 이렇게", fs=32, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=5)]
    for k, t in enumerate(["조종기 (충전된 것)", "검은 선 1개 — 보관함 2번", "모니터 리모컨"]): els.append(T(p, 136, 376 + k * 106, 396, 94, t, fs=31, color=INK, weight=700, valign="middle", fill=PALE, radius=12, pad=18, lh=1.3, anim="fade", delay=round(k * 0.08, 2), rk=2 + k))
    els += mon(p, 566, 380, 360, True, step=1) + rc(p, 666, 640, 160, True, step=1)
    els += [T(p, 136, 716, 396, 130, "걸리는 시간 3분<br>한 사람이 합니다", fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.45, anim="fade", rk=5), T(p, 548, 740, 396, 106, "조종기 화면이 모니터에<br>똑같이 나옵니다", fs=30, color=GRN, weight=800, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.4, step=1, anim="fade", rk=6)]
    els += panel(p, "가지러 다시 가야 하는 물건이 있거나, 다 됐는지 헷갈리는 일", "늘 손에 있는 것까지 적을 때. 준비물이 길면 정작 빠진 것을 못 봅니다", "이 사용법 맨 위에 준비물, 걸리는 시간, 몇 사람이 하는지 적어 줘. 준비물마다 어디에 있는지 묻고, 끝났을 때 보이는 모습을 한 문장으로 써 줘")
    els += last(D.band(p, "끝난 모습을 알면 틀렸을 때 스스로 알아챕니다", 3))
    return D.slide("ready", els, D.light_bg(n), "[말할 내용] 세 번째 줄에서 ‘검은 선을 꽂습니다’를 읽고 그제야 선을 찾으러 가는 모습을 떠올리게 한다.\n[클릭] 처음 준비물, 1 끝난 모습과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[확인 필요] 끝난 모습을 먼저 보여 주면 덜 틀리는지 잰 연구는 이번에 찾지 못했다.\n[우리 판단] 이 장 전체. 3분은 가상이다. 실제로는 재서 적는다.\n" + SRC)


@D.add
def oneact(n, N):
    p = "oa"; els = D.chrome(n, N, "한 줄에 한 동작") + [D.H1(p, "한 줄에는 손이 한 번 움직일 만큼만 적습니다")] + mock(p, "견본(가상) — 같은 일, 두 가지 글")
    els += [hd(p, 306, "× 한 문장에 네 동작", RED, rk=1)] + msg(p, 136, 362, 808, 136, "모니터를 켠 후 케이블로 조종기와 연결하고 리모컨으로 외부 입력을 선택하여 영상을 확인한다.", False, 31, rk=2)
    els += [hd(p, 520, "○ 한 줄에 하나씩", GRN, step=1, rk=3)] + steps(p, 576, ["모니터를 켭니다.", "검은 선을 모니터 HDMI 1에 꽂습니다.", "선의 반대쪽을 조종기 옆에 꽂습니다.", "리모컨에서 HDMI 1을 고릅니다."], h=62, gap=8, fs=31, c=GRN, rk=4, step=1)
    els += panel(p, "하다가 눈을 뗐다가 돌아와야 하는 일. 번호가 있으면 자리를 찾습니다", "차례가 상관없는 것에 번호를 붙일 때. 그때는 점을 찍어 늘어놓습니다", "이 설명을 번호 붙은 단계로 나눠 줘. 한 줄에 동작 하나만, ‘합니다’로 끝내 줘. 일곱 줄이 넘으면 어디서 두 장으로 나눌지 알려 줘")
    els += last(D.band(p, "‘~한 후’, ‘~하고’가 보이면 그 자리에서 줄을 나눕니다", 3))
    return D.slide("oneact", els, D.light_bg(n), "[말할 내용] 붉은 글을 읽어 준 뒤 동작이 몇 개였는지 세어 보게 한다(켜기 · 꽂기 · 고르기 · 보기).\n[클릭] 처음 붉은 글, 1 나눈 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] Microsoft 문서 작성 안내 — 여러 단계면 번호를 붙이고, 지시마다 한 단계로 쓴다. 같은 자리에서 하는 짧은 동작은 묶어도 된다. 일곱 단계를 넘기지 않는 것이 좋다고 소개되는데, 두 번 검색한 결과가 서로 달라 확실하지 않다. WordPress 안내도 한 단계에 한 동작을 권한다. 두 원문 모두 열지 못했다.\n"
        "[우리 판단] ‘일곱 줄’은 나눌 때를 알려 주는 눈금으로만 쓴다. 결론 띠.\n" + SRC)


@D.add
def where(n, N):
    p = "wh"; els = D.chrome(n, N, "어디서, 무엇을") + [D.H1(p, "눈이 갈 곳을 먼저, 손이 할 일을 나중에 적습니다")] + mock(p, "견본(가상) — 말의 차례만 바꾸기")
    P = [("× 할 일이 먼저", "[입력]을 누릅니다,<br>리모컨 맨 위에 있는.", "○ 자리가 먼저", "리모컨 맨 위에서<br><b>[입력]</b>을 누릅니다."), ("× 조건이 나중", "선을 다시 꽂습니다,<br>화면이 까맣다면.", "○ 조건이 먼저", "화면이 까맣다면<br><b>선을 다시 꽂습니다.</b>")]
    for k, (a, b, c, d) in enumerate(P):
        y = 310 + k * 270
        els += [T(p, 136, y, 396, 48, a, fs=30, color=RED, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 4 + 1)] + msg(p, 136, y + 56, 396, 170, b, False, 31, rk=k * 4 + 2)
        els += [T(p, 548, y, 396, 48, c, fs=30, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=k * 4 + 3)] + msg(p, 548, y + 56, 396, 170, d, True, 31, step=1, rk=k * 4 + 4)
    els += panel(p, "누를 곳이 여럿이거나, 어떤 때만 하는 단계가 섞여 있을 때", "‘적절히’, ‘필요 시’처럼 읽는 사람이 정하게 할 때. 무엇이 보이면 할지 적습니다", "단계마다 ‘어디서 → 무엇을’ 차례로 고쳐 줘. ‘~면’으로 시작하는 조건은 문장 맨 앞으로 옮기고, ‘필요 시’는 무엇이 보일 때인지로 바꿔 줘")
    els += last(D.band(p, "읽는 차례가 곧 하는 차례입니다", 3))
    return D.slide("where", els, D.light_bg(n), "[말할 내용] 왼쪽 아래 글을 소리 내어 읽으면, 조건을 듣기 전에 이미 선을 뽑은 사람이 나온다.\n[클릭] 처음 붉은 글 둘, 1 고친 글과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] WordPress 문서 안내 — 동작보다 자리를 먼저 적는다. Microsoft 안내 — 헷갈릴 수 있으면 어디서 하는지 알리는 말로 시작한다. 원문은 열지 못했다.\n"
        "[확인 필요] 글로 쓴 지시의 차례를 다룬 Dixon(1982 · 1987) 연구가 있으나 초록도 열리지 않아 결과를 싣지 않았다.\n[우리 판단] 견본과 결론 띠.\n" + SRC)


@D.add
def warn(n, N):
    p = "wn"; els = D.chrome(n, N, "주의 넣을 자리") + [D.H1(p, "주의를 따로 모으지 말고 그 단계 안에 넣습니다")] + mock(p, "방수제 80명 실험 — 쓰던 라벨과 고친 라벨")
    u = 5.0
    for j, (t, a, b) in enumerate([("주의를 읽은 사람", 4, 78), ("그대로 지킨 사람", 10, 65)]):
        y = 304 + j * 188
        els += [T(p, 136, y, 808, 42, t, fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=j * 5 + 1)]
        for k, (nm, v, c) in enumerate([("쓰던 것", a, GRY), ("고친 것", b, ORG)]):
            yy = y + 48 + k * 62; o = dict(delay=round(j * 0.1 + k * 0.1, 2))
            els += [T(p, 136, yy, 130, 54, nm, fs=28, color=INK, weight=700, valign="middle", lh=1.0, anim="fade", rk=j * 5 + 2 + k * 2, **o), S(p, 276, yy + 4, round(v * u), 46, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.6, **o), T(p, 276 + round(v * u) + 14, yy, 130, 54, "%d%%" % v, fs=38, color=ORG if k else MUT, weight=900, valign="middle", lh=1.0, anim="fade", rk=j * 5 + 3 + k * 2, **o)]
    els += msg(p, 136, 690, 808, 162, "<b>2</b> &nbsp;배터리를 만져 봅니다.<br><b>따뜻하면 30분 둡니다.</b> 식은 것만 충전기에 꽂습니다.", True, 31, step=1, rk=20)
    els += panel(p, "어기면 다치거나 망가지는 것. 그 동작 바로 앞이나 같은 줄에 적습니다", "‘주의하세요’, ‘조심하세요’만 적을 때. 무엇을 할지 동작으로 씁니다", "앞에 모아 둔 주의 사항을 해당하는 단계로 하나씩 옮겨 줘. ‘주의’라는 말 대신 할 동작으로 바꾸고, 갈 곳이 없는 것은 따로 알려 줘")
    els += last(D.band(p, "주의는 지켜야 할 바로 그 순간에 보여야 합니다", 3))
    return D.slide("warn", els, D.light_bg(n), "[말할 내용] 설명서 첫 두 쪽의 주의 사항을 읽은 적이 있는지 묻고 숫자를 짚는다.\n[클릭] 처음 네 막대, 1 우리 말로 옮긴 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Frantz(1994) — 80명이 네 가지 라벨 가운데 하나를 보고 방수제를 썼다. 주의를 사용 순서 안에 넣고 무엇을 할지 구체적으로 적은 라벨은 흔히 쓰는 라벨보다 읽은 비율이 4%에서 78%로, 지킨 비율이 10%에서 65%로 올랐다. 막대는 0에서 시작한다.\n"
        "[읽는 법] 자리와 구체적인 말, 두 가지를 함께 바꾼 값이다. 자리만 바꾼 효과로 말하지 않는다. 한 제품에서 80명을 잰 것이다.\n"
        "[우리 판단] 배터리 견본. 30분은 가상이다. 식히는 시간과 충전 온도는 그 기체의 제조사 설명서대로 적는다. 법이나 규정이 맨 앞에 두라고 한 경고는 그 자리에도 남긴다.\n" + SRC)


@D.add
def picture(n, N):
    p = "pc"; els = D.chrome(n, N, "그림 고르기") + [D.H1(p, "쉬운 동작은 그림으로, 어려운 동작은 영상으로 보여 줍니다")] + mock(p, "스트레칭 따라 하기 실험 — 글 · 그림 · 영상")
    W = [148, 222, 222, 222]
    els += table(p, 136, 306, W, [64, 96, 96, 112], [["", "글", "그림", "영상"], ["배우는<br>시간", "가장 김", ("가장 짧음", MINT, GRN), "중간"], ["하는<br>시간", "가장 김", ("가장 짧음", MINT, GRN), "중간"], ["맞게<br>한 것", "꽤 좋음", ("쉬우면 좋고<br>어려우면 떨어짐", SOFT, ORG), ("가장 좋음", MINT, GRN)]], fs=28, rd=1)
    for k, e in enumerate(els[-16:]): e["rk"] = k + 1
    els += [T(p, 136, 694, 808, 46, "우리 자료라면", fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=20)]
    for k, (a, b) in enumerate([("꽂는 곳", "사진 한 장"), ("숫자 · 이름", "글로"), ("잡는 자세", "짧은 영상")]):
        x = 136 + k * 273; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [T(p, x, 746, 261, 50, a, fs=29, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, anim="fade", rk=21 + k * 2, **o), T(p, x, 800, 261, 56, b, fs=31, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=10, pad=0, lh=1.0, anim="fade", rk=22 + k * 2, **o)]
    els += panel(p, "말로는 어디인지 모르는 단계. 그 단계 바로 옆에 사진을 둡니다", "모든 단계에 그림을 붙일 때. 표지 사진이나 로고로 자리를 채울 때", "이 단계 가운데 글만으로 헷갈릴 곳을 세 군데 골라 줘. 사진과 영상 가운데 무엇이 맞는지, 어디를 찍어 어디에 동그라미를 칠지 적어 줘")
    els += last(D.band(p, "그림은 꾸밈이 아니라 ‘어디?’에 답하는 자리에 넣습니다", 3))
    return D.slide("picture", els, D.light_bg(n), "[말할 내용] 표에서 그림 칸을 세로로 읽는다. 가장 빠르지만 어려운 동작에서는 떨어졌다.\n[클릭] 처음 표, 1 우리 자료와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] van Hooijdonk와 Krahmer(2008) — 손목 · 어깨 부담을 줄이는 운동을 글 · 그림 · 영상으로 가르쳤다. 배우는 시간과 하는 시간은 그림이 가장 짧고 글이 가장 길었다. 맞게 한 것은 영상이 쉬운 동작 · 어려운 동작 모두 가장 많았고, 그림은 어려운 동작에서 떨어졌다. 영상을 본 사람은 배우는 동안 따라 해 보는 일이 거의 없었고 글을 읽은 사람이 가장 많이 해 보았다.\n"
        "[사실 · 초록] Fisk 외(1986) — 절차는 그림과 글을 함께 주는 것이 가장 좋다는 앞선 연구를 어느 정도 뒷받침했다. 빠르기가 중요하면 그림, 기억이 중요하면 글이 낫다고 보았다.\n"
        "[우리 판단] 아래 세 칸. 영상을 쓰면 끝난 뒤 바로 해 보게 한다. 영상 안의 사람 얼굴은 동의를 받는다.\n" + SRC)


@D.add
def stuck(n, N):
    p = "st"; els = D.chrome(n, N, "막히면 할 일") + [D.H1(p, "잘 안 될 때 할 일을 그 단계 아래에 적습니다")] + mock(p, "견본(가상) — 4단계에서 자주 막힌다")
    els += steps(p, 310, ["리모컨에서 HDMI 1을 고릅니다."], h=80, fs=33, rk=1); els[-2]["html"] = "4"
    els += [T(p, 212, 400, 732, 66, "→ 조종기 화면이 모니터에 나옵니다.", fs=31, color=GRN, weight=800, valign="middle", lh=1.0, anim="fade", rk=2)]
    els += [T(p, 212, 486, 732, 58, "안 나오면", fs=32, color=WHITE, weight=900, valign="middle", fill=ORG, radius=10, pad=18, lh=1.0, step=1, anim="fade", rk=3)]
    for k, (a, b) in enumerate([("화면이 까맣다", "선을 뽑았다가 다시 꽂기"), ("‘신호 없음’이 뜬다", "HDMI 2도 골라 보기"), ("그래도 안 된다", "교관에게 — 내선 ○○○")]):
        y = 556 + k * 98; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [T(p, 212, y, 330, 86, a, fs=30, color=NAVY, weight=800, valign="middle", fill=SOFT, radius=10, pad=16, lh=1.2, anim="fade", rk=4 + k * 2, **o), T(p, 554, y, 390, 86, b, fs=30, color=INK, weight=700, valign="middle", fill=PALE, radius=10, pad=16, lh=1.2, anim="fade", rk=5 + k * 2, **o)]
    els += panel(p, "여러 사람이 같은 데서 막힐 때. 지난 교육에서 받은 질문을 옮겨 적습니다", "일어날 수 있는 일을 다 적을 때. 자주 막히는 두세 가지면 됩니다", "단계마다 ‘맞게 했으면 보이는 것’을 한 줄 적어 줘. 내가 준 질문 목록에서 자주 막히는 두세 가지만 골라, 보이는 모습과 할 일을 짝지어 줘")
    els += last(D.band(p, "마지막 줄에는 물어볼 사람과 번호를 남깁니다", 3))
    return D.slide("stuck", els, D.light_bg(n), "[말할 내용] 막힌 사람은 까닭이 아니라 눈에 보이는 모습으로 찾는다. 그래서 왼쪽 칸은 ‘보이는 것’이다.\n[클릭] 처음 4단계, 1 안 나오면과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Carroll 외(1987) — 잘못을 알아채고 돌아오는 법을 일부러 넣은 짧은 설명서가 더 나았다. 다만 짧게 한 것 등 여러 가지를 함께 바꾼 결과다.\n"
        "[사실 · 초록] Lazonder와 van der Meij(1994) — 오류 안내만 넣고 뺀 두 설명서를 42명에게 견준 실험은 결과가 엇갈렸다. 어떤 잘못은 더 잘 고쳤지만, 어떤 잘못은 덜 알아챘고 고치는 데 걸린 시간도 나빠졌다.\n"
        "[읽는 법] 오류 안내를 많이 넣는다고 좋아진다는 근거는 없다. 그래서 두세 가지로 줄였다.\n[우리 판단] 견본, ‘두세 가지’, 결론 띠.\n" + SRC)


@D.add
def tryout(n, N):
    p = "ty"; els = D.chrome(n, N, "시켜 보고 고치기") + [D.H1(p, "처음 보는 사람에게 시켜 보면 고칠 곳이 나옵니다")] + mock(p, "주사약 안내서 — 모두가 맞힌 물음의 수(17개 가운데)")
    for k, (a, v) in enumerate([("첫 번째", 8), ("고친 뒤", 14), ("또 고친 뒤", 15)]):
        y = 312 + k * 116; o = dict(delay=round(k * 0.12, 2))
        els.append(T(p, 136, y, 190, 100, a, fs=30, color=NAVY, weight=800, valign="middle", lh=1.0, anim="fade", rk=k * 2 + 1, **o))
        for j in range(17): els.append(S(p, 330 + j * 28, y + 26, 22, 48, (ORG if k else BLU2) if j < v else GRY2, shape="rect", radius=3, rd=0, anim="fade", **o))
        els.append(T(p, 816, y, 128, 100, "%d개" % v, fs=46, color=ORG if k else MUT, weight=900, align="right", valign="middle", lh=1.0, anim="fade", rk=k * 2 + 2, **o))
    els += [T(p, 136, 664, 808, 44, "한 번에 간호사 10명씩, 사이마다 고쳐 씀", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=8)]
    for k, t in enumerate(["종이만 주고<br>말하지 않기", "멈춘 줄에<br>점 찍기", "점 찍힌 줄만<br>고치기"]): els.append(T(p, 136 + k * 273, 726, 261, 126, t, fs=32, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=14, pad=0, lh=1.35, step=1, anim="fade", delay=round(k * 0.1, 2), rk=9 + k))
    els += panel(p, "나눠 주기 전 한 번. 그 일을 처음 하는 동료 한 사람이면 시작할 수 있습니다", "만든 사람이 옆에서 설명할 때. 그 말이 바로 빠진 줄입니다", "이 사용법을 처음 보는 사람처럼 읽어 줘. 멈출 줄, 두 가지로 읽히는 말, 모르는 이름을 찾아 번호로 적어 줘. 고치지는 말고 목록만 줘")
    els += last(D.band(p, "옆에서 하고 싶었던 말을 종이에 적으면 고친 판이 됩니다", 3))
    return D.slide("tryout", els, D.light_bg(n), "[말할 내용] 잘 아는 사람은 자기가 건너뛴 단계를 보지 못한다. 그래서 남의 손을 빌린다.\n[클릭] 처음 세 줄, 1 시켜 보는 법과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Jones 외(2020) — 영국 병원의 주사약 안내서를 간호사 10명씩 세 번(물음 17개) 시켜 보며 고쳤다. 모두가 맞힌 물음이 8개 → 14개 → 15개로 늘었다. 작은 제목과 정보의 차례가 빨리 찾는 데 중요하다고 했다.\n"
        "[읽는 법] 견줄 다른 무리 없이 차례로 고친 연구다. 세 번 모두 다른 사람인지는 초록만으로 확실하지 않다. ‘맞힌 비율’이 아니라 ‘열 명 모두가 맞힌 물음의 수’다.\n"
        "[우리 판단] 한 사람으로 시작하기, 점 찍기, 결론 띠. Claude 가 읽는 것은 사람이 해 보는 것을 대신하지 못한다. 위험한 장비는 교관이 지켜보고, 위험해지면 바로 말한다.\n" + SRC)


@D.add
def which(n, N):
    p = "wc"; els = D.chrome(n, N, "무엇을 만들까") + [D.H1(p, "처음 하는 사람인지, 늘 하는 사람인지로 고릅니다")]
    C = [("사용법 한 장", "처음 하는 사람이", "순서를 보며 따라 한다", "큰 화면에 띄우기 · 사진 옮기기", ORG), ("점검표", "할 줄 아는 사람이", "빠진 것이 없나 확인한다", "이륙 직전 · 착륙 직후", NAVY), ("짧은 영상", "손 모양이 낯선 사람이", "보고 바로 해 본다", "프로펠러 끼우기 · 잡는 자세", GRN), ("구호", "손이 바쁜 사람이", "말로 외워 서로 부른다", "이륙 · 착륙 · 멈춰", "#5B6B86")]
    for k, (a, b, c, d, f) in enumerate(C):
        y = 244 + k * 156; o = dict(step=1, delay=round(k * 0.1, 2), anim="fade")
        els += [T(p, 110, y, 320, 138, a, fs=42, color=WHITE, weight=900, align="center", valign="middle", fill=f, radius=14, pad=0, lh=1.0, rk=k * 4 + 1, **o), T(p, 446, y, 780, 138, b + "<br><b>" + c + "</b>", fs=34, color=NAVY, weight=600, valign="middle", fill=PALE, radius=14, pad=28, lh=1.4, rk=k * 4 + 2, **o), T(p, 1242, y, 568, 138, d, fs=32, color=INK, weight=700, valign="middle", fill=WHITE, stroke=GRY2, sw=2, radius=14, pad=24, lh=1.3, rk=k * 4 + 3, **o)]
    els += last(D.band(p, "점검표로 가르치려 하거나, 사용법으로 점검하려 하면 둘 다 안 됩니다", 2))
    return D.slide("which", els, D.light_bg(n), "[말할 내용] 우리 교육장에 붙은 종이 하나를 떠올려 어느 줄인지 짚어 보게 한다.\n[클릭] 1 네 줄, 2 결론 띠.\n[언제 쓰나] 만들기 전에 먼저 본다.\n[피할 때] 한 종이에 넷을 다 담을 때.\n"
        "[Claude 에게 시킬 말] ‘이 내용을 볼 사람이 처음 하는지, 늘 하는지, 손이 비는지 먼저 물어봐 줘. 사용법 · 점검표 · 영상 · 구호 가운데 하나를 고르고 까닭을 한 줄로 적어 줘.’\n"
        "[우리 판단] 네 줄의 나눔과 예, 결론 띠. 구호의 말은 소속에서 정한 것을 쓴다.\n[함께 볼 것] 점검표 만들기 046, 종이를 붙이는 자리와 글자 크기 045.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "조종기 요약 설명서는 할 일마다 한 장으로 만듭니다")]
    els += [D.card(p, 110, 244, 1130, 630, step=1, anim="rise", dur=0.45), T(p, 142, 260, 700, 66, "영상을 큰 화면에 띄우는 법", fs=42, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=1), T(p, 850, 260, 358, 66, "3분 · 한 사람", fs=28, color=MUT, weight=700, align="right", valign="middle", lh=1.0, step=1, anim="fade", rk=2),
            S(p, 142, 330, 1066, 4, ORG, shape="rect", radius=0, rd=0, step=1, anim="wipe"), T(p, 142, 344, 1066, 58, "<b>준비물</b> &nbsp;조종기 · 검은 선(보관함 2번) · 모니터 리모컨", fs=29, color=INK, weight=600, valign="middle", fill=PALE, radius=10, pad=16, lh=1.0, step=1, anim="fade", rk=3)]
    R = ["모니터를 켭니다.", "검은 선을 모니터 HDMI 1에 꽂습니다.", "선의 반대쪽을 조종기 옆에 꽂습니다.<br><b>손에 걸리지 않게 책상 뒤로 돌립니다.</b>", "리모컨에서 HDMI 1을 고릅니다."]; H = [62, 62, 100, 62]; y = 414
    for k, t in enumerate(R):
        o = dict(step=1, delay=round(0.1 + k * 0.08, 2), anim="fade")
        els += [T(p, 142, y, 62, H[k], str(k + 1), fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, rd=0, **o), T(p, 218, y, 640, H[k], t, fs=30, color=INK, weight=700, valign="middle", lh=1.35, rk=4 + k, **o)]; y += H[k] + 8
    els += mon(p, 890, 420, 300, True, step=1, delay=0.4) + [T(p, 876, 642, 332, 74, "다 되면 조종기 화면이<br>똑같이 나옵니다", fs=26, color=GRN, weight=800, align="center", valign="middle", lh=1.35, step=1, anim="fade", rk=9)]
    els += [T(p, 142, 738, 1066, 116, "<b>안 나오면</b> &nbsp;까맣다 → 선을 다시 꽂기 &nbsp;·&nbsp; ‘신호 없음’ → HDMI 2 고르기<br><b>그래도 안 되면</b> &nbsp;교관 ○○○ (내선 ○○○)", fs=29, color=INK, weight=600, valign="middle", fill=SOFT, radius=12, pad=18, lh=1.5, step=1, anim="fade", rk=10)]
    els += [T(p, 1266, 244, 544, 60, "다음에 만들 다섯 장", fs=34, color=NAVY, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=11)]
    for k, t in enumerate(["열화상 화면으로 바꾸는 법", "멀리 있는 곳을 당겨 보는 법", "비행 뒤 배터리를 충전하는 법", "찍은 사진을 노트북으로 옮기는 법", "고글을 닦아 넘겨주는 법"]): els.append(T(p, 1266, 316 + k * 112, 544, 100, t, fs=32, color=NAVY, weight=800, valign="middle", fill=PALE, radius=14, pad=24, lh=1.2, step=2, anim="fade", delay=round(k * 0.07, 2), rk=12 + k))
    els += last(D.band(p, "장비 이름 · 단자 · 시간은 가상입니다. 실물과 제조사 설명서로 채웁니다", 3))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 앞에서 본 여덟 가지가 한 장에 어떻게 들어갔는지 하나씩 짚는다.\n[클릭] 1 한 장 견본, 2 다음에 만들 다섯 장, 3 결론 띠.\n"
        "[왜 이 다섯인가] 2027년도 드론교육훈련 운영계획(안) — 3기 설문에서 기능 설명과 조작시간이 모자란다는 의견이 나와 ‘조종기 기능 요약 설명서 배부’를 넣었다. 1 · 3기에서는 고글을 돌려 쓰는 위생 의견이 있었다.\n"
        "[Claude 에게 시킬 말] ‘제조사 설명서 이 쪽을 보고 교육생이 하려는 일 하나로 사용법 한 장을 써 줘. 준비물 · 단계 · 다 된 모습 · 안 되면 · 물어볼 곳 차례로. 설명서에 없는 값은 ○○으로 남겨 줘.’\n"
        "[우리 판단] 다섯 장의 고름과 견본 모두. 실제 조종기의 단추 이름과 메뉴 자리는 확인하지 않았다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "따라 하다 멈추게 하는 여섯 가지입니다")]
    xs = [("기능을 다 담은 책", "찾다가 옆 사람에게 묻는다", "할 일 하나에 한 장"), ("앞에 모은 주의 사항", "그 순간에는 잊는다", "그 단계 안에 동작으로"), ("‘적절히 조절한다’", "저마다 다르게 한다", "무엇이 보일 때까지"), ("이름이 자꾸 바뀜", "케이블 · 선 · 코드?", "한 물건에 한 이름"), ("작은 글씨 화면 사진", "어디를 누를지 안 보인다", "누를 곳만 크게 잘라"), ("만든 날이 없는 종이", "바뀐 뒤에도 믿는다", "날짜와 고칠 사람 적기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 이번 주에 두 번 받은 질문 하나를 한 장으로 써 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 교육장에 붙은 종이 한 장을 사진으로 띄워 여섯 가지에 비춰 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 사용법을 봐 줘. 한 줄에 동작이 둘인 곳, 앞에 모아 둔 주의, 적절히 · 필요 시 같은 말, 이름이 바뀐 물건, 빠진 날짜를 찾아 고칠 곳만 적어 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭 모두. 주의 자리는 8쪽(1994년 실험), 옆 사람에게 묻는 것은 3쪽(2006년 면담)과 이어진다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "연구는 초록까지만 읽었고, 원문은 열리지 않았습니다")]
    rows = [("실험 · 초록만", "주의 자리(1994, 80명) · 글과 그림과 영상(2008) · 그림과 글(1986)<br>짧은 설명서(1987) · 오류 안내(1994, 42명 — 결과가 엇갈림)", NAVY), ("조사 · 초록만", "설명서를 읽지 않는 까닭 — 면담 25명(2006) · 설문 170명(2014)<br>주사약 안내서를 세 번 고쳐 쓴 연구(2020)", "#33527F"),
            ("검색 요약", "Microsoft 문서 작성 안내 — 번호 붙이기, 지시마다 한 단계<br>WordPress 문서 안내 — 자리를 먼저, 동작을 나중에", "#7C8AA3"), ("우리가 정한 것", "제목 다는 법, 준비물과 끝난 모습, 막히면 할 일 두세 가지, 네 가지 고르기<br>견본의 장비 · 단자 · 단추 · 시간은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 30. — 드론 · 소방 장비 사용법에서 잰 연구는 찾지 못했습니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[초록 주소] doi.org/10.1177/001872089403600309 · doi.org/10.1109/tpc.2007.2000054 · doi.org/10.1177/154193128603001306 · doi.org/10.1207/s15327051hci0302_2 · doi.org/10.1016/0953-5438(94)90003-5 · doi.org/10.1145/1166324.1166329 · doi.org/10.1093/iwc/iwu023 · doi.org/10.1097/pts.0000000000000723.\n"
        "[검색 요약 주소] learn.microsoft.com/en-us/style-guide/procedures-instructions/writing-step-by-step-instructions · make.wordpress.org/docs/style-guide/formatting/procedures.\n"
        "[다음에 볼 것] 실제 조종기와 제조사 설명서를 받으면 견본의 빈 값을 채워 인쇄용 한 장으로 만들기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
