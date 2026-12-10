#!/usr/bin/env python3
# 공기호흡기 착용 이론 · 실습(소방안전관리자 120분) — TAESTEP 교안 생성기
# 근거: 「공기호흡기 착용 교육 근거 레퍼런스(소방안전관리자)」 · 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」(2026. 12. 10.)
# 사용: python3 tools/scba-deck/gen.py "taestep/decks/<이름>.json"
import json, sys, math

OUT = sys.argv[1]
TITLE = "공기호흡기 착용 이론 · 실습 (소방안전관리자 120분)"

NAVY = "#163A68"; ACC = "#4A9BFF"; DK = "#9CC3FF"; ORG = "#E8590C"; ORL = "#FFA94D"
GRN = "#2B8A3E"; RED = "#C92A2A"; GRY = "#868E96"; SUB = "#C9D3E3"

LAW_A = "「화재의 예방 및 안전관리에 관한 법률」(법률 제21396호, 2026. 2. 27. 시행)"
LAW_R = "같은 법 시행규칙(행정안전부령 제628호, 2026. 7. 1. 시행)"
DEC = "「소방시설 설치 및 관리에 관한 법률 시행령」(대통령령 제36728호, 2026. 10. 2. 시행)"
NFPC = "「인명구조기구의 화재안전성능기준(NFPC 302)」(소방청고시 제2025-16호, 2025. 12. 1. 시행)"
NFTC = "「인명구조기구의 화재안전기술기준(NFTC 302)」(국립소방연구원공고 제2026-12호, 2026. 3. 1. 시행)"
KFI = "「공기호흡기의 형식승인 및 제품검사의 기술기준」(소방청고시 제2024-12호, 2024. 4. 19. 개정)"
CHK = "「소방시설 자체점검사항 등에 관한 고시」(소방청고시 제2022-71호) 별지 제4호서식"
GAS = "「고압가스 안전관리법 시행규칙」(산업통상부령 제15호, 2026. 6. 11. 시행) 제39조 · 별표 22"
BOOK = "중앙소방학교 2026 공통교재 「화재대응능력 2급」"
KB2 = "한국소방안전원 「1급 소방안전관리자」 제2권(2026)"
VID = "중앙소방학교 「[화재 2급] 공기호흡기 장착 및 비상호흡법」 동영상(공공누리 제1유형 · 출처 표시)"
REF = "「공기호흡기 착용 교육 근거 레퍼런스(소방안전관리자)」(2026. 12. 10.)"

n = [0]
def nid():
    n[0] += 1
    return "s%04d" % n[0]

def T(x, y, w, h, html, fs=28, color="fg", weight=400, align="left", lh=1.4, **kw):
    e = dict(id=nid(), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color,
             weight=weight, align=align, lh=lh)
    e.update(kw); return e

def S(x, y, w, h, fill, html="", fs=28, color="#FFFFFF", shape="round", radius=16, **kw):
    e = dict(id=nid(), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html,
             fs=fs, color=color, radius=radius)
    e.update(kw); return e

def I(x, y, w, h, src, **kw):
    e = dict(id=nid(), type="image", x=x, y=y, w=w, h=h, src=src, radius=18)
    e.update(kw); return e

def L(x1, y1, x2, y2, stroke=GRY, sw=4, **kw):
    """두 점을 잇는 선(가로선 31px 보정은 쓰지 않도록 높이 · 너비를 최소 2로 둔다)."""
    x, y = min(x1, x2), min(y1, y2); w, h = max(2, abs(x2 - x1)), max(2, abs(y2 - y1))
    flip = (x2 - x1) * (y2 - y1) < 0
    e = dict(id=nid(), type="line", x=x, y=y, w=w, h=h, stroke=stroke, sw=sw, arrow="none")
    if flip: e["flip"] = True
    e.update(kw); return e

def BAR(x1, y1, x2, y2, fill, th=4, **kw):
    """두 점을 잇는 선을 회전한 가는 막대로 그림(완만한 선 요소가 아래로 밀려 그려지는 문제를 피함)."""
    import math
    ln = math.hypot(x2 - x1, y2 - y1); mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    e = S(round(mx - ln / 2), round(my - th / 2), round(ln) + 2, th, fill, shape="rect", radius=0, **kw)
    e["rot"] = round(math.degrees(math.atan2(y2 - y1, x2 - x1)), 2); return e

def V(x, y, w, h, url, poster, **kw):
    e = dict(id=nid(), type="embed", x=x, y=y, w=w, h=h, url=url, poster=poster, radius=18)
    e.update(kw); return e

def sp(t, c, w=700):
    return '<span style="color:%s;font-weight:%d">%s</span>' % (c, w, t)

def cnt(v):
    return '<span data-count="%s">%s</span>' % (v, v)

slides = []

# ── 배경
LT = "media/scba-bg-dark-1.jpg"; DKBG = "media/drone2nd-dark-bg.jpg"
LT_FX = [
    [{"t": "aura", "x": 86, "y": 22, "r": 34, "c": "orange", "a": 0.35, "s": 0.6}, {"t": "aura", "x": 8, "y": 88, "r": 30, "c": "sky", "a": 0.4, "s": 0.7},
     {"t": "dots", "x": 90, "y": 70, "r": 12, "c": "sky", "a": 0.25}, {"t": "flow", "y": 86, "r": 10, "c": "sky", "a": 0.18, "s": 0.5},
     {"t": "dust", "n": 14, "c": "sky", "a": 0.25}],
    [{"t": "aura", "x": 92, "y": 78, "r": 32, "c": "sky", "a": 0.4, "s": 0.6}, {"t": "aura", "x": 70, "y": 6, "r": 26, "c": "orange", "a": 0.3, "s": 0.7},
     {"t": "orbit", "x": 92, "y": 22, "r": 10, "c": "sky", "a": 0.25, "s": 0.5}, {"t": "flow", "y": 88, "r": 9, "c": "sky", "a": 0.2, "s": 0.5},
     {"t": "shine", "a": 0.25, "d": 3}],
    [{"t": "aura", "x": 6, "y": 12, "r": 26, "c": "sky", "a": 0.35, "s": 0.6}, {"t": "aura", "x": 90, "y": 90, "r": 34, "c": "orange", "a": 0.3, "s": 0.6},
     {"t": "dots", "x": 94, "y": 30, "r": 10, "c": "sky", "a": 0.22}, {"t": "ring", "x": 94, "y": 30, "r": 6, "c": "sky", "a": 0.3, "s": 0.6},
     {"t": "dust", "n": 12, "c": "sky", "a": 0.22}],
]
lt_i = [0]
PFX = [{"t": "dust", "n": 10, "c": "white", "a": 0.18}]
GEN = "\n[배경 그림] ChatGPT 로 만든 설명용 그림(2026-12-10) — 실제 제품 · 장소 사진이 아님"
def lbg():
    k = lt_i[0] % 3; lt_i[0] += 1
    return {"src": LT, "tone": "none", "dim": 0, "motion": "pan-right" if lt_i[0] % 2 else "pan-left", "speed": 0.4, "amt": 0.35, "fx": LT_FX[k]}

def dbg(fx=None, motion="zoom-in", src=None):
    return {"src": src or DKBG, "tone": "none", "dim": 0, "motion": motion, "speed": 0.5, "amt": 0.5,
            "fx": (fx or []) + [{"t": "embers", "n": 16, "c": "amber", "a": 0.35, "s": 0.6}, {"t": "sweep", "c": "white", "a": 0.25, "d": 1.4}]}

def light(id, time, kicker, title, els, notes, badge=None, tip=None, tipstep=None, section=None, tfs=56):
    e = [S(128, 80, 44, 4, ORG, shape="rect", radius=0, anim="wipe"),
         T(188, 62, 1100, 36, kicker, fs=24, color=ORL, weight=700, ls=0.12, anim="fade"),
         T(128, 108, 1664 if not badge else 1300, 150, title, fs=tfs, color="title", weight=700, lh=1.22)]
    if badge:
        w = 44 + 24 * len(badge)
        e.append(S(1792 - w, 60, w, 48, NAVY, badge, fs=24, radius=24, weight=700, anim="fade"))
    e += els
    if tip:
        st = tipstep if tipstep is not None else (max([x.get("step", 0) for x in els] + [0]) + 1)
        e.append(S(128, 892, 1664, 80, NAVY, sp("핵심", ORL) + "　" + tip, fs=28, radius=18,
                   align="left", weight=500, step=st, anim="wipe", dur=0.9))
    s = dict(id=id, layout="free", time=time, bg=lbg(), els=e, notes=notes)
    if section: s["section"] = section
    slides.append(s)

def dark_section(id, num, kicker, title, sub, notes, section, card=None, vcard=None, time="", photo=None):
    """어두운 장 구분 — 왼쪽 글 · 오른쪽 실제 영상 화면 카드."""
    e = [T(128, 220, 400, 150, num, fs=150, color=DK, weight=700, lh=1, font="mono", anim="fade", alpha=0.9),
         S(128, 404, 72, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.1),
         T(220, 388, 640, 40, kicker, fs=24, color=ORL, weight=700, ls=0.16, anim="fade", delay=0.15),
         T(128, 448, 860, 260, title, fs=88, color="#FFFFFF", weight=700, lh=1.18, anim="rise", delay=0.3, dur=1),
         T(128, 724, 820, 170, sub, fs=30, color=SUB, lh=1.5, anim="rise", delay=0.6)]
    if card and not photo:
        e.append(I(1060, 150, 740, 780, card, radius=28, kb="zoom-in", kbSpeed=0.5, kbAmt=0.5, anim="zoom", delay=0.2, dur=1.2, shadow=True, shine=True))
    if vcard and not photo:
        e.append(I(1060, 150, 740, 780, vcard[1], vsrc=vcard[0], zoom=1.3, px=50, py=12, radius=28, anim="zoom", delay=0.2, dur=1.2, shadow=True))
    if not photo:
        e.append(S(1060, 870, 740, 60, "rgba(11,27,51,0.78)", "중앙소방학교 교육 영상 화면", fs=24, color=SUB, shape="rect", radius=0, weight=500, anim="fade", delay=0.8))
    s = dict(id=id, layout="free", bare=True, tr="zoom", bg=dbg(src=photo, fx=PFX) if photo else dbg(), els=e, notes=(notes + GEN) if photo else notes, section=section)
    if time: s["time"] = time
    slides.append(s)

# ═════════════════════════════ 도입
e = [T(128, 96, 900, 36, "인천소방학교 · 소방안전관리자 교육", fs=24, color="#FFFFFF", weight=600, anim="fade"),
     S(128, 196, 64, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.1, emph="pulse", emphAt=0),
     T(212, 178, 700, 40, "SCBA · 인명구조기구", fs=24, color=ORL, weight=700, ls=0.16, anim="fade", delay=0.15),
     T(128, 240, 860, 330, "공기호흡기,<br>" + sp("내 손으로", ORL) + "<br>써 봅니다", fs=92, color="#FFFFFF", weight=700, lh=1.14, anim="rise", delay=0.3, dur=1.1),
     T(128, 600, 820, 110, "이론 24분 · 실습 96분<br>80명 전원, 직접 착용하고 마칩니다", fs=32, color=SUB, lh=1.5, anim="rise", delay=0.7)]
meta = [("대상", "소방안전관리자 약 80명", 128, 380), ("시간", "120분", 540, 200)]
for i, (k, v, x, w) in enumerate(meta):
    y = 760 if i < 2 else 872
    e += [T(x, y, w, 34, k, fs=24, color=ORL if i < 2 else DK, weight=700, ls=0.1, anim="fade", delay=1 + i * 0.08),
          T(x, y + 34, w, 44, v, fs=28, color="#FFFFFF", weight=600, anim="fade", delay=1 + i * 0.08)]
e += [S(128, 866, 820, 2, "rgba(255,255,255,0.16)", shape="rect", radius=0, anim="wipe", delay=1.1),
      I(128, 890, 80, 86, "media/promo-ryu-ifa-emblem.png", radius=0, fit="contain", anim="zoom", delay=1.2),
      T(228, 904, 700, 60, "인천소방학교　" + sp("김태의", "#FFFFFF", 800), fs=36, color="#FFFFFF", weight=600, lh=1.5, anim="left", delay=1.3)]
slides.append(dict(id="cover", layout="free", bare=True, tr="fade", section="도입", bg=dbg(PFX, src="media/scba-bg-cover.jpg"), els=e,
                   notes="[시간] 교육 시작 전\n교육 시작 전에 띄워 두는 표지입니다. 아래에 인천소방학교 교표와 강사 이름(김태의)을 넣었습니다.\n[출처] 교안 전체 근거: " + REF + GEN))

# ═════════════════════════════ 교수요원 소개 (드론 교안 2장을 옮겨 다시 만듦)
A = "../assets/"
e = [S(110, 80, 44, 4, ORG, shape="rect", radius=0, anim="wipe"),
     T(170, 62, 900, 36, "INSTRUCTOR · 교수요원 소개", fs=24, color=ORL, weight=700, ls=0.16, anim="fade"),
     T(110, 104, 1000, 84, "오늘 함께할 " + sp("교수요원", ORL), fs=60, color="#FFFFFF", weight=700, lh=1.3, anim="rise", delay=0.1),
     T(1300, 46, 490, 40, "인천소방학교", fs=28, color="#FFFFFF", weight=700, align="right", anim="fade"),
     T(1300, 84, 490, 34, "지휘역량강화센터", fs=24, color=SUB, align="right", anim="fade"),
     I(1806, 38, 76, 76, A + "cpr-center-patch.png", radius=38, anim="zoom")]
# 왼쪽 인물 카드
e += [S(110, 210, 400, 600, "rgba(255,255,255,0.04)", shape="round", radius=24, stroke="rgba(255,255,255,0.14)", sw=2, anim="fade"),
      I(110, 210, 400, 600, A + "cpr-intro-uniform2.jpg", radius=24, px=50, py=4, zoom=1.0, anim="zoom", dur=1.1, shadow=True),
      S(110, 640, 400, 170, "rgba(6,16,30,0.62)", shape="rect", radius=0, anim="fade", delay=0.3),
      T(138, 660, 360, 80, sp("소방위", SUB, 500) + "　김태의", fs=52, color="#FFFFFF", weight=800, lh=1.4, anim="rise", delay=0.4),
      T(138, 742, 360, 40, "인천소방학교 지휘역량강화센터", fs=24, color=ORL, weight=700, anim="fade", delay=0.5),
      S(110, 830, 400, 140, "rgba(255,255,255,0.05)", shape="round", radius=20, stroke="rgba(255,193,7,0.45)", sw=2, anim="rise", delay=0.6),
      I(130, 850, 96, 100, A + "cpr-award-laurel.svg", radius=0, fit="contain", anim="pop", delay=0.8),
      T(244, 846, 260, 34, "2026 · AWARD", fs=24, color="#FFD43B", weight=700, ls=0.14, anim="fade", delay=0.7),
      T(244, 880, 260, 52, "인천119대상", fs=40, color="#FFFFFF", weight=800, lh=1.3, anim="fade", delay=0.75),
      S(244, 934, 124, 34, "#FFD43B", "특별승진", fs=24, color="#1A1200", weight=800, radius=17, anim="pop", delay=0.9)]
# 경력 타임라인(클릭 1)
car = [("2015.06", "구급 특채 임용<br>구급대원"), ("2018", "119항공대"), ("2020", "구급훈련교관"),
       ("2022", "인천소방본부<br>구급담당"), ("2024", "현장지휘업무"), ("2026.04", "소방청<br>드론리더팀")]
e += [T(580, 210, 400, 36, "CAREER · 경력", fs=24, color=ORL, weight=700, ls=0.16, step=1, anim="fade"),
      S(592, 325, 1025, 3, "rgba(156,195,255,0.35)", shape="rect", radius=0, step=1, anim="wipe", dur=1.2),
      S(1412, 324, 205, 5, ORG, shape="rect", radius=0, step=1, anim="wipe", delay=1.0)]
for i, (y, t) in enumerate(car):
    x = 580 + i * 205; hot = i >= 4
    e += [T(x, 254, 200, 50, y, fs=32, color=ORL if i == 5 else DK, weight=700, font="mono", step=1, anim="fade", delay=0.15 * i),
          S(x + 2, 316, 22, 22, ORG if i == 5 else "#5CD3FF", shape="ellipse", step=1, anim="pop", delay=0.15 * i,
            **({"idle": "ripple", "idleC": "255,169,77", "idleA": 0.6, "idleP": 2.2} if i == 5 else {})),
          T(x, 352, 200, 80, t, fs=24, color="#FFFFFF" if hot else SUB, weight=700 if hot else 500, lh=1.45, step=1, anim="rise", delay=0.15 * i)]
e.append(T(580, 430, 600, 36, sp("하트세이버 1회 · 브레인세이버 1회", ORL), fs=24, step=1, anim="fade", delay=0.9))
# 자격(클릭 2) — 오늘 주제와 이어지는 자격은 주황 꼬리표
lic = [("드론 · 통신", ["드론 실기평가조종자", "드론정비사 1급", "육상무선통신사"], None),
       ("응급 · 구조", ["응급구조사 1급", "인명구조사 2급", "수상구조사 1급", "잠수기능사"], 1),
       ("화재 · 위험물", ["화재대응 2급", "화재감식기사 · 산업기사", "위험물기능사"], 0)]
e.append(T(580, 494, 400, 36, "LICENSE · 자격", fs=24, color=ORL, weight=700, ls=0.16, step=2, anim="fade"))
for i, (h, items, hot) in enumerate(lic):
    x = 580 + i * 420
    e += [T(x, 540, 390, 44, h, fs=30, color="#FFFFFF", weight=700, step=2, anim="fade", delay=0.1 * i),
          S(x, 588, 390, 2, "rgba(156,195,255,0.35)", shape="rect", radius=0, step=2, anim="wipe", delay=0.1 * i)]
    for j, t in enumerate(items):
        on = hot == j
        e.append(T(x, 602 + j * 36, 390, 36, (sp(t, ORL, 800) + sp("　● 오늘 주제", ORL, 600) if on else t), fs=24, color=SUB, lh=1.45, step=2, anim="fade", delay=0.1 * i + 0.05 * j))
# 현장 활동 사진(클릭 3)
act = [("drone2nd-act1.jpg", "구급 현장 활동", "신속하고 정확한 응급처치", 40), ("drone2nd-act2.jpg", "항공 구조 임무", "항공자원을 활용한 인명구조", 40),
       ("drone2nd-act3.jpg", "구급 교육 · 행정", "훈련교관부터 본부 구급담당까지", 40), ("drone2nd-act4-icp.jpg", "긴급구조통제단 운영", "통합 지휘 및 자원 통제", 50),
       ("drone2nd-act5-edu.jpg", "드론 교육 운영", "현장 대원 드론 실습 교육", 50)]
for i, (f, t, d, py) in enumerate(act):
    x = 580 + i * 250
    e += [I(x, 770, 230, 136, A + f, radius=14, py=py, step=3, anim="rise", delay=0.1 * i, shadow=True),
          T(x, 914, 240, 40, t, fs=26, color="#FFFFFF", weight=700, step=3, anim="fade", delay=0.1 * i + 0.1),
          T(x, 950, 240, 66, d, fs=24, color=SUB, lh=1.3, step=3, anim="fade", delay=0.1 * i + 0.1)]
slides.append(dict(id="inst", layout="free", bare=True, tr="fade", section="도입",
                   bg={"src": LT, "tone": "none", "dim": 0, "motion": "zoom-in", "speed": 0.4, "amt": 0.3,
                       "fx": [{"t": "aura", "x": 90, "y": 10, "r": 30, "c": "orange", "a": 0.25, "s": 0.6}, {"t": "dust", "n": 12, "c": "white", "a": 0.15}]}, els=e,
                   notes="[시간] 교육 시작 직후 1분 이내 · 클릭 3번 — 120분 시간표에는 따로 잡지 않음(표지 · 첫 질문 사이에 짧게)\n\"인천소방학교 지휘역량강화센터 소방위 김태의입니다.\"\n(클릭 1 · 경력) \"2015년 구급대원으로 시작해 119항공대, 구급훈련교관, 본부 구급담당, 현장지휘업무를 거쳐 올해 4월부터 소방청 드론리더팀 활동을 하고 있습니다.\"\n(클릭 2 · 자격) \"오늘 실습 순서의 근거가 되는 화재대응 2급, 그리고 인명구조사 자격을 갖고 있습니다.\"\n(클릭 3 · 현장 사진) \"오늘은 여러분 80명이 모두 한 번씩 직접 써 보고 가시도록 돕겠습니다.\"\n[출처] 드론 교안 「현장지휘관의 두 번째 눈 드론 활용 전략」 2장(교수요원 소개)의 경력 · 자격 · 수상 · 사진을 그대로 옮김 — 내용은 바꾸지 않음\n[구분] '오늘 주제' 꼬리표(화재대응 2급 · 인명구조사 2급)는 강사가 이번 교안에 맞춰 강조한 표시"))

e = [S(128, 250, 72, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.1, emph="pulse", emphAt=0),
     T(220, 232, 700, 40, "첫 질문 · 손을 들어 주십시오", fs=24, color=ORL, weight=700, ls=0.12, anim="fade", delay=0.15),
     T(128, 286, 900, 400, "우리 건물<br>공기호흡기,<br>" + sp("꺼내 써 본 분", ORL) + "<br>계십니까?", fs=80, color="#FFFFFF", weight=700, lh=1.16, anim="rise", delay=0.3, dur=1),
     T(128, 712, 860, 170, "불이 나면 이 장비를 가장 먼저 꺼내는 사람은<br>소방대가 아니라 " + sp("건물에 있는 우리", "#FFFFFF") + "입니다.", fs=32, color=SUB, lh=1.55, step=1, anim="rise"),
     ]
slides.append(dict(id="ask", layout="free", time="1분", bare=True, tr="fade", bg=dbg(PFX, src="media/scba-bg-ask.jpg"), els=e,
                   notes="[시간] 1분 · 클릭 1번\n\"우리 건물에 공기호흡기가 있는 분, 손 들어 보십시오. (손을 든 채로) 그중에 실제로 꺼내서 써 본 분은 손을 그대로 들고 계십시오.\" 대부분 손을 내립니다.\n(클릭) \"불이 나면 이 장비를 가장 먼저 꺼내는 사람은 소방대가 아니라 건물에 있는 여러분입니다. 오늘은 80명 모두 한 번씩 직접 써 보고 나갑니다.\"\n[구분] 강사 의견(문제 제기)" + GEN))

ag = [("24분", "이론", "왜 · 어디에 · 어떻게 · 주의 · 시범"), ("4분", "실습 안내", "조 · 짝 · 착용 카드 · 안전"),
      ("84분", "실습 7회전", "2인 1조 · 6레인 · 회전당 12분"), ("8분", "정리", "활동지 풀이 · 질의 · 장비 정리")]
e = []
for i, (k, t, d) in enumerate(ag):
    y = 300 + i * 140; big = i == 2
    e += [S(128, y, 1664, 120, NAVY if big else "card", shape="round" if big else "card", radius=18, step=i + 1, anim="rise"),
          T(168, y + 22, 220, 76, k, fs=44, color=ORL if big else "accent", weight=700, font="mono", lh=1.4, step=i + 1, anim="rise"),
          T(420, y + 18, 480, 84, t, fs=40, color="#FFFFFF" if big else "title", weight=700, lh=1.6, step=i + 1, anim="rise"),
          T(900, y + 30, 860, 60, d, fs=28, color=SUB if big else "fg", lh=1.5, step=i + 1, anim="rise")]
light("agenda", "1분", "진행 순서 · 120분", "이론은 짧게, 실습은 " + sp("전원", ORG) + " 끝까지", e,
      "[시간] 1분 · 클릭 4번\n\"이론은 24분만 하겠습니다. (클릭) 안내 4분 뒤에 (클릭) 84분 동안 7번 돌아가며 80명 전원이 직접 착용합니다. (클릭) 마지막 8분은 활동지 풀이와 질문입니다.\"\n\"이론 20%, 실습 80% 입니다.\"\n[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅲ 시간 운영표",
      tip="명찰의 조 번호(1~7조) · 짝 번호를 확인해 두십시오.", section="도입")

e = []
cards = [("화재예방법 제24조 제5항", "소방안전관리자의 업무", "제4호 소방시설 관리<br>제5호 소방훈련 · 교육<br>제8호 화재 시 " + sp("초기대응", ORG)),
         ("화재예방법 제37조 제1항", "근무자 소방훈련 · 교육", "근무자에게 소화 · 통보 · 피난<br>훈련과 교육을 해야 함"),
         ("같은 법 시행규칙 제36조", "횟수 · 기록", sp("연 1회 이상", ORG) + " 실시<br>결과 기록부 " + sp("2년", ORG) + " 보관")]
for i, (k, t, d) in enumerate(cards):
    x = 128 + i * 563
    e += [S(x, 300, 538, 560, "card", shape="card", radius=20, step=i + 1, anim="rise"),
          S(x, 300, 538, 10, ACC, shape="rect", radius=0, step=i + 1, anim="rise"),
          T(x + 36, 340, 470, 40, k, fs=24, color="accent", weight=700, step=i + 1, anim="rise"),
          T(x + 36, 396, 470, 70, t, fs=36, color="title", weight=700, lh=1.3, step=i + 1, anim="rise"),
          S(x + 36, 486, 60, 4, ORG, shape="rect", radius=0, step=i + 1, anim="wipe"),
          T(x + 36, 520, 470, 320, d, fs=34, color="fg", lh=1.6, step=i + 1, anim="rise")]
light("why", "2분", "도입 · 왜 배우나", "장비를 " + sp("관리", ORG) + "하는 사람이 " + sp("쓸 줄", ORG) + "도 알아야 합니다", e,
      "[시간] 2분 · 클릭 4번\n(클릭) \"화재예방법 제24조 제5항은 소방안전관리자의 업무로 소방시설 관리, 소방훈련과 교육, 그리고 화재 시 초기대응을 정하고 있습니다.\"\n(클릭) \"제37조는 근무자에게 소화 · 통보 · 피난 훈련과 교육을 하도록 합니다.\"\n(클릭) \"시행규칙 제36조에 따라 연 1회 이상 하고, 결과는 2년간 보관합니다. 오늘 배운 것을 우리 직원에게 그대로 전해 주시면 됩니다.\"\n[출처] " + LAW_A + " 제24조 제5항 제4 · 5 · 8호, 제37조 제1항 / " + LAW_R + " 제36조\n[확인 필요] 시행규칙 제36조의 '요청 시 2회 범위 추가' 등 세부 조항은 원문 대조 후 설명",
      badge="화재예방법", tip="오늘 배운 순서를 우리 직원 교육(연 1회 이상)에 그대로 쓰십시오.")

# ═════════════════════════════ 1부 우리 건물은 대상인가
dark_section("ch1", "01", "1부 · 우리 건물", "우리 건물은<br>" + sp("비치 대상", ORL) + "입니까", "어떤 건물에, 몇 개를, 어디에 두는가",
             "[시간] 0분 — 바로 다음 장으로\n\"먼저 우리 건물이 공기호흡기를 둬야 하는 건물인지 보겠습니다.\"", "1부 우리 건물", card="media/scba-p-check.jpg", photo="media/scba-bg-ch1.jpg")

e = []
grp = [("7층 이상 관광호텔", "관광호텔 용도로 쓰는 층", "방열복 · 방화복 · " + sp("공기호흡기", ORG) + " · 인공소생기", ACC),
       ("5층 이상 병원", "병원 용도로 쓰는 층", "방열복 · 방화복 · " + sp("공기호흡기", ORG), ACC),
       ("공기호흡기만", "", "수용인원 100명 이상 영화상영관<br>대규모점포 · 지하역사 · 지하상가<br>이산화탄소소화설비 설치 대상<br>(호스릴 방식 제외)", ORG)]
for i, (t, s2, d, c) in enumerate(grp):
    x = 128 + i * 563
    e += [S(x, 300, 538, 540, "card", shape="card", radius=20, step=i + 1, anim="rise"),
          S(x + 36, 336, 130, 44, c, "%d" % (i + 1), fs=26, radius=22, weight=700, step=i + 1, anim="pop"),
          T(x + 36, 400, 470, 60, t, fs=38, color="title", weight=700, step=i + 1, anim="rise"),
          T(x + 36, 462, 470, 40, s2 or "&nbsp;", fs=24, color="muted", weight=500, step=i + 1, anim="rise"),
          S(x + 36, 516, 60, 4, c, shape="rect", radius=0, step=i + 1, anim="wipe"),
          T(x + 36, 546, 476, 290, d, fs=34 if i < 2 else 30, color="fg", lh=1.6, step=i + 1, anim="rise")]
light("target", "3분", "1부 · 비치 대상", "이 건물이면 " + sp("공기호흡기", ORG) + "를 둬야 합니다", e,
      "[시간] 3분 · 클릭 4번\n(클릭) \"지하층을 포함해 7층 이상인 건물의 관광호텔 층에는 방열복 또는 방화복, 공기호흡기, 인공소생기를 둡니다.\"\n(클릭) \"5층 이상 건물의 병원 층에는 방열복 또는 방화복과 공기호흡기를 둡니다.\"\n(클릭) \"공기호흡기만 두는 곳은 수용인원 100명 이상 영화상영관, 대규모점포, 지하역사, 지하상가, 그리고 이산화탄소소화설비를 설치한 건물입니다. 호스릴 방식은 빠집니다.\"\n(클릭) \"내 건물이 해당되는 분, 손 들어 보십시오.\" — 해당 용도를 두세 명에게 묻습니다.\n[출처] " + DEC + " 별표 4 제3호 나목 1) · 2) · 3)\n[참고] 층수는 '지하층을 포함하는 층수' 기준",
      badge="시행령 별표 4", tip="내 건물 용도가 해당되면 손을 들어 주십시오 — 활동지 1번 문항입니다.")

e = []
rows = [("관광호텔", "각 2개 이상", "로비 · 프런트 등 잘 보이는 곳", "제1호"),
        ("병원", "각 2개 이상", "로비 · 접수 · 수납처 등 잘 보이는 곳", "제2호"),
        ("영화상영관 · 대규모점포 · 지하역사 · 지하상가", sp("층마다 2개 이상", ORG), "층마다", "제3호"),
        ("이산화탄소소화설비 설치 대상", "1개 이상", "설비 설치 장소 " + sp("출입구 외부 인근", ORG), "제4호")]
e += [S(128, 296, 1664, 70, NAVY, "", radius=14, anim="fade"),
      T(160, 308, 640, 50, "대상", fs=26, color="#FFFFFF", weight=700, anim="fade"),
      T(840, 308, 300, 50, "수량", fs=26, color="#FFFFFF", weight=700, anim="fade"),
      T(1160, 308, 480, 50, "위치", fs=26, color="#FFFFFF", weight=700, anim="fade"),
      T(1640, 308, 140, 50, "조항", fs=26, color="#FFFFFF", weight=700, anim="fade")]
for i, (a, b, c, d) in enumerate(rows):
    y = 380 + i * 118
    e += [S(128, y, 1664, 106, "card", shape="card", radius=14, step=i + 1, anim="rise"),
          T(160, y + 14, 660, 80, a, fs=28, color="title", weight=700, lh=1.35, valign="middle", step=i + 1, anim="rise"),
          T(840, y + 14, 300, 80, b, fs=28, color="fg", weight=600, valign="middle", step=i + 1, anim="rise"),
          T(1160, y + 14, 470, 80, c, fs=27, color="fg", lh=1.35, valign="middle", step=i + 1, anim="rise"),
          T(1640, y + 14, 140, 80, d, fs=26, color="muted", valign="middle", step=i + 1, anim="rise")]
light("count", "2분", "1부 · 수량과 위치", "몇 개를, 어디에 둡니까", e,
      "[시간] 2분 · 클릭 5번\n한 줄씩 띄우며 읽습니다.\n\"관광호텔과 병원은 각 2개 이상을 로비나 프런트, 접수 · 수납처처럼 잘 보이는 곳에 둡니다.\"\n\"영화상영관 · 대규모점포 · 지하역사 · 지하상가는 층마다 2개 이상입니다.\"\n\"이산화탄소소화설비가 있으면, 그 설비가 설치된 장소의 출입구 바깥 가까운 곳에 1개 이상 둡니다. 들어가기 전에 쓰라는 뜻입니다.\"\n[출처] " + NFPC + " 제4조 제1항 제1~4호",
      badge="NFPC 302 제4조", tip="이산화탄소소화설비 장소는 들어가기 전에 쓰도록 출입구 바깥에 둡니다.")

e = [S(128, 300, 760, 560, NAVY, "", radius=24, anim="zoom"),
     S(208, 360, 600, 150, "#2B8A3E", "인명구조기구", fs=56, radius=16, weight=700, anim="pop", delay=0.3, idle="glow", idleC="140,233,154", idleA=0.5, idleP=4),
     T(208, 530, 600, 40, "축광식표지(어두워도 빛남)", fs=26, color=SUB, align="center", anim="fade", delay=0.5),
     S(208, 600, 600, 200, "#FFFFFF", "", radius=12, anim="pop", delay=0.6),
     T(240, 620, 540, 40, "사용방법 표지", fs=28, color=NAVY, weight=700, anim="fade", delay=0.7),
     T(240, 668, 540, 120, "① 등지게를 멘다　② 면체를 쓴다<br>③ 용기밸브를 연다 …", fs=24, color="#495057", lh=1.5, anim="fade", delay=0.8)]
pts = [("화재 시 " + sp("쉽게 꺼낼 수 있는", ORG) + " 곳", "잠긴 창고 · 물건에 가린 곳은 안 됩니다", "제4조 제2항"),
       ("가까운 곳에 " + sp("「인명구조기구」 축광식표지", ORG), "어두운 연기 속에서도 보이도록", "제4조 제3항"),
       ("그 옆에 " + sp("사용방법 표지", ORG), "처음 쓰는 사람도 따라 할 수 있게", "제4조 제3항")]
for i, (t, d, k) in enumerate(pts):
    y = 300 + i * 190
    e += [S(940, y, 852, 170, "card", shape="card", radius=18, step=i + 1, anim="left"),
          T(980, y + 22, 780, 50, t, fs=32, color="title", weight=700, step=i + 1, anim="left"),
          T(980, y + 80, 560, 70, d, fs=26, color="fg", lh=1.4, step=i + 1, anim="left"),
          T(1560, y + 86, 210, 40, k, fs=24, color="muted", align="right", step=i + 1, anim="left")]
light("sign", "1분", "1부 · 표지와 반출", "보이고, " + sp("바로 꺼낼 수", ORG) + " 있어야 합니다", e,
      "[시간] 1분 · 클릭 3번\n\"공기호흡기는 불이 났을 때 쉽게 꺼낼 수 있는 곳에 둡니다. (클릭) 가까운 곳에 '인명구조기구'라고 쓴 축광식표지를 붙이고, (클릭) 그 옆에 사용방법 표지를 붙입니다.\"\n\"돌아가시면 보관함 앞에 물건이 쌓여 있지 않은지, 표지가 떨어지지 않았는지 보십시오.\"\n왼쪽 그림은 이해를 돕기 위한 표지 모형입니다(실제 규격 · 문구 아님).\n[출처] " + NFPC + " 제4조 제2항 · 제3항\n[확인 필요] " + NFTC + " 표 2.1.1.1 에는 '층마다 두는 공기호흡기 중 일부를 직원이 상주하는 인근 사무실에 둘 수 있다'는 단서가 있으나, 성능기준(NFPC 302)에는 이 단서가 없음 — 질문이 나오면 '관할 소방서 · 국립소방연구원에 확인 중'으로 답함",
      badge="NFPC 302 제4조", tip="돌아가서 보관함 앞 · 표지 · 사용방법 표지를 사진으로 찍어 두십시오.")

# ═════════════════════════════ 2부 장비 알기
dark_section("ch2", "02", "2부 · 장비 알기", "공기호흡기는<br>" + sp("무엇으로", ORL) + " 되어 있나", "구성 · 성능 · 몇 분 쓸 수 있나",
             "[시간] 0분 — 바로 다음 장으로", "2부 장비 알기", card="media/scba-p-down.jpg", photo="media/scba-bg-ch2.jpg")

# 10장 — 부품 지도(드론 교안 기종 장처럼: 점 → 꺾인 선 → 이름)
CY, OR2, RD, GN = "#5CD3FF", "#FFA94D", "#FF7B7B", "#C3E86A"
GRP = [(CY, "면체 계통"), (OR2, "용기 계통"), (RD, "압력 · 경보"), (GN, "등지게")]
# (번호, 이름, 설명, 무리, 점 x, 점 y, 쪽, 밑줄 y)
PARTS = [("②", "대기호흡장치", "대기호흡 ↔ 양압호흡 전환", 0, 852, 422, "L", 560),
         ("①", "면체", "얼굴(안면)을 보호", 0, 706, 684, "L", 690),
         ("④", "양압조정기", "면체 안 압력을 바깥보다 높게 유지", 0, 712, 850, "L", 820),
         ("③", "용기밸브", "공기를 열고 닫음 · 안전장치 부착", 1, 1100, 884, "L", 950),
         ("⑧", "등지게", "어깨끈 · 허리벨트 · 가슴끈으로 고정", 3, 1288, 344, "R", 330),
         ("⑨", "공기용기", "고압 공기 충전 용기 — 산소 아님", 1, 1095, 546, "R", 470),
         ("⑤", "압력계", "남은 공기량(bar)", 2, 1316, 569, "R", 610),
         ("⑥", "경보기", "압력이 낮아지면 경보음(교재 약 55 bar)", 2, 1311, 697, "R", 750),
         ("⑦", "점멸장치", "밸브 열면 켜지고, 잔압 빠지면 꺼짐", 1, 1095, 794, "R", 890)]
STEP = {0: 1, 1: 2, 2: 3, 3: 4}
e = [S(128, 80, 44, 4, ORG, shape="rect", radius=0, anim="wipe"),
     T(188, 62, 1100, 36, "2부 · 구성 — 공기호흡기 10개 부품", fs=24, color=ORL, weight=700, ls=0.12, anim="fade"),
     T(128, 104, 1200, 84, "부품은 열 개, 기억은 " + sp("네 덩어리", ORL), fs=60, color="#FFFFFF", weight=700, lh=1.3, anim="rise", delay=0.1),
     T(128, 190, 1200, 44, sp("기억 포인트", ORL) + "　면체 · 용기 · 압력계와 경보기 · 등지게", fs=26, color=SUB, anim="fade", delay=0.3),
     T(1300, 62, 492, 36, "근거 · 1급 소방안전관리자 제2권 137~138쪽", fs=24, color="#8FA3BF", align="right", anim="fade")]
for (no, nm, d, g, px, py, side, ly) in PARTS:
    c = GRP[g][0]; st = STEP[g]
    if side == "L":
        x0, x1, tx, al = 110, 470, 110, "left"
        e += [S(x0, ly - 1, 360, 3, c, shape="rect", radius=0, step=st, anim="wipe", op=0.85),
              BAR(x1, ly, px, py, "rgba(8,18,34,0.75)", th=10, step=st, anim="fade"), BAR(x1, ly, px, py, c, th=4, step=st, anim="fade")]
    else:
        x0, x1, tx, al = 1450, 1810, 1450, "right"
        e += [S(x0, ly - 1, 360, 3, c, shape="rect", radius=0, step=st, anim="wipe", op=0.85),
              BAR(x0, ly, px, py, "rgba(8,18,34,0.75)", th=10, step=st, anim="fade"), BAR(x0, ly, px, py, c, th=4, step=st, anim="fade")]
    e += [S(px - 15, py - 15, 30, 30, "rgba(8,18,34,0.55)", shape="ellipse", stroke=c, sw=4, step=st, anim="pop", idle="ripple", idleC="255,255,255", idleA=0.35, idleP=2.6),
          S(px - 5, py - 5, 10, 10, c, shape="ellipse", step=st, anim="pop"),
          T(tx, ly - 52, 360, 48, sp(no, c) + " " + nm, fs=32, color="#FFFFFF", weight=700, align=al, lh=1.4, step=st, anim="fade"),
          T(110 if side == "L" else 1410, ly + 8, 400, 40, d, fs=24, color=SUB, align=al, lh=1.4, step=st, anim="fade", x_=0)]
# ⑩ 보조마스크 — 사진에 없어 왼쪽 위 작은 카드로
e += [I(110, 268, 150, 170, "media/scba-parts-aux.jpg", radius=14, step=1, anim="zoom"),
      T(280, 288, 300, 48, sp("⑩", CY) + " 보조마스크", fs=32, color="#FFFFFF", weight=700, step=1, anim="fade"),
      T(280, 342, 300, 80, "반면형 · 음압형<br>(디맨드 밸브) 마스크", fs=24, color=SUB, lh=1.4, step=1, anim="fade"),
      S(110, 451, 360, 3, CY, shape="rect", radius=0, step=1, anim="wipe", op=0.85)]
# 네 덩어리 범례(아래 가운데)
for i, (c, t) in enumerate(GRP):
    x = 600 + i * 185
    e += [S(x, 1010, 18, 18, c, shape="ellipse", step=i + 1, anim="pop"),
          T(x + 28, 996, 160, 40, t, fs=24, color="#FFFFFF", weight=600, step=i + 1, anim="fade")]
for el in e: el.pop("x_", None)
slides.append(dict(id="parts", layout="free", time="2분", bare=True, tr="fade",
                   bg={"src": "media/scba-parts-hero.jpg", "tone": "none", "dim": 0, "motion": "zoom-in", "speed": 0.4, "amt": 0.3,
                       "fx": [{"t": "dust", "n": 10, "c": "white", "a": 0.15}]}, els=e,
                   notes="[시간] 2분 · 클릭 4번 — 실제 장비 1세트를 들어 보이며 설명\n(클릭 1 · 하늘색 면체 계통) \"얼굴을 보호하는 면체, 앞의 양압조정기가 면체 안 압력을 바깥보다 높게 유지해 오염된 공기가 못 들어오게 합니다. 대기호흡장치는 면체를 쓴 채로 용기 공기를 쓰지 않고 바깥 공기로 숨 쉬게 해 줍니다. 보조마스크는 입과 코만 덮는 반면형 마스크입니다.\"\n(클릭 2 · 주황 용기 계통) \"공기용기에는 산소가 아니라 고압 공기가 들어 있습니다. 용기밸브로 열고 닫고, 밸브에는 과열 · 과충전으로 터지는 것을 막는 안전장치가 붙어 있습니다. 점멸장치는 밸브를 열면 저절로 켜지고, 밸브를 잠그고 호스의 남은 압력이 빠지면 꺼집니다.\"\n(클릭 3 · 빨강 압력 · 경보) \"압력계로 남은 공기를 보고, 압력이 낮아지면 경보기가 울립니다. 교재는 약 55 bar, 형식승인 기준은 7.5 MPa(약 75 bar) 안팎입니다. 우리 건물 제품의 값은 설명서로 확인하십시오.\"\n(클릭 4 · 연두 등지게) \"등지게로 용기를 등에 짊어집니다.\"\n\"부품은 열 개지만, 기억은 네 덩어리면 됩니다.\"\n[출처] 부품 번호 · 이름 · 설명: " + KB2 + " 제1편 제8장 02 인명구조기구 4) 공기호흡기(양압형) 구성(137쪽 글 · 138쪽 그림, 교재가 밝힌 원출처: 중앙소방학교 「화재대응능력 2급」 2025년) / 경보 7.5±0.5 MPa: " + KFI + " 제4조 제9항\n[구분] 네 덩어리 묶음은 강사 정리 · 경보 압력은 교재(약 55 bar)와 형식승인 기준(약 75 bar)이 다름 → 실습 장비 설명서 값을 함께 말함\n[그림] 큰 장비 사진은 ChatGPT 로 만든 설명용 그림(2026-12-10) — 부품 위치는 교재 그림(138쪽)과 제품마다 다를 수 있음(교재 그림의 ⑥ 경보기는 등판 쪽, ⑦ 점멸장치는 용기밸브 옆 감압부). 보조마스크 작은 그림은 사용자 제공 그림에서 오려 냄"))

st = [("30", "분 이상", "사용시간", "40 L/분으로 숨 쉴 때 · 15분 단위(30 · 45 · 60분 …)"),
      ("75", "bar 안팎", "경보 압력", "7.5 ± 0.5 MPa 에서 경보가 울려야 함"),
      ("200", "L 이상", "경보 때 남은 공기", "경보가 울려도 이만큼은 남아 있어야 함"),
      ("90", "dB 이상", "경보 소리", "1 m 거리 · 2,000 ~ 4,000 Hz")]
e = []
for i, (v, u, t, d) in enumerate(st):
    x = 128 + i * 420; hot = i in (1, 2)
    e += [S(x, 300, 400, 560, NAVY if hot else "card", shape="round" if hot else "card", radius=20, step=i + 1, anim="rise"),
          T(x + 32, 336, 340, 40, t, fs=28, color=ORL if hot else "accent", weight=700, step=i + 1, anim="rise"),
          T(x + 32, 400, 360, 150, cnt(v), fs=120, color="#FFFFFF" if hot else "title", weight=700, font="mono", lh=1.1, step=i + 1, anim="pop"),
          T(x + 32, 540, 340, 50, u, fs=32, color="#FFFFFF" if hot else "title", weight=600, step=i + 1, anim="rise"),
          T(x + 32, 616, 340, 230, d, fs=29, color=SUB if hot else "fg", lh=1.5, step=i + 1, anim="rise")]
light("spec", "2분", "2부 · 성능 기준", "숫자 네 개가 " + sp("법정 기준", ORG) + "입니다", e,
      "[시간] 2분 · 클릭 4번\n(클릭) \"사용시간은 1분에 40리터씩 숨 쉴 때 30분 이상입니다. 30분용, 45분용, 60분용처럼 15분 단위로 나뉩니다.\"\n(클릭) \"공기가 7.5 메가파스칼, 약 75 bar 까지 줄면 경보가 울립니다.\"\n(클릭) \"그때도 200리터 이상은 남아 있도록 만들어져 있습니다. 이 여유는 '밖으로 나가는 데' 쓰는 공기입니다.\"\n(클릭) \"경보 소리는 1미터 거리에서 90데시벨 이상입니다.\"\n[출처] " + KFI + " 제3조 제1항(30 MPa 이상 · 40 L/min 30분 이상 · 15분 단위), 제4조 제9항 제1호((7.5 ± 0.5) MPa · 잔여 200 L 이상, 2024. 4. 19. 개정), 제10조(1 m · 90 dB 이상 · 2,000~4,000 Hz)\n[참고] 교재마다 경보 압력이 75 bar · 55 bar 로 다르게 적혀 있으나 현행 형식승인 고시는 7.5 ± 0.5 MPa(약 75 bar) — 실습 장비 사용설명서 값도 함께 확인",
      badge="형식승인 고시", tip="경보 뒤에 남는 200 L 는 ‘더 쓰라는 공기’가 아니라 ‘나가라는 공기’입니다.")

e = [S(128, 300, 1664, 250, "card", shape="card", radius=20, anim="fade"),
     T(176, 330, 1560, 40, "교재 예시 · 6.8 L 용기를 300 bar 로 채웠을 때", fs=26, color="accent", weight=700, anim="fade"),
     T(176, 386, 400, 130, cnt("6.8") + '<span style="font-size:36px"> L</span>', fs=88, color="title", weight=700, font="mono", step=1, anim="pop"),
     T(520, 396, 80, 120, "×", fs=72, color="muted", step=1, anim="fade"),
     T(600, 386, 400, 130, cnt("300") + '<span style="font-size:36px"> bar</span>', fs=88, color="title", weight=700, font="mono", step=1, anim="pop"),
     T(1000, 396, 80, 120, "=", fs=72, color="muted", step=2, anim="fade"),
     T(1080, 386, 640, 130, "약 " + cnt("2,040") + '<span style="font-size:36px"> L</span>', fs=88, color=ORG, weight=700, font="mono", step=2, anim="pop"),
     S(128, 580, 812, 290, NAVY, "", radius=20, step=3, anim="rise"),
     T(168, 606, 740, 40, "가만히 앉아 숨 쉴 때(40 L/분)", fs=26, color=SUB, weight=600, step=3, anim="rise"),
     T(168, 660, 740, 130, "2,040 ÷ 40 ≈ " + sp(cnt("50") + "분", ORL), fs=64, color="#FFFFFF", weight=700, font="mono", step=3, anim="rise"),
     T(168, 790, 740, 60, "제품에 적힌 시간은 이 조건 기준", fs=26, color=SUB, step=3, anim="rise"),
     S(980, 580, 812, 290, ORG, "", radius=20, step=4, anim="rise"),
     T(1020, 606, 740, 40, "긴장하고 계단을 오를 때(80 L/분 안팎)", fs=26, color="#FFFFFF", weight=600, step=4, anim="rise"),
     T(1020, 660, 740, 130, "2,040 ÷ 80 ≈ " + cnt("25") + "분", fs=64, color="#FFFFFF", weight=700, font="mono", step=4, anim="rise"),
     T(1020, 790, 740, 60, "실제로는 훨씬 짧아집니다", fs=26, color="#FFFFFF", weight=600, step=4, anim="rise")]
light("time", "1분", "2부 · 몇 분 쓸 수 있나", "적힌 시간보다 " + sp("짧다", ORG) + "고 생각하십시오", e,
      "[시간] 1분 · 클릭 4번\n(클릭) \"교재에 나온 예입니다. 6.8리터 용기에 300 bar 를 채우면 (클릭) 약 2,040리터의 공기가 들어 있습니다.\"\n(클릭) \"가만히 앉아 1분에 40리터씩 쉬면 약 50분입니다.\"\n(클릭) \"그런데 불이 난 건물에서 긴장한 채 계단을 오르면 1분에 80리터 안팎을 씁니다. 그러면 25분 정도입니다. 그래서 '적힌 시간보다 짧다'고 생각하셔야 합니다.\"\n[출처] " + BOOK + " 125~127쪽(호흡량 30~40 · 50~60 · 80 L/분, 사용가능시간 = (용기압력 − 여유압력) × 용기부피 ÷ 분당호흡량, 제원 예시 6.8 L · 2,040 L · 300 bar)\n[검산] 6.8 × 300 = 2,040 / 2,040 ÷ 40 = 51 / 2,040 ÷ 80 = 25.5 — 여유압력을 빼지 않은 단순 계산(강사 설명용)\n[참고] 우리 건물 제품의 용기 용량 · 사용시간은 제품 표시(형식승인 고시 제20조 제5호)로 확인",
      badge="교재 125~127쪽")

# ═════════════════════════════ 3부 안전하게 쓰기
dark_section("ch3", "03", "3부 · 안전하게 쓰기", "이것만은<br>" + sp("반드시", ORL) + " 지킵니다", "사용 원칙 · 경보 · 점검과 관리",
             "[시간] 0분 — 바로 다음 장으로", "3부 안전하게 쓰기", card="media/scba-p-posi.jpg", photo="media/scba-bg-ch3.jpg")

rules = [("01", "연기 밖에서 쓰고, 연기 밖에서 벗는다", "면체는 오염된 곳에서 벗지 않습니다 — 안전한 곳으로 나와서", "교재 130쪽 ④"),
         ("02", "경보가 울리면 즉시 나온다", "일을 마저 하지 않습니다. 들어간 길로 바로 나옵니다", "소방전술 2 · 95쪽"),
         ("03", "산소를 넣지 않는다", "용기에는 ‘공기’만. 제품에 붉은 글씨로 표시돼 있습니다", "형식승인 고시 제20조"),
         ("04", "혼자 들어가지 않는다", "착용하면 시야 · 청각 · 체력이 떨어집니다 — 2인 1조 이상", "교재 133쪽")]
e = []
for i, (k, t, d, s2) in enumerate(rules):
    x = 128 + (i % 2) * 844; y = 290 + (i // 2) * 300
    e += [S(x, y, 820, 280, "card", shape="card", radius=20, step=i + 1, anim="rise"),
          S(x, y, 10, 280, ORG if i < 2 else ACC, shape="rect", radius=0, step=i + 1, anim="rise"),
          T(x + 40, y + 26, 120, 70, k, fs=52, color=ORG if i < 2 else "accent", weight=700, font="mono", lh=1.1, step=i + 1, anim="rise"),
          T(x + 160, y + 34, 640, 60, t, fs=34, color="title", weight=700, step=i + 1, anim="rise"),
          T(x + 40, y + 112, 760, 100, d, fs=27, color="fg", lh=1.45, step=i + 1, anim="rise"),
          T(x + 40, y + 222, 760, 40, s2, fs=24, color="muted", step=i + 1, anim="rise")]
light("rules", "2분", "3부 · 사용 원칙", "네 가지 원칙", e,
      "[시간] 2분 · 클릭 4번\n(클릭) \"첫째, 면체는 연기가 없는 곳에서 쓰고, 연기가 없는 곳으로 나와서 벗습니다. 연기가 엷어 보여도 벗지 않습니다.\"\n(클릭) \"둘째, 경보가 울리면 하던 일을 멈추고 즉시 나옵니다.\"\n(클릭) \"셋째, 용기에는 공기만 넣습니다. 산소를 넣으면 안 됩니다. 제품에 붉은 글씨로 표시가 있습니다.\"\n(클릭) \"넷째, 혼자 들어가지 않습니다. 오늘 실습도 2인 1조로 합니다.\"\n[출처] " + BOOK + " 130쪽 ④(오염 지역에서 면체를 벗지 않음) · 133쪽(2인 1조 이상) / 중앙소방학교 2026 공통교재 「소방전술 2」 95쪽(경보 시 즉시 탈출) / " + KFI + " 제20조 제7호(적색 '산소를 사용해서는 아니됨' 표시)\n[구분] 교재는 소방대원 기준 — 소방안전관리자는 '초기대응 · 피난 유도 · 구조 보조' 범위에서 쓰도록 강조",
      badge="교재 · 고시")

e = [T(128, 150, 330, 150, cnt(75), fs=150, color=ORL, weight=700, font="mono", lh=1, anim="pop", delay=0.2),
     T(440, 214, 560, 60, "bar 안팎에서 경보", fs=36, color="#FFFFFF", weight=700, anim="fade", delay=0.4),
     T(128, 340, 900, 360, "경보가 울리면,<br>" + sp("기다리지 말고", ORL) + "<br>나옵니다", fs=92, color="#FFFFFF", weight=700, lh=1.16, anim="blur", delay=0.3, dur=1.2),
     T(128, 740, 860, 160, "경보 뒤에 남은 200 L 는 1분에 40 L 로 숨 쉴 때<br>약 5분입니다. 긴장하면 그보다 짧습니다.", fs=30, color=SUB, lh=1.55, step=1, anim="rise")]
slides.append(dict(id="alarm", layout="free", time="1분", bare=True, tr="fade", bg=dbg([{"t": "ring", "x": 77, "y": 36, "r": 20, "c": "red", "a": 0.45, "s": 0.9}], src="media/scba-bg-alarm.jpg"), els=e,
                   notes="[시간] 1분 · 클릭 1번\n\"이 장 하나만 기억하셔도 됩니다. 경보가 울리면 기다리지 말고 나옵니다.\"\n(클릭) \"경보 뒤에 남은 200리터는 가만히 쉬어도 5분 정도입니다. 긴장하면 훨씬 짧습니다.\"\n[검산] 200 ÷ 40 = 5\n[출처] " + KFI + " 제4조 제9항 제1호 / 중앙소방학교 2026 공통교재 「소방전술 2」 95쪽(경보 시 즉시 탈출)\n[구분] '약 5분'은 강사 계산값 — 법정 기준 아님\n[그림] 압력계 그림은 설명용 — 실제 눈금 · 경보 위치는 비치 제품 사용설명서 확인" + GEN))

e = []
chk = [("20-E-001", "쉽게 꺼낼 수 있는 곳에 있는가"), ("20-E-002", "「인명구조기구」 표시 · 사용방법 표지가 있는가"),
       ("20-E-003", "변형 · 손상이 없는가"), ("20-E-004", "용도 · 장소별 종류와 개수가 맞는가 ●"),
       ("9-N-003", "이산화탄소 방호구역 출입구 외부 인근에 있는가")]
e += [T(128, 290, 900, 44, "자체점검표 · 인명구조기구", fs=28, color="accent", weight=700, anim="fade")]
for i, (k, t) in enumerate(chk):
    y = 346 + i * 104
    e += [S(128, y, 960, 90, "card", shape="card", radius=14, step=1, anim="left", delay=i * 0.12),
          S(150, y + 22, 46, 46, "rgba(31,78,140,0.12)", "✓", fs=28, color=ACC, shape="round", radius=10, weight=700, step=1, anim="pop", delay=0.2 + i * 0.12),
          T(220, y + 22, 200, 50, k, fs=26, color="accent", weight=700, font="mono", step=1, anim="left", delay=i * 0.12),
          T(420, y + 20, 650, 56, t, fs=27, color="title", weight=600, step=1, anim="left", delay=i * 0.12)]
side = [("용기 재검사", "만든 지 10년 이하 → " + sp("5년마다", ORG) + "<br>10년 넘음 → " + sp("3년마다", ORG), GAS.split("」")[0] + "」 별표 22"),
        ("보관", "점검 · 세척 · 건조 후 보관<br>용기는 " + sp("40 ℃ 이하", ORG) + " · 직사광선 피함<br>완전히 충전한 상태로", "교재 138~139쪽")]
for i, (t, d, s2) in enumerate(side):
    y = 300 + i * 290
    e += [S(1130, y, 662, 270, NAVY, "", radius=18, step=2 + i, anim="rise"),
          T(1166, y + 24, 600, 50, t, fs=32, color=ORL, weight=700, step=2 + i, anim="rise"),
          T(1166, y + 82, 600, 130, d, fs=27, color="#FFFFFF", lh=1.5, step=2 + i, anim="rise"),
          T(1166, y + 214, 600, 40, s2, fs=24, color=SUB, step=2 + i, anim="rise")]
light("check", "2분", "3부 · 점검과 관리", "점검표의 " + sp("다섯 줄", ORG) + "을 직접 봅니다", e,
      "[시간] 2분 · 클릭 3번\n(클릭) \"자체점검표에서 인명구조기구는 네 줄입니다. 쉽게 꺼낼 수 있는지, 표지가 있는지, 변형 · 손상이 없는지, 종류와 개수가 맞는지. 이산화탄소소화설비가 있으면 출입구 바깥 공기호흡기도 봅니다.\" (● 표시 20-E-004 는 종합점검 항목)\n(클릭) \"용기는 고압가스 용기라 재검사를 받습니다. 만든 지 10년 이하면 5년마다, 10년이 넘으면 3년마다입니다.\"\n(클릭) \"보관은 점검 · 세척 · 건조한 뒤, 40도 이하의 서늘한 곳에, 완전히 충전한 상태로 둡니다.\"\n[출처] " + CHK + " 20-E-001~004 · 9-N-003 / " + GAS + "(이음매 없는 용기 · 복합재료 용기 500 L 미만) / " + BOOK + " 138~139쪽\n[확인 필요] 복합재료 용기의 사용 연한(폐기 기준)은 제품 · 허가 조건마다 다름 — 제조사 · 검사기관 확인",
      badge="자체점검 고시 · 고압가스법")

e = [V(128, 300, 1060, 596, "media/scba-v-don.mp4", "media/scba-v-don.jpg", radius=20, anim="zoom"),
     T(128, 906, 1060, 40, "중앙소방학교 교육 영상 · 장착 장면(43초) — 누르면 재생", fs=24, color="muted", anim="fade"),
     S(1230, 300, 562, 600, "card", shape="card", radius=20, anim="fade"),
     T(1270, 330, 480, 44, "강사 시범 · 짝이 하는 일", fs=28, color="accent", weight=700, anim="fade")]
dem = ["강사 1명이 착용", "보조 강사가 착용 카드를 " + sp("소리 내어", ORG) + " 읽음", "착용자는 단계마다 복창", "오늘 실습에서 " + sp("짝", ORG) + "이 이 역할"]
for i, t in enumerate(dem):
    e += [S(1270, 400 + i * 116, 54, 54, ORG if i == 3 else ACC, "%d" % (i + 1), fs=28, radius=27, weight=700, step=i + 1, anim="pop"),
          T(1346, 400 + i * 116, 420, 100, t, fs=28, color="title", weight=600, lh=1.4, step=i + 1, anim="left")]
light("demo", "4분", "3부 · 강사 시범", "먼저 " + sp("한 번", ORG) + " 보여 드립니다", e,
      "[시간] 4분 · 클릭 4번\n영상(43초)을 먼저 틀고, 이어서 강사가 실제 장비로 시범합니다. 보조 강사가 착용 카드를 한 줄씩 읽고, 강사는 단계마다 복창합니다.\n\"영상은 소방대원용이라 방화복 · 헬멧을 함께 씁니다. 여러분은 등지게 · 면체 · 밸브 · 양압 확인까지만 합니다.\"\n(클릭 1~4) 짝 역할을 하나씩 설명합니다.\n[영상] " + VID + " — 1분 26초 ~ 2분 9초(등지게 착용 · 면체 착용 · 양압 전환 · 양압 확인)\n[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅳ 이론 구성(시범 4분) / " + BOOK + " 134~136쪽",
      badge="영상 · 시범")

# ═════════════════════════════ 4부 실습
dark_section("ch4", "04", "4부 · 실습", "80명 전원,<br>" + sp("직접 씁니다", ORL), "2인 1조 · 6레인 · 12분씩 7회전",
             "[시간] 0분 — 바로 다음 장으로\n\"이제 실습입니다. 명찰의 조 번호를 확인해 주십시오.\"", "4부 실습",
             vcard=("media/scba-v-don.mp4", "media/scba-v-don.jpg"), photo="media/scba-bg-ch4.jpg")

# 6레인 배치도
e = [S(128, 290, 1180, 600, "card", shape="card", radius=20, anim="fade"),
     T(160, 304, 600, 40, "실습장 배치(예시)", fs=26, color="accent", weight=700, anim="fade")]
for i in range(6):
    x = 168 + i * 186
    e += [S(x, 360, 168, 300, "rgba(31,78,140,0.07)", "", shape="round", radius=14, stroke=ACC, sw=2, step=1, anim="rise", delay=i * 0.08),
          T(x, 372, 168, 40, "레인 %d" % (i + 1), fs=24, color="accent", weight=700, align="center", step=1, anim="rise", delay=i * 0.08),
          S(x + 34, 440, 100, 100, ORG, "A", fs=40, shape="ellipse", weight=700, step=1, anim="pop", delay=0.2 + i * 0.08),
          S(x + 34, 556, 100, 92, ACC, "B", fs=40, shape="ellipse", weight=700, step=1, anim="pop", delay=0.3 + i * 0.08)]
e += [S(168, 706, 1100, 4, "rgba(0,0,0,0)", shape="rect", radius=0, stroke=ORG, sw=3, dash=True, step=2, anim="wipe"),
      T(168, 724, 1100, 40, "다음 조 대기선 — 다음 조 12명이 서서 앞 조를 지켜봄", fs=26, color=ORG, weight=700, step=2, anim="fade"),
      S(168, 784, 520, 86, "rgba(134,142,150,0.15)", "코치 1명 = 2레인", fs=26, color=SUB, weight=700, radius=14, step=3, anim="rise"),
      S(708, 784, 560, 86, "rgba(134,142,150,0.15)", "안전 · 장비 담당 · 예비 용기", fs=26, color=SUB, weight=700, radius=14, step=3, anim="rise")]
leg = [("A", ORG, "착용자", "카드대로 착용 · 복창"), ("B", ACC, "확인자", "카드 읽기 · 확인 · 소독")]
for i, (k, c, t, d) in enumerate(leg):
    y = 300 + i * 150
    e += [S(1352, y, 90, 90, c, k, fs=36, shape="ellipse", weight=700, step=4, anim="pop"),
          T(1466, y + 4, 330, 46, t, fs=32, color="title", weight=700, step=4, anim="left"),
          T(1466, y + 52, 330, 40, d, fs=24, color="fg", step=4, anim="left")]
e += [S(1352, 610, 440, 280, NAVY, "", radius=18, step=5, anim="rise"),
      T(1384, 634, 380, 44, "강의석", fs=30, color=ORL, weight=700, step=5, anim="rise"),
      T(1384, 690, 380, 180, "나머지 인원은<br>활동지를 풉니다<br>(5문항)", fs=28, color="#FFFFFF", lh=1.5, step=5, anim="rise")]
light("layout", "1분", "4부 · 운영 방식", "6레인에서 " + sp("12명씩", ORG) + " 동시에 합니다", e,
      "[시간] 1분 · 클릭 5번\n(클릭) \"레인 6개에 한 쌍씩, 한 번에 12명이 실습합니다.\"\n(클릭) \"다음 조 12명은 대기선에 서서 앞 조를 지켜봅니다. 보는 것도 연습입니다.\"\n(클릭) \"코치 한 명이 레인 두 개를 봅니다. 안전 · 장비 담당이 용기 압력과 예비 용기를 관리합니다.\"\n(클릭) \"A는 착용자, B는 확인자입니다.\"\n(클릭) \"나머지 분들은 강의석에서 활동지를 푸십니다. 정답은 마지막에 함께 봅니다.\"\n[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅱ 운영 방식 검토 · Ⅵ 인력 배치\n[확인 필요] 실제 코치 · 안전 담당 투입 인원, 교육장에 6레인(레인당 약 2 m × 3 m)과 대기선을 둘 공간",
      badge="2인 1조 · 6레인", section="4부 실습")

cmp = [("A", "착용자", ORG, ["카드 순서대로 착용", "단계마다 " + sp("소리 내어 복창", ORG), "이상하면 즉시 손을 든다", "끝나면 역할 교대"]),
       ("B", "확인자", ACC, ["카드를 한 줄씩 읽어 줌", "끈 꼬임 · 밸브 · 압력계 확인", sp("압력 값을 읽어 줌", ACC), "끝나면 면체 소독 → 교대"])]
e = []
for i, (k, t, c, ls) in enumerate(cmp):
    x = 128 + i * 844
    e += [S(x, 300, 820, 580, "card", shape="card", radius=20, step=i + 1, anim="rise"),
          S(x + 40, 336, 110, 110, c, k, fs=56, shape="ellipse", weight=700, step=i + 1, anim="pop"),
          T(x + 180, 360, 600, 70, t, fs=48, color="title", weight=700, step=i + 1, anim="rise")]
    for j, l in enumerate(ls):
        e += [S(x + 50, 512 + j * 92, 16, 16, c, "", shape="ellipse", step=i + 1, anim="fade"),
              T(x + 84, 490 + j * 92, 700, 60, l, fs=33, color="fg", step=i + 1, anim="rise")]
light("pair", "1분", "4부 · 짝 역할", "둘 다 " + sp("한 번씩", ORG) + " 씁니다", e,
      "[시간] 1분 · 클릭 2번\n(클릭) \"A는 착용자입니다. 카드 순서대로 하고, 단계마다 소리 내어 복창합니다. 어지럽거나 답답하면 바로 손을 드십시오.\"\n(클릭) \"B는 확인자입니다. 카드를 읽어 주고, 끈이 꼬였는지, 밸브가 열렸는지, 압력계가 몇을 가리키는지 읽어 줍니다. A가 끝나면 면체를 소독해서 넘기고 역할을 바꿉니다.\"\n[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅴ 실습 구성(짝 역할)",
      badge="2인 1조", tip="복창은 확인자가 틀린 단계를 바로 잡게 해 줍니다.")

def step_slide(id, kicker, title, items, photo, notes, badge, video=None, tip=None, time=""):
    e = []
    for i, (num, t, d, src) in enumerate(items):
        y = 296 + i * 150
        e += [S(128, y, 1040, 136, "card", shape="card", radius=16, step=i + 1, anim="left"),
              S(152, y + 28, 80, 80, ORG if "양압" in t or "밸브" in t else NAVY, num, fs=36, shape="ellipse", weight=700, step=i + 1, anim="pop"),
              T(256, y + 16, 890, 56, t, fs=31, color="title", weight=700, lh=1.35, step=i + 1, anim="left"),
              T(256, y + 74, 890, 50, d, fs=24, color="muted", step=i + 1, anim="left")]
    if video:
        e += [V(1210, 296, 582, 582, video[0], video[1], radius=20, anim="zoom", fit="cover"),
              T(1210, 884, 582, 40, "중앙소방학교 영상 — 누르면 재생", fs=24, color="muted", anim="fade")]
    else:
        e += [I(1210, 296, 582, 596, photo, radius=20, anim="zoom", kb="zoom-in", kbSpeed=0.4, kbAmt=0.4, px=50, py=40),
              T(1210, 900, 582, 40, "중앙소방학교 교육 영상 화면", fs=24, color="muted", anim="fade")]
    light(id, time, kicker, title, e, notes, badge=badge, tip=tip, tipstep=len(items) + 1 if tip else None)

step_slide("card1", "4부 · 착용 카드 ① 착용", "점검 → 등지게 → " + sp("면체", ORG),
           [("1", "사용 전 점검 — 용기 압력 · 밸브 잠김 · 용기 고정 · 연결", "등지게 압력계 0 bar → “사용 전 점검 이상 없음”", ""),
            ("2", "등지게를 어깨에 걸고 " + sp("어깨멜빵 끈", ORG) + "을 양손으로 당겨 고정", "용기가 등에 밀착되게", ""),
            ("3", "면체 호스를 멜빵의 커플링 소켓에 연결 · " + sp("대기호흡", ACC) + " 위치", "공기가 아직 나오지 않는 상태", ""),
            ("4", "턱 끝을 면체에 대고 스트랩을 머리 위로 → 조절끈으로 밀착", "얼굴에 틈이 없게", "")],
           "media/scba-p-mask.jpg",
           "[시간] 1분 · 클릭 4번 — 실습 중에는 레인 카드(인쇄본)로 같은 내용을 봄\n(클릭) \"1번, 사용 전 점검입니다. 용기밸브의 압력, 밸브가 잠겨 있는지, 용기가 단단히 고정됐는지, 밸브와 고압조정기가 바르게 연결됐는지, 등지게 압력계가 0 bar 인지, 양압조정기와 면체가 단단히 붙어 있는지 봅니다. '사용 전 점검 이상 없음'.\"\n(클릭) \"2번, 등지게를 어깨에 걸고 어깨멜빵 끈을 양손으로 당겨 고정합니다.\"\n(클릭) \"3번, 면체 호스를 멜빵의 커플링 소켓에 연결하고, 대기호흡 위치에 둡니다.\"\n(클릭) \"4번, 턱 끝을 면체 아래에 대고 스트랩을 머리 위로 덮어 쓴 뒤, 조절끈을 당겨 얼굴에 밀착시킵니다.\"\n[출처] " + KB2 + " 139쪽 (2) 사용 전 점검 ①~⑤ · 140쪽 (3) 착용순서 ①~④\n[주의] 중앙소방학교 「화재대응능력 2급」은 허리벨트 · 가슴끈, 머리끈 조이는 순서까지 더 자세히 나누고, 실기평가표(388쪽)는 용기밸브를 먼저 엶 — 이 교안은 수강생 교재(1급 제2권) 순서를 따름. 실습 장비 사용설명서와 다르면 사용설명서를 따름\n[그림] " + VID + " 화면(면체 착용)",
           "1급 교재 2권 139~140쪽", time="1분")

step_slide("card2", "4부 · 착용 카드 ② 양압 확인", "밸브를 열고, " + sp("양압", ORG) + "을 확인합니다",
           [("5", "용기밸브 열기 → 압력계 " + sp("270 bar 이상", ORG) + " 확인", "복창 “압력 ○○○ bar”", ""),
            ("6", sp("양압호흡", ORG) + " 위치 → 숨 1회 → 공기가 나오는지(FBO)", "첫 숨에 공기 공급이 시작됨", ""),
            ("7", "비상밸브(바이패스) — 반시계로 열어 공기 확인 → 시계로 잠금", "공기가 나오면 정상", ""),
            ("8", "면체 옆에 손가락 → 공기가 밖으로 새면 " + sp("양압 정상", ORG), "확인 후 1분간 천천히 숨 쉬며 제자리 걷기", "")],
           "media/scba-p-posi.jpg",
           "[시간] 0분(착용 카드 ①에 포함) · 클릭 4번\n(클릭) \"5번, 용기밸브를 열고 압력계가 270 bar 이상인지 봅니다. '압력 몇 bar' 복창합니다.\"\n(클릭) \"6번, 대기호흡장치를 양압호흡 위치로 놓고 숨을 한 번 들이쉽니다. 공기가 나오기 시작하면 정상입니다. 이것을 FBO, 첫 호흡 개방이라고 합니다.\"\n(클릭) \"7번, 비상밸브, 바이패스를 반시계 방향으로 돌려 공기가 나오는지 보고, 바로 시계 방향으로 잠급니다.\"\n(클릭) \"8번, 면체 옆에 손가락을 살짝 넣어 보십시오. 공기가 밖으로 새어 나오면 정상입니다. 안에서 밖으로 밀어내는 힘, 이것이 양압이라서 연기가 들어오지 못합니다. 확인이 끝나면 1분간 천천히 숨 쉬며 제자리 걷기를 합니다. 확인자는 압력계 값을 읽어 줍니다.\"\n[출처] " + KB2 + " 140쪽 (3) 착용순서 ⑤~⑧ / 「소방전술 1」(화재 2) 133쪽(양압 원리)\n[구분] 1분 체험 호흡은 교재 절차가 아니라 이 교육의 실습 구성(구성안 Ⅴ)\n[주의] 270 bar 는 교재 예시 값 — 실습 용기의 충전 압력에 맞춰 안내\n[그림] " + VID + " 화면(양압 확인)",
           "1급 교재 2권 140쪽")

step_slide("card3", "4부 · 착용 카드 ③ 탈착", "벗을 때도 " + sp("순서", ORG) + "가 있습니다",
           [("9", "가스 지역을 벗어난 뒤 " + sp("대기호흡", ACC) + " 위치 + 공기차단(PUSH)", "바깥 공기로 숨 쉼", ""),
            ("10", "스트랩을 앞으로 당겨 느슨하게 → 면체를 " + sp("턱부터", ORG) + " 벗기", "", ""),
            ("11", "어깨멜빵 · 허리벨트를 풀고 용기를 " + sp("충격 없이", ORG) + " 내려놓기", "던지거나 떨어뜨리지 않음", ""),
            ("12", "용기" + sp("밸브", ORG) + " 잠금 → 바이패스로 압력계 0 → 잠금 · 호스 분리", "“잔압 제거 완료” → 확인자가 면체 소독 후 교대", "")],
           "", "[시간] 0분(착용 카드 ①에 포함) · 클릭 4번\n오른쪽 영상(44초)으로 벗는 장면을 먼저 보여 줍니다.\n(클릭) \"9번, 유독가스 지역을 완전히 벗어난 뒤, 대기호흡 위치로 맞추면서 공기차단 버튼을 눌러 공기를 끊고 바깥 공기로 숨 쉽니다.\"\n(클릭) \"10번, 면체 스트랩을 앞으로 당겨 느슨하게 한 뒤 턱부터 벗습니다.\"\n(클릭) \"11번, 어깨멜빵 조임쇠를 위로 당겨 풀고 허리벨트 버클을 풀어, 용기에 충격이 가지 않게 내려놓습니다.\"\n(클릭) \"12번, 용기밸브를 잠그고, 압력계가 0이 될 때까지 바이패스를 반시계로 돌려 호스 안 공기를 뺀 뒤 잠급니다. 호스를 분리하고 이상이 없는지 봅니다. '잔압 제거 완료'. 확인자는 면체 안쪽을 소독 티슈로 닦아 넘겨주고 역할을 바꿉니다. 공급밸브 안으로 액체가 들어가면 안 됩니다.\"\n[출처] " + KB2 + " 141쪽 (4) 사용 후 ①~⑥ / " + BOOK + " 130쪽 ③(세척액 유입 주의) · 137쪽(세척: 중성세제, 아세톤 · 벤젠 등 용제 금지)\n[구분] 면체 소독 · 역할 교대는 이 교육의 실습 구성(구성안 Ⅴ)\n[영상] " + VID + " — 4분 56초 ~ 5분 40초(벗어 · 착용의 역순)\n[확인 필요] 제조사가 허용하는 면체 소독제",
           "1급 교재 2권 141쪽", video=("media/scba-v-doff.mp4", "media/scba-v-doff.jpg"))

saf = [("사전 확인", "호흡기 · 심혈관 질환, 폐쇄공포가 있으면 " + sp("확인자 · 관찰", ORG) + "으로 참여"),
       ("즉시 중지", "어지러움 · 숨참 · 두통 → 손 들기 → 공기차단 후 면체 벗고 쉼"),
       ("동작", "뛰지 않음 · 제자리 걷기만 · 등지게는 내려놓기(던지지 않음)"),
       ("위생", "사람이 바뀔 때마다 면체 안쪽 · 코덮개 소독")]
e = []
for i, (t, d) in enumerate(saf):
    y = 296 + i * 146
    e += [S(128, y, 1664, 130, "card", shape="card", radius=16, step=i + 1, anim="rise"),
          S(128, y, 10, 130, ORG if i < 2 else ACC, shape="rect", radius=0, step=i + 1, anim="rise"),
          T(170, y + 36, 280, 60, t, fs=34, color=ORG if i < 2 else "accent", weight=700, step=i + 1, anim="rise"),
          T(460, y + 36, 1310, 70, d, fs=30, color="title", weight=600, step=i + 1, anim="rise")]
light("safety", "1분", "4부 · 안전 수칙", "이상하면 " + sp("바로 손", ORG) + "을 드십시오", e,
      "[시간] 1분 · 클릭 4번\n(클릭) \"호흡기나 심장 질환, 좁은 곳이 답답한 분은 착용 대신 확인자로 참여하셔도 됩니다. 말씀해 주십시오.\"\n(클릭) \"실습 중 어지럽거나 숨이 차거나 머리가 아프면 바로 손을 드십시오. 코치가 공기차단 후 면체를 벗겨 드립니다.\"\n(클릭) \"뛰지 않습니다. 등지게는 던지지 말고 내려놓습니다.\"\n(클릭) \"면체는 사람이 바뀔 때마다 소독합니다.\"\n[출처] " + BOOK + " 130쪽 ⑦(호흡 곤란 · 두통 · 현기증 시 즉시 중지) · 136쪽 사용 후 ③ / 「공기호흡기 착용 교육 구성안」 Ⅶ 안전관리",
      badge="안전관리")

# 회전 진행판
rounds = [("1조", "0:28 – 0:40", "12명 · 6쌍"), ("2조", "0:40 – 0:52", "12명 · 6쌍"), ("3조", "0:52 – 1:04", "12명 · 6쌍"),
          ("4조", "1:04 – 1:16", "12명 · 6쌍"), ("5조", "1:16 – 1:28", "12명 · 6쌍"), ("6조", "1:28 – 1:40", "12명 · 6쌍"),
          ("7조", "1:40 – 1:52", "8명 · 4쌍 + 재실습 2레인")]
e = [T(128, 288, 700, 40, "회전표 · 교육 시작부터 지난 시간", fs=24, color="accent", weight=700, anim="fade")]
for i, (k, t, d) in enumerate(rounds):
    y = 338 + i * 76
    e += [S(128, y, 900, 66, NAVY if i == 6 else "card", shape="round" if i == 6 else "card", radius=12, anim="rise", delay=i * 0.06),
          T(156, y + 10, 120, 46, k, fs=30, color=ORL if i == 6 else "accent", weight=700, anim="rise", delay=i * 0.06),
          T(290, y + 10, 300, 46, t, fs=30, color="#FFFFFF" if i == 6 else "title", weight=700, font="mono", anim="rise", delay=i * 0.06),
          T(600, y + 12, 420, 46, d, fs=26, color=SUB if i == 6 else "fg", anim="rise", delay=i * 0.06)]
e += [T(1080, 288, 712, 40, "한 회전 12분", fs=24, color="accent", weight=700, anim="fade")]
seg = [(1, "", GRY), (5, "A", ORG), (1, "", GRY), (5, "B", ACC)]
x = 1080
for i, (m, t, c) in enumerate(seg):
    w = int(712 * m / 12)
    e.append(S(x, 338, w - 6, 64, c, t, fs=30, radius=10, weight=700, anim="wipe", delay=0.3 + i * 0.15))
    x += w
for i, (k, t) in enumerate([("0~1분", "입장 · 배정"), ("1~6분", "A 착용 → 탈착"), ("6~7분", "소독 · 교대"), ("7~12분", "B 착용 → 탈착")]):
    e.append(T(1080 + (i % 2) * 360, 416 + (i // 2) * 44, 350, 40, sp(k, ORL if i % 2 else DK) + "　" + t, fs=24, color="title", weight=600, anim="fade", delay=0.6))
e += [I(1080, 524, 712, 396, "media/scba-v-full.jpg", vsrc="media/scba-v-full.mp4", radius=16, anim="zoom", delay=0.5),
      S(1080, 864, 712, 56, "rgba(11,27,51,0.78)", "대기석용 · 중앙소방학교 영상 반복(소리 없음)", fs=24, color=SUB, shape="rect", radius=0, weight=500, anim="fade", delay=0.8)]
light("board", "84분", "4부 · 실습 진행판 — 이 화면을 띄워 둡니다", "조 번호가 불리면 " + sp("대기선", ORG) + "으로", e,
      "[시간] 84분 — 실습 내내 이 화면을 띄워 둠\n- 다음 조는 2분 전에 대기선으로 이동합니다.\n- 회전이 늦어지면 착용 카드 8번 뒤의 1분 체험 호흡을 30초로 줄입니다.\n- 7조(8명) 때 남는 2레인은 다시 해 보고 싶은 사람에게 씁니다.\n- 레인 코치는 완료 명단에 체크합니다(80명 전원 완료 확인).\n- 실습 중 경보가 울리면 그 세트는 즉시 용기를 바꿉니다(경보 소리를 들려주는 기회로 활용 가능).\n오른쪽 아래 영상은 대기석이 볼 수 있게 소리 없이 반복됩니다(중앙소방학교 영상 6분, 소방대원용 — 방화복 · 헬멧 · 비상호흡 포함).\n[출처] 「공기호흡기 착용 교육 구성안(소방안전관리자 120분)」 Ⅲ 시간 운영표 · Ⅴ 한 회전(12분) 진행\n[영상] " + VID,
      badge="7회전 · 80명")

# ═════════════════════════════ 정리
def gauge(cx, cy, R, val, step, label, verdict, vcol):
    out = [S(cx - R, cy - R, 2 * R, 2 * R, "#FFFFFF", "", shape="ellipse", stroke=NAVY, sw=8, step=step, anim="pop")]
    for v in range(0, 301, 15):
        a = math.radians(135 + 270 * v / 300)
        r2 = R - 26
        dx, dy = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        c = RED if v <= 75 else ("#CED4DA" if v % 75 else "#495057")
        sz = 14 if v % 75 == 0 else 9
        out.append(S(dx - sz / 2, dy - sz / 2, sz, sz, c, "", shape="ellipse", step=step, anim="fade"))
    for v in (0, 100, 200, 300):
        a = math.radians(135 + 270 * v / 300); r3 = R - 64
        out.append(T(cx + r3 * math.cos(a) - 40, cy + r3 * math.sin(a) - 18, 80, 36, str(v), fs=24, color="#495057", weight=700, align="center", step=step, anim="fade"))
    a = math.radians(135 + 270 * val / 300); r4 = R - 40
    out += [L(cx, cy, cx + r4 * math.cos(a), cy + r4 * math.sin(a), stroke=RED, sw=8, step=step, anim="fade", delay=0.2),
            S(cx - 16, cy - 16, 32, 32, NAVY, "", shape="ellipse", step=step, anim="pop", delay=0.2),
            T(cx - 80, cy + 34, 160, 40, "bar", fs=24, color="muted", align="center", step=step, anim="fade"),
            T(cx - R, cy + R + 16, 2 * R, 50, label, fs=30, color="title", weight=700, align="center", step=step, anim="rise"),
            S(cx - R, cy + R + 76, 2 * R, 96, vcol, verdict, fs=26, radius=14, weight=700, step=step + 1, anim="flip")]
    return out

e = []
e += gauge(400, 470, 170, 280, 1, "A", "사용 가능<br>(270 bar 이상)", GRN)
e += gauge(960, 470, 170, 150, 3, "B", "사용 전 충전 · 교체<br>(보관은 완전 충전)", ORG)
e += gauge(1520, 470, 170, 70, 5, "C", "사용 금지 · 즉시 충전<br>(경보 영역)", RED)
light("q3", "2분", "정리 · 활동지 3번", "압력계를 보고 " + sp("판단", ORG) + "하십시오", e,
      "[시간] 2분 · 클릭 6번 — 바늘을 띄우고(홀수 클릭) 손을 들게 한 뒤 판단을 엽니다(짝수 클릭)\nA 280 bar — 사용 가능. 교재는 착용 시 270 bar 이상인지 확인하도록 함.\nB 150 bar — 반쯤 빈 상태. 비치용은 '다음 사용을 위해 완전히 충전한 상태로 보관'이 원칙 → 충전 · 교체.\nC 70 bar — 경보 압력(7.5 ± 0.5 MPa) 아래. 쓰면 안 되고 즉시 충전.\n[출처] " + BOOK + " 136쪽 ⑮(270 bar 이상 확인) · 139쪽(용기는 완전히 충전된 상태로 보관) / " + KFI + " 제4조 제9항 제1호\n[구분] 판단 문구는 교재 · 고시를 바탕으로 한 강사 정리 — 실제 장비는 사용설명서 기준 압력을 따름\n[그림] 압력계는 설명용으로 그린 모형(0~300 bar), 실제 제품 눈금과 다를 수 있음",
      badge="교재 · 고시", section="정리")

ox = [("연기가 엷어지면 면체를 벗어도 된다", "X", "안전한 곳으로 나와서 벗습니다 — 교재 130쪽 ④"),
      ("공기호흡기 용기에 산소를 넣어도 된다", "X", "공기만 — 형식승인 고시 제20조 제7호"),
      ("경보가 울리면 하던 일을 마치고 나온다", "X", "즉시 나옵니다 — 소방전술 2 · 95쪽"),
      ("층마다 2개 이상 둬야 하는 곳이 있다", "O", "영화상영관 · 대규모점포 · 지하역사 · 지하상가 — NFPC 302 제4조"),
      ("근무자 소방훈련 · 교육은 연 1회 이상", "O", "기록부 2년 보관 — 화재예방법 시행규칙 제36조")]
e = []
for i, (q, a, why) in enumerate(ox):
    y = 292 + i * 120
    e += [S(128, y, 1664, 108, "card", shape="card", radius=16, step=i * 2 + 1, anim="rise"),
          T(168, y + 10, 52, 88, "%d" % (i + 1), fs=36, color="accent", weight=700, font="mono", lh=2.2, step=i * 2 + 1, anim="rise"),
          T(230, y + 14, 820, 80, q, fs=30, color="title", weight=700, lh=1.35, valign="middle", step=i * 2 + 1, anim="rise"),
          S(1060, y + 14, 80, 80, GRN if a == "O" else RED, a, fs=44, shape="ellipse", weight=700, step=i * 2 + 2, anim="pop"),
          T(1170, y + 14, 600, 80, why, fs=24, color="fg", lh=1.4, valign="middle", step=i * 2 + 2, anim="fade")]
light("ox", "1분", "정리 · 활동지 4 · 5번", "O · X 로 " + sp("다섯 문제", ORG), e,
      "[시간] 1분 · 클릭 10번 — 문제(홀수 클릭) → 손 들기 → 정답(짝수 클릭)\n시간이 부족하면 정답만 빠르게 엽니다.\n[출처] 각 줄 오른쪽에 표시 — " + BOOK + " 130쪽 / " + KFI + " 제20조 제7호 / 「소방전술 2」 95쪽 / " + NFPC + " 제4조 제1항 제3호 / " + LAW_R + " 제36조",
      badge="O · X")

e = [S(128, 296, 1664, 120, "card", shape="card", radius=18, anim="rise"),
     T(168, 316, 1580, 80, "활동지 1 · 2번은 각자 건물 답이 다릅니다 → " + sp("두세 명", ORG) + "만 발표", fs=32, color="title", weight=700, valign="middle", anim="rise")]
qa = [("1", "우리 건물은 대상인가? 몇 개를 어디에?", "시행령 별표 4 · NFPC 302 제4조로 스스로 판단 — 손 든 분 중 한 분 발표"),
      ("2", "사진 속 보관함 — 점검표 20-E 4항목 판정", "반출 쉬움 · 표지 · 변형 손상 · 종류 개수 — 하나라도 ‘불량’이면 바로 조치")]
for i, (k, q, a) in enumerate(qa):
    y = 450 + i * 210
    e += [S(128, y, 1664, 190, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(168, y + 36, 70, 70, ACC, k, fs=34, shape="ellipse", weight=700, step=i + 1, anim="pop"),
          T(270, y + 28, 1480, 60, q, fs=32, color="title", weight=700, step=i + 1, anim="rise"),
          T(270, y + 100, 1480, 70, a, fs=27, color="fg", lh=1.45, step=i + 1, anim="rise")]
light("q12", "1분", "정리 · 활동지 1 · 2번", "우리 건물로 " + sp("돌아가서", ORG) + " 할 일", e,
      "[시간] 1분 · 클릭 2번\n(클릭) 1번 — 손 든 분 가운데 한 분에게 용도 · 층수 · 비치 수량을 묻습니다.\n(클릭) 2번 — 활동지 사진(보관함)의 판정 결과를 묻고, '하나라도 불량이면 바로 조치'로 맺습니다.\n[출처] " + DEC + " 별표 4 제3호 나목 / " + NFPC + " 제4조 / " + CHK + " 20-E-001~004\n[준비] 활동지 2번용 보관함 사진은 강사가 준비(실제 건물 사진 사용 시 상호 · 위치가 보이지 않게)",
      badge="활동지")

e = [S(128, 262, 64, 6, ORG, shape="rect", radius=0, anim="wipe", delay=0.1),
     T(212, 244, 600, 40, "마무리", fs=24, color=ORL, weight=700, ls=0.16, anim="fade", delay=0.15),
     T(128, 300, 900, 250, "꺼낼 줄 아는 사람이<br>" + sp("한 명 더", ORL) + " 생겼습니다", fs=76, color="#FFFFFF", weight=700, lh=1.18, anim="blur", delay=0.3, dur=1.2),
     T(128, 580, 860, 110, "오늘 순서 그대로, 우리 직원 교육(연 1회 이상)에<br>쓰십시오.", fs=30, color=SUB, lh=1.5, anim="rise", delay=0.7)]
for i, t in enumerate(["보관함 앞 · 표지 · 사용방법 표지 확인", "압력계 270 bar 이상 · 경보 75 bar", "경보가 울리면 즉시 나온다", "직원 교육 연 1회 · 기록 2년"]):
    e.append(T(128, 712 + i * 56, 900, 50, sp("✓", "#8CE99A") + "　" + t, fs=28, color="#FFFFFF", weight=600, anim="left", delay=1.1 + i * 0.2))
slides.append(dict(id="closing", layout="free", time="4분", bare=True, tr="fade", bg=dbg(PFX, src="media/scba-bg-close.jpg"), els=e,
                   notes="[시간] 4분 — 질의응답 · 설문 · 장비 정리\n\"오늘 80명 모두 한 번씩 직접 쓰셨습니다. 여러분 건물에 꺼낼 줄 아는 사람이 한 명 더 생긴 겁니다.\"\n\"돌아가시면 보관함 앞, 표지, 사용방법 표지를 확인하시고, 압력계가 270 bar 이상인지 보십시오. 오늘 순서 그대로 직원 교육에 쓰시면 됩니다.\"\n질문을 받고, 설문 · 완료 명단을 확인합니다. 장비는 세트별 잔압 기록 → 세척 · 건조 → 충전 순으로 정리합니다(교재 137~139쪽).\n[출처] " + LAW_R + " 제36조 / " + BOOK + " 136 · 137~139쪽" + GEN))

# ═════════════════════════════ 부록
src_rows = [("법", LAW_A, "제24조 제5항 · 제37조 제1항"), ("규칙", LAW_R, "제36조"),
            ("시행령", DEC, "별표 4 제3호 나목"), ("고시", NFPC, "제3조 · 제4조"),
            ("공고", NFTC, "표 2.1.1.1(단서 — 확인 필요)"), ("고시", KFI, "제3 · 4 · 10 · 20조"),
            ("고시", CHK, "20-E-001~004 · 9-N-003"), ("규칙", GAS, ""),
            ("교재", BOOK + " · 「소방전술 1 · 2」", "125~139 · 386~388쪽 등")]
TAGC = {"법": RED, "규칙": ORG, "시행령": ORG, "고시": ACC, "공고": ACC, "교재": GRY}
e = []
for i, (k, a, b) in enumerate(src_rows):
    y = 288 + i * 66
    e += [S(128, y, 120, 52, TAGC[k], k, fs=24, radius=10, weight=700, anim="fade", delay=i * 0.05),
          T(270, y + 2, 1160, 56, a, fs=24, color="title", weight=600, lh=1.2, valign="middle", anim="fade", delay=i * 0.05),
          T(1440, y + 2, 352, 56, b, fs=24, color="muted", lh=1.2, valign="middle", anim="fade", delay=i * 0.05)]
light("sources", "", "부록 · 근거", "이 교안의 " + sp("근거", ORG) + " 목록 (2026. 12. 10. 확인)", e,
      "[부록] 질문이 나오면 이 장으로 옵니다.\n법령 · 고시는 국가법령정보센터 원문으로 2026. 12. 10. 확인. 상세 조문은 「공기호흡기 착용 교육 근거 레퍼런스(소방안전관리자)」 Ⅲ장.\n[확인 필요] NFTC 302 표 2.1.1.1 단서(직원 상주 인근 사무실 비치)와 NFPC 302 의 차이 / 복합재료 용기 사용 연한 / 소방시설법 조회 화면의 시행일 표시",
      badge="부록", section="부록", tfs=50)

e = [V(128, 290, 1100, 618, "media/scba-v-full.mp4", "media/scba-v-full.jpg", radius=20, anim="zoom"),
     S(1270, 290, 522, 618, "card", shape="card", radius=20, anim="fade"),
     T(1306, 320, 460, 44, "영상 출처", fs=28, color="accent", weight=700, anim="fade"),
     T(1306, 376, 460, 300, "중앙소방학교<br>「[화재 2급] 공기호흡기 장착 및 비상호흡법」<br><br>공공누리 제1유형<br>(출처 표시 · 상업적 이용 · 변경 가능)", fs=26, color="title", lh=1.5, anim="fade"),
     T(1306, 700, 460, 190, "소방대원용 실기 영상입니다. 방화복 · 헬멧 · 인명구조경보기 · 비상호흡법은 소방안전관리자 실습 범위 밖입니다.", fs=24, color="fg", lh=1.5, anim="fade")]
light("video", "", "부록 · 전체 영상(6분)", "중앙소방학교 " + sp("공기호흡기 장착", ORG) + " 전체 영상", e,
      "[부록] 대기석에서 반복해 보거나, 질문이 나왔을 때 틉니다.\n구간: 0:10 조립 · 장착(제한시간 3분) → 1:26 등지게 → 1:50 면체 → 2:00 양압 확인 → 2:50 경보기 · 비상호흡(스킵 · 카운트) → 4:50 탈착 → 5:40 장비 확인\n[영상] " + VID + " — 원본 1280×720 AVI 를 MP4 로 바꿈, 끝의 제작진 이름 화면은 뺌\n[원본] nfsa.go.kr 자료실 › 동영상 자료 「[화재 2급] 1. 공기호흡기 장착 및 비상호흡법」",
      badge="부록", tfs=50)

deck = {"app": "taestep", "v": 1, "id": TITLE, "title": TITLE,
        "subtitle": "인명구조기구 공기호흡기 — 비치 기준 · 구성 · 원칙 · 점검 · 2인 1조 착용 실습",
        "audience": "소방안전관리자 약 80명", "minutes": 120, "theme": "midnight",
        "transition": "fade", "stagger": 0, "accent": ACC, "org": "인천소방학교",
        "footer": "공기호흡기 착용 이론 · 실습", "folder": "소방안전관리자 교육",
        "created": "2026-12-10T14:00:00.000Z", "modified": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),  # 만들 때마다 지금 시각 — 기기에 남은 예전 작업본보다 저장소 판이 먼저 열리게
        "bg": {"src": LT, "tone": "none", "dim": 0, "motion": "none"},
        "slides": slides}
json.dump(deck, open(OUT, "w"), ensure_ascii=False, indent=1)
tot = sum(int(s["time"].rstrip("분")) for s in slides if s.get("time"))
print("slides", len(slides), "minutes", tot)
