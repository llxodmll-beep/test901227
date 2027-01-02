# -*- coding: utf-8 -*-
"""「실기평가표 해설 (지휘대장)」 교안 만들기 — 화면 틀.  python3 deck.py <선착대장 교안 JSON> <나올 JSON>
내용(장 · 노트)은 deck_body.py 에 있다. 영상 = media/command-v-<컷>-a.mp4, 작은 그림 = media/command-s-<이름>-a.webp(crops.py)."""
import json, sys, os, copy, re, math
H_ = os.path.dirname(os.path.abspath(__file__))
BG, INK, SUB, MUTE, OR, ORL, RED, TEAL, BLUE, PAN = '#0B1121', '#FFFFFF', '#D3DCEC', '#AEBAD0', '#F0863A', '#FFB98A', '#E5484D', '#2EC4BE', '#5EA0FF', '#131C33'
FD = {s.get('id'): s for s in json.load(open(sys.argv[1]))['slides']}
VER = {'now': 'j', 'nowd2': 'l', 's-na1l': 'b', 's-na2l': 'b', 's-na3l': 'b', 'go': 'c', 's-convoy': 'c', 's-smoke': 'b', 'rit': 'b', 'atk': 'c', 'crit': 'c', 'col': 'c', 'chk': 'b', 'def': 'b', 'orb': 'b', 'area': 'b', 'cho': 'b', 'mtg': 'b', 's-rit': 'b', 's-ladder': 'b', 's-line': 'b', 's-window': 'b', 's-inteam': 'b', 's-cmd': 'b', 's-tank': 'c', 's-report': 'b', 's-board': 'b', 's-staging': 'b', 's-ready': 'b', 's-roof': 'b', 's-order': 'b', 's-leave': 'b', 's-fall': 'b', 's-out': 'b', 'wan': 'c', 's-check': 'b', 'hand': 'b', 's-meet': 'b', 's-entry': 'b'}      # 컷 이름 → 판(기본 a)
n_ = [0]; SL = []; CUR = ['']
def _id(p): n_[0] += 1; return '%s%04d' % (p, n_[0])
def nl(s, fs, w):      # 이 글이 몇 줄이 되는가
    s = re.sub('<[^>]+>', '', s); return max(1, -(-int(sum(.25 if c in ' ·,.()' else .86 if ord(c) > 255 else .52 for c in s) * fs * 1.04) // int(w)))
def T(x, y, w, h, html, fs=30, color=INK, weight=700, align='left', **k):
    return dict(dict(id=_id('t'), type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=1.32, ls=-.02, anim='fade'), **k)
def S(x, y, w, h, fill, html='', fs=30, color=INK, radius=0, **k):
    return dict(dict(id=_id('s'), type='shape', x=x, y=y, w=w, h=h, shape='round' if radius else 'rect', fill=fill, html=html, fs=fs, color=color, radius=radius, weight=700, align='center', anim='fade', lh=1.25), **k)
def I(x, y, w, h, src, **k):
    return dict(dict(id=_id('i'), type='image', x=x, y=y, w=w, h=h, src='media/' + src, fit='cover', px=50, py=50, zoom=1, mask='none', radius=0, anim='none'), **k)
def crop(n): return 'command-s-%s-%s.webp' % (n, VER.get('s-' + n, 'a'))
def still(c, a='e'): return 'command-v-%s-%s-%s.webp' % (c, a, VER.get(c, 'a'))
def vid(x, y, w, h, c, px=50, **k): return I(x, y, w, h, still(c, 'p'), vsrc='media/command-v-%s-%s.mp4' % (c, VER.get(c, 'a')), loop=False, px=px, **k)
def slide(sid, els, notes, time='', section='', tr='fade', **k):
    section = CUR[0] or section
    if sid in ('ex-size', 'practice', 'flow'):      # 휴대폰 세로 읽기: 쓴 차례대로
        for n, e in enumerate(e for e in els if e and e.get('html')): e['rk'] = round(n * .01, 2)
    SL.append(dict(dict(id=sid, layout='free', bare=True, bg=dict(fill=BG, off=True), section=section, tr=tr, time=time, els=[e for e in els if e], notes=notes.strip()), **k))
def back(src, dim=.80, **k):      # 전면 그림 + 어두운 면
    return [I(0, 0, 1920, 1080, src, kb='zoom-in', kbSpeed=.5, kbAmt=.3, **k), S(0, 0, 1920, 1080, 'rgba(9,14,29,%s)' % dim, anim='none')]
def head(kicker, title, right='', w=1500):
    return [T(96, 48, 1100, 46, kicker, 30, OR, 700), T(96, 96, w, 78, title, 54, INK, 800, lh=1.2, anim='rise'), S(96, 184, 72, 6, '#D2591B', anim='wipe')] + ([T(1224, 62, 600, 60, right, 32, SUB, 700, 'right')] if right else [])
def band(html, step, x=96, w=1728, y=918, h=82, fs=36):
    return [S(x, y, w, h, 'rgba(240,134,58,.16)', radius=10, stroke='rgba(240,134,58,.55)', sw=1.5, step=step, anim='wipe'), T(x + 28, y, 100, h, '핵심', 32, OR, 800, step=step, va='middle', lh=h / 32), T(x + 136, y, w - 160, h, html, fs, INK, 700, step=step, delay=.15, lh=h / fs)]
def src(t, x=96, w=1728): return [T(x, 1024, w, 34, '출처: ' + t, 24, MUTE, 500, ls=-.03)]
def B(s): return '<b style="color:%s">%s</b>' % (OR, s)
def pts(p, star=0): return ('<b style="color:%s">★ 주요행동지표</b>&nbsp;&nbsp;' % OR if star else '') + '배점 <b style="color:#fff;font-size:44px">%d</b>점' % p

# ---------- 해설 장의 줄 ----------
def tile(x, y, w, h, img, text, step, dl=0, hot=0, fs=30, sub=''):
    """그림이 있으면 그림 위 이름표, 없으면 글 칸"""
    ed = OR if hot else 'rgba(255,255,255,.22)'
    if img:
        bh = 56 if '<br>' not in text else 88
        return [I(x, y, w, h, crop(img), mask='round', radius=10, step=step, delay=dl, anim='zoom', dur=.5), S(x, y + h - bh, w, bh, 'rgba(9,14,29,.88)', text, fs, radius=10, step=step, delay=dl + .1), S(x, y, w, h, 'rgba(0,0,0,0)', radius=10, stroke=ed, sw=3 if hot else 1.5, step=step, delay=dl, rd=0)]
    return [S(x, y, w, h, 'rgba(240,134,58,.24)' if hot else PAN, text, fs, radius=10, stroke=ed, sw=2.5 if hot else 1.5, step=step, delay=dl, anim='rise')]
def flow(items, arrow=1, hot=(), fs=30, wt=None):
    def f(x, y, w, h, st):
        n = len(items); g = 46 if arrow else 16; tw = (w - g * (n - 1)) / n; o = []
        for i, it in enumerate(items):
            im, tx = it if isinstance(it, tuple) else (None, it); xx = x + i * (tw + g)
            o += tile(round(xx, 1), y, round(tw, 1), h, im, tx, st, i * .14, i in hot, fs)
            if arrow and i < n - 1: o.append(T(round(xx + tw, 1), y + h / 2 - 26, g, 52, '→', 36, OR, 800, 'center', step=st, delay=i * .14 + .1, ls=0, rd=0))
        return o
    f.wt = wt or (1.22 if any(isinstance(i, tuple) for i in items) else .9); return f
TALL = dict(convoy=('go', .765), meet=('hand', .43), inteam=('atk', .46), rescuers=('in', .37), line=('rit', .74), roof=('crit', .47), out=('col', .57, 'm'), fall=('col', .62, 'm'), tank=('chk', .72), ladtruck=('def', .55), staging=('area', .22), hot=('area', .72), cmd=('atk', .17), board=('mtg', .42))
def ex(sid, no, title, p, star, img, inds, rows, core, source, notes, time, sec, px=50):
    """해설 한 장: 왼쪽 = 현장 그림과 평가표 문구(원문), 오른쪽 = 줄 두세 개(클릭마다 하나) + 핵심"""
    L = []; LW = 540
    lines = [(t, nl(t, 28, LW - 34)) for t in inds]; hh = [n * 38 + 12 for _, n in lines]; y0 = 1056 - sum(hh)
    L += [S(56, y0 - 52, LW, 40, 'rgba(0,0,0,0)', '평가표 세부지표', 28, ORL, align='left', rk=-1)]
    y = y0
    for (t, n), h in zip(lines, hh): L += [S(58, y + 15, 9, 9, OR, shape='ellipse', radius=5, rk=-1), T(82, y, LW - 30, h, t, 28, INK, 600, lh=1.34, ls=-.03, rk=-1)]; y += h
    R = []; n = len(rows); X, W, Y0, Y1 = 660, 1164, 226, 900; ws = [getattr(f, 'wt', 1) for _, f in rows]; yy = Y0
    for i, (t, f) in enumerate(rows):
        rh = (Y1 - Y0 + 18) * ws[i] / sum(ws); st = i + 1
        R += [S(X, yy + 9, 6, 30, OR, step=st, radius=3, rd=0), T(X + 20, yy, W - 20, 48, t, 34, INK, 700, step=st)] + f(X, yy + 58, W, rh - 58 - 26, st); yy += rh
    slide(sid, [S(0, 0, 1920, 1080, BG, anim='none'), I(0, 0, 640, 1080, still(*(TALL[img][::2])), px=round(min(100, max(0, (TALL[img][1] * 1920 - 320) / 12.8)), 1), kb='zoom-in', kbSpeed=.5, kbAmt=.3), I(300, 0, 342, 1080, 'firstin-shade-right.png', fit='fill'), I(0, y0 - 300, 642, 1080 - y0 + 300, 'firstin-shade-bottom.png', fit='fill'), I(0, 0, 642, 320, 'firstin-shade-top.png', fit='fill'), S(0, y0 - 70, 642, 1150 - y0, 'rgba(11,17,33,.55)', anim='none')]
          + head('%s　·　지표 %s' % (sec, no), title, pts(p, star), 1200) + L + R + band(core, n + 1, X, W) + src(source + '　·　그림: 교육용 가상 장면', X, W), notes, time, sec)

# ---------- 장면 장: 왼쪽 영상, 오른쪽 안내판 ----------
VW = 1456; ASKD = 4.2
def nl_w(t, fs): return round(sum(fs * (.88 if ord(c) > 255 else .3 if c in ' ,.?' else .55) for c in t))
def scene(sid, cut, px, title, sec, labels, words, notes, time, kick='', p=0, star=0, inds=(), on=None, extra=(), video=None, ask='', live=0, askd=None):
    E = [video or vid(0, 0, VW, 1080, cut, px), S(0, 1030, 330, 50, 'rgba(9,14,29,.72)', '교육용 가상 장면', 24, SUB, anim='none', weight=600, rd=0)]
    if ask:      # 영상이 멈춘 뒤 교육생이 먼저 판단해 보는 질문. 첫 클릭에 사라진다
        w = nl_w(ask, 48) + 120; E += [S(round((VW - w) / 2), 876, w, 108, '#C8500F', ask, 48, '#FFFFFF', 14, exit=1, delay=askd or ASKD, anim='rise', weight=800, ls=-.03, stroke='rgba(255,255,255,.45)', sw=2, rk=99)]
    if labels and not live: E.append(I(0, 0, VW, 1080, still(cut), px=px, step=1, anim='fade', dur=.35, rd=0))
    for i, (t, fx, fy, dx, dy, *hot) in enumerate(labels):      # fx,fy = 그림 속 자리(0~1), dx,dy = 이름표를 띄우는 거리
        x, y = fx * 1920 - px / 100 * (1920 - VW), fy * 1080; w = 34 + sum(33 if ord(c) > 255 else 17 for c in t); bx, by = min(max(16, x + dx - w / 2), VW - w - 16), max(14, y + dy - 28); d = i * .16 + .05; h_ = OR if hot else '#FFFFFF'
        up = by + 56 < y; E += [S(round(x - 1.5, 1), round(by + 56 if up else y, 1), 3, round(max(4, y - by - 56 if up else by - y), 1), h_, step=1, delay=d, rd=0) if abs(dx) < w / 2 else None, S(round(x - 8, 1), round(y - 8, 1), 16, 16, h_, shape='ellipse', radius=8, step=1, delay=d, rd=0, anim='pop'), S(round(bx, 1), round(by, 1), w, 56, '#C8500F' if hot else 'rgba(9,14,29,.92)', t, 32, radius=8, step=1, delay=d, stroke='rgba(255,255,255,.35)', sw=1.5, anim='rise', ls=-.02, rd='t')]
    x, w = VW + 32, 464 - 60; y = 40
    E += [S(VW, 0, 464, 1080, '#0D1428', anim='none'), S(VW, 0, 5, 1080, OR, anim='none')]
    E += [T(x, y, w, 40, kick or sec, 28, ORL, 700)]; y += 44; tl = nl(title, 40, w); E += [T(x, y, w, 54 * tl + 4, title, 40, INK, 800, lh=1.3)]; y += 54 * tl + 12
    if p: E += [T(x, y, w, 52, ('<b style="color:%s">★</b> ' % OR if star else '') + '<b style="font-size:40px;color:%s">%d</b>점' % (ORL, p), 30, ORL, 700)]; y += 58
    E += [S(x, y, w, 2, 'rgba(255,255,255,.22)', anim='none')]; y += 18
    if inds:
        E += [T(x, y, w, 38, '세부지표', 27, '#7ADCE6', 800)]; y += 44
        for i, t in enumerate(inds):
            n = nl(t, 27, w - 18); h = n * 37 + 10; a = on is None or i in on
            E += [S(x, y + 14, 8, 8, OR if a else '#5C6A86', shape='ellipse', radius=4, anim='none'), T(x + 20, y, w - 14, h, t, 27, INK if a else '#8E9BB5', 650 if a else 500, lh=1.35, ls=-.045, anim='none')]; y += h
        y += 12
    sw = 2 if labels else 1; n = len(words); y = max(y + 10, 1050 - 48 - n * 76); E += [T(x, y, w, 40, '이 장면에서 볼 것', 27, OR, 800, step=sw)]; y += 46
    for i, t in enumerate(words): E += [S(x, y, w, 66, 'rgba(255,255,255,.10)', radius=8, step=sw, delay=.1 + i * .14, anim='left', rd=0), S(x, y, 6, 66, OR, step=sw, delay=.1 + i * .14, anim='left', rd=0), T(x + 22, y, w - 26, 66, t, 32, INK, 700, step=sw, delay=.1 + i * .14, anim='left', lh=66 / 32, ls=-.03)]; y += 76
    assert y <= 1062, (sid, y)
    slide(sid, E + list(extra), notes, time, sec, pv=VW)

PH = ['출동과 지휘권 인수', '공격전략', '전환과 긴급탈출', '방어전략', '무전 소통', '초진에서 완진까지']
def divider(k, cut, px, items, notes, end='e', v=None):      # v = (영상 이름, 되풀이 시작 초, 소리): 배경을 영상으로
    P = PH[k]; CUR[0] = '3부 %d단계. %s' % (k + 1, P); E = [I(0, 0, 1920, 1080, still(cut, end), px=px, kb='zoom-in', kbSpeed=.6, kbAmt=.4), I(0, 0, 1100, 1080, 'firstin-shade-left.png', fit='fill'), I(0, 0, 1420, 1080, 'firstin-shade-left.png', fit='fill'), S(0, 940, 1920, 140, 'rgba(9,14,29,.86)', anim='none')]
    if v: E[0] = I(0, 0, 1920, 1080, v[0] + '.webp', vsrc='media/' + v[0] + '.mp4', loop=False, loopAt=v[1], anim='none')
    E += [T(96, 176, 700, 50, '3부　%d단계 / 6' % (k + 1), 34, OR, 700), T(96, 230, 800, 110, P, 76, INK, 800, lh=1.25, anim='rise'), S(96, 352, 84, 6, '#D2591B', anim='wipe')]
    for i, (t, p, st) in enumerate(items): y = 400 + i * 92; E += [S(96, y, 760, 78, 'rgba(255,255,255,.09)', radius=10, stroke=OR if st else 'rgba(255,255,255,.2)', sw=2 if st else 1.5, delay=.2 + i * .12, anim='rise', rd=0), T(122, y, 620, 78, ('<b style="color:%s">★</b> ' % OR if st else '') + t, 32, INK, 700, lh=78 / 32, delay=.25 + i * .12), T(740, y, 94, 78, p, 32, ORL, 800, 'right', lh=78 / 32, delay=.25 + i * .12)]
    for i, q in enumerate(PH): x = 96 + i * 291; E += [S(x, 964, 279, 8, OR if i <= k else 'rgba(255,255,255,.25)', anim='none', rd=0), T(x, 982, 285, 40, q, 25, INK if i == k else MUTE, 800 if i == k else 500, anim='none', rd=0, ls=-.03)]
    slide('ph%d' % (k + 1), E, notes, '30초', P, 'zoom', **(dict(snd=dict(src='media/' + v[2], vol=.45)) if v else {}))

exec(open(H_ + '/deck_body.py', encoding='utf8').read())
D = dict(app='taestep', v=1, id='실기평가표 해설 (지휘대장)', title='실기평가표 해설 (지휘대장)', subtitle='지휘대장 자격인증 · 공장 화재, 출동부터 완진까지 14개 지표', audience='지휘대장(소방령)', minutes=120, theme='paper', transition='fade', fxLite=True, stagger=0, accent='#E8590C', org='인천소방학교 지휘역량강화센터', footer='실기평가표 해설 (지휘대장)', folder='I.C.T.C 교육안', portrait='read', slides=SL)
def mins(t): return sum(float(a or 0) * (1 if u == '분' else 1 / 60) for a, u in re.findall(r'([\d.]+)(분|초)', t or ''))
print('장', len(SL), '· 시간', round(sum(mins(s['time']) for s in SL), 2), '분 · 24 미만', [(s['id'], e['fs']) for s in SL for e in s['els'] if e.get('html') and e.get('fs', 99) < 24])
NEWB = 'uvcar uvmeet uvsky uvorder uvtake uvlook uvq1 uvq2 uvq3 uvq4 uvtm uvts uvto uvtd uvtc uvtr uve1 uve2 uve5 uve6 uvf1 uvf2 uvf5 uvf6 np4l'.split()      # 15쪽과 같은 로고 · 헬멧으로 다시 자른 작은 그림(2027-01-01)
for s_ in D['slides']:      # 어느 시각부터 되풀이하는 영상은 loop 를 끈다: 켜 두면 클릭할 때 처음부터 돌지 않고, 끝나면 맨 앞으로 돌아가 이름표와 화면이 어긋난다(2027-01-03 16쪽)
    for e_ in s_['els']:
        if e_.get('vsrc') and e_.get('loopAt'): e_['loop'] = False
import srcline; srcline.apply(D['slides'])      # 화면 아래 출처: 문서 이름과 쪽수(2027-01-02)
_j = json.dumps(D, ensure_ascii=False)
for _n in NEWB: _j = _j.replace('command-s-%s-a.webp' % _n, 'command-s-%s-b.webp' % _n)
D = json.loads(_j)
sys.path.insert(0, os.path.join(H_, '..', 'ktu')); import ktu; ktu.apply(D['slides'])      # 로고 + KTU 서명(2027-01-02)
json.dump(D, open(sys.argv[2], 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
