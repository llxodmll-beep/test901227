#!/usr/bin/env python3
"""다수사상자 교안 — 입체 미니어처 판(복사본)을 만든다.

원본: 잠그기 전 마지막 평문 판(git 15908ea0)의
      taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가.json
결과: taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가 (미니어처).json  (폴더 「구급 작업본」)

- 그림 장(표지 · 질문 · 부 표지 · 시나리오 · 마무리): 미니어처 디오라마(media/iso/mci-*.jpg)를 전면에,
  천천히 다가가는 카메라(kb) · 경광등 · 퍼지는 고리, 표지는 「도착 → 분류」 두 컷이 겹쳐 바뀜.
- 도식 장: 내용 · 클릭은 그대로, 밝은 바탕 + 어두운 글로 색만 옮김.
- 어두운 그대로 두는 장: 움직이는 캔버스 그림(17 · 26 · 28장, 어두운 화면 전용) · 18장 영종대교 사진.

웹 편집기에서 이 판을 고친 뒤에는 다시 돌리지 않는다(고친 내용이 사라진다).
"""
import json, re, subprocess, sys, os, copy, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC_REV = '15908ea0'
SRC = 'taestep/decks/다수사상자 현장, 지휘관은 무엇을 세는가.json'
NAME = '다수사상자 현장, 지휘관은 무엇을 세는가 (미니어처)'
OUT = f'taestep/decks/{NAME}.json'
FOLDER = '구급 작업본'

deck = json.loads(subprocess.check_output(['git', 'show', f'{SRC_REV}:{SRC}'], cwd=ROOT))

# ── 색 대응(어두운 판 → 밝은 판) ──────────────────────────────
TXT = {  # 글자색
    '#FFFFFF': '#14213D', '#DCE4F0': '#2D3B52', '#C9D3E3': '#3B4960', '#E9ECEF': '#2D3B52',
    '#9FB0C8': '#56657C', '#6F819E': '#56657C', '#ADB5BD': '#5F6B7C',
    '#FF8A3D': '#C2410C', '#FFB37A': '#C2410C', '#FFD8BD': '#B23D0B', '#FFD2B0': '#B23D0B',
    '#4DABF7': '#1864AB', '#9CC3FF': '#1F4E9C', '#CFE8FF': '#1F4E9C',
    '#69DB7C': '#2B8A3E', '#8CE99A': '#2B8A3E',
    '#FF8787': '#C92A2A', '#FF6B6B': '#C92A2A', '#F1C8C8': '#A61E1E',
    '#FFD43B': '#A16900', '#FAB005': '#A16900', '#C9B39F': '#7A5A3E',
}
DARKFILL = {  # 어두운 카드 · 칸 → 밝은 카드
    '#101D36': '#FFFFFF', '#0B1529': '#FFFFFF', '#0C1830': '#FFFFFF', '#0A1426': '#FFFFFF',
    '#050A14': '#FFFFFF', '#0E2440': '#E7F0FB', '#16233F': '#F4F7FB', '#1B2D4F': '#EDF2F8',
    '#22365C': '#D9E1EC', '#2A3F66': '#D9E1EC', '#35507F': '#C9D4E3',
    '#3A1F0C': '#FFF0E5', '#1B0E08': '#FFF0E5', '#0F2A17': '#E9F7EC', '#2A0D10': '#FDECEC',
    'rgba(16,29,54,0.82)': 'rgba(255,255,255,0.92)', 'rgba(5,12,24,0.72)': 'rgba(255,255,255,0.88)',
}
STROKE = {'#35507F': '#C3CEDD', '#FFFFFF': '#C3CEDD', '#5A2A2A': '#E3B5B5', '#9FB0C8': '#9AA8BC',
          '#4DABF7': '#339AF0', '#69DB7C': '#40C057', '#FFD43B': '#E8B100', '#FAB005': '#E8B100'}
IDLEC = {'255,255,255': '31,78,156', '220,228,240': '31,78,156'}
PG_TRACK = '#D5DEEA'

LIGHT_BG = {'fill': 'linear-gradient(180deg, #F2F5FC 0%, #E4EAF7 100%)', 'off': True,
            'fx': [{'t': 'aura', 'x': 88, 'y': 12, 'r': 42, 'c': 'sky', 'a': 0.35},
                   {'t': 'aura', 'x': 6, 'y': 92, 'r': 36, 'c': 'navy', 'a': 0.18}]}


def hexnorm(c):
    return c.upper() if isinstance(c, str) and c.startswith('#') else c


def map_inline(html):
    def rep(m):
        c = hexnorm(m.group(2))
        return m.group(1) + TXT.get(c, m.group(2))
    return re.sub(r'(color\s*:\s*)(#[0-9A-Fa-f]{6})', rep, html)


def dark_fill(f):
    return isinstance(f, str) and (hexnorm(f) in DARKFILL or f in DARKFILL)


def map_fill(f):
    return DARKFILL.get(hexnorm(f), DARKFILL.get(f, f))


def is_tint(f):
    m = re.match(r'rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*([\d.]+)\s*\)', f or '')
    return bool(m) and float(m.group(1)) < 0.35


def inside(e, box):
    cx, cy = e['x'] + e['w'] / 2, e['y'] + e['h'] / 2
    return box['x'] <= cx <= box['x'] + box['w'] and box['y'] <= cy <= box['y'] + box['h']


def recolor(els):
    bright = []  # 밝은 색 칸(주황 띠 · 분류 색 칸): 그 위 글자는 그대로
    for e in els:
        t = e['type']
        if e.get('id') == 'pg-track':
            e['fill'] = PG_TRACK; continue
        if t == 'shape':
            if dark_fill(e.get('fill')):
                e['fill'] = map_fill(e['fill'])
                if e.get('color'): e['color'] = TXT.get(hexnorm(e['color']), e['color'])
                if e.get('html'): e['html'] = map_inline(e['html'])
            elif is_tint(e.get('fill')):   # 옅은 색 칸(0.35 미만): 바탕이 밝아지므로 글은 진하게
                if e.get('color'): e['color'] = TXT.get(hexnorm(e['color']), e['color'])
                if e.get('html'): e['html'] = map_inline(e['html'])
            elif e.get('fill') and e['w'] * e['h'] > 900:
                bright.append(e)
            if e.get('stroke'): e['stroke'] = STROKE.get(hexnorm(e['stroke']), e['stroke'])
        elif t == 'text':
            if not any(inside(e, b) for b in bright):
                if e.get('color'): e['color'] = TXT.get(hexnorm(e['color']), e['color'])
                if e.get('html'): e['html'] = map_inline(e['html'])
        elif t == 'line':
            if e.get('stroke'): e['stroke'] = STROKE.get(hexnorm(e['stroke']), e['stroke'])
            if e.get('color'): e['color'] = STROKE.get(hexnorm(e['color']), e['color'])
        elif t == 'image' and re.match(r'media/mci-person-[abc]n\.svg$', e.get('src', '')):
            e['src'] = e['src'].replace('n.svg', 'd.svg')   # 옅은 회색 사람 → 밝은 바탕용 진한 회색
        if e.get('idleC') in IDLEC: e['idleC'] = IDLEC[e['idleC']]


# ── 그림 장: 미니어처 디오라마 ─────────────────────────────
IMG = 'media/iso/'
def beacons(pts):
    fx = []
    for i, (x, y) in enumerate(pts):
        fx.append({'t': 'beacon', 'x': x, 'y': y, 'r': 4.2, 'c': 'red', 'd': round(i * .37, 2), 'a': 1})
        # 밝은 그림 위에서는 빛 번짐(screen)이 약하다 — 가는 고리가 퍼져 경광등처럼 보이게
        fx.append({'t': 'ring', 'x': x, 'y': y, 'r': 3.2, 'c': 'red', 'd': round(i * .55, 2), 's': 2, 'a': .9})
    return fx

FXP = {  # 그림 속 경광등 자리(장 기준 %)
    'mci-1-arrive': [(52.4, 25), (49.4, 67.8)],
    'mci-2-setup': [(50.8, 26.7), (59.6, 23.7), (48.3, 68.4), (80.8, 64.7)],
    'mci-3-triage': [(50.9, 25.5), (59.1, 23.3), (49.4, 68), (80.6, 63.9)],
    'mci-4-transport': [(48.75, 14.4), (55, 17.5), (61.25, 22.2), (48.3, 68), (80.8, 64)],
    'mci-5-handover': [(48.75, 13.9), (55, 16.7), (49.4, 68), (79.4, 64.2), (92.5, 58.6)],
}
RINGS = {  # 분류 깔개 위 퍼지는 고리
    'mci-3-triage': [{'t': 'ring', 'x': 53, 'y': 55.5, 'r': 5, 'c': 'red', 'd': .4, 'a': .8}],
}


def scene(eid, name, kb='zoom-in', speed=.45, amt=.5, px=50, py=50, zoom=1, anim='fade', delay=0, dur=1.0, extra_fx=None):
    fx = beacons(FXP.get(name, [])) + RINGS.get(name, []) + (extra_fx or [])
    e = {'id': eid, 'type': 'image', 'x': 0, 'y': 0, 'w': 1920, 'h': 1080, 'src': IMG + name + '.jpg',
         'fit': 'cover', 'px': px, 'py': py, 'zoom': zoom, 'mask': 'none', 'radius': 0,
         'anim': anim, 'kb': kb, 'kbSpeed': speed, 'kbAmt': amt, 'fx': fx}
    if delay: e['delay'] = delay
    if dur: e['dur'] = dur
    return e


PICT = {  # 장 id → 그림 구성
    'cover': [scene('mini-a', 'mci-1-arrive', anim='none'),
              scene('mini-b', 'mci-3-triage', delay=2.6, dur=2.4)],
    'ask': [scene('mini-a', 'mci-4-transport', anim='none')],
    'ch1': [scene('mini-a', 'mci-5-handover', anim='none')],
    'ch2': [scene('mini-a', 'mci-1-arrive', anim='none')],
    'ch3': [scene('mini-a', 'mci-3-triage', anim='none', zoom=1.18, px=62, py=58)],
    'ch4': [scene('mini-a', 'x-xvr-room', anim='none')],
    'scenario': [scene('mini-a', 'mci-2-setup', anim='none', speed=.35, amt=.35)],
    'closing': [scene('mini-a', 'mci-5-handover', anim='none', kb='zoom-out')],
}
PICT_BG = {'fill': '#C6D3F6', 'off': True}
DROP = re.compile(r'^(yj-fade)$')


def picture(s):
    s['bg'] = copy.deepcopy(PICT_BG)
    els = [e for e in s['els'] if not DROP.match(e['id'])]
    recolor(els)
    s['els'] = copy.deepcopy(PICT[s['id']]) + els


KEEP_DARK = {'place', 'pitfall', 'xvr5', 'yeongjong'}

for s in deck['slides']:
    if s['id'] in KEEP_DARK:
        continue
    if s['id'] in PICT:
        picture(s)
    else:
        s['bg'] = copy.deepcopy(LIGHT_BG)
        recolor(s['els'])

now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
deck.update({'id': NAME, 'title': NAME, 'folder': FOLDER, 'created': now, 'modified': now,
             'bg': {'fill': '#EEF2FA'}})
deck['subtitle'] = deck.get('subtitle', '')
open(os.path.join(ROOT, OUT), 'w').write(json.dumps(deck, ensure_ascii=False, indent=1) + '\n')

# 목록(index.json)
IX = os.path.join(ROOT, 'taestep/decks/index.json')
ix = json.load(open(IX))
ix['items'] = [x for x in ix['items'] if x.get('id') != NAME]
ix['items'].append({'id': NAME, 'title': NAME, 'subtitle': deck['subtitle'], 'audience': deck.get('audience'),
                    'minutes': deck.get('minutes'), 'slides': len(deck['slides']), 'theme': deck.get('theme'),
                    'modified': now, 'folder': FOLDER})
open(IX, 'w').write(json.dumps(ix, ensure_ascii=False, indent=1))
print('wrote', OUT, len(deck['slides']), 'slides')
