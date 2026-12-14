"""공기호흡기 교안: 글 상자에 빛나는 선(idle trace) (2026-12-14). 여러 번 돌려도 결과가 같다.
- 3D 이모티콘(id 'emo-')은 뺀다(사용자 결정: 장난스러운 이모티콘 대신 고급 그림을 쓸 것).
- 카드 · 줄 상자(shape 'card' · 강조 상자 #163A68)마다 테두리에 선이 쭉 그어진 뒤 빛 머리가 테두리를 따라 돈다.
  보통 상자 = 하늘색, 강조 상자 = 주황. 이미 다른 idle 이 있는 요소와 표지 · 장 구분 · 교수요원 · 진행판 표는 그대로."""
import json, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
SKIP = {'inst', 'board'}
SKY, ORG = '110,175,255', '255,140,60'
raw = open(P, encoding='utf-8').read()
d = json.loads(raw)
n_all = 0
for s in d['slides']:
    s['els'] = [e for e in s.get('els', []) if not str(e.get('id', '')).startswith('emo-')]
    if s['id'] in SKIP and s['id'] != 'board': continue
    k = 0
    for e in s['els']:
        if e.get('idle') == 'trace':
            for f in ('idle', 'idleC', 'idleA', 'idleP', 'idleAt'): e.pop(f, None)
        if e['type'] != 'shape' or e.get('idle') or e['y'] >= 880 or e['w'] < 260 or e['h'] < 56 or str(e['id']).startswith('hd'): continue
        hi = e.get('fill') == '#163A68' and e.get('shape') == 'round'
        if s['id'] == 'board' and not hi: continue
        if not (e.get('shape') == 'card' or hi): continue
        e.update(idle='trace', idleC=ORG if hi else SKY, idleA=.6 if hi else .5, idleP=8, idleAt=round(k * .9 % 5.4, 2))
        k += 1; n_all += 1
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
ip = 'taestep/decks/index.json'; r = open(ip, encoding='utf-8').read(); ix = json.loads(r)
for it in ix['items']:
    if it.get('id') == d['id']: it['modified'] = now
open(ip, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
mp = 'taestep/media/index.json'; r = open(mp, encoding='utf-8').read(); mi = json.loads(r)
mi['items'] = [x for x in mi['items'] if not x['src'].startswith('media/emoji/')]
open(mp, 'w', encoding='utf-8').write(json.dumps(mi, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
print('trace', n_all)
