"""33쪽: 바뀐 지붕 · 앞벽 둘레만 다시 찍는다(나머지는 21쪽에서 찍어 둔 o21/f 를 그대로 쓴다). risk33_shot.py <.blend> <나올 폴더> <2.5도 단위 번호…>   환경 FULL=1 이면 전체"""
import sys, os, json, time, bpy, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orb21_path as OP, OpenEXR
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True); s = bpy.context.scene; cam = s.camera; cam.data.lens = OP.LENS; r = s.render; s.cycles.samples = int(os.environ.get('SPP', 16)); r.resolution_x, r.resolution_y = 1440, 810; r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 1))
for f in map(int, sys.argv[3:]):
    b = '%s/orb_%04d' % (out, f)
    if os.path.exists(b + '.npz'): continue
    t0 = time.time(); loc, tgt = OP.cam_deg(2.5 * f); cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.view_layer.update(); bx = [0, 1, 0, 1]
    if not os.environ.get('FULL'):
        P = [w2(s, cam, Vector((x, y, z))) for x in (-1., 21.6) for y, z in ((-14.6, 7.4), (-14.2, 3.), (0, 11.4), (14.6, 7.6), (14.3, 6.2))]; bx = [max(0, min(p.x for p in P)), min(1, max(p.x for p in P)), max(0, min(p.y for p in P)), min(1, max(p.y for p in P))]
        if os.environ.get('LAD'):      # 사다리차 · 복식사다리 둘레만
            P = [w2(s, cam, Vector(p)) for p in [(x, y, z) for x in (-32.6, -17.6) for y in (-28, -20.6) for z in (0, 3.6)] + [(x, y, z) for x in (-22, -14.6) for y in (-21, -13) for z in (3, 7.4)] + [(x, y, z) for x in (-11.4, -9.2) for y in (-15.2, -12.3) for z in (0, 6.3)]]; bx = [max(0, min(p.x for p in P)), min(1, max(p.x for p in P)), max(0, min(p.y for p in P)), min(1, max(p.y for p in P))]
            if bx[1] - bx[0] < .01 or bx[3] - bx[2] < .01: print('밖', f); continue
        r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = bx
    r.filepath = b + '.exr'; bpy.ops.render.render(write_still=True); Z = C = None
    for p in OpenEXR.File(b + '.exr').parts:
        for n, c in p.channels.items():
            if 'Combined' in n: C = c.pixels
            if 'Depth' in n: Z = c.pixels
    np.savez(b + '.npz', z=np.minimum(Z if Z.ndim == 2 else Z[..., 0], 60000).astype(np.float16), c=C[..., :3].astype(np.float16)); os.remove(b + '.exr'); json.dump(dict(box=bx), open(b + '.json', 'w')); print('장', f, round(time.time() - t0, 1), flush=True)
