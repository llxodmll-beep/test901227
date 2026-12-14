"""공기호흡기 교안: 3D 이모티콘 + 살아 있는 모션 (2026-12-14). 여러 번 돌려도 결과가 같다.
- 이모티콘 = Microsoft Fluent Emoji 3D(MIT, taestep/media/emoji/LICENSE). id 가 'emo-' 로 시작하는 요소는 지우고 다시 넣는다.
- 제목 옆 스티커: 제목 글이 끝나는 자리(titles.json, 발표 화면에서 잰 값) + 20px, 장이 열릴 때 톡 튀어나와 둥둥(idle float).
- 카드 안 이모티콘: 카드와 같은 클릭에 함께 나옴.
사용: python3 tools/scba-deck/emoji_motion.py <titles.json>"""
import json, sys, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
TITLES = json.load(open(sys.argv[1]))

def emo(eid, name, x, y, s, step=0, delay=.45, period=4.2, at=0.0):
    return {"id": eid, "type": "image", "x": round(x), "y": round(y), "w": s, "h": s,
            "src": f"media/emoji/{name}.png", "fit": "contain", "step": step, "anim": "pop",
            "dur": .7, "delay": delay, "idle": "float", "idleP": period, "idleA": .5, "idleAt": at}

# 제목 옆 스티커 (장 id → 이모티콘)
TITLE = {'inst': 'waving_hand', 'agenda': 'spiral_calendar', 'why': 'key', 'target': 'magnifying_glass_tilted_left',
         'count': 'round_pushpin', 'sign': 'flashlight', 'parts': 'puzzle_piece', 'spec': 'bullseye',
         'time': 'hourglass_not_done', 'rules': 'shield', 'check': 'clipboard', 'demo': 'eye', 'layout': 'stopwatch',
         'pair': 'handshake', 'card1': 'toolbox', 'card2': 'wind_face', 'card3': 'counterclockwise_arrows_button',
         'safety': 'person_raising_hand', 'board': 'megaphone', 'q3': 'thinking_face', 'ox': 'hollow_red_circle',
         'q12': 'office_building', 'sources': 'books', 'video': 'film_projector'}
# 카드 · 줄 안 이모티콘: 장 id → [(이름, x, y, 크기, 클릭)]
CARD = {
    'target': [('hotel', 516, 318, 110, 1), ('hospital', 1079, 318, 110, 2), ('department_store', 1642, 318, 110, 3)],
    'spec': [('stopwatch', 404, 324, 96, 1), ('warning', 824, 324, 96, 2), ('dashing_away', 1244, 324, 96, 3), ('bell', 1664, 324, 96, 4)],
    'rules': [('fire', 840, 462, 84, 1), ('bell', 1684, 462, 84, 2), ('stop_sign', 840, 762, 84, 3), ('handshake', 1684, 762, 84, 4)],
    'safety': [('lungs', 1680, 319, 84, 1), ('stop_sign', 1680, 465, 84, 2), ('warning', 1680, 611, 84, 3), ('sparkles', 1680, 757, 84, 4)],
    'alarm': [('police_car_light', 724, 186, 104, 0)],
    'ask': [('person_raising_hand', 472, 566, 96, 0)],
    'closing': [('party_popper', 316, 224, 76, 0)],
    'ox': [('cross_mark', 0, 0, 0, -1)],  # 자리표(아래에서 제목 옆 두 번째로 처리)
}
TR = {'ask': 'blur', 'alarm': 'zoom', 'closing': 'blur'}   # 한 문장 장은 장 넘김을 달리해 흐름을 끊어 줌

raw = open(P, encoding='utf-8').read()
d = json.loads(raw)
used = set()
for s in d['slides']:
    sid = s['id']
    s['els'] = [e for e in s.get('els', []) if not str(e.get('id', '')).startswith('emo-')]
    k = 0
    if sid in TITLE and sid in TITLES:
        t = TITLES[sid]
        x = t['right'] + 20
        y = (t['top'] + t['bottom']) / 2 - 42
        s['els'].append(emo(f'emo-{sid}-t', TITLE[sid], x, y, 84)); used.add(TITLE[sid])
        if sid == 'ox':
            s['els'].append(emo(f'emo-{sid}-t2', 'cross_mark', x + 92, y, 84, delay=.6, at=.6)); used.add('cross_mark')
    for i, (name, x, y, sz, step) in enumerate(CARD.get(sid, [])):
        if step < 0: continue
        s['els'].append(emo(f'emo-{sid}-{i}', name, x, y, sz, step=step, delay=.35 if step else .9, at=i * .5)); used.add(name)
    if sid in TR: s['tr'] = TR[sid]
    # 표 · 목록이 살아 있게
    for e in s['els']:
        if sid == 'ox' and e['type'] == 'shape' and e.get('html') in ('X', 'O'):
            e.update(idle='ripple', idleC='255,120,120' if e['html'] == 'X' else '120,220,140', idleA=.7, idleP=6, idleR=9999)
        if sid in ('count',) and e['id'] == 's0158':
            e.update(idle='shine', idleP=7, idleA=.3, idleC='120,180,255')
    if sid == 'check':   # 점검표 다섯 줄: 한 줄씩 차례로 들어오고 ✓ 가 톡 찍힘
        rows = sorted([e for e in s['els'] if e['type'] == 'shape' and e.get('step') == 1 and e['x'] == 128 and e['w'] == 960], key=lambda e: e['y'])
        for i, r in enumerate(rows):
            for e in s['els']:
                if e.get('step') == 1 and r['y'] <= e['y'] < r['y'] + r['h'] and e['x'] < 1100:
                    e['delay'] = round(i * .16 + (.18 if e is not r else 0), 2)
                    if e['type'] == 'shape' and e.get('html') == '✓': e['anim'] = 'pop'

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
ip = 'taestep/decks/index.json'; r = open(ip, encoding='utf-8').read(); ix = json.loads(r)
for it in ix['items']:
    if it.get('id') == d['id']: it['modified'] = now
open(ip, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
print('used', len(used), sorted(used))
