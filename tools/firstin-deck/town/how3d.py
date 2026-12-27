"""9쪽 「가상 재난 현장에서, 무전으로 평가받는다」의 입체 미니어처(2026-12-27 사용자 요청): 추첨 다섯 곳(운영매뉴얼 예시 = 노래방 · 고시원 · 공사장 · 빌라 · 아파트)과 무전기.
쓰는 법: <bpy 파이썬> how3d.py <이름> <나올 PNG> [표본 수]   이름 = sing · gosi · site · villa · apt · radio · (7쪽) laptop · room · sim"""
import sys, os
KIND, OUTF = sys.argv[1:3]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 40; sys.argv = [sys.argv[0], '/tmp']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts.py'), encoding='utf8').read())
reset(); mats()
for k, v in dict(conc=('B7B4AE', .9), navy=('1B2A4A', .5), body=('23262B', .42, 0, .35), body2=('33373E', .6), rubb=('15171A', .75), key=('4A4F58', .55), scr=('A9D8EE', .3, 0, 0, 1.1), ink=('16324A', .5), led=('FF5A14', .3, 0, 0, 2.6), rebar=('8A4A2B', .7), net=('3F8F6B', .8), apt=('E9E6DF', .75), apt2=('5C7CA8', .7), pinkL=('FF4FA0', .4, 0, 0, 1.7), cy=('41D6E8', .4, 0, 0, 1.5), vio=('8A5BFF', .4, 0, 0, 1.4), signw=('FFFFFF', .4, 0, 0, 1.2), orgL=('FF7A1E', .4, 0, 0, 1.1), f1=('FF5A0A', .5, 0, 0, 2.2), f2=('FFC02A', .5, 0, 0, 2.6)).items(): M[k] = mat(k, *v)
FR = (90, 0, 0); base = lambda w, d: [box(0, 0, -.18, w, d, .36, M['walk'], .12), box(0, 0, -.42, w + .1, d + .1, .2, M['dgray'], .1)]
def sing():
    W, D, H = 9.4, 7.4, 9.0; y = -D / 2; base(12.5, 10.6); box(0, 0, H / 2, W, D, H, M['navy'], .08); box(0, 0, H + .1, W + .3, D + .3, .3, M['stone2'], .05)
    for f in range(3):
        z = f * 3 + 1.5; box(0, 0, f * 3 + 2.95, W + .1, D + .1, .14, M['dgray'], .02)
        for x, m in zip((-3.0, 0, 3.0), (('cy', 'pinkL', 'vio'), ('vio', 'cy', 'pinkL'), ('pinkL', 'vio', 'cy'))[f]):
            if f: box(x, y - .05, z - .1, 2.3, .14, 1.5, M['frame'], .02); box(x, y - .1, z - .1, 2.05, .12, 1.25, M[m], .01); box(x, y - .15, z - .1, .07, .1, 1.3, M['frame'], .01)
        [window(yy, z, 1.4, 1.2, W / 2, lit=(f + (yy > 0)) % 2, s=1, axis='y') for yy in (-1.8, 1.8)]
    box(0, y - .1, 1.2, 5.6, .2, 2.4, M['black'], .02); box(0, y - .16, 1.15, 5.2, .16, 2.15, M['winw'], .01); [box(x, y - .24, 1.15, .1, .1, 2.2, M['dgray'], .01) for x in (-1.3, 0, 1.3)]
    box(0, y - .5, 3.1, 8.2, .8, 1.5, M['black'], .08); box(0, y - .93, 3.1, 7.9, .06, 1.25, M['pinkL'], .02); text('노래방', 0, y - .99, 3.08, 1.35, M['signw'], FR, 0, .03)
    box(-W / 2 - .75, y + .4, 6.3, 1.2, .5, 4.4, M['black'], .06); [text(c, -W / 2 - .75, y + .12, 7.6 - i * 1.32, 1.05, M['cy'], FR, 0, .03) for i, c in enumerate('노래방')]
def gosi():
    W, D, F, n = 7.6, 7.2, 2.7, 5; H = F * n; y = -D / 2; base(10.8, 10.4); box(0, 0, H / 2, W, D, H, M['brick'], .06); box(0, 0, H + .2, W + .2, D + .2, .5, M['stone2'], .05); box(1.2, 1, H + 1.3, 2.8, 2.6, 2.0, M['cream'], .05)
    for f in range(n):
        z = f * F + 1.5; box(0, 0, f * F + F - .05, W + .1, D + .1, .12, M['stone2'], .02)
        if f: [window(-2.85 + i * 1.14, z, .72, .95, y, lit=(i * 3 + f * 5) % 4 == 0) for i in range(6)]
        [window(-2.6 + i * 1.3, z, .72, .95, W / 2, lit=(i + f * 2) % 4 == 1, s=1, axis='y') for i in range(5)]
    box(0, y - .08, 1.2, 2.4, .2, 2.3, M['black'], .02); box(0, y - .16, 1.15, 2.0, .1, 2.0, M['winw'], .01); box(0, y - .35, 2.62, 6.6, .55, .95, M['white'], .05); text('고시원', 0, y - .65, 2.6, .92, M['org'], FR, 0, .02)
    box(W / 2 - .3, y - .75, 8.4, .4, 1.3, 4.0, M['white'], .05); [text(c, W / 2 - .3, y - 1.42, 9.6 - i * 1.2, .5, M['org'], FR, 0, .02) for i, c in enumerate('고시원')]
def site():
    W, D, F, n = 9.6, 7.6, 3.0, 4; base(13.6, 11.4)
    for f in range(n + 1): box(0, 0, f * F + .02, W, D, .32, M['conc'], .03)
    for f in range(n):
        [box(x, yy, f * F + 1.5, .55, .55, 2.8, M['conc'], .03) for x in (-4.2, -1.4, 1.4, 4.2) for yy in (-3.3, 0, 3.3)]; box(1.4, 1.4, f * F + 1.5, 2.6, 2.4, 2.8, M['stone2'], .02)
    [cyl(x + a, yy + b, n * F + .75, .045, 1.3, M['rebar'], .004, v=8) for x in (-4.2, -1.4, 1.4, 4.2) for yy in (-3.3, 0, 3.3) for a in (-.17, .17) for b in (-.17, .17)]
    y = -D / 2 - .75
    for i in range(6): cyl(-4.9 + i * 1.96, y, 5.6, .055, 11.2, M['yellow'], .005, v=10); cyl(-4.9 + i * 1.96, y + .6, 5.6, .055, 11.2, M['yellow'], .005, v=10)
    for k in range(5): cyl(0, y, 1.2 + k * 2.4, .05, 9.9, M['yellow'], .005, (0, 90, 0), 10); box(0, y + .3, .95 + k * 2.4, 9.9, .6, .07, M['steel'], .01)
    box(-3.0, y - .07, 7.1, 3.8, .05, 4.6, M['net'], .02)
    X, Y = 5.6, 3.9; H = 18.6; [box(X + a, Y + b, H / 2, .13, .13, H, M['yellow'], .01) for a in (-.45, .45) for b in (-.45, .45)]
    for i in range(18): [box(X + a, Y + b, .5 + i * 1.02, w_, d_, .07, M['yellow'], .005, r) for a, b, w_, d_, r in ((0, -.45, 1.3, .06, (0, 46, 0)), (.45, 0, .06, 1.3, (46, 0, 0)))]
    box(X, Y - .7, H - .7, 1.1, 1.3, 1.4, M['orgL'], .06); box(X - 4.4, Y, H + .3, 12.4, .2, .16, M['yellow'], .02); box(X - 4.4, Y, H + 1.25, 11.6, .12, .12, M['yellow'], .02); [box(X - 10.1 + i * .95, Y, H + .77, 1.3, .08, .08, M['yellow'], .005, (0, 47 * (-1) ** i, 0)) for i in range(13)]
    box(X + 1.6, Y, H - .15, 1.1, .9, 1.4, M['conc'], .04); cyl(X - 8.4, Y, H - 2.4, .035, 5.2, M['dark'], .003, v=8); box(X - 8.4, Y, H - 5.2, 2.6, .7, .3, M['org'], .03)
    for i in range(7): box(-5.6 + i * 1.88, -5.45, .75, 1.8, .1, 1.3, M['org' if i % 2 else 'white'], .03)
def apt():
    W, D, F, n = 11.4, 6.0, 2.05, 11; H = F * n; y = -D / 2; base(14.4, 9.6); box(0, 0, H / 2, W, D, H, M['apt'], .05); box(-W / 2 - .02, 0, H / 2, .1, D + .06, H, M['apt2'], .02); box(W / 2 - .7, y - .06, H / 2, 1.42, .2, H, M['apt2'], .02); box(W / 2 + .02, 0, H - 2.6, .1, D + .06, 5.2, M['apt2'], .02)
    for f in range(n):
        z = f * F + 1.05
        for i, x in enumerate((-4.0, -.95, 2.1)):
            if not f and i == 1: continue
            box(x, y - .06, z + .1, 2.7, .14, 1.5, M['frame'], .02); lit = (f * 5 + i * 3) % 7 in (0, 3); box(x, y - .1, z + .14, 2.5, .12, 1.3, M['winw' if lit else 'wdark'], .01); [box(x + q, y - .15, z + .14, .06, .08, 1.3, M['frame'], .005) for q in (-.42, .42)]; box(x, y - .3, z - .5, 2.8, .5, .42, M['apt'], .03)
        [window(yy, z + .1, .9, 1.0, W / 2, lit=(f + (yy > 0) * 2) % 5 == 1, s=1, axis='y') for yy in (-1.4, 1.4) if f < n - 2]
    box(-.95, y - .5, .95, 2.2, 1.0, 1.9, M['dgray'], .04); box(-.95, y - 1.03, .85, 1.6, .06, 1.5, M['winw'], .01); box(0, 0, H + .25, W + .2, D + .2, .5, M['stone2'], .05); box(-1, .6, H + 1.3, 3.4, 2.6, 1.8, M['apt'], .05); text('101', W / 2 + .1, 0, H - 2.4, 2.1, M['white'], (90, 0, 90), 0, .02)
    [place(t, x, -4.1, 0, 0, .55) for t in (tree(4.2, 3),) for x in (-6, -3.6, 1.6, 4.2, 6.2)]
def fire():      # 3층 왼쪽 창의 불
    for i, (x, h, k) in enumerate(((-3.75, .8, 'f1'), (-3.3, 1.35, 'f1'), (-2.75, 1.6, 'f1'), (-2.25, 1.0, 'f1'), (-3.45, .75, 'f2'), (-2.9, 1.05, 'f2'), (-2.45, .7, 'f2'))):
        y = -4.62 - .1 * (k == 'f2'); flame(x, y, 6.98, h, M[k])
def flame(x, y, z, h, m):
    o = ball(0, 0, 0, .34, m); bpy.context.view_layer.update()
    me = o.data; [setattr(v, 'co', Vector((v.co.x * (1 - .85 * max(0, (v.co.z + .34) / .68)) , v.co.y * .5, (v.co.z + .34) / .68 * h))) for v in me.vertices]; o.location = (x, y, z)
def radio():
    B = M['body']; poly([(-1.15, 0), (-1.22, 1.5), (-1.12, 4.7), (-.9, 5.15), (.95, 5.15), (1.14, 4.7), (1.22, 1.5), (1.15, 0)], 1.25, B, bev=.16)
    box(0, -.66, 2.55, 1.98, .14, 4.7, M['rubb'], .06); box(0, -.735, 4.18, 1.62, .06, .98, M['black'], .05); box(0, -.775, 4.18, 1.42, .03, .78, M['scr'], .02)
    text('현장 1', 0, -.80, 4.26, .34, M['ink'], FR, 0, .003); [box(-.55 + i * .13, -.80, 3.93, .08, .012, .05 + i * .035, M['ink'], .001) for i in range(4)]; box(.48, -.80, 3.94, .28, .012, .12, M['ink'], .002)
    for i in range(9): box(0, -.745, 3.34 - i * .115, 1.42, .05, .052, M['key'], .012)
    box(0, -.75, 2.06, .62, .08, .3, M['key'], .05); [box(s * .6, -.75, 2.06, .4, .08, .26, M['key'], .04) for s in (-1, 1)]
    for r_ in range(4):
        for c_ in range(3): box(-.6 + c_ * .6, -.755, 1.66 - r_ * .36, .46, .09, .25, M['key'], .05); text('123456789*0#'[r_ * 3 + c_], -.6 + c_ * .6, -.812, 1.66 - r_ * .36, .17, M['white'], FR, 0, .003)
    box(-1.25, 0, 3.5, .16, .56, 1.25, M['org'], .06); box(-1.24, 0, 2.5, .13, .5, .5, M['rubb'], .05)      # 송신 단추
    cyl(-.62, 0, 5.3, .34, .4, M['rubb'], .05); cyl(-.62, 0, 7.2, .17, 3.7, M['rubb'], .05); [cyl(-.62, 0, 5.75 + i * .2, .2, .07, M['rubb'], .02) for i in range(9)]; ball(-.62, 0, 9.05, .2, M['rubb'])
    cyl(.2, 0, 5.36, .25, .5, M['body2'], .04); [box(.2 + .25 * math.cos(a), .25 * math.sin(a), 5.36, .05, .05, .44, M['key'], .01) for a in [k * math.pi / 5 for k in range(10)]]; cyl(.82, 0, 5.3, .2, .36, M['org'], .04); cyl(.55, -.42, 5.17, .07, .08, M['led'], .01)
def pic(path, x, y, z, w, h, k=1.0):      # 그림을 붙인 화면
    m = bpy.data.materials.new('pic'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(path); t.links.new(i.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = k; b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z), rotation=(R(90), 0, 0)); o = bpy.context.object; o.scale = (w, h, 1); o.data.materials.append(m); return o
def laptop():
    box(0, -.4, .14, 6.4, 4.4, .28, M['steel'], .1); box(0, -.05, .3, 5.7, 2.2, .04, M['body2'], .02); box(0, -1.85, .3, 2.0, .95, .03, M['steel'], .02)
    for r_ in range(4): [box(-2.55 + c_ * .425 + r_ * .02, .75 - r_ * .5, .34, .35, .38, .07, M['body'], .03) for c_ in range(13)]
    box(0, 1.95, 2.35, 6.4, .2, 4.3, M['steel'], .1); box(0, 1.83, 2.4, 6.05, .04, 3.85, M['black'], .03); box(0, 1.79, 2.45, 5.75, .03, 3.5, M['navy'], .01)
    cyl(0, 1.74, 2.65, .95, .05, M['orgL'], .01, (90, 0, 0), 48); setattr(poly([(-.3, 2.13), (-.3, 3.17), (.6, 2.65)], .05, M['signw'], bev=.01), 'location', (0, 1.68, 0)); box(0, 1.74, 1.05, 5.1, .03, .12, M['key'], .01); box(-1.4, 1.72, 1.05, 2.3, .03, .13, M['orgL'], .01)
    box(4.35, -.9, .3, 1.5, 2.1, .5, M['org'], .05, (0, 0, -14)); box(4.35, -.9, .62, 1.4, 2.0, .12, M['white'], .02, (0, 0, -14)); box(4.38, -.85, .8, 1.5, 2.1, .24, M['navy'], .04, (0, 0, -9))
def room():
    box(0, 0, -.15, 11, 9, .3, M['body2'], .1); box(0, 4.4, 2.6, 11, .25, 5.4, M['apt'], .05); box(-5.4, 0, 2.6, .25, 9, 5.4, M['stone2'], .05); box(.3, 4.2, 3.1, 6.6, .12, 3.1, M['frame'], .03); box(.3, 4.12, 3.1, 6.3, .06, 2.8, M['navy'], .01)
    text('집합교육', .3, 4.05, 3.35, 1.05, M['signw'], FR, 0, .01); box(.3, 4.06, 2.45, 2.4, .03, .1, M['orgL'], .01); box(-3.9, 2.9, .75, 1.2, .9, 1.5, M['door'], .05); box(-3.9, 2.9, 1.55, 1.4, 1.05, .1, M['stone2'], .03)
    for yy in (1.1, -1.1, -3.3):
        for x in (-2.7, .6, 3.9):
            box(x, yy, 1.05, 2.3, 1.0, .1, M['white'], .03); [box(x + a * 1.02, yy, .52, .08, .85, 1.0, M['dgray'], .01) for a in (-1, 1)]; box(x - .4, yy + .05, 1.13, .6, .45, .05, M['signw' if 0 else 'cream'], .01); box(x + .45, yy, 1.14, .42, .55, .07, M['org'], .01)
            box(x, yy - 1.0, .62, .95, .85, .1, M['navy'], .04); box(x, yy - 1.4, 1.2, .95, .1, .9, M['navy'], .04); [box(x + a * .38, yy - 1.0 + b * .34, .3, .07, .07, .6, M['steel'], .01) for a in (-1, 1) for b in (-1, 1)]
def sim():
    box(0, 0, -.15, 11, 8, .3, M['body2'], .1); box(0, 3.9, 3.0, 11, .25, 6.2, M['navy'], .05); box(-5.4, 0, 3.0, .25, 8, 6.2, M['navy'], .05); box(.4, 3.7, 3.35, 8.7, .16, 4.75, M['black'], .05); pic(MEDIA + 'firstin-g-entry-n-i-c9.jpg', .4, 3.6, 3.35, 8.4, 4.45, 1.15)
    box(2.6, .4, 1.5, 4.0, 1.7, .14, M['white'], .05); [cyl(2.6 + a * 1.8, .4 + b * .65, .75, .06, 1.5, M['steel'], .01, v=12) for a in (-1, 1) for b in (-1, 1)]
    box(1.9, .4, 1.6, 1.3, .95, .05, M['cream'], .01); box(3.6, .55, 1.95, .34, .24, .75, M['body'], .05); cyl(3.52, .55, 2.6, .035, .6, M['rubb'], .01, v=10); box(3.6, .42, 2.1, .22, .03, .16, M['scr'], .005); box(-4.6, 2.9, 1.3, 1.0, 1.1, 2.6, M['body'], .05); [box(-4.6, 2.33, .5 + i * .42, .8, .04, .28, M['key'], .02) for i in range(5)]; [box(-4.3, 2.3, .5 + i * .42, .1, .03, .08, M['led'], .005) for i in range(5)]
{'laptop': laptop, 'room': room, 'sim': sim, 'sing': sing, 'gosi': gosi, 'site': site, 'villa': lambda: (base(14.4, 12.6), place(villa()), fire()), 'apt': apt, 'radio': radio}[KIND]()
R_ = KIND in ('radio', 'laptop'); CZ, SC, WP, HP = {'sing': (4.9, 17.5, 640, 640), 'gosi': (7.2, 20.5, 640, 640), 'site': (9.4, 27.5, 640, 640), 'villa': (6.3, 21.5, 640, 640), 'apt': (11.9, 29.5, 640, 640), 'radio': (4.55, 10.0, 520, 960), 'laptop': (1.9, 9.8, 760, 600), 'room': (1.7, 15.2, 760, 600), 'sim': (2.2, 14.6, 760, 600)}[KIND]
sc = bpy.context.scene; cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; az, el = (R(-26), R(12 if KIND == 'radio' else 24)) if R_ else (R(-32), R(27))
v = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), -math.sin(el))); cam.location = Vector((0, 0, CZ)) - v * 60; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); cam.data.ortho_scale = SC; sc.render.resolution_x, sc.render.resolution_y = WP, HP; sc.render.resolution_percentage = 100
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.66, .70, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8 if R_ else .62
for d, en, c in (((-.55, .7, -.9), 2.6, (1, .94, .88)), ((.95, .5, -.35), 1.6 if R_ else .7, (.72, .80, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .2; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = OUTF; bpy.ops.render.render(write_still=True); print('OK', KIND)
