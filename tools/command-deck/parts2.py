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
    for o, p0, q0, p1, q1, d in P: o.rotation_mode = 'QUATERNION'; o.location = p1; o.rotation_quaternion = q1
    return P
# ── 단계별 차 · 수관 ──
def stage_go(hose, rod_noz):
    z = .035
    if STG in ('atk', 'in'):
        zi = z + (.12 if STG == 'in' else .0); hose([(1.6, -7.32, .75), (2.4, -6.4, z), (6.0, -6.3, z), (9.0, -4.6, z), (9.7, -1.8, z), (10.0, .3, .55), (10.5, 1.35, 1.05)], seed=11, wob=.16); hose([(2.6, -7.32, .75), (3.6, -6.7, z), (9.0, -7.0, z), (12.6, -5.2, z), (13.0, -2.6, z), (13.0, -.4, .5), (13.4, .75, 1.05)], seed=12, wob=.16); rod_noz((10.45, 1.25, 1.06), (10.72, 1.48, 1.09)); rod_noz((13.35, .65, 1.06), (13.62, .88, 1.09))
        hose([(-6.4, -8.9, .75), (-6.0, -10.6, z), (-3, -11.2, z), (-.6, -10.9, z), (.3, -9.88, .75)], seed=13); hose([(-37, -18.05, .55), (-36.4, -16.6, z), (-28, -11.6, z), (-18, -11.4, z), (-13.0, -10.9, z), (-12.0, -9.88, .75)], seed=14)
        JET.extend([(Vector((10.95, 1.68, 1.12)), Vector((23.0, 9.6, 2.3))), (Vector((13.85, 1.08, 1.12)), Vector((25.6, 5.6, 2.4)))])
        for f_, x, y in ((pumpT, 0, -8.6), (tankT, -11.5, -8.6), (rescT, -14.5, -13.9), (busT, -24, -13.9), (cmdT, 7.0, -15.2)): put(tkm if f_ is tankT else f_(), x, y, -.06)
    else:      # 철수: 수관은 그 자리에 두고 나온다. 차는 붕괴 우려 거리 밖
        hose([(-24.5, -8.0, .3), (-20, -7.2, z), (-6, -7.6, z), (4, -6.2, z), (9.0, -4.6, z), (9.8, -1.6, z)], seed=15); hose([(-24.5, -8.8, .3), (-18, -9.0, z), (0, -8.6, z), (9, -7.0, z), (12.8, -5.0, z), (13.0, -1.6, z)], seed=16)
        for f_, x, y in ((pumpT, -30, -8.6), (tankT, -30, -14.6), (rescT, -54, -8.6), (busT, -64, -8.6), (cmdT, -26, -26), (lifeT, -29, -33)): put(tkm if f_ is tankT else f_(), x, y, -.06)
FLX = dict(atk=((24, 5, 3.0, 1500, .9), (20.3, -1.0, 6.2, 130, .4), (24.3, -1.0, 6.2, 140, .4), (28.3, -1.0, 6.2, 150, .4), (32.3, -1.0, 6.2, 130, .4), (31, 6, 3.0, 1200, .9)), crit=((24, 5, 3.0, 2400, .9), (31, 6, 3.0, 2000, .9), (20, 32.8, 8.2, 500, .8)), col=((24, 5, 3.0, 2400, .9), (31, 6, 3.0, 2000, .9)))
FLX['in'] = ((24, 8, 3.2, 1500, 1.0), (29, 13, 3.4, 1700, 1.0), (32, 7, 3.0, 1200, 1.0)); FLX['def'] = ((26, 4, 3.2, 3000, 1.2), (20, 32.8, 8.2, 500, .8))
MEN = dict(
 atk=((10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (3.0, -10.3, 92, 'crew', 'panel'), (16.8, -13.4, 122, 'cmdr', 'point'), (15.0, -14.9, 104, 'crew', 'radio'), (18.3, -14.8, 128, 'crew', 'stand'), (7.4, -4.0, 60, 'crewM', 'stand'), (6.2, -4.6, 60, 'rescM', 'stand')),
 crit=((-1.5, -14.7, 40, 'cmdr', 'point'), (-2.9, -15.5, 44, 'crew', 'radio'), (-3.4, -14.3, 30, 'crew', 'stand'), (-24.2, -11.2, 5, 'crew', 'panel')),
 col=((-1.5, -14.7, 40, 'cmdr', 'radio'), (-2.9, -15.5, 44, 'crew', 'radio'), (-3.4, -14.3, 130, 'crew', 'point'), (-24.2, -11.2, 5, 'crew', 'panel')),
 cho=((9.6, -3.2, 80, 'crewM', 'walk'), (12.4, -3.6, 95, 'crewM', 'walk'), (38.6, -11.4, 110, 'crew', 'radio'), (3.4, -13.6, 60, 'cmdr', 'radio'), (2.0, -14.4, 55, 'crew', 'stand'), (57.5, -9.6, 140, 'crew', 'panel'), (-10.8, -11.6, 40, 'crew', 'stand'), (16.4, -11.0, 80, 'crew', 'point'), (68, -11.6, 170, 'crew', 'stand')),
 wan=((9.2, -3.0, 84, 'cmdr', 'therm'), (10.7, -3.5, 90, 'crew', 'therm'), (12.6, -4.6, 70, 'crew', 'point'), (7.4, -5.0, 78, 'crew', 'radio')),
 mtg=((-17.7, -30.2, 141, 'cmdr', 'point'), (-21.7, -30.4, 34, 'crew', 'stand'), (-20.9, -31.5, 58, 'resc', 'stand'), (-19.6, -32.2, 78, 'crew', 'panel'), (-18.3, -32.0, 100, 'crew', 'stand'), (-20.9, -36.6, -40, 'crew', 'panel')))
MEN['in'] = ((10.15, .55, 36, 'crewM', 'brace'), (9.75, -.75, 58, 'crewM', 'brace'), (13.05, .0, 36, 'crewM', 'brace'), (12.7, -1.3, 58, 'crewM', 'brace'), (3.2, 19.6, -30, 'work', 'sit'), (4.6, 20.7, -60, 'work', 'sit'), (9.4, 10.6, 118, 'rescM', 'point'), (8.0, 9.4, 112, 'rescM', 'walk'), (10.6, 8.6, 100, 'rescM', 'walk'), (9.2, 7.2, 96, 'rescM', 'walk'), (3.0, -10.3, 92, 'crew', 'panel'))
MEN['def'] = ((58.6, -9.6, 170, 'crew', 'radio'), (60.4, -9.9, 170, 'crew', 'point'), (66.4, -11.0, 200, 'crew', 'panel'), (77.4, -12.0, 200, 'crew', 'stand'), (-6.4, -12.0, 70, 'crew', 'radio'), (-15.6, -12.0, 40, 'crew', 'walk'), (-27.6, -11.6, 10, 'crew', 'panel'), (2.4, -15.6, 62, 'cmdr', 'point'), (1.0, -16.2, 60, 'crew', 'radio'), (66.8, 26.2, 170, 'crew', 'radio'), (70.6, 25.9, 95, 'crew', 'panel'), (-14.2, 26.0, 10, 'crew', 'radio'), (-32, 25.4, 80, 'crew', 'panel'))
def stage_men(pm):
    for a in MEN.get(STG, ()): pm(*a)
    if STG in ('def', 'cho', 'wan', 'mtg'): put(cmdT(), -26, -26, -.06, 0); put(lifeT(), -29, -33, -.06, 0)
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
    q.tube((-19, -39, -.04), (-19, -39, -.025), 1.5, 'tento', 40); q.tube((-19, -39, -.025), (-19, -39, -.015), 1.25, 'fend', 40); put(q.mesh('meet', .006, 1)); put(droneT(), -19, -39, 0, 30, 1.5)
    if E('BOARD'): picture(E('BOARD'), bx, by + .02, 1.42, 2.40, 1.32, 0)
    if E('DVIEW'): picture(E('DVIEW'), tx, ty + .06, 1.24, 1.22, .69, 0, 1.6)
if E('STAGE') in ('cho', 'wan', 'mtg'): [setattr(M[k_].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', .0 if E('STAGE') != 'cho' else .25) for k_ in ('ember', 'ember2')]
