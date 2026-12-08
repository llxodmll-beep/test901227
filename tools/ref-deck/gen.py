#!/usr/bin/env python3
# 소방 레퍼런스 교안(TAESTEP) 생성기 — 내용은 data.py, 모양은 여기.
# 쓰는 법: python3 tools/ref-deck/gen.py  → taestep/decks/<ID>.json 을 새로 씀
# 주의: 웹 편집기에서 그림을 넣은 뒤에는 이 생성기로 덮어쓰지 말 것(사진 자리가 비워짐).
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from data import CATS, ID, TITLE

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NAVY = "#0B1B33"; INK = "#1B2B44"; MUT = "#4A5A75"; LINE = "#B8C2D3"; ORG = "#E8590C"; BOX = "#F4F6FA"
WBG = "media/drone2nd-white-bg.jpg"; DBG = "linear-gradient(120deg, #06101F 0%, #0B1B33 55%, #10264A 100%)"

cnt = [0]
def nid(p):
    cnt[0] += 1
    return "%s-%03d" % (p, cnt[0])

def T(p, x, y, w, h, html, fs=26, color=INK, weight=500, align="left", lh=1.4, **kw):
    e = dict(id=nid(p), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color,
             weight=weight, align=align, lh=lh); e.update(kw); return e

def S(p, x, y, w, h, fill, html="", fs=26, color="#FFFFFF", shape="round", radius=16, **kw):
    e = dict(id=nid(p), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html,
             fs=fs, color=color, radius=radius); e.update(kw); return e

def light_bg(seed):
    xs = [(18, 22), (82, 78), (70, 20), (25, 80)][seed % 4]
    return {"src": WBG, "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.6, "amt": 0.5,
            "fx": [{"t": "aura", "x": xs[0], "y": xs[1], "r": 40, "c": "orange", "a": 0.25},
                   {"t": "aura", "x": 100 - xs[0], "y": 100 - xs[1], "r": 40, "c": "sky", "a": 0.25},
                   {"t": "dust", "x": 50, "y": 50, "r": 100, "c": "navy", "n": 10, "a": 0.3}]}

def dark_bg():
    return {"fill": DBG, "fx": [{"t": "embers", "x": 30, "y": 100, "r": 60, "c": "amber", "a": 0.4, "s": 0.5, "n": 10},
                                {"t": "sweep", "d": 0.8, "a": 0.3}]}

TAGS = {"@": ("#2B8A3E", "근거"), "%": ("#7048E8", "블로그"), "^": ("#0E7C70", "기존교안"), "#": ("#1F6FB2", "사진"), "~": ("#6B778C", "추정"), "?": (ORG, "확인")}
def mark(t):
    if t[:1] in TAGS:
        c, w = TAGS[t[:1]]
        return '<b><span style="color:%s">[%s]</span></b> %s' % (c, w, t[1:])
    return t

def chrome(p, n, total, kicker, dark=False):
    """머리 줄 · 바닥 줄 · 진행 막대(장끼리 같은 id → morph 로 이어짐)."""
    c1 = "#C9D3E3" if dark else MUT
    return [
        dict(id="kb", type="shape", x=110, y=88, w=56, h=6, shape="rect", fill=ORG, radius=0, html=""),
        dict(id="kk", type="text", x=184, y=70, w=1300, h=40, html=kicker, fs=24, color=c1, weight=700, lh=1.4, ls=0.08),
        dict(id="fl", type="shape", x=110, y=1010, w=1700, h=2, shape="rect", fill="#4A5A75" if dark else LINE, radius=0, html=""),
        dict(id="fn", type="text", x=110, y=1022, w=1100, h=36, html=TITLE, fs=24, color=c1, weight=500, lh=1.4),
        dict(id="fp", type="text", x=1510, y=1022, w=300, h=36, html="%d / %d" % (n, total), fs=24,
             color="#FFFFFF" if dark else NAVY, weight=800, align="right", lh=1.4),
        dict(id="fb", type="shape", x=110, y=1007, w=max(8, round(1700 * n / total)), h=6, shape="rect", fill=ORG, radius=0, html=""),
    ]

def slide(sid, els, bg, notes="", dark=False, **kw):
    s = dict(id=sid, layout="free", bare=True, els=els, bg=bg, notes=notes, tr="morph")
    s.update(kw); return s

DEFAULT_VIEWS = ["전면", "좌측면", "우측면", "후면"]

def item_slide(cat, ci, it, n, total):
    p = it["id"]
    els = chrome(p, n, total, "%02d  %s" % (ci + 1, cat["name"]))
    els.append(T(p, 110, 116, 1120, 90, it["name"], fs=56, color=NAVY, weight=800, lh=1.2, anim="blur", dur=0.6))
    st = it.get("status", "초안 · 사진 보완 필요")
    ok = "필요" not in st
    els.append(S(p, 1440, 128, 370, 52, "#FFFFFF", html="<b>%s</b>" % st, fs=24, color="#2B8A3E" if ok else ORG,
                 radius=26, stroke="#2B8A3E" if ok else ORG, sw=2, anim="fade", delay=0.3))
    # 사진 자리 2×2
    photos = it.get("photos")
    views = [ph["label"] for ph in photos] if photos else (it.get("views") or cat.get("views") or DEFAULT_VIEWS)
    vp = {} if photos else it.get("vp", {})
    X0, Y0, W, H, G = 110, 232, 530, 360, 22
    n_ = len(views)
    for k, v in enumerate(views):
        x = X0 + (k % 2) * (W + G); y = Y0 + (k // 2) * (H + G)
        if photos and n_ == 1: x, y, W, H = X0, Y0, 2 * 530 + G, 2 * 360 + G
        elif photos and n_ in (5, 6):
            W = (2 * 530 + G - 2 * G) // 3; H = 360; x = X0 + (k % 3) * (W + G); y = Y0 + (k // 3) * (H + G)
        elif photos and n_ == 2 and it.get("stack"): x, y, W, H = X0, Y0 + k * (360 + G), 2 * 530 + G, 360
        elif photos and n_ == 2: x, y, W, H = X0 + k * (530 + G), Y0, 530, 2 * 360 + G
        elif photos and n_ == 3 and k == 2: x, y, W, H = X0, Y0 + 360 + G, 2 * 530 + G, 360
        else: W, H = 530, 360
        if photos:
            els.append(S(p, x, y, W, H, "#FFFFFF", shape="round", radius=14, stroke=LINE, sw=2,
                         anim="fade", dur=0.4, delay=0.15 + 0.08 * k))
            els.append(dict(id=nid(p), type="image", x=x + 10, y=y + 70, w=W - 20, h=H - 80, src=photos[k]["src"],
                            fit="contain", radius=8, anim="zoom", dur=0.6, delay=0.2 + 0.08 * k))
            els.append(T(p, x + 18, y + 16, max(170, 30 + 25 * len(v)), 42, v, fs=24, color="#FFFFFF", weight=800, align="center",
                         valign="middle", fill=NAVY, radius=21, pad=0, lh=1.0, anim="fade", dur=0.4, delay=0.2 + 0.08 * k))
            continue
        els.append(S(p, x, y, W, H, BOX, shape="round", radius=14, stroke=LINE, sw=2, dash="8 6",
                     anim="fade", dur=0.4, delay=0.15 + 0.08 * k))
        els.append(T(p, x + 18, y + 16, 170, 42, v, fs=24, color="#FFFFFF", weight=800, align="center", valign="middle",
                     fill=NAVY, radius=21, pad=0, lh=1.0, anim="fade", dur=0.4, delay=0.2 + 0.08 * k))
        els.append(T(p, x + 200, y + 18, W - 220, 40, "사진 넣을 자리", fs=24, color="#8A96AA", weight=600,
                     align="right", lh=1.4, anim="fade", dur=0.4, delay=0.2 + 0.08 * k))
        pt = vp.get(v, "")
        if pt:
            els.append(T(p, x + 18, y + H - 150, W - 36, 138, pt, fs=24, color=INK, weight=500, lh=1.35,
                         valign="bottom", anim="fade", dur=0.4, delay=0.3 + 0.08 * k))
    # 오른쪽 설명
    RX, RW = 1222, 588
    els.append(S(p, RX, 232, RW, 742, "#FFFFFF", radius=16, stroke=LINE, sw=2, anim="fade", dur=0.4, delay=0.1))
    els.append(S(p, RX, 232, 8, 742, ORG, shape="rect", radius=0, anim="wipe", dur=0.5, delay=0.2))
    y = 254
    els.append(T(p, RX + 34, y, RW - 60, 40, "무엇인가", fs=24, color=ORG, weight=800, anim="fade", delay=0.3)); y += 42
    hd = it["desc"]; lines = max(2, -(-len(hd) // 21))
    h = int(lines * 24 * 1.4) + 8
    els.append(T(p, RX + 34, y, RW - 60, h, hd, fs=24, color=INK, weight=600, lh=1.4, anim="fade", delay=0.35)); y += h + 18
    els.append(T(p, RX + 34, y, RW - 60, 40, "알아보는 포인트", fs=24, color=ORG, weight=800, anim="fade", delay=0.4)); y += 42
    pts = "".join("<li>%s</li>" % mark(t) for t in it["points"])
    bottom = 974 - 20 - (70 if photos else 0)
    els.append(T(p, RX + 34, y, RW - 60, bottom - y, "<ul>%s</ul>" % pts, fs=24, color=INK, weight=500, lh=1.38,
                 anim="fade", delay=0.45))
    if photos:
        els.append(T(p, RX + 34, 974 - 80, RW - 60, 64, it.get("credit", "사진 ㈜다원 dawon119.com"), fs=24, color=MUT, weight=600, lh=1.3,
                     valign="bottom", anim="fade", delay=0.5, **({"link": "url:" + it.get("url", "https://dawon119.com/")} if it.get("url", "x") else {})))
    notes = "[용도] 이미지 만들 때 · 교안 그림 고를 때 참고하는 레퍼런스 장.\n"
    notes += "[설명] " + it["desc"] + "\n"
    if it.get("prompt"):
        notes += "[그림 프롬프트 초안 · 영어]\n" + it["prompt"] + "\n"
    notes += "[출처] " + (it.get("src") or "확인 필요 — 사진 · 제원 자료를 받으면 적음") + "\n"
    if it.get("check"):
        notes += "[확인 필요] " + it["check"] + "\n"
    if photos:
        notes += (it.get("credit_note") or "[사진 출처] ㈜다원(dawon119.com) 상품 사진 — 사용자 결정으로 저장소에 복사(2026-12-07). 상품: %s" % ", ".join(sorted(set(it.get("urls") or [it.get("url", "")])))) + "\n"
        notes += "[칸] " + " / ".join("%s = %s" % (ph["label"], ph["src"]) for ph in photos) + "\n"
        notes += "[주의] 좌측면 · 우측면 사진이 없어 받은 사진(전면 · 45° 측면 · 착용 등)으로 대신함. 표시 [사진] = 사진에서 직접 본 것(규정 근거 아님)."
    else:
        notes += "[사진] 전면 · 좌측면 · 우측면 · 후면 자리에 실제 사진을 넣으면 '사진 넣을 자리' 글은 지운다."
    return slide(p, els, light_bg(n), notes, time="참고")

def section_slide(cat, ci, n, total):
    p = "sec%02d" % (ci + 1)
    els = chrome(p, n, total, "소방 레퍼런스", dark=True)
    els.append(T(p, 110, 300, 400, 200, "%02d" % (ci + 1), fs=180, color=ORG, weight=800, lh=1.0, font="mono", anim="blur", dur=0.8))
    els.append(T(p, 110, 520, 1600, 110, cat["name"], fs=80, color="#FFFFFF", weight=800, lh=1.2, anim="rise", dur=0.7, delay=0.2))
    els.append(T(p, 110, 650, 1600, 50, cat["sub"], fs=30, color="#C9D3E3", weight=500, lh=1.4, anim="fade", delay=0.4))
    names = cat.get("brief") or "  ·  ".join(it["name"] for it in cat["items"])
    els.append(S(p, 110, 760, 96, 5, ORG, shape="rect", radius=0, anim="wipe", delay=0.5))
    els.append(T(p, 110, 790, 1700, 160, names, fs=28, color="#FFFFFF", weight=600, lh=1.5, anim="fade", delay=0.6))
    return slide(p, els, dark_bg(), "[구역] %s — %s" % (cat["name"], cat["sub"]), section=cat["name"], tr="fade")

def build():
    from data import EXTRA
    total = 3 + sum(1 + len(c["items"]) + (1 if c.get("table") else 0) for c in CATS) + 1
    slides = []; n = 1
    # 표지
    p = "cover"
    els = [T(p, 110, 120, 1200, 40, "인천소방학교 지휘역량강화센터", fs=26, color="#C9D3E3", weight=700),
           S(p, 110, 330, 96, 6, ORG, shape="rect", radius=0, anim="wipe"),
           T(p, 110, 360, 1500, 260, "소방 레퍼런스<br>차량 · 항공 · 복장 · 계급장 · 헬멧", fs=84, color="#FFFFFF", weight=800, lh=1.25, anim="blur", dur=0.9),
           T(p, 110, 640, 1500, 60, "이미지 만들 때 · 교안 그림 고를 때 펴 보는 참고 장 — 전면 · 좌측면 · 우측면 · 후면", fs=30, color="#C9D3E3", weight=500, anim="fade", delay=0.4),
           T(p, 110, 900, 1500, 40, "초안 %s · 사진과 자료는 계속 보완" % datetime.date.today().strftime("%Y. %m. %d."), fs=24, color="#FFB68A", weight=700, anim="fade", delay=0.6)]
    slides.append(slide("cover", els, dark_bg(), "[표지] 레퍼런스 교안. 발표용이 아니라 찾아보는 참고 장이다.", tr="fade")); n += 1
    # 사용법
    p = "howto"; els = chrome(p, n, total, "쓰는 법")
    els.append(T(p, 110, 116, 1500, 90, "한 장 = 한 가지, 네 방향 사진 + 알아보는 포인트", fs=56, color=NAVY, weight=800, lh=1.2, anim="blur"))
    steps = [("사진 넣기", "편집 화면에서 점선 칸 위에 그림을 올리고 칸 크기에 맞춤(전면 · 좌측면 · 우측면 · 후면)."),
             ("포인트 고치기", "오른쪽 '알아보는 포인트'를 실제 사진과 대조해 고침. 틀린 곳은 Claude 에게 '○○ 고쳐 줘'."),
             ("표시 읽기", "[근거] 법령 · 공식 발표 · [블로그] 소방차 블로그 · [기존교안] 008 교안 기준 · [사진] 다원 상품 사진에서 본 것 · [추정] 일반 형태 · [확인] 근거 없음."),
             ("그림 만들 때", "발표자 노트의 [그림 프롬프트 초안]을 복사해 쓰고, 이 장의 사진을 참고 그림으로 함께 첨부.")]
    for k, (t, d) in enumerate(steps):
        y = 260 + k * 170
        els.append(T(p, 110, y, 90, 90, str(k + 1), fs=48, color="#FFFFFF", weight=800, align="center", valign="middle", fill=ORG, radius=45, pad=0, lh=1.0, step=k + 1, anim="pop"))
        els.append(T(p, 230, y - 4, 1560, 50, t, fs=34, color=NAVY, weight=800, step=k + 1, anim="rise"))
        els.append(T(p, 230, y + 46, 1560, 80, d, fs=26, color=INK, weight=500, step=k + 1, anim="rise"))
    slides.append(slide(p, els, light_bg(1), "[쓰는 법] 클릭 4번. 사진 · 포인트 · 상태 · 프롬프트.")); n += 1
    # 차례(링크)
    p = "toc"; els = chrome(p, n, total, "차례")
    els.append(T(p, 110, 116, 1500, 90, "%d개 구역 — 누르면 그 구역으로 이동" % len(CATS), fs=56, color=NAVY, weight=800, lh=1.2, anim="blur"))
    k0 = n + 1
    for ci, c in enumerate(CATS):
        x = 110 + (ci % 4) * 430; y = 236 + (ci // 4) * 186; L = "slide:sec%02d" % (ci + 1)
        els.append(S(p, x, y, 410, 168, "#FFFFFF", radius=16, stroke=LINE, sw=2, anim="fade", delay=0.04 * ci, link=L))
        els.append(T(p, x + 22, y + 18, 90, 50, "%02d" % (ci + 1), fs=36, color=ORG, weight=800, font="mono", anim="fade", delay=0.04 * ci, link=L))
        els.append(T(p, x + 104, y + 20, 290, 84, c["name"], fs=28, color=NAVY, weight=800, lh=1.3, anim="fade", delay=0.04 * ci, link=L))
        els.append(T(p, x + 104, y + 118, 290, 36, "%d장" % (len(c["items"]) + (1 if c.get("table") else 0)), fs=24, color=MUT, weight=600, anim="fade", delay=0.04 * ci, link=L))
    slides.append(slide(p, els, light_bg(2), "[차례] 칸을 누르면 그 구역 첫 장으로 이동.")); n += 1
    for ci, c in enumerate(CATS):
        slides.append(section_slide(c, ci, n, total)); n += 1
        if c.get("table"):
            p = "tbl%02d" % (ci + 1); els = chrome(p, n, total, "%02d  %s" % (ci + 1, c["name"]))
            els.append(T(p, 110, 116, 1700, 90, c["name"] + " 한눈에 — " + c["sub"].split("—")[-1].strip(), fs=48, color=NAVY, weight=800, lh=1.2, anim="blur"))
            els.append(dict(id=nid(p), type="table", x=110, y=226, w=1700, h=760, rows=c["table"], head=True, stripe=True, fs=24, anim="fade", delay=0.2))
            slides.append(slide(p, els, light_bg(n), "[표] " + c["name"] + "\n[출처] " + c["items"][0].get("src", ""))); n += 1
        for it in c["items"]:
            slides.append(item_slide(c, ci, it, n, total)); n += 1
    # 보완 요청 목록
    p = "todo"; els = chrome(p, n, total, "함께 채울 것")
    els.append(T(p, 110, 116, 1600, 90, "자료가 오면 채울 것 — 우선순위", fs=56, color=NAVY, weight=800, lh=1.2, anim="blur"))
    els.append(T(p, 110, 240, 1700, 740, "<ul>%s</ul>" % "".join("<li>%s</li>" % t for t in EXTRA), fs=28, color=INK, weight=500, lh=1.5, anim="fade"))
    slides.append(slide(p, els, light_bg(3), "[보완 목록] 사용자 · Claude 가 함께 채울 목록.")); n += 1
    assert n - 1 == total, (n, total)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    deck = dict(app="taestep", v=1, id=ID, title=TITLE, subtitle="차량 · 항공 · 복장 · 계급장 · 헬멧 — 네 방향 참고 장",
                audience="교안 · 이미지 제작(본인 · 팀 참고)", minutes=0, theme="paper", transition="fade", stagger=0,
                accent=ORG, org="인천소방학교 지휘역량강화센터 지휘역량팀", footer=TITLE, folder="레퍼런스",
                created=now, modified=now, slides=slides)
    path = os.path.join(ROOT, "taestep", "decks", ID + ".json")
    json.dump(deck, open(path, "w"), ensure_ascii=False, indent=1)
    ix = os.path.join(ROOT, "taestep", "decks", "index.json")
    idx = json.load(open(ix))
    idx["items"] = [i for i in idx["items"] if i["id"] != ID]
    idx["items"].insert(0, dict(id=ID, title=TITLE, subtitle=deck["subtitle"], audience=deck["audience"], minutes=0,
                                slides=len(slides), theme="paper", modified=now, folder="레퍼런스"))
    json.dump(idx, open(ix, "w"), ensure_ascii=False, indent=1)
    print(path, len(slides))

if __name__ == "__main__":
    build()
