#!/usr/bin/env python3
# 레퍼런스 029 · 배움이 남는 슬라이드 — 2026-12-26 (매일 레퍼런스 교안 · 갈래 E 강의 설계)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("029", "레퍼런스 029 · 배움이 남는 슬라이드 — 연구가 말하는 빼기 · 표시하기 · 붙이기 · 나누기",
         "멀티미디어 학습 원리 여섯 가지를 고치기 전 · 뒤 견본으로", "레퍼런스 029 · 배움이 남는 슬라이드")
T, S = D.T, D.S
GRY = "#AAB4C8"; GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; RED = "#C0392B"
SRCNOTE = "[확인 범위 · 2026-12-26 원문 대조] 효과 크기와 실험 수는 Mayer(2023) 「Research-Based Principles for Designing Multimedia Instruction」 전문의 표 2 · 표 3 에서 확인했다(표의 값은 Mayer 2021 책의 집계, Cohen’s d 중앙값). 2014년 판 값은 Cambridge 핸드북 장의 초록에서 확인했다(장 본문은 읽지 못함). 견본 화면의 내용(절차 · 낱말)은 본보기로 지어낸 것."


def mini(p, x, y, w, h, **kw):
    return D.card(p, x, y, w, h, **kw)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 029 · 2026. 12. 26.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "예쁜 슬라이드와<br>배움이 남는 슬라이드", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "연구가 말하는 여섯 가지 — 덜어내기 · 표시하기 · 가까이 붙이기 ·<br>읽어 주지 않기 · 나누기 · 이름 먼저 알려 주기", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, t in enumerate(["빼기", "표시하기", "붙이기", "나누기"]):
        els.append(T(p, 110 + k * 250, 700, 226, 84, t, fs=32, color=WHITE if k else NAVY, weight=800, align="center", valign="middle", fill="#FFB37A" if k == 0 else "#12294C", radius=42, pad=0, lh=1.0, anim="rise", dur=0.5, delay=0.8 + k * 0.12))
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 갈래 E(강의 설계). 디자인 취향이 아니라 ‘배운 것이 남는가’를 실험으로 본 연구(리처드 메이어의 멀티미디어 학습 원리)를 우리 슬라이드 말로 옮겼다.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "빼고, 가리키고, 붙이고, 나눕니다")]
    items = [("1", "빼기 · 가리키기", "주제와 상관없는 그림 · 글 · 소리를<br><b>뺀다.</b> 남은 것 가운데 볼 곳을<br><b>표시한다.</b>"),
             ("2", "붙이기", "그림과 그 설명을 <b>가까이</b> 둔다.<br>범례를 멀리 두면 눈이 오가느라<br>머리를 쓴다."),
             ("3", "나누기 · 먼저 알려 주기", "긴 설명은 <b>청중 속도에 맞춰<br>나눠</b> 보여 준다. 낯선 이름은<br><b>본 설명 앞에</b> 알려 준다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "사람이 한 번에 머리에 담는 양은 적다 — 여섯 원리는 모두 그 양을 아끼는 방법입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[출처] Mayer(2023) — 쓸데없는 처리를 줄이는 원리(일관성 coherence · 신호 signaling · 중복 redundancy · 공간 근접 spatial contiguity · 시간 근접 temporal contiguity)와 꼭 필요한 처리를 다루는 원리(나누기 segmenting · 사전 훈련 pre-training · 양식 modality).\n"
        "[우리 판단] ‘머리에 담는 양을 아낀다’는 한 줄은 이 원리들의 바탕(작업 기억의 한계)을 우리말로 줄인 것. 여섯 가지만 고른 것도 우리 선택 — 슬라이드에서 바로 손댈 수 있는 것만.\n" + SRCNOTE)


@D.add
def coherence(n, N):
    p = "ch"; els = D.chrome(n, N, "원리 ① 덜어내기 (일관성 원리)") + [D.H1(p, "재미있지만 상관없는 것은, 빼야 더 남습니다")]
    els += [mini(p, 110, 250, 1090, 610), T(p, 140, 270, 700, 44, "견본 — 클릭마다 하나씩 빠집니다", fs=26, color=MUT, weight=800)]
    els += [T(p, 150, 330, 900, 70, "공기호흡기 경보는 55 bar 에서 울린다", fs=44, color=NAVY, weight=800, lh=1.2),
            S(p, 150, 430, 420, 300, PALE, radius=14), S(p, 300, 500, 120, 160, NAVY, radius=20), S(p, 330, 470, 60, 40, GRY, radius=8),
            T(p, 600, 440, 560, 60, "경보가 울리면 바로 빠져나온다", fs=30, color=INK, weight=600, lh=1.3)]
    junk = [T(p, 600, 520, 560, 90, "※ 참고: 공기호흡기는 19세기 광산 구조용 장비에서 발전했다고 한다", fs=24, color=MUT, weight=500, lh=1.4, exit=1, exitAnim="fade"),
            S(p, 880, 300, 150, 150, "#F7C948", shape="star", exit=2, exitAnim="fade"), T(p, 880, 350, 150, 50, "꼭 기억!", fs=24, color=NAVY, weight=900, align="center", exit=2, exitAnim="fade"),
            S(p, 600, 640, 250, 90, "#7B61FF", radius=45, exit=3, exitAnim="fade"), S(p, 870, 640, 250, 90, "#2BB673", radius=45, exit=3, exitAnim="fade"),
            T(p, 600, 640, 250, 90, "TIP", fs=28, color=WHITE, weight=800, align="center", valign="middle", exit=3, exitAnim="fade"), T(p, 870, 640, 250, 90, "POINT", fs=28, color=WHITE, weight=800, align="center", valign="middle", exit=3, exitAnim="fade")]
    els += junk
    for k, (a, b) in enumerate([("1", "곁다리 이야기"), ("2", "뜻 없는 장식"), ("3", "색만 다른 꼬리표")]):
        y = 270 + k * 120
        els += [T(p, 1250, y, 560, 100, "<b>%s</b> · %s — 뺐다" % (a, b), fs=30, color=NAVY, weight=600, valign="middle", fill=PALE, radius=14, pad=24, lh=1.3, step=k + 1, anim="rise", dur=0.45)]
    els.append(T(p, 1250, 650, 560, 200, "실험 19번 가운데 18번에서<br>뺀 쪽이 더 잘 배웠다.<br>효과 크기 0.86 (메이어 2021)", fs=26, color=INK, weight=500, lh=1.5, step=4, anim="fade"))
    els += D.band(p, "빼도 설명이 되는 것은 전부 뺍니다 — 재미는 말로 채웁니다", 5, y=892)
    return D.slide("coherence", els, D.light_bg(n),
        "[말할 내용] 왼쪽 견본에서 클릭마다 곁다리 글 → 별 장식 → 색 꼬리표가 사라진다. 남는 것은 문장 하나 · 그림 하나 · 행동 하나.\n[클릭] 1~3 빼기, 4 근거, 5 결론 띠.\n"
        "[출처] 일관성 원리(coherence): 관련 없는 내용을 빼면 더 깊이 배운다. 19번 가운데 18번, 중앙값 0.86(Mayer 2023, 표 2). 2014년 판도 0.86(23번 가운데 23번). 원문의 예: 감기 바이러스 수업에서 재미있지만 상관없는 사실을 뺀 쪽이 응용 시험을 더 잘 봤다. 0.40 을 넘으면 교육적으로 의미 있다고 본다(Hattie 2009).\n[한계 · 원문] 군더더기가 아주 재미있을 때, 배우는 사람이 속도를 정하지 못할 때 효과가 더 크다.\n"
        "[견본] 55 bar 는 공기호흡기 교안(교재 값)에서 가져온 것. ‘19세기 광산…’ 문장은 ‘곁다리’의 본보기로 지어낸 것 — 사실로 쓰지 않는다.\n" + SRCNOTE)


@D.add
def signaling(n, N):
    p = "sg"; els = D.chrome(n, N, "원리 ② 표시하기 (신호 원리)") + [D.H1(p, "볼 곳을 가리켜 주면, 찾는 데 쓰는 힘이 줄어듭니다")]
    rows = ["현장 도착 — 차를 세우고 상황을 본다", "첫 보고 — 어디에 · 무엇이 · 얼마나", "구역 나누기 — 구역마다 책임자 한 명", "지휘권 넘기기 — 넘긴 시각을 적는다"]
    els += [mini(p, 110, 250, 1090, 610)]
    els.append(S(p, 134, 404, 1042, 100, TINT, radius=12, stroke=ORG, sw=3, step=1, anim="wipe", dur=0.6))
    for k, t in enumerate(rows):
        y = 290 + k * 124
        els += [T(p, 160, y, 70, 80, str(k + 1), fs=40, color=ORG if k == 1 else GRY, weight=900, valign="middle", lh=1.0),
                T(p, 250, y, 900, 80, t, fs=32, color=INK, weight=600, valign="middle", lh=1.3)]
    els += [D.L(p, 1200, 454, 110, 0, step=2, anim="wipe", dur=0.4, arrow="start"), T(p, 1320, 414, 480, 80, "지금 말하는 줄", fs=32, color=ORG, weight=800, valign="middle", lh=1.2, step=2, anim="fade", delay=0.2)]
    for k, (a, b) in enumerate([("테두리 · 옅은 바탕", "지금 줄 하나만"), ("화살표 · 이름표", "그림의 볼 곳에"), ("차례 · 굵은 글씨", "구조가 보이게")]):
        y = 540 + k * 104
        els.append(T(p, 1250, y, 560, 88, "<b>%s</b> — %s" % (a, b), fs=26, color=NAVY, weight=600, valign="middle", fill=PALE, radius=14, pad=22, lh=1.3, step=3, anim="rise", dur=0.45, delay=k * 0.1))
    els.append(T(p, 1250, 270, 560, 120, "표시는 한 번에 <b>한 곳</b>.<br>전부 굵으면 아무것도 안 굵다.", fs=28, color=INK, weight=500, lh=1.5, step=3, anim="fade"))
    els += D.band(p, "강조색은 장마다 한 곳 — 우리 교안의 주황이 하는 일이 이것입니다", 4, y=892)
    return D.slide("signaling", els, D.light_bg(n),
        "[클릭] 1 둘째 줄에 표시, 2 화살표, 3 표시 방법 세 가지, 4 결론 띠.\n[출처] 신호 원리(signaling): 28번 가운데 26번, 중앙값 0.70(Mayer 2023, 표 2). 2014년 판은 28번 가운데 24번, 0.41 로 더 작았다. 화살표 · 비추기 같은 그림 표시는 12번 가운데 11번, 0.71.\n[한계 · 원문] 표시를 아껴 쓸 때, 처음 배우는 사람에게, 내용이 복잡할 때 효과가 더 크다.\n"
        "[우리 판단] 원문은 ‘아껴 쓰라’까지만 말한다. ‘한 번에 한 곳’은 우리 기준(드론 · 공기호흡기 교안 규칙: 강조색은 장마다 한 곳).\n[견본] 네 줄은 본보기.\n" + SRCNOTE)


@D.add
def contiguity(n, N):
    p = "ct"; els = D.chrome(n, N, "원리 ③ 가까이 붙이기 (공간 근접 원리)") + [D.H1(p, "설명은 가리키는 것 바로 옆에 둡니다")]
    def gear(x0, y0, labels):
        e = [S(p, x0 + 150, y0 + 60, 150, 260, NAVY, radius=30), S(p, x0 + 185, y0 + 20, 80, 50, GRY, radius=10), S(p, x0 + 300, y0 + 150, 140, 16, GRY, shape="rect", radius=8), S(p, x0 + 430, y0 + 120, 70, 70, ORG, shape="ellipse")]
        return e
    els += [mini(p, 110, 250, 820, 520), T(p, 140, 270, 500, 44, "떨어진 범례", fs=28, color=MUT, weight=800)] + gear(140, 330, 0)
    for k, (x, y) in enumerate([(365, 345), (480, 440), (620, 420)]):
        els.append(T(p, x, y, 44, 44, "①②③"[k], fs=30, color=RED, weight=900, align="center", lh=1.0))
    els.append(T(p, 140, 690, 760, 60, "① 밸브   ② 호스   ③ 압력계", fs=26, color=MUT, weight=600, lh=1.3))
    els += [mini(p, 990, 250, 820, 520, stroke=ORG, sw=3, step=1, anim="rise", dur=0.5), T(p, 1020, 270, 500, 44, "붙인 이름표", fs=28, color=ORG, weight=800, step=1, anim="fade")]
    for e in gear(1020, 330, 1): e.update(step=1, anim="fade", delay=0.15); els.append(e)
    for k, (x, y, t) in enumerate([(1300, 346, "밸브"), (1330, 506, "호스"), (1530, 426, "압력계")]):
        els.append(T(p, x, y, 150, 50, t, fs=28, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY if k < 2 else ORG, radius=25, pad=0, lh=1.0, step=2, anim="pop", dur=0.4, delay=k * 0.12))
    els.append(T(p, 110, 794, 1700, 80, "왼쪽은 번호 → 아래 범례 → 다시 그림으로 눈이 세 번 오간다. 오른쪽은 한 번에 읽힌다.", fs=28, color=INK, weight=500, lh=1.4, step=3, anim="fade"))
    els += D.band(p, "범례 · 각주 · 번호표를 그림 옆 이름표로 바꿉니다", 4, y=892)
    return D.slide("contiguity", els, D.light_bg(n),
        "[클릭] 1 오른쪽 견본, 2 이름표, 3 설명, 4 결론 띠.\n[출처] 공간 근접 원리(spatial contiguity): 9번 가운데 9번, 중앙값 0.82(Mayer 2023, 표 2). 2014년 판은 22번 가운데 22번, 1.10. 원문의 예: 번개 애니메이션에서 글을 화면 아래 자막으로 둔 것보다 해당 부분 옆에 둔 쪽이 나았다.\n"
        "[함께] 시간 근접 원리: 말과 그림을 같은 때에 — 말할 때 그 그림이 화면에 있어야 한다(8번 가운데 8번, 1.31 — 표 2).\n[우리 자료] 003 회차 ‘범례를 지우고 막대 위에 값’과 같은 이야기. 견본 그림은 도형으로 그린 본보기(실제 장비 그림 아님).\n" + SRCNOTE)


@D.add
def redundancy(n, N):
    p = "rd"; els = D.chrome(n, N, "원리 ④ 읽어 주지 않기 (중복 원리)") + [D.H1(p, "말로 할 문장을 화면에 통째로 띄우지 않습니다")]
    els += [mini(p, 110, 250, 820, 500), D.tag(p, 140, 276, 250, "말 = 화면 글", fill=MUT),
            T(p, 140, 340, 760, 380, "현장에 도착하면 가장 먼저 차를 안전한 곳에 세우고, 불과 연기가 어디에서 나는지, 안에 사람이 남아 있는지를 살핀 다음, 눈에 보이는 상황을 한 문장으로 정리해 무전으로 첫 보고를 합니다.", fs=30, color=INK, weight=500, lh=1.6),
            mini(p, 990, 250, 820, 500, stroke=ORG, sw=3, step=1, anim="rise", dur=0.5), D.tag(p, 1020, 276, 250, "말 + 핵심 낱말", fill=ORG, step=1, anim="fade")]
    for k, t in enumerate(["차를 세운다", "불 · 연기 · 사람을 본다", "한 문장으로 첫 보고"]):
        y = 350 + k * 124
        els += [T(p, 1020, y, 80, 100, str(k + 1), fs=54, color=ORG if k == 2 else NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=0.2 + k * 0.1),
                T(p, 1110, y, 680, 100, t, fs=40, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="rise", dur=0.45, delay=0.25 + k * 0.1)]
    els.append(T(p, 110, 772, 1700, 100, "<b>근거는 약하다.</b> 실험 12번 가운데 8번, 효과 크기 0.10 (메이어 2021). 2014년 판의 0.86 에서 크게 줄었다.<br>화면 글이 짧거나 청중이 속도를 정하면 효과가 줄거나 뒤집힐 수 있다 — 그래서 짧은 낱말은 화면에 남긴다.", fs=26, color=INK, weight=500, lh=1.5, step=2, anim="fade"))
    els += D.band(p, "읽을 문장은 노트에, 화면에는 낱말 세 개 — 우리 교안 규칙과 같습니다", 3, y=892)
    return D.slide("redundancy", els, D.light_bg(n),
        "[클릭] 1 오른쪽 견본, 2 근거가 약하다는 설명, 3 결론 띠.\n[출처] 중복 원리(redundancy): 말로 설명하는 그림에 같은 글을 화면에 더해도 더 깊이 배우지 않는다. 12번 가운데 8번, 중앙값 0.10(Mayer 2023, 표 2) — 의미 있다고 보는 0.40 에 못 미친다. 2014년 판은 16번 가운데 16번, 0.86.\n[한계 · 원문] 진행이 느리거나 배우는 사람이 넘길 때, 화면 글이 짧거나 다른 말로 바꾼 것일 때, 모국어가 아닐 때, 그림이 없을 때는 효과가 줄거나 뒤집힐 수 있다.\n[확인 못 함] 두 판의 값이 크게 달라진 까닭.\n"
        "[우리 판단] 소리가 잘 안 들리는 강의실 · 낯선 용어 · 숫자는 화면에 남겨야 한다(출처 없음, 현장 경험).\n[우리 규칙] 드론 교안 품질 기준: ‘작은 글씨로 채우지 말고 말로 할 것은 notes 로’.\n" + SRCNOTE)


@D.add
def segmenting(n, N):
    p = "sgm"; els = D.chrome(n, N, "원리 ⑤ 나누기 (분절 원리)") + [D.H1(p, "한꺼번에 보여 주지 않고, 청중 속도에 맞춰 끊어 줍니다")]
    steps = [("1", "면체를 쓴다", "턱부터 넣고 끈을 당긴다"), ("2", "밀착을 확인한다", "손으로 막고 숨을 들이쉰다"), ("3", "밸브를 연다", "끝까지 연 뒤 압력을 본다"), ("4", "압력을 말한다", "“○○○ bar, 이상 없음”")]
    els.append(S(p, 150, 396, 1620, 8, GRY2, shape="rect", radius=4))
    for k in range(4):
        els.append(S(p, 150, 396, 166 + k * 432, 8, ORG, shape="rect", radius=4, step=k + 1, anim="wipe", dur=0.5))
    for k, (no, t, d) in enumerate(steps):
        x = 110 + k * 432
        els += [T(p, x + 170, 364, 72, 72, no, fs=34, color=WHITE, weight=900, align="center", valign="middle", fill=ORG, radius=36, pad=0, lh=1.0, step=k + 1, anim="pop", dur=0.4, delay=0.15),
                D.card(p, x, 470, 404, 260, step=k + 1, anim="rise", dur=0.5, delay=0.2),
                T(p, x + 30, 500, 344, 60, t, fs=36, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.3),
                T(p, x + 30, 580, 344, 120, d, fs=28, color=INK, weight=500, lh=1.45, step=k + 1, anim="fade", delay=0.35)]
    els += [T(p, 110, 250, 1700, 80, "클릭 한 번 = 덩어리 하나. 강사가 말을 마친 뒤에 다음 덩어리가 나온다.", fs=30, color=INK, weight=600, lh=1.4),
            T(p, 110, 760, 1700, 100, "TAESTEP 의 <b>클릭 단계</b>가 그대로 이 원리다. 덩어리 하나에는 새 내용 하나만 —<br>한 클릭에 세 줄이 같이 나오면 나눈 것이 아니다.", fs=26, color=INK, weight=500, lh=1.5, step=5, anim="fade")]
    els += D.band(p, "넘기는 때를 강사가 쥡니다 — 자동으로 흘러가는 영상보다 끊어 가는 장이 낫습니다", 6, y=892)
    return D.slide("segmenting", els, D.light_bg(n),
        "[클릭] 1~4 단계, 5 설명, 6 결론 띠.\n[출처] 나누기 원리(segmenting): 7번 가운데 7번, 중앙값 0.67(Mayer 2023, 표 3). 원문의 예: 번개 애니메이션을 10초짜리 16토막으로 나누고 배우는 사람이 [계속] 단추를 누르게 한 쪽이 나았다.\n[한계 · 원문] 내용이 복잡하고 진행이 빠를 때 효과가 더 크다. 실험은 배우는 사람이 직접 넘긴 것이고, 강사가 넘기는 발표로 옮긴 것은 우리 해석이다.\n"
        "[우리 판단] ‘한 클릭에 새 내용 하나’는 우리 기준. 결론 띠의 ‘영상보다 끊어 가는 장이 낫다’는 이 원리를 발표에 옮긴 우리 해석.\n"
        "[견본] 네 단계는 본보기다 — 실제 착용 순서는 공기호흡기 교안(V3)과 교재를 따른다. 여기 글을 절차로 쓰지 않는다.\n" + SRCNOTE)


@D.add
def pretrain(n, N):
    p = "pt"; els = D.chrome(n, N, "원리 ⑥ 이름 먼저 알려 주기 (사전 훈련 원리)") + [D.H1(p, "낯선 이름은 본 설명 전에 따로 알려 줍니다")]
    els += [T(p, 110, 250, 800, 44, "먼저 — 이름 세 개", fs=28, color=ORG, weight=800)]
    for k, (a, b) in enumerate([("지휘권", "현장 전체를 책임지고 결정하는 권한"), ("구역", "현장을 나눠 맡긴 한 부분"), ("첫 보고", "도착해서 무전으로 하는 첫 상황 보고")]):
        x = 110 + k * 580
        els += [D.card(p, x, 306, 540, 180, stroke=ORG, sw=3, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, x + 30, 326, 480, 60, a, fs=40, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.15 + k * 0.1),
                T(p, x + 30, 396, 480, 70, b, fs=26, color=INK, weight=500, lh=1.4, anim="fade", delay=0.2 + k * 0.1)]
    els += [T(p, 110, 520, 800, 44, "그다음 — 흐름 설명", fs=28, color=NAVY, weight=800, step=1, anim="fade")]
    flow = ["도착", "첫 보고", "구역 나누기", "지휘권 넘기기"]
    for k, t in enumerate(flow):
        x = 110 + k * 432
        els += [T(p, x, 576, 372, 110, t, fs=34, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=16, pad=0, lh=1.2, step=1, anim="rise", dur=0.45, delay=k * 0.12)]
        if k < 3: els.append(T(p, x + 372, 596, 60, 70, "›", fs=50, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=1, anim="fade", delay=0.1 + k * 0.12))
    els.append(T(p, 110, 720, 1700, 130, "흐름을 설명하는 동안 “구역이 뭐지?”에 머리를 쓰지 않게 한다.<br>교안에서는 <b>용어 장을 구역 맨 앞에</b> 둔다. 단, <b>이미 잘 아는 교육생</b>에게는 효과가 없을 수 있다.", fs=26, color=INK, weight=500, lh=1.5, step=2, anim="fade"))
    els += D.band(p, "이름과 흐름을 한 장에서 같이 가르치지 않습니다", 3, y=892)
    return D.slide("pretrain", els, D.light_bg(n),
        "[클릭] 1 흐름, 2 설명, 3 결론 띠.\n[출처] 사전 훈련 원리(pre-training): 10번 가운데 10번, 중앙값 0.78(Mayer 2023, 표 3). 원문의 예: 브레이크 설명 전에 피스톤 같은 부품 이름과 특징을 먼저 알려 준 쪽이 나았다.\n[한계 · 원문] 이미 잘 아는 사람, 쉬운 내용, 천천히 하거나 스스로 넘기는 수업에는 맞지 않을 수 있다 — 경력이 많은 지휘관 과정이면 용어 장을 줄인다(우리 판단).\n"
        "[우리 판단] ‘용어 장을 구역 맨 앞에’는 우리 적용. 용어 풀이 세 줄은 본보기로 쓴 것(규정의 정의가 아님).\n" + SRCNOTE)


@D.add
def strength(n, N):
    p = "st"; els = D.chrome(n, N, "근거의 세기") + [D.H1(p, "여섯 원리의 근거는 같은 무게가 아닙니다")]
    rows = [("덜어내기", "0.86", "19번 중 18번 · 2014년 0.86", 0.86, ORG),
            ("가까이 붙이기", "0.82", "9번 중 9번 · 2014년 1.10", 0.82, ORG),
            ("이름 먼저", "0.78", "10번 중 10번", 0.78, NAVY),
            ("표시하기", "0.70", "28번 중 26번 · 2014년 0.41", 0.70, NAVY),
            ("나누기", "0.67", "7번 중 7번", 0.67, NAVY),
            ("읽어 주지 않기", "0.10", "12번 중 8번 · 2014년 0.86", 0.10, MUT)]
    els += [T(p, 110, 240, 360, 40, "원리", fs=24, color=MUT, weight=800), T(p, 480, 240, 300, 40, "효과 크기(2021)", fs=24, color=MUT, weight=800), T(p, 1330, 240, 480, 40, "효과가 나온 실험 · 이전 판", fs=24, color=MUT, weight=800)]
    for k, (a, v, d, w, c) in enumerate(rows):
        y = 290 + k * 92
        els += [S(p, 110, y + 84, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06),
                T(p, 110, y, 360, 80, a, fs=30, color=NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=k * 0.06),
                T(p, 480, y, 300, 80, v, fs=30, color=c if w else MUT, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=0.05 + k * 0.06),
                T(p, 1330, y, 480, 80, d, fs=26, color=INK, weight=500, valign="middle", lh=1.3, step=1, anim="fade", delay=0.1 + k * 0.06)]
        if w: els.append(S(p, 800, y + 24, round(440 * w), 32, c, shape="rect", radius=6, step=1, anim="wipe", dur=0.7, delay=0.2 + k * 0.08))
    els += [S(p, 800 + 176 - 2, 280, 4, 556, NAVY, shape="rect", radius=0, step=2, anim="wipe", dur=0.5),
            T(p, 800 + 176 + 14, 250, 330, 36, "0.40 = 의미 있다고 보는 선", fs=24, color=NAVY, weight=800, step=2, anim="fade", delay=0.2)]
    els.append(T(p, 110, 846, 1700, 40, "메이어가 자기 연구팀의 실험을 모은 값이다. 다른 연구자의 집계와는 다를 수 있다.", fs=24, color=ORG, weight=700, step=2, anim="fade", delay=0.3))
    els += D.band(p, "다섯은 기준선을 넘고, ‘읽어 주지 않기’만 못 미칩니다", 3, y=900)
    return D.slide("strength", els, D.light_bg(n),
        "[클릭] 1 표, 2 기준선 0.40 과 주의, 3 결론 띠.\n[숫자] 효과 크기와 실험 수는 Mayer(2023) 표 2 · 표 3(2021년 집계). 막대 길이는 값 그대로다. 2014년 값은 Cambridge 핸드북 장 초록. 나누기 · 이름 먼저의 2014년 값은 찾지 않았다. 0.40 기준은 Hattie(2009).\n"
        "[한계] 원문이 밝힌 대로 저자와 동료들의 실험을 모은 값이다. 표시하기 · 이름 먼저는 이미 잘 아는 사람에게 약하거나 맞지 않을 수 있다 — 현장 경력이 많은 과정에는 해 보고 판단한다.\n" + SRCNOTE)


@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "TAESTEP 에 넣는 법", dark=True) + [D.H1(p, "여섯 원리는 이미 우리 규칙 안에 있습니다", color=WHITE)]
    rows = [("덜어내기", "한 장 = 메시지 하나 · 말로 할 것은 노트로"), ("표시하기", "강조색은 장마다 한 곳 · 맨 아래 결론 띠"), ("가까이 붙이기", "범례 대신 막대 위 값 · 사진 옆 ‘판독 포인트’"),
            ("읽어 주지 않기", "본문 20 이상으로 짧게 · 읽을 문장은 notes"), ("나누기", "클릭 단계 · 결론 띠는 마지막 클릭"), ("이름 먼저", "구역 맨 앞 용어 장 · 목차 → 구역 표지")]
    for k, (a, b) in enumerate(rows):
        r, c = divmod(k, 2); x = 110 + c * 870; y = 250 + r * 200
        els += [S(p, x, y, 830, 176, "#12294C", radius=16, stroke="#2D4672", sw=2, step=r + 1, anim="rise", dur=0.5, delay=c * 0.12),
                T(p, x + 30, y + 22, 770, 54, a, fs=32, color="#FFB37A", weight=800, lh=1.2, step=r + 1, anim="fade", delay=0.1 + c * 0.12),
                T(p, x + 30, y + 84, 770, 76, b, fs=26, color=WHITE, weight=500, lh=1.4, step=r + 1, anim="fade", delay=0.15 + c * 0.12)]
    els += D.band(p, "새 규칙이 아니라, 지금 규칙을 지키는 까닭입니다", 4, y=880)
    return D.slide("ours", els, D.dark_bg(),
        "[클릭] 1 · 2 · 3 줄(두 칸씩), 4 결론 띠.\n[근거] 오른쪽 글은 저장소 작업 규칙(드론 교안 「슬라이드 품질 기준」 · 공기호흡기 V3 마감 · taestep 스킬)과 지난 회차(003 그래프 · 004 이어지는 메뉴)에서 가져온 것. 왼쪽 원리 이름과 잇는 것은 우리 해석.\n"
        "[효과 코드] 클릭 단계(step) · 사라지기(exit) · 결론 띠(wipe) · 강조(emph).\n" + SRCNOTE)


@D.add
def phrases(n, N):
    p = "ph"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "Claude 에게는 이렇게 시킵니다")]
    cmds = [("덜어내기", "이 장에서 주제와 상관없는 글 · 장식을 빼고, 뺀 내용은 노트로 옮겨 줘"),
            ("표시하기", "지금 설명하는 줄만 옅은 바탕으로 표시하고, 나머지는 회색으로"),
            ("가까이 붙이기", "범례를 없애고 그림의 해당 부분 옆에 이름표를 붙여 줘"),
            ("읽어 주지 않기", "화면 문장은 낱말 세 개로 줄이고, 읽을 문장은 노트에 넣어 줘"),
            ("나누기", "이 절차를 클릭 네 번으로 나눠, 한 클릭에 한 단계만"),
            ("이름 먼저", "이 구역 앞에 용어 세 개를 알려 주는 장을 하나 넣어 줘")]
    for k, (a, c) in enumerate(cmds):
        r, col = divmod(k, 2); x = 110 + col * 870; y = 244 + r * 208
        els += [D.tag(p, x, y, 230, a, fill=ORG if k in (0, 2) else NAVY, step=r + 1, anim="fade", delay=col * 0.1),
                D.code(p, x, y + 52, 830, 130, "“" + c + "”", fs=26, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=0.05 + col * 0.1)]
    els += D.band(p, "한 번에 한 원리씩 — 고치기 전 · 뒤를 같은 화면 크기로 견줘 봅니다", 4, y=892)
    return D.slide("phrases", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 줄(두 칸씩), 4 결론 띠.\n[지시어] 우리가 쓴 것. 기존 교안에 쓸 때는 그 교안의 담당 규칙(심폐소생술 · 드론: 고치기 전에 질문으로 묻기)을 먼저 따른다.\n" + SRCNOTE)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "원리를 잘못 옮기면 생기는 네 가지")]
    bad = [("‘글을 없애라’로 읽는다", "낱말 · 숫자 · 낯선 용어는 화면에 남긴다"),
           ("전부 표시한다", "표시는 한 번에 한 곳"),
           ("잘게만 나눈다", "덩어리 하나에 새 내용 하나, 클릭은 5번 안팎"),
           ("효과 크기만 떼어 인용한다", "판마다 다르다 — ‘메이어 2021’처럼 함께 적는다")]
    els += [T(p, 110, 240, 820, 44, "이렇게 하면", fs=28, color=RED, weight=800, anim="fade"), T(p, 990, 240, 820, 44, "이렇게 바꾼다", fs=28, color=ORG, weight=800, anim="fade")]
    for k, (a, b) in enumerate(bad):
        y = 298 + k * 140
        els += [D.card(p, 110, y, 820, 120, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 30, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 700, 120, a, fs=30, color=INK, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.15),
                T(p, 936, y + 30, 50, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 990, y, 820, 120, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 1020, y, 770, 120, b, fs=30, color=NAVY, weight=700, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "원리는 방향입니다 — 우리 교육생 앞에서 해 보고 고칩니다", 5, y=892)
    return D.slide("donts", els, D.light_bg(n),
        "[클릭] 1~4 줄, 5 결론 띠.\n[근거] 첫째 · 넷째 줄은 앞 장(중복 원리의 한계 · 판마다 다른 숫자)에서. 둘째 줄은 우리 기준. 셋째 줄의 ‘클릭 5번 안팎’은 우리 기준(출처 없음 — 지난 회차 교안의 클릭 수를 따름).\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "효과 크기는 원문 표와 대조했습니다")]
    rows = [("원문 읽음", "Mayer(2023) — Research-Based Principles for Designing Multimedia Instruction · 표 2, 표 3", NAVY),
            ("초록만", "Mayer & Fiorella(2014) — Cambridge Handbook of Multimedia Learning 12장", NAVY),
            ("검색 요약", "PMC 개관 논문 · 대학 교수학습센터의 원리 소개 글", MUT),
            ("우리 기준", "여섯 가지 고르기 · 견본 화면 · 지시어 · ‘한 번에 한 곳’ · ‘클릭 5번 안팎’", MUT),
            ("확인 못 함", "‘읽어 주지 않기’ 값이 판마다 크게 달라진 까닭 · 우리 교육생에게서의 효과", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 250 + k * 108
        els += [D.tag(p, 110, y + 22, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 84, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 94, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 812, 1700, 60, "숫자를 보고서에 옮길 때는 ‘Mayer(2021) 집계, Cohen’s d 중앙값’이라고 함께 적습니다.", fs=24, color=ORG, weight=700, lh=1.4, step=1, anim="fade", delay=0.5))
    els += D.band(p, "다음 회차 후보 — 질문 넣기(인출 연습), 120분 수업의 집중 곡선과 쉬는 시간", 2, y=892)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf\n- https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CD5B7AE1279A9AB81F8EEBB53DBEC86E\n- https://pmc.ncbi.nlm.nih.gov/articles/PMC7940870\n- https://services.dartmouth.edu/TDClient/1806/Portal/KB/PrintArticle?ID=171655\n- https://u.osu.edu/multimedialearning/?p=11\n" + SRCNOTE)


if __name__ == "__main__":
    D.save()
