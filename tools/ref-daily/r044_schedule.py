#!/usr/bin/env python3
# 레퍼런스 044 · 교육 일정표와 달력 — 2026-12-28 (UI · UX 레퍼런스 교안 17회차 · 갈래 U4 현황판과 표, 사용자 지정)
# 원문 읽음(2026-12-28): KRDS 달력, 닐슨 노먼 그룹 「Date-Input Form Fields」 「Mobile Tables」, 행정업무의 운영 및 혁신에 관한 규정 제7조(시행 2026-10-02), Hund 외(2013 · 저자 원고), Di Bartolomeo 외(2020).
# 초록만: White(1989). 우리 자료: 교안 「2027년도 드론교육훈련 운영계획(안)」 8 · 21 · 39쪽(고치지 않는다).
# 겹침 대조: 명단 · 현황표는 028, 그래프 고르기는 007 · 013, 날짜 세기는 037.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("044", "레퍼런스 044 · 교육 일정표와 달력 — 달력 · 목록 · 가로 막대를 고르는 기준",
         "모양 고르기 · 날짜 찾기는 목록 · 달력을 쓸 때 · 한 해 한 장 · 겹침과 빈자리 · 사흘 시간표 · 조별 순환 · 휴대폰 · 날짜 쓰기 · 바뀐 일정 · 확정과 미정", "레퍼런스 044 · 교육 일정표와 달력",
         name="화면 만들기 — 교육 일정표와 달력 (044)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"; BLU = "#8FA3C2"
SRC = "[출처] 원문 읽음(2026-12-28): KRDS 달력 · 닐슨 노먼 그룹 2건 · 행정업무의 운영 및 혁신에 관한 규정 제7조 · Hund 외(2013) · Di Bartolomeo 외(2020). 초록만: White(1989). 우리 자료: 「2027년도 드론교육훈련 운영계획(안)」 교안 8 · 21 · 39쪽."
SCOPE = "[확인 범위] 연구는 외국의 컴퓨터 화면 실험이고 인쇄물이나 우리 교육생으로 시험하지 않았다. 2027년 기수별 날짜와 시간표는 확정 전이라 견본의 날짜 · 시각은 가상이다."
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



def last(els):
    """휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk = 읽는 차례)"""
    for e in els: e["rk"] = 99
    return els


def later(els):
    for e in els: e["rk"] = 50
    return els


def ck(p, x, y, on=True, c=GRN, **kw):
    """네모 표시 칸"""
    o = dict(rd=0, anim="fade"); o.update(kw)
    return [S(p, x, y, 40, 40, c if on else WHITE, radius=8, stroke=c if on else GRY, sw=3, **o)] + ([T(p, x, y, 40, 40, "✓", fs=28, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, **o)] if on else [])


def tx(p, x, y, w, h, t, fs=26, c=INK, wt=700, **kw):
    o = dict(rd=0, anim="fade", valign="middle", lh=1.4); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, **o)


def fr(p, x, y, w, h, main=False, fill=WHITE, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return S(p, x, y, w, h, fill, radius=14, stroke=NAVY if main else GRY2, sw=3 if main else 2, **o)


def qa(p, x, y, w, h, t, ok=None, fs=30, **kw):
    """문항 칸 — 나쁜 예 붉은 테, 바른 예 초록 테"""
    c = GRY2 if ok is None else (GRN if ok else RED); o = dict(rd=0, anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, WHITE, radius=14, stroke=c, sw=3, **o), T(p, x + 24, y + 6, w - 48, h - 12, t, fs=fs, color=INK, weight=800, valign="middle", lh=1.4, **o)]


def cell(p, x, y, w, h, t, f=WHITE, c=INK, fs=26, wt=800, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=wt, align="center", valign="middle", fill=f, radius=8, pad=2, lh=1.2, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 044 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade"),
           T(p, 110, 214, 900, 270, "교육 일정표와<br>달력", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
           T(p, 110, 560, 860, 130, "달력 · 목록 · 가로 막대 가운데<br>보는 사람에게 맞는 모양을 고릅니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
           T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    for k in range(35):
        r, c = divmod(k, 7); hot = k in (9, 10, 11); d = k
        els.append(T(p, 1080 + c * 105, 250 + r * 112, 95, 100, str(d) if 1 <= d <= 30 else "", rd=0, fs=32, color=WHITE if hot else "#8FA3C2", weight=900 if hot else 600, align="center", valign="middle", fill=ORG if hot else DK, radius=12, pad=0, lh=1.0, anim="fade", delay=round(0.2 + r * 0.06, 2)))
    els.append(T(p, 1080, 180, 725, 50, "11월", fs=34, color="#C9D3E6", weight=800, valign="middle", lh=1.0, rd=0, anim="fade"))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 같은 일정도 학교장은 한 해로, 교육생은 오늘로, 교관은 자기 차례로 본다. 모양을 하나로 고집하지 않는다.\n[함께 볼 것] 명단과 현황표는 028, 그래프 고르기는 007 · 013, ‘며칠 이내’ 날짜 세기는 037.\n[우리 판단] 표지의 달력은 2027년 11월이고 칠한 날은 가상이다.\n" + SRC)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "모양을 고르고, 기간에 맞춰 담고, 바뀌면 알립니다")]
    G = [("모양 고르기", NAVY, ["날짜를 찾으면 목록", "한 달에 여럿이면 달력", "기간을 견주면 가로 막대"]), ("한 장에 담기", ORG, ["한 해 — 겹침과 빈자리", "사흘 — 같은 시간은 같은 높이", "하루 — 전체 표와 내 조"]), ("알리기", GRN, ["요일과 끝나는 시각까지", "바뀐 것은 전과 후로", "확정 · 예정 · 미정을 글로"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "일정표는 보는 사람이 묻는 것 하나에 먼저 답해야 합니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 처음 셋만 기억해도 된다. 날짜를 찾나, 한 달에 여럿인가, 기간을 견주나.\n[클릭] 1 모양, 2 담기, 3 알리기, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것과 결론 띠.\n" + SRC)


@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "모양 고르기") + [D.H1(p, "무엇을 묻는 사람이 보느냐에 따라 모양이 갈립니다")]
    X = [("목록", "언제, 어디로 가나?", "교육생 안내 · 휴대폰 · 행사가 드문 과정", GRN), ("달력", "이번 달에 무슨 날이 있나?", "한 달에 여러 건 · 신청할 날 고르기", NAVY), ("가로 막대", "얼마나 길고, 무엇과 겹치나?", "한 해 계획 · 여러 과정 견주기", ORG)]
    for k, (t, q, w, c) in enumerate(X):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 620, anim="rise", dur=0.45, **o), T(p, x + 28, 262, 497, 72, t, fs=46, color=c, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 4 + 1, **o), S(p, x + 48, 350, 457, 232, PALE, radius=12, rd=0, anim="fade", **o)]
        if k == 0:
            for j, (a, b) in enumerate([("11. 9.(화)", 210), ("11. 10.(수)", 170), ("11. 11.(목)", 190)]): els += [tx(p, x + 70, 368 + j * 68, 170, 58, a, 27, INK, 800, **o), S(p, x + 254, 386 + j * 68, b, 22, GRN, radius=6, rd=0, anim="fade", **o)]
        elif k == 1:
            for j in range(28):
                r, cc = divmod(j, 7); els.append(S(p, x + 66 + cc * 61, 366 + r * 51, 54, 44, ORG if j in (4, 9, 10, 11, 17, 24) else WHITE, radius=6, rd=0, anim="fade", **o))
        else:
            for j, (a, b, cc) in enumerate([(0, 210, BLU), (200, 220, BLU), (130, 60, ORG), (350, 60, ORG)]): els.append(S(p, x + 66 + a, 372 + j * 50, b, 38, cc, radius=6, rd=0, anim="wipe", dur=0.5, **o))
        els += [T(p, x + 20, 598, 513, 100, "“" + q + "”", fs=33, color=NAVY, weight=900, align="center", valign="middle", lh=1.3, anim="fade", rk=k * 4 + 2, **o), T(p, x + 28, 710, 497, 130, w, fs=29, color=INK, weight=600, align="center", valign="middle", lh=1.45, fill=PALE, radius=12, pad=12, anim="fade", rk=k * 4 + 3, **o)]
    els += last(D.band(p, "한 가지로 다 보여 주지 말고, 묻는 것이 다르면 두 장으로 나눕니다", 4))
    return D.slide("choose", els, D.light_bg(n), "[말할 내용] 만들기 전에 보는 사람의 물음을 한 문장으로 적는다. 물음이 정해지면 모양은 거의 정해진다.\n[클릭] 1 목록, 2 달력, 3 가로 막대, 4 결론 띠.\n[Claude 에게 시킬 말] ‘이 일정을 보는 사람이 가장 먼저 물을 것을 적고, 달력 · 목록 · 가로 막대 가운데 하나를 골라 까닭을 말해 줘.’\n"
        "[사실 — KRDS 원문] 달력은 날짜별로 신청하는 서비스가 정기적으로 있거나, 여러 날짜 정보를 견줘 골라야 할 때 쓴다. 정기적으로 바뀌는 정보가 아니거나 한 달에 이벤트가 2개 이하면 쓰지 않는 경우로 든다.\n[우리 판단] 가로 막대의 쓰임과 세 물음으로 묶은 것.\n" + SRC)


@D.add
def lst(n, N):
    p = "ls"; els = D.chrome(n, N, "목록 — 날짜를 찾을 때") + [D.H1(p, "날짜를 찾을 때는 위에서 아래로 읽는 목록이 빨랐습니다")]
    els += mock(p, "견본 — 교육생에게 보내는 일정 (가상)")
    for k, (a, b, c, d) in enumerate([("11. 9.", "화", "1일차 · 기본", "제2캠퍼스 강의실"), ("11. 10.", "수", "2일차 · 정밀", "실내훈련장"), ("11. 11.", "목", "3일차 · 임무", "실외 비행 구역")]):
        y = 318 + k * 176
        els += [fr(p, 136, y, 808, 158, k == 0), T(p, 156, y + 19, 190, 120, f"<b>{a}</b><br>{b}요일", rd=0, fs=33, color=NAVY, weight=600, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.35, anim="fade"), tx(p, 370, y + 16, 550, 60, c, 37, INK, 900), tx(p, 370, y + 80, 550, 56, "09:00 ~ 18:00 · " + d, 28, MUT, 700)]
    els += panel(p, "며칠짜리 과정 안내, 행사가 드문 달, 휴대폰으로 볼 일정. 날짜마다 적을 말이 많을 때.",
                 "빈 날까지 다 늘어놓기. ‘무슨 요일인지’를 찾는 일정에서 요일을 빼기.",
                 "이 일정을 날짜순 목록으로 바꿔 줘. 한 줄에 날짜와 요일, 할 일, 시각, 장소 순서로 넣어 줘.")
    els += D.band(p, "한 달에 한두 번인 교육은 달력보다 목록이 낫습니다", 3)
    return D.slide("list", els, D.light_bg(n), "[말할 내용] 사흘짜리 교육을 달력 한 장에 그리면 서른 칸 가운데 스물일곱 칸이 빈다.\n[클릭] 1 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Hund 외 2013, 저자 원고] 51명이 가상 달력에서 찾기 과제를 했다. 날짜 찾기, 달이 넘어가는 곳, 다음 달 찾기는 목록이 빨랐다. 요일 찾기는 칸 달력이 빨랐지만, 목록에서 요일을 눈에 띄게 하면 차이가 뚜렷하지 않았다. 참가자는 대부분 학생이고 컴퓨터로 했다(터치 화면 없음).\n"
        "[주의] 그 실험의 목록은 ‘모든 날을 늘어놓은 목록’이다. 여기 견본처럼 행사가 있는 날만 적은 목록을 시험한 것은 아니다.\n[사실 — KRDS 원문] 한 달에 이벤트가 2개 이하면 달력을 쓰지 않는 경우로 든다.\n[우리 판단] 견본의 날짜 · 시각 · 장소(가상).\n" + SRC)


@D.add
def month(n, N):
    p = "mo"; els = D.chrome(n, N, "달력 — 한 달에 여러 건일 때") + [D.H1(p, "달력은 칸에 짧은 이름만 넣고, 자세한 것은 목록에 둡니다")]
    els += mock(p, "견본 — 2027년 11월 (일정은 가상)")
    ev = {3: ("접수", "#DCEFE5", GRN), 5: ("마감", RED, WHITE), 9: ("드론", NAVY, WHITE), 10: ("드론", NAVY, WHITE), 11: ("드론", NAVY, WHITE), 17: ("회의", "#DCEFE5", GRN), 24: ("평가", ORG, WHITE)}
    for c, t in enumerate("일월화수목금토"): els.append(tx(p, 136 + c * 116, 306, 112, 40, t, 26, RED if c == 0 else MUT, 800, align="center"))
    for k in range(35):
        r, c = divmod(k, 7); d = k; x = 136 + c * 116; y = 352 + r * 101
        if not 1 <= d <= 30: els.append(S(p, x, y, 112, 97, PALE, radius=8, rd=0, anim="fade")); continue
        els.append(S(p, x, y, 112, 97, WHITE, radius=8, stroke=GRY2, sw=2, rd=0, anim="fade")); els.append(tx(p, x + 8, y + 4, 60, 34, str(d), 24, RED if c == 0 else INK, 700))
        if d in ev: els.append(cell(p, x + 6, y + 44, 100, 46, ev[d][0], ev[d][1], ev[d][2], 26, 900))
    els += panel(p, "한 달에 서너 건이 넘을 때. 요일과 앞뒤 날을 보고 날짜를 골라야 할 때.",
                 "칸에 문장을 넣어 글자를 줄이기. 색만으로 뜻 가르기. 요일 줄을 빼기.",
                 "이 달 일정을 달력으로 그려 줘. 칸에는 두세 글자만 넣고, 시각과 장소는 날짜순 목록으로 아래에 따로 붙여 줘.")
    els += D.band(p, "칸에 안 들어가는 말이 생기면 목록을 함께 붙입니다", 3)
    return D.slide("month", els, D.light_bg(n), "[말할 내용] 칸은 ‘그날 무언가 있다’만 알려 주면 된다. 나머지는 목록의 몫이다.\n[클릭] 1 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 요일 정보를 반드시 넣는다. 날짜의 상태와 뜻을 색으로만 구분하지 않고 굵기 · 밑줄 · 모양 · 표시를 함께 쓴다. 한 날짜에 이벤트가 여럿이면 글이 잘릴 수 있으므로 표나 목록을 따로 주거나 주 · 일 단위로 바꾼다.\n"
        "[초록 — White 1989] 한 주를 가로로 놓은 달력이 세로로 놓은 것보다 빨리 찾혔고, 한 주가 무슨 요일로 시작하는지는 찾는 시간에 영향을 주지 않았다.\n[우리 판단] ‘서너 건’, 칸에 두세 글자, 견본 일정(가상). 요일 배치는 2027년 11월 실제 달력(1일 월요일)이다.\n" + SRC)


@D.add
def year(n, N):
    p = "yr"; els = D.chrome(n, N, "한 해 한 장 — 가로 막대") + [D.H1(p, "한 해 계획은 나란히 놓아야 겹침이 보입니다")]
    x0 = 480; w = 110.8
    els.append(S(p, round(x0 + 4 * w), 244, round(w), 512, PINK, radius=0, shape="rect", rd=0, step=2, anim="fade"))
    for m in range(12): els.append(tx(p, round(x0 + m * w), 244, round(w), 56, f"{m+1}월", 28, MUT, 800, align="center"))
    R = [("소방령 양성과정", [(3, 6)], BLU, 0), ("소방경 양성과정", [(7, 10)], BLU, 0), ("드론 실무교육", [(5, 5), (11, 11)], ORG, 1)]
    for k, (t, ps, c, st) in enumerate(R):
        y = 316 + k * 146; o = dict(step=1) if st else {}
        els += [S(p, 110, y + 134, 1700, 2, GRY2, shape="rect", radius=0, rd=0, anim="fade"), T(p, 110, y, 350, 124, t, fs=34, color=NAVY, weight=900, valign="middle", lh=1.2, anim="fade", rk=k * 3 + 1, **o)]
        for a, b in ps: els.append(T(p, round(x0 + (a - 1) * w) + 4, y + 18, round((b - a + 1) * w) - 8, 88, f"{a}~{b}월" if a != b else ("1기" if a == 5 else "2기"), fs=32, color=WHITE if st else INK, weight=900, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.0, anim="wipe", dur=0.6, rk=k * 3 + 2, **o))
    els += [T(p, 110, 776, 1700, 90, "5월은 소방령 과정과 같은 달 — <b>실제 날짜까지 놓고 시설 · 교관이 겹치는지 확인</b>", fs=33, color=RED, weight=700, align="center", valign="middle", fill=PINK, radius=14, pad=0, lh=1.2, step=2, anim="rise", dur=0.4, rk=20)]
    els += last(D.band(p, "과정마다 한 줄, 달은 같은 자리 — 세로로 훑으면 겹침이 나옵니다", 3))
    return D.slide("year", els, D.light_bg(n), "[말할 내용] 글로 ‘5월, 11월, 3~6월, 7~10월’이라고 읽을 때는 안 보이던 것이 한 줄씩 놓자 보인다.\n[클릭] 1 드론 두 기수, 2 5월 표시, 3 결론 띠.\n[Claude 에게 시킬 말] ‘과정마다 한 줄, 1월부터 12월까지 같은 폭으로 가로 막대를 그려 줘. 같은 달에 둘 이상이면 그 달을 표시하고 무엇이 겹치는지 적어 줘.’\n"
        "[사실 — 우리 자료] 「2027년도 드론교육훈련 운영계획(안)」 교안 8 · 39쪽: 드론 실무교육은 5월 · 11월, 현장지휘관 양성과정은 소방령 3~6월, 소방경 7~10월.\n"
        "[확인 필요] 같은 교안은 양성과정을 ‘피해서 · 겹치지 않게’ 5월 · 11월로 잡았다고 적었는데, 5월은 3~6월 안에 든다. 실제 날짜가 어긋나 안 겹치는 것인지, 시설 · 교관이 달라 괜찮은 것인지는 교안만으로 알 수 없다. 날짜를 확정할 때 확인한다.\n[우리 판단] 달 단위로만 그렸으므로 막대가 겹쳐도 날짜가 겹친다는 뜻은 아니다.\n" + SRC)


@D.add
def clash(n, N):
    p = "cl"; els = D.chrome(n, N, "겹침과 빈자리") + [D.H1(p, "시설마다 한 줄로 놓고, 겹친 칸에 글로 적습니다")]
    els += mock(p, "견본 — 시설별 한 주 (가상)")
    for c, t in enumerate("월화수목금"): els.append(tx(p, 326 + c * 124, 310, 118, 50, t, 29, MUT, 800, align="center"))
    A = [("실내<br>훈련장", ["", "드론", "겹침", "드론", ""]), ("XVR<br>부스", ["지휘", "지휘", "", "", "지휘"]), ("정밀<br>비행장", ["", "드론", "드론", "", ""])]
    F = {"": (WHITE, MUT, "빔"), "드론": (NAVY, WHITE, "드론"), "지휘": (BLU, INK, "지휘"), "겹침": (RED, WHITE, "겹침")}
    for r, (t, cs) in enumerate(A):
        y = 370 + r * 122; els.append(tx(p, 136, y, 180, 112, t, 29, NAVY, 900, lh=1.25))
        for c, v in enumerate(cs):
            f, cc, s = F[v]; els.append(cell(p, 326 + c * 124, y, 118, 112, s, f, cc, 30, 900 if v else 600, **{}))
    els += [fr(p, 136, 748, 808, 104, fill=PINK, step=1), tx(p, 160, 752, 760, 96, "수요일 실내훈련장: 드론 · 구조훈련<br>→ 드론을 월요일 빈자리로 옮길지 정하기", 27, RED, 800, step=1)]
    els += panel(p, "시설과 장비를 여러 부서가 나눠 쓸 때. 협조를 부탁하기 전, 어디가 비었는지 먼저 볼 때.",
                 "겹친 칸을 빨간색으로만 칠하기. 빈칸을 그냥 비워 두어 ‘모름’과 헷갈리게 하기.",
                 "시설마다 한 줄, 요일마다 한 칸으로 표를 만들어 줘. 겹치면 ‘겹침’, 비면 ‘빔’이라고 쓰고 옮길 곳을 제안해 줘.")
    els += D.band(p, "겹침을 보여 줄 때는 옮길 자리도 함께 보여 줍니다", 3)
    return D.slide("clash", els, D.light_bg(n), "[말할 내용] ‘겹칩니다’로 끝나면 회의가 길어진다. 빈자리가 옆에 보이면 바로 정한다.\n[클릭] 1 옮길 곳 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[사실 — KRDS 원문] 날짜와 관련 정보의 뜻을 색으로만 구분하지 않는다.\n[우리 판단] 시설별 표와 ‘빔 · 겹침’ 글, 옮길 자리 제안. 견본의 시설 사용은 모두 가상이고 실제 예약과 다르다.\n[우리 자료] 운영계획 교안은 공동 사용 시설의 일정을 기수 시작 1개월 전에 확정한다고 적었다.\n" + SRC)


@D.add
def days(n, N):
    p = "dy"; els = D.chrome(n, N, "사흘 한 장 — 시간표") + [D.H1(p, "같은 시각은 같은 높이에 두고, 바뀌는 것만 적습니다")]
    els += [D.card(p, 110, 240, 1700, 630, anim="fade"), T(p, 136, 250, 240, 60, "시각은 가상", fs=26, color=MUT, weight=700, valign="middle", lh=1.0, rd=0, anim="fade")]
    y0 = 326; h = 58
    for t in (9, 12, 13, 18): els += [tx(p, 136, y0 + (t - 9) * h - 20, 120, 40, f"{t:02d}:00", 27, MUT, 800, align="right"), S(p, 270, y0 + (t - 9) * h - 1, 1516, 2, GRY2, shape="rect", radius=0, rd=0, anim="fade")]
    els.append(T(p, 276, y0 + 3 * h + 4, 1510, h - 8, "점심 — 사흘 모두 같음", fs=26, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=8, pad=0, lh=1.0, anim="fade", rk=20))
    for k, (a, b, c, f) in enumerate([("1일차 · 기본", "항공법규<br>비상절차", "기체 사전점검<br>모의비행", BLU), ("2일차 · 정밀", "보호망 안<br>장애물 통과", "임무기체<br>영상 조작", "#5F7AA6"), ("3일차 · 임무", "실외 열화상 수색<br>방면 정찰", "정보전달<br>지휘판단", NAVY)]):
        x = 276 + k * 507; o = dict(step=k + 1); cc = INK if k == 0 else WHITE
        els += [T(p, x, 250, 496, 62, a, fs=36, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 4 + 1, **o), T(p, x, y0 + 4, 496, 3 * h - 8, b, fs=33, color=cc, weight=800, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.35, anim="rise", dur=0.4, rk=k * 4 + 2, **o), T(p, x, y0 + 4 * h + 4, 496, 5 * h - 8, c, fs=36, color=cc, weight=800, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.4, anim="rise", dur=0.4, delay=0.1, rk=k * 4 + 3, **o)]
    els += last(D.band(p, "칸의 높이가 곧 시간입니다 — 긴 수업은 길어 보여야 합니다", 4))
    return D.slide("days", els, D.light_bg(n), "[말할 내용] 1시간과 5시간이 같은 크기의 칸이면 어느 쪽이 중심인지 알 수 없다. 사흘 모두 같은 점심은 한 줄로 이어 한 번만 쓴다.\n[클릭] 1 · 2 · 3 하루씩, 4 결론 띠.\n[Claude 에게 시킬 말] ‘날마다 한 칸씩 세우고, 칸 높이를 시간 길이에 맞춰 시간표를 그려 줘. 사흘 모두 같은 것은 가로로 이어 한 번만 써 줘.’\n"
        "[사실 — 우리 자료] 날마다의 과목은 운영계획 교안 8쪽(1일차 기본 · 2일차 정밀 · 3일차 임무 · 지휘)에서 옮겼다.\n[우리 판단] 시각(09 · 12 · 13 · 18시)과 오전 · 오후 나눔은 가상이다. 2027년 시간표는 기수별 교수운영계획에서 정한다고 되어 있다. 높이를 시간에 맞추는 것도 우리 판단이다.\n" + SRC)


@D.add
def groups(n, N):
    p = "gr"; els = D.chrome(n, N, "하루 한 장 — 조별 순환") + [D.H1(p, "조마다 다르면 전체 표와 내 조 목록을 따로 줍니다")]
    J = ["모의 · 정밀비행", "붕괴사고 수색", "심화 전술", "기초 전술"]; C = [PALE, "#DCE5F3", MINT, SOFT]
    els += [D.card(p, 110, 240, 1130, 630, anim="fade"), T(p, 136, 252, 1080, 46, "운영하는 사람 — 전체 표", fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1)]
    for g in range(4): els.append(tx(p, 270 + g * 238, 304, 230, 50, f"{g+1}조", 32, ORG if g == 2 else NAVY, 900, align="center"))
    for t in range(4):
        y = 362 + t * 124; els.append(tx(p, 130, y, 130, 116, f"{t+1}차례", 28, MUT, 800, align="center"))
        for g in range(4): i = (g + t) % 4; els.append(cell(p, 270 + g * 238, y, 230, 116, J[i], C[i], INK, 27, 800))
    els.append(S(p, 742, 300, 238, 560, "none", radius=14, stroke=ORG, sw=6, rd=0, step=1, anim="fade"))
    els += [D.card(p, 1270, 240, 540, 630, step=1, anim="rise", dur=0.45), T(p, 1294, 252, 492, 46, "교육생 — 3조 목록", fs=30, color=ORG, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=30)]
    for t in range(4): els.append(T(p, 1294, 316 + t * 134, 492, 120, f"<b>{t+1}차례</b><br>{J[(2 + t) % 4]}", fs=31, color=NAVY, weight=700, valign="middle", fill=C[(2 + t) % 4], radius=12, pad=24, lh=1.4, step=1, anim="fade", delay=round(0.1 + t * 0.08, 2), rk=31 + t))
    els += last(D.band(p, "교육생에게는 열여섯 칸이 아니라 네 줄만 주면 됩니다", 2))
    return D.slide("groups", els, D.light_bg(n), "[말할 내용] 전체 표는 교관이 빈 곳과 겹침을 볼 때 쓴다. 교육생은 자기 줄만 필요하다.\n[클릭] 1 3조 줄과 목록, 2 결론 띠.\n[Claude 에게 시킬 말] ‘이 순환표를 조별로 나눠 줘. 조마다 네 줄, 차례 · 할 일 · 장소만 넣어 줘. 전체 표와 맞는지 한 번 더 대조해 줘.’\n"
        "[사실 — 우리 자료] 운영계획 교안 21쪽: 16명, 4개 조 × 4명. 시작 과목은 1조 시뮬레이션 · 실내 정밀비행, 2조 실내 붕괴사고 수색, 3조 심화 전술운영론, 4조 기초 전술운영(2026 제2 · 3기 기준).\n"
        "[우리 판단] 둘째 차례부터는 한 칸씩 옮겨 가는 것으로 그린 가상이다. 실제 순환 순서와 2027년 시간표는 확인하지 않았다.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 자료가 화면에 다 들어가지 않으면 사용자가 필요한 것만 골라 보게 하는 방법을 권한다.\n" + SRC)


@D.add
def phone_(n, N):
    p = "ph"; els = D.chrome(n, N, "휴대폰 — 표를 줄이지 않기") + [D.H1(p, "시간표를 줄여 보내지 말고, 세로로 다시 놓습니다")]
    els += mock(p, "견본 — 단톡방으로 받은 일정 (가상)") + [cap(p, 136, 304, 380, "표를 통째로", False), cap(p, 560, 304, 380, "오늘 할 일부터", True, step=1)]
    els += phone(p, 156, 352, 340, 500)
    for r in range(9):
        for c in range(6): els.append(S(p, 178 + c * 50, 440 + r * 28, 44, 20, GRY if r == 0 or c == 0 else GRY2, radius=3, shape="rect", rd=0, anim="fade"))
    els += [tx(p, 176, 710, 300, 90, "글자가 안 보여<br>벌려서 본다", 27, RED, 800, align="center")] + phone(p, 580, 352, 340, 500, step=1)
    els.append(tx(p, 606, 378, 290, 46, "오늘 11. 10.(수)", 29, ORG, 900, step=1))
    for k, (a, b) in enumerate([("09:00", "장애물 통과"), ("12:00", "점심"), ("13:00", "영상 조작"), ("18:00", "마침")]):
        y = 434 + k * 98; els += [S(p, 606, y, 288, 86, SOFT if k == 0 else PALE, radius=10, rd=0, step=1, anim="fade"), tx(p, 620, y + 4, 264, 38, a, 26, ORG if k == 0 else MUT, 800, step=1), tx(p, 620, y + 42, 264, 40, b, 29, INK, 900, step=1)]
    els += panel(p, "교육생 안내는 모두. 단톡방과 문자로 보내는 일정은 처음부터 휴대폰 폭으로 만든다.",
                 "A4 표를 사진으로 찍어 보내기. 휴대폰을 눕혀 보라고 하기. 좌우로 밀어야 끝이 보이는 표.",
                 "이 시간표를 휴대폰 세로 화면용 목록으로 바꿔 줘. 시각은 왼쪽 위, 할 일은 크게, 오늘 것을 맨 위에 둬 줘.")
    els += D.band(p, "휴대폰에서는 옆으로 넓은 표보다 아래로 긴 목록입니다", 3)
    return D.slide("phone", els, D.light_bg(n), "[말할 내용] 보내기 전에 내 휴대폰으로 받아 보고, 손가락으로 벌리지 않고 읽히는지 본다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 확대하지 않고 읽을 수 있어야 하고, 글이 많은 표는 휴대폰 폭에 두 열쯤만 들어갈 수 있다. 휴대폰을 돌려 보게 하는 것은 마지막 방법이다. 표를 꼭 옆으로 밀어야 하면 머리줄과 왼쪽 열을 고정하고 더 있다는 표시를 준다.\n"
        "[사실 — Di Bartolomeo 외 2020 원문] 192명에게 시간 줄 네 모양(가로 · 세로 · 원 · 나선)을 보이고 견준 실험에서, 빨리 찾아야 하는 경우에는 세로 줄을 권했다. 정답률에는 뚜렷한 차이가 없었다. 휴대폰 실험은 아니다.\n[우리 판단] 견본의 구성과 일정(가상).\n" + SRC)


@D.add
def write(n, N):
    p = "wr"; els = D.chrome(n, N, "날짜와 시각 쓰기") + [D.H1(p, "요일과 끝나는 시각까지 적어야 다시 묻지 않습니다")]
    els.append(D.card(p, 110, 240, 1700, 250, anim="fade"))
    for k, (t, s, w, c) in enumerate([("2027. 11. 9.", "연 · 월 · 일 대신 온점", 480, NAVY), ("(화)", "요일", 200, ORG), ("09:00", "24시각제 · 쌍점", 300, NAVY), ("~ 18:00", "끝나는 시각", 330, ORG), ("강의실", "모이는 곳", 250, NAVY)]):
        x = 146 + [0, 490, 700, 1010, 1350][k]; els += [T(p, x, 262, w, 110, t, fs=68 if k < 4 else 60, color=c, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="rise", dur=0.4, delay=round(k * 0.08, 2), rk=k * 2 + 1), S(p, x + 20, 380, w - 40, 5, c, shape="rect", radius=2, rd=0, step=1, anim="wipe", delay=round(k * 0.08, 2)), T(p, x - 5, 394, w + 10, 70, s, fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.2, step=1, anim="fade", delay=round(k * 0.08, 2), rk=k * 2 + 2)]
    for k, (a, b) in enumerate([("11/9 9시", "2027. 11. 9.(화) 09:00"), ("5시까지", "17:00까지"), ("다음 주 화요일", "11. 9.(화)"), ("3일간", "11. 9.(화) ~ 11. 11.(목), 3일")]):
        r, c = divmod(k, 2); x = 110 + c * 860; y = 516 + r * 178; o = dict(step=2, delay=round(k * 0.08, 2))
        els += [D.card(p, x, y, 840, 160, anim="rise", dur=0.4, **o), T(p, x + 26, y + 10, 790, 56, "× " + a, fs=30, color=RED, weight=800, valign="middle", lh=1.0, anim="fade", rk=20 + k * 2, **o), T(p, x + 26, y + 74, 790, 72, "○ " + b, fs=38, color=GRN, weight=900, valign="middle", lh=1.0, anim="fade", rk=21 + k * 2, **o)]
    els += last(D.band(p, "요일을 적으면 날짜를 잘못 쓴 것도 바로 드러납니다", 3))
    return D.slide("write", els, D.light_bg(n), "[말할 내용] ‘5시’는 새벽인지 오후인지, ‘다음 주’는 언제 읽느냐에 따라 달라진다.\n[클릭] 1 갖춘 모양, 2 고친 예 넷, 3 결론 띠.\n[Claude 에게 시킬 말] ‘이 일정의 날짜마다 요일이 맞는지 확인하고, 날짜는 온점, 시각은 24시각제와 쌍점으로 맞춰 줘. 끝나는 시각이 없는 것은 표시해 줘.’\n"
        "[사실 — 행정업무의 운영 및 혁신에 관한 규정 제7조 제5항, 시행 2026-10-02 판 원문] 문서의 날짜는 숫자로 쓰고 연 · 월 · 일 글자 대신 온점을 찍는다. 시 · 분은 24시각제 숫자로 쓰고 글자 대신 쌍점으로 나눈다. 특별한 사유가 있으면 다르게 쓸 수 있다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 10/11 처럼 빗금으로 쓴 날짜는 나라에 따라 다르게 읽힐 수 있다(외국 이용자 기준).\n[우리 판단] 요일 · 끝나는 시각 · 장소를 함께 적는 것. 규정이 요일을 적으라고 한 것은 아니다.\n[검산] 2027. 11. 9. 는 화요일, 11. 11. 은 목요일이다.\n" + SRC)


@D.add
def change(n, N):
    p = "cg"; els = D.chrome(n, N, "바뀐 일정 알리기") + [D.H1(p, "새 표만 다시 보내지 말고, 바뀐 것을 전과 후로 씁니다")]
    els += mock(p, "견본 — 단톡방 알림 (가상)") + [cap(p, 136, 304, 808, "무엇이 바뀌었는지 찾아야 한다", False), fr(p, 136, 348, 808, 84), tx(p, 160, 348, 760, 84, "일정이 일부 변경되었습니다. 붙임 참고 바랍니다.", 29, MUT, 700)]
    els += [cap(p, 136, 448, 808, "바뀐 것 · 그대로인 것 · 할 일", True, step=1), fr(p, 136, 494, 808, 360, True, step=1), tx(p, 160, 504, 760, 54, "[변경] 2일차 11. 10.(수) 장소", 32, NAVY, 900, step=1)]
    els += [cell(p, 160, 568, 330, 96, "전: 실외 비행 구역", PALE, MUT, 30, 700, step=1), S(p, 502, 596, 52, 40, ORG, shape="arrow", radius=0, rd=0, step=1, anim="fade"), cell(p, 566, 568, 354, 96, "후: 실내훈련장", ORG, WHITE, 34, 900, step=1)]
    els += [tx(p, 160, 676, 760, 50, "까닭: 강풍 예보", 28, INK, 700, step=1), tx(p, 160, 726, 760, 50, "그대로: 09:00 ~ 18:00, 1 · 3일차", 28, INK, 700, step=1), tx(p, 160, 782, 760, 56, "→ 확인하신 분은 11. 9.(화) 18:00까지 답장", 28, ORG, 900, step=1)]
    els += panel(p, "날짜 · 시각 · 장소 · 준비물이 바뀔 때마다. 표에도 바뀐 칸에 ‘변경’이라고 적는다.",
                 "새 파일만 올리기. 앞서 보낸 표를 그대로 두기. 여러 번 바뀐 것을 한 번에 하나씩 흘리기.",
                 "앞 일정과 새 일정을 견줘 바뀐 것만 전과 후로 적어 줘. 그대로인 것도 한 줄로 적고, 확인 답장 기한을 넣어 줘.")
    els += D.band(p, "‘그대로인 것’까지 적어야 나머지를 다시 확인하지 않습니다", 3)
    return D.slide("change", els, D.light_bg(n), "[말할 내용] 받는 사람은 앞 표와 새 표를 나란히 놓고 보지 않는다. 다른 곳을 대신 찾아 준다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[확인 필요] 일정 변경을 전과 후로 적는 것이 더 낫다는 실험은 찾지 못했다. 이 장은 우리 판단이다.\n[우리 판단] 네 가지(바뀐 것 · 까닭 · 그대로인 것 · 할 일)와 견본. 색이나 취소선은 문자 · 단톡방에서 안 보일 수 있어 ‘전: / 후:’라고 글로 쓴다.\n[함께 볼 것] 알림의 세기 고르기는 024, 접수 · 취소 안내는 042.\n" + SCOPE)


@D.add
def status(n, N):
    p = "st"; els = D.chrome(n, N, "확정 · 예정 · 미정") + [D.H1(p, "아직 안 정한 날짜는 안 정했다고 보이게 합니다")]
    for k, (t, a, b, f, c, st) in enumerate([("확정", "11. 9.(화) ~ 11. 11.(목)", "결재가 끝난 날짜 — 바뀌면 따로 알림", NAVY, WHITE, NAVY), ("예정", "11월 둘째 주", "협의 중 — 언제 확정되는지 함께 적기", WHITE, NAVY, NAVY), ("미정", "날짜 미정", "정할 사람과 정할 날을 적기", PALE, MUT, GRY)]):
        y = 244 + k * 172; o = dict(step=k + 1)
        els += [D.card(p, 110, y, 1700, 156, anim="rise", dur=0.45, **o), T(p, 134, y + 38, 190, 80, t, fs=40, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 1, **o), S(p, 350, y + 28, 640, 100, f, radius=14, stroke=st, sw=5, rd=0, anim="wipe", dur=0.5, **o), T(p, 350, y + 28, 640, 100, a, fs=38, color=c, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=0.2, rk=k * 3 + 2, **o), T(p, 1030, y + 28, 750, 100, b, fs=32, color=INK, weight=700, valign="middle", lh=1.3, anim="fade", rk=k * 3 + 3, **o)]
    els += [T(p, 110, 768, 1700, 96, "미정을 빈칸으로 두면 ‘일정 없음’으로 읽힙니다", fs=34, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=14, pad=0, lh=1.2, step=4, anim="rise", dur=0.4, rk=20)]
    els += last(D.band(p, "채운 막대 · 빈 막대 · 글자 — 색을 못 봐도 갈라집니다", 5))
    return D.slide("status", els, D.light_bg(n), "[말할 내용] 예정을 확정처럼 그리면 그 날짜로 다른 부서가 움직인다. 모양부터 다르게 한다.\n[클릭] 1 확정, 2 예정, 3 미정, 4 빈칸의 뜻, 5 결론 띠.\n[Claude 에게 시킬 말] ‘일정마다 확정 · 예정 · 미정을 붙여 줘. 근거가 없으면 확정으로 쓰지 말고, 미정은 정할 사람과 날짜 칸을 비워서 표시해 줘.’\n"
        "[사실 — KRDS 원문] 날짜의 여러 상태는 글자색 · 배경색으로만 가르지 않고 굵기 · 모양 · 표시를 함께 쓰고, 같은 뜻은 어디서나 같은 모양으로 쓴다.\n[우리 판단] 세 상태의 이름과 모양, 견본 날짜(가상).\n[우리 자료] 운영계획 교안은 2027년 세부 일자를 ‘확인 필요’로 두었다. 지금 11월은 ‘예정’으로 그리는 것이 맞다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 드론교육에 옮기는 법") + [D.H1(p, "원본은 한 장, 보는 사람에 따라 모양은 네 가지입니다")]
    for x, w, t in [(110, 330, "보는 사람"), (456, 470, "먼저 묻는 것"), (942, 380, "모양"), (1338, 472, "꼭 넣을 것")]: els.append(tx(p, x, 238, w, 50, t, 28, MUT, 800, align="center"))
    for k, (a, b, c, d) in enumerate([("학교장", "언제, 무엇과 겹치나", "한 해 가로 막대", "과정마다 한 줄 · 확정 여부"), ("교육생", "내일 어디로 가나", "휴대폰 목록", "요일 · 시각 · 장소 · 준비물"), ("교관", "내 차례는 언제인가", "순환표 + 내 줄", "차례 · 과목 · 장소"), ("협조 부서", "우리 시설을 언제 쓰나", "시설별 한 주 표", "겹침 · 빔 · 답할 기한")]):
        y = 296 + k * 118; o = dict(step=1, delay=round(k * 0.1, 2))
        els += [T(p, 110, y, 330, 104, a, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=14, pad=0, lh=1.0, anim="rise", dur=0.4, rk=k * 4 + 1, **o), T(p, 456, y, 470, 104, b, fs=32, color=INK, weight=700, align="center", valign="middle", fill=WHITE, radius=14, pad=6, lh=1.2, anim="fade", rk=k * 4 + 2, **o), T(p, 942, y, 380, 104, c, fs=34, color=ORG, weight=900, align="center", valign="middle", fill=SOFT, radius=14, pad=6, lh=1.2, anim="fade", rk=k * 4 + 3, **o), T(p, 1338, y, 472, 104, d, fs=29, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=14, pad=6, lh=1.3, anim="fade", rk=k * 4 + 4, **o)]
    els += [T(p, 110, 776, 1700, 92, "원본 엑셀 한 장: 날짜 · 요일 · 시작 · 끝 · 과목 · 조 · 장소 · 교관 · 상태", fs=33, color=WHITE, weight=800, align="center", valign="middle", fill="#5F7AA6", radius=14, pad=0, lh=1.2, step=2, anim="rise", dur=0.4, rk=30)]
    els += last(D.band(p, "고칠 때는 원본만 고치고, 네 가지를 다시 뽑습니다", 3))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 네 장을 따로 손으로 고치면 반드시 어긋난다. 엑셀 한 장이 바탕이다.\n[클릭] 1 네 가지, 2 원본 칸, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 한 번에] ‘첨부한 엑셀이 원본이야. ① 학교장 보고용 한 해 가로 막대 ② 교육생용 휴대폰 목록 ③ 교관용 순환표와 교관별 줄 ④ 시설별 한 주 표를 만들어 줘. 네 가지의 날짜와 장소가 원본과 같은지 대조하고, 겹치는 것과 빈칸은 따로 적어 줘.’\n"
        "[우리 판단] 네 가지로 나눈 것과 아홉 칸. 교관 이름과 연락처가 든 원본은 공개된 곳에 올리지 않고, 교육생용에서는 뺀다.\n[확인 필요] 2027년 기수별 날짜는 12월 중 교육기획과와 확정한다고 되어 있다(운영계획 교안 39쪽). 확정되면 이 네 가지를 실제 날짜로 만든다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dt"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "일정표를 다시 묻게 만드는 여섯 가지입니다")]
    xs = [("사흘 일정을 달력에", "빈칸이 대부분이다", "날짜순 목록 세 줄"), ("A4 표를 사진으로", "휴대폰에서 안 읽힌다", "세로 목록으로 다시"), ("색으로만 구분", "흑백 인쇄에서 사라진다", "칸에 글자를 함께"), ("요일 없는 날짜", "틀려도 모른다", "11. 9.(화)"), ("새 표만 다시 보내기", "바뀐 곳을 못 찾는다", "전과 후 한 줄"), ("미정을 빈칸으로", "일정이 없는 줄 안다", "‘미정’과 정할 날")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "보내기 전에, 내 휴대폰으로 받아서 한 번 읽어 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 최근에 보낸 일정 안내 하나를 꺼내 여섯 가지를 대 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[Claude 에게 시킬 말 — 점검] ‘이 일정 안내를 점검해 줘. 요일이 틀린 날짜, 끝나는 시각이 없는 일정, 색으로만 구분한 칸, 빈칸의 뜻이 모호한 곳을 표로 알려 줘.’\n[우리 판단] 여섯 가지를 고른 것. 근거는 앞의 각 장에 있다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "정부 디자인 기준(KRDS) 달력 · 행정업무의 운영 및 혁신에 관한 규정 제7조(시행 2026. 10. 2.)<br>닐슨 노먼 그룹 2건(날짜 입력 · 휴대폰 표)", NAVY), ("연구", "달력과 목록 견주기 51명(2013, 저자 원고) · 시간 줄 네 모양 192명(2020) — 원문 읽음<br>한 주를 가로로 놓은 달력(1989) — 초록만", NAVY),
            ("우리 자료", "「2027년도 드론교육훈련 운영계획(안)」 교안 8 · 21 · 39쪽<br>2027년 기수별 날짜와 시간표는 확정 전", "#7C8AA3"), ("우리가 정한 것", "견본의 날짜 · 시각 · 시설 사용(모두 가상) · 네 가지 모양 · 바뀐 일정 쓰는 법<br>바뀐 일정을 전과 후로 쓰는 효과는 실험을 찾지 못함", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 2027년 날짜가 확정되면 6 · 14쪽을 다시 맞춥니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] krds.go.kr/html/site/component/component_04_03.html · law.go.kr/법령/행정업무의 운영 및 혁신에 관한 규정/제7조 · nngroup.com/articles/date-input · nngroup.com/articles/mobile-tables · discovery.ucl.ac.uk/id/eprint/1408077 (doi.org/10.1016/j.ijhcs.2013.09.005) · arxiv.org/abs/2005.06039 (doi.org/10.1145/3313831.3376237).\n[초록] doi.org/10.1080/00140138908966064.\n[다음에 볼 것] 2027년 기수 날짜가 확정되면 네 가지 모양을 실제로 만들기, 붙이는 안내지와 안내판.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
