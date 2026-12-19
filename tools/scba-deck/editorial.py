# 공기호흡기 교안 — 에디토리얼 마감(2026-12-19): finish "edit" · 글자 하나씩(chars) → 가림막(mask)
# 빛나는 선(trace · shine) · 맥박(pulse) 걷어 냄 · 물결(ripple)은 11장 부품 점에만 · 챕터 장 넘김 fade
import json
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
d['finish'] = 'edit'; d['stagger'] = 60
for s in d['slides']:
    if s['id'] in ('ch1', 'ch2', 'ch3', 'ch4'): s['tr'] = 'fade'
    for e in s['els']:
        if e.get('anim') == 'chars': e['anim'] = 'mask'
        if e.get('idle') in ('trace', 'shine') or (e.get('idle') == 'ripple' and s['id'] != 'parts'):
            for k in ('idle', 'idleP', 'idleA', 'idleC', 'idleAt', 'idleD'): e.pop(k, None)
        if e.get('emph') == 'pulse':
            e.pop('emph'); e.pop('emphAt', None)
        if e.get('type') == 'shape' and e.get('w') == 10 and e.get('h', 0) >= 100: e['w'] = 3   # 카드 왼쪽 막대 → 가는 선
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok')
