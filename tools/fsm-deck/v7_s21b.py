"""V7 21장 — 단계마다 작은 영상 칸(128×88)을 오른쪽 큰 영상 칸 하나(530×548)로 바꾼다(2027-01-02 사용자 「21장 영상 칸을 더 크게 키워줘」).
단계 줄은 왼쪽(240~1240)으로 줄이고, 담당 팀 딱지는 제목 밑 글로 옮긴다. 영상은 한 자리에 겹쳐 두고 solo 로 지금 단계 것만 돈다. 한 번만 돌리는 도구."""
import json, re
P = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = d['slides'][20]; E = {e['id']: e for e in s['els']}; assert 'p1' in E and 'w1' in E
ACC = '#E3B877'
LB = {1: '1 · 건물 입구, 훈련 시작', 2: '2 · 자위소방대 초기 진압', 3: '3 · 현장응급의료소', 4: '4 · 소방차 도착', 5: '5 · 종합 방수'}
new = []
for e in s['els']:
    i = e['id']
    if re.fullmatch(r'w[1-5]', i):
        k = int(i[1]); y = E['c%d' % k]['y']; team = re.sub('<[^>]+>', ' ', e['html'].replace('<br>', ' · ')).strip(); team = re.sub(r'\s+', ' ', team).replace(' · ·', ' ·')
        new.append({'id': 'tm%d' % k, 'type': 'text', 'x': 268, 'y': y + 56, 'w': 320, 'h': 36, 'html': team, 'fs': 24, 'color': e.get('color', ACC), 'weight': 700, 'align': 'left', 'lh': 1.3, 'valign': 'middle', 'step': k, 'anim': 'fade', 'delay': 0.45})
        continue
    if re.fullmatch(r'p[1-5]', i):
        continue
    if re.fullmatch(r'c[1-5]', i): e['w'] = 1000
    if re.fullmatch(r't[1-5]', i): e.update(x=268, y=e['y'] + 8, w=320, h=50, fs=34)
    if re.fullmatch(r'l[1-5]', i): e['x'] = 604
    if re.fullmatch(r'd[1-5]', i): e.update(x=628, w=592, fs=26, lh=1.3)
    if i == 'd1': e.update(html='육성 전파 → 119 신고<br>(주소 · 건물정보 · 재실자 규모 · 화재 종류)<br>→ 비상벨 · 비상방송', lh=1.25)
    new.append(e)
# 큰 영상 칸
new.append({'id': 'vf', 'type': 'shape', 'shape': 'round', 'x': 1270, 'y': 272, 'w': 530, 'h': 548, 'fill': '#1A110D', 'stroke': 'rgba(227,184,119,0.35)', 'sw': 2, 'radius': 18, 'html': '', 'fs': 24, 'step': 1, 'anim': 'fade', 'dur': 0.5, 'rd': 0})
for k in range(1, 6):
    new.append({'id': 'p%d' % k, 'type': 'image', 'x': 1272, 'y': 274, 'w': 526, 'h': 544, 'src': 'media/fsm-s21-big-%d.jpg' % k, 'vsrc': 'media/fsm-s21-big-%d.mp4' % k, 'fit': 'cover', 'radius': 16, 'step': k, 'anim': 'fade', 'dur': 0.5, 'delay': 0.15, 'rd': 0, 'solo': True})
    new.append({'id': 'lb%d' % k, 'type': 'shape', 'shape': 'round', 'x': 1290, 'y': 292, 'w': 350, 'h': 50, 'fill': 'rgba(26,17,13,0.84)', 'radius': 10, 'html': '', 'fs': 24, 'step': k, 'anim': 'fade', 'delay': 0.3, 'rd': 0})
    new.append({'id': 'lt%d' % k, 'type': 'text', 'x': 1306, 'y': 292, 'w': 330, 'h': 50, 'html': LB[k], 'fs': 24, 'color': '#F3EAE0', 'weight': 700, 'align': 'left', 'lh': 1, 'valign': 'middle', 'step': k, 'anim': 'fade', 'delay': 0.3, 'rd': 0})
s['els'] = new
s['notes'] = s['notes'].rstrip() + '\n[영상] 2027-01-02 작은 영상 칸 다섯 개 → 오른쪽 큰 영상 칸 하나(지금 단계 영상만 돎, 왼쪽 위에 장면 이름). 담당 팀은 단계 제목 밑 글로 옮김(내용 같음). 예전 작은 영상(fsm-s21-hap-*)은 지우지 않음.'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
M = 'taestep/media/index.json'; mr = open(M, encoding='utf-8').read(); m = json.loads(mr); have = {x.get('src') for x in m['items']}
for k, v in LB.items():
    for ext, kind in (('mp4', '큰 칸 영상 3초'), ('jpg', '첫 장면')):
        src = 'media/fsm-s21-big-%d.%s' % (k, ext)
        if src not in have: m['items'].append({'src': src, 'name': '소방교육훈련과 소방계획서 21장 — %s(%s)' % (v[4:], kind)})
open(M, 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if mr.endswith('\n') else ''))
print('ok', [e['id'] for e in new if e['id'].startswith('tm')], [e['html'] for e in new if e['id'].startswith('tm')])
