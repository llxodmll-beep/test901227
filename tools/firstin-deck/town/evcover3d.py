"""40쪽 B 「전기차를 먼저 막는다」의 질식소화덮개 · 이동식 소화수조(2026-12-27 사용자 요청). 덮개는 천 계산으로 차 위를 넘어가며 주름진다.
쓰는 법: <bpy 파이썬> evcover3d.py <나올 폴더> cover|pool <시작> <끝> <건너뛰기> [표본]   전기차 그림(firstin-s-ev.png, 702×493)과 같은 각도 · 크기: 그림판 1100×900 에서 그림 왼쪽 위 = (OX, OY)
순서(방수 → 덮개 → 수조)는 YTN 2024-08-08 소방 훈련 보도 기준. 장비의 생김새는 특정 제품이 아니라 알아보게 한 모형이다."""
import sys, os, math, bpy
from mathutils import Matrix, Vector
ODIR, KIND, F0, F1, FS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); N = int(sys.argv[6]) if len(sys.argv) > 6 else 24; sys.argv = [sys.argv[0], '/tmp']; D_ = os.path.dirname(os.path.abspath(__file__))
exec(open(D_ + '/parts.py', encoding='utf8').read()); _p = open(D_ + '/props3d.py', encoding='utf8').read(); exec(_p[_p.index('def mesh_('):_p.index('def lathe(')]); reset(); mats(); sc = bpy.context.scene
for k, v in dict(cloth=('B9BAC0', .82), rim=('E2581A', .6), tube=('E4551B', .42), tube2=('F2C230', .45), wat=('6FB4D6', .10), car=('E8E6E4', .3)).items(): M[k] = mat(k, *v)
# 차 대신 부딪힐 덩어리(앞 = -x). 그림 속 차와 같은 크기
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, .52)); b1 = bpy.context.object; b1.scale = (4.26, 1.90, .80); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
P_ = [(-1.05, .80, .90), (1.98, .80, .90), (1.62, .66, 1.44), (-.22, .66, 1.44)]; V = [(x, s * w, z) for s in (-1, 1) for x, w, z in P_]; b2 = mesh_(V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['car'])
for o in (b1, b2): bv = o.modifiers.new('b', 'BEVEL'); bv.width = .14; bv.segments = 4; bv.limit_method = 'ANGLE'
gr = None; bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); gr = bpy.context.object
for o in (b1, b2, gr): m = o.modifiers.new('c', 'COLLISION'); o.collision.thickness_outer = .02; o.collision.cloth_friction = 6 if o is not gr else 14; o.collision.damping = .6
# 덮개 5.4 × 7.6 m: 차 앞에 접어 둔 것을 두 사람이 앞에서 뒤로 넘긴다
NX, NY = 96, 68; LX, LY = 7.8, 5.0; FD = 1.0; V = []
for i in range(NX + 1):
    s = LX * i / NX; k = int(min(s, LX - 1e-6) / FD); u = s - k * FD; x = -2.35 - (u if k % 2 == 0 else FD - u); z = .06 + .035 * (LX / FD - s / FD)
    V += [(x, LY * (j / NY - .5), z) for j in range(NY + 1)]      # s = 0 이 끄는 쪽(맨 위)
n = NY + 1; cl = mesh_(V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(NX) for j in range(NY)], M['cloth']); [setattr(p, 'use_smooth', True) for p in cl.data.polygons]
g = cl.vertex_groups.new(name='pin'); FR_ = 60; HA = []
for sd in (0, 1):
    ids = [i * n + j for i in range(3) for j in (range(4) if sd == 0 else range(NY - 3, NY + 1))]; g.add(ids, 1, 'REPLACE'); y = (-1 if sd == 0 else 1) * LY / 2; bpy.ops.object.empty_add(location=(-2.35, y, .3)); e = bpy.context.object
    h = cl.modifiers.new('h%d' % sd, 'HOOK'); h.object = e; h.vertex_indices_set(ids); h.matrix_inverse = e.matrix_world.inverted() if 0 else Matrix.Translation((2.35, -y, -.3))
    for f, x, z, yy in ((1, -2.35, .3, 1), (8, -2.5, 1.5, 1), (18, -1.6, 2.05, 1.0), (40, 1.6, 1.9, 1.0), (50, 2.5, 1.1, .96), (56, 2.65, .10, .92), (90, 2.65, .06, .92)): e.location = (x, y * yy, z); e.keyframe_insert('location', frame=f)
c = cl.modifiers.new('cloth', 'CLOTH'); q = c.settings; q.quality = 7; q.mass = .35; q.tension_stiffness = q.compression_stiffness = 18; q.shear_stiffness = 6; q.bending_stiffness = .012; q.air_damping = 1.2; q.vertex_group_mass = 'pin'; q.pin_stiffness = 1; c.collision_settings.distance_min = .02; c.collision_settings.collision_quality = 4; c.collision_settings.use_self_collision = False; c.point_cache.frame_start = 1; c.point_cache.frame_end = 90
sc.frame_start, sc.frame_end = 1, 90
# 수조: 네모난 고무 튜브 둘레 + 물
def ring(z, r, m, hx=2.72, hy=1.52, cr=.5):
    P = []
    for cx, cy, a0 in ((hx - cr, hy - cr, 0), (-hx + cr, hy - cr, 90), (-hx + cr, -hy + cr, 180), (hx - cr, -hy + cr, 270)): P += [(cx + cr * math.cos(R(a0 + a)), cy + cr * math.sin(R(a0 + a)), z) for a in range(0, 91, 10)]
    cu = bpy.data.curves.new('r', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); sp.points.add(len(P) - 1); [setattr(sp.points[i], 'co', (*p, 1)) for i, p in enumerate(P)]; sp.use_cyclic_u = True; cu.bevel_depth = r; cu.bevel_resolution = 8; cu.use_fill_caps = False; o = bpy.data.objects.new('ring', cu); sc.collection.objects.link(o); cu.materials.append(m); return o
if KIND == 'pool':
    # 2024 계양구 긴급구조종합훈련 드론 영상(드론 교안 9쪽, 27~31초)의 실물: 검은 팔각 벽 · 모서리 흰 띠 · 옆면 새매. 빨간 119 는 사용자 지시(2026-12-27)
    HX, HY, CH, HT, TH = 2.74, 1.56, .44, .84, .13; M['wall'] = mat('wall', '14161B', .46); M['tape'] = mat('tape', 'E9ECEF', .5)
    CN = [(HX, HY - CH), (HX - CH, HY), (-HX + CH, HY), (-HX, HY - CH), (-HX, -HY + CH), (-HX + CH, -HY), (HX - CH, -HY), (HX, -HY + CH)]; PT = []
    for a_ in range(8):
        p0, p1 = Vector(CN[a_]), Vector(CN[(a_ + 1) % 8]); d = p1 - p0; L_ = d.length; long_ = L_ > 1; PT += [(p0, 0), (p0 + d * (.05 / L_), 1 if long_ else 0)] + ([(p0 + d * (.15 / L_), 0)] if long_ else []) + ([(p0 + d * t, 0) for t in (.3, .5, .7)] if long_ else [(p0 + d * .5, 0)]) + ([(p1 - d * (.15 / L_), 1), (p1 - d * (.05 / L_), 0)] if long_ else [])
    PF = []      # 벽 단면(바깥 +, 높이): 공기가 든 두 단이 붙은 모양
    for e in range(25): u = e / 24; PF.append((TH * (.80 + .20 * abs(math.sin(math.pi * 2 * u))) * min(1, (4 * min(u, 1 - u) + .02) ** .5 * 1.15), HT * u))
    out_ = lambda z: TH * (.80 + .20 * abs(math.sin(math.pi * 2 * z / HT))) * min(1, (4 * min(z / HT, 1 - z / HT) + .02) ** .5 * 1.15); PR = PF + [(-o, z) for o, z in PF[::-1]]; V, F_, MI = [], [], []; n_ = len(PT); m_ = len(PR)
    for a_, (p, _) in enumerate(PT): t = (PT[(a_ + 1) % n_][0] - PT[a_ - 1][0]).normalized(); nn = Vector((t.y, -t.x)); nn = nn if nn.dot(p) > 0 else -nn; V += [(p.x + nn.x * o, p.y + nn.y * o, z) for o, z in PR]
    for a_ in range(n_): F_ += [(a_ * m_ + b, a_ * m_ + (b + 1) % m_, ((a_ + 1) % n_) * m_ + (b + 1) % m_, ((a_ + 1) % n_) * m_ + b) for b in range(m_)]; MI += [PT[a_][1]] * m_
    WL = mesh_(V, F_, M['wall']); WL.data.materials.append(M['tape']); [setattr(p, 'material_index', k) or setattr(p, 'use_smooth', True) for p, k in zip(WL.data.polygons, MI)]
    def mark(png, side, w_, zc, along=0.):      # 벽 바깥면에 붙는 그림. side = 바깥쪽 방향
        im = bpy.data.images.load(D_ + '/' + png); h_ = w_ * im.size[1] / im.size[0]; nn = Vector((*side, 0)); sr = Vector((-nn.y, nn.x, 0)); base = nn * (HX if abs(side[0]) else HY); V, F_, U = [], [], []
        for b in range(13):
            for a in range(2): z = zc + h_ * (b / 12 - .5); q = base + nn * (out_(z) + .008) + sr * (along + w_ * (a - .5)); V.append((q.x, q.y, z)); U.append((a, b / 12))
        for b in range(12): F_.append((2 * b, 2 * b + 1, 2 * b + 3, 2 * b + 2))
        m = mat(png, 'FFFFFF', .5); nt = m.node_tree; bs = nt.nodes['Principled BSDF']; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; nt.links.new(tx.outputs[0], bs.inputs['Base Color']); nt.links.new(tx.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = .28; nt.links.new(tx.outputs[1], bs.inputs['Alpha']); o = mesh_(V, F_, m); uv = o.data.uv_layers.new(name='u')
        for lp in o.data.loops: uv.data[lp.index].uv = U[lp.vertex_index]
        return o
    RG = [WL] + [mark('pool-mark.png', (0, sy), 2.45, .42) for sy in (-1, 1)] + [mark('pool-119.png', (sx, 0), 1.0, .42) for sx in (-1, 1)]; bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=80, size=1, location=(0, 0, .02)); WT = bpy.context.object; WT.scale = (5.36, 3.0, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); _b = __import__('bmesh').new(); _b.from_mesh(WT.data); __import__('bmesh').ops.delete(_b, geom=[q for q in _b.verts if abs(q.co.x) + abs(q.co.y) > HX + HY - CH - .02], context='VERTS'); _b.to_mesh(WT.data); _b.free(); WT.data.materials.append(M['wat']); [setattr(p, 'use_smooth', True) for p in WT.data.polygons]
    w1 = bpy.data.textures.new('w', 'CLOUDS'); w1.noise_scale = .32; dm = WT.modifiers.new('d', 'DISPLACE'); dm.texture = w1; dm.strength = .05; dm.mid_level = .5; ec = bpy.data.objects.new('ec', None); sc.collection.objects.link(ec); dm.texture_coords = 'OBJECT'; dm.texture_coords_object = ec
# 보는 각도: 그림에서 잰 앞뒤 126,47 px/m · 옆 142,-34 px/m
S_, A, EL = 190., math.atan2(142, 126), R(19); WP, HP = 1100, 900; OX, OY = 200, 190
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = WP / S_; sc.render.resolution_x, sc.render.resolution_y = WP, HP; sc.render.resolution_percentage = 60
# 화면 오른쪽 = r, 앞(-x)이 오른쪽 아래, 운전석 반대쪽 옆(+y?)이 오른쪽 위
r = Vector((-math.cos(A), -math.sin(A), 0)); fw = Vector((math.sin(A), -math.cos(A), 0)); fw = -fw if fw.dot(Vector((-1, 0, 0))) > 0 else fw; v = (fw * math.cos(EL) + Vector((0, 0, -math.sin(EL)))).normalized(); rt = v.cross(Vector((0, 0, 1))).normalized(); up = rt.cross(v)
C0 = Vector((0, 0, .0)); px, py = OX + 330, OY + 300      # 차 가운데 바닥이 놓일 자리(그림에서)
cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); cam.location = C0 - v * 40 + rt * ((WP / 2 - px) / S_) + up * ((py - HP / 2) / S_)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.60, .62, .84, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
for d, en, cc in (((.35, .6, -.95), 1.9, (1, .93, .92)), ((-.8, .5, -.3), .5, (.7, .74, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = cc; l.angle = .3; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = (rt * d[0] + v * d[1] * .6 + Vector((0, 0, d[2]))).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
gr.is_shadow_catcher = True
for o in (b1, b2): o.is_holdout = KIND == 'cover'
for o in [o for o in bpy.data.objects if o.name.startswith('Empty')]: o.hide_render = True
last = F1 if KIND == 'cover' else 90
for f in range(1, last + 1):
    sc.frame_set(f)
    if KIND == 'cover' and f >= F0 and (f - F0) % FS == 0: sc.render.filepath = '%s/cover_%03d.png' % (ODIR, f); bpy.ops.render.render(write_still=True)
if KIND == 'pool':
    E_ = lambda t: max(0, min(1, t)) ** 2 * (3 - 2 * max(0, min(1, t)))
    # 수조 안으로 자락을 여민 모습: 다 덮인 천을 굳혀, 바닥에 끌린 자락을 둘레 안쪽으로 모은다
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(cl.evaluated_get(dg)); C0_ = [v.co.copy() for v in me.vertices]; co = bpy.data.objects.new('cl2', me); sc.collection.objects.link(co); cl.hide_render = True; soft = lambda u, l: math.copysign(l - .10 * math.exp(-(abs(u) - (l - .10)) / .10 * .6), u) if abs(u) > l - .10 else u
    def tuck(t):
        for v, c0 in zip(me.vertices, C0_): x, y = soft(c0.x, 2.34), soft(c0.y, 1.14); d = math.hypot(x - c0.x, y - c0.y); v.co = (c0.x + (x - c0.x) * t, c0.y + (y - c0.y) * t, c0.z + min(.16, d * .10) * t)
        me.update()
    for k in range(F0, F1 + 1, FS):
        tuck(E_(k / 9))      # 0~14 대원들이 든 수조를 차 둘레로 내려놓음 · 15~45 물이 찬다 · 46~ 잔물결 되풀이
        t = E_(k / 14); [setattr(o, 'location', (0, 0, .92 * (1 - t))) for o in RG]; WT.location.z = .02 + .66 * max(0, min(1, (k - 15) / 30)); WT.hide_render = k < 15; a = 2 * math.pi * k / 24; ec.location = (.35 * math.cos(a), .35 * math.sin(a), k * .0); sc.render.filepath = '%s/pool_%03d.png' % (ODIR, k); bpy.ops.render.render(write_still=True)
print('OK', rt[:], up[:])
