#!/usr/bin/env python3
# 레퍼런스 074 · 띄워 두는 화면 — 2027-01-01 (UI · UX 레퍼런스 교안 26회차 · 갈래 U10 강의 화면 2편: 시작 전 · 실습 중 · 쉬는 시간 · 마칠 때)
# 원문 읽음(2027-01-01): Albulescu 외(2022, 짧은 쉼 메타분석, PLOS ONE 공개 논문), 닐슨 노먼 그룹 「Progress Indicators Make a Slow System Less Insufferable」.
# 초록만: Shea 외(1999) · Leahy · Sweller(2011) · Bjerrum 외(2014) · Hamilton · Mallett(2018) · Toftness 외(2018) · Kang · Kurtzberg(2019) · Guo(2023, 학위논문) · Hallez · Vallier(2025) · Tan · Nov(2026) · Vergauwe · Langerock(2026).
# 겹침 대조: 038(문제 내기 · 초시계로 생각할 시간), 029(슬라이드 원리), 067(종이 사용법), 049(초시계 효과). 되풀이하지 않고 이름으로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("074", "레퍼런스 074 · 띄워 두는 화면 — 말하지 않는 시간에도 할 일이 보이게",
         "시작 전 · 실습 중 · 쉬는 시간 · 마칠 때 — 들어와서 할 일 · 먼저 던지는 질문 · 순서 남겨 두기 · 지금 단계 · 남은 시간 · 기다리는 사람 · 돌아올 시각 · 한 줄 쓰기", "레퍼런스 074 · 띄워 두는 화면",
         name="화면 만들기 — 수업 중 띄워 두는 화면: 시작 전 · 실습 · 쉬는 시간 (074)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"; SLT = "#5B6B86"
SRC = "[출처] 원문: Albulescu 외(2022, PLOS ONE) · 닐슨 노먼 그룹 「진행 표시」. 초록만: Shea 외(1999) · Leahy · Sweller(2011) · Bjerrum 외(2014) · Hamilton · Mallett(2018) · Toftness 외(2018) · Kang · Kurtzberg(2019) · Guo(2023) · Hallez · Vallier(2025) · Tan · Nov(2026) · Vergauwe · Langerock(2026)."
SCOPE = "[확인 범위] 연구는 초등학생, 대학생, 의대생, 온라인 참가자를 대상으로 했다. 우리 학교 교육생이나 소방 실습에서 잰 것이 아니다. 견본의 과정 · 시각 · 강의실은 모두 가상이다."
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


DK = "#101F3B"


def board(p, y=300, h=552, f=DK, **kw):
    """띄워 두는 화면 견본의 어두운 바탕"""
    return S(p, 136, y, 808, h, f, radius=14, rd=0, **{**dict(anim="fade"), **kw})


def clock(p, x, y, w, sec, unit="남음", step=1, look="dark", **kw):
    return dict(id=D.nid(p), type="widget", kind="countdown", x=x, y=y, w=w, h=w, sec=sec, unit=unit, mmss=True, look=look, step=step, anim="fade", **kw)


@D.add
def cover(n, N):
    p = "cv"; o = dict(anim="fade")
    els = [T(p, 110, 150, 900, 44, "레퍼런스 · 화면 만들기 · 074 · 2027. 1. 1.", fs=26, color=AMB, weight=700, **o),
        T(p, 110, 214, 860, 270, "수업 중<br>띄워 두는 화면", fs=96, color=WHITE, weight=900, lh=1.25, anim="rise", dur=0.7),
        T(p, 110, 560, 860, 130, "말하지 않는 시간에도<br>할 일이 보이게", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, **o)]
    G = "#1B2C4B"
    for k, (a, b, c) in enumerate([("시작 전", "앉아서 할 일 하나", WHITE), ("실습 중", "순서와 남은 시간", WHITE), ("쉬는 시간", "11:00 에 다시 시작", AMB), ("마칠 때", "한 줄 쓰고 나가기", WHITE)]):
        y = 250 + k * 150; h = k == 2
        els += [S(p, 1040, y, 770, 130, G, radius=14, stroke=AMB if h else "#33496F", sw=4 if h else 2, rd=0, delay=0.2 + k * 0.14, **o), T(p, 1070, y, 210, 130, a, fs=34, color="#C9D3E6", weight=700, valign="middle", lh=1.0, rd=0, delay=0.2 + k * 0.14, **o), T(p, 1280, y, 510, 130, b, fs=44, color=c, weight=900, valign="middle", lh=1.0, rd=0, delay=0.2 + k * 0.14, **o)]
    els.append(T(p, 1390, 910, 420, 44, "견본(가상)", fs=24, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, **o))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 쉬는 시간에 화면에 무엇이 떠 있었는지 기억나는지 묻는다.\n[함께 볼 것] 강의 중 퀴즈와 손들기는 038, 슬라이드 원리는 029, 종이로 주는 사용법은 067, 초시계 효과는 049.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "강사가 말하지 않을 때는 화면이 대신 알려 줍니다")]
    G = [("시작 전", NAVY, ["앉아서 할 일 하나", "질문 하나 먼저 던지기", "자리와 시작 시각"]), ("실습 중", ORG, ["순서를 끝까지 띄워 두기", "지금 단계만 밝게", "남은 시간과 기다리는 사람"]), ("쉬고 마칠 때", GRN, ["돌아올 시각을 가장 크게", "일어나 움직이라고 권하기", "한 줄 쓰고 나가기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "같은 질문을 두 번 받았다면 그 답은 화면에 있어야 합니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 쉬는 시간 화면에 ‘몇 분 쉼’이 아니라 ‘몇 시에 시작’을 적는 것이다.\n[클릭] 1 시작 전, 2 실습 중, 3 쉬고 마칠 때, 4 결론 띠.\n[우리 판단] 세 때로 나눈 것과 아홉 가지, 제목, 결론 띠.\n" + SRC)


@D.add
def differ(n, N):
    p = "df"; els = D.chrome(n, N, "말하는 화면과 다른 점") + [D.H1(p, "띄워 두는 화면은 설명 없이도 혼자 읽혀야 합니다")] + mock(p, "같은 실습, 두 가지 화면(견본 · 가상)")
    els += [hd(p, 304, "× 말할 때 쓰던 장을 그대로 둔다", RED, rk=1), S(p, 136, 358, 808, 160, DK, radius=12, rd=0, anim="fade"), T(p, 136, 358, 808, 160, "가슴압박 실습", fs=56, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=2)]
    els += [hd(p, 538, "○ 띄워 두는 장으로 바꾼다", GRN, step=1, rk=3), S(p, 136, 592, 808, 260, DK, radius=12, rd=0, step=1, anim="fade")]
    for k, (a, b) in enumerate([("지금", "2인 1조, 한 사람이 2분씩"), ("다음", "종이 울리면 자리 바꾸기"), ("막히면", "손을 들고 기다리기")]):
        y = 606 + k * 78; els += [T(p, 160, y, 130, 72, a, fs=32, color=AMB, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.08, 2), rk=4 + k * 2), T(p, 300, y, 620, 72, b, fs=36, color=WHITE, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.08, 2), rk=5 + k * 2)]
    els += panel(p, "강사가 자리를 돌며 봐 주는 동안. 지금 할 일, 다음에 할 일, 막혔을 때 할 일을 적습니다", "설명하던 장을 그대로 띄워 둘 때. 이미 들은 사람만 뜻을 압니다", "이 실습 장을 띄워 두는 화면으로 바꿔 줘. 지금 할 일, 다음에 할 일, 막혔을 때 할 일 세 줄만 남기고 뒷자리에서도 읽히게 크게 써 줘. 설명은 노트로 옮겨 줘")
    els += last(D.band(p, "방금 들어온 사람이 읽고 바로 따라 할 수 있으면 됩니다", 3))
    return D.slide("differ", els, D.light_bg(n), "[말할 내용] 위 화면만 보고 무엇을 할지 말해 보게 한다. 답이 없으면 클릭한다.\n[클릭] 처음 말할 때 쓰던 장, 1 띄워 두는 장과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[우리 판단] 세 줄(지금 · 다음 · 막히면), 견본, 결론 띠. 이 세 줄이 가장 좋다고 잰 연구는 찾지 못했다.\n[함께 볼 것] 말하는 화면에서 글을 줄이는 까닭은 029의 6쪽. 그 원리는 강사가 말하고 있을 때의 이야기라 여기와 어긋나지 않는다.\n" + SRC)


@D.add
def enter(n, N):
    p = "en"; els = D.chrome(n, N, "들어와서 할 일") + [D.H1(p, "시작 전 화면에는 제목보다 할 일을 크게 적습니다")] + mock(p, "견본(가상) — 강의실 문을 열면 보이는 화면")
    els += [board(p), T(p, 166, 318, 748, 50, "심폐소생술 실습 · 2층 대강의실", fs=30, color="#C9D3E6", weight=700, valign="middle", lh=1.0, anim="fade", rk=1)]
    for k, (a, b) in enumerate([("1", "둘씩 짝지어 앉습니다"), ("2", "책상의 확인표에 이름을 씁니다"), ("3", "화면의 질문에 답을 골라 둡니다")]):
        y = 388 + k * 104; els += [T(p, 166, y + 8, 72, 72, a, fs=38, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=36, pad=0, lh=1.0, anim="fade", rd=0, delay=round(k * 0.1, 2)), T(p, 262, y, 660, 88, b, fs=40, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade", rk=2 + k, delay=round(k * 0.1, 2))]
    els += [S(p, 166, 712, 748, 3, "#33496F", shape="rect", radius=0, rd=0, anim="fade"), T(p, 166, 728, 748, 104, "10:00 <span style='font-size:.5em'>에 시작합니다</span>", fs=72, color=AMB, weight=900, valign="middle", lh=1.0, anim="fade", rk=6)]
    els += panel(p, "교육 시작 10분 전부터. 먼저 온 사람이 기다리는 대신 준비를 마칩니다", "과정 이름과 강사 이름만 크게 띄울 때. 어디 앉을지, 무엇을 꺼낼지 한 사람씩 묻게 됩니다", "교육 시작 전에 띄워 둘 화면을 만들어 줘. 들어와서 할 일을 세 가지까지 번호로 크게 적고, 시작 시각을 맨 아래 가장 크게 넣어 줘. 과정 이름과 장소는 작게 해 줘")
    els += last(D.band(p, "‘환영합니다’보다 ‘둘씩 앉으세요’가 먼저입니다", 3))
    return D.slide("enter", els, D.light_bg(n), "[말할 내용] 교육 시작 전 10분 동안 가장 많이 받는 질문 세 가지를 적어 보게 한다. 그 답이 이 화면이다.\n[클릭] 처음 견본, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[우리 판단] 할 일 셋, 시작 시각의 크기, 결론 띠 모두. 시작 전 화면의 효과를 잰 연구는 이번에 찾지 못했다.\n[함께 볼 것] 문과 복도에 붙이는 종이는 045.\n" + SRC)


@D.add
def ask(n, N):
    p = "ak"; els = D.chrome(n, N, "먼저 던지는 질문") + [D.H1(p, "배우기 전에 질문 하나를 띄우면 그 내용이 더 남기 쉽습니다")] + mock(p, "견본(가상) — 시작 전에 띄워 둔 질문")
    els += [board(p, 300, 300), T(p, 166, 322, 748, 110, "쓰러진 사람을 보면<br>가장 먼저 무엇을 합니까?", fs=38, color=WHITE, weight=900, valign="middle", lh=1.35, anim="fade", rk=1)]
    for k, s in enumerate(["119 신고", "주위 안전 확인", "가슴압박"]): els.append(T(p, 166 + k * 253, 458, 242, 116, str(k + 1) + "<br>" + s, fs=31, color=WHITE, weight=800, align="center", valign="middle", fill="#1F3357", radius=12, pad=0, lh=1.35, anim="fade", delay=round(k * 0.08, 2), rk=2 + k))
    els += [hd(p, 620, "시험에서 더 나았나 — 20분 넘는 강의 영상", NAVY, step=1, rk=6)]
    for k, (a, b, c, w) in enumerate([("미리 물은 내용", "더 잘 맞혔다", GRN, MINT), ("묻지 않은 내용", "차이가 없거나 조금", SLT, PALE)]):
        y = 676 + k * 90; els += [T(p, 136, y, 330, 78, a, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=c if k == 0 else BLU2, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=7 + k * 2), T(p, 478, y, 466, 78, b, fs=32, color=c, weight=900, valign="middle", fill=w, radius=12, pad=20, lh=1.0, step=1, anim="fade", rk=8 + k * 2)]
    els += panel(p, "오늘 꼭 남겨야 할 것이 하나 정해져 있을 때. 답은 그 자리에서 말하지 않고 배우면서 확인합니다", "여러 문제를 한꺼번에 띄울 때. 묻지 않은 내용까지 저절로 좋아지지는 않습니다", "이 교안에서 꼭 기억해야 할 내용 하나를 골라 시작 전에 띄울 질문으로 바꿔 줘. 보기는 셋, 헷갈리기 쉬운 것으로 해 줘. 정답은 화면에 넣지 말고 몇 쪽에서 풀리는지 노트에 적어 줘")
    els += last(D.band(p, "질문은 하나만, 오늘 꼭 남길 것으로 고릅니다", 3))
    return D.slide("ask", els, D.light_bg(n), "[말할 내용] 정답은 2번이다. 여기서는 바로 말하지 말고 ‘왜 그것을 골랐는지’만 한 사람에게 묻는다.\n[클릭] 처음 질문, 1 연구 결과와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Toftness 외(2018) — 20분 넘는 실제 강의 영상을 보기 전에 질문에 답한 학생들이 시험에서 전체적으로, 특히 미리 물은 내용에서 더 잘했다. 묻지 않은 내용은 첫 실험에서 차이가 없었고 둘째 실험에서는 조금 나은 데 그쳤다. 연구진은 이득이 있지만 제한적이라고 정리했다.\n"
        "[읽는 법] 대학 강의 영상으로 잰 것이다. 교실 수업에서는 결과가 엇갈린다는 정리도 있다(King-Shepard 외 2021 초록).\n[우리 판단] 견본 질문, 하나만 던지기, 결론 띠.\n[함께 볼 것] 수업 가운데 문제 내기는 038.\n" + SRC)


@D.add
def steps(n, N):
    p = "st"; els = D.chrome(n, N, "순서 남겨 두기") + [D.H1(p, "실습 순서는 말로 끝내지 않고 끝까지 띄워 둡니다")] + mock(p, "말은 지나가고, 글은 남습니다(견본 · 가상)")
    els += [hd(p, 304, "말로만 들은 순서 — 30초 뒤", RED, rk=1)]
    for k, s in enumerate(["안전 확인", "반응 확인", "……", "……", "가슴압박"]):
        lost = "…" in s; els.append(T(p, 136 + k * 163, 358, 154, 96, s, fs=29, color=GRY if lost else INK, weight=800, align="center", valign="middle", fill=PINK if lost else PALE, radius=10, pad=0, lh=1.0, anim="fade", delay=round(k * 0.08, 2), rd=0))
    els += [T(p, 136, 464, 808, 48, "긴 설명은 처음과 끝만 남기 쉽습니다", fs=28, color=SLT, weight=700, valign="middle", lh=1.0, anim="fade", rk=2)]
    els += [hd(p, 530, "○ 화면에 남아 있는 순서", GRN, step=1, rk=3), S(p, 136, 584, 808, 268, DK, radius=12, rd=0, step=1, anim="fade")]
    for k, s in enumerate(["안전 확인", "반응 확인", "119 신고", "AED 부탁", "가슴압박", "AED 붙이기"]):
        r, c = divmod(k, 2); els.append(T(p, 162 + c * 390, 596 + r * 82, 372, 76, "<span style='color:#FFB37A'>" + str(k + 1) + "</span>&nbsp;&nbsp;" + s, fs=38, color=WHITE, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.05, 2), rk=4 + k))
    els += panel(p, "순서가 넷을 넘거나 손으로 하면서 봐야 할 때. 말로 알려 줄 때도 한 단계마다 잠깐 쉬어 줍니다", "순서를 들려주며 계속 따라 말하게 할 때. 지시를 해내는 정도가 오히려 조금 떨어진 실험이 있습니다", "이 실습 설명을 번호 붙은 순서로 바꿔 줘. 한 줄에 동작 하나, 한 줄은 열 자 안쪽으로 해 줘. 실습이 끝날 때까지 띄워 둘 거라 뒷자리에서도 읽히게 크게 만들어 줘")
    els += last(D.band(p, "순서를 다시 물어보는 사람이 있다면 화면에서 사라진 것입니다", 3))
    return D.slide("steps", els, D.light_bg(n), "[말할 내용] 여섯 단계를 말로만 한 번 불러 주고 그대로 말해 보게 한 뒤 클릭한다.\n[클릭] 처음 말로만 들은 순서, 1 화면에 남은 순서와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Leahy · Sweller(2011) — 초등학생에게 그래프 읽는 법을 가르칠 때, 설명이 길면 글로 남긴 쪽이 말로 들려준 쪽보다 나았다. 설명을 짧게 줄이자 결과가 뒤집혀 그림에 말을 붙인 쪽이 나았다. 지나가 버리는 긴 말은 머리에 담아 두기 어렵기 때문이라고 풀이했다.\n"
        "[사실 · 초록] Vergauwe · Langerock(2026) — 젊은 어른 40명에게 말로 된 지시를 외워 해 보게 했더니, 사이에 빈 시간을 주면 크게 나아졌고 스스로 말로 되풀이하게 하면 조금 나빠졌다. 다시 들려주기도 도움이 됐지만 빈 시간보다 낫지는 않았다.\n"
        "[읽는 법] 윗줄의 ‘처음과 끝만 남는’ 그림은 설명용이다. 우리가 잰 것이 아니다. 짧은 지시는 말로만 해도 된다.\n[확인 필요] 심폐소생술 순서는 우리 심폐소생술 교안을 따른다. 여기 견본은 그 교안의 순서를 줄여 옮긴 것이다.\n[우리 판단] 넷, 열 자, 결론 띠.\n" + SRC)


@D.add
def now(n, N):
    p = "nw"; els = D.chrome(n, N, "지금 단계만 밝게") + [D.H1(p, "순서는 다 보여 주되 지금 할 단계만 밝힙니다")] + mock(p, "견본(가상) — 클릭할 때마다 밝은 칸이 내려갑니다")
    els += [board(p)]
    li = ["안전 확인", "반응 확인", "119 신고 · AED 부탁", "가슴압박", "AED 붙이기"]
    for k, s in enumerate(li):
        y = 318 + k * 104; els.append(T(p, 160, y, 760, 92, str(k + 1) + "&nbsp;&nbsp;&nbsp;" + s, fs=38, color="#8FA3C4", weight=700, valign="middle", fill="#172B50", radius=12, pad=26, lh=1.0, anim="fade", rk=1 + k))
    for k in range(3):
        y = 318 + k * 104; e = T(p, 160, y, 760, 92, str(k + 1) + "&nbsp;&nbsp;&nbsp;" + li[k] + "&nbsp;&nbsp;<span style='font-size:.7em'>지금</span>", fs=42, color=WHITE, weight=900, valign="middle", fill=ORG, radius=12, pad=26, lh=1.0, step=k + 1, anim="fade", rd=0)
        if k < 2: e["exit"] = k + 2
        els.append(e)
    pn = panel(p, "모두 같은 단계를 함께 할 때. 강사가 넘기면 늦은 사람도 어디인지 바로 찾습니다", "조마다 빠르기가 다를 때. 화면이 앞서가면 느린 조가 건너뜁니다. 이때는 순서만 띄워 둡니다", "이 순서표를 클릭할 때마다 지금 단계 하나만 주황 바탕으로 밝아지게 만들어 줘. 나머지 단계는 지우지 말고 흐리게 남겨 줘. 밝아진 칸에는 ‘지금’이라고 적어 줘")
    for e in pn: e["step"] += 2
    els += pn + last(D.band(p, "지난 단계도 지우지 않습니다. 놓친 사람이 돌아볼 곳입니다", 5))
    return D.slide("now", els, D.light_bg(n), "[말할 내용] 클릭마다 단계를 소리 내어 부르고 모두 따라 하게 한다.\n[클릭] 1~3 밝은 칸이 내려감(3에서 언제 쓰나도 나옴), 4 시킬 말, 5 결론 띠.\n"
        "[사실] 볼 곳을 가리켜 주는 것의 근거는 029의 4쪽에 있다. 여기서는 되풀이하지 않는다.\n[우리 판단] 조마다 빠르기가 다를 때는 쓰지 않기, 지난 단계 남기기, 결론 띠.\n" + SRC)


@D.add
def timer(n, N):
    p = "tm"; els = D.chrome(n, N, "남은 시간") + [D.H1(p, "남은 시간은 보여 주되 실력을 올리는 도구로 보지 않습니다")] + mock(p, "견본(가상) — 6분 실습, 누르면 시계가 갑니다")
    els += [board(p, 300, 330), clock(p, 166, 325, 280, 360), T(p, 480, 340, 440, 60, "이번 차례", fs=30, color="#C9D3E6", weight=700, valign="middle", lh=1.0, anim="fade", rk=1), T(p, 480, 400, 440, 80, "3번째 / 14", fs=54, color=WHITE, weight=900, valign="middle", lh=1.0, anim="fade", rk=2), T(p, 480, 500, 440, 100, "1분 남으면<br>정리를 시작합니다", fs=34, color=AMB, weight=800, valign="middle", lh=1.4, anim="fade", rk=3)]
    for k, (a, b, c, w) in enumerate([("시험 전 불안", "줄었다", GRN, MINT), ("딴짓", "줄었다", GRN, MINT), ("점수", "차이 없었다", SLT, PALE)]):
        x = 136 + k * 273; els += [T(p, x, 700, 262, 152, a + "<br><b style='font-size:1.15em'>" + b + "</b>", fs=31, color=c, weight=700, align="center", valign="middle", fill=w, radius=12, pad=0, lh=1.5, step=1, anim="fade", delay=round(k * 0.08, 2), rk=6 + k)]
    els += [T(p, 136, 644, 808, 46, "시계를 보여 준 5분 수학 시험(초등학생 44명)", fs=28, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade", rk=5)]
    els += panel(p, "끝나는 때가 정해진 실습과 토의. 남은 시간과 몇 번째 차례인지를 함께 띄웁니다", "안전이 걸린 동작을 처음 배울 때. 시계에 쫓겨 서두르게 할 까닭이 없습니다. 소리도 꺼 둡니다", "이 실습 장에 6분 초시계를 넣어 줘. 클릭하면 시작하고, 분과 초로 보여 줘. 옆에는 몇 번째 차례인지, 1분 남았을 때 무엇을 할지 적어 줘. 소리는 넣지 마")
    els += last(D.band(p, "시계의 쓸모는 재촉이 아니라 안심입니다", 3))
    return D.slide("timer", els, D.light_bg(n), "[말할 내용] 실제로 시계를 돌려 놓고 설명한다. 시계가 신경 쓰이는 사람이 있는지 묻는다.\n[클릭] 1 시계 시작 · 연구 결과 · 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Hallez · Vallier(2025) — 7~9살 44명이 남은 시간이 보이는 시계가 있을 때와 없을 때 수학 시험을 봤다. 시작하기 전 불안은 시계가 있을 때 더 낮았고 주의가 흐트러진 행동도 줄었지만 점수 차이는 없었다. 시계를 보는 버릇은 사람마다 크게 달라, 네 명 가운데 한 명은 5분 동안 일곱 번 넘게 봤다.\n"
        "[사실 · 초록] Tan · Nov(2026) — 화면이 멈춰 기다리게 한 온라인 실험(425명)에서는 남은 시간을 보여 주면 지난 시간을 보여 줄 때보다 답답함이 컸고, 아무것도 안 보여 주면 더 길게 느꼈다. 기다린 뒤의 성적 차이는 없었다. 하는 일이 있을 때와 그냥 기다릴 때는 다르다는 뜻으로 읽었다.\n"
        "[읽는 법] 어른의 몸으로 하는 실습에서 잰 것이 아니다.\n[TAESTEP] 초시계 요소 countdown(sec 360 · mmss). 클릭에 시작하고 되돌리면 처음으로 돌아간다.\n[우리 판단] 1분 남았을 때 할 일, 소리 끄기, 결론 띠.\n" + SRC)


@D.add
def wait(n, N):
    p = "wt"; els = D.chrome(n, N, "기다리는 사람") + [D.H1(p, "기다리는 사람에게도 볼 것을 하나 줍니다")] + mock(p, "견본(가상) — 실습 화면의 오른쪽 절반")
    els += [board(p, 300, 270)]
    for k, (t, c, li) in enumerate([("하는 사람", ORG, ["순서대로 끝까지", "소리 내어 말하며"]), ("기다리는 사람", "#2F5C94", ["빠진 단계 찾기", "끝나면 하나만 말해 주기"])]):
        x = 160 + k * 386
        els += [T(p, x, 320, 374, 62, t, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=10, pad=0, lh=1.0, anim="fade", delay=k * 0.1, rk=1 + k * 3)]
        for j, s in enumerate(li): els.append(T(p, x, 396 + j * 78, 374, 70, s, fs=31, color=WHITE, weight=700, align="center", valign="middle", fill="#1F3357", radius=10, pad=0, lh=1.0, anim="fade", delay=round(k * 0.1 + j * 0.05, 2), rk=2 + k * 3 + j))
    els += [hd(p, 590, "기관지내시경 모의 실습(의대생 36명)", NAVY, step=1, rk=8)]
    for k, (a, w, b, c) in enumerate([("혼자", 460, "10번 직접", BLU2), ("둘이 번갈아", 230, "5번 직접 + 5번 보기", ORG)]):
        y = 644 + k * 66; els += [T(p, 136, y, 170, 56, a, fs=29, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade", rk=9 + k * 2), S(p, 310, y + 6, w, 44, c, shape="rect", radius=4, rd=0, step=1, anim="wipe", dur=0.5), T(p, 310 + w + 14, y, 634 - w - 14, 56, b, fs=28, color=c if k else SLT, weight=900, valign="middle", lh=1.0, step=1, anim="fade", rk=10 + k * 2)]
    els += [T(p, 136, 784, 808, 68, "3주 뒤까지 실력 차이가 보이지 않았습니다", fs=33, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.0, step=1, anim="fade", delay=0.3, rk=14)]
    els += panel(p, "장비보다 사람이 많은 실습. 둘을 한 조로 묶고 번갈아 하며, 보는 사람에게 찾을 것을 정해 줍니다", "한 사람이 몰아서 다 하고 바꿀 때. 번갈아 한 쪽이 몰아서 한 쪽보다 나았던 실험이 있습니다", "이 실습 화면에 ‘기다리는 사람이 할 일’ 칸을 만들어 줘. 확인표에서 빠지기 쉬운 단계 셋을 골라 그것만 보게 해 줘. 끝나면 짝에게 해 줄 말도 한 문장으로 적어 줘")
    els += last(D.band(p, "줄 서 있는 시간도 정해 주면 연습이 됩니다", 3))
    return D.slide("wait", els, D.light_bg(n), "[말할 내용] 공기호흡기 실습에서 한 사람이 매는 동안 나머지가 무엇을 하고 있었는지 떠올리게 한다.\n[클릭] 처음 견본, 1 연구 결과와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Bjerrum 외(2014) — 의대생 36명을 혼자 하는 쪽과 둘이 번갈아 하는 쪽으로 나눴다. 연습 거리는 모의 증례 10개였고, 둘이 번갈아 한 쪽은 직접 한 양이 절반이었다. 3주 뒤 시험까지 두 쪽의 차이가 나타나지 않았고 강사와 시간은 한 사람 몫만 들었다.\n"
        "[사실 · 초록] Shea 외(1999) — 균형 잡기 과제에서 하기 · 보기 · 이야기를 번갈아 한 쌍이 혼자 한 쪽을 앞질렀다. 한 가지를 몰아서 한 뒤 바꾼 쌍은 번갈아 한 쌍보다 대체로 못했다.\n"
        "[읽는 법] ‘차이가 나타나지 않았다’는 ‘똑같다’를 증명한 것이 아니다. 숨이 차고 힘이 드는 소방 실습에서 직접 하는 횟수를 줄여도 된다는 뜻으로 쓰지 않는다.\n[계산] 10의 절반 = 5.\n[우리 판단] 기다리는 사람의 할 일, 결론 띠.\n" + SRC)


@D.add
def rest(n, N):
    p = "rs"; els = D.chrome(n, N, "돌아올 시각") + [D.H1(p, "쉬는 시간에는 몇 분인지보다 몇 시인지를 크게 적습니다")] + mock(p, "견본(가상) — 쉬는 시간 화면")
    els += [board(p), T(p, 166, 322, 500, 54, "쉬는 시간", fs=36, color="#C9D3E6", weight=800, valign="middle", lh=1.0, anim="fade", rk=1), T(p, 166, 384, 510, 150, "11:00", fs=140, color=WHITE, weight=900, valign="middle", lh=1.0, anim="fade", rk=2), T(p, 166, 540, 510, 60, "에 다시 시작합니다", fs=40, color=AMB, weight=900, valign="middle", lh=1.0, anim="fade", rk=3),
            clock(p, 686, 336, 236, 570), S(p, 166, 636, 748, 3, "#33496F", shape="rect", radius=0, rd=0, anim="fade"), T(p, 166, 654, 140, 80, "돌아오면", fs=30, color="#C9D3E6", weight=700, valign="middle", lh=1.0, anim="fade", rk=5), T(p, 316, 654, 600, 80, "짝과 마네킹 앞에 앉기", fs=38, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade", rk=6), T(p, 166, 744, 140, 80, "지금", fs=30, color="#C9D3E6", weight=700, valign="middle", lh=1.0, anim="fade", rk=7), T(p, 316, 744, 600, 80, "일어나서 걷기 · 물 마시기", fs=38, color=WHITE, weight=800, valign="middle", lh=1.0, anim="fade", rk=8)]
    els += panel(p, "쉬는 시간이 시작될 때마다. 돌아올 시각, 돌아와서 할 일, 지금 할 일을 띄웁니다", "‘10분 휴식’만 적을 때. 늦게 나간 사람은 언제부터 10분인지 모릅니다", "쉬는 시간 화면을 만들어 줘. 다시 시작하는 시각을 가장 크게, 그 옆에 남은 시간 초시계를 작게 넣어 줘. 아래에는 돌아와서 할 일 한 줄만 적어 줘. 시각은 내가 바꾸기 쉽게 따로 둬 줘")
    els += last(D.band(p, "복도에 나간 사람에게는 화면의 시계가 안 보입니다. 시각을 말로도 알립니다", 3))
    return D.slide("rest", els, D.light_bg(n), "[말할 내용] ‘10분 쉽니다’와 ‘11시에 시작합니다’ 가운데 어느 쪽이 덜 늦는지 겪은 대로 말하게 한다.\n[클릭] 1 시계 시작 · 언제 쓰나, 2 시킬 말, 3 결론 띠. 시계는 견본이라 클릭할 때 9분 30초부터 간다.\n"
        "[사실 — 원문] 닐슨 노먼 그룹 — 얼마나 기다려야 하는지 알면 그 시간을 어떻게 쓸지 스스로 정할 수 있다. 전화로 15~20분 기다려야 한다는 안내를 받은 일을 예로 들었다. 화면이 느릴 때의 글이고 수업의 쉬는 시간을 다룬 것은 아니다.\n"
        "[확인 필요] 시각을 적으면 덜 늦는지 잰 연구는 찾지 못했다. 써 보고 돌아온 사람 수를 세어 보면 된다.\n[TAESTEP] 초시계 요소 countdown(sec 570 · mmss, 시계를 켤 때 이미 30초가 지났다고 본 값). 열 분을 넘는 시계는 글자가 테두리에 닿으므로 원을 키우거나 9분대로 맞춘다.\n[우리 판단] 시각을 가장 크게, 세 줄 구성, 결론 띠.\n" + SRC)


@D.add
def move(n, N):
    p = "mv"; els = D.chrome(n, N, "쉬는 법 권하기") + [D.H1(p, "쉬는 시간에는 휴대폰보다 몸을 움직이라고 권합니다")] + mock(p, "10분 안쪽의 쉼을 모은 연구(2022) — 쉬면 무엇이 나아지나")
    for k, (a, v, b, c) in enumerate([("기운", 0.36, "조금 늘었다", GRN), ("피로", 0.35, "조금 줄었다", GRN), ("일의 결과", 0.16, "뚜렷하지 않았다", GRY)]):
        y = 312 + k * 78; els += [T(p, 136, y, 180, 64, a, fs=33, color=NAVY, weight=800, valign="middle", lh=1.0, anim="fade", rk=1 + k * 2), S(p, 320, y + 8, 340, 48, PALE, shape="rect", radius=4, rd=0, anim="fade"), S(p, 320, y + 8, int(340 * v / 0.5), 48, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.5, delay=k * 0.1), T(p, 676, y, 268, 64, b, fs=30, color=c if c != GRY else SLT, weight=900, valign="middle", lh=1.0, anim="fade", rk=2 + k * 2)]
    els += [hd(p, 568, "50분 온라인 강의 중간의 쉼(2023) — 바로 본 시험", NAVY, step=1, rk=8)]
    for k, (a, b, c, f) in enumerate([("몸 풀기", "가장 나았다", GRN, MINT), ("SNS 보기", "그보다 못했다", RED, PINK), ("안 쉬기", "그보다 못했다", SLT, PALE)]): els.append(T(p, 136 + k * 273, 624, 262, 110, a + "<br><b>" + b + "</b>", fs=31, color=c, weight=700, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.45, step=1, anim="fade", delay=round(k * 0.08, 2), rk=9 + k))
    els += [T(p, 136, 752, 808, 100, "같은 연구에서 2분씩 세 번 쉰 쪽은<br>6분을 한 번 쉰 쪽보다 시험을 못 봤습니다", fs=30, color=INK, weight=700, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.45, step=1, anim="fade", delay=0.3, rk=13)]
    els += panel(p, "앉아서 듣는 시간이 길 때. ‘일어나 어깨 풀기’처럼 바로 할 수 있는 말로 적습니다", "쉬게 하면 저절로 더 배운다고 말할 때. 기운은 나아져도 성적까지 오른다고 하기는 어렵습니다", "쉬는 시간 화면에 자리에서 할 수 있는 몸 풀기를 세 가지만 넣어 줘. 한 줄에 동작 하나, 다친 사람도 할 수 있는 쉬운 것으로 해 줘. 하라고 시키는 말투 말고 권하는 말투로 써 줘")
    els += last(D.band(p, "짧게 여러 번보다 한 번 제대로 쉬게 합니다", 3))
    return D.slide("move", els, D.light_bg(n), "[말할 내용] 이 장을 띄운 채 모두 일어나 어깨를 한 번 돌린다.\n[클릭] 처음 모은 연구, 1 강의 중간의 쉼과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] Albulescu 외(2022) — 10분 안쪽의 쉼을 다룬 연구를 모았다. 기운 d = 0.36(95% 0.16~0.55), 피로 d = 0.35(0.19~0.50)로 작지만 뚜렷했고, 일의 결과는 d = 0.16(−0.04~0.37)으로 뚜렷하지 않았다. 쉼이 길수록 결과에 도움이 되는 쪽이었다. 막대 길이는 이 d 값을 0.5 를 끝으로 그렸다.\n"
        "[사실 · 초록] Guo(2023, 맥매스터 대학 학위논문) — 50분 녹화 강의에서 2분씩 세 번 쉰 쪽이 6분 한 번 쉰 쪽과 안 쉰 쪽보다 바로 본 시험 점수가 낮았다. 다른 실험에서는 몸 풀기로 쉰 쪽이 SNS 로 쉰 쪽과 안 쉰 쪽보다 나았다.\n"
        "[사실 · 초록] Kang · Kurtzberg(2019) — 머리 쓰는 과제 중간에 휴대폰으로 쉰 사람이 가장 지쳤고 뒤 과제를 가장 못했다. 안 쉰 것과 비슷했다.\n"
        "[읽는 법] 학위논문 하나와 학회 초록 하나다. 온라인 강의 이야기라 교육장에서 그대로라고 말하지 않는다. 휴대폰을 막는 근거로 쓰지 않는다.\n[우리 판단] 한 번 제대로 쉬기, 권하는 말투, 결론 띠.\n" + SRC)


@D.add
def leave(n, N):
    p = "lv"; els = D.chrome(n, N, "마칠 때") + [D.H1(p, "마지막 화면은 감사 인사보다 한 줄 쓰기로 둡니다")] + mock(p, "견본(가상) — 마칠 때 띄워 두는 화면")
    els += [board(p, 300, 380), T(p, 166, 322, 748, 60, "나가기 전에 한 줄만", fs=36, color=AMB, weight=900, valign="middle", lh=1.0, anim="fade", rk=1), T(p, 166, 392, 748, 130, "오늘 배운 것 가운데<br>내 근무지에서 쓸 것 하나", fs=46, color=WHITE, weight=900, valign="middle", lh=1.35, anim="fade", rk=2), T(p, 166, 546, 748, 100, "쓴 종이는 문 옆 상자에", fs=34, color=WHITE, weight=700, align="center", valign="middle", fill="#1F3357", radius=12, pad=0, lh=1.0, anim="fade", rk=3)]
    els += [T(p, 136, 700, 398, 152, "떠오른 생각 쓰기<br><b>내 생활과 관련 있다고 더 느낌</b>", fs=28, color=GRN, weight=700, align="center", valign="middle", fill=MINT, radius=12, pad=0, lh=1.5, step=1, anim="fade", rk=5), T(p, 546, 700, 398, 152, "강사 물음에 답하기<br><b>그렇게 느낀 정도가 낮음</b>", fs=28, color=SLT, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.5, step=1, anim="fade", delay=0.1, rk=6)]
    els += panel(p, "수업의 마지막 3분. 다 쓴 사람부터 나가게 하면 화면만으로 마무리가 됩니다", "‘느낀 점을 쓰세요’라고 넓게 물을 때. 소감만 모이고 쓸 곳은 남지 않습니다", "마칠 때 띄워 둘 화면을 만들어 줘. 내 근무지에서 쓸 것 하나를 적게 하는 질문을 크게 넣고, 종이를 어디에 낼지 적어 줘. 이름은 쓰지 않아도 된다고 알려 줘")
    els += last(D.band(p, "나온 종이에서 같은 말이 셋이면 다음 교안에 반영합니다", 3))
    return D.slide("leave", els, D.light_bg(n), "[말할 내용] 실제로 한 줄을 쓰게 하고 두 장만 골라 읽어 준다.\n[클릭] 처음 견본, 1 연구 결과와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Hamilton · Mallett(2018) — 대학 수업 끝에 스스로 떠올린 생각을 짧게 쓴 학생이 강사가 낸 내용 질문에 답한 학생보다 배운 것이 자기 생활과 관련 있다고 더 느꼈고, 그렇게 느낄수록 시험 점수가 높았다.\n"
        "[읽는 법] 관련 있다는 느낌과 점수가 함께 갔다는 결과다. 한 줄 쓰기가 점수를 곧바로 올렸다고 말하지 않는다.\n[함께 볼 것] 교육 설문은 043. 이 한 줄은 설문을 대신하지 않는다.\n[TAESTEP] 마지막 장을 넘기면 나오는 끝 화면은 강사가 시간을 보는 곳이라 교육생에게 띄워 둘 화면으로는 이 장을 쓴다.\n[우리 판단] 질문 문구, 3분, 셋이면 반영, 결론 띠.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "우리 교안에는 세 가지만 더하면 됩니다")]
    M = [("이미 있는 것", NAVY, ["쉬는 시간 장 넷", "생각할 시간 초시계", "2인 1조 실습 순서"], "심폐소생술 · 실기평가 해설 · 통제단 교안"), ("더하면 좋은 것", ORG, ["시작 전 화면 한 장", "기다리는 사람 할 일", "마칠 때 한 줄 쓰기"], "교안은 이번에 고치지 않음. 고를 거리만"), ("확인할 것", GRN, ["쉬는 시간에 시작 시각", "뒷자리에서 읽히는지", "화면 보호기 꺼 두기"], "첫 교육 전에 강의실에서 한 번 띄워 보기")]
    for k, (t, c, li, foot) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 630, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, t, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 6 + 1, **o)]
        for j, s in enumerate(li): els.append(T(p, x + 24, 352 + j * 134, 505, 118, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=14, lh=1.3, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 6 + 2 + j, **o))
        els.append(T(p, x + 24, 764, 505, 92, foot, fs=27, color=c, weight=700, align="center", valign="middle", lh=1.35, anim="fade", rk=k * 6 + 5, **o))
    els += last(D.band(p, "하나만 한다면 — 쉬는 시간 장에 다시 시작하는 시각을 크게 적습니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 다음 교육에 쓸 교안을 하나 정하고, 세 가지 가운데 무엇부터 넣을지 고르게 한다.\n[클릭] 1 이미 있는 것, 2 더하면 좋은 것, 3 확인할 것, 4 결론 띠.\n"
        "[제목의 세 가지] 시작 전 화면, 기다리는 사람 할 일, 마칠 때 한 줄 쓰기.\n"
        "[우리 자료 — 2027. 1. 1. 교안 파일에서 확인] 쉬는 시간 장: 심폐소생술 교안 28쪽(10분, 돌아와서 할 일까지 적혀 있음), 실기평가표 해설(지휘대장) 37쪽과 (선착대장) 30쪽(10분 초시계), 긴급구조통제단 운영 실무 22쪽(10분). 공기호흡기 교안은 88분 동안 14차례 돌아가는 실습이라 기다리는 사람이 할 일이 특히 쓸모 있다.\n"
        "[Claude 에게 시킬 말] ‘심폐소생술 교안에 시작 전 화면 한 장과 마칠 때 화면 한 장을 만들어 보여 줘. 교안에는 아직 넣지 말고 그림으로만 보여 줘.’\n[우리 판단] 세 칸과 결론 띠.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "띄워 두고도 아무도 보지 않는 여섯 가지입니다")]
    xs = [("제목만 큰 화면", "무엇을 할지 묻게 된다", "할 일을 크게"), ("설명이 가득한 화면", "서서는 읽지 않는다", "세 줄까지"), ("‘10분 휴식’만 적기", "언제 끝나는지 모른다", "시작 시각"), ("째깍거리는 초시계", "마음만 급해진다", "소리 끄기"), ("기다리는 사람은 빈손", "줄만 길어진다", "볼 것 하나"), ("배경 음악과 영상", "할 일이 묻힌다", "멈춘 화면")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 가장 자주 받는 질문의 답을 시작 전 화면에 적습니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 여섯 가지 가운데 우리 교육에서 본 것을 손들게 한다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 교안에서 강사가 말하지 않는 시간이 어디인지 찾아 줘. 그때 화면에 무엇이 떠 있는지 쪽 번호와 함께 표로 적고, 할 일이 안 보이는 장을 골라 줘. 고치지는 말아 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭 모두. 배경 음악 · 영상이 할 일을 가린다는 것도 우리 판단이다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "수업 화면에서 직접 잰 연구는 드뭅니다")]
    rows = [("원문 읽음", "짧은 쉼을 모은 연구(2022, 공개 논문)<br>닐슨 노먼 그룹 「진행 표시」", NAVY), ("연구 초록만", "먼저 던지는 질문(2018) · 긴 말과 글(2011) · 말로 된 지시(2026) · 초시계(2025 · 2026)<br>둘이 번갈아 연습(1999 · 2014) · 쉬는 법(2019 · 2023) · 한 줄 쓰기(2018)", "#33527F"),
            ("찾지 못한 것", "시작 전 화면의 효과, 돌아올 시각을 적으면 덜 늦는지<br>소방 실습에서 잰 연구", "#7C8AA3"), ("우리가 정한 것", "지금 · 다음 · 막히면 세 줄, 시각을 가장 크게, 소리 끄기, 1분 남았을 때 정리<br>견본의 과정 · 시각 · 강의실은 모두 가상", GRN)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2027. 1. 1. — 우리 교육장에서 써 보고 고쳐 가야 합니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[원문 주소] doi.org/10.1371/journal.pone.0272460 · nngroup.com/articles/progress-indicators.\n"
        "[초록 주소] doi.org/10.1016/j.jarmac.2018.06.003 · doi.org/10.1002/acp.1787 · doi.org/10.1080/15248372.2026.2649214 · doi.org/10.3390/ejihpe15120243 · doi.org/10.1145/3772318.3790475 · doi.org/10.1080/00222899909600983 · doi.org/10.1111/medu.12398 · doi.org/10.5465/ambpp.2019.10664abstract · hdl.handle.net/11375/28826 · doi.org/10.1177/1469787418779158.\n"
        "[다음에 볼 것] 세 가지를 심폐소생술 교안에 넣어 보고 받는 질문이 줄었는지 세어 보기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
