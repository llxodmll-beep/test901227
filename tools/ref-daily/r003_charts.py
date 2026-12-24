#!/usr/bin/env python3
# 레퍼런스 003 · 그래프와 도표 — 2026-12-25 (사용자 요청: 도표 · 그래프 레퍼런스)
# 갈래 D(숫자 · 그래프 · 도식). 그래프 속 숫자는 모두 시연용 가상 숫자다(화면에 「예시(가상)」 표시).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("003", "레퍼런스 003 · 그래프와 도표 — 고르고, 덜어내고, 차례로 보여 주기",
         "하고 싶은 말에서 그래프를 고르고 · 지울 것을 지우고 · 클릭마다 하나씩", "레퍼런스 003 · 그래프와 도표")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"
FAKE = "예시(가상) 숫자"
SRCNOTE = "[확인 범위] GitHub 저장소 원문(README · 소스)은 직접 읽음. 논문 · 웹 글은 검색 요약(원문 전체 미열람). 그래프 속 숫자는 모두 시연용 가상 숫자."
DATA = [("1기", 18), ("2기", 24), ("3기", 31), ("4기", 22), ("5기", 27)]


def vbars(p, x0, y0, w, h, data, hi=None, step=0, base_delay=0.0, color=GRY, hic=ORG, labels=True, values=True, fs=26, ids=None):
    """손으로 그린 세로 막대 — 막대마다 색을 따로 줄 수 있다. (x0, y0) = 그림 왼쪽 위, h = 막대 영역 높이"""
    els = []; n = len(data); sw = w / n; bw = min(sw * 0.56, 120); mx = max(v for _, v in data)
    for i, (lab, v) in enumerate(data):
        bh = round(h * v / mx); x = round(x0 + sw * i + (sw - bw) / 2); y = y0 + h - bh
        c = hic if hi == i else (color if isinstance(color, str) else color[i])
        kw = dict(step=step) if step else {}
        els.append(S(p, x, y, round(bw), bh, c, shape="rect", radius=6, anim="rise", dur=0.6, delay=base_delay + i * 0.08, **kw))
        if values: els.append(T(p, x - 30, y - 44, round(bw) + 60, 40, str(v), fs=fs, color=NAVY if hi in (None, i) else MUT, weight=800, align="center", lh=1.2, anim="fade", delay=base_delay + 0.3 + i * 0.08, **kw))
        if labels: els.append(T(p, x - 30, y0 + h + 12, round(bw) + 60, 40, lab, fs=24, color=MUT, weight=600, align="center", lh=1.2, anim="fade", delay=base_delay, **kw))
    return els


@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 003 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "그래프는 그리는 것이 아니라<br>고르고 덜어내는 것입니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1500, 100, "하고 싶은 말에서 그래프를 고르고 · 지울 것을 지우고<br>클릭마다 하나씩 보여 주기", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    rows = [("1기", 18), ("2기", 24), ("3기", 31), ("4기", 22), ("5기", 27)]
    for k, (lab, v) in enumerate(rows):
        y = 650 + k * 54; w = round(1300 * v / 31)
        els += [T(p, 110, y - 8, 110, 44, lab, fs=26, color="#C9D3E3", weight=700, anim="fade", delay=0.8),
                S(p, 230, y, w, 28, ORG if k == 2 else "#5E7399", shape="rect", radius=6, anim="wipe", dur=0.7, delay=1.0 + k * 0.1),
                T(p, 230 + w + 16, y - 8, 120, 44, str(v), fs=26, color=WHITE if k == 2 else "#8FA0BC", weight=800, anim="fade", delay=1.5 + k * 0.1)]
    els.append(T(p, 110, 960, 1400, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고 · 그래프 숫자는 " + FAKE, fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9))
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 회색 막대 다섯 줄 가운데 한 줄만 주황 — 이 교안의 결론(한 곳만 강조)을 표지가 먼저 보여 준다.\n[이 교안] 갈래 D(숫자 · 그래프 · 도식). 사용자 요청(2026-12-25): 도표 · 그래프 레퍼런스.\n" + SRCNOTE, tr="fade")


@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "오늘 찾은 것 · 한 장 요약") + [D.H1(p, "말부터 정하고, 지우고, 하나씩 보여 줍니다")]
    items = [("1", "말부터 정한다", "그래프 종류는 자료가 아니라<br><b>하고 싶은 말</b>이 정한다.<br>‘누가 가장 많나’면 정렬한 막대,<br>‘어떻게 변했나’면 꺾은선."),
             ("2", "지울 것을 지운다", "눈금선 · 범례 · 테두리 · 여러 색을<br>지우고, 값은 막대 옆에 직접 적는다.<br>색은 회색 바탕에 <b>한 곳만</b>."),
             ("3", "하나씩 보여 준다", "축 → 전체 → 강조 → 까닭.<br>한 번에 다 띄우면 청중은<br>강사 말보다 <b>먼저 읽고</b> 있다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 460, 60, t, fs=40, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=30, color=INK, weight=500, lh=1.55, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "그래프 한 장 = 문장 하나. 제목에 그 문장을 적습니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[출처] ① Financial Times 「Visual Vocabulary」(GitHub Financial-Times/chart-doctor — README 원문 확인: 자료에서 가장 중요한 관계가 무엇인지 먼저 정하고 그 갈래의 그래프에서 고른다) ② 발표용 그래프 정리 글들(검색 요약: 그래프 하나에 메시지 하나, 범례 대신 직접 적기, 눈금선 줄이기, 회색 바탕 + 강조색 하나, 제목에 결론) ③ 차례로 보여 주기는 우리 기준 + 002 회차(신호 원리).\n" + SRCNOTE)


@D.add
def vocab(n, N):
    p = "vc"; els = D.chrome(n, N, "고르기 ① — 하고 싶은 말이 그래프를 정한다") + [D.H1(p, "‘무엇을 말할까’ 아홉 갈래에서 그래프가 정해집니다")]
    cats = [("차이", "Deviation", "기준에서 얼마나 벗어났나", "양쪽으로 뻗는 막대"),
            ("관계", "Correlation", "둘이 함께 움직이나", "점 그래프(산점도)"),
            ("순위", "Ranking", "누가 앞이고 누가 뒤인가", "큰 순서로 세운 막대"),
            ("분포", "Distribution", "어디에 몰려 있나", "히스토그램 · 상자 그림"),
            ("시간 변화", "Change over time", "어떻게 변해 왔나", "꺾은선 · 세로 막대"),
            ("크기", "Magnitude", "얼마나 큰가 · 몇 배인가", "막대 · 나란한 막대"),
            ("전체 중 몫", "Part-to-whole", "무엇으로 이루어졌나", "누적 막대 · 원형 · 트리맵"),
            ("위치", "Spatial", "어디에서 일어났나", "지도(색 · 점 크기)"),
            ("흐름", "Flow", "어디서 어디로 갔나", "생키 · 흐름 지도")]
    for k, (ko, en, q, ch) in enumerate(cats):
        r, c = divmod(k, 3); x = 110 + c * 580; y = 240 + r * 212
        hot = k in (2, 4, 5)
        els += [D.card(p, x, y, 540, 192, step=r + 1, anim="rise", dur=0.55, delay=c * 0.1, stroke=ORG if hot else LINE, sw=3 if hot else 2),
                T(p, x + 28, y + 20, 260, 50, ko, fs=36, color=ORG if hot else NAVY, weight=800, lh=1.2, step=r + 1, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 250, y + 28, 262, 40, en, fs=24, color=MUT, weight=600, align="right", font="mono", lh=1.2, step=r + 1, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 28, y + 82, 490, 44, q, fs=28, color=INK, weight=600, lh=1.3, step=r + 1, anim="fade", delay=0.2 + c * 0.1),
                T(p, x + 28, y + 130, 490, 44, "→ " + ch, fs=26, color=MUT, weight=600, lh=1.3, step=r + 1, anim="fade", delay=0.25 + c * 0.1)]
    els += D.band(p, "교육 · 보고 자료의 대부분은 순위 · 시간 변화 · 크기 — 막대와 꺾은선이면 됩니다", 4, y=892)
    return D.slide("vocab", els, D.light_bg(n),
        "[말할 내용] 자료를 받으면 그래프 종류부터 고르지 말고, 이 자료로 하고 싶은 말이 아홉 갈래 가운데 어느 것인지 먼저 정한다.\n[클릭] 1 · 2 · 3 줄, 4 결론 띠. 주황 테두리 = 우리가 자주 쓰는 세 갈래(이 부분은 우리 판단).\n"
        "[출처] Financial Times 「Visual Vocabulary」 — GitHub Financial-Times/chart-doctor 의 visual-vocabulary/README.md 원문 확인(2026-12-25). 갈래 9개(Deviation · Correlation · Ranking · Distribution · Change over Time · Part-to-whole · Magnitude · Spatial · Flow)와 갈래별 그래프 이름은 원문 그대로, 우리말 이름과 한 줄 질문은 옮긴 것. 원문은 Jon Schwabish · Severino Ribecca 의 Graphic Continuum 에서 착안했다고 밝힘.\n"
        "[주의] 관계(산점도)를 보여 주면 청중은 원인 · 결과로 읽기 쉽다 — 원문의 경고.\n" + SRCNOTE)


@D.add
def percept(n, N):
    p = "pc"; els = D.chrome(n, N, "고르기 ② — 눈이 정확히 읽는 것") + [D.H1(p, "비슷한 값은 원형에서 안 보이고, 막대에서 보입니다")]
    data = [["가 센터", 23], ["나 센터", 21], ["다 센터", 20], ["라 센터", 19], ["마 센터", 17]]
    els += [D.card(p, 110, 240, 820, 480, anim="fade", dur=0.4),
            T(p, 140, 256, 500, 44, "원형 — 각도 · 넓이로 읽는다", fs=28, color=NAVY, weight=800, anim="fade", delay=0.1),
            dict(id="pc-pie", type="chart", x=160, y=320, w=720, h=370, kind="pie", data=data, fs=28, color=NAVY, values=False, step=1, anim="fade"),
            D.card(p, 990, 240, 820, 480, anim="fade", dur=0.4, stroke=NAVY, sw=3),
            T(p, 1020, 256, 600, 44, "막대 — 위치 · 길이로 읽는다", fs=28, color=ORG, weight=800, anim="fade", delay=0.1)]
    for i, (lab, v) in enumerate(data):
        y = 330 + i * 74; w = round(520 * v / 23)
        els += [T(p, 1020, y, 150, 50, lab, fs=26, color=INK, weight=600, valign="middle", lh=1.2, step=2, anim="fade", delay=i * 0.06),
                S(p, 1180, y + 6, w, 38, ORG if i == 0 else GRY, shape="rect", radius=6, step=2, anim="wipe", dur=0.6, delay=i * 0.08),
                T(p, 1180 + w + 14, y, 90, 50, str(v), fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, step=2, anim="fade", delay=0.3 + i * 0.08)]
    els.append(T(p, 110, 734, 1700, 40, "같은 숫자(" + FAKE + ") — 왼쪽에서 2 · 3 · 4번째 조각의 순서를 바로 말할 수 있습니까?", fs=26, color=MUT, weight=600, step=2, anim="fade", delay=0.5))
    order = ["위치", "길이", "각도 · 기울기", "넓이"]
    els.append(T(p, 110, 800, 300, 50, "정확히 읽는 순서", fs=26, color=NAVY, weight=800, valign="middle", step=3, anim="fade"))
    for k, o in enumerate(order):
        x = 420 + k * 350
        els.append(T(p, x, 796, 290, 58, o, fs=28, color=WHITE if k < 2 else INK, weight=800, align="center", valign="middle", fill=NAVY if k < 2 else GRY2, radius=29, pad=0, lh=1.0, step=3, anim="rise", dur=0.5, delay=k * 0.12))
        if k < 3: els.append(T(p, x + 290, 796, 60, 58, "›", fs=40, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=3, anim="fade", delay=0.1 + k * 0.12))
    els += D.band(p, "값을 견줄 때는 막대. 원형은 ‘절반’ · ‘4분의 1’처럼 몫이 뚜렷할 때만", 4)
    return D.slide("percept", els, D.light_bg(n),
        "[말할 내용] 같은 다섯 숫자다. 원형에서는 21 · 20 · 19 의 차이가 안 보이고, 정렬한 막대에서는 한눈에 보인다.\n[클릭] 1 원형, 2 막대, 3 읽는 순서, 4 결론 띠.\n"
        "[출처] Cleveland & McGill(1984) 「Graphical Perception」(JASA) — 같은 축 위의 위치 판단이 가장 정확하고, 길이, 각도 · 기울기, 넓이 순서로 떨어진다(검색 요약 · 원문 미열람). 2010년 Heer & Bostock 의 온라인 재현 실험에서도 순서가 같았다고 함(검색 요약). 색은 1984년 실험에 없었고 뒤의 연구에서 맨 아래로 놓인다.\n"
        "[우리 판단] ‘원형은 몫이 뚜렷할 때만’은 위 순서에서 끌어낸 우리 기준.\n" + SRCNOTE)


@D.add
def declutter(n, N):
    p = "dc"; els = D.chrome(n, N, "덜어내기 — 같은 숫자, 다른 그래프") + [D.H1(p, "지울 수 있는 것을 다 지우면 메시지만 남습니다")]
    # 왼쪽: 지우기 전
    els += [D.card(p, 110, 240, 820, 600, anim="fade", dur=0.4),
            T(p, 140, 258, 400, 40, "지우기 전", fs=26, color=MUT, weight=800, anim="fade"),
            T(p, 140, 302, 700, 46, "기수별 수료 인원 현황", fs=32, color=INK, weight=700, anim="fade", delay=0.1),
            S(p, 190, 380, 560, 340, "none", shape="rect", radius=0, stroke="#5A6578", sw=3, anim="fade", delay=0.15)]
    for g in range(1, 6):
        els.append(S(p, 190, 380 + g * 57, 560, 2, "#8892A4", shape="rect", radius=0, anim="fade", delay=0.15))
    rain = ["#3D7BD9", "#E0562E", "#3AA76D", "#B25BD0", "#E0A82E"]
    els += vbars(p, 200, 400, 540, 320, DATA, color=rain, values=False, base_delay=0.2)
    els.append(S(p, 770, 420, 140, 250, WHITE, shape="rect", radius=0, stroke="#5A6578", sw=2, anim="fade", delay=0.2))
    for i, (lab, _) in enumerate(DATA):
        els += [S(p, 784, 440 + i * 44, 24, 24, rain[i], shape="rect", radius=0, anim="fade", delay=0.2),
                T(p, 816, 432 + i * 44, 90, 40, lab, fs=24, color=INK, weight=500, lh=1.3, anim="fade", delay=0.2)]
    marks = [("눈금선", 190, 372), ("테두리", 560, 372), ("범례", 770, 680), ("색 5가지", 330, 500)]
    for k, (m, x, y) in enumerate(marks):
        els.append(D.tag(p, x, y, 150, "× " + m, fill="#C0392B", step=1, anim="pop", dur=0.4, delay=k * 0.15))
    # 오른쪽: 지운 뒤
    els += [D.card(p, 990, 240, 820, 600, step=2, anim="rise", dur=0.6, stroke=NAVY, sw=3),
            T(p, 1020, 258, 400, 40, "지운 뒤", fs=26, color=ORG, weight=800, step=2, anim="fade", delay=0.1),
            T(p, 1020, 302, 760, 46, "3기에 수료 인원이 가장 많았습니다", fs=32, color=NAVY, weight=800, step=2, anim="fade", delay=0.15),
            S(p, 1070, 720, 660, 2, LINE, shape="rect", radius=0, step=2, anim="fade", delay=0.2)]
    els += vbars(p, 1070, 420, 660, 300, DATA, hi=2, step=2, base_delay=0.3)
    els.append(T(p, 110, 850, 1700, 40, "두 그래프의 숫자는 같다(" + FAKE + "). 바뀐 것: 눈금선 · 테두리 · 범례 삭제, 값을 막대 위에, 회색 + 주황 하나, 제목을 결론 문장으로.", fs=24, color=MUT, weight=600, step=2, anim="fade", delay=0.6))
    els += D.band(p, "남길지 망설여지면 지워 봅니다. 뜻이 그대로면 필요 없던 것입니다", 3, y=904)
    return D.slide("declutter", els, D.light_bg(n),
        "[말할 내용] 왼쪽은 표 계산 프로그램이 처음 그려 주는 모습과 비슷하다. 오른쪽은 같은 숫자에서 네 가지를 지우고 한 곳만 칠했다.\n[클릭] 1 지울 것 네 곳 표시, 2 지운 뒤, 3 결론 띠.\n"
        "[출처] 발표용 그래프 정리 글들(검색 요약): 값 꼬리표가 있으면 눈금선은 거의 필요 없다 · 범례 대신 자료 옆에 직접 적는다(색을 구분 못 하는 사람 · 흑백 인쇄에도 읽힌다) · 바탕은 중간 회색, 강조색은 한 곳 · 제목은 결론 · ‘더 지울 것이 없을 때가 완성’. 컨설팅 · 교육 업체 글이 대부분이라 연구 결과가 아니라 실무 관행으로 본다.\n" + SRCNOTE)


@D.add
def titles(n, N):
    p = "tt"; els = D.chrome(n, N, "제목 — 주제가 아니라 결론") + [D.H1(p, "그래프 제목은 ‘무엇에 관한 것’이 아니라 ‘그래서 무엇’입니다")]
    els += [T(p, 110, 240, 780, 50, "주제형 — 청중이 스스로 찾아야 한다", fs=28, color=MUT, weight=800, anim="fade"),
            T(p, 1030, 240, 780, 50, "결론형 — 읽자마자 안다", fs=28, color=ORG, weight=800, anim="fade")]
    rows = [("기수별 수료 인원 현황", "3기에 수료 인원이 가장 많았습니다"),
            ("연도별 출동 건수 추이", "출동은 3년 사이 꾸준히 늘었습니다"),
            ("교육 전 · 후 평가 점수 비교", "교육 뒤 평균 점수가 올랐습니다"),
            ("센터별 장비 보유 현황", "두 센터는 기준 수량에 못 미칩니다")]
    for k, (a, b) in enumerate(rows):
        y = 310 + k * 140
        els += [S(p, 110, y, 780, 116, PALE, radius=14, step=k + 1, anim="fade", dur=0.4),
                T(p, 140, y, 720, 116, a, fs=32, color=MUT, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.05),
                T(p, 900, y, 120, 116, "→", fs=44, color=ORG, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 1030, y, 780, 116, step=k + 1, anim="right", dur=0.6, delay=0.2, stroke=NAVY, sw=3),
                T(p, 1060, y, 720, 116, b, fs=32, color=NAVY, weight=800, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.4)]
    els += D.band(p, "제목만 읽고도 그 장을 넘길 수 있어야 합니다", 5)
    return D.slide("titles", els, D.light_bg(n),
        "[말할 내용] 주제형 제목은 그래프를 읽는 일을 청중에게 넘긴다. 결론형 제목은 강사가 할 말을 먼저 적어 둔 것이다.\n[클릭] 1~4 줄, 5 결론 띠. 오른쪽 문장은 모두 예시 문장이다(실제 자료가 아님).\n"
        "[출처] 발표용 그래프 정리 글들(검색 요약) — 제목은 결론(takeaway)을 적는다, 그래프 하나가 여러 일을 하려 하면 장을 나눈다. TAESTEP 슬라이드 품질 기준(제목은 단정형 한 문장)과 같다.\n" + SRCNOTE)


@D.add
def build(n, N):
    p = "bd"; els = D.chrome(n, N, "차례로 보여 주기 — 클릭마다 하나씩") + [D.H1(p, "축 → 전체 → 강조 → 까닭, 네 번에 나눠 보여 줍니다")]
    x0, y0, w, h = 190, 330, 900, 420
    els += [S(p, x0, y0 + h, w, 3, MUT, shape="rect", radius=0, step=1, anim="wipe", dur=0.6),
            T(p, x0, 262, 600, 44, "기수별 수료 인원(명) · " + FAKE, fs=24, color=MUT, weight=600, step=1, anim="fade")]
    n_ = len(DATA); sw = w / n_; bw = 110; mx = 31
    for i, (lab, v) in enumerate(DATA):
        bh = round(h * v / mx); x = round(x0 + sw * i + (sw - bw) / 2); y = y0 + h - bh
        els += [T(p, x - 30, y0 + h + 14, bw + 60, 40, lab, fs=26, color=MUT, weight=600, align="center", lh=1.2, step=1, anim="fade", delay=0.2 + i * 0.05),
                S(p, x, y, bw, bh, GRY, shape="rect", radius=6, step=2, anim="rise", dur=0.6, delay=i * 0.1),
                T(p, x - 30, y - 46, bw + 60, 40, str(v), fs=28, color=MUT, weight=800, align="center", lh=1.2, step=2, anim="fade", delay=0.3 + i * 0.1)]
        if i == 2:
            els += [S(p, x, y, bw, bh, ORG, shape="rect", radius=6, step=3, anim="fade", dur=0.5),
                    T(p, x - 30, y - 46, bw + 60, 40, str(v), fs=28, color=ORG, weight=900, align="center", lh=1.2, step=3, anim="fade", fill=WHITE, pad=0)]
    els += [L(p, 730, 300, 430, 0, step=4, anim="wipe", dur=0.5, arrow="start", sw=4),
            D.card(p, 1170, 250, 640, 150, step=4, anim="right", dur=0.6, delay=0.2, stroke=ORG, sw=3),
            T(p, 1200, 250, 580, 150, "<b>까닭</b> — 3기부터 야간 과정을<br>함께 열었다 (예시 문장)", fs=28, color=NAVY, weight=600, valign="middle", lh=1.45, step=4, anim="fade", delay=0.4)]
    steps = [("1", "축 · 이름", "무엇을 재는지부터"), ("2", "전체", "회색으로 모두"), ("3", "강조", "한 곳만 색"), ("4", "까닭", "말로 할 것을 한 줄")]
    for k, (no, t, d) in enumerate(steps):
        y = 440 + k * 96
        els += [T(p, 1170, y, 64, 64, no, fs=30, color=WHITE, weight=900, align="center", valign="middle", fill=ORG if k == 2 else NAVY, radius=32, pad=0, lh=1.0, step=k + 1, anim="pop", dur=0.4),
                T(p, 1254, y - 4, 260, 44, t, fs=30, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 1254, y + 36, 540, 40, d, fs=24, color=MUT, weight=600, lh=1.2, step=k + 1, anim="fade", delay=0.15)]
    els += D.band(p, "청중이 강사보다 먼저 읽지 못하게 — 말하는 순서대로 띄웁니다", 5)
    return D.slide("build", els, D.light_bg(n),
        "[말할 내용] 그래프를 한 번에 띄우면 청중은 이미 다 읽고 강사 말을 듣지 않는다. 축을 먼저 설명하고, 전체를 보여 주고, 한 곳을 칠하고, 까닭을 붙인다.\n[클릭] 1 축 · 이름, 2 회색 막대, 3 주황 강조, 4 까닭 상자, 5 결론 띠.\n"
        "[만드는 법] 막대는 도형 요소 다섯 개(회색) + 강조 막대 한 개(같은 자리에 주황, 다음 클릭에 fade). 차트 요소는 막대마다 색을 따로 줄 수 없어서, 한 막대만 강조할 때는 도형으로 그린다.\n"
        "[근거] 002 회차 — 움직임은 설명하는 그 순간에 나타나는 신호일 때 도움이 된다(Mayer 의 신호 · 시간 근접). 네 단계 순서는 우리 기준.\n" + SRCNOTE)


def sort_slide(sid, order, kicker, title, band, notes, hot=False):
    def fn(n, N):
        p = "st"; els = D.chrome(n, N, kicker) + [dict(id="st-h1", type="text", x=110, y=116, w=1700, h=90, html=title, fs=54, color=NAVY, weight=800, lh=1.2)]
        els.append(dict(id="st-card", type="shape", x=110, y=240, w=1700, h=600, shape="round", fill=WHITE, radius=18, stroke=LINE, sw=2, html=""))
        els.append(dict(id="st-cap", type="text", x=150, y=262, w=1200, h=40, html="센터별 훈련 참여 인원(명) · " + FAKE, fs=24, color=MUT, weight=600, lh=1.3))
        src = [("가 센터", 42), ("나 센터", 77), ("다 센터", 35), ("라 센터", 91), ("마 센터", 58), ("바 센터", 64)]
        for rank, i in enumerate(order):
            lab, v = src[i]; y = 326 + rank * 82; w = round(1100 * v / 91)
            top = hot and rank == 0
            els += [dict(id="st-l%d" % i, type="text", x=150, y=y, w=200, h=56, html=lab, fs=28, color=NAVY if top else INK, weight=800 if top else 600, valign="middle", lh=1.2),
                    dict(id="st-b%d" % i, type="shape", x=370, y=y + 6, w=w, h=44, shape="rect", fill=GRY, radius=6, html=""),
                    dict(id="st-v%d" % i, type="text", x=370 + w + 16, y=y, w=120, h=56, html=str(v), fs=30, color=NAVY, weight=800, valign="middle", lh=1.2)]
            if top: els.append(S(p, 370, y + 6, w, 44, ORG, shape="rect", radius=6, anim="fade", dur=0.5, delay=0.9))
        els += D.band(p, band, 1)
        return D.slide(sid, els, D.light_bg(n), notes, trEase="inout")
    return fn

D.add(sort_slide("sort-a", [0, 1, 2, 3, 4, 5], "이어 움직이기 ① — 받은 순서 그대로", "받은 순서 그대로면 누가 가장 많은지 찾아야 합니다",
    "다음 장으로 넘기면 — 같은 막대가 자리를 바꿉니다",
    "[말할 내용] 이름 순서(가 · 나 · 다…)로 놓인 막대다. 가장 많은 곳을 찾으려면 여섯 줄을 다 읽어야 한다. 다음 장으로 넘기면 같은 막대들이 큰 순서로 자리를 바꾼다.\n[클릭] 1 결론 띠 → 다음 장(모핑).\n" + SRCNOTE))
D.add(sort_slide("sort-b", [3, 1, 5, 4, 0, 2], "이어 움직이기 ② — 큰 순서로", "같은 막대가 자리를 바꾸면, 눈이 따라갑니다",
    "새 그래프로 갈아 끼우지 않고 같은 막대를 옮깁니다 — 장 넘김 「모핑」", hot=True,
    notes="[말할 내용] 앞 장의 막대가 사라지고 새 그래프가 뜬 것이 아니라, 같은 막대가 큰 순서로 옮겨 왔다. 청중은 ‘라 센터가 맨 위로 올라갔다’를 눈으로 따라간다.\n[만드는 법] 앞 장을 복제(Ctrl+Shift+D)한 뒤 줄의 자리만 바꾸고, 이 장의 장 넘김을 「모핑」으로. 같은 요소(같은 id)가 이어 움직인다. 이 장은 「장 넘김의 빠르기 변화」 = 천천히 출발 · 멈추기(trEase: inout).\n"
    "[출처] ① Heer & Robertson(2007) 「Animated Transitions in Statistical Data Graphics」 — 통계 그래프 사이의 움직이는 전환이 그래프 읽기를 뚜렷이 돕는다는 실험 2건(초록 · 검색 요약). 여러 단계로 나눈 전환은 참가자가 더 좋아했지만 한 단계 전환보다 뚜렷이 낫다고는 못 했다는 뒤 논문의 정리도 있다 — ‘단계를 나누면 더 잘 읽힌다’고 단정하지 않는다. ② GitHub vizzuhq/vizzu-lib(README 확인: 여러 종류의 그래프를 만들고 그 사이를 이어 움직이게 하는 라이브러리, 움직임 덕에 보는 사람이 따라가기 쉽다고 설명) ③ GitHub bprusinowski/plotteus(README 확인: 같은 대상이 장면 사이에서 이어지는 ‘object constancy’를 내세운 자료 이야기 라이브러리).\n" + SRCNOTE))


@D.add
def table(n, N):
    p = "tb"; els = D.chrome(n, N, "도표(표) — 선을 지우고 한 줄만") + [D.H1(p, "표도 그래프처럼 덜어내고, 볼 곳 한 줄만 칠합니다")]
    head = ["센터", "대상", "참여", "참여율"]
    rows = [("가 센터", "60", "42", "70%"), ("나 센터", "88", "77", "88%"), ("다 센터", "70", "35", "50%"), ("라 센터", "96", "91", "95%")]
    # 왼쪽: 선이 가득한 표
    els += [T(p, 110, 240, 600, 44, "지우기 전 — 칸마다 선, 가운데 맞춤", fs=26, color=MUT, weight=800, anim="fade")]
    cw = [240, 180, 180, 200]; x0 = 110; y0 = 300; rh = 92
    for r, row in enumerate([head] + rows):
        x = x0
        for c, cell in enumerate(row):
            els += [S(p, x, y0 + r * rh, cw[c], rh, "#DDE3EE" if r == 0 else WHITE, shape="rect", radius=0, stroke="#3F4A5E", sw=3, anim="fade", delay=0.1),
                    T(p, x, y0 + r * rh, cw[c], rh, cell, fs=28, color=INK, weight=800 if r == 0 else 500, align="center", valign="middle", lh=1.2, anim="fade", delay=0.15)]
            x += cw[c]
    # 오른쪽: 덜어낸 표
    X = 1010
    els += [T(p, X, 240, 800, 44, "지운 뒤 — 가로선 두 줄, 숫자는 오른쪽 맞춤", fs=26, color=ORG, weight=800, step=1, anim="fade"),
            S(p, X, y0 + rh - 2, 800, 3, NAVY, shape="rect", radius=0, step=1, anim="wipe", dur=0.5),
            S(p, X, y0 + 5 * rh, 800, 2, LINE, shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=0.1),
            S(p, X - 14, y0 + 4 * rh + 8, 828, rh - 16, "#FDEBDD", shape="round", radius=10, step=2, anim="wipe", dur=0.6)]
    col_x = [X + 10, X + 260, X + 440, X + 620]; col_w = [240, 160, 160, 170]
    for r, row in enumerate([head] + rows):
        for c, cell in enumerate(row):
            last = r == 4
            els.append(T(p, col_x[c], y0 + r * rh, col_w[c], rh, cell, fs=28 if r else 26, color=MUT if r == 0 else (NAVY if last else INK), weight=700 if r == 0 else (800 if last else 500),
                         align="left" if c == 0 else "right", valign="middle", lh=1.2, step=1, anim="fade", delay=0.15 + r * 0.06))
    els.append(T(p, 110, 790, 1700, 44, FAKE + " · 표는 ‘정확한 값을 찾아 읽을 때’, 그래프는 ‘모양 · 차이를 볼 때’ 씁니다. 발표 화면의 표는 4~5줄까지.", fs=24, color=MUT, weight=600, step=2, anim="fade", delay=0.3))
    els += D.band(p, "표에서 볼 곳은 한 줄 — 나머지 줄은 견줄 바탕입니다", 3)
    return D.slide("table", els, D.light_bg(n),
        "[말할 내용] 표의 세로선과 칸 선은 대부분 필요 없다. 머리줄 아래 한 줄, 맨 아래 한 줄이면 된다. 숫자는 오른쪽에 맞춰야 자릿수가 눈에 들어온다.\n[클릭] 1 덜어낸 표, 2 볼 줄 강조, 3 결론 띠.\n"
        "[근거] 덜어내기는 앞 장과 같은 원칙(발표용 그래프 정리 글 · 검색 요약). ‘숫자 오른쪽 맞춤’ · ‘4~5줄까지’는 널리 쓰는 편집 관행을 옮긴 우리 기준이며 이번에 출처 원문을 확인하지는 않았다(확인 필요).\n"
        "[TAESTEP] 표 요소(table)로도 만들 수 있다. 이 장은 줄마다 강조를 따로 주려고 글 · 선 요소로 그렸다.\n" + SRCNOTE)


@D.add
def bignum(n, N):
    p = "bn"; els = D.chrome(n, N, "숫자 하나 — 그래프가 필요 없을 때", dark=True) + [D.H1(p, "말할 것이 숫자 하나면, 그래프 대신 숫자를 크게 씁니다", color=WHITE)]
    els += [T(p, 110, 270, 900, 330, '<span data-count="95">95</span><span style="font-size:.4em">%</span>', fs=300, color="#FFB37A", weight=900, lh=1.0, step=1, anim="fade", dur=0.5),
            T(p, 110, 610, 900, 60, "라 센터 훈련 참여율 (" + FAKE + ")", fs=32, color=WHITE, weight=700, step=1, anim="fade", delay=0.2),
            S(p, 110, 700, 800, 22, "#17305A", shape="rect", radius=11, step=2, anim="fade"),
            S(p, 110, 700, 760, 22, ORG, shape="rect", radius=11, step=2, anim="wipe", dur=1.0, ease="out"),
            T(p, 110, 734, 800, 40, "대상 96명 가운데 91명", fs=26, color="#C9D3E3", weight=600, step=2, anim="fade", delay=0.4)]
    tips = [("숫자 하나", "말할 값이 하나뿐일 때. 가장 크게, 단위는 작게."),
            ("옆에 기준 하나", "전체 · 지난해 · 목표 가운데 하나만 붙인다."),
            ("세 개가 넘으면", "그때 그래프로 바꾼다.")]
    for k, (t, d) in enumerate(tips):
        y = 290 + k * 170
        els += [S(p, 1090, y, 720, 146, "#12294C", radius=16, stroke="#2D4672", sw=2, step=3, anim="rise", dur=0.55, delay=k * 0.12),
                T(p, 1120, y + 18, 660, 46, t, fs=30, color="#FFB37A" if k == 0 else WHITE, weight=800, lh=1.2, step=3, anim="fade", delay=0.15 + k * 0.12),
                T(p, 1120, y + 72, 660, 60, d, fs=26, color="#C9D3E3", weight=500, lh=1.35, step=3, anim="fade", delay=0.2 + k * 0.12)]
    els += D.band(p, "숫자가 하나면 숫자, 여럿을 견주면 막대, 흐름이면 꺾은선", 4)
    return D.slide("bignum", els, D.dark_bg(),
        "[말할 내용] 그래프는 여러 값을 견줄 때 쓴다. 말할 값이 하나면 숫자를 크게 쓰는 편이 빠르다.\n[클릭] 1 큰 숫자(0에서 세어 올라감), 2 기준 막대, 3 쓰는 때, 4 결론 띠.\n"
        "[만드는 법] 글 안의 숫자를 data-count 로 감싸면 나타날 때 세어 올라간다(N 코드). 막대는 닦아내기 + 「빠르기 변화」 천천히 멈추기(ease: out).\n[근거] 우리 기준(TAESTEP 슬라이드 품질 기준: 핵심 숫자 34 이상). 95% = 91 ÷ 96 = 94.8 → 반올림.\n" + SRCNOTE)


@D.add
def repos(n, N):
    p = "rp"; els = D.chrome(n, N, "찾아본 저장소 — 배울 점만") + [D.H1(p, "움직이는 그래프를 만드는 공개 저장소 네 곳에서 배운 것")]
    items = [("Financial-Times / chart-doctor", "신문사 그래픽팀의 「그래프 고르기」 포스터", "자료가 아니라 ‘말하려는 관계’에서 고른다", "3장"),
             ("vizzuhq / vizzu-lib", "그래프끼리 이어 변신하는 라이브러리", "막대 → 정렬 → 묶음으로 바뀌어도 같은 조각이 이어진다", "8 · 9장"),
             ("bprusinowski / plotteus", "자료 이야기용 라이브러리", "장면이 바뀌어도 같은 대상은 같은 모습으로(object constancy)", "8 · 9장"),
             ("f5 / unovis", "여러 틀에서 쓰는 그래프 묶음", "그래프 · 지도 · 관계도를 한 가지 모양새로 통일한다", "교안 전체")]
    for k, (name, what, learn, where) in enumerate(items):
        y = 240 + k * 158
        els += [D.card(p, 110, y, 1700, 138, step=k + 1, anim="rise", dur=0.55),
                T(p, 140, y + 16, 640, 46, name, fs=30, color=NAVY, weight=800, font="mono", lh=1.2, step=k + 1, anim="fade", delay=0.1),
                T(p, 140, y + 72, 640, 44, what, fs=26, color=MUT, weight=600, lh=1.3, step=k + 1, anim="fade", delay=0.15),
                T(p, 800, y, 780, 138, learn, fs=28, color=INK, weight=600, valign="middle", lh=1.4, step=k + 1, anim="fade", delay=0.2),
                D.tag(p, 1600, y + 49, 180, where, fill=ORG if k == 0 else NAVY, step=k + 1, anim="pop", dur=0.4, delay=0.3)]
    els += D.band(p, "라이브러리를 가져다 쓰는 것이 아니라, 원리를 지금 엔진으로 옮깁니다", 5, y=886)
    return D.slide("repos", els, D.light_bg(n),
        "[말할 내용] 네 저장소 모두 README 원문을 읽었다(2026-12-25). TAESTEP 에 바깥 라이브러리를 넣지는 않는다 — 원리만 가져온다.\n[클릭] 1~4 저장소, 5 결론 띠. 오른쪽 꼬리표 = 이 교안에서 그 원리를 쓴 장.\n"
        "[별 수 · GitHub 검색 2026-12-25] vizzuhq/vizzu-lib 약 2,057 · f5/unovis 약 2,881 · bprusinowski/plotteus 약 367. chart-doctor 의 별 수는 확인하지 않음.\n"
        "[원문에서] vizzu: ‘여러 종류의 그래프를 만들고 그 사이를 매끄럽게 이어 움직인다 … 움직임 덕분에 보는 사람이 쉽게 따라간다’ · plotteus: ‘first-class object constancy’ · unovis: React · Angular · Svelte · Vue · 순수 JS 용 묶음.\n"
        "[엔진에 넣음 · 2026-12-25] 막대의 길이 · 색이 장 사이에서 이어 변하는 모핑, 차트 요소에서 막대 하나만 색 바꾸기(차트의 「강조할 항목」 — hi · hiColor). [아직 없는 것] 정렬 · 강조를 클릭으로 바꾸는 차트.\n" + SRCNOTE)


@D.add
def howto(n, N):
    p = "ht"; els = D.chrome(n, N, "TAESTEP 에서 — 이렇게 시킵니다") + [D.H1(p, "그래프를 시킬 때 그대로 쓰는 지시어 여섯 개")]
    cmds = ["12장 그래프, 3기 막대만 주황 · 나머지 회색으로",
            "눈금선 · 범례 빼고 값은 막대 위에 직접",
            "제목을 결론 문장으로: ‘3기에 가장 많았습니다’",
            "축 → 회색 막대 → 강조 → 까닭 상자, 클릭 4번으로",
            "다음 장에서 큰 순서로 정렬, 장 넘김은 모핑",
            "숫자 하나만 크게, 0에서 세어 올라가게"]
    for k, c in enumerate(cmds):
        r, col = divmod(k, 2); x = 110 + col * 870; y = 240 + r * 150
        els.append(D.code(p, x, y, 830, 126, "“" + c + "”", fs=27, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=col * 0.12))
    els += [T(p, 110, 706, 1700, 44, "차트 요소(자동으로 그리는 그래프) 다섯 가지", fs=28, color=NAVY, weight=800, step=4, anim="fade")]
    kinds = ["세로 막대 bar", "가로 막대 hbar", "꺾은선 line", "원형 pie", "도넛 donut"]
    for k, t in enumerate(kinds):
        els.append(T(p, 110 + k * 344, 762, 324, 60, t, fs=26, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, step=4, anim="pop", dur=0.4, delay=k * 0.08))
    els.append(T(p, 110, 836, 1700, 40, "차트 요소는 색이 한 가지다. 막대 하나만 강조하려면 도형으로 그린 막대를 쓴다(7 · 8장 방식).", fs=24, color=MUT, weight=600, step=4, anim="fade", delay=0.4))
    els += D.band(p, "종류를 말하지 말고 ‘하고 싶은 말’을 주면 그래프는 제가 고릅니다", 5, y=896)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1~3 지시어(두 개씩), 4 차트 요소 다섯 가지, 5 결론 띠.\n[TAESTEP] 차트 요소: kind(bar · hbar · line · pie · donut), data[[항목, 값]], unit, values, pct, fs, color — 값은 12개까지. 편집 화면 [차트] 단추로도 넣는다.\n"
        "[글자 크기] 차트 요소의 항목 이름은 지정한 글자 크기의 0.86배로 그려진다 — 24 이상을 지키려면 차트 글자 크기를 28 이상으로 준다.\n" + SRCNOTE)


@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 것과 읽지 못한 것")]
    rows = [("원문 확인", "Financial-Times/chart-doctor · visual-vocabulary/README.md (GitHub)", ORG),
            ("원문 확인", "vizzuhq/vizzu-lib · bprusinowski/plotteus · f5/unovis README (GitHub)", ORG),
            ("검색 요약", "Cleveland & McGill(1984) Graphical Perception, JASA · Heer & Bostock(2010) 재현", NAVY),
            ("검색 요약", "Heer & Robertson(2007) Animated Transitions in Statistical Data Graphics", NAVY),
            ("검색 요약", "발표용 그래프 정리 글(컨설팅 · 교육 업체) — 실무 관행으로만 씀", NAVY),
            ("우리 기준", "네 단계로 나눠 보여 주기 · 표 4~5줄 · 숫자 오른쪽 맞춤 · 원형은 몫이 뚜렷할 때만", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 100
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 86, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 846, 1700, 40, "그래프 · 표의 숫자와 ‘3기 야간 과정’ 같은 문장은 모두 시연용 가상 자료입니다. 실제 실적이 아닙니다.", fs=24, color=ORG, weight=700, step=1, anim="fade", delay=0.5))
    els += D.band(p, "다음 회차(004)는 ‘이어지는 메뉴 — 한 장처럼 넘어가는 장 넘김’입니다", 2, y=900)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md\n- https://github.com/vizzuhq/vizzu-lib\n- https://github.com/bprusinowski/plotteus\n- https://github.com/f5/unovis\n"
        "- Heer & Robertson 2007: https://idl.uw.edu/papers/animated-transitions (검색 요약)\n- Cleveland & McGill 1984 (검색 요약 — 강의 자료 · 뒤 논문의 정리를 통해 확인)\n"
        "[확인하지 못한 것] 논문 원문 전체, FT 포스터 PDF 자체(README 의 글로 확인), 라이브러리 실제 동작(이 환경에서 누리집이 열리지 않음).\n" + SRCNOTE)


if __name__ == "__main__":
    D.save()
