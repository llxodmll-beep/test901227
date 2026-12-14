"""공기호흡기 교안: 글보다 훨씬 큰 상자를 글 높이에 맞춰 줄이고, 본문 덩어리를 가운데 쪽으로 다시 놓는다 (2026-12-14).
   meas.json = 발표 화면에서 잰 글의 실제 위 · 아래(1920 기준). 사용: python3 tight_cards.py <deck.json> <meas.json> [--dry]"""
import json, sys
deck_p, meas_p = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv
d = json.load(open(deck_p)); M = json.load(open(meas_p))
SL = {s['id']: (i, s) for i, s in enumerate(d['slides'], 1)}
HEAD_Y, FOOT_Y = 260, 1000
def inside(e, c):
    return e is not c and e['x'] >= c['x'] - 2 and e['x'] + e['w'] <= c['x'] + c['w'] + 2 and e['y'] >= c['y'] - 2 and e['y'] < c['y'] + c['h']
for n, mm in M.items():
    s = d['slides'][int(n) - 1]; els = s['els']
    cards = [e for e in els if e['type'] == 'shape' and e.get('shape') in ('card', 'round') and e['h'] >= 150]
    if not cards: continue
    rows = {}
    for c in cards: rows.setdefault(c['y'], []).append(c)
    shrink_total = 0; plan = []
    for y in sorted(rows):
        row = rows[y]; need = 0; ok = True
        for c in row:
            mem = [e for e in els if inside(e, c)]
            if any(e['type'] in ('image', 'embed', 'widget', 'table') for e in mem): ok = False; break
            pad = max(32, min([e['y'] for e in mem] + [c['y'] + 40]) - c['y'])
            bot = max([(mm[e['id']]['b'] if e['id'] in mm else (e['y'] + e['h'] if e['type'] != 'text' else e['y'])) for e in mem] + [c['y']])
            need = max(need, bot - c['y'] + pad)
        if not ok: continue
        need = int(round(need)); cut = row[0]['h'] - need
        if cut < 40: continue
        plan.append((y, row, need, cut))
    if not plan: continue
    # 위에서부터 줄인 만큼 그 아래 요소를 끌어올린다
    moved = {id(e): 0 for e in els}
    for y, row, need, cut in plan:
        old_bot = y + row[0]['h']
        for c in row:
            for e in els:
                if inside(e, c) and e['type'] == 'text' and e['id'] in mm:   # 글 상자 높이도 글에 맞춘다
                    e['h'] = max(int(round(mm[e['id']]['b'] - e['y'] + 8)), min(e['h'], 40))
            c['h'] = need
        for e in els:
            if e['y'] >= old_bot - 2 and e['y'] < FOOT_Y and not any(e is c for c in row): moved[id(e)] += cut
        shrink_total += cut
    for e in els:
        if moved[id(e)]: e['y'] -= moved[id(e)]
    # 본문 덩어리를 남은 자리의 가운데 쪽(위로 조금 치우치게)으로
    body = [e for e in els if e['y'] >= HEAD_Y and e['y'] < FOOT_Y]
    off = int(round(shrink_total * .4))
    for e in body: e['y'] += off
    print(n, s['id'], 'cut', [p[3] for p in plan], 'off', off)
if not DRY:
    open(deck_p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
