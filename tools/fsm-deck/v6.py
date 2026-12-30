"""V6 = 원본(남색 · 청록) 「소방교육훈련과 소방계획서」를 복사하고 V5 에서 나아진 내용만 옮긴 판(2026-12-30 사용자 「원본에 내용 옮기기」).
원본 파일은 고치지 않는다. 처음 한 번만 돌린다 — V6 를 웹에서 고친 뒤에는 돌리지 않는다(덮어씀).
옮긴 것: 18장 상황카드 위 시간 줄(V5 1회차) · 21장 실제 훈련 사진 다섯 장 + 불시 소방훈련 안내 + 시작 멘트(V3 에서 생긴 내용)."""
import json, copy, sys, os
B = 'taestep/decks/소방안전관리자 - 소방교육훈련과 소방계획서 (60분)'
OUT = B + ' V6.json'
if os.path.exists(OUT) and '--force' not in sys.argv:
    sys.exit('V6 가 이미 있음 — 덮어쓰지 않는다')
o = json.load(open(B + '.json', encoding='utf-8'))
v5 = json.load(open(B + ' V5.json', encoding='utf-8'))
T, TEAL, AMB, NAVY, SUB = '#F5FAFF', '#54DFF7', '#FFAD44', '#0A1B33', '#B6CBDE'

def s18(s):
    """카드 두 줄을 조금 좁혀 위에 「훈련 시작 → +25분」 시간 줄. 점 = 카드 번호, 자리 = 카드의 「+n분 이내」."""
    M = {0: 1, 1: 10, 2: 6, 3: 13, 4: 20, 5: 22}; ST = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 5}
    X0, PX, AY = 260, 57.6, 266
    for e in s['els']:
        k, n = e['id'][:-1], e['id'][-1:]
        if not n.isdigit() or k not in ('c', 'h', 'hn', 'hm', 't', 'd'):
            continue
        R = 314 + (int(n) // 3) * 316
        if k == 'c': e.update(y=R, h=296)
        elif k in ('h', 'hn', 'hm'): e.update(y=R + 20, h=62)
        elif k == 't': e.update(y=R + 92)
        elif k == 'd': e.update(y=R + 152, h=136)
    i = next(i for i, e in enumerate(s['els']) if e['id'] == 'src')
    new = [dict(id='ax', type='shape', shape='rect', x=X0, y=AY - 1, w=1440, h=3, fill='rgba(160,200,255,.3)', step=1, anim='wipe', dur=0.6, html='', rd=0),
           dict(id='ax0', type='text', x=120, y=AY - 19, w=128, h=36, html='훈련 시작', fs=24, color=SUB, weight=600, align='left', lh=1.5, step=1, anim='fade', rd=0),
           dict(id='ax1', type='text', x=1712, y=AY - 19, w=88, h=36, html='+25분', fs=24, color=SUB, weight=600, align='right', lh=1.5, step=1, anim='fade', rd=0)]
    for n, m in M.items():
        x = X0 + PX * m; foc = n == 3; c = AMB if foc else TEAL
        new.append(dict(id=f'tp{n}', type='shape', shape='ellipse', x=round(x - 22), y=AY - 22, w=44, h=44, fill=AMB if foc else NAVY, stroke=c, sw=2,
                        html=f'<span style="white-space:nowrap">{n + 1}</span>', fs=24, color=NAVY if foc else c, weight=700, pad=0,
                        step=ST[n], anim='pop', delay=0.05, rd=0))
    s['els'] = s['els'][:i] + new + s['els'][i:]
    order = [f'{p}{n}' for n in range(6) for p in ('hn', 'hm', 't', 'd')] + ['src']
    for e in s['els']:
        if e['id'] in order: e['rk'] = order.index(e['id']) + 1
    s['notes'] = s['notes'].rstrip() + ('\n[화면] 2026-12-30 V6 — 원본 디자인 그대로 카드 위에 「훈련 시작 → +25분」 시간 줄(점 = 카드 번호, 자리 = 「+n분 이내」, 3번 +6분이 2번 +10분보다 앞). V5 에서 옮김.'
                                        '\n[강사 참고] 시간 줄을 가리키며: 「카드 번호 순서와 실제 시각 순서가 다릅니다. 폭발 · 심정지(3번)는 6분 안에 옵니다.」(교재 38~40쪽 카드의 시각을 줄에 놓은 것 — 강사 정리)')

def s21(s, v):
    """다섯 줄을 조금 좁혀 줄마다 실제 훈련 사진, 아래에 불시 소방훈련 안내(V3 에서 생긴 내용)."""
    for e in s['els']:
        k, n = e['id'][:-1], e['id'][-1:]
        if not n.isdigit() or k not in ('n', 'i', 'c', 't', 'l', 'd', 'w'):
            continue
        R = 272 + (int(n) - 1) * 112; dy = R - (296 + (int(n) - 1) * 128)
        if k == 'c': e.update(y=R, h=100)
        elif k in ('t',): e.update(y=R, h=100)
        elif k == 'd': e.update(y=R, h=100, w=700)
        elif k == 'l': e.update(y=R + 20, h=60)
        elif k == 'n': e.update(y=R + 5, w=90, h=90)
        elif k == 'i': e.update(y=R + 26)
        elif k == 'w': e.update(y=R + (22 if e['h'] <= 56 else 7))
    ln = next(e for e in s['els'] if e['id'] == 'ln'); ln.update(y=330, h=460)
    i = next(i for i, e in enumerate(s['els']) if e['id'] == 'src')
    new = []
    for n in range(1, 6):
        R = 272 + (n - 1) * 112
        new.append(dict(id=f'p{n}', type='image', x=1410, y=R + 6, w=128, h=88, src=f'media/fsm3-hap-{n}.jpg', fit='cover', radius=6,
                        step=n, anim='fade', dur=0.6, delay=0.2, rd=0))
    new += [dict(id='bz', type='shape', shape='round', x=120, y=838, w=1680, h=86, fill='rgba(255,173,68,0.10)', stroke=AMB, sw=2, radius=12,
                 html='', step=0, anim='fade', dur=0.6, delay=0.3),
            dict(id='bzt', type='text', x=150, y=838, w=300, h=86, html='불시 소방훈련', fs=32, color=AMB, weight=700, align='left', lh=1.3,
                 valign='middle', step=0, anim='rise', dur=0.6, delay=0.4),
            dict(id='bzd', type='text', x=440, y=838, w=1340, h=86, html='병원 · 학교 · 노유자 시설 등은 소방서가 불시에 훈련할 수 있습니다. 계획서는 10일 전까지 통지됩니다.',
                 fs=28, color=T, weight=500, align='left', lh=1.3, valign='middle', step=0, anim='rise', dur=0.6, delay=0.45)]
    s['els'] = s['els'][:i] + new + s['els'][i:]
    src = next(e for e in s['els'] if e['id'] == 'src')
    src['html'] = '출처 · 교재 p.50~52 · 화재예방법 제37조 제4항, 시행령 제39조, 시행규칙 제36조 · 제38조 | 사진 · 2024 계양구 긴급구조종합훈련'
    vs = {l.split(']')[0]: l for l in v['notes'].split('\n') if l.startswith('▶ [시작]')}
    s['notes'] = '\n'.join(vs.get('▶ [시작', l) if l.startswith('▶ [시작]') else l for l in s['notes'].split('\n'))
    s['notes'] = s['notes'].rstrip() + '\n[화면] 2026-12-30 V6 — 원본 디자인 그대로 줄마다 실제 훈련 사진(2024 계양구 긴급구조종합훈련, V3 와 같은 사진), 아래에 불시 소방훈련 안내 · 시작 멘트(V3 · V5 의 내용)를 옮김. 출처 줄에 근거 조문.'

d = copy.deepcopy(o)
d['id'] = B.split('/')[-1] + ' V6'; d['title'] = '소방교육훈련과 소방계획서 V6'
d['created'] = d['modified'] = '2026-12-30T12:00:00.000Z'
s18(d['slides'][17]); s21(d['slides'][20], v5['slides'][20])
open(OUT, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
ix = json.load(open('taestep/decks/index.json', encoding='utf-8'))
items = ix['items']; pos = next(i for i, it in enumerate(items) if it['id'] == o['id'])
it = copy.deepcopy(items[pos]); it.update(id=d['id'], title=d['title'], modified=d['modified'])
if 'created' in it: it['created'] = d['created']
if not any(x['id'] == d['id'] for x in items): items.insert(pos + 1, it)
t = json.dumps(ix, ensure_ascii=False, indent=1)
raw = open('taestep/decks/index.json', encoding='utf-8').read()
open('taestep/decks/index.json', 'w', encoding='utf-8').write(t + ('\n' if raw.endswith('\n') else ''))
print('V6 만듦', len(d['slides']), '장')
