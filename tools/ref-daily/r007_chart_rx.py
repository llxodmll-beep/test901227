#!/usr/bin/env python3
# 레퍼런스 007 · 차트 처방 25 — 2026-12-25 (사용자 요청: design.duonhub.kr 의 레퍼런스를 내 것으로)
# 갈래 D(숫자 · 그래프 · 도식). 상황 25가지 도감 — 고르기 · 덜어내기 · 차례로 보여 주기는 레퍼런스 003 이 맡는다.
# 견본 그림(taestep/media/dref/ch-*.jpg)은 이 파일의 SVG 로 그린다. 견본 속 모양 · 숫자는 모두 가상이다.
# 주의: 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import math, sys
from dlib import *

D = Deck("007", "레퍼런스 007 · 차트 처방 25 — 상황에 맞는 그래프와 누구나 읽게 하는 법",
         "상황 25가지 · 이럴 때 · 피할 때 · 색에 기대지 않고 읽히게", "레퍼런스 007 · 차트 처방 25")
T, S, L = D.T, D.S, D.L
BG = "#F4F6FA"; G = "#A9B4C6"; G2 = "#D5DCE8"; O = "#E8590C"; DK = "#4A5A75"; AMB = "#B45309"
SRCNOTE = ("[확인 범위] 상황 25가지와 그래프 이름, 좋을 때 · 피할 때 · 읽기 쉬움 등급은 디자인스킨 허브 「차트 처방 25」(2026-12-25 페이지 원문 확인)를 따르고 문장은 새로 썼다. "
           "「우리 자료 예」와 결론 띠는 우리 판단. 견본 그림의 모양 · 숫자는 모두 가상.")

# ---------------- 견본 그림(SVG) ----------------
W, H = 500, 190
def svg(inner, w=W, h=H, bg=BG):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" style="position:absolute;left:0;top:0"><rect width="%d" height="%d" fill="%s"/>%s</svg>' % (w, h, w, h, w, h, bg, inner)
def pl(pts, c, sw=5, dash="", fill="none", op=1):
    return '<polyline points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" %s opacity="%s"/>' % (
        " ".join("%.1f,%.1f" % p for p in pts), fill, c, sw, ('stroke-dasharray="%s"' % dash) if dash else "", op)
def rc(x, y, w, h, c, r=4, op=1, st="", sw=0):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" fill="%s" opacity="%s" %s/>' % (x, y, w, h, r, c, op, ('stroke="%s" stroke-width="%s"' % (st, sw)) if st else "")
def ci(x, y, r, c, st="", sw=0, op=1):
    return '<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" opacity="%s" %s/>' % (x, y, r, c, op, ('stroke="%s" stroke-width="%s"' % (st, sw)) if st else "")
def ln(x1, y1, x2, y2, c, sw=3, dash=""):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round" %s/>' % (x1, y1, x2, y2, c, sw, ('stroke-dasharray="%s"' % dash) if dash else "")
def base(y=160, x1=40, x2=460):
    return ln(x1, y, x2, y, G2, 3)
def wedge(cx, cy, r, a0, a1, c, r0=0):
    def P(a, rr): return (cx + rr * math.sin(math.radians(a)), cy - rr * math.cos(math.radians(a)))
    big = 1 if a1 - a0 > 180 else 0
    x0, y0 = P(a0, r); x1, y1 = P(a1, r)
    if r0:
        x2, y2 = P(a1, r0); x3, y3 = P(a0, r0)
        d = "M%.1f,%.1f A%s,%s 0 %d 1 %.1f,%.1f L%.1f,%.1f A%s,%s 0 %d 0 %.1f,%.1f Z" % (x0, y0, r, r, big, x1, y1, x2, y2, r0, r0, big, x3, y3)
    else:
        d = "M%.1f,%.1f L%.1f,%.1f A%s,%s 0 %d 1 %.1f,%.1f Z" % (cx, cy, x0, y0, r, r, big, x1, y1)
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (d, c, BG)
def tx(x, y, s, fs=24, c=DK, w=700, anchor="middle"):
    return '<text x="%.1f" y="%.1f" font-family="Pretendard" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (x, y, fs, w, c, anchor, s)

def g_line():
    ys = [128, 118, 122, 98, 104, 76, 60, 44]; pts = [(50 + i * 57, y) for i, y in enumerate(ys)]
    return base() + pl(pts, O, 6) + "".join(ci(x, y, 7, BG, O, 4) for x, y in pts)
def g_forecast():
    ys = [126, 116, 120, 100, 92]; pts = [(50 + i * 57, y) for i, y in enumerate(ys)]
    f = [(278, 92), (335, 78), (392, 66), (450, 52)]
    band = [(278, 92), (335, 64), (392, 42), (450, 20), (450, 86), (392, 90), (335, 94)]
    return base() + '<polygon points="%s" fill="%s" opacity=".22"/>' % (" ".join("%d,%d" % p for p in band), O) + pl(pts, DK, 6) + pl(f, O, 6, "4 11") + ci(278, 92, 7, BG, DK, 4)
def g_anomaly():
    ys = [112, 106, 114, 108, 34, 110, 104, 112]; pts = [(50 + i * 57, y) for i, y in enumerate(ys)]
    return base() + pl(pts, G, 6) + ci(pts[4][0], 34, 20, "none", O, 5) + ci(pts[4][0], 34, 8, O)
def g_bar():
    vs = [70, 96, 128, 84, 106]; out = base()
    for i, v in enumerate(vs): out += rc(68 + i * 78, 160 - v, 50, v, O if i == 2 else G)
    return out
def g_radar():
    cx, cy, R = 250, 98, 78; out = ""
    def P(k, r): a = math.radians(k * 60); return (cx + r * math.sin(a), cy - r * math.cos(a))
    for r in (R, R * .66, R * .33): out += '<polygon points="%s" fill="none" stroke="%s" stroke-width="2"/>' % (" ".join("%.1f,%.1f" % P(k, r) for k in range(6)), G2)
    for k in range(6): out += ln(cx, cy, *P(k, R), G2, 2)
    a = [.55, .7, .5, .62, .48, .66]; b = [.9, .6, .82, .5, .78, .88]
    out += '<polygon points="%s" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="4" stroke-dasharray="3 8" stroke-linecap="round"/>' % (" ".join("%.1f,%.1f" % P(k, R * a[k]) for k in range(6)), G, DK)
    out += '<polygon points="%s" fill="%s" fill-opacity=".22" stroke="%s" stroke-width="5" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % P(k, R * b[k]) for k in range(6)), O, O)
    return out
def g_pie():
    return wedge(250, 95, 80, 0, 187, O) + wedge(250, 95, 80, 187, 266, G) + wedge(250, 95, 80, 266, 320, "#C2CAD8") + wedge(250, 95, 80, 320, 360, G2) + tx(292, 106, "52%", 28, "#FFFFFF", 800)
def g_waffle():
    out = ""; n = 0
    for c in range(20):
        for r in range(5):
            n += 1; out += rc(62 + c * 19, 150 - r * 19 - 16, 15, 15, O if n <= 68 else G2, 3)
    return out + tx(250, 48, "68%", 32, O, 800)
def g_scatter():
    pts = [(70, 140), (92, 128), (110, 134), (130, 116), (150, 122), (172, 104), (190, 112), (212, 96), (234, 100), (252, 84), (274, 90), (296, 72), (318, 78), (338, 62), (360, 66), (384, 50), (408, 54), (432, 38)]
    return base() + ln(40, 20, 40, 160, G2, 3) + "".join(ci(x, y, 8, G) for x, y in pts) + ci(330, 132, 11, O) + ci(330, 132, 22, "none", O, 4)
def g_box():
    out = base()
    for i, (lo, q1, m, q3, hi) in enumerate([(140, 118, 100, 84, 60), (126, 96, 74, 58, 30), (150, 130, 116, 100, 82)]):
        x = 110 + i * 140; c = O if i == 1 else G
        out += ln(x, lo, x, hi, DK if i != 1 else O, 3) + ln(x - 16, lo, x + 16, lo, DK if i != 1 else O, 3) + ln(x - 16, hi, x + 16, hi, DK if i != 1 else O, 3) + rc(x - 34, q3, 68, q1 - q3, c, 4) + ln(x - 34, m, x + 34, m, "#FFFFFF", 4)
    return out + ci(250, 16, 6, "none", O, 3)
def g_heat():
    v = [[1, 2, 2, 3, 5, 6, 4, 2, 1, 1], [1, 2, 4, 6, 8, 9, 7, 4, 2, 1], [1, 1, 3, 5, 7, 8, 6, 3, 2, 1], [0, 1, 1, 2, 3, 4, 3, 2, 1, 0]]
    out = ""
    for r in range(4):
        for c in range(10): out += rc(56 + c * 39, 22 + r * 37, 35, 33, O, 4, 0.08 + v[r][c] * 0.1)
    return out
def g_map():
    polys = [("70,40 160,28 190,78 130,112 62,92", .25), ("160,28 270,22 292,70 190,78", .5), ("270,22 380,30 402,84 292,70", .2), ("380,30 440,56 432,120 402,84", .35),
             ("62,92 130,112 150,162 70,160", .4), ("130,112 190,78 292,70 300,140 150,162", 1), ("292,70 402,84 432,120 380,164 300,140", .3)]
    out = "".join('<polygon points="%s" fill="%s" opacity="%s" stroke="%s" stroke-width="4" stroke-linejoin="round"/>' % (p, O if a == 1 else DK, a if a < 1 else 1, BG) for p, a in polys)
    return out
def g_funnel():
    ws = [380, 290, 200, 120]; out = ""
    for i, w in enumerate(ws): out += rc(250 - w / 2, 18 + i * 40, w, 32, O if i == 3 else G, 6)
    return out
def g_sankey():
    def band(x1, y1, x2, y2, w, c, op):
        return '<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="%s" stroke-width="%d" opacity="%s"/>' % (x1, y1, (x1 + x2) // 2, y1, (x1 + x2) // 2, y2, x2, y2, c, w, op)
    out = band(70, 62, 430, 40, 44, O, .55) + band(70, 100, 430, 96, 26, DK, .3) + band(70, 128, 430, 146, 30, DK, .3)
    out += rc(54, 38, 16, 108, DK, 3) + rc(430, 18, 16, 44, O, 3) + rc(430, 83, 16, 26, DK, 3) + rc(430, 131, 16, 30, DK, 3)
    return out
def g_process():
    xs = [70, 190, 310, 430]; out = ""
    out += ln(92, 95, 168, 95, G, 5) + ln(212, 95, 288, 95, O, 14) + ln(332, 95, 408, 95, G, 5)
    out += '<path d="M190,73 C190,20 430,20 430,73" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' % G
    for i, x in enumerate(xs): out += rc(x - 24, 71, 48, 48, DK if i != 2 else O, 10)
    return out
def g_gauge():
    out = wedge(250, 150, 118, -90, 90, G2, 84) + wedge(250, 150, 118, -90, 58, O, 84)
    a = math.radians(58); out += ln(250, 150, 250 + 96 * math.sin(a), 150 - 96 * math.cos(a), DK, 7) + ci(250, 150, 12, DK)
    return out + tx(250, 128, "82%", 30, DK, 800)
def g_bullet():
    out = ""
    for i, (v, t) in enumerate([(300, 260), (210, 280), (330, 300)]):
        y = 30 + i * 50
        out += rc(60, y, 380, 30, G2, 4) + rc(60, y, 250, 30, "#C2CAD8", 4) + rc(60, y + 8, v, 14, O if i == 1 else DK, 3) + ln(60 + t, y - 4, 60 + t, y + 34, "#0B1B33", 5)
    return out
def g_waterfall():
    out = base(); segs = [(60, 100, 0, DK), (50, 100, 60, G), (-34, 150, 116, O), (38, 126, 116, G), (-26, 154, 128, O), (128, 128, 0, DK)]
    for i, (v, top, bot, c) in enumerate(segs):
        y0 = 160 - max(top, bot) if i not in (0, 5) else 160 - top; h = abs(top - bot) if i not in (0, 5) else top
        out += rc(58 + i * 68, y0, 46, h, c, 4)
    return out
def g_treemap():
    return rc(50, 20, 220, 150, O, 6) + rc(276, 20, 174, 86, DK, 6, .55) + rc(276, 112, 100, 58, DK, 6, .35) + rc(382, 112, 68, 58, DK, 6, .2)
def g_sunburst():
    cx, cy = 250, 95; out = wedge(cx, cy, 52, 0, 160, O, 22) + wedge(cx, cy, 52, 160, 270, DK, 22) + wedge(cx, cy, 52, 270, 360, G, 22)
    out += wedge(cx, cy, 86, 0, 70, O, 56) + wedge(cx, cy, 86, 70, 160, "#F2A679", 56)
    out += '<g opacity=".75">' + wedge(cx, cy, 86, 160, 220, DK, 56) + "</g>" + '<g opacity=".5">' + wedge(cx, cy, 86, 220, 270, DK, 56) + "</g>" + wedge(cx, cy, 86, 270, 320, G, 56) + wedge(cx, cy, 86, 320, 360, G2, 56)
    return out
def g_dtree():
    out = ""
    for y in (40, 95, 150): out += '<path d="M130,95 C170,95 170,%d 210,%d" fill="none" stroke="%s" stroke-width="4"/>' % (y, y, O if y == 40 else G)
    for y in (18, 62): out += '<path d="M300,40 C335,40 335,%d 370,%d" fill="none" stroke="%s" stroke-width="4"/>' % (y, y, O if y == 18 else G)
    out += rc(50, 75, 80, 40, DK, 8) + rc(210, 20, 90, 40, O, 8) + rc(210, 75, 64, 40, G, 8) + rc(210, 130, 48, 40, G, 8) + rc(370, 2, 84, 32, O, 8) + rc(370, 46, 46, 32, G, 8)
    return out
def g_network():
    n = [(250, 92), (150, 50), (140, 140), (350, 44), (366, 136), (72, 96), (440, 90), (250, 168)]
    e = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (2, 5), (3, 6), (4, 6), (0, 7), (1, 3)]
    out = "".join(ln(n[a][0], n[a][1], n[b][0], n[b][1], G, 3) for a, b in e)
    return out + "".join(ci(x, y, 20 if i == 0 else 12, O if i == 0 else DK) for i, (x, y) in enumerate(n))
def g_3d():
    out = ln(210, 120, 210, 14, G, 3) + ln(210, 120, 430, 150, G, 3) + ln(210, 120, 80, 166, G, 3)
    out += '<polygon points="210,120 430,150 300,186 80,166" fill="%s" opacity=".5"/>' % G2
    for x, y, r in [(250, 96, 8), (290, 70, 10), (330, 104, 7), (190, 110, 9), (360, 60, 11), (150, 132, 7), (270, 128, 8), (390, 110, 9), (230, 56, 7)]: out += ln(x, y, x, y + 34, G2, 2) + ci(x, y, r, DK, op=.8)
    return out + ci(330, 40, 12, O)
def g_stream():
    ys = [120, 104, 112, 86, 96, 70, 82, 54, 64, 44]; pts = [(40 + i * 44, y) for i, y in enumerate(ys)]
    area = pts + [(436, 160), (40, 160)]
    out = '<defs><linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity=".4"/></linearGradient></defs>' % (O, O)
    out += '<polygon points="%s" fill="url(#f)"/>' % " ".join("%d,%d" % p for p in area) + base() + pl(pts, O, 5) + ci(436, 44, 10, O) + ci(436, 44, 20, "none", O, 3, .5)
    return out
def g_candle():
    out = base()
    for i, (hi, lo, o, c) in enumerate([(50, 130, 110, 70), (40, 110, 62, 96), (60, 140, 100, 124), (30, 120, 104, 52), (24, 90, 48, 70), (44, 112, 92, 58)]):
        x = 80 + i * 68; up = c < o
        out += ln(x, hi, x, lo, DK if not up else O, 3) + rc(x - 16, min(o, c), 32, abs(o - c), O if up else BG, 3, 1, O if up else DK, 4)
    return out
def g_words():
    return (tx(250, 104, "신속", 60, O, 900) + tx(120, 64, "친절", 38, DK, 800) + tx(392, 70, "안내", 34, DK, 800) + tx(110, 150, "대기", 30, G, 800) +
            tx(400, 150, "실습", 44, DK, 800) + tx(254, 44, "장비", 26, G, 800) + tx(252, 166, "시간", 26, G, 800))

# ---------------- 25가지(이름 · 등급 · 문장) ----------------
EASY, FINE, TABLE, NEVER = "누구나 쉬움", "무난", "표를 함께", "단독 금지"
GC = {EASY: GRN, FINE: SKY, TABLE: AMB, NEVER: RED}
C = {
 1: ("꺾은선", "Line", EASY, g_line, "시간에 따라 값이 어떻게 변했는지 볼 때", "시점이 서너 개뿐이거나 선이 여섯 줄 넘게 겹칠 때", "선을 실선 · 점선으로도 가르고 값 표를 곁들인다", "연도별 교육 인원, 월별 출동 건수"),
 9: ("예측 띠 꺾은선", "Forecast band", EASY, g_forecast, "지난 실적에 앞으로의 예상 범위를 이어 보일 때", "견줄 과거 자료가 없거나 예측이 크게 빗나갈 때", "실적은 실선, 예측은 점선으로 가른다", "내년 교육 수요, 장비 교체 시기 전망"),
 10: ("강조 꺾은선", "Anomaly highlight", EASY, g_anomaly, "평소 흐름에서 갑자기 튄 순간을 짚을 때", "멈춤 없는 실시간 화면, 튀는 종류가 이미 정해졌을 때", "튄 곳은 동그라미로도 표시하고 언제 무슨 일인지 적는다", "출동이 몰린 날, 공기 소모가 급한 구간"),
 2: ("막대", "Bar", EASY, g_bar, "항목끼리 크기를 견줄 때(15개 이하)", "항목이 15개를 넘거나 시간 흐름을 볼 때", "막대마다 값을 적고 표로도 내어 준다", "기수별 수료 인원, 계급별 교육생 수"),
 14: ("방사형", "Radar", FINE, g_radar, "대상 두셋을 여러 항목 점수로 겹쳐 볼 때", "축이 8개를 넘거나 정확한 값을 견줄 때", "축은 5~8개로 줄이고 막대나 표를 함께 준다", "지휘역량 평가 항목별 점수(전 · 후)"),
 3: ("원 · 도넛", "Pie / Donut", TABLE, g_pie, "조각이 5개 이하이고 한 조각이 유독 클 때", "조각이 많거나 크기가 비슷할 때, 정확한 값이 중요할 때", "조각마다 %를 적고 옆에 표를 둔다", "교육생 소속 구성(본부 · 소방서 · 타 시도)"),
 19: ("와플", "Waffle", EASY, g_waffle, "‘몇 %’ 하나를 쉽고 산뜻하게 보일 때", "항목이 5개를 넘거나 자리가 아주 좁을 때", "칸만 두지 말고 %를 숫자로 함께 적는다", "수료율, 자격 보유율, 예산 집행률"),
 4: ("점 그래프", "Scatter / Bubble", FINE, g_scatter, "두 값이 함께 움직이는지, 튀는 값이 있는지 볼 때", "점이 20개도 안 되거나 항목이 이름표일 때", "무리를 색과 함께 모양(○ △ □)으로 가른다", "경력 연수와 평가 점수, 거리와 도착 시간"),
 17: ("상자 그림", "Box plot", EASY, g_box, "무리별로 값이 어디에 몰리고 얼마나 퍼졌는지", "무리당 자료가 20개 미만, 통계 그림이 낯선 청중", "최소 · 가운데 · 최대를 표로, 튀는 값은 글로 적는다", "기수별 평가 점수 분포, 반별 착용 시간"),
 5: ("히트맵", "Heatmap", FINE, g_heat, "격자 위에서 어디가 진한지 볼 때(요일 × 시간대)", "칸이 20개 미만이거나 값을 하나씩 읽어야 할 때", "범례에 눈금을 넣고 칸의 실제 값을 볼 수 있게 한다", "요일 · 시간대별 출동, 교육장 사용 현황"),
 7: ("깔때기", "Funnel", EASY, g_funnel, "단계를 지나며 몇 %가 남는지 볼 때", "단계 순서가 없거나 3단계 미만일 때", "단계마다 남은 수와 %를 숫자로 적는다", "접수 → 응시 → 합격 인원"),
 12: ("생키", "Sankey", TABLE, g_sankey, "어디서 어디로 얼마나 흘렀는지 볼 때", "되돌아오는 흐름이 있거나 갈래가 3쌍 미만일 때", "출발 → 도착 → 양을 담은 표를 함께 준다", "예산의 사업별 배분, 환자 분류 → 이송 병원"),
 25: ("과정 지도", "Process map", FINE, g_process, "실제 기록으로 어디서 막히는지 찾을 때", "기록 자료가 없거나 단계가 100개를 넘을 때", "흐름을 글로 요약하고 막히는 곳 3곳을 짚는다", "신고 → 출동 → 도착 단계별 지연 구간"),
 8: ("계기판", "Gauge", EASY, g_gauge, "정해진 목표 하나에 얼마나 왔는지 보일 때", "목표가 없거나 여러 지표를 한꺼번에 견줄 때", "바늘만 두지 말고 ‘목표의 82%’처럼 글로 적는다", "연간 교육 목표 달성률"),
 18: ("불릿", "Bullet", EASY, g_bullet, "여러 지표의 목표 대비를 좁은 자리에 나란히", "지표가 하나뿐이거나 목표 범위가 없을 때", "값을 글로 적고 구간에 ‘주의 · 안전’ 이름을 붙인다", "과정별 계획 대비 수료 인원"),
 13: ("폭포", "Waterfall", EASY, g_waterfall, "시작 값에 더하고 빼서 끝 값이 되는 과정", "막대가 12개를 넘거나 청중이 합계만 궁금할 때", "늘고 줆을 ▲▼로도 표시하고 막대마다 값을 적는다", "예산 증감 내역, 정원 → 현원 변동"),
 11: ("트리맵", "Treemap", TABLE, g_treemap, "큰 덩어리가 무엇으로 이루어졌는지 넓이로", "3단계보다 깊거나 비슷한 조각을 정확히 견줄 때", "접었다 펴는 표를 기본으로, 트리맵은 보조로", "부서별 · 사업별 예산 구성"),
 20: ("선버스트", "Sunburst", TABLE, g_sunburst, "큰 분류 안의 작은 분류 비율을 볼 때", "3단계를 넘거나 정확한 값이 중요할 때", "%를 붙인 들여쓰기 목록을 함께 준다", "예산 대분류 → 세부 항목(보통은 표가 낫다)"),
 21: ("분해 나무", "Decomposition tree", EASY, g_dtree, "숫자 하나를 원인별로 쪼개 내려갈 때", "원인 · 결과 구조가 뚜렷하지 않을 때", "가지마다 값과 기여율(%)을 글로 적는다", "미수료 인원을 과정 · 사유별로 쪼개기"),
 6: ("지도", "Choropleth map", FINE, g_map, "자료에 위치가 있고 ‘어디에 몰렸나’가 핵심일 때", "넓은 땅이 실제보다 커 보일 때, 휴대폰 위주일 때", "주요 지역에 이름표를 달고 지역 · 값 표를 함께", "군 · 구별 출동 건수, 센터별 관할"),
 16: ("연결망", "Network", NEVER, g_network, "누가 누구와 이어졌는지 살필 때", "점이 500개 넘게 엉키거나 연결 수가 중요할 때", "‘A — B 연결’ 목록 표를 반드시 함께 둔다", "지휘 · 보고 관계(보통은 조직도가 낫다)"),
 22: ("3D 점 · 곡면", "3D scatter", NEVER, g_3d, "셋째 축이 꼭 필요한 과학 · 공학 자료", "평면으로도 보일 수 있을 때, 일반 업무 화면", "평면 판과 값 표를 반드시 함께 준다", "거의 없음 — 층별 자료도 층마다 평면으로"),
 23: ("실시간 영역", "Streaming area", FINE, g_stream, "초 단위로 값이 들어오는 감시 화면", "갱신이 1분에 한 번도 안 될 때", "멈춤 단추를 두고 지금 값은 큰 글씨로 보인다", "드론 신호 세기, 공기 잔압 감시 화면"),
 15: ("캔들", "Candlestick", FINE, g_candle, "시가 · 고가 · 저가 · 종가가 있는 금융 자료", "금융이 아닌 청중이거나 네 값이 없을 때", "오르내림을 찬 몸통 · 빈 몸통으로도 가른다", "쓰지 않음 — 값의 범위는 상자 그림으로"),
 24: ("낱말 구름", "Word cloud", TABLE, g_words, "글에서 자주 나온 낱말을 훑어볼 때", "정확한 횟수가 중요하거나 글이 50건 미만일 때", "‘자주 나온 낱말 순위’ 목록을 함께 준다", "교육 만족도 주관식 응답 훑어보기"),
}
assert len(C) == 25 and sum(1 for v in C.values() if v[2] == EASY) == 11 and sum(1 for v in C.values() if v[2] in (TABLE, NEVER)) == 7

def img(no): return "%s/ch-%02d.jpg" % (MEDIA, no)
def make_tiles():
    sp = [dict(out="taestep/" + img(no), w=W, h=H, bg=BG, html=svg(v[3]())) for no, v in C.items()]
    # 14장: 색에만 기댄 그래프(전) · 흑백으로 뽑은 모습 · 고친 그래프(후)
    def three(mode):
        A = [(80, 250), (200, 210), (320, 190), (440, 130), (560, 96)]; B = [(80, 200), (200, 220), (320, 150), (440, 170), (560, 150)]; Cc = [(80, 280), (200, 262), (320, 250), (440, 232), (560, 222)]
        out = ln(60, 300, 600, 300, G2, 3)
        if mode == "before":
            out += pl(A, "#D9534F", 6) + pl(B, "#4CAF50", 6) + pl(Cc, "#E0A030", 6)
            for i, (c, n) in enumerate([("#D9534F", "가"), ("#4CAF50", "나"), ("#E0A030", "다")]): out += rc(630, 60 + i * 44, 26, 26, c, 4) + tx(670, 82 + i * 44, n + " 과정", 24, DK, 600, "start")
        else:
            out += pl(A, O, 7) + pl(B, DK, 6, "16 10") + pl(Cc, DK, 6, "2 11")
            out += "".join(ci(x, y, 9, O) for x, y in A) + "".join(rc(x - 8, y - 8, 16, 16, DK, 2) for x, y in B) + "".join('<polygon points="%d,%d %d,%d %d,%d" fill="%s"/>' % (x, y - 11, x - 10, y + 8, x + 10, y + 8, DK) for x, y in Cc)
            out += tx(580, 92, "가 과정 46", 26, O, 800, "start") + tx(580, 158, "나 과정 31", 24, DK, 700, "start") + tx(580, 232, "다 과정 18", 24, DK, 700, "start")
        return svg(out, 780, 330, "#FFFFFF")
    sp += [dict(out="taestep/%s/ch-cb-before.jpg" % MEDIA, w=780, h=330, html=three("before")),
           dict(out="taestep/%s/ch-cb-gray.jpg" % MEDIA, w=780, h=330, html=three("before"), css="svg{filter:grayscale(1)}"),
           dict(out="taestep/%s/ch-cb-after.jpg" % MEDIA, w=780, h=330, html=three("after"))]
    tiles(sp)

# ---------------- 장 ----------------
def card(p, k, no, step, x0=110, y=232):
    ko, en, gr, _, good, bad, a11y, ours = C[no]; x = x0 + k * 580; kw = dict(step=step) if step else {}
    els = [D.card(p, x, y, 540, 652, anim="rise", dur=0.55, **kw),
           D.I(p, x + 20, y + 20, 500, 190, img(no), radius=10, anim="fade", delay=0.1, **kw),
           T(p, x + 20, y + 222, 500, 46, "<span style='color:%s'>%02d</span>&nbsp; %s" % (ORG, no, ko), fs=34, color=NAVY, weight=800, lh=1.2, anim="fade", delay=0.15, **kw),
           T(p, x + 20, y + 272, 330, 40, en, fs=24, color=MUT, weight=600, font="mono", lh=1.4, anim="fade", delay=0.15, **kw),
           D.tag(p, x + 350, y + 270, 170, gr, fill=GC[gr], anim="fade", delay=0.2, **kw)]
    rows = [("좋을 때", NAVY, good), ("피할 때", RED, bad), ("모두 읽게", GRN, a11y), ("우리 예", ORG, ours)]
    for i, (lab, c, t) in enumerate(rows):
        t = "&nbsp;".join(t.rsplit(" ", 1))   # 마지막 낱말이 혼자 다음 줄로 떨어지지 않게
        els.append(T(p, x + 20, y + 328 + i * 80, 500, 72, "<b style='color:%s'>%s</b>&nbsp; %s" % (c, lab, t), fs=24, color=INK, weight=500, lh=1.4, anim="fade", delay=0.22 + i * 0.05, **kw))
    return els

def group(sid, kicker, title, nos, band, extra=None, say=""):
    def fn(n, N):
        p = sid; els = D.chrome(n, N, kicker) + [D.H1(p, title)]
        for k, no in enumerate(nos): els += card(p, k, no, k + 1)
        if extra: els += extra(p, len(nos), len(nos) + 1)
        st = len(nos) + (1 if extra else 0) + 1
        els += D.band(p, band, st, y=900)
        return D.slide(sid, els, D.light_bg(n),
            "[클릭] 1~%d 카드, %d 결론 띠.\n[말할 내용] %s\n[카드] %s\n[구분] 좋을 때 · 피할 때 · 모두 읽게 · 등급 = 바탕 자료(문장은 새로 씀). 「우리 예」와 결론 띠 = 우리 판단. 견본 그림 = 가상.\n%s\n%s"
            % (st - 1, st, say, " / ".join("%02d %s(%s) — %s" % (no, C[no][0], C[no][1], C[no][2]) for no in nos), SRCNOTE, ORIGIN))
    fn.__name__ = sid; D.add(fn)

def tip(title, lines, color=NAVY):
    def f(p, k, step):
        x = 110 + k * 580
        els = [S(p, x, 232, 540, 652, PALE, radius=18, stroke=color, sw=3, step=step, anim="rise", dur=0.55),
               T(p, x + 36, 268, 470, 44, "우리 기준", fs=24, color=ORG, weight=800, step=step, anim="fade", delay=0.15),
               T(p, x + 36, 318, 470, 110, title, fs=38, color=NAVY, weight=800, lh=1.25, step=step, anim="fade", delay=0.2)]
        for i, t in enumerate(lines):
            els += [S(p, x + 36, 470 + i * 132, 8, 96, ORG, shape="rect", radius=0, step=step, anim="wipe", delay=0.25 + i * 0.08),
                    T(p, x + 64, 462 + i * 132, 440, 112, t, fs=28, color=INK, weight=600, lh=1.4, valign="middle", step=step, anim="fade", delay=0.3 + i * 0.08)]
        return els
    return f

@D.add
def cover(n, N):
    p = "cv"
    els = [T(p, 110, 150, 1500, 44, "레퍼런스 · 007 · 2026. 12. 25.", fs=26, color="#FFB37A", weight=700, anim="fade", dur=0.5),
           T(p, 110, 214, 1700, 250, "같은 숫자도 상황이 다르면<br>그래프가 달라집니다", fs=96, color=WHITE, weight=900, lh=1.16, anim="blur", dur=0.8, delay=0.15),
           T(p, 110, 490, 1600, 100, "상황 25가지 · 이럴 때 · 피할 때<br>색에 기대지 않고 누구나 읽게 하는 법", fs=32, color="#C9D3E3", weight=500, lh=1.5, anim="fade", delay=0.5)]
    for k, no in enumerate([2, 1, 7, 18, 19, 5]):
        els.append(D.I(p, 110 + k * 286, 650, 270, 103, img(no), radius=10, anim="rise", dur=0.6, delay=0.8 + k * 0.1, stroke=ORG if k == 0 else "#35507F", sw=3))
    els += [T(p, 110, 780, 1700, 44, "막대 · 꺾은선 · 깔때기 · 불릿 · 와플 · 히트맵 — 우리 자료에서 가장 자주 쓰는 여섯", fs=26, color="#C9D3E3", weight=600, anim="fade", delay=1.4),
            T(p, 110, 960, 1500, 40, "인천소방학교 지휘역량강화센터 · 교안 제작 참고 · 견본 그림의 모양과 숫자는 가상", fs=24, color="#C9D3E3", weight=600, anim="fade", delay=0.9)]
    return D.slide("cover", els, D.dark_bg(),
        "[표지] 아래 여섯 견본 = 13장에서 고른 「우리가 자주 쓰는 여섯」.\n[이 교안] 갈래 D(숫자 · 그래프 · 도식). 사용자 요청(2026-12-25): design.duonhub.kr 의 레퍼런스를 내 것으로. 그래프 고르기 · 덜어내기 · 차례로 보여 주기는 레퍼런스 003 이 다루고, 이 교안은 상황 25가지 도감이다.\n" + SRCNOTE + "\n" + ORIGIN, tr="fade")

@D.add
def summary(n, N):
    p = "sm"; els = D.chrome(n, N, "한 장 요약") + [D.H1(p, "상황을 먼저 정하고, 피할 때를 보고, 색에 기대지 않습니다")]
    items = [("1", "상황이 그래프를 정한다", "‘시간에 따른 변화’인지<br>‘항목 비교’인지 ‘전체 중 몫’인지.<br><b>상황 25가지</b>에서 찾는다."),
             ("2", "피할 때가 절반이다", "원 그래프는 조각이 5개를 넘으면,<br>막대는 항목이 15개를 넘으면<br>읽히지 않는다. <b>피할 때</b>부터 본다."),
             ("3", "색만으로 말하지 않는다", "25가지 가운데 <b>7가지</b>는<br>표를 함께 줘야 읽힌다.<br>선 모양 · 표시 모양 · 값을 함께 쓴다.")]
    for k, (no, t, d) in enumerate(items):
        x = 110 + k * 580
        els += [D.card(p, x, 250, 540, 600, step=k + 1, anim="rise", dur=0.6),
                T(p, x + 40, 290, 120, 130, no, fs=110, color=ORG if k == 0 else NAVY, weight=900, lh=1.0, step=k + 1, anim="fade", delay=0.15),
                T(p, x + 40, 450, 470, 60, t, fs=38, color=NAVY, weight=800, lh=1.2, step=k + 1, anim="fade", delay=0.2),
                T(p, x + 40, 540, 480, 280, d, fs=28, color=INK, weight=500, lh=1.6, step=k + 1, anim="fade", delay=0.25)]
    els += D.band(p, "고르기 · 덜어내기 · 차례로 보여 주기는 레퍼런스 003, 이 교안은 상황별 도감입니다", 4)
    return D.slide("summary", els, D.light_bg(n),
        "[클릭] 1 · 2 · 3 카드, 4 결론 띠.\n[근거] 조각 5개 · 항목 15개 기준과 「7가지는 표 필요」는 바탕 자료의 25가지 카드에서 온 것(7 = 표를 함께 5 + 단독 금지 2, 페이지에서 직접 세어 확인).\n[우리 판단] 세 줄 요약의 묶음과 결론 띠.\n" + SRCNOTE + "\n" + ORIGIN)

@D.add
def howto(n, N):
    p = "hw"; els = D.chrome(n, N, "카드 읽는 법 · 읽기 쉬움 네 등급") + [D.H1(p, "카드 한 장에 다섯 가지, 등급은 네 가지입니다")]
    els += card(p, 0, 2, 0)
    calls = [("견본 그림", "회색 바탕에 주황 한 곳. 모양 · 숫자는 가상"), ("이름과 등급", "우리말 이름 · 영문 · 읽기 쉬움 등급"), ("좋을 때 · 피할 때", "피할 때를 먼저 읽는다"),
             ("모두 읽게", "색을 못 가려도 읽히게 하는 법"), ("우리 예", "소방 교육 · 보고에서 그릴 것")]
    for i, (a, b) in enumerate(calls):
        y = 250 + i * 126
        els += [T(p, 690, y, 60, 60, str(i + 1), fs=30, color=WHITE, weight=800, align="center", valign="middle", fill=NAVY, radius=30, pad=0, lh=1.0, step=1, anim="pop", dur=0.4, delay=i * 0.1),
                T(p, 766, y - 4, 400, 44, a, fs=30, color=NAVY, weight=800, lh=1.3, step=1, anim="fade", delay=0.1 + i * 0.1),
                T(p, 766, y + 40, 400, 72, b, fs=24, color=MUT, weight=500, lh=1.4, step=1, anim="fade", delay=0.15 + i * 0.1)]
    grades = [(EASY, 11, "색을 못 가려도, 처음 봐도 읽힌다"), (FINE, 7, "값 표를 곁들이면 더 좋다"), (TABLE, 5, "표 없이는 읽기 어렵다"), (NEVER, 2, "표가 없으면 쓰지 않는다")]
    els.append(T(p, 1200, 240, 610, 44, "25가지의 읽기 쉬움", fs=28, color=NAVY, weight=800, step=2, anim="fade"))
    for i, (g, c, d) in enumerate(grades):
        y = 300 + i * 146
        els += [D.card(p, 1200, y, 610, 130, step=2, anim="rise", dur=0.5, delay=i * 0.1),
                D.tag(p, 1220, y + 18, 180, g, fill=GC[g], step=2, anim="fade", delay=0.1 + i * 0.1),
                S(p, 1420, y + 26, round(250 * c / 11), 24, GC[g], shape="rect", radius=6, step=2, anim="wipe", dur=0.6, delay=0.2 + i * 0.1),
                T(p, 1690, y + 8, 100, 60, "<span data-count='%d'>%d</span>" % (c, c), fs=44, color=NAVY, weight=900, align="right", lh=1.2, step=2, anim="fade", delay=0.2 + i * 0.1),
                T(p, 1220, y + 74, 570, 44, d, fs=24, color=INK, weight=500, lh=1.4, step=2, anim="fade", delay=0.25 + i * 0.1)]
    els += D.band(p, "등급이 낮을수록 표 · 숫자 · 글을 함께 줘야 합니다", 3)
    return D.slide("howto", els, D.light_bg(n),
        "[클릭] 1 카드의 다섯 칸, 2 등급 네 가지와 개수, 3 결론 띠.\n[숫자] 11 · 7 · 5 · 2 = 바탕 자료 25개 카드의 등급을 직접 센 값(합 25). 그 페이지 머리의 「누구나 읽기 쉬움 11 · 표 병행 필수 7」과 맞음(7 = 5 + 2).\n[등급 이름] 바탕 자료의 네 등급을 짧게 줄여 부른 것 — 누구나 쉬움 / 무난 / 표를 함께 / 단독 금지.\n" + SRCNOTE + "\n" + ORIGIN)

group("g_time", "도감 ① — 시간에 따른 변화", "시간 변화는 꺾은선 하나에서 갈라집니다", [1, 9, 10], "선이 여러 줄이면 색이 아니라 선 모양으로 가릅니다",
      say="셋 다 꺾은선이다. 그냥 추세면 01, 앞으로의 범위까지면 09, 튄 한 순간을 말하려면 10.")
group("g_cmp", "도감 ② — 항목 비교", "비교는 막대가 기본이고, 방사형은 두셋만 겹칩니다", [2, 14], "정확한 값을 견줄 때는 언제나 막대가 이깁니다",
      extra=tip("그래프 고르기와 덜어내기는 레퍼런스 003", ["하고 싶은 말에서 그래프를 고른다", "눈금선 · 범례 · 여러 색을 지운다", "축 → 전체 → 강조 순서로 보여 준다"]),
      say="막대는 가장 익숙하고 가장 정확하게 읽힌다. 방사형은 모양 비교용이지 값 비교용이 아니다.")
group("g_part", "도감 ③ — 전체 중 몫", "비율 하나는 와플, 구성은 조각 다섯까지만 원입니다", [3, 19], "‘몇 %’는 그림보다 숫자가 먼저 읽히게 합니다",
      extra=tip("비율 그래프를 쓰기 전 세 가지", ["조각은 다섯 개까지만 둔다", "%는 조각 위에 숫자로 적는다", "서로 견줄 때는 막대로 바꾼다"]),
      say="원 그래프는 바탕 자료에서도 「표를 함께」 등급이다. 비율 하나만 말할 때는 와플이나 큰 숫자 하나가 낫다.")
group("g_dist", "도감 ④ — 관계와 분포", "점은 관계를, 상자는 퍼짐을, 히트맵은 몰림을 보여 줍니다", [4, 17, 5], "낯선 그래프는 읽는 법 한 줄을 먼저 알려 줍니다",
      say="셋 다 청중에게 낯설 수 있다. 축이 무엇인지, 상자의 가운데 선이 무엇인지 먼저 말한다.")
group("g_flow", "도감 ⑤ — 흐름과 단계", "단계마다 줄면 깔때기, 갈라지면 생키, 막히면 과정 지도입니다", [7, 12, 25], "흐름 그래프에는 단계별 숫자를 반드시 적습니다",
      say="접수 → 응시 → 합격처럼 한 줄로 줄어드는 것은 깔때기. 갈래가 나뉘면 생키지만 표가 꼭 필요하다.")
group("g_goal", "도감 ⑥ — 목표 대비와 증감", "목표 하나는 계기판, 여럿은 불릿, 증감 내역은 폭포입니다", [8, 18, 13], "바늘과 막대 옆에 ‘목표의 몇 %’를 글로 적습니다",
      say="보고 자료에서 가장 쓸모가 큰 묶음이다. 셋 다 「누구나 쉬움」 등급.")
group("g_tree", "도감 ⑦ — 계층과 구성", "계층은 넓이보다 가지와 표가 더 잘 읽힙니다", [11, 20, 21], "두 단계를 넘는 구성은 들여쓰기 표가 기본입니다",
      say="트리맵 · 선버스트는 둘 다 「표를 함께」. 원인을 쪼개 내려가는 분해 나무만 「누구나 쉬움」이다.")
group("g_space", "도감 ⑧ — 위치와 연결", "위치가 핵심일 때만 지도, 연결망과 3D 는 혼자 쓰지 않습니다", [6, 16, 22], "단독 금지 두 가지는 표가 없으면 넣지 않습니다",
      say="연결망과 3D 는 바탕 자료에서 가장 낮은 등급이다. 우리 자료에서는 조직도 · 층별 평면으로 바꾸는 편이 낫다.")
group("g_misc", "도감 ⑨ — 실시간과 특수", "실시간 · 금융 · 낱말은 쓰는 자리가 따로 있습니다", [23, 15, 24], "발표 자료에서는 거의 쓰지 않는 셋입니다",
      say="실시간 영역은 감시 화면용, 캔들은 금융 전용, 낱말 구름은 훑어보기용. 강의 · 보고 화면에 넣을 일은 드물다.")

@D.add
def ours(n, N):
    p = "ou"; els = D.chrome(n, N, "우리 자료에 맞추기 — 우리 판단") + [D.H1(p, "우리 자료는 여섯 가지면 거의 다 그립니다")]
    six = [(2, "막대", "기수 · 계급 · 부서 비교"), (1, "꺾은선", "연도 · 월별 추이"), (7, "깔때기", "접수 → 응시 → 합격"), (18, "불릿", "계획 대비 실적"), (19, "와플", "수료율 · 집행률 하나"), (5, "히트맵", "요일 × 시간대 몰림")]
    for k, (no, t, d) in enumerate(six):
        r, c = divmod(k, 3); x = 110 + c * 390; y = 240 + r * 318
        els += [D.card(p, x, y, 370, 298, step=r + 1, anim="rise", dur=0.5, delay=c * 0.1),
                D.I(p, x + 16, y + 16, 338, 128, img(no), radius=10, step=r + 1, anim="fade", delay=0.1 + c * 0.1),
                T(p, x + 20, y + 156, 330, 48, t, fs=34, color=NAVY, weight=800, lh=1.2, step=r + 1, anim="fade", delay=0.15 + c * 0.1),
                T(p, x + 20, y + 208, 340, 76, d, fs=24, color=INK, weight=500, lh=1.4, step=r + 1, anim="fade", delay=0.2 + c * 0.1)]
    els += [S(p, 1300, 240, 510, 616, PALE, radius=18, stroke=LINE, sw=2, step=3, anim="rise", dur=0.5),
            T(p, 1332, 264, 450, 44, "거의 쓰지 않는 것", fs=30, color=NAVY, weight=800, step=3, anim="fade", delay=0.1)]
    rare = [("캔들", "금융 전용"), ("3D 점 · 곡면", "평면으로 충분"), ("연결망", "조직도가 낫다"), ("선버스트", "들여쓰기 표로"), ("낱말 구름", "횟수 표가 정확"), ("실시간 영역", "감시 화면에서만")]
    for i, (a, b) in enumerate(rare):
        y = 330 + i * 84
        els += [T(p, 1332, y, 230, 60, a, fs=28, color=INK, weight=700, valign="middle", lh=1.2, step=3, anim="fade", delay=0.15 + i * 0.06),
                T(p, 1560, y, 230, 60, b, fs=24, color=MUT, weight=600, valign="middle", align="right", lh=1.2, step=3, anim="fade", delay=0.15 + i * 0.06),
                S(p, 1332, y + 66, 446, 2, LINE, shape="rect", radius=0, step=3, anim="fade", delay=0.15 + i * 0.06)]
    els += D.band(p, "새 그래프를 배우기보다 여섯 가지를 덜어내고 정확히 그립니다", 4)
    return D.slide("ours", els, D.light_bg(n),
        "[클릭] 1 윗줄 셋, 2 아랫줄 셋, 3 거의 쓰지 않는 것, 4 결론 띠.\n[우리 판단] 이 장 전체가 우리 판단이다 — 교육 운영 · 학교장 보고에서 실제로 나오는 자료(기수 · 계급 · 연도 · 단계 · 계획 대비 · 비율 · 요일 × 시간)에 맞춰 고른 것. 바탕 자료의 등급으로는 막대 · 꺾은선 · 깔때기 · 불릿 · 와플이 「누구나 쉬움」, 히트맵이 「무난」.\n[덧붙임] 지도(06)는 관할 · 출동처럼 위치가 핵심일 때 일곱째로 쓴다.\n" + SRCNOTE + "\n" + ORIGIN)

@D.add
def nocolor(n, N):
    p = "nc"; els = D.chrome(n, N, "누구나 읽게 — 색에만 기대지 않기") + [D.H1(p, "흑백으로 뽑아도 읽히면 누구나 읽습니다")]
    els += [D.card(p, 110, 236, 830, 440, anim="fade", dur=0.4),
            T(p, 140, 250, 600, 44, "색으로만 가른 그래프", fs=28, color=MUT, weight=800, anim="fade", delay=0.1),
            D.I(p, 135, 304, 780, 330, "%s/ch-cb-before.jpg" % MEDIA, radius=8, anim="fade", delay=0.15, exit=1, exitAnim="fade"),
            D.I(p, 135, 304, 780, 330, "%s/ch-cb-gray.jpg" % MEDIA, radius=8, step=1, anim="fade", dur=0.8),
            D.tag(p, 560, 256, 350, "흑백으로 뽑으면?", fill=RED, step=1, anim="pop", dur=0.4, delay=0.3),
            D.card(p, 980, 236, 830, 440, step=2, anim="rise", dur=0.6, stroke=NAVY, sw=3),
            T(p, 1010, 250, 600, 44, "모양 · 선 · 값으로도 가른 그래프", fs=28, color=ORG, weight=800, step=2, anim="fade", delay=0.1),
            D.I(p, 1005, 304, 780, 330, "%s/ch-cb-after.jpg" % MEDIA, radius=8, step=2, anim="fade", delay=0.2)]
    how = [("선 모양", "실선 · 긴 점선 · 짧은 점선"), ("표시 모양", "동그라미 · 네모 · 세모"), ("값을 직접", "범례 대신 선 끝에 이름과 값"), ("표를 함께", "등급이 낮은 그래프는 반드시")]
    for k, (a, b) in enumerate(how):
        x = 110 + k * 430
        els += [D.card(p, x, 700, 410, 176, step=3, anim="rise", dur=0.5, delay=k * 0.1),
                T(p, x + 24, 716, 370, 50, a, fs=32, color=NAVY, weight=800, lh=1.3, step=3, anim="fade", delay=0.1 + k * 0.1),
                T(p, x + 24, 772, 370, 80, b, fs=24, color=INK, weight=500, lh=1.4, step=3, anim="fade", delay=0.15 + k * 0.1)]
    els += D.band(p, "색을 못 가려도 읽혀야 합니다 — 색은 덤이고 모양이 본체입니다", 4)
    return D.slide("nocolor", els, D.light_bg(n),
        "[클릭] 1 왼쪽 그래프가 흑백으로 바뀜(세 선을 가릴 수 없음), 2 고친 그래프, 3 네 가지 방법, 4 결론 띠.\n[말할 내용] 흑백 복사 · 흐린 빔프로젝터 · 색각 이상 — 세 경우 모두 같은 처방이다. 색은 덤이고, 선 모양 · 표시 모양 · 글자가 본체다.\n"
        "[출처 — 검색 요약] 한국인 선천 색각 이상: 남성 5.90%, 여성 0.44%(Kim HB 외, 1989, Journal of Korean Medical Science, H-R-R 색판 검사 · PMC3053695). 2011년 경기도 성인 935명 조사는 선천 색각 이상 남성 3.54%(한국안광학회지). 원문 전체는 읽지 못했고 검색 요약으로 확인 — 조사 대상 · 검사법에 따라 값이 다르다. 바탕 자료는 「남성 20명 중 1명」이라고 적음. 가장 흔한 것은 녹색 계열, 다음이 적색 계열(질병관리청 건강정보 · 검색 요약).\n"
        "[주의] 흑백으로 바꾼 왼쪽 그림은 ‘색 정보가 사라졌을 때’를 보이는 시연이지, 색각 이상인 사람이 보는 모습을 그대로 흉내 낸 것은 아니다.\n[그림] 두 그래프의 숫자는 가상.\n" + SRCNOTE + "\n" + ORIGIN)

@D.add
def prompts(n, N):
    p = "pr"; els = D.chrome(n, N, "바로 쓰는 지시문 — Claude 에게 이렇게 시킵니다") + [D.H1(p, "상황 · 피할 것 · 읽게 하는 법을 함께 적어 시킵니다")]
    ps = [("상황으로 시키기", "기수별 수료 인원을 ‘항목 비교’로 보여 줘. 큰 순서 막대, 가장 많은 기수만 주황, 값은 막대 위에."),
          ("피할 것 적기", "소속 구성은 조각이 5개를 넘으니 원 그래프 말고 가로 막대로. % 는 막대 끝에 적어 줘."),
          ("단계 자료", "접수 → 응시 → 합격 인원을 깔때기로. 단계마다 인원과 앞 단계 대비 % 를 숫자로 적어 줘."),
          ("목표 대비", "과정별 계획 대비 수료 인원을 불릿 그래프로. 목표선은 굵은 세로 선, 값은 글자로도."),
          ("누구나 읽게", "선 세 줄은 실선 · 점선 · 점점선과 표시 모양으로 가르고 범례 없이 선 끝에 이름을 붙여 줘. 흑백으로 뽑아도 읽히게.")]
    for k, (a, b) in enumerate(ps):
        y = 232 + k * 130
        els += [D.tag(p, 110, y + 36, 230, a, fill=NAVY if k < 4 else GRN, step=k + 1, anim="fade"),
                D.code(p, 360, y, 1450, 112, b, fs=26, step=k + 1, anim="rise", dur=0.5, valign="middle")]
    els += D.band(p, "‘그래프 그려 줘’가 아니라 ‘무엇을 말할 그래프인지’를 시킵니다", 6, y=900)
    return D.slide("prompts", els, D.light_bg(n),
        "[클릭] 1~5 지시문, 6 결론 띠.\n[쓰는 법] 지시문은 그대로 복사해 과정 · 숫자만 바꿔 쓴다. TAESTEP 교안에서는 차트 요소(kind: bar · hbar · line · pie · donut)나 도형으로 직접 그린다 — 깔때기 · 불릿 · 와플은 도형으로 그린다.\n[우리 판단] 지시문은 이 교안에서 새로 쓴 것. 고르는 기준(15개 · 5개 · 단계 %)은 바탕 자료.\n" + SRCNOTE + "\n" + ORIGIN)

@D.add
def sources(n, N):
    p = "sc"; els = D.chrome(n, N, "출처 · 확인 범위") + [D.H1(p, "무엇을 어디서 가져왔고, 어디까지 확인했는지 밝힙니다")]
    rows = [("바탕 자료", "디자인스킨 허브 「차트 처방 25」(design.duonhub.kr) — 상황 25가지 · 좋을 때 · 피할 때 · 등급", "페이지 원문 확인"),
            ("원자료", "nextlevelbuilder/ui-ux-pro-max-skill (MIT License) 의 차트 자료", "바탕 자료의 표기로 확인"),
            ("색각 이상", "Kim HB 외(1989) J Korean Med Sci — 남성 5.90%, 여성 0.44%", "검색 요약 · 원문 미열람"),
            ("우리 판단", "우리 자료 예 · 자주 쓰는 여섯 · 결론 띠 · 지시문", "이 교안에서 새로 씀"),
            ("견본 그림", "25가지 견본과 전 · 후 그래프 — 모양과 숫자 모두 가상", "직접 그림")]
    for i, (a, b, c) in enumerate(rows):
        y = 240 + i * 124
        els += [D.card(p, 110, y, 1700, 108, step=1, anim="rise", dur=0.5, delay=i * 0.08),
                T(p, 140, y, 220, 108, a, fs=28, color=ORG if i == 3 else NAVY, weight=800, valign="middle", lh=1.2, step=1, anim="fade", delay=0.1 + i * 0.08),
                T(p, 370, y, 1040, 108, b, fs=26, color=INK, weight=500, valign="middle", lh=1.35, step=1, anim="fade", delay=0.1 + i * 0.08),
                T(p, 1420, y, 370, 108, c, fs=24, color=MUT, weight=700, valign="middle", align="right", lh=1.3, step=1, anim="fade", delay=0.1 + i * 0.08)]
    els += D.band(p, "문장은 모두 새로 썼고, 검색 요약으로만 확인한 숫자는 그렇게 적었습니다", 2)
    return D.slide("sources", els, D.light_bg(n),
        "[클릭] 1 표, 2 결론 띠.\n[확인하지 못한 것] 원자료(GitHub 저장소)의 CSV 는 직접 열지 못했다 — 바탕 자료 페이지가 밝힌 출처 표기로만 확인. 색각 이상 논문은 검색 요약.\n[함께 보기] 레퍼런스 003 · 그래프와 도표(고르기 · 덜어내기 · 차례로 보여 주기).\n" + SRCNOTE + "\n" + ORIGIN)

if __name__ == "__main__":
    if "--no-tiles" not in sys.argv: make_tiles()
    D.save()
