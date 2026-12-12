"""공기호흡기 교안: 장 배경을 ChatGPT 영상으로 바꾼다(2026-12-12). 여러 번 돌려도 결과가 같다.
1 표지 · 6 장 구분 01 · 10 장 구분 02 · 14 장 구분 03 · 16 경보. 19 장 구분 04 는 그림 그대로(영상 없음).
영상과 겹치는 효과(불티 · 먼지 등)는 줄이고, 그림은 포스터로 남겨 영상이 늦게 열려도 빈 화면이 안 되게 한다."""
import json, sys, datetime
P = 'taestep/decks/공기호흡기 착용 이론 · 실습 (소방안전관리자 120분).json'
SWEEP = {"t": "sweep", "c": "white", "a": 0.2, "d": 1.4}
DUST = {"t": "dust", "n": 8, "c": "white", "a": 0.14}
FX = {
    'cover': [DUST, SWEEP],
    'ch1': [SWEEP],
    'ch2': [DUST, SWEEP],
    'ch3': [SWEEP],
    'alarm': [{"t": "ring", "x": 77, "y": 36, "r": 20, "c": "red", "a": 0.35, "s": 0.9}, SWEEP],
}
raw = open(P, encoding='utf-8').read()
d = json.loads(raw)
for s in d['slides']:
    k = s.get('id')
    if k not in FX: continue
    b = s['bg']
    b['poster'] = f'media/scba-bg-{k}.jpg'
    b['src'] = f'media/scba-v-{k}.mp4'
    b['vkb'] = True
    b['amt'] = 0.3          # 영상이 움직이므로 확대는 더 은은하게
    b['fx'] = FX[k]
now = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.000Z')
d['modified'] = now
open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
# 목록 · 그림 목록
ip = 'taestep/decks/index.json'; r = open(ip, encoding='utf-8').read(); ix = json.loads(r)
for it in ix['items']:
    if it.get('id') == d.get('id') or it.get('title') == d.get('title'): it['modified'] = now
open(ip, 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
mp = 'taestep/media/index.json'; r = open(mp, encoding='utf-8').read(); mi = json.loads(r)
lst = mi['items'] if isinstance(mi, dict) else mi
names = {'cover': '표지', 'ch1': '장 구분 01', 'ch2': '장 구분 02', 'ch3': '장 구분 03', 'alarm': '경보'}
have = {x.get('src') for x in lst}
for k in reversed(list(FX)):
    src = f'media/scba-v-{k}.mp4'
    if src not in have: lst.insert(0, {"src": src, "name": f"공기호흡기 · {names[k]} 배경 영상"})
open(mp, 'w', encoding='utf-8').write(json.dumps(mi, ensure_ascii=False, indent=1) + ('\n' if r.endswith('\n') else ''))
print('ok', now)
