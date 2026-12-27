#!/usr/bin/env python3
# 레퍼런스 033 · 화면의 말 — 2026-12-27 (UI · UX 레퍼런스 교안 10회차 · 갈래 U8 화면 글쓰기)
# 원문 읽음(2026-12-27): KRDS 「확인」(global_11) · 「모바일 알림」(global_12) · 「도움」(global_02) · 「버튼」(component_05_02) · 「링크」(component_05_01) /
#   Apple 안내서 「Writing」 · 「Alerts」 / 닐슨 노먼 그룹 「Confirmation Dialogs…」 · 「OK-Cancel or Cancel-OK?」 · 「Error-Message Guidelines」 · 「Writing Hyperlinks」 / WCAG 2.2 해설 2.5.3 / 국어기본법 제14조(국가법령정보센터 자료).
# 검색 요약만: 토스 문구 말투 · 토스증권 ‘외상’ 사례 · 국립국어원 쉬운 공공언어(원문이 네트워크 설정으로 안 열림).
# 겹침 대조: 024(알림의 세기 · 모달을 언제) · 025(빈 화면 · 실패 화면 구성) · 027(입력 칸 오류의 때와 자리) · 030(단추의 진하기 · 지우기 자리) · 032(그림 설명 글)는 다시 다루지 않는다. 여기는 ‘말’만.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("033", "레퍼런스 033 · 화면의 말 — 단추 · 확인 창 · 안내 문구를 고쳐 쓰는 기준",
         "단추 이름 · 두 단추의 짝 · 확인 창 · 묻지 않아도 되는 때 · 같은 이름 · 링크 글 · 알림 문구 · 쉬운 말을 정하는 기준", "레퍼런스 033 · 화면의 말")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"; MINT = "#DCEFE5"; BLU = "#8FA3C2"
SRC = "[출처] 원문 읽음(2026-12-27): KRDS(krds.go.kr) 「확인」 · 「모바일 알림」 · 「도움」 · 「버튼」 · 「링크」 / Apple 안내서 「Writing」 · 「Alerts」 / 닐슨 노먼 그룹 「Confirmation Dialogs Can Prevent User Errors」(2018) · 「OK-Cancel or Cancel-OK?」(2008) · 「Error-Message Guidelines」(2023) · 「Writing Hyperlinks」(2014)."
SCOPE = "[확인 범위] 견본은 모두 도형으로 그린 그림이고 이름 · 날짜 · 인원은 가상이다. 「시킬 말」 · 고친 문장 · 우리 자료 풀이는 새로 쓴 것(우리 판단). 실제 사용자에게 보여 견줘 보지는 않았다."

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


def dlg(p, x, y, w, h, title, body, btns, c=NAVY, fs=30, bfs=26, bw=190, **kw):
    """작은 창 견본 — 제목 · 본문 · 오른쪽 아래 단추들. btns: [(글, 진한가, 색)]"""
    o = dict(anim="rise", dur=0.45); o.update(kw); f = dict(o, anim="fade")
    els = [S(p, x, y, w, h, WHITE, radius=16, stroke=c, sw=3, **o), T(p, x + 28, y + 22, w - 56, 46, title, rd=0, fs=fs, color=NAVY, weight=900, lh=1.25, **f)]
    if body: els.append(T(p, x + 28, y + 76, w - 56, h - 170, body, rd=0, fs=bfs, color=INK, weight=600, lh=1.45, **f))
    bx = x + w - 28
    for t, strong, col in reversed(btns):
        bx -= bw
        els += [btn(p, bx, y + h - 82, bw, t, f=col, h=58, **f)] if strong else [S(p, bx, y + h - 82, bw, 58, WHITE, radius=10, stroke=col, sw=2, **f), T(p, bx, y + h - 82, bw, 58, t, rd=0, fs=25, color=col, weight=800, align="center", valign="middle", lh=1.0, **f)]
        bx -= 14
    return els


def num(p, x, y, n, c=ORG, **kw):
    o = dict(anim="pop", dur=0.35, rd=0); o.update(kw)
    return T(p, x, y, 48, 48, str(n), fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=24, pad=0, lh=1.0, **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 033 · UI · UX · 2026. 12. 27.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 900, 380, "‘확인’을<br>누르면<br>무슨 일이?", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 860, 100, "화면의 말 —<br>단추 · 확인 창 · 안내 문구를 고쳐 쓰는 기준", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    els += dlg(p, 1060, 200, 740, 270, "정말 진행하시겠습니까?", "", [("아니오", 0, MUT), ("확인", 1, MUT)], c=GRY, fs=38, delay=0.5)
    els += [S(p, 1400, 494, 60, 64, ORG, shape="arrow", radius=0, rot=90, anim="fade", delay=0.9)]
    els += dlg(p, 1060, 582, 740, 300, "3기 명단 24명을 지웁니다", "지우면 되살릴 수 없습니다.", [("남겨 두기", 0, NAVY), ("명단 지우기", 1, ORG)], c=ORG, fs=38, bfs=29, delay=1.1)
    els += [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 10회차. 갈래 U8 「화면 글쓰기」 — 처음 다룬다.\n[말할 내용] 위 창과 아래 창은 하는 일이 같다. 위는 무엇이 일어나는지 눌러 봐야 알고, 아래는 읽으면 안다.\n[앞 회차와 다른 점] 알림의 세기는 024, 빈 화면 · 실패 화면은 025, 입력 칸 오류는 027, 단추의 진하기는 030 에 있다. 여기서는 ‘말’만 다룬다.\n[우리 판단] 견본과 표지 문구.\n" + SRC + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 단추 · 확인 창 · 안내") + [D.H1(p, "좋은 화면의 말은 누르기 전에 결과를 알려 줍니다")]
    cols = [("단추", "하는 일을 동사로", "확인 → 신청하기", ["누르면 일어날 일을 쓴다", "두 단추는 뜻이 갈리게 짝짓는다", "같은 일은 어디서나 같은 이름"], ORG),
            ("확인 창", "무엇이 어떻게 되는지", "정말요? → 24명을 지웁니다", ["되돌릴 수 없을 때만 묻는다", "대상 이름과 수를 적는다", "단추만 읽어도 고를 수 있게"], NAVY),
            ("안내", "할 일을 먼저", "여기 → 신청서 내려받기", ["한 문장에 한 가지", "탓하지 않고 고치는 법을", "아는 낱말로 쓴다"], NAVY)]
    for k, (t, kk, ex, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})), D.tag(p, x + 28, 266, 130, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 510, 70, kk, fs=42, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 408, 497, 64, ex, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, fill=PALE, radius=10, pad=16, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 520 + j * 108, 52, 52, str(j + 1), rd=0, fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 520 + j * 108, 440, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "설명서를 붙이기 전에, 단추 이름부터 고칩니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 아홉 줄 가운데 우리 화면 · 안내문이 지금 지키는 것을 세어 보게 한다.\n[클릭] 1 세 자리, 2 기준 셋씩, 3 결론 띠.\n[사실 — KRDS 원문] 버튼 이름은 실행되는 기능을 예측할 수 있게 동사형으로 / 확인은 심각하거나 취소가 어려운 행동에 / 알림은 지금 무엇을 해야 하는지 한 문장으로.\n[우리 판단] 세 자리로 나눈 틀, 예문, 결론 띠.\n" + SRC + "\n" + SCOPE)


@D.add
def verb(n, N):
    p = "vb"; els = D.chrome(n, N, "단추 1 — 이름") + [D.H1(p, "단추에는 누르면 일어날 일을 동사로 씁니다")]
    els += mock(p, "견본 — 같은 자리의 단추, 이름만 바꿈(가상)")
    rows = [("교육 신청서 맨 아래", "확인", "신청하기"), ("첨부 파일 옆", "파일", "파일 고르기"), ("수료증 목록", "처리", "수료증 내려받기"), ("시작 화면", "함께 가 볼까요!", "시작하기")]
    els += [T(p, 440, 306, 220, 40, "× 모르겠다", fs=26, color=RED, weight=800, align="center", lh=1.2, anim="fade"), T(p, 690, 306, 250, 40, "○ 보인다", fs=26, color=GRN, weight=800, align="center", lh=1.2, step=1, anim="fade")]
    for k, (w, a, b) in enumerate(rows):
        y = 362 + k * 124; dl = round(k * 0.08, 2)
        els += [S(p, 134, y + 104, 812, 2, LINE, shape="rect", radius=0, anim="fade"), T(p, 140, y, 280, 90, w, fs=27, color=INK, weight=700, valign="middle", lh=1.3, anim="fade", delay=dl),
                btn(p, 440, y + 12, 220, a, f=GRY2, c=MUT, h=66, delay=dl, rd=1), btn(p, 690, y + 12, 250, b, f=ORG if k == 0 else NAVY, h=66, step=1, delay=dl, rd=1)]
    els += panel(p, "누르면 무언가 바뀌거나 보내지는 모든 단추. 앞의 글을 안 읽은 사람도 단추만 보고 알 수 있게.",
                 "완료 · 닫기 · 취소 · 추가 · 삭제처럼 다들 아는 낱말까지 길게 늘이기. 멋 부린 말로 바꾸기.",
                 "이 화면의 단추를 모두 뽑아, 지금 이름 · 누르면 일어나는 일 · 고친 이름을 표로 보여 줘. 고친 이름은 동사로 끝내 줘.")
    els += D.band(p, "단추 글만 모아 읽어서 뜻이 통하면 잘 쓴 것입니다", 3)
    return D.slide("verb", els, D.light_bg(n),
        "[말할 내용] 왼쪽 회색 단추만 먼저 보여 주고 ‘누르면 무슨 일이 일어날까요?’라고 묻는다.\n[클릭] 1 고친 이름 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「버튼」 원문] 버튼의 글은 실행되는 기능을 예측할 수 있는 명확한 내용을 동사형으로 제공한다. ‘완료 · 닫기 · 취소 · 추가 · 삭제’ 같은 일반적인 작업이거나, 동사로 쓰면 길이가 문제가 되거나 뜻이 모호해지는 경우는 예외다.\n[사실 — Apple 「Writing」 원문] 단추와 링크 이름은 거의 언제나 동사가 가장 좋고, 귀엽거나 재치 있게 쓰기보다 분명함을 먼저 둔다.\n"
        "[우리 판단] 견본의 네 줄과 결론 띠의 점검법.\n[함께 볼 것] 진한 단추를 몇 개 둘지는 030.\n" + SRC)


@D.add
def pair(n, N):
    p = "pr"; els = D.chrome(n, N, "단추 2 — 두 단추의 짝") + [D.H1(p, "‘취소’를 묻는 창에 [취소] 단추를 두면 갈립니다")]
    els += mock(p, "견본 — 교육 신청을 취소하려는 사람 앞의 창(가상)")
    els += [cap(p, 136, 306, 808, "[취소] [확인] — 어느 쪽이 신청 취소일까?", False)]
    els += dlg(p, 160, 354, 760, 214, "신청을 취소할까요?", "", [("취소", 0, MUT), ("확인", 1, MUT)], c=GRY, fs=34)
    els += [cap(p, 136, 588, 808, "[신청 그대로 두기] [신청 취소하기] — 단추만 읽어도 안다", True, step=1)]
    els += dlg(p, 160, 634, 760, 214, "신청을 취소할까요?", "", [("신청 그대로 두기", 0, NAVY), ("신청 취소하기", 1, ORG)], c=ORG, fs=34, bw=250, step=1)
    els += panel(p, "둘 가운데 하나를 고르게 하는 모든 창. 특히 ‘취소 · 해지 · 삭제’를 다루는 창.",
                 "[예] [아니오]만 두기 — 물음을 다시 읽어야 한다. 같은 낱말을 물음과 단추에 다른 뜻으로 쓰기.",
                 "이 창의 두 단추를 ‘누르면 되는 일’로 바꿔 줘. 물음을 가리고 단추만 읽어도 서로 반대라는 것이 보여야 해.")
    els += D.band(p, "물음을 손으로 가리고 단추만 읽어 봅니다", 3)
    return D.slide("pair", els, D.light_bg(n),
        "[말할 내용] 위쪽 창에서 잠깐 멈추고 손을 들게 한다. 반이 갈리면 문구가 잘못된 것이다.\n[클릭] 1 고친 창 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 예 · 아니오 대신 고르면 일어날 일을 줄여 쓴 단추를 준다(보기로 든 짝은 ‘파일 지우기 · 파일 두기’). 일반적인 이름보다 하는 일을 설명하는 이름이 대개 낫다.\n"
        "[사실 — Apple 「Alerts」 원문] 알려 주기만 하는 창이 아니면 OK 를 기본 이름으로 쓰지 않는다. 다만 Apple 은 창의 동작을 그만두는 단추에는 늘 ‘Cancel(취소)’을 쓰라고 한다.\n"
        "[갈리는 점 · 우리 판단] 우리말에서는 하려는 일 자체가 ‘취소’일 때 [취소] 단추가 두 뜻이 된다. 그래서 그때만 [그대로 두기]로 바꾸고, 보통의 창에서는 [취소]를 그대로 써도 된다고 본다. KRDS 도 ‘취소’를 다들 아는 낱말로 꼽는다.\n[참고 — 닐슨 노먼 그룹 원문] 확인 · 취소의 왼쪽 오른쪽 차례는 큰 차이가 없으니 한 가지로 맞춰 쓰는 것이 중요하다.\n" + SRC)


@D.add
def confirm(n, N):
    p = "cf"; els = D.chrome(n, N, "확인 창 1 — 담을 것 넷") + [D.H1(p, "확인 창은 무엇이 어떻게 되는지를 말합니다")]
    els += mock(p, "견본 — 명단을 지우는 창(가상)")
    els += [S(p, 150, 316, 780, 330, WHITE, radius=18, stroke=NAVY, sw=3, anim="rise", dur=0.45),
            T(p, 236, 342, 660, 54, "3기 명단 24명을 지울까요?", fs=36, color=NAVY, weight=900, lh=1.2, anim="fade"),
            T(p, 236, 406, 660, 48, "수료 기록 12건도 함께 지워집니다.", fs=29, color=INK, weight=600, valign="middle", lh=1.2, anim="fade"), T(p, 236, 470, 660, 48, "지우면 되살릴 수 없습니다.", fs=29, color=INK, weight=800, valign="middle", lh=1.2, anim="fade"),
            S(p, 420, 556, 230, 64, WHITE, radius=10, stroke=NAVY, sw=2, anim="fade"), T(p, 420, 556, 230, 64, "남겨 두기", fs=27, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, anim="fade"), btn(p, 670, 556, 230, "명단 지우기", f=ORG, h=64, fs=27, rd=1)]
    for k, (yy, t) in enumerate([(345, 1), (406, 2), (470, 3), (564, 4)]):
        els.append(num(p, 166 if k < 3 else 350, yy, t, step=1, delay=round(k * 0.1, 2)))
    for k, (a, b) in enumerate([("무엇을", "이름과 수"), ("딸려 가는 것", "함께 사라지는 것"), ("되돌릴 수 있나", "없으면 없다고"), ("두 단추", "하는 일 이름")]):
        x = 140 + (k % 2) * 402; y = 670 + (k // 2) * 94
        els += [num(p, x, y + 16, k + 1, step=1, delay=round(k * 0.1, 2)), T(p, x + 62, y, 330, 42, a, fs=28, color=NAVY, weight=900, lh=1.2, step=1, anim="fade", delay=round(k * 0.1, 2), rk=k + 1), T(p, x + 62, y + 42, 330, 40, b, fs=25, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=round(k * 0.1, 2), rk=k + 1)]
    els += later(panel(p, "되돌릴 수 없는 삭제 · 여러 사람에게 보내기 · 제출 마감처럼 결과가 남에게 닿는 일.",
                 "‘정말 하시겠습니까?’만 묻기. 제목에 ‘알림 · 오류’만 쓰기. 단추를 어떻게 누르는지 설명하기.",
                 "확인 창을 다시 써 줘. 제목에 대상 이름과 수, 본문에 함께 사라지는 것과 되돌릴 수 있는지, 단추에는 하는 일을 적어 줘."))
    els += last(D.band(p, "‘24명’이라는 숫자가 잘못 고른 것을 알아채게 합니다", 3))
    return D.slide("confirm", els, D.light_bg(n),
        "[말할 내용] 2기를 지우려다 3기를 고른 사람을 떠올리게 한다. ‘정말 지울까요?’에는 멈추지 않지만 ‘3기 명단 24명’에는 멈춘다.\n[클릭] 1 네 가지 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「확인」 원문] 어떤 결과가 생기는지 명확하고 간단하게 설명한다. 확정하는 버튼과 취소하고 돌아가는 버튼을 모두 준다. 버튼 이름에 행동을 구체적으로 적으면 본문을 읽지 않아도 무엇을 할지 이해할 수 있다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 확인 창은 하려는 일을 다시 말하고 곧 일어날 일을 구체적으로 알려야 한다. 자세한 내용 없이 물으면 사람은 생각 없이 ‘예’를 누른다. 여러 개를 다룰 때 수를 적는 것도 작은 구체성이라고 했다.\n"
        "[사실 — Apple 「Alerts」 원문] 제목은 상황을 분명하고 짧게 쓰고, 두 줄을 넘기지 않는다. ‘오류’처럼 알려 주는 것이 없는 제목을 피한다. 단추 설명은 하지 않는다.\n[우리 판단] 네 가지로 묶은 것, 견본, 결론 띠.\n" + SRC)


@D.add
def when(n, N):
    p = "wh"; els = D.chrome(n, N, "확인 창 2 — 물을 때와 안 물을 때") + [D.H1(p, "늘 물으면 아무도 읽지 않습니다")]
    rows = [("되돌릴 수 있다", "목록에서 빼기 · 휴지통으로", "묻지 않는다", "한 뒤에 [되돌리기]를 준다", NAVY),
            ("날마다 하는 일이다", "저장 · 다음 장 · 정렬", "묻지 않는다", "잘못되면 고칠 수 있게 둔다", NAVY),
            ("드물고 못 되돌린다", "완전히 지우기 · 모두에게 보내기", "한 번 묻는다", "대상 · 결과 · 두 단추", ORG),
            ("아주 크게 잃는다", "한 해 자료 통째로 지우기", "직접 쓰게 한다", "이름을 똑같이 적어야 눌린다", RED)]
    els += [T(p, 140, 240, 560, 40, "어떤 일인가", fs=26, color=MUT, weight=800, lh=1.2, anim="fade"), T(p, 900, 240, 300, 40, "물을까", fs=26, color=MUT, weight=800, lh=1.2, step=1, anim="fade"), T(p, 1240, 240, 540, 40, "대신 · 함께 할 것", fs=26, color=MUT, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (a, ex, q, d, c) in enumerate(rows):
        y = 288 + k * 148; dl = round(k * 0.08, 2)
        els += [D.card(p, 110, y, 1700, 134, anim="rise", dur=0.45, delay=dl, **(dict(stroke=c, sw=3) if k > 1 else {})), S(p, 110, y, 12, 134, c, shape="rect", radius=0, anim="fade", delay=dl),
                T(p, 146, y + 18, 720, 52, a, fs=36, color=NAVY, weight=900, lh=1.2, anim="fade", delay=dl, rk=k * 3 + 1), T(p, 146, y + 76, 720, 42, "예: " + ex, fs=26, color=INK, weight=600, lh=1.2, anim="fade", delay=dl, rk=k * 3 + 1),
                T(p, 900, y + 33, 300, 68, q + "\u200b" * k, fs=29, color=WHITE, weight=900, align="center", valign="middle", fill=c, radius=12, pad=0, lh=1.0, step=1, anim="fade", delay=dl, rk=k * 3 + 2), T(p, 1240, y, 550, 134, d, fs=29, color=INK, weight=700, valign="middle", lh=1.35, step=1, anim="fade", delay=dl, rk=k * 3 + 3)]
    els += last(D.band(p, "묻는 창을 하나 줄이면 남은 창을 읽습니다", 2))
    return D.slide("when", els, D.light_bg(n),
        "[말할 내용] 양치기 소년 이야기로 풀면 바로 통한다. 자꾸 물으면 정말 중요한 물음도 그냥 넘긴다.\n[클릭] 1 물을까 · 대신 할 것, 2 결론 띠.\n[언제 쓰나] 확인 창을 새로 넣거나 있는 창을 줄일 때. [피할 때] ‘혹시 모르니’ 묻는 창 넣기.\n[Claude 에게 시킬 말] 이 화면에서 확인을 묻는 곳을 모두 찾아, 되돌릴 수 있는지와 얼마나 자주 하는지로 나누고 없애도 되는 창을 골라 줘.\n"
        "[사실 — KRDS 「확인」 원문] 심각하거나 취소가 어려운 행동에 확인을 요청한다. 중요도가 낮은 행동에 되풀이해 물으면 정작 중요한 확인 메시지에도 신경 쓰지 않게 된다.\n[사실 — Apple 「Alerts」 원문] 흔하고 되돌릴 수 있는 일은, 지우는 일이라도 경고 창을 띄우지 않는다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문] 날마다 하는 일에는 확인 창을 쓰지 않는다. 특히 위험하고 드문 일에는 낱말을 직접 적게 하는 것처럼 평소와 다른 행동을 요구할 수 있지만, 자주 쓰면 그것도 습관이 되어 힘을 잃는다.\n[우리 판단] 네 줄로 나눈 표와 예, 결론 띠.\n" + SRC)


@D.add
def same(n, N):
    p = "sa"; els = D.chrome(n, N, "이름 맞추기 — 같은 일은 같은 말") + [D.H1(p, "같은 일을 다르게 부르면 다른 일로 압니다")]
    els += mock(p, "견본 — 한 가지 일이 지나가는 네 자리(가상)")
    rows = [("메뉴", "교육 신청", "교육 신청"), ("화면 제목", "과정 접수", "교육 신청"), ("단추", "등록", "신청하기"), ("끝난 뒤 글", "예약이 완료되었습니다", "신청했습니다")]
    els += [T(p, 320, 306, 300, 40, "× 말이 넷", fs=26, color=RED, weight=800, align="center", lh=1.2, anim="fade"), T(p, 640, 306, 300, 40, "○ 말이 하나", fs=26, color=GRN, weight=800, align="center", lh=1.2, step=1, anim="fade")]
    for k, (w, a, b) in enumerate(rows):
        y = 362 + k * 122; dl = round(k * 0.08, 2)
        els += [T(p, 136, y, 170, 92, w, fs=27, color=MUT, weight=800, valign="middle", lh=1.2, anim="fade", delay=dl), T(p, 320, y, 300, 92, a, fs=27, color=RED, weight=800, align="center", valign="middle", fill=PINK, radius=12, pad=8, lh=1.25, anim="fade", delay=dl),
                T(p, 640, y, 300, 92, b + "\u200b" * k, fs=29, color=GRN, weight=900, align="center", valign="middle", fill=MINT, radius=12, pad=8, lh=1.25, step=1, anim="fade", delay=dl)]
    els += panel(p, "메뉴 · 제목 · 단추 · 안내문 · 도움말이 같은 일을 가리킬 때. 교안의 용어와 화면의 용어도 함께.",
                 "글맛을 내려고 비슷한말로 바꿔 쓰기. 부서마다 다른 이름을 그대로 모아 두기.",
                 "이 자료에서 같은 것을 다르게 부른 말을 모두 찾아 묶어 줘. 하나로 정한 말과 바꿀 자리를 표로 보여 줘.")
    els += D.band(p, "낱말 표 한 장이 화면 열 개를 맞춥니다", 3)
    return D.slide("same", els, D.light_bg(n),
        "[말할 내용] 글짓기에서는 같은 말을 피하라고 배우지만, 화면에서는 같은 말을 되풀이하는 것이 친절이다.\n[클릭] 1 하나로 맞춘 말 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「도움」 원문] 같은 페이지 제목 · 버튼 이름을 가리키는 글은 모든 서비스에서 같게 쓴다.\n[사실 — Apple 「Writing」 원문] 자주 쓰는 낱말의 목록을 만들어 두고 보면서 말을 한결같게 쓴다. 여러 단계를 거칠 때는 다음으로 넘기는 단추의 말도 하나로 정한다.\n"
        "[사실 — WCAG 2.5.3 해설 원문] 눈에 보이는 단추 이름과 프로그램이 아는 이름이 같아야 한다. 말로 기기를 부리는 사람은 보이는 이름을 그대로 부르기 때문이다. 등급 A.\n[우리 판단] 견본, 제목 문장, 결론 띠.\n" + SRC)


@D.add
def link(n, N):
    p = "lk"; els = D.chrome(n, N, "안내 1 — 링크 글") + [D.H1(p, "링크에는 ‘여기’ 말고 가는 곳을 씁니다")]
    els += mock(p, "견본 — 공지에서 링크 글만 뽑아 읽으면(가상)")
    a = ["신청서는 <u>여기</u>를 누르세요", "준비물은 <u>더 보기</u>", "문의는 <u>바로 가기</u>"]
    b = ["<u>신청서 내려받기</u> (한글)", "<u>준비물 다섯 가지</u>", "<u>교육 담당자 전화번호</u>"]
    els += [cap(p, 136, 304, 390, "글 속에 숨은 링크", False), cap(p, 550, 304, 390, "가는 곳 이름", True, step=1)]
    for k in range(3):
        y = 356 + k * 84
        els += [T(p, 136, y, 390, 70, a[k], fs=27, color=INK, weight=600, valign="middle", fill=PINK, radius=10, pad=16, lh=1.2, anim="fade", delay=round(k * 0.06, 2)), T(p, 550, y, 390, 70, b[k], fs=27, color="#1F4E9C", weight=800, valign="middle", fill=MINT, radius=10, pad=16, lh=1.2, step=1, anim="fade", delay=round(k * 0.06, 2))]
    els += [S(p, 136, 626, 804, 3, LINE, shape="rect", radius=0, anim="fade"), T(p, 136, 642, 804, 42, "링크만 뽑아 들으면", fs=27, color=NAVY, weight=900, lh=1.2, anim="fade"),
            T(p, 136, 696, 390, 150, "“여기 ·<br>더 보기 ·<br>바로 가기”", fs=30, color=RED, weight=800, lh=1.45, anim="fade"), T(p, 550, 696, 390, 150, "“신청서 내려받기 ·<br>준비물 다섯 가지 ·<br>담당자 전화번호”", fs=30, color=GRN, weight=800, lh=1.45, step=1, anim="fade")]
    els += panel(p, "공지 · 메일 · 안내문의 모든 링크. 파일이면 한글 · PDF 같은 종류를 괄호로 덧붙인다.",
                 "‘여기 · 더 보기 · 클릭’만 쓰기. 다른 곳으로 가는 두 링크에 같은 글을 쓰기. 주소를 길게 그대로 붙이기.",
                 "이 안내문의 링크 글만 뽑아 줘. 읽어서 어디로 가는지 모르는 것은 가는 곳 이름으로 바꾸고, 중요한 낱말을 앞에 둬 줘.")
    els += D.band(p, "앞의 두 낱말에 가는 곳이 들어 있게 씁니다", 3)
    return D.slide("link", els, D.light_bg(n),
        "[말할 내용] 휴대폰에서는 ‘클릭’도 맞지 않는 말이다. 손가락으로 누르기 때문이다.\n[클릭] 1 고친 링크 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「링크」 원문] 링크 글은 목적지를 예측할 수 있게 쓴다. ‘이곳을 클릭하세요’ · ‘더 읽기’ 같은 일반적인 글을 쓰지 않는다(주변 글로 분명히 알 수 있을 때는 예외). 여러 줄로 넘어갈 만큼 길어지는 것은 피한다. 바깥 서비스로 가는 링크는 구분해 준다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문, 2014] 눈의 움직임을 살핀 연구에서 사람들은 링크의 앞 두 낱말을 주로 봤다(영어 화면 기준). 같은 글의 링크는 같은 곳으로 간다고 여긴다. PDF 를 여는 링크면 그렇다고 알린다.\n"
        "[확인 필요] ‘앞 두 낱말’은 영어 글로 살핀 결과다. 우리말에서도 같은지는 확인하지 못했다 — 중요한 낱말을 앞에 두라는 뜻으로만 쓴다.\n[우리 판단] 견본과 결론 띠.\n" + SRC)


@D.add
def notice(n, N):
    p = "nt"; els = D.chrome(n, N, "안내 2 — 문자 · 알림") + [D.H1(p, "알림은 할 일과 날짜를 첫 줄에 씁니다")]
    els += mock(p, "견본 — 교육생에게 보내는 문자(가상)")
    for k, (ok, t, fs) in enumerate([(False, "안녕하십니까. 항상 본교 교육 발전에 협조해 주심에 깊이 감사드립니다. 금번 교육과 관련하여 구비서류 미제출 시 입교가 제한될 수 있사오니 기한 내 제출하여 주시기 바랍니다.", 25), (True, "<b style=\"font-size:32px;color:#E8590C\">1월 8일(금)까지<br>신청서를 내 주세요</b><br><br>내는 곳: 교육 누리집<br>안 내면 입교가 안 됩니다.<br><br>문의: 교육 담당자", 27)]):
        x = 150 + k * 410; o = dict(step=1) if k else {}
        els += [cap(p, x, 306, 370, "인사가 먼저" if not ok else "할 일이 먼저", ok, **o)] + phone(p, x, 356, 370, 490, **o) + [T(p, x + 28, 392, 314, 420, t, fs=fs, color=INK, weight=600, lh=1.45, fill=PALE if not ok else SOFT, radius=16, pad=18, anim="fade", **o)]
    els += panel(p, "휴대폰 문자 · 단톡방 공지 · 앱 알림. 첫 줄만 보인다고 생각하고 쓴다.",
                 "인사로 시작하기. 한 문장에 할 일 둘 넣기. 주민번호 · 계좌 · 건강 정보를 알림에 그대로 적기.",
                 "이 공지를 문자로 줄여 줘. 첫 줄에 언제까지 무엇을, 다음에 어디서 어떻게, 마지막에 문의처. 한 문장에 한 가지만.")
    els += D.band(p, "첫 줄만 읽은 사람도 할 일을 알아야 합니다", 3)
    return D.slide("notice", els, D.light_bg(n),
        "[말할 내용] 왼쪽 문자를 3초만 보여 주고 ‘언제까지 무엇을 하라는 건가요?’라고 묻는다. 날짜가 아예 없다는 것도 짚는다.\n[클릭] 1 고친 문자 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 「모바일 알림」 원문] 지금 무엇을 해야 하는지 한 문장으로 안내한다. 꾸밈 · 감탄 · 홍보 표현을 빼고 ‘핵심 동사 + 목적지’로 쓴다. 주민번호 · 계좌번호 · 인증코드 · 건강정보는 바로 드러내지 않고, 피할 수 없으면 가린다.\n[사실 — Apple 「Writing」 원문] 가장 중요한 내용을 먼저 둔다. 한 가지를 넘으면 화면을 나누는 것을 생각한다.\n"
        "[확인 필요] 잠긴 화면에 몇 글자가 보이는지는 기기와 설정마다 달라 숫자를 싣지 않았다.\n[우리 판단] 예문 · 결론 띠. 감사 인사가 목적인 글에는 이 틀을 쓰지 않는다. 날짜는 가상(2027. 1. 8. 은 금요일).\n" + SRC)


@D.add
def tone(n, N):
    p = "tn"; els = D.chrome(n, N, "안내 3 — 말투") + [D.H1(p, "사람을 탓하는 말은 고치는 말로 바꿉니다")]
    rows = [("탓하는 말", "잘못된 날짜를 입력하셨습니다", "오늘 이후의 날짜를 골라 주세요"), ("막기만 하는 말", "권한이 없습니다", "관리자만 볼 수 있습니다. 관리자로 들어가기"),
            ("놀라는 말", "앗! 문제가 생겼어요", "저장하지 못했습니다. 쓴 내용은 남아 있습니다"), ("기계의 말", "오류 코드 E-1042", "인터넷이 끊겼습니다. 연결한 뒤 다시 저장해 주세요")]
    els += [T(p, 440, 240, 560, 40, "× 이렇게 쓰면", fs=26, color=RED, weight=800, lh=1.2, anim="fade"), T(p, 1080, 240, 700, 40, "○ 이렇게 바꾼다", fs=26, color=GRN, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (t, a, b) in enumerate(rows):
        y = 288 + k * 148; dl = round(k * 0.08, 2)
        els += [T(p, 110, y, 300, 134, t, fs=31, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=14, pad=8, lh=1.2, anim="fade", delay=dl, rk=k * 3 + 1),
                T(p, 430, y, 590, 134, a, fs=30, color=INK, weight=700, valign="middle", fill=PINK, radius=14, pad=24, lh=1.35, anim="fade", delay=dl, rk=k * 3 + 2), T(p, 1016, y, 60, 134, "→", rd=0, fs=36, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl),
                T(p, 1080, y, 730, 134, b, fs=30, color=INK, weight=800, valign="middle", fill=MINT, radius=14, pad=24, lh=1.35, step=1, anim="rise", dur=0.45, delay=dl, rk=k * 3 + 3)]
    els += last(D.band(p, "무엇이 안 됐는지보다 무엇을 하면 되는지가 먼저입니다", 2))
    return D.slide("tone", els, D.light_bg(n),
        "[말할 내용] 왼쪽 글을 소리 내어 사람에게 말하듯 읽어 보게 한다. 면전에서 못 할 말이면 화면에도 쓰지 않는다.\n[클릭] 1 바꾼 말, 2 결론 띠.\n[언제 쓰나] 일이 뜻대로 안 됐을 때 나오는 모든 글. [피할 때] 심각한 일을 가볍게 농담으로 넘기기, 원인을 모르면서 아는 척 쓰기.\n[Claude 에게 시킬 말] 이 화면의 오류 · 경고 글을 모두 뽑아, 탓하거나 막기만 하는 말을 ‘무엇을 하면 되는지’로 바꿔 줘. 원인을 모르면 지어내지 말고 모른다고 표시해 줘.\n"
        "[사실 — Apple 「Writing」 원문] 탓하지 않고 고치는 방법을 분명히 쓴다. ‘앗 · 이런’ 같은 감탄사는 대개 필요 없고 진심이 없어 보일 수 있다. ‘우리(we)’는 누구인지 불분명하니 오류 글에 쓰지 않는다.\n"
        "[제3자 의견 — 닐슨 노먼 그룹 원문, 2023] 사람이 읽는 말로 쓰고, 오류 코드는 감추거나 줄인다. 무엇이 문제인지 짚고 고칠 방법을 준다. 사용자를 탓하는 말을 쓰지 않는다. 자주 보게 될 글이면 농담도 피한다.\n"
        "[함께 볼 것] 오류를 언제 · 어디에 띄울지는 027, 실패 화면의 구성은 025.\n[우리 판단] 네 갈래 이름과 예문. 견본의 오류 코드는 가상.\n" + SRC)


@D.add
def easy(n, N):
    p = "ez"; els = D.chrome(n, N, "안내 4 — 쉬운 말") + [D.H1(p, "알기 쉬운 말은 취향이 아니라 법에 있는 기준입니다")]
    els += [D.card(p, 110, 240, 640, 630, anim="rise", dur=0.5, stroke=ORG, sw=3), D.tag(p, 138, 266, 170, "지금 법", fill=ORG, anim="fade"), T(p, 138, 324, 590, 60, "국어기본법 제14조", fs=40, color=NAVY, weight=900, lh=1.2, anim="fade"),
            T(p, 138, 400, 590, 190, "공공기관등은 공문서등을<br><b>일반 국민이 알기 쉬운 용어와 문장</b>으로 써야 한다. <span style=\"color:#5B6880\">(간추림)</span>", fs=30, color=INK, weight=600, lh=1.55, anim="fade"),
            S(p, 138, 604, 584, 3, LINE, shape="rect", radius=0, step=2, anim="wipe"), T(p, 138, 622, 590, 46, "다만, 쉬움보다 정확함이 먼저인 말", fs=28, color=ORG, weight=900, lh=1.2, step=2, anim="fade"),
            T(p, 138, 676, 590, 180, "법 · 돈 · 안전 용어는 바꾸지 않고<br><b>처음 나올 때 풀이를 붙인다.</b><br>예: 긴급구조통제단(재난 때 구조를<br>총괄하는 조직)", fs=27, color=INK, weight=600, lh=1.5, step=2, anim="fade")]
    W = [("금일 · 익일", "오늘 · 다음 날"), ("구비서류", "준비할 서류"), ("미제출 시", "내지 않으면"), ("기한 경과 후", "기한이 지나면"), ("필히 지참", "꼭 가져오세요"), ("유선 문의", "전화로 물어보세요"), ("상기 장소", "위에 적은 곳")]
    els += [T(p, 800, 240, 420, 40, "이런 말을", fs=26, color=RED, weight=800, lh=1.2, step=1, anim="fade"), T(p, 1320, 240, 480, 40, "이렇게", fs=26, color=GRN, weight=800, lh=1.2, step=1, anim="fade")]
    for k, (a, b) in enumerate(W):
        y = 288 + k * 84; dl = round(k * 0.05, 2)
        els += [T(p, 790, y, 440, 72, a, fs=30, color=MUT, weight=700, valign="middle", fill=PINK, radius=10, pad=22, lh=1.1, step=1, anim="fade", delay=dl, rk=k + 1), T(p, 1236, y, 68, 72, "→", rd=0, fs=32, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=dl), T(p, 1310, y, 500, 72, b, fs=32, color=GRN, weight=900, valign="middle", fill=MINT, radius=10, pad=22, lh=1.1, step=1, anim="fade", delay=dl, rk=k + 1)]
    els += last(D.band(p, "전화로 물어 올 만한 말은 미리 풀어 씁니다", 3))
    return D.slide("easy", els, D.light_bg(n),
        "[말할 내용] 문의 전화가 자주 오는 문장이 어디인지 떠올리게 한다. 그 문장이 가장 먼저 고칠 곳이다.\n[클릭] 1 낱말 일곱 쌍, 2 바꾸지 않을 말, 3 결론 띠.\n[언제 쓰나] 교육생 안내 · 공지 · 신청 화면. [피할 때] 결재 문서의 법정 용어를 마음대로 바꾸기.\n[Claude 에게 시킬 말] 이 안내문에서 교육생이 되물을 만한 낱말을 찾아 쉬운 말로 바꿔 줘. 법령 용어는 그대로 두고 괄호로 풀이를 붙여 줘. 바꾼 곳은 표로 보여 줘.\n"
        "[사실 — 국어기본법 제14조 제1항, 시행 2026. 10. 29. 기준 · 국가법령정보센터 자료] 공공기관등은 공문서등을 일반 국민이 알기 쉬운 용어와 문장으로 써야 하며, 어문규범에 맞추어 한글로 작성하여야 한다(괄호 안 한자 · 외국 글자는 대통령령으로 정하는 경우). 화면에는 앞부분만 간추려 실었다.\n"
        "[확인 필요] 문자 · 앱 화면의 단추 글이 이 조의 ‘공문서등’에 드는지는 확인하지 못했다. 여기서는 기준으로 삼자는 뜻이다.\n[확인 필요] 「행정업무의 운영 및 혁신에 관한 규정」의 문서 작성 조항은 자료 서버가 응답하지 않아 읽지 못했다 — 화면에 싣지 않았다.\n"
        "[검색 요약 — 원문 못 읽음] 토스증권이 ‘미수거래’를 ‘외상’으로 바꿔 썼다가 금융감독원 조치를 받고 되돌렸다는 글이 있다(ditoday.com). 쉬운 말이 위험을 가릴 수 있다는 보기로만 쓴다.\n[우리 판단] 일곱 쌍은 우리가 고른 것이다. 국립국어원의 다듬은 말 목록과 맞춰 보지는 못했다(누리집이 안 열림). ‘긴급구조통제단’ 풀이도 우리말로 쉽게 쓴 것이며 법의 정의가 아니다.\n" + SRC)


@D.add
def whole(n, N):
    p = "wl"; els = D.chrome(n, N, "한 화면 통째로 고치기") + [D.H1(p, "말만 바꿔도 다른 화면이 됩니다")]
    A = ["과정 접수", "구비서류를 첨부하여 접수하여 주시기 바랍니다.", "파일", "여기를 참조", "확인"]
    B = ["교육 신청", "1월 8일(금)까지 신청서를 올려 주세요.", "신청서 고르기", "신청서 양식 내려받기 (한글)", "신청하기"]
    for k, (V, ok) in enumerate([(A, False), (B, True)]):
        x = 110 + k * 870; o = dict(step=1) if k else {}; c = GRN if ok else GRY
        els += [D.card(p, x, 240, 830, 630, anim="rise", dur=0.5, **dict(o, stroke=c, sw=3)), D.tag(p, x + 28, 262, 130, "고친 뒤" if ok else "고치기 전", fill=GRN if ok else MUT, anim="fade", **o),
                T(p, x + 110, 320, 690, 60, V[0], fs=42, color=NAVY, weight=900, lh=1.2, anim="fade", **o), T(p, x + 110, 392, 690, 86, V[1], fs=29, color=INK, weight=600, lh=1.45, anim="fade", **o),
                S(p, x + 110, 494, 670, 84, WHITE, radius=10, stroke=LINE, sw=2, anim="fade", **o), T(p, x + 134, 494, 360, 84, "고른 파일이 없습니다" + ("\u200b" if ok else ""), rd=0, fs=26, color=MUT, weight=500, valign="middle", lh=1.0, anim="fade", **o), btn(p, x + 530, 506, 236, V[2], f=NAVY if ok else GRY2, c=WHITE if ok else MUT, h=60, rd=1, **o),
                T(p, x + 110, 600, 690, 50, "<u>" + V[3] + "</u>", fs=28, color="#1F4E9C", weight=700, lh=1.2, anim="fade", **o), btn(p, x + 110, 700, 670, V[4], f=ORG if ok else GRY, c=WHITE, h=88, fs=34, rd=1, **o)]
        if ok:
            for j, y in enumerate([326, 400, 600, 720]): els.append(num(p, x + 36, y, j + 1, step=2, delay=round(j * 0.12, 2)))
    els += last(D.band(p, "① 같은 이름  ② 날짜와 할 일  ③ 가는 곳  ④ 하는 일 — 배치는 그대로입니다", 3))
    return D.slide("whole", els, D.light_bg(n),
        "[말할 내용] 앞에서 본 기준을 한 화면에 모았다. 왼쪽에서 고칠 곳을 먼저 찾게 하고, 오른쪽을 연다.\n[클릭] 1 고친 화면, 2 번호 넷, 3 결론 띠.\n[짚을 것] ① 메뉴와 같은 이름 ‘교육 신청’ ② 언제까지 무엇을 ③ 링크에 가는 곳과 파일 종류 ④ 단추에 하는 일. 파일 단추도 ‘신청서 고르기’로 바뀌었다.\n"
        "[언제 쓰나] 고치기 전과 뒤를 나란히 놓고 결재 · 협의할 때. [Claude 에게 시킬 말] 이 화면에서 글만 고쳐 줘. 색 · 배치 · 크기는 그대로 두고, 고친 곳에 번호를 붙여 까닭을 한 줄씩 적어 줘.\n[우리 판단] 견본은 모두 가상이고 고친 문장은 새로 쓴 것이다. 자리와 크기는 그대로이고, 눈에 띄라고 단추 색만 달리 칠했다.\n" + SRC)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "안내문은 바로, 앱의 확인 창은 점검 거리입니다")]
    cols = [("안내문 · 단톡방", [("첫 줄에 날짜와 할 일", "인사는 한 줄로 줄이거나 뒤로 보낸다"), ("링크는 파일 이름으로", "‘여기’ 대신 ‘신청서 내려받기(한글)’"), ("소리 내어 한 번 읽기", "막히는 곳이 고칠 곳이다")], ORG),
            ("교안 · 강의 화면", [("교재와 같은 낱말", "교안 · 활동지 · 화면이 한 이름을 쓴다"), ("실습 지시는 동사로", "‘안전 확인’보다 ‘주위를 살핀다’"), ("질문 장에 답을 흘리지 않기", "단추 · 꼬리표에 답이 비치는지 본다")], NAVY),
            ("TAESTEP 앱", [("이미 되는 것", "문서 화면은 [완전히 지우기]처럼 하는 일을 단추에 쓴다"), ("이미 되는 것\u200b", "교안 지우기 창은 무엇이 남고 사라지는지 적어 둔다"), ("점검 거리", "다른 화면의 확인 창은 브라우저 창이라 단추 이름을 바꿀 수 없다")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), T(p, x, 240, 553, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, fill=col, radius=18, pad=24, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=ORG if t == "점검 거리" else NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "오늘 보낼 공지 한 통의 첫 줄부터 바꿉니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 앱을 고치자는 이야기가 아니라, 오늘 보낼 글부터 바꾸자는 이야기다.\n[클릭] 1 안내문, 2 교안, 3 TAESTEP, 4 결론 띠.\n"
        "[확인한 것 — 저장소 코드, 2026-12-27] taestep/doc.html 의 지우기는 직접 만든 창을 쓰고 단추에 ‘완전히 지우기’라고 적혀 있다. taestep/ts/home.js 의 교안 지우기 창은 지워지는 것 · 남는 것 · 되살리는 길을 적는다. 브라우저가 띄우는 확인 창(confirm)은 여러 화면의 코드에 36번 나온다 — 이 창의 단추 이름은 브라우저가 정해 우리가 바꿀 수 없다.\n"
        "[확인 필요] 그 창들이 실제로 어떻게 보이는지 기기마다 띄워 보지는 않았다. 앱은 바꾸지 않았다 — 고칠지는 사용자가 정한다.\n[우리 판단] 세 칸의 내용과 결론 띠.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "읽는 사람을 멈추게 하는 여섯은 뺍니다")]
    xs = [("‘정말 하시겠습니까?’만 묻기", "무엇인지 없어 그냥 누른다", "대상과 결과 적기"), ("[예] [아니오] 두 단추", "물음을 다시 읽어야 한다", "하는 일 이름으로"), ("모든 일에 확인 창", "중요한 창도 안 읽게 된다", "되돌리기로 바꾸기"),
          ("재치 있는 단추 이름", "처음 온 사람은 뜻을 모른다", "흔한 동사로"), ("같은 일을 다른 말로", "다른 일인 줄 안다", "낱말 표에 맞추기"), ("거절을 부끄럽게 만들기", "‘아니요, 손해 볼게요’ 같은 말", "[받지 않기]로 담담하게")]
    for k, (bad, why_, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", rd=0, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 450, 56, bad, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why_, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "멋진 말보다 다 아는 말이 이깁니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 여섯째는 광고 창에서 흔히 본다. 거절하는 단추에 부끄러운 말을 적어 누르기 어렵게 만드는 방식이다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n"
        "[사실 — KRDS 「확인」 · 「버튼」 원문] 중요도 낮은 행동에 되풀이해 묻지 않는다. 버튼 이름은 구체적으로.\n[제3자 의견 — 닐슨 노먼 그룹 원문] 예 · 아니오 대신 일어날 일을 쓴다. 날마다 하는 일에는 확인 창을 쓰지 않는다.\n[우리는 쓰지 않음] 거절을 부끄럽게 만드는 단추 글 — 이번에 읽은 원문에서 가져온 것이 아니라 우리 판단이다. 공공 교육 안내에는 맞지 않는다.\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "‘문구 다듬어 줘’보다 무엇을 볼지 말해 줍니다")]
    cs = [("글만 뽑기", "이 화면의 글을 단추 · 제목 · 안내 · 오류 · 링크로 나눠 표로 뽑아 줘. 같은 것을 다르게 부른 말에는 표시를 해 줘."),
          ("확인 창", "확인 창마다 되돌릴 수 있는지 적고, 되돌릴 수 있으면 창을 없애고 [되돌리기]로 바꿔 줘. 남는 창에는 대상 · 수 · 결과를 넣어 줘."),
          ("공지 줄이기", "이 공지를 첫 줄에 날짜와 할 일이 오게 다시 써 줘. 없는 날짜 · 장소는 지어내지 말고 ‘확인 필요’로 남겨 줘."),
          ("점검", "고친 글의 앞뒤를 표로 보여 주고, 뜻이 달라졌을 수 있는 곳을 따로 표시해 줘. 법령 용어는 바꾸지 말아 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "고친 글은 그 일을 모르는 사람에게 한 번 읽힙니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 넷째가 중요하다. 쉽게 고치다가 뜻이 바뀌는 일이 가장 위험하다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 알림의 세기 024, 빈 화면 · 실패 025, 입력 오류 027, 단추 모양 030, 그림 설명 글 032.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "기준은 원문에서, 고친 문장은 우리가 썼습니다")]
    rows = [("법 · 공공 기준", "국어기본법 제14조(국가법령정보센터 자료)<br>KRDS 한국 디자인 시스템 — 확인 · 모바일 알림 · 도움 · 버튼 · 링크", NAVY),
            ("안내서 · 연구", "Apple 안내서 — Writing · Alerts / W3C 해설 2.5.3(보이는 이름 = 속 이름)<br>닐슨 노먼 그룹 — 확인 창 · 확인과 취소 · 오류 글 · 링크 글", NAVY),
            ("원문 못 읽음", "국립국어원 쉬운 공공언어 · 토스 문구 안내 · 구글 머티리얼 글쓰기<br>원문을 볼 수 없어 기준으로 쓰지 않음", "#7C8AA3"),
            ("우리 판단", "세 자리로 나눈 틀 · 견본과 고친 문장 전부 · 쉬운 말 일곱 쌍 · 지시문<br>견본 속 이름 · 날짜 · 인원은 가상", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 230, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 390, y + 14, 1400, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 27. — 실제 사용자에게 읽혀 견준 결과는 아닙니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/global/global_11.html(확인) · global_12.html(모바일 알림) · global_02.html(도움) / component/component_05_02.html(버튼) · component_05_01.html(링크) / developer.apple.com/design/human-interface-guidelines/writing · alerts / nngroup.com/articles/confirmation-dialog · ok-cancel-or-cancel-ok · error-message-guidelines · writing-links / w3.org/WAI/WCAG22/Understanding/label-in-name.html / law.go.kr 국어기본법 제14조.\n"
        "[원문 못 읽음] korean.go.kr · toss.tech · developers-apps-in-toss.toss.im 은 네트워크 설정으로 안 열림. m3.material.io 는 본문이 비어 나옴. 「행정업무의 운영 및 혁신에 관한 규정」은 자료 서버 응답 없음.\n[읽는 법] 닐슨 노먼 그룹의 글은 연구 회사의 의견이라 ‘제3자 의견’으로 나눴다. 영어 화면을 두고 쓴 글이라 우리말에 그대로 맞지 않을 수 있다.\n[다음에 볼 것] 국립국어원 자료가 열리면 쉬운 말 짝 보강, 처음 쓰는 사람을 위한 안내(U9), 강의 화면의 퀴즈 · 손들기(U10).\n" + SCOPE)


if __name__ == "__main__":
    D.save()
