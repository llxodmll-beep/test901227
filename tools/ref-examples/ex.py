#!/usr/bin/env python3
# 레퍼런스 교안 「예시 붙이기」(docs/레퍼런스-공통.md 3-1) 공통 도구.
# 생성기를 다시 돌리지 않고, 최신 main 의 교안 JSON 을 그 자리에서 고친다. 같은 편을 두 번 돌리지 않는다(이미 붙였으면 멈춤).
import json, glob, os, sys, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NAVY, INK, MUTED, LINE, ORANGE, RED, GREEN, PALE = "#0B1B33", "#1B2B44", "#4A5A75", "#B8C2D3", "#E8590C", "#B23A2E", "#1E6B4A", "#EEF2F8"

class Deck:
    def __init__(self, no):
        fs = glob.glob(os.path.join(ROOT, "taestep/decks", "레퍼런스 %s *.json" % no))
        assert len(fs) == 1, fs
        self.path = fs[0]; self.d = json.load(open(self.path, encoding="utf-8")); self.no = no
    def slide(self, sid):
        s = [x for x in self.d["slides"] if x.get("id") == sid]; assert len(s) == 1, sid
        if any(str(e.get("id", "")).startswith("ex-") for e in s[0]["els"]): sys.exit("이미 예시를 붙인 장: " + sid)
        return Slide(s[0])
    def save(self):
        self.d["modified"] = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.000Z")
        json.dump(self.d, open(self.path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        ip = os.path.join(ROOT, "taestep/decks/index.json"); ix = json.load(open(ip, encoding="utf-8"))
        for it in ix["items"]:
            if it["id"] == self.d["id"]: it["modified"] = self.d["modified"]; it["slides"] = len(self.d["slides"])
        json.dump(ix, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        small = [(s["id"], e["id"], e["fs"]) for s in self.d["slides"] for e in s["els"] if str(e.get("id", "")).startswith("ex-") and e.get("fs", 99) < 24]
        print("저장", os.path.basename(self.path)[:40], "· 24 미만 글자", small)

class Slide:
    def __init__(self, s): self.s = s; self.n = 0
    def el(self, i): return [e for e in self.s["els"] if e["id"] == i][0]
    def set(self, i, **k): self.el(i).update(k)
    def drop(self, i): self.s["els"] = [e for e in self.s["els"] if e["id"] != i]
    def add(self, e, before=None):
        self.n += 1; e["id"] = "ex-%s-%d" % (self.s["id"], self.n)
        if before:
            k = [j for j, x in enumerate(self.s["els"]) if x["id"] == before][0]; self.s["els"].insert(k, e)
        else: self.s["els"].append(e)
        return e
    def text(self, x, y, w, h, html, fs=24, color=INK, weight=600, align="left", step=0, anim="fade", before=None, **k):
        e = dict(type="text", x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=1.25, valign="middle", step=step, anim=anim, rd=0); e.update(k)  # rd 0 = 휴대폰 세로 읽기 글에서는 뺌(견본 속 글)
        return self.add(e, before)
    def box(self, x, y, w, h, fill="#FFFFFF", stroke=None, sw=2, radius=10, step=0, anim="fade", shape="round", before=None, **k):
        e = dict(type="shape", shape=shape, x=x, y=y, w=w, h=h, fill=fill, radius=radius, html="", step=step, anim=anim)
        if stroke: e.update(stroke=stroke, sw=sw)
        e.update(k); return self.add(e, before)
    def btn(self, x, y, w, h, label, kind="fill", color=ORANGE, fs=24, step=0, anim="fade", **k):
        # 단추 견본 — fill(채운 단추) · line(테두리 단추) · off(흐린 단추)
        if kind == "fill": return self.text(x, y, w, h, label, fs=fs, color="#FFFFFF", weight=800, align="center", fill=color, radius=8, pad=0, step=step, anim=anim, **k)
        if kind == "off": return self.text(x, y, w, h, label, fs=fs, color="#7A879C", weight=700, align="center", fill="#D5DBE6", radius=8, pad=0, step=step, anim=anim, **k)
        self.box(x, y, w, h, "#FFFFFF", NAVY, 2, 8, step, anim, **k)
        return self.text(x, y, w, h, label, fs=fs, color=NAVY, weight=800, align="center", step=step, anim=anim, **k)
    def note(self, line):
        self.s["notes"] = (self.s.get("notes", "").rstrip() + "\n" + line).strip()
