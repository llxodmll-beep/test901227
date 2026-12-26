# 39쪽 드론 3D 모형(2026-12-26 사용자 요청 「드론도 더 자연스럽게 · 자연스럽지 않으면 새로 만들어」): 스포트라이트 드론(firstin-s-drone2.png)과 같은 생김새로 새로 만들어 실제로 몸을 돌리고 기울이며 난다
# 쓰는 법: <blender python> drone3d.py 자세.json 출력폴더 시작 간격   — 자세 = [{yaw, lean:[x,y], spin}], 한 장 400×300 투명 PNG
import bpy, sys, json, math, os
from mathutils import Matrix, Vector
J, OUT, A0, ST = sys.argv[-4], sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1]); poses = json.load(open(J)); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(n, c, r=.5, m=0., e=0., a=1.):
    x = bpy.data.materials.new(n); x.use_nodes = True; b = x.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m; b.inputs['Alpha'].default_value = a
    if e: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = e
    return x
GR, DG, OR, YE, BK = mat('g', (.40, .41, .45), .42, .25), mat('d', (.05, .052, .06), .5), mat('o', (.95, .13, .02), .45), mat('y', (1., .62, .02), .45), mat('k', (.018, .018, .022), .4)
LP, RD, GN, WH = mat('l', (1., .86, .6), .3, 0, 5), mat('r', (1., .03, .02), .3, 0, 7), mat('n', (.05, 1., .2), .3, 0, 6), mat('w', (.8, .8, .82), .5)
FAN, DISC = mat('f', (.03, .03, .04), .6, 0, 0, .42), mat('c', (.10, .10, .12), .6, 0, 0, .13)
root = bpy.data.objects.new('root', None); sc.collection.objects.link(root)
def fin(o, m, bev=0., par=root):
    o.data.materials.append(m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; [setattr(p, 'use_smooth', True) for p in o.data.polygons]
    o.parent = par; return o
def box(l, s, m, bev=.02, rot=(0, 0, 0), par=root): bpy.ops.mesh.primitive_cube_add(size=1, location=l, rotation=rot); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False); return fin(o, m, bev, par)
def cyl(l, r, h, m, rot=(0, 0, 0), bev=.008, par=root, v=32): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=l, rotation=rot, vertices=v); return fin(bpy.context.object, m, bev, par)
def rod(a, b, r, m, par=root): a, b = Vector(a), Vector(b); d = b - a; o = cyl((a + b) / 2, r, d.length, m, d.to_track_quat('Z', 'Y').to_euler(), .004, par, 16); return o
# 앞 = +x. 몸통
def hull(P, zs, m, bev):      # 위 · 아래 윤곽이 다른 몸통
    n = len(P); V = [(x * s, y * s, z) for z, s in zs for x, y in P]; F = [tuple(range(n))[::-1], tuple(range(n * (len(zs) - 1), n * len(zs)))] + [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(zs) - 1) for i in range(n)]
    me = bpy.data.meshes.new('h'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('h', me); sc.collection.objects.link(o); return fin(o, m, bev)
hull([(.40, .10), (.40, -.10), (.28, -.19), (-.30, -.19), (-.38, -.12), (-.38, .12), (-.30, .19), (.28, .19)], [(-.09, .80), (-.02, 1.), (.05, 1.), (.13, .74)], GR, .02)
box((-.06, 0, .135), (.26, .19, .03), DG, .012); [box((-.15 + .05 * i, 0, .153), (.022, .16, .008), BK, .002) for i in range(5)]; box((.17, 0, .125), (.06, .25, .018), OR, .006, (0, .22, 0))
for s in (1, -1):      # 노랑 · 주황 바둑 띠
    for i in range(6):
        for j in range(2): box((-.20 + .065 * i, s * .191, -.002 + .036 * j), (.062, .012, .034), OR if (i + j) % 2 else YE, .001)
    box((.385, s * .066, .022), (.03, .05, .03), WH, .008); cyl((.402, s * .066, .022), .016, .01, LP, (0, math.pi / 2, 0), 0)
props = []
for sx in (1, -1):
    for sy in (1, -1):
        e = (sx * .56, sy * .60, .06); rod((sx * .22, sy * .13, .02), e, .042, GR); q = [(.22 + (.56 - .22) * t, .13 + (.60 - .13) * t, .02 + .04 * t) for t in (.62, .74)]; rod((sx * q[0][0], sy * q[0][1], q[0][2]), (sx * q[1][0], sy * q[1][1], q[1][2]), .047, OR)
        cyl((e[0], e[1], .05), .075, .10, GR); cyl((e[0], e[1], .005), .06, .02, OR if sx < 0 else WH); cyl((e[0], e[1], .125), .068, .06, BK); cyl((e[0], e[1], .165), .02, .04, WH); bpy.ops.mesh.primitive_uv_sphere_add(radius=.022, location=(e[0] * 1.08, e[1] * 1.08, .01)); fin(bpy.context.object, RD if sy > 0 else GN)
        pr = bpy.data.objects.new('p', None); sc.collection.objects.link(pr); pr.location = (e[0], e[1], .185); pr.parent = root; R = .37; N = 14
        for k in range(2):      # 번져 보이는 날개 두 갈래 + 옅은 원판
            for w_, zz in ((.50, 0), (.26, .003), (.12, .006)):
                V = [(0, 0, zz)] + [(R * math.cos(k * math.pi + w_ * (t / N * 2 - 1)), R * math.sin(k * math.pi + w_ * (t / N * 2 - 1)), zz) for t in range(N + 1)]; me = bpy.data.meshes.new('f'); me.from_pydata(V, [], [(0, i, i + 1) for i in range(1, N + 1)]); o = bpy.data.objects.new('f', me); sc.collection.objects.link(o); fin(o, FAN, 0, pr)
        cyl((0, 0, -.004), R, .001, DISC, (0, 0, 0), 0, pr, 48); props.append((pr, sx * sy))
for s in (1, -1):      # 착륙 다리
    for x in (.16, -.20): rod((x, s * .13, -.05), (x * 1.25, s * .30, -.40), .022, DG)
    rod((.36, s * .30, -.41), (-.38, s * .30, -.41), .026, DG)
cyl((.20, 0, -.12), .055, .07, BK); [box((.20, s * .115, -.24), (.05, .018, .20), BK, .006) for s in (1, -1)]; box((.22, 0, -.26), (.17, .20, .20), WH, .022); box((.20, 0, -.155), (.10, .16, .02), DG, .004)
for y in (-.047, .047):
    for z in (-.307, -.213): cyl((.309, y, z), .040, .014, WH, (0, math.pi / 2, 0), .002); cyl((.317, y, z), .034, .008, LP, (0, math.pi / 2, 0), 0)
# 카메라 · 저녁 빛
EL = math.radians(27); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 2.35; cam.location = (0, -10 * math.cos(EL), 10 * math.sin(EL)); cam.rotation_euler = (math.pi / 2 - EL, 0, 0); sc.camera = cam
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.52, .50, .80, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
for rot, en, c in (((.75, .1, -.7), 3.4, (1., .93, .92)), ((1.1, 0, 2.3), 1.6, (1., .62, .42))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .25; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = rot
sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 14; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.use_persistent_data = True
sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = 400, 300; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
for i in range(A0, len(poses), ST):
    p = poses[i]; f = os.path.join(OUT, '%04d.png' % i)
    if os.path.exists(f): continue
    lx, ly = p['lean']; ax = Vector((-ly, lx, 0)); an = min(.4, ax.length); root.matrix_world = (Matrix.Rotation(an, 4, ax.normalized()) if an > 1e-4 else Matrix()) @ Matrix.Rotation(p['yaw'], 4, 'Z')
    for o, s in props: o.rotation_euler = (0, 0, s * p['spin'])
    sc.render.filepath = f; bpy.ops.render.render(write_still=True)
