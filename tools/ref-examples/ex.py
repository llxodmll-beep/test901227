# 「예시 붙이기」(docs/레퍼런스-공통.md 3-1) 공통 도구 — 올라가 있는 교안 JSON 을 그 자리에서 고친다(생성기는 다시 돌리지 않는다).
# 편마다 e<번호>.py 가 이 도구로 한 번만 고친다. 다시 돌리면 같은 요소를 또 넣지 않도록 id 로 확인한다.
import json, os, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DECKS = os.path.join(ROOT, "taestep", "decks")
MEDIA = "media/exlab/"

def load(name):
    return json.load(open(os.path.join(DECKS, name + ".json"), encoding="utf-8"))

def save(name, d):
    now = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.000Z")
    d["modified"] = now
    open(os.path.join(DECKS, name + ".json"), "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
    p = os.path.join(DECKS, "index.json"); raw = open(p, encoding="utf-8").read(); ix = json.loads(raw)
    for it in ix["items"]:
        if it["id"] == name: it["modified"] = now; it["slides"] = len(d["slides"])
    open(p, "w", encoding="utf-8").write(json.dumps(ix, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))

def slide(d, sid):
    return next(s for s in d["slides"] if s.get("id") == sid)

def el(s, eid):
    return next(e for e in s["els"] if e["id"] == eid)

def put(s, eid, **kw):
    e = el(s, eid)
    for k, v in kw.items():
        if v is None: e.pop(k, None)
        else: e[k] = v
    return e

def drop(s, *ids):
    s["els"] = [e for e in s["els"] if e["id"] not in ids]

def demo(s, eid, name, x, y, w, h, before=None, **kw):
    """직접 그린 시연(되풀이 영상 + 멈춘 그림, render.mjs 로 찍은 것). before = 이 id 앞(아래 층)에 끼운다."""
    if any(e["id"] == eid for e in s["els"]): return
    e = dict(id=eid, type="image", x=x, y=y, w=w, h=h, src=MEDIA + name + ".jpg", vsrc=MEDIA + name + ".mp4", fit="cover", radius=12, anim="fade", dur=0.4)
    e.update(kw)
    i = next((k for k, x_ in enumerate(s["els"]) if x_["id"] == before), len(s["els"])) if before else len(s["els"])
    s["els"].insert(i, e)

def note(s, line):
    n = s.get("notes") or ""
    if line not in n: s["notes"] = (n + "\n" if n else "") + line
