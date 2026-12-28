#!/usr/bin/env python3
# 레퍼런스 046 · 점검표 만들기 — 2026-12-28 (UI · UX 레퍼런스 교안 19회차 · 갈래 U2 입력과 양식 4편: 현장에서 쓰는 점검표)
# 원문 읽음(2026-12-28): 항공안전법 시행규칙 제310조(시행 2026-11-20), 닐슨 노먼 그룹 「Checkboxes: Design Guidelines」(2024-06-28), 우리 자료 2027 드론 운영계획 교안 22 · 23쪽.
# 초록만: Haynes 외(2009), Arriaga 외(2013), Urbach 외(2014), Burian 외(2018), Sendlhofer 외(2018), Brown 외(2021), Degani · Wiener(1993).
# 검색 요약: Degani · Wiener 점검표 설계 지침, 가완디 『체크! 체크리스트』의 보먼 조언, 영국 항공 당국 CAP 676(2026년 11월 철회 표시).
# 겹침 대조: 화면 품질 점검표 019(화면을 살피는 항목), 신청서 칸 027, 체크 상자와 스위치 가르기 030, 설문 043.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("046", "레퍼런스 046 · 점검표 만들기 — 빠뜨리지 않게, 표시만 하고 넘어가지 않게",
         "효과와 한계 · 표시와 실제 · 멈추는 때 · 쓰는 방식 둘 · 항목 빼기 · 상태를 적는 답 · 차례 · 말 · 두 사람 · 이상과 끊김 · 종이와 휴대폰 · 드론 비행 전 점검표 초안", "레퍼런스 046 · 점검표 만들기",
         name="화면 만들기 — 현장 점검표 만들기 (046)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; DK = "#13264A"; AMB = "#FFB37A"; BLU = "#8FA3C2"
SRC = "[출처] 원문: 항공안전법 시행규칙 제310조(시행 2026-11-20) · 닐슨 노먼 그룹 체크 상자 안내(2024). 초록만: Haynes(2009) · Arriaga(2013) · Urbach(2014) · Burian(2018) · Sendlhofer(2018) · Brown(2021) · Degani와 Wiener(1993). 검색 요약: Degani와 Wiener 설계 지침 · 가완디 책의 보먼 조언."
SCOPE = "[확인 범위] 연구는 외국 병원과 항공사의 것이다. 드론 점검표의 효과를 잰 연구가 아니다. 견본의 항목 · 숫자는 가상이다."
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


@D.add
def cover(n, N):
    p = "cv"; els = [T(p, 110, 150, 950, 44, "레퍼런스 · 화면 만들기 · 046 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 950, 270, "현장 점검표<br>만들기", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 900, 130, "빠뜨리지 않게 하고,<br>표시만 하고 넘어가지 않게 합니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade"),
        S(p, 1160, 170, 600, 740, WHITE, radius=6, rd=0, anim="rise", dur=0.6), S(p, 1160, 170, 600, 120, ORG, shape="rect", radius=0, rd=0, anim="fade"),
        T(p, 1180, 176, 560, 108, "이륙 직전", fs=52, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade")]
    for k, (a, b, on) in enumerate([("배터리", "92 %", 1), ("프로펠러", "4개 고정", 1), ("바람", "4 m/s", 1), ("사람", "선 밖", 0)]):
        y = 330 + k * 124; els += ck(p, 1200, y + 20, bool(on)) + [tx(p, 1264, y, 220, 80, a, fs=38, c=NAVY, wt=900), tx(p, 1490, y, 240, 80, b if on else "", fs=36, c=INK, align="right"), S(p, 1200, y + 100, 520, 2, GRY2, shape="rect", radius=0, rd=0, anim="fade")]
    els.append(T(p, 1180, 838, 560, 50, "견본(가상)", fs=26, color=MUT, weight=700, align="center", valign="middle", lh=1.0, rd=0, anim="fade"))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 점검표는 양식이 아니라 도구다. 잘못 만들면 아무도 안 보고 표시만 한다.\n[함께 볼 것] 만든 화면을 살피는 점검표는 019, 신청서 칸은 027, 붙이는 안내지는 045.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "짧게 만들고, 멈춰서 보고, 본 대로 적게 합니다")]
    G = [("만들기", NAVY, ["멈추는 때부터 정하기", "빠지면 큰일 나는 것만", "중요한 것을 먼저"]), ("적기", ORG, ["‘이상 없음’ 대신 상태", "한 칸에 하나, 된 모습으로", "이상일 때 할 일까지"]), ("쓰기", GRN, ["한 사람이 읽고 한 사람이 답하기", "끊기면 앞에서 다시", "곁에서 보고 고치기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=32, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "다 채운 점검표가 아니라, 실제로 본 점검표를 만듭니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘이상 없음’ 칸을 없애는 것이다.\n[클릭] 1 만들기, 2 적기, 3 쓰기, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것.\n" + SRC)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "효과와 한계") + [D.H1(p, "점검표는 효과가 있지만, 나눠 주기만 해서는 모자랍니다")]
    X = [("모의 수술실 위기 훈련", "놓친 단계", [("기억만으로", 23, "23 %", GRY), ("점검표 있음", 6, "6 %", GRN)], "17팀 · 106번 (2013)", 23), ("병원 여덟 곳", "입원 중 합병증", [("쓰기 전", 11, "11.0 %", GRY), ("쓴 뒤", 7, "7.0 %", GRN)], "환자 7,688명 (2009)", 11), ("온타리오주 병원 101곳", "수술 합병증", [("의무화 전", 3.86, "3.86 %", GRY), ("의무화 뒤", 3.82, "3.82 %", RED)], "뚜렷한 차이 없음 (2014)", 3.86)]
    for k, (t, m, bars, note, mx) in enumerate(X):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 620, anim="rise", dur=0.45, **o), T(p, x + 28, 264, 497, 60, t, fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 9 + 1, **o), T(p, x + 28, 326, 497, 44, m, fs=28, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=k * 9 + 2, **o)]
        for j, (a, v, vt, c) in enumerate(bars):
            y = 400 + j * 166
            els += [T(p, x + 28, y, 250, 44, a, fs=28, color=INK, weight=700, valign="middle", lh=1.0, anim="fade", rk=k * 9 + 3 + j * 2, **o), T(p, x + 285, y - 10, 240, 60, vt, fs=46, color=c if c != GRY else MUT, weight=900, align="right", valign="middle", lh=1.0, anim="fade", rk=k * 9 + 4 + j * 2, **o), S(p, x + 28, y + 62, round(497 * v / mx), 40, c, shape="rect", radius=0, rd=0, anim="wipe", dur=0.6, delay=0.2 + j * 0.2, **o)]
        els.append(T(p, x + 28, 766, 497, 70, note, fs=29, color=NAVY if k < 2 else RED, weight=800, align="center", valign="middle", fill=PALE if k < 2 else PINK, radius=12, pad=0, lh=1.2, anim="fade", rk=k * 9 + 8, **o))
    els += last(D.band(p, "종이를 돌리는 것보다, 제대로 쓰게 만드는 일이 어렵습니다", 4))
    return D.slide("why", els, D.light_bg(n), "[말할 내용] 좋은 결과만 들고 오면 ‘우리도 만들자’로 끝난다. 의무로 돌렸더니 차이가 안 난 곳도 함께 보여 준다.\n[클릭] 1 모의 훈련, 2 여덟 병원, 3 온타리오, 4 결론 띠.\n"
        "[사실] Arriaga 외(2013) 수술팀 17개가 모의 위기 106번 — 놓친 단계 6% 대 23%. Haynes 외(2009) 여덟 도시 여덟 병원, 도입 전 3,733명 · 뒤 3,955명(합 7,688명) — 입원 중 합병증 11.0% → 7.0%, 사망 1.5% → 0.8%. Urbach 외(2014) 온타리오 병원 101곳 — 합병증 3.86% → 3.82%(P=0.29), 사망 0.71% → 0.65%(P=0.13), 통계로 뜻있는 차이가 아님.\n"
        "[읽을 때 주의] 막대는 칸마다 눈금이 다르다. 세 연구의 숫자를 서로 견주지 않는다. 2009년 연구는 앞뒤 비교라 점검표만의 효과라고 단정하지 못한다.\n[우리 판단] 결론 띠. 온타리오에서 차이가 없던 까닭은 초록에 없다.\n" + SRC)


@D.add
def real(n, N):
    p = "rl"; els = D.chrome(n, N, "표시와 실제") + [D.H1(p, "칸이 다 채워졌다고 다 확인한 것은 아닙니다")]
    els += [D.card(p, 110, 244, 1130, 620, anim="rise", dur=0.45), T(p, 140, 262, 1070, 50, "한 병원의 수술 안전 점검표 (호주, 2021)", fs=29, color=MUT, weight=700, valign="middle", lh=1.0, anim="fade", rk=1)]
    for j, (a, v, vt, c, st) in enumerate([("기록으로 보면", 100, "100 %", GRY, 0), ("곁에서 지켜보니", 3.5, "3.5 %", RED, 1), ("고쳐서 다시 쓴 뒤", 63, "63 %", GRN, 2)]):
        y = 336 + j * 172; o = dict(step=st)
        els += [T(p, 140, y, 520, 56, a, fs=36, color=NAVY, weight=800, valign="middle", lh=1.0, anim="fade", rk=2 + j * 2, **o), T(p, 860, y - 6, 350, 72, vt, fs=60, color=c if c != GRY else MUT, weight=900, align="right", valign="middle", lh=1.0, anim="fade", rk=3 + j * 2, **o),
                S(p, 140, y + 78, 1070, 48, PALE, shape="rect", radius=0, rd=0, anim="fade", **o), S(p, 140, y + 78, round(1070 * v / 100), 48, c, shape="rect", radius=0, rd=0, anim="wipe", dur=0.7, delay=0.15, **o)]
    els += [D.card(p, 1260, 244, 550, 620, step=2, anim="rise", dur=0.45), T(p, 1288, 262, 494, 56, "무엇을 고쳤나", fs=36, color=GRN, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=20)]
    for j, t in enumerate(["종이 대신 코팅한 판을 여러 번 쓰기", "모든 직종에 까닭 알리기", "곁에서 바로 가르치기", "쓰는 사람 말을 듣고 고치기"]): els.append(T(p, 1288, 336 + j * 128, 494, 110, t, fs=31, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=14, lh=1.35, step=2, anim="fade", delay=round(0.1 * j, 2), rk=21 + j))
    els += last(D.band(p, "서류를 걷어 세지 말고, 한 번이라도 곁에서 봅니다", 3))
    return D.slide("real", els, D.light_bg(n), "[말할 내용] 우리 점검표도 모아 보면 거의 다 채워져 있을 것이다. 그 표시가 무엇을 뜻하는지 묻는 장이다.\n[클릭] 처음 기록 100%, 1 관찰 3.5%, 2 고친 뒤 63%와 고친 것, 3 결론 띠.\n"
        "[사실] Brown 외(2021, BMJ Open Quality) 초록 — 의무기록으로는 100%였으나 직접 관찰하니 3.5%. 코팅한 재사용 판 · 교육과 홍보 · 곁에서 지도 · 직원 의견 반영 뒤 63%.\n"
        "[사실] Sendlhofer 외(2018) 오스트리아 대학병원 관찰 36일 · 136건 — 실제로 한 항목을 표시하지 않거나 때가 틀린 일이 가장 흔했다.\n[우리 판단] 우리 학교 점검표의 실제 사용률은 모른다. 기수마다 한 번 곁에서 보면 알 수 있다.\n[확인 필요] 한 병원의 결과라 다른 곳에 그대로 옮기지 못한다.\n" + SRC)


@D.add
def pause(n, N):
    p = "ps"; els = D.chrome(n, N, "멈추는 때") + [D.H1(p, "항목보다 먼저, 언제 멈춰서 볼지 정합니다")]
    els += mock(p, "비행 실습 한 번의 흐름(가상)") + [S(p, 210, 330, 10, 490, GRY2, shape="rect", radius=0, rd=0, anim="fade")]
    for k, (a, b, on) in enumerate([("장비 꺼내기", "", 0), ("이륙 직전", "점검표 1 — 기체 · 사람 · 바람", 1), ("비행", "보지 않습니다", 0), ("착륙 직후", "점검표 2 — 배터리 · 기록", 1), ("보관", "", 0)]):
        y = 312 + k * 108; c = ORG if on else GRY
        els += [S(p, 190, y + 22, 50, 50, c, shape="ellipse", radius=0, rd=0, anim="fade"), rt(p, 266, y, 230, 92, a, k * 2 + 1, fs=36, c=NAVY if on else MUT, wt=900)]
        if b: els.append(rt(p, 500, y + 6, 446, 80, b, k * 2 + 2, f=SOFT if on else None, fs=28, c=INK if on else MUT))
    els += later(panel(p, "하던 일이 저절로 끊기는 자리가 있을 때. 이륙 직전이나 교대할 때처럼 모두가 잠깐 멈출 수 있는 때입니다.", "손이 바쁜 때, 이미 떠난 뒤. 비행 중에 볼 것은 점검표가 아니라 짧은 구호로 정합니다.", "‘이 실습 순서에서 모두가 잠깐 멈출 수 있는 때를 두 곳 골라 줘. 그때마다 볼 점검표를 따로 만들어 줘.’"))
    els += last(D.band(p, "멈추는 때 하나에 점검표 하나를 둡니다", 3))
    return D.slide("pause", els, D.light_bg(n), "[말할 내용] ‘수시로 확인’이라고 적힌 점검표는 아무 때도 안 본다.\n[클릭] 1 언제 쓰나 · 피할 때, 2 시킬 말, 3 결론 띠.\n[제3자 의견 · 검색 요약] 가완디의 책에 나오는 보잉의 보먼은 점검표를 만들기 전에 쓰는 때(멈추는 자리)를 먼저 정하라고 한다. 책 원문은 읽지 못했다.\n"
        "[우리 자료] 2027 드론 운영계획 교안 23쪽은 사전점검표, 일일점검표 · 단계별 점검표, 운용일지로 때를 나누어 두었다.\n[우리 판단] 두 곳을 고른 것과 비행 중에는 안 본다는 것.\n" + SRC)


@D.add
def ways(n, N):
    p = "wa"; els = D.chrome(n, N, "쓰는 방식 둘") + [D.H1(p, "늘 하는 일은 하고 나서 확인, 드문 일은 읽으며 합니다")]
    X = [("하고 나서 확인", NAVY, ["손에 익은 대로 준비한다", "멈춘다", "점검표로 빠진 것을 찾는다"], "매번 하는 이륙 준비", "아는 사람의 속도를 늦추지 않습니다", "비행 전 점검표"), ("읽으며 하나씩", ORG, ["한 줄을 읽는다", "그 줄대로 한다", "다음 줄로 간다"], "드물고 급한 일", "당황해도 차례를 놓치지 않습니다", "배터리에서 연기가 날 때")]
    for k, (t, c, li, w, g, ex) in enumerate(X):
        x = 110 + k * 860; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 840, 620, anim="rise", dur=0.45, **o), T(p, x + 28, 264, 784, 76, t, fs=48, color=c, weight=900, valign="middle", lh=1.0, anim="fade", rk=k * 10 + 1, **o)]
        for j, s in enumerate(li):
            y = 356 + j * 88; els += [T(p, x + 28, y + 6, 60, 60, str(j + 1), fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=30, pad=0, lh=1.0, rd=0, anim="fade", delay=0.1 * j, **o), T(p, x + 108, y, 704, 72, s, fs=34, color=INK, weight=700, valign="middle", lh=1.2, anim="fade", delay=0.1 * j, rk=k * 10 + 2 + j, **o)]
        els += [T(p, x + 28, 634, 784, 64, "맞는 일 — " + w, fs=32, color=NAVY, weight=800, valign="middle", fill=PALE, radius=10, pad=18, lh=1.0, anim="fade", rk=k * 10 + 6, **o), T(p, x + 28, 708, 784, 60, "예 — " + ex, fs=32, color=NAVY, weight=800, valign="middle", fill=PALE, radius=10, pad=18, lh=1.0, anim="fade", rk=k * 10 + 7, **o), T(p, x + 28, 784, 784, 60, g, fs=30, color=MUT, weight=700, align="center", valign="middle", lh=1.2, anim="fade", rk=k * 10 + 8, **o)]
    els += last(D.band(p, "어느 방식으로 쓰는지 점검표 맨 위에 적습니다", 3))
    return D.slide("ways", els, D.light_bg(n), "[말할 내용] 같은 네모 칸이라도 쓰는 법이 다르다. 섞어 놓으면 사람마다 다르게 쓴다.\n[클릭] 1 하고 나서 확인, 2 읽으며 하나씩, 3 결론 띠.\n[언제 쓰나 · 피할 때] 처음 배우는 교육생에게는 늘 하는 일도 ‘읽으며’로 시작한다. 익은 뒤 ‘하고 나서 확인’으로 바꾼다.\n"
        "[Claude 에게 시킬 말] ‘이 점검표를 하고 나서 확인하는 방식으로 바꿔 줘. 맨 위에 쓰는 법을 한 줄로 적어 줘.’\n[제3자 의견 · 검색 요약] 두 방식(DO-CONFIRM · READ-DO)은 가완디의 책에 나온다. 책 요약 글로 확인했다.\n"
        "[우리 판단] 교육생에게는 읽으며부터 시작한다는 것, 예로 든 일.\n[확인 필요] 배터리에서 연기가 날 때의 차례는 여기 싣지 않았다. 학교 안전수칙과 제조사 설명서로 정한다.\n" + SRC)


@D.add
def cut(n, N):
    p = "ct"; els = D.chrome(n, N, "항목 빼기") + [D.H1(p, "빠뜨리면 큰일 나는데 자주 빠뜨리는 것만 남깁니다")]
    els += mock(p, "처음 적은 열 가지에서 고르기(가상)")
    A = [("배터리 잔량", 1), ("기체 외관 청결", 0), ("프로펠러 고정", 1), ("조종기 전원", 0), ("돌아올 높이 설정", 1), ("명찰 착용", 0), ("사람이 선 밖에", 1), ("드론 상자 정리", 0), ("비행승인 확인", 1), ("날씨 메모", 0)]
    for k, (t, on) in enumerate(A):
        r, c = divmod(k, 2); x = 136 + c * 410; y = 312 + r * 92
        els += [S(p, x, y, 396, 78, MINT if on else WHITE, radius=10, stroke=GRN if on else GRY2, sw=3 if on else 2, rd=0, anim="fade"), T(p, x + 18, y, 360, 78, t, fs=31, color=NAVY if on else "#66748C", weight=900 if on else 600, valign="middle", lh=1.0, anim="fade", rd=1 if on else 0, rk=k + 1)]
    els.append(rt(p, 136, 786, 806, 66, "남긴 것 다섯 — 초록 칸", 20, f=PALE, fs=30, c=GRN, al="center"))
    els += later(panel(p, "점검표가 한 쪽을 넘거나, 아무도 끝까지 안 읽을 때. 한 줄씩 ‘빠지면 무슨 일이 나나’를 묻습니다.", "법이나 규정이 적으라고 한 항목은 빼지 않습니다. 기록용 서식으로 따로 두고, 현장 점검표와 나눕니다.", "‘이 점검표에서 빠뜨리면 사고가 나는 것과 자주 빠뜨리는 것만 남겨 줘. 뺀 것은 까닭과 옮길 곳을 표로 적어 줘.’"))
    els += last(D.band(p, "한 장에 들어오지 않으면, 줄을 줄이지 말고 항목을 뺍니다", 3))
    return D.slide("cut", els, D.light_bg(n), "[말할 내용] 저절로 드러나는 것(조종기 전원)은 안 적어도 된다. 안 켜면 날지 않는다. 드러나지 않는 것을 적는다.\n[클릭] 1 언제 쓰나 · 피할 때, 2 시킬 말, 3 결론 띠.\n[사실 · 초록] Burian 외(2018)는 점검표가 외면받는 까닭으로 나쁜 설계, 다른 점검과 겹침, 일의 흐름과 안 맞음을 들었다.\n"
        "[제3자 의견 · 검색 요약] 보먼은 한 쪽에 담으라고 한다. 몇 개까지라는 숫자는 확인하지 못해 싣지 않았다. 세계보건기구의 수술 점검표는 세 때로 나눈 19항목이다(Haynes 2009 초록의 19항목, 세 때는 Sendlhofer 2018 초록).\n[우리 판단] 열 가지와 남긴 다섯은 가상이다. 우리 기체와 실습장에 맞춰 안전관리관 · 통제관과 정한다.\n" + SRC)


@D.add
def state(n, N):
    p = "st"; els = D.chrome(n, N, "답하는 칸") + [D.H1(p, "‘이상 없음’ 대신 눈으로 본 상태를 적게 합니다")]
    els += [D.card(p, 110, 244, 700, 620, anim="fade"), T(p, 138, 260, 640, 56, "보지 않아도 채울 수 있음", fs=34, color=RED, weight=900, valign="middle", lh=1.0, anim="fade", rk=1),
            D.card(p, 830, 244, 980, 620, step=1, anim="rise", dur=0.45), T(p, 858, 260, 920, 56, "봐야만 채울 수 있음", fs=34, color=GRN, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=20)]
    for k, (a, b, u) in enumerate([("배터리", "92 %", "숫자를 적는다"), ("프로펠러", "4개 고정", "손으로 돌려 보고"), ("바람", "4 m/s", "잰 값을 적는다"), ("돌아올 높이", "40 m", "화면을 보고 읽는다")]):
        y = 332 + k * 130
        els += [S(p, 138, y, 644, 112, WHITE, radius=10, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 160, y, 300, 112, a, fs=36, color=NAVY, weight=800, valign="middle", lh=1.0, rk=2 + k * 2, anim="fade")] + ck(p, 470, y + 36, True, c=GRY) + [T(p, 524, y, 240, 112, "이상 없음", fs=32, color=MUT, weight=700, valign="middle", lh=1.0, rk=3 + k * 2, anim="fade"),
                S(p, 858, y, 924, 112, WHITE, radius=10, stroke=GRN, sw=3, rd=0, step=1, anim="fade"), T(p, 880, y, 240, 112, a, fs=36, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, rk=21 + k * 3, anim="fade"), T(p, 1130, y + 16, 270, 80, b, fs=42, color=INK, weight=900, align="center", valign="middle", fill=MINT, radius=10, pad=0, lh=1.0, step=1, rk=22 + k * 3, anim="fade", delay=0.1), T(p, 1424, y, 350, 112, u, fs=30, color=MUT, weight=700, valign="middle", lh=1.2, step=1, rk=23 + k * 3, anim="fade", delay=0.1)]
    els += last(D.band(p, "숫자나 상태를 적는 칸은 안 보고 채우기 어렵습니다", 2))
    return D.slide("state", els, D.light_bg(n), "[말할 내용] 이 교안에서 하나만 고친다면 이 장이다. 오른쪽 표로 바꾸면 종이 크기는 그대로인데 보는 일이 달라진다.\n[클릭] 처음 왼쪽, 1 오른쪽, 2 결론 띠.\n[언제 쓰나] 잔량 · 개수 · 위치 · 높이처럼 눈에 보이는 값이 있을 때.\n[피할 때] 잴 도구가 없는 값을 억지로 적게 하지 않는다. 지어낸 숫자가 들어온다.\n"
        "[Claude 에게 시킬 말] ‘이 점검표에서 이상 없음 · 확인 같은 답을 모두 숫자나 상태를 적는 칸으로 바꿔 줘. 기준값은 비워 두고 확인할 곳을 적어 줘.’\n[제3자 의견 · 검색 요약] 항공 점검표를 관찰한 Degani와 Wiener는 답이 그 항목의 실제 상태나 값을 말하게 하라고 권했다. 지침 원문은 이 환경에서 열리지 않았다.\n"
        "[우리 판단] 92 % · 4 m/s · 40 m 는 모두 가상 견본이다. 이륙해도 되는 기준값이 아니다. 기준은 제조사 설명서와 학교 안전수칙에서 옮긴다(확인 필요).\n" + SRC)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "적는 차례") + [D.H1(p, "가장 중요한 것을 앞에, 나머지는 몸이 도는 차례로")]
    els += mock(p, "기체를 한 바퀴 도는 차례(가상)")
    bx, by = 236, 420
    els += [S(p, bx + 110, by + 150, 200, 20, GRY, shape="rect", radius=6, rd=0, rot=38, anim="fade"), S(p, bx + 110, by + 150, 200, 20, GRY, shape="rect", radius=6, rd=0, rot=-38, anim="fade"), S(p, bx + 150, by + 100, 120, 120, NAVY, radius=26, rd=0, anim="fade")]
    for dx, dy in ((60, 40), (240, 40), (60, 180), (240, 180)): els.append(S(p, bx + dx, by + dy, 120, 100, "#E3E9F2", shape="ellipse", radius=0, stroke=GRY, sw=3, rd=0, anim="fade"))
    for k, (x, y, t, w, c) in enumerate([(136, 318, "사람이 선 밖에", 330, ORG), (560, 318, "앞 프로펠러", 380, NAVY), (640, 520, "배터리 잠김", 306, NAVY), (560, 706, "뒤 프로펠러", 380, NAVY), (136, 706, "조종기 화면", 330, NAVY)]):
        els += [T(p, x, y + 9, 60, 60, str(k + 1), fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=30, pad=0, lh=1.0, rd=0, anim="pop", dur=0.35, delay=round(0.2 + k * 0.15, 2)), rt(p, x + 72, y, w - 72, 78, t, k + 1, fs=32, c=c, wt=900, delay=round(0.2 + k * 0.15, 2))]
    els.append(rt(p, 136, 800, 806, 56, "1번이 가장 중요한 것, 2~5번은 도는 차례", 10, f=PALE, fs=28, c=NAVY, al="center"))
    els += later(panel(p, "보는 곳이 여러 군데일 때. 눈과 발이 왔다 갔다 하지 않게 한 바퀴로 잇고, 가까운 것끼리 묶습니다.", "가나다 차례나 서류 번호 차례로 적지 않습니다. 중요한 것이 맨 끝에 가면 끊겼을 때 빠집니다.", "‘이 항목들을 기체 앞에서 시작해 한 바퀴 도는 차례로 바꿔 줘. 빠지면 가장 위험한 것은 맨 앞에 둬 줘.’"))
    els += last(D.band(p, "중간에 끊겨도 가장 중요한 것은 이미 본 뒤여야 합니다", 3))
    return D.slide("order", els, D.light_bg(n), "[말할 내용] 실제 기체 앞에서 점검표를 들고 돌아 본다. 되돌아가는 곳이 있으면 차례가 틀린 것이다.\n[클릭] 1 언제 쓰나 · 피할 때, 2 시킬 말, 3 결론 띠.\n[제3자 의견 · 검색 요약] Degani와 Wiener는 가장 중요한 항목을 되도록 앞에 두라고 권한다. 방해받기 전에 끝낼 가능성을 높이려는 것이다. 긴 점검표는 묶음으로 나누라고도 한다.\n"
        "[우리 판단] 사람을 1번에 둔 것과 도는 차례. 우리 기체로 해 보고 정한 것이 아니다. 사람의 위치는 바뀌므로 이륙 바로 앞에 한 번 더 본다.\n" + SRC)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "항목의 말") + [D.H1(p, "한 칸에 하나만, 다 된 모습으로 적습니다")]
    X = [("배터리와 프로펠러 확인", "배터리 ___ %", "둘 가운데 하나만 봐도 표시하게 됩니다"), ("사람이 접근하지 않았는가", "사람이 모두 선 밖에", "‘예’가 좋다는 뜻인지 헷갈립니다"), ("주변 안전 상태 확인", "위에 전선 없음", "무엇을 볼지 사람마다 다릅니다"), ("필요 시 승인 여부 점검", "승인 번호 ______", "‘필요 시’는 건너뛰라는 말로 읽힙니다")]
    for a, (x, w, t, c) in enumerate([(110, 560, "이렇게 쓰면", RED), (690, 470, "이렇게 고칩니다", GRN), (1180, 630, "까닭", MUT)]): els.append(T(p, x, 236, w, 50, t, fs=30, color=c, weight=900, align="center", valign="middle", lh=1.0, rd=0, anim="fade"))
    for k, (b, g, r) in enumerate(X):
        y = 296 + k * 144; o = dict(step=1 + k // 2, delay=round((k % 2) * 0.15, 2))
        els += [S(p, 110, y, 1700, 130, WHITE, radius=14, stroke=GRY2, sw=2, rd=0, anim="rise", dur=0.4, **o), T(p, 134, y + 4, 512, 122, "× " + b, fs=33, color=RED, weight=800, valign="middle", lh=1.3, rk=k * 3 + 1, anim="fade", **o), T(p, 690, y + 18, 470, 94, g, fs=38, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=10, pad=0, lh=1.0, rk=k * 3 + 2, anim="fade", **o), T(p, 1196, y + 4, 596, 122, r, fs=30, color=INK, weight=600, valign="middle", lh=1.35, rk=k * 3 + 3, anim="fade", **o)]
    els += last(D.band(p, "표시하면 좋은 상태가 되게, 모든 줄의 방향을 맞춥니다", 3))
    return D.slide("words", els, D.light_bg(n), "[말할 내용] ‘예’가 안전하다는 뜻인 줄과 위험하다는 뜻인 줄이 섞이면 급할 때 반드시 틀린다.\n[클릭] 1 위 두 줄, 2 아래 두 줄, 3 결론 띠.\n[언제 쓰나] 있는 점검표를 고칠 때 가장 먼저 해 보는 일.\n[피할 때] 법정 서식의 문구는 마음대로 바꾸지 않는다.\n"
        "[Claude 에게 시킬 말] ‘이 점검표를 한 줄에 하나씩으로 나눠 줘. 모두 표시하면 안전하다는 뜻이 되게 긍정문으로 바꾸고, 필요 시 · 적절히 · 이상 유무 같은 말은 빼 줘.’\n[사실] 닐슨 노먼 그룹(2024)은 체크 상자의 글을 모두 긍정으로 쓰라고 한다. 부정으로 쓰면 이중 부정이 되어 실수를 부른다는 것이다. 화면의 체크 상자를 두고 한 말이다.\n"
        "[우리 판단] 종이 점검표에도 옮겨 쓴 것, 네 쌍의 문구(가상).\n" + SRC)


@D.add
def two(n, N):
    p = "tw"; els = D.chrome(n, N, "두 사람이 쓰기") + [D.H1(p, "한 사람이 읽고, 다른 사람이 보고 답합니다")]
    els += mock(p, "이륙 직전 30초(가상)") + [rt(p, 136, 310, 390, 60, "통제관 — 읽기", 1, f=NAVY, c=WHITE, fs=32, al="center"), rt(p, 552, 310, 390, 60, "조종자 — 보고 답하기", 2, f=ORG, c=WHITE, fs=32, al="center")]
    for k, (a, b) in enumerate([("사람", "모두 선 밖에"), ("배터리", "구십이"), ("프로펠러", "네 개 고정"), ("점검 끝", "이륙하겠습니다")]):
        y = 392 + k * 116
        els += [rt(p, 136, y, 390, 96, a, 3 + k * 2, f=PALE, fs=38, c=NAVY, wt=900, al="center", delay=round(0.15 + k * 0.15, 2)), rt(p, 552, y, 390, 96, b, 4 + k * 2, f=SOFT, fs=36, c=INK, wt=800, al="center", delay=round(0.25 + k * 0.15, 2))]
    els += later(panel(p, "둘 이상이 함께 하는 위험한 일. 우리 실습은 2인 1조라 바로 쓸 수 있습니다. 끝나면 ‘점검 끝’을 소리 내어 말합니다.", "혼자 하는 일에 억지로 짝을 붙이지 않습니다. 혼자면 손가락으로 가리키며 소리 내어 읽습니다.", "‘이 점검표를 읽는 말과 답하는 말로 나눠 줘. 한 줄은 짧은 낱말로, 마지막은 점검 끝으로 맺어 줘.’"))
    els += last(D.band(p, "답은 “네”가 아니라 본 것을 말합니다", 3))
    return D.slide("two", els, D.light_bg(n), "[말할 내용] 교육생 두 명을 불러 그 자리에서 해 본다. 답하는 사람이 종이를 보지 않고 기체를 보게 한다.\n[클릭] 1 언제 쓰나 · 피할 때, 2 시킬 말, 3 결론 띠.\n[사실 · 초록] 2009년 수술 점검표 연구는 팀의 소통과 일정한 진료를 높이려고 만든 점검표라고 밝힌다(Haynes 외).\n[우리 자료] 2027 드론 운영계획 교안 23쪽 — 2인 1조.\n"
        "[우리 판단] 대사와 30초, 혼자일 때 가리키며 읽기. ‘점검 끝’을 말하라는 근거 문서는 찾지 못했다. 통제관이 읽을지 조종자의 짝이 읽을지는 우리가 정할 일이다.\n" + SRC)


@D.add
def stop_(n, N):
    p = "sp"; els = D.chrome(n, N, "이상과 끊김") + [D.H1(p, "안 될 때와 끊겼을 때 할 일까지 적어 둡니다")]
    X = [("하나라도 아니면", RED, ["날리지 않는다", "통제관에게 말한다", "고친 뒤 처음부터"], "점검표 맨 아래에 크게 적습니다"), ("중간에 끊기면", ORG, ["멈춘 줄에 손가락을 둔다", "모르겠으면 앞에서 다시", "‘아마 했을 것’은 없다"], "말을 걸지 않기로 미리 정합니다"), ("다시 뜰 때", NAVY, ["배터리를 갈았으면 다시", "사람이 바뀌었으면 다시", "자리를 옮겼으면 다시"], "아침에 한 번으로 끝내지 않습니다")]
    for k, (t, c, li, f) in enumerate(X):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 620, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 90, t, fs=42, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 5 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 358 + j * 120, 497, 102, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=8, lh=1.25, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j, **o))
        els.append(T(p, x + 28, 736, 497, 100, f, fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 5 + 5, **o))
    els += last(D.band(p, "‘아니오’ 뒤에 할 일이 없으면, 모두 ‘예’에 표시하게 됩니다", 4))
    return D.slide("stop", els, D.light_bg(n), "[말할 내용] 대부분의 점검표에는 이상이 있을 때 어떻게 하라는 말이 없다.\n[클릭] 1 아니면, 2 끊기면, 3 다시 뜰 때, 4 결론 띠.\n[언제 쓰나] 결과가 ‘중지’로 이어질 수 있는 점검표.\n[피할 때] 이상 칸에 긴 보고 양식을 붙이지 않는다. 현장에서는 멈추고 말하는 것까지만.\n"
        "[Claude 에게 시킬 말] ‘이 점검표 맨 아래에 하나라도 아니면 할 일 세 줄과, 중간에 끊겼을 때 다시 시작하는 자리를 적어 줘.’\n[사실 · 법] 항공안전법 시행규칙 제310조제5항제1호는 비행 전에 이상 유무를 점검하고 이상이 있으면 비행을 중단하라고 한다. 다만 이 항은 항공레저스포츠사업에 종사하는 초경량비행장치 조종자에게 적용되는 규정이다. 우리 교육 비행의 의무 조항으로 인용하지 않는다.\n"
        "[우리 판단] 세 칸의 문구와 결론 띠. 연구로 확인한 문장이 아니다.\n" + SRC)


@D.add
def media(n, N):
    p = "md"; els = D.chrome(n, N, "종이와 휴대폰") + [D.H1(p, "현장은 코팅한 판, 기록은 휴대폰으로 나눕니다")]
    els += [D.card(p, 110, 244, 840, 620, step=0, anim="fade"), T(p, 138, 260, 784, 60, "코팅한 판 — 읽고 답할 때", fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, anim="fade", rk=1), S(p, 150, 340, 360, 490, WHITE, radius=10, stroke=NAVY, sw=5, rd=0, anim="fade"), T(p, 155, 345, 350, 70, "이륙 직전", fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=4, pad=0, lh=1.0, rd=0, anim="fade")]
    for j, t in enumerate(["사람", "프로펠러", "배터리", "바람"]): els.append(T(p, 176, 432 + j * 94, 310, 80, t, fs=42, color=NAVY, weight=900, valign="middle", lh=1.0, rd=0, anim="fade"))
    for j, t in enumerate(["글자를 크게", "장갑 끼고도 넘기게", "줄에 매어 기체 상자에", "고친 날을 구석에"]): els.append(rt(p, 540, 348 + j * 122, 382, 102, t, 2 + j, f=PALE, fs=31, c=NAVY, al="center"))
    els += [D.card(p, 970, 244, 840, 620, step=1, anim="rise", dur=0.45), T(p, 998, 260, 784, 60, "휴대폰 — 남겨야 할 때", fs=36, color=ORG, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=20)] + phone_(p, 1010, 340, 340, 500, step=1)
    for j, (t, on) in enumerate([("사람 선 밖", 1), ("프로펠러 4", 1), ("배터리 92 %", 1), ("바람 ___", 0)]):
        y = 372 + j * 108; els += [S(p, 1034, y, 292, 92, MINT if on else WHITE, radius=10, stroke=GRN if on else GRY, sw=2, rd=0, step=1, anim="fade")] + ck(p, 1048, y + 26, bool(on), step=1) + [T(p, 1100, y, 222, 92, t, fs=29, color=NAVY, weight=800, valign="middle", lh=1.0, rd=0, step=1, anim="fade")]
    for j, t in enumerate(["줄 전체가 눌리게", "세로로 한 줄씩", "처음에는 모두 빈 칸", "시각은 저절로"]): els.append(rt(p, 1386, 348 + j * 122, 396, 102, t, 21 + j, f=SOFT, fs=31, c=NAVY, al="center", step=1))
    els += last(D.band(p, "‘모두 확인’ 단추는 두지 않습니다", 2))
    return D.slide("media", els, D.light_bg(n), "[말할 내용] 햇빛 아래 장갑 낀 손으로 휴대폰 칸을 누르다 보면 사람을 못 본다. 볼 때와 남길 때를 나눈다.\n[클릭] 처음 코팅 판, 1 휴대폰, 2 결론 띠.\n[언제 쓰나] 코팅 판은 매번 되풀이하는 확인, 휴대폰은 나중에 찾아볼 기록.\n[피할 때] 규정이 서명한 종이를 요구하면 그 서식을 따로 남긴다.\n"
        "[Claude 에게 시킬 말] ‘이 점검표를 A5 코팅용 한 장과 휴대폰용 한 화면으로 나눠 줘. 휴대폰은 줄 전체가 눌리게, 모두 선택 단추 없이 만들어 줘.’\n[사실] 닐슨 노먼 그룹(2024): 칸뿐 아니라 이름도 눌리게, 누르는 자리는 1 cm × 1 cm 이상, 세로로 늘어놓기.\n[사실 · 초록] Brown 외(2021)는 종이를 코팅한 재사용 판으로 바꾼 것을 여러 개선책의 하나로 들었다. 그것만의 효과는 따로 재지 않았다.\n"
        "[우리 판단] 모두 확인 단추를 두지 않는 것, 처음에 빈 칸으로 두는 것, 코팅 판의 네 가지.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "드론 이륙 직전 점검표를 여섯 줄로 줄여 봅니다")]
    els += [D.card(p, 110, 244, 1130, 620, anim="rise", dur=0.45), T(p, 110, 244, 1130, 72, "이륙 직전 — 통제관이 읽고, 조종자가 보고 답합니다", fs=33, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=16, pad=0, lh=1.0, anim="fade", rk=1)]
    for k, (a, b) in enumerate([("사람", "모두 통제선 밖"), ("프로펠러", "____ 개 고정, 금 간 곳 없음"), ("배터리", "잠김, ____ %"), ("바람", "____ m/s, 기준 ____ 아래"), ("돌아올 높이", "____ m, 둘레 장애물보다 높게"), ("승인", "비행 · 촬영 확인, 구역 ____")]):
        y = 326 + k * 78; els += [T(p, 134, y + 8, 56, 56, str(k + 1), fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 0 else BLU, radius=28, pad=0, lh=1.0, rd=0, anim="fade"), T(p, 210, y, 250, 72, a, fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, rk=2 + k * 2, anim="fade"), T(p, 470, y, 750, 72, b, fs=34, color=INK, weight=700, valign="middle", lh=1.0, rk=3 + k * 2, anim="fade"), S(p, 134, y + 75, 1082, 2, GRY2, shape="rect", radius=0, rd=0, anim="fade")]
    els.append(T(p, 134, 802, 1082, 52, "하나라도 아니면 날리지 않고 통제관에게", fs=32, color=RED, weight=900, align="center", valign="middle", fill=PINK, radius=10, pad=0, lh=1.0, rk=16, anim="fade"))
    els += [D.card(p, 1260, 244, 550, 620, step=1, anim="rise", dur=0.45), T(p, 1288, 262, 494, 56, "따로 두는 것", fs=36, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=20)]
    for j, (a, b) in enumerate([("기수 준비", "보험 · 신고 · 위험성 평가"), ("실습 날 아침", "건강 · 안전교육 · 날씨"), ("착륙 직후", "배터리 회수 · 운용일지")]): els += [T(p, 1288, 336 + j * 172, 494, 56, a, fs=33, color=ORG, weight=900, valign="middle", lh=1.0, step=1, rk=21 + j * 2, anim="fade"), T(p, 1288, 394 + j * 172, 494, 90, b, fs=31, color=INK, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=8, lh=1.3, step=1, rk=22 + j * 2, anim="fade")]
    els += last(D.band(p, "빈칸은 제조사 설명서와 학교 안전수칙에서 옮겨 적습니다", 2))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 여섯 줄이 모자라 보이면, 넣고 싶은 것이 이 순간에 꼭 봐야 하는 것인지 묻는다.\n[클릭] 처음 여섯 줄, 1 따로 두는 것, 2 결론 띠.\n"
        "[Claude 에게 시킬 말 — 한 번에] ‘드론 이륙 직전 점검표를 A5 한 장으로 만들어 줘. 통제관이 읽고 조종자가 답하는 방식, 여섯 줄, 답은 상태나 숫자를 적는 칸, 맨 아래에 하나라도 아니면 할 일, 구석에 고친 날과 담당을 넣어 줘. 기준값은 비워 둬.’\n"
        "[우리 자료] 2027 드론 운영계획 교안 23쪽의 단계(교육 전 · 실습 당일 · 실습 중 · 실습 후)에 있는 일을 때별로 나누었다.\n[우리 판단] 여섯 줄과 차례는 초안이다. 실제 기체로 시험하지 않았다. 안전관리관 · 통제관 · 교관이 함께 정하고, 두 조가 써 본 뒤 고친다.\n[확인 필요] 프로펠러 수, 잔량, 바람, 높이의 기준값과 이미 쓰는 일일점검표 원본(이 저장소에 없음).\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "점검표를 서류로 만드는 여섯 가지입니다")]
    xs = [("사고 날 때마다 한 줄 더", "길어져서 아무도 안 읽는다", "하나 넣으면 하나 빼기"), ("‘이상 없음’ 한 줄로", "안 보고도 표시한다", "본 상태를 적기"), ("끝난 뒤 몰아서 쓰기", "이미 날린 뒤다", "멈추는 때에 바로"), ("모두 확인 단추", "한 번 눌러 다 끝난다", "한 줄씩 누르기"), ("걷어서 숫자만 세기", "실제로 했는지 모른다", "기수마다 한 번 곁에서"), ("만든 뒤 그대로 두기", "기체와 순서가 바뀐다", "고친 날과 담당")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 쓰는 점검표에서 ‘이상 없음’ 칸을 세어 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지금 쓰는 점검표를 한 장 꺼내 여섯 가지에 비춰 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[Claude 에게 시킬 말 — 점검] ‘이 점검표를 봐 줘. 안 보고도 채울 수 있는 칸, 두 가지를 함께 묻는 칸, 이상일 때 할 일이 없는 칸을 표로 찾아 줘.’\n[우리 판단] 여섯 가지를 고른 것. 근거는 앞의 각 장에 있다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "항공안전법 시행규칙 제310조(시행 2026. 11. 20.)<br>닐슨 노먼 그룹 체크 상자 안내(2024) · 2027 드론 운영계획 교안 22 · 23쪽", NAVY), ("연구 초록만", "수술 점검표 — 여덟 병원(2009) · 모의 위기(2013) · 온타리오(2014) · 관찰(2018 · 2021)<br>의료 점검표 설계(2018) · 조종실 점검표(1993)", NAVY),
            ("검색 요약", "항공 점검표 설계 지침(중요한 것 먼저 · 상태로 답하기 · 묶음)<br>가완디 책의 멈추는 때 · 두 방식 · 한 쪽 — 원문은 열리지 않음", "#7C8AA3"), ("우리가 정한 것", "드론 여섯 줄 초안 · 두 사람 대사 · 끊겼을 때 할 일 · 견본의 항목과 숫자(모두 가상)<br>이륙 기준값은 싣지 않음 — 확인 필요", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 드론 점검표의 효과를 잰 연구는 찾지 못했습니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] law.go.kr/법령/항공안전법 시행규칙/제310조 · nngroup.com/articles/checkboxes-design-guidelines.\n"
        "[초록] doi.org/10.1056/nejmsa0810119 · doi.org/10.1056/nejmsa1204720 · doi.org/10.1056/nejmsa1308261 · doi.org/10.1213/ane.0000000000002286 · doi.org/10.1371/journal.pone.0203544 · doi.org/10.1136/bmjoq-2021-001593 · doi.org/10.1177/001872089303500209.\n"
        "[검색 요약] NASA 보고서 177549(Degani · Wiener, 1990) · 가완디 『The Checklist Manifesto』 요약 글. 영국 항공 당국의 점검표 설계 안내(CAP 676)는 2026년 11월 철회로 표시돼 있어 근거로 쓰지 않았다.\n[다음에 볼 것] 학교에서 쓰는 일일점검표 원본을 받으면 고치기 전 · 후 견주기, 여섯 줄 초안을 A5 문서로 만들기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
