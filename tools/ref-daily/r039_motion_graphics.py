#!/usr/bin/env python3
# 레퍼런스 039 · 모션그래픽과 AI 영상 도구 — 2026-12-28 (갈래 A · 사용자 요청)
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("039", "레퍼런스 039 · 모션그래픽과 AI 영상 도구 — 배경은 AI, 글자와 숫자는 위에 얹기",
         "교육 영상에 쓰는 움직임 네 가지 · 참고 영상 아홉 편과 사이트 여섯 곳 · AI 도구 고르는 법과 요청문", "레퍼런스 039",
         name="움직임 — 모션그래픽과 AI 영상 도구 (039)")
T, S, I = D.T, D.S, D.I
GRY = "#AAB4C8"; GRY2 = "#D5DCE8"; TINT = "#FDEBDD"; RED = "#C0392B"; DK = "#12294C"; DKL = "#2D4672"; SOFT = "#C9D3E3"; AMB = "#FFB37A"
SCENE = "media/iso/g-arrive-h.jpg"; BLDG = "media/iso/c-bldg.jpg"
SRC = ("[확인 범위] 참고 영상은 Vimeo 공개 정보(제목 · 만든 곳 · 길이)와 대표 장면 한 컷만 확인했다. 영상 전체는 보지 못했다. "
       "AI 도구의 특징은 도구 회사들이 쓴 비교 글(malloystudio.ai · heygen.com · higgsfield.ai · opus.pro 블로그)에서 옮긴 것이라 제3자 의견으로 본다. 도구를 직접 써 보지는 않았다. 시연 속 숫자와 장면은 지어낸 예시다.")


def stage(p, x=110, y=240, w=1130, h=620, fill=NAVY):
    return S(p, x, y, w, h, fill, radius=18, anim="fade", dur=0.4)


def side(p, how, when, say, x=1280, y=240):
    """오른쪽 설명 — 무엇이 움직이나 · 언제 쓰나 · 이렇게 말한다"""
    e = []
    for k, (a, b, h) in enumerate([("움직이는 것", how, 170), ("언제 쓰나", when, 170), ("이렇게 말한다", say, 180)]):
        yy = y + [0, 210, 420][k]
        e.append(D.tag(p, x, yy, 190, a, fill=ORG if k == 2 else NAVY, anim="fade", delay=0.2 + k * 0.1))
        if k == 2: e.append(D.code(p, x, yy + 54, 530, 146, say, fs=24, valign="middle", anim="fade", delay=0.3 + k * 0.1))
        else: e.append(T(p, x, yy + 52, 530, 146, b, fs=28, color=INK, weight=600, lh=1.45, anim="fade", delay=0.3 + k * 0.1))
    return e


@D.add
def cover(n, N):
    p = "cv"
    els = [I(p, 0, 0, 1920, 1080, SCENE, radius=0, anim="fade", dur=0.8), S(p, 890, 0, 10, 1080, ORG, shape="rect", radius=0, anim="wipe", dur=0.8, delay=0.3),
           S(p, 0, 0, 890, 1080, NAVY, shape="rect", radius=0, anim="fade", dur=0.6),
           T(p, 110, 170, 760, 44, "레퍼런스 · 움직임 · 039 · 2026. 12. 28.", fs=26, color=AMB, weight=700, anim="fade", dur=0.5),
           T(p, 110, 236, 780, 380, "모션그래픽과<br>AI 영상 도구", fs=100, color=WHITE, weight=900, lh=1.18, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 540, 740, 170, "배경은 AI에게 맡기고,<br>글자와 숫자는 위에 얹습니다", fs=38, color=SOFT, weight=600, lh=1.5, anim="fade", delay=0.5),
           T(p, 110, 960, 760, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color=SOFT, weight=600, anim="fade", delay=0.8)]
    return D.slide("cover", els, {"fill": NAVY},
        "[표지] 교육 · 훈련 영상을 만들 때 참고할 움직임, 영상, 사이트, AI 도구를 모았다. 모션그래픽 = 글자 · 도형 · 그래프가 움직이며 설명하는 영상.\n"
        "[같이 볼 것] 카메라 움직임은 레퍼런스 001, 빠르기는 002, 움직임 기획서는 020, 표지 움직임은 022.\n" + SRC, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "좋은 영상을 먼저 고르고, 글자는 마지막에 얹습니다")]
    it = [("1", "비슷한 영상을 고른다", "참고 영상 두세 편에서<br><b>길이 · 색 수 · 화면 구도</b>를<br>적어 둔다."),
          ("2", "배경만 AI로 만든다", "찍기 어렵거나 위험한 장면을<br>짧게 만든다. 화면 속 <b>글자는<br>넣지 말라</b>고 적는다."),
          ("3", "글자 · 숫자를 얹는다", "고칠 수 있는 글상자로 올린다.<br>인원이나 날짜가 바뀌어도<br><b>그 글자만</b> 고치면 된다.")]
    for k, (no, t, d) in enumerate(it):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 590, step=k + 1, anim="rise", dur=0.6, stroke=ORG if k == 2 else LINE, sw=3 if k == 2 else 2),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 2 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 480, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 240, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "이 순서를 지키면 내용이 바뀌어도 영상을 다시 만들지 않습니다", 4)
    return D.slide("summary", els, D.light_bg(n), "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[판단] 세 걸음은 우리가 정리한 순서다. ‘글자는 나중에 얹기’는 레퍼런스 026(AI 그림 한 벌 맞추기)과 같은 원칙.\n" + SRC)


@D.add
def words(n, N):
    p = "wd"; els = D.chrome(n, N, "움직임 ① 여는 글자") + [D.H1(p, "첫 3초는 한 문장만 크게 움직입니다")]
    els += [stage(p),
            T(p, 170, 330, 1010, 150, "불이 나면", fs=112, color=WHITE, weight=900, lh=1.1, step=1, anim="chars", dur=0.6),
            T(p, 170, 490, 1010, 170, "살펴서 대피", fs=136, color=AMB, weight=900, lh=1.1, step=2, anim="mask", dur=0.7),
            S(p, 176, 672, 760, 14, ORG, shape="rect", radius=7, step=2, anim="wipe", dur=0.6, delay=0.45),
            T(p, 170, 730, 1010, 60, "우리 집 대피 계획 세우기", fs=36, color=SOFT, weight=600, lh=1.3, step=3, anim="fade")]
    els += side(p, "앞말은 한 글자씩, 핵심 말은 아래에서 올라온다. 밑줄이 뒤따른다.", "영상의 첫 장면, 장이 바뀌는 곳. 한 영상에 두세 번만.", "제목 앞말은 글자마다, 핵심 말은 가림막에서 올라오게")
    els += D.band(p, "글자가 두 줄을 넘으면 움직임보다 읽기가 급해집니다", 4, y=892)
    return D.slide("words", els, D.light_bg(n),
        "[클릭] 1 앞말, 2 핵심 말과 밑줄, 3 부제, 4 결론 띠.\n[TAESTEP] A11 글자마다(chars) → A12 가림막(mask) → A8 밑줄(wipe).\n"
        "[출처 · 검색 요약] ‘불나면 살펴서 대피’는 소방청이 2023년 아파트 화재 뒤 알린 행동 요령의 말. 시연 문장은 이를 바탕으로 썼다. 영상에 실제로 쓸 때는 소방청 최신 안내를 확인한다.\n[판단] 첫 3초, 두 줄이라는 기준은 우리 값이다.\n" + SRC)


@D.add
def numbers(n, N):
    p = "nb"; els = D.chrome(n, N, "움직임 ② 자라는 숫자") + [D.H1(p, "숫자는 세어 올리고, 견줄 막대를 함께 키웁니다")]
    els += [stage(p), T(p, 170, 276, 1000, 46, "훈련 전후 상황 보고에 걸린 시간 (예시)", fs=30, color=SOFT, weight=700, anim="fade")]
    for k, (lab, v, c) in enumerate([("훈련 전", 90, GRY), ("훈련 후", 45, ORG)]):
        y = 370 + k * 190
        els += [T(p, 170, y, 160, 100, lab, fs=34, color=WHITE, weight=800, valign="middle", lh=1.2, step=k + 1, anim="fade"),
                S(p, 340, y, v * 6, 100, c, shape="rect", radius=10, step=k + 1, anim="wipe", dur=1.2),
                T(p, 904, y, 260, 100, '<span data-count="%d">%d</span>초' % (v, v), fs=64, color=AMB if k else WHITE, weight=900, valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2)]
    els.append(T(p, 170, 748, 1010, 70, "절반으로 줄었습니다", fs=48, color=AMB, weight=900, lh=1.2, step=3, anim="rise", dur=0.5))
    els += side(p, "막대가 왼쪽에서 자라는 동안 숫자가 0부터 올라간다.", "실적 · 전후 견주기 · 인원과 시간. 한 화면에 숫자 두 개까지.", "막대가 자라면서 숫자가 세어 올라가게, 결론은 다음 클릭에")
    els += D.band(p, "숫자가 멈춘 다음에 뜻을 말합니다", 4, y=892)
    return D.slide("numbers", els, D.light_bg(n),
        "[클릭] 1 훈련 전, 2 훈련 후, 3 뜻, 4 결론 띠.\n[TAESTEP] A8 막대(wipe) + 숫자 세기(data-count).\n[예시] 90초 · 45초는 지어낸 숫자다. 45 ÷ 90 = 0.5. 막대 길이도 같은 비율(540 : 270).\n" + SRC)


@D.add
def route(n, N):
    p = "rt"; els = D.chrome(n, N, "움직임 ③ 따라가는 길") + [D.H1(p, "순서와 동선은 점 하나가 직접 걸어가며 보여 줍니다")]
    W = "#8FA0BC"
    els += [stage(p)]
    for x, t in ((170, "301호"), (510, "302호"), (850, "303호")):
        els.append(T(p, x, 290, 320, 230, t, fs=28, color=SOFT, weight=700, valign="top", fill=DK, stroke=W, sw=3, radius=4, pad=20, lh=1.2, anim="fade", delay=0.1))
    els += [S(p, 620, 516, 100, 10, AMB, shape="rect", radius=0, anim="fade", delay=0.2),
            T(p, 170, 700, 230, 110, "승강기", fs=30, color=SOFT, weight=700, align="center", valign="middle", fill=DK, stroke=W, sw=3, radius=4, pad=0, lh=1.2, anim="fade", delay=0.15),
            T(p, 940, 700, 230, 110, "계단", fs=32, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=4, pad=0, lh=1.2, anim="fade", delay=0.15),
            S(p, 1032, 645, 46, 46, WHITE, shape="ellipse", stroke=ORG, sw=8, step=1, anim="path", path="M 670 340 L 670 610 L 1055 610 L 1055 668", pathTrail=ORG, dur=4, ease="inout"),
            T(p, 420, 700, 90, 110, "×", fs=90, color="#FF8A7A", weight=900, align="center", valign="middle", lh=1.0, step=2, anim="pop", dur=0.4),
            T(p, 500, 700, 420, 110, "타지 않는다", fs=34, color="#FFB0A5", weight=800, valign="middle", lh=1.2, step=2, anim="fade", delay=0.15)]
    els += side(p, "점이 방에서 나와 복도를 지나 계단까지 간다. 지나간 자리에 선이 남는다.", "대피 동선, 차량 진입로, 업무가 넘어가는 순서.", "302호에서 계단까지 점이 걸어가고 지나온 길을 선으로 남겨 줘")
    els += D.band(p, "화살표를 여러 개 두는 것보다, 움직이는 점 하나가 순서를 알려 줍니다", 3, y=892)
    return D.slide("route", els, D.light_bg(n),
        "[클릭] 1 점이 이동, 2 승강기 금지, 3 결론 띠.\n[TAESTEP] A15 경로 따라 움직이기(path + pathTrail). 편집 화면에서는 요소 고르기 → [모션] 탭 → 「마우스로 경로 그리기」.\n[예시] 평면도는 지어낸 것. 실제 건물의 대피 동선은 그 건물의 피난 안내도를 따른다.\n[판단] 결론 띠는 우리 의견이다.\n" + SRC)


@D.add
def inside(n, N):
    p = "in"; els = D.chrome(n, N, "움직임 ④ 속을 보여 주기") + [D.H1(p, "눈에 안 보이는 원리는 옆에서 자른 그림으로 보여 줍니다")]
    smoke = "rgba(58,66,84,.92)"; thin = "rgba(58,66,84,.45)"
    els += [stage(p, fill="#F4EDE0"),
            S(p, 110, 800, 1130, 60, "#8A6F52", shape="rect", radius=0, anim="fade", delay=0.1),
            S(p, 1090, 480, 120, 320, "#C9A77C", shape="rect", radius=4, anim="fade", delay=0.1),
            S(p, 1104, 640, 18, 18, NAVY, shape="ellipse", anim="fade", delay=0.1),
            S(p, 170, 740, 170, 60, "#6B7690", shape="rect", radius=8, anim="fade", delay=0.1),
            S(p, 200, 640, 100, 110, ORG, shape="triangle", radius=0, anim="fade", delay=0.2), S(p, 226, 685, 48, 62, AMB, shape="triangle", radius=0, anim="fade", delay=0.25)]
    # 선 사람 → 몸을 낮춘 사람
    els += [S(p, 700, 500, 74, 74, NAVY, shape="ellipse", anim="fade", delay=0.2, exit=3), S(p, 694, 584, 86, 216, SKY, radius=34, anim="fade", delay=0.2, exit=3),
            S(p, 110, 240, 1130, 90, smoke, shape="rect", radius=0, step=1, anim="drop", dur=1.0), S(p, 110, 330, 1130, 50, thin, shape="rect", radius=0, step=1, anim="drop", dur=1.2, exit=2),
            S(p, 110, 330, 1130, 200, smoke, shape="rect", radius=0, step=2, anim="drop", dur=1.4), S(p, 110, 530, 1130, 60, thin, shape="rect", radius=0, step=2, anim="drop", dur=1.6),
            T(p, 380, 280, 560, 60, "연기는 위부터 찹니다", fs=38, color=WHITE, weight=800, align="center", lh=1.2, step=2, anim="fade", delay=0.8),
            S(p, 820, 664, 70, 70, NAVY, shape="ellipse", step=3, anim="left", dur=0.6), S(p, 640, 700, 190, 84, SKY, radius=40, step=3, anim="left", dur=0.6),
            T(p, 390, 612, 560, 46, "아래에 남은 공기층", fs=30, color=NAVY, weight=800, align="center", lh=1.2, step=3, anim="fade", delay=0.4)]
    els += side(p, "벽을 떼어 낸 방에서 연기층이 두꺼워지고, 사람이 몸을 낮춘다.", "연기 · 물 흐름, 장비 속, 압력처럼 찍을 수 없는 것.", "방을 옆에서 자른 그림, 연기가 위에서 아래로 두꺼워지게")
    els += D.band(p, "찍으면 위험한 장면일수록 그림으로 움직이는 편이 낫습니다", 4, y=892)
    return D.slide("inside", els, D.light_bg(n),
        "[클릭] 1 천장에 연기, 2 연기층이 두꺼워짐, 3 몸을 낮춤, 4 결론 띠.\n[TAESTEP] 도형 + A3 위에서 내려오기(drop) + 사라질 클릭(exit)으로 앞 그림을 바꿔 끼운다.\n"
        "[예시] 뜨거운 연기가 위로 모였다가 내려온다는 원리만 보인 그림이다. 연기층의 두께와 속도는 실제 값이 아니다. 교육에 쓸 때는 교관이 내용을 확인한다.\n[판단] 결론 띠는 우리 의견이다.\n" + SRC)


V = "url:https://vimeo.com/"


@D.add
def frames(n, N):
    p = "fr"; els = D.chrome(n, N, "참고 영상 · 화면 구도") + [D.H1(p, "안전 영상 네 편의 대표 장면은 구도가 아주 단순합니다")]
    it = [("화면을 반으로", "신고하는 사람과 상황실을 나란히", "Fire Safety Animation", "Flow Creative · 2분 31초", "712737564"),
          ("큰 숫자 하나", "숫자 뒤에 사람과 도구를 작게", "De Nora Safety Pillars", "Studio Ianus · 2분 26초", "921983510"),
          ("바탕 한 색 + 선", "문과 계단은 선으로만 그림", "Godrej Safety Tips", "Plankton Collective · 38초", "300249365"),
          ("그림자 사람", "노을 앞에 검은 사람 모양", "RES Safety Animation", "Sugar Blood · 4분 10초", "333136321")]
    for k, (t, d, v, by, vid) in enumerate(it):
        x = 110 + k * 432; st = k + 1; kw = dict(step=st)
        els += [D.card(p, x, 240, 404, 620, anim="rise", dur=0.5, **kw)]
        fx, fy, fw, fh = x + 24, 264, 356, 200
        if k == 0:
            els += [S(p, fx, fy, 174, fh, "#CFE0FA", shape="rect", radius=8, anim="left", dur=0.6, delay=0.2, **kw), S(p, fx + 182, fy, 174, fh, "#CDEBDD", shape="rect", radius=8, anim="right", dur=0.6, delay=0.2, **kw),
                    S(p, fx + 57, fy + 50, 60, 60, SKY, shape="ellipse", anim="pop", delay=0.6, **kw), S(p, fx + 42, fy + 118, 90, 82, SKY, radius=30, anim="fade", delay=0.6, **kw),
                    S(p, fx + 239, fy + 50, 60, 60, "#1F7A58", shape="ellipse", anim="pop", delay=0.8, **kw), S(p, fx + 224, fy + 118, 90, 82, "#1F7A58", radius=30, anim="fade", delay=0.8, **kw)]
        elif k == 1:
            els += [S(p, fx, fy, fw, fh, "#EDEAE4", shape="rect", radius=8, anim="fade", **kw), T(p, fx, fy, fw, fh, "1", fs=190, color=ORG, weight=900, align="center", valign="middle", lh=1.0, anim="zoom", dur=0.7, delay=0.2, **kw),
                    S(p, fx + 246, fy + 104, 26, 26, NAVY, shape="ellipse", anim="fade", delay=0.7, **kw), S(p, fx + 240, fy + 134, 38, 56, NAVY, radius=12, anim="fade", delay=0.7, **kw)]
        elif k == 2:
            els += [S(p, fx, fy, fw, fh, "#63C2A6", shape="rect", radius=8, anim="fade", **kw), S(p, fx + 214, fy + 36, 88, 146, "none", shape="rect", radius=0, stroke=NAVY, sw=4, anim="wipe", dur=0.6, delay=0.3, **kw),
                    S(p, fx + 20, fy + 182, 316, 4, NAVY, shape="rect", radius=0, anim="wipe", dur=0.6, delay=0.2, **kw), S(p, fx + 86, fy + 60, 44, 44, AMB, shape="ellipse", anim="pop", delay=0.6, **kw), S(p, fx + 76, fy + 108, 64, 74, "#D6336C", radius=20, anim="rise", delay=0.6, **kw)]
        else:
            els += [S(p, fx, fy, fw, fh, "#F2A24A", shape="rect", radius=8, anim="fade", **kw), S(p, fx, fy, fw, 60, "#7FA39A", shape="rect", radius=8, anim="fade", **kw), S(p, fx, fy + 50, fw, 40, "#F0C27C", shape="rect", radius=0, anim="fade", **kw), S(p, fx + 146, fy + 84, 74, 74, "#FFE9B8", shape="ellipse", anim="rise", dur=1.0, delay=0.2, **kw),
                    S(p, fx, fy + 158, fw, 42, "#3A1D45", shape="rect", radius=0, anim="fade", delay=0.1, **kw)]
            for j in range(3): els += [S(p, fx + 236 + j * 34, fy + 104, 18, 18, "#3A1D45", shape="ellipse", anim="fade", delay=0.6 + j * 0.1, **kw), S(p, fx + 232 + j * 34, fy + 122, 26, 40, "#3A1D45", radius=8, anim="fade", delay=0.6 + j * 0.1, **kw)]
        els += [T(p, x + 24, 488, 356, 50, t, fs=36, color=NAVY, weight=800, lh=1.25, anim="fade", delay=0.2, **kw),
                T(p, x + 24, 546, 356, 84, d, fs=27, color=INK, weight=500, lh=1.45, anim="fade", delay=0.25, **kw),
                S(p, x + 24, 648, 356, 2, GRY2, shape="rect", radius=0, anim="fade", **kw),
                T(p, x + 24, 662, 356, 40, v, fs=26, color=NAVY, weight=700, lh=1.3, anim="fade", delay=0.3, **kw),
                T(p, x + 24, 702, 356, 40, by, fs=24, color=MUT, weight=500, lh=1.3, anim="fade", delay=0.3, **kw),
                T(p, x + 24, 770, 356, 64, "영상 열기", fs=27, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, anim="fade", delay=0.35, link=V + vid, **kw)]
    els += D.band(p, "그림을 베끼지 말고 구도 · 색 수 · 길이만 옮겨 적습니다", 5, y=892)
    return D.slide("frames", els, D.light_bg(n),
        "[클릭] 1~4 구도, 5 결론 띠. 「영상 열기」를 누르면 Vimeo 가 새 창으로 열린다.\n[확인] 네 편의 제목 · 만든 곳 · 길이와 대표 장면은 Vimeo 공개 정보로 직접 확인(2026-12-28). 카드의 작은 그림은 구도만 설명하려고 새로 그린 것이다.\n"
        "[찾은 곳] B2W 「Best Safety Training Videos Examples」(b2w.tv, 2025-09-24)가 모은 영상 가운데 골랐다.\n" + SRC)


@D.add
def lengths(n, N):
    p = "ln"; els = D.chrome(n, N, "참고 영상 · 길이") + [D.H1(p, "참고 영상 아홉 편은 35초에서 4분 48초 사이입니다")]
    it = [("Airplane Safety Instructions", 35, "118553500"), ("Godrej Safety Tips", 38, "300249365"), ("Road Safety", 69, "243118013"), ("De Nora Safety Pillars", 146, "921983510"),
          ("Fire Safety Animation", 151, "712737564"), ("Student Castle Fire Safety", 197, "954709918"), ("Turkish Airlines In-flight Safety", 207, "342695572"), ("RES Safety Animation", 250, "333136321"), ("Philips Health & Safety", 288, "38627216")]
    for k, (t, s, vid) in enumerate(it):
        y = 236 + k * 60; hot = k < 3; m = "%d분 %d초" % (s // 60, s % 60) if s >= 60 else "%d초" % s
        els += [T(p, 110, y, 500, 50, t, fs=26, color=SKY, weight=700, valign="middle", lh=1.0, anim="fade", delay=k * 0.05, link=V + vid),
                S(p, 630, y + 6, s * 3.4, 38, GRY, shape="rect", radius=6, step=1, anim="wipe", dur=0.8, delay=k * 0.07),
                T(p, 630 + s * 3.4 + 16, y, 190, 50, m, fs=26, color=NAVY, weight=800, valign="middle", lh=1.0, step=1, anim="fade", delay=0.3 + k * 0.07)]
        if hot: els.append(S(p, 630, y + 6, s * 3.4, 38, ORG, shape="rect", radius=6, step=2, anim="wipe", dur=0.6, delay=k * 0.1))
    els += [T(p, 910, 796, 900, 60, "세 편은 1분 10초 안쪽 — 처음이면 1분 안팎부터", fs=32, color=ORG, weight=800, lh=1.3, align="right", step=2, anim="fade", delay=0.3),
            T(p, 110, 800, 780, 50, "파란 제목을 누르면 영상이 새 창으로 열립니다", fs=26, color=MUT, weight=600, lh=1.3, anim="fade", delay=0.5)]
    els += D.band(p, "이야기가 두 개면 영상도 두 편으로 나눕니다", 3, y=892)
    return D.slide("lengths", els, D.light_bg(n),
        "[클릭] 1 길이 막대, 2 짧은 세 편, 3 결론 띠.\n[확인] 길이는 Vimeo 공개 정보의 값(초): 35 · 38 · 69 · 146 · 151 · 197 · 207 · 250 · 288. 막대는 1초 = 3.4 로 같은 비율이다. 가운데 값은 151초(2분 31초).\n"
        "[판단] ‘1분 안팎부터’와 결론 띠는 우리 의견이다. 이 아홉 편만 센 것이라 안전 영상 전체의 평균이 아니다.\n"
        "[만든 곳] Airplane = Hyemin Hailey Lee, Godrej = Plankton Collective, Road Safety = Lambda Films, De Nora = Studio Ianus, Fire Safety = Flow Creative, Student Castle = Pushed, Turkish Airlines = Lighthouse Visual Effects, RES = Sugar Blood, Philips = Twisted Interactive.\n" + SRC)


@D.add
def sites(n, N):
    p = "st"; els = D.chrome(n, N, "참고 사이트") + [D.H1(p, "사이트는 찾는 목적에 따라 골라 엽니다")]
    it = [("원리를 쉽게 푸는 법", "TED-Ed", "수업용 애니메이션. ‘불은 고체일까, 액체일까, 기체일까’ 편도 있다.", "youtube.com/watch?v=YV8TT9LRBrY", "불 편 열기"),
          ("복잡한 내용을 그림으로", "Kurzgesagt", "과학 이야기를 색 면과 도형으로 설명하는 유튜브 채널.", "youtube.com/@kurzgesagt", "채널 열기"),
          ("첫 장면과 제목", "Art of the Title", "영화와 드라마의 시작 화면을 모아 해설한 곳.", "artofthetitle.com", "사이트 열기"),
          ("요즘 잘 만든 작품", "Motionographer", "모션그래픽 작품과 만든 사람 이야기를 싣는 잡지.", "motionographer.com", "사이트 열기"),
          ("설명 영상 한꺼번에", "Yum Yum Videos", "모션그래픽 사례 30편을 모은 글. 영상 제작사가 썼다.", "www.yumyumvideos.com/blog/motion-graphics-animation-trends/", "모음 글 열기"),
          ("바로 쓰는 움직이는 그림", "LottieFiles", "작은 움직이는 그림을 찾는 곳. 쓰기 전에 그림마다 사용 조건을 본다.", "lottiefiles.com", "사이트 열기")]
    for k, (aim, t, d, u, btn) in enumerate(it):
        r, c = divmod(k, 3); x = 110 + c * 580; y = 240 + r * 316; st = r + 1
        els += [D.card(p, x, y, 540, 296, step=st, anim="rise", dur=0.5, delay=c * 0.12),
                T(p, x + 30, y + 22, 480, 36, aim, fs=25, color=ORG, weight=800, lh=1.3, step=st, anim="fade", delay=0.1 + c * 0.12),
                T(p, x + 30, y + 60, 480, 50, t, fs=36, color=NAVY, weight=800, lh=1.25, step=st, anim="fade", delay=0.15 + c * 0.12),
                T(p, x + 30, y + 118, 480, 84, d, fs=26, color=INK, weight=500, lh=1.45, step=st, anim="fade", delay=0.2 + c * 0.12),
                T(p, x + 30, y + 220, 220, 54, btn, fs=25, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, step=st, anim="fade", delay=0.25 + c * 0.12, link="url:https://" + u)]
    els += D.band(p, "마음에 드는 장면은 주소와 몇 초인지를 함께 적어 둡니다", 3, y=892)
    return D.slide("sites", els, D.light_bg(n),
        "[클릭] 1 윗줄, 2 아랫줄, 3 결론 띠. 남색 단추를 누르면 새 창으로 열린다.\n[확인] 여섯 곳의 주소가 열리는 것을 확인(2026-12-25 · 28). Kurzgesagt 는 주소만 열어 보았고 설명은 일반적으로 알려진 내용이다. TED-Ed 불 편은 제목만 확인했고 영상은 보지 않았다.\n"
        "[같이 볼 것] 디자인 참고 사이트 29곳은 레퍼런스 016.\n" + SRC)


@D.add
def two(n, N):
    p = "tw"; els = D.chrome(n, N, "AI 도구 · 두 갈래") + [D.H1(p, "숫자 하나를 고쳐 보면 두 도구의 차이가 드러납니다")]
    for side_, x0 in ((0, 110), (1, 990)):
        els += [D.card(p, x0, 236, 820, 620, stroke=ORG if side_ else LINE, sw=3 if side_ else 2),
                T(p, x0 + 30, 254, 760, 50, ["영상을 통째로 만드는 도구", "글자가 따로 있는 도구"][side_], fs=34, color=ORG if side_ else NAVY, weight=800, lh=1.3)]
    a = dict(fs=52, weight=900, lh=1.35, valign="middle")
    # 왼쪽: 글자까지 한 장
    els += [I(p, 140, 320, 760, 380, SCENE, radius=12, exit=2, exitAnim="fade"), T(p, 166, 400, 270, 150, "대피 인원<br>12명", color=NAVY, exit=2, exitAnim="fade", **a),
            I(p, 140, 320, 760, 380, BLDG, radius=12, step=2, anim="blur", dur=1.2, py=45), T(p, 170, 600, 430, 80, "대피 인윈 1S명", color=WHITE, fill="rgba(11,27,51,.82)", radius=10, pad=14, step=2, anim="blur", dur=1.2, **a)]
    # 오른쪽: 배경 + 글자
    els += [I(p, 1020, 320, 760, 380, SCENE, radius=12), T(p, 1046, 400, 270, 70, "대피 인원", color=NAVY, **a),
            T(p, 1046, 470, 200, 80, "12명", color=NAVY, exit=3, exitAnim="fall", **a), T(p, 1046, 470, 200, 80, "15명", color=ORG, step=3, anim="drop", dur=0.5, **a)]
    els += [T(p, 560, 724, 800, 60, "“12명을 15명으로 고쳐 주세요”", fs=34, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, step=1, anim="pop", dur=0.4),
            T(p, 140, 794, 760, 50, "그림까지 다시 만들어지고 글자도 틀릴 수 있다", fs=28, color=RED, weight=700, lh=1.3, align="center", step=2, anim="fade", delay=0.6),
            T(p, 1020, 794, 760, 50, "글자만 바뀌고 배경은 그대로", fs=28, color=ORG, weight=700, lh=1.3, align="center", step=3, anim="fade", delay=0.3)]
    els += D.band(p, "바뀔 수 있는 글자와 숫자는 영상 속에 굳혀 두지 않습니다", 4, y=892)
    return D.slide("two", els, D.light_bg(n),
        "[클릭] 1 고칠 내용, 2 왼쪽 결과, 3 오른쪽 결과, 4 결론 띠.\n[예시] 왼쪽의 바뀐 그림과 틀린 글자(인윈 · 1S)는 차이를 보이려고 일부러 만든 견본이다. 실제 AI 결과가 아니다.\n"
        "[제3자 의견] AI로 만든 영상 속 글자가 깨지기 쉽고, 한 글자를 고치려면 영상을 다시 만들어야 한다는 설명은 도구 회사의 비교 글에서 옮겼다. 도구가 좋아지면 달라질 수 있다.\n" + SRC)


@D.add
def pick(n, N):
    p = "pk"; els = D.chrome(n, N, "AI 도구 · 고르기") + [D.H1(p, "먼저 할 일을 정하고, 도구는 하나만 고릅니다")]
    rows = [("글자 · 숫자 영상", "Canva", "내용이 바뀔 때마다 직접 고치기 쉽다", "Jitter · Powtoon", ORG),
            ("인물이 나오는 설명", "Vyond", "직장 교육용 인물과 장면이 준비돼 있다", "Animaker · Powtoon", NAVY),
            ("찍기 어려운 배경", "Runway", "글이나 그림 한 장으로 짧은 영상을 만든다", "Kling · Firefly · Veo", NAVY),
            ("전문가 수준 마무리", "After Effects", "세밀하게 고칠 수 있지만 배우는 시간이 길다", "제작 업체에 맡기기", MUT)]
    xs = [(110, 330), (460, 300), (780, 620), (1420, 390)]
    for (x, w), h in zip(xs, ["할 일", "먼저 볼 도구", "고르는 까닭", "다른 후보"]):
        els.append(T(p, x, 236, w, 44, h, fs=26, color=MUT, weight=800, lh=1.3, anim="fade"))
    els.append(S(p, 110, 284, 1700, 3, NAVY, shape="rect", radius=0, anim="wipe", dur=0.6))
    for k, (a, b, c, d, col_) in enumerate(rows):
        y = 300 + k * 124; st = k + 1
        els += [T(p, 110, y, 330, 104, a, fs=31, color=NAVY, weight=800, valign="middle", lh=1.3, step=st, anim="fade"),
                T(p, 460, y + 17, 270, 70, b, fs=30, color=WHITE, weight=800, align="center", valign="middle", fill=col_, radius=14, pad=0, lh=1.0, step=st, anim="left", dur=0.5),
                T(p, 780, y, 610, 104, c, fs=28, color=INK, weight=500, valign="middle", lh=1.4, step=st, anim="fade", delay=0.15),
                T(p, 1420, y, 390, 104, d, fs=27, color=MUT, weight=600, valign="middle", lh=1.4, step=st, anim="fade", delay=0.2),
                S(p, 110, y + 112, 1700, 2, GRY2, shape="rect", radius=0, step=st, anim="fade")]
    els.append(T(p, 110, 808, 1700, 60, "돈을 내기 전에 볼 것: 무료판 표시(워터마크) · 업무에 써도 되는지 · 한글 글꼴 · 지금 가격", fs=28, color=NAVY, weight=700, lh=1.4, step=5, anim="fade"))
    els += D.band(p, "처음이라면 Canva 하나로 1분짜리를 끝까지 만들어 봅니다", 6, y=892)
    return D.slide("pick", els, D.light_bg(n),
        "[클릭] 1~4 할 일별 도구, 5 확인할 것, 6 결론 띠.\n[판단] ‘먼저 볼 도구’와 결론 띠는 우리 추천이다. 비교 글의 순위를 옮긴 것이 아니다.\n"
        "[제3자 의견] 도구의 특징은 2026년 8~11월에 나온 비교 글에서 옮겼다. 공식 누리집과 맞춰 보지 않았다.\n"
        "[확인 필요 · 비교 글에 적힌 값] Canva 무료 / 유료 1년 144달러, Animaker 월 25달러, Powtoon 월 약 15달러부터, Vyond 1년 699달러, After Effects 월 34.49달러, Runway 무료 125점 / 월 12~15달러부터, Firefly 월 9.99달러부터, Kling 월 10달러부터. 결제 전에 공식 가격을 다시 본다. Jitter 무료판은 파일 3개까지라고 적혀 있었다.\n"
        "[바뀐 것] OpenAI 의 Sora 앱은 2026-04-26, 개발용 연결은 2026-09-24 에 끝났다고 HeyGen 글에 적혀 있다(공식 공지 미확인). 그래서 표에 넣지 않았다.\n" + SRC)


@D.add
def layers(n, N):
    p = "ly"; els = D.chrome(n, N, "TAESTEP에 넣는 법", dark=True) + [D.H1(p, "TAESTEP에서는 세 겹으로 쌓으면 됩니다", color=WHITE)]
    els += [S(p, 110, 240, 1100, 619, DK, radius=16, stroke=DKL, sw=2, dash=True, anim="fade"),
            I(p, 110, 240, 1100, 619, SCENE, radius=16, step=1, anim="zoom", dur=0.8),
            S(p, 722, 442, 210, 110, "none", shape="ellipse", stroke=ORG, sw=9, radius=0, step=2, anim="pop", dur=0.5),
            S(p, 474, 490, 244, 7, ORG, shape="rect", radius=3, step=2, anim="wipe", dur=0.5, delay=0.3),
            T(p, 150, 400, 330, 80, "3층 화재", fs=64, color=NAVY, weight=900, lh=1.1, step=3, anim="mask", dur=0.6),
            T(p, 150, 484, 320, 100, "4층에 구조를<br>기다리는 사람 1명", fs=32, color=NAVY, weight=700, lh=1.4, step=3, anim="fade", delay=0.3)]
    it = [("1", "배경", "그림 요소에 영상이나 그림을 넣는다.<br>영상은 소리 없이 재생된다."), ("2", "도형", "동그라미 · 선으로 볼 곳을 짚는다."), ("3", "글자 · 숫자", "글상자로 올린다.<br>나중에 여기만 고친다.")]
    for k, (no, t, d) in enumerate(it):
        y = 240 + k * 212; st = k + 1
        els += [S(p, 1250, y, 560, 195, DK, radius=16, stroke=ORG if k == 2 else DKL, sw=3 if k == 2 else 2, step=st, anim="right", dur=0.5),
                T(p, 1276, y + 24, 60, 60, no, fs=30, color=NAVY, weight=900, align="center", valign="middle", fill=AMB, radius=30, pad=0, lh=1.0, step=st, anim="fade", delay=0.1),
                T(p, 1356, y + 24, 430, 60, t, fs=36, color=WHITE, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=0.15),
                T(p, 1276, y + 98, 510, 86, d, fs=27, color=SOFT, weight=500, lh=1.45, step=st, anim="fade", delay=0.2)]
    els += D.band(p, "글자를 고칠 때 배경 영상은 건드리지 않습니다", 4, y=892)
    return D.slide("layers", els, D.dark_bg(),
        "[클릭] 1 배경, 2 도형, 3 글자, 4 결론 띠.\n[TAESTEP] 그림 요소의 주소에 영상 파일을 넣으면 그 장에서만 소리 없이 재생된다(레퍼런스 022). 이 장의 배경은 기존 그림이다.\n[말로 시키기] “이 장 배경을 영상으로 바꾸고, 제목과 인원은 글상자로 얹어 줘.”\n[예시] 화재 상황은 지어낸 것.\n" + SRC)


@D.add
def fifteen(n, N):
    p = "ft"; els = D.chrome(n, N, "첫 시안 짜기") + [D.H1(p, "첫 시안은 15초, 네 칸으로 짭니다")]
    seg = [("0~3초", 3, "한 문장", "무슨 이야기인지<br>큰 글자로", ORG), ("3~8초", 5, "장면", "어디서 무슨 일이<br>생겼는지 보여 준다", NAVY), ("8~13초", 5, "숫자나 순서", "꼭 기억할 것<br>한 가지를 움직인다", SKY), ("13~15초", 2, "할 일", "행동<br>하나", MUT)]
    x = 110; U = 1700 / 15
    for k, (t, s, a, b, c) in enumerate(seg):
        w = s * U
        els += [S(p, x, 250, w - 8, 360, c, shape="rect", radius=12, step=k + 1, anim="wipe", dur=0.3 + s * 0.12, ease="linear"),
                T(p, x + 22, 274, w - 36, 310, '%s<br><span style="font-size:1.36em;font-weight:900">%s</span><br>%s' % (t, a, b), fs=28, color=WHITE, weight=600, lh=1.7, step=k + 1, anim="fade", delay=0.2)]
        x += w
    els += [S(p, 110, 654, 1692, 6, GRY2, shape="rect", radius=3, step=5, anim="fade"),
            S(p, 1786, 641, 32, 32, ORG, shape="ellipse", step=5, anim="path", path="M 110 657 L 1802 657", pathTrail=ORG, dur=6, ease="linear")]
    for k, (a, b) in enumerate([("길이", "15초"), ("색", "바탕 · 글자 · 강조, 세 가지"), ("글자", "한 화면에 두 줄까지"), ("소리", "꺼도 뜻이 통하게 자막")]):
        els += [T(p, 110 + k * 432, 716, 396, 130, "<b>%s</b><br>%s" % (a, b), fs=28, color=NAVY, weight=600, valign="middle", fill=PALE, radius=14, pad=22, lh=1.45, step=6, anim="rise", dur=0.45, delay=k * 0.1)]
    els += D.band(p, "15초가 통하면 그때 길게 늘립니다", 7, y=892)
    return D.slide("fifteen", els, D.light_bg(n),
        "[클릭] 1~4 네 칸, 5 시간 막대(시연은 6초로 줄여 움직임), 6 정해 둘 것, 7 결론 띠.\n[계산] 3 + 5 + 5 + 2 = 15초. 칸의 가로 길이도 시간 비율과 같다.\n[판단] 네 칸과 초는 우리가 정한 출발점이다. 공식 기준이 아니다.\n" + SRC)


@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 요청문") + [D.H1(p, "배경 요청문에는 ‘글자 없이’와 ‘빈자리’를 꼭 적습니다")]
    els += [T(p, 110, 232, 1700, 40, "① 배경 영상 (Runway · Kling · Firefly에 붙여 넣기)", fs=27, color=NAVY, weight=800, step=1, anim="fade"),
            D.code(p, 110, 278, 1700, 150, "Side view of a simple apartment room at night, flat 2D illustration, navy and warm gray with one orange accent. Thin smoke slowly gathers under the ceiling. Static camera, 5 seconds. Keep the left third empty. No people, no text, no letters, no numbers, no logo.", fs=24, step=1, anim="rise", dur=0.5),
            T(p, 110, 434, 1700, 44, "밤의 방을 옆에서 본 평면 그림, 천장에 옅은 연기, 카메라 고정, 5초, 왼쪽 3분의 1은 비움, 글자 없음", fs=25, color=MUT, weight=600, lh=1.4, step=1, anim="fade", delay=0.2),
            T(p, 110, 500, 1700, 40, "② TAESTEP 화면 (Claude에게)", fs=27, color=NAVY, weight=800, step=2, anim="fade"),
            D.code(p, 110, 546, 1700, 112, "이 영상을 배경으로 깔고 왼쪽 빈자리에 제목을 글상자로 얹어 줘. 제목은 가림막에서 올라오게, 인원은 숫자가 세어 올라가게. 영상 속에는 글자를 넣지 마.", fs=25, valign="middle", step=2, anim="rise", dur=0.5),
            T(p, 110, 682, 1700, 40, "③ 참고 영상을 줄 때", fs=27, color=NAVY, weight=800, step=3, anim="fade"),
            D.code(p, 110, 728, 1700, 112, "이 영상의 12~18초 구도와 빠르기만 참고해 줘. 그림과 인물은 따라 하지 말고, 색은 남색 · 흰색 · 주황 세 가지로.", fs=25, valign="middle", step=3, anim="rise", dur=0.5)]
    els += D.band(p, "교육생 이름 · 얼굴 · 내부 자료는 요청문에 넣지 않습니다", 4, y=892)
    return D.slide("prompts", els, D.light_bg(n),
        "[클릭] 1 배경 영상, 2 TAESTEP, 3 참고 영상, 4 결론 띠.\n[예문] 세 문장 모두 우리가 쓴 견본이다. 이 문장으로 실제 영상을 만들어 보지는 않았다(돈이 드는 생성은 하지 않음) — [확인 필요].\n[같이 볼 것] 카메라 움직임 말은 레퍼런스 001, 그림 여러 장을 한 화풍으로 맞추는 법은 026.\n" + SRC)


@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것") + [D.H1(p, "다시 만들게 되는 까닭은 대개 이 네 가지입니다")]
    bad = [("날짜 · 인원까지 AI 영상에 넣는다", "배경만 만들고 글상자로 얹는다"), ("모든 요소를 한꺼번에 움직인다", "말하는 차례대로 하나씩 움직인다"),
           ("남의 영상 장면을 그대로 옮긴다", "구도 · 빠르기 · 길이만 참고한다"), ("AI가 그린 장비 · 동작을 그냥 쓴다", "교관이 확인하고, 틀리면 실제 사진을 쓴다")]
    els += [T(p, 110, 236, 820, 44, "이렇게 하면", fs=28, color=RED, weight=800, anim="fade"), T(p, 990, 236, 820, 44, "이렇게 바꾼다", fs=28, color=ORG, weight=800, anim="fade")]
    for k, (a, b) in enumerate(bad):
        y = 294 + k * 142
        els += [D.card(p, 110, y, 820, 122, step=k + 1, anim="rise", dur=0.5),
                T(p, 134, y + 31, 60, 60, "×", fs=38, color=RED, weight=900, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.1),
                T(p, 206, y, 700, 122, a, fs=31, color=INK, weight=600, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.15),
                T(p, 936, y + 31, 50, 60, "›", fs=44, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 990, y, 820, 122, step=k + 1, anim="rise", dur=0.5, delay=0.15, stroke=ORG, sw=3),
                T(p, 1020, y, 770, 122, b, fs=31, color=NAVY, weight=700, valign="middle", lh=1.35, step=k + 1, anim="fade", delay=0.3)]
    els += D.band(p, "소방 장비와 동작은 보기 좋은 것보다 맞는 것이 먼저입니다", 5, y=892)
    return D.slide("donts", els, D.light_bg(n), "[클릭] 1~4 줄, 5 결론 띠.\n[판단] 네 가지는 앞 장의 내용과 우리 교안 규칙을 뒤집어 정리한 것이다. 제목의 ‘대개’도 우리 경험에 따른 말이며 조사한 수치가 아니다.\n[저작권] 참고 영상의 그림 · 음악을 가져다 쓰려면 만든 곳의 허락이 필요하다. AI 도구의 업무 사용 조건은 도구마다 다르니 약관을 확인한다.\n" + SRC)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "직접 확인한 것과 못 한 것을 나눠 둡니다")]
    rows = [("직접 확인", "Vimeo 공개 정보 — 참고 영상 아홉 편의 제목 · 만든 곳 · 길이 · 대표 장면", ORG),
            ("직접 확인", "B2W 「Best Safety Training Videos Examples」 — 영상을 고른 모음 글", ORG),
            ("직접 확인", "참고 사이트 여섯 곳 — 주소가 열리는지 (2026. 12. 25. · 28.)", ORG),
            ("제3자 의견", "Malloy Studio · HeyGen · Higgsfield · OpusClip 비교 글 — 모두 도구를 파는 회사의 글", NAVY),
            ("검색 요약", "소방청 ‘불나면 살펴서 대피’ — 원문을 열어 보지 않음", NAVY),
            ("우리 판단", "15초 네 칸 · 먼저 볼 도구 · 요청문 · 시연 숫자와 장면", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 236 + k * 92
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 83, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 800, 1700, 76, "못 한 것: 참고 영상 끝까지 보기(자동 접속이 막힘) · 도구 직접 써 보기 · 공식 가격과 업무 사용 조건 맞춰 보기", fs=26, color=RED, weight=700, lh=1.4, step=1, anim="fade", delay=0.5))
    els += D.band(p, "도구와 가격은 자주 바뀝니다. 쓰기 직전에 공식 누리집을 봅니다", 2, y=892)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://www.b2w.tv/blog/best-safety-training-videos-examples\n- https://www.yumyumvideos.com/blog/motion-graphics-animation-trends/\n- https://www.youtube.com/watch?v=YV8TT9LRBrY (TED-Ed, Is fire a solid, a liquid, or a gas?)\n- https://motionographer.com · https://www.artofthetitle.com · https://lottiefiles.com · https://www.youtube.com/@kurzgesagt\n"
        "- AI 도구 비교 글: malloystudio.ai · heygen.com · higgsfield.ai · opus.pro 의 블로그(각자 자기 제품을 앞세운 글이라 순위는 옮기지 않음)\n" + SRC)


if __name__ == "__main__":
    D.save()
