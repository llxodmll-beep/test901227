#!/usr/bin/env python3
# 레퍼런스 036 · 처음 쓰는 사람 안내와 도움말 — 2026-12-28 (UI · UX 레퍼런스 교안 11회차 · 갈래 U9 처음 쓰는 사람)
# 원문 읽음(2026-12-28): KRDS 「도움」(global_02) · 「도움 패널」(component_08_01) · 「따라하기 패널」(08_02) · 「맥락적 도움말」(08_03) · 「코치마크」(08_04) /
#   Apple 안내서 「Onboarding」 · 「Offering help」 / 닐슨 노먼 그룹 「Mobile Tutorials」(70명 시험) · 「Mobile-App Onboarding」(2020) · 「Instructional Overlays and Coach Marks」 · 「Tooltip Guidelines」 · 「Help and Documentation」(2020) · 「Progressive Disclosure」.
# 겹침 대조: 024(알림의 세기) · 025(빈 화면에서 시작시키기) · 027(입력 칸 설명) · 029(슬라이드 기억 원리) · 030(그림 단추 이름)은 다시 다루지 않는다. 여기는 ‘처음 안내’와 ‘도움말’만.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("036", "레퍼런스 036 · 처음 쓰는 사람 안내 — 설명서 대신, 그 자리에서 한 번에 하나",
         "첫 화면 · 하나씩 짚는 안내 · 따라 하기 · 물음표 도움말 · 차차 보여 주기 · 도움말 글을 정하는 기준", "레퍼런스 036 · 처음 쓰는 사람 안내",
         name="화면 만들기 — 처음 쓰는 사람 안내와 도움말 (036)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"
SRC = "[출처] 원문 읽음(2026-12-28): KRDS(krds.go.kr) 「도움」 · 「도움 패널」 · 「따라하기 패널」 · 「맥락적 도움말」 · 「코치마크」 / Apple 안내서 「Onboarding」 · 「Offering help」 / 닐슨 노먼 그룹 「Mobile Tutorials: Wasted Effort or Efficiency Boost?」 · 「Mobile-App Onboarding」(2020) · 「Instructional Overlays and Coach Marks for Mobile Apps」 · 「Tooltip Guidelines」 · 「Help and Documentation」(2020) · 「Progressive Disclosure」."
SCOPE = "[확인 범위] 견본은 모두 도형으로 그린 가상 화면이다. 「시킬 말」 · 예문 · 우리 자료 풀이는 새로 쓴 것(우리 판단). 우리 교육생에게 보여 견줘 보지는 않았다."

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


def tip(p, x, y, w, h, t, d, foot, act="다음", c=ORG, **kw):
    """안내 말풍선 — 제목 · 지시 · 몇 번째 / 단추"""
    o = dict(anim="rise", dur=0.45); o.update(kw); f = dict(o, anim="fade")
    return [S(p, x, y, w, h, WHITE, radius=14, stroke=c, sw=3, **o), T(p, x + 22, y + 16, w - 44, 40, t, rd=0, fs=27, color=NAVY, weight=900, lh=1.25, **f),
            T(p, x + 22, y + 60, w - 44, h - 132, d, rd=0, fs=25, color=INK, weight=600, lh=1.4, **f),
            T(p, x + 22, y + h - 60, 90, 44, foot, rd=0, fs=24, color=MUT, weight=700, valign="middle", lh=1.0, **f), T(p, x + w - 252, y + h - 62, 112, 46, "그만 보기", rd=0, fs=24, color=MUT, weight=700, align="center", valign="middle", lh=1.0, **f), btn(p, x + w - 132, y + h - 62, 112, act, f=c, h=46, fs=24, **f)]


def app(p, x, y, w, h, title="교육 신청", **kw):
    """화면 틀 — 머리줄 + 흰 화면"""
    o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y, w, h, WHITE, radius=16, stroke=GRY, sw=2, **o), S(p, x, y, w, 58, NAVY, radius=16, **o), T(p, x + 22, y, w - 44, 58, title, rd=0, fs=25, color=WHITE, weight=800, valign="middle", lh=1.0, **o)]


def spot(p, x, y, w, h, **kw):
    """짚어 주는 테두리"""
    o = dict(anim="pop", dur=0.4); o.update(kw)
    return S(p, x - 8, y - 8, w + 16, h + 16, "rgba(232,89,12,0.10)", radius=16, stroke=ORG, sw=5, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 화면 만들기 · 036 · 2026. 12. 28.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 880, 380, "처음 쓰는 사람<br>안내와 도움말", fs=104, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 560, 860, 150, "설명서 대신, 그 자리에서 한 번에 하나<br>첫 화면 · 짚어 주기 · 따라 하기 · 물음표 도움말의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.6, anim="fade", delay=0.5)]
    els += app(p, 1060, 170, 740, 760, delay=0.4)
    for k, t in enumerate(["이름", "소속", "교육 날짜"]): els += row(p, 1100, 262 + k * 92, 660, t, h=70, delay=0.5 + k * 0.08)
    els += [btn(p, 1100, 826, 660, "신청하기", f=GRY, h=74, delay=0.8), spot(p, 1100, 446, 660, 70, delay=1.0)]
    els += tip(p, 1100, 544, 660, 246, "날짜를 먼저 고릅니다", "고르면 빈자리가 있는 기수만 보입니다.<br>나중에 바꿀 수 있습니다.", "1 / 3", delay=1.2)
    els += [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 11회차. 갈래 U9 「처음 쓰는 사람」 — 처음 다룬다.\n[말할 내용] 새 화면을 처음 연 사람은 설명을 읽으러 온 것이 아니라 일을 하러 왔다. 그래서 설명은 일하는 그 자리에서 하나씩 준다.\n[앞 회차와 다른 점] 빈 화면에서 시작하게 하기는 025, 입력 칸의 설명은 027 에 있다.\n[우리 판단] 견본과 표지 문구.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 처음 · 쓰는 중 · 막혔을 때") + [D.H1(p, "도움은 처음에 몰아주지 않고 세 때로 나눠 줍니다")]
    cols = [("처음 열 때", "바로 시작하게", ["설명 화면을 줄이거나 뺀다", "꼭 필요한 것만 묻는다", "언제든 건너뛸 수 있게"], NAVY),
            ("쓰는 중", "그 자리에서 하나씩", ["짚어 주기는 한 화면 넷 이하", "직접 해 보면 넘어간다", "자세한 것은 물음표 안에"], ORG),
            ("막혔을 때", "찾아서 바로 풀게", ["찾기 칸과 묶음을 둔다", "차례는 번호로 쓴다", "그래도 안 되면 물을 곳"], NAVY)]
    for k, (t, kk, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})), D.tag(p, x + 28, 266, 160, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 330, 510, 80, kk, fs=44, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1), S(p, x + 28, 430, 497, 3, LINE, shape="rect", radius=0, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 478 + j * 122, 52, 52, str(j + 1), rd=0, fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 478 + j * 122, 440, 52, s, fs=29, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "가장 좋은 안내는 안내가 필요 없는 화면입니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 새 프로그램을 처음 켰을 때 나온 설명 화면을 끝까지 읽은 적이 있는지 묻고 시작한다.\n[클릭] 1 세 때, 2 할 일 셋씩, 3 결론 띠.\n"
        "[사실 — KRDS 「도움」 원문] 도움말을 셋으로 나눈다: 늘 보이는 것(고정형), 눌러야 나오는 것(사용자 요청), 문제를 겪고 찾아가는 것(반응형 — 자주 묻는 질문 · 도움말 메뉴).\n[우리 판단] 그 셋을 ‘처음 · 쓰는 중 · 막혔을 때’라는 때로 바꿔 묶은 것은 우리 풀이다. 결론 띠도 우리 문장이며, 닐슨 노먼 그룹이 ‘되도록 처음 안내를 만들지 말고 그 힘을 화면을 쉽게 만드는 데 쓰라’고 권하는 것과 뜻이 같다.\n" + SRC + "\n" + SCOPE)


@D.add
def study(n, N):
    p = "st"; els = D.chrome(n, N, "근거 — 먼저 읽힌 설명은 도움이 됐을까") + [D.H1(p, "설명을 먼저 읽은 사람이 더 어렵게 느꼈습니다")]
    cs = [("과제를 해낸 비율", "%", 91, 94, 100, "비슷함", "우연으로도 나올 만한 차이", MUT), ("쉬웠던 정도(7점 만점)", "점", 4.92, 5.49, 7, "읽은 쪽이 낮음", "셋 가운데 이것만 뜻있는 차이", ORG), ("걸린 시간", "초", 93, 85, 110, "비슷함", "우연으로도 나올 만한 차이", MUT)]
    for k, (t, u, a, b, mx, v, d, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 520, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if k == 1 else {})), T(p, x + 28, 262, 500, 46, t, fs=30, color=NAVY, weight=900, lh=1.2, anim="fade", delay=dl, rk=k * 10 + 1)]
        for j, (nm, val, col) in enumerate([("설명을 읽음", a, NAVY), ("건너뜀", b, ORG if k == 1 else BLU)]):
            y = 330 + j * 130
            els += [T(p, x + 28, y, 260, 40, nm + "\u200b" * k, fs=26, color=INK, weight=700, lh=1.2, step=1, anim="fade", delay=dl, rk=k * 10 + 2 + j), T(p, x + 300, y - 10, 226, 54, f"{val}{u}", fs=38, color=col if col != BLU else MUT, weight=900, align="right", lh=1.2, step=1, anim="fade", delay=dl, rk=k * 10 + 2 + j),
                    S(p, x + 28, y + 52, 497, 34, PALE, radius=6, step=1, anim="fade", delay=dl), S(p, x + 28, y + 52, round(497 * val / mx), 34, col, radius=6, step=1, anim="wipe", dur=0.7, delay=dl + 0.15)]
        els += [T(p, x + 28, 606, 497, 54, v + "\u200b" * k, fs=32, color=c if c == ORG else NAVY, weight=900, lh=1.2, step=2, anim="fade", delay=dl, rk=k * 10 + 5), T(p, x + 28, 668, 497, 44, d + "\u200b" * k, fs=26, color=MUT, weight=600, lh=1.2, step=2, anim="fade", delay=dl, rk=k * 10 + 6)]
    els += [T(p, 110, 780, 1700, 92, "처음 켤 때 넘겨 보는 설명 카드를 쓴 아이폰 앱 4개 · 70명(35명씩) 시험. <b>간단한 앱이었으므로 복잡한 업무 화면까지 그렇다고 넓혀 말하지 않는다.</b>", fs=26, color=INK, weight=600, valign="middle", lh=1.45, fill=SOFT, radius=14, pad=24, step=2, anim="fade", delay=0.2, rk=50)]
    els += last(D.band(p, "읽히는 데 쓸 힘을 화면을 쉽게 만드는 데 씁니다", 3))
    return D.slide("study", els, D.light_bg(n),
        "[말할 내용] 막대만 보면 셋 다 차이가 있어 보인다. 그러나 뜻있는 차이는 가운데 하나뿐이라고 꼭 말한다.\n[클릭] 1 숫자, 2 풀이와 한계, 3 결론 띠.\n[언제 쓰나] 설명 화면을 만들자는 말이 나왔을 때 근거로. [피할 때] 이 숫자 하나로 모든 교육 안내가 쓸모없다고 말하기.\n[Claude 에게 시킬 말] 이 화면의 첫 안내를 모두 뽑아, 안내를 없애고 화면을 고치면 되는 것과 꼭 남길 것으로 나눠 줘.\n"
        "[제3자 연구 — 닐슨 노먼 그룹 「Mobile Tutorials」 원문] 간단한 아이폰 앱 4개, 처음 쓰는 70명(읽은 35 · 건너뛴 35). 성공률 91% 와 94%(p=0.443, 뜻있는 차이 아님). 쉬움 점수 4.92 와 5.49(7점 만점, p=0.047, 뜻있는 차이). 걸린 시간 93.49초와 85.17초(p>0.1, 뜻있는 차이 아님 — 화면에는 반올림). 시간에는 설명을 읽은 시간이 들어 있지 않다. 글쓴이도 앱이 넷뿐이라 다른 앱에 그대로 맞지 않을 수 있다고 적었다.\n"
        "[읽는 법] ‘우연으로 볼 수 있는 차이’는 통계에서 뜻있는 차이라고 할 수 없다는 말을 쉽게 푼 것이다. 막대 끝의 최댓값은 100% · 7점 · 110초(110초는 그리려고 정한 값).\n[우리 판단] 결론 띠와 ‘복잡한 업무 화면까지 넓히지 않는다’는 제한.\n" + SRC)


@D.add
def first(n, N):
    p = "fs"; els = D.chrome(n, N, "처음 열 때 1 — 첫 화면") + [D.H1(p, "첫 화면은 설명이 아니라 할 일로 엽니다")]
    els += mock(p, "견본 — 교육 신청을 처음 연 사람(가상)")
    els += [cap(p, 136, 306, 390, "다섯 장을 넘겨야 시작", False)] + phone(p, 156, 356, 350, 490)
    els += [S(p, 206, 406, 250, 150, GRY2, radius=12, anim="fade"), T(p, 186, 576, 290, 90, "반갑습니다!<br>다섯 가지 기능을 소개합니다", rd=0, fs=24, color=INK, weight=700, align="center", lh=1.4, anim="fade")]
    els += [S(p, 266 + j * 28, 694, 14, 14, ORG if j == 0 else GRY2, shape="ellipse", radius=0, anim="fade") for j in range(5)] + [btn(p, 196, 746, 270, "다음", f=GRY, h=60)]
    els += [cap(p, 556, 306, 390, "바로 할 일이 보인다", True, step=1)] + phone(p, 576, 356, 350, 490, step=1)
    els += [T(p, 606, 392, 290, 44, "어떤 교육을 찾나요?", rd=0, fs=27, color=NAVY, weight=900, lh=1.2, step=1, anim="fade")]
    for j, t in enumerate(["이번 달 교육", "내 신청 확인", "수료증 받기"]): els.append(btn(p, 606, 452 + j * 84, 290, t, f=ORG if j == 0 else NAVY, h=68, step=1, delay=round(j * 0.08, 2)))
    els += [T(p, 606, 720, 290, 90, "<u>사용법 보기</u><br>언제든 다시 볼 수 있음", rd=0, fs=24, color=MUT, weight=700, align="center", lh=1.5, step=1, anim="fade")]
    els += panel(p, "거의 모든 화면. 기본값을 미리 골라 두어 아무것도 정하지 않아도 바로 쓰게 하고, 나머지는 쓰면서 묻는다.",
                 "기능 자랑으로 시작하기. 색 · 배경부터 고르게 하기. 건너뛴 설명을 켤 때마다 또 띄우기.",
                 "이 화면의 첫 설명을 빼고, 가장 많이 하는 일 셋을 단추로 보여 줘. 사용법은 아래 작은 링크로 옮겨 줘.")
    els += D.band(p, "사람들은 화면을 배우러 온 것이 아니라 일하러 왔습니다", 3)
    return D.slide("first", els, D.light_bg(n),
        "[말할 내용] 왼쪽 휴대폰을 보며 ‘다음’을 몇 번 눌러야 신청을 시작하는지 세어 본다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple 「Onboarding」 원문] 되도록 써 보면서 알게 하고, 처음 안내가 필요하면 빠르고 · 즐겁고 · 건너뛸 수 있게 만든다. 꼭 필요하지 않은 설정은 뒤로 미루고 알맞은 기본값을 준다. 따로 만든 설명을 건너뛰었으면 다음에 켤 때 다시 띄우지 말고, 나중에 찾기 쉬운 곳에 둔다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 처음 켤 때 기능을 자랑하는 화면을 피한다. 색 고르기 같은 꾸밈은 처음에 묻지 않는다. 사람은 설명을 익히려고가 아니라 할 일을 빨리 끝내려고 앱을 연다.\n[우리 판단] 견본의 세 단추와 결론 띠의 문장.\n" + SRC)


@D.add
def need(n, N):
    p = "nd"; els = D.chrome(n, N, "처음 열 때 2 — 안내가 필요한가") + [D.H1(p, "안내를 만들기 전에 화면을 고칠 수 있는지 봅니다")]
    Q = [("화면을 고치면 안내가 필요 없나", "화면을 고친다", "그림 단추에 이름을 붙이고, 모르는 말을 바꾼다", NAVY), ("시작하려면 꼭 받아야 할 정보가 있나", "그것만 묻는다", "왜 묻는지 한 줄로 알리고 건너뛰기를 둔다", NAVY),
         ("다른 데서 못 본 낯선 방식인가", "그 자리에서 하나씩", "처음 쓰는 순간에 짚어 주고 직접 해 보게 한다", ORG), ("모두 아니다", "안내를 만들지 않는다", "아는 단추를 설명하면 읽는 버릇만 없어진다", "#7C8AA3")]
    for k, (q, a, e, c) in enumerate(Q):
        y = 240 + k * 159; dl = round(k * 0.1, 2)
        els += [S(p, 110, y, 760, 145, c, radius=16, anim="rise", dur=0.45, delay=dl), T(p, 206, y, 650, 145, q + ("?" if k < 3 else ""), fs=34, color=WHITE, weight=900, valign="middle", lh=1.2, anim="fade", delay=dl, rk=k + 1), T(p, 134, y + 46, 52, 52, str(k + 1), rd=0, fs=28, color=c, weight=900, align="center", valign="middle", fill=WHITE, radius=26, pad=0, lh=1.0, anim="fade", delay=dl),
                T(p, 874, y, 80, 145, "→", rd=0, fs=40, color=c, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl),
                D.card(p, 960, y, 850, 145, step=1, anim="rise", dur=0.45, delay=dl, **(dict(stroke=ORG, sw=3) if k == 2 else {})), T(p, 990, y + 18, 800, 54, a, fs=33, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1), T(p, 990, y + 80, 800, 46, e, fs=27, color=INK, weight=600, lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1)]
    els += last(D.band(p, "안내문이 길어지면 화면이 어렵다는 신호입니다", 2))
    return D.slide("need", els, D.light_bg(n),
        "[말할 내용] 문에 ‘미시오’가 크게 붙어 있으면 손잡이가 잘못된 것이라는 이야기로 푼다.\n[클릭] 1 답 넷, 2 결론 띠.\n[언제 쓰나] ‘사용법 안내를 넣자’는 말이 나왔을 때 먼저 묻는다. [피할 때] 이미 어려운 화면을 안내로 덮기.\n[Claude 에게 시킬 말] 이 화면을 처음 쓰는 사람이 막힐 곳을 차례로 적고, 화면을 고쳐서 풀 것과 안내가 필요한 것으로 나눠 줘.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「Mobile-App Onboarding」 원문] 처음 안내가 쓸모 있는 경우를 셋으로 든다: 시작에 사용자 정보가 필요할 때, 쓰는 이의 상황 · 취향에 크게 맞춰야 할 때, 기능이나 흐름이 낯설고 흔한 방식과 다를 때. 확실하지 않으면 안내 없이 먼저 써 보게 하고, 어려워하면 화면부터 고친다. 처음 안내로 나쁜 설계를 메우지 않는다.\n"
        "[우리 판단] 그 내용을 네 물음의 차례로 바꾼 것(앞의 두 경우를 ‘꼭 받아야 할 정보’ 하나로 묶음), 예, 결론 띠.\n" + SRC)


@D.add
def one(n, N):
    p = "on"; els = D.chrome(n, N, "쓰는 중 1 — 하나씩 짚어 주기") + [D.H1(p, "한꺼번에 여럿을 가리키면 기억하기 어렵습니다")]
    els += mock(p, "견본 — 같은 화면, 안내만 바꿈(가상)")
    for k in range(2):
        x = 136 + k * 420; o = dict(step=1) if k else {}
        els += [cap(p, x, 306, 390, "한 번에 하나" if k else "한 번에 여섯", bool(k), **o)] + app(p, x, 356, 390, 490, "교육 신청", **o)
        for j, t in enumerate(["교육 날짜", "소속", "연락처"]): els += row(p, x + 24, 440 + j * 82, 342, t, h=62, **o)
        els.append(btn(p, x + 24, 760, 342, "신청하기", f=GRY if not k else NAVY, h=62, **o))
    els += [S(p, 136, 414, 390, 432, "rgba(11,27,51,0.62)", radius=16, anim="fade", delay=0.3)]
    for j, (bx, by, t) in enumerate([(150, 432, "날짜 고르기"), (330, 494, "빈자리 보기"), (150, 556, "소속 찾기"), (330, 618, "예전 값"), (150, 680, "바로 걸기"), (330, 742, "마지막 확인")]):
        els.append(T(p, bx, by, 182, 48, t, rd=0, fs=24, color=NAVY, weight=800, align="center", valign="middle", fill="#FFE3CF", radius=8, pad=0, lh=1.0, anim="pop", dur=0.3, delay=round(0.4 + j * 0.06, 2)))
    els += [spot(p, 580, 440, 342, 62, step=1, delay=0.3)] + tip(p, 572, 526, 358, 222, "날짜를 고릅니다", "빈자리가 있는 기수만<br>보입니다.", "1 / 3", step=1, delay=0.45)
    els += panel(p, "낯선 기능 하나를 처음 쓰는 바로 그 순간. 쓸 일이 생긴 자리에서 그것만 가리킨다.",
                 "화면을 어둡게 덮고 여러 곳을 한꺼번에 가리키기. 누구나 아는 단추까지 설명하기. 안내 그림이 진짜 단추처럼 보이기.",
                 "안내는 한 번에 한 곳만 짚어 줘. 그 기능을 처음 쓰는 순간에 띄우고, 이미 써 본 사람에게는 띄우지 마.")
    els += D.band(p, "설명을 본 뒤가 아니라, 하는 중에 배웁니다", 3)
    return D.slide("one", els, D.light_bg(n),
        "[말할 내용] 왼쪽을 5초 보여 주고 넘긴 뒤 무엇무엇이 있었는지 물어본다. 두세 개를 넘기 어렵다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「코치마크」 원문] 코치마크(화면의 한 곳을 짚어 주는 안내 말풍선)는 한 화면에 여러 개를 함께 띄우지 않는다. 안내가 떠 있을 때 다른 알림 · 배너를 띄우지 않는다. 가리키는 것을 가리지 않는다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 한꺼번에 여럿을 알리면 외워서 써야 하므로 부담이 커진다. 맞는 때에 하나씩 보여 주면 배우기 쉽다. 안내가 화면의 실제 부품과 똑같이 생기면 사람이 안내를 누르려 한다.\n[사실 — Apple 「Offering help」 원문] 이미 써 본 사람에게는 그 기능의 도움말을 띄우지 않도록 조건을 정한다. 여러 개면 하루에 하나처럼 간격을 둔다.\n[우리 판단] 견본, 5초 보여 주기, 결론 띠.\n" + SRC)


@D.add
def coach(n, N):
    p = "co"; els = D.chrome(n, N, "쓰는 중 2 — 짚어 주는 말풍선의 치수") + [D.H1(p, "짚어 주기는 제목 한 줄, 설명 세 줄, 넷 이하입니다")]
    els += [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4), T(p, 136, 256, 800, 40, "견본 — 말풍선 하나를 크게(가상)", fs=24, color=MUT, weight=700, anim="fade"),
            S(p, 200, 330, 680, 84, WHITE, radius=10, stroke=LINE, sw=2, anim="fade"), T(p, 226, 330, 600, 84, "교육 날짜", rd=0, fs=30, color=INK, weight=700, valign="middle", lh=1.0, anim="fade"), spot(p, 200, 330, 680, 84, delay=0.2),
            S(p, 200, 446, 680, 380, WHITE, radius=18, stroke=NAVY, sw=3, anim="rise", dur=0.45, delay=0.3), T(p, 236, 470, 610, 56, "1. 교육 날짜를 고릅니다", fs=36, color=NAVY, weight=900, lh=1.25, anim="fade", delay=0.35),
            T(p, 236, 540, 610, 150, "달력에서 날짜를 누르세요.<br>빈자리가 있는 기수만 보입니다.<br>나중에 바꿀 수 있습니다.", fs=29, color=INK, weight=600, lh=1.55, anim="fade", delay=0.35),
            T(p, 236, 736, 90, 60, "1 / 3", fs=28, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade", delay=0.4), T(p, 420, 736, 150, 60, "그만 보기", rd=0, fs=27, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", delay=0.4),
            S(p, 690, 736, 156, 60, WHITE, radius=10, stroke=NAVY, sw=3, anim="fade", delay=0.4), T(p, 690, 736, 156, 60, "다음", rd=0, fs=27, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, anim="fade", delay=0.4)]
    for k, (x, y) in enumerate([(176, 474), (176, 590), (176, 742), (630, 742)]): els.append(num(p, x, y, k + 1, step=1, delay=round(k * 0.1, 2)))
    W = [("제목 한 줄", "몇 번째인지 번호와 할 일"), ("설명 세 줄 안", "넘치면 둘로 나누거나 줄인다"), ("몇 가운데 몇", "끝이 보여야 끝까지 간다"), ("늘 같은 자리의 단추", "그만 보기 · 이전 · 다음 → 마지막은 마치기")]
    for k, (a, b) in enumerate(W):
        y = 240 + k * 112
        els += [D.card(p, 1000, y, 810, 100, step=1, anim="rise", dur=0.45, delay=round(k * 0.1, 2)), num(p, 1022, y + 26, k + 1, step=1, delay=round(k * 0.1, 2)), T(p, 1090, y + 10, 700, 44, a, fs=30, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=round(k * 0.1, 2)), T(p, 1090, y + 54, 700, 38, b, fs=25, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=round(k * 0.1, 2))]
    for k, (v, u, t, c) in enumerate([("4", "개", "한 쪽에 이 안쪽이 가장 좋다", ORG), ("15", "단계", "아무리 많아도 여기까지", NAVY)]):
        x = 1000 + k * 410
        els += [D.card(p, x, 694, 400, 176, step=2, anim="rise", dur=0.45, delay=k * 0.1, stroke=c, sw=3), T(p, x + 24, 704, 350, 92, f"{v}<span style=\"font-size:38px\">{u}</span>", fs=74, color=c, weight=900, lh=1.2, step=2, anim="fade", delay=k * 0.1), T(p, x + 24, 808, 360, 44, t, fs=26, color=INK, weight=700, lh=1.2, step=2, anim="fade", delay=k * 0.1)]
    els += D.band(p, "그만 보기가 없는 안내는 도움이 아니라 막는 것입니다", 3)
    return D.slide("coach", els, D.light_bg(n),
        "[말할 내용] 말풍선 하나를 넷으로 나눠 짚는다. 이전 단추는 첫 단계라서 없다.\n[클릭] 1 네 부분, 2 개수 기준, 3 결론 띠.\n[언제 쓰나] 여러 단계를 거치는 낯선 일을 처음 할 때, 새 기능을 알릴 때. [피할 때] 간단한 화면, 단추 이름만 알려 주면 되는 것.\n"
        "[Claude 에게 시킬 말] 신청 화면에 짚어 주는 안내를 세 단계로 넣어 줘. 제목 한 줄, 설명 세 줄 안, ‘몇 가운데 몇’을 적고 왼쪽부터 그만 보기 · 이전 · 다음. 마지막은 마치기로.\n"
        "[사실 — KRDS 「코치마크」 원문] 제목은 되도록 한 줄, 지시 사항은 3줄 이내. 한 페이지에 4개 이하가 가장 이상적이고 최대 15단계를 넘지 않는다. 전체 단계와 지금 단계를 분수로 보여 준다. 단추는 왼쪽부터 ‘그만보기 · 이전 · 다음’, 첫 단계에는 ‘이전’이 없고 마지막은 ‘마치기’, 한 단계뿐이면 ‘확인’. 다음 단추는 본문의 주 단추보다 약하게 보인다. 말풍선 너비는 모두 같게.\n[우리 판단] 견본의 문구와 결론 띠. ‘끝이 보여야 끝까지 간다’는 까닭 풀이도 우리 말이다.\n" + SRC)


@D.add
def doit(n, N):
    p = "do"; els = D.chrome(n, N, "쓰는 중 3 — 따라 하기") + [D.H1(p, "[다음]을 누르게 하지 말고 직접 해 보게 합니다")]
    els += mock(p, "견본 — 날짜를 실제로 고르면 저절로 넘어간다(가상)")
    X = [136, 416, 696]
    for k, t in enumerate(["1  짚어 준다", "2  해 본다", "3  넘어간다"]):
        x = X[k]; o = dict(step=k) if k else {}
        els += [T(p, x, 310, 254, 44, t, fs=29, color=NAVY, weight=900, align="center", lh=1.2, anim="fade", **o)] + app(p, x, 364, 254, 300, "교육 신청", **o)
        for r in range(3):
            for c in range(4):
                hit = r == 1 and c == 2; on = hit and k >= 1
                els.append(T(p, x + 18 + c * 56, 440 + r * 56, 48, 48, str(r * 4 + c + 5), rd=0, fs=24, color=WHITE if on else INK, weight=800, align="center", valign="middle", fill=ORG if on else PALE, radius=8, pad=0, lh=1.0, anim="fade", **o))
        if k == 0: els.append(spot(p, x + 18, 440, 216, 160, delay=0.3))
        if k == 1: els += hand(p, x + 18 + 2 * 56 + 52, 440 + 56 + 66, step=1, delay=0.3)
        if k == 2: els.append(T(p, x + 18, 608, 218, 44, "소속을 적습니다", rd=0, fs=24, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=8, pad=0, lh=1.0, step=2, anim="rise", dur=0.4, delay=0.3))
        els.append(T(p, x, 684, 254, 160, ["“11일을<br>눌러 보세요”<br>[다음] 단추는 없다", "누른 것을<br>화면이 알아본다", "맞게 했으면<br>저절로 다음 단계로"][k], fs=26, color=ORG if k == 2 else INK, weight=700, align="center", lh=1.45, anim="fade", **o))
    els += panel(p, "여러 단계의 낯선 일. 실제 자료가 바뀌지 않는 연습용 화면이면 더 좋다.",
                 "읽기만 하고 [다음]만 누르는 안내. 틀려도 넘어가기. 잠깐 닫았더니 처음부터 다시 시작하기.",
                 "연습용 신청 화면을 만들어 줘. 안내대로 실제로 눌러야 다음으로 넘어가고, 그만두었다 오면 멈춘 데서 이어지게 해 줘.")
    els += D.band(p, "본 것은 잊어도 해 본 것은 남습니다", 3)
    return D.slide("doit", els, D.light_bg(n),
        "[말할 내용] 심폐소생술을 영상으로만 배운 사람과 눌러 본 사람을 떠올리게 한다. 화면도 같다.\n[클릭] 1 해 본다 + 언제 · 피할 때, 2 넘어간다 + 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「코치마크」 원문] 지시한 행동을 해야 다음으로 갈 수 있는 경우, 사용자가 스스로 했다고 누르게 하지 말고 화면이 확인해 저절로 넘긴다. 이때 ‘그만보기’가 있으면 ‘다음’ 단추는 없어도 된다.\n[사실 — KRDS 「따라하기 패널」 원문] 여러 단계를 거치거나 복잡한 입력이 필요할 때 쓴다. 옆 판을 닫아도 따라 하기는 끝나지 않고, 다시 열면 마지막에 본 자리부터 보여 준다. 그만두는 단추를 눌러야 끝난다.\n"
        "[사실 — Apple 「Onboarding」 원문] 설명을 보기만 할 때보다 실제로 해 볼 때 더 잘 이해하고 기억하는 경향이 있으므로, 안전하게 해 볼 수 있는 안내를 권한다.\n[우리 판단] 견본, 심폐소생술 비유, 결론 띠(위 Apple 원문을 짧게 바꾼 말이라 ‘반드시’라는 뜻은 아니다).\n" + SRC)


@D.add
def ask(n, N):
    p = "ak"; els = D.chrome(n, N, "쓰는 중 4 — 물음표 도움말") + [D.H1(p, "꼭 알아야 할 것은 물음표 안에 숨기지 않습니다")]
    els += mock(p, "견본 — 준비물 안내, 어디에 둘까(가상)")
    els += [cap(p, 136, 306, 808, "눌러야만 보인다 — 못 본 사람은 빈손으로 온다", False)] + row(p, 150, 356, 780, "드론 실습 교육 · 1월 20일(수)", h=66)
    els += [T(p, 860, 366, 46, 46, "?", rd=0, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=MUT, radius=23, pad=0, lh=1.0, anim="fade"), S(p, 470, 436, 460, 110, NAVY, radius=12, anim="pop", dur=0.4, delay=0.3), T(p, 494, 436, 420, 110, "신분증과 운동화를<br>꼭 가져오세요", rd=0, fs=26, color=WHITE, weight=800, valign="middle", lh=1.4, anim="fade", delay=0.35)]
    els += [cap(p, 136, 572, 808, "꼭 필요한 것은 밖에, 더 알고 싶은 것만 안에", True, step=1)] + row(p, 150, 622, 780, "드론 실습 교육 · 1월 20일(수)", h=66, step=1)
    els += [T(p, 150, 696, 780, 58, "<b>가져올 것: 신분증 · 운동화</b>", rd=0, fs=28, color=ORG, weight=900, valign="middle", fill=SOFT, radius=10, pad=18, lh=1.0, step=1, anim="fade"),
            T(p, 150, 772, 500, 70, "왜 운동화인가요?", rd=0, fs=26, color=INK, weight=700, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 372, 784, 46, 46, "?", rd=0, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=23, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "낯선 말의 풀이, 왜 묻는지, 왜 지금 못 누르는지. 알면 더 쉽지만 몰라도 끝낼 수 있는 것.",
                 "비밀번호 조건 · 준비물 · 마감처럼 모르면 틀리는 것을 넣기. 도움말 안에서 또 도움말 열기.",
                 "물음표 도움말을 모두 뽑아 줘. 모르면 일을 끝낼 수 없는 내용은 본문으로 꺼내고, 나머지는 한두 문장으로 줄여 줘.")
    els += D.band(p, "물음표는 아무도 누르지 않는다고 여기고 씁니다", 3)
    return D.slide("ask", els, D.light_bg(n),
        "[말할 내용] 안내문의 ‘붙임 참조’도 같다. 꼭 알아야 할 것을 붙임에만 두면 못 본 사람이 생긴다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「맥락적 도움말」 원문] 물음표 · i 단추를 눌렀을 때만 나오는 도움말이다. 못 보고 지나갈 수 있으므로 꼭 확인해야 하는 정보를 그 안에만 두지 않는다. 정보(i)는 덧붙이는 정보 — 예: 지금 쓸 수 없는 까닭. 도움(?)은 쓰는 법 · 전문 용어 풀이. 도움말 안에서 또 다른 도움말이나 작은 창을 열지 않는다. 한 흐름에서 옆 도움 판과 함께 쓰지 않는다. 본문과 단추를 가리지 않는다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「Tooltip Guidelines」 원문] 일을 끝내는 데 꼭 필요한 정보는 말풍선에 넣지 않는다. 뻔한 말 · 이미 적힌 이름을 되풀이하지 않는다. 마우스를 올려야 나오는 말풍선은 터치 화면에서는 보통 쓸 수 없다.\n[우리 판단] 견본과 결론 띠(실제로 아무도 안 누른다는 조사 결과가 아니라, 그렇게 여기고 쓰자는 뜻). 2027. 1. 20. 은 수요일, 날짜 · 준비물은 가상.\n" + SRC)


@D.add
def bowls(n, N):
    p = "bw"; els = D.chrome(n, N, "도움 그릇 고르기") + [D.H1(p, "도움의 양에 맞춰 그릇을 고릅니다")]
    rows = [("늘 보이는 글", "모두가 꼭 알아야 한다", "칸 아래 한 줄 · 제목 밑 설명", "준비물 · 마감", ORG), ("물음표 도움말", "일부만 궁금해한다", "누르면 짧은 글 상자", "낯선 말 풀이", NAVY),
            ("짚어 주기", "처음 한 번만 필요하다", "한 곳씩 말풍선", "새 기능", NAVY), ("옆 도움 판", "보면서 해야 한다", "본문 옆에 펴 둔 설명", "긴 신청서", NAVY), ("따라 하기", "여러 단계를 처음 한다", "과제 목록 + 짚어 주기", "첫 등록", NAVY)]
    els += [T(p, 140, 238, 340, 40, "그릇", fs=26, color=MUT, weight=800, lh=1.2, anim="fade"), T(p, 520, 238, 440, 40, "이럴 때", fs=26, color=MUT, weight=800, lh=1.2, anim="fade"), T(p, 990, 238, 470, 40, "생김새", fs=26, color=MUT, weight=800, lh=1.2, step=1, anim="fade"), T(p, 1500, 238, 300, 40, "예", fs=26, color=MUT, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (a, b, c_, e, c) in enumerate(rows):
        y = 284 + k * 119; dl = round(k * 0.07, 2)
        els += [D.card(p, 110, y, 1700, 108, anim="rise", dur=0.45, delay=dl, **(dict(stroke=ORG, sw=3) if k == 0 else {})), S(p, 110, y, 346, 108, c, radius=18, anim="fade", delay=dl), T(p, 140, y, 310, 108, a + "\u200b", fs=32, color=WHITE, weight=900, valign="middle", lh=1.1, anim="fade", delay=dl, rk=k + 1),
                T(p, 520, y, 440, 108, b, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, anim="fade", delay=dl, rk=k + 1), T(p, 990, y, 490, 108, c_, fs=28, color=INK, weight=600, valign="middle", lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1), T(p, 1500, y, 300, 108, e, fs=28, color=MUT, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1)]
    els += last(D.band(p, "위에서부터 고릅니다 — 한 줄로 되면 거기서 멈춥니다", 2))
    return D.slide("bowls", els, D.light_bg(n),
        "[말할 내용] 아래로 갈수록 만드는 품도, 읽는 품도 커진다. 그래서 위에서부터 본다.\n[클릭] 1 생김새와 예, 2 결론 띠.\n[언제 쓰나] 새 화면에 설명을 붙일 때 가장 먼저 펴 보는 표. [피할 때] 한 화면에 여러 그릇을 섞어 쓰기.\n[Claude 에게 시킬 말] 이 화면에 필요한 설명을 모두 적고, ‘늘 보이는 글 · 물음표 · 짚어 주기 · 옆 판 · 따라 하기’ 가운데 가장 가벼운 것으로 하나씩 골라 줘.\n"
        "[사실 — KRDS 원문] 「도움」: 늘 보이는 도움말은 모두가 꼭 확인할 정보에, 눌러서 보는 도움말은 새 사용자 · 복잡한 화면 · 새 기능에 알맞다. 「맥락적 도움말」 · 「코치마크」 · 「도움 패널」(본문 옆에 펴는 판, 개념 · 용어 · 이용 방법) · 「따라하기 패널」(실제 절차에 따라 단계별로, 코치마크를 실행). 간단한 안내에는 따라하기 패널을 쓰지 않는다.\n"
        "[사실 — Apple 「Offering help」 원문] 한두 단계짜리 일은 그 자리의 짧은 설명으로, 여러 단계의 복잡한 일은 따라 하기로. 세 동작을 넘는 기능은 짧은 도움말로 알리기에 너무 복잡하다고 본다.\n[우리 판단] 다섯 가지를 가벼운 것부터 세운 차례, 우리말 이름, 예.\n" + SRC)


@D.add
def less(n, N):
    p = "ls"; els = D.chrome(n, N, "차차 보여 주기") + [D.H1(p, "처음에는 자주 쓰는 것만, 나머지는 한 번 더 눌러서")]
    els += mock(p, "견본 — 교육 자료 인쇄 화면(가상)")
    A = ["몇 부", "쪽 범위", "양면", "모아찍기", "여백", "배율", "용지", "거꾸로", "표지"]
    els += [cap(p, 136, 306, 390, "아홉 가지를 한꺼번에", False)] + app(p, 136, 356, 390, 490, "인쇄")
    for j, t in enumerate(A): els += row(p, 156 + (j % 2) * 178, 430 + (j // 2) * 80, 172, t, h=62)
    els += [cap(p, 556, 306, 390, "셋 + 더 보기", True, step=1)] + app(p, 556, 356, 390, 490, "인쇄\u200b", step=1)
    for j, t in enumerate(["몇 부 · 1", "쪽 범위 · 전체", "양면 · 켬"]): els += row(p, 580, 430 + j * 78, 342, t, h=62, step=1, delay=round(j * 0.06, 2))
    els += [T(p, 580, 668, 342, 62, "여백 · 배율 · 용지 더 보기 ▾", rd=0, fs=24, color="#1F4E9C", weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade"), btn(p, 580, 758, 342, "인쇄하기", f=ORG, h=66, step=1)]
    els += panel(p, "고를 것이 많은 화면. 처음 쓰는 사람은 덜 헤매고, 익숙한 사람은 덜 훑는다.",
                 "자주 쓰는 것을 안에 넣기. 단추 이름을 ‘고급’이라고만 쓰기. 두 번 넘게 열어야 나오게 하기.",
                 "이 화면의 고를 것을 자주 쓰는 차례로 세워 줘. 앞의 셋만 보이고, 나머지는 무엇이 들었는지 적은 [더 보기]에 넣어 줘.")
    els += D.band(p, "처음 보이는 것이 곧 중요하다는 뜻이 됩니다", 3)
    return D.slide("less", els, D.light_bg(n),
        "[말할 내용] 안내를 붙이지 않고도 처음 쓰는 사람을 돕는 방법이다. 설명할 것이 줄어든다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「Progressive Disclosure」 원문] 처음에는 가장 중요한 몇 가지만 보이고, 특별한 것은 찾을 때 보여 준다. 배우기 쉬움 · 빠르기 · 실수 줄이기가 함께 나아진다고 본다. 나누는 선을 바르게 정하고(자주 쓰는 것은 모두 앞에), 어떻게 여는지 분명해야 한다. 단추에는 열면 무엇이 나올지 적는다. 두 단계를 넘기면 대개 쓰기 어려워진다. 인쇄 창은 이 글이 드는 대표 보기다 — 견본은 새로 그렸다.\n"
        "[우리 판단] ‘셋만 먼저’라는 수, 견본의 항목.\n[함께 볼 것] 입력 칸 줄이기는 027.\n" + SRC)


@D.add
def helpdoc(n, N):
    p = "hd"; els = D.chrome(n, N, "막혔을 때 — 도움말 글") + [D.H1(p, "도움말은 읽는 글이 아니라 찾는 글입니다")]
    els += mock(p, "견본 — 수료증이 안 보여요(가상)")
    els += [cap(p, 136, 306, 390, "줄글", False), T(p, 136, 356, 390, 490, "수료증은 교육을 마친 뒤 담당자가 수료 처리를 하고 나면 누리집에 로그인하여 내 정보 메뉴의 교육 이력에서 내려받을 수 있으며 보이지 않는 경우에는 수료 처리가 되지 않았거나 다른 이름으로 신청했을 수 있으므로 담당자에게 문의하시기 바랍니다.", fs=25, color=INK, weight=500, lh=1.55, fill=PALE, radius=14, pad=22, anim="fade"),
            cap(p, 556, 306, 390, "찾고 따라 하는 글", True, step=1), S(p, 556, 356, 390, 490, WHITE, radius=14, stroke=GRN, sw=3, step=1, anim="fade"), T(p, 580, 374, 342, 46, "수료증이 안 보일 때", fs=29, color=NAVY, weight=900, lh=1.2, step=1, anim="fade")]
    for j, t in enumerate(["누리집에 로그인", "내 정보 → 교육 이력", "수료 상태 확인"]): els += [num(p, 580, 440 + j * 72, j + 1, c=NAVY, step=1, delay=round(j * 0.06, 2)), T(p, 642, 440 + j * 72, 290, 48, t, fs=26, color=INK, weight=700, valign="middle", lh=1.1, step=1, anim="fade", delay=round(j * 0.06, 2))]
    els += [T(p, 580, 672, 342, 150, "<b>‘처리 중’이면</b> 기다립니다.<br><b>목록에 없으면</b><br>담당자에게 전화합니다.", fs=26, color=INK, weight=600, valign="middle", lh=1.5, fill=SOFT, radius=10, pad=16, step=1, anim="fade")]
    els += panel(p, "자주 묻는 질문 · 사용법 · 업무 안내. 제목은 사람이 실제로 묻는 말 그대로 쓴다.",
                 "뻔한 내용만 적기. 영상만 올리고 글은 빼기. 찾기 칸도 묶음도 없이 길게 늘어놓기.",
                 "이 안내문을 도움말로 바꿔 줘. 제목은 묻는 말, 본문은 번호 붙인 할 일, 끝에는 그래도 안 될 때 할 일을 적어 줘.")
    els += D.band(p, "급한 사람은 첫 줄과 번호만 봅니다", 3)
    return D.slide("helpdoc", els, D.light_bg(n),
        "[말할 내용] 도움말을 여는 사람은 이미 막힌 사람이다. 심심해서 읽는 사람은 없다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「Help and Documentation」 원문] 도움말은 찾기 쉽고, 할 일에 맞고, 구체적인 단계를 적고, 너무 길지 않아야 한다. 겉핥기만 적지 말고 자세히 쓴다. 토막 내고 제목 · 번호 · 점 목록으로 훑기 쉽게 한다. 그림 · 영상은 곁들이고 글도 함께 둔다. 찾기를 갖추고, 묶음으로 나누고, 많이 보는 것을 위에 올린다.\n"
        "[사실 — KRDS 「도움 패널」 원문] 아래쪽에 관련 페이지 링크와 자주 묻는 질문 · 상담 번호 같은 물어볼 곳을 둔다. 「도움」: 같은 페이지 제목 · 버튼 이름은 어디서나 같게 쓴다.\n[우리 판단] 견본의 내용과 결론 띠.\n[함께 볼 것] 문구 고치기는 033.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "교육 첫 10분과 새 화면 안내에 바로 씁니다")]
    cols = [("교육 첫 시간", [("사용법은 쓸 때 가르친다", "장비 이름을 다 외우고 시작하지 않는다"), ("한 번에 한 동작", "보여 주고, 해 보고, 다음으로 간다"), ("꼭 지킬 것은 늘 보이게", "안전 수칙은 벽 · 화면에 붙여 둔다")], ORG),
            ("안내문 · 공지", [("준비물은 본문에", "‘붙임 참조’ 안에만 두지 않는다"), ("묻는 말로 제목 달기", "‘주차는 어디에 하나요?’"), ("끝에 물을 곳", "전화 받는 때도 함께 적는다")], NAVY),
            ("TAESTEP 앱", [("이미 되는 것", "발표 메뉴 꺼내는 법을 처음 한 번, 한 문장으로 알린다"), ("이미 되는 것\u200b", "컴퓨터와 휴대폰에 맞게 안내 말이 다르다"), ("다시 보는 자리", "메뉴의 [도움말] 단추나 F1 로 그 안내를 언제든 다시 본다")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), T(p, x, 240, 553, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, fill=col, radius=18, pad=24, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=ORG if t == "다시 보는 자리" else NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "처음 온 교육생이 막힌 곳이 다음에 고칠 곳입니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 화면 이야기로 끝내지 않고 교육 첫 시간으로 옮긴다. 원리는 같다 — 몰아서 말하지 않고, 쓸 때 하나씩.\n[클릭] 1 교육 첫 시간, 2 안내문, 3 TAESTEP, 4 결론 띠.\n[예외] 안전 수칙은 ‘쓸 때 가르친다’에 넣지 않는다. 시작하기 전에 모두에게 알리고 늘 보이게 둔다.\n"
        "[확인한 것 — 저장소 코드, 2026-12-28] taestep/ts/play.js: 발표 화면을 처음 열 때 한 번만(그 기기 브라우저에 기억) 메뉴 꺼내는 법을 3초 보여 준다. 컴퓨터는 ‘마우스를 화면 맨 아래로’, 터치 기기는 ‘아래 손잡이를 누르거나 밀어 올리면’으로 말이 다르다. 편집 화면에는 F1 로 여는 단축키 표가 있다(taestep/ts/studio.js).\n"
        "이 교안을 만들 때는 그 안내를 다시 볼 자리가 없었다. 2026-12-28 사용자 요청으로 발표 화면 메뉴에 [도움말] 단추(F1 · ?)를 넣었다.\n[우리 판단] 세 칸의 내용은 화면의 원리를 교육 · 안내문에 옮긴 우리 생각이며, 교육에서 효과를 견준 것은 아니다.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "처음 온 사람을 돌려세우는 여섯은 뺍니다")]
    xs = [("시작 전에 설명 다섯 장", "일하러 온 사람을 세워 둔다", "첫 할 일부터 보이기"), ("건너뛰기 없는 안내", "아는 사람까지 붙잡는다", "그만 보기를 늘 두기"), ("켤 때마다 또 뜨기", "진짜 새 소식도 안 읽게 된다", "한 번만, 다시 볼 곳은 따로"),
          ("다 아는 단추 설명", "‘돋보기는 찾기입니다’", "낯선 것만 짚기"), ("휴대폰에서 ‘클릭하세요’", "기기에 없는 동작이다", "‘누르세요’로 바꾸기"), ("안내로 나쁜 화면 덮기", "설명을 읽어도 여전히 어렵다", "화면부터 고치기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why_, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "도움은 고를 수 있을 때 도움입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 여섯 가운데 우리가 최근에 겪은 것을 하나씩 꼽게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — Apple 원문] 건너뛴 설명을 다음에 켤 때 다시 띄우지 않는다. 흔한 부품이 어떻게 움직이는지까지 설명하지 않는다. 기기에 맞는 말을 쓴다 — 아이폰에서 클릭하라고 쓰지 않는다.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 떠서 막는 도움말은 건너뛸 수 있어야 하고, 나중에 다른 곳에서 다시 볼 수 있어야 한다. 아는 기능을 자꾸 알리면 새 기능 안내까지 무시하게 된다. 처음 안내로 나쁜 설계를 메우지 않는다.\n[우리는 쓰지 않음] 축하 종이 가루 · 점수 · 배지로 처음 안내를 꾸미는 방식 — 업무 화면에는 맞지 않는다고 본다(우리 판단).\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "‘사용법 넣어 줘’보다 언제 띄울지 말해 줍니다")]
    cs = [("막힐 곳 찾기", "이 화면을 처음 쓰는 사람이 막힐 곳을 차례로 적어 줘. 화면을 고쳐서 풀 것과 안내가 필요한 것으로 나눠 줘."),
          ("짚어 주기", "낯선 곳만 한 번에 하나씩, 넷 이하로 짚어 줘. 제목 한 줄 · 설명 세 줄 안 · 그만 보기 단추. 본 사람에게는 다시 띄우지 말고 [사용법]에서 다시 볼 수 있게."),
          ("도움말", "사람들이 묻는 말로 제목을 달고, 할 일은 번호로 적어 줘. 마지막에 그래도 안 될 때 물을 곳을 넣어 줘."),
          ("점검", "꼭 알아야 하는 내용이 물음표나 말풍선 안에만 있는 곳을 찾아 줘. 휴대폰에서 못 여는 안내도 따로 적어 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "마지막 시험은 처음 보는 사람 한 명에게 부탁합니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 옆자리 동료에게 아무 말 없이 화면만 건네고 지켜본다. 손이 멈춘 곳을 적는다. 설명하고 싶어도 참는다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 알림의 세기 024, 빈 화면 025, 입력 칸 027, 단추 030, 문구 033.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준과 숫자는 원문에서, 견본은 우리가 그렸습니다")]
    rows = [("공공 기준", "KRDS 한국 디자인 시스템 — 도움 · 도움 패널 · 따라하기 패널<br>맥락적 도움말 · 코치마크", NAVY),
            ("안내서 · 연구", "Apple 안내서 — Onboarding · Offering help<br>닐슨 노먼 그룹 — 70명 시험 · 처음 안내 · 짚어 주기 · 말풍선 · 도움말 · 차차 보여 주기", NAVY),
            ("조심할 점", "70명 시험은 간단한 아이폰 앱 4개로 한 것 — 뜻있는 차이는 ‘쉬움 점수’ 하나<br>코치마크 4개 · 15단계는 KRDS 의 권고이지 실험 결과가 아님", "#7C8AA3"),
            ("우리 판단", "세 때로 나눈 틀 · 네 물음 · 도움 그릇의 차례 · 견본 전부 · 옮기는 법 · 지시문<br>견본 속 날짜와 교육은 가상", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 우리 교육생에게 시험한 결과는 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/global/global_02.html(도움) / component/component_08_01.html(도움 패널) · 08_02(따라하기 패널) · 08_03(맥락적 도움말) · 08_04(코치마크) / developer.apple.com/design/human-interface-guidelines/onboarding · offering-help / nngroup.com/articles/mobile-tutorials · mobile-app-onboarding · mobile-instructional-overlay · tooltip-guidelines · help-and-documentation · progressive-disclosure.\n"
        "[읽는 법] 닐슨 노먼 그룹의 글은 연구 회사의 의견 · 자체 시험이라 ‘제3자’로 나눴다. 누리집에 ‘그 자리 도움말이 설명 카드보다 낫다’를 맞대어 잰 시험은 찾지 못했다 — 권고로만 옮겼다.\n[다음에 볼 것] 강의 화면의 퀴즈 · 손들기(U10), 찾기와 거르기(U11).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
