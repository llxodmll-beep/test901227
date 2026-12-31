# 레퍼런스 050 「소방 이미지」 — 글 옆에 우리 「소방 그림」 레퍼런스의 그림 붙이기
# (2026-12-31 사용자 지시 「예시 붙이기」) 교안 JSON 을 그 자리에서 고친다. 한 번만 돌린다.
# 그림은 모두 taestep/media/ref-008/ 의 우리 그림이다. 사이트(119-ai-studio.kr)의 참조 그림은 싣지 않는다.
import json, glob, sys

P = glob.glob('taestep/decks/레퍼런스 050*.json')[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 견본이 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, MUTE, LINE, PALE = '#0B1B33', '#E8590C', '#4A5A75', '#B8C2D3', '#EEF2F8'
R = 'media/ref-008/'
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def pic(k, x, y, w, h, src, pos='50% 50%', fit='cover', **kw):
    html = '<div style="width:%dpx;height:%dpx;overflow:hidden;border-radius:10px;background:#E4E6EA"><img src="%s" style="width:100%%;height:100%%;object-fit:%s;object-position:%s;display:block"></div>' % (w, h, R + src, fit, pos)
    e = {'id': nid(k), 'type': 'dpv', 'x': x, 'y': y, 'w': w, 'h': h, 'bw': w, 'bh': h, 'html': html, 'anim': 'fade', 'dur': 0.5, 'rd': 0}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs=24, color=MUTE, weight=600, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': 'left', 'lh': 1.3, 'anim': 'fade', 'dur': 0.4, 'rd': 0}
    e.update(kw)
    return e


def put(key, els):
    s = S[key]
    k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
    s['els'][k:k] = els


def note(key, t):
    S[key]['notes'] = t + '\n' + (S[key].get('notes') or '')


OURS = '그림은 우리 「소방 그림」 레퍼런스(taestep/media/ref-008)의 것이다. 사이트의 참조 그림은 일괄 자유 이용 조건이 없어 싣지 않는다(15장).'

# ── 2장: 고르고 → 붙이고 → 견준다 를 우리 그림으로 ──
for e in S['sum']['els']:
    if e['type'] == 'text' and e.get('h') == 432:
        e.update(y=340, h=216, fs=30, lh=1.4)
put('sum', [
    pic('sum', 138, 566, 190, 190, 'mobile-long.webp', step=1, delay=0.25), pic('sum', 344, 566, 190, 190, 'mobile-long-1.webp', step=1, delay=0.35),
    txt('sum', 138, 762, 495, 34, '우리 도감 그림 · 기동복 정면과 후면', step=1, delay=0.4),
    txt('sum', 713, 566, 495, 190, '{장면} 야간 현장지휘소에서 상황판을 보는 기동복 대원<br>{시점} 뒤쪽 3/4<br>{출력 비율} 16:9', fs=24, color=NAVY, weight=600, fill=PALE, pad=18, lh=1.35, radius=10, valign='middle', step=2, delay=0.25),
    txt('sum', 713, 762, 495, 34, '중괄호를 채운 모습 · 우리가 쓴 견본', step=2, delay=0.3),
    pic('sum', 1287, 566, 331, 190, 'mobile-scene-cp.jpg', step=3, delay=0.25), pic('sum', 1632, 566, 150, 190, 'mobile-long-1.webp', pos='50% 12%', step=3, delay=0.45),
    txt('sum', 1287, 762, 495, 34, '설명용 생성 그림 ↔ 참조의 등판 「119」', step=3, delay=0.5)])
note('sum', '[견본] 카드 아래 그림은 세 걸음을 우리 그림으로 보인 것이다 — ① 기동복 기준 그림(정면 · 후면) ② 틀의 중괄호를 채운 모습(우리가 쓴 견본 문장) ③ 그렇게 만든 설명용 생성 그림을 참조의 등판과 나란히. 셋째 그림은 실제 현장 사진이 아니다. ' + OURS)

# ── 5장: 세 복장 그림을 표의 열 위에 ──
tb = next(e for e in S['diff']['els'] if e['type'] == 'table')
tb.update(y=386, h=420, fs=24)
put('diff', [pic('diff', 682 + 425 * i, 248, 130, 130, f, step=1, delay=0.2 + 0.1 * i) for i, f in enumerate(['mobile-long.webp', 'duty-long.webp', 'act-long.webp'])] +
    [txt('diff', 110, 270, 420, 100, '우리 도감의 기준 그림<br>(사이트 참조 그림이 아님)', step=1, delay=0.2)])
note('diff', '[견본] 표 위의 세 그림은 기동복 · 근무복 · 활동복 순서로 놓은 우리 도감의 기준 그림이다. 표의 여섯 줄을 그림에서 짚어 보인다(깃 · 계급장 자리 · 가슴 · 소매 · 벨트 — 등판은 정면 그림이라 안 보인다). ' + OURS)

# ── 8장: 방화복 풀세트 그림 ──
for e in S['ppe']['els']:
    if e['type'] == 'text' and e.get('w') == 1422 and e.get('h') == 82:
        e.update(w=1024, fs=26, pad=16, lh=1.22)
put('ppe', [pic('ppe', 1436, 246, 374, 500, 'coat-crew.webp', pos='50% 30%', step=1, delay=0.2),
            txt('ppe', 1436, 756, 374, 40, '우리 도감 그림 · 풀세트', step=1, delay=0.3, align='center')])
note('ppe', '[견본] 오른쪽 그림은 우리 도감의 방화복 풀세트(헬멧 · 면체 · 공기호흡기) 한 장이다. 왼쪽 여섯 줄 가운데 옷 맵시(바짓단 · 장갑)와 헬멧 · 면체를 그림에서 짚는다. 압력계 · 바이패스 레버의 좌우와 공기용기 색은 이 한 장으로 판정하지 않는다 — 우리 도감의 옆 · 뒤 그림으로 본다. ' + OURS)

# ── 9장: 헬멧 카드에 우리 도감 그림 ──
HELM = {'01 일반 방화헬멧': ['helmet-black-front.webp'], '03 구조 방화헬멧': ['helmet-red-front.webp'], '04 지휘관 방화헬멧': ['helmet-blue-front.webp'],
        '착장 그림 속 헬멧': ['helmet-white-front.webp', 'helmet-orange-front.webp']}
add = []
els = S['helm']['els']
for i, e in enumerate(els):
    fs = HELM.get(e.get('html'))
    if not fs or e['type'] != 'text':
        continue
    desc = els[i + 1]
    cx, cy = e['x'] - 38, e['y'] - 8          # 카드 왼쪽 위
    if len(fs) == 1:
        e['w'] = desc['w'] = 190
        add.append(pic('helm', cx + 250, cy + 61, 150, 150, fs[0], step=e['step'], delay=0.2))
    else:
        e['w'] = desc['w'] = 228
        add.append(pic('helm', cx + 280, cy + 22, 112, 112, fs[0], step=e['step'], delay=0.2))
        add.append(pic('helm', cx + 280, cy + 142, 112, 112, fs[1], step=e['step'], delay=0.3))
put('helm', add)
for e in els:
    if e['id'] == 'kk':
        e['html'] = e['html'].rstrip() + ' · 그림은 우리 도감'
note('helm', '[견본] 01 · 03 · 04 카드와 마지막 카드(구급 흰색 · 주황)의 그림은 우리 도감의 헬멧 그림이다. 02 · 05 · 06 · 07 은 우리 도감에 같은 모양의 그림이 없어 비워 두었다(사이트 그림을 대신 싣지 않는다). 소방새매 로고는 앞에만 있다. ' + OURS)

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
