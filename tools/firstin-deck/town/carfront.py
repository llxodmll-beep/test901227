"""주차 차량의 앞모습(2026-12-28 사용자 요청 「주정차 차량들 실제 차량처럼」).
cars3d.py 의 차는 운전실 영상용이라 뒤만 자세했다 — 드론이 앞을 내려다보는 21쪽에서는 앞유리 · 보닛 · 전조등 · 그릴이 없어 상자처럼 보였다.
cars3d.py 가 정의된 뒤 exec 로 읽는다. 앞 = +X(만드는 자리 기준). front(이름, 몸색) → 더할 조각들"""
for k, *v in (('hlg', 'DDE4EE', .10, .25, .9, .10), ('drl', 'F2F6FB', .2, 0, .4, .35), ('grl', '0C0E12', .35), ('dash', '1B1E26', .7), ('sun', '0B1220', .06, 0, .9), ('sticker', 'E9EDF2', .5), ('stk2', 'D8433B', .5)): M[k] = mat(k, *v)
def pane(pts, m, t=.02, bev=.0):
    """앞에서 본 네 귀 판(x, y, z 네 점 이상) — 두께 t 만큼 바깥으로"""
    P = [Vector(p) for p in pts]; n = (P[1] - P[0]).cross(P[2] - P[1]).normalized(); n = n if n.x > 0 or (abs(n.x) < 1e-3 and n.z > 0) else -n; q = P + [p + n * t for p in P]; k = len(P); F_ = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, (i + 1) % k, (i + 1) % k + k, i + k) for i in range(k)]
    me = bpy.data.meshes.new('p'); me.from_pydata([tuple(p) for p in q], [], F_); me.validate(); me.materials.append(M[m]); o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = .8
    return o
def lerp(a, b, u): return a + (b - a) * u
def shield(base, topp, hb, ht, m='glass'):
    """앞유리: 아래(base) · 위(topp) 자리와 반너비. 검은 테 + 유리 + 비친 하늘 줄 + 대시보드 + 와이퍼 + 룸미러 + 스티커"""
    (bx, bz), (tx, tz) = base, topp; L = math.hypot(tx - bx, tz - bz); nx, nz = (tz - bz) / L, -(tx - bx) / L; at = lambda u, y, d=0: (lerp(bx, tx, u) + nx * d, y, lerp(bz, tz, u) + nz * d); h = lambda u: lerp(hb, ht, u)
    def q(u0, u1, s0, s1, d, m_, t=.012): return pane([at(u0, h(u0) * s0, d), at(u0, h(u0) * s1, d), at(u1, h(u1) * s1, d), at(u1, h(u1) * s0, d)], m_, t)
    o = [q(.0, 1.0, -1, 1, .004, 'grl', .010), q(.05, .95, -.955, .955, .012, m, .012), q(.05, .20, -.93, .93, .0255, 'dash', .002)]
    o += [q(.60, .64, -.10, .10, .026, 'dash', .02), q(.80, .90, .60, .74, .026, 'sticker', .002), q(.24, .30, -.86, -.80, .026, 'stk2', .002)]      # 룸미러 · 검사 스티커
    for y0, y1 in ((.62, -.02), (.02, -.66)): o += [rod(at(.03, hb * y0, .035), at(.34, hb * y1, .035), .012, M['trim']), rod(at(.02, hb * y0, .03), at(.06, hb * y0, .04), .02, M['trim'])]      # 와이퍼
    return o
def eye(x, y, z, w, h, s, slant=0, m='hlg'):
    """전조등: 검은 하우징 + 둥근 렌즈 둘 + 주간등 줄 + 주황 깜빡이"""
    r = (0, slant, 0); o = [box(x, y, z, .10, w + .03, h + .03, M['grl'], .03, r), box(x + .025, y, z, .09, w, h, M['fuel'], .03, r)]
    o += [cyl(x + .066, y + k * w * .24, z - .005, h * .34, .03, M[m], .01, (0, 90 + slant, 0), 22) for k in (-1, 1)] + [box(x + .062, y, z + h * .40, .03, w * .94, h * .12, M['drl'], .006, r), box(x + .045, y + s * (w / 2 + .01), z - .01, .10, .05, h * .7, M['sg'], .015, r)]
    return o
def nose(x, z0, z1, W, m, bars=4, n='38다 4127', badge=True, wide=.62):
    """그릴 · 범퍼 흡기구 · 안개등 · 번호판 · 엠블럼. x = 앞 끝, z0~z1 = 그릴 높이"""
    zc, h = (z0 + z1) / 2, z1 - z0; w = W * wide; o = [box(x, 0, zc, .07, w + .06, h + .05, M['chrome'], .03), box(x + .012, 0, zc, .07, w, h, M['grl'], .025)] + [box(x + .046, 0, z0 + h * (i + .5) / bars, .016, w * .97, .014, M['chrome'], .004) for i in range(bars)]
    if badge: o += [cyl(x + .062, 0, zc, h * .34, .02, M['chrome'], .008, (0, 90, 0), 26), cyl(x + .074, 0, zc, h * .22, .012, M['trim'], .004, (0, 90, 0), 26)]
    zl = z0 - .17; o += [box(x + .005, 0, zl, .08, W * .70, .13, M['grl'], .03)] + [box(x + .05, 0, zl + d, .012, W * .68, .012, M['trim'], .003) for d in (-.03, .03)]
    for s in (-1, 1): o += [box(x - .015, s * W * .415, zl, .09, .19, .13, M['trim'], .03), cyl(x + .035, s * W * .415, zl, .045, .03, M['hlg'], .01, (0, 90, 0), 18)]
    pz = z0 - .055; o += [box(x + .050, 0, pz, .02, .56, .15, M['trim'], .01), box(x + .064, 0, pz, .016, .52, .12, M['plt'], .01), text(n, x + .076, 0, pz, .085, M['trim'], (90, 0, 90), 0, .002)]
    return o
def hood(b, e, hb, he, m):
    """보닛: 틈 · 가운데 주름 둘 · 워셔 노즐. b = 앞유리 밑, e = 앞 끝"""
    (bx, bz), (ex, ez) = b, e; at = lambda u, y, d=.0: (lerp(bx, ex, u), y, lerp(bz, ez, u) + d); w = lambda u: lerp(hb, he, u)
    o = [pane([at(-.02, -hb, .004), at(-.02, hb, .004), at(.07, hb, .004), at(.07, -hb, .004)], 'grl', .012)]      # 앞유리 밑 검은 덮개
    for s in (-1, 1):
        o += [rod(at(.07, s * w(.07) * .93, .004), at(.97, s * w(.97) * .86, .0), .007, M['trim']), rod(at(.10, s * w(.1) * .46, -.002), at(.94, s * w(.94) * .34, -.004), .022, M[m]), cyl(*at(.14, s * .28, .012), .018, .014, M['trim'], .004)]
    return o + [rod(at(.965, -w(.97) * .86, .0), at(.965, w(.97) * .86, .0), .007, M['trim'])]
def roof(x0, x1, z, W, sun=None, m=None):
    """지붕: 양옆 물받이 홈 + 선루프"""
    o = [box((x0 + x1) / 2, s * W * .405, z + .002, x1 - x0, .022, .012, M['trim'], .003) for s in (-1, 1)]
    if sun: a, b = sun; o += [box((a + b) / 2, 0, z + .004, b - a + .05, W * .56, .012, M['grl'], .02), box((a + b) / 2, 0, z + .010, b - a, W * .52, .012, M['sun'], .02)]
    return o
def arch(x, W, r): return [cyl(x, s * (W / 2 - .02), r + .02, r * 1.30, .055, M['trim'], .02, (90, 0, 0), 36) for s in (-1, 1)]
PLN = dict(pearl='38다 4127', wine='265로 9014', mint='17노 3358', taxi='31바 6720')
def fr_sedan(m, hatch=False, taxi=False):
    L = 2.02 if hatch else 2.3; W = 1.78; hx = L - .10; o = shield((1.13, 1.012), (.37, 1.458), .76, .665) + hood((1.15, 1.0), (hx, .82), .80, .78, m) + roof(-.55 if hatch else -1.0, .30, 1.462, W, None if taxi or hatch else (-.62, .10))
    o += nose(L - .035, .60, .74, W, m, 3 if hatch else 5, PLN.get(m, '38다 4127'), wide=.42 if hatch else .50)
    for s in (-1, 1): o += eye(L - .075, s * .64, .715, .36, .13 if hatch else .12, s, -14) + [box(.56, s * .985, 1.05, .10, .17, .10, M['grl'], .02), box(.55, s * 1.075, 1.06, .10, .02, .05, M['sg'], .006), box(1.36, s * .893, .74, .10, .012, .03, M['sg'], .004)]
    if taxi: o += [text('TAXI', -.128, 0, 1.58, .13, M['trim'], (90, 0, 90), 0, .003)] + [box(-.25, s * .55, 1.505, 1.0, .10, .010, M['boxw'], .003) for s in (-1, 1)]
    return o
def fr_suv(m):
    L = 2.28; W = 1.88; o = shield((1.13, 1.152), (.47, 1.748), .82, .70) + hood((1.15, 1.14), (L - .08, 1.0), .86, .84, m) + roof(-1.7, .38, 1.752, W, (-.75, .15)) + nose(L - .015, .74, .94, W, m, 5, '152머 7083', wide=.56)
    for s in (-1, 1): o += eye(L - .055, s * .73, .88, .32, .15, s, -10) + [box(L - .02, s * .55, .47, .06, .5, .05, M['chrome'], .015)]
    return o
def fr_van(m):
    L = 2.5; W = 1.9; o = shield((1.88, 1.215), (1.12, 1.905), .83, .70) + hood((1.9, 1.2), (L - .04, 1.02), .87, .85, m) + roof(-2.0, 1.02, 1.925, W) + nose(L - .012, .74, .93, W, m, 4, '71누 2946', wide=.50)
    for s in (-1, 1): o += eye(L - .045, s * .76, .90, .30, .20, s, -8)
    return o
def fr_cab(m, w, top, base, bot, n, name):
    """트럭 앞: 큰 앞유리 · 검은 띠(상호) · 전조등 · 범퍼"""
    (tx, tz), (bx, bz), (ex, ez) = top, base, bot; u = lambda z: lerp(bx, ex, (bz - z) / (bz - ez)); H = w / 2
    o = shield((lerp(bx, tx, .02), lerp(bz, tz, .02)), (lerp(bx, tx, .90), lerp(bz, tz, .90)), H * .95, H * .92)
    o += [pane([(u(1.18) + .0, -H * .94, 1.18), (u(1.18), H * .94, 1.18), (u(1.05), H * .94, 1.05), (u(1.05), -H * .94, 1.05)], 'grl', .02), text(name, u(1.115) + .032, 0, 1.115, .10, M['boxw'], (90, 0, 90), 0, .003)]
    x = u(.66) - .01; o += [box(x, 0, .60, .16, w * 1.01, .26, M['fuel'], .05), box(x + .07, 0, .55, .05, w * .5, .10, M['grl'], .02), box(x + .085, 0, .665, .02, .56, .13, M['plt'], .01), text(n, x + .098, 0, .665, .088, M['trim'], (90, 0, 90), 0, .002)]
    for s in (-1, 1): o += eye(u(.86) - .01, s * H * .74, .87, .32, .17, s, -6) + [cyl(x + .085, s * H * .72, .57, .05, .03, M['hlg'], .01, (0, 90, 0), 18), rod((bx - .10, s * H * 1.0, 1.30), (bx + .02, s * (H + .22), 1.55), .014, M['trim']), box(bx + .02, s * (H + .24), 1.62, .06, .20, .32, M['trim'], .03), box(bx - .015, s * (H + .24), 1.62, .012, .16, .27, M['fuel'], .01)]
    return o
def fr_cargo(): return fr_cab('blue', 1.7, (1.95, 1.98), (2.42, 1.22), (2.5, .5), '86바 5310', '1톤') + [box(1.45, 0, 1.985, .62, 1.30, .03, M['blue'], .02), box(1.86, 0, 2.02, .10, .9, .07, M['trim'], .02)] + [box(1.45, s * .74, 1.985, .8, .02, .012, M['trim'], .003) for s in (-1, 1)]
def fr_boxt():
    o = fr_cab('pearl', 1.78, (2.15, 2.02), (2.65, 1.26), (2.72, .5), '93사 1682', '택배') + [poly([(1.12, 2.04), (1.12, 2.66), (1.32, 2.62), (2.05, 2.10), (2.05, 2.04)], 1.50, M['pearl'], bev=.05), box(1.18, 0, 2.52, .30, 1.0, .34, M['fuel'], .04)] + [box(1.345, 0, 2.42 + i * .06, .03, .86, .016, M['grl'], .003) for i in range(5)]
    return o + [box(-.95, 0, 2.765, 3.96, .02, .010, M['fuel'], .002)] + [box(-2.6 + i * .66, 0, 2.765, .025, 1.86, .010, M['fuel'], .002) for i in range(6)] + [box(1.03, s * .80, 2.60, .03, .14, .07, M['sg'], .01) for s in (-1, 1)] + [text('택배', -.95, 0, 2.775, .62, M['navy'], (0, 0, 90), 0, .003)]
_ry0 = ry; FRONT = None
def ry(o):
    me = _ry0(o + (FRONT() if FRONT else []))
    if FRONT and ROUND: soften(me)
    return me
def soften(me):
    """승용차: 위에서 봤을 때 앞뒤가 둥글게 좁아지고 지붕 · 보닛이 살짝 볼록하게(각진 상자 느낌 빼기). 앞 = +Y 로 돌린 뒤의 모형"""
    import bmesh
    b = bmesh.new(); b.from_mesh(me); E_ = [e for e in b.edges if e.calc_length() > .42]; bmesh.ops.subdivide_edges(b, edges=E_, cuts=5, use_grid_fill=True); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4])
    L = max(abs(v.co.y) for v in b.verts); zt = max(v.co.z for v in b.verts)
    for v in b.verts:
        x, y, z = v.co; k = max(0, (abs(y) - L * .58) / (L * .42)); q = min(1.1, abs(x) / .9); v.co.x = x * (1 - .13 * k ** 2); v.co.y = y - (1 if y > 0 else -1) * .17 * k * q ** 2.4
        if z > .75: v.co.z = z - .045 * min(1, (z - .75) / .4) * q ** 2.2
    b.to_mesh(me); b.free(); me.update()
ROUND = False
def withf(mk, fr, rd):
    def g():
        global FRONT, ROUND; FRONT, ROUND = fr, rd; r = mk(); FRONT = None; return r
    return g
for n_, f_ in dict(cargo=fr_cargo, suv=lambda: fr_suv('navy'), boxt=fr_boxt, taxi=lambda: fr_sedan('taxi', taxi=True), van=lambda: fr_van('gray'), hatch=lambda: fr_sedan('wine', True), sedan=lambda: fr_sedan('pearl'), kei=lambda: fr_sedan('mint', True)).items(): V_[n_] = withf(V_[n_], f_, n_ not in ('cargo', 'boxt'))
