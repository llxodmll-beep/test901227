#!/usr/bin/env python3
# 레퍼런스 078 · 자막과 화면 글 — 2027-01-02 (UI · UX 레퍼런스 교안 29회차 · 갈래 U7 누구나 읽게 2편: 교육 영상)
# 원문 읽음(2027-01-02): W3C 접근성 안내 「Captions/Subtitles」 · 「Transcripts」(일부) · 「Description of Visual Information」(일부) · Gernsbacher(2015) 「Video Captions Benefit Everyone」(본문 앞부분과 맺음) · 닐슨 노먼 그룹 「Video Usability」(일부).
# 초록만: Adesope · Nesbit(2012) · Gerber-Morón · Szarkowska(2018) · Szarkowska · Gerber-Morón(2018 두 편) · Kruger 외(2021) · Szarkowska 외(2024) · Wilson Nettelbeck(2024) · Allen 외(2026).
# 겹침 대조: 032(영상에는 자막 한 줄), 035(영상 목록), 051 · 022(영상 만들기), 069(도는 영상). 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("078", "레퍼런스 078 · 자막과 화면 글 — 안 들리는 자리에서도 통하는 교육 영상",
         "자막을 넣는 까닭 · 소리를 끄면 · 핵심 낱말만 · 소리도 글로 · 두 줄까지 · 말 덩이로 끊기 · 읽을 시간 · 자막 자리 비우기 · 자동 자막 고치기 · 대본 한 장", "레퍼런스 078 · 자막과 화면 글",
         name="화면 만들기 — 교육 영상의 자막과 화면 글 (078)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"; SCN = "#2A3038"
SRC = "[출처] 원문: W3C 접근성 안내 「자막」 · 「대본」 · 「화면 설명」 · Gernsbacher(2015) · 닐슨 노먼 그룹 「영상」. 초록만: Adesope · Nesbit(2012) · Gerber-Morón · Szarkowska(2018) · Szarkowska · Gerber-Morón(2018) · Kruger 외(2021) · Szarkowska 외(2024) · Wilson Nettelbeck(2024) · Allen 외(2026)."
SCOPE = "[확인 범위] 연구는 영어, 폴란드어, 스페인어 자막과 대학생, 일반 시청자를 다뤘다. 우리말 자막이나 소방 교육 영상에서 잰 것이 아니다. 견본의 영상 장면과 말은 모두 가상이다."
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



def scene(p, x, y, w, h, **kw):
    """영상 한 컷 흉내 — 사람과 용기. 도형만 쓴다"""
    o = {**dict(anim="fade", rd=0), **kw}; u = h / 400
    R = lambda a, b, c, d, f, **k: S(p, int(x + a * u), int(y + b * u), int(c * u), int(d * u), f, **{**o, **k})
    m = w / u / 2
    return [S(p, x, y, w, h, SCN, radius=12, **o), R(0, 312, w / u, 88, "#3A424C", shape="rect", radius=0), R(m - 150, 70, 74, 74, "#D8B899", shape="ellipse"), R(m - 176, 150, 126, 176, "#D2691E", radius=int(30 * u)), R(m - 70, 190, 130, 32, "#D2691E", radius=int(14 * u)), R(m + 66, 110, 74, 216, "#C9A227", radius=int(30 * u)), R(m + 84, 84, 38, 34, "#8A94A6", radius=int(6 * u))]


def sub(p, x, y, w, h, t, fs=32, rk=None, c=WHITE, f="#0B0D10", **kw):
    o = {**dict(anim="fade"), **kw}; o.update({"rk": rk} if rk is not None else {"rd": 0})
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=800, align="center", valign="middle", fill=f, radius=6, pad=0, lh=1.35, **o)


def after(els, n=1):
    for e in els: e["step"] += n
    return els


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 078 · 2027. 1. 2.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "소리 없이도<br>통하는 영상", fs=100, color=WHITE, weight=900, lh=1.25, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "교육 영상의<br>자막과 화면 글", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    els += scene(p, 1000, 250, 810, 540, delay=0.2) + [sub(p, 1140, 672, 530, 92, "밸브를 끝까지 엽니다", 46, delay=0.5), T(p, 1390, 820, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o)]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 영상 하나를 소리를 끄고 10초만 틀어 본다. 무엇을 하라는지 아는 사람을 손들게 한다.\n[함께 볼 것] 누구나 쓰기 쉬운 화면은 032, 영상 목록은 035, 영상 만들기는 022와 051.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "안 들리는 자리는 늘 있습니다. 글로 한 번 더 전합니다")]
    G = [("넣기", NAVY, ["혼자 볼 영상에는 자막", "강의 영상에는 핵심 낱말", "경보음도 글로"]), ("읽히게", ORG, ["두 줄까지만", "말 덩이에서 끊기", "읽을 시간 주기"]), ("챙기기", GRN, ["자막 자리 비워 두기", "자동 자막 고치기", "대본 한 장 남기기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "올리기 전에 소리를 끄고 한 번 봅니다. 그래도 통하면 된 것입니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 소리를 끄고 한 번 보는 것이다.\n[클릭] 1 넣기, 2 읽히게, 3 챙기기, 4 결론 띠.\n[우리 판단] 세 묶음과 아홉 가지, 소리 끄고 보기.\n" + SRC)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "자막을 넣는 까닭") + [D.H1(p, "자막은 점수보다 놓치는 사람을 줄이려고 넣습니다")] + mock(p, "자막이 배우는 데 도움이 되나 — 두 연구가 엇갈립니다")
    for k, (y, yr, t, f, c) in enumerate([(310, "2015", "연구 100여 편을 모아 보니<br><b>이해, 집중, 기억에 도움</b>", MINT, GRN), (480, "2026", "강의 녹화를 본 대학생 144명은<br><b>퀴즈 점수가 거의 같았음</b>", SOFT, ORG)]):
        els += [T(p, 136, y, 170, 150, yr, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, anim="fade", rd=0), T(p, 316, y, 628, 150, B(t), fs=32, color=INK, weight=500, valign="middle", fill=f, radius=12, pad=22, lh=1.5, anim="fade", rk=1 + k)]
    els += [T(p, 136, 654, 808, 52, "그래도 넣는 까닭", fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=4)]
    for k, t in enumerate(["잘 안 들리는<br>사람", "시끄러운 차고,<br>뒷자리", "처음 듣는<br>장비 이름"]): els.append(T(p, 136 + k * 273, 716, 262, 138, t, fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.4, step=1, anim="rise", dur=0.4, delay=round(k * 0.1, 2), rk=5 + k))
    els += panel(p, "교육생이 혼자 보는 영상, 누리집에 올리는 영상. 누가 어디서 볼지 모르기 때문입니다", "자막만 믿고 설명을 줄일 때. 자막은 설명을 옮긴 것이지 더 쉬운 설명이 아닙니다", "이 영상 대본을 읽고 소리를 못 듣는 사람이 놓칠 것을 적어 줘. 말, 경보음, 기계 소리로 나눠서 표로 보여 줘")
    els += last(D.band(p, "한 사람이라도 못 들으면 그 안전 수칙은 전해지지 않은 것입니다", 3))
    return D.slide("why", els, D.light_bg(n), "[말할 내용] 자막이 성적을 올린다고 말하지 않는다. 연구가 엇갈린다.\n[클릭] 처음 두 연구, 1 넣는 까닭과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] Gernsbacher(2015) — 100편이 넘는 연구가 자막이 이해, 집중, 기억을 돕는다고 정리했다. 남의 나라 말로 볼 때, 읽기를 배울 때, 잘 안 들리는 사람에게 더 크다고 했다.\n"
        "[사실 · 초록] Allen 외(2026) — 심리학과 학생 144명에게 강의 녹화 12벌을 고친 자막, 안 고친 자동 자막, 자막 없음으로 보여 주고 퀴즈 12번을 냈더니 차이가 아주 작았다. 학생들은 도움이 된다고 믿었다. 연구자들은 배우는 것을 해치지 않고 접근성에 필요하니 자동 자막을 늘 쓰라고 권한다.\n"
        "[우리 판단] 까닭 셋 가운데 차고와 뒷자리는 우리 교육장을 떠올려 적은 것이다.\n" + SRC + "\n" + SCOPE)


@D.add
def mute(n, N):
    p = "mu"; els = D.chrome(n, N, "소리를 끄면") + [D.H1(p, "자막이 있어도 소리를 끄면 보기가 더 힘듭니다")] + mock(p, "자막 달린 영상을 소리 없이 보았더니(168명, 2024)")
    for k, (a, b, c, f) in enumerate([("이해", "줄었다", RED, PINK), ("머리 쓰는 부담", "늘었다", RED, PINK), ("빠져드는 정도", "줄었다", RED, PINK), ("재미", "줄었다", RED, PINK)]):
        y = 312 + k * 100; els += [T(p, 136, y, 500, 88, a, fs=35, color=NAVY, weight=800, valign="middle", fill=PALE, radius=10, pad=22, lh=1.0, anim="fade", delay=round(k * 0.08, 2), rk=1 + k * 2), T(p, 646, y, 298, 88, b, fs=35, color=c, weight=900, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, anim="fade", delay=round(k * 0.08, 2), rk=2 + k * 2)]
    els.append(T(p, 136, 724, 808, 130, "눈이 자막에 오래 머물러<br>그림을 볼 틈이 줄어듭니다", fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.45, step=1, anim="fade", rk=12))
    els += panel(p, "소리를 못 트는 곳에서 볼 영상. 말을 줄이고 그림이 멈춘 틈에 자막을 넣습니다", "강의실에서 소리를 켤 수 있을 때. 자막이 있다고 소리를 끄지 않습니다", "이 영상을 소리 없이 볼 사람을 위해 대본을 줄여 줘. 그림만 봐도 아는 말은 빼고, 꼭 글로 적어야 할 말만 남겨 줘")
    els += last(D.band(p, "소리와 자막은 바꿔 쓰는 것이 아니라 함께 쓰는 것입니다", 3))
    return D.slide("mute", els, D.light_bg(n), "[말할 내용] 지하철에서 소리 없이 영상을 보던 때를 떠올리게 한다. 그림을 자주 놓쳤을 것이다.\n[클릭] 처음 네 줄, 1 까닭과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Szarkowska 외(2024) — 영국 · 호주 영어 화자와 폴란드어 화자 168명에게 영어 영상을 영어 자막과 함께, 소리를 켜고 또 끄고 보여 줬다. 소리가 없을 때 부담이 늘고 이해, 몰입, 재미가 줄었다. 자막에 더 기대어 더 꼼꼼히 읽었다.\n"
        "[우리 판단] 그림을 볼 틈이 줄어든다는 말은 자막을 더 오래 읽는다는 결과를 풀어 쓴 것이다. 언제 쓰나와 피할 때.\n" + SRC)


@D.add
def key(n, N):
    p = "ky"; els = D.chrome(n, N, "핵심 낱말만") + [D.H1(p, "강의 중에 트는 영상에는 핵심 낱말만 띄웁니다")] + mock(p, "같은 장면, 화면 글만 다릅니다(견본 · 가상)")
    els += [hd(p, 302, "말을 그대로", RED, rk=1)] + scene(p, 136, 354, 808, 200) + [sub(p, 150, 482, 780, 64, "이제 밸브를 왼쪽으로 돌려서 끝까지 열어 주시면 됩니다", 29, rk=2)]
    els += [hd(p, 574, "핵심 낱말만", GRN, step=1, rk=3)] + scene(p, 136, 626, 808, 200, step=1) + [sub(p, 340, 742, 400, 76, "왼쪽으로, 끝까지", 42, rk=4, c="#14181D", f=AMB, step=1)]
    els += after(panel(p, "강사가 곁에서 말하거나 소리가 잘 들리는 강의실. 동작 하나에 낱말 두세 개만", "잘 안 들리는 사람이 있거나 혼자 볼 영상. 말을 빠짐없이 옮긴 자막이 따로 있어야 합니다", "이 대본에서 동작마다 화면에 띄울 핵심 낱말을 두세 개씩 뽑아 줘. 방향과 숫자를 먼저 고르고, 몇 초에 띄울지도 적어 줘"))
    els += last(D.band(p, "핵심 낱말은 강의용, 모든 말을 옮긴 자막은 혼자 볼 때용입니다", 4))
    return D.slide("key", els, D.light_bg(n), "[말할 내용] 강사가 읽는 글이 화면에도 그대로 있으면 사람들은 강사가 아니라 글을 본다.\n[클릭] 처음 말을 그대로, 1 핵심 낱말만, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Adesope · Nesbit(2012) — 연구 57건을 모아 보니 말과 글을 함께 준 쪽이 말만 준 쪽보다 잘 배웠다. 잘 모르는 사람, 스스로 멈출 수 없는 자료, 그림이 없는 자료에서 그랬다. 말을 그대로 옮긴 글보다 핵심 낱말만 보여 준 쪽이 더 나았고, 말과 글을 함께 준 이득의 많은 부분이 여기서 나왔다.\n"
        "[우리 판단] 두세 개, 강의용과 혼자 볼 때용을 가르는 것. 여기서 그림이 있는 자료는 이득이 뚜렷하지 않았다는 점을 함께 말한다.\n" + SRC)


@D.add
def sound(n, N):
    p = "so"; els = D.chrome(n, N, "소리도 글로") + [D.H1(p, "뜻이 있는 소리는 말이 아니어도 적습니다")] + mock(p, "소리를 대괄호에 넣었습니다(견본 · 가상)")
    els += scene(p, 136, 306, 808, 300) + [sub(p, 300, 470, 480, 60, "[경보음이 길게 울린다]", 34, rk=1, c=AMB), sub(p, 300, 534, 480, 60, "공기가 얼마 안 남았습니다", 34, rk=2)]
    for k, (a, b, c, f) in enumerate([("적는다", "경보음, 무전 잡음, 문 두드리는 소리", GRN, MINT), ("안 적는다", "배경 음악, 발소리, 바람 소리", RED, PINK)]):
        els += row(p, 626 + k * 116, a, b, c, h=102, wa=200, f=f, rk=4 + k * 2, fs=32, step=1)
    els += panel(p, "소리를 듣고 움직여야 하는 장면. 무슨 소리인지와 무엇을 뜻하는지를 함께 적습니다", "소리가 분위기만 낼 때. 다 적으면 정작 중요한 경보가 묻힙니다", "이 영상에서 들리는 소리를 모두 적고, 듣고 행동해야 하는 것만 골라 대괄호 자막으로 써 줘. 내가 확인하게 몇 초인지도 적어 줘")
    els += last(D.band(p, "경보음을 못 듣는 사람에게는 자막이 경보입니다", 3))
    return D.slide("sound", els, D.light_bg(n), "[말할 내용] 공기호흡기 경보음이 나는 장면을 소리 없이 틀면 왜 나가는지 아무도 모른다.\n[클릭] 처음 견본, 1 적는 소리와 안 적는 소리와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] W3C 접근성 안내 — 자막은 말과, 내용을 아는 데 필요한 말 아닌 소리를 글로 옮긴 것이다. 어떤 소리를 넣을지는 딱 떨어지는 규칙이 없다고 적혀 있다. 배경 음악뿐인 영상은 자막이 필요 없다.\n"
        "[우리 판단] 적는 것과 안 적는 것의 보기, 대괄호. 장면에 따라 발소리도 뜻이 있으면 적는다.\n" + SRC)


@D.add
def two(n, N):
    p = "tw"; els = D.chrome(n, N, "두 줄까지") + [D.H1(p, "자막은 한 번에 두 줄까지만 띄웁니다")] + mock(p, "같은 말을 한 번에, 나눠서(견본 · 가상)")
    els += [hd(p, 302, "세 줄 한꺼번에", RED, rk=1)] + scene(p, 136, 354, 808, 210) + [sub(p, 260, 408, 560, 148, "면체를 턱부터 대고 끈을 당긴 뒤<br>손바닥으로 막고 숨을 들이쉬어<br>새는 곳이 없는지 확인합니다", 32, rk=2)]
    els += [hd(p, 582, "두 번에 나눠", GRN, step=1, rk=3)]
    for k, t in enumerate(["면체를 턱부터 대고<br>끈을 당깁니다", "막고 숨을 들이쉬어<br>새는지 확인합니다"]): els += scene(p, 136 + k * 410, 634, 398, 216, step=1, delay=k * 0.2) + [sub(p, 156 + k * 410, 752, 358, 90, t, 31, rk=4 + k, step=1, delay=k * 0.2 + 0.1)]
    els += after(panel(p, "모든 자막. 길면 줄을 늘리지 말고 다음 장면으로 나눕니다", "두 줄에 맞추려고 글씨를 줄일 때. 뒷자리와 휴대폰에서 안 보입니다", "이 대본을 자막으로 나눠 줘. 한 번에 두 줄까지, 동작 하나에 자막 하나로. 뜻이 달라지는 말은 줄이지 말고 표시해 줘"))
    els += last(D.band(p, "한 번에 한 동작, 두 줄. 그래야 눈이 그림으로 돌아옵니다", 4))
    return D.slide("two", els, D.light_bg(n), "[말할 내용] 세 줄 자막을 읽는 동안 그림에서 무엇을 놓쳤는지 묻는다.\n[클릭] 처음 세 줄, 1 나눈 것, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Szarkowska · Gerber-Morón(2018) — 세 줄 자막은 두 줄보다 머리 쓰는 부담이 컸다. 이해한 정도는 다르지 않았고, 대체로 두 줄을 더 좋아했다.\n"
        "[주의] 세 줄이면 못 알아듣는다는 뜻은 아니다.\n[우리 판단] 동작 하나에 자막 하나, 결론 띠. 면체 순서는 견본이며 실제 순서는 공기호흡기 교안을 따른다.\n" + SRC)


@D.add
def brk(n, N):
    p = "bk"; els = D.chrome(n, N, "말 덩이로 끊기") + [D.H1(p, "줄은 말 덩이가 끝나는 곳에서 바꿉니다")] + mock(p, "줄 바꾸는 자리만 다릅니다(견본 · 가상)")
    for k, (t, bad, good) in enumerate([("꾸미는 말과 그 대상", "예비 용기는 빨간<br>상자에 있습니다", "예비 용기는<br>빨간 상자에 있습니다"), ("숫자와 단위", "압력이 55<br>바 아래면 나옵니다", "압력이 55바 아래면<br>나옵니다"), ]):
        y = 306 + k * 276
        els += [T(p, 136, y, 808, 48, t, fs=29, color=SLT, weight=800, valign="middle", lh=1.0, anim="fade", rk=1 + k * 3), sub(p, 136, y + 56, 398, 150, bad, 34, rk=2 + k * 3), S(p, 136, y + 206, 398, 10, RED, shape="rect", radius=0, rd=0, anim="fade"), sub(p, 546, y + 56, 398, 150, good, 34, rk=3 + k * 3, step=1), S(p, 546, y + 206, 398, 10, GRN, shape="rect", radius=0, rd=0, step=1, anim="fade")]
    els += after(panel(p, "두 줄이 되는 자막 모두. 소리 내어 읽다가 숨 쉬는 곳에서 끊습니다", "줄 길이를 똑같이 맞추려 할 때. 모양은 고르지만 읽다가 걸립니다", "이 자막의 줄을 말 덩이에서 바꿔 줘. 숫자와 단위, 꾸미는 말과 그 대상은 떼지 말고, 한 줄은 열여섯 자 안으로 맞춰 줘"))
    els += last(D.band(p, "첫 줄 끝에서 숨을 쉬어도 어색하지 않으면 잘 끊은 것입니다", 4))
    return D.slide("brk", els, D.light_bg(n), "[말할 내용] 왼쪽을 소리 내어 읽게 한다. 줄 끝에서 멈칫한다.\n[클릭] 처음 잘못 끊은 것, 1 바르게 끊은 것, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Gerber-Morón · Szarkowska(2018) — 영어, 스페인어, 폴란드어를 쓰는 사람과 잘 안 들리는 사람 모두 87명에게 자막 그림 30쌍을 보여 주니 말의 짜임에 맞게 줄을 바꾼 쪽을 골랐다. 좋아하는 쪽을 물은 것이고, 더 잘 이해했는지를 잰 것은 아니다.\n"
        "[우리 판단] 한 줄 열여섯 자, 숨 쉬는 곳. 우리말 자막의 글자 수 공식 기준은 이번에 원문으로 확인하지 못했다(확인 필요: 방송미디어통신위원회 장애인방송 지침).\n[확인 필요] 55바는 공기호흡기 교안의 경보 압력을 빌려 쓴 견본이다.\n" + SRC)


@D.add
def speed(n, N):
    p = "sp"; els = D.chrome(n, N, "읽을 시간 주기") + [D.H1(p, "자막이 너무 빠르면 끝까지 읽지 못합니다")] + mock(p, "영어 자막, 1초에 지나가는 글자 수(2021)")
    for k, (v, t, c) in enumerate([(12, "되읽을 틈이 있다", GRN), (20, "이해가 줄기 시작", ORG), (28, "끝까지 못 읽는 자막이 늘었다", RED)]):
        y = 312 + k * 118; w = int(300 * v / 28)
        els += [T(p, 136, y, 130, 100, f"{v}자", fs=40, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1 + k * 2), S(p, 270, y + 22, w, 56, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.6, delay=round(k * 0.12, 2)), T(p, 590, y, 354, 100, t, fs=29, color=c, weight=800, valign="middle", lh=1.35, anim="fade", delay=round(k * 0.12, 2), rk=2 + k * 2)]
    els += [T(p, 136, 676, 808, 84, "다른 실험에서는 20자까지 대체로 따라왔습니다", fs=31, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=8), T(p, 136, 772, 808, 84, "우리말은 글자가 달라 숫자를 그대로 못 씁니다", fs=31, color=NAVY, weight=700, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade", delay=0.1, rk=9)]
    els += panel(p, "자막을 다 만든 뒤. 처음 보는 사람이 소리 내어 읽는 동안 떠 있으면 됩니다", "말이 빠르다고 자막도 빠르게 넘길 때. 말을 줄이거나 그림을 멈춥니다", "자막마다 떠 있는 시간과 글자 수를 표로 적어 줘. 소리 내어 읽기에 짧은 것을 골라서, 줄일 말과 늘릴 시간을 제안해 줘")
    els += last(D.band(p, "만든 사람은 외우고 있어 빠른 줄 모릅니다. 처음 보는 사람에게 맡깁니다", 3))
    return D.slide("speed", els, D.light_bg(n), "[말할 내용] 자막을 처음 보는 사람에게 소리 내어 읽게 한다. 다 읽기 전에 넘어가면 너무 빠른 것이다.\n[클릭] 처음 세 빠르기, 1 다른 실험과 우리말, 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Kruger 외(2021) — 1초에 12, 20, 28자로 자막을 보여 주니 빨라질수록 이해가 줄고, 끝까지 못 읽은 자막이 늘고, 되읽는 일이 줄었다. 초록에는 빠르기마다 얼마나 줄었는지 숫자가 없어 화면의 말은 방향만 옮긴 것이다.\n"
        "[사실 · 초록] Szarkowska · Gerber-Morón(2018) — 12, 16, 20자를 견준 실험에서는 74명 대부분이 그림도 보면서 잘 따라왔다. 아는 말일 때는 느린 자막을 되읽으며 답답해했다.\n"
        "[사실 · 초록] Wilson Nettelbeck(2024) — 널리 쓰는 자막 규칙은 대체로 실험 근거가 적다고 정리했다.\n"
        "[우리 판단] 소리 내어 읽는 시간을 기준으로 삼자는 것. 우리말 빠르기 기준은 확인하지 못했다.\n" + SRC)


@D.add
def place(n, N):
    p = "pl"; els = D.chrome(n, N, "자막 자리 비우기") + [D.H1(p, "찍을 때부터 화면 아래를 비워 둡니다")] + mock(p, "손이 하는 일을 자막이 가립니다(견본 · 가상)")
    els += [hd(p, 302, "자막이 동작을 가림", RED, rk=1)] + scene(p, 136, 354, 808, 210) + [sub(p, 300, 440, 480, 72, "손잡이를 돌립니다", 38, rk=2)]
    els += [hd(p, 582, "아래 5분의 1은 빈자리", GRN, step=1, rk=3)] + scene(p, 136, 634, 808, 170, step=1) + [S(p, 136, 804, 808, 52, "#0B0D10", shape="rect", radius=6, rd=0, step=1, anim="fade"), sub(p, 300, 804, 480, 52, "손잡이를 돌립니다", 34, rk=4, step=1)]
    els += after(panel(p, "촬영을 나가기 전. 손과 장비가 화면 가운데와 위쪽에 오게 잡습니다", "이미 찍은 영상. 가리는 장면만 자막을 위로 올리거나 영상 아래 빈 띠를 붙입니다", "이 장면표에서 자막이 손이나 장비를 가릴 만한 컷을 골라 줘. 자막을 둘 자리와 다시 찍을지 여부를 컷마다 적어 줘"))
    els += last(D.band(p, "자막은 글자에 띠를 깔아야 밝은 장면에서도 읽힙니다", 4))
    return D.slide("place", els, D.light_bg(n), "[말할 내용] 촬영하는 사람에게 부탁할 것은 하나다. 아래를 비워 달라고 한다.\n[클릭] 처음 가린 장면, 1 비운 장면, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] W3C 접근성 안내 — 웹 영상의 자막은 흔히 검은 상자에 흰 글자로 나온다. 자리와 모양을 바꾸는 기능은 프로그램마다 달라 믿기 어렵다고 적혀 있다.\n"
        "[우리 판단] 아래 5분의 1을 비우자는 것과 나머지 방법은 우리가 정한 것이다. 몇 분의 몇이 맞는지 잰 연구는 찾지 못했다.\n" + SRC)


@D.add
def auto(n, N):
    p = "au"; els = D.chrome(n, N, "자동 자막 고치기") + [D.H1(p, "자동 자막은 숫자와 ‘하지 마세요’부터 고칩니다")] + mock(p, "기계가 받아 적은 말(견본 · 가상)")
    for k, (t, a, b) in enumerate([("하지 말라는 말", "밸브를 닫<span style=\"color:#FFB37A\">으세요</span>", "밸브를 닫<span style=\"color:#8FE0B4\">지 마세요</span>"), ("숫자", "압력 <span style=\"color:#FFB37A\">250</span> 바 확인", "압력 <span style=\"color:#8FE0B4\">55</span> 바 확인"), ("장비 이름", "<span style=\"color:#FFB37A\">명채</span>를 씁니다", "<span style=\"color:#8FE0B4\">면체</span>를 씁니다")]):
        y = 306 + k * 184
        els += [T(p, 136, y, 808, 44, t, fs=29, color=SLT, weight=800, valign="middle", lh=1.0, anim="fade", rk=1 + k * 3), sub(p, 136, y + 50, 376, 112, a, 36, rk=2 + k * 3), T(p, 514, y + 50, 52, 112, "→", fs=38, color=ORG, weight=900, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade"), sub(p, 568, y + 50, 376, 112, b, 36, rk=3 + k * 3, step=1, delay=round(k * 0.1, 2))]
    els += after(panel(p, "자동 자막을 켠 영상 모두. 시간이 없으면 안전에 걸리는 세 가지만이라도 봅니다", "조사와 말버릇까지 다 고치려 할 때. 뜻이 통하면 넘어가고 위험한 곳에 시간을 씁니다", "이 자동 자막과 대본을 한 줄씩 견줘서 숫자, 하지 말라는 말, 장비 이름이 다른 곳만 표로 보여 줘. 고치지는 말아 줘"))
    els += last(D.band(p, "받아 적는 것은 기계가, 안전에 걸린 말은 사람이 봅니다", 4))
    return D.slide("auto", els, D.light_bg(n), "[말할 내용] 첫 줄을 읽어 준다. 몇 글자 차이로 반대 행동이 된다.\n[클릭] 처음 기계가 적은 것, 1 바르게 고친 것, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] W3C 접근성 안내 — 자동 자막은 정확하다고 확인하기 전에는 충분하지 않고, 한 낱말만 빠져도 말과 반대가 될 수 있다. 출발점으로 쓰고 고치라고 한다.\n"
        "[사실 · 초록] Allen 외(2026) — 대학 강의 녹화에서는 자동 자막을 고쳐도 퀴즈 점수가 나아지지 않았다. 다 고치는 데 드는 품이 아까울 수 있다고 했다. 안전 행동을 가르치는 영상을 잰 것은 아니다.\n"
        "[우리 판단] 둘을 합쳐, 모두 고치지 말고 안전에 걸리는 세 가지부터 고치자고 정했다. 견본의 틀린 자막은 지어낸 것이다.\n" + SRC)


@D.add
def script(n, N):
    p = "sc"; els = D.chrome(n, N, "대본 한 장") + [D.H1(p, "대본에는 말과 소리와 화면을 함께 적습니다")] + mock(p, "영상 옆에 붙일 대본(견본 · 가상)")
    rows = [("몇 초", "화면", "말과 소리"), ("0:05", "용기를 세운다", "“압력을 봅니다”"), ("0:12", "바늘이 250", "“250이면 충분합니다”"), ("0:20", "바늘이 내려간다", "[경보음]"), ("0:24", "문으로 나간다", "“바로 나갑니다”")]
    yy = 306
    for r, rw in enumerate(rows):
        h = 72 if r == 0 else 96; xx = 136
        for c, v in enumerate(rw):
            w = [140, 300, 356][c]; els.append(T(p, xx, yy, w, h - 8, v, fs=29 if r == 0 else 31, color=WHITE if r == 0 else NAVY if c == 0 else INK, weight=900 if r == 0 or c == 0 else 700, align="center", valign="middle", fill=NAVY if r == 0 else PALE if c == 0 else MINT if "[" in v else WHITE, radius=6, pad=4, lh=1.25, anim="fade", delay=round(r * 0.06, 2), **({"rd": 0} if r == 0 else {"rk": r * 3 + c}))); xx += w + 6
        yy += h
    els.append(T(p, 136, 774, 808, 82, "영상이 안 열려도 이 한 장으로 가르칠 수 있습니다", fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=20))
    els += panel(p, "오래 쓸 영상, 누리집에 올릴 영상. 나중에 고칠 때도 대본부터 찾게 됩니다", "한 번 틀고 버릴 영상. 핵심 낱말 세 개만 교안 노트에 남깁니다", "이 자막 파일을 몇 초, 화면, 말과 소리 세 칸 표로 바꿔 줘. 화면 칸은 네가 짐작하지 말고 비워 둬. 내가 보고 채울게")
    els += last(D.band(p, "말할 때도 ‘이렇게’ 대신 ‘왼쪽으로 돌립니다’라고 합니다", 3))
    return D.slide("script", els, D.light_bg(n), "[말할 내용] 강의실에서 영상이 안 열린 적이 있는지 묻는다. 그때 무엇으로 가르쳤는지도 묻는다.\n[클릭] 처음 대본 표, 1 쓸모와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 원문] W3C 접근성 안내 — 말과 소리에 화면 설명까지 넣은 대본이 가장 넓은 사람에게 쓰인다. 훈련 영상은 화면에서 벌어지는 일을 강사의 말에 자연스럽게 넣는 방법이 대체로 가장 좋다고 한다. 화면에 뜬 글도 말이나 설명에 들어 있어야 한다.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 — 영상에만 기대지 말고 자막과 대본을 함께 두라고 한다. 영상이 안 열리는 일을 시험에서 여러 번 봤다고 적었다.\n"
        "[우리 판단] 세 칸 표와 결론 띠. 압력 숫자는 견본이다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "누가 어디서 보느냐에 따라 넣는 글이 다릅니다")]
    M = [("강의실에서 틀 때", NAVY, ["소리를 켠다", "핵심 낱말 두세 개", "노트에 말할 것"], "교안에서 영상 위에 글 상자를 얹기"), ("혼자 볼 때", ORG, ["모든 말을 자막으로", "경보음도 글로", "대본 한 장 붙이기"], "누리집, 단톡방으로 보내는 영상"), ("훈련장, 차고에서", GRN, ["큰 글씨 한 줄", "번호 붙인 동작", "소리 없이도 통하게"], "틀어 두는 화면은 074를 함께 보기")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 자주 트는 영상 하나를 소리 끄고 끝까지 봅니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 같은 영상이라도 보는 자리가 다르면 글도 달라진다.\n[클릭] 1 강의실, 2 혼자 볼 때, 3 훈련장, 4 결론 띠.\n"
        "[우리 자료 — 2027. 1. 2. 교안 파일에서 확인] 공기호흡기 교안 V5 는 18쪽과 24쪽에, 드론 교안 V2 는 5, 6, 9쪽 등에 눌러 보는 영상이 있다. 그 영상에 자막이 있는지는 보지 않았다.\n"
        "[TAESTEP 에서] 발표 화면 프로그램에는 자막 파일(SRT, VTT)을 따로 켜는 기능이 없다. 자막을 영상에 입혀 넣거나, 영상 위에 글 상자를 얹고 클릭으로 띄운다.\n"
        "[Claude 에게 시킬 말] ‘이 교안에서 영상이 있는 쪽을 찾아 쪽 번호와 영상 길이, 화면에 글이 있는지를 표로 적어 줘. 고치지는 말아 줘.’\n[우리 판단] 세 자리와 넣을 것.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "자막을 넣고도 못 읽게 만드는 여섯 가지입니다")]
    xs = [("밝은 장면에 흰 글자", "글자가 사라진다", "검은 띠 깔기"), ("줄 늘려 다 넣기", "그림을 못 본다", "다음 자막으로 나누기"), ("자동 자막 그대로", "반대 뜻이 될 수 있다", "숫자와 부정말 보기"), ("움직이는 자막", "눈이 글자만 쫓는다", "그냥 나타나기"), ("경보음 빠뜨리기", "왜 나가는지 모른다", "대괄호로 적기"), ("‘이렇게’로 설명하기", "안 보면 모른다", "방향과 횟수로 말하기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "글자가 튀어 오르고 색이 바뀌는 유행 자막은 우리는 쓰지 않습니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 최근에 본 교육 영상에 있던 것을 손들게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 자막 파일에서 세 줄이 넘는 것, 너무 짧게 떠 있는 것, 숫자와 하지 말라는 말이 든 것을 표로 적어 줘. 고치지는 말아 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭. 낱말마다 튀어 오르는 자막은 짧은 영상에서 흔하지만, 동작을 봐야 하는 교육 영상에는 맞지 않는다고 보았다. 이를 잰 연구는 이번에 찾지 않았다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문으로 읽은 것과 초록만 본 것을 나눠 적습니다")]
    rows = [("원문 읽음", "W3C 접근성 안내의 자막, 대본, 화면 설명 · 자막 연구 100여 편 정리(2015)<br>닐슨 노먼 그룹의 영상(대본, 화면 설명, 정리 글, 영상은 일부만)", NAVY), ("연구 초록만", "핵심 낱말(2012) · 줄 바꿈, 줄 수, 빠르기(2018) · 빠르기(2021)<br>소리 끄기(2024) · 자막 규칙의 근거(2024) · 자동 자막(2026)", "#33527F"),
            ("찾지 못한 것", "우리말 자막의 알맞은 빠르기와 한 줄 글자 수를 잰 연구<br>장애인방송 지침과 한국형 웹 접근성 지침의 자막 조항 원문", "#7C8AA3"), ("우리가 정한 것", "한 줄 열여섯 자, 핵심 낱말 두세 개, 아래 5분의 1 비우기, 소리 끄고 보기<br>견본의 장면과 말, 틀린 자막은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2027. 1. 2. — 숫자보다 처음 보는 사람이 읽어 내는지가 기준입니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] w3.org/WAI/media/av/ 아래 captions · transcripts · description. pmc.ncbi.nlm.nih.gov/articles/PMC5214590. nngroup.com/articles/video-usability.\n"
        "[초록 주소] doi.org/10.1037/a0026147 · doi.org/10.16910/jemr.11.3.2 · doi.org/10.1080/0907676x.2018.1520267 · doi.org/10.1371/journal.pone.0199331 · doi.org/10.1017/s0142716421000503 · doi.org/10.1371/journal.pone.0306251 · doi.org/10.1080/0907676x.2024.2421773 · doi.org/10.1111/bjet.70074.\n"
        "[확인 필요] 누리집에 올리는 영상은 접근성 지침과 장애인 관련 법령의 자막 의무를 담당 부서에 확인한다. 이번에는 조문을 확인하지 않았다.\n"
        "[다음에 볼 것] 자주 트는 영상 하나를 소리 끄고 보고, 놓친 것을 적어 두기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
