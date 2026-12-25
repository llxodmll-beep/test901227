"""메인 단축키 미니어처 9개를 Blender(bpy)로 그린다.
쓰는 법: python3.13 -m venv v && v/bin/pip install bpy && v/bin/python tools/hub-mini/make.py <나올 폴더> [이름 …]
재질은 흰색 · 짙은 회색 · 주황 셋(+ 옅은 회색). 바탕은 투명. 나온 PNG 를 webp 로 줄여 taestep/ts/art/mini-<이름>-<판>.webp 로 넣는다.
도는 판: TURN=25 PX=232 SPP=40 로 뽑아 가로로 이어 붙인다(taestep/ts/art/spin-<이름>-<판>.webp, 좌우 42도 왕복)."""
import bpy, sys, math, os
from mathutils import Vector
OUT = sys.argv[1]; ONLY = sys.argv[2:]
R = math.radians
def lin(h): return tuple((c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (0, 2, 4)))+(1,)
def mat(name, hexc, rough=.42, metal=0, coat=.25, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = lin(hexc)
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .2
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    return m
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); global W, G, O, L, D, SC
    W = mat('W', 'EFECE4'); G = mat('G', '3A3D42', .38); O = mat('O', 'F07A24', .36, 0, .5); L = mat('L', 'A9ACB0', .3, .6); D = mat('D', '17191C', .18, 0, .8); SC = mat('SC', '24272B', .15, 0, 1)
def fin(o, m, bev=0, seg=4, smooth=True):
    o.data.materials.clear(); o.data.materials.append(m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = R(40)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
        w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True
    return o
def box(x, y, z, sx, sy, sz, m, bev=.05, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=[R(a) for a in rot]); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return fin(o, m, min(bev, sx*.49, sy*.49, sz*.49))
def cyl(x, y, z, r, h, m, bev=.03, rot=(0, 0, 0), v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=v, location=(x, y, z), rotation=[R(a) for a in rot]); return fin(bpy.context.object, m, min(bev, h*.49, r*.49))
def ball(x, y, z, r, m, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=64, ring_count=32, location=(x, y, z)); o = bpy.context.object; o.scale = s; return fin(o, m)
def tor(x, y, z, r, t, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=t, major_segments=96, minor_segments=24, location=(x, y, z), rotation=[R(a) for a in rot]); return fin(bpy.context.object, m)
def poly(pts, th, m, loc=(0, 0, 0), rot=(0, 0, 0), bev=.04):
    """xz 평면의 윤곽을 y 로 th 만큼 두껍게"""
    n = len(pts); vs = [(x, -th/2, z) for x, z in pts]+[(x, th/2, z) for x, z in pts]; fs = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]
    me = bpy.data.meshes.new('p'); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    o.location = loc; o.rotation_euler = [R(a) for a in rot]; return fin(o, m, bev)
def group(objs, loc=(0, 0, 0), rot=(0, 0, 0), s=1):
    bpy.ops.object.empty_add(); e = bpy.context.object
    for o in objs: o.parent = e
    e.location = loc; e.rotation_euler = [R(a) for a in rot]; e.scale = (s, s, s); return e

def deck():      # 교안: 발표 화면
    box(0, 0, 1.75, 3.1, .22, 2.0, G, .1); box(0, -.12, 1.75, 2.8, .06, 1.7, W, .03)
    box(-.62, -.17, 2.3, 1.2, .06, .2, O, .03)
    for i, w in enumerate((1.15, .95, 1.15)): box(-1.2+w/2, -.17, 1.92-i*.3, w, .05, .12, L, .02)
    for i, h in enumerate((.4, .68, 1.0)): box(.45+i*.36, -.18, 1.12+h/2, .26, .08, h, O if i == 2 else G, .03)
    cyl(0, .02, .45, .09, .8, L); cyl(0, 0, .06, .85, .14, G, .05); 
def drone():     # 드론 — 작은 크기에서도 읽히게 몸통 · 날개를 굵게
    box(0, 0, 1.0, 1.25, 1.55, .66, W, .26); box(0, .05, 1.36, .8, .95, .16, G, .07); box(0, .1, 1.46, .4, .3, .1, O, .04)
    ball(0, -.86, .84, .36, G); cyl(0, -1.16, .84, .2, .16, D, .04, (90, 0, 0)); tor(0, -1.23, .84, .2, .05, O, (90, 0, 0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*1.12, sy*1.0; a = math.degrees(math.atan2(y, x)); box(x*.62, y*.62, 1.08, 1.0, .3, .25, G, .1, (0, 0, a))
            cyl(x, y, 1.12, .28, .5, W, .08); cyl(x, y, 1.43, .12, .14, L, .02)
            c = R(24*sx*sy); box(x, y, 1.5, 1.4, .3, .07, G, .03, (0, 0, 24*sx*sy))
            for k in (-1, 1): box(x+k*.55*math.cos(c), y+k*.55*math.sin(c), 1.505, .34, .31, .085, O, .03, (0, 0, 24*sx*sy))
            cyl(x, y, .72, .09, .4, G, .03)
def library():   # 자료실: 책 더미
    for z, m, rz, w in ((.3, G, 6, 2.5), (.86, O, -8, 2.3)):
        p = [box(0, 0, .22, w, 1.7, .07, m, .03), box(0, 0, -.22, w, 1.7, .07, m, .03), box(-w/2+.04, 0, 0, .1, 1.7, .5, m, .04), box(.03, 0, 0, w-.16, 1.56, .38, W, .02)]
        group(p, (0, 0, z), (0, 0, rz))
    # 위에 펼친 책
    for s in (-1, 1):
        o = [box(s*.62, 0, .06, 1.25, 1.55, .07, G, .03), box(s*.58, 0, .17, 1.12, 1.42, .16, W, .06)]+[box(s*.6, .4-i*.27, .262, .72 if i else .5, .08, .025, O if (i == 0 and s < 0) else L, .01) for i in range(4)]
        group(o, (0, 0, 1.24), (0, -s*13, 14))
def skins():     # 스킨: 색 견본 부채
    cs = [mat('c1', '6F7378'), mat('c2', 'EFECE4'), mat('c3', 'C9A27E'), O]
    for i, m in enumerate(cs):
        a = 48-i*30; e = group([box(0, -.03*i, 1.35, .95, .1, 2.6, W if i != 1 else G, .06), box(0, -.03*i-.06, 1.72, .78, .04, 1.65, m, .03), box(0, -.03*i-.06, .72, .5, .03, .09, L, .01)], (0, -.09*i, .2), (0, -a+3, 0))
    cyl(0, -.42, .42, .17, .2, G, .05, (90, 0, 0))
def indoor():    # 지도: 지붕 없는 방 + 위치 핀
    box(0, 0, .12, 3.1, 2.8, .24, G, .08); box(0, 0, .25, 2.76, 2.46, .05, L, .02)
    w = .95
    box(0, 1.24, .24+w/2, 3.0, .2, w, W, .05); box(-1.41, -.12, .24+w/2-.006, .2, 2.5, w, W, .05); box(.1, .74, .24+w/2, .18, .95, w, W, .04); box(-.98, .1, .24+w/2, .8, .18, w, W, .04)
    for x, y in ((-1.0, -.85), (-.52, -.9), (-.04, -.86), (.4, -.66)): cyl(x, y, .31, .16, .1, O, .03)
    ball(.88, -.2, 1.9, .62, O); bpy.ops.mesh.primitive_cone_add(radius1=.02, radius2=.565, depth=1.2, vertices=96, location=(.88, -.2, 1.02)); fin(bpy.context.object, O)
    cyl(.88+.3, -.2-.5, 1.98, .27, .16, W, .05, (90, 0, 30))
def ictc():      # 센터: 현황 막대 + 메달
    box(0, 0, .1, 3.0, 1.5, .2, G, .07)
    for i, (h, m) in enumerate(((.75, L), (1.25, W), (1.9, W))): box(-1.0+i*.68, .15, .2+h/2, .5, .6, h, m, .06)
    p = [poly([(-.36, 0), (-.05, 0), (-.05, -1.0), (-.21, -.8), (-.42, -1.0)], .07, W, (0, .04, 0)), poly([(.36, 0), (.05, 0), (.05, -1.0), (.21, -.8), (.42, -1.0)], .07, W, (0, .04, 0)), cyl(0, 0, 0, .62, .2, O, .06, (90, 0, 0)), tor(0, -.1, 0, .47, .05, W, (90, 0, 0))]
    st = [((.3 if i % 2 == 0 else .13)*math.sin(R(i*36)), (.3 if i % 2 == 0 else .13)*math.cos(R(i*36))) for i in range(10)]; p.append(poly(st, .1, W, (0, -.12, 0), bev=.015))
    group(p, (.95, -.62, 1.28), (0, 0, 0), 1.1)
def doc():       # 문서: 서류철과 종이
    box(0, .3, 1.15, 2.7, .1, 2.0, O, .05); box(-.75, .3, 2.22, 1.05, .1, .3, O, .06)
    for i, (x, z, r) in enumerate(((-.12, 1.52, -5), (.16, 1.42, 4))):
        group([box(0, 0, 0, 2.1, .05, 2.2, W, .02)]+[box(-.2 if j else -.45, -.04, .78-j*.24, 1.4 if j else .9, .03, .1, O if j == 0 else L, .01) for j in range(4)], (x, .16-i*.13, z), (0, r, 0))
    box(0, -.22, .78, 2.8, .1, 1.35, O, .06, (14, 0, 0)); box(0, -.41, .8, .9, .06, .34, W, .03, (14, 0, 0))
def send():      # 전송: 업무 PC ↔ 휴대폰
    box(-.55, .25, 1.55, 2.3, .16, 1.5, G, .08); box(-.55, .155, 1.55, 2.08, .04, 1.28, W, .02); box(-.55, .3, .55, .3, .14, .7, L, .03); box(-.55, .25, .16, 1.15, .7, .1, G, .04)
    box(1.15, -.45, 1.0, .95, .16, 1.75, W, .09); box(1.15, -.54, 1.02, .78, .03, 1.42, SC, .03)
    ar = [(-.62, .13), (.12, .13), (.12, .36), (.66, 0), (.12, -.36), (.12, -.13), (-.62, -.13)]
    poly(ar, .2, O, (-.4, -.12, 1.78), bev=.05); poly([(-x, z) for x, z in ar], .2, O, (-.62, -.12, 1.22), bev=.05)
    for i in range(3): box(1.15, -.57, 1.42-i*.24, .5, .03, .11, O if i == 0 else L, .02)
def note():      # 회의록: 마이크(가로살 + 세로테 — 지구본처럼 보이지 않게 길쭉하게)
    ball(0, 0, 2.15, .8, D, (1, .8, 1.3))
    for i in range(-3, 5):
        z = i*.24; rr = math.sqrt(max(0, 1-(z/1.04)**2))*.8; tor(0, 0, 2.15+z, rr+.01, .06, W).scale = (1, .8, 1)
    tor(0, 0, 2.15, .82, .1, W, (90, 0, 0)).scale = (1, 1.3, 1); tor(0, 0, 2.15, .82, .06, O, (90, 0, 90)).scale = (.8, 1.3, 1)
    box(0, 0, 1.62, 1.8, 1.42, .26, O, .12); box(0, 0, 1.2, 1.2, 1.0, .7, W, .2); box(0, -.52, 1.2, .34, .08, .26, O, .04)
    cyl(0, 0, .62, .19, .6, L, .03); cyl(0, 0, .16, 1.0, .28, G, .1); tor(0, 0, .3, .82, .05, O)

def home():      # 홈: 작은 집
    box(0, 0, .1, 2.9, 2.5, .2, G, .08); box(0, .05, .95, 2.0, 1.7, 1.5, W, .06)
    poly([(-1.0, 0), (1.0, 0), (0, .95)], 1.68, W, (0, .05, 1.68), bev=.02)
    for k in (-1, 1): box(k*.68, .05, 2.2, 1.75, 2.1, .2, O, .07, (0, k*43.5, 0))
    box(.62, .4, 2.55, .3, .3, .75, G, .05); box(-.35, -.83, .78, .62, .1, 1.15, G, .05); cyl(-.16, -.9, .78, .05, .06, O, .01, (90, 0, 0)); box(.48, -.82, 1.05, .56, .1, .56, O, .04); box(.48, -.87, 1.05, .42, .06, .42, L, .02)

ITEMS = dict(home=(home, -30), deck=(deck, -24), drone=(drone, -28), library=(library, -30), skins=(skins, -16), indoor=(indoor, -30), ictc=(ictc, -22), doc=(doc, -24), send=(send, -18), note=(note, -20))
def light(loc, size, power, col=(1, 1, 1)):
    l = bpy.data.lights.new('l', 'AREA'); l.size = size; l.energy = power; l.color = col; o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector((0, 0, 1.2))-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
for k, (f, yaw) in ITEMS.items():
    if ONLY and k not in ONLY: continue
    reset(); f(); sc = bpy.context.scene; bpy.context.view_layer.update()
    root = [o for o in sc.objects if o.parent is None]; bpy.ops.object.empty_add(); e = bpy.context.object
    for o in root: o.parent = e
    e.rotation_euler = (0, 0, R(yaw)); bpy.context.view_layer.update()
    light((-4.5, -5, 7), 4, 540); light((5, -3.5, 3), 4, 190); light((3.5, 5, 5), 3, 720, (1, .93, .86)); light((-5, 3.5, 3), 3, 380, (.95, .97, 1))
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.5, .5, .5, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .55
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 85; el = 26 if k != 'drone' and k != 'indoor' else 38
    N = int(os.environ.get('TURN', 0)); angs = [max(yaw, -10 if k in ('deck', 'doc', 'send') else -90)+42*math.sin(math.pi*(j/(N-1)-.5)) for j in range(N)] if N > 1 else [yaw]
    dv = Vector((0, -math.cos(R(el)), math.sin(R(el)))); cam.rotation_euler = (-dv).to_track_quat('-Z', 'Y').to_euler(); q = cam.rotation_euler.to_matrix(); rx, uy = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0)); xs, ys = [], []
    for a in angs[::4]+[angs[-1]]:
        e.rotation_euler = (0, 0, R(a)); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        for o in sc.objects:
            if o.type == 'MESH':
                ev = o.evaluated_get(dg)
                for v in ev.data.vertices: p = ev.matrix_world @ v.co; xs.append(p.dot(rx)); ys.append(p.dot(uy))
    span = max(max(xs)-min(xs), max(ys)-min(ys)); ctr = rx*((max(xs)+min(xs))/2)+uy*((max(ys)+min(ys))/2)
    cam.location = ctr+dv*(span*1.1*85/36+1.2); r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 96)); sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_persistent_data = True
    r.resolution_x = r.resolution_y = int(os.environ.get('PX', 512)); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'
    for j, a in enumerate(angs):
        e.rotation_euler = (0, 0, R(a)); r.filepath = os.path.join(OUT, f'{k}-{j:02d}.png' if N > 1 else k+'.png'); bpy.ops.render.render(write_still=True)
