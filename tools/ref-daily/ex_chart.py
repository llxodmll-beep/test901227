# 레퍼런스 059 · 062 · 064 — 숫자 표 옆에 그 숫자로 그린 그래프 붙이기 (2026-12-31 사용자 지시 「예시 붙이기」)
# 쓰는 법: python3 tools/ref-daily/ex_chart.py 059|062|064   교안 JSON 을 그 자리에서 고친다. 편마다 한 번만 돌린다.
# 그래프의 값은 그 장의 표 · 노트에 이미 있던 숫자 그대로다(새 숫자 없음).
import json, glob, sys

NUM = sys.argv[1]
P = glob.glob('taestep/decks/레퍼런스 %s*.json' % NUM)[0]
D = json.load(open(P, encoding='utf-8'))
S = {s['id']: s for s in D['slides']}
if any(e['id'].startswith('x-') for s in D['slides'] for e in s['els']):
    sys.exit('이미 붙어 있습니다 — 다시 돌리지 않습니다')

NAVY, ORG, MUTE, LINE, MID = '#0B1B33', '#E8590C', '#4A5A75', '#B8C2D3', '#7F93B2'
n = [0]


def nid(k):
    n[0] += 1
    return 'x-%s-%02d' % (k, n[0])


def rect(k, x, y, w, h, fill, **kw):
    e = {'id': nid(k), 'type': 'shape', 'shape': kw.pop('shape', 'rect'), 'x': x, 'y': y, 'w': w, 'h': h, 'fill': fill, 'radius': kw.pop('radius', 0), 'html': kw.pop('html', ''), 'fs': 24, 'color': kw.pop('color', '#FFFFFF'), 'weight': 800, 'pad': 0, 'anim': kw.pop('anim', 'fade'), 'dur': 0.45, 'rd': 0}
    e.update(kw)
    return e


def txt(k, x, y, w, h, html, fs=24, color=MUTE, weight=600, **kw):
    e = {'id': nid(k), 'type': 'text', 'x': x, 'y': y, 'w': w, 'h': h, 'html': html, 'fs': fs, 'color': color, 'weight': weight, 'align': kw.pop('align', 'center'), 'lh': 1.25, 'valign': 'middle', 'anim': 'fade', 'dur': 0.4, 'rd': 0}
    e.update(kw)
    return e


def add_step(key, els, note):
    """표는 그대로 두고(폭만 줄임) 그래프를 새 클릭 하나로 넣는다"""
    s = S[key]
    last = max(e.get('step') or 0 for e in s['els'])
    for e in s['els']:
        if e.get('step') == last:
            e['step'] = last + 1
    for e in els:
        e['step'] = last
    k = s['els'].index(next(e for e in s['els'] if e.get('html') == '시킬 말'))
    s['els'][k:k] = els
    s['notes'] = note + '\n' + (s.get('notes') or '').replace('1 표, 2 결론 띠', '1 표, 2 그래프, 3 결론 띠')
    return next(e for e in s['els'] if e['type'] == 'table')


if NUM == '059':
    rows = [('1995', 2, 17, 6), ('2004', 48, 12, 19), ('2009', 6, 167, 27), ('2017', 52, 117, 280), ('2022', 65, 232, 174), ('2026', 11, 163, 62)]
    tb = next(e for e in S['year']['els'] if e['type'] == 'table')
    assert [r[0] for r in tb['rows'][1:]] == [r[0] for r in rows] and [int(c) for c in tb['rows'][4][1:4]] == [52, 117, 280]
    els = [rect('year', 1060, 256, 24, 24, NAVY), txt('year', 1092, 250, 80, 36, '제정', align='left'),
           rect('year', 1190, 256, 24, 24, MID), txt('year', 1222, 250, 200, 36, '일부 · 전부개정', align='left'),
           rect('year', 1440, 256, 24, 24, ORG), txt('year', 1472, 250, 140, 36, '타법개정', align='left', color=ORG, weight=800)]
    K, BASE = 0.84, 750
    for i, (yr, a, b, c) in enumerate(rows):
        x = 1066 + 126 * i
        y = BASE
        gone = 4 if yr == '2026' else 0       # 표의 합계 240 = 236 + 폐지 4
        for v, col in ((a, NAVY), (b, MID), (c, ORG)) + (((gone, LINE),) if gone else ()):
            h = max(2, round(v * K))
            y -= h
            els.append(rect('year', x, y, 84, h, col, delay=round(0.15 + 0.1 * i, 2), anim='rise'))
        els.append(txt('year', x - 20, y - 40, 124, 36, str(a + b + c + gone), color=NAVY, weight=800, delay=round(0.3 + 0.1 * i, 2)))
        els.append(txt('year', x - 20, BASE + 8, 124, 36, yr, delay=round(0.15 + 0.1 * i, 2)))
    els.append(rect('year', 1050, BASE, 760, 2, MUTE))
    tb = add_step('year', els, '[견본] 오른쪽 그래프는 왼쪽 표의 여섯 해를 쌓은 막대로 그린 것이다(값은 표 그대로, 막대 위 숫자 = 표의 합계. 2026년 막대 맨 위의 옅은 회색 줄은 폐지 4건). 주황 = 타법개정. 여섯 해만 고른 것이라 해와 해 사이의 흐름으로 읽지 않는다.')
    tb.update(w=920, fs=24)

if NUM == '062':
    seg = [('바로 받기', 23, ORG, '#FFFFFF'), ('로그인 후', 6, '#F2B48A', NAVY), ('신청 · 승인', 25, NAVY, '#FFFFFF'), ('안심존', 3, MID, '#FFFFFF'), ('미확인', 2, LINE, NAVY)]
    assert sum(v for _, v, _, _ in seg) == 59
    tb = next(e for e in S['data']['els'] if e['type'] == 'table')
    assert tb['rows'][-1][1:] == ['59', '23', '25']
    els = [txt('data', 110, 722, 1700, 36, ' &nbsp;·&nbsp; '.join('%s <b>%d</b>' % (a, v) for a, v, _, _ in seg) + ' &nbsp;=&nbsp; <b>59</b>건', align='left', color=NAVY)]
    x = 110
    for i, (a, v, col, fg) in enumerate(seg):
        w = round(1700 * v / 59) if i < 4 else 110 + 1700 - x
        els.append(rect('data', x, 762, w - 3, 44, col, html=(str(v) if v >= 6 else ''), color=fg, delay=round(0.15 + 0.12 * i, 2), anim='wipe'))
        x += w
    tb = add_step('data', els, '[견본] 표 아래 띠는 전체 59건을 받는 길 다섯으로 나눈 것이다(바로 받기 23 · 로그인 후 6 · 신청 · 승인 25 · 안심존 3 · 미확인 2 — 이 노트의 [사실]과 같은 숫자). 주황 = 바로 받기.')
    tb.update(h=470, fs=24)

if NUM == '064':
    tb = next(e for e in S['case']['els'] if e['type'] == 'table')
    assert tb['rows'][-1] == ['합계', '20', '4', '4', '6', '6']
    kinds = [('운영', 4, ORG, None), ('시범 · 실증', 4, MUTE, None), ('개발', 6, LINE, None), ('추진 계획', 6, '#FFFFFF', MUTE)]
    els = []
    i = 0
    for name, cnt, col, stroke in kinds:
        for _ in range(cnt):
            kw = dict(stroke=stroke, sw=3) if stroke else {}
            els.append(rect('case', 1262 + (i % 5) * 104, 262 + (i // 5) * 104, 80, 80, col, shape='ellipse', delay=round(0.1 + 0.04 * i, 2), anim='pop', **kw))
            i += 1
    for j, (name, cnt, col, stroke) in enumerate(kinds):
        kw = dict(stroke=stroke, sw=3) if stroke else {}
        els.append(rect('case', 1262 + 262 * (j % 2), 700 + 50 * (j // 2), 28, 28, col, shape='ellipse', **kw))
        els.append(txt('case', 1300 + 262 * (j % 2), 694 + 50 * (j // 2), 220, 40, '%s %d' % (name, cnt), align='left', color=(ORG if j == 0 else NAVY), weight=(800 if j == 0 else 600)))
    tb = add_step('case', els, '[견본] 오른쪽 점 스무 개 = 사례 스무 건(표의 합계 줄 그대로 — 운영 4 · 시범 실증 4 · 개발 6 · 추진 계획 6). 꽉 찬 주황 = 운영 중, 빈 원 = 아직 계획. 건수는 받은 쪽의 카드 머리를 우리가 센 값이다.')
    tb.update(w=1100, fs=24)

json.dump(D, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', NUM, sum(1 for s in D['slides'] for e in s['els'] if e['id'].startswith('x-')), '요소')
