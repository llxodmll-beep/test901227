"""33쪽 위험성 평가(2027-01-03 사용자 요청): 21쪽 드론 장면(orb21.py 가 저장한 .blend)에서 불난 쪽 지붕을 처지게, 앞벽 위쪽을 밖으로 밀려나게 바꾼다.   risk33_scene.py <들어갈 .blend> <나올 .blend>"""
import bpy, sys, math, bmesh
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); n = 0
def warp(p):
    x, y, z = p; q = z
    k = math.exp(-((x - 12.5) / 5.2) ** 2)
    if z > 5.6: q -= 2.3 * k * max(0, 1 - (abs(y) / 12.6) ** 2.2) * min(1, (z - 5.6) / 1.2)      # 지붕 처짐
    if y < -9.5: y -= 1.15 * math.exp(-((x - 12) / 4.6) ** 2) * max(0, min(1, (z - .6) / 6.)) ** 1.4      # 앞벽 위쪽이 밖으로
    return Vector((x, y, q))
for o in list(bpy.data.objects):
    if o.type != 'MESH': continue
    b = [o.matrix_world @ Vector(c) for c in o.bound_box]; x0, x1 = min(p.x for p in b), max(p.x for p in b); y0, y1 = min(p.y for p in b), max(p.y for p in b); z1 = max(p.z for p in b)
    if x0 < -30 or x1 > 24 or y0 < -14.6 or y1 > 14.6 or z1 < 5 or x1 < 5: continue
    print('휨', o.name, len(o.data.vertices), [round(v, 1) for v in (x0, x1, y0, y1, z1)])
    o.data = o.data.copy(); bm = bmesh.new(); bm.from_mesh(o.data)
    for L in (3., 1.5, .8):
        M = o.matrix_world; e = [e for e in bm.edges if (e.verts[0].co - e.verts[1].co).length > L and max((M @ v.co).x for v in e.verts) > 2 and min((M @ v.co).x for v in e.verts) < 22]
        if e: bmesh.ops.subdivide_edges(bm, edges=e, cuts=1, use_grid_fill=True)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); I = M.inverted()
    fr = {v for f in bm.faces if o.data.materials[f.material_index].name.startswith('frp') for v in f.verts}      # 채광판은 처진 곳에서 지붕에 묻히지 않게 조금 띄운다
    for v in bm.verts:
        p = M @ v.co; q = warp(p); q.z += .34 * math.exp(-((p.x - 12.5) / 6.5) ** 2) if v in fr else 0; v.co = I @ q
    bm.to_mesh(o.data); bm.free(); n += 1
print('고친 것', n); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])
