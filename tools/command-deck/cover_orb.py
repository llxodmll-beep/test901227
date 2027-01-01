"""표지(2쪽) 모니터 속 드론 영상(2027-01-02 사용자 요청: 드론이 현장을 한 바퀴 돌며 찍는 화면). 표지 그림과 같은 현장을 입체로: 긴 공장 · 앞 고가사다리차 · 왼쪽 굴절사다리차 · 뒤 무인방수탑차 · 물탱크차 둘 · 오른쪽은 비움.
원점 = 공장 가운데(44 × 20 m) · 앞 = -y · 왼쪽 = -x.   <bpy 파이썬> cover_orb.py <나올 폴더> 처음 끝 간격    → %04d.png + cam.json. 불 · 연기 · 물줄기는 cover_live.py 가 얹는다"""
import sys, os, math, random, json
import numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; E = os.environ.get
D_ = H_ + '/../firstin-deck/town'; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read()); reset(); mats()
exec(open(D_ + '/mini3d.py', encoding='utf8').read())
try: mats()
except Exception as e: print('mats', e)
K = {}; exec(open(H_ + '/kit.py', encoding='utf8').read()); kmats(); exec(open(H_ + '/people.py', encoding='utf8').read()); pmats(); exec(open(H_ + '/trucks.py', encoding='utf8').read()); tmats()
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def col(m, h, r=None):
    b = M[m].node_tree.nodes['Principled BSDF']; [M[m].node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value = lin(h)
    if r is not None: b.inputs['Roughness'].default_value = r
col('rBlue', '2F62C4', .45); col('asph', '2A2F42', .22); col('rdB', 'E8541A'); col('orB', 'E8541A')
burnt = lambda p: min(math.hypot((p.x - a) / 1.35, p.y - b) - r for a, b, r in ((-2., 1., 3.6), (6., -1., 3.2), (13.5, .5, 2.2))) + .35 * math.sin(p.x * 1.7) * math.cos(p.y * 1.3)
q = factory('main', 44, 20, H=7., wall='wGray', roof='rBlue', tr='trim', seed=3, burnt=burnt, doors=(('s', .5, 6., 4.6, .9),)); put(q.mesh('main'))
# ── 둘레: 산업단지(출동 영상 · 21쪽과 같은 짜임). 도로 · 공장과 창고(지붕 색 섞음) · 세워 둔 차 · 컨테이너 · 가로수 · 외등. 오른쪽(D방면)은 빈터
import textwrap; _a = open(H_ + '/anim.py', encoding='utf8').read(); _i = _a.index('    import ast; src_'); _j = _a.index('\n', _a.index('CR = [nose(')); R = math.radians; S = bpy.context.scene; exec(textwrap.dedent(_a[_i:_j]))
def tone(k, src, h, e=None):
    m = M[src].copy(); m.name = k; M[k] = m; b = m.node_tree.nodes['Principled BSDF']; [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value = lin(h)
    if e: b.inputs['Emission Color'].default_value = lin(h); b.inputs['Emission Strength'].default_value = e
for k, h in (('rA', 'B2533E'), ('rB', '4E8A6C'), ('rC', '66789C'), ('rD', 'B5A78F'), ('rE', '7C828C'), ('rG', '3E7C98'), ('rH', '8E5F4E')): tone(k, 'rGray', h)
for k, h in (('wA', 'E4D6BC'), ('wB', 'B9C7CE'), ('wC', 'D9DAD6'), ('wD', 'C98F6C'), ('wE', '9FB3A2')): tone(k, 'wWhite', h)
tone('road', 'asph', '20242F'); tone('yard', 'asph', '4A4D58'); tone('lot', 'asph', '3A3F44'); tone('walk', 'asph', '777A82'); tone('glow', 'whiteP', 'FFC45A', 2.2); tone('bulb_', 'whiteP', 'FFD9A0', 5.); tone('sky_', 'whiteP', 'C9D6E2')
rn = random.Random(4); FM = []
for i, (w, d, h, wa, ro, rd) in enumerate(((34, 21, 6.6, 'wA', 'rA', 'x'), (28, 20, 7.4, 'wB', 'rB', 'x'), (38, 22, 6.2, 'wC', 'rC', 'x'), (26, 19, 5.8, 'wD', 'rE', 'y'), (32, 21, 7.0, 'wE', 'rG', 'x'), (30, 20, 6.4, 'wC', 'rD', 'x'), (24, 20, 7.8, 'wB', 'rH', 'y'))):
    q = factory('n%d' % i, w, d, H=h, wall=wa, roof=ro, tr=('trim', 'trimg')[i % 2], seed=i * 7 + 4, ridge=rd, doors=(('s', .3, 5., 4.4), ('s', .72, 4.6, 4.2), ('n', .5, 5., 4.4)))
    for s_ in (-1, 1):      # 불 켜진 창 · 지붕 채광판
        for k in range(-2, 3):
            if rn.random() < .5: q.box(k * w / 6, s_ * (d / 2 + .09), h - 1.5, 2.5, .05, .8, 'glow')
    me = q.mesh('n%d' % i); FM.append((me, w, d, h))
def fp(i, x, y, rot=0): put(FM[i % 7][0], x, y, 0, rot)
g = MB(); g.box(0, 0, -.35, 1400, 1400, .4, 'yard'); Yf, Yb, Xl, Xr = -39., 41., -57., 78.      # 앞길 · 뒷길 · 왼길 · 오른길(가운데 선)
for y in (Yf, Yb, Yf - 66, Yb + 66): g.box(0, y, -.13, 620, 12, .06, 'road'); [g.box(i * 5., y, -.09, 2.6, .28, .012, 'lineY') for i in range(-50, 51)]; [g.box(0, y + s_ * 5.6, -.09, 620, .2, .012, 'lineW') for s_ in (-1, 1)]; [g.box(0, y + s_ * 7.1, -.10, 620, 1.9, .14, 'walk') for s_ in (-1, 1)]
for x in (Xl, Xr, Xl - 78, Xr + 82): g.box(x, 0, -.118, 11, 620, .06, 'road'); [g.box(x, i * 5., -.078, .28, 2.6, .012, 'lineY') for i in range(-50, 51)]
for y in (Yf, Yb):
    for x in (Xl, Xr):      # 건널목
        for s_ in (-1, 1): [g.box(x + s_ * 8.2, y - 4.6 + k * 1.15, -.066, 3., .6, .012, 'lineW') for k in range(9)]; [g.box(x - 4.6 + k * 1.15, y + s_ * 9.2, -.066, .6, 3., .012, 'lineW') for k in range(9)]
g.box(2, 1, -.12, 104, 66, .06, 'asph'); g.box(47.5, 1, -.10, 46, 60, .06, 'lot'); [g.box(27.5 + i * 3., s_ * 12 + 1, -.06, .16, 6.4, .012, 'lineW') for i in range(14) for s_ in (-1, 1)]; put(g.mesh('ground'))      # 현장 마당 · 오른쪽 빈터(주차 칸만)
# 현장 바로 둘레는 정해 놓고, 그 밖은 줄 맞춰 채운다
for i, x, y, rot in ((0, -30, -58, 0), (4, 8, -58, 0), (1, 44, -58, 0), (2, -28, 60, 180), (3, 7, 60, 180), (5, 42, 60, 180), (6, -77, -14, 90), (1, -77, 18, 90), (3, 98, -16, 90), (0, 98, 18, 90)): fp(i, x, y, rot)
for gy, y in enumerate((-58, 60, -84, 86, -126, 128, -152, 154, -14, 18, -194, 196)):
    for gx in range(-6, 7):
        x = gx * 39 + (gy % 3) * 5; near = y in (-58, 60) and -52 < x < 64 or abs(y) < 30 and -96 < x < 118
        if near or min(abs(x - v) for v in (Xl, Xr, Xl - 78, Xr + 82)) < 23: continue
        fp(rn.randrange(7), x, y, 180 * (gy % 2))
CAR, n_ = [], 0
for y, s_, rot in ((Yf, 1, 90), (Yf, -1, -90), (Yb, 1, 90), (Yb, -1, -90)):      # 길가에 세운 차(출동로 쪽 앞은 비운다)
    for k in range(-16, 17):
        x = k * 7.1 + rn.uniform(-.5, .5)
        if min(abs(x - v) for v in (Xl, Xr)) < 13 or rn.random() < .28 or (y == Yf and s_ == 1 and -50 < x < 44): continue
        put(CR[(n_ * 3 + 1) % 7], x, y + s_ * 4.5, -.1, rot + rn.uniform(-1.5, 1.5)); n_ += 1
for x, s_, rot in ((Xl, -1, 0), (Xr, 1, 180), (Xl, 1, 180)):
    for k in range(-9, 10):
        y = k * 7.3 + rn.uniform(-.5, .5)
        if min(abs(y - v) for v in (Yf, Yb)) < 14 or rn.random() < .34 or (x == Xl and s_ == 1 and abs(y) < 32): continue
        put(CR[(n_ * 5 + 2) % 7], x + s_ * 4.1, y, -.08, rot); n_ += 1
TT = [tree(5.2, 1), tree(4.4, 5), tree(4.8, 9)]
for k in range(-20, 21):
    for y in (Yf - 7.2, Yb + 7.2, Yb - 7.2):
        x = k * 9.4 + 3
        if min(abs(x - v) for v in (Xl, Xr)) > 11 and rn.random() < .8: put(TT[rn.randrange(3)], x + rn.uniform(-.8, .8), y, 0, rn.uniform(0, 360), rn.uniform(.8, 1.1))
ct = [container(c) for c in ('cont1', 'cont2', 'cont3')]; [put(ct[i % 3], x, y, z, r_) for i, (x, y, z, r_) in enumerate(((-46, 24, 0, 90), (-43, 24, 0, 90), (-44.5, 24, 2.62, 90), (-20, -74.5, 0, 0), (-27, -74.5, 0, 0), (26, 76, 0, 0), (33, 76, 0, 0), (66, -72, 0, 90)))]
lp = MB()
for k in range(-9, 10):
    for y, d_ in ((Yf + 6.4, -1), (Yb - 6.4, 1)):
        x = k * 22. + 9
        if min(abs(x - v) for v in (Xl, Xr)) > 8: lp.tube((x, y, 0), (x, y, 7.4), .1, 'galvd', 8, .06); lp.tube((x, y, 7.4), (x, y + d_ * 2., 7.7), .06, 'galvd', 6); lp.box(x, y + d_ * 2.2, 7.68, .4, .9, .14, 'bulb_'); lp.cyl(x, y + d_ * 3.2, -.055, 2.6, .012, 'road', 20) if hasattr(lp, 'cyl') else None
pa, pb, ld, ls_ = pallets(5, 1), pallets(8, 2), load('box', 2), load('drum', 3)      # 마당 가장자리 자재
for m_, x, y, r_ in ((pb, -20, 27, 4), (pa, -17, 27.4, -3), (ld, -13.6, 27, 2), (ls_, 8, 28, 0), (ls_, 10.4, 28.2, 20), (pa, 14, 28, 0), (ld, 17, 27.6, 90), (forklift(), 3, 27, 160), (pb, -47, 12, 90), (ld, -47, 8.6, 88), (ls_, -47, 5.6, 0), (pa, -47, -24, 92), (ld, -44, -28.6, 3), (pb, -40, -28.8, 0), (upole(), -20, -31.4, 0), (upole(), 22, -31.4, 0)): put(m_, x, y, -.06, r_)
put(lp.mesh('lamps')); fe = fence(6); [put(fe, x, -31.6) for x in (30, 36, 42, 48, 54, 60)]; [put(fe, 71, -26 + i * 6, 0, 90) for i in range(10)]
TIP = {}
def truck(fn, k, x, y, rot, s=1.12, **a):
    me, t = fn(**a); put(me, x, y, 0, rot, s); c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); t = Vector(t) * s; TIP[k] = [x + c * t.x - n * t.y, y + n * t.x + c * t.y, t.z]
truck(aerialT, 'A', 12, -19, 0, yaw=112, el=50, ext=(7.4, 6.0, 5.4, 4.8), out=(0, 4.6, 4.0, 3.4)); truck(knuckT, 'B', -32, -6, 0, yaw=12, a1=62, a2=8); truck(towerT, 'C', -9, 21, 0, yaw=-58, els=(74, 40, 6, -20))      # 표지 그림에서 왼쪽으로 옮긴 만큼
tk = tankT(); put(tk, 27, -20, 0, 0, 1.12); put(tk, -34, -14, 0, 0, 1.12)
h = MB(); h.pipe([(21.4, -19.5, .1), (20.4, -21.5, .07), (18, -21.4, .07), (16.5, -20.4, .3)], .1, 'hose', 10); h.pipe([(-28.4, -14, .5), (-26.5, -12, .07), (-27, -9, .07), (-29, -7.4, .3)], .1, 'hose', 10); put(h.mesh('hose'))
s = bpy.context.scene; wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = lin('3B4B9A'); bg.inputs[1].default_value = .95
def lt(k, loc, en, c, size=1.):
    l = bpy.data.lights.new(k, k); l.energy = en; l.color = c; l.specular_factor = 0. if k == 'SUN' else .12
    if k == 'SUN': l.angle = .3
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new(k, l); o.visible_camera = False; o.visible_glossy = False; s.collection.objects.link(o); o.location = loc
    if k == 'SUN': o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
lt('SUN', (-30, -40, 60), 2.4, (.86, .88, 1)); [lt('POINT', (x, y, 11), 5200, (1, .42, .10), 2.5) for x, y in ((-2, 0), (6, -1), (13, 0))]; lt('POINT', (0, -14, 3), 1500, (1, .45, .12))
s.render.engine = 'CYCLES'; cy = s.cycles; cy.samples = int(E('SPP', 8)); cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 2; cy.use_adaptive_sampling = True; s.render.use_persistent_data = True; s.render.threads_mode = 'FIXED'; s.render.threads = int(E('TH', 1))
s.render.resolution_x, s.render.resolution_y = 448, 296; s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'PNG'
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); s.collection.objects.link(cam); s.camera = cam; cd.lens = 23; cd.clip_end = 900; N = 384; R = 55.; Z = 38.
def view(i):      # 앞(-y)에서 시작해 위에서 볼 때 시계 방향(앞 → 왼쪽 → 뒤 → 오른쪽)
    a = -math.pi / 2 - 2 * math.pi * i / N; c = Vector((R * math.cos(a), R * .92 * math.sin(a), Z)); cam.location = c; cam.rotation_euler = (Vector((0, 0, 2.5)) - c).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); return c
if __name__ != 'x':
    O = A_[0]; os.makedirs(O, exist_ok=True); i0, i1, st = map(int, A_[1:4])
    if i0 == 0 and st > 0:
        C = []
        for i in range(N): view(i); C.append([list(r) for r in cam.matrix_world.inverted()])
        json.dump(dict(tip=TIP, cam=C, f=23 / 36 * 448, W=448, H=296), open(O + '/cam.json', 'w'))
    for i in range(i0, i1, st):
        f = O + '/%04d.png' % i
        if os.path.exists(f): continue
        view(i); s.render.filepath = f; bpy.ops.render.render(write_still=True)
