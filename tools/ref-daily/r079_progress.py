#!/usr/bin/env python3
# 레퍼런스 079 · 진행 표시 — 2027-01-02 (UI · UX 레퍼런스 교안 30회차 · 갈래 U5 작은 반응 2편)
# 원문 읽음(2027-01-02): KRDS 「단계 표시기」 · 닐슨 노먼 그룹 「Status Trackers and Progress Updates」(1~11번까지) · 「Wizards」(일부).
# 초록만: Harkin 외(2016) · Villar 외(2013) · Conrad 외(2010) · Nunes · Drèze(2006) · Koo · Fishbach(2012, 2008) · Bonezzi 외(2011).
# 겹침 대조: 불러오는 막대는 025, 여러 단계 양식은 027, 실습 초시계는 074, 현황판 숫자는 071. 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("079", "레퍼런스 079 · 진행 표시 — 얼마나 왔고, 무엇이 남았는지",
         "적어서 남기기 · 막대의 한계 · 쉬운 것 먼저 · 이미 한 것 세기 · 한 것과 남은 것 · 가운데 매듭 · 단계 이름 · 남은 일로 말하기 · 지금 상태 맨 위 · 소식 없어도 알리기", "레퍼런스 079 · 진행 표시",
         name="화면 만들기 — 진행 상황 보여 주기: 남은 일이 보이게 (079)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: KRDS 「단계 표시기」 · 닐슨 노먼 그룹 「진행 추적 화면과 알림」 · 「단계별 화면」. 초록만: Harkin 외(2016) · Villar 외(2013) · Conrad 외(2010) · Nunes · Drèze(2006) · Koo · Fishbach(2008, 2012) · Bonezzi 외(2011)."
SCOPE = "[확인 범위] 연구는 온라인 설문, 시험 공부, 기부처럼 다른 일을 다뤘다. 소방 교육생이나 공무원의 업무에서 잰 것이 아니다. 견본의 이름과 숫자는 모두 가상이다."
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



def after(els, n=1):
    for e in els: e["step"] += n
    return els



def segs(p, x, y, w, h, n, done, c=GRN, off=GRY2, gap=8, **kw):
    """칸으로 나눈 진행 막대 — n칸 가운데 done칸을 채운다"""
    o = {**dict(anim="fade", rd=0), **kw}; b = (w - gap * (n - 1)) / n
    return [S(p, round(x + k * (b + gap)), y, round(b), h, c if k < done else off, radius=6, **o) for k in range(n)]


def box(p, x, y, w, h, t, f=PALE, c=NAVY, fs=31, rk=None, al="center", wt=800, **kw):
    o = {**dict(anim="fade"), **kw}; o.update({"rk": rk} if rk is not None else {"rd": 0})
    return T(p, x, y, w, h, B(t), fs=fs, color=c, weight=wt, align=al, valign="middle", fill=f, radius=12, pad=18 if al == "left" else 4, lh=1.4, **o)


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 079 · 2027. 1. 2.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "얼마나 왔고<br>무엇이 남았나", fs=100, color=WHITE, weight=900, lh=1.25, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "끝까지 가게 만드는<br>진행 표시", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    els += [S(p, 1010, 250, 800, 540, WHITE, radius=20, anim="fade", delay=0.2, rd=0), T(p, 1060, 290, 700, 60, "교육 전 준비", fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, rd=0, anim="fade", delay=0.3)]
    els += segs(p, 1060, 372, 700, 44, 5, 3, delay=0.4)
    for k, (t, ok) in enumerate([("신청서 내기", 1), ("동영상 보기", 1), ("복장 확인", 1), ("사전 문제 풀기", 0), ("주차 등록", 0)]):
        els += [T(p, 1060, 444 + k * 64, 480, 56, t, fs=30, color=GRY if ok else NAVY, weight=600 if ok else 900, valign="middle", lh=1.0, rd=0, anim="fade", delay=round(0.5 + k * 0.08, 2)), T(p, 1560, 444 + k * 64, 200, 56, "했음" if ok else "남음", fs=28, color=GRN if ok else ORG, weight=800, align="right", valign="middle", lh=1.0, rd=0, anim="fade", delay=round(0.5 + k * 0.08, 2))]
    els.append(T(p, 1390, 820, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 오른쪽 견본에서 무엇을 먼저 보았는지 묻는다. 막대보다 남은 일 두 개를 본 사람이 많을 것이다.\n[함께 볼 것] 불러오는 동안의 막대는 025, 여러 단계 신청서는 027, 실습 초시계는 074, 현황판은 071.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "막대를 그리기 전에 남은 일부터 적습니다")]
    G = [("시작하게", NAVY, ["적어서 눈에 보이게", "쉬운 것을 맨 앞에", "이미 한 것도 세기"]), ("이어 가게", ORG, ["처음엔 한 것 보여 주기", "끝 무렵엔 남은 것", "가운데에 매듭 짓기"]), ("묻지 않게", GRN, ["단계에 할 일 이름", "지금 상태를 맨 위에", "소식 없어도 알리기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "“얼마나 했어요?”가 아니라 “무엇이 남았어요?”에 답하면 됩니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 남은 일을 이름으로 적는 것이다.\n[클릭] 1 시작하게, 2 이어 가게, 3 묻지 않게, 4 결론 띠.\n[우리 판단] 세 묶음으로 나눈 것과 결론 띠.\n" + SRC)


@D.add
def write(n, N):
    p = "wr"; els = D.chrome(n, N, "적어서 눈에 보이게") + [D.H1(p, "진행 상황은 적어 두고 함께 볼 때 힘이 납니다")] + mock(p, "목표를 얼마나 이뤘나 — 실험 138편을 모음(2016)")
    for k, (a, b, c, f, st) in enumerate([("자주 들여다보게 한 쪽", "목표를 더 이뤘다", GRN, MINT, None), ("손으로 적거나 기록한 쪽", "효과가 더 컸다", ORG, SOFT, 1), ("남에게 알리거나 보인 쪽", "효과가 더 컸다", ORG, SOFT, 1)]):
        y = 312 + k * 128; kw = dict(step=st) if st else {}
        els += [box(p, 136, y, 440, 112, a, fs=31, al="left", rk=1 + k * 2, **kw), box(p, 586, y, 358, 112, b, f=f, c=c, fs=33, wt=900, rk=2 + k * 2, **kw)]
    els.append(box(p, 136, 706, 808, 148, "무작위로 나눠 견준<br>19,951명의 결과입니다", fs=32, step=1, rk=9))
    els += panel(p, "며칠 넘게 걸리는 일. 준비 과제, 팀 과제, 자격 준비처럼 도중에 잊기 쉬운 것", "혼자 못한 것이 드러나는 일. 이름을 붙여 공개하지 말고 본인과 담당자만 봅니다", "이 계획에서 할 일을 열 개 안으로 뽑아 표로 만들어 줘. 칸은 할 일, 담당, 기한, 했음 네 개. 모르는 담당과 기한은 미정으로 둬")
    els += last(D.band(p, "벽에 붙인 종이 한 장도 진행 표시입니다", 3))
    return D.slide("write", els, D.light_bg(n), "[말할 내용] 진행 표시는 화면에만 있는 것이 아니다. 칠판에 적은 할 일도 같다.\n[클릭] 처음 첫 줄, 1 적기와 알리기, 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Harkin 외(2016) — 참가자를 무작위로 나눈 연구 138편(19,951명)을 모았다. 진행 상황을 살피게 하면 더 자주 살폈고(d 1.98), 목표도 더 이뤘다(d 0.40, 작거나 중간쯤의 차이). 결과를 알리거나 공개할 때, 손에 잡히게 기록할 때 효과가 더 컸다.\n"
        "[우리 판단] 공개할 때 효과가 더 컸지만, 못한 사람의 이름까지 공개하지는 말자는 것은 우리 판단이다.\n" + SRC + "\n" + SCOPE)


@D.add
def limit(n, N):
    p = "lm"; els = D.chrome(n, N, "막대의 한계") + [D.H1(p, "막대만 붙인다고 끝까지 하지는 않습니다")] + mock(p, "설문을 도중에 그만둔 사람 — 실험 32건을 모음(2013)")
    R = [("고르게 차는 막대", "막대가 없을 때와<br>뚜렷한 차이 없음", NAVY, PALE, [1, 2, 3, 4]), ("처음에 빨리 차는 막대", "그만두는 사람이<br>줄었다", GRN, MINT, [3, 5, 6, 7]), ("처음에 더디 차는 막대", "그만두는 사람이<br>늘었다", RED, PINK, [1, 1, 2, 5])]
    for k, (a, b, c, f, v) in enumerate(R):
        y = 312 + k * 184; kw = dict(step=1) if k else {}
        els += [box(p, 136, y, 808, 168, "", f=f, **kw), T(p, 160, y + 14, 440, 50, a, fs=31, color=c, weight=900, valign="middle", lh=1.0, anim="fade", rk=1 + k * 2, **kw), T(p, 610, y + 14, 320, 140, b, fs=31, color=c, weight=800, align="center", valign="middle", lh=1.4, anim="fade", rk=2 + k * 2, **kw)]
        for j, q in enumerate(v): els.append(S(p, 164 + j * 106, y + 148 - q * 11, 90, q * 11, c, shape="rect", radius=0, rd=0, anim="wipe", dur=0.4, delay=round(j * 0.08, 2), **kw))
    els += after(panel(p, "얼마나 걸릴지 미리 알려 줄 수 있을 때. 생각보다 길지 않다고 느끼면 이어 갑니다", "길고 더딘 일에 퍼센트만 붙일 때. 3%에서 안 움직이면 그만둘 까닭이 됩니다", "이 과정에서 처음 세 단계가 전체 시간의 몇 퍼센트인지 계산해 줘. 앞이 더디면 단계를 어떻게 나눌지 두 가지로 제안해 줘"))
    els += last(D.band(p, "진행 표시는 짧게 만드는 일을 대신하지 못합니다. 먼저 줄입니다", 4))
    return D.slide("limit", els, D.light_bg(n), "[말할 내용] 막대그래프는 시간이 지나며 얼마나 차는지를 나타낸 그림이다. 실제 잰 값이 아니라 모양만 보여 준다.\n[클릭] 처음 고른 막대, 1 빠른 막대와 더딘 막대, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Villar 외(2013) — 온라인 설문 무작위 실험 32건을 모았다. 고르게 차는 표시는 그만두는 사람을 뚜렷이 줄이지 못했다. 처음에 빨리 차면 줄었고, 처음에 더디 차면 늘었다. 작은 선물을 약속한 설문에서는 고른 표시를 보인 쪽이 더 많이 그만뒀다.\n"
        "[사실 · 초록] Conrad 외(2010) — 기대보다 더뎌 보이면 느낌도 나쁘고 끝까지 하는 비율도 낮았다. 기대보다 빨라 보이면 느낌은 좋아졌지만 끝까지 하는 비율이 꼭 오르지는 않았다.\n"
        "[주의] 막대를 거짓으로 빨리 채우라는 뜻이 아니다. 다음 장처럼 일의 차례를 바꾼다.\n[우리 판단] 3% 보기, 결론 띠.\n" + SRC)


@D.add
def easy(n, N):
    p = "ez"; els = D.chrome(n, N, "쉬운 것을 맨 앞에") + [D.H1(p, "처음 두세 가지는 바로 끝나는 일로 둡니다")] + mock(p, "교육 전 준비 다섯 가지, 차례만 바꿈(견본 · 가상)")
    A = [("사전 문제 30개", 40), ("동영상 보기", 20), ("신청서 내기", 3), ("복장 확인", 2), ("주차 등록", 1)]
    for c, (t, cc, li) in enumerate([("어려운 것부터", RED, A), ("쉬운 것부터", GRN, A[::-1])]):
        x = 136 + c * 410; kw = dict(step=1) if c else {}
        els.append(T(p, x, 306, 398, 54, t, fs=33, color=cc, weight=900, valign="middle", lh=1.0, anim="fade", rk=1 + c * 7, **kw)); s = 0
        for k, (a, m) in enumerate(li):
            s += m; quick = s <= 10
            els.append(T(p, x, 368 + k * 80, 398, 70, f"{a} {m}분", fs=29, color=GRN if quick else NAVY, weight=800, valign="middle", fill=MINT if quick else PALE, radius=10, pad=16, lh=1.0, anim="fade", delay=round(k * 0.05, 2), rk=2 + c * 7 + k, **kw))
    els += [box(p, 136, 780, 398, 76, "10분 뒤 0개 끝남", f=PINK, c=RED, fs=31, wt=900, rk=7), box(p, 546, 780, 398, 76, "10분 뒤 3개 끝남", f=MINT, c=GRN, fs=31, wt=900, rk=14, step=1)]
    els += after(panel(p, "차례가 바뀌어도 되는 일. 첫날에 두세 개가 끝나 있으면 이어 하기 쉽습니다", "앞일이 끝나야 뒷일을 할 수 있을 때. 안전 점검처럼 정해진 순서는 바꾸지 않습니다", "이 할 일 목록에 걸리는 시간을 적고, 순서를 바꿔도 되는 것만 골라 짧은 것부터 다시 늘어놓아 줘. 못 바꾸는 것은 까닭을 적어 줘"))
    els += last(D.band(p, "막대를 속이는 것이 아니라 일의 차례를 바꾸는 것입니다", 4))
    return D.slide("easy", els, D.light_bg(n), "[말할 내용] 모두 더하면 66분으로 같다. 차례만 다르다.\n[클릭] 처음 어려운 것부터, 1 쉬운 것부터, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Conrad 외(2010) · Villar 외(2013) — 처음 진행이 빨라 보이면 그만두는 사람이 적었다.\n"
        "[우리 판단] 쉬운 일을 앞에 두자는 것은 위 결과를 우리 일에 옮긴 생각이다. 일의 차례를 바꿔 본 실험은 이번에 찾지 못했다. 분 수는 가상이다.\n" + SRC)


@D.add
def head_start(n, N):
    p = "hs"; els = D.chrome(n, N, "이미 한 것도 세기") + [D.H1(p, "0에서 시작하지 않게, 이미 한 일부터 칠합니다")] + mock(p, "같은 일을 달리 보인 실험(2006) — 할 일은 둘 다 여덟")
    els += [T(p, 136, 306, 808, 50, "빈칸 여덟 개", fs=33, color=SLT, weight=900, valign="middle", lh=1.0, anim="fade", rk=1)] + segs(p, 136, 364, 808, 70, 8, 0) + [T(p, 136, 456, 808, 50, "열 칸에 두 칸은 이미 참", fs=33, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=2)] + segs(p, 136, 514, 808, 70, 10, 2, step=1)
    els += [box(p, 136, 610, 808, 84, "두 칸 찬 쪽이 더 많이, 더 빨리 끝냈습니다", f=MINT, c=GRN, fs=33, wt=900, step=1, rk=3),
        box(p, 136, 714, 808, 142, "우리 식으로 — 신청을 마친 사람에게<br><b>1. 신청 했음</b>  2. 동영상  3. 사전 문제", f=SOFT, fs=32, wt=600, step=1, rk=4, delay=0.1)]
    els += after(panel(p, "참가자가 이미 한 일이 있을 때. 신청, 날짜 고르기, 동의도 한 단계로 셉니다", "하지 않은 일을 했다고 칠할 때. 눈치채면 나머지 표시도 믿지 않습니다", "교육생이 안내문을 받기 전에 이미 끝낸 일을 찾아 줘. 그것을 첫 칸으로 두고 남은 일까지 이어진 진행표를 만들어 줘"))
    els += last(D.band(p, "“아직 안 했다”보다 “하던 중이다”가 이어 하기 쉽습니다", 4))
    return D.slide("head_start", els, D.light_bg(n), "[말할 내용] 남은 일은 똑같이 여덟 개다. 다르게 보일 뿐이다.\n[클릭] 처음 빈칸, 1 두 칸 찬 것과 우리 보기, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Nunes · Drèze(2006) — 여덟 단계짜리 일을 두 단계가 끝난 열 단계로 바꿔 보이면 끝까지 할 가능성이 커지고 걸린 시간이 줄었다. 아직 시작하지 않은 일이 아니라 하던 일로 보이기 때문이라고 풀이했다. 왜 미리 줬는지 까닭을 대는지에 따라 달라졌다.\n"
        "[주의] 초록에는 몇 퍼센트가 끝냈는지 숫자가 없어 적지 않았다.\n[우리 판단] 정말로 한 일만 세자는 것, 신청을 첫 칸으로 두자는 것.\n" + SRC)


@D.add
def small(n, N):
    p = "sa"; els = D.chrome(n, N, "한 것과 남은 것") + [D.H1(p, "처음에는 한 것을, 끝 무렵에는 남은 것을 말합니다")] + mock(p, "같은 열 개, 말하는 쪽만 다름(견본 · 가상)")
    for k, (t, d, a, b) in enumerate([("초반 — 열 개 중 둘", 2, "벌써 2개 했습니다", "8개 남았습니다"), ("막바지 — 열 개 중 여덟", 8, "2개만 남았습니다", "8개 했습니다")]):
        y = 306 + k * 280; kw = dict(step=1) if k else {}
        els += [T(p, 136, y, 808, 48, t, fs=30, color=SLT, weight=800, valign="middle", lh=1.0, anim="fade", rk=1 + k * 3, **kw)] + segs(p, 136, y + 56, 808, 50, 10, d, **kw)
        els += [box(p, 136, y + 122, 490, 128, a, f=MINT, c=GRN, fs=40, wt=900, rk=2 + k * 3, **kw), box(p, 636, y + 122, 308, 128, b, c=SLT, fs=30, wt=600, rk=3 + k * 3, **kw)]
    els += after(panel(p, "여러 날 이어지는 일의 알림 문구. 절반을 넘기면 말하는 쪽을 바꿉니다", "안전 점검처럼 하나라도 남으면 안 되는 일. 처음부터 끝까지 남은 것을 말합니다", "이 과제 알림 문구를 두 벌로 써 줘. 절반 전에는 한 것을, 절반 뒤에는 남은 것을 앞에 두고. 숫자는 내가 바꾸기 쉽게 빈칸으로 둬"))
    els += last(D.band(p, "둘 중 작은 수를 말하면 한 걸음이 커 보입니다", 4))
    return D.slide("small", els, D.light_bg(n), "[말할 내용] 왼쪽 큰 글씨와 오른쪽 작은 글씨를 차례로 읽어 준다. 사실은 같은데 기분이 다르다.\n[클릭] 처음 초반, 1 막바지, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Koo · Fishbach(2012) — 처음에는 20% 했다고 말하는 쪽이 80% 남았다는 쪽보다, 끝 무렵에는 20% 남았다는 쪽이 80% 했다는 쪽보다 목표를 더 지켰다. 작은 쪽을 보면 빨리 나아가는 느낌이 들기 때문이라고 풀이했다.\n"
        "[사실 · 초록] Koo · Fishbach(2008) — 꼭 하겠다는 마음이 아직 흐릴 때는 한 것을, 이미 마음이 굳었을 때는 남은 것을 강조하는 쪽이 나았다. 중요한 시험을 준비하는 사람에게는 남은 것을 강조한 쪽이 나았다.\n"
        "[우리 판단] 절반에서 바꾸자는 것, 안전 점검은 늘 남은 것을 말하자는 것.\n" + SRC)


@D.add
def middle(n, N):
    p = "md"; els = D.chrome(n, N, "가운데 매듭") + [D.H1(p, "가운데서 처지니 긴 일은 반으로 매듭짓습니다")] + mock(p, "하려는 마음의 세기 — 모양만 나타낸 그림")
    for k, (v, c) in enumerate([(200, GRN), (150, GRN), (96, ORG), (70, RED), (96, ORG), (150, GRN), (200, GRN)]): els.append(S(p, 150 + k * 114, 526 - v, 96, v, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.45, delay=round(k * 0.07, 2)))
    for k, (t, c) in enumerate([("시작", GRN), ("가운데", RED), ("끝", GRN)]): els.append(T(p, 136 + k * 270, 534, 268, 48, t, fs=30, color=c, weight=900, align=["left", "center", "right"][k], valign="middle", lh=1.0, anim="fade", rk=1 + k))
    els += [T(p, 136, 604, 808, 48, "여덟 주 과정을 둘로", fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=5)] + segs(p, 136, 662, 392, 60, 4, 4, step=1) + segs(p, 552, 662, 392, 60, 4, 1, step=1)
    els += [box(p, 136, 738, 392, 118, "1부 — 기초<br><b>끝, 확인서 받음</b>", f=MINT, c=GRN, fs=31, wt=600, step=1, rk=6), box(p, 552, 738, 392, 118, "2부 — 현장<br><b>네 주 중 첫 주</b>", f=SOFT, c=ORG, fs=31, wt=600, step=1, rk=7)]
    els += after(panel(p, "네 주가 넘는 과정, 스무 개가 넘는 과제. 절반에서 한 번 끝났다는 느낌을 줍니다", "하루 안에 끝나는 일. 매듭이 많으면 오히려 일이 많아 보입니다", "이 일정을 두세 묶음으로 나눠 줘. 묶음마다 이름과 끝났다고 말할 수 있는 결과 하나씩 적어 줘. 날짜는 바꾸지 말아 줘"))
    els += last(D.band(p, "가운데 주에 알림을 한 번 더 보냅니다. 그때가 가장 조용합니다", 4))
    return D.slide("middle", els, D.light_bg(n), "[말할 내용] 막대는 잰 값이 아니라 모양을 나타낸 그림이라고 먼저 말한다.\n[클릭] 처음 모양 그림, 1 둘로 나눈 과정, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 초록] Bonezzi 외(2011) — 끝이 가까울수록 늘 힘이 나는 것은 아니었다. 시작 무렵과 끝 무렵에 높고 절반쯤에서 낮을 수 있음을 보였다.\n"
        "[우리 판단] 둘로 나누기, 가운데 주에 알림 보내기, 네 주와 스무 개라는 기준. 나누면 나아지는지를 잰 연구는 이번에 확인하지 않았다.\n" + SRC)


@D.add
def steps(n, N):
    p = "st"; els = D.chrome(n, N, "단계에 할 일 이름") + [D.H1(p, "단계는 셋에서 일곱, 이름은 할 일로 붙입니다")] + mock(p, "교육 신청 진행 표시(견본 · 가상)")
    els += [hd(p, 302, "번호만", RED, rk=1)]
    for k in range(4): els.append(T(p, 166 + k * 222, 366, 80, 80, str(k + 1), fs=34, color=WHITE if k == 1 else SLT, weight=900, align="center", valign="middle", fill=ORG if k == 1 else GRY2, radius=40, pad=0, lh=1.0, rd=0, anim="fade"))
    els.append(hd(p, 474, "할 일 이름과 표시", GRN, step=1, rk=2))
    for k, (t, s, f, c) in enumerate([("신청", "했음", MINT, GRN), ("서류", "지금", ORG, WHITE), ("확인", "남음", PALE, SLT), ("확정", "남음", PALE, SLT)]):
        els += [T(p, 136 + k * 205, 532, 193, 76, t, fs=34, color=c, weight=900, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=round(k * 0.06, 2), rk=3 + k * 2), T(p, 136 + k * 205, 614, 193, 48, s, fs=28, color=ORG if s == "지금" else c if s == "했음" else SLT, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.06, 2), rk=4 + k * 2)]
    els += [T(p, 136, 680, 808, 48, "휴대폰에서는 한 줄로", fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=12), box(p, 136, 736, 808, 120, "4단계 중 2단계 — <b>서류 올리기</b>", f=SOFT, fs=38, wt=600, step=1, rk=13)]
    els += after(panel(p, "순서가 정해진 신청과 절차. 색만 바꾸지 말고 ‘지금’, ‘했음’을 글로도 적습니다", "차례 없이 아무거나 먼저 해도 되는 일. 그때는 할 일 목록이 맞습니다", "이 절차를 세 단계에서 일곱 단계로 묶어 줘. 이름은 신청하는 사람이 할 일로 짧게, 한 낱말로. 안 해도 되는 단계는 맨 뒤로 보내 줘"))
    els += last(D.band(p, "1단계, 2단계만으로는 무엇을 준비할지 알 수 없습니다", 4))
    return D.slide("steps", els, D.light_bg(n), "[말할 내용] 번호만 있는 위쪽을 보고 지금 무엇을 해야 하는지 묻는다. 답할 수 없다.\n[클릭] 처음 번호만, 1 이름과 표시와 휴대폰, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] KRDS 「단계 표시기」 — 단계는 최소 3개, 최대 7개. 이름은 그 단계에서 할 일을 짧은 말로 적고 줄이 바뀌지 않게 한다. 지금 단계와 끝난 단계를 색으로만 가르지 않는다. 작은 화면에서는 지금 단계와 전체 단계 수만 남겨도 된다. 안 해도 되는 단계는 맨 뒤에 둔다.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 — 단계 목록을 보여 주고 지금 단계를 도드라지게 하라고 한다. 순서를 마음대로 해도 되는 일이면 단계 화면이 맞지 않는다고 적었다.\n"
        "[함께 볼 것] 양식을 단계로 나누는 기준은 027.\n" + SRC)


@D.add
def left(n, N):
    p = "lf"; els = D.chrome(n, N, "남은 일로 말하기") + [D.H1(p, "퍼센트 대신 남은 일과 걸릴 시간을 적습니다")] + mock(p, "같은 상태를 알리는 두 화면(견본 · 가상)")
    els += [hd(p, 302, "퍼센트만", RED, rk=1), T(p, 136, 356, 808, 110, "60% 완료", fs=64, color=SLT, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, anim="fade", rk=2)]
    els += [hd(p, 490, "남은 일로", GRN, step=1, rk=3), T(p, 136, 544, 808, 84, "2개 남음, 약 25분", fs=46, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=4)]
    for k, (a, b) in enumerate([("사전 문제 10개", "약 20분"), ("주차 등록", "약 5분")]): els += [box(p, 136, 644 + k * 106, 540, 94, a, fs=34, al="left", step=1, rk=5 + k * 2), box(p, 686, 644 + k * 106, 258, 94, b, f=SOFT, c=ORG, fs=33, wt=900, step=1, rk=6 + k * 2)]
    els += after(panel(p, "사람이 하는 일 모두. 이름을 적으면 바로 다음 일을 누를 수 있습니다", "기계가 처리하는 시간처럼 할 일이 없을 때. 그때는 막대와 남은 시간이 맞습니다", "이 진행 현황을 퍼센트 없이 다시 써 줘. 남은 일 이름과 걸릴 시간을 적고, 지금 바로 할 수 있는 것을 맨 위에 둬 줘"))
    els += last(D.band(p, "60%가 무엇의 60%인지 아무도 묻지 않게 적습니다", 4))
    return D.slide("left", els, D.light_bg(n), "[말할 내용] 60% 화면을 보고 지금 무엇을 해야 하는지 묻는다. 그다음 아래를 보여 준다.\n[클릭] 처음 퍼센트만, 1 남은 일로, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[우리 판단] 이 장은 연구가 아니라 우리 판단이다. 다섯 개 가운데 세 개를 마쳐도 60%, 걸리는 시간으로는 다를 수 있어 퍼센트는 기준을 적지 않으면 뜻이 흐리다.\n"
        "[함께 볼 것] 불러오는 동안의 막대는 025.\n[확인 필요] 걸릴 시간은 실제로 재서 넣는다. 짐작한 시간은 ‘약’을 붙인다.\n" + SRC)


@D.add
def track(n, N):
    p = "tr"; els = D.chrome(n, N, "지금 상태를 맨 위에") + [D.H1(p, "처리 상황은 지금 상태 한 줄부터 보여 줍니다")] + mock(p, "교육 신청 처리 화면(견본 · 가상)")
    els += [T(p, 136, 306, 808, 180, B("지금 — <b>서류를 확인하고 있습니다</b><br>1월 8일까지 문자로 알려 드립니다"), fs=36, color=WHITE, weight=600, valign="middle", fill=NAVY, radius=14, pad=28, lh=1.6, anim="fade", rk=1), T(p, 136, 510, 808, 48, "지나온 일", fs=30, color=SLT, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=2)]
    for k, (a, b) in enumerate([("1월 5일", "담당자가 서류를 받았습니다"), ("1월 4일", "서류를 올리셨습니다"), ("1월 3일", "신청을 받았습니다")]): els += [box(p, 136, 566 + k * 98, 190, 86, a, fs=31, step=1, delay=round(k * 0.08, 2), rk=3 + k * 2), box(p, 336, 566 + k * 98, 608, 86, b, f=MINT if k == 0 else PALE, fs=32, al="left", wt=700, step=1, delay=round(k * 0.08, 2), rk=4 + k * 2)]
    els += after(panel(p, "신청, 민원, 장비 수리처럼 맡긴 사람이 기다리는 일. 새 소식이 위로 쌓입니다", "담당자가 손으로 고치는데 자주 못 고칠 때. 틀린 현황보다 문자 한 통이 낫습니다", "이 처리 기록을 맡긴 사람이 읽을 말로 바꿔 줘. 내부 용어는 빼고, 지금 상태 한 줄과 언제까지를 맨 위에, 날짜별 기록은 아래에"))
    els += last(D.band(p, "“접수, 이관, 결재 중” 대신 그 사람이 기다리는 일로 적습니다", 4))
    return D.slide("track", els, D.light_bg(n), "[말할 내용] 택배 조회 화면을 떠올리게 한다. 가장 먼저 보는 것은 지금 어디 있는지와 언제 오는지다.\n[클릭] 처음 지금 상태, 1 지나온 일, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 「진행 추적 화면과 알림」 — 가장 새 소식을 도드라지게 두고, 지난 소식도 날짜와 함께 남긴다. 내부에서 쓰는 말 대신 쉬운 말로 적는다. 여러 소식은 세로로 쌓는 것이 휴대폰에서도 보기 좋다. 손으로 고쳐야 하는 곳이면 틀리기 쉬우니 메일이나 문자로 알리는 편이 나을 수 있다.\n"
        "[우리 판단] 견본의 짜임과 문구, 결론 띠.\n" + SRC)


@D.add
def quiet(n, N):
    p = "qt"; els = D.chrome(n, N, "소식 없어도 알리기") + [D.H1(p, "바뀐 것이 없어도 정한 날에는 알립니다")] + mock(p, "석 주 걸리는 심사, 받은 문자(견본 · 가상)")
    els += [hd(p, 302, "끝날 때만", RED, rk=1)]
    for k, (t, f, c) in enumerate([("첫 주<br>접수", PALE, NAVY), ("둘째 주<br>소식 없음", PINK, RED), ("셋째 주<br>결과", PALE, NAVY)]): els.append(box(p, 136 + k * 273, 356, 262, 120, t, f=f, c=c, fs=31, rk=2 + k))
    els += [hd(p, 502, "가운데도 한 번", GRN, step=1, rk=6), T(p, 136, 556, 808, 190, B("<b>아직 심사 중입니다. 늦어진 것은 아닙니다</b><br>결과는 1월 22일(금)에 문자로 보냅니다<br>그 전에 하실 일은 없습니다"), fs=33, color=NAVY, weight=600, valign="middle", fill=MINT, radius=14, pad=26, lh=1.6, step=1, anim="fade", rk=7)]
    els.append(box(p, 136, 764, 808, 92, "담을 것 셋 — 지금 상태, 다음 날짜, 할 일", f=SOFT, c=ORG, fs=34, wt=900, step=1, rk=8))
    els += after(panel(p, "한 주 넘게 소식이 비는 일. 처음 안내할 때 언제 알릴지 날짜부터 정해 둡니다", "매일 같은 알림. 할 일 없는 알림이 쌓이면 중요한 것도 안 읽습니다", "이 심사 일정에서 소식이 한 주 넘게 비는 곳을 찾아 줘. 그때 보낼 세 줄 문자를 써 줘. 지금 상태, 다음 날짜, 할 일 차례로"))
    els += last(D.band(p, "조용하면 잘되고 있다고 여기지 않고, 잘못됐다고 여깁니다", 4))
    return D.slide("quiet", els, D.light_bg(n), "[말할 내용] 기다리는 동안 전화해 본 적이 있는지 묻는다. 대부분 잘못된 줄 알고 전화한다.\n[클릭] 처음 끝날 때만, 1 가운데 한 번, 2 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 · 원문] 닐슨 노먼 그룹 — 오래 걸리는 일은 자세하지 않더라도 때마다 소식을 준다. 오래 소식이 없으면 무언가 잘못됐다고 생각하고, 표시를 믿지 않게 되고, 문의하려 한다고 적었다.\n"
        "[우리 판단] 한 주라는 기준과 세 줄 짜임.\n[함께 볼 것] 답이 오는 공지 쓰기는 053.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "새 프로그램 없이 우리 일 세 곳에 옮깁니다")]
    M = [("교육생 사전 준비", NAVY, ["신청을 첫 칸으로", "짧은 일부터", "남은 일 이름으로 알림"], "안내 문자와 단톡방"), ("팀 과제와 준비 일", ORG, ["할 일, 담당, 기한, 했음", "두세 묶음으로 나누기", "회의는 남은 것부터"], "회의 자료 첫 쪽"), ("신청과 문의 처리", GRN, ["지금 상태 한 줄", "언제까지 알릴지", "한 주 비면 한 번 더"], "답장과 안내 게시물")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=29, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 다음 회의 자료 첫 줄에 남은 일 세 개를 적습니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 새 프로그램이 없어도 된다. 표 하나와 문자 문구로 시작한다.\n[클릭] 1 사전 준비, 2 팀 과제, 3 신청과 문의, 4 결론 띠.\n"
        "[Claude 에게 시킬 말] ‘이 회의 결과에서 아직 안 끝난 일만 뽑아 할 일, 담당, 기한으로 적어 줘. 기한이 가까운 것부터. 정해지지 않은 것은 미정으로 둬.’\n"
        "[앱] TAESTEP 화면은 이 교안으로 바꾸지 않는다.\n[우리 판단] 세 곳을 고른 것과 옮기는 방법. 우리 학교에서 써 본 결과가 아니다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "진행 표시가 오히려 힘을 빼는 여섯 가지입니다")]
    xs = [("막대 거짓으로 채우기", "한 번 들키면 안 믿는다", "일의 차례 바꾸기"), ("색으로만 가르기", "흑백과 색약에 안 보인다", "‘지금’을 글로 적기"), ("99%에서 멈추기", "고장으로 여긴다", "남은 일 이름 적기"), ("이름 붙여 순위 매기기", "못한 사람이 숨는다", "본인 것만 보이기"), ("단계를 열 개로", "시작하기 싫어진다", "일곱 안으로 묶기"), ("연속 며칠에 매달리기", "하루 빠지면 그만둔다", "이번 주 몇 번으로 세기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "끝날 때 꽃가루가 터지는 축하 화면은 우리는 쓰지 않습니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 겪어 본 것을 손들게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 · 원문] 색으로만 가르지 않기, 단계는 일곱까지 — KRDS 「단계 표시기」.\n"
        "[우리 판단] 나머지 네 가지와 까닭. 연속 기록과 순위표의 효과를 잰 연구는 이번에 찾지 않았다. 축하 화면은 앱에서 흔하지만 업무 화면과 교육 자료에는 가볍다고 보았다.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 진행표에서 기준 없는 퍼센트, 담당이 없는 일, 기한이 지난 일을 찾아 표로 적어 줘. 고치지는 말아 줘.’\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문으로 읽은 것과 초록만 본 것을 나눠 적습니다")]
    rows = [("원문 읽음", "대한민국 정부 디자인 안내서 KRDS의 「단계 표시기」<br>닐슨 노먼 그룹의 진행 추적 화면과 알림, 단계별 화면(일부)", NAVY), ("연구 초록만", "살피고 적기(2016) · 설문 막대(2010, 2013) · 미리 채운 두 칸(2006)<br>한 것과 남은 것(2008, 2012) · 가운데서 처짐(2011)", "#33527F"),
            ("찾지 못한 것", "소방 교육생이나 공무원 업무에서 진행 표시의 효과를 잰 연구<br>일의 차례를 바꾸거나 둘로 나눠 견준 실험", "#7C8AA3"), ("우리가 정한 것", "절반에서 말 바꾸기, 가운데 매듭, 남은 일로 적기, 한 주 비면 알리기<br>견본의 이름, 날짜, 시간은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2027. 1. 2. — 설문이나 기부에서 나온 결과이니 우리 일에서는 작게 해 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] krds.go.kr/html/site/component/component_07_01.html · nngroup.com/articles/status-tracker-progress-update · nngroup.com/articles/wizards.\n"
        "[초록 주소] doi.org/10.1037/bul0000025 · doi.org/10.1177/0894439313497468 · doi.org/10.1016/j.intcom.2010.03.001 · doi.org/10.1086/500480 · doi.org/10.1086/663827 · doi.org/10.1037/0022-3514.94.2.183 · doi.org/10.1177/0956797611404899.\n"
        "[다음에 볼 것] 끌어다 놓기와 순서 바꾸기, 온라인 교육 알림 실험(2026년 등록, 결과 아직 없음).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
