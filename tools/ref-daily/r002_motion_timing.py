#!/usr/bin/env python3
# 레퍼런스 002 — 모션 타이밍(2026-12-24 저녁 회차). python3 tools/ref-daily/r002_motion_timing.py
from lib import *

D = Deck(2, "레퍼런스 002 · 모션 타이밍 — 얼마나 빠르게, 언제 넣나",
         "움직임의 길이 · 가속 · 차례 · 넣을 곳과 뺄 곳 — 같은 효과를 길이만 바꿔 견주는 시연",
         "레퍼런스 002 · 모션 타이밍")
T, S, I, L = D.T, D.S, D.I, D.L
SRCNOTE = "※ 출처는 2026-12-24 검색 결과 요약 · 논문 초록 발췌로 확인. 원문 전체는 읽지 못함 → 마지막 장 「출처 · 확인 범위」."
REPLAY = "\n[다시 보기] ← 한 번 → 한 번 누르면 이 장의 움직임이 처음부터 다시 돈다."

@D.add
def cover(n, N):
    p = "cv"; els = [
        T(p, 110, 150, 1200, 40, "매일 레퍼런스 · 002 · 2026. 12. 24.", fs=26, color="#F4A261", weight=800, anim="fade"),
        T(p, 110, 220, 1500, 280, "모션은<br>‘몇 초’가 절반입니다", fs=104, color=WHITE, weight=900, lh=1.15, anim="mask", dur=0.8),
        T(p, 110, 540, 1300, 100, "같은 효과도 길이 · 가속 · 차례에 따라 고급스럽거나 답답해집니다.<br>얼마나 빠르게, 그리고 언제 넣고 언제 뺄지", fs=30, color="#DCE4F0", weight=600, lh=1.5, anim="fade", delay=0.6)]
    for k, (d, lab) in enumerate([(0.2, "0.2초"), (0.7, "0.7초"), (2.4, "2.4초")]):
        y = 730 + k * 70
        els += [T(p, 110, y - 8, 150, 44, lab, fs=26, color="#C9D3E3", weight=700, font="mono", anim="fade", delay=0.8),
                S(p, 270, y, 1540, 26, "#17305A", shape="rect", radius=13, anim="fade", delay=0.8),
                S(p, 270, y, 1540, 26, ORG if k == 1 else "#5E7399", shape="rect", radius=13, anim="wipe", dur=d, delay=1.3)]
    els.append(T(p, 110, 960, 1200, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 같은 닦아내기(A8)를 0.2 · 0.7 · 2.4초로 견주는 막대 세 줄이 표지의 시연이다. 가운데(주황)가 교안에서 쓰는 길이.\n[이 교안] 갈래 B(슬라이드 모션 · 효과). 효과의 종류는 「슬라이드 모션 · 효과 레퍼런스」(79장)에 있으므로, 이 회차는 ‘값’ — 길이 · 가속 · 차례 · 넣을 곳 — 만 다룬다." + REPLAY, tr="fade")

@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "짧게, 부드럽게 멈추고, 말과 같은 때에")]
    items = [("1", "가장 짧게", "거슬리지 않는 선에서<br>가장 짧은 길이를 고른다.<br>흔한 실수는 짧은 쪽이 아니라<br><b>너무 긴 쪽</b>이다."),
             ("2", "부드럽게 멈춘다", "같은 빠르기로 움직이면(linear)<br>기계처럼 보인다. 들어오는 것은<br>빠르게 출발해 <b>천천히 멈추게</b>."),
             ("3", "말과 같은 때에", "움직인다고 더 배우지는 않는다.<br>설명하는 그 순간에 나타나는<br><b>신호</b>일 때 도움이 된다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 470, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "효과를 고르기 전에 길이 · 가속 · 때부터 정합니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[말할 내용] 세 가지를 클릭마다 하나씩.\n[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n"
        "[출처] ① · ② Nielsen Norman Group 「Animation Duration」(화면 UI 기준: 대부분 100~500ms, 거슬리지 않는 가장 짧은 길이, 너무 긴 것이 더 흔한 실수, linear 는 부자연스러움) ② Material Design 3 모션(들어오는 요소 = 감속 곡선 — 제3자 구현 문서로 확인) ③ 2025년 연구(예비교사 238명 — 움직이는 슬라이드가 정지 슬라이드보다 지식 습득을 높이지 못함, 어렵게 느낄 때는 강사의 신호가 도움) · Mayer & Anderson(1991) 시간 근접.\n" + SRCNOTE)

@D.add
def length(n, N):
    p = "ln"; els = D.chrome(n, N, "길이 ① — 같은 효과, 다른 초") + [D.H1(p, "같은 ‘떠오르기’도 초에 따라 전혀 다르게 읽힙니다")]
    cols = [(0.15, "0.15초", "뚝 — 놓친다", "움직였는지도 모른다.<br>작은 꼬리표에나 맞는 길이.", MUT),
            (0.7, "0.7초", "알맞다", "눈이 따라가고, 기다리지 않는다.<br>교안의 기본 길이.", ORG),
            (2.6, "2.6초", "기다린다", "강사가 말을 멈추고 화면을<br>기다리게 된다.", MUT)]
    for k, (d, lab, verdict, desc, c) in enumerate(cols):
        x = 110 + k * 580
        els += [S(p, x, 240, 540, 330, PALE, radius=18, anim="fade", dur=0.3),
                D.card(p, x + 60, 300, 420, 210, step=1, anim="rise", dur=d, stroke=c, sw=3),
                T(p, x + 60, 300, 420, 210, "예방 순찰<br>일정", fs=40, color=NAVY, weight=800, align="center", valign="middle", lh=1.3, step=1, anim="rise", dur=d),
                T(p, x, 596, 260, 64, lab, fs=48, color=c if k == 1 else NAVY, weight=900, font="mono", lh=1.1, anim="fade", delay=0.2),
                T(p, x + 250, 606, 290, 50, verdict, fs=30, color=c if k == 1 else INK, weight=800, align="right", anim="fade", delay=0.25),
                T(p, x, 680, 540, 110, desc, fs=26, color=INK, weight=500, lh=1.5, step=2, anim="fade", delay=k * 0.1)]
    els.append(T(p, 110, 810, 1700, 70, "화면 UI(손안의 화면)는 대부분 100~500ms 를 권한다. 강의장 큰 화면은 멀리서 보므로 0.5~0.8초를 쓴다 — 이 부분은 우리 기준.", fs=24, color=MUT, weight=600, lh=1.45, step=2, anim="fade", delay=0.3))
    els += D.band(p, "교안 기본 0.6~0.8초 · 1초를 넘기면 이유가 있어야 합니다", 3)
    return D.slide("length", els, D.light_bg(n),
        "[말할 내용] 클릭 1에 세 카드가 같은 효과(rise)로 동시에 출발한다. 길이만 0.15 · 0.7 · 2.6초로 다르다. 오른쪽 카드가 다 올라올 때까지 기다리게 하는 것이 요점.\n[클릭] 1 세 카드 출발, 2 풀이, 3 결론 띠.\n"
        "[출처] NN/g 「Animation Duration」 — 대부분의 애니메이션은 복잡함 · 이동 거리에 따라 100~500ms. [판단] 강의장 화면용 0.5~0.8초는 TAESTEP 기본값(요소 0.8초 · 지시 없을 때 0.7초)과 지금까지의 교안 경험에 따른 우리 기준이며 연구 수치가 아님." + REPLAY)

@D.add
def size(n, N):
    p = "sz"; els = D.chrome(n, N, "길이 ② — 크기 · 거리") + [D.H1(p, "작은 것은 짧게, 크게 움직이는 것은 조금 길게")]
    els += [S(p, 110, 240, 800, 600, PALE, radius=18, anim="fade", dur=0.3),
            D.tag(p, 170, 300, 200, "새 기능", fill=ORG, step=1, anim="pop", dur=0.3),
            T(p, 390, 300, 480, 40, "꼬리표 · 0.3초", fs=26, color=INK, weight=700, font="mono", step=1, anim="fade", dur=0.3),
            D.card(p, 170, 380, 680, 130, step=2, anim="rise", dur=0.6),
            T(p, 200, 380, 620, 130, "본문 카드 · 0.6초", fs=30, color=NAVY, weight=800, valign="middle", step=2, anim="rise", dur=0.6),
            I(p, 170, 540, 680, 270, "media/drone-command-1.jpg", step=3, anim="zoom", dur=0.9, py=45),
            T(p, 190, 752, 400, 44, "큰 사진 · 0.9초", fs=26, color=WHITE, weight=800, fill="#0B1B33", radius=8, pad=8, lh=1.0, step=3, anim="fade", delay=0.5)]
    rows = [["무엇", "길이", "효과"], ["꼬리표 · 배지 · 도장", "0.3초", "A7 pop"], ["본문 · 카드", "0.6~0.7초", "A1 rise"], ["큰 사진 · 지도", "0.8~0.9초", "A6 zoom"], ["선 · 막대 · 결론 띠", "0.7~1.3초", "A8 wipe"], ["장 넘김", "0.7~0.9초", "T1~T8"]]
    els.append(dict(id=D.nid(p), type="table", x=960, y=240, w=850, h=420, rows=rows, head=True, stripe=True, fs=27, step=0, anim="fade", dur=0.5))
    els.append(T(p, 960, 690, 850, 150, "근거: 길이는 <b>복잡함과 이동 거리</b>에 맞춘다. 화면 UI 에서 스위치 같은 작은 반응은 약 100ms, 창이 뜨는 큰 변화는 200~300ms.<br>표의 초는 그 비율을 강의 화면에 옮긴 우리 기준.", fs=24, color=MUT, weight=600, lh=1.5, step=3, anim="fade", delay=0.3))
    els += D.band(p, "한 장 안에서도 길이는 한 가지가 아닙니다 — 크기를 따라갑니다", 4)
    return D.slide("size", els, D.light_bg(n),
        "[말할 내용] 클릭마다 작은 것 → 중간 → 큰 것. 같은 장에서 길이가 달라도 어색하지 않고 오히려 자연스럽다.\n[클릭] 1 꼬리표, 2 카드, 3 사진, 4 결론 띠.\n"
        "[출처] NN/g 「Animation Duration」 — 체크박스 · 토글 같은 단순 반응 약 100ms, 모달 같은 큰 화면 변화 200~300ms, 길이는 복잡함과 이동 거리에 따름(검색 요약). 장 넘김 0.7~0.9초는 TAESTEP 엔진 값(engine.css). [판단] 표의 나머지 초는 우리 기준.")

@D.add
def easing(n, N):
    p = "es"; els = D.chrome(n, N, "가속 — 어떻게 출발하고 멈추나") + [D.H1(p, "같은 빠르기로 가면 기계 같고, 천천히 멈추면 자연스럽습니다")]
    for k, (name, ko, f, desc) in enumerate([("linear", "같은 빠르기", lambda t: t, "출발부터 끝까지 한 빠르기. 뚝 멈춘다 → 기계처럼 보인다."),
                                             ("ease-out", "천천히 멈추기", lambda t: 1 - (1 - t) ** 3, "빠르게 출발해 끝에서 느려진다 → <b>들어오는 요소</b>에 쓴다.")]):
        y = 250 + k * 290
        hot = k == 1
        els += [D.card(p, 110, y, 1700, 250, stroke=NAVY if hot else LINE, sw=3 if hot else 2, anim="fade", dur=0.3),
                T(p, 150, y + 24, 420, 60, name, fs=44, color=ORG if hot else NAVY, weight=900, font="mono", lh=1.1, anim="fade", delay=0.1),
                T(p, 150, y + 92, 420, 44, ko, fs=30, color=INK, weight=800, anim="fade", delay=0.1),
                T(p, 150, y + 150, 1620, 80, desc, fs=26, color=INK, weight=500, lh=1.4, step=k + 1, anim="fade", delay=1.0),
                S(p, 620, y + 82, 1130, 3, LINE, shape="rect", radius=0, anim="fade", delay=0.2)]
        for i in range(9):
            t = i / 8.0
            els.append(S(p, 620 + round(1100 * f(t)), y + 66, 34, 34, ORG if hot else NAVY, shape="ellipse", step=k + 1, anim="pop", dur=0.25, delay=i * 0.1))
        els.append(T(p, 620, y + 108, 1130, 40, "같은 시간 간격으로 찍은 자리 — 점 사이가 곧 빠르기", fs=24, color=MUT, weight=600, anim="fade", delay=0.3))
        els.append(S(p, 1720 - 27, y + 83 - 27, 54, 54, "none", shape="ellipse", stroke=ORG if hot else NAVY, sw=5, step=k + 1, anim="path", path="M 637 %d L 1720 %d" % (y + 83, y + 83), ease="out" if hot else "linear", dur=2.4, delay=0.9))
    els += D.band(p, "기본은 이미 ‘천천히 멈추기’ — 바꾸고 싶을 때만 「빠르기 변화」에서 고릅니다", 3)
    return D.slide("easing", els, D.light_bg(n),
        "[말할 내용] 점은 같은 시간 간격(0.1초)마다 찍은 위치다. 위는 간격이 같고, 아래는 끝으로 갈수록 좁아진다(= 느려진다). 아래 점의 자리는 ease-out 3차 곡선 1−(1−t)³ 으로 계산한 것.\n[클릭] 1 linear, 2 ease-out, 3 결론 띠.\n"
        "[출처] NN/g — linear 움직임은 가속이 있는 움직임보다 부자연스럽게 보인다(검색 요약). Material Design 3 — 화면에 들어오는 요소에는 감속(emphasized decelerate) 곡선(제3자 구현 문서 요약, [확인 필요] m3.material.io 원문). TAESTEP 등장 효과의 곡선은 engine.css 의 cubic-bezier(.2, .7, .2, 1)(빠른 출발 · 느린 멈춤).\n[고리] 점이 다 찍힌 뒤 고리가 같은 길을 2.4초 동안 실제로 지나간다 — 위는 ease: linear, 아래는 ease: out.\n[가속 고르기] 2026-12-24 사용자 요청으로 엔진에 넣음: 요소의 ease(linear · in · out · inout · back), 편집 화면 [모션] 탭 「빠르기 변화」. 코드 A18." + REPLAY)

@D.add
def stagger(n, N):
    p = "st"; els = D.chrome(n, N, "차례 — 몇 초씩 늦출까") + [D.H1(p, "한꺼번에는 덩어리, 0.1초씩은 흐름, 0.5초씩은 기다림")]
    rows = [(0.0, "0초", "한꺼번에", "한 덩어리로 보인다 — 표 · 정답 공개"), (0.1, "0.1초씩", "흐름", "순서가 읽히고 금방 끝난다 — 기본"), (0.5, "0.5초씩", "기다림", "다섯 개에 2초 넘게 걸린다 — 피한다")]
    names = ["접수", "출동", "도착", "진압", "복귀"]
    for r, (dl, lab, ko, desc) in enumerate(rows):
        y = 250 + r * 205
        hot = r == 1
        els += [T(p, 110, y + 10, 230, 60, lab, fs=40, color=ORG if hot else NAVY, weight=900, font="mono", lh=1.1, anim="fade"),
                T(p, 110, y + 76, 230, 44, ko, fs=28, color=INK, weight=800, anim="fade"),
                T(p, 360, y + 128, 1450, 44, desc, fs=26, color=MUT, weight=600, step=r + 1, anim="fade", delay=0.2)]
        for i, nm in enumerate(names):
            els.append(S(p, 360 + i * 290, y, 270, 110, NAVY if not hot else ORG, html=nm, fs=32, radius=14, step=r + 1, anim="rise", dur=0.6, delay=i * dl))
    els += D.band(p, "차례는 0.06~0.1초씩 · 마지막 요소까지 1.5초 안에", 4)
    return D.slide("stagger", els, D.light_bg(n),
        "[말할 내용] 같은 다섯 칸을 늦춤만 바꿔 세 번. 0.5초씩이면 마지막 칸이 2초 뒤에 출발한다.\n[클릭] 1 한꺼번에, 2 0.1초씩, 3 0.5초씩, 4 결론 띠.\n"
        "[출처] 0.06~0.1초 · 끝 요소 1.5초 안팎은 저장소 기준(docs/TAESTEP-모션-레퍼런스.md 기본값 · taestep 스킬의 stagger 설명). ‘너무 긴 애니메이션이 더 흔한 실수’는 NN/g. [판단] 세 가지 이름(덩어리 · 흐름 · 기다림)은 설명용으로 붙인 것." + REPLAY)

@D.add
def research(n, N):
    p = "rs"; els = D.chrome(n, N, "연구가 말하는 것", dark=True) + [D.H1(p, "움직인다고 더 배우지는 않습니다", color=WHITE)]
    rows = [("움직이는 슬라이드 ≠ 더 나은 학습", "예비교사 238명 연구(2025) — 움직이는 슬라이드가 정지 슬라이드보다 지식 습득을 높이지 못했다"),
            ("어려울 때는 ‘신호’가 돕는다", "같은 연구 — 내용을 어렵게 느낄 때는 강사가 짚어 주는 신호(가리키기 · 시선)가 도움이 됐다"),
            ("말과 그림은 같은 때에", "Mayer & Anderson(1991) — 설명과 그림을 함께 줄 때 따로 줄 때보다 문제 해결을 잘했다(시간 근접)")]
    for r, (a, b) in enumerate(rows):
        y = 250 + r * 205
        els += [S(p, 110, y, 1700, 180, "#12284A", radius=16, stroke="#2A4168", sw=2, step=r + 1, anim="rise", dur=0.6),
                T(p, 150, y + 22, 80, 130, str(r + 1), fs=80, color="#FF8A4C", weight=900, lh=1.0, valign="middle", step=r + 1, anim="fade", delay=0.15),
                T(p, 250, y + 24, 1520, 56, a, fs=38, color=WHITE, weight=800, step=r + 1, anim="fade", delay=0.15),
                T(p, 250, y + 90, 1520, 76, b, fs=26, color="#C9D3E3", weight=500, lh=1.4, step=r + 1, anim="fade", delay=0.2)]
    els += D.band(p, "모션의 일 = 꾸밈이 아니라 ‘지금 여기를 보세요’라는 신호", 4)
    return D.slide("research", els, D.dark_bg(),
        "[말할 내용] 모션을 줄이자는 근거. 다만 연구 결과는 엇갈린다 — 움직이는 그림이 정지 그림보다 낫다는 메타분석도 있고, 체계적 이점이 없다는 검토(Tversky 등 2002)도 있다. 그래서 ‘넣지 마라’가 아니라 ‘신호로 쓸 때만’이 결론.\n[클릭] 1 · 2 · 3, 4 결론 띠.\n"
        "[출처] ① · ② Educational Technology Research and Development(2025), doi 10.1007/s11423-025-10572-0 — 초록 발췌(검색 요약) ③ Mayer & Anderson(1991) 시간 근접 효과 — 다른 논문의 인용 발췌로 확인. [확인 필요] 세 연구 모두 원문 전체를 읽지 못함. 표현(‘높이지 못했다’ 등)은 초록 발췌를 옮긴 것이며 효과 크기 · 조건은 원문 확인 필요.", tr="fade")

@D.add
def where(n, N):
    p = "wh"; els = D.chrome(n, N, "그래서 — 넣을 곳 · 뺄 곳") + [D.H1(p, "설명과 함께 나타나는 것만 움직입니다")]
    cols = [("넣는다", ["클릭마다 하나씩 — 말하는 그 항목", "한 곳 짚기 — 스포트라이트 · 형광펜", "변화 보이기 — 전 → 후 · 숫자가 오르는 장면", "결론 띠 — 그 장의 마지막 클릭"], NAVY, WHITE, "#DCE4F0", "#FFB27A"),
            ("뺀다", ["장이 열릴 때 모든 요소가 따로따로 날아오기", "계속 깜빡이거나 도는 장식", "내용과 상관없는 방향 · 회전 · 튀기", "1초 넘게 기다려야 읽을 수 있는 글"], WHITE, NAVY, INK, MUT)]
    for k, (h, rows, fill, c1, c2, c3) in enumerate(cols):
        x = 110 + k * 870
        els += [S(p, x, 240, 830, 600, fill, radius=18, stroke=NAVY if k == 0 else LINE, sw=2, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 44, 268, 740, 70, h, fs=50, color=c3 if k == 0 else NAVY, weight=900, step=k + 1, anim="fade", delay=0.1)]
        for r, t in enumerate(rows):
            els.append(T(p, x + 44, 370 + r * 108, 740, 90, ("○ " if k == 0 else "✕ ") + t, fs=30, color=c2, weight=600, lh=1.4, step=k + 1, anim="fade", delay=0.2 + r * 0.1))
    els += D.band(p, "한 장에서 움직이는 것은 ‘지금 말하는 것’ 하나", 3)
    return D.slide("where", els, D.light_bg(n),
        "[말할 내용] 앞 장의 연구를 교안 규칙으로 옮긴 것.\n[클릭] 1 넣는다, 2 뺀다, 3 결론 띠.\n"
        "[판단] 이 장의 목록은 연구(신호 · 시간 근접)와 NN/g 의 길이 원칙을 바탕으로 직접 정리한 우리 기준이다. 저장소의 기존 기준과도 같다 — ‘한 클릭 = 한 메시지’, ‘결론 띠는 마지막 클릭’, ‘모션은 차분하게’(CLAUDE.md 슬라이드 품질 기준).")

@D.add
def safety(n, N):
    p = "sf"; els = D.chrome(n, N, "안전 · 배려") + [D.H1(p, "깜빡임은 짧게, 움직임을 끌 수 있게")]
    rows = [("깜빡임", "빠르게 번쩍이는 화면은 발작 위험이 있다. 경보 깜빡임(E4)은 세 번 · 짧게만, 화면 전체를 번쩍이지 않는다."),
            ("동작 줄이기", "기기에서 ‘동작 줄이기’를 켠 사람이 있다. TAESTEP 발표 화면은 그 설정을 따르고, 주소 끝에 motion=0 을 붙여도 꺼진다."),
            ("끊기는 기기", "오래된 노트북 · 빔 연결에서는 모션이 끊긴다. 발표 전에 그 기기로 한 번 넘겨 보고, 끊기면 motion=0 으로.")]
    for r, (a, b) in enumerate(rows):
        y = 250 + r * 205
        els += [D.card(p, 110, y, 1700, 180, step=r + 1, anim="rise", dur=0.6),
                T(p, 150, y, 360, 180, a, fs=40, color=NAVY if r else ORG, weight=800, valign="middle", step=r + 1, anim="fade", delay=0.15),
                T(p, 520, y, 1250, 180, b, fs=28, color=INK, weight=500, valign="middle", lh=1.5, step=r + 1, anim="fade", delay=0.2)]
    els += D.band(p, "모션이 꺼져도 내용이 다 보이는 장이 좋은 장입니다", 4)
    return D.slide("safety", els, D.light_bg(n),
        "[말할 내용] 모션을 끈 상태로도 읽히는지 한 번 본다.\n[클릭] 1 · 2 · 3, 4 결론 띠.\n"
        "[출처] NN/g 「Animation Duration」 — 번쩍임의 발작 위험, ‘reduce motion’ 설정 존중(검색 요약). TAESTEP: play.js 가 주소의 motion=0 과 기기의 prefers-reduced-motion 을 따른다(코드 확인). E4 blink 는 0.5초 × 3번(engine.css). [확인 필요] 깜빡임의 구체 기준(초당 횟수 등)은 이 장에 넣지 않음 — 웹 접근성 지침(WCAG) 원문 확인 뒤 다룰 것.")

@D.add
def recipes(n, N):
    p = "rc"; els = D.chrome(n, N, "바로 쓰는 지시어") + [D.H1(p, "이렇게 말하면 이 값으로 들어갑니다")]
    rows = [("카드 여러 개", "「3장 카드 A1, 0.6초, 0.1초씩 차례로」"),
            ("꼬리표 · 도장", "「5장 꼬리표 A7, 0.3초」"),
            ("큰 사진", "「7장 사진 A6, 0.9초」"),
            ("결론 띠", "「이 장 마지막 클릭에 결론 띠 C11」"),
            ("너무 느릴 때", "「이 장 모션 전부 0.6초로 줄여 줘」"),
            ("모션 없이 발표", "발표 주소 끝에 &motion=0")]
    for r, (a, b) in enumerate(rows):
        y = 236 + r * 108
        st = 1 + r // 3
        els += [T(p, 110, y, 400, 94, a, fs=28, color=NAVY, weight=800, valign="middle", step=st, anim="fade", delay=(r % 3) * 0.1),
                D.code(p, 520, y, 1290, 94, b, fs=28, valign="middle", step=st, anim="left", dur=0.6, delay=(r % 3) * 0.1)]
    els += D.band(p, "말하지 않으면 기본값: 0.7초 · 장이 열릴 때 · 0.06~0.1초씩", 3)
    return D.slide("recipes", els, D.light_bg(n),
        "[말할 내용] Claude 에게 교안 수정을 시킬 때 그대로 쓰는 말. 코드(A1 · A6 · A7 · C11)는 「슬라이드 모션 · 효과 레퍼런스」와 같다.\n[클릭] 1 위 세 줄, 2 아래 세 줄, 3 결론 띠.\n"
        "[출처] docs/TAESTEP-모션-레퍼런스.md(코드 · 기본값: dur 0.7초, step 0, 같은 줄 요소 delay 0.06~0.1초씩).")

@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "오늘 본 자료와, 확인하지 못한 것")]
    rows = [["자료", "쓴 곳", "확인"],
            ["Nielsen Norman Group · Animation Duration", "길이 · 가속 · 깜빡임 · 동작 줄이기", "검색 요약"],
            ["Material Design 3 · Motion", "들어오는 요소 = 감속", "제3자 문서 요약"],
            ["ETR&D 2025 · 움직이는 슬라이드 연구", "움직임 ≠ 더 나은 학습 · 신호", "초록 발췌"],
            ["Mayer & Anderson 1991", "말과 그림은 같은 때에", "인용 발췌"],
            ["TAESTEP 엔진 · 모션 레퍼런스 문서", "기본값 · 장 넘김 · motion=0", "코드 확인"]]
    els.append(dict(id=D.nid(p), type="table", x=110, y=236, w=1700, h=430, rows=rows, head=True, stripe=True, fs=26, step=0, anim="fade", dur=0.5))
    els += [S(p, 110, 690, 1700, 190, "#FFF4EC", radius=16, stroke="#F3C7A6", sw=2, step=1, anim="rise", dur=0.6),
            T(p, 146, 706, 1630, 40, "확인하지 못한 것 · 우리 기준인 것", fs=26, color=ORG, weight=800, step=1, anim="fade", delay=0.1),
            T(p, 146, 750, 1630, 120, "· 안내서 · 논문의 <b>원문 전체</b>는 읽지 못했습니다(검색 요약 · 초록 발췌).<br>· 강의 화면용 초(0.3 / 0.6 / 0.9초 등)는 연구 수치가 아니라 화면 UI 권고를 옮긴 <b>우리 기준</b>입니다.", fs=26, color=INK, weight=500, lh=1.5, step=1, anim="fade", delay=0.15)]
    els += D.band(p, "기준일 2026. 12. 24. — 다음 회차 갈래: C 화면 디자인", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n· NN/g Animation Duration — https://www.nngroup.com/articles/animation-duration/\n· Material Design 3 Motion — https://m3.material.io/styles/motion/easing-and-duration (원문 미열람, 제3자: https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)\n· ETR&D 2025 — https://link.springer.com/10.1007/s11423-025-10572-0\n· 정지 그림과 애니메이션 · 속도 조절(2020) — https://link.springer.com/10.1007/s11423-020-09822-0\n· Mayer 멀티미디어 원칙 요약 — https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf\n"
        "[확인 범위] 2026-12-24 웹 검색 결과 요약 · 초록 발췌로 확인. 원문 페이지는 이 작업 환경에서 열어 보지 못했다. m3.material.io 주소는 [확인 필요].\n[클릭] 1 확인하지 못한 것, 2 결론 띠.")

if __name__ == "__main__":
    D.save()
