"""임시의료소(2026-12-26 사용자 요청): 현장 그림과 같은 각도(길 방향 기울기 -.243)로 내려다본 3D 천막 — 바닥판 · 간이침대 2 · 처치대 · 산소통 · 수액대.
쓰는 법: python tent3d.py <나올 PNG> [표본 수]. 사람은 cut/r16_med.py 가 얹는다. 1m = 80px(예전 좌표)."""
import sys, os
OUTF = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 48; sys.argv = [sys.argv[0], '/tmp']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts.py'), encoding='utf8').read().split('\ndef cab(')[0])
reset(); mats(); L, W, E, PK, PX = 3.2, 2.4, 2.42, 3.12, 80
for k, *v in (('cloth', 'F1EFEA', .85), ('wall_', 'DCD6C8', .9), ('band', 'E8590C', .7), ('mat_', '56605A', .95), ('mat2', '6E7A72', .9), ('pad', '4E6A45', .8), ('pil', 'EDEFF2', .8), ('sheet', 'BFD6DE', .8), ('bag', 'C8202A', .6), ('case', 'F0BE1B', .5), ('scr', '7FE0C8', .3, 0, 0, 1.4), ('oxy', '3E8E5A', .35), ('sal', 'DDE8EE', .2)): M[k] = mat(k, *v)
def tri(P, m, th=.025):
    me = bpy.data.meshes.new('f'); me.from_pydata(P, [], [tuple(range(len(P)))]); o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o); me.materials.append(m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = th; return o
box(0, 0, .02, L + .1, W + .1, .04, M['mat_'], .01); [box(x, 0, .042, .03, W, .006, M['mat2'], .001) for x in (-L / 6, L / 6)]
a, b = L / 2 + .1, W / 2 + .1; C = [(-a, -b, E), (a, -b, E), (a, b, E), (-a, b, E)]; R1, R2 = (-.55, 0, PK), (.55, 0, PK)      # 지붕: 짧은 마루가 있는 네 면
for f in ([C[0], C[1], R2, R1], [C[1], C[2], R2], [C[2], C[3], R1, R2], [C[3], C[0], R1]): tri(f, M['cloth'])
for (x0, y0, _), (x1, y1, _) in zip(C, C[1:] + C[:1]):      # 처마 띠
    box((x0 + x1) / 2, (y0 + y1) / 2, E - .19, abs(x1 - x0) + .02 if y0 == y1 else .03, abs(y1 - y0) + .02 if x0 == x1 else .03, .40, M['band'], .008)
text('임시의료소', 0, -b - .03, E - .19, .43, M['white'], (90, 0, 0), 0, .004)
text('119', 0, -.72, E + .33, .62, M['band'], (28.3, 0, 0), .18, .004)
for x in (-L / 2, L / 2):
    for y in (-W / 2, W / 2): cyl(x, y, E / 2, .035, E, M['steel'], .005, v=20); box(x, y, .05, .22, .22, .03, M['steel'], .008)
box(0, W / 2, E / 2, L, .025, E - .1, M['wall_'], .005); box(L / 2, .25, E / 2, .025, W - .5, E - .1, M['wall_'], .005); [box(x, W / 2 - .02, E / 2, .02, .02, E, M['steel'], .003) for x in (-.55, .55)]
def cot(x, sheet=0):
    y = .22; box(x, y, .46, .62, 1.66, .07, M['pad'], .03); box(x, y + .66, .53, .48, .28, .09, M['pil'], .04)
    if sheet: box(x, y - .3, .505, .64, .95, .035, M['sheet'], .015)
    for s in (-1, 1): cyl(x + s * .3, y, .42, .022, 1.7, M['steel'], .004, (90, 0, 0), 12); [cyl(x + s * .3, y + q, .21, .02, .42, M['steel'], .004, v=12) for q in (-.7, .7)]
cot(-1.12, 1); cot(-.3)
box(1.12, .72, .78, .72, .6, .05, M['white'], .012); box(1.12, .72, .34, .68, .56, .03, M['steel'], .008); [cyl(1.12 + x, .72 + y, .39, .02, .78, M['steel'], .004, v=12) for x in (-.32, .32) for y in (-.26, .26)]
box(.98, .82, 1.0, .34, .2, .3, M['dgray'], .03); box(.98, .715, 1.01, .27, .02, .22, M['scr'], .004); box(1.32, .66, .92, .28, .3, .22, M['bag'], .05); box(1.32, .5, .92, .1, .012, .05, M['white'], .002); box(1.12, .66, .48, .42, .34, .24, M['case'], .03)
cyl(.42, .95, .42, .09, .76, M['oxy'], .04, v=28); cyl(.42, .95, .86, .04, .12, M['steel'], .01, v=16)
cyl(.16, .9, .95, .015, 1.9, M['steel'], .003, v=10); box(.16, .9, 1.88, .3, .02, .02, M['steel'], .004); box(.05, .9, 1.72, .12, .04, .22, M['sal'], .03); box(.16, .9, .03, .34, .34, .03, M['dgray'], .01)
AL, EL = math.atan(float(os.environ.get("AZT", ".393"))), math.asin(.618); v = Vector((math.sin(AL) * math.cos(EL), math.cos(AL) * math.cos(EL), -math.sin(EL))); sc = bpy.context.scene; cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_end = 100
T = Vector((0, 0, 1.2)); cam.location = T - v * 30; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); WPX, HPX, K = 420, 420, 3; cam.data.ortho_scale = WPX / PX; sc.render.resolution_x, sc.render.resolution_y = WPX * K, HPX * K
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.60, .56, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
for d, en, c in (((-.5, .55, -1), 1.7, (.93, .88, 1.)), ((.8, .7, -.8), .6, (.75, .72, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .3; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
l = bpy.data.lights.new('p', 'AREA'); l.energy = 62; l.color = (1, .82, .58); l.size = 1.6; o = bpy.data.objects.new('p', l); sc.collection.objects.link(o); o.location = (0, -.1, E - .12)      # 천막 안 조명
from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update()
for n_, q in (('seat', (.62, -.62, 0)), ('st1', (1.25, -1.0, 0)), ('c1', (-1.6, -1.2, 0)), ('c2', (1.6, -1.2, 0)), ('c3', (1.6, 1.2, 0)), ('c4', (-1.6, 1.2, 0))): u = wv(sc, cam, Vector(q)); print('PT', n_, round(u.x * WPX, 1), round((1 - u.y) * HPX, 1))
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = OUTF; bpy.ops.render.render(write_still=True)
