#!/usr/bin/env python3
# 레퍼런스 069 · 끊김 없이 도는 영상 — 2026-12-30 (매일 레퍼런스 교안 · 갈래 A AI 모션 · 영상)
# 주의: 이미 올린 뒤에는 다시 돌리지 않는다(웹 편집기에서 고친 내용이 사라진다).
from lib import *

NAME = "움직임 — 끊김 없이 도는 영상 (069)"
D = Deck("069", "레퍼런스 069 · 끊김 없이 도는 영상 — 처음과 끝을 잇는 세 가지 방법",
         "이음매 보는 눈 · 처음과 끝 같은 그림 · 앞뒤 겹치기 · 도착한 뒤부터 되풀이 · 두 그림 사이 잇기 · 재는 법 · 지시문", NAME, name=NAME)
T, S = D.T, D.S
_band = D.band


def band(p, t, step):
    b = _band(p, t, step); b[1]["rk"] = 99; return b


D.band = band
SOFT = "#C9D3E3"; AMB = "#FFB37A"; RED = "#C0392B"; GRN = "#1E7A4C"
V = {"fire": ("dronecenter-v-fire-k", "dronecenter-v-fire-k.webp"), "case": ("tongje-v-case-k", "tongje-v-case-k-p.webp"),
     "go": ("command-v-go-b", "command-v-go-p-b.webp"), "now": ("command-v-now-v3-b", "command-v-now-v3-b.webp"), "map": ("tongje-v-ch5", "tongje-v-ch5-p.webp")}
PIC = "[그림] 화면의 영상과 그림은 모두 우리 교안에 쓰던 연출(생성 · 제작) 영상이다. 실제 사고 영상이 아니다.\n"
MEAS = ("[잰 방법] 영상을 가로 192 · 세로 108 칸의 흑백으로 줄이고, 마지막 장면과 다시 시작하는 장면의 밝기 차이를 칸마다 구해 평균했다(0~255). "
        "‘보통’은 멈춘 장면을 뺀 이웃 장면끼리의 같은 차이다. 2026-12-30 우리 저장소 파일로 쟀다. 사람이 느끼는 정도를 잰 것은 아니다.\n")
SRC = ("[확인 범위] Video textures(2000)와 Automated video looping(2013)은 OpenAlex 초록, Mobius(2025)는 arXiv 초록을 읽었다. 배경 연구(Catrysse 외 2023, 47명, 14~17세)는 PMC 본문을 받아 초록과 결론을 읽었다. "
       "WCAG 2.2.2 는 W3C 해설 원문을 읽었다. Veo · Luma · Kling · Runway 의 기능은 검색 요약이다(공식 문서는 이 작업 환경에서 열리지 않았다).")


def vid(p, k, x, y, w, h, alt, loop=True, at=0, **kw):
    o = dict(radius=12, alt=alt, vsrc="media/%s.mp4" % V[k][0], loop=loop)
    if at: o["loopAt"] = at
    o.update(kw); return D.I(p, x, y, w, h, "media/" + V[k][1], **o)


@D.add
def cover(n, N):
    p = "cv"
    els = [D.I(p, 0, 0, 1920, 1080, "media/tongje-v-cover-b-k-p.webp", radius=0, alt="비 오는 밤 현장에서 무전하는 지휘관 뒷모습 연출 그림"),
           T(p, 110, 150, 860, 44, "레퍼런스 · 움직임 · 069 · 2026. 12. 30.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 216, 800, 270, "끊김 없이<br>도는 영상", fs=112, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 520, 640, 170, "처음과 끝을 이어<br>다시 시작한 티를 없앱니다", fs=36, color=SOFT, weight=500, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 700, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": "#05080F"}, "[표지] 갈래 A(AI 모션 · 영상). 표지는 멈춘 그림이다. 이 그림의 영상판은 통제단 교안 표지에서 끊김 없이 돈다.\n" + PIC + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "끊김을 없애는 길은 세 가지입니다")]
    it = [("같은 그림", "처음 = 끝", "AI에게 첫 장면과<br>끝 장면을 같은 그림으로 준다", "새로 만들 때", "map"),
          ("겹치기", "끝에 처음을 포갠다", "마지막 1초 위로<br>첫 1초가 서서히 나타난다", "이미 만든 영상", "fire"),
          ("도착 뒤 반복", "앞은 한 번만", "이동은 한 번 보여 주고<br>도착한 뒤만 되풀이한다", "이동하는 영상", "go")]
    for k, (a, b, d, w, src) in enumerate(it):
        x = 110 + k * 580; r = 10 + k * 5
        els += [D.card(p, x, 240, 540, 620, step=k + 1, anim="rise", dur=0.6),
                D.I(p, x + 24, 264, 492, 250, "media/" + V[src][1], radius=12, alt=a + " 보기 그림", step=k + 1, anim="fade", delay=0.1, rk=r),
                T(p, x + 36, 540, 470, 44, "%d. %s" % (k + 1, a), fs=28, color=ORG, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x + 36, 588, 480, 64, b, fs=42, color=NAVY, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.25, rk=r + 2),
                T(p, x + 36, 670, 480, 100, d, fs=29, color=INK, weight=500, lh=1.5, step=k + 1, anim="fade", delay=0.3, rk=r + 3),
                T(p, x + 36, 792, 480, 44, "→ " + w, fs=27, color=MUT, weight=700, lh=1.3, step=k + 1, anim="fade", delay=0.35, rk=r + 4)]
    els += D.band(p, "새로 만들면 1번, 이미 있으면 2번, 차가 달려오면 3번입니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 같은 그림, 2 겹치기, 3 도착 뒤 반복, 4 결론 띠.\n[바탕] 1번은 영상 생성 도구들의 첫 · 끝 장면 기능(검색 요약), 2번은 Video textures(2000) 때부터 쓰인 생각(비슷한 장면으로 잇고 섞기), 3번은 우리 앱에 이미 있는 기능이다.\n" + PIC + SRC)


@D.add
def seam(n, N):
    p = "se"; els = D.chrome(n, N, "이음매 보기 · 시연") + [D.H1(p, "불꽃이 갑자기 바뀌는 순간이 이음매입니다")]
    for k, (src, t, a, c, d) in enumerate([("fire", "이음매가 보인다", "21.0", RED, "6초마다 불꽃 모양이 툭 바뀐다"), ("case", "이음매가 안 보인다", "0.6", GRN, "9초마다 돌지만 언제 돌았는지 모른다")]):
        x = 110 + k * 870; r = 10 + k * 5
        els += [vid(p, src, x, 236, 830, 440, t, step=k + 1, anim="fade", dur=0.6, rk=r, stroke=c, sw=4),
                D.tag(p, x + 20, 256, 300, t, fill=c, step=k + 1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 696, 830, 96, "<span style=\"font-size:.42em;font-weight:700\">끝과 처음의 밝기 차이</span> " + a, fs=76, color=c, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.3, rk=r + 2),
                T(p, x, 800, 830, 48, d, fs=30, color=INK, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.4, rk=r + 3)]
    els += D.band(p, "영상이 한 바퀴 돌 때까지 지켜봐야 이음매가 보입니다", 3)
    return D.slide("seam", els, D.light_bg(n), "[클릭] 1 왼쪽 — 6초를 기다려 불꽃이 툭 바뀌는 것을 본다. 2 오른쪽 — 9초마다 돈다. 3 결론 띠.\n[숫자] 끝 → 처음 차이 21.0 과 0.6. 두 영상 모두 보통 장면끼리의 차이는 0.8 안팎이다. 왼쪽은 보통의 약 28배, 오른쪽은 보통보다 작다.\n" + MEAS + PIC)


@D.add
def sort_(n, N):
    p = "so"; els = D.chrome(n, N, "만들기 전에 가르기") + [D.H1(p, "계속 도는 것과 한 번만 가는 것을 먼저 나눕니다")]
    cols = [("계속 돌아도 된다", GRN, ["연기 · 불빛 · 물결", "비 · 눈 · 안개", "경광등 · 화면 깜빡임", "천천히 숨 쉬는 사람"], "언제 끊어도 비슷해 잇기 쉽다"),
            ("한 번만 간다", ORG, ["달려오는 소방차", "문을 열고 들어가기", "무너지는 건물", "다가가는 카메라"], "처음으로 돌아가면 말이 안 된다")]
    for k, (t, c, li, d) in enumerate(cols):
        x = 110 + k * 870; r = 10 + k * 4
        els += [D.card(p, x, 240, 830, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 48, 276, 740, 70, t, fs=46, color=c, weight=900, lh=1.2, step=k + 1, anim="fade", delay=0.15, rk=r),
                T(p, x + 48, 376, 740, 320, "<br>".join(li), fs=38, color=INK, weight=600, lh=2, step=k + 1, anim="fade", delay=0.25, rk=r + 1),
                T(p, x + 48, 742, 740, 56, d, fs=29, color=MUT, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.35, rk=r + 2)]
    els += D.band(p, "한 번 가는 장면은 억지로 돌리지 말고 도착에서 멈추거나 도착 뒤만 돌립니다", 3)
    return D.slide("sort", els, D.light_bg(n), "[클릭] 1 계속 도는 것, 2 한 번만 가는 것, 3 결론 띠.\n[바탕] 이렇게 가른 것은 우리 판단이다. 2013년 연구(Liao 외)는 풀 · 물결 · 나무처럼 되풀이할 수 있는 곳만 골라 움직이고 나머지는 멈춰 두는 방법을 보였다(초록).\n" + SRC)


@D.add
def same(n, N):
    p = "sa"; els = D.chrome(n, N, "방법 ① 같은 그림") + [D.H1(p, "첫 장면과 끝 장면에 같은 그림을 넣습니다")]
    im = "media/" + V["map"][1]
    els += [D.I(p, 110, 250, 480, 270, im, id="sa-a", alt="첫 장면", step=1, anim="fade", stroke=ORG, sw=5, rk=10),
            D.L(p, 610, 385, 90, 0, step=1, anim="wipe", delay=0.3, rk=11),
            vid(p, "map", 720, 250, 480, 270, "가운데 움직임", step=1, anim="fade", delay=0.4, rk=12),
            D.L(p, 1220, 385, 90, 0, step=1, anim="wipe", delay=0.6, rk=13),
            D.I(p, 1330, 250, 480, 270, im, id="sa-b", alt="끝 장면", step=1, anim="fade", delay=0.7, stroke=ORG, sw=5, rk=14)]
    for x, t in ((110, "첫 장면"), (720, "사이는 AI가 채운다"), (1330, "끝 장면 = 같은 그림")):
        els.append(T(p, x, 532, 480, 46, t, fs=30, color=NAVY, weight=800, align="center", lh=1.3, step=1, anim="fade", delay=0.6, rk=15))
    rows = [("Veo 3.1", "첫 장면 · 끝 장면을 따로 넣는 칸이 있다"), ("Luma Ray", "‘반복(loop)’ 켜기가 따로 있다"), ("Kling", "첫 · 끝 장면을 받는 판이 있다")]
    for k, (a, b) in enumerate(rows):
        y = 610 + k * 84
        els += [S(p, 110, y, 1700, 72, WHITE, radius=12, stroke=LINE, sw=2, step=2, anim="rise", delay=k * .12, rk=20 + k * 3),
                T(p, 146, y, 300, 72, a, fs=32, color=ORG, weight=900, valign="middle", lh=1.2, step=2, anim="fade", delay=.1 + k * .12, rk=21 + k * 3),
                T(p, 460, y, 1300, 72, b, fs=30, color=INK, weight=600, valign="middle", lh=1.2, step=2, anim="fade", delay=.15 + k * .12, rk=22 + k * 3)]
    els += D.band(p, "같은 그림을 두 번 넣고, 카메라는 고정이라고 적습니다", 3)
    return D.slide("same", els, D.light_bg(n), "[클릭] 1 첫 · 사이 · 끝, 2 도구, 3 결론 띠.\n[확인 필요] 도구 기능은 검색 요약이다. 판마다 다르고 자주 바뀌므로 쓰기 전에 그 화면에 ‘끝 장면(End frame · Last frame)’ 칸이 있는지 본다. Luma 새 판은 반복 켜기와 끝 장면을 함께 못 쓴다는 안내가 있다(제3자 문서). 첫 · 끝이 같아도 움직임의 방향이나 빠르기가 다르면 살짝 걸릴 수 있다.\n[돈] 만들기 전에 예상 크레딧을 보고, 싼 시안부터 만든다. 이 교안은 영상을 새로 만들지 않았다.\n" + PIC + SRC)


@D.add
def overlap(n, N):
    p = "ov"; els = D.chrome(n, N, "방법 ② 겹치기") + [D.H1(p, "첫 1초를 떼어 끝 1초 위에 포갭니다")]
    w = 250
    els.append(T(p, 110, 232, 900, 44, "원래 영상 6초", fs=30, color=MUT, weight=700, lh=1.3, step=1, anim="fade", rk=9))
    for k in range(6):
        first = k == 0
        els.append(S(p, 110 + k * (w + 10), 284, w, 100, ORG if first else NAVY, "%d초" % (k + 1), fs=34, weight=800, radius=10, step=1, anim="rise", delay=k * .07, rk=10 + k))
    els.append(T(p, 110, 424, 1200, 44, "고친 영상 5초 — 2초에서 시작해 1초로 끝난다", fs=30, color=MUT, weight=700, lh=1.3, step=2, anim="fade", rk=19))
    for k in range(5):
        els.append(S(p, 110 + k * (w + 10), 540, w, 100, NAVY, "%d초" % (k + 2), fs=34, weight=800, radius=10, step=2, anim="rise", delay=k * .07, rk=20 + k))
    x5 = 110 + 4 * (w + 10)
    els += [S(p, x5, 462, w, 96, ORG, "1초", fs=34, weight=800, radius=10, step=2, anim="drop", dur=0.7, delay=.6, rk=30),
            T(p, x5 + w + 30, 478, 400, 170, "여기서<br>서서히 바뀐다", fs=32, color=ORG, weight=800, lh=1.45, valign="middle", step=2, anim="fade", delay=1, rk=31)]
    for k, (a, b, c) in enumerate([("그냥 되풀이", "21.0", RED), ("1초 겹친 뒤", "2.0", GRN), ("보통 장면끼리", "0.8", MUT)]):
        x = 110 + k * 580
        els += [D.card(p, x, 690, 540, 170, step=3, anim="rise", delay=k * .12, rk=40 + k * 3),
                T(p, x + 32, 690, 260, 170, a, fs=30, color=INK, weight=700, valign="middle", lh=1.3, step=3, anim="fade", delay=.1 + k * .12, rk=41 + k * 3),
                T(p, x + 290, 690, 220, 170, b, fs=70, color=c, weight=900, align="right", valign="middle", lh=1.1, step=3, anim="fade", delay=.15 + k * .12, rk=42 + k * 3)]
    els += D.band(p, "이미 있는 영상은 새로 만들지 않고 1초를 겹쳐 고칩니다", 4)
    return D.slide("overlap", els, D.light_bg(n), "[클릭] 1 원래 6초, 2 첫 1초를 끝에 포갠 5초, 3 잰 값, 4 결론 띠.\n[숫자] 3장 왼쪽 불 영상에 실제로 해 본 값이다. 끝 → 처음 차이가 21.0 에서 2.0 으로 줄었다. 0.8 까지는 아니어서 자세히 보면 조금 남는다. 고친 영상은 시험만 하고 저장소에 넣지 않았다.\n[주의] 카메라가 움직이거나 사람이 걷는 영상을 겹치면 유령처럼 둘로 보인다. 연기 · 불 · 물에 쓴다.\n" + MEAS + SRC)


@D.add
def arrive(n, N):
    p = "ar"; els = D.chrome(n, N, "방법 ③ 도착 뒤 반복 · 시연") + [D.H1(p, "달려오는 장면은 한 번, 도착한 뒤만 되풀이합니다")]
    for k, (t, a, c, d, kw) in enumerate([("처음부터 되풀이", "34.7", RED, "11초마다 화면이 확 당겨진다", {}), ("5초 자리부터 되풀이", "3.6", GRN, "넓은 화면 그대로 계속 달린다", dict(loop=False, at=5))]):
        x = 110 + k * 870; r = 10 + k * 5
        els += [vid(p, "go", x, 236, 830, 467, t, step=1, anim="fade", dur=0.6, rk=r, stroke=c, sw=4, **kw),
                D.tag(p, x + 20, 256, 330, t, fill=c, step=1, anim="fade", delay=0.2, rk=r + 1),
                T(p, x, 720, 830, 80, "<span style=\"font-size:.45em;font-weight:700\">끝과 다시 시작하는 곳의 차이</span> " + a, fs=66, color=c, weight=900, lh=1.2, step=2, anim="fade", rk=r + 2),
                T(p, x, 808, 830, 48, d, fs=30, color=INK, weight=600, lh=1.4, step=2, anim="fade", delay=0.1, rk=r + 3)]
    els += D.band(p, "설명이 길어져도 화면이 처음으로 돌아가지 않습니다", 3)
    return D.slide("arrive", els, D.light_bg(n), "[클릭] 1 두 영상 함께 — 같은 파일이다. 11초를 기다리면 왼쪽만 처음으로 튄다. 2 잰 값, 3 결론 띠.\n[숫자] 이 영상은 화면이 계속 흘러 보통 장면끼리의 차이가 4.9 다. 오른쪽 3.6 은 그보다 작다.\n[지시어] 끝나면 5초 자리부터 되풀이(loop 끄기 · loopAt 5).\n" + MEAS + PIC)


@D.add
def bridge(n, N):
    p = "br"; els = D.chrome(n, N, "응용 · 두 그림 사이 잇기") + [D.H1(p, "처음과 끝을 다르게 주면 ‘상황이 바뀌는’ 영상이 됩니다")]
    els += [vid(p, "now", 110, 236, 1080, 608, "빈 도로에 소방차가 도착해 방수를 시작하는 연출 영상", loop=False, at=10, step=1, anim="fade", dur=0.6, rk=10)]
    for k, (a, b) in enumerate([("처음", "빈 도로와 연기"), ("사이", "차가 와서 서고<br>대원이 내린다"), ("끝", "물이 나가고<br>그 장면이 계속 돈다")]):
        y = 236 + k * 208
        els += [D.card(p, 1230, y, 580, 192, step=k + 1, anim="rise", delay=.2 if k == 0 else 0, rk=20 + k * 3),
                T(p, 1262, y, 130, 192, a, fs=40, color=ORG, weight=900, valign="middle", lh=1.2, step=k + 1, anim="fade", delay=.25, rk=21 + k * 3),
                T(p, 1400, y, 390, 192, b, fs=34, color=INK, weight=700, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.3, rk=22 + k * 3)]
    els += D.band(p, "시작 그림과 도착 그림을 먼저 정하고, 그 사이만 맡깁니다", 4)
    return D.slide("bridge", els, D.light_bg(n), "[클릭] 1 영상과 ‘처음’, 2 사이, 3 끝, 4 결론 띠. 영상은 16초이고 끝나면 10초 자리부터 되풀이한다.\n[밝힘] 이 영상은 우리 도구로 만든 것이다. 첫 · 끝 장면을 AI 에 넣어 만든 결과가 아니라 ‘이런 모양이 된다’는 보기다.\n[요령] 두 그림의 카메라 자리와 밝기가 같아야 사이가 자연스럽다(여러 안내 글의 공통된 말 · 검색 요약).\n" + PIC + SRC)


@D.add
def calm(n, N):
    p = "cm"; els = D.chrome(n, N, "글자 옆에 둘 때") + [D.H1(p, "매끄럽게 돌아도 눈은 끌려갑니다")]
    els += [vid(p, "case", 110, 236, 820, 461, "글자 옆에서 도는 배경 영상 보기", rk=10),
            T(p, 110, 716, 820, 130, "이 영상 옆에서 오른쪽 글을 읽어 보세요.<br>눈이 몇 번이나 왼쪽으로 갔나요?", fs=30, color=INK, weight=600, lh=1.5, step=1, anim="fade", rk=11)]
    for k, (a, b) in enumerate([("47명 실험", "교육 영상의 배경이 단순할 때<br>중요한 곳을 더 잘 봤다"), ("점수는?", "차이가 뚜렷하지 않았다<br>(통계로 확인되지 않음)"), ("5초 기준", "저절로 5초 넘게 움직이면<br>멈출 방법을 두라 (웹 접근성)")]):
        y = 236 + k * 208
        els += [D.card(p, 970, y, 840, 192, step=k + 2, anim="rise", rk=20 + k * 3),
                T(p, 1006, y, 230, 192, a, fs=36, color=ORG, weight=900, valign="middle", lh=1.25, step=k + 2, anim="fade", delay=.1, rk=21 + k * 3),
                T(p, 1250, y, 540, 192, b, fs=31, color=INK, weight=600, valign="middle", lh=1.5, step=k + 2, anim="fade", delay=.15, rk=22 + k * 3)]
    els += D.band(p, "읽을 글이 있는 장에서는 영상을 멈추거나 아주 느리게 둡니다", 5)
    return D.slide("calm", els, D.light_bg(n), "[클릭] 1 해 보기, 2 실험, 3 점수, 4 5초 기준, 5 결론 띠.\n[출처] Catrysse 외(2023): 14~17세 47명을 단순 · 어울리는 · 동떨어진 배경으로 나눠 눈 움직임을 쟀다. 단순한 배경이 가장 덜 방해됐다. 동떨어진 배경의 점수 손해는 통계로 확인되지 않았다. 이 실험은 말하는 사람 뒤의 배경을 견준 것이고, 도는 영상 배경을 잰 것이 아니다.\nWCAG 2.2.2: 저절로 시작 · 5초 넘게 · 다른 내용과 함께 보일 때 멈추기 · 숨기기를 두라는 웹 기준이다. 발표 화면에 의무로 적용된다는 뜻은 아니다.\n" + PIC + SRC)


@D.add
def measure(n, N):
    p = "ms"; els = D.chrome(n, N, "우리 영상 재 보기") + [D.H1(p, "막대가 길면 그대로 돌리지 않습니다")]
    rows = [("드론 열화상 비행", 51.6, "끄기"), ("소방차 이동", 34.7, "도착 뒤만"), ("큰불 전경", 21.0, "겹치기"), ("어두운 건물 화재", .6, "그대로"), ("통제단 표지", .3, "그대로")]
    els.append(T(p, 110, 226, 1700, 44, "끝 장면과 첫 장면의 밝기 차이 (0~255, 작을수록 매끄럽다)", fs=28, color=MUT, weight=700, lh=1.3, rk=5))
    for k, (a, v, d) in enumerate(rows):
        y = 292 + k * 112; st = 1 if k < 3 else 2; c = RED if v > 10 else GRN; w = max(10, v / 51.6 * 860); r = 10 + k * 4
        els += [T(p, 110, y, 360, 84, a, fs=32, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=(k % 3) * .12, rk=r),
                S(p, 480, y + 12, w, 60, c, radius=8, step=st, anim="wipe", dur=.8, delay=(k % 3) * .12, rk=r + 1),
                T(p, 480 + w + 18, y, 150, 84, "%.1f" % v, fs=40, color=c, weight=900, valign="middle", lh=1.2, step=st, anim="fade", delay=.4 + (k % 3) * .12, rk=r + 2),
                T(p, 1560, y, 250, 84, d, fs=32, color=INK, weight=800, valign="middle", align="right", lh=1.2, step=st, anim="fade", delay=.5 + (k % 3) * .12, rk=r + 3)]
    els += D.band(p, "눈으로는 두 바퀴 지켜보고, 헷갈리면 재 달라고 합니다", 3)
    return D.slide("measure", els, D.light_bg(n), "[클릭] 1 튀는 영상 셋, 2 매끄러운 영상 둘, 3 결론 띠.\n[파일] drone-cover-ir-flight(51.6 · 한 번만 트는 용도) · command-v-go-b(34.7 · 실제 교안에서는 5초부터 되풀이로 쓰고 있음) · dronecenter-v-fire-k(21.0) · tongje-v-case-k(0.6) · tongje-v-cover-b-k(0.3).\n[주의] 차이가 작아도 움직임 방향이 바뀌면 걸려 보일 수 있다. 화면이 빨리 흐르는 영상은 보통 차이도 커서 함께 견줘야 한다. 10을 넘으면 빨강으로 칠한 것은 보기 쉽게 나눈 것이고 정해진 기준이 아니다.\n" + MEAS)


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시문") + [D.H1(p, "움직일 것과 멈출 것을 나눠 적습니다")]
    it = [("도는 배경 만들기", "첫 장면과 끝 장면은 이 그림 그대로.\n카메라 고정. 연기와 불빛만 천천히 움직여.\n사람 · 차 · 글자는 움직이지 마. 6초."),
          ("이미 있는 영상 잇기", "이 영상의 첫 1초를 끝 1초 위에 겹쳐\n서서히 바뀌게 해 줘. 원본은 두고\n새 이름으로. 고치기 전후를 재서 알려 줘."),
          ("도착 뒤만 반복", "이 장 영상은 한 번 끝까지 보여 주고,\n끝나면 ○초부터 되풀이해 줘.\n튀지 않는 초를 찾아서 정해 줘."),
          ("영어로 넣을 때", "Same first and last frame. Locked camera.\nOnly smoke and lights move, slow and even.\nNo people moving, no text, no cuts.")]
    for k, (a, b) in enumerate(it):
        x = 110 + (k % 2) * 870; y = 232 + (k // 2) * 324
        els += [D.tag(p, x, y, 330, a, fill=ORG if k == 0 else NAVY, step=k + 1, anim="fade", rk=10 + k * 2),
                D.code(p, x, y + 58, 830, 230, b.replace("\n", "<br>"), fs=31, step=k + 1, anim="rise", delay=.1, rk=11 + k * 2)]
    els += D.band(p, "카메라 고정 · 움직일 것 하나 · 초 수, 세 가지는 꼭 적습니다", 5)
    return D.slide("prompts", els, D.light_bg(n), "[클릭] 1~4 지시문, 5 결론 띠.\n[밝힘] 1 · 4번은 이 회차에서 영상을 만들어 시험하지 않았다. 만들 때는 예상 크레딧을 먼저 보고 싼 시안으로 확인한다. 2번은 실제로 해 보고 잰 방법이다(6장). 3번은 지금 교안에 쓰고 있다.")


@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "돌리면 안 되는 영상이 있습니다")]
    it = [("거꾸로 되감아 잇기", "연기가 굴뚝으로 들어가고 물이 관창으로 돌아온다", "연기 · 물은 겹치기로"),
          ("시범 영상을 저절로 반복", "순서의 처음과 끝이 헷갈린다", "한 번 틀고 멈춘 뒤 다시 누르기"),
          ("한 장에 도는 영상 여럿", "어디를 볼지 모르고 휴대폰이 느려진다", "하나만 돌리고 나머지는 사진"),
          ("너무 짧은 반복", "2~3초면 같은 움직임이 금방 눈에 띈다", "5초 이상, 움직임은 느리게")]
    for k, (a, b, c) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 4
        els += [D.card(p, 110, y, 1700, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                T(p, 146, y, 470, 140, a, fs=35, color=RED, weight=900, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.1, rk=r + 1),
                T(p, 630, y, 610, 140, b, fs=29, color=INK, weight=600, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.15, rk=r + 2),
                T(p, 1270, y, 510, 140, "→ " + c, fs=29, color=GRN, weight=800, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.25, rk=r + 3)]
    els += D.band(p, "되풀이는 배경에만, 가르칠 동작은 한 번씩 보여 줍니다", 5)
    return D.slide("dont", els, D.light_bg(n), "[클릭] 1~4 하나씩, 5 결론 띠.\n[바탕] 네 가지는 우리 판단이다. 되감기는 숫자로는 가장 매끄럽지만(불 영상으로 재면 0.7) 연기 · 물 · 걷는 사람은 방향이 거꾸로 가서 어색하다. 5초도 우리가 권하는 길이이며 정해진 기준이 아니다.\n[예외] 잔잔한 불빛 · 흔들리는 천처럼 앞뒤가 없는 움직임은 되감아 이어도 된다.")


@D.add
def howto(n, N):
    p = "ht"; els = D.chrome(n, N, "TAESTEP 에 넣는 법") + [D.H1(p, "‘되풀이’를 켜기 전에 두 바퀴를 봅니다")]
    it = [("1", "영상을 고른다", "편집 화면에서 영상을 누르면 오른쪽에 「영상 · 웹」 칸이 열린다"),
          ("2", "세 칸을 켠다", "「장이 열리면 바로 재생」 · 「소리 끄기」 · 「되풀이」"),
          ("3", "튀는 끝을 자른다", "「시작(초)」 · 「끝(초)」으로 매끄러운 부분만 남긴다"),
          ("4", "도착 뒤 반복은 맡긴다", "편집 화면에 단추가 없다. Claude에게 “○초부터 되풀이”라고 말한다")]
    for k, (a, b, c) in enumerate(it):
        y = 236 + k * 156; r = 10 + k * 4
        els += [D.card(p, 110, y, 1700, 140, step=k + 1, anim="rise", dur=.5, rk=r),
                S(p, 146, y + 32, 76, 76, ORG, a, fs=38, weight=900, shape="ellipse", step=k + 1, anim="pop", delay=.1, rk=r + 1),
                T(p, 260, y, 500, 140, b, fs=38, color=NAVY, weight=900, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=.15, rk=r + 2),
                T(p, 780, y, 1000, 140, c, fs=30, color=INK, weight=600, valign="middle", lh=1.45, step=k + 1, anim="fade", delay=.2, rk=r + 3)]
    els += D.band(p, "영상 파일은 초당 2.5Mbps 안팎으로 가볍게 넣습니다", 5)
    return D.slide("howto", els, D.light_bg(n), "[클릭] 1~4, 5 결론 띠.\n[확인] 칸 이름은 지금 편집 화면(「영상 · 웹」)의 글자를 그대로 옮겼다. 그림 자리에 영상을 겹쳐 둔 장(교안 표지 등)은 이 칸이 나오지 않을 수 있으니 Claude 에게 말한다.\n[없는 것] ‘○초부터 되풀이’는 발표 화면에는 있지만 편집 화면에는 칸이 없다 — 기록 표에 제안으로 적었다.\n[파일 크기] CLAUDE.md 의 영상 기준(1080p, 초당 2.5Mbps 안팎).")


@D.add
def sources(n, N):
    p = "src"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 만큼만 적었습니다")]
    g = [("원문을 읽음", GRN, "W3C · WCAG 2.2.2 멈추기 · 숨기기 해설<br>Catrysse 외 (2023) 교육 영상 배경 연구 — 초록 · 결론 중심"),
         ("초록만 읽음", ORG, "Schödl 외 (2000) Video textures<br>Liao 외 (2013) Automated video looping with progressive dynamism<br>Mobius (2025) 글로 도는 영상을 만드는 연구"),
         ("검색 요약", MUT, "Google Veo 3.1 첫 · 끝 장면, Luma 반복 켜기, Kling 첫 · 끝 장면<br>기능과 이름은 바뀔 수 있어 쓰기 전에 확인 필요"),
         ("직접 잰 것", NAVY, "이음매 숫자는 우리 영상 파일을 재서 얻음<br>사람이 느끼는 정도나 교육 효과를 잰 것은 아님")]
    hs = [140, 180, 140, 140]; y = 232
    for k, (a, c, b) in enumerate(g):
        h = hs[k]
        els += [D.card(p, 110, y, 1700, h, step=1, anim="rise", delay=k * .1, rk=10 + k * 3),
                T(p, 146, y, 300, h, a, fs=33, color=c, weight=900, valign="middle", lh=1.3, step=1, anim="fade", delay=.1 + k * .1, rk=11 + k * 3),
                T(p, 460, y, 1320, h, b, fs=28, color=INK, weight=600, valign="middle", lh=1.6, step=1, anim="fade", delay=.15 + k * .1, rk=12 + k * 3)]
        y += h + 14
    els += D.band(p, "처음과 끝을 잇고, 읽을 글 옆에서는 멈춥니다", 2)
    return D.slide("sources", els, D.light_bg(n), "[출처]\nhttps://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide\nhttps://pmc.ncbi.nlm.nih.gov/articles/PMC10810322/\nhttps://doi.org/10.1145/344779.345012\nhttps://doi.org/10.1145/2461912.2461950\nhttps://arxiv.org/abs/2502.20307\nhttps://ai.google.dev/gemini-api/docs/veo (검색 요약)\nhttps://docs.lumalabs.ai/docs/video-generation (검색 요약)\n" + SRC)


D.save()
