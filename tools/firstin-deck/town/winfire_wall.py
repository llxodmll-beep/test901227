"""불 난 창 — ② 벽 · 창틀 · 방 안(Blender). 저녁빛만 켠 그림 amb.png 와 불빛만 켠 그림 lit.png 를 따로 그린다(합성에서 불빛이 어른거리게).
쓰는 법: python3 winfire_wall.py <나올 폴더> [가로 1200] [표본 64]"""
import bpy, sys, os, math, random
from mathutils import Vector
O = sys.argv[1]; WD = int(sys.argv[2]) if len(sys.argv) > 2 else 1200; SP = int(sys.argv[3]) if len(sys.argv) > 3 else 64; os.makedirs(O, exist_ok=True)
CAM, AIM, LENS = ((-1.9, -9.0, .75), (.10, 0, 1.50), 63.0) if os.environ.get('HEAVY') else ((-1.9, -9.0, .75), (.12, 0, 1.42), 72.0)
if os.environ.get('FAR'): CAM, AIM, LENS = (-1.9, -9.0, .75), (.10, 0, 1.78), 51.0      # 아래에 이름표가 붙는 칸 · 세로로 긴 칸: 창턱 밑 벽까지 보이게 물러난 구도      # winfire_comp.py 와 같은 값
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; random.seed(3)
def mat(n, c, r=.7, e=0, m=0):
    q = bpy.data.materials.new(n); q.use_nodes = True; b = q.node_tree.nodes['Principled BSDF']; k = [(int(c[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)] + [1]; b.inputs['Base Color'].default_value = k; b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m; b.inputs['Emission Color'].default_value = k; b.inputs['Emission Strength'].default_value = e; return q
def box(x0, x1, y0, y1, z0, z1, m, bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object; o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(location=False, scale=True); o.data.materials.append(m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3
    return o
T = [mat('t%d' % i, c, .85) for i, c in enumerate(('DDB6AE', 'D8AFA8', 'E2BDB4', 'D3AAA5'))]; GR, BAND, FR, CH, IN, SILL = mat('g', '9A7B86'), mat('b', '8A7C9E', .7), mat('f', '4A4247', .5), mat('c', '1B1719', .9), mat('i', '3A2A24', .95), mat('s', 'D9C6C2', .75)
HX, HZ, W = 1.22, 1.68, .24
for a in ((-9, -HX, -4, 7), (HX, 9, -4, 7), (-HX, HX, -4, 0), (-HX, HX, HZ, 7)): box(a[0], a[1], .02, W, a[2], a[3], GR)
def tile(x0, x1, z0, z1):      # 창 자리를 뺀 벽돌 한 장
    for a, b, c, d in (((x0, x1, z0, z1),) if x1 <= -HX or x0 >= HX or z1 <= 0 or z0 >= HZ else ((x0, min(x1, -HX), z0, z1), (max(x0, HX), x1, z0, z1), (max(x0, -HX), min(x1, HX), z0, min(z1, 0)), (max(x0, -HX), min(x1, HX), max(z0, HZ), z1))):
        if b - a > .03 and d - c > .03: box(a + .009, b - .009, 0, .05, c + .009, d - .009, random.choice(T), .008)
h = .42; z = -2.52; r = 0
while z < 5.5:
    x = -6 - (r % 2) * .55
    while x < 6: w = random.choice((.9, 1.1, 1.1, 1.3)); tile(x, x + w, z, z + h); x += w
    z += h; r += 1
box(-7, 7, -.10, .06, 2.90, 3.13, BAND, .02); box(-7, 7, -.10, .06, -1.0, -.78, BAND, .02)      # 층 사이 띠
f = .085      # 창틀 — 불에 그을린 알루미늄 틀, 유리는 깨져 나감
for a in ((-HX, HX, 0, f), (-HX, HX, HZ - f, HZ), (-HX, -HX + f, f, HZ - f), (HX - f, HX, f, HZ - f)): box(a[0], a[1], .02, .14, a[2], a[3], FR, .012)
box(-.33, -.26, .05, .11, f, HZ - f, FR, .01); box(-HX - .13, HX + .13, -.11, .1, -.10, 0, SILL, .02)
for a in ((-HX - .1, -HX, 0, HZ), (HX, HX + .1, 0, HZ), (-HX - .1, HX + .1, HZ, HZ + .1)): box(a[0], a[1], -.035, .05, a[2], a[3], SILL, .012)
def shard(p):
    me = bpy.data.meshes.new('s'); me.from_pydata([(x, .08, z) for x, z in p], [], [list(range(len(p)))]); o = bpy.data.objects.new('s', me); S.collection.objects.link(o); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .012; me.materials.append(GL)
GL = mat('gl', '2B3038', .15, 0, .3)
for p in (((-1.135, .085), (-.93, .085), (-1.0, .22), (-1.135, .47)), ((-.33, .085), (-.52, .085), (-.33, .36)), ((1.135, 1.595), (1.135, 1.18), (1.04, 1.40), (.86, 1.595)), ((1.135, .085), (1.135, .30), (.98, .085)), ((-1.135, 1.595), (-1.135, 1.36), (-.98, 1.595))): shard(p)
box(-2.0, 2.0, 1.42, 1.5, -.4, 2, IN); box(-2.0, 2.0, W, 1.5, 1.9, 2, IN); box(-2.0, 2.0, W, 1.5, -.42, -.35, CH); box(-2.05, -1.97, W, 1.5, -.4, 2, IN); box(1.97, 2.05, W, 1.5, -.4, 2, IN)
c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); S.collection.objects.link(c); c.location = CAM; c.rotation_euler = (Vector(AIM) - Vector(CAM)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = LENS; c.data.sensor_width = 36; S.camera = c
S.render.engine = 'CYCLES'; S.cycles.samples = SP; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = WD, round(WD * (.8 if os.environ.get('FAR') else 262 / 388 if os.environ.get('HEAVY') else .782) / 2) * 2; S.view_settings.view_transform = 'Standard'; S.render.image_settings.file_format = 'PNG'
S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; bg = S.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.50, .44, .66, 1)
def light(n, k, loc, aim, e, col, sz): d = bpy.data.lights.new(n, k); d.energy = e; d.color = col; o = bpy.data.objects.new(n, d); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); setattr(d, 'angle' if k == 'SUN' else 'shadow_soft_size' if k == 'POINT' else 'size', sz); return o
A = [light('sun', 'SUN', (-6, -7, 8), (0, 0, 1), 1.5, (1, .74, .70), .25)]
B = [light('in%d' % i, 'POINT', p, (0, 0, 0), e, (1, .42, .10), .25) for i, (p, e) in enumerate((((-.6, .75, .5), 55), ((.6, .8, .5), 55), ((0, .7, 1.3), 40)))] + [light('out', 'POINT', (.05, -.55, 2.0), (0, 0, 0), 34, (1, .40, .10), .45), light('out2', 'POINT', (0, -.45, .9), (0, 0, 0), 16, (1, .42, .12), .4)]
for n, on, off, w in (('amb', A, B, .62), ('lit', B, A, 0)):
    [setattr(o, 'hide_render', False) for o in on]; [setattr(o, 'hide_render', True) for o in off]; bg.inputs[1].default_value = w; S.render.filepath = os.path.join(os.path.abspath(O), n); bpy.ops.render.render(write_still=True)
