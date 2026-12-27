"""문 개방 장면(2026-12-26 사용자 요청 "도어엔트리 절차 · 하지 않으면 폭발 · 대원 부상 → RIT"): 3층 현관문을 사이에 둔 불난 거실(왼쪽)과 복도(오른쪽)의 단면.
쓰는 법: python door3d.py <나올 폴더> <이름> <문 열린 각도 0~95> <불 세기 0~3> [표본 수] [배율]  → <이름>.png + door.json(붙일 자리 px, 1456×1080 기준)"""
import sys, os
OUT, NAME, ANG, FIRE = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); N = int(sys.argv[5]) if len(sys.argv) > 5 else 40; K = float(sys.argv[6]) if len(sys.argv) > 6 else 1.25
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rooms3d.py'), encoding='utf-8').read().split('\n'); _i = next(i for i, l in enumerate(_s) if l.startswith('box(W - .05, (1.25 + D)')); _j = max(i for i in range(_i) if _s[i].startswith('def '))
_N, _K = N, K; sys.argv = ['x', OUT, '3']; _k = _j + 1
while _k < _i and (_s[_k].startswith(' ') or not _s[_k].strip()): _k += 1
exec('\n'.join(_s[:_k]))
N, K = _N, _K; W, D, H, XD = 8.5, 2.9, 2.5, 4.6      # 전체 폭 · 깊이 · 높이 · 문이 난 벽 자리(왼쪽 = 집 안, 오른쪽 = 복도)
WL, CO = 'E9DFCF', 'CFD3DB'
box(W / 2, D / 2, -.28, W + .2, D + .2, .26, '8C8798', .02)      # 바닥판
box(XD / 2, D / 2, -.02, XD, D, .03, 'B98A5C', 0, r=.5); [box(XD / 2, .15 + i * .3, .008, XD, .012, .006, '9A7048', 0) for i in range(9)]      # 마루
for i in range(6):
    for j in range(5): box(XD + .32 + i * .54, .28 + j * .54, -.02, .525, .525, .035, 'A9AEB9' if (i + j) % 2 else 'B4B9C4', .004, r=.4)      # 복도 타일
box(XD / 2, D + .05, 0, XD, .1, H, WL, 0, r=.9); box((XD + W) / 2, D + .05, 0, W - XD, .1, H, CO, 0, r=.9); box(-.05, D / 2, 0, .1, D + .2, H, WL, 0, r=.9)
box(XD / 2, D - .01, 0, XD, .03, .1, 'F6F1E8', .004); box((XD + W) / 2, D - .01, 0, W - XD, .03, .1, '6F7686', .004)
DY0, DY1, DH = .6, 1.75, 2.1      # 문 자리(깊이) · 문 높이
box(XD, DY0 / 2, 0, .16, DY0, H, CO, 0, r=.9); box(XD, (DY1 + D) / 2, 0, .16, D - DY1, H, CO, 0, r=.9); box(XD, (DY0 + DY1) / 2, DH, .16, DY1 - DY0, H - DH, CO, 0, r=.9)
[box(XD, y, 0, .2, .07, DH + .05, '3E4653', .008) for y in (DY0, DY1)]; box(XD, (DY0 + DY1) / 2, DH, .2, DY1 - DY0 + .07, .07, '3E4653', .008)
[box(W / 2, D / 2 if 0 else D + .05, H, W + .1, .1, .05, '6F6A80', 0)]; box(XD, D / 2, H, .16, D, .05, '6F6A80', 0); box(-.05, D / 2, H, .1, D + .2, .05, '6F6A80', 0)
# 현관문: 경첩은 안쪽 벽(뒤), 바깥(복도)으로 열리지 않고 집 안으로 민다
import math
from mathutils import Matrix
E0 = set(bpy.data.objects); LW = DY1 - DY0 - .08
box(0, -LW / 2, .02, .06, LW, DH - .03, '7C3F32', .012, r=.45); [box(.034, -LW / 2, z, .012, LW - .28, h, '8E4B3C', .01, r=.45) for z, h in ((.28, .7), (1.12, .72))]
box(.05, -LW + .11, .98, .035, .07, .3, '22262C', .01, r=.3); box(.075, -LW + .11, 1.16, .012, .05, .09, '5E8FD0', 0, e=.7); cyl(.09, -LW + .11, 1.0, .017, .15, 'D9DDE2', metal=1, r=.25); box(.045, -LW / 2, 1.62, .012, .2, .11, 'E9E4D8', .004)
M = Matrix.Translation((XD, DY1 - .04, 0)) @ Matrix.Rotation(-math.radians(ANG), 4, 'Z')
bpy.context.view_layer.update(); [setattr(o, 'matrix_world', M @ o.matrix_world) for o in set(bpy.data.objects) - E0]
# 거실 살림
char = FIRE >= 2; cc = lambda a, b='2E2622': b if char else a
window(1.55, .95, 1.35, 1.1, cc('7C4A3A')); SX = 2.45
box(SX, D - .55, .12, 2.0, .85, .3, cc('5E7F8C'), .06); box(SX, D - .2, .3, 2.0, .24, .62, cc('5E7F8C'), .08); [box(SX + s * .98, D - .55, .12, .22, .87, .52, cc('547382'), .07) for s in (-1, 1)]; [box(SX + s * .42, D - .6, .4, .8, .7, .14, cc('6C8E9B', '3A2E28'), .06) for s in (-1, 1)]
HX = 1.0; box(HX, 1.45, .03, .46, .24, .66, '2B2F36', .04, r=.4); [cyl(HX, 1.31, z, .016, .34, 'FF6A1E', 0, (0, 90, 0), e=14).__setattr__('location', (HX, 1.31, z)) for z in (.2, .3, .4, .5)]      # 발화점 — 27쪽 단면과 같은 전기히터
box(2.7, 1.1, .32, 1.1, .5, .05, cc('A9794C'), .02); [cyl(2.7 + a, 1.1 + b, 0, .025, .32, '6B4A32') for a in (-.48, .48) for b in (-.18, .18)]; box(2.6, 1.25, .002, 2.6, 1.3, .015, cc('9C5B4A'), .005, r=.95); box(2.6, 1.25, .016, 2.3, 1.05, .004, cc('D8B99A', '4A3A30'), 0, r=.95)
frame(3.75, 1.35, .6, .5, cc('C8452C')); box(4.1, D - .22, 0, .85, .38, .8, cc('8A6445'), .015); cyl(3.9, D - .22, .8, .07, .16, cc('4E8B6A'))
# 복도: 소화전함 · 층 표시 · 계단 난간
box(6.75, D - .06, .35, .78, .14, 1.15, 'C8322A', .02, r=.4); box(6.75, D - .14, .95, .5, .012, .3, 'F4F1EA', .004); ball(6.45, D - .15, 1.38, .035, 'FF4030', e=6); box(5.55, D - .012, 1.5, .34, .02, .34, '2B3A55', .01); cyl(8.15, .2, 0, .05, .95, '6F7686', metal=1); cyl(8.15, 1.3, 0, .05, .95, '6F7686', metal=1); box(8.15, .75, .93, .07, 1.2, .06, '4A4F5C', .015); [cyl(8.15, .42 + i * .22, 0, .014, .93, '6F7686', metal=1) for i in range(4)]      # 난간은 끌어내는 길(안쪽)을 막지 않게 앞쪽에만
# 보는 각도 · 빛
TH, P = math.radians(-34), math.radians(26); v = Vector((math.sin(TH) * math.cos(P), math.cos(TH) * math.cos(P), -math.sin(P))); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
T = Vector((W / 2 + .1, D / 2, H / 2 - .12)); cam.location = T - v * 30; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); cam.data.ortho_scale = 9.0; sc.render.resolution_x, sc.render.resolution_y = int(1456 * K), int(1080 * K)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.62, .64, 1, 1); bg.inputs[1].default_value = .42
def area(x, y, z, en, size, col): l = bpy.data.lights.new('a', 'AREA'); l.energy = en; l.color = col; l.size = size; o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.location = (x, y, z); return o
area(6.3, 1.3, 2.45, 48, 1.4, (1, .93, .80)); o = area(W / 2, -5, 4.2, 190, 4, (.80, .82, 1)); o.rotation_euler = (math.radians(60), 0, 0)
f = (1, .40, .10); area(1.1, 1.0, .9, 30 + 60 * FIRE, .7, f).rotation_euler = (math.radians(180), 0, 0); area(1.6, 1.2, 2.2, 14 + 46 * FIRE, 1.2, f)
if FIRE >= 2: area(3.6, 1.2, 1.2, 160, 1.2, (1, .5, .16)); area(5.0, 1.1, 1.2, 70, .8, (1, .5, .16)).rotation_euler = (0, math.radians(-90), 0)
from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update()
q = lambda *p: (lambda u: [round(u.x * 1456, 1), round((1 - u.y) * 1080, 1)])(wv(sc, cam, Vector(p)))
J = dict(fl=q(0, 0, 0), fr=q(XD, 0, 0), bl=q(0, D, 0), br=q(XD, D, 0), tfl=q(0, 0, H), tfr=q(XD, 0, H), tbl=q(0, D, H), tbr=q(XD, D, H), d0=q(XD, DY0, 0), d1=q(XD, DY1, 0), dt0=q(XD, DY0, DH), dt1=q(XD, DY1, DH), heat=q(HX, 1.3, .3), cr=q(W, 0, 0), a=q(5.6, .55, 0), b=q(6.5, .9, 0), side=q(5.35, 2.15, 0), m1=q(5, .5, 1.75), m0=q(5, .5, 0)); json.dump(J, open('%s/door.json' % OUT, 'w'))
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = '%s/%s.png' % (OUT, NAME); bpy.ops.render.render(write_still=True); print('DONE', J)
