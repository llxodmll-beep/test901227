#!/usr/bin/env python3
# 소방 아이콘 레퍼런스 교안(TAESTEP) 생성기 — 사용자가 준 3D 아이콘 모음 그림(2026-12-14) 50종.
# 쓰는 법: python3 tools/icon-deck/gen.py → taestep/decks/<ID>.json · decks/index.json · media/index.json
# 그림: taestep/media/ref-icon/icon-NN.jpg(한 장에서 잘라 냄) · sheet.jpg(원본 전체)
# 주의: 웹 편집기에서 고친 뒤에는 이 생성기로 덮어쓰지 말 것.
import sys
if "--force" not in sys.argv: sys.exit("멈춤: 돌리면 교안에서 따로 고친 내용이 모두 사라집니다(2026-12-28 실제로 일어남). 꼭 돌려야 하면 --force")
import json, os, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ID = TITLE = "소방 아이콘 레퍼런스 — 차량 · 장비 · 인물 50종"
NAVY = "#0B1B33"; INK = "#1B2B44"; MUT = "#4A5A75"; LINE = "#B8C2D3"; ORG = "#E8590C"
WBG = "media/drone2nd-white-bg.jpg"; DBG = "linear-gradient(120deg, #06101F 0%, #0B1B33 55%, #10264A 100%)"
SRC = "사용자 제공 아이콘 모음 그림(2026-12-14) — 생성 그림 추정, 원본 1536×1024"

# (번호, 이름, 쓰임, 표시) 표시: "" 보통 · "~" 이름 추정 · "!" 우리 기준과 다름(점검 장)
CATS = [
 ("차량", [(1, "펌프차", "물을 뿜어 불을 끄는 기본 소방차", ""), (2, "물탱크차", "현장에 물을 실어 나름", ""),
           (3, "고가사다리차", "높은 층 구조 · 진압", ""), (4, "굴절차", "꺾이는 팔로 장애물을 넘어 구조", "!"),
           (5, "구조공작차", "구조 장비를 싣고 출동", ""), (6, "구급차", "응급처치 · 환자 이송", ""),
           (7, "지휘차", "지휘관이 타는 차", ""), (8, "위성통신 지원차", "현장 통신 · 영상 연결", "")]),
 ("항공 · 수상", [(9, "소방헬기", "공중 구조 · 이송 · 진화", ""), (10, "드론", "공중 정찰 · 열화상 촬영", ""),
                (11, "실내 탐색 드론", "보호망을 두른 건물 안 탐색용", ""), (12, "구조정", "물 위 구조 · 수색", ""),
                (13, "고무보트", "하천 · 해안 구조", ""), (14, "구명환", "물에 빠진 사람에게 던짐", "")]),
 ("지휘 · 통신", [(15, "무전기", "현장 무선 교신", ""), (16, "상황판", "자원 · 인원 현황 정리", ""),
                (17, "태블릿 지도", "위치 · 진입로 확인", ""), (18, "현장지휘 천막", "현장 지휘소 설치", ""),
                (19, "상황실 모니터", "상황 관제 · 영상 보기", ""), (20, "영상 태블릿", "열화상 · 드론 영상 보기", ""),
                (21, "확성기", "대피 안내 방송", ""), (22, "드론 조종기", "드론 조종 · 화면 확인", "")]),
 ("인물(직무)", [(25, "현장지휘관", "무전으로 현장 지휘", "!"), (26, "화재진압대원", "공기호흡기를 쓰고 진압", ""),
               (27, "구조대원", "장비로 요구조자 구조", ""), (28, "구급대원", "환자 평가 · 기록", ""),
               (29, "드론 조종 대원", "드론 운용 · 영상 전송", "~"), (30, "기록 · 상황 담당", "현황 기록 · 보고", "~")]),
 ("구급", [(31, "들것", "환자 이송", ""), (32, "구급가방", "응급처치 장비", ""),
          (33, "AED", "자동심장충격기", ""), (34, "산소통", "환자 산소 공급", ""),
          (49, "임시 응급의료소", "중증도 분류 구역 — 적 · 황 · 녹 · 흑", "!")]),
 ("진압 · 구조 장비 ①", [(35, "소화전", "소방용 물 공급원", ""), (36, "소화기", "초기 소화", ""),
                     (37, "소방호스", "물을 보내는 관", ""), (38, "관창", "물줄기를 조절하는 노즐", ""),
                     (39, "공기호흡기", "연기 속 호흡 보호", ""), (40, "방화복", "열 · 불꽃 보호복", "")]),
 ("진압 · 구조 장비 ②", [(41, "방화헬멧", "머리 보호 — 빨강은 구조대원", "!"), (42, "열화상카메라", "연기 속 사람 · 열 찾기", ""),
                     (43, "도끼", "문 · 벽 파괴 진입", ""), (44, "유압 구조기", "차량 절단 · 벌리기", ""),
                     (45, "사다리", "높은 곳 진입", ""), (46, "에어매트", "추락 충격 완화(추정)", "~")]),
 ("현장 통제 · 재난 상황", [(23, "반사 조끼", "직무 표시 · 야간 식별", ""), (24, "통제 바리케이드", "출입 통제선", ""),
                       (50, "라바콘", "통제 구역 표시", ""), (47, "화재 건물", "화재 상황 표시", ""),
                       (48, "전복 버스", "교통사고 · 다수 사상자 상황", "")]),
]

cnt = [0]
def nid(p):
    cnt[0] += 1
    return "%s-%03d" % (p, cnt[0])
def T(p, x, y, w, h, html, fs=26, color=INK, weight=500, align="left", lh=1.4, **kw):
    e = dict(id=nid(p), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=lh); e.update(kw); return e
def S(p, x, y, w, h, fill, html="", fs=26, color="#FFFFFF", shape="round", radius=16, **kw):
    e = dict(id=nid(p), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html, fs=fs, color=color, radius=radius); e.update(kw); return e
def I(p, x, y, w, h, src, **kw):
    e = dict(id=nid(p), type="image", x=x, y=y, w=w, h=h, src=src, fit="contain", radius=8); e.update(kw); return e
def light_bg(seed):
    xs = [(18, 22), (82, 78), (70, 20), (25, 80)][seed % 4]
    return {"src": WBG, "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.6, "amt": 0.5,
            "fx": [{"t": "aura", "x": xs[0], "y": xs[1], "r": 40, "c": "orange", "a": 0.25},
                   {"t": "aura", "x": 100 - xs[0], "y": 100 - xs[1], "r": 40, "c": "sky", "a": 0.25},
                   {"t": "dust", "x": 50, "y": 50, "r": 100, "c": "navy", "n": 10, "a": 0.3}]}
def dark_bg():
    return {"fill": DBG, "fx": [{"t": "embers", "x": 30, "y": 100, "r": 60, "c": "amber", "a": 0.4, "s": 0.5, "n": 10}, {"t": "sweep", "d": 0.8, "a": 0.3}]}
def chrome(p, n, total, kicker, dark=False):
    c1 = "#C9D3E3" if dark else MUT
    return [dict(id="kb", type="shape", x=110, y=88, w=56, h=6, shape="rect", fill=ORG, radius=0, html=""),
            dict(id="kk", type="text", x=184, y=70, w=1300, h=40, html=kicker, fs=24, color=c1, weight=700, lh=1.4, ls=0.08),
            dict(id="fl", type="shape", x=110, y=1010, w=1700, h=2, shape="rect", fill="#4A5A75" if dark else LINE, radius=0, html=""),
            dict(id="fn", type="text", x=110, y=1022, w=1100, h=36, html=TITLE, fs=24, color=c1, weight=500, lh=1.4),
            dict(id="fp", type="text", x=1510, y=1022, w=300, h=36, html="%d / %d" % (n, total), fs=24, color="#FFFFFF" if dark else NAVY, weight=800, align="right", lh=1.4),
            dict(id="fb", type="shape", x=110, y=1007, w=max(8, round(1700 * n / total)), h=6, shape="rect", fill=ORG, radius=0, html="")]
def slide(sid, els, bg, notes="", **kw):
    s = dict(id=sid, layout="free", bare=True, els=els, bg=bg, notes=notes, tr="morph"); s.update(kw); return s
def src(no): return "media/ref-icon/icon-%02d%s.jpg" % (no, "-d" if no == 25 else "-c" if no == 41 else "-b" if no in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 26, 27, 28, 29, 30, 31, 32, 33, 34, 44, 49) else "")  # -b = 고친 판(25 는 -d = 방화복 현장지휘관 · Codex + 공식 새매, 41 은 -c = 공식 새매(helmet41.py), 26~30 은 people8.py, 44 는 fix2.py, 1~22 · 26~34 · 41 · 49 는 Codex 로 새로 그림)
def H1(p, t, fs=56): return T(p, 110, 116, 1700, 90, t, fs=fs, color=NAVY, weight=800, lh=1.2, anim="blur", dur=0.6)
FLAG = {"~": ("#6B778C", "이름 추정"), "!": (ORG, "기준 주의")}

def catalog(p, ci, name, items, n, total):
    els = chrome(p, n, total, "%02d  %s" % (ci + 1, name))
    els.append(H1(p, "%s — %d종" % (name, len(items))))
    cols = 4 if len(items) > 6 else 3
    GW = 1700; G = 22; W = (GW - G * (cols - 1)) // cols; Hc = 368
    notes = []
    for k, (no, nm, use, fl) in enumerate(items):
        x = 110 + (k % cols) * (W + G); y = 232 + (k // cols) * (Hc + G)
        d = 0.15 + 0.06 * k
        els.append(S(p, x, y, W, Hc, "#FFFFFF", radius=16, stroke=FLAG[fl][0] if fl else LINE, sw=3 if fl else 2, anim="fade", dur=0.4, delay=d))
        ih = 214
        els.append(I(p, x + (W - ih) // 2, y + 16, ih, ih, src(no), anim="zoom", dur=0.5, delay=d + 0.05))
        els.append(T(p, x + 14, y + 14, 64, 40, "%02d" % no, fs=24, color="#FFFFFF", weight=800, align="center", valign="middle", fill=NAVY, radius=20, pad=0, lh=1.0, font="mono", anim="fade", delay=d))
        if fl:
            els.append(T(p, x + W - 150, y + 14, 136, 40, FLAG[fl][1], fs=24, color="#FFFFFF", weight=800, align="center", valign="middle", fill=FLAG[fl][0], radius=20, pad=0, lh=1.0, anim="fade", delay=d))
        els.append(T(p, x + 16, y + 238, W - 32, 44, nm, fs=30, color=NAVY, weight=800, align="center", lh=1.3, anim="fade", delay=d + 0.1))
        els.append(T(p, x + 16, y + 286, W - 32, 72, use, fs=24, color=MUT, weight=600, align="center", lh=1.35, anim="fade", delay=d + 0.1))
        notes.append("%02d %s — %s · %s" % (no, nm, use, src(no)))
    return slide(p, els, light_bg(n), "[용도] 교안 · 인포그래픽에 넣을 아이콘 고르기.\n[칸] " + "\n".join(notes) + "\n[출처] " + SRC)

PROMPT = ("A single cute glossy 3D clay-style icon of [대상, e.g. a Korean fire pump truck], toy-like rounded shapes, soft studio lighting, "
          "gentle soft shadow, three-quarter view from slightly above, bright saturated colors (fire red, safety orange, yellow, navy), "
          "centered on a white rounded-square card with a very light grey border, pure white background, no text, no logos, no letters, "
          "same style as the attached icon sheet. Square 1024x1024.")

def build():
    n_cat = len(CATS)
    total = 4 + n_cat + 4
    slides = []; n = 1
    # 1 표지
    p = "cover"; els = []
    els.append(T(p, 110, 120, 900, 40, "레퍼런스 · 아이콘", fs=26, color="#F4A261", weight=800, ls=0.12, anim="fade"))
    els.append(T(p, 110, 190, 760, 260, "소방 아이콘<br>레퍼런스", fs=96, color="#FFFFFF", weight=900, lh=1.15, anim="blur", dur=0.8))
    els.append(T(p, 110, 470, 720, 120, "차량 · 장비 · 인물 50종<br>번호 · 이름 · 쓰임 · 같은 화풍으로 더 만드는 법", fs=30, color="#C9D3E3", weight=600, lh=1.5, anim="rise", delay=0.3))
    els.append(T(p, 110, 900, 760, 80, "인천소방학교 지휘역량강화센터 지휘역량팀", fs=26, color="#C9D3E3", weight=600, anim="fade", delay=0.5))
    els.append(S(p, 900, 150, 920, 640, "#FFFFFF", radius=24, anim="fade", delay=0.2))
    els.append(I(p, 920, 170, 880, 600, "media/ref-icon/sheet.jpg", anim="zoom", dur=0.8, delay=0.3, radius=16))
    slides.append(slide(p, els, dark_bg(), "[표지] 사용자 제공 아이콘 모음(50종)을 번호 · 이름 · 쓰임으로 정리한 레퍼런스.\n[출처] " + SRC)); n += 1
    # 2 쓰는 법
    p = "howto"; els = chrome(p, n, total, "쓰는 법"); els.append(H1(p, "번호로 고르고, 그림 그대로 넣고, 같은 화풍으로 더 만든다"))
    steps = [("아이콘 고르기", "차례에서 구역을 누르고 번호(01~50)로 찾음. 오른쪽 위 주황 꼬리표 = 헷갈리기 쉬운 것."),
             ("교안에 넣기", "편집 화면 [그림] → 그림 고르기에서 「아이콘」을 찾거나, 파일 media/ref-icon/icon-번호.jpg 를 씀."),
             ("더 만들기", "없는 아이콘은 「같은 화풍으로 더 만들기」 장의 영어 문장 + 원본 모음 그림을 ChatGPT 에 함께 넣음."),
             ("주의", "생성 그림이라 실제 장비와 다른 곳이 있음 — 교육 자료에는 「기준 주의」 장을 먼저 봄.")]
    for k, (t, d) in enumerate(steps):
        y = 250 + k * 180
        els.append(T(p, 110, y, 90, 90, str(k + 1), fs=48, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=45, pad=0, lh=1.0, step=k + 1, anim="pop"))
        els.append(T(p, 230, y - 4, 1560, 50, t, fs=34, color=NAVY, weight=800, step=k + 1, anim="rise"))
        els.append(T(p, 230, y + 46, 1560, 90, d, fs=26, color=INK, weight=500, step=k + 1, anim="rise"))
    slides.append(slide(p, els, light_bg(1), "[쓰는 법] 클릭 4번.")); n += 1
    # 3 한눈에
    p = "all"; els = chrome(p, n, total, "한눈에"); els.append(H1(p, "원본 모음 — 50종 한 장"))
    els.append(S(p, 260, 226, 1400, 768, "#FFFFFF", radius=16, stroke=LINE, sw=2, anim="fade"))
    els.append(I(p, 290, 246, 1340, 728, "media/ref-icon/sheet.jpg", anim="zoom", dur=0.7))
    slides.append(slide(p, els, light_bg(2), "[원본] 사용자가 채팅에 준 그림 그대로(media/ref-icon/sheet.jpg). 번호는 왼쪽 위부터 오른쪽으로 01~50(맨 아랫줄 10개).\n[출처] " + SRC)); n += 1
    # 4 차례
    p = "toc"; els = chrome(p, n, total, "차례"); els.append(H1(p, "%d개 구역 — 누르면 그 장으로 이동" % n_cat))
    for ci, (name, items) in enumerate(CATS):
        x = 110 + (ci % 4) * 430; y = 250 + (ci // 4) * 360; L = "slide:ic%02d" % (ci + 1)
        els.append(S(p, x, y, 410, 330, "#FFFFFF", radius=16, stroke=LINE, sw=2, anim="fade", delay=0.04 * ci, link=L))
        els.append(I(p, x + 125, y + 20, 160, 160, src(items[0][0]), anim="zoom", delay=0.04 * ci, link=L))
        els.append(T(p, x + 20, y + 196, 370, 84, "%02d  %s" % (ci + 1, name), fs=30, color=NAVY, weight=800, align="center", lh=1.3, anim="fade", delay=0.04 * ci, link=L))
        els.append(T(p, x + 20, y + 276, 370, 40, "%d종" % len(items), fs=24, color=MUT, weight=600, align="center", anim="fade", delay=0.04 * ci, link=L))
    slides.append(slide(p, els, light_bg(3), "[차례] 칸을 누르면 그 구역 장으로 이동.")); n += 1
    # 구역 장
    for ci, (name, items) in enumerate(CATS):
        slides.append(catalog("ic%02d" % (ci + 1), ci, name, items, n, total)); n += 1
    # 기준 주의
    p = "check"; els = chrome(p, n, total, "기준 주의"); els.append(H1(p, "헷갈리기 쉬운 네 가지 — 이 기준대로 쓰기"))
    chk = [(41, "방화헬멧(41)", "챙 없는 둥근 모양으로 씀. 빨강은 구조대원 — 진압 장면에는 26번처럼 검정 헬멧."),
           (25, "현장지휘관(25)", "지휘관 헬멧은 파랑 · 챙 없는 둥근 모양으로 씀. 청록이나 빨강(구조) · 검정(진압)으로 바꾸지 않기."),
           (49, "임시 응급의료소(49)", "깔개 색은 중증도 분류 네 단계 — 바꾸지 않기.<br>적 긴급 · 황 응급 · 녹 비응급 · 흑 사망"),
           (4, "굴절차(4)", "팔이 꺾이면 굴절차, 곧게 뻗는 사다리면 고가사다리차(3) — 섞어 쓰지 않기.")]
    for k, (no, t, d) in enumerate(chk):
        x = 110 + (k % 2) * 860; y = 236 + (k // 2) * 380
        els.append(S(p, x, y, 840, 360, "#FFFFFF", radius=16, stroke=ORG, sw=3, step=k + 1, anim="fade"))
        els.append(I(p, x + 20, y + 40, 280, 280, src(no), step=k + 1, anim="zoom"))
        els.append(T(p, x + 320, y + 40, 500, 50, t, fs=32, color=NAVY, weight=800, step=k + 1, anim="rise"))
        els.append(T(p, x + 320, y + 100, 500, 240, d, fs=26, color=INK, weight=500, lh=1.45, step=k + 1, anim="rise"))
    slides.append(slide(p, els, light_bg(4), "[기준 주의] 교안 「소방 레퍼런스 — 차량 · 항공 · 복장 · 계급장 · 헬멧」의 헬멧 · 색 기준과 대조함(2026-12-14). 그 밖의 아이콘은 단순화한 그림이라 세부(반사띠 개수 · 로고 등)는 실물과 다를 수 있음.")); n += 1
    # 화풍 규칙
    p = "style"; els = chrome(p, n, total, "화풍 규칙"); els.append(H1(p, "같은 모음으로 보이게 하는 6가지"))
    rules = [("3D 클레이 느낌", "둥글고 매끈한 장난감 같은 입체"), ("흰 카드 위에", "흰 바탕 · 둥근 정사각 카드 · 아주 옅은 회색 테두리"),
             ("시점은 하나로", "약간 위에서 본 3/4 각도"), ("색은 네 가지 중심", "소방 빨강 · 주황 · 노랑 · 남색, 밝고 진하게"),
             ("그림자는 부드럽게", "바닥에 옅은 그림자 하나"), ("글자 · 로고 없음", "차량 · 옷에 읽히는 글자를 넣지 않음")]
    for k, (t, d) in enumerate(rules):
        x = 110 + (k % 3) * 576; y = 240 + (k // 3) * 370
        els.append(S(p, x, y, 556, 350, "#FFFFFF", radius=16, stroke=LINE, sw=2, step=k // 3 + 1, anim="fade", delay=0.08 * (k % 3)))
        els.append(T(p, x + 30, y + 30, 80, 80, str(k + 1), fs=40, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=40, pad=0, lh=1.0, step=k // 3 + 1, anim="pop", delay=0.08 * (k % 3)))
        els.append(T(p, x + 30, y + 140, 496, 60, t, fs=34, color=NAVY, weight=800, step=k // 3 + 1, anim="rise", delay=0.08 * (k % 3)))
        els.append(T(p, x + 30, y + 210, 496, 120, d, fs=26, color=INK, weight=500, lh=1.45, step=k // 3 + 1, anim="rise", delay=0.08 * (k % 3)))
    slides.append(slide(p, els, light_bg(5), "[화풍] 원본 모음 그림에서 읽어 낸 공통점(관찰 · 공식 규칙 아님).")); n += 1
    # 프롬프트
    p = "prompt"; els = chrome(p, n, total, "더 만들기"); els.append(H1(p, "같은 화풍으로 더 만들기 — ChatGPT 에 이렇게"))
    els.append(S(p, 110, 232, 1060, 742, "#0B1B33", radius=16, anim="fade"))
    els.append(T(p, 150, 262, 980, 40, "영어 문장(그대로 복사 · [ ] 안만 바꿈)", fs=24, color="#F4A261", weight=800, anim="fade"))
    els.append(T(p, 150, 316, 980, 640, PROMPT, fs=26, color="#FFFFFF", weight=500, lh=1.5, font="mono", anim="fade", delay=0.1))
    steps = [("1", "원본 모음 그림을 첨부", "3장 「한눈에」의 그림(sheet.jpg)"), ("2", "영어 문장 붙여 넣기", "[ ] 안에 만들 것을 영어로"),
             ("3", "한 번에 하나씩", "여러 개를 한 장에 부탁하면 화풍이 흔들림"), ("4", "결과 점검", "글자 · 로고 · 챙 달린 헬멧이 없는지")]
    for k, (no, t, d) in enumerate(steps):
        y = 232 + k * 188
        els.append(S(p, 1200, y, 610, 172, "#FFFFFF", radius=16, stroke=LINE, sw=2, step=k + 1, anim="fade"))
        els.append(T(p, 1224, y + 24, 60, 60, no, fs=32, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=30, pad=0, lh=1.0, step=k + 1, anim="pop"))
        els.append(T(p, 1304, y + 22, 490, 50, t, fs=30, color=NAVY, weight=800, step=k + 1, anim="rise"))
        els.append(T(p, 1304, y + 78, 490, 80, d, fs=24, color=INK, weight=500, lh=1.4, step=k + 1, anim="rise"))
    slides.append(slide(p, els, light_bg(6), "[프롬프트 전문]\n" + PROMPT + "\n[첨부] media/ref-icon/sheet.jpg (원본 모음)\n[주의] 소방 복장 · 헬멧이 나오면 교안 「소방 레퍼런스」의 기준(헬멧 챙 없음 등)을 함께 지킴.")); n += 1
    # 마무리
    p = "end"; els = chrome(p, n, total, "정리", dark=True)
    els.append(T(p, 110, 200, 1700, 120, "아이콘은 번호로 부르고,<br>모자라면 같은 화풍으로 하나씩 더 만든다", fs=60, color="#FFFFFF", weight=900, lh=1.3, anim="blur"))
    for k, t in enumerate(["50종 — 차량 8 · 항공 · 수상 6 · 지휘 · 통신 8 · 인물 6 · 구급 5 · 진압 · 구조 장비 12 · 통제 · 상황 5",
                           "주황 꼬리표 4종은 쓰기 전에 「기준 주의」 장 확인", "생성 그림 — 실제 장비 교육에는 실물 사진(소방 레퍼런스 교안)을 함께"]):
        els.append(T(p, 110, 470 + k * 120, 1700, 100, "· " + t, fs=30, color="#C9D3E3", weight=600, lh=1.4, step=k + 1, anim="rise"))
    slides.append(slide(p, els, dark_bg(), "[정리]")); n += 1
    assert n - 1 == total, (n, total)
    assert sum(len(i) for _, i in CATS) == 50 and sorted(x[0] for _, i in CATS for x in i) == list(range(1, 51))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    sub = "차량 · 장비 · 인물 50종 — 번호 · 이름 · 쓰임 · 화풍 규칙"
    deck = dict(app="taestep", v=1, id=ID, title=TITLE, subtitle=sub, audience="교안 · 인포그래픽 제작(본인 · 팀 참고)", minutes=0,
                theme="paper", transition="fade", stagger=0, accent=ORG, org="인천소방학교 지휘역량강화센터 지휘역량팀", footer=TITLE,
                folder="레퍼런스", created=now, modified=now, slides=slides)
    json.dump(deck, open(os.path.join(ROOT, "taestep", "decks", ID + ".json"), "w"), ensure_ascii=False, indent=1)
    ix = os.path.join(ROOT, "taestep", "decks", "index.json"); idx = json.load(open(ix))
    idx["items"] = [i for i in idx["items"] if i["id"] != ID]
    idx["items"].insert(0, dict(id=ID, title=TITLE, subtitle=sub, audience=deck["audience"], minutes=0, slides=len(slides), theme="paper", modified=now, folder="레퍼런스"))
    json.dump(idx, open(ix, "w"), ensure_ascii=False, indent=1)
    mx = os.path.join(ROOT, "taestep", "media", "index.json"); m = json.load(open(mx))
    m["items"] = [i for i in m["items"] if not i["src"].startswith("media/ref-icon/")]
    names = {no: nm for _, its in CATS for (no, nm, _, _) in its}
    m["items"] += [{"src": "media/ref-icon/sheet.jpg", "name": "아이콘 모음 원본(50종, 사용자 제공 2026-12-14)"}]
    m["items"] += [{"src": src(no), "name": "아이콘 %02d %s" % (no, names[no])} for no in range(1, 51)]
    json.dump(m, open(mx, "w"), ensure_ascii=False, indent=1)
    print(ID, len(slides))

if __name__ == "__main__":
    build()
