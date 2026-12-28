#!/usr/bin/env python3
# 레퍼런스 041 · 요즘 화면의 경향 — 2026-12-28 (UI · UX 레퍼런스 교안 14회차 · 갈래 U12, 사용자 지정)
# 원문 읽음(2026-12-28): 닐슨 노먼 그룹 「State of UX 2026」 「Less Chat, More Answer」 「What Is Your Site's AI Chatbot for?」 「10 Guidelines… AI Chatbots」 「Explainable AI in Chat Interfaces」
#   「Sparkles Icon」 「Generative UI」 「Generative AI diary」 「Use-Case Prompt Suggestions」, Apple 「Generative AI」(2026-06-08 고침), 논문 2510.05307(중간 확인 · 48명).
# 초록만: 2304.09848(출처 정확도) · 2603.04367(스크롤 이야기 · 454명) · 2607.03023(25명). 검색 요약: 정부24 AI국민비서 기사(2026-12-22).
# 겹침 대조: 유리 · 벤토 같은 겉모습은 005 · 016, 요청문 쓰는 법은 009 · 012 · 037, 알림 · 확인 창은 024 · 033, 처음 안내는 036, 찾기는 040.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("041", "레퍼런스 041 · 요즘 화면의 경향 — AI 가 들어온 화면, 쓸 것과 안 쓸 것",
         "말로 시키기 · 시킬 말 단추 · 짧은 답 · 출처 자리 · 중간 확인 · 되돌리기 · 넘기며 보는 이야기 · 반짝이 표시 · 저절로 바뀌는 화면", "레퍼런스 041 · 요즘 화면의 경향",
         name="화면 만들기 — 요즘 경향: AI 넣은 화면 (041)")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"; DK = "#13264A"; AMB = "#FFB37A"; SLT = "#66748C"
SRC = "[출처] 원문 읽음(2026-12-28): 닐슨 노먼 그룹 9건 · Apple 「Generative AI」(2026. 6. 8. 고침) · 논문 2510.05307. 초록만: 2304.09848 · 2603.04367 · 2607.03023. 검색 요약: 정부24 AI국민비서 기사(2026. 12. 22.)."
SCOPE = "[확인 범위] 연구는 모두 외국 것이고 사람 수가 적은 것이 많다. 판정(쓴다 · 골라 쓴다 · 안 쓴다)은 우리 자료를 기준으로 한 우리 판단이다. 견본 화면은 새로 그렸고 내용은 가상이다."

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


V = {"쓴다": GRN, "골라 쓴다": ORG, "안 쓴다": RED}
_V = [0]


def verdict(p, v):
    """오른쪽 위 판정 — 「쓴다 · 골라 쓴다 · 안 쓴다」"""
    _V[0] += 1
    return [T(p, 1560, 118, 250, 64, "우리는 " + v + "\u200b" * _V[0], fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=V[v], radius=32, pad=0, lh=1.0, anim="pop", dur=0.4, delay=0.3)]


def bub(p, x, y, w, h, t, me=False, fs=27, **kw):
    """말풍선 — 내가 친 말은 남색, 답은 흰 칸"""
    o = dict(anim="fade", rd=0); o.update(kw)
    if me: return [T(p, x, y, w, h, t, fs=fs, color=WHITE, weight=700, valign="middle", fill=NAVY, radius=18, pad=20, lh=1.35, **o)]
    return [S(p, x, y, w, h, WHITE, radius=14, stroke=GRY2, sw=2, **o), T(p, x + 20, y + 8, w - 36, h - 16, t, fs=fs, color=INK, weight=600, valign="middle", lh=1.4, **o)]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 화면 만들기 · 041 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 900, 400, "요즘 경향<br>AI 넣은 화면", fs=108, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 560, 900, 150, "꾸밈보다, 믿고 맡길 수 있게 만드는 법<br>새로 보이는 아홉 가지를 뜯어보고 쓸 것을 고릅니다", fs=30, color="#C9D3E3", weight=500, lh=1.6, anim="fade", delay=0.5)]
    for k, (v, t, c) in enumerate([("쓴다", "시킬 말 단추 · 짧은 답 · 출처<br>중간 확인 · 되돌리기", "#7FCBA6"), ("골라 쓴다", "말로 시키기<br>넘기며 보는 이야기", AMB), ("안 쓴다", "반짝이 표시<br>저절로 바뀌는 화면", "#F09A90")]):
        y = 230 + k * 200; dl = round(0.4 + k * 0.16, 2)
        els += [S(p, 1080, y, 730, 180, DK, radius=18, stroke="#2D4672", sw=2, anim="rise", dur=0.5, delay=dl), S(p, 1080, y + 30, 8, 120, c, shape="rect", radius=4, rd=0, anim="fade", delay=dl), T(p, 1116, y, 230, 180, v, rd=0, fs=42, color=c, weight=900, valign="middle", lh=1.0, anim="fade", delay=dl + 0.1), T(p, 1350, y, 440, 180, t, rd=0, fs=31, color=WHITE, weight=700, valign="middle", lh=1.5, anim="fade", delay=dl + 0.1)]
    els += [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 14회차. 갈래 U12 「요즘 경향 뜯어보기」 — 처음 다룬다(2026-12-28 사용자 지정).\n[말할 내용] 요즘 새 화면은 거의 다 AI 를 넣었다. 멋있어 보이는 것과 실제로 도움이 되는 것을 갈라 본다.\n[앞 회차와 다른 점] 겉모습 스타일은 005 · 016 에 있다. 여기는 쓰는 방식만 다룬다.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 아홉 가지와 판정") + [D.H1(p, "다섯은 쓰고, 둘은 골라 쓰고, 둘은 안 씁니다")]
    C = [("시킬 말 단추", "할 수 있는 일을 단추로", "쓴다"), ("짧은 답", "답 먼저, 더 보기는 뒤에", "쓴다"), ("출처 자리", "문장 바로 옆에", "쓴다"), ("중간 확인", "끝이 아니라 도중에", "쓴다"), ("되돌리기", "AI 글 옆에 늘", "쓴다"), ("말로 시키기", "흔한 일에만", "골라 쓴다"), ("넘기며 보는 이야기", "차례가 중요할 때", "골라 쓴다"), ("반짝이 표시", "뜻이 안 통한다", "안 쓴다"), ("저절로 바뀌는 화면", "모두 같은 것을 봐야 한다", "안 쓴다")]
    for k, (t, d, v) in enumerate(C):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 210; st = 1 if v == "쓴다" else 2; dl = round(k % 5 * 0.07, 2)
        els += [D.card(p, x, y, 553, 192, step=st, anim="rise", dur=0.45, delay=dl), S(p, x, y + 24, 8, 144, V[v], shape="rect", radius=4, rd=0, step=st, anim="fade", delay=dl),
                T(p, x + 34, y + 26, 500, 60, t, fs=38, color=NAVY, weight=900, valign="middle", lh=1.0, step=st, anim="fade", delay=dl, rk=k * 3 + 1), T(p, x + 34, y + 104, 330, 64, d, fs=28, color=INK, weight=600, valign="middle", lh=1.2, step=st, anim="fade", delay=dl, rk=k * 3 + 2),
                T(p, x + 384, y + 112, 148, 50, v + "\u200b" * k, fs=25, color=WHITE, weight=900, align="center", valign="middle", fill=V[v], radius=25, pad=0, lh=1.0, step=st, anim="fade", delay=dl, rk=k * 3 + 3)]
    els += last(D.band(p, "가르는 기준은 하나 — 사람이 확인하고 고칠 수 있는가", 3))
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 새것이라고 다 쓰지 않는다. 공문 · 보고 · 안전 교육은 틀리면 사람이 책임진다. 그래서 확인하고 고칠 수 있는 것부터 쓴다.\n[클릭] 1 쓸 것 다섯, 2 골라 쓸 것 둘과 안 쓸 것 둘, 3 결론 띠.\n[우리 판단] 판정은 모두 우리 자료(교안 · 보고 · 공지)를 기준으로 했다. 민원 서비스나 쇼핑몰이라면 다를 수 있다.\n" + SRC)


@D.add
def why(n, N):
    p = "wh"; els = D.chrome(n, N, "왜 이렇게 바뀌나") + [D.H1(p, "문제는 솜씨가 아니라, 믿어도 되는지입니다")]
    G = [("22%", "확인해 본 대화", "AI 와 나눈 대화 425번 가운데<br>답이 맞는지 따로 확인한 비율", "18명 · 2주 일지", ORG), ("52%", "근거가 받쳐 준 문장", "AI 검색 네 곳이 쓴 문장 가운데<br>출처가 온전히 뒷받침한 비율", "2023년 조사", NAVY), ("81%", "중간 확인을 고른 사람", "끝에 한 번보다 도중에<br>확인하는 쪽이 낫다고 한 비율", "48명 시험", GRN)]
    for k, (v, t, d, m, c) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 244, 553, 626, step=1, anim="rise", dur=0.5, delay=dl), T(p, x + 30, 280, 493, 190, v, fs=150, color=c, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 5 + 1), T(p, x + 24, 486, 505, 60, t, fs=37, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 5 + 2),
                T(p, x + 24, 570, 505, 130, d, fs=31, color=INK, weight=600, align="center", lh=1.5, step=2, anim="fade", delay=dl, rk=k * 5 + 3), T(p, x + 90, 752, 373, 64, m, fs=27, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=2, anim="fade", delay=dl, rk=k * 5 + 4)]
    els += last(D.band(p, "그럴듯한데 확인은 안 합니다 — 화면이 확인하게 도와야 합니다", 3))
    return D.slide("why", els, D.light_bg(n),
        "[말할 내용] 답이 매끄러우면 사람은 확인하지 않는다. 그런데 출처가 붙어 있어도 절반쯤은 받쳐 주지 못했다.\n[클릭] 1 숫자 셋, 2 무엇을 잰 것인지, 3 결론 띠.\n"
        "[제3자 연구 — 닐슨 노먼 그룹 일지 연구 원문] 18명이 2주 동안 대화 425번을 적었고, 그 가운데 22.43% 만 따로 확인했다. 참가자들은 대부분 답이 맞다고 여겼다.\n[제3자 연구 — 논문 2304.09848, 초록만] AI 검색 네 곳에서 문장의 51.5% 만 출처가 온전히 받쳐 주었고, 붙은 출처의 74.5% 만 그 문장과 맞았다. 2023년 결과라 지금 제품과 다를 수 있다.\n[제3자 연구 — 논문 2510.05307 원문] 48명 가운데 39명(81%)이 중간 확인을 골랐다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「State of UX 2026」 원문] 2026년은 AI 에 지치는 해가 될 것이고, 믿음이 큰 설계 문제가 된다고 내다봤다. 전망이지 잰 결과가 아니다.\n[주의] 세 숫자는 서로 다른 연구다. 더하거나 견주지 않는다.\n" + SRC)


@D.add
def ask(n, N):
    p = "ak"; els = D.chrome(n, N, "말로 시키기") + verdict(p, "골라 쓴다") + [D.H1(p, "흔한 일은 말 한마디로, 까다로운 일은 화면으로")]
    els += mock(p, "견본 — 말로 신청하기 (가상)")
    els += bub(p, 560, 306, 384, 74, "수료증 한 장 떼 줘", me=True, fs=30) + [S(p, 136, 402, 640, 290, WHITE, radius=16, stroke=NAVY, sw=3, rd=0, step=1, anim="rise", dur=0.45), T(p, 164, 416, 590, 52, "이대로 발급할까요?", rd=0, fs=31, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade")]
    for k, (a, b) in enumerate([("과정", "드론 실무 3기"), ("받는 곳", "내 메일")]): els += [T(p, 164, 480 + k * 54, 120, 48, a, rd=0, fs=26, color=MUT, weight=700, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 290, 480 + k * 54, 460, 48, b, rd=0, fs=28, color=INK, weight=800, valign="middle", lh=1.0, step=1, anim="fade")]
    els += [btn(p, 164, 606, 250, "발급하기", step=1, h=64, fs=28), btn(p, 430, 606, 200, "고치기", f=PALE, c=NAVY, step=1, h=64, fs=28)] + hand(p, 392, 660, step=1, delay=0.4, rd=0)
    els += [S(p, 136, 716, 808, 130, SOFT, radius=14, rd=0, step=1, anim="fade"), T(p, 160, 724, 520, 114, "여러 장 · 다른 이름으로 받으려면<br>신청 화면에서 고릅니다", rd=0, fs=27, color=INK, weight=700, valign="middle", lh=1.45, step=1, anim="fade"), btn(p, 700, 750, 220, "신청 화면", f=ORG, step=1, h=62, fs=27)]
    els += panel(p, "자주 하고, 고를 것이 적고, 결과가 하나로 정해지는 일. 증명서 발급 · 일정 조회.",
                 "조건이 많은 일 · 틀리면 큰 일. 말로만 되게 하고 원래 화면을 없애기.",
                 "자주 쓰는 일 세 가지만 말로 되게 해 줘. 실행 전에 내용을 카드로 보여 주고, 원래 신청 화면으로 가는 단추도 둬.")
    els += D.band(p, "말로 시작해도, 끝은 눈으로 보고 누릅니다", 3)
    return D.slide("ask", els, D.light_bg(n),
        "[말할 내용] 정부24 가 지금 막 시작한 방식이다. 말로 하니 메뉴를 찾지 않아도 된다. 대신 할 수 있는 일을 좁게 잡았다.\n[클릭] 1 확인 카드 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[실제 사례 — 정부24 AI국민비서, 검색 요약(2026. 12. 22. 여러 언론)] 12월 23일부터 ‘등본 떼줘’처럼 말하면 민원서류 10종 발급과 정보 조회 5종을 시범으로 한다. 세부 조건을 바꾸거나 대상이 아닌 서류는 원래 신청 화면을 쓴다. 전문가 10명의 자문과 국민 169명이 참여한 시험 두 번을 거쳤다고 한다. 시범 운영이라 효과를 잰 결과는 아직 찾지 못했다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 글을 치는 일은 힘이 든다. 그래서 대화창이 늘 답은 아니고, 사람들이 먼저 찾는 것도 아니다.\n[견본 주의] 견본은 정부24 화면을 옮긴 것이 아니라 새로 그린 것이다. 수료증 발급은 가상이다.\n[확인 필요] 행정안전부 보도자료 원문은 열어 보지 못했다.\n" + SRC)


@D.add
def chips(n, N):
    p = "ch"; els = D.chrome(n, N, "시킬 말 단추") + verdict(p, "쓴다") + [D.H1(p, "빈칸만 주지 말고, 시킬 수 있는 일을 보여 줍니다")]
    els += mock(p, "견본 — 교육 안내 도우미의 첫 화면 (가상)")
    els += [cap(p, 136, 306, 390, "무엇을 할 수 있나?", False), S(p, 136, 356, 390, 400, WHITE, radius=16, stroke=GRY, sw=2, rd=0, anim="fade"), T(p, 160, 380, 342, 120, "안녕하세요!<br>무엇이든 물어보세요", rd=0, fs=29, color=INK, weight=700, lh=1.5, anim="fade"), S(p, 156, 676, 350, 60, WHITE, radius=10, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 174, 676, 320, 60, "여기에 입력", rd=0, fs=26, color=GRY, weight=600, valign="middle", lh=1.0, anim="fade")]
    els += [cap(p, 556, 306, 390, "할 일과 못 할 일", True, step=1), S(p, 556, 356, 390, 400, WHITE, radius=16, stroke=NAVY, sw=3, rd=0, step=1, anim="fade"), T(p, 578, 370, 350, 80, "교육 일정과 준비물을<br>알려 드립니다", rd=0, fs=27, color=NAVY, weight=800, valign="middle", lh=1.35, step=1, anim="fade")]
    for k, t in enumerate(["이번 달 교육 일정", "준비물 확인", "교육장 오는 길"]): els += [T(p, 576, 462 + k * 66, 350, 56, t, rd=0, fs=26, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=28, pad=0, lh=1.0, step=1, anim="rise", dur=0.4, delay=round(0.1 + k * 0.08, 2))]
    els += [T(p, 576, 672, 350, 64, "성적 · 개인 정보는<br>답하지 못합니다", rd=0, fs=24, color=RED, weight=700, align="center", valign="middle", lh=1.3, step=1, anim="fade")] + hand(p, 890, 552, step=1, delay=0.5, rd=0)
    els += [T(p, 136, 780, 808, 60, "말을 지어낼 필요 없이, 눌러서 시작한다", rd=0, fs=28, color=NAVY, weight=800, align="center", valign="middle", fill=SOFT, radius=12, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "묻는 칸이 있는 모든 화면. 처음 쓰는 사람이 많을수록 더 필요하다.",
                 "‘무엇이든 물어보세요’라고 쓰기. 못 하는 일을 물어본 뒤에야 알려 주기.",
                 "첫 화면에 할 수 있는 일 한 줄, 눌러서 시작하는 질문 세 개, 못 하는 일 한 줄을 넣어 줘. 질문은 지금 보는 화면에 맞게.")
    els += D.band(p, "질문이 막막한 사람에게는 빈칸보다 단추 셋이 낫습니다", 3)
    return D.slide("chips", els, D.light_bg(n),
        "[말할 내용] 교육생에게 ‘질문 있습니까’ 하면 조용하다. ‘준비물이 헷갈리는 분?’ 하면 손이 올라간다. 화면도 같다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — 닐슨 노먼 그룹(2026) 원문] 9명이 누리집 도우미 8개를 써 본 시험. 있는 줄 몰랐거나, 무엇을 해 주는지 알 수 없다고 했다. 지침은 할 수 있는 일을 짧게 알리고, 맞는 질문을 글이 아니라 단추로 주라고 한다. 사람 수가 적은 관찰이라 비율로 말하지 않는다.\n[사실 — Apple 「Generative AI」 원문] 할 수 있는 것과 없는 것을 분명히 알리고, 빈칸에는 골라 둔 예를 주는 것을 권한다.\n[우리 판단] 질문 세 개 · 못 하는 일 한 줄, 결론 띠.\n" + SRC)


@D.add
def short(n, N):
    p = "sh"; els = D.chrome(n, N, "짧은 답") + verdict(p, "쓴다") + [D.H1(p, "묻는 것에만 답하고, 나머지는 눌러서 봅니다")]
    els += mock(p, "견본 — ‘교육 몇 시에 시작해요?’에 답하기 (가상)")
    els += [cap(p, 136, 306, 390, "다 알려 준다", False)] + bub(p, 136, 356, 390, 484, "좋은 질문이에요! 이번 교육은 현장지휘 역량을 높이기 위해 마련되었으며 총 3일 동안 진행됩니다. 첫날은 등록 후 이론 교육이 있고, 준비물은 활동복과 필기구입니다. 시작은 오전 9시이며 점심은 12시부터 …", fs=26)
    els += [cap(p, 556, 306, 390, "답 하나, 이어 볼 것 셋", True, step=1)] + [S(p, 556, 356, 390, 170, WHITE, radius=14, stroke=NAVY, sw=3, rd=0, step=1, anim="fade"), T(p, 580, 366, 350, 90, "오전 9시", rd=0, fs=52, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 580, 456, 350, 54, "8시 40분까지 등록", rd=0, fs=28, color=INK, weight=700, valign="middle", lh=1.0, step=1, anim="fade")]
    for k, t in enumerate(["준비물 보기", "3일 일정 보기", "오는 길"]): els.append(T(p, 556, 550 + k * 80, 390, 66, t, rd=0, fs=28, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=1, anim="rise", dur=0.4, delay=round(0.1 + k * 0.08, 2)))
    els += [T(p, 556, 790, 390, 50, "칭찬 · 인사말은 뺀다", rd=0, fs=26, color=GRN, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    els += panel(p, "안내 · 공지 · 민원 답변. 첫 줄에 답, 꼭 필요한 조건 하나까지.",
                 "안전 수칙 · 신청 자격처럼 빠지면 안 되는 조건까지 단추 뒤로 숨기기.",
                 "첫 줄에 답만 써 줘. 틀리지 않게 하는 조건은 한 줄로 붙이고, 배경과 절차는 ‘더 보기’로. 인사말과 칭찬은 빼 줘.")
    els += D.band(p, "못 하는 일이면 ‘안 됩니다’와 갈 곳부터 씁니다", 3)
    return D.slide("short", els, D.light_bg(n),
        "[말할 내용] 왼쪽 글에서 시작 시각을 찾는 데 몇 초 걸리는지 재 본다. 우리 단톡방 공지도 똑같다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — 닐슨 노먼 그룹(2026) 원문] 9명 · 도우미 8개. 사람들은 인사 없이 검색 칸처럼 짧게 쳤고, 훑어볼 수 있는 짧은 답을 좋아했다. 묻는 것과 꼭 필요한 단서만 먼저 주고 나머지는 이어 묻기 단추 뒤에 두라고 권한다. 도울 수 없을 때는 돌려 말하지 말라고 한다.\n[우리 판단] 공지와 민원 답변으로 넓힌 것. 안전 수칙은 숨기지 않는다는 예외.\n[겹치지 않게] 한 줄 문구를 다듬는 법은 033 에 있다.\n" + SRC)


@D.add
def cite(n, N):
    p = "ct"; els = D.chrome(n, N, "출처 자리") + verdict(p, "쓴다") + [D.H1(p, "문장 바로 옆에 출처를 둡니다, 맨 끝이 아니라")]
    els += mock(p, "견본 — AI 가 정리한 보고 자료 (가상)")
    els += [cap(p, 136, 306, 808, "어느 문장의 출처인지 모른다", False), S(p, 136, 352, 808, 170, WHITE, radius=14, stroke=GRY, sw=2, rd=0, anim="fade"), T(p, 162, 360, 760, 100, "올해 교육 인원은 늘었고, 비행승인 처리에는<br>7일이 걸린다.", rd=0, fs=29, color=INK, weight=600, valign="middle", lh=1.45, anim="fade"), T(p, 162, 466, 760, 44, "출처 1 · 출처 2 · 출처 3", rd=0, fs=25, color=GRY, weight=700, valign="middle", lh=1.0, anim="fade")]
    els += [cap(p, 136, 546, 808, "문장마다 이름 있는 출처, 확인 못 한 것은 표시", True, step=1), S(p, 136, 592, 808, 254, WHITE, radius=14, stroke=NAVY, sw=3, rd=0, step=1, anim="fade")]
    for k, (a, b, c, f) in enumerate([("올해 교육 인원 128명", "수료 명단 3쪽", GRN, MINT), ("비행승인 처리 7일", "드론원스톱 안내", GRN, MINT), ("내년 수요도 늘 전망", "확인 필요", RED, PINK)]):
        y = 606 + k * 76
        els += [T(p, 162, y, 440, 64, a, rd=0, fs=30, color=INK, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.1, 2)), T(p, 640, y + 6, 280, 52, b, rd=0, fs=25, color=c, weight=800, align="center", valign="middle", fill=f, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=round(0.1 + k * 0.1, 2))]
    els += panel(p, "숫자 · 날짜 · 법령 · 남의 말이 든 모든 자료. 결재 문서라면 붙임 쪽수까지.",
                 "달린 출처를 그냥 믿기. 링크가 없거나, 열어 보면 다른 이야기인 일이 있다.",
                 "숫자와 날짜마다 바로 옆에 출처 이름과 쪽수를 붙여 줘. 직접 열어 보지 못한 것은 ‘확인 필요’라고 표시해 줘.")
    els += D.band(p, "달려 있는 출처와, 맞는 출처는 다릅니다", 3)
    return D.slide("cite", els, D.light_bg(n),
        "[말할 내용] 결재권자가 ‘이 숫자 어디서 났나’ 물으면 3초 안에 짚을 수 있어야 한다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 「Explainable AI」 원문] 사람들은 출처 고리를 거의 누르지 않는다. 잘 인용된 것처럼 보이기만 해도 더 믿는다. 그래서 출처를 해당 문장 바로 옆에, 이름이 보이게, 근거가 있는 자리로 바로 가게 두라고 한다. ‘생각하는 과정’ 풀이는 실제 과정과 다를 수 있으니 확실한 것처럼 보이지 말라고 한다.\n[제3자 연구 — 논문 2304.09848, 초록만] 붙은 출처의 74.5% 만 그 문장과 맞았다(2023).\n[우리 판단] ‘확인 필요’ 표시, 붙임 쪽수.\n[가상] 견본의 인원 128명과 쪽수. 비행승인 7일은 우리 드론 교안의 값을 빌려 쓴 예이니, 보고서에 쓸 때는 지금 기준을 다시 확인한다.\n" + SRC)


@D.add
def middle(n, N):
    p = "md"; els = D.chrome(n, N, "중간 확인") + verdict(p, "쓴다") + [D.H1(p, "다 끝난 뒤가 아니라, 틀리기 쉬운 곳에서 멈춥니다")]
    els += mock(p, "견본 — AI 에게 결과보고서를 맡길 때 (가상)")
    ST = [("자료 읽기", 0), ("숫자 뽑기", 0), ("표 만들기", 0), ("글 쓰기", 0), ("붙임 정리", 0)]
    def line(y, stops, ok, st):
        o = dict(rd=0, anim="fade", **({"step": st} if st else {})); z = []
        z.append(S(p, 190, y + 40, 700, 6, GRY2, shape="rect", radius=3, **o))
        for k, (t, _) in enumerate(ST):
            x = 150 + k * 165; hit = k in stops
            z += [S(p, x + 13, y + 16, 54, 54, (GRN if ok else RED) if hit else WHITE, shape="ellipse", radius=0, stroke=(GRN if ok else RED) if hit else GRY, sw=4, **o), T(p, x + 13, y + 16, 54, 54, str(k + 1), fs=26, color=WHITE if hit else MUT, weight=900, align="center", valign="middle", lh=1.0, **o), T(p, x - 32, y + 80, 146, 40, t, fs=25, color=INK, weight=700, align="center", valign="middle", lh=1.0, **o)]
        return z
    els += [cap(p, 136, 306, 808, "끝에 한 번 — 틀리면 처음부터", False)] + line(352, [4], False, 0) + [T(p, 180, 490, 720, 50, "2에서 틀린 숫자가 3 · 4 · 5까지 번진다", rd=0, fs=27, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=10, pad=0, lh=1.0, anim="fade")]
    els += [cap(p, 136, 580, 808, "숫자를 뽑은 뒤, 글을 다 쓴 뒤", True, step=1)] + line(626, [1, 3], True, 1) + [T(p, 180, 766, 720, 64, "48명 시험: 39명이 골랐고, 시간은 13.5% 줄었다", rd=0, fs=28, color=GRN, weight=800, align="center", valign="middle", fill=MINT, radius=10, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "단계가 여럿이고, 앞에서 틀리면 뒤가 다 틀리는 일. 예산표 · 명단 · 일정표.",
                 "단계마다 묻기. 자꾸 물으면 안 읽고 누르게 된다. 되돌릴 수 있는 일은 그냥 두기.",
                 "숫자를 다 뽑으면 멈추고 표로 보여 줘. 내가 맞다고 하면 글을 써 줘. 보내기 · 지우기 전에도 꼭 물어봐 줘.")
    els += D.band(p, "숫자를 뽑은 뒤, 그리고 보내거나 지우기 전에는 꼭 멈춥니다", 3)
    return D.slide("middle", els, D.light_bg(n),
        "[말할 내용] 보고서를 다 받아 놓고 첫 표의 인원이 틀린 것을 찾으면 처음부터다. 숫자만 먼저 보자고 하면 1분이다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — 논문 2510.05307 원문] 48명이 AI 가 여러 단계 일을 하는 것을 지켜보며 두 방식을 모두 써 봤다. 39명(81%)이 중간 확인을 골랐고, 걸린 시간은 13.54% 줄었다. 장보기 · 그림 고치기 · 요리 게임으로 꾸민 시험이라 보고서 쓰기에도 똑같이 줄어든다고 말할 수는 없다. 중간 확인의 자리는 연구진의 계산으로 정했다.\n[사실 — Apple 「Generative AI」 원문] 되돌릴 수 없거나 문제가 될 수 있는 일은 하기 전에 허락을 받으라고 한다.\n"
        "[제3자 의견 — 검색 요약] 자꾸 물으면 읽지 않고 누르게 되니, 단계 수가 아니라 위험을 보고 정하라는 글도 있다.\n[우리 판단] 멈출 곳과 보고서 견본.\n[겹치지 않게] 확인 창에 쓰는 말은 033 에 있다.\n" + SRC)


@D.add
def undo(n, N):
    p = "ud"; els = D.chrome(n, N, "되돌리기") + verdict(p, "쓴다") + [D.H1(p, "AI 가 고친 글 옆에는 늘 되돌리기를 둡니다")]
    els += mock(p, "견본 — 공지 문장 다듬기 (가상)")
    els += [T(p, 136, 306, 160, 44, "내가 쓴 글", rd=0, fs=26, color=MUT, weight=800, valign="middle", lh=1.0, anim="fade"), S(p, 136, 354, 808, 110, WHITE, radius=12, stroke=GRY2, sw=2, rd=0, anim="fade"), T(p, 162, 354, 760, 110, "내일 교육은 비가 와도 하니 우의 챙겨 오세요", rd=0, fs=31, color=INK, weight=600, valign="middle", lh=1.3, anim="fade")]
    els += [T(p, 136, 486, 300, 44, "AI 가 고친 글", rd=0, fs=26, color=ORG, weight=900, valign="middle", lh=1.0, step=1, anim="fade"), S(p, 136, 534, 808, 150, WHITE, radius=12, stroke=ORG, sw=3, rd=0, step=1, anim="rise", dur=0.45),
            T(p, 162, 534, 760, 150, f'내일 교육은 <span style="background:#FFE0C7;padding:0 4px">우천 시에도 진행</span>합니다.<br><span style="background:#FFE0C7;padding:0 4px">우의를 준비해</span> 주십시오.', rd=0, fs=31, color=INK, weight=700, valign="middle", lh=1.5, step=1, anim="fade")]
    for k, (t, f, c) in enumerate([("되돌리기", NAVY, WHITE), ("직접 고치기", PALE, NAVY), ("다시 쓰기", PALE, NAVY)]): els.append(btn(p, 136 + k * 274, 706, 260, t, f=f, c=c, h=70, fs=28, step=1, delay=round(0.1 + k * 0.08, 2)))
    els += hand(p, 372, 760, step=1, delay=0.5, rd=0) + [T(p, 136, 792, 808, 50, "바뀐 곳에만 색을 깔아, 무엇이 달라졌는지 보인다", rd=0, fs=26, color=MUT, weight=700, align="center", valign="middle", lh=1.0, step=1, anim="fade")]
    els += panel(p, "AI 가 글 · 표 · 그림을 바꿔 주는 모든 자리. 특히 이미 검토를 마친 문서.",
                 "원본을 덮어쓰기. ‘다듬었습니다’라고만 하고 어디를 바꿨는지 안 알리기.",
                 "원본은 그대로 두고 새 판으로 만들어 줘. 바뀐 곳만 색으로 표시하고, 무엇을 왜 바꿨는지 표로 적어 줘.")
    els += D.band(p, "마음 놓고 맡기려면, 언제든 되돌릴 수 있어야 합니다", 3)
    return D.slide("undo", els, D.light_bg(n),
        "[말할 내용] AI 가 문장을 다듬으면서 날짜나 조건을 슬쩍 바꾸는 일이 있다. 바뀐 곳이 보이면 바로 잡는다.\n[클릭] 1 고친 글과 단추 셋 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[사실 — Apple 「Generative AI」 원문(2026. 6. 8. 고침)] 만든 결과 가까이에 고치기 · 되돌리기 · 다시 하기 같은 조작을 두고, 고친 것이 반영됐음을 분명히 알리라고 한다. 원하지 않는 결과는 물리칠 수 있어야 한다고도 적는다.\n[우리 판단] 바뀐 곳에 색 깔기, 새 판으로 남기기. 우리 문서 규칙(○○ v2, v3)과 같은 뜻이다.\n[겹치지 않게] 지운 뒤 잠깐 뜨는 되돌리기 알림은 024 에 있다.\n" + SRC)


@D.add
def story(n, N):
    p = "st"; els = D.chrome(n, N, "넘기며 보는 이야기") + verdict(p, "골라 쓴다") + [D.H1(p, "더 재미있게 읽지만, 더 잘 이해한다는 근거는 약합니다")]
    els += mock(p, "견본 — 글을 넘기면 그림이 따라 바뀐다")
    for k, (t, hh) in enumerate([("신고", 1), ("출동", 2), ("도착", 3)]):
        x = 136 + k * 274; st = {} if k == 0 else dict(step=1)
        els += [S(p, x, 312, 260, 330, WHITE, radius=16, stroke=NAVY, sw=3, rd=0, anim="rise", dur=0.45, delay=round(k * 0.15, 2), **st)]
        o = dict(rd=0, anim="fade", delay=round(k * 0.15, 2), **st)
        els += [S(p, x + 20, 560, 220, 6, GRY, shape="rect", radius=3, **o), S(p, x + 150, 440, 84, 120, DK, radius=6, **o), S(p, x + 166, 460, 22, 26, AMB, radius=3, **o), S(p, x + 198, 460, 22, 26, RED if hh < 3 else AMB, radius=3, **o)]
        if hh == 1: els.append(T(p, x + 24, 356, 212, 60, "“불이에요”", rd=0, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=RED, radius=12, pad=0, lh=1.0, anim="fade", delay=0))
        else: els += [S(p, x + [0, 20, 60][hh - 1], 508, 76, 42, ORG, radius=6, **o), S(p, x + [0, 30, 70][hh - 1], 542, 18, 18, INK, shape="ellipse", radius=0, **o), S(p, x + [0, 68, 108][hh - 1], 542, 18, 18, INK, shape="ellipse", radius=0, **o)]
        els += [T(p, x, 590, 260, 48, f"{k + 1} {t}", rd=0, fs=30, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="fade", delay=round(k * 0.15, 2), **st)]
    for k, (a, b, c, f) in enumerate([("재미 · 읽을 마음", "나아짐", GRN, MINT), ("이해한 정도", "비슷함", SLT, PALE)]):
        y = 668 + k * 90
        els += [T(p, 136, y, 540, 76, a, rd=0, fs=31, color=INK, weight=800, valign="middle", lh=1.0, step=1, anim="fade"), T(p, 690, y + 4, 254, 68, b, rd=0, fs=30, color=c, weight=900, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.0, step=1, anim="fade")]
    els += panel(p, "차례가 뜻인 내용. 사고가 번지는 과정, 출동부터 복귀까지. 우리는 클릭으로 한다.",
                 "찾아보는 자료 · 신청 안내. 필요한 줄로 바로 못 가면 불편하기만 하다.",
                 "이 사고를 네 장면으로 나눠 줘. 그림 자리는 그대로 두고, 클릭할 때마다 바뀌는 것 하나만 움직이게 해 줘.")
    els += D.band(p, "움직임은 내용이 바뀔 때만 — 꾸미려고 움직이지 않습니다", 3)
    return D.slide("story", els, D.light_bg(n),
        "[말할 내용] 신문사 누리집에서 글을 내리면 지도가 움직이는 기사를 본 적이 있을 것이다. 우리 교안의 클릭 순서가 같은 방식이다.\n[클릭] 1 이어지는 장면 · 연구 결과 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 연구 — 논문 2603.04367, 초록과 한계 부분] 454명에게 개인정보 처리방침을 여러 꼴로 보여 줬다. 넘기며 보는 꼴은 글만 있는 것보다 몰입 · 읽을 마음이 높고 부담이 낮았다. 이해한 정도는 다른 꼴과 비슷했다. 컴퓨터 화면에서 영어 쓰는 사람으로 한 시험이다.\n[제3자 연구 — 논문 2607.03023, 초록만] 25명에게 그래프 그리는 법을 가르쳤더니 이해 점수는 차이가 뚜렷하지 않았다. 다만 넘기며 보기와 묻고 답하기를 합친 쪽이 배운 규칙을 더 잘 지켰다.\n[우리 판단] 교안의 클릭 순서로 옮긴 것. 결론 띠.\n[함께 볼 것] 움직임의 속도와 때 002, 사고 사례로 수업하기 034.\n" + SRC)


SPK = [("즐겨찾기 · 저장", 16.82), ("꾸밈 효과 · 보정", 16.82), ("중요하거나 새로운 것", 11.22), ("보상 · 성공 축하", 6.54), ("아이디어 · 도움말", 4.67)]


@D.add
def sparkle(n, N):
    p = "sp"; els = D.chrome(n, N, "반짝이 표시") + verdict(p, "안 쓴다") + [D.H1(p, "반짝이 그림만으로는 AI 인 줄 알기 어렵습니다")]
    els += [D.card(p, 110, 240, 800, 630, anim="fade", dur=0.4), T(p, 140, 256, 740, 44, "반짝이 그림을 보고 떠올린 뜻 (107명 · 2024년)", fs=28, color=MUT, weight=700, lh=1.2, anim="fade", rk=1)]
    for k, (t, v) in enumerate(SPK):
        y = 320 + k * 104
        els += [T(p, 140, y, 330, 88, t, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=1, anim="fade", delay=round(k * 0.07, 2), rk=2 + k * 2), S(p, 484, y + 16, v * 16, 56, BLU, radius=6, step=1, anim="wipe", dur=0.6, delay=round(k * 0.07, 2)), T(p, 496 + v * 16, y, 130, 88, f"{v:.0f}%", fs=34, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.07, 2), rk=3 + k * 2)]
    els += [D.card(p, 940, 240, 870, 300, step=2, anim="rise", dur=0.45, rk=20), T(p, 970, 258, 810, 44, "인공지능이라고 답한 사람", fs=30, color=MUT, weight=700, lh=1.2, step=2, anim="fade", rk=21), T(p, 970, 312, 400, 190, "0명", fs=140, color=RED, weight=900, valign="middle", lh=1.0, step=2, anim="fade", rk=22), T(p, 1380, 330, 410, 160, "AI 기능에 붙인<br>표시인데도<br>뜻이 안 통했다", fs=30, color=INK, weight=700, valign="middle", lh=1.45, step=2, anim="fade", rk=23)]
    els += [D.card(p, 940, 570, 870, 300, step=3, anim="rise", dur=0.45, rk=30), T(p, 970, 586, 810, 44, "대신 하는 일을 글로 씁니다", fs=30, color=NAVY, weight=900, lh=1.2, step=3, anim="fade", rk=31)]
    for k, (a, b) in enumerate([("AI 도우미", "문장 다듬기"), ("AI 로 만들기", "회의록 초안 쓰기")]):
        y = 650 + k * 100
        els += [T(p, 970, y, 330, 80, a, fs=30, color=MUT, weight=700, align="center", valign="middle", fill=PALE, radius=12, pad=0, lh=1.0, step=3, anim="fade", rk=32 + k * 2)] + [S(p, 1316, y + 20, 60, 40, ORG, shape="arrow", radius=0, rd=0, step=3, anim="fade")] + [T(p, 1394, y, 386, 80, b, fs=32, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, step=3, anim="fade", rk=33 + k * 2)]
    els += last(D.band(p, "‘AI’가 아니라, 눌렀을 때 생기는 일을 이름으로 붙입니다", 4))
    return D.slide("sparkle", els, D.light_bg(n),
        "[말할 내용] 요즘 앱마다 붙은 반짝이 별 그림을 떠올리게 한다. 무슨 뜻이냐고 물으면 답이 갈린다.\n[클릭] 1 떠올린 뜻, 2 AI 라고 답한 사람, 3 바꿔 쓰기, 4 결론 띠.\n[언제 쓰나 · 피할 때] 새 소식 · 특별한 것을 알릴 때는 글과 함께 쓸 수 있다고 한다. 그림만 두지 않는다.\n[Claude 에게 시킬 말] 단추 이름에 ‘AI’ 대신 눌렀을 때 생기는 일을 써 줘. 반짝이 · 별 · 요술봉 그림은 쓰지 마.\n"
        "[제3자 연구 — 닐슨 노먼 그룹 원문] 반짝이 그림만 보여 주고 뜻을 물은 시험(107명). 답이 넓게 흩어졌고, 두 시험 어디에서도 인공지능이라고 한 사람이 없었다. 막대는 많이 나온 답 다섯이고 나머지는 모름 · 그 밖이다. 2024년 9월 글이라 지금은 달라졌을 수 있다. 가장 많은 답 둘은 같은 비율(16.82%)이다.\n[제3자 의견 — 같은 곳 「State of UX 2026」 원문] 어디에나 붙으면 새로움이 아니라 소음이 된다고 적었다.\n[사실 — Apple 원문] AI 를 쓴다는 것은 알려야 한다. 그림을 빼는 것과 AI 임을 숨기는 것은 다르다 — 글로 밝힌다.\n[우리 판단] 우리 화면 꾸밈 기준(반짝이 장식 금지)과도 맞는다.\n" + SRC)


@D.add
def genui(n, N):
    p = "gu"; els = D.chrome(n, N, "저절로 바뀌는 화면") + verdict(p, "안 쓴다") + [D.H1(p, "함께 보는 자료는 모두에게 같은 화면이어야 합니다")]
    els += mock(p, "견본 — 같은 주소를 열었는데 화면이 다르다면")
    for k, (t, o_) in enumerate([("가 교육생", [0, 1, 2]), ("나 교육생", [2, 0, 1]), ("다 교육생", [1, 2, 0])]):
        x = 136 + k * 274; C = [("일정", NAVY), ("준비물", ORG), ("지도", GRN)]
        els += [T(p, x, 306, 260, 44, t, rd=0, fs=27, color=MUT, weight=800, align="center", valign="middle", lh=1.0, anim="fade"), S(p, x, 354, 260, 330, WHITE, radius=16, stroke=GRY, sw=2, rd=0, anim="rise", dur=0.45, delay=round(k * 0.1, 2))]
        for j, q in enumerate(o_): els.append(T(p, x + 20, 374 + [0, 146, 218][j], 220, [130, 56, 56][j], C[q][0], rd=0, fs=[38, 26, 26][j], color=WHITE if j == 0 else INK, weight=900, align="center", valign="middle", fill=C[q][1] if j == 0 else PALE, radius=10, pad=0, lh=1.0, anim="fade", delay=round(0.1 + k * 0.1, 2)))
    els += [S(p, 136, 710, 808, 136, PINK, radius=14, rd=0, step=1, anim="rise", dur=0.45), T(p, 160, 716, 760, 124, "강사: “맨 위에 있는 칸을 누르세요”<br>세 사람이 서로 다른 것을 누른다", rd=0, fs=31, color=RED, weight=800, align="center", valign="middle", lh=1.5, step=1, anim="fade")]
    els += panel(p, "혼자 쓰는 화면에서 순서만 살짝. 자주 쓴 것을 따로 한 줄 보여 주는 정도.",
                 "강의 · 공지 · 매뉴얼. 전화로 설명할 화면. 어제와 자리가 달라지는 메뉴.",
                 "화면의 순서와 이름은 누구에게나 똑같게 해 줘. 자주 쓰는 것은 맨 위 한 줄에 따로 모아 주고, 원래 자리는 그대로 둬.")
    els += D.band(p, "사람마다 맞추는 것은 화면이 아니라, 강사가 할 일입니다", 3)
    return D.slide("genui", els, D.light_bg(n),
        "[말할 내용] AI 가 그 사람에게 맞는 화면을 그때그때 만들어 준다는 생각이다. 혼자 쓸 때는 좋을 수 있다. 여럿이 함께 볼 때는 설명을 할 수 없게 된다.\n[클릭] 1 생기는 문제 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n[제3자 의견 — 닐슨 노먼 그룹 「Generative UI」 원문] 앞으로 AI 가 그 자리에서 사람마다 다른 화면을 만들 것으로 내다본다. 글 속 항공권 예는 가정이고, 언제 올지는 분명하지 않다고 적었다. 효과를 잰 결과는 이 글에 없다.\n"
        "[우리 판단] ‘안 쓴다’는 판정과 그 까닭은 우리 판단이다. 강의 · 안내 · 매뉴얼은 같은 화면을 보며 말해야 하기 때문이다. 글씨 크기처럼 본인이 고르는 설정은 여기서 말하는 것이 아니다(032 참고).\n[가상] 견본의 화면 셋.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "AI 로 쓴 보고서는 세 번 멈추고 올립니다")]
    G = [("1", "숫자를 뽑은 뒤", "원본 자료와 하나씩<br>맞춰 본다", ["인원 · 금액 · 날짜", "합계가 맞는가"], NAVY), ("2", "글을 다 쓴 뒤", "‘확인 필요’와 출처를<br>찾아본다", ["법령은 원문을 연다", "빈칸은 빈칸으로 둔다"], ORG), ("3", "결재 올리기 전", "바뀐 곳만 다시 읽고<br>내 이름으로 낸다", ["앞 판을 남긴다", "개인 정보를 뺀다"], GRN)]
    for k, (a, t, d, li, c) in enumerate(G):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 244, 553, 430, step=1, anim="rise", dur=0.5, delay=dl), T(p, x + 28, 268, 72, 72, a, fs=40, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=36, pad=0, lh=1.0, step=1, rd=0, anim="pop", dur=0.4, delay=dl), T(p, x + 118, 268, 420, 72, t, fs=39, color=c, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=dl, rk=k * 5 + 1), T(p, x + 28, 364, 500, 110, d, fs=33, color=INK, weight=700, lh=1.45, step=1, anim="fade", delay=dl, rk=k * 5 + 2)]
        for j, s in enumerate(li): els.append(T(p, x + 28, 500 + j * 80, 497, 66, s, fs=30, color=NAVY, weight=700, align="center", valign="middle", fill=PALE, radius=10, pad=0, lh=1.0, step=1, anim="fade", delay=round(dl + j * 0.06, 2), rk=k * 5 + 3 + j))
    els += [D.card(p, 110, 694, 1700, 176, step=2, anim="rise", dur=0.45, rk=30), T(p, 140, 708, 300, 148, "지금 우리 앱은", fs=34, color=NAVY, weight=900, valign="middle", lh=1.2, step=2, anim="fade", rk=31),
            T(p, 450, 708, 660, 148, "문서함의 [결재 전 점검]은<br>날짜 · 숫자 표기만 봅니다", fs=30, color=INK, weight=700, valign="middle", lh=1.5, step=2, anim="fade", rk=32), T(p, 1130, 726, 650, 112, "내용이 맞는지는 사람이 봅니다", fs=33, color=RED, weight=900, align="center", valign="middle", fill=PINK, radius=12, pad=0, lh=1.2, step=2, anim="fade", rk=33)]
    els += last(D.band(p, "초안은 AI 가 써도, 책임은 올리는 사람이 집니다", 3))
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 앞의 다섯 가지를 우리 일에 옮기면 이 세 번이다. 셋 다 5분 안에 할 수 있는 일로 잡았다.\n[클릭] 1 멈출 곳 셋, 2 지금 우리 앱, 3 결론 띠.\n[우리 판단] 세 번 멈추기와 확인할 것은 우리 판단이다. 학교의 AI 사용 지침이 따로 있으면 그것이 먼저다.\n[확인 필요] 개인 정보 · 비공개 자료를 바깥 AI 에 넣어도 되는지는 기관 지침을 확인한다.\n[우리 앱] DOC MASTER 의 [결재 전 점검]은 규칙으로 빈칸 · 날짜와 요일 · 숫자 표기 등을 찾는 기계 점검이다. 앱 화면은 이 회차에서 고치지 않았다.\n[함께 볼 것] 반복 행정과 법령 검토 요청문 037.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "새것처럼 보이려다 믿음을 잃는 여섯 가지")]
    xs = [("AI 라서 넣기", "있던 단추가 더 빠르다", "없던 일을 할 때만 넣기"), ("사람인 척하기", "실제보다 더 믿게 된다", "AI 가 썼다고 글로 밝히기"), ("작은 글씨로 발뺌", "아무도 읽지 않는다", "무엇을 확인할지 적기"),
          ("끝에 한 번만 묻기", "틀린 채 끝까지 간다", "숫자 뒤에서 멈추기"), ("원본 덮어쓰기", "무엇이 바뀌었나 모른다", "새 판으로 남기기"), ("한 가지 길만 두기", "말로 안 되면 막힌다", "원래 화면도 그대로 두기")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1, rk=k * 5 + 1), T(p, x + 24, y + 108, 505, 70, why_, fs=30, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15, rk=k * 5 + 2),
                T(p, x + 24, y + 208, 505, 64, "→ " + fix, fs=28, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl, rk=k * 5 + 3)]
    els += last(D.band(p, "AI 를 뽐내는 화면보다, 일이 끝나는 화면이 낫습니다", 3))
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 새 기능을 넣자는 말이 나오면 첫 칸부터 물어본다. 지금 있는 단추로 안 되는 일인가.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 도우미가 검색 · 거르기보다 나은 점을 못 느끼면 쓰지 않는다. 사람처럼 꾸미면 실제보다 더 믿게 만들 수 있다. 주의 문구는 숨기지 말고 무엇을 하라는지 함께 쓴다.\n[사실 — Apple 원문] 사람이 만든 것처럼 속이지 않는다. AI 를 쓰지 않는 사람도 제 할 일을 할 수 있게 한다.\n[우리는 쓰지 않음] 반짝이 장식 · 빛 번짐 · 흐르는 색 테두리(우리 화면 꾸밈 기준).\n[우리 판단] ‘대신 할 것’과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "맡길 때 멈출 곳과 못 할 일을 함께 적습니다")]
    cs = [("보고서 맡기기", "이 자료로 결과보고서를 써 줘. 먼저 인원 · 금액 · 날짜만 표로 뽑고 멈춰. 내가 확인하면 글을 써 줘. 자료에 없는 숫자는 ‘확인 필요’로 남겨 줘."),
          ("근거 달기", "숫자와 법령 옆에 출처 이름과 쪽수를 붙여 줘. 직접 연 것과 검색 요약만 본 것을 갈라서 표시해 줘."),
          ("고쳐 쓰기", "원본은 두고 새 판으로 고쳐 줘. 바뀐 곳만 색으로 표시하고, 뜻이 달라질 수 있는 곳은 고치지 말고 먼저 물어봐 줘."),
          ("새 기능 따지기", "이 화면에 AI 기능을 넣으려고 해. 지금 있는 단추로 되는 일과 안 되는 일을 나누고, 안 되는 일에만 제안해 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "잘 시키는 말에는 ‘멈춰’가 들어 있습니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 첫째가 가장 쓸모 있다. ‘표로 뽑고 멈춰’ 한 줄이면 뒤에서 고칠 일이 크게 준다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고, 결과를 견줘 시험하지는 않았다. ‘크게 준다’는 우리 경험에 기댄 말이니 숫자로 말하지 않는다.\n[함께 볼 것] 요청문 기본 009, 행정 · 법령 요청문 037.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "연구로 확인된 것과 전망을 갈라 실었습니다")]
    rows = [("원문 읽음", "닐슨 노먼 그룹 9건 — 2026 전망 · 도우미 연구 셋 · 출처 표시 · 반짝이 그림 등<br>Apple 「Generative AI」(2026. 6. 8. 고침) / 논문 2510.05307 중간 확인(48명)", NAVY),
            ("일부만 읽음", "초록 — 출처 정확도(2023) · 넘기며 보는 이야기(454명) · 그래프 배우기(25명)<br>검색 요약 — 정부24 AI국민비서(2026. 12. 22. 언론 보도)", "#7C8AA3"),
            ("조심할 점", "도우미 연구는 9명 관찰, 일지 연구는 18명 — 비율을 우리에게 그대로 대지 않는다<br>저절로 바뀌는 화면 · AI 피로는 전망이고 잰 결과가 아니다", "#7C8AA3"),
            ("우리가 정한 것", "쓴다 · 골라 쓴다 · 안 쓴다 판정, 멈출 곳 셋, 지시문<br>디자인 수상작에서는 근거가 확인되는 화면 방식을 찾지 못해 싣지 않음", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 28. — 빨리 바뀌는 주제라 반년 뒤 다시 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소] nngroup.com/articles/ state-of-ux-2026 · less-chat-more-answer · site-ai-chatbot · ai-chatbots-design-guidelines · explainable-ai · ai-sparkles-icon-problem · generative-ui · generative-ai-diary · designing-use-case-prompt-suggestions / developer.apple.com/design/human-interface-guidelines/generative-ai / arxiv.org/abs/ 2510.05307 · 2304.09848 · 2603.04367 · 2607.03023.\n"
        "[검색 요약] zdnet.co.kr 20261222161102 · fnnews.com 202612221546105317(정부24 AI국민비서). 이 작업 환경에서 언론 누리집이 열리지 않아 원문은 보지 못했다.\n[다음에 볼 것] 돌림표가 한 바퀴 돌았다. 정부24 시범 운영의 결과가 나오면 4쪽을 다시 본다.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
