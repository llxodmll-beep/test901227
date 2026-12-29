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


LAB, HOT, WORD = 'rgba(11,17,33,.94)', 'rgba(232,89,12,.30)', 'rgba(255,255,255,.11)'


def scene(s):
    """현장 장면 쪽(2026-12-29 사용자 요청 「장면 쪽도 다듬기」): 오른쪽 판 · 그림 위 이름표. 자리와 글은 그대로 두고 띠 · 바탕 · 테두리만"""
    els = s['els']; key = lambda e: (e.get('step'), e.get('exit')); near = lambda a, b: abs(a - b) < 1.5
    for e in [e for e in els if e['type'] == 'shape' and e.get('shape') == 'rect' and 6 <= e['w'] <= 10 and e['h'] >= 40]:      # 왼쪽 굵은 색 띠 → 안쪽의 짧은 표시
        box = next((o for o in els if o is not e and o['type'] == 'shape' and o.get('shape') == 'round' and key(o) == key(e) and near(o['x'], e['x']) and near(o['y'], e['y']) and near(o['h'], e['h'])), None)
        if not box: continue
        h = e['h']; n = round(h * .44) if h <= 100 else h - 32; low = h <= 100
        e.update(x=round(e['x'] + (11 if low else 0 if any(q['type'] == 'image' and q['w'] < 700 and q['x'] < e['x'] + 14 and q['x'] + q['w'] > e['x'] + 60 and q['y'] < e['y'] + h / 2 and q['y'] + q['h'] > e['y'] for q in els) else 8), 1), y=round(e['y'] + (h - n) / 2, 1), w=4, h=n, shape='round', radius=2)
        if e.get('fill', '').startswith('#'): e['fill'] = mix(e['fill'], '#FFFFFF', .22)      # 가늘어진 만큼 밝게
        if box.get('html') and box['x'] == 60 and h == 78: box.update(align='left', w=440); e['x'] -= 5      # 왼쪽 위 장면 이름: 표시와 글이 떨어지지 않게
        elif low and box.get('fill') != WORD and any(q['type'] == 'text' and q.get('align', 'left') == 'left' and key(q) == key(e) and 12 < q['x'] - box['x'] < 30 and box['y'] <= q['y'] < box['y'] + h for q in els): e['x'] -= 5
        if box.get('fill') == WORD:
            for q in els:      # 핵심 단어 글을 표시에서 조금 떼어 놓는다
                if q['type'] == 'text' and q['x'] == 1508 and key(q) == key(e) and box['y'] <= q['y'] < box['y'] + box['h']: q.update(x=1514, w=q['w'] - 6)
        if box.get('fill') in (LAB, 'rgba(10,17,38,.92)'): box.update(fill='rgba(12,19,37,.86)', stroke='rgba(255,255,255,.2)', sw=1.5, radius=10)
    for e in els:
        f = e.get('fill'); t = e['type']
        if t == 'shape':
            if e['x'] == 1456 and e['w'] == 440: e.update(fill='rgba(12,19,37,.92)', stroke='rgba(255,255,255,.13)', sw=1.5)
            elif f == HOT:
                e.update(fill='rgba(240,134,58,.2)', stroke='rgba(244,160,98,.72)', sw=2)
                if e['h'] == 98 and any(q.get('html') == '화재현장주요요소 활용 상황평가' and near(q['y'], e['y'] + 6) for q in els): e['h'] = 56      # 지금 말하는 세부지표
            elif f == WORD: e.update(fill='rgba(255,255,255,.06)', stroke='rgba(255,255,255,.12)', sw=1.5)      # 핵심 단어
            elif '주요행동지표' in e.get('html', '') and e['x'] == 1484: e.update(fill='rgba(240,134,58,.16)', stroke='rgba(240,150,84,.55)', sw=1.5, color='#FFC29A', weight=700)
            elif f == '#FFFFFF' and e.get('shape') == 'rect' and min(e['w'], e['h']) == 3: e.update(fill='rgba(255,255,255,.75)', **({'w': 2} if e['w'] == 3 else {'h': 2}))      # 이름표를 잇는 선
        if t == 'text':
            if e.get('html') == '세부지표' and e['x'] == 1484: e['color'] = '#FFB98A'
            if e.get('weight') == 800 and e.get('fs', 0) <= 36: e['weight'] = 700
        if t == 'image' and e['x'] == 1484 and e['w'] == 388: e['mask'] = 'round'      # 모서리가 테두리와 맞게


CARD, HOTC, PILL, TEALS = 'rgba(12,19,38,.66)', 'rgba(122,48,10,.72)', 'rgba(255,255,255,.17)', '#1A7480'


def figures(s, n):
    """숫자 · 표 쪽(2026-12-29 사용자 요청): 칸 · 강조 칸 · 색 · 작은 그림의 바탕. 숫자 · 글 · 자리 · 클릭은 그대로"""
    els = s['els']; add = []
    for e in els:
        f, t = e.get('fill'), e['type']
        if t == 'image':
            m = re.search(r'(firstin-s-ind-[a-z]+)-[a-z]+[.]webp', e['src'])
            if m and os.path.exists(os.path.join(MEDIA, m[1] + '-q.webp')): e['src'] = 'media/' + m[1] + '-q.webp'      # 파란 상자 → 은은한 바탕(cut/r86_ind.py)
            continue
        if t != 'shape': continue
        if f == CARD and e.get('shape') == 'rect' and min(e['w'], e['h']) == 3: e.update(fill='rgba(255,255,255,.75)', **({'w': 2} if e['w'] == 3 else {'h': 2}))      # 이름표를 잇는 선이 어두워 안 보이던 것
        elif f == CARD and e.get('sw') == 2: e.update(fill='rgba(13,20,39,.74)', stroke='rgba(255,255,255,.14)', sw=1.5)
        elif f == HOTC: e.update(fill='rgba(62,33,24,.88)', stroke='rgba(240,150,84,.72)', sw=2)
        elif f == PILL and e['h'] <= 50: e['fill'] = 'rgba(255,255,255,.1)'
        elif e.get('sw', 0) >= 4 and f == NONE and e['w'] > 100: e['sw'] = 4 if n == 14 else 2.5
        elif f == '#24406F' and e.get('shape') == 'ellipse': e.update(fill='rgba(255,255,255,.1)', stroke='rgba(255,255,255,.4)', sw=1.5)
        elif f in (TEALS, OR) and e['h'] == 44 and e.get('radius') == 22 and e.get('html'):      # 11쪽 덧말 딱지
            hot = f == OR; e.update(fill='rgba(240,134,58,.18)' if hot else 'rgba(255,255,255,.08)', stroke='rgba(240,150,84,.6)' if hot else 'rgba(255,255,255,.26)', sw=1.5, weight=700, color='#FFC29A' if hot else '#E4EAF5')
        if s['id'] and n == 15 and e['y'] == 292 and e['h'] == 84: e.update(fill=mix(e['fill'], DEEP, .38), stroke=mix(e['fill'], '#FFFFFF', .12), sw=1.5)      # 다섯 색 머리칸
        if n == 14: e['fill'] = {'#D5E4FF': '#CCD9F0', '#6F97D8': '#6A8CC4', '#34486E': '#2F4268', '#3A4A63': '#26324B'}.get(e['fill'], e['fill'])
        if n == 17 and e['fill'] == '#E6EAF1': e['fill'] = '#26324D'      # 밝은 바탕 막대가 틈으로 삐져나오던 것
        if n == 3:
            if e.get('stroke') == '#5B78A8': e.update(stroke='rgba(255,255,255,.18)', sw=1.5)
            if f == '#1D3560': e.update(fill='rgba(12,19,37,.92)', stroke='rgba(255,255,255,.34)', sw=1.5, weight=700, fs=e['fs']); [e.pop(q, None) for q in ('idle', 'idleC', 'idleA', 'idleP')]
            if e.get('html') in ('무전 지시', '현장 지휘'):
                im = next(q for q in els if q['type'] == 'image' and abs(q['x'] - e['x'] - 4) < 1 and q['w'] == 242); bx = next(q for q in els if q['type'] == 'shape' and q['x'] == e['x'] and q['h'] == 238)
                add.append((e, dict({k: v for k, v in e.items() if k in ('step', 'exit', 'delay', 'dur')}, id=e['id'] + 'f', type='image', x=bx['x'], y=bx['y'], w=bx['w'], h=bx['h'], src=fade(mix(OR, DEEP, .3), 26), fit='fill', mask='round', radius=14, anim='fade', rd=0)))
                e['fill'] = NONE; im['h'] = 238 - 6; im.setdefault('py', 0); bx.update(stroke='rgba(240,150,84,.6)', sw=2)
    if n == 17:
        for e in els:
            if e['type'] == 'text' and e.get('color') == '#33415C': e['color'] = '#D3DCEC'
    for e, g in add: els.insert(els.index(e), g)


def covers(s):
    """표지 · 부 시작 쪽(2026-12-30 사용자 요청 「표지도 다듬기」). 표지의 자리는 사용자가 고른 「왼쪽 정렬」 그대로, 굵기와 선만. 부 시작 쪽 셋은 제목 크기 · 높이를 하나로"""
    els = s['els']; tx = lambda e: re.sub('<[^>]+>', '', e.get('html') or '')
    if s['id'] == 'cover':
        for e in els:
            if e['type'] == 'text' and e.get('weight') == 900: e.update(weight=800, ls=-.05)
            elif e['type'] == 'shape' and e['x'] == 412: e.update(fill='rgba(255,255,255,.38)', h=2)
            elif e['type'] == 'shape' and e['x'] == 96 and e['w'] == 6: e.update(w=4, shape='round', radius=2, fill='#F0863A')
        return
    if s['id'] not in ('p1', 'p2', 'p3'): return
    top = next(e for e in els if tx(e) in ('1부', '2부', '3부')); dy = 240 - top['y']; big = [e for e in els if e['type'] == 'text' and e.get('fs', 0) in (88, 76) and e['w'] == 860]
    top['y'] = 240
    for e in els:
        if e['type'] == 'shape' and e['x'] == 196: e.update(y=e['y'] + dy, w=132, h=3, fill='#F0863A')
        elif e['type'] == 'shape' and e['w'] == 560: e.update(h=1.5, fill='rgba(255,255,255,.16)')
        elif e['type'] == 'shape' and e['w'] == 356:
            hot = e.get('stroke') == OR; e.update(fill='rgba(62,33,24,.88)' if hot else 'rgba(13,20,39,.8)', stroke='rgba(240,150,84,.72)' if hot else 'rgba(255,255,255,.16)', sw=2 if hot else 1.5, radius=14)
    for k, e in enumerate(big): e.update(fs=84, h=104, y=316 + 104 * k)
    if s['id'] == 'p3':
        for e in els:
            if e['type'] == 'text' and e['h'] == 160: e.update(y=580, color='#E4EAF5')
    i = max(k for k, e in enumerate(els) if e['type'] == 'image' and 'shade-left' in e['src']); els.insert(i + 1, dict(els[i], id=els[i]['id'] + 'b', w=1150))      # 글 뒤의 나무 · 집을 한 번 더 가라앉힌다


def polish(slides):
    N = 0
    for n_, s in enumerate(slides, 1):
        s['els'], n = tiles(s['els']); N += n
        if not s['id'].startswith('ex-'): rest(s); scene(s); figures(s, n_); covers(s); continue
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
