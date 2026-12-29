"""마감 다듬기(2026-12-29 사용자 요청 「그림들을 살리되 섬세하게, 더 깔끔하면서 완성도 있게」).
그림 · 문구 · 자리 · 클릭 순서는 그대로 두고, 그림을 둘러싼 것(이름표 · 테두리 · 색 띠 · 화살표 · 번호 · 핵심 띠)만 고친다.
- 그림 위에 얹힌 원색 이름표 → 그림 아래쪽이 그 색으로 짙어지고 글은 그 위에(그림이 칸 끝까지 이어진다)
- 카드 왼쪽 굵은 색 띠 → 제목 옆 짧은 표시 하나, 테두리는 가늘게
- 번쩍이는 화살표 → 가는 화살표, 색은 채도를 낮춘 한 벌"""
import os, re

MEDIA = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../taestep/media'))
NONE = 'rgba(0,0,0,0)'
OR = '#D2591B'
PAL = {'#CC4A06': OR, '#D9540F': OR, '#E8590C': OR, '#D9342B': '#B83A2E', '#C93A2B': '#B83A2E', '#2F6FD0': '#2D62AE', '#1F5FBF': '#2D62AE', '#2F7FC4': '#2F74AE',
       '#7A5AC2': '#6A54A8', '#0B7A86': '#1A7480', '#0B7A75': '#1A7470'}
DEEP = '#0C1326'


def mix(a, b, t):
    p = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join('%02X' % round(x * (1 - t) + y * t) for x, y in zip(p(a), p(b)))


def fade(c, k):
    """칸 아래쪽이 c 로 짙어지는 그림(k = 짙은 부분의 비율 %)"""
    n = 'firstin-s-fade-%s-%d.svg' % (c[1:].lower(), k); f = os.path.join(MEDIA, n)
    if not os.path.exists(f):
        st = [(0, 0), (100 - k * 1.55, 0), (100 - k * 1.12, .46), (100 - k * .8, .86), (100, .97)]
        open(f, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 100" width="20" height="200" preserveAspectRatio="none"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">%s</linearGradient></defs><rect width="10" height="100" fill="url(#g)"/></svg>'
                           % ''.join('<stop offset="%.3f" stop-color="%s" stop-opacity="%.2f"/>' % (max(0, a) / 100, c, o) for a, o in st))
    return 'media/' + n


def arrow():
    n = 'firstin-s-arrow-b.svg'; f = os.path.join(MEDIA, n)
    if not os.path.exists(f):
        open(f, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 104 56" width="208" height="112"><path d="M14 28 H88 M66 9 L88 28 L66 47" fill="none" stroke="#E9B48F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return 'media/' + n


def tiles(els):
    """그림 칸 = 그림 + 이름표 + 테두리"""
    n = 0; out = list(els); key = lambda e: (e.get('step'), e.get('exit')); near = lambda a, b: abs(a - b) < 1.5
    for o in [e for e in els if e['type'] == 'shape' and e.get('fill') == NONE and e.get('stroke') and e.get('sw')]:
        same = [e for e in els if e is not o and key(e) == key(o) and near(e['x'], o['x']) and near(e['w'], o['w'])]
        im = next((e for e in same if e['type'] == 'image' and near(e['y'], o['y'])), None)
        lb = next((e for e in same if e['type'] == 'shape' and near(e['y'] + e['h'], o['y'] + o['h']) and e['h'] < o['h'] * .5 and e.get('fill') != NONE), None)
        if not (im and lb): continue
        c = PAL.get(lb['fill']); base = mix(c, DEEP, .3) if c else DEEP; r = o.get('radius', 12)
        im.update(h=o['h'], radius=r, mask='round')      # 모서리가 테두리 밖으로 나오지 않게
        g = {k: v for k, v in lb.items() if k in ('step', 'exit', 'delay', 'dur', 'rd')}
        g.update(id=lb['id'] + 'f', type='image', x=o['x'], y=o['y'], w=o['w'], h=o['h'], src=fade(base, min(60, round(lb['h'] / o['h'] * 100))), fit='fill', mask='round', radius=r, anim='fade', rd=0)
        lb['fill'] = NONE; out.insert(next(i for i, e in enumerate(out) if e is lb), g)
        o.update(stroke=mix(c, '#FFFFFF', .18) if c else 'rgba(255,255,255,.2)', sw=2 if c else 1.5); n += 1
    return out, n


def thin(e):
    if e['type'] == 'image' and 's-arrow-a.svg' in e.get('src', ''): e.update(src=arrow(), x=round(e['x'] + e['w'] * .11, 1), y=round(e['y'] + e['h'] * .11, 1), w=round(e['w'] * .78, 1), h=round(e['h'] * .78, 1))


def rest(s):
    """해설 장이 아닌 쪽: 같은 핵심 띠 · 화살표 · 색으로 맞춘다"""
    for e in s['els']:
        thin(e)
        if e.get('idle') == 'trace':
            for q in ('idle', 'idleC', 'idleA', 'idleP'): e.pop(q, None)
        if e['type'] != 'shape': continue
        f = e.get('fill')
        if '핵심' in e.get('html', '') and e['h'] >= 60 and f in PAL: e.update(fill=NONE, color='#F0863A', weight=700)
        elif f == 'rgba(10,17,38,.95)' and e['w'] > 1000: e.update(fill='rgba(13,20,39,.86)', stroke='rgba(255,255,255,.16)', sw=1.5, radius=14)
        elif e.get('stroke') == '#FF7A29' and e['w'] > 1000: e.update(stroke='rgba(255,255,255,.18)', sw=1.5, radius=14)      # 4쪽 핵심 띠
        elif f in PAL: e['fill'] = PAL[f]
        if e.get('stroke') in PAL: e['stroke'] = PAL[e['stroke']]


def polish(slides):
    N = 0
    for s in slides:
        s['els'], n = tiles(s['els']); N += n
        if not s['id'].startswith('ex-'): rest(s); continue
        heads = [e for e in s['els'] if e['type'] == 'text' and e['x'] == 746 and e['h'] in (54, 58)]
        for e in s['els']:
            t = e['type']; f = e.get('fill')
            thin(e)
            if t == 'text' and e.get('weight') == 800 and not (e['y'] == 98 and e['h'] == 80): e['weight'] = 700
            if t != 'shape': continue
            if e.get('weight') == 800: e['weight'] = 700
            if e['x'] == 706 and e['w'] == 10:      # 카드 왼쪽 색 띠 → 제목 옆 짧은 표시
                h = next((q for q in heads if q.get('step') == e.get('step') and q.get('exit') == e.get('exit') and 0 < q['y'] - e['y'] < 30), None)
                if h: e.update(x=728, y=round(h['y'] + h['h'] / 2 - 15, 1), w=5, h=30, fill='#F0863A', shape='round', radius=3)
            elif e['x'] == 706 and e['w'] == 1118: e.update(fill='rgba(13,20,39,.7)', stroke='rgba(255,255,255,.13)', sw=1.5, radius=14)
            elif e.get('shape') == 'ellipse' and 30 <= e['w'] <= 60 and f in PAL: e.update(fill='rgba(9,14,28,.8)' if PAL[f] != OR else OR, stroke='rgba(255,255,255,.55)', sw=1.5)
            elif e.get('html') == '평가표 세부지표': e.update(fill=NONE, color='#FFB98A', x=e['x'] - 18, fs=28)
            elif e.get('shape') == 'ellipse' and e['w'] == 12: e.update(x=e['x'] + 2, y=e['y'] + 2, w=8, h=8, radius=4, fill='#F0863A')
            elif f == 'rgba(255,255,255,.08)': e.update(fill='rgba(255,255,255,.06)', **(dict(stroke='rgba(255,255,255,.16)', sw=1.5) if e.get('sw') else {}))
            elif e['x'] == 96 and e['w'] == 1728 and e['h'] == 84: e.update(fill='rgba(13,20,39,.86)', stroke='rgba(255,255,255,.16)', radius=14); [e.pop(q, None) for q in ('idle', 'idleC', 'idleA', 'idleP')]
            elif e['x'] == 96 and e['h'] == 84 and '핵심' in e.get('html', ''): e.update(fill=NONE, color='#F0863A', fs=32)
            elif f in PAL: e['fill'] = PAL[f]
            if e.get('stroke') in PAL: e['stroke'] = PAL[e['stroke']]
    print('마감 다듬은 그림 칸', N)
