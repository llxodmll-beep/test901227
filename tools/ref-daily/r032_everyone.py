#!/usr/bin/env python3
# 레퍼런스 032 · 누구나 읽게 — 2026-12-27 (UI · UX 레퍼런스 교안 9회차 · 갈래 U7 · 사용자 지정)
# 원문 읽음(2026-12-27): KRDS 「디지털 포용」(한국형 웹 콘텐츠 접근성 지침 2.2 를 짝지어 안내) / W3C WCAG 2.2 해설 1.1.1 · 1.3.2 · 1.4.4 · 1.4.10 · 2.1.1 · 2.1.2 · 2.2.2 · 2.3.1 · 2.3.3 · 2.4.3 · 2.4.6 · 2.4.7 · 2.4.11 · 2.4.13,
#   WAI 「An alt Decision Tree」 / 닐슨 노먼 그룹 「Keyboard-Only Navigation」 / 디지털포용법 제19조 · 장애인차별금지법 제21조(국가법령정보센터 자료).
# 검색 요약만: 한국형 지침 2.2 의 날짜와 항목 수(원문 PDF 를 열지 못함).
# 겹침 대조: 010 · 014(색 대비 · 색각), 018(본문 바로가기 · 메뉴 글쇠), 024 · 025(알림 · 빈 화면 읽어 주기), 030(눌리는 크기 · 상태 다섯 · 끌기 말고 다른 길), 031(손짓 말고 다른 길 · 화면 방향)은 다시 다루지 않는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("032", "레퍼런스 032 · 누구나 읽게 — 마우스 없이, 소리로, 크게 봐도 되는 화면의 기준",
         "키보드만으로 쓰기 · 초점 표시 · 그림 설명 글 · 읽는 차례 · 크게 보기 · 움직임 줄이기를 정하는 기준", "레퍼런스 032 · 누구나 읽게")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"
SRC = "[출처] 원문 읽음(2026-12-27): KRDS(krds.go.kr) 「디지털 포용」 / W3C WCAG 2.2 해설(w3.org/WAI/WCAG22/Understanding) · 「An alt Decision Tree」 / 닐슨 노먼 그룹 「Keyboard-Only Navigation for Improved Accessibility」."
SCOPE = "[확인 범위] 견본은 모두 도형으로 그린 그림이다. 화면을 읽어 주는 프로그램(센스리더 · 보이스오버 등)으로 직접 들어 보지는 않았다. 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단)."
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



def key(p, x, y, w, t, h=84, fs=30, c=NAVY, **kw):
    """글쇠 하나 — 밑이 도톰한 네모"""
    o = dict(anim="fade"); o.update(kw)
    return [S(p, x, y + 8, w, h, GRY, radius=12, **o), T(p, x, y, w, h, t, fs=fs, color=c, weight=900, align="center", valign="middle", fill=WHITE, radius=12, pad=0, lh=1.0, **o), S(p, x, y, w, h, "transparent", radius=12, stroke=c, sw=3, **o)]


def last(els):
    """휴대폰 세로 읽기 보기에서 맨 끝에 오게(rk = 읽는 차례)"""
    for e in els: e["rk"] = 99
    return els


def ring(p, x, y, w, h, c=ORG, g=8, sw=6, **kw):
    """초점 표시 — 부품 둘레에 띄운 선"""
    o = dict(anim="zoom", dur=0.4); o.update(kw)
    return S(p, x - g, y - g, w + 2 * g, h + 2 * g, "transparent", radius=14, stroke=c, sw=sw, **o)


def num(p, x, y, n, c=ORG, **kw):
    o = dict(anim="pop", dur=0.35, rd=0); o.update(kw)
    return T(p, x, y, 48, 48, str(n), fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=24, pad=0, lh=1.0, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 032 · UI · UX · 2026. 12. 27.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1000, 380, "마우스를<br>치워도<br>됩니까", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 900, 100, "누구나 읽게 —<br>마우스 없이, 소리로, 크게 봐도 되는 화면의 기준", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, (a, b) in enumerate([("키보드로", "어디인지 보인다"), ("소리로", "그림도 말이 된다"), ("크게", "잘리지 않는다")]):
        y = 200 + k * 210; o = dict(anim="rise", dur=0.5, delay=round(0.5 + k * 0.2, 2))
        els += [S(p, 1140, y, 640, 170, "#22334F", radius=16, **o), T(p, 1180, y, 250, 170, a, fs=46, color=WHITE, weight=900, valign="middle", lh=1.0, **o), T(p, 1440, y, 320, 170, b, fs=30, color="#C9D3E3", weight=600, valign="middle", lh=1.3, **o)]
    els += [ring(p, 1140, 200, 640, 170, delay=1.4), T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 9회차. 갈래 U7 「누구나 읽게」 — 사용자가 지정한 주제다.\n[앞 회차와 다른 점] 색 대비 · 색각 이상은 010 · 014, 본문 바로가기 링크는 018, 알림 읽어 주기는 024 · 025, 눌리는 크기는 030, 손짓 대신할 길은 031 에 있다. 여기서는 되풀이하지 않는다.\n[우리 판단] 세 갈래와 표지 문구.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 손 · 귀 · 눈") + [D.H1(p, "세 가지 길로 다 끝나면 누구나 쓰는 화면입니다")]
    cols = [("손", "키보드만으로", "마우스를 못 쓸 때", ["모든 단추에 갈 수 있다", "지금 어디인지 보인다", "들어간 창에서 나올 수 있다"], ORG),
            ("귀", "소리로 들어도", "화면을 못 볼 때", ["그림마다 설명 글이 있다", "들리는 차례가 뜻과 맞는다", "제목만 들어도 줄거리가 된다"], NAVY),
            ("눈", "크게 봐도", "작은 글 · 움직임이 힘들 때", ["200%로 키워도 다 보인다", "옆으로 밀지 않고 읽는다", "움직임을 끌 수 있다"], NAVY)]
    for k, (t, kk, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})), D.tag(p, x + 28, 266, 100, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 510, 90, kk, fs=54, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 28, 424, 497, 50, d, fs=29, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 440, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "따로 만드는 화면이 아니라, 같은 화면에 길을 더 내는 일입니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 아홉 줄 가운데 우리 자료가 지금 지키는 것에 손가락을 꼽아 보게 한다.\n[클릭] 1 세 길, 2 기준 셋씩, 3 결론 띠.\n[사실 — WCAG 2.2 해설 원문] 손: 2.1.1 키보드 · 2.4.7 초점 보임 · 2.1.2 갇히지 않기 / 귀: 1.1.1 대체 글 · 1.3.2 뜻이 통하는 차례 · 2.4.6 제목 / 눈: 1.4.4 글자 200% · 1.4.10 다시 흐르기 · 2.3.3 움직임.\n[우리 판단] 손 · 귀 · 눈으로 묶은 틀과 결론 띠.\n" + SRC + "\n" + SCOPE)


@D.add
def why(n, N):
    p = "wy"; els = D.chrome(n, N, "왜 하나 — 사람과 법") + [D.H1(p, "공공 누리집에서는 배려가 아니라 의무입니다")]
    ps = [("보이지 않아 소리로 듣는다", "그림 설명 글 · 읽는 차례"), ("손을 다쳐 마우스를 못 쓴다", "키보드 · 초점 표시"), ("작은 글씨가 안 보인다", "크게 봐도 안 잘리기"), ("움직임을 보면 어지럽다", "움직임 줄이기")]
    for k, (a, b) in enumerate(ps):
        y = 240 + k * 159; dl = round(k * 0.08, 2)
        els += [D.card(p, 110, y, 830, 145, anim="rise", dur=0.45, delay=dl), S(p, 110, y, 12, 145, NAVY, shape="rect", radius=0, anim="fade", delay=dl), T(p, 150, y + 20, 770, 52, a, fs=33, color=NAVY, weight=900, lh=1.2, anim="fade", delay=dl), T(p, 150, y + 80, 770, 46, "→ " + b, fs=27, color=ORG, weight=800, lh=1.2, anim="fade", delay=dl)]
    els += [D.card(p, 980, 240, 830, 622, step=1, anim="rise", dur=0.5, stroke=ORG, sw=3), D.tag(p, 1012, 268, 150, "지금 법", fill=ORG, step=1, anim="fade"),
            T(p, 1012, 326, 766, 60, "디지털포용법 제19조", fs=40, color=NAVY, weight=900, lh=1.2, step=1, anim="fade"),
            T(p, 1012, 398, 766, 190, "<b>국가기관등</b>은 디지털취약계층이 어려움 없이 쓰도록<br><b>웹사이트 · 앱 · 무인정보단말기 · 전자출판물</b>의<br>접근성을 보장하여야 한다. <span style=\"color:#5B6880\">(간추림)</span>", fs=29, color=INK, weight=600, lh=1.55, step=1, anim="fade", delay=0.1),
            S(p, 1012, 604, 766, 3, LINE, shape="rect", radius=0, step=2, anim="wipe"),
            T(p, 1012, 624, 766, 50, "근거를 적을 때 조심할 것", fs=29, color=ORG, weight=900, lh=1.2, step=2, anim="fade"),
            T(p, 1012, 680, 766, 160, "예전 근거였던 지능정보화 기본법 제46조는<br>삭제되어 <b>2026. 1. 22.부터 효력이 없습니다.</b><br>옛 공문을 베끼면 없는 조문을 적게 됩니다.", fs=28, color=INK, weight=600, lh=1.5, step=2, anim="fade")]
    els += D.band(p, "오늘 멀쩡한 사람도 손을 다치면 내일 필요합니다", 3)
    return D.slide("why", els, D.light_bg(n),
        "[말할 내용] 장애가 있는 사람만의 이야기가 아니다. 마우스 고장 · 붕대 감은 손 · 돋보기 · 밝은 햇빛도 같은 길을 쓴다.\n[클릭] 1 지금 법, 2 삭제된 조문, 3 결론 띠.\n"
        "[법 — 국가법령정보센터 자료, 2026-12-27 확인] 디지털포용법(시행 2026. 1. 22.) 제19조 제1항: 국가기관등은 다음 각 호의 지능정보서비스 및 지능정보제품을 제공할 때 디지털취약계층이 어려움 없이 이용할 수 있도록 접근성을 보장하여야 한다(1. 웹사이트 2. 이동통신단말장치에 설치되는 응용 소프트웨어 3. 무인정보단말기 4. 전자출판물 5. 그 밖에 대통령령으로 정하는 것). 제4항: 종류 · 지침은 과학기술정보통신부장관이 고시한다.\n"
        "[법] 지능정보화 기본법 제46조: 2025. 1. 21. 공포된 개정으로 삭제, 2026. 1. 22. 시행. 그전(2025. 6. 1. 기준 시행본)에는 ‘장애인ㆍ고령자 등의 지능정보서비스 접근 및 이용 보장’ 조항으로 웹사이트 · 앱 · 무인정보단말기 · 전자출판물의 접근성 보장을 정하고 있었다.\\n[확인 필요] 용어의 뜻은 지능정보화 기본법을 따른다(디지털포용법 제2조 제2항). 우리 학교가 ‘국가기관등’에 드는지는 그 법의 정의로 확인하고 쓴다.\\n"
        "[법] 장애인차별금지법 제21조 제1항: 생산 · 배포하는 전자정보와 비전자정보에 장애인이 동등하게 접근 · 이용하도록 필요한 수단을 제공하여야 한다. 제3항: 공공기관 등은 자신이 주최 · 주관하는 행사에서 수어 통역 등 필요한 지원을 하여야 한다. 구체적인 범위는 대통령령.\n"
        "[확인 필요] 교육용 발표 자료나 내부 화면에 이 조문이 어디까지 걸리는지, 지금 고시의 이름과 판은 확인하지 못했다. 공문에 쓰기 전에 원문을 다시 본다.\n[우리 판단] 왼쪽 네 상황과 짝지음, 결론 띠.\n" + SRC)


@D.add
def keys(n, N):
    p = "ky"; els = D.chrome(n, N, "손 1 — 키보드로 쓰기") + [D.H1(p, "글쇠 다섯이면 화면 하나를 다 씁니다")]
    K = [("Tab", 180, "다음으로", "Shift 와 함께 누르면 되돌아간다"), ("Enter", 200, "연다 · 실행한다", "링크와 단추"), ("Space", 300, "켜고 끈다", "체크 상자 · 단추"), ("화살표 ↑↓", 270, "안에서 고른다", "목록 · 동그라미 · 탭"), ("Esc", 160, "닫고 나온다", "작은 창 · 펼친 메뉴")]
    for k, (t, w, a, b) in enumerate(K):
        y = 244 + k * 126; dl = round(k * 0.1, 2)
        els += [D.card(p, 110, y, 1040, 114, anim="rise", dur=0.45, delay=dl)] + key(p, 290 - w // 2, y + 14, w, t, h=76, delay=dl, rk=k + 1) + [T(p, 470, y, 300, 114, a, fs=33, color=NAVY, weight=900, valign="middle", lh=1.15, anim="fade", delay=dl, rk=k + 1), T(p, 780, y, 356, 114, b, fs=26, color=INK, weight=600, valign="middle", lh=1.35, anim="fade", delay=dl, rk=k + 1)]
    els += [D.card(p, 1180, 244, 630, 618, step=1, anim="rise", dur=0.5, stroke=ORG, sw=3), T(p, 1212, 268, 566, 50, "마우스를 치우고 해 보기", fs=34, color=ORG, weight=900, lh=1.2, step=1, anim="fade", rk=8)]
    for j, s in enumerate(["Tab 만 눌러 끝까지 가 본다", "가지 못한 단추를 적는다", "어디인지 안 보인 순간을 적는다", "작은 창을 열고 Esc 로 나온다", "신청 하나를 끝까지 마친다"]):
        els += [num(p, 1212, 348 + j * 98, j + 1, c=NAVY, step=1, delay=round(0.1 + j * 0.06, 2)), T(p, 1278, 342 + j * 98, 510, 60, s, fs=28, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=round(0.1 + j * 0.06, 2), rk=9)]
    els += last(D.band(p, "마우스를 치우면 고칠 곳이 바로 보입니다", 2))
    return D.slide("keys", els, D.light_bg(n),
        "[말할 내용] 실제로 신청 화면 하나를 띄우고 교육생 앞에서 마우스를 치워 본다.\n[클릭] 1 해 보기 다섯, 2 결론 띠.\n[언제 쓰나] 화면을 받은 날 · 내보내기 전. [피할 때] 자동 검사 도구 점수만 보고 끝내기.\n[Claude 에게 시킬 말] 이 화면을 Tab · Enter · Space · 화살표 · Esc 만으로 끝까지 쓸 수 있는지 차례대로 점검해서, 가지 못하는 단추를 표로 뽑고 고쳐 줘.\n"
        "[사실 — WCAG 2.1.1 해설 원문] 되도록 모든 내용을 키보드로 쓸 수 있게 한다. 보지 못하는 사람뿐 아니라 다른 입력 장치를 쓰는 사람에게도 필요하다. 등급 A(가장 기본).\n[사실 — KRDS 디지털 포용 원문] 모든 버튼은 키보드로 접근하고 조작할 수 있게 한다. 메뉴 · 달력 · 표 목록 · 스위치도 같다.\n[사실 — 닐슨 노먼 그룹 원문] Tab · Shift+Tab 으로 옮기고 Enter 로 들어가며, 펼친 목록 안에서는 화살표로 고른다.\n[정확히] Space 와 화살표의 쓰임은 부품마다 조금 다르다. 화면의 짝은 흔한 약속을 간추린 것이다(우리 판단).\n" + SRC)


@D.add
def focus(n, N):
    p = "fc"; els = D.chrome(n, N, "손 2 — 초점 표시") + [D.H1(p, "지금 있는 곳에는 또렷한 테두리가 있어야 합니다")]
    els += mock(p, "견본 — Tab 을 눌러 [신청하기]까지 온 화면(가상)")
    def form(y, st):
        o = dict(step=st) if st else {}
        return row(p, 170, y, 350, "이름", **o) + row(p, 540, y, 350, "소속", **o) + [btn(p, 170, y + 84, 220, "신청하기", h=68, **o), btn(p, 410, y + 84, 160, "취소", f=PALE, c=NAVY, h=68, **o)]
    els += [cap(p, 140, 306, 800, "테두리를 지움 — 어디인지 모른다", False)] + form(360, 0)
    els += [cap(p, 140, 556, 800, "띄운 테두리 — 바로 보인다", True, step=1)] + form(618, 1) + [ring(p, 170, 702, 220, 68, step=1, delay=0.4), T(p, 600, 690, 330, 160, "목표는 굵기 2 이상,<br>대비 3 대 1 이상,<br>조금 띄워서", fs=26, color=ORG, weight=800, valign="middle", lh=1.45, step=1, anim="fade", delay=0.5)]
    els += panel(p, "누를 수 있는 모든 것. 브라우저가 그려 주는 테두리가 마음에 안 들면, 지우지 말고 우리 색으로 바꿔 그린다.",
                 "‘보기 싫다’며 테두리 지우기. 바탕색만 살짝 바꾸기. 잠깐 보이다 사라지기. 고정된 머리줄 밑에 가려지기.",
                 "키보드로 옮길 때 보이는 초점 테두리를 모든 단추 · 링크 · 칸에 넣어 줘. 굵기 3px, 2px 띄우고, 바탕과 대비 3:1 이상으로.")
    els += D.band(p, "초점 표시를 지우는 것은 마우스 화살표를 숨기는 것과 같습니다", 3)
    return D.slide("focus", els, D.light_bg(n),
        "[말할 내용] 마우스 화살표가 안 보이는 화면을 써 보라고 하면 바로 이해한다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — WCAG 2.4.7 해설 원문] 키보드 초점이 어디 있는지 알 수 있어야 한다. 표시는 시간이 지나 사라지면 안 된다. 등급 AA.\n[사실 — WCAG 2.4.13 해설 원문] 표시 넓이는 부품 둘레 2픽셀 굵기 이상, 초점이 있을 때와 없을 때의 대비는 3:1 이상. 이것은 가장 높은 등급 AAA 라서 의무 기준이 아니라 목표로 삼는다.\n[사실 — WCAG 2.4.11 해설 원문] 고정 머리줄 · 고정 바닥줄 · 떠 있는 알림이 초점이 있는 부품을 완전히 가리면 안 된다. 등급 AA.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 초점 표시를 없애는 것은 키보드 사용자에게 치명적이다. 마음에 안 들면 없애지 말고 누리집에 어울리는 모양으로 바꾼다. 마우스 화살표 없이 인터넷을 쓰는 것에 빗댔다 — 결론 띠는 이 비유를 우리말로 풀어 쓴 것이다.\n[사실 — KRDS 원문] 버튼 · 탭 · 체크박스 · 달력의 키보드 초점을 명확하게 표시한다.\n[우리 판단] 굵기 3 · 띄움 2 라는 구체 값.\n[함께 볼 것] 단추의 다섯 상태는 030.\n" + SRC)


@D.add
def order(n, N):
    p = "od"; els = D.chrome(n, N, "손 3 — 옮겨 가는 차례") + [D.H1(p, "눈으로 읽는 차례와 Tab 의 차례가 같아야 합니다")]
    els += mock(p, "견본 — 같은 신청 화면, 숫자는 Tab 을 누를 때 가는 차례")
    for k, (nums, ok, t) in enumerate([((1, 4, 2, 5, 3), False, "뒤죽박죽 — 신청이 먼저 나온다"), ((1, 2, 3, 4, 5), True, "위에서 아래로, 왼쪽에서 오른쪽으로")]):
        x = 140 + k * 410; o = dict(step=1) if k else {}
        els += [T(p, x, 306, 390, 76, ("○ " if ok else "× ") + t, fs=24, color=GRN if ok else RED, weight=800, align="center", valign="middle", lh=1.3, anim="fade", **o)]
        for j, s in enumerate(["이름", "소속", "교육 날짜", "안내 확인", "신청하기"]):
            y = 396 + j * 90
            els += (row(p, x + 64, y, 316, s, h=70, **o) if j < 4 else [btn(p, x + 64, y, 316, s, h=70, **o)]) + [num(p, x + 4, y + 11, nums[j], c=GRN if ok else RED, delay=round(0.2 + nums[j] * 0.15, 2), **o)]
    els += panel(p, "두 단으로 놓은 양식, 팝업, 카드 목록. 화면에서 자리를 옮길 때마다 Tab 의 차례도 함께 본다.",
                 "보이는 자리만 바꾸고 속 차례는 그대로 두기. 차례 번호를 억지로 매겨 맞추기.",
                 "이 화면에서 Tab 을 누를 때 가는 차례를 번호로 적어 줘. 눈으로 읽는 차례와 다르면 화면을 만든 차례 자체를 고쳐 줘.")
    els += D.band(p, "차례가 틀리면 빈칸을 남긴 채 신청을 누르게 됩니다", 3)
    return D.slide("order", els, D.light_bg(n),
        "[말할 내용] 왼쪽 숫자를 손가락으로 따라가게 한다. 어디서 길을 잃는지 바로 안다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — WCAG 2.4.3 해설 원문] 차례대로 옮겨 갈 때 내용의 뜻과 맞는 차례로 만나야 한다. 꼭 한 가지일 필요는 없다 — 표는 줄 따라가도, 칸 따라가도 뜻이 통하면 된다. 등급 A.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 대부분은 화면 배치를 따라 위에서 아래, 왼쪽에서 오른쪽으로 간다.\n[사실 — KRDS 원문] 키보드 초점은 메뉴의 계층 순서대로 이동하고, 모달(작은 창)과 그 안의 초점 차례를 논리적으로 둔다.\n[우리 판단] 견본과 결론 띠, ‘번호를 억지로 매기지 않는다’는 권고.\n" + SRC)


@D.add
def trap(n, N):
    p = "tr"; els = D.chrome(n, N, "손 4 — 들어가고 나오기") + [D.H1(p, "작은 창은 들어가면 안에, 닫으면 제자리로 갑니다")]
    els += mock(p, "견본 — [자세히] 단추로 작은 창을 여는 세 순간")
    X = [140, 416, 692]
    for k, t in enumerate(["1  누른다", "2  창 안으로", "3  제자리로"]):
        x = X[k]; o = dict(step=k) if k else {}
        els += [T(p, x, 312, 260, 44, t, fs=29, color=NAVY, weight=900, align="center", lh=1.2, anim="fade", **o), S(p, x, 368, 260, 310, PALE, radius=12, stroke=LINE, sw=2, anim="fade", **o)]
        for j in range(2): els.append(S(p, x + 24, 396 + j * 34, 212 - j * 50, 16, GRY2, shape="rect", radius=8, anim="fade", **o))
        els.append(btn(p, x + 24, 590, 130, "자세히", h=60, **o))
        if k == 1: els += [S(p, x + 18, 420, 224, 150, WHITE, radius=12, stroke=NAVY, sw=3, anim="rise", dur=0.4, delay=0.2, **o), T(p, x + 36, 432, 190, 44, "준비물 안내", rd=0, fs=25, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.25, **o), btn(p, x + 36, 494, 120, "닫기", f=NAVY, h=56, delay=0.25, **o), ring(p, x + 36, 494, 120, 56, g=6, delay=0.5, **o)]
        else: els.append(ring(p, x + 24, 590, 130, 60, g=6, delay=0.4, **o))
        els.append(T(p, x, 694, 260, 150, ["초점은 [자세히]에", "초점이 창 안으로.<br>뒤 화면으로는<br>새지 않는다", "Esc 나 [닫기] 뒤<br>눌렀던 단추로<br>돌아온다"][k], fs=25, color=ORG if k else INK, weight=700, align="center", lh=1.45, anim="fade", **o))
    x = 1000
    els += [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5), D.tag(p, x + 24, 262, 170, "언제 쓰나\u200b\u200b\u200b\u200b\u200b\u200b\u200b\u200b", fill=NAVY, step=1, anim="fade"), T(p, x + 24, 312, 762, 124, "작은 창 · 펼친 메뉴 · 영상 틀 · 달력처럼 안으로 들어가는 모든 부품. 나오는 길을 먼저 만든다.", fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade"),
            D.tag(p, x + 24, 446, 150, "피할 때\u200b\u200b\u200b\u200b\u200b\u200b\u200b\u200b", fill=RED, step=1, anim="fade"), T(p, x + 24, 496, 762, 124, "마우스로 × 를 눌러야만 닫히는 창. 닫은 뒤 화면 맨 위로 튕기기. 창이 떠 있는데 뒤 화면이 눌리기.", fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade"),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말\u200b\u200b\u200b\u200b\u200b\u200b\u200b\u200b", fill=ORG, step=2, anim="fade"), D.code(p, x + 24, 680, 762, 172, "작은 창이 열리면 초점을 창 안으로 옮기고, Esc 로 닫히게 해 줘. 닫으면 처음 누른 단추로 초점을 돌려줘.", fs=24, step=2, anim="rise", dur=0.5)]
    els += D.band(p, "들어갔는데 못 나오면 처음부터 다시 해야 합니다", 3)
    return D.slide("trap", els, D.light_bg(n),
        "[말할 내용] 문이 안에서 안 열리는 방에 빗댄다.\n[클릭] 1 창 안으로 + 언제 · 피할 때, 2 제자리로 + 시킬 말, 3 결론 띠.\n"
        "[사실 — WCAG 2.1.2 해설 원문] 키보드로 들어간 곳은 키보드만으로 나올 수 있어야 한다. 화살표 · Tab · 흔한 나가기 방법(Esc 가 흔한 예)이 아닌 다른 방법이 필요하면 그 방법을 알려 준다. 등급 A.\n[사실 — KRDS 원문] 모달과 그 안의 초점 차례를 논리적으로 두고, 닫기 버튼은 모달의 가장 마지막 요소로 둔다.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 팝업으로 들어가고 나올 수 있어야 하며, 닫지 못하면 그 안에 갇힌다.\n[우리 판단] 닫은 뒤 ‘누른 단추로 돌아온다’는 흔히 권하는 방식이며, 이번에 읽은 원문에 그대로 적힌 문장은 아니다.\n[함께 볼 것] 아래에서 올라오는 판은 024.\n" + SRC)


@D.add
def alttree(n, N):
    p = "at"; els = D.chrome(n, N, "귀 1 — 그림 설명 글을 넣을까") + [D.H1(p, "그림마다 네 가지만 차례로 물으면 됩니다")]
    Q = [("그림 속에 글자가 있나", "그 글자를 그대로 옮긴다", "옆에 같은 글이 있으면 비워 둔다"), ("단추나 링크로 쓰이나", "누르면 일어날 일을 쓴다", "‘돋보기’가 아니라 ‘찾기’"),
         ("내용에 뜻을 보태나", "그 뜻을 짧게 쓴다", "그래프는 결론까지"), ("그냥 꾸밈인가", "빈칸으로 두고 건너뛰게 한다", "무늬 · 배경 · 구분선")]
    for k, (q, a, e) in enumerate(Q):
        y = 240 + k * 159; dl = round(k * 0.1, 2); c = ORG if k == 2 else NAVY
        els += [S(p, 110, y, 640, 145, c, radius=16, anim="rise", dur=0.45, delay=dl), T(p, 210, y, 530, 145, q + "?", fs=36, color=WHITE, weight=900, valign="middle", lh=1.15, anim="fade", delay=dl, rk=k + 1), T(p, 134, y + 46, 52, 52, str(k + 1), rd=0, fs=28, color=c, weight=900, align="center", valign="middle", fill=WHITE, radius=26, pad=0, lh=1.0, anim="fade", delay=dl),
                T(p, 756, y, 100, 145, "예 →", rd=0, fs=28, color=c, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl),
                D.card(p, 866, y, 944, 145, step=1, anim="rise", dur=0.45, delay=dl, **(dict(stroke=ORG, sw=3) if k == 2 else {})), T(p, 898, y + 18, 890, 54, a, fs=32, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1), T(p, 898, y + 80, 890, 46, e, fs=27, color=INK, weight=600, lh=1.2, step=1, anim="fade", delay=dl, rk=k + 1)]
    els += last(D.band(p, "빈칸도 답입니다 — 꾸밈 그림까지 읽어 주면 더 헤맵니다", 2))
    return D.slide("alttree", els, D.light_bg(n),
        "[말할 내용] 대체 글(대체 텍스트) = 그림이 안 보일 때 대신 읽어 주는 짧은 글. 화면에는 안 보이고 속에 적힌다.\n[클릭] 1 답 넷, 2 결론 띠.\n[언제 쓰나] 그림을 넣는 순간. [피할 때] 모든 그림에 억지로 설명 달기, 파일 이름을 그대로 두기.\n[Claude 에게 시킬 말] 이 자료의 그림을 모두 뽑아 ‘글자 · 단추 · 뜻 · 꾸밈’으로 나누고, 그림마다 넣을 설명 글을 표로 보여 줘.\n"
        "[사실 — W3C WAI 갈림길 원문] 글자가 있나 → 단추 · 링크인가 → 뜻을 보태나 → 꾸밈인가의 차례로 묻는다. 같은 글이 옆에 있거나 꾸밈이면 비워 둔다. 모든 경우를 다루지는 못한다고 적혀 있다.\n[사실 — KRDS 원문] 장식용 이미지를 뺀 모든 이미지에 대체 텍스트를 제공한다. 이름이 적힌 아이콘 버튼의 그림에는 따로 넣지 않는다(두 번 읽히므로 — 까닭은 우리 풀이). 가능한 한 글자가 든 그림을 쓰지 않는다.\n[사실 — WCAG 1.1.1 해설 원문] 등급 A.\n[우리 판단] 네 물음의 우리말, 예, 결론 띠.\n" + SRC)


@D.add
def altwrite(n, N):
    p = "aw"; els = D.chrome(n, N, "귀 2 — 설명 글 쓰기") + [D.H1(p, "그림 이름이 아니라 그림이 하려는 말을 씁니다")]
    els += [D.card(p, 110, 240, 640, 630, anim="fade", dur=0.4), T(p, 136, 256, 590, 40, "견본 — 기수별 수료 인원(가상 숫자)", fs=24, color=MUT, weight=700, anim="fade")]
    for k, (t, v) in enumerate([("1기", 18), ("2기", 21), ("3기", 30)]):
        x = 190 + k * 180; h = v * 13; c = ORG if k == 2 else BLU
        els += [S(p, x, 780 - h, 120, h, c, shape="rect", radius=0, anim="rise", dur=0.5, delay=round(0.1 + k * 0.1, 2)), T(p, x - 20, 780 - h - 54, 160, 48, f"{v}명", rd=0, fs=30, color=c if k == 2 else NAVY, weight=900, align="center", lh=1.2, anim="fade", delay=0.4), T(p, x - 20, 794, 160, 44, t, rd=0, fs=27, color=INK, weight=700, align="center", lh=1.2, anim="fade")]
    els.append(S(p, 160, 780, 540, 3, NAVY, shape="rect", radius=0, anim="fade"))
    W = [("×", "“그림1.png”", "파일 이름 — 들어도 아무것도 모른다", RED), ("△", "“기수별 수료 인원 막대그래프”", "무엇인지는 알지만 내용을 모른다", "#A66A00"), ("○", "“수료 인원은 1기 18명, 2기 21명, 3기 30명으로<br>3기가 가장 많다”", "그림을 안 봐도 같은 결론에 닿는다", GRN)]
    for k, (m, s, d, c) in enumerate(W):
        y = [240, 412, 584][k]; h = [156, 156, 286][k]
        els += [D.card(p, 780, y, 1030, h, step=k + 1, anim="rise", dur=0.45, stroke=c, sw=3), T(p, 804, y + 26, 60, 60, m, fs=44, color=c, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade"), T(p, 884, y + 22, 900, 110 if k == 2 else 56, s, fs=33, color=NAVY, weight=800, lh=1.45, step=k + 1, anim="fade"),
                T(p, 884, y + (140 if k == 2 else 88), 900, 46, d, fs=27, color=c, weight=700, lh=1.2, step=k + 1, anim="fade")]
    els.append(T(p, 884, 786, 900, 60, "숫자가 많은 그래프는 본문이나 표에도 같은 내용을 싣는다", fs=26, color=INK, weight=600, valign="middle", lh=1.3, step=3, anim="fade"))
    els += D.band(p, "전화로 설명한다고 생각하고 한 문장으로 씁니다", 4)
    return D.slide("altwrite", els, D.light_bg(n),
        "[말할 내용] 눈을 감게 하고 세 문장을 차례로 읽어 준다. 세 번째에서 그래프가 그려진다.\n[클릭] 1 파일 이름, 2 종류만, 3 결론까지, 4 결론 띠.\n[언제 쓰나] 그래프 · 도식 · 현장 사진. [피할 때] 본문에 이미 같은 숫자와 결론이 있을 때 — 그때는 짧게 ‘아래 표와 같은 내용’이면 된다.\n[Claude 에게 시킬 말] 이 그래프를 안 보고도 같은 결론에 닿도록 설명 글을 한 문장으로 써 줘. 숫자와 가장 큰 차이를 넣고, ‘그래프’라는 말로 시작하지 마.\n"
        "[사실 — W3C WAI 갈림길 원문] 뜻을 보태는 단순한 그림은 그 뜻이 전해지게 짧은 설명을 쓴다. 그래프나 복잡한 정보는 그 안의 내용을 같은 쪽의 다른 곳에도 싣는다.\n[가상] 1기 18 · 2기 21 · 3기 30 은 견본용 숫자이며 실제 수료 인원이 아니다.\n[우리 판단] 세 단계 비교, 막대 셋처럼 간단한 그래프는 한 문장에 담아도 된다는 것, 전화 비유.\n" + SRC)


@D.add
def reading(n, N):
    p = "rd"; els = D.chrome(n, N, "귀 3 — 들리는 차례") + [D.H1(p, "글상자를 놓은 차례대로 소리가 나옵니다")]
    els += mock(p, "견본 — 같은 안내문, 번호는 읽어 주는 차례")
    for k, (nums, ok, t) in enumerate([((4, 2, 1, 3), False, "만든 차례대로 — 뜻이 끊긴다"), ((1, 2, 3, 4), True, "제목 → 언제 → 어디서 → 준비물")]):
        x = 140 + k * 410; o = dict(step=1) if k else {}
        els += [T(p, x, 306, 390, 60, ("○ " if ok else "× ") + t, fs=24, color=GRN if ok else RED, weight=800, align="center", valign="middle", lh=1.3, anim="fade", **o), S(p, x + 20, 376, 350, 330, WHITE, radius=10, stroke=LINE, sw=2, anim="fade", **o)]
        for j, (s, y, h, f, c, fs) in enumerate([("드론 교육 안내", 396, 74, NAVY, WHITE, 28), ("언제 — 1월 5일", 486, 60, PALE, INK, 25), ("어디서 — 강당", 558, 60, PALE, INK, 25), ("준비물 — 신분증", 630, 60, PALE, INK, 25)]):
            els += [T(p, x + 36, y, 318, h, s, rd=0, fs=fs, color=c, weight=800, valign="middle", fill=f, radius=8, pad=16, lh=1.0, anim="fade", **o), num(p, x + 338, y + (h - 48) // 2, nums[j], c=GRN if ok else RED, delay=round(0.2 + nums[j] * 0.15, 2), **o)]
    els += [T(p, 140, 726, 800, 124, "× “어디서 강당 · 언제 1월 5일 · 준비물 신분증 · 드론 교육 안내”<br>○ “드론 교육 안내 · 언제 1월 5일 · 어디서 강당 · 준비물 신분증”", fs=25, color=NAVY, weight=700, valign="middle", lh=1.7, fill=PALE, radius=12, pad=18, step=1, anim="fade", delay=0.4)]
    els += panel(p, "글상자를 여럿 놓은 슬라이드 · 표로 짠 안내문 · 두 단 문서. 다 만든 뒤 차례를 한 번 훑는다.",
                 "글씨만 크게 해 제목처럼 보이게 하기 — 소리로는 본문과 똑같다. 띄어쓰기로 칸 맞추기(‘일 시’).",
                 "이 자료를 화면 읽기 프로그램이 읽는 차례대로 글만 뽑아 줘. 뜻이 끊기는 곳을 표시하고, 큰 글씨는 진짜 제목으로 바꿔 줘.")
    els += D.band(p, "글만 뽑아 읽었을 때 말이 되면 소리로도 말이 됩니다", 3)
    return D.slide("reading", els, D.light_bg(n),
        "[말할 내용] 아래 두 문장을 소리 내어 읽어 준다. 첫 번째는 무슨 안내인지 끝에 가서야 안다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — WCAG 1.3.2 해설 원문] 읽는 차례가 뜻에 영향을 주면, 뜻이 통하는 차례를 적어도 하나는 프로그램이 알 수 있어야 한다. 등급 A.\n[사실 — WCAG 2.4.6 해설 원문] 제목이 또렷하면 찾는 내용을 더 쉽게 찾고 내용 사이의 관계를 안다. 등급 AA.\n[사실 — KRDS 원문] 콘텐츠의 선형화(차례대로 늘어놓아도 뜻이 통하기)를 여러 부품에서 요구하고, 데이터의 구조를 표에 알맞게 반영하라고 한다.\n[정확히] 결론 문장과 제목은 슬라이드 · 웹의 일반적인 동작을 풀어 쓴 것이다. 프로그램마다 차례를 정하는 방식이 달라, 실제로는 들어 봐야 안다.\n[가상] 1월 5일 · 강당은 견본용이다.\n[우리 판단] 견본, ‘일 시’처럼 낱말 사이를 띄우면 두 낱말로 읽힐 수 있다는 지적.\n" + SRC)


@D.add
def zoom(n, N):
    p = "zm"; els = D.chrome(n, N, "눈 1 — 크게 보기") + [D.H1(p, "두 배로 키워도 잘리지 않고, 옆으로 밀지 않습니다")]
    els += mock(p, "견본 — 같은 안내 화면을 크게 키움")
    els += [cap(p, 130, 306, 400, "그대로 커짐 — 잘린다", False), S(p, 150, 356, 360, 420, WHITE, radius=12, stroke=NAVY, sw=4, anim="fade"),
            T(p, 170, 376, 336, 70, "신청은 1월 3", rd=0, fs=52, color=NAVY, weight=900, lh=1.2, anim="fade"), T(p, 170, 462, 336, 70, "늦으면 다음", rd=0, fs=52, color=NAVY, weight=900, lh=1.2, anim="fade"),
            S(p, 166, 742, 328, 16, GRY2, radius=8, anim="fade"), S(p, 166, 742, 130, 16, RED, radius=8, anim="wipe", dur=0.5), T(p, 130, 788, 400, 60, "줄마다 옆으로 밀어야 읽는다", fs=25, color=RED, weight=700, align="center", valign="middle", lh=1.2, anim="fade")]
    els += [cap(p, 550, 306, 400, "줄이 다시 흐름 — 다 읽힌다", True, step=1), S(p, 570, 356, 360, 420, WHITE, radius=12, stroke=NAVY, sw=4, step=1, anim="fade"),
            T(p, 590, 372, 330, 390, "신청은<br>1월 3일까지,<br>늦으면<br>다음 기수로<br>넘어갑니다", rd=0, fs=52, color=NAVY, weight=900, lh=1.4, step=1, anim="fade"), T(p, 550, 788, 400, 60, "아래로만 내려 읽는다", fs=25, color=GRN, weight=700, align="center", valign="middle", lh=1.2, step=1, anim="fade")]
    els += panel(p, "안내문 · 신청 화면 · 누리집. 글자 200%, 화면 400%(또는 폭 320)에서 한 번씩 본다. 지도와 넓은 표는 예외다.",
                 "손가락으로 키우기를 막아 두기. 높이를 못 박은 상자. 글을 그림으로 넣기 — 키우면 흐려지고 줄이 안 바뀐다.",
                 "글자를 200%로, 화면 폭을 320으로 줄였을 때 잘리거나 옆으로 밀어야 하는 곳을 찾아 고쳐 줘. 확대를 막는 설정은 빼 줘.")
    els += D.band(p, "인터넷 창에서 Ctrl 과 + 를 여러 번 누르면 바로 확인됩니다", 3)
    return D.slide("zoom", els, D.light_bg(n),
        "[말할 내용] 브라우저에서 Ctrl 을 누른 채 + 를 여러 번 누른다. 되돌리기는 Ctrl 과 0.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — WCAG 1.4.4 해설 원문] 자막과 글자 그림을 빼고, 글자를 200%까지 키워도 내용과 기능을 잃지 않는다. 등급 AA.\n[사실 — WCAG 1.4.10 해설 원문] 위아래로 읽는 내용은 폭 320 에서 두 방향으로 밀지 않고 볼 수 있어야 한다. 폭 1280 화면을 400%로 키운 것과 같다. 지도 · 표처럼 두 방향 배치가 꼭 필요한 것은 예외. 등급 AA.\n[우리 판단] 견본, ‘확대를 막지 않는다’는 권고, 결론 띠. 견본의 날짜는 가상이다.\n[구분] 휴대폰 배치는 021 · 031, 넓은 표는 028.\n" + SRC)


@D.add
def motion(n, N):
    p = "mo"; els = D.chrome(n, N, "눈 2 — 움직임") + [D.H1(p, "움직임은 끌 수 있고, 멈출 수 있어야 합니다")]
    cs = [("어지러운 움직임", "끌 수 있게", "크게 밀리고 커지는 효과는 ‘움직임 줄이기’를 켠 사람에게 보이지 않게 한다", "줄이기", NAVY),
          ("저절로 도는 것", "5<span style=\"font-size:44px\">초</span>", "5초 넘게 도는 배너 · 영상에는 멈춤 단추를 눈에 띄게 둔다", "멈춤", ORG),
          ("번쩍임", "3<span style=\"font-size:44px\">번</span>", "1초에 세 번 넘게 번쩍이는 것은 쓰지 않는다. 발작을 일으킬 수 있다", "금지", RED)]
    for k, (t, v, d, m, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 440, anim="rise", dur=0.5, delay=dl, stroke=c, sw=3), D.tag(p, x + 28, 266, 110, m, fill=c, anim="fade", delay=dl), T(p, x + 28, 326, 500, 50, t, fs=33, color=NAVY, weight=900, lh=1.2, anim="fade", delay=dl),
                T(p, x + 28, 386, 500, 120, v, fs=72 if k == 0 else 92, color=c, weight=900, valign="middle", lh=1.1, anim="fade", delay=dl), T(p, x + 28, 520, 500, 140, d, fs=27, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=dl)]
    els += [S(p, 110, 704, 1700, 166, SOFT, radius=16, stroke="#F2C9AE", sw=2, step=2, anim="rise", dur=0.45), T(p, 140, 718, 1640, 138, "강의에서는 — 효과를 고를 때 ‘떠오르기 · 번지기’처럼 <b>제자리에서 바뀌는 것</b>을 쓰고, 화면 전체가 도는 전환은 뺀다.<br>경광등이 번쩍이는 현장 영상은 <b>틀기 전에 미리 알린다.</b>", fs=28, color=INK, weight=600, valign="middle", lh=1.55, step=2, anim="fade", delay=0.1)]
    els += D.band(p, "멋있는 움직임도 누군가에게는 멀미입니다", 3)
    return D.slide("motion", els, D.light_bg(n),
        "[말할 내용] 휴대폰 설정에 ‘동작 줄이기’나 ‘애니메이션 삭제’가 있다는 것을 보여 준다(메뉴 이름은 기기마다 다름).\n[클릭] 1 풀이, 2 강의에서는, 3 결론 띠.\n[언제 쓰나] 장 넘김 · 배너 · 영상 배경을 넣을 때. [피할 때] 움직임을 껐을 때 내용까지 사라지게 만들기.\n[Claude 에게 시킬 말] 기기에서 움직임 줄이기를 켠 사람에게는 이동 · 확대 효과를 끄고 바로 보여 줘. 5초 넘게 저절로 도는 것에는 멈춤 단추를 넣어 줘.\n"
        "[사실 — WCAG 2.3.3 해설 원문] 사용자가 눌러서 생기는 움직임은, 꼭 필요한 것이 아니면 끌 수 있어야 한다. 어지럼 · 메스꺼움 · 두통이 생길 수 있고, 누워 쉬어야 할 만큼 심하기도 하다. 등급 AAA(목표).\n[사실 — WCAG 2.2.2 해설 원문] 저절로 시작해 5초 넘게 이어지고 다른 내용과 함께 나오는 움직임은 멈추거나 숨길 수 있어야 한다. 등급 A.\n[사실 — WCAG 2.3.1 해설 원문] 1초 동안 세 번을 넘게 번쩍이는 것을 두지 않는다. 면적 · 밝기가 기준 아래인 경우는 예외다. 등급 A.\n[사실 — KRDS 원문] 저절로 넘어가는 캐러셀은 정지 버튼을 누를 수 있는 첫 요소로 둔다.\n[확인 필요] 우리 현장 영상의 경광등이 기준을 넘는지는 재 보지 않았다.\n[우리 판단] 강의에서의 권고와 결론 띠.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "새로 만들 때 세 가지씩만 챙기면 됩니다")]
    cols = [("안내문 · 한글 문서", [("그림마다 설명 한 줄", "포스터 그림만 올리지 말고 글도 함께 싣는다"), ("제목은 제목 서식으로", "글씨만 키우지 않는다"), ("링크는 가는 곳 이름으로", "‘여기’ 대신 ‘신청서 내려받기’")], ORG),
            ("교안 · 강의", [("화면의 그림을 말로도", "‘보시는 것처럼’ 대신 무엇이 보이는지 말한다"), ("영상에는 자막", "소리를 못 듣는 자리도 있다"), ("글만 뽑아 읽어 보기", "차례와 빠진 말이 드러난다")], NAVY),
            ("TAESTEP 발표 화면", [("이미 되는 것", "키보드로 넘기기 · 움직임 줄이기 설정 따르기"), ("이미 되는 것", "휴대폰 세로에서 글을 따로 크게 읽기"), ("점검 거리", "그림에 설명 글을 넣는 칸이 없다 — 소리로는 그림이 빈 자리")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), T(p, x, 240, 553, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, fill=col, radius=18, pad=24, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t + "\u200b" * k, fs=30, color=ORG if t == "점검 거리" else NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "말로 설명한 강의는 뒷자리에서도, 녹음으로도 들립니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 완벽하게 하려다 안 하는 것보다, 새로 만드는 것부터 세 가지씩 챙기는 편이 낫다.\n[클릭] 1 안내문, 2 교안, 3 TAESTEP, 4 결론 띠.\n"
        "[확인한 것 — 저장소 코드, 2026-12-27] taestep/ts/play.js: 화살표 · PageDown · Space · Enter 로 넘기고 Home · End 로 처음 · 끝, 기기의 ‘움직임 줄이기’를 켜면 효과를 끈다. 휴대폰 세로에서는 글을 따로 보여 준다. taestep/ts/engine.js: 그림의 대체 글이 모두 빈칸으로 들어간다.\n[확인 필요] 화면 읽기 프로그램으로 발표 화면을 직접 들어 보지는 않았다. 앱은 바꾸지 않았다 — 그림 설명 칸을 넣을지는 사용자가 정한다.\n[사실 — KRDS 원문] 링크 글은 가는 곳을 알 수 있는 내용으로, 서로 다르게 쓴다.\n[확인 필요] 한글 프로그램에서 그림 설명 글을 넣는 메뉴 이름은 판마다 다를 수 있어 화면에 적지 않았다.\n[우리 판단] 세 칸의 내용과 결론 띠.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "길을 막는 여섯은 뺍니다")]
    xs = [("초점 테두리 지우기", "키보드로는 길을 잃는다", "우리 색으로 바꿔 그리기"), ("포스터 그림만 올리기", "소리로는 아무 내용이 없다", "같은 내용을 글로도"), ("‘여기를 누르세요’", "링크만 들으면 다 같은 말이다", "가는 곳 이름으로"),
          ("확대 막아 두기", "작은 글을 읽을 길이 없다", "막는 설정 빼기"), ("저절로 넘어가는 배너", "읽는 중에 사라진다", "멈춤 단추를 맨 앞에"), ("‘접근성용’ 화면 따로", "한쪽만 고쳐져 내용이 달라진다", "한 화면에 길을 더 내기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why_, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "막는 것을 빼는 일이 새로 만드는 일보다 먼저입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 포스터 그림 한 장짜리 공지를 떠올리게 한다. 소리로 들으면 제목 말고 아무것도 없다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실 — KRDS 원문] 저절로 넘어가는 캐러셀은 정지 버튼을 먼저, 링크 글은 가는 곳을 알 수 있게, 글자가 든 그림은 되도록 쓰지 않는다.\n[우리는 쓰지 않음] 화면 위에 덧씌우는 ‘접근성 도구 단추’ 하나로 끝냈다고 여기는 방식 — 화면 자체를 고치는 일이 먼저라고 본다(우리 판단).\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "‘접근성 지켜 줘’보다 확인할 일을 말해 줍니다")]
    cs = [("키보드", "마우스 없이 Tab · Enter · Esc 만으로 신청을 끝낼 수 있게 해 줘. 지금 있는 곳에는 굵기 3px 테두리를 그리고, 차례는 읽는 차례와 같게."),
          ("소리", "그림마다 설명 글을 넣어 줘. 그래프는 숫자와 결론까지, 꾸밈 그림은 빈칸으로. 글만 뽑은 차례도 보여 줘."),
          ("크게", "글자 200%, 화면 폭 320 에서 잘리는 곳이 없게 해 줘. 움직임 줄이기를 켠 사람에게는 효과를 꺼 줘."),
          ("점검", "한국형 웹 콘텐츠 접근성 지침 2.2 항목으로 이 화면을 점검해 줘. 지킴 · 어김 · 사람이 봐야 함으로 나누고, 못 본 것은 못 봤다고 적어 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "마지막 확인은 사람이 — 마우스를 치우고 한 번 써 봅니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 넷째 지시문의 ‘못 본 것은 못 봤다고’가 중요하다. 그림 설명이 맞는지, 차례가 자연스러운지는 기계가 다 알 수 없다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 색 대비 010 · 014, 본문 바로가기 018, 알림 024, 눌리는 크기 030, 손짓 031.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준은 원문에서, 견본과 말은 우리가 만들었습니다")]
    rows = [("법 · 공공 기준", "디지털포용법 제19조 · 장애인차별금지법 제21조(국가법령정보센터 자료)<br>KRDS 한국 디자인 시스템 「디지털 포용」", NAVY),
            ("국제 기준 · 연구", "W3C 웹 콘텐츠 접근성 지침(WCAG) 2.2 해설 14항목 · 그림 설명 글 갈림길<br>닐슨 노먼 그룹 — 키보드로만 쓰는 화면", NAVY),
            ("원문 못 읽음", "한국형 웹 콘텐츠 접근성 지침 2.2 — KRDS 가 짝지어 둔 항목 이름으로만 봄<br>항목 수와 날짜는 검색 요약이라 화면에 싣지 않음", "#7C8AA3"),
            ("우리 판단", "손 · 귀 · 눈으로 나눈 틀 · 글쇠 다섯 · 견본 전부 · 옮기는 법 · 지시문<br>견본 속 숫자와 날짜는 가상", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 27. — 읽어 주는 프로그램으로 직접 들어 본 것은 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/utility/utility_04.html / w3.org/WAI/WCAG22/Understanding 의 non-text-content · meaningful-sequence · resize-text · reflow · keyboard · no-keyboard-trap · pause-stop-hide · three-flashes-or-below-threshold · animation-from-interactions · focus-order · headings-and-labels · focus-visible · focus-not-obscured-minimum · focus-appearance / w3.org/WAI/tutorials/images/decision-tree / nngroup.com/articles/keyboard-accessibility / law.go.kr 디지털포용법 제19조 · 지능정보화 기본법 제46조(삭제) · 장애인차별금지법 제21조.\n"
        "[검색 요약 — 원문 못 읽음] 한국형 웹 콘텐츠 접근성 지침 2.2: 2022. 12. 28. 개정(서울특별시 누리집 안내), 14개 지침 · 33개 검사항목(요즘IT 글). 공문에 쓸 때는 원문으로 다시 확인한다.\n[읽는 법] 등급 A 는 가장 기본, AA 는 흔히 목표로 삼는 수준, AAA 는 가장 높은 수준이다. AAA 인 것은 의무처럼 말하지 않는다.\n[다음에 볼 것] 영상 자막 만드는 법, 쉬운 말로 쓰기(U8 화면 글쓰기), 화면 읽기 프로그램으로 우리 발표 화면 들어 보기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
