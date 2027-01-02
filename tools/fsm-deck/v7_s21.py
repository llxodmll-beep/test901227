"""V7 21장 「소방서와 함께, 실제처럼」 — 단계마다 붙은 사진 다섯 장을 같은 훈련(2024 계양구 긴급구조종합훈련)
드론 영상의 3초 조각으로 바꾼다(2027-01-02 사용자 「21장에도 영상 넣어줘」). 한 번만 돌리는 도구 — 다시 돌리지 않는다."""
import json
P = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json'
raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
s = d['slides'][20]; assert '실제처럼' in json.dumps(s['els'], ensure_ascii=False)
NOTE = {1: '0:00 건물 입구 — 훈련 시작', 2: '0:07 자위소방대 초기 진압', 3: '0:45 현장응급의료소', 4: '0:10 소방차 도착 · 유도', 5: '0:49 종합 방수'}
for e in s['els']:
    if e['id'] in ('p1', 'p2', 'p3', 'p4', 'p5'):
        k = int(e['id'][1]); e['src'] = f'media/fsm-s21-hap-{k}.jpg'; e['vsrc'] = f'media/fsm-s21-hap-{k}.mp4'; e.pop('loop', None)
s['notes'] = s['notes'].rstrip() + '\n[영상] 2027-01-02 단계마다 붙은 사진을 같은 훈련 드론 영상의 3초 조각(소리 없음 · 반복)으로 바꿈: ' + ' / '.join(f'{k}. {v}' for k, v in NOTE.items()) + '. 원본 = 22장 영상(2024 계양구 긴급구조종합훈련, 교육용 v3). 예전 사진(fsm3-hap-1~5.jpg)은 지우지 않음.'
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
M = 'taestep/media/index.json'; mr = open(M, encoding='utf-8').read(); m = json.loads(mr)
have = {x.get('src') for x in m['items']}
for k, v in NOTE.items():
    for ext, kind in (('mp4', '영상 3초'), ('jpg', '첫 장면')):
        src = f'media/fsm-s21-hap-{k}.{ext}'
        if src not in have: m['items'].append({'src': src, 'name': f'소방교육훈련과 소방계획서 21장 — {v}({kind})'})
open(M, 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + ('\n' if mr.endswith('\n') else ''))
print('ok')
