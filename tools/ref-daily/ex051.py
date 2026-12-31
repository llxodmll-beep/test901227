# 레퍼런스 051 「소방 영상」 — 기법 19가지 카드에 움직이는 견본 붙이기 (2026-12-31 사용자 지시 「예시 붙이기」)
# 교안 JSON 을 그 자리에서 고친다(생성기 r051 은 다시 돌리지 않는다). 한 번만 돌린다 — 이미 붙어 있으면 멈춘다.
import json, glob, sys, re

P = glob.glob('taestep/decks/레퍼런스 051*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, INK, ORG, PALE, MUTE = '#0B1B33', '#13294A', '#E8590C', '#EEF2F8', '#B8C2D3'
PUMP = 'media/iso/c-pump-run.jpg'      # 달리는 펌프차(우리 입체 미니어처)
CREW = 'media/iso/c-pump.jpg'          # 하차하는 대원
SCENE = 'media/firstin-g-deploy.jpg'   # 현장 배치 장면
SIDE = 'media/firstin-s-side-pump-a.webp'  # 옆에서 본 펌프차(투명 바탕)
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def base(k, st, **kw):
    e = {'id': nid(k), 'step': st, 'rd': 0}
    e.update(kw)
    return e


def box(k, st, x, y, w, h, fill, anim='fade', **kw):
    e = base(k, st, type='shape', shape='rect', x=x, y=y, w=w, h=h, fill=fill, radius=0, html='', anim=anim, dur=kw.pop('dur', 0.3))
    e.update(kw)
    return e


def txt(k, st, x, y, w, h, html, fs=24, color='#FFFFFF', weight=800, align='center', anim='fade', **kw):
    e = base(k, st, type='text', x=x, y=y, w=w, h=h, html=html, fs=fs, color=color, weight=weight, align=align, lh=1.2, valign='middle', anim=anim, dur=kw.pop('dur', 0.4))
    e.update(kw)
    return e


def img(k, st, x, y, w, h, src, alt, anim='fade', **kw):
    e = base(k, st, type='image', x=x, y=y, w=w, h=h, src=src, fit='cover', px=kw.pop('px', 50), py=kw.pop('py', 50), zoom=kw.pop('zoom', 1), mask='none', alt=alt, anim=anim, dur=kw.pop('dur', 0.3))
    e.update(kw)
    return e


def tag(k, st, sx, sy, sw, t, **kw):
    w = 26 * len(t) + 22
    return [box(k, st, sx + sw - w - 8, sy + 8, w, 36, 'rgba(11,27,51,0.86)', **kw),
            txt(k, st, sx + sw - w - 8, sy + 8, w, 36, t, fs=24, color='#FFFFFF', weight=700, **kw)]


def relay(sl, pre, cards, demos, last):
    """카드 안을 「견본 무대(위) + 이름 + 낱말」로 다시 놓고, 카드마다 클릭 하나씩."""
    els = sl['els']
    by = {e['id']: e for e in els}
    out = []
    for i, (c0, has_bar) in enumerate(cards):
        st = i + 1
        ids = ['%s-%d' % (pre, c0 + j) for j in range(4 if has_bar else 3)]
        card = by[ids[0]]
        x, y, w = card['x'], card['y'], card['w']
        for q in ids:
            by[q]['step'] = st
        if i >= len(demos) or demos[i] is None:
            continue
        name, words = by[ids[2]], by[ids[3]]
        name.update(y=y + 156, h=46, fs=30, valign='middle')
        words.update(y=y + 204, h=64, fs=24, lh=1.25)
        sx, sy, sw, sh = x + 20, y, w - 20, 150
        out.append(box('st', st, sx, sy, sw, sh, NAVY))
        out += demos[i](st, sx, sy, sw, sh)
    for e in els:
        if e.get('step') == 3 and not any(e['id'] == '%s-%d' % (pre, c0 + j) for c0, _ in cards for j in range(4)):
            e['step'] = last
    # 견본은 결론 띠(마지막 클릭) 앞, 카드 바로 뒤에 그려지게 끼운다
    cut = next(k for k, e in enumerate(els) if e.get('step') == last)
    sl['els'] = els[:cut] + out + els[cut:]


# ── 7장 글자 6가지 ─────────────────────────────────────────────
def t_word(st, sx, sy, sw, sh):
    ws = ['불나면', '대피', '먼저']; o = []; x = sx + (sw - 400) // 2
    for i, w in enumerate(ws):
        ww = 44 * len(w) + 12
        o.append(txt('t1', st, x, sy + 44, ww, 62, w, fs=44, anim='blur', dur=0.55, delay=0.25 + 0.38 * i)); x += ww + 14
    return o


def t_bar(st, sx, sy, sw, sh):
    return [box('t2', st, sx + 68, sy + 42, sw - 136, 66, ORG, anim='wipe', dur=0.5, delay=0.2),
            txt('t2', st, sx + 68, sy + 42, sw - 136, 66, '화재 대피 훈련', fs=36, anim='mask', dur=0.5, delay=0.7)]


def t_kin(st, sx, sy, sw, sh):
    return [txt('t3', st, sx + 14, sy + 40, 150, 70, '문 닫고', fs=40, anim='pop', dur=0.3, delay=0.2),
            box('t3', st, sx + 176, sy + 34, 186, 82, ORG, anim='pop', dur=0.3, delay=0.75),
            txt('t3', st, sx + 176, sy + 34, 186, 82, '낮추고', fs=48, color=NAVY, weight=900, anim='pop', dur=0.3, delay=0.75),
            txt('t3', st, sx + 374, sy + 40, 150, 70, '밖으로', fs=40, anim='pop', dur=0.3, delay=1.3)]


def t_num(st, sx, sy, sw, sh):
    return [txt('t4', st, sx + 20, sy + 16, 190, 84, '<span data-count="72">72</span><span style="font-size:32px"> %</span>', fs=66, weight=900, align='left', anim='fade', dur=0.3, delay=0.2),
            box('t4', st, sx + 220, sy + 52, 290, 16, 'rgba(255,255,255,0.22)', delay=0.2),
            box('t4', st, sx + 220, sy + 52, 209, 16, ORG, anim='wipe', dur=1.1, delay=0.35),
            txt('t4', st, sx + 20, sy + 104, sw - 40, 36, '예시 숫자 — 실제 통계가 아닙니다', fs=24, color=MUTE, weight=600, align='left', delay=0.2)]


def t_low(st, sx, sy, sw, sh):
    return [img('t5', st, sx, sy, sw, sh, CREW, '펌프차에서 내리는 대원 미니어처(설명용 그림)', py=40),
            box('t5', st, sx + 22, sy + 88, 8, 46, ORG, anim='wipe', dur=0.3, delay=0.5),
            box('t5', st, sx + 30, sy + 88, 300, 46, 'rgba(11,27,51,0.92)', anim='left', dur=0.45, delay=0.65),
            txt('t5', st, sx + 44, sy + 88, 280, 46, '진압대원 (예시 이름 띠)', fs=24, weight=700, align='left', anim='fade', dur=0.35, delay=1.0)]


def t_con(st, sx, sy, sw, sh):
    return [txt('t6', st, sx + 24, sy + 28, sw - 48, 44, '&gt; 지령 수신 … 출동', fs=30, color='#E6EDF7', weight=700, align='left', anim='type', dur=1.5, delay=0.3),
            txt('t6', st, sx + 24, sy + 82, sw - 48, 40, '예시 장면 · 실제 기록 아님', fs=24, color=MUTE, weight=600, align='left', anim='type', dur=1.2, delay=1.9)]


sl = S['typo']
relay(sl, 'typo', [(101, True), (105, True), (109, True), (113, True), (117, True), (121, True)],
      [t_word, t_bar, t_kin, t_num, t_low, t_con], 7)


# ── 8장 장면 전환 6가지 ───────────────────────────────────────
def frameA(k, st, sx, sy, sw, sh):
    return [img(k, st, sx, sy, sw, sh, PUMP, '달리는 펌프차 미니어처(설명용 그림)', py=62),
            ]


def frameB(k, st, sx, sy, sw, sh, anim, dur, delay):
    return [img(k, st, sx, sy, sw, sh, SCENE, '현장에 배치된 소방차와 대원 미니어처(설명용 그림)', px=92, py=62, zoom=2.1, anim=anim, dur=dur, delay=delay)]


def c_cut(st, sx, sy, sw, sh):
    return frameA('c1', st, sx, sy, sw, sh) + frameB('c1', st, sx, sy, sw, sh, 'fade', 0.03, 1.1)


def c_dis(st, sx, sy, sw, sh):
    return frameA('c2', st, sx, sy, sw, sh) + frameB('c2', st, sx, sy, sw, sh, 'fade', 1.3, 0.9)


def c_whip(st, sx, sy, sw, sh):
    h = sw // 2
    o = [img('c3', st, sx, sy, h - 34, sh, PUMP, '달리는 펌프차 미니어처(설명용 그림)', py=62),
         img('c3', st, sx + h + 34, sy, sw - h - 34, sh, SCENE, '현장에 배치된 소방차 미니어처(설명용 그림)', px=92, py=62, zoom=2.1)]
    for i, (yy, a) in enumerate([(14, .5), (38, .28), (62, .62), (86, .34), (110, .5), (132, .24)]):
        o.append(box('c3', st, sx + h - 96 + (i % 2) * 22, sy + yy, 170 - (i % 3) * 26, 6, 'rgba(255,255,255,%s)' % a))
    return o + tag('c3', st, sx, sy, sw, '정지 견본')


def c_iris(st, sx, sy, sw, sh):
    return frameA('c4', st, sx, sy, sw, sh) + frameB('c4', st, sx, sy, sw, sh, 'iris', 1.1, 0.9)


def c_match(st, sx, sy, sw, sh):
    cx, cy, r = sx + sw // 2, sy + 66, 46
    a = [base('c5', st, type='shape', shape='ellipse', x=cx - r, y=cy - r, w=2 * r, h=2 * r, fill=ORG, html='', anim='fade', dur=0.3),
         txt('c5', st, sx + 16, sy + 108, 150, 36, '경광등', fs=24, color=MUTE, weight=700, align='left')]
    d = dict(anim='none', dur=0.01, delay=1.2)
    b = [box('c5', st, sx, sy, sw, sh, PALE, **d),
         base('c5', st, type='shape', shape='ellipse', x=cx - r, y=cy - r, w=2 * r, h=2 * r, fill='#FFFFFF', stroke=NAVY, sw=6, html='', **d),
         box('c5', st, cx - 3, cy - 30, 6, 32, NAVY, **d), box('c5', st, cx - 3, cy - 3, 26, 6, NAVY, **d),
         txt('c5', st, sx + 16, sy + 108, 150, 36, '벽시계', fs=24, color=NAVY, weight=700, align='left', **d)]
    return a + b


def c_push(st, sx, sy, sw, sh):
    h = sw // 2
    return [img('c6', st, sx, sy, h - 3, sh, PUMP, '달리는 펌프차 미니어처(설명용 그림)', px=80, py=62),
            img('c6', st, sx + h + 3, sy, sw - h - 3, sh, SCENE, '현장에 배치된 소방차 미니어처(설명용 그림)', px=92, py=62, zoom=2.1),
            base('c6', st, type='shape', shape='round', x=sx + h - 84, y=sy + 100, w=168, h=36, fill='rgba(11,27,51,0.86)', radius=8, html='', anim='fade', dur=0.3),
            base('c6', st, type='line', x=sx + h - 70, y=sy + 118, w=140, h=0, stroke='#FFFFFF', sw=6, arrow='end', rot=180, anim='wipe', dur=0.5, delay=0.3, color=None)
            ] + tag('c6', st, sx, sy, sw, '이 장이 넘어온 방식')


sl = S['cut']
relay(sl, 'cut', [(130, True), (134, True), (138, True), (142, True), (146, True), (150, True)],
      [c_cut, c_dis, c_whip, c_iris, c_match, c_push], 7)
sl['tr'] = 'slide'   # 이 장으로 넘어올 때 앞 장을 밀어내며 들어온다 = 푸시의 실제 시연


# ── 9장 카메라 7가지 ─────────────────────────────────────────
def k_dolly(st, sx, sy, sw, sh):
    return [img('k1', st, sx, sy, sw, sh, SCENE, '현장 배치 장면 미니어처(설명용 그림)', px=88, py=58, zoom=1.7, kb='zoom-in', kbAmt=2.5, kbSpeed=2.5)]


def k_pan(st, sx, sy, sw, sh):
    return [img('k2', st, sx, sy, sw, sh, SCENE, '현장 배치 장면 미니어처(설명용 그림)', px=88, py=58, zoom=1.7, kb='pan-right', kbAmt=2.5, kbSpeed=2.5)]


def k_tilt(st, sx, sy, sw, sh):
    return [img('k3', st, sx, sy, sw, sh, SCENE, '현장 배치 장면 미니어처(설명용 그림)', px=88, py=58, zoom=1.7, kb='fall', kbAmt=2.5, kbSpeed=2.5)]


def car(k, st, x, y, **kw):
    return base(k, st, type='shape', shape='round', x=x, y=y, w=64, h=30, fill=ORG, radius=6, html='', anim=kw.pop('anim', 'fade'), dur=kw.pop('dur', 0.3), **kw)


def camdot(k, st, x, y, **kw):
    return base(k, st, type='shape', shape='ellipse', x=x - 13, y=y - 13, w=26, h=26, fill='#FFFFFF', html='', **kw)


def k_track(st, sx, sy, sw, sh):
    x0, x1 = sx + 70, sx + sw - 70; ya, yb = sy + 50, sy + 112
    return [box('k4', st, sx + 20, ya + 22, sw - 40, 2, 'rgba(255,255,255,0.25)'),
            txt('k4', st, sx + 14, sy + 4, 60, 30, '차', fs=24, color=MUTE, weight=700, align='left'),
            txt('k4', st, sx + 14, sy + 114, 110, 32, '카메라', fs=24, color=MUTE, weight=700, align='left'),
            car('k4', st, x0 - 32, ya - 15, anim='path', path='M %d %d L %d %d' % (x0, ya, x1, ya), dur=3.2, delay=0.4, ease='linear'),
            camdot('k4', st, x0, yb, anim='path', path='M %d %d L %d %d' % (x0, yb, x1, yb), dur=3.2, delay=0.4, ease='linear', pathTrail=True)]


def k_orbit(st, sx, sy, sw, sh):
    cx, cy, r = sx + sw // 2, sy + 75, 56
    return [car('k5', st, cx - 32, cy - 15),
            camdot('k5', st, cx + r, cy, anim='path', path='M %d %d A %d %d 0 1 1 %d %d A %d %d 0 1 1 %d %d' % (cx + r, cy, r, r, cx - r, cy, r, r, cx + r, cy), pathTrail=True, dur=4.5, delay=0.4)]


def k_crane(st, sx, sy, sw, sh):
    gx = sx + sw - 150
    return [box('k6', st, sx + 20, sy + 132, sw - 40, 2, 'rgba(255,255,255,0.25)'),
            img('k6', st, gx, sy + 62, 132, 68, SIDE, '옆에서 본 펌프차 미니어처(설명용 그림)', fit='contain'),
            camdot('k6', st, sx + 60, sy + 116, anim='path', path='M %d %d Q %d %d %d %d' % (sx + 60, sy + 116, sx + 70, sy + 30, sx + 170, sy + 24), pathTrail=True, dur=3.2, delay=0.4)]


def k_dz(st, sx, sy, sw, sh):
    o = []; h = sw // 2
    for i, (bw, bh) in enumerate([(54, 62), (130, 112)]):
        fx = sx + i * h + (8 if i == 0 else 4); fw = h - 12
        o += [box('k7', st, fx, sy + 8, fw, sh - 16, INK),
              box('k7', st, fx + (fw - bw) // 2, sy + sh - 30 - bh, bw, bh, 'rgba(255,255,255,0.3)'),
              car('k7', st, fx + (fw - 64) // 2, sy + sh - 52)]
    return o + tag('k7', st, sx, sy, sw, '정지 견본')


sl = S['cam']
relay(sl, 'cam', [(159, True), (163, True), (167, True), (171, True), (175, True), (179, True), (183, True), (187, False)],
      [k_dolly, k_pan, k_tilt, k_track, k_orbit, k_crane, k_dz, None], 8)
# 돌리 인 · 팬 · 틸트는 장이 열릴 때부터 함께 보인다(그림 움직임은 장이 열릴 때 시작하므로) — 클릭 1~4 = 트래킹 · 오빗 · 크레인 · 돌리 줌, 5 = 결론
for e in sl['els']:
    st = e.get('step')
    if not st:
        continue
    if e['id'] in ('cam-187', 'cam-188', 'cam-189'):
        st = 7
    if st <= 3:
        e.pop('step'); e['delay'] = 0.15 * (st - 1) + (0.1 if e['id'].startswith('x-') else 0)
    else:
        e['step'] = st - 3

# ── 결론 띠 · 노트 ────────────────────────────────────────────
for e in S['cut']['els']:
    if e['id'] == 'cut-157':
        pass
ADD = {
    'typo': '[클릭] 1~6 카드 하나씩(카드마다 위 칸에서 그 기법이 한 번 움직인다), 7 시킬 말 · 결론 띠.\n[견본] 여섯 칸 모두 지금 엔진 효과로 직접 만든 것이다 — 단어별 등장 = 낱말마다 blur + 늦춤, 바 와이프 = wipe 뒤 mask, 키네틱 = pop 을 박자대로, 숫자 = 숫자 세기 + 막대 wipe(사이트의 둥근 게이지는 엔진에 없어 곧은 막대로), 이름 띠 = wipe + left, 콘솔 타자 = type. 견본 문구 · 숫자 72 는 우리가 지어낸 예시이고 사이트 견본을 옮긴 것이 아니다. 다시 보려면 ← 로 한 번 물렀다가 →.',
    'cut': '[클릭] 1~6 카드 하나씩, 7 시킬 말 · 결론 띠. 이 장은 앞 장을 밀어내며 들어온다(장 넘김 slide) — 여섯째 칸 「푸시」의 실제 시연이다.\n[견본] 컷 = 늦춘 뒤 바로 바뀜, 디졸브 = fade 1.3초, 도형 와이프 = iris, 매치 컷 = 같은 자리 · 같은 크기의 원을 둔 두 화면을 컷으로 이음. 휩 팬은 번짐(motion blur)이 엔진에 없어 정지 견본이고, 칸 안에서 밀어내는 푸시도 엔진에 없어 정지 견본 + 장 넘김으로 보인다(둘 다 「엔진에 없는 효과(제안)」에 적음). 그림은 우리 입체 미니어처(설명용 그림 — 실제 현장 사진이 아니다).',
    'cam': '[클릭] 장이 열리면 돌리 인 · 팬 · 틸트 세 칸이 함께 움직인다(같은 장면, 카메라만 다름 · 약 12초 — 끝났으면 ← → 로 장을 다시 연다). 1 트래킹, 2 오빗, 3 크레인, 4 돌리 줌 · 「우리 레퍼런스」 칸, 5 시킬 말 · 결론 띠.\n[견본] 돌리 인 · 팬 · 틸트 = 우리 미니어처 그림 한 장을 세 가지로 움직인 것(kb zoom-in · pan-right · fall). 트래킹 · 오빗 · 크레인 = 위(옆)에서 내려다본 그림으로 흰 점(카메라)의 길을 보인다. 돌리 줌은 엔진에 없어 정지 견본(차 크기는 같고 뒤 건물만 커짐). 평면 그림을 움직인 것이라 사이트의 3D 견본처럼 원근이 바뀌지는 않는다 — 그렇게 말한다.',
}
for k, a in ADD.items():
    s = S[k]; nt = s.get('notes') or ''
    nt = re.sub(r'^\[클릭\][^\n]*\n?', '', nt)
    s['notes'] = a + '\n' + nt

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
