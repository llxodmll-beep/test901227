#!/usr/bin/env python3
# 「매일 레퍼런스 교안」 공통 도구 — 2026-12-24
# 회차마다 r<번호>_<주제>.py 를 하나 만들어 이 파일의 도구로 장을 짓는다(예: r001_ai_camera.py).
# 규칙: CLAUDE.md 「매일 레퍼런스 교안」 · 기록: docs/reference-deck-log.md
# 주의: 이미 올라간 회차의 생성기를 다시 돌리면 웹 편집기에서 고친 내용이 사라진다(돌리기 전에 사용자에게 묻는다).
import json, os, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NAVY = "#0B1B33"; INK = "#1B2B44"; MUT = "#4A5A75"; LINE = "#B8C2D3"; ORG = "#E8590C"; SKY = "#2B6FD6"; PALE = "#EEF2F8"; WHITE = "#FFFFFF"
WBG = "media/drone2nd-white-bg.jpg"
DBG = "linear-gradient(120deg, #06101F 0%, #0B1B33 55%, #10264A 100%)"

class Deck:
    def __init__(self, no, title, subtitle, foot, name=None):  # title = 파일 이름, name = 목록에 보이는 쉬운 제목(CLAUDE.md 「레퍼런스 교안의 이름」)
        self.no = no; self.id = title; self.title = name or title; self.subtitle = subtitle; self.foot = name or foot  # 아래 작은 글씨 = 목록 제목과 같은 이름(2026-12-28)
        self.plan = []; self.cnt = 0
    # ---- 요소 ----
    def nid(self, p):
        self.cnt += 1; return "%s-%03d" % (p, self.cnt)
    def T(self, p, x, y, w, h, html, fs=26, color=INK, weight=500, align="left", lh=1.4, **kw):
        e = dict(id=self.nid(p), type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=lh); e.update(kw); return e
    def S(self, p, x, y, w, h, fill, html="", fs=26, color=WHITE, shape="round", radius=16, **kw):
        e = dict(id=self.nid(p), type="shape", x=x, y=y, w=w, h=h, shape=shape, fill=fill, html=html, fs=fs, color=color, radius=radius); e.update(kw); return e
    def I(self, p, x, y, w, h, src, **kw):
        e = dict(id=self.nid(p), type="image", x=x, y=y, w=w, h=h, src=src, fit="cover", radius=14); e.update(kw); return e
    def L(self, p, x, y, w, h, **kw):
        e = dict(id=self.nid(p), type="line", x=x, y=y, w=w, h=h, stroke=ORG, sw=5, arrow="end"); e.update(kw); return e
    def card(self, p, x, y, w, h, **kw):
        o = dict(radius=18, stroke=LINE, sw=2); o.update(kw); return self.S(p, x, y, w, h, WHITE, **o)
    def H1(self, p, t, fs=54, color=NAVY):
        return self.T(p, 110, 116, 1700, 90, t, fs=fs, color=color, weight=800, lh=1.2, anim="blur", dur=0.6)
    def band(self, p, t, step, y=900):
        """결론 띠(주황) — 그 장의 마지막 클릭"""
        return [self.S(p, 110, y, 1700, 84, ORG, radius=14, step=step, anim="wipe", dur=0.7),
                self.T(p, 140, y, 1640, 84, t, fs=30, color=WHITE, weight=800, valign="middle", lh=1.2, step=step, anim="fade", delay=0.3)]
    def code(self, p, x, y, w, h, txt, fs=24, **kw):
        """복사해 쓰는 지시어 · 프롬프트 칸(고정폭 글꼴)"""
        return self.T(p, x, y, w, h, txt, fs=fs, color=INK, weight=600, font="mono", fill=PALE, radius=10, pad=14, lh=1.4, **kw)
    def tag(self, p, x, y, w, txt, fill=NAVY, **kw):
        return self.T(p, x, y, w, 40, txt, fs=24, color=WHITE, weight=800, align="center", valign="middle", fill=fill, radius=20, pad=0, lh=1.0, **kw)
    # ---- 배경 · 틀 ----
    def light_bg(self, seed):
        xs = [(18, 22), (82, 78), (70, 20), (25, 80)][seed % 4]
        return {"src": WBG, "dim": 0, "tone": "none", "motion": "zoom-in", "speed": 0.6, "amt": 0.5,
                "fx": [{"t": "aura", "x": xs[0], "y": xs[1], "r": 40, "c": "orange", "a": 0.22},
                       {"t": "aura", "x": 100 - xs[0], "y": 100 - xs[1], "r": 40, "c": "sky", "a": 0.22}]}
    def dark_bg(self):
        return {"fill": DBG}
    def chrome(self, n, total, kicker, dark=False):
        c1 = "#C9D3E3" if dark else MUT
        return [dict(id="kb", type="shape", x=110, y=88, w=56, h=6, shape="rect", fill=ORG, radius=0, html=""),
                dict(id="kk", type="text", x=184, y=70, w=1300, h=40, html=kicker, fs=24, color=c1, weight=700, lh=1.4),
                dict(id="fl", type="shape", x=110, y=1010, w=1700, h=2, shape="rect", fill="#4A5A75" if dark else LINE, radius=0, html=""),
                dict(id="fn", type="text", x=110, y=1022, w=1100, h=36, html=self.foot, fs=24, color=c1, weight=500, lh=1.4),
                dict(id="fp", type="text", x=1510, y=1022, w=300, h=36, html="%d / %d" % (n, total), fs=24, color=WHITE if dark else NAVY, weight=800, align="right", lh=1.4),
                dict(id="fb", type="shape", x=110, y=1007, w=max(8, round(1700 * n / total)), h=6, shape="rect", fill=ORG, radius=0, html="")]
    def slide(self, sid, els, bg, notes="", tr="morph", **kw):
        s = dict(id=sid, layout="free", bare=True, els=els, bg=bg, notes=notes, tr=tr); s.update(kw); return s
    def add(self, fn):
        """fn(n, total) → slide dict"""
        self.plan.append(fn); return fn
    # ---- 저장 ----
    def save(self, audience="교안 · 발표 자료 제작(본인 · 팀 참고)", folder="레퍼런스"):
        N = len(self.plan)
        slides = [fn(i + 1, N) for i, fn in enumerate(self.plan)]
        now = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.000Z")
        deck = dict(app="taestep", v=1, id=self.id, title=self.title, subtitle=self.subtitle, audience=audience, minutes=0,
                    theme="paper", transition="fade", stagger=0, org="인천소방학교 지휘역량강화센터", footer=self.foot, folder=folder,
                    slides=slides, modified=now)
        path = os.path.join(ROOT, "taestep", "decks", self.id + ".json")
        json.dump(deck, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        ip = os.path.join(ROOT, "taestep", "decks", "index.json")
        idx = json.load(open(ip, encoding="utf-8"))
        item = dict(id=self.id, title=self.title, subtitle=self.subtitle, audience=audience, minutes=0, slides=N, theme="paper", modified=now, folder=folder)
        idx["items"] = [i for i in idx["items"] if i.get("id") != self.id] + [item]
        json.dump(idx, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        # 점검: 24 미만 글자 · 빈 클릭 번호
        for k, s in enumerate(slides):
            steps = sorted({e.get("step", 0) for e in s["els"]} | {e["exit"] for e in s["els"] if e.get("exit")})
            small = [e["id"] for e in s["els"] if e.get("fs") and e["fs"] < 24]
            if small: print("! %d장 24 미만 글자:" % (k + 1), small)
            mx = max(steps)
            if set(range(0, mx + 1)) - set(steps) - {0}: print("! %d장 빈 클릭 번호:" % (k + 1), steps)
        print("saved", path, N, "장")
