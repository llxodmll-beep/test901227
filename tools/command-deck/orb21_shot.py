"""orb21.py 가 저장한 장면(.blend)을 열어 찍는다: orb21_shot.py <장면.blend> <나올 폴더> <장 번호…|처음:끝:간격>   환경: PW PH SPP ZOOM=C"""
import sys, os, math, json, time, bpy
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orb21_path as OP; E = os.environ.get; A_ = sys.argv[2:]
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); s = bpy.context.scene; cam = s.camera; cd = cam.data; cd.lens = OP.LENS; s.cycles.samples = int(E('SPP', 24)); s.render.resolution_x, s.render.resolution_y = int(E('PW', 960)), int(E('PH', 540))
if E('ZOOM') == 'S':      # 옆모습: 긴 렌즈, 마당의 차 · 사람 · 수관과 앞을 가리는 것 숨김
    cd.lens = 78
    for o in bpy.data.objects:
        if o.type == 'MESH':
            b = [o.matrix_world @ Vector(c) for c in o.bound_box]; x0, x1 = min(p.x for p in b), max(p.x for p in b); y0, y1 = min(p.y for p in b), max(p.y for p in b); z1 = max(p.z for p in b)
            if (max(x1 - x0, y1 - y0) < 30 and y1 < -13.2 and z1 > .02) or (x0 > 21.5 and max(x1 - x0, y1 - y0) < 60 and z1 > .3): o.hide_render = True
if 1:
    out = A_[0]; os.makedirs(out, exist_ok=True); L = []
    for a in A_[1:]: L += list(range(*map(int, a.split(':')))) if ':' in a else [int(a)]
    import OpenEXR, cv2
    for f in L:
        b = '%s/orb_%04d' % (out, f)
        if os.path.exists(b + '.npz'): continue
        t0 = time.time(); loc, tgt = dict(C=OP.zoom, B=OP.zoomb, T=OP.top, U=OP.top2, W=OP.topw, S=OP.side)[E('ZOOM')](f / 30) if E('ZOOM') else OP.cam_deg(2.5 * f) if E('DEG') else OP.cam(f / 30); cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update()
        s.render.filepath = b + '.exr'; bpy.ops.render.render(write_still=True); fx = OpenEXR.File(b + '.exr'); Z = C_ = None
        for p in fx.parts:
            for n, c in p.channels.items():
                if 'Combined' in n: C_ = c.pixels
                if 'Depth' in n: Z = c.pixels
        im = bpy.data.images.load(b + '.exr') if 0 else None; np.savez(b + '.npz', z=np.minimum(Z if Z.ndim == 2 else Z[..., 0], 60000).astype(np.float16), c=C_[..., :3].astype(np.float16)); os.remove(b + '.exr'); json.dump(dict(loc=list(cam.location), rot=[list(r_) for r_ in cam.matrix_world.to_3x3()], lens=cd.lens), open(b + '.json', 'w')); print('장', f, round(time.time() - t0, 1), flush=True)
