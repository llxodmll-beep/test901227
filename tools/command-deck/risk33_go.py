"""33쪽 탈출 장면(2027-01-03): 멈춘 드론 자리에서 대원 · 구조대 · 작업자가 실제로 뛰어나온다. 마당의 사람 · 수관을 지우고 새로 놓는다.
  risk33_go.py <r33/s3.blend> <r33 폴더> bg | <낱장 번호…>   환경 TH SPP   → go/bg.npz(전체) · go/%04d.npz(사람이 지나는 네모만, 2228 × 1253). 24장/초 · 214장까지 뛰고 그 뒤 26장은 지휘대장만(되풀이)"""
import sys, os, json, time, math, bpy, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orb21_path as OP, OpenEXR
CHK = 'chk' in sys.argv; SD = sys.argv[2] + '/'; GO = os.environ.get('GO', 'go') + '/'; os.makedirs(SD + GO, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); SC = None
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o.name.startswith('man2_'): SC = SC or o.scale.x; bpy.data.objects.remove(o)
hm = bpy.data.objects['hoses'].data.materials[0]; bpy.data.objects.remove(bpy.data.objects['hoses']); print('배율', SC)
def line(P, r, m, nm):
    c = bpy.data.curves.new(nm, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = 16; s = c.splines.new('NURBS'); s.points.add(len(P) - 1); s.order_u = 4; s.use_endpoint_u = True
    for q, p in zip(s.points, P): q.co = (*p, 1)
    c.materials.append(m); o = bpy.data.objects.new(nm, c); bpy.context.collection.objects.link(o); return o
blk = next(m for m in bpy.data.materials if m.name.startswith('blk')); mt = next(m for m in bpy.data.materials if m.name.startswith('galvd'))
for P in ([(-13.6, -15.1, .9), (-12.6, -14.9, .3), (-11.4, -14.8, .06), (-9.2, -15.6, .06), (-7.8, -17.6, .06), (-6.4, -16.6, .06), (-5.0, -15.2, .06), (-4.0, -15.6, .06), (-3.3, -16.2, .06)], [(-13.2, -15.1, .9), (-12.3, -15.3, .3), (-11.2, -15.6, .06), (-8.4, -18.0, .06), (-3, -20.6, .06), (2, -19.0, .06), (5, -19.9, .06), (7.6, -18.6, .06), (8.8, -17.6, .06)]):      # 내려놓은 수관과 관창
    line(P, .062, hm, 'hose'); a, b = Vector(P[-2]), Vector(P[-1]); d = (b - a).normalized(); b.z = .08; line([b, b + d * .12, b + d * .24, b + d * .36], .075, mt, 'cpl'); line([b + d * .3, b + d * .45, b + d * .6, b + d * .8], .055, blk, 'noz'); line([b + d * .76, b + d * .84, b + d * .9, b + d * .98], .088, mt, 'tip')
ME = {}
for k in ('crew', 'resc', 'work', 'cmdr'):
    with bpy.data.libraries.load(SD + 'm_%s.blend' % k) as (src, dst): dst.meshes = [n for n in src.meshes if n.startswith('m_' + k)]
    ME[k] = sorted(dst.meshes, key=lambda m: m.name)
def along(P, d):
    for i in range(len(P) - 1):
        a, b = Vector(P[i]), Vector(P[i + 1]); L = (b - a).length
        if d <= L or i == len(P) - 2: return a + (b - a) * (d / L), (b - a) / L
        d -= L
def soft(P, d):      # 꺾이는 곳을 둥글게: 앞뒤 1.2 m 를 고르게 섞는다
    q = [along(P, max(0, d + e))[0] for e in np.linspace(-1.2, 1.2, 9)]; p = sum(q, Vector((0, 0))) / 9; return p, (q[-1] - q[0]).normalized()
NL, SL = [(-11.6, -19.5), (-36, -19.5)], [(-11.6, -20.9), (-36, -20.8)]; DO = [(-5.7, -6.5), (-5.7, -12.2)]      # 부축한 조는 펌프차 쪽 줄, 나머지는 길 쪽 줄. 문 안 무너진 상자(x -4.8 ~ -2.4)를 비켜 나온다
# (종류, 길, 처음 간 거리 m, 빠르기 m/s, 걸음 어긋남)
W_ = [('crew', [(-3.4, -16.4), (-5.6, -20.6)] + SL, .4, 3.0, .1), ('crew', [(-1.6, -17.2), (-4.2, -21.2)] + SL, 0, 2.9, .55), ('crew', [(9.6, -16.6), (3, -18.6), (-3.4, -21.0)] + SL, .6, 3.2, .3), ('crew', [(10.9, -17.9), (4.0, -20.0), (-2.4, -21.5)] + SL, 0, 3.1, .8), ('crew', DO + [(-5.3, -15.6), (-7.0, -18.9)] + NL, 2.0, 2.4, .2)]
PAIR = [(DO + [(-5.3, -15.6), (-7.2, -18.8)] + NL, 8.3, 2.1, 0.), (DO + [(-5.3, -15.6), (-7.0, -18.9)] + NL, 4.9, 2.1, .45)]
ST = dict(crew=4 * .40, resc=4 * .28, work=4 * .28); OB = [(bpy.data.objects.new('g%d' % i, ME['crew'][0])) for i in range(len(W_) + 2 * len(PAIR) + 1)]; [bpy.context.collection.objects.link(o) for o in OB]
for o in OB: o.scale = (SC,) * 3
def put(o, k, p, d, dist, ph): n = len(ME[k]); o.data = ME[k][int(((dist / (ST[k] * SC) + ph) % 1) * n) % n]; o.location = (p.x, p.y, 0); o.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.pi)      # 모형의 앞은 -x 쪽이라 반 바퀴 돌린다(안 돌리면 뒤로 뛴다); o.hide_render = p.x < -35
def pose(t):
    i = 0
    for k, P, d0, v, ph in W_: d = d0 + v * t; p, u = soft(P, max(0, d)); put(OB[i], k, p, u, d, ph); i += 1
    for P, d0, v, ph in PAIR:
        d = d0 + v * t; p, u = soft(P, d); n = Vector((-u.y, u.x)) * .35 * SC; put(OB[i], 'resc', p - n + u * .22, u, d, ph); put(OB[i + 1], 'work', p + n, u, d, ph + .03); i += 2
    o = OB[i]; n = len(ME['cmdr']); o.data = ME['cmdr'][int(t / (26 / 24) * n) % n]; o.location = (-9.9, -18.0, 0); o.rotation_euler = (0, 0, math.radians(10) + math.pi)
S = bpy.context.scene; cam = S.camera; cam.data.lens = OP.LENS; r = S.render; S.cycles.samples = int(os.environ.get('SPP', 10)); r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 1)); r.resolution_x, r.resolution_y = 2228, 1253
loc, tgt = OP.cam_deg(320.); cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update()
P = [w2(S, cam, Vector(p)) for p in ((-1.4, -12.5, 0), (-1.4, -12.5, 3), (-7, -12.5, 3), (11.6, -16, 2.4), (11.6, -18.8, 0), (-4, -21.6, 0), (-14, -21.6, 2.5), (-14, -16, 2.5), (-14, -21.6, 0))]; BX = [max(0, min(p.x for p in P)), min(1, max(p.x for p in P)), max(0, min(p.y for p in P)), min(1, max(p.y for p in P))]
FAR = [o for o in bpy.data.objects if o.type == 'MESH' and o not in OB and min((o.matrix_world @ Vector(c) - Vector((-2, -14, 2))).length for c in o.bound_box) > 26 and max(o.dimensions) < 90]; print('먼 것', len(FAR), flush=True)
if CHK:      # 사람끼리 · 사람과 차가 겹치는 순간 찾기
    m = {}; names = ['대원%d' % i for i in range(len(W_))] + ['구1', '작1', '구2', '작2', '지휘대장']; car = ((-20.9, -18.3, -11., -14.9), (-32., -27.5, -18.6, -21.8),  (-13.2, -26.6, -2.6, -22.5), (5.2, -26.6, 13.6, -22.5))
    for f in range(0, 214):
        pose(f / 24); q = [o.location.copy() for o in OB]
        for i in range(len(q)):
            for a in car: d = math.hypot(max(a[0] - q[i].x, 0, q[i].x - a[2]), max(a[1] - q[i].y, 0, q[i].y - a[3])); k = (names[i], '차'); m[k] = min(m.get(k, (9, 0)), (round(d, 2), f))
            for j in range(i): k = (names[j], names[i]); m[k] = min(m.get(k, (9, 0)), (round((q[i] - q[j]).length, 2), f))
    bpy.context.view_layer.update(); print('끝 화면 x(<379 면 밖)', [round(w2(S, cam, p + Vector((0, 0, 1))).x * 2228) for p in q[:-1]]); print('가까운 순간', sorted((v, k) for k, v in m.items())[:9], '\n끝 자리', [(n, round(p.x, 1)) for n, p in zip(names, q)]); sys.exit()
for a in sys.argv[3:]:
    [setattr(o, 'hide_render', a != 'bgs') for o in FAR]
    f = SD + GO + (a if a == 'bg' or a == 'bgs' else '%04d' % int(a)); t0 = time.time()
    if os.path.exists(f + '.npz'): continue
    if a in ('bg', 'bgs'): [setattr(o, 'hide_render', True) for o in OB]
    else: pose(int(a) / 24); [setattr(o, 'hide_render', False) for o in OB[-1:]]
    if a == 'bgs': r.resolution_x, r.resolution_y = 1440, 810; r.use_border = False
    else: r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = BX
    bx = BX
    if a not in ('bg', 'bgs'):
        bpy.context.view_layer.update(); L_ = OB if int(a) < 214 else OB[-1:]; [setattr(o, 'hide_render', o.hide_render or int(a) >= 214) for o in OB[:-1]]; Q = [w2(S, cam, o.location + Vector((u, v, h))) for o in L_ if not o.hide_render for u in (-1.5, 1.5) for v in (-1.9, 1.5) for h in (0, 2.9)]; bx = [max(BX[0], min(p.x for p in Q)), min(BX[1], max(p.x for p in Q)), max(BX[2], min(p.y for p in Q)), min(BX[3], max(p.y for p in Q))]; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = bx
    r.filepath = f + '.exr'; bpy.ops.render.render(write_still=True); r.resolution_x, r.resolution_y = 2228, 1253; C = Z = None
    for p in OpenEXR.File(f + '.exr').parts:
        for n, c in p.channels.items():
            if 'Combined' in n: C = c.pixels
            if 'Depth' in n: Z = c.pixels
    x0, x1, y0, y1 = int(bx[0] * 2228) + 2, int(bx[1] * 2228) - 2, int((1 - bx[3]) * 1253) + 2, int((1 - bx[2]) * 1253) - 2
    if a == 'bgs': np.savez(f + '.npz', c=C[..., :3].astype(np.float16), z=np.minimum(Z if Z.ndim == 2 else Z[..., 0], 60000).astype(np.float16))
    else: np.savez(f + '.npz', c=C[y0:y1, x0:x1, :3].astype(np.float16), box=np.array((x0, y0, x1, y1)))
    os.remove(f + '.exr'); print('장', a, round(time.time() - t0, 1), (x0, y0, x1, y1), flush=True)
