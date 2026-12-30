"""다수사상자 교안 V2 — 6단계: 덜어내기 마무리(레퍼런스 029 「표시는 한 번에 한 곳 · 같은 말을 두 번 하지 않는다」).
① 지휘관 팁 띠 12장의 계속 반짝이는 효과(shine)를 뺀다 — 띠는 마지막 클릭에 한 번 나타나는 것으로 충분.
② 9장: 화살표 아래 문장이 지휘관 팁과 같은 말 → 문장을 빼고 화살표 끝에 이름표 '분류표 · 숫자'만 붙인다.
V2 를 그 자리에서 고친다."""
import json, sys
P = 'taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가 V2.json'
d = json.load(open(P))
S = {s['id']: s for s in d['slides']}
if any(e['id'] == 'fl-lab' for e in S['flow']['els']): sys.exit('이미 적용됨')
n = 0
for s in d['slides']:
    for e in s['els']:
        if e.get('idle') == 'shine' and '지휘관 팁' in str(e.get('html', '')):
            e.pop('idle'); e.pop('idleP', None); n += 1
f = S['flow']; E = {e['id']: e for e in f['els']}
old = E['x0094']['html']
f['els'] = [e for e in f['els'] if e['id'] != 'x0094']
E['x0093']['y'] = 840
i = f['els'].index(E['x0093']) + 1
f['els'].insert(i, dict(id='fl-lab', type='text', x=1392, y=812, w=400, h=40, html='분류표 · 숫자 — 끝까지 한 줄', fs=26, color='#FF8A3D', weight=700, align='right', lh=1.3, step=5, anim='fade'))
f['notes'] = f['notes'].rstrip('\n') + f"\n[보완 V2 · 2026-12-30] 화살표 아래 문장('{old}')이 지휘관 팁과 같은 말이라 빼고, 화살표 끝 이름표로 바꿈(레퍼런스 029)."
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok shine', n)
