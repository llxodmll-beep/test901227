#!/usr/bin/env python3
# 레퍼런스 071 · 현황판 한 화면 — 2026-12-31 (UI · UX 레퍼런스 교안 25회차 · 갈래 U4 현황판과 표 4편: 요약 숫자 · 상황판)
# 원문 읽음(2026-12-31): 닐슨 노먼 그룹 「Dashboards: Making Charts and Graphs Easier to Understand」 · 「Change Blindness in UX」 · 「Indicators, Validations, and Notifications」.
# 초록만: DiVita 외(2004) · Tollner 외(2006) · Mancero 외(2009) · Vallières 외(2012 · 2015) · Cvach(2012) · Ivanković 외(2021, 현황판 158개) · Bach 외(2022, 144개) · Bauch(2026).
# 겹침 대조: 003 · 007 · 013(그래프), 028(명단 표), 024(알림), 048(비교표). 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("071", "레퍼런스 071 · 현황판 한 화면 — 먼저 볼 숫자 셋, 바뀐 것은 놓치지 않게",
         "보는 사람 정하기 · 지켜보는 판과 따져 보는 판 · 큰 숫자 셋 · 견줄 값 · 계기판 대신 막대 · 이상만 색 · 바뀐 것 찾기 · 기록 줄 · 소리 내어 말하기 · 기준 시각", "레퍼런스 071 · 현황판 한 화면",
         name="화면 만들기 — 현황판과 상황판: 먼저 볼 숫자 · 바뀐 것 표시 (071)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: 닐슨 노먼 그룹 「대시보드」 · 「바뀐 것을 못 보는 현상」 · 「표시 · 검사 · 알림」. 초록만: DiVita 외(2004) · Tollner 외(2006) · Mancero 외(2009) · Vallières 외(2012 · 2015) · Cvach(2012) · Ivanković 외(2021) · Bach 외(2022) · Bauch(2026)."
SCOPE = "[확인 범위] 연구는 해군 지휘통제 모의 화면, 영국 철도경찰 상황실, 병원, 코로나19 공개 현황판에서 나온 것이다. 우리 학교나 소방 현장에서 잰 것이 아니다. 견본의 숫자 · 출동대 · 기수는 모두 가상이다."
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


def row(p, y, a, b, c, h=74, wa=250, f=PALE, rk=1, fs=30, **kw):
    """이름 칸 + 내용 칸 한 줄"""
    o = dict(anim="fade"); o.update(kw)
    return [T(p, 136, y, wa, h, a, fs=fs, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.15, rk=rk, **o), T(p, 146 + wa, y, 798 - wa, h, b, fs=fs, color=INK, weight=700, valign="middle", fill=f, radius=12, pad=16, lh=1.3, rk=rk + 1, **o)]


def stat(p, x, y, w, h, name, val, unit, sub="", c=NAVY, f=WHITE, rk=1, vs=80, **kw):
    """요약 숫자 칸 — 이름 · 큰 숫자 · 견줄 값"""
    o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, f, radius=12, stroke=c if f != WHITE else GRY2, sw=3 if f != WHITE else 2, rd=0, **o), T(p, x + 16, y + 12, w - 32, 44, name, fs=28, color=SLT, weight=800, valign="middle", lh=1.0, rk=rk, **o),
            T(p, x + 16, y + 58, w - 32, vs + 16, val + "<span style='font-size:.45em'> " + unit + "</span>", fs=vs, color=c, weight=900, valign="middle", lh=1.0, rk=rk + 1, **o)] + ([T(p, x + 16, y + vs + 78, w - 32, h - vs - 88, sub, fs=26, color=c, weight=700, valign="middle", lh=1.3, rk=rk + 2, **o)] if sub else [])


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade"); els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 071 · 2026. 12. 31.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "현황판과<br>상황판", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "먼저 볼 숫자는 셋,<br>바뀐 것은 놓치지 않게", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    G = "#1B2C4B"
    for k, (a, b, u, c) in enumerate([("신고 뒤", "12", "분", WHITE), ("구조한 사람", "3", "명", WHITE), ("남은 사람", "1", "명", AMB)]):
        x = 1040 + k * 262
        els += [S(p, x, 250, 246, 220, G, radius=12, stroke=AMB if k == 2 else "#33496F", sw=4 if k == 2 else 2, rd=0, delay=0.2 + k * 0.12, **o), T(p, x, 270, 246, 48, a, fs=28, color="#C9D3E6", weight=700, align="center", valign="middle", lh=1.0, rd=0, delay=0.2 + k * 0.12, **o), T(p, x, 326, 246, 124, b + "<span style='font-size:.4em'>" + u + "</span>", fs=100, color=c, weight=900, align="center", valign="middle", lh=1.0, rd=0, delay=0.2 + k * 0.12, **o)]
    for k, (a, b, h) in enumerate([("14:07", "펌프 1  4층 진입", 0), ("14:09", "구조대  1명 구조", 0), ("14:12", "구급 2  현장 도착", 1)]):
        y = 500 + k * 100; els += [S(p, 1040, y, 770, 84, "#E8590C" if h else G, radius=10, rd=0, delay=0.7 + k * 0.12, **o), T(p, 1066, y, 150, 84, a, fs=34, color=WHITE, weight=900, valign="middle", lh=1.0, rd=0, delay=0.7 + k * 0.12, **o), T(p, 1226, y, 570, 84, b + ("  — 방금" if h else ""), fs=34, color=WHITE, weight=700, valign="middle", lh=1.0, rd=0, delay=0.7 + k * 0.12, **o)]
    els.append(T(p, 1390, 910, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 상황판을 보고 있었는데 바뀐 것을 나중에 안 적이 있는지 묻는다.\n[함께 볼 것] 그래프 고르기는 003 · 007 · 013, 명단 표는 028, 화면에 뜨는 알림은 024.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "현황판은 많이 보여 주는 판이 아니라 바로 움직이게 하는 판입니다")]
    G = [("정하기", NAVY, ["보는 사람과 할 일 적기", "한 화면에 다 넣기", "큰 숫자는 셋까지"]), ("읽히게", ORG, ["숫자 옆에 견줄 값", "둥근 계기판 대신 막대", "기준 시각과 뜻 한 줄"]), ("놓치지 않게", GRN, ["이상한 것만 색칠하기", "바뀐 것은 시각과 함께 남기기", "바뀌면 소리 내어 말하기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "먼저 볼 것 셋을 고르지 못했다면 아직 그릴 때가 아닙니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘큰 숫자는 셋까지’다.\n[클릭] 1 정하기, 2 읽히게, 3 놓치지 않게, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것, ‘셋’이라는 수, 제목, 결론 띠. 셋이 가장 좋다고 잰 연구는 이번에 찾지 못했다.\n" + SRC)


@D.add
def who(n, N):
    p = "wh"; els = D.chrome(n, N, "보는 사람 정하기") + [D.H1(p, "누가 보고 무엇을 할 판인지 맨 위에 한 줄로 적습니다")]
    els += [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, "공개 코로나19 현황판 158개를 전문가 17명이 살펴보니", fs=26, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=1)]
    for k in range(158):
        r, c = divmod(k, 32); els.append(S(p, 140 + c * 25, 312 + r * 32, 19, 24, ORG if k < 20 else GRY2, shape="rect", radius=3, rd=0, anim="fade"))
    els += [T(p, 136, 484, 400, 96, "20 <span style='font-size:.5em'>/ 158개</span>", fs=80, color=ORG, weight=900, valign="middle", lh=1.0, anim="fade", rk=2), T(p, 500, 484, 444, 96, "목적과 보는 사람을<br>둘 다 밝힌 현황판", fs=31, color=NAVY, weight=800, valign="middle", lh=1.3, anim="fade", rk=3)]
    els += [hd(p, 604, "× 이름만 있다", RED, step=1, rk=4), T(p, 136, 656, 808, 62, "교육 현황", fs=32, color=INK, weight=700, valign="middle", fill=PINK, radius=10, pad=18, lh=1.0, step=1, anim="fade", rk=5), hd(p, 730, "○ 보는 사람과 할 일", GRN, step=1, rk=6), T(p, 136, 782, 808, 70, "담당 교관이 아침마다 빠진 사람을 찾아 전화하는 판", fs=32, color=INK, weight=800, valign="middle", fill=MINT, radius=10, pad=18, lh=1.0, step=1, anim="fade", rk=7)]
    els += panel(p, "현황판을 새로 만들거나 고치기 전. 이 한 줄에 답하지 못하는 칸은 빼냅니다", "학교장 보고용과 담당자용을 한 판에 섞을 때. 보는 사람이 다르면 판도 나눕니다", "현황판을 만들기 전에 보는 사람, 보는 때, 보고 나서 할 일을 한 줄로 정리해 줘. 지금 있는 칸마다 그 할 일에 쓰이는지 적고, 안 쓰이는 칸은 뺄 후보로 모아 줘")
    els += last(D.band(p, "보고 나서 할 일이 없는 숫자는 현황판이 아니라 붙임에 둡니다", 3))
    return D.slide("who", els, D.light_bg(n), "[말할 내용] 우리 팀 현황판 하나를 떠올리고, 누가 언제 보는지 한 문장으로 말하게 한다.\n[클릭] 처음 158개 조사, 1 나쁜 예와 고친 예 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Ivanković 외(2021) — 53개 나라의 공개 코로나19 현황판 158개를 국제 전문가 17명이 살펴봤다. 주된 목적과 보는 사람을 둘 다 밝힌 것은 20개(12.7%)였다. 바로 행동으로 이어지기 좋다고 평가된 것도 20개(12.7%)인데, 두 20개가 같은 현황판이라는 말은 초록에 없다. 좋은 현황판의 공통점 일곱 가지 가운데 첫째가 보는 사람과 그 사람이 알아야 할 것을 아는 것이었다.\n"
        "[읽는 법] 전문가가 매긴 점수다. 본 사람이 실제로 더 잘 움직였는지를 잰 것이 아니다.\n[계산] 20 ÷ 158 = 12.7%.\n[우리 판단] 고친 예문, 결론 띠.\n" + SRC)


@D.add
def kinds(n, N):
    p = "kd"; els = D.chrome(n, N, "두 가지 판") + [D.H1(p, "지금 지켜보는 판과 나중에 따져 보는 판은 따로 만듭니다")] + mock(p, "무엇이 다른가")
    els += table(p, 136, 306, [178, 315, 315], [66, 108, 108, 108, 108], [["", "지켜보는 판", "따져 보는 판"], ["언제", "일이 벌어지는 동안", "하루 · 한 달에 한 번"], ["보는 시간", "흘끗 보고 바로", "앉아서 견주며"], ["담는 것", "지금 상태와 이상", "흐름과 까닭"], ["우리 것", "상황판 · 비행 통제판", "ICTC · 교육 실적"]], fs=29, rd=1)
    for k, e in enumerate(els[-15:]): e["rk"] = k + 1
    els.append(T(p, 136, 810, 808, 44, "둘 다 한 화면에, 내리지 않고 보이게", fs=29, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=20))
    els += panel(p, "훈련 중에 벽에 띄울 것과 보고에 넣을 것을 함께 부탁받았을 때. 판을 둘로 나눕니다", "지켜보는 판에 걸러 보기 · 단추 · 긴 설명을 넣을 때. 만질 것이 많으면 볼 틈이 없습니다", "이 자료로 화면 두 개를 만들어 줘. 하나는 훈련 중 벽에 띄울 것으로 지금 상태와 이상만, 하나는 끝난 뒤 볼 것으로 흐름과 견주기를 넣어 줘. 둘 다 한 화면에 들어가게 해 줘")
    els += last(D.band(p, "멀리서 흘끗 볼 판인지, 가까이서 따져 볼 판인지부터 정합니다", 3))
    return D.slide("kinds", els, D.light_bg(n), "[말할 내용] 훈련 때 벽에 띄운 화면에서 실제로 본 것이 무엇인지 묻는다.\n[클릭] 처음 표, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 현황판은 한 화면에서 흘끗 보고 바로 움직이게 하는 것이고, 넓게 뒤져 보는 도구가 아니다. 시간이 급한 일을 하는 동안 쓰는 것(운영용)과 견주고 결정할 때 쓰는 것(분석용)으로 나눈다. 두 가지 모두 한 화면에서 한눈에 보여야 한다. 예로 구급 · 소방 출동 상황을 보는 화면을 든다.\n"
        "[우리 판단] ‘지켜보는 판 · 따져 보는 판’이라는 이름, 표의 말, 우리 것 나누기, 결론 띠.\n" + SRC)


@D.add
def three(n, N):
    p = "th"; els = D.chrome(n, N, "먼저 볼 숫자 셋") + [D.H1(p, "큰 숫자는 셋까지만 두고 나머지는 작게 내립니다")] + mock(p, "견본(가상) — 드론 교육 한 기수")
    els += [hd(p, 304, "× 여덟 칸이 똑같이 크다", RED, rk=1)]
    for k, (a, b) in enumerate([("정원", "16"), ("신청", "19"), ("선정", "16"), ("출석", "15"), ("결석", "1"), ("교관", "4"), ("기체", "6"), ("비행", "42")]):
        r, c = divmod(k, 4); x = 136 + c * 204; y = 358 + r * 92
        els += [S(p, x, y, 192, 82, WHITE, radius=8, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, x + 12, y, 76, 82, a, fs=25, color=SLT, weight=700, valign="middle", lh=1.0, rd=0, anim="fade"), T(p, x + 88, y, 92, 82, b, fs=42, color=NAVY, weight=900, align="right", valign="middle", lh=1.0, rd=0, anim="fade")]
    els += [hd(p, 552, "○ 셋은 크게, 다섯은 한 줄로", GRN, step=1, rk=2)]
    els += stat(p, 136, 606, 258, 170, "연락할 사람", "1", "명", c=RED, f=PINK, rk=3, step=1) + stat(p, 411, 606, 258, 170, "출석", "15", "/ 16명", rk=5, step=1, delay=0.08) + stat(p, 686, 606, 258, 170, "비행", "42", "회", rk=7, step=1, delay=0.16)
    els += [T(p, 136, 790, 808, 62, "정원 16 · 신청 19 · 선정 16 · 교관 4 · 기체 6", fs=28, color=SLT, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=6, lh=1.0, step=1, anim="fade", rk=9)]
    els += panel(p, "숫자가 다섯 개를 넘을 때. 오늘 움직이게 하는 숫자 셋을 고르고 자리도 고정합니다", "‘다 중요하다’며 모두 크게 할 때. 크기가 같으면 무엇부터 볼지 보는 사람이 정해야 합니다", "이 숫자 여덟 개 가운데 담당자가 오늘 움직이게 하는 셋을 골라 크게 놓아 줘. 고른 까닭을 한 줄씩 적고, 나머지는 아래에 작은 글씨 한 줄로 모아 줘")
    els += last(D.band(p, "가장 왼쪽 위에 먼저 볼 숫자를 두고, 자리는 바꾸지 않습니다", 3))
    return D.slide("three", els, D.light_bg(n), "[말할 내용] 위쪽 여덟 칸을 3초만 보여 주고 무엇이 기억나는지 묻는다.\n[클릭] 처음 여덟 칸, 1 셋만 키운 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Ivanković 외(2021)의 일곱 공통점 가운데 둘째 — 보여 주는 정보의 종류와 양, 흐름을 조절한다. Bach 외(2022)는 현황판 144개를 살펴 설계 방식을 여덟 묶음으로 정리하면서, 화면 넓이와 담는 정보 사이에서 주고받는 것을 다뤘다.\n"
        "[계산] 선정 16 − 출석 15 = 결석 1 = 연락할 사람 1.\n[확인 필요] ‘셋’이 가장 좋다고 잰 연구는 찾지 못했다. 우리가 정한 수다.\n[우리 판단] 견본, 셋이라는 수, 왼쪽 위 자리, 결론 띠.\n" + SRC)


@D.add
def compare(n, N):
    p = "cp"; els = D.chrome(n, N, "견줄 값") + [D.H1(p, "숫자 옆에는 견줄 값을 하나 붙입니다")] + mock(p, "견본(가상) — 같은 숫자, 다른 뜻")
    els += [hd(p, 304, "× 좋은지 나쁜지 모른다", RED, rk=1)] + stat(p, 136, 358, 808, 164, "이번 기수 수료", "14", "명", rk=2)
    els += [hd(p, 544, "○ 견줄 값이 있다", GRN, step=1, rk=4)]
    for k, (a, b, s, c, f) in enumerate([("목표와", "14", "목표 16명<br>2명 모자람", RED, PINK), ("지난번과", "14", "지난 기수 12명<br>2명 늘어남", GRN, MINT), ("전체와", "14", "16명 가운데<br>88%", NAVY, PALE)]):
        els += stat(p, 136 + k * 275, 598, 258, 254, a, b, "명", s, c, f, rk=5 + k * 3, step=1, delay=round(k * 0.08, 2))
    els += panel(p, "보고서 첫 장과 화면의 큰 숫자마다. 목표 · 지난번 · 전체 가운데 물음에 맞는 하나를 고릅니다", "세 가지를 모두 붙일 때. 같은 14명이 모자라기도, 늘기도 합니다. 유리한 것만 골라 붙이지도 않습니다", "이 숫자들 옆에 견줄 값을 하나씩 붙여 줘. 목표가 있으면 목표, 없으면 지난 기수로 하고, 자료에 없으면 비워 두고 확인 필요라고 적어 줘. 무엇과 견줬는지 꼭 적어 줘")
    els += last(D.band(p, "‘14명’은 숫자이고, ‘목표보다 2명 모자람’이 현황입니다", 3))
    return D.slide("compare", els, D.light_bg(n), "[말할 내용] 수료 14명이 좋은 결과인지 손을 들게 한다. 답이 갈리면 클릭한다.\n[클릭] 처음 숫자 하나, 1 견줄 값 세 가지와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹은 목표값을 함께 긋는 가로 막대(불릿 차트)를 둥근 계기판보다 나은 방법으로 든다. 견줄 값 하나가 좋다고 잰 연구는 아니다.\n"
        "[계산] 16 − 14 = 2명 모자람. 14 − 12 = 2명 늘어남. 14 ÷ 16 = 87.5% → 88%.\n[우리 판단] 견줄 값 세 가지, 하나만 붙이기, 결론 띠.\n" + SRC)


@D.add
def gauge(n, N):
    p = "gg"; els = D.chrome(n, N, "둥근 계기판 대신 막대") + [D.H1(p, "둥근 계기판보다 기준 선이 있는 막대가 견주기 쉽습니다")] + mock(p, "견본(가상) — 배터리 충전 상태")
    els += [T(p, 136, 304, 330, 48, "× 둥근 계기판 셋", fs=30, color=RED, weight=900, valign="middle", lh=1.0, rk=1, anim="fade")]
    svg = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 118' width='400' height='236'><path d='M20 104A80 80 0 0 1 180 104' fill='none' stroke='#D5DCE8' stroke-width='26'/><path d='M20 104A80 80 0 0 1 {x} {y}' fill='none' stroke='#7F95B8' stroke-width='26'/></svg>"
    import math; from urllib.parse import quote
    for k, (a, v) in enumerate([("1번", 72), ("2번", 64), ("3번", 81)]):
        t = math.pi * (1 - v / 100); x = round(100 + 80 * math.cos(t), 1); y = round(104 - 80 * math.sin(t), 1); xx = 136 + k * 275
        els += [S(p, xx, 358, 258, 188, WHITE, radius=12, stroke=GRY2, sw=2, rd=0, anim="fade"), D.I(p, xx + 34, 366, 190, 112, "data:image/svg+xml," + quote(svg.format(x=x, y=y)), alt=a + " 배터리 둥근 계기판 " + str(v) + "%", rd=0, anim="fade", **{"fit": "contain", "radius": 0}), T(p, xx, 484, 258, 54, a + " · " + str(v) + "%", fs=30, color=SLT, weight=800, align="center", valign="middle", lh=1.0, rk=2 + k, anim="fade")]
    els += [T(p, 136, 566, 520, 48, "○ 막대 셋과 이륙 기준 선", fs=30, color=GRN, weight=900, valign="middle", lh=1.0, rk=6, step=1, anim="fade")]
    for k, (a, v) in enumerate([("1번", 72), ("2번", 64), ("3번", 81)]):
        y = 624 + k * 62; low = v < 70
        els += [T(p, 136, y, 90, 50, a, fs=30, color=NAVY, weight=800, valign="middle", lh=1.0, rd=0, step=1, anim="fade"), S(p, 230, y + 6, 560, 38, PALE, shape="rect", radius=4, rd=0, step=1, anim="fade"), S(p, 230, y + 6, int(560 * v / 100), 38, RED if low else BLU2, shape="rect", radius=4, rd=0, step=1, anim="wipe", dur=0.5, delay=round(k * 0.1, 2)), T(p, 804, y, 140, 50, str(v) + "%" + (" ↓" if low else ""), fs=32, color=RED if low else NAVY, weight=900, valign="middle", lh=1.0, rd=0, step=1, anim="fade")]
    els += [S(p, 230 + 392 - 2, 616, 5, 192, INK, shape="rect", radius=0, rd=0, step=1, anim="fade", delay=0.4), T(p, 400, 808, 444, 44, "기준 70%에 못 미친 것은 2번", fs=27, color=INK, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.4, rk=11)]
    els += panel(p, "같은 것을 여러 개 견줄 때. 충전량 · 진행률 · 정원 대비 신청처럼 끝이 정해진 값", "눈금의 끝이 없는데 막대만 그릴 때. 0부터 100까지 어디인지 알 수 있게 바탕 막대를 깝니다", "이 둥근 계기판 그림을 가로 막대로 바꿔 줘. 0에서 100까지 바탕 막대를 깔고 기준값에 세로 선을 하나 그어 줘. 기준에 못 미친 것만 붉게 하고 화살표도 붙여 줘")
    els += last(D.band(p, "길이는 바로 견줄 수 있지만, 각도와 넓이는 어림하기 어렵습니다", 3))
    return D.slide("gauge", els, D.light_bg(n), "[말할 내용] 둥근 계기판 셋 가운데 가장 낮은 것을 글자를 보지 말고 찾게 한다.\n[클릭] 처음 계기판, 1 막대와 기준 선 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 길이와 위치는 빠르고 정확하게 견줄 수 있어 양을 보여 주기에 좋다. 원형 그래프와 둥근 계기판은 넓이와 각도에 기대어 덜 정확하고, 자리도 많이 차지한다. 색은 차례를 나타내지 못하므로 많고 적음을 색으로 나타내지 않는다.\n"
        "[확인 필요] 이륙 기준 70%는 견본의 가상 값이다. 실제 기준은 기체 설명서와 우리 교육 기준을 따른다.\n[검산] 72 · 64 · 81 가운데 70 아래는 64 하나.\n[우리 판단] 견본과 결론 띠.\n" + SRC)


@D.add
def color(n, N):
    p = "cl"; els = D.chrome(n, N, "이상만 색") + [D.H1(p, "괜찮은 것은 색을 빼고 손쓸 것에만 색을 줍니다")] + mock(p, "견본(가상) — 기체 여섯 대")
    U = [("1번", "정상"), ("2번", "정상"), ("3번", "점검"), ("4번", "정상"), ("5번", "정상"), ("6번", "정상")]
    els += [T(p, 136, 304, 396, 48, "× 모두 칠했다", fs=30, color=RED, weight=900, valign="middle", lh=1.0, rk=1, anim="fade"), T(p, 552, 304, 392, 48, "○ 하나만 칠했다", fs=30, color=GRN, weight=900, valign="middle", lh=1.0, rk=2, step=1, anim="fade")]
    for k, (a, b) in enumerate(U):
        bad = b == "점검"; r, c = divmod(k, 2)
        els.append(T(p, 136 + c * 198, 360 + r * 110, 186, 98, a + "<br>" + b, fs=30, color=WHITE, weight=800, align="center", valign="middle", fill="#D9A400" if bad else "#2E9E5B", radius=10, pad=0, lh=1.25, rd=0, anim="fade"))
        els.append(T(p, 552 + c * 198, 360 + r * 110, 186, 98, a + "<br>" + (b if not bad else "! 점검"), fs=30, color=WHITE if bad else SLT, weight=900 if bad else 700, align="center", valign="middle", fill=RED if bad else PALE, radius=10, pad=0, lh=1.25, rd=0, step=1, anim="fade"))
    els += [T(p, 136, 702, 808, 150, "성과표에 신호등 색을 넣은 실험(2026)에서는<br><b>관리자들이 같은 결과를 더 좋게 봤습니다</b>", fs=31, color=INK, weight=600, align="center", valign="middle", fill=SOFT, radius=12, pad=10, lh=1.5, step=1, anim="fade", rk=5)]
    els += panel(p, "상태를 보여 주는 칸마다. 색과 함께 글자나 느낌표를 붙여 색을 못 가려도 알게 합니다", "보고용 성과표에 초록불을 붙일 때. 보기 편해질 뿐 더 정확해지는 것은 아닙니다", "이 현황표에서 정상인 칸은 색을 모두 빼고 회색 글씨로 바꿔 줘. 손을 써야 하는 칸만 붉은 바탕에 느낌표와 할 일을 적어 줘. 노랑과 초록은 쓰지 마")
    els += last(D.band(p, "초록불이 가득한 판에서는 노란불 하나가 묻힙니다", 3))
    return D.slide("color", els, D.light_bg(n), "[말할 내용] 왼쪽 여섯 칸을 2초만 보여 주고 문제 있는 기체 번호를 묻는다.\n[클릭] 처음 모두 칠한 것, 1 하나만 칠한 것 · 실험 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 파란 점 사이의 붉은 점 하나는 바로 눈에 띈다. 색을 가려 보기 어려운 사람이 있어 색은 보조로만 쓰고 모양이나 자리로 먼저 알린다.\n"
        "[사실 · 초록] Bauch(2026, 2026. 12. 23. 발행) — 성과 보고서에 신호등 색을 넣으면 자기가 고른 전략을 좋게 보는 치우침이 줄어드는지 실험했다. 줄지 않았고, 색을 넣은 보고서를 받은 관리자가 오히려 더 좋게 평가하고 더 넓히자고 했다. 뒤이은 실험에서 회색 농도로 바꿔도 그 효과가 남아 신호등 색의 뜻 때문만은 아닌 듯하다.\n"
        "[읽는 법] 전략 평가 실험이고, 아직 다른 연구로 되풀이해 확인된 것은 아니다. 장비 상태 표시와는 다른 일이다.\n[함께 볼 것] 표에서 색 쓰기는 028의 11쪽.\n[우리 판단] 견본, 노랑 · 초록 빼기, 결론 띠.\n" + SRC)


@D.add
def change(n, N):
    p = "cg"; els = D.chrome(n, N, "바뀐 것 찾기") + [D.H1(p, "보고 있어도 바뀐 것을 놓칩니다")] + mock(p, "견본(가상) — 출동대 여덟, 하나가 바뀝니다")
    A = ["펌프 1|4층", "펌프 2|급수", "탱크 1|급수", "구조대|4층", "구급 1|대기", "구급 2|이동 중", "굴절차|전개", "지휘차|정문"]; B = list(A); B[2] = "탱크 1|대기"
    def cells(src, **kw):
        out = []
        for k, v in enumerate(src):
            a, b = v.split("|"); r, c = divmod(k, 4)
            out.append(T(p, 136 + c * 204, 316 + r * 146, 192, 130, a + "<br><b>" + b + "</b>", fs=33, color=NAVY, weight=600, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.4, rd=0, anim="fade", **kw))
        return out
    els += cells(A) + cells(B, step=1, dur=0.5)
    els += [T(p, 136, 612, 808, 64, "바뀐 곳은 어디일까요?", fs=36, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rd=0),
            T(p, 544, 316, 192, 130, "탱크 1<br><b>급수 → 대기</b>", fs=30, color=WHITE, weight=700, align="center", valign="middle", fill=ORG, radius=12, pad=0, lh=1.4, step=2, anim="fade", rk=1),
            T(p, 136, 690, 250, 162, "약 1/3", fs=68, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=2, anim="fade", rk=2), T(p, 396, 690, 548, 162, "해군 지휘 화면을 본뜬 실험에서 여덟 개 가운데 바뀐 것을 <b>두 번 이상 골라야</b> 맞힌 때", fs=31, color=NAVY, weight=600, valign="middle", lh=1.45, step=2, anim="fade", rk=3)]
    pn = panel(p, "여러 사람이 함께 보는 상황판. 눈을 뗀 사이 바뀐 칸은 잠시 색을 남겨 둡니다", "칸이 바뀔 때 아무 표시가 없을 때. 여러 곳을 한꺼번에 번쩍이는 것도 서로를 가립니다", "이 상황판에서 값이 바뀐 칸에 바뀌기 전과 뒤를 함께 적어 줘. 1분 동안 주황 테를 두르고, 누가 확인을 누르면 지워지게 해 줘. 한 번에 한 칸만 움직이게 해 줘")
    for e in pn: e["step"] += 2
    els += pn + last(D.band(p, "바꾼 사람에게는 뻔해도, 보는 사람은 놓칠 수 있습니다", 5))
    return D.slide("change", els, D.light_bg(n), "[말할 내용] 첫 화면을 5초 보게 한 뒤 1번 클릭. 어디가 바뀌었는지 손으로 가리키게 하고 2번 클릭.\n[클릭] 1 화면이 새로 그려지며 하나가 바뀜, 2 답과 실험, 3 언제 쓰나, 4 시킬 말, 5 결론 띠.\n"
        "[사실 · 초록] DiVita 외(2004) — 해군 지휘통제 일을 본뜬 과제에서, 관심 대상이 여덟 개인 화면의 바뀐 것을 맞히는 데 거의 1/3의 시행에서 두 번 이상 골라야 했다. 시행의 15%는 세 번 틀린 뒤 찍는 것과 다르지 않았다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 한 번에 하나만 바꾸기, 함께 바뀌는 것은 한곳에 모으기, 움직임으로 알리되 여럿을 겨루게 하지 않기, 바뀌지 않는 곳을 흐리게 하기를 권한다.\n"
        "[읽는 법] 우리 시연은 실험을 그대로 옮긴 것이 아니다.\n[우리 판단] 견본, 1분, 확인 단추, 결론 띠.\n" + SRC)


@D.add
def log(n, N):
    p = "lg"; els = D.chrome(n, N, "기록 줄") + [D.H1(p, "바뀐 것은 시각과 함께 한 줄씩 남깁니다")] + mock(p, "견본(가상) — 상황판 옆의 기록 줄")
    R = [("14:12", "구급 2", "이동 중 → 현장 도착", 1), ("14:11", "탱크 1", "급수 → 대기", 0), ("14:09", "구조대", "1명 구조", 0), ("14:07", "펌프 1", "4층 진입", 0), ("14:05", "지휘차", "정문에 지휘소", 0)]
    for k, (a, b, c, new) in enumerate(R):
        y = 312 + k * 84; f, kc = (SOFT, ORG) if new else (WHITE, NAVY); o = dict(anim="fade", delay=round(k * 0.06, 2), lh=1.0, valign="middle")
        els += [S(p, 136, y, 808, 74, f, radius=10, stroke=ORG if new else GRY2, sw=3 if new else 2, rd=0, anim="fade", delay=round(k * 0.06, 2)), T(p, 156, y, 130, 74, a, fs=33, color=kc, weight=900, rk=k * 3 + 1, **o), T(p, 296, y, 170, 74, b, fs=32, color=INK, weight=800, rk=k * 3 + 2, **o), T(p, 470, y, 460, 74, c, fs=32, color=INK, weight=600, rk=k * 3 + 3, **o)]
    for k, (a, b) in enumerate([("맨 위가", "가장 새것"), ("한 줄에", "한 가지 변화"), ("지우지 말고", "고친 줄을 더하기")]): els.append(T(p, 136 + k * 273, 744, 261, 108, a + "<br><b>" + b + "</b>", fs=30, color=GRN, weight=600, align="center", valign="middle", fill=MINT, radius=12, pad=4, lh=1.4, step=1, anim="fade", delay=round(k * 0.08, 2), rk=20 + k))
    els += panel(p, "교대하거나 전화를 받느라 자리를 비우는 곳. 돌아와서 기록 줄부터 읽습니다", "기록 창을 하나 더 띄우기만 할 때. 바쁜 일 가운데서는 도움이 안 되거나 오히려 방해가 된 실험도 있습니다", "이 상황 메모를 기록 줄로 바꿔 줘. 한 줄에 시각, 누가, 무엇이 바뀌었는지만 적고 새것을 맨 위에 둬 줘. 시각을 모르면 비워 두고 확인 필요라고 적어 줘")
    els += last(D.band(p, "자리를 비웠던 사람은 화면보다 기록 줄을 먼저 읽게 합니다", 3))
    return D.slide("log", els, D.light_bg(n), "[말할 내용] 5분 자리를 비웠다가 돌아온 사람에게 무엇을 보여 줄지 묻는다.\n[클릭] 처음 기록 다섯 줄, 1 세 가지 약속과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Mancero 외(2009) — 영국 철도경찰 런던 상황실에서, 요원의 주의가 다른 데로 갔다가 돌아와도 바로 볼 수 있는 기록을 읽으면 바뀐 것을 알아차리고 이해하기에 충분했다. 눈에 잘 띄게 꼼꼼히 적은 사건 기록이 따라잡는 도구로 뛰어났다. 그곳 화면은 글자 중심이었고, 연구진은 지도 같은 그림 화면에서는 다를 수 있다고 봤다.\n"
        "[사실 · 초록 — 반대 결과] Vallières 외(2012) — 바뀐 것을 모아 보여 주는 도구가 복잡한 과제 안에서는 도움이 되지 않았고, 일의 결과가 나빠지고 부담도 커졌다. Vallières 외(2015) — 시간 흐름을 보여 주는 창을 더하자 중요한 변화를 더 많이 놓쳤다.\n"
        "[우리 판단] 그래서 새 창을 늘리지 말고 한 줄로 짧게 하자고 정했다. 세 가지 약속과 결론 띠도 우리 판단이다.\n" + SRC)


@D.add
def say(n, N):
    p = "sy"; els = D.chrome(n, N, "소리 내어 말하기") + [D.H1(p, "화면만 고치지 말고 바뀐 것을 소리 내어 말합니다")] + mock(p, "모의 지휘 화면에서 바뀐 것 찾기 — 누가 나았나")
    for k, (a, b, c, w) in enumerate([("말을 나눈 팀", "가장 나았다", GRN, 1), ("말 없는 팀", "그보다 못했다", BLU2, 0), ("혼자", "그보다 못했다", BLU2, 0)]):
        y = 312 + k * 92; els += [T(p, 136, y, 330, 80, a, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, anim="fade", rk=k * 2 + 1), T(p, 478, y, 466, 80, b, fs=33, color=GRN if w else SLT, weight=900 if w else 700, valign="middle", fill=MINT if w else PALE, radius=12, pad=20, lh=1.0, anim="fade", rk=k * 2 + 2)]
    els += [hd(p, 604, "말하는 틀 — 누가 · 무엇이 · 그래서", NAVY, step=1, rk=10)]
    els += msg(p, 136, 658, 808, 92, "“탱크 1, 급수에서 대기로 바뀌었습니다.”", True, 33, step=1, rk=11) + msg(p, 136, 762, 808, 92, "“급수 끊깁니다. 탱크 2 연결하겠습니까?”", True, 33, step=1, delay=0.1, rk=12)
    els += panel(p, "상황판 담당이 칸을 바꿀 때마다. 바꾸면서 말하고, 지휘하는 사람은 짧게 되풀이합니다", "모든 변화를 다 외칠 때. 쓸데없는 알림이 많으면 정작 중요한 것에도 무뎌집니다", "상황판 담당이 바뀐 것을 말하는 대본을 써 줘. 한 번에 두 문장까지, 누가 무엇에서 무엇으로 바뀌었는지와 정할 일을 넣어 줘. 말하지 않아도 되는 변화 목록도 따로 적어 줘")
    els += last(D.band(p, "화면은 보는 사람만 알지만, 말은 듣는 사람 모두가 압니다", 3))
    return D.slide("say", els, D.light_bg(n), "[말할 내용] 훈련 때 상황판이 바뀐 것을 말로 알린 적이 있는지 묻는다.\n[클릭] 처음 견준 결과, 1 말하는 틀과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Tollner 외(2006) — 모의 군 지휘통제 화면에서 기호 6 · 12 · 24 · 48개 가운데 자리가 바뀐 것을 찾게 했다. 말을 나눈 팀이 말을 안 한 팀과 혼자 한 사람보다 나았고 부담도 줄었다. 그래도 놓치는 일이 없어지지는 않았다. 말 없는 팀과 혼자 가운데 어느 쪽이 나았는지는 화면에 따로 견주지 않았다.\n"
        "[사실 · 초록] Cvach(2012) — 병원 감시 장비 경보에 관한 글 72편을 모은 검토. 잦은 거짓 경보와 너무 많은 경보 장비가 직원이 경보에 무뎌지는 문제와 이어진다고 정리했다.\n"
        "[확인 필요] 무전 · 보고 용어는 우리 교재와 표준작전절차를 따른다. 견본 문장은 예시다.\n[우리 판단] 말하는 틀, 결론 띠.\n" + SRC)


@D.add
def stamp(n, N):
    p = "st"; els = D.chrome(n, N, "기준 시각과 뜻") + [D.H1(p, "언제 것인지, 어디서 왔는지, 무슨 뜻인지 적습니다")] + mock(p, "공개 현황판 158개 가운데")
    for k, (v, t, c) in enumerate([(39, "자료 출처가<br>없는 것", RED), (31, "숫자의 뜻을 글로<br>풀어 준 것", GRN)]):
        y = 308 + k * 112; w = int(400 * v / 158)
        els += [T(p, 136, y, 250, 96, t, fs=28, color=NAVY, weight=800, valign="middle", lh=1.3, anim="fade", rk=k * 2 + 1), S(p, 392, y + 22, 400, 52, PALE, shape="rect", radius=4, rd=0, anim="fade"), S(p, 392, y + 22, w, 52, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.5), T(p, 806, y, 138, 96, str(v) + "개", fs=42, color=c, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 2 + 2)]
    o = dict(step=1)
    els += [hd(p, 544, "○ 견본(가상)", GRN, rk=6, **o), S(p, 136, 598, 808, 254, WHITE, radius=12, stroke=GRN, sw=3, rd=0, anim="fade", **o), T(p, 160, 612, 330, 44, "연락할 사람", fs=30, color=SLT, weight=800, valign="middle", lh=1.0, anim="fade", rk=7, **o), T(p, 160, 662, 240, 110, "1<span style='font-size:.45em'> 명</span>", fs=96, color=RED, weight=900, valign="middle", lh=1.0, anim="fade", rk=8, **o),
            T(p, 380, 662, 544, 110, "선정됐는데 출석하지 않았고<br>아직 연락하지 못한 사람", fs=31, color=INK, weight=700, valign="middle", lh=1.4, anim="fade", rk=9, **o), T(p, 160, 784, 760, 54, "1월 6일 09:10 기준 · 출석부에서", fs=28, color=SLT, weight=700, valign="middle", fill=PALE, radius=8, pad=14, lh=1.0, anim="fade", rk=10, **o)]
    els += panel(p, "숫자가 들어가는 모든 판. 저절로 바뀌지 않는 판일수록 기준 시각을 크게 적습니다", "‘실시간’이라고 적어 놓고 손으로 고칠 때. 멈춘 판이 새것처럼 보이면 틀린 결정을 부릅니다", "이 현황판의 숫자마다 기준 시각과 자료가 나온 곳을 작게 적어 줘. 이름만으로 뜻이 갈리는 숫자는 무엇을 센 것인지 한 줄로 풀어 줘. 시각을 모르면 확인 필요라고 적어 줘")
    els += last(D.band(p, "기준 시각이 없는 숫자는 어제 것일 수도 있습니다", 3))
    return D.slide("stamp", els, D.light_bg(n), "[말할 내용] 보고 자료의 숫자가 언제 것이냐는 물음에 답을 못 한 적이 있는지 묻는다.\n[클릭] 처음 조사 결과, 1 견본과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Ivanković 외(2021) — 158개 가운데 39개(24.7%)는 자료 출처를 밝히지 않았고, 자료의 질과 뜻을 글로 설명한 것은 31개(19.6%)였다. 좋은 현황판의 셋째 공통점이 자료 출처와 방법을 분명히 밝히는 것이었다.\n"
        "[계산] 39 ÷ 158 = 24.7%, 31 ÷ 158 = 19.6%.\n[확인 필요] 기준 시각을 적으면 결정이 나아지는지 잰 연구는 이번에 찾지 못했다.\n[함께 볼 것] 058의 13쪽 ‘○월 ○일 화면 기준’.\n[우리 판단] 견본, 결론 띠.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리가 쓰는 판 세 가지를 이렇게 살펴봅니다")]
    M = [("ICTC · 드론 화면", NAVY, ["보는 사람과 할 일 한 줄", "큰 숫자가 셋을 넘는지", "명단을 넣은 날 적기"], "앱은 이번에 고치지 않음. 점검할 것만"), ("훈련 상황판", ORG, ["바뀐 칸은 주황 테", "옆에 기록 줄 다섯 줄", "바꾸면서 소리 내어 말하기"], "종이 · 화이트보드에서도 그대로"), ("보고서 첫 장", GRN, ["숫자 셋과 견줄 값", "초록불 · 빨간불 빼기", "무엇을 센 것인지 한 줄"], "목표가 없으면 확인 필요로 남기기")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 다음 훈련에서 상황판 옆에 기록 줄을 붙입니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 다음 훈련 계획에 상황판 담당과 기록 담당을 한 명씩 적게 한다.\n[클릭] 1 앱 화면, 2 훈련 상황판, 3 보고서 첫 장, 4 결론 띠.\n"
        "[우리 자료] ICTC BOARD 와 DRONE MASTER 의 명단은 암호화되어 있어 이번에 화면의 실제 숫자는 보지 않았다. 앱 화면도 고치지 않았다.\n"
        "[Claude 에게 시킬 말] ‘다음 훈련에 쓸 상황판을 A3 한 장으로 만들어 줘. 위에는 큰 숫자 셋, 가운데는 출동대 여덟 칸, 오른쪽에는 시각 · 누가 · 무엇이 바뀌었는지 적는 기록 줄 열 줄을 둬 줘.’\n[우리 판단] 세 칸의 할 일과 결론 띠.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "보기만 좋고 못 쓰는 현황판의 여섯 가지입니다")]
    xs = [("모든 숫자가 똑같이 크다", "무엇부터 볼지 모른다", "셋만 크게"), ("둥근 계기판 여러 개", "견주기 어렵고 자리만 찬다", "막대와 기준 선"), ("온통 초록불", "이상 하나가 묻힌다", "이상한 것만 색"), ("말없이 바뀌는 칸", "보고 있어도 놓친다", "표시하고 말하기"), ("숫자만 덩그러니", "좋은지 나쁜지 모른다", "견줄 값 하나"), ("언제 것인지 없음", "어제 숫자로 결정한다", "기준 시각과 출처")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 쓰고 있는 현황판에서 아무도 안 보는 칸을 하나 뺍니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 우리 판에 있는 것을 세어 보게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 현황판 사진을 봐 줘. 큰 숫자가 몇 개인지, 견줄 값이 없는 숫자, 기준 시각이 없는 숫자, 색만으로 알리는 칸을 표로 적어 줘. 고치지는 말고 찾기만 해 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭 모두. 유리판 · 빛 번짐 · 네온으로 꾸민 현황판은 우리 앱의 꾸밈 기준에 따라 쓰지 않는다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 세 편 — 현황판의 그래프, 바뀐 것을 못 보는 현상,<br>표시와 알림 고르기", NAVY), ("연구 초록만", "공개 현황판 158개(2021) · 144개(2022) · 신호등 색 실험(2026) · 병원 경보 검토(2012)<br>지휘 화면의 바뀐 것 찾기(2004 · 2006 · 2009 · 2012 · 2015)", "#33527F"),
            ("찾지 못한 것", "큰 숫자는 셋이 가장 좋다는 연구, 기준 시각의 효과를 잰 연구<br>소방 상황판에서 직접 잰 연구", "#7C8AA3"), ("우리가 정한 것", "셋이라는 수, 견줄 값 하나, 주황 테 1분, 기록 줄 세 약속, 말하는 틀<br>견본의 숫자 · 출동대 · 기준값은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 31. — 우리 학교나 소방 현장에서 잰 결과가 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] nngroup.com/articles/dashboards-preattentive · nngroup.com/articles/change-blindness-definition · nngroup.com/articles/indicators-validations-notifications.\n"
        "[초록 주소] doi.org/10.2196/25682 · doi.org/10.1109/tvcg.2022.3209448 · doi.org/10.31083/mrev50286 · doi.org/10.2345/0899-8205-46.4.268 · doi.org/10.1518/hfes.46.2.205.37340 · doi.org/10.1177/154193120605001714 · doi.org/10.1177/1071181312561342 · doi.org/10.1016/j.promfg.2015.07.612 · Mancero 외, ECCE 2009.\n"
        "[다음에 볼 것] 훈련용 상황판 A3 한 장을 실제로 만들어 써 보기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
