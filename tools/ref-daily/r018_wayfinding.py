#!/usr/bin/env python3
# 레퍼런스 018 · 길 찾기 부품 — 2026-12-25 (UI · UX 레퍼런스 교안 1회차 · 갈래 U1 길 찾기)
# 자료: KRDS(한국 디자인 시스템, krds.go.kr) 구성 요소 안내 — 건너뛰기 링크 · 메인 메뉴 · 브레드크럼 · 사이드 메뉴 · 콘텐츠 내 탐색 · 페이지네이션 · 탭(2026-12-25 원문 읽음).
# 빠른 열기(명령 창)는 제3자 글의 검색 요약뿐 — 화면에 「제3자 의견」으로 표시. 견본 그림은 모두 도형으로 직접 그림(남의 화면을 옮기지 않음).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("018", "레퍼런스 018 · 길 찾기 부품 — 메뉴 · 위치 표시 · 탭을 숫자 기준으로 고르기",
         "정부 디자인 시스템(KRDS)의 길 찾기 부품 일곱 가지와 빠른 열기 — 언제 쓰고 언제 피하나", "레퍼런스 018 · 길 찾기 부품")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"
KRDS = "[출처] KRDS(한국 디자인 시스템 · 행정안전부, krds.go.kr) 구성 요소 안내 — 2026-12-25 원문을 읽고 숫자 기준을 옮김(문장은 새로 씀)."
SCOPE = "[확인 범위] 숫자 기준은 KRDS 원문. 견본 그림 · 소방학교 예시 · 「시킬 말」은 이 교안에서 새로 만든 것(우리 판단). KRDS 는 정부 누리집 기준이라 우리 교안 · 보고서에 옮길 때의 풀이는 우리 판단이다."


def bars(p, x, y, w, n, gap=34, h=14, c=GRY2, **kw):
    """본문 자리 표시(회색 줄)"""
    ws = [1.0, 0.86, 0.94, 0.62, 0.9, 0.7, 0.8]
    return [S(p, x, y + i * gap, round(w * ws[i % 7]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


def panel(p, when, avoid, say):
    """오른쪽 칸 — 언제 쓰나 · 피할 때 · 시킬 말"""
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


def num(p, x, y, n, txt, w=380, **kw):
    """견본 위 숫자 기준 꼬리표"""
    o = dict(step=1, anim="pop", dur=0.4); o.update(kw)
    return [T(p, x, y, 76, 56, n, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, **o),
            T(p, x + 88, y, w, 56, txt, fs=25, color=NAVY, weight=800, valign="middle", lh=1.2, **o)]


# ------------------------------------------------------------------ 1 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 018 · UI · UX · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "지금 어디인지<br>다음은 어디인지<br>화면이 말하게", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1000, 100, "메뉴 · 위치 표시 · 탭 · 쪽 번호 — 길 찾기 부품 일곱 가지를<br>정부 디자인 시스템(KRDS)의 숫자 기준으로 고르는 법", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    # 오른쪽: 길 그림 — 홈 › 교육 › 드론 › 지금 여기
    stops = ["홈", "교육", "드론", "지금 여기"]
    for k, s in enumerate(stops):
        y = 270 + k * 150; last = k == 3
        els += [S(p, 1290, y, 44, 44, ORG if last else "#34496E", shape="round", radius=22, anim="pop", dur=0.4, delay=round(0.7 + k * 0.2, 2)),
                T(p, 1356, y - 6, 420, 56, s, fs=40 if last else 32, color=WHITE if last else "#C9D3E3", weight=900 if last else 600, valign="middle", lh=1.1, anim="fade", delay=round(0.8 + k * 0.2, 2))]
        if k < 3:
            els.append(S(p, 1309, y + 52, 6, 90, "#34496E", shape="rect", radius=3, anim="wipe", dur=0.4, delay=round(0.8 + k * 0.2, 2)))
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 1회차. 갈래 U1 「길 찾기」.\n[이 교안] 화면에서 길을 잃지 않게 하는 부품(메뉴 · 브레드크럼 · 사이드 메뉴 · 탭 · 콘텐츠 내 탐색 · 페이지네이션 · 건너뛰기 링크)과 빠른 열기(명령 창)를 「언제 쓰고 언제 피하나」로 정리했다.\n"
        "[앞 회차와 다른 점] 004 는 슬라이드에서 메뉴가 이어져 보이게 넘기는 「움직임」이었다. 이 교안은 부품을 고르는 「기준」이다.\n" + KRDS + "\n" + SCOPE, tr="fade")


# ------------------------------------------------------------------ 2 한 장 요약
@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 길 찾기 부품과 숫자 기준") + [D.H1(p, "길 찾기 부품은 일곱 가지, 부품마다 숫자 기준이 있습니다")]
    rows = [("3", "단계까지", "메인 메뉴", "그보다 깊으면 구조를 다시 짠다"),
            ("4", "칸까지", "브레드크럼", "홈 포함 · 5단계부터는 … 로 접는다"),
            ("5", "화면부터", "사이드 메뉴", "한 메뉴 아래 화면이 5개 이상일 때"),
            ("6", "개까지", "탭", "넘으면 좌우 넘김 단추를 붙인다"),
            ("3", "구역부터", "콘텐츠 내 탐색", "긴 글 안의 차례(화면 3배 이상)"),
            ("20", "건부터", "페이지네이션", "쪽 칸은 11개(좁으면 7개)까지"),
            ("1", "개면 충분", "건너뛰기 링크", "많아도 3개 · 첫째는 본문으로")]
    for k, (nn, u, name, d) in enumerate(rows):
        r, c = divmod(k, 4); x = 110 + c * 430; y = 250 + r * 310; hot = k in (0, 1)
        dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 410, 290, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if hot else {})),
                T(p, x + 24, y + 16, 170, 110, nn, fs=88, color=ORG if hot else NAVY, weight=900, lh=1.15, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24 + (150 if len(nn) > 1 else 84), y + 66, 220, 44, u, fs=28, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 134, 362, 46, name, fs=32, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 186, 362, 84, d, fs=25, color=INK, weight=500, lh=1.35, step=1, anim="fade", delay=dl + 0.2)]
    x, y = 110 + 3 * 430, 560
    els += [S(p, x, y, 410, 290, NAVY, radius=18, step=2, anim="rise", dur=0.5),
            T(p, x + 24, y + 22, 362, 46, "여기에 하나 더", fs=26, color="#FFB37A", weight=800, lh=1.2, step=2, anim="fade", delay=0.1),
            T(p, x + 24, y + 76, 362, 100, "빠른 열기<br>(명령 창)", fs=38, color=WHITE, weight=900, lh=1.25, step=2, anim="fade", delay=0.15),
            T(p, x + 24, y + 190, 362, 84, "Ctrl K 로 이름을 쳐서 간다<br>— 제3자 의견(검색 요약)", fs=25, color="#C9D3E3", weight=500, lh=1.35, step=2, anim="fade", delay=0.2)]
    els += D.band(p, "부품을 느낌으로 고르지 않습니다 — 화면 수와 깊이를 세면 답이 나옵니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 길 찾기 부품은 ‘있어 보여서’ 넣는 것이 아니다. KRDS 는 부품마다 쓸 때 · 피할 때를 숫자로 적어 두었다.\n[클릭] 1 부품 일곱 칸, 2 빠른 열기, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 메인 메뉴 최대 3단계. 브레드크럼은 홈 포함 4개 링크까지, 5단계 이상이면 홈 뒤를 말줄임으로. 사이드 메뉴는 화면 5개 미만 · 2단계 이하 구조에는 쓰지 않고 최대 2단계. 탭 6개 초과면 넘김 단추. 콘텐츠 내 탐색은 3구역 이상 또는 화면 높이 3배 이상. 페이지네이션은 목록이 화면 높이 2배 또는 20건을 넘을 때, 칸은 말줄임 포함 11개(좁은 화면 7개)까지. 건너뛰기 링크는 보통 1개, 최대 3개.\n"
        "[제3자 의견] 빠른 열기(명령 창)는 KRDS 에 없다. 서비스 제작사 글의 검색 요약으로만 확인했다(11장).\n" + KRDS + "\n" + SCOPE)


# ------------------------------------------------------------------ 3 지금 위치
@D.add
def here(n, N):
    p = "hr"; els = D.chrome(n, N, "원칙 — 지금 위치를 화면이 말하게") + [D.H1(p, "지금 위치는 세 군데가 같은 말로 알려 줍니다")]
    els.append(D.card(p, 110, 240, 1700, 630, anim="fade", dur=0.4))
    # 견본 화면
    els += [S(p, 150, 280, 1100, 72, NAVY, shape="rect", radius=10, anim="fade")]
    for k, m in enumerate(["홈", "교육 과정", "드론", "지휘훈련", "자료실"]):
        on = k == 2
        els.append(T(p, 180 + k * 200, 280, 180, 72, m, fs=26, color=WHITE if on else "#C9D3E3", weight=900 if on else 500, align="center", valign="middle", lh=1.0, anim="fade"))
    els += [S(p, 600, 342, 140, 8, ORG, shape="rect", radius=4, step=1, anim="wipe", dur=0.5),
            T(p, 150, 380, 1100, 44, '홈 &nbsp;›&nbsp; 드론 &nbsp;›&nbsp; <b style="color:#0B1B33">실무교육 과정</b>', fs=25, color=MUT, weight=600, valign="middle", lh=1.2, step=2, anim="fade"),
            T(p, 150, 440, 1100, 80, "실무교육 과정", fs=52, color=NAVY, weight=900, lh=1.2, step=3, anim="fade")]
    els += bars(p, 150, 550, 1060, 7, gap=40, h=16, anim="fade")
    # 오른쪽 풀이
    pts = [("1", "메뉴의 표시", "지금 묶음에 굵은 글 + 색 줄.<br>색만 바꾸지 않는다"),
           ("2", "브레드크럼", "여기까지 온 길. 마지막 칸이<br>지금 화면"),
           ("3", "화면 제목", "메뉴 · 브레드크럼과<br>글자까지 같은 이름")]
    for k, (no, t, d) in enumerate(pts):
        y = 286 + k * 190
        els += [T(p, 1300, y, 60, 60, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=30, pad=0, lh=1.0, step=k + 1, anim="pop", dur=0.4),
                T(p, 1380, y + 4, 400, 52, t, fs=34, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 1380, y + 62, 410, 84, d, fs=25, color=INK, weight=500, lh=1.4, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "메뉴 · 브레드크럼 · 제목의 이름이 한 글자라도 다르면 사람은 다른 곳에 왔다고 느낍니다", 4)
    return D.slide("here", els, D.light_bg(n),
        "[말할 내용] 길 찾기의 첫 원칙은 ‘지금 어디인지’를 묻지 않아도 보이게 하는 것. 메뉴 표시 · 브레드크럼 · 화면 제목이 같은 이름을 쓴다.\n[클릭] 1 메뉴 표시, 2 브레드크럼, 3 제목, 4 결론 띠.\n"
        "[사실 — KRDS 원문] 사이드 메뉴는 현재 링크를 강조한다. 브레드크럼은 홈에서 시작한다. 콘텐츠 내 탐색의 링크 글은 구역 제목과 같게 쓴다.\n"
        "[우리 판단] ‘세 군데가 같은 이름’으로 묶은 것, ‘색만 바꾸지 않는다(굵기 · 줄을 함께)’는 이 교안의 정리다. 색만으로 구분하지 않는 까닭은 010(색각 이상) 참고.\n"
        "[확인 필요] 닐슨 노먼 그룹의 ‘지금 위치 표시’ 글은 원문이 열리지 않아 인용하지 않았다.\n" + KRDS)


# ------------------------------------------------------------------ 4 메인 메뉴
@D.add
def mainmenu(n, N):
    p = "mm"; els = D.chrome(n, N, "부품 1 — 메인 메뉴(위쪽 큰 메뉴)") + [D.H1(p, "메인 메뉴는 세 단계까지, 눌러서 엽니다")]
    els += mock(p, "견본 — 눌러서 펼친 메뉴")
    els += [S(p, 140, 310, 800, 70, NAVY, shape="rect", radius=10, anim="fade")]
    for k, m in enumerate(["교육 과정", "드론", "지휘훈련", "자료실"]):
        on = k == 1
        els.append(T(p, 150 + k * 195, 310, 190, 70, m + (" ▾" if on else ""), fs=26, color=WHITE if on else "#C9D3E3", weight=900 if on else 500, align="center", valign="middle", lh=1.0, anim="fade"))
    els += [S(p, 140, 392, 800, 300, PALE, radius=10, stroke=LINE, sw=2, anim="rise", dur=0.5, delay=0.2),
            T(p, 168, 408, 340, 44, "실무교육", fs=28, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.3),
            T(p, 168, 458, 340, 150, "과정 안내<br>기수별 일정<br>교관 소개", fs=25, color=INK, weight=500, lh=1.7, anim="fade", delay=0.35),
            T(p, 560, 408, 340, 44, "전문교육기관 지정", fs=28, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.3),
            T(p, 560, 458, 340, 150, "지정 기준<br>시설 · 부지<br>질의회신", fs=25, color=INK, weight=500, lh=1.7, anim="fade", delay=0.35)]
    els += num(p, 140, 706, "3", "단계까지 (메뉴 › 묶음 › 화면)") + num(p, 140, 774, "70%", "펼친 판 높이는 화면의 70%까지", delay=0.1)
    els += panel(p, "하위 단계가 없으면 그냥 링크, 2~3단계면 펼침 메뉴, 이름만으로 뜻이 모호하면 설명을 붙인 펼침 메뉴.",
                 "마우스를 올리기만 해도 열리게 하지 않는다(누름 · 글쇠로 연다). 링크는 꼭 필요한 만큼만.",
                 "위쪽 메뉴는 3단계까지.\n올림이 아니라 누름으로 열고,\n펼친 판은 화면 높이 70% 안에서 스크롤.")
    els += D.band(p, "네 단계가 필요해 보이면 메뉴를 늘리지 말고 묶음을 다시 나눕니다", 3)
    return D.slide("mainmenu", els, D.light_bg(n),
        "[말할 내용] 메인 메뉴는 깊이를 3단계에서 멈춘다. 마우스가 스치기만 해도 열리는 메뉴는 잘못 열리고, 글쇠 · 터치로는 못 쓴다.\n[클릭] 1 숫자 기준 + 언제 쓰나 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 하위가 없으면 단순 링크, 2~3단계면 드롭다운, 이름이 모호하면 설명 있는 드롭다운. 최대 3단계. 드롭다운 최대 높이는 화면의 70%, 안에서 스크롤. 마우스 올림이 아니라 누름 · 글쇠로 연다. 휴대폰: 1~2단계는 위 탭, 2단계 이상은 옆 탭, 3단계 이상은 겹쳐 뜨는 판.\n"
        "[우리 판단] ‘네 단계면 묶음을 다시 나눈다’는 풀이. 견본의 메뉴 이름은 예시다.\n" + KRDS)


# ------------------------------------------------------------------ 5 브레드크럼
@D.add
def crumb(n, N):
    p = "bc"; els = D.chrome(n, N, "부품 2 — 브레드크럼(지나온 길 표시)") + [D.H1(p, "브레드크럼은 홈부터 한 줄, 네 칸까지만 보입니다")]
    els += mock(p, "견본 — 깊이와 화면 너비에 따라")
    rows = [("넓은 화면 · 4단계", '홈 &nbsp;›&nbsp; 교육 과정 &nbsp;›&nbsp; 드론 &nbsp;›&nbsp; <b style="color:#0B1B33">실무교육</b>', 0),
            ("넓은 화면 · 5단계 이상", '홈 &nbsp;›&nbsp; <b style="color:#E8590C">…</b> &nbsp;›&nbsp; 드론 &nbsp;›&nbsp; 실무교육 &nbsp;›&nbsp; <b style="color:#0B1B33">3기 일정</b>', 1),
            ("좁은 화면(휴대폰)", '홈 &nbsp;›&nbsp; <b style="color:#E8590C">…</b> &nbsp;›&nbsp; <b style="color:#0B1B33">3기 일정</b>', 1)]
    for k, (lab, h, st) in enumerate(rows):
        y = 310 + k * 138
        o = dict(step=st, anim="rise", dur=0.5, delay=round(k * 0.1, 2)) if st else dict(anim="fade")
        els += [T(p, 140, y, 800, 40, lab, fs=24, color=MUT, weight=700, lh=1.2, **o),
                T(p, 140, y + 44, 800 if k < 2 else 420, 68, h, fs=26, color=MUT, weight=600, valign="middle", fill=PALE, radius=10, pad=18, lh=1.2, **o)]
    els += num(p, 140, 730, "4", "칸까지 보인다(홈 포함)") + num(p, 140, 798, "3:1", "구분 기호 › 의 대비는 3:1 이상", delay=0.1)
    els += panel(p, "메뉴가 3단계 이상으로 깊어, 들어온 길과 위로 올라갈 길을 함께 보여 줘야 할 때.",
                 "1~2단계뿐인 얕은 곳 · 첫 화면. 진행 순서 표시로 쓰지 않는다(그건 단계 표시). 메뉴를 대신하지 않는다.",
                 "브레드크럼은 홈부터 한 줄로.\n4칸까지 보이고 5단계부터는\n홈 뒤를 … 로. 좁으면 처음과 끝만.")
    els += D.band(p, "브레드크럼은 ‘몇 번째 단계인지’가 아니라 ‘어디에 속하는지’를 보여 주는 부품입니다", 3)
    return D.slide("crumb", els, D.light_bg(n),
        "[말할 내용] 브레드크럼(빵 부스러기 — 지나온 길을 표시한다는 뜻)은 구조가 깊을 때만 값을 한다. 두 줄로 넘기지 않고, 깊으면 가운데를 접는다.\n[클릭] 1 접힌 견본 둘 + 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 1~2단계 누리집 · 첫 화면(랜딩) · 진행 표시에는 쓰지 않는다(진행은 단계 표시기). 첫 칸은 홈. 한 줄 유지. 홈 포함 4개 링크까지, 5단계 이상이면 홈 뒤를 말줄임으로 접는다. 좁은 화면은 처음과 끝만. 메인 · 사이드 메뉴를 대신하지 않는다. 구분 기호 대비 3:1 이상.\n"
        "[제3자 — 검색 요약] 닐슨 노먼 그룹의 브레드크럼 글도 ‘홈에서 시작 · 휴대폰에서 여러 줄로 넘기지 않기’를 든다고 요약에서 확인(원문은 열리지 않음).\n"
        "[우리 판단] 견본의 말줄임 자리 · 메뉴 이름은 예시. 마지막 칸을 굵게 한 것은 우리 표기다.\n" + KRDS)


# ------------------------------------------------------------------ 6 사이드 메뉴
@D.add
def side(n, N):
    p = "sd"; els = D.chrome(n, N, "부품 3 — 사이드 메뉴(옆 줄 메뉴)") + [D.H1(p, "사이드 메뉴는 화면이 다섯 개를 넘을 때 붙입니다")]
    els += mock(p, "견본 — 한 메뉴 아래의 옆 줄")
    els.append(S(p, 140, 310, 300, 400, PALE, radius=10, anim="fade"))
    items = [("과정 안내", 0), ("기수별 일정", 0), ("교육생 명단", 1), ("· 1기", 2), ("· 2기", 2), ("보조교관", 0), ("체크리스트", 0)]
    for k, (t, lv) in enumerate(items):
        y = 322 + k * 54; on = k == 2
        if on:
            els += [S(p, 148, y, 284, 48, WHITE, radius=8, stroke=NAVY, sw=2, anim="fade"), S(p, 148, y, 8, 48, ORG, shape="rect", radius=4, anim="wipe", dur=0.5, delay=0.2)]
        els.append(T(p, 170 + (26 if lv == 2 else 0), y, 250, 48, t, fs=25, color=NAVY if on else INK, weight=900 if on else 500, valign="middle", lh=1.0, anim="fade"))
    els.append(T(p, 480, 310, 440, 60, "교육생 명단", fs=38, color=NAVY, weight=900, lh=1.2, anim="fade"))
    els += bars(p, 480, 396, 440, 8, gap=40, h=16, anim="fade")
    els += num(p, 140, 730, "5", "화면 이상일 때 쓴다") + num(p, 140, 798, "2", "단계까지 · 지금 칸은 강조", delay=0.1)
    els += panel(p, "메인 메뉴의 한 항목 아래에 화면이 많아(5개 이상) 서로 오갈 일이 잦을 때.",
                 "화면이 5개 미만이거나 구조가 2단계 이하일 때. 좁은 화면에서는 숨기고 메뉴 단추(≡) 안으로 넣는다.",
                 "옆 줄 메뉴는 2단계까지.\n지금 칸은 굵은 글 + 색 줄로 표시.\n좁은 화면에서는 ≡ 메뉴로 접기.")
    els += D.band(p, "화면이 서너 개뿐이면 옆 줄을 만들지 말고 탭이나 링크 몇 개로 끝냅니다", 3)
    return D.slide("side", els, D.light_bg(n),
        "[말할 내용] 옆 줄 메뉴는 자리를 많이 쓴다. 화면이 다섯 개가 안 되면 본문 폭만 줄어든다.\n[클릭] 1 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 메인 메뉴 항목 아래 화면이 많을 때 쓴다. 화면 5개 미만 · 2단계 이하 구조에는 쓰지 않는다. 최대 2단계. 현재 링크를 강조. 좁은 화면에서는 숨기고 햄버거 메인 메뉴를 쓴다. 4단계 이상은 머리 목록을 쓴다.\n"
        "[우리 판단] ‘서너 개면 탭이나 링크로’는 풀이. 견본의 메뉴 이름은 예시(실제 명단과 무관).\n" + KRDS)


# ------------------------------------------------------------------ 7 탭
@D.add
def tabs(n, N):
    p = "tb"; els = D.chrome(n, N, "부품 4 — 탭") + [D.H1(p, "탭은 서로 겹치지 않는 구역을 나눌 때만 씁니다")]
    els += mock(p, "견본 — 탭 넷 / 여섯을 넘을 때")
    for k, t in enumerate(["개요", "일정", "준비물", "유의사항"]):
        on = k == 0
        els.append(T(p, 140 + k * 200, 310, 190, 60, t, fs=27, color=NAVY if on else MUT, weight=900 if on else 500, align="center", valign="middle", lh=1.0, anim="fade"))
    els += [S(p, 140, 372, 800, 3, GRY2, shape="rect", radius=0, anim="fade"), S(p, 140, 368, 190, 7, ORG, shape="rect", radius=3, anim="wipe", dur=0.5, delay=0.2)]
    els += bars(p, 140, 404, 780, 4, gap=38, h=16, anim="fade")
    els.append(T(p, 140, 566, 800, 40, "탭이 여섯 개를 넘으면", fs=24, color=MUT, weight=700, lh=1.2, step=1, anim="fade"))
    els.append(T(p, 140, 610, 56, 60, "‹", fs=34, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=8, pad=0, lh=1.0, step=1, anim="pop", dur=0.4))
    for k, t in enumerate(["1기", "2기", "3기", "4기", "5기", "6기"]):
        els.append(T(p, 206 + k * 110, 610, 104, 60, t, fs=26, color=NAVY if k == 2 else MUT, weight=900 if k == 2 else 500, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.04, 2)))
    els += [T(p, 884, 610, 56, 60, "›", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, step=1, anim="pop", dur=0.4, delay=0.2),
            S(p, 426, 668, 104, 7, ORG, shape="rect", radius=3, step=1, anim="wipe", dur=0.4, delay=0.25)]
    els += num(p, 140, 706, "6", "개를 넘으면 넘김 단추 ‹ ›") + num(p, 140, 774, "0", "못 누르는(흐린) 탭은 두지 않는다", delay=0.1)
    els += panel(p, "같은 화면의 내용을 서로 겹치지 않는 구역으로 나눌 때. 가장 중요한 구역을 첫 탭에 둔다.",
                 "탭 사이를 오가며 견줘야 하는 내용(한 화면에 나란히), 순서대로 해야 하는 일(단계 표시). 탭 안의 탭.",
                 "탭은 6개까지, 넘으면 ‹ › 넘김.\n첫 탭에 가장 중요한 것.\n비교할 내용은 탭으로 가르지 말 것.")
    els += D.band(p, "견줘 봐야 하는 두 가지를 탭으로 가르면, 사람은 앞 탭의 숫자를 외워서 넘어가야 합니다", 3)
    return D.slide("tabs", els, D.light_bg(n),
        "[말할 내용] 탭은 가장 흔히 잘못 쓰는 부품이다. 탭에 숨긴 내용은 한 번에 하나만 보인다 — 비교 · 순서에는 맞지 않는다.\n[클릭] 1 여섯 넘는 견본 + 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 서로 배타적인 구역에 쓰고, 첫 구역이 가장 중요할 때 특히 맞다. 탭 사이 비교가 필요하거나 순서가 중요한 곳에는 쓰지 않는다(순서는 단계 마법사). 6개를 넘으면 넘김 조작을 붙인다. 비활성 탭을 두지 않는다. 눈으로 분명히 구분되지 않으면 탭을 겹치지 않는다.\n"
        "[제3자 — 검색 요약] 닐슨 노먼 그룹 「Tabs, Used Right」는 탭을 여러 줄로 쌓으면 자리가 뛰어 기억이 깨진다고 한다(요약으로만 확인, 원문 미열람).\n"
        "[우리 판단] 결론 띠의 ‘숫자를 외워서’는 풀이. 견본 탭 이름은 예시.\n" + KRDS)


# ------------------------------------------------------------------ 8 콘텐츠 내 탐색
@D.add
def inpage(n, N):
    p = "ip"; els = D.chrome(n, N, "부품 5 — 콘텐츠 내 탐색(이 화면의 차례)") + [D.H1(p, "긴 글에는 오른쪽에 ‘이 화면의 차례’를 붙입니다")]
    els += mock(p, "견본 — 긴 글 오른쪽의 차례")
    yy = 310
    for k, h in enumerate(["1. 교육 개요", "2. 일정과 장소", "3. 안전관리"]):
        els.append(T(p, 140, yy, 500, 44, h, fs=28, color=NAVY, weight=800, lh=1.2, anim="fade"))
        els += bars(p, 140, yy + 54, 500, 3, gap=32, h=14, anim="fade"); yy += 172
    els += [S(p, 680, 310, 260, 300, PALE, radius=10, anim="rise", dur=0.5, delay=0.2),
            T(p, 700, 322, 220, 40, "이 화면의 차례", fs=24, color=MUT, weight=800, lh=1.2, anim="fade", delay=0.3),
            S(p, 688, 426, 6, 44, ORG, shape="rect", radius=3, anim="wipe", dur=0.4, delay=0.4)]
    for k, h in enumerate(["교육 개요", "일정과 장소", "안전관리", "협조사항"]):
        on = k == 1
        els.append(T(p, 706, 374 + k * 54, 220, 44, h, fs=25, color=NAVY if on else INK, weight=900 if on else 500, valign="middle", lh=1.0, anim="fade", delay=0.3))
    els += num(p, 660, 640, "3", "구역 이상", w=180) + num(p, 660, 708, "3배", "화면 높이의", w=180, delay=0.1)
    els += panel(p, "제목으로 나뉜 구역이 3개 이상이거나, 길이가 화면 높이의 3배를 넘는 글. 넓은 화면은 본문 오른쪽, 휴대폰은 제목과 본문 사이.",
                 "짧은 글, 구역이 없는 글, 끝없이 이어지는 목록. 다른 화면으로 가는 메뉴로 쓰지 않는다.",
                 "긴 글 오른쪽에 이 화면의 차례.\n차례 글은 구역 제목과 똑같이,\n단계는 하나(많아도 3단계).")
    els += D.band(p, "차례의 글과 구역 제목이 똑같아야, 눌러서 내려간 곳이 맞는 곳인지 바로 압니다", 3)
    return D.slide("inpage", els, D.light_bg(n),
        "[말할 내용] 긴 안내문 · 계획서 화면은 전체가 얼마나 되고 어디를 읽고 있는지 모른다. 오른쪽 차례가 그 둘을 알려 준다.\n[클릭] 1 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 구조가 있는 글에서 구역 3개 이상 또는 화면 높이 3배 이상일 때. 짧은 글 · 구조 없는 글 · 무한 스크롤 · 누리집 메뉴 용도에는 쓰지 않는다. 목록 단계는 최대 3(1단계가 가장 좋음). 넓은 화면은 본문 오른쪽, 휴대폰은 제목과 본문 사이. 링크 글은 구역 제목과 일치.\n"
        "[우리 판단] 한글 보고서의 ‘목차’가 같은 구실을 한다(13장). 견본의 구역 이름은 예시.\n" + KRDS)


# ------------------------------------------------------------------ 9 페이지네이션
@D.add
def pager(n, N):
    p = "pg"; els = D.chrome(n, N, "부품 6 — 페이지네이션(쪽 번호 줄)") + [D.H1(p, "쪽 번호 줄은 열한 칸까지, 전체 쪽수를 함께 보입니다")]
    els += mock(p, "견본 — 넓은 화면 11칸 / 좁은 화면 7칸")

    def row(y, cells, st, cw):
        out = []
        x = 140
        for k, (t, kind) in enumerate(cells):
            o = dict(step=st, anim="fade", delay=round(k * 0.03, 2)) if st else dict(anim="fade")
            if kind == "on": out.append(T(p, x, y, cw, 60, t, fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=8, pad=0, lh=1.0, **o))
            elif kind == "dot": out.append(T(p, x, y, cw, 60, "…", fs=26, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **o))
            elif kind == "arr": out.append(T(p, x, y, cw, 60, t, fs=30, color=MUT, weight=800, align="center", valign="middle", lh=1.0, **o))
            else: out.append(T(p, x, y, cw, 60, t, fs=26, color=INK, weight=600, align="center", valign="middle", fill=PALE, radius=8, pad=0, lh=1.0, **o))
            x += cw + 6
        return out
    wide = [("‹", "arr"), ("1", ""), ("…", "dot"), ("3", ""), ("4", ""), ("5", ""), ("6", "on"), ("7", ""), ("8", ""), ("9", ""), ("…", "dot"), ("20", ""), ("›", "arr")]
    narrow = [("‹", "arr"), ("1", ""), ("…", "dot"), ("5", ""), ("6", "on"), ("7", ""), ("…", "dot"), ("20", ""), ("›", "arr")]
    els += [T(p, 140, 310, 800, 40, "넓은 화면 — 숫자와 … 를 합쳐 11칸", fs=24, color=MUT, weight=700, lh=1.2, anim="fade")] + row(356, wide, 0, 55)
    els += [T(p, 140, 446, 800, 40, "좁은 화면 — 7칸", fs=24, color=MUT, weight=700, lh=1.2, step=1, anim="fade")] + row(492, narrow, 1, 55)
    els.append(T(p, 140, 580, 800, 44, "전체 20쪽 가운데 6쪽 · 한 화면에 쪽 번호 줄은 하나", fs=25, color=INK, weight=600, lh=1.3, step=1, anim="fade", delay=0.2))
    els += num(p, 140, 706, "20", "건(또는 화면 2배)을 넘을 때") + num(p, 140, 774, "11", "칸까지 · 좁은 화면은 7칸", delay=0.1)
    els += panel(p, "자료가 많고 그 안에서 특정 항목을 찾아야 할 때. 목록이 20건 또는 화면 높이 2배를 넘으면.",
                 "자료가 적을 때, 갈래로 묶어 보여 주면 되는 것, 끝없이 이어 보는 목록. 한 화면에 두 줄 이상 두지 않는다.",
                 "목록이 20건을 넘으면 쪽 번호 줄.\n숫자 칸은 11개(좁으면 7개)까지,\n전체 쪽수와 이전 · 다음을 항상.")
    els += D.band(p, "전체가 몇 쪽인지 보여야, 끝까지 볼지 검색으로 바꿀지를 사람이 정합니다", 3)
    return D.slide("pager", els, D.light_bg(n),
        "[말할 내용] 쪽 번호 줄은 ‘찾아가는’ 목록용이다. 가운데를 … 로 접어 칸 수를 고정하면 줄이 흔들리지 않는다.\n[클릭] 1 좁은 화면 견본 + 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 많은 자료에서 특정 항목을 찾을 때, 목록이 화면 높이 2배 또는 20건을 넘을 때 쓴다. 갈래 묶음 · 적은 자료 · 무한 스크롤에는 쓰지 않는다. 한 화면에 하나. 전체 쪽수를 보인다. 말줄임을 포함해 최대 11개 항목(좁은 화면 7개). 이전 · 다음과 처음 · 끝으로 가는 길을 항상 둔다.\n"
        "[확인 필요] ‘11개’에 이전 · 다음 화살표가 드는지는 원문 요약으로 가리지 못했다. 견본은 숫자와 … 만 11칸(좁은 화면 7칸)으로 세고 화살표는 따로 그렸다 — 이 셈법은 우리 풀이다.\n"
        "[우리 교안] 교안 아래의 ‘n / N’ 쪽 표시가 같은 구실(전체 쪽수 보이기)을 한다.\n" + KRDS)


# ------------------------------------------------------------------ 10 건너뛰기 링크
@D.add
def skip(n, N):
    p = "sk"; els = D.chrome(n, N, "부품 7 — 건너뛰기 링크") + [D.H1(p, "글쇠로 쓰는 사람에게는 ‘본문 바로가기’가 첫 칸입니다")]
    els += mock(p, "견본 — Tab 글쇠를 처음 눌렀을 때")
    els += [S(p, 140, 310, 800, 70, NAVY, shape="rect", radius=10, anim="fade")]
    for k, m in enumerate(["교육 과정", "드론", "지휘훈련", "자료실"]):
        els.append(T(p, 150 + k * 195, 310, 190, 70, m, fs=26, color="#C9D3E3", weight=500, align="center", valign="middle", lh=1.0, anim="fade"))
    els += [S(p, 150, 396, 320, 64, WHITE, radius=8, stroke=ORG, sw=4, anim="pop", dur=0.4, delay=0.3),
            T(p, 150, 396, 320, 64, "본문 바로가기", fs=27, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=0.35),
            T(p, 490, 396, 440, 64, "← Tab 을 한 번 누르면 나타남", fs=25, color=ORG, weight=800, valign="middle", lh=1.2, anim="fade", delay=0.5),
            T(p, 140, 486, 500, 60, "실무교육 과정", fs=38, color=NAVY, weight=900, lh=1.2, anim="fade")]
    els += bars(p, 140, 566, 780, 3, gap=38, h=16, anim="fade")
    els += num(p, 140, 706, "1", "개면 대개 충분하다") + num(p, 140, 774, "3", "개가 상한 · 첫째는 본문으로", delay=0.1)
    els += panel(p, "화면마다 되풀이되는 머리줄 · 메뉴가 있는 모든 화면. 글쇠 · 화면 읽기 프로그램으로 쓰는 사람이 메뉴를 매번 지나지 않게.",
                 "한 화면뿐인 누리집. 휴대폰 앱은 생략할 수 있다. 링크를 넷 이상 늘어놓지 않는다.",
                 "화면 맨 앞에 본문 바로가기 링크.\nTab 을 누르면 보이게, 하나만.\n누르면 본문 제목으로 초점 이동.")
    els += D.band(p, "눈에 안 보이는 부품이지만, 마우스 없이 쓰는 사람에게는 가장 자주 쓰는 길입니다", 3)
    return D.slide("skip", els, D.light_bg(n),
        "[말할 내용] 메뉴 칸이 아홉 개면 글쇠 사용자는 화면마다 Tab 을 아홉 번 눌러야 본문에 닿는다. 건너뛰기 링크가 그것을 한 번으로 줄인다.\n[클릭] 1 숫자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 되풀이되는 내용이 있는 모든 화면에 둔다. 한 화면짜리 누리집에는 필요 없다. 보통 1개면 충분하고 최대 3개. 첫 링크는 본문으로. 휴대폰 앱은 생략할 수 있다.\n"
        "[우리 판단] ‘Tab 을 누르면 보이게’ · ‘본문 제목으로 초점 이동’은 흔한 구현 방식을 적은 것(KRDS 원문에서 따로 확인하지 않음). TAESTEP 앱에 이 링크가 있는지는 확인하지 않았다 — 앱은 이 교안에서 바꾸지 않는다.\n" + KRDS)


# ------------------------------------------------------------------ 11 빠른 열기
@D.add
def palette(n, N):
    p = "cp"; els = D.chrome(n, N, "하나 더 — 빠른 열기(명령 창) · 제3자 의견") + [D.H1(p, "빠른 열기는 메뉴를 대신하지 않고 지름길을 더합니다")]
    els += mock(p, "견본 — Ctrl K 로 여는 창")
    els += [S(p, 140, 310, 800, 520, "#D5DCE8", radius=10, anim="fade"),
            S(p, 210, 350, 660, 440, WHITE, radius=12, stroke=NAVY, sw=3, anim="rise", dur=0.5, delay=0.2),
            T(p, 234, 368, 420, 60, "드론 실무", fs=28, color=NAVY, weight=700, valign="middle", lh=1.0, anim="fade", delay=0.3),
            T(p, 720, 378, 130, 42, "Ctrl K", fs=24, color=MUT, weight=800, align="center", valign="middle", fill=PALE, radius=6, pad=0, lh=1.0, font="mono", anim="fade", delay=0.3),
            S(p, 210, 436, 660, 2, GRY2, shape="rect", radius=0, anim="fade", delay=0.3)]
    res = [("드론 실무교육 과정", "화면"), ("드론 실무교육 3기 일정", "화면"), ("드론 실무교육 계획(안)", "문서"), ("새 교안 만들기", "명령")]
    for k, (t, kind) in enumerate(res):
        y = 450 + k * 66; on = k == 0
        if on: els.append(S(p, 222, y, 636, 58, NAVY, radius=8, anim="fade", delay=0.4))
        els += [T(p, 244, y, 440, 58, t, fs=25, color=WHITE if on else INK, weight=800 if on else 500, valign="middle", lh=1.0, anim="fade", delay=round(0.4 + k * 0.05, 2)),
                T(p, 720, y, 124, 58, kind, fs=24, color="#C9D3E3" if on else MUT, weight=600, align="right", valign="middle", lh=1.0, anim="fade", delay=round(0.4 + k * 0.05, 2))]
    els.append(T(p, 234, 726, 620, 50, "↑↓ 고르기 · Enter 열기 · Esc 닫기", fs=24, color=MUT, weight=700, valign="middle", lh=1.0, step=1, anim="fade"))
    els += panel(p, "화면 · 문서가 많고 이름을 아는 것을 바로 열고 싶을 때. 자주 쓰는 사람의 지름길로, 찾기 칸에 글쇠(Ctrl K)를 적어 둔다.",
                 "이것만 두고 메뉴를 없애는 것. 올리기만 해도 뜨게 하는 것. 글 쓰는 칸에서 같은 글쇠가 다른 일을 할 때.",
                 "Ctrl K 로 여는 빠른 열기 창.\n찾기 칸에 글쇠를 적어 두고,\n↑↓ · Enter · Esc 만으로 끝나게.")
    els += D.band(p, "아직 누구나 아는 방식은 아닙니다 — 메뉴는 그대로 두고, 아는 사람에게만 더 빠른 길", 3)
    return D.slide("palette", els, D.light_bg(n),
        "[말할 내용] 빠른 열기(명령 창)는 요즘 업무 도구에서 자주 보이는 방식이다. 이름을 쳐서 화면 · 문서 · 명령으로 바로 간다.\n[클릭] 1 글쇠 안내 줄 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 검색 요약, 원문 미열람] 서비스 제작사 · 디자인 블로그 글(Superhuman 블로그, Mobbin 용어집, SaaS 디자인 글 등)의 요약: 흔한 글쇠는 Ctrl K(맥은 Cmd K). 찾기 칸에 글쇠를 적어 새 사용자가 배우게 한다. 올림 · 자동으로 열지 않는다. Esc 는 안쪽 단계부터 닫는다. 글쇠만으로 끝나야 한다. 글 편집 칸에서는 Ctrl K 가 ‘링크 넣기’와 겹칠 수 있다. 아직 보편적이지 않다는 지적도 있다.\n"
        "[사실 아님에 주의] 공식 안내서(KRDS 등)의 기준이 아니다. 숫자 기준은 없다.\n"
        "[우리 것] TAESTEP 의 DOC MASTER 에 빠른 열기(Ctrl K · 초성 찾기)가 이미 있다(저장소 기록). 다른 화면에 넓힐지는 사용자가 정할 일 — 이 교안은 앱을 바꾸지 않는다.\n" + SCOPE)


# ------------------------------------------------------------------ 12 고르는 법
@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "고르는 법 — 세어 보고 정한다") + [D.H1(p, "화면 수와 깊이를 세면 쓸 부품이 정해집니다")]
    rows = [("메뉴 깊이가 1~2단계", "메인 메뉴만", "브레드크럼 · 옆 줄은 넣지 않는다", 0),
            ("메뉴 깊이가 3단계 이상", "+ 브레드크럼", "홈부터 한 줄 · 4칸까지", 1),
            ("한 메뉴 아래 화면이 5개 이상", "+ 사이드 메뉴", "2단계까지 · 지금 칸 강조", 0),
            ("한 화면 안에 겹치지 않는 구역", "탭", "6개까지 · 비교 · 순서에는 안 씀", 0),
            ("글이 3구역 · 화면 3배 이상", "이 화면의 차례", "글은 구역 제목과 똑같이", 0),
            ("목록이 20건을 넘는다", "쪽 번호 줄", "11칸까지 · 전체 쪽수 표시", 0),
            ("순서대로 해야 하는 일", "단계 표시", "탭 · 브레드크럼으로 대신하지 않는다", 1)]
    for k, (cond, part, rule, hot) in enumerate(rows):
        y = 244 + k * 92; dl = round(k * 0.08, 2)
        els += [S(p, 110, y, 620, 80, PALE, radius=12, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, 134, y, 580, 80, cond, fs=27, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.05),
                L(p, 742, y + 40, 60, 0, stroke=ORG if hot else GRY, sw=5, step=2, anim="wipe", dur=0.3, delay=dl),
                S(p, 814, y, 340, 80, ORG if hot else NAVY, radius=12, step=2, anim="rise", dur=0.45, delay=dl + 0.05),
                T(p, 814, y, 340, 80, part, fs=28, color=WHITE, weight=900, align="center", valign="middle", lh=1.1, step=2, anim="fade", delay=dl + 0.1),
                T(p, 1180, y, 630, 80, rule, fs=26, color=INK, weight=500, valign="middle", lh=1.2, step=2, anim="fade", delay=dl + 0.15)]
    els += D.band(p, "먼저 세고, 그다음에 고릅니다 — 숫자가 기준에 못 미치면 그 부품은 넣지 않는 것이 답입니다", 3)
    return D.slide("choose", els, D.light_bg(n),
        "[말할 내용] 4~10장의 기준을 한 장으로 모았다. 왼쪽 조건을 세어 보고 오른쪽 부품을 고른다.\n[클릭] 1 조건 일곱 줄, 2 부품과 규칙, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 각 줄의 숫자는 4~9장과 같다. ‘진행 표시에는 브레드크럼을 쓰지 않고 단계 표시기를’, ‘순서가 중요하면 탭 대신 단계 마법사를’도 KRDS 원문.\n"
        "[우리 판단] 일곱 줄로 묶은 표와 ‘못 미치면 넣지 않는다’는 풀이. 단계 표시 부품 자체는 이번에 다루지 않았다(다음에 볼 것 — U2 여러 단계 양식).\n" + KRDS)


# ------------------------------------------------------------------ 13 우리 자료에 옮기기
@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "교안 · 보고서 · 앱 화면에는 이렇게 옮깁니다")]
    cols = [("교안(슬라이드)", [("위쪽 메뉴 줄", "부(部)는 여섯 개까지 — 지금 부만 굵게 + 색 줄"), ("쪽 표시 n / N", "전체 장 수를 함께 — 얼마나 남았는지 보이게"), ("부 표지 = 화면 제목", "메뉴 줄의 이름과 글자까지 같게")], NAVY),
            ("보고서(한글 문서)", [("목차", "3구역 이상 · 여러 쪽이면 넣는다 — 한 장 보고에는 넣지 않는다"), ("목차 글 = 본문 제목", "한 글자도 다르지 않게"), ("붙임 번호", "본문에서 부른 이름 그대로")], NAVY),
            ("TAESTEP 앱 화면", [("메뉴 깊이", "묶음 › 메뉴 › 안쪽 탭 — 세 단계 안"), ("지금 화면 표시", "흰 바탕 + 주황 표시(이미 있음)"), ("빠른 열기", "DOC MASTER 에 있음 — 넓힐지는 사용자 결정")], ORG)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573; dl = round(c * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5),
                S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"),
                T(p, x + 24, 240, 505, 76, head, fs=32, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 340 + k * 172
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)),
                    T(p, x + 24, y + 50, 505, 100, d, fs=25, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "셋 다 같은 원칙 — 전체가 얼마인지, 지금 어디인지, 이름이 같은지", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] KRDS 는 누리집 기준이지만 원칙은 교안과 문서에도 그대로 쓸 수 있다.\n[클릭] 1 교안, 2 보고서, 3 앱 화면, 4 결론 띠.\n"
        "[우리 판단 — 전부] 이 장은 KRDS 원문이 아니라 그 기준을 우리 자료에 옮긴 풀이다. ‘부 여섯 개까지’는 탭 6개 기준을, ‘목차는 3구역 이상’은 콘텐츠 내 탐색 기준을 빌린 것. 학교장 보고(한 장)에 목차를 넣지 않는 것은 기존 작성 관례와 같다.\n"
        "[교안] 위쪽 메뉴 줄을 장 사이에 이어 보이게 넘기는 법은 004, 진행 표시 장식은 lib 의 아래 줄(n / N + 주황 막대)에 이미 있다.\n"
        "[앱] TAESTEP 앱 화면의 현재 상태(메뉴 묶음 · 지금 화면 표시 · DOC MASTER 빠른 열기)는 저장소 기록(CLAUDE.md)으로 확인한 것. 이 교안은 앱을 바꾸지 않는다 — 앱은 「TAESTEP 화면 정기 개선」 · 「메뉴바 업그레이드」가 맡는다.\n" + SCOPE)


# ------------------------------------------------------------------ 14 하지 말 것
@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "길을 잃게 만드는 여섯 가지는 넣지 않습니다")]
    xs = [("올리면 열리는 메뉴", "스치기만 해도 열리고, 터치 · 글쇠로는 못 쓴다", "누름 · 글쇠로 열기"),
          ("브레드크럼을 진행 표시로", "‘어디에 속하나’와 ‘몇 번째인가’는 다른 정보", "단계 표시를 따로"),
          ("탭 안의 탭 · 두 줄 탭", "어느 줄이 위인지 모르고 자리가 뛴다", "6개까지 · 넘으면 ‹ ›"),
          ("흐리게 꺼 둔 탭", "왜 못 누르는지 알 길이 없다", "빼거나, 열어서 까닭을 안내"),
          ("이름이 다른 메뉴와 제목", "다른 곳에 온 줄 안다", "글자까지 같게"),
          ("색만 바꾼 ‘지금 위치’", "색을 못 가리는 사람 · 흑백 인쇄에서 사라진다", "굵기 + 줄 + 색")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 24, y + 92, 505, 84, why, fs=25, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "여섯 가지 모두 ‘꾸밈’이 아니라 ‘길’의 문제 — 예쁘게 고치기 전에 길부터 고칩니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’에서 가장 자주 보이는 여섯 가지.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — KRDS 원문] 메뉴는 올림이 아니라 누름 · 글쇠로 연다 / 브레드크럼을 진행 표시로 쓰지 않는다 / 탭은 6개 넘으면 넘김 조작 · 겹치지 않는다 · 비활성 탭을 두지 않는다.\n"
        "[제3자 — 검색 요약] 두 줄 탭은 자리가 뛰어 기억이 깨진다(닐슨 노먼 그룹 글의 요약, 원문 미열람).\n"
        "[우리 판단] ‘이름이 다른 메뉴와 제목’ · ‘색만 바꾼 지금 위치’ · 각 칸의 까닭 문장과 ‘대신 할 것’.\n" + KRDS)


# ------------------------------------------------------------------ 15 시킬 말 모음
@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "길 찾기를 맡길 때는 숫자를 넣어 시킵니다")]
    cs = [("새 화면을 만들 때", "메뉴는 3단계까지. 지금 화면은 메뉴에 굵은 글 + 색 줄로 표시하고,\n화면 제목은 메뉴 이름과 글자까지 같게 해 줘."),
          ("화면이 깊어졌을 때", "3단계 이상인 화면에만 브레드크럼을 넣어 줘. 홈부터 한 줄,\n4칸까지 보이고 5단계부터는 홈 뒤를 … 로. 휴대폰은 처음과 끝만."),
          ("탭을 쓰려 할 때", "이 내용이 서로 겹치지 않는 구역인지 먼저 봐 줘. 견줘 봐야 하면\n탭 대신 한 화면에 나란히, 순서가 있으면 단계 표시로 바꿔 줘."),
          ("점검을 맡길 때", "이 화면의 메뉴 깊이 · 한 메뉴 아래 화면 수 · 탭 수 · 목록 건수를 세어\nKRDS 기준(3단계 · 5화면 · 6탭 · 20건)과 견준 표를 먼저 보여 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 300, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"),
                D.code(p, 430, y, 1380, 146, c, fs=26, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘메뉴 좀 정리해 줘’가 아니라 ‘3단계 · 6탭 · 4칸’ — 숫자가 들어가면 결과가 같아집니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 복사해 쓰는 지시문 네 개. 숫자는 2장의 KRDS 기준과 같다.\n[클릭] 1~4 지시문, 5 결론 띠.\n"
        "[우리 판단] 지시문 문장은 모두 이 교안에서 새로 쓴 것. 실제로 Claude 에게 넣어 결과를 견줘 보지는 않았다.\n"
        "[함께 볼 것] 009 · 012(디자인 지시어 사전)의 조립 공식에 이 숫자를 끼워 쓰면 된다.\n" + KRDS)


# ------------------------------------------------------------------ 16 출처
@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "숫자는 KRDS 원문, 견본과 풀이는 우리가 만들었습니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템(krds.go.kr) 구성 요소 안내 —<br>건너뛰기 링크 · 메인 메뉴 · 브레드크럼 · 사이드 메뉴 · 콘텐츠 내 탐색 · 페이지네이션 · 탭", NAVY),
            ("검색 요약", "닐슨 노먼 그룹 「Breadcrumbs」 · 「Tabs, Used Right」(누리집이 열리지 않음) /<br>빠른 열기 — Superhuman 블로그 · Mobbin 용어집 등 제3자 글", "#7C8AA3"),
            ("못 읽음", "Material Design 3 · Apple HIG 의 탭 막대 안내(본문이 열리지 않음) — 인용하지 않음.<br>KRDS 의 탭 막대 · 뒤로 가기 단추 항목은 다음 회차에", "#7C8AA3"),
            ("우리 판단", "견본 그림 전부 · 소방학교 예시 이름 · ‘세 군데가 같은 이름’ · 13장 옮기는 법 ·<br>하지 말 것의 까닭 문장 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)),
                D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 25. — KRDS 기준은 바뀔 수 있으니 실제 화면에 쓰기 전에 원문을 다시 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n· KRDS 구성 요소: krds.go.kr/html/site/component/ — component_03_01(건너뛰기 링크) · 03_02(메인 메뉴) · 03_03(브레드크럼) · 03_04(사이드 메뉴) · 03_05(콘텐츠 내 탐색) · 03_06(페이지네이션) · 04_10(탭). 2026-12-25 읽음.\n"
        "· 닐슨 노먼 그룹: nngroup.com/articles/breadcrumbs/ · /articles/tabs-used-right/ — 검색 요약만.\n· 빠른 열기: blog.superhuman.com/how-to-build-a-remarkable-command-palette/ · mobbin.com/glossary/command-palette 등 — 검색 요약만.\n"
        "[확인하지 못한 것] 닐슨 노먼 그룹 원문 전체, Material · Apple 안내서 본문, KRDS 의 탭 막대(모바일) · 뒤로 가기 단추 항목, 페이지네이션 ‘11개’의 정확한 셈법, 실제 휴대전화 · 사파리 화면.\n"
        "[다음에 볼 것] 휴대폰 아래 탭 막대와 뒤로 가기(U6), 단계 표시 · 여러 단계 양식(U2).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
