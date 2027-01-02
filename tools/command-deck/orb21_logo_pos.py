"""22쪽 「드론 한 바퀴」 차량 네 대의 운전석 쪽 앞문 자리와, 카메라가 도는 각도(0.5도)마다 가려진 정도를 구한다(2027-01-02 사용자 요청 「지휘대장 교안 영상 속 차량에도 로고」).
  <bpy 파이썬> orb21_logo_pos.py <orb21.py 가 SAVE 로 남긴 장면.blend> <나올 json>   → orb21_logo.py 가 쓴다"""
import sys, os, re, json, bpy
from mathutils import Vector
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import orb21_path as OP
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); s = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); CW = 1.9; G = 12; R = []
src = open(H_ + '/logo3d.py', encoding='utf8').read(); i = src.index('LG = {') if 'LG = {' in src else src.index('LG, '); E = lambda *a: None
for l in src.splitlines():
    if l.startswith(('LG', 'for n_, x0_')) : print(l[:200])
LG = {n: (x0 + .73, 1.345, .235) for n, x0 in dict(pump=-4.2, resc=-4.3).items()}; LG['cmd'] = (-.60, .90, .185); LG['bus'] = (-2.42, 1.30, .25)
for o in bpy.data.objects:
    k = o.type == 'MESH' and re.match(r'[a-z]+', o.data.name); k = k and k.group(0)
    if k not in LG: continue
    w = o.matrix_world
    if abs(w.translation.y + 20) > 8 or abs(w.translation.x) > 20: continue
    x, z, r = LG[k]; I = w.inverted(); hits = []      # 문 표면 자리는 실제로 쏘아 맞춘다
    for a, b in ((0, 0), (-.7, -.7), (.7, -.7), (.7, .7), (-.7, .7)):
        p0 = w @ Vector((x + a * r, -6, z + b * r)); d = (w.to_3x3() @ Vector((0, 1, 0))).normalized(); h = o.ray_cast(Vector((x + a * r, -6, z + b * r)), Vector((0, 1, 0))); hits.append(round(h[1].y, 3) if h[0] else None)
    y = min(v for v in hits if v is not None) - .012; P = lambda a, b: w @ Vector((x + a * r, y, z + b * r)); print(k, [round(v, 2) for v in w.translation], hits)
    V = []
    for q in range(720):
        c = Vector(OP.cam_deg(q / 2)[0]); v = ''
        if (I @ c).y > y: V.append(''); continue
        for j in range(G):
            for i in range(G):
                p = P((i + .5) / G * 2 - 1, 1 - (j + .5) / G * 2); d = p - c; v += '0' if s.ray_cast(dg, c, d.normalized(), distance=d.length - .03)[0] else '1'
        V.append(v if '1' in v else '')
    R.append(dict(c=k, o=list(P(0, 0)), u=list(P(1, 0) - P(0, 0)), v=list(P(0, 1) - P(0, 0)), vis=V)); print('  보이는 각도', sum(1 for v in V if v) / 2)
json.dump(dict(G=G, cars=R), open(sys.argv[2], 'w'))
