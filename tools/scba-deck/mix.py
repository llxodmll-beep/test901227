# 공기호흡기 교안 — 혼합 마감(2026-12-19): finish "mix"
# 핵심 띠에 빛나는 선(한 번만 그어짐) 되살림 · 장의 가장 중요한 숫자 하나(55)에만 은은한 빛(emph glow)
import json
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
d['finish'] = 'mix'
TRACE = {'s0106', 's0129', 's0157', 's0187', 's0210', 's0311', 's0491', 'sfkey', 'q3key', 'nmkey'}
GLOW = {'s0294', 'nm1n1'}
for s in d['slides']:
    for e in s['els']:
        if e['id'] in TRACE:
            e.update(idle='trace', idleP=8, idleA=0.6, idleC='255,140,60', idleAt=0.2)
        if e['id'] in GLOW:
            e['emph'] = 'glow'; e.pop('emphAt', None)
assert sum(1 for s in d['slides'] for e in s['els'] if e['id'] in TRACE | GLOW) == len(TRACE | GLOW)
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok')
