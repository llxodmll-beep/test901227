#!/usr/bin/env python3
# 레퍼런스 027 · 신청서와 입력 칸 — 2026-12-26 (UI · UX 레퍼런스 교안 5회차 · 갈래 U2 입력과 양식)
# 원문 읽음(2026-12-26): KRDS 입력폼 · 텍스트 입력 필드 · 텍스트 영역 · 날짜 입력 필드 · 파일 업로드 · 라디오 버튼 · 체크박스 · 셀렉트 · 단계 표시기 / Apple HIG Entering data · Text fields.
# 검색 요약만: Baymard(한 줄 배치 · 바로 검사) · 닐슨 노먼 그룹(칸 안 글 · 필수 표시) · GOV.UK(오류 문구) — 누리집이 이 환경에서 열리지 않음.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("027", "레퍼런스 027 · 신청서와 입력 칸 — 덜 묻고, 바로 알려 주고, 쓴 것은 지우지 않기",
         "칸의 수 · 배치 · 이름 · 너비 · 필수 표시 · 고르는 부품 · 오류를 알리는 때를 기준으로 정하기", "레퍼런스 027 · 신청서와 입력 칸")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"
SRC = "[출처] 원문 읽음(2026-12-26): KRDS(krds.go.kr) 입력폼 · 텍스트 입력 필드 · 텍스트 영역 · 날짜 입력 필드 · 파일 업로드 · 라디오 버튼 · 체크박스 · 셀렉트 · 단계 표시기 / Apple Human Interface Guidelines 「Entering data」 · 「Text fields」."
SUM = "[검색 요약 — 원문 못 읽음] Baymard(여러 열 양식 피하기 · 바로 검사), 닐슨 노먼 그룹(칸 안 글의 해로움 · 필수 표시), GOV.UK(오류 문구). 누리집이 이 환경에서 열리지 않았다."
SCOPE = "[확인 범위] 견본 그림 · 예시 문구 · 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."


def bars(p, x, y, w, n, gap=34, h=14, c=GRY2, **kw):
    ws = [1.0, 0.86, 0.94, 0.62, 0.9, 0.7, 0.8]
    return [S(p, x, y + i * gap, round(w * ws[i % 7]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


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


def tabbar(p, x, y, w, items, sel=0, h=84, badge=None, **kw):
    """아래 탭 막대 — 고른 칸은 채운 아이콘 + 위 표시 줄 + 굵은 이름"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x, y, w, h, WHITE, shape="rect", radius=0, **o), S(p, x, y, w, 2, GRY2, shape="rect", radius=0, **o)]
    cw = w / len(items)
    for k, t in enumerate(items):
        cx = round(x + k * cw); on = k == sel
        ix = round(cx + cw / 2 - 13)
        if on: els.append(S(p, round(cx + cw / 2 - 22), y, 44, 5, ORG, shape="rect", radius=2, **o))
        els.append(S(p, ix, y + 12, 26, 26, NAVY if on else WHITE, radius=7, stroke=NAVY if on else MUT, sw=3, **o))
        els.append(T(p, cx, y + 42, round(cw), 36, t, fs=24, color=NAVY if on else MUT, weight=900 if on else 500, align="center", lh=1.2, **o))
        if badge == k: els.append(S(p, ix + 18, y + 6, 16, 16, RED, shape="round", radius=8, **o))
    return els


def phone(p, x, y, h=506, w=360, title=None, back=False, tabs=None, sel=0, lines=5, close=False, badge=None, **kw):
    """휴대폰 견본 — 머리줄(뒤로 + 제목) · 본문 자리 · 아래 탭 막대"""
    o = dict(anim="fade"); o.update(kw)
    els = [S(p, x - 6, y - 6, w + 12, h + 12, NAVY, radius=34, **o), S(p, x, y, w, h, WHITE, radius=28, **o)]
    cy = y + 24
    if title:
        if back: els.append(T(p, x + 10, y + 16, 50, 56, "‹", fs=44, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, **o))
        els.append(T(p, x + (62 if back else 22), y + 16, w - 130, 56, title, fs=28, color=NAVY, weight=900, valign="middle", lh=1.0, **o))
        if close: els.append(T(p, x + w - 64, y + 16, 50, 56, "×", fs=38, color=NAVY, weight=700, align="center", valign="middle", lh=1.0, **o))
        els.append(S(p, x, y + 76, w, 2, GRY2, shape="rect", radius=0, **o)); cy = y + 100
    els += bars(p, x + 22, cy, w - 44, lines, gap=36, h=14, **o)
    if tabs: els += tabbar(p, x, y + h - 96, w, tabs, sel=sel, badge=badge, **kw) + [S(p, x + w // 2 - 50, y + h - 12, 100, 5, GRY, shape="rect", radius=3, **o)]
    return els


def cap(p, x, y, w, txt, ok=None, **kw):
    """견본 위 설명 — ok True = 좋은 예, False = 나쁜 예"""
    c = NAVY if ok is None else ("#1E6B4A" if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)


def num(p, x, y, n, txt, w=380, **kw):
    o = dict(step=1, anim="pop", dur=0.4); o.update(kw)
    return [T(p, x, y, 110, 56, n, fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=10, pad=0, lh=1.0, **o),
            T(p, x + 122, y, w, 56, txt, fs=25, color=NAVY, weight=800, valign="middle", lh=1.2, **o)]


def frame(p, x, y, w=360, h=506, title="교육 일정", **kw):
    return phone(p, x, y, h=h, w=w, title=title, lines=0, **kw)
def spinner(p, cx, cy, r=34, d=14, **kw):
    """스피너 견본 — 점 여덟 개(엔진에 도는 효과가 없어 정지 도형)"""
    import math
    o = dict(anim="fade"); o.update(kw)
    cs = ["#0B1B33", "#2B3B57", "#4B5B78", "#6E7D97", "#8E9BB1", "#A9B4C6", "#C3CCDA", "#D9E0EA"]
    return [S(p, round(cx + r * math.cos(-math.pi / 2 - k * math.pi / 4) - d / 2), round(cy + r * math.sin(-math.pi / 2 - k * math.pi / 4) - d / 2), d, d, cs[k], shape="ellipse", radius=0, **o) for k in range(8)]




def fld(p, x, y, w, label=None, val="", help=None, err=None, tag=None, unit=None, ph=False, h=56, bw=None, **kw):
    """입력 칸 견본 — 이름 · 칸 · 단위 · 도움말/오류"""
    o = dict(anim="fade"); o.update(kw); els = []; bw = bw or w
    if label: els.append(T(p, x, y, w, 36, label + (f" <span style='color:{ORG};font-weight:800'>{tag}</span>" if tag else ""), fs=24, color=NAVY, weight=800, lh=1.3, **o))
    els.append(S(p, x, y + 40, bw, h, PINK if err else WHITE, radius=8, stroke=RED if err else GRY, sw=3 if err else 2, **o))
    if val: els.append(T(p, x + 14, y + 40, bw - 20, h, val, fs=24, color=GRY if ph else INK, weight=500 if ph else 700, valign="middle", lh=1.1, **o))
    if unit: els.append(T(p, x + bw + 12, y + 40, 60, h, unit, fs=24, color=NAVY, weight=700, valign="middle", lh=1.1, **o))
    if err or help: els.append(T(p, x, y + 44 + h, w, 36, err or help, fs=24, color=RED if err else MUT, weight=800 if err else 500, lh=1.3, **o))
    return els


def btn(p, x, y, w, t, main=True, h=60, fill=None, **kw):
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, h, t, fs=25, color=WHITE if main else NAVY, weight=800, align="center", valign="middle", fill=fill or (NAVY if main else PALE), radius=10, pad=0, lh=1.0, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 027 · UI · UX · 2026. 12. 26.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1080, 380, "신청서는<br>칸을 줄이는<br>일부터", fs=92, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 1050, 100, "신청서와 입력 칸 —<br>덜 묻고, 바로 알려 주고, 쓴 것은 지우지 않기", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    els += frame(p, 1330, 210, w=380, h=640, title="교육 신청", anim="rise", dur=0.7, delay=0.6)
    for k, (a, b) in enumerate([("이름", "김OO"), ("과정", "드론 실무"), ("희망 날짜", "2027-03-08")]): els += fld(p, 1356, 312 + k * 120, 328, a, b, delay=1.0 + k * 0.12)
    els.append(btn(p, 1356, 740, 328, "제출", h=66, delay=1.4))
    els.append(T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 5회차. 갈래 U2 「입력과 양식」 첫 회. 교육 신청서 · 설문 · 명단 양식을 만들 때 쓰는 기준.\n[앞 회차와 다른 점] 025 는 실패 화면의 말, 024 는 잠깐 뜨는 알림이었다. 여기서는 사람이 써 넣는 칸을 다룬다.\n" + SRC + "\n" + SUM + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 좋은 양식의 세 약속") + [D.H1(p, "덜 묻고, 바로 알려 주고, 쓴 것은 지우지 않습니다")]
    cols = [("쓰기 전", "덜 묻는다", "칸이 적을수록 끝까지 쓴다", ["꼭 필요한 것만 묻기", "아는 것은 미리 채우기", "쓰기보다 고르기"], NAVY),
            ("쓰는 중", "바로 알린다", "틀린 그 칸에서 고친다", ["칸 이름은 칸 위에 늘", "오류는 그 칸 바로 아래", "어떻게 고치는지 함께"], NAVY),
            ("낸 뒤", "안 지운다", "다시 쓰게 하지 않는다", ["틀려도 값은 그대로", "제출은 한 번만 눌리게", "처리 중임을 보여 주기"], ORG)]
    for k, (t, key, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                D.tag(p, x + 28, 266, 160, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 497, 90, key, fs=60, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 424, 497, 50, d, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 430, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "양식은 받는 쪽이 편하려고 만들면 쓰는 쪽이 그만둡니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 쓰기 전 · 쓰는 중 · 낸 뒤, 세 때로 나눠 본다.\n[클릭] 1 세 약속, 2 할 일 셋씩, 3 결론 띠.\n"
        "[사실 — KRDS 입력폼 원문] 반드시 필요한 정보만 받는다 / 이미 입력한 정보를 최대한 활용한다 / 오류는 그 항목에 바로(인라인) 알린다 / 잘못 넣은 값을 자동으로 지우지 않는다 / 중복 제출을 막고 처리 중임을 알린다.\n[사실 — Apple Entering data 원문] 되도록 글쓰기 대신 고르게 한다.\n"
        "[우리 판단] 세 때로 묶은 것, ‘칸이 적을수록 끝까지 쓴다’와 결론 띠는 우리 말이다(완료율 숫자를 확인한 것이 아니다).\n" + SRC + "\n" + SUM)


@D.add
def less(n, N):
    p = "ls"; els = D.chrome(n, N, "쓰기 전 1 — 칸의 수") + [D.H1(p, "묻기 전에, 이미 아는 것인지 확인합니다")]
    els += mock(p, "견본 — 같은 교육 신청서")
    els.append(cap(p, 150, 300, 360, "아홉 칸을 모두 쓴다", ok=False)); els += frame(p, 150, 344, title="교육 신청")
    for k, t in enumerate(["이름", "소속", "계급", "연락처", "생년월일", "주소", "과정", "희망 날짜", "하고 싶은 말"]):
        els += [T(p, 172, 432 + k * 45, 150, 38, t, fs=24, color=NAVY, weight=700, valign="middle", lh=1.0, anim="fade"), S(p, 326, 434 + k * 45, 160, 34, WHITE, radius=6, stroke=GRY, sw=2, anim="fade")]
    els.append(cap(p, 560, 300, 360, "두 칸만 고른다", ok=True, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1)
    els += [S(p, 582, 436, 316, 122, PALE, radius=10, step=1, anim="fade", delay=0.1), T(p, 598, 444, 290, 108, "김OO · 소방위<br>지휘역량팀<br><span style='color:%s'>신청자 정보 · 고치기</span>" % ORG, fs=24, color=INK, weight=700, lh=1.45, step=1, anim="fade", delay=0.1)]
    els += fld(p, 582, 576, 316, "과정", "드론 실무 ▾", step=1, delay=0.15) + fld(p, 582, 678, 316, "희망 날짜", "3월 8일 ▾", step=1, delay=0.2)
    els.append(btn(p, 582, 788, 316, "신청", h=52, step=1, delay=0.25))
    els += panel(p, "모든 양식의 첫 순서. 칸마다 ‘이 답으로 무엇을 결정하나’를 묻고, 답이 없으면 뺀다.",
                 "‘혹시 몰라서’ 받는 생년월일 · 주소. 앞 화면에서 쓴 것을 또 묻기. 비밀번호 미리 채우기.",
                 "이 신청서의 칸마다 쓰임을 적고, 쓰임이 없는 칸은 빼 줘. 이미 아는 값은 채워 두고 고칠 수 있게.")
    els += D.band(p, "안 받은 개인정보는 새어 나갈 일도 없습니다", 3)
    return D.slide("less", els, D.light_bg(n),
        "[말할 내용] 왼쪽 아홉 칸 가운데 일곱은 이미 아는 것이거나 쓰지 않는 것이다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 입력폼 원문] 반드시 필요한 정보만 입력하도록 항목을 신중하게 도출한다. 로그인했다면 회원 정보를 불러오고, 앞 단계에서 넣은 정보는 자동 입력하거나 그대로 쓰는 수단을 준다.\n"
        "[사실 — Apple Entering data 원문] 스스로 알 수 있는 정보는 묻지 않는다. 알맞은 기본값을 미리 넣을 수 있다. 비밀번호 칸은 절대 미리 채우지 않는다.\n"
        "[검색 요약] Baymard 는 결제 양식에서 처음 보이는 칸 · 요소를 20~60% 줄일 수 있다고 한다(쇼핑몰 결제 기준이라 교육 신청서에 그대로 옮기지 않는다).\n[우리 판단] 견본의 칸 구성, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def column(n, N):
    p = "co"; els = D.chrome(n, N, "쓰기 전 2 — 배치") + [D.H1(p, "칸은 한 줄로 내려가게 세웁니다")]
    els += mock(p, "견본 — 네 가지를 묻는 신청서")
    els.append(cap(p, 150, 300, 360, "어느 쪽이 다음인가", ok=False)); els += frame(p, 150, 344, title="교육 신청")
    for k, t in enumerate(["이름", "시작일", "과정", "종료일"]): els += fld(p, 172 + (k % 2) * 164, 436 + (k // 2) * 112, 152, t)
    els.append(btn(p, 172, 780, 316, "제출", h=52))
    els.append(cap(p, 560, 300, 360, "위에서 아래로", ok=True, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1)
    for k, t in enumerate(["이름", "과정"]): els += fld(p, 582, 436 + k * 112, 316, t, step=1, delay=0.1 + k * 0.08)
    els += fld(p, 582, 660, 150, "시작일", step=1, delay=0.25) + fld(p, 748, 660, 150, "종료일", step=1, delay=0.25)
    els.append(btn(p, 582, 780, 316, "제출", h=52, step=1, delay=0.3))
    els += panel(p, "기본은 늘 한 줄. 묶어서 하나인 것만 옆으로 놓는다 — 성과 이름, 우편번호와 주소, 시작일과 종료일.",
                 "자리가 남는다고 두 줄로 채우기. 왼쪽을 다 쓰고 오른쪽인지, 번갈아인지 알 수 없다.",
                 "칸은 한 줄로 세로로 놓아 줘. 시작일 · 종료일처럼 한 쌍인 것만 나란히. 관련된 칸은 제목으로 묶어 줘.")
    els += D.band(p, "눈이 한 방향으로만 가면 빠뜨리는 칸이 줄어듭니다", 3)
    return D.slide("column", els, D.light_bg(n),
        "[말할 내용] 왼쪽에서 ‘이름’ 다음은 ‘시작일’인가 ‘과정’인가. 사람마다 다르게 읽는다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 입력폼 원문] 한 열에 세로로 정렬하는 것을 권한다. 여러 열은 관계를 오인하기 쉽다. 예외: 받을 것이 많고 폭이 충분할 때, 그리고 성 · 이름 / 전화번호 / 카드 번호 / 우편번호 · 주소 / 시작 · 종료 일자처럼 한 정보일 때는 가로로 놓는다.\n"
        "[사실 — Apple Text fields 원문] 칸이 여럿이면 되도록 세로로 쌓고 너비를 일정하게 한다.\n[검색 요약] Baymard 사용성 시험: 한 줄 배치가 여러 줄보다 빠뜨린 칸 · 잘못 읽은 칸 · 오류가 적었다. 한 묶음인 2~3칸을 한 줄에 놓는 것은 문제가 없었다.\n[우리 판단] 견본과 결론 띠의 문장.\n" + SRC + "\n" + SUM)


@D.add
def steps(n, N):
    p = "st"; els = D.chrome(n, N, "쓰기 전 3 — 나누기") + [D.H1(p, "줄이고, 묶고, 그래도 길 때만 단계로 나눕니다")]
    cs = [("한 화면", "기본", "제목으로 묶어 한 번에", NAVY), ("작은 창", "5칸 이내", "가끔 고치는 중요한 값", NAVY), ("여러 단계", "3 ~ 7단계", "복잡하거나 중간 저장이 필요할 때", ORG)]
    for k, (h, key, d, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 270, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})), D.tag(p, x + 28, 262, 170, h, fill=c, step=1, anim="fade", delay=dl),
                T(p, x + 28, 322, 497, 84, key, fs=56, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.05), T(p, x + 28, 424, 510, 60, d, fs=28, color=INK, weight=700, lh=1.3, step=1, anim="fade", delay=dl + 0.1)]
    els += [D.card(p, 110, 530, 1700, 340, step=2, anim="rise", dur=0.5), T(p, 138, 546, 900, 40, "견본 — 네 단계 가운데 둘째", fs=24, color=MUT, weight=700, step=2, anim="fade")]
    els.append(S(p, 330, 648, 1260, 6, GRY2, shape="rect", radius=3, step=2, anim="wipe", dur=0.5)); els.append(S(p, 330, 648, 420, 6, NAVY, shape="rect", radius=3, step=2, anim="wipe", dur=0.5, delay=0.1))
    for k, (m, t) in enumerate([("✓", "과정 고르기"), ("2", "신청자 정보"), ("3", "서류 올리기"), ("4", "확인 · 제출")]):
        x = 330 + k * 420; f = NAVY if k == 0 else ORG if k == 1 else WHITE; c = WHITE if k < 2 else MUT
        els += [S(p, x - 36, 615, 72, 72, f, radius=36, stroke=GRY if k > 1 else f, sw=3, step=2, anim="pop", dur=0.35, delay=round(0.1 + k * 0.08, 2)), T(p, x - 36, 615, 72, 72, m, fs=32, color=c, weight=900, align="center", valign="middle", pad=0, lh=1.0, step=2, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, x - 150, 702, 300, 46, t, fs=28, color=NAVY if k < 2 else MUT, weight=900 if k == 1 else 700, align="center", lh=1.2, step=2, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els.append(T(p, 138, 778, 1644, 70, "지난 단계 · 지금 · 남은 단계를 다르게 · 이름은 짧은 낱말로 · 꼭 하지 않아도 되는 단계는 맨 뒤에 [건너뛰기]", fs=27, color=INK, weight=700, align="center", valign="middle", lh=1.3, fill=PALE, radius=10, pad=0, step=3, anim="fade"))
    els += D.band(p, "자주 쓰는 사람에게 단계는 느린 길입니다 — 먼저 줄이고 나눕니다", 4)
    return D.slide("steps", els, D.light_bg(n),
        "[말할 내용] 단계로 나누면 친절해 보이지만 익숙한 사람에게는 누를 것만 늘어난다. 줄이기와 묶기를 먼저 한다.\n[클릭] 1 세 방식, 2 단계 표시 견본, 3 지킬 것, 4 결론 띠.\n[언제] 입력이 복잡하거나 중간 저장이 필요할 때. [피할 때] 매일 쓰는 화면, 두 단계짜리 표시.\n"
        "[Claude 에게 시킬 말] 먼저 칸을 줄이고 제목으로 묶어 한 화면에 넣어 봐. 그래도 길면 3~7단계로 나누고 지금 단계와 남은 단계를 보여 줘. 앞에서 쓴 값은 다음 단계에서 다시 묻지 마.\n"
        "[사실 — KRDS 입력폼 원문] 작은 창(모달)은 매우 중요하면서 자주 고치지 않는 데이터에, 입력 부품 5개 이내. 단계별 입력은 복잡하거나 중간 저장이 필요할 때 쓰고, 그 전에 구획 나누기 · 제목 · 간결화를 먼저 해 본다. 숙달된 사람에게는 비효율이다. 쉬운 질문부터 어려운 질문으로.\n"
        "[사실 — KRDS 단계 표시기 원문] 단계는 최소 3개, 최대 7개. 이름은 잘리거나 줄이 바뀌지 않게 짧게. 지금 단계를 다르게 보인다. 선택 단계는 되도록 맨 뒤, 건너뛸 수단을 둔다.\n[우리 판단] 견본의 네 단계, 결론 띠.\n" + SRC)


@D.add
def label(n, N):
    p = "lb"; els = D.chrome(n, N, "쓰는 중 1 — 칸 이름") + [D.H1(p, "칸 이름은 칸 안이 아니라 칸 위에 둡니다")]
    els += mock(p, "견본 — 반쯤 쓴 신청서를 다시 봤다")
    els.append(cap(p, 150, 300, 360, "안내가 사라졌다", ok=False)); els += frame(p, 150, 344, title="교육 신청")
    for k, (v, ph) in enumerate([("3", False), ("20", False), ("0308", False), ("비고를 입력하세요", True)]): els += fld(p, 172, 402 + k * 88, 316, None, v, ph=ph)
    els.append(cap(p, 560, 300, 360, "언제 봐도 안다", ok=True, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1)
    els += fld(p, 582, 432, 316, "기수", "3", unit="기", bw=100, step=1, delay=0.1) + fld(p, 582, 540, 316, "신청 인원", "20", unit="명", bw=100, help="한 번에 30명까지", step=1, delay=0.15)
    els += fld(p, 582, 692, 316, "시작일", "2027-03-08", help="예: 2027-03-08", step=1, delay=0.2)
    els += panel(p, "모든 칸. 위에 이름, 옆에 단위(명 · 기), 아래에 형식과 예. 칸 안의 옅은 글은 덤으로만 쓴다.",
                 "칸 안에만 적은 이름 · 형식(쓰는 순간 사라진다). 옅은 회색 글씨. 붙여 넣기를 막기.",
                 "칸 이름은 칸 위에 늘 보이게, 단위는 칸 옆에, 형식과 예시는 칸 아래에. 칸 안 글로 이름을 대신하지 마.")
    els += D.band(p, "쓰다가 돌아온 사람이 다시 읽을 수 있어야 합니다", 3)
    return D.slide("label", els, D.light_bg(n),
        "[말할 내용] 왼쪽의 3 · 20 · 0308 이 무엇인지 쓴 사람도 모른다. 이름이 칸 안에 있다가 사라졌기 때문이다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 텍스트 입력 필드 원문] 모든 칸에 레이블(칸 이름)을 준다. 플레이스홀더(칸 안의 옅은 글)는 쓰기 시작하면 사라지고 대비도 낮아 레이블 · 도움말을 대신할 수 없다. 복사 · 붙여 넣기를 막지 않는다.\n[사실 — KRDS 입력폼 원문] ‘개’ ‘부수’ 같은 단위를 따로 보여 준다.\n[사실 — KRDS 날짜 입력 원문] 형식은 칸 아래 도움말로, 예와 함께.\n"
        "[사실 — Apple Text fields 원문] 칸 안 글은 사라지므로 이름을 따로 두면 좋다.\n[검색 요약] 닐슨 노먼 그룹: 칸 안 글은 도움보다 해가 될 때가 많다.\n[우리 판단] 견본의 값, 30명 제한은 예시.\n" + SRC + "\n" + SUM)


@D.add
def width(n, N):
    p = "wi"; els = D.chrome(n, N, "쓰는 중 2 — 칸의 너비") + [D.H1(p, "칸의 너비가 답의 길이를 알려 줍니다")]
    els += mock(p, "견본 — 네 가지를 묻는다")
    els.append(cap(p, 136, 300, 390, "모두 같은 너비", ok=False)); els.append(cap(p, 556, 300, 390, "답의 길이만큼", ok=True, step=1))
    els.append(S(p, 540, 310, 2, 530, GRY2, shape="rect", radius=0, anim="fade"))
    for k, (t, v, w, u) in enumerate([("인원", "20", 84, "명"), ("우편번호", "00000", 130, None), ("연락처", "010-0000-0000", 230, None), ("주소", "인천광역시 ○○구 ○○로 00", 380, None)]):
        y = 356 + k * 122
        els += fld(p, 140, y, 380, t, v) + fld(p, 562, y, 380, t, v, bw=w, unit=u, step=1, delay=round(0.1 + k * 0.08, 2))
    els += panel(p, "길이를 아는 답 — 인원 · 우편번호 · 연락처 · 날짜. 길이를 모르는 답(주소 · 사유)은 넓게 둔다.",
                 "휴대폰에서 쓴 글이 잘리는 너비. 여러 줄을 쓸 답에 한 줄짜리 칸 — 글자 수 제한이 있으면 남은 수를 보여 준다.",
                 "길이가 정해진 답은 칸 너비를 그만큼만, 사유처럼 긴 답은 여러 줄 칸으로. 글자 제한은 ‘남은 글자’로 보여 줘.")
    els += D.band(p, "넓은 칸은 ‘길게 쓰라’는 말로 읽힙니다", 3)
    return D.slide("width", els, D.light_bg(n),
        "[말할 내용] 인원을 묻는데 칸이 길면 ‘명단을 적으라는 건가’ 하고 멈춘다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 텍스트 입력 필드 원문] 이름 · 우편번호 · 전화번호처럼 길이를 예측할 수 있으면 최대 길이에 맞춰 너비를 고정하고, 작은 화면에서도 잘리지 않는지 본다.\n[사실 — KRDS 텍스트 영역 원문] 높이는 예상되는 글 길이에 맞춘다. 글자 수 제한이 있으면 최대와 남은 글자 수를 보여 준다.\n"
        "[사실 — Apple Text fields 원문] 칸 크기로 얼마나 쓸지를 가늠하므로 예상되는 양에 맞춘다.\n[우리 판단] 견본과 결론 띠. 우편번호 · 연락처 · 주소는 가린 예시다.\n" + SRC)


@D.add
def required(n, N):
    p = "rq"; els = D.chrome(n, N, "쓰는 중 3 — 필수와 선택") + [D.H1(p, "필수와 선택은 적은 쪽에만 표시합니다")]
    cs = [("대부분 필수", [("이름", None), ("연락처", None), ("과정", None), ("하고 싶은 말", "(선택)")], "‘선택’만 적는다", None),
          ("대부분 선택", [("이름", "(필수)"), ("관심 분야", None), ("알게 된 길", None), ("하고 싶은 말", None)], "‘필수’만 적는다", None),
          ("모두 필수", [("이름", None), ("연락처", None), ("과정", None)], "맨 위에 한 줄로", "모든 칸을 채워 주세요")]
    for k, (h, fs_, d, top) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 500, step=1, anim="rise", dur=0.5, delay=dl), T(p, x + 28, 256, 497, 48, h, fs=30, color=NAVY, weight=900, lh=1.3, step=1, anim="fade", delay=dl)]
        y = 316
        if top: els.append(T(p, x + 28, y, 497, 60, top, fs=25, color=ORG, weight=800, valign="middle", fill="#FFF3EA", radius=8, pad=16, lh=1.1, step=1, anim="fade", delay=dl + 0.1)); y += 84
        for j, (a, t) in enumerate(fs_): els += fld(p, x + 28, y + j * 104, 497, a, tag=t, h=48, step=1, delay=round(dl + 0.1, 2))
        els += [S(p, x, 760, 553, 110, PALE, radius=14, step=2, anim="rise", dur=0.45, delay=dl), T(p, x + 14, 760, 525, 110, d, fs=32, color=ORG, weight=900, align="center", valign="middle", lh=1.2, step=2, anim="fade", delay=dl)]
    els += D.band(p, "먼저 셉니다 — 선택 칸이 많다면 그 칸들이 꼭 필요한지부터 봅니다", 3)
    return D.slide("required", els, D.light_bg(n),
        "[말할 내용] 별표가 열 개 붙으면 아무것도 강조되지 않는다. 적은 쪽에만 붙인다.\n[클릭] 1 세 경우, 2 표시하는 법, 3 결론 띠.\n[언제] 필수와 선택이 섞인 모든 양식. [피할 때] 화면마다 다른 표시, 색만으로 구분.\n"
        "[Claude 에게 시킬 말] 필수와 선택 가운데 적은 쪽에만 글로 표시하고, 모두 필수면 맨 위에 한 줄로 알려 줘. 표시 방법은 모든 화면에서 같게.\n"
        "[사실 — KRDS 입력폼 원문] 대부분 필수면 선택만, 대부분 선택이면 필수만 표시한다. 방법은 글(필수 · 선택), 별표, 모두 필수면 위쪽 안내 글. 사이트 전체에서 일관되게.\n"
        "[의견이 갈리는 곳 — 검색 요약] 닐슨 노먼 그룹은 필수 칸에 별표를 붙이라고 하고, 선택만 표시하면 쓰기 어려워진다고 본다. 공공 기준인 KRDS 를 따랐다(우리 판단).\n[우리 판단] ‘색만으로 구분하지 않기’와 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "쓰는 중 4 — 고르는 부품") + [D.H1(p, "묻는 말에 맞는 부품은 정해져 있습니다")]
    def ring(x, y, on, sq=False, st=1, dl=0): 
        r = 6 if sq else 16
        o = dict(step=st, anim="fade", delay=dl)
        return [S(p, x, y, 32, 32, NAVY if on and sq else WHITE, radius=r, stroke=NAVY, sw=3, **o)] + ([S(p, x + 8, y + 8, 16, 16, NAVY, radius=8, **o)] if on and not sq else []) + ([T(p, x, y, 32, 32, "✓", fs=24, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, pad=0, **o)] if on and sq else [])
    rows = [("여럿 가운데 하나", "라디오 버튼", "미리 골라 두지 않기 · ‘해당 없음’ 두기"), ("여러 개를 함께", "체크박스", "이름은 오른쪽에 · 길면 세로로 놓기"), ("긴 목록에서 하나", "펼침 목록", "골랐다고 바로 제출되지 않게"),
            ("짧은 글 한 줄", "입력 칸", "고를 수 있으면 고르게 바꾸기"), ("날짜", "날짜 칸", "정확히 모르면 달까지만 받기"), ("서류", "파일 올리기", "형식 · 크기 · 개수를 먼저 알리기")]
    for k, (q, a, d) in enumerate(rows):
        y = 240 + k * 106; dl = round(k * 0.07, 2); o = dict(step=1, anim="fade", delay=dl)
        els += [S(p, 110, y, 1700, 96, WHITE, radius=12, stroke=LINE, sw=2, step=1, anim="rise", dur=0.45, delay=dl),
                T(p, 138, y, 320, 96, q, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, **o), T(p, 460, y, 220, 96, a, fs=28, color=ORG, weight=900, valign="middle", lh=1.2, **o)]
        x = 700; w = dict(fs=25, color=INK, weight=700, valign="middle", lh=1.1)
        if k == 0: els += ring(x, y + 32, True, dl=dl) + [T(p, x + 42, y, 100, 96, "오전", **w, **o)] + ring(x + 170, y + 32, False, dl=dl) + [T(p, x + 212, y, 100, 96, "오후", **w, **o)]
        if k == 1: els += ring(x, y + 32, True, True, dl=dl) + [T(p, x + 42, y, 120, 96, "이론", **w, **o)] + ring(x + 170, y + 32, True, True, dl=dl) + [T(p, x + 212, y, 120, 96, "실습", **w, **o)]
        if k > 1: els += [S(p, x, y + 20, 350, 56, WHITE, radius=8, stroke=GRY, sw=2, **o), T(p, x + 14, y + 20, 326, 56, ["지휘역량강화센터 ▾", "김OO", "2027-03-08", "파일 고르기"][k - 2], align="center" if k == 5 else "left", **w, **o)]
        els.append(T(p, 1090, y, 700, 96, d, fs=26, color=INK, weight=600, valign="middle", lh=1.25, step=2, anim="fade", delay=dl))
    els += D.band(p, "글로 쓰게 하면 같은 소속도 여러 이름으로 쌓입니다 — 고르게 합니다", 3)
    return D.slide("choose", els, D.light_bg(n),
        "[말할 내용] 부품 이름을 알면 Claude 에게 정확히 시킬 수 있다.\n[클릭] 1 묻는 말 → 부품, 2 지킬 것, 3 결론 띠.\n[Claude 에게 시킬 말] 하나만 고르면 라디오 버튼, 여럿이면 체크박스, 목록이 길면 펼침 목록으로. 기본값은 비워 두고 ‘해당 없음’을 넣어 줘.\n"
        "[사실 — KRDS 원문] 라디오: 하나만 고른다 · 정확한 값이 중요하면 기본 선택을 두지 않는다 · ‘해당 없음’ ‘잘 모름’을 고려 · 세로 배치 · 근거가 없으면 가나다순. / 체크박스: 하나 이상 고른다 · 세로 배치 · 이름은 오른쪽. / 셀렉트(펼침 목록): 하나를 고른다 · 값을 바꿨다고 제출되면 안 된다. / 날짜: 정확한 날을 기억하기 어려우면 달 등 범위로. / 파일: 꼭 필요할 때만 · 형식 · 크기 · 개수 제한을 안내하고 되도록 제한하지 않는다.\n"
        "[사실 — Apple 원문] 되도록 쓰기보다 고르기를 준다.\n[우리 판단] 라디오와 펼침 목록을 ‘목록 길이’로 가른 것(몇 개부터인지는 원문에 없어 숫자를 적지 않음). 견본의 오전/오후를 가로로 놓은 것은 이름이 짧아서다(KRDS 도 짧으면 가로를 허용). 결론 띠의 예.\n" + SRC)


@D.add
def when(n, N):
    p = "wh"; els = D.chrome(n, N, "쓰는 중 5 — 오류를 알리는 때") + [D.H1(p, "오류는 다 쓴 다음에, 고치면 바로 지웁니다")]
    cs = [("치는 동안", "규칙이 있는 답", "새 비밀번호", "●●●●●", "3글자 더 적어 주세요", False, "비밀번호 · 겹치면 안 되는 아이디"), ("칸을 떠날 때", "다 써야 아는 답", "시작일", "2027-13-08", "월은 1~12로 적어 주세요", True, "날짜 · 연락처 · 전자우편"), ("제출할 때", "빠뜨린 답", "과정", "", "과정을 골라 주세요", True, "첫 번째 빠진 칸으로 데려가기")]
    for k, (h, s, lb, v, m, bad, ex) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2); c = ORG if k == 1 else NAVY
        els += [T(p, x, 240, 553, 84, h, fs=36, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=1, anim="rise", dur=0.45, delay=dl),
                D.card(p, x, 344, 553, 350, step=1, anim="rise", dur=0.5, delay=dl), T(p, x + 20, 362, 513, 48, s, fs=30, color=NAVY, weight=900, align="center", lh=1.3, step=1, anim="fade", delay=dl)]
        els += fld(p, x + 60, 432, 433, lb, v, err=m if bad else None, help=None if bad else m, step=1, delay=round(dl + 0.1, 2))
        els.append(T(p, x + 16, 620, 521, 50, ex, fs=26, color=INK, weight=600, align="center", lh=1.3, step=1, anim="fade", delay=round(dl + 0.15, 2)))
    for k, (a, b) in enumerate([("너무 이른 오류", "막 누른 빈 칸에 붉은 글 — 쓰지도 않았는데 혼난다"), ("안 사라지는 오류", "고쳤는데 붉은 글이 남아 있다 — 아직 틀린 줄 안다")]):
        x = 110 + k * 860
        els += [S(p, x, 714, 840, 156, PINK, radius=14, step=2, anim="rise", dur=0.45, delay=k * 0.1), T(p, x + 26, 730, 788, 50, "× " + a, fs=30, color=RED, weight=900, lh=1.3, step=2, anim="fade", delay=k * 0.1), T(p, x + 26, 788, 788, 60, b, fs=26, color=INK, weight=600, lh=1.3, step=2, anim="fade", delay=k * 0.1)]
    els += D.band(p, "쓰는 중에는 돕고, 떠난 뒤에 짚고, 고치면 바로 거둡니다", 3)
    return D.slide("when", els, D.light_bg(n),
        "[말할 내용] 같은 오류 글도 언제 뜨느냐에 따라 도움이 되기도 하고 잔소리가 되기도 한다.\n[클릭] 1 세 때, 2 흔한 실수 둘, 3 결론 띠.\n[Claude 에게 시킬 말] 비밀번호 규칙은 치는 동안, 날짜와 연락처는 칸을 떠날 때 검사해 줘. 고치면 오류 글을 바로 지우고, 제출하면 첫 번째 오류 칸으로 옮겨 줘.\n"
        "[사실 — KRDS 입력폼 원문] 아이디 · 비밀번호는 치는 동안(Keyup), 날짜처럼 다 써야 판단되는 것은 칸을 떠날 때(Focusout), 제출하면 오류가 난 첫 항목으로 초점을 옮긴다.\n[사실 — Apple Text fields 원문] 전자우편은 다른 칸으로 옮길 때, 새 비밀번호 · 사용자 이름은 옮기기 전에 검사한다.\n"
        "[검색 요약] Baymard 시험: 다 쓰기 전에 뜨는 오류에 참가자들이 자주 답답해했고, 고쳤는데 오류 글이 바로 사라지지 않으면 문제가 커졌다.\n[우리 판단] 견본 문구(3글자 등은 예시), 연락처를 가운데 칸에 넣은 것, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def error(n, N):
    p = "er"; els = D.chrome(n, N, "낸 뒤 1 — 오류를 보이는 자리") + [D.H1(p, "틀린 칸만 짚고, 쓴 값은 남겨 둡니다")]
    els += mock(p, "견본 — 연락처 한 자리를 빠뜨리고 제출했다")
    els.append(cap(p, 150, 300, 360, "지우고 되돌려 보냈다", ok=False)); els += frame(p, 150, 344, title="교육 신청")
    els += [T(p, 172, 440, 316, 100, "입력값이 올바르지<br>않습니다", fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=RED, radius=10, pad=0, lh=1.35, anim="fade")]
    for k, t in enumerate(["이름", "연락처"]): els += fld(p, 172, 560 + k * 106, 316, t)
    els.append(btn(p, 172, 780, 316, "제출", h=52))
    els.append(cap(p, 560, 300, 360, "그 칸에서 고친다", ok=True, step=1)); els += frame(p, 560, 344, title="교육 신청", step=1)
    els += fld(p, 582, 436, 316, "이름", "김OO", step=1, delay=0.1) + fld(p, 582, 546, 316, "연락처", "010-0000-000", err="숫자 한 자리가 빠졌습니다", step=1, delay=0.15) + fld(p, 582, 690, 316, "과정", "드론 실무 ▾", h=50, step=1, delay=0.2)
    els.append(btn(p, 582, 790, 316, "다시 제출", h=48, step=1, delay=0.25))
    els += panel(p, "제출이 막힌 모든 때. 칸 테두리 + 칸 아래 글 두 가지로 짚고, 화면을 그 칸으로 옮긴다.",
                 "위에 한 줄로 뭉뚱그리기. 붉은색만으로 알리기. 틀렸다고 칸을 비우기. ‘올바르지 않습니다’로 끝내기.",
                 "오류는 그 칸 바로 아래에 ‘어떻게 고치는지’로. 쓴 값은 지우지 말고 첫 번째 오류 칸으로 옮겨 줘.")
    els += D.band(p, "무엇이 틀렸는지 찾는 일을 사람에게 시키지 않습니다", 3)
    return D.slide("error", els, D.light_bg(n),
        "[말할 내용] 왼쪽은 어느 칸인지도 모르고 다 다시 써야 한다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[이어 보기] 저장 · 전송 자체가 실패한 때는 025 의 10 · 11장.\n"
        "[사실 — KRDS 입력폼 원문] 잘못 넣은 값을 자동으로 지우지 않는다. 어떤 항목의 오류인지 정확히 알린다. 서버에서 확인한 오류도 그 항목에 바로 보여 준다. 제출하면 첫 오류 항목으로 초점을 옮긴다.\n[검색 요약] GOV.UK 계열 안내: ‘올바르지 않음’ 같은 말은 왜 틀렸고 어떻게 고칠지 알려 주지 못한다. 묻는 말에 쓴 낱말을 오류 글에도 쓴다.\n[우리 판단] 견본 문구, 테두리 + 글 두 가지로 알리기, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def submit(n, N):
    p = "sb"; els = D.chrome(n, N, "낸 뒤 2 — 제출 단추") + [D.H1(p, "제출은 늘 같은 자리에서 한 번만 눌립니다")]
    els += mock(p, "견본 — 양식의 맨 아래")
    o = dict(anim="fade")
    els += [T(p, 140, 306, 800, 40, "× 셋이 똑같이 생겼다", fs=25, color=RED, weight=800, lh=1.2, **o), S(p, 140, 352, 800, 96, WHITE, radius=12, stroke=GRY2, sw=2, **o)]
    for k, t in enumerate(["초기화", "제출", "취소"]): els.append(btn(p, 160 + k * 256, 370, 240, t, main=False, **o))
    seq = [("○ 다 채우기 전", [("취소", 160, 180, False, None), ("두 칸 남았습니다", 640, 280, True, "#7C8AA3")]), ("○ 다 채운 뒤 — 오른쪽 끝이 제출", [("취소", 160, 180, False, None), ("제출", 740, 180, True, None)]), ("○ 누른 뒤 — 다시 눌리지 않게", [("보내는 중", 700, 220, True, "#5B6780")])]
    for j, (h, bs) in enumerate(seq):
        y = 466 + j * 134; dl = round(j * 0.1, 2); q = dict(step=1, anim="fade", delay=dl)
        els += [T(p, 140, y, 800, 36, h, fs=25, color=GRN, weight=800, lh=1.2, **q), S(p, 140, y + 38, 800, 84, WHITE, radius=12, stroke=GRY2, sw=2, **q)]
        for t, x, w, m, f in bs: els.append(btn(p, x, y + 52, w, t, main=m, fill=f, h=56, **q))
    els += panel(p, "모든 양식의 끝. 주 단추 하나만 진하게, 자리는 모든 화면에서 같게. 이름은 하는 일로(신청 · 저장).",
                 "잘못 누르면 다 지워지는 [초기화]를 제출 옆에 두기. 누를 수 없는 단추만 두고 까닭을 말하지 않기.",
                 "제출은 오른쪽 아래 하나만 진하게. 누르면 ‘보내는 중’으로 바꾸고 다시 안 눌리게. 못 누를 땐 까닭을 적어 줘.")
    els += D.band(p, "두 번 눌린 신청은 두 건의 신청이 됩니다", 3)
    return D.slide("submit", els, D.light_bg(n),
        "[말할 내용] 제출 단추가 할 일은 셋이다 — 어디 있는지, 지금 눌러도 되는지, 눌렸는지.\n[클릭] 1 세 순간 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 입력폼 원문] 단추는 일관된 자리에, 오른쪽 아래를 권하고 제출이 가장 오른쪽(왼쪽 아래에 둘 때는 제출이 가장 왼쪽). 필수 항목이 찰 때까지 제출 단추를 비활성화하는 것을 고려한다. 제출하면 중복을 막기 위해 비활성화하고, 오래 걸리면 처리 중임을 알린다.\n[사실 — Apple Entering data 원문] 필요한 값을 넣은 뒤에만 다음 단추를 쓸 수 있게 한다.\n"
        "[우리 판단] 못 누르는 까닭을 단추에 적기(‘두 칸 남았습니다’), [초기화]를 옆에 두지 않기, 결론 띠. 단추를 아예 끄는 방식은 의견이 갈릴 수 있다 — 반대 근거 원문은 이번에 읽지 못했다(확인 필요).\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "신청서 · 한글 양식 · 앱 화면에 같은 기준을 씁니다")]
    cols = [("교육 신청 · 설문", [("칸마다 쓰임 적기", "명단 · 수료증 · 연락에 쓰지 않는 칸은 뺀다"), ("계급 · 소속은 고르기", "같은 소속이 여러 이름으로 쌓이지 않는다"), ("끝나면 확인 글", "무엇이 접수됐고 언제 연락 오는지")], ORG),
            ("한글 양식 · 붙임", [("작성 예 한 줄", "첫 줄을 회색 예시로 채워 형식을 보인다"), ("칸 너비 맞추기", "연락처 칸은 연락처만큼, 사유 칸은 넉넉히"), ("(선택) 표시", "비워도 되는 칸을 적어 되묻는 전화를 줄인다")], NAVY),
            ("TAESTEP 화면", [("칸 이름 자리", "칸 안 글로만 알리는 곳이 있는지 점검 거리"), ("오류가 뜨는 때", "저장을 눌러야 아는지, 칸에서 아는지 점검 거리"), ("쓴 값 지키기", "저장이 안 돼도 글이 남는지 눌러 본다")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"), T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "종이 양식도 화면입니다 — 되묻는 전화가 많은 칸부터 고칩니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 새 화면을 만들 때만 쓰는 기준이 아니다. 각 소방서에 보내는 붙임 양식에 먼저 써 볼 만하다.\n[클릭] 1 신청 · 설문, 2 한글 양식, 3 TAESTEP, 4 결론 띠.\n"
        "[확인 필요] TAESTEP 의 입력 칸(드론 · 문서 · 센터 · 전송)은 이번에 살펴보지 않았다. ‘점검 거리’로만 적었고, 고치는 일은 「TAESTEP 화면 정기 개선」 몫이다. 이 교안은 앱을 바꾸지 않는다.\n[지킬 것] 외부 설문 도구로 개인정보를 받을 때는 기관의 개인정보 처리 기준을 먼저 확인한다(이 교안에서 기준을 확인한 것은 아니다).\n[우리 판단] 세 칸의 내용 전부.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "쓰다가 그만두게 하는 여섯 가지는 넣지 않습니다")]
    xs = [("혹시 몰라 받는 칸", "쓰지도 않을 정보를 맡는다", "쓰임을 못 적으면 빼기"), ("칸 안에만 적은 이름", "쓰는 순간 안내가 사라진다", "이름은 칸 위에"), ("두 줄로 늘어놓은 칸", "다음 칸이 어디인지 모른다", "한 줄로 세로로"),
          ("미리 골라 둔 답", "안 읽고 그대로 낸다", "비워 두고 고르게"), ("쓰자마자 뜨는 붉은 글", "쓰는 도중에 혼난다", "칸을 떠난 뒤에"), ("틀리면 비워지는 칸", "처음부터 다시 쓴다", "값은 두고 그 칸만 짚기")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill="#FFF3EA", radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "여섯 가지 모두 만드는 쪽이 편한 방법입니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’ 가운데 가장 흔한 여섯.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[사실 — KRDS 원문] 최소한의 데이터 / 칸 안 글로 이름을 대신하지 않기 / 한 열 세로 정렬 / 정확한 값이 중요하면 기본 선택값을 두지 않기 / 다 써야 판단되는 것은 칸을 떠날 때 / 값을 자동으로 지우지 않기.\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "양식을 시킬 때는 칸보다 쓰임을 먼저 말합니다")]
    cs = [("새 양식", "교육 신청 양식을 만들어 줘. 쓰임은 명단 작성과 연락뿐이야. 필요한 칸만 한 줄로 세로로 놓고, 칸마다 왜 필요한지 따로 적어 줘."),
          ("칸 다듬기", "칸 이름은 위에, 단위는 옆에, 예시는 아래에. 너비는 답의 길이만큼. 필수 · 선택은 적은 쪽에만 글로 표시해 줘."),
          ("오류", "날짜 · 연락처는 칸을 떠날 때 검사하고 그 칸 아래에 고치는 법을 적어 줘. 고치면 바로 지우고, 쓴 값은 절대 비우지 마."),
          ("점검", "이 양식을 일부러 틀리게 써서 제출해 보고 캡처해 줘. 쓴 값이 남는지, 첫 오류 칸으로 가는지, 두 번 눌리지 않는지 봐 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘신청서 만들어 줘’만 하면 칸이 많은 신청서가 옵니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 쓰임을 말하면 필요 없는 칸이 저절로 빠진다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다. 결론 띠도 우리 경험칙이다.\n[함께 볼 것] 025(실패 화면) · 024(잠깐 뜨는 알림) · 012(요청서).\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 검색으로만 본 것을 나눕니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 입력폼 · 텍스트 입력 · 텍스트 영역 · 날짜 · 파일 · 라디오 · 체크박스 · 셀렉트 · 단계 표시기<br>Apple Human Interface Guidelines 「Entering data」 · 「Text fields」", NAVY),
            ("검색 요약", "Baymard(한 줄 배치 · 바로 검사) · 닐슨 노먼 그룹(칸 안 글 · 필수 표시) · GOV.UK 계열(오류 문구)<br>누리집이 열리지 않아 원문을 읽지 못함", "#7C8AA3"),
            ("갈리는 의견", "필수 표시 — KRDS 는 적은 쪽만, 닐슨 노먼 그룹은 필수에 별표<br>이 교안은 공공 기준인 KRDS 를 따름", "#7C8AA3"),
            ("우리 판단", "견본 그림 전부 · 예시 문구와 숫자 · 세 때로 묶은 것 · 라디오와 펼침 목록을 가른 기준 ·<br>못 누르는 까닭 적기 · 13장 옮기는 법 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 26. — 실제 휴대전화에서 본 것이 아닙니다. 쓰기 전에 기기에서 확인합니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/global/global_08(입력폼) · component/component_09_03(텍스트 입력) · 09_02(텍스트 영역) · 09_01(날짜) · 09_04(파일) · 06_01(라디오) · 06_02(체크박스) · 06_03(셀렉트) · 07_01(단계 표시기) / developer.apple.com/design/human-interface-guidelines/entering-data · text-fields.\n"
        "[출처 주소 — 검색 요약] baymard.com/blog/avoid-multi-column-forms · /blog/inline-form-validation · nngroup.com/articles/form-design-placeholders · nngroup.com/topic/forms · design-system.service.gov.uk/components/error-message · designsystem.parliament.uk/how-tos/writing-error-messages.\n"
        "[다음에 볼 것] 첨부파일(KRDS global_09), 동의 받기 화면, 설문 문항 쓰기, 확인 창과 오류의 말(U8).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
