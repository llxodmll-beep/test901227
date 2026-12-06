#!/usr/bin/env python3
# 다수사상자 교안(TAESTEP) 생성기 — 근거: 「다수사상자 발생 재난 119구급대응 표준매뉴얼」(2024, 소방청)
import json, sys, copy

OUT = sys.argv[1]
BG = json.load(open(sys.argv[2]))  # 이미지별 배경 설정(통제단 교안에서 가져옴)

NAVY = "#0B1B33"; ACC = "#1F4E8C"; DK = "#9CC3FF"
RED = "#C92A2A"; YEL = "#FAB005"; GRN = "#2B8A3E"; BLK = "#212529"
TITLE = "다수사상자 현장, 지휘관은 무엇을 세는가"
SRC = "「다수사상자 발생 재난 119구급대응 표준매뉴얼」(소방청, 2024)"

n = [0]
def nid():
    n[0] += 1
    return "m%04d" % n[0]

def T(x, y, w, h, html, fs=26, color="fg", weight=400, align="left", lh=1.4, **kw):
    e = dict(id=nid(), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color,
             weight=weight, align=align, lh=lh)
    e.update(kw); return e

def S(x, y, w, h, fill, html="", fs=26, color="#FFFFFF", shape="round", radius=16, **kw):
    e = dict(id=nid(), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html,
             fs=fs, color=color, radius=radius)
    e.update(kw); return e

def L(x, y, w, h, stroke="#7F8DA3", sw=3, arrow="end", **kw):
    if h == 0: y -= 31  # 가로선은 엔진에서 31px 아래에 그려짐(실측) — 보정
    e = dict(id=nid(), type="line", x=x, y=y, w=w, h=h, stroke=stroke, sw=sw, arrow=arrow)
    e.update(kw); return e

def bg(src, **over):
    b = copy.deepcopy(BG[src]); b.update(over); return b

RED_FX = "#E03131"
BUS_FX = [
    {"t": "rain", "a": 0.95, "s": 1.5},
    {"t": "beacon", "x": 36, "y": 19.8, "r": 7, "c": "red", "d": 0, "a": 1, "s": 1.7},
    {"t": "beacon", "x": 43.5, "y": 19.2, "r": 8, "c": "red", "d": 0.25, "a": 1, "s": 1.7},
    {"t": "beacon", "x": 50.5, "y": 19.8, "r": 7, "c": "red", "d": 0.5, "a": 1, "s": 1.7},
    {"t": "beacon", "x": 31.5, "y": 21, "r": 6, "c": "red", "d": 0.15, "a": 0.95, "s": 1.5},
    {"t": "beacon", "x": 55, "y": 16, "r": 6, "c": "blue", "d": 0.4, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 63.5, "y": 13.8, "r": 7, "c": "red", "d": 0.1, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 67, "y": 11, "r": 6, "c": "blue", "d": 0.6, "a": 1, "s": 1.6},
    {"t": "beacon", "x": 42, "y": 60, "r": 20, "c": "red", "d": 0.25, "a": 0.4, "s": 1.7},
    {"t": "beacon", "x": 25, "y": 45, "r": 14, "c": "blue", "d": 0.6, "a": 0.3, "s": 1.6},
    {"t": "glow", "x": 47.5, "y": 38.5, "r": 7, "c": "white", "a": 0.8, "s": 0.8},
    {"t": "glow", "x": 57.7, "y": 38.5, "r": 7, "c": "white", "a": 0.8, "s": 0.9},
    {"t": "glow", "x": 95.5, "y": 25.5, "r": 9, "c": "amber", "a": 0.6, "s": 0.6},
    {"t": "sweep", "c": "white", "a": 0.45, "d": 1},
]
BG["media/mci-cover-bus.jpg"] = {"src": "media/mci-cover-bus.jpg", "shade": "5,12,24", "dim": 0.04, "motion": "zoom-in", "speed": 1.2, "amt": 0.8, "fx": BUS_FX}

# 밝은 장 배경 — 다수사상자 전용 6장(힉스필드 생성 → 왼쪽은 비우고 오른쪽 1/3에만 장면, 흐리게 처리)
LT_FX = {
    1: [{"t": "ring", "x": 74, "y": 52, "r": 9, "c": "navy", "a": 0.45, "s": 0.7}, {"t": "aura", "x": 84, "y": 80, "r": 30, "c": "sky", "a": 0.6, "s": 0.8}],
    2: [{"t": "glow", "x": 84, "y": 57, "r": 9, "c": "amber", "a": 0.35, "s": 0.5}, {"t": "aura", "x": 88, "y": 30, "r": 40, "c": "orange", "a": 0.45, "s": 0.7}],
    3: [{"t": "ring", "x": 89, "y": 38, "r": 10, "c": "navy", "a": 0.5, "s": 0.8}, {"t": "aura", "x": 90, "y": 70, "r": 36, "c": "orange", "a": 0.45, "s": 0.7}],
    4: [{"t": "ring", "x": 82, "y": 9, "r": 7, "c": "red", "a": 0.45, "s": 0.8, "d": 0}, {"t": "ring", "x": 82, "y": 30, "r": 7, "c": "amber", "a": 0.45, "s": 0.8, "d": 0.8}, {"t": "ring", "x": 82, "y": 55, "r": 7, "c": "green", "a": 0.45, "s": 0.8, "d": 1.6}],
    5: [{"t": "glow", "x": 85, "y": 25, "r": 14, "c": "sky", "a": 0.35, "s": 0.5}, {"t": "aura", "x": 82, "y": 85, "r": 34, "c": "navy", "a": 0.35, "s": 0.6}],
    6: [{"t": "ring", "x": 92, "y": 58, "r": 10, "c": "navy", "a": 0.45, "s": 0.7}, {"t": "aura", "x": 86, "y": 20, "r": 36, "c": "sky", "a": 0.5, "s": 0.8}],
}
LT_MAP = {"agenda": 1, "goal": 3, "alert": 2, "flow": 6, "change": 2, "handover": 3,
          "cmscrapt": 3, "radio": 1, "stage": 2, "roles": 3, "place": 6,
          "mass-start": 4, "mmass": 6, "start": 4, "formula": 6, "ninebox": 1, "practice": 4, "pitfall": 2,
          "xvr5": 5, "board": 6, "mistakes": 5, "pocket": 1, "quiz": 3}
lt_i = [0]
def lbg(id=None):
    k = LT_MAP.get(id) or (lt_i[0] % 6 + 1); lt_i[0] += 1
    return {"src": "media/mci-lt-%d.jpg" % k, "tone": "none", "dim": 0,
            "motion": "pan-right" if lt_i[0] % 2 else "pan-left", "speed": 0.5, "amt": 0.4, "fx": LT_FX[k]}

def sp(t, c):  # 색 글자
    return '<span style="color:%s;font-weight:700">%s</span>' % (c, t)

slides = []

def light(id, time, kicker, title, els, notes, badge=None, tip=None, tipstep=None, section=None, tfs=56):
    e = [S(128, 80, 44, 4, "accent", shape="rect", radius=0, anim="wipe"),
         T(188, 64, 1100, 36, kicker, fs=24, color="accent", weight=700, ls=0.12, anim="fade"),
         T(128, 112, 1664 if not badge else 1300, 150, title, fs=tfs, color="title", weight=700, lh=1.22)]
    if badge:
        w = 40 + 25 * len(badge)
        e.append(S(1792 - w, 62, w, 48, NAVY, badge, fs=24, radius=24, weight=700, anim="fade"))
    e += els
    if tip:
        st = tipstep if tipstep is not None else (max([x.get("step", 0) for x in els] + [0]) + 1)
        e.append(S(128, 900, 1664, 76, NAVY, sp("지휘관 팁", DK) + "　" + tip, fs=27, radius=18,
                   align="left", weight=500, step=st, anim="wipe", dur=0.9))
    s = dict(id=id, layout="free", time=time, bg=lbg(id), els=e, notes=notes)
    if section: s["section"] = section
    slides.append(s)

def dark_section(id, num, kicker, title, sub, src, notes, section, tsize=96, x=128, tw=760, sw=700, bgv=None):
    e = [T(x, 236, 400, 150, num, fs=150, color=DK, weight=700, lh=1, font="mono", anim="fade", alpha=0.9),
         S(x, 420, 72, 6, ACC, shape="rect", radius=0, anim="wipe", delay=0.1),
         T(x + 92, 404, tw - 92, 40, kicker, fs=24, color=DK, weight=700, ls=0.16, anim="fade", delay=0.15),
         T(x, 464, tw, 260, title, fs=tsize, color="#FFFFFF", weight=700, lh=1.18, anim="rise", delay=0.3, dur=1),
         T(x, 740, sw, 160, sub, fs=32, color="#C9D3E3", lh=1.5, anim="rise", delay=0.6)]
    slides.append(dict(id=id, layout="free", time="1분", bare=True, tr="zoom", bg=bgv or bg(src), els=e,
                       notes=notes, section=section))

# XVR 훈련실 그림(사용자 ChatGPT) — 어두운 면 = 왼쪽 약 33%(x 0~640). 모션: 대형 화면 빛 · 화면 속 경광등 · 스치는 빛
XVR_BG = {"src": "media/mci-xvr-room.jpg", "shade": "5,12,24", "dim": 0.06, "motion": "zoom-in", "speed": 0.7, "amt": 0.6, "fx": [
    {"t": "glow", "x": 61, "y": 22, "r": 16, "c": "white", "a": 0.45, "s": 0.7},
    {"t": "glow", "x": 86, "y": 20, "r": 16, "c": "white", "a": 0.45, "s": 0.6},
    {"t": "beacon", "x": 52, "y": 24, "r": 3, "c": "red", "d": 0, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 71, "y": 25, "r": 3, "c": "blue", "d": 0.3, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 77.5, "y": 22, "r": 3, "c": "red", "d": 0.5, "a": 0.9, "s": 1.5},
    {"t": "beacon", "x": 79, "y": 34, "r": 3, "c": "red", "d": 0.2, "a": 0.9, "s": 1.5},
    {"t": "beacon", "x": 87, "y": 11, "r": 2.5, "c": "red", "d": 0.7, "a": 0.9, "s": 1.5},
    {"t": "glow", "x": 70, "y": 45, "r": 30, "c": "blue", "a": 0.35, "s": 0.5},
    {"t": "sweep", "c": "white", "a": 0.35, "d": 1.5},
]}

# ───────────────────────── 0. 도입 (10분)
# 그림의 어두운 면 = 왼쪽 약 27%(x 0~520) → 글은 x 64~500 안에만
e = [T(64, 64, 440, 36, "인천소방학교 지휘역량강화센터", fs=24, color="#FFFFFF", weight=600, anim="fade"),
     S(64, 150, 56, 6, RED_FX, shape="rect", radius=0, anim="wipe", delay=0.1, emph="pulse", emphAt=0),
     T(136, 132, 380, 40, "MASS CASUALTY", fs=24, color="#FF8787", weight=700, ls=0.16, anim="fade", delay=0.15),
     T(64, 176, 440, 36, "현장지휘관 자격인증 교육", fs=24, color=DK, weight=700, ls=0.06, anim="fade", delay=0.2),
     T(64, 240, 460, 340, "다수사상자<br>현장,<br>지휘관은<br>" + sp("무엇을 세는가", "#FF8787"), fs=72, color="#FFFFFF", weight=700, lh=1.15, anim="rise", delay=0.35, dur=1.1),
     T(64, 604, 440, 130, "임시의료소 · 현장응급의료소<br>사상자 파악 실무<br>— XVR 가상재난 지휘훈련 대비", fs=26, color="#C9D3E3", lh=1.5, anim="rise", delay=0.7)]
meta = [("대상", "소방위 ~ 소방령<br>(현장지휘관)", 64, 250, 760, 80), ("시간", "90분", 336, 120, 760, 42),
        ("일시", "　　　　　", 64, 130, 892, 42), ("장소", "　　　　　", 210, 130, 892, 42), ("강사", "　　　　　", 356, 130, 892, 42)]
for i, (k, v, x, w, y, h) in enumerate(meta):
    e += [T(x, y, w, 34, k, fs=24, color="#FF8787" if i < 2 else DK, weight=700, ls=0.1, anim="fade", delay=1 + i * 0.08),
          T(x, y + 34, w, h, v, fs=26, color="#FFFFFF", weight=500, lh=1.35, anim="fade", delay=1 + i * 0.08)]
    if i >= 2: e.append(S(x, y + 80, 130, 2, "#7F8DA3", shape="rect", radius=0, anim="fade", delay=1.1))
slides.append(dict(id="cover", layout="free", bare=True, tr="fade", section="도입",
                   bg=bg("media/mci-cover-bus.jpg"), els=e,
                   notes="[시간] 교육 시작 전\n교육 시작 전에 띄워 두는 표지입니다. 일시 · 장소 · 강사는 빈칸이며, 편집 화면에서 글상자를 눌러 채웁니다.\n[출처] 교안 전체 근거: " + SRC + "\n[그림] 사용자가 ChatGPT로 만든 그림(mci-cover-bus) — 비 오는 밤, 전도된 버스 · 구급차 · 분류 방수포 4색 · 소방 기동복 대원. 모션: 비 · 구급차 경광등 · 뒤쪽 소방차 적청 경광등 · 젖은 노면 반사 · 전조등 · 버스 실내등 · 스치는 빛"))

# 2장 — 사용자 ChatGPT 그림(mci-ask-triage): 어두운 면 = 왼쪽 약 38%(x 0~720) → 글은 x 96~690 안에만
ASK_BG = {"src": "media/mci-ask-triage-b.jpg", "shade": "5,12,24", "dim": 0.04, "motion": "zoom-in", "speed": 0.9, "amt": 0.5, "px": 60, "py": 50, "fx": [
    {"t": "rain", "a": 1, "s": 1.6},
    {"t": "beacon", "x": 44, "y": 22, "r": 5, "c": "red", "d": 0, "a": 1, "s": 1.7},
    {"t": "beacon", "x": 48, "y": 21.5, "r": 5, "c": "red", "d": 0.35, "a": 1, "s": 1.7},
    {"t": "beacon", "x": 53, "y": 21.5, "r": 5, "c": "blue", "d": 0.2, "a": 1, "s": 1.6},
    {"t": "beacon", "x": 56.5, "y": 21, "r": 5, "c": "blue", "d": 0.6, "a": 1, "s": 1.6},
    {"t": "beacon", "x": 55, "y": 24, "r": 6, "c": "red", "d": 0, "a": 1, "s": 1.8},
    {"t": "beacon", "x": 58.5, "y": 24, "r": 6, "c": "red", "d": 0.25, "a": 1, "s": 1.8},
    {"t": "beacon", "x": 61.5, "y": 24.5, "r": 6, "c": "red", "d": 0.5, "a": 1, "s": 1.8},
    {"t": "beacon", "x": 66.5, "y": 24.5, "r": 5, "c": "red", "d": 0.15, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 69.5, "y": 24.5, "r": 5, "c": "blue", "d": 0.45, "a": 0.95, "s": 1.6},
    {"t": "beacon", "x": 84, "y": 20, "r": 4, "c": "blue", "d": 0.7, "a": 0.9, "s": 1.5},
    {"t": "beacon", "x": 51, "y": 72, "r": 16, "c": "red", "d": 0.25, "a": 0.45, "s": 1.8},
    {"t": "beacon", "x": 57, "y": 69, "r": 10, "c": "blue", "d": 0.6, "a": 0.4, "s": 1.6},
    {"t": "ring", "x": 47, "y": 56, "r": 14, "c": "red", "a": 0.8, "s": 1.1, "d": 1.5},
    {"t": "glow", "x": 47, "y": 56, "r": 10, "c": "red", "a": 0.35, "s": 1.1},
    {"t": "glow", "x": 82.8, "y": 8, "r": 9, "c": "amber", "a": 0.6, "s": 0.5},
    {"t": "glow", "x": 68, "y": 9.4, "r": 7, "c": "amber", "a": 0.55, "s": 0.6},
    {"t": "glow", "x": 60.5, "y": 34.5, "r": 6, "c": "white", "a": 0.7, "s": 0.8},
    {"t": "beacon", "x": 87.6, "y": 57.5, "r": 1.6, "c": "red", "d": 0, "a": 0.9, "s": 0.7},
    {"t": "smoke", "x": 86, "y": 30, "r": 18, "c": "white", "a": 0.3, "s": 0.8, "d": 0},
    {"t": "smoke", "x": 91, "y": 22, "r": 22, "c": "white", "a": 0.25, "s": 0.7, "d": 5},
    {"t": "sweep", "c": "white", "a": 0.4, "d": 1.2},
]}
e = [S(96, 262, 72, 6, RED_FX, shape="rect", radius=0, anim="wipe", delay=0.1, emph="pulse", emphAt=0),
     T(188, 246, 520, 40, "첫 질문 · 30초 동안 생각해 보십시오", fs=24, color="#FF8787", weight=700, ls=0.12, anim="fade", delay=0.15),
     T(96, 300, 600, 330, "지금 이 현장,<br>" + sp("중상", "#FF8787") + "은<br>몇 명입니까?", fs=84, color="#FFFFFF", weight=700, lh=1.18, anim="rise", delay=0.3, dur=1),
     T(96, 690, 600, 170, "보이는 사람은 셀 수 있습니다.<br>걸어 나간 사람, 다른 차로 떠난 사람은<br>누가 세고 있습니까?", fs=30, color="#C9D3E3", lh=1.55, anim="rise", delay=0.6)]
slides.append(dict(id="ask", layout="free", time="2분", bare=True, tr="fade", bg=ASK_BG, els=e,
                   notes="[시간] 2분\n\"버스가 넘어졌고, 구급차 두 대가 먼저 도착했습니다. 5분 뒤 상황실이 묻습니다. '중상 몇, 경상 몇입니까?' 여러분은 무엇을 근거로 답하시겠습니까?\" 두세 명에게 답을 듣습니다. '보이는 사람 수'로 답하면, 걸어서 병원에 간 사람 · 자차로 떠난 사람은 어떻게 세는지 되묻습니다. (그림 오른쪽 끝 — 은박 담요를 두르고 걸어 나가는 사람들을 가리키며)\n[구분] 강사 의견(문제 제기)\n[그림] 사용자가 ChatGPT로 만든 그림(mci-ask-triage-b, 지휘관이 집계표 · 무전기를 손에 든 판) — 비 오는 밤, 전도 버스 앞 4색 분류 방수포 위 환자들, 클립보드를 든 지휘관, 걸어 나가는 경상자. 모션: 굵은 비 · 소방차 · 구급차 적청 경광등(시간차) · 젖은 노면 반사 · 긴급(적색) 방수포 위 붉은 맥동 고리 · 가로등 · 버스 쪽 김 · 지휘관 무전기 송신등 · 스치는 빛"))

# 고양 사례 — 어두운 장
GOYANG_BG = {"src": "media/mci-goyang-a.jpg", "shade": "5,12,24", "dim": 0.12, "motion": "zoom-in", "speed": 0.7, "amt": 0.35, "px": 15, "py": 60, "fx": [
    {"t": "rain", "a": 0.35},
    {"t": "beacon", "x": 58.4, "y": 61.2, "r": 2.2, "c": "red", "d": 0, "a": 0.95, "s": 0.9},
    {"t": "beacon", "x": 59.8, "y": 61.2, "r": 2.2, "c": "blue", "d": 0.35, "a": 0.95, "s": 0.9},
    {"t": "beacon", "x": 63.6, "y": 60.2, "r": 2.6, "c": "red", "d": 0.2, "a": 0.95, "s": 0.9},
    {"t": "beacon", "x": 65.6, "y": 60.2, "r": 2.6, "c": "blue", "d": 0.55, "a": 0.95, "s": 0.9},
    {"t": "beacon", "x": 83.4, "y": 58.6, "r": 2.6, "c": "red", "d": 0.1, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 87.6, "y": 58.6, "r": 2.6, "c": "blue", "d": 0.45, "a": 0.95, "s": 0.8},
    {"t": "glow", "x": 59.5, "y": 74, "r": 5, "c": "red", "a": 0.45, "s": 1.1},
    {"t": "glow", "x": 85, "y": 76, "r": 5, "c": "blue", "a": 0.4, "s": 1.3},
    {"t": "glow", "x": 72, "y": 48, "r": 8, "c": "white", "a": 0.35, "s": 0.6},
    {"t": "smoke", "x": 76, "y": 52, "r": 16, "c": "smoke", "a": 0.55, "s": 0.8, "d": 0},
    {"t": "smoke", "x": 82, "y": 32, "r": 24, "c": "smoke", "a": 0.5, "s": 0.7, "d": 4},
    {"t": "smoke", "x": 90, "y": 12, "r": 28, "c": "smoke", "a": 0.45, "s": 0.6, "d": 8},
    {"t": "sweep", "c": "white", "a": 0.3, "d": 1.5},
]}
e = [S(128, 132, 72, 6, ACC, shape="rect", radius=0, anim="wipe"),
     T(220, 116, 900, 40, "사례 · 고양종합터미널 화재 (2014. 5. 26.)", fs=24, color=DK, weight=700, ls=0.12, anim="fade"),
     T(128, 170, 1000, 150, '<span data-count="124">124</span>명 중 ' + sp('<span data-count="111">111</span>명', "#8CE99A") + "이<br>경상이었습니다", fs=64, color="#FFFFFF", weight=700, lh=1.2, anim="rise", delay=0.2)]
for i, (k, v, c, tc) in enumerate([("사망", 9, BLK, "#FFFFFF"), ("중상", 4, RED, "#FFFFFF"), ("경상", 111, GRN, "#FFFFFF")]):
    x = 128 + i * 300
    e += [S(x, 360, 280, 220, c, "", radius=20, alpha=0.92, step=1, anim="pop", delay=i * 0.15),
          T(x + 28, 380, 230, 40, k, fs=28, color=tc, weight=700, step=1, anim="pop", delay=i * 0.15),
          T(x + 28, 430, 240, 120, '<span data-count="%d">%d</span><span style="font-size:36px">명</span>' % (v, v), fs=96, color=tc, weight=700, lh=1.1, font="mono", step=1, anim="pop", delay=i * 0.15)]
e += [T(128, 610, 900, 100, sp("경상자 100여 명", "#8CE99A") + "이 스스로 인근 병원으로 이동 → 인근 응급실 과밀", fs=30, color="#FFFFFF", lh=1.45, step=2, anim="rise"),
      T(128, 720, 900, 140, "임시의료소 미설치 · 중증도 분류 미흡<br>상황실 ↔ 구급대 병상 · 이송병원 통신 실패", fs=30, color="#C9D3E3", lh=1.5, step=3, anim="rise"),
      S(128, 890, 900, 76, ACC, "숫자를 모르면 분산이송도, 병원 선정도 할 수 없습니다.", fs=28, radius=18, align="left", weight=600, step=4, anim="wipe")]
slides.append(dict(id="goyang", layout="free", time="4분", bare=True, tr="fade", bg=GOYANG_BG, els=e,
                   notes="[시간] 4분 · 클릭 4번\n\"2014년 고양종합터미널 화재입니다. 총 사상자 124명.\" (클릭) \"사망 9, 중상 4, 경상 111명. 대부분이 경상이었습니다.\" (클릭) \"그런데 그 경상자 100여 명이 스스로 가까운 병원으로 갔고, 인근 응급실이 넘쳤습니다.\" (클릭) \"매뉴얼이 꼽은 문제는 임시의료소 미설치, 분류 미흡, 상황실과 구급대 간 통신 실패였습니다.\" (클릭) \"숫자를 모르면 분산이송을 할 수 없습니다. 오늘은 그 숫자를 세는 법입니다.\"\n[출처] " + SRC + " Ⅷ-1 고양종합터미널 화재(2014), p.84~85 — 사상자 총 124명(사망 9, 중상 4, 경상 111), 대응 문제점 분석\n[그림] 이해를 돕기 위한 그림 — 사용자가 ChatGPT로 만든 그림(mci-goyang-a, 실제 고양종합터미널 사진 아님). 연기 나는 대형 터미널, 구급차 2대 · 소방차 1대, 담요를 두르고 스스로 걸어 나가는 경상자들. 모션: 약한 비 · 구급차 · 소방차 적청 경광등(시간차) · 젖은 노면 반사 · 피어오르는 연기 · 스치는 빛"))

# 진행 순서
ag = [("00", "도입", "10분", "사례로 보는 '숫자'"), ("01", "체계", "15분", "임시의료소 → 현장응급의료소"),
      ("02", "입장별 임무", "20분", "CMS-CRAPT · 장소 선정"), ("03", "분류와 집계", "20분", "M-MASS · START · 중상/경상"),
      ("04", "XVR 적용", "15분", "첫 5분 · 상황판 · 흔한 실수"), ("05", "정리", "10분", "포켓 카드 · 퀴즈")]
e = []
for i, (k, t, m, d) in enumerate(ag):
    x = 128 + (i % 3) * 563; y = 300 + (i // 3) * 290
    e += [S(x, y, 538, 260, "card", "", shape="card", radius=18, step=0, anim="rise", delay=0.1 * i),
          T(x + 32, y + 28, 120, 60, k, fs=44, color="accent", weight=700, font="mono", lh=1, anim="rise", delay=0.1 * i),
          S(x + 538 - 32 - 110, y + 30, 110, 44, NAVY, m, fs=24, radius=22, weight=700, anim="rise", delay=0.1 * i),
          T(x + 32, y + 104, 474, 56, t, fs=38, color="title", weight=700, lh=1.25, anim="rise", delay=0.1 * i),
          T(x + 32, y + 170, 474, 70, d, fs=26, color="fg", lh=1.4, anim="rise", delay=0.1 * i)]
for x in e:
    if x["type"] == "shape" and x.get("shape") == "card": x["fill"] = "card"
light("agenda", "2분", "진행 순서 · 90분", "오늘은 이 순서로 갑니다", e,
      "[시간] 2분\n\"오늘 90분은 다섯 부분입니다. 체계 → 입장별 임무 → 분류와 집계 → XVR 적용 → 정리. 3부 '분류와 집계'가 오늘의 중심입니다.\"\n[출처] 강사 구성")

# 학습목표
obj = [("01", "첫 5분의 무전", "CMS-CRAPT 8글자 순서로<br>지휘권 선언 · 상황보고 · 장소 전파"),
       ("02", "지휘권의 흐름", "임시의료소장 → 현장응급의료소장<br>언제, 무엇을 넘기는가"),
       ("03", "기준 시각이 붙은 숫자", "중상 = 긴급 + 응급<br>경상 = 비응급 · 사망은 따로")]
e = []
for i, (k, t, d) in enumerate(obj):
    x = 128 + i * 563
    e += [S(x, 300, 538, 520, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, 300, 538, 8, ACC, radius=4, step=i + 1, anim="rise"),
          T(x + 36, 340, 300, 80, k, fs=64, color="accent", weight=700, font="mono", lh=1, step=i + 1, anim="rise"),
          T(x + 36, 450, 466, 110, t, fs=40, color="title", weight=700, lh=1.25, step=i + 1, anim="rise"),
          T(x + 36, 580, 466, 220, d, fs=30, color="fg", lh=1.6, step=i + 1, anim="rise")]
for x in e:
    if x.get("shape") == "card": x["fill"] = "card"
light("goal", "2분", "학습목표", "끝나면, 이 세 가지를 말할 수 있어야 합니다", e,
      "[시간] 2분 · 클릭 4번\n\"오늘 끝나면 세 가지를 말할 수 있어야 합니다.\" (클릭) \"첫 5분에 무엇을 무전하는가.\" (클릭) \"지휘권이 누구에게서 누구에게 넘어가는가.\" (클릭) \"기준 시각이 붙은 사상자 숫자를 보고하는가.\" (클릭) 아래 띠.\n[출처] " + SRC + " p.38(CMS-CRAPT), p.48(임시의료소장), p.32 · p.110(중상 · 경상 보고)",
      tip="XVR 훈련에서 이 세 가지를 그대로 연습합니다.")

# ───────────────────────── 1부 체계 (15분)
CH1_BG = {"src": "media/mci-ch1-handover.jpg", "shade": "5,12,24", "dim": 0.06, "motion": "zoom-in", "speed": 0.7, "amt": 0.35, "px": 0, "py": 50, "fx": [
    {"t": "rain", "a": 0.55},
    {"t": "glow", "x": 58.5, "y": 22, "r": 9, "c": "amber", "a": 0.7, "s": 0.5},
    {"t": "glow", "x": 75.5, "y": 22, "r": 9, "c": "amber", "a": 0.65, "s": 0.6},
    {"t": "ring", "x": 63.5, "y": 42, "r": 3.5, "c": "red", "d": 0, "a": 0.8},
    {"t": "ring", "x": 69.5, "y": 42, "r": 3.5, "c": "amber", "d": 0.8, "a": 0.8},
    {"t": "ring", "x": 75.5, "y": 42, "r": 3.5, "c": "green", "d": 1.6, "a": 0.8},
    {"t": "ring", "x": 81.5, "y": 41, "r": 3.5, "c": "white", "d": 2.4, "a": 0.6},
    {"t": "beacon", "x": 84.5, "y": 20.5, "r": 1.8, "c": "red", "d": 0, "a": 0.9, "s": 0.8},
    {"t": "beacon", "x": 88.5, "y": 19.8, "r": 1.8, "c": "blue", "d": 0.3, "a": 0.9, "s": 0.8},
    {"t": "beacon", "x": 93.5, "y": 18.8, "r": 2, "c": "red", "d": 0.15, "a": 0.9, "s": 0.8},
    {"t": "beacon", "x": 96.5, "y": 18.8, "r": 2, "c": "blue", "d": 0.45, "a": 0.9, "s": 0.8},
    {"t": "glow", "x": 90, "y": 38, "r": 6, "c": "red", "a": 0.35, "s": 1.2},
    {"t": "beacon", "x": 82.6, "y": 47, "r": 1, "c": "red", "d": 0, "a": 0.9, "s": 0.6},
    {"t": "smoke", "x": 84, "y": 8, "r": 18, "c": "smoke", "a": 0.45, "s": 0.7, "d": 0},
    {"t": "sweep", "c": "white", "a": 0.3, "d": 1.4},
]}
dark_section("ch1", "01", "PART 1 · 체계", "누가 의료소를<br>지휘하는가",
             "지휘권은 넘어가도,<br>숫자는 이어져야 합니다.", "media/mci-ch1-handover.jpg",
             "[시간] 1분\n\"1부는 체계입니다. 의료소는 소방이 세우는 임시의료소에서, 보건소장이 맡는 현장응급의료소로 바뀝니다. 그 사이에 숫자가 끊기지 않게 하는 것이 지휘관의 일입니다.\"\n[그림] 사용자가 ChatGPT로 만든 그림(mci-ch1-handover) — 비 오는 밤 임시의료소 천막 2동과 4색 분류 방수포, 앞쪽에서 지휘관이 색별 집계표를 다음 지휘관에게 넘기는 장면(지휘권은 넘어가도 숫자는 이어진다). 모션: 비 · 천막 불빛 · 방수포 빨강→노랑→초록→검정 차례 고리 · 구급차 경광등 · 무전기 송신등 · 연기 · 스치는 빛", "1부 체계", bgv=CH1_BG)

crit = [("다중이용시설", "예측 수용인구 20명 이상<br>다중이용시설의 화재 · 붕괴 · 침수"),
        ('사상자 <span data-count="10">10</span>명+', "10명 이상 사상자가 이미 발생,<br>추가 사상자 위험이 현저히 높을 때"),
        ('중증 <span data-count="5">5</span>명+', "중증 5명 이상 발생 가능성이<br>현저히 높고 장기화 우려가 있을 때"),
        ("지휘관 판단", "위 기준을 충족하지 않아도<br>현장지휘관 판단으로 전파 가능")]
e = []
for i, (t, d) in enumerate(crit):
    x = 128 + i * 422
    e += [S(x, 300, 400, 420, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, 300, 400, 8, RED if i < 3 else ACC, radius=4, step=i + 1, anim="rise"),
          T(x + 32, 344, 340, 64, t, fs=42, color="accent", weight=700, step=i + 1, anim="rise"),
          T(x + 32, 440, 346, 270, d, fs=29, color="fg", lh=1.6, step=i + 1, anim="rise")]
for x in e:
    if x.get("shape") == "card": x["fill"] = "card"
e.append(T(128, 760, 1664, 120, "그 밖에 — 다중교통사고 · 군중 운집 행사 · 태풍 · 지진 등 자연재해 · 화학물질 누출 · 방사선 사고 · 테러 · 여객선 · 여객기 · 여객열차 · 대형승합차 사고", fs=26, color="muted", lh=1.55, step=5, anim="fade"))
light("alert", "3분", "1부 체계 · 상황전파 기준", "이 중 하나면, 다수사상재난으로 전파합니다", e,
      "[시간] 3분 · 클릭 6번\n\"구급상황관리센터가 다수사상재난으로 전파하는 기준입니다. 지휘관이 외울 것은 숫자 두 개, 10명과 5명입니다.\" (클릭마다 한 칸) \"마지막 칸이 중요합니다. 기준에 못 미쳐도 현장지휘관이 필요하다고 판단하면 전파할 수 있습니다.\"\n[출처] " + SRC + " Ⅲ-2 재난 대응 단계 '다수사상재난 발생 상황 전파' 기준, p.26~27",
      badge="매뉴얼 p.26~27", tip="전파는 상황실이 하지만, 판단 근거는 현장 무전에서 나옵니다.")

# 흐름 5단계
flow = [("사고 · 접수", "119종합상황실 · 구급상황관리센터", "출동 · 신속대응반/DMAT 요청<br>상황 모니터링"),
        ("선착대 도착", "임시의료소 (소방)", "임시의료소 설치<br>예상 사상자 파악<br>1단계 분류 M-MASS"),
        ("후착대 도착", "임시의료소 확대", "분류반 2단계 START<br>응급처치반 · 이송반"),
        ("보건소 · DMAT", "현장응급의료소", "지휘권 이양<br>병원 선정 · 등록 · 이송<br>이송 현황 확인"),
        ("재난 종료", "통제단장 / 현장응급의료소장", "추가 환자 없음<br>사상자 현황 최종 확인")]
e = []
for i, (t, who, d) in enumerate(flow):
    x = 128 + i * 336; st = i + 1
    hi = ACC if i in (1, 2) else ("#3B5378" if i == 3 else "#5C6B80")
    e += [S(x, 300, 310, 90, hi, t, fs=30, radius=14, weight=700, step=st, anim="left"),
          T(x, 404, 310, 80, who, fs=24, color="accent", weight=700, lh=1.35, align="center", step=st, anim="left"),
          S(x, 490, 310, 230, "card", shape="card", radius=14, step=st, anim="left"),
          T(x + 22, 512, 266, 200, d, fs=26, color="fg", lh=1.55, step=st, anim="left")]
    if i < 4:
        e.append(L(x + 312, 345, 22, 0, stroke="#7F8DA3", sw=4, step=st, anim="fade"))
for x in e:
    if x.get("shape") == "card": x["fill"] = "card"
e.append(S(128 + 336, 750, 646, 44, "none", "← 소방이 운영 (임시의료소) →", fs=24, color=ACC, radius=8, stroke=ACC, sw=2, weight=700, step=5, anim="fade"))
light("flow", "4분", "1부 체계 · 기본 체계도", "의료소는 한 번 바뀝니다 — 임시의료소에서 현장응급의료소로", e,
      "[시간] 4분 · 클릭 6번\n(클릭마다 한 단계) \"상황실이 접수하면서 신속대응반과 DMAT를 요청합니다. 선착대가 임시의료소를 세우고 M-MASS로 1차 분류합니다. 후착대가 오면 START로 다시 분류하고 응급처치반 · 이송반이 붙습니다. 보건소 · DMAT가 오면 현장응급의료소로 바뀌고 지휘권이 넘어갑니다. 끝은 '사상자 현황 최종 확인'입니다.\"\n\"강조하고 싶은 것은 처음과 끝입니다. 처음엔 '예상 사상자 수 파악', 끝은 '사상자 현황 최종 확인'. 숫자로 시작해서 숫자로 끝납니다.\"\n[출처] " + SRC + " Ⅰ-3 다수사상자 119구급대응 기본 체계도, p.7",
      badge="매뉴얼 p.7", tip="지휘권은 넘어가도, 분류표와 숫자는 처음부터 끝까지 이어집니다.", tfs=50)

# 비교표
rows = [["구분", "임시의료소", "현장응급의료소"],
        ["운영", "선착구급대 · 구급지휘팀 (소방)", "보건소장 + 신속대응반 · DMAT · 소방"],
        ["기준 매뉴얼", "119구급대응 표준매뉴얼 (소방청)", "재난응급의료 비상대응매뉴얼 (복지부)"],
        ["운영 원칙", "C-M-S-C-R-A-P-T", "C-S-C-A-P-T-T-T"],
        ["분류법", "M-MASS · START", "SALT · START"],
        ["사망 분류", "의료지도에 따른 사망 분류", "현장 의사가 분류"],
        ["조직", "분류반 · 응급처치반 · 이송반", "+ 운영지원반"],
        ["임시영안소", "지연구역 또는 간이 영안소", "폐쇄형 (출입 담당 · 통제선)"]]
e = [dict(id=nid(), type="table", x=128, y=290, w=1664, h=580, rows=rows, head=True, stripe=True, fs=26, anim="fade")]
light("change", "4분", "1부 체계 · 무엇이 바뀌는가", "임시의료소 → 현장응급의료소, 일곱 가지가 바뀝니다", e,
      "[시간] 4분\n\"현장응급의료소로 바뀌면 운영 주체 · 매뉴얼 · 분류법 · 사망 분류 주체가 모두 바뀝니다. 소방 대원은 현장응급의료소장의 지시를 받아 분류 · 처치 · 이송 · 운영지원 · 임시영안소 등의 역할을 계속합니다.\"\n\"XVR에서 보건소 · DMAT가 '도착'하는 시점이 주어지면, 그때가 인계 시점입니다.\"\n[출처] " + SRC + " Ⅵ-3 현장응급의료소 주요변환 사항, p.65 / Ⅵ-1 소방 역할, p.62\n[참고] C-S-C-A-P-T-T-T는 재난응급의료 비상대응매뉴얼(보건복지부) 준용",
      badge="매뉴얼 p.65", tip="소방은 빠지지 않습니다 — 현장응급의료소장의 지시를 받아 계속 활동합니다.", tfs=50)

# 지휘권 · 인계
e = [S(128, 290, 800, 580, "card", shape="card", radius=18, anim="rise"),
     T(164, 316, 740, 50, "임시의료소장이 될 수 있는 사람", fs=32, color="accent", weight=700, anim="rise"),
     T(164, 380, 740, 330, "① 선착대 선임구급대원 (간호사 · 1급 응급구조사)<br>② 구급지휘팀장<br>③ 구급팀장 또는 구급대장<br>④ 긴급구조통제단장이 지정한 자", fs=28, color="fg", lh=1.75, anim="rise"),
     T(164, 720, 740, 130, "선착대와 구급지휘팀이 함께 도착하면<br>" + sp("구급지휘팀이 임시의료소장", ACC), fs=27, color="fg", lh=1.55, anim="rise")]
steps = [("현장응급의료소장 도착", "관할 보건소장 (도착 전엔 자격자가 대행)"),
         ("인계인수서 작성 · 현장상황 설명", "물자 · 인력 · 구급차 · 사상자 현황"),
         ("인계 후 통제단장에게 보고", "현장응급의료소장은 통제단장의 지휘를 받음")]
for i, (t, d) in enumerate(steps):
    y = 290 + i * 200
    e += [S(980, y, 812, 170, NAVY if i == 1 else "#3B5378", "", radius=16, step=i + 1, anim="left"),
          T(1012, y + 22, 760, 50, "%d　%s" % (i + 1, t), fs=30, color="#FFFFFF", weight=700, step=i + 1, anim="left"),
          T(1012, y + 84, 760, 70, d, fs=26, color="#DCE4F0", step=i + 1, anim="left")]
light("handover", "3분", "1부 체계 · 지휘권과 인계", "임시의료소장은 누구이고, 언제 넘깁니까", e,
      "[시간] 3분 · 클릭 4번\n\"임시의료소장은 네 부류입니다. 선착대와 구급지휘팀이 동시에 도착하면 구급지휘팀이 맡습니다.\" (클릭 3번) \"보건소장이 도착하면 인계인수서를 써서 넘기고, 넘긴 뒤 통제단장에게 보고합니다.\" (클릭) 아래 띠.\n[출처] " + SRC + " Ⅴ-2 임시의료소장 자격요건 · 임무, p.48 / Ⅱ-3 기본임무(구급지휘팀), p.18 / Ⅵ-2 현장응급의료소장, p.63 / 부록 현장 구급인계인수서, p.109",
      badge="매뉴얼 p.48 · 63", tip="인계인수서의 숫자 = 그 시각까지의 사상자 현황. 넘기는 순간 숫자가 끊기면 안 됩니다.")

# ───────────────────────── 2부 입장별 임무 (20분)
CH2_BG = {"src": "media/mci-ch2-radio.jpg", "shade": "5,12,24", "dim": 0.06, "motion": "zoom-in", "speed": 0.8, "amt": 0.4, "px": 0, "py": 40, "fx": [
    {"t": "rain", "a": 0.6},
    {"t": "beacon", "x": 30.4, "y": 34, "r": 1.6, "c": "blue", "d": 0, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 31.6, "y": 34, "r": 1.6, "c": "red", "d": 0.35, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 33.6, "y": 31.8, "r": 1.8, "c": "red", "d": 0.15, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 35.6, "y": 31.8, "r": 1.8, "c": "red", "d": 0.5, "a": 0.95, "s": 0.8},
    {"t": "glow", "x": 34, "y": 37, "r": 6, "c": "white", "a": 0.5, "s": 0.9},
    {"t": "glow", "x": 33, "y": 52, "r": 5, "c": "red", "a": 0.35, "s": 1.1},
    {"t": "glow", "x": 31, "y": 48, "r": 4, "c": "blue", "a": 0.35, "s": 1.3},
    {"t": "glow", "x": 63, "y": 31, "r": 6, "c": "amber", "a": 0.5, "s": 0.6},
    {"t": "smoke", "x": 55, "y": 20, "r": 12, "c": "smoke", "a": 0.5, "s": 0.8, "d": 0},
    {"t": "smoke", "x": 58, "y": 12, "r": 16, "c": "smoke", "a": 0.4, "s": 0.7, "d": 4},
    {"t": "beacon", "x": 96, "y": 2, "r": 4, "c": "red", "d": 0, "a": 1, "s": 0.7},
    {"t": "glow", "x": 92, "y": 20, "r": 8, "c": "red", "a": 0.4, "s": 0.7},
    {"t": "beacon", "x": 85.4, "y": 31.5, "r": 0.9, "c": "red", "d": 0, "a": 0.95, "s": 0.5},
    {"t": "ring", "x": 85.4, "y": 33, "r": 3, "c": "white", "d": 0.5, "a": 0.55},
    {"t": "sweep", "c": "white", "a": 0.3, "d": 1.3},
]}
dark_section("ch2", "02", "PART 2 · 입장별 임무", "첫 5분,<br>무엇을 말하는가",
             "선착대장 · 지휘대장 · 전문지휘관<br>같은 현장, 다른 질문", "media/mci-ch2-radio.jpg",
             "[시간] 1분\n\"2부는 입장별 임무입니다. 먼저 선착대가 첫 5분에 할 일을 여덟 글자로 정리하고, 입장별로 무엇을 묻는지 보겠습니다.\"\n[그림] 사용자가 ChatGPT로 만든 그림(mci-ch2-radio) — 비 오는 밤 도로, 옆으로 넘어진 버스와 흩어진 승객, 구급대원 2명이 장비를 들고 달려가고, 선착대장이 소방차 옆에서 현장을 가리키며 첫 무전을 하는 순간. 모션: 굵은 비 · 멀리서 다가오는 구급차 경광등과 전조등 · 젖은 노면 반사 · 버스 김과 실내등 · 소방차 경광등 · 무전기 송신등과 전파 고리 · 스치는 빛", "2부 입장별 임무", tsize=72, x=96, tw=520, sw=520, bgv=CH2_BG)

cr = [("C", "지휘", "Command & Control", "구급 지휘권 선언 · 출동대 파악"),
      ("M", "사전 임무", "Mission", "도착 전 개인 · 구급대별 임무부여"),
      ("S", "안전", "Safety", "위험요소 제거 전 구급활동 금지"),
      ("C", "통신", "Communication", "상황실 · 통제단 통신망 확보"),
      ("R", "상황보고", "Report", "위치 · 유형 · 예상 사상자 · 위험요소"),
      ("A", "지원요청", "Additional request", "구급대 · 신속대응반 · DMAT · 경찰"),
      ("P", "장소", "Place", "환자집결지 · 임시의료소 · 구급차 집결지"),
      ("T", "분류", "Triage", "긴급 · 응급 · 비응급 · 사망")]
e = []
for i, (k, t, en, d) in enumerate(cr):
    x = 128 + (i % 4) * 422; y = 296 + (i // 4) * 290; st = 1 if i < 2 else (2 if i < 4 else 3)
    pre = i < 2
    e += [S(x, y, 400, 270, NAVY if pre else "card", shape="round" if pre else "card", radius=18, step=st, anim="pop", delay=(i % 4) * 0.08),
          T(x + 28, y + 20, 100, 90, k, fs=80, color=DK if pre else "accent", weight=700, font="mono", lh=1, step=st, anim="pop", delay=(i % 4) * 0.08),
          T(x + 130, y + 30, 250, 44, t, fs=32, color="#FFFFFF" if pre else "title", weight=700, step=st, anim="pop", delay=(i % 4) * 0.08),
          T(x + 130, y + 74, 250, 36, en, fs=24, color="#C9D3E3" if pre else "muted", step=st, anim="pop", delay=(i % 4) * 0.08),
          T(x + 28, y + 136, 350, 120, d, fs=27, color="#FFFFFF" if pre else "fg", lh=1.5, step=st, anim="pop", delay=(i % 4) * 0.08)]
for x in e:
    if x.get("shape") == "card": x["fill"] = "card"
e.append(T(1300, 248, 492, 40, sp("■", NAVY) + " 도착 전　" + sp("□", ACC) + " 도착 후", fs=24, color="muted", align="right", anim="fade"))
light("cmscrapt", "5분", "2부 입장별 임무 · 선착대 대응 8글자", "선착대 대응 철자 — C · M · S · C · R · A · P · T", e,
      "[시간] 5분 · 클릭 4번\n(클릭) \"C와 M은 도착 전입니다. 차 안에서 구급 지휘권을 선언하고, 누가 의료소를 세우고 누가 분류할지 정합니다.\" (클릭) \"도착하면 S 안전, C 통신. 위험요소가 제거되기 전에는 구급활동을 하지 않습니다. 보호장구가 없어도 같은 기준입니다.\" (클릭) \"R 상황보고, A 지원요청, P 장소, T 분류.\" (클릭) 아래 띠.\n\"구급대 간 임무: 선착 1대면 1개반(분류 · 응급처치 통합), 2대면 2개반, 3대면 3개반입니다.\"\n[출처] " + SRC + " Ⅳ-1 선착대 세부임무 및 역할 '선착대 대응 철자 CMS-CRAPT', p.38~41",
      badge="매뉴얼 p.38~41", tip="XVR에서도 순서는 같습니다 — 지휘권 선언 무전이 첫 행동입니다.", tfs=50)

# 무전 문구
radio = [("C · 지휘권 선언", "“상황실 · 지휘 · 전 구급대! ○○사고 현장 선착구급대 ○○○입니다. 현장의 사상자 처치와 구급대는 제가 지휘 · 통제합니다. 모든 구급대는 현 위치와 도착 소요시간을 무전 바랍니다.”", "매뉴얼 예시"),
         ("R · 상황보고", "“현재 위치 ○○IC 200m 지나 ○○도로상, 차 대 차 교통사고 차량 5대 추정, " + sp("보이는 사상자 10명", RED) + ", 교통 통제 안 돼 2차 사고 위험, 차량 발화 위험 확인 중.”", "매뉴얼 예시"),
         ("P · 장소 전파", "“임시의료소는 ○○ 앞 주차장, 구급차 집결지는 ○○ 진입로. 후착 구급대는 집결지에서 대기 후 지시 받기 바람.”", "강사 예시")]
e = []
for i, (k, t, src) in enumerate(radio):
    y = 290 + i * 196
    e += [S(128, y, 1664, 176, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(128, y, 10, 176, ACC, shape="rect", radius=0, step=i + 1, anim="rise"),
          T(166, y + 20, 360, 44, k, fs=30, color="accent", weight=700, step=i + 1, anim="rise"),
          S(1792 - 200, y + 22, 176, 40, "#E9EEF5", src, fs=24, color=ACC, radius=20, weight=700, step=i + 1, anim="rise"),
          T(166, y + 70, 1590, 100, t, fs=27, color="fg", lh=1.5, step=i + 1, anim="rise")]
light("radio", "3분", "2부 입장별 임무 · 무전 문구", "무전은 이렇게 — 그대로 읽으면 됩니다", e,
      "[시간] 3분 · 클릭 4번\n교육생 한 명에게 ①을 소리 내어 읽게 합니다. \"이 무전 하나로 현장의 구급대가 누구 지휘를 받는지 정해집니다.\" (클릭) \"상황보고는 네 가지 — 위치, 유형, 예상 사상자, 위험요소. '보이는 사상자 10명'처럼 추정치라는 것을 말에 담습니다.\" (클릭) \"③은 강사 예시입니다. 장소는 반드시 상황실 · 활동 대원 · 동원 자원 모두에게 전파합니다.\"\n[출처] " + SRC + " Ⅳ-1 선착대 세부임무, 무전 예시 p.39~40(①②, 문장 일부 다듬음) / ③은 p.41 'P 장소 선정 및 전파' 내용을 바탕으로 한 강사 예시",
      tip="숫자에는 ‘보이는’ · ‘추정’을 붙입니다 — 추정치와 확인치를 구분해 말합니다.")

# 운영 단계
stg = [("1단계", "선착 구급차 1대", "임시의료소 설치<br>1개반 통합 운영<br>(분류 · 응급처치반)", "사상자 규모와 상관없이 진행"),
       ("2단계", "선착 2대 또는 후착 도착", "2개반 운영<br>(분류 · 응급처치반 / 이송반)<br>사망자 분류 (의료지도)", "긴급환자 우선 이송<br>긴급 대비 구급차 1대 대기"),
       ("3단계", "선착 3대 또는 후착 도착", "3개반 운영<br>(분류반 · 응급처치반 · 이송반)<br>임시영안소 · 사망자 관리", "현장응급의료소 운영 준비")]
e = []
for i, (k, who, d, note) in enumerate(stg):
    x = 128 + i * 563; y = 420 - i * 60
    e += [S(x, y, 538, 820 - y + 40, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, y, 538, 80, [ "#5C6B80", "#3B5378", NAVY][i], k + "　" + who, fs=27, radius=18, weight=700, step=i + 1, anim="rise"),
          T(x + 30, y + 100, 480, 160, d, fs=27, color="fg", lh=1.5, step=i + 1, anim="rise"),
          T(x + 30, y + 270, 480, 100, note, fs=24, color="accent", weight=700, lh=1.45, step=i + 1, anim="rise")]
e.append(T(128, 300, 1000, 80, sp("선착구급대 이탈 방지", ACC) + " — 이송할 때도 현장엔 1명 이상 남깁니다.", fs=27, color="fg", lh=1.5, step=4, anim="fade"))
light("stage", "3분", "2부 입장별 임무 · 임시의료소 운영 단계", "구급차가 몇 대 왔느냐에 따라 의료소 모양이 바뀝니다", e,
      "[시간] 3분 · 클릭 5번\n(클릭마다 한 단계) \"1단계는 사상자 규모와 상관없이, 선착 구급차 한 대로도 임시의료소를 세웁니다. 2단계에서 이송반이 생기고 긴급환자부터 보냅니다. 3단계에서 3개반이 다 갖춰지고 임시영안소를 세우며, 현장응급의료소로 넘길 준비를 합니다.\" (클릭) \"선착구급대는 의료소의 중추입니다. 후착대가 곧 오면 2인으로 긴급환자를 이송할 수 있지만, 현장에는 반드시 1명 이상 남습니다.\"\n[출처] " + SRC + " Ⅴ-3 임시의료소 운영 단계, p.54 / Ⅳ-1 선착구급대 이탈방지, p.42",
      badge="매뉴얼 p.54", tip="지휘관은 ‘구급차가 몇 대 왔는가’로 의료소 단계를 읽습니다.", tfs=50)

# 입장별 3칸
roles = [("선착대장", "선착구급대 · 초기 임시의료소장",
          "· 구급 지휘권 선언<br>· 예상 사상자 · 위험요소 보고<br>· 환자집결지 · 의료소 선정 · 전파<br>· 1차 분류 · 후착대 임무부여",
          "몇 명이 보이고,<br>어디에 모으는가?"),
         ("지휘대장", "현장지휘팀 (통제단장 도착 전)",
          "· 현장상황을 통제단장에게 보고<br>· 사상자 현황 관리<br>· 접근 통제 · 교통정리 · 가림막<br>· 통제단장 권한 일부 또는 전부 행사",
          "의료소가 섰는가,<br>숫자는 누가 모으는가?"),
         ("전문지휘관", "통제단장 · 응급의료반장",
          "· 현장지휘소 · 현장응급의료소장 확인<br>· 의료소 ↔ 지휘소 연락관 지정<br>· 이송현황 파악 · 물품 · 인력 지원<br>· 언론브리핑 · 활동 종료 선언",
          "숫자가 한 곳으로 모여<br>밖으로 정확히 나가는가?")]
e = []
for i, (t, who, d, q) in enumerate(roles):
    x = 128 + i * 563
    e += [S(x, 290, 538, 580, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, 290, 538, 8, ACC, radius=4, step=i + 1, anim="rise"),
          T(x + 30, 316, 480, 56, t, fs=40, color="title", weight=700, step=i + 1, anim="rise"),
          T(x + 30, 374, 480, 40, who, fs=24, color="accent", weight=700, step=i + 1, anim="rise"),
          T(x + 30, 430, 490, 250, d, fs=25, color="fg", lh=1.6, step=i + 1, anim="rise"),
          S(x + 20, 712, 498, 140, NAVY, '<span style="color:%s">핵심 질문</span><br>%s' % (DK, q), fs=27, radius=14, weight=600, step=i + 1, anim="rise")]
light("roles", "4분", "2부 입장별 임무 · 입장별 비교", "같은 현장, 입장마다 묻는 것이 다릅니다", e,
      "[시간] 4분 · 클릭 3번\n(클릭) \"선착대장은 몇 명이 보이고 어디에 모으는지를 묻습니다.\" (클릭) \"통제단장이 오기 전 현장지휘팀은 의료소가 섰는지, 숫자를 누가 모으는지를 확인합니다.\" (클릭) \"통제단장과 응급의료반장은 숫자가 지휘소로 모이고 언론 · 상급기관에 정확히 나가는지를 봅니다. 응급의료반장은 다수사상자관리시스템도 관리합니다.\"\n질문: \"XVR에서 여러분은 보통 어느 칸입니까?\"\n[구분] 세 입장을 매뉴얼 역할에 맞춘 것은 강사 판단 — 선착대장 = 선착구급대 · 임시의료소장, 지휘대장 = 현장지휘팀(통제단장 도착 전), 전문지휘관 = 긴급구조통제단장 · 응급의료반장. 학교의 자격인증 과정 등급 명칭과 다르면 수정\n[출처] " + SRC + " Ⅱ-3 기본임무 및 역할, p.18~19 / Ⅳ-1, p.38")

# 장소 선정 도식
e = [S(128, 300, 330, 230, "#FFF1F0", "", radius=16, stroke=RED, sw=3, dash=True, anim="fade"),
     T(148, 316, 290, 40, "사고현장", fs=30, color=RED, weight=700, align="center", anim="fade"),
     T(148, 366, 290, 150, "구조 · 진압대원<br>1차 분류 (M-MASS)<br>1차 통제선 안", fs=24, color="fg", lh=1.45, align="center", anim="fade"),
     L(462, 415, 60, 0, stroke=ACC, sw=5, step=1, anim="fade"),
     S(526, 330, 220, 170, "#E9EEF5", "환자<br>집결지", fs=30, color=NAVY, radius=16, weight=700, step=1, anim="pop"),
     L(750, 415, 60, 0, stroke=ACC, sw=5, step=2, anim="fade"),
     S(814, 300, 430, 300, NAVY, "", radius=18, step=2, anim="pop"),
     T(834, 312, 390, 44, "임시의료소", fs=30, color="#FFFFFF", weight=700, align="center", step=2, anim="pop"),
     S(840, 370, 120, 210, RED, "분류<br>반", fs=26, radius=12, weight=700, step=2, anim="pop"),
     S(970, 370, 120, 210, "#3B5378", "응급<br>처치<br>반", fs=26, radius=12, weight=700, step=2, anim="pop"),
     S(1100, 370, 120, 210, GRN, "이송<br>반", fs=26, radius=12, weight=700, step=2, anim="pop"),
     L(1248, 450, 60, 0, stroke=ACC, sw=5, step=3, anim="fade"),
     S(1312, 380, 200, 140, "#E9EEF5", "구급차<br>집결지 →", fs=27, color=NAVY, radius=16, weight=700, step=3, anim="pop"),
     S(814, 640, 205, 110, GRN, "비응급<br>대기구역", fs=25, radius=14, weight=700, step=3, anim="pop", alpha=0.9),
     S(1039, 640, 205, 110, BLK, "임시영안소<br>(별도)", fs=25, radius=14, weight=700, step=3, anim="pop"),
     T(128, 560, 640, 200, sp("환자 동선 → (파랑)", ACC) + "과<br>구급차 동선이 엇갈리지 않게,<br>한 방향으로 흐르게 합니다.", fs=27, color="fg", lh=1.5, step=3, anim="fade"),
     T(128, 780, 1100, 40, "※ 매뉴얼 모식도를 바탕으로 다시 그린 개념도", fs=24, color="muted", step=3, anim="fade")]
chk = ["1차 통제선 밖, 안전 확보된 곳", "현장이 한눈에, 출입이 쉬운 곳", "환자 동선 ≠ 구급차 동선", "건물 > 천막 > 노천", "사망자 구역 별도 · 풍향 · 날씨"]
e.append(S(1540, 290, 252, 590, "card", shape="card", radius=16, step=4, anim="left"))
e.append(T(1560, 304, 216, 44, "체크 5", fs=28, color="accent", weight=700, step=4, anim="left"))
for i, c in enumerate(chk):
    e.append(T(1560, 356 + i * 104, 220, 100, "✓ " + c, fs=24, color="fg", lh=1.35, step=4, anim="left"))
light("place", "4분", "2부 입장별 임무 · P 장소 선정", "장소 하나가 한 시간을 좌우합니다", e,
      "[시간] 4분 · 클릭 5번\n(클릭) \"구조된 환자는 환자집결지로 모입니다. 진압 · 구조대원이 거동 · 반응 · 호흡을 보고 1차 분류합니다.\" (클릭) \"임시의료소는 분류반 → 응급처치반 → 이송반 순으로 흐릅니다.\" (클릭) \"구급차 집결지는 나가는 쪽에, 비응급 대기구역과 임시영안소는 따로 둡니다.\" (클릭) 체크 5개.\n\"고속도로처럼 길게 퍼진 현장(영종대교 1.2km)은 의료소를 여러 곳 둘 수 있습니다.\"\n[출처] " + SRC + " Ⅳ-1 'P 장소 선정', p.41 / Ⅴ-1 임시의료소 설치장소, p.47 / Ⅴ-3 운영 예시(광범위 산발형), p.56\n[그림] 도식은 매뉴얼 모식도(p.49)를 바탕으로 강사가 다시 그림",
      tip="XVR에서 의료소를 찍을 때, 구급차가 돌아 나가는 길까지 함께 그립니다.")

# ───────────────────────── 3부 분류와 집계 (20분)
# 3부 표지: 2장 그림(분류 방수포)을 다시 씀 — 네 방수포에 고리가 차례로 퍼짐 = "하나씩 센다"
CH3_BG = dict(ASK_BG, dim=0.14, motion="zoom-out", speed=0.8, amt=0.5,
              fx=[f for f in ASK_BG["fx"] if f["t"] != "ring"] + [
                  {"t": "ring", "x": 46.6, "y": 53, "r": 12, "c": "red", "a": 0.95, "s": 0.9, "d": 0.6},
                  {"t": "ring", "x": 62, "y": 53, "r": 12, "c": "amber", "a": 0.95, "s": 0.9, "d": 1.4},
                  {"t": "ring", "x": 76, "y": 52, "r": 12, "c": "green", "a": 0.95, "s": 0.9, "d": 2.2},
                  {"t": "ring", "x": 91.5, "y": 55, "r": 12, "c": "white", "a": 0.6, "s": 0.9, "d": 3.0},
                  {"t": "glow", "x": 62, "y": 53, "r": 9, "c": "amber", "a": 0.3, "s": 0.8},
                  {"t": "glow", "x": 76, "y": 52, "r": 9, "c": "green", "a": 0.3, "s": 0.8}])
dark_section("ch3", "03", "PART 3 · 분류와 집계", "중상 몇,<br>경상 몇",
             "분류 색은 넷, 보고 칸은 둘.<br>긴급 · 응급은 중상,<br>비응급은 경상.", "media/mci-ask-triage-b.jpg",
             "[시간] 1분\n\"오늘의 중심, 3부입니다. 분류가 되어야 셀 수 있고, 셀 수 있어야 보고할 수 있습니다.\"\n[그림] 2장 그림(mci-ask-triage-b)을 다시 씀. 모션: 네 방수포(빨강 → 노랑 → 초록 → 검정)에 고리가 차례로 퍼짐 — '하나씩 센다' · 비 · 경광등 · 노면 반사", "3부 분류와 집계",
             x=96, tw=600, sw=620, bgv=CH3_BG)

cmp = [("1단계", "M-MASS", "분류 중점 · 선착대", RED,
        "· 사고 초기 소방력이 부족할 때<br>· 구조 · 진압대원도 사용<br>· 걸으면 → 비응급<br>· 못 걸어도 반응 있으면 → 응급<br>· 거동 불가 → 긴급 (지연은 호흡 유무로 감별)<br>· 빠르지만 정확도 낮음 → 재분류 필요"),
       ("2단계", "START", "이송 중점 · 후착대 (임시의료소 설치 후)", ACC,
        "· 걸으면 → 비응급 (나중에 다시 평가)<br>· R 호흡 · P 맥박 · M 의식 하나라도 이상 → 긴급<br>· 셋 다 정상 → 응급<br>· 호흡 없음 → 기도 확보 → 호흡 있으면 긴급, 없으면 지연<br>· 중증도 분류표 · e-triage로 표시")]
e = []
for i, (k, t, who, c, d) in enumerate(cmp):
    x = 128 + i * 844
    e += [S(x, 290, 820, 580, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, 290, 820, 8, c, radius=4, step=i + 1, anim="rise"),
          T(x + 32, 318, 760, 60, sp(k, c) + "　" + t, fs=44, color="title", weight=700, step=i + 1, anim="rise"),
          T(x + 32, 384, 760, 40, who, fs=26, color="muted", weight=600, step=i + 1, anim="rise"),
          T(x + 32, 446, 770, 410, d, fs=30, color="fg", lh=1.7, step=i + 1, anim="rise")]
light("mass-start", "3분", "3부 분류와 집계 · 분류법", "1단계는 빠르게(M-MASS), 2단계는 정확하게(START)", e,
      "[시간] 3분 · 클릭 3번\n(클릭) \"M-MASS는 의학 지식 없이도 쓸 수 있어 구조 · 진압대원도 씁니다. 대신 정확도가 낮아 다시 분류해야 합니다.\" (클릭) \"START는 걷는지 보고, 못 걸으면 호흡 · 맥박 · 의식 세 가지를 봅니다. 하나라도 이상하면 긴급입니다. 그래서 긴급이 많이 나올 수 있습니다.\" (클릭) 아래 띠.\n[확인 필요] 매뉴얼 본문에는 START의 호흡수 · 맥박 등 숫자 기준이 적혀 있지 않음 — 수치는 구급 지침에서 확인 후 설명\n[출처] " + SRC + " Ⅳ-1 'MASS분류법과 START분류법 비교', p.42 / 부록1 중증도 분류법, p.97",
      badge="매뉴얼 p.42 · 97", tip="이송 전 모든 사상자는 분류표가 있어야 합니다 — 분류표가 곧 집계의 원장입니다.", tfs=50)

# M-MASS 판단 흐름 (START 장과 같은 모양)
def mbox(x, y, w, h, html, fill, color="#FFFFFF", st=0, fs=27):
    return S(x, y, w, h, fill, html, fs=fs, color=color, radius=14, weight=700, step=st, anim="pop")
e = [mbox(128, 300, 380, 110, "움직일 수 있나?<br><span style=\"font-size:24px;font-weight:500\">(거동 가능)</span>", "#E9EEF5", NAVY, 1, 27),
     L(512, 355, 90, 0, stroke=GRN, sw=4, step=1, anim="fade"), T(520, 300, 90, 40, "예", fs=24, color=GRN, weight=700, step=1, anim="fade"),
     mbox(606, 300, 300, 110, "비응급", GRN, "#FFFFFF", 1, 34),
     L(318, 414, 0, 70, stroke="#7F8DA3", sw=4, step=2, anim="fade"), T(330, 424, 120, 40, "아니오", fs=24, color="muted", weight=700, step=2, anim="fade"),
     mbox(128, 490, 380, 110, "반응이 있나?", "#E9EEF5", NAVY, 2),
     L(512, 545, 90, 0, stroke="#B08900", sw=4, step=2, anim="fade"), T(520, 490, 90, 40, "예", fs=24, color="#8A6D00", weight=700, step=2, anim="fade"),
     mbox(606, 490, 300, 110, "응급", YEL, BLK, 2, 34),
     L(318, 604, 0, 70, stroke="#7F8DA3", sw=4, step=3, anim="fade"), T(330, 614, 120, 40, "아니오", fs=24, color="muted", weight=700, step=3, anim="fade"),
     mbox(128, 680, 380, 130, "긴급 묶음<br><span style=\"font-size:24px;font-weight:500\">→ 숨을 쉬나?</span>", RED, "#FFFFFF", 3, 30),
     L(512, 720, 90, 0, stroke=RED, sw=4, step=3, anim="fade"), T(520, 668, 90, 40, "예", fs=24, color=RED, weight=700, step=3, anim="fade"),
     mbox(606, 690, 300, 60, "긴급", RED, "#FFFFFF", 3, 30),
     L(512, 800, 90, 0, stroke=BLK, sw=4, step=3, anim="fade"), T(510, 806, 100, 40, "아니오", fs=24, color="muted", weight=700, step=3, anim="fade"),
     mbox(606, 770, 300, 60, "지연 (BLACK)", BLK, "#FFFFFF", 3, 28),
     S(960, 300, 300, 530, "#FFF1F0", "", radius=16, stroke=RED, sw=2, dash=True, step=3, anim="fade"),
     T(980, 320, 260, 490, sp("보는 것은 셋", RED) + "<br><br>① 거동<br>② 반응<br>③ 호흡<br><br>의학 지식 없이<br>구조 · 진압대원도<br>할 수 있습니다", fs=26, color="fg", lh=1.5, step=3, anim="fade"),
     S(1310, 300, 482, 560, "card", shape="card", radius=16, step=4, anim="left"),
     T(1340, 320, 430, 520, sp("선착대장이 챙길 것", ACC) + "<br><br>· 구조 · 진압대원이 거동 · 반응 · 호흡 유무를 구급대원에게 알려 주는가<br>· 띠 · 스티커로 표시했는가<br>· 이 숫자는 임시 — START로 다시 분류", fs=27, color="fg", lh=1.55, step=4, anim="left")]
light("mmass", "2분", "3부 분류와 집계 · M-MASS 흐름", "M-MASS는 세 가지만 봅니다", e,
      "[시간] 2분 · 클릭 5번\n(클릭) \"움직일 수 있으면 비응급입니다.\" (클릭) \"못 움직여도 반응이 있으면 응급입니다.\" (클릭) \"못 움직이고 반응도 없으면 긴급 묶음입니다. 이 안에 지연(BLACK)이 섞여 있어서, 숨을 쉬는지로 가릅니다.\" (클릭) \"사고 초기, 구급대원이 모자랄 때 구조 · 진압대원이 쓰는 방법입니다. 빠르지만 정확도가 낮아 낮은 단계로 분류될 수 있습니다. 그래서 다음 장의 START로 다시 분류합니다.\" (클릭) 아래 띠.\n[출처] " + SRC + " 부록1 '1단계 Modified M.A.S.S(분류중점-선착대)', p.97 / Ⅳ-1 'MASS분류법과 START분류법 비교'(적용 · 장단점 · 띠분류 · 스티커), p.42 / Ⅴ-1 환자집결지 '거동, 반응, 호흡의 유무를 구급대원에게 알려준다(m-MASS)', p.47\n[구분] 판단 순서 · 색은 매뉴얼 부록1 문장을 흐름도로 옮긴 것. 'M-MASS 숫자는 임시, 보고 숫자는 START 재분류 뒤 확정'은 강사 의견(매뉴얼의 '정확도 낮음 - 재분류 필요'에 근거)",
      badge="매뉴얼 p.42 · 97", tip="M-MASS 숫자는 임시 숫자입니다 — START로 다시 분류한 뒤 보고 숫자를 확정합니다.")

# START 판단 흐름
def box(x, y, w, h, html, fill, color="#FFFFFF", st=0, fs=27):
    return S(x, y, w, h, fill, html, fs=fs, color=color, radius=14, weight=700, step=st, anim="pop")
e = [box(128, 300, 380, 110, "걸을 수 있나?", "#E9EEF5", NAVY, 1),
     L(512, 355, 90, 0, stroke=GRN, sw=4, step=1, anim="fade"), T(520, 300, 90, 40, "예", fs=24, color=GRN, weight=700, step=1, anim="fade"),
     box(606, 300, 300, 110, "비응급", GRN, "#FFFFFF", 1, 34),
     L(318, 414, 0, 70, stroke="#7F8DA3", sw=4, step=2, anim="fade"), T(330, 424, 120, 40, "아니오", fs=24, color="muted", weight=700, step=2, anim="fade"),
     box(128, 490, 380, 110, "숨을 쉬나?", "#E9EEF5", NAVY, 2),
     L(512, 545, 90, 0, stroke="#7F8DA3", sw=4, step=2, anim="fade"), T(516, 490, 100, 40, "아니오", fs=24, color="muted", weight=700, step=2, anim="fade"),
     box(606, 490, 300, 110, "기도 확보 후<br>숨을 쉬나?", "#E9EEF5", NAVY, 2, 26),
     L(910, 520, 90, 0, stroke=RED, sw=4, step=2, anim="fade"), T(918, 466, 90, 40, "예", fs=24, color=RED, weight=700, step=2, anim="fade"),
     box(1004, 480, 260, 80, "긴급", RED, "#FFFFFF", 2, 32),
     L(910, 610, 90, 0, stroke=BLK, sw=4, step=2, anim="fade"), T(908, 616, 100, 40, "아니오", fs=24, color="muted", weight=700, step=2, anim="fade"),
     box(1004, 570, 260, 80, "지연 (사망)", BLK, "#FFFFFF", 2, 30),
     L(318, 604, 0, 70, stroke="#7F8DA3", sw=4, step=3, anim="fade"), T(330, 614, 60, 40, "예", fs=24, color="muted", weight=700, step=3, anim="fade"),
     box(128, 680, 380, 130, "R 호흡 · P 맥박<br>M 의식", "#E9EEF5", NAVY, 3),
     L(512, 720, 90, 0, stroke=RED, sw=4, step=3, anim="fade"), T(500, 668, 200, 40, "하나라도 이상", fs=24, color=RED, weight=700, step=3, anim="fade"),
     box(606, 690, 300, 60, "긴급", RED, "#FFFFFF", 3, 30),
     L(512, 800, 90, 0, stroke="#B08900", sw=4, step=3, anim="fade"), T(510, 806, 160, 40, "모두 정상", fs=24, color="#8A6D00", weight=700, step=3, anim="fade"),
     box(606, 770, 300, 60, "응급", YEL, BLK, 3, 30),
     S(1310, 300, 482, 560, "card", shape="card", radius=16, step=4, anim="left"),
     T(1340, 320, 430, 520, sp("지휘관이 볼 것", ACC) + "<br><br>· 분류반이 서 있는가<br>· 분류표가 가슴에 붙어 있는가<br>· 비응급이 따로 모여 있는가<br>· 사망자를 의료지도로 분류했는가", fs=27, color="fg", lh=1.6, step=4, anim="left")]
light("start", "2분", "3부 분류와 집계 · START 흐름", "START는 세 번 묻습니다", e,
      "[시간] 2분 · 클릭 5번\n(클릭) \"걸으면 비응급.\" (클릭) \"숨을 안 쉬면 기도를 열어 봅니다. 쉬면 긴급, 그래도 안 쉬면 지연입니다.\" (클릭) \"숨을 쉬면 호흡 · 맥박 · 의식을 봅니다. 하나라도 이상이면 긴급, 다 정상이면 응급.\" (클릭) \"지휘관은 직접 분류하지 않습니다. 분류가 되고 있는지를 봅니다.\"\n\"사망(심정지) 분류는 의료지도를 받아 심폐소생술 유보 지시를 받은 뒤입니다. 다만 임시의료소장은 상황 · 자원에 따라 심폐소생술 여부를 정할 수 있습니다.\"\n[출처] " + SRC + " 부록1 '2단계 START', p.97 / Ⅴ-3 분류반 사망자 조치, p.51\n[확인 필요] 판단 숫자 기준(호흡수 등)은 매뉴얼에 없음",
      tip="지휘관은 분류하는 사람이 아니라, 분류가 되고 있는지 확인하는 사람입니다.")

# 중상 · 경상 공식
e = [S(128, 300, 300, 160, RED, "긴급", fs=48, radius=18, weight=700, step=1, anim="pop"),
     T(436, 330, 80, 100, "+", fs=80, color="title", weight=700, align="center", step=1, anim="pop"),
     S(524, 300, 300, 160, YEL, "응급", fs=48, color=BLK, radius=18, weight=700, step=1, anim="pop"),
     T(832, 330, 80, 100, "=", fs=80, color="title", weight=700, align="center", step=1, anim="pop"),
     S(920, 300, 400, 160, NAVY, "중상", fs=64, radius=18, weight=700, step=1, anim="zoom"),
     S(524, 500, 300, 160, GRN, "비응급", fs=48, radius=18, weight=700, step=2, anim="pop"),
     T(832, 530, 80, 100, "=", fs=80, color="title", weight=700, align="center", step=2, anim="pop"),
     S(920, 500, 400, 160, "#5C6B80", "경상", fs=64, radius=18, weight=700, step=2, anim="zoom"),
     S(128, 500, 300, 160, BLK, "사망은<br>따로", fs=40, radius=18, weight=700, step=2, anim="pop"),
     S(1380, 300, 412, 360, "card", shape="card", radius=16, step=3, anim="left"),
     T(1408, 320, 360, 330, sp("근거 두 곳", ACC) + "<br>· 구급상황관리센터: 긴급 · 응급은 중상, 비응급은 경상으로 보고<br>· 현장 구급인계인수서 작성법", fs=26, color="fg", lh=1.5, step=3, anim="left"),
     T(128, 700, 1664, 160, "현장 구급대원과 의료진의 중증도 판단은 다를 수 있습니다 → " + sp("의료기관과 교차 확인", ACC) + "한 뒤 확정합니다.", fs=28, color="fg", lh=1.5, step=4, anim="fade")]
light("formula", "3분", "3부 분류와 집계 · 중상과 경상", "보고할 때는 두 칸 — 중상과 경상", e,
      "[시간] 3분 · 클릭 5번\n(클릭) \"긴급 더하기 응급이 중상입니다.\" (클릭) \"비응급이 경상, 사망은 따로 셉니다.\" (클릭) \"매뉴얼 두 곳에 같은 기준이 있습니다.\" (클릭) \"현장 분류와 병원 판단이 다를 수 있으니 병원과 맞춰 봅니다.\" (클릭) 아래 띠.\n[출처] " + SRC + " Ⅲ-2 '사상자 이송현황 파악 및 보고', p.31~32 / 부록3 현장 구급인계인수서 작성법 '사상자 현황 파악은 긴급 · 응급 → 중상, 비응급 → 경상', p.110",
      badge="매뉴얼 p.32 · 110", tip="중상은 ‘긴급 + 응급’입니다. 긴급만 중상으로 말하면 중상이 줄어 보입니다.")

# 9칸 표
rows = [["보고 칸", "무엇을 세는가"],
        ["사망", "사망으로 분류된 인원 (임시영안소 인원 포함)"],
        ["긴급 · 응급", "그 분류로 응급처치 · 이송한 인원 → 합쳐서 중상"],
        ["비응급", "비응급 분류 인원 (자차 이송 포함) → 경상"],
        ["이송", "소방 · 유관기관 차량으로 이송한 총인원 (장례차량 사망자 포함)"],
        ["미이송", "귀가 · 자차 이송 · 현재 이송 대기 중인 인원"],
        ["미확인 구조대상자", "구조 중이거나 고립된 것으로 예상되는 인원 (약 ○명)"],
        ["이송병원", "병원명 · 인원 (다수사상자 관리시스템으로 확인)"],
        ["동원", "구급차 대수 · 인원 (헬기 · 버스 포함)"]]
e = [dict(id=nid(), type="table", x=128, y=284, w=1664, h=590, rows=rows, head=True, stripe=True, fs=26, anim="fade")]
light("ninebox", "3분", "3부 분류와 집계 · 보고 서식", "사상자 현황 보고는 이 칸을 채웁니다", e,
      "[시간] 3분\n\"인계인수서의 '구급대 현장조치사항' 칸입니다. 헷갈리는 것 두 가지: 자차로 간 사람은 '이송'이 아니라 '미이송'입니다. 장례차량으로 옮긴 사망자는 '이송'에 들어갑니다. 미확인 구조대상자는 '약 ○명'으로 따로 적습니다.\"\n[출처] " + SRC + " 부록3 각종 서식 '현장 구급인계인수서' 및 작성법, p.109~110",
      badge="매뉴얼 p.109~110", tip="자차로 간 사람은 ‘미이송’, 장례차량 사망자는 ‘이송’에 들어갑니다.")

# 숫자 맞추기 연습
e = [S(128, 290, 760, 580, "card", shape="card", radius=18, anim="rise"),
     T(160, 312, 700, 44, "확인 식 두 개", fs=32, color="accent", weight=700, anim="rise"),
     T(160, 376, 700, 140, "① 총 사상자 = 사망 + 긴급 + 응급 + 비응급", fs=28, color="fg", weight=600, lh=1.5, anim="rise"),
     T(160, 470, 700, 140, "② 총 사상자 = 이송 + 미이송", fs=28, color="fg", weight=600, lh=1.5, anim="rise"),
     T(160, 560, 700, 280, "두 식이 다르면 → 누락이나 중복이 있습니다.<br>미확인 구조대상자는 총계에 넣지 않고 ‘약 ○명’으로 따로.", fs=26, color="muted", lh=1.55, anim="rise"),
     S(920, 290, 872, 580, NAVY, "", radius=18, step=1, anim="left"),
     T(952, 310, 820, 40, sp("[가상 예시] 14시 20분 기준", DK), fs=26, color="#FFFFFF", step=1, anim="left")]
nums = [("사망", 3, BLK), ("긴급", 6, RED), ("응급", 11, YEL), ("비응급", 27, GRN)]
for i, (k, v, c) in enumerate(nums):
    x = 952 + i * 206
    e += [S(x, 370, 190, 150, c, "", radius=14, step=1, anim="pop", delay=i * 0.1),
          T(x, 380, 190, 40, k, fs=26, color=BLK if c == YEL else "#FFFFFF", weight=700, align="center", step=1, anim="pop", delay=i * 0.1),
          T(x, 420, 190, 90, '<span data-count="%d">%d</span>' % (v, v), fs=64, color=BLK if c == YEL else "#FFFFFF", weight=700, align="center", font="mono", lh=1.2, step=1, anim="pop", delay=i * 0.1)]
e += [T(952, 550, 820, 60, "총 " + sp('<span data-count="47">47</span>명', "#FFFFFF") + "　→　중상 " + sp('<span data-count="17">17</span>', "#FF8787") + " · 경상 " + sp('<span data-count="27">27</span>', "#8CE99A") + " · 사망 3", fs=34, color="#C9D3E3", weight=600, step=2, anim="rise"),
      T(952, 630, 820, 60, "이송 25 + 미이송 22 = 47　" + sp("✓ 맞음", "#8CE99A"), fs=32, color="#C9D3E3", weight=600, step=3, anim="rise"),
      T(952, 710, 820, 150, "“14시 20분 기준, 총 사상자 47명 — 사망 3, 중상 17(긴급 6 · 응급 11), 경상 27. 이송 25, 미이송 22, 미확인 구조대상자 약 5명.”", fs=26, color="#FFFFFF", lh=1.5, step=4, anim="rise")]
light("practice", "4분", "3부 분류와 집계 · 계산 연습", "숫자가 맞는지, 두 식으로 확인합니다", e,
      "[시간] 4분 · 클릭 4번\n\"확인 식 두 개입니다.\" (클릭) \"14시 20분 기준, 사망 3 · 긴급 6 · 응급 11 · 비응급 27. 중상은 몇 명입니까?\" — 답을 듣고 (클릭) \"중상 17, 경상 27, 총 47.\" (클릭) \"이송 25에 미이송 22, 합 47. 맞습니다.\" (클릭) \"무전은 이렇게 합니다.\" 교육생 한 명에게 읽게 합니다.\n[구분] 숫자는 가상 예시. 확인 식 ②는 강사 정리 — 서식 정의상 '이송'(소방 · 유관기관 차량, 장례차량 사망자 포함)과 '미이송'(귀가 · 자차 · 대기)이 분류된 사상자 전원을 나눠 담는다는 전제. 임시영안소에 남은 사망자는 '미이송(대기)'으로 셈\n[검산] 3+6+11+27 = 47, 6+11 = 17, 25+22 = 47\n[출처] " + SRC + " 부록3 현장 구급인계인수서 작성법, p.110",
      tip=None)

# 꼬이는 곳
pit = [("걸어 나간 경상자", "자력 이동 (고양: 100여 명)<br>→ 비응급 대기구역 · 안내문"),
       ("119 외 차량", "자차 · 민간 · 보건소 구급차<br>→ 의료기관에 도착 현황 문의"),
       ("사망 판정 변경", "CPR 중 이송 · 위독 환자<br>→ 병원에 사망 판정 여부 확인"),
       ("신원 미상 · 전원", "소사자 · 병원 간 이송<br>→ 2~3일 뒤까지 현황 갱신")]
e = []
for i, (t, d) in enumerate(pit):
    x = 128 + i * 422
    e += [S(x, 300, 400, 520, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          T(x + 30, 324, 120, 70, "0%d" % (i + 1), fs=56, color="accent", weight=700, font="mono", lh=1, step=i + 1, anim="rise"),
          T(x + 30, 410, 340, 110, t, fs=34, color="title", weight=700, lh=1.25, step=i + 1, anim="rise"),
          T(x + 30, 540, 350, 260, d, fs=26, color="fg", lh=1.55, step=i + 1, anim="rise")]
light("pitfall", "2분", "3부 분류와 집계 · 숫자가 꼬이는 곳", "숫자는 이 네 곳에서 꼬입니다", e,
      "[시간] 2분 · 클릭 5번\n(클릭마다 한 칸) \"걸어 나간 경상자, 119가 아닌 차로 간 환자, 병원에서 사망 판정이 바뀐 환자, 신원 미상 · 전원 환자입니다. 앞의 셋은 현장에서, 마지막은 수습 단계에서 챙깁니다.\" (클릭) 아래 띠.\n[출처] " + SRC + " Ⅷ-1 고양종합터미널, p.85 / Ⅲ-2 사상자 이송현황 파악 및 보고, p.31 / Ⅲ-3 신원미상 환자, p.33 / 부록13 비응급 환자 조치 안내문, p.123",
      tip="숫자 옆엔 언제나 기준 시각 — “14시 20분 기준 47명”.")

# ───────────────────────── 4부 XVR (15분)
dark_section("ch4", "04", "PART 4 · XVR 적용", "가상현장에서<br>먼저 연습합니다",
             "XVR에서 연습할 것은<br>화면 조작이 아니라<br>판단과 무전입니다.", "media/mci-xvr-room.jpg",
             "[시간] 1분\n\"4부는 XVR 훈련에 바로 쓰는 내용입니다. 시스템 조작법은 운영교관이 안내합니다. 오늘은 지휘 판단만 봅니다.\"\n[구분] 강사 의견\n[그림] 사용자가 ChatGPT로 만든 그림(mci-xvr-room) — XVR 훈련실, 대형 화면의 전도 버스 · 분류 방수포, 무전하는 지휘관 · 운영 대원. 모션: 화면 빛 · 화면 속 경광등 · 스치는 빛", "4부 XVR 적용", tsize=76, x=96, tw=560, sw=540, bgv=XVR_BG)

five = [("0~1분", "지휘권 선언 무전", "C — 구급대 현 위치 · 도착 시간 요구"),
        ("1~2분", "첫 상황보고", "R — 위치 · 유형 · 보이는 사상자 · 위험요소"),
        ("2~3분", "지원요청 + 출동 확인", "A — 구급대 · 신속대응반 · DMAT · 경찰"),
        ("3~4분", "장소 지정 · 전파", "P — 환자집결지 · 임시의료소 · 구급차 집결지"),
        ("4~5분", "분류 착수 + 첫 집계", "T — 기준 시각을 붙인 첫 숫자")]
e = []
for i, (tm, t, d) in enumerate(five):
    y = 286 + i * 118
    e += [S(128, y, 180, 100, NAVY, tm, fs=28, radius=14, weight=700, step=i + 1, anim="left"),
          S(320, y, 1472, 100, "card", shape="card", radius=14, step=i + 1, anim="left"),
          T(352, y + 26, 520, 50, t, fs=32, color="title", weight=700, step=i + 1, anim="left"),
          T(880, y + 30, 900, 44, d, fs=27, color="fg", step=i + 1, anim="left")]
light("xvr5", "4분", "4부 XVR 적용 · 첫 5분", "XVR 다수사상자 상황, 첫 5분 체크리스트", e,
      "[시간] 4분 · 클릭 6번\n(클릭마다 한 줄) \"1분 안에 지휘권 선언, 2분 안에 첫 상황보고, 3분 안에 지원요청과 '실제로 출동했는지' 확인, 4분 안에 장소를 화면에 찍고 전파, 5분 안에 분류를 시작하고 첫 숫자를 냅니다.\" (클릭) 아래 띠.\n[구분] 시간 배분은 강사 권장안(매뉴얼에 시간 기준 없음). 순서는 매뉴얼 CMS-CRAPT\n[출처] " + SRC + " Ⅳ-1, p.38~41 / Ⅷ-1 개선사항 '유관기관 요청 후 실제 출동여부 확인', p.85",
      tip="시간은 강사 권장안입니다 — 순서는 지키고, 속도는 현장 규모에 맞춥니다.")

# 상황판
rows = [["기준 시각", "사망", "긴급", "응급", "비응급", "중상", "경상", "이송", "미이송", "미확인"],
        ["14:05 (추정)", "—", "—", "—", "—", "—", "—", "0", "—", "보이는 10"],
        ["14:20", "3", "6", "11", "27", "17", "27", "25", "22", "약 5"],
        ["14:40", "", "", "", "", "", "", "", "", ""]]
e = [dict(id=nid(), type="table", x=128, y=300, w=1664, h=330, rows=rows, head=True, stripe=False, fs=27, anim="fade"),
     T(128, 660, 1664, 200, "· 분류 전 숫자는 " + sp("(추정)", ACC) + "을 붙여 적습니다.<br>· 중상 = 긴급 + 응급, 경상 = 비응급 — 칸을 미리 만들어 두면 계산이 빨라집니다.<br>· 이송반의 분류표 사본 · 다수사상자 관리시스템과 맞춰 봅니다.", fs=27, color="fg", lh=1.6, step=1, anim="fade")]
light("board", "3분", "4부 XVR 적용 · 지휘관 상황판", "지휘관 상황판 — 이 칸만 채우면 보고가 됩니다", e,
      "[시간] 3분 · 클릭 2번\n\"XVR 훈련 때 화이트보드나 종이에 이 표를 먼저 그려 두십시오. 첫 줄은 추정, 둘째 줄부터 분류된 숫자입니다. 갱신할 때마다 줄을 더합니다.\" (클릭) 설명 · (클릭) 아래 띠.\n[구분] 상황판 양식은 강사 제안(매뉴얼 인계인수서 칸을 바탕으로 만든 것). 숫자는 앞 장 가상 예시와 같음\n[출처] " + SRC + " 부록3 현장 구급인계인수서, p.109~110 / 이송반 사상자 현황 관리, p.53",
      tip="같은 표를 의료소 · 지휘소 · 상황실이 같이 보면, 숫자가 하나로 모입니다.")

# 흔한 실수
mis = [("임시의료소를 안 세웠다", "고양종합터미널 (2014)<br>영종대교 (2015)"),
       ("구조된 순서대로 보냈다", "영종대교 — 중증도가 아니라<br>구조 순서로 이송"),
       ("요청만 하고 확인 안 했다", "고양 — DMAT 요청 후<br>출동 여부 미확인"),
       ("가까운 병원으로 몰렸다", "최인근 병원에 중증 집중<br>→ 응급실 과밀, 분산이송")]
e = []
for i, (t, d) in enumerate(mis):
    x = 128 + (i % 2) * 844; y = 290 + (i // 2) * 290
    e += [S(x, y, 820, 270, "card", shape="card", radius=18, step=i + 1, anim="rise"),
          S(x, y, 10, 270, RED, shape="rect", radius=0, step=i + 1, anim="rise"),
          T(x + 40, y + 30, 760, 60, t, fs=38, color="title", weight=700, step=i + 1, anim="rise"),
          T(x + 40, y + 112, 760, 140, d, fs=28, color="fg", lh=1.5, step=i + 1, anim="rise")]
light("mistakes", "4분", "4부 XVR 적용 · 사례에서 반복된 실수", "사례에서 반복된 네 가지 실수", e,
      "[시간] 4분 · 클릭 5번\n(클릭마다 한 칸) 각 실수를 읽고 \"XVR에서 같은 상황이 오면 어떻게 하시겠습니까?\"라고 한 명씩 묻습니다.\n\"영종대교에서는 사상자가 1.2km에 퍼져 있었고, 의료소로 옮기기 어렵다고 보고 DMAT를 현장으로 들여보낸 것이 잘된 점으로 꼽혔습니다.\"\n[출처] " + SRC + " Ⅷ-1 고양종합터미널 화재, p.84~85 / Ⅷ-4 영종대교 106중 교통사고, p.90~91",
      badge="매뉴얼 p.84 · 90", tip="XVR 사후강평에서는 이 네 가지를 먼저 점검합니다.")

# 미니 시나리오 (어두운 장) — 글은 그림 왼쪽 어두운 면(x 64~500)에만
e = [S(64, 78, 56, 6, RED_FX, shape="rect", radius=0, anim="wipe", emph="pulse", emphAt=0),
     T(136, 60, 380, 40, "연습 · 가상 시나리오", fs=24, color="#FF8787", weight=700, ls=0.12, anim="fade"),
     T(64, 110, 450, 70, "시내버스 전도", fs=56, color="#FFFFFF", weight=700, lh=1.15, anim="rise"),
     T(64, 186, 450, 50, "보이는 사상자 약 20명", fs=32, color="#FF8787", weight=700, anim="rise", delay=0.2),
     T(64, 240, 440, 80, "선착 구급대 2대 도착<br>후착 4대 이동 중", fs=24, color="#C9D3E3", lh=1.45, anim="rise", delay=0.35)]
qs = [("Q1", "첫 무전 한 줄은?", "→ “전 구급대, ○○ 선착구급대<br>○○○입니다. 현장 구급대는<br>제가 지휘합니다.”", 340, 50, 110),
      ("Q2", "임시의료소는 몇 단계로?", "→ 2단계<br>분류 · 응급처치반 / 이송반", 530, 50, 76),
      ("Q3", "14:30 기준 사망 1 · 긴급 4<br>응급 6 · 비응급 9 — 중상 · 경상은?", "→ 중상 10 · 경상 9 · 사망 1 (총 20)", 690, 120, 76)]
for i, (k, q, a, y, qh, ah) in enumerate(qs):
    e += [T(64, y, 450, qh, sp(k, DK) + "　" + q, fs=27 if i < 2 else 26, color="#FFFFFF", weight=700, lh=1.4, step=i * 2 + 1, anim="rise"),
          T(64, y + qh + 6, 450, ah, a, fs=24, color="#8CE99A", lh=1.45, step=i * 2 + 2, anim="fade")]
SCEN_BG = {"src": "media/mci-scenario-a.jpg", "shade": "5,12,24", "dim": 0.06, "motion": "zoom-in", "speed": 0.7, "amt": 0.35, "px": 100, "py": 50, "fx": [
    {"t": "rain", "a": 0.45},
    {"t": "beacon", "x": 38.3, "y": 33.3, "r": 2, "c": "red", "d": 0, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 42.8, "y": 33.3, "r": 2, "c": "blue", "d": 0.35, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 48.4, "y": 35.8, "r": 1.8, "c": "red", "d": 0.15, "a": 0.95, "s": 0.8},
    {"t": "beacon", "x": 51.9, "y": 35.8, "r": 1.8, "c": "blue", "d": 0.5, "a": 0.95, "s": 0.8},
    {"t": "glow", "x": 81, "y": 10, "r": 6, "c": "amber", "a": 0.5, "s": 0.6},
    {"t": "smoke", "x": 67, "y": 19, "r": 12, "c": "white", "a": 0.25, "s": 0.8, "d": 0},
    {"t": "ring", "x": 95, "y": 37, "r": 5, "c": "green", "d": 0, "a": 0.6},
    {"t": "sweep", "c": "white", "a": 0.3, "d": 1.4},
]}
slides.append(dict(id="scenario", layout="free", time="3분", bare=True, tr="fade", bg=SCEN_BG, els=e,
                   notes="[시간] 3분 · 클릭 6번\n질문을 하나씩 띄우고(홀수 클릭) 교육생이 답한 뒤 정답을 띄웁니다(짝수 클릭).\nQ1: 지휘권 선언(C). Q2: 선착 구급대 2대 → 2단계(2개반). Q3: 중상 = 긴급 4 + 응급 6 = 10, 경상 = 비응급 9, 사망 1, 총 20.\n[구분] 가상 시나리오(강사 작성)\n[검산] 1+4+6+9 = 20\n[출처] " + SRC + " p.38(C), p.54(운영 단계), p.110(중상 · 경상)\n[그림] 힉스필드로 만든 그림(mci-scenario-a) — 시내버스 전도 직후, 구급차 2대만 도착, 선착대장이 걸을 수 있는 승객을 초록 천막 쪽으로 보내고(M-MASS 1단계) 구급대원이 누운 환자를 확인. 배경은 같은 그림으로 만든 반복 영상(mci-v-scenario.mp4) — 비 · 경광등 · 버스 김 · 걷는 승객"))

# ───────────────────────── 5부 정리 (10분)
card = [S(128, 286, 1664, 590, NAVY, "", radius=24, anim="zoom"),
        T(176, 316, 900, 50, sp("지휘관 포켓 카드", DK) + "　다수사상자", fs=32, color="#FFFFFF", weight=700, anim="fade", delay=0.3),
        T(176, 392, 1560, 60, "① 첫 5분　C 지휘 → M 임무 → S 안전 → C 통신 → R 보고 → A 요청 → P 장소 → T 분류", fs=28, color="#FFFFFF", weight=600, anim="fade", delay=0.45),
        T(176, 476, 1560, 60, "② 보고　“○시 ○분 기준, 총 ○명 — 사망 ○ · 중상 ○(긴급 ○ · 응급 ○) · 경상 ○ / 이송 ○ · 미이송 ○ · 미확인 약 ○”", fs=28, color="#FFFFFF", weight=600, lh=1.5, anim="fade", delay=0.6),
        T(176, 560, 1560, 60, "③ 확인　총계 = 사망 + 긴급 + 응급 + 비응급 = 이송 + 미이송", fs=28, color="#FFFFFF", weight=600, anim="fade", delay=0.75),
        T(176, 644, 1560, 60, "④ 장소　1차 통제선 밖 · 환자 동선 ≠ 구급차 동선 · 건물 > 천막 > 노천", fs=28, color="#FFFFFF", weight=600, anim="fade", delay=0.9),
        T(176, 728, 1560, 60, "⑤ 인계　현장응급의료소장(보건소장) 도착 → 인계인수서 → 통제단장 보고", fs=28, color="#FFFFFF", weight=600, anim="fade", delay=1.05)]
light("pocket", "3분", "5부 정리 · 포켓 카드", "휴대폰에 저장해 두십시오", card,
      "[시간] 3분\n\"오늘 내용을 다섯 줄로 줄였습니다. 휴대폰으로 사진을 찍어 두십시오. XVR 훈련 전에 한 번 더 보시면 됩니다.\"\n[출처] " + SRC + " p.38~41 · p.47 · p.48 · p.63 · p.110 / ③ 확인 식은 강사 정리")

quiz = [("Q1", "긴급 3 · 응급 8 · 비응급 15<br>중상은 몇 명?", "11명 (긴급 + 응급)"),
        ("Q2", "보건소장 도착 전<br>임시의료소장이 될 수 있는 사람은?", "선착대 선임구급대원 · 구급지휘팀장<br>· 구급팀장(대장) · 통제단장 지정자"),
        ("Q3", "M-MASS에서 ‘거동 불가’ 중<br>지연은 무엇으로 가려내나?", "호흡 유무")]
e = []
for i, (k, q, a) in enumerate(quiz):
    x = 128 + i * 563
    e += [S(x, 290, 538, 590, "card", shape="card", radius=18, step=i * 2 + 1, anim="rise"),
          T(x + 32, 316, 200, 70, k, fs=56, color="accent", weight=700, font="mono", lh=1, step=i * 2 + 1, anim="rise"),
          T(x + 32, 410, 480, 200, q, fs=30, color="title", weight=700, lh=1.4, step=i * 2 + 1, anim="rise"),
          S(x + 20, 690, 498, 170, GRN, a, fs=26, radius=14, weight=600, step=i * 2 + 2, anim="flip")]
light("quiz", "4분", "5부 정리 · 확인 퀴즈", "세 문제만 풀고 마칩니다", e,
      "[시간] 4분 · 클릭 6번\n문제를 띄우고(홀수 클릭) 손을 들게 한 뒤 답을 엽니다(짝수 클릭).\n[출처] " + SRC + " p.110(Q1), p.48(Q2), p.97(Q3)")

# 마무리 — 표지 그림으로 처음과 끝을 잇는다(수미상관). 비 · 경광등은 표지보다 차분하게
CLOSE_BG = dict(BG["media/mci-cover-bus.jpg"], dim=0.22, motion="zoom-in", speed=0.5, amt=0.4,
                fx=[dict(f, s=f.get("s", 1) * 0.6, a=f.get("a", 1) * 0.8) if f["t"] in ("rain", "beacon") else f for f in BUS_FX if f["t"] != "sweep"]
                   + [{"t": "sweep", "c": "white", "a": 0.35, "d": 2.5}])
e = [S(64, 262, 56, 6, RED_FX, shape="rect", radius=0, anim="wipe", delay=0.1),
     T(136, 244, 380, 40, "마무리", fs=24, color="#FF8787", weight=700, ls=0.16, anim="fade", delay=0.15),
     T(64, 300, 470, 230, "숫자는<br>" + sp("지휘", "#FF8787") + "입니다", fs=84, color="#FFFFFF", weight=700, lh=1.14, anim="blur", delay=0.3, dur=1.2),
     T(64, 560, 450, 140, "정확한 숫자가<br>분산이송을 만들고,<br>분산이송이 생명을 지킵니다.", fs=30, color="#C9D3E3", lh=1.5, anim="rise", delay=0.8)]
for i, t in enumerate(["첫 무전은 지휘권 선언", "중상 = 긴급 + 응급", "숫자 옆엔 기준 시각"]):
    e.append(T(64, 760 + i * 58, 450, 50, sp("✓", "#8CE99A") + "　" + t, fs=28, color="#FFFFFF", weight=600, anim="left", delay=1.2 + i * 0.25))
slides.append(dict(id="closing", layout="free", time="3분", bare=True, tr="fade", bg=CLOSE_BG, els=e,
                   notes="[시간] 3분\n\"오늘 한 문장만 기억하신다면 — 숫자는 지휘입니다. 질문 받겠습니다.\"\n[구분] 강사 의견(맺음 문장)\n[그림] 표지 그림(mci-cover-bus)을 다시 씀 — 처음과 끝을 같은 현장으로 맺음. 모션: 표지보다 느린 비 · 경광등, 카메라는 아주 천천히 다가감"))

# 어두운 큰 장면은 힉스필드 반복 영상으로 — 그림은 첫 화면(poster)으로 남기고, 영상에 이미 있는 비 · 경광등 · 연기 효과는 빼고 설명용 고리 · 빛줄기만 남긴다
VIDEO = {"cover": "media/mci-v-cover.mp4", "closing": "media/mci-v-cover.mp4", "ask": "media/mci-v-ask.mp4", "ch3": "media/mci-v-ask.mp4",
         "goyang": "media/mci-v-goyang.mp4", "ch1": "media/mci-v-ch1.mp4", "ch2": "media/mci-v-ch2.mp4", "ch4": "media/mci-v-ch4.mp4",
         "scenario": "media/mci-v-scenario.mp4"}
for _s in slides:
    if _s["id"] in VIDEO and isinstance(_s.get("bg"), dict) and _s["bg"].get("src"):
        _b = dict(_s["bg"]); _b["poster"] = _b["src"]; _b["src"] = VIDEO[_s["id"]]
        _b["fx"] = [f for f in _b.get("fx", []) if f.get("t") in ("ring", "sweep")]
        _s["bg"] = _b
        _s["notes"] = _s.get("notes", "") + "\n[배경 영상] " + VIDEO[_s["id"]][6:] + " — 힉스필드 Hailuo 2.3로 그림을 움직인 반복 영상(카메라 고정). 영상이 안 되는 기기는 그림(" + _b["poster"][6:] + ")이 보임"

deck = {"app": "taestep", "v": 1, "id": TITLE, "title": TITLE,
        "subtitle": "임시의료소 · 현장응급의료소 사상자 파악 실무 — XVR 지휘훈련 대비",
        "audience": "소방위 ~ 소방령 (현장지휘관 자격인증 교육)", "minutes": 90, "theme": "paper",
        "transition": "fade", "stagger": 0, "accent": ACC, "org": "인천소방학교 지휘역량강화센터",
        "footer": TITLE, "folder": "I.C.T.C 교육안",
        "created": "2026-12-05T18:00:00.000Z", "modified": "2026-12-05T18:00:00.000Z",
        "bg": {"src": "media/tongje-base.jpg", "motion": "none", "dim": 0.72},
        "slides": slides}
json.dump(deck, open(OUT, "w"), ensure_ascii=False, indent=1)
tot = sum(int(s.get("time", "0분").rstrip("분")) for s in slides)
print("slides", len(slides), "minutes", tot)
