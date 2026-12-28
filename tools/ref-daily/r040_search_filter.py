#!/usr/bin/env python3
# 레퍼런스 040 · 찾기와 거르기 — 2026-12-28 (UI · UX 레퍼런스 교안 13회차 · 갈래 U11, 사용자 지정)
# 원문 읽음(2026-12-28): KRDS 검색(개요 · 기능 찾기 · 검색어 입력 · 결과 확인 · 상세 검색) · 필터링·정렬, Apple 「Search fields」 「Searching」,
#   닐슨 노먼 그룹 「Search: Visible and Simple」 「Site Search Suggestions」 「Scoped Search」 「User Intent Affects Filter Design」 「Helpful Filter Categories」 「No Results」 「Magnifying-Glass Icon」 「State of Ecommerce Search」.
# 검색 요약: Baymard 걸어 둔 조건 보이기(누리집이 열리지 않음).
# 우리 목록 시험: taestep/decks/index.json 84개(2026-12-28)를 지금 찾기 방식(home.js — 친 글 그대로 들어 있나)과 낱말로 나눈 방식으로 견줌. 같은 날 사용자 요청으로 앱도 고쳤다.
# 겹침 대조: 표 안에서 견주기는 028, 메뉴와 위치 표시는 018, 빈 화면 문구는 025, 영상 목록 화면은 035.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("040", "레퍼런스 040 · 찾기와 거르기 — 대충 쳐도 나오고, 무엇으로 걸렀는지 보이게",
         "검색 칸 · 띄어쓰기와 초성 받아 주기 · 추천 · 찾는 범위 · 걸러 보기 · 결과 줄 · 결과가 없을 때", "레퍼런스 040 · 찾기와 거르기",
         name="화면 만들기 — 찾기와 걸러 보기 (040)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"; DK = "#13264A"; AMB = "#FFB37A"
SRC = "[출처] 원문 읽음(2026-12-28): KRDS 검색 다섯 문서 · 필터링·정렬 / Apple 「Search fields」 「Searching」 / 닐슨 노먼 그룹 8건(검색 칸 · 추천 · 범위 · 거르개 · 결과 없음 등)."
SCOPE = "[확인 범위] 닐슨 노먼 그룹의 숫자는 대부분 미국 쇼핑몰 시험이고 2001~2018년 것이다. 견본 화면과 「시킬 말」은 새로 만든 것(우리 판단)이다."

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


def num(p, x, y, n, c=ORG, **kw):
    o = dict(anim="pop", dur=0.35, rd=0); o.update(kw)
    return T(p, x, y, 48, 48, str(n), fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=24, pad=0, lh=1.0, **o)


def lens(p, x, y, c=MUT, **kw):
    """돋보기 — 동그라미와 짧은 막대"""
    o = dict(anim="fade", rd=0); o.update(kw)
    return [S(p, x, y, 26, 26, "transparent", shape="ellipse", radius=0, stroke=c, sw=5, **o), S(p, x + 21, y + 25, 16, 6, c, shape="rect", radius=3, rot=45, **o)]


def box(p, x, y, w, t, h=68, ph=False, fs=29, st=NAVY, **kw):
    """검색 칸"""
    o = dict(anim="fade", rd=0); o.update(kw)
    return [S(p, x, y, w, h, WHITE, radius=12, stroke=st, sw=3, **o)] + lens(p, x + 20, y + h / 2 - 17, c=st, **kw) + [T(p, x + 70, y, w - 84, h, t, fs=fs, color=MUT if ph else INK, weight=500 if ph else 800, valign="middle", lh=1.0, **o)]


def chip(p, x, y, w, t, on=False, h=56, **kw):
    o = dict(anim="fade", rd=0); o.update(kw)
    return T(p, x, y, w, h, t, fs=25, color=WHITE if on else INK, weight=800, align="center", valign="middle", fill=NAVY if on else PALE, radius=28, pad=0, lh=1.0, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 화면 만들기 · 040 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 880, 270, "찾기와<br>걸러 보기", fs=112, color=WHITE, weight=900, lh=1.18, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 560, 880, 150, "대충 쳐도 나오고, 무엇으로 걸렀는지 보이게<br>검색 칸 · 추천 · 범위 · 걸러 보기 · 결과 줄의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.6, anim="fade", delay=0.5)]
    els += [S(p, 1060, 250, 740, 92, WHITE, radius=14, anim="rise", delay=0.35)] + lens(p, 1090, 276, c=NAVY, delay=0.45) + [T(p, 1150, 250, 620, 92, "ㄷㄹ", rd=0, fs=42, color=INK, weight=900, valign="middle", lh=1.0, anim="fade", delay=0.6)]
    for k, (a, b) in enumerate([("드론", " 활용 전략"), ("드론", " 전문교육기관 지정 준비"), ("드론", " 비행 전 점검표")]):
        els += [S(p, 1060, 366 + k * 116, 740, 100, DK, radius=14, stroke="#2D4672", sw=2, anim="rise", dur=0.45, delay=round(0.8 + k * 0.12, 2)), T(p, 1096, 366 + k * 116, 680, 100, f'<span style="color:{AMB}">{a}</span>{b}', rd=0, fs=36, color=WHITE, weight=700, valign="middle", lh=1.0, anim="fade", delay=round(0.9 + k * 0.12, 2))]
    els += [T(p, 1060, 736, 740, 60, "3건 · 「전체」에서 찾음", rd=0, fs=28, color="#C9D3E3", weight=700, valign="middle", lh=1.0, anim="fade", delay=1.2),
            T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 13회차. 갈래 U11 「찾기와 거르기」 — 처음 다룬다(2026-12-28 사용자 지정).\n[말할 내용] 자료가 늘면 만드는 시간보다 찾는 시간이 길어진다. 정확한 이름을 몰라도 찾아지는 화면을 다룬다.\n[앞 회차와 다른 점] 표 안에서 견주기는 028, 메뉴는 018, 빈 화면 문구는 025, 영상 목록은 035 에 있다.\n[가상] 그림의 세 결과는 지어낸 이름이다.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 찾는 사람이 지나는 세 고비") + [D.H1(p, "치기 전, 치는 동안, 친 뒤를 따로 챙깁니다")]
    C = [("치기 전", "어디에 치나", ["검색 칸을 열어 둔다", "무엇을 찾는 칸인지 적는다", "처음 범위는 ‘전체’"], NAVY), ("치는 동안", "정확히 몰라도 되나", ["띄어쓰기 · 순서 · 초성을 받는다", "추천은 결과가 있는 것만", "다른 글자를 굵게 보인다"], ORG), ("친 뒤", "맞게 찾은 건가", ["몇 건인지 먼저 보인다", "걸어 둔 조건을 늘 보인다", "없으면 다시 찾을 길을 준다"], GRN)]
    for k, (t, q, li, c) in enumerate(C):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 244, 553, 626, step=1, anim="rise", dur=0.5, delay=dl), T(p, x, 244, 553, 104, t, fs=44, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, fill=c, radius=18, pad=0, step=1, anim="fade", delay=dl, rk=k * 10 + 1),
                T(p, x + 28, 372, 497, 60, "“" + q + "”", fs=33, color=c, weight=900, align="center", lh=1.2, step=1, anim="fade", delay=dl, rk=k * 10 + 2)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 456 + j * 132, 497, 112, s, fs=32, color=INK, weight=700, align="center", valign="middle", lh=1.3, fill=PALE, radius=12, pad=10, step=2, anim="fade", delay=round(dl + j * 0.06, 2), rk=k * 10 + 3 + j)]
    els += last(D.band(p, "찾는 사람은 이름을 정확히 기억하지 못합니다", 3))
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 파일 이름을 정확히 외우는 사람은 없다. ‘드론 뭐였지’로 시작한다. 그 말을 받아 주는 화면이 좋은 화면이다.\n[클릭] 1 세 고비, 2 고비마다 할 일 셋, 3 결론 띠.\n[언제 쓰나] 항목이 스무 개를 넘는 목록(우리 기준). 화면 하나짜리 작은 서비스는 검색 없이도 된다(KRDS).\n[우리 판단] 세 고비로 묶은 것과 물음 셋.\n" + SRC)


@D.add
def first(n, N):
    p = "fs"; els = D.chrome(n, N, "첫 번이 중요하다") + [D.H1(p, "한 번에 못 찾으면, 다시 칠수록 덜 찾습니다")]
    els += [D.card(p, 110, 240, 1080, 630, anim="fade", dur=0.4), T(p, 146, 262, 1000, 50, "찾기에 성공한 비율 (미국 쇼핑몰 시험 · 2001년)", fs=29, color=MUT, weight=700, lh=1.2, anim="fade")]
    for k, (t, v, c) in enumerate([("첫 번째", 51, ORG), ("두 번째", 32, BLU), ("세 번째", 18, BLU)]):
        y = 346 + k * 166; o = {} if k == 0 else dict(step=1)
        els += [T(p, 146, y, 180, 120, t, fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=2 + k * 2, **o), S(p, 340, y + 10, v * 12, 100, c, radius=10, anim="wipe", dur=0.7, delay=0.1 * k, **o), T(p, 360 + v * 12, y, 190, 120, f"{v}%", fs=56, color=c if k == 0 else MUT, weight=900, valign="middle", lh=1.0, anim="fade", rk=3 + k * 2, **o)]
    els += [D.card(p, 1220, 240, 590, 300, step=2, anim="rise", dur=0.45, rk=20), T(p, 1250, 262, 530, 110, "거의 절반", fs=72, color=RED, weight=900, lh=1.2, step=2, anim="fade", rk=21), T(p, 1250, 384, 530, 130, "첫 찾기에 실패한 사람이<br>바로 그만둔 비율", fs=33, color=INK, weight=700, lh=1.45, step=2, anim="fade", rk=22),
            D.card(p, 1220, 570, 590, 300, step=2, anim="rise", dur=0.45, delay=0.1, rk=23), T(p, 1250, 592, 530, 110, "2.0 낱말", fs=72, color=NAVY, weight=900, lh=1.2, step=2, anim="fade", rk=24), T(p, 1250, 714, 530, 130, "한 번에 친 평균 길이.<br>짧게 쳐도 나와야 한다", fs=33, color=INK, weight=700, lh=1.45, step=2, anim="fade", rk=25)]
    els += last(D.band(p, "잘 찾는 법을 가르치지 말고, 대충 쳐도 나오게 만듭니다", 3))
    return D.slide("first", els, D.light_bg(n),
        "[말할 내용] 찾기에 실패한 사람은 말을 바꿔 다시 치지 않는다. 그냥 옆자리에 묻거나 새로 만든다.\n[클릭] 1 둘째 · 셋째 시도, 2 그만둔 비율과 길이, 3 결론 띠.\n"
        "[제3자 연구 — 닐슨 노먼 그룹(2001) 원문] 쇼핑몰 시험에서 첫 검색 51%, 둘째 32%, 셋째 18% 성공. 첫 검색에 실패한 사람의 거의 절반이 바로 그만두었다. 평균 길이는 2.0 낱말(영어).\n"
        "[그 뒤 — 같은 곳(2018) 원문] 2017년 시험에서는 다시 친 것까지 넣은 성공률이 92% 로 올랐다(2000년 64%, 2011년 74%). 그러니 51% 를 지금의 숫자로 말하지 않는다. ‘갈수록 성공률이 떨어진다’는 흐름을 보여 주려고 실었다.\n[우리 판단] 결론 띠. 우리 직원에게 잰 것이 아니다.\n" + SRC)


@D.add
def field(n, N):
    p = "fd"; els = D.chrome(n, N, "검색 칸") + [D.H1(p, "검색 칸은 열어 두고, 무엇을 찾는지 적습니다")]
    els += mock(p, "견본 — 자료 목록의 맨 윗줄")
    els += [cap(p, 136, 306, 808, "돋보기만 있으면 눈에 안 띈다", False), S(p, 136, 356, 808, 170, WHITE, radius=14, stroke=GRY, sw=2, anim="fade"), T(p, 166, 356, 300, 90, "자료 목록", rd=0, fs=32, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade")]
    for k in range(3): els.append(S(p, 700 + k * 64, 384, 36, 36, GRY2, radius=8, rd=0, anim="fade"))
    els += lens(p, 892, 386, c=GRY)
    for k in range(3): els.append(S(p, 166 + k * 254, 456, 238, 46, PALE, radius=8, rd=0, anim="fade"))
    els += [cap(p, 136, 552, 808, "넓게 열어 두고, 찾는 것을 적는다", True, step=1), S(p, 136, 602, 808, 244, WHITE, radius=14, stroke=NAVY, sw=3, step=1, anim="fade"), T(p, 166, 612, 260, 80, "자료 목록", rd=0, fs=32, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade")]
    els += box(p, 400, 620, 520, "제목 · 폴더 · 담당자", ph=True, step=1)
    for k in range(3): els.append(S(p, 166 + k * 254, 716, 238, 106, PALE, radius=8, rd=0, step=1, anim="fade"))
    els += hand(p, 860, 664, step=1, delay=0.4, rd=0)
    els += panel(p, "목록이 한 화면을 넘을 때. 자리는 오른쪽 위, 부분 검색이면 그 목록 바로 위.",
                 "PC 화면에서 돋보기 그림만 두기. 칸 안에만 도움말을 적기(치면 사라진다).",
                 "목록 오른쪽 위에 검색 칸을 늘 열어 둬 줘. 찾는 대상을 칸 이름으로 적고, 돋보기를 눌러도 Enter 를 쳐도 찾게.")
    els += D.band(p, "휴대폰에서는 돋보기만 두어도 되지만, 누르면 바로 칠 수 있어야 합니다", 3)
    return D.slide("field", els, D.light_bg(n),
        "[말할 내용] 위 견본에서 찾기 단추를 2초 안에 짚어 보라고 한다. 다른 그림 단추 사이에 묻힌다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 검색 원문] 통합 검색은 모든 화면에서 쓸 수 있게 하고(필수), 헤더 오른쪽에 같은 자리로 둔다(권장). 부분 검색은 그 목록의 오른쪽 위. 통합 검색이 아니면 칸 이름을 붙인다(필수). 칸 안의 흐린 글은 치는 순간 사라지므로 이름에 없는 정보를 거기에만 두지 않는다(필수).\n"
        "[제3자 연구 — 닐슨 노먼 그룹 원문] 돋보기만 두면 PC 에서 찾기가 더 어려워진다(2014). 칸 너비는 영어로 27자 이상을 권한다. 글쓴이가 자기 누리집에서 검색 고리를 칸으로 바꾸자 쓰는 횟수가 91% 늘었다는 사례도 있다(2001, 한 누리집).\n[확인 필요] 한글 기준 너비는 원문에 없다. 우리 자료에서 흔한 제목이 잘리지 않는지로 본다.\n[견본 주의] 견본의 흐린 글은 칸 이름을 대신한 것처럼 보이지만, 실제로 만들 때는 읽어 주는 프로그램이 읽을 이름도 따로 붙인다.\n" + SRC)


@D.add
def forgive(n, N):
    p = "fg"; els = D.chrome(n, N, "대충 쳐도 받아 주기") + [D.H1(p, "띄어쓰기 · 순서 · 초성이 달라도 찾아 줍니다")]
    els += mock(p, "찾는 자료 — 「현장지휘관의 두 번째 눈, 드론 활용 전략」")
    R = [("드론 전략", "사이에 다른 말이 끼어도"), ("전략 드론", "차례가 바뀌어도"), ("드론활용", "붙여 써도"), ("ㄷㄹ", "첫소리만 쳐도"), ("무인기", "다른 말로 불러도")]
    for k, (a, b) in enumerate(R):
        y = 312 + k * 108; dl = round(k * 0.1, 2)
        els += box(p, 136, y, 330, a, h=84, fs=34, delay=dl) + [T(p, 484, y, 300, 84, b, fs=27, color=INK, weight=700, valign="middle", lh=1.2, anim="fade", delay=dl), T(p, 800, y + 12, 144, 60, "찾음", rd=0, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=30, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl)]
    els += panel(p, "이름이 길고 사람마다 다르게 부르는 자료. 교안 · 문서 · 명단 · 장비 이름.",
                 "계좌 · 접수번호처럼 한 글자만 달라도 안 되는 것을 비슷하게 찾아 주기.",
                 "띄어 친 낱말이 모두 들어 있으면 찾아 줘. 차례와 띄어쓰기는 무시하고, 초성만 쳐도 되게. 같은 뜻 말은 이 표를 써 줘.")
    els += D.band(p, "맞춤법이 아니라 뜻이 통하면 찾아 줍니다", 3)
    return D.slide("forgive", els, D.light_bg(n),
        "[말할 내용] 다섯 줄을 하나씩 읽고 우리 폴더에서 실제로 이렇게 친 적이 있는지 묻는다.\n[클릭] 1 모두 찾음 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 검색 결과 확인 원문] 오타나 정확하지 않은 말로 찾을 수 있으므로, 비슷한 말 · 줄임말의 결과도 함께 보여 주는 것을 우수 사례로 든다.\n"
        "[제3자 연구 — 닐슨 노먼 그룹(2018) 원문] 친 낱말이 하나라도 든 것을 섞어 보이던 쇼핑몰이, 모두 든 것을 먼저 보이게 바꿔 좋아졌다고 소개한다.\n"
        "[우리 판단] 초성으로 찾기는 외국 안내서에 없는 한국어 화면의 방법이다. 효과를 잰 연구는 찾지 못했다. ‘무인기 = 드론’ 같은 짝은 저절로 되지 않는다 — 우리가 표로 정해 줘야 한다.\n[견본] 이런 찾기를 만들었을 때의 모습이다. 우리 교안 목록은 위 네 가지가 된다. ‘무인기’처럼 다른 말로 찾는 것은 아직 안 된다(다음 쪽).\n" + SRC)


@D.add
def test(n, N):
    p = "ts"; els = D.chrome(n, N, "우리 교안 목록에서 찾아 보니") + [D.H1(p, "열 번에 두 번 찾던 목록이, 이제 아홉 번 찾습니다")]
    els += [D.card(p, 110, 240, 1130, 630, anim="fade", dur=0.4)]
    for t, x, w, c in [("친 말", 146, 420, MUT), ("고치기 전", 600, 260, MUT), ("고친 뒤", 890, 320, GRN)]: els.append(T(p, x, 256, w, 50, t, rd=0, fs=27, color=c, weight=800, align="left" if x == 146 else "center", valign="middle", lh=1.0, anim="fade"))
    for k, (q, a, b) in enumerate([("드론 전략", 0, 4), ("심폐 소생술", 0, 1), ("AED 심폐소생술", 0, 1), ("공기호흡기 V4", 0, 1), ("ㄷㄹ", 0, 10)]):
        y = 318 + k * 108; dl = round(k * 0.08, 2); z = "\u200b" * k
        els += [S(p, 146, y - 6, 1058, 2, LINE, shape="rect", radius=0, anim="fade"), T(p, 146, y, 440, 96, q, fs=38, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", delay=dl, rk=k * 10 + 1), T(p, 600, y, 260, 96, f"{a}건" + z, fs=40, color=RED, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=dl, rk=k * 10 + 2),
                T(p, 890, y, 320, 96, f"→ {b}건" + z, fs=44, color=GRN, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 10 + 3)]
    els += [D.card(p, 1270, 240, 540, 300, step=1, anim="rise", dur=0.45, rk=60), T(p, 1298, 258, 490, 44, "열 가지 말로 친 결과", fs=28, color=MUT, weight=700, lh=1.2, step=1, anim="fade", rk=61),
            T(p, 1298, 310, 490, 120, f'<span style="color:{RED}">2</span> → <span style="color:{GRN}">9</span>', fs=96, color=NAVY, weight=900, lh=1.1, step=1, anim="fade", rk=62), T(p, 1298, 450, 490, 60, "하나라도 찾은 횟수", fs=30, color=INK, weight=700, lh=1.2, step=1, anim="fade", rk=63),
            D.card(p, 1270, 570, 540, 300, step=2, anim="rise", dur=0.45, rk=64), T(p, 1298, 588, 490, 44, "까닭은 하나", fs=30, color=ORG, weight=900, lh=1.2, step=2, anim="fade", rk=65), T(p, 1298, 642, 490, 210, "전에는 친 글이 <b>통째로</b> 들어 있어야 나왔다. 빈칸까지 똑같아야 했다.", fs=32, color=INK, weight=600, lh=1.5, step=2, anim="fade", rk=66)]
    els += last(D.band(p, "떠오르는 낱말을 띄어서 칩니다 — 차례는 상관없습니다", 3))
    return D.slide("test", els, D.light_bg(n),
        "[말할 내용] 남의 화면 이야기가 아니다. 고치기 전 우리 교안 목록에서는 ‘드론 전략’을 치면 한 건도 안 나왔다. 교안 이름은 ‘드론 활용 전략’이기 때문이다.\n[클릭] 1 고친 뒤와 합계, 2 까닭, 3 결론 띠.\n"
        "[우리가 잰 것 — 2026-12-28] 교안 목록 파일의 84개에 열 가지 말을 넣어 보았다. 고치기 전에는 제목 · 폴더 · 대상에 친 글이 그대로 들어 있어야 찾았고, 같은 날 낱말로 나누고 빈칸을 무시하고 초성을 받게 고쳤다. 고친 뒤 화면에서 같은 말을 다시 쳐 보았다(이 교안이 더해져 85개).\n"
        "[전체 결과: 고치기 전 → 뒤] 드론 전략 0→4, 드론전략 0→0, 심폐 소생술 0→1, 심폐소생술 1→1, AED 심폐소생술 0→1, 공기호흡기 V4 0→1, 공기 호흡기 0→2, ㄷㄹ 0→10, 평가표 선착대장 0→1, 퀴즈 1→1. 하나라도 나온 것: 2 → 9.\n"
        "[한계] 열 가지 말은 우리가 골랐다. 실제로 친 기록을 모은 것이 아니다. ‘드론전략’처럼 떨어진 낱말을 붙여 치면 지금도 안 나온다. ㄷㄹ 의 10건에는 드론이 아닌 것(‘뒤로’ · ‘달라’)도 2건 들어 있다. 교안 수가 바뀌면 숫자도 바뀐다.\n[앱] 2026-12-28 사용자 요청으로 교안 목록 찾기를 고쳤다.\n")


@D.add
def suggest(n, N):
    p = "sg"; els = D.chrome(n, N, "치는 동안 보여 주는 추천") + [D.H1(p, "추천은 결과가 있는 것만, 다른 글자를 굵게")]
    els += mock(p, "견본 — ‘훈련 계’까지 쳤을 때")
    els += [cap(p, 136, 306, 390, "똑같은 앞글자만 굵다", False)] + box(p, 136, 356, 390, "훈련 계")
    for k, (a, b) in enumerate([("훈련 계", "획서"), ("훈련 계", "획 변경"), ("훈련 계", "류장 예약")]):
        els += [S(p, 136, 436 + k * 92, 390, 80, WHITE, radius=10, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 160, 436 + k * 92, 350, 80, f"<b>{a}</b>{b}", rd=0, fs=30, color=INK, weight=400, valign="middle", lh=1.0, anim="fade")]
    els += [T(p, 136, 730, 390, 100, "셋째는 누르면 0건.<br>믿고 눌렀다가 실망한다", fs=26, color=RED, weight=700, align="center", valign="middle", lh=1.45, anim="fade")]
    els += [cap(p, 556, 306, 390, "달라지는 곳이 굵다", True, step=1)] + box(p, 556, 356, 390, "훈련 계", step=1)
    for k, (b, c) in enumerate([("획서", "12건"), ("획 변경", "3건")]):
        els += [S(p, 556, 436 + k * 92, 390, 80, WHITE, radius=10, stroke=NAVY if k == 0 else GRY2, sw=3 if k == 0 else 2, rd=0, step=1, anim="fade"), T(p, 580, 436 + k * 92, 260, 80, f"훈련 계<b>{b}</b>", rd=0, fs=30, color=INK, weight=400, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 836, 436 + k * 92, 96, 80, c, rd=0, fs=25, color=MUT, weight=700, align="right", valign="middle", lh=1.0, step=1, anim="fade")]
    els += [T(p, 556, 730, 390, 100, "0건짜리는 빼고<br>몇 건인지 함께 보인다", fs=26, color=GRN, weight=700, align="center", valign="middle", lh=1.45, step=1, anim="fade")]
    els += panel(p, "자료가 많고 이름이 비슷비슷할 때. 고르지 않아도 어떤 자료가 있는지 알려 준다.",
                 "여럿이 쓰는 PC 에 지난번 찾은 말을 띄우기. 이름 · 사건이 드러날 수 있다.",
                 "두 글자부터 추천을 다섯 줄까지 띄워 줘. 결과가 있는 것만, 건수를 붙여서. ↓ 로 고르고 Esc 로 닫히게.")
    els += D.band(p, "추천은 답이 아니라 길잡이입니다 — 끝까지 직접 치는 사람이 더 많습니다", 3)
    return D.slide("suggest", els, D.light_bg(n),
        "[말할 내용] 왼쪽은 이미 친 글자가 굵어 눈이 갈 곳이 없다. 달라지는 부분이 굵어야 고르기 쉽다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — 닐슨 노먼 그룹(2018) 원문] 추천이 나온 136번 가운데 31번(23%, 오차 7%)만 추천을 골랐다. 그래도 이름과 있는 자료를 알려 주는 도움이 된다. 결과가 없거나 엉뚱한 추천은 없느니만 못하다. 뒤에 이어 붙이는 추천이면 새로 붙는 글자를, 가운데 끼는 추천이면 친 글자를 강조한다.\n"
        "[사실 — KRDS 검색어 입력 원문] 한 글자 이상 치면 추천으로 바꾸고, ↓ 로 첫 추천으로 옮기고, Esc 로 닫고 검색 칸으로 돌아온다.\n[사실 — Apple 「Searching」 원문] 찾은 기록은 남이 볼 수 있으니 조심하고, 보여 준다면 지우는 길을 준다.\n[우리 판단] 두 글자 · 다섯 줄 · 건수 붙이기(KRDS 는 한 글자부터). 견본의 건수는 가상이다.\n" + SRC)


@D.add
def scope(n, N):
    p = "sc"; els = D.chrome(n, N, "찾는 범위") + [D.H1(p, "처음에는 전체에서 찾고, 좁힌 것은 크게 알립니다")]
    els += mock(p, "견본 — ‘드론’ 폴더를 고른 채 ‘심폐소생술’을 찾으면")
    els += [cap(p, 136, 306, 808, "있는데 없다고 말한다", False)] + box(p, 136, 352, 808, "심폐소생술", h=64) + [S(p, 136, 428, 808, 104, WHITE, radius=12, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 136, 428, 808, 104, "찾는 자료가 없습니다", rd=0, fs=31, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade")]
    els += [cap(p, 136, 556, 808, "어디서 찾았는지와 나갈 길을 함께", True, step=1)] + box(p, 136, 602, 808, "심폐소생술", h=64, step=1) + [S(p, 136, 678, 808, 168, WHITE, radius=12, stroke=NAVY, sw=3, rd=0, step=1, anim="fade"),
            T(p, 164, 686, 760, 66, "「드론」 폴더에는 없습니다. 다른 폴더에 2건 있습니다.", rd=0, fs=28, color=INK, weight=800, valign="middle", lh=1.2, step=1, anim="fade"), btn(p, 164, 766, 300, "전체에서 보기", step=1)] + hand(p, 440, 812, step=1, delay=0.4, rd=0)
    els += panel(p, "자료 종류가 뚜렷이 갈리고, 한 종류만 찾는 일이 잦을 때 범위를 고르게 한다.",
                 "처음부터 좁혀 놓기. 좁힌 것을 알리지 않은 채 ‘없습니다’라고 하기.",
                 "검색은 늘 전체에서 해 줘. 폴더를 고른 상태면 그 폴더 결과를 먼저, 다른 곳의 건수와 [전체에서 보기]를 붙여 줘.")
    els += D.band(p, "‘없습니다’라고 하기 전에, 전체를 찾아봤는지 확인합니다", 3)
    return D.slide("scope", els, D.light_bg(n),
        "[말할 내용] 사람들은 자기가 폴더를 골라 둔 것을 잊는다. 그리고 ‘여긴 없네’ 하고 새로 만든다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 범위 고르기를 쓰면 ‘전체’를 두고 처음 값으로 한다(필수). 결과 화면 위에 정한 범위를 밝힌다(필수).\n[제3자 의견 — 닐슨 노먼 그룹 「Scoped Search」 원문] 사람들은 범위를 못 보거나, 정해 둔 것을 잊는다. 처음 값은 전체로 두고, 한 번 눌러 전체로 넓히는 길을 준다. Apple 도 넓게 시작해 좁히게 하라고 적는다.\n"
        "[우리 앱 — 2026-12-28 코드 확인] TAESTEP 교안 목록은 폴더를 고른 채 찾으면 그 폴더 안에서만 찾고 다른 폴더에 있는지는 알려 주지 않았다. 같은 날 고쳐, 이제 다른 곳의 개수와 [전체에서 보기]를 보여 준다.\n[가상] 견본의 건수.\n" + SRC)


@D.add
def filters(n, N):
    p = "ft"; els = D.chrome(n, N, "걸어 둔 조건 보이기") + [D.H1(p, "무엇으로 걸렀는지, 몇 건인지 늘 보입니다")]
    els += mock(p, "견본 — 교육생 명단을 걸러 보는 화면")
    els += [T(p, 136, 306, 120, 56, "계급", rd=0, fs=26, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade"), chip(p, 250, 306, 120, "전체"), chip(p, 384, 306, 130, "소방위", on=True), chip(p, 528, 306, 130, "소방경"),
            T(p, 136, 376, 120, 56, "수료", rd=0, fs=26, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade"), chip(p, 250, 376, 120, "전체\u200b"), chip(p, 384, 376, 130, "수료"), chip(p, 528, 376, 130, "미수료", on=True)]
    els += [S(p, 136, 456, 808, 150, SOFT, radius=14, stroke=ORG, sw=3, rd=0, step=1, anim="rise", dur=0.45), T(p, 160, 466, 420, 60, "240명 가운데 <b>7명</b>", rd=0, fs=33, color=INK, weight=600, valign="middle", lh=1.0, step=1, anim="fade"),
            T(p, 160, 534, 190, 56, "소방위 ×", rd=0, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=28, pad=0, lh=1.0, step=1, anim="fade"), T(p, 364, 534, 190, 56, "미수료 ×", rd=0, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=28, pad=0, lh=1.0, step=1, anim="fade"),
            T(p, 740, 534, 190, 56, "모두 지우기", rd=0, fs=26, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    for k, t in enumerate(["김○○ · 소방위 · 미수료", "이○○ · 소방위 · 미수료", "박○○ · 소방위 · 미수료"]): els += row(p, 136, 626 + k * 76, 808, t, h=66)
    els += panel(p, "조건을 둘 이상 겹쳐 거를 때. 조건 칸이 셋 이상이면 한 번에 푸는 단추를 꼭 둔다.",
                 "조건 칸을 접어 두고 걸린 표시를 안 하기. 결과가 일부인 줄 모르고 보고한다.",
                 "결과 위에 ‘전체 몇 명 가운데 몇 명’과 걸린 조건을 하나씩 × 로 지울 수 있게 띄워 줘. [모두 지우기]도.")
    els += D.band(p, "7명을 전체로 알고 보고하는 실수를 막습니다", 3)
    return D.slide("filters", els, D.light_bg(n),
        "[말할 내용] 엑셀에서 걸러 둔 것을 잊고 합계를 낸 적이 있는지 묻는다. 같은 사고다.\n[클릭] 1 걸린 조건 줄 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 필터링·정렬 원문] 넓은 화면에서는 거르개를 숨기지 않는다. 조건이 걸렸음을 눈에 띄게 알린다. 속성이 셋 이상이면 한 번에 푸는 기능을 둔다. 결과 수는 읽어 주는 프로그램에도 바로 전달되게 한다.\n"
        "[검색 요약 — Baymard, 원문은 열지 못함] 조사한 쇼핑몰의 28% 가 걸린 조건을 모아 보여 주지 않고, 그러면 사람들이 헤매고 조건 풀기가 어려워진다고 한다.\n[이름과 차례 — 닐슨 노먼 그룹 원문] 거르개 이름은 누구나 아는 말로, 자주 쓰는 것을 위에. ‘종류’처럼 흐릿한 이름은 피한다.\n[날짜 — KRDS 원문] 날짜는 하루가 아니라 기간으로 거르게 한다.\n[가상] 견본의 인원.\n" + SRC)


@D.add
def apply_(n, N):
    p = "ap"; els = D.chrome(n, N, "언제 거를까") + [D.H1(p, "빠르면 누르는 즉시, 느리면 모아서 한 번에")]
    G = [("누르는 즉시", "누를 때마다 결과가 바뀐다", ["조건을 하나 둘만 고른다", "1초 안에 결과가 나온다", "이것저것 눌러 보며 찾는다"], "교안 목록 · 명단", NAVY), ("모아서 한 번에", "[적용]을 눌러야 바뀐다", ["조건을 여럿 정해 놓고 온다", "결과가 느리게 나온다", "휴대폰에서 고른다"], "기간 · 부서별 실적 조회", ORG)]
    for k, (t, d, li, ex, c) in enumerate(G):
        x = 110 + k * 860; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 840, 630, anim="rise", dur=0.5, delay=dl, stroke=c, sw=3), T(p, x, 240, 840, 96, t, fs=42, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=18, pad=0, lh=1.0, anim="fade", delay=dl, rk=k * 10 + 1), T(p, x + 36, 354, 768, 56, d, fs=32, color=c, weight=900, align="center", lh=1.2, anim="fade", delay=dl, rk=k * 10 + 2)]
        for j, s in enumerate(li):
            els += [num(p, x + 40, 442 + j * 96, j + 1, c=c, step=1, delay=round(dl + j * 0.06, 2)), T(p, x + 110, 428 + j * 96, 690, 76, s, fs=33, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=round(dl + j * 0.06, 2), rk=k * 10 + 3 + j)]
        els += [T(p, x + 36, 736, 768, 104, "우리 자료라면 — " + ex, fs=30, color=c, weight=900, align="center", valign="middle", fill=SOFT if c == ORG else PALE, radius=12, pad=10, lh=1.3, step=2, anim="fade", delay=dl, rk=k * 10 + 8)]
    els += last(D.band(p, "어느 쪽이든, 고르는 동안 화면이 맨 위로 튀지 않게 합니다", 3))
    return D.slide("apply", els, D.light_bg(n),
        "[말할 내용] 식당에서 첫 음식을 말하자마자 차림표를 가져가 버리면 곤란하다. 여럿 고를 사람은 기다려 줘야 한다.\n[클릭] 1 맞는 경우 셋씩, 2 우리 자료, 3 결론 띠.\n[언제 쓰나 · 피할 때] 두 칸의 세 줄. 결과가 느린데 누를 때마다 다시 불러오는 것이 가장 나쁘다.\n[Claude 에게 시킬 말] 명단은 누르는 즉시 거르고, 실적 조회는 [적용]을 눌러야 바뀌게 해 줘. 거른 뒤에도 보던 자리를 지켜 줘.\n"
        "[사실 — KRDS 필터링·정렬 원문] 속성 한두 개이고 빠르면 즉각 표시, 고르는 데 오래 걸리거나 조회가 느리면 일괄 표시가 알맞다. 거른 뒤 글쇠 초점은 방금 고른 칸(일괄이면 단추)에 남긴다.\n[제3자 의견 — 닐슨 노먼 그룹(2016) 원문] 둘러보는 사람에게는 즉시, 조건을 정해 온 사람과 휴대폰에는 모아서. 1초 안에 나오면 즉시 거르기가 덜 거슬린다. 식당 비유도 이 글에서 왔다. 결과가 적을 때는 맨 위로 보내는 편이 낫다는 예외도 적었다.\n[우리 판단] 우리 자료 예시 둘.\n" + SRC)


@D.add
def result(n, N):
    p = "rs"; els = D.chrome(n, N, "결과 줄과 차례") + [D.H1(p, "결과 한 줄만 보고 고를 수 있게 담습니다")]
    els += mock(p, "견본 — ‘안전관리’를 찾은 결과")
    els += [cap(p, 136, 306, 808, "이름만 있으면 다 열어 봐야 안다", False)]
    for k, t in enumerate(["계획(최종)", "계획(최종) 수정"]): els += row(p, 136, 352 + k * 72, 808, t, h=62)
    els += [cap(p, 136, 516, 808, "맞은 곳 · 종류 · 날짜 · 있는 곳", True, step=1), T(p, 136, 562, 400, 44, "<b>2건</b> · 전체에서 찾음", rd=0, fs=26, color=INK, weight=600, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 640, 562, 304, 44, "정렬: 관련도순", rd=0, fs=26, color=NAVY, weight=800, align="right", valign="middle", lh=1.0, step=1, anim="fade")]
    H = f'<span style="background:#FFE0C7;padding:0 4px">안전관리</span>'
    for k, (a, b) in enumerate([(f"드론 교육 {H} 계획", "한글 · 2026. 11. 3. · 드론 교육훈련"), (f"수난 훈련 계획 — 3장 {H}", "한글 · 2026. 6. 12. · 보관함")]):
        y = 616 + k * 118
        els += [S(p, 136, y, 808, 106, WHITE, radius=10, stroke=NAVY if k == 0 else GRY2, sw=2, rd=0, step=1, anim="fade"), T(p, 160, y + 8, 770, 50, a, rd=0, fs=30, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 160, y + 58, 770, 40, b, rd=0, fs=25, color=MUT, weight=600, valign="middle", lh=1.0, step=1, anim="fade")]
    els += panel(p, "처음 차례는 관련도순. 새것이 중요한 공지 · 회의록은 최신순을 바로 옆에.",
                 "가나다순을 처음 값으로 두기. 친 말이 어디에 맞았는지 안 보이기.",
                 "결과마다 맞은 낱말에 옅은 바탕을 깔고, 종류 · 고친 날 · 폴더를 한 줄로 붙여 줘. 제목에 맞은 것을 본문보다 위에.")
    els += D.band(p, "열어 보고 닫는 횟수가 줄면 좋은 결과 화면입니다", 3)
    return D.slide("result", els, D.light_bg(n),
        "[말할 내용] ‘계획(최종) 수정’은 찾아도 무엇인지 모른다. 파일 이름이 나쁘면 찾기도 나빠진다. 13쪽에서 이름 짓는 법을 본다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 검색 결과 확인 원문] 결과 수를 보인다(필수). 친 말을 검색 칸에 남긴다(권장). 처음 차례는 정확도 · 관련도순(권장). 정렬은 목록 오른쪽 위에 둔다.\n[사실 — Apple 「Search fields」 원문] 가장 맞는 결과를 먼저 보이고, 갈래로 묶는 것도 생각한다.\n[우리 판단] 한 줄에 담을 네 가지, 맞은 낱말에 바탕 깔기, 결론 띠. 견본의 문서는 가상이다.\n" + SRC)


@D.add
def zero(n, N):
    p = "zr"; els = D.chrome(n, N, "결과가 없을 때") + [D.H1(p, "‘없습니다’ 다음에 갈 길을 하나 이상 줍니다")]
    els += mock(p, "견본 — ‘공기호읍기’로 잘못 쳤을 때")
    els += box(p, 136, 312, 808, "공기호읍기", h=72) + [S(p, 136, 402, 808, 444, WHITE, radius=14, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 166, 418, 750, 60, "「공기호읍기」와 맞는 자료가 없습니다", rd=0, fs=33, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade")]
    for k, (a, b) in enumerate([("혹시 이것인가요?", "공기호흡기 — 6건"), ("짧게 다시", "‘호흡기’로 찾기"), ("넓혀서", "보관함까지 찾기"), ("그래도 없으면", "자료 담당에게 묻기")]):
        y = 494 + k * 86
        els += [T(p, 166, y, 250, 70, a, rd=0, fs=27, color=MUT, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.1, 2)), T(p, 420, y, 494, 70, b, rd=0, fs=29, color=WHITE if k == 0 else NAVY, weight=800, valign="middle", fill=NAVY if k == 0 else PALE, radius=10, pad=20, lh=1.0, step=1, anim="rise", dur=0.4, delay=round(k * 0.1, 2))]
    els += panel(p, "늘. 자료가 정말 없을 때도, 오타일 때도, 조건을 걸어 둔 때도 나온다.",
                 "없다는 말을 작은 글씨로 구석에 두기. 농담이나 우스운 그림 넣기.",
                 "결과가 0건이면 친 말을 그대로 보여 주고, 비슷한 말 · 조건 지우기 · 전체에서 찾기 가운데 맞는 단추만 띄워 줘.")
    els += D.band(p, "0건은 끝이 아니라, 다시 찾게 돕는 화면입니다", 3)
    return D.slide("zero", els, D.light_bg(n),
        "[말할 내용] 친 말을 크게 되돌려 보여 주면 오타를 스스로 알아챈다. 이것이 가장 값싼 도움이다.\n[클릭] 1 네 가지 길 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 결과가 없으면 분명히 알리고 알맞은 대안을 준다(필수).\n[제3자 연구 — 닐슨 노먼 그룹(2014) 원문] 없다는 글이 작고 구석에 있어 아예 못 본 사람이 시선 추적에 잡혔다. 친 말 되풀이 · 고쳐 쓸 검색 칸 · 결과가 있는 비슷한 말 · 바꿔 치는 요령을 권하고, 놀리는 듯한 그림은 피하라고 한다.\n[겹치지 않게] 빈 화면의 문구 자체는 025 에 있다. 여기는 다시 찾는 길만 다룬다.\n[우리 판단] 네 가지 길의 차례. ‘비슷한 말 찾기’는 따로 만들어야 하는 기능이다. 견본의 건수는 가상.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "프로그램을 못 고쳐도, 이름은 오늘 고칠 수 있습니다")]
    els += [D.card(p, 110, 240, 1700, 300, anim="rise", dur=0.5), T(p, 140, 256, 1000, 48, "파일 이름 = 찾을 때 칠 말을 넣은 것", fs=31, color=NAVY, weight=900, lh=1.2, anim="fade")]
    for k, (t, d, w, c) in enumerate([("2026-11-03", "날짜 먼저", 330, NAVY), ("드론교육", "업무 이름", 330, ORG), ("안전관리계획", "문서 내용", 420, GRN), ("v2", "판", 180, "#7C8AA3")]):
        x = 140 + [0, 360, 720, 1170][k]
        els += [T(p, x, 324, w, 96, t, rd=0, fs=42, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=1, anim="rise", dur=0.45, delay=round(k * 0.1, 2)), T(p, x, 430, w, 48, d, rd=0, fs=28, color=c, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.1, 2))]
    els += [T(p, 1530, 324, 260, 154, "‘최종’ · ‘수정’ ·<br>‘새 문서’는<br>쓰지 않는다", fs=28, color=RED, weight=800, valign="middle", lh=1.4, step=1, anim="fade", delay=0.4), T(p, 140, 484, 1340, 44, "예: 2026-11-03 드론교육 안전관리계획 v2.hwpx", fs=27, color=INK, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=0.4)]
    G = [("교안 목록", "낱말을 띄어서 친다.<br>첫소리만 쳐도 찾는다.", "드론 전략 → 드론 활용 전략", GRN), ("문서함 빠른 열기", "Ctrl 과 K 를 함께 누른다.<br>초성으로도 찾는다.", "ㄷㄹ → 드론", GRN), ("엑셀 명단", "거른 뒤 왼쪽 아래에서<br>‘몇 개 가운데 몇 개’를 본다.", "합계를 내기 전에 조건부터 확인", NAVY)]
    for k, (t, d, m, c) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.1, 2)
        els += [D.card(p, x, 564, 553, 306, step=2, anim="rise", dur=0.45, delay=dl), T(p, x + 28, 580, 500, 52, t, fs=34, color=NAVY, weight=900, lh=1.2, step=2, anim="fade", delay=dl, rk=30 + k * 3), T(p, x + 28, 642, 505, 110, d, fs=29, color=INK, weight=600, lh=1.5, step=2, anim="fade", delay=dl, rk=31 + k * 3), T(p, x + 28, 776, 497, 66, m, fs=27, color=c, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=2, anim="fade", delay=dl, rk=32 + k * 3)]
    els += last(D.band(p, "내가 나중에 칠 말을, 지금 이름에 넣어 둡니다", 3))
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 좋은 이름은 검색 기능보다 먼저다. 석 달 뒤의 내가 무엇이라고 칠지 생각하고 그 말을 이름에 넣는다.\n[클릭] 1 이름 네 칸, 2 지금 쓰는 도구 셋, 3 결론 띠.\n[Claude 에게 시킬 말] 이 폴더의 파일 이름 목록을 ‘날짜 업무 내용 판’ 차례로 고친 표를 만들어 줘. 확실하지 않은 날짜는 비워 두고, 실제 파일은 내가 확인한 뒤에 바꿀게.\n"
        "[우리가 확인한 것 — 2026-12-28 코드] 교안 목록은 같은 날 고쳐, 띄어 친 낱말과 초성을 받는다. 문서함(DOC MASTER) 빠른 열기는 초성을 받는다고 화면에 적혀 있다.\n[우리 판단] 이름 네 칸의 차례. 부서에 정한 이름 규칙이 있으면 그것이 먼저다.\n[확인 필요] 엑셀의 ‘몇 개 가운데 몇 개’ 표시는 판과 설정에 따라 안 보일 수 있다.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "있는 자료를 못 찾게 만드는 여섯 가지")]
    xs = [("똑같이 쳐야만 나옴", "빈칸 하나에 0건이 된다", "낱말로 나눠 찾기"), ("몰래 좁혀 놓은 범위", "없는 줄 알고 새로 만든다", "처음은 전체, 좁히면 알리기"), ("숨은 조건", "일부를 전체로 안다", "걸린 조건과 건수 띄우기"),
          ("어려운 거르개 이름", "눌러 봐야 뜻을 안다", "교육생도 아는 말로"), ("고를 것이 너무 많음", "고르다 지친다", "자주 쓰는 셋만 먼저"), ("막다른 0건", "다시 칠 말을 모른다", "비슷한 말과 단추 주기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "못 찾은 자료는 없는 자료와 같습니다", 3))
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞의 셋은 우리 화면에서도 나온다. 뒤의 셋은 새로 만들 때 조심한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실 — KRDS 필터링·정렬 원문] 거르개 이름은 짧고 정확하게, 어려운 말 · 줄임말을 피한다. 지나치게 잘게 나누면 부담이 된다. 안 쓰는 항목은 뺀다.\n[우리는 쓰지 않음] 찾기 칸에 AI 표시와 반짝이는 테두리를 두르는 꾸밈 — 우리 화면 꾸밈 기준(강조색 하나 · 빛 번짐 없음)과 맞지 않는다.\n[우리 판단] 까닭 문장, ‘자주 쓰는 셋’, 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "‘검색 넣어 줘’보다 칠 말을 예로 줍니다")]
    cs = [("찾기 만들기", "이 목록에 검색 칸을 넣어 줘. ‘드론 전략’ · ‘전략 드론’ · ‘ㄷㄹ’을 쳐도 「드론 활용 전략」이 나와야 해. 다 만든 뒤 이 세 말로 직접 쳐 보고 결과를 보여 줘."),
          ("걸러 보기", "계급 · 기수 · 수료로 거르게 해 줘. 걸린 조건과 ‘몇 명 가운데 몇 명’을 결과 위에 띄우고, 하나씩 또는 모두 지울 수 있게."),
          ("0건 화면", "결과가 없을 때 화면을 만들어 줘. 친 말을 그대로 보여 주고, 조건이 걸렸으면 조건 지우기를, 폴더 안이면 전체에서 찾기를 띄워 줘."),
          ("점검", "우리가 자주 칠 말 열 개를 넣어 보고, 몇 건 나오는지 표로 만들어 줘. 0건이면 자료가 없는 건지 못 찾은 건지 갈라서.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "점검은 화면을 보는 것이 아니라, 실제로 쳐 보는 것입니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 넷째가 가장 쓸모 있다. 6쪽의 표가 바로 이 점검으로 나온 것이다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이다. 첫째~셋째는 실제로 넣어 결과를 견줘 보지 않았다.\n[함께 볼 것] 명단과 현황표 028, 빈 화면과 실패 025, 길 찾기 018.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준은 원문에서, 0건 시험은 우리 목록에서 나왔습니다")]
    rows = [("원문 읽음", "KRDS 검색 다섯 문서 · 필터링·정렬 / Apple 「Search fields」 「Searching」<br>닐슨 노먼 그룹 8건 — 검색 칸 · 돋보기 · 추천 · 범위 · 거르개 둘 · 결과 없음 · 쇼핑몰 검색", NAVY),
            ("일부만 읽음", "검색 요약 — Baymard 걸어 둔 조건 보이기(28%)<br>이 작업 환경에서 누리집이 열리지 않아 원문을 보지 못함", "#7C8AA3"),
            ("조심할 점", "51 · 32 · 18% 는 2001년, 23% 는 2018년 글의 숫자 — 미국 쇼핑몰 시험<br>초성으로 찾기의 효과를 잰 연구는 찾지 못함", "#7C8AA3"),
            ("우리가 한 것", "교안 84개 목록에 열 가지 말을 넣어 견주고, 교안 목록 찾기를 고침(2026. 12. 28.)<br>견본 화면 · 파일 이름 네 칸 · 지시문은 우리 판단", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 우리 직원에게 시험한 결과는 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소] krds.go.kr/html/site/service/service_02_01~05.html(검색) · global/global_10.html(필터링·정렬) / developer.apple.com/design/human-interface-guidelines/search-fields · searching / nngroup.com/articles/ search-visible-and-simple(2001) · site-search-suggestions(2018) · scoped-search · applying-filters(2016) · filter-categories-values(2018) · search-no-results-serp(2014) · magnifying-glass-icon(2014) · state-ecommerce-search(2018).\n"
        "[검색 요약] baymard.com/blog/how-to-design-applied-filters.\n[다음에 볼 것] U12 요즘 경향 뜯어보기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
