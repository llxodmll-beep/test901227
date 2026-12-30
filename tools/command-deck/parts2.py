"""여덟 단계 장면의 부품과 배치(2026-12-29): 셔터 하나 · 바깥 계단 공장, 안쪽(단면), 한쪽 붕괴, 단계별 차 · 수관 · 대원, 회의 자리.
단계: go 출동 · atk 공격전략 · in 고립 확인(지붕과 벽 위를 걷어 낸 단면) · crit 붕괴 조짐 · col 탈출과 붕괴 · def 방어전략 · cho 초진 · wan 완진 확인 · mtg 완진 전 단위지휘관 회의. scene.py 가 불러 쓴다."""
for k_, c_ in (('rGr2', '6E757C'), ('rGr3', '8C9298')): M[k_] = mat(k_, c_, .42, .3); weather(M[k_], soot=True)
M['blkS'] = mat('blkS', '0C0D0E', .9, 0, 0)
WINX = [4.3 + 4 * k for k in range(9)]
def gone(x, y): return 17.4 + .5 * math.sin(y * 1.9) + .3 * math.sin(y * 4.1) < x < 37.0 + .4 * math.sin(y * 2.3) and y < 12.2 + .6 * math.sin(x * 1.7)      # 무너지는 곳(앞쪽 동편)
def plan_s(q):
    for i, x in enumerate(WINX):
        if (STG == 'col' or FELL) and gone(x, .5): continue
        if STG != 'go' and x > 18: q.box(x - 20, -.03, 5.65, 2.75, .06, 1.42, 'sash') if 0 else [q.box(x - 20 + a, -.07, 5.65, .09, .14, 1.5, 'blkS') for a in (-1.36, 0, 1.36)]; [q.box(x - 20, -.07, 5.65 + a, 2.8, .14, .09, 'blkS') for a in (-.7, .7)]
        else: win(q, x - 20, 5.65, 2.6, 1.3, 3)
    if not ((STG == 'col' or FELL)): pdoor(q, -1.2, 'doorb')
    aircon(q, -13.6, -.45, 0); aircon(q, -17.2, -.45, 0); q.box(-8.5, -.2, 5.05, .2, .2, .2, 'trimg')
def plan_w(q):      # B방면: 아래 문 + 바깥 계단 + 위 문
    pdoor(q, -5.0, 'doorb'); win(q, 8.6, 5.4, 2.6, 1.2, 3); win(q, -8.6, 5.4, 2.6, 1.2, 3); T_ = q.T.copy(); n = 18
    for i in range(n): x = 7.6 - 7.0 * i / n; q.box(x, -.78, .2 * (i + 1) - .03, .34, 1.1, .05, 'tread')
    for y in (-.26, -1.32): q.box(4.1, y, 1.78, 7.95, .06, .24, 'yelP', (0, 27.2, 0)); q.tube((7.7, y, 1.15), (.5, y, 4.75), .025, 'yelP', 8); [q.tube((7.6 - 7.0 * i / 6, y, 3.6 * i / 6), (7.6 - 7.0 * i / 6, y, 3.6 * i / 6 + 1.05), .02, 'yelP', 6) for i in range(7)]
    q.box(-.5, -.78, 3.62, 2.2, 1.2, .08, 'tread'); [q.tube((x, -1.32, 0), (x, -1.32, 4.7), .045, 'galvd', 8) for x in (-1.5, .5)]; [q.tube((-1.5, -1.32, z), (.5, -1.32, z), .025, 'yelP', 8) for z in (4.15, 4.68)]
    q.T = T_ @ Matrix.Translation((-.5, 0, 3.66)); pdoor(q, 0, 'doorb', 0); q.T = T_
PLAN = dict(s=plan_s, w=plan_w)
# ── 안쪽 ──
def rack(q, x, y, L, seed, m='doorb'):
    r = random.Random(seed); [q.box(x + a * L / 2, y + b * .5, 1.5, .09, .09, 3.0, m) for a in (-1, 0, 1) for b in (-1, 1)]
    for z in (.16, 1.25, 2.3):
        [q.box(x, y + b * .5, z, L, .06, .12, 'tento') for b in (-1, 1)]; q.box(x, y, z + .05, L, .95, .03, 'galvd'); a = -L / 2 + .45
        while a < L / 2 - .3: w_ = r.uniform(.5, .85); h_ = r.uniform(.4, .8); q.box(x + a, y + r.uniform(-.08, .08), z + .07 + h_ / 2, w_, .75, h_, r.choice(('wood', 'wood', 'sack', 'whiteP', 'drumb', 'cont2')), (0, 0, r.uniform(-4, 4))); a += w_ + .12
def machine(q, x, y, s=1):
    q.box(x, y, .75, 2.6 * s, 1.5, 1.5, 'cont2'); q.box(x - .5 * s, y, 1.85, 1.2, 1.2, .8, 'galv'); q.box(x + .7 * s, y - .76, 1.0, .7, .05, .5, 'scr'); q.tube((x - .5 * s, y, 2.2), (x - .5 * s, y, 2.9), .18, 'galvd', 14); q.box(x + 1.7 * s, y, .55, .9, .9, 1.1, 'galvd'); [q.box(x, y + b, .02, 4.6 * s, .10, .012, 'lineY') for b in (-1.3, 1.3)]
def interior(q):
    """불난 공장 안(단면). 좌표는 공장 가운데가 원점 — 전역에서 (20, 12) 를 뺀 값"""
    X = lambda x: x - 20; Y = lambda y: y - 12
    [rack(q, X(x), Y(y), 5.2, i) for i, (x, y) in enumerate(((4.4, 6.2), (4.4, 10.6), (13.2, 14.6), (13.2, 18.2)))]; [machine(q, X(x), Y(y)) for x, y in ((21.0, 3.6), (27.6, 3.4), (18.8, 21.2))]
    q.T = Matrix.Translation((X(8.2), Y(15.6), .62)) @ Matrix.Rotation(R(16), 4, 'Z') @ Matrix.Rotation(R(74), 4, 'X') @ Matrix.Translation((0, 0, -1.4)); rack(q, 0, 0, 5.4, 9); q.T = Matrix.Identity(4); r = random.Random(4)      # 넘어진 선반이 나갈 길을 막았다
    for i in range(26): q.box(X(8.2) + r.gauss(0, 1.7), Y(14.2) + r.gauss(0, 1.0), .22, r.uniform(.3, .7), r.uniform(.3, .6), r.uniform(.25, .5), r.choice(('wood', 'sack', 'whiteP', 'wood')), (r.uniform(-20, 20), r.uniform(-20, 20), r.uniform(0, 180)))
    for i in range(90): x, y = r.uniform(20, 36.5), r.uniform(5.5, 20.5); q.box(X(x), Y(y), .3 + r.random() * .5, r.uniform(.5, 1.6), r.uniform(.3, 1.0), r.uniform(.3, 1.1), r.choice(('blkS', 'ash', 'beam')), (r.uniform(-14, 14), r.uniform(-14, 14), r.uniform(0, 180)))
    for i in range(260): x, y = r.uniform(20.5, 36), r.uniform(6, 20); q.box(X(x), Y(y), .22 + r.random() * .30, r.uniform(.08, .40), r.uniform(.06, .22), .12, r.choice(('ember', 'ember2', 'ember2')), (r.uniform(-30, 30), r.uniform(-30, 30), r.uniform(0, 180)))
    [q.box(X(11.5) + s * 1.6, Y(7.5), .125, .12, 14, .012, 'lineY') for s in (-1, 1)]
# ── 한쪽 붕괴: 판마다 처음 자리와 쓰러진 자리 ──
def rubble():
    from mathutils import Quaternion as Qt, Euler; r = random.Random(8); P = []; al = math.atan(.2); w = 2.42
    def pc(kind, sd):
        q = MB(); h = 3.05 if kind[0] == 'w' else 4.05; q.sheet((-w / 2, 0, -h / 2), (1, 0, 0), (0, 0, 1), w, h, 'wWhite' if kind[0] == 'w' else 'rBlue', .34, .05, .42, 5, warp=lambda x, z, p, n: n * (.16 * math.sin(x * 1.9 + sd) * math.sin(z * 1.3 + sd * 2) + (.30 * max(0, abs(z - h / 2) / h * 2 - .6) ** 2)))
        if kind == 'wu': [q.box(a, -.07, .10, .08, .12, 1.3, 'blkS') for a in (-.9, .9)]; [q.box(0, -.07, .10 + a, 1.9, .12, .08, 'blkS') for a in (-.62, .62)]; q.box(0, -.03, .10, 1.8, .05, 1.2, 'ash')
        q.box(0, .10, 0, .12, .10, h, 'beam'); so = lambda p: min(1, (.16 if kind[0] == 'w' else .42) + (.30 if kind[0] == 'w' else .5) * math.sin(p.x * 1.3 + sd) * math.sin(p.z * 1.1 + sd * 1.7)); return q.mesh('pc', soot=so)
    for i in range(8):
        x = 18.6 + i * 2.47; dl = .30 + abs(i - 3.0) * .11
        for kind, z, ry in (('wl', 2.4, -2.5), ('wu', 5.5, -5.4)):
            o = put(pc(kind, i * 1.7 + z), x, 0, z); a = Euler((R(90 + r.uniform(-9, 9)), R(r.uniform(-7, 7)), R(r.uniform(-13, 13)))).to_quaternion(); P.append((o, Vector((x, -.1, z)), Qt((1, 0, 0, 0)), Vector((x + r.uniform(-.4, .4), ry + r.uniform(-.5, .4), .30 + r.uniform(0, .22) + (.12 if kind == 'wu' else 0))), a, dl + (.05 if kind == 'wu' else .12)))
        for j, y in enumerate((1.7, 5.7, 9.7)):
            if min(math.hypot(x - a, y - b) - c * .62 for a, b, c in HOLE) < -.6 and STG == 'col': continue
            z = 7.15 + y * .2; o = put(pc('r', i + j * 2.3), x, y, z); q0 = Euler((R(-90) + al, 0, 0)).to_quaternion(); q1 = Euler((R(-90) + R(r.uniform(-38, 34)), R(r.uniform(-24, 24)), R(r.uniform(-30, 30)))).to_quaternion(); P.append((o, Vector((x, y, z)), q0, Vector((x + r.uniform(-.6, .6) + (1.0 if i == 0 else -.4 if i == 7 else 0), max(3.3, y + r.uniform(-.8, .5)), 1.15 + r.uniform(0, 1.3) + .10 * y)), q1, dl - .16 + j * .05))
    q = MB(); q.T = Matrix.Translation((0, 0, -1.1)); pdoor(q, 0, 'doorb', 0); P.append((put(q.mesh('pc'), 18.8, -.06, 1.1), Vector((18.8, -.06, 1.1)), Qt((1, 0, 0, 0)), Vector((18.7, -4.2, .62)), Euler((R(96), R(4), R(-11))).to_quaternion(), .34))      # 앞면 작은 문도 벽과 함께 넘어진다
    for o, p0, q0, p1, q1, d in P: o.rotation_mode = 'QUATERNION'; o.location = p1; o.rotation_quaternion = q1
    return P
# ── 단계별 차 · 수관 ──
def stage_go(hose, rod_noz):
    z = .035
    if 1:
        zi = z + (.12 if STG == 'in' else .0); PX = 3.3 if CUT == 'ask' else 0; o1, o2 = pumpout(PX, -8.6, -.06); down = lambda o, dx, yg: [o, (o[0] + dx * .15, -9.96, .74), (o[0] + dx * .4, -10.36, .565), (o[0] + dx * .8, -10.60, .30), (o[0] + dx * 1.3, -10.86, .06)]; hose(down(o1, .10, 0) + [(PX + .55, -11.45, z), (PX + 2.6, -11.75, z), (PX + 5.2, -11.0, z), (PX + 6.0, -8.6, z), (max(7.6, PX + 5.6), -6.0, z), (9.0, -4.2, z), (9.7, -1.8, z), (10.0, .3, .55), (10.5, 1.35, 1.05)], seed=11, wob=.09, still=(60, 0)); hose(down(o2, .16, 0) + [(PX + 1.0, -11.05, z), (PX + 2.8, -11.25, z), (PX + 4.7, -10.5, z), (PX + 5.4, -8.5, z), (PX * .55 + 7.8, -7.0, z), (PX * .3 + 10.6, -6.2, z), (12.6, -4.8, z), (13.0, -2.6, z), (13.0, -.4, .5), (13.4, .75, 1.05)], seed=12, wob=.09, still=(60, 0)); STG in ('atk', 'in') and rod_noz((10.45, 1.25, 1.06), (10.72, 1.48, 1.09)); STG in ('atk', 'in') and rod_noz((13.35, .65, 1.06), (13.62, .88, 1.09))
        hose([(-6.21, -8.9, .75), (-5.82, -8.96, .52), (-5.56, -9.35, .10), (-5.1, -10.5, z), (-3.4, -11.3, z), (PX - 1.35, -11.1, z), (PX - .72, -10.80, .10), (PX - .60, -10.56, .36), (PX - .57, -10.36, .565), (PX - .545, -10.0, .77), (PX - .538, -9.56, 1.03)], seed=13, wob=.10, still=(0, 64)); hose([(-37, -17.93, .52), (-36.98, -17.52, .44), (-36.86, -16.95, .24), (-36.5, -16.2, .10), (-35.6, -15.1, .05), (-33.6, -13.6, z), (-30.5, -12.3, z), (-26.5, -11.7, z), (-22, -11.5, z), (-17.5, -11.6, z), (-14.0, -11.5, z), (-11.95, -11.0, .06), (-11.77, -10.52, .42), (-11.77, -10.28, .72), (-11.77, -10.08, .885)], seed=14, still=(56, 56)); cp = MB(); coup(cp, (-37, -18.18, .52), (0, 1, 0), .07, 'redP'); cp.tube((-37, -18.4, .99), (-37, -18.4, 1.06), .035, 'chr', 6); cp.tube((-37.3, -18.4, 1.05), (-36.7, -18.4, 1.05), .016, 'chr', 10); put(cp.mesh('hydcp', .003, 2, smooth=40))
        if STG in ('atk', 'in'): JET.extend([(Vector((10.95, 1.68, 1.12)), Vector((23.0, 9.6, 2.3))), (Vector((13.85, 1.08, 1.12)), Vector((25.6, 5.6, 2.4)))])
        # 차는 대원이 모두 나올 때까지 그 자리에서 물을 댄다(먼저 물러나면 급수가 끊긴다)
        for f_, x, y in ((pumpT, PX, -8.6), (tankT, -11.5, -8.6), (rescT, -14.5, -13.9), (busT, -24, -13.9), (cmdT, 7.0, -15.2)): put(tkm if f_ is tankT else f_(BAY) if f_ is pumpT else f_(), x, y, -.06)
        ld = bpy.data.lights.new('bay', 'AREA'); ld.shape = 'RECTANGLE'; ld.size, ld.size_y, ld.energy, ld.color = 1.1, .12, 9, (1, .95, .86); lo_ = put(ld, PX - .23, -9.90, 1.74); lo_.rotation_euler = (math.radians(62), 0, 0)      # 조작반 칸 위 등
FLX = dict(atk=((24, 5, 3.0, 1500, .9), (20.3, -1.0, 6.2, 130, .4), (24.3, -1.0, 6.2, 140, .4), (28.3, -1.0, 6.2, 150, .4), (32.3, -1.0, 6.2, 130, .4), (31, 6, 3.0, 1200, .9)), crit=((24, 5, 3.0, 2400, .9), (31, 6, 3.0, 2000, .9), (20, 32.8, 8.2, 500, .8)), col=((24, 5, 3.0, 2400, .9), (31, 6, 3.0, 2000, .9)))
FLX['in'] = ((24, 8, 3.2, 1500, 1.0), (29, 13, 3.4, 1700, 1.0), (32, 7, 3.0, 1200, 1.0)); FLX['def'] = ((26, 4, 3.2, 3000, 1.2), (20, 32.8, 8.2, 500, .8))
MEN = dict(
 atk=((10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (.86, -10.50, 142, 'crew', 'panel'), (16.8, -13.4, 122, 'cmdr', 'point'), (15.0, -14.9, 104, 'crew', 'radio'), (18.3, -14.8, 128, 'crew', 'stand'), (7.4, -4.0, 60, 'crewM', 'stand'), (6.2, -4.6, 60, 'rescM', 'stand')),
 crit=((-1.5, -14.7, 40, 'cmdr', 'point'), (-2.9, -15.5, 44, 'crew', 'radio'), (-3.4, -14.3, 30, 'crew', 'stand'), (.86, -10.50, 142, 'crew', 'panel')),
 col=((-1.5, -14.7, 40, 'cmdr', 'radio'), (-2.9, -15.5, 44, 'crew', 'radio'), (-3.4, -14.3, 30, 'crew', 'stand'), (.86, -10.50, 142, 'crew', 'panel')),
 cho=((9.6, -3.2, 80, 'crewM', 'walk'), (12.4, -3.6, 95, 'crewM', 'walk'), (40.6, -15.4, 110, 'crew', 'radio'), (3.4, -15.0, 60, 'cmdr', 'radio'), (2.0, -15.6, 55, 'crew', 'stand'), (57.5, -9.6, 140, 'crew', 'panel'), (-10.8, -11.6, 40, 'crew', 'stand'), (16.4, -15.2, 80, 'crew', 'point'), (68, -11.6, 170, 'crew', 'stand')),
 wan=((12.6, -4.6, 70, 'crew', 'point'), (5.6, -4.0, 40, 'crew', 'radio')),
 mtg=((-17.7, -30.2, 141, 'cmdr', 'point'), (-21.7, -30.4, 34, 'crew', 'stand'), (-20.9, -31.5, 58, 'resc', 'stand'), (-19.6, -32.2, 78, 'crew', 'panel'), (-18.3, -32.0, 100, 'crew', 'stand'), (-20.9, -36.6, -40, 'crew', 'panel')))
MEN['in'] = ((10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (3.2, 19.6, -30, 'work', 'sit'), (4.6, 20.7, -60, 'work', 'sit'), (9.4, 10.6, 118, 'rescM', 'point'), (8.0, 9.4, 112, 'rescM', 'walk'), (10.6, 8.6, 100, 'rescM', 'walk'), (9.2, 7.2, 96, 'rescM', 'walk'), (.86, -10.50, 142, 'crew', 'panel'))
MEN['def'] = ((58.6, -9.6, 170, 'crew', 'radio'), (60.4, -9.9, 170, 'crew', 'point'), (66.4, -11.0, 200, 'crew', 'panel'), (77.4, -12.0, 200, 'crew', 'stand'), (-7.6, -12.8, 70, 'crew', 'radio'), (-15.6, -12.0, 40, 'crew', 'walk'), (-27.6, -11.6, 10, 'crew', 'panel'), (2.4, -15.6, 62, 'cmdr', 'point'), (1.0, -16.2, 60, 'crew', 'radio'), (66.8, 26.2, 170, 'crew', 'radio'), (70.6, 25.9, 95, 'crew', 'panel'), (-14.2, 26.0, 10, 'crew', 'radio'), (-32, 25.4, 80, 'crew', 'panel'))
RITM = ((9.3, -9.5, 74, 'rescM', 'stand'), (10.6, -9.4, 78, 'rescM', 'stand'), (9.2, -10.7, 74, 'rescM', 'stand'), (10.5, -10.6, 78, 'resc', 'radio'))      # RIT 는 다른 임무를 주지 않는다(SSG 9)
def stage_men(pm):
    for a in MEN.get(CUT or STG, ()): pm(*a)
    if STG in ('def', 'cho', 'wan', 'mtg'): put(cmdT(), -26, -26, -.10, 0); put(lifeT(), -29, -33, -.10, 0); [put(f_(), x, -5.2, -.06, 0) for f_, x in ((pumpT, -54), (rescT, -65), (busT, -75))]      # 선착 펌프차 · 구조대 차는 전원 탈출 뒤 물러나 있다
    if not CUT and STG in ('atk', 'crit', 'col'): rit_gear(pm); STG != 'col' and [pm(*a) for a in RITM]      # 무너질 때는 RIT 도 마지막 대원을 따라 물러난다(anim.py)
    if STG == 'mtg': meeting()
def picture(path, x, y, z, w, h_, rot, em=0):
    me = bpy.data.meshes.new('pic'); me.from_pydata([(-w / 2, 0, -h_ / 2), (w / 2, 0, -h_ / 2), (w / 2, 0, h_ / 2), (-w / 2, 0, h_ / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    m = bpy.data.materials.new('pic'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(path)); b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .5; L.new(t.outputs[0], b.inputs['Base Color'])
    if em: L.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = em
    me.materials.append(m); return put(me, x, y, z, rot)
def meeting():
    """완진 전 단위지휘관 회의: 전술상황판 · 드론 화면 · 드론 이착륙장. 판 그림은 BOARD · DVIEW 환경변수의 파일"""
    q = MB(); bx, by = -19.4, -28.9; q.box(bx, by + .05, 1.42, 2.5, .05, 1.4, 'whiteP'); [q.box(bx + s * 1.27, by, .95, .05, .06, 1.9, 'galv') for s in (-1, 1)]; [q.box(bx, by + .02, zz, 2.6, .07, .05, 'galv') for zz in (.70, 2.14)]; [q.box(bx + s * 1.27, by, .04, .08, .9, .05, 'galvd') for s in (-1, 1)]
    tx, ty = -16.4, -29.3; q.box(tx, ty, .74, 1.7, .75, .05, 'trimg'); [q.tube((tx + a * .75, ty + b * .3, 0), (tx + a * .75, ty + b * .3, .74), .02, 'galv', 8) for a in (-1, 1) for b in (-1, 1)]; q.box(tx, ty + .1, 1.24, 1.30, .06, .78, 'blk'); q.box(tx, ty + .12, .80, .3, .22, .06, 'blk'); q.box(tx - .5, ty - .24, .79, .3, .2, .04, 'fend')
    q.tube((-19, -39, .0), (-19, -39, .025), 1.5, 'tento', 40); q.tube((-19, -39, .025), (-19, -39, .035), 1.25, 'fend', 40); put(q.mesh('meet', .006, 1), 0, 0, -.10); put(droneT(), -19, -39, -.06, 30, 1.5)
    if E('BOARD'): picture(E('BOARD'), bx, by + .02, 1.42, 2.40, 1.32, 0)
    if E('DVIEW'): picture(E('DVIEW'), tx, ty + .06, 1.24, 1.22, .69, 0, 1.6)
if E('STAGE') in ('cho', 'wan', 'mtg'): [setattr(M[k_].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', .0 if E('STAGE') != 'cho' else .25) for k_ in ('ember', 'ember2')]
if E('STAGE') in ('wan', 'mtg'): [setattr(M[k_].node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', c_) for k_, c_ in (('ember', (.045, .040, .037, 1)), ('ember2', (.028, .026, .025, 1)))]      # 불씨까지 꺼진 뒤에는 재
if E('STAGE') == 'wan':      # 확인하러 들어간 안쪽: 물에 젖은 바닥 · 탄 선반(고립 장면의 선반과 같은 자리)
    for k_, *v_ in (('wetC', '7C7F80', .38), ('charA', '2A2624', .9), ('charB', '3E352E', .9), ('charM', '46382F', .7), ('ashG', '726E69', .95)): M[k_] = mat(k_, *v_)
    q = MB(); r = random.Random(21); q.box(8.2, 5.9, .112, 15.0, 11.2, .012, 'wetC'); [q.box(11.5 + s_ * 1.6, 5.4, .121, .12, 9.6, .008, 'lineY') for s_ in (-1, 1)]
    for i in range(420):      # 가장자리로 갈수록 많은 재와 부스러기
        x, y = r.uniform(.9, 15.6), r.uniform(.9, 11.4)
        if 8.0 < x < 14.6 and y < 9 and r.random() < .86: continue
        k = r.uniform(.05, .26); q.box(x, y, .13 + k * .2, k, k * r.uniform(.4, 1), k * .5, r.choice(('charA', 'charA', 'charB', 'ashG')), (r.uniform(-14, 14), r.uniform(-14, 14), r.uniform(0, 180)))
    for j, (cx, cy) in enumerate(((4.4, 6.2), (4.4, 10.2))):
        for a in (-1, 0, 1): [q.box(cx + a * 2.6, cy + b * .5, 1.55, .09, .09, 3.0, 'charM', (r.uniform(-2.5, 2.5), r.uniform(-2, 2), 0)) for b in (-1, 1)]
        for z in (.28, 1.30, 2.35):
            for sx in (-1, 1): sg = r.uniform(2, 6) * sx; [q.box(cx + sx * 1.3, cy + b * .5, z, 2.62, .06, .12, 'charM', (0, sg, 0)) for b in (-1, 1)]; q.box(cx + sx * 1.3, cy, z + .05, 2.55, .95, .03, 'charB', (0, sg, 0))
            for i in range(9): x = cx + r.uniform(-2.3, 2.3); h_ = r.uniform(.12, .52); q.box(x, cy + r.uniform(-.2, .2), z + .05 + h_ / 2, r.uniform(.3, .75), r.uniform(.35, .75), h_, r.choice(('charA', 'charB', 'charB', 'ashG')), (r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(-20, 20)))
    put(q.mesh('burntin', .01, 1))
# ── 평가 지표를 보여 주는 네 컷(CUT): hand 지휘권 인수 · rit 진입 전 안전 · area 소방력 배치 전체도 · chk 탈출 뒤 인원 점검 ──
SPOT = {}      # 화면 이름표 자리(이름 → 전역 좌표). anim.py 가 장마다 화면 좌표로 적는다
MEN['hand'] = ((10.7, -10.6, -20, 'crew', 'panel'),      # 지휘대장 · 선착대장은 anim.py 의 배우가 맡는다
  (10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (.86, -10.50, 142, 'crew', 'panel'), (17.6, -9.0, 100, 'crew', 'radio'))
MEN['rit'] = ((10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (9.3, -9.5, 74, 'rescM', 'stand'), (10.6, -9.4, 78, 'rescM', 'stand'), (9.2, -10.7, 74, 'rescM', 'stand'), (10.5, -10.6, 78, 'resc', 'radio'), (8.5, -2.3, 40, 'crewM', 'therm'), (15.4, -5.6, 110, 'crew', 'radio'), (.86, -10.50, 142, 'crew', 'panel'), (13.6, -9.6, 96, 'cmdr', 'point'), (12.2, -10.4, 92, 'crew', 'radio'), (-3.4, 4.6, 0, 'crewM', 'stand'))
MEN['area'] = MEN['def'] + tuple((-33.0 + 1.5 * i, -8.2 + 1.3 * j, 0, 'crew', 'stand') for i in range(5) for j in range(2)) + tuple((-30.0 + 1.5 * i, 31.6 + 1.2 * j, 0, 'crew', 'stand') for i in range(4) for j in range(2))
MEN['chk'] = ((-30.4, -13.2, 160, 'cmdr', 'radio'), (-30.1, -14.6, 160, 'crew', 'panel'), (-32.1, -10.9, 180, 'crew', 'panel'), (-34.1, -10.2, 0, 'crew', 'stand'), (-34.1, -11.3, 0, 'crew', 'stand'), (-35.3, -10.2, 0, 'crew', 'stand'), (-35.3, -11.3, 0, 'crew', 'stand'), (-30.9, -7.2, 180, 'resc', 'panel'), (-32.9, -6.5, 0, 'resc', 'stand'), (-32.9, -7.7, 0, 'resc', 'stand'), (-34.1, -7.1, 0, 'resc', 'stand'), (-34.4, -14.2, 20, 'work', 'sit'), (-33.8, -15.5, 30, 'work', 'stand'), (-35.4, -15.0, 25, 'crew', 'help'))
def tape(q, P, step=2.6):
    """통제선: 고깔 기둥 + 노랑 검정 띠"""
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / step)); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for i in range(n + 1): x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n; q.tube((x, y, 0), (x, y, 1.02), .03, 'tento', 10); q.tube((x, y, 0), (x, y, .06), .17, 'blk', 16)
        k = max(1, round(L / .34)); [q.box(x0 + (x1 - x0) * (i + .5) / k, y0 + (y1 - y0) * (i + .5) / k, .90, L / k, .012, .085, 'yelP' if i % 2 else 'blk', (0, 0, a)) for i in range(k)]
def cut_hand(pm): SPOT.update({'지휘대장': (12.1, -12.35, 2.15), '선착대장': (13.75, -12.0, 2.15), 'A방면': (22, -.3, 3.6)})
MEN['ask'] = MEN['hand'][1:5] + ((8.6, -16.7, 62, 'cmdr', 'point'), (7.3, -17.5, 50, 'crew', 'panel'), (14.6, -9.6, 84, 'resc', 'stand'), (15.9, -9.3, 88, 'resc', 'stand'), (4.16, -10.50, 142, 'crew', 'panel'))
def cut_ask(pm):      # 4쪽 배경의 바탕 구도: 보는 쪽을 가리는 맞은편 공장을 치운다
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and -14 < o.location.x < 70 and -60 < o.location.y < -17.9 and abs(o.location.x) > .01: bpy.data.objects.remove(o)
        elif o.type == 'MESH' and abs(o.location.x - 7) < .01 and abs(o.location.y + 15.2) < .01: o.location.x = 3.4      # 지휘차
def firewin():      # 불난 창 안쪽을 불빛으로 채운다(하얀 벽이 비치지 않게)
    q = MB(); [q.box(x, -.115, 5.65, 2.7, .02, 1.4, 'glow') for x in WINX if x > 18]; return put(q.mesh('fwin'))
def rit_gear(pm):
    """진입 전에 갖춘 안전 조치 — 공격전략부터 탈출까지 그대로 보인다"""
    q = MB(); tape(q, [(17.0, -.4), (17.0, -7.4), (38.6, -7.4)])
    for y0, x0, x1 in ((-2.9, 0, 0),):      # 탈출 방향 바닥 표시
        for k in range(3): [q.box(11.4 + s * .28, -2.0 - k * 1.1, .02 if k == 0 else -.04, .18, .85, .012, 'neon', (0, 0, -s * 40)) for s in (-1, 1)]
        for k in range(3): [q.box(-2.0 - k * 1.1, 6.95 + s * .28, .02, .85, .18, .012, 'neon', (0, 0, s * 40)) for s in (-1, 1)]
    q.box(10.0, -12.3, -.03, 1.6, 1.0, .03, 'tento'); [q.tube((9.5 + .3 * i, -12.6, .07), (9.5 + .3 * i, -12.0, .07), .085, 'silv', 14) for i in range(2)]; q.box(10.3, -12.3, .06, .6, .35, .18, 'blk')
    [q.tube((4.3 + s * .24, -1.75, .10), (4.3 + s * .24, -.12, 5.15), .035, 'silv', 10) for s in (-1, 1)]; [q.tube((4.06, -1.75 + 1.63 * i / 15, .10 + 5.05 * i / 15), (4.54, -1.75 + 1.63 * i / 15, .10 + 5.05 * i / 15), .018, 'silv', 8) for i in range(1, 15)]; put(q.mesh('ritg', .004, 1), 0, 0, 0)
def cut_rit(pm):
    rit_gear(pm); SPOT.update({'RIT 대기': (9.9, -10.0, 2.3), '내부 온도 확인': (8.5, -2.3, 2.1), '탈출용 사다리': (4.3, -.9, 3.4), '비상탈출로': (11.4, -4.3, .3), '두 번째 탈출로(B방면)': (-2.6, 6.95, 1.6), '통제선': (24, -7.4, 1.2)})
def strip(q, b, m, w=.7, z=.05):
    x0, y0, x1, y1 = b; [q.box((x0 + x1) / 2, y, z, x1 - x0 + w, w, .03, m) for y in (y0, y1)]; [q.box(x, (y0 + y1) / 2, z, w, y1 - y0, .03, m) for x in (x0, x1)]
def ambT():
    """구급차(소형 승합): 흰 바탕 · 주황 띠 · 119"""
    q, sh = MB(), MB(); sh.box(.35, 0, 1.42, 4.5, 1.95, 1.95, 'whiteP'); sh.box(-2.25, 0, .92, .95, 1.85, .85, 'whiteP'); q.box(-1.93, 0, 1.78, .42, 1.62, .72, 'gls', (0, 26, 0)); [q.box(.35, s * .985, 1.12, 4.45, .012, .34, 'orB') for s in (-1, 1)]; [q.box(x, s * .985, 1.85, 1.1, .014, .56, 'gls') for s in (-1, 1) for x in (-1.1, .3, 1.6)]
    [wheelT(q, x, s, False, .36, 1.9) for x in (-1.75, 1.75) for s in (-1, 1)]; [q.box(-1.2, s * .42, 2.50, .28, .62, .17, 'lbar2') for s in (-1, 1)]; [q.ball(-2.70, s * .66, .92, .13, 'hlam', (.6, 1.1, .8), 12, 6) for s in (-1, 1)]; o = [put(q.mesh('ambq', .006, 2)), put(sh.mesh('ambs', .13, 4, smooth=55))]; [o.append(text('119', .9, s * 1.0, 1.12, .34, M['whiteP'], (90, 0, 0 if s < 0 else 180), .28, .006)) for s in (-1, 1)]; return join(o, 'amb')
def cut_area(pm):
    for k_, c_ in (('zR', 'F0461E'), ('zO', 'F2A03A'), ('zB', '4C9BE8'), ('zG', '58B65C')): M[k_] = mat(k_, c_, .6, 0, 0, 1.6)
    q = MB(); strip(q, (-14.1, -14.1, 54.1, 38.1), 'zR', 1.0); strip(q, (-35.6, -9.6, -25.6, -5.4), 'zO'); strip(q, (-31.6, 30.4, -23.6, 33.6), 'zO'); strip(q, (-111, 35, -49, 69), 'zB', .9); strip(q, (-122, 35.5, -116.5, 67), 'zB', .8); strip(q, (-81.5, -45.5, -48.5, -21), 'zG', .9); put(q.mesh('zones'), 0, 0, 0)
    pu, re, am = pumpT(), rescT(), ambT(); [put(pu, -119, 40 + i * 11, -.06, 90) for i in range(3)]; [put((pu, tkm, re)[i % 3], x, y, .0, 90) for i, (x, y) in enumerate([(-105 + a * 8, r) for r in (61.5, 41.5) for a in range(6)])]; [put(am, -56, -24 - i * 5, 0, 0) for i in range(4)]
    t = tent(12, 10); put(t.mesh('med'), -74, -39, -.08); t = tent(10, 8); put(t.mesh('tri'), -75, -27, -.08)
    for i in range(12): pm(-88 + 3.0 * (i % 6) , 51 + 1.6 * (i // 6), 0, 'crew', 'stand')
    SPOT.update({'위험구역': (20, -14.1, .5), '직전대기': (-30.6, -7.5, 2.4), '직전대기 ': (-27.6, 32, 2.4), '자원대기소 · 대기 2단계': (-80, 52, 3), '대기 1단계': (-119, 51, 3.4), '임시의료소': (-66, -33, 4), '현장지휘소': (-14, -26, 4), 'D방면 비움': (62, 12, .5), 'A방면': (20, -7, .5), 'B방면': (-5, 11, .5), 'C방면': (20, 29, .5)})
def cut_chk(pm):
    SPOT.update({'지휘대장': (-30.4, -13.2, 2.15), '진압대 인원 보고': (-32.1, -10.9, 2.15), '구조대 인원 보고': (-30.9, -7.2, 2.15), '구조된 작업자 2명': (-33.7, -15.5, 2.1)})
