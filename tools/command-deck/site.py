"""공장 화재 현장 배치(지휘대장 교안 · 가상 현장) — 미터 단위 배치와 자동 점검. x = 동쪽, y = 북쪽, 불난 공장의 남서 모서리가 (0, 0).
쓰는 법: python3 tools/command-deck/site.py <나올 폴더>  → 장면마다 배치도 html + 점검 결과(하나라도 어긋나면 끝 코드 1)
[근거] 대기 1단계 = 100여 m 떨어진 이면도로, 대기 2단계 = 지휘관이 정한 자원대기소(현장지휘론 276~277쪽) · 지휘소 = 두 방면이 보이는 대각선의 안전한 곳, 제1 · 제2통제선 사이(286~287쪽)
  의료소 = 구급차 접근이 쉽고 유독가스에서 안전한 곳(긴급구조현장지휘규칙 제20조) · 방수포 1,800, 소화전 700~800 L/min(295쪽)
붕괴 우려 철수 거리 = 건물 높이의 1.5배 이상(SOP 205 · 2027년판) → 용마루 9.4m 기준
[가정 — 확인 필요] 차량 치수, 방수포 유효 거리 45m, 물탱크 6,000L 는 국내 공식 근거를 찾지 못해 넉넉히 잡은 값이다."""
import sys, math, json
from shapely.geometry import box, Point, LineString, Polygon
from shapely.ops import unary_union
from shapely import affinity
H = 7.0; RIDGE = H + 12 * .2; CLR = 1.5 * RIDGE; REACH = 45; TURN = 9.0
F = box(0, 0, 40, 24)
BLD = {'옆 공장': box(-38, 0, -10, 24), '뒤 공장 1': box(-38, 34, -6, 58), '뒤 공장 2': box(-2, 34, 36, 58), '뒤 공장 3': box(40, 34, 78, 58), '길 건너 공장 1': box(-2, -44, 36, -20), '길 건너 공장 2': box(40, -44, 78, -20),
       '서쪽 공장 1': box(-116, 0, -84, 24), '서쪽 공장 2': box(-80, 0, -48, 24), '서쪽 공장 3': box(-116, -44, -84, -20), '동쪽 공장 1': box(88, 0, 118, 24), '동쪽 공장 2': box(88, -44, 118, -20), '동쪽 공장 3': box(88, 34, 118, 58), '끝 공장 1': box(-156, 0, -128, 24), '끝 공장 2': box(-156, 34, -128, 58), '끝 공장 3': box(-156, -44, -128, -20)}
ROAD = {'앞길': box(-160, -17, 122, -3), 'B골목': box(-10, -3, 0, 24), '뒷길': box(-160, 24, 122, 34), '서쪽 길': box(-48, -60, -38, 74), '동쪽 길': box(78, -60, 88, 74), '이면도로': box(-128, -60, -116, 74)}
LOT = {'지휘소 자리': box(-36, -44, -5, -17), '의료소 자리': box(-82, -46, -48, -17), '자원대기소': box(-112, 34, -48, 70)}
DLOT = box(40, 0, 78, 24)
HYD = {'소화전 1': (-37, -18.4), '소화전 2': (76.8, -1.4), '소화전 3': (-49.2, -1.4), '소화전 4': (89, -1.4)}
L1 = box(-37, -19.6, 77.6, 33.6); L2 = box(-134, -50, 100, 72)
SZ = {'펌프차': (8.5, 2.5, 2.5), '물탱크차': (10, 2.5, 2.5), '고가사다리차': (13.4, 2.5, 6), '굴절사다리차': (11.5, 2.5, 5.5), '소형사다리차': (8, 2.4, 4.4), '무인방수탑차': (12, 2.5, 4), '구급차': (6, 2.1, 2.1), '지휘차': (6, 2.1, 2.1), '구조공작차': (9, 2.5, 2.5), '구조버스': (7.1, 2.1, 2.1), '생활안전차': (6, 2.1, 2.1)}   # 길이 · 폭 · 펼친 폭
def V(k, x, y, a=0, n=''):
    L, w, o = SZ[k]; r = lambda q: affinity.rotate(affinity.translate(box(-L / 2, -q / 2, L / 2, q / 2), x, y), a, origin=(x, y)); return dict(k=k, n=n or k, x=x, y=y, a=a, g=r(o), body=r(w))
W1 = [V('펌프차', -119, 40 + i * 11, 90, '대기 %d' % (i + 1)) for i in range(3)]                       # 대기 1단계: 이면도로 한쪽 줄
MED = [V('구급차', -56, -24 - i * 5, 0, '구급 %d' % (i + 1)) for i in range(4)]
SLOT = [V('펌프차' if i % 3 == 0 else '물탱크차' if i % 3 == 1 else '구조공작차', x, y, 90, '예비 %d' % (i + 1)) for i, (x, y) in enumerate([(-105 + q * 8, r) for r in (61.5, 41.5) for q in range(6)])]
TENT = {'임시의료소': box(-80, -44, -68, -34), '분류': box(-80, -31, -70, -23)}
CP = (-13, -25); CPT = {'현장지휘소': box(-17, -29, -11, -23)}
HQ = V('지휘차', -26, -26, 0); LIFE = V('생활안전차', -29, -33, 0)      # 생활안전대 도착 뒤 드론 운용(사용자 결정 2026-12-29)
PAD = {'드론 이착륙장': box(-22, -42, -16, -36), '상황판단회의 자리': box(-23, -33.5, -12, -30)}
SP = [V('고가사다리차', 56, -13.8, 0), V('소형사다리차', -9.7, -15.2, 0), V('굴절사다리차', -20, 29.2, 0), V('무인방수탑차', 59.7, 30, 0)]
TK = [V('물탱크차', 70, -15, 0, '물탱크 A'), V('물탱크차', -23, -15, 0, '물탱크 B'), V('물탱크차', -34, 28.5, 0, '물탱크 C'), V('물탱크차', 72.4, 30, 0, '물탱크 탑차')]
JET = {'고가사다리차': [(38, 0), (37, -20)], '소형사다리차': [(-1, 12), (-9.9, 12)], '굴절사다리차': [(0, 24), (-4, 34)], '무인방수탑차': [(38, 24), (45, 34)]}
P1 = V('펌프차', 0, -8.6, 0, '1선 펌프'); T1 = V('물탱크차', -11.5, -8.6, 0, '중요탱크')
SC = {'1 공격전략': dict(v=[P1, T1, V('구조공작차', -14.5, -13.9, 0), V('구조버스', -24, -13.9, 0), V('지휘차', 7, -15.2, 0)] + W1, area={}, fire=1),
      '2 확대와 철수': dict(v=[V('펌프차', -30, -8.6, 0, '1선 펌프'), T1, HQ, LIFE] + W1 + MED[:2], area={**CPT, **TENT, **PAD}, fire=2, skip=('T1',)),
      '3 방어전략': dict(v=SP + TK + [HQ, LIFE] + MED + SLOT, area={**CPT, **TENT, **PAD}, fire=3)}
PARK = [V('펌프차', -54, -5.2, 0, '1선 펌프(철수)'), V('구조공작차', -65, -5.2, 0), V('구조버스', -75, -5.2, 0)]      # 전원 탈출 뒤 물러난 자리
SC['2 확대와 철수']['v'][0] = PARK[0]; SC['2 확대와 철수']['v'] += PARK[1:]; SC['3 방어전략']['v'] += PARK
SC['2 확대와 철수']['v'][1] = V('물탱크차', -30, -14.6, 0, '중요탱크')
RT = {'앞길 서쪽 → 이면도로 → 자원대기소': [(-60, -10), (-122, -10), (-122, 29), (-80, 29)], '자원대기소 → 뒷길 → C방면': [(-80, 29), (-24, 29)], '자원대기소 → 서쪽 길 → 앞길 → A · B방면': [(-80, 29), (-43, 29), (-43, -11), (-30, -11)],
      '물탱크 순환(서쪽)': [(-24, -11), (-43, -11), (-43, 29), (-122, 29), (-122, -10), (-60, -10)], '물탱크 순환(동쪽)': [(70, -10), (83, -10), (83, 29), (105, 29)], '구급차 이송(의료소 → 바깥)': [(-52, -10), (-122, -10), (-122, -50)]}
def rounded(P, r=TURN):
    out = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        u = lambda p, q: ((q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q)); d1, d2 = u(b, a), u(b, c)
        s, e = (b[0] + d1[0] * r, b[1] + d1[1] * r), (b[0] + d2[0] * r, b[1] + d2[1] * r); o = (b[0] + (d1[0] + d2[0]) * r, b[1] + (d1[1] + d2[1]) * r); a0 = math.atan2(s[1] - o[1], s[0] - o[0]); a1 = math.atan2(e[1] - o[1], e[0] - o[0]); da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [(o[0] + r * math.cos(a0 + da * i / 12), o[1] + r * math.sin(a0 + da * i / 12)) for i in range(13)]
    return LineString(out + [P[-1]])
def swept(P, L=13.4, w=2.5):
    l = rounded(P); g = []; s = 0
    while s <= l.length:
        p, q = l.interpolate(max(0, s - .4)), l.interpolate(min(l.length, s + .4)); c = l.interpolate(s); g.append(affinity.rotate(box(c.x - L / 2, c.y - w / 2, c.x + L / 2, c.y + w / 2), math.degrees(math.atan2(q.y - p.y, q.x - p.x)), origin=c)); s += 1.5
    return unary_union(g)
R_ = []; ok = lambda sc, n, c, d='': R_.append((sc, n, bool(c), d))
def check():
    solid = unary_union([F] + list(BLD.values())); paved = unary_union(list(ROAD.values()) + list(LOT.values()) + [box(-160, -20, 122, 0)]).buffer(.01)
    for (a, p) in list(BLD.items()):
        for b, q in list(BLD.items()) + [('불난 공장', F)]:
            if a < b: ok('바탕', a + ' ↔ ' + b, p.intersection(q).area < .01)
        ok('바탕', a + ' 이 길 · 빈터를 막지 않음', all(p.intersection(r).area < .01 for r in list(ROAD.values()) + list(LOT.values()) + [DLOT]))
    for n, h in HYD.items(): ok('바탕', n + ' 이 차도 · 건물 밖', not solid.contains(Point(h)) and not any(r.contains(Point(h)) for r in ROAD.values()))
    for s, d in SC.items():
        vs = d['v']
        for i, a in enumerate(vs):
            ok(s, a['n'] + ': 길 · 터 안', paved.contains(a['g']), '%.1f㎡ 벗어남' % a['g'].difference(paved).area)
            for b in vs[i + 1:]: ok(s, a['n'] + ' ↔ ' + b['n'], a['g'].distance(b['g']) > .6, '%.1fm' % a['g'].distance(b['g']))
            for n, t in d['area'].items(): ok(s, a['n'] + ' ↔ ' + n, a['g'].distance(t) > 1, '%.1fm' % a['g'].distance(t))
            for n, h in HYD.items(): ok(s, a['n'] + ' 이 ' + n + ' 을 막지 않음', a['g'].distance(Point(h)) > 1.5, '%.1fm' % a['g'].distance(Point(h)))
            if d['fire'] >= 2: ok(s, a['n'] + ': 붕괴 위험 거리 밖', a['g'].distance(F) >= CLR, '%.1fm (기준 %.1fm)' % (a['g'].distance(F), CLR))
            if d['fire'] == 3: ok(s, a['n'] + ': D방면을 비움', a['g'].distance(DLOT) > 1, '%.1fm' % a['g'].distance(DLOT))
        for n, t in d['area'].items(): ok(s, n + ': 제1통제선 밖 · 제2통제선 안', t.intersection(L1).area < .01 and L2.contains(t)); ok(s, n + ': 불에서 25m 넘게', t.distance(F) > 25, '%.0fm' % t.distance(F))
    for v in W1: q = v['g'].distance(F); ok('대기 1단계', v['n'] + ': 100여 m · 이면도로', 100 <= q <= 150 and ROAD['이면도로'].contains(v['g']), '%.0fm' % q)
    lane = box(-128, 34, -121, 74); ok('대기 1단계', '옆으로 한 대가 지나갈 폭(3.5m)', all(v['g'].distance(LineString([(-128, 30), (-128, 74)])) >= 3.5 for v in W1), '%.1fm' % min(v['g'].distance(LineString([(-128, 30), (-128, 74)])) for v in W1))
    ok('대기 2단계', '예비 차량 12대 자리', len(SLOT) >= 12 and all(LOT['자원대기소'].contains(v['g']) for v in SLOT)); r1, r2 = [min(b['g'].bounds[1] for b in SLOT[:6]), max(b['g'].bounds[3] for b in SLOT[6:])]; ok('대기 2단계', '두 줄 사이 통로 8m 넘게(빼내기)', r1 - r2 >= 8, '%.1fm' % (r1 - r2))
    for nm, q in (('A면', [(x, -.05) for x in range(1, 40, 3)]), ('B면', [(-.05, y) for y in range(1, 24, 3)])): c = sum(not LineString([CP, t]).intersects(solid) for t in q); ok('현장지휘소', nm + ' 이 보임', c == len(q), '%d/%d 지점' % (c, len(q)))
    ok('현장지휘소', '바람 위쪽(연기는 동쪽 D방면으로)', CP[0] < 0)
    ok('임시의료소', '구급차가 길에 바로 닿음', all(v['g'].distance(ROAD['서쪽 길']) < 8 for v in MED), '%.1fm' % max(v['g'].distance(ROAD['서쪽 길']) for v in MED)); ok('임시의료소', '지휘소와 따로 30m 넘게', TENT['분류'].distance(CPT['현장지휘소']) > 30, '%.0fm' % TENT['분류'].distance(CPT['현장지휘소']))
    for v in SP:
        for t in JET[v['k']]:
            l = LineString([(v['x'], v['y']), t]); sh = LineString([l.interpolate(0), l.interpolate(max(0, l.length - .3))]); ok('방수', v['k'] + ' → (%g, %g)' % t, l.length <= REACH and not sh.intersects(solid), '%.0fm' % l.length)
    st = unary_union([v['g'] for v in SC['3 방어전략']['v']]); road = unary_union(list(ROAD.values()) + [box(-160, -20, 122, 0)]).buffer(.01)
    for n, p in RT.items(): g = swept(p); ok('차량 길', n + ': 큰 차가 돌아 나감', road.contains(g), '%.1f㎡ 벗어남' % g.difference(road).area)
    for n in ('자원대기소 → 서쪽 길 → 앞길 → A · B방면', '물탱크 순환(서쪽)', '물탱크 순환(동쪽)', '구급차 이송(의료소 → 바깥)'): g = swept(RT[n]); ok('차량 길', n + ': 세워 둔 차에 안 닿음', g.intersection(st).area < .01, '%.1f㎡ 겹침' % g.intersection(st).area); ok('차량 길', n + ': 붕괴 위험 거리 밖', g.distance(F) >= CLR, '%.1fm' % g.distance(F))
    e = swept([(0, -8.6), (-30, -8.6)], 8.5); ok('철수', '1선 펌프가 막힘 없이 물러남', not e.intersects(solid) and road.contains(e))
    ok('용수', '소화전 2개소 이상', len(HYD) >= 2, '%d개소' % len(HYD))
def svg(s):
    d = SC[s]; sx = lambda x: (x + 162) * 6.6; sy = lambda y: (78 - y) * 6.6; o = []
    def pg(g, f, st='none', sw=0, ex=''): o.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>' % (''.join('M' + 'L'.join('%.1f %.1f' % (sx(x), sy(y)) for x, y in q.exterior.coords) + 'z' for q in ([g] if g.geom_type == 'Polygon' else g.geoms)), f, st, sw, ex))
    def tx(x, y, t, c='#ECE9E2', z=21, w=600, a='middle'): o.append('<text x="%.1f" y="%.1f" fill="%s" font-size="%d" font-weight="%d" text-anchor="%s" dominant-baseline="central">%s</text>' % (sx(x), sy(y), c, z, w, a, t))
    for g in ROAD.values(): pg(g, '#33363a')
    for n, g in LOT.items(): pg(g, '#2b3d38' if n != '지휘소 자리' else '#2b3346')
    for g in BLD.values(): pg(g, '#55595f')
    pg(DLOT, '#241f1c', '#EE8F49', 3, 'stroke-dasharray="10 8"'); pg(F, {1: '#7d3a1e', 2: '#a8380f', 3: '#c2410c'}[d['fire']])
    if d['fire'] >= 2: pg(F.buffer(CLR, join_style=2), 'none', '#F2705F', 2, 'stroke-dasharray="4 6"')
    if d['fire'] == 3: pg(L1, 'none', '#F2C14E', 3, 'stroke-dasharray="14 6"'); pg(L2, 'none', '#9aa7b8', 3, 'stroke-dasharray="14 6"'); tx(-10, 31, '', '#fff')
    for n, (x, y) in HYD.items(): o.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#E5484D" stroke="#fff" stroke-width="2"/>' % (sx(x), sy(y)))
    for n, g in d['area'].items(): pg(g, '#ECE9E2'); c = g.centroid; tx(c.x, c.y, n, '#17181A', 17, 700) if n != '현장지휘소' else tx(c.x, g.bounds[1] - 2.6, n, '#ECE9E2', 20)
    if d['fire'] == 3:
        for v in SP:
            for t in JET[v['k']]: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#6BB3F2" stroke-width="5" marker-end="url(#m)"/>' % (sx(v['x']), sy(v['y']), sx(t[0]), sy(t[1])))
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#EE8F49" stroke-width="12" marker-end="url(#o)"/>' % (sx(41), sy(12), sx(50), sy(12)))
    C = {'물탱크차': '#9fb4c7', '구급차': '#d9e85c', '지휘차': '#5b9be0'}
    for v in d['v']:
        if v['k'] in ('고가사다리차', '굴절사다리차', '소형사다리차', '무인방수탑차'): pg(v['g'], 'rgba(238,143,73,.25)', '#EE8F49', 1.5)
        pg(v['body'], C.get(v['k'], '#EE8F49'), '#17181A', 1)
    tx(20, 12, '불난 공장', '#fff', 30, 800); tx(65, 17 if d['fire'] == 3 else 12, 'D방면 · 빈터', '#EE8F49', 24, 800); tx(-24, 12, '옆 공장', z=24); tx(17, 46, '뒤 공장', z=24); tx(17, -32, '길 건너 공장', z=24); tx(33, -1.5, 'A', z=26, w=800); tx(-3, 20, 'B', z=26, w=800); tx(20, 26, 'C', z=26, w=800)
    if d['fire'] < 3: tx(-110, 52, '대기 1단계 (이면도로)', a='start'); tx(-80, 60, '', '#fff')
    else: tx(-83, 51.5, '대기 2단계 · 자원대기소', z=24, w=800); tx(-65, -21, '구급차 대기', z=20); tx(-14, 38, '', '#fff')
    if d['fire'] == 3:
        for t, x, y in (('고가사다리차 + 물탱크차', 36, -22.5), ('소형사다리차 + 물탱크차', -22, -5.5), ('굴절사다리차 + 물탱크차', -22, 36.5), ('무인방수탑차 + 물탱크차', 60, 36.5)): tx(x, y, t, '#F6C79B', 21, 700)
        tx(-20, -47, '제1통제선 = 노랑 · 제2통제선 = 회색 · 붉은 점선 = 붕괴 위험 거리 %.1fm(가정)' % CLR, '#B9B4AA', 20, 500, 'start')
    o += ['<g stroke="#ECE9E2" stroke-width="3"><path d="M%.1f %.1fh%.1f" /></g>' % (sx(92), sy(-54), 20 * 6.6)]; tx(102, -57, '20m', z=20)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1875 930" width="1875" height="930"><defs><marker id="m" markerWidth="4" markerHeight="4" refX="2.6" refY="2" orient="auto"><path d="M0 0L4 2L0 4z" fill="#6BB3F2"/></marker><marker id="o" markerWidth="3" markerHeight="3" refX="1" refY="1.5" orient="auto"><path d="M0 0L3 1.5L0 3z" fill="#EE8F49"/></marker></defs>' + ''.join(o) + '</svg>'
if __name__ == '__main__':
    out = sys.argv[1]; check(); bad = [r for r in R_ if not r[2]]
    for s in SC: open('%s/%s.html' % (out, s[0]), 'w', encoding='utf8').write('<meta charset=utf-8><style>body{margin:0;background:#17181A;font-family:Pretendard,sans-serif;color:#ECE9E2}h1{font-size:38px;margin:18px 30px 6px}</style><h1>장면 %s</h1>%s' % (s, svg(s)))
    print('점검 %d개 · 통과 %d개 · 어긋남 %d개' % (len(R_), len(R_) - len(bad), len(bad))); [print('  X', *r[:2], r[3]) for r in bad]; sys.exit(bool(bad))
