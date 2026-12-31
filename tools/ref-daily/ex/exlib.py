# 레퍼런스 「예시 붙이기」(docs/레퍼런스-공통.md 3-1) 공통 도구 — 올라간 교안 JSON 을 그 자리에서 고친다.
import json, glob, os, copy
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
NAVY, INK, MUTE, ORG, LINE, RED, PALE = "#0B1B33", "#1B2B44", "#4A5A75", "#E8590C", "#B8C2D3", "#C92A2A", "#EEF2F8"

def load(no):
    f = glob.glob(os.path.join(ROOT, f"taestep/decks/레퍼런스 {no} *.json"))[0]
    return f, json.load(open(f, encoding="utf-8"))

def save(f, d, mod):
    d["modified"] = mod
    open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))

def T(id, x, y, w, h, html, fs=26, color=INK, weight=600, **k):
    e = {"id": id, "type": "text", "x": x, "y": y, "w": w, "h": h, "html": html, "fs": fs, "color": color, "weight": weight, "align": "left", "lh": 1.35}
    e.update(k); return e

def R(id, x, y, w, h, fill="#FFFFFF", **k):
    e = {"id": id, "type": "shape", "x": x, "y": y, "w": w, "h": h, "shape": "round", "fill": fill, "html": "", "radius": 12}
    e.update(k); return e

def new_slide(d, after, id, kicker, title, body, band, band_step, notes):
    """after 장 뒤에 같은 틀(머리표 · 바닥 줄 · 배경)의 새 장을 끼우고 쪽 번호를 다시 매긴다."""
    i = next(k for k, s in enumerate(d["slides"]) if s["id"] == after)
    src = d["slides"][i]
    s = {"id": id, "layout": "free", "bare": True}
    if "bg" in src: s["bg"] = copy.deepcopy(src["bg"])
    s["notes"] = notes
    if "tr" in src: s["tr"] = src["tr"]
    chrome = [copy.deepcopy(e) for e in src["els"] if e["id"] in ("kb", "kk", "fl", "fn", "fp", "fb")]
    for e in chrome:
        if e["id"] == "kk": e["html"] = kicker
        for k in ("rk", "rd"): e.pop(k, None)
    els = chrome + [T(id + "-t", 110, 116, 1700, 90, title, fs=54, color=NAVY, weight=800, lh=1.2, anim="blur", dur=0.6)] + body + [
        {"id": id + "-bb", "type": "shape", "x": 110, "y": 900, "w": 1700, "h": 84, "shape": "round", "fill": ORG, "html": "", "fs": 26, "color": "#FFFFFF", "radius": 14, "step": band_step, "anim": "wipe", "dur": 0.7},
        T(id + "-bt", 140, 900, 1640, 84, band, fs=30, color="#FFFFFF", weight=800, lh=1.2, valign="middle", step=band_step, anim="fade", delay=0.3)]
    s["els"] = els
    d["slides"].insert(i + 1, s)
    N = len(d["slides"])
    for n, sl in enumerate(d["slides"], 1):
        for e in sl["els"]:
            if e["id"] == "fp": e["html"] = f"{n} / {N}"
            if e["id"] == "fb": e["w"] = round(1700 * n / N)
    return s
