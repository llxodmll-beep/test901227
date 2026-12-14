#!/usr/bin/env python3
# 슬라이드 모션 · 효과 레퍼런스(TAESTEP) 생성기 — 2026-12-14
# 쓰는 법: python3 tools/motion-dict/gen.py → taestep/decks/<ID>.json · decks/index.json
# 효과는 모두 TAESTEP 엔진(taestep/ts/engine.js · engine.css)이 실제로 그리는 것만 쓴다. 장마다 그 효과가 직접 움직인다.
# 주의: 웹 편집기에서 고친 뒤에는 이 생성기로 덮어쓰지 말 것.
import json, os, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ID = TITLE = "슬라이드 모션 · 효과 레퍼런스 — 등장 · 글자 · 숫자 · 그래프 · 배경 · 장 넘김"
FOOT = "슬라이드 모션 · 효과 레퍼런스"
NAVY = "#0B1B33"; INK = "#1B2B44"; MUT = "#4A5A75"; LINE = "#B8C2D3"; ORG = "#E8590C"; SKY = "#2B6FD6"; PALE = "#EEF2F8"
WBG = "media/drone2nd-white-bg.jpg"; DBG = "linear-gradient(120deg, #06101F 0%, #0B1B33 55%, #10264A 100%)"
EX = "예시 자료(가상 숫자) — 효과를 보이려고 넣은 값"

cnt = [0]
def nid(p):
    cnt[0] += 1
    return "%s-%03d" % (p, cnt[0])
def T(p, x, y, w, h, html, fs=26, color=INK, weight=500, align="left", lh=1.4, **kw):
    e = dict(id=nid(p), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=lh); e.update(kw); return e
def S(p, x, y, w, h, fill, html="", fs=26, color="#FFFFFF", shape="round", radius=16, **kw):
    e = dict(id=nid(p), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html, fs=fs, color=color, radius=radius); e.update(kw); return e
def I(p, x, y, w, h, src, **kw):
    e = dict(id=nid(p), type="image", x=x, y=y, w=w, h=h, src=src, fit="cover", radius=14); e.update(kw); return e
def C(p, x, y, w, h, kind, data, **kw):
    e = dict(id=nid(p), type="chart", x=x, y=y, w=w, h=h, kind=kind, data=data, fs=26, color=ORG, anim="fade", dur=0.3); e.update(kw); return e
def L(p, x, y, w, h, **kw):
    e = dict(id=nid(p), type="line", x=x, y=y, w=w, h=h, stroke=ORG, sw=5, arrow="end"); e.update(kw); return e
def card(p, x, y, w, h, **kw):
    o = dict(radius=18, stroke=LINE, sw=2); o.update(kw); return S(p, x, y, w, h, "#FFFFFF", **o)

def light_bg(seed):
    xs = [(18, 22), (82, 78), (70, 20), (25, 80)][seed % 4]
    return {"src": WBG, "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.6, "amt": 0.5,
            "fx": [{"t": "aura", "x": xs[0], "y": xs[1], "r": 40, "c": "orange", "a": 0.25},
                   {"t": "aura", "x": 100 - xs[0], "y": 100 - xs[1], "r": 40, "c": "sky", "a": 0.25},
                   {"t": "dust", "x": 50, "y": 50, "r": 100, "c": "navy", "n": 10, "a": 0.3}]}
def dark_bg(extra=None):
    fx = [{"t": "embers", "x": 30, "y": 100, "r": 60, "c": "amber", "a": 0.4, "s": 0.5, "n": 10}, {"t": "sweep", "d": 0.8, "a": 0.3}]
    return {"fill": DBG, "fx": fx + (extra or [])}
def chrome(n, total, kicker, dark=False):
    c1 = "#C9D3E3" if dark else MUT
    return [dict(id="kb", type="shape", x=110, y=88, w=56, h=6, shape="rect", fill=ORG, radius=0, html=""),
            dict(id="kk", type="text", x=184, y=70, w=1300, h=40, html=kicker, fs=24, color=c1, weight=700, lh=1.4, ls=0.08),
            dict(id="fl", type="shape", x=110, y=1010, w=1700, h=2, shape="rect", fill="#4A5A75" if dark else LINE, radius=0, html=""),
            dict(id="fn", type="text", x=110, y=1022, w=1100, h=36, html=FOOT, fs=24, color=c1, weight=500, lh=1.4),
            dict(id="fp", type="text", x=1510, y=1022, w=300, h=36, html="%d / %d" % (n, total), fs=24, color="#FFFFFF" if dark else NAVY, weight=800, align="right", lh=1.4),
            dict(id="fb", type="shape", x=110, y=1007, w=max(8, round(1700 * n / total)), h=6, shape="rect", fill=ORG, radius=0, html="")]
def H1(p, t, fs=54, color=NAVY): return T(p, 110, 116, 1700, 90, t, fs=fs, color=color, weight=800, lh=1.2, anim="blur", dur=0.6)
def band(p, t, step, y=900, dark=False):
    """결론 띠(주황) — 그 장의 마지막 클릭"""
    return [S(p, 110, y, 1700, 84, ORG, radius=14, step=step, anim="wipe", dur=0.7),
            T(p, 140, y, 1640, 84, t, fs=30, color="#FFFFFF", weight=800, valign="middle", lh=1.2, step=step, anim="fade", delay=0.3)]

# ---------- 효과 사전(지시어) — 사전 장 · 차례 · 시연 장이 함께 쓴다 ----------
# (구역, 지시어, 설정, 한 줄, 새 기능?)
DICT = []
# 효과 코드 — 앞 판 「TAESTEP 모션 · 효과 레퍼런스」(20장)의 번호를 그대로 잇고, 새 효과는 뒤에 붙인다(번호는 바꾸지 않음)
# 코드 표: docs/TAESTEP-모션-레퍼런스.md
ACODE = {"rise": "A1", "fade": "A2", "drop": "A3", "left": "A4", "right": "A5", "zoom": "A6", "pop": "A7", "wipe": "A8", "blur": "A9", "flip": "A10",
         "chars": "A11", "mask": "A12", "none": "A13", "path": "A15", "turn": "A16", "pin": "A17"}
ECODE = {"pulse": "E1", "shake": "E2", "glow": "E3", "blink": "E4", "mark": "E5", "under": "E6"}
TCODE = {"fade": "T1", "slide": "T2", "up": "T3", "cover": "T4", "wipe": "T5", "zoom": "T6", "blur": "T7", "morph": "T8", "none": "T9"}
CODES = {("장 넘김", "닦아내기"): "T5", ("등장", "닦아내기"): "A8",
    "순차 등장": "A14", "글자마다 차례로": "A11 · S1", "타자기": "S7", "글자 해독": "S8", "가림막에서 올라오기": "A12",
    "금속 글자": "S2 · S3", "명조 큰 제목": "S4", "강조색 · 굵게 · 형광(정적)": "S5 · S6",
    "카운트": "N1", "숫자 + 막대": "N2", "막대 자라기": "N3", "선 그어지기": "N4", "조각 돌아 들어오기": "N5", "도형 막대 차례로": "N6",
    "도넛 + 카운트": "N7", "전과 후": "N8", "숫자 극장": "N9", "가로 막대 뻗기": "N10",
    "스포트라이트": "G1", "빛 테두리": "G2", "빛 숨쉬기": "G3", "물결": "G4", "사진 빛줄기": "G5", "흐르는 빛 점": "G6", "둥둥": "G7", "빛 띠": "G8",
    "사라지기": "X1 · X2 · X3", "바꿔치기": "X4",
    "켄 번스 · 천천히 다가가기": "B1", "켄 번스 · 왼쪽으로 흐르기": "B3", "켄 번스 · 위로 떠오르기": "B5",
    "시네마그래프 · 경광등 깜빡임": "F1", "시네마그래프 · 불빛 일렁임": "F2", "시네마그래프 · 연기": "F3", "시네마그래프 · 불티 · 먼지": "F4",
    "시네마그래프 · 비": "F5", "시네마그래프 · 빛줄기 한 번": "F6", "밝은 배경 · 색 번짐": "F7", "밝은 배경 · 퍼지는 고리": "F8", "밝은 배경 · 점 격자": "F9",
    "밝은 배경 · 흐르는 등고선 띠": "F10", "밝은 배경 · 도는 계측 고리": "F11", "밝은 배경 · 떠다니는 입자": "F12", "밝은 배경 · 지나가는 빛 띠": "F13",
    "오린 층": "F14", "탐색등": "F15", "반짝임": "F16", "조준선": "F17", "AI 영상 배경": "V1", "AI 영상(그림 자리)": "V2",
    "모핑 · 돋보기": "T10 · C7", "경로 따라 움직이기": "A15", "3D 돌아 들어오기": "A16", "핀 떨어지기 + 파문": "A17", "입체로 기울이기": "G9", "효과음": "W3", "모핑 · 재배치": "T11", "압력계 · 계산기 · 회전표": "W1", "누르면 이동": "W2",
    "표지 레시피": "C1", "데이터 이야기": "C9", "핵심 숫자 장 레시피": "C10", "결론 띠": "C11"}
for k, v in ACODE.items(): CODES.setdefault(("등장", k), v)
def code_of(cmd, sec=None, setting=""):
    if (sec, cmd) in CODES: return CODES[(sec, cmd)]
    if cmd in CODES: return CODES[cmd]
    m = __import__("re").match(r'(anim|emph|tr): "(\w+)"', setting or "")
    if m: return {"anim": ACODE, "emph": ECODE, "tr": TCODE}[m.group(1)].get(m.group(2), "")
    return ""
def reg(sec, cmd, code, one, new=False, cd=None):
    if any(d[1] == cmd and d[2] == code for d in DICT): return  # 같은 효과가 두 구역에서 시연되면 사전에는 한 번만
    DICT.append((sec, cmd, code, one, new, cd or code_of(cmd, sec, code)))

def info(p, cmd, code, when, tip, ppt, new=False, x=1230, w=580):
    """오른쪽 설명판: 지시어 · 설정 · 언제 · 주의 · PPT"""
    els = [card(p, x, 232, w, 758, anim="fade", dur=0.4)]
    ix = x + 32; iw = w - 64
    cd = code_of(cmd, None, code)
    els.append(T(p, ix, 256, 300, 36, "지시어 · 코드", fs=24, color=ORG, weight=800, anim="fade"))
    if cd:
        cw = 24 + 17 * len(cd)
        els.append(T(p, x + w - 32 - (128 + 12 if new else 0) - cw, 254, cw, 40, cd, fs=24, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, anim="pop", delay=0.25))
    if new:
        els.append(T(p, x + w - 32 - 128, 254, 128, 40, "새 기능", fs=24, color="#FFFFFF", weight=800, align="center", valign="middle", fill=SKY, radius=20, pad=0, lh=1.0, anim="pop", delay=0.3))
    els.append(T(p, ix, 294, iw, 64, cmd, fs=44, color=NAVY, weight=900, lh=1.2, anim="fade", delay=0.1))
    els.append(T(p, ix, 370, iw, 80, code.replace("\n", "<br>"), fs=24, color=INK, weight=600, font="mono", fill=PALE, radius=10, pad=12, lh=1.35, anim="fade", delay=0.15))
    els.append(T(p, ix, 472, iw, 36, "언제 쓰나", fs=24, color=MUT, weight=800, anim="fade", delay=0.2))
    els.append(T(p, ix, 508, iw, 160, when, fs=26, color=INK, weight=500, lh=1.45, anim="fade", delay=0.2))
    els.append(T(p, ix, 680, iw, 36, "주의", fs=24, color=MUT, weight=800, anim="fade", delay=0.25))
    els.append(T(p, ix, 716, iw, 120, tip, fs=24, color=INK, weight=500, lh=1.45, anim="fade", delay=0.25))
    els.append(T(p, ix, 850, iw, 36, "PowerPoint 에서는", fs=24, color=MUT, weight=800, anim="fade", delay=0.3))
    els.append(T(p, ix, 886, iw, 90, ppt, fs=24, color=INK, weight=500, lh=1.4, anim="fade", delay=0.3))
    return els

def slide(sid, els, bg, notes="", tr="morph", **kw):
    s = dict(id=sid, layout="free", bare=True, els=els, bg=bg, notes=notes, tr=tr); s.update(kw); return s

REPLAY = "\n[다시 보기] ← 한 번 → 한 번 누르면 이 장의 효과가 처음부터 다시 돈다."

# ================= 장 만들기 =================
SECS = [  # (id, 번호, 이름, 설명, 이 장 구분이 들어올 때의 장 넘김)
    ("sA", "01", "등장", "나타나는 방법 16가지 — 무엇이 먼저 · 어떻게 들어오나 · 3D", "zoom"),
    ("sB", "02", "글자 강조", "한 자씩 · 타자기 · 해독 · 형광펜 · 밑줄 · 금속", "blur"),
    ("sC", "03", "숫자", "카운트업 · 막대와 함께 · 도넛 · 전과 후 · 숫자 극장", "up"),
    ("sD", "04", "그래프", "막대가 자라고 · 선이 그어지고 · 조각이 돌아 들어옴", "wipe"),
    ("sE", "05", "시선 끌기", "스포트라이트 · 살아 있는 테두리 · 사라지기 · 경로 · 지도 핀", "cover"),
    ("sF", "06", "살아 있는 배경 · AI 모션", "켄 번스 · 시네마그래프 · 오린 층 · AI 영상", "fade"),
    ("sG", "07", "장 넘김 · 모핑", "9가지 장 넘김 · 돋보기 확대 · 카드 재배치", "slide"),
    ("sH", "08", "장치 · 누르기", "압력계 · 누르면 이동하는 단추 · 효과음", "zoom"),
    ("sI", "09", "조합 레시피", "C1~C11 — 표지 · 숫자 · 결론 띠 · 정답 공개 · 하나만 남기기", "blur"),
    ("sJ", "10", "점검 · 사전", "하지 말 것 · PPT 로 갈 때 · 지시어 · 코드 사전", "up"),
]

def build():
    S_ = []  # (id, builder) — 장 번호는 다 만든 뒤 매긴다
    plan = []
    def add(fn): plan.append(fn)

    # ---- 표지 ----
    def cover(n, N):
        p = "cover"; els = []
        els.append(S(p, 0, 0, 1060, 1080, "#04101F", shape="rect", radius=0, alpha=0.55, anim="fade"))
        els.append(T(p, 110, 150, 900, 40, "레퍼런스 · 모션 · 효과", fs=26, color="#F4A261", weight=800, ls=0.14, anim="scramble", dur=1.0))
        els.append(T(p, 110, 220, 900, 270, "슬라이드 모션<br>· 효과 레퍼런스", fs=100, color="#FFFFFF", weight=900, lh=1.15, anim="chars", metal="silver"))
        els.append(T(p, 110, 520, 860, 130, "등장 · 글자 강조 · 숫자 · 그래프 · 살아 있는 배경 · 장 넘김<br>— 지시어 한마디로 부르는 효과 사전", fs=30, color="#C9D3E3", weight=600, lh=1.5, anim="mask", delay=1.2))
        for k, t in enumerate(["효과 90여 종 · 장마다 직접 움직이는 시연", "지시어 · 코드 · 설정값 · 언제 · 주의 · PowerPoint 대응"]):
            els.append(T(p, 110, 700 + k * 60, 860, 48, "— " + t, fs=26, color="#E6ECF5", weight=600, anim="left", delay=1.6 + 0.15 * k))
        els.append(T(p, 110, 930, 860, 44, "인천소방학교 지휘역량강화센터 지휘역량팀", fs=26, color="#C9D3E3", weight=600, anim="fade", delay=2.0))
        bg = {"src": "media/dronecenter-v-cover.mp4", "poster": "media/dronecenter-v-cover.jpg", "vkb": True, "dim": 0, "tone": "none", "motion": "zoom-out", "speed": 1.0, "amt": 0.8, "px": 72, "py": 50,
              "fx": [{"t": "sweep", "d": 0.6, "a": 0.3}, {"t": "glint", "x": 76, "y": 87, "r": 48, "h": 24, "n": 44, "c": "amber", "a": 0.9},
                     {"t": "beacon", "x": 94.3, "y": 61, "r": 1.4, "c": "red", "a": 0.9, "s": 0.6}, {"t": "dust", "x": 60, "y": 60, "r": 80, "c": "white", "n": 16, "a": 0.45},
                     {"t": "orbit", "x": 71.9, "y": 47.7, "r": 30, "c": "sky", "a": 0.55, "s": 0.5},
                     {"t": "layer", "src": "media/dronecenter-drone-d.png", "x": 71.745, "y": 45.185, "r": 50.052, "ar": 2.9121, "ax": 14, "ay": -26, "az": 1.35, "d": 0.2, "s": 1,
                      "fx": [{"t": "beam", "x": 49.4, "y": 94, "r": 32, "h": 66, "c": "white", "a": 1, "s": 1}, {"t": "beacon", "x": 18.9, "y": 46.4, "r": 3.2, "c": "amber", "a": 0.9, "s": 0.9},
                             {"t": "beacon", "x": 77.3, "y": 37, "r": 3.2, "c": "amber", "a": 0.9, "s": 0.9, "d": 0.3}, {"t": "glow", "x": 50, "y": 83, "r": 4, "c": "fire", "a": 0.9, "s": 1.4}]},
                     {"t": "scan", "x": 71.9, "y": 47.7, "r": 16.7, "h": 27, "c": "orange", "a": 0.8, "d": 3.8, "s": 0.9}]}
        return slide(p, els, bg, "[표지] 이 표지 자체가 「표지 레시피」(9구역) 시연이다.\n머리말 = 글자 해독(scramble) · 제목 = 글자마다 차례로(chars) + 은색 금속(metal) · 부제 = 가림막에서 올라오기(mask) · 두 줄 = 왼쪽에서(left) 순차.\n배경 = AI 영상(vkb: 영상 + 천천히 물러나기) + 오린 층(layer: 드론이 날아 들어와 제자리 비행) + 탐색등(beam) · 조준선(scan) · 경광등(beacon) · 도시 불빛(glint) · 계측 고리(orbit) · 먼지(dust) · 빛줄기(sweep).\n[그림] 드론 전문교육기관 보고 교안의 표지 영상 · 오린 층을 그대로 씀.", tr="fade")
    add(cover)

    # ---- 쓰는 법 ----
    def howto(n, N):
        p = "howto"; els = chrome(n, N, "쓰는 법"); els.append(H1(p, "효과는 「지시어」나 코드로 부른다 — 한 문장이면 된다"))
        els.append(S(p, 110, 236, 1700, 150, NAVY, radius=18, anim="fade"))
        els.append(T(p, 150, 252, 1620, 40, "지시 문장 공식", fs=24, color="#F4A261", weight=800, anim="fade"))
        els.append(T(p, 150, 296, 1620, 76, "[몇 장] [무엇]에 「지시어」 또는 코드 — [언제: 열릴 때 · 클릭 n번째]", fs=36, color="#FFFFFF", weight=800, lh=1.3, anim="type", delay=0.2))
        ex = [("「글자 해독」 = S8", "5장 제목에 「글자 해독」 걸어 줘  ·  또는  5장 제목 S8"),
              ("「카운트」 N1 + 「빛나기」 E3", "3장 숫자 세 개 N1, 마지막 숫자만 클릭 1번에 E3"),
              ("「스포트라이트」 G1 + 「결론 띠」 C11", "그래프 장에 클릭 1번 G1 로 가장 큰 막대, 클릭 2번 C11"),
              ("「표지 레시피」 C1 + 장 넘김 T8", "표지는 C1, 나머지 장 넘김은 T8(모핑)")]
        for k, (a, b) in enumerate(ex):
            y = 420 + k * 140
            els.append(card(p, 110, y, 1700, 124, step=k + 1, anim="rise"))
            els.append(T(p, 140, y + 14, 600, 96, a, fs=28, color=ORG, weight=800, valign="middle", lh=1.3, step=k + 1, anim="rise"))
            els.append(T(p, 760, y + 14, 1020, 96, "“" + b + "”", fs=28, color=NAVY, weight=700, valign="middle", lh=1.35, step=k + 1, anim="rise"))
        els.append(T(p, 110, 966, 1700, 40, "코드 = 오른쪽 설명판 · 지시어 사전의 남색 칩(A1 · E3 …)  ·  「새 기능」 = 이번에 엔진에 더한 효과  ·  다시 보기: ← → ", fs=24, color=MUT, weight=600, anim="fade", delay=0.6))
        return slide(p, els, light_bg(1), "[쓰는 법] 클릭 4번 = 지시 문장 예시 넷. 맨 위 공식 문장은 「타자기(type)」로 찍힌다." + REPLAY)
    add(howto)

    # ---- 코드 한눈에 ----
    def codes(n, N):
        p = "codes"; els = chrome(n, N, "코드"); els.append(H1(p, "코드 한눈에 — 글자 하나가 효과의 종류"))
        G = [("A", "등장", "A1~A17", "sA"), ("S", "글자", "S1~S8", "sB"), ("E", "강조", "E1~E6", "sB"), ("N", "숫자 · 그래프", "N1~N10", "sC"),
             ("G", "시선 끌기", "G1~G9", "sE"), ("X", "사라지기", "X1~X4", "sE"), ("B", "배경 움직임", "B1~B6", "sF"), ("F", "살아 있는 효과", "F1~F17", "sF"),
             ("V", "AI 영상", "V1~V2", "sF"), ("T", "장 넘김 · 모핑", "T1~T11", "sG"), ("W", "장치 · 누르기", "W1~W3", "sH"), ("C", "조합 레시피", "C1~C11", "sI")]
        W = 410; H = 170
        for k, (L_, nm, rg, sid) in enumerate(G):
            x = 110 + (k % 4) * (W + 20); y = 236 + (k // 4) * (H + 18); Lk = "slide:" + sid
            els.append(card(p, x, y, W, H, anim="rise", delay=0.04 * k, link=Lk))
            els.append(T(p, x + 22, y + 26, 118, 118, L_, fs=72, color="#FFFFFF", weight=900, font="mono", align="center", valign="middle", fill=NAVY if L_ != "C" else ORG, radius=18, pad=0, lh=1.0, anim="pop", delay=0.04 * k + 0.1, link=Lk))
            els.append(T(p, x + 160, y + 30, W - 180, 50, nm, fs=32, color=NAVY, weight=800, anim="rise", delay=0.04 * k, link=Lk))
            els.append(T(p, x + 160, y + 92, W - 180, 44, rg, fs=26, color=ORG, weight=800, font="mono", anim="rise", delay=0.04 * k, link=Lk))
        els += band(p, "칸을 누르면 그 구역으로 — 코드와 지시어는 같은 효과의 두 이름, 어느 쪽으로 말해도 됨", 1, y=896)
        return slide(p, els, light_bg(4), "[코드] 앞 판(코드 판 20장)의 번호를 그대로 이어받았다(A1~A11 · E1~E4 · X1~X4 · T1~T9 · B1~B6 · F1~F17 · N1~N6 · S1~S6 · C1~C8). 새로 붙인 것: A12 가림막 · A13 바로 · A14 순차, S7 타자기 · S8 해독, E5 형광펜 · E6 밑줄, N7~N10, G1~G8, V1~V2, T10~T11, W1~W2, C9~C11, 그리고 A15 경로 · A16 3D · A17 지도 핀 · G9 기울이기 · W3 효과음(코드 판의 ‘아직 없는 효과’ 4가지를 만든 것).\n[코드 표] docs/TAESTEP-모션-레퍼런스.md\n[링크] 칸을 누르면 그 구역 첫 장으로.")
    add(codes)

    # ---- 원칙 ----
    def principle(n, N):
        p = "rule"; els = chrome(n, N, "원칙"); els.append(H1(p, "원칙 8 — 고급스러움은 효과의 수가 아니라 절제에서"))
        rules = [("한 장에 주인공 하나", "가장 중요한 하나만 크게 — 강조(E)는 한 장에 한 번"), ("의미 순서로 등장", "결론 → 근거 → 세부. 말하는 순서 = 클릭 순서"),
                 ("짧고 빠르게", "등장 0.5~0.9초 · 순차 간격 0.1~0.15초 · 큰 사진 · 표 0.8~1초"), ("움직임에 뜻을", "자라는 막대 = 늘어남, 그어지는 선 = 흐름, 사라짐 = 버림"),
                 ("같은 문법을 끝까지", "한 장 등장 1~2 계열 · 제목은 늘 흐림 · 카드는 늘 떠오르기"), ("배경 효과는 글 뒤에서 옅게", "F 효과 한 장 12개 이내 · 글자 자리를 피해서"),
                 ("움직임을 꺼도 읽히게", "유인물 · PDF · 휴대폰에서도 내용이 완결되는 배치가 먼저"), ("클릭은 노트에 · 결재는 차분히", "노트에 [클릭 1] 무엇 · 결재 보고는 A1 · A2 · A8 · T1 · T8 위주")]
        W = 410
        for k, (t, d) in enumerate(rules):
            x = 110 + (k % 4) * (W + 20); y = 236 + (k // 4) * 320
            els.append(card(p, x, y, W, 300, step=k // 4 + 1, anim="rise", delay=0.1 * (k % 4)))
            els.append(T(p, x + 26, y + 24, 64, 64, str(k + 1), fs=32, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=32, pad=0, lh=1.0, step=k // 4 + 1, anim="pop", delay=0.1 * (k % 4) + 0.1))
            els.append(T(p, x + 26, y + 104, W - 52, 84, t, fs=30, color=NAVY, weight=800, lh=1.3, step=k // 4 + 1, anim="rise", delay=0.1 * (k % 4)))
            els.append(T(p, x + 26, y + 190, W - 52, 100, d, fs=24, color=INK, weight=500, lh=1.45, step=k // 4 + 1, anim="rise", delay=0.1 * (k % 4)))
        els += band(p, "기준: 같은 교안 안에서는 등장 2~3종 · 강조 1~2종 · 장 넘김 1종(+ 모핑)", 3)
        return slide(p, els, light_bg(2), "[원칙 8] 클릭 1 = 앞줄 4개(순차 0.1초), 클릭 2 = 뒷줄, 클릭 3 = 결론 띠. 두 레퍼런스(68장 판 원칙 6 + 코드 판 원칙 8)를 합친 것.\n[판단] 시간 기준(0.5~0.9초 등)은 TAESTEP 기본값(0.8초)과 일반적인 발표 디자인 관행에서 잡은 권장값 — 공식 규정 아님.")
    add(principle)

    # ---- 차례 ----
    def toc(n, N):
        p = "toc"; els = chrome(n, N, "차례"); els.append(H1(p, "10개 구역 — 누르면 그 구역으로 이동"))
        for k, (sid, no, nm, ds, _) in enumerate(SECS):
            x = 110 + (k % 5) * 344; y = 236 + (k // 5) * 380; Lk = "slide:" + sid
            els.append(card(p, x, y, 324, 360, anim="rise", delay=0.05 * k, link=Lk))
            els.append(T(p, x + 24, y + 22, 120, 60, no, fs=44, color=ORG, weight=900, font="mono", anim="rise", delay=0.05 * k, link=Lk))
            els.append(T(p, x + 24, y + 96, 276, 96, nm, fs=32, color=NAVY, weight=800, lh=1.25, anim="rise", delay=0.05 * k, link=Lk))
            els.append(T(p, x + 24, y + 196, 276, 150, ds, fs=24, color=MUT, weight=600, lh=1.4, anim="rise", delay=0.05 * k, link=Lk))
        return slide(p, els, light_bg(3), "[차례] 칸을 누르면 그 구역의 첫 장으로 이동(link: slide:<id>).")
    add(toc)

    def section(i):
        sid, no, nm, ds, tr = SECS[i]
        def f(n, N):
            p = sid; els = chrome(n, N, "구역 " + no, dark=True)
            els.append(T(p, 110, 250, 600, 200, no, fs=190, color=ORG, weight=900, font="mono", lh=1.0, anim="scramble", dur=0.9))
            els.append(T(p, 110, 480, 1700, 120, nm, fs=88, color="#FFFFFF", weight=900, lh=1.15, anim="chars"))
            els.append(T(p, 110, 620, 1500, 60, ds, fs=32, color="#C9D3E3", weight=600, anim="mask", delay=0.6))
            els.append(T(p, 110, 900, 1700, 44, "이 장은 「%s」 장 넘김으로 들어왔습니다 — tr: \"%s\"" % (TRN[tr][0], tr), fs=24, color="#93A4BC", weight=600, anim="fade", delay=1.0))
            return slide(p, els, dark_bg(), "[구역 %s] %s — %s\n번호 = 글자 해독 · 이름 = 글자마다 차례로 · 설명 = 가림막에서 올라오기.\n[장 넘김] %s(%s)" % (no, nm, ds, TRN[tr][0], tr), tr=tr, section=nm)
        return f
    TRN = {"fade": ("부드럽게 겹치기", "앞 장 위로 새 장이 서서히 — 가장 무난한 기본"), "slide": ("옆으로 밀어내기", "다음 이야기로 넘어감 — 순서 · 단계"),
           "up": ("위로 밀어 올리기", "쌓아 올림 · 다음 층 — 목록 · 정리"), "cover": ("옆에서 덮기", "새 장이 앞 장을 덮음 — 바꿔 놓기 · 대안"),
           "wipe": ("닦아내기", "왼쪽부터 닦아 냄 — 전환점 · 구역 구분"), "zoom": ("다가오며 나타나기", "한 걸음 들어감 — 자세히 보기 · 구역 시작"),
           "blur": ("흐려졌다 선명하게", "생각 전환 · 회상 · 질문"), "morph": ("모핑", "같은 요소가 이어 움직임 — 확대 · 재배치 · 진행 막대"), "none": ("효과 없음", "발표 중 빠르게 앞뒤로 볼 장 · 표 · 부록")}

    # ================= 01 등장 =================
    add(section(0))
    ANI = [("rise", "떠오르기", "아래에서 떠오르며 또렷해짐", "카드 · 본문 기본", "떠오르기(Float In)"),
           ("fade", "서서히", "제자리에서 서서히 나타남", "배경 · 사진 · 보조 글", "밝기 변화(Fade)"),
           ("drop", "위에서", "위에서 내려와 놓임", "경고 · 공지 · 머리 띠", "날아오기(위에서)"),
           ("left", "왼쪽에서", "왼쪽에서 밀려 들어옴", "흐름의 시작 · 앞 단계", "날아오기(왼쪽에서)"),
           ("right", "오른쪽에서", "오른쪽에서 밀려 들어옴", "결과 · 다음 단계 · 비교 오른쪽", "날아오기(오른쪽에서)"),
           ("zoom", "커지며", "작게 시작해 제 크기로", "사진 · 아이콘 · 도식", "확대/축소(Zoom)"),
           ("pop", "튀어나오기", "살짝 넘쳤다 제자리 — 탄성", "숫자 · 꼬리표 · 번호 동그라미", "바운드(Bounce) 근사"),
           ("wipe", "닦아내기", "왼쪽부터 닦아 내며 드러남", "막대 · 선 · 결론 띠 · 표", "닦아내기(Wipe)"),
           ("blur", "흐림에서 선명", "흐린 상태에서 초점이 맞음", "제목 · 한 문장 · 인용", "없음(밝기 변화로 근사)"),
           ("flip", "넘기듯", "카드가 앞으로 넘어오듯 섬", "퀴즈 답 · 뒤집어 보기", "회전(Swivel) 근사"),
           ("mask", "가림막에서 올라오기", "보이지 않는 바닥선 아래에서 밀려 올라옴", "표지 부제 · 고급 제목 줄", "없음(닦아내기 아래에서로 근사)"),
           ("none", "바로", "효과 없이 그 클릭에 바로", "표 · 정답 공개 · 빠른 진행", "나타내기(Appear)")]
    def grid(sid, title, part):
        def f(n, N):
            p = sid; els = chrome(n, N, "01  등장"); els.append(H1(p, title))
            for a in part: reg("등장", a[1], 'anim: "%s"' % a[0], a[2], a[0] == "mask")
            W = 552; H = 362
            for k, (code, nm, ds, use, ppt) in enumerate(part):
                x = 110 + (k % 3) * (W + 22); y = 232 + (k // 3) * (H + 18); st = k + 1
                els.append(card(p, x, y, W, H, step=st, anim=code, dur=0.8))
                els.append(T(p, x + 24, y + 20, 250, 40, ACODE[code] + " · " + code, fs=24, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, step=st, anim=code, dur=0.8))
                if code == "mask": els.append(T(p, x + W - 24 - 128, y + 20, 128, 40, "새 기능", fs=24, color="#FFFFFF", weight=800, align="center", valign="middle", fill=SKY, radius=20, pad=0, lh=1.0, step=st, anim="pop", delay=0.5))
                els.append(T(p, x + 24, y + 84, W - 48, 60, nm, fs=42, color=NAVY, weight=900, step=st, anim=code, dur=0.8))
                els.append(T(p, x + 24, y + 152, W - 48, 76, ds, fs=26, color=INK, weight=600, lh=1.4, step=st, anim=code, dur=0.8))
                els.append(S(p, x + 24, y + 236, W - 48, 2, LINE, shape="rect", radius=0, step=st, anim=code, dur=0.8))
                els.append(T(p, x + 24, y + 250, W - 48, 96, "쓰임: " + use + "<br>PPT: " + ppt, fs=24, color=MUT, weight=500, lh=1.45, step=st, anim=code, dur=0.8))
            return slide(p, els, light_bg(k), "[등장 %d] 클릭마다 칸 하나가 그 칸에 적힌 효과로 나타난다(%s).\n[설정] 요소의 anim · dur(초) · delay(초) · step(클릭 번호).\n[PPT] 내보내기를 하면 닦아내기 · 바로는 그대로, 나머지는 「밝기 변화」로 바뀐다(ts/pptx.js)." % (len(part), ", ".join(a[0] for a in part)) + REPLAY)
        return f
    add(grid("anim1", "기본 등장 6 — 대부분의 장은 이것으로 충분하다", ANI[:6]))
    add(grid("anim2", "개성 등장 6 — 한 교안에 한두 개만, 아껴서", ANI[6:]))
    def turn3d(n, N):
        p = "turn3d"; els = chrome(n, N, "01  등장"); els.append(H1(p, "3D — 카드가 돌아 들어오고, 사진이 입체로 기운다"))
        for k, (t, d) in enumerate([("상황 판단", "무엇이 · 어디서"), ("목표 설정", "무엇을 지킬까"), ("전략 수립", "어떻게 · 누가")]):
            x = 110 + k * 366
            els.append(S(p, x, 236, 346, 300, NAVY, radius=18, step=k + 1, anim="turn", dur=0.9))
            els.append(T(p, x + 28, 262, 290, 60, "%02d" % (k + 1), fs=40, color="#F4A261", weight=900, font="mono", step=k + 1, anim="turn", dur=0.9))
            els.append(T(p, x + 28, 350, 290, 60, t, fs=40, color="#FFFFFF", weight=900, step=k + 1, anim="turn", dur=0.9))
            els.append(T(p, x + 28, 420, 290, 90, d, fs=26, color="#C9D3E3", weight=600, lh=1.4, step=k + 1, anim="turn", dur=0.9))
        els.append(I(p, 110, 570, 520, 400, "media/drone-m30t-dark.jpg", radius=18, anim="fade", idle="tilt", idleA=0.6, idleP=7, shadow=True))
        els.append(T(p, 660, 600, 540, 50, 'G9 · idle: "tilt"', fs=26, color=ORG, weight=800, font="mono", anim="fade"))
        els.append(T(p, 660, 656, 540, 60, "입체로 기울이기", fs=36, color=NAVY, weight=900, anim="fade"))
        els.append(T(p, 660, 724, 540, 240, "등장한 뒤 계속, 7초마다 천천히 좌우로 기울었다 돌아옴 — 기종 · 장비 사진, 표지의 카드 한 장에.<br>세기 idleA · 주기 idleP", fs=26, color=INK, weight=500, lh=1.45, anim="fade"))
        reg("시선 끌기", "입체로 기울이기", 'idle: "tilt"', "등장한 뒤 천천히 입체로 기울었다 돌아옴 — 기종 · 장비 사진", True)
        els += info(p, "3D 돌아 들어오기", 'anim: "turn"', "단계 · 선택지 카드처럼 ‘한 장씩 펼쳐 보이는’ 내용. 퀴즈 카드 뒤집기보다 무게 있는 등장.",
                    "한 장에 3~4장까지. 글이 많은 카드는 돌 때 읽히지 않음 — 짧은 제목 카드에.", "애니메이션 → 「회전(Swivel)」 근사 · 3D 는 「모핑 + 3D 모델」만 가능", new=True)
        reg("등장", "3D 돌아 들어오기", 'anim: "turn"', "옆으로 돌아 있던 카드가 입체로 돌아 들어옴", True)
        return slide(p, els, light_bg(n), "[3D] 클릭 1~3 = 카드가 차례로 돌아 들어옴(turn, 0.9초). 아래 사진은 장이 열릴 때부터 입체로 천천히 기울어짐(idle tilt, 세기 0.6 · 주기 7초).\n[원리] CSS perspective + rotateY — 실제 3D 모델은 아님." + REPLAY)
    add(turn3d)

    def stagger(n, N):
        reg("등장", "순차 등장", "delay: 0.12 간격 (stagger)", "여러 개가 시간차로 차례대로", False)
        p = "stag"; els = chrome(n, N, "01  등장"); els.append(H1(p, "순차 등장 — 0.12초의 시간차가 고급스러움을 만든다"))
        for k in range(5):
            y = 250 + k * 140
            els.append(card(p, 110, y, 1060, 120, anim="rise", delay=0.4 + 0.12 * k))
            els.append(T(p, 136, y + 26, 68, 68, str(k + 1), fs=32, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=34, pad=0, lh=1.0, anim="pop", delay=0.5 + 0.12 * k))
            els.append(T(p, 230, y + 30, 900, 60, ["상황 파악", "대응 단계 결정", "자원 배치", "통제선 설정", "보고 · 전파"][k], fs=32, color=NAVY, weight=800, valign="middle", anim="rise", delay=0.4 + 0.12 * k))
        els += info(p, "순차 등장", 'delay: 0.40 · 0.52 · 0.64 …\n(교안 stagger: 0 + 직접 늦춤)', "카드 · 목록 · 아이콘 줄처럼 같은 급의 여러 개를 한 번에 보일 때. 클릭을 줄이면서도 차례가 느껴진다.",
                    "간격이 0.2초를 넘으면 느리게 느껴짐. 6개 넘으면 끝 칸이 1.5초 이상 늦어짐 — 묶어서.", "애니메이션 창 → 「이전 효과 다음에」 + 지연 0.1초")
        return slide(p, els, light_bg(1), "[순차] 다섯 칸이 0.12초 간격으로 떠오르고, 번호 동그라미는 튀어나오기(pop)로 0.1초 늦게.\n[원리] TAESTEP 은 교안 stagger(기본 95ms)가 요소 순서마다 저절로 늦추지만, 이 교안처럼 stagger: 0 으로 두고 delay 를 직접 주면 원하는 칸만 정확히 늦출 수 있다." + REPLAY)
    add(stagger)

    def pick(n, N):
        p = "pick"; els = chrome(n, N, "01  등장"); els.append(H1(p, "무엇에 무엇을 — 상황별 추천 등장"))
        rows = [["무엇", "추천 지시어", "까닭"], ["제목 · 한 문장", "흐림에서 선명 · 가림막에서 올라오기", "읽기 전에 ‘초점’이 맞는 느낌"],
                ["카드 · 목록", "떠오르기 + 순차 등장", "가장 차분하고 눈이 편함"], ["숫자 · 번호", "튀어나오기 + 카운트", "작은 탄성 = 강조"],
                ["사진 · 도식", "커지며 · 서서히", "사진은 크게 움직이면 어지러움"], ["막대 · 선 · 띠 · 표", "닦아내기", "읽는 방향(왼→오)과 같음"],
                ["비교 왼쪽 / 오른쪽", "왼쪽에서 / 오른쪽에서", "자리와 들어오는 방향을 맞춤"], ["경고 · 정답 공개", "위에서 + 흔들기 · 바로", "‘툭’ 떨어지는 느낌 · 군더더기 없이"]]
        els.append(dict(id=nid(p), type="table", x=110, y=236, w=1700, h=650, rows=rows, head=True, stripe=True, fs=28, anim="wipe", dur=0.9))
        els += band(p, "기본은 「떠오르기 + 순차」, 제목은 「흐림」 — 나머지는 이유가 있을 때만", 1)
        return slide(p, els, light_bg(2), "[추천] 표는 닦아내기로 한 번에, 클릭 1 = 결론 띠.\n[판단] 추천은 이 교안의 권장 — 사용자가 정한 교안별 규칙(예: 드론 교안 = 카드 rise · 사진 zoom · 선 wipe)이 있으면 그것이 먼저.")
    add(pick)

    # ================= 02 글자 강조 =================
    add(section(1))
    def textdemo(sid, cmd, code, demo, when, tip, ppt, notes, new=False, dark_stage=False):
        def f(n, N):
            p = sid; els = chrome(n, N, "02  글자 강조"); els.append(H1(p, demo["title"]))
            els.append(S(p, 110, 232, 1090, 758, NAVY if dark_stage else "#FFFFFF", radius=18, stroke=None if dark_stage else LINE, sw=0 if dark_stage else 2, anim="fade", dur=0.4))
            for e in demo["els"](p): els.append(e)
            els.extend(info(p, cmd, code, when, tip, ppt, new))
            reg("글자 강조", cmd, code.split("\n")[0], demo["one"], new)
            return slide(p, els, light_bg(n), notes + REPLAY)
        return f
    add(textdemo("chars", "글자마다 차례로", 'anim: "chars"', {"title": "한 자씩 서며 들어온다", "one": "글자가 한 자씩 기울기에서 일어섬",
        "els": lambda p: [T(p, 160, 330, 990, 260, "현장은 <span style=\"color:#E8590C\">기다려 주지</span><br>않습니다", fs=88, color=NAVY, weight=900, lh=1.25, anim="chars", delay=0.3),
                          T(p, 160, 700, 990, 200, "글자 하나하나가 아래에서 기울어진 채 올라와 섬 (글자당 0.042초)", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=1.6)]},
        "표지 제목 · 장 구분 · 질문 한 문장처럼 짧고 큰 글. 첫인상을 만드는 자리.", "본문 · 긴 글에는 금지(읽기 전에 지침). 20자 안팎까지.", "텍스트 애니메이션 → 「문자 단위」 + 지연 짧게", "[글자마다] 큰 한 문장이 글자 단위로 선다. 강조색 글(span)도 함께 나뉜다."))
    add(textdemo("type", "타자기", 'anim: "type"', {"title": "한 자씩 찍히고 커서가 따라간다", "one": "한 자씩 찍히며 강조색 커서가 따라감",
        "els": lambda p: [T(p, 160, 300, 990, 60, "상황 보고", fs=28, color=ORG, weight=800, anim="fade"),
                          T(p, 160, 370, 990, 360, "14:05 신고 접수<br>14:09 선착대 도착<br>14:12 대응 1단계 발령", fs=56, color=NAVY, weight=800, font="mono", lh=1.5, anim="type", delay=0.4),
                          T(p, 160, 800, 990, 100, "시각 · 기록 · 무전처럼 ‘지금 적히는’ 느낌이 필요한 글", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=3.4)]},
        "상황 기록 · 타임라인 · 무전 내용 · 지시문 · 코드처럼 ‘방금 작성되는’ 느낌을 줄 때.", "한 글자 0.062초 — 40자면 약 2.5초. 긴 글은 클릭으로 나눠서. 고정폭 글꼴(mono)이 어울림.", "텍스트 애니메이션 → 「문자 단위」 + 나타내기(Appear) + 지연 0", "[타자기] 세 줄 시각 기록이 한 자씩 찍힌다. 커서(강조색 세로 막대)가 찍히는 글자 오른쪽에 붙어 따라간다.\n[예시] 시각은 가상의 예시.", new=True))
    add(textdemo("scram", "글자 해독", 'anim: "scramble"', {"title": "암호가 풀리듯 제 글자로 멈춘다", "one": "무작위 글자가 돌다가 앞에서부터 제 글자로",
        "els": lambda p: [T(p, 160, 300, 990, 60, "분석 결과", fs=28, color="#F4A261", weight=800, anim="fade"),
                          T(p, 160, 380, 990, 140, "연소 확대 위험 높음", fs=80, color="#FFFFFF", weight=900, lh=1.2, anim="scramble", dur=1.0, delay=0.3),
                          T(p, 160, 540, 990, 120, "CODE 3 · 대응 2단계", fs=64, color="#5CD3FF", weight=800, font="mono", lh=1.2, anim="scramble", dur=1.2, delay=0.9),
                          T(p, 160, 760, 990, 160, "한글은 한글로, 숫자는 숫자로, 영문은 영문으로 돌다가 풀림 — 글자 폭은 고정이라 줄이 흔들리지 않음", fs=26, color="#C9D3E3", weight=600, lh=1.45, anim="fade", delay=2.2)]},
        "판정 · 분석 결과 · 코드 · 구역 번호처럼 ‘계산 끝에 드러나는’ 답. 어두운 장에서 특히 강함.", "한 장에 하나만. 길면 산만 — 15자 안팎. 문서 · 공문 같은 장에는 안 어울림.", "없음 — PPT 로 내보내면 「밝기 변화」로 바뀜", "[글자 해독] 두 줄이 차례로 해독된다(dur 로 길이 조절: 1.0 = 약 1.4초).\n[원리] engine.js scramble() — 글자마다 제 글자 폭을 잡아 두고, 55ms 마다 같은 종류의 무작위 글자로 바꾸다가 앞에서부터 멈춤.", new=True, dark_stage=True))
    add(textdemo("mask", "가림막에서 올라오기", 'anim: "mask"', {"title": "보이지 않는 선 아래에서 밀려 올라온다", "one": "글줄이 바닥선 아래에서 밀려 올라옴",
        "els": lambda p: [T(p, 160, 320, 990, 100, "보고는 결론부터", fs=72, color=NAVY, weight=900, lh=1.2, step=1, anim="mask", dur=0.9),
                          T(p, 160, 440, 990, 100, "근거는 숫자로", fs=72, color=NAVY, weight=900, lh=1.2, step=2, anim="mask", dur=0.9),
                          T(p, 160, 560, 990, 100, "<span style=\"color:#E8590C\">요청은 하나만</span>", fs=72, color=NAVY, weight=900, lh=1.2, step=3, anim="mask", dur=0.9),
                          T(p, 160, 780, 990, 140, "클릭마다 한 줄 — 잡지 · 영화 자막처럼 단정한 고급 느낌", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=0.4)]},
        "표지 부제 · 핵심 세 줄 · 마무리 문장처럼 줄 단위로 무게 있게 보일 때.", "줄마다 요소를 따로 만들어야 한 줄씩 올라옴(한 상자 = 한 번에).", "없음 — 「닦아내기(아래에서)」 + 「떠오르기」로 근사", "[가림막] 클릭 1 · 2 · 3 = 한 줄씩. 셋째 줄은 강조색.", new=True))
    add(textdemo("mark", "형광펜 칠하기", 'emph: "mark"\n글 안에 ==형광== (mark)', {"title": "핵심 낱말을 형광펜으로 쭉 긋는다", "one": "글 안의 형광 부분을 왼쪽부터 칠함",
        "els": lambda p: [T(p, 160, 320, 990, 380, "드론 영상은 판단을 <mark>빠르게</mark> 하지만,<br>판단을 <mark>대신하지는 않는다</mark>.", fs=60, color=NAVY, weight=800, lh=1.55, anim="fade", emph="mark", emphAt=1),
                          T(p, 160, 780, 990, 140, "클릭 1번 = 칠하기 · 한 번 칠하면 남아 있음(되돌아와도 칠해진 채)", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=0.4)]},
        "본문 속 핵심 낱말 · 법령 문구 · 읽어 주는 문장에서 ‘여기!’를 짚을 때. 강의 중 판서 느낌.", "한 장에 2곳까지. 노란 형광은 밝은 장용 — 어두운 장은 주황으로 바뀜.", "없음 — 반투명 노란 도형을 글 뒤에 두고 「닦아내기」", "[형광펜] 글을 먼저 보이고, 클릭 1번에 두 곳을 왼쪽부터 칠한다(emphAt: 1). emphAt 을 빼면 글이 나타난 직후 저절로 칠함.", new=True))
    add(textdemo("under", "밑줄 긋기", 'emph: "under"\n글 안에 밑줄(u)', {"title": "말하는 순간 밑줄이 그어진다", "one": "글 안의 밑줄 부분에 강조색 밑줄을 그음",
        "els": lambda p: [T(p, 160, 320, 990, 380, "모든 출동은 <u>안전 확인</u>에서 시작하고<br><u>보고</u>로 끝난다.", fs=60, color=NAVY, weight=800, lh=1.6, anim="fade", emph="under", emphAt=1),
                          T(p, 160, 780, 990, 140, "형광펜보다 조용한 강조 — 문서 · 법령 장에 어울림", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=0.4)]},
        "조문 · 정의 · 원칙 문장처럼 차분해야 하는 장의 강조. 형광펜이 과할 때.", "밑줄 색 = 교안 강조색(accent). 링크로 오해하지 않게 파랑은 피함.", "없음 — 가는 선 도형을 글 아래 두고 「닦아내기」", "[밑줄] 클릭 1번에 두 곳에 주황 밑줄이 왼쪽부터 그어진다.", new=True))
    add(textdemo("metal", "금속 글자", 'metal: "gold" · "silver"', {"title": "빛이 천천히 흐르는 금 · 은 글씨", "one": "금 · 은 금속 질감, 빛이 천천히 흐름",
        "els": lambda p: [T(p, 160, 300, 990, 150, "최우수 교관", fs=104, color="#FFFFFF", weight=900, lh=1.1, anim="blur", metal="gold"),
                          T(p, 160, 470, 990, 130, "COMMAND DECK", fs=84, color="#FFFFFF", weight=900, lh=1.1, anim="blur", delay=0.3, metal="silver"),
                          T(p, 160, 700, 990, 200, "금 = 수상 · 수료 · 기념 / 은 = 표지 · 브랜드 이름 — 어두운 바탕에서만", fs=28, color="#C9D3E3", weight=600, lh=1.5, anim="fade", delay=0.8)]},
        "수료식 · 시상 · 표지 브랜드처럼 ‘격’을 올리는 짧은 제목.", "흰 바탕에서는 탁해짐 — 어두운 장 전용. 본문 금지. 한 장 1곳.", "도형 서식 → 그라데이션 채우기로 근사(움직임 없음)", "[금속] 금(gold) · 은(silver) 글자. 발표 화면에서 9초 주기로 빛이 흐른다.", dark_stage=True))
    add(textdemo("serif", "명조 큰 제목", 'font: "serif"\n(교안 fonts 에 Noto Serif KR)', {"title": "굵은 명조 한 줄이 무게를 만든다", "one": "굵은 명조로 바꾼 큰 제목 — 다큐 · 기념 느낌",
        "els": lambda p: [T(p, 160, 320, 990, 280, "현장은<br><span style=\"color:#E8590C\">기다리지</span> 않는다", fs=96, color=NAVY, weight=700, font="serif", lh=1.25, anim="mask", dur=1.0),
                          T(p, 160, 700, 990, 200, "고딕 본문 사이에 명조 제목 한 줄 — 장 구분 · 인용 · 마무리 장에", fs=28, color=MUT, weight=600, lh=1.45, anim="fade", delay=0.8)]},
        "장 구분 · 인용 · 마무리 문장 · 추모 · 기념처럼 무게와 품격이 필요한 한 줄.", "교안 fonts 에 'Noto Serif KR' 이 있어야 굵은 명조로 보임. 본문 · 표는 고딕 그대로.", "글꼴만 명조로 바꾸면 됨(같은 글꼴이 PC 에 있어야 함)", "[명조] 명조(serif) 큰 제목 + 가림막 등장(A12). 강조색 한 낱말(S6)을 함께."))
    def emph4(n, N):
        reg("글자 강조", "강조색 · 굵게 · 형광(정적)", "글 안 표시: 별표 1개 · 별표 2개 · 등호 2개", "움직임 없는 기본 강조 — 강조색 · 굵게 · 형광", False)
        p = "emph"; els = chrome(n, N, "02  글자 강조"); els.append(H1(p, "강조 4종 — 이미 보이는 것을 한 번 더 짚는다"))
        E4 = [("pulse", "두근", "커졌다 돌아옴 ×2", "핵심 숫자 · 결론", "펄스(Pulse)"), ("shake", "흔들기", "좌우로 흔들림", "금지 · 오답 · 경고", "시소(Teeter) 근사"),
              ("glow", "빛나기", "강조색 빛이 번짐 ×2", "선택된 칸 · 정답", "없음"), ("blink", "깜빡임", "3번 깜빡임", "주의 · 지금 이것", "깜박이기(Blink)")]
        for k, (code, nm, ds, use, ppt) in enumerate(E4):
            x = 110 + k * 431; y = 250
            els.append(S(p, x + 40, y, 330, 330, ORG if k != 1 else "#C92A2A", shape="round", radius=40, html=nm, fs=56, color="#FFFFFF", anim="zoom", delay=0.1 * k, emph=code, emphAt=k + 1))
            els.append(T(p, x, y + 360, 411, 44, '%s · emph: "%s"' % (ECODE[code], code), fs=26, color=NAVY, weight=800, font="mono", align="center", anim="fade", delay=0.1 * k))
            els.append(T(p, x, y + 410, 411, 40, ds, fs=26, color=INK, weight=600, align="center", anim="fade", delay=0.1 * k))
            els.append(T(p, x, y + 456, 411, 80, "쓰임: " + use + "<br>PPT: " + ppt, fs=24, color=MUT, weight=500, align="center", lh=1.4, anim="fade", delay=0.1 * k))
            reg("강조", nm, 'emph: "%s"' % code, ds, False)
        els += band(p, "강조는 등장 뒤에 따로 클릭(emphAt) — ‘지금 여기 보세요’라고 말할 때 누른다", 5)
        return slide(p, els, light_bg(n), "[강조 4종] 클릭 1~4 = 두근 · 흔들기 · 빛나기 · 깜빡임 차례로, 클릭 5 = 결론 띠.\n[설정] emph(종류) + emphAt(강조할 클릭). emphAt 이 없으면 나타난 직후 한 번." + REPLAY)
    add(emph4)

    # ================= 03 숫자 =================
    add(section(2))
    def num1(n, N):
        p = "num1"; els = chrome(n, N, "03  숫자"); els.append(H1(p, "카운트업 — 0에서 올라가는 숫자는 기억에 남는다"))
        els.append(card(p, 110, 232, 1090, 758, anim="fade", dur=0.4))
        els.append(T(p, 160, 280, 990, 50, "올해 교육 인원(예시)", fs=30, color=MUT, weight=700, anim="fade"))
        els.append(T(p, 160, 340, 990, 330, '<span data-count="1,240">1,240</span><span style="font-size:96px;color:#4A5A75"> 명</span>', fs=250, color=NAVY, weight=900, lh=1.1, anim="pop", delay=0.2, emph="glow", emphAt=1))
        els.append(T(p, 160, 690, 990, 50, "소수점 · 쉼표 그대로: <span data-count=\"98.6\">98.6</span>%  ·  <span data-count=\"3,500\">3,500</span>㎡", fs=40, color=INK, weight=700, anim="fade", delay=0.6))
        els.append(T(p, 160, 800, 990, 140, "연도 · 날짜 · 문서번호 · 전화번호에는 쓰지 않음(2026 이 0부터 세면 어색)", fs=26, color=MUT, weight=600, lh=1.45, anim="fade", delay=1.0))
        els += info(p, "카운트", '글 안 숫자에 data-count\n(숫자 칸 장은 저절로)', "인원 · 시간 · 면적 · 건수 · 비율 — 보고의 핵심 숫자. 1.3초 동안 빠르게 올라가다 천천히 멈춤.",
                    "한 장에 카운트 1~3개. 숫자 칸(stat) 장은 저절로 셈. 클릭 1번 = 큰 숫자 빛나기.", "없음 — PPT 로 가면 끝 숫자로 고정")
        reg("숫자", "카운트", 'data-count (숫자 감싸기)', "0 → 목표 숫자로 빠르게 셈 · 쉼표 · 소수 유지", False)
        return slide(p, els, light_bg(n), "[카운트] 1,240 · 98.6 · 3,500 이 장이 열릴 때 함께 센다. 클릭 1 = 큰 숫자 빛나기(glow).\n[예시] " + EX + REPLAY)
    add(num1)
    def num2(n, N):
        p = "num2"; els = chrome(n, N, "03  숫자"); els.append(H1(p, "숫자 + 막대 — 숫자가 세는 동안 막대가 함께 찬다"))
        rows = [("이론 이수율", 92), ("실습 이수율", 78), ("평가 합격률", 64)]
        for k, (t, v) in enumerate(rows):
            y = 270 + k * 230; st = k + 1
            els.append(T(p, 110, y, 600, 50, t, fs=34, color=NAVY, weight=800, step=st, anim="fade"))
            els.append(T(p, 1500, y - 20, 310, 90, '<span data-count="%d">%d</span>%%' % (v, v), fs=72, color=ORG, weight=900, align="right", lh=1.1, step=st, anim="pop"))
            els.append(S(p, 110, y + 80, 1700, 40, PALE, shape="round", radius=20, step=st, anim="fade"))
            els.append(S(p, 110, y + 80, round(1700 * v / 100), 40, ORG, shape="round", radius=20, step=st, anim="wipe", dur=1.3, idle="shine", idleA=0.5, idleP=6))
        els += band(p, "막대 = 닦아내기(1.3초) · 숫자 = 카운트(1.3초) — 시간을 맞추면 함께 차오른다", 4)
        reg("숫자", "숫자 + 막대", 'wipe dur 1.3 + data-count', "막대가 차는 동안 숫자가 함께 셈", False)
        return slide(p, els, light_bg(n), "[숫자+막대] 클릭 1~3 = 한 줄씩(이름 → 숫자 튀어나오며 셈 → 막대 닦아내기 1.3초 + 빛 띠 shine), 클릭 4 = 결론 띠.\n[예시] " + EX + REPLAY)
    add(num2)
    def num3(n, N):
        p = "num3"; els = chrome(n, N, "03  숫자"); els.append(H1(p, "숫자 + 도넛 — 비율은 원으로, 가운데에 큰 숫자"))
        els.append(card(p, 110, 232, 1090, 758, anim="fade", dur=0.4))
        els.append(C(p, 170, 330, 1000, 560, "donut", [["완료", 72], ["진행 중", 18], ["시작 전", 10]], unit="%", fs=30))
        r = min(560, 1000 * .56) / 2 - 6; cx = 170 + r + 6; cy = 330 + 280
        els.append(T(p, round(cx - 150), round(cy - 70), 300, 140, '<span data-count="72">72</span>%', fs=96, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, anim="pop", delay=0.9))
        els.append(T(p, 170, 270, 990, 50, "지정 요건 충족률(예시)", fs=30, color=MUT, weight=700, anim="fade"))
        els += info(p, "도넛 + 카운트", 'chart kind: "donut"\n+ 가운데 data-count', "진척률 · 구성비 · 충족률처럼 ‘전체 중 얼마’. 조각이 차례로 돌아 들어온 뒤 가운데 숫자가 셈.",
                    "조각 5개 이하. 가운데 숫자는 차트 다음(위)에 둔 글상자.", "차트 애니메이션 → 「닦아내기(원형)」 근사", True)
        reg("숫자", "도넛 + 카운트", 'chart donut + data-count', "조각이 돌아 들어오고 가운데 숫자가 셈", True)
        return slide(p, els, light_bg(n), "[도넛] 차트가 나타나면 조각이 0.16초 간격으로 돌아 들어오고, 0.9초 뒤 가운데 72%가 튀어나오며 센다.\n[예시] " + EX + REPLAY)
    add(num3)
    def num4(n, N):
        p = "num4"; els = chrome(n, N, "03  숫자"); els.append(H1(p, "전과 후 — 옛 숫자는 물러나고 새 숫자가 들어선다"))
        els.append(card(p, 110, 232, 760, 600, anim="fade"))
        els.append(card(p, 1050, 232, 760, 600, stroke=ORG, sw=3, step=1, anim="right"))
        els.append(T(p, 150, 262, 680, 50, "지금(예시)", fs=32, color=MUT, weight=800, anim="fade"))
        els.append(T(p, 150, 340, 680, 300, '7<span style="font-size:90px"> 분</span>', fs=240, color="#6B778C", weight=900, lh=1.1, anim="fade", emph="shake", emphAt=2))
        els.append(T(p, 150, 680, 680, 120, "현장 도착 후 첫 보고까지", fs=30, color=INK, weight=600, anim="fade"))
        els.append(L(p, 890, 532, 140, 0, sw=8, step=1, anim="wipe", dur=0.6, idle="travel", idleC="232,89,12"))
        els.append(T(p, 1090, 262, 680, 50, "바꾼 뒤(예시)", fs=32, color=ORG, weight=800, step=1, anim="right"))
        els.append(T(p, 1090, 340, 680, 300, '<span data-count="4">4</span><span style="font-size:90px"> 분</span>', fs=240, color=ORG, weight=900, lh=1.1, step=1, anim="pop", delay=0.3))
        els.append(T(p, 1090, 680, 680, 120, "보고 양식 3줄로 통일", fs=30, color=INK, weight=600, step=1, anim="right"))
        els.append(T(p, 1520, 270, 260, 70, "−3분", fs=44, color="#FFFFFF", weight=900, align="center", valign="middle", fill=ORG, radius=35, pad=0, lh=1.0, step=3, anim="pop", emph="pulse"))
        els += band(p, "줄어든 만큼이 메시지 — 차이(−3분)는 마지막 클릭에 따로", 3, y=880)
        reg("숫자", "전과 후", "왼쪽 고정 → 화살 wipe → 오른쪽 pop + 카운트", "비교 숫자를 클릭 순서로 대비", False)
        return slide(p, els, light_bg(n), "[전과 후] 클릭 1 = 화살(닦아내기 + 흐르는 빛 travel) + 오른쪽 칸 · 숫자 4 카운트, 클릭 2 = 옛 숫자 흔들기, 클릭 3 = 차이 꼬리표(pop + 두근) + 결론 띠.\n[예시] " + EX + REPLAY)
    add(num4)
    def num5(n, N):
        p = "num5"; els = chrome(n, N, "03  숫자", dark=True)
        els.append(T(p, 110, 170, 1700, 50, "숫자 극장 — 한 장에 숫자 하나", fs=30, color="#F4A261", weight=800, anim="fade"))
        els.append(T(p, 110, 250, 1700, 470, '<span data-count="124">124</span>', fs=420, color="#FFFFFF", weight=900, align="center", lh=1.0, anim="zoom", dur=1.0, metal="gold"))
        els.append(T(p, 110, 720, 1700, 90, "한 화면에 한 숫자 — 앞뒤 장의 설명보다 오래 남는다", fs=40, color="#E6ECF5", weight=700, align="center", anim="mask", delay=1.4))
        els.append(T(p, 110, 840, 1700, 100, "지시: “○장을 숫자 극장으로 — 124 를 금색 카운트로, 아래 한 줄”  ·  예시 숫자", fs=26, color="#93A4BC", weight=600, align="center", lh=1.45, anim="fade", delay=2.0))
        reg("숫자", "숫자 극장", "어두운 장 + 큰 숫자(400) + 카운트 + metal", "화면 전체에 숫자 하나 — 가장 강한 숫자 강조", False)
        return slide(p, els, dark_bg([{"t": "ring", "x": 50, "y": 45, "r": 40, "c": "amber", "a": 0.5}]), "[숫자 극장] 어두운 장 · 숫자 420 크기 · 금색 금속 + 카운트 + 커지며(1초), 1.4초 뒤 한 줄이 가림막에서 올라옴. 배경 = 불티 · 빛줄기 · 퍼지는 고리(ring).\n[예시] 124 는 가상의 숫자." + REPLAY)
    add(num5)

    # ================= 04 그래프 =================
    add(section(3))
    def chdemo(sid, cmd, code, title, chart, when, tip, ppt, one, notes, extra=None):
        def f(n, N):
            p = sid; els = chrome(n, N, "04  그래프"); els.append(H1(p, title))
            els.append(card(p, 110, 232, 1090, 758, anim="fade", dur=0.4))
            ch = dict(chart); cap = ch.pop("cap")
            els.append(T(p, 150, 256, 1010, 44, cap, fs=26, color=MUT, weight=700, anim="fade"))
            els.append(C(p, 150, 320, 1010, 620, **ch))
            if extra: els.extend(extra(p))
            els.extend(info(p, cmd, code, when, tip, ppt, True))
            reg("그래프", cmd, code.split("\n")[0], one, True)
            return slide(p, els, light_bg(n), notes + "\n[예시] " + EX + REPLAY)
        return f
    add(chdemo("bar", "막대 자라기", 'chart kind: "bar"', "막대 자라기 — 바닥에서 차례로 솟는다",
               dict(kind="bar", data=[["1기", 18], ["2기", 24], ["3기", 31], ["4기", 42]], unit="명", cap="기수별 수료 인원(예시)"),
               "기수 · 연도 · 부서별 크기 비교. 오른쪽으로 갈수록 늘어나는 흐름을 보일 때.", "막대 8개 이하. 값 숫자는 막대가 다 자란 뒤 나타남.", "차트 → 애니메이션 「닦아내기(아래에서)」 + 「계열별」",
               "막대가 바닥에서 0.13초 간격으로 자람", "[막대] 차트가 나타나면 막대 4개가 0.13초 간격으로 바닥에서 자라고, 값이 그 뒤에 나타난다."))
    add(chdemo("hbar", "가로 막대 뻗기", 'chart kind: "hbar"', "가로 막대 — 왼쪽에서 오른쪽으로 뻗는다",
               dict(kind="hbar", data=[["화재", 38], ["구조", 27], ["구급", 21], ["기타", 9]], unit="건", cap="유형별 출동(예시)"),
               "항목 이름이 긴 비교 · 순위. 읽는 방향과 같아 가장 읽기 쉬움.", "큰 값부터 위에서 아래로 정렬해서 넣기.", "차트 → 「닦아내기(왼쪽에서)」 + 「항목별」",
               "가로 막대가 왼쪽에서 차례로 뻗음", "[가로 막대] 막대가 왼쪽에서 0.13초 간격으로 뻗는다."))
    add(chdemo("line", "선 그어지기", 'chart kind: "line"', "꺾은선 — 시간의 흐름을 따라 선이 그어진다",
               dict(kind="line", data=[["1월", 12], ["3월", 19], ["5월", 16], ["7월", 27], ["9월", 33], ["11월", 41]], unit="", cap="월별 훈련 횟수(예시)"),
               "월별 · 연도별 추이. ‘점점 늘었다/줄었다’를 말로 따라가며 보일 때.", "점 7개 안팎. 1.6초 동안 그어지고 점이 차례로 튀어나옴.", "차트 → 「닦아내기(왼쪽에서)」",
               "선이 왼쪽부터 그어지고 점이 차례로", "[꺾은선] 선이 1.6초 동안 왼쪽부터 그어지고, 점이 0.2초 간격으로 튀어나온다."))
    def pie2(n, N):
        p = "pie"; els = chrome(n, N, "04  그래프"); els.append(H1(p, "원형 · 도넛 — 조각이 차례로 돌아 들어온다"))
        for k, (kind, cap) in enumerate([("pie", "원형 — 구성비(예시)"), ("donut", "도넛 — 가운데를 비워 숫자를 얹음")]):
            x = 110 + k * 860
            els.append(card(p, x, 232, 840, 640, step=k + 1 if k else 0, anim="fade", dur=0.4))
            els.append(T(p, x + 40, 256, 760, 44, cap, fs=26, color=MUT, weight=700, step=k + 1 if k else 0, anim="fade"))
            els.append(C(p, x + 40, 330, 760, 500, kind, [["화재", 42], ["구조", 28], ["구급", 20], ["기타", 10]], unit="%", fs=26, step=k + 1 if k else 0, color=ORG if k == 0 else SKY))
        els += band(p, "조각은 큰 것부터 · 5개 이하 · 비교가 목적이면 원보다 막대", 2, y=896)
        reg("그래프", "조각 돌아 들어오기", 'chart kind: "pie" · "donut"', "원 · 도넛 조각이 차례로 돌며 들어옴", True)
        reg("그래프", "도형 막대 차례로", "도형 막대 rise · delay 0.25 간격", "차트 대신 도형으로 그린 막대를 차례로 — 꾸밈을 자유롭게", False)
        return slide(p, els, light_bg(n), "[원형 · 도넛] 원형은 장이 열릴 때, 도넛은 클릭 1번에. 클릭 2 = 결론 띠. 조각마다 0.16초 간격으로 돌며(−40°) 들어온다.\n[예시] " + EX + REPLAY)
    add(pie2)
    def story(n, N):
        p = "story"; els = chrome(n, N, "04  그래프"); els.append(H1(p, "데이터 이야기 — 그래프 → 스포트라이트 → 결론"))
        els.append(card(p, 110, 232, 1700, 640, anim="fade", dur=0.4))
        data = [["1월", 9], ["2월", 11], ["3월", 10], ["4월", 26], ["5월", 12], ["6월", 10]]
        cx, cy, cw, chh = 170, 290, 1580, 560
        els.append(C(p, cx, cy, cw, chh, "bar", data, unit="건", color=NAVY))
        fs = 26; top = fs * 1.9; bot = fs * 1.9; ph = chh - top - bot; sw = cw / 6; bw = min(sw * .58, 150)
        bx = cx + sw * 3 + sw / 2 - bw / 2; by = cy + chh - bot - ph * 26 / 26
        els.append(S(p, round(bx - 30), round(by - 70), round(bw + 60), round(chh - bot - (by - cy) + 70 + 20), "none", shape="round", radius=18, stroke=ORG, sw=4, spot=0.62, step=1, anim="fade", dur=0.6))
        els.append(T(p, round(bx + bw + 60), round(by - 40), 560, 150, "4월만 2.5배 —<br>산불 대응 기간", fs=40, color="#FFFFFF", weight=800, lh=1.3, step=1, anim="left", delay=0.4))
        els += band(p, "평소의 2.5배 — 4월 산불 기간 인력 운영을 먼저 정해야 함(예시)", 2, y=896)
        reg("그래프", "데이터 이야기", "차트 → spot(클릭 1) → 결론 띠(클릭 2)", "그래프 중 한 곳만 밝히고 결론으로", True)
        return slide(p, els, light_bg(n), "[데이터 이야기] 차트가 자라고 → 클릭 1 = 스포트라이트(주변을 어둡게, spot: 0.62)로 4월 막대 + 설명 → 클릭 2 = 결론 띠.\n[원리] 스포트 도형보다 뒤(위)에 둔 요소만 밝게 남는다 — 설명 글과 결론 띠를 스포트 다음에 둠.\n[예시] " + EX + REPLAY)
    add(story)

    # ================= 05 시선 끌기 =================
    add(section(4))
    def spot(n, N):
        p = "spot"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "스포트라이트 — 주변을 어둡게, 볼 곳만 밝게"))
        els.append(I(p, 110, 232, 1090, 613, "media/mci-xvr-room.jpg", anim="fade", dur=0.5))
        # 그림 1672×941 → 1090×613 (가로 맞춤) · 큰 화면은 그림의 x 49~100%, y 3~41%
        sx = 110 + 0.49 * 1090; sy = 232 + 0.03 * 613
        els.append(S(p, round(sx - 10), round(sy - 6), round(0.51 * 1090 + 4), round(0.39 * 613 + 12), "none", shape="round", radius=14, stroke=ORG, sw=4, spot=0.7, step=1, anim="fade", dur=0.6, exit=2, exitAnim="fade"))
        els.append(T(p, 150, 560, 520, 120, "① 상황판 화면 —<br>지금 무엇이 보이나?", fs=34, color="#FFFFFF", weight=800, lh=1.3, step=1, anim="left", delay=0.3, exit=2, exitAnim="fade"))
        els.append(S(p, 110 + round(0.31 * 1090), 232 + round(0.16 * 613), round(0.30 * 1090), round(0.84 * 613), "none", shape="ellipse", stroke=ORG, sw=4, spot=0.7, step=2, anim="fade", dur=0.6))
        els.append(T(p, 150, 300, 640, 120, "② 지휘관과 무전 담당 —<br>누가 결정하나?", fs=34, color="#FFFFFF", weight=800, lh=1.3, step=2, anim="left", delay=0.3))
        els += info(p, "스포트라이트", 'shape + spot: 0.7\n(fill: none · 테두리만)', "사진 · 도면 · 그래프에서 ‘여기를 보세요’. 질문을 던지며 한 곳씩 짚을 때.",
                    "스포트보다 뒤에 둔 요소만 밝음. 옮기려면 exit 로 끄고 다음 스포트를 켬 — 또는 장을 복제해 모핑.", "없음 — 큰 반투명 검은 도형에 구멍(도형 빼기)으로 근사", True)
        reg("시선 끌기", "스포트라이트", 'shape spot: 0~0.95', "도형 바깥을 어둡게 덮어 그 자리만 밝힘", True)
        return slide(p, els, light_bg(n), "[스포트라이트] 클릭 1 = 상황판 화면에 네모 스포트 + 질문, 클릭 2 = 첫 스포트가 꺼지고 사람들 쪽 둥근 스포트 + 질문.\n[원리] 도형의 spot(0~0.95) = 도형 바깥 전체를 그만큼 어둡게. fill: none 이면 도형 안은 그림 그대로.\n[그림] media/mci-xvr-room.jpg(다수사상자 교안 그림)." + REPLAY)
    add(spot)
    def borders(n, N):
        p = "border"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "살아 있는 테두리 — 나타난 뒤에도 조용히 숨 쉰다"))
        B = [("trace", "빛 테두리", "빛나는 선이 테두리를 그은 뒤 빛 머리가 돎", "핵심 칸 · 결론 카드 · 선택지 정답", '232,89,12'),
             ("glow", "빛 숨쉬기", "테두리 밖으로 은은한 빛이 숨 쉬듯", "지금 진행 중인 단계 · 현재 위치", '43,111,214'),
             ("ripple", "물결", "테두리에서 물결이 퍼져 나감", "누를 곳 · 단추 · 주의 지점", '232,89,12')]
        for k, (code, nm, ds, use, c) in enumerate(B):
            x = 110 + k * 576
            els.append(T(p, x + 30, 290, 496, 260, nm, fs=48, color=NAVY, weight=900, align="center", valign="middle", fill="#FFFFFF", radius=22, lh=1.2, anim="rise", delay=0.15 * k, idle=code, idleC=c, idleA=0.8, idleP=5, idleR=22))
            els.append(T(p, x + 30, 590, 496, 44, 'idle: "%s"' % code, fs=26, color=ORG, weight=800, font="mono", align="center", anim="fade", delay=0.15 * k))
            els.append(T(p, x + 30, 640, 496, 80, ds, fs=26, color=INK, weight=600, align="center", lh=1.4, anim="fade", delay=0.15 * k))
            els.append(T(p, x + 30, 730, 496, 80, "쓰임: " + use, fs=24, color=MUT, weight=500, align="center", lh=1.4, anim="fade", delay=0.15 * k))
            reg("시선 끌기", nm, 'idle: "%s"' % code, ds, False)
        els += band(p, "계속 움직이는 것은 한 장에 하나 — 두 개면 눈이 갈 곳을 잃는다", 1, y=880)
        return slide(p, els, light_bg(n), "[테두리] trace · glow · ripple 을 한 장에 셋 보였지만(비교용), 실제 교안은 한 장 1개.\n[설정] idle + idleC(색 r,g,b) · idleA(세기) · idleP(주기 초) · idleAt(시작 초) · idleR(모서리)." + REPLAY)
    add(borders)
    def lights(n, N):
        p = "lights"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "빛 띠 · 흐르는 선 · 둥둥 — 작은 생명감"))
        els.append(I(p, 110, 250, 540, 400, "media/drone-fire-wide.jpg", anim="zoom", shine=True))
        els.append(T(p, 110, 670, 540, 44, 'shine: true (그림)', fs=26, color=ORG, weight=800, font="mono", anim="fade"))
        els.append(T(p, 110, 716, 540, 100, "사진 위를 11초마다 빛줄기가 지나감 — 표지 · 대표 사진", fs=26, color=INK, weight=600, lh=1.4, anim="fade"))
        els.append(L(p, 720, 450, 460, 0, sw=8, anim="wipe", delay=0.3, idle="travel", idleC="232,89,12", idleP=3))
        els.append(T(p, 720, 360, 460, 60, "신고 → 출동", fs=34, color=NAVY, weight=800, align="center", anim="fade", delay=0.3))
        els.append(T(p, 720, 670, 460, 44, 'idle: "travel" (선)', fs=26, color=ORG, weight=800, font="mono", anim="fade", delay=0.3))
        els.append(T(p, 720, 716, 460, 100, "선 · 화살 위로 빛 점이 흐름 — 흐름 · 전달 · 순서", fs=26, color=INK, weight=600, lh=1.4, anim="fade", delay=0.3))
        els.append(dict(id=nid(p), type="icon", x=1350, y=290, w=300, h=300, name="경광등", color=ORG, sw=1.6, anim="pop", delay=0.6, idle="float", idleA=0.9, idleP=4))
        els.append(T(p, 1250, 670, 560, 44, 'idle: "float" (그림 · 아이콘)', fs=26, color=ORG, weight=800, font="mono", anim="fade", delay=0.6))
        els.append(T(p, 1250, 716, 560, 100, "둥둥 떠서 살짝 기울어짐 — 아이콘 · 작은 그림 · 캐릭터", fs=26, color=INK, weight=600, lh=1.4, anim="fade", delay=0.6))
        for nm, code, ds in [("사진 빛줄기", "image shine: true", "사진 위를 주기적으로 빛줄기가 지나감"), ("흐르는 빛 점", 'line idle: "travel"', "선 · 화살 위로 빛 점이 흐름"), ("둥둥", 'idle: "float"', "아이콘이 떠서 살짝 기울어짐")]: reg("시선 끌기", nm, code, ds, False)
        reg("시선 끌기", "빛 띠", 'idle: "shine"', "카드 · 막대 위로 빛 띠가 주기적으로 지나감", False)
        els += band(p, "생명감은 ‘아주 조금’ — 사람이 알아채기 직전 정도가 가장 고급스럽다", 1, y=880)
        return slide(p, els, light_bg(n), "[빛 · 선 · 둥둥] 그림 shine · 선 travel(3초 주기) · 아이콘 float(4초 주기).\n[그림] media/drone-fire-wide.jpg." + REPLAY)
    add(lights)
    def exits(n, N):
        p = "exit"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "사라지기 · 바꿔치기 — 버린 것은 화면에서도 치운다"))
        els.append(card(p, 110, 232, 1090, 758, anim="fade", dur=0.4))
        els.append(T(p, 160, 270, 990, 50, "보고 방식", fs=30, color=MUT, weight=700, anim="fade"))
        els.append(T(p, 160, 350, 990, 200, "말로 길게 설명", fs=72, color="#6B778C", weight=900, lh=1.2, anim="fade", exit=1, exitAnim="fall"))
        els.append(T(p, 160, 350, 990, 200, "<span style=\"color:#E8590C\">세 줄</span> 보고 양식", fs=72, color=NAVY, weight=900, lh=1.2, step=2, anim="mask"))
        els.append(T(p, 160, 600, 990, 60, "① 상황  ② 조치  ③ 요청", fs=40, color=INK, weight=700, step=3, anim="rise"))
        els.append(T(p, 160, 720, 990, 200, "클릭 1 = 옛 방식 떨어져 사라짐(fall) · 클릭 2 = 같은 자리에 새 방식 · 클릭 3 = 내용", fs=26, color=MUT, weight=600, lh=1.45, anim="fade", delay=0.4))
        els += info(p, "바꿔치기", 'exit: 1 · exitAnim: "fall"\n→ 같은 자리 step: 2', "‘이전 → 이후’, 오답 → 정답, 초안 → 수정안처럼 같은 자리에서 바뀌는 것을 보일 때.",
                    "사라지기 3종: fade(서서히) · fall(떨어짐 = 버림) · zoom(작아짐 = 줄어듦). 뜻에 맞춰 고르기.", "끝내기 효과 「밝기 변화」 · 다음 클릭에 나타내기")
        reg("시선 끌기", "사라지기", 'exit: n · exitAnim: "fade"·"fall"·"zoom"', "그 클릭에 서서히 · 떨어지며 · 작아지며 사라짐", False)
        reg("시선 끌기", "바꿔치기", "exit n + 같은 자리 step n+1", "같은 자리에서 옛것이 나가고 새것이 들어옴", False)
        return slide(p, els, light_bg(n), "[사라지기] 클릭 1 = 옛 글 fall 로 사라짐, 클릭 2 = 같은 자리에 새 글 mask, 클릭 3 = 세부." + REPLAY)
    add(exits)
    def pathd(n, N):
        p = "pathd"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "경로 따라 움직이기 — 동선 · 비행경로를 직접 그린다"))
        IX, IY, IW, IH = 110, 232, 1090, 613
        els.append(I(p, IX, IY, IW, IH, "media/drone-v5.jpg", radius=16, anim="fade"))
        P = lambda fx, fy: (round(IX + fx * IW), round(IY + fy * IH))
        a, b, c, d = P(.08, .86), P(.30, .20), P(.70, .10), P(.62, .42)
        route = "M%d %d C %d %d %d %d %d %d S %d %d %d %d" % (a + (P(.05, .40) + P(.18, .22)) + b + P(.62, -.02) + d)
        dw, dh = 230, 79
        els.append(dict(id=nid(p), type="image", x=d[0] - dw // 2, y=d[1] - dh // 2, w=dw, h=dh, src="media/dronecenter-drone-d.png", fit="contain", radius=0, step=1, anim="path", dur=3.2, path=route, pathTrail="#F4A261", shadow=True))
        e1, e2 = P(.97, .97), P(.80, .62)
        road = "M%d %d L %d %d L %d %d" % (e1 + P(.92, .70) + e2)
        els.append(dict(id=nid(p), type="icon", x=e2[0] - 38, y=e2[1] - 38, w=76, h=76, name="트럭", color="#5CD3FF", sw=2.8, step=2, anim="path", dur=2.0, path=road, pathTrail="#5CD3FF", shadow=True))
        els.append(T(p, IX, IY + IH + 22, IW, 110, "클릭 1 · 드론 정찰 경로(곡선 + 주황 자취)  ·  클릭 2 · 선착대 진입로(꺾인 선 + 하늘색 자취)<br>예시 그림 — 경로는 편집 화면에서 마우스로 그림", fs=24, color=MUT, weight=600, lh=1.45, anim="fade"))
        els += info(p, "경로 따라 움직이기", 'anim: "path" + path: "M x y C …"\n(+ pathTrail · pathRot)', "대피 동선 · 진입로 · 드론 비행경로 · 차량 이동처럼 ‘어디로 가는지’가 내용인 장.",
                    "편집 화면 [모션] 탭 → 「마우스로 경로 그리기」(끌면 곡선 · 점 찍으면 꺾은 선). 요소 가운데가 따라가고 끝점에 머묾.", "애니메이션 → 이동 경로 → 「사용자 지정 경로」로 직접 그림", new=True)
        reg("시선 끌기", "경로 따라 움직이기", 'anim: "path" + path(SVG 경로)', "요소가 그린 경로를 따라 움직이고 자취가 남음", True)
        return slide(p, els, light_bg(n), "[경로] 클릭 1 = 드론(오린 그림)이 곡선 경로를 3.2초에 따라 날고 주황 자취가 함께 그려짐. 클릭 2 = 차량 아이콘이 꺾인 도로를 2초에 진입(하늘색 자취).\n[설정] anim: path, path = 'M x y C … ' (장 기준 좌표, 요소 가운데 기준), pathTrail = 자취 색(true 면 강조색), pathRot = 진행 방향으로 돌기, dur = 걸리는 초.\n[그리기] 요소를 고르고 [모션] 탭 → 「마우스로 경로 그리기」. 끌면 부드러운 곡선, 점을 찍으면 꺾은 선(더블클릭 · Enter 로 끝, Esc 취소). 요소를 옮기면 경로도 함께 옮겨짐.\n[예시] 그림 · 경로는 효과를 보이려는 예시." + REPLAY)
    add(pathd)
    def pins(n, N):
        p = "pins"; els = chrome(n, N, "05  시선 끌기"); els.append(H1(p, "지도 핀 — 떨어져 꽂히고 파문이 퍼진다"))
        IX, IY, IW, IH = 110, 232, 1090, 613
        els.append(I(p, IX, IY, IW, IH, "media/drone-v5.jpg", radius=16, anim="fade"))
        PINS = [(.47, .30, "#FF4D3D", "화점"), (.78, .76, "#F4A261", "현장지휘소"), (.20, .78, "#5CD3FF", "드론 이착륙장")]
        for k, (fx, fy, c, t) in enumerate(PINS):
            px, py = round(IX + fx * IW), round(IY + fy * IH)
            els.append(dict(id=nid(p), type="icon", x=px - 45, y=py - 88, w=90, h=90, name="지도 핀", color=c, sw=2.6, step=k + 1, anim="pin", dur=1.0, shadow=True, sfx="tick", sfxVol=0.5))
            els.append(T(p, px + 34, py - 84, 30 + 27 * len(t.replace(" ", "")) + 8 * t.count(" "), 48, t, fs=26, color="#FFFFFF", weight=800, valign="middle", fill="rgba(6,16,31,.82)", radius=10, pad=10, lh=1.0, step=k + 1, anim="fade", delay=0.6))
        els.append(T(p, IX, IY + IH + 22, IW, 110, "클릭마다 핀 하나 — 화점 · 현장지휘소 · 드론 이착륙장(예시 그림 · 예시 위치)<br>핀이 꽂힐 때 「딸깍」 효과음(W3)도 함께", fs=24, color=MUT, weight=600, lh=1.45, anim="fade"))
        els += info(p, "핀 떨어지기 + 파문", 'anim: "pin"\n(지도 핀 아이콘 · 파문 색 pinC)', "출동 지점 · 후보지 · 화점 · 집결지처럼 ‘여기’를 지도 위에 찍을 때. 후보지 비교 장에 특히.",
                    "핀의 뾰족한 끝 = 요소 아래 가운데. 핀 끝을 지점에 맞춰 놓을 것. 한 장 5개 안팎.", "없음 — 「날아오기(위에서)」 + 「바운드」 + 원 도형 확대로 근사", new=True)
        reg("시선 끌기", "핀 떨어지기 + 파문", 'anim: "pin"', "핀이 떨어져 꽂히고 끝에서 고리 두 개가 퍼짐", True)
        return slide(p, els, light_bg(n), "[지도 핀] 클릭 1~3 = 화점(빨강) · 현장지휘소(주황) · 드론 이착륙장(하늘) 핀이 차례로 떨어져 꽂히고 파문이 퍼짐. 이름표는 0.6초 늦게. 핀마다 「딸깍」 효과음.\n[예시] 그림 · 위치는 효과를 보이려는 예시." + REPLAY)
    add(pins)

    # ================= 06 살아 있는 배경 · AI 모션 =================
    add(section(5))
    def kb(n, N):
        p = "kb"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션"); els.append(H1(p, "켄 번스 — 멈춘 사진을 천천히 밀고 당긴다"))
        K = [("zoom-in", "천천히 다가가기", "media/mci-cover-bus.jpg"), ("pan-left", "왼쪽으로 흐르기", "media/drone-fire-wide.jpg"), ("rise", "위로 떠오르기", "media/indoor-scene.jpg")]
        for k, (code, nm, src) in enumerate(K):
            x = 110 + k * 576
            els.append(I(p, x, 240, 556, 440, src, anim="fade", delay=0.1 * k, kb=code, kbSpeed=2.2, kbAmt=1.6))
            els.append(T(p, x, 700, 556, 44, '%s · kb: "%s"' % ({"zoom-in": "B1", "pan-left": "B3", "rise": "B5"}[code], code), fs=26, color=ORG, weight=800, font="mono", anim="fade", delay=0.1 * k))
            els.append(T(p, x, 748, 556, 44, nm, fs=30, color=NAVY, weight=800, anim="fade", delay=0.1 * k))
            reg("배경 · AI 모션", "켄 번스 · " + nm, 'kb: "%s" (그림) · bg.motion (배경)' % code, "사진이 천천히 " + nm, False)
            if code == "rise":
                for nm2, cd2, c2 in [("천천히 물러나기", "B2", "zoom-out"), ("오른쪽으로 흐르기", "B4", "pan-right"), ("아래로 내려가기", "B6", "fall")]:
                    reg("배경 · AI 모션", "켄 번스 · " + nm2, 'kb: "%s" (그림) · bg.motion (배경)' % c2, "사진이 천천히 " + nm2 + " — 위 장과 같은 방식", False, cd2)
        els.append(T(p, 110, 800, 1700, 70, "그 밖에 B2 zoom-out(물러나기) · B4 pan-right · B6 fall · 속도 kbSpeed · 크기 kbAmt — 장 배경은 bg.motion · speed · amt", fs=26, color=MUT, weight=600, lh=1.4, anim="fade", delay=0.4))
        els += band(p, "사진이 있는 모든 장의 기본 — 움직임은 ‘느끼지 못할 만큼’ 느리게(이 장은 보이려고 2.2배 빠르게)", 1, y=896)
        return slide(p, els, light_bg(n), "[켄 번스] 그림 요소 kb(zoom-in · zoom-out · pan-left · pan-right · rise · fall) · kbSpeed · kbAmt. 장 배경은 bg.motion · speed · amt.\n[주의] 문서 · 표 그림에는 쓰지 않음(가장자리가 잘림).\n[그림] mci-cover-bus · drone-fire-wide · indoor-scene." + REPLAY)
    add(kb)
    def cine(n, N):
        p = "cine"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션"); els.append(H1(p, "시네마그래프 — 사진 속 비 · 경광등만 움직인다"))
        fx = [{"t": "rain", "a": 0.55, "s": 1.1}, {"t": "beacon", "x": 44, "y": 19, "r": 3.2, "c": "red", "a": 0.95, "s": 0.8},
              {"t": "beacon", "x": 46.5, "y": 19, "r": 3.2, "c": "blue", "a": 0.95, "s": 0.8, "d": 0.4}, {"t": "beacon", "x": 33, "y": 18, "r": 2.6, "c": "red", "a": 0.9, "s": 0.7, "d": 0.2},
              {"t": "beacon", "x": 64, "y": 13, "r": 2.6, "c": "red", "a": 0.9, "s": 0.7, "d": 0.6}, {"t": "glint", "x": 50, "y": 82, "r": 60, "h": 14, "n": 30, "c": "white", "a": 0.6}]
        els.append(I(p, 110, 232, 1090, 613, "media/mci-cover-bus.jpg", anim="fade", fx=fx, kb="zoom-in", kbAmt=0.5))
        els.append(T(p, 110, 870, 1090, 110, '그림 요소 fx: rain(비) · beacon(경광등) red · blue · glint(젖은 바닥 반짝임)', fs=26, color=INK, weight=600, lh=1.45, anim="fade", delay=0.3))
        els += info(p, "시네마그래프", 'fx: [{t:"rain"}, {t:"beacon", x, y, c}]', "AI 로 만든 사진 · 실제 현장 사진을 ‘살아 있는’ 장면으로. 영상보다 가볍고 글자를 얹기 쉬움.",
                    "그림 속 실제 불빛 · 연기 자리에 정확히 놓기(%). 한 장 12개 안팎까지.", "없음 — 짧은 영상으로 만들어 넣어야 함")
        for t, ds in [("rain", "비"), ("beacon", "경광등 깜빡임"), ("glow", "불빛 일렁임"), ("smoke", "연기"), ("embers", "불티 · 먼지"), ("sweep", "빛줄기 한 번")]:
            reg("배경 · AI 모션", "시네마그래프 · " + ds, 'fx t: "%s"' % t, "그림 위 " + ds + " — 그림 기준 % 자리", False)
        return slide(p, els, light_bg(n), "[시네마그래프] 빗속 다수사상자 현장 그림 위에 비 · 경광등 4개(빨강 · 파랑 번갈아) · 젖은 바닥 반짝임.\n[원리] 그림 요소 fx 의 x · y · r 은 그림 기준 %라서 그림과 함께 움직인다(kb 와 같이 씀).\n[그림] media/mci-cover-bus.jpg." + REPLAY)
    add(cine)
    def fire(n, N):
        p = "fire"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션"); els.append(H1(p, "불 · 연기 · 불티 — 화재 사진에 열기를 얹는다"))
        fx = [{"t": "glow", "x": 58, "y": 32, "r": 14, "c": "fire", "a": 0.9, "s": 1.2}, {"t": "glow", "x": 82, "y": 30, "r": 10, "c": "fire", "a": 0.8, "s": 1.0, "d": 0.5},
              {"t": "glow", "x": 40, "y": 50, "r": 8, "c": "fire", "a": 0.7, "s": 1.3, "d": 0.3}, {"t": "smoke", "x": 50, "y": 10, "r": 30, "a": 0.5, "s": 0.6},
              {"t": "smoke", "x": 80, "y": 8, "r": 24, "a": 0.4, "s": 0.5, "d": 1.5}, {"t": "embers", "x": 60, "y": 60, "r": 50, "c": "fire", "n": 22, "a": 0.8},
              {"t": "sweep", "d": 1.0, "a": 0.25}]
        els.append(I(p, 110, 232, 1090, 613, "media/drone-fire-wide.jpg", anim="fade", fx=fx, kb="zoom-in", kbAmt=0.5))
        els.append(T(p, 110, 870, 1090, 110, "glow(불빛 일렁임) ×3 · smoke(연기) ×2 · embers(불티 22개) · sweep(빛줄기)", fs=26, color=INK, weight=600, lh=1.45, anim="fade", delay=0.3))
        els += info(p, "불 · 연기 · 불티", 'fx t: "glow" · "smoke"\n· "embers"', "화재 사례 · 장 구분 · 표지. 정지 사진을 ‘지금 타고 있는’ 장면으로.",
                    "실제 사고 사진에 효과를 더하면 사실 왜곡 — 생성 그림 · 재현 그림에만, 실제 사진은 그대로.", "없음 — 짧은 영상으로 만들어 넣어야 함")
        return slide(p, els, light_bg(n), "[불 · 연기] 불길 자리 3곳에 glow, 위로 smoke 2개, 불티 22개, 빛줄기.\n[판단] 실제 사고 사진에는 불 · 연기 효과를 얹지 않는 것을 권장(자료의 사실성).\n[그림] media/drone-fire-wide.jpg(생성 그림)." + REPLAY)
    add(fire)
    def lightfx(n, N):
        p = "lfx"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션"); els.append(H1(p, "밝은 장 배경 — 글 뒤에서 아주 옅게 숨 쉬는 7가지"))
        L7 = [("aura", "색 번짐", 14, 30), ("ring", "퍼지는 고리", 36, 30), ("dots", "점 격자", 58, 30), ("orbit", "도는 계측 고리", 80, 30),
              ("flow", "흐르는 등고선 띠", 14, 62), ("dust", "떠다니는 입자", 36, 62), ("shine", "지나가는 빛 띠", 58, 62)]
        for k, (code, nm, x, y) in enumerate(L7):
            els.append(T(p, round(1920 * x / 100) - 150, round(1080 * y / 100) + 90, 300, 90, nm + "<br><span style=\"color:#E8590C\">" + code + "</span>", fs=26, color=NAVY, weight=800, align="center", lh=1.3, fill="#FFFFFF", radius=12, pad=8, alpha=0.92, anim="fade", delay=0.08 * k))
            reg("배경 · AI 모션", "밝은 배경 · " + nm, 'bg.fx t: "%s"' % code, "밝은 장 글 뒤에서 " + nm, False)
        els.append(T(p, 1310, 670, 500, 300, "이 장의 배경에 일곱 가지를 모두 보이게 진하게 깔았다. 실제 교안은 세기 a 0.2~0.35 로 2~3개만.", fs=26, color=INK, weight=600, lh=1.5, fill="#FFFFFF", radius=14, pad=20, alpha=0.95, anim="fade", delay=0.6))
        fx = [{"t": "aura", "x": 14, "y": 30, "r": 22, "c": "orange", "a": 0.9}, {"t": "ring", "x": 36, "y": 30, "r": 16, "c": "orange", "a": 1},
              {"t": "dots", "x": 58, "y": 30, "r": 16, "c": "navy", "a": 1}, {"t": "orbit", "x": 80, "y": 30, "r": 16, "c": "sky", "a": 1, "s": 1.4},
              {"t": "flow", "y": 56, "r": 16, "c": "sky", "a": 1}, {"t": "dust", "x": 36, "y": 62, "r": 22, "c": "navy", "n": 26, "a": 1}, {"t": "shine", "a": 1}]
        return slide(p, els, {"src": WBG, "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.6, "amt": 0.5, "fx": fx},
                     "[밝은 배경 fx] aura · ring · dots · orbit · flow · dust · shine — 색 navy · orange · sky. 이 장은 보이려고 세기(a)를 0.9~1 로 올림.\n[기준] 드론 · 보고 교안의 밝은 장: aura 2개 + dots + flow(아래 띠, 제목 뒤 금지) + orbit + dust + shine 을 장마다 자리만 바꿔 아주 옅게." + REPLAY)
    add(lightfx)
    def coverg(n, N):
        p = "coverg"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션", dark=True)
        els.append(S(p, 0, 0, 1000, 1080, "#04101F", shape="rect", radius=0, alpha=0.55, anim="fade"))
        els.append(T(p, 110, 150, 860, 90, "표지급 — 오린 층 · 탐색등 · 조준선", fs=48, color="#FFFFFF", weight=900, lh=1.2, anim="blur"))
        R = [("layer", "오린 층", "그림에서 오려 낸 PNG(드론)가 날아 들어와 제자리 비행"), ("beam", "탐색등", "흔들리는 빛기둥(층 안에 둠)"),
             ("scan", "조준선", "위→아래로 훑는 조준선"), ("glint", "반짝임", "물결 · 도시 불빛(k: line · dot)"), ("vkb", "AI 영상 배경", "영상 + 켄 번스 + fx 를 함께")]
        for k, (code, nm, ds) in enumerate(R):
            y = 290 + k * 130
            els.append(T(p, 110, y, 220, 52, code, fs=30, color="#F4A261", weight=800, font="mono", step=k + 1 if k else 0, anim="left"))
            els.append(T(p, 340, y, 640, 52, nm, fs=32, color="#FFFFFF", weight=800, step=k + 1 if k else 0, anim="left"))
            els.append(T(p, 340, y + 50, 640, 44, ds, fs=24, color="#C9D3E3", weight=600, step=k + 1 if k else 0, anim="left"))
            reg("배경 · AI 모션", nm, ('bg.fx t: "%s"' % code) if code != "vkb" else "bg.src: mp4 + poster + vkb: true", ds, False)
        els.append(T(p, 110, 930, 880, 50, "오린 층 아래 배경은 그 물체를 지운 판을 따로(…-d.jpg + …-d.png)", fs=24, color="#93A4BC", weight=600, anim="fade", delay=0.5))
        bg = dict(build_cover_bg())
        return slide(p, els, bg, "[표지급] 드론 전문교육기관 보고 교안 표지 그대로: AI 영상(vkb) + 오린 드론 층(layer: ax · ay = 날아올 출발 자리, az = 출발 크기) + 층 안의 탐색등(beam) · 경광등 + 조준선(scan) + 도시 불빛(glint).\n클릭 1~4 = 설명 한 줄씩." + REPLAY, tr="fade")
    add(coverg)
    def video(n, N):
        p = "video"; els = chrome(n, N, "06  살아 있는 배경 · AI 모션"); els.append(H1(p, "AI 영상 — 그림 자리에 소리 없는 반복 영상"))
        els.append(I(p, 110, 232, 1090, 613, "media/dronecenter-v-fire.jpg", vsrc="media/dronecenter-v-fire.mp4", anim="fade"))
        els.append(T(p, 110, 870, 1090, 110, "그림 요소 vsrc(mp4) + src(첫 화면 그림) — 그 장이 열릴 때만 재생, 넘기면 멈춤", fs=26, color=INK, weight=600, lh=1.45, anim="fade", delay=0.3))
        els += info(p, "AI 영상", 'image src: 포스터.jpg\n+ vsrc: 영상.mp4', "표지 · 장 구분 · 사례 장면. 사진 한 장으로 말하기 어려운 ‘움직임’(연기 확산 · 드론 비행).",
                    "1080p · 2.5Mbps 안팎 · faststart · 5~8초 반복. 만들 때는 시안(Hailuo) → 확정 장면만 고급 모델(사용자 규칙).", "삽입 → 비디오 → 「자동 실행 · 반복」")
        reg("배경 · AI 모션", "AI 영상(그림 자리)", "image vsrc: mp4 + src: 포스터", "소리 없는 반복 영상 — 그 장에서만 재생", False)
        return slide(p, els, light_bg(n), "[AI 영상] media/dronecenter-v-fire.mp4(드론 교안 영상) — 포스터 그림을 먼저 보이고 영상으로 바뀜.\n[제작 규칙] Higgsfield 영상은 1단계 시안 Minimax Hailuo 2.3 → 사용자가 「확정」한 장면만 Cinematic Studio 3.0 · Seedance 2.5, 생성 전 크레딧 · 잔액을 먼저 알리고 승인 후 생성(사용자 지침).\n[파일] CLAUDE.md 영상 기준: 1080p 2.5Mbps 안팎 · faststart." + REPLAY)
    add(video)

    # ================= 07 장 넘김 · 모핑 =================
    add(section(6))
    def trs(n, N):
        p = "trs"; els = chrome(n, N, "07  장 넘김 · 모핑"); els.append(H1(p, "장 넘김 9가지 — 뜻에 맞춰 하나를 정해 끝까지"))
        keys = ["fade", "slide", "up", "cover", "wipe", "zoom", "blur", "morph", "none"]
        for k, key in enumerate(keys):
            x = 110 + (k % 3) * 576; y = 232 + (k // 3) * 256
            els.append(card(p, x, y, 556, 236, stroke=ORG if key == "morph" else LINE, sw=3 if key == "morph" else 2, anim="rise", delay=0.06 * k))
            els.append(T(p, x + 24, y + 18, 220, 40, TCODE[key] + " · " + key, fs=24, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=ORG if key == "morph" else NAVY, radius=20, pad=0, lh=1.0, anim="rise", delay=0.06 * k))
            els.append(T(p, x + 24, y + 74, 508, 52, TRN[key][0], fs=36, color=NAVY, weight=800, anim="rise", delay=0.06 * k))
            els.append(T(p, x + 24, y + 134, 508, 86, TRN[key][1], fs=26, color=INK, weight=500, lh=1.4, anim="rise", delay=0.06 * k))
            reg("장 넘김", TRN[key][0], 'tr: "%s"' % key, TRN[key][1], False)
        return slide(p, els, light_bg(n), "[장 넘김] 교안 transition = 기본, 장의 tr = 그 장으로 들어올 때. 이 교안의 구역 표지 10장이 각기 다른 장 넘김으로 들어온다(오른쪽 아래 글로 표시).\n[PPT] 내보내기에 장 넘김은 옮겨진다(ts/pptx.js). 모핑 → PPT 「모핑」.", tr="cover")
    add(trs)
    def morph_a(n, N):
        p = "mz1"; els = chrome(n, N, "07  장 넘김 · 모핑"); els.append(H1(p, "모핑 ① 돋보기 — 다음 장에서 이 화면이 커진다"))
        els.append(dict(id="mzimg", type="image", x=110, y=232, w=1090, h=613, src="media/mci-xvr-room.jpg", fit="cover", radius=14, anim="fade"))
        sx = 110 + 0.49 * 1090; sy = 232 + 0.03 * 613
        els.append(dict(id="mzbox", type="shape", x=round(sx - 6), y=round(sy - 4), w=round(0.51 * 1090), h=round(0.39 * 613), shape="round", fill="none", stroke=ORG, sw=5, radius=12, html="", step=1, anim="zoom", emph="pulse"))
        els += info(p, "모핑 · 돋보기", '장 복제 → 그림을 크게\n(같은 id) + tr: "morph"', "사진 · 도면 · 화면의 한 부분을 ‘들어가서’ 보여 줄 때. 확대가 이어져 위치를 잃지 않음.",
                    "두 장의 그림 id 가 같아야 이어짐(장을 복제하면 같음). 확대한 그림은 해상도가 낮아질 수 있음.", "장 복제 → 그림 크기만 키움 → 전환 「모핑」")
        reg("장 넘김", "모핑 · 돋보기", "같은 id 그림을 다음 장에서 크게 + tr morph", "한 부분으로 미끄러지듯 확대", False)
        return slide(p, els, light_bg(n), "[모핑 ①] 클릭 1 = 볼 곳에 주황 테두리(두근). 다음 장으로 넘기면 그림과 테두리가 그 자리에서 화면 가득 커진다.")
    add(morph_a)
    def morph_b(n, N):
        p = "mz2"; els = []
        W = 3765; Hh = round(W / 1.777)
        els.append(dict(id="mzimg", type="image", x=-1845, y=-4, w=W, h=Hh, src="media/mci-xvr-room.jpg", fit="cover", radius=0))
        els.append(dict(id="mzbox", type="shape", x=10, y=50, w=1900, h=820, shape="round", fill="none", stroke=ORG, sw=6, radius=12, html=""))
        els.append(S(p, 0, 870, 1920, 210, "#04101F", shape="rect", radius=0, alpha=0.9, anim="fade", delay=0.6))
        els.append(T(p, 110, 890, 1700, 60, "② 확대 — 상황판의 두 화면이 한눈에", fs=40, color="#FFFFFF", weight=800, anim="rise", delay=0.8))
        els.append(T(p, 110, 950, 1700, 50, "앞 장의 그림 · 테두리와 id 가 같아 자리 · 크기가 이어 움직였다(tr: \"morph\")", fs=26, color="#C9D3E3", weight=600, anim="rise", delay=0.9))
        els += [e for e in chrome(n, N, "07  장 넘김 · 모핑", dark=True) if e["id"] in ("fp", "fb")]
        return slide(p, els, {"fill": "#04101F"}, "[모핑 ②] 앞 장의 그림(mzimg)을 3765×2116 으로 키워 화면 부분이 화면 가득 차게 함 — 모핑으로 이어 움직인다.\n[되돌아가기] ← 를 누르면 다시 작아진다.")
    add(morph_b)
    CARDS = [("mc1", "드론", "공중 정찰"), ("mc2", "XVR", "가상 지휘"), ("mc3", "보고", "세 줄 양식"), ("mc4", "안전", "통제선")]
    def morph_c(n, N):
        p = "mr1"; els = chrome(n, N, "07  장 넘김 · 모핑"); els.append(H1(p, "모핑 ② 재배치 — 넷 중 하나가 주인공이 된다"))
        for k, (i, t, d) in enumerate(CARDS):
            x = 110 + k * 431
            els.append(dict(id=i, type="shape", x=x, y=300, w=411, h=420, shape="round", fill=NAVY if k != 1 else ORG, radius=22, html="", anim="rise", delay=0.08 * k))
            els.append(dict(id=i + "t", type="text", x=x + 30, y=330, w=351, h=80, html=t, fs=48, color="#FFFFFF", weight=900, lh=1.2, anim="rise", delay=0.08 * k))
            els.append(dict(id=i + "d", type="text", x=x + 30, y=420, w=351, h=50, html=d, fs=28, color="#E6ECF5", weight=600, lh=1.3, anim="rise", delay=0.08 * k))
        els.append(T(p, 110, 780, 1700, 100, "다음 장: 둘째 칸(XVR)이 왼쪽에 크게, 나머지는 오른쪽으로 작게 — 같은 id 라 미끄러지듯 자리를 바꾼다", fs=28, color=INK, weight=600, lh=1.45, anim="fade", delay=0.5))
        reg("장 넘김", "모핑 · 재배치", "장 복제 → 칸 자리 · 크기만 바꿈 + tr morph", "카드가 미끄러지듯 자리를 바꿈", False)
        return slide(p, els, light_bg(n), "[모핑 ② 재배치 1/2] 네 칸이 같은 급으로 보인다. 다음 장에서 XVR 칸만 커진다.")
    add(morph_c)
    def morph_d(n, N):
        p = "mr2"; els = chrome(n, N, "07  장 넘김 · 모핑"); els.append(H1(p, "모핑 ② 재배치 — 주인공을 키우고 나머지는 곁으로"))
        pos = {"mc2": (110, 240, 1100, 640), "mc1": (1250, 240, 560, 200), "mc3": (1250, 460, 560, 200), "mc4": (1250, 680, 560, 200)}
        for k, (i, t, d) in enumerate(CARDS):
            x, y, w, h = pos[i]; big = i == "mc2"
            els.append(dict(id=i, type="shape", x=x, y=y, w=w, h=h, shape="round", fill=NAVY if not big else ORG, radius=22, html=""))
            els.append(dict(id=i + "t", type="text", x=x + 30, y=y + (40 if big else 24), w=w - 60, h=120 if big else 70, html=t, fs=96 if big else 44, color="#FFFFFF", weight=900, lh=1.2))
            els.append(dict(id=i + "d", type="text", x=x + 30, y=y + (170 if big else 100), w=w - 60, h=60 if big else 50, html=d, fs=40 if big else 28, color="#E6ECF5", weight=600, lh=1.3))
        els.append(T(p, 150, 560, 1020, 280, "가상재난 지휘훈련 —<br>이 장의 주제를 크게, 다른 셋은<br>‘지금은 곁가지’로 남겨 둠", fs=36, color="#FFFFFF", weight=700, lh=1.45, anim="fade", delay=0.9))
        return slide(p, els, light_bg(n), "[모핑 ② 재배치 2/2] 앞 장과 id 가 같은 칸 네 개(mc1~mc4)와 그 글이 새 자리 · 크기로 미끄러진다. 글 크기도 함께 커짐.")
    add(morph_d)

    # ================= 08 장치 · 누르기 =================
    add(section(7))
    def gauge(n, N):
        p = "gauge"; els = chrome(n, N, "08  장치 · 누르기"); els.append(H1(p, "살아 있는 장치 — 바늘이 돌고, 클릭에 답이 뜬다"))
        els.append(S(p, 110, 232, 1090, 758, NAVY, radius=18, anim="fade"))
        els.append(dict(id="wgdemo", type="widget", kind="gauge", x=405, y=290, w=500, h=500, anim="zoom", dur=0.7, value=150, max=300, red=80, green=270, ans=1))
        els.append(T(p, 150, 830, 1010, 120, "압력계 150 bar — 클릭 1번에 숫자 공개 · 80 아래면 빨간 구간이 깜빡임", fs=28, color="#E6ECF5", weight=600, align="center", lh=1.45, anim="fade", delay=0.6))
        els += info(p, "장치 · 압력계", 'type: "widget"\nkind: "gauge" · "airtime" · "rotation"', "계기 읽기 · 계산 · 실습 회전표처럼 ‘보여 주며 묻는’ 장. 공기호흡기 교안에서 씀.",
                    "장치는 새로 만들 때 엔진에 넣어야 함 — 필요한 장치를 말하면 만들어 넣음.", "없음 — 그림으로 굳어 내보내짐")
        reg("장치 · 누르기", "압력계 · 계산기 · 회전표", 'widget kind: "gauge" · "airtime" · "rotation"', "발표 중 바늘이 돌고 값이 바뀌는 장치", False)
        return slide(p, els, light_bg(n), "[장치] 공기호흡기 교안의 압력계(gauge) — 바늘이 0에서 150 으로 돌고 살짝 떨림, 클릭 1 = 숫자 공개(ans: 1).\n그 밖의 장치: airtime(공기 사용시간 계산) · rotation(실습 회전 시계) · rail." + REPLAY)
    add(gauge)
    def links(n, N):
        p = "links"; els = chrome(n, N, "08  장치 · 누르기"); els.append(H1(p, "누르면 이동 — 목차 · 단추 · 되돌아오기"))
        B = [("slide:sB", "글자 강조로 가기"), ("slide:sC", "숫자로 가기"), ("slide:dict1", "지시어 사전으로 가기")]
        for k, (lk, t) in enumerate(B):
            y = 270 + k * 150
            els.append(S(p, 110, y, 640, 120, ORG if k == 0 else NAVY, html=t + "  →", fs=34, color="#FFFFFF", radius=60, link=lk, anim="rise", delay=0.1 * k, idle="ripple" if k == 0 else None, idleC="232,89,12", idleP=3))
        els.append(T(p, 110, 760, 1060, 200, "요소마다 link: slide:<장 id> · next · prev · first · last · url:<주소>. 발표 화면에서 누르면 이동(첫 칸은 물결 ripple 로 ‘누르세요’).", fs=26, color=INK, weight=600, lh=1.45, anim="fade", delay=0.4))
        els += info(p, "누르면 이동", 'link: "slide:sC"\n· next · prev · url:…', "목차 · 부록 질의 · 퀴즈 답 · 영상 사이트 열기. 질문에 따라 순서를 바꿔 발표할 때.",
                    "되돌아올 단추(link: prev 또는 목차)를 함께 둘 것. 인쇄 · PDF 에서는 눌러지지 않음.", "삽입 → 링크 → 「이 문서」의 슬라이드")
        reg("장치 · 누르기", "누르면 이동", 'link: "slide:<id>" · next · prev · url:', "누르면 그 장 · 주소로 이동", False)
        return slide(p, els, light_bg(n), "[링크] 세 단추를 누르면 각 구역 · 사전으로 이동한다(실제로 동작).")
    add(links)
    def sfxd(n, N):
        p = "sfxd"; els = chrome(n, N, "08  장치 · 누르기"); els.append(H1(p, "효과음 — 나타나는 순간 소리가 난다"))
        SF = [("siren", "사이렌 · 경보음", "출동 · 상황 발생 장"), ("radio", "무전", "무전 내용 · 지령"), ("ding", "딩", "정답 · 완료 · 알림"), ("buzz", "부저", "오답 · 금지"),
              ("whoosh", "휙", "장면 전환 · 빠른 이동"), ("tick", "딸깍", "핀 · 체크 · 작은 등장"), ("drum", "두둥", "정답 공개 · 결과 발표")]
        for k, (code, nm, use) in enumerate(SF):
            x = 110 + (k % 4) * 272; y = 236 + (k // 4) * 300; W = 256
            if k >= 4: x += 136
            els.append(card(p, x, y, W, 280, step=k + 1, anim="pop", sfx=code))
            els.append(T(p, x + 20, y + 22, W - 40, 40, code, fs=24, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, step=k + 1, anim="pop"))
            els.append(T(p, x + 20, y + 84, W - 40, 100, nm, fs=34, color=NAVY, weight=900, lh=1.25, step=k + 1, anim="pop"))
            els.append(T(p, x + 20, y + 190, W - 40, 80, use, fs=24, color=MUT, weight=600, lh=1.35, step=k + 1, anim="pop"))
        els.append(T(p, 110, 850, 1090, 110, "클릭마다 카드 하나 + 그 소리. 소리는 발표 화면 음량을 따름(M = 끄기 · 켜기, − / + = 크기)", fs=24, color=MUT, weight=600, lh=1.45, anim="fade"))
        els += info(p, "효과음", 'sfx: "siren" 등 7가지\n(+ sfxAt · sfxVol)', "출동 상황 · 무전 · 퀴즈 정답/오답 · 결과 발표처럼 소리가 내용을 살릴 때. 나타날 때(기본) 또는 강조 클릭에(sfxAt: \"emph\").",
                    "강의실 스피커 · 음량 먼저 확인. 한 교안에 몇 번만 — 장마다 쓰면 소음. 소리 파일 없이 브라우저가 만들어 냄.", "삽입 → 오디오 → 「클릭 시 재생」(소리 파일 필요)", new=True)
        reg("장치 · 누르기", "효과음", 'sfx: siren · radio · ding · buzz · whoosh · tick · drum', "요소가 나타나는 순간(또는 강조 클릭에) 소리 — 파일 없이 합성", True)
        return slide(p, els, light_bg(n), "[효과음] 클릭 1~7 = 사이렌 · 무전 · 딩 · 부저 · 휙 · 딸깍 · 두둥이 카드와 함께 울림. 소리 크기는 요소의 sfxVol(0~1, 기본 0.6) × 발표 화면 음량.\n[원리] Web Audio 로 그 자리에서 합성 — 소리 파일을 받지 않음. 빠르게 지나간 단계 · 뒤로 넘어온 장에서는 울리지 않음.\n[확인 필요] 강의실 스피커로는 들어 보지 못함." + REPLAY)
    add(sfxd)

    # ================= 09 조합 레시피 =================
    add(section(8))
    def recipe(sid, title, rows, notes, cmd):
        def f(n, N):
            p = sid; els = chrome(n, N, "09  조합 레시피"); els.append(H1(p, title))
            for k, (lay, eff, why) in enumerate(rows):
                y = 236 + k * 112
                els.append(card(p, 110, y, 1700, 100, step=k + 1, anim="left"))
                els.append(T(p, 130, y + 26, 48, 48, str(k + 1), fs=26, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=24, pad=0, lh=1.0, step=k + 1, anim="pop"))
                els.append(T(p, 200, y + 10, 360, 80, lay, fs=30, color=NAVY, weight=800, valign="middle", lh=1.25, step=k + 1, anim="left"))
                els.append(T(p, 580, y + 10, 620, 80, eff, fs=26, color=ORG, weight=800, font="mono", valign="middle", lh=1.3, step=k + 1, anim="left"))
                els.append(T(p, 1220, y + 10, 570, 80, why, fs=24, color=INK, weight=500, valign="middle", lh=1.35, step=k + 1, anim="left"))
            els.append(S(p, 110, 236 + len(rows) * 112 + 10, 1700, 96, NAVY, radius=16, step=len(rows) + 1, anim="wipe"))
            els.append(T(p, 140, 236 + len(rows) * 112 + 10, 1640, 96, "지시: “" + cmd + "”", fs=28, color="#FFFFFF", weight=700, valign="middle", lh=1.35, step=len(rows) + 1, anim="fade", delay=0.3))
            reg("조합 레시피", title.split(" — ")[0], "아래 지시 문장 그대로", cmd, False)
            return slide(p, els, light_bg(n), notes)
        return f
    add(recipe("rc1", "표지 레시피 — 여섯 겹으로 쌓는다", [
        ("바탕", 'AI 영상 vkb · kb zoom-out', "영상이 천천히 물러나며 깊이감"), ("살아 있는 효과", "beacon · glint · dust · sweep", "그림 속 실제 불빛 자리에만"),
        ("오린 층", "layer + beam · scan", "주인공(드론 · 차량)이 날아 들어옴"), ("머리말", "scramble", "짧은 영문 · 기관 이름 해독"),
        ("제목", "chars + metal silver", "글자가 서고 금속 빛이 흐름"), ("부제 · 정보", "mask → left 순차", "단정하게 마무리")],
        "[표지 레시피] 이 교안 1장 표지가 이 레시피 그대로다. 클릭마다 한 겹씩 설명, 마지막에 지시 문장.", "표지를 표지 레시피로 — 드론 영상 + 오린 층, 제목은 글자마다 + 은색 금속, 머리말은 해독"))
    add(recipe("rc2", "핵심 숫자 장 레시피 — 숫자 하나에 시선을 모은다", [
        ("제목", 'blur', "판단이 담긴 한 문장"), ("숫자", "pop + data-count", "튀어나오며 0부터 셈"),
        ("단위 · 기준", "fade (delay 0.4)", "숫자 다음에 조용히"), ("근거 막대", "wipe dur 1.3 + shine", "숫자와 같은 1.3초로 차오름"),
        ("강조", "emph glow (클릭)", "말하는 순간 한 번 빛남"), ("결론 띠", "wipe (마지막 클릭)", "그래서 무엇을 — 한 줄")],
        "[숫자 레시피] 업무보고 교안의 숫자 장 기본형.", "○장을 핵심 숫자 장으로 — 숫자는 튀어나오며 카운트, 막대는 1.3초 닦아내기, 마지막 클릭에 결론 띠"))
    def bandr(n, N):
        p = "rc3"; els = chrome(n, N, "09  조합 레시피"); els.append(H1(p, "결론 띠 레시피 — 모든 내용 장의 마지막 클릭"))
        els.append(card(p, 110, 236, 1700, 560, anim="fade"))
        els.append(T(p, 160, 280, 1600, 60, "내용(카드 · 표 · 그래프)은 클릭으로 하나씩 …", fs=32, color=MUT, weight=700, anim="fade"))
        for k in range(3):
            els.append(card(p, 160 + k * 540, 380, 520, 360, step=k + 1, anim="rise"))
            els.append(T(p, 190 + k * 540, 410, 460, 300, ["근거 ①", "근거 ②", "근거 ③"][k], fs=40, color=NAVY, weight=800, step=k + 1, anim="rise"))
        els.append(S(p, 110, 830, 1700, 110, ORG, radius=16, step=4, anim="wipe", dur=0.7, idle="shine", idleA=0.6, idleP=7, idleAt=1))
        els.append(T(p, 150, 830, 1620, 110, "그래서 — 이번에 정해 주실 것은 하나입니다", fs=40, color="#FFFFFF", weight=900, valign="middle", step=4, anim="fade", delay=0.35))
        reg("조합 레시피", "결론 띠", "주황 띠 wipe 0.7 + 글 fade 0.35 늦춤 + shine", "그 장의 마지막 클릭 — 결론 한 줄", False)
        return slide(p, els, light_bg(n), "[결론 띠] 클릭 1~3 = 근거 카드, 클릭 4 = 주황 띠가 왼쪽부터 닦아내며(0.7초) 깔리고, 0.35초 뒤 글, 1초 뒤부터 빛 띠(shine)가 7초마다 지나감.\n[기준] 드론 교안 품질 기준: 한 장 = 메시지 하나, 맨 아래 결론 띠(주황) 한 줄." + REPLAY)
    add(bandr)
    CR = [("C1", "시네마틱 표지", "B1 + F7 ×2 + F11 + F8 + F10 + F13 · 제목 A11 · 선 A8", "1장 표지 = 「표지 레시피」"),
          ("C2", "결론 먼저", "제목 A9 → 결론 카드 A1 → 핵심 숫자 N1 + E3 한 번", "보고 첫 내용 장"),
          ("C3", "현재 → 개선", "현재 A4 → 클릭에 X2 로 떨어지고 개선 A7 (X4)", "전과 후 · 바꾸는 안"),
          ("C4", "단계 흐름", "단계 카드 A4 차례로 + 사이 화살표 A8", "절차 · 추진 단계"),
          ("C5", "질문 → 정답 공개", "질문 A9 → 클릭에 정답 A7 + N1 → E1", "퀴즈 · 첫 질문 장"),
          ("C6", "고른 하나만 남기기", "나머지 X1 → 남은 것 E3 (스포트라이트 G1 과 짝)", "선택지 중 정답 · 결정안"),
          ("C7", "확대해서 자세히", "장 복제 → 다음 장에서 크게 + T8 (= T10 돋보기)", "사진 · 도면 일부"),
          ("C8", "현장 사진 브리핑", "사진 B1 + 실제 불빛 F1 · F2, 글은 어두운 면에 A1", "사고 · 훈련 사진 장")]
    def recipes8(n, N):
        p = "rc8"; els = chrome(n, N, "09  조합 레시피"); els.append(H1(p, "조합 C1~C8 — 자주 쓰는 묶음은 코드 하나로"))
        for k, (cd, nm, how, use) in enumerate(CR):
            y = 232 + k * 86; st = k // 4 + 1
            els.append(card(p, 110, y, 1700, 76, step=st, anim="left", delay=0.06 * (k % 4)))
            els.append(T(p, 128, y + 14, 96, 48, cd, fs=26, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=ORG, radius=12, pad=0, lh=1.0, step=st, anim="pop", delay=0.06 * (k % 4)))
            els.append(T(p, 244, y + 8, 340, 60, nm, fs=28, color=NAVY, weight=800, valign="middle", step=st, anim="left", delay=0.06 * (k % 4)))
            els.append(T(p, 590, y + 8, 860, 60, how, fs=24, color=INK, weight=600, valign="middle", lh=1.3, step=st, anim="left", delay=0.06 * (k % 4)))
            els.append(T(p, 1460, y + 8, 330, 60, use, fs=24, color=MUT, weight=600, valign="middle", lh=1.3, step=st, anim="left", delay=0.06 * (k % 4)))
            if cd not in ("C1", "C7"): reg("조합 레시피", nm, how.split(" (")[0], use, False, cd)
        els += band(p, "이 교안의 C9 데이터 이야기 · C10 핵심 숫자 장 · C11 결론 띠까지 — 레시피 11개", 3, y=930)
        return slide(p, els, light_bg(n), "[C1~C8] 코드 판(20장)의 조합 레시피를 옮김. 클릭 1 = 앞 4개, 2 = 뒤 4개, 3 = 결론 띠. C5 · C6 은 다음 장에서 실제로 움직인다.\n[같은 것] C1 = 9구역 「표지 레시피」(1장 표지), C7 = T10 「모핑 · 돋보기」.")
    add(recipes8)
    def combo(n, N):
        p = "combo"; els = chrome(n, N, "09  조합 레시피"); els.append(H1(p, "C5 정답 공개 · C6 하나만 남기기 — 클릭 넷"))
        els.append(card(p, 110, 232, 830, 650, anim="fade"))
        els.append(T(p, 140, 252, 300, 44, "C5  질문 → 정답", fs=26, color=ORG, weight=800, font="mono", anim="fade"))
        els.append(T(p, 140, 310, 770, 170, "현장 도착 뒤 첫 상황 보고는<br>몇 분 안에?", fs=44, color=NAVY, weight=800, lh=1.35, anim="blur"))
        els.append(T(p, 140, 520, 770, 200, "<span data-count=\"3\">3</span> 분", fs=150, color=ORG, weight=900, font="mono", align="center", lh=1.0, step=1, anim="pop", emph="pulse", emphAt=2))
        els.append(T(p, 140, 760, 770, 100, "클릭 1 → 정답 A7 + N1  ·  클릭 2 → E1 두근<br>(가상 문항 — 실제 교안은 근거 확인 후)", fs=24, color=MUT, weight=600, align="center", lh=1.4, anim="fade", delay=0.4))
        els.append(card(p, 980, 232, 830, 650, anim="fade"))
        els.append(T(p, 1010, 252, 400, 44, "C6  하나만 남기기", fs=26, color=ORG, weight=800, font="mono", anim="fade"))
        for k, t in enumerate(["1  상황 판단", "2  목표 설정", "3  전략 수립"]):
            keep = k == 1
            els.append(S(p, 1010, 320 + k * 150, 770, 126, NAVY, radius=16, html=t, fs=36, color="#FFFFFF", anim="left", delay=0.1 * k,
                         **({"emph": "glow", "emphAt": 4} if keep else {"exit": 3, "exitAnim": "fade"})))
        els.append(T(p, 1010, 790, 770, 70, "클릭 3 → 나머지 X1  ·  클릭 4 → 남은 카드 E3", fs=24, color=MUT, weight=600, align="center", lh=1.4, anim="fade", delay=0.4))
        els += band(p, "정답은 한 번에 크게, 결정은 남겨서 빛나게 — 말하는 순간에 클릭", 5, y=900)
        return slide(p, els, light_bg(n), "[C5 · C6] 클릭 1 = 정답 3분이 튀어나오며 카운트(A7 + N1), 2 = 두근(E1), 3 = 나머지 두 카드 사라짐(X1), 4 = 남은 카드 빛나기(E3), 5 = 결론 띠.\n[예시] 문항 · 숫자는 효과를 보이려는 가상 예시 — 실제 교안에 쓸 때는 근거 확인." + REPLAY)
    add(combo)
    def lines(n, N):
        p = "rc4"; els = chrome(n, N, "09  조합 레시피"); els.append(H1(p, "그대로 복사해 쓰는 지시 문장 12"))
        L12 = ["표지를 「표지 레시피」로, 제목은 금색 금속", "구역 표지마다 번호는 해독, 이름은 글자마다", "7장 제목만 「가림막에서 올라오기」로",
               "본문 카드는 떠오르기 + 순차 0.12초", "핵심 숫자는 튀어나오며 카운트, 막대는 1.3초", "그래프는 자라게, 클릭 1번 스포트라이트로 최댓값",
               "법령 문장의 「시행일」에 형광펜, 클릭 1번", "사진 장은 켄 번스 zoom-in 아주 느리게", "화재 그림에 불빛 · 연기 · 불티 얹기",
               "사진 장 다음에 돋보기 모핑 장 붙이기", "‘전과 후’는 바꿔치기(fall → mask)로", "마지막 클릭마다 결론 띠, 띠에 빛 띠"]
        for k, t in enumerate(L12):
            x = 110 + (k % 2) * 860; y = 236 + (k // 2) * 118
            els.append(card(p, x, y, 840, 104, anim="rise", delay=0.04 * k))
            els.append(T(p, x + 20, y + 22, 60, 60, "%02d" % (k + 1), fs=26, color="#FFFFFF", weight=800, font="mono", align="center", valign="middle", fill=NAVY, radius=12, pad=0, lh=1.0, anim="rise", delay=0.04 * k))
            els.append(T(p, x + 100, y + 8, 720, 88, "“" + t + "”", fs=28, color=NAVY, weight=700, valign="middle", lh=1.3, anim="rise", delay=0.04 * k))
        return slide(p, els, light_bg(n), "[지시 문장] 앞에 장 번호 · 교안 이름만 붙여 그대로 보내면 됨. 예: “심폐소생술 교안 12장: 핵심 숫자는 튀어나오며 카운트”.\n[담당 규칙] 심폐소생술 · 드론 교안은 수정 전에 선택지로 먼저 묻는다(CLAUDE.md).")
    add(lines)

    # ================= 10 점검 · 사전 =================
    add(section(9))
    def donts(n, N):
        p = "dont"; els = chrome(n, N, "10  점검 · 사전"); els.append(H1(p, "하지 말 것 6 — 싸 보이는 모션의 공통점"))
        D6 = [("모든 것을 움직이기", "움직이는 것이 많으면 아무것도 안 보임 — 주인공 하나"), ("장마다 다른 효과", "효과 고르기가 내용보다 눈에 띔 — 같은 문법"),
              ("느린 등장 · 긴 글 한 자씩", "2초 넘게 기다리게 하면 청중이 먼저 읽음"), ("뜻 없는 회전 · 튀기기", "튀어나오기 · 넘기듯은 숫자 · 퀴즈에만"),
              ("실제 사고 사진에 불 · 연기", "사실을 바꾸는 효과 — 생성 · 재현 그림에만"), ("흰 바탕에 금속 · 네온", "탁하고 번짐 — 어두운 장 전용")]
        for k, (t, d) in enumerate(D6):
            x = 110 + (k % 3) * 576; y = 236 + (k // 3) * 320
            els.append(card(p, x, y, 556, 300, stroke="#C92A2A", sw=2, step=k // 3 + 1, anim="rise", delay=0.1 * (k % 3)))
            els.append(T(p, x + 30, y + 26, 64, 64, "✕", fs=34, color="#FFFFFF", weight=900, align="center", valign="middle", fill="#C92A2A", radius=32, pad=0, lh=1.0, step=k // 3 + 1, anim="pop", delay=0.1 * (k % 3) + 0.1))
            els.append(T(p, x + 30, y + 110, 496, 90, t, fs=32, color=NAVY, weight=800, lh=1.3, step=k // 3 + 1, anim="rise", delay=0.1 * (k % 3)))
            els.append(T(p, x + 30, y + 200, 496, 90, d, fs=24, color=INK, weight=500, lh=1.45, step=k // 3 + 1, anim="rise", delay=0.1 * (k % 3)))
        els += band(p, "점검 질문 하나: “이 움직임을 빼면 이해가 줄어드나?” — 아니면 뺀다", 3, y=896)
        return slide(p, els, light_bg(n), "[하지 말 것] 클릭 1 = 앞줄, 2 = 뒷줄, 3 = 결론 띠.")
    add(donts)
    def pptx(n, N):
        p = "pptx"; els = chrome(n, N, "10  점검 · 사전"); els.append(H1(p, "PPT 로 내보내면 — 남는 것과 바뀌는 것"))
        rows = [["효과", "PPTX 내보내기", "PowerPoint 에서 직접 하려면"],
                ["장 넘김(9종 · 모핑)", "남음", "전환 탭 — 모핑 포함"],
                ["등장 · 사라지기", "닦아내기 · 바로 = 그대로 / 그 밖 = 밝기 변화", "애니메이션 탭에서 종류만 다시 고름"],
                ["클릭 순서(step)", "남음", "애니메이션 창 순서 그대로"],
                ["강조 · 형광펜 · 밑줄", "안 옮겨짐", "강조 효과 · 도형 닦아내기로 다시"],
                ["카운트 · 해독 · 타자기", "끝 모습으로 굳음", "없음(문자 단위 등장으로 근사)"],
                ["그래프 자라기", "차트 = 닦아내기", "차트 애니메이션 「계열별」"],
                ["배경 fx · 켄 번스 · 스포트", "안 옮겨짐(정지 그림)", "짧은 영상으로 만들어 넣기"],
                ["경로 · 3D · 지도 핀 · 효과음", "끝 모습 + 밝기 변화 · 소리 없음", "이동 경로 · 회전 · 오디오 삽입"]]
        els.append(dict(id=nid(p), type="table", x=110, y=236, w=1700, h=640, rows=rows, head=True, stripe=True, fs=26, anim="wipe", dur=0.9))
        els += band(p, "움직임이 중요한 발표는 TAESTEP 발표 화면 그대로 — PPT 는 ‘글을 고칠 사본’으로", 1, y=896)
        return slide(p, els, light_bg(n), "[PPT] ts/pptx.js 기준(2026-12-14): 장 넘김 · 클릭 순서 · 등장(닦아내기/나타내기/밝기 변화)만 옮김, 강조 효과는 옮기지 않음, 차트는 닦아내기.\n[확인 필요] 실제 PowerPoint 프로그램에서는 확인하지 못했음(LibreOffice 로만 확인 — 스킬 문서).")
    add(pptx)
    dict_pages = []
    def dictpage(k, K):
        def f(n, N):
            pg = dict_pages[k] if k < len(dict_pages) else []; secs = []
            for d in pg:
                if d[0] not in secs: secs.append(d[0])
            p = "dict%d" % (k + 1); els = chrome(n, N, "10  점검 · 사전"); els.append(H1(p, "지시어 사전 %d / %d — %s" % (k + 1, K, " · ".join(secs))))
            rows = [["코드", "지시어", "설정값", "한 줄"]] + [[cd or "—", b + (" ★" if new else ""), c, d] for (a, b, c, d, new, cd) in pg]
            els.append(dict(id=nid(p), type="table", x=110, y=228, w=1700, h=770, rows=rows, head=True, stripe=True, fs=24, anim="fade", dur=0.5))
            return slide(p, els, light_bg(n), "[지시어 사전] 코드 · 지시어 어느 쪽으로 말해도 됨. ★ = 이번에 엔진에 더한 효과(새 기능). 설정값은 TAESTEP 교안 파일의 이름 — 몰라도 됨.", tr="none")
        return f
    PER = 9
    holder = []  # 사전 장 수는 DICT 가 다 모인 뒤 정한다
    def end(n, N):
        p = "end"; els = chrome(n, N, "정리", dark=True)
        els.append(T(p, 110, 190, 1700, 230, "효과는 이름으로 부르고,<br><span style=\"color:#F4A261\">하나만</span> 크게 움직인다", fs=72, color="#FFFFFF", weight=900, lh=1.3, anim="chars"))
        for k, t in enumerate(["지시 문장: [몇 장] [무엇]에 「지시어」 또는 코드 — [언제]", "기본 = 떠오르기 + 순차 · 제목 = 흐림 · 마지막 클릭 = 결론 띠",
                               "새 기능: 타자기 · 해독 · 가림막 · 형광펜 · 밑줄 · 그래프 · 스포트라이트 · 경로 · 3D · 지도 핀 · 효과음"]):
            els.append(T(p, 110, 520 + k * 110, 1700, 90, "— " + t, fs=32, color="#E6ECF5", weight=600, lh=1.4, step=k + 1, anim="mask"))
        return slide(p, els, dark_bg([{"t": "orbit", "x": 82, "y": 40, "r": 30, "c": "sky", "a": 0.5, "s": 0.4}]), "[정리] 클릭 1~3 = 세 줄(가림막). 제목 = 글자마다.", tr="blur")

    # --- 장 번호 매기기: 사전 장 수를 먼저 알아야 하므로 두 번 돈다(첫 번째는 DICT 모으기) ---
    def run(npages):
        cnt[0] = 0; DICT.clear()
        fns = plan + [dictpage(k, npages) for k in range(npages)] + [end]
        N = len(fns); out = []
        for i, fn in enumerate(fns): out.append(fn(i + 1, N))
        return out
    def tidy():  # 배경(B → F → V) · 조합(C) 구역은 코드 순서로
        import re as _re
        def key(d):
            m = _re.match(r"([A-Z])(\d+)", d[5] or "")
            return ("BFVNC".find(m.group(1)), int(m.group(2))) if m else (9, 0)
        for sec in ("배경 · AI 모션", "조합 레시피", "그래프"):
            idx = [i for i, d in enumerate(DICT) if d[0] == sec]
            for i, d in zip(idx, sorted([DICT[i] for i in idx], key=key)): DICT[i] = d
    run(1); tidy()
    pages = [DICT[i:i + PER] for i in range(0, len(DICT), PER)]
    dict_pages[:] = pages
    slides = run(len(pages)); tidy()
    assert [DICT[i:i + PER] for i in range(0, len(DICT), PER)] == pages
    return slides

def build_cover_bg():
    return {"src": "media/dronecenter-v-cover.mp4", "poster": "media/dronecenter-v-cover.jpg", "vkb": True, "dim": 0, "tone": "none", "motion": "zoom-out", "speed": 1.0, "amt": 0.8, "px": 72, "py": 50,
            "fx": [{"t": "sweep", "d": 0.6, "a": 0.3}, {"t": "glint", "x": 76, "y": 87, "r": 48, "h": 24, "n": 44, "c": "amber", "a": 0.9},
                   {"t": "glint", "x": 92.5, "y": 67, "r": 15, "h": 12, "n": 26, "c": "amber", "k": "dot", "a": 0.75},
                   {"t": "beacon", "x": 94.3, "y": 61, "r": 1.4, "c": "red", "a": 0.9, "s": 0.6},
                   {"t": "layer", "src": "media/dronecenter-drone-d.png", "x": 71.745, "y": 45.185, "r": 50.052, "ar": 2.9121, "ax": 14, "ay": -26, "az": 1.35, "d": 0.2, "s": 1,
                    "fx": [{"t": "beam", "x": 49.4, "y": 94, "r": 32, "h": 66, "c": "white", "a": 1, "s": 1}, {"t": "beacon", "x": 18.9, "y": 46.4, "r": 3.2, "c": "amber", "a": 0.9, "s": 0.9},
                           {"t": "beacon", "x": 77.3, "y": 37, "r": 3.2, "c": "amber", "a": 0.9, "s": 0.9, "d": 0.3}]},
                   {"t": "scan", "x": 71.9, "y": 47.7, "r": 16.7, "h": 27, "c": "orange", "a": 0.8, "d": 2.0, "s": 0.9}]}

def main():
    slides = build()
    ids = [s["id"] for s in slides]; assert len(ids) == len(set(ids)), "장 id 겹침"
    for s in slides:
        for e in s["els"]:
            if e.get("type") == "text": assert e["fs"] >= 24, (s["id"], e["html"][:30], e["fs"])
            for k in [k for k, v in list(e.items()) if v is None]: del e[k]
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    sub = "지시어 한마디로 부르는 효과 사전 — 장마다 직접 움직이는 시연 · 설정값 · 언제 · 주의 · PowerPoint 대응"
    deck = dict(app="taestep", v=1, id=ID, title=TITLE, subtitle=sub, audience="교안 · 발표 자료 제작(본인 · 팀 참고)", minutes=0,
                theme="paper", transition="fade", stagger=0, fonts=["Noto Serif KR"], accent=ORG, org="인천소방학교 지휘역량강화센터 지휘역량팀", footer=FOOT,
                folder="레퍼런스", created=now, modified=now, slides=slides)
    json.dump(deck, open(os.path.join(ROOT, "taestep", "decks", ID + ".json"), "w"), ensure_ascii=False, indent=1)
    ix = os.path.join(ROOT, "taestep", "decks", "index.json"); idx = json.load(open(ix))
    idx["items"] = [i for i in idx["items"] if i["id"] != ID]
    idx["items"].insert(0, dict(id=ID, title=TITLE, subtitle=sub, audience=deck["audience"], minutes=0, slides=len(slides), theme="paper", modified=now, folder="레퍼런스"))
    json.dump(idx, open(ix, "w"), ensure_ascii=False, indent=1)
    print(len(slides), "장 ·", len(DICT), "지시어 ·", sum(1 for d in DICT if d[4]), "새 기능 항목")

if __name__ == "__main__":
    main()
