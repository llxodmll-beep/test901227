"""V7 22장 — 「주목할 장면」 판을 없애고 영상을 가로 전체(1576×886)로 넓힌다(2027-01-02 사용자 「주목할 장면 판 없애고 영상 가로 전체로 넓혀줘」).
제목 줄을 위로 붙이고, 출처 줄은 맨 위 꼬리표 줄 오른쪽으로 옮긴다. 판의 시각 · 장면은 노트의 [참고] 영상 시각 줄에 그대로 있다. 한 번만 돌리는 도구."""
import json, re
P = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = d['slides'][21]; E = {e['id']: e for e in s['els']}; assert 'vp' in E and E['vv']['w'] == 1356
gone = [e['id'] for e in s['els'] if re.fullmatch(r'vp|vh|vln|vq|v[adt][0-5]', e['id'])]
panel = ' / '.join(re.sub('<[^>]+>', ' ', E['va%d' % i]['html']).strip() + ' ' + re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', E['vt%d' % i]['html'].replace('<br>', ' — '))).strip() for i in range(6))
s['els'] = [e for e in s['els'] if e['id'] not in gone]
E['rule'].update(y=44); E['kick'].update(y=26, w=560, h=40)
E['head'].update(y=58, h=56, fs=44, lh=1.25)
E['vv'].update(x=164, y=122, w=1592, h=896)
E['src'].update(x=700, y=26, w=1100, h=40, align='right', html='영상 · 2024 계양구 긴급구조종합훈련 드론 촬영(119특수대응단) · 훈련 기획 및 영상 제작 김태의')
for k, i in enumerate(['kick', 'head', 'src']): E[i]['rk'] = k + 1
s['notes'] = s['notes'].rstrip() + '\n[화면] 2027-01-02 「주목할 장면」 판을 없애고 영상을 가로 전체(1576×886)로 넓힘(사용자 요청). 판에 있던 것: ' + panel + ' · 질문 「소방차가 오기 전 10초, 우리 건물은 무엇을 할까요?」 — 틀기 전 멘트로 말한다.'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('removed', gone); print(panel)
