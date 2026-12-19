# 공기호흡기 교안 — 숫자 굴리기(count "odo", 2026-12-19): 숫자가 나오는 자리에 기계식 계수기 효과
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'   # 금빛 판: '… · 금빛 마감.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
IDS = {'s0088', 's0092', 's0096', 's0100', 's0289', 's0294', 's0299', 's0304', 's0364',
       'nm0n0', 'nm0n1', 'nm0n2', 'nm0n3', 'nm1n0', 'nm1n1', 'nm1n2', 'nm1n3'}
hit = 0
for s in d['slides']:
    for e in s['els']:
        if e['id'] in IDS:
            assert 'data-count' in (e.get('html') or ''), e['id']
            e['count'] = 'odo'; hit += 1
            if e.get('anim') in ('scramble', 'pop'): e['anim'] = 'rise'   # 글자 해독 · 튐과 겹치지 않게
assert hit == len(IDS), hit
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok', hit)
