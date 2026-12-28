"""40쪽 「통제단 가동」(2026-12-28 사용자 요청): 「긴급구조통제단」 천막(지휘관 · 상황판 · 지도 탁자)과 「현장응급의료소」 천막(간이침대 · 구급대원)을 나란히 — 세로 칸(724×1207)에 맞춘 입체 그림.
쓰는 법: python icp3d.py <나올 PNG> [표본 수] [너비]. 인물 조각(지휘관 · 구급대원)은 taestep/media/iso 의 것을 판으로 세운다."""
import sys, os
OUTF = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 48; WP = int(sys.argv[3]) if len(sys.argv) > 3 else 724; sys.argv = [sys.argv[0], '/tmp']; HERE = os.path.dirname(os.path.abspath(__file__)); MED = os.path.join(HERE, '../../../taestep/media/')
exec(open(HERE + '/parts.py', encoding='utf8').read().split('\ndef cab(')[0])
reset(); mats()
for k, *v in (('cloth', 'F4F1EA', .85), ('wall_', 'D9D3C6', .9), ('or_', 'E8590C', .65), ('gr_', '15805A', .65), ('mat_', '4C565E', .95), ('mat3', '51635A', .95), ('pad', '4E6A45', .8), ('pil', 'EDEFF2', .8), ('sheet', 'BFD6DE', .8), ('bag', 'C8202A', .6), ('sal', 'DDE8EE', .2), ('road', '3A3F55', .95), ('walk', '8F88A6', .95), ('mapb', '2E6FD0', .6), ('mapg', '58A55C', .7), ('mapy', 'F2C23A', .6), ('wt', 'F7F7F4', .5), ('ltr', 'FFFFFF', .5, 0, 0, .55), ('lamp_', 'FFF0CF', .3, 0, 0, 5)): M[k] = mat(k, *v)
def tri(P, m, th=.03):
    me = bpy.data.meshes.new('f'); me.from_pydata(P, [], [tuple(range(len(P)))]); o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o); me.materials.append(m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = th; return o
def tent(x, y, name, band, mat_, L=4.15, W=2.7, E=2.75, PK=3.45, fs=.60):
    box(x, y, .02, L + .1, W + .1, .04, M[mat_], .01); a, b = L / 2 + .12, W / 2 + .12; C = [(x - a, y - b, E), (x + a, y - b, E), (x + a, y + b, E), (x - a, y + b, E)]; R1, R2 = (x - a * .55, y, PK), (x + a * .55, y, PK)
    for f in ([C[0], C[1], R2, R1], [C[1], C[2], R2], [C[2], C[3], R1, R2], [C[3], C[0], R1]): tri(f, M['cloth'])
    for (x0, y0, _), (x1, y1, _) in zip(C, C[1:] + C[:1]): box((x0 + x1) / 2, (y0 + y1) / 2, E - .27, abs(x1 - x0) + .02 if y0 == y1 else .03, abs(y1 - y0) + .02 if x0 == x1 else .03, .74, M[band], .008)      # 이름이 크게 들어가는 앞 띠
    text(name, x, y - b - .035, E - .27, fs, M['ltr'], (90, 0, 0), 0, .008); [box(x, y - b - .02, E - .27 + s * .345, a * 2, .015, .025, M['wt'], .002) for s in (-1, 1)]
    for u in (-L / 2, L / 2):
        for v in (-W / 2, W / 2): cyl(x + u, y + v, E / 2, .045, E, M['steel'], .005, v=20); box(x + u, y + v, .05, .26, .26, .03, M['steel'], .008)
    box(x, y + W / 2, E / 2, L, .025, E - .1, M['wall_'], .005); box(x - L / 2, y + .2, E / 2, .025, W - .5, E - .1, M['wall_'], .005); box(x + L / 2, y + .2, E / 2, .025, W - .5, E - .1, M['wall_'], .005); box(x, y - .2, E - .62, 1.5, .08, .05, M['lamp_'], .01)
    l = bpy.data.lights.new('p', 'AREA'); l.energy = 130; l.color = (1, .86, .66); l.size = 2.4; o = bpy.data.objects.new('p', l); bpy.context.collection.objects.link(o); o.location = (x, y - .3, E - .1)
    slope = math.degrees(math.atan2(PK - E, b)); return slope, b, E, PK
YB, YF, XB, XF = 4.75, -3.35, -.42, .30
box(0, 0, -.05, 40, 60, .1, M['road'], .0); box(0, 14.6, .02, 40, 16, .12, M['walk'], .02)
[box(-10 + i * 1.6, 0.05, .003, .8, .1, .006, M['wt'], .001) for i in range(14)]
sl, b, E, PK = tent(XB, YB, '긴급구조통제단', 'or_', 'mat_'); text('119', XB, YB - b * .52, E + (PK - E) * .48 + .03, .66, M['or_'], (sl, 0, 0), .18, .006)
tent(XF, YF, '현장응급의료소', 'gr_', 'mat3'); zc, yc = E + (PK - E) * .48 + .03, YF - b * .52
for w, h in ((.62, .2), (.2, .62)): o = box(XF, yc, zc, w, h, .02, M['gr_'], .004); o.rotation_euler = (math.radians(sl), 0, 0)
# 통제단 안: 상황판(지도 · 표시) · 지도 탁자 · 모니터
bx, by = XB - .95, YB + 1.0; box(bx, by, 1.22, 1.72, .05, 1.12, M['wt'], .012); box(bx, by + .01, 1.22, 1.82, .04, 1.22, M['dgray'], .015); f_ = by - .035
[box(bx + u, f_, 1.22 + v, w, .012, h, M[m], .002) for u, v, w, h, m in ((-.5, .28, .5, .34, 'mapg'), (.02, .28, .42, .34, 'mapb'), (.52, .28, .44, .34, 'mapy'), (-.5, -.2, .5, .42, 'mapb'), (.28, -.2, .92, .42, 'mapg'))]; [box(bx + u, f_ - .012, 1.22 + v, w, .01, h, M['wt'], .001) for u, v, w, h in ((.28, -.13, .92, .05), (.1, -.2, .05, .42), (-.5, .28, .5, .04))]; [cyl(bx + u, f_ - .03, 1.22 + v, .055, .03, M['bag'], .004, (90, 0, 0), 20) for u, v in ((.42, -.28), (-.05, -.06), (-.42, -.3))]
box(XB - .75, YB - .1, .78, 1.5, .8, .05, M['wt'], .012); [cyl(XB - .75 + u * .88, YB - .1 + v, .39, .025, .78, M['steel'], .004, v=12) for u in (-.76, .76) for v in (-.34, .34)]
box(XB - 1.05, YB - .16, .812, .8, .56, .008, M['mapg'], .002); box(XB - 1.05, YB - .16, .818, .8, .07, .004, M['wt'], .001); box(XB - .95, YB - .16, .82, .07, .56, .004, M['wt'], .001); box(XB - .3, YB + .02, 1.02, .5, .04, .34, M['dgray'], .01); box(XB - .3, YB - .005, 1.02, .45, .012, .29, M['mapb'], .003); box(XB - .3, YB + .02, .83, .2, .16, .03, M['dgray'], .01)
# 의료소 안: 간이침대 둘 · 수액대 · 구급가방
def cot(x, y, sheet=0):
    box(x, y, .46, .68, 1.8, .08, M['pad'], .03); box(x, y + .7, .54, .52, .3, .1, M['pil'], .04)
    if sheet: box(x, y - .3, .512, .7, 1.05, .04, M['sheet'], .015)
    for s in (-1, 1): cyl(x + s * .32, y, .42, .024, 1.84, M['steel'], .004, (90, 0, 0), 12); [cyl(x + s * .32, y + q, .21, .022, .42, M['steel'], .004, v=12) for q in (-.75, .75)]
cot(XF - 1.5, YF + .15, 1); cot(XF - .55, YF + .15); cyl(XF - 1.02, YF + .95, .95, .018, 1.9, M['steel'], .003, v=10); box(XF - 1.02, YF + .95, 1.86, .34, .02, .02, M['steel'], .004); box(XF - 1.14, YF + .93, 1.68, .14, .05, .26, M['sal'], .03)
box(XF + 1.45, YF + .75, .78, .9, .6, .05, M['wt'], .012); [cyl(XF + 1.45 + u, YF + .75 + v, .39, .022, .78, M['steel'], .004, v=12) for u in (-.4, .4) for v in (-.26, .26)]; box(XF + 1.35, YF + .7, .95, .4, .3, .28, M['bag'], .05); box(XF + 1.35, YF + .54, .95, .2, .012, .06, M['wt'], .002); box(XF + 1.35, YF + .54, .95, .06, .014, .2, M['wt'], .002)
AZ, EL = math.radians(-5), math.radians(22); v = Vector((math.sin(AZ) * math.cos(EL), math.cos(AZ) * math.cos(EL), -math.sin(EL))); sc = bpy.context.scene; cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_end = 200
HP = round(WP * 1207 / 724); T = Vector((0, .0, 1.62)); cam.location = T - v * 40; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); cam.data.sensor_fit = 'VERTICAL'; cam.data.ortho_scale = 9.0; sc.render.resolution_x, sc.render.resolution_y = WP, HP
def man(f, x, y, h, flip=False):      # 카메라를 보고 선 인물 판. 발이 (x, y, 0)
    from PIL import Image; a = Image.open(MED + f).convert('RGBA'); a = a.crop(a.getchannel('A').point(lambda p: 255 if p > 40 else 0).getbbox()); p = OUTF + '.' + os.path.basename(f) + '.png'; a.save(p); w = h * a.width / a.height; r = Vector((math.cos(AZ), -math.sin(AZ), 0)); u = Vector((0, 0, 1)); o0 = Vector((x, y, .03)); k = 1 / math.cos(EL)
    P = [o0 - r * w / 2, o0 + r * w / 2, o0 + r * w / 2 + u * h * k, o0 - r * w / 2 + u * h * k]; me = bpy.data.meshes.new('m'); me.from_pydata([tuple(q) for q in P], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((1, 0), (0, 0), (0, 1), (1, 1)) if flip else ((0, 0), (1, 0), (1, 1), (0, 1)))]
    m = bpy.data.materials.new('m'); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); e = n.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = .95; tr = n.nodes.new('ShaderNodeBsdfTransparent'); mx = n.nodes.new('ShaderNodeMixShader'); ou = n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(t.outputs[0], e.inputs[0]); n.links.new(t.outputs[1], mx.inputs[0]); n.links.new(tr.outputs[0], mx.inputs[1]); n.links.new(e.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], ou.inputs[0]); me.materials.append(m); o = bpy.data.objects.new('m', me); bpy.context.collection.objects.link(o)
man('iso/fig-cmdr-point-u.webp', XB + 1.25, YB - 2.5, 1.95, True); man('iso/fig-medic.png', XF + .95, YF - 2.15, 1.9)
def cone(x, y): cyl(x, y, .03, .2, .05, M['or_'], .01, v=24); [cyl(x, y, .08 + i * .1, .14 - i * .026, .1, M['wt' if i in (2,) else 'or_'], .004, v=24) for i in range(5)]
cone(XF - 1.9, YF - 2.3); cone(XB - 2.0, YB - 2.2)
box(0, 11.2, 3.4, 30, .3, 6.8, M['stone'], .02); box(0, 11.0, 5.0, 30, .7, .3, M['belt'], .02); [(box(-9 + i * 2.6, 11.03, 2.35, 1.5, .06, 1.5, M['frame'], .01), box(-9 + i * 2.6, 10.98, 2.35, 1.3, .06, 1.3, M['winw' if i in (2, 4) else 'curt'], .005)) for i in range(8)]; import random as rd_; rd_.seed(4)
def hedge():      # 잎 조각 수천 장으로 된 낮은 생울타리
    for m_ in ('leaf', 'leaf2'):
        V, F = [], []
        for _ in range(9000):
            x, a_ = rd_.uniform(-6, 6), rd_.uniform(0, math.pi); h_ = 1.02 + .05 * math.sin(x * 3.1) + .03 * math.sin(x * 7.3); r_ = rd_.uniform(.88, 1.04); c = Vector((x, 9.75 - .55 * math.cos(a_) * r_, h_ * math.sin(a_) ** .6 * r_)); u = Vector((rd_.gauss(0, 1), rd_.gauss(0, 1), rd_.gauss(0, 1))).normalized(); w_ = u.orthogonal().normalized(); k = rd_.uniform(.05, .085); n0 = len(V); V += [tuple(c + u * k), tuple(c + w_ * k * .6), tuple(c - u * k), tuple(c - w_ * k * .6)]; F.append((n0, n0 + 1, n0 + 2, n0 + 3))
        me = bpy.data.meshes.new('hedge'); me.from_pydata(V, [], F); me.materials.append(M[m_]); o = bpy.data.objects.new('hedge', me); bpy.context.collection.objects.link(o)
    box(0, 9.75, .48, 12, .9, .9, M['grass'], .2); box(0, 9.2, .12, 12.4, .12, .3, M['curb'], .02)
hedge()
if os.environ.get('EMPTY'):      # 바닥 · 배경만(「대응단계 발령」 칸의 바탕, cut/r76_gather.py)
    [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type in ('MESH', 'FONT') and o.location.y < 9 and not (max(o.dimensions) > 15) and abs(o.location.z) > .01 or o.name.startswith('m')]; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'LIGHT']
    [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('f')]
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.60, .56, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
for d, en, c in (((-.45, .6, -1), 1.9, (.95, .9, 1.)), ((.8, .7, -.8), .6, (.75, .72, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .25; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.transparent_max_bounces = 12; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.filepath = OUTF; bpy.ops.render.render(write_still=True); print('ICP OK', flush=True); os._exit(0)
