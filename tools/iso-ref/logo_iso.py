"""레퍼런스 교안(입체 미니어처)의 장면 · 배경 · 조각 속 차량을 인천소방 로고 판으로 바꿔 끼운다(2027-01-01 사용자 지시 「레퍼런스에도 로고 넣기」).
짝은 logo_iso.json(옛 그림 → 로고 판). 차량 소개 장(obj-… · s-v-…)은 inclogo.py 가 맡고, 여기서는 그 나머지다.
만든 길: ① 자리 표 logo_incheon_iso.json + logo_incheon.py ② 해설집 선착대장의 로고 판(-in)을 같은 자리로 오린 것 ③ 지휘대장이 지금 쓰는 로고 판을 줄인 것."""
import json, os
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo_iso.json"), encoding="utf-8"))
def apply(slides):
    N = 0
    def walk(o, got):
        for k, v in (o.items() if isinstance(o, dict) else enumerate(o)):
            if isinstance(v, (dict, list)): walk(v, got)
            elif isinstance(v, str) and v.startswith("media/") and v[6:] in P: o[k] = "media/" + P[v[6:]]; got.add(v.split("/")[-1])
    for s in slides:
        g = set(); walk(s, g); N += len(g)
        if g: s["notes"] = s.get("notes", "") + "\n[지난 판] 2027-01-01 에 소방차 앞문에 인천소방 로고를 넣은 그림으로 바꿨다(사용자 지시 「레퍼런스에도 로고 넣기」). 실제 인천 차량의 로고 위치 · 크기와는 대조하지 못했다. 로고 없는 그림: " + " · ".join(sorted(g)[:9])
    return N
