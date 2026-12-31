#!/usr/bin/env python3
# 레퍼런스 049 — 엔진에 넣은 두 효과(사진 비교 밀기 · 손글씨 표시)를 그 장의 정지 견본 대신 실제로 보이게 바꾼다.
# 2026-12-31 사용자 결정 「두 효과 넣기」. 올라가 있는 교안을 그 자리에서 고친다(한 번만 돈다).
import json, os, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ID = "레퍼런스 049 · 수업 효과 45가지 — 되는 것, 비슷한 것, 없는 것"
PATH = os.path.join(ROOT, "taestep", "decks", ID + ".json")
ORG, NAVY, WHITE = "#E8590C", "#0B1B33", "#FFFFFF"
A, B = "media/iso/g-arrive-h-u-k.webp", "media/iso/g-after-h2-u-k.webp"


def main():
    d = json.load(open(PATH, encoding="utf-8"))
    S = {s["id"]: s for s in d["slides"]}
    if any(e.get("kind") == "compare" for e in S["versus"]["els"]): raise SystemExit("이미 고친 교안입니다")
    by = lambda s: {e["id"]: e for e in s["els"]}

    def yes(e):   # 꼬리표를 「있음」으로
        e["html"] = "있음"; e["fill"] = ORG; e["color"] = WHITE; e.pop("stroke", None); e.pop("sw", None)

    # ── 견주기와 숫자: 정지 그림 → 실제 사진 비교 밀기
    s = S["versus"]; m = by(s)
    drop = {"vs-234", "vs-235", "vs-236", "vs-237", "vs-238", "vs-239", "vs-240", "vs-241"}
    i = next(k for k, e in enumerate(s["els"]) if e["id"] == "vs-233")
    s["els"] = [e for e in s["els"] if e["id"] not in drop]
    new = [dict(id="vs-cmp", type="widget", kind="compare", x=110, y=240, w=1130, h=500, a=A, b=B, la="도착", lb="진압 후", pos=50, posAt={"1": 24, "2": 80}, focus="72% 46%", radius=18, anim="fade", dur=0.6,
                alt="사진 비교 밀기: 왼쪽은 선착대가 도착한 장면, 오른쪽은 진압 뒤 장면. 가운데 손잡이를 끌어 견준다"),
           dict(id="vs-cap", type="text", x=130, y=688, w=440, h=40, html="설명용 그림 · 실제 현장 아님", fs=24, color=WHITE, weight=600, lh=1.2, fill="rgba(11,27,51,.72)", radius=8, pad=8, anim="fade", delay=0.4)]
    s["els"][i + 1:i + 1] = new
    m["vs-232"]["html"] = "사진 비교 밀기가 생겼습니다. 손잡이를 끌어 전 · 후를 견줍니다"
    yes(m["vs-244"]); m["vs-246"]["html"] = "장치 compare — 손잡이를 끌거나, 클릭으로 밀기<br>(2026. 12. 31. 넣음)"
    m["vs-243"]["html"] = "도착 그림과 진압 후 그림을 사진 비교 밀기로 겹치고,\n첫 클릭에 손잡이를 왼쪽으로 밀어 줘"
    m["vs-256"]["step"] = 3; m["vs-257"]["step"] = 3
    m["vs-257"]["html"] = "같은 자리에서 본 두 장이어야 견주어집니다. 구도가 다르면 나란히 놓습니다"
    s["notes"] = ("[클릭] 1 손잡이가 왼쪽으로(진압 후가 넓게), 2 오른쪽으로(도착이 넓게), 3 결론 띠. 손잡이는 언제든 직접 끌 수 있고, 끌어도 장은 넘어가지 않는다. 글쇠는 손잡이를 고른 뒤 ← →.\n"
                  "[TAESTEP] 요소 type: widget, kind: compare — a(왼쪽 · 전) · b(오른쪽 · 후) · la · lb(꼬리표) · pos(처음 자리) · posAt({ 클릭: 자리 }) · focus(잘릴 때 보일 자리). 2026-12-31 사용자 결정으로 엔진에 넣었다.\n"
                  "[주의] 편집 화면에 이 장치를 넣는 단추는 없다 — Claude 에게 시킨다. 두 그림은 구도가 같아야 한다(다르면 밀어도 견주어지지 않는다).\n"
                  "[그림] 「실기평가표 해설 (선착대장)」의 미니어처 장면 두 장(도착 · 진압 후). 설명용으로 만든 그림이다.\n"
                  "[앞선 판] 2026-12-29 판은 이 자리에 움직이지 않는 그림을 두고 「없음」으로 적었다.\n" + s["notes"].split("\n")[-1])

    # ── 정지 견본 7/7: 손글씨 표시를 실제 도형으로
    s = S["x-gal7"]; m = by(s)
    i = next(k for k, e in enumerate(s["els"]) if e["id"] == "y6-677")
    s["els"] = [e for e in s["els"] if e["id"] not in {"y6-677", "y6-678", "y6-681"}]
    pen = lambda id, sh, x, y, w, h, step, **kw: dict(dict(id=id, type="shape", shape=sh, x=x, y=y, w=w, h=h, stroke=ORG, sw=7, step=step, anim="none", html=""), **kw)
    s["els"][i:i] = [pen("y6-po", "penO", 1244, 366, 206, 116, 1), pen("y6-pa", "penArrow", 1452, 476, 110, 56, 1, rot=205, delay=0.7),
                     pen("y6-px", "penX", 1150, 552, 130, 104, 2, stroke="#D92D20"), pen("y6-pv", "penV", 1690, 380, 70, 70, 2, delay=0.9, stroke="#1E8E5A")]
    m["y6-679"].update(step=1, anim="fade", delay=1.0, x=1560, y=506)
    m["y6-682"].update(step=2, anim="fade", delay=0.4)
    m["y6-653"]["html"] = "도시 비행은 없고, 손글씨 표시는 생겼습니다"
    yes(m["y6-672"])
    m["y6-675"]["html"] = "도형 「손글씨 동그라미 · 가위표 · 체크 · 화살표」.<br>나타날 때 한 획씩 그어집니다 (2026. 12. 31. 넣음)"
    m["y6-683"]["step"] = 3; m["y6-684"]["step"] = 3
    m["y6-684"]["html"] = "손글씨 표시는 한 장에 한두 곳입니다. 많으면 낙서가 됩니다 (우리 판단)"
    for e in s["els"]:
        if e["id"] == "kk": e["html"] = "없는 효과 — 정지 견본 7 / 7 · 오른쪽은 실제 시연"
    s["notes"] = ("[클릭] 1 동그라미 → 화살표가 그어짐, 2 가위표와 체크, 3 결론 띠.\n"
                  "[왼쪽] 7장 도시를 날아가는 장면 — 정지 견본(지금 요소로 그린 것, 움직이지 않는다).\n"
                  "[오른쪽 · TAESTEP] 도형 shape: penO(동그라미) · penX(가위표) · penV(체크) · penArrow(화살표, 왼쪽 → 오른쪽으로 그리고 방향은 rot 로 돌림). 색 = stroke, 굵기 = sw. 편집 화면 [도형] 목록 끝에 있다. 2026-12-31 사용자 결정으로 엔진에 넣었다.\n"
                  "[쓰는 법] 등장 효과는 「효과 없이 바로」나 「서서히」로 둔다(떠오르기와 겹치면 선이 흔들려 보인다). 움직임을 끈 화면에서는 다 그어진 모습으로 나온다.\n"
                  "[예시] 55 bar 는 공기호흡기 교안의 교재 값, 40 bar 는 틀린 보기로 지어낸 값이다.\n" + s["notes"].split("\n")[-1])

    # ── 없는 효과 한눈에
    s = S["missing"]; m = by(s)
    m["ms-355"]["html"] = "없던 것 가운데 사진 비교 밀기와 손글씨 표시를 넣었습니다"
    i = next(k for k, e in enumerate(s["els"]) if e["id"] == "ms-358")
    s["els"].insert(i + 1, dict(id="ms-pv", type="shape", shape="penV", x=374, y=268, w=50, h=56, stroke="#1E8E5A", sw=7, anim="none", delay=0.6, html=""))
    m["ms-398"]["html"] = "넣은 것 둘 · 다음 후보 하나 (2026. 12. 31.)"
    m["ms-400"]["html"] = "넣음 — 장치 compare.<br>시연은 「견주기와 숫자」 장"
    m["ms-402"]["html"] = "넣음 — 도형 네 가지.<br>시연은 앞 장 오른쪽"
    m["ms-403"]["html"] = "13 박자 판정 (다음 후보)"
    m["ms-406"]["html"] = "고르신 둘만 넣었습니다. 나머지 열세 가지는 그대로 없는 것입니다"
    s["notes"] = "[2026-12-31] 사용자가 17 사진 비교 밀기와 37 손글씨 표시를 고름 → 엔진에 넣음. 위 칸의 17 에 체크 표시(손글씨 체크 도형). 「없음」은 14 → 13가지, 「비슷」이던 37 은 「있음」이 됐다. 다른 장의 14 · 17 · 14 는 2026-12-29 에 처음 견준 때의 수다.\n" + s["notes"]

    # ── 한 장 요약
    m = by(S["summary"])
    m["sm-032"]["html"] = "손들기 집계 · 360도 사진 · 단계별 분해"
    S["summary"]["notes"] = "[2026-12-31] 수 14 · 17 · 14 는 2026-12-29 에 처음 견준 때다. 그 뒤 17 사진 비교 밀기 · 37 손글씨 표시를 엔진에 넣어 지금은 있음 16 · 비슷 16 · 없음 13.\n" + S["summary"]["notes"]

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    d["modified"] = now
    for s in d["slides"]:
        ids = [e["id"] for e in s["els"]]; assert len(ids) == len(set(ids)), s["id"]
    json.dump(d, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ip = os.path.join(ROOT, "taestep", "decks", "index.json"); raw = open(ip, encoding="utf-8").read(); idx = json.loads(raw)
    old = next(it for it in idx["items"] if it.get("id") == ID)["modified"]
    assert raw.count(old) >= 1
    k = raw.index('"' + ID + '"'); j = raw.index(old, k); raw = raw[:j] + now + raw[j + len(old):]; json.loads(raw)
    open(ip, "w", encoding="utf-8").write(raw)
    print("saved")


if __name__ == "__main__":
    main()
