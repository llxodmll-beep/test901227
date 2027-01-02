"""V7 = V6 를 복사해 색을 초콜릿으로 바꾼 판(2026-12-31 사용자 「약간 어두운 초콜릿 색상 고급 초콜릿 색상으로」). 처음 한 번만.
테마 cocoa(짙은 초콜릿 #1A110D · 샴페인 금빛 강조 #E3B877 — engine.css T-cocoa), 요소에 박힌 남색 · 청록 · 푸른 흰색은 같은 밝기의 초콜릿 · 금빛으로,
둘째 강조(주황 #FFAD44)는 금빛과 섞이지 않게 구리빛 #F08A5C 로. 붉은 경고색 · 사진은 그대로. 영상 세 개는 같은 장면에 초콜릿 그늘을 입힌 새 파일."""
import json, re, colorsys, sys
A = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V6.json"
B = "taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분) V7.json"
import os
if os.path.exists(B) and '--force' not in sys.argv: sys.exit('이미 있음')
raw = open(A, encoding='utf-8').read(); d = json.loads(raw)
FIX = {'54dff7': 'E3B877', '04121f': '1A110D', '0a1b33': '2A1C15', '081527': '1E140F', 'f5faff': 'FBF5EE', 'ffad44': 'F08A5C', 'ffc673': 'F5A37E', 'ffd08a': 'F7B894'}
RGB = {(84, 223, 247): (227, 184, 119), (255, 173, 68): (240, 138, 92), (160, 200, 255): (240, 215, 185), (6, 14, 28): (26, 17, 13)}
def warm(r, g, b):                                  # 푸른 빛(색상 170~260°)만 같은 밝기의 초콜릿 · 금빛 쪽(35°)으로, 채도는 줄여서
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s < .08 or not (170 / 360 <= h <= 260 / 360): return r, g, b
    r2, g2, b2 = colorsys.hls_to_rgb(35 / 360, l, s * .5); return round(r2 * 255), round(g2 * 255), round(b2 * 255)
def hx(m):
    v = m.group(1).lower()
    if v in FIX: return '#' + FIX[v]
    r, g, b = int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16); return '#%02X%02X%02X' % warm(r, g, b)
def rg(m):
    r, g, b = int(m.group(2)), int(m.group(3)), int(m.group(4))
    r, g, b = RGB.get((r, g, b)) or warm(r, g, b)
    return f'{m.group(1)}({r},{g},{b}{m.group(5)})'
for s in d['slides']:
    notes = s.get('notes')
    js = json.dumps({k: v for k, v in s.items() if k != 'notes'}, ensure_ascii=False)
    js = re.sub(r'#([0-9a-fA-F]{6})\b', hx, js)
    js = re.sub(r'(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*((?:,\s*[\d.]+)?)\)', rg, js)
    n = json.loads(js); n['notes'] = notes; s.clear(); s.update(n)
V = {'media/fsm-cover-bangjaesil-3d': 'media/fsm-cover-bangjaesil-3d-cocoa', 'media/fsm-sec2-evac-3d': 'media/fsm-sec2-evac-3d-cocoa', 'media/fsm-sec3-binder-3d': 'media/fsm-sec3-binder-3d-cocoa'}
for s in d['slides']:
    for e in s['els']:
        for k in ('src', 'vsrc'):
            for a, b in V.items():
                if e.get(k) in (a + '.jpg', a + '.mp4'): e[k] = e[k].replace(a, b)
    if s.get('notes'): 
        for a, b in V.items(): s['notes'] = s['notes'].replace(a, b)
d.update(id=B.split('/')[-1][:-5], title='소방교육훈련과 소방계획서 V7', theme='cocoa', accent='#E3B877', created='2026-12-31T12:00:00.000Z', modified='2026-12-31T12:00:00.000Z')
open(B, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
ix = json.load(open('taestep/decks/index.json', encoding='utf-8')); it = next(x for x in ix['items'] if x.get('id') == d['id'].replace('V7', 'V6'))
if not any(x.get('id') == d['id'] for x in ix['items']):
    n = dict(it); n.update(id=d['id'], title=d['title'], theme='cocoa', modified=d['modified']); n.pop('created', None)
    ix['items'].insert(ix['items'].index(it) + 1, n)
open('taestep/decks/index.json', 'w', encoding='utf-8').write(json.dumps(ix, ensure_ascii=False, indent=1) + '\n')
m = json.load(open('taestep/media/index.json', encoding='utf-8'))
for a, b in V.items():
    for ext, w in (('.mp4', '영상'), ('.jpg', '정지 그림')):
        src = b + ext; old = next((x for x in m['items'] if x.get('src') == a + ext), {'name': a})
        if not any(x.get('src') == src for x in m['items']): m['items'].append({'src': src, 'name': old['name'] + ' · 초콜릿 판'})
open('taestep/media/index.json', 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=1) + '\n')
print('ok')
