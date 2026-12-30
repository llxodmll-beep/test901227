"""교안의 불 · 연기를 22쪽과 같은 결로(2026-12-30 사용자 요청 「불, 연기가 보이는거는 22페이지 화염과 연기 흡사하게 … 불의 양 크기에 따라 조절」).
gen.py 의 맨 끝에서 옛 조각(winfire · plume · roomfire · smokev · flamev · evfire)을 계산한 불(town/firesim.py → town/firecut.py)로 바꿔 단다. 옛 그림 파일은 그대로 둔다."""
import os, re, json
NEW = dict(full='firstin-s-simfull-b.webp', big='firstin-s-simbig-a.webp', win='firstin-s-simwin-a.webp', front='firstin-s-simfront-a.webp', room='firstin-s-simroom-b.webp', mini='firstin-s-simmini-a.webp', ev='firstin-s-simev-a.webp', lens='firstin-s-lens-simev-a.webp', card='firstin-s-simevcard-a.webp')
VID = {'v-judges-k': 'v-judges-sim', 'v-dx-size-b': 'v-dx-size-sim', 'v-arrloop-a': 'v-arrloop-sim', 'v-follow-arr-e': 'v-follow-arr-sim', 'v-orbit-g-k': 'v-orbit-sim', 'orbit-g': 'orbit-sim-g', 'orbit-i': 'orbit-sim-i'}
def fx(e):
    F = e.get('fx') or []; W, H = e['w'], e['h']; o = []; has = lambda f, n: n in str(f.get('src'))
    room = any(has(f, 'roomfire') for f in F); flash = any(has(f, 'flamev') for f in F); cut = 'cutz2' in str(e.get('src'))
    def add(f, k, dx, dy, w, n): o.append(dict(f, x=round(f['x'] + dx * k / W * 100, 2), y=round(f['y'] + dy * k / H * 100, 2), r=round(w * k / W * 100, 2), a=1, src='media/' + NEW[n]))
    for f in F:
        r = f.get('r', 0) / 100 * W
        if has(f, 'plume') or (has(f, 'smokev') and cut and (room or flash)): continue      # 연기는 새 불 조각에 함께 들어 있다
        elif has(f, 'winfire2f'): add(f, r / 180, 180, 14, 700, 'front')
        elif has(f, 'winfire2'): add(f, r / 170, 185, 11, 680, 'win')
        elif has(f, 'roomfire'): add(f, r / 330, 81, 27, 480, 'room')
        elif has(f, 'flamev') and cut: add(f, r / 194 * .66, 74, 70, 480, 'room')      # 불이 막 시작된 거실: 작은 불
        else: o.append(f)
    if F: e['fx'] = o
def apply(SL, root):
    M = os.path.join(root, 'taestep', 'media'); have = set(os.listdir(M))
    for s in SL:
        if isinstance(s.get('bg'), dict) and s['bg'].get('fx'): print('배경 fx 확인', s['id'])
        big = [e for e in s['els'] if 's-roomfire' in str(e.get('src'))]; drop = []
        if big:      # 28 · 42쪽 확대 단면: 화세가 커진 만큼 불꽃을 더 세운다
            b = [e for e in s['els'][:s['els'].index(big[0])] if 'cutz2' in str(e.get('src'))][-1]; k = b['w'] / 2660      # 불덩이 둘 → 거실 전체가 타는 불 한 조각(town/sim/firecut.py full, 바탕 그림 px 776,370 ~ 1316,645)
            big[0].update(src='media/' + NEW['full'], x=round(b['x'] + 776 * k, 1), y=round(b['y'] + 370 * k, 1), w=round(540 * k, 1), h=round(275 * k, 1), fit='fill'); s['els'].remove(big[1])
            drop = [e for e in s['els'] if 's-smokev' in str(e.get('src'))]
        if s['id'] and any('evfire' in str(e.get('src')) for e in s['els']): drop += [e for e in s['els'] if 's-smokev' in str(e.get('src'))]
        s['els'] = [e for e in s['els'] if e not in drop]
        up = [e for e in s['els'] if 's-flamev' in str(e.get('src')) and e.get('exit') == 4]
        if len(up) == 2:      # 40쪽 B 「3층 불이 4층으로」: 불덩이 둘 대신 같은 창에서 위층까지 치솟는 불 하나(4층 구조대상자는 가리지 않는다)
            b = s['els'][0]; g = next(q for q in b['fx'] if 'winfire2' in str(q.get('src'))); fx(b); g = next(q for q in b['fx'] if NEW['win'] in str(q.get('src'))); w = g['r'] / 100 * b['w']; up[0].update(src='media/' + NEW['big'], x=round(b['x'] + g['x'] / 100 * b['w'] - w / 2, 1), y=round(b['y'] + g['y'] / 100 * b['h'] - w, 1), w=round(w, 1), h=round(w, 1), fit='fill'); s['els'].remove(up[1])
        for e in s['els']:
            fx(e); q = str(e.get('src') or '')
            if 's-evfire' in q: e['src'] = 'media/' + NEW['ev']
            elif 's-lens-ev.' in q: e['src'] = 'media/' + NEW['lens']
            elif 's-evcard-a' in q: e['src'] = 'media/' + NEW['card']
            elif 's-flamev' in q: h = e['h'] * 1.15; e.update(src='media/' + NEW['mini'], x=round(e['x'] + e['w'] / 2 - h / 2, 1), y=round(e['y'] + e['h'] - h * .985, 1), w=round(h, 1), h=round(h, 1), fit='fill')
    t = json.dumps(SL, ensure_ascii=False)
    t = re.sub(r'media/(firstin-[\w\-]+?)\.webp', lambda m: next(('media/%s-%s.webp' % (m[1], k) for k in 'xw' if '%s-%s.webp' % (m[1], k) in have), m[0]), t)      # 정지 카드, x = 잔 불꽃 결까지 넣은 판(town/refire.py · cards.py · evcard.py)
    for a, b in (('s-ch-a3-k', 's-ch-a3-sim'), ('s-ch-b3-k', 's-ch-b3-sim'), ('s-ch-ev4-k', 's-ch-ev4-sim'), ('s-ch-ev5', 's-ch-ev5-sim')): t = t.replace('firstin-%s.webp' % a, 'firstin-%s.webp' % b)      # 40쪽 선택 상자(town/choice.py)
    for a, b in VID.items():
        if 'firstin-' + b + ('.mp4' if b[0] == 'v' else '.bin') in have: t = re.sub(r'firstin-' + a + r'(-k)?(?=\.)', 'firstin-' + b, t)
    return json.loads(t)
