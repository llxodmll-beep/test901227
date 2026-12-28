"""17쪽 7점 지표의 작은 입체 그림(2026-12-28 사용자 요청): hyd = 물 찬 수관이 물린 소화전(차 옆모습은 firstin-s-side-tank-a 를 cut/r66_indic.py 가 얹는다) · term = 차량 단말기(출동 지도) · radio = 무전기. 재질 · 모형은 parts.py 를 함께 쓴다.
쓰는 법: <bpy 파이썬> indic3d.py <이름> <나올 PNG> [표본 수]"""
import sys, os
KIND, OUTF = sys.argv[1:3]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 48; sys.argv = [sys.argv[0], '/tmp']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts.py'), encoding='utf8').read())
reset(); mats()
for k, v in dict(body=('2C3038', .42, 0, .35), body2=('3B414B', .6), rubb=('1B1E22', .75), key=('5A606B', .55), scr=('A9D8EE', .3, 0, 0, 1.1), hose=('EFE8DA', .7), brass=('C9A24B', .35, .8), land=('D3DAE0', .8, 0, 0, .12), roadw=('FFFFFF', .7, 0, 0, .25), route=('FF5A0A', .4, 0, 0, .8), blk=('A9B6C3', .8), parkg=('86BE74', .8), pin=('E2231C', .3, 0, 0, .25), sgO=('F06414', .4), sgB=('2E74C8', .4), pw=('F3F5F8', .28), pb=('1F56B0', .35), py=('F5C518', .4), glass_=('22303F', .12), lred=('F0201C', .3, 0, 0, .7), lblu=('1E5BFF', .3, 0, 0, .7)).items(): M[k] = mat('i_' + k, *v)
def tube(pts, r, m):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_endpoint_u = True; s.order_u = 4; c.resolution_u = 24; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
def do_hyd():
    x0, y0 = 0., -1.49
    hx, hy = x0 - 3.1, y0 + .5; K = 1.95      # 소화전은 작은 화면에서도 읽히게 조금 크게
    cyl(hx, hy, .07 * K, .27 * K, .12 * K, M['hydr'], .03, v=28); cyl(hx, hy, .42 * K, .17 * K, .72 * K, M['hydr'], .03, v=28); cyl(hx, hy, .8 * K, .215 * K, .08 * K, M['hydr'], .02, v=28); ball(hx, hy, .84 * K, .18 * K, M['hydr']); cyl(hx, hy, 1.06 * K, .05 * K, .1 * K, M['hydr'], .01, v=6)
    cyl(hx + .24 * K, hy, .6 * K, .1 * K, .2 * K, M['hydr'], .02, (0, 90, 0), 20); cyl(hx, hy - .2 * K, .6 * K, .085 * K, .16 * K, M['brass'], .02, (90, 0, 0), 20); cyl(hx + .37 * K, hy, .6 * K, .12 * K, .1 * K, M['brass'], .02, (0, 90, 0), 20)
    z = .6 * K; a = (hx + .42 * K, hy, z); tube([a, (a[0] + .5, hy, z), (a[0] + .75, hy - .1, .5), (a[0] + .85, hy - .3, .14), (a[0] + 1.35, hy - .3, .14), (a[0] + 1.6, hy, .3), (x0 - .75, hy, 1.0), (x0 - .35, hy, 1.02), (x0 + .1, hy, 1.02)], .15, M['hose']); cyl(x0 - .1, hy, 1.02, .21, .28, M['brass'], .02, (0, 90, 0), 24)
def do_term():
    box(0, 0, 0, 7.4, .7, 4.7, M['body'], .3); [box(a * 3.55, 0, 0, .5, .95, 3.5, M['rubb'], .15) for a in (-1, 1)]; y = -.36; box(0, y, .1, 6.5, .06, 3.9, M['rubb'], .04); y -= .04; box(0, y, .1, 6.25, .04, 3.65, M['land'], .01)
    B = lambda x, z, w, h, m, d=.03: box(x, y - d, z + .1, w, .03, h, M[m], .004)
    for x, z, w, h, m in ((-2.35, 1.15, 1.2, .95, 'blk'), (-.55, 1.15, 1.5, .95, 'parkg'), (1.9, 1.2, 2.2, .85, 'blk'), (-2.35, -1.25, 1.2, .8, 'blk'), (-.55, -1.2, 1.5, .85, 'blk'), (1.9, -.95, 2.2, 1.3, 'parkg')): B(x, z, w, h, m)
    B(0, .2, 6.2, .42, 'roadw', .025); B(-1.52, 0, .34, 3.6, 'roadw', .025); B(.5, 0, .36, 3.6, 'roadw', .025)
    B(-1.52, -.76, .28, 2.18, 'route', .06); B(.24, .2, 3.8, .28, 'route', .06); ball(-1.52, y - .12, -1.75, .27, M['frame'])
    ball(2.0, y - .32, 1.55, .72, M['pin']); o = bpy.ops.mesh.primitive_cone_add(radius1=.66, radius2=.02, depth=1.35, location=(2.0, y - .32, .75), rotation=(R(180), 0, 0), vertices=40); bpy.context.object.data.materials.append(M['pin']); ball(2.0, y - .86, 1.55, .3, M['frame'])
def one(x, z, rot, s, flip=1):
    e = bpy.data.objects.new('e', None); bpy.context.scene.collection.objects.link(e); old = set(bpy.data.objects); B = M['body']
    poly([(-1.15, 0), (-1.22, 1.5), (-1.12, 4.7), (-.9, 5.15), (.95, 5.15), (1.14, 4.7), (1.22, 1.5), (1.15, 0)], 1.25, B, bev=.16); box(0, -.66, 2.55, 1.98, .14, 4.7, M['rubb'], .06); box(0, -.735, 4.1, 1.7, .06, 1.15, M['black'], .05); box(0, -.775, 4.1, 1.5, .03, .95, M['scr'], .02)
    [box(0, -.76, 3.2 - i * .19, 1.25, .05, .09, M['key'], .02) for i in range(4)]; [box(-.55 + c * .55, -.76, 2.15 - r_ * .5, .42, .1, .34, M['key'], .06) for r_ in range(4) for c in range(3)]; box(-1.25 * flip, 0, 3.4, .16, .56, 1.3, M['org'], .06)
    ax = -.62 * flip; cyl(ax, 0, 5.3, .36, .45, M['rubb'], .05); cyl(ax, 0, 6.6, .21, 2.6, M['rubb'], .06); ball(ax, 0, 7.9, .24, M['rubb']); cyl(-ax * .4, 0, 5.4, .28, .55, M['key'], .04); cyl(-ax * 1.3, 0, 5.35, .23, .45, M['org'], .04)
    for o in set(bpy.data.objects) - old: o.parent = e
    e.scale = (s,) * 3; e.location = (x, 0, z); e.rotation_euler = (0, R(rot), 0)
def do_sign():      # 전략 갈림길: 공격(주황) · 방어(파랑) 두 방향 표지
    cyl(0, 0, 2.6, .17, 5.2, M['steel'], .02, v=32); ball(0, 0, 5.28, .27, M['steel']); cyl(0, 0, .1, .85, .2, M['body'], .05, v=40)
    for z, f, m in ((4.15, 1, 'sgO'), (2.65, -1, 'sgB')):
        o = poly([(-1.5 * f, -.55), (1.35 * f, -.55), (2.15 * f, 0), (1.35 * f, .55), (-1.5 * f, .55)][::f], .3, M[m], bev=.07); o.location = (.1 * f, -.3, z)
        o = poly([(-.95 * f, -.13), (.45 * f, -.13), (.45 * f, -.34), (1.15 * f, 0), (.45 * f, .34), (.45 * f, .13), (-.95 * f, .13)][::f], .08, M['frame'], bev=.01); o.location = (.1 * f, -.5, z)
def do_police():      # 유관기관 = 순찰차 옆모습(앞이 오른쪽)
    W_ = 1.0; B = lambda pts, d, m, bev, y=0: setattr(poly(pts, d, M[m], bev=bev), 'location', (0, y, 0))
    B([(-2.36, .42), (-2.42, .78), (-2.36, 1.08), (-1.55, 1.16), (.95, 1.12), (2.05, .98), (2.38, .8), (2.42, .42)], 1.8, 'pw', .09)      # 차체
    B([(-1.86, 1.1), (-1.28, 1.62), (-.6, 1.76), (.28, 1.74), (1.22, 1.08)], 1.5, 'pw', .09); B([(-1.58, 1.14), (-1.16, 1.54), (-.5, 1.64), (-.42, 1.64), (-.42, 1.14)], 1.58, 'glass_', .03); B([(-.32, 1.14), (-.32, 1.64), (.2, 1.62), (.92, 1.12)], 1.58, 'glass_', .03)
    B([(-2.38, .66), (-2.38, .92), (.55, .92), (1.0, .66)], 1.84, 'pb', .01); B([(.68, .92), (1.15, .66), (2.36, .66), (2.3, .84), (1.6, .92)], 1.84, 'py', .01)
    for x in (-1.42, 1.5):
        cyl(x, -.62, .42, .5, .62, M['rubb'], .02, (90, 0, 0), 40); cyl(x, -.72, .4, .4, .5, M['rubb'], .06, (90, 0, 0), 40); cyl(x, -.95, .4, .25, .08, M['steel'], .02, (90, 0, 0), 32); [box(x + .15 * math.cos(a), -1.0, .4 + .15 * math.sin(a), .07, .03, .07, M['body'], .01) for a in [k * math.pi * .4 for k in range(5)]]
    box(-.3, 0, 1.84, .3, 1.3, .1, M['body'], .03); box(-.3, -.38, 1.95, .34, .62, .16, M['lred'], .06); box(-.3, .38, 1.95, .34, .62, .16, M['lblu'], .06); box(0.02, -.4, 1.93, .3, .5, .13, M['lblu'], .05)
    box(2.3, -.62, .82, .2, .42, .16, M['frame'], .04); box(-2.33, -.66, .92, .16, .34, .16, M['lred'], .03); [box(x, -.93, .72, .02, .02, .72, M['body2'], .004) for x in (-1.0, -.37, .86)]; [box(x, -.94, 1.02, .2, .05, .05, M['body2'], .015) for x in (-.62, .12)]; box(.98, -.98, 1.2, .16, .26, .16, M['pw'], .05)
    text('경찰', -.32, -.96, .78, .33, M['frame'], (90, 0, 0), 0, .006)
def do_radio(): one(0, 0, 9, 1)
{'hyd': do_hyd, 'term': do_term, 'radio': do_radio, 'sign': do_sign, 'police': do_police}[KIND]()
C, SC, WP, HP, (AZ, EL) = {'hyd': ((-1.6, -1, 1.2), 4.6, 640, 420, (-8, 9)), 'term': ((0, 0, .1), 8.8, 760, 560, (-18, 12)), 'sign': ((0, 0, 2.7), 6.4, 640, 660, (-14, 8)), 'police': ((0, 0, 1.03), 5.3, 900, 420, (-8, 7)), 'radio': ((.55, 0, 3.95), 9.0, 520, 900, (-20, 8))}[KIND]
sc = bpy.context.scene; cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; az, el = R(AZ), R(EL)
v = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), -math.sin(el))); cam.location = Vector(C) - v * 60; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); cam.data.clip_end = 200; cam.data.ortho_scale = SC; sc.render.resolution_x, sc.render.resolution_y = WP, HP; sc.render.resolution_percentage = 100
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.74, .76, .86, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
for d, en, c in (((.45, .8, -.9), 2.5, (1, .95, .9)), ((-.9, .5, -.35), 1.1, (.78, .84, 1.))): l = bpy.data.lights.new('s', 'SUN'); l.energy = en; l.color = c; l.angle = .2; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = OUTF; bpy.ops.render.render(write_still=True); print('OK', KIND)
