#!/usr/bin/env python3
# 레퍼런스 075 · 폴더와 분류 이름 — 2027-01-01 (UI · UX 레퍼런스 교안 27회차 · 갈래 U11 찾기와 거르기 2편: 폴더 · 분류 · 꼬리표)
# 원문 읽음(2027-01-01): 닐슨 노먼 그룹 「5 Tips for Avoiding Confusing Category Names」 · 「Flat vs. Deep Website Hierarchies」 · 「Polyhierarchies…」 · 「Card Sorting」 · 「Card Sorting: How Many Users to Test」 · 「Tree Testing」 · 「Audience-Based Navigation」 · 「Alphabetical Sorting Must (Mostly) Die」.
# 초록만: Larson · Czerwinski(1998) · Bergman 외(2008 · 2010 · 2013 · 2019) · Gao(2011) · Katsanos 외(2019).
# 겹침 대조: 040(검색 칸 · 거르개 · 파일 이름 네 칸), 068(최신본 · 공용 폴더), 018(메뉴 칸 수). 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("075", "레퍼런스 075 · 폴더와 분류 이름 — 만든 사람 말고, 찾는 사람 말로 묶기",
         "폴더부터 여는 습관 · 얕게 나누기 · 찾는 사람 말 · 겹치지 않는 기준 · 기타 줄이기 · 본집 하나와 바로 가기 · 꼬리표 · 카드로 묶어 보기 · 찾아보게 하기 · 놓는 차례", "레퍼런스 075 · 폴더와 분류 이름",
         name="화면 만들기 — 폴더와 분류 이름 짓기 (075)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: 닐슨 노먼 그룹 「분류 이름」 · 「얕은 구조와 깊은 구조」 · 「여러 곳에 속하는 항목」 · 「카드 분류」 · 「카드 분류 인원」 · 「나무 시험」 · 「대상별 메뉴」 · 「가나다순」. 초록만: Larson · Czerwinski(1998) · Bergman 외(2008 · 2010 · 2013 · 2019) · Gao(2011) · Katsanos 외(2019)."
SCOPE = "[확인 범위] 연구는 자기 컴퓨터의 파일과 웹사이트 메뉴를 다뤘다. 우리 학교 공용 폴더나 TAESTEP 에서 잰 것이 아니다. 견본의 폴더와 파일은 13쪽을 빼고 모두 가상이다."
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


def fold(p, x, y, w, t, c=NAVY, h=70, fs=31, tc=WHITE, **kw):
    """폴더 한 칸: 귀가 달린 네모 + 이름"""
    a = {k: v for k, v in kw.items() if k != "rk"}
    return [S(p, x, y - 12, 74, 24, c, radius=6, **{**dict(anim="fade"), **a, "rd": 0}), T(p, x, y, w, h, t, fs=fs, color=tc, weight=800, valign="middle", fill=c, radius=8, pad=18, lh=1.0, **{**dict(anim="fade"), **kw})]


def leaf(p, x, y, w, t, f=PALE, c=NAVY, h=58, fs=29, **kw):
    return T(p, x, y, w, h, t, fs=fs, color=c, weight=700, valign="middle", align="center", fill=f, radius=8, pad=0, lh=1.0, **{**dict(anim="fade"), **kw})


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 075 · 2027. 1. 1.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "폴더와<br>분류 이름", fs=100, color=WHITE, weight=900, lh=1.25, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "만든 사람 말고<br>찾는 사람 말로 묶기", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    for k, (a, b) in enumerate([("지휘역량팀 자료", "드론 교육 교안"), ("2차 수정 관련", "결재 올린 계획서"), ("기타", "강의실 사용 안내")]):
        y = 290 + k * 180; dl = 0.2 + k * 0.15
        els += fold(p, 1000, y, 330, a, "#33496F", 96, 34, "#AEBBD2", rd=0, delay=dl) + [T(p, 1344, y, 60, 96, "→", fs=44, color=AMB, weight=900, align="center", valign="middle", lh=1.0, rd=0, delay=dl, **o)] + fold(p, 1420, y, 390, b, ORG, 96, 38, WHITE, rd=0, delay=dl)
    els.append(T(p, 1390, 910, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 왼쪽 폴더 안에 무엇이 들었을지 맞혀 보게 한다. 오른쪽은 열지 않아도 안다.\n[함께 볼 것] 검색 칸과 파일 이름은 040, 최신본과 공용 폴더는 068, 메뉴 칸 수는 018.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "폴더는 정리한 사람보다 찾는 사람을 위한 것입니다")]
    G = [("나누기", NAVY, ["얕게 나누기", "한 층에 기준 하나", "‘기타’ 줄이기"]), ("이름 짓기", ORG, ["찾는 사람이 쓰는 말", "본집 하나, 바로 가기 하나", "꼬리표는 덤으로"]), ("확인하기", GRN, ["카드로 묶어 보기", "찾아보게 하기", "일하는 순서로 놓기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "폴더를 열어 보고서야 무엇이 있는지 안다면 이름을 고칠 때입니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 폴더 이름을 동료에게 보여 주고 무엇이 들었을지 물어보는 것이다.\n[클릭] 1 나누기, 2 이름 짓기, 3 확인하기, 4 결론 띠.\n[우리 판단] 세 묶음과 아홉 가지, 제목, 결론 띠.\n" + SRC)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "폴더부터 여는 습관") + [D.H1(p, "검색이 좋아져도 사람들은 폴더부터 열었습니다")] + mock(p, "내 컴퓨터에서 파일을 찾은 방법(스스로 어림한 몫, 2008)")
    for k, (a, lo, hi, c) in enumerate([("폴더를 따라", 56, 68, ORG), ("검색으로", 4, 15, BLU2)]):
        y = 320 + k * 124; W = 560
        els += [T(p, 136, y, 190, 84, a, fs=33, color=NAVY, weight=800, valign="middle", lh=1.0, anim="fade", rk=1 + k * 2), S(p, 336, y + 8, W, 68, PALE, shape="rect", radius=4, rd=0, anim="fade"), S(p, 336, y + 8, int(W * lo / 100), 68, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.6, delay=k * 0.1), S(p, 336 + int(W * lo / 100), y + 8, int(W * (hi - lo) / 100), 68, AMB if k == 0 else GRY2, shape="rect", radius=0, rd=0, anim="fade", delay=0.4),
                T(p, (336 + int(W * hi / 100) + 12) if k else 352, y, 250, 84, f"{lo}~{hi}%", fs=40, color=WHITE if k == 0 else SLT, weight=900, valign="middle", lh=1.0, anim="fade", delay=0.4, rk=2 + k * 2)]
    els += [T(p, 136, 566, 808, 52, "옅은 부분은 조사한 무리마다 다르게 나온 폭", fs=26, color=SLT, weight=600, valign="middle", lh=1.0, anim="fade", rk=5),
            T(p, 136, 640, 808, 92, "검색은 <b>어디 뒀는지 잊었을 때</b> 마지막으로", fs=34, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=6),
            T(p, 136, 748, 808, 104, "검색이 더 좋은 컴퓨터를 써도<br>폴더를 버리지 않았습니다", fs=33, color=NAVY, weight=700, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.4, step=1, anim="fade", delay=0.1, rk=7)]
    els += panel(p, "같은 자료를 자꾸 다시 열 때. 내가 둔 자리를 기억하므로 폴더가 익숙합니다", "처음 보는 남의 자료를 찾게 할 때. 어디 뒀는지 모르므로 검색 칸이 함께 있어야 합니다", "이 자료 목록을 폴더로 나눠 줘. 먼저 내가 자주 다시 여는 것이 무엇인지 물어보고, 그것이 가장 먼저 보이게 나눠 줘. 검색 칸은 지우지 말고 그대로 둬 줘")
    els += last(D.band(p, "검색이 있으니 폴더는 대충 둬도 된다는 말은 맞지 않습니다", 3))
    return D.slide("why", els, D.light_bg(n), "[말할 내용] 오늘 연 파일 셋을 어떻게 찾았는지 손들게 한다. 폴더, 검색, 최근 파일 순으로 묻는다.\n[클릭] 처음 막대, 1 검색을 쓰는 때와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Bergman 외(2008) — 윈도와 맥 사용자를 조사했더니 파일을 다시 열 때 폴더를 따라간 몫이 평균 56~68%, 검색한 몫이 4~15%였다(스스로 어림한 값). 더 나은 검색 도구의 효과는 크지 않고 들쭉날쭉했으며, 검색은 파일 자리를 기억하지 못할 때 마지막으로 썼다.\n"
        "[사실 · 초록] Bergman 외(2019) — 289명이 함께 쓰는 파일 1,557개를 찾게 했더니 젊은 사람이 검색을 더 쓸 것이라는 짐작과 달리 쉰이 넘은 사람이 이십대보다 네 배 넘게 검색했다.\n"
        "[읽는 법] 2008년 조사라 지금의 검색과 다르다. 둘을 더해 100이 되지 않는 것은 최근 파일처럼 다른 길이 있기 때문으로 보이나 초록에는 적혀 있지 않다(확인 필요).\n[우리 판단] 결론 띠.\n" + SRC)


@D.add
def shallow(n, N):
    p = "sh"; els = D.chrome(n, N, "얕게 나누기") + [D.H1(p, "폴더는 얕게 두고 한 폴더에 몰아넣지도 않습니다")] + mock(p, "같은 파일로 가는 두 길(견본 · 가상)")
    els += [hd(p, 302, "× 다섯 번 들어가야 나온다", RED, rk=1)]
    for k, s in enumerate(["교육", "2026", "하반기", "드론", "교안"]): els += fold(p, 136 + k * 163, 372, 150, s, "#8896AE", 62, 27, rd=0, delay=round(k * 0.08, 2))
    els += [hd(p, 456, "○ 두 번이면 나온다", GRN, step=1, rk=2)]
    for k, s in enumerate(["드론 교육", "2026 하반기 교안"]): els += fold(p, 136 + k * 300, 526, 284 if k == 0 else 360, s, ORG, 66, 31, step=1, delay=k * 0.1, rk=3 + k)
    els += [S(p, 136, 612, 808, 3, GRY2, shape="rect", radius=0, rd=0, step=1, anim="fade"), T(p, 136, 622, 808, 48, "사람들이 실제로 쓰던 폴더(296명, 2010)", fs=28, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade", rk=5)]
    for k, (a, b) in enumerate([("2.9", "평균 깊이"), ("12개", "한 폴더의 파일"), ("15초", "찾는 데 걸린 시간")]): els.append(T(p, 136 + k * 273, 682, 262, 170, f"<span style='font-size:2em;font-weight:900;color:{ORG}'>{a}</span><br>{b}", fs=29, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.3, step=1, anim="fade", delay=round(k * 0.08, 2), rk=6 + k))
    els += panel(p, "공용 폴더를 새로 만들 때. 두 번이나 세 번 안에 파일이 나오게 잡습니다", "모두 한 폴더에 쏟을 때. 깊은 것도 느리지만 한 폴더에 너무 많아도 느려집니다", "이 폴더 구조를 세 번 안에 파일이 나오게 줄여 줘. 안에 폴더 하나만 든 폴더는 위와 합쳐 줘. 파일을 옮기지는 말고 바꾸기 전과 후를 표로 먼저 보여 줘")
    els += last(D.band(p, "안에 폴더 하나만 든 폴더부터 합칩니다", 3))
    return D.slide("shallow", els, D.light_bg(n), "[말할 내용] 가장 깊이 들어 있는 파일 하나를 떠올리고 몇 번 눌러야 나오는지 세어 보게 한다.\n[클릭] 처음 깊은 길, 1 얕은 길 · 조사 결과 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Bergman 외(2010) — 296명에게 요즘 쓰는 자기 파일 1,131개를 찾게 했다. 평균 2.86겹 아래에 있었고, 한 폴더에 파일이 평균 11.82개, 아래 폴더가 10.64개였다. 94%를 찾았고 평균 14.76초가 걸렸다. 찾는 시간과 성공은 폴더 깊이와 크기에 따라 달라졌다.\n"
        "[사실 · 초록] Larson · Czerwinski(1998) — 웹 메뉴에서는 깊어질수록 찾기가 나빠졌지만, 가장 넓고 얕은 것보다 깊이와 넓이가 중간인 것이 전체로 가장 나았다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 다른 조건이 같다면 깊은 구조가 더 쓰기 어렵다. 다만 한쪽으로 너무 가면 어느 쪽이든 탈이 난다.\n"
        "[읽는 법] 화면의 2.9 · 12 · 15 는 반올림한 값이다. 사람들이 그렇게 쓰고 있었다는 것이지 꼭 지켜야 할 기준이 아니다.\n[우리 판단] 세 번 안, 결론 띠.\n" + SRC)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "찾는 사람이 쓰는 말") + [D.H1(p, "폴더 이름은 우리 부서 말이 아니라 찾는 사람 말로 짓습니다")] + mock(p, "옆 부서 직원이 이름만 보고 안을 알 수 있을까요(견본 · 가상)")
    R = [("I.C.T.C 자료", "지휘관 평가 · 자격 교육", "약자"), ("역량강화 추진", "드론 교육 일정과 교안", "넓은 말"), ("2차 수정 관련", "결재 올린 계획서", "만든 사정"), ("참고 모음집", "법령과 지정 기준", "내용 없음")]
    for k, (a, b, c) in enumerate(R):
        y = 316 + k * 134
        els += fold(p, 136, y, 300, a, "#8896AE", 76, 30, rk=1 + k * 3) + [T(p, 136, y + 78, 300, 36, c, fs=24, color=RED, weight=700, valign="middle", lh=1.0, anim="fade", rk=2 + k * 3), T(p, 440, y, 50, 76, "→", fs=38, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rd=0)] + fold(p, 496, y, 448, b, ORG, 76, 32, step=1, delay=round(k * 0.08, 2), rk=3 + k * 3)
    els += panel(p, "여러 부서가 함께 쓰는 폴더. 처음 온 사람도 뜻을 아는 말로 적습니다", "부서 이름이나 조직 짜임대로 나눌 때. 업무가 옮겨지면 폴더도 통째로 틀리게 됩니다", "이 폴더 이름들을 처음 온 직원도 알게 바꿔 줘. 약자, 넓은 말, 만든 사정이 들어간 이름을 먼저 골라 줘. 안에 든 것을 보고 새 이름을 두 개씩 제안하고, 바꾸는 건 내가 고른 뒤에 해 줘")
    els += last(D.band(p, "재치 있는 이름보다 뻔한 이름이 빨리 찾힙니다", 3))
    return D.slide("words", els, D.light_bg(n), "[말할 내용] 왼쪽 네 이름을 가리키며 드론 교육 일정이 어디 있을지 고르게 한다.\n[클릭] 처음 우리끼리 쓰는 이름, 1 바꾼 이름과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「분류 이름」 — 설명하는 이름이 지어낸 말이나 내부 용어보다 낫다. 만드는 사람은 내부 용어에 익숙해 보는 사람이 모른다는 것을 잊곤 한다. 시험에서 이름이 흐릿하면 찾는 것이 그 안에 있어도 지나치는 일을 자주 봤다고 한다. 조직도나 모델 번호처럼 자기에게 익숙한 방식으로 나누는 실수도 짚었다.\n"
        "[읽는 법] 웹사이트를 시험하며 본 것이고 몇 명인지는 글에 없다.\n[확인 필요] I.C.T.C 는 우리 센터 이름이라 센터 안에서는 그대로 써도 된다. 다른 부서와 함께 쓸 때만 풀어 쓰자는 뜻이다.\n[우리 판단] 견본 네 쌍, 이름이 흐린 까닭 네 가지, 결론 띠.\n[함께 볼 것] 단추와 안내 문구의 말은 033.\n" + SRC)


@D.add
def onekey(n, N):
    p = "ok"; els = D.chrome(n, N, "한 층에 기준 하나") + [D.H1(p, "한 줄에 놓인 폴더는 같은 기준으로 나눕니다")] + mock(p, "‘드론 실습 안전 점검표’는 어디에 있을까요(견본 · 가상)")
    els += [hd(p, 302, "× 기준이 섞이면 세 곳을 다 연다", RED, rk=1)]
    for k, (a, b) in enumerate([("드론", "주제"), ("서식", "종류"), ("실습", "방법")]): els += fold(p, 136 + k * 273, 374, 258, a, "#8896AE", 74, 34, delay=round(k * 0.08, 2), rk=2 + k * 2) + [T(p, 136 + k * 273, 454, 258, 40, b + "로 나눔", fs=26, color=RED, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=3 + k * 2)]
    els += [hd(p, 516, "○ 첫 줄은 주제, 그 아래는 종류", GRN, step=1, rk=10)]
    for k, a in enumerate(["드론", "구급", "지휘"]): els += fold(p, 136 + k * 273, 586, 258, a, ORG if k == 0 else BLU2, 72, 34, step=1, delay=round(k * 0.08, 2), rk=11 + k)
    els += [S(p, 200, 658, 5, 46, ORG, shape="rect", radius=0, rd=0, step=1, anim="fade"), S(p, 136, 702, 808, 150, SOFT, radius=12, rd=0, step=1, anim="fade")]
    for k, a in enumerate(["교안", "점검표", "일정", "공문"]): els.append(leaf(p, 160 + k * 192, 736, 176, a, ORG if k == 1 else WHITE, WHITE if k == 1 else NAVY, 82, 32, step=1, delay=round(0.2 + k * 0.05, 2), rk=14 + k))
    els += panel(p, "폴더를 처음 나눌 때. 첫 줄은 주제 하나로만 나누고 종류나 연도는 그 아래로 내립니다", "교육생용과 강사용처럼 사람으로 나눌 때. 둘 다 쓰는 자료는 어디 둘지 애매해집니다", "이 폴더들을 보고 첫 줄에 섞여 있는 기준을 찾아 줘. 주제, 종류, 연도, 사람 가운데 무엇으로 나눴는지 표로 적어 줘. 그다음 첫 줄을 주제 하나로만 다시 나눈 안을 보여 줘")
    els += last(D.band(p, "파일 하나를 들고 갈 곳이 두 군데면 기준이 섞인 것입니다", 3))
    return D.slide("onekey", els, D.light_bg(n), "[말할 내용] 드론 실습 안전 점검표를 어느 폴더에 넣겠는지 손들게 한다. 갈리는 것이 정상이다.\n[클릭] 처음 섞인 기준, 1 한 기준으로 나눈 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「분류 이름」 — 쓸모 있는 분류는 이름이 뚜렷하고 뜻이 겹치지 않는다. ‘요리법 · 저녁 · 여름’처럼 섞인 메뉴에서는 샐러드가 어디 있을지 알기 어렵다는 예를 들었다.\n"
        "[사실 — 원문] 같은 곳 「대상별 메뉴」 — 사람으로 나누면 자기가 어느 쪽인지 고르기 어렵고, 겹치는 자료가 생기고, 다른 쪽에 더 있지 않은지 걱정하게 된다. 그 사람만을 위한 자료가 충분할 때만 쓰라고 한다.\n"
        "[우리 판단] 첫 줄은 주제로, 견본, 결론 띠. 연도별로 끝나는 결재 문서는 연도를 첫 줄에 두는 편이 나을 수 있다.\n" + SRC)


@D.add
def misc(n, N):
    p = "ms"; els = D.chrome(n, N, "‘기타’ 줄이기") + [D.H1(p, "‘기타’는 넣기는 쉽고 찾으러 가지는 않는 폴더입니다")] + mock(p, "‘기타’ 폴더를 열어 보면(견본 · 가상)")
    it = [("강의실 열쇠 안내", 0), ("차량 배차표", 0), ("주차 안내", 0), ("교육생 설문", 1), ("만족도 결과", 1), ("옛 사진", 2)]
    els += fold(p, 136, 320, 190, "기타", "#8896AE", 72, 34, rk=1)
    for k, (s, g) in enumerate(it): r, c = divmod(k, 3); els.append(leaf(p, 136 + c * 273, 412 + r * 72, 262, s, PALE, NAVY, 62, 29, delay=round(k * 0.05, 2), rk=2 + k))
    els += [T(p, 136, 566, 808, 52, "셋 이상 모이면 이름을 붙여 꺼냅니다", fs=31, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=9)]
    for k, (a, b, c) in enumerate([("시설 · 차량 이용", "열쇠, 배차, 주차", ORG), ("설문과 결과", "둘뿐이면 교육 폴더로", BLU2), ("버리거나 보관", "옛 사진", "#8896AE")]):
        x = 136 + k * 273; els += fold(p, x, 646, 262, a, c, 76, 29, step=1, delay=round(k * 0.08, 2), rk=10 + k * 2) + [T(p, x, 732, 262, 120, b, fs=28, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=10, lh=1.35, step=1, anim="fade", delay=round(k * 0.08, 2), rk=11 + k * 2)]
    els += panel(p, "새로 나눈 직후 잠깐. 들어갈 데 없는 것을 모아 두고 한 달 뒤에 다시 나눕니다", "찾아가야 할 자료를 넣을 때. 이름이 흐린 메뉴는 사람들이 누르기를 꺼립니다", "‘기타’와 ‘참고’ 폴더 안의 파일 이름을 읽고 비슷한 것끼리 묶어 줘. 셋 이상 모인 묶음에는 이름을 붙여 새 폴더를 제안해 줘. 하나나 둘뿐인 것은 이미 있는 폴더 가운데 어디로 갈지 적어 줘")
    els += last(D.band(p, "‘기타’에 열 개가 쌓였다면 아직 이름을 못 붙인 묶음이 있습니다", 3))
    return D.slide("misc", els, D.light_bg(n), "[말할 내용] 내 컴퓨터의 ‘기타’ 폴더에서 지난달에 연 파일이 있는지 묻는다.\n[클릭] 처음 기타 폴더, 1 다시 나눈 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「나무 시험」 — 카드 묶기를 시키면 참가자들은 어디에도 안 맞는 것을 모으는 칸을 자주 만든다. 그런데 그런 칸을 메뉴에 그대로 넣으면 같은 사람들도 몹시 피한다. 흐릿한 이름을 누르기 꺼리기 때문이다.\n"
        "[우리 판단] 셋 이상이면 꺼내기, 한 달 뒤 다시 보기, ‘열 개’, 견본, 결론 띠. 숫자에 연구 근거는 없다.\n" + SRC)


@D.add
def home(n, N):
    p = "hm"; els = D.chrome(n, N, "본집 하나, 바로 가기 하나") + [D.H1(p, "두 곳에 어울리는 파일은 한 곳에 두고 길만 냅니다")] + mock(p, "‘드론 교육 안전관리 계획’의 자리(견본 · 가상)")
    els += [hd(p, 302, "× 두 폴더에 한 벌씩 복사", RED, rk=1)]
    for k, (a, b) in enumerate([("드론 교육", "3월에 고침"), ("안전관리", "1월 것 그대로")]):
        x = 136 + k * 410; els += fold(p, x, 374, 398, a, "#8896AE", 66, 31, delay=k * 0.1, rk=2 + k * 2) + [T(p, x, 446, 398, 66, "안전관리 계획 · " + b, fs=28, color=RED if k else NAVY, weight=700, align="center", valign="middle", fill=PINK if k else PALE, radius=8, pad=0, lh=1.0, anim="fade", delay=k * 0.1, rk=3 + k * 2)]
    els += [hd(p, 538, "○ 본집은 하나, 다른 쪽에는 바로 가기", GRN, step=1, rk=7)]
    for k, a in enumerate(["드론 교육", "안전관리"]): els += fold(p, 136 + k * 410, 610, 398, a, ORG if k == 0 else BLU2, 66, 31, step=1, delay=k * 0.1, rk=8 + k * 2)
    els += [T(p, 136, 690, 398, 76, "안전관리 계획", fs=33, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=8, pad=0, lh=1.0, step=1, anim="fade", rk=9), T(p, 546, 690, 398, 76, "↖ 바로 가기", fs=32, color=GRN, weight=800, align="center", valign="middle", fill=MINT, radius=8, pad=0, lh=1.0, step=1, anim="fade", delay=0.1, rk=11), T(p, 136, 782, 808, 70, "고칠 곳이 하나라 내용이 갈라지지 않습니다", fs=31, color=NAVY, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.2, rk=12)]
    els += panel(p, "찾는 사람이 두 폴더로 갈릴 때. 많이 가는 쪽을 본집으로, 다른 쪽에 바로 가기를 둡니다", "어울리는 곳마다 다 넣을 때. 바로 가기가 늘면 폴더마다 길어져 오히려 찾기 어렵습니다", "두 군데 넘게 들어 있는 같은 파일을 찾아 줘. 고친 날짜와 크기를 나란히 적고, 내용이 다르면 무엇이 다른지도 알려 줘. 본집으로 삼을 곳을 하나씩 제안만 하고 지우지는 말아 줘")
    els += last(D.band(p, "복사는 두 개가 되고, 바로 가기는 하나로 남습니다", 3))
    return D.slide("home", els, D.light_bg(n), "[말할 내용] 같은 계획서가 두 폴더에 있고 내용이 달랐던 적이 있는지 묻는다.\n[클릭] 처음 복사한 것, 1 본집과 바로 가기 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[해 보기 — 윈도] 파일에서 오른쪽 단추 → [바로 가기 만들기](윈도 11은 [추가 옵션 표시] 안에 있다) → 생긴 바로 가기를 다른 폴더로 끌어다 놓는다. 본집 파일을 옮기면 바로 가기가 끊길 수 있다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「여러 곳에 속하는 항목」 — 사람마다 떠올리는 자리가 다르면 두 곳에서 닿게 하는 것이 도움이 된다. 다만 들어갈 만한 곳마다 모두 넣으면 목록이 길어져 부담이 커지니 아껴 쓰라고 한다. 게임기를 게임과 전자제품 두 곳에만 두고 장난감에는 두지 않은 가게를 예로 들었다.\n"
        "[우리 판단] 본집 하나와 바로 가기, 견본, 결론 띠.\n[함께 볼 것] 최신본을 한 곳에 두는 법은 068.\n" + SRC)


@D.add
def tags(n, N):
    p = "tg"; els = D.chrome(n, N, "꼬리표는 덤으로") + [D.H1(p, "꼬리표만으로 정리하면 찾을 때 더 헤맵니다")] + mock(p, "폴더와 꼬리표를 견준 실험 둘")
    els += [T(p, 136, 306, 250, 60, "견준 것", fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, anim="fade", rk=0)] + [T(p, 398 + k * 276, 306, 266, 60, t, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=8, pad=0, lh=1.0, anim="fade", rk=0.1 + k * 0.1) for k, (t, c) in enumerate([("폴더", ORG), ("꼬리표", BLU2)])]
    for k, (a, b, c, g) in enumerate([("더 많이 고른 것", "대부분", "적었다", 1), ("찾아낸 몫", "더 높다", "더 낮다", 1), ("찾는 빠르기", "더 빠르다", "더 느리다", 1), ("정리할 때 부담", "덜하다", "더 크다", 1), ("내용을 기억", "덜하다", "더 낫다", 0)]):
        y = 378 + k * 76; st = 0 if k < 3 else 1; o = dict(anim="fade", delay=round(k * 0.06, 2), step=st)
        els += [T(p, 136, y, 250, 66, a, fs=28, color=NAVY, weight=800, valign="middle", fill=PALE, radius=8, pad=14, lh=1.0, rk=1 + k * 3, **o), T(p, 398, y, 266, 66, b, fs=31, color=GRN if g else SLT, weight=900 if g else 600, align="center", valign="middle", fill=MINT if g else PALE, radius=8, pad=0, lh=1.0, rk=2 + k * 3, **o), T(p, 674, y, 266, 66, c, fs=31, color=SLT if g else GRN, weight=600 if g else 900, align="center", valign="middle", fill=PALE if g else MINT, radius=8, pad=0, lh=1.0, rk=3 + k * 3, **o)]
    els += [T(p, 136, 768, 808, 84, "꼬리표를 쓴 사람도 대개 하나만 붙였습니다", fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade", delay=0.3, rk=20)]
    els += panel(p, "폴더를 가로질러 모아 볼 때. ‘결재 전’이나 ‘2026 사업’처럼 정해 둔 몇 개만 씁니다", "저마다 마음대로 붙이게 할 때. 드론, 무인기, UAV 가 따로 놀아 모이지 않습니다", "이 자료에 붙일 꼬리표를 여덟 개까지만 정해 줘. 뜻이 같은 말은 하나로 합치고, 폴더 이름과 겹치는 것은 빼 줘. 자료마다 어떤 꼬리표가 붙는지 표로 보여 줘")
    els += last(D.band(p, "자리는 폴더로, 모아 보기는 꼬리표로 나눠 맡깁니다", 3))
    return D.slide("tags", els, D.light_bg(n), "[말할 내용] 꼬리표는 파일에 붙이는 짧은 낱말이다. 하나의 파일에 여러 개를 붙일 수 있다는 것이 폴더와 다르다.\n[클릭] 처음 앞의 세 줄, 1 뒤의 두 줄과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록 — 앞의 세 줄] Bergman 외(2013) — 메일을 쓰는 75명과 윈도를 쓰는 23명에게 두 방법을 알려 주고 지켜봤다. 넣을 때도 찾을 때도 폴더를 훨씬 많이 골랐고, 꼬리표로 찾으면 성공이 낮고 더 느렸다. 꼬리표를 쓴 경우도 보통 하나만 붙였다.\n"
        "[사실 · 초록 — 뒤의 두 줄] Gao(2011) — 40명 실험에서 꼬리표 쪽이 정리할 때 머리를 더 쓰고 답답해했고, 찾을 때 시간에 더 쫓기고 더 틀렸다. 대신 정리한 내용을 더 잘 기억하는 편이었다.\n"
        "[우리 판단] 여덟 개까지, 견본 낱말, 결론 띠.\n[함께 볼 것] 걸러 보기 화면은 040.\n" + SRC)


@D.add
def cards(n, N):
    p = "cd"; els = D.chrome(n, N, "카드로 묶어 보기") + [D.H1(p, "묶는 기준이 막히면 쓸 사람에게 카드를 나눠 줍니다")] + mock(p, "자료 이름을 카드에 하나씩 적고 묶게 합니다(견본 · 가상)")
    C = [("비행 승인 신청", 0), ("가슴압박 확인표", 1), ("기체 점검표", 0), ("응급처치 사진", 1), ("통제단 편성표", 2), ("조종자 명단", 0), ("의료소 배치도", 1), ("무전 예문", 2), ("지휘 절차 카드", 2)]
    seen = [0, 0, 0]
    for k, (s, g) in enumerate(C):
        r, c = divmod(k, 3); els.append(leaf(p, 136 + c * 273, 312 + r * 78, 262, s, PALE, NAVY, 66, 28, delay=round(k * 0.04, 2), exit=1, exitAnim="fade", rd=0))
        y = 384 + seen[g] * 56; seen[g] += 1; els.append(leaf(p, 136 + g * 273, y, 262, s, [SOFT, PALE, MINT][g], NAVY, 50, 27, step=1, delay=round(k * 0.05, 2), rk=4 + g * 4 + seen[g]))
    for g, (t, c) in enumerate([("드론 띄우기", ORG), ("다친 사람 돌보기", BLU2), ("지휘하기", GRN)]): els += fold(p, 136 + g * 273, 318, 262, t, c, 58, 28, step=1, rk=4 + g * 4)
    els += [hd(p, 566, "몇 명에게 해 보나 — 168명 결과와 얼마나 닮나", NAVY, step=2, rk=20)]
    for k, (a, v) in enumerate([("5명", 0.75), ("15명", 0.90), ("30명", 0.95)]):
        y = 622 + k * 76; els += [T(p, 136, y, 110, 62, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.0, step=2, anim="fade", rk=21 + k * 2), S(p, 250, y + 8, 560, 46, PALE, shape="rect", radius=4, rd=0, step=2, anim="fade"), S(p, 250, y + 8, int(560 * v), 46, ORG if k == 1 else GRY, shape="rect", radius=4, rd=0, step=2, anim="wipe", dur=0.5, delay=k * 0.1), T(p, 826, y, 118, 62, f"{v:.2f}", fs=34, color=ORG if k == 1 else SLT, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=22 + k * 2)]
    pn = panel(p, "폴더를 새로 짤 때. 카드 서른에서 쉰 장을 주고, 묶은 뒤 이름도 붙여 달라고 합니다", "이미 있는 폴더가 괜찮은지 볼 때. 그때는 다음 장처럼 찾아보게 하는 편이 맞습니다", "이 자료 목록에서 카드로 쓸 이름을 서른 개 골라 줘. 같은 낱말이 되풀이되면 그것만 보고 묶으니 말을 바꿔 줘. 한 장에 여덟 개씩 잘라 쓸 수 있게 표로 만들어 줘")
    for e in pn: e["step"] += 1
    els += pn + last(D.band(p, "묶은 모양보다 왜 그렇게 묶었는지를 받아 적습니다", 4))
    return D.slide("cards", els, D.light_bg(n), "[말할 내용] 실제로 종이 카드를 나눠 주고 3분만 묶어 보게 해도 좋다. 모르는 카드는 옆으로 빼 두라고 한다.\n[클릭] 처음 섞인 카드, 1 묶은 모양, 2 사람 수와 언제 쓰나, 3 시킬 말, 4 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 168명에게 카드를 묶게 한 뒤 일부만 뽑아 견준 연구(Tullis · Wood, 2004)에서 전체 결과와 닮은 정도가 5명 0.75, 15명 0.90, 30명 0.95 였다(1이면 똑같다). 글쓴이는 15명을 권하고, 연구한 사람들은 20~30명을 권했다. 연구가 하나뿐이라는 점도 적어 두었다. 카드는 30~50장이 알맞다고 한다.\n"
        "[사실 · 초록] Katsanos 외(2019) — 140명이 참여한 카드 묶기 여섯 번을 견줬더니 비슷한 사람들은 비슷하게 묶었다.\n"
        "[읽는 법] 15명을 모으기 어려우면 몇 명이라도 해 보되, 결과를 그대로 쓰지 말고 까닭을 듣는 데 쓴다(우리 판단).\n[우리 판단] 견본의 카드와 묶음, 결론 띠.\n" + SRC)


@D.add
def find(n, N):
    p = "fd"; els = D.chrome(n, N, "찾아보게 하기") + [D.H1(p, "폴더가 맞는지는 이름만 보여 주고 찾게 하면 드러납니다")] + mock(p, "종이 한 장으로 하는 시험(견본 · 가상)")
    els += [T(p, 136, 306, 808, 104, "“내일 비가 올 것 같습니다.<br>드론을 띄워도 되는지 어디서 봅니까?”", fs=33, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.4, anim="fade", rk=1)]
    for k, (a, v) in enumerate([("드론 교육 일정", 2), ("안전관리", 7), ("비행 신청", 1)]):
        y = 444 + k * 82; els += fold(p, 136, y, 330, a, BLU2 if k != 1 else ORG, 62, 30, rk=2 + k * 2) + [S(p, 486, y + 8, int(330 * v / 10), 46, ORG if k == 1 else GRY, shape="rect", radius=4, rd=0, step=1, anim="wipe", dur=0.5, delay=k * 0.1), T(p, 486 + int(330 * v / 10) + 14, y, 120, 62, f"{v}명", fs=33, color=ORG if k == 1 else SLT, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=3 + k * 2)]
    els += [hd(p, 692, "묻는 말에 폴더 이름을 넣지 않습니다", NAVY, step=1, rk=9)]
    for k, (m, t, c, f) in enumerate([("×", "안전관리 자료를 찾으세요", RED, PINK), ("○", "비 올 때 띄워도 되는지", GRN, MINT)]): els.append(T(p, 136 + k * 410, 748, 398, 104, f"<b>{m}</b>&nbsp; {t}", fs=30, color=c, weight=700, align="center", valign="middle", fill=f, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=k * 0.1, rk=10 + k))
    els += panel(p, "폴더를 바꾸기 전과 바꾼 뒤. 같은 물음 다섯 개로 물어 맞힌 사람 수를 견줍니다", "만든 사람이 혼자 확인할 때. 어디 뒀는지 이미 알아서 늘 잘 찾습니다", "이 폴더 구조로 찾기 시험 물음을 다섯 개 만들어 줘. 폴더 이름에 든 낱말은 쓰지 말고, 실제로 겪을 상황으로 물어 줘. 정답 폴더는 따로 표에 적어 줘")
    els += last(D.band(p, "여럿이 같은 엉뚱한 폴더로 가면 그곳에 길을 내 줍니다", 3))
    return D.slide("find", els, D.light_bg(n), "[말할 내용] 화면의 물음을 읽고 셋 가운데 하나를 고르게 한다. 10명이라고 치고 결과를 보여 준다.\n[클릭] 처음 물음과 폴더 셋, 1 고른 사람 수와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「나무 시험」 — 화면을 꾸미지 않고 분류 이름만 보여 준 뒤 어디에서 찾겠는지 고르게 하는 방법이다. 종이로도 할 수 있다. 물음에 이름을 그대로 넣으면 답을 알려 주는 셈이라 피하고, 너무 긴 이야기도 피하라고 한다. 처음 묶음을 짤 때는 카드, 짠 것을 시험할 때는 이 방법을 쓰라고 나눈다. 까닭을 듣는 시험은 적은 사람으로도 된다.\n"
        "[읽는 법] 화면의 2 · 7 · 1명은 10명을 가정한 가상 숫자다.\n[우리 판단] 물음 다섯 개, 견본, 결론 띠.\n" + SRC)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "놓는 차례") + [D.H1(p, "차례는 가나다보다 일하는 순서로 놓습니다")] + mock(p, "같은 폴더 여섯 개, 두 가지 차례(견본 · 가상)")
    A = ["결과 보고", "계획", "교안", "명단", "설문", "운영 일정"]; B = ["계획", "명단", "운영 일정", "교안", "설문", "결과 보고"]
    els += [T(p, 136, 304, 384, 54, "가나다순", fs=32, color=SLT, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rd=0), T(p, 560, 304, 384, 54, "일하는 순서", fs=32, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=10)]
    for k in range(6):
        y = 380 + k * 80; els += fold(p, 136, y, 384, A[k], "#8896AE", 60, 31, rd=0, delay=round(k * 0.05, 2)) + fold(p, 560, y, 384, f"{k + 1}&nbsp;&nbsp;{B[k]}", ORG, 60, 31, step=1, delay=round(k * 0.08, 2), rk=11 + k)
    els += panel(p, "순서가 있는 일의 폴더. 이름 앞에 1, 2, 3 을 붙이면 컴퓨터가 그 차례를 지켜 줍니다", "이름을 이미 아는 것이 길게 늘어설 때. 사람 이름이나 소방서 이름은 가나다순이 낫습니다", "이 폴더들을 일이 벌어지는 순서로 다시 놓아 줘. 이름 앞에 두 자리 번호를 붙이고, 자주 여는 것이 아래로 밀리면 따로 알려 줘. 파일을 옮기지 말고 새 이름만 표로 보여 줘")
    els += last(D.band(p, "번호는 열을 넘길 것 같으면 01부터 붙입니다", 3))
    return D.slide("order", els, D.light_bg(n), "[말할 내용] 왼쪽에서 교육이 끝난 뒤 열 폴더를 찾아보게 한다. 맨 위에 있다.\n[클릭] 처음 가나다순, 1 일하는 순서와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 「가나다순」 — 이름을 정확히 아는 것을 고를 때는 가나다순이 괜찮다. 하지만 대개는 이름을 모르거나, 그 안에 본래의 순서가 있어서 가나다순이 그것을 가린다. 크기, 시간, 중요도, 자주 쓰는 정도로 놓는 편이 보통 낫다고 한다.\n"
        "[까닭 — 01] 1, 2, 10 을 붙이면 프로그램에 따라 1, 10, 2 로 놓이기도 해서 두 자리로 맞춘다. 윈도 탐색기는 대개 숫자 크기대로 놓는다.\n[우리 판단] 견본의 순서, 번호 붙이기, 결론 띠.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리 교안 목록에서는 세 곳부터 손볼 만합니다")]
    M = [("잘된 것", NAVY, ["주제로 나눈 폴더", "한 번에 열리는 깊이", "이름 앞의 묶음 말"], "드론 · 구급 · 안전관리자, ‘그래프 —’"), ("손볼 곳", ORG, ["폴더 없는 교안 5개", "작업 · 구급 작업본 · 보관", "레퍼런스에 79개"], "폴더는 고치지 않음. 고를 거리만"), ("해 볼 것", GRN, ["‘작업’ 폴더 뜻 정하기", "폴더 없는 것 제자리로", "동료 다섯에게 찾기 시험"], "교안 카드의 [⋯ → 폴더 옮기기…]")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 폴더 없는 교안 다섯 개를 제자리에 넣습니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 내 폴더 첫 줄을 적어 보고 겹치는 이름에 동그라미를 치게 한다.\n[클릭] 1 잘된 것, 2 손볼 곳, 3 해 볼 것, 4 결론 띠.\n"
        "[우리 자료 — 2027. 1. 1. 교안 목록 파일에서 확인] 폴더를 고르지 않은 교안 5개, 「작업」 9개, 「보관」 1개, 「구급 작업본」은 목록에 보이는 교안이 없음, 「레퍼런스」 79개(이 편을 넣기 전). 잠근 폴더와 이 기기에만 있는 것은 세지 않았다.\n"
        "[업무 폴더 첫 줄 견본] 드론 교육 · 지휘관 평가와 자격 · 소방안전교육 · 예산과 계약 · 시설과 장비 · 결재 끝난 문서. 그 아래에 계획 · 명단 · 일정 · 교안 · 설문 · 결과 보고.\n"
        "[Claude 에게 시킬 말] ‘교안 목록에서 폴더 없는 교안과 작업 폴더를 보고, 어느 폴더로 갈지 표로 제안해 줘. 옮기는 건 내가 앱에서 할게.’\n[우리 판단] 세 칸과 결론 띠, 폴더 견본.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "정리해 놓고도 못 찾게 만드는 여섯 가지입니다")]
    xs = [("약자로 지은 이름", "새로 온 사람은 모른다", "풀어 쓰기"), ("주제와 종류 섞기", "갈 곳이 두 군데다", "한 층에 기준 하나"), ("‘기타’에 쌓기", "아무도 안 열어 본다", "셋이면 이름 붙이기"), ("두 곳에 복사하기", "내용이 갈라진다", "바로 가기"), ("미리 만든 빈 폴더", "열 때마다 헛걸음", "자료가 생기면 만들기"), ("말없이 통째로 바꾸기", "모두 길을 잃는다", "미리 알리고 한 번에")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 폴더 이름 하나를 옆 사람에게 보여 주고 물어봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 우리 공용 폴더에 있는 것을 손들게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 폴더 목록에서 약자로 된 이름, 뜻이 겹치는 이름, 기준이 섞인 줄, 빈 폴더를 찾아 표로 적어 줘. 고치지는 말아 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭. 빈 폴더와 말없이 바꾸기는 겪은 대로 적은 것이고 연구를 찾은 것은 아니다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문으로 읽은 것과 초록만 본 것을 나눠 적습니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 여덟 편 — 분류 이름, 얕은 구조와 깊은 구조, 여러 곳에 속하는 항목,<br>카드 분류와 인원, 나무 시험, 대상별 메뉴, 가나다순", NAVY), ("연구 초록만", "폴더와 검색(2008 · 2019) · 폴더 깊이(2010) · 웹 메뉴 깊이(1998)<br>폴더와 꼬리표(2011 · 2013) · 카드 묶기의 일관성(2019)", "#33527F"),
            ("찾지 못한 것", "우리말 폴더 이름이나 공공기관 공용 폴더에서 잰 연구<br>빈 폴더가 찾기에 주는 영향", "#7C8AA3"), ("우리가 정한 것", "세 번 안에 나오기, 셋이면 꺼내기, 꼬리표 여덟 개까지, 물음 다섯 개<br>견본의 폴더와 파일, 11쪽의 사람 수는 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2027. 1. 1. — 이름은 지은 사람이 아니라 찾는 사람이 시험합니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] nngroup.com/articles/ 아래 category-names-suck · flat-vs-deep-hierarchy · polyhierarchy · card-sorting-definition · card-sorting-how-many-users-to-test · tree-testing · audience-based-navigation · alphabetical-sorting-must-mostly-die.\n"
        "[초록 주소] doi.org/10.1145/1402256.1402259 · doi.org/10.1002/pra2.29 · doi.org/10.1002/asi.21415 · doi.org/10.1145/274644.274649 · doi.org/10.1002/asi.22906 · doi.org/10.1080/10447318.2011.555309 · doi.org/10.1145/3290607.3312999.\n"
        "[다음에 볼 것] 교안 목록 폴더로 찾기 시험을 해 보고 맞힌 사람 수를 적어 두기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
