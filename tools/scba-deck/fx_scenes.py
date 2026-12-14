"""공기호흡기 교안: 영상이 없는 사진 장(3 첫 질문 · 19 장 구분 04 · 30 마무리)에 그림 속 실제 불빛 자리에 맞춘 효과 (2026-12-14).
AI 영상 대신 엔진 효과(bg.fx)로 살린다. 실내 장면이라 불티(embers)는 빼고, 조명 · 경보기 단추 · 압력계 · 햇빛 먼지에 맞춤.
x · y = 그림 기준 %(가운데), 여러 번 돌려도 같다."""
import json, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
FX = {
 'ask': [   # 보관함 위 등 · 경보기 빨간 단추 · 압력계 · 등 아래 먼지 · 밸브 반짝임
   {"t": "glow", "x": 88.5, "y": 3.5, "r": 9, "c": "amber", "a": .75, "s": .7},
   {"t": "dust", "x": 76, "y": 2, "r": 24, "h": 45, "n": 16, "c": "amber", "a": .45},
   {"t": "beacon", "x": 89.7, "y": 70.2, "r": 1.3, "c": "red", "a": .9, "s": .6},
   {"t": "glow", "x": 89.6, "y": 57, "r": 2.6, "c": "white", "a": .45, "s": .5, "d": 1.2},
   {"t": "glint", "x": 78, "y": 74, "r": 8, "h": 8, "n": 7, "c": "white", "k": "dot", "a": .7},
   {"t": "sweep", "c": "white", "a": .22, "d": 1.4}],
 'ch4': [   # 천장 조명 4개 · 경보기 빨간 단추 · 압력계 · 조명 아래 먼지
   {"t": "glow", "x": 70.8, "y": 8.6, "r": 6, "c": "white", "a": .45, "s": .45},
   {"t": "glow", "x": 88.3, "y": 6.5, "r": 6, "c": "white", "a": .45, "s": .5, "d": .8},
   {"t": "glow", "x": 94.4, "y": 13.2, "r": 5, "c": "white", "a": .4, "s": .55, "d": 1.6},
   {"t": "glow", "x": 98.3, "y": 17.8, "r": 4, "c": "white", "a": .35, "s": .6, "d": 2.4},
   {"t": "dust", "x": 62, "y": 4, "r": 36, "h": 55, "n": 18, "c": "white", "a": .35},
   {"t": "beacon", "x": 93.5, "y": 73.2, "r": 1.3, "c": "red", "a": .9, "s": .6},
   {"t": "glow", "x": 93, "y": 60.5, "r": 2.6, "c": "white", "a": .45, "s": .5, "d": 1},
   {"t": "sweep", "c": "white", "a": .2, "d": 1.4}],
 'closing': [   # 창문 노을 · 햇빛 먼지 · 경보기 빨간 단추 · 압력계 · 밸브 반짝임
   {"t": "glow", "x": 86.7, "y": 3, "r": 16, "c": "amber", "a": .6, "s": .35},
   {"t": "dust", "x": 64, "y": 0, "r": 36, "h": 60, "n": 22, "c": "amber", "a": .5},
   {"t": "beacon", "x": 90.4, "y": 75.8, "r": 1.3, "c": "red", "a": .9, "s": .6},
   {"t": "glow", "x": 91.6, "y": 58.5, "r": 2.8, "c": "white", "a": .4, "s": .5, "d": 1.4},
   {"t": "glint", "x": 74, "y": 74, "r": 10, "h": 10, "n": 8, "c": "white", "k": "dot", "a": .7},
   {"t": "sweep", "c": "amber", "a": .25, "d": 1.4}],
}
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
for s in d['slides']:
    if s['id'] in FX:
        s['bg']['fx'] = FX[s['id']]; s['bg']['amt'] = .4
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'); d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
ip = 'taestep/decks/index.json'; r = open(ip, encoding='utf-8').read(); ix = json.loads(r)
for it in ix['items']:
    if it.get('id') == d['id']: it['modified'] = now
open(ip, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
print('ok')
