#!/usr/bin/env python3
# 레퍼런스 053 · 답이 오는 공지 쓰기 — 2026-12-29 (UI · UX 레퍼런스 교안 21회차 · 갈래 U8 화면 글쓰기: 회신 · 신청을 받는 단톡방 · 문자 · 메일)
# 원문 읽음(2026-12-29): Hallsworth 외(2015, PLOS ONE) 병원 예약 문자 실험 / 닐슨 노먼 그룹 「Transactional Notifications」 · 「Email Subject Lines」.
# 초록만: Milkman 외(2011), Lieberman 외(2021), Knowles 외(2021), Damgaard · Gravert(2017), Fatkin · Lansdown(2017), Damberg 외(2020).
# 검색 요약: Rogers · Lasky-Fink 짧은 메일 실험(책 · 기사), Barron · Yechiam(2002).
# 겹침 대조: 033 의 9장(문자 첫 줄에 날짜와 할 일), 044 의 12장(바뀐 일정은 전과 후), 006 의 16장(공지 그림), 042(신청 뒤 접수 문자).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("053", "레퍼런스 053 · 답이 오는 공지 쓰기 — 짧게, 부탁은 하나, 답은 번호로",
         "머리표 · 줄이기 · 부탁 하나 · 이름 부르기 · 가까운 마감 · 번호로 답하기 · 시각 적게 하기 · 까닭을 숫자로 · 다시 알리기 · 보낼 곳 고르기 · 드론 교육 안내 견본", "레퍼런스 053 · 답이 오는 공지 쓰기",
         name="화면 만들기 — 답이 오는 공지 쓰기 (053)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; AMB = "#FFB37A"; BLU2 = "#7F95B8"
SRC = "[출처] 원문: Hallsworth 외(2015) · 닐슨 노먼 그룹 알림 안내와 메일 제목 안내. 초록만: Milkman 외(2011) · Lieberman 외(2021) · Knowles 외(2021) · Damgaard와 Gravert(2017) · Fatkin과 Lansdown(2017) · Damberg 외(2020). 검색 요약: Rogers와 Lasky-Fink의 짧은 메일 실험 · Barron과 Yechiam(2002)."
SCOPE = "[확인 범위] 연구는 병원 예약 · 예방접종 · 검진 · 설문 · 기부에서 잰 것이다. 우리나라 직장 단톡방이나 교육 안내에서 잰 것이 아니다. 견본의 날짜 · 인원 · 이름은 모두 가상이다."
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


@D.add
def cover(n, N):
    p = "cv"; els = [T(p, 110, 150, 950, 44, "레퍼런스 · 화면 만들기 · 053 · 2026. 12. 29.", fs=26, color=AMB, weight=700, anim="fade"),
        T(p, 110, 214, 950, 270, "답이 오는<br>공지 쓰기", fs=104, color=WHITE, weight=900, lh=1.2, anim="rise", dur=0.7),
        T(p, 110, 560, 900, 130, "짧게 쓰고, 부탁은 하나만,<br>답은 번호로 받습니다", fs=32, color="#C9D3E6", weight=500, lh=1.5, anim="fade", delay=0.3),
        T(p, 110, 966, 1000, 44, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=26, color="#C9D3E6", weight=600, anim="fade")]
    els += [S(p, 1060, 220, 740, 330, WHITE, radius=22, rd=0, anim="rise", dur=0.6), T(p, 1096, 244, 670, 280, "<b>[회신 1. 8.(금)까지]</b><br>1월 20일 드론 교육에 오십니까?<br>번호만 답해 주세요.<br><b>1 갑니다 &nbsp; 2 못 갑니다</b>", fs=38, color=NAVY, weight=600, valign="middle", lh=1.55, rd=0, anim="fade", delay=0.1)]
    for k, t in enumerate(["1", "1", "2"]): els.append(T(p, 1420 + k * 130, 590, 116, 96, t, fs=50, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if t == "1" else "#5B6B86", radius=18, pad=0, lh=1.0, rd=0, anim="pop", dur=0.4, delay=round(0.4 + k * 0.15, 2)))
    els.append(T(p, 1060, 720, 740, 50, "견본(가상)", fs=26, color="#C9D3E6", weight=700, align="right", valign="middle", lh=1.0, rd=0, anim="fade"))
    return D.slide("cover", els, D.dark_bg(), "[말할 내용] 단톡방에 올렸는데 답이 없을 때, 사람이 아니라 글을 먼저 고친다.\n[함께 볼 것] 문자 첫 줄은 033의 9쪽, 바뀐 일정 알리기는 044의 12쪽, 신청 뒤 보내는 문자는 042.\n" + SRC + "\n" + SCOPE)


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지") + [D.H1(p, "답이 안 오는 것은 대개 글이 답하기 어려워서입니다")]
    G = [("쓰기 전", NAVY, ["보낼 곳 고르기", "부탁은 하나만 남기기", "못 하면 생기는 일 세어 보기"]), ("쓸 때", ORG, ["맨 앞에 ‘회신’과 날짜", "마감은 가까운 날로", "답은 번호로 받기"]), ("보낸 뒤", GRN, ["안 한 사람에게만 다시", "이름을 불러 따로 묻기", "모은 결과를 알려 주기"])]
    for k, (t, c, li) in enumerate(G):
        x = 110 + k * 573
        els += [D.card(p, x, 244, 553, 620, step=k + 1, anim="rise", dur=0.45), S(p, x, 244, 553, 12, c, shape="rect", radius=0, rd=0, step=k + 1, anim="fade"), T(p, x + 28, 284, 497, 76, t, fs=46, color=c, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", rk=k * 5 + 1)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 392 + j * 150, 497, 126, s, fs=34, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=16, lh=1.35, step=k + 1, anim="fade", delay=round(0.1 + j * 0.08, 2), rk=k * 5 + 2 + j))
    els += last(D.band(p, "읽는 사람이 3초 안에 ‘내가 할 일’을 말할 수 있으면 됩니다", 4))
    return D.slide("summary", els, D.light_bg(n), "[말할 내용] 하나만 기억한다면 ‘부탁은 하나만’이다.\n[클릭] 1 쓰기 전, 2 쓸 때, 3 보낸 뒤, 4 결론 띠.\n[우리 판단] 아홉으로 묶은 것, 제목, ‘3초’라는 말(잰 숫자가 아니라 스스로 점검하는 눈금이다).\n" + SRC)


@D.add
def label(n, N):
    p = "lb"; els = D.chrome(n, N, "머리표") + [D.H1(p, "맨 앞 두 글자로 답할 글인지 알려 줍니다")] + mock(p, "견본(가상) — 목록에서 보이는 첫 줄")
    els += [hd(p, 306, "× 다 읽어야 안다", RED, rk=1)] + msg(p, 136, 362, 808, 78, "안녕하십니까, 지휘역량팀입니다. 다름이 아니라…", False, 29, rk=2) + msg(p, 136, 452, 808, 78, "[지휘역량팀] 드론 교육 관련 안내드립니다", False, 29, rk=3)
    els += [hd(p, 560, "○ 첫 줄만 봐도 안다", GRN, step=1, rk=4)]
    for k, (a, b, c) in enumerate([("회신", "1. 8.(금)까지 · 드론 교육 참석 여부", ORG), ("알림", "1. 20. 드론 교육 장소가 바뀜", NAVY), ("참고", "드론 교육 사진 올림 · 답 안 해도 됨", "#7C8AA3")]):
        y = 616 + k * 82; o = dict(step=1, delay=round(k * 0.08, 2), anim="fade")
        els += [T(p, 136, y, 128, 70, a, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, rk=5 + k * 2, **o), T(p, 276, y, 668, 70, b, fs=30, color=INK, weight=700, valign="middle", fill=PALE, radius=12, pad=16, lh=1.2, rk=6 + k * 2, **o)]
    els += panel(p, "하루에 여러 건이 올라오는 단톡방, 여러 사람에게 보내는 메일의 제목", "모든 글에 ‘중요’ · ‘긴급’을 붙일 때. 세 번이면 아무도 믿지 않습니다", "이 공지의 첫 줄을 다시 써 줘. 맨 앞에 회신 · 알림 · 참고 가운데 하나를 붙이고, 회신이면 날짜를 바로 뒤에 놓아 줘. 인사와 우리 팀 이름은 빼 줘")
    els += last(D.band(p, "‘참고’가 있어야 ‘회신’이 눈에 들어옵니다", 3))
    return D.slide("label", els, D.light_bg(n), "[말할 내용] 붉은 두 줄만 보여 주고, 답해야 하는 글이 어느 것인지 물어본다.\n[클릭] 처음 흐린 첫 줄, 1 머리표와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실] 닐슨 노먼 그룹(메일 제목) — 뜻이 있는 낱말을 맨 앞에 놓는다. 제목이 다 보여도 처음 몇 낱말만 읽는 일이 많다. 보낸 사람 이름을 제목에 되풀이하지 않는다. 영문 기준 40자 안을 권한다(우리말 글자 수로 바꿔 말하지 않는다).\n"
        "[우리 판단] 회신 · 알림 · 참고 세 가지로 나눈 것, ‘세 번이면’은 말버릇이지 잰 숫자가 아니다. 단톡방은 보낸 사람 이름이 이미 보이므로 팀 이름을 뺀다. 처음 연락하는 바깥 기관에는 이름을 남긴다.\n" + SRC)


@D.add
def shorter(n, N):
    p = "sh"; els = D.chrome(n, N, "줄이기") + [D.H1(p, "길게 정성 들인 글보다 짧은 글에 답이 더 옵니다")] + mock(p, "미국 교육위원 7,002명에게 보낸 설문 부탁 메일 (검색 요약)")
    els += [T(p, 136, 306, 396, 60, "긴 메일", fs=34, color=MUT, weight=900, align="center", valign="middle", lh=1.0, rk=1, anim="fade"), T(p, 548, 306, 396, 60, "짧은 메일", fs=34, color=ORG, weight=900, align="center", valign="middle", lh=1.0, rk=3, anim="fade")]
    for x, m, c in ((214, 8, GRY), (626, 3, ORG)):
        els.append(S(p, x, 376, 240, 250, WHITE, radius=10, stroke=c, sw=4, rd=0, anim="fade"))
        for j in range(m): els.append(S(p, x + 24, 398 + j * 27, 192 if j < m - 1 else 120, 12, c, shape="rect", radius=4, rd=0, anim="wipe", dur=0.4, delay=round(j * 0.04, 2)))
    els += [T(p, 136, 636, 396, 48, "영어 127낱말", fs=30, color=INK, weight=700, align="center", valign="middle", lh=1.0, rk=2, anim="fade"), T(p, 548, 636, 396, 48, "영어 49낱말", fs=30, color=INK, weight=700, align="center", valign="middle", lh=1.0, rk=4, anim="fade"),
            T(p, 136, 700, 396, 100, "2.7%", fs=72, color=MUT, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=5), T(p, 548, 700, 396, 100, "4.8%", fs=72, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=6),
            T(p, 136, 804, 808, 48, "설문에 답한 사람", fs=28, color=MUT, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=7)]
    els += panel(p, "모르는 사이거나 바쁜 사람에게 부탁할 때. 인사와 배경부터 줄입니다", "준비물 · 장소처럼 없으면 다시 물어볼 것까지 뺄 때. 짧은 것과 모자란 것은 다릅니다", "이 공지를 절반으로 줄여 줘. 날짜 · 장소 · 할 일 · 연락처는 남기고 인사 · 배경 · 되풀이한 말을 빼 줘. 뺀 내용은 따로 목록으로 보여 줘")
    els += last(D.band(p, "정성은 글의 길이가 아니라 읽는 사람의 시간을 아끼는 데 씁니다", 3))
    return D.slide("shorter", els, D.light_bg(n), "[말할 내용] 숫자를 띄우기 전에 어느 쪽에 답이 더 왔을지 손을 들게 한다.\n[클릭] 처음 두 메일, 1 답한 비율과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[검색 요약] Rogers와 Lasky-Fink(책 「Writing for Busy Readers」 2023과 기사) — 긴 메일의 가운데 다섯 문장을 뺀 짧은 메일에 답이 더 왔다(2.7% → 4.8%). 두 쪽 다 답한 사람은 적다. 책과 기사 원문은 열지 못했고, 학술지에 실린 논문인지도 확인하지 못했다.\n"
        "[사실 · 초록] Damberg 외(2020) — 의료보험 설문 안내 편지를 짧고 쉽고 뜻이 분명하게 바꾸자 답한 비율이 30.7%에서 33% 안팎으로 2.4%포인트 올랐다(48,245명). 짧게만 바꾼 것이 아니라 까닭도 넣었으므로 길이만의 효과로 말하지 않는다.\n"
        "[사실] 닐슨 노먼 그룹 — 짧아야 하지만 꼭 필요한 정보가 빠지면 헷갈리고 다시 찾게 된다.\n[우리 판단] 결론 띠와 줄이는 차례.\n" + SRC)


@D.add
def oneask(n, N):
    p = "oa"; els = D.chrome(n, N, "부탁은 하나") + [D.H1(p, "한 글에는 부탁을 하나만 담습니다")] + mock(p, "견본(가상) — 부탁 셋을 나누기")
    els += [hd(p, 306, "× 한 글에 부탁 셋", RED, rk=1)] + msg(p, 136, 362, 808, 170, "드론 교육 참석 여부를 알려 주시고, 자격증 사본도 보내 주시고, 지난 교육 설문도 부탁드립니다.", False, 32, rk=2)
    els += [hd(p, 562, "○ 하나씩, 필요한 때에", GRN, step=1, rk=3)]
    for k, (a, b) in enumerate([("1. 4.", "참석 여부 — 모두에게"), ("1. 11.", "자격증 사본 — 온다고 한 사람에게만"), ("끝난 날", "설문 — 교육장에서 바로")]):
        y = 620 + k * 80; o = dict(step=1, delay=round(k * 0.08, 2), anim="fade")
        els += [T(p, 136, y, 150, 68, a, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=GRN, radius=12, pad=0, lh=1.0, rk=4 + k * 2, **o), T(p, 298, y, 646, 68, b, fs=30, color=INK, weight=700, valign="middle", fill=MINT, radius=12, pad=16, lh=1.2, rk=5 + k * 2, **o)]
    els += panel(p, "부탁마다 할 사람이나 마감이 다를 때. 나중 것은 온다고 한 사람에게만 갑니다", "같은 사람에게 하루에 세 번 보내게 될 때. 그때는 한 글에 번호를 붙여 묶습니다", "이 공지에 든 부탁을 모두 찾아 번호를 붙여 줘. 지금 꼭 필요한 하나만 남긴 글로 고치고, 나머지는 누구에게 언제 보낼지 표로 정리해 줘")
    els += last(D.band(p, "부탁이 하나면 누가 답했는지도 한눈에 보입니다", 3))
    return D.slide("oneask", els, D.light_bg(n), "[말할 내용] 붉은 글을 읽어 준 뒤 부탁이 몇 개였는지 물어본다.\n[클릭] 처음 부탁 셋, 1 나눈 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[확인 필요] 부탁이 여럿이면 답이 주는지 직접 잰 연구는 찾지 못했다.\n[우리 판단] 이 장 전체와 결론 띠. 날짜는 가상(2027. 1. 4. 월, 1. 11. 월).\n[함께 볼 것] 끝난 날 받는 설문은 043.\n" + SRC)


@D.add
def name(n, N):
    p = "nm"; els = D.chrome(n, N, "이름 부르기") + [D.H1(p, "‘모두’보다 한 사람에게, 이름을 불러 묻습니다")] + mock(p, "견본(가상) — 교관방에 도움을 구할 때")
    els += [hd(p, 306, "× 모두에게", RED, rk=1)] + msg(p, 136, 362, 808, 96, "내일 배터리 충전 도와주실 분 계십니까?", False, 34, rk=2)
    els += [T(p, 136, 470, 808, 56, "읽은 사람 14명 · 답 없음", fs=30, color=RED, weight=800, align="right", valign="middle", lh=1.0, rk=3, anim="fade")]
    els += [hd(p, 566, "○ 한 사람에게, 까닭과 함께", GRN, step=1, rk=4)] + msg(p, 136, 622, 808, 144, "○○○ 교관님, 충전기를 다뤄 보셔서 여쭙니다. 내일 08:30에 30분만 도와주실 수 있습니까?", True, 32, step=1, rk=5)
    els += [T(p, 136, 780, 808, 60, "“네, 가겠습니다.”", fs=32, color=GRN, weight=800, align="right", valign="middle", lh=1.0, step=1, anim="fade", delay=0.3, rk=6)]
    els += panel(p, "꼭 한두 사람이 해 주어야 할 일. 단톡방 대신 그 사람에게 따로 묻습니다", "답이 늦은 사람의 이름을 모두가 보는 방에 올릴 때. 망신이 됩니다", "이 부탁을 한 사람에게 따로 보내는 글로 바꿔 줘. 왜 그 사람에게 묻는지 한 줄을 넣고, 못 해도 괜찮다고 적어 줘. 이름은 ○○○으로 남겨 줘")
    els += last(D.band(p, "알릴 것은 방에, 부탁할 것은 사람에게 보냅니다", 3))
    return D.slide("name", els, D.light_bg(n), "[말할 내용] 심폐소생술에서 ‘거기 빨간 옷 입으신 분, 119에 신고해 주세요’라고 짚는 것과 같다.\n[클릭] 처음 모두에게, 1 한 사람에게와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Fatkin과 Lansdown(2017) — 페이스북 쪽지로 설문을 부탁한 실험(보낸 사람 176명)에서 이름을 부른 쪽에 답이 더 왔다. 그러나 받는 사람이 많을수록 답이 준다는 것은 이 실험에서 나타나지 않았다.\n"
        "[검색 요약] Barron과 Yechiam(2002) — 메일을 여럿이 함께 받은 것으로 보이면 답이 줄었다. 다만 사람 수에 비례해 줄지는 않았다. 논문은 읽지 못했다.\n"
        "[우리 판단] 연구가 엇갈리므로 ‘여럿이면 서로 미룬다’는 화면에 단정해 적지 않았다. 이름을 부르는 쪽은 근거가 더 분명하다.\n" + SRC)


@D.add
def deadline(n, N):
    p = "dl"; els = D.chrome(n, N, "가까운 마감") + [D.H1(p, "마감을 넉넉히 주면 잊어버릴 시간도 넉넉해집니다")] + mock(p, "온라인 설문 부탁 — 마감만 다르게 한 실험의 순서")
    for k, (a, b, h, c) in enumerate([("마감 없음", "가장 많음", 300, GRY), ("일주일", "그다음", 250, ORG), ("한 달", "가장 적음", 130, RED)]):
        x = 156 + k * 268; y = 700 - h; o = dict(delay=round(k * 0.1, 2))
        els += [S(p, x + 34, y, 180, h, c, shape="rect", radius=6, rd=0, anim="rise", dur=0.5, **o), T(p, x, y - 58, 248, 50, b, fs=30, color=c if c != GRY else MUT, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 2 + 2, **o), T(p, x, 712, 248, 52, a, fs=34, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 2 + 1, **o)]
    els += [S(p, 150, 700, 780, 4, NAVY, shape="rect", radius=0, rd=0, anim="fade"), T(p, 136, 784, 808, 66, "막대는 순서만 나타냅니다 — 비율이 아닙니다", fs=27, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, anim="fade", rk=8)]
    els += panel(p, "금방 끝나는 답. 일주일 안쪽 날짜와 요일을 함께 적습니다", "서류를 떼거나 결재를 받아야 하는 일. 걸리는 날을 먼저 셉니다", "이 공지의 마감을 정해 줘. 답하는 데 걸리는 시간과 내가 명단을 넘겨야 하는 날을 물어보고, 그 사이에서 가장 가까운 평일을 요일과 함께 적어 줘")
    els += last(D.band(p, "‘가능한 한 빨리’ 대신 ‘1. 8.(금) 17:00까지’라고 적습니다", 3))
    return D.slide("deadline", els, D.light_bg(n), "[말할 내용] 한 달을 주면 배려 같지만, 읽는 사람에게는 ‘급하지 않다’는 말로 들린다.\n[클릭] 처음 세 막대, 1 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Knowles 외(2021) — 기부가 걸린 온라인 설문을 일주일 · 한 달 · 마감 없음으로 부탁했다. 답은 한 달이 가장 적고 마감 없음이 가장 많았다. 초록에 비율이 없어 막대는 순서만 그렸다.\n"
        "[사실 · 초록] Lieberman 외(2021) — 대장암 검진 안내 7,711명에서는 마감을 적은 안내가 모두 안 적은 것보다 많이 받았고, 짧은 마감이 특히 좋았다.\n"
        "[읽는 법] 두 실험은 ‘마감이 없는 것’에서 엇갈린다. 함께 말할 수 있는 것은 먼 마감이 좋지 않다는 쪽까지다.\n[우리 판단] 교육은 명단을 넘길 날이 있으므로 마감을 적는다. 결론 띠의 시각은 가상.\n" + SRC)


@D.add
def number(n, N):
    p = "nb"; els = D.chrome(n, N, "번호로 답하기") + [D.H1(p, "답을 지어내게 하지 말고 고르게 합니다")] + mock(p, "견본(가상) — 같은 물음, 두 가지 답")
    els += [hd(p, 306, "× 글로 답하기", RED, rk=1)] + msg(p, 136, 362, 808, 70, "참석 여부 회신 바랍니다.", False, 32, rk=2)
    for k, t in enumerate(["네~", "저는 봐서요", "오후만 되는데"]): els.append(T(p, 136 + k * 272, 446, 264, 68, "“" + t + "”", fs=29, color=RED, weight=700, align="center", valign="middle", fill=WHITE, stroke=GRY2, sw=2, radius=14, pad=0, lh=1.0, anim="fade", rk=3 + k))
    els += [hd(p, 548, "○ 번호로 답하기", GRN, step=1, rk=7)] + msg(p, 136, 604, 808, 150, "번호만 답해 주세요.<br>1 갑니다 &nbsp; 2 못 갑니다 &nbsp; 3 오후만 됩니다", True, 33, step=1, rk=8)
    for k, (t, c) in enumerate([("1번 12명", GRN), ("2번 5명", "#5B6B86"), ("3번 3명", ORG)]): els.append(T(p, 136 + k * 272, 772, 264, 76, t, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=14, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=round(0.3 + k * 0.1, 2), rk=9 + k))
    els += panel(p, "나올 답이 두세 가지로 정해질 때. 단톡방의 투표 기능을 써도 됩니다", "병가 · 가정 사정처럼 남이 보면 안 되는 까닭을 물을 때. 따로 받습니다", "이 물음에 나올 수 있는 답을 두세 가지로 묶어 번호를 붙여 줘. ‘아직 모름’이 필요한지 살피고, 까닭은 묻지 말고 따로 연락할 곳을 적어 줘")
    els += last(D.band(p, "받는 사람은 한 글자, 세는 사람은 1분이면 끝납니다", 3))
    return D.slide("number", els, D.light_bg(n), "[말할 내용] ‘네~’가 참석한다는 말인지 읽었다는 말인지 물어본다.\n[클릭] 처음 글로 답하기, 1 번호로 답하기와 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[확인 필요] 번호로 받을 때 답이 더 오는지 잰 연구는 찾지 못했다. 단톡방 투표 기능의 이름과 자리는 앱 판마다 달라 싣지 않았다.\n[우리 판단] 이 장 전체. ‘1분’은 잰 값이 아니라 스무 명쯤을 셀 때의 어림이다. 견본은 20명(12 + 5 + 3).\n[함께 볼 것] 고르는 답의 보기를 쓰는 법은 043.\n" + SRC)


@D.add
def plan(n, N):
    p = "pl"; els = D.chrome(n, N, "시각 적게 하기") + [D.H1(p, "‘언제 하실지’ 적게 하면 실제로 하는 사람이 늡니다")] + mock(p, "회사 안 무료 독감 예방접종을 받은 직원의 비율")
    u = 9.6
    for k, (a, v, t, c) in enumerate([("장소와 시간만 안내", 33.1, "33.1%", GRY), ("날짜를 적게 함", 34.6, "34.6%", BLU2), ("날짜와 시각을 적게 함", 37.3, "37.3%", ORG)]):
        els += bar(p, 316 + k * 118, a, t, round(v * u), c, h=100, delay=round(k * 0.1, 2), rk=k * 2 + 1)
    els += [T(p, 136, 684, 808, 58, "날짜만 적게 한 것은 우연과 가를 수 없는 차이", fs=27, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=8)] + msg(p, 136, 752, 808, 100, "우리 말로: “몇 시에 도착하실지 적어 주세요. (○시 ○분)”", True, 31, step=1, rk=9)
    els += panel(p, "하겠다고 해 놓고 잊기 쉬운 일. 사전 학습, 서류 내기, 현장 집결", "시각이 이미 정해져 고를 것이 없을 때. 빈칸만 하나 더 늘어납니다", "이 안내 끝에 스스로 계획을 적는 칸을 한 줄 넣어 줘. 날짜와 시각을 함께 적게 하고, 내지 않아도 되는 메모라고 밝혀 줘")
    els += last(D.band(p, "‘꼭 하세요’보다 ‘몇 시에 하시겠습니까’가 낫습니다", 3))
    return D.slide("plan", els, D.light_bg(n), "[말할 내용] 이 자리에서 다음 주에 할 일 하나를 골라 날짜와 시각을 적어 보게 한다.\n[클릭] 처음 세 막대, 1 우리 말로 옮긴 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Milkman 외(2011) — 안내문에 날짜와 시각을 적는 칸을 넣은 쪽이 33.1%보다 4.2%포인트 높았다. 날짜만 적게 한 쪽은 1.5%포인트 높았지만 통계로 뜻이 있는 차이가 아니었다. 34.6 · 37.3은 더해서 얻은 값이다. 막대는 0에서 시작한다.\n"
        "[우리 판단] 우리 말로 옮긴 문장과 결론 띠. 교육 참석에서 잰 결과가 아니다.\n" + SRC)


@D.add
def reason(n, N):
    p = "rs"; els = D.chrome(n, N, "까닭을 숫자로") + [D.H1(p, "안 오면 생기는 일을 숫자로 적으면 덜 빠집니다")] + mock(p, "영국 병원 예약 문자 — 오지 않은 사람의 비율")
    u = 40
    for k, (a, v, c) in enumerate([("쓰던 문자", 11.1, GRY), ("뭉뚱그린 비용", 9.9, BLU2), ("금액을 적은 비용", 8.2, ORG)]):
        els += bar(p, 316 + k * 112, a, "%.1f%%" % v, round(v * u), c, h=96, delay=round(k * 0.1, 2), rk=k * 2 + 1)
    els += [T(p, 136, 660, 808, 50, "맨 위는 첫째 실험, 아래 둘은 둘째 실험", fs=26, color=MUT, weight=700, align="center", valign="middle", lh=1.0, anim="fade", rk=8)] + msg(p, 136, 722, 808, 130, "우리 말로: “못 오시면 1. 15.(금)까지 알려 주세요. 기다리는 분 6명 가운데 한 분이 대신 옵니다.”", True, 29, step=1, rk=9)
    els += panel(p, "빈자리가 남에게 손해가 되는 일. 자리 · 장비 · 강사가 정해진 교육", "숫자가 확인되지 않았거나, 겁을 주는 말로 읽힐 때", "이 안내에 ‘못 오면 생기는 일’을 한 줄 넣어 줘. 내가 준 숫자만 쓰고 없으면 빈칸으로 남겨 줘. 탓하지 말고 못 올 때 할 일을 함께 적어 줘")
    els += last(D.band(p, "‘적극 협조’ 네 글자보다 ‘기다리는 분 6명’이 힘이 셉니다", 3))
    return D.slide("reason", els, D.light_bg(n), "[말할 내용] 부탁의 까닭을 우리 쪽 사정이 아니라 다른 사람이 겪을 일로 적는다.\n[클릭] 처음 세 막대, 1 우리 말로 옮긴 것과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — 원문] Hallsworth 외(2015) — 런던 병원 예약 문자를 닷새 전에 보냈다. 첫째 실험(10,111명) 쓰던 문자 11.1%, 금액을 적은 문자 8.4%. 둘째 실험(9,848명) 금액을 적은 문자 8.2%, 뭉뚱그려 적은 문자 9.9%. 기다리는 다른 환자를 떠올리게 한 문자는 10.7%로 금액 문자만 못했다.\n"
        "[읽는 법] 두 실험을 한 그림에 놓았으므로 맨 위와 아래 둘을 바로 빼지 않는다. 같은 실험 안의 차이는 11.1 → 8.4, 9.9 → 8.2다. 한 병원 묶음에서 잰 것이다.\n"
        "[우리 판단] 우리 말 문장은 ‘기다리는 사람’을 숫자로 적은 것이라 원문의 금액 문자와 같지 않다. 효과가 같다고 말하지 않는다. 6명은 가상.\n" + SRC)


@D.add
def remind(n, N):
    p = "rm"; els = D.chrome(n, N, "다시 알리기") + [D.H1(p, "다시 알릴 때는 아직 답하지 않은 사람에게만 보냅니다")] + mock(p, "견본(가상) — 20명 가운데 13명이 답했을 때")
    for k in range(20):
        r, c = divmod(k, 10); d = k < 13
        els.append(S(p, 140 + c * 81, 312 + r * 84, 66, 66, GRN if d else WHITE, shape="ellipse", stroke=GRN if d else ORG, sw=4, rd=0, anim="fade", delay=round(k * 0.02, 2)))
    els += [T(p, 136, 486, 400, 50, "답함 13명 — 보내지 않음", fs=28, color=GRN, weight=800, valign="middle", lh=1.0, anim="fade", rk=1), T(p, 544, 486, 400, 50, "아직 7명 — 여기만", fs=28, color=ORG, weight=800, align="right", valign="middle", lh=1.0, anim="fade", rk=2)]
    els += msg(p, 136, 556, 808, 142, "[회신 오늘 17:00까지] 아직 답을 못 받아 다시 여쭙니다.<br>1 갑니다 &nbsp; 2 못 갑니다", True, 31, step=1, rk=3)
    els += [T(p, 136, 716, 808, 60, "받은 분은 앞 글을 찾아 올라가지 않아도 됩니다", fs=28, color=INK, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade", rk=4), T(p, 136, 784, 808, 66, "한 번 더 없으면 그때는 전화 한 통", fs=30, color=NAVY, weight=900, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=1, anim="fade", rk=5)]
    els += panel(p, "마감 하루 전이나 당일 아침. 처음 글의 물음을 그대로 다시 적습니다", "이미 답한 사람에게도 함께 갈 때. 다음 글부터 안 읽게 됩니다", "답하지 않은 사람에게 보낼 다시 알림을 써 줘. 처음 물음과 고를 번호를 그대로 넣고 두 줄로 줄여 줘. 늦었다고 탓하는 말은 빼 줘")
    els += last(D.band(p, "‘위 글 참고’라고 쓰지 말고 물음을 다시 적어 줍니다", 3))
    return D.slide("remind", els, D.light_bg(n), "[말할 내용] 모두에게 다시 올리면 답한 사람은 ‘내 답이 안 갔나’ 하고 헷갈린다.\n[클릭] 처음 스무 명, 1 다시 알림과 언제 쓰나, 2 시킬 말, 3 결론 띠.\n"
        "[사실 · 초록] Damgaard와 Gravert(2017) — 자선단체 실험에서 다시 알림은 기부를 늘렸지만, 메일을 끊는 사람도 함께 늘렸다.\n"
        "[우리 판단] 안 한 사람에게만 보내기, 물음 다시 적기, 다음은 전화. 직장 단톡방은 나갈 수 없으니 대신 안 읽게 된다는 것은 미루어 짐작한 말이다. 답 안 한 사람 명단은 나만 보고 방에 올리지 않는다.\n" + SRC)


@D.add
def channel(n, N):
    p = "ch"; els = D.chrome(n, N, "보낼 곳 고르기") + [D.H1(p, "급한 정도와 남겨야 하는지로 보낼 곳을 고릅니다")]
    C = [("전화", "오늘 안에 꼭", "강사가 못 온다 · 장소가 바뀌었다", RED), ("문자", "하루 이틀 안에", "전날 집결 시각 · 준비물", ORG), ("단톡방", "이번 주 안에", "참석 번호 답 · 사진 나눔", NAVY), ("메일 · 공문", "기록이 남아야", "교육생 추천 · 협조 요청 · 붙임 서류", "#5B6B86")]
    for k, (a, b, c, f) in enumerate(C):
        y = 244 + k * 156; o = dict(step=1, delay=round(k * 0.1, 2))
        els += [T(p, 110, y, 330, 138, a, fs=46, color=WHITE, weight=900, align="center", valign="middle", fill=f, radius=14, pad=0, lh=1.0, anim="fade", rk=k * 3 + 1, **o), T(p, 460, y, 420, 138, b, fs=38, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=14, pad=0, lh=1.0, anim="fade", rk=k * 3 + 2, **o),
                T(p, 900, y, 910, 138, c, fs=36, color=INK, weight=700, valign="middle", fill=WHITE, stroke=GRY2, sw=2, radius=14, pad=28, lh=1.2, anim="fade", rk=k * 3 + 3, **o)]
    els += last(D.band(p, "급하지 않은 글이 문자로 가면, 정말 급한 문자도 늦게 읽힙니다", 2))
    return D.slide("channel", els, D.light_bg(n), "[말할 내용] 지난주에 보낸 글 하나를 떠올려 어느 줄에 들어가는지 짚어 보게 한다.\n[클릭] 1 네 줄, 2 결론 띠.\n[언제 쓰나] 글을 쓰기 전에 먼저 본다.\n[피할 때] 규정이 공문으로 하라고 정한 일. 단톡방 답은 공문을 대신하지 못한다.\n"
        "[Claude 에게 시킬 말] ‘이 안내를 전화 · 문자 · 단톡방 · 공문 가운데 어디로 보내면 좋을지 하나를 고르고 까닭을 한 줄로 적어 줘. 고른 곳에 맞는 길이로 다시 써 줘.’\n"
        "[사실] 닐슨 노먼 그룹(알림 안내) — 문자는 급하고 때를 다투는 일에만 쓰고, 자세한 것은 메일로 보탠다. 뜻밖이거나 상관없는 문자는 짜증과 혼란을 준다. 여러 나라 참가자의 일기 조사 바탕이며 물건을 산 뒤 받는 알림을 다룬다.\n[우리 판단] 네 줄의 나눔과 예. 개인 휴대전화로 보내도 되는지는 받은 동의를 따른다(042).\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "드론 교육 안내를 세 번에 나누어 보냅니다")]
    M = [("① 첫 알림", "1. 4.(월) · 모두에게", "[회신 1. 8.(금) 17:00까지]<br>1. 20.(수) 드론 실무교육에 오십니까? 번호만 답해 주세요.<br><b>1 갑니다 &nbsp; 2 못 갑니다</b><br>09:00~17:00 · 드론교육장<br>문의 ○○○ (내선 ○○○)", NAVY),
         ("② 다시 알림", "1. 8.(금) 아침 · 답 없는 분만", "[회신 오늘 17:00까지]<br>1. 20.(수) 드론 실무교육,<br>아직 답을 못 받아 여쭙니다.<br><b>1 갑니다 &nbsp; 2 못 갑니다</b><br>명단을 오늘 넘깁니다.", ORG),
         ("③ 전날 문자", "1. 19.(화) · 오는 분만", "[알림] 내일 08:50까지<br>드론교육장으로 오세요.<br>활동복 · 신분증을 챙겨 주세요.<br><b>못 오시면 오늘 18:00까지</b><br>○○○(내선 ○○○)에 전화 주세요.", GRN)]
    for k, (a, b, c, f) in enumerate(M):
        x = 110 + k * 573; o = dict(step=k + 1)
        els += [D.card(p, x, 244, 553, 620, anim="rise", dur=0.45, **o), T(p, x, 244, 553, 84, a, fs=38, color=WHITE, weight=900, align="center", valign="middle", fill=f, radius=16, pad=0, lh=1.0, anim="fade", rk=k * 4 + 1, **o), T(p, x + 24, 340, 505, 52, b, fs=28, color=f, weight=800, align="center", valign="middle", lh=1.0, anim="fade", rk=k * 4 + 2, **o),
                T(p, x + 24, 406, 505, 434, c, fs=31, color=INK, weight=600, valign="middle", fill=PALE, radius=14, pad=22, lh=1.6, anim="fade", delay=0.1, rk=k * 4 + 3, **o)]
    els += last(D.band(p, "날짜 · 이름 · 장소는 가상입니다. 틀만 가져다 씁니다", 4))
    return D.slide("ours", els, D.light_bg(n), "[말할 내용] 세 글 모두 부탁은 하나뿐이다. 받는 사람은 점점 줄어든다.\n[클릭] 1 첫 알림, 2 다시 알림, 3 전날 문자, 4 결론 띠.\n"
        "[Claude 에게 시킬 말] ‘이 교육의 안내를 첫 알림 · 다시 알림 · 전날 문자 세 개로 써 줘. 글마다 부탁은 하나만, 첫 줄에 회신이나 알림과 날짜를 넣고, 내가 주지 않은 값은 ○○○으로 남겨 줘.’\n"
        "[끝난 뒤] 방에 ‘스무 분 가운데 열두 분이 오십니다. 답해 주셔서 고맙습니다’처럼 모은 결과를 한 줄 남긴다. 이름은 적지 않는다.\n[우리 판단] 세 번으로 나눈 것과 문장 모두. 요일은 2027년 달력과 맞췄다.\n[함께 볼 것] 일정이 바뀌었을 때는 044의 12쪽.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "답을 늦추는 여섯 가지 버릇입니다")]
    xs = [("붙임을 열어야 아는 글", "휴대폰에서 안 연다", "날짜와 할 일은 본문에"), ("‘가능한 한 빨리’", "저마다 다르게 읽는다", "날짜 · 요일 · 시각으로"), ("모든 글에 ‘긴급’", "긴급이 사라진다", "회신 · 알림 · 참고로"), ("‘위 글 참고 바람’", "올라가다 그만둔다", "물음을 다시 적기"), ("답 없는 사람 이름 공개", "망신을 준다", "그 사람에게 따로"), ("밤늦게 올리기", "아침이면 묻힌다", "근무 시간에 올리기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=30, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "오늘 할 일 — 다음에 올릴 공지의 첫 줄에 ‘회신’과 날짜를 넣어 봅니다", 3))
    return D.slide("donts", els, D.light_bg(n), "[말할 내용] 지난달 단톡방 글 하나를 열어 여섯 가지에 비춰 본다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[Claude 에게 시킬 말 — 점검] ‘이 공지를 봐 줘. 답해야 하는 글인지, 부탁이 몇 개인지, 마감에 날짜 · 요일 · 시각이 있는지, 붙임을 열어야만 아는 것이 있는지 찾아 고칠 곳만 목록으로 적어 줘.’\n"
        "[우리 판단] 여섯 가지와 까닭 모두. 밤늦은 글이 덜 읽히는지는 재지 않았다. 당장 위험을 알리는 글은 시각을 가리지 않는다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 우리가 정한 것을 나눕니다")]
    rows = [("원문 읽음", "병원 예약 문자 실험(2015, PLOS ONE) — 금액을 적은 문자가 덜 빠졌다<br>닐슨 노먼 그룹 알림 안내 · 메일 제목 안내 — 앞에 뜻 있는 말, 문자는 급한 일에만", NAVY), ("연구 초록만", "시각 적게 하기(2011) · 검진 마감(2021) · 설문 마감(2021)<br>다시 알림의 대가(2017) · 이름 부르기(2017) · 짧은 안내 편지(2020)", "#4F6184"),
            ("검색 요약", "교육위원 짧은 메일 실험(2023년 책과 기사) — 논문으로 실렸는지 확인하지 못함<br>여럿이 받은 메일(2002) — 2017년 실험과 결과가 엇갈림", "#7C8AA3"), ("우리가 정한 것", "회신 · 알림 · 참고 머리표, 부탁 하나, 번호로 답하기, 보낼 곳 네 줄, 세 번 안내<br>견본의 날짜 · 인원 · 이름은 모두 가상 — 우리 단톡방에서 재 본 적 없음", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158; els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)), T(p, 390, y + 14, 1400, 114, d, fs=28, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 29. — 우리나라 직장 단톡방에서 잰 연구는 찾지 못했습니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처 주소] doi.org/10.1371/journal.pone.0137306 · nngroup.com/articles/transactional-notifications · nngroup.com/articles/email-subject-lines.\n"
        "[초록] doi.org/10.1073/pnas.1103170108 · doi.org/10.1038/s41598-021-93334-1 · mpra.ub.uni-muenchen.de/109501 · doi.org/10.1016/j.jpubeco.2017.11.005 · doi.org/10.1108/itp-02-2015-0042 · doi.org/10.1111/1475-6773.13484.\n"
        "[검색 요약] Rogers · Lasky-Fink 「Writing for Busy Readers」(2023) · doi.org/10.1016/s0747-5632(02)00007-9.\n[다음에 볼 것] 실제로 올린 공지 하나를 받으면 이름을 가리고 고치기 전 · 후 견주기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
