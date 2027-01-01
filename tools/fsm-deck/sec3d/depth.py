"""장 표지(4 · 24장) 영상 — 한 장 사진을 깊이대로 세운 두 겹(앞 = 원래 사진, 깊이가 끊기는 가장자리는 지움 / 뒤 = 사람을 지운 빈 장면)을 블렌더로 찍는다(2026-12-31).
쓰는 법: SPP=4 <bpy 파이썬> depth.py <폴더> <나올 폴더> F0 F1  (폴더 = src/s4 · src/s24 + orig.png = 표지 사진 1920×1080)
  <폴더> 안: orig.png(표지 사진) · plate.png(빈 장면) · odepth.npy · pdepth.npy(깊이 — 큰 값이 가까움) · cam.json(카메라 · 깊이 맞춤)
  첫 장 · 끝 장은 카메라가 제자리라 사진과 똑같이 찍힌다(표지에서 멈춤)."""
import bpy, sys, os, json, math
import numpy as np
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, F0, F1 = A[0], A[1], int(A[2]), int(A[3]); os.makedirs(OUT, exist_ok=True)
C = json.load(open(os.path.join(SRC, 'cam.json')))
W, H, FPS, FL, SW = 1920, 1080, 30, 35.0, 36.0; SH = SW * 9 / 16
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.fps = FPS
sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', 8)); sc.cycles.filter_width = .01; sc.cycles.use_denoising = False; sc.cycles.device = 'CPU'
sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 8; sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0, 0, 0, 1); sc.world = w
GX, GY = int(os.environ.get('GX', 960)), int(os.environ.get('GY', 540))   # 2px 한 칸 — 가장자리가 계단처럼 보이지 않게
def blur(d, r):                              # 상자 흐림 세 번(가우스에 가까움) — 깊이가 갑자기 끊기는 곳을 부드럽게
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(d, [(r + 1, r) if a == ax else (0, 0) for a in (0, 1)], mode='edge'), axis=ax)
            d = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return d
def grid(d):
    d = np.asarray(d, np.float64)
    if C.get('blur'): d = blur(d, int(C['blur']))
    yi = np.linspace(0, d.shape[0] - 1, GY + 1); xi = np.linspace(0, d.shape[1] - 1, GX + 1)   # 두 방향 선형 보간
    y0 = np.floor(yi).astype(int); x0 = np.floor(xi).astype(int); y1 = np.minimum(y0 + 1, d.shape[0] - 1); x1 = np.minimum(x0 + 1, d.shape[1] - 1)
    fy = (yi - y0)[:, None]; fx = (xi - x0)[None, :]
    d = (d[y0][:, x0] * (1 - fx) + d[y0][:, x1] * fx) * (1 - fy) + (d[y1][:, x0] * (1 - fx) + d[y1][:, x1] * fx) * fy
    return 1.0 / (C['e'] + (1 - C['e']) * np.clip(d / C['dmax'], C.get('floor', 0), C.get('cap', 1.2)))
def mesh(name, dist, img, alpha=None, cut=0):
    u = np.linspace(0, 1, GX + 1); v = np.linspace(0, 1, GY + 1); U, V = np.meshgrid(u, v)
    X = (U - .5) * SW / FL * dist; Y = (.5 - V) * SH / FL * dist; Z = -dist
    verts = np.stack([X, Y, Z], -1).reshape(-1, 3)
    j, i = np.mgrid[0:GY, 0:GX]; k = (j * (GX + 1) + i).ravel()
    F = np.stack([k, k + 1, k + GX + 2, k + GX + 1], 1)
    if cut:                                  # 깊이가 크게 끊기는 칸(사람 가장자리)은 지운다 — 늘어난 고무막 대신 뒤의 빈 장면이 보이게
        dv = dist.ravel()[F]; F = F[dv.max(1) / dv.min(1) < cut]
    me = bpy.data.meshes.new(name); me.from_pydata(verts.tolist(), [], F.tolist()); me.update()
    uv = me.uv_layers.new(); vi = np.zeros(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', vi)
    uvs = np.stack([vi % (GX + 1) / GX, 1 - (vi // (GX + 1)) / GY], 1)
    uv.data.foreach_set('uv', uvs.ravel())
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear()
    o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); t = N.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(img); t.interpolation = 'Cubic'; t.extension = 'EXTEND'
    L.new(t.outputs['Color'], e.inputs['Color'])
    if alpha:
        mx = N.new('ShaderNodeMixShader'); tr = N.new('ShaderNodeBsdfTransparent'); ta = N.new('ShaderNodeTexImage')
        ta.image = bpy.data.images.load(alpha); ta.image.colorspace_settings.name = 'Non-Color'; ta.extension = 'EXTEND'
        L.new(ta.outputs['Color'], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    else: L.new(e.outputs[0], o.inputs[0])
    ob.data.materials.append(m); return ob
DF = grid(np.load(os.path.join(SRC, 'odepth.npy'))); DB = grid(np.load(os.path.join(SRC, 'pdepth.npy')))
DB = np.maximum(DB * C.get('far', 1.15), DF * 1.1)   # 빈 장면은 늘 앞 겹보다 뒤 — 같은 줄에서 앞 겹을 가리지 않게
mesh('back', DB, os.path.join(SRC, 'plate.png'))
mesh('front', DF, os.path.join(SRC, 'orig.png'), cut=C.get('cut', 1.2))
cd = bpy.data.cameras.new('c'); cd.lens = FL; cd.sensor_width = SW; cd.sensor_fit = 'HORIZONTAL'; cd.clip_start = .01
cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
def ease(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def at(f):                                   # 카메라 자리: 0 → 가장 다가간 자리(K) → 0
    a, b, c, d = C['keys']                   # 출발 · 도착 · 돌아가기 시작 · 제자리
    k = ease((f - a) / (b - a)) if f < c else 1 - ease((f - c) / (d - c))
    dr = C.get('drift', [0, 0, 0]); g = ease((f - b) / (c - b)) if b <= f < c else (1 if f >= c else 0)
    p = [C['push'][i] * k + dr[i] * g * k for i in range(3)]
    return p, [C['tilt'][0] * k, C['tilt'][1] * k]
for f in range(F0, F1 + 1):
    p, tl = at(f); cam.location = p; cam.rotation_euler = (math.radians(tl[0]), math.radians(tl[1]), 0)
    sc.frame_set(f); sc.render.filepath = os.path.join(OUT, 'f%04d.png' % f); bpy.ops.render.render(write_still=True)
print('done')
