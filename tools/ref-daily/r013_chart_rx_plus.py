#!/usr/bin/env python3
# 레퍼런스 013 · 그래프 처방 그 이상 — 2026-12-25 (사용자 요청: design.duonhub.kr/charts.html 을 기본으로, 그 이상의 레퍼런스)
# 갈래 D(숫자 · 그래프 · 도식). 같은 자료의 도감은 레퍼런스 007(정지 견본 25장) — 이 교안은 발표 화면용 고침과 움직이는 시연을 맡는다. 그래프 속 숫자는 모두 시연용 가상 숫자다(화면에 「예시(가상)」 표시).
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
from lib import *

D = Deck("013", "레퍼런스 013 · 그래프 처방 그 이상 — 25가지 처방을 발표 화면으로 옮기기",
         "「차트 처방 25」를 기본으로 · 발표 화면에 맞게 고치고 · 움직이는 시연으로", "레퍼런스 013 · 그래프 처방 그 이상")
T, S, L = D.T, D.S, D.L
GRY = "#A9B4C6"; GRY2 = "#D5DCE8"; DGR = "#7C8AA3"
FAKE = "예시(가상) 숫자"
BASE = "[기본 처방 출처] 디자인스킨 허브 「차트 처방 25」(design.duonhub.kr/charts.html, 미래이음연구소) — 2026-12-25 원문을 직접 읽음. 왼쪽 칸은 그 처방을 짧게 줄여 옮긴 것이다. 원자료: GitHub nextlevelbuilder/ui-ux-pro-max-skill 의 charts.csv(25행, 원문 확인)."
SRCNOTE = "[확인 범위] 기준 사이트와 그 원자료(GitHub charts.csv)는 원문을 직접 읽음. 색각이상 통계(질병관리청) · 색 묶음은 검색 요약이라 화면에 넣지 않음. ‘그 이상’ 칸의 고침은 우리 판단(앞 회차 003 의 근거 + TAESTEP 슬라이드 품질 기준). 그래프 속 숫자는 모두 시연용 가상 숫자."


def rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
def hexc(c): return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in c)
def mix(a, b, t): return hexc([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])
def gray(h):
    r, g, b = rgb(h); v = 0.299 * r + 0.587 * g + 0.114 * b; return hexc([v, v, v])


def poly(p, pts, color, sw=4, step=0, dash=False, dur=0.22, gap=0.16, d0=0.0, ids=None, anim="wipe", **kw):
    """꺾은선 — 점 사이마다 선 요소 하나"""
    els = []
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        e = dict(id=(ids + "-%d" % i) if ids else D.nid(p), type="line", x=min(x1, x2), y=min(y1, y2), w=abs(x2 - x1), h=abs(y2 - y1), stroke=color, sw=sw, arrow="none")
        if y2 < y1: e["flip"] = True
        if dash: e["dash"] = True
        if anim: e.update(anim=anim, dur=dur, delay=round(d0 + i * gap, 2))
        if step: e["step"] = step
        e.update(kw); els.append(e)
    return els


def frame(p, no, name, good, avoid, a11y, cap, wide_tag="그 이상"):
    """왼쪽 = 기본 처방(기준 사이트), 오른쪽 = 그 이상(시연 자리)"""
    els = [D.card(p, 110, 240, 470, 620, anim="fade", dur=0.4),
           D.tag(p, 136, 262, 250, "기본 처방 · " + no, fill=NAVY, anim="fade"),
           T(p, 136, 318, 420, 50, name, fs=34, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.05)]
    for k, (lab, txt, c) in enumerate([("좋을 때", good, SKY), ("피할 때", avoid, "#B23A2E"), ("누구나 보게", a11y, NAVY)]):
        y = 392 + k * 152
        els += [S(p, 136, y, 418, 2, GRY2, shape="rect", radius=0, anim="fade", delay=0.1),
                T(p, 136, y + 12, 418, 36, lab, fs=24, color=c, weight=800, lh=1.3, anim="fade", delay=0.1 + k * 0.05),
                T(p, 136, y + 50, 418, 96, txt, fs=25, color=INK, weight=500, lh=1.4, anim="fade", delay=0.12 + k * 0.05)]
    els += [D.card(p, 610, 240, 1200, 620, stroke=NAVY, sw=3, anim="fade", dur=0.4),
            D.tag(p, 636, 262, 150, wide_tag, fill=ORG, anim="fade"),
            T(p, 804, 262, 980, 40, cap + " · " + FAKE, fs=24, color=MUT, weight=600, valign="middle", lh=1.2, anim="fade", delay=0.05)]
    return els


# ------------------------------------------------------------------ 1 표지
@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 013 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1150, 380, "처방 25가지는 기본,<br>발표 화면에서는<br>한 걸음 더 갑니다", fs=92, color=WHITE, weight=900, lh=1.18, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 640, 1100, 100, "「차트 처방 25」를 기준으로 삼고 · 발표 화면에 맞게 고치고<br>그림 견본을 움직이는 시연으로 바꿨습니다", fs=30, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    hot = {1, 2, 5, 6, 7, 10, 13, 18, 19}
    for i in range(25):
        r, c = divmod(i, 5); x = 1330 + c * 96; y = 300 + r * 96
        els.append(S(p, x, y, 80, 80, ORG if (i + 1) in hot else "#34496E", str(i + 1).zfill(2), fs=26, color=WHITE if (i + 1) in hot else "#9FB0CC", radius=12, weight=800,
                     anim="pop", dur=0.4, delay=round(0.8 + i * 0.04, 2)))
    els += [T(p, 1330, 792, 480, 40, "주황 = 우리 발표에서 자주 쓰는 9가지", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=2.0),
            T(p, 110, 960, 1600, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고 · 그래프 숫자는 " + FAKE, fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 25칸 = 기준 사이트의 처방 25가지. 주황 9칸 = 우리 발표에서 자주 쓰는 것(3장에서 나눔 · 우리 판단).\n[이 교안] 사용자 요청(2026-12-25): design.duonhub.kr/charts.html 을 분석해 그것을 기본으로 삼고 그 이상의 레퍼런스를 만든다. 같은 자료로 만든 레퍼런스 007(상황 25가지 도감 · 정지 견본)이 ‘기본’이고, 이 교안은 그다음 — 발표 화면용 고침과 움직이는 시연. 003(고르기 · 덜어내기 · 차례로 보여 주기)과도 겹치지 않게 했다.\n" + SRCNOTE, tr="fade")


# ------------------------------------------------------------------ 2 기준 자료 분석
@D.add
def base(n, N):
    p = "bs"; els = D.chrome(n, N, "기준 자료 — 「차트 처방 25」 뜯어보기") + [D.H1(p, "기준 자료는 ‘언제 쓰고 언제 피하나’까지 알려 줍니다")]
    els += [D.card(p, 110, 240, 830, 620, anim="fade", dur=0.4),
            D.tag(p, 136, 262, 220, "기준 자료의 구성", fill=NAVY, anim="fade")]
    rows = [("25", "상황별 처방", "‘시간에 따른 추세 → 꺾은선’처럼 상황에서 그래프로"),
            ("3", "카드마다 세 줄", "좋을 때 · 피할 때 · 누구나 보게 하려면"),
            ("4", "읽기 쉬움 등급", "쉬움 11 · 무난 7 · 표 함께 5 · 단독 금물 2")]
    for k, (num, t, d) in enumerate(rows):
        y = 326 + k * 128
        els += [T(p, 136, y, 130, 110, '<span data-count="%s">%s</span>' % (num, num), fs=84, color=ORG if k == 0 else NAVY, weight=900, lh=1.1, align="center", step=1, anim="fade", delay=k * 0.12),
                T(p, 286, y + 8, 630, 46, t, fs=32, color=NAVY, weight=800, lh=1.2, step=1, anim="fade", delay=0.1 + k * 0.12),
                T(p, 286, y + 58, 630, 44, d, fs=25, color=INK, weight=500, lh=1.3, step=1, anim="fade", delay=0.15 + k * 0.12)]
    # 등급 띠(25칸)
    grades = [(11, NAVY, "쉬움 11"), (7, DGR, "무난 7"), (5, "#F2A66F", "표 함께 5"), (2, ORG, "금물 2")]
    x = 136; k = 0
    for cnt, c, lab in grades:
        w0 = cnt * 27
        els.append(T(p, x, 768, max(w0, 120), 40, lab, fs=24, color=INK, weight=700, lh=1.2, step=2, anim="fade", delay=0.3))
        for j in range(cnt):
            els.append(S(p, x + j * 27, 724, 23, 36, c, shape="rect", radius=4, step=2, anim="pop", dur=0.3, delay=round(k * 0.025, 3))); k += 1
        x += max(w0, 150) + 16
    els.append(T(p, 136, 812, 790, 36, "한 칸 = 처방 하나 (색 + 이름으로 등급 구분)", fs=24, color=MUT, weight=600, step=2, anim="fade", delay=0.6))
    # 오른쪽: 더한 것
    els += [D.card(p, 980, 240, 830, 620, stroke=NAVY, sw=3, step=3, anim="rise", dur=0.6),
            D.tag(p, 1006, 262, 260, "이 교안이 더한 것", fill=ORG, step=3, anim="fade", delay=0.1)]
    adds = [("웹 화면 → 발표 화면", "마우스 올리기 · 단추 · 표 내려받기를 발표용으로 바꿈"),
            ("그림 견본 → 움직이는 시연", "007 의 정지 견본을 클릭마다 실제로 그려 보임(7가지)"),
            ("25가지 → 쓰는 것 9가지", "우리 교육 · 보고 발표 기준으로 다시 나눔"),
            ("색 빼기 검사 + 없는 다섯 가지", "회색으로 바꿔 확인 · 25에 없는 그래프")]
    for k, (t, d) in enumerate(adds):
        y = 326 + k * 130
        els += [T(p, 1006, y, 60, 60, str(k + 1), fs=28, color=WHITE, weight=900, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, step=3, anim="pop", dur=0.4, delay=0.2 + k * 0.1),
                T(p, 1086, y - 2, 700, 46, t, fs=30, color=NAVY, weight=800, lh=1.2, step=3, anim="fade", delay=0.25 + k * 0.1),
                T(p, 1086, y + 48, 700, 70, d, fs=25, color=INK, weight=500, lh=1.35, step=3, anim="fade", delay=0.3 + k * 0.1)]
    els += D.band(p, "25가지 도감은 레퍼런스 007 — 이 교안은 발표 화면에 맞게 옮기고 움직여 봅니다", 4)
    return D.slide("base", els, D.light_bg(n),
        "[말할 내용] 기준 자료는 그래프 25가지를 ‘상황 → 그래프’로 묶고, 카드마다 좋을 때 · 피할 때 · 누구나 보게 하려면 세 줄을 붙였다. 특히 ‘피할 때’와 읽기 쉬움 등급이 좋다. 다만 처방의 말(마우스를 올리면 값이 뜨게, 켜고 끄는 단추, 표 내려받기, 모바일)은 웹 화면을 전제로 한다.\n"
        "[클릭] 1 구성 숫자 셋, 2 등급 띠(25칸), 3 이 교안이 더한 것, 4 결론 띠.\n[앞 회차와의 관계] 레퍼런스 007 「차트 처방 25」가 같은 사이트를 도감(카드 25장 + 정지 견본 + 우리 예)으로 옮겼다. 카드 내용은 007 에서 보고, 이 교안은 그 위에 얹는 것만 다룬다.\n"
        "[등급 세기] 원문 카드 25장의 아래 배지를 직접 셈 — 누구나 읽기 쉬움 11(01 · 02 · 07 · 08 · 09 · 10 · 13 · 17 · 18 · 19 · 21), 무난 7(04 · 05 · 06 · 14 · 15 · 23 · 25), 표를 꼭 같이 5(03 · 11 · 12 · 20 · 24), 단독 사용 금물 2(16 · 22). 사이트 머리의 ‘표 병행 필수 7’ = 5 + 2.\n"
        "[원자료] 사이트 아래에 ‘차트 데이터 출처: nextlevelbuilder/ui-ux-pro-max-skill (MIT License)’라고 적혀 있다(라이선스 파일 자체는 확인하지 않음). 그 저장소의 charts.csv 는 25행이고 칸은 Data Type · Best Chart Type · Secondary Options · When to Use · When NOT to Use · Accessibility Risk · A11y Fallback · Library · Interactive Level 등 — 웹 화면(대시보드) 개발용 자료다.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 3 25가지 다시 나누기
@D.add
def tiers(n, N):
    p = "tr"; els = D.chrome(n, N, "다시 나누기 — 우리 발표 기준") + [D.H1(p, "25가지 가운데 우리 발표에 자주 쓰는 것은 아홉 가지입니다")]
    names = ["꺾은선", "막대", "원형 · 도넛", "산점도", "색 격자(히트맵)", "지도", "깔때기", "계기판", "예측 띠", "튀는 값 표시",
             "트리맵", "흐름 띠(생키)", "폭포(증감)", "방사(레이더)", "봉(캔들)", "관계망", "상자 그림", "불릿", "100칸(와플)", "선버스트",
             "분해 가지", "3D", "실시간", "낱말 구름", "절차 지도"]
    A = {1, 2, 5, 6, 7, 10, 13, 18, 19}; C = {15, 16, 20, 22, 23, 24}
    for i, nm in enumerate(names):
        no = i + 1; r, c = divmod(i, 5); x = 110 + c * 344; y = 236 + r * 126
        if no in A: st, fill, col, sub, tag, kw = 1, ORG, WHITE, "#FFE3CF", "자주", {}
        elif no in C: st, fill, col, sub, tag, kw = 3, PALE, MUT, MUT, "안 씀", dict(stroke=GRY, sw=2, dash=True)
        else: st, fill, col, sub, tag, kw = 2, WHITE, NAVY, MUT, "가끔", dict(stroke=NAVY, sw=2)
        d = round((i % 5) * 0.06 + (i // 5) * 0.04, 2)
        els += [S(p, x, y, 324, 112, fill, radius=14, step=st, anim="rise", dur=0.5, delay=d, **kw),
                T(p, x + 20, y + 12, 80, 36, str(no).zfill(2), fs=24, color=sub, weight=700, font="mono", lh=1.3, step=st, anim="fade", delay=d + 0.1),
                T(p, x + 204, y + 12, 104, 36, tag, fs=24, color=sub, weight=800, align="right", lh=1.3, step=st, anim="fade", delay=d + 0.1),
                T(p, x + 20, y + 54, 290, 46, nm, fs=30, color=col, weight=800, lh=1.2, step=st, anim="fade", delay=d + 0.15)]
    els += D.band(p, "자주 9 · 가끔 10 · 안 씀 6 — 아홉 가지를 제대로 그리는 것이 먼저입니다", 4, y=880)
    return D.slide("tiers", els, D.light_bg(n),
        "[말할 내용] 기준 자료의 25가지에는 주식(봉 그래프) · 실시간 화면 · 3D 처럼 웹 서비스에서나 쓰는 것이 섞여 있다. 교육 · 보고 발표 기준으로 세 묶음으로 다시 나눴다.\n[클릭] 1 자주 9(주황), 2 가끔 10(남색 테두리), 3 안 씀 6(점선 회색), 4 결론 띠. 번호는 기준 자료의 카드 번호 그대로.\n"
        "[007 과의 차이] 007 은 ‘우리 자료는 여섯 가지(막대 · 꺾은선 · 깔때기 · 불릿 · 와플 · 색 격자)면 거의 다 그린다’고 했다. 이 교안은 그 여섯에 폭포(증감) · 지도 · 튀는 값 표시를 더해 아홉으로 넓혔다 — 예산 증감 설명, 지역별 현황, 사고 · 이상 시점 표시가 보고 자료에 자주 나오기 때문(우리 판단).\n[우리 판단 — 사용자가 바꿀 수 있음] 자주 = 실적 · 추이 · 비율 · 단계 · 증감 · 지역 · 시간대처럼 우리 문서에 늘 나오는 숫자에 맞는 것. 가끔 = 자료가 그 모양일 때만(산점도 · 상자 그림은 통계에 익숙한 청중일 때, 원형은 조각 5개 이하일 때 — 기준 자료의 ‘피할 때’ 그대로). 안 씀 = 기준 자료 스스로 ‘단독 사용 금물’ 또는 금융 · 실시간 전용이라고 한 것 + 발표 화면에서 값을 읽을 수 없는 것(14장).\n"
        "[이름] 우리말 이름은 이 교안에서 붙인 것. 원문 이름: 01 라인 · 02 막대 · 03 파이/도넛 · 04 산점도/버블 · 05 히트맵/코로플레스 · 06 코로플레스 맵/버블 맵 · 07 퍼널/생키 · 08 게이지/불릿 · 09 신뢰구간 밴드 라인 · 10 하이라이트 라인 · 11 트리맵 · 12 생키 · 13 워터폴 · 14 레이더 · 15 캔들스틱 · 16 네트워크 · 17 박스 플롯 · 18 불릿 · 19 와플 · 20 선버스트 · 21 분해 트리 · 22 3D 산점도 · 23 스트리밍 영역 · 24 워드 클라우드 · 25 프로세스 맵.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 4 웹 → 발표
@D.add
def screen(n, N):
    p = "sc"; els = D.chrome(n, N, "옮기기 — 웹 화면용 처방을 발표 화면으로") + [D.H1(p, "웹 화면용 처방은 발표 화면에서 이렇게 바뀝니다")]
    els += [T(p, 110, 236, 760, 44, "기준 자료의 처방 (보는 사람이 직접 만지는 화면)", fs=26, color=MUT, weight=800, anim="fade"),
            T(p, 1030, 236, 780, 44, "발표 화면에서는 (강사가 넘기는 화면)", fs=26, color=ORG, weight=800, anim="fade")]
    rows = [("마우스를 올리면 값이 뜨게", "값을 막대 · 선 끝에 <b>직접 적는다</b>"),
            ("켜고 끄는 단추로 선을 고르게", "<b>클릭 순서</b>로 — 전체(회색) → 한 선(색)"),
            ("값이 담긴 표를 함께 · 내려받게", "화면에는 볼 줄만, <b>표는 유인물 · 노트</b>에"),
            ("실시간 화면에는 멈춤 단추를", "<b>멈춘 한 순간</b>을 그림으로 + 기준 시각"),
            ("모바일에서는 피하세요", "가장 작은 글자 <b>24</b>, 휴대폰 가로로 확인")]
    for k, (a, b) in enumerate(rows):
        y = 292 + k * 116
        els += [S(p, 110, y, 780, 98, PALE, radius=14, step=k + 1, anim="fade", dur=0.4),
                T(p, 140, y, 720, 98, a, fs=29, color=MUT, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.05),
                T(p, 900, y, 120, 98, "→", fs=42, color=ORG, weight=800, align="center", valign="middle", lh=1.0, step=k + 1, anim="fade", delay=0.2),
                D.card(p, 1030, y, 780, 98, step=k + 1, anim="right", dur=0.6, delay=0.2, stroke=NAVY, sw=3),
                T(p, 1060, y, 730, 98, b, fs=29, color=NAVY, weight=600, valign="middle", lh=1.3, step=k + 1, anim="fade", delay=0.4)]
    els += D.band(p, "발표 화면은 만질 수 없습니다 — 만져야 보이는 것은 처음부터 보이게", 6, y=886)
    return D.slide("screen", els, D.light_bg(n),
        "[말할 내용] 기준 자료의 ‘누구나 보게 하려면’은 웹 화면의 말이다. 청중은 강의실 화면을 만질 수 없으므로, 같은 뜻을 발표 화면의 방법으로 옮긴다.\n[클릭] 1~5 줄, 6 결론 띠.\n"
        "[왼쪽 출처] 기준 자료의 처방 문장을 줄인 것 — 05 히트맵(마우스를 올리면 실제 숫자), 09 예측 띠(켜고 끌 수 있는 단추), 02 막대 · 03 원형 등(표 함께 · 표로 내려받기), 23 실시간(멈춤/재생 단추), 04 · 06 · 12 · 16 · 20 · 22(모바일일 때 피하기).\n"
        "[오른쪽 = 우리 기준] 값 직접 적기 · 클릭 순서는 003 회차(덜어내기 · 차례로 보여 주기), 글자 24 이상 · 휴대폰 가로 확인은 저장소의 기기별 시인성 규칙.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 5 꺾은선
@D.add
def line(n, N):
    p = "ln"
    els = D.chrome(n, N, "시연 ① 꺾은선 — 선이 많을 때") + [D.H1(p, "선이 여섯을 넘으면 한 선만 남기고 나머지는 회색으로 둡니다")]
    els += frame(p, "01", "꺾은선(라인)", "시간에 따라 어떻게 변했나를 볼 때", "점이 3~4개뿐이거나, 선이 6개 넘게 겹칠 때", "색만으로 나누지 말고 실선 · 점선으로도. 값이 담긴 표 함께", "센터별 월 훈련 참여 인원(명)")
    x0, y0, w, h = 700, 350, 800, 400
    months = ["7월", "8월", "9월", "10월", "11월", "12월"]
    ser = [("가", [62, 58, 66, 60, 64, 61]), ("나", [48, 52, 50, 55, 53, 57]), ("다", [70, 72, 69, 75, 73, 71]), ("라", [40, 47, 58, 69, 80, 92]),
           ("마", [55, 50, 46, 49, 44, 47]), ("바", [80, 77, 79, 74, 78, 76]), ("사", [35, 38, 36, 41, 39, 42])]
    rain = ["#3D7BD9", "#E0562E", "#3AA76D", "#B25BD0", "#E0A82E", "#1FA7B8", "#D9457F"]
    X = lambda i: round(x0 + i * w / 5); Y = lambda v: round(y0 + h - (v - 20) / 80 * h)
    els.append(S(p, x0, y0 + h, w, 3, MUT, shape="rect", radius=0, anim="fade"))
    for i, m in enumerate(months):
        els.append(T(p, X(i) - 60, y0 + h + 12, 120, 40, m, fs=24, color=MUT, weight=600, align="center", lh=1.2, anim="fade", delay=0.1))
    for k, (nm, vs) in enumerate(ser):
        pts = [(X(i), Y(v)) for i, v in enumerate(vs)]
        els += poly(p, pts, rain[k], sw=5, gap=0.08, d0=0.2 + k * 0.05, exit=1, exitAnim="fade")
        els += [S(p, 1560, 372 + k * 50, 26, 26, rain[k], shape="rect", radius=4, anim="fade", delay=0.4, exit=1, exitAnim="fade"),
                T(p, 1598, 364 + k * 50, 170, 40, nm + " 센터", fs=24, color=INK, weight=600, lh=1.3, anim="fade", delay=0.4, exit=1, exitAnim="fade")]
        els += poly(p, pts, GRY, sw=4, step=1, anim="fade", dur=0.5, gap=0, d0=0.2)
    pts = [(X(i), Y(v)) for i, v in enumerate(ser[3][1])]
    els += poly(p, pts, ORG, sw=8, step=2, dur=0.25, gap=0.2)
    els += [S(p, pts[-1][0] - 12, pts[-1][1] - 12, 24, 24, ORG, shape="ellipse", step=2, anim="pop", dur=0.4, delay=1.0),
            T(p, pts[-1][0] + 24, pts[-1][1] - 26, 250, 52, "라 센터 <b>92</b>", fs=30, color=ORG, weight=800, lh=1.3, step=2, anim="fade", delay=1.1),
            T(p, pts[0][0] - 58, pts[0][1] - 20, 50, 40, "40", fs=26, color=ORG, weight=800, align="right", lh=1.2, step=2, anim="fade", delay=0.2),
            T(p, 1524, 560, 260, 80, "다른 여섯 센터<br>(견줄 바탕)", fs=24, color=DGR, weight=700, lh=1.35, step=3, anim="fade"),
            T(p, 700, 306, 800, 40, "→ 제목: 라 센터만 여섯 달 내내 늘었습니다", fs=26, color=NAVY, weight=800, lh=1.2, step=3, anim="rise", dur=0.5)]
    els += D.band(p, "선을 줄일 수 없으면 색을 줄입니다 — 범례 대신 선 끝에 이름과 값", 4)
    return D.slide("line", els, D.light_bg(n),
        "[말할 내용] 기준 자료는 ‘선이 6개 넘게 겹치면 피하라’고 한다. 그런데 일곱 센터를 다 보여 줘야 할 때가 있다. 그때는 선을 지우지 않고 색을 지운다.\n[클릭] 0 일곱 색 + 범례(읽기 어려운 상태), 1 모두 회색으로 · 범례 사라짐, 2 라 센터만 주황으로 다시 그림 + 끝에 이름 · 값, 3 나머지의 뜻과 결론형 제목, 4 결론 띠.\n"
        "[만드는 법] 꺾은선은 점 사이마다 선 요소 하나(닦아내기 0.25초씩 차례로 → 그려지는 것처럼 보임). 색 선은 exit 1 로 사라지고 회색 선이 step 1 로 나온다. 차트 요소(line)는 한 줄만 그리므로 여러 줄은 선 요소로 그린다.\n"
        "[그 이상 = 우리 판단] 회색 바탕 + 한 곳 강조 + 직접 이름표는 003 회차의 덜어내기와 같은 원칙. 선이 정말 모두 중요하면 13장의 ‘작은 여러 그림’으로 나눈다.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 6 100칸
@D.add
def waffle(n, N):
    p = "wf"
    els = D.chrome(n, N, "시연 ② 비율 — 원형 대신 100칸") + [D.H1(p, "‘몇 퍼센트’ 하나는 원형 조각 대신 100칸으로 채웁니다")]
    els += frame(p, "03 · 19", "원형 · 100칸(와플)", "조각 5개 이하, 하나가 유독 클 때. 달성률은 100칸으로", "조각이 5개를 넘거나 크기가 비슷할 때", "조각마다 % 숫자를 적고 옆에 표를. 100칸도 숫자는 항상 함께", "실습 평가 통과율")
    gx, gy = 670, 340
    for i in range(100):
        r, c = divmod(i, 10)
        els.append(S(p, gx + c * 42, gy + r * 42, 36, 36, GRY2, shape="rect", radius=5, step=1, anim="fade", dur=0.3, delay=round(r * 0.03, 2)))
    for i in range(68):
        r, c = divmod(i, 10)
        els.append(S(p, gx + c * 42, gy + r * 42, 36, 36, ORG, shape="rect", radius=5, step=2, anim="pop", dur=0.25, delay=round(i * 0.018, 3)))
    els += [T(p, gx, gy + 428, 420, 40, "한 칸 = 1명 · 100칸 = 100명", fs=24, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=0.3),
            T(p, 1150, 330, 620, 190, '<span data-count="68">68</span><span style="font-size:.42em">%</span>', fs=170, color=ORG, weight=900, lh=1.0, step=2, anim="fade", dur=0.4),
            T(p, 1150, 520, 620, 46, "100명 가운데 68명 통과", fs=30, color=NAVY, weight=800, lh=1.2, step=2, anim="fade", delay=0.3),
            T(p, 1150, 606, 620, 40, "셋으로 나뉠 때는 — 한 줄 누적 막대", fs=24, color=MUT, weight=700, lh=1.2, step=3, anim="fade")]
    parts = [(68, ORG, "통과 68", WHITE), (22, NAVY, "재평가 22", WHITE), (10, GRY, "미응시 10", INK)]
    x = 1150
    for k, (v, c, lab, tc) in enumerate(parts):
        w0 = round(600 * v / 100)
        els.append(S(p, x, 654, w0 - 4, 60, c, shape="rect", radius=6, step=3, anim="wipe", dur=0.5, delay=k * 0.25))
        els.append(T(p, x, 722, max(w0, 150), 40, lab, fs=24, color=INK, weight=700, lh=1.2, step=3, anim="fade", delay=0.3 + k * 0.25))
        x += w0 if k == 0 else max(w0, 150)
    els[-1]["x"] = 1150 + 408 + 150; els[-2]["x"] = 1150 + 408 + 132
    els += D.band(p, "비율 하나 = 100칸 + 큰 숫자, 구성 서너 개 = 한 줄 막대, 조각이 여섯을 넘으면 막대로", 4)
    return D.slide("waffle", els, D.light_bg(n),
        "[말할 내용] 기준 자료는 원형을 ‘표를 꼭 같이’ 등급으로, 100칸(와플)을 ‘누구나 읽기 쉬움’으로 둔다. 달성률 · 통과율처럼 비율 하나를 말할 때는 100칸을 채우고 숫자를 크게 쓴다.\n[클릭] 1 빈 100칸, 2 68칸이 차례로 채워짐 + 숫자가 세어 올라감, 3 구성이 셋일 때의 한 줄 누적 막대, 4 결론 띠.\n"
        "[만드는 법] 칸 = 네모 도형 100개(회색) 위에 주황 68개를 0.018초 간격 pop. 숫자는 data-count. 누적 막대는 닦아내기를 0.25초씩 늦춰 이어 붙임.\n"
        "[주의] 누적 막대의 맨 오른쪽 조각(미응시 10)은 너비가 좁아 이름표를 막대 아래에 적었다. 조각이 좁으면 이름을 안에 넣지 않는다.\n"
        "[그 이상 = 우리 판단] ‘조각이 여섯을 넘으면 막대’는 기준 자료(5개 초과 피함)와 003 회차(값을 견줄 때는 막대)를 합친 기준. 원자료 charts.csv 도 원형의 대안으로 Stacked Bar · Waffle 을 적고 있다(원문 확인).\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 7 불릿
@D.add
def bullet(n, N):
    p = "bl"
    els = D.chrome(n, N, "시연 ③ 목표 대비 — 계기판 대신 불릿") + [D.H1(p, "지표가 여럿이면 계기판 네 개보다 막대 네 줄이 낫습니다")]
    els += frame(p, "08 · 18", "계기판 · 불릿", "정해진 목표 하나까지 얼마나 왔나. 여러 지표는 불릿으로 나란히", "목표 자체가 없을 때. 계기판으로 여러 지표를 견줄 때", "바늘 위치만이 아니라 ‘목표의 82%’처럼 숫자를 글자로", "과정 운영 지표 네 가지(%)")
    kpis = [("수료율", 82, 90), ("실습 시간 달성", 96, 90), ("장비 가동률", 74, 80), ("교육 만족도", 91, 85)]
    tx, tw = 930, 600
    for k, (nm, v, tg) in enumerate(kpis):
        y = 352 + k * 108; miss = v < tg
        els += [T(p, 650, y, 260, 56, nm, fs=27, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=k * 0.08),
                S(p, tx, y, tw, 56, "#EDF0F5", shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=k * 0.08),
                S(p, tx, y, round(tw * .85), 56, "#DCE2EB", shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=k * 0.08),
                S(p, tx, y, round(tw * .6), 56, "#C6CFDD", shape="rect", radius=0, step=1, anim="wipe", dur=0.5, delay=k * 0.08),
                S(p, tx, y + 17, round(tw * v / 100), 22, NAVY, shape="rect", radius=0, step=2, anim="wipe", dur=0.9, ease="out", delay=k * 0.12),
                S(p, tx + round(tw * tg / 100) - 3, y - 8, 7, 72, "#111A2B", shape="rect", radius=0, step=3, anim="pop", dur=0.35, delay=k * 0.1),
                T(p, tx + tw + 20, y - 4, 110, 60, '<span data-count="%d">%d</span>' % (v, v), fs=40, color=NAVY, weight=900, valign="middle", lh=1.0, step=2, anim="fade", delay=0.3 + k * 0.12),
                T(p, tx + tw + 118, y, 130, 56, "목표 %d" % tg, fs=24, color=MUT, weight=700, valign="middle", lh=1.2, step=3, anim="fade", delay=0.1 + k * 0.1)]
        if miss:
            els += [S(p, tx, y + 17, round(tw * v / 100), 22, ORG, shape="rect", radius=0, step=4, anim="fade", dur=0.5),
                    T(p, tx + round(tw * v / 100) + 14, y + 56, 260, 40, "▼ 목표에 %d 모자람" % (tg - v), fs=24, color=ORG, weight=800, lh=1.3, step=4, anim="rise", dur=0.4, delay=0.2)]
    for v in (0, 50, 100):
        els.append(T(p, tx + round(tw * v / 100) - 50, 790, 100, 36, str(v), fs=24, color=MUT, weight=600, align="center", lh=1.2, step=1, anim="fade", delay=0.3))
    els.append(T(p, 650, 790, 270, 36, "짙은 띠 = 60 미만 구간", fs=24, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=0.3))
    els.append(T(p, 1596, 790, 200, 36, "세로 선 = 목표", fs=24, color=MUT, weight=600, lh=1.2, step=3, anim="fade", delay=0.3))
    els += D.band(p, "막대 = 지금, 세로 선 = 목표 — 못 미친 줄만 색을 줍니다", 5)
    return D.slide("bullet", els, D.light_bg(n),
        "[말할 내용] 기준 자료: 계기판은 목표 하나일 때, 불릿은 여러 지표를 좁은 자리에 나란히 놓을 때. 발표에서는 지표가 둘 이상이면 불릿으로 통일한다 — 같은 눈금 위에 놓여 서로 견줄 수 있다.\n[클릭] 1 이름 + 구간 띠, 2 지금 값 막대 + 숫자, 3 목표 선, 4 못 미친 두 줄만 주황 + ▼, 5 결론 띠.\n"
        "[만드는 법] 한 줄 = 네모 도형 5개(구간 띠 3 + 막대 1 + 목표 선 1). 막대는 닦아내기 + 천천히 멈추기(ease: out).\n"
        "[그 이상 = 우리 판단] 기준 자료는 색 구간마다 ‘위험 · 주의 · 안전’ 글자를 붙이라고 한다 — 발표 화면에서는 구간 띠를 회색 세 단계로만 두고, 판정(미달)은 ▼ 글자와 색으로 따로 준다. 구간 경계 60 · 85 는 시연용으로 정한 값이다.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 8 깔때기
@D.add
def funnel(n, N):
    p = "fn"
    els = D.chrome(n, N, "시연 ④ 단계별 남는 인원 — 깔때기") + [D.H1(p, "단계마다 줄어드는 인원은 ‘가장 많이 빠진 곳’ 하나를 짚습니다")]
    els += frame(p, "07", "깔때기(퍼널)", "‘방문 → 가입 → 결제’처럼 단계별로 몇 %가 남는지 볼 때", "단계 순서가 없거나, 뒤 단계가 앞보다 커질 수 있을 때. 단계가 3개 미만일 때", "단계마다 넘어간 %를 적고, ‘100 → 40’ 식 목록으로도", "한 기수의 신청부터 수료까지(명)")
    st = [("신청", 96), ("입교", 90), ("이론 평가 통과", 81), ("실기 평가 통과", 64), ("수료", 60)]
    bx, bw = 900, 620
    els.append(T(p, 1560, 306, 230, 36, "앞 단계 대비", fs=24, color=MUT, weight=700, align="center", lh=1.2, step=2, anim="fade"))
    for k, (nm, v) in enumerate(st):
        y = 350 + k * 92; w0 = round(bw * v / 96); hot = k == 3
        els += [T(p, 650, y, 240, 58, nm, fs=27, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=k * 0.1),
                S(p, bx, y, w0, 58, GRY, shape="rect", radius=6, step=1, anim="wipe", dur=0.6, delay=k * 0.12),
                T(p, bx + 16, y, 120, 58, str(v), fs=30, color=NAVY, weight=900, valign="middle", lh=1.0, step=1, anim="fade", delay=0.3 + k * 0.12)]
        if k:
            r = round(v / st[k - 1][1] * 100)
            els.append(T(p, 1560, y, 230, 58, "%d%%" % r, fs=30, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=k * 0.1))
        if hot:
            els += [S(p, bx, y, w0, 58, ORG, shape="rect", radius=6, step=3, anim="fade", dur=0.5),
                    T(p, bx + 16, y, 120, 58, str(v), fs=30, color=WHITE, weight=900, valign="middle", lh=1.0, step=3, anim="fade"),
                    T(p, 1560, y, 230, 58, "79%", fs=34, color=ORG, weight=900, align="center", valign="middle", lh=1.0, step=3, anim="pop", dur=0.4, fill=WHITE, pad=0)]
    els.append(T(p, 650, 806, 1130, 40, "가장 많이 빠진 곳: 이론 → 실기 (81 → 64명) · 신청 대비 수료 62.5% (60 ÷ 96)", fs=26, color=NAVY, weight=800, lh=1.2, step=3, anim="rise", dur=0.5, delay=0.3))
    els += D.band(p, "깔때기는 모양이 아니라 숫자로 읽습니다 — 단계 사이 %를 꼭 적습니다", 4)
    return D.slide("funnel", els, D.light_bg(n),
        "[말할 내용] 기준 자료의 깔때기 처방은 ‘단계마다 몇 %가 넘어갔는지 숫자를 적어라’다. 발표에서는 거기에 한 가지를 더한다 — 가장 많이 빠진 단계 하나만 색을 준다. 그 단계가 곧 다음에 손댈 곳이다.\n[클릭] 1 단계 막대 다섯 줄, 2 앞 단계 대비 %, 3 가장 많이 빠진 곳 강조 + 요약 문장, 4 결론 띠.\n"
        "[계산] 90 ÷ 96 = 93.75 → 94%, 81 ÷ 90 = 90%, 64 ÷ 81 = 79.0 → 79%, 60 ÷ 64 = 93.75 → 94%, 60 ÷ 96 = 62.5%. 모두 가상 숫자.\n"
        "[만드는 법] 가운데 맞춘 깔때기 모양(사다리꼴)이 아니라 왼쪽 맞춤 가로 막대로 그렸다 — 길이를 같은 출발선에서 견줄 수 있다(003 회차: 위치 · 길이가 가장 정확). [우리 판단]\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 9 폭포
@D.add
def waterfall(n, N):
    p = "wt"
    els = D.chrome(n, N, "시연 ⑤ 늘고 준 것 — 폭포(증감 분해)") + [D.H1(p, "‘왜 이만큼 달라졌나’는 늘어난 것과 줄어든 것을 계단으로 쌓습니다")]
    els += frame(p, "13", "폭포(워터폴)", "시작값에 +와 −가 쌓여 최종값이 되는 과정을 볼 때", "막대가 12개를 넘을 때. 청중이 최종 합계만 궁금할 때", "오름 · 내림을 색뿐 아니라 ▲▼로도. 막대마다 숫자 이름표", "교육 예산의 당초 → 최종(백만 원)")
    base_y, sc = 770, 2.3
    cols = [("당초", 0, 120, "s"), ("장비", 120, 150, "u"), ("강사 수당", 150, 162, "u"), ("시설 임차", 144, 162, "d"), ("집행 잔액", 135, 144, "d"), ("최종", 0, 135, "s")]
    stepof = {0: 1, 1: 2, 2: 2, 3: 3, 4: 3, 5: 4}
    for k, (nm, lo, hi, kind) in enumerate(cols):
        x = 690 + k * 180; y = round(base_y - hi * sc); hh = round((hi - lo) * sc); stp = stepof[k]
        c = NAVY if kind == "s" else (ORG if kind == "u" else DGR)
        lab = str(hi) if kind == "s" else ("▲ %d" % (hi - lo) if kind == "u" else "▼ %d" % (hi - lo))
        dl = 0.25 * (k in (2, 4))
        els += [S(p, x, y, 116, hh, c, shape="rect", radius=4, step=stp, anim="rise" if kind != "d" else "drop", dur=0.55, delay=dl),
                T(p, x - 30, y - 46, 176, 40, lab, fs=28, color=c if kind != "d" else "#4E5B73", weight=900, align="center", lh=1.2, step=stp, anim="fade", delay=0.3 + dl),
                T(p, x - 30, base_y + 12, 176, 40, nm, fs=24, color=MUT, weight=700, align="center", lh=1.2, step=stp, anim="fade", delay=dl)]
        if k < 5:
            level = hi if kind in ("s", "u") else lo
            els.append(S(p, x + 116, round(base_y - level * sc) - 1, 64, 2, MUT, shape="rect", radius=0, step=stepof[k + 1], anim="wipe", dur=0.3, delay=0.25 * (k + 1 in (2, 4))))
    els.append(S(p, 670, base_y, 1070, 3, MUT, shape="rect", radius=0, step=1, anim="fade"))
    els.append(T(p, 1330, 312, 450, 44, "당초보다 <b>15 늘었습니다</b> (+42 · −27)", fs=26, color=NAVY, weight=700, align="right", lh=1.2, step=4, anim="rise", dur=0.5, delay=0.3))
    els += D.band(p, "시작 · 끝은 남색, 늘어난 것은 주황 ▲, 줄어든 것은 회색 ▼ — 색과 기호를 함께", 5)
    return D.slide("waterfall", els, D.light_bg(n),
        "[말할 내용] 예산 · 인원 · 시간이 ‘왜 이만큼 달라졌는지’를 설명할 때 쓴다. 기준 자료의 처방(▲▼ + 숫자 이름표)을 그대로 따르고, 발표에서는 클릭 순서를 ‘시작 → 늘어난 것 → 줄어든 것 → 끝’으로 나눈다.\n[클릭] 1 당초, 2 늘어난 둘(장비 · 강사 수당), 3 줄어든 둘(시설 임차 · 집행 잔액), 4 최종 + 한 줄 요약, 5 결론 띠.\n"
        "[계산] 120 + 30 + 12 − 18 − 9 = 135. 늘어난 것 합 42, 줄어든 것 합 27, 차이 +15. 모두 가상 숫자(실제 예산이 아님).\n"
        "[만드는 법] 막대 = 네모 도형. 떠 있는 막대의 아래 · 위 높이를 앞 막대의 끝에 맞추고, 사이를 가는 선으로 잇는다. 늘어난 막대는 rise, 줄어든 막대는 drop 으로 방향을 움직임에도 담았다.\n"
        "[그 이상 = 우리 판단] 늘어난 것끼리 · 줄어든 것끼리 묶어 놓는 순서(기준 자료에는 순서 이야기가 없다). 항목이 많으면 작은 것은 ‘기타’로 묶어 6~7개 안으로.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 10 색 격자
@D.add
def heat(n, N):
    p = "ht"
    els = D.chrome(n, N, "시연 ⑥ 언제 몰리나 — 색 격자(히트맵)") + [D.H1(p, "색 격자는 칸마다 숫자를 적고, 가장 짙은 칸 하나를 짚습니다")]
    els += frame(p, "05", "색 격자(히트맵)", "‘요일 × 시간대별로 언제 몰리나’처럼 격자 위 밀도를 볼 때", "칸이 20개도 안 되거나, 정확한 값을 하나씩 읽어야 할 때", "마우스를 올리면 실제 숫자가 뜨게. 범례에 눈금을", "훈련장 요일 × 시간대 사용 횟수(한 달)")
    days = ["월", "화", "수", "목", "금"]; hours = ["09시", "11시", "13시", "15시", "17시"]
    V = [[3, 5, 4, 6, 2], [6, 8, 7, 9, 4], [9, 11, 10, 12, 5], [7, 9, 8, 10, 3], [2, 3, 2, 4, 1]]
    gx, gy, cw, ch = 830, 366, 150, 76
    for c, d in enumerate(days):
        els.append(T(p, gx + c * (cw + 6), gy - 46, cw, 40, d, fs=26, color=MUT, weight=700, align="center", lh=1.2, step=1, anim="fade"))
    for r, hname in enumerate(hours):
        els.append(T(p, 660, gy + r * (ch + 6), 150, ch, hname, fs=26, color=MUT, weight=700, align="right", valign="middle", lh=1.2, step=1, anim="fade"))
        for c in range(5):
            v = V[r][c]; t = v / 12; x = gx + c * (cw + 6); y = gy + r * (ch + 6)
            els += [S(p, x, y, cw, ch, mix("#EEF2F8", NAVY, t), shape="rect", radius=6, step=1, anim="fade", dur=0.4, delay=round((r + c) * 0.05, 2)),
                    T(p, x, y, cw, ch, str(v), fs=30, color=WHITE if t > 0.45 else INK, weight=800, align="center", valign="middle", lh=1.0, step=2, anim="fade", delay=round((r + c) * 0.04, 2))]
    hx = gx + 3 * (cw + 6); hy = gy + 2 * (ch + 6)
    els += [S(p, hx - 5, hy - 5, cw + 10, ch + 10, "none", shape="rect", radius=8, stroke=ORG, sw=6, step=3, anim="pop", dur=0.4, emph="pulse"),
            T(p, 1630, 366, 160, 200, "옅음<br>= 적음<br><br>짙음<br>= 많음", fs=24, color=MUT, weight=700, lh=1.35, step=1, anim="fade", delay=0.4),
            T(p, 660, 796, 1120, 44, "목요일 13시가 가장 붐빕니다 (12회) · 17시는 요일과 상관없이 비어 있습니다", fs=26, color=NAVY, weight=800, lh=1.2, step=3, anim="rise", dur=0.5, delay=0.2)]
    els += D.band(p, "색은 ‘어디쯤’을, 숫자는 ‘얼마’를 — 발표 화면에서는 둘 다 처음부터 보이게", 4)
    return D.slide("heat", els, D.light_bg(n),
        "[말할 내용] 기준 자료는 ‘마우스를 올리면 숫자가 뜨게’ 하라고 한다. 발표 화면에는 마우스가 없으니 칸 안에 숫자를 직접 적는다. 칸이 25개쯤이면 다 적어도 읽힌다.\n[클릭] 1 색 격자, 2 칸마다 숫자, 3 가장 짙은 칸 테두리 + 요약 문장, 4 결론 띠.\n"
        "[만드는 법] 칸 = 네모 도형 25개, 색은 가장 옅은 색(#EEF2F8)에서 남색까지 값에 비례해 섞음(한 가지 색의 짙기 — 색각이상이어도 밝기 차이로 읽힌다). 숫자 색은 칸이 짙으면 흰색.\n"
        "[그 이상 = 우리 판단] 칸이 40개를 넘으면 숫자를 다 적지 않고 위 3칸만 적는다. 두 가지 색(빨강 ↔ 파랑)은 ‘기준보다 많다 · 적다’처럼 가운데가 뜻이 있을 때만.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 11 점 두 개
@D.add
def dumbbell(n, N):
    p = "db"
    els = D.chrome(n, N, "시연 ⑦ 여러 기준의 비교 — 거미줄 대신 점 두 개") + [D.H1(p, "여러 기준으로 둘을 견줄 때는 한 줄에 점 두 개를 찍습니다")]
    els += frame(p, "14", "방사(레이더)", "‘A 대 B를 여러 기능 점수로 한눈에’ 견줄 때", "축이 8개를 넘을 때. 정확한 수치 비교가 필요할 때(막대가 낫다)", "축을 5~8개로 줄이고, 막대 그래프나 표를 함께", "교육장 후보지 두 곳의 기준별 점수(5점 만점)")
    crit = [("접근성", 4, 3), ("사용 면적", 3, 5), ("안전 통제", 5, 2), ("공역 여건", 2, 4), ("비용", 3, 4)]
    X = lambda v: 1000 + (v - 1) * 160
    for v in range(1, 6):
        els += [T(p, X(v) - 40, 322, 80, 36, str(v), fs=24, color=MUT, weight=700, align="center", lh=1.2, step=1, anim="fade"),
                S(p, X(v) - 1, 364, 2, 440, GRY2, shape="rect", radius=0, step=1, anim="fade")]
    hot = 2
    yk = lambda k: 388 + k * 86
    els.append(S(p, 640, yk(hot) - 8, 1140, 72, "#FDEBDD", radius=12, step=4, anim="wipe", dur=0.5))
    for k, (nm, a, b) in enumerate(crit):
        y = yk(k)
        els += [T(p, 660, y, 260, 56, nm, fs=28, color=INK, weight=700, valign="middle", lh=1.2, step=1, anim="fade", delay=k * 0.06),
                S(p, min(X(a), X(b)), y + 25, abs(X(a) - X(b)), 6, GRY, shape="rect", radius=0, step=3, anim="wipe", dur=0.4, delay=0.2 + k * 0.08),
                S(p, X(b) - 22, y + 6, 44, 44, NAVY, shape="diamond", step=2, anim="pop", dur=0.35, delay=k * 0.08),
                S(p, X(a) - 19, y + 9, 38, 38, ORG, shape="ellipse", step=3, anim="pop", dur=0.35, delay=k * 0.08)]
    els += [T(p, 660, 808, 700, 40, '<span style="color:#E8590C">●</span> 가 후보지 &nbsp;&nbsp; <span style="color:#0B1B33">◆</span> 나 후보지 &nbsp;&nbsp; 선 길이 = 점수 차', fs=26, color=INK, weight=800, valign="middle", lh=1.2, step=2, anim="fade"),
            T(p, X(5) + 30, yk(hot) + 2, 130, 52, "3점 차", fs=26, color=ORG, weight=900, valign="middle", lh=1.2, step=4, anim="fade", delay=0.3)]
    els += D.band(p, "거미줄은 모양을 보게 하고, 점 두 개는 차이를 보게 합니다", 5)
    return D.slide("dumbbell", els, D.light_bg(n),
        "[말할 내용] 기준 자료도 방사 그래프에 ‘정확한 수치 비교가 필요하면 막대가 낫다’고 적었다. 후보지 비교처럼 결정을 내려야 하는 자리에서는 기준마다 한 줄, 그 위에 점 두 개를 찍는다 — 선의 길이가 곧 차이다.\n[클릭] 1 눈금 · 기준 이름, 2 나 후보지(남색 마름모), 3 가 후보지(주황 원) + 잇는 선, 4 차이가 가장 큰 줄 강조, 5 결론 띠.\n"
        "[색만으로 나누지 않기] 두 후보지를 색(주황 · 남색)과 모양(원 · 마름모)으로 함께 구분했다 — 기준 자료 04 산점도의 처방(동그라미 · 세모 · 네모로도 구분)을 가져옴.\n"
        "[주의] 점수 · 후보지는 모두 가상이다. 실제 드론 교육장 후보지 검토 자료가 아니다.\n"
        "[그 이상 = 우리 판단] 방사 그래프를 이 그림(덤벨 · 점 그림)으로 바꾸는 것. 같은 눈금 위 위치로 읽는 것이 넓이 · 각도보다 정확하다는 003 회차의 근거(Cleveland & McGill 1984 · 검색 요약)를 따랐다.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 12 · 13 색 빼기 검사(모핑)
def color_slide(sid, mono, kicker, title, band, notes):
    def fn(n, N):
        p = "cl"; G = (lambda c: gray(c)) if mono else (lambda c: c)
        els = D.chrome(n, N, kicker) + [dict(id="cl-h1", type="text", x=110, y=116, w=1700, h=90, html=title, fs=54, color=NAVY, weight=800, lh=1.2)]
        bad = ["#D9342B", "#2E9E4F", "#B5651D"]; good = [ORG, SKY, NAVY]
        vals = [[30, 45, 60, 80], [70, 62, 55, 50], [45, 50, 48, 58]]; names = ["가 과정", "나 과정", "다 과정"]
        for side, (cx, cols) in enumerate([(110, bad), (990, good)]):
            els += [dict(id="cl-card%d" % side, type="shape", x=cx, y=240, w=820, h=470, shape="round", fill=WHITE, radius=18, stroke=NAVY if side else LINE, sw=3 if side else 2, html=""),
                    dict(id="cl-cap%d" % side, type="text", x=cx + 30, y=258, w=760, h=40, html=["색으로만 나눈 그래프", "색 + 선 종류 + 모양 + 이름으로 나눈 그래프"][side], fs=26, color=ORG if side else MUT, weight=800, lh=1.2)]
            x0, y0, w, h = cx + 60, 330, 520, 320
            X = lambda i: round(x0 + i * w / 3); Y = lambda v: round(y0 + h - (v - 20) / 70 * h)
            els.append(dict(id="cl-ax%d" % side, type="shape", x=x0, y=y0 + h, w=w, h=3, shape="rect", fill=MUT, radius=0, html=""))
            for k in range(3):
                pts = [(X(i), Y(v)) for i, v in enumerate(vals[k])]; c = G(cols[k])
                els += poly(p, pts, c, sw=6 if not side else (6, 6, 9)[k], dash=bool(side and k == 1), anim=None, ids="cl-l%d%d" % (side, k))
                if side:
                    for i, (px, py) in enumerate(pts):
                        els.append(dict(id="cl-m%d%d" % (k, i), type="shape", x=px - 15, y=py - 15, w=30, h=30, shape=("ellipse", "diamond", "rect")[k], fill=c, radius=0, html=""))
                    ly = pts[-1][1] - 22 + (0, 10, -14)[k]
                    els.append(dict(id="cl-n%d" % k, type="text", x=pts[-1][0] + 30, y=ly, w=190, h=44, html=names[k], fs=26, color=c, weight=800, lh=1.3))
                else:
                    els += [dict(id="cl-q%d" % k, type="shape", x=cx + 630, y=392 + k * 56, w=28, h=28, shape="rect", fill=c, radius=4, html=""),
                            dict(id="cl-qn%d" % k, type="text", x=cx + 668, y=384 + k * 56, w=140, h=44, html=names[k], fs=24, color=INK, weight=600, lh=1.4)]
        if not mono:
            els += [T(p, 110, 726, 470, 130, '<span data-count="20">20</span><span style="font-size:.4em">명 중 1명</span>', fs=116, color=ORG, weight=900, lh=1.1, step=1, anim="fade", dur=0.4),
                    T(p, 610, 738, 1200, 50, "기준 자료가 든 국내 남성의 색약 비율 — 남성 80명이면 4명꼴", fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=0.2),
                    T(p, 610, 796, 1200, 60, "색만으로 정보를 나누면 이분들에게는 왼쪽 그래프의 선이 구분되지 않습니다.", fs=24, color=MUT, weight=600, lh=1.4, step=1, anim="fade", delay=0.3)]
        else:
            els += [D.tag(p, 110, 740, 330, "× 어느 선인지 알 수 없음", fill="#B23A2E", step=1, anim="pop", dur=0.4),
                    D.tag(p, 990, 740, 330, "○ 색 없이도 그대로 읽힘", fill=NAVY, step=1, anim="pop", dur=0.4, delay=0.3),
                    T(p, 110, 796, 1700, 60, "검사 방법: 그림을 회색(흑백)으로 바꿔 본다 → 선 · 조각 · 범례를 여전히 짝지을 수 있으면 통과. 흑백 인쇄 유인물에도 같은 검사가 된다.", fs=24, color=MUT, weight=600, lh=1.4, step=1, anim="fade", delay=0.5)]
        els += D.band(p, band, 2)
        return D.slide(sid, els, D.light_bg(n), notes, trEase="inout")
    return fn

D.add(color_slide("color-a", False, "색 빼기 검사 ① — 색이 있을 때", "두 그래프 모두 색이 있을 때는 멀쩡해 보입니다",
    "다음 장으로 넘기면 — 같은 그림에서 색만 뺍니다",
    "[말할 내용] 왼쪽은 표 계산 프로그램이 그려 주는 대로 색(빨강 · 초록 · 갈색)과 범례로만 나눈 그래프, 오른쪽은 색에 선 종류(실선 · 점선 · 굵은 선) · 점 모양(원 · 마름모 · 네모) · 선 끝 이름을 더한 그래프다. 지금은 둘 다 읽힌다.\n[클릭] 1 색약 비율(기준 자료의 숫자), 2 결론 띠 → 다음 장(모핑으로 색이 빠짐).\n"
    "[화면의 숫자] ‘20명 중 1명’은 기준 자료(차트 처방 25) 머리의 ‘1/20 국내 남성 색약 비율’ · ‘우리나라 남성 20명 중 1명은 색약’을 그대로 옮긴 것(원문 확인). 기준 자료는 이 숫자의 출처를 밝히지 않았다 — [확인 필요].\n[참고 통계 — 검색 요약 · 화면에는 넣지 않음] 질병관리청 국가건강정보포털 「색각이상」: 국내 남성 5.9% · 여성 0.4%(서양은 남성 8% · 여성 0.5%). 이 환경에서 그 페이지가 열리지 않아 검색 결과의 인용으로만 확인했다. 5.9% 는 약 17명 중 1명이라 기준 자료의 1/20 과 비슷한 크기다. 007 회차도 같은 까닭으로 이 숫자를 화면에 넣지 않았다.\n"
    "[계산] 80 ÷ 20 = 4명. 단순 나눗셈이며 실제 교육생 통계가 아니다.\n[용어] 질병관리청은 ‘색맹’ 대신 ‘색각이상’을 쓰도록 권한다(검색 요약).\n" + SRCNOTE))
D.add(color_slide("color-b", True, "색 빼기 검사 ② — 색을 빼면", "회색으로 바꾸면 왼쪽은 읽을 수 없고, 오른쪽은 그대로입니다",
    "색은 마지막에 얹는 것 — 선 종류 · 모양 · 이름으로 먼저 나누고 색을 더합니다",
    "[말할 내용] 앞 장과 같은 그림에서 색만 뺐다(각 색을 밝기만 남긴 회색으로 바꿈). 왼쪽은 세 선의 밝기가 비슷해 범례와 짝지을 수 없다. 오른쪽은 선 종류 · 점 모양 · 이름이 남아 그대로 읽힌다.\n[클릭] 1 판정 꼬리표 + 검사 방법, 2 결론 띠.\n"
    "[한계] 회색으로 바꾸는 것은 색각이상을 그대로 흉내 낸 것이 아니다(색각이상은 대부분 색을 전혀 못 보는 것이 아니라 일부 색의 구분이 어렵다). ‘색이 없어도 읽히는가’를 보는 가장 엄격하고 쉬운 간이 검사로 쓴다 — [우리 판단]. 흑백 인쇄 유인물 점검도 겸한다.\n"
    "[색 묶음 참고 — 검색 요약] 색각이상을 고려한 여덟 색 묶음으로 Okabe · Ito 의 ‘Color Universal Design’ 색이 널리 인용된다(주황 #E69F00 · 하늘 #56B4E9 · 청록 #009E73 · 노랑 #F0E442 · 파랑 #0072B2 · 주홍 #D55E00 · 자주 #CC79A7 · 검정). 2차 자료의 표기이며 원문은 확인하지 못함. 이 교안은 주황 + 남색(파랑 계열) 두 색만 쓴다.\n"
    "[만드는 법] 앞 장을 복제해 색만 회색으로 바꾸고 장 넘김을 모핑으로 — 도형 · 글자 색이 이어 변한다(선 요소의 색은 넘기는 순간 바뀜). 007 회차가 ‘엔진에 없는 효과’로 적은 「그림의 흑백 전환을 클릭으로」를 지금 엔진의 모핑으로 풀었다.\n" + BASE + "\n" + SRCNOTE))


# ------------------------------------------------------------------ 14 25에 없는 다섯
@D.add
def beyond(n, N):
    p = "by"; els = D.chrome(n, N, "그 이상 — 기준 자료의 25가지에 없는 것") + [D.H1(p, "25가지에 없지만 우리 발표에 더 자주 맞는 다섯 가지")]
    cards = [("기울기 그림", "전 · 후 두 시점에<br>누가 오르고<br>누가 내렸나", "교육 전 · 후 점수"), ("작은 여러 그림", "선이 많을 때<br>같은 눈금의 작은<br>그림 여러 개로", "센터별 월 추이"),
             ("일정 막대(간트)", "준비 일정처럼<br>기간이 겹치는<br>일을 보일 때", "지정 준비 일정"), ("사람 수 점", "‘24명 중 5명’처럼<br>사람을 세어<br>보일 때", "미수료 인원"), ("큰 숫자 하나", "말할 값이<br>하나뿐일 때<br>(003 회차 11장)", "훈련 참여율")]
    for k, (t, d, ex) in enumerate(cards):
        x = 110 + k * 344; st = k + 1
        els += [D.card(p, x, 240, 324, 610, step=st, anim="rise", dur=0.55),
                T(p, x + 22, 520, 290, 50, t, fs=32, color=NAVY, weight=800, lh=1.2, step=st, anim="fade", delay=0.15),
                S(p, x + 22, 578, 280, 2, GRY2, shape="rect", radius=0, step=st, anim="fade", delay=0.15),
                T(p, x + 22, 596, 290, 130, d, fs=25, color=INK, weight=500, lh=1.45, step=st, anim="fade", delay=0.2),
                T(p, x + 22, 744, 280, 36, "쓰는 곳", fs=24, color=MUT, weight=800, lh=1.3, step=st, anim="fade", delay=0.25),
                T(p, x + 22, 782, 280, 48, ex, fs=25, color=NAVY, weight=800, align="center", valign="middle", fill=PALE, radius=24, pad=0, lh=1.0, step=st, anim="fade", delay=0.3)]
        ax, ay = x + 32, 276   # 작은 그림 자리 260 × 220
        if k == 0:
            els += [S(p, ax + 40, ay, 3, 210, GRY, shape="rect", radius=0, step=st, anim="fade"), S(p, ax + 220, ay, 3, 210, GRY, shape="rect", radius=0, step=st, anim="fade")]
            els += poly(p, [(ax + 41, ay + 60), (ax + 221, ay + 90)], GRY, sw=4, step=st, dur=0.5, d0=0.2)
            els += poly(p, [(ax + 41, ay + 120), (ax + 221, ay + 140)], GRY, sw=4, step=st, dur=0.5, d0=0.3)
            els += poly(p, [(ax + 41, ay + 180), (ax + 221, ay + 30)], ORG, sw=7, step=st, dur=0.6, d0=0.5)
            els += [S(p, ax + 209, ay + 18, 24, 24, ORG, shape="ellipse", step=st, anim="pop", dur=0.3, delay=1.0)]
        elif k == 1:
            hs = [[50, 80, 60, 100], [90, 70, 50, 40], [40, 60, 110, 130]]
            for g in range(3):
                bx = ax + g * 90
                els.append(S(p, bx, ay + 190, 74, 2, MUT, shape="rect", radius=0, step=st, anim="fade"))
                for j, hh in enumerate(hs[g]):
                    els.append(S(p, bx + j * 19, ay + 190 - hh, 15, hh, ORG if g == 2 else GRY, shape="rect", radius=2, step=st, anim="rise", dur=0.4, delay=round(0.15 + g * 0.15 + j * 0.04, 2)))
        elif k == 2:
            for j, (bx, bw) in enumerate([(0, 110), (60, 120), (150, 70), (190, 70)]):
                els.append(S(p, ax + bx, ay + 20 + j * 48, bw, 30, ORG if j == 2 else GRY, shape="rect", radius=6, step=st, anim="wipe", dur=0.45, delay=0.15 + j * 0.15))
            els.append(S(p, ax + 150, ay + 4, 2, 200, NAVY, shape="rect", radius=0, step=st, anim="fade", delay=0.8))
        elif k == 3:
            for j in range(24):
                r, c = divmod(j, 6)
                els.append(S(p, ax + 8 + c * 42, ay + 20 + r * 46, 30, 30, ORG if j < 5 else GRY, shape="ellipse", step=st, anim="pop", dur=0.25, delay=round(0.1 + j * 0.03, 2)))
        else:
            els.append(T(p, x + 12, ay + 30, 300, 150, '<span data-count="95">95</span><span style="font-size:.45em">%</span>', fs=110, color=ORG, weight=900, align="center", lh=1.1, step=st, anim="fade", dur=0.4))
    els.append(T(p, 110, 858, 1700, 36, "작은 그림은 모양만 보이는 견본입니다 (" + FAKE + ")", fs=24, color=MUT, weight=600, lh=1.2, step=1, anim="fade", delay=0.5))
    els += D.band(p, "그래프 이름을 늘리는 것이 아니라, 하고 싶은 말에 더 가까운 모양을 고릅니다", 6, y=908)
    return D.slide("beyond", els, D.light_bg(n),
        "[말할 내용] 기준 자료의 대표 그래프 25가지는 웹 서비스 화면에서 고른 것이라, 교육 · 보고 발표에 자주 맞는 몇 가지가 빠져 있다. 다섯 가지를 더한다.\n[클릭] 1~5 카드, 6 결론 띠.\n"
        "[언제] ① 기울기 그림: 교육 전 · 후 점수, 지난해 · 올해처럼 두 시점. ② 작은 여러 그림: 5장(선이 많을 때)의 또 다른 답 — 센터마다 작은 그림 하나, 눈금은 모두 같게. ③ 일정 막대: 지정 준비 일정 · 120분 진행. ④ 사람 수 점: 100칸(와플)과 같은 원리지만 ‘명’ 그대로 센다. ⑤ 큰 숫자 하나: 003 회차 11장.\n"
        "[대조] 원자료 charts.csv 의 Best Chart Type 25행과 사이트 카드 25장에 위 다섯 가지 이름은 없다(직접 대조). 다만 csv 의 보조 칸에는 01 꺾은선의 ‘점 4개 미만이면 숫자 카드’, 19 와플의 Pictogram 처럼 닿아 있는 것이 있다.\n"
        "[우리 판단] 다섯 가지를 고른 것 · ‘더 자주 맞는다’는 평가는 우리 업무 기준이다. 도식 고르기는 `.claude/skills/taestep/diagram.md` 의 표와 함께 본다.\n" + SRCNOTE)


# ------------------------------------------------------------------ 15 쓰지 않는 여섯
@D.add
def dont(n, N):
    p = "dn"; els = D.chrome(n, N, "하지 말 것 — 발표 화면에서") + [D.H1(p, "발표 화면에서 쓰지 않는 여섯 가지와, 대신 쓰는 것")]
    rows = [("22 · 3D 그래프", "평면으로 같은 말을 할 수 있다", "평면 막대 · 꺾은선"), ("16 · 관계망", "점과 선이 엉켜 화면에서 못 읽는다", "조직도 · ‘가—나 연결’ 목록"),
            ("24 · 낱말 구름", "글자 크기로는 수를 견줄 수 없다", "자주 나온 말 순위 막대"), ("20 · 선버스트", "바깥 고리의 작은 조각이 안 보인다", "큰 분류 막대 + 들여쓴 목록"),
            ("23 · 실시간 그래프", "움직이는 동안은 값을 읽지 못한다", "멈춘 한 순간 + 기준 시각"), ("15 · 봉(캔들) 그래프", "금융 전용 — 일반 청중에게 낯설다", "꺾은선")]
    for k, (nm, why, alt) in enumerate(rows):
        r, c = divmod(k, 2); x = 110 + c * 870; y = 240 + r * 208; st = r + 1; d = c * 0.15
        els += [D.card(p, x, y, 830, 188, step=st, anim="rise", dur=0.55, delay=d),
                T(p, x + 28, y + 18, 780, 46, '<span style="text-decoration:line-through">' + nm + "</span>", fs=30, color=MUT, weight=800, lh=1.2, step=st, anim="fade", delay=d + 0.1),
                T(p, x + 28, y + 70, 780, 40, why, fs=25, color=INK, weight=500, lh=1.3, step=st, anim="fade", delay=d + 0.15),
                T(p, x + 28, y + 122, 100, 46, "대신", fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=ORG, radius=23, pad=0, lh=1.0, step=st, anim="pop", dur=0.35, delay=d + 0.3),
                T(p, x + 144, y + 122, 660, 46, alt, fs=28, color=NAVY, weight=800, valign="middle", lh=1.2, step=st, anim="fade", delay=d + 0.35)]
    els += D.band(p, "화면에서 값을 읽을 수 없는 그래프는 그림 장식입니다 — 읽히는 모양으로 바꿉니다", 4, y=880)
    return D.slide("dont", els, D.light_bg(n),
        "[말할 내용] 3장에서 ‘안 씀’으로 나눈 여섯 가지다. 까닭과 대신 쓸 것은 대부분 기준 자료의 ‘피할 때’ · ‘누구나 보게 하려면’에 이미 들어 있다.\n[클릭] 1 · 2 · 3 줄(두 개씩), 4 결론 띠.\n"
        "[기준 자료에서] 22 3D: 2D 로도 보여 줄 수 있으면 피하고 2D 판과 숫자 표를 반드시 함께(단독 사용 금물). 16 관계망: 화면 읽어 주는 프로그램으로 이해가 거의 불가능 — ‘A—B 연결’ 목록 표를 반드시(단독 사용 금물). 24 낱말 구름: 글자 크기는 부정확 — 자주 나온 단어 순위 목록을 함께. 20 선버스트: 2단계를 넘으면 바깥 고리가 잘 안 보임 — %가 붙은 들여쓰기 목록. 23 실시간: 멈춤/재생 단추 · 지금 값을 큰 글씨로. 15 봉: 금융이 아닌 일반 청중에게는 꺾은선이 낫다.\n"
        "[우리 판단] 기준 자료는 ‘함께 두라’고 했고, 이 교안은 발표 화면에 한해 ‘대신 쓰라’로 한 걸음 더 갔다. 문서 · 웹 화면에서는 기준 자료대로 표를 곁들여 쓸 수 있다.\n" + BASE + "\n" + SRCNOTE)


# ------------------------------------------------------------------ 16 지시어
@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "TAESTEP 에서 — 이렇게 시킵니다") + [D.H1(p, "그래프를 시킬 때 그대로 쓰는 지시어 여섯 개")]
    cmds = ["선이 많으니 라 센터만 주황, 나머지는 회색 · 이름은 선 끝에",
            "통과율은 100칸으로 채우고, 숫자는 0에서 세어 올라가게",
            "지표 네 개는 불릿으로 — 목표 선 넣고 못 미친 줄만 색",
            "단계별 인원은 가로 막대로, 가장 많이 빠진 곳만 색",
            "예산 증감은 폭포로 — 시작 → 늘어난 것 → 줄어든 것 → 끝",
            "색 빼기 검사 해 줘 — 회색으로 바꿔도 읽히는지"]
    for k, c in enumerate(cmds):
        r, col = divmod(k, 2); x = 110 + col * 870; y = 240 + r * 146
        els.append(D.code(p, x, y, 830, 124, "“" + c + "”", fs=26, valign="middle", step=r + 1, anim="rise", dur=0.5, delay=col * 0.12))
    els.append(T(p, 110, 692, 1700, 44, "그래프 한 장을 만드는 차례", fs=28, color=NAVY, weight=800, step=4, anim="fade"))
    seq = ["말 정하기", "처방에서 고르기", "발표용으로 고치기", "색 빼기 검사", "클릭 차례"]
    for k, t in enumerate(seq):
        x = 110 + k * 344
        els.append(T(p, x, 748, 300, 62, t, fs=26, color=WHITE if k in (2, 3) else INK, weight=800, align="center", valign="middle", fill=(ORG if k in (2, 3) else GRY2), radius=31, pad=0, lh=1.0, step=4, anim="pop", dur=0.4, delay=k * 0.1))
        if k < 4: els.append(T(p, x + 300, 748, 44, 62, "›", fs=40, color=MUT, weight=800, align="center", valign="middle", lh=1.0, step=4, anim="fade", delay=0.1 + k * 0.1))
    els.append(T(p, 110, 822, 1700, 40, "주황 두 칸이 이 교안에서 더한 것 — 나머지 세 칸은 003 · 007 회차에 있습니다.", fs=24, color=MUT, weight=600, step=4, anim="fade", delay=0.5))
    els += D.band(p, "그래프 이름을 몰라도 됩니다 — ‘하고 싶은 말’과 숫자를 주시면 처방은 제가 고릅니다", 5, y=884)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1~3 지시어(두 개씩), 4 만드는 차례, 5 결론 띠.\n[TAESTEP 재료] 이 교안의 시연은 모두 지금 엔진에 있는 요소로 그렸다 — 네모 · 원 · 마름모 도형, 선 요소, 글 안의 data-count, 등장 효과 rise · drop · wipe · pop · fade, 장 넘김 morph(색이 이어 변함). 새 엔진 기능은 넣지 않았다.\n"
        "[차트 요소로 되는 것] 세로 · 가로 막대, 꺾은선(한 줄), 원형, 도넛 + 강조 항목(hi). 100칸 · 불릿 · 깔때기 · 폭포 · 색 격자 · 점 두 개 · 여러 줄 꺾은선은 도형으로 그린다(생성기 `tools/ref-daily/r013_chart_rx_plus.py` 의 각 함수가 견본).\n" + SRCNOTE)


# ------------------------------------------------------------------ 17 출처
@D.add
def sources(n, N):
    p = "sr"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "읽은 것과 읽지 못한 것")]
    rows = [("원문 확인", "디자인스킨 허브 「차트 처방 25」 design.duonhub.kr/charts.html (미래이음연구소) — 기준 자료", ORG),
            ("원문 확인", "GitHub nextlevelbuilder/ui-ux-pro-max-skill · charts.csv 25행 — 기준 자료가 밝힌 원자료", ORG),
            ("검색 요약", "질병관리청 「색각이상」 국내 남성 5.9% · 여성 0.4% — 노트에만(화면은 기준 자료의 1/20)", NAVY),
            ("검색 요약", "Okabe · Ito ‘Color Universal Design’ 여덟 색 묶음(2차 자료의 표기)", NAVY),
            ("앞 회차", "레퍼런스 007(같은 자료의 도감 25장) · 003(고르기 · 덜어내기 · 차례로 보여 주기)", NAVY),
            ("우리 기준", "자주 9 · 가끔 10 · 안 씀 6 나누기 · 발표용으로 고친 내용 · 25에 없는 다섯 가지 · 색 빼기 검사", MUT)]
    for k, (kind, t, c) in enumerate(rows):
        y = 240 + k * 100
        els += [D.tag(p, 110, y + 18, 190, kind, fill=c, step=1, anim="fade", delay=k * 0.06),
                T(p, 330, y, 1480, 76, t, fs=27, color=INK, weight=600, valign="middle", lh=1.35, step=1, anim="fade", delay=0.05 + k * 0.06),
                S(p, 110, y + 86, 1700, 2, GRY2, shape="rect", radius=0, step=1, anim="fade", delay=k * 0.06)]
    els.append(T(p, 110, 846, 1700, 40, "그래프의 숫자 · 센터 · 후보지 · 예산은 모두 시연용 가상 자료입니다. 실제 실적 · 검토 자료가 아닙니다.", fs=24, color=ORG, weight=700, step=1, anim="fade", delay=0.5))
    els += D.band(p, "기준 자료의 처방 문장은 줄여 옮겼습니다 — 자세한 원문은 기준 사이트에서 봅니다", 2, y=900)
    return D.slide("sources", els, D.light_bg(n),
        "[출처 주소]\n- https://design.duonhub.kr/charts.html (2026-12-25 읽음)\n- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (src/ui-ux-pro-max/data/charts.csv · 사이트 표기 MIT License — 라이선스 파일은 확인하지 않음)\n"
        "- 질병관리청 국가건강정보포털 색각이상: https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=1469 (검색 요약)\n"
        "- Okabe · Ito 색 묶음: https://siegal.bio.nyu.edu/color-palette/ 등 2차 자료(검색 요약)\n"
        "[확인하지 못한 것] 기준 사이트의 다른 쪽(디자인 처방전 · 폰트 페어링 · 용어집), 원자료 저장소의 라이선스 파일, 질병관리청 원문 페이지, Okabe · Ito 원문, 기준 자료가 쓴 ‘1/20’의 원 통계.\n"
        "[저작권 메모] 기준 사이트의 카드 문장은 그대로 옮기지 않고 줄여서 출처와 함께 적었다. 그림 견본(SVG)은 가져오지 않았고 시연은 모두 새로 그렸다.\n" + SRCNOTE)


if __name__ == "__main__":
    D.save()
