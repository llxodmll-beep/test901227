"""V7 22장 「위에서 보면, 훈련의 흐름이 한눈에 보입니다」 — 영상 칸을 1160×652 → 1356×763(넓이 약 1.37배)으로 키운다
(2027-01-02 사용자 「22장 영상도 크게 키워줘」). 제목 줄을 위로 올리고, 오른쪽 「주목할 장면」 판은 폭 300 으로 줄여
시각을 설명 위에 얹는다(글 24 이상 유지, 내용 같음). 한 번만 돌리는 도구."""
import json
P = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = d['slides'][21]; E = {e['id']: e for e in s['els']}; assert E['vv']['type'] == 'embed' and E['vv']['w'] == 1160
E['rule'].update(y=52); E['kick'].update(y=34); E['head'].update(y=74, h=72, fs=50, lh=1.3)
E['vv'].update(x=120, y=160, w=1356, h=763)
E['vp'].update(x=1500, y=160, w=300, h=763, ao=[1500, 160])
E['vh'].update(x=1520, y=176, w=264, h=40, fs=28)
Y, two = 226, {1, 3}
ys = []
for i in range(6):
    ys.append(Y)
    E['va%d' % i].update(x=1542, y=Y, w=120, h=30, fs=24, align='left', valign='middle', lh=1.2)
    E['vd%d' % i].update(x=1518, y=Y + 7, w=16, h=16)
    E['vt%d' % i].update(x=1542, y=Y + 30, w=248, h=64 if i in two else 32, fs=24, lh=1.3, valign='top')
    Y += (108 if i in two else 76)
E['vln'].update(x=1524.5, y=ys[0] + 15, h=ys[-1] - ys[0], w=3)
E['vq'].update(x=1520, y=752, w=264, h=156, fs=26)
E['src'].update(y=940)
for i in range(6): E['va%d' % i]['rk'] = 10 + 2 * i; E['vt%d' % i]['rk'] = 11 + 2 * i
E['vh']['rk'] = 9; E['vq']['rk'] = 30; E['src']['rk'] = 31
s['notes'] = s['notes'].rstrip() + '\n[화면] 2027-01-02 영상 칸을 1356×763 으로 키움(전 1160×652). 제목 줄을 위로 올리고 「주목할 장면」 판을 폭 300 으로 줄여 시각을 설명 위에 얹음(내용 같음).'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print('ok', ys)
