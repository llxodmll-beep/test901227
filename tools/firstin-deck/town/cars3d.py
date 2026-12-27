"""운전실에서 본 길의 주차 차량(2026-12-27 사용자 요청: "주변 주차 차량이 너무비슷해 트럭이랑 등등 다르게"). 거리마다 다른 각도로 뽑아 cut/r24_pov.py 가 길에 세운다.
쓰는 법: <bpy 파이썬> tools/firstin-deck/town/cars3d.py <나올 폴더> <차 이름|all> [거리 번호 …]   — 투명 PNG + 자리(json). 차의 뒤가 카메라 쪽(앞 = +Y)"""
import sys, os, json, math; D_ = os.path.dirname(os.path.abspath(__file__)); A_ = sys.argv[1:]; __file__ = D_ + '/parts.py'; sys.argv = ['x', '/tmp']; exec(open(__file__, encoding='utf8').read())
OUT = A_[0]; os.makedirs(OUT, exist_ok=True); reset(); mats(); SPP = int(os.environ.get('SPP', 24))
for k, *v in (('silver', 'C4CAD2', .22, .55, .8), ('pearl', 'F2F0EA', .25, .1, .8), ('navy', '2C4A86', .22, .3, .9), ('wine', '8E1F2C', .22, .3, .9), ('mint', '7FB7A6', .3, .1, .7), ('blue', '2F6FC4', .3, .1, .6), ('taxi', 'F07A1E', .28, .1, .7), ('gray', '6B7178', .25, .5, .8), ('boxw', 'EDEDE8', .5), ('tarp', '3F7D4E', .85), ('wood', '9A7448', .85), ('plt', 'F4F6F4', .4), ('pltg', '9CC9EC', .4), ('tyre', '16171A', .8), ('trim', '24272C', .5), ('chrome', 'C9CDD2', .15, .9), ('orn', 'F08A24', .35), ('box1', 'C79A62', .85), ('box2', 'B5854E', .85), ('yelm', 'F2C230', .4)): M[k] = mat(k, *v)
M['glass'] = mat('glass', '161F30', .07, 0, .9)
for k, *v in (('refl', 'C81E1E', .35), ('tldk', '7E0A0A', .3), ('fuel', '8A8F98', .4), ('rope', 'E6D9B8', .8), ('int', '2A2E38', .8)): M[k] = mat(k, *v)
for k, c, e in (('tlin', 'FF7A5A', .9), ('tl', 'E01414', .55), ('sg', 'F39A2A', .35), ('rv', 'F4F1EA', .3), ('tsign', 'FFF2C4', 1.6), ('hl', 'EEF4FA', .35)): M[k] = mat(k, c, .2, 0, .6, e)
M['winlit'] = mat('winlit', 'FFC878', .5, 0, 0, 5.)
def ry(objs):      # 만든 차는 +X 가 앞 → +Y 로 돌린다
    me = join(objs, 'v'); me.transform(__import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'Z')); return me
def whl(x, y, r=.33, w=.22): s = 1 if y > 0 else -1; return [cyl(x, y + s * .005, r + .03, r * 1.22, w * .72, M['trim'], .02, (90, 0, 0), 40), cyl(x, y, r, r, w, M['tyre'], .06, (90, 0, 0), 40), cyl(x, y + s * w * .40, r, r * .68, .06, M['trim'], .02, (90, 0, 0), 32), cyl(x, y + s * w * .50, r, r * .16, .05, M['chrome'], .015, (90, 0, 0), 20)] + [box(x + r * .37 * math.cos(a), y + s * w * .49, r + r * .37 * math.sin(a), r * .58, .03, .06, M['chrome'], .012, (0, -math.degrees(a), 0)) for a in [k * 2 * math.pi / 5 + .3 for k in range(5)]]
def plate(x, z, w=.52, m='plt', n='38다 4127'): return [box(x, 0, z, .02, w + .04, .15, M['trim'], .01), box(x - .012, 0, z, .02, w, .12, M[m], .01), text(n, x - .024, 0, z, .085, M['trim'], (90, 0, -90), 0, .002)]
def shell(prof, W, m, inset=.0, top=None, bw=.10):
    """위로 갈수록 좁아지고 모서리가 둥근 차 몸통"""
    o = poly([(a, b) for a, b in prof], W - inset, M[m], bev=0); bpy.context.view_layer.update(); mw = o.matrix_world.copy(); mi = mw.inverted(); top = top or max(b for _, b in prof); mid = min(1.02, top * .62)
    for v in o.data.vertices:
        c = mw @ v.co; k = max(0, (c.z - mid) / max(.01, top - mid)); c.y *= 1 - TAPER * k; v.co = mi @ c
    b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = .35; [setattr(f, 'use_smooth', True) for f in o.data.polygons]; return o
TAPER = .13
def yt(z, W, top): mid = min(1.02, top * .62); return W / 2 * (1 - TAPER * max(0, (z - mid) / (top - mid)))      # 높이 z 에서 옆면 자리
def pil(x, z, h, W, top, m, w=.07): return [box(x, s * (yt(z, W, top) + .006), z, w, .02, h, m, .008, (s * math.degrees(math.atan2(W / 2 * TAPER, top - min(1.02, top * .62))), 0, 0)) for s in (-1, 1)]
def rod(a, b, r, m): a, b = Vector(a), Vector(b); o = cyl(*((a + b) / 2), r, (b - a).length, m, .003, v=10); o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); return o
def lamp(x, y, z, w, h, col='tl'):
    """뒷등: 검은 테 + 붉은 렌즈 + 안쪽 밝은 줄(제동등) + 살"""
    return [box(x + .012, y, z, .05, w + .035, h + .035, M['trim'], .02), box(x - .012, y, z, .05, w, h, M[col], .025), box(x - .034, y, z + h * .20, .02, w * .80, h * .14, M['tlin'], .006), box(x - .034, y, z - h * .02, .02, w * .80, h * .08, M['tldk'], .004)]
def rear(x, zb, zt, W, zl, m, wip=None, stop=None, lid=True):
    """뒤쪽: 트렁크 틈 · 엠블럼 · 손잡이 · 반사판 · 센서 · 높은 제동등 · 와이퍼"""
    o = [box(x - .012, s * W * .29, (zb + zt) / 2, .02, .012, zt - zb, M['trim'], .002) for s in (-1, 1)] + [box(x - .012, 0, zb, .02, W * .58, .012, M['trim'], .002)] if lid else []
    o += [cyl(x - .03, 0, zt - .07, .05, .02, M['chrome'], .008, (0, 90, 0), 24), cyl(x - .042, 0, zt - .07, .033, .012, M['trim'], .004, (0, 90, 0), 24)] + [box(x - .05, s * W * .40, zb - .14, .02, .2, .05, M['refl'], .01) for s in (-1, 1)] + [cyl(x - .055, k * W * .15, zb - .12, .022, .02, M['trim'], .004, (0, 90, 0), 14) for k in (-1.6, -.5, .5, 1.6)]
    if stop: o.append(box(stop[0], 0, stop[1], .03, .42, .035, M['tl'], .008))
    if wip: (ax, az), (bx, bz) = wip; o += [cyl(ax - .02, -.02, az, .03, .04, M['trim'], .008, (0, 90, 0), 14), rod((ax - .03, -.02, az), (bx - .03, .42, bz), .011, M['trim'])]
    return o
def side(W, xs, z0, z1, xa, xb, belt=None, hz=None):
    """옆: 문틈 · 손잡이 · 아래 몰딩 · 유리 밑 크롬 띠 · 주유구"""
    o = []
    for s in (-1, 1):
        y = s * (W / 2 + .003); o += [box(x, y, (z0 + z1) / 2, .013, .012, z1 - z0, M['trim'], .002) for x in xs] + [box((xs[0] + xs[-1]) / 2, y, z0, xs[-1] - xs[0], .012, .012, M['trim'], .002), box((xa + xb) / 2, y, .40, xb - xa, .05, .13, M['trim'], .02)]
        if belt: o.append(box((belt[0] + belt[1]) / 2, y, belt[2], belt[1] - belt[0], .022, .022, M['chrome'], .005))
        if hz: o += [box(x + .17, y + s * .012, hz, .19, .035, .035, M['chrome'], .012) for x in xs[:-1]] + [box(x + .17, y, hz - .012, .22, .012, .07, M['trim'], .01) for x in xs[:-1]]
    return o + [box(xs[0] - .28, W / 2 + .004, z1 - .1, .15, .008, .15, M['trim'], .03), box(xs[0] - .28, W / 2 + .008, z1 - .1, .13, .008, .13, M['fuel'], .03)]
def sedan(m, taxi=False, hatch=False):
    L = 2.02 if hatch else 2.3; tr = [(-L, .32), (-L - .03, .62), (-L + .05, .92)] + ([(-L + .10, 1.0), (-L + .42, 1.44)] if hatch else [(-L + .55, 1.0), (-L + 1.05, 1.42)])
    prof = tr + [(.35, 1.47), (1.15, 1.0), (L - .1, .82), (L, .55), (L - .02, .32)]; o = [shell(prof, 1.78, m)]
    gx0 = -L + (.20 if hatch else .72); gx1 = -L + (.47 if hatch else 1.10)
    o += [shell([(gx0, 1.03), (gx1, 1.37), (.33, 1.40), (.95, 1.03)], 1.795, 'glass', top=1.47, bw=.015)]      # 옆 유리
    a = math.atan2(.40, gx1 - gx0 + (.03 if hatch else -.02)); cx = (gx0 + gx1) / 2 - .075; o += [box(cx, 0, 1.21, math.hypot(.36, gx1 - gx0) * .98, 1.30, .03, M['glass'], .02, (0, -math.degrees(a), 0))]
    o += pil(-.28, 1.2, .38, 1.795, 1.47, M['trim']) + [box(.55, s * .98, 1.04, .16, .2, .13, M[m], .04) for s in (-1, 1)] + side(1.78, (-1.02, -.28, .72), .46, 1.0, -L + 1.2, L - 1.2, (gx0 + .1, .95, 1.025), .92)
    zl = .84 if hatch else .80
    for s in (-1, 1): o += lamp(-L - .03, s * .68, zl, .34, .17) + [ box(-L - .025, s * .60, zl - .02, .08, .12, .06, M['rv'], .02), box(-L - .02, s * .74, .45, .05, .16, .04, M['tl'], .01)]
    o += [box(-L - .02, 0, zl + .02, .05, 1.0, .03, M['chrome'], .01), box(-L - .02, 0, .42, .1, 1.7, .24, M['trim'] if hatch else M[m], .05), box(-L + .02, 0, .27, .12, 1.5, .12, M['trim'], .03)] + plate(-L - .055, .64 if not hatch else .60, n={'pearl': '38다 4127', 'wine': '265로 9014', 'mint': '17노 3358', 'taxi': '31바 6720'}.get(m, '38다 4127')) + [cyl(-L, .55, .24, .035, .12, M['chrome'], .005, (0, 90, 0), 14)]
    o += rear(-L - .03, .56, .93, 1.7, zl, m, ((-L + .13, 1.06), (-L + .24, 1.18)) if hatch else None, (-L + .44, 1.40) if hatch else (-L + .62, 1.03)) + ([poly([(-.95, 1.44), (-.72, 1.57), (-.66, 1.44)], .035, M['trim'], bev=.01)] if not taxi else [])
    if hatch: o.append(box(-L + .40, 0, 1.47, .3, 1.3, .04, M[m], .02))
    if taxi: o += [box(-.25, 0, 1.58, .22, .62, .17, M['tsign'], .05), box(-.25, 0, 1.50, .3, .74, .04, M['trim'], .01), text('TAXI', -.37, 0, 1.58, .13, M['trim'], (90, 0, -90), 0, .003)]
    for x in (-L + .82, L - .82): o += whl(x, -.80) + whl(x, .80)
    return ry(o)
def suv(m):
    L = 2.28; o = [shell([(-L, .42), (-L - .04, .8), (-L + .02, 1.12), (-L + .28, 1.72), (.45, 1.76), (1.15, 1.14), (L - .08, 1.0), (L, .7), (L - .02, .42)], 1.88, m), shell([(-L + .30, 1.2), (-L + .47, 1.63), (.40, 1.66), (.92, 1.2)], 1.895, 'glass', top=1.76, bw=.015), box(-L + .06, 0, 1.40, .52, 1.42, .03, M['glass'], .03, (0, -64, 0)), box(-L + .34, 0, 1.78, .34, 1.4, .05, M[m], .02)]
    o += pil(-1.0, 1.42, .46, 1.895, 1.76, M['trim']) + pil(-.1, 1.42, .46, 1.895, 1.76, M['trim']) + [box(-.6, s * .74, 1.83, 2.3, .05, .05, M['chrome'], .02) for s in (-1, 1)] + [box(.7, s * 1.03, 1.2, .18, .2, .17, M[m], .05) for s in (-1, 1)]
    for s in (-1, 1): o += lamp(-L - .02, s * .76, 1.10, .24, .42) + [ box(-L - .01, s * .72, .98, .1, .16, .08, M['rv'], .02)]
    o += [box(-L - .04, 0, .55, .14, 1.84, .3, M['trim'], .06), box(-L - .07, 0, .42, .08, .9, .08, M['chrome'], .02), box(-L - .04, 0, 1.0, .03, .9, .035, M['chrome'], .01)] + side(1.88, (-1.0, -.1, .85), .52, 1.16, -L + 1.3, L - 1.3, (-L + .32, .92, 1.19), 1.05) + rear(-L - .04, .72, 1.12, 1.84, 1.1, m, ((-L + .02, 1.16), (-L + .10, 1.32)), (-L + .24, 1.70)) + [box(-.6, 0, 1.86, .06, 1.5, .04, M['chrome'], .01), box(-1.2, 0, 1.86, .06, 1.5, .04, M['chrome'], .01), poly([(-1.3, 1.74), (-1.05, 1.88), (-.98, 1.74)], .035, M['trim'], bev=.01)] + [box(x, s * .955, .56, .9, .05, .08, M['trim'], .03) for x in (-L + .86, L - .84) for s in (-1, 1)] + plate(-L - .055, .86, n='152머 7083')
    for x in (-L + .86, L - .84): o += whl(x, -.84, .38, .25) + whl(x, .84, .38, .25)
    return ry(o)
def van(m):
    L = 2.5; o = [shell([(-L, .4), (-L - .02, 1.1), (-L + .14, 1.86), (-L + .3, 1.94), (1.1, 1.92), (1.9, 1.2), (L - .04, 1.02), (L, .42)], 1.9, m), shell([(-L + .28, 1.16), (-L + .34, 1.72), (1.08, 1.74), (1.62, 1.16)], 1.915, 'glass', top=1.94, bw=.015), box(-L + .045, 0, 1.46, .56, 1.5, .03, M['glass'], .03, (0, -79, 0))]
    o += pil(-1.15, 1.45, .6, 1.915, 1.94, M[m], .1) + pil(.15, 1.45, .6, 1.915, 1.94, M[m], .1) + [box(-.6, s * .955, 1.02, 2.3, .02, .03, M['trim'], .005) for s in (-1, 1)] + [box(1.35, s * 1.05, 1.24, .18, .2, .24, M['trim'], .05) for s in (-1, 1)]
    for s in (-1, 1): o += lamp(-L - .01, s * .86, 1.16, .14, .46) + [ box(-L - .02, s * .86, .92, .08, .12, .12, M['sg'], .02)]
    o += [box(-L - .03, 0, .52, .14, 1.86, .26, M['trim'], .05), box(-L - .02, 0, 1.02, .04, .8, .05, M['chrome'], .01)] + side(1.9, (-1.15, .15, 1.15), .5, 1.13, -L + 1.4, L - 1.4, (-L + .3, 1.6, 1.15), .95) + rear(-L - .02, .68, 1.06, 1.6, 1.1, m, ((-L + .02, 1.16), (-L + .05, 1.36)), (-L + .15, 1.82)) + [box(x, 0, 2.0, .06, 1.6, .05, M['trim'], .01) for x in (-1.6, -.3, .8)] + [rod((-2.2, y, 2.07), (1.1, y, 2.07), .03, M['chrome']) for y in (-.45, -.05)] + [rod((-2.1 + i * .3, -.45, 2.07), (-2.1 + i * .3, -.05, 2.07), .018, M['chrome']) for i in range(11)] + plate(-L - .035, .84, n='71누 2946')
    for x in (-L + .95, L - .85): o += whl(x, -.84, .35, .24) + whl(x, .84, .35, .24)
    return ry(o)
def cargo(m='blue', load=True):
    """1톤 화물차: 푸른 적재함 + 짐"""
    L = 2.55; o = [poly([(1.0, .5), (1.0, 1.98), (1.95, 1.98), (2.42, 1.22), (2.5, .5)], 1.7, M[m], bev=.08), poly([(1.18, 1.28), (1.18, 1.82), (1.9, 1.82), (2.2, 1.28)], 1.72, M['glass'], bev=.02), box(.985, 0, 1.56, .04, 1.1, .46, M['glass'], .03), box(0, 0, .55, 4.6, .8, .16, M['trim'], .03), box(-.85, 0, .80, 3.4, 1.74, .08, M[m], .02)]
    o += [box(-.85, s * .87, 1.02, 3.4, .05, .38, M[m], .02) for s in (-1, 1)] + [box(-.85 + d, s * .90, 1.02, .05, .04, .38, M['chrome'], .005) for s in (-1, 1) for d in (-1.68, -.56, .56, 1.68)] + [box(-L + .0, 0, 1.02, .05, 1.74, .38, M[m], .02)] + [box(-L - .03, s * .62, 1.02, .03, .05, .30, M['chrome'], .005) for s in (-1, 1)] + [box(-L - .03, 0, 1.02, .02, 1.5, .05, M['boxw'], .005), box(.80, 0, 1.55, .05, 1.6, .06, M['chrome'], .01)] + [box(.80, s * .76, 1.28, .05, .05, .9, M['chrome'], .01) for s in (-1, 0, 1)]
    if load: o += [box(-1.9, -.38, 1.17, .82, .72, .66, M['box1'], .02), box(-1.95, .42, 1.09, .7, .7, .5, M['box2'], .02), box(-1.1, .1, 1.24, .7, 1.4, .8, M['box1'], .02), box(-1.92, .40, 1.50, .55, .55, .32, M['box1'], .02), box(-.3, 0, 1.14, .8, 1.5, .6, M['tarp'], .12)] + [box(-1.9, -.38, 1.505, .83, .10, .012, M['boxw'], .002), box(-2.315, -.38, 1.17, .012, .10, .66, M['boxw'], .002), box(-2.305, .42, 1.16, .012, .16, .11, M['boxw'], .002), box(-1.95, .42, 1.342, .71, .09, .012, M['boxw'], .002)] + [rod((-1.1 + d, -.88, 1.2), (-1.1 + d, -.62, 1.66), .014, M['rope']) for d in (-.2, .2)] + [rod((-1.1 + d, -.62, 1.66), (-1.1 + d, .82, 1.66), .014, M['rope']) for d in (-.2, .2)] + [rod((-1.1 + d, .82, 1.66), (-1.1 + d, .88, 1.2), .014, M['rope']) for d in (-.2, .2)]
    for s in (-1, 1): o += lamp(-L + .0, s * .68, .68, .34, .13) + [cyl(x, s * .905, .94, .022, .03, M['chrome'], .006, (90, 0, 0), 12) for x in (-2.3, -1.7, -1.1, -.5, .1, .6)] + [box(-L - .05, s * .30, 1.0, .02, .10, .16, M['trim'], .01), box(1.45, s * .853, 1.15, .012, .010, 1.1, M['trim'], .002), box(1.62, s * .865, 1.12, .17, .03, .035, M['trim'], .01)] + [ box(-L + .02, s * .56, .68, .08, .10, .11, M['rv'], .01), box(-L + .02, s * .80, .68, .08, .10, .11, M['sg'], .01), box(-1.95, s * .78, .42, .04, .3, .34, M['tyre'], .01), box(1.95, s * 1.05, 1.62, .1, .2, .3, M['trim'], .04)]
    o += [box(-L + .05, 0, .42, .08, 1.5, .1, M['trim'], .02)] + plate(-L + .0, .60, n='86바 5310')
    for x, w in ((-1.45, .34), (1.62, .22)): o += whl(x, -.72, .31, w) + whl(x, .72, .31, w)
    return ry(o)
def boxtruck():
    """냉동 · 택배 탑차: 흰 상자 + 주황 줄"""
    o = [poly([(1.25, .5), (1.25, 2.02), (2.15, 2.02), (2.65, 1.26), (2.72, .5)], 1.78, M['pearl'], bev=.08), poly([(1.42, 1.3), (1.42, 1.86), (2.1, 1.86), (2.42, 1.3)], 1.80, M['glass'], bev=.02), box(-.95, 0, 1.78, 4.0, 1.95, 1.96, M['boxw'], .05), box(0, 0, .6, 5.0, .8, .18, M['trim'], .03)]
    x = -2.96; o += [box(x, 0, 1.78, .03, 1.86, 1.86, M['pearl'], .02), box(x - .02, 0, 1.78, .02, .03, 1.84, M['trim'], .003), box(x - .02, 0, 1.62, .02, 1.88, .16, M['orn'], .003), box(x - .02, 0, 1.46, .02, 1.88, .05, M['navy'], .003)] + [cyl(x - .045, s * .16, 1.78, .02, 1.78, M['chrome'], .003, v=10) for s in (-1, 1)] + [box(x - .05, s * .24, 1.16, .03, .2, .05, M['chrome'], .008) for s in (-1, 1)] + [box(x - .03, s * .93, z, .05, .05, .14, M['chrome'], .01) for s in (-1, 1) for z in (1.1, 1.8, 2.5)]
    o += [box(-.95, s * .985, 1.62, 3.9, .02, .16, M['orn'], .003) for s in (-1, 1)] + [box(-.95, s * .985, 1.46, 3.9, .02, .05, M['navy'], .003) for s in (-1, 1)] + [box(-.95, s * .97, z, 4.0, .04, .05, M['chrome'], .01) for s in (-1, 1) for z in (.83, 2.74)]
    for s in (-1, 1): o += lamp(x + .02, s * .78, .66, .32, .15) + [cyl(-.95 + i * .32, s * .985, z, .016, .02, M['chrome'], .004, (90, 0, 0), 10) for i in range(-6, 7) for z in (.90, 2.66)] + [box(x - .03, s * .90, .98 + i * .22, .015, .05, .16, M['tl' if i % 2 else 'boxw'], .002) for i in range(8)] + [ box(x + .04, s * .58, .66, .08, .09, .13, M['sg'], .01), box(x + .0, s * .8, 2.70, .05, .14, .06, M['tl'], .01), box(-2.45, s * .8, .4, .04, .34, .36, M['tyre'], .01), box(2.2, s * 1.1, 1.66, .1, .2, .34, M['trim'], .04)]
    o += [box(x - .02, 0, .42, .1, 1.7, .1, M['yelm'], .02)] + [box(x - .075, -.7 + i * .28, .42, .012, .12, .1, M['trim'], .002) for i in range(6)] + plate(x + .02, .62, n='93사 1682')
    for x_, w in ((-1.9, .4), (1.85, .24)): o += whl(x_, -.78, .36, w) + whl(x_, .78, .36, w)
    return ry(o)
def kei(): return sedan('mint', hatch=True)
V_ = dict(cargo=lambda: cargo(), suv=lambda: suv('navy'), boxt=boxtruck, taxi=lambda: sedan('taxi', taxi=True), van=lambda: van('gray'), hatch=lambda: sedan('wine', hatch=True), sedan=lambda: sedan('pearl'), kei=kei)
W_ = dict(cargo=1.74, suv=1.88, boxt=1.95, taxi=1.78, van=1.9, hatch=1.78, sedan=1.78, kei=1.78)
# ── 빛: 길 그림과 같은 해 질 녘(보랏빛 하늘 + 따뜻한 가로등) ──
s = bpy.context.scene; s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4; s.render.film_transparent = True; s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = .42; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.use_persistent_data = True
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], rp.inputs['Fac']); nt.links.new(rp.outputs['Color'], bg.inputs[0]); e = rp.color_ramp.elements; e[0].position = 0; e[0].color = lin('D8A79C'); e[1].position = .7; e[1].color = lin('4C4A92'); q = e.new(.2); q.color = lin('A294BE'); bg.inputs[1].default_value = .82
def area(p, t, en, c, sz): l = bpy.data.lights.new('a', 'AREA'); l.energy = en; l.color = c; l.size = sz; o = bpy.data.objects.new('a', l); s.collection.objects.link(o); o.visible_glossy = False; o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
F, H0 = 1660.0, 1.15; HG = 1080 - 290 * 1920 / 955.      # r3_pov.py 와 같은 원근: 화면 y = HG · H0 높이 / (z · H0) → 실제 거리 = F · H0 · z / HG
ZS = [9.5 / 1.115 ** i for i in range(20)] + [round(1.105 - .085 * i, 4) for i in range(20)]      # 차 뒤끝까지 거리(길 그림의 z) — 멀 때는 11%씩, 옆을 지날 때는 두 장(.085)마다. 음수 = 뒤끝이 이미 지나감
STEP = 13.6 / 320      # povgo 영상 한 장에 나아가는 거리
def kz():      # GRID=1 (2026-12-27 「주차 차량이 흔들린다」): 거리를 영상 한 장 간격의 정수 배로 잡는다. 2.6 안쪽은 모든 장, 그 너머는 1.8%마다
    L = list(range(-12, 62)); k = 61.
    while k < 222: k = max(k * 1.018, k + 1); L.append(int(round(k)))
    return sorted(set(L), reverse=True)
if os.environ.get('GRID'): ZS = [q * STEP for q in kz()]
LEFT = ('boxt', 'hatch', 'van', 'kei')      # 왼쪽에 서는 차
def go(name, ks):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    me = V_[name](); X = (-1 if name in LEFT else 1) * 2.8 * H0; place(me, X, 0, 0)
    sg_ = 1 if X > 0 else -1; area((-2.5 * sg_, -9, 5.5), (X, 0, .8), 400, (1, .86, .70), 3.5); area((6.5 * sg_, -2, 6), (X, 0, 1), 240, (1, .80, .60), 2)
    for i in range(5):
        g = box(-sg_ * 5.5, -8 + i * 4.2, 3.6, .02, 1.5, 1.2, M['winlit'], 0); g.visible_camera = g.visible_shadow = g.visible_diffuse = False; g = box(X, -7 + i * 4.2, 7.2, 1.6, .5, .02, M['winlit'], 0); g.visible_camera = g.visible_shadow = g.visible_diffuse = False
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); s.collection.objects.link(co); s.camera = co; cam.sensor_width = 36; cam.clip_end = 200; co.rotation_euler = (R(90), 0, 0); bpy.context.view_layer.update(); bb = [tuple(v.co) for v in me.vertices]; yb = min(p[1] for p in bb); info = {}
    for k in ks:
        d = F * H0 * ZS[k] / HG; co.location = (0, yb - d, H0)      # 카메라에서 차 뒤끝까지 d
        P_ = [(F * (x + X) / max(y - yb + d, .25), F * (H0 - z) / max(y - yb + d, .25)) for x, y, z in bb]; x0, x1 = min(p[0] for p in P_), max(p[0] for p in P_); y0, y1 = min(p[1] for p in P_), max(p[1] for p in P_); pd = .10 * (x1 - x0) + 6; x0 -= pd * 1.6; x1 += pd; y0 -= pd * .4; y1 += pd * .5; x0, x1 = max(x0, -980), min(x1, 980); y0, y1 = max(y0, -600), min(y1, 300)
        if x1 - x0 < 6: info[k] = None; continue
        w_, h_ = x1 - x0, y1 - y0; q = max(.62 if w_ > 1000 else 1., min(2.2, 260 / w_)); s.render.resolution_x, s.render.resolution_y = max(8, int(w_ * q)), max(8, int(h_ * q)); W1, H1 = w_, h_
        m = max(W1, H1); cam.lens = F / m * 36; cam.sensor_fit = 'HORIZONTAL' if W1 >= H1 else 'VERTICAL'; cam.sensor_height = 36; cam.shift_x = (x0 + x1) / 2 / m; cam.shift_y = -(y0 + y1) / 2 / m
        s.render.filepath = '%s/%s_%02d.png' % (OUT, name, k)
        info[k] = [ZS[k], x0, y0, w_, h_]
        if not (os.environ.get('GRID') and os.path.exists(s.render.filepath)): bpy.ops.render.render(write_still=True); print(name, k, round(w_), round(h_), flush=True)
    p = '%s/%s.json' % (OUT, name); old = json.load(open(p)) if os.path.exists(p) else {}; old.update({str(k): v for k, v in info.items()}); json.dump(old, open(p, 'w'))
ks = [int(v) for v in A_[2:]] or list(range(len(ZS)))
for n in (V_ if A_[1] == 'all' else A_[1].split(',')): go(n, ks)
