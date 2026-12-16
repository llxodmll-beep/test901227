"""공기호흡기 교안 11장: 교재 장비 사진을 정밀 오려 내기(매팅)로 다시 다듬은 그림으로 교체 (2026-12-16).
테두리 계단 · 흰 테 제거, 남색 배경에 맞춘 색감, 바닥 반사."""
import json, time
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = next(x for x in d['slides'] if x['id'] == 'parts')
for e in s['els']:
    if e['id'] == 'pk-kit': e['src'] = 'media/scba-parts-kit-c.png'; e['h'] = round(964 * 0.68)
    if e['id'] == 'pk-aux': e['src'] = 'media/scba-parts-aux-c.png'
s['notes'] = s['notes'].replace('에서 번호 글씨를 지우고 오려 냄(2026-12-15).', '에서 번호 글씨를 지우고 오려 냄(2026-12-15, 12-16 테두리 · 색감 보완).')
d['modified'] = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
m = 'taestep/media/index.json'; mr = open(m, encoding='utf-8').read(); md = json.loads(mr)
have = {i['src'] for i in md['items']}
k = [n for n, i in enumerate(md['items']) if i['src'] == 'media/scba-parts-aux-b.png'][0] + 1
for src, name in [('media/scba-parts-kit-c.png', '공기호흡기 · 장비 사진(교재 138쪽 그림, 정밀 오려 내기 · 색감 보완 2026-12-16)'),
                  ('media/scba-parts-aux-c.png', '공기호흡기 · 보조마스크(교재 138쪽, 정밀 오려 내기 2026-12-16)')]:
    if src not in have: md['items'].insert(k, {'src': src, 'name': name}); k += 1
open(m, 'w', encoding='utf-8').write(json.dumps(md, ensure_ascii=False, indent=1) + ('\n' if mr.endswith('\n') else ''))
print('ok')
