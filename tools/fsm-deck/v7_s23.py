"""V7 23장 「우리 훈련도 영상으로 남기면 달라집니다」 — 영상이 없던 장에 큰 영상 칸(1100×618)을 넣는다
(2027-01-02 사용자 「23장 영상도 크게 키워줘」 → 「영상 새로 넣기」). 영상 = 22장과 같은 2024 계양구 긴급구조종합훈련 드론 영상
0:36~0:43(자름 1120×630 · 위 150 — 지휘소 · 응급의료소 주변을 사람들이 오가는 장면, 자막이 안 들어오게 자름). 카드 세 장은 오른쪽에 세로로, 주의 띠는 아래 그대로.
글 내용은 같고 줄바꿈 · 크기만 바꾼다. 한 번만 돌리는 도구."""
import json
P = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = d['slides'][22]; E = {e['id']: e for e in s['els']}; assert 'c1' in E and 'vv' not in E
E['rule'].update(y=52); E['kick'].update(y=34); E['head'].update(y=64, h=72, fs=50, lh=1.3); E['sub'].update(y=140, h=40, fs=26)
X, W = 1248, 552
for k, y in zip((1, 2, 3), (196, 406, 616)):
    E['c%d' % k].update(x=X, y=y, w=W, h=198, ao=[X, y])
    E['ct%d' % k].update(x=X + 30, y=y)
    E['k%d' % k].update(x=X + 28, y=y + 22, w=112, h=44, fs=24)
    E['i%d' % k].update(x=X + W - 84, y=y + 18, w=56, h=56)
    E['t%d' % k].update(x=X + 28, y=y + 76, w=W - 56, h=44, fs=32, lh=1.3, html=E['t%d' % k]['html'].replace('<br>', ' '))
    E['l%d' % k].update(x=X + 28, y=y + 126, w=W - 56)
    E['d%d' % k].update(x=X + 28, y=y + 132, w=W - 48, h=62, fs=24, lh=1.3, html=E['d%d' % k]['html'].replace('<br>', ' '))
E['d2']['html'] = '잘된 점 · 미흡한 점을 장면으로 짚고,<br>개선사항은 다음 해 계획에'
E['d3']['html'] = '결과 기록부는 2년 보관<br>사진 · 영상은 활동기록으로'
E['c4'].update(y=830, h=100, ao=[120, 830]); E['i4'].update(x=150, y=852, w=56, h=56)
E['t4'].update(x=228, y=830, w=300, h=100, fs=34, valign='middle'); E['l4'].update(x=540, y=850, h=60)
E['d4'].update(x=570, y=830, w=1210, h=100, fs=26, lh=1.35)
vid = [
    {'id': 'vv', 'type': 'image', 'x': 120, 'y': 196, 'w': 1100, 'h': 618, 'src': 'media/fsm-s23-review.jpg', 'vsrc': 'media/fsm-s23-review.mp4', 'fit': 'cover', 'radius': 18, 'step': 0, 'anim': 'fade', 'dur': 0.6, 'delay': 0.2, 'rd': 0},
    {'id': 'vlb', 'type': 'shape', 'shape': 'round', 'x': 140, 'y': 216, 'w': 610, 'h': 50, 'fill': 'rgba(26,17,13,0.84)', 'radius': 10, 'html': '', 'fs': 24, 'step': 0, 'anim': 'fade', 'delay': 0.5, 'rd': 0},
    {'id': 'vlt', 'type': 'text', 'x': 158, 'y': 216, 'w': 590, 'h': 50, 'html': '돌려 보면 보이는 장면 · 2024 계양구 훈련 0:36~0:43', 'fs': 24, 'color': '#F3EAE0', 'weight': 700, 'align': 'left', 'lh': 1, 'valign': 'middle', 'step': 0, 'anim': 'fade', 'delay': 0.5, 'rd': 0},
]
i = next(n for n, e in enumerate(s['els']) if e['id'] == 'c1'); s['els'][i:i] = vid
n = 0
for key in ['kick', 'head', 'sub'] + [p + str(k) for k in (1, 2, 3, 4) for p in ('k', 't', 'd') if p + str(k) in E] + ['src']:
    n += 1; E[key]['rk'] = n
s['notes'] = s['notes'].rstrip() + '\n[영상] 2027-01-02 큰 영상 칸을 새로 넣음(사용자 요청): 22장과 같은 2024 계양구 긴급구조종합훈련 드론 영상 0:36~0:43 을 7.5초로 잘라 소리 없이 반복(`media/fsm-s23-review.mp4`). 「돌려 보면 보이는 장면」의 예로 보여 주는 것 — 병목 · 집결을 찍은 장면이라고 말하지 않는다. 카드 세 장은 오른쪽 세로로, 주의 띠는 아래(글 내용 같음).'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
M = 'taestep/media/index.json'; mr = open(M, encoding='utf-8').read(); m = json.loads(mr); have = {x.get('src') for x in m['items']}
for ext, kind in (('mp4', '영상 7.5초'), ('jpg', '첫 장면')):
    src = 'media/fsm-s23-review.' + ext
    if src not in have: m['items'].append({'src': src, 'name': '소방교육훈련과 소방계획서 23장 — 2024 계양구 훈련 0:36~0:43 돌려 보기(%s)' % kind})
open(M, 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if mr.endswith('\n') else ''))
print('ok')
