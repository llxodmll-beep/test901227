"""21쪽 「드론 한 바퀴」(2026-12-31 사용자 요청: 선착대장 해설집의 드론 방면 장면을 공장으로, 그 이상으로). 해 질 녘 · 젖은 바닥 · 파란 지붕 = 사용자가 준 영상의 느낌.
원점 = 불난 공장 가운데(40 × 24 m) · A = -y(주도로 · 주출입구) · B = -x(옆 공장 10 m) · C = +y(드럼통 적치장) · D = +x(빈터).
  <bpy 파이썬> orb21.py <나올 폴더> <장 번호 …|처음:끝:간격>     환경: PW PH SPP ZOOM=C(드럼통 당겨 찍기)  → orb_%04d.jpg + .npz(깊이) + .json(카메라)"""
import sys, os, math, random, json, time
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; E = os.environ.get
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats()
exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats(); exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); exec(open(H_ + '/trucks.py', encoding='utf8').read()); tmats()
os.environ.setdefault('HDQ', '1.1'); exec(open(H_ + '/people2.py', encoding='utf8').read()); exec(open(H_ + '/trucks2.py', encoding='utf8').read())
rn = random.Random(21)
def wipe(): [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
# ── 재질: 영상처럼 진한 파란 지붕 · 젖은 바닥 ──
def col(m, h, r=None, me=None):
    b = M[m].node_tree.nodes['Principled BSDF']; [M[m].node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value = lin(h)
    if r is not None: b.inputs['Roughness'].default_value = r
    if me is not None: b.inputs['Metallic'].default_value = me
def wet(m, h, lo=.10, hi=.55, sc=.16):
    t = M[m].node_tree; b = t.nodes['Principled BSDF']; N, L = t.nodes, t.links; [L.remove(l) for l in list(b.inputs['Base Color'].links) + list(b.inputs['Roughness'].links)]
    g = N.new('ShaderNodeNewGeometry'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .40; r.inputs['From Max'].default_value = .62; r.inputs['To Min'].default_value = lo; r.inputs['To Max'].default_value = hi; L.new(n.outputs['Fac'], r.inputs['Value']); L.new(r.outputs[0], b.inputs['Roughness'])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.6; n2.inputs['Detail'].default_value = 7; L.new(g.outputs['Position'], n2.inputs['Vector']); c = N.new('ShaderNodeValToRGB'); e = c.color_ramp.elements; q = lin(h); e[0].position = .3; e[0].color = tuple(v * .62 for v in q[:3]) + (1,); e[1].position = .72; e[1].color = tuple(v * 1.3 for v in q[:3]) + (1,); L.new(n2.outputs['Fac'], c.inputs[0]); L.new(c.outputs[0], b.inputs['Base Color'])
    n3 = N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 9; n3.inputs['Detail'].default_value = 4; L.new(g.outputs['Position'], n3.inputs['Vector']); u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .10; u.inputs['Distance'].default_value = .02; L.new(n3.outputs['Fac'], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal']); b.inputs['Specular IOR Level'].default_value = .7
wet('asph', '2B2F3A', .07, .42); wet('asph2', '2E323D', .08, .45); wet('cyard', '3A3E48', .10, .5); wet('pave', '6A6870', .2, .6, .3)
col('rBlue', '1657BE', .24, .35); col('wGray', '8B909A', .45, .2); col('rGray', '44506A', .35, .3); col('trim', '1C3F7E', .4); col('drumb', '1B57A8', .30, .35); col('drumr', 'B5231B', .32, .35); col('galv', 'AEB4BC', .28, .75)
for k, c, e in (('lit', 'FFB45A', 3.2), ('lit2', 'FFCF8A', 1.6), ('bulb', 'FFC27A', 26), ('firew', 'FF6A14', 5)): M[k] = mat(k, c, .4, 0, 0, e)
def win2(q, x, z, w, h, n=3, lit=None): win(q, x, z, w, h, n); q.box(x, -.158, z, w - .06, .012, h - .06, lit) if lit else None; [q.box(x - w / 2 + w * i / n, -.17, z, .05, .03, h, 'sash') for i in range(1, n)] if lit else None
LAMPS = []      # (x, y, z, 밖으로 dx, dy, 세기)
def wl(q, x, z=4.6, e=120): q.box(x, -.16, z, .42, .3, .16, 'trimg'); q.box(x, -.2, z - .10, .34, .22, .05, 'bulb'); p = q.T @ Vector((x, -.75, z - .25)); LAMPS.append((p, e))
def side_a(q):
    shut(q, -4, 7.4, 4.7, 'galv', .9); pdoor(q, 3.2); [win2(q, x, 5.3, 4.2, .9, 4, 'lit2') for x in (-16.4, -11.4)]; pdoor(q, -14.0, 'trimg'); [wl(q, x, 4.5) for x in (-18.6, -9.2, 1.2, 6.0, 18.4)]
    for x in (9.6, 14.4): q.box(x, -.06, 5.1, 3.7, .2, 2.2, 'sash'); q.box(x, -.14, 5.1, 3.4, .1, 1.9, 'firew'); q.box(x, -.3, 6.32, 4.0, .5, .06, 'trimg')
    [aircon(q, x, -.45, 0) for x in (-17.4, -15.9)]; q.pipe([(-8.6, .1, 3.8), (-8.6, -.7, 3.8), (-8.6, -.7, 9.0)], .24, 'galv')
def side_b(q): pdoor(q, -6.5); [win2(q, x, 5.2, 3.0, .9, 4, l) for x, l in ((-8, None), (0, 'lit2'), (7.6, None))]; [wl(q, x, 4.4) for x in (-9.6, 3.4)]; aircon(q, 8.6, -.45, 0); aircon(q, 7.2, -.45, 0); q.pipe([(4.8, .1, 3.4), (4.8, -.7, 3.4), (4.8, -.7, 9.4)], .24, 'galv')
def side_c(q):
    [win2(q, x, 5.4, 3.6, .9, 4, l) for x, l in ((-15.5, 'lit2'), (-9.5, None), (6.5, None), (13, 'lit2'))]; pdoor(q, 11.0, 'trimg'); shut(q, 5.2, 4.0, 3.8, 'galv', 0); [wl(q, x, 4.5, 170) for x in (-17.6, -8.4, 1.6, 9.2, 17.4)]; [aircon(q, x, -.45, 0) for x in (15.6, 17.0)]
    q.box(-10, -.12, 3.0, 3.8, .06, .95, 'redP')      # 위험 표지
def side_d(q): [win2(q, x, 5.2, 3.0, .9, 4, l) for x, l in ((-7.6, None), (0, None), (7.6, 'lit2'))]; pdoor(q, 4.0, 'doorb'); [wl(q, x, 4.4) for x in (-9.6, 6.4)]
SMK = (13.0, 0.0)
q = factory('main', 40, 24, H=7, wall='wWhite', roof='rBlue', tr='trim', seed=3, doors=(), rise=.2, plan=dict(s=side_a, w=side_b, n=side_c, e=side_d))
def soot(p):
    s = 0.
    if p.y < -11.2 and p.z < 7.4:
        for wx in (9.6, 14.4): s = max(s, max(0, 1 - abs(p.x - wx) / (2.3 + .25 * max(0, p.z - 5))) * min(1, max(0, (p.z - 5.6) / .8)) * 1.25)
        s = max(s, max(0, 1 - abs(p.x + 4) / 4.2) * min(1, max(0, (p.z - 4.2) / 1.2)) * .9)
    return min(1, s)
main = put(q.mesh('main', soot=soot))
# ── A방면 문 안: 벽을 실제로 뚫고 안을 세운다(2026-12-31 사용자 「입구 쪽이 사진 같다, 실제 내부 느낌 나게 입체감 있게」). 문 = x -7.7 ~ -.3 · 높이 4.24 ──
import bmesh
def hole(me, x0, x1, z1, y0=-12.55, y1=-11.3):
    b = bmesh.new(); b.from_mesh(me); inb = lambda f, e=0: y0 < f.calc_center_median().y < y1 and any(True for v in f.verts) and max(v.co.x for v in f.verts) > x0 + e and min(v.co.x for v in f.verts) < x1 - e and min(v.co.z for v in f.verts) < z1 - e
    for co, no in (((x0, 0, 0), (1, 0, 0)), ((x1, 0, 0), (1, 0, 0)), ((0, 0, z1), (0, 0, 1))):
        F_ = [f for f in b.faces if inb(f)]; bmesh.ops.bisect_plane(b, geom=F_ + list({e for f in F_ for e in f.edges}) + list({v for f in F_ for v in f.verts}), plane_co=co, plane_no=no)
    D_ = [f for f in b.faces if y0 < (c := f.calc_center_median()).y < y1 and x0 < c.x < x1 and c.z < z1]; D_ += [f for f in b.faces if f.calc_area() > 500 and f.calc_center_median().z < 1.5]; print('뚫은 면', len(D_)); bmesh.ops.delete(b, geom=D_, context='FACES'); b.to_mesh(me); b.free()
hole(main.data, -7.68, -.32, 4.2)
for k, c, ro, me_ in (('inFl', '6E6A66', .28, 0), ('rkB', '1D4FA0', .4, .3), ('rkO', 'E8641A', .42, .1), ('inW', '6B6A70', .7, 0)): M[k] = mat(k, c, ro, me_)
def rack(L, lv=(1.75, 3.45, 5.0)):
    """중량 선반 한 줄: 파란 기둥 · 주황 가로대. 길이는 +y 로"""
    q = MB(); n = max(1, round(L / 2.7)); p = L / n
    for i in range(n + 1):
        for s_ in (-.5, .5): q.box(s_, i * p, 2.8, .10, .09, 5.6, 'rkB'); q.box(s_, i * p, .02, .18, .18, .04, 'galvd')
        for z in range(5): q.box(0, i * p, .5 + z * 1.1, 1.0, .04, .05, 'rkB', None); q.pipe([(-.5, i * p, .5 + z * 1.1), (.5, i * p, 1.55 + z * 1.1)], .02, 'rkB', 6)
    for z in lv:
        for i in range(n):
            for s_ in (-.5, .5): q.box(s_, (i + .5) * p, z, .06, p - .09, .13, 'rkO')
            q.box(0, (i + .5) * p, z + .05, .98, p - .1, .02, 'galvd')
    return q.mesh('rack', .006, 1), n, p
q = MB(); q.box(-3, -1.8, .012, 21.6, 20.2, .02, 'inFl'); [q.box(x, -1.8, .026, .11, 20, .006, 'lineY') for x in (-5.95, -2.05)]; q.box(-13.9, -1.8, 3.4, .1, 20.2, 6.8, 'inW'); q.box(7.9, -1.8, 3.4, .1, 20.2, 6.8, 'inW'); q.box(-3, 8.3, 3.4, 21.8, .1, 6.8, 'inW'); put(q.mesh('inroom'))
LB = [load('box', i) for i in (11, 12, 13)] + [load('sack', 14)]; ri = random.Random(8); rk, rn_, rp = rack(16.2)
for x in (-7.05, -.95, -9.0, 1.0):
    put(rk, x, -11.0)
    for i in range(rn_):
        for z in (0, 1.82, 3.52):
            for d_ in (-.62, .62):
                if ri.random() < .90: put(ri.choice(LB), x + ri.uniform(-.04, .04), -11.0 + (i + .5) * rp + d_, z + .01, ri.choice((0, 90, 180, 270)) + ri.uniform(-4, 4), .92)
q = MB()      # 문 앞을 막은 무너진 상자 · 팔레트(작업자 2명이 이 뒤에 갇혔다)
for x, y, z, sx, sy, sz, a, b_ in ((-4.9, -10.75, .28, .62, .5, .5, 20, 6), (-4.2, -10.55, .30, .7, .55, .55, -14, 0), (-3.45, -10.8, .27, .6, .6, .5, 40, -8), (-2.8, -10.5, .29, .66, .5, .55, 8, 0), (-4.5, -10.55, .78, .6, .5, .46, 33, 14), (-3.6, -10.5, .80, .64, .52, .48, -22, -10), (-3.0, -11.2, .2, .5, .42, .38, 62, 0), (-5.5, -10.4, .24, .55, .5, .45, 75, 0)):
    o_ = q.T.copy(); q.T = o_ @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Rotation(math.radians(b_), 4, 'Y'); q.box(0, 0, 0, sx, sy, sz, 'boxB'); q.box(0, 0, 0, sx * 1.004, .07, sz * 1.004, 'tapeB'); q.T = o_
o_ = q.T.copy(); q.T = o_ @ Matrix.Translation((-2.35, -10.9, .55)) @ Matrix.Rotation(math.radians(58), 4, 'Y') @ Matrix.Rotation(.4, 4, 'Z'); pallet(q, 0, 0, 0); q.T = o_
M['boxB'] = mat('boxB', 'A8733F', .75); M['tapeB'] = mat('tapeB', 'D9B98A', .4); put(q.mesh('fallen', .008, 1)); put(forklift(), -5.0, -6.4, .02, 70)
t = text('화기엄금', 10.0, 12.35, 3.0, .74, M['whiteP'], (90, 0, 180), 0, .01)
# ── 둘레 공장(멀리까지) ──
FM = []
for i, (w, d, h, wa, ro) in enumerate(((34, 22, 6.2, 'wGray', 'rBlue'), (28, 20, 5.8, 'wWhite', 'rBlue'), (40, 22, 6.4, 'wGray', 'rGray'), (24, 18, 5.6, 'wWhite', 'rGray'))):
    def pl(q, r=random.Random(i * 9 + 1), hh=h):
        for k in range(-2, 3): win2(q, k * 5.2, hh - 1.5, 3.4, .85, 4, r.choice(('lit', 'lit2', 'lit2', None)))
        shut(q, -5 + r.random() * 3, 4.4, 3.8, 'galv', 0); pdoor(q, 5.5); wl(q, 1.2, 4.2, 0); wl(q, -9.5, 4.2, 0)
    q = factory('n%d' % i, w, d, H=h, wall=wa, roof=ro, tr='trim' if i % 2 else 'trimg', seed=i + 7, doors=(), plan=dict(s=pl, n=pl, e=pl, w=pl)); FM.append((q.mesh('n%d' % i), w, d))
def fp(i, x, y, rot=0): put(FM[i][0], x, y, 0, rot)
fp(3, -42.5, 1, 90); fp(1, -44, 34.5); fp(0, 2, 42.0); fp(1, 38, 43); fp(2, -4, -52); fp(1, 36, -51); fp(3, -42, -51)      # 옆 공장은 서쪽 10여 m
fp(0, 68, 8, 90); fp(3, 70, 44); fp(2, 74, -52)
for gx in range(-4, 5):
    for gy in range(-4, 5):
        x, y = gx * 44 + (gy % 2) * 9 + 4, gy * 34 + (6 if gy > 0 else -8)
        if abs(x) > 88 or abs(y) > 66: fp(rn.randrange(4), x, y, rn.choice((0, 0, 180)))
# ── 땅 · 길 · 빈터 ──
g = MB(); g.box(0, 0, -.32, 520, 420, .4, 'cyard'); g.box(0, -27, -.085, 520, 12, .06, 'asph'); g.box(56 + 1, 0, -.083, 0, 0, 0, 'asph')
for yy in (-20.2, -33.8): g.box(0, yy, -.05, 520, 1.6, .10, 'pave'); g.box(0, yy - .8 if yy > -25 else yy + .8, -.01, 520, .16, .2, 'kerb')
for i in range(-60, 61): g.box(i * 4, -27.4, -.05, 2.3, .16, .012, 'lineY')
[g.box(0, y, -.05, 520, .12, .012, 'lineW') for y in (-21.4, -32.6)]
g.box(35.5, 1, -.075, 28, 27, .06, 'asph2'); [g.box(23.6 + i * 2.7, s * 9.4 + 1, -.04, .1, 5, .012, 'lineW') for i in range(10) for s in (-1, 1)]      # D방면 빈터(차 · 사람 없음)
[g.box(35.5, y, -.04, 24.4, .1, .012, 'lineW') for y in (-10.9, 12.9)]
for x, y in ((-20, -25), (12, -30), (30, -24), (-26, 4), (26, 2)): g.tube((x, y, -.06), (x, y, -.045), .36, 'galvd', 24)
put(g.mesh('ground')); fe = fence(6); [put(fe, 49.8, -9.5 + i * 6, 0, 90) for i in range(5)]
# 전봇대 · 외등
up_ = upole(); [put(up_, x, -19.6) for x in (-34, 25.5, 58, -70)]
def lamp(x, y, dy=-1, e=900):
    q = MB(); q.tube((0, 0, 0), (0, 0, 7.2), .085, 'trimg', 12, .06); q.pipe([(0, 0, 7.0), (0, dy * .5, 7.5), (0, dy * 1.7, 7.6)], .05, 'trimg'); q.box(0, dy * 1.9, 7.56, .34, .75, .12, 'trimg'); q.box(0, dy * 1.9, 7.485, .26, .6, .03, 'bulb'); put(q.mesh('lamp'), x, y); LAMPS.append((Vector((x, y + dy * 1.9, 7.2)), e))
[lamp(x, -19.6, -1) for x in (-25, 22.4, 48)]; [lamp(x, -34.4, 1) for x in (-14, 14, -44, 42)]; lamp(21.6, 13.4, 1, 700); lamp(-24.6, 13, 1, 700); lamp(35, 13.8, -1, 800); lamp(0, 27.6, -1, 800); lamp(-14, 27.6, -1, 900)
# ── C방면 드럼통 적치장 ──
def drum(q, x, y, z, m, lie=0, dent=0):
    if lie: o_ = q.T.copy(); q.T = o_ @ Matrix.Translation((x, y, z + .30)) @ Matrix.Rotation(math.radians(lie), 4, 'Z') @ Matrix.Rotation(math.pi / 2, 4, 'Y'); x = y = 0; z = -.44
    q.tube((x, y, z), (x, y, z + .88), .286, m, 28); [q.tube((x, y, z + a), (x, y, z + a + .03), .302, m, 28) for a in (.0, .28, .57, .855)]; q.tube((x, y, z + .86), (x, y, z + .872), .262, 'galvd', 28); q.tube((x + .15, y, z + .87), (x + .15, y, z + .90), .035, 'galv', 12); q.tube((x - .17, y + .04, z + .87), (x - .17, y + .04, z + .89), .022, 'galv', 10)
    if not lie: q.tube((x, y, z + .345), (x, y, z + .53), .2885, 'yelP' if m == 'drumr' else 'whiteP', 28, cap=False)
    if lie: q.T = o_
q = MB(); r = random.Random(4)
for a in range(5):
    for b in range(2):
        px, py = 14.9 - a * 1.75, 13.6 + b * 1.5; pallet(q, px, py, 0); hi = 2 if (a + b) % 3 != 2 else 1; mm = r.choice(('drumb', 'drumb', 'drumr'))
        for k in range(hi):
            if k: pallet(q, px, py, 1.05)
            for i in (-1, 1):
                for j in (-1, 1): drum(q, px + i * .30, py + j * .30, .16 + k * 1.05, mm if r.random() < .85 else 'drumr')
for x, y, l in ((5.0, 14.6, 25), (4.2, 16.0, -40)): drum(q, x, y, 0, 'drumr' if x > 4.5 else 'drumb', l)
for x, y in ((5.6, 13.2), (6.3, 13.3), (5.9, 13.9)): drum(q, x, y, 0, 'drumb')
put(q.mesh('drums', .004, 1)); pm = pallets(9, 3); [put(pm, x, y, 0, a) for x, y, a in ((1.6, 13.7, 4), (.2, 13.9, -3))]; lb = load('box', 2); ls = load('sack', 3); [put(lb, x, y, 0, a) for x, y, a in ((-9.2, 14, 3), (-10.8, 14.1, -4), (-9.9, 15.7, 8))]; [put(ls, x, y) for x, y in ((-12.8, 14), (-14.3, 14.2))]; put(forklift(), -3.6, 18.5, 0, 35); put(container('cont2'), -17.0, 22.5, 0, 4); put(piperack(), -21.8 + 16, 24.6, 0, 0)
# B방면 골목: 팔레트 · 상자가 옆 공장까지 이어진다
[put(m_, x, y, 0, a) for m_, x, y, a in ((pm, -22.2, 3.2, 5), (lb, -22.3, 5.2, 0), (lb, -23.6, 5.0, 9), (ls, -30.4, 2.0, 0), (pm, -30.6, 4.4, 90))]
# A 앞 화단 · 나무
hd = hedge(5, 1); [place(hd, x, -13.1, 0) for x in (-17.2, 6.4, 12.4, 17.6)]; t1, t2 = tree(5.0, 1), tree(4.0, 5)
for x, y, m_ in ((-22, -14.4, t1), (19.6, -14.2, t2), (52.4, -6, t1), (52.6, 5, t2), (52.2, 13, t1), (-24, 21, t2), (21.8, 21, t1), (10, 28.3, t2), (-34, -36, t1), (4, -36.2, t2), (26, -36, t1), (56, -36, t2), (-56, -17, t1)): place(m_, x, y, 0, rn.uniform(0, 360))
# ── 출동 차량 · 대원(A방면) ──
fnR = next((globals()[n] for n in ('rescueT', 'resT', 'rescT', 'wreckerT') if n in globals()), None)
def car(fn, x, y, rot=0): return put(fn(), x, y, 0, rot)
car = lambda fn, x, y, rot=0, k=1.12: put(fn(), x, y, 0, rot, k)
car(pumpT, -16.0, -16.6); car(cmdT, -12.5, -23.9); car(rescT, -2.6, -23.9); car(busT, 8.6, -23.9)
at_ = lambda o, x, y, rot, k=1.22: put(o, x, y, 0, rot + 180, k);      # 대원 모형의 앞은 -x 라 180도 돌려야 rot 쪽을 본다(2026-12-31 크게 확대해 확인)
nz = person('crewM', 'noz', 1); br = person('crewM', 'brace', 4); c1 = person('cmdr', 'stand', 3)
at_(nz, -3.0, -16.6, 96); at_(br, -3.5, -18.0, 88); at_(nz, 9.9, -16.8, 84); at_(br, 9.55, -18.2, 84); at_(c1, 1.7, -18.6, 20); at_(c1, 3.5, -18.0, 200)      # 문 앞 1개 조 · 불난 창 앞 1개 조 · 선착대장과 지휘대장
POSE['wave'] = ((.10, .13), (-.05, -.13), (.06, .40, 1.60), (.14, .40, 1.84), (.05, -.33, 1.20), (.20, -.22, 1.08), .04); at_(person('work', 'wave', 21), -4.35, -9.15, -86); at_(person('work', 'help', 22), -3.35, -9.0, -98)      # 문 안에 갇힌 작업자 2명
cr, rs = person('crew', 'stand', 5), person('resc', 'stand', 6); [at_(rs if i > 1 else cr, -6.6 + i * 1.5, -21.2 + (i % 2) * .5, 80 + i * 14) for i in range(4)]      # 차에서 내려 대기하는 출동대
q = MB(); q.pipe([(-13.6, -15.1, .9), (-12.2, -14.7, .1), (-9, -16.0, .05), (-6, -19.4, .05), (-4.0, -19.7, .06), (-3.7, -18.4, 1.0), (-3.0, -17.0, 1.25)], .06, 'hose', 10); q.pipe([(-13.2, -15.1, .9), (-12, -15.2, .1), (-7, -17.6, .05), (0, -19.6, .05), (6, -19.8, .05), (9.0, -19.6, .06), (9.4, -18.4, 1.0), (9.9, -17.2, 1.25)], .06, 'hose', 10); put(q.mesh('hoses'))
# ── 빛: 해 질 녘 ──
s = bpy.context.scene; wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0]); e = rp.color_ramp.elements
e[0].position = 0; e[0].color = lin('C06A72'); e[1].position = .55; e[1].color = lin('24366E'); m_ = e.new(.16); m_.color = lin('6A5C94'); bg.inputs[1].default_value = float(E('SKY', .85))
def lt(kind, loc, en, c, size=.3, spec=1., tgt=None, ang=None):
    l = bpy.data.lights.new(kind, kind); l.energy = en; l.color = c; l.specular_factor = spec
    if kind != 'SUN': l.shadow_soft_size = size
    else: l.angle = size
    if ang: l.spot_size = math.radians(ang); l.spot_blend = .8
    o = bpy.data.objects.new(kind, l); s.collection.objects.link(o); o.location = loc
    if tgt is not None: o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
lt('SUN', (-40, 50, 60), 1.15, (.62, .72, 1), .25, .5, (0, 0, 0)); lt('SUN', (-60, -40, 26), .55, (1, .56, .46), .2, .4, (0, 0, 0))
for p, en in LAMPS:
    if en and abs(p.x) < 60 and abs(p.y) < 40: lt('POINT', p, en * 1.0, (1, .66, .34), .16, .8)
for x in (9.6, 14.4): lt('POINT', (x, -13.6, 5.2), 420, (1, .40, .10), .9, 1.)
for y, en in ((-9.6, 260), (-5.2, 230), (-.4, 200), (4.6, 160)): lt('POINT', (-4, y, 5.4), en, (1, .74, .46), .5, .12)      # 문 안 천장등
lt('POINT', (-3.7, -10.2, 1.3), 90, (1, .42, .12), .35, .1); [lt('POINT', (x, -11.55, 2.6), 55, (1, .72, .44), .3, .2) for x in (-7.2, -.8)]; lt('POINT', (-3.6, -3.0, 1.6), 420, (1, .34, .08), 1.0, .5); lt('POINT', (5.0, -4.5, 3.4), 520, (1, .36, .10), 1.2, .6); lt('SPOT', (-4, -9.5, 4.0), 420, (1, .60, .28), .8, .12, (-4, -19, 0), 95)
# ── 찍기 ──
sys.path.insert(0, H_); import orb21_path as OP
s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = int(E('SPP', 24)); cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 3; cy.diffuse_bounces = 1; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .06; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y = PW, PH = int(E('PW', 960)), int(E('PH', 540)); s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = float(E('EXP', .9))
vl = s.view_layers[0]; vl.use_pass_z = True; cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); s.collection.objects.link(cam); s.camera = cam; cd.lens = OP.LENS; cd.clip_end = 900
s.render.image_settings.media_type = 'MULTI_LAYER_IMAGE' if hasattr(s.render.image_settings, 'media_type') else s.render.image_settings.media_type; s.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth = '16'
if E('SAVE'): bpy.ops.wm.save_as_mainfile(filepath=E('SAVE')); print('저장', round(time.process_time())); sys.exit()
