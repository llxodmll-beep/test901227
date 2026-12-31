#!/usr/bin/env python3
# 레퍼런스 037 「예시 붙이기」(2026-12-31, docs/레퍼런스-공통.md 3-1) — 15 · 16장에 「요청문 → 받는 답의 모양」 견본을 더한다.
# 교안 JSON 을 그 자리에서 고친다(생성기 r037 은 다시 돌리지 않는다). 이미 붙였으면 아무것도 하지 않는다.
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
F = os.path.join(ROOT, "taestep/decks/레퍼런스 037 · 반복 행정과 법령 검토 — 자료를 주고, 근거를 받고, 사람이 대조하기.json")
d = json.load(open(F, encoding="utf-8"))
NAVY, INK, MUTE, ORG, LINE, RED = "#0B1B33", "#1B2B44", "#4A5A75", "#E8590C", "#B8C2D3", "#C92A2A"

def tighten(s, pre):
    """요청문 네 칸을 위로 당겨(칸 높이 256 → 184) 아래에 견본 줄 자리를 만든다. 글 · 크기는 그대로."""
    for e in s["els"]:
        if not e["id"].startswith(pre): continue
        if e.get("h") == 40 and e["y"] in (240, 566): e["y"] = 228 if e["y"] == 240 else 474
        elif e.get("h") == 256: e["y"] = 276 if e["y"] == 292 else 522; e["h"] = 184
        elif e.get("step") == 5 and e["y"] == 900: e["step"] = 6

def strip(pre, head, cards):
    """아래 견본 줄: 머리 한 줄 + 카드 셋. 클릭 5."""
    out = [{"id": pre + "-xh", "type": "text", "x": 110, "y": 722, "w": 1700, "h": 40, "html": head, "fs": 26,
            "color": NAVY, "weight": 800, "align": "left", "lh": 1.2, "valign": "middle", "step": 5, "anim": "fade", "delay": 0}]
    x = 110
    for i, (w, tag, body, hot) in enumerate(cards):
        out.append({"id": f"{pre}-xc{i}", "type": "text", "x": x, "y": 770, "w": w, "h": 112,
                    "html": f'<span style="color:{RED if hot else MUTE};font-weight:800">{tag}</span><br>{body}',
                    "fs": 26, "color": INK, "weight": 600, "align": "left", "lh": 1.35, "valign": "middle",
                    "fill": "#FFF4EC" if hot else "#FFFFFF", "stroke": ORG if hot else LINE, "sw": 2, "radius": 12, "pad": 20,
                    "step": 5, "anim": "rise", "dur": 0.5, "delay": 0.1 + 0.1 * i})
        x += w + 20
    return out

def put(s, new):
    i = next(k for k, e in enumerate(s["els"]) if e.get("step") == 6)   # 결론 띠 앞에
    s["els"][i:i] = new

S = {s["id"]: s for s in d["slides"]}
if not any(e["id"] == "pr1-xh" for e in S["pr1"]["els"]):
    s = S["pr1"]; tighten(s, "pr1-")
    put(s, strip("pr1", "‘거꾸로 묻기’에 교육생 추천 요청 공문을 넣으면 · 받는 답의 모양 (가상 견본)", [
        (553, "물어볼 것 1", "추천 인원은 서마다 몇 명입니까?", False),
        (553, "물어볼 것 2", "회신은 공문입니까, 메일입니까?", False),
        (554, "물어볼 것 3", "숙소와 식사는 제공됩니까?", False)]))
    s["notes"] = s["notes"].replace("[클릭] 1~4 요청문, 5 결론 띠.",
        "[클릭] 1~4 요청문, 5 받는 답의 모양(견본), 6 결론 띠.\n[견본] 아래 줄은 ‘거꾸로 묻기’를 넣었을 때 돌아오는 답의 모양이다. 가상의 교육생 추천 요청 공문을 두고 우리가 직접 쓴 견본이며, AI가 실제로 낸 답이 아니다. 질문 셋은 곧 공문에 빠진 내용 셋이므로, 받은 뒤 본문에 채워 넣고 보낸다.")
if not any(e["id"] == "pr2-xh" for e in S["pr2"]["els"]):
    s = S["pr2"]; tighten(s, "pr2-")
    put(s, strip("pr2", "‘인용 검사’에 이 문장을 넣으면 · “제16조제3항에 따라 7일 이내에 통보할 수 있다” (가상 견본)", [
        (553, "조문", "제16조제3항 · 원문에 있음", False),
        (553, "기한 · 다름", "글 7일 ↔ 원문 10일 이내", True),
        (554, "말끝 · 다름", "글 할 수 있다 ↔ 원문 통보해야 한다", True)]))
    s["notes"] = s["notes"].replace("[클릭] 1~4 요청문, 5 결론 띠.",
        "[클릭] 1~4 요청문, 5 받는 답의 모양(견본), 6 결론 띠.\n[견본] 아래 줄은 ‘인용 검사’를 넣었을 때 돌아오는 답의 모양이다. 검사할 문장(7일 · 할 수 있다)은 일부러 틀리게 지은 가상 문장이고, 견줄 원문은 소방공무원 교육훈련규정 제16조제3항(시행 2026. 7. 1.) “교육훈련 수료 또는 졸업 후 10일 이내에 그 소속 소방기관장등에게 통보해야 한다”이다(국가법령정보센터 원문, 2026. 12. 31. 다시 확인). 우리가 직접 쓴 견본이며 AI가 실제로 낸 답이 아니다.")
d["modified"] = "2026-12-31T22:00:00.000Z"
open(F, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
print("ok")
