#!/usr/bin/env python3
# 레퍼런스 066 · 사진 고르고 자르기 — 2026-12-29 (매일 레퍼런스 교안 · 갈래 C 화면 디자인)
# 주의: 이미 올린 뒤에는 다시 돌리지 않는다(웹 편집기에서 고친 내용이 사라진다).
from lib import *

NAME = "디자인 — 사진 고르고 자르기 (066)"
D = Deck("066", "레퍼런스 066 · 사진 고르고 자르기 — 볼 것 하나만 남기는 법",
         "내용이 있는 사진 · 볼 것만 남기는 자르기 · 화질 · 시선 방향 · 3등분 · 사진 위 글자 대비 · 하지 말 것", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; GRN = "#1E7A4C"
SIZE = {"drone-command-1.jpg": (1920, 1080), "mci-cover-bus.jpg": (1672, 941), "drone-fire-wide.jpg": (2000, 955),
        "drone-command-shoulder.jpg": (1920, 1080), "dronecenter-cover-d.jpg": (1920, 1080)}
F1, F2, F3, F4 = "drone-command-1.jpg", "mci-cover-bus.jpg", "drone-fire-wide.jpg", "drone-command-shoulder.jpg"
PIC = "[그림] 화면의 현장 사진은 모두 우리 교안에 쓰던 연출 그림(생성 그림)이다. 실제 사고 사진이 아니다.\n"
SRC = ("[확인 범위] NN/g 두 글(사진 2010 · 사진 위 글자 2015)은 본문을 읽었다. 시선 연구 두 편(Sajjacholapunt · Ball 2014, Palcu 외 2017)은 PMC 에서 초록과 일부 본문, "
       "3등분 연구(Amirshahi 외 2014)는 Crossref 초록을 읽었다. 꾸밈 그림 연구(2012)는 검색 요약이다. 연구는 웹 광고 · 사진 감상을 잰 것이고 소방 교육 슬라이드를 잰 것이 아니다.")


def pic(p, src, x, y, w, h, alt, x0=0, y0=0, cw=None, **kw):
    """사진의 (x0, y0)부터 너비 cw(0~1)만큼을 칸(w×h)에 보여 준다"""
    iw, ih = SIZE[src]; a = iw / ih; A = w / h; fw = min(1, A / a); fh = min(1, a / A)
    cw = cw or fw; z = fw / cw; ch = fh / z
    o = dict(radius=12, zoom=round(z, 4), px=round(100 * x0 / (1 - cw), 2) if cw < .999 else 50, py=round(100 * y0 / (1 - ch), 2) if ch < .999 else 50, alt=alt)
    o.update(kw); return D.I(p, x, y, w, h, "media/" + src, **o)


def frame(p, x, y, w, h, c=ORG, **kw):
    o = dict(stroke=c, sw=6, radius=8, rd=0); o.update(kw); return S(p, x, y, w, h, "transparent", **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 860, 44, "레퍼런스 · 디자인 · 066 · 2026. 12. 29.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 216, 800, 270, "사진 고르고<br>자르기", fs=116, color=WHITE, weight=900, lh=1.14, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 520, 780, 170, "좋은 사진을 찾기 전에,<br>볼 것 하나만 남기고 잘라 냅니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 860, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8),
           pic(p, F1, 960, 230, 850, 478, "공장 화재를 위에서 내려다본 연출 그림", id="whole", br=55),
           pic(p, F1, 960 + 850 * .58, 230 + 478 * .33, 340, 191, "소방차와 물줄기만 남긴 부분", .58, .33, .4, id="cut", stroke=ORG, sw=6, radius=6)]
    return D.slide("cover", els, {"fill": "#0B1B33"}, "[표지] 갈래 C(화면 디자인). 어두운 전체 사진에서 주황 틀 안만 밝다. 이 틀이 뒤의 시연 장에서 그대로 커진다.\n" + PIC + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "사진은 고르기 · 자르기 · 얹기 세 번에 결정됩니다")]
    it = [("고르기", "내용이 있는 사진", "사진을 가렸을 때 정보가<br>줄면 쓰고, 그대로면 뺀다", (F3, 0, 0, None)),
          ("자르기", "볼 것 하나", "말로 할 것만 남기고<br>나머지는 틀 밖으로 보낸다", (F1, .58, .33, .4)),
          ("얹기", "빈 곳에 글자", "글자는 고른 바탕에 놓고<br>대비 4.5 : 1을 넘긴다", (F4, 0, .1, .7))]
    for k, (a, b, d, (src, x0, y0, cw)) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 4
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.6),
                pic(p, src, x + 24, 264, 492, 277, a + " 보기 그림", x0, y0, cw, step=k + 1, anim="fade", delay=0.1, rk=r),
                T(p, x + 36, 566, 460, 44, "%d. %s" % (k + 1, a), fs=28, color=ORG, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x + 36, 614, 480, 70, b, fs=46, color=NAVY, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.25, rk=r + 2),
                T(p, x + 36, 706, 480, 130, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.3, rk=r + 3)]
    els += D.band(p, "사진이 말하는 것과 제목이 말하는 것을 같게 만듭니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 고르기, 2 자르기, 3 얹기, 4 결론 띠.\n[바탕] 고르기 = NN/g 2010(본문), 얹기 = NN/g 2015(본문)의 대비 기준. ‘가렸을 때 정보가 줄면 쓴다’와 ‘볼 것 하나’는 우리 판단이다.\n" + PIC + SRC)


@D.add
def choose(n, N):
    p = "ch"; els = D.chrome(n, N, "기법 ① 고르기") + [D.H1(p, "분위기 사진은 지나치고, 내용 사진은 들여다봅니다")]
    for k, (src, x, nm, t, d, c) in enumerate([("dronecenter-cover-d.jpg", 110, "분위기 사진", "가려도 설명이 달라지지 않는다", "표지 · 장 사이 쉬는 자리에만", MUT),
                                                (F3, 990, "내용 사진", "가리면 상황을 알 수 없다", "가운데 붕괴 · 옥상 불 · 방수 위치가 보인다", ORG)]):
        r = 10 + k * 4
        els += [pic(p, src, x, 236, 820, 391, nm + " 보기", step=k + 1, anim="zoom", dur=0.6, rk=r),
                D.tag(p, x + 20, 256, 190, nm, fill=NAVY if k == 0 else ORG, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 642, 820, 60, t, fs=38, color=NAVY, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.25, rk=r + 2),
                T(p, x, 700, 820, 50, d, fs=28, color=c if k == 0 else INK, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.3, rk=r + 3)]
    els.append(T(p, 110, 776, 1700, 100, "눈 움직임을 잰 조사에서 꾸미기만 한 큰 사진은 <b>아예 무시</b>됐고,<br>제품 · 실제 인물처럼 정보가 있는 사진은 자세히 봤다.", fs=30, color=INK, weight=500, lh=1.6, step=3, anim="fade", rk=30))
    els += D.band(p, "사진을 손으로 가려 보고, 아쉽지 않으면 뺍니다", 4)
    return D.slide("choose", els, D.light_bg(n),
        "[클릭] 1 분위기 사진, 2 내용 사진, 3 조사 결과, 4 결론 띠.\n[출처 · 본문 확인] Jakob Nielsen, NN/g 「Photos as Web Content」(2010. 10. 31.): 순전히 꾸미는 큰 사진은 완전히 무시되는 일이 많고, 제품과 실제 사람 사진은 중요한 내용으로 살펴본다. 누리집을 볼 때의 이야기다.\n"
        "[검색 요약] 꾸밈 그림은 배움에 크게 해롭지도 이롭지도 않았지만, 설명 그림의 효과를 줄였다는 연구(2012, Instructional Science)가 있다 — 원문은 읽지 못했다.\n[우리 판단] ‘손으로 가려 보기’는 우리가 만든 점검법이다.\n" + PIC + SRC)


WX, WY, WW, WH = 110, 236, 1130, 636


@D.add
def cut1(n, N):
    p = "c1"; els = D.chrome(n, N, "시연 1 / 2 · 자르기 전", dark=True) + [D.H1(p, "이 사진에서 무엇을 봐야 합니까?", color=WHITE)]
    els += [pic(p, F1, WX, WY, WW, WH, "공장 화재를 위에서 내려다본 연출 그림 전체", id="whole", rk=10),
            pic(p, F1, WX + WW * .58, WY + WH * .33, WW * .4, WH * .4, "소방차와 물줄기 부분", .58, .33, .4, id="cut", stroke=ORG, sw=6, radius=6, step=2, anim="fade", dur=0.4, rd=0),
            T(p, 1290, 250, 520, 60, "한 장에 든 것", fs=34, color=AMB, weight=800, lh=1.3, rk=11),
            T(p, 1290, 320, 520, 300, "연기 · 옥상 불 · 물줄기 둘<br>소방차 여러 대 · 옆 건물<br>골목 · 호스 · 적재물", fs=36, color=WHITE, weight=600, lh=1.7, step=1, anim="fade", rk=12),
            T(p, 1290, 620, 520, 230, "말하려는 것은 하나<br><b>“물줄기가 두 방향에서<br>들어가고 있다”</b>", fs=36, color=WHITE, weight=500, lh=1.6, step=2, anim="fade", rk=13)]
    els += D.band(p, "먼저 한 문장을 정하고, 그 문장에 든 것만 틀 안에 넣습니다", 3)
    return D.slide("cut1", els, D.dark_bg(),
        "[말할 내용] 3초쯤 두고 “무엇이 보입니까?”라고 묻는다. 답이 제각각 나온다. 사진이 나쁜 것이 아니라 볼 것이 많은 것이다.\n[클릭] 1 한 장에 든 것, 2 말하려는 한 문장 + 주황 틀, 3 결론 띠. 다음 장으로 넘기면 틀 안이 그대로 커진다.\n[우리 판단] ‘한 문장을 먼저 정한다’는 우리 기준이다.\n" + PIC)


@D.add
def cut2(n, N):
    p = "c2"; els = D.chrome(n, N, "시연 2 / 2 · 자른 뒤", dark=True) + [D.H1(p, "물줄기가 두 방향에서 들어가고 있습니다", color=WHITE)]
    els += [pic(p, F1, 1290, WY, 520, 292.5, "자르기 전 전체 그림", id="whole", br=60, rk=11),
            pic(p, F1, WX, WY, WW, WH, "소방차와 물줄기만 크게 자른 그림", .58, .33, .4, id="cut", stroke=ORG, sw=6, radius=6, rk=10),
            frame(p, 1290 + 520 * .58, WY + 292.5 * .33, 208, 117, step=1, anim="fade", sw=5, radius=4),
            T(p, 1290, 552, 520, 110, "전체 사진은 <b>작게 남겨</b><br>어디를 자른 것인지 보여 준다", fs=30, color=WHITE, weight=500, lh=1.55, step=1, anim="fade", rk=12),
            T(p, 1290, 690, 520, 170, "같은 사진을 앞뒤 장에 두고<br>장 넘김을 <b>모핑</b>으로 하면<br>틀 안이 그대로 커진다", fs=30, color=SOFT, weight=500, lh=1.55, step=2, anim="fade", rk=13)]
    els += D.band(p, "제목 · 사진 · 강사의 말이 같은 것을 가리킵니다", 3)
    return D.slide("cut2", els, D.dark_bg(),
        "[말할 내용] 이제 제목만 읽어도 사진에서 볼 곳을 안다. 전체를 버리지 않고 작게 남긴다 — 잘린 곳 밖에 다른 소방차가 더 있다는 것도 말해 준다.\n[클릭] 1 전체에서 자른 자리, 2 만드는 법, 3 결론 띠.\n[코드] 두 장에 같은 id 의 그림(whole · cut), 뒤 장 넘김 = 이어 움직임(morph).\n"
        "[조심] 자른 부분은 가로 768픽셀이라 1,130 칸에서는 1.5배쯤 늘어난다. 화질 이야기는 다음다음 장에서 한다.\n" + PIC, tr="morph", trMs=1100)


@D.add
def three(n, N):
    p = "th"; els = D.chrome(n, N, "기법 ② 자르기") + [D.H1(p, "한 장을 세 가지로 자르면 세 가지 말이 됩니다")]
    it = [("멀리", "연기가 왼쪽을 모두 덮었다", "상황 전체를 알릴 때", (0, 0, None)), ("중간", "물줄기 두 개가 불로 들어간다", "작전을 설명할 때", (.55, .3, .45)), ("가까이", "차 옆에 대원과 호스가 있다", "장비 · 동작을 볼 때", (.66, .56, .22))]
    for k, (a, b, d, (x0, y0, cw)) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 4
        els += [pic(p, F1, x, 240, 540, 380, a + "에서 본 그림", x0, y0, cw, step=k + 1, anim="zoom", dur=0.6, rk=r),
                D.tag(p, x + 18, 258, 120, a, fill=ORG if k == 1 else NAVY, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 640, 540, 56, b, fs=36, color=NAVY, weight=800, lh=1.35, step=k + 1, anim="fade", delay=0.25, rk=r + 2),
                T(p, x, 700, 540, 50, d, fs=28, color=MUT, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.3, rk=r + 3)]
    els += D.band(p, "새 사진을 찾기 전에, 가진 사진을 세 번 잘라 봅니다", 4)
    return D.slide("three", els, D.light_bg(n), "[클릭] 1 멀리, 2 중간, 3 가까이, 4 결론 띠.\n[말할 내용] 세 칸 모두 같은 그림이다. 영화에서 멀리 · 중간 · 가까이 찍는 것과 같다.\n[우리 판단] 이 장의 나눔은 우리 정리다(출처 있는 연구가 아님).\n" + PIC)


@D.add
def pixels(n, N):
    p = "px"; els = D.chrome(n, N, "기법 ③ 화질") + [D.H1(p, "자른 조각이 놓을 칸보다 작으면 흐려집니다")]
    for k, (x, nm, x0, y0, cw, a, b, c) in enumerate([(110, "가로 절반", .48, .3, .5, "1,920의 50% = 960픽셀", "칸 820 → 또렷하다", GRN), (990, "가로 8분의 1", .705, .6, .125, "1,920의 12.5% = 240픽셀", "칸 820 → 3.4배로 늘어나 흐리다", RED)]):
        r = 10 + k * 4
        els += [pic(p, F1, x, 236, 820, 380, nm + "만 자른 그림", x0, y0, cw, step=k + 1, anim="zoom", dur=0.6, rk=r),
                D.tag(p, x + 20, 256, 210, nm, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 632, 820, 50, a, fs=30, color=INK, weight=700, lh=1.4, step=k + 1, anim="fade", delay=0.25, rk=r + 2),
                T(p, x, 682, 820, 56, b, fs=36, color=c, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.3, rk=r + 3)]
    els.append(T(p, 110, 764, 1700, 104, "<b>원본 가로 × 자른 비율 ≥ 놓을 칸의 가로</b><br>칸의 가로는 1,920 화면 기준. 더 큰 화면에서는 그만큼 더 필요하다.", fs=32, color=NAVY, weight=500, align="center", lh=1.55, fill=PALE, radius=12, valign="middle", step=3, anim="fade", rk=30))
    els += D.band(p, "크게 자를 사진은 처음부터 큰 원본으로 받아 둡니다", 4)
    return D.slide("pixels", els, D.light_bg(n), "[클릭] 1 절반, 2 8분의 1, 3 계산식, 4 결론 띠.\n[계산] 1,920 × 0.5 = 960 ≥ 820. 1,920 × 0.125 = 240, 820 ÷ 240 = 3.4배.\n[우리 계산] 식은 픽셀 수를 견준 것이다. 3,840 화면(4K)에서 또렷하려면 두 배가 필요하다. 조금 모자란 정도(1.5배 안팎)는 강의실 뒤에서 잘 티 나지 않지만, 재 본 것은 아니다.\n" + PIC)


@D.add
def gaze(n, N):
    p = "gz"; els = D.chrome(n, N, "기법 ④ 시선 방향") + [D.H1(p, "사진 속 사람이 보는 쪽에 글자를 둡니다")]
    for k, (x, ix, tx, ok) in enumerate([(110, 24, 520, False), (990, 332, 32, True)]):
        r = 10 + k * 4; c = GRN if ok else RED
        els += [D.card(p, x, 236, 820, 400, step=k + 1, anim="rise", dur=0.5, stroke=c, sw=3),
                pic(p, F4, x + ix, 260, 464, 352, "왼쪽을 바라보는 대원의 뒷모습", .42, .1, .58, step=k + 1, anim="fade", delay=0.1, rk=r),
                T(p, x + tx, 300, 276, 190, "지붕 위<br>드론을<br>확인한다", fs=44, color=NAVY, weight=900, lh=1.35, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x + tx, 520, 276, 60, "글자를 본다" if ok else "글자를 등진다", fs=30, color=c, weight=800, lh=1.3, step=k + 1, anim="fade", delay=0.3, rk=r + 2)]
    els.append(T(p, 110, 660, 1700, 210, "광고 화면으로 눈 움직임을 잰 연구 두 편<br>· 얼굴이 제품 쪽을 보면 보는 사람도 <b>제품을 볼 가능성이 커졌다</b> (137명)<br>· 정면을 보는 얼굴은 눈길이 <b>얼굴에 머물러</b> 문구를 기억하는 효과가 약해졌다", fs=30, color=INK, weight=500, lh=1.7, step=3, anim="fade", rk=30))
    els += D.band(p, "사람 · 차 · 물줄기의 방향 끝에 제목을 놓습니다", 4)
    return D.slide("gaze", els, D.light_bg(n),
        "[클릭] 1 등지는 배치, 2 바라보는 배치, 3 연구, 4 결론 띠.\n[출처 · 초록과 방법 확인] Palcu 외(2017), Frontiers in Psychology: 참가자 137명, 얼굴이 제품을 바라보는 배너에서 제품을 볼 가능성과 살 뜻이 커졌다.\n[출처 · 초록 확인] Sajjacholapunt · Ball(2014), Frontiers in Psychology: 눈길을 돌린 얼굴은 배너 · 문구 · 제품으로 눈길을 보냈고, 정면 얼굴은 눈길이 얼굴에 머물러 상표 · 문구 기억의 이득이 약해졌다.\n"
        "[조심] 두 연구는 얼굴이 보이는 광고다. 뒷모습 · 차량 · 물줄기에도 같다는 것은 우리 짐작이다.\n[조심] 방향을 맞추려고 사진을 좌우로 뒤집지 않는다. 글자와 마크가 거꾸로 된다(하지 말 것 장). 글자 자리를 옮긴다.\n" + PIC)


@D.add
def thirds(n, N):
    p = "td"; els = D.chrome(n, N, "기법 ⑤ 자리 잡기", dark=True) + [D.H1(p, "3등분은 규칙이 아니라 빈 곳을 만드는 요령입니다", color=WHITE)]
    for k, (x, x0, y0, nm) in enumerate([(110, .5, .42, "가운데 — 글자 놓을 곳이 없다"), (990, .4, .42, "오른쪽 3분의 1 — 왼쪽이 빈다")]):
        r = 10 + k * 4; W, H = 820, 461
        els += [pic(p, F1, x, 236, W, H, nm, x0 if k == 0 else .27, y0 if k == 0 else .3, .5 if k == 0 else .7, step=k, anim="fade", dur=0.6, rk=r),
                T(p, x, 712, W, 56, nm, fs=34, color=AMB if k else SOFT, weight=800, lh=1.3, step=k, anim="fade", delay=0.2, rk=r + 2)]
        els += [S(p, x + W * j / 3 - 1, 236, 3, H, "#FFFFFF", shape="rect", radius=0, op=.7, rd=0, step=max(1, k), anim="wipe", dur=0.5) for j in (1, 2)]
        els += [S(p, x, 236 + H * j / 3 - 1, W, 3, "#FFFFFF", shape="rect", radius=0, op=.7, rd=0, step=max(1, k), anim="wipe", dur=0.5) for j in (1, 2)]
    els.append(T(p, 1010, 258, 246, 120, "제목이<br>들어갈 자리", fs=36, color=WHITE, weight=900, lh=1.35, step=2, anim="fade", rk=18))
    els.append(T(p, 110, 786, 1700, 96, "30명에게 사진을 평가하게 하니, 3등분을 지켰다는 점수는 <b>아름답다는 점수와 약하게만</b> 이어졌다.<br>주인공이 가운데 있어도 틀린 것은 아니다.", fs=29, color=SOFT, weight=500, lh=1.6, step=3, anim="fade", rk=30))
    els += D.band(p, "글자가 들어갈 쪽을 먼저 비우고, 주인공을 반대쪽에 둡니다", 4)
    return D.slide("thirds", els, D.dark_bg(),
        "[클릭] 1 오른쪽 사진과 3등분 선, 2 빈 곳에 글자, 3 연구, 4 결론 띠.\n[출처 · 초록 전문] Amirshahi 외(2014), Art & Perception 「Evaluating the Rule of Thirds in Photographs and Paintings」: 30명 평가. 아름다움 점수는 사람이 매긴 3등분 점수와 약하게만, 계산한 값과는 전혀 이어지지 않았다. 뛰어난 사진과 그림 묶음에서 3등분은 거의 구실을 하지 않는 것으로 보였다.\n"
        "[검색 요약] 풍경 사진에서는 지평선 자리가 영향을 준다는 연구도 있어 결과가 한쪽으로만 모이지는 않는다.\n[우리 판단] ‘빈 곳을 만드는 요령’은 우리 풀이다.\n" + PIC)


@D.add
def ontext(n, N):
    p = "ot"; els = D.chrome(n, N, "기법 ⑥ 사진 위 글자") + [D.H1(p, "사진 위 글자는 바탕을 고친 뒤에 올립니다")]
    it = [("그대로", "1.4 : 1", "흰 글자가 연기에 묻힌다", WHITE, None, RED), ("뒤를 어둡게", "5.7 : 1", "남색을 60% 깔았다", WHITE, .6, GRN), ("글자색을 바꿈", "5.5 : 1", "밝은 사진에는 남색 글자", NAVY, None, GRN)]
    for k, (a, v, d, fc, ov, c) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5
        els += [pic(p, F4, x, 236, 540, 330, a + " 보기", 0, .14, .8, step=k + 1, anim="fade", rk=r)]
        if ov: els.append(S(p, x, 236, 540, 330, NAVY, radius=12, op=ov, rd=0, step=k + 1, anim="fade", delay=0.2))
        els += [T(p, x + 30, 300, 330, 150, "지붕 위<br>불씨를 찾는다", fs=42, color=fc, weight=800, lh=1.4, step=k + 1, anim="fade", delay=0.3, rk=r + 1, rd=0),
                T(p, x, 584, 540, 46, a, fs=30, color=MUT, weight=800, lh=1.3, step=k + 1, anim="fade", rk=r + 2),
                T(p, x, 628, 540, 90, v, fs=64, color=c, weight=900, lh=1.3, step=k + 1, anim="fade", delay=0.2, rk=r + 3),
                T(p, x, 720, 540, 50, d, fs=29, color=INK, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.25, rk=r + 4)]
    els.append(T(p, 110, 792, 1700, 90, "숫자는 글자 자리에서 <b>가장 안 보이는 곳</b>의 밝기 차이다. 기준은 4.5 : 1, 큰 글자는 3 : 1.<br>글자는 연기 · 하늘 · 벽처럼 고른 곳, 사진의 가장자리에 놓는다.", fs=28, color=INK, weight=500, lh=1.6, step=4, anim="fade", rk=40))
    els += D.band(p, "그림자로 버티지 말고, 바탕을 어둡게 하거나 글자색을 바꿉니다", 5)
    return D.slide("ontext", els, D.light_bg(n),
        "[클릭] 1 그대로, 2 어둡게, 3 글자색, 4 읽는 법, 5 결론 띠.\n[우리 계산] 이 그림의 글자 둘레(왼쪽 2~42%, 위 20~62%)를 80×60칸으로 나눠 WCAG 식으로 잰 최저값: 흰 글자 1.40, 남색 #0B1B33 을 60% 깔면 5.70, 남색 글자 5.52. 중간값은 1.80 · 6.62 · 9.58.\n"
        "[출처 · 본문 확인] Aurora Harley, NN/g 「Ensure High Contrast for Text Over Images」(2015. 10. 18.): 글자 대비 4.5:1, 큰 글자(18포인트 또는 굵은 14포인트 이상) 3:1. 어둡게 덮기 · 흐리게 하기 · 아래쪽만 어둡게 · 반투명 상자를 권하고, 글자를 사진 가장자리에 두면 손대는 곳이 줄어든다고 한다. 바탕 기준은 W3C WCAG.\n"
        "[더 볼 곳] 색과 대비는 레퍼런스 010 에 자세히 있다.\n" + PIC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "보기 좋게 만들려다 사실이 바뀌면 안 됩니다")]
    it = [("늘려서 맞추기", "차와 사람이 납작해진다.<br>늘리지 말고 자른다.", "stretch"), ("좌우 뒤집기", "글자 · 소방마크 · 차량 방향이<br>거꾸로 된다.", "flip"), ("불리한 곳 잘라 내기", "차가 여러 대인데 한 대만 온<br>것처럼 보인다. 전체도 보인다.", "lie")]
    for k, (a, d, t) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 3
        if t == "stretch": im = D.I(p, x, 320, 540, 180, "media/" + F2, fit="fill", radius=12, alt="위아래로 눌려 납작해진 구급 현장 그림")
        elif t == "flip": im = pic(p, F2, x, 240, 540, 340, "좌우가 뒤집혀 119 글자가 거꾸로 된 그림", .3, .2, .4, flip=1)
        else: im = pic(p, F1, x, 240, 540, 340, "소방차 한 대만 남긴 그림", .64, .53, .24)
        im.update(step=k + 1, anim="fade", dur=0.5, rk=r)
        els += [im, T(p, x, 600, 540, 60, a, fs=38, color=RED, weight=900, lh=1.3, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 664, 540, 110, d, fs=29, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25, rk=r + 2)]
    els.append(T(p, 110, 794, 1700, 90, "실제 현장 사진은 <b>얼굴 · 차량 번호 · 상호 · 주소</b>를 먼저 가리고, 출처와 써도 되는지를 확인한다.<br>잘라서 안 보이게 한 것도 원본 파일에는 남아 있다.", fs=28, color=INK, weight=500, lh=1.6, step=4, anim="fade", rk=40))
    els += D.band(p, "자른 사진 옆에 “전체 중 일부”라고 말할 수 있어야 합니다", 5)
    return D.slide("donts", els, D.light_bg(n), "[클릭] 1 늘리기, 2 뒤집기, 3 불리한 곳 자르기, 4 실제 사진을 쓸 때, 5 결론 띠.\n[우리 판단] 이 장은 우리 기준이다. 개인정보 · 저작권은 자료마다 따로 확인한다.\n[알아 둘 것] TAESTEP 의 자르기는 보여 주는 곳만 바꾼다. 원본 그림 파일은 그대로 저장된다 — 가려야 할 것이 있으면 올리기 전에 원본에서 지운다. 뒤집은 그림은 보여 줄 곳이 가로 가운데(50)일 때만 틀에 꽉 찬다.\n" + PIC)


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "“예쁘게” 대신 볼 것과 자리를 적습니다")]
    it = [("자르기", "이 장의 메시지는 ‘물줄기가 두 방향’이야.<br>소방차 · 물줄기 · 불만 남기고 자르고,<br>전체 사진은 오른쪽에 작게 남겨 줘."),
          ("고르기", "이 장의 사진을 가려도 설명이 되는지 봐 줘.<br>되면 빼고, 안 되면 사진이 보여 주는 것을<br>제목 한 문장으로 바꿔 줘."),
          ("글자 얹기", "글자는 연기 쪽 빈 곳에만 놓아 줘.<br>대비를 재서 4.5 : 1이 안 되면<br>바탕을 어둡게 하고 숫자를 알려 줘."),
          ("그림 새로 받기", "주인공은 오른쪽 3분의 1, 왼쪽은 비워 줘.<br>사람은 왼쪽을 보게. 글자 없이,<br>가로 1,920 이상.")]
    for k, (a, t) in enumerate(it):
        x = 110 + k % 2 * 860; y = 236 + k // 2 * 324; r = 10 + k * 2
        els += [D.tag(p, x, y, 220, a, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade", rk=r),
                D.code(p, x, y + 52, 840, 240, t, fs=30, step=k + 1, anim="rise", dur=0.5, valign="middle", rk=r + 1)]
    els += D.band(p, "볼 것 · 자리 · 숫자 세 가지를 적으면 다시 고칠 일이 줄어듭니다", 5)
    return D.slide("prompts", els, D.light_bg(n), "[클릭] 1~4 지시문 네 가지, 5 결론 띠.\n[쓰는 법] 따옴표 안 메시지와 물건 이름만 바꿔 쓴다. 넷째는 Codex · ChatGPT 에 그림을 새로 부탁할 때 쓰는 조각이다. 소방 복장 · 차량은 우리 고정 문구를 함께 붙인다.\n[우리 판단] 지시문은 우리가 쓴 것이고, 넷째로 그림을 만들어 보지는 않았다.\n")


@D.add
def how(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "자르기는 그림을 더블클릭하면 시작됩니다")]
    it = [("그림을 더블클릭", "자르기 상태가 된다. 오른쪽 칸의 [자르기] 단추도 같다."), ("그림을 끌기", "틀은 그대로 있고, 보여 줄 곳만 움직인다."),
          ("[확대 · 모양 틀] 펼치기", "확대를 올려 주인공을 키운다. 테두리 점으로 틀 크기를 바꾼다."), ("[보정] 펼치기", "글자를 얹을 사진은 밝기를 낮춘다. 100에서 50쯤부터 본다."),
          ("장을 복제하고 크게", "뒤 장에서 자른 그림을 키우고, 장 넘김을 이어 움직임(모핑)으로 고른다.")]
    for k, (a, b) in enumerate(it):
        y = 236 + k * 130; r = 10 + k * 3
        els += [S(p, 110, y + 18, 72, 72, ORG if k == 0 else NAVY, str(k + 1), fs=34, weight=900, shape="ellipse", step=k + 1, anim="pop", dur=0.35, rd=0),
                T(p, 214, y, 560, 108, a, fs=36, color=NAVY, weight=800, valign="middle", lh=1.3, step=k + 1, anim="fade", rk=r),
                T(p, 790, y, 1020, 108, b, fs=30, color=INK, weight=500, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=0.1, rk=r + 1)]
        if k < 4: els.append(S(p, 110, y + 118, 1700, 2, LINE, shape="rect", radius=0, rd=0, step=k + 1, anim="wipe", dur=0.4))
    els += D.band(p, "원본은 그대로 남아 있어 언제든 다시 자를 수 있습니다", 6)
    return D.slide("how", els, D.light_bg(n), "[클릭] 1~5 순서, 6 결론 띠.\n[코드] 그림 요소의 zoom(배율) · px · py(보여 줄 곳 %), 보정 br(밝기). 앞뒤 장의 같은 id + 장의 tr: morph.\n[확인] 단추 이름은 2026. 12. 29. 편집 화면 코드에서 확인했다. 앱이 바뀌면 달라질 수 있다.\n")


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처와 확인 범위") + [D.H1(p, "어디까지 읽고 확인했는지 적어 둡니다")]
    rows = [("본문 확인", "NN/g 「Photos as Web Content」(2010) · 「Ensure High Contrast for Text Over Images」(2015)"),
            ("초록 · 일부", "Palcu 외(2017) · Sajjacholapunt, Ball(2014) — 광고 속 얼굴의 시선, Frontiers in Psychology"),
            ("초록", "Amirshahi 외(2014) — 3등분 규칙 평가, Art &amp; Perception"),
            ("검색 요약", "꾸밈 그림과 배움(2012, Instructional Science) — 원문은 열리지 않았다"),
            ("우리 계산", "사진 위 글자 대비(1.4 · 5.7 · 5.5)와 자른 조각의 픽셀 수"),
            ("우리 판단", "가려 보기 · 한 문장 먼저 · 세 거리 · 하지 말 것 · 지시문")]
    for k, (a, b) in enumerate(rows):
        y = 236 + k * 106; r = 10 + k * 2
        els += [T(p, 110, y, 260, 90, a, fs=28, color=ORG if k == 0 else NAVY, weight=800, valign="middle", lh=1.3, rk=r, anim="fade", delay=k * 0.08),
                T(p, 390, y, 1420, 90, b, fs=28, color=INK, weight=500, valign="middle", lh=1.45, rk=r + 1, anim="fade", delay=k * 0.08)]
        if k < 5: els.append(S(p, 110, y + 97, 1700, 2, LINE, shape="rect", radius=0, rd=0))
    els += D.band(p, "연구는 누리집과 광고를 잰 것입니다 — 우리 강의에서 본 것이 먼저입니다", 1)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\nhttps://www.nngroup.com/articles/photos-as-web-content/\nhttps://www.nngroup.com/articles/text-over-images/\nhttps://pmc.ncbi.nlm.nih.gov/articles/PMC5454066/\nhttps://pmc.ncbi.nlm.nih.gov/articles/PMC3941030/\nhttps://doi.org/10.1163/22134913-00002024\nhttps://doi.org/10.1007/s11251-012-9256-z\n"
        "[확인 필요] 소방 교육 슬라이드에서 사진을 자르면 더 잘 기억하는지는 잰 연구를 찾지 못했다.\n" + PIC + SRC)


D.save()
