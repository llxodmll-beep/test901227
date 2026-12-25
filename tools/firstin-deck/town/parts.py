"""실기평가표 해설 교안의 입체 동네(블렌더 bpy) — 조각: 펌프차 · 물탱크차 · 화재 빌라 · 주택 · 나무 · 전봇대 · 승용차.
모양 도구(box · cyl · ball · tor · poly)는 tools/hub-mini/make.py 의 앞부분을 그대로 쓴다. 단위 = m, 차는 -X 쪽이 앞, 집은 -Y 쪽이 앞."""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
exec(open(os.path.join(ROOT, 'tools/hub-mini/make.py'), encoding='utf8').read().split('\ndef deck()')[0])
import numpy as np
FONT = os.path.join(ROOT, '.claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf'); MEDIA = os.path.join(ROOT, 'taestep/media/')
M = {}
def mats():
    A = dict(org=('E4480F', .32, 0, .6), org2=('C93C0B', .4), yel=('F6C915', .45), lime=('C6E011', .35, 0, .5), shut=('C9CCD0', .38, .55), steel=('B9BDC2', .3, .8), dark=('1A1C20', .5), rub=('141517', .8), glass=('10161D', .08, 0, 1), hub=('9DA1A6', .3, .9), red=('D3121B', .3), white=('ECEAE6', .5), plate=('E8E8E2', .5),
             stone=('CFC4BC', .75), stone2=('BDB1A8', .8), brick=('9A6A52', .85), cream=('DDD3C4', .8), belt=('6C7284', .7), frame=('E6E2DC', .5), wdark=('22303F', .12, 0, 1), curt=('54789E', .7), roofg=('75767C', .9), tileg=('3C4454', .55), tiler=('A3492F', .6), door=('4A3227', .6), dgray=('3A3D44', .5),
             road=('4C4E58', .92), walk=('A9A5A6', .9), curb=('C2BEBC', .85), line=('E9E9E6', .7), wall=('BDB4AC', .85), grass=('4E7A30', .95), leaf=('5E9A2C', .7), leaf2=('76B238', .7), trunk=('6A4B33', .9), pole=('A7A5A2', .85), yellow=('F0BE1B', .6), ground=('8E8A90', .95), black=('17181A', .6), char=('0D0B0A', .95), car1=('DADCDF', .25, .3, .8), car2=('5E6F8C', .25, .5, .8), car3=('33373E', .25, .5, .8), hose=('E4DCC4', .8), hydr=('C9161C', .35, 0, .6), pink=('D59BC0', .8))
    for k, v in A.items(): M[k] = mat(k, *v)
    for k, c, e in (('win', 'FFB93A', 1.0), ('winw', 'FFD98A', .8), ('head', 'FFF3D6', 3), ('tail', 'FF1408', .8), ('lampA', 'FF1206', 1.6), ('lampB', 'FF1206', 1.6), ('route', 'FF6A10', 1.0), ('chev', 'FFF1DC', 1.15), ('street', 'FFD9A0', 3)): M[k] = mat(k, c, .3, 0, 0, e)
    for k, s, w in (('road', 60, .1), ('walk', 14, .1), ('wall', 9, .12), ('stone', 7, .1)):                       # 옅은 얼룩
        t = M[k].node_tree; b = t.nodes['Principled BSDF']; c = b.inputs['Base Color'].default_value[:]; g = t.nodes.new('ShaderNodeNewGeometry'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = s / 20; n.inputs['Detail'].default_value = 8; t.links.new(g.outputs['Position'], n.inputs['Vector'])
        r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7; r.color_ramp.elements[0].color = tuple(x * (1 - w * 1.6) for x in c[:3]) + (1,); r.color_ramp.elements[1].color = tuple(min(1, x * (1 + w * 1.4)) for x in c[:3]) + (1,); t.links.new(n.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Base Color'])
def text(s, x, y, z, size, m, rot, shear=.25, th=.015):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.size = size; c.extrude = th; c.shear = shear; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = [R(a) for a in rot]; c.materials.append(m); return o
def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target='MESH'); bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.name = name; me = o.data; me.name = name; bpy.data.objects.remove(o); return me
def place(me, x=0, y=0, z=0, rot=0, s=1, parent=None):
    o = bpy.data.objects.new(me.name, me); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler[2] = R(rot); o.scale = (s, s, s)
    if parent: o.parent = parent
    return o
def checker(x0, x1, y, z, h, rot=0, n=None, axis='x'):
    """노랑 · 주황 바둑 띠(두 줄). axis x = 옆면, y = 앞뒷면(그때 x0,x1 은 y 범위 · y 는 x 자리)"""
    o = []; n = n or max(2, round((x1 - x0) / (h * .75))); w = (x1 - x0) / n
    for i in range(n):
        for j in range(2):
            if (i + j) % 2: continue
            c = x0 + (i + .5) * w; q = z + (j - .5) * h / 2; o.append(box(c, y, q, w, .02, h / 2, M['yel'], .002) if axis == 'x' else box(y, c, q, .02, w, h / 2, M['yel'], .002))
    return o
def wheel(x, y, r=.48, w=.3, s=1):
    o = [cyl(x, y, r, r, w, M['rub'], .06, (90, 0, 0), 40), cyl(x, y + s * w * .42, r, r * .6, .1, M['hub'], .03, (90, 0, 0), 32), cyl(x, y + s * w * .56, r, r * .2, .1, M['steel'], .02, (90, 0, 0), 20)]
    for k in range(6): a = k * math.pi / 3; o.append(cyl(x + r * .38 * math.cos(a), y + s * w * .55, r + r * .38 * math.sin(a), .035, .06, M['dark'], .004, (90, 0, 0), 10))
    return o
def cab(L, x0, crew):
    """운전실: x0 = 앞면, L = 길이"""
    W = 2.3; o = [poly([(x0 + .02, .55), (x0, 1.45), (x0 + .28, 2.62), (x0 + .5, 2.78), (x0 + L, 2.78), (x0 + L, .55)], W, M['org'], bev=.1)]
    o += [poly([(x0 + .0, 1.5), (x0 + .235, 2.5), (x0 + .3, 2.5), (x0 + .08, 1.5)], W - .28, M['glass'], bev=.02, loc=(-.045, 0, 0)), box(x0 + .02, 0, 1.12, .1, W - .5, .3, M['dark'], .04), box(x0 - .02, 0, 1.12, .06, .3, .08, M['steel'], .02), box(x0 - .02, 0, .62, .3, W + .04, .34, M['org2'], .06), box(x0 - .18, 0, .62, .03, .5, .14, M['plate'], .01)]
    for s in (-1, 1):
        o += [box(x0 - .0, s * (W / 2 - .3), 1.0, .14, .42, .26, M['steel'], .05), box(x0 - .06, s * (W / 2 - .3), 1.0, .06, .32, .17, M['head'], .03), box(x0 - .17, s * (W / 2 - .28), .62, .03, .2, .1, M['yel'], .01)]
        n = 2 if crew else 1; dw = (L - .5) / n
        for i in range(n):
            c = x0 + .42 + dw * (i + .5); o += [box(c, s * W / 2, 2.05, dw - .22, .05, .74, M['glass'], .04), box(c - dw / 2 + .02, s * (W / 2 + .003), 1.6, .018, .012, 1.9, M['dark'], .002), box(c + dw * .3, s * (W / 2 + .02), 1.42, .2, .04, .06, M['dark'], .015)]
        o += checker(x0 + .1, x0 + L - .02, s * (W / 2 + .012), 1.22, .24)
        o += [cyl(x0 + .06, s * (W / 2 + .12), 2.34, .025, .42, M['dark'], .005, (90, 0, 0), 10), cyl(x0 + .1, s * (W / 2 + .12), 1.8, .025, .42, M['dark'], .005, (90, 0, 0), 10), box(x0 - .0, s * (W / 2 + .24), 2.05, .1, .2, .5, M['dark'], .04), box(x0 + .75, s * (W / 2 - .02), .98, 1.25, .1, .1, M['dark'], .04)]
    o += checker(-W / 2 + .1, W / 2 - .1, x0 - .012 + .02, 1.38, .2, axis='y')
    # 경광등
    o += [box(x0 + .85, 0, 2.86, .36, 1.75, .09, M['dark'], .03), box(x0 + .85, -.52, 2.99, .32, .66, .2, M['lampA'], .06), box(x0 + .85, .52, 2.99, .32, .66, .2, M['lampB'], .06), box(x0 + .85, 0, 2.99, .32, .3, .2, M['white'], .05)]
    return o
def rail(x0, x1, y, z, h=.28, n=6):
    o = [cyl((x0 + x1) / 2, y, z + h, .028, x1 - x0, M['steel'], .004, (0, 90, 0), 12)]; return o + [cyl(x0 + (x1 - x0) * i / n, y, z + h / 2, .022, h, M['steel'], .003, v=10) for i in range(n + 1)]
def ladder(x0, x1, y, z, w=.42):
    o = [box((x0 + x1) / 2, y + s * w / 2, z, x1 - x0, .06, .1, M['steel'], .015) for s in (-1, 1)]; n = int((x1 - x0) / .3); return o + [cyl(x0 + (i + .5) * (x1 - x0) / n, y, z, .02, w, M['steel'], .003, (90, 0, 0), 10) for i in range(n)]
def shutter(x0, x1, y, z0, z1, axis='x'):
    n = int((z1 - z0) / .075); o = [box((x0 + x1) / 2, y, (z0 + z1) / 2, x1 - x0, .03, z1 - z0, M['shut'], .01) if axis == 'x' else box(y, (x0 + x1) / 2, (z0 + z1) / 2, .03, x1 - x0, z1 - z0, M['shut'], .01)]
    for i in range(n):
        z = z0 + (i + .5) * (z1 - z0) / n; o.append(box((x0 + x1) / 2, y, z, x1 - x0 - .06, .05, .05, M['shut'], .02) if axis == 'x' else box(y, (x0 + x1) / 2, z, .05, x1 - x0 - .06, .05, M['shut'], .02))
    return o
def tailend(x, W, zt, top=True):
    o = shutter(-W / 2 + .3, W / 2 - .3, x + .01, 1.05, zt - .32, 'y') + checker(-W / 2 + .06, W / 2 - .06, x + .015, zt - .16, .24, axis='y') + [box(x + .08, 0, .62, .2, W, .26, M['steel'], .04), box(x + .19, 0, .62, .02, .5, .14, M['plate'], .01)]
    for s in (-1, 1): o += [box(x + .02, s * (W / 2 - .14), 1.25, .08, .15, .46, M['tail'], .03), box(x + .02, s * (W / 2 - .14), .92, .08, .15, .14, M['yel'], .03), box(x + .02, s * (W / 2 - .14), zt - .42, .1, .14, .16, M['lampA' if s < 0 else 'lampB'], .03)]
    return o + [text('119', x + .06, 0, 1.75, .78, M['red'], (90, 0, 90))]
def pump():
    W = 2.36; L0 = -3.6; o = cab(2.75, L0, True); bx0, bx1 = -.78, 3.45
    o += [box((bx0 + bx1) / 2, 0, 1.72, bx1 - bx0, W, 2.1, M['org'], .06), box(-.1, 0, .6, 6.7, 1.5, .34, M['dark'], .04), box((bx0 + bx1) / 2, 0, 2.79, bx1 - bx0 - .1, W - .12, .05, M['steel'], .01)]
    for s in (-1, 1):
        y = s * (W / 2 + .012); o += shutter(bx0 + .15, .62, y, .98, 2.36) + shutter(.74, bx1 - .12, y, 1.32, 2.36) + checker(bx0 + .06, bx1 - .06, y, 2.55, .26) + checker(bx0 + .06, 1.15, y, .82, .2)
        o += [text('119', 2.02, s * (W / 2 + .05), 1.84, .92, M['red'], (90, 0, 0 if s < 0 else 180)), box(2.25, y, 1.12, 1.35, .05, .1, M['white'], .02), box(-1.7, s * (W / 2 - .1), .5, 1.0, .34, .1, M['steel'], .02)]
        o += wheel(-2.72, s * 1.02, s=s) + wheel(2.25, s * 1.02, s=s); o += rail(bx0 + .1, bx1 - .1, s * 1.05, 2.8)
    o += ladder(-.2, 3.4, .55, 3.12) + ladder(-.1, 3.2, .55, 3.26, .34) + [box(1.4, -.5, 2.98, 2.6, .6, .3, M['steel'], .05), cyl(-.35, -.1, 3.08, .3, .5, M['red'], .06, (90, 0, 0)), cyl(3.0, -.45, 3.25, .09, .7, M['red'], .02, (0, 60, 0)), cyl(3.0, -.45, 3.05, .13, .3, M['red'], .02)]
    return join(o + tailend(bx1, W, 2.77), 'pump')
def tank():
    W = 2.36; L0 = -4.3; o = cab(2.05, L0, False); bx0, bx1 = -2.1, 4.2
    o += [box((bx0 + bx1) / 2, 0, 1.4, bx1 - bx0, W, 1.4, M['org'], .06), box(0, 0, .6, 8.1, 1.5, .34, M['dark'], .04)]
    pts = [(-1.18, 2.0), (-1.18, 2.25), (-1.02, 2.62), (-.7, 2.84), (0, 2.9), (.7, 2.84), (1.02, 2.62), (1.18, 2.25), (1.18, 2.0)]; o.append(poly(pts, bx1 - bx0, M['org'], loc=((bx0 + bx1) / 2, 0, 0), rot=(0, 0, 90), bev=.05))
    for s in (-1, 1):
        y = s * (W / 2 + .012); o += shutter(bx0 + .15, -.95, y, .95, 1.92) + shutter(-.83, .3, y, .95, 1.92) + [box(2.25, y, 1.55, 3.7, .03, .76, M['shut'], .01)] + checker(bx0 + .06, bx1 - .06, y, 2.1, .26)
        o += [text('119', 2.3, s * (W / 2 + .04), 1.56, .78, M['red'], (90, 0, 0 if s < 0 else 180))]; o += wheel(-3.4, s * 1.02, s=s) + wheel(1.75, s * 1.02, s=s) + wheel(2.85, s * 1.02, s=s); o += rail(bx0 + .3, bx1 - .3, s * .62, 2.86, .24, 8)
    o += [box(1.05, 0, 2.93, 5.6, 1.1, .04, M['steel'], .01)] + [cyl(x, 0, 2.99, .3, .12, M['steel'], .03) for x in (-.9, 1.2, 3.1)] + [box(.15, 0, 3.02, .5, .24, .14, M['red'], .04)]
    return join(o + tailend(bx1, W, 2.62), 'tank')
def ambul():
    """구급차(교안의 미니어처 구급차와 같은 모양: 아래 형광 연두 · 위 흰색 · 붉은 두 줄과 심전도 · 지붕 경광등)"""
    W = 1.98; Y = W / 2; o = [poly([(-2.78, .42), (-2.86, .72), (-2.82, 1.06), (-2.7, 1.2), (2.74, 1.2), (2.8, .9), (2.74, .42)], W, M['lime'], bev=.09), poly([(-2.7, 1.12), (-2.55, 1.26), (-1.62, 1.5), (-.62, 2.2), (2.6, 2.2), (2.74, 1.12)], W - .02, M['white'], bev=.09)]
    o += [poly([(-1.66, 1.5), (-.7, 2.17), (-.55, 2.17), (-1.45, 1.5)], W - .22, M['glass'], bev=.02, loc=(-.02, 0, .02)), box(-2.84, 0, .78, .08, W - .34, .3, M['steel'], .04), box(-2.86, 0, .8, .06, W - .5, .04, M['dark'], .01), box(-2.86, 0, .7, .06, W - .5, .04, M['dark'], .01), box(-2.9, 0, .56, .03, .5, .13, M['plate'], .01)]
    o += [poly([(-1.02, 2.14), (-1.04, 2.34), (-.86, 2.64), (-.4, 2.78), (2.35, 2.78), (2.58, 2.62), (2.62, 2.14)], W - .1, M['white'], bev=.08), box(-.98, 0, 2.46, .16, .42, .16, M['dark'], .03), box(-1.0, -.55, 2.46, .16, .6, .2, M['lampA'], .05), box(-1.0, .55, 2.46, .16, .6, .2, M['lampB'], .05), box(2.6, -.5, 2.44, .1, .7, .2, M['lampB'], .05), box(2.6, .5, 2.44, .1, .7, .2, M['lampA'], .05), cyl(1.9, .5, 3.0, .015, .6, M['dark'], .003, v=8)]
    for s in (-1, 1):
        y = s * (Y + .006); o += [box(.8, s * (Y - .04), 2.44, 3.3, .06, .2, M['lampA' if s < 0 else 'lampB'], .04), box(.8, s * (Y - .02), 2.44, .2, .06, .1, M['white'], .02)]
        o += [poly([(-1.42, 1.5), (-.72, 2.04), (.1, 2.04), (.1, 1.5)], .05, M['glass'], bev=.02, loc=(0, s * (Y - .01), 0)), box(.24, y, 1.5, .018, .012, 1.5, M['dark'], .002), box(1.5, y, 1.5, .018, .012, 1.5, M['dark'], .002)]
        for z in (1.19, 1.32): o += [box(-.67, y, z, 3.24, .02, .075, M['red'], .004), box(2.2, y, z, 1.05, .02, .075, M['red'], .004)]
        P_ = [(.95, 1.25), (1.06, 1.38), (1.16, .98), (1.3, 1.92), (1.44, .86), (1.55, 1.42), (1.68, 1.25)]
        for (a, b), (c, d) in zip(P_, P_[1:]): o.append(box((a + c) / 2, s * (Y + .012), (b + d) / 2, math.hypot(c - a, d - b) + .03, .02, .05, M['red'], .004)); o[-1].rotation_euler[1] = -math.atan2(d - b, c - a)
        o += [text('119', 2.12, s * (Y + .012), 1.72, .5, M['red'], (90, 0, 0 if s < 0 else 180)), box(-2.8, s * (Y - .24), .98, .12, .36, .2, M['head'], .04), box(2.76, s * (Y - .1), 1.25, .08, .13, .6, M['tail'], .03), box(-1.5, s * (Y + .14), 1.62, .16, .2, .2, M['white'], .05), box(.55, y, 1.42, .2, .04, .05, M['dark'], .012)]
        o += wheel(-1.85, s * (Y - .13), .37, .26, s) + wheel(1.75, s * (Y - .13), .37, .26, s) + [cyl(x, s * (Y - .02), .42, .46, .08, M['dark'], .01, (90, 0, 0), 32) for x in (-1.85, 1.75)]
    o += [text('119', -2.1, 0, 1.415, .42, M['red'], (14.5, 0, -90)), box(2.76, 0, 1.75, .04, W - .5, .5, M['glass'], .03), box(2.77, 0, 1.24, .03, W - .4, .08, M['red'], .005), text('119', 2.8, 0, 1.0, .4, M['red'], (90, 0, 90)), box(2.82, 0, .5, .12, W - .1, .2, M['steel'], .04)]
    return join(o, 'amb')
def window(x, z, w, h, y, lit=0, s=-1, axis='x', sill=True):
    """s = 바깥 방향(-1 = -Y)"""
    g = M['win'] if lit else M['wdark']; q = []
    def b(cx, cz, sx, sz, d, dep, m, bev=.02): q.append(box(cx, y + s * d, cz, sx, dep, sz, m, bev) if axis == 'x' else box(y + s * d, cx, cz, dep, sx, sz, m, bev))
    b(x, z, w + .24, h + .24, .03, .12, M['frame'], .03); b(x, z, w, h, .07, .08, M['dgray'], .01); b(x, z, w - .08, h - .08, .09, .06, g, .005)
    if not lit: b(x - w * .3, z, w * .26, h - .12, .105, .04, M['curt'], .02); b(x + w * .3, z, w * .26, h - .12, .105, .04, M['curt'], .02)
    b(x, z, .07, h, .13, .06, M['frame'], .01)
    if sill: b(x, z - h / 2 - .14, w + .4, .1, .12, .3, M['frame'], .02)
    return q
def villa():
    """화재 빌라 4층: 폭 11 · 깊이 9 · 층고 3. 3층 왼쪽 창 = 발화, 4층 왼쪽 창 = 구조대상자"""
    W, D, F = 11, 9, 3.0; H = 4 * F; o = [box(0, 0, H / 2, W, D, H, M['stone'], .06)]
    for f in range(1, 5): o.append(box(0, 0, f * F - .02 if f < 4 else H - .15, W + .16, D + .16, .24, M['belt' if f < 4 else 'stone2'], .03))
    for i in range(1, 16): o.append(box(0, 0, i * .75, W + .015, D + .015, .02, M['stone2'], .002))
    for i in range(-3, 4): o.append(box(i * 1.5, 0, H / 2, .02, D + .015, H - .2, M['stone2'], .002))
    y = -D / 2
    for f in range(4):
        z = f * F + 1.65
        for x in (-3.0, 3.1):
            if x < 0 and f == 2: o += [box(x, y - .02, z, 2.7, .1, 1.8, M['char'], .03), box(x, y + .02, z, 2.2, .2, 1.3, M['black'], .01), box(x, y - .06, z + 1.35, 2.3, .04, 1.1, M['char'], .3)]; continue
            if x < 0 and f == 3: o += [box(x, y - .03, z, 2.54, .12, 1.68, M['frame'], .03), box(x + .5, y - .06, z, 1.1, .1, 1.36, M['black'], .01), box(x - .58, y - .07, z, 1.0, .1, 1.36, M['wdark'], .01), box(x, y - .12, z - .98, 2.7, .3, .1, M['frame'], .02)]; continue
            o += window(x, z, 2.2, 1.4, y, lit=(f == 1 and x < 0) or (f == 0 and x > 0))
        for yy in (-2.2, 1.6):
            for s in (-1, 1): o += window(yy, z, 1.0, 1.3, s * W / 2, lit=(f + (yy > 0) + (s > 0)) % 4 == 3, s=s, axis='y')
        for x in (-3.1, 0, 3.1): o += window(x, z, 1.9 if x else 1.0, 1.3, D / 2, lit=(f * 3 + int(x)) % 5 == 1, s=1)
    o += [box(0, y - .02, 1.35, 2.3, .16, 2.6, M['dgray'], .03), box(0, y - .08, 1.3, 1.9, .1, 2.4, M['black'], .01), box(0, y - .6, 2.85, 2.9, 1.3, .16, M['stone2'], .04), box(-1.35, y - .5, 1.2, .08, .95, 2.35, M['steel'], .02)]
    for x in (-3.3, 3.3): o += [box(x, y - .55, .22, 3.2, .8, .44, M['wall'], .05)] + [ball(x - 1.4 + i * .35, y - .55, .55 + random.random() * .08, .27, M['leaf']) for i in range(9)]
    o += [box(0, 0, H + .02, W - .5, D - .5, .06, M['roofg'], .01)]
    for s in (-1, 1): o += [box(s * (W / 2 - .13), 0, H + .345, .26, D - .54, .74, M['stone'], .04), box(0, s * (D / 2 - .13), H + .35, W, .26, .75, M['stone'], .04), box(s * (W / 2 - .13), 0, H + .735, .36, D - .64, .08, M['curb'], .02), box(0, s * (D / 2 - .13), H + .74, W + .1, .36, .08, M['curb'], .02)]
    o += [box(1.2, 1.9, H + 1.25, 3.4, 2.8, 2.5, M['stone'], .05), box(1.2, 1.9, H + 2.55, 3.7, 3.1, .16, M['stone2'], .03), box(.8, .48, H + 1.05, 1.0, .08, 2.05, M['door'], .02), box(2.1, .47, H + 1.8, .5, .06, .5, M['wdark'], .02)]
    for x in (-3.6, -2.2): o += [box(x, 2.2, H + .5, 1.0, .6, .85, M['white'], .05), cyl(x, 1.88, H + .52, .32, .04, M['dgray'], .01, (90, 0, 0), 30)]
    return join(o, 'villa')

def gable(red=0, lit=(0, 1, 0, 1)):
    """박공지붕 2층 주택 8 × 7"""
    W, D = 8, 7; w = M['cream'] if red else M['brick']; o = [box(0, 0, 1.45, W, D, 2.9, M['brick'] if red else w, .05), box(0, 0, 4.25, W, D, 2.7, w, .05), box(0, 0, 2.9, W + .12, D + .12, .16, M['stone2'], .02)]
    o.append(poly([(-W / 2, 5.55), (0, 7.5), (W / 2, 5.55)], D - .1, w, bev=.02)); a = math.atan2(1.95, W / 2); L = math.hypot(W / 2 + .7, (W / 2 + .7) * math.tan(a)); T = M['tiler' if red else 'tileg']
    for s in (-1, 1):
        cx, cz = s * (W / 2 + .7) / 2, 7.62 - math.tan(a) * (W / 2 + .7) / 2; o.append(box(cx, 0, cz, L, D + 1.1, .14, T, .02, (0, s * math.degrees(a), 0)))
        for i in range(21): o.append(cyl(cx, -(D + 1) / 2 + .1 + i * (D + .8) / 20, cz + .1, .085, L, T, .02, (0, 90 + s * math.degrees(a), 0), 8))
        for i in range(9): u = (i + .5) / 9; o.append(box(s * u * (W / 2 + .7), 0, 7.74 - math.tan(a) * u * (W / 2 + .7), .07, D + 1.0, .1, T, .02, (0, s * math.degrees(a), 0)))
    o.append(cyl(0, 0, 7.76, .16, D + 1.2, T, .03, (90, 0, 0), 12)); k = 0
    for z in (1.6, 4.3):
        for x in (-2.2, 2.2):
            if z < 2 and x > 0: continue
            o += window(x, z, 1.7, 1.25, -D / 2, lit=lit[k % 4]); k += 1
        for s in (-1, 1): o += window(.3, z, 1.6, 1.2, s * W / 2, lit=lit[(k + (s > 0)) % 4], s=s, axis='y'); o += window(s * 1.9, z, 1.4, 1.2, D / 2, lit=lit[(k + 1) % 4], s=1)
    return join(o + [box(1.9, -D / 2 - .02, 1.15, 1.1, .12, 2.2, M['door'], .03), box(1.9, -D / 2 - .5, 2.5, 1.9, 1.1, .12, T, .03)], 'gable')
def flat(fl=3, m='stone', lit=(1, 0, 0, 1, 0)):
    """평지붕 다세대 10 × 8"""
    W, D, H = 10, 8, fl * 2.9; o = [box(0, 0, H / 2, W, D, H, M[m], .05), box(0, 0, H + .01, W - .4, D - .4, .05, M['roofg'], .01)]; k = 0
    for f in range(1, fl + 1): o.append(box(0, 0, f * 2.9 - .03, W + .1, D + .1, .16, M['stone2'], .02))
    for s in (-1, 1): o += [box(s * (W / 2 - .1), 0, H + .395, .2, D - .42, .79, M[m], .03), box(0, s * (D / 2 - .1), H + .4, W, .2, .8, M[m], .03)]
    for f in range(fl):
        z = f * 2.9 + 1.55
        for x in (-2.9, 2.9):
            if f == 0 and x > 0: continue
            o += window(x, z, 2.1, 1.35, -D / 2, lit=lit[k % 5]); k += 1
            if f: o += [box(x, -D / 2 - .55, z - 1.0, 2.9, 1.1, .12, M['stone2'], .02), box(x, -D / 2 - 1.06, z - .3, 2.9, .05, .06, M['dgray'], .01)] + [cyl(x - 1.4 + i * .28, -D / 2 - 1.06, z - .62, .018, .7, M['dgray'], .002, v=6) for i in range(11)]
        for y in (-1.8, 1.8):
            for s in (-1, 1): o += window(y, z, 1.2, 1.2, s * W / 2, lit=lit[(k * 2 + (y > 0) + (s > 0)) % 5], s=s, axis='y')
        for x in (-3, 0, 3): o += window(x, z, 1.6, 1.2, D / 2, lit=lit[(k + x) % 5], s=1)
    o += [box(2.9, -D / 2 - .02, 1.2, 2.6, .12, 2.3, M['dgray'], .03), box(2.4, 1.6, H + 1.1, 2.8, 2.4, 2.2, M[m], .04), box(2.4, 1.6, H + 2.25, 3.0, 2.6, .12, M['stone2'], .02), box(-2.6, 1.5, H + .5, 1.0, .6, .8, M['white'], .04), cyl(-2.9, -1.8, H + .9, .8, 1.5, M['car2'], .06, v=28)]
    return join(o, 'flat')
def tree(h=4.2, seed=0):
    rnd = random.Random(seed); o = [cyl(0, 0, h * .24, .13, h * .5, M['trunk'], .02, v=10)]; vs, fs, mi = [], [], []; r0 = h * .3; c0 = h * .68; blobs = [(0, 0, 0, 1)] + [(rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), rnd.uniform(-.45, .6), rnd.uniform(.5, .72)) for _ in range(9)]
    for i in range(1700):
        bx, by, bz, br = blobs[rnd.randrange(len(blobs))]; z = rnd.uniform(-1, 1); t = rnd.uniform(0, 2 * math.pi); q = math.sqrt(1 - z * z); n = Vector((q * math.cos(t), q * math.sin(t), z)); p = Vector((bx, by, bz)) * r0 + n * r0 * br * rnd.uniform(.86, 1.04); p.z += c0
        d = (n + Vector((rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), rnd.uniform(-.2, .7)))).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); s = rnd.uniform(.12, .2) * h / 4.2; b = len(vs); vs += [tuple(p + u * s), tuple(p + w * s * .6 + d * .03), tuple(p - u * s), tuple(p - w * s * .6 + d * .03)]; fs.append((b, b + 1, b + 2, b + 3)); mi.append(rnd.random() < .45)
    for m in (0, 1):
        me = bpy.data.meshes.new('lv'); sel = [f for f, k in zip(fs, mi) if k == bool(m)]; me.from_pydata(vs, [], sel); me.materials.append(M['leaf2' if m else 'leaf']); q = bpy.data.objects.new('lv', me); bpy.context.collection.objects.link(q); o.append(q)
    return join(o + [ball(0, 0, c0, r0 * .82, M['grass']), box(0, 0, .03, 1.3, 1.3, .08, M['trunk'], .02)], 'tree')
def hedge(L=5, seed=1):
    rnd = random.Random(seed); o = []; vs, fs = [], []
    for i in range(int(L * 190)):
        x, y, z = rnd.uniform(-L / 2, L / 2), rnd.choice((-1, 1)) * rnd.uniform(.3, .42), rnd.uniform(.1, 1.0)
        if rnd.random() < .45: y = rnd.uniform(-.4, .4); z = rnd.uniform(.92, 1.08)
        p = Vector((x, y, z)); u = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized(); w = u.orthogonal().normalized(); s = .15; b = len(vs); vs += [tuple(p + u * s), tuple(p + w * s * .7), tuple(p - u * s), tuple(p - w * s * .7)]; fs.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new('hd'); me.from_pydata(vs, [], fs); me.materials.append(M['leaf']); q = bpy.data.objects.new('hd', me); bpy.context.collection.objects.link(q); return join([q, box(0, 0, .5, L - .1, .7, .95, M['grass'], .1)], 'hedge')
def car(m):
    prof = [(-2.25, .35), (-2.28, .72), (-1.35, .92), (-.65, 1.42), (.75, 1.45), (1.6, 1.0), (2.2, .92), (2.25, .4)]; o = [poly(prof, 1.76, M[m], bev=.1), poly([(-1.12, .97), (-.58, 1.36), (.7, 1.39), (1.34, 1.0)], 1.79, M['glass'], bev=.02), box(.05, 0, 1.18, .07, 1.81, .44, M[m], .01), box(.0, 0, 1.43, 1.25, 1.5, .06, M[m], .03)]
    for s in (-1, 1): o += wheel(-1.4, s * .8, .33, .2, s) + wheel(1.4, s * .8, .33, .2, s) + [box(-2.2, s * .62, .7, .14, .36, .13, M['white'], .04), box(2.2, s * .62, .78, .1, .36, .14, M['red'], .04)]
    return join(o, 'car')
def pole():
    o = [cyl(0, 0, 4.6, .15, 9.2, M['pole'], .02, v=16), cyl(0, 0, 1.4, .165, 1.5, M['black'], .01, v=16), box(0, 0, 8.5, 1.9, .1, .1, M['dgray'], .01), box(0, 0, 7.8, 1.5, .1, .1, M['dgray'], .01), cyl(.36, 0, 7.1, .24, .8, M['pole'], .05, v=18), cyl(-.5, -.35, 6.4, .03, 1.2, M['dgray'], .01, (60, 0, 0), 8), box(-.5, -.95, 6.72, .22, .5, .1, M['street'], .03)]
    for i in range(3): o.append(cyl(0, 0, .95 + i * .45, .17, .2, M['yellow'], .005, (18, 0, 0), 16))
    return join(o + [cyl(x, 0, 8.64, .05, .2, M['white'], .02, v=10) for x in (-.85, -.3, .3, .85)], 'pole')
def hydrant(): return join([cyl(0, 0, .4, .15, .75, M['hydr'], .03, v=20), ball(0, 0, .8, .17, M['hydr']), cyl(0, 0, .04, .23, .08, M['hydr'], .02, v=20), cyl(0, 0, .52, .08, .5, M['hydr'], .02, (90, 0, 0), 14), cyl(0, 0, .96, .05, .08, M['hydr'], .01, v=8)], 'hydrant')
def wallrow(L, gate=True):
    o = [box(0, 0, .62, L, .22, 1.25, M['wall'], .03), box(0, 0, 1.28, L + .06, .32, .1, M['curb'], .02)]
    if gate: o += [box(L * .22, -.03, .75, 1.7, .26, 1.45, M['door'], .03), box(L * .22 - .95, 0, .85, .3, .36, 1.7, M['stone2'], .03), box(L * .22 + .95, 0, .85, .3, .36, 1.7, M['stone2'], .03)]
    return join(o, 'wall')
