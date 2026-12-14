"""공기호흡기 교안: 상자를 유리 질감(look glass)으로 · 빛나는 선(trace)은 강조(주황 · 핵심 띠)에만 (2026-12-14). 다시 돌려도 결과가 같다."""
import json, sys, re
p = sys.argv[1]; d = json.load(open(p))
ORANGE = '255,140,60'; n_glass = n_off = n_on = n_bar = 0
for s in d['slides']:
    els = s.get('els', []); cards = [e for e in els if e.get('type') == 'shape' and e.get('shape') == 'card']
    for e in cards:
        if e.get('look') != 'glass': e['look'] = 'glass'; n_glass += 1
        if e.get('idle') == 'trace' and e.get('idleC') != ORANGE:
            for k in ('idle', 'idleC', 'idleA', 'idleP', 'idleAt'): e.pop(k, None)
            n_off += 1
    for e in els:   # 핵심 띠 → 주황 빛 선
        txt = re.sub('<[^>]+>', '', e.get('html') or '')
        if e.get('type') == 'shape' and e.get('shape') == 'round' and e.get('w', 0) >= 900 and (txt.startswith('핵심') or txt.startswith('선임되면')) and e.get('idle') != 'trace':
            e.update(idle='trace', idleC=ORANGE, idleA=0.6, idleP=8, idleAt=0.2); n_on += 1
    for c in cards:  # 상자 위 굵은 색 막대(10px 네모) → 가는 빛 선
        for e in els:
            if e.get('type') == 'shape' and e.get('shape') == 'rect' and e.get('h') == 10 and e['y'] == c['y'] and e['x'] == c['x'] and e['w'] == c['w']:
                e.update(x=c['x'] + 24, w=c['w'] - 48, h=4, radius=2); n_bar += 1
print('glass', n_glass, 'trace off', n_off, 'key trace on', n_on, 'bars', n_bar)
open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
