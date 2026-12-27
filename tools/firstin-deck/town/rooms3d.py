"""빌라 단면 속 네 집(2026-12-26 사용자 요청 "세대별 가정내 스타일이 있게 · 화재가 어떤 물건에 발생했는지 발화점도"): 층마다 다른 가정을 입체로 지어 단면 그림 각도로 뽑는다.
1층 주방 · 식탁 / 2층 아이 방 / 3층 거실(소파 옆 전기히터 = 발화점, 가상 설정) / 4층 1인 가구 침실.
쓰는 법: python rooms3d.py <나올 폴더> <층 1~4> [표본 수]  → room<층>.png + room<층>.json(앞 네 모서리 px). 붙이기는 cut/r26_rooms.py."""
import bpy, sys, math, json, random, os
from mathutils import Vector
OUT, FL, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 64
W, D, H, PX, K = 7.25, 3.0, 2.5, 90, 2; TH = math.radians(18); SP = {4: .137, 3: .206, 2: .277, 1: .257}[FL]; P = math.asin(SP)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; C = {}
def mat(h, r=.65, e=0, metal=0):
    k = (h, r, e, metal)
    if k in C: return C[k]
    m = bpy.data.materials.new(h); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (0, 2, 4)] + [1]
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = metal
    if e: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = e
    C[k] = m; return m
def fin(o, m, bv, rot):
    o.data.materials.append(m); o.rotation_euler = [math.radians(a) for a in rot]
    if bv: q = o.modifiers.new('b', 'BEVEL'); q.width = bv; q.segments = 3; q.limit_method = 'ANGLE'
    for p in o.data.polygons: p.use_smooth = bool(bv)
    return o
def box(x, y, z, w, d, h, m, bv=.012, rot=(0, 0, 0), **k):
    """x · y = 가운데, z = 바닥"""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2)); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(location=False, rotation=False); return fin(o, mat(m, **k), min(bv, w / 3, d / 3, h / 3), rot)
def cyl(x, y, z, ra, h, m, bv=.006, rot=(0, 0, 0), r2=None, **k):
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=ra, radius2=ra if r2 is None else r2, depth=h, location=(x, y, z + h / 2)); return fin(bpy.context.object, mat(m, **k), min(bv, ra / 3, h / 3), rot)
def ball(x, y, z, ra, m, s=(1, 1, 1), **k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=ra, location=(x, y, z)); o = bpy.context.object; o.scale = s; o.data.materials.append(mat(m, **k)); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
def frame(x, z, w, h, col, inner=()):
    box(x, D - .03, z, w, .04, h, '6B4A32'); box(x, D - .055, z + .04, w - .08, .02, h - .08, 'F3EFE6', 0)
    for dx, dz, ww, hh, c in inner or ((0, .1, .5, .35, col),): box(x + dx * w * .4, D - .068, z + .06 + dz * h, w * ww, .01, h * hh, c, 0)
def lamp(x): box(x, 1.3, H - .07, 1.0, .5, .06, 'FFF3DA', .02, e=3.2)
def plant(x, y, s=1):
    cyl(x, y, 0, .13 * s, .28 * s, 'E9E2D4', r2=.17 * s); random.seed(int(x * 10))
    for i in range(16): a = i * 2.4; h = .45 + random.random() * .55; ball(x + math.cos(a) * .17 * s * (1.3 - h * .6), y + math.sin(a) * .14 * s, (.25 + h * .75) * s, .11 * s, ('4E8B4A', '3F7A44', '6AA557')[i % 3], (.75, .35, 1.25))
def window(x, z, w, h, cur):
    box(x, D - .03, z, w, .05, h, 'F6F4EE'); box(x, D - .055, z + .06, w - .12, .02, h - .12, '39456F', 0, r=.2); box(x, D - .07, z + .05, .04, .03, h - .1, 'F6F4EE')
    cyl(x - w / 2 - .22, D - .12, z + h + .06, .018, w + .44, '8A6A4A', rot=(0, 90, 0)).location = (x, D - .12, z + h + .07)
    for s in (-1, 1):
        for i in range(5): cyl(x + s * (w / 2 - .02 + .05 * i - .06), D - .12, z - .25, .04, h + .3, cur, r=.9)
def chair(x, y, m, back=1, rot=0):
    for a in (-.17, .17):
        for b in (-.17, .17): cyl(x + a, y + b, 0, .02, .44, 'B98D5E')
    box(x, y, .43, .42, .42, .06, m, .025); box(x, y + .19 * back, .5, .40, .05, .46, m, .025)
def shelf(x, w, h, z=0, rows=4, d=.32, col='A9794C', seed=1):
    y = D - d / 2; random.seed(seed); box(x, D - .02, z, w, .03, h, col); [box(x + s * (w / 2 - .02), y, z, .04, d, h, col) for s in (-1, 1)]; g = h / rows
    for i in range(rows + 1): box(x, y, z + min(i * g, h - .04), w, d, .04, col)
    pal = ('C8452C', '2F6F9F', 'E6B84A', '4E8B6A', '7A5AA0', 'EDE6D8', '34495E')
    for i in range(rows):
        q = x - w / 2 + .07
        while q < x + w / 2 - .12:
            if random.random() < .14: q += .12; continue
            t = .035 + random.random() * .035; hh = g * (.55 + random.random() * .28); box(q + t / 2, y - .02, z + i * g + .04, t, .2, hh, pal[random.randrange(7)], .004); q += t + .004
def bed(x, y, w, l, blanket, frame_='B98D5E', z=0):
    box(x, y, z + .1, l, w, .2, frame_, .02); box(x, y, z + .3, l - .06, w - .06, .2, 'F4F1EA', .06); box(x + l * .16, y, z + .4, l * .66, w + .01, .13, blanket, .05); box(x - l / 2 + .28, y, z + .49, .36, w * .7, .12, 'FFFFFF', .05); box(x - l / 2, y, z, .06, w + .02, .85, frame_, .02)
# 방: 바닥 · 벽 · 복도 쪽 칸막이(앞쪽은 열린 현관)
WALL = {1: 'E9DDC2', 2: 'CFE3DE', 3: 'E3D2BC', 4: 'C9D2E0'}[FL]; FLOOR = {1: 'D8CDB8', 2: 'D9B98C', 3: 'B58557', 4: 'A97B52'}[FL]
box(W / 2, D / 2, -.06, W, D, .06, FLOOR, 0); box(W / 2, D + .03, 0, W, .06, H + 1.1, WALL, 0, r=.9)      # 천장은 두지 않고 벽을 높여 그림 쪽 천장선에서 자른다
[box(W / 2, y, .001, W, .008, .002, '6E4E32', 0) for y in [i * .25 for i in range(1, 12)]] if FL > 1 else [box(x, D / 2, .001, .012, D, .002, 'A89C86', 0) for x in [i * .5 for i in range(1, 15)]] + [box(W / 2, y, .001, W, .012, .002, 'A89C86', 0) for y in (.5, 1, 1.5, 2, 2.5)]
box(W / 2, D - .02, 0, W, .03, .12, 'F4EFE4' if FL != 3 else '8A6445', .004)
box(W - .05, (1.25 + D) / 2, 0, .1, D - 1.25, H + 1.1, WALL, 0, r=.9); box(W - .05, .625, 2.08, .1, 1.25, H - .98, WALL, 0, r=.9); [box(W - .05, y, 0, .13, .07, 2.1, '6B4A32', .008) for y in (.04, 1.23)]; box(W - .05, .63, 2.06, .13, 1.25, .07, '6B4A32', .008)
box(W - .56, 1.27, .02, .92, .05, 2.02, '55606E', .012); cyl(W - .93, 1.21, 1.0, .025, .12, 'D9DDE2', metal=1, r=.3)      # 안쪽으로 열린 현관문
if FL == 1:
    for i in range(5): box(.5 + i * .62, D - .3, 0, .6, .58, .82, '7FA08C'); box(.5 + i * .62, D - .605, .3, .16, .02, .025, 'D9DDE2', 0, metal=1, r=.3)
    box(1.74, D - .3, .82, 3.14, .62, .05, 'F6F3EC', .01); box(1.74, D - .02, .87, 3.1, .02, .55, 'FFFFFF', 0, r=.25); [box(.3 + i * .3, D - .035, .87, .01, .005, .55, 'CFC8B8', 0) for i in range(11)]
    for i in range(4): box(.55 + i * .7, D - .18, 1.5, .68, .34, .62, 'EFE8D8'); box(.55 + i * .7 + .25, D - .36, 1.55, .02, .02, .14, 'B98D5E', 0)
    box(1.1, D - .3, .86, .6, .4, .03, 'B9C0C8', metal=1, r=.3); cyl(1.1, D - .12, .88, .018, .26, 'D9DDE2', metal=1, r=.2); box(2.5, D - .3, .87, .56, .44, .03, '22262C', r=.2); cyl(2.37, D - .3, .9, .12, .15, 'C8452C'); cyl(2.65, D - .32, .9, .1, .1, 'D9DDE2', metal=1, r=.3)
    box(3.72, D - .36, 0, .74, .68, 1.82, 'E8ECEF', .03, r=.35); box(3.72, D - .705, 1.12, .74, .01, .015, '9AA3AC', 0); [box(3.45, D - .72, z, .03, .03, .4, '9AA3AC') for z in (.6, 1.22)]; [box(3.75 + a, D - .708, 1.35 + b, .1, .005, .1, c, 0) for a, b, c in ((0, 0, 'E6B84A'), (.16, .12, 'C8452C'), (-.02, .2, '4E8B6A'))]
    box(5.05, 1.75, .7, 1.35, .8, .05, 'C49A68', .02); [cyl(5.05 + a, 1.75 + b, 0, .03, .7, 'A9794C') for a in (-.58, .58) for b in (-.3, .3)]; chair(4.72, 2.3, 'D98B4A'); chair(5.38, 2.3, 'D98B4A')
    cyl(4.75, 1.7, .75, .13, .02, 'FFFFFF', r=.3); cyl(5.3, 1.7, .75, .13, .02, 'FFFFFF', r=.3); cyl(5.03, 1.85, .75, .1, .13, 'C8452C', r2=.15); [ball(5.0 + a, 1.85 + b, .9, .05, c) for a, b, c in ((0, 0, 'E6B84A'), (.07, .03, 'E07B2E'), (.03, -.05, 'C8452C'))]
    frame(4.7, 1.45, .55, .5, 'E6B84A'); frame(5.45, 1.5, .5, .42, '4E8B6A'); plant(6.35, 2.55, 1.15)
if FL == 2:
    bed(1.25, 2.4, .95, 1.95, 'F2C14E', 'FFFFFF'); box(1.7, 2.4, .535, .5, .96, .012, 'E8743B', 0); [ball(.62 + a, 2.2, .72, r, 'B98456') for a, r in ((0, .12),)]; ball(.62, 2.17, .88, .09, 'B98456'); [ball(.62 + s * .07, 2.17, .96, .035, 'B98456') for s in (-1, 1)]
    window(1.35, 1.05, 1.1, .95, 'F6A9A0'); shelf(3.15, 1.1, 1.25, rows=3, col='F4EFE4', seed=4); [box(2.75 + i * .27, D - .2, 1.27, .2, .2, .2, c, .02) for i, c in enumerate(('E8743B', '3F9BC9', '6AA557', 'F2C14E'))]
    box(4.55, D - .3, .5, 1.05, .55, .05, 'E9D2A8', .015); [box(4.55 + s * .48, D - .3, 0, .05, .5, .5, 'E9D2A8') for s in (-1, 1)]; chair(4.55, 2.15, '3F9BC9', back=-1); cyl(4.9, D - .2, .55, .06, .02, 'E8743B'); cyl(4.9, D - .2, .55, .012, .34, 'E8743B'); cyl(4.86, D - .24, .84, .11, .13, 'E8743B', r2=.05); box(4.4, D - .32, .56, .3, .2, .02, 'FFFFFF', 0)
    frame(3.15, 1.62, .8, .5, '3F9BC9', ((-.5, .15, .28, .4, 'E8743B'), (.1, .2, .24, .5, 'F2C14E'), (.7, .1, .25, .35, '6AA557'))); frame(4.55, 1.3, .7, .62, 'F2C14E', ((0, .12, .8, .3, '6AA557'), (0, .42, .8, .36, '9AD0EC'), (.6, .5, .14, .2, 'F2C14E')))
    cyl(3.6, 1.35, .003, .85, .02, 'F6E3B8', r=.95); cyl(3.6, 1.35, .02, .6, .01, 'F2A27A', r=.95); cyl(3.6, 1.35, .028, .34, .01, 'F6E3B8', r=.95)
    [box(3.35 + a, 1.45 + b, .04 + z, .15, .15, .15, c, .015, (0, 0, q)) for a, b, z, c, q in ((0, 0, 0, 'E8743B', 10), (.18, .02, 0, '3F9BC9', -8), (.09, 0, .15, 'F2C14E', 20), (.55, -.1, 0, '6AA557', 30))]; ball(4.25, 1.35, .17, .16, 'C8452C')
    box(5.85, D - .28, 0, 1.0, .52, 1.75, 'F4EFE4', .02); box(5.85, D - .545, .05, .012, .01, 1.65, 'B9B2A2', 0); [cyl(5.85 + s * .07, D - .57, .8, .02, .1, 'E8743B') for s in (-1, 1)]; [ball(6.5, 2.4, .9 + i * .001, .001, 'FFFFFF') for i in range(1)]
if FL == 3:
    HX = .95      # 발화점: 전기히터(앞쪽) — 불은 여기서 소파 · 커튼으로 옮겨 간다
    window(1.5, .95, 1.35, 1.1, '7C4A3A')
    box(2.35, 2.42, .12, 2.0, .85, .3, '5E7F8C', .06); box(2.35, 2.78, .3, 2.0, .24, .62, '5E7F8C', .08); [box(2.35 + s * .98, 2.42, .12, .22, .87, .52, '547382', .07) for s in (-1, 1)]; [box(2.35 + s * .42, 2.36, .4, .8, .7, .14, '6C8E9B', .06) for s in (-1, 1)]; box(1.8, 2.55, .53, .36, .16, .34, 'E6B84A', .07, (-14, 0, 8)); box(2.95, 2.55, .53, .36, .16, .34, 'C8452C', .07, (-14, 0, -10))
    box(HX, 1.95, .03, .46, .24, .66, '2B2F36', .04, r=.4); box(HX, 1.82, .12, .38, .02, .46, '15171B', .01); [cyl(HX, 1.80, z, .016, .34, 'FF6A1E', 0, (0, 90, 0), e=14).__setattr__('location', (HX, 1.80, z)) for z in (.2, .3, .4, .5)]; [box(HX - .17 + i * .068, 1.785, .13, .008, .008, .44, 'B9C0C8', 0, metal=1) for i in range(6)]
    box(HX - .5, 1.75, .0, .34, .09, .05, 'F4F1EA', .015); [box(HX - .6 + i * .1, 1.74, .05, .05, .05, .05, c, .008) for i, c in enumerate(('2B2F36', 'F4F1EA', '2B2F36'))]; cyl(HX - .3, 1.8, .01, .012, .36, '15171B', 0, (0, 90, 8)).location = (HX - .26, 1.82, .02)
    box(2.6, 1.42, .32, 1.1, .5, .05, 'A9794C', .02); [cyl(2.6 + a, 1.42 + b, 0, .025, .32, '6B4A32') for a in (-.48, .48) for b in (-.18, .18)]; box(2.4, 1.42, .37, .28, .2, .03, 'EDE6D8'); cyl(2.9, 1.45, .37, .04, .1, 'FFFFFF')
    box(2.5, 1.55, .002, 2.6, 1.2, .015, '9C5B4A', .005, r=.95); box(2.5, 1.55, .016, 2.3, .95, .004, 'D8B99A', 0, r=.95)
    box(4.75, D - .25, 0, 1.7, .45, .42, '6B4A32', .015); [box(4.2 + i * .55, D - .485, .06, .5, .012, .3, '7E5A3E', .004) for i in range(3)]; box(4.75, D - .22, .47, 1.35, .05, .78, '121418', .015, r=.2); box(4.75, D - .25, .42, .4, .2, .05, '2B2F36'); box(4.75, D - .247, .51, 1.27, .005, .7, '2E4E7A', 0, r=.15, e=.25)
    shelf(6.2, .9, 1.7, rows=5, col='8A6445', seed=9); plant(3.72, 2.62, 1.05); frame(3.72, 1.45, .55, .45, 'C8452C'); cyl(2.95, D - .03, 1.72, .17, .04, 'FFFFFF', rot=(90, 0, 0)).location = (2.95, D - .04, 1.85)
if FL == 4:
    window(1.25, 1.0, 1.15, 1.0, '5C6FA0'); bed(3.05, 2.4, 1.05, 2.1, '4C6AA0', '7E5A3E'); box(2.75, 2.4, .535, .34, 1.06, .012, 'E8ECF2', 0)
    box(1.72, 2.7, 0, .42, .42, .5, '7E5A3E', .015); cyl(1.72, 2.72, .5, .07, .02, 'D9DDE2'); cyl(1.72, 2.72, .5, .014, .3, 'D9DDE2'); cyl(1.72, 2.72, .76, .16, .2, 'FFE3AE', r2=.1, e=1.6)
    box(5.05, D - .32, .7, 1.4, .6, .05, 'C49A68', .015); [box(5.05 + s * .66, D - .32, 0, .05, .55, .7, '3A3F47') for s in (-1, 1)]; box(5.0, D - .2, .84, .72, .04, .42, '15171B', .012, r=.2); box(5.0, D - .224, .87, .66, .004, .35, '5E8FD0', 0, e=.5); box(5.0, D - .2, .75, .2, .16, .1, '3A3F47'); box(5.0, D - .46, .75, .48, .15, .02, 'E8ECEF', .006)
    cyl(5.05, 2.05, .02, .24, .04, '2B2F36'); cyl(5.05, 2.05, .05, .03, .4, '9AA3AC', metal=1); box(5.05, 2.05, .44, .46, .46, .08, '2B2F36', .035); box(5.05, 1.83, .55, .42, .06, .52, '2B2F36', .03)
    shelf(6.28, .8, 1.95, rows=6, col='7E5A3E', seed=12); frame(3.05, 1.35, .9, .55, '5C6FA0', ((-.4, .15, .4, .55, '5C6FA0'), (.5, .15, .32, .55, 'E6B84A'))); frame(4.3, 1.45, .42, .55, 'C8452C')
    box(3.3, 1.35, .002, 1.9, .9, .015, '6E7FA8', .005, r=.95)
# 보는 각도 · 빛
v = Vector((math.sin(TH) * math.cos(P), math.cos(TH) * math.cos(P), -math.sin(P))); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
T = Vector((W / 2, 0, H / 2)); cam.location = T - v * 30; cam.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); WP, HP = 700, 340; cam.data.ortho_scale = WP / PX; sc.render.resolution_x, sc.render.resolution_y = WP * K, HP * K
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, .90, .78, 1); bg.inputs[1].default_value = .55
def area(x, y, z, en, size, col=(1, .84, .62)): l = bpy.data.lights.new('a', 'AREA'); l.energy = en; l.color = col; l.size = size; o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.location = (x, y, z); return o
[area(x, 1.2, H - .1, 46, 1.2) for x in (1.6, 4.0, 6.0)]; o = area(W / 2, -5, 3.2, 170, 4, (1, .90, .8)); o.rotation_euler = (math.radians(68), 0, 0)
if FL == 3: area(.95, 1.5, .4, 16, .4, (1, .42, .12))
from bpy_extras.object_utils import world_to_camera_view as wv; bpy.context.view_layer.update()
q = lambda *p: (lambda u: [round(u.x * WP * K, 1), round((1 - u.y) * HP * K, 1)])(wv(sc, cam, Vector(p)))
J = dict(bl=q(0, 0, 0), br=q(W, 0, 0), tl=q(0, 0, H), tr=q(W, 0, H), back_l=q(0, D, 0), fire=q(.95, 1.8, .7)); json.dump(J, open('%s/room%d.json' % (OUT, FL), 'w'))
sc.render.engine = 'CYCLES'; sc.cycles.samples = N; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = '%s/room%d.png' % (OUT, FL); bpy.ops.render.render(write_still=True); print('DONE', J)
