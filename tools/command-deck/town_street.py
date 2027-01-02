"""16 · 17쪽 출동 영상(2027-01-01 사용자 승인 콘티): 선착대장 21쪽 그림체의 공장 거리. anim.py 가 차 모형을 만든 뒤 HOOK 으로 실행한다.
거리는 82m(CL) 한 칸이 되풀이되고 카메라 · 출동대 · 먼 산이 함께 달린다 → 한 칸을 달리면 첫 장과 똑같아 이음매가 없다.
하늘은 town_post.py 로 만든 둥근 그림(SKYF), 연기 자리는 가림 그림(_m.png)으로 남겨 town_post.py 가 산 앞 · 건물 뒤에 세운다. 환경: SHOT=follow|desc|near|swoop|pov|radio, F0 F1 FS"""
SH = E('SHOT'); CL = 82.0; N_ = 144; V_ = CL / (N_ / 24); YL = -12.35
# 1) 쓸 모형만 챙기고 옛 거리를 비운다
CARM = list(CR); me, W_ = movingT(pumpT); PB = put(me, 0, YL, -.06, 180); WP = []
for wm_, x, y, r in W_: w_ = put(wm_, x, y, r); w_.parent = PB; WP.append((w_, x, y, r))
def rear119(b, nm, mt='redP', sz=1.02):      # 뒤쪽 119 를 크고 곧은 글자로(작고 기울어 멀리서 110 으로 읽혔다): 옛 글자 면을 지우고 새로 단다
    import bmesh
    me_ = b.data; mi = [i for i, m in enumerate(me_.materials) if m and m.name.split('.')[0] == mt]; bm = bmesh.new(); bm.from_mesh(me_); xm = max(v.co.x for v in bm.verts); seen, hit = set(), []
    for f0 in bm.faces:
        if f0 in seen or f0.material_index not in mi or f0.calc_center_median().x < xm - .6: continue
        st, isl = [f0], []; seen.add(f0)
        while st:
            f1 = st.pop(); isl.append(f1)
            for e_ in f1.edges:
                for f2 in e_.link_faces:
                    if f2 not in seen: seen.add(f2); st.append(f2)
        V = [v.co for f1 in isl for v in f1.verts]; y = [v.y for v in V]; z = [v.z for v in V]; x = [v.x for v in V]
        if max(x) - min(x) < .03 and .03 < max(y) - min(y) < .5 and .12 < max(z) - min(z) < .7 and abs(sum(y) / len(y)) < .7 and min(z) > 1.1: hit.append((isl, min(y), max(y), min(z), max(z), max(x)))
    print('뒤 글자', nm, [(round(h[1], 2), round(h[2], 2), round(h[3], 2), round(h[4], 2), round(h[5], 2), len(h[0])) for h in hit], flush=True)
    if not hit: bm.free(); return
    zc = (min(h[3] for h in hit) + max(h[4] for h in hit)) / 2; xx = max(h[5] for h in hit); bmesh.ops.delete(bm, geom=[f1 for h in hit for f1 in h[0]], context='FACES'); bm.to_mesh(me_); bm.free()
    o = text('119', xx, 0, zc, sz, M[mt], (90, 0, 90), .0, .004); o.data.space_character = 1.12; o.parent = b
rear119(PB, '펌프차'); rear119(CONV[1][1], '구조공작차'); rear119(CONV[2][1], '구조버스', 'neon', .62)
fl_ = [(CONV[0][1], 0), (PB, 11.6), (CONV[1][1], 24.0), (CONV[2][1], 36.2)]
keep = set(); [keep.update([b, *b.children_recursive]) for b, g in fl_]; keep.update(o for o in bpy.data.objects if o.name.startswith(('hill', 'far', 'grove')) or o.parent and o.parent.name.startswith('grove') or o in (co, bpy.data.objects['sun']))
for o in list(bpy.data.objects):
    if o not in keep: bpy.data.objects.remove(o)
# 2) 빛 · 빛깔(선착대장 town.py)
s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = .42; s.render.film_transparent = False; s.view_layers[0].use_pass_object_index = True
el_ = wd.node_tree.nodes['Color Ramp'].color_ramp.elements; el_[0].color = lin('E39A93'); el_[1].position = .16; el_[1].color = lin('9A80B8'); el_[2].position = .6; el_[2].color = lin('4E509A'); wd.node_tree.nodes['Background'].inputs[1].default_value = .88
wn_ = wd.node_tree.nodes; wl_ = wd.node_tree.links; ev = wn_.new('ShaderNodeTexEnvironment'); ev.image = bpy.data.images.load(E('SKYF')); b2 = wn_.new('ShaderNodeBackground'); b2.inputs[1].default_value = 2 ** -.42; wl_.new(ev.outputs[0], b2.inputs[0]); lp_ = wn_.new('ShaderNodeLightPath'); mx_ = wn_.new('ShaderNodeMixShader'); ow = [n for n in wn_ if n.type == 'OUTPUT_WORLD'][0]; wl_.new(lp_.outputs['Is Camera Ray'], mx_.inputs[0]); wl_.new(wn_['Background'].outputs[0], mx_.inputs[1]); wl_.new(b2.outputs[0], mx_.inputs[2]); wl_.new(mx_.outputs[0], ow.inputs[0])
l = bpy.data.lights['sun']; so = bpy.data.objects['sun']; l.energy = 1.3; l.angle = R(14); l.color = (1, .74, .62); so.rotation_euler = (R(52), R(-20), R(20))
M['lampE'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4
for k, c, st in (('route', 'FF6A10', 1.0), ('chev', 'FFF1DC', 1.15)): M[k] = mat(k, c, .3, 0, 0, st)
def tint(k, h, ro=None): b = M[k].node_tree.nodes['Principled BSDF']; return b
def repaint(k, src, h):      # 때 묻은 결은 두고 색만 바꾼 새 재질
    m = M[src].copy(); m.name = k; M[k] = m; c0 = lin(h)
    for n in m.node_tree.nodes:
        if n.type == 'MIX' and n.data_type == 'RGBA':
            for i_ in n.inputs:
                if i_.type == 'RGBA' and not i_.links: v = i_.default_value; f_ = max(v[:3]) / max(1e-4, max(BASE_[src])); i_.default_value = (*[min(1, c * f_) for c in c0[:3]], 1)
        if n.type == 'BSDF_PRINCIPLED' and not n.inputs['Base Color'].links: n.inputs['Base Color'].default_value = c0
BASE_ = {k: max(([i_.default_value[:3] for n in M[k].node_tree.nodes if n.type == 'MIX' and n.data_type == 'RGBA' for i_ in n.inputs if i_.type == 'RGBA' and not i_.links] or [(.5, .5, .5)]), key=max) for k in ('rGray', 'wWhite')}
for k, h in (('rA', '9C4A3A'), ('rB', '4F7A66'), ('rC', '5C6C8C'), ('rD', 'A79A86'), ('rE', '6B7078'), ('rF', '7A5A4C'), ('rG', '3F6F86')): repaint(k, 'rGray', h)
for k, h in (('wA', 'E4D6BC'), ('wB', 'B9C7CE'), ('wC', 'D9DAD6'), ('wD', 'C98F6C'), ('wE', '9FB3A2'), ('wF', 'B8B0C0')): repaint(k, 'wWhite', h)
# 3) 거리 한 칸
rn = random.Random(5); CELL = []      # (메시, x, y, z, 방향, 크기, 창 무늬 번호)
def add(me, x, y, z=0, r=0, k=1, pi=0): CELL.append((me, x, y, z, r, k, pi))
SP_ = [(1.5, 33.5), (45.5, 79.5)]; WL, RF = ('wA', 'wB', 'wC', 'wD', 'wE', 'wF'), ('rA', 'rC', 'rB', 'rE', 'rD', 'rG', 'rF'); c_ = 0
for ri, (y0, sd) in enumerate(((0, 's'), (-44, 'n'), (34, 's'), (-78, 'n'), (68, 's'), (-112, 'n'), (102, 's'), (-146, 'n'))):
    for bi, (a, b) in enumerate(SP_):
        h = (6.4, 8.0, 7.2, 6.0, 7.6, 6.8)[(ri * 2 + bi) % 6]; w = b - a; dp = 24 if ri < 2 else 23
        q = factory('sf%d' % c_, w, dp, H=h, wall=WL[(c_ * 5 + 1) % 6], roof=RF[(c_ * 3 + 2) % 7], tr=('trim', 'trimg')[c_ % 2], seed=c_ * 7 + 4, ridge='xy'[c_ % 3 == 1], doors=((sd, .28 + .1 * (c_ % 3), 5.0, 4.5), (sd, .74, 4.6, 4.3)) if c_ % 2 else ((sd, .5, 5.4, 4.6),), rise=.2)
        add(q.mesh('sf%d' % c_), (a + b) / 2, y0 + dp / 2, 0, 0, 1, c_ + 1); c_ += 1
g = MB(); L2 = CL / 2; Y0, Y1 = -16.9, -3.1
g.box(L2, 5, -.3, CL, 420, .4, 'cyard'); g.box(L2, (Y0 + Y1) / 2, -.09, CL, Y1 - Y0, .06, 'asph'); [g.box(39.5, y, -.088, 8.0, w, .06, 'asph2') for y, w in ((70, 146), (-90, 146))]
for i in range(20):
    x = i * 4.1 + 1.0
    if not 32.5 < x < 46: g.box(x, -10, -.052, 2.1, .15, .012, 'lineY')
for y in (-16.35, -3.65): g.box(16.5, y, -.052, 33, .12, .012, 'lineW'); g.box(64, y, -.052, 36, .12, .012, 'lineW')
for sx in (33.6, 45.4): [g.box(sx, -15.9 + i * .98, -.05, 2.6, .52, .014, 'lineW') for i in range(13)]
for y, k_ in ((-2.2, -1), (-17.8, 1)):
    for a, b in ((0, 34.6), (44.4, 82)): g.box((a + b) / 2, y, -.03, b - a, 1.7, .16, 'pave'); g.box((a + b) / 2, y + k_ * .86, -.01, b - a, .16, .2, 'kerb')
for x, y in ((12, -10.9), (58, -8.6), (39, -12.6)): g.tube((x, y, -.06), (x, y, -.048), .36, 'fend', 24); g.tube((x, y, -.06), (x, y, -.045), .31, 'asph2', 24)
add(g.mesh('sground'), 0, 0, 0)
lp = MB(); LAMPS = []
for x, y, d_ in ((20.0, -18.0, 1), (61.0, -18.0, 1), (3.0, -2.0, -1), (52, -2.0, -1)):
    lp.tube((x, y, 0), (x, y, 7.6), .08, 'galvd', 10, .055); lp.tube((x, y, 7.6), (x, y + d_ * 1.9, 7.9), .045, 'galvd', 8); lp.box(x, y + d_ * 2.1, 7.9, .26, .62, .10, 'fend'); lp.box(x, y + d_ * 2.1, 7.84, .20, .52, .03, 'lampE'); LAMPS.append((x, y + d_ * 2.1, 7.75))
PX_ = (9.0, 36.0, 63.0); UP = upole(); [add(UP, x, -2.4, 0, 90) for x in (9.0, 50.0, 73.0)]
ps = [9.0, 50.0, 73.0, 91.0]
for a, b in zip(ps, ps[1:]):
    for z, dy in ((10.2, -1), (10.2, -.35), (10.2, .35), (10.2, 1), (8.4, .1)): pts = [(a + (b - a) * t, -2.4 + dy, z - (b - a) ** 2 * .0011 * 4 * t * (1 - t)) for t in (i / 12 for i in range(13))]; [lp.tube(p, q_, .02, 'blk', 5, cap=False) for p, q_ in zip(pts, pts[1:])]
add(lp.mesh('slamp'), 0, 0)
TT = [tree(5.2, 1), tree(4.2, 5), tree(4.8, 9)]
for i, x in enumerate((5.5, 13.5, 17.5, 24.5, 29.5, 47.5, 55.5, 60, 66.5, 78)): add(TT[i % 3], x, -1.9, .04, rn.uniform(0, 360), rn.uniform(.75, 1.08))
for i, x in enumerate((3.5, 10.5, 15, 26, 31, 49, 54.5, 67.5, 73, 79.5)): add(TT[(i + 1) % 3], x, -18.5, .04, rn.uniform(0, 360), rn.uniform(.75, 1.05))
P5, P9 = pallets(5, 1), pallets(9, 2); LB, LD, LS = load('box', 2), load('drum', 3), load('sack', 1); hy = hydrant()
for m_, x, y, r_ in ((P9, 7.8, -.75, 3), (LD, 22.0, -.75, 0), (LB, 62.2, -.75, -5), (P5, 76, -.8, 0), (LD, 7, -19.2, 0), (P9, 58, -19.25, 5), (LS, 64, -19.2, 0), (hy, 32.0, -1.5, 0), (hy, 46.6, -18.3, 0), (container('cont1'), 36.9, 8.0, 90), (container('cont3'), 42.2, -30, 90), (container('cont2'), 41.8, 47, 90)): add(m_, x, y, 0, r_)
# 길가 차: 모두 다른 차가 이어 나온다(같은 차가 나란히 서지 않게). 북쪽은 마주 오는 방향
# 뒷등은 꺼 둔다(세워 둔 차) · 차체 색을 나눠 같은 차가 잇달아 나오지 않게 · 횡단보도 · 소화전 앞 5m 는 비운다
for m in bpy.data.materials:
    if m.name.split('.')[0] in ('tl', 'tlin', 'sg', 'hlamO', 'hl') and m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .03
def windshield(me, a, b, W, tp, top):
    """앞유리: 검은 테 + 유리 + 와이퍼(원본 차는 뒷모습만 쓰던 것이라 앞유리가 없었다)"""
    import bmesh
    ms = [m.name.split('.')[0] if m else '' for m in me.materials]
    for n_ in ('trim', 'glass'):
        if n_ not in ms: me.materials.append(next(m for m in bpy.data.materials if m.name.split('.')[0] == n_)); ms.append(n_)
    bm = bmesh.new(); bm.from_mesh(me); d = Vector((b[0] - a[0], 0, b[1] - a[1])); nn = Vector((-d.z, 0, d.x)).normalized(); nn = nn if nn.x > 0 else -nn; mid = min(1.02, top * .62)
    hw = lambda z: W / 2 * (1 - tp * max(0, (z - mid) / (top - mid)))
    def quad(u0, u1, s0, s1, off, mi):      # u = 위(0) → 아래(1), s = 좌(-1) → 우(1)
        v = []
        for u, s_ in ((u0, s0), (u0, s1), (u1, s1), (u1, s0)): p = Vector((a[0], 0, a[1])) + d * u + nn * off; v.append(bm.verts.new((-s_ * hw(p.z), p.x, p.z)))
        f = bm.faces.new(v); f.material_index = mi; f.normal_update()
        if f.normal.y < 0: f.normal_flip()
    quad(.10, .97, -.90, .90, .012, ms.index('trim')); quad(.15, .91, -.86, .86, .018, ms.index('glass')); quad(.86, .885, -.70, -.05, .024, ms.index('trim')); quad(.86, .885, .02, .66, .024, ms.index('trim')); bm.to_mesh(me); bm.free()
for ci, g_ in ((0, ((.35, 1.47), (1.15, 1.0), 1.78, .13, 1.47)), (1, ((.45, 1.76), (1.15, 1.14), 1.88, .13, 1.76)), (2, ((1.1, 1.92), (1.9, 1.2), 1.9, .13, 1.94)), (3, ((.35, 1.47), (1.15, 1.0), 1.78, .13, 1.47)), (4, ((1.95, 1.98), (2.42, 1.22), 1.7, 0, 2.0)), (5, ((.35, 1.47), (1.15, 1.0), 1.78, .13, 1.47)), (6, ((.45, 1.76), (1.15, 1.14), 1.88, .13, 1.76))):
    me_ = CARM[ci]; c_ = np.array([v.co[:] for v in me_.vertices]); print('차', ci, me_.name, c_.min(0).round(2), c_.max(0).round(2), flush=True); windshield(me_, *g_)
def variant(ci, src, h):
    me = CARM[ci].copy(); k = [i for i, m in enumerate(me.materials) if m and m.name.split('.')[0] == src]
    if not k: print('칠 재질 없음', ci, src, [m.name for m in me.materials if m][:6], flush=True); return me
    m = me.materials[k[0]].copy(); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin(h); [me.materials.__setitem__(i, m) for i in k]; return me
VR = dict(s1=CARM[0], s2=variant(0, 'pearl', '2B2F35'), s3=variant(5, 'wine', 'AEB4BA'), s4=CARM[5], s5=variant(0, 'pearl', '8A6A48'), u1=CARM[1], u2=variant(1, 'gray', 'ECEAE4'), u3=variant(6, 'navy', '23272C'), u4=variant(6, 'navy', 'B8A488'), v1=CARM[2], v2=variant(2, 'boxw', 'E5B93C'), v3=variant(2, 'boxw', '9AA1A8'), h1=CARM[3], h2=variant(3, 'mint', '5E7F6B'), h3=variant(3, 'mint', 'E8E2D0'), c1=CARM[4], c2=variant(4, 'blue', 'DADDDD'), c3=variant(4, 'blue', '3E6B4A'))
for x, ci in ((2.2, 'u1'), (8.6, 'c2'), (14.8, 's4'), (25.0, 'v2'), (53.6, 'h3'), (59.6, 'u3'), (66.4, 'c1'), (72.6, 's1'), (78.0, 'h1')): add(VR[ci], x, -4.75, -.06, 90 + rn.uniform(-1, 1))
for x, ci in ((3.6, 's2'), (9.8, 'v1'), (16.6, 'h2'), (24.6, 'c3'), (54.0, 'u2'), (60.2, 's3'), (70.0, 'v3'), (76.6, 'u4')): add(VR[ci], x, -15.72, -.06, -90 + rn.uniform(-1, 1))
# 재질이 세계 좌표로 무늬를 만들던 것을 물체 좌표로 바꾼다(칸마다 똑같아야 이음매가 없다)
for m in bpy.data.materials:
    if not m.use_nodes or m.name.startswith('hill'): continue
    N, L = m.node_tree.nodes, m.node_tree.links; ge = [n for n in N if n.type == 'NEW_GEOMETRY' and n.outputs['Position'].links]
    if not ge: continue
    tc = N.new('ShaderNodeTexCoord'); oi = N.new('ShaderNodeObjectInfo'); va = N.new('ShaderNodeVectorMath'); va.operation = 'MULTIPLY_ADD'; cb = N.new('ShaderNodeCombineXYZ'); [L.new(oi.outputs['Object Index'], cb.inputs[i]) for i in range(3)]; L.new(cb.outputs[0], va.inputs[0]); va.inputs[1].default_value = (13.0, 6.5, 0); L.new(tc.outputs['Object'], va.inputs[2])
    for n in ge:
        for lk in list(n.outputs['Position'].links): L.new(va.outputs[0], lk.to_socket)
gn_ = M['glassf'].node_tree.nodes; [n for n in gn_ if n.type == 'MATH' and n.operation == 'GREATER_THAN'][0].inputs[1].default_value = .55; [n for n in gn_ if n.type == 'MATH' and n.operation == 'MULTIPLY'][0].inputs[1].default_value = 1.15; gn_['Principled BSDF'].inputs['Emission Color'].default_value = (*lin('FFB730')[:3], 1)
KS = range(-2, 6) if SH != 'radio' else range(-5, 3)
for k in KS:
    for me, x, y, z, r, sc, pi in CELL:
        if abs(k) > 3 and me.name.startswith(('tree', 'load', 'pallet')): pass
        o = put(me, x + k * CL, y, z, r, sc); o.pass_index = pi or 30
    if -2 <= k <= 2 or SH == 'radio' and k > -4:
        for x, y, z in LAMPS: k_ = bpy.data.lights.get('sl') or bpy.data.lights.new('sl', 'SPOT'); k_.energy = 780; k_.color = (1, .74, .44); k_.spot_size = R(118); k_.spot_blend = .8; k_.shadow_soft_size = .3; k_.specular_factor = .15; o = bpy.data.objects.new('sl', k_); s.collection.objects.link(o); o.location = (x + k * CL, y, z); o.visible_camera = o.visible_glossy = False
# 4) 출동대
bpy.context.view_layer.update()
if E('LOGO'): exec(open(H_ + '/logo3d.py', encoding='utf8').read())
ROOT = bpy.data.objects.new('run', None); s.collection.objects.link(ROOT)
for b, g in fl_:
    b.animation_data_clear(); b.location = (-g, YL, -.06); b.rotation_euler = (0, 0, math.pi); b.parent = ROOT
    h = bpy.data.lights.new('hd', 'SPOT'); h.energy = 430; h.color = (1, .9, .72); h.spot_size = R(62); h.spot_blend = .8; h.specular_factor = 0; o = bpy.data.objects.new('hd', h); s.collection.objects.link(o); o.parent = b; o.location = (-3.6, 0, 1.0); o.rotation_euler = (R(78), 0, R(90)); o.visible_camera = o.visible_glossy = False
    if g == 11.6: hl = bpy.data.lights.new('beac', 'POINT'); hl.color = (1, .06, .03); hl.shadow_soft_size = .25; o = bpy.data.objects.new('beac', hl); s.collection.objects.link(o); o.parent = b; o.location = (-2.75, 0, 3.5); o.visible_camera = o.visible_glossy = False
WH = [(w_, float(w_.dimensions.z) / 2 or .5) for b, g in fl_ for w_ in b.children if w_.type == 'MESH' and not w_.data.name.startswith('inclogo')]
for w_, r in WH: w_.animation_data_clear()
def rt(x0, x1):      # 가는 길: 주황 띠 + 화살표(칸 길이와 맞게 4.1m 마다)
    q = MB(); q.box((x0 + x1) / 2, YL, .015, x1 - x0, 1.24, .01, 'route'); me = q.mesh('route'); o = put(me); o.visible_shadow = False; o.parent = ROOT
    vs, fs = [], []
    for i in range(int((x1 - x0) / 4.1)): x = x0 + .6 + i * 4.1; n = len(vs); vs += [(x, YL - .5, .035), (x + .32, YL - .5, .035), (x + .74, YL, .035), (x + .32, YL + .5, .035), (x, YL + .5, .035), (x + .42, YL, .035)]; fs.append(tuple(range(n, n + 6)))
    me = bpy.data.meshes.new('chev'); me.from_pydata(vs, [], fs); me.materials.append(M['chev']); o2 = bpy.data.objects.new('chev', me); s.collection.objects.link(o2); o2.visible_shadow = False; o2.parent = ROOT; return o2
CH = rt(4.6, 112) if SH in ('wide', 'follow', 'desc', 'near', 'swoop') else None
HILLS = [o for o in bpy.data.objects if o.name.startswith(('hill', 'far')) or o.name.startswith('grove') and not o.parent]; HX = [o.location.x for o in HILLS]
if SH == 'radio':      # 뒤를 보는 장면: 나무 언덕이 뒤에도 있게 돌린다
    for o in HILLS:
        if o.name.startswith('grove'): o.rotation_euler[2] = math.pi
# 5) 카메라(지휘차 기준)
CAMS = dict(wide=((-81, -19.2, 26), (0, -11.0, 11.0), 25), follow=((-64, -19.2, 27), (4, -10.9, 4.0), 27), near=((-9.0, -13.5, 5.3), (14, -11.4, 1.7), 24), pov=((-.9, -11.95, 2.25), (40, -11.3, 2.25), 21), radio=((15.5, -6.9, 4.3), (-9, -12.1, 1.5), 33), top=((-2.2, -12.2, 3.9), (30, -11.5, 2.4), 23), hood=((1.6, -11.95, 2.5), (40, -11.3, 2.3), 21))
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def blend(A, B, u): return lerp(A[0], B[0], u), lerp(A[1], B[1], u), A[2] + (B[2] - A[2]) * u
def cam_at(f):
    if SH == 'desc': u = ease(min(1, max(0, f / 84))); c = blend(CAMS['follow'], CAMS['near'], u); return (c[0][0], c[0][1], c[0][2]), c[1], c[2]
    if SH == 'swoop': u = min(1, max(0, f / 34)); return blend(CAMS['near'], CAMS['top'], ease(u / .55)) if u < .55 else blend(CAMS['top'], CAMS['hood'], ease((u - .55) / .45))
    c = CAMS[SH]; w = 2 * math.pi * f / N_
    if SH in ('follow', 'wide'): return (c[0][0] + 1.6 * math.sin(w), c[0][1] + 1.0 * math.cos(w), c[0][2] + .6 * math.sin(w)), c[1], c[2]
    if SH == 'near': return (c[0][0], c[0][1] + .35 * math.sin(w), c[0][2] + .22 * (1 - math.cos(w)) / 2), c[1], c[2]
    if SH == 'pov' and E('GLIDE') and f < 26:      # 차 안으로 막 들어온 첫 1초: 파고들던 카메라 자리에서 운전석 자리로 미끄러져 온다(바뀌는 순간 차들이 뒤로 튀지 않게)
        k = 1 - ease(f / 26); h = CAMS['hood']; c = (tuple(a + (b - a) * k for a, b in zip(c[0], h[0])), tuple(a + (b - a) * k for a, b in zip(c[1], h[1])), c[2])
    if SH == 'pov': z = .018 * math.sin(3 * w) + .010 * math.sin(7 * w + 1); return (c[0][0], c[0][1] + .05 * math.sin(w), c[0][2] + z), (c[1][0], c[1][1] + .35 * math.sin(w), c[1][2] - z), c[2]
    return (c[0][0] + .8 * math.sin(w), c[0][1] + .3 * math.sin(w), c[0][2] + .15 * math.cos(w)), c[1], c[2]
OFF = dict(desc=-84, swoop=-34).get(SH, 0)      # 내려오는 장 · 파고드는 장은 이어질 반복 장면의 0번 장에서 끝난다
cam.shift_y = .055 if SH in ('pov',) else 0; co.animation_data_clear(); s.render.use_motion_blur = True; s.render.motion_blur_shutter = .40; ROOT.cycles.use_motion_blur = True
for o in keep:
    try: o.cycles.use_motion_blur = True
    except Exception: pass
def state(f):
    t = (f + OFF) / 24; x = V_ * t; p, q, ln = cam_at(f); w = 2 * math.pi * (f + OFF) / N_
    ROOT.location = (x, 0, 0); ROOT.keyframe_insert('location', frame=f); co.location = (x + p[0], p[1], p[2]); co.rotation_euler = (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); co.keyframe_insert('location', frame=f); co.keyframe_insert('rotation_euler', frame=f); cam.lens = ln; cam.keyframe_insert('lens', frame=f)
    if SH == 'swoop': cam.shift_y = -.103 * ease(min(1, max(0, (f - 12) / 22))); cam.keyframe_insert('shift_y', frame=f)
    for i, (b, g) in enumerate(fl_): b.location = (-g + .12 * math.sin(w + i), YL + .05 * math.sin(w * 1 + i * 2), -.06 + .010 * math.sin(5 * w + i)); b.rotation_euler = (R(.16) * math.sin(3 * w + i), R(.12) * math.sin(4 * w + i), math.pi); b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_euler', frame=f)
    for w_, r in WH: w_.rotation_euler[1] = -x / r; w_.keyframe_insert('rotation_euler', index=1, frame=f)
fA, fB = int(E('F0', 0)), int(E('F1', 0)); fS = int(E('FS', 1))
for f in range(fA - 1, fB + 2): state(f)
for a in bpy.data.actions:
    try: cs = a.fcurves
    except Exception: cs = [c for l_ in a.layers for st in l_.strips for cb in st.channelbags for c in cb.fcurves]
    for c in cs:
        for k_ in c.keyframe_points: k_.interpolation = 'LINEAR'
if SH == 'pov': [setattr(o, 'hide_render', True) for o in [fl_[0][0], *fl_[0][0].children_recursive] if o.type != 'LIGHT']
for o in keep | {ROOT}:
    if o.type == 'MESH': o.pass_index = 99 if o.name.startswith(('hill', 'far', 'grove')) or o.parent and o.parent.name.startswith('grove') else 30
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.pass_index: o.pass_index = 30
if E('TR3'): glow3(); [setattr(o, 'pass_index', 30) for o in bpy.data.objects if o.type == 'FONT']
bpy.utils.expose_bundled_modules(); import OpenImageIO as oiio; s.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; s.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
def save_(p_, a_):
    a_ = np.ascontiguousarray(a_); o_ = oiio.ImageOutput.create(p_); ok = o_.open(p_, oiio.ImageSpec(a_.shape[1], a_.shape[0], a_.shape[2], 'uint8')) and o_.write_image(a_); ok or print('저장 오류', o_.geterror(), flush=True); o_.close()
SV = [save_]
BL = [o for o in bpy.data.objects if o.name.startswith('beac')]
print('거리 준비', round(time.time() - t0), 's · 물체', len(bpy.data.objects), flush=True)
c_y = s.cycles; c_y.denoising_quality = 'BALANCED'; c_y.denoising_prefilter = 'ACCURATE'; c_y.max_bounces = 2; c_y.diffuse_bounces = 1; c_y.glossy_bounces = 2      # 반사 횟수만 줄여 빠르게
def fleet_box():      # PATCH=<원래 낱장 폴더>: 출동차가 있는 네모만 다시 그려 끼운다(2027-01-02, 차량 모형만 바뀌었을 때)
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update(); W_, H_y = s.render.resolution_x, s.render.resolution_y; X0, Y0, X1, Y1 = 9e9, 9e9, -9e9, -9e9
    for b, g in fl_:
        q = [wc(s, co, o.matrix_world @ Vector(c)) for o in (b, *b.children_recursive) if o.type == 'MESH' for c in o.bound_box]
        if max(p.z for p in q) < .3: continue
        v = [p for p in q if p.z > .3]; x = [p.x * W_ for p in v]; y = [(1 - p.y) * H_y for p in v]; x0, x1, y0, y1 = min(x), max(x), min(y), max(y)
        if len(v) < len(q): x0, x1, y1 = min(x0, 0), max(x1, W_), H_y
        if x1 < 0 or x0 > W_ or y0 > H_y or y1 < 0: continue
        w, h = x1 - x0, y1 - y0; X0, Y0, X1, Y1 = min(X0, x0 - .10 * w - 18), min(Y0, y0 - .08 * h - 18), max(X1, x1 + .10 * w + 18), max(Y1, y1 + .22 * h + 18)
    return None if X1 < X0 else (max(0, int(X0)), max(0, int(Y0)), min(W_, int(X1)), min(H_y, int(Y1)))
def patch_in(fp, px, k_, B):
    a, b, c, e = B; import shutil; nm = os.path.basename(fp)[:-4]; rd = lambda p: (lambda i: np.asarray(i.read_image(0, 0, 0, i.spec().nchannels, 'uint8')).reshape(i.spec().height, i.spec().width, -1).copy())(oiio.ImageInput.open(p))
    I, K = rd(E('PATCH') + '/' + nm + '.png'), rd(E('PATCH') + '/' + nm + '_m.png'); H_y, W_ = I.shape[:2]; yy, xx = np.mgrid[b:e, a:c]; d = np.minimum(np.minimum(xx - a if a else xx + 99, c - 1 - xx if c < W_ else xx * 0 + 99), np.minimum(yy - b if b else yy + 99, e - 1 - yy if e < H_y else yy * 0 + 99)); m = np.clip(d / 12., 0, 1)[..., None]
    o = I[b:e, a:c].astype(np.float32); df = np.abs(px.astype(np.float32) - o)[(d < 12)]; I[b:e, a:c] = (o * (1 - m) + px * m + .5).astype(np.uint8); K[b:e, a:c] = np.where(m > .5, k_, K[b:e, a:c]); SV[0](fp, I); SV[0](fp[:-4] + '_m.png', K); shutil.copy(E('PATCH') + '/' + nm + '.json', fp[:-3] + 'json'); return round(float(df.mean()), 2) if df.size else 0
for f in range(fA, fB + 1, fS):
    if E('ONLY') and str(f) not in E('ONLY').split(','): continue
    fp = '%s/%s_%04d.png' % (OD, SH, f)
    if os.path.exists(fp[:-3] + 'json') and not E('REDO'): continue
    tm = time.time(); s.frame_set(f); ph = ((f + OFF) % N_) / 24 * (8 / 3); c = ph % 1; a, b = (1, 0) if c < .5 else (0, 1); mxl.inputs['To Min'].default_value = .5 + 3.2 * a; mxl.inputs['To Max'].default_value = .5 + 3.2 * b
    for i, o in enumerate(BL): o.data.energy = 120; o.data.specular_factor = .12; o.location.y = .55 * (b - a) * (1 if i % 2 else -1)
    X = co.matrix_world.translation.x
    for o, x in zip(HILLS, HX): o.location.x = x + V_ * (f + OFF) / 24
    if CH: CH.location.x = -((V_ * (f + OFF) / 24) % 4.1) + 4.1      # 화살표는 길에 붙어 있다
    if E('PATCH'):
        PB = fleet_box(); W_, H_y = s.render.resolution_x, s.render.resolution_y
        if not PB: import shutil; [shutil.copy(E('PATCH') + '/' + os.path.basename(fp)[:-4] + u_, fp[:-4] + u_) for u_ in ('.png', '_m.png', '.json')]; print('장', f, '차 없음', flush=True); continue
        s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = (PB[0] + .2) / W_, (PB[2] + .2) / W_, (H_y - PB[3] + .2) / H_y, (H_y - PB[1] + .2) / H_y
    ex = fp[:-3] + 'exr'; s.render.filepath = ex; bpy.ops.render.render(write_still=True)
    im = oiio.ImageInput.open(ex); CHN, PXS, n_ = [], [], 0
    while im.seek_subimage(n_, 0): CHN += ['%d.%s.%s' % (n_, im.spec().getattribute('name') or '', c_) for c_ in im.spec().channelnames]; PXS.append(np.asarray(im.read_image(n_, 0, 0, im.spec().nchannels, 'float'))); n_ += 1
    im.close(); px = np.concatenate(PXS, -1); ix = []
    for K_ in 'RGB': ix.append([i for i, c_ in enumerate(CHN) if 'Combined' in c_ and c_.endswith('.' + K_)][0])
    io_ = [i for i, c_ in enumerate(CHN) if 'Index' in c_ or 'IndexOB' in c_]; io_ = io_[0] if io_ else print('채널', CHN, flush=True); os.remove(ex)
    v = np.clip(px[..., ix] * 2 ** .42, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055); k_ = np.rint(px[..., io_:io_ + 1])
    if E('PATCH'): print('장', f, PB, '이음', patch_in(fp, (v * 255 + .5).astype(np.uint8), ((k_ == 0) | (k_ == 99)) * 255, PB), round(time.time() - tm, 1), flush=True); continue
    SV[0](fp, (v * 255 + .5).astype(np.uint8)); SV[0](fp[:-4] + '_m.png', (((k_ == 0) | (k_ == 99)) * 255).astype(np.uint8))
    J = dict(rot=[list(r_) for r_ in co.matrix_world.to_3x3()], lens=cam.lens, sh=cam.shift_y, L={n_: [round(v, 4) for v in w2c(s, co, b.matrix_world.translation + Vector((0, 0, h_)))] for n_, h_, (b, g) in zip(('지휘차', '펌프차', '구조공작차', '구조버스'), (2.6, 3.4, 3.4, 3.2), fl_)})
    json.dump(J, open(fp[:-3] + 'json', 'w'), ensure_ascii=False); print('장', f, round(time.time() - tm, 1), flush=True)
os._exit(0)
