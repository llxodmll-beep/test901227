"""25쪽 드론 한 바퀴에 놓는 소품(2026-12-26 사용자 요청): B방면 골목의 전기차(배경 그림 firstin-s-ev.png 와 같은 생김새 — 둥근 소형 SUV · 하늘색 번호판 · 세로 주행등 · 5갈래 휠)와 C방면 벽의 LPG 용기 3개.
town.py 가 parts.py 를 읽은 뒤 exec 한다. 단위 m, 차 앞 = -X, 가스 용기는 벽(y = 0)에서 +Y 쪽으로 놓인다."""


def pmats():
    for k, v in dict(evw=('F1F1F2', .22, .05, 1), evg=('10151C', .06, 0, 1), evk=('16181C', .45), evp=('58B7E8', .4), evd=('2B2F36', .3, .5), evs=('C6CAD0', .28, .85), gasb=('D9DBDA', .42, .15, .5), gasr=('C81E1E', .5), brass=('C79A3A', .3, .9), pipey=('F2B90F', .4), slabc=('A29E9A', .9), hoser=('E0621A', .5), signw=('F6F5F1', .5)).items(): M[k] = mat(k, *v)
    M['evl'] = mat('evl', 'F4FAFF', .3, 0, 0, 2.2); M['evt'] = mat('evt', 'E3121A', .3, 0, .6, .9)


def mesh_(V, F, m, sub=0):
    me = bpy.data.meshes.new('q'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('q', me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o
    for z in bpy.context.selected_objects: z.select_set(False)
    o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); fin(o, m, 0)
    if sub: d = o.modifiers.new('s', 'SUBSURF'); d.levels = d.render_levels = sub
    return o


def tube(P, r, m, n=12):
    o = []
    for a, b in zip(P, P[1:]):
        a, b = Vector(a), Vector(b); d = b - a; bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, vertices=n, location=(a + b) / 2); z = bpy.context.object; z.rotation_mode = 'QUATERNION'; z.rotation_quaternion = d.to_track_quat('Z', 'Y'); fin(z, m, 0); z.rotation_mode = 'QUATERNION'; o.append(z)
    return o + [ball(*p, r * 1.02, m) for p in P[1:-1]]


def lathe(P, x, y, m, n=40):
    V = [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n), z) for r, z in P for k in range(n)]
    return mesh_(V, [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(P) - 1) for k in range(n)], m)


def evwheel(x, s):
    r = .365; y = s * .80; c = y + s * .11; o = [cyl(x, y, r, r, .23, M['rub'], .05, (90, 0, 0), 48), cyl(x, c, r, r * .74, .03, M['evd'], .01, (90, 0, 0), 40), tor(x, c + s * .012, r, r * .74, .014, M['evs'], (90, 0, 0)), cyl(x, c + s * .03, r, .055, .04, M['evs'], .012, (90, 0, 0), 24)]
    for k in range(5):      # 5갈래 바람개비 휠
        a = 2 * math.pi * k / 5 + .3; ca, sa = math.cos(a), math.sin(a); q = [(.05, -.035), (.26, -.075), (.262, .06), (.05, .035)]; V = [(x + u * ca - v * sa, c + s * h, r + u * sa + v * ca) for h in (.014, .034) for u, v in q]
        o.append(mesh_(V, [(0, 1, 2, 3), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], M['evs']))
    return o


def ev():
    # 몸통: 앞뒤로 자른 단면을 이어 매끈하게
    ST_ = [(-2.14, .66, .30, .78), (-2.11, .78, .25, .86), (-1.96, .875, .22, .93), (-1.62, .905, .21, .965), (-1.15, .915, .21, 1.0), (-.80, .915, .21, 1.02), (0, .915, .21, 1.05), (.9, .915, .21, 1.08), (1.6, .905, .22, 1.10), (1.93, .87, .25, 1.10), (2.06, .80, .32, 1.05), (2.10, .66, .42, .92)]
    V = []; F = []; n = 14
    for x, w, b, t in ST_:
        h = t - b; half = [(0, b), (w * .80, b), (w * .955, b + h * .16), (w, b + h * .48), (w * .985, b + h * .80), (w * .90, t - .01), (w * .5, t + .03)]
        ring = half + [(0, t + .04)] + [(-u, z) for u, z in half[:0:-1]]; V += [(x, u, z) for u, z in ring]
    n = len(V) // len(ST_); F = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(ST_) - 1) for k in range(n)] + [tuple(range(n)), tuple(range((len(ST_) - 1) * n, len(ST_) * n))]
    o = [mesh_(V, F, M['evw'], 2)]
    # 유리 온실 + 흰 지붕 · 기둥
    def ring(z, off=0):
        k = (z - 1.0) / .60; q = lambda a, b, c: a + (b - a) * k + c * math.sin(math.pi * k) * .5; x0, x1, w = q(-1.12, -.06, -.05), q(2.0, 1.62, .10), q(.865, .655, .05); return x0 - off, x1 + off, w + off
    def pt(z, x, s, off=0): x0, x1, w = ring(z, off); cx, hx = (x0 + x1) / 2, (x1 - x0) / 2; u = max(-1, min(1, (x - cx) / hx)); return (x, s * w * (1 - abs(u) ** 6) ** (1 / 6), z)
    N_, Z = 56, [.98, 1.08, 1.18, 1.28, 1.38, 1.48, 1.56]; V = []
    for z in Z:
        x0, x1, w = ring(z); cx, hx = (x0 + x1) / 2, (x1 - x0) / 2
        for k in range(N_): a = 2 * math.pi * k / N_; ca, sa = math.cos(a), math.sin(a); V.append((cx + hx * math.copysign(abs(ca) ** (1 / 3), ca), w * math.copysign(abs(sa) ** (1 / 3), sa), z))
    o.append(mesh_(V, [(i * N_ + k, i * N_ + (k + 1) % N_, (i + 1) * N_ + (k + 1) % N_, (i + 1) * N_ + k) for i in range(len(Z) - 1) for k in range(N_)], M['evg']))
    V = []
    for z, dx, dw in ((1.535, .035, .03), (1.60, .0, .0), (1.645, -.12, -.10), (1.665, -.38, -.30)):      # 지붕: 가장자리가 둥근 판
        x0, x1, w = ring(1.545); x0 -= dx; x1 += dx + (.10 if dx >= 0 else 0); w += dw; cx, hx = (x0 + x1) / 2, (x1 - x0) / 2
        for k in range(N_): a = 2 * math.pi * k / N_; ca, sa = math.cos(a), math.sin(a); V.append((cx + hx * math.copysign(abs(ca) ** (1 / 3), ca), w * math.copysign(abs(sa) ** (1 / 3), sa), z))
    o.append(mesh_(V, [(i * N_ + k, i * N_ + (k + 1) % N_, (i + 1) * N_ + (k + 1) % N_, (i + 1) * N_ + k) for i in range(3) for k in range(N_)] + [tuple(range(N_)), tuple(range(3 * N_, 4 * N_))], M['evw']))
    for i in range(-2, 3): o.append(box(.82, i * .2, 1.664 - abs(i) * .003, 1.2, .012, .012, M['evs'], .003))
    for s in (-1, 1):
        ap = [pt(z, ring(z)[0] + .16, s, .012) for z in (1.0, 1.15, 1.3, 1.45, 1.55)]; o += tube(ap, .032, M['evw'])      # 앞 기둥
        for xa, xb, m, f in ((.36, .46, 'evk', .016), (1.30, 1.55, 'evw', .014)):      # 가운데(검정) · 뒤(흰색) 기둥
            z_ = [1.0, 1.14, 1.28, 1.42, 1.55]; V = [pt(z, x - (z - 1) * (.22 if xa > 1 else .04), s, f) for z in z_ for x in (xa, (xa + xb) / 2, xb)]; o.append(mesh_(V, [(i * 3 + k, i * 3 + k + 1, i * 3 + k + 4, i * 3 + k + 3) for i in range(4) for k in range(2)], M[m]))
        o += tube([(-1.02, s * .875, 1.03), (.3, s * .905, 1.065), (1.55, s * .895, 1.095)], .012, M['evk'])                 # 창 아래 검은 선
        o += [box(-.96, s * .955, 1.12, .20, .19, .13, M['evw'], .055, (0, 0, s * 8)), box(-.965, s * .95, 1.07, .18, .17, .04, M['evk'], .015)]                      # 옆거울
        for x in (.41, 1.36): o.append(box(x, s * .921, .70, .009, .008, .62, M['evd'], .002))
        o.append(box(-.72, s * .921, .70, .009, .008, .58, M['evd'], .002))
        for x in (.22, 1.17): o.append(box(x, s * .932, .90, .17, .03, .032, M['evs'], .012))
        if s < 0: o.append(box(-.96, s * .917, .74, .17, .012, .17, M['evd'], .05)); o.append(box(-.96, s * .920, .74, .155, .012, .155, M['evw'], .045))      # 충전구
        o.append(box(.02, s * .895, .235, 1.95, .07, .10, M['evk'], .03))
        for x in (-1.30, 1.32): o += [cyl(x, s * .86, .425, .415, .125, M['evk'], .02, (90, 0, 0), 48)] + evwheel(x, s)
        # 앞등(ㄴ자 주간등) · 세로 주행등 · 뒤등
        o += [box(-1.985, s * .675, .80, .20, .38, .14, M['evk'], .045, (0, 14, s * 30)), box(-2.078, s * .655, .752, .05, .30, .020, M['evl'], .008, (0, 0, s * 30)), box(-1.988, s * .815, .785, .05, .018, .075, M['evl'], .008, (0, 0, s * 30)), box(-2.088, s * .61, .815, .04, .065, .045, M['evl'], .016, (0, 0, s * 28)), box(-2.035, s * .715, .815, .04, .065, .045, M['evl'], .016, (0, 0, s * 32)),
              box(-2.080, s * .712, .50, .07, .062, .23, M['evk'], .025, (0, 0, s * 32)), box(-2.109, s * .705, .50, .04, .030, .185, M['evl'], .014, (0, 0, s * 26)),
              box(2.00, s * .74, .92, .16, .22, .27, M['evt'], .05, (0, -10, -s * 20)), box(2.055, s * .73, .92, .08, .13, .045, M['evl'], .012, (0, -10, -s * 20))]
    # 앞: 검은 아랫막이 · 하늘색 번호판. 뒤: 유리 · 번호판
    o += [box(-2.10, 0, .335, .12, 1.10, .13, M['evk'], .045)] + [box(-2.163, 0, .30 + .035 * i, .012, .96, .01, M['evd'], .002) for i in range(3)]
    for x, d in ((-2.158, -1), (2.115, 1)):
        z = .50 if d < 0 else .66; o += [box(x, 0, z, .03, .56, .135, M['evk'], .012), box(x + d * .012, 0, z, .02, .53, .112, M['evp'], .008), text('12가 3456', x + d * .025, 0, z - .002, .098, M['evk'], (90, 0, 90 * d), 0, .003)]
    o += [box(1.70, 0, 1.60, .22, .98, .04, M['evw'], .018), box(2.03, 0, .34, .14, 1.2, .15, M['evk'], .05)] + tube([(-1.10, -.42, 1.065), (-.86, .18, 1.17)], .011, M['evk']) + tube([(-1.10, .22, 1.065), (-.90, .62, 1.13)], .011, M['evk'])
    o.append(poly([(1.36, 1.65), (1.50, 1.745), (1.53, 1.65)], .03, M['evw'], bev=.012))
    return join(o, 'ev')


def lpg(k=1.0):
    """벽에 기대 세운 LPG 용기 3개(밝은 회색 · 빨간 LPG 글자) + 사슬 · 조정기 · 노란 배관 · 화기엄금 표지. k = 크기"""
    o = [box(0, .52, .05, 2.6, 1.0, .10, M['slabc'], .03)]; R0 = .20
    for i in (-1, 0, 1):
        x, y, b = i * .72, .50, .10; H = 1.12
        o += [lathe([(0, b + .05), (R0 * .8, b + .05), (R0 * .84, b), (R0 * .88, b), (R0 * .88, b + .10), (R0 * .97, b + .15), (R0, b + .22), (R0, b + H - .16), (R0 * .96, b + H - .08), (R0 * .80, b + H), (R0 * .45, b + H + .05), (0, b + H + .06)], x, y, M['gasb'])]
        o += [tor(x, y, b + .24, R0 + .002, .008, M['evs']), tor(x, y, b + H - .20, R0 + .002, .008, M['evs'])]
        V = []; n = 30      # 밸브 보호 고리(앞이 트임)
        for z in (b + H - .01, b + H + .20): V += [(x + R0 * .62 * math.cos(math.radians(120 + 300 * q / n)), y + R0 * .62 * math.sin(math.radians(120 + 300 * q / n)), z) for q in range(n + 1)]
        c = mesh_(V, [(q, q + 1, q + n + 2, q + n + 1) for q in range(n)], M['gasb']); d = c.modifiers.new('t', 'SOLIDIFY'); d.thickness = .016; o.append(c)
        o += [cyl(x, y, b + H + .09, .032, .11, M['brass'], .008, v=20), cyl(x, y, b + H + .165, .05, .03, M['evk'], .01, v=20), text('LPG', x, y + R0 + .004, b + .72, .20, M['gasr'], (90, 0, 180), 0, .004), box(x, y + R0 - .004, b + .50, .17, .02, .035, M['gasr'], .003)]
        o += tube([(x, y, b + H + .09), (x, .30, b + H + .20), (x, .10, b + H + .40)], .017, M['hoser'])
        o += tube([(x - .22, y + R0 + .012, b + .86), (x + .22, y + R0 + .012, b + .86)], .010, M['evs'], 8)      # 넘어짐 방지 사슬
    zp = .10 + 1.12 + .40; o += tube([(-.95, .10, zp), (1.02, .10, zp), (1.02, .10, 3.35), (1.02, -.05, 3.35)], .030, M['pipey']) + [cyl(1.02, .12, zp + .42, .10, .09, M['evs'], .02, (90, 0, 0), 30), box(1.02, .14, zp + .42, .24, .06, .07, M['evs'], .02), box(1.02, .15, zp + .95, .30, .24, .36, M['evs'], .03), box(1.02, .275, zp + 1.0, .20, .01, .12, M['signw'], .003)]
    o += tube([(-1.08, .06, .96), (-1.08, .72, .96)], .02, M['evs']) + tube([(1.08, .06, .96), (1.08, .72, .96)], .02, M['evs']) + tube([(-1.08, .72, .96), (-.72, .712, .96)], .010, M['evs'], 8) + tube([(.72, .712, .96), (1.08, .72, .96)], .010, M['evs'], 8)
    o += [box(-.14, .03, 2.14, 1.26, .04, .42, M['signw'], .02), box(-.14, .052, 2.14, 1.20, .012, .36, M['gasr'], .01), text('화기엄금', -.14, .062, 2.13, .27, M['signw'], (90, 0, 180), 0, .004)]
    me = join(o, 'lpg')
    if k != 1: me.transform(__import__('mathutils').Matrix.Scale(k, 4))
    return me
