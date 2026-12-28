"""26쪽 드론 영상의 옥상 사람 자리 뒤 배경만 그린다(사람 · 연기 없이, 2026-12-28). 붙이는 도구 = cut/r81_noroof.py
    LIB=… FPS=30 W=1920 H=1080 SPP=12 python3 roofbg.py <나올 폴더> <시작 각도> <끝 각도> <간격>  → b<각도>.jpg + b<각도>.json(그린 네모, 화면 비율)"""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); _a = sys.argv[1:]; sys.argv = ['town.py', 'orb', _a[0], '0', '1']; __file__ = _d + '/town.py'
exec(open(__file__, encoding='utf8').read().split("print('build ok'")[0])
from bpy_extras.object_utils import world_to_camera_view as wv4
def sec(g):
    lo, hi = 0, orbpath.TOTAL
    for _ in range(40): lo, hi = ((lo + hi) / 2, hi) if orbpath.deg((lo + hi) / 2) < g else (lo, (lo + hi) / 2)
    return lo
g = float(_a[1])
while g < float(_a[2]):
    p_ = '%s/b%06.2f' % (_a[0], g)
    if not os.path.exists(p_ + '.jpg'):
        t0 = time.time(); frame(sec(g) * FPS); q = [wv4(s, co, RB[0].matrix_world @ v.co) for v in RB[0].data.vertices]; b = [min(v.x for v in q) - .012, max(v.x for v in q) + .012, min(v.y for v in q) - .02, max(v.y for v in q) + .02]
        RB[0].hide_render = SB[0].hide_render = True; s.render.use_border = True; s.render.use_crop_to_border = False; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = b
        json.dump(b, open(p_ + '.json', 'w')); s.render.filepath = p_ + '.jpg'; s.render.image_settings.quality = 96; bpy.ops.render.render(write_still=True); print('R', g, round(time.time() - t0, 1), flush=True)
    g = round(g + float(_a[3]), 2)
os._exit(0)
