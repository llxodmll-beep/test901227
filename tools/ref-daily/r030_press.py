#!/usr/bin/env python3
# 레퍼런스 030 · 누르는 곳의 반응 — 2026-12-27 (UI · UX 레퍼런스 교안 7회차 · 갈래 U5 작은 반응)
# 원문 읽음(2026-12-27): KRDS 버튼 · 토글 · 툴팁 / Apple HIG Buttons · Toggles · Feedback · Drag and drop · Accessibility / Android 개발자 문서 접근성 · Switch.
# 검색 요약만: 닐슨 노먼 그룹(단추 상태 · 토글 · 확인 창 · 응답 시간) · W3C WCAG 2.2(2.5.7 · 2.5.8) — 누리집이 이 환경에서 열리지 않음.
# 겹침 대조: 012 는 상태 다섯의 이름만, 019 는 44px 한 줄, 027 은 제출 단추, 024 는 알림. 여기서는 누르기 전 → 순간 → 뒤의 반응을 한 줄로 잇는다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("030", "레퍼런스 030 · 누르는 곳의 반응 — 단추 · 스위치 · 끌어 놓기가 답하는 법",
         "눌러도 되는 곳으로 보이고, 누르는 순간 답하고, 누른 뒤 무엇이 바뀌었는지 알려 주는 기준", "레퍼런스 030 · 누르는 곳의 반응")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; RED = "#B23A2E"; GRN = "#1E6B4A"; PINK = "#FBECEA"; SOFT = "#FFF3EA"
SRC = "[출처] 원문 읽음(2026-12-27): KRDS(krds.go.kr) 버튼 · 토글 · 툴팁 / Apple Human Interface Guidelines 「Buttons」 「Toggles」 「Feedback」 「Drag and drop」 「Accessibility」 / Android 개발자 문서(접근성 · Switch)."
SUM = "[검색 요약 — 원문 못 읽음] 닐슨 노먼 그룹(단추 상태 · 토글 스위치 · 확인 창 · 응답 시간), W3C WCAG 2.2(2.5.7 끌기 · 2.5.8 누르는 크기). 누리집이 이 환경에서 열리지 않았다."
SCOPE = "[확인 범위] 견본은 모두 도형으로 그린 그림이라 실제로 눌리지 않는다. 「시킬 말」 · 우리 자료 풀이는 새로 만든 것(우리 판단). 실제 휴대전화에서 본 것이 아니다."


def bars(p, x, y, w, n, gap=34, h=14, c=GRY2, **kw):
    ws = [1.0, 0.86, 0.94, 0.62, 0.9, 0.7, 0.8]
    return [S(p, x, y + i * gap, round(w * ws[i % 7]), h, c, shape="rect", radius=7, **kw) for i in range(n)]


_PN = [0]


def panel(p, when, avoid, say):
    # 휴대폰 세로 「읽기 보기」는 여러 장의 같은 자리 같은 글을 빼 버린다 → 꼬리표에 폭 없는 글자를 장마다 다르게 붙여 「피할 때」가 빠지지 않게 한다
    _PN[0] += 1; z = "\u200b" * _PN[0]
    x = 1000
    return [D.card(p, x, 240, 810, 630, step=1, anim="rise", dur=0.5),
            D.tag(p, x + 24, 262, 170, "언제 쓰나" + z, fill=NAVY, step=1, anim="fade", delay=0.1),
            T(p, x + 24, 312, 762, 124, when, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.15),
            D.tag(p, x + 24, 446, 150, "피할 때" + z, fill=RED, step=1, anim="fade", delay=0.2),
            T(p, x + 24, 496, 762, 124, avoid, fs=26, color=INK, weight=600, lh=1.45, step=1, anim="fade", delay=0.25),
            D.tag(p, x + 24, 630, 290, "Claude 에게 시킬 말" + z, fill=ORG, step=2, anim="fade"),
            D.code(p, x + 24, 680, 762, 172, say, fs=24, step=2, anim="rise", dur=0.5, delay=0.1)]


def mock(p, label):
    return [D.card(p, 110, 240, 860, 630, anim="fade", dur=0.4),
            T(p, 136, 256, 800, 40, label, fs=24, color=MUT, weight=700, anim="fade")]


def cap(p, x, y, w, txt, ok=None, **kw):
    """견본 위 설명 — ok True = 좋은 예, False = 나쁜 예"""
    c = NAVY if ok is None else ("#1E6B4A" if ok else RED); pre = "" if ok is None else ("○ " if ok else "× ")
    o = dict(anim="fade"); o.update(kw)
    return T(p, x, y, w, 40, pre + txt, fs=24, color=c, weight=800, align="center", lh=1.2, **o)




def ob(p, x, y, w, t, kind="fill", h=60, c=NAVY, fs=25, **kw):
    """단추 견본 — fill 채움 · line 테두리 · text 글자만 · off 못 누름"""
    o = dict(anim="fade", rd=0); o.update(kw); els = []
    if kind == "line": els.append(S(p, x, y, w, h, WHITE, radius=10, stroke=c, sw=3, **o))
    f = {"fill": c, "off": "#E6EAF1"}.get(kind)
    els.append(T(p, x, y, w, h, t, fs=fs, color=WHITE if kind == "fill" else ("#5B6880" if kind == "off" else c), weight=800, align="center", valign="middle", radius=10, pad=0, lh=1.0, **(dict(fill=f) if f else {}), **o))
    return els


def sw(p, x, y, on, **kw):
    """스위치 견본 — 켜짐은 색 + 자리 + 표시"""
    o = dict(anim="fade", rd=0); o.update(kw)
    return [S(p, x, y, 92, 48, NAVY if on else WHITE, radius=24, stroke=NAVY if on else MUT, sw=3, **o),
            T(p, x + (49 if on else 7), y + 6, 36, 36, "✓" if on else "", fs=24, color=NAVY, weight=900, align="center", valign="middle", fill=WHITE if on else MUT, radius=18, pad=0, lh=1.0, **o)]


def hand(p, x, y, **kw):
    """누르는 손끝 — 동그라미 두 겹"""
    o = dict(anim="pop", dur=0.35); o.update(kw)
    return [S(p, x - 34, y - 34, 68, 68, "#FFD9BF", shape="ellipse", radius=0, **o), S(p, x - 16, y - 16, 32, 32, ORG, shape="ellipse", radius=0, **o)]


def ic(p, x, y, kind, s=1.0, **kw):
    """작은 그림 — 표 · 세모 · 위아래 · 녹화를 도형으로 그린다(중심 x, y)"""
    o = dict(anim="fade"); o.update(kw); R = lambda v: round(v * s)
    if kind == "grid": return [S(p, x + R(dx), y + R(dy), R(20), R(20), NAVY, shape="rect", radius=2, **o) for dx in (-23, 3) for dy in (-23, 3)]
    if kind == "rec": return [S(p, x - R(24), y - R(24), R(48), R(48), WHITE, shape="ellipse", radius=0, stroke=NAVY, sw=4, **o), S(p, x - R(11), y - R(11), R(22), R(22), NAVY, shape="ellipse", radius=0, **o)]
    if kind == "tri": return [S(p, x - R(24), y - R(22), R(48), R(44), NAVY, shape="triangle", radius=0, **o)]
    return [S(p, x + R(-22), y + R(-16), R(44), R(6), NAVY, shape="rect", radius=2, **o), S(p, x + R(-22), y + R(-2), R(30), R(6), NAVY, shape="rect", radius=2, **o), S(p, x + R(-22), y + R(12), R(16), R(6), NAVY, shape="rect", radius=2, **o)]


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1000, 44, "레퍼런스 · 030 · UI · UX · 2026. 12. 27.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 860, 380, "누르면<br>바로<br>답합니다", fs=96, color=WHITE, weight=900, lh=1.2, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 650, 860, 100, "누르는 곳의 반응 —<br>단추 · 스위치 · 끌어 놓기가 답하는 법", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, (h, t, f, c, fc) in enumerate([("누르기 전", "저장", ORG, WHITE, None), ("누르는 순간", "저장", "#A84208", WHITE, None), ("누른 뒤", "✓ 저장됨", WHITE, NAVY, None)]):
        y = 250 + k * 190; dl = round(0.6 + k * 0.3, 2); d = 8 if k == 1 else 0
        els += [T(p, 1060, y, 260, 110, h, fs=30, color="#C9D3E3", weight=700, valign="middle", lh=1.2, anim="fade", delay=dl),
                T(p, 1340 + d, y + d, 440 - 2 * d, 110 - 2 * d, t, fs=40, color=c, weight=900, align="center", valign="middle", fill=f, radius=16, pad=0, lh=1.0, anim="rise", dur=0.5, delay=dl)]
    els += hand(p, 1700, 545, delay=1.5) + [T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 · 보고 · 화면 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] UI · UX 레퍼런스 7회차. 갈래 U5 「작은 반응」 첫 회. 단추를 눌렀는데 아무 일도 없어 보여 두 번 · 세 번 누르는 일을 줄이는 법이다.\n[앞 회차와 다른 점] 012 는 상태의 이름만, 024 는 잠깐 뜨는 알림, 025 는 긴 기다림, 027 은 제출 단추를 다뤘다. 여기서는 누르는 그 자리의 반응만 본다.\n"
        + SRC + "\n" + SUM + "\n" + SCOPE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약 — 누름 하나에 답은 세 번") + [D.H1(p, "누르기 전 · 순간 · 뒤에 한 번씩 답합니다")]
    cols = [("누르기 전", "보인다", "눌러도 되는 곳인가", ["가장 중요한 것 하나만 진하게", "이름은 하는 일로", "손끝만큼 넉넉하게"], NAVY),
            ("누르는 순간", "움찔한다", "내 손을 알아챘나", ["눌린 모습을 따로", "상태마다 다르게", "늦으면 그 자리에서 표시"], ORG),
            ("누른 뒤", "바뀐다", "무엇이 달라졌나", ["스위치는 바로 적용", "실수는 되돌리기로", "끌기 말고 다른 길도"], NAVY)]
    for k, (t, key, d, li, c) in enumerate(cols):
        x = 110 + k * 573; dl = round(k * 0.12, 2)
        els += [D.card(p, x, 240, 553, 630, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if c == ORG else {})),
                D.tag(p, x + 28, 266, 200, t, fill=c, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 326, 497, 90, key, fs=60, color=c, weight=900, lh=1.2, step=1, anim="fade", delay=dl + 0.1),
                T(p, x + 28, 424, 497, 50, d, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=dl + 0.15)]
        for j, s in enumerate(li):
            els += [T(p, x + 28, 512 + j * 108, 52, 52, str(j + 1), fs=26, color=c, weight=900, align="center", valign="middle", fill=PALE, radius=26, pad=0, lh=1.0, step=2, anim="pop", dur=0.35, delay=round(dl + j * 0.06, 2)),
                    T(p, x + 96, 512 + j * 108, 440, 52, s, fs=28, color=INK, weight=700, valign="middle", lh=1.25, step=2, anim="fade", delay=round(dl + j * 0.06, 2))]
    els += D.band(p, "답이 없으면 사람은 한 번 더 누릅니다", 3)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 엘리베이터 단추를 떠올리게 한다. 불이 안 들어오면 또 누른다.\n[클릭] 1 세 때, 2 기준 셋씩, 3 결론 띠.\n"
        "[사실 — Apple Buttons 원문] 직접 만든 단추에는 눌린 모습을 꼭 넣는다. 없으면 반응이 없는 것 같아 입력이 됐는지 의심하게 된다.\n[사실 — KRDS 버튼 원문] 반응이 느리거나 손떨림이 있으면 단추를 두 번 이상 누를 수 있다.\n[우리 판단] 세 때로 나눈 틀, 엘리베이터 비유, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def weight(n, N):
    p = "wg"; els = D.chrome(n, N, "누르기 전 1 — 세기") + [D.H1(p, "진한 단추는 한 화면에 하나만 둡니다")]
    els += mock(p, "견본 — 교육 신청 확인 화면(가상)")
    els.append(cap(p, 140, 306, 800, "셋 다 진하다 — 어디를 눌러야 하나", False))
    els += [S(p, 170, 356, 740, 180, "#F6F8FC", radius=14, anim="fade")] + bars(p, 200, 380, 600, 2, anim="fade")
    for k, t in enumerate(["목록 보기", "임시 저장", "신청하기"]): els += ob(p, 200 + k * 232, 456, 216, t)
    els.append(cap(p, 140, 566, 800, "세기가 셋 — 할 일이 하나로 보인다", True, step=1))
    els += [S(p, 170, 616, 740, 220, "#F6F8FC", radius=14, step=1, anim="fade")] + bars(p, 200, 640, 600, 2, step=1)
    for k, (t, kd, lb) in enumerate([("목록 보기", "text", "글자만"), ("임시 저장", "line", "테두리"), ("신청하기", "fill", "채움")]):
        els += ob(p, 200 + k * 232, 716, 216, t, kd, c=ORG if kd == "fill" else NAVY, step=1, delay=round(0.1 + k * 0.1, 2)) + [T(p, 200 + k * 232, 784, 216, 40, lb, rd=0, fs=24, color=MUT, weight=700, align="center", lh=1.2, step=1, anim="fade", delay=round(0.1 + k * 0.1, 2))]
    els += panel(p, "단추가 둘 이상 나란히 있는 모든 곳. 채움 → 테두리 → 글자만 차례로 약해진다. 크기는 셋 다 같게 둔다.",
                 "크기로 강조하기. 진한 단추 둘 이상. [목록 보기]처럼 다른 화면으로 가는 것을 진하게 두기.",
                 "한 화면에 채운 단추는 하나만, 나머지는 테두리와 글자만으로. 단추 크기는 모두 같게 해 줘.")
    els += D.band(p, "다 강조하면 고르는 일이 보는 사람 몫이 됩니다", 3)
    return D.slide("weight", els, D.light_bg(n),
        "[말할 내용] 위 견본에서 어디를 누를지 물어본 뒤 아래를 띄운다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 버튼 원문] 가장 강한 채운 단추는 한 페이지에 한 번만. 윤곽선은 중간, 텍스트 단추가 가장 약하다. 단추 묶음은 크기를 같게 하고 강조는 크기가 아닌 다른 모양으로 한다. 세로로 놓을 때는 중요한 것을 위에.\n"
        "[사실 — Apple Buttons 원문] 눈에 띄는 단추는 한 화면에 한두 개까지. 크기가 아니라 모양으로 구분한다.\n[갈리는 점] 개수는 KRDS 1개, Apple 1~2개 — 공공 기준인 KRDS 를 따랐다.\n[사실 — KRDS] 완전히 다른 화면으로 옮길 때는 단추가 아니라 링크를 쓴다.\n[우리 판단] 견본, 결론 띠.\n[덧붙임] 012 17장에는 이름만 한 줄로 있다.\n" + SRC)


@D.add
def label(n, N):
    p = "lb"; els = D.chrome(n, N, "누르기 전 2 — 이름") + [D.H1(p, "그림만 있는 단추에는 이름을 붙입니다")]
    els += mock(p, "견본 — 자료실의 단추 줄(가상)")
    els.append(cap(p, 140, 306, 800, "그림뿐 — 네모와 세모가 무슨 뜻일까", False))
    for k, s in enumerate(["grid", "tri", "sort", "rec"]): els += [S(p, 230 + k * 160, 360, 120, 120, WHITE, radius=14, stroke=GRY, sw=3, anim="fade")] + ic(p, 290 + k * 160, 420, s)
    els.append(cap(p, 140, 520, 800, "그림 + 하는 일", True, step=1))
    for k, (s, t) in enumerate([("grid", "표로 보기"), ("sort", "순서 바꾸기"), ("rec", "녹화 시작")]):
        x = 140 + k * 272
        els += [S(p, x, 570, 256, 84, WHITE, radius=12, stroke=NAVY, sw=3, step=1, anim="fade", delay=round(k * 0.1, 2)), T(p, x + 66, 570, 184, 84, t, fs=27, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=round(k * 0.1, 2))] + ic(p, x + 38, 612, s, 0.72, step=1, delay=round(k * 0.1, 2))
    els += [T(p, 140, 690, 800, 44, "이름은 하는 일로 — 누르기 전에 결과가 보이게", fs=26, color=NAVY, weight=800, align="center", lh=1.2, step=1, anim="fade", delay=0.3)]
    for k, (a, b) in enumerate([("확인", "신청하기"), ("예", "교안 지우기")]):
        x = 140 + k * 412
        els += ob(p, x, 760, 120, a, "off", step=1, delay=0.35) + [L(p, x + 134, 760, 50, 0, stroke=ORG, sw=5, step=1, anim="wipe", dur=0.3, delay=0.4)] + ob(p, x + 198, 760, 190, b, step=1, delay=0.45)
    els += panel(p, "거의 모든 단추. 그림만 두어도 되는 것은 닫기 × · 찾기 · 설정처럼 누구나 아는 몇 가지뿐이다.",
                 "올려 봐야 뜨는 설명(툴팁)에 꼭 알아야 할 말을 넣기 — 손가락으로 쓰는 휴대폰에서는 뜨지 않는다.",
                 "단추에는 그림과 함께 하는 일을 동사로 적어 줘. 그림만 둘 때는 툴팁과 읽어 주는 이름을 함께 넣어 줘.")
    els += D.band(p, "[확인]보다 [신청하기]가 실수를 줄입니다", 3)
    return D.slide("label", els, D.light_bg(n),
        "[말할 내용] 위 그림 넷의 뜻을 물어본다. 만든 사람만 안다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — KRDS 버튼 원문] 이름은 실행되는 기능을 예측할 수 있게 동사형으로(완료 · 닫기 · 취소 · 추가 · 삭제 같은 흔한 말은 예외). 그림만 있는 단추는 설정 · 닫기 · 공감처럼 대부분이 아는 것이 아니면 쓰지 않는 것이 좋다.\n"
        "[사실 — KRDS 툴팁 원문] 그림만 있는 단추에는 툴팁을 반드시 제공한다. 꼭 확인할 정보를 툴팁에만 두지 않는다. 툴팁은 150자 안팎. 터치 화면에서는 툴팁을 쓰기 어렵다.\n[사실 — Apple Buttons 원문] 짧은 글이 그림보다 분명하면 글을 쓰고, 동사로 시작하는 것을 고려한다.\n"
        "[우리 판단] 견본, 결론 띠 — ‘실수를 줄인다’를 잰 시험은 찾지 못했다.\n" + SRC)


@D.add
def size(n, N):
    p = "sz"; els = D.chrome(n, N, "누르기 전 3 — 자리") + [D.H1(p, "보이는 크기보다 눌리는 자리를 넓힙니다")]
    els += mock(p, "견본 — 색 네모가 실제로 눌리는 자리")
    els.append(cap(p, 140, 306, 390, "눌리는 자리 = 그림", False)); els.append(cap(p, 550, 306, 390, "자리를 44로 넓힘", True, step=1))
    for k, s in enumerate(["+", "×"]):
        els += [S(p, 262 + k * 78, 400, 60, 60, PINK, shape="rect", radius=0, stroke=RED, sw=3, anim="fade"), T(p, 262 + k * 78, 400, 60, 60, s, fs=40, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, pad=0, anim="fade")]
    for k, s in enumerate(["+", "×"]):
        els += [S(p, 600 + k * 156, 364, 132, 132, "#EAF5EF", shape="rect", radius=0, stroke=GRN, sw=3, step=1, anim="zoom", dur=0.4, delay=0.1), T(p, 600 + k * 156, 364, 132, 132, s, fs=40, color=NAVY, weight=800, align="center", valign="middle", lh=1.0, pad=0, step=1, anim="fade", delay=0.1)]
    els += hand(p, 330, 432) + hand(p, 708, 472, step=1, delay=0.4)
    els += [T(p, 140, 516, 390, 74, "둘 사이를 누르면<br>옆의 × 가 눌리기도", fs=24, color=RED, weight=800, align="center", lh=1.4, anim="fade"), T(p, 550, 516, 390, 74, "그림은 그대로,<br>자리와 틈만 커짐", fs=24, color=GRN, weight=800, align="center", lh=1.4, step=1, anim="fade", delay=0.2)]
    for k, (a, b) in enumerate([("44 × 44", "KRDS(손가락) · Apple 기본"), ("48 × 48", "Android 권장"), ("24 × 24", "국제 접근성 기준(WCAG) 최소")]):
        y = 626 + k * 78
        els += [S(p, 150, y, 780, 68, WHITE, radius=10, stroke=LINE, sw=2, step=1, anim="fade", delay=round(0.25 + k * 0.08, 2)), T(p, 170, y, 200, 68, a, fs=32, color=ORG if k == 0 else NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=round(0.25 + k * 0.08, 2)), T(p, 380, y, 540, 68, b, fs=26, color=INK, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=round(0.25 + k * 0.08, 2))]
    els += panel(p, "손가락으로 누르는 모든 것. 작은 그림은 그대로 두고 둘레의 투명한 여백까지 눌리게 한다. 단추 사이 틈도 함께 둔다.",
                 "고치기 바로 옆에 지우기 두기. 글자만 눌리고 둘레는 안 눌리는 목록 줄.",
                 "누르는 자리는 44×44 이상으로. 그림이 작으면 둘레 여백까지 눌리게 하고, 옆 단추와 겹치지 않게 띄워 줘.")
    els += D.band(p, "장갑 낀 손 · 흔들리는 차 안에서는 이 여백이 단추입니다", 3)
    return D.slide("size", els, D.light_bg(n),
        "[말할 내용] 눈에 보이는 크기와 눌리는 크기는 따로 정할 수 있다.\n[클릭] 1 바른 예 + 숫자 셋 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠. 손끝 동그라미는 누르는 자리 표시다.\n"
        "[사실 — KRDS 버튼 원문] 마우스 17×17px, 터치 44×44px 이상에서 반응하는 크기를 권한다.\n[사실 — Apple Buttons · Accessibility 원문] 단추의 눌리는 자리는 적어도 44×44pt. 접근성 표에는 iOS 기본 44, 최소 28로 적혀 있다. 크기만큼 간격도 중요하다(테두리 있는 것은 약 12, 없는 것은 약 24).\n"
        "[사실 — Android 접근성 원문] 적어도 48×48dp.\n[검색 요약] WCAG 2.2 의 2.5.8 은 최소 24×24 CSS px(간격 등 예외 있음), 2.5.5 는 44×44.\n[단위가 다름] px · pt · dp 는 같은 단위가 아니다 — 숫자를 그대로 견주지 말고 쓰는 기기의 기준을 따른다.\n"
        "[우리 판단] 결론 띠와 현장 비유. 장갑 · 차량에서 잰 자료를 찾은 것은 아니다. 견본의 60 · 132는 발표용으로 키운 그림(비율 1 : 2.2)이다.\n" + SRC + "\n" + SUM)


@D.add
def states(n, N):
    p = "st"; els = D.chrome(n, N, "누르는 순간 1 — 상태") + [D.H1(p, "상태 다섯은 저마다 다른 물음에 답합니다")]
    rows = [("기본", "눌러도 되나?", "면이나 테두리가 있어 단추로 보인다"), ("올림", "여기 맞나?", "마우스를 얹으면 조금 진해진다 — 휴대폰에는 없음"),
            ("초점", "지금 어디 있나?", "글쇠(Tab)로 옮길 때 둘레에 또렷한 선"), ("누름", "알아챘나?", "더 진해지고 살짝 작아진다 — 가장 자주 빠뜨림"), ("못 누름", "왜 안 되나?", "흐린 모습 + 옆에 까닭 한 줄")]
    for k, (t, q, d) in enumerate(rows):
        y = 240 + k * 127; dl = round(k * 0.08, 2); hot = k == 3; o = dict(step=1, anim="fade", delay=dl)
        els += [S(p, 110, y, 1700, 116, WHITE, radius=12, stroke=ORG if hot else LINE, sw=3 if hot else 2, step=1, anim="rise", dur=0.45, delay=dl)]
        bx, by = 150, y + 26
        if k == 2: els += [S(p, bx - 9, by - 9, 238, 82, WHITE, radius=16, stroke=ORG, sw=5, **o)]
        if k == 4: els += ob(p, bx, by, 220, "저장", "off", h=64, fs=28, **o)
        elif k == 3: els += ob(p, bx + 6, by + 3, 208, "저장", h=58, c="#050D1A", fs=27, **o) + hand(p, bx + 196, by + 52, step=1, delay=dl + 0.3)
        else: els += ob(p, bx, by, 220, "저장", h=64, c="#2C4A7C" if k == 0 else ("#1B3158" if k == 1 else "#2C4A7C"), fs=28, **o)
        els += [T(p, 430, y, 170, 116, t, fs=34, color=ORG if hot else NAVY, weight=900, valign="middle", lh=1.0, **o), T(p, 620, y, 330, 116, q, fs=30, color=NAVY, weight=800, valign="middle", lh=1.1, step=2, anim="fade", delay=dl), T(p, 970, y, 820, 116, d, fs=28, color=INK, weight=600, valign="middle", lh=1.3, step=2, anim="fade", delay=dl)]
    els += D.band(p, "휴대폰에는 ‘올림’이 없으니 ‘누름’이 첫 대답입니다", 3)
    return D.slide("states", els, D.light_bg(n),
        "[말할 내용] 상태는 꾸밈이 아니라 물음에 대한 답이다.\n[클릭] 1 다섯 모습, 2 물음과 답, 3 결론 띠.\n[언제] 단추 · 칸 · 목록 줄처럼 누르는 모든 것. [피할 때] 초점 선을 지저분하다고 지우기.\n"
        "[Claude 에게 시킬 말] 단추마다 기본 · 올림 · 초점 · 누름 · 못 누름을 만들고, 다섯을 한 줄로 늘어놓은 캡처를 보여 줘. 휴대폰에서도 누름이 보이는지 확인해 줘.\n"
        "[사실 — Apple Buttons 원문] 누른 모습이 없으면 반응 없는 단추로 느껴진다.\n[사실 — KRDS 버튼 원문] 초점을 받은 상태는 분명히 구분돼야 하고, 바꿀 때는 가려지지 않으며 둘레 배경과 3:1 이상이어야 한다.\n[검색 요약] 닐슨 노먼 그룹은 흔한 단추 상태를 다섯(누를 수 있음 · 없음 · 올림 · 초점 · 누름)으로 든다.\n"
        "[우리 판단] 상태마다 붙인 물음, ‘가장 자주 빠뜨림’(우리 경험이며 잰 것이 아님), 모습의 세부, 결론 띠.\n[덧붙임] 012 17장은 다섯의 이름만 다뤘다.\n" + SRC + "\n" + SUM)


@D.add
def inplace(n, N):
    p = "ip"; els = D.chrome(n, N, "누르는 순간 2 — 늦을 때") + [D.H1(p, "시간이 걸리면 누른 그 단추가 말합니다")]
    els += mock(p, "견본 — 교안 [저장] 단추 하나의 변화")
    fr = [("저장", "누르기 전", NAVY, WHITE, None), ("저장", "누른 순간 — 바로 진해짐", "#050D1A", WHITE, None), ("저장하는 중", "늦으면 — 글이 바뀌고 다시 안 눌림", "#E6EAF1", "#44516A", None), ("✓ 저장됨", "끝 — 잠깐 보인 뒤 [저장]으로", "#EAF5EF", GRN, None)]
    for k, (t, d, f, c, _) in enumerate(fr):
        y = 316 + k * 134; st = 0 if k == 0 else 1; o = dict(anim="fade", delay=round(k * 0.35, 2)) if st else dict(anim="fade")
        if st: o["step"] = 1
        els += [T(p, 150, y, 290, 84, t, fs=30, color=c, weight=900, align="center", valign="middle", fill=f, radius=12, pad=0, lh=1.0, **o), T(p, 470, y, 480, 84, d, fs=26, color=NAVY, weight=700, valign="middle", lh=1.3, **o)]
        if k < 3: els.append(S(p, 293, y + 92, 4, 34, ORG, shape="rect", radius=0, step=1, anim="wipe", dur=0.3, delay=round(0.2 + k * 0.35, 2)))
    els += hand(p, 410, 524, step=1, delay=0.5)
    els += panel(p, "저장 · 복사 · 보내기처럼 누른 결과가 화면에 바로 안 보이는 일. 단추 너비는 고정해 둔다.",
                 "글이 바뀌며 단추 크기가 들쭉날쭉해지기. 아직 안 끝났는데 ‘저장됨’이라고 하기. 10초쯤 넘는 일.",
                 "누르면 바로 눌린 모습, 끝날 때까지 ‘저장하는 중’으로 바꾸고 다시 안 눌리게. 실제로 끝난 뒤에만 ‘저장됨’.")
    els += D.band(p, "눈은 누른 자리에 있습니다 — 답도 그 자리에 둡니다", 3)
    return D.slide("inplace", els, D.light_bg(n),
        "[말할 내용] 화면 구석의 알림보다 손끝 아래가 먼저 보인다.\n[클릭] 1 네 모습이 차례로 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Buttons 원문] 바로 끝나지 않는 일은 단추 안에 진행 표시를 두고 이름도 바꿀 수 있다(‘결제’ → ‘결제하는 중’처럼).\n[사실 — Apple Feedback 원문] 상태는 관련된 것 가까이에 보이면 하던 일을 멈추지 않고 알 수 있다.\n[사실 — KRDS 버튼 원문] 자료를 보내는 단추는 두 번째 누름을 무시하게 만든다.\n"
        "[검색 요약] 닐슨 노먼 그룹의 응답 시간: 0.1초 안이면 내가 직접 한 것처럼, 1초 안이면 생각이 안 끊기고, 10초가 넘으면 딴생각을 한다.\n"
        "[구분] 그 자리에서 답할 수 없을 때(지운 뒤 줄이 사라짐 등)는 024 의 스낵바, 긴 기다림은 025 의 진행 막대.\n[우리 판단] 네 모습의 차례, 너비 고정, 결론 띠. 시선이 단추에 머문다는 시선 추적 자료를 찾은 것은 아니다.\n" + SRC + "\n" + SUM)


@D.add
def toggle(n, N):
    p = "tg"; els = D.chrome(n, N, "누른 뒤 1 — 스위치") + [D.H1(p, "스위치는 켜는 즉시 바뀌는 일에만 씁니다")]
    cs = [("스위치", "켜면 바로 바뀐다", "설정 화면에서", NAVY), ("체크 상자", "골라 두고 [저장]", "여러 개를 고르는 신청서에서", NAVY), ("동그라미 고르기", "여럿 가운데 하나", "하나만 고르는 물음에서", NAVY)]
    for k, (h, key, ex, c) in enumerate(cs):
        x = 110 + k * 573; dl = round(k * 0.12, 2); o = dict(step=1, anim="fade", delay=dl); hot = k == 0
        els += [D.card(p, x, 240, 553, 400, step=1, anim="rise", dur=0.5, delay=dl, **(dict(stroke=ORG, sw=3) if hot else {})), T(p, x + 28, 258, 497, 52, h, fs=36, color=ORG if hot else NAVY, weight=900, lh=1.2, **o), T(p, x + 28, 316, 497, 44, key, fs=28, color=NAVY, weight=700, lh=1.2, **o)]
        if k == 0:
            for j, (t, on) in enumerate([("알림 받기", True), ("쪽 번호 보이기", False)]): els += [T(p, x + 40, 392 + j * 82, 260, 48, t, rd=0, fs=27, color=INK, weight=700, valign="middle", lh=1.0, **o)] + sw(p, x + 320, 392 + j * 82, on, **o) + [T(p, x + 424, 392 + j * 82, 100, 48, "켜짐" if on else "꺼짐", rd=0, fs=25, color=NAVY if on else MUT, weight=800, valign="middle", lh=1.0, **o)]
        else:
            its = [("헬멧", 1), ("장갑", 1), ("무전기", 0)] if k == 1 else [("오전", 0), ("오후", 1), ("종일", 0)]
            for j, (t, on) in enumerate(its):
                y = 380 + j * 54; 
                els += [S(p, x + 40, y + 4, 38, 38, NAVY if on and k == 1 else WHITE, shape="ellipse" if k == 2 else "round", radius=6 if k == 1 else 0, stroke=NAVY if on else MUT, sw=3, **o), T(p, x + 94, y, 160, 46, t, rd=0, fs=27, color=INK, weight=700, valign="middle", lh=1.0, **o)]
                if on: els.append(T(p, x + 40, y + 4, 38, 38, "✓", fs=25, color=WHITE, weight=900, align="center", valign="middle", pad=0, lh=1.0, **o) if k == 1 else S(p, x + 49, y + 13, 20, 20, NAVY, shape="ellipse", radius=0, **o))
            if k == 1: els += ob(p, x + 340, 476, 170, "저장", c=NAVY, **o)
        els.append(T(p, x + 28, 566, 497, 54, ex, fs=26, color=MUT, weight=700, lh=1.2, align="center", valign="middle", fill=PALE, radius=10, pad=0, **o))
    for k, (ok, t) in enumerate([(False, "이름이 뒤집힌다: 켜면 ‘알림 끄기’, 끄면 ‘알림 켜기’"), (False, "색만 바뀐다: 초록과 회색 — 흑백에서는 같아 보임"), (True, "이름은 그대로 ‘알림 받기’, 상태는 자리 + ✓ + 켜짐 · 꺼짐")]):
        y = 660 + k * 72; c = GRN if ok else RED; dl = round(k * 0.12, 2)
        els += [T(p, 110, y, 1700, 62, ("○  " if ok else "×  ") + t, fs=28, color=c, weight=800, valign="middle", lh=1.1, fill="#EAF5EF" if ok else PINK, radius=10, pad=22, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "[저장]을 눌러야 바뀐다면 스위치가 아니라 체크 상자입니다", 3)
    return D.slide("toggle", els, D.light_bg(n),
        "[말할 내용] 벽의 전등 스위치에는 [저장] 단추가 없다.\n[클릭] 1 세 부품, 2 틀린 예 둘과 바른 예, 3 결론 띠.\n[언제] 서로 반대인 두 상태를 켜고 끌 때. [피할 때] 셋 이상에서 고르기, [적용]을 따로 눌러야 하는 설정.\n"
        "[Claude 에게 시킬 말] 바로 적용되는 설정은 스위치로, 저장을 눌러야 하는 것은 체크 상자로 해 줘. 스위치 이름은 켜고 꺼도 바뀌지 않게, 상태는 색 말고 자리와 글자로도 보이게 해 줘.\n"
        "[사실 — KRDS 토글 원문] 반대되는 두 상태, 결과가 즉각 반영될 때 쓴다. 제출 · 적용이 따로 필요하면 체크박스나 라디오 버튼. 이름은 되도록 명사형으로, 상태가 바뀌어도 이름은 그대로. 상태 글은 스위치 옆에 따로. 이름과 스위치를 너무 멀리 두지 않는다.\n"
        "[사실 — Apple Toggles 원문] 상태 차이는 분명해야 하고 색만으로 알리지 않는다.\n[검색 요약] 닐슨 노먼 그룹도 토글은 저장 단추 없이 바로 적용돼야 한다고 본다.\n[우리 판단] 예시, 전등 비유, 결론 띠. ‘알림 받기’는 동사형 명사라 KRDS 의 명사형 권고와 어긋나지 않는다고 봤다.\n" + SRC + "\n" + SUM)


@D.add
def danger(n, N):
    p = "dg"; els = D.chrome(n, N, "누른 뒤 2 — 위험한 단추") + [D.H1(p, "지우기는 떨어뜨리고, 되돌릴 길을 남깁니다")]
    els += mock(p, "견본 — 문서 한 건의 단추 줄(가상)")
    els.append(cap(p, 140, 306, 800, "지우기가 가장 진하고 저장 옆에 붙어 있다", False))
    els += [S(p, 170, 356, 740, 120, "#F6F8FC", radius=14, anim="fade")] + ob(p, 470, 386, 200, "저장", "line") + ob(p, 680, 386, 200, "지우기", c=RED)
    els.append(cap(p, 140, 506, 800, "반대쪽에 약하게 — 저장이 주 단추", True, step=1))
    els += [S(p, 170, 556, 740, 120, "#F6F8FC", radius=14, step=1, anim="fade")] + ob(p, 200, 586, 170, "지우기", "text", c=RED, step=1) + ob(p, 680, 586, 200, "저장", step=1)
    els.append(T(p, 140, 706, 800, 38, "누른 뒤 — 되돌릴 수 있으면 묻지 않고, 되돌리기를 준다", fs=24, color=GRN, weight=800, align="center", lh=1.2, step=1, anim="fade", delay=0.3))
    els += [S(p, 200, 758, 680, 80, NAVY, radius=12, step=1, anim="rise", dur=0.4, delay=0.4), T(p, 230, 758, 420, 80, "문서를 휴지통으로 옮겼습니다", fs=26, color=WHITE, weight=700, valign="middle", lh=1.0, step=1, anim="fade", delay=0.45), T(p, 690, 758, 170, 80, "되돌리기", fs=27, color="#FFB37A", weight=900, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.45)]
    els += panel(p, "지우기 · 보내기 · 초기화처럼 돌이키기 어려운 단추. 되돌릴 길이 정말 없을 때만 한 번 묻는다.",
                 "지우기를 주 단추로 만들기 — 읽지 않고 누르는 사람이 있다. 흔한 일마다 ‘정말요?’라고 묻기.",
                 "지우기는 저장과 반대쪽에 약하게. 지우면 휴지통으로 옮기고 되돌리기를 보여 줘. 못 되돌리는 것만 물어봐 줘.")
    els += D.band(p, "묻는 창보다 되돌리기가 실수를 더 잘 받아 줍니다", 3)
    return D.slide("danger", els, D.light_bg(n),
        "[말할 내용] 진한 단추는 읽지 않고도 누른다. 그래서 위험한 것을 진하게 두지 않는다.\n[클릭] 1 바른 예 + 언제 · 피할 때, 2 시킬 말, 3 결론 띠.\n"
        "[사실 — Apple Buttons 원문] 가장 많이 고를 것 같아도 자료를 없애는 단추에는 주 단추 역할을 주지 않는다. 눈에 띄어 읽지 않고 누르는 일이 있기 때문이다.\n[사실 — Apple Feedback 원문] 뜻밖이고 되돌릴 수 없는 손실이면 경고하고, 지우기가 예상한 결과라면 경고하지 않는다.\n"
        "[검색 요약] 닐슨 노먼 그룹: 흔한 일에 확인 창을 쓰면 사람들이 읽지 않게 된다. 되돌릴 기회를 주는 편이 더 낫다.\n[우리 판단] ‘반대쪽에’ 배치, 견본, 결론 띠.\n[이어 보기] 024 의 스낵바 · 모달.\n" + SRC + "\n" + SUM)


@D.add
def drag(n, N):
    p = "dr"; els = D.chrome(n, N, "누른 뒤 3 — 끌어 놓기") + [D.H1(p, "끌어 놓기는 네 번 답해야 안심합니다")]
    cs = [("집었다", "조각이 살짝 떠서<br>손끝에 붙는다"), ("옮긴다", "원래 자리는<br>빈 칸으로 남는다"), ("놓을 곳", "받을 수 있는 곳만<br>테두리가 켜진다"), ("놓았다", "자리에 들어가고<br>[되돌리기]가 뜬다")]
    for k, (h, d) in enumerate(cs):
        x = 110 + k * 429; dl = round(k * 0.35, 2); o = dict(step=1, anim="fade", delay=dl); hot = k == 2
        els += [D.card(p, x, 240, 413, 470, step=1, anim="rise", dur=0.45, delay=dl, **(dict(stroke=ORG, sw=3) if hot else {})), T(p, x + 24, 256, 50, 50, str(k + 1), fs=26, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if hot else NAVY, radius=25, pad=0, lh=1.0, **o), T(p, x + 88, 256, 300, 50, h, fs=34, color=ORG if hot else NAVY, weight=900, valign="middle", lh=1.0, **o)]
        for j, t in enumerate(["드론", "구급"]):
            yy = 330 + j * 88; tgt = j == 1
            els += [S(p, x + 210, yy, 180, 76, SOFT if tgt and k == 2 else PALE, radius=10, stroke=ORG if tgt and k == 2 else GRY2, sw=5 if tgt and k == 2 else 2, **o), T(p, x + 210, yy, 180, 76, t + (" 1" if tgt and k == 3 else ""), rd=0, fs=26, color=ORG if tgt and k == 2 else NAVY, weight=800, align="center", valign="middle", lh=1.0, **o)]
        if k in (0, 1, 2): els += [S(p, x + 24, 330, 160, 76, WHITE if k else PALE, radius=10, stroke=GRY, sw=2, **o)]
        px, py = [(x + 30, 322), (x + 90, 400), (x + 110, 474), (0, 0)][k]
        if k < 3: els += [S(p, px + 5, py + 7, 160, 76, GRY2, radius=10, **o), T(p, px, py, 160, 76, "교안 A", rd=0, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, **o)] + hand(p, px + 152, py + 78, step=1, delay=dl + 0.15)
        else: els += [T(p, x + 24, 530, 366, 56, "옮겼습니다 · <span style='color:#FFB37A'>되돌리기</span>", fs=25, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=10, pad=0, lh=1.0, **o)]
        els.append(T(p, x + 24, 604, 366, 90, d, fs=27, color=INK, weight=700, align="center", lh=1.4, **o))
    for k, (h, d, c) in enumerate([("끌기 말고 다른 길도", "[⋯ → 폴더 옮기기]처럼 눌러서도 되게 — 휴대폰 · 글쇠로 쓰는 사람의 길", ORG), ("잘못 놓으면", "제자리로 돌아가는 모습을 보여 준다 — 사라진 것처럼 보이지 않게", NAVY)]):
        y = 726 + k * 74
        els += [D.tag(p, 110, y + 10, 310, h, fill=c, rk=k * 2 + 1, step=2, anim="fade", delay=round(k * 0.1, 2)), T(p, 440, y, 1370, 64, d, rk=k * 2 + 2, fs=27, color=INK, weight=700, valign="middle", lh=1.2, step=2, anim="fade", delay=round(k * 0.1, 2))]
    els += [dict(e, rk=9) for e in D.band(p, "끌기는 지름길입니다 — 지름길만 있으면 길이 없는 사람이 생깁니다", 3)]
    return D.slide("drag", els, D.light_bg(n),
        "[말할 내용] 끌어 놓기는 손을 떼기 전까지 결과를 모른다. 그래서 반응이 더 필요하다.\n[클릭] 1 네 순간이 차례로, 2 다른 길 · 잘못 놓았을 때, 3 결론 띠.\n[언제] 순서 바꾸기, 폴더에 넣기, 파일 올리기. [피할 때] 끌기로만 되는 기능, 받을 수 없는 곳까지 켜기.\n"
        "[Claude 에게 시킬 말] 끌기 시작하면 조각이 손끝을 따라오고, 받을 수 있는 칸만 테두리를 켜 줘. 놓으면 되돌리기를 보여 주고, 같은 일을 메뉴에서도 할 수 있게 해 줘.\n"
        "[사실 — Apple Drag and drop 원문] 끌기를 시작하면 곧(약 3포인트) 반투명한 조각을 보여 주고 놓을 때까지 유지한다. 받을 수 있을 때만 강조하고 벗어나면 끈다. 잘못 놓으면 제자리로 돌아가는 등 표시한다. 되돌리기를 주고, 메뉴 같은 다른 방법도 둔다.\n"
        "[검색 요약] WCAG 2.2 의 2.5.7: 끌기로 하는 일은 끌지 않고 한 번씩 눌러서도 할 수 있어야 한다(꼭 끌어야만 하는 일은 예외).\n[우리 판단] 네 순간으로 나눈 것, ‘빈 칸으로 남긴다’, 결론 띠.\n" + SRC + "\n" + SUM)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 옮기는 법") + [D.H1(p, "교안에서는 말로, 앱에서는 모습으로 답합니다")]
    cols = [("교안 · 강의", [("누르는 순서 보이기", "사용법 장은 단추 그림에 1 · 2 · 3을 붙인다"), ("이름 그대로 적기", "‘오른쪽 위 단추’보다 [저장]"), ("누른 뒤 화면까지", "누르면 무엇이 보여야 맞는지 함께 싣는다")], ORG),
            ("안내문 · 카드뉴스", [("할 일은 하나", "‘신청하기’ 하나만 진하게, 나머지는 글로"), ("눌리는 것처럼 금지", "그림 파일 속 단추는 안 눌린다 — 주소를 글로"), ("QR 옆에 하는 일", "‘찍으면 신청서가 열립니다’")], NAVY),
            ("TAESTEP 화면", [("이미 된 것", "초점 선 · 끌어 옮길 때 폴더 켜짐 · 메뉴로도 옮기기"), ("크기", "앱 규칙은 40px 이상 — KRDS 권장 44보다 작음"), ("점검 거리", "누름 모습이 모든 단추에 있는지는 확인 못 함")], NAVY)]
    for c, (head, items, col) in enumerate(cols):
        x = 110 + c * 573
        els += [D.card(p, x, 240, 553, 630, step=c + 1, anim="rise", dur=0.5), S(p, x, 240, 553, 76, col, radius=18, step=c + 1, anim="fade"), T(p, x + 24, 240, 505, 76, head, fs=30, color=WHITE, weight=900, valign="middle", lh=1.1, step=c + 1, anim="fade", delay=0.1)]
        for k, (t, d) in enumerate(items):
            y = 336 + k * 178
            els += [T(p, x + 24, y, 505, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=c + 1, anim="fade", delay=round(0.15 + k * 0.08, 2)), T(p, x + 24, y + 52, 505, 110, d, fs=26, color=INK, weight=500, lh=1.4, step=c + 1, anim="fade", delay=round(0.2 + k * 0.08, 2))]
    els += D.band(p, "사용법 교안은 ‘누르세요’가 아니라 ‘누르면 이렇게 됩니다’로 씁니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[말할 내용] 화면을 만들지 않더라도 쓸 곳이 있다. 프로그램 사용법을 가르칠 때다.\n[클릭] 1 교안, 2 안내문, 3 TAESTEP, 4 결론 띠.\n"
        "[확인한 것 — 저장소, 2026-12-27] taestep/ts/app.css 의 :focus-visible 테두리, .hm-row.drop(끌어 온 폴더에 주황 테두리), home.js 의 끌기 + [⋯ → 폴더 옮기기…]. 터치 크기 40px 이상은 CLAUDE.md 「터치 · 휴대전화 기준」.\n"
        "[확인 필요] 화면을 직접 눌러 보며 잰 것이 아니라 코드와 규칙을 읽은 것이다. 44로 키울지는 「TAESTEP 화면 정기 개선」에서 정할 일이며 이 교안은 앱을 바꾸지 않는다.\n[우리 판단] 교안 · 안내문 칸의 내용, 결론 띠.\n" + SCOPE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "누르는 사람을 헷갈리게 하는 여섯은 뺍니다")]
    xs = [("눌러도 그대로인 단추", "안 된 줄 알고 또 누른다", "눌린 모습부터"), ("진한 단추 여러 개", "무엇이 먼저인지 모른다", "하나만 채움"), ("뜻 모를 그림 단추", "눌러 봐야 안다", "하는 일을 글로"),
          ("저장 옆의 지우기", "손끝이 빗나가면 사라진다", "반대쪽 + 되돌리기"), ("[저장]이 따로인 스위치", "켰는데 안 켜져 있다", "체크 상자로"), ("끌기로만 되는 일", "못 끄는 사람은 못 한다", "메뉴에도 넣기")]
    for k, (bad, why, fix) in enumerate(xs):
        r, c = divmod(k, 3); x = 110 + c * 573; y = 244 + r * 316; dl = round(k * 0.08, 2)
        els += [D.card(p, x, y, 553, 296, step=1, anim="rise", dur=0.45, delay=dl), T(p, x + 22, y + 22, 52, 52, "×", fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=RED, radius=26, pad=0, lh=1.0, step=1, anim="pop", dur=0.35, delay=dl + 0.1),
                T(p, x + 88, y + 20, 445, 56, bad, fs=29, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=dl + 0.1), T(p, x + 24, y + 100, 505, 84, why, fs=27, color=INK, weight=500, lh=1.4, step=1, anim="fade", delay=dl + 0.15),
                T(p, x + 24, y + 212, 505, 60, "→ " + fix, fs=26, color=ORG, weight=800, valign="middle", lh=1.2, fill=SOFT, radius=10, pad=14, step=2, anim="rise", dur=0.4, delay=dl)]
    els += D.band(p, "반짝이고 튀는 효과는 답이 아닙니다 — 우리는 쓰지 않습니다", 3)
    return D.slide("donts", els, D.light_bg(n),
        "[말할 내용] 앞 장들의 ‘피할 때’를 모았다. 마지막은 유행에 대한 판정이다.\n[클릭] 1 여섯 가지와 까닭, 2 대신 할 것, 3 결론 띠.\n[우리는 쓰지 않음] 누르면 빛이 번지거나 튀어 오르는 단추 — 앱 꾸밈 기준(먹색 + 주황 하나, 빛 번짐 금지)과 어긋난다. 눌림은 색이 진해지고 살짝 작아지는 것으로 충분하다고 본다.\n[우리 판단] 까닭 문장과 결론 띠.\n" + SRC)


@D.add
def says(n, N):
    p = "sy"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "단추를 시킬 때는 누른 뒤까지 말합니다")]
    cs = [("새 화면", "이 화면에서 가장 중요한 일은 신청이야. [신청하기]만 채운 단추로, 나머지는 테두리나 글자만으로. 이름은 모두 하는 일로 적어 줘."),
          ("반응", "누르면 바로 진해지고, 끝날 때까지 ‘보내는 중’, 실제로 끝나면 ‘보냈습니다’. 그동안 다시 안 눌리게 하고 단추 너비는 그대로."),
          ("실수 막기", "지우기는 저장 반대쪽에 약하게. 지우면 되돌리기를 보여 주고, 끌어서 하는 일은 메뉴에서도 되게 해 줘."),
          ("점검", "390×844 화면에서 누르는 자리가 44px보다 작은 것을 표로 뽑아 줘. 단추를 실제로 눌러 전 · 순간 · 뒤를 캡처해서 보여 줘.")]
    for k, (t, c) in enumerate(cs):
        y = 244 + k * 162
        els += [D.tag(p, 110, y + 6, 200, t, fill=ORG if k == 3 else NAVY, step=k + 1, anim="fade"), D.code(p, 330, y, 1480, 146, c, fs=27, step=k + 1, anim="rise", dur=0.45, delay=0.05)]
    els += D.band(p, "‘단추 넣어 줘’만 하면 누른 뒤가 비어 있습니다", 5)
    return D.slide("says", els, D.light_bg(n),
        "[말할 내용] 넷을 차례로 붙이면 한 화면의 단추가 모두 정리된다.\n[클릭] 1~4 지시문, 5 결론 띠.\n[우리 판단] 문장은 모두 새로 쓴 것이고 실제로 넣어 결과를 견줘 보지는 않았다.\n[함께 볼 것] 002(반응의 길이) · 024(알림) · 025(기다림) · 027(제출 단추).\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "원문을 읽은 것과 검색으로만 본 것을 나눕니다")]
    rows = [("원문 읽음", "KRDS 한국 디자인 시스템 — 버튼 · 토글 · 툴팁<br>Apple 안내서 — Buttons · Toggles · Feedback · Drag and drop · Accessibility / Android 접근성 · Switch", NAVY),
            ("검색 요약", "닐슨 노먼 그룹(단추 상태 · 토글 · 확인 창 · 응답 시간) · W3C 접근성 기준 WCAG 2.2<br>누리집이 열리지 않아 원문을 읽지 못함", "#7C8AA3"),
            ("갈리는 숫자", "누르는 자리: KRDS 44 · Apple 44 · Android 48 · WCAG 최소 24 (단위가 서로 다름)<br>진한 단추: KRDS 1개 · Apple 1~2개 → 우리는 KRDS 를 따름", "#7C8AA3"),
            ("우리 판단", "전 · 순간 · 뒤로 나눈 틀 · 견본 전부 · 상태마다 붙인 물음 · 끌기의 네 순간 ·<br>11장 옮기는 법 · 지시문", ORG)]
    for k, (t, d, c) in enumerate(rows):
        y = 244 + k * 158
        els += [D.card(p, 110, y, 1700, 142, step=1, anim="rise", dur=0.45, delay=round(k * 0.08, 2)), D.tag(p, 134, y + 50, 190, t, fill=c, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2)),
                T(p, 350, y + 14, 1440, 114, d, fs=26, color=INK, weight=500, valign="middle", lh=1.45, step=1, anim="fade", delay=round(0.1 + k * 0.08, 2))]
    els += D.band(p, "확인일 2026. 12. 27. — 실제 휴대전화에서 눌러 본 것이 아닙니다. 쓰기 전에 손으로 눌러 봅니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소 — 원문] krds.go.kr/html/site/component/component_05_02(버튼) · 06_07(토글) · 08_05(툴팁) / developer.apple.com/design/human-interface-guidelines/buttons · toggles · feedback · drag-and-drop · accessibility / developer.android.com/guide/topics/ui/accessibility/apps · /develop/ui/compose/components/switch.\n"
        "[출처 주소 — 검색 요약] nngroup.com/articles/button-states-communicate-interaction · toggle-switch-guidelines · confirmation-dialog · /alertbox/response-times.html / w3.org/WAI/WCAG22/understanding/target-size-minimum.html · /WAI/standards-guidelines/wcag/new-in-22.\n"
        "[다음에 볼 것] 링크와 단추 가르기(KRDS 05_01), 떠 있는 단추(05_03), 진동 · 소리 반응(Apple Playing haptics), 여러 개 고르기.\n" + SCOPE)


if __name__ == "__main__":
    D.save()
