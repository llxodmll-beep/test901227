"""V4 25장 「실습 안전 수칙」 계단 그림(블렌더 bpy): 네 구간(4단 + 계단참) → 정상 받침. 켜진 단 수마다 한 장(바탕은 투명).
<bpy 파이썬> climb25_bg.py <나올 폴더> <시작> <끝> — 시작 -1 이면 화면 좌표 geo.json 만"""
import os, sys, json, math
OUT, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
_f = __file__; __file__ = os.path.join(os.path.dirname(os.path.abspath(_f)), '..', 'firstin-deck', 'town', 'parts.py'); exec(open(__file__, encoding='utf-8').read())
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; mats()
TR, LD, RI, WD, NS = .40, 1.42, .124, 1.9, 20; SC = ('6B5335', '8E6B40', 'B98749', 'E8A45C'); OFF = '33363D'
XS, x = [], 0
for j in range(NS): w = LD if j % 5 == 4 else TR; XS.append((x, w)); x += w
PX, PWD, TOP = x, 4.9, RI * NS + .06
lin3 = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4)); SM = []
for j, (x0, w) in enumerate(XS):
    h = RI * (j + 1); m = mat('st%d' % j, OFF, .55); e = mat('le%d' % j, '565B66', .4, 0, 0, .05); SM.append((m, e))
    box(x0 + w / 2, 0, h / 2, w - .006, WD, h, m, .012); box(x0 + .02, 0, h - .012, .045, WD + .01, .028, e, .008); box(x0 + w / 2, -WD / 2 - .004, h - .028, w - .02, .02, .045, e, .006)
pm = mat('plm', '26282D', .5); pl = mat('ple', 'E8A45C', .4, 0, 0, .5); box(PX + PWD / 2, 0, TOP / 2, PWD, WD + 1.2, TOP, pm, .02); box(PX + PWD / 2, -WD / 2 - .605, TOP - .035, PWD - .04, .02, .05, pl, .008)
CXP = PX + 1.75; cyl(CXP, 0, TOP + .02, .86, .04, pm, .01, v=64); rg = mat('rg', 'E8A45C', .3, 0, 0, .5); tor(CXP, 0, TOP + .045, .86, .022, rg)
def lamp(t, e, c, loc, to, **k): l = bpy.data.lights.new('l', t); l.energy = e; l.color = c; [setattr(l, a, b) for a, b in k.items()]; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - o.location).to_track_quat('-Z', 'Y').to_euler()
lamp('AREA', 1500, (1, .95, .88), (3, -10, 10), (8, 0, 1), size=8); lamp('AREA', 600, (.8, .88, 1), (10, 8, 8), (8, 0, 2), size=6)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.05, .055, .065, 1)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.lens = 57; co.location = (6.0, -29, 6.4); co.rotation_euler = (Vector((8.3, 0, 1.6)) - co.location).to_track_quat('-Z', 'Y').to_euler()
s.render.engine = 'CYCLES'; s.cycles.samples = 24; s.cycles.use_denoising = True; s.cycles.max_bounces = 3; s.render.film_transparent = True; s.render.resolution_x, s.render.resolution_y = 2400, 760; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.use_persistent_data = True; s.view_settings.view_transform = 'Standard'
if A < 0:
    from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update(); q = lambda x, y, z: (lambda v: [round(v.x * 2400, 1), round((1 - v.y) * 760, 1)])(wv(s, co, Vector((x, y, z)))); F = -WD / 2 - .6
    json.dump(dict(top=[q(x0 + w / 2, 0, RI * (j + 1)) for j, (x0, w) in enumerate(XS)], front=[q(x0 + w / 2, -WD / 2, RI * (j + 1)) for j, (x0, w) in enumerate(XS)], left=q(0, -WD / 2, 0), man=q(CXP, 0, TOP + .04), plat=[q(PX, F, TOP), q(PX + PWD, F, TOP), q(PX + PWD, F, 0), q(PX, F, 0)]), open(OUT + '/geo.json', 'w')); sys.exit()
def setm(m, h, em, k): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin3(h) + (1,); b.inputs['Emission Color'].default_value = lin3(em) + (1,); b.inputs['Emission Strength'].default_value = k
for n in range(A, B):
    for j, (m, e) in enumerate(SM): c = SC[j // 5]; on = j < n; setm(m, c if on else OFF, c, .10 if on else 0); setm(e, 'F6DDB8' if on else '565B66', 'F6DDB8' if on else '565B66', .55 if on else .05)
    k = 1.3 if n > NS else .35; setm(pl, 'E8A45C', 'E8A45C', k); setm(rg, 'E8A45C', 'E8A45C', k)
    s.render.filepath = OUT + '/st_%02d.png' % n; bpy.ops.render.render(write_still=True); print('st', n, flush=True)
