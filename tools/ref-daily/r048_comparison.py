#!/usr/bin/env python3
# 레퍼런스 048 · 후보 비교표 만들기 — 2026-12-29 (UI · UX 레퍼런스 교안 20회차 · 갈래 U4 현황판과 표 3편: 후보를 견주어 고르게 하는 표)
# 원문 읽음(2026-12-29): 닐슨 노먼 그룹 「Comparison Tables for Products, Services, and Features」. 실기교육장 80 m × 35 m 는 우리 공개 자료 taestep/drone/criteria.json(고시 별표 4, 확인일 2026-12-03).
# 초록만: Hsee 외(1999), Hsee · Zhang(2004), Häubl · Trifts(2000), Bettman · Kakkar(1977), Simmons · Lynch(1991), Rezaei 외(2021), Dimara 외(2018), Yang(2013).
# 검색 요약: Hsee(1996) 사전 실험, 영국 재무부 지침(지금 그대로 안 · 무게를 바꿔 보기).
# 겹침 대조: 명단과 현황표 028(찾고 처리하는 표), 그래프 013 의 11장(후보지 방사형 그래프), 요청문 015 의 검토보고 서식(차례만).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("048", "레퍼런스 048 · 후보 비교표 만들기 — 거르고, 나란히 놓고, 추천까지 적기",
         "따로와 나란히 · 먼저 거르기 · 표의 방향 · 다른 줄만 · 뜻이 보이는 숫자 · 모르는 칸 · 지금 그대로 · 무게 바꿔 보기 · 들러리 후보 · 추천 한 줄 · 휴대폰 · 드론 실기교육장 견본", "레퍼런스 048 · 후보 비교표 만들기",
         name="화면 만들기 — 후보 비교표 만들기 (048)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"; BLU = "#8FA3C2"
SRC = "[출처] 원문: 닐슨 노먼 그룹 비교표 안내. 초록만: Hsee 외(1999) · Hsee와 Zhang(2004) · Häubl과 Trifts(2000) · Bettman과 Kakkar(1977) · Simmons와 Lynch(1991) · Rezaei 외(2021) · Dimara 외(2018) · Yang(2013). 검색 요약: Hsee(1996) · 영국 재무부 지침."
SCOPE = "[확인 범위] 연구는 물건 고르기와 화면 실험이다. 공공기관의 후보지 검토나 장비 구매에서 잰 것이 아니다. 견본의 후보 · 숫자는 모두 가상이다."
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


def paper(p, x, y, w, h, st=GRY, **kw):
    o = dict(rd=0, anim="fade"); o.update(kw)
    return S(p, x, y, w, h, WHITE, radius=4, stroke=st, sw=3, **o)



def phone_(p, x, y, w, h, **kw):
    """휴대폰 틀 — 테두리 + 흰 화면"""
    o = dict(anim="fade", rd=0); o.update(kw)
    return [S(p, x, y, w, h, NAVY, radius=34, **o), S(p, x + 10, y + 10, w - 20, h - 20, WHITE, radius=26, **o)]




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


@D.add
def cover(n, N):
    p = "cv"; els = [T(p, 110, 150, 950, 44, "레퍼런스 · 화면 만들기 · 048 · 2026. 12. 29.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 950, 270, "후보 비교표<br>만들기", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 900, 130, "먼저 거르고, 나란히 놓고,<br>추천까지 적습니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    cw = [190, 180, 180, 180]
    els += table(p, 1080, 230, cw, 118, [[("", "#24385C", WHITE), ("가", "#5B6B86", WHITE), ("나", ORG, WHITE), ("마", "#5B6B86", WHITE)], ["길이", "90 m", ("100 m", SOFT, NAVY), "85 m"], ["이동", "12분", ("25분", SOFT, NAVY), "40분"], ["입구", "세 곳", ("한 곳", SOFT, NAVY), "두 곳"], ["연 비용", "○○", ("○○", SOFT, NAVY), "○○"]], fs=36)
    els.append(T(p, 1080, 838, 724, 50, "견본(가상)", fs=26, color="#C9D3E6", weight=700, align="center", valign="middle", lh=1.0, rd=0, anim="fade"))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 후보지 · 견적 · 기체처럼 여럿 가운데 하나를 고르는 자리에서 쓰는 표를 다룬다.\n[함께 볼 것] 명단과 현황표는 028, 점수를 그림으로 보이는 법은 013.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "비교표는 자료를 모으는 표가 아니라 고르게 하는 표입니다")]
    G = [("거르기", NAVY, ["꼭 갖출 것부터 따지기", "남은 후보는 다섯 이하", "‘지금 그대로’도 후보에"]), ("견주기", ORG, ["후보는 옆으로, 기준은 아래로", "같은 줄은 빼고 다른 줄만", "모르는 칸은 모른다고"]), ("고르기", GRN, ["무게를 바꿔도 1등인지", "추천 한 줄과 까닭", "대신 감수할 것까지"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "표를 다 읽은 사람이 ‘그래서 어느 것입니까’를 묻지 않게 합니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 표 위에 추천 한 줄을 적는 것이다.\n[클릭] 1 거르기, 2 견주기, 3 고르기, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것.\n" + SRC)


@D.add
def together(n, N):
    p = "tg"; els = D.chrome(n, N, "따로와 나란히") + [D.H1(p, "따로 볼 때와 나란히 볼 때 고르는 것이 달라집니다")]
    for k, (t, a, b, c) in enumerate([("중고 사전 ①", "낱말 1만 개", "겉이 새것 같음", NAVY), ("중고 사전 ②", "낱말 2만 개", "표지가 찢어짐", ORG)]):
        x = 110 + k * 430; els += [D.card(p, x, 244, 410, 620, anim="rise", dur=0.45), T(p, x, 244, 410, 84, t, fs=38, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 3 + 1), S(p, x + 105, 372, 200, 250, PALE, radius=8, stroke=c, sw=4, rd=0, anim="fade"), S(p, x + 105, 372, 26, 250, c, shape="rect", radius=0, rd=0, anim="fade")]
        if k: els.append(S(p, x + 235, 372, 70, 70, WHITE, shape="rect", radius=0, stroke=c, sw=4, rd=0, anim="fade"))
        els += [T(p, x + 24, 652, 362, 80, a, fs=38, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 3 + 2), T(p, x + 24, 744, 362, 80, b, fs=33, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, anim="fade", rk=k * 3 + 3)]
    for k, (t, r, d, c, f) in enumerate([("하나씩 따로 보여 주면", "①에 돈을 더 내겠다고 함", "1만 개가 많은지 적은지 모르니, 눈에 보이는 겉모양으로 정합니다", NAVY, PALE), ("둘을 나란히 보여 주면", "②에 돈을 더 내겠다고 함", "2만 개가 두 배라는 것이 그제야 보입니다", ORG, SOFT)]):
        y = 244 + k * 316; o = dict(step=k + 1)
        els += [D.card(p, 980, y, 830, 304, anim="rise", dur=0.45, **o), T(p, 1008, y + 18, 774, 50, t, fs=32, color=c, weight=900, valign="middle", lh=1.0, anim="fade", rk=10 + k * 3, **o), T(p, 1008, y + 80, 774, 84, r, fs=42, color=NAVY, weight=900, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.0, anim="fade", rk=11 + k * 3, **o), T(p, 1008, y + 178, 774, 108, d, fs=30, color=INK, weight=600, valign="middle", lh=1.4, anim="fade", rk=12 + k * 3, **o)]
    els += last(D.band(p, "낯선 숫자는 옆에 견줄 것이 있어야 뜻이 생깁니다", 3))
    return D.slide("together", els, D.light_bg(n), "[말할 내용] 견적서를 한 장씩 따로 돌리면 겉모양이 이긴다. 나란히 놓아야 숫자가 일한다.\n[클릭] 처음 두 사전, 1 따로, 2 나란히, 3 결론 띠.\n"
        "[사실 · 검색 요약] Hsee(1996)의 실험 — 음악 사전 두 권, 1만 개 · 새것 같음 / 2만 개 · 표지 찢어짐. 따로 본 사람은 앞의 것에, 함께 본 사람은 뒤의 것에 더 많은 값을 매겼다. 금액은 원문으로 확인하지 못해 싣지 않았다.\n[사실 · 초록] Hsee 외(1999)는 여러 연구를 살펴, 따로 평가할 때와 함께 평가할 때 선호가 뒤집히는 일이 있고, 값만 보고 좋고 나쁨을 가리기 어려운 항목이 함께 볼 때 더 힘을 낸다고 설명했다.\n"
        "[거꾸로 조심할 것 · 초록] Hsee와 Zhang(2004) — 나란히 보면 작은 차이를 실제로 겪을 차이보다 크게 여기는 일도 있다. 쓰는 데 지장이 없는 차이는 표에서 뺀다.\n[우리 판단] 결론 띠.\n" + SRC)


@D.add
def gate(n, N):
    p = "gt"; els = D.chrome(n, N, "먼저 거르기") + [D.H1(p, "꼭 갖출 것으로 먼저 거르고, 남은 것만 견줍니다")] + mock(p, "견본(가상) — 여섯 곳을 길이와 폭으로 거르기")
    C = [("가", "90 × 40", 1), ("나", "100 × 50", 1), ("다", "70 × 40", 0), ("라", "120 × 30", 0), ("마", "85 × 35", 1), ("바", "60 × 60", 0)]
    els.append(T(p, 136, 306, 808, 70, "꼭 갖출 것 — 길이 80 m · 폭 35 m 이상", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, anim="fade"))
    for k, (a, b, ok) in enumerate(C):
        r, c = divmod(k, 3); x = 136 + c * 272; y = 396 + r * 170
        els += [fr(p, x, y, 264, 156), T(p, x, y + 10, 264, 60, a, fs=40, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"), T(p, x, y + 78, 264, 60, b, fs=34, color=INK, weight=700, align="center", valign="middle", lh=1.0, rd=0, anim="fade")]
        if not ok: els += [S(p, x, y, 264, 156, "#E9EDF4", radius=14, stroke=GRY2, sw=2, rd=0, step=1, anim="fade"), T(p, x, y + 10, 264, 60, a, fs=40, color=MUT, weight=900, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade"), T(p, x, y + 78, 264, 60, "× " + ("길이 모자람" if a != "라" else "폭 모자람"), fs=32, color=RED, weight=900, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade")]
    els.append(T(p, 136, 752, 808, 96, "세 곳만 비교표로 갑니다 — 가 · 나 · 마", fs=36, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.0, step=1, anim="fade"))
    els += panel(p, "후보가 여섯을 넘거나, 하나라도 빠지면 못 쓰는 조건이 있을 때", "‘있으면 좋은 것’까지 거르는 조건에 넣을 때. 좋은 후보가 먼저 떨어집니다", "이 후보들을 꼭 갖출 조건으로 먼저 걸러 줘. 떨어진 곳은 까닭을 한 줄씩 적고, 남은 곳만 비교표로 만들어 줘")
    els += last(D.band(p, "떨어뜨린 까닭을 남겨야, 같은 후보가 다시 올라오지 않습니다", 3))
    return D.slide("gate", els, D.light_bg(n), "[말할 내용] 못 쓰는 곳을 비교표에 넣으면, 값이 싸다는 까닭으로 자꾸 되살아난다.\n[클릭] 처음 여섯 곳, 1 거른 결과와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹 — 견줄 것이 많으면 사람은 한 가지 기준으로 잘라 내고, 적을 때(보통 5~7개 아래) 장단점을 함께 따진다. 비교표는 다섯 개까지, 더 많으면 거르는 장치를 먼저 두라고 한다.\n[사실 · 초록] Häubl과 Trifts(2000) 가상 가게 실험 — 걸러 주는 도구와 비교표는 살펴보는 후보 수를 줄이고 그 질을 높였다.\n"
        "[사실] 무인멀티콥터 실기교육장 길이 80 m · 폭 35 m 이상 — 고시 별표 4(우리 자료 확인일 2026. 12. 3.). 실제 신청 전에 지금 시행 중인 고시를 다시 본다.\n[가상] 여섯 곳의 크기는 지어낸 숫자다. 검토 중인 실제 후보지가 아니다.\n" + SRC)


@D.add
def layout_(n, N):
    p = "ly"; els = D.chrome(n, N, "표의 방향") + [D.H1(p, "후보는 옆으로, 기준은 아래로 놓습니다")] + mock(p, "견본(가상) — 같은 내용, 두 가지 놓기")
    els += [T(p, 136, 306, 808, 50, "× 후보마다 글로 풀어 쓰기", fs=32, color=RED, weight=900, valign="middle", lh=1.0, anim="fade"),
            tx(p, 136, 364, 808, 130, "가 — 길이는 90 m이고 학교에서 12분 걸리며 …<br>나 — 차로 25분 거리에 있고, 길이가 100 m인 …", fs=30, wt=500, fill=PINK, radius=12, pad=18),
            T(p, 136, 516, 808, 50, "○ 한 줄에 한 기준", fs=32, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade")]
    els += table(p, 136, 574, [208, 200, 200, 200], 68, [["", "가", "나", "마"], ["길이", "90 m", "100 m", "85 m"], ["이동", "12분", "25분", "40분"], ["통제할 입구", "세 곳", "한 곳", "두 곳"]], fs=30, step=1)
    els += panel(p, "후보 셋에서 다섯을 놓고 여러 기준을 함께 따질 때", "후보마다 성격이 전혀 달라 같은 기준으로 물을 수 없을 때", "후보를 열로, 기준을 행으로 놓은 비교표를 만들어 줘. 칸에는 문장 대신 낱말과 숫자만 쓰고, 첫 열과 머리줄을 고정해 줘")
    els += last(D.band(p, "눈이 옆으로 한 번만 움직이면 차이가 보이게 놓습니다", 3))
    return D.slide("layout", els, D.light_bg(n), "[말할 내용] 글로 풀어 쓴 두 줄에서 이동 시간을 찾아 견주어 보게 한 뒤 표를 보여 준다.\n[클릭] 처음 글, 1 표와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹 — 후보는 열, 기준은 행, 기준 이름은 왼쪽, 후보 이름은 위. 칸의 글은 짧게, 되도록 문장을 쓰지 않는다. 긴 표는 머리줄을 고정한다.\n[사실 · 초록] Bettman과 Kakkar(1977) — 사람은 보여 준 모양에서 가장 쉬운 방법으로 정보를 살핀다. 놓는 모양이 살피는 차례를 크게 바꾼다.\n"
        "[우리 판단] 결론 띠. 우리 결재 문서가 후보를 행으로 놓는 서식이면 서식을 따른다.\n" + SRC)


@D.add
def diff(n, N):
    p = "df"; els = D.chrome(n, N, "다른 줄만 남기기") + [D.H1(p, "모두 같은 줄은 빼고, 다른 줄만 남깁니다")] + mock(p, "견본(가상) — 일곱 줄에서 세 줄로")
    rows = [("전기", "있음", "있음", "있음", 0), ("이동", "12분", "25분", "40분", 1), ("화장실", "있음", "있음", "있음", 0), ("입구", "세 곳", "한 곳", "두 곳", 1), ("주차", "됨", "됨", "됨", 0), ("임차", "됨", "됨", "협의 중", 1), ("바닥", "평평함", "평평함", "평평함", 0)]
    els += table(p, 136, 306, [208, 200, 200, 200], 64, [["", "가", "나", "마"]] + [[a, b, c, d] for a, b, c, d, _ in rows], fs=29)
    for k, (a, b, c, d, on) in enumerate(rows):
        y = 370 + k * 64
        if not on: els.append(S(p, 136, y, 802, 58, "#E4E9F1", shape="rect", radius=6, rd=0, step=1, anim="fade")); els.append(T(p, 136, y, 802, 58, a + " — 셋 다 같음", fs=27, color=MUT, weight=700, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade"))
        else: els.append(S(p, 134, y - 3, 806, 64, "transparent", shape="rect", radius=6, stroke=ORG, sw=4, rd=0, step=1, anim="fade"))
    els.append(T(p, 136, 822, 808, 42, "아래에 한 줄: 전기 · 화장실 · 주차 · 바닥은 모두 갖춤", fs=27, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade"))
    els += panel(p, "기준이 일곱 줄을 넘어 무엇이 다른지 한눈에 안 보일 때", "같다는 것 자체가 결재에 필요할 때. 이때는 표 아래에 한 줄로 모읍니다", "비교표에서 후보가 모두 같은 줄은 빼고, 표 아래에 ‘모두 갖춤’ 한 줄로 모아 줘. 다른 줄은 중요한 차례로 놓아 줘")
    els += last(D.band(p, "줄이 많다고 꼼꼼한 표가 아닙니다. 고르는 데 쓰인 줄만 남깁니다", 3))
    return D.slide("diff", els, D.light_bg(n), "[말할 내용] 조사한 것을 모두 보여 주고 싶은 마음이 표를 망친다. 조사표는 붙임으로 돌린다.\n[클릭] 처음 일곱 줄, 1 같은 줄 접기와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹 — 가진 정보를 다 넣지 말고 고르는 사람이 마음 쓰는 기준만 넣는다. 기준이 많으면 비슷한 줄을 감추고 다른 줄만 보게 하는 방법을 권한다.\n[우리 판단] 일곱 줄이라는 기준, 표 아래 한 줄로 모으는 것.\n" + SRC)


@D.add
def meaning(n, N):
    p = "mn"; els = D.chrome(n, N, "뜻이 보이는 숫자") + [D.H1(p, "숫자 옆에 그것이 무슨 뜻인지 한마디를 붙입니다")]
    els += [T(p, 110, 244, 240, 60, "기준", fs=30, color=MUT, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"), T(p, 370, 244, 560, 60, "× 읽어도 모르는 칸", fs=32, color=RED, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"), T(p, 1010, 244, 800, 60, "○ 바로 견줄 수 있는 칸", fs=32, color=GRN, weight=900, align="center", valign="middle", lh=1.0, rd=0, step=1, anim="fade")]
    for k, (a, b, c, d) in enumerate([("크기", "4,000 ㎡", "길이 100 m · 폭 40 m", "실기교육장 한 줄이 들어감"), ("거리", "가까움", "학교에서 차로 12분", "점심시간에 오갈 수 있음"), ("비행 시간", "우수", "배터리 하나로 38분", "실습 두 번에 배터리 하나"), ("값", "저렴", "한 해 ○○만 원", "부가세 · 설치비 넣은 값")]):
        y = 316 + k * 138; o = dict(step=1, delay=round(k * 0.08, 2))
        els += [T(p, 110, y, 240, 122, a, fs=36, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, anim="fade", rk=k * 4 + 1), T(p, 370, y, 560, 122, b, fs=42, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=12, pad=0, lh=1.0, anim="fade", rk=k * 4 + 2), L(p, 942, y + 31, 56, 0, rd=0, anim="wipe", dur=0.4, **o),
                S(p, 1010, y, 800, 122, WHITE, radius=12, stroke=GRN, sw=3, rd=0, anim="fade", **o), T(p, 1030, y + 8, 760, 60, c, fs=38, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 4 + 3, **o), T(p, 1030, y + 66, 760, 48, d, fs=29, color=GRN, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 4 + 4, **o)]
    els += last(D.band(p, "‘우수 · 저렴 · 가까움’은 견준 결과이지, 견줄 자료가 아닙니다", 2))
    return D.slide("meaning", els, D.light_bg(n), "[말할 내용] 왼쪽 칸만 보여 주고 어느 후보가 나은지 물어본다. 아무도 답하지 못한다.\n[클릭] 처음 왼쪽, 1 오른쪽, 2 결론 띠.\n[언제 쓰나] 보는 사람이 그 분야를 잘 모를 때. 학교장 · 예산 부서에 올리는 표가 여기에 든다.\n[피할 때] 전문가끼리 규격을 맞춰 보는 표는 숫자만 둔다.\n"
        "[Claude 에게 시킬 말] ‘이 비교표에서 우수 · 양호 · 저렴 같은 말을 찾아 숫자로 바꿔 줘. 숫자가 없으면 확인 필요로 적고, 숫자마다 쓰는 사람에게 어떤 뜻인지 한마디를 붙여 줘.’\n"
        "[사실] 닐슨 노먼 그룹 — 낯선 말은 그 자리에서 풀고, 막연한 값은 손에 잡히는 것에 잇는다(용량을 휴대폰 충전 횟수로 바꾼 예를 든다).\n[가상] 숫자는 모두 지어낸 것이다. 비행 시간은 실제 기체의 값이 아니다.\n[주의] 넓이만 적으면 길이와 폭이 맞는지 알 수 없다. 4,000 ㎡라도 폭이 30 m면 실기교육장 기준에 못 미친다.\n" + SRC)


@D.add
def unknown(n, N):
    p = "uk"; els = D.chrome(n, N, "모르는 칸") + [D.H1(p, "빈칸으로 두지 말고 누가 언제 확인할지 적습니다")] + mock(p, "견본(가상) — 같은 칸, 두 가지 적기")
    els += table(p, 136, 306, [208, 200, 200, 200], 74, [["", "가", "나", "마"], ["비행 승인", "됨", ("", PINK, RED), "됨"], ["연 비용", "○○", "○○", ("-", PINK, RED)]], fs=30)
    els.append(T(p, 136, 532, 808, 56, "× 없는 것인지 모르는 것인지 알 수 없습니다", fs=30, color=RED, weight=800, align="center", valign="middle", lh=1.0, anim="fade"))
    els += table(p, 136, 608, [208, 176, 248, 176], [56, 84, 84], [["", "가", "나", "마"], ["비행 승인", "됨", ("확인 중<br>담당 · 1. 15.", SOFT, ORG), "됨"], ["연 비용", "○○", "○○", ("없음<br>(무상)", MINT, GRN)]], fs=27, step=1)
    els += panel(p, "조사가 끝나지 않았는데 먼저 보고해야 할 때. 대부분 그렇습니다", "꼭 갖출 조건이 비었을 때. 비교표에 넣지 말고 확인부터 합니다", "비교표의 빈칸을 없음 · 해당 없음 · 확인 중으로 나눠 줘. 확인 중에는 담당과 날짜 칸을 만들고, 값을 지어내지 마")
    els += last(D.band(p, "‘없음’과 ‘모름’은 다른 답입니다", 3))
    return D.slide("unknown", els, D.light_bg(n), "[말할 내용] 회의에서 빈칸이 나오면 그때부터 이야기가 그 칸으로만 간다. 미리 적어 두면 넘어갈 수 있다.\n[클릭] 처음 빈칸, 1 고친 표와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹 — 비교표의 가장 큰 문제는 모양이 아니라 내용이며, 값이 빠지거나 들쭉날쭉하면 표가 쓸모없어진다.\n[사실 · 초록] Simmons와 Lynch(1991) — 빠진 항목이 있다고 느끼게 하면 그 물건의 평가가 낮아지고, 적혀 있는 항목의 힘도 줄었다. 사람들은 대개 빠진 값을 미루어 채우지 않았다.\n"
        "[우리 판단] 그래서 조사가 덜 된 후보가 까닭 없이 손해를 볼 수 있다고 보았다. 담당과 날짜를 함께 적는 것도 우리 제안이다.\n" + SRC)


@D.add
def asis(n, N):
    p = "as"; els = D.chrome(n, N, "‘지금 그대로’ 열") + [D.H1(p, "바꾸지 않는 안도 한 열로 넣습니다")] + mock(p, "견본(가상) — 교육장을 새로 빌릴지 정하는 표")
    els += table(p, 136, 306, [208, 200, 200, 200], [96, 95, 95, 95, 95], [["", ("지금<br>그대로", "#5B6B86", WHITE), "가 임차", "나 임차"], ["통제 인원", ("2명", "#EEF1F6", INK), "2명", "1명"], ["왕복 시간", ("80분", "#EEF1F6", INK), "24분", "50분"], ["한 해 비용", ("0원", "#EEF1F6", INK), "○○", "○○"], ["비 올 때", ("쉼", "#EEF1F6", INK), "실내 가능", "쉼"]], fs=29)
    els.append(T(p, 136, 796, 808, 58, "바뀌는 것과 그 값이 한 줄에서 보입니다", fs=31, color=NAVY, weight=900, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade"))
    els += panel(p, "돈이나 사람을 새로 쓰자고 할 때. ‘꼭 해야 하나’를 먼저 묻는 자리", "법이나 지시로 이미 하기로 정해져, 그대로 두는 안이 없을 때", "비교표 맨 앞에 ‘지금 그대로’ 열을 넣어 줘. 비용은 0원으로 끝내지 말고, 그대로 둘 때 생기는 불편을 숫자로 적어 줘")
    els += last(D.band(p, "‘안 하면 어떻게 됩니까’에 표가 먼저 답하게 합니다", 3))
    return D.slide("asis", els, D.light_bg(n), "[말할 내용] 새 안끼리만 견주면 결재권자는 ‘안 하면?’을 묻는다. 그 답이 없으면 결재가 미뤄진다.\n[클릭] 처음 표, 1 한 줄과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 검색 요약] 영국 재무부의 예전 지침은 ‘아무것도 하지 않는 안’을, 그것이 안 되면 ‘가장 적게 하는 안’을 넣으라고 했다고 소개된다. 2026년판의 문구는 원문을 열지 못해 확인하지 못했다. 우리나라 규정이 아니다.\n[우리 판단] 우리 보고에 옮기자는 것은 제안이다. 비용 0원 옆에 불편을 숫자로 적어야 공정한 표가 된다.\n[가상] 표의 값은 모두 지어낸 것이다.\n" + SRC)


@D.add
def weight_(n, N):
    p = "wt"; els = D.chrome(n, N, "무게 바꿔 보기") + [D.H1(p, "점수가 같아도 무게를 바꾸면 1등이 바뀝니다")]
    els += [D.card(p, 110, 244, 520, 620, anim="rise", dur=0.45), T(p, 136, 262, 468, 50, "점수는 그대로 (5점 만점)", fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1)]
    els += table(p, 136, 330, [204, 132, 132], 100, [["", "가", "나"], ["접근성", "5", "2"], ["안전", "3", "5"], ["비용", "2", "4"]], fs=38)
    els.append(T(p, 136, 750, 468, 96, "견본(가상)", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, rd=0, anim="fade"))
    for k, (t, ws, va, vb) in enumerate([("접근성을 무겁게", (50, 30, 20), 3.8, 3.3), ("안전을 무겁게", (20, 50, 30), 3.1, 4.1)]):
        x = 650 + k * 590; o = dict(step=k + 1); sc = {"가": (5, 3, 2), "나": (2, 5, 4)}
        for nm, v in (("가", va), ("나", vb)): assert abs(sum(a * b for a, b in zip(ws, sc[nm])) / 100 - v) < 1e-9
        els += [D.card(p, x, 244, 570, 620, anim="rise", dur=0.45, **o), T(p, x + 26, 262, 518, 56, t, fs=38, color=ORG if k else NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=10 + k * 10, **o)]
        xx = x + 26
        for j, (nm, w) in enumerate(zip(("접근성", "안전", "비용"), ws)):
            bw = round(518 * w / 100); els.append(T(p, xx, 340, bw - 4, 90, "%s<br>%d" % (nm, w), fs=26, color=WHITE if j < 2 else NAVY, weight=800, align="center", valign="middle", fill=[NAVY, "#5B6B86", GRY2][j], radius=4, pad=0, lh=1.15, rd=0, anim="fade", **o)); xx += bw
        for j, (nm, v) in enumerate((("가", va), ("나", vb))):
            y = 474 + j * 130; win = v == max(va, vb)
            els += [T(p, x + 26, y, 60, 90, nm, fs=42, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade", **o), S(p, x + 96, y + 8, round(330 * v / 5), 74, GRN if win else GRY, shape="rect", radius=0, rd=0, anim="wipe", dur=0.6, delay=0.2 + j * 0.15, **o), T(p, x + 440, y, 104, 90, "%.1f" % v, fs=46, color=GRN if win else MUT, weight=900, align="right", valign="middle", lh=1.0, rd=0, anim="fade", **o)]
        els.append(T(p, x + 26, 750, 518, 90, "1등은 ‘%s’ — %.1f 대 %.1f" % ("가" if va > vb else "나", max(va, vb), min(va, vb)), fs=36, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.0, anim="fade", rk=11 + k * 10, **o))
    els += last(D.band(p, "합계 점수를 내려면, 무게를 누가 왜 그렇게 정했는지 먼저 적습니다", 3))
    return D.slide("weight", els, D.light_bg(n), "[말할 내용] 합계 점수는 객관적으로 보이지만, 무게를 정한 순간 결과도 거의 정해진다.\n[클릭] 처음 점수, 1 접근성을 무겁게, 2 안전을 무겁게, 3 결론 띠.\n"
        "[계산] 접근성 50 · 안전 30 · 비용 20: 가 (5×50+3×30+2×20)÷100=3.8, 나 (2×50+5×30+4×20)÷100=3.3. 접근성 20 · 안전 50 · 비용 30: 가 3.1, 나 4.1.\n"
        "[사실 · 초록] Rezaei 외(2021) 대학생 146명 — 사람은 여러 기준에 비슷한 무게를 주려는 버릇이 있고, 기준을 큰 갈래와 작은 갈래로 나누면 그 버릇이 다섯 방법 모두에서 줄었다.\n[사실 · 검색 요약] 영국 정부의 여러 기준 분석 안내는 무게를 정한 뒤 바꿔 보며 결과가 흔들리는지 보는 단계를 둔다.\n"
        "[언제 쓰나] 점수표로 고르는 심사 · 후보지 검토. 후보를 보기 전에 무게를 정하고, 두세 가지로 바꿔 본다.\n[피할 때] 안전처럼 바꿀 수 없는 조건은 점수로 섞지 말고 먼저 거르는 조건으로 뺀다.\n[Claude 에게 시킬 말] ‘이 점수표에서 무게를 세 가지로 바꿔 가며 순위를 계산해 줘. 1등이 바뀌면 어느 무게에서 바뀌는지 알려 줘.’\n[우리 판단] 결론 띠.\n" + SRC)


@D.add
def decoy(n, N):
    p = "dc"; els = D.chrome(n, N, "들러리 후보") + [D.H1(p, "고를 일이 없는 후보는 표에서 뺍니다")] + mock(p, "견본(가상) — 기체 세 가지 가운데 고르기")
    els += table(p, 136, 306, [208, 200, 200, 200], 88, [["", "가", "나", ("나′", "#5B6B86", WHITE)], ["비행 시간", "45분", "35분", ("33분", "#EEF1F6", MUT)], ["값", "900만", "600만", ("650만", "#EEF1F6", MUT)]], fs=32)
    els += [S(p, 740, 300, 206, 276, "transparent", shape="rect", radius=8, stroke=RED, sw=5, rd=0, step=1, anim="fade"),
            T(p, 136, 594, 808, 96, "나′는 나보다 짧게 날고 더 비쌉니다", fs=36, color=RED, weight=900, align="center", valign="middle", fill=PINK, radius=12, pad=0, lh=1.0, step=1, anim="fade"),
            T(p, 136, 712, 808, 134, "그런데도 곁에 있으면 ‘나’가 더 좋아 보일 수 있습니다", fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=16, lh=1.35, step=1, anim="fade")]
    els += panel(p, "견적 세 개를 채우려고 넣은 후보가 있는지 살필 때", "규정으로 견적 수가 정해졌을 때. 빼지 말고 왜 뒤지는지 한 줄 적습니다", "이 비교표에서 다른 후보보다 모든 기준이 같거나 뒤지는 후보를 찾아 줘. 있으면 어느 후보에 뒤지는지 알려 줘")
    els += last(D.band(p, "추천안을 돋보이게 하려고 못한 후보를 세우지 않습니다", 3))
    return D.slide("decoy", els, D.light_bg(n), "[말할 내용] 일부러 넣지 않아도 생긴다. 조사한 것을 다 올리다 보면 들러리가 섞인다.\n[클릭] 처음 표, 1 들러리 표시와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Dimara 외(2018) — 점 그래프로 고르는 실험에서 뒤지는 점을 화면에서 빼게 하자 이 쏠림이 크게 줄었다. 나은 후보를 돋보이게만 하면 줄기는 해도 없어지지 않았다.\n[사실 · 초록] Yang(2013) 학위 논문 — 그동안의 연구를 모으면 평균 14.7%쯤 더 고르게 했지만, 실험 방법 때문에 부풀려졌을 수 있다고 한다. 이 쏠림이 늘 나타나는 것은 아니다.\n"
        "[우리 판단] 결론 띠. 견적 수를 정한 규정이 있으면 규정이 먼저다. 견적 수 규정은 이 교안에서 확인하지 않았다.\n[가상] 값과 시간은 지어낸 것이다.\n" + SRC)


@D.add
def recommend(n, N):
    p = "rc"; els = D.chrome(n, N, "추천 한 줄") + [D.H1(p, "표 위에 추천과 까닭, 감수할 것을 먼저 적습니다")] + mock(p, "견본(가상) — 결재 문서의 첫머리")
    for k, (a, b, c, f) in enumerate([("추천", "나 — 안전 통제가 가장 쉬움", ORG, SOFT), ("까닭", "출입 통제 인원 2명 → 1명", NAVY, PALE), ("감수할 것", "가보다 가는 데 13분 더", RED, PINK)]):
        y = 306 + k * 96; o = dict(step=1, delay=round(k * 0.1, 2)); els += [T(p, 136, y, 190, 84, a, fs=33, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.0, anim="fade", **o), T(p, 336, y, 608, 84, b, fs=34, color=NAVY, weight=800, valign="middle", fill=f, radius=10, pad=18, lh=1.0, anim="fade", **o)]
    els += table(p, 136, 606, [208, 200, 200, 200], 62, [["", "가", ("나 추천", ORG, WHITE), "마"], ["통제 인원", "2명", ("1명", SOFT, NAVY), "2명"], ["이동", "12분", ("25분", SOFT, NAVY), "40분"], ["임차", "됨", ("됨", SOFT, NAVY), "협의 중"]], fs=30)
    els += panel(p, "결재 · 회의처럼 하나를 정해야 끝나는 자리", "판단을 위에서 하기로 했을 때. 이때는 기준마다 앞선 후보만 적습니다", "비교표 위에 추천 · 까닭 · 감수할 것을 한 줄씩 적어 줘. 까닭은 표에 있는 값만 쓰고, 감수할 것을 빼지 마")
    els += last(D.band(p, "단점을 먼저 적은 추천이 회의에서 덜 흔들립니다", 3))
    return D.slide("recommend", els, D.light_bg(n), "[말할 내용] 추천하는 쪽의 단점은 어차피 누군가 묻는다. 먼저 적은 쪽이 답을 준비한 쪽이다.\n[클릭] 처음 표만, 1 추천 세 줄과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹은 비교표에서 고르는 사람의 일을 대신 덜어 주라고 정리한다. 추천 한 줄을 적으라는 말은 아니다.\n[우리 판단] 추천 세 줄, 추천 열을 한 가지 색으로만 칠하는 것, 결론 띠. 연구로 확인한 문장이 아니다.\n[가상] 값은 지어낸 것이다.\n" + SRC)


@D.add
def phone(n, N):
    p = "ph"; els = D.chrome(n, N, "휴대폰에서") + [D.H1(p, "휴대폰에서는 두 후보씩 나란히 봅니다")]
    els += [D.card(p, 110, 244, 860, 630, anim="fade", dur=0.4)] + phone_(p, 140, 268, 380, 584)
    els += [T(p, 158, 296, 344, 60, "× 다섯 열을 그대로", fs=30, color=RED, weight=900, align="center", valign="middle", lh=1.0, anim="fade")]
    for r in range(6):
        for c in range(6): els.append(S(p, 160 + c * 57, 372 + r * 74, 52, 68, NAVY if r == 0 and c else (PALE if c == 0 else "#F3F5F9"), shape="rect", radius=2, rd=0, anim="fade")) if r else els.append(S(p, 160 + c * 57, 372, 52, 68, NAVY if c else WHITE, shape="rect", radius=2, rd=0, anim="fade"))
        for c in range(6): els.append(S(p, 172 + c * 57, 402 + r * 74, 28, 6, WHITE if r == 0 else GRY, shape="rect", radius=0, rd=0, anim="fade"))
    o = dict(step=1); els += phone_(p, 560, 268, 380, 584, **o) + [T(p, 578, 296, 344, 60, "○ 둘씩 골라 보기", fs=30, color=GRN, weight=900, align="center", valign="middle", lh=1.0, anim="fade", **o)]
    els += [T(p, 584, 370, 162, 72, "가 ▾", fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, rd=0, anim="fade", **o), T(p, 754, 370, 162, 72, "나 ▾", fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=8, pad=0, lh=1.0, rd=0, anim="fade", **o)]
    for k, (a, b, c) in enumerate([("이동", "12분", "25분"), ("통제 인원", "2명", "1명"), ("임차", "됨", "됨")]):
        y = 456 + k * 126; els += [T(p, 584, y, 332, 40, a, fs=26, color=MUT, weight=800, align="center", valign="middle", lh=1.0, rd=0, anim="fade", **o), T(p, 584, y + 42, 162, 70, b, fs=36, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=8, pad=0, lh=1.0, rd=0, anim="fade", **o), T(p, 754, y + 42, 162, 70, c, fs=36, color=NAVY, weight=900, align="center", valign="middle", fill=SOFT, radius=8, pad=0, lh=1.0, rd=0, anim="fade", **o)]
    els += panel(p, "단톡방 · 문자로 보내 휴대폰에서 읽을 비교표", "후보 전체의 순위를 한눈에 봐야 할 때. 표를 그림으로 만들지 말고 문서로 보냅니다", "이 비교표를 휴대폰 세로 화면용으로 바꿔 줘. 추천안과 다음 후보 둘만 나란히 놓고, 기준 이름은 두 칸 위에 한 줄로 적어 줘")
    els += last(D.band(p, "추천안과 그다음 후보, 둘만 보여도 고를 수 있습니다", 3))
    return D.slide("phone", els, D.light_bg(n), "[말할 내용] 다섯 열을 휴대폰에 넣으면 글자가 아니라 무늬가 된다.\n[클릭] 처음 다섯 열, 1 둘씩 보기와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹 — 휴대폰에서는 한 번에 두 개를 넘기 어렵다. 후보를 탭이나 목록으로 바꾸는 방법도 있지만, 기억에 기대야 해서 견주기에는 덜 좋다.\n[우리 판단] 추천안과 다음 후보를 먼저 보이는 것, 결론 띠. 표가 접히는 방식은 028 의 12장과 함께 본다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "드론 실기교육장 후보지를 한 장으로 견주어 봅니다")]
    els += [D.card(p, 110, 244, 1130, 620, anim="rise", dur=0.45), T(p, 134, 258, 1082, 64, "추천: 나 — 안전 통제가 쉽고, 가는 시간 13분을 더 감수", fs=33, color=NAVY, weight=900, valign="middle", fill=SOFT, radius=10, pad=18, lh=1.0, anim="fade", rk=1)]
    G = ("#EEF1F6", INK)
    els += table(p, 134, 334, [242, 210, 210, 210, 210], [62, 80, 80, 80, 80, 80], [["", ("지금 그대로", "#5B6B86", WHITE), "가", ("나 추천", ORG, WHITE), "마"], ["길이 × 폭", ("한 줄", *G), "90 × 40 m", ("100 × 50 m", SOFT, NAVY), "85 × 35 m"], ["학교에서", ("40분", *G), "12분", ("25분", SOFT, NAVY), "40분"], ["통제 인원", ("2명", *G), "2명", ("1명", SOFT, NAVY), "2명"], ["쓸 권리", ("있음", *G), "임차 됨", ("임차 됨", SOFT, NAVY), ("확인 중<br>담당 · 1. 15.", WHITE, ORG)], ["한 해 비용", ("0원", *G), "○○", ("○○", SOFT, NAVY), "○○"]], fs=28)
    els.append(T(p, 134, 804, 1082, 50, "모두 갖춤: 전기 · 화장실 · 주차 / 거른 곳: 다 · 바(길이), 라(폭)", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, rk=3, anim="fade"))
    els += [D.card(p, 1260, 244, 550, 620, step=1, anim="rise", dur=0.45), T(p, 1288, 262, 494, 56, "같은 틀로 바꿔 쓰기", fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=20)]
    for j, (a, b) in enumerate([("기체 · 장비 견적", "꼭 갖출 규격으로 먼저 거르기"), ("교육 일정 안", "‘작년 그대로’를 첫 열에"), ("강사 · 업체", "이름 대신 후보 1 · 2 · 3")]): els += [T(p, 1288, 336 + j * 172, 494, 56, a, fs=33, color=ORG, weight=900, valign="middle", lh=1.0, step=1, rk=21 + j * 2, anim="fade"), T(p, 1288, 394 + j * 172, 494, 90, b, fs=31, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=8, lh=1.3, step=1, rk=22 + j * 2, anim="fade")]
    els += last(D.band(p, "여기 있는 후보와 숫자는 모두 가상입니다. 틀만 가져다 씁니다", 2))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 앞의 열 가지가 이 한 장에 다 들어 있다. 하나씩 짚으며 찾아보게 한다.\n[클릭] 처음 한 장, 1 다른 자료에 옮기기, 2 결론 띠.\n"
        "[Claude 에게 시킬 말 — 한 번에] ‘첨부한 후보지 조사표로 비교표 한 장을 만들어 줘. 길이 80 m · 폭 35 m에 못 미치는 곳은 먼저 빼고 까닭을 아래에 적어 줘. 첫 열은 지금 그대로, 후보는 다섯까지, 모두 같은 줄은 아래 한 줄로 모으고, 모르는 칸은 확인 중 · 담당 · 날짜로 적어 줘. 맨 위에 추천 · 까닭 · 감수할 것을 한 줄씩 써 줘. 없는 값은 지어내지 마.’\n"
        "[조심할 것] 실제 후보지 · 견적 · 업체 이름은 공개 저장소의 교안에 넣지 않는다. 드론 메뉴의 「시설 · 부지 · 견적」이나 문서 메뉴에 둔다.\n[사실] 길이 80 m · 폭 35 m 이상은 무인멀티콥터 실기교육장 기준이다(고시 별표 4, 우리 자료 확인일 2026. 12. 3.).\n[우리 판단] 다섯 줄로 고른 기준과 차례.\n[확인 필요] 공역 · 비행 승인 · 토지 이용 제한은 후보지마다 따로 확인한다. 이 견본에는 넣지 않았다.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "비교표가 고르는 일을 어렵게 만드는 여섯 가지입니다")]
    xs = [("조사한 것을 모두 넣기", "다른 점이 묻힌다", "고르는 데 쓰인 줄만"), ("◎ ○ △ 로만 채우기", "얼마나 다른지 모른다", "숫자를 적고 기준 밝히기"), ("추천안만 길게 쓰기", "처음부터 기운 표가 된다", "칸마다 같은 길이로"), ("합계 점수로 끝내기", "무게가 숨는다", "무게와 정한 사람 적기"), ("단위를 섞어 쓰기", "월세와 연세를 견준다", "모두 한 해 값으로"), ("추천 없이 표만 올리기", "회의가 처음부터 다시", "추천 · 까닭 · 감수할 것")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 지난 비교표에서 모두 같은 줄을 지워 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지난 검토 보고의 비교표를 꺼내 여섯 가지에 비춰 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[Claude 에게 시킬 말 — 점검] ‘이 비교표를 봐 줘. 모두 같은 줄, 단위가 섞인 줄, 숫자 없이 좋다 · 나쁘다만 적은 칸, 다른 후보에 모두 뒤지는 후보를 찾아 줘.’\n"
        "[사실] 닐슨 노먼 그룹 — 값이 빠지거나 말이 제각각이면 견줄 수 없으니 같은 뜻은 같은 말로 적는다.\n[우리 판단] 여섯 가지를 고른 것.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 비교표 안내 — 다섯 개까지 · 후보는 열 · 빠진 값 · 휴대폰은 둘씩<br>실기교육장 길이 80 m · 폭 35 m — 우리 공개 자료(고시 별표 4, 2026. 12. 3. 확인)", NAVY), ("연구 초록만", "따로와 나란히(1999 · 2004) · 비교표 도구(2000) · 보여 주는 모양(1977)<br>빠진 정보(1991) · 비슷한 무게(2021) · 들러리 후보(2013 · 2018)", NAVY),
            ("검색 요약", "중고 사전 실험(1996) — 어느 쪽이 높았는지만 싣고 금액은 싣지 않음<br>영국 정부의 ‘지금 그대로’ 안과 무게 바꿔 보기 — 우리나라 규정이 아님", "#7C8AA3"), ("우리가 정한 것", "추천 · 까닭 · 감수할 것 세 줄, ‘확인 중’에 담당과 날짜, 같은 줄 모으기<br>견본의 후보 · 숫자는 모두 가상 — 실제 후보지와 견적이 아님", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 29. — 견적 수 · 계약 규정은 이 교안에서 확인하지 않았습니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] nngroup.com/articles/comparison-tables.\n[초록] doi.org/10.1037/0033-2909.125.5.576 · doi.org/10.1037/0022-3514.86.5.680 · doi.org/10.1287/mksc.19.1.4.15178 · doi.org/10.1086/208672 · doi.org/10.1086/208572 · doi.org/10.1002/bdm.2262 · doi.org/10.1109/tvcg.2018.2865233 · hdl.handle.net/1813/34085.\n"
        "[검색 요약] doi.org/10.1006/obhd.1996.0077(Hsee 1996) · 영국 재무부 The Green Book 과 여러 기준 분석 안내(gov.uk, 열리지 않음).\n[다음에 볼 것] 실제 검토 보고의 비교표를 받으면 이름을 가리고 고치기 전 · 후 견주기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
