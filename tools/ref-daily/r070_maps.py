#!/usr/bin/env python3
# 레퍼런스 070 · 지도와 약도 — 2026-12-31 (UI · UX 레퍼런스 교안 24회차 · 갈래 U1 길 찾기 2편: 지도 · 약도 · 배치도)
# 원문 읽음(2026-12-31): 닐슨 노먼 그룹 「Maps and Location Finders on Mobile Devices」, 다중이용업소법 시행규칙 별표 2의2(시행 2026. 7. 1. 판, 국가법령정보센터).
# 초록만: Levine(1982) · Levine 외(1984) · Aubrey 외(1994) · Agrawala · Stolte(2001) · Daniel 외(2003) · Tom · Denis(2004) · Smets 외(2008) · Akella(2009) · Tom · Tversky(2011) · McKenzie · Klippel(2016) · Hamburger 외(2022) · Bai 외(2023).
# 검색 요약: 런던 보행 안내 지도(Legible London).
# 겹침 대조: 045의 9 · 10장(벽에 붙이는 갈림길 화살표), 003 · 007(통계 지도), 018 · 021(화면 안의 길 찾기). 되풀이하지 않고 쪽 번호로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("070", "레퍼런스 070 · 지도와 약도 — 필요한 길만 남기고, 보는 쪽을 위로",
         "쓰임으로 고르기 · 길 하나만 남기기 · 글과 표지물 · 모퉁이 고르기 · 보는 쪽을 위로 · 현위치에 방향 · 움직일 때와 지휘할 때 · 기호에 이름 · 걷는 시간 · 피난안내도", "레퍼런스 070 · 지도와 약도",
         name="화면 만들기 — 지도와 약도 그리기: 오는 길 · 배치도 · 피난안내도 (070)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: 닐슨 노먼 그룹 「휴대폰의 지도와 위치 찾기」 · 다중이용업소법 시행규칙 별표 2의2. 초록만: Levine(1982) · Levine 외(1984) · Aubrey 외(1994) · Agrawala · Stolte(2001) · Daniel 외(2003) · Tom · Denis(2004) · Smets 외(2008) · Akella(2009) · Tom · Tversky(2011) · McKenzie · Klippel(2016) · Hamburger 외(2022) · Bai 외(2023). 검색 요약: 런던 보행 안내 지도."
SCOPE = "[확인 범위] 연구는 대학 구내 · 도심 · 지하철역 모형 · 가상 공간에서 잰 것이다. 우리 학교나 재난 현장에서 잰 것이 아니다. 견본의 길 · 건물 · 거리는 모두 가상이며 우리 학교의 실제 위치가 아니다."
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


def road(p, x, y, w, h, c=GRY2, **kw):
    o = dict(anim="fade"); o.update(kw); return S(p, x, y, w, h, c, shape="rect", radius=0, rd=0, **o)


def place(p, x, y, w, h, t, c=NAVY, k=WHITE, fs=26, **kw):
    """지도 위의 곳 — 이름을 그 자리에 적는다"""
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, h, t, fs=fs, color=k, weight=800, align="center", valign="middle", fill=c, radius=8, pad=2, lh=1.15, rd=0, **o)


def you(p, cx, cy, d="▲", r=30, c=ORG, **kw):
    """현위치 — 동그라미 안의 화살표가 보는 쪽"""
    o = dict(anim="fade"); o.update(kw)
    return S(p, cx - r, cy - r, r * 2, r * 2, c, html="<b>" + d + "</b>", fs=int(r * 0.95), shape="ellipse", radius=0, rd=0, **o)


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 070 · 2026. 12. 31.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "지도와<br>약도 그리기", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "필요한 길만 남기고,<br>보는 쪽을 위로 둡니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    G = "#24375A"
    els += [road(p, 1190, 200, 40, 690, G), road(p, 1040, 430, 770, 40, G), road(p, 1040, 700, 770, 40, G), road(p, 1600, 200, 40, 690, G),
            S(p, 1196, 436, 28, 400, ORG, shape="rect", radius=0, rd=0, anim="fade", delay=0.5), S(p, 1196, 436, 420, 28, ORG, shape="rect", radius=0, rd=0, anim="wipe", dur=0.7, delay=0.8),
            place(p, 1260, 494, 190, 74, "편의점", "#33527F", fs=32, delay=0.4), place(p, 1620, 400, 190, 100, "교육장", WHITE, NAVY, 38, delay=1.1), you(p, 1210, 850, r=42), place(p, 1270, 820, 170, 60, "지금 여기", "#0C1B33", AMB, 32),
            T(p, 1390, 910, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o)]
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 교육장 오는 길을 전화로 설명해 본 사람이 몇인지 손을 들게 한다.\n[함께 볼 것] 갈림길마다 벽에 붙이는 화살표는 045의 9 · 10쪽, 군 · 구별 건수를 색으로 칠하는 지도는 007의 11쪽.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "지도는 많이 담기보다, 보자마자 방향이 맞게 그립니다")]
    G = [("덜어 내기", NAVY, ["쓰임을 하나로 정하기", "지나는 길만 남기기", "기호에는 이름을 적기"]), ("말로 잇기", ORG, ["보이는 것 + 할 동작", "도는 쪽 모퉁이를 짚기", "거리는 걷는 시간으로"]), ("방향 맞추기", GRN, ["보는 쪽을 지도 위로", "현위치에 보는 방향", "지휘할 때는 북쪽 위"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "보는 사람이 머릿속에서 지도를 돌리지 않게 합니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘보는 쪽을 위로’다.\n[클릭] 1 덜어 내기, 2 말로 잇기, 3 방향 맞추기, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것, 제목, 결론 띠.\n" + SRC)


@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "쓰임으로 고르기") + [D.H1(p, "무엇에 쓰는 지도인지 하나만 정하고 그립니다")] + mock(p, "묻는 말이 다르면 그림도 다릅니다")
    R = [("어떻게 가요?", "오는 길 약도", "길 하나, 표지물 셋", NAVY), ("어디에 있어요?", "배치도", "건물과 방, 현위치", ORG), ("어떻게 나가요?", "피난안내도", "비상구와 동선", RED), ("지금 어때요?", "상황도", "북쪽 위, 시각 적기", GRN)]
    els += table(p, 136, 306, [274, 262, 272], [60, 118, 118, 118, 118], [["묻는 말", "그릴 것", "남길 것"]] + [[a, (b, WHITE, c), d] for a, b, d, c in R], fs=30, rd=1)
    for k, e in enumerate(els[-15:]): e["rk"] = k + 1
    els += panel(p, "안내문 · 교안 · 보고서에 지도를 넣기 전. 받는 사람이 무엇을 물을지 먼저 적습니다", "곳이 하나뿐인데 화면을 지도로 채울 때. 휴대폰에서는 주소와 목록이 먼저, 지도는 눌러서 엽니다", "이 안내문을 받는 사람이 길에 대해 물을 것을 세 가지 적어 줘. 지도가 필요한 물음과 글로 충분한 물음을 나누고, 지도는 하나만 골라 무엇을 남길지 알려 줘")
    els += last(D.band(p, "한 장으로 네 가지에 다 답하려 하면 아무 데도 답하지 못합니다", 3))
    return D.slide("choose", els, D.light_bg(n), "[말할 내용] 우리 학교 배치도를 약도 대신 보낸 적이 있는지 묻는다.\n[클릭] 처음 네 물음, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 휴대폰에서 가게를 찾게 한 시험에서, 지도를 크게 둔 화면은 화면을 내리려다 지도가 움직이고 좁은 점을 잘못 눌러 더 오래 걸렸다. 사람들은 지도가 좋다고 말했지만, 지도가 없는 화면에서 지도를 달라고 한 사람은 없었다. 목록을 먼저 보이고 지도는 고르게 하라고 한다.\n"
        "[읽는 법] 여러 가게 가운데 하나를 고르는 일의 결과다. 한 곳으로 오는 약도가 필요 없다는 뜻이 아니다.\n[우리 판단] 네 물음과 표, 결론 띠.\n" + SRC)


@D.add
def simplify(n, N):
    p = "sf"; els = D.chrome(n, N, "길 하나만 남기기") + [D.H1(p, "오는 길 약도에는 지나는 길만 남깁니다")] + mock(p, "견본(가상) — 역에서 교육장까지")
    # 왼쪽: 모든 길
    els += [T(p, 136, 304, 396, 48, "× 길을 모두 그렸다", fs=30, color=RED, weight=900, valign="middle", lh=1.0, rk=1, anim="fade"), S(p, 136, 360, 396, 488, PINK, radius=12, stroke=RED, sw=2, rd=0, anim="fade")]
    for x in (160, 262, 364, 466): els.append(road(p, x, 362, 14, 484))
    for y in (402, 470, 560, 640, 712, 790): els.append(road(p, 138, y, 392, 14))
    for x, y, t in ((178, 420, "약국"), (280, 420, "마트"), (382, 420, "교육장"), (178, 504, "서점"), (280, 504, "편의점"), (382, 504, "병원"), (178, 582, "식당"), (280, 582, "은행"), (382, 582, "카페"), (178, 658, "학원"), (382, 658, "빵집"), (280, 734, "역"), (178, 734, "꽃집")): els.append(T(p, x, y, 84, 40, t, fs=24, color=SLT, weight=700, valign="middle", lh=1.0, rd=0, anim="fade"))
    o = dict(step=1)
    els += [T(p, 548, 304, 396, 48, "○ 지나는 길만 남겼다", fs=30, color=GRN, weight=900, valign="middle", lh=1.0, rk=2, anim="fade", **o), S(p, 548, 360, 396, 488, MINT, radius=12, stroke=GRN, sw=2, rd=0, anim="fade", **o),
            road(p, 604, 480, 24, 290, ORG, **o), S(p, 604, 480, 236, 24, ORG, shape="rect", radius=0, rd=0, anim="wipe", dur=0.6, delay=0.2, **o),
            place(p, 566, 768, 116, 62, "역 2번", NAVY, fs=28, **o), place(p, 646, 520, 130, 60, "편의점", SLT, fs=28, **o), place(p, 646, 616, 130, 60, "은행", GRY, INK, fs=28, **o), place(p, 780, 400, 150, 76, "교육장", RED, fs=34, **o),
            T(p, 566, 400, 200, 60, "4분", fs=44, color=ORG, weight=900, valign="middle", lh=1.0, rd=0, anim="fade", **o),
            T(p, 700, 770, 236, 60, "은행 지나 편의점에서<br>오른쪽", fs=24, color=GRN, weight=800, align="center", valign="middle", lh=1.25, rk=3, anim="fade", **o)]
    els += panel(p, "처음 오는 사람에게 보내는 안내문. 길 하나에 표지물 두세 개면 됩니다", "길 길이와 각도가 실제와 많이 다른데 말하지 않을 때. ‘실제 거리와 다름’이라고 적습니다", "이 지도에서 역부터 교육장까지 지나는 길만 남겨 약도로 다시 그려 줘. 꺾는 곳마다 표지물 하나를 적고, 나머지 길과 가게 이름은 지워 줘. 걷는 시간을 크게 적어 줘")
    els += last(D.band(p, "손으로 약도를 그려 주듯, 지나며 볼 것만 그립니다", 3))
    return D.slide("simplify", els, D.light_bg(n), "[말할 내용] 왼쪽 그림에서 교육장을 찾게 하고, 몇 초 걸렸는지 묻는다.\n[클릭] 처음 왼쪽, 1 오른쪽과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Agrawala · Stolte(2001, 스탠퍼드대) — 사람이 손으로 그린 약도에서 덜어 내는 방식을 찾아 길 안내 지도를 저절로 그리게 했다. 쓴 사람 2,200명 넘게 의견을 냈고, 거의 모두가 보통의 컴퓨터 지도만 쓰는 것보다 낫다고 했다.\n"
        "[읽는 법] 자동차 길 안내였고, 마음에 드는지를 물은 것이지 길을 잃는 횟수를 잰 것이 아니다.\n[우리 판단] 견본, ‘표지물 두세 개’, 결론 띠.\n" + SRC)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "글로 적는 길") + [D.H1(p, "길은 ‘보이는 것’과 ‘할 동작’을 짝지어 적습니다")] + mock(p, "견본(가상) — 같은 길을 글로 적으면")
    els += [hd(p, 304, "× 거리와 방위만", RED, rk=1)] + msg(p, 136, 358, 808, 118, "역에서 북쪽으로 240m 간 뒤 동쪽으로 60m 이동하면 도착합니다.", False, 30, rk=2)
    els += [hd(p, 496, "○ 보이는 것 + 할 동작", GRN, step=1, rk=3)]
    R = [("역 2번 출구", "나와서 그대로 걷기"), ("은행", "지나치기"), ("편의점", "그 앞에서 오른쪽으로"), ("붉은 벽돌 건물", "여기입니다")]
    for k, (a, b) in enumerate(R): els += row(p, 552 + k * 76, a, b, GRN, h=66, wa=270, f=MINT, rk=4 + k * 2, step=1, delay=round(k * 0.08, 2))
    els += panel(p, "문자 · 전화로 길을 알려 줄 때. 약도 옆에 함께 적으면 지도를 못 읽는 사람도 옵니다", "바뀌기 쉬운 것을 표지물로 쓸 때. 현수막 · 세워 둔 차 · 공사 가림막", "역에서 교육장까지 오는 길을 네 줄로 적어 줘. 한 줄에 보이는 것 하나와 할 동작 하나만. 몇 미터나 동쪽 · 북쪽 같은 말은 빼고, 지나치면 보이는 것도 한 줄 더해 줘")
    els += last(D.band(p, "마지막 줄에는 ‘이것이 보이면 지나친 것입니다’를 적습니다", 3))
    return D.slide("words", els, D.light_bg(n), "[말할 내용] 옆 사람에게 화장실 가는 길을 두 문장으로 말하게 하고, 보이는 것이 들어갔는지 센다.\n[클릭] 처음 나쁜 글, 1 고친 글과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Daniel 외(2003) — 대학 구내에서 길을 모르는 사람에게 좋은 설명, 나쁜 설명, 꼭 필요한 것만 남긴 설명을 주고 걷게 했다. 좋은 설명과 줄인 설명이 나쁜 설명보다 나았다(멈춘 횟수 · 방향 틀림 · 걸린 시간). 잘 통하는 까닭은 동작을 표지물에 이어 주기 때문이었다.\n"
        "[사실 · 초록] Tom · Denis(2004) — 도로 이름보다 표지물로 적은 길 설명을 더 빨리 읽고 더 잘 기억했다.\n"
        "[우리 판단] 네 줄 견본, 지나쳤을 때의 한 줄, 결론 띠. 지나친 표시를 적는 효과는 이번에 확인한 연구가 아니다.\n[계산] 240m + 60m = 300m. 분당 75m로 걸으면 4분(11쪽).\n" + SRC)


@D.add
def corner(n, N):
    p = "cn"; els = D.chrome(n, N, "표지물 고르기") + [D.H1(p, "도는 쪽 모퉁이에 있는 것을 표지물로 씁니다")] + mock(p, "견본(가상) — 아래에서 올라와 오른쪽으로 돌 때")
    els += [road(p, 136, 520, 808, 90), road(p, 495, 312, 90, 536), S(p, 526, 555, 28, 230, ORG, shape="rect", radius=0, rd=0, anim="fade"), S(p, 526, 552, 330, 28, ORG, shape="rect", radius=0, rd=0, anim="wipe", dur=0.6, delay=0.2), T(p, 850, 530, 70, 72, "▶", fs=46, color=ORG, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade", delay=0.6), you(p, 540, 806, r=36)]
    els += [place(p, 160, 340, 300, 140, "빵집", GRY2, SLT, 34), place(p, 160, 650, 300, 140, "약국", GRY2, SLT, 34), place(p, 624, 340, 300, 140, "은행", MINT, GRN, 38, step=1), place(p, 624, 650, 300, 140, "편의점", GRN, WHITE, 38, step=1),
            T(p, 624, 796, 300, 48, "○ 도는 쪽에 있다", fs=27, color=GRN, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=2), T(p, 160, 796, 300, 48, "길 건너 쪽에 있다", fs=27, color=MUT, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=1)]
    els += panel(p, "꺾는 곳마다 표지물 하나. 글씨가 크거나 색 · 모양이 남다른 것을 고릅니다", "같은 이름이 둘 있을 때. 같은 편의점이 앞뒤로 있으면 ‘두 번째’라고 적거나 다른 것을 씁니다", "이 교차로 사진에서 오른쪽으로 돌 때 쓸 표지물 후보를 찾아 줘. 도는 쪽 모퉁이에 있는 것을 먼저 보고, 간판이 크고 하나뿐인 것을 골라 까닭을 적어 줘")
    els += last(D.band(p, "눈에 띄고, 하나뿐이고, 도는 쪽에 있는 것 — 셋을 다 보고 고릅니다", 3))
    return D.slide("corner", els, D.light_bg(n), "[말할 내용] 네 모퉁이 가운데 무엇을 말해 줄지 먼저 고르게 한 뒤 클릭한다.\n[클릭] 처음 교차로, 1 도는 쪽 두 곳과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Hamburger 외(2022) — 네 번의 실험에서 사람들은 길을 알려 줄 때 도는 쪽 길가에 있는 표지물을 꾸준히 골랐다. 서 있는 자리에 따라 꺾기 전 것과 뒤 것 가운데 고르는 것이 달라졌다.\n"
        "[읽는 법] 사람들이 무엇을 고르는지 본 것이다. 그것을 쓰면 길을 덜 잃는지는 이 초록에 없다.\n"
        "[사실 · 초록] Tom · Tversky(2011) — 표지물이냐 도로 이름이냐보다 생생하고 남다른 이름인지가 기억을 더 좌우했다.\n[우리 판단] 하나뿐인 것을 고르라는 조건과 결론 띠.\n" + SRC)


def hall(p, x, y, flip, c, **kw):
    """가로 392 × 세로 330 배치도. 정문 = 지금 여기. flip 이면 거꾸로(180도) 붙인 것"""
    W, H = 392, 330; e = [S(p, x, y, W, H, WHITE, radius=10, stroke=c, sw=3, rd=0, anim="fade", **kw)]
    B = [(24, 24, 150, 96, "강의실", BLU2, WHITE), (218, 24, 150, 96, "교육장", GRN, WHITE), (24, 150, 150, 70, "사무실", GRY2, INK)]
    for bx, by, w, h, t, f, k in B:
        if flip: bx, by = W - bx - w, H - by - h
        e.append(place(p, x + bx, y + by, w, h, t, f, k, 28, **kw))
    yx, yy = (W / 2, H - 50) if not flip else (W / 2, 50)
    e.append(you(p, int(x + yx), int(y + yy), "▼" if flip else "▲", 32, **kw)); return e


@D.add
def align(n, N):
    p = "al"; els = D.chrome(n, N, "보는 쪽을 위로") + [D.H1(p, "붙이는 지도는 지금 보는 쪽이 위로 오게 합니다")] + mock(p, "견본(가상) — 정문에 서서 건물을 보고 있다. 교육장은 오른쪽 앞")
    els += [T(p, 136, 304, 396, 48, "× 거꾸로 붙였다", fs=30, color=RED, weight=900, valign="middle", lh=1.0, rk=1, anim="fade")] + hall(p, 138, 358, True, RED)
    els += [T(p, 138, 696, 392, 60, "지도에서는 왼쪽 아래", fs=30, color=RED, weight=800, align="center", valign="middle", lh=1.2, fill=PINK, radius=10, pad=4, rk=2, anim="fade")]
    els += [T(p, 550, 304, 396, 48, "○ 보는 쪽이 위", fs=30, color=GRN, weight=900, valign="middle", lh=1.0, rk=3, step=1, anim="fade")] + hall(p, 552, 358, False, GRN, step=1)
    els += [T(p, 552, 696, 392, 60, "지도에서도 오른쪽 위", fs=30, color=GRN, weight=800, align="center", valign="middle", lh=1.2, fill=MINT, radius=10, pad=4, rk=4, step=1, anim="fade"),
            T(p, 136, 776, 808, 72, "같은 지도를 여러 벽에 붙이면, 벽마다 돌려서 뽑습니다", fs=30, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=8, lh=1.2, rk=5, step=1, anim="fade")]
    els += panel(p, "복도 · 현관 · 교육장 벽에 붙이는 배치도와 피난안내도. 붙일 벽 앞에 서서 확인합니다", "북쪽을 위로 둬야 한다며 그대로 붙일 때. 표지물을 넣어도 방향이 어긋나면 도움이 사라질 수 있습니다", "이 배치도를 네 벽에 붙일 거야. 벽마다 보는 쪽이 위로 오게 돌린 네 장을 만들어 줘. 글자는 바로 읽히게 두고, 현위치는 장마다 그 벽 자리로 바꿔 줘")
    els += last(D.band(p, "지도를 돌리지 않으면 보는 사람이 머릿속에서 돌려야 합니다", 3))
    return D.slide("align", els, D.light_bg(n), "[말할 내용] 왼쪽 지도만 띄우고 교육장이 어느 쪽인지 손으로 가리키게 한다. 갈리면 성공이다.\n[클릭] 처음 거꾸로 붙인 것, 1 맞춘 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Levine(1982) — 현위치 지도에 권한 다섯 가지: 땅과 지도에 같은 이름표, 모양이 한쪽으로 다른 곳 가까이 두기, 지도와 땅이 맞물리게 보이는 현위치 표시, 지도를 땅과 같은 방향으로 맞추기, 이런 도움을 겹쳐 쓰기. 이를 어기면 지도가 오히려 잘못 이끌 수 있다고 했다. Levine 외(1984)는 큰 건물 안에서 길을 찾게 한 실험으로 두는 자리와 방향에 따라 쓰기 쉬움이 달라짐을 확인했다.\n"
        "[사실 · 초록] Aubrey 외(1994) — 180도 거꾸로 된 지도에서는 더 오래 걸리고 더 많이 틀렸고, 나이 든 사람이 특히 그랬다.\n"
        "[사실 · 초록] McKenzie · Klippel(2016) — 가상 공간 아홉 곳에서, 어긋난 지도는 표지물이 주는 도움을 없앨 수 있었다.\n"
        "[검산] 오른쪽 앞(오른쪽 위)을 180도 돌리면 왼쪽 아래다. 견본의 두 그림이 그렇다.\n[우리 판단] 벽마다 돌려 뽑기와 결론 띠.\n" + SRC)


@D.add
def here(n, N):
    p = "hr"; els = D.chrome(n, N, "현위치 표시") + [D.H1(p, "현위치에는 점만 찍지 말고 보는 방향을 넣습니다")] + mock(p, "견본(가상) — 표시만 바꾼 두 가지")
    for k, (x, c, t, d, st) in enumerate([(138, RED, "× 점만 있다", "어느 쪽을 보고 있는지<br>스스로 맞춰야 한다", 0), (552, GRN, "○ 방향이 있다", "화살표가 가리키는 쪽이<br>지금 보이는 벽", 1)]):
        o = dict(step=st) if st else {}
        els += [T(p, x, 304, 392, 48, t, fs=30, color=c, weight=900, valign="middle", lh=1.0, rk=k * 3 + 1, anim="fade", **o), S(p, x, 358, 392, 300, WHITE, radius=12, stroke=c, sw=3, rd=0, anim="fade", **o), road(p, x + 3, 478, 386, 60, PALE, **o), road(p, x + 166, 361, 60, 294, PALE, **o)]
        if st:
            els += [you(p, x + 196, 508, "▲", 50, step=1), T(p, x + 96, 370, 200, 56, "보는 쪽", fs=28, color=ORG, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade", step=1), T(p, x + 262, 484, 126, 50, "지금 여기", fs=27, color=INK, weight=800, valign="middle", lh=1.0, rd=0, anim="fade", step=1)]
        else: els += [S(p, x + 174, 486, 44, 44, RED, shape="ellipse", radius=0, rd=0, anim="fade"), T(p, x + 250, 484, 130, 50, "현위치", fs=27, color=INK, weight=800, valign="middle", lh=1.0, rd=0, anim="fade")]
        els.append(T(p, x, 672, 392, 92, d, fs=29, color=c, weight=800, align="center", valign="middle", lh=1.3, rk=k * 3 + 2, anim="fade", **o))
    els += [T(p, 136, 778, 808, 70, "표시는 지도에서 가장 크고 진하게, 색은 하나만", fs=30, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=8, lh=1.2, step=1, anim="fade", rk=9)]
    els += panel(p, "복도가 비슷비슷한 건물, 지하, 층마다 같은 모양인 곳", "한 장을 여러 벽에 그대로 복사해 붙일 때. 현위치가 틀린 지도는 없는 것보다 나쁩니다", "이 배치도의 현위치 점을 방향이 보이는 표시로 바꿔 줘. 보는 쪽에 화살표를 넣고 ‘지금 여기’라고 적어 줘. 지도 안에서 그 표시만 주황으로 하고 나머지는 회색으로 낮춰 줘")
    els += last(D.band(p, "‘여기’와 함께 ‘어느 쪽을 보고 있나’까지 알려 줍니다", 3))
    return D.slide("here", els, D.light_bg(n), "[말할 내용] 지하철 출구에서 휴대폰을 들고 한 바퀴 돌아 본 적이 있는지 묻는다.\n[클릭] 처음 점만, 1 방향이 있는 표시와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Bai 외(2023) — 컴퓨터로 만든 지하철역에서, 방향을 더한 현위치 표시를 본 쪽이 더 짧은 시간에 더 정확하게 목적지 방향을 맞혔다. 지도가 단순하든 복잡하든 나아졌다.\n"
        "[우리 판단] 색 하나만 쓰기, 표시 크기, ‘틀린 지도는 없는 것보다 나쁘다’, 결론 띠. \n" + SRC)


@D.add
def northup(n, N):
    p = "nu"; els = D.chrome(n, N, "움직일 때와 지휘할 때") + [D.H1(p, "가는 사람은 앞이 위, 지휘하는 사람은 북쪽이 위입니다")] + mock(p, "견본(가상) — 같은 현장, 두 사람의 지도")
    els += [T(p, 138, 304, 392, 52, "들어가는 대원", fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, rk=1, anim="fade"), S(p, 138, 366, 392, 312, WHITE, radius=12, stroke=ORG, sw=3, rd=0, anim="fade"),
            road(p, 306, 369, 56, 306, PALE), S(p, 322, 460, 24, 170, ORG, shape="rect", radius=0, rd=0, anim="fade"), place(p, 252, 384, 164, 66, "302호", RED, fs=32), you(p, 334, 640, "▲", 30), T(p, 394, 520, 130, 60, "앞으로", fs=30, color=ORG, weight=900, valign="middle", lh=1.0, rd=0, anim="fade"),
            T(p, 138, 692, 392, 156, "앞이 위<br><b>왼쪽 · 오른쪽을 바로 안다</b>", fs=30, color=INK, weight=700, align="center", valign="middle", lh=1.5, fill=SOFT, radius=12, pad=8, rk=2, anim="fade")]
    o = dict(step=1)
    els += [T(p, 552, 304, 392, 52, "지휘하는 사람", fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, rk=3, anim="fade", **o), S(p, 552, 366, 392, 312, WHITE, radius=12, stroke=NAVY, sw=3, rd=0, anim="fade", **o),
            S(p, 660, 436, 176, 160, GRY2, radius=4, shape="rect", rd=0, anim="fade", **o), T(p, 660, 486, 176, 60, "본관", fs=32, color=INK, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade", **o),
            place(p, 566, 486, 86, 60, "1조", ORG, fs=30, **o), place(p, 844, 486, 86, 60, "2조", ORG, fs=30, **o), place(p, 704, 606, 88, 58, "지휘", NAVY, fs=30, **o), T(p, 860, 374, 74, 58, "북 ▲", fs=27, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade", **o),
            T(p, 552, 692, 392, 156, "북쪽이 위<br><b>모두가 같은 그림을 본다</b>", fs=30, color=INK, weight=700, align="center", valign="middle", lh=1.5, fill=PALE, radius=12, pad=8, rk=4, anim="fade", **o)]
    els += panel(p, "드론 화면과 상황판을 함께 볼 때. 누가 보는 지도인지 정하고 방향을 고릅니다", "무전으로 ‘왼쪽’이라고만 할 때. 두 지도의 왼쪽이 다릅니다. ‘본관 동쪽’처럼 부릅니다", "이 현장 그림을 두 장으로 만들어 줘. 하나는 들어가는 사람이 볼 것으로 앞이 위, 하나는 지휘하는 사람이 볼 것으로 북쪽이 위. 두 장의 건물 이름과 번호는 똑같이 적어 줘")
    els += last(D.band(p, "방향이 다른 지도를 함께 쓰면, 부르는 이름은 하나로 맞춥니다", 3))
    return D.slide("northup", els, D.light_bg(n), "[말할 내용] 드론 조종자가 말한 ‘오른쪽’을 지휘소에서 거꾸로 알아들은 적이 있는지 묻는다.\n[클릭] 처음 대원 지도, 1 지휘 지도와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Smets 외(2008, 네덜란드 TNO) — 현장대원의 수색 · 구조를 다룬 논문의 초록에, 북쪽이 위인 지도는 전체 상황을 그리는 데 좋고 앞이 위인 지도는 길을 가는 데 좋은 편이라고 적혀 있다. 이 논문이 직접 잰 결과값은 초록에 없다.\n"
        "[확인 필요] 현장 상황도의 방위 · 구역 이름(예: 방면 부호)은 우리 교재와 표준작전절차를 따른다. 이 장은 그 규정을 대신하지 않는다.\n[우리 판단] 견본, 부르는 이름 맞추기, 결론 띠.\n" + SRC)


@D.add
def symbols(n, N):
    p = "sy"; els = D.chrome(n, N, "기호에 이름") + [D.H1(p, "기호만 두지 말고 이름을 바로 옆에 적습니다")]
    els += [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, "재난 지도 기호를 소방관 50명에게 물었더니 (미국, 2009)", fs=26, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=1)]
    for k in range(28):
        r, c = divmod(k, 7); ok = k >= 22; els.append(S(p, 148 + c * 113, 316 + r * 74, 96, 60, GRN if ok else GRY2, html="<b>" + ("○" if ok else "×") + "</b>", fs=30, color=WHITE if ok else RED, shape="rect", radius=8, rd=0, anim="fade", delay=round(k * 0.015, 2)))
    els += [T(p, 136, 622, 330, 104, "28개 중 22개", fs=48, color=RED, weight=900, valign="middle", lh=1.0, anim="fade", rk=2), T(p, 476, 622, 468, 104, "뜻을 맞힌 사람이<br>기준 85%에 못 미침", fs=32, color=NAVY, weight=800, valign="middle", lh=1.3, anim="fade", rk=3)]
    o = dict(step=1)
    els += [place(p, 136, 744, 120, 104, "▲", RED, fs=48, **o), T(p, 266, 744, 200, 104, "× 무엇인지<br>찾아봐야 한다", fs=27, color=RED, weight=800, valign="middle", lh=1.3, anim="fade", rk=4, **o), place(p, 490, 744, 120, 104, "▲", GRN, fs=48, **o), place(p, 610, 744, 160, 104, "소화전", MINT, GRN, 36, **o), T(p, 784, 744, 160, 104, "○ 바로<br>읽힌다", fs=27, color=GRN, weight=800, valign="middle", lh=1.3, anim="fade", rk=5, **o)]
    els += panel(p, "배치도 · 상황도 · 드론 지도의 모든 표시. 자리가 좁으면 번호를 붙이고 옆에 목록을 둡니다", "기호 설명을 지도 아래 구석에 몰아 둘 때. 눈이 지도와 설명 사이를 오갑니다", "이 지도에서 기호 설명 칸을 없애고 이름을 기호 옆에 직접 적어 줘. 겹치면 1, 2, 3 번호로 바꾸고 오른쪽에 번호 목록을 둬 줘. 같은 뜻은 같은 색과 모양으로 맞춰 줘")
    els += last(D.band(p, "소방관도 기호만 보고는 잘 맞히지 못했습니다. 이름을 함께 적습니다", 3))
    return D.slide("symbols", els, D.light_bg(n), "[말할 내용] 우리 도면의 기호 하나를 가리고 무엇인지 물어본다.\n[클릭] 처음 스물여덟 칸, 1 나쁜 표시와 바른 표시 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Akella(2009) — 미국의 재난 지도 기호 28개(사건 15 · 대응 13)를 캘리포니아 소방관 50명에게 보이고 뜻을 적게 했다. 22개가 기준으로 삼은 이해도 85%에 이르지 못했다. 28 − 22 = 6개만 기준을 넘었다.\n"
        "[읽는 법] 미국 기호다. 우리 소방시설 도시기호를 잰 것이 아니다. 칸의 차례는 뜻이 없고 개수만 맞췄다.\n"
        "[확인 필요] 이름을 옆에 적으면 얼마나 나아지는지는 이 연구에 없다. 설계 도면의 법정 도시기호는 정해진 기호를 그대로 쓴다.\n[우리 판단] 이름을 함께 적으라는 처방과 결론 띠.\n" + SRC)


@D.add
def walk(n, N):
    p = "wk"; els = D.chrome(n, N, "걷는 시간") + [D.H1(p, "거리는 미터보다 ‘걸어서 몇 분’으로 적습니다")] + mock(p, "견본(가상) — 분당 75m로 걷는다고 보고")
    R = [("역 2번 출구", 300, "4분"), ("버스 정류장", 150, "2분"), ("임시 주차장", 450, "6분")]
    for k, (a, m, t) in enumerate(R):
        y = 316 + k * 112
        els += [T(p, 136, y, 220, 92, a, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", rk=k * 2 + 1), S(p, 366, y + 22, int(m * 0.8), 48, ORG if k == 2 else BLU2, shape="rect", radius=4, rd=0, anim="wipe", dur=0.5, delay=round(k * 0.1, 2)),
                T(p, 366 + int(m * 0.8) + 16, y, 200, 92, "<b>" + t + "</b> <span style='font-size:.62em'>" + str(m) + "m</span>", fs=42, color=INK, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 2 + 2)]
    for k, (a, b) in enumerate([("계산", "미터 ÷ 75 = 분. 끝수는 올린다"), ("짐 · 계단", "장비가 있으면 직접 걸어 잰다"), ("함께 적기", "8시 40분 역 도착이면 충분합니다")]): els += row(p, 664 + k * 64, a, b, GRN, h=56, f=MINT, rk=10 + k * 2, step=1, delay=round(k * 0.08, 2), fs=29)
    els += panel(p, "역 · 정류장 · 주차장에서 오는 길. 배치도에는 ‘여기서 1분’ 동그라미를 그려도 됩니다", "약도의 선 길이로 거리를 짐작하게 둘 때. 줄여 그린 약도는 길이가 맞지 않습니다", "세 곳에서 교육장까지 걷는 시간을 적어 줘. 1분에 75미터로 계산하고 올림해 줘. 계산한 값인지 직접 잰 값인지 표시하고, 9시 시작에 맞춰 도착할 시각도 적어 줘")
    els += last(D.band(p, "한 번 직접 걸어 보고 적은 ‘4분’이 가장 믿을 만합니다", 3))
    return D.slide("walk", els, D.light_bg(n), "[말할 내용] 300미터가 몇 분인지 물어보고 답이 얼마나 갈리는지 본다.\n[클릭] 처음 세 막대, 1 계산과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] 런던의 보행 안내 지도(Legible London)는 걸어서 5분과 15분 동그라미를 그리며 한 시간에 4.5km를 걷는다고 본다. 원문은 열지 못했고 위키백과를 거친 값이다.\n"
        "[계산] 4.5km ÷ 60분 = 1분에 75m. 300 ÷ 75 = 4분, 150 ÷ 75 = 2분, 450 ÷ 75 = 6분. 신호 기다리는 시간은 들어 있지 않다.\n"
        "[확인 필요] 미터보다 분으로 적을 때 더 잘 알아듣는지 잰 연구는 이번에 찾지 못했다.\n[우리 판단] 분으로 적기, 올림, 결론 띠.\n" + SRC)


@D.add
def escape(n, N):
    p = "es"; els = D.chrome(n, N, "피난안내도") + [D.H1(p, "피난안내도에 넣을 것은 법에 네 가지로 적혀 있습니다")] + mock(p, "다중이용업소에 붙이는 것 — 시행규칙 별표 2의2")
    for k, (a, b) in enumerate([("비상구", "불이 났을 때 나갈 비상구 자리"), ("동선", "방에서 비상구 · 출입구까지 가는 길"), ("소방시설", "소화기 · 옥내소화전 자리와 쓰는 법"), ("대처", "피난 방법과 대처 방법")]): els += row(p, 306 + k * 84, a, b, RED, h=74, wa=200, f=PALE, rk=1 + k * 2, delay=round(k * 0.08, 2))
    for k, (a, b) in enumerate([("크기", "B4 이상<br>넓으면 A3 이상"), ("언어", "한글과<br>외국어 하나 이상"), ("빼기", "광고처럼<br>헷갈리게 하는 것")]):
        x = 136 + k * 273; o = dict(step=1, delay=round(k * 0.08, 2), anim="fade")
        els += [T(p, x, 660, 261, 56, a, fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, rk=10 + k * 2, **o), T(p, x, 724, 261, 124, b, fs=30, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=6, lh=1.35, rk=11 + k * 2, **o)]
    els += panel(p, "소방안전관리자 교육에서 좋은 안내도를 고르게 할 때. 네 가지를 하나씩 짚습니다", "법에 적힌 넷만 채우고 끝낼 때. 보는 쪽 맞추기와 현위치 방향은 이 별표에 없으니 따로 챙깁니다", "이 피난안내도 사진을 봐 줘. 비상구, 동선, 소방시설 자리와 쓰는 법, 대처 방법 네 가지가 있는지 표로 적고, 보는 쪽이 위인지와 현위치가 맞는지는 확인할 일로 남겨 줘")
    els += last(D.band(p, "법은 ‘무엇을 넣을지’를, 이 교안은 ‘어떻게 보이게 할지’를 다룹니다", 3))
    return D.slide("escape", els, D.light_bg(n), "[말할 내용] 노래방이나 식당에서 본 피난안내도를 떠올리게 하고, 넷 가운데 몇이 있었는지 묻는다.\n[클릭] 처음 네 가지, 1 크기 · 언어 · 빼기와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 다중이용업소의 안전관리에 관한 특별법 시행규칙 별표 2의2(시행 2026. 7. 1. 판, 확인 2026. 12. 31.) — 담을 내용: 비상구 위치, 구획된 실 등에서 비상구 · 출입구까지의 피난 동선, 소화기 · 옥내소화전 등 소방시설의 위치와 사용방법, 피난 및 대처방법. 광고처럼 혼선을 부르는 내용은 넣지 않는다. 크기: B4(257×364mm) 이상, 층별 영업장 면적이나 그 층 바닥면적이 400㎡ 이상이면 A3(297×420mm) 이상. 한글과 1개 이상의 외국어. 영업장 바닥면적 합계 33㎡ 이하, 또는 구획된 실이 없고 어디서나 출입구 · 비상구가 보이는 곳은 두지 않을 수 있다.\n"
        "[범위] 다중이용업소 기준이다. 학교 · 사무실의 안내도는 다른 법령을 봐야 한다. 화재예방법 쪽 조문은 이번에 조회가 되지 않아 확인하지 못했다(확인 필요).\n[우리 판단] ‘빼기’라는 이름, 결론 띠.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리가 쓰는 지도 세 가지를 이렇게 고칩니다")]
    M = [("교육 안내문", NAVY, ["역에서 오는 길 하나만", "보이는 것 + 동작 네 줄", "걸어서 몇 분 크게"], "실제 거리는 직접 걸어 재서 적기"), ("INDOOR MAP", ORG, ["90도 돌리기로 방향 맞추기", "이륙 지점에 이름 적기", "보고서에는 북쪽 표시"], "북쪽 표시가 저절로 나오는지는 확인 필요"), ("교안 · 상황도", GRN, ["들어가는 장은 앞이 위", "지휘하는 장은 북쪽이 위", "두 장의 이름을 똑같이"], "방면 · 구역 부호는 교재를 따름")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 교육 안내문의 지도를 길 하나짜리 약도로 바꿉니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 다음 기수 안내문에 넣을 약도를 그 자리에서 손으로 그려 보게 한다.\n[클릭] 1 교육 안내문, 2 INDOOR MAP, 3 교안과 상황도, 4 결론 띠.\n"
        "[우리 자료] INDOOR MAP 에는 도면을 90도씩 돌리기, 축척 맞추기, 층별 지도 그림이 들어가는 결과보고서가 있다. 북쪽 표시를 넣는 기능은 확인하지 못했다. 이 교안을 만들며 앱을 고치지 않았다.\n"
        "[주의] 학교 도면과 후보지 지도는 공개된 곳에 올리지 않는다. 약도에는 정문과 교육장만 있으면 된다.\n"
        "[Claude 에게 시킬 말] ‘교육장 오는 길을 약도로 그려 줘. 출발은 ○○역 ○번 출구, 꺾는 곳은 ○○과 ○○. 길 하나와 표지물 셋만 남기고 걸어서 몇 분인지 크게 적어 줘.’\n[우리 판단] 세 칸의 할 일과 결론 띠.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "길을 잃게 만드는 지도의 여섯 가지입니다")]
    xs = [("인터넷 지도 그대로 붙이기", "볼 것이 너무 많다", "지나는 길만 남기기"), ("거꾸로 붙인 배치도", "왼쪽과 오른쪽이 바뀐다", "보는 쪽을 위로"), ("현위치에 점만 찍기", "어느 쪽인지 모른다", "보는 방향 화살표"), ("기호만 있고 이름 없음", "설명 칸을 오가야 한다", "이름을 바로 옆에"), ("‘북쪽으로 240미터’", "길에서는 알 수 없다", "보이는 것과 동작"), ("한 장을 벽마다 복사", "현위치가 틀린다", "벽마다 한 장씩")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 복도에 붙은 배치도 앞에 서서 보는 쪽이 맞는지 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 쉬는 시간에 복도 배치도를 하나 찍어 오게 하고, 여섯 가지를 대어 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 배치도 사진을 봐 줘. 이 벽 앞에 서면 무엇이 보이는지 내가 적을게. 지도의 위쪽이 보는 쪽과 맞는지, 현위치 표시가 있는지, 이름 없는 기호가 몇 개인지 적어 줘.’\n"
        "[주의] 인터넷 지도 그림을 자료에 옮길 때는 그 서비스의 이용 조건과 출처 표시를 먼저 본다(이번에 확인하지 않음).\n[우리 판단] 여섯 가지와 까닭 모두.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 「휴대폰의 지도와 위치 찾기」<br>다중이용업소법 시행규칙 별표 2의2 — 피난안내도(시행 2026. 7. 1. 판)", NAVY), ("연구 초록만", "현위치 지도(1982 · 1984 · 1994 · 2016 · 2023) · 길 설명과 표지물(2003 · 2004 · 2011 · 2022)<br>덜어 낸 약도(2001) · 지도의 위쪽(2008) · 재난 지도 기호(2009, 소방관 50명)", "#33527F"),
            ("검색 요약", "런던 보행 안내 지도 — 걷는 시간 동그라미, 한 시간에 4.5km<br>화재예방법의 피난 안내 조문은 조회가 되지 않아 확인하지 못함", "#7C8AA3"), ("우리가 정한 것", "쓰임 네 가지, 표지물 두세 개, 분당 75m 계산, 벽마다 한 장, 견본 그림<br>견본의 길 · 건물 · 거리는 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 31. — 우리 학교나 실제 현장에서 잰 결과가 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] nngroup.com/articles/mobile-maps-locations · law.go.kr/법령별표서식/(다중이용업소의 안전관리에 관한 특별법 시행규칙,2의2).\n"
        "[초록 주소] doi.org/10.1177/0013916584142006 · doi.org/10.1177/0013916584162001 · doi.org/10.1093/geronj/49.1.p29 · doi.org/10.1179/1743277414y.0000000101 · doi.org/10.1080/15230406.2023.2189166 · doi.org/10.1145/383259.383286 · doi.org/10.1207/s15427633scc0304_2 · doi.org/10.1002/acp.1045 · doi.org/10.1002/acp.1805 · doi.org/10.3389/fcomp.2022.1044151 · doi.org/10.1145/1409240.1409249 · doi.org/10.1559/152304009787340179.\n"
        "[검색 요약 주소] en.wikipedia.org/wiki/Legible_London.\n[다음에 볼 것] 출발역과 꺾는 곳 이름을 받으면 교육장 오는 길 약도를 실제로 만들기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
