#!/usr/bin/env python3
"""소방안전관리자 60분 교안 V4(밝은 판) 만들기 — V3 와 「밝은 판 견본 3장」을 읽어 새 판으로 짠다. 둘 다 고치지 않는다.
원칙: 스킨 「강습 과정」의 바탕 · 주황 + 먹색 글씨, 회색 상자 대신 선 · 여백, 강조는 한 장에 한 가지, 글꼴 하나, 실제 훈련 사진 먼저, 영상 두 장만 먹색.
클릭 수 · 시간 · 교재 내용은 V3 그대로. 쓰기(저장소 맨 위에서): v4.py [훈련 영상 정지 화면 폴더]
주의: 다시 돌리면 V4 를 새로 쓴다(웹에서 고친 내용이 사라진다)."""
import json, copy, re, sys, datetime
B0 = '소방안전관리자 - 소방교육훈련과 소방계획서 '; V3 = B0 + '(60분) V3'; SMP = B0 + '(밝은 판 견본 3장)'; NEW = B0 + '(60분) V4'
D = 'taestep/decks/'; M = 'taestep/media/'
BG, INK, SUB, DIM, LINE, LINE2, ACC = '#F7F8FA', '#1D1F23', '#4B4E55', '#62656C', '#D4D6DA', '#8D9097', '#BA3E0C'
G1, G2, G3, W = '#E6E8EB', '#C9CCD2', '#6A6D74', '#FFFFFF'
if len(sys.argv) > 1:
    from PIL import Image
    F = sys.argv[1]
    def cut(f, box, size, name): Image.open(f).convert('RGB').crop(box).resize(size, Image.LANCZOS).save(M + name, quality=90)
    cut(F + '/e21.2.png', (660, 0, 1460, 1080), (800, 1080), 'fsm4-sec2-rescue.jpg')
    cut(M + 'fsm-sec3-binder-k.webp', (860, 0, 1660, 1080), (800, 1080), 'fsm4-sec3-binder.jpg')
    cut(F + '/e27.7.png', (0, 146, 1920, 796), (1920, 650), 'fsm4-closing-ev.jpg')
d = json.load(open(D + V3 + '.json')); L = d['slides']; smp = json.load(open(D + SMP + '.json'))['slides']

# ───── 부품
def T(i, x, y, w, h, html, fs=28, color=INK, weight=500, **kw): return dict(dict(id=i, type='text', x=x, y=y, w=w, h=h, step=0, html=html, fs=fs, color=color, weight=weight, align='left', lh=1.4, anim='rise', dur=0.6), **kw)
def R(i, x, y, w, h, fill=LINE, **kw): return dict(dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, step=0, fill=fill, html='', fs=24, color=INK, radius=0, anim='wipe', dur=0.6), **kw)
def IMG(i, x, y, w, h, src, **kw): return dict(dict(id=i, type='image', x=x, y=y, w=w, h=h, step=0, src=src, fit='cover', radius=0, anim='fade', dur=0.8), **kw)
def tag(s, w=500, c=SUB, fs=0): return f'<span style="font-weight:{w};color:{c}' + (f';font-size:{fs}px' if fs else '') + f'">{s}</span>'
NAV = [('도입', 120, 60), ('1 훈련 개념', 236, 150), ('2 훈련 실제', 428, 150), ('3 계획 수립', 620, 150), ('4 계획서 작성', 812, 176), ('정리', 1030, 60)]
def sect(n): return 0 if n <= 3 else 1 if n <= 11 else 2 if n <= 23 else 3 if n <= 30 else 4 if n <= 35 else 5
def nav(n, tail, ln=LINE, on=INK, off=DIM, tc=SUB, w=1680):
    c = sect(n); o = [R('nl', 120, 92, w, 1, ln, anim='none', dur=0)]
    o += [T(f'n{k}m', x, 48, ww + 30, 40, t, 24, on if k == c else off, 700 if k == c else 500, anim='none', rd=0) for k, (t, x, ww) in enumerate(NAV)]
    o.append(R('nu', NAV[c][1], 89, NAV[c][2], 4, on, anim='none'))
    if tail: o.append(T('ntail', 1230, 48, 570, 40, tail, 24, tc, 500, align='right', anim='none', rk=0))
    return o
def head(t, c=INK): return T('head', 120, 118, 1680, 88, t, 56, c, 800, lh=1.25, ls=-0.03, delay=0.1, rk=0)
def src(t, c=SUB): return T('src', 120, 948, 1680, 40, t, 24, c, 500, anim='fade', delay=0.3)
def g(s, i): return next(e for e in s['els'] if e['id'] == i)
def txt(s, i): return g(s, i)['html']
def put(o, i, **kw): next(e for e in o if e['id'] == i).update(kw)
def words(o, i, **kw):
    """색 칸 → 바탕 없는 글"""
    e = next(e for e in o if e['id'] == i)
    for k in ('fill', 'shape', 'stroke', 'sw', 'radius'): e.pop(k, None)
    e.update(type='text', **{'lh': 1.4, 'align': 'left', 'valign': 'middle', **kw})
def drop(o, *ids): o[:] = [e for e in o if e['id'] not in ids]
def sub1(o, i, a, b): e = next(e for e in o if e['id'] == i); assert a in e['html'], (i, a, e['html']); e['html'] = e['html'].replace(a, b)
def page(n, s, body, order=True):
    old = s['els']; o = lambda i: next((e['html'] for e in old if e['id'] == i), None)
    s['els'] = nav(n, o('ntail')) + ([head(o('head'))] if o('head') and not any(e['id'] == 'head' for e in body) else []) + body + ([src(o('src'))] if o('src') else [])
    if order:
        for k, e in enumerate(s['els']): e.setdefault('rk', k + 1)

# ───── 색 옮기기: 어두운 판 → 밝은 판
FILL = {'#E8A45C': ACC, '#ECE9E2': INK, '#D6D2C9': G3, '#B9B4AA': LINE2, '#A9A59C': LINE2, '#55565A': G2, '#6A6B6E': G3, '#3A3B3E': G2, '#F2705F': ACC, '#1C1D20': BG, 'rgba(236,233,226,0.34)': LINE2, '#CFCBC1': G1, '#F7F5F0': W, 'none': 'none'}
TXT = {'#F4F1EA': INK, '#ECE9E2': INK, '#D6D2C9': SUB, '#B9B4AA': SUB, '#A9A59C': SUB, '#E8A45C': ACC, '#F2705F': ACC, '#17181A': W, '#FFFFFF': W}
def tc(v): return TXT.get((v or '').upper() if (v or '').startswith('#') else v, v)
def light(s, skip=()):
    """V3 요소를 밝은 색으로 옮긴다. 메뉴 줄 · 제목 · 출처는 새로 짠다."""
    o = []
    for e in s['els']:
        if e['id'] in ('nl', 'nu', 'head', 'src', 'ntail') or re.match(r'n\dm$', e['id']) or e['id'] in skip: continue
        e = copy.deepcopy(e)
        if e.get('html'): e['html'] = re.sub(r'(color:)([^;"]+)', lambda m: m[1] + tc(m[2]), e['html'])
        if e['type'] == 'shape':
            f = e.get('fill'); e['fill'] = FILL.get(f, f if f in ('#212225', '#2D2D30', '#2A2723') else LINE if (f or '').startswith('rgba(236') else f)
            e['color'] = tc(e.get('color')); 
            if e.get('stroke'): e['stroke'] = LINE2
        elif e.get('color'): e['color'] = tc(e['color'])
        if e.get('font'): e.pop('font'); e['weight'] = 800; e['fs'] = round(e['fs'] * .74); e['ls'] = -0.03; e['lh'] = 1.2       # 좁고 긴 숫자 글꼴 → 본문 글꼴
        o.append(e)
    return o
def un(o, *ids, line=LINE2, dx=None, trim=0):
    """회색 상자를 걷고 윗줄 한 가닥만 남긴다. 안에 있던 글은 줄의 왼쪽 끝에 맞춘다."""
    for i in ids:
        p = next(e for e in o if e['id'] == i); x, y, w, h = p['x'], p['y'], p['w'], p['h']
        ins = [e for e in o if e is not p and e['x'] >= x and e['y'] >= y - 2 and e['x'] + e['w'] <= x + w + 12 and e['y'] + e['h'] <= y + h + 2 and e.get('step', 0) >= p.get('step', 0)]
        k = dx if dx is not None else (min([e['x'] for e in ins]) - x if ins else 0)
        for e in ins:
            if e.get('align') == 'right': e['w'] = x + w - trim - e['x']
            else: e['x'] -= k; e['w'] = min(e['w'] + k, x + w - e['x']) if e['type'] == 'text' else e['w']
        p.update(h=1, w=w - trim, fill=line, anim='wipe', radius=0); p.pop('stroke', None)
P = {}

def p2(s):
    o = light(s); put(o, 'q1', weight=800); page(2, s, o)
def p3(s):
    o = light(s)
    for k, (f, c) in enumerate(((G2, INK), (SUB, W), (SUB, W), (G3, W), (G3, W), (G2, INK))): put(o, f'g{k}', fill=f, color=c)
    for k in range(4): put(o, f'cn{k}', y=566, h=80)
    put(o, 'g4t', color=W); page(3, s, o, False)
def chap(n, k, t, st, items, eb, im, alt, cap):
    s = L[n - 1]
    b = [IMG('ph', 1120, 0, 800, 1080, 'media/' + im, alt=alt, rk=9), T('eb', 122, 300, 700, 48, eb, 32, ACC, 700, delay=.1), T('t1', 114, 356, 990, 160, t, 124, INK, 800, lh=1.2, ls=-0.045, delay=.2), T('st', 122, 526, 900, 60, st, 36, SUB, 500, delay=.35)]
    for j, it in enumerate(items): b += [R(f'il{j}', 122, 660 + j * 92, 860, 1, LINE2 if j == 0 else LINE, delay=.5 + j * .1), T(f'ii{j}', 122, 660 + j * 92, 860, 92, it, 40, INK, 700, valign='middle', delay=.55 + j * .1)]
    b += [R('il9', 122, 844, 860, 1, LINE, delay=.7)] + ([T('cap', 122, 980, 900, 40, cap, 24, SUB, 500, anim='fade', delay=.6)] if cap else [])
    s['els'] = nav(n, '', w=940) + b; s['bare'] = True
    # 사진이 메뉴 줄 끝(정리)을 가리지 않게 사진은 x 1120 부터
    for q, e in enumerate(s['els']): e.setdefault('rk', q + 1)
def p6(s):
    o = light(s); un(o, 'fn'); un(o, 'fl', 'fr', dx=34, trim=22); put(o, 'flv2', x=674); put(o, 'fr', w=822)
    for i, c in (('flb0', G2), ('flb1', LINE2), ('flb2', ACC), ('frb0', G2), ('frb1', LINE2), ('frb2', SUB)): put(o, i, fill=c, radius=0)
    put(o, 'flax', fill=LINE2); put(o, 'frax', fill=LINE2); page(6, s, o, False)
def p7(s):
    o = light(s, skip=('abl',))
    un(o, 'ab'); un(o, 'o0', 'o1', 'o2', dx=34)
    for k in range(3): put(o, f'on{k}', fs=76, y=334); put(o, f'ow{k}', color=SUB if k != 1 else INK, weight=500 if k != 1 else 700)
    for k in (0, 2): put(o, f'dim{k}', y=316, h=266, fill='rgba(247,248,250,0.62)', x=120 + k * 568, w=544)
    put(o, 'ok', x=688, y=308, w=544, h=9, fill=ACC, radius=0, anim='wipe'); next(e for e in o if e['id'] == 'ok').pop('stroke', None)
    b = [T('head', 120, 118, 1460, 150, txt(s, 'head'), 48, INK, 800, lh=1.4, ls=-0.02, delay=.1, rk=0)]
    page(7, s, b + o, False)
def p8(s):
    o = light(s, skip=('e0', 'e1', 'e2', 'e3', 'c0', 'c1', 'c2', 'c3', 'res', 'txl'))
    un(o, 'tx')
    for k, x, y, h, st, tx, al, c in ((0, 219, 262, 222, 1, 238, 'left', INK), (1, 289, 526, 262, 2, 308, 'left', ACC), (2, 1119, 262, 164, 3, 1138, 'left', INK), (3, 1719, 262, 222, 3, 1384, 'right', INK)):
        o.append(R(f'c{k}', x, y, 3, h, c, step=st, anim='fade'))
        ty = 254 if k != 1 else 640
        put(o, f'e{k}t', x=tx, y=ty, w=400 if k != 3 else 316, align=al, fs=44, weight=800); put(o, f'e{k}d', x=tx, y=ty + 60, w=420 if k in (0, 1) else 300 if k == 2 else 316, align=al)
    put(o, 'e3t', x=1384); put(o, 'n2', fill=INK); put(o, 'stop', color=W)
    put(o, 'rt', x=660, y=640, w=1140, h=150, align='left', fs=60, weight=800, ls=-0.03)
    page(8, s, o, False)

# 영상 장: 먹색 바탕(남색 막 없음)
DB, DI, DS, DL, DA = '#17181A', '#F3F2EF', '#C9C7C2', '#4A4B4E', '#F08A4B'
def dark(n, s, body):
    o = lambda i: txt(s, i)
    s['els'] = nav(n, o('ntail'), DL, DI, '#A3A19C', DS) + [head(o('head'), DI)] + body + [src(o('src'), DS)]; s['bare'] = True
    s['bg'] = {'fill': DB, 'off': True}
    for k, e in enumerate(s['els']): e.setdefault('rk', k + 1)
def p9(s):
    av = copy.deepcopy(g(s, 'av')); av['radius'] = 0
    b = [av, R('l0', 1330, 232, 470, 1, DS), T('ah', 1330, 250, 470, 44, txt(s, 'ah'), 30, DI, 700), T('ah2', 1330, 296, 470, 42, txt(s, 'ah2'), 26, DS)]
    for k in range(3):
        y = 356 + k * 112; b += [R(f'fd{k}', 1330, y, 470, 1, DL), T(f'fk{k}', 1330, y, 170, 112, txt(s, f'fk{k}'), 28, DS, valign='middle'), T(f'fv{k}', 1490, y, 310, 112, txt(s, f'fv{k}'), 64, DI, 800, align='right', valign='middle', ls=-0.02)]
    b += [R('aql', 1330, 730, 470, 3, DA), T('aqb', 1330, 748, 470, 130, txt(s, 'aqb'), 38, DA, 700, lh=1.45)]
    dark(9, s, b)
def p22(s):
    vv = copy.deepcopy(g(s, 'vv')); vv['radius'] = 0
    b = [vv, R('l0', 1330, 232, 470, 1, DS), T('vh', 1330, 250, 470, 44, '주목할 장면', 30, DI, 700)]
    Y = [300, 350, 440, 490, 580, 630]
    for k, y in enumerate(Y):
        hot = k in (1, 3, 5); b += [T(f'va{k}', 1330, y, 90, 50, txt(s, f'va{k}'), 29, DI if hot else DS, 700 if hot else 500), T(f'vt{k}', 1430, y, 370, 80, re.sub('color:#B9B4AA', 'color:' + DS, txt(s, f'vt{k}')), 29, DI if hot else DS)]
    b += [R('vql', 1330, 730, 470, 3, DA), T('vq', 1330, 748, 470, 130, txt(s, 'vq'), 38, DA, 700, lh=1.45)]
    dark(22, s, b)
def p10(s):
    o = light(s, skip=('ab0', 'ab1', 'hb1', 'hb2', 'pp0', 'pp1', 'pp2', 'pa0', 'pa1', 'arr'))
    un(o, 'a0', 'a1', 'b0', 'b1', dx=34)
    for k in (0, 1):
        y = 372 + k * 286; words(o, f'am{k}', x=120, y=y, w=400, h=46, fs=30, color=SUB, weight=700); put(o, f'at{k}', x=120, y=y + 50, fs=44, w=600); put(o, f'ad{k}', x=120, y=y + 124, w=790)
        put(o, f'an{k}', y=y - 14, color=INK, weight=800); e = next(e for e in o if e['id'] == f'an{k}'); e['html'] = e['html'].replace(ACC, INK)
    for i in ('hl1', 'hl2'): put(o, i, color=INK, fs=34, y=278, h=50, weight=800)
    put(o, 'a0', y=346, h=3, fill=INK); put(o, 'b0', y=346, h=3, fill=INK); put(o, 'a1', y=636); put(o, 'b1', y=636)
    put(o, 'bt0', y=366); [put(o, f'bv{k}', y=446, fs=50, weight=800) or put(o, f'bu{k}', y=512) for k in range(3)]
    put(o, 'bt1', y=656); o += [T('pp', 1000, 736, 800, 60, '경보 → 현장 확인 → 오작동일 때만 조치 · 복구', 34, INK, 700, step=4, delay=.15)]
    put(o, 'nt', x=1000, y=806, w=800, h=80, fs=42, weight=800, color=ACC); page(10, s, o, False)
def p11(s):
    o = light(s)
    for k in range(3): put(o, f'pn{k}', y=256, fs=84)
    for k in range(4): put(o, f'qn{k}', y=728, h=56, fs=35, color=SUB)
    page(11, s, o, False)
def p12(s):
    o = light(s); un(o, 'c1', 'c2', 'c3', 'c4')
    for i in ('n1', 'n2', 'n3', 'n4'): put(o, i, color=W)
    page(12, s, o, False)
def p13(s):
    o = light(s)
    for k in range(12): put(o, f'm{k}', fill=G1 if k < 10 else G2, color=INK, radius=0)
    for k in (10, 11): put(o, f'mo{k}', color=W, radius=0)
    un(o, 'b1', 'c2', 'c3', 'c4', 'c5'); put(o, 'b1', y=340)
    drop(o, 'l2', 'l3', 'l4', 'l5')
    for i in ('n2', 'n3', 'n4', 'n5', 'b1n'): put(o, i, fs=30, color=SUB, weight=700)
    page(13, s, o, False)
def p14(s):
    o = light(s); un(o, 'r0', 'r1', 'r2', 'r3', dx=36)
    for k in range(4):
        y = 424 + k * 124; words(o, f'rw{k}', x=1440, y=y, w=360, h=108, align='right', fs=28, color=ACC if k == 2 else SUB)
    put(o, 'g0', fill=G2, color=INK, radius=0); put(o, 'g1', fill=G3, color=W, radius=0); put(o, 'g2', color=W, radius=0); put(o, 'g3', radius=0); page(14, s, o, False)
def p15(s):
    o = light(s); un(o, 'eb1', 'eb2', 'eb3', 'eb4', line=LINE); page(15, s, o, False)
def p16(s):
    A = ['119 신고', '상황전파', '초기진화', '인명구조', '소방차 유도']; st = 1
    b = [R('a', 120, 236, 780, 3, INK, step=1), T('ak', 120, 254, 700, 44, '훈련자 · 각본 없음', 30, SUB, 700, step=1), T('ah', 120, 298, 780, 70, txt(s, 'ah'), 48, INK, 800, step=1, ls=-0.02), T('msg', 120, 398, 780, 100, '평가관이 건넨 <b>상황카드(메시지)</b>를<br>받고 바로 행동', 34, INK, 500, step=1, delay=.1, lh=1.45)]
    for k, t in enumerate(A): b += [R(f'al{k}', 120, 520 + k * 60, 780, 1, LINE, step=1, delay=.15 + k * .05), T(f'ac{k}', 120, 520 + k * 60, 780, 60, t, 32, INK, 700, step=1, valign='middle', delay=.2 + k * .05)]
    b += [R('al9', 120, 820, 780, 1, LINE, step=1, delay=.4), T('at2', 120, 832, 780, 96, '평소 교육 · 훈련받은 대로<br>→ 개개인 임무에 대한 <b>학습효과</b>', 32, SUB, 500, step=1, delay=.45, lh=1.45)]
    b += [R('b', 1000, 236, 800, 3, ACC, step=2), T('bk', 1000, 254, 700, 44, '진행팀 · 각본 필수', 30, ACC, 700, step=2), T('bh', 1000, 298, 800, 70, txt(s, 'bh'), 48, INK, 800, step=2, ls=-0.02)]
    for k, t in enumerate(('사전미팅', '평가관 배치', '훈련실시 · 평가', '현장회의')):
        x = 1000 + (0, 180, 392, 650)[k]; b += [T(f'bn{k}', x, 396, 100, 40, str(k + 1), 28, SUB, 700, step=2, delay=.1 + k * .06, rd=0), T(f'bp{k}', x, 432, 250, 54, t, 34, INK, 700, step=2, delay=.12 + k * .06, ls=-0.02)]
    b += [R('bl', 1000, 520, 800, 1, LINE, step=2), T('bs', 1000, 532, 800, 56, txt(s, 'bs'), 32, INK, 500, step=2, valign='middle', delay=.3), R('bl2', 1000, 600, 800, 1, LINE, step=2),
          T('bk1', 1000, 620, 800, 42, '준비물', 28, SUB, 700, step=2, delay=.35), T('bt', 1000, 664, 800, 104, '상황카드 · 평가표 · 평가관 표찰 · 통제관 경광등<br>무전기 · <b>안전모 등 안전장구</b>', 32, INK, 500, step=2, delay=.4, lh=1.5),
          R('bl3', 1000, 790, 800, 1, LINE, step=2), T('bk2', 1000, 808, 800, 42, '상황을 실감 나게 하는 장치', 28, SUB, 700, step=2, delay=.45), T('bu', 1000, 852, 800, 56, '화재표지판 · 연기발생장치', 32, INK, 500, step=2, delay=.5)]
    page(16, s, b)
def p17(s):
    o = light(s)
    for e in o:
        if re.match(r'f\d\d$', e['id']): e['color'] = INK if e['fill'] == G2 else W
        if re.match(r'n\d$', e['id']): e.update(fs=76, y=e['y'] + 6)
    page(17, s, o, False)
def p18(s):
    o = light(s, skip=[f'h{k}' for k in range(6)])
    for k in range(6):
        hot = k == 3; x = 120 + (k % 3) * 568; y = 232 + (k // 3) * 350
        put(o, f'c{k}', y=y + 4, w=520, h=4 if hot else 1, fill=ACC if hot else LINE2, anim='wipe', x=x)
        put(o, f'hn{k}', x=x, y=y + 18, h=52, color=ACC if hot else SUB, w=240); put(o, f'hm{k}', x=x + 244, w=276, y=y + 18, h=52, color=ACC if hot else INK)
        put(o, f't{k}', x=x, y=y + 76); put(o, f'd{k}', x=x, y=y + 146, w=544, lh=1.6)
    page(18, s, o, False)
def p19(s):
    o = light(s)
    for i in ('top', 'c0', 'c1', 'c2', 'c3', 'c4', 'c5'): put(o, i, fill=W, stroke=LINE2, sw=1)
    put(o, 'top', stroke=INK, sw=2)
    for i in ('v0', 'hz', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6'): put(o, i, fill=LINE2)
    put(o, 'k1', fill=ACC); put(o, 'k1t', color=ACC, weight=700); put(o, 'k2', fill=G2); page(19, s, o, False)
def p20(s):
    o = light(s); un(o, 'c1', 'c2', 'c3', 'c4', dx=32)
    drop(o, 'l1', 'l2', 'l3', 'l4')
    for k, x in enumerate((120, 546, 972, 1398), 1): put(o, f'v{k}', x=x - 4, w=400)
    for k in range(5): words(o, f'dt{k}', color=G3, x=118, w=402)
    for k in range(5): c = ('#DADCE0', '#BFC2C8', LINE2, G3, INK)[k]; put(o, f'sv{k}', fill=c, color=INK if k < 2 else W)
    for k in range(3): words(o, f'j{k}', x=972, w=130, h=68, fs=34, color=INK if k == 0 else SUB, weight=800); put(o, f'jt{k}', x=1080)
    page(20, s, o, False)
def p23(s):
    o = light(s, skip=('c4l',)); un(o, 'c4')
    for k in range(3): put(o, f'n{k}', fs=44, y=280 + k * 180 + 16, h=60)
    page(23, s, o, False)
def p25(s):
    o = light(s); put(o, 'pl', fill=INK, color=W); put(o, 'ax1', fill=G3); put(o, 'ax2', fill=G2); page(25, s, o, False)
def p26(s):
    o = light(s); put(o, 'bf', fill=LINE2)
    for k in range(3): put(o, f'h{k}', color=INK)
    page(26, s, o, False)
def p27(s):
    o = light(s)
    for k in range(4): put(o, f'q{k}', fill='#212225')
    un(o, 'q0', 'q1', 'q2', 'q3', line=LINE)
    for k in range(4): put(o, f'n{k}', fs=100, y=296)
    page(27, s, o, False)
def p28(s):
    o = light(s)
    for k in range(4): words(o, f'q{k}', y=236, h=60, color=INK if k == 3 else SUB)
    o.insert(4, R('ql', 120, 304, 1680, 2, INK)); put(o, 'e1', fill=G1, radius=0); un(o, 'e2', 'e3', 'nw')
    put(o, 'fl', radius=0); put(o, 'e2', y=486); put(o, 'e3', y=486); page(28, s, o, False)
def p29(s):
    o = light(s)
    for k in range(4):
        x = 120 + k * 420; y = 400 - k * 56; hot = k == 1
        put(o, f'c{k}', w=1, fill=LINE2, anim='wipe'); put(o, f'e{k}', h=6, fill=ACC if hot else INK)
        put(o, f'n{k}', fs=52, y=y + 32, h=74); put(o, f't{k}', x=x + 74)
    page(29, s, o, False)
def p30(s):
    o = light(s); drop(o, *[f'b{k}' for k in range(1, 16)]); un(o, 'c1', 'c2', 'c4', dx=0, trim=24); un(o, 'c3', 'c5', dx=0)
    for e in o:
        if re.match(r'(cv|t)\d+$', e['id']): e['x'] -= 30 if e['id'][0] == 'c' else 26
        if e['id'].startswith('bn'): e.update(x=e['x'] - 20, y=e['y'] - 1, w=58, h=44, align='left', color=SUB, fs=24, weight=700, valign='top', lh=1.75, html=e['html'].replace('</b>', '호</b>'))
        if e['id'].startswith('cc'): e['color'] = SUB
        if re.match(r't\d+$', e['id']): e['fs'] = 30; e['w'] = min(e['w'] + 20, 500)
    page(30, s, o, False)
def p31(s):
    o = light(s)
    for k in range(3): put(o, f'n{k}', fs=118, y=752, h=150)
    for k, x in ((0, 284), (1, 868), (2, 1364)): put(o, f'u{k}', x=x, y=836)
    page(31, s, o, False)
def p32(s):
    o = light(s, skip=('kl0', 'kl1')); un(o, 'c0', 'c1', 'c2', 'k0', 'k1', dx=32)
    for i in ('c0', 'c1', 'c2', 'k0', 'k1'): drop(o, i)
    put(o, 'g1', fs=34, color=INK, weight=700, y=218); put(o, 'g2', fs=34, color=INK, weight=700, y=618); put(o, 'g1l', fill=INK); put(o, 'g2l', fill=INK, h=1); page(32, s, o, False)
def p33(s):
    o = light(s); un(o, 'a', 'e1', dx=34, trim=24); un(o, 'b', 'e2', dx=34)
    put(o, 'a', h=3, fill=INK); put(o, 'b', h=3, fill=ACC)
    for i in ('ah', 'at0', 'at1', 'at2', 'at3', 'at4'): e = next(e for e in o if e['id'] == i); e.update(fill=W, stroke=LINE2, sw=1, radius=0)
    for i in ('bh', 'btm'): e = next(e for e in o if e['id'] == i); e.update(fill=W, stroke=ACC, sw=2, radius=0, color=INK)
    # 조직도는 칸의 가운데에(글을 왼쪽으로 옮길 때 함께 밀린 것을 되돌린다)
    V = {e['id']: e for e in s['els']}
    for i in ['ah', 'av', 'ahz', 'bh', 'bv', 'btm'] + [f'av{k}' for k in range(5)] + [f'at{k}' for k in range(5)]: put(o, i, x=V[i]['x'])
    for i in ('av', 'ahz', 'av0', 'av1', 'av2', 'av3', 'av4'): put(o, i, fill=LINE2)
    put(o, 'ab', x=120, w=828, align='center'); put(o, 'av', h=33); put(o, 'bb', x=972, w=828, align='center'); page(33, s, o, False)
def p34(s):
    o = light(s); un(o, *[f'c{k}' for k in range(6)], line=LINE); un(o, 'k2', 'k3', 'k4', 'k5'); drop(o, 'kl2', 'kl3', 'kl4', 'kl5')
    for k in range(2, 6): put(o, f'kv{k}', fs=40, weight=800); put(o, f'kk{k}', color=SUB); put(o, f'kd{k}', y=590)
    words(o, 'x3', x=546, y=776, w=402, h=112, fs=34, color=ACC, lh=1.45); page(34, s, o, False)
def p35(s):
    o = light(s, skip=('cl1', 'cl2', 'cl3', 'cl4')); un(o, 'c1', 'c2', 'c3', 'c4', dx=28); un(o, 'r', dx=34)
    for k in range(1, 5): y = 296 + (k - 1) * 156; words(o, f'cb{k}', x=120, y=y, w=70, h=140, fs=52, color=INK, weight=800, lh=1.2); put(o, f'cv{k}', x=196, fs=40, weight=700); put(o, f'cd{k}', x=660, w=640, fs=31)
    put(o, 'r', x=1380, w=420)
    for e in o:
        if re.match(r'(rk|rt\d|rl|w0|wt\d)$', e['id']): e['x'] = 1380
        if re.match(r'(w0|wt\d)$', e['id']): e['w'] = 420
        if re.match(r'rm\d$', e['id']): e.update(x=1634, w=166)
        if e['id'] in ('w5', 'w6'): e['x'] = 1465
        if e['id'] == 'rl': e['w'] = 420
    page(35, s, o, False)
def p36(s):
    o = light(s); put(o, 'kt', color=W); page(36, s, o, False)
def p37(s):
    s['els'] = [IMG('ph', 0, 0, 1920, 650, 'media/fsm4-closing-ev.jpg', alt='소방대원들이 덮개를 씌운 전기차를 이동식 수조로 둘러싸는 훈련 장면'), T('t1', 114, 706, 1700, 160, '계획은 문서로, 대응은 몸으로', 116, INK, 800, lh=1.2, ls=-0.045, delay=.2), T('k', 120, 872, 900, 60, '질의응답', 40, ACC, 700, delay=.4), T('th', 120, 948, 900, 44, '감사합니다', 28, SUB, 500, delay=.5), T('cap', 1100, 664, 700, 40, '2024 계양구 긴급구조종합훈련 · 전기차 화재 진압', 24, SUB, 500, align='right', anim='fade', delay=.6)]
    s['bare'] = True

for n, k in ((1, 0), (5, 1), (21, 2)):
    keep = {q: L[n - 1].get(q) for q in ('id', 'time', 'title', 'section') if q in L[n - 1]}; L[n - 1] = {**copy.deepcopy(smp[k]), **keep}
chapters = {4: (4, 1, '소방교육훈련', '왜, 무엇을, 어떻게 가르치고 훈련하는가', ['1 훈련의 개념', '2 훈련의 실제'], '제2편 · 27분', 'fsm4-sec2-rescue.jpg', '붉은 연기 속에서 소방대원들이 차량 안 요구조자를 구조하는 훈련 장면', '사진 · 2024 계양구 긴급구조종합훈련'),
            24: (24, 3, '소방계획서', '우리 건물의 위험을 관리하는 한 권의 계획', ['3 계획의 수립', '4 계획서 작성'], '제3편 · 23분', 'fsm4-sec3-binder.jpg', '바인더에 끼운 건물 평면도에 연필로 표시하는 손', '')}
for n, s in enumerate(L, 1):
    dk = n in (9, 22)
    if n in chapters: chap(*chapters[n])
    elif n not in (1, 5, 21): globals()[f'p{n}'](s)
    s.update(finish='plain', stagger=0, layout='free')
    if not dk: s['bg'] = {'fill': BG, 'off': True}
    if n in (4, 24, 37): s['tr'] = 'fade'
for s in L:
    for e in s['els']:
        if e['type'] == 'widget':
            for q in ('color', 'accent', 'track', 'ring', 'fill'):
                if e.get(q): e[q] = tc(e[q])
# 휴대폰 세로 읽기 순서(rk) · 읽지 않을 것(rd: 0)
READ = {6: 'flh fls fll0 flv0 fll1 flv1 fll2 flv2 frh frs frl0 frv0 frl1 frv1 frl2 frv2 fnt', 12: 't1 d1 t2 d2 t3 d3 t4 d4 rc1 rc2',
        30: 'cv1 cc1 bn1 t1 bn2 t2 cv2 cc2 bn3 t3 bn4 t4 bn6 t6 bn13 t13 cv3 cc3 bn5 t5 cv4 cc4 bn8 t8 bn9 t9 cv5 cc5 bn7 t7 bn10 t10 bn11 t11 bn12 t12 bn14 t14 bn15 t15',
        32: 'g1 cv0 ct0 cd0 cr0 cv1 ct1 cd1 cr1 cv2 ct2 cd2 cr2 g2 kv0 kt0 kd0 kv1 kt1 kd1',
        34: 'cv0 cd0 cv1 cd1 cv2 cd2 cv3 cv4 cd4 cv5 cd5 kk2 kv2 kd2 kk3 kv3 kd3 x3 kk4 kv4 kd4 kk5 kv5 kd5',
        13: 'b1n b1t b1d n2 t2 d2 n3 t3 d3 n4 t4 d4 n5 t5 d5'}
SKIP = {12: r'n\d$', 13: r'mo?\d+$', 20: r'(dt|sv)\d$'}
for n, q in READ.items():
    for k, i in enumerate(q.split(), 1): next(e for e in L[n - 1]['els'] if e['id'] == i)['rk'] = k
    next(e for e in L[n - 1]['els'] if e['id'] == 'src')['rk'] = 99
for n, q in SKIP.items():
    for e in L[n - 1]['els']:
        if re.match(q, e['id']): e['rd'] = 0
exec(open('tools/fsm-deck/v4_notes.py', encoding='utf-8').read())
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
d.update(id=NEW, title='소방교육훈련과 소방계획서 V4', theme='warm', accent=ACC, finish='plain', created=now, modified=now); d.pop('bg', None); d.pop('fonts', None)
json.dump(d, open(D + NEW + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
v3 = json.load(open(D + V3 + '.json'))['slides']; st = lambda s: max([e.get('step') or 0 for e in s['els']] + [0])
assert [st(a) for a in L] == [st(b) for b in v3], [(i + 1, st(a), st(b)) for i, (a, b) in enumerate(zip(L, v3)) if st(a) != st(b)]
assert not [(i + 1, e['id'], e.get('fs')) for i, s in enumerate(L) for e in s['els'] if e['type'] == 'text' and e['fs'] < 24]
bad = {c for s in L for e in s['els'] for c in (e.get('fill'), e.get('color')) if c in ('#212225', '#2D2D30', '#2A2723', '#ECE9E2', '#F4F1EA', '#E8A45C') or (c or '').startswith(('rgba(236', 'rgba(232', 'rgba(242'))}
print('ok', len(L), [st(s) for s in L], '남은 어두운 판 색:', bad)
