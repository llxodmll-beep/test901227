#!/usr/bin/env python3
"""소방안전관리자 60분 교안 V3 만들기 — 원본(60분)을 읽어 새 판으로 짠다. 원본은 고치지 않는다.
원칙(CLAUDE.md 「AI 가 만든 티가 나지 않게」 · 공기호흡기 V4 와 같은 결): 먹색 바탕, 호박색 강조 장마다 한 곳, 유리 카드 · 빛 · 장식 아이콘 없음,
제목 칠하기 없음, 실제 훈련 사진 먼저, 클릭 수 · 발표 시간 · 멘트는 원본 그대로.
주의: 다시 돌리면 V3 를 새로 쓴다(웹에서 고친 V3 내용이 사라진다)."""
import json, re, copy, datetime
D = 'taestep/decks/'
SRC = '소방안전관리자 - 소방교육훈련과 소방계획서 (60분)'
NEW = SRC + ' V3'
INK, HEAD, SUB, DIM, AMB, WARN = '#ECE9E2', '#F4F1EA', '#D6D2C9', '#B9B4AA', '#E8A45C', '#F2705F'
LINE, LINE2, PANEL, PANEL2, MID = 'rgba(236,233,226,0.16)', 'rgba(236,233,226,0.34)', '#212225', '#2D2D30', '#55565A'
NUM = 'Bebas Neue'
BGI = {'src': 'media/scba-bg-dark-1.jpg', 'tone': 'none', 'dim': 0, 'motion': 'none'}
d = json.load(open(D + SRC + '.json'))
S = {s['id']: s for s in d['slides']}

# ───── 부품
def T(i, x, y, w, h, html, fs=28, color=INK, weight=500, **kw):
    return dict(dict(id=i, type='text', x=x, y=y, w=w, h=h, step=0, html=html, fs=fs, color=color, weight=weight, align='left', lh=1.35, anim='rise', dur=0.6), **kw)
def R(i, x, y, w, h, fill=LINE, **kw):
    return dict(dict(id=i, type='shape', shape='rect', x=x, y=y, w=w, h=h, step=0, fill=fill, html='', fs=24, color=INK, radius=0, anim='wipe', dur=0.6), **kw)
def N(i, x, y, w, h, v, fs=150, color=HEAD, **kw):
    return T(i, x, y, w, h, v, fs, color, 400, font=NUM, lh=1, ls=0.01, **kw)
def IMG(i, x, y, w, h, src, **kw):
    return dict(dict(id=i, type='image', x=x, y=y, w=w, h=h, step=0, src=src, fit='cover', radius=0, anim='fade', dur=0.8), **kw)
NAV = [('도입', 120, 60), ('1 훈련 개념', 236, 150), ('2 훈련 실제', 428, 150), ('3 계획 수립', 620, 150), ('4 계획서 작성', 812, 176), ('정리', 1030, 60)]
def sect(n): return 0 if n <= 3 else 1 if n <= 11 else 2 if n <= 23 else 3 if n <= 30 else 4 if n <= 35 else 5
def nav(n, tail):
    c = sect(n); o = [R('nl', 120, 92, 1680, 1, anim='none', dur=0)]
    for k, (t, x, w) in enumerate(NAV):
        o.append(T(f'n{k}m', x, 48, w + 30, 40, t, 24, HEAD if k == c else '#A9A59C', 700 if k == c else 500, anim='none', rd=0))
    o.append(R('nu', NAV[c][1], 90, NAV[c][2], 4, AMB, anim='none'))
    o.append(T('ntail', 1230, 48, 570, 40, tail, 24, DIM, 500, align='right', anim='none', rk=0))
    return o
def head(t, **kw): return T('head', 120, 114, 1680, 88, t, 54, HEAD, 800, lh=1.25, ls=-0.03, anim='mask', delay=0.1, **kw)
def src(t, y=952): return T('src', 120, y, 1680, 40, t, 24, DIM, 500, anim='fade', delay=0.3)
def txt(s, i): return next(e['html'] for e in s['els'] if e['id'] == i)
def plain(h): return re.sub(r'<span[^>]*>|</span>', '', h)

# ───── 색 · 효과 옮기기(그림 구성을 그대로 두는 장)
CM = {'#54DFF7': INK, '#F5FAFF': HEAD, '#D3E2F4': SUB, '#C6D6EA': SUB, '#B6CBDE': DIM, '#A9BEDA': DIM, '#9FB3CE': DIM, '#8FA9C6': DIM, '#7FA6CF': DIM, '#6F86A3': '#A9A59C',
      '#8CC0FF': SUB, '#BDF3FF': HEAD, '#2FA3C4': DIM, '#FFAD44': AMB, '#FFC673': AMB, '#FFD08A': AMB, '#FF6256': WARN, '#FF9A91': WARN, '#FFA39B': WARN, '#04121F': '#17181A',
      '#5E8CAE': MID, '#3E86A6': MID, '#23688A': MID, '#2A5876': MID, '#2FB9DB': SUB, '#6FB0FF': SUB, '#4A9BFF': SUB, '#0A1B33': '#17181A', '#081527': '#1C1D20', '#E8590C': AMB, 'accent': AMB, '#1B0705': '#17181A'}
def col(v):
    if v in CM: return CM[v]
    m = re.match(r'rgba\((\d+), ?(\d+), ?(\d+), ?([\d.]+)\)', v or '')
    if not m: return v
    r, g, b, a = int(m[1]), int(m[2]), int(m[3]), float(m[4])
    if (r, g, b) in ((84, 223, 247), (160, 200, 255), (255, 255, 255)): return f'rgba(236,233,226,{round(a, 3)})'
    if (r, g, b) == (255, 173, 68): return f'rgba(232,164,92,{a})'
    if (r, g, b) in ((255, 98, 86), (255, 154, 145)): return f'rgba(242,112,95,{a})'
    return v
def recolor(e):
    for k in ('fill', 'stroke', 'color'):
        if e.get(k): e[k] = col(e[k])
    if e.get('html'): e['html'] = re.sub(r'(color:)([^;"]+)', lambda m: m[1] + col(m[2]), e['html'])
MOVE = {'fold': 'rise', 'pop': 'fade', 'zoom': 'rise', 'flap': 'rise', 'left': 'fade', 'right': 'fade', 'pin': 'fade'}
def port(s, drop=(), icons=(), keepcount=False):
    """원본 요소를 옮긴다: 꼬리표 줄 · 카드 윗색띠 · 장식 아이콘 빼기, 색 바꾸기, 효과 가라앉히기."""
    o = []
    for e in s['els']:
        e = copy.deepcopy(e); i = e['id']
        if i in ('rule', 'kick', 'head', 'src') or i in drop: continue
        if e['type'] == 'shape' and e.get('shape') == 'rect' and (e.get('h') or 9) in (5, 6) and re.match(r'(c?t|top)', i): continue
        if e['type'] == 'icon' and i not in icons and '화살' not in (e.get('name') or ''): continue
        recolor(e)
        if e.get('shape') == 'card':
            hot = e.get('stroke') == AMB
            e.pop('look', None); e.pop('stroke', None); e.pop('sw', None); e.pop('ao', None); e.update(shape='rect', fill=PANEL, radius=0)
            if hot: e['fill'] = '#2A2723'
        elif e['type'] == 'shape' and e.get('shape') == 'round' and e.get('html'):       # 알약 → 납작한 칸
            f = e.get('fill') or ''; e.pop('stroke', None); e.pop('sw', None); e['radius'] = 0
            if f.startswith('rgba(236'): e['fill'] = PANEL2; e['color'] = INK
            elif f.startswith('rgba(232'): e['fill'] = 'rgba(232,164,92,0.16)'
        elif e['type'] == 'shape' and e.get('radius'): e['radius'] = min(e['radius'], 4)
        for k in ('idle', 'idleC', 'idleP', 'idleA', 'emph', 'emphAt', 'ao'): e.pop(k, None)
        e['anim'] = MOVE.get(e.get('anim'), e.get('anim'))
        if e.get('exitAnim'): e['exitAnim'] = 'fade'
        if e.get('delay'): e['delay'] = round(min(e['delay'] * 0.6, 0.8), 2)
        if (e.get('dur') or 0) > 1: e['dur'] = 1
        if e['anim'] in ('rise', 'fade'): e['dur'] = 0.6
        if e.get('html') and not keepcount: e['html'] = re.sub(r'<span data-count="[^"]*">([^<]*)</span>', r'\1', e['html'])
        o.append(e)
    return o
def sub_amb(o, i): e = find(o, i); e['html'] = e['html'].replace(AMB, HEAD)
def find(o, i): return next(e for e in o if e['id'] == i)
def put(o, i, **kw): find(o, i).update(kw)
def sub1(o, i, a, b): e = find(o, i); assert a in e['html'], (i, a, e['html']); e['html'] = e['html'].replace(a, b)
def page(n, s, body, title, tail, source=None, bg=None, **kw):
    s['els'] = nav(n, tail) + ([head(title)] if title else []) + body + ([src(source)] if source else [])
    s['finish'] = 'plain'; s['stagger'] = 0
    if bg: s['bg'] = bg
    else: s['bg'] = {'fill': '#17181A', 'off': True}
    s['tr'] = kw.pop('tr', 'fade'); s.update(kw)
def osrc(s): return txt(s, 'src').replace(' — ', ' · ')

# ───── 장마다
def p1(s):
    b = [T('kick', 128, 344, 900, 44, '소방안전관리자 실무교육', 30, SUB, 600, delay=0),
         T('t1', 124, 396, 1000, 300, '소방교육훈련과<br>소방계획서', 124, HEAD, 800, lh=1.18, ls=-0.035, anim='mask', delay=0.15, dur=1),
         R('cl', 128, 736, 860, 1, LINE2, delay=0.6, dur=0.8),
         T('fl', 128, 758, 900, 60, '계획하고, 훈련하고, 고친다', 38, HEAD, 700, delay=0.7)]
    for k, (a, v, x) in enumerate((('대상', '소방안전관리자', 128), ('시간', '60분', 440), ('교재', '소방안전관리자 2차교재 제2편 · 제3편', 620))):
        b += [T(f'ik{k}', x, 852, 280, 36, a, 24, DIM, 500, delay=0.85 + k * .08), T(f'iv{k}', x, 886, 620, 44, v, 28, INK, 600, delay=0.9 + k * .08)]
    s['els'] = b; s['finish'] = 'plain'
    s['bg'] = {k: v for k, v in s['bg'].items() if k != 'fx'}

def p2(s):
    o = port(s, drop=('pan', 'abl', 'q1', 'q2', 'q3', 'ab', 'h0', 'h1', 'pt', 'pv', 'pd'))
    q = [T('q1', 116, 190, 1080, 390, '우리 건물의 소방계획서,<br>마지막으로 펼쳐 본 날은<br>언제입니까?', 88, HEAD, 800, lh=1.34, ls=-0.03, anim='mask', delay=0.1, dur=1),
         R('vl', 1210, 210, 1, 660, LINE2, anim='fade'),
         T('pt', 1270, 218, 520, 44, '교재 제3편 · 작성원칙 ④', 28, DIM, 500, step=3, delay=0.1),
         T('pv', 1266, 268, 540, 130, '실행우선', 108, AMB, 800, lh=1.15, ls=-0.03, step=3, delay=0.2),
         T('pd', 1270, 410, 528, 84, '문서만으로는<br>완료됐다고 보기 어렵다', 28, SUB, 500, step=3, delay=0.3),
         R('h0', 1270, 540, 530, 1, LINE2, step=1), R('h1', 1270, 700, 530, 1, LINE2, step=2)]
    put(o, 'hk0', x=1270, y=556, fs=26); put(o, 'hv0', x=1424, y=556, fs=34); put(o, 'hk1', x=1270, y=716, color=DIM); put(o, 'hv1', x=1424, y=716, fs=34)
    put(o, 'ans', x=120, y=690, w=1040, h=180, fs=50, html='계획서는 써서 끝이 아니라,<br>훈련으로 돌려 봐야 완성됩니다.', color=HEAD, weight=700, anim='rise', valign='middle')
    page(2, s, q + o, None, '생각해 보기 · 30초', osrc(s))

def p3(s):
    X = [120, 232, 540, 988, 1212, 1632, 1800]; b = []
    lab = [('도입 4분', 24), ('1 · 11분', 32), ('2 · 16분', 32), ('3 · 8분', 32), ('4 · 15분', 32), ('정리 6분', 24)]
    fill = [MID, '#D6D2C9', '#D6D2C9', '#A9A59C', '#A9A59C', MID]
    for k in range(6):
        w = X[k + 1] - X[k] - 6; dark = k in (1, 2, 3, 4)
        b.append(R(f'g{k}', X[k], 352, w, 92, fill[k], html='' if k == 4 else f'<b>{lab[k][0]}</b>', fs=lab[k][1], color='#17181A' if dark else INK, delay=0.2 + k * .1, dur=0.5))
    pw = (1632 - 1212 - 6) * 5 // 15
    b += [R('g4p', 1626 - pw, 352, pw, 92, AMB, html='<b>실습 5분</b>', fs=26, color='#17181A', delay=0.75, dur=0.5), T('g4t', 1212, 352, 414 - pw, 92, '<b>4 · 15분</b>', 32, '#17181A', 700, align='center', valign='middle', anim='fade', delay=0.6)]
    for i, x, w, t in (('b2', 232, 750, '제2편 소방교육훈련 · 27분'), ('b3', 988, 638, '제3편 소방계획서 · 23분')):
        b += [T(i + 't', x, 262, w, 46, t, 32, HEAD, 700, delay=0.5), R(i + 'l', x, 322, w, 2, LINE2, delay=0.4), R(i + 'a', x, 322, 2, 18, LINE2, anim='fade', delay=0.5), R(i + 'c', x + w - 2, 322, 2, 18, LINE2, anim='fade', delay=0.5)]
    C = [('소방교육훈련의 개념', '정의 · 실시 근거<br>과태료 · 청라 화재 사례<br>7가지 원칙'), ('소방교육훈련의 실제', '계획(PDCA) → 무각본 훈련<br>평가 · 기록<br>합동훈련 · 드론 영상'),
         ('소방계획의 수립', '개념 · 책임 · 작성원칙<br>수립시기<br>4단계 절차'), ('소방계획서 작성', '소방안전관리계획<br>자위소방대 운영 · 피난계획<br>5분 실습 · 종이와 펜')]
    for k, (t, l) in enumerate(C):
        x = 120 + k * 426; q = 0.7 + k * .08
        b += [R(f'c{k}', x, 536, 402, 1, LINE2, delay=q), N(f'cn{k}', x, 558, 90, 100, str(k + 1), 92, SUB, delay=q + .05),
              T(f'ch{k}', x, 662, 402, 56, t, 38, HEAD, 700, ls=-0.02, delay=q + .1), T(f'cl{k}', x, 732, 402, 160, l, 29, SUB, 500, lh=1.7, delay=q + .15)]
    page(3, s, b, '60분을 네 구간으로 나눕니다', '오늘의 순서')

def chap(s, n, k, t, subt, items, eyebrow):
    b = [N('num', 116, 250, 260, 260, str(k), 260, AMB, delay=0.1, rd=0), T('of', 252, 420, 120, 64, '/ 4', 54, DIM, 400, font=NUM, delay=0.3, rd=0),
         T('eb', 350, 432, 700, 44, eyebrow, 30, INK, 600, delay=0.4),
         T('t1', 120, 524, 1000, 140, t, 108, HEAD, 800, lh=1.2, ls=-0.035, anim='mask', delay=0.5, dur=1), T('st', 126, 672, 760, 100, subt, 36, SUB, 500, lh=1.4, delay=0.8),
         R('il', 126, 826, 700, 1, LINE2, delay=0.95, dur=0.7)]
    for j, it in enumerate(items):
        x = 126 + j * 350
        b += [R(f'im{j}', x, 824, 64, 5, AMB if j == 0 else SUB, delay=1.0 + j * .1), T(f'ii{j}', x, 850, 330, 90, it, 32, HEAD, 700, lh=1.4, delay=1.05 + j * .1)]
    s['els'] = nav(n, '') + b; s['layout'] = 'free'; s['finish'] = 'plain'; s['title'] = t; s['stagger'] = 0
    for q in ('k', 'kicker', 'subtitle', 'deco'): s.pop(q, None)
    s['bg'] = {q: v for q, v in s['bg'].items() if q != 'fx'}

def p5(s):
    b = [T('sub', 122, 204, 1680, 46, txt(s, 'sub'), 30, SUB, 500, anim='fade', delay=0.2)]
    for k, (x, st, kk, v, u, t, g, l) in enumerate(((120, 1, '정기', '1', '회 이상', '매년 교육 · 훈련', '모든 급', '법 제37조 제1항 · 시행규칙 제36조 제1항'), (980, 2, '추가', '2', '회 범위', '소방본부장 · 소방서장이 요청할 때', '요청받은 곳', '화재예방에 필요하다고 인정할 때 · 시행규칙 제36조 제1항 단서'))):
        b += [R(f'l{k}', x, 290, 820, 1, LINE2, step=st), T(f'k{k}', x, 306, 200, 44, kk, 30, DIM, 700, step=st, delay=.1), N(f'v{k}', x, 352, 130, 190, v, 200, HEAD, step=st, delay=.15),
              T(f'u{k}', x + 112, 366, 200, 60, u, 40, HEAD, 700, step=st, delay=.2), T(f't{k}', x + 112, 426, 700, 56, t, 36, HEAD, 700, step=st, delay=.25), T(f'g{k}', x + 112, 480, 700, 44, g, 28, SUB, 500, step=st, delay=.3),
              T(f'd{k}', x, 548, 830, 40, l, 24, DIM, 500, step=st, delay=.35)]
    W = 1680; m = round(W * 30 / 730)                                                    # 2년 = 730일, 30일을 같은 비율로
    b += [T('ax', 120, 626, 500, 40, '훈련 · 교육을 한 날부터', 28, INK, 700, step=3),
          R('b30', 120, 800, m, 70, AMB, step=3, delay=.2), R('b30l', 120, 690, 2, 110, AMB, step=3, delay=.3, anim='fade'),
          N('v3', 142, 678, 110, 110, '30', 108, AMB, step=3, delay=.35), T('u3', 250, 682, 160, 46, '일 이내', 30, HEAD, 700, step=3, delay=.4),
          T('t3', 250, 728, 760, 50, '결과서 제출 <span style="font-weight:500;color:%s">· 특급 · 1급만</span>' % SUB, 34, HEAD, 700, step=3, delay=.45),
          T('d3', 120, 884, 760, 40, '법 제37조 제2항 · 시행령 제38조 · 시행규칙 제37조', 24, DIM, 500, step=3, delay=.5),
          R('b2y', 120 + m + 4, 800, W - m - 4, 70, '#55565A', step=4, dur=1.2), R('b2l', 1798, 690, 2, 110, LINE2, step=4, delay=.8, anim='fade'),
          N('v4', 1070, 678, 60, 110, '2', 108, HEAD, step=4, delay=.6), T('u4', 1122, 682, 160, 46, '년', 30, HEAD, 700, step=4, delay=.65),
          T('t4', 1122, 728, 676, 50, '결과 기록부 보관 <span style="font-weight:500;color:%s">· 모든 급(2 · 3급도)</span>' % SUB, 34, HEAD, 700, step=4, delay=.7),
          T('d4', 1070, 884, 730, 40, '시행규칙 제36조 제4항 · 별지 제28호서식', 24, DIM, 500, step=4, delay=.75)]
    page(5, s, b, '법이 정한 최소 기준', '실시 근거', osrc(s))

def p6(s):
    o = port(s, drop=('fnl', 'fld', 'frd')); 
    for i in ('flh', 'fls'): put(o, i, x=154)
    for i in ('frh', 'frs'): put(o, i, x=1012)
    put(o, 'frb2', fill=SUB); put(o, 'fnt', x=154, anim='rise')
    page(6, s, o, '안 하면 과태료, 늦게 내도 과태료입니다', '지키지 않으면', osrc(s))

def p7(s):
    o = port(s, drop=('on0', 'on1', 'on2'))
    for k in range(3):
        x = 120 + k * 568
        o.insert(next(i for i, e in enumerate(o) if e['id'] == f'ot{k}'), N(f'on{k}', x + 34, 340, 120, 110, str(k + 1), 104, HEAD))
        put(o, f'ow{k}', x=x + 34, w=490)
    put(o, 'cd', y=104, h=196, w=196, x=1604)
    page(7, s, o, None, '생각해 보기 · 10초', osrc(s))
    h = next(e for e in S0['c05q']['els'] if e['id'] == 'head')
    s['els'].append(T('head', h['x'], 122, 1680, 150, plain(h['html']), 48, HEAD, 800, lh=1.4, ls=-0.02, anim='mask', delay=.1))

def p8(s):
    o = port(s); sub1(o, 'stop', ' — 5분', ' 5분'); sub1(o, 'e3d', '— 이미', '이미')
    find(o, 'res').pop('stroke', None); put(o, 'rt', x=600, w=1200, align='center')
    page(8, s, o, '그날 방재실의 5분', '인천 사례 · 2024. 8. 청라 지하주차장', osrc(s))
def p9(s): page(9, s, port(s), '그날 새벽, 스프링클러 연동은 멈춰 있었습니다', '뉴스로 다시 보기', osrc(s))
def p10(s):
    o = port(s); sub1(o, 'bt1', '— 권장 순서', '권장 순서'); sub1(o, 'sub', ' — 재판 결과는 확인되지 않음', '. 재판 결과는 확인되지 않았습니다.')
    put(o, 'bt0', x=1034); put(o, 'nt', x=1034)
    page(10, s, o, '책임은 그날만이 아니라 평소까지 봅니다', '사고 뒤에 묻는 것', osrc(s).replace('제10조', '제10조').replace('· 제36조', '· 제36조 · 소방시설법 제12조 · 제56조'))
def p11(s):
    b = []; P = [(4, '현실성', '학습자 능력을 고려하지 않은<br>훈련은 비현실적', '야간에 혼자 있는<br>근무자에게 맞는 훈련'), (5, '실습', '실습으로 지식 습득,<br>목적을 생각하며 정확하게', '아는 것이 아니라<br>손이 움직이게'), (7, '관련성', '모든 내용은<br>실무와 현장에 접목', '우리 건물 수신기,<br>우리 건물 동선으로')]
    for k, (n, t, l, m) in enumerate(P):
        x = 120 + k * 580; st = k + 1; hot = k == 1
        b += [R(f'l{k}', x, 244, 520, 4 if hot else 1, AMB if hot else LINE2, step=st), N(f'pn{k}', x, 268, 130, 170, str(n), 170, AMB if hot else DIM, step=st, delay=.05), T(f'ph{k}', x + 112, 264, 408, 90, t, 66, HEAD, 800, step=st, delay=.1, ls=-0.03, lh=1.3),
              T(f'pd{k}', x + 112, 354, 420, 100, l, 30, SUB, 500, step=st, delay=.15, lh=1.5), T(f'pm{k}', x, 482, 520, 120, m, 38, HEAD, 700, step=st, delay=.25, lh=1.45, ls=-0.02)]
    b += [R('ol', 120, 654, 1680, 1, LINE2), T('oh', 120, 670, 1680, 44, txt(s, 'oh').replace(' — ', ' · '), 27, DIM, 500)]
    for k in range(4):
        x = 120 + k * 426; h = plain(txt(s, f'qh{k}')).split(None, 1)
        b += [N(f'qn{k}', x, 730, 50, 60, re.sub(r'<[^>]+>', '', h[0]).replace('&nbsp;', ''), 58, DIM), T(f'qh{k}', x + 44, 728, 350, 56, re.sub(r'<[^>]+>|&nbsp;', '', h[1]).strip(), 35, HEAD, 700, valign='middle'), T(f'qd{k}', x + 44, 792, 370, 130, txt(s, f'qd{k}'), 27, SUB, 500, lh=1.5)]
    page(11, s, b, '좋은 훈련의 7가지 원칙', '실시원칙', osrc(s))
def p12(s): page(12, s, port(s), '훈련은 한 번으로 끝나지 않고 매년 돕니다', '계획', osrc(s))
def p13(s):
    o = port(s, drop=('b1l',))
    for i in ('mo10', 'mo11'): put(o, i, fill=AMB)
    put(o, 'n5', color=INK); sub_amb(o, 'd5')
    for i, st, x in (('b1n', 1, 150), ('n2', 2, 150), ('n3', 3, 576), ('n4', 4, 1002), ('n5', 5, 1428)): put(o, i, font=NUM, fs=40, weight=400, x=x, html=find(o, i)['html'].lstrip('0'), color=DIM)
    put(o, 'b1t', x=150); put(o, 'b1n', y=352); put(o, 'b1t', y=398)
    page(13, s, o, '11~12월에 다음 해 계획을 세웁니다', '계획 수립', osrc(s))
def p14(s):
    o = port(s); sub1(o, 'rt2', ' — 23분', ' · 23분')
    for k in range(4): put(o, f'ra{k}', x=156); put(o, f'rt{k}', x=470)
    page(14, s, o, '50분 소화기 교육 계획서 예시', '계획서 예시', osrc(s))
def p15(s):
    b = []
    for k in range(4):
        x = 120 + k * 426; st = k + 1; j = k + 1
        b += [R(f'l{j}', x, 250, 402, 1, LINE2, step=st), T(f'kk{j}', x, 270, 400, 42, '바꿀 것', 27, DIM, 500, step=st, delay=.05), T(f'k{j}', x, 312, 410, 110, txt(s, f'k{j}'), 78, AMB if k == 1 else HEAD, 800, step=st, delay=.1, ls=-0.03, lh=1.3),
              T(f't{j}', x, 470, 400, 60, txt(s, f't{j}'), 42, HEAD, 700, step=st, delay=.2, ls=-0.02), T(f'd{j}', x, 536, 400, 100, txt(s, f'd{j}'), 31, SUB, 500, step=st, delay=.25, lh=1.5),
              R(f'eb{j}', x, 700, 402, 190, PANEL, step=st, anim='fade', delay=.3), T(f'ek{j}', x + 28, 716, 200, 40, '예', 26, DIM, 500, step=st, delay=.35), T(f'e{j}', x + 28, 760, 360, 110, txt(s, f'e{j}'), 33, HEAD, 700, step=st, delay=.35, lh=1.45)]
    page(15, s, b, '무엇을 바꾸고 싶은가에 따라 방법이 다릅니다', '교수기법', osrc(s))
def p16(s):
    o = port(s, drop=('at', 'bt')); put(o, 'ak', x=156); put(o, 'ah', x=156); put(o, 'bk', x=940); put(o, 'bh', x=940)
    for e in o:                                                    # 준비물은 색을 빼고, 진행 순서만 호박색
        if e['id'] in ('bk1', 'bk2'): e['color'] = DIM
    sub1(o, 'ak', ' — ', ' · '); sub1(o, 'bk', ' — ', ' · ')
    page(16, s, o, '각본은 훈련자에게 없고, 진행팀에게만 있습니다', '무각본 소방훈련', osrc(s))

def p17(s):
    G = 912; H = 67; b = [R('gnd', 120, G, 1680, 2, LINE2, anim='wipe', delay=.2, dur=.9)]
    F = [['발견 · 신고 · 전파', '초기소화', '대피유도', '지휘통제 · 지원요청', '방호조치', '응급환자', '사후복구'], ['발견 · 신고 · 전파', '초기소화', '대피유도', '지휘통제', '방호조치', '응급환자'], ['발견 · 신고 · 전파', '초기소화', '대피유도']]
    H2 = [('Ⅰ', '특급 · 1급<br>대규모 산업시설'), ('Ⅱ', '1급<br>편성대원 50인 이상'), ('Ⅲ', '2급 · 3급<br>편성대원 50인 미만')]
    for k in range(3):
        x = 120 + k * 580; w = 520; st = k + 1; n = len(F[k]); top = G - n * H; hot = k == 2
        for j, f in enumerate(F[k]):                                       # 1층부터 쌓인다: 아래 세 층은 모든 건물에 공통
            y = G - (j + 1) * H; base = j < 3
            b.append(R(f'f{k}{j}', x, y, w, H - 4, (AMB if hot else '#6A6B6E') if base else '#3A3B3E', html=f'<b>{f}</b>', fs=28, color='#17181A' if hot else HEAD, step=st, anim='rise', delay=.05 * j, dur=.45))
        b += [T(f'k{k}', x, top - 192, 330, 84, f'<span style="font-size:36px;font-weight:600">Type </span>{H2[k][0]}', 68, HEAD, 800, step=st, delay=.35, lh=1.2),
              N(f'n{k}', x + 330, top - 196, w - 330 - 74, 96, str(n), 96, HEAD, step=st, align='right', delay=.4), T(f'nu{k}', x + w - 66, top - 148, 80, 44, '분야', 28, HEAD, 700, step=st, delay=.4),
              T(f't{k}', x, top - 100, w, 92, H2[k][1], 31, SUB, 500, step=st, delay=.45, lh=1.4)]
    page(17, s, b, '건물이 커질수록 훈련할 분야가 쌓입니다', '대상물별 시나리오', osrc(s) + ' · 아래 세 층은 모든 Type 공통')

def p18(s): page(18, s, port(s), '메시지 한 장마다 기대하는 행동이 있습니다', '상황메시지 흐름 · Type Ⅰ 예시', osrc(s))
def p19(s):
    o = port(s, drop=('ci2', 'cb0', 'cb1', 'cb2', 'cb3', 'cb4', 'cb5')); put(o, 'tt', x=656); put(o, 'td', x=656, w=640)
    for k in range(6): put(o, f'ct{k}', y=530, fs=34); put(o, f'cd{k}', y=592, lh=1.75, h=224)
    sub1(o, 'k1t', ' — ', ' · '); sub1(o, 'k2t', ' — ', ' · ')
    page(19, s, o, '자위소방대, 누가 무엇을 하는가', '자위소방대 반별 임무', osrc(s))
def p20(s):
    o = port(s); sub1(o, 'sub', '반드시 지정 — 객관적 평가', '반드시 지정(객관적 평가)')
    page(20, s, o, '평가는 숫자로, 기록은 네 가지로 남깁니다', '평가 · 개선', osrc(s))

def p21(s):
    b = [T('sub', 122, 204, 1680, 46, '특급 · 1급은 소방본부장 · 소방서장이 소방기관과 합동훈련을 하게 할 수 있습니다', 30, SUB, 500, anim='fade', delay=.2)]
    P = [('발견 · 전파', '육성 전파<br>119 신고<br>비상벨 · 비상방송', '비상연락팀', 'fsm3-hap-1.jpg'), ('자체진화', '보유 소화기와<br>옥내소화전으로 진화', '초기소화팀', 'fsm3-hap-2.jpg'), ('인명대피 · 구호', '비상구 개방 → 건물 밖<br>부상자 부축 · 응급조치<br>구급차 대기', '피난유도팀 · 응급구조팀', 'fsm3-hap-3.jpg'),
         ('차단 · 반출 · 유도', '전기 · 가스 차단<br>중요서류 반출<br>깃발 · 수신호로 소방차 유도', '방호안전팀 · 관할소방서', 'fsm3-hap-4.jpg'), ('소방활동 · 강평', '소방대 진압 · 이송 · 구조<br>집합 및 강평', '관할소방서', 'fsm3-hap-5.jpg')]
    for k, (t, l, w, im) in enumerate(P):
        x = 120 + k * 340; st = k + 1
        b += [IMG(f'p{k}', x, 276, 320, 250, 'media/' + im, step=st, rd=0), N(f'n{k}', x, 546, 50, 60, str(k + 1), 56, DIM, step=st, delay=.1), T(f't{k}', x + 40, 546, 290, 52, t, 34, HEAD, 700, step=st, delay=.15, ls=-0.02, valign='middle'),
              T(f'd{k}', x, 612, 326, 130, l, 27, SUB, 500, step=st, delay=.2, lh=1.5), T(f'w{k}', x, 752, 326, 40, w, 25, INK, 700, step=st, delay=.25)]
    b += [R('bz', 120, 818, 1680, 100, PANEL, anim='fade', delay=.3), R('bzl', 120, 818, 5, 100, AMB, anim='fade', delay=.35),
          T('bzt', 156, 818, 330, 100, '불시 소방훈련', 34, AMB, 700, valign='middle', delay=.4), T('bzd', 470, 818, 1310, 100, '병원 · 학교 · 노유자 시설 등은 소방서가 불시에 훈련할 수 있습니다. 계획서는 10일 전까지 통지됩니다.', 29, INK, 500, valign='middle', delay=.45)]
    page(21, s, b, '소방서와 함께하는 합동훈련 다섯 단계', '합동소방훈련', '출처 · 교재 p.50~52 · 화재예방법 제37조 제4항, 시행령 제39조, 시행규칙 제36조 · 제38조 | 사진 · 2024 계양구 긴급구조종합훈련')

def p22(s):
    o = port(s); page(22, s, o, '위에서 보면 훈련의 흐름이 한눈에 보입니다', '하늘에서 본 훈련 · 58초', '영상 · 2024 계양구 긴급구조종합훈련 드론 촬영, 영상 출처 119특수대응단 | 훈련 기획 및 영상 제작 김태의')

def p23(s):
    b = [T('sub', 122, 204, 1680, 46, '교재가 정한 훈련 기록: 참석자 명단 및 활동기록(사진 · 영상 등)', 30, SUB, 500, anim='fade', delay=.2),
         IMG('ph', 120, 280, 800, 500, 'media/fsm3-gang.jpg', delay=.2), T('phc', 120, 792, 800, 38, '2024 계양구 긴급구조종합훈련 강평 장면 · 드론 촬영', 24, DIM, 500, delay=.35)]
    P = [('평가관이 놓친 장면까지', '한 자리에서는 안 보이는 대피 동선과 병목,<br>집결까지 걸린 시간을 돌려 본다'), ('말 대신 화면으로', '잘된 점 · 미흡한 점을 장면으로 짚고,<br>개선사항은 다음 해 계획에'), ('결과 기록부에 첨부', '결과 기록부는 2년 보관, 사진 · 영상은<br>활동기록으로')]
    for k, (t, l) in enumerate(P):
        y = 280 + k * 180; st = k + 1
        b += [R(f'l{k}', 976, y, 824, 1, LINE2, step=st), N(f'n{k}', 976, y + 22, 60, 80, str(k + 1), 76, DIM, step=st, delay=.1), T(f't{k}', 1050, y + 18, 750, 56, t, 40, HEAD, 700, step=st, delay=.15, ls=-0.02), T(f'd{k}', 1050, y + 76, 750, 90, l, 29, SUB, 500, step=st, delay=.2, lh=1.45)]
    b += [R('c4', 120, 844, 1680, 88, PANEL, step=4, anim='fade'), R('c4l', 120, 844, 5, 88, AMB, step=4, anim='fade'), T('t4', 156, 844, 300, 88, '찍기 전에 확인', 34, AMB, 700, step=4, valign='middle', delay=.1),
          T('d4', 440, 844, 1350, 88, '드론은 비행 가능 구역 · 승인 확인, 얼굴 등 개인정보 노출 주의. 스마트폰 · 고정 카메라도 충분합니다.', 28, INK, 500, step=4, valign='middle', delay=.15)]
    page(23, s, b, '우리 건물 훈련도 영상으로 남겨 봅니다', '우리 건물에 응용', osrc(s))

def p25(s):
    A = 520; b = [R('ax1', 120, A, 780, 6, SUB, delay=.2, dur=.7), R('ax2', 906, A, 894, 6, MID, delay=.7, dur=.7), R('fire', 896, 300, 10, 226, WARN, anim='fade', delay=.6), T('ft', 800, 250, 202, 44, '화재 발생', 30, WARN, 700, align='center', delay=.65),
         T('k0', 120, 300, 700, 44, '불이 나기 전', 30, DIM, 700, delay=.3), T('v0', 120, 342, 740, 90, '예방 · 대비', 66, HEAD, 800, delay=.35, ls=-0.02), T('d0', 120, 436, 760, 60, '화재로 인한 재난 발생을 사전에 막고 준비', 33, SUB, 500, delay=.4),
         T('k1', 960, 300, 700, 44, '불이 났을 때', 30, DIM, 700, delay=.75), T('v1', 960, 342, 800, 90, '대응 · 복구', 66, HEAD, 800, delay=.8, ls=-0.02), T('d1', 960, 436, 820, 60, '신속하고 효율적으로 대응하고 복구', 33, SUB, 500, delay=.85),
         T('pk', 120, 566, 700, 44, '이 선 전체를 덮는 것이 소방계획', 30, DIM, 700, delay=1)]
    for k, (t, x, w) in enumerate((('작성', 120, 260), ('운영', 384, 512), ('유지 · 관리', 906, 894))):
        b.append(R(f'p{k}', x, 622, w, 92, AMB if k == 0 else 'rgba(232,164,92,0.28)', html=f'<b>{t}</b>', fs=36, color='#17181A' if k == 0 else HEAD, delay=1.05 + k * .12, dur=.5))
    b = [e for e in b if e['id'] not in ('p0', 'p1', 'p2')] + [R('pl', 120, 622, 1680, 92, AMB, html='<b>작성하고, 운영하고, 유지 · 관리하는 계획</b>', fs=40, color='#17181A', delay=1.05, dur=.9)]
    b += [T('gk', 120, 776, 420, 50, '소방계획의 목적', 32, DIM, 700, delay=1.3), T('gv', 460, 762, 1340, 76, '인명 · 재산 피해 최소화', 50, HEAD, 800, delay=1.35, ls=-0.02), T('gn', 460, 842, 1340, 50, '한 번 쓰고 덮어 두는 문서가 아닙니다', 32, SUB, 500, delay=1.4)]
    page(25, s, b, '소방계획은 서식이 아니라 위험관리 계획입니다', '소방계획의 개념', osrc(s))

def p26(s):
    b = []; P = [('최종', '대표 · 소유자', '소방계획을 수립 · 실행하는<br>최종적 책임과 권한'), ('관리', '관리책임자', '수립 · 실행을 위한<br>관리적 책임과 권한'), ('실무', '안전관리자', '수립 · 실행에 대한<br>실무적 책임과 권한'), ('실천', '근무 · 거주자', '수립 · 실행에 참여하고<br>실천하는 책임과 권한')]
    for k, (a, t, l) in enumerate(P):
        x = 120 + k * 426; hot = k == 2; q = .2 + k * .12
        b += [R(f'l{k}', x, 256, 402, 4 if hot else 1, AMB if hot else LINE2, delay=q), T(f'a{k}', x, 282, 402, 100, a, 80, AMB if hot else HEAD, 800, delay=q + .05, ls=-0.03, lh=1.2), T(f't{k}', x, 394, 402, 60, t, 40, HEAD, 700, delay=q + .1), T(f'd{k}', x, 460, 402, 100, l, 30, SUB, 500, delay=q + .15, lh=1.5)]
    # 결재란: 실제 서식처럼 머리 칸 + 빈 칸
    b += [T('bt', 120, 660, 620, 120, '계획서 표지의 결재란,<br>세 칸을 반드시 거칩니다', 42, HEAD, 700, delay=.8, lh=1.4, ls=-0.02), T('bs', 120, 786, 620, 46, '작성 · 검토 · 승인 3단계 절차', 30, SUB, 500, delay=.85), R('bf', 860, 640, 940, 260, '#ECE9E2', anim='fade', delay=.9)]
    for k, t in enumerate(('작성', '검토', '승인')):
        x = 864 + k * 312
        b += [R(f'h{k}', x, 644, 308, 66, '#CFCBC1', html=f'<b>{t}</b>', fs=32, color='#17181A', anim='fade', delay=.95 + k * .1), R(f'c{k}', x, 714, 308, 182, '#F7F5F0', anim='fade', delay=.95 + k * .1)]
    page(26, s, b, '계획의 주인은 한 사람이 아닙니다', '책임과 권한', osrc(s))

def p27(s):
    b = []; P = [('실현가능한 계획', '핵심은 위험관리.<br>위험요인 관리는 반드시<br>실현 가능하게', '우리 인원으로<br>정말 할 수 있는가?'), ('관계인의 참여', '세 부류 전원이<br>참여한다', '소유자 · 점유자 · 관리자<br>근무자 · 거주자<br>방문자'), ('계획수립의 구조화', '3단계 절차를<br>거친다', '작성<br>검토<br>승인'), ('실행우선', '문서만으로는<br>완료가 아니다', '교육훈련 · 평가로<br>이행해야 완성')]
    for k, (t, l, q) in enumerate(P):
        x = 120 + k * 426; hot = k == 3; st = k + 1
        b += [R(f'l{k}', x, 256, 402, 4 if hot else 1, AMB if hot else LINE2, step=st), N(f'n{k}', x, 282, 200, 150, str(k + 1), 150, AMB if hot else DIM, step=st, delay=.05), T(f't{k}', x, 446, 402, 60, t, 42, HEAD, 800, step=st, delay=.1, ls=-0.02), T(f'd{k}', x, 516, 402, 150, l, 31, SUB, 500, step=st, delay=.15, lh=1.5),
              R(f'q{k}', x, 690, 402, 200, 'rgba(232,164,92,0.16)' if hot else PANEL, step=st, anim='fade', delay=.2), T(f'qt{k}', x + 28, 690, 360, 200, q, 31, HEAD, 700, step=st, delay=.25, lh=1.55, valign='middle')]
    page(27, s, b, '좋은 소방계획의 네 가지 원칙', '작성원칙', osrc(s))

def p28(s):
    o = port(s)
    for i in ('e1', 'e2', 'e3'): e = find(o, i); e.pop('stroke', None); e.pop('sw', None); e['fill'] = PANEL2; e['radius'] = 0
    put(o, 'nwt', x=156); put(o, 'nwd', x=600)
    page(28, s, o, '12월 31일까지 작성하고 시행합니다', '수립시기', osrc(s))

def p29(s):
    b = []; P = [('사전기획', ('작성준비', '요구사항 검토', '작성계획 수립'), '임시조직 · 위원회로<br>법적 요구사항과 의견을 모은다'), ('위험환경 분석', ('위험환경 식별', '분석 · 평가', '위험경감대책 수립'), '물리적 · 인적 위험요인을<br>찾아 대책을 세운다'), ('설계 · 개발', ('목표 · 전략 수립', '실행계획 설계', '실행계획 개발'), '목표와 전략을 정하고<br>세부 실행계획을 만든다'), ('시행 · 유지관리', ('검토 · 최종 승인', '이행', '지속적 개선'), '승인받고 이행하며<br>계속 고친다')]
    for k, (t, L, l) in enumerate(P):
        x = 120 + k * 420; y = 400 - k * 56; hot = k == 1; st = k + 1
        b += [R(f'c{k}', x, y, 420, 912 - y, ('#33302B' if hot else ['#212225', '', '#292A2D', '#313235'][k]), step=st, anim='rise'), R(f'e{k}', x, y, 420, 5, AMB if hot else SUB, step=st, delay=.15),
              N(f'n{k}', x + 28, y + 26, 80, 90, str(k + 1), 88, AMB if hot else HEAD, step=st, delay=.2), T(f't{k}', x + 88, y + 34, 330, 70, t, 38, HEAD, 800, step=st, delay=.2, valign='middle', ls=-0.03),
              T(f'p{k}', x + 28, y + 130, 370, 190, '<br>'.join(L), 31, INK, 700, step=st, delay=.25, lh=1.8), T(f'd{k}', x + 28, y + 322, 380, 100, l, 27, SUB, 500, step=st, delay=.3, lh=1.5)]
    page(29, s, b, '소방계획은 네 단계로 만듭니다', '수립절차', osrc(s).replace('주황 = 잠시 뒤 실습할 단계', '주황은 잠시 뒤 실습할 단계'))

def p30(s):
    o = port(s); W = {1: 634, 2: 1202, 3: 1770, 4: 634, 5: 1770}
    for k in W: put(o, f'cc{k}', x=W[k] - 110, align='right')
    page(30, s, o, '계획서에 들어갈 15가지를 다섯 묶음으로 봅니다', '주요내용 15가지', osrc(s))

def p31(s):
    b = [T('sub', 122, 204, 1680, 46, txt(s, 'sub'), 30, SUB, 500, anim='fade', delay=.2)]
    P = [('제1절', '소방안전관리계획', 15, '서식 1.1 ~ 1.15', ('일반 · 세부현황 · 소방시설', '선임현황 · 대리자', '자체점검 · 업무수행', '훈련 · 교육 · 화기취급감독', '피해 복구')), ('제2절', '자위소방대 운영계획', 14, '서식 2.1 ~ 2.14', ('편성 Type 선택', '조직도 · 임무', '개별임무카드', '비상연락 · 팀별 절차', '초기대응체계')), ('제3절', '피난계획', 8, '서식 3.1 ~ 3.8', ('피난시설 · 피난인원', '피난경로 · 집결지', '피난약자 현황', '유형별 피난방법', '보조자 연락망'))]
    for k, (a, t, n, r, L) in enumerate(P):
        x = 120 + k * 580; st = k + 1
        b += [R(f'l{k}', x, 280, 520, 1, LINE2, step=st), T(f'a{k}', x, 294, 520, 42, a, 28, DIM, 700, step=st, delay=.05), T(f't{k}', x, 332, 520, 60, t, 42, HEAD, 800, step=st, delay=.1, ls=-0.02), T(f'p{k}', x, 404, 520, 270, '<br>'.join(L), 30, SUB, 500, step=st, delay=.15, lh=1.72),
              N(f'n{k}', x, 736, 170, 170, str(n), 170, AMB if k == 0 else HEAD, step=st, delay=.2), T(f'u{k}', x + (150 if n > 9 else 86), 846, 60, 46, '종', 32, HEAD, 700, step=st, delay=.25), T(f'r{k}', x + 210, 690, 310, 40, r, 26, DIM, 500, step=st, delay=.25, align='right')]
        for j in range(n): b.append(R(f's{k}{j}', x + 210 + (j * 7) % 5, 902 - j * 11, 306, 7, AMB if k == 0 else SUB, step=st, delay=round(.25 + j * .03, 2), dur=.3))      # 서식 한 장 = 줄 하나
    page(31, s, b, '소방계획서 예시는 세 절, 서식 37종입니다', '작성 예시의 구성', osrc(s))

def p32(s): page(32, s, port(s), '실무에서 놓치기 쉬운 기준', '제1절 소방안전관리계획', osrc(s))
def p33(s):
    o = port(s, drop=('at', 'bt')); sub1(o, 'bb', ' — ', ', '); sub1(o, 'e2k', ' — ', ' · ')
    page(33, s, o, '상시근무 50명이 기준선입니다', '제2절 자위소방대 운영계획', osrc(s))
def p34(s): page(34, s, port(s, drop=('kt2', 'kt3', 'kt4', 'kt5')), '피난계획의 중심은 피난약자입니다', '제3절 피난계획', osrc(s))
def p35(s):
    o = port(s); sub1(o, 'sub', '적으십시오 — 서식 1.2.2 · 3.4를 우리 건물 기준으로', '적습니다. 서식 1.2.2 · 3.4를 우리 건물 기준으로')
    for k in range(1, 5): put(o, f'cb{k}', fill=INK)
    put(o, 'rk', color=HEAD)
    for k in range(3): put(o, f'rm{k}', color=HEAD)
    page(35, s, o, '우리 건물로 한 칸씩 채워 봅니다', '실습 · 5분', osrc(s))

def p36(s):
    b = [T('hd', 120, 122, 1680, 130, '계획하고, 훈련하고, 고친다', 84, HEAD, 800, ls=-0.03, anim='mask', delay=.1, dur=1, lh=1.25)]
    P = [('연 1회 이상', '교육 · 훈련', '특급 · 1급은 30일 이내 결과 제출'), ('해마다 한 바퀴', '계획 → 실행 → 평가 → 개선', '평가 결과가 다음 해 계획으로'), ('12. 31.', '소방계획서', '매년 이날까지 작성 · 시행'), ('실행우선', '문서만으로는 미완성', '교육훈련 · 평가로 이행해야 완성')]
    for k, (a, t, l) in enumerate(P):
        y = 290 + k * 122; q = .3 + k * .14
        b += [R(f'l{k}', 120, y, 1680, 1, LINE2, delay=q, dur=.7), T(f'a{k}', 120, y, 520, 122, a, 58, HEAD, 800, valign='middle', delay=q + .05, ls=-0.03), T(f't{k}', 640, y, 560, 122, t, 36, HEAD, 700, valign='middle', delay=q + .1), T(f'd{k}', 1200, y, 600, 122, l, 32, SUB, 500, valign='middle', delay=q + .15)]
    b += [R('k', 120, 806, 1680, 120, AMB, anim='wipe', delay=1, dur=.8), T('kt', 160, 806, 1600, 120, '오늘 적은 화재취약장소 세 곳을 다음 훈련 시나리오의 화재장소로 써 보십시오', 40, '#17181A', 700, valign='middle', delay=1.2)]
    page(36, s, b, None, '핵심 정리')

def p37(s):
    b = [T('k', 122, 350, 500, 50, '질의응답', 34, SUB, 600), T('t1', 120, 410, 1000, 260, '계획은 문서로,<br>대응은 몸으로', 96, HEAD, 800, lh=1.3, ls=-0.03, anim='mask', delay=.15, dur=1), R('b0', 124, 706, 96, 4, AMB, delay=.6), T('th', 120, 734, 800, 60, '감사합니다', 40, INK, 600, delay=.7)]
    s['els'] = b; s['finish'] = 'plain'; s['bg'] = {k: v for k, v in s['bg'].items() if k != 'fx'}

S0 = copy.deepcopy(S)
L = d['slides']
for n, s in enumerate(L, 1):
    if n == 4: chap(s, 4, 1, '소방교육훈련', '왜, 무엇을, 어떻게 가르치고 훈련하는가', ['1 훈련의 개념', '2 훈련의 실제'], '제2편 · 27분')
    elif n == 24: chap(s, 24, 3, '소방계획서', '우리 건물의 위험을 관리하는 한 권의 계획', ['3 계획의 수립', '4 계획서 작성'], '제3편 · 23분')
    else: globals()[f'p{n}'](s)
# 휴대폰 세로 읽기: 새로 짠 장은 칸마다(놓은 순서대로) 읽는다. 그림 구실만 하는 숫자 · 막대 글은 뺀다
SKIP = {3: ('g',), 17: ('n0', 'n1', 'n2', 'nu'), 25: ('pk',), 31: ('n0', 'n1', 'n2', 'u')}
for n in (1, 3, 5, 11, 15, 17, 19, 21, 23, 25, 26, 27, 29, 31, 36):
    if n == 17: L[16]['els'].sort(key=lambda e: 9 if e['id'] == 'src' else (int(e['id'][1]) + 1 + (.5 if e['id'][0] == 'f' else 0) if re.match(r'[ft]\d|k\d', e['id']) else 0))
    for k, e in enumerate(L[n - 1]['els']):
        if e['id'].startswith(('nl', 'nu')) and n != 17 or re.match(r'n\dm$', e['id']): continue
        e['rk'] = 0 if e['id'] in ('head', 'ntail', 'sub') else k + 1
        if e['id'].startswith(SKIP.get(n, ('~',))) and e['id'] not in ('nl',): e['rd'] = 0
for i in ('ntail',):
    for s in L[3:]: 
        for e in s['els']:
            if e['id'] == i and not e['html']: e['rd'] = 0
exec(open('tools/fsm-deck/v3_notes.py', encoding='utf-8').read())
d.update(id=NEW, title='소방교육훈련과 소방계획서 V3', accent=AMB, finish='mix', bg=BGI, transition='fade', stagger=60, fonts=['Bebas Neue'])
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
d['created'] = d['modified'] = now
open(D + NEW + '.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('ok', len(L), [max([e.get('step') or 0 for e in s['els']] + [0]) for s in L])
