#!/usr/bin/env python3
# 레퍼런스 049 예시 붙이기 — 2026-12-31 (사용자 지시: 글과 함께 실제 예시를. 기준 docs/레퍼런스-공통.md 3-1)
# 생성기(r049_class_fx45.py)를 다시 돌리지 않고, 올라가 있는 교안 JSON 에 장을 끼워 넣는다(웹에서 고친 내용 보존).
# 한 번만 돌린다 — 이미 끼운 교안(장 id "x-spin" 이 있음)에는 다시 돌지 않는다.
import json, os, datetime, random
import r049_class_fx45 as G
from lib import *

D = G.D; T, S, I = D.T, D.S, D.I
rows, say, stage = G.rows, G.say, G.stage
GRY, GRY2, RED, DK, SOFT, AMB, FIRE, SRC = G.GRY, G.GRY2, G.RED, G.DK, G.SOFT, G.AMB, G.FIRE, G.SRC
W8 = "#8FA0BC"
PATH = os.path.join(ROOT, "taestep", "decks", D.id + ".json")


def W(p, **kw):
    e = dict(id=D.nid(p), type="widget"); e.update(kw); return e


def base(p, kicker, title):
    return D.chrome(1, 1, kicker) + [D.H1(p, title)]


# ───────── 직접 움직이는 시연 ─────────
def spin():
    p = "xs"; els = base(p, "갈래 ② 글자와 등장 — 시연", "돌아 들어오는 카드는 순서를, 깜빡임은 경보를 말합니다")
    els += [stage(p), T(p, 170, 268, 700, 40, "착용 전 확인 세 가지 (시연용 예시)", fs=24, color=SOFT, weight=700, anim="fade")]
    for k, (a, b) in enumerate([("1", "면체 밀착"), ("2", "용기 압력"), ("3", "경보 작동")]):
        x = 170 + k * 350; kw = dict(emph="blink", emphAt=2) if k == 2 else {}
        els += [S(p, x, 330, 320, 250, DK, radius=14, stroke=W8, sw=2, step=1, anim="turn", dur=0.7, delay=k * 0.25, **kw),
                T(p, x, 356, 320, 100, a, fs=84, color=AMB, weight=900, align="center", lh=1.0, step=1, anim="fade", delay=0.3 + k * 0.25),
                T(p, x, 478, 320, 60, b, fs=36, color=WHITE, weight=800, align="center", lh=1.2, step=1, anim="fade", delay=0.3 + k * 0.25)]
    els.append(T(p, 170, 620, 1010, 70, "경보 카드만 짧게 깜빡입니다", fs=34, color=AMB, weight=800, lh=1.3, step=2, anim="fade"))
    els += say(p, "세 카드가 차례로 돌아 들어오고,\n다음 클릭에 경보 카드만 짧게 깜빡이게 해 줘")
    els += rows(p, [("31", "회전해서 등장", "있음", "3D 돌아 들어오기 A16 — 단계 · 선택지 카드"),
                    ("31", "경광등 깜빡임", "있음", "깜빡임 E4 — 경보 한 곳에만, 짧게"),
                    ("31", "그 밖의 회전", "있음", "문처럼 열기 swing · 접혀 내려오기 fold · 뒤집기 A10")], gap=150)
    els += D.band(p, "회전은 차례가 있는 카드에만, 깜빡임은 한 장에 한 곳만 씁니다", 3, y=892)
    return D.slide("x-spin", els, D.light_bg(1),
        "[클릭] 1 세 카드가 차례로 돌아 들어옴, 2 경보 카드 깜빡임, 3 결론 띠.\n[TAESTEP] anim: turn(A16) + delay 0.25초씩, 강조 emph: blink(E4) · emphAt: 2.\n"
        "[예시] 확인 항목 세 가지는 시연용으로 적은 것이다. 실제 착용 전 점검 순서는 공기호흡기 교안과 교재를 따른다.\n[판단] 결론 띠는 우리 기준이다.\n" + SRC)


def lights():
    p = "xl"; els = base(p, "갈래 ② 글자와 등장 — 시연", "빛은 지나가게만 둡니다. 멈춰 있는 빛은 쓰지 않습니다")
    els += [stage(p),
            T(p, 170, 262, 360, 40, "사진 위 빛줄기", fs=24, color=SOFT, weight=700, anim="fade"),
            I(p, 170, 310, 400, 280, "media/drone-m30t-dark.jpg", radius=12, anim="zoom", dur=0.6, shine=True),
            T(p, 620, 262, 300, 40, "테두리를 도는 빛", fs=24, color=SOFT, weight=700, anim="fade"),
            S(p, 620, 310, 280, 280, DK, radius=14, stroke=W8, sw=2, anim="rise", dur=0.5, delay=0.15, idle="trace"),
            T(p, 620, 380, 280, 60, "점검 완료", fs=40, color=WHITE, weight=800, align="center", lh=1.2, anim="fade", delay=0.3),
            T(p, 620, 450, 280, 50, "기체 1호", fs=28, color=SOFT, weight=600, align="center", lh=1.2, anim="fade", delay=0.3),
            T(p, 950, 262, 260, 40, "떠 있기", fs=24, color=SOFT, weight=700, anim="fade"),
            T(p, 960, 380, 220, 110, "이륙<br>준비", fs=38, color=NAVY, weight=900, align="center", valign="middle", lh=1.25, fill=AMB, radius=18, pad=0, anim="rise", dur=0.5, delay=0.3, idle="float"),
            T(p, 170, 630, 1010, 80, "견주려고 세 가지를 한 장에 모았습니다. 실제 교안에서는 한 장에 하나만 씁니다", fs=28, color=SOFT, weight=600, lh=1.4, anim="fade", delay=0.5)]
    els += say(p, "사진에 빛줄기가 가끔 지나가게,\n「점검 완료」 카드 테두리에 빛이 돌게 해 줘")
    els += rows(p, [("32", "빛줄기 훑기 · 빛 스침", "있음", "사진 빛줄기 G5 · 카드 위 빛 띠 G8 · 장 전체 빛줄기 F6"),
                    ("11", "빛 테두리", "있음", "테두리를 도는 빛 G2 — 우리 교안은 아껴 씀"),
                    ("10", "떠 있기", "있음", "둥둥 G7 — 아이콘 · 작은 꼬리표에만")], gap=150)
    els += D.band(p, "계속 움직이는 효과는 한 장에 한 곳입니다", 1, y=892)
    return D.slide("x-lights", els, D.light_bg(2),
        "[클릭] 1 결론 띠. 세 가지 모두 장이 열리면 저절로 움직인다(발표 화면에서만).\n[TAESTEP] 그림 shine: true(G5), 도형 idle: trace(G2), 요소 idle: float(G7).\n"
        "[우리 규칙] 계속 움직이는 효과는 장마다 한 곳(프로필 교안에서 정함). 유리 카드 · 빛 테두리는 드론 · 공기호흡기 교안에서 쓰지 않는다.\n[그림] 드론 사진은 드론 교안의 기종 그림.\n" + SRC)


def opening():
    p = "xo"
    ch = D.chrome(1, 1, "갈래 ③ 장 넘김 — 시연 · 24 영화 오프닝 = 시네마틱 표지 (있음)", dark=True)
    els = [dict(id=D.nid(p), type="image", x=0, y=0, w=1920, h=1080, src=FIRE, fit="cover", radius=0, anim="fade", dur=0.8, kb="zoom-in", kbSpeed=1.0, kbAmt=1.0, shine=True,
                fx=[{"t": "glow", "x": 60, "y": 30, "r": 14, "c": "fire", "a": 0.75, "s": 1}, {"t": "glow", "x": 81, "y": 31, "r": 9, "c": "fire", "a": 0.7, "s": 1.3, "d": 0.4},
                    {"t": "embers", "x": 66, "y": 34, "r": 30, "c": "fire", "a": 0.8, "s": 0.8, "n": 14}, {"t": "beacon", "x": 88, "y": 84, "r": 1.4, "c": "red", "a": 0.9, "s": 0.8}]),
           S(p, 0, 0, 900, 1080, "rgba(11,27,51,.90)", shape="rect", radius=0, anim="fade", dur=0.6),
           S(p, 900, 980, 1020, 100, "rgba(11,27,51,.90)", shape="rect", radius=0, anim="fade", dur=0.6)] + ch
    els += [T(p, 110, 250, 760, 280, "화재 현장<br>지휘의 첫 5분", fs=96, color=WHITE, weight=900, lh=1.2, anim="chars", dur=0.7, delay=0.3),
            S(p, 116, 560, 420, 10, ORG, shape="rect", radius=5, anim="wipe", dur=0.7, delay=1.1),
            T(p, 110, 600, 760, 60, "시연용 가짜 표지 · 영상 표지 만드는 법은 022", fs=32, color=SOFT, weight=600, lh=1.3, anim="fade", delay=1.4),
            T(p, 110, 700, 760, 130, "움직이는 것: 사진 당기기 · 사진 빛줄기 G5 ·<br>불빛 F2 · 불티 F4 · 경광등 F1 · 제목 글자마다 A11", fs=26, color=SOFT, weight=500, lh=1.5, anim="fade", delay=1.6),
            T(p, 1440, 900, 430, 44, "설명용 그림 · 실제 현장 아님", fs=24, color=WHITE, weight=600, align="center", lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, anim="fade", delay=0.6)]
    els += D.band(p, "새 교안의 표지는 이 조합이 기본입니다 (022)", 1, y=870)
    for e in els[-3:]:
        if e.get("w", 0) > 900: e["w"] = 760
    return D.slide("x-opening", els, {"fill": NAVY},
        "[클릭] 1 결론 띠. 장이 열리면 사진이 천천히 당겨지고 제목이 글자마다 나온 뒤 선이 그어진다.\n[TAESTEP] 조합 C1(시네마틱 표지): 전면 그림 kb: zoom-in + fx(glow · embers · beacon) + shine, 제목 anim: chars, 선 anim: wipe.\n"
        "[이렇게 말한다] 「표지를 시네마틱으로 — 사진은 천천히 당기고 불빛과 불티를 얹고, 제목은 글자마다 나오게」\n"
        "[차이] 받은 자료의 「영화 오프닝」이 어떤 장면인지는 보지 못했다. 우리 쪽 표지는 영상을 한 번 재생하고 멈추는 방식(시네마틱 표지 매뉴얼)과 이 장처럼 정지 그림에 효과를 얹는 방식 두 가지다.\n"
        "[제목] 「화재 현장 지휘의 첫 5분」은 시연용으로 지은 제목이며 실제 교안이 아니다.\n" + SRC, tr="fade")


PICS = [("g1", FIRE), ("g2", "media/iso/g-arrive-h.jpg"), ("g3", "media/iso/c-bldg.jpg"), ("g4", "media/drone-m30t-dark.jpg")]


def wall():
    p = "xw"; els = base(p, "갈래 ④ 짚어 주기 — 시연 1 / 2", "사진 모음은 네 장을 깔고, 다음 장에서 한 장을 키웁니다")
    els += [dict(id="wst", type="shape", x=110, y=240, w=1130, h=500, shape="round", fill=WHITE, stroke=LINE, sw=2, radius=18, html="")]
    for k, (i, src) in enumerate(PICS):
        els.append(dict(id=i, type="image", x=150 + k * 268, y=330, w=250, h=250, src=src, fit="cover", radius=12, anim="rise", dur=0.5, delay=k * 0.1))
    els += [T(p, 150, 262, 800, 40, "훈련 장면 네 장 (설명용 그림)", fs=24, color=MUT, weight=700, anim="fade"),
            T(p, 150, 620, 1050, 80, "다음 장으로 넘기면 둘째 그림이 그 자리에서 커집니다", fs=30, color=NAVY, weight=700, lh=1.4, anim="fade", delay=0.5)]
    els += say(p, "네 장을 한 줄로 놓고, 다음 장에서 둘째 그림만 크게.\n장 넘김은 이어 움직이게(모핑)")
    els += rows(p, [("19", "사진 모음판", "비슷", "모핑 돋보기 T10 — 누른 그림이 그 장에서 커지지는 않음. 다음 장으로 넘김"),
                    ("26", "카메라 이동", "비슷", "같은 방법 — 다음 장에서 봅니다")], gap=170)
    els += D.band(p, "→ 를 한 번 더 눌러 다음 장으로 넘겨 보십시오", 1, y=892)
    return D.slide("x-wall", els, D.light_bg(3),
        "[클릭] 1 결론 띠 → 다음 장으로 넘기면 둘째 그림이 커진다.\n[TAESTEP] 장을 복제해 다음 장에서 그림의 자리 · 크기만 바꾸고 그 장의 tr: morph(T8 · T10). 같은 id 요소가 이어 움직인다.\n"
        "[차이] 받은 자료의 사진 모음판은 누른 사진이 그 자리에서 커진다고 요약돼 있다. 우리는 어느 사진을 키울지 미리 정해 다음 장을 만들어 둔다.\n[그림] 모두 설명용으로 만든 그림(미니어처 · 드론 기종 그림 포함).\n" + SRC)


def wall2():
    p = "xv"; els = base(p, "갈래 ④ 짚어 주기 — 시연 2 / 2", "같은 그림이 이어서 커지면 카메라가 다가간 것처럼 보입니다")
    els += [dict(id="wst", type="shape", x=110, y=240, w=1130, h=500, shape="round", fill=WHITE, stroke=LINE, sw=2, radius=18, html="")]
    pos = {"g2": (150, 270, 780, 440), "g1": (960, 270, 250, 136), "g3": (960, 422, 250, 136), "g4": (960, 574, 250, 136)}
    for i, src in PICS:
        x, y, w, h = pos[i]
        els.append(dict(id=i, type="image", x=x, y=y, w=w, h=h, src=src, fit="cover", radius=12, anim="fade"))
    els.append(T(p, 170, 650, 420, 44, "선착대 도착 (설명용 그림)", fs=24, color=WHITE, weight=600, lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, step=1, anim="fade"))
    els += say(p, "앞 장을 복제해서 둘째 그림을 크게 키우고,\n나머지 셋은 오른쪽에 작게 세워 줘")
    els += rows(p, [("26", "카메라 이동", "비슷", "장 복제 + 모핑 — 전경 → 접근을 두 장으로. 한 장 안에서 이어 움직이지는 않음"),
                    ("19", "사진 모음판", "비슷", "앞 장에서 이어짐"),
                    ("27", "초점 이동", "없음", "정지 견본은 뒤쪽 「없는 효과」 장")], gap=160)
    els += D.band(p, "전경 한 장, 다가간 한 장. 두 장이면 카메라가 움직인 것처럼 보입니다", 2, y=892)
    return D.slide("x-wall2", els, D.light_bg(4),
        "[클릭] 1 그림 설명, 2 결론 띠. 앞 장에서 넘어올 때 네 그림이 이어 움직인다(뒤로 갔다 다시 오면 또 보인다).\n[TAESTEP] 이 장의 tr: morph. 앞 장과 id 가 같은 그림 넷(g1~g4)의 자리 · 크기만 다르다.\n"
        "[차이] 받은 자료의 카메라 이동은 한 장의 사진 안에서 전경 → 접근 → 핵심으로 이어진다고 요약돼 있다. 우리는 단계마다 장을 하나씩 둔다.\n" + SRC)


def route():
    p = "xr"; els = base(p, "갈래 ⑤ 흐름과 시간 — 시연", "진입로는 점 하나가 정문에서 부서 위치까지 직접 갑니다")
    els += [stage(p), T(p, 170, 262, 700, 40, "배치도 (지어낸 예시 · 축척 아님)", fs=24, color=SOFT, weight=700, anim="fade"),
            S(p, 150, 630, 1050, 60, "#22395E", shape="rect", radius=0, anim="fade", delay=0.1),
            S(p, 790, 440, 60, 190, "#22395E", shape="rect", radius=0, anim="fade", delay=0.1),
            S(p, 790, 440, 190, 60, "#22395E", shape="rect", radius=0, anim="fade", delay=0.1),
            T(p, 980, 320, 210, 250, "대상<br>건물", fs=32, color=WHITE, weight=800, align="center", valign="middle", lh=1.3, fill=DK, stroke=W8, sw=3, radius=6, pad=0, anim="fade", delay=0.15),
            T(p, 150, 560, 130, 60, "정문", fs=28, color=NAVY, weight=900, align="center", valign="middle", lh=1.0, fill=AMB, radius=6, pad=0, anim="fade", delay=0.15),
            T(p, 420, 330, 300, 200, "주차장", fs=28, color=SOFT, weight=700, align="center", valign="middle", lh=1.2, fill=DK, stroke=W8, sw=2, radius=6, pad=0, anim="fade", delay=0.15),
            S(p, 927, 447, 46, 46, WHITE, shape="ellipse", stroke=ORG, sw=8, step=1, anim="path", path="M 200 660 L 820 660 L 820 470 L 950 470", pathTrail=ORG, dur=4, ease="inout"),
            T(p, 600, 380 + 180, 0, 0, "", fs=24),
            T(p, 520, 560, 250, 56, "부서 위치", fs=30, color=AMB, weight=800, align="right", lh=1.2, step=2, anim="pop", dur=0.4)]
    els = [e for e in els if not (e.get("type") == "text" and e.get("w") == 0)]
    els += say(p, "정문에서 건물 앞까지 점이 길을 따라가고,\n지나온 길을 주황 선으로 남겨 줘")
    els += rows(p, [("30", "동선 그리기", "있음", "경로 따라 움직이기 A15 + 자취(pathTrail)"),
                    ("30", "길을 하나씩", "있음", "길마다 요소를 따로 두고 클릭 번호를 달리함"),
                    ("22", "대피 모의", "비슷", "점 여러 개의 경로 — 「모의와 체험」 시연 장")], gap=150)
    els += D.band(p, "길이 그려지는 차례가 곧 설명의 차례입니다", 3, y=892)
    return D.slide("x-route", els, D.light_bg(1),
        "[클릭] 1 점이 정문에서 건물 앞까지 이동, 2 부서 위치 표시, 3 결론 띠.\n[TAESTEP] anim: path + path(1920×1080 좌표의 SVG 경로) + pathTrail(자취 색). 편집 화면: 요소 고르기 → [모션] 탭 → 「마우스로 경로 그리기」.\n"
        "[예시] 배치도는 지어낸 것이고 축척이 맞지 않는다. 실제 대상물의 진입로 · 부서 위치는 현지 확인과 경방 계획을 따른다.\n[같이 볼 것] 대피 동선(방 → 복도 → 계단) 견본은 039 「따라가는 길」.\n" + SRC)


def vpause():
    p = "xp"; els = base(p, "갈래 ⑤ 흐름과 시간 — 시연", "영상은 정한 클릭에서 멈추고, 그 위에 질문을 올립니다")
    els += [stage(p),
            dict(id=D.nid(p), type="embed", x=110, y=240, w=1130, h=500, url="media/dronecenter-v-fire-k.mp4", poster="media/dronecenter-v-fire.jpg", radius=18,
                 anim="fade", fit="cover", vfit="cover", autoplay=True, muted=True, loop=True, pauseStep=1),
            T(p, 130, 688, 420, 40, "설명용 영상 · 실제 현장 아님", fs=24, color=WHITE, weight=600, lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, anim="fade", delay=0.4),
            T(p, 640, 280, 560, 150, "멈춤<br>지금 무엇이 먼저 보입니까?", fs=34, color=WHITE, weight=800, lh=1.4, fill="rgba(11,27,51,.88)", stroke=ORG, sw=3, radius=12, pad=24, step=1, anim="rise", dur=0.5)]
    els += say(p, "영상이 돌다가 첫 클릭에 멈추고,\n그 위에 질문 카드가 나오게 해 줘")
    els += rows(p, [("23", "영상 멈춤 지점", "있음", "영상 요소의 pauseStep — 그 클릭부터 멈춤"),
                    ("23", "멈춘 뒤 설명", "있음", "같은 클릭에 질문 카드 · 사진을 얹음"),
                    ("23", "다른 점", "비슷", "정한 시각에 저절로 멈추지는 않음 — 발표자가 눌러 멈춤")], gap=150)
    els += D.band(p, "멈춘 장면에서 묻고, 답을 들은 뒤에 넘어갑니다", 2, y=892)
    return D.slide("x-vpause", els, D.light_bg(2),
        "[클릭] 1 영상이 멈추고 질문 카드, 2 결론 띠. 영상은 장이 열리면 소리 없이 돈다.\n[TAESTEP] 영상(embed) 요소에 autoplay · muted · loop + pauseStep: 1. 공기호흡기 교안의 「벗기」 장이 같은 방법을 쓴다(영상 → 클릭 → 단계 사진).\n"
        "[주의] 편집 화면에 이 값을 넣는 칸이 있는지는 확인하지 못했다 — 넣을 때는 Claude 에게 시킨다.\n[영상] 드론 교안에서 쓰는 설명용 영상이다(만든 영상 · 실제 현장 아님).\n" + SRC)


def people():
    p = "xn"; els = base(p, "갈래 ⑥ 견주기와 숫자 — 시연", "비율은 점 100개로 줄이면 한눈에 들어옵니다")
    els += [stage(p, fill=WHITE, stroke=LINE, sw=2), T(p, 150, 256, 900, 40, "이 교안의 45가지를 100으로 줄이면 (14 · 17 · 14 → 31 · 38 · 31)", fs=24, color=MUT, weight=700, anim="fade")]
    for k in range(100):
        x = 160 + (k % 20) * 34; y = 318 + (k // 20) * 40
        els.append(S(p, x, y, 26, 26, GRY2, shape="ellipse", anim="fade", dur=0.2, delay=0.004 * k))
        if k < 31: els.append(S(p, x, y, 26, 26, ORG, shape="ellipse", step=1, anim="fade", dur=0.2, delay=0.02 * k))
        elif k < 69: els.append(S(p, x, y, 26, 26, NAVY, shape="ellipse", step=2, anim="fade", dur=0.2, delay=0.02 * (k - 31)))
    for k, (v, t, c) in enumerate([(31, "있음", ORG), (38, "비슷", NAVY), (31, "없음", MUT)]):
        x = 880 + 0; y = 318 + k * 66
        els += [T(p, 880, y, 110, 56, '<span data-count="%d">%d</span>' % (v, v), fs=44, color=c, weight=900, lh=1.1, step=min(k + 1, 2), anim="fade"),
                T(p, 990, y + 6, 200, 50, t, fs=30, color=NAVY, weight=800, lh=1.2, step=min(k + 1, 2), anim="fade")]
    els.append(T(p, 160, 560, 1040, 150, "점 하나 = 100 가운데 1. 색은 세 가지를 넘기지 않고,<br>차례로 칠해 덩어리가 보이게 합니다", fs=28, color=INK, weight=600, lh=1.5, anim="fade", delay=0.5))
    els += say(p, "점 100개를 다섯 줄로 놓고 앞 31개는 주황,\n다음 38개는 남색으로 차례로 칠해 줘")
    els += rows(p, [("42", "숫자를 사람으로", "비슷", "점을 도형으로 하나씩 그림 — 사람 모양 · 저절로 묶기는 없음"),
                    ("42", "더 깊은 견본", "있음", "「그래프 — 위험과 확률 보여 주기 (047)」 흩은 점 → 모은 점"),
                    ("44", "실제 크기 비교", "없음", "정지 견본은 뒤쪽 「없는 효과」 장")], gap=150)
    els += D.band(p, "퍼센트를 말하기 전에 점 100개를 먼저 보여 줍니다", 3, y=892)
    return D.slide("x-people", els, D.light_bg(3),
        "[클릭] 1 있음 31개(주황), 2 비슷 38개(남색) — 남은 회색 31개가 없음, 3 결론 띠.\n[셈] 14 ÷ 45 = 31.1%, 17 ÷ 45 = 37.8%, 14 ÷ 45 = 31.1% → 반올림 31 · 38 · 31 = 100.\n"
        "[TAESTEP] 원 도형 100개 + 같은 자리에 색 원을 클릭별로 얹음(anim: fade, delay 0.02초씩). 숫자는 data-count.\n"
        "[차이] 받은 자료는 사람 모양 100개를 묶음별로 색칠한다고 요약돼 있다. 우리는 장치가 없어 도형을 하나씩 놓는다(생성기로 만들면 쉽다).\n[같이 볼 것] 배수 대신 「100명 중 몇 명」으로 말하는 까닭과 연구는 047.\n" + SRC)


def evac():
    p = "xe"; els = base(p, "갈래 ⑨ 모의와 체험 — 시연", "대피 모의는 점 여러 개의 길로 순서만 보여 줍니다")
    els += [stage(p), T(p, 170, 256, 700, 40, "3층 평면 (지어낸 예시 · 축척 아님)", fs=24, color=SOFT, weight=700, anim="fade")]
    for k, t in enumerate(["301호", "302호", "303호"]):
        els.append(T(p, 170 + k * 310, 310, 290, 190, t, fs=28, color=SOFT, weight=700, valign="top", fill=DK, stroke=W8, sw=3, radius=4, pad=18, lh=1.2, anim="fade", delay=0.1))
    els += [S(p, 150, 520, 1060, 90, "#22395E", shape="rect", radius=0, anim="fade", delay=0.1),
            T(p, 1090, 310, 120, 300, "계단", fs=30, color=NAVY, weight=900, align="center", valign="top", lh=1.2, fill=AMB, radius=4, pad=14, anim="fade", delay=0.15)]
    starts = [(250, 420), (360, 440), (560, 420), (700, 450), (900, 430)]
    for k, (sx, sy) in enumerate(starts):
        ex = 1150; ey = 580 - k * 42
        els.append(S(p, ex - 15, ey - 15, 30, 30, WHITE, shape="ellipse", stroke=ORG, sw=6, step=1, anim="path",
                     path="M %d %d L %d 565 L 1150 565 L %d %d" % (sx, sy, sx, ex, ey), dur=3.2 + 0.2 * k, delay=0.4 * k, ease="inout"))
    els.append(T(p, 170, 640, 1010, 80, "걸린 시간 · 밀림 · 정체는 계산하지 않습니다", fs=30, color=WHITE, weight=700, lh=1.4, step=2, anim="fade"))
    els += say(p, "세 방에서 점 다섯 개가 복도를 지나 계단으로,\n0.4초씩 늦춰서 차례로 가게 해 줘")
    els += rows(p, [("22", "대피 모의", "비슷", "점마다 경로 A15 — 서로 부딪히거나 밀리는 계산은 없음"),
                    ("22", "전용 모의 장치", "비슷", "다수사상자 흐름 · 임시의료소 배치 — 그 교안에서만"),
                    ("34", "조건 바꿔 보기", "없음", "정지 견본은 뒤쪽 「없는 효과」 장")], gap=150)
    els += D.band(p, "점의 움직임은 순서를 보여 줄 뿐, 시간을 재 주지 않습니다", 3, y=892)
    return D.slide("x-evac", els, D.light_bg(4),
        "[클릭] 1 점 다섯 개가 차례로 계단으로, 2 한계 문장, 3 결론 띠.\n[TAESTEP] 원 도형마다 anim: path, delay 를 0.4초씩 늦춤. 자취(pathTrail)는 겹쳐서 넣지 않았다.\n"
        "[제3자 의견] 받은 자료도 대피 모의를 「개념 그림 — 측정값 아님」이라고 밝혔다.\n[예시] 평면은 지어낸 것이다. 실제 대피 동선은 그 건물의 피난 안내도를 따른다.\n" + SRC)


def predict():
    p = "xq"; els = base(p, "갈래 ⑩ 수업 도구 — 시연", "먼저 고르게 하고, 초시계가 끝난 뒤에 답을 엽니다")
    els += [stage(p), T(p, 170, 270, 1010, 70, "공기호흡기 경보는 몇 bar 에서 울릴까요?", fs=44, color=WHITE, weight=800, lh=1.25, anim="blur", dur=0.7)]
    for k, v in enumerate(["35", "55", "75"]):
        x = 170 + k * 250
        els += [S(p, x, 390, 226, 190, DK, radius=14, stroke=W8, sw=2, anim="rise", dur=0.45, delay=0.3 + k * 0.12),
                T(p, x, 404, 226, 50, "①②③"[k], fs=30, color=SOFT, weight=700, align="center", lh=1.2, anim="fade", delay=0.4 + k * 0.12),
                T(p, x, 452, 226, 110, v, fs=84, color=WHITE, weight=900, align="center", lh=1.1, font="mono", anim="fade", delay=0.4 + k * 0.12)]
    els += [W(p, kind="countdown", x=960, y=380, w=210, h=210, sec=5, unit="초", look="dark", step=1, exit=2, anim="fade"),
            S(p, 420, 390, 226, 190, ORG, radius=14, step=2, anim="pop", dur=0.4, sfx="ding"),
            T(p, 420, 404, 226, 50, "②", fs=30, color=WHITE, weight=700, align="center", lh=1.2, step=2, anim="fade"),
            T(p, 420, 452, 226, 110, "55", fs=84, color=WHITE, weight=900, align="center", lh=1.1, font="mono", step=2, anim="fade"),
            T(p, 170, 620, 1010, 90, "55 bar — 경보가 울리면 바로 탈출을 시작합니다", fs=34, color=AMB, weight=800, lh=1.35, step=2, anim="rise", dur=0.5, delay=0.2)]
    els += say(p, "질문과 보기 셋을 먼저 보이고, 클릭하면 5초 초시계,\n다음 클릭에 정답 칸만 주황으로 바꿔 줘")
    els += rows(p, [("33", "멈추고 예측하기", "있음", "질문 → 초시계 → 정답 공개 (조합 C5)"),
                    ("21", "체감 시계", "있음", "초시계 장치 — 나타나는 클릭에 시작"),
                    ("15", "손들기 집계", "없음", "고른 사람 수를 세어 주지는 않음 — 손을 들게 함")], gap=150)
    els += D.band(p, "답을 먼저 보여 주면 질문이 되지 않습니다", 3, y=892)
    return D.slide("x-predict", els, D.light_bg(1),
        "[클릭] 1 초시계 5초(그동안 손을 들게 한다), 2 정답 칸이 주황으로 + 알림음, 3 결론 띠.\n[TAESTEP] widget countdown(sec 5) step 1 · exit 2, 정답 칸은 같은 자리에 주황 도형을 step 2 에 anim: pop, sfx: ding.\n"
        "[출처] 경보 55 bar 는 공기호흡기 교안(소방안전관리자반)이 쓰는 교재 값이다 — 이 교안에서 교재 원문을 다시 대조하지는 않았다[확인 필요: 교재 쪽수]. 「바로 탈출」은 그 교안 16장의 내용을 줄인 말이다.\n"
        "[같이 볼 것] 강의 중 퀴즈 · 손들기 화면의 기준은 038, 결말을 숨기고 묻는 법은 034.\n[판단] 결론 띠는 우리 의견이다.\n" + SRC)


# ───────── 없는 효과: 지금 요소로 그린 정지 견본 ─────────
def frame(p, k, no, name, when, st="없음"):
    x0 = 110 + k * 870; f, c, sk = G.ST[st]; kw = dict(stroke=sk, sw=2) if sk else {}
    e = [D.card(p, x0, 240, 830, 620, anim="rise", dur=0.5, delay=k * 0.15),
         T(p, x0 + 24, 262, 92, 40, st, fs=24, color=c, weight=800, align="center", valign="middle", fill=f, radius=20, pad=0, lh=1.0, anim="fade", delay=0.2 + k * 0.15, **kw),
         T(p, x0 + 132, 258, 680, 48, "<b>%s</b>&nbsp; %s" % (no, name), fs=30, color=NAVY, weight=800, lh=1.3, anim="fade", delay=0.2 + k * 0.15),
         S(p, x0 + 24, 322, 782, 380, PALE, shape="rect", radius=10, anim="fade", delay=0.25 + k * 0.15),
         T(p, x0 + 24, 718, 782, 130, when, fs=26, color=INK, weight=500, lh=1.45, anim="fade", delay=0.3 + k * 0.15)]
    return e, x0 + 24, 322


def A(p, d=0.4): return dict(anim="fade", delay=d)


def d_count(p, ox, oy):
    e = [T(p, ox + 24, oy + 16, 500, 40, "몇 번이 맞다고 생각합니까? (숫자는 예시)", fs=24, color=MUT, weight=700, **A(p))]
    for k, (v, hot) in enumerate([(12, 0), (7, 1), (3, 0)]):
        y = oy + 76 + k * 84
        e += [T(p, ox + 24, y, 60, 64, "①②③"[k], fs=36, color=NAVY, weight=800, valign="middle", lh=1.0, **A(p)),
              S(p, ox + 90, y + 8, v * 28, 48, ORG if hot else GRY, shape="rect", radius=6, **A(p)),
              T(p, ox + 100 + v * 28, y, 90, 64, "%d명" % v, fs=30, color=NAVY, weight=800, valign="middle", lh=1.0, **A(p))]
    e += [S(p, ox + 520, oy + 76, 238, 232, NAVY, radius=12, **A(p)), T(p, ox + 520, oy + 92, 238, 40, "점수판", fs=24, color=SOFT, weight=700, align="center", lh=1.2, **A(p)),
          T(p, ox + 520, oy + 140, 238, 90, "3 : 2", fs=72, color=WHITE, weight=900, align="center", lh=1.1, font="mono", **A(p)),
          T(p, ox + 520, oy + 244, 238, 40, "1조 · 2조", fs=24, color=SOFT, weight=600, align="center", lh=1.2, **A(p))]
    return e


def d_pick(p, ox, oy):
    e = []
    for k in range(5):
        e.append(T(p, ox + 40, oy + 30 + k * 64, 250, 54, "교육생 %02d" % [3, 11, 7, 24, 18][k], fs=26, color=MUT, weight=600, align="center", valign="middle", lh=1.0, fill=WHITE, stroke=LINE, sw=2, radius=8, pad=0, alpha=0.55 if k != 2 else 1, **A(p)))
    e += [T(p, ox + 310, oy + 150, 90, 80, "→", fs=60, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **A(p)),
          T(p, ox + 420, oy + 96, 330, 190, "교육생 07", fs=50, color=NAVY, weight=900, align="center", valign="middle", lh=1.1, fill=WHITE, stroke=ORG, sw=5, radius=14, pad=0, **A(p)),
          T(p, ox + 420, oy + 300, 330, 40, "번호는 예시 · 이름은 싣지 않음", fs=24, color=MUT, weight=600, align="center", lh=1.2, **A(p))]
    return e


def d_scale(p, ox, oy):
    e = [S(p, ox + 20, oy + 330, 742, 4, NAVY, shape="rect", radius=0, **A(p)), T(p, ox + 24, oy + 12, 500, 40, "모습만 그린 것 — 축척 아님", fs=24, color=MUT, weight=700, **A(p))]
    for x, w, h, t, c in [(60, 34, 70, "사람", ORG), (150, 52, 88, "문", GRY), (260, 200, 124, "소방차", NAVY), (520, 210, 270, "건물", GRY)]:
        e += [S(p, ox + x, oy + 330 - h, w, h, c, shape="rect", radius=4, **A(p)), T(p, ox + x - 40, oy + 338, w + 80, 36, t, fs=24, color=NAVY, weight=700, align="center", lh=1.2, **A(p))]
    return e


def d_lens(p, ox, oy):
    return [I(p, ox, oy, 782, 380, FIRE, radius=10, **A(p)),
            S(p, ox + 270, oy + 80, 230, 230, "rgba(232,89,12,.42)", shape="ellipse", stroke=WHITE, sw=6, **A(p, 0.5)),
            T(p, ox + 510, oy + 150, 250, 80, "렌즈 안만<br>다른 모습", fs=26, color=WHITE, weight=800, lh=1.3, fill="rgba(11,27,51,.78)", radius=8, pad=10, **A(p, 0.55)),
            T(p, ox + 14, oy + 326, 380, 40, "설명용 그림 · 실제 현장 아님", fs=24, color=WHITE, weight=600, lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, **A(p, 0.5))]


def d_explode(p, ox, oy):
    parts = ["면체", "압력조정기", "등지게", "공기용기"]; e = [T(p, ox + 30, oy + 12, 200, 40, "전", fs=24, color=MUT, weight=800, **A(p)), T(p, ox + 400, oy + 12, 200, 40, "후", fs=24, color=ORG, weight=800, **A(p))]
    for k, t in enumerate(parts):
        e.append(S(p, ox + 60, oy + 70 + k * 62, 170, 60, [GRY, NAVY, GRY, NAVY][k], shape="rect", radius=6, **A(p)))
        y = oy + 60 + k * 80
        e += [S(p, ox + 400, y, 170, 60, [GRY, NAVY, GRY, NAVY][k], shape="rect", radius=6, **A(p, 0.5)),
              S(p, ox + 574, y + 29, 40, 3, ORG, shape="rect", radius=0, **A(p, 0.55)),
              T(p, ox + 620, y + 8, 160, 44, t, fs=26, color=NAVY, weight=800, lh=1.2, **A(p, 0.55))]
    e.append(T(p, ox + 260, oy + 150, 110, 80, "→", fs=60, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **A(p)))
    return e


def d_quad(p, ox, oy):
    e = []
    for k, (t, s) in enumerate([("지휘", "지휘권 선언"), ("진압", "2층 진입"), ("구조", "3층 검색"), ("구급", "분류 시작")]):
        x = ox + 16 + (k % 2) * 380; y = oy + 14 + (k // 2) * 150
        e += [S(p, x, y, 370, 140, NAVY, radius=8, **A(p)), T(p, x + 18, y + 14, 200, 40, t, fs=26, color=AMB, weight=800, lh=1.2, **A(p)),
              T(p, x + 18, y + 64, 340, 50, s, fs=30, color=WHITE, weight=700, lh=1.2, **A(p))]
    e += [S(p, ox + 16, oy + 330, 750, 10, GRY, shape="rect", radius=5, **A(p)), S(p, ox + 16, oy + 330, 300, 10, ORG, shape="rect", radius=5, **A(p, 0.5)),
          S(p, ox + 304, oy + 320, 30, 30, ORG, shape="ellipse", **A(p, 0.5)), T(p, ox + 350, oy + 340, 400, 36, "14:41 — 네 칸이 같은 시각 (예시)", fs=24, color=NAVY, weight=700, lh=1.2, **A(p, 0.5))]
    return e


def d_cond(p, ox, oy):
    e = [T(p, ox + 24, oy + 10, 740, 40, "흐름은 예시 — 측정값 아님", fs=24, color=MUT, weight=700, **A(p))]
    for k, (t, h) in enumerate([("문 닫힘", 150), ("문 열림", 70)]):
        x = ox + 24 + k * 386
        e += [S(p, x, oy + 60, 350, 250, WHITE, shape="rect", radius=4, stroke=NAVY, sw=3, **A(p)),
              S(p, x + 3, oy + 63, 344, h, "rgba(58,66,84,.75)", shape="rect", radius=0, **A(p, 0.5)),
              T(p, x, oy + 318, 350, 44, t, fs=28, color=ORG if k else NAVY, weight=800, align="center", lh=1.2, **A(p))]
    e += [S(p, ox + 24 + 386 + 340, oy + 180, 14, 120, PALE, shape="rect", radius=0, **A(p, 0.5)),
          T(p, ox + 600, oy + 200, 150, 60, "연기 →", fs=28, color=NAVY, weight=800, align="right", lh=1.2, **A(p, 0.55))]
    return e


def d_pano(p, ox, oy):
    e = [S(p, ox + 16, oy + 20, 750, 280, DK, radius=40, **A(p)), T(p, ox + 30, oy + 120, 70, 80, "◀", fs=44, color=SOFT, weight=800, align="center", valign="middle", lh=1.0, **A(p)),
         T(p, ox + 682, oy + 120, 70, 80, "▶", fs=44, color=SOFT, weight=800, align="center", valign="middle", lh=1.0, **A(p)),
         T(p, ox + 200, oy + 44, 380, 40, "돌려 보는 현장 사진 자리", fs=24, color=SOFT, weight=600, align="center", lh=1.2, **A(p))]
    for k, (x, y, hit) in enumerate([(210, 150, 1), (400, 110, 0), (560, 190, 0)]):
        e.append(T(p, ox + x, oy + y, 64, 64, "1" if hit else "?", fs=30, color=WHITE, weight=900, align="center", valign="middle", lh=1.0, fill=ORG if hit else "rgba(255,255,255,.12)", stroke=None if hit else SOFT, sw=0 if hit else 3, radius=32, pad=0, **A(p, 0.5)))
    e.append(T(p, ox + 16, oy + 320, 750, 44, "찾은 곳 1 / 3", fs=28, color=NAVY, weight=800, align="center", lh=1.2, **A(p, 0.5)))
    return e


def d_ecg(p, ox, oy):
    e = [S(p, ox + 16, oy + 20, 750, 220, DK, radius=10, **A(p)), S(p, ox + 40, oy + 128, 702, 3, "#5FD08A", shape="rect", radius=0, **A(p)),
         T(p, ox + 16, oy + 50, 750, 60, "파형 자리 — 공식 교재의 그림을 넣는 곳", fs=26, color=SOFT, weight=700, align="center", lh=1.2, **A(p)),
         T(p, ox + 16, oy + 160, 750, 50, "이 견본은 파형을 지어 그리지 않았습니다", fs=24, color=SOFT, weight=500, align="center", lh=1.2, **A(p))]
    for k in range(3):
        e.append(T(p, ox + 110 + k * 200, oy + 270, 170, 64, "리듬 %d" % (k + 1), fs=28, color=WHITE if k == 0 else NAVY, weight=800, align="center", valign="middle", lh=1.0, fill=ORG if k == 0 else WHITE, stroke=None if k == 0 else LINE, sw=0 if k == 0 else 2, radius=32, pad=0, **A(p, 0.5)))
    return e


def d_focus(p, ox, oy):
    e = []
    for k, t in enumerate(["전 — 앞사람이 또렷", "후 — 뒷사람이 또렷"]):
        x = ox + 16 + k * 386; near, far = (1, 0.22) if k == 0 else (0.22, 1)
        e += [S(p, x, oy + 20, 364, 290, WHITE, shape="rect", radius=6, stroke=LINE, sw=2, **A(p)),
              S(p, x + 60, oy + 90, 80, 80, NAVY, shape="ellipse", alpha=near, **A(p)), S(p, x + 40, oy + 176, 120, 134, NAVY, radius=30, alpha=near, **A(p)),
              S(p, x + 230, oy + 70, 54, 54, ORG, shape="ellipse", alpha=far, **A(p)), S(p, x + 216, oy + 130, 82, 100, ORG, radius=22, alpha=far, **A(p)),
              T(p, x, oy + 320, 364, 44, t, fs=26, color=NAVY, weight=800, align="center", lh=1.2, **A(p))]
    return e


def d_dots(p, ox, oy):
    r = random.Random(49); e = []
    for k in range(46):
        s = r.choice([8, 10, 12, 14]); e.append(S(p, ox + 20 + r.randint(0, 290), oy + 30 + r.randint(0, 300), s, s, r.choice([ORG, AMB, SKY, GRY]), shape="ellipse", **A(p)))
    e += [T(p, ox + 340, oy + 150, 90, 80, "→", fs=60, color=ORG, weight=900, align="center", valign="middle", lh=1.0, **A(p)),
          I(p, ox + 440, oy + 70, 320, 220, FIRE, radius=10, **A(p, 0.5)), T(p, ox + 440, oy + 300, 320, 40, "모여서 사진이 됨 (설명용 그림)", fs=24, color=MUT, weight=600, align="center", lh=1.2, **A(p, 0.5))]
    return e


def d_tree(p, ox, oy):
    e = [S(p, ox + 376, oy + 270, 30, 80, "#8A6F52", shape="rect", radius=4, **A(p))]
    for row in range(7):
        n = row + 2
        for k in range(n):
            e.append(S(p, ox + 391 - n * 17 + k * 34 + 9, oy + 36 + row * 34, 16, 16, [ORG, AMB, SKY][(row + k) % 3], shape="ellipse", **A(p, 0.4 + row * 0.04)))
    e += [T(p, ox + 30, oy + 150, 250, 90, "알갱이가<br>아래에서 위로", fs=26, color=NAVY, weight=800, lh=1.35, **A(p)), T(p, ox + 560, oy + 150, 200, 90, "나무 모양으로<br>자람", fs=26, color=NAVY, weight=800, lh=1.35, **A(p))]
    return e


def d_city(p, ox, oy):
    e = [S(p, ox, oy + 300, 782, 80, GRY2, shape="rect", radius=0, **A(p))]
    for x, w, h in [(10, 120, 280), (140, 90, 210), (240, 70, 150), (320, 50, 100), (412, 50, 110), (472, 70, 160), (552, 90, 220), (652, 120, 290)]:
        e.append(S(p, ox + x, oy + 320 - h, w, h, NAVY if w >= 90 else "#3A5687", shape="rect", radius=3, **A(p)))
    e += [S(p, ox + 386, oy + 150, 10, 190, ORG, shape="rect", radius=5, **A(p, 0.5)), T(p, ox + 351, oy + 104, 80, 50, "▲", fs=36, color=ORG, weight=900, align="center", lh=1.0, **A(p, 0.5)),
          T(p, ox + 250, oy + 20, 282, 70, "카메라가 건물 사이로<br>날아 들어감", fs=24, color=NAVY, weight=800, align="center", lh=1.3, **A(p, 0.5))]
    return e


def d_pen(p, ox, oy):
    return [T(p, ox + 60, oy + 60, 660, 90, "잔압 <b>55 bar</b> 에서 경보", fs=52, color=NAVY, weight=700, align="center", lh=1.2, **A(p)),
            S(p, ox + 248, oy + 50, 190, 104, "none", shape="ellipse", stroke=ORG, sw=6, **A(p, 0.5)),
            T(p, ox + 440, oy + 150, 90, 70, "↖", fs=56, color=ORG, weight=900, align="center", lh=1.0, **A(p, 0.55)),
            T(p, ox + 520, oy + 176, 160, 44, "여기를 봄", fs=26, color=ORG, weight=800, lh=1.2, **A(p, 0.55)),
            T(p, ox + 60, oy + 250, 300, 70, "40 bar", fs=44, color=MUT, weight=700, align="center", lh=1.2, **A(p)),
            T(p, ox + 150, oy + 236, 120, 100, "×", fs=90, color=RED, weight=900, align="center", lh=1.0, **A(p, 0.55)),
            T(p, ox + 380, oy + 262, 380, 60, "틀린 값에는 가위표", fs=26, color=NAVY, weight=700, lh=1.2, **A(p, 0.55))]


GAL = [("수업 도구 둘 — 세어 주고, 뽑아 줍니다", "둘 다 수업 시간을 줄여 줍니다. 명단은 기기 밖으로 나가지 않아야 합니다",
        ("15", "손들기 집계 · 점수판", "언제: 질문에 손든 수를 바로 보여 줄 때, 조별 점수를 쌓을 때.<br>지금은 손을 들게 하고 말로 셉니다.", d_count, "없음"),
        ("14", "이름 뽑기 · 조 편성", "언제: 발표자 · 실습 조를 공정하게 정할 때.<br>명단은 개인정보라 그 기기에만 둡니다.", d_pick, "없음")),
       ("견주기 둘 — 크기를 나란히, 겉과 속을 한자리에", "견주는 화면에는 기준이 되는 것 하나가 늘 함께 보여야 합니다 (우리 판단)",
        ("44", "실제 크기 비교", "언제: 사다리 · 건물 높이처럼 말로는 감이 안 오는 크기.<br>사람 → 문 → 소방차 → 건물 순으로 커집니다.", d_scale, "없음"),
        ("29", "투시 렌즈", "언제: 겉과 속을 같은 자리에서 견줄 때.<br>열화상 느낌은 연출입니다. 판독 교육에는 실제 영상을 씁니다.", d_lens, "없음")),
       ("구조와 팀 — 떼어 보이고, 같은 시각을 나란히 놓습니다", "네 화면은 시각 막대 하나에 묶여 있어야 뜻이 있습니다",
        ("36", "단계별 분해", "언제: 장비의 구조와 조립 순서.<br>부품이 떨어지며 이름표가 붙습니다. 이름은 교재로 확인합니다.", d_explode, "없음"),
        ("40", "네 화면 동시 진행", "언제: 같은 시각에 팀마다 무엇을 하는지 맞춰 볼 때.<br>지휘 · 진압 · 구조 · 구급이 한 시각 막대를 따라갑니다.", d_quad, "없음")),
       ("모의와 체험 — 조건을 바꾸고, 둘러보게 합니다", "둘 다 준비물이 큽니다. 계산 규칙과 360도 사진이 먼저 있어야 합니다",
        ("34", "조건 바꿔 보기", "언제: 문 · 창 · 배연처럼 조건 하나가 결과를 바꾸는 것.<br>단추를 누르면 연기 흐름이 달라집니다.", d_cond, "없음"),
        ("38", "360도 사진", "언제: 현장을 둘러보며 위험한 곳을 스스로 찾게 할 때.<br>360도로 찍은 사진이 따로 필요합니다.", d_pano, "없음")),
       ("심전도와 초점 — 정확해야 하는 것, 눈길을 옮기는 것", "심전도는 효과보다 파형이 맞는지가 먼저입니다",
        ("16", "심전도 리듬 바꿔 보기", "언제: 리듬에 따라 대응이 갈리는 것을 보일 때.<br>파형은 공식 교재 그림으로만 넣습니다.", d_ecg, "없음"),
        ("27", "초점 이동", "언제: 한 장면에서 눈길을 앞사람에서 뒷사람으로 옮길 때.<br>또렷한 쪽이 바뀝니다.", d_focus, "없음")),
       ("배경 둘 — 알갱이가 모이고, 자랍니다", "표지와 마무리에 한 번입니다. 내용 장에는 쓰지 않습니다 (받은 자료의 원칙)",
        ("1", "사진이 빛 알갱이로 모이기", "언제: 표지.<br>흩어진 빛 알갱이가 모여 사진이 됩니다.", d_dots, "없음"),
        ("8", "빛 알갱이 나무", "언제: 마무리 장.<br>알갱이가 자라 나무 모양이 됩니다.", d_tree, "없음")),
       ("도시 비행과 손글씨 표시", "손글씨 표시는 「비슷」에서 모자란 부분입니다. 넣으면 쓸 자리가 많습니다 (우리 판단)",
        ("7", "도시를 날아가는 장면", "언제: 표지 배경.<br>지금은 만든 영상을 배경으로 넣어 대신합니다.", d_city, "없음"),
        ("37", "손글씨 표시", "지금은 형광펜 · 밑줄만 그려집니다. 손으로 그린 듯한 동그라미 · 화살표 · 가위표가 그려지는 것은 없습니다.", d_pen, "비슷"))]


def gallery(i):
    title, band, a, b = GAL[i]; p = "y%d" % i
    els = base(p, "없는 효과 — 정지 견본 %d / %d" % (i + 1, len(GAL)), title)
    for k, (no, name, when, fn, st) in enumerate((a, b)):
        fr, ox, oy = frame(p, k, no, name, when, st)
        els += fr + fn(p, ox, oy)
    els += D.band(p, band, 1, y=892)
    return D.slide("x-gal%d" % (i + 1), els, D.light_bg(i),
        "[클릭] 1 결론 띠.\n[정지 견본] 두 그림 모두 지금 있는 요소(도형 · 글 · 그림)로 그린 것이고 움직이지 않는다. 받은 자료의 화면을 본뜬 것이 아니라 요약의 설명을 읽고 우리가 그렸다 — 실제 모습과 다를 수 있다.\n"
        "[왼쪽] %s장 %s. [오른쪽] %s장 %s.\n[예시] 그림 속 숫자 · 시각 · 번호 · 흐름 방향은 모두 지어낸 것이다.\n[엔진] 이 효과들은 만들지 않았다. 넣을지는 사용자가 고른다(「없는 효과」 한눈에 장).\n" % (a[0], a[1], b[0], b[1]) + SRC)


# ───────── 끼워 넣기 ─────────
INS = {"letters": [spin, lights], "turns": [opening], "point": [wall, wall2], "flow": [route, vpause], "versus": [people], "sim": [evac], "klass": [predict]}
SWAP = [("경로 따라 움직이기 A15 — 시연은 039 「따라가는 길」", "경로 따라 움직이기 A15 — 시연은 다음 장"),
        ("클릭하면 영상이 멈추고 설명이 나옴 — 공기호흡기 교안 24장", "클릭하면 영상이 멈춤 — 시연은 다다음 장"),
        ("질문 → 초시계 → 정답 공개(C5) — 견본은 038 · 034", "질문 → 초시계 → 정답 공개(C5) — 시연은 다음 장"),
        ("모핑 돋보기 T10 — 누른 자리에서 커지지는 않음", "모핑 돋보기 T10 — 시연은 다음 두 장"),
        ("점을 도형으로 직접 그림 — 시연은 047", "점을 도형으로 직접 그림 — 시연은 다음 장"),
        ("시네마틱 표지 — 견본과 만드는 법은 022", "시네마틱 표지 — 시연은 다음 장, 만드는 법은 022"),
        ("교안 전용 모의 장치는 있음(다수사상자 흐름) — 대피용은 없음", "점 여러 개의 경로로 흉내 — 시연은 다음 장"),
        ("이 교안의 시연 — 모두 지금 있는 효과로 만들어 네 가지 화면 크기에서 띄워 봄", "이 교안의 시연과 정지 견본 — 모두 지금 있는 효과 · 요소로 만들어 네 가지 화면 크기에서 띄워 봄")]


def main():
    d = json.load(open(PATH, encoding="utf-8"))
    if any(s["id"] == "x-spin" for s in d["slides"]): raise SystemExit("이미 끼운 교안입니다 — 다시 돌리지 않습니다")
    raw = json.dumps(d["slides"], ensure_ascii=False)
    for a, b in SWAP:
        assert raw.count(json.dumps(a, ensure_ascii=False)[1:-1]) == 1, a
        raw = raw.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    old = json.loads(raw); out = []
    for s in old:
        if s["id"] == "backdrop":   # 4장 사진의 물줄기 자리에 물결 반짝임을 더함(4번 「비슷」의 시연)
            im = next(e for e in s["els"] if e.get("type") == "image")
            im["fx"].append({"t": "glint", "x": 84, "y": 63, "r": 9, "h": 6, "n": 16, "k": "line", "c": "white", "a": 0.8})
            s["notes"] = s["notes"].replace("[차이] 4장", "[4장 시연] 사진 오른쪽 아래 물줄기 자리에 glint(물결 반짝임)를 얹었다 — 물이 흐르지는 않고 반짝이기만 한다.\n[차이] 4장")
        if s["id"] == "missing":
            for i in range(len(GAL)): out.append(gallery(i))
            s["notes"] = "[앞 일곱 장] 없는 14가지 가운데 13가지와 「손글씨 표시」의 모자란 부분을 정지 견본으로 그렸다(17 사진 비교 밀기는 「견주기와 숫자」 장에 있다).\n" + s["notes"]
        out.append(s)
        for fn in INS.get(s["id"], []): out.append(fn())
    N = len(out)
    for n, s in enumerate(out, 1):
        for e in s["els"]:
            if e.get("id") == "fp": e["html"] = "%d / %d" % (n, N)
            if e.get("id") == "fb": e["w"] = max(8, round(1700 * n / N))
    ids = [s["id"] for s in out]; assert len(ids) == len(set(ids))
    for k, s in enumerate(out):
        steps = sorted({e.get("step", 0) for e in s["els"]} | {e["exit"] for e in s["els"] if e.get("exit")})
        small = [e["id"] for e in s["els"] if e.get("fs") and e["fs"] < 24]
        if small: print("! %d장 24 미만 글자:" % (k + 1), small)
        if set(range(0, max(steps) + 1)) - set(steps) - {0}: print("! %d장 빈 클릭 번호:" % (k + 1), steps)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    d["slides"] = out; d["modified"] = now
    d["subtitle"] = "받은 효과 견본 45가지를 TAESTEP 효과와 견줌 · 되는 것은 직접 움직이는 시연과 시킬 말 · 없는 것은 정지 견본"
    json.dump(d, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ip = os.path.join(ROOT, "taestep", "decks", "index.json"); idx = json.load(open(ip, encoding="utf-8"))
    for it in idx["items"]:
        if it.get("id") == D.id: it["slides"] = N; it["modified"] = now; it["subtitle"] = d["subtitle"]
    json.dump(idx, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved", N, "장")


if __name__ == "__main__":
    main()
