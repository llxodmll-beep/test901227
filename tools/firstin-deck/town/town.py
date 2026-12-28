"""입체 동네에서 드론 영상 뽑기 (2026-12-26 사용자 요청: 드론이 출동하는 소방차를 따라가며 찍는 영상 · 드론 360도 회전)
쓰는 법: <bpy 가 있는 python> tools/firstin-deck/town/town.py <loop|arr|orb> <나올 폴더> <시작 장> <끝 장(포함 안 함)> [간격]   (환경 변수 W · H · SPP)
  loop = 곧은 길을 따라가기(끊김 없이 반복) · arr = 네거리를 돌아 화재 빌라 앞에 서기 · orb = 빌라 둘레 한 바퀴"""
import sys, os, time, json; D_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read())
MODE, OUT, F0, F1 = A_[0], A_[1], int(A_[2]), int(A_[3]); ST = int(A_[4]) if len(A_) > 4 else 1; PW, PH, SPP = (int(os.environ.get(k, v)) for k, v in (('W', 1280), ('H', 720), ('SPP', 14))); FPS = int(os.environ.get('FPS', 15))
os.makedirs(OUT, exist_ok=True); random.seed(7); reset()
MINI = os.environ.get('MINI') == '1'
if MINI: exec(open(D_ + '/mini3d.py', encoding='utf8').read())      # 교안 미니어처 그림과 같은 모습(2026-12-27)
LIB = os.environ.get('LIB', '/tmp/town_parts.blend')          # 조각은 한 번만 만들어 두고 다시 쓴다(조각을 고치면 이 파일을 지운다)
# ── 조각 ──
if not os.path.exists(LIB):
    mats(); K = dict(pump=pump(), tank=tank(), amb=ambul(), g1=gable(0, (0, 1, 0, 0)), g2=gable(1, (1, 0, 0, 1)), f3=flat(3), f4=flat(4, 'cream', (0, 1, 0, 0, 1)), f2=flat(2, 'stone', (0, 0, 1, 0, 1)), t1=tree(4.6, 1), t2=tree(3.8, 2), hd=hedge(5), c1=car('car1'), c2=car('car2'), c3=car('car3'), pole=pole(), hyd=hydrant(), wall=wallrow(12.6), wall0=wallrow(8, False), villa=villa(), chev=join([poly([(-.55, .75), (.25, 0), (-.55, -.75), (-.1, -.75), (.7, 0), (-.1, .75)], .03, M['chev'], rot=(90, 0, 0), bev=0)], 'chev'))
    if MINI: mini_parts(K)
    [setattr(m, 'name', k) for k, m in M.items()]; [setattr(m, 'name', 'K_' + k) for k, m in K.items()]; bpy.data.libraries.write(LIB, set(K.values()) | set(M.values()), fake_user=True); print('parts saved', flush=True); sys.exit()
with bpy.data.libraries.load(LIB) as (a_, b_): b_.meshes = [n for n in a_.meshes if n[:2] == 'K_']; b_.materials = list(a_.materials)
K = {m.name[2:]: m for m in b_.meshes}; M.update({m.name: m for m in b_.materials})
PK = ((14, 'c1'), (40, 'c2'), (61, 'c3'))
if os.environ.get('CARS8'): exec(open(D_ + '/detail8.py', encoding='utf8').read())      # 차량 보강(2026-12-27)
if MODE in ('orb', 'zoomb', 'zoomc', 'zoomv', 'feed'): exec(open(D_ + '/props3d.py', encoding='utf8').read()); pmats(); K['ev'] = ev(); K['lpg'] = lpg(1.35)      # 25쪽 소품(2026-12-26): 전기차 · LPG 용기 3개
P = 66.0                                    # 한 구간 길이
def tf(ox, oy, a):                         # 길 좌표(u = 앞으로, v = 오른쪽 +) → 바닥 좌표
    c, s = math.cos(a), math.sin(a); return lambda u, v: (ox + u * c + v * s, oy + u * s - v * c)
SL = {}
def flush():
    """바닥 조각을 재질마다 한 덩어리로"""
    for m, L in SL.items():
        vs, fs = [], []
        for x, y, z0, z1, h, v, a in L:
            c, q, b = math.cos(a), math.sin(a), len(vs); vs += [(x + i * h * c - j * v * q, y + i * h * q + j * v * c, z) for z in (z0, z1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fs += [(b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)]
        me = bpy.data.meshes.new('sl'); me.from_pydata(vs, [], fs); me.materials.append(M[m]); place(me)
def slab(T, a, u0, u1, v0, v1, z0, z1, m, bev=.02):
    x, y = T((u0 + u1) / 2, (v0 + v1) / 2); SL.setdefault(m, []).append((x, y, z0, z1, abs(u1 - u0) / 2, abs(v1 - v0) / 2, a))
LOT = {1: ('g2', 'h1', 'h2', 'g1', 'f3'), -1: ('h1', 'g3', 'f2', 'h2', 'g1')} if MINI else {1: ('g2', 'f3', 'g1', 'f4', 'g2'), -1: ('f3', 'g1', 'f2', 'g2', 'f4')}
def block(T, a, u0, side, lots=range(5), walks=True):
    """길 한쪽 한 구간: 집 다섯 채 + 뒷줄. side 1 = 오른쪽, -1 = 왼쪽"""
    dg = math.degrees(a); face = dg - 90 if side > 0 else dg + 90; face += 90 if side < 0 else -90; face = dg + (180 if side > 0 else 0)
    if side > 0: face = dg            # 오른쪽 집의 앞(-Y)은 길(왼쪽)을 본다 → 아래에서 맞춘다
    face = dg + (180 if side > 0 else 0)
    for i in lots:
        u = u0 + 6.6 + i * 13.2; k = LOT[side][i]; v = side * (4.5 + 2.6 + (7.4 if k[0] == 'f' else 6.6)); x, y = T(u, v); place(K[k], x, y, 0, face)
        x, y = T(u, side * 7.35); place(K['wall'], x, y, 0, face)
        for q in (-6.5,): x, y = T(u + q, side * 12); place(K['wall0'], x, y, 0, face + 90)
        for du, dv, t in ((-5.2, 9.4, 't1'), (5.4, 9.2, 't2'), (5.2, 17.5, 't1')): x, y = T(u + du, side * dv); place(K[t], x, y, 0, (i * 77 + du * 9) % 360, .8 + (i * 7 % 5) * .06)
        x, y = T(u - 2.6, side * 8.3); place(K['hd'], x, y, 0, face)
        if i % 2 == (side > 0): x, y = T(u + 3.4, side * 5.4); place(K['t2'], x, y, .12, i * 50, .95)
        x, y = T(u + 1.5, side * 27.5); place(K[(('g2', 'h1', 'f3', 'h2', 'g3') if MINI else ('f4', 'g1', 'f3', 'g2', 'f3'))[(i + (side > 0)) % 5]], x, y, 0, face + 180 * (i % 2)); x, y = T(u - 5, side * 25); place(K['t1'], x, y, 0, i * 31)
        x, y = T(u + 0, side * 41); place(K[(('h2', 'f4', 'g2', 'f3', 'h1') if MINI else ('f3', 'f4', 'g2', 'f4', 'g1'))[(i + (side > 0)) % 5]], x, y, 0, face); x, y = T(u - 6, side * 38); place(K['t1'], x, y, 0, i * 71, 1.15)
    for u, c in (PK if side < 0 else ()):
        if int(u // 13.2) in lots: x, y = T(u0 + u, side * 3.62); place(K[c], x, y, .02, dg + (0 if side < 0 else 180))
    for i in range(3):
        u = 2 + i * 22
        if int(u // 13.2) in lots and side > 0: x, y = T(u0 + u, side * 4.95); place(K['pole'], x, y, 0, dg + 180)
def road(T, a, u0, u1, gaps=(), top=0):
    """차도 9m(높이 0) + 양쪽 보도. gaps = 보도 · 차선을 비울 구간(네거리)"""
    slab(T, a, u0, u1, -4.5, 4.5, -.1, top, 'road', 0); cuts = sorted(gaps); s = u0; seg = []
    for g0, g1 in cuts: seg.append((s, g0)); s = g1
    seg.append((s, u1))
    for g0, g1 in seg:
        if g1 - g0 < 1: continue
        for d in (-1, 1): slab(T, a, g0, g1, d * 4.5, d * 7.3, -.1, .14, 'walk', .03); slab(T, a, g0, g1, d * 4.5, d * 4.75, -.1, .17, 'curb', .03); slab(T, a, g0, g1, d * 4.2, d * 4.32, -.05, .012, 'line', 0)
        n = int((g1 - g0) / 5.5 + .01)
        for i in range(n): u = g0 + (i + .5) * 5.5; slab(T, a, u - 1.35, u + 1.35, -.07, .07, -.05, .012, 'line', 0)
        for i in range(int((g1 - g0) / 1.1)):
            for d in (-1, 1): slab(T, a, g0 + i * 1.1 - .012, g0 + i * 1.1 + .012, d * 4.78, d * 7.25, .1, .143, 'curb', 0)
def zebra(T, a, u):
    for i in range(9): slab(T, a, u - 1.6, u + 1.6, -4.0 + i, -3.45 + i, -.05, .014, 'line', 0)
U = math.pi / 2; EXT = 170
if MODE == 'loop':
    TA = tf(0, 0, U); road(TA, U, -3 * P, 6 * P)
    for k in range(-2, 5):
        for sd in (-1, 1): block(TA, U, k * P, sd)
    box(0, 60, -.16, 400, 900, .1, M['ground'], 0)
else:
    AX, MY = 62.0, -13.0; TA = tf(AX, MY, U); TM = tf(AX, MY, math.pi)                     # 접근로 = 북쪽으로 · 큰길 = 서쪽으로. 네거리 = (62, -13)
    road(TA, U, -140, 100, ((-7.3, 7.3),)); road(TM, math.pi, -70, 170, ((-7.3, 7.3),), .004); [zebra(T, a, u) for T, a in ((TA, U), (TM, math.pi)) for u in (-9.4, 9.4)]
    for k in (-2, -1): [block(TA, U, 12 + k * P - 24, s) for s in (-1, 1)] if False else [block(TA, U, k * P - 9, s, (0, 1, 2, 3) if s < 0 and k == -1 else range(5)) for s in (-1, 1)]
    for s in (-1, 1): block(TA, U, 9, s); block(TM, math.pi, -9 - P, s)
    block(TM, math.pi, 9, -1, (1, 2)); block(TM, math.pi, 9 + P, -1, (1, 2, 3, 4))                                   # 큰길 남쪽(왼쪽)
    block(TM, math.pi, 9, 1, (0, 1, 2)) ; block(TM, math.pi, 9 + P + 4, 1)                    # 큰길 북쪽 — 빌라 자리는 비움
    x = 0; place(K['villa'], 0, 0); place(K['wall0'], 7.2, 0, 0, 90, 1.1); place(K['wall0'], -7.4, 0, 0, 90, 1.1); place(K['hd'], 6.5, .5, 0, 90, 1.3); place(K['hd'], -6.6, .5, 0, 90, 1.3)
    if MINI and MODE == 'feed': place(K['h1'], 13.5, 1.0)      # (옆길이 난 드론 화면에서만 — 다른 영상에는 그 옆에 같은 집이 이미 있다) 그림처럼 빌라 오른쪽(D방면)에 남회색 기와집
    BK = 'ev' in K      # 회전 영상: C방면 앞집을 치우고 뒷마당을 열어 LPG 용기가 보이게
    for dx, dy, t in ((9.4, 5, 't1'), (-7.2, 6.5, 't1'), (9, -4.6, 't2')) + (((-4.6, 14.4, 't2'), (6.6, 13.2, 't2'), (4.6, 20.5, 't1')) if BK else ((5, 8, 't2'), (-2, 8.6, 't1'))): place(K[t], dx, dy, 0, dx * 40)
    if BK: box(1.55, 4.62, 1.44, 5.2, .42, 2.84, M['stone'], .02); box(1.55, 4.84, .12, 5.24, .06, .24, M['belt'], .02); [box(1.55, 4.83, .75 * i, 5.2, .012, .02, M['stone2'], .002) for i in range(1, 4)]; place(K['lpg'], 1.55, 4.84, 0, 0); box(1.6, 4.86, 4.05, .5, .42, .14, M['dgray'], .04); box(1.6, 4.88, 3.96, .38, .3, .05, M['street'], .02); slab(tf(.6, 5, U), U, 0, 8.6, -5.6, 5.6, -.1, .03, 'walk', 0); [place(K['wall0'], x, 13.7, 0, 0, .7) for x in (-2.4, 3.2)]; place(K['hd'], -2.6, 14.4, 0, 0, 1.0); place(K['hd'], 3.4, 14.4, 0, 0, 1.0); place(K['c3'], -3.3, 11.6, .03, 0)
    else: place(K['g1'], 2, 15.5, 0, 180)
    place(K['g2'], -9.5, 16, 0, 180); place(K['g2'], 13.5, 16, 0, 180); place(K['f2'], 25, 16, 0, 180); place(K['ev' if BK else 'c1'], -9.6, 1, .02, 90); slab(tf(-9.6, 0, U), U, -5.4, 14, -1.9, 1.9, -.1, .02, 'road', 0); place(K['hyd'], 20, -7.9, .14); [place(K[t], x, y, 0, x * 13, k) for x, y, t, k in ((-14, -23.5, 't2', 1), (-4, -23, 't2', .9), (6, -23.5, 't2', 1), (17, -23, 't2', .9), (29, -23.5, 't1', .9), (-9, -31, 't1', .9), (12, -33, 't2', 1), (33, -31, 't1', 1))]; [place(K[c], x, -27, .0, 90) for x, c in ((-1, 'c2'), (3, 'c1'), (24, 'c3'))]
    box(20, -10, -.16, 700, 700, .1, M['ground'], 0)
if MODE != 'loop':      # 한 바퀴 돌 때 어느 쪽을 봐도 주택가가 이어지게 빈 땅을 집 · 나무로 채운다(드론 바로 앞은 낮은 집만 — 소방차 · 불을 가리지 않게)
    HS = {K[k]: k for k in ('g1', 'g2', 'f2', 'f3', 'f4', 'villa') + (('g3', 'h1', 'h2', 'h3') if MINI else ())}; bpy.context.view_layer.update(); H_ = [(o.location.x, o.location.y) for o in bpy.context.scene.objects if o.data in HS]; rf = random.Random(11)
    TR_ = [(o.location.x, o.location.y) for o in bpy.context.scene.objects if o.data in (K['t1'], K['t2'], K['c1'], K['c2'], K['c3'])]; far = lambda L, x, y, d: all((x - a) ** 2 + (y - b) ** 2 > d * d for a, b in L); clr = lambda x, y, d: abs(y + 13) > d and abs(x - 62) > d and not (abs(x + 9.6) < 6 and -9 < y < 17) and not (abs(x) < 13 and abs(y) < 12) and not (BK and abs(x - 1) < 9 and 5 < y < 24)
    for x, y, k, f_ in ((47.6, -27.6, 'g1', 180), (76.4, -27.6, 'g2', 180), (47.6, 1.4, 'g2', 0), (76.4, 1.4, 'g1', 0)):      # 네거리 모서리 집 + 담장 · 울타리 · 나무
        if not far(H_, x, y, 11): print('skip', x, y); continue
        place(K[k], x, y, 0, f_); H_.append((x, y)); sg = 1 if y > -13 else -1; sx = 1 if x > 62 else -1; yw = -13 + sg * 7.45; place(K['wall'], x, yw, 0, f_); place(K['hd'], x - sx * 2, yw + sg * .9, 0, f_); place(K['wall0'], 62 + sx * 7.5, y, 0, 90)
        for t, dx, dy in (('t1', -sx * 5.2, -sg * 4.6), ('t2', sx * 5.6, -sg * 4.8), ('t2', -sx * 5.8, sg * 5)): place(K[t], x + dx, y + dy, 0, dx * 31, .85); TR_.append((x + dx, y + dy))
    for pas, (d0, stp) in enumerate(((12.4, 3.3), (11.2, 2.7))):
        for iy in range(-46, 46):
            for ix in range(-44, 30):
                x, y = ix * stp, iy * stp; r_ = math.hypot(x, y)
                if r_ > 135 or not clr(x, y, 14.2) or not far(H_, x, y, d0): continue
                k = (rf.choice(('h1', 'g2', 'h2', 'g3', 'h2', 'g1')) if r_ < 47 else rf.choice(('h1', 'f3', 'g2', 'h2', 'g3', 'f4', 'g1', 'f2', 'h1', 'g3', 'h2'))) if MINI else rf.choice(('g1', 'g2')) if r_ < 47 else rf.choice(('g1', 'f3', 'g2', 'f4', 'f2')); place(K[k], x, y, 0, (180 if y < -13 else 0) + rf.choice((0, 0, 180)), .94); H_.append((x, y))
    for iy in range(-60, 60):
        for ix in range(-60, 40):
            x, y = ix * 2.1 + rf.uniform(-.5, .5), iy * 2.1 + rf.uniform(-.5, .5)
            if math.hypot(x, y) < 95 and clr(x, y, 9.2) and far(H_, x, y, 7.6) and far(TR_, x, y, 4.2): place(K[rf.choice(('t1', 't1', 't2'))], x, y, 0, rf.uniform(0, 360), rf.uniform(.72, 1.0)); TR_.append((x, y))
if MINI: mini_town()
flush()
KNAMES = {m.name.split('.')[0] for m in K.values()}
if MODE == 'feed': exec(open(D_ + '/feed3d.py', encoding='utf8').read()); feedset()
if MODE in ('orb', 'zoomb', 'zoomc', 'zoomv', 'feed'):      # 뒷벽 외등(가스 용기) · 골목 불빛(전기차)
    for (x, y, z), (tx, ty), en, c in (((1.6, 7.6, 5.6), (1.5, 4.9), 520, (1, .84, .62)), ((-13.2, -2.6, 6.4), (-9.6, .6), 620, (1, .90, .78))):
        q = bpy.data.lights.new('pl', 'SPOT'); q.energy = en; q.color = c; q.spot_size = R(78); q.spot_blend = 1; q.shadow_soft_size = .5; o = bpy.data.objects.new('pl', q); bpy.context.scene.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (Vector((tx, ty, .8)) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler()
# ── 빛 · 하늘 ──
for i_ in M['ground'].node_tree.nodes['Principled BSDF'].inputs:      # 마당 바닥이 하늘빛에 하얗게 번들거리지 않게
    if i_.name == 'Roughness': i_.default_value = 1
    if i_.name in ('Specular IOR Level', 'Coat Weight'): i_.default_value = 0
s = bpy.context.scene; s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transparent_max_bounces = 12; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .08; cy.caustics_reflective = cy.caustics_refractive = False; s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y = PW, PH; s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = .38; s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 95
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], rp.inputs['Fac']); nt.links.new(rp.outputs['Color'], bg.inputs[0])
e = rp.color_ramp.elements; e[0].position = 0; e[0].color = lin('D79A94'); e[1].position = .6; e[1].color = lin('4C4F88'); q = e.new(.16); q.color = lin('8F7FAE'); bg.inputs[1].default_value = .85
l = bpy.data.lights.new('sun', 'SUN'); l.energy = 1.15; l.angle = R(18); l.color = (1, .74, .66); so = bpy.data.objects.new('sun', l); s.collection.objects.link(so); so.rotation_euler = (R(52), R(-20), R(20))
if MINI: mini_light()
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.clip_end = 900
def look(p, t, lens): co.location = p; co.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, u)))
# ── 차 ──
def truck(k):
    e_ = bpy.data.objects.new(k + '_e', None); s.collection.objects.link(e_); place(K[k], parent=e_); L = []
    for sd in (-1, 1): q = bpy.data.lights.new('b', 'POINT'); q.color = (1, .06, .03); q.shadow_soft_size = .25; o = bpy.data.objects.new('b', q); s.collection.objects.link(o); o.parent = e_; o.location = {'pump': (-2.75, sd * .6, 3.5), 'tank': (-3.45, sd * .6, 3.5), 'amb': (-1.3, sd * .6, 3.1)}[k]; L.append(q)
    q = bpy.data.lights.new('h', 'SPOT'); q.energy = 500; q.color = (1, .9, .72); q.spot_size = R(62); q.spot_blend = .8; o = bpy.data.objects.new('h', q); s.collection.objects.link(o); o.parent = e_; o.location = ({'pump': -4, 'tank': -4.7, 'amb': -3.2}[k], 0, 1.0); o.rotation_euler = (R(78), 0, R(90)); return e_, L
TR = {k: truck(k) for k in ('pump', 'tank', 'amb')}
def path(d):
    """arr: 접근로에서 온 거리 d → (x, y, 방향각). 오른쪽 차로로 올라와 왼쪽으로 돈다"""
    AXR, YL, r = 62 + 1.9, -13 + 1.9, 9.0; L1 = 70.0; y0 = YL - r - L1
    if d < L1: return AXR, y0 + d, U
    d -= L1; La = r * U
    if d < La: t = d / r; return AXR - r + r * math.cos(t), YL - r + r * math.sin(t), U + t
    return AXR - r - (d - La), YL, math.pi
def setT(k, x, y, a): o = TR[k][0]; o.location = (x, y, 0); o.rotation_euler[2] = a - math.pi            # 모형의 앞 = -X
# ── 가는 길(주황 띠) ──
RT = []
def chev(n):
    me = K['chev']; RT.extend(place(me, 0, 0, -9) for _ in range(n))
def strip(pts):
    """길 위의 얇은 띠"""
    vs, fs = [], []
    for i, (x, y, a) in enumerate(pts): n = (-math.sin(a) * .62, math.cos(a) * .62); vs += [(x + n[0], y + n[1], .03), (x - n[0], y - n[1], .03)]; fs += [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)] if i < len(pts) - 1 else []
    return vs, fs
RM = bpy.data.meshes.new('rt'); RO = bpy.data.objects.new('rt', RM); s.collection.objects.link(RO); RO.visible_shadow = False
def route(f, d0, d1):
    vs, fs = strip([f(d0 + (d1 - d0) * i / 90) for i in range(91)]) if d1 > d0 + 1 else ([], []); RM.clear_geometry(); RM.from_pydata(vs, [], fs); RM.materials.clear(); RM.materials.append(M['route']); RM.update()
    for i, o in enumerate(RT):
        d = d0 + 1.5 + i * 3.3 + (CH % 3.3); x, y, a = f(d) if d < d1 - .5 else (0, 0, 0); o.location = (x, y, .06 if d < d1 - .5 else -9); o.rotation_euler[2] = a
# ── 불 · 연기 · 사람(그림판) ──
def strip_img(n, step=1, fix=False):
    from PIL import Image; im = Image.open(MEDIA + n); o = []
    for i in range(0, getattr(im, 'n_frames', 1), step): im.seek(i); a = np.asarray(im.convert('RGBA')).astype(np.float32)[::-1] / 255; g = bpy.data.images.new(n + str(i), a.shape[1], a.shape[0], alpha=True); g.colorspace_settings.name = 'sRGB'; g.alpha_mode = 'STRAIGHT'; g.pixels.foreach_set(np.ascontiguousarray(a).ravel()); g.pack(); o.append(g)
    return o
def board(imgs, w_, h_, emit, dark=1):
    m = bpy.data.materials.new('bd'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); i = t.nodes.new('ShaderNodeTexImage'); i.image = imgs[0]; i.extension = 'CLIP'; e_ = t.nodes.new('ShaderNodeEmission'); e_.inputs[1].default_value = emit; tr = t.nodes.new('ShaderNodeBsdfTransparent'); mx = t.nodes.new('ShaderNodeMixShader'); ou = t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(i.outputs['Color'], e_.inputs[0]); t.links.new(i.outputs['Alpha'], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(e_.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], ou.inputs[0])
    me = bpy.data.meshes.new('bd'); me.from_pydata([(-w_ / 2, 0, 0), (w_ / 2, 0, 0), (w_ / 2, 0, h_), (-w_ / 2, 0, h_)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[j], 'uv', c) for j, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new('bd', me); s.collection.objects.link(o); o.visible_shadow = False; return o, i, imgs
def toward(o, lo=None):
    a = math.atan2(co.location.y - o.location.y, co.location.x - o.location.x) + U
    if lo is not None: a = max(-lo, min(lo, (a + math.pi) % (2 * math.pi) - math.pi))
    o.rotation_euler[2] = a
FLI, SMI = strip_img('firstin-s-winfire.webp', fix=True), strip_img('firstin-s-plume.webp'); FR, SR = [g[0].size[0] / g[0].size[1] for g in (FLI, SMI)]
if MODE != 'loop':
    FB = [board(FLI, 3.52, 3.52 / FR, 1.7)]; SB = board(SMI, 26 * SR, 26, .5); FB[0][0].location = (-2.886, -4.86, 6.70); SB[0].location = (-1.95, -5.05, 7.9)
    FL = bpy.data.lights.new('f', 'POINT'); FL.color = (1, .36, .08); FL.shadow_soft_size = .6; o = bpy.data.objects.new('f', FL); s.collection.objects.link(o); o.location = (-3, -6.4, 8.2)
    from PIL import Image
    v = Image.open(MEDIA + 'firstin-s-victim.png').size; VB = board(strip_img('firstin-s-victim.png'), 1.25 * v[0] / v[1], 1.25, .55); VB[0].location = (-2.5, -4.66, 10.02)
    v = Image.open(MEDIA + 'firstin-s-roofman2.png').size; RB = board(strip_img('firstin-s-roofman2.png'), 1.9 * v[0] / v[1], 1.9, .75); RB[0].location = (-2.8, -2.0, 12.06)
else:
    SB = board(SMI, 120 * SR, 120, .5)                                                            # 멀리 보이는 연기 — 드론과 함께 움직여 늘 같은 자리
chev(26); V0 = 11.0; CH = 0
# ── 고화질(HQ=1, 2026-12-26 사용자 요청 「출동중 영상 고퀄리티로」): 비 갠 저녁의 젖은 차도 · 가로등 불빛 웅덩이 · 전조등이 비추는 길 ──
HQ = os.environ.get('HQ') == '1'
if HQ and not MINI:
    t_ = M['road'].node_tree; b = t_.nodes['Principled BSDF']; g_ = t_.nodes.new('ShaderNodeNewGeometry'); n1 = t_.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = .33; n1.inputs['Detail'].default_value = 4; rr = t_.nodes.new('ShaderNodeValToRGB'); t_.links.new(g_.outputs['Position'], n1.inputs['Vector']); t_.links.new(n1.outputs['Fac'], rr.inputs['Fac'])
    e_ = rr.color_ramp.elements; e_[0].position, e_[0].color = .44, (.10,) * 3 + (1,); e_[1].position, e_[1].color = .60, (.46,) * 3 + (1,); t_.links.new(rr.outputs['Color'], b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value = .62      # 고인 물(매끈) ↔ 마른 노면(거침)
    n2 = t_.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 26; bp = t_.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .10; bp.inputs['Distance'].default_value = .02; t_.links.new(g_.outputs['Position'], n2.inputs['Vector']); t_.links.new(n2.outputs['Fac'], bp.inputs['Height']); t_.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    for o in [o for o in s.collection.objects if o.data is K['pole']]:      # 전봇대마다 가로등 하나
        w_ = o.matrix_basis @ Vector((0, 0, 0)); d_ = o.matrix_basis.to_3x3() @ Vector((-1.6, 0, 0)); q = bpy.data.lights.new('st', 'SPOT'); q.energy = 1250; q.color = (1, .76, .46); q.spot_size = R(108); q.spot_blend = 1; q.shadow_soft_size = .3; z = bpy.data.objects.new('st', q); s.collection.objects.link(z); z.location = (w_.x + d_.x, w_.y + d_.y, 6.4)
    cy.max_bounces = 4; cy.glossy_bounces = 3; cy.adaptive_threshold = .05
# ── 장면별 움직임 ──
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orbpath
N = {'feed': int(12.6 * FPS), 'zoomb': 100, 'zoomc': 100, 'zoomv': 1, 'loop': int(P / V0 * FPS), 'arr': int(12.5 * FPS), 'orb': int(orbpath.TOTAL * FPS) + 1}[MODE]; INFO = {}
def arrd(t):
    """arr: 시간 → 선두차가 달린 거리. 등속 → 네거리에서 조금 늦춤 → 빌라 앞에 섬"""
    END = 70 + 9 * U + (62 + 1.9 - 9) - 1.0; d = 26.0; h = 1 / 240
    for _ in range(round(t * 240)):      # 1/96 이면 30장/초와 나누어떨어지지 않아 다섯 장마다 한 번씩 더 나아가 화면 전체가 떨렸다(2026-12-27)
        vmax = V0 if d < 58 else V0 - (V0 - 7.6) * ease((d - 58) / 14) if d < 86 else 7.6 + 4 * ease((d - 86) / 14); vmax = min(vmax, math.sqrt(max(0, 2 * 3.0 * (END - d))) + .02); d = min(END, d + vmax * h)
    return d, END
def frame(f):
    global CH; t = f / FPS; bl = lambda ph: 420 * max(0, math.sin(2 * math.pi * (2 * t + ph))) ** 2 + 20
    for k, (e_, L) in TR.items(): L[0].energy, L[1].energy = bl({'pump': 0, 'tank': .3, 'amb': .15}[k]), bl({'pump': .5, 'tank': .8, 'amb': .65}[k])
    M['lampA'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .5 + 2.6 * max(0, math.sin(4 * math.pi * t)); M['lampB'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .5 + 2.6 * max(0, -math.sin(4 * math.pi * t))
    if MODE == 'loop':
        y = V0 * t; u = 2 * math.pi * f / N; X = 1.9; setT('pump', X, y + 13, U); setT('tank', X, y, U); setT('amb', X, y - 11.8, U); CH = 6.6 * t * 2; CH = -(V0 * t) % 3.3 + (3.3 * 6 * f / N); route(lambda d: (X, d, U), y + 18, y + 95)
        look((-9.6 - 1.4 * math.sin(u), y - 28.5 + 2.0 * math.cos(u), 15.0 + .9 * math.sin(u)), (1.0 + .3 * math.sin(u), y + 3.0, 1.0), 31)
        if HQ: look((-5.0 - 1.2 * math.sin(u), y - 33.0 + 1.6 * math.cos(u), 15.6 + .9 * math.sin(u)), (1.7 + .3 * math.sin(u), y + .6, 1.0), 30)      # 길 위로 옮겨 빈 옥상 대신 행렬과 거리가 화면을 채운다. 맨 뒤 구급차가 화면 아래에서 잘리지 않게 충분히 물러난다
        SB[0].location = (-46, y + 175, 6)
    elif MODE == 'arr':
        d, END = arrd(t); gap = 13 - 1.8 * ease((d - END + 25) / 25); setT('pump', *path(d)); setT('tank', *path(d - gap)); setT('amb', *path(d - gap - 11.8 - 3.0 * ease((d - END + 25) / 25))); CH = (4.5 * t) - d % 3.3 if False else 4.5 * t; route(path, d + 5, END + 1.5)
        m = path(d - 13); tm = path(d - 14); aa = sum(path(d - 18 + 9 * j_ / 12)[2] * (13 - abs(j_)) for j_ in range(-12, 13)) / 169;      # 네거리에서 카메라가 갑자기 돌기 시작하고 멈추지 않게 앞뒤 9m 를 고르게 섞는다
        
        # 드론: 뒤 · 왼쪽 위에서 따라가다가, 서면 앞으로 올라가 빌라와 두 차를 함께 본다
        k = ease((d - 102) / (END - 104)); back = Vector((-math.cos(aa), -math.sin(aa), 0)); lf = Vector((-math.sin(aa), math.cos(aa), 0)); up = 5.5 * ease((t - 5.9) / 1.3) * ease((9.6 - t) / 1.5); p = Vector((m[0], m[1], 0)) + back * 32.5 + lf * 10 + Vector((0, 0, 18.5 + up));      # up: 네거리 모퉁이 건물 지붕이 화면을 가리지 않게 그 순간만 높이 뜬다
        p2 = Vector((23.1 - 1.6 * ease((t - 9) / 4), -46, 20)); pp = p.lerp(p2, k); q = Vector((tm[0], tm[1], 1.4)).lerp(Vector((12.3, -6.0, 4.6)), k); mid = 4 * k * (1 - k); am = Vector(path(d - gap - 14.8)[:2] + (1.4,)); look(pp, q.lerp(am, .34 * mid), 30 - 6.5 * mid)      # mid: 빌라 앞으로 돌아 나가는 동안 화각을 넓혀 맨 뒤 구급차까지 담는다
    else:
        setT('pump', -.6, -11.1, math.pi); setT('tank', 11.4, -11.1, math.pi); setT('amb', -13.8, -11.1, math.pi); RO.hide_render = True; [setattr(o, 'hide_render', True) for o in RT]
        look(orbpath.cam(t)[0], (0, -.4, 5.0), 28)
        if MODE == 'feed':      # 39쪽 드론: 이착륙장에서 떠올라(1.8초) → 한 바퀴(9.6초) → 옥상으로(11.2초) 멈춤 — cut/orbit2.py 의 드론 움직임과 같은 때
            u = max(0, min(1, (t - 1.8) / 7.8)); v = u / .36 * .25 if u < .36 else (.25 + (u - .36) / .30 * .5 if u < .66 else .75 + (u - .66) / .34 * .25); v = .5 * v + .5 * (u - math.sin(2 * math.pi * u) / (2 * math.pi) * .3); k0 = ease(t / 1.8); k2 = ease((t - 9.4) / 1.8); a_ = math.radians(-90 - 360 * v); r_ = 31 + 1.5 * math.sin(2 * math.pi * v * 4 - 1.57)
            pt = Vector((r_ * math.cos(a_), r_ * math.sin(a_), 21)); p0 = Vector((-9.4, -18.4, 8.0)); pr = Vector((-11.5, -11.0, 25.5)); kz = ease(t / 1.25); p_ = p0.lerp(pt, k0); p_.z = 8.0 + 13.0 * kz; p_ = p_.lerp(pr, k2); look(p_, Vector((-3.5, -6, 2.2)).lerp(Vector((0, -2.0, 4.2)), k0).lerp(Vector((-.9, -.2, 12.4)), k2), 27 + 4 * k2 + 27 * (1 - k0))      # 출발은 이착륙장 바로 위 — 먼저 솟은 뒤 물러난다(맞은편 집을 뚫지 않게)
        if MODE == 'zoomb': g_ = math.radians(232 + 26 * f / N); look((-9.6 + 9.0 * math.cos(g_), 1 + 9.0 * math.sin(g_), 3.9), (-9.6, 1, .72), 54)      # 확대 창: 드론이 당겨 찍은 화면
        if MODE == 'zoomv': look((-1.2, -16.5, 11.6), (-2.75, -4.9, 10.62), 118); VB[0].hide_render = True      # 구조대상자 확대 창의 바탕 = 빈 4층 창(사람은 post 에서 고화질 그림으로, 2026-12-27)
        if MODE == 'zoomc': g_ = math.radians(100 - 22 * f / N); look((1.55 + 11 * math.cos(g_), 4.6 + 11 * math.sin(g_), 5.0), (1.45, 5.0, 1.65), 60)
    if MODE != 'loop':
        for j, (o, i, im) in enumerate(FB): i.image = im[int(f * .8 * 24 / FPS + j * 9) % len(im)]
        FL.energy = 900 + 260 * math.sin(t * 2 * math.pi * 2.9) + 160 * math.sin(t * 2 * math.pi * 4.9); toward(VB[0], R(35)); toward(RB[0])
    if os.environ.get('FEEDOUT') == '1': FL.energy = 0; [setattr(q, 'hide_render', True) for q in [x[0] for x in FB] + [SB[0], VB[0], RB[0]]]      # 불이 꺼지고 구조가 끝난 뒤(45 · 47쪽 모니터)
    im = SB[2]; SB[1].image = im[int(round(t * .24 * len(im) if MODE != 'loop' else f * len(im) / N)) % len(im)]; toward(SB[0])
    if MODE != 'loop':      # 연기는 창에서 나와 도로 쪽으로 눕는다 — 드론이 어디서 보든 같은 쪽
        rt = co.rotation_euler.to_matrix() @ Vector((1, 0, 0)); k_ = max(-1, min(1, rt.x * .85 - rt.y * .53)); me = SB[0].data; w_, h_ = 26 * SR, 26; sh = (k_ - 1) * .60 * w_
        for v_, (x_, z_) in zip(me.vertices, ((-.1 * w_, 0), (.9 * w_, 0), (.9 * w_ + sh, h_), (-.1 * w_ + sh, h_))): v_.co = (x_, 0, z_)
        me.update()
    # 화면 속 자리(이름표용)
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); r = {}
    for k in ('pump', 'tank', 'amb'): x, y, z = TR[k][0].location; v = wv(s, co, Vector((x, y, 4.0))); r[k] = [round(v.x, 4), round(1 - v.y, 4), round(v.z, 2)]
    v = wv(s, co, Vector((0, 0, 15.6 if MODE != 'orb' else 14))); r['villa'] = [round(v.x, 4), round(1 - v.y, 4), round(v.z, 2)]
    if MODE == 'arr': r['d'], r['end'] = arrd(t)
    INFO[f] = r
if F0 < 0: [frame(f) for f in range(N)]; json.dump(dict(n=N, fps=FPS, pos=INFO), open(OUT + '/%s.json' % MODE, 'w')); print('N', N); sys.exit()
CLEAN = os.environ.get('CLEAN') == '1'; import puff
if CLEAN: s.view_layers[0].use_pass_z = True; s.view_layers[0].pass_alpha_threshold = .5
def depth(b):
    """깊이만 뽑아 가벼운 파일로 바꾸고 큰 파일은 지운다"""
    import OpenEXR; z = [c.pixels for q in OpenEXR.File(b + '.exr').parts for n, c in q.channels.items() if 'Depth' in n][0]; np.savez_compressed(b + '.npz', z=np.minimum(z, 60000).astype(np.float16)); os.remove(b + '.exr')
CARS_ = {K[k].name for k in K if k[:2] == 'p_' or k in ('c1', 'c2', 'c3')}
def carbox():
    from bpy_extras.object_utils import world_to_camera_view as wv3
    B_ = []
    for o in bpy.data.objects:
        if not o.data or o.data.name not in CARS_ or o.hide_render: continue
        q = [wv3(s, co, o.matrix_world @ Vector(c)) for c in o.bound_box]
        if min(v.z for v in q) < .5: q = [v for v in q if v.z > .5]
        if not q: continue
        x0, x1, y0, y1 = min(v.x for v in q), max(v.x for v in q), min(v.y for v in q), max(v.y for v in q)
        if x1 < 0 or x0 > 1 or y1 < 0 or y0 > 1 or (x1 - x0) * PW < 7: continue
        B_.append((x0, x1, y0, y1))
    if not B_: return None
    return [max(0, min(b[0] for b in B_) - .018), min(1, max(b[1] for b in B_) + .022), max(0, min(b[2] for b in B_) - .03), min(1, max(b[3] for b in B_) + .02)]
print('build ok', N, flush=True)
for f in range(F0, min(F1, N), ST):
    if MODE == 'orb' and FPS == 30 and f % 2 and orbpath.speed(f / FPS) < 16: continue      # 느린 구간은 한 장 걸러 그리고 post.py 가 잇는다
    p_ = '%s/%s_%04d.jpg' % (OUT, MODE, f)
    if os.path.exists(p_): continue
    t0 = time.time(); frame(f); tb = time.time()
    if os.environ.get('SHOT'): look(*json.loads(os.environ['SHOT']))      # 정지 장면을 다른 자리에서(22쪽 확대 창, 2026-12-28)
    if os.environ.get('CARBOX'):      # 주차 차량이 있는 자리만 다시 그린다(2026-12-28) — 나머지는 전에 그린 장에 붙인다(carpaste.py)
        cb_ = carbox()
        if not cb_: print(f, 'no car', flush=True); continue
        s.render.use_border = True; s.render.use_crop_to_border = False; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = cb_; json.dump(cb_, open('%s/%s_%04d.box' % (OUT, MODE, f), 'w'))
    if CLEAN:      # 연기는 빼고 그린다 — 연기는 puff.py 가 깊이(z)를 보고 입체로 얹는다. CROP=1 이면 예전 연기가 있던 자리만 다시 그린다
        SB[0].hide_render = True
        b_ = [0, 1, 0, 1]
        if os.environ.get('CROP'):
            from bpy_extras.object_utils import world_to_camera_view as wv2
            q_ = [wv2(s, co, SB[0].matrix_world @ v.co) for v in SB[0].data.vertices] + [wv2(s, co, Vector(c) + Vector((i, j, k)) * g) for c, g in puff.tube() for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]; b_ = [max(0, min(v.x for v in q_) - .04), min(1, max(v.x for v in q_) + .04), max(0, min(v.y for v in q_) - .04), min(1, max(v.y for v in q_) + .04)]
            s.render.use_border = True; s.render.use_crop_to_border = False; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = b_
        json.dump(dict(border=b_, loc=list(co.location), rot=[list(v) for v in co.rotation_euler.to_matrix()], lens=co.data.lens), open(p_[:-4] + '.json', 'w'))
        s.render.filepath = p_; bpy.ops.render.render(); im_ = bpy.data.images['Render Result']; st = s.render.image_settings; ff_ = st.file_format; im_.save_render(p_, scene=s)
        st.file_format = 'OPEN_EXR_MULTILAYER' if not hasattr(st, 'media_type') else ff_
        if hasattr(st, 'media_type'): st.media_type = 'MULTI_LAYER_IMAGE'
        st.file_format = 'OPEN_EXR_MULTILAYER'; st.color_depth = '16'; im_.save_render(p_[:-4] + '.exr', scene=s)
        if hasattr(st, 'media_type'): st.media_type = 'IMAGE'
        st.file_format = ff_; depth(p_[:-4])
    else: s.render.filepath = p_; bpy.ops.render.render(write_still=True)
    print(f, round(time.time() - t0, 1), round(tb - t0, 1), flush=True)
