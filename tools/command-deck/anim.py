"""움직이는 장면: scene.py 가 다 조립한 뒤 이어서 실행한다(ANIM=go|def).
go = 지휘차 · 구조공작차 · 구조버스가(사용자 결정 2026-12-29) 앞길을 달려오고 카메라가 뒤에서 떠올라 연기를 본다. def = 방어전략 — 불 · 연기 · 물줄기가 실제 계산대로 흐르고 카메라가 천천히 돈다.
환경: F0 F1(그릴 장면 번호, 끝 포함) FS(간격) SIM(지붕 불 폴더) SIM0(첫 걸음) DSIM DSIM0(셔터 불) OUTD(나올 폴더). 24장 = 1초."""
import numpy as np
AN = E('ANIM'); NF = dict(orb=90, hand=192, go=120, atk=96, crit=108, col=120, wan=192, mtg=72, **{'in': 96}).get(AN, 96); F0, F1, FST = int(E('F0', 0)), int(E('F1', NF - 1)), int(E('FS', 1)); OD = os.path.abspath(E('OUTD', 'fr')); os.makedirs(OD, exist_ok=True); FPS = 24
s.render.fps = FPS; s.render.use_persistent_data = True; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .42; cy.seed = 0
for o in bpy.data.objects: o.cycles.use_motion_blur = False
ease = lambda t: t * t * (3 - 2 * t)
def thermal():
    """열화상 화면: 조명 · 그림자와 관계없이 물체마다 고른 온도로 보이게 모든 재질을 하나로 바꾼다. 뜨거운 곳은 없다(특이사항 없음)."""
    if bpy.data.materials.get('THERM'): return
    m = bpy.data.materials.new('THERM'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    g, o, e = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeOutputMaterial'), N.new('ShaderNodeEmission'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; L.new(g.outputs['Position'], nz.inputs['Vector'])
    def mt(op, x, y):
        q = N.new('ShaderNodeMath'); q.operation = op
        for k, v in enumerate((x, y)):
            if isinstance(v, (int, float)): q.inputs[k].default_value = v
            else: L.new(v, q.inputs[k])
        return q.outputs[0]
    v = mt('ADD', mt('ADD', mt('MULTIPLY', g.outputs['Random Per Island'], .16), mt('MULTIPLY', s.outputs['Z'], .035)), mt('ADD', mt('MULTIPLY', nz.outputs[0], .16), mt('MULTIPLY', lw.outputs['Facing'], .10)))
    L.new(v, e.inputs['Color']); L.new(e.outputs[0], o.inputs[0]); bpy.context.view_layer.material_override = m
    for q in bpy.data.objects:
        if q.type in ('VOLUME', 'LIGHT'): q.hide_render = True
    bpy.context.scene.view_settings.view_transform = 'Raw'; bpy.context.scene.render.use_compositing = False


def key(o, f, loc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=f)
cr = lambda P, t: (lambda n, i, u: .5 * ((2 * P[i]) + (P[min(i + 1, n)] - P[max(i - 1, 0)]) * u + (2 * P[max(i - 1, 0)] - 5 * P[i] + 4 * P[min(i + 1, n)] - P[min(i + 2, n)]) * u * u + (3 * P[i] - P[max(i - 1, 0)] - 3 * P[min(i + 1, n)] + P[min(i + 2, n)]) * u ** 3))(len(P) - 1, min(int(t * (len(P) - 1)), len(P) - 2), t * (len(P) - 1) - min(int(t * (len(P) - 1)), len(P) - 2))
LB = {}; CONV = []
if AN == 'go':
    V_ = 11.5; Y_ = -12.35
    for nm, fn, x0 in (('지휘차', cmdT, -128.0), ('구조공작차', rescT, -139.5), ('구조버스', busT, -152.0)):
        me, W_ = movingT(fn); b = put(me, x0, Y_, -.06, 180); b.cycles.use_motion_blur = True; CONV.append((nm, b, x0)); wh = []
        for wm_, x, y, r in W_: w_ = put(wm_, x, y, r); w_.parent = b; w_.cycles.use_motion_blur = True; wh.append((w_, x, y, r))
        for f in range(-1, NF + 2):
            t = f / FPS; x = x0 + V_ * t; key(b, f, (x, Y_ + .05 * math.sin(t * 1.3 + x0), -.06 + .010 * math.sin(t * 9 + x0)), (R(.16) * math.sin(t * 6 + x0), R(.10) * math.sin(t * 7 + x0), math.pi))
            for w_, wx, wy, r in wh: key(w_, f, (wx, wy, r), (0, -V_ * t / r, 0))
        hl = bpy.data.lights.new('beac', 'POINT'); hl.color = (1, .06, .03); hl.shadow_soft_size = .25; o = bpy.data.objects.new('beac', hl); bpy.context.collection.objects.link(o); o.parent = b; o.location = dict(지휘차=(-.12, 0, 2.5), 구조공작차=(-3.45, 0, 3.5), 구조버스=(-2.35, 0, 3.3))[nm]
    # 길가에 세워 둔 차(선착대장 도구 cars3d.py 의 차를 가져다 쓴다)
    import ast; src_ = open(D_ + '/cars3d.py', encoding='utf8').read(); nd = ast.parse(src_).body; i0 = next(i for i, n in enumerate(nd) if isinstance(n, ast.For)); i1 = next(i for i, n in enumerate(nd) if isinstance(n, ast.FunctionDef) and n.name == 'cargo'); M0 = dict(M); exec(compile(ast.Module(nd[i0:i1 + 1], []), 'cars', 'exec')); s = S; cy = s.cycles
    M['hlamO'] = mat('hlamO', 'C9CED3', .15, 0, 1)
    def nose(me, y, z, w, big=0):      # 뒤에서만 보던 차라 앞 등 · 그릴 · 번호판을 붙인다
        q = MB(); [q.ball(sd * w, y - .05, z, .13, 'hlamO', (1.35, .8, .62), 14, 8) for sd in (-1, 1)]; q.box(0, y + .005, z - .02, w * 1.25, .05, .15 + big, 'blk'); [q.box(0, y + .035, z - .06 + .05 * i, w * 1.15, .02, .014, 'chr') for i in range(3)]; q.box(0, y + .01, z - .30, w * 2.3, .05, .11, 'fend'); q.box(0, y + .045, z - .27, .46, .02, .11, 'whiteP'); return join([put(me), put(q.mesh('nose', .01, 2))], 'car')
    CR = [sedan('pearl'), suv('gray'), van('boxw'), sedan('mint', hatch=True), cargo('blue'), sedan('wine'), suv('navy')]; M.update({k: v for k, v in M0.items()})
    CR = [nose(m_, *a) for m_, a in zip(CR, ((2.3, .66, .66), (2.28, .84, .74, .08), (2.5, .78, .74), (2.02, .66, .66), (2.5, .82, .62, .05), (2.3, .66, .66), (2.28, .84, .74, .08)))]
    for i, x in enumerate((-141, -134.5, -108, -101.5, -94, -76, -69, -62)): put(CR[(i * 3 + 1) % 7], x, -15.75, -.06, -90 + rn.uniform(-1, 1))
    for i, x in enumerate((-137, -130, -111, -99, -88.5, -81, -57)): put(CR[(i * 2) % 7], x, -4.5, -.06, 90 + rn.uniform(-1, 1))
    CAMP = [Vector(p) for p in ((-166, -8.4, 2.5), (-160, -7.9, 3.4), (-153, -7.9, 6.2), (-145.5, -8.4, 11.0), (-138, -8.8, 15.5))]; CAMT = [Vector(p) for p in ((-132, -12.6, 1.9), (-112, -12.2, 3.4), (-92, -11.0, 4.6), (-68, -9.0, 5.6), (-42, -7.0, 7.5))]; LN = (30, 30)
elif AN == 'orb':      # 방어전략 현장을 하늘에서 한 바퀴(A → B → C → D, 끌어 돌려 보기용. 한 장 = 4도)
    CAMP = [Vector((0, 0, 0))] * 3; CAMT = CAMP; LN = (30, 30)
elif AN == 'wan':      # 뒤에서 따라 들어가 오른쪽 옆으로 돌아선다(열화상 화면이 보이는 쪽)
    CAMP = [Vector(p) for p in ((6.6, -10.2, 3.2), (8.0, -6.9, 2.85), (10.0, -3.9, 2.6), (11.7, -1.5, 2.4), (12.7, 1.9, 2.2), (12.5, 5.4, 2.05), (11.8, 7.5, 1.95))]; CAMT = [Vector(p) for p in ((10.1, -3.0, 1.4), (10.5, -1.0, 1.4), (10.6, 1.2, 1.4), (10.2, 3.6, 1.4), (9.4, 5.5, 1.35), (8.5, 6.9, 1.32), (8.3, 6.9, 1.30))]; LN = (28, 30)
elif AN == 'hand':      # 걸어오는 지휘대장을 따라가다 두 지휘관에게 다가간다
    CAMP = [Vector(p) for p in ((12.8, -18.9, 3.2), (12.5, -18.8, 2.95), (12.0, -18.7, 2.7), (11.9, -17.9, 2.3))]; CAMT = [Vector(p) for p in ((9.8, -10.6, 1.7), (11.6, -10.2, 1.7), (13.2, -9.9, 1.72), (13.9, -9.9, 1.72))]; LN = (26, 27)
elif 's_' + AN in VW:
    p_, t_, l_ = VW['s_' + AN]; d0, d1, e0, e1 = {'atk': ((2.5, .4, .5), (-2.5, -.4, -.3), (.4, 0, 0), (-.6, 0, 0)), 'in': ((-3, -3, 3), (1.5, 1.5, -2), (0, 0, 0), (-3.0, 1.0, 0)), 'crit': ((-1.5, 0, -.5), (.8, .3, .8), (-1, 0, 0), (1.5, 0, .6)), 'col': ((.6, .3, 0), (-1.8, -.5, .7), (-2.0, 0, -.6), (2.0, 0, 0)), 'def': ((7, 4, -6), (-6, -4, 3), (1, 0, 0), (-1, 0, .5)), 'cho': ((5, -1, 1), (-4, 1, 0), (0, 0, 0), (-1, 0, 0)), 'wan': ((-.8, -.8, .3), (1.2, .6, -.2), (0, 0, 0), (.6, 0, 0)), 'hand': ((-.5, -.2, .1), (.6, .3, 0), (0, 0, 0), (0, 0, 0)), 'rit': ((-1.5, -.5, .6), (1.8, .8, -.8), (0, 0, 0), (.6, 0, 0)), 'area': ((-6, -4, 5), (5, 6, -5), (0, 0, 0), (0, 0, 0)), 'chk': ((-.7, -.4, .3), (.8, .5, -.2), (0, 0, 0), (0, 0, 0)), 'mtg': ((-.7, -.3, .15), (.6, .3, -.05), (0, 0, 0), (0, 0, 0))}[AN]; CAMP = [Vector(p_) + Vector(d0), Vector(p_), Vector(p_) + Vector(d1)]; CAMT = [Vector(t_) + Vector(e0), Vector(t_), Vector(t_) + Vector(e1)]; LN = (l_, l_)
elif AN == 'atk': CAMP = [Vector(p) for p in ((47, -15.8, 10.5), (42, -16.6, 10.2), (37, -17.2, 9.6))]; CAMT = [Vector(p) for p in ((15.5, -3.4, 3.4), (14.8, -3.6, 3.2), (14, -3.8, 2.9))]; LN = (28, 30)
elif AN == 'crit': CAMP = [Vector(p) for p in ((50, -13.5, 15), (54, -14.5, 18.5), (58, -15.5, 22))]; CAMT = [Vector(p) for p in ((8, 0.5, 6.2), (6, 1.0, 6.8), (4, 1.5, 7.4))]; LN = (28, 28)
else:
    CAMP = [Vector(p) for p in ((112, -17.5, 27), (104, -21, 30.5), (94, -25.5, 33.5), (83, -29.5, 35.5))]; CAMT = [Vector(p) for p in ((25, 1.5, 9.8), (24, 2.2, 10.4), (22.5, 2.8, 11.0), (21, 3.2, 11.4))]; LN = (29, 30)
co.cycles.use_motion_blur = AN != 'orb'
WK = []; SAG = None; DEB = []
def walkers(W_, path, L_, v):      # path 를 따라 걷는다. L_ = (떠난 거리, 옆으로 비킴, 걸음 어긋남)
    P_ = [Vector((*p, 0)) for p in path]
    for s0, off, ph in L_: WK.append((put(W_[0], *path[0], -.06), P_, s0, off, ph, v, W_))
def along(P_, d):
    for a, b in zip(P_, P_[1:]):
        L = (b - a).length
        if d <= L or b is P_[-1]: return a + (b - a) / L * d, (b - a) / L
        d -= L
EXITP = [(11.3, .8), (10.6, -4.5), (6.4, -10.5), (0, -11.25), (-40, -11.25)]      # 셔터 → 펌프차 뒤를 돌아 → 차 사이 통로로 서쪽
if AN == 'in':
    WM = [person('rescM', 'w%d' % i, 4) for i in range(10)]
if AN == 'col':      # 구조대가 작업자 두 명을 부축해 나오고, 모두 벗어난 뒤 한쪽이 무너진다
    RW, WW = [person('rescM', 'w%d' % i, 4) for i in range(10)], [person('workM', 'w%d' % i, 4) for i in range(10)]
    walkers(RW, EXITP, [(12.6, .32, 0), (15.2, .32, .4), (9.8, 0, .7), (11.0, .5, .2)], 1.75); walkers(WW, EXITP, [(12.65, -.30, .06), (15.25, -.30, .46)], 1.75)
    walkers(RW, [(10.6, -9.5), (6.2, -11.4), (0, -12.1), (-40, -12.1)], [(0, -.35, .3), (.2, .55, .8), (1.3, -.3, .15), (1.5, .5, .55)], 1.75)
if AN == 'wan':
    PW_ = [(9.6, -6.2), (10.9, -.6), (10.4, 3.6), (8.4, 7.2), (6.0, 9.6)]; STOP = 13.4
    walkers([person('cmdrM', 't%d' % i, 5) for i in range(10)] + [person('cmdrM', 'therm', 5)], PW_, [(1.9, -.50, 0)], 1.75); walkers([person('invM', 'w%d' % i, 6) for i in range(10)] + [person('invM', 'point', 6)], PW_, [(1.4, .62, .4)], 1.75)
ACT = []      # 배우: 장마다 자세를 이어 계산해 몸을 새로 만든다(끊김 없는 움직임)
def mixp(P, W):      # 자세 여럿을 비율대로 섞는다
    z3 = lambda v: np.array((*v, 0) if len(v) == 2 else v, float); return tuple(sum(w * z3(p[i]) for p, w in zip(P, W)) for i in range(6)) + (sum(w * p[6] for p, w in zip(P, W)),)
def seg(K, t):      # 때마다 정한 값 사이를 부드럽게
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return x + (y - x) * ease(max(0, (t - a) / (b - a)))
    return K[-1][1]
def hand_cmdr(t):      # 0~2.9 걸어온다 → 듣는다 → 5.3 무전기를 들어 지휘권 선언
    a, b = Vector((8.0, -13.25)), Vector((12.1, -12.35)); L = (b - a).length; v = 1.62; T1 = 2.9; tb = .7; d = v * t if t < T1 - tb else v * (T1 - tb) + v * tb * (lambda u: u - u * u / 2)(min(1, (t - T1 + tb) / tb)); d *= L / (v * (T1 - tb / 2)); p = a + (b - a) * (d / L); w = 1 - seg([(T1 - .55, 0), (T1 + .15, 1)], t); r = seg([(5.3, 0), (6.05, 1)], t); ta = .5 + .5 * math.sin(t * 5.2); lf = seg([(6.5, 0), (7.1, 1)], t)
    st, ra, wk = POSE['stand'], POSE['radio'], walkpose((d / 1.16 + .2) % 1); ra = list(ra); ra[2] = tuple(np.array(ra[2]) * (1 - lf) + np.array((.13, .36, 1.26)) * lf); ra[3] = tuple(np.array(ra[3]) * (1 - lf) + np.array((.36, .30, 1.22 + .035 * ta)) * lf); m = list(mixp((wk, st, ra), (w, (1 - w) * (1 - r), (1 - w) * r))); m[6] += .012 * math.sin(t * 1.9) * (1 - w)
    return p, seg([(2.4, 12.4), (3.2, 20), (5.2, 24), (6.1, 2)], t) + .9 * math.sin(t * 1.1), m, seg([(0, 0), (2.6, 4), (3.7, 2), (4.2, 34), (5.1, 30), (5.8, 14), (7.0, 20)], t) + (1 - w) * (1 - r) * 2 * math.sin(t * 2.3), True
def hand_first(t):      # 공장을 보며 지시하던 선착대장이 돌아서서 맞고, 불난 창을 가리키며 설명한다
    st, pt = POSE['stand'], POSE['point']; pr = ((.06, .13), (-.06, -.13), (.02, .33, 1.20), (.12, .30, 1.00), (.04, -.45, 1.52), (.10, -.74, 1.68), .02); g = ((.05, .13), (-.05, -.13), (.10, .33, 1.21), (.33, .24, 1.13), (.04, -.33, 1.20), (.16, -.30, 1.00), .05)
    a = 1 - seg([(1.7, 0), (2.4, 1)], t); b = seg([(3.6, 0), (4.15, 1), (5.15, 1), (5.75, 0)], t); c = seg([(2.7, 0), (3.2, 1), (3.6, .4), (4.1, 0)], t); m = list(mixp((st, pt, pr, g), (1 - a - max(b, 0) - c * (1 - b), a, b, c * (1 - b)))); m[3][2] += .02 * math.sin(t * 7) * c + .018 * math.sin(t * 4) * a; m[5][2] += .022 * math.sin(t * 6) * b; m[6] += .010 * math.sin(t * 1.7 + 1) + .05 * seg([(6.9, 0), (7.15, 1), (7.45, 0)], t)
    return Vector((13.75, -12.0)), seg([(1.8, 72), (2.8, 176), (3.6, 176), (4.2, 128), (5.2, 128), (5.9, 172)], t) + .8 * math.sin(t * 1.3), m, seg([(1.3, 0), (1.9, 38), (2.7, 8), (3.7, 6), (4.2, -26), (4.7, -26), (5.1, 24), (5.7, 4)], t), False
def actor(o, fn, t, kind, nm):
    p, yw, m, hd_, rad = fn(t); POSE['act'] = tuple(m); HEADY[0], RADIO[0] = hd_, rad; me = person(kind, 'act', 3 if nm == 'a0' else 8); HEADY[0], RADIO[0] = 0., False; old = o.data; o.data = me; old and old.users == 0 and bpy.data.meshes.remove(old); o.location = (p.x, p.y, gz(p.x, p.y)); o.rotation_euler[2] = math.radians(yw + 180)
if AN == 'hand':
    for i, fn in enumerate((hand_cmdr, hand_first)): ACT.append((put(bpy.data.meshes.new('act%d' % i)), fn, 'cmdr', 'a%d' % i))
    walkers([person('crewM', 'w%d' % i, 2) for i in range(10)], [(24.5, -8.6), (17.5, -6.6), (13.2, -4.2), (11.7, .5), (12.4, 6.0)], [(1.6, .35, 0), (0, -.35, .45)], 1.35)
    SWAY = [(o, o.rotation_euler[2], i) for i, o in enumerate(o for o in bpy.data.objects if o.name.startswith(('man2_crewM_brace', 'man2_crew_panel', 'man2_crew_radio')))]; print('흔들림', len(SWAY), flush=True)
else: SWAY = []
if AN == 'atk':      # 뒤따라 온 구조대원이 걸어 들어온다
    WM = [person('resc', 'w%d' % i, 4) for i in range(10)]
    WM = [person('rescM', 'w%d' % i, 4) for i in range(10)]; walkers(WM, [(2.0, -11.6), (6.6, -10.6), (11.0, -3.4)] if CUT != 'ask' else [(6.8, -11.0), (10.6, -10.2), (13.2, -4.4)], [(2.6, 0, 0), (1.2, -.5, .31), (0, .4, .62)], 1.4)
if AN == 'crit':
    WM = [person('crewM', 'w%d' % i, 2) for i in range(10)]
    walkers(WM, EXITP, [(.4, 0, 0), (1.9, .5, .37), (4.4, -.2, .74), (6.6, .4, .1), (9.4, -.3, .5), (11.8, .3, .85)], 1.95)
    ff = next(o for o in bpy.data.objects if o.name.startswith('fire_factory')).data; V0 = np.zeros(len(ff.vertices) * 3, np.float32); ff.vertices.foreach_get('co', V0); V0 = V0.reshape(-1, 3); wx, wy, wz = V0[:, 0] + 20, V0[:, 1] + 12, V0[:, 2]
    SAG = np.exp(-(((wx - 26) / 9.5) ** 2 + ((wy - 7) / 7.5) ** 2)) * np.clip((wz - 5.2) / 2.2, 0, 1); BOW = np.exp(-((wx - 27) / 8) ** 2) * np.clip(1 - np.abs(wy) / 1.6, 0, 1) * np.clip((wz - 1.5) / 5, 0, 1)
    dm = MB(); dm.box(0, 0, 0, 2.2, .9, .05, 'rBlue'); dm = dm.mesh('deb'); DEB = [(put(dm, x, -.9, 7.0), x, t0_, k) for x, t0_, k in ((25.5, 1.3, 1), (30, 2.2, -1), (21.6, 3.0, 1))]
for f in range(-1, NF + 2):
    t = min(1, max(0, f / (NF - 1))); u = t if AN != 'go' else .5 * t + .5 * ease(t); p, q_ = cr(CAMP, u), cr(CAMT, u)
    if AN == 'orb': g_ = math.radians(-90 - 360 * f / NF); p, q_ = Vector((27 + 88 * math.cos(g_), 9 + 82 * math.sin(g_), 62)), Vector((26, 9, 3))
    if E('TOPV'): p, q_ = Vector((20, -16, 84)), Vector((20, 8.5, 0))      # 위에서 본 한 장(방면도 바탕)
    if E('CAMV'): v_ = [float(x) for x in E('CAMV').split(',')]; p, q_ = Vector(v_[:3]), Vector(v_[3:6]); LN = (v_[6], v_[6])      # 구도 바탕으로 쓸 한 장(자리 · 보는 곳 · 렌즈)
    if E('THERM'): p, q_ = Vector((9.6, 7.3, 1.55)), Vector((4.6, 8.6, 1.15))      # 지휘대장이 열화상카메라로 보는 쪽(사람 없이 한 장)
    rot = (q_ - p).to_track_quat('-Z', 'Y').to_euler(); key(co, f, p, rot); cam.lens = LN[0] + (LN[1] - LN[0]) * t
for a in bpy.data.actions:
    try: cs = a.fcurves
    except Exception: cs = [c for l_ in a.layers for st in l_.strips for cb in st.channelbags for c in cb.fcurves]
    for c in cs:
        for k_ in c.keyframe_points: k_.interpolation = 'LINEAR'
# 경광등: 좌우가 번갈아 번쩍인다(재질 하나를 위치로 나눈다)
lb = M['lbar2'].node_tree; pb = lb.nodes['Principled BSDF']; bE = pb.inputs['Emission Strength']; ob_ = lb.nodes.new('ShaderNodeTexCoord'); sx_ = lb.nodes.new('ShaderNodeSeparateXYZ'); lb.links.new(ob_.outputs['Object'], sx_.inputs[0]); gt = lb.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0; lb.links.new(sx_.outputs['Y'], gt.inputs[0]); mxl = lb.nodes.new('ShaderNodeMapRange'); lb.links.new(gt.outputs[0], mxl.inputs['Value']); lb.links.new(mxl.outputs[0], bE); pb.inputs['Emission Color'].default_value = (1, .05, .03, 1)
def beacon(t): c = (t * 2.6) % 1; on = lambda c: 1 if (c % .5) < .16 or .24 < (c % .5) < .40 else 0; a, b = (on(c), 0) if c < .5 else (0, on(c)); return a, b
# 연기 결: 바람과 함께 흘러간다(제자리 무늬 위로 연기가 지나가는 것처럼 보이지 않게)
DR = []
for m in bpy.data.materials:
    if m.name.startswith('smoke') and m.use_nodes:
        N_, L_ = m.node_tree.nodes, m.node_tree.links; nz = [n for n in N_ if n.type == 'TEX_NOISE'][0]; src = nz.inputs['Vector'].links[0].from_socket; va = N_.new('ShaderNodeVectorMath'); va.operation = 'ADD'; L_.new(src, va.inputs[0]); L_.new(va.outputs[0], nz.inputs['Vector']); nz.noise_dimensions = '4D'; DR.append((va, nz))
fires = [(o, o.data.energy, i) for i, o in enumerate(o for o in bpy.data.objects if o.name.startswith('fire') and o.type == 'LIGHT')]; fires = [(o, e * 1, i) for o, e, i in fires]; beac = [o for o in bpy.data.objects if o.name.startswith('beac')]
VS, VD, VJ = bpy.data.volumes.get('smoke'), bpy.data.volumes.get('door'), [v for v in bpy.data.volumes if v.name.startswith('jet')]
if JET:
    from scipy.ndimage import gaussian_filter as gf
    JP = []
    for i, (a, b) in enumerate(JET):
        L = (b - a).length; P_ = np.array([tuple(a.lerp(b, t) + Vector((0, 0, L * .05 * 4 * t * (1 - t)))) for t in np.linspace(0, 1, 160)]); rs = np.random.RandomState(i); K_ = 60000; lo = P_.min(0) - 2.4; JP.append((L, P_, rs.rand(K_), rs.randn(K_, 3), np.abs(rs.randn(K_)), lo, np.ceil((P_.max(0) + 2.4 - lo) / .09).astype(int), 0.75 + .5 * np.random.RandomState(50 + i).rand(48)))
    def jetf(i, fr):
        L, P_, u, c, dz, lo, n, gust = JP[i]; ph = u + fr / FPS * 19 / L; t = (ph % 1) ** .88; g = gust[(np.floor(ph).astype(int) * 7 + (u * 48).astype(int)) % 48]; j = t * 158.9; k = j.astype(int); fr_ = (j - k)[:, None]; p = P_[k] * (1 - fr_) + P_[k + 1] * fr_; c_ = c * (.035 + .07 * t + 1.15 * np.maximum(0, t - .3) ** 2)[:, None]; c_[:, 2] -= dz * .5 * np.maximum(0, t - .4) ** 1.5; q = ((p + c_ - lo) / .09).astype(int); ok = ((q >= 0) & (q < n)).all(1); D = np.zeros(n, np.float32); np.add.at(D, tuple(q[ok].T), .55 * 26000 / 60000 * g[ok].astype(np.float32)); D = gf(D, .6) * 1.5 + gf(D, 2.0) * .8
        h_ = vdb.FloatGrid(); h_.copyFromArray(D, tolerance=.004); dx = .09; h_.transform = vdb.createLinearTransform([[dx, 0, 0, 0], [0, dx, 0, 0], [0, 0, dx, 0], [*[float(v) for v in lo + dx / 2], 1]]); h_.name = 'density'; h_.gridClass = vdb.GridClass.FOG_VOLUME; f = '%s/jet%d_%04d.vdb' % (OD, i, fr); vdb.write(f, grids=[h_]); return f
TC = float(E('TC', 1.7))      # 무너지기 시작하는 때(초)
def fall(t):
    for o, p0, q0, p1, q1, d in RUB:
        u = max(0, t - d); T_ = math.sqrt(2 * max(.2, p0.z - p1.z) / 9.8) * 1.25; k = min(1, u / T_); o.location = (p0.x + (p1.x - p0.x) * k, p0.y + (p1.y - p0.y) * k ** 1.3, p0.z + (p1.z - p0.z) * k * k + (.16 * math.sin(min(1, max(0, (u - T_) / .28)) * math.pi) if u > T_ else 0)); o.rotation_quaternion = q0.slerp(q1, k ** 1.15)
VU = bpy.data.volumes.get('dust'); LMP = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith(('lamp', 'work')) and 8 < o.location.x < 62 and -24 < o.location.y < 20]      # 무너지는 쪽 가로등: 전기가 끊겨 꺼진다
print('가로등', [(o.name, *[round(v, 1) for v in o.location]) for o, e_ in LMP], flush=True)
from bpy_extras.object_utils import world_to_camera_view as w2c
if E('HOOK'): exec(open(E('HOOK'), encoding='utf8').read())
if E('LOGO'): exec(open(E('LOGO3D', H_ + '/logo3d.py'), encoding='utf8').read())
JS = open('%s/label_%04d.jsonl' % (OD, F0), 'w')
for fr in range(F0, F1 + 1, FST):
    fp = '%s/a_%04d.png' % (OD, fr)
    t = fr / FPS; s.frame_set(fr); tm = time.time()
    for o, P_, s0, off, ph, v_, W_ in WK:
        hold = len(W_) > 10 and s0 + v_ * t > STOP + (s0 - 1.9)
        if hold: t_, t = t, (STOP - 1.9) / v_
        p_, n1 = along(P_, s0 + v_ * t); n2 = along(P_, s0 + v_ * t + .7)[1]; n_ = (n1 + n2).normalized(); o.location.x = p_.x - n_.y * off; o.location.y = p_.y + n_.x * off; o.location.z = gz(o.location.x, o.location.y); o.rotation_euler[2] = math.atan2(n_.y, n_.x) + math.pi; o.data = W_[10 if hold else int(((t * abs(v_) / 1.16 + ph) % 1) * 10)]
        if hold: t = t_; o.rotation_euler[2] += .22 * math.sin((t - (STOP - 1.9) / v_) * 1.1)      # 멈춰 서서 천천히 훑어본다
    for o, fn, k_, nm in ACT: actor(o, fn, t, k_, nm)
    for o, r0, i in SWAY: o.rotation_euler[2] = r0 + R(1.6) * math.sin(t * 2.1 + i * 1.9) + R(.7) * math.sin(t * 5.3 + i)
    if E('THERM'):
        for w_ in WK: w_[0].hide_render = True
        thermal()
    if AN == 'col': fall(max(0, t - TC))
    if SAG is not None:      # 지붕이 내려앉고 앞벽이 바깥으로 배가 나온다(붕괴 직전)
        k = .35 + .65 * ease(min(1, t / 3.8)); W_ = V0.copy(); W_[:, 2] -= 1.9 * k * SAG; W_[:, 1] -= .55 * k * BOW; ff.vertices.foreach_set('co', W_.ravel()); ff.update()
    for o, x, t0_, k in DEB: u = max(0, t - t0_); z_ = 7.0 - 4.9 * u * u; hit = math.sqrt((7.0 - .15) / 4.9); u = min(u, hit); o.location = (x, -.95 - .9 * u, max(.15, z_)); o.rotation_euler = (k * 2.6 * u, 1.2 * k * u, .5 * k * u); o.hide_render = t < t0_
    if VS: VS.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('SIM'), int(E('SIM0', 170)) + fr))
    if VD: VD.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('DSIM'), int(E('DSIM0', 50)) + fr))
    if VU: n_ = int((t - TC - .55) * FPS); VU.filepath = os.path.abspath('%s/f_%04d.vdb' % (E('DUST'), min(130, max(1, n_))))
    for i, v in enumerate(VJ): v.filepath = jetf(i, fr)
    for va, nz in DR: va.inputs[1].default_value = (-2.6 * t, 0, -4.2 * t); nz.inputs['W'].default_value = .35 * t
    for o, e0, i in fires: o.data.energy = e0 * (1 - .95 * min(1, max(0, (t - TC - .3) / .7)) if AN == 'col' and o.location.z < 5 else 1) * (.86 + .16 * math.sin(t * 11 + i * 2.1) * math.sin(t * 6.7 + i) + .10 * math.sin(t * 17 + i * 1.3))
    if AN == 'col': [setattr(o.data, 'energy', e_ * (1 - .97 * min(1, max(0, (t - TC - .3) / .4)))) for o, e_ in LMP]
    a, b = beacon(t); mxl.inputs['To Min'].default_value = .25 + 7 * a; mxl.inputs['To Max'].default_value = .25 + 7 * b
    for i, o in enumerate(beac): a2, b2 = beacon(t + i * .13); o.data.energy = 260 * max(a2, b2); o.location.y = .55 * (b2 - a2)
    if CONV:
        L = []
        for nm, b_, x0 in CONV: v = w2c(s, co, b_.matrix_world.translation + Vector((0, 0, 3.0 if nm == '지휘차' else 4.0))); L.append([nm, round(v.x, 5), round(v.y, 5), round(v.z, 2)])
        JS.write(json.dumps([fr, L], ensure_ascii=False) + '\n'); JS.flush()
    if SPOT: JS.write(json.dumps([fr, [[k_, round(v_.x, 5), round(v_.y, 5), round(v_.z, 2)] for k_, p_ in SPOT.items() for v_ in [w2c(s, co, Vector(p_))]]], ensure_ascii=False) + '\n'); JS.flush()
    if os.path.exists(fp) and not E('REDO'): continue
    if E('LOGO'): logo_render(fr); [os.remove(v.filepath) for v in VJ if OD in v.filepath]; print('장', fr, round(time.time() - tm, 1), 's', flush=True); continue
    s.render.filepath = fp; bpy.ops.render.render(write_still=True); [os.remove(v.filepath) for v in VJ if OD in v.filepath]; print('장', fr, round(time.time() - tm, 1), 's', flush=True)
