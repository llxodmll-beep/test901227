#!/usr/bin/env python3
# 레퍼런스 001 — AI 영상 카메라 움직임(2026-12-24). python3 tools/ref-daily/r001_ai_camera.py
from lib import *

D = Deck(1, "레퍼런스 001 · AI 영상 카메라 움직임 — 프롬프트에 쓰는 카메라 말 사전",
         "AI 영상(이미지→영상)을 시킬 때 쓰는 카메라 말 8가지 · 프롬프트 뼈대 · 바로 쓰는 예문 — 장마다 움직이는 시연",
         "레퍼런스 001 · AI 영상 카메라 움직임")
T, S, I, L = D.T, D.S, D.I, D.L
IMG_A = "media/drone-command-1.jpg"; IMG_B = "media/drone-command-day.jpg"
SRCNOTE = "※ 출처는 2026-12-24 검색 결과 요약으로 확인. 안내서 원문 페이지는 이 작업 환경에서 열리지 않아 직접 읽지 못함 → 마지막 장 「출처 · 확인 범위」."
REPLAY = "\n[다시 보기] ← 한 번 → 한 번 누르면 이 장의 움직임이 처음부터 다시 돈다."

@D.add
def cover(n, N):
    p = "cv"; els = [
        S(p, 0, 0, 1060, 1080, "#04101F", shape="rect", radius=0, alpha=0.5, anim="fade"),
        T(p, 110, 150, 900, 40, "매일 레퍼런스 · 001 · 2026. 12. 24.", fs=26, color="#F4A261", weight=800, anim="fade"),
        T(p, 110, 220, 900, 270, "AI 영상,<br>카메라 말부터", fs=104, color=WHITE, weight=900, lh=1.15, anim="mask", dur=0.8),
        S(p, 110, 510, 120, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.5),
        T(p, 110, 550, 880, 140, "‘멋지게 움직여 줘’ 대신 <b>카메라가 무엇을 하는지</b> 한 줄로.<br>프롬프트에 쓰는 카메라 말 8가지와 바로 쓰는 예문", fs=30, color="#DCE4F0", weight=600, lh=1.5, anim="fade", delay=0.7),
        T(p, 110, 930, 900, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, {"src": IMG_A, "motion": "zoom-in", "speed": 0.8, "amt": 0.8, "tone": "none", "dim": 0,
        "fx": [{"t": "glow", "x": 68, "y": 44, "r": 9, "c": "fire", "a": 0.5}, {"t": "smoke", "x": 55, "y": 30, "r": 30, "a": 0.25}]},
        "[이 교안] 매일 한 가지 주제를 검색 · 분석해 만드는 레퍼런스 교안의 첫 회차. 오늘 주제는 AI 영상(이미지→영상)을 시킬 때 쓰는 ‘카메라 말’.\n"
        "[표지] 정지 그림 + 천천히 다가가기(B1) + 불빛(F2) · 연기(F3). 이 표지 자체가 ‘밀고 들어가기’ 시연이다. 시네마틱 영상 표지는 매일 만드는 레퍼런스에는 넣지 않음(정지 표지).\n[그림] 기존 교안 그림 media/drone-command-1.jpg (연출 그림).", tr="fade")

@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "카메라가 할 일을 ‘한 줄, 한 가지’로 적으면 결과가 달라집니다")]
    items = [("1", "카메라 말을 쓴다", "밀고 들어가기 · 따라가기 · 돌기처럼<br>영화에서 쓰는 말을 AI 영상<br>모델이 알아듣는다. 모델마다<br>잘 듣는 말은 조금 다르다."),
             ("2", "그림이 있으면 움직임만", "이미지→영상에서는 구도 · 대상 ·<br>조명 · 화풍을 그림이 이미 정한다.<br>글에는 <b>무엇이 어떻게<br>움직이는지</b>만."),
             ("3", "한 컷에 한 움직임", "여러 카메라 움직임을 한 문장에<br>섞으면 서로 부딪친다.<br>짧은 시안으로 먼저 확인한다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 470, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "교안에 넣을 AI 영상 = 그림 한 장 + 카메라 한 줄 + 짧은 시안", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 세 가지를 클릭마다 하나씩. ① 카메라 말 ② 그림이 있으면 움직임만 ③ 한 컷에 한 움직임.\n[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n"
        "[출처] ① · ③ Google Vertex AI Veo 프롬프트 안내서(카메라 움직임 = 선택 요소), Kapwing · Artlist · Luma 카메라 말 모음(제3자) ② Runway Image to Video Prompting Guide ③ Leonardo.ai Veo 3 안내(서로 부딪치는 샷 종류를 함께 쓰지 말 것).\n" + SRCNOTE)

@D.add
def frame(n, N):
    p = "fr"; els = D.chrome(n, N, "프롬프트 뼈대") + [D.H1(p, "프롬프트는 일곱 칸 — 카메라 움직임은 그중 한 칸입니다")]
    base = [("대상", "누가 · 무엇이", "소방관 두 명"), ("동작", "무엇을 하는가", "호스를 끌고 전진"), ("배경", "어디서 · 언제", "연기 찬 창고 통로"), ("화풍", "어떤 느낌의 화면", "사실적인 다큐 영상")]
    opt = [("카메라 움직임", "카메라가 무엇을 하는가", "뒤에서 천천히 따라감"), ("구도", "어디서 얼마나 크게", "허리 높이 · 넓게"), ("분위기", "빛 · 색 · 날씨", "주황 불빛 · 짙은 연기")]
    els += [T(p, 110, 232, 600, 40, "기본 네 칸", fs=26, color=MUT, weight=800, anim="fade")]
    for k, (a, b, c) in enumerate(base):
        x = 110 + k * 430
        els += [D.card(p, x, 280, 400, 230, step=1, anim="rise", delay=k * 0.1),
                T(p, x + 28, 300, 344, 56, a, fs=38, color=NAVY, weight=800, step=1, anim="fade", delay=k * 0.1 + 0.1),
                T(p, x + 28, 362, 344, 40, b, fs=24, color=MUT, weight=600, step=1, anim="fade", delay=k * 0.1 + 0.1),
                T(p, x + 28, 420, 344, 60, "예) " + c, fs=26, color=INK, weight=600, step=1, anim="fade", delay=k * 0.1 + 0.15)]
    els += [T(p, 110, 548, 900, 40, "선택 세 칸 — 넣을수록 화면을 내가 정한다", fs=26, color=MUT, weight=800, step=2, anim="fade")]
    for k, (a, b, c) in enumerate(opt):
        x = 110 + k * 573
        hot = k == 0
        els += [S(p, x, 596, 553, 230, NAVY if hot else WHITE, radius=18, stroke=NAVY if hot else LINE, sw=2, step=2, anim="rise", delay=k * 0.1),
                T(p, x + 28, 616, 497, 56, a, fs=38, color=WHITE if hot else NAVY, weight=800, step=2, anim="fade", delay=k * 0.1 + 0.1),
                T(p, x + 28, 678, 497, 40, b, fs=24, color="#C9D3E3" if hot else MUT, weight=600, step=2, anim="fade", delay=k * 0.1 + 0.1),
                T(p, x + 28, 736, 497, 60, "예) " + c, fs=26, color="#FFD9B8" if hot else INK, weight=600, step=2, anim="fade", delay=k * 0.1 + 0.15)]
    els += D.band(p, "오늘은 이 한 칸, ‘카메라 움직임’만 봅니다", 3)
    return D.slide("frame", els, D.light_bg(n),
        "[말할 내용] 글만으로 영상을 만들 때(텍스트→영상)의 뼈대. 기본 네 칸(대상 · 동작 · 배경 · 화풍)에 선택 세 칸(카메라 움직임 · 구도 · 분위기)을 더한다. 칸의 예시는 설명용으로 직접 지은 것.\n[클릭] 1 기본 네 칸, 2 선택 세 칸, 3 결론 띠.\n"
        "[출처] Google Vertex AI 「Veo video generation prompt guide」 — 카메라 움직임(camera motion)을 구도(composition)와 함께 선택 요소로 두고, 예로 POV · aerial view · drone tracking · tracking shot 을 든다(검색 요약). 일곱 칸의 이름 묶음은 여러 안내서(Google · Replicate 소개 글)의 공통 틀을 우리말로 옮긴 것 — [확인 필요] 원문의 정확한 항목 이름 · 순서.\n" + SRCNOTE)

def demo(sid, kicker, title, a, b, band, notes):
    """두 칸 시연: (kb, 우리말, 영어, 쉬운 영어, 언제, 그림, 빠르기, 크기)"""
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, (kb, ko, en, plain, when, img) in enumerate((a, b)):
            x = 110 + k * 870
            els += [I(p, x, 232, 830, 420, img, kb=kb, kbSpeed=3.2, kbAmt=2.2, radius=14, anim="fade", dur=0.4, delay=k * 0.15),
                    T(p, x, 672, 430, 56, ko, fs=40, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.2 + k * 0.15),
                    D.tag(p, x + 830 - 330, 680, 330, en, anim="fade", delay=0.3 + k * 0.15),
                    T(p, x, 738, 830, 40, "쉬운 말: <b>" + plain + "</b>", fs=24, color=MUT, weight=600, font="mono", anim="fade", delay=0.3 + k * 0.15),
                    T(p, x, 786, 830, 90, when, fs=26, color=INK, weight=500, lh=1.45, step=1, anim="rise", delay=k * 0.15)]
        els += D.band(p, band, 2)
        return D.slide(sid, els, D.light_bg(n), notes + REPLAY)
    return fn

D.add(demo("m1", "카메라 말 ① ② — 앞뒤", "앞뒤로 움직이면 ‘무엇을 볼지’가 바뀝니다",
    ("zoom-in", "밀고 들어가기", "slow dolly in", "push in", "한 곳에 눈을 모을 때 — 발화 지점 · 계기판 · 표정.<br>표지 · 사례 장의 첫 장면에 잘 맞는다.", IMG_A),
    ("zoom-out", "빠져나오기", "dolly out", "pull back", "전체 상황을 드러낼 때 — 한 대에서 현장 전체로.<br>‘그래서 전체는 이렇다’는 정리 장면에.", IMG_B),
    "눈을 모을 땐 밀고, 전체를 보일 땐 빠진다",
    "[말할 내용] 왼쪽 = 밀고 들어가기(dolly in / push in), 오른쪽 = 빠져나오기(dolly out / pull back). 화면의 움직임은 정지 그림을 TAESTEP 의 kb(zoom-in · zoom-out)로 흉내 낸 것 — 실제 AI 영상은 원근 · 가림까지 함께 바뀐다(8장).\n[클릭] 1 언제 쓰나, 2 결론 띠.\n"
    "[출처] dolly = 카메라 전체가 레일 위에서 앞뒤로 움직이는 것(Google 독일어 블로그 「Effektive Prompts für Veo 3」 검색 요약). ‘쉬운 말’(push in · pull back)은 Kling 이 영화 현장 말 대신 쓰는 낱말이라고 제3자 안내서가 정리한 것 — [확인 필요] Kling 공식 문서.\n[그림] media/drone-command-1.jpg · drone-command-day.jpg (기존 교안의 연출 그림)."))

D.add(demo("m2", "카메라 말 ③ ④ — 옆 · 위", "옆으로 흐르면 ‘이어짐’, 위로 오르면 ‘규모’가 보입니다",
    ("pan-left", "옆으로 훑기", "pan / truck", "pan right", "늘어선 것을 차례로 보일 때 — 차량 대열 · 장비 진열.<br>제자리에서 고개만 돌리면 pan, 카메라가 옆으로 가면 truck.", IMG_B),
    ("rise", "떠오르기", "crane up", "rise up", "규모 · 배치를 한눈에 보일 때 — 지상에서 상공으로.<br>다수사상자 · 통제선처럼 ‘구역’을 말하는 장에.", IMG_A),
    "차례는 옆으로, 규모는 위로",
    "[말할 내용] 왼쪽 = 옆으로 훑기(pan · truck), 오른쪽 = 떠오르기(crane up). kb(pan-left · rise)로 흉내 낸 시연.\n[클릭] 1 언제 쓰나, 2 결론 띠.\n"
    "[출처] crane 은 규모를 보여 준다 · pan/tilt 는 잘 듣는다(제3자 카메라 말 모음: Kapwing · Artlist · Luma — 검색 요약). pan 과 truck 의 구분(제자리 회전 / 카메라 이동)은 일반 촬영 용어."))

@D.add
def orbit(n, N):
    p = "ob"; els = D.chrome(n, N, "카메라 말 ⑤ ⑥ ⑦ ⑧ — 정지 그림으로는 못 하는 것") + [D.H1(p, "돌기 · 따라가기는 AI 영상이어야 나옵니다")]
    # 왼쪽: 돌기
    els += [D.card(p, 110, 232, 830, 420, anim="fade", dur=0.4),
            S(p, 475, 392, 100, 100, NAVY, shape="ellipse", html="대상", fs=24, anim="pop", delay=0.2),
            S(p, 345, 262, 360, 360, "none", shape="ellipse", stroke=LINE, sw=3, dash=1, anim="fade", delay=0.2),
            S(p, 683, 420, 44, 44, ORG, shape="ellipse", anim="path", path="M 705 442 A 180 180 0 1 1 345 442 A 180 180 0 1 1 705 442", pathTrail=True, dur=7, delay=0.6),
            T(p, 130, 250, 220, 40, "카메라 ●", fs=24, color=ORG, weight=800, anim="fade", delay=0.4),
            T(p, 110, 672, 430, 56, "돌기", fs=40, color=NAVY, weight=800, anim="fade", delay=0.2),
            D.tag(p, 610, 680, 330, "slow orbit around", anim="fade", delay=0.3),
            T(p, 110, 738, 830, 40, "쉬운 말: <b>orbit slowly</b> · 반 바퀴면 180-degree arc", fs=24, color=MUT, weight=600, font="mono", anim="fade", delay=0.3),
            T(p, 110, 786, 830, 90, "대상을 여러 면에서 보일 때 — 장비 · 기종 · 차량 소개.<br>뒷면이 드러나므로 정지 그림 확대로는 만들 수 없다.", fs=26, color=INK, lh=1.45, step=1, anim="rise")]
    # 오른쪽: 따라가기
    x = 980
    els += [D.card(p, x, 232, 830, 420, anim="fade", dur=0.4, delay=0.15),
            S(p, 1050, 360, 690, 3, LINE, shape="rect", radius=0, anim="fade", delay=0.3),
            S(p, 1050, 520, 690, 3, LINE, shape="rect", radius=0, anim="fade", delay=0.3),
            S(p, 1690, 312, 100, 100, NAVY, shape="ellipse", html="대상", fs=24, anim="path", path="M 1100 362 L 1740 362", dur=7, delay=0.6),
            S(p, 1718, 500, 44, 44, ORG, shape="ellipse", anim="path", path="M 1100 522 L 1740 522", pathTrail=True, dur=7, delay=0.6),
            T(p, 1010, 580, 600, 40, "카메라 ● 가 같은 빠르기로 함께 간다", fs=24, color=ORG, weight=800, anim="fade", delay=0.4),
            T(p, x, 672, 430, 56, "따라가기", fs=40, color=NAVY, weight=800, anim="fade", delay=0.35),
            D.tag(p, x + 500, 680, 330, "tracking shot", anim="fade", delay=0.45),
            T(p, x, 738, 830, 40, "쉬운 말: <b>track forward</b> · 1인칭은 POV · 고정은 static", fs=24, color=MUT, weight=600, font="mono", anim="fade", delay=0.45),
            T(p, x, 786, 830, 90, "움직이는 사람 · 차량과 함께 갈 때 — 진입 · 출동 장면.<br>1인칭(POV)은 ‘내가 들어간다’, 고정(static)은 관찰 · 기록 느낌.", fs=26, color=INK, lh=1.45, step=1, anim="rise", delay=0.15)]
    els += D.band(p, "시점이 대상 둘레로 움직이면 → 정지 그림 확대가 아니라 AI 영상", 2)
    return D.slide("orbit", els, D.light_bg(n),
        "[말할 내용] ⑤ 돌기(orbit) ⑥ 따라가기(tracking) ⑦ 1인칭(POV) ⑧ 고정(static). 도식은 경로 따라 움직이기(A15)로 그린 것 — 주황 점 = 카메라.\n[클릭] 1 언제 쓰나, 2 결론 띠.\n"
        "[출처] orbit 은 대상을 여러 면에서 드러내고, tracking 은 움직임을 따라간다 · ‘orbit around subject’ · ‘360-degree camera orbit’ · 일부만 돌 때는 90 · 180도(제3자 카메라 말 모음, 검색 요약). POV · tracking shot · aerial view · drone tracking 은 Google Vertex AI 안내서의 카메라 말 예." + REPLAY)

@D.add
def zoomdolly(n, N):
    p = "zd"; els = D.chrome(n, N, "가장 흔한 실수") + [D.H1(p, "‘zoom in’ 과 ‘dolly in’ 은 다른 말입니다")]
    cols = [("zoom in", "렌즈만 당긴다", ["카메라는 제자리", "화면이 통째로 커진다", "앞 · 뒤 물체 사이가 그대로", "TAESTEP 의 B1(zoom-in)이 이것"], WHITE, NAVY, INK),
            ("dolly in", "카메라가 걸어 들어간다", ["카메라가 앞으로 이동", "가까운 것이 더 빨리 커진다", "가려졌던 것이 드러난다(입체감)", "AI 영상에 시킬 것은 대개 이쪽"], NAVY, WHITE, "#DCE4F0")]
    for k, (en, ko, rows, fill, c1, c2) in enumerate(cols):
        x = 110 + k * 870
        els += [S(p, x, 240, 830, 600, fill, radius=18, stroke=NAVY if k else LINE, sw=2, step=k + 1, anim="left" if k == 0 else "right", dur=0.6),
                T(p, x + 44, 272, 740, 80, en, fs=60, color=c1 if k == 0 else "#FFB27A", weight=900, font="mono", lh=1.1, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 44, 366, 740, 56, ko, fs=38, color=c1, weight=800, step=k + 1, anim="fade", delay=0.2),
                S(p, x + 44, 440, 742, 2, LINE if k == 0 else "#4A5A75", shape="rect", radius=0, step=k + 1, anim="wipe", delay=0.25)]
        for r, t in enumerate(rows):
            els.append(T(p, x + 44, 470 + r * 86, 740, 70, "· " + t, fs=30, color=c2, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.3 + r * 0.08))
    els += D.band(p, "다가가는 장면을 원하면 zoom 이 아니라 dolly in(push in)이라고 씁니다", 3)
    return D.slide("zoomdolly", els, D.light_bg(n),
        "[말할 내용] zoom 은 렌즈의 초점거리만 바뀌고, dolly 는 카메라 자리가 바뀐다. 그래서 dolly 에서는 가까운 물체와 먼 물체가 다른 빠르기로 움직인다(입체감).\n[클릭] 1 zoom in, 2 dolly in, 3 결론 띠.\n"
        "[출처] ‘dolly in 을 뜻하면서 zoom in 이라고 쓰는 것이 초보의 가장 흔한 실수’(제3자 안내서 — 검색 요약, 한 곳의 의견). zoom 과 dolly 의 광학적 차이는 일반 촬영 지식. dolly 정의는 Google 독일어 블로그 검색 요약.")

@D.add
def i2v(n, N):
    p = "iv"; els = D.chrome(n, N, "이미지 → 영상") + [D.H1(p, "그림을 넣었다면, 글에는 움직임만 적습니다")]
    els += [S(p, 110, 240, 620, 600, NAVY, radius=18, step=1, anim="rise", dur=0.6),
            T(p, 150, 272, 540, 40, "그림이 이미 정한 것", fs=26, color="#FFB27A", weight=800, step=1, anim="fade", delay=0.1),
            T(p, 150, 326, 540, 280, "구도<br>대상<br>조명<br>화풍", fs=50, color=WHITE, weight=800, lh=1.42, step=1, anim="fade", delay=0.2),
            T(p, 150, 700, 540, 110, "→ 글로 다시 설명하지 않는다.<br>보이는 물건을 하나하나 되풀이하지 않는다.", fs=26, color="#DCE4F0", weight=500, lh=1.5, step=1, anim="fade", delay=0.3),
            T(p, 790, 240, 1000, 40, "글로 적을 것 — 움직임 다섯 가지", fs=26, color=MUT, weight=800, step=2, anim="fade")]
    rows = [("대상의 움직임", "소방관이 관창을 들어 올린다"), ("주변의 움직임", "연기가 오른쪽으로 흐른다 · 물보라가 인다"), ("카메라의 움직임", "천천히 밀고 들어간다"), ("느낌 · 박자", "느리고 묵직하게, 끝에서 멈춘다"), ("방향 · 빠르기", "왼쪽에서 오른쪽으로, 천천히")]
    for r, (a, b) in enumerate(rows):
        y = 292 + r * 110
        els += [D.card(p, 790, y, 1020, 96, radius=14, step=2, anim="left", delay=r * 0.1),
                T(p, 818, y, 300, 96, a, fs=30, color=ORG if r == 2 else NAVY, weight=800, valign="middle", step=2, anim="fade", delay=r * 0.1 + 0.1),
                T(p, 1130, y, 660, 96, b, fs=26, color=INK, weight=500, valign="middle", step=2, anim="fade", delay=r * 0.1 + 0.1)]
    els += D.band(p, "그림 = 무엇이 보이나 · 글 = 무엇이 어떻게 움직이나", 3)
    return D.slide("i2v", els, D.light_bg(n),
        "[말할 내용] 교안용 AI 영상은 대부분 이미지→영상이다(정확한 복장 · 차량 그림을 먼저 만들고 그것을 움직임). 이때 글에는 움직임만.\n[클릭] 1 그림이 정한 것, 2 글로 적을 것, 3 결론 띠.\n"
        "[출처] Runway 「Image to Video Prompting Guide」(Gen-4.5 기준) — 입력 그림이 구도 · 대상 · 조명 · 화풍을 정하고, 글은 움직임 · 카메라 · 시간 흐름을 적는다. 움직임 갈래: subject action · environmental motion · camera motion · motion style & timing · direction & speed. ‘보이는 물건을 되풀이하지 말 것 · 부정문 대신 긍정문’은 제3자 정리(검색 요약). 오른쪽 예문은 설명용으로 직접 지은 것.\n" + SRCNOTE)

@D.add
def vocab(n, N):
    p = "vc"; els = D.chrome(n, N, "한 장 사전") + [D.H1(p, "영화 말이 안 먹히면, 쉬운 말로 바꿔 씁니다")]
    rows = [["우리말", "영화 말", "쉬운 말", "교안에서 쓰는 곳"],
            ["밀고 들어가기", "dolly in", "push in", "발화 지점 · 계기 · 표정에 눈 모으기"],
            ["빠져나오기", "dolly out", "pull back", "한 곳 → 현장 전체"],
            ["옆으로 훑기", "pan · truck", "pan left / right", "차량 대열 · 장비 진열"],
            ["위아래 훑기", "tilt", "tilt up / down", "건물 높이 · 사다리 전개"],
            ["떠오르기", "crane up", "rise up", "구역 · 배치 · 규모"],
            ["돌기", "orbit · arc", "orbit slowly", "장비 · 기종 소개"],
            ["따라가기", "tracking shot", "track forward", "진입 · 출동"],
            ["고정", "static shot", "static camera", "관찰 · 기록 · 비교"]]
    els.append(dict(id=D.nid(p), type="table", x=110, y=236, w=1700, h=640, rows=rows, head=True, stripe=True, fs=27, step=0, anim="fade", dur=0.5))
    els += D.band(p, "먼저 영화 말 → 안 나오면 쉬운 말 → 그래도 안 나오면 한 가지로 줄이기", 1)
    return D.slide("vocab", els, D.light_bg(n),
        "[말할 내용] 같은 움직임의 두 가지 이름. 모델마다 잘 듣는 말이 달라서, 영화 말로 안 나오면 쉬운 영어로 바꿔 본다.\n[클릭] 1 결론 띠.\n"
        "[출처] ‘쉬운 말’ 열(push in · pull back · pan left/right · tilt up/down · track forward · orbit slowly · static camera)은 Kling 이 쓰는 낱말이라고 제3자 안내서가 정리한 것. Runway · Kling · Seedance 에서 두루 통하는 말로 slow dolly in · tracking · crane up 을 꼽은 것도 제3자 안내서(검색 요약). ‘rise up’ 과 ‘교안에서 쓰는 곳’ 열은 [판단] 직접 붙인 것. [확인 필요] 각 회사 공식 문서의 낱말.")

@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 예문 — 이미지 → 영상") + [D.H1(p, "그림 한 장에 붙여 쓰는 카메라 한 줄 여섯 개")]
    rows = [("표지 · 사례 첫 장면", "Slow dolly in toward the burning roof. Smoke drifts to the right."),
            ("현장 전체 보이기", "Camera pulls back slowly to reveal the whole fire scene."),
            ("차량 대열 · 장비 진열", "Slow pan right along the line of fire engines. Emergency lights flash."),
            ("구역 · 배치 설명 앞", "Crane up from ground level to a high aerial view of the site."),
            ("장비 · 기종 소개", "Slow 180-degree orbit around the drone on the landing pad."),
            ("진입 장면", "Tracking shot following two firefighters walking into the smoky corridor.")]
    for r, (a, b) in enumerate(rows):
        y = 236 + r * 108
        st = 1 + r // 3
        els += [T(p, 110, y, 400, 94, a, fs=28, color=NAVY, weight=800, valign="middle", step=st, anim="fade", delay=(r % 3) * 0.12),
                D.code(p, 520, y, 1290, 94, b, fs=26, valign="middle", step=st, anim="left", delay=(r % 3) * 0.12)]
    els += D.band(p, "한 줄에 카메라 움직임은 하나 · ‘slow’ 를 붙여 차분하게", 3)
    return D.slide("prompts", els, D.light_bg(n),
        "[말할 내용] 이미지→영상용 예문. 그림(구도 · 대상 · 복장)은 따로 정확하게 만들어 넣고, 글은 이 한 줄만. 영어로 쓰는 편이 잘 듣는다는 것이 여러 안내서의 공통된 전제.\n[클릭] 1 위 세 줄, 2 아래 세 줄, 3 결론 띠.\n"
        "[주의] 예문은 오늘 찾은 원칙(카메라 말 + 움직임만 + 한 컷 한 움직임)에 맞춰 직접 지은 것 — 실제 결과는 모델 · 그림마다 다르므로 짧은 시안으로 먼저 확인. 소방 복장 · 차량 · 계급장은 AI 영상이 바꾸어 그릴 수 있으니 결과물을 「소방 레퍼런스」 교안과 대조.\n[확인하지 못한 것] 이 예문들로 실제 영상을 만들어 보지는 않았다(영상 생성은 크레딧 승인이 필요).")

@D.add
def donts(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것", dark=True) + [D.H1(p, "결과가 흐트러지는 네 가지", color=WHITE)]
    rows = [("한 문장에 카메라 움직임 여러 개", "dolly in + orbit + crane … 서로 부딪친다 → 한 컷에 하나"),
            ("‘zoom’ 이라고 쓰고 다가가기를 기대", "다가가는 것은 dolly in · push in"),
            ("‘~하지 마’ 식의 부정문", "‘흔들리지 않게’ 대신 static camera · smooth 처럼 원하는 것을 적는다"),
            ("빠르게 휙 돌리기(whip pan)", "잘 안 나온다는 평 — 느린 pan · tilt 가 안정적")]
    for r, (a, b) in enumerate(rows):
        y = 250 + r * 152
        els += [S(p, 110, y, 1700, 132, "#12284A", radius=16, stroke="#2A4168", sw=2, step=r + 1, anim="rise", dur=0.5),
                T(p, 150, y + 14, 80, 104, "✕", fs=54, color="#FF8A4C", weight=900, valign="middle", step=r + 1, anim="pop", delay=0.15),
                T(p, 240, y + 16, 1530, 52, a, fs=34, color=WHITE, weight=800, step=r + 1, anim="fade", delay=0.15),
                T(p, 240, y + 72, 1530, 44, b, fs=26, color="#C9D3E3", weight=500, step=r + 1, anim="fade", delay=0.2)]
    els += D.band(p, "한 컷 = 그림 한 장 + 카메라 한 가지 + 긍정문", 5)
    return D.slide("donts", els, D.dark_bg(),
        "[말할 내용] 클릭마다 하나씩.\n[클릭] 1~4 항목, 5 결론 띠.\n"
        "[출처] ① 서로 부딪치는 샷 종류를 한 프롬프트에 함께 쓰지 말 것(Leonardo.ai 「Mastering Prompts for Veo 3」), 움직임 조합은 조심해서(제3자) ② 제3자 안내서 ③ Runway 안내 — 긍정문만 쓰기(제3자 정리) ④ whip pan 은 믿기 어렵고 pan · tilt 는 된다(제3자, 한 곳의 의견). 모두 검색 요약 기준.", tr="fade")

@D.add
def apply(n, N):
    p = "ap"; els = D.chrome(n, N, "TAESTEP 에 넣기") + [D.H1(p, "영상이면 V1 · V2, 정지 그림이면 B 코드로 흉내 냅니다")]
    cols = [("AI 영상을 받았을 때", [("V1", "장 배경 영상", "bg.src: mp4 + poster + vkb"), ("V2", "그림 자리 영상", "image vsrc: mp4 + src: 포스터")], "1080p · 초당 2.5Mbps 안팎 · faststart · 소리 없음"),
            ("정지 그림뿐일 때", [("B1 · B2", "밀기 · 빠지기 흉내", "bg.motion: zoom-in / zoom-out"), ("B3~B6", "옆 · 위아래 흉내", "pan-left · pan-right · rise · fall")], "돌기 · 따라가기 · 1인칭은 흉내 낼 수 없다 → AI 영상")]
    for k, (h, items, foot) in enumerate(cols):
        x = 110 + k * 870
        els += [D.card(p, x, 240, 830, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 268, 750, 56, h, fs=38, color=NAVY, weight=800, step=k + 1, anim="fade", delay=0.1)]
        for r, (cd, nm, cfg) in enumerate(items):
            y = 350 + r * 170
            els += [D.tag(p, x + 40, y + 6, 150, cd, fill=ORG if k == 0 else NAVY, step=k + 1, anim="pop", delay=0.2 + r * 0.1),
                    T(p, x + 210, y, 580, 52, nm, fs=32, color=INK, weight=800, step=k + 1, anim="fade", delay=0.2 + r * 0.1),
                    D.code(p, x + 40, y + 62, 750, 70, cfg, step=k + 1, anim="fade", delay=0.25 + r * 0.1)]
        els.append(T(p, x + 40, 716, 750, 100, foot, fs=26, color=MUT, weight=600, lh=1.45, step=k + 1, anim="fade", delay=0.45))
    els += D.band(p, "지시 예: 「3장 배경 V1, 카메라는 밀고 들어가기」", 3)
    return D.slide("apply", els, D.light_bg(n),
        "[말할 내용] 오늘 내용을 TAESTEP 교안에 넣는 두 길. 코드는 「슬라이드 모션 · 효과 레퍼런스」와 같다(docs/TAESTEP-모션-레퍼런스.md).\n[클릭] 1 영상, 2 정지 그림, 3 결론 띠.\n"
        "[출처] 저장소 CLAUDE.md 「TAESTEP 발표 화면의 영상」(1080p · 2.5Mbps · faststart) · taestep 스킬(V1 · V2 · B1~B6).")

@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "오늘 본 자료와, 확인하지 못한 것")]
    rows = [["자료", "쓴 곳", "확인"],
            ["Google Vertex AI · Veo 프롬프트 안내서", "뼈대 · 카메라 말 예", "검색 요약"],
            ["Runway · Image to Video Prompting Guide", "그림이 정한 것 · 움직임 다섯 갈래", "검색 요약"],
            ["Google 블로그(독일어) · Veo 3 프롬프트", "dolly 의 뜻", "검색 요약"],
            ["Leonardo.ai · Mastering Prompts for Veo 3", "부딪치는 샷을 섞지 말 것", "검색 요약"],
            ["Kapwing · Artlist · Luma 등 카메라 말 모음", "쉬운 말 · 흔한 실수", "제3자 · 검색 요약"]]
    els.append(dict(id=D.nid(p), type="table", x=110, y=236, w=1700, h=430, rows=rows, head=True, stripe=True, fs=26, step=0, anim="fade", dur=0.5))
    els += [S(p, 110, 690, 1700, 190, "#FFF4EC", radius=16, stroke="#F3C7A6", sw=2, step=1, anim="rise"),
            T(p, 146, 706, 1630, 40, "확인하지 못한 것", fs=26, color=ORG, weight=800, step=1, anim="fade", delay=0.1),
            T(p, 146, 750, 1630, 120, "· 안내서 <b>원문 페이지</b>는 작업 환경에서 열리지 않아 직접 읽지 못했습니다(검색 결과 요약만 확인).<br>· 예문으로 <b>실제 영상</b>을 만들어 보지 않았습니다. 모델별 차이는 시안으로 확인이 필요합니다.", fs=26, color=INK, weight=500, lh=1.5, step=1, anim="fade", delay=0.15)]
    els += D.band(p, "기준일 2026. 12. 24. — AI 영상 모델은 자주 바뀌므로 쓰기 전에 다시 확인", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n· Google Vertex AI — https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide\n· Runway — https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide\n· Google 블로그(독일어) — https://blog.google/intl/de-de/produkte/suchen-entdecken/effektive-prompts-veo-3\n· Leonardo.ai — https://www.leonardo.ai/news/mastering-prompts-for-veo-3\n· Kapwing — https://www.kapwing.com/resources/the-complete-ai-camera-prompt-guide-77-shots-and-movements/\n· Artlist — https://artlist.io/blog/camera-shots-ai/\n· Luma — https://lumalabs.ai/news/ai-camera-movement-prompts\n· Replicate(Veo 3) — https://replicate.com/blog/veo-3\n"
        "[확인 범위] 2026-12-24 웹 검색 결과 요약으로 확인. 위 주소의 원문은 이 작업 환경의 네트워크 설정으로 열리지 않았다. 원문과 다를 수 있는 곳은 장마다 notes 에 [확인 필요]로 표시.\n[클릭] 1 확인하지 못한 것, 2 결론 띠.")

if __name__ == "__main__":
    D.save()
