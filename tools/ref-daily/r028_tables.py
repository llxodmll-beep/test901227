#!/usr/bin/env python3
# 레퍼런스 028 · 명단과 현황표 — 2026-12-26 (UI · UX 레퍼런스 교안 6회차 · 갈래 U4 현황판과 표)
# 원문 읽음(2026-12-26): KRDS 표 · 구조화 목록 · 배지 · 디스클로저 · 아코디언 · 목록(기본 패턴) / Apple HIG Lists and tables.
# 검색 요약만: 닐슨 노먼 그룹(Data Tables) · A List Apart(줄무늬 시험 · 표 글자) — 누리집이 이 환경에서 열리지 않음.
# 012 가 숫자 오른쪽 맞춤 · 소수 자릿수를 낱말로 다뤘다 → 여기서는 표 전체를 읽는 길(맞춤 · 첫 열 · 열 수 · 선 · 빈 칸 · 고정 · 순서 · 상태 · 좁은 화면)로 묶는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("028", "레퍼런스 028 · 명단과 현황표 — 찾고, 견주고, 처리하기 쉬운 표의 기준",
         "맞춤 · 첫 열 · 열의 수 · 선 · 빈 칸 · 고정 · 순서 · 상태 · 좁은 화면까지 표 하나를 읽기 좋게 고치기", "레퍼런스 028 · 명단과 현황표")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"
SRC = "[출처] 원문 읽음(2026-12-26): KRDS(krds.go.kr) 표 · 구조화 목록 · 배지 · 디스클로저 · 아코디언 · 목록 / Apple Human Interface Guidelines 「Lists and tables」."
SUM = "[검색 요약 — 원문 못 읽음] 닐슨 노먼 그룹 「Data Tables」, A List Apart 의 줄무늬 시험(Jessica Enders) · 표 글자 글. 누리집이 이 환경에서 열리지 않았다."
SCOPE = "[확인 범위] 견본 표의 이름 · 숫자는 모두 가상이다. 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."


def panel(p, when, avoid, say):
    x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나", fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때", fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말", fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4),
            T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]



def tbl(p, x, y, cols, head, rows, rh=46, vl=False, zebra=False, box=False, fs=24, hl=None, hfill=PALE, total=False, mark=None, **kw):
    """표 견본 — cols=[(너비, 맞춤)], mark={(줄, 열): 색}"""
    o = dict(anim="fade"); o.update(kw); els = []; w = sum(c[0] for c in cols); n = len(rows)
    els.append(S(p, x, y, w, rh, hfill, shape="rect", radius=0, **o))
    for r in range(n):
        yy = y + (r + 1) * rh
        if zebra and r % 2: els.append(S(p, x, yy, w, rh, "#F3F5FA", shape="rect", radius=0, **o))
        if hl == r: els.append(S(p, x, yy, w, rh, "#FFF3EA", shape="rect", radius=0, **o))
        els.append(S(p, x, yy + rh - 1, w, 2, NAVY if total and r == n - 2 else GRY2, shape="rect", radius=0, **o))
    if vl:
        cx = x
        for c in [0] + [c[0] for c in cols]: cx += c; els.append(S(p, cx, y, 2, rh * (n + 1), GRY, shape="rect", radius=0, **o))
        els += [S(p, x, y + k * rh, w, 2, GRY, shape="rect", radius=0, **o) for k in range(n + 2)]
    for r, row in enumerate([head] + rows):
        cx = x
        for c, ((cw, al), v) in enumerate(zip(cols, row)):
            col = (mark or {}).get((r - 1, c)) or (MUT if r == 0 else INK)
            if v != "": els.append(T(p, cx + 10, y + r * rh, cw - 20, rh, v, fs=fs, color=col, weight=800 if r == 0 or (total and r == n) or (mark and (r - 1, c) in mark) else 600, align=al, valign="middle", lh=1.05, **o))
            cx += cw
    return els


def badge(p, x, y, w, t, c, bg, **kw):
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 36, t, fs=24, color=c, weight=800, align="center", valign="middle", fill=bg, radius=8, pad=0, lh=1.0, **o)


RW = [("드론 실무", "24", "23", "95.8"), ("지휘훈련", "120", "114", "95.0"), ("심폐소생술", "1,080", "1,026", "95.0"), ("생존수영", "36", "27", "75.0")]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 028 · UI · UX · 2026. 12. 26.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 860, 380, "표는<br>읽는 길을<br>먼저 냅니다", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 860, 100, "명단과 현황표 —<br>찾고, 견주고, 처리하기 쉬운 표의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5),
           S(p, 1020, 270, 790, 500, WHITE, radius=20, anim="rise", dur=0.7, delay=0.6)]
    els += tbl(p, 1050, 300, [(270, "left"), (150, "right"), (150, "right"), (160, "right")], ["과정", "인원(명)", "수료(명)", "수료율(%)"], [list(r) for r in RW] + [["합계", "1,260", "1,190", "94.4"]], rh=72, fs=27, total=True, mark={(3, 3): ORG}, delay=0.9)
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고 (표의 숫자는 가상)", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 6회차. 갈래 U4 「현황판과 표」 첫 회. 교육생 명단 · 실적표 · 예산표처럼 가장 자주 만드는 표를 다룬다.\n[앞 회차와 다른 점] 003 · 007 · 013 은 그래프였고, 012 는 숫자 맞춤을 낱말로만 다뤘다.\n"
        "[숫자 — 가상] 24+120+1,080+36 = 1,260 / 23+114+1,026+27 = 1,190 / 1,190 ÷ 1,260 = 94.4%.\n" + SRC + "\n" + SUM + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 표에서 사람이 하는 일") + [D.H1(p, "표는 찾고, 견주고, 처리하려고 봅니다")]
    cols = [("한 줄 찾기", "찾는다", "내가 볼 줄은 어디인가", ["첫 열은 알아보는 이름", "머리줄은 늘 보이게", "처음 순서에 까닭을"], NAVY),
            ("위아래 비교", "견준다", "어느 것이 크고 작은가", ["숫자는 오른쪽 맞춤", "열은 꼭 필요한 만큼", "선은 가로로만"], NAVY),
            ("다음 할 일", "처리한다", "무엇을 해야 하나", ["빈 칸은 뜻을 적기", "상태는 한 줄에 하나", "색은 할 일이 있는 곳만"], ORG)]
    for k, (t, key, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                D.tag(p, x + 28, 266, 190, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 497, 90, key, fs=60, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 424, 497, 50, d, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 430, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "이 표로 무엇을 할지 모르면 열이 자꾸 늘어납니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 표를 만들기 전에 ‘보는 사람이 이 표로 무엇을 하나’를 셋 가운데서 고른다.\n[클릭] 1 세 가지 일, 2 기준 셋씩, 3 결론 띠.\n"
        "[사실 — KRDS 표 원문] 표는 많은 정보를 빠르게 확인하고 비교하도록 돕는 형식이다.\n[검색 요약] 닐슨 노먼 그룹은 표에서 하는 일을 넷(조건에 맞는 것 찾기 · 견주기 · 한 줄 보기/고치기 · 처리하기)으로 본다고 전해진다(2차 글에서 확인).\n[우리 판단] 뒤의 둘을 ‘처리한다’로 묶어 셋으로 줄였다. 결론 띠도 우리 말이다.\n" + SRC + "\n" + SUM)


@D.add
def fit(n, N):
    p = "ft"; els = D.chrome(n, N, "만들기 전 — 표가 맞는가") + [D.H1(p, "줄마다 같은 것을 물을 때만 표로 만듭니다")]
    rows = [("같은 항목을 여럿에 대해", "표", "과정별 인원 · 수료 · 수료율", True), ("누르면 할 일이 있는 목록", "목록", "신청 건마다 [승인] · [자세히]", False), ("줄마다 내용이 제각각", "카드", "과정 소개 — 있는 정보가 서로 다름", False),
            ("크기 차이가 하고 싶은 말", "그래프", "‘생존수영만 낮다’를 보일 때", False), ("차례나 설명", "번호 목록 · 문단", "접수 절차, 준비물 안내", False), ("자리를 맞추려고", "표를 쓰지 않음", "사진과 글을 나란히 놓기", False)]
    for k, (q, a, d, on) in enumerate(rows):
        y = 240 + k * 106; dl = round(k * 0.07, 2); o = dict(step=1, anim="fade", delay=dl)
        els += [S(p, 110, y, 1700, 96, WHITE, radius=12, stroke=ORG if on else LINE, sw=3 if on else 2, step=1, anim="rise", dur=0.45, delay=dl), T(p, 140, y, 520, 96, q, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, **o),
                L(p, 680, y + 18, 70, 0, stroke=ORG, sw=5, step=2, anim="wipe", dur=0.3, delay=dl),
                T(p, 780, y, 330, 96, a, fs=32, color=ORG if on else NAVY, weight=900, valign="middle", lh=1.2, step=2, anim="fade", delay=dl), T(p, 1130, y, 660, 96, d, fs=27, color=INK, weight=600, valign="middle", lh=1.25, step=2, anim="fade", delay=dl)]
    els += D.band(p, "칸을 채울 말이 줄마다 다르면 표가 아니라 카드입니다", 3)
    return D.slide("fit", els, D.light_bg(n),
        "[말할 내용] 가장 먼저 할 일은 표를 예쁘게 하는 것이 아니라 표가 맞는지 보는 것이다.\n[클릭] 1 하려는 일, 2 맞는 모양, 3 결론 띠.\n[Claude 에게 시킬 말] 이 자료를 표 · 목록 · 카드 · 그래프 가운데 무엇으로 보일지 먼저 고르고, 까닭을 한 줄로 적은 뒤 만들어 줘.\n"
        "[사실 — KRDS 표 원문] 맞는 때: 통계처럼 표 형식 자료, 여러 항목을 비슷한 구조로 보일 때. 맞지 않는 때: 목록 · 문단이 더 맞을 때, 복잡한 관계(차트가 직관적), 자리 배치가 목적일 때, 구조가 제각각일 때(카드), 복잡한 상호작용이 필요할 때(구조화 목록).\n[사실 — Apple Lists and tables 원문] 크기가 제각각이거나 그림이 많으면 다른 모양을 고려한다.\n[우리 판단] 오른쪽 예시와 결론 띠.\n" + SRC)


@D.add
def align(n, N):
    p = "al"; els = D.chrome(n, N, "견주기 1 — 맞춤") + [D.H1(p, "글자는 왼쪽, 숫자는 오른쪽에 맞춥니다")]
    els += mock(p, "견본 — 과정별 실적(가상)"); C = [(260, "center"), (180, "center"), (180, "center"), (180, "center")]; H = ["과정", "인원", "수료", "수료율"]
    els.append(T(p, 140, 300, 800, 38, "× 모두 가운데 — 어느 수가 큰지 읽어야 안다", fs=24, color=RED, weight=800, lh=1.2, anim="fade"))
    els += tbl(p, 140, 342, C, H, [["드론 실무", "24명", "23명", "95.8%"], ["지휘훈련", "120명", "114명", "95%"], ["심폐소생술", "1080명", "1026명", "95%"], ["생존수영", "36명", "27명", "75%"]], rh=46)
    els.append(T(p, 140, 588, 800, 38, "○ 자릿수가 서면 길이만 봐도 안다", fs=24, color=GRN, weight=800, lh=1.2, step=1, anim="fade"))
    els += tbl(p, 140, 630, [(260, "left"), (180, "right"), (180, "right"), (180, "right")], ["과정", "인원(명)", "수료(명)", "수료율(%)"], [list(r) for r in RW], rh=46, step=1, delay=0.1)
    els += panel(p, "세는 숫자(인원 · 금액 · 비율)는 오른쪽. 이름과, 숫자로 된 이름(날짜 · 전화번호 · 우편번호)은 왼쪽.",
                 "모두 가운데 맞춤. 같은 열에서 95% 와 95.8% 섞기. 칸마다 되풀이한 단위.",
                 "숫자 열은 머리글까지 오른쪽 맞춤, 천 단위 쉼표, 소수 자릿수는 열마다 같게. 단위는 머리글에 한 번만.")
    els += D.band(p, "숫자의 끝이 맞으면 자릿수가 막대그래프처럼 보입니다", 3)
    return D.slide("align", els, D.light_bg(n),
        "[말할 내용] 아래 표는 숫자를 읽지 않아도 심폐소생술이 가장 크다는 것이 보인다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 표 원문] 개수 · 퍼센트 · 용량 같은 양적 숫자는 오른쪽으로 맞춘다. 글자와, 구분하려고 쓰는 숫자(날짜 · 우편번호 · 전화번호 등)는 왼쪽으로 맞춘다.\n[검색 요약] A List Apart 표 글자 글: 오른쪽 맞춤은 소수 자릿수가 같아야 제대로 견줄 수 있다. 머리글 맞춤은 그 열을 따른다.\n"
        "[알아 둘 것] 맞춤이 읽는 정확도를 높인다는 시험 결과는 찾지 못했다 — 안내서의 권고다.\n[우리 판단] 단위를 머리글로 올리기(KRDS 는 단위 기호를 셀에 함께 두는 예도 든다), 결론 띠.\n[숫자] 23÷24=95.8, 114÷120=95.0, 1,026÷1,080=95.0, 27÷36=75.0.\n" + SRC + "\n" + SUM)


@D.add
def first(n, N):
    p = "fi"; els = D.chrome(n, N, "찾기 1 — 첫 열") + [D.H1(p, "첫 열에는 사람이 알아보는 이름을 둡니다")]
    els += mock(p, "견본 — 교육생 명단(가상)")
    els.append(T(p, 140, 300, 800, 38, "× 번호가 먼저 — 찾으려면 셋째 열까지 간다", fs=24, color=RED, weight=800, lh=1.2, anim="fade"))
    els += tbl(p, 140, 342, [(260, "left"), (180, "left"), (160, "left"), (200, "left")], ["관리번호", "접수일", "이름", "소속"], [["2027-0312-004", "3. 2.", "김OO", "지휘역량팀"], ["2027-0312-011", "3. 2.", "박OO", "계양소방서"], ["2027-0312-007", "3. 3.", "이OO", "부평소방서"]], rh=52, mark={(1, 2): RED})
    els.append(T(p, 140, 588, 800, 38, "○ 이름이 먼저 — 첫 열만 훑으면 된다", fs=24, color=GRN, weight=800, lh=1.2, step=1, anim="fade"))
    els += tbl(p, 140, 630, [(160, "left"), (200, "left"), (180, "left"), (260, "left")], ["이름", "소속", "접수일", "관리번호"], [["김OO", "지휘역량팀", "3. 2.", "2027-0312-004"], ["박OO", "계양소방서", "3. 2.", "2027-0312-011"], ["이OO", "부평소방서", "3. 3.", "2027-0312-007"]], rh=52, hl=1, mark={(1, 0): ORG}, step=1, delay=0.1)
    els += panel(p, "명단은 이름, 실적은 과정, 예산은 사업 이름이 첫 열. 이름이 같을 수 있으면 둘째 열에 소속을 둔다.",
                 "연번 · 관리번호 · 접수일이 앞을 차지하기. 중요한 열을 오른쪽 끝에 두기.",
                 "첫 열은 사람이 부르는 이름으로, 관리번호는 맨 뒤로. 같은 이름을 가를 소속은 바로 옆에 둬 줘.")
    els += D.band(p, "사람은 번호로 찾지 않고 이름으로 찾습니다", 3)
    return D.slide("first", els, D.light_bg(n),
        "[말할 내용] ‘박OO 어디 있나’를 두 표에서 찾아보게 한다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] 닐슨 노먼 그룹: 첫 열은 자동으로 붙은 번호가 아니라 사람이 읽고 알아보는 이름이어야 한다.\n[사실 — KRDS 목록 원문] 사람은 목록의 왼쪽 위에 먼저 눈을 두므로 중요한 내용을 왼쪽 위에 둔다.\n"
        "[예외 — 우리 판단] 결재 문서의 연번처럼 기관 양식이 정한 것은 양식을 따른다. 전화로 관리번호를 불러 찾는 업무라면 번호가 이름 구실을 한다.\n[우리 판단] 견본, ‘소속은 바로 옆’, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def columns(n, N):
    p = "cl"; els = D.chrome(n, N, "견주기 2 — 열의 수") + [D.H1(p, "열은 줄이고, 못 줄이면 세워 봅니다")]
    els += [D.card(p, 110, 240, 1700, 250, anim="fade", dur=0.4), T(p, 136, 254, 1500, 38, "× 아홉 열 — 견줄 숫자가 흩어져 있다", fs=24, color=RED, weight=800, lh=1.2, anim="fade")]
    els += tbl(p, 136, 300, [(110, "left"), (210, "left"), (190, "left"), (190, "left"), (180, "right"), (180, "right"), (170, "right"), (40, "left"), (180, "left"), (178, "left")], ["연번", "과정", "시작", "끝", "인원", "수료", "수료율", "", "담당", "비고"],
               [["1", "드론 실무", "3. 8.", "3. 12.", "24", "23", "95.8", "", "미정", "–"], ["2", "생존수영", "7. 5.", "7. 6.", "36", "27", "75.0", "", "미정", "–"]], rh=56)
    cs = [("덜어 내기", "안 견주는 열은 뺀다", [["과정", "인원", "수료율"], ["드론 실무", "24", "95.8"], ["생존수영", "36", "75.0"]], [(210, "left"), (130, "right"), (155, "right")]),
          ("합치기", "늘 같이 읽는 둘은 한 열로", [["과정", "기간"], ["드론 실무", "3. 8. ~ 12."], ["생존수영", "7. 5. ~ 6."]], [(230, "left"), (265, "left")]),
          ("세우기", "항목이 많고 대상이 적으면", [["항목", "드론 실무", "생존수영"], ["인원", "24", "36"], ["수료", "23", "27"]], [(135, "left"), (180, "right"), (180, "right")])]
    for k, (h, d, r, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 510, 553, 360, step=1, anim="rise", dur=0.5, delay=dl), T(p, x + 28, 526, 500, 54, h, fs=36, color=ORG, weight=900, lh=1.2, step=1, anim="fade", delay=dl), T(p, x + 28, 584, 500, 44, d, fs=27, color=NAVY, weight=700, lh=1.3, step=1, anim="fade", delay=dl)]
        els += tbl(p, x + 28, 650, c, r[0], r[1:], rh=62, fs=26, step=2, delay=dl)
    els += D.band(p, "뺀 열은 사라지는 것이 아니라 눌러서 보는 자리로 갑니다", 3)
    return D.slide("columns", els, D.light_bg(n),
        "[말할 내용] 아홉 열 가운데 이 표로 견주는 것은 인원과 수료율 둘이다.\n[클릭] 1 세 가지 방법, 2 고친 표, 3 결론 띠.\n[언제] 열이 많아 옆으로 밀거나 글씨를 줄이고 싶어질 때. [피할 때] 글씨를 줄여 억지로 넣기.\n[Claude 에게 시킬 말] 이 표로 견줄 것은 인원과 수료율이야. 안 견주는 열은 빼서 자세히 보기로 옮기고, 시작 · 끝은 기간 한 열로 합쳐 줘.\n"
        "[사실 — KRDS 표 원문] 가로보다 세로로 읽는 것이 쉬우므로 열을 최소로 한다. 덜 중요한 열을 빼거나 행과 열을 바꾸는 방법을 쓴다. 칸의 글은 되도록 3줄을 넘기지 않는다.\n[사실 — Apple 원문] 줄의 글은 짧게, 긴 내용은 고르면 자세히 보여 주는 방법을 고려한다.\n[우리 판단] 세 방법의 이름, ‘합치기’, 결론 띠. 결재 문서처럼 눌러 볼 수 없는 표는 뺀 열을 붙임으로 보낸다.\n" + SRC)


@D.add
def lines(n, N):
    p = "ln"; els = D.chrome(n, N, "견주기 3 — 선과 줄무늬") + [D.H1(p, "세로선은 지우고, 가로선만 옅게 남깁니다")]
    els += mock(p, "견본 — 같은 표, 선만 다르다(가상)"); C = [(260, "left"), (180, "right"), (180, "right"), (180, "right")]; H = ["과정", "인원(명)", "수료(명)", "수료율(%)"]
    els.append(T(p, 140, 300, 800, 38, "× 칸마다 상자 — 선이 숫자보다 먼저 보인다", fs=24, color=RED, weight=800, lh=1.2, anim="fade"))
    els += tbl(p, 140, 342, C, H, [list(r) for r in RW], rh=46, vl=True)
    els.append(T(p, 140, 588, 800, 38, "○ 가로로만 — 눈이 줄을 따라간다", fs=24, color=GRN, weight=800, lh=1.2, step=1, anim="fade"))
    els += tbl(p, 140, 630, C, H, [list(r) for r in RW], rh=46, step=1, delay=0.1)
    els += panel(p, "숫자를 견주는 모든 표. 열 사이는 선 대신 여백으로 가르고, 머리줄은 옅은 바탕, 합계 줄 위만 진한 선.",
                 "진한 선 · 겹선 · 칸마다 다른 색. 줄무늬는 줄이 길 때만 옅게 — 효과가 시험마다 달랐다.",
                 "세로선은 모두 빼고 가로선은 옅은 회색 1줄로. 합계 줄 위에만 진한 선. 열 사이는 여백으로 갈라 줘.")
    els += D.band(p, "선을 지워도 표가 읽히면 그 선은 없어도 되는 선입니다", 3)
    return D.slide("lines", els, D.light_bg(n),
        "[말할 내용] 두 표의 숫자는 같다. 위 표에서는 상자가 먼저 보인다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 표 원문] 열 구분선은 복잡해 보이게 하므로 꼭 필요한 때가 아니면 쓰지 않는다. 행과 행 사이는 디바이더(가로선)로 나눈다.\n[사실 — Apple 원문] 줄마다 바탕을 번갈아 두는 표 모양은 큰 표를 쓰기 쉽게 돕는다.\n"
        "[검색 요약 — 갈리는 결과] Jessica Enders 의 첫 시험은 줄무늬가 정확도 · 빠르기를 한결같이 높인다는 증거를 찾지 못했고, 다음 시험은 물음 여덟 가운데 셋에서 정확도가 나아졌다. 닐슨 노먼 그룹은 옅은 선과 줄무늬가 훑기를 돕는다고 본다.\n"
        "[예외 — 우리 판단] 결재 문서의 표는 기관 양식의 선을 따른다. 합계 위 진한 선, 결론 띠도 우리 판단이다.\n" + SRC + "\n" + SUM)


@D.add
def empty(n, N):
    p = "ep"; els = D.chrome(n, N, "처리하기 1 — 빈 칸") + [D.H1(p, "빈 칸은 비워 두지 않고 뜻을 적습니다")]
    els += [D.card(p, 110, 240, 620, 630, anim="fade", dur=0.4), T(p, 136, 254, 560, 38, "× 빈 칸 넷 — 까닭이 다 다르다", fs=24, color=RED, weight=800, lh=1.2, anim="fade")]
    els += tbl(p, 136, 310, [(300, "left"), (268, "right")], ["과정", "수료(명)"], [["드론 실무", ""], ["지휘훈련", ""], ["심폐소생술", ""], ["생존수영", ""]], rh=104, fs=30)
    for k, (v, h, d, c) in enumerate([("0", "정말로 없음", "세어 보니 한 명도 없었다", NAVY), ("–", "해당 없음", "이 과정은 수료를 따지지 않는다", NAVY), ("교육 전", "아직", "시작하면 숫자가 들어온다", NAVY), ("확인 필요", "모름", "자료를 받지 못했다 — 할 일", ORG)]):
        y = 240 + k * 160; dl = round(k * 0.1, 2)
        els += [S(p, 770, y, 1040, 150, WHITE, radius=14, stroke=ORG if c == ORG else LINE, sw=3 if c == ORG else 2, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, 796, y + 28, 250, 94, v, fs=44 if len(v) < 3 else 38, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl),
                T(p, 1080, y + 24, 700, 50, h, fs=34, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl), T(p, 1080, y + 82, 700, 46, d, fs=27, color=INK, weight=600, lh=1.3, step=2, anim="fade", delay=dl)]
    els += D.band(p, "0 과 빈 칸을 섞으면 합계와 평균이 틀립니다", 3)
    return D.slide("empty", els, D.light_bg(n),
        "[말할 내용] 왼쪽 빈 칸 넷은 겉모습이 같지만 까닭이 다르다. 그대로 두면 받는 사람이 전화로 묻는다.\n[클릭] 1 네 표시, 2 뜻, 3 결론 띠.\n[언제] 빈 칸이 하나라도 있는 표. [피할 때] 모르는 것을 0 으로 채우기.\n[Claude 에게 시킬 말] 빈 칸을 0 · – · 교육 전 · 확인 필요 가운데 하나로 채우고, ‘확인 필요’는 따로 모아 목록으로 줘. 모르는 숫자를 지어내지 마. ‘–’와 ‘확인 필요’는 평균에서 빼 줘.\n"
        "[사실 — KRDS 표 원문] 값이 없으면 칸을 비우지 말고 대시(-)를 넣어 이용할 정보가 없음을 알린다. 구조화 목록도 빠진 정보 자리에 대시를 둔다.\n[우리 판단] KRDS 의 대시 하나를 네 뜻으로 나눈 것(우리 보고 규칙의 ‘확인 필요’ 표시와 맞춤), 결론 띠. 표 아래에 ‘– 해당 없음’처럼 뜻을 한 줄 적으면 더 확실하다.\n[예] 평균: 24 · 0 · 36 의 평균은 20, 0 이 사실은 ‘모름’이면 두 값의 평균 30.\n" + SRC)


@D.add
def sticky(n, N):
    p = "sk"; els = D.chrome(n, N, "찾기 2 — 고정") + [D.H1(p, "내려가도 머리줄과 첫 열은 남깁니다")]
    els += mock(p, "견본 — 명단을 40째 줄까지 내렸다(가상)"); C = [(170, "left"), (230, "left"), (200, "right"), (200, "right")]
    R = [["정OO", "계양소방서", "88", "91"], ["최OO", "부평소방서", "92", "79"], ["한OO", "서부소방서", "85", "90"], ["홍OO", "지휘역량팀", "90", "87"]]
    els.append(T(p, 140, 300, 800, 38, "× 머리줄이 올라가 버렸다 — 88은 무슨 점수?", fs=24, color=RED, weight=800, lh=1.2, anim="fade"))
    els += tbl(p, 140, 342, C, ["장OO", "남동소방서", "81", "84"], R, rh=46, hfill=WHITE, mark={(-1, c): INK for c in range(4)})
    els.append(T(p, 140, 588, 800, 38, "○ 머리줄이 따라온다", fs=24, color=GRN, weight=800, lh=1.2, step=1, anim="fade"))
    els += tbl(p, 140, 630, C, ["이름", "소속", "이론(점)", "실기(점)"], R, rh=46, step=1, delay=0.1) + [S(p, 140, 674, 800, 4, ORG, shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=0.3), S(p, 306, 630, 4, 230, ORG, shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=0.4)]
    els += panel(p, "한 화면을 넘는 표. 아래로 길면 머리줄, 옆으로 넓으면 첫 열을 고정한다. 인쇄물은 쪽마다 머리줄을 되풀이한다.",
                 "작은 창 안의 표를 또 밀게 하기. 고정한 줄이 화면을 반 넘게 차지하기(휴대폰).",
                 "표를 아래로 내려도 머리줄이 남고, 옆으로 밀어도 첫 열이 남게 해 줘. 인쇄하면 쪽마다 머리줄이 나오게.")
    els += D.band(p, "머리줄이 안 보이면 숫자는 뜻을 잃습니다", 3)
    return D.slide("sticky", els, D.light_bg(n),
        "[말할 내용] 위 표의 88 이 이론인지 실기인지 알려면 맨 위까지 다시 올라가야 한다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠. 주황 선은 고정된 자리를 보이려고 그은 것이다.\n"
        "[검색 요약] 닐슨 노먼 그룹: 머리줄과 첫 열을 고정하면 훑고 견줄 때 자리를 잃지 않는다. 표가 화면보다 클 때 권한다.\n[사실 — KRDS 표 원문] 가로로 밀 때도 제목 칸을 왼쪽에 고정하면 살펴보기 쉽다. 아코디언 · 모달처럼 좁아 데이터가 잘리는 자리에는 표를 쓰지 않는다.\n"
        "[따라 하기 — 엑셀] 보기 → 틀 고정 → 틀 고정. 인쇄는 페이지 레이아웃 → 인쇄 제목 → 반복할 행. [한글] 표/셀 속성 → 표 → 제목 줄 자동 반복. (프로그램 판에 따라 메뉴 이름이 다를 수 있음 — 이번에 화면으로 확인하지 못함, 확인 필요)\n[우리 판단] ‘화면 반’ 기준, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "찾기 3 — 순서") + [D.H1(p, "처음 보이는 순서에 하고 싶은 말을 담습니다")]
    cs = [("찾게 하려면", "가나다순", "이름 ▲", [["김OO", "92"], ["박OO", "75"], ["이OO", "88"]], None, "명단 · 연락처"), ("견주게 하려면", "큰 순서", "점수 ▼", [["김OO", "92"], ["이OO", "88"], ["박OO", "75"]], None, "실적 · 예산"), ("처리하게 하려면", "급한 순서", "마감 ▲", [["박OO", "오늘"], ["김OO", "3일 뒤"], ["이OO", "7일 뒤"]], 0, "확인할 일 · 기한")]
    for k, (h, key, srt, rows, hl, ex) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2); c = ORG if k == 2 else NAVY; hd = ["이름 ▲", "점수"] if k == 0 else ["이름", srt]
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if k == 2 else {})), D.tag(p, x + 28, 264, 250, h, fill=c, step=1, anim="fade", delay=dl),
                T(p, x + 28, 322, 497, 80, key, fs=54, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl)]
        els += tbl(p, x + 28, 430, [(250, "left"), (247, "right")], hd, rows, rh=76, fs=30, hl=hl, mark={(-1, 0 if k == 0 else 1): ORG}, step=2, delay=dl)
        els.append(T(p, x + 28, 768, 497, 74, ex, fs=29, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.2, step=2, anim="fade", delay=dl))
    els += D.band(p, "입력한 순서는 만든 사람의 순서일 뿐입니다", 3)
    return D.slide("order", els, D.light_bg(n),
        "[말할 내용] 같은 세 사람도 순서가 바뀌면 다른 말을 한다.\n[클릭] 1 세 순서, 2 견본과 쓰는 곳, 3 결론 띠.\n[언제] 모든 표의 첫 상태. [피할 때] 지금 무엇으로 줄 세웠는지 표시하지 않기.\n[Claude 에게 시킬 말] 처음에는 마감이 가까운 순서로 보여 주고, 머리글을 누르면 그 열로 정렬되게 해 줘. 지금 기준인 열에 ▲▼를 붙여 줘.\n"
        "[사실 — KRDS 표 원문] 자료가 많으면 논리적인 순서로 정렬하거나 정렬 · 검색 · 거르기를 준다. 머리글에 정렬 단추가 있으면 처음에는 첫째 열 기준으로 정렬된 상태다.\n[사실 — Apple 원문] 쓸모가 있으면 머리글을 눌러 정렬하고, 다시 누르면 거꾸로 정렬한다(맥).\n"
        "[우리 판단] 하는 일에 따라 첫 순서를 고르기 — KRDS 의 ‘첫째 열 기준’과 다를 수 있어, 그때는 기준 열에 표시를 꼭 붙인다. 결론 띠.\n[덧붙임] 거르기 · 검색 칸은 U11 갈래에서 따로 다룬다.\n" + SRC)


@D.add
def status(n, N):
    p = "ss"; els = D.chrome(n, N, "처리하기 2 — 상태") + [D.H1(p, "색은 할 일이 있는 줄에만 씁니다")]
    els += mock(p, "견본 — 장비 점검 현황(가상)")
    C = [(220, "left"), (170, "left"), (410, "left")]; R = [["드론 1호", "12. 1.", ""], ["드론 2호", "12. 1.", ""], ["배터리 묶음", "6. 3.", ""], ["조종기", "12. 1.", ""]]
    els.append(T(p, 140, 300, 800, 38, "× 줄마다 색 · 딱지 두 개씩", fs=24, color=RED, weight=800, lh=1.2, anim="fade")); els += tbl(p, 140, 342, C, ["장비", "점검일", "상태"], R, rh=46)
    for k, (a, ac, ab, b, bc, bb) in enumerate([("정상", WHITE, "#2E7D4F", "완료", WHITE, "#3D6FB4"), ("정상", WHITE, "#2E7D4F", "대여 중", WHITE, "#7A4FA3"), ("기한 지남", WHITE, "#B23A2E", "보관", WHITE, "#3D6FB4"), ("정상", WHITE, "#2E7D4F", "완료", WHITE, "#3D6FB4")]):
        els += [badge(p, 540, 393 + k * 46, 140, a, ac, ab), badge(p, 692, 393 + k * 46, 130, b, bc, bb)]
    els.append(T(p, 140, 588, 800, 38, "○ 할 일이 있는 한 줄만", fs=24, color=GRN, weight=800, lh=1.2, step=1, anim="fade")); els += tbl(p, 140, 630, C, ["장비", "점검일", "상태"], [["드론 1호", "12. 1.", "정상"], ["드론 2호", "12. 1.", "정상"], ["배터리 묶음", "6. 3.", ""], ["조종기", "12. 1.", "정상"]], rh=46, hl=2, step=1, delay=0.1)
    els.append(badge(p, 540, 773, 230, "기한 지남 · 점검", RED, PINK, step=1, delay=0.2))
    els += panel(p, "상태가 둘 이상이고 꼭 알아야 할 때. 한 줄에 딱지 하나, 늘 글자와 함께. 정상은 그냥 글자로 둔다.",
                 "색만으로 알리기. 신호등처럼 모든 줄 칠하기. 단추처럼 보이는 진한 딱지.",
                 "상태는 글자로 적고, 조치가 필요한 줄에만 색 딱지 하나. 정상은 그냥 글자로. 딱지에 할 일을 함께 적어 줘.")
    els += D.band(p, "모두 칠하면 아무것도 칠하지 않은 것과 같습니다", 3)
    return D.slide("status", els, D.light_bg(n),
        "[말할 내용] 위 표에서 할 일을 찾는 데 걸리는 시간과 아래 표를 견줘 본다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 배지 원문] 상태가 둘 이상이고 분명히 알아야 할 때 쓴다. 글은 짧게 한 줄로, 한 항목에 하나만. 색은 일반적인 뜻에 맞추되 지나치면 주의가 흩어진다. 누르는 요소로 쓰지 않고, 주조색을 배경으로 쓰지 않는다(단추로 오인).\n[사실 — KRDS 목록 원문] 강조 표시를 지나치게 쓰지 않는다.\n"
        "[우리 판단] ‘정상은 글자로만’, 딱지에 할 일을 함께 적기(짧을 때만), 색만으로 알리지 않기, 결론 띠.\n" + SRC)


@D.add
def narrow(n, N):
    p = "nr"; els = D.chrome(n, N, "좁은 화면 — 휴대폰") + [D.H1(p, "휴대폰에서는 쌓거나, 첫 열을 잡고 밉니다")]
    for k, (h, c) in enumerate([("× 그대로 줄이기", RED), ("○ 쌓기 — 단순한 표", GRN), ("○ 밀기 — 견주는 표", GRN)]):
        x = 110 + k * 573; st = 0 if k == 0 else 1; o = dict(anim="fade") if not st else dict(anim="fade", step=1, delay=round((k - 1) * 0.12, 2))
        els += [D.card(p, x, 240, 553, 500, **(dict(anim="fade") if not st else dict(anim="rise", dur=0.5, step=1, delay=o["delay"]))), T(p, x + 20, 254, 513, 44, h, fs=28, color=c, weight=900, align="center", lh=1.2, **o), S(p, x + 90, 304, 372, 420, NAVY, radius=30, **o), S(p, x + 96, 310, 360, 408, WHITE, radius=26, **o)]
    x = 110 + 96
    for r in range(9): els += [S(p, x + 16 + c * 47, 336 + r * 40, 38 if c else 44, 8, GRY if r else NAVY, shape="rect", radius=3, anim="fade") for c in range(7)]
    els.append(T(p, x + 30, 560, 300, 96, "글씨가 작아<br>읽을 수 없다", fs=28, color=RED, weight=900, align="center", valign="middle", fill=PINK, radius=10, pad=0, lh=1.3, anim="fade"))
    x = 110 + 573 + 96; o = dict(step=1, anim="fade", delay=0.1)
    for k, (a, b, c) in enumerate([("드론 실무", "24명", "95.8%"), ("생존수영", "36명", "75.0%")]):
        y = 330 + k * 190
        els += [S(p, x + 18, y, 324, 174, PALE, radius=12, **o), T(p, x + 34, y + 10, 290, 44, a, fs=27, color=NAVY, weight=900, lh=1.3, **o)]
        for j, (l, v) in enumerate([("인원", b), ("수료율", c)]): els += [T(p, x + 34, y + 62 + j * 50, 130, 42, l, fs=25, color=MUT, weight=700, lh=1.3, **o), T(p, x + 164, y + 62 + j * 50, 160, 42, v, fs=26, color=INK, weight=800, align="right", lh=1.3, **o)]
    x = 110 + 1146 + 96; o = dict(step=1, delay=0.22)
    els += tbl(p, x + 14, 340, [(150, "left"), (92, "right"), (92, "right")], ["과정", "수료", "비율"], [["드론 실무", "23", "95.8"], ["지휘훈련", "114", "95.0"], ["심폐", "1,026", "95.0"], ["생존수영", "27", "75.0"]], rh=60, **o)
    els += [S(p, x + 162, 340, 4, 300, ORG, shape="rect", radius=0, step=1, anim="wipe", dur=0.4, delay=0.4), T(p, x + 14, 658, 332, 44, "← 옆으로 밀기 →", fs=24, color=ORG, weight=800, align="center", lh=1.2, step=1, anim="fade", delay=0.4)]
    for k, t in enumerate(["숫자를 못 읽는 표는 없는 표", "제목 + 값으로 아래로 떨어뜨림", "첫 열은 남기고 나머지만 밀림"]):
        els.append(T(p, 110 + k * 573, 760, 553, 110, t, fs=29, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=0, lh=1.25, step=2, anim="rise", dur=0.4, delay=round(k * 0.08, 2)))
    els += D.band(p, "한 줄씩 읽으면 쌓고, 위아래로 견주면 밉니다", 3)
    return D.slide("narrow", els, D.light_bg(n),
        "[말할 내용] 단톡방에 올린 표를 휴대폰으로 여는 사람이 더 많다고 보고 만든다.\n[클릭] 1 두 가지 방법, 2 까닭, 3 결론 띠.\n[언제] 휴대폰에서 볼 표. [피할 때] 넓은 표를 그림으로 찍어 보내기.\n[Claude 에게 시킬 말] 휴대폰에서는 줄마다 카드로 쌓아 줘. 숫자를 위아래로 견줘야 하는 표라면 첫 열을 고정하고 옆으로 밀게 하고, 더 있다는 표시를 둬 줘.\n"
        "[사실 — KRDS 표 원문] 화면이 좁으면 단순한 표는 머리글과 값을 세로로 바꿔 놓고, 관계가 유지돼야 하거나 복잡한 표는 가로로 밀게 하되 제목 칸을 왼쪽에 고정한다.\n[우리 판단] 견본 모양, 고르는 말(‘한 줄씩 읽으면 / 견주면’), ‘더 있다는 표시’. 첫마디는 사실 확인이 아니라 만드는 태도다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "보고서 표부터 고치고, 앱의 긴 표는 점검합니다")]
    cols = [("보고서 · 한글 표", [("양식이 먼저", "선 · 연번은 기관 양식대로, 맞춤 · 단위 · 빈 칸만 고친다"), ("숫자 열", "오른쪽 맞춤 + 쉼표 + 자릿수, 단위는 표 위나 머리글에"), ("쪽이 넘어가면", "제목 줄이 다음 쪽에도 나오게 한다")], ORG),
            ("엑셀 명단", [("한 칸에 하나", "‘소방위 김OO’은 계급과 이름 두 열로 나눈다"), ("칸 합치기 금지", "합친 칸이 있으면 정렬과 거르기가 어긋난다"), ("틀 고정", "머리줄과 이름 열을 묶어 둔다")], NAVY),
            ("TAESTEP 화면", [("숫자 맞춤", "센터 화면은 오른쪽 맞춤 · 같은 폭 숫자로 이미 됨"), ("머리줄 고정", "드론 · 센터 화면 코드에서 찾지 못함 — 점검 거리"), ("휴대폰", "드론 화면의 ‘확인할 일’ 표는 카드 줄로 바뀜")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"), T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "결재 표는 양식을 지키고, 맞춤 · 단위 · 빈 칸만 바꿔도 달라집니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 양식을 바꾸자는 이야기가 아니다. 양식 안에서 바꿀 수 있는 셋부터 한다.\n[클릭] 1 보고서, 2 엑셀, 3 TAESTEP, 4 결론 띠.\n"
        "[확인한 것 — 저장소 코드, 2026-12-26] taestep/ictc.html 의 td.r · th.r = 오른쪽 맞춤 + tabular-nums(같은 폭 숫자). taestep/drone.html 의 좁은 화면 규칙에서 table.alerts 칸을 줄로 바꿔 쌓음. 두 파일에서 표 머리줄에 붙은 고정(sticky) 규칙은 찾지 못함.\n"
        "[확인 필요] 실제 명단을 넣은 화면은 열어 보지 않았다(암호화 자료). 표가 한 화면을 넘는지도 모른다. 고치는 일은 「TAESTEP 화면 정기 개선」 몫이며 이 교안은 앱을 바꾸지 않는다.\n[우리 판단] 보고서 · 엑셀 칸의 내용.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "표를 못 읽게 만드는 여섯 가지는 넣지 않습니다")]
    xs = [("모두 가운데 맞춤", "자릿수가 어긋나 크기를 모른다", "숫자는 오른쪽"), ("칸마다 두른 상자", "선이 숫자를 가린다", "가로선만 옅게"), ("뜻 모를 빈 칸", "0 인지 모름인지 묻게 된다", "‘확인 필요’처럼 뜻을 적기"),
          ("글씨 줄여 넣은 열", "아무도 끝까지 못 읽는다", "열을 빼거나 세우기"), ("줄마다 다른 색", "급한 줄이 안 보인다", "할 일 있는 줄만"), ("그림으로 찍은 표", "확대해도 흐리고 복사도 안 된다", "글자가 있는 표로")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "여섯 가지만 지워도 표가 훨씬 읽기 쉬워집니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’ 가운데 가장 흔한 여섯.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실 — KRDS 원문] 양적 숫자는 오른쪽 / 열 구분선 지양 / 빈 칸에는 대시 / 열 최소화 / 배지는 하나 · 과한 색 지양.\n[우리 판단] 까닭 문장, ‘그림으로 찍은 표’, 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "표를 시킬 때는 무엇을 견줄지부터 말합니다")]
    cs = [("새 표", "과정별 수료율을 견주는 표야. 첫 열은 과정 이름, 열은 다섯 개까지. 수료율이 낮은 순서로 놓고 맨 아래에 합계를 둬."),
          ("다듬기", "숫자 열은 머리글까지 오른쪽 맞춤, 쉼표와 소수 자릿수를 맞추고 단위는 머리글에 한 번만. 세로선은 빼고 가로선만 옅게."),
          ("빈 칸 · 상태", "빈 칸은 0 · – · 확인 필요로 나눠 채우고 숫자를 지어내지 마. 색은 조치가 필요한 줄에만, 글자와 함께 써 줘."),
          ("점검", "합계와 비율을 다시 계산해 표와 맞는지 보여 줘. 휴대폰 너비에서도 캡처해서 머리줄이 남는지, 글씨가 읽히는지 봐 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘표로 정리해 줘’만 하면 있는 자료가 모두 열이 됩니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 견줄 것을 말하면 열의 수와 순서가 함께 정해진다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다. ‘다섯 개까지’는 예시로 든 수이며 원문에 열 개수 기준은 없다.\n[함께 볼 것] 003 · 007(그래프) · 012(숫자 표기) · 027(입력 칸).\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 검색으로만 본 것을 나눕니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 표 · 구조화 목록 · 목록 · 배지 · 디스클로저 · 아코디언<br>Apple Human Interface Guidelines 「Lists and tables」", NAVY),
            ("검색 요약", "닐슨 노먼 그룹(첫 열 · 고정 · 표에서 하는 일) · A List Apart(줄무늬 시험 · 표 글자)<br>누리집이 열리지 않아 원문을 읽지 못함", "#7C8AA3"),
            ("갈리는 결과", "줄무늬 — 첫 시험은 뚜렷한 효과를 못 찾았고, 다음 시험은 물음 8개 가운데 3개에서 나아짐<br>그래서 ‘줄이 길 때만 옅게’로 적음", "#7C8AA3"),
            ("우리 판단", "견본 표 전부(이름 · 숫자는 가상) · 빈 칸의 네 가지 뜻 · 하는 일에 따른 첫 순서 ·<br>정상은 글자로만 · 13장 옮기는 법 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 26. — 실제 휴대전화에서 본 것이 아닙니다. 쓰기 전에 기기에서 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/component/component_04_11(표) · 04_01(구조화 목록) · 04_06(배지) · 04_04(디스클로저) · 04_07(아코디언) · global/global_04(목록) / developer.apple.com/design/human-interface-guidelines/lists-and-tables.\n"
        "[출처 주소 — 검색 요약] nngroup.com/articles/data-tables · alistapart.com/article/zebrastripingdoesithelp · /article/zebrastripingmoredataforthecase · /article/web-typography-tables.\n"
        "[다음에 볼 것] 거르기 · 정렬 · 검색 칸(KRDS global_10 — U11), 접고 펴기(KRDS 아코디언 · 디스클로저 — U4), 요약 숫자 칸(U4).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
