#!/usr/bin/env python3
# 레퍼런스 077 · 긴 글을 훑어 읽게 만들기 — 2027-01-01 (UI · UX 레퍼런스 교안 28회차 · 갈래 U8 화면 글쓰기, 사용자 지정)
# 원문 읽음(2027-01-01): 닐슨 노먼 그룹 「How Users Read on the Web」 · 「Concise, SCANNABLE, and Objective」(일부) · 「F-Shaped Pattern」 · 「Text Scanning Patterns」 · 「Layer-Cake Pattern」 · 「Inverted Pyramid」 · 「Headings Are Pick-Up Lines」 · 「Chunking」 · 「7 Tips for Bulleted Lists」 · 「Table of Contents」(일부).
# 초록만: Hartley · Trueman(1983) · Lorch · Lorch(1996) · Duggan · Payne(2009 · 2011) · van der Meij 외(2013) · Lorch 외(2013).
# 겹침 대조: 033(단추 · 확인 창 문구), 053(회신 공문), 056(AI 티 나는 문장), 015(요청문의 출력 형식). 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("077", "레퍼런스 077 · 훑어 읽는 글 — 다 읽지 않아도 할 일은 알게",
         "훑어 읽는 습관 · 눈이 가는 길 · 요약을 맨 앞에 · 문단 첫 문장 · 소제목만 읽어도 · 표시는 고르게 · 굵은 글은 한 곳 · 절반으로 줄이기 · 줄글과 목록과 표 · 요약에 쪽 번호", "레퍼런스 077 · 훑어 읽는 글",
         name="화면 만들기 — 긴 글을 훑어 읽게 만들기 (077)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: 닐슨 노먼 그룹 「웹에서 읽는 법」 · 「짧고 훑기 좋고 담백한 글」 · 「F 모양」 · 「훑는 모양 넷」 · 「층 케이크」 · 「뒤집은 삼각형」 · 「제목 쓰기」 · 「덩이 나누기」 · 「목록 쓰기」 · 「차례」. 초록만: Hartley · Trueman(1983) · Lorch · Lorch(1996) · Duggan · Payne(2009 · 2011) · van der Meij 외(2013) · Lorch 외(2013)."
SCOPE = "[확인 범위] 연구는 거의 영어 글과 웹 화면, 대학생을 다뤘다. 우리말 공문서나 교육 안내문에서 잰 것이 아니다. 견본의 교육 이름 · 날짜 · 장소 · 숫자는 모두 가상이다."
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
    return [S(p, x, y, w, h, f, radius=16, stroke=c, sw=3, rd=0, **{k: v for k, v in o.items() if k != "rk"}), T(p, x + 22, y + 8, w - 44, h - 16, B(t), fs=fs, color=INK, weight=400, valign="middle", lh=1.45, **o)]


def hd(p, y, t, c, **kw):
    o = dict(anim="fade"); o.update(kw)
    return T(p, 136, y, 808, 48, t, fs=30, color=c, weight=900, valign="middle", lh=1.0, **o)


def bar(p, y, name, val, w, c, h=84, **kw):
    """막대 한 줄 — 이름 · 막대 · 값. 막대 길이는 0에서 시작하는 실제 비율"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, 250, h, name, fs=28, color=NAVY, weight=800, valign="middle", lh=1.25, **o), S(p, 396, y + 12, w, h - 24, c, shape="rect", radius=4, rd=0, **dict(o, anim="wipe", dur=0.6)),
            T(p, 396 + w + 16, y, 170, h, val, fs=34, color=MUT, weight=900, valign="middle", lh=1.0, **o)]


def row(p, y, a, b, c, h=74, wa=250, f=PALE, rk=1, fs=30, **kw):
    """이름 칸 + 내용 칸 한 줄"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, wa, h, a, fs=fs, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.15, rk=rk, **o), T(p, 146 + wa, y, 798 - wa, h, b, fs=fs, color=INK, weight=700, valign="middle", fill=f, radius=12, pad=16, lh=1.3, rk=rk + 1, **o)]



def B(t):
    """굵은 곳이 멀리서도 갈리게 900, 지운 곳은 줄 긋기"""
    return t.replace("<b>", '<span style="font-weight:900">').replace("</b>", "</span>").replace("<s>", '<span style="text-decoration:line-through;color:#8A94A6">').replace("</s>", "</span>")


def page(p, x, y, w, h, fill=WHITE, **kw):
    return S(p, x, y, w, h, fill, **{**dict(anim="fade", radius=10, stroke=GRY2, sw=3, rd=0), **kw})


def lines(p, x, y, ws, c=GRY2, gap=30, h=12, **kw):
    """글줄 흉내 — ws = 줄마다 폭"""
    return [S(p, x, y + k * gap, w, h, c, shape="rect", radius=3, rd=0, **{**dict(anim="fade"), **kw}) for k, w in enumerate(ws)]


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 077 · 2027. 1. 1.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "긴 글을<br>훑어 읽게", fs=100, color=WHITE, weight=900, lh=1.25, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "다 읽지 않아도<br>할 일은 알게", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    els += [page(p, 1000, 240, 380, 610, "#1B2C4C", stroke="#33496F", delay=0.2)] + lines(p, 1034, 284, [312, 300, 312, 290, 306, 312, 284, 310, 298, 312, 306, 290, 312, 300, 312, 296, 180], "#4A5F86", 32, delay=0.25)
    els += [page(p, 1430, 240, 380, 610, WHITE, delay=0.45), S(p, 1430, 240, 380, 112, ORG, shape="rect", radius=10, rd=0, delay=0.5, **o), T(p, 1454, 240, 340, 112, "4. 12. 아침 9시<br>장비 들고 모입니다", fs=29, color=WHITE, weight=900, valign="middle", lh=1.35, rd=0, delay=0.55, **o)]
    for k, t in enumerate(["준비물 세 가지", "차는 뒤편에 세우기", "비가 오면 강의실로"]):
        y = 384 + k * 152; els += [T(p, 1454, y, 340, 48, t, fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, rd=0, delay=0.6 + k * 0.1, **o)] + lines(p, 1454, y + 60, [320, 220], GRY2, 28, delay=0.6 + k * 0.1)
    els.append(T(p, 1390, 880, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 두 장을 3초만 보여 주고 무엇을 해야 하는지 묻는다. 오른쪽은 소제목만 봐도 답이 나온다.\n[함께 볼 것] 단추와 확인 창 문구는 033, 회신 받는 공문은 053, AI 티 나는 문장은 056.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "바쁜 사람은 읽지 않고 훑습니다. 훑을 길을 놓아 줍니다")]
    G = [("앞에 놓기", NAVY, ["요약을 맨 앞에", "문단 첫 문장에 결론", "소제목만 읽어도 통하게"]), ("돋보이기", ORG, ["표시는 고르게 달기", "굵은 글은 답 자리에만", "절반으로 줄이기"]), ("나눠 담기", GRN, ["줄글, 목록, 표 고르기", "요약에 쪽 번호 달기", "3초 보여 주고 물어보기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "굵은 글과 소제목만 이어 읽어도 할 일이 나오면 잘 쓴 글입니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 요약을 맨 앞에 두는 것이다.\n[클릭] 1 앞에 놓기, 2 돋보이기, 3 나눠 담기, 4 결론 띠.\n[우리 판단] 세 묶음과 아홉 가지, 결론 띠의 기준.\n" + SRC)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "훑어 읽는 습관") + [D.H1(p, "처음 본 글을 낱말마다 읽는 사람은 여섯에 하나였습니다")] + mock(p, "처음 연 웹 화면을 어떻게 읽었나(닐슨 노먼 그룹, 1997)")
    for k, (a, v, c) in enumerate([("늘 훑었다", 79, ORG), ("낱말마다<br>읽었다", 16, BLU2)]):
        y = 320 + k * 124; W = 560
        els += [T(p, 136, y, 190, 84, a, fs=31, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", rk=1 + k * 2), S(p, 336, y + 8, W, 68, PALE, shape="rect", radius=4, rd=0, anim="fade"), S(p, 336, y + 8, int(W * v / 100), 68, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.6, delay=k * 0.1),
                T(p, 352 if k == 0 else 336 + int(W * v / 100) + 14, y, 230, 84, f"전체의 {v}%", fs=34, color=WHITE if k == 0 else SLT, weight=900, valign="middle", lh=1.0, anim="fade", delay=0.4, rk=2 + k * 2)]
    els += [T(p, 136, 566, 808, 52, "오래된 조사이고 영어 웹 화면입니다", fs=26, color=SLT, weight=600, valign="middle", lh=1.0, anim="fade", rk=5),
            T(p, 136, 640, 808, 92, B("읽을 시간이 절반일 때 훑은 사람은<br><b>중요한 내용</b>을 더 기억했고"), fs=29, color=NAVY, weight=700, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.4, step=1, anim="fade", rk=6),
            T(p, 136, 748, 808, 92, B("<b>자잘한 내용</b>은 더 기억하지 못했습니다"), fs=31, color=NAVY, weight=700, align="center", valign="middle", fill=PINK, radius=12, pad=0, lh=1.0, step=1, anim="fade", delay=0.1, rk=7)]
    els += panel(p, "안내문, 공지, 계획서처럼 여럿이 바쁘게 보는 글. 안 읽는 사람을 탓하지 않고 글을 고칩니다", "안전 수칙처럼 한 줄도 빠지면 안 되는 글. 훑게 두지 말고 소리 내어 읽거나 점검표로 만듭니다", "이 글을 10초만 본 사람이 무엇을 알게 될지 적어 줘. 그 사람이 놓칠 중요한 것은 따로 적고, 글은 고치지 말아 줘")
    els += last(D.band(p, "훑는 것은 게으름이 아니라 시간이 모자랄 때 쓰는 읽기입니다", 3))
    return D.slide("why", els, D.light_bg(n), "[말할 내용] 오늘 온 공문 하나를 끝까지 읽은 사람이 있는지 손들게 한다.\n[클릭] 처음 막대, 1 훑기의 득과 실과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹(1997) — 시험한 사람의 79%가 처음 보는 화면을 늘 훑었고 16%만 낱말마다 읽었다. 나머지 5%는 원문에 설명이 없다.\n"
        "[사실 · 초록] Duggan · Payne(2009) — 글의 절반만 읽을 시간을 주었을 때, 훑은 사람은 절반만 읽은 사람보다 중요한 내용을 더 기억했고 자잘한 내용과 미루어 알기는 나아지지 않았다. 다만 둘째 실험에서는 문단의 앞 절반이나 뒤 절반만 읽은 것보다 낫지 않았다.\n"
        "[우리 판단] 안전 수칙을 훑게 두지 말자는 것.\n" + SRC + "\n" + SCOPE)


@D.add
def eyes(n, N):
    p = "ey"; els = D.chrome(n, N, "눈이 가는 길") + [D.H1(p, "소제목이 없으면 눈길은 왼쪽 위에 몰리기 쉽습니다")] + mock(p, "눈이 머무는 곳을 주황으로 칠했습니다(모양만 그린 견본)")
    for k, (x, t, c) in enumerate([(136, "표시가 없는 글", RED), (552, "소제목이 있는 글", GRN)]):
        els += [T(p, x, 306, 392, 54, t, fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.0, step=k, anim="fade", rk=1 + k * 2), page(p, x, 372, 392, 404, step=k)]
    ws = [340, 332, 340, 320, 336, 340, 326, 340, 334, 318, 340, 330]; hot = [340, 300, 70, 60, 210, 180, 56, 50, 46, 40, 36, 30]
    els += lines(p, 162, 396, ws, GRY2, 31, 14) + lines(p, 162, 396, hot, ORG, 31, 14, delay=0.4)
    for j in range(3):
        y = 396 + j * 126; els += [S(p, 578, y, [300, 260, 320][j], 26, ORG, shape="rect", radius=3, rd=0, step=1, anim="wipe", dur=0.5, delay=0.1 + j * 0.1)] + lines(p, 578, y + 42, [340, 330, 220], GRY2, 26, step=1)
    els += [T(p, 136, 790, 392, 66, "아래와 오른쪽을 놓칩니다", fs=29, color=RED, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=2), T(p, 552, 790, 392, 66, "필요한 곳을 골라 읽습니다", fs=29, color=GRN, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=4)]
    e2 = panel(p, "한 쪽을 글로 채우게 될 때. 세 문단이 넘으면 소제목부터 답니다", "다섯 줄짜리 짧은 공지. 소제목을 달면 글보다 장식이 많아집니다", "이 글을 뜻이 바뀌는 곳에서 나누고 덩이마다 소제목을 달아 줘. 문장은 고치지 말고, 어디서 왜 나눴는지 한 줄씩 적어 줘")
    for e in e2: e["step"] += 1
    els += e2 + last(D.band(p, "눈길은 글쓴이가 정해 주지 않으면 편한 쪽으로 흐릅니다", 4))
    return D.slide("eyes", els, D.light_bg(n), "[말할 내용] 왼쪽 모양이 영어 글자 F 를 닮아 F 모양이라 부른다. 오른쪽은 층층이 쌓인 케이크 같아 층 케이크 모양이라 부른다.\n[클릭] 처음 왼쪽, 1 오른쪽, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 — F 모양은 글에 굵은 글 · 목록 · 소제목이 거의 없고, 빨리 끝내고 싶고, 다 읽을 만큼 끌리지 않을 때 나타난다. 이때 놓친 내용이 읽은 내용만큼 중요할 수 있어 읽는 사람에게 나쁘다. 소제목을 훑는 층 케이크 모양은 거의 다 읽는 것 다음으로 잘 찾는 방법이다.\n"
        "[주의] F 모양은 따라야 할 배치가 아니라 글이 길을 안 내줬다는 신호다. 그림은 모양만 흉내 낸 것이고 잰 자료가 아니다.\n[우리 판단] 세 문단이라는 기준.\n" + SRC)


@D.add
def top(n, N):
    p = "tp"; els = D.chrome(n, N, "요약을 맨 앞에") + [D.H1(p, "결론과 할 일을 맨 앞에 두면 어디서 멈춰도 됩니다")] + mock(p, "뒤집은 삼각형으로 쌓은 안내문(견본 · 가상)")
    R = [(808, "4월 12일 9시, 본관 2층으로<br>신분증을 갖고 오십시오", ORG, WHITE, 148, 37, "할 일"), (660, "점심은 드리고, 차는 뒤편에 세웁니다", NAVY, WHITE, 112, 31, "알면 좋은 것"), (540, "비가 오면 실습만<br>14일로 미룹니다", BLU2, WHITE, 112, 31, "그럴 때만"), (430, "근거: 연간 교육 계획", GRY2, NAVY, 84, 29, "찾는 사람만")]
    y = 312
    for k, (w, t, f, c, h, fs, _) in enumerate(R):
        els.append(T(p, 540 - w // 2, y, w, h, t, fs=fs, color=c, weight=900 if k == 0 else 800, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.35, anim="rise", dur=0.45, delay=round(k * 0.12, 2), rk=1 + k)); y += h + 12
    els += [T(p, 136, 816, 808, 44, "위에서부터 아래로, 꼭 알아야 할 차례입니다", fs=27, color=SLT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=6)]
    els += panel(p, "누가 봐도 할 일이 있는 글. 학교장 보고라면 결정해 주실 것을 맨 앞에 둡니다", "나쁜 소식이나 설득이 먼저인 글. 까닭을 한 문장 앞세운 뒤 결론을 씁니다", "이 글에서 읽는 사람이 할 일을 찾아 맨 앞에 두 줄로 써 줘. 날짜나 장소가 없으면 지어내지 말고 [확인 필요]로 둬 줘")
    els += last(D.band(p, "인사말과 추진 배경이 맨 앞이면 할 일은 뒤로 밀려납니다", 3))
    return D.slide("top", els, D.light_bg(n), "[말할 내용] 맨 윗줄만 남기고 가려 본다. 그래도 사람들이 제시간에 오면 된 것이다.\n[클릭] 처음 네 층, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 「뒤집은 삼각형」 — 신문 기사처럼 가장 중요한 것부터 쓰면 어디서 읽기를 멈춰도 요점을 안다. 넘치면 뒤에서부터 잘라도 된다. 같은 기관의 조사에서 참가자 19명 가운데 8명이 요약과 결론이 앞에 있는 글이 쓸모 있고 시간을 아낀다고 말했다(1997).\n"
        "[우리 판단] 네 층의 이름, 나쁜 소식에서는 까닭을 한 문장 앞세우자는 것, 결론 띠.\n" + SRC)


@D.add
def first(n, N):
    p = "fs"; els = D.chrome(n, N, "문단 첫 문장에 결론") + [D.H1(p, "문단마다 첫 문장만 읽어도 이야기가 이어져야 합니다")] + mock(p, "같은 문단, 차례만 바꿨습니다(견본 · 가상)")
    els += [hd(p, 304, "결론이 끝에", RED, rk=1)] + msg(p, 136, 358, 808, 188, "지난 기수에 배터리가 모자라 실습이 늦어졌고, 충전에는 한 시간이 걸립니다. <b>그래서 이번에는 한 조에 배터리 네 개를 드립니다.</b>", False, 30, rk=2)
    els += [hd(p, 566, "결론이 앞에", GRN, step=1, rk=3)] + msg(p, 136, 620, 808, 188, "<b>한 조에 배터리 네 개를 드립니다.</b> 지난 기수에 배터리가 모자라 실습이 늦어졌고, 충전에는 한 시간이 걸립니다.", True, 30, step=1, rk=4)
    els.append(T(p, 136, 816, 808, 44, "새로 쓴 말은 없습니다. 첫 문장만 바뀌었습니다", fs=27, color=SLT, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=5))
    e2 = panel(p, "두 문장이 넘는 문단 모두. 한 문단에는 한 이야기만 담습니다", "순서대로 따라 할 일. 결론을 앞세우지 말고 번호를 붙여 차례로 적습니다", "문단마다 결론 문장을 찾아 맨 앞으로 옮겨 줘. 한 문단에 이야기가 둘이면 나눠 줘. 첫 문장만 모은 목록도 따로 보여 줘")
    for e in e2: e["step"] += 1
    els += e2 + last(D.band(p, "첫 문장만 모아 읽어 봅니다. 그게 훑는 사람이 읽는 글입니다", 4))
    return D.slide("first", els, D.light_bg(n), "[말할 내용] 최근에 쓴 보고서 한 쪽에서 문단 첫 문장만 소리 내어 읽어 보게 한다.\n[클릭] 처음 결론이 끝에 있는 글, 1 앞에 있는 글, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Duggan · Payne(2009) — 훑어 읽는 사람의 눈길을 재니 문단의 앞쪽, 쪽의 위쪽, 문서의 앞쪽 글에 시간을 더 썼다. 같은 연구자(2011)는 얻는 것이 줄어들면 다음 덩이로 건너뛰는 것으로 설명했다.\n"
        "[사실 · 원문] 닐슨 노먼 그룹(1997) — 몇몇 참가자는 훑을 때 문단의 첫 문장만 읽었다. 한 문단에 한 이야기만 담으라고 권한다.\n" + SRC)


@D.add
def heads(n, N):
    p = "hs"; els = D.chrome(n, N, "소제목만 읽어도") + [D.H1(p, "소제목은 칸 이름이 아니라 짧은 답으로 씁니다")] + mock(p, "소제목만 남기고 본문을 지웠습니다(견본 · 가상)")
    els += [T(p, 136, 304, 300, 54, "칸 이름", fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=10, pad=0, lh=1.0, anim="fade", rd=0), T(p, 500, 304, 444, 54, "짧은 답", fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=10, pad=0, lh=1.0, step=1, anim="fade", rd=0)]
    for k, (a, b) in enumerate([("일정", "4월 12일부터 사흘"), ("준비물", "신분증, 운동화, 모자"), ("주차 안내", "차는 건물 뒤편에"), ("기타 사항", "비 오면 실습은 14일로")]):
        y = 378 + k * 118; els += [T(p, 136, y, 300, 100, a, fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=PINK, radius=10, pad=0, lh=1.0, anim="fade", rk=1 + k * 2), T(p, 440, y, 56, 100, "→", fs=38, color=ORG, weight=900, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade"), T(p, 500, y, 444, 100, b, fs=35, color=NAVY, weight=900, valign="middle", fill=MINT, radius=10, pad=18, lh=1.0, step=1, anim="rise", dur=0.4, delay=round(k * 0.08, 2), rk=2 + k * 2)]
    e2 = panel(p, "안내문과 발표 자료의 제목. 중요한 낱말을 앞에 두고, 본문에 있는 것만 적습니다", "결재 양식처럼 항목 이름이 정해진 문서. 이름은 두고 바로 아래 첫 줄에 답을 씁니다", "소제목만 읽어도 내용을 알 수 있게 바꿔 줘. 열다섯 자 안으로, 중요한 낱말을 앞에. 본문에 없는 내용은 넣지 말아 줘")
    for e in e2: e["step"] += 1
    els += e2 + last(D.band(p, "‘기타 사항’만 보고는 그 아래에 무엇이 있는지 알 수 없습니다", 4))
    return D.slide("heads", els, D.light_bg(n), "[말할 내용] 왼쪽만 보고 무엇을 챙길지 묻고, 오른쪽을 보여 준 뒤 다시 묻는다.\n[클릭] 처음 칸 이름, 1 짧은 답, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Hartley · Trueman(1983) — 실험 아홉 번에서 소제목은 기억하기와 찾기를 도왔다. 소제목을 글 옆에 두나 글 안에 두나는 차이가 없었다. 읽기가 서툰 사람은 기억하기에서 물음꼴 소제목이 나은 듯했다.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 — 소제목은 그 아래 내용을 모두, 그리고 그것만 담고 중요한 낱말로 시작하라고 권한다. 앞뒤 없이 떼어 놓아도 뜻이 통해야 한다.\n"
        "[우리 판단] 열다섯 자, 양식에서는 첫 줄에 답을 쓰자는 것, 결론 띠.\n" + SRC)


@D.add
def even(n, N):
    p = "ev"; els = D.chrome(n, N, "표시는 고르게") + [D.H1(p, "반만 표시하면 표시 안 한 쪽은 더 잊힙니다")] + mock(p, "소제목, 미리 알림, 요약을 단 몫과 기억(대학생, 1996)")
    els += [T(p, 136, 306, 258, 60, "이 글에서", fs=29, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, anim="fade", rd=0), T(p, 402, 306, 267, 60, "표시한 내용", fs=29, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, anim="fade", rd=0), T(p, 677, 306, 267, 60, "안 한 내용", fs=29, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, anim="fade", rd=0)]
    for k, (a, b, c, fb, fc, cb, cc) in enumerate([("모두 표시", "표시한 것은<br>기억함", "없음", MINT, WHITE, GRN, SLT), ("반만 표시", "표시한 것은<br>똑같이 기억함", "안 한 것은<br>더 잊음", MINT, PINK, GRN, RED), ("표시 없음", "없음", "이만큼은<br>기억함", WHITE, PALE, SLT, NAVY)]):
        y = 378 + k * 128; o = dict(anim="fade", delay=round(k * 0.12, 2))
        els += [T(p, 136, y, 258, 116, a, fs=33, color=NAVY, weight=900, align="center", valign="middle", fill=PALE if k != 1 else SOFT, radius=8, pad=0, lh=1.0, rk=1 + k * 3, **o), T(p, 402, y, 267, 116, b, fs=32, color=cb, weight=800, align="center", valign="middle", fill=fb, radius=8, pad=6, lh=1.3, **({"rd": 0} if b == "없음" else {"rk": 2 + k * 3}), **o), T(p, 677, y, 267, 116, c, fs=32, color=cc, weight=900 if k == 1 else 800, align="center", valign="middle", fill=fc, radius=8, pad=6, lh=1.3, **({"rd": 0} if c == "없음" else {"rk": 3 + k * 3}), **o)]
    els += [T(p, 136, 774, 808, 82, "짜임이 단순한 글에서는 표시해도 차이가 없었습니다", fs=31, color=NAVY, weight=700, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=12)]
    els += panel(p, "이야기가 여럿 얽힌 긴 글. 소제목을 달기로 했으면 덩이마다 빠짐없이 답니다", "급한 대로 한두 곳에만 달 때. 안 단 곳에 중요한 것이 있으면 안 다느니만 못합니다", "소제목이 없는 덩이와 요약에 빠진 덩이를 찾아 표로 적어 줘. 일부러 뺀 것인지 먼저 물어보고, 내가 답하면 채워 줘")
    els += last(D.band(p, "표시는 ‘여기를 보라’이자 ‘저기는 안 봐도 된다’는 말입니다", 3))
    return D.slide("even", els, D.light_bg(n), "[말할 내용] 돋보이게 하는 일은 공짜가 아니다. 한 곳을 밝히면 옆이 어두워진다.\n[클릭] 처음 표, 1 단순한 글과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Lorch · Lorch(1996) 셋째 실험 — 주제의 전부, 절반, 아무것도 표시하지 않은 글을 견줬다. 표시한 내용은 전부 표시한 글과 절반 표시한 글에서 똑같이 잘 떠올렸다. 표시하지 않은 내용은, 절반 표시한 글에서가 아예 표시하지 않은 글에서보다 못했다. 첫째 실험처럼 짜임이 단순한 글에서는 표시의 효과가 없었다.\n"
        "[주의] 여기서 표시는 소제목 · 미리 알림 · 요약이다. 굵은 글씨를 잰 것이 아니다.\n[우리 판단] 결론 띠의 풀이, 언제 쓰나와 피할 때.\n" + SRC)


@D.add
def bold(n, N):
    p = "bo"; els = D.chrome(n, N, "굵은 글은 한 곳") + [D.H1(p, "굵은 글은 사람들이 물어볼 답에만 칠합니다")] + mock(p, "같은 안내, 굵게 한 곳만 다릅니다(견본 · 가상)")
    els += [hd(p, 304, "여기저기 굵게", RED, rk=1)] + msg(p, 136, 358, 808, 188, "<b>교육생 여러분</b>께서는 <b>4월 12일</b> 오전 <b>9시까지</b> 본관 <b>2층 강의실</b>로 <b>반드시</b> 오시고, <b>늦을 때는 미리</b> 연락 바랍니다.", False, 31, rk=2)
    els += [hd(p, 566, "답만 굵게", GRN, step=1, rk=3)] + msg(p, 136, 620, 808, 188, "교육생 여러분께서는 <b>4월 12일 오전 9시까지 본관 2층 강의실</b>로 오시고, 늦을 때는 미리 연락 바랍니다.", True, 31, step=1, rk=4)
    els.append(T(p, 136, 816, 808, 44, "언제, 어디로. 가장 많이 묻는 말입니다", fs=27, color=SLT, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=5))
    e2 = panel(p, "날짜, 시각, 장소, 금액처럼 찾으러 오는 낱말. 한 문단에 한 곳만 칠합니다", "‘반드시’나 ‘꼭’을 칠할 때. 무엇을 하라는지는 남지 않습니다", "이 글을 읽고 사람들이 물어볼 것을 세 개 적고, 그 답만 굵게 해 줘. 나머지 굵은 글은 모두 풀어 줘. 문장은 고치지 말아 줘")
    for e in e2: e["step"] += 1
    els += e2 + last(D.band(p, "굵은 낱말만 이어 읽어 봅니다. 뜻이 통하면 잘 칠한 것입니다", 4))
    return D.slide("bold", els, D.light_bg(n), "[말할 내용] 위 글의 굵은 낱말만 읽으면 ‘교육생 여러분, 4월 12일, 9시까지, 2층 강의실, 반드시, 늦을 때는 미리’가 된다. 다 중요하다고 하면 아무것도 중요하지 않다.\n[클릭] 처음 여기저기 굵게, 1 답만 굵게, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 「훑는 모양 넷」 — 사람들은 모양이 다른 낱말(굵은 글, 색, 링크)이나 숫자처럼 찾는 것과 닮은 낱말로 눈을 건너뛴다. 이 방법은 중요한 낱말을 잘 골라 돋보이게 했을 때에만 F 모양보다 조금 낫다.\n"
        "[우리 판단] 한 문단에 한 곳, 물어볼 것 세 개. 굵은 글이 많으면 얼마나 나빠지는지 잰 연구는 이번에 초록으로 확인하지 못했다.\n" + SRC)


@D.add
def cut(n, N):
    p = "ct"; els = D.chrome(n, N, "절반으로 줄이기") + [D.H1(p, "꾸미기 전에 먼저 절반으로 줄입니다")] + mock(p, "자랑하는 말투의 글보다 얼마나 쓰기 좋아졌나(1997)")
    for k, (a, v, c) in enumerate([("담백하게", 27, BLU2), ("훑기 좋게", 47, BLU2), ("절반으로", 58, NAVY), ("셋을 함께", 124, ORG)]):
        y = 312 + k * 100; els += bar(p, y, a, f"{v}% 더", int(390 * v / 124), c, 88, delay=round(k * 0.12, 2), rk=1 + k)
    els += msg(p, 136, 730, 808, 122, "교육 진행에 <s>있어서의 원활한 운영을 위하여</s> 도움이 되도록 <b>10분 먼저 와 주십시오</b>", None, 30, step=1, rk=8)
    els += panel(p, "다 쓴 뒤 한 번. 꾸밈말, 되풀이, 누구나 아는 말부터 지웁니다", "근거 법령, 날짜, 금액, 조건. 짧게 하려다 빼면 다시 묻는 전화가 옵니다", "이 글을 절반으로 줄여 줘. 날짜, 시각, 장소, 금액, 근거, 조건은 그대로 두고, 지운 말을 표로 보여 줘. 내가 되살릴 것을 고를게")
    els += last(D.band(p, "줄이고 나면 굵게 칠할 곳도 저절로 줄어듭니다", 3))
    return D.slide("cut", els, D.light_bg(n), "[말할 내용] 굵게 하고 상자를 치기 전에 지울 것부터 찾는다.\n[클릭] 처음 막대, 1 지우는 견본과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹(1997) — 같은 내용을 다섯 가지로 쓴 웹사이트를 견줬다. 자랑하는 말투의 글보다 쓰기 좋은 정도가 담백한 글 27%, 훑기 좋은 글 47%, 절반으로 줄인 글 58%, 셋을 합친 글 124% 높았다. 시간 · 틀린 수 · 기억 · 짜임 알기와 만족을 묶은 점수다.\n"
        "[주의] 웹사이트 하나로 한 오래된 실험이다. 우리 글이 124% 좋아진다는 뜻이 아니다.\n[우리 판단] 지울 것과 남길 것.\n" + SRC)


@D.add
def shape(n, N):
    p = "sh"; els = D.chrome(n, N, "줄글, 목록, 표 고르기") + [D.H1(p, "까닭은 줄글, 나란한 것은 목록, 견줄 것은 표입니다")] + mock(p, "담을 내용에 따라 그릇이 다릅니다(견본 · 가상)")
    els += [T(p, 136, 306, 190, 150, "줄글", fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, anim="fade", rk=1), T(p, 336, 306, 608, 150, "바람이 세면 기체가 밀려 나갑니다.<br>그래서 실습을 미룹니다.", fs=31, color=INK, weight=700, valign="middle", fill=PALE, radius=12, pad=20, lh=1.45, anim="fade", rk=2)]
    els += [T(p, 136, 470, 190, 184, "목록", fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=3), T(p, 336, 470, 608, 184, "· 신분증을 챙긴다<br>· 운동화를 신는다<br>· 모자를 쓴다", fs=31, color=INK, weight=700, valign="middle", fill=SOFT, radius=12, pad=20, lh=1.5, step=1, anim="fade", rk=4)]
    els.append(T(p, 136, 668, 190, 188, "표", fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=12, pad=0, lh=1.0, step=2, anim="fade", rk=5))
    for r, rw in enumerate([("", "1조", "2조"), ("오전", "비행", "이론"), ("오후", "이론", "비행")]):
        for c, v in enumerate(rw): els.append(T(p, 336 + c * 204, 668 + r * 63, 200, 60, v, fs=29, color=WHITE if r == 0 and c else NAVY, weight=800, align="center", valign="middle", fill=GRN if r == 0 and c else WHITE if r == 0 else MINT, radius=6, pad=0, lh=1.0, step=2, anim="fade", rd=0))
    e2 = panel(p, "‘그리고’가 세 번 나오면 목록, 견줄 줄이 둘 이상이면 표로 바꿉니다", "모든 줄에 점을 찍을 때. 까닭과 이어지는 말이 끊겨 뜻을 짐작하게 됩니다", "이 글에서 목록이나 표로 바꿀 곳을 찾아 바꿔 줘. 목록은 같은 말끝으로 맞추고, 차례가 있을 때만 번호를 달아 줘")
    for e in e2: e["step"] += 2
    els += e2 + last(D.band(p, "번호는 차례가 있을 때만. 하나만 고르면 되는 것에 달면 모두 하라는 말이 됩니다", 5))
    return D.slide("shape", els, D.light_bg(n), "[말할 내용] 개조식이라고 모든 줄에 점을 찍으면 까닭이 사라진다. 까닭은 문장으로 쓴다.\n[클릭] 처음 줄글, 1 목록, 2 표, 3 언제 쓰나, 4 시킬 말, 5 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 「목록 쓰기」 — 목록은 줄 길이와 말꼴을 비슷하게 맞추고, 앞에 무슨 목록인지 한 줄을 두고, 차례나 개수가 중요할 때만 번호를 단다. 번호를 달았더니 하나만 고르면 되는 것을 모두 해야 하는 줄 안 사람들이 있었다. 너무 많으면 힘을 잃는다.\n"
        "[우리 판단] 그릇 셋을 가르는 기준, ‘그리고’ 세 번.\n" + SRC)


@D.add
def find(n, N):
    p = "fi"; els = D.chrome(n, N, "요약에 쪽 번호") + [D.H1(p, "긴 문서는 요약 줄마다 본문 자리를 적습니다")] + mock(p, "열 쪽짜리 계획서의 첫 쪽(견본 · 가상)")
    els += [T(p, 136, 306, 808, 62, "결정해 주실 것은 셋입니다", fs=34, color=WHITE, weight=900, valign="middle", fill=NAVY, radius=10, pad=20, lh=1.0, anim="fade", rk=1)]
    for k, (a, b) in enumerate([("교육을 네 기수로 늘립니다", "3쪽"), ("기체 두 대를 더 삽니다", "6쪽"), ("안전 담당을 따로 둡니다", "8쪽")]):
        y = 382 + k * 100; els += [T(p, 136, y, 640, 86, a, fs=34, color=NAVY, weight=800, valign="middle", fill=PALE, radius=10, pad=20, lh=1.0, anim="fade", rk=2 + k * 2), T(p, 786, y, 158, 86, b, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=round(k * 0.1, 2), rk=3 + k * 2)]
    els += [T(p, 136, 694, 808, 156, B("요약 + 소제목 + 찾아가기 표시를 함께 넣자<br><b>큰 뜻을 묻는 물음</b>에 더 잘 답했습니다"), fs=31, color=NAVY, weight=700, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.5, step=1, anim="fade", rk=9)]
    els += panel(p, "다섯 쪽이 넘는 계획서와 보고서. 받는 사람마다 볼 곳이 다를 때 더 좋습니다", "한두 쪽짜리 글. 차례를 넣으면 첫 쪽만 밀려납니다. 고친 뒤에는 쪽 번호를 다시 맞춥니다", "이 문서의 요약을 다섯 줄 안으로 써서 맨 앞에 두고, 줄마다 근거가 있는 쪽 번호를 달아 줘. 번호가 맞는지 다시 세어 줘")
    els += last(D.band(p, "요약만 읽고 덮어도 되고, 궁금하면 그 쪽으로 바로 갑니다", 3))
    return D.slide("find", els, D.light_bg(n), "[말할 내용] 차례는 어디에 있는지만 알려 주고, 쪽 번호 달린 요약은 무슨 말인지까지 알려 준다.\n[클릭] 처음 요약 세 줄, 1 쪽 번호와 연구와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] van der Meij 외(2013) — 요약, 소제목, 찾아가기 표시를 함께 넣은 글(QuikScan)과 넣지 않은 글을 대학생 41명, 58명에게 읽혔다. 넣은 쪽이 더 기억했고, 큰 뜻을 묻는 물음에서 차이가 컸다(d 1.24, 1.27). 셋 가운데 무엇의 힘인지는 나눌 수 없고, 만든 사람들이 직접 한 연구다.\n"
        "[사실 · 초록] Duggan · Payne(2009) — 웹사이트처럼 나눈 글에서 훑기의 이득은 쪽 사이를 얼마나 쉽게 오가느냐에 달려 있었다.\n"
        "[주의] 쪽 번호를 다는 방식은 우리가 종이 문서에 맞춰 바꾼 것이다. 원래 방식은 초록에 자세히 나오지 않는다.\n[우리 판단] 다섯 쪽, 다섯 줄.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "받는 사람이 맨 먼저 찾는 것을 맨 앞에 둡니다")]
    M = [("학교장 보고", NAVY, ["결정해 주실 것 한 줄", "까닭과 숫자 셋", "예산, 일정, 협조"], "배경은 뒤로, 한 장 안에"), ("교육생 안내문", ORG, ["언제, 어디로", "가져올 것", "비가 오거나 늦을 때"], "인사말은 한 줄, 문의는 맨 끝"), ("단톡방 공지", GRN, ["첫 줄에 할 일과 기한", "대상은 둘째 줄", "자세한 것은 붙임으로"], "접혀도 첫 줄은 보이게")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els += [T(p, x + 24, 352 + j * 134, 72, 118, str(j + 1), fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=14, pad=0, lh=1.0, anim="fade", delay=round(0.1 + j * 0.08, 2), rd=0, **o), T(p, x + 106, 352 + j * 134, 423, 118, s, fs=34, color=NAVY, weight=800, valign="middle", fill=PALE, radius=14, pad=20, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o)]
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=28, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "보내기 전에 옆 사람에게 3초만 보여 주고 무엇을 하라는지 묻습니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 같은 교육 이야기라도 받는 사람이 찾는 것이 다르다.\n[클릭] 1 학교장 보고, 2 교육생 안내문, 3 단톡방 공지, 4 결론 띠.\n"
        "[단톡방 공지 견본 — 가상] ‘[4. 9.(금)까지 회신] 드론 실무교육 참석 여부를 답해 주세요. / 대상: 3기 교육생 20명 / 교육: 4. 12.(월) 09:00 본관 2층 강의실 / 준비물과 주차는 붙임 안내문에 있습니다.’\n"
        "[Claude 에게 시킬 말] ‘이 계획서를 학교장 보고, 교육생 안내문, 단톡방 공지 세 가지로 써 줘. 받는 사람이 맨 먼저 찾을 것을 첫 줄에 두고, 없는 날짜와 숫자는 [확인 필요]로 남겨 줘.’\n"
        "[우리 판단] 세 가지의 차례와 3초 시험. 정해진 결재 양식이 있으면 양식 차례를 따르고, 칸마다 첫 줄에 답을 쓴다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "훑는 사람을 놓치게 만드는 여섯 가지입니다")]
    xs = [("인사말로 시작하기", "할 일이 밀려난다", "할 일부터 쓰기"), ("온통 굵게", "볼 곳이 없어진다", "답만 굵게"), ("반만 단 소제목", "안 단 곳을 건너뛴다", "덩이마다 달기"), ("모든 줄에 점 찍기", "까닭이 사라진다", "까닭은 문장으로"), ("재치 있는 제목", "무슨 글인지 모른다", "뻔한 낱말로"), ("안전 수칙 훑게 두기", "한 줄이 빠진다", "소리 내어 읽기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 보낼 글 하나의 맨 윗줄을 할 일로 바꿉니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 지난주에 내가 한 것을 손들게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 글에서 할 일이 몇째 줄에 나오는지, 굵은 글이 몇 곳인지, 소제목 없는 덩이가 있는지 세어 표로 적어 줘. 고치지는 말아 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭. 반만 단 소제목은 1996년 연구, 재치 있는 제목은 닐슨 노먼 그룹의 권고를 바탕으로 적었다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문으로 읽은 것과 초록만 본 것을 나눠 적습니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 열 편 — 웹에서 읽는 법, 글쓰기 실험, F 모양, 훑는 모양 넷, 층 케이크,<br>뒤집은 삼각형, 제목, 덩이 나누기, 목록, 차례(글쓰기 실험과 차례는 일부만)", NAVY), ("연구 초록만", "소제목(1983) · 표시와 기억(1996) · 훑어 읽기(2009 · 2011)<br>요약과 찾아가기 표시(2013) · 소제목과 미리 알림(2013)", "#33527F"),
            ("찾지 못한 것", "우리말 공문서와 안내문을 훑어 읽을 때 잰 연구<br>굵은 글이 몇 곳을 넘으면 나빠지는지", "#7C8AA3"), ("우리가 정한 것", "한 문단에 한 곳, 열다섯 자, 다섯 쪽, 3초 시험<br>견본의 교육, 날짜, 장소, 계획서 내용은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2027. 1. 1. — 연구는 영어 글이 많으니 우리 글로 3초 시험을 해 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] nngroup.com/articles/ 아래 how-users-read-on-the-web · concise-scannable-and-objective-how-to-write-for-the-web · f-shaped-pattern-reading-web-content · text-scanning-patterns-eyetracking · layer-cake-pattern-scanning · inverted-pyramid · headings-pickup-lines · chunking · presenting-bulleted-lists · table-of-contents.\n"
        "[초록 주소] doi.org/10.1111/j.2044-8279.1983.tb02551.x · doi.org/10.1037/0022-0663.88.1.38 · doi.org/10.1037/a0016995 · doi.org/10.1145/1978942.1979114 · doi.org/10.1108/00220411311295333 · doi.org/10.5093/ed2013a11.\n"
        "[더 본 것] Lorch 외(2013) — 소제목과 미리 알리는 문장은 글의 얼개를 적을 때 비슷하게 도왔고, 작은 주제를 기억하는 데에는 소제목이 나았다.\n"
        "[다음에 볼 것] 우리 안내문 하나로 3초 시험을 해 보고 할 일을 맞힌 사람 수를 적어 두기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
