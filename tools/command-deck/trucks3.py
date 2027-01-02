"""소방차 3판(2027-01-02 사용자 요청 「17~18쪽 출동차량을 미니어처 레퍼런스에 맞추기」). 기준: 「입체 미니어처 그림체」 7 · 8 · 9 · 10쪽.
trucks2.py 다음에 TR3=1 일 때 불러 쓴다. 바꾸는 것: 밝은 주황 · 네모난 전조등 · 은테 그릴 · 둥근 경광등 · 지휘차 넓은 흰 띠와 큰 119(빗금 없음) · 구조공작차 접힌 크레인. 구조버스는 사용자가 정한 주황 중형 그대로."""
_T2 = open(HH + '/trucks2.py', encoding='utf8').read() if 'HH' in globals() else open(H_ + '/trucks2.py', encoding='utf8').read()
def _cut(a, b): i = _T2.index(a); return _T2[i:_T2.index(b, i)]
def _sub(t, *R):
    for a, b in R: assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
    return t
exec(_cut('def tmats2():', 'tmats2()\n').replace('E2470F', 'F0650F').replace('B3121F', 'BC1A26').replace("lens=('8E9CA8', .06, .35, 1)", "lens=('C9D2DA', .07, .25, 1)")); tmats2()
M['grd'] = mat('grd', '23262A', .45, .2); GRD = [0]; M['grl'] = mat('grl', '4B5157', .35, .5); M['lbf'] = mat('lbf', 'B40F16', .12, 0, 1)
def lightbar(q, x, z, w=1.70, d=.30, m='lbar2'):
    """둥근 경광등: 낮은 검은 받침 · 통통한 붉은 덮개 둘 · 가운데 흰 부분"""
    H = .215; [q.box(x, sy * w * .30, z + .005, d * .55, .16, .09, 'blk') for sy in (-1, 1)]; q.box(x, 0, z + .055, d * .92, w * .94, .035, 'blk'); n = 10
    ov = [(.5 * d * math.copysign(abs(math.cos(t)) ** .75, math.cos(t)), H * abs(math.sin(t)) ** .70) for t in [math.pi * i / (2 * n) for i in range(2 * n + 1)]]; k = len(ov)
    for a, b, mm in ((-.5, -.115, m), (.115, .5, m), (-.110, .110, 'lbw')):
        y0, y1 = a * w, b * w; r = .11; e = lambda t: (r * (1 - math.cos(t)), .35 + .65 * math.sin(t)); cap = [e(math.pi / 2 * i / 6) for i in range(7)]
        ys = ([(y0 + o, f) for o, f in cap] if a == -.5 else [(y0, .97), (y0 + .012, 1)]) + ([(y1 - o, f) for o, f in cap[::-1]] if b == .5 else [(y1 - .012, 1), (y1, .97)])
        q.raw([(x + px * f, yy, z + .07 + pz * f) for yy, f in ys for px, pz in ov], [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(len(ys) - 1) for j in range(k - 1)] + [tuple(range(k))[::-1], tuple((len(ys) - 1) * k + j for j in range(k))], mm)
        if mm == m: [q.tube((x - .5 * d * .93, yy, z + .09), (x - .5 * d * .93, yy, z + .075 + H * .62), .007, 'lbf', 6) for yy in np.linspace(y0 + .16, y1 - .16, 4)]
# ── 운전실: 네모난 전조등 · 은테 그릴 · 차체색 범퍼 안개등
_c = _cut('def cabT(', 'def body(')
_hz = "_poly(aY + .50 * np.maximum(X - fx(Z), 0), Z, [(.675, .865), (.690, 1.085), (.765, 1.200), (1.225, 1.235), (1.300, 1.180), (1.285, .865)])"
_c = _sub(_c, ("_rr(aY + .55 * np.maximum(X - fx(Z), 0), Z, .965, 1.00, .235, .125, .05), 9); return gl, gp, gr, hl_", _hz + " - .004, 9); return gl, gp, gr, hl_"),
    ("_rr(Y, Z, 0, 1.075, .66, .135, .05)", "_rr(Y, Z, 0, 1.055, .635, .150, .05)"),
    ("zones(p)[2], zones(p)[3])", "zones(p)[2], zones(p)[3])"),
    ("[rm.box(x0 + .012, 0, .985 + .060 * i, .030, 1.24, .024, 'fend') for i in range(4)]; q.box(x0 - .010, 0, 1.225 - .30 + .0, .016, 1.30, .014, 'chr')", "_face()"))
i0 = _c.index("        for y_, r_ in ((.845, .078)"); i1 = _c.index("        q.tube((x0 + .16, s * 1.165", i0); _c = _c[:i0] + _c[i1:]
_c = _sub(_c, ("    rm = MB()\n" if "    rm = MB()\n" in _c else "; rm = MB()\n", """; rm = MB()
    def base(p):      # 앞얼굴 겉면까지의 거리(전조등 · 그릴 테가 겉면을 따라 붙게)
        X, Y, Z = p; aY = np.abs(Y); g2 = _poly(X, Z, prof); wz = W / 2 - .055 * np.maximum(0, Z - 1.55) / 1.3; u, v = fx(Z).astype(np.float32) + .27 - X, aY - (wz - .27); pl = np.where((u > 0) & (v > 0), np.sqrt(u * u + v * v) - .27, np.maximum(u, v) - .27); f = np.maximum(g2, pl); h = np.maximum(.085 - np.abs(g2 - pl), 0) / .085; return f + h * h * .085 * .25
    def _face():
        uu = lambda p: np.abs(p[1]) + .50 * np.maximum(p[0] - fx(p[2]), 0); hz = lambda o: (lambda p: _poly(uu(p), p[2], [(.675, .865), (.690, 1.085), (.765, 1.200), (1.225, 1.235), (1.300, 1.180), (1.285, .865)]) + o); L0, L1 = (x0 - .07, -W / 2 - .05, .80), (x0 + .42, W / 2 + .05, 1.30)
        _patch(base, lambda p: np.maximum(hz(-.004)(p), -hz(.016)(p)), .012, 'chr', L0, L1); _patch(base, hz(.016), .006, 'lens', L0, L1)
        for cy, cz, hx, hy, m_ in ((.845, 1.060, .105, .070, 'hlam'), (1.075, 1.085, .085, .062, 'hlam')): _patch(base, lambda p: np.abs(_rr(uu(p), p[2], cy, cz, hx + .012, hy + .012, .03)) - .010, .014, 'grl', L0, L1); _patch(base, lambda p: _rr(uu(p), p[2], cy, cz, hx, hy, .025), .012, m_, L0, L1)
        _patch(base, lambda p: np.maximum(hz(.022)(p), np.abs(p[2] - .915) - .028), .012, 'amb', L0, L1)
        _patch(base, lambda p: np.maximum(_rr(p[1], p[2], 0, 1.055, .640, .155, .05), -_rr(p[1], p[2], 0, 1.055, .610, .126, .035)), .016, 'fend' if GRD[0] else 'chr', L0, L1); _patch(base, lambda p: np.maximum(_rr(p[1], p[2], 0, 1.055, .615, .130, .035), np.abs((p[2] - 1.055) % .062 - .031) - .017), .004, 'grd' if GRD[0] else 'grl', L0, L1); _patch(base, lambda p: np.maximum(_rr(p[1], p[2], 0, 1.055, .615, .130, .035), np.abs(p[2] - 1.055) - (.006 if GRD[0] else .014)), .012, 'grd' if GRD[0] else 'chr', L0, L1)
"""))
exec(_c)
# ── 몸통: 바둑 띠를 한 뼘 넓게, 옆면 119 를 크게(레퍼런스 비율). 물탱크 · 구조공작차 그릴은 검은색
exec(_sub(_cut('def body(', 'def fin_('), ("z1 - .285, .125, 2)", "z1 - .345, .155, 2)"), ("zt = z1 - .36", "zt = z1 - .42"), ("min(1.05, (zt - zb) * 1.05, (u1 - u0) * .5)", "min(1.15, (zt - zb) * 1.35, (u1 - u0) * .58)")))
_tk0 = tankT
def tankT(): GRD[0] = 1; o = _tk0(); GRD[0] = 0; return o
# ── 지휘차: 넓은 흰 띠 · 큰 119 · 빗금과 지붕 난간 없음 · 지붕 가운데 낮은 검은 상자
_d = _cut('def cmdT(', 'def lifeT('); _bd = "[(-2.10, .965), (-1.25, 1.07), (2.9, 1.07), (2.9, .76), (-1.05, .72), (-1.30, .78)]"; assert _d.count(_bd) == 2
i0 = _d.index("        X, Y, Z = p; b = np.minimum(_poly(X, Z, [(-2.10"); i1 = _d.index("return np.where((np.abs(Y) > W - .20)", i0)
_d = _d[:i0] + "        X, Y, Z = p; b = _poly(X, Z, [(-2.02, .935), (-1.30, 1.075), (2.9, 1.095), (2.9, .720), (1.95, .735), (1.48, .865), (1.00, .735), (-1.06, .690), (-1.20, .815), (-1.50, .880)]); b = np.minimum(b, np.where((X > -1.06) & (X < 1.0), np.abs(Z - .645) - .011, 9)); " + _d[i1:]
i0 = _d.index("        q.tube((.05, s * .66, 1.965)"); i1 = _d.index("    for y in (-.52, .10)", i0); _d = _d[:i0] + _d[i1:]
i0 = _d.index("(rm.box(1.02, 0, 2.12"); i1 = _d.index(" if board else None", i0); _d = _d[:i0] + "(rm.box(.98, 0, 1.895, 1.02, .78, .035, 'blk'), rm.box(1.02, 0, 2.005, .62, .46, .200, 'fend'), q.box(.705, 0, 2.005, .008, .36, .11, 'rub'))" + _d[i1:]
_d = _sub(_d, ("s * (W + .008), .915, .40, M['redP']", "s * (W + .008), .905, .56, M['redP']"), ("text('119', .62,", "text('119', .56,"),
    ("((.68, .775, .068, 'hlam'), (.87, .800, .060, 'hlam'), (1.06, .845, .038, 'amb'))", "((.70, .770, .060, 'hlam'), (.865, .805, .050, 'hlam'), (1.06, .855, .034, 'amb'))"),
    ("_rr(p[1], p[2], 0, .745, .395, .110, .04), np.minimum(np.abs((p[2] - .745) % .072 - .036) - .011, -_rr(p[1], p[2], 0, .745, .368, .085, .03)))", "_rr(p[1], p[2], 0, .755, .450, .135, .06), np.minimum(np.abs((p[2] - .755) % .066 - .033) - .010, -_rr(p[1], p[2], 0, .755, .420, .106, .045)))"),
    ("_rr(Y, Z, 0, .745, .40, .115, .05)", "_rr(Y, Z, 0, .755, .455, .140, .06)"), ("(-2.66, -.45, .60), (-2.2, .45, .90)", "(-2.66, -.50, .58), (-2.2, .50, .93)"), ("[(.47, .66), (.52, .83), (.80, .915)", "[(.50, .655), (.545, .84), (.80, .925)"))
# 지휘차 뒤: 흰 띠가 뒷문까지 이어지고 붉은 119, 세 칸 등(붉은 · 호박 · 흰), 손잡이 · 닦개 · 높은 정지등
_d = _sub(_d, ("(np.abs(Y) > W - .20) & (X < 2.44)", "(np.abs(Y) > W - .20) | (X > 2.30)"), ("    lightbar(q, -.05, 1.915, 1.30, .26);", "    _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .83, 1.215, .068, .032, .02), .013, 'amb', (2.30, -1.0, 1.16), (2.62, 1.0, 1.28)); _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .83, .845, .068, .032, .02), .013, 'whiteP', (2.30, -1.0, .79), (2.62, 1.0, .90)); q.box(2.515, 0, .705, .03, .46, .034, 'chr'); q.box(2.44, 0, 1.765, .03, .34, .035, 'redP'); q.tube((2.53, .05, 1.20), (2.475, .42, 1.34), .010, 'blk', 8); q.box(2.52, 0, 1.19, .03, .07, .05, 'blk'); [q.box(2.505, e * .62, .43, .02, .16, .05, 'redP') for e in (-1, 1)]; lightbar(q, -.05, 1.915, 1.30, .26);"))
i0 = _d.index("s * (W + .008), .905, .56, M['redP']"); i1 = _d.index("))", i0) + 1; i1 = _d.index(")", i0 + 30) ; j = _d.index("\n", i0); _d = _d[:j] + "\n    o.append(text('119', 2.512, 0, .935, .36, M['redP'], (90, 0, 90), .28, .004))" + _d[j:]
exec(_d)
# ── 구조공작차: 한 줄 반 운전실(앞 바둑 띠 없음) · 셔터 세 칸 · 뒤 크레인은 위로 접혀 뒤로 뻗는다
def rescT():
    q, sh = MB(), MB(); GRD[0] = 1; cabT(q, sh, -4.3, 2.08, band=None); GRD[0] = 0; a, b = -2.18, 4.0; T = body(q, sh, a, b, 2.52, (2.30,), 'orB', 'orD', ((-2.02, -.34, .80, 0), (-.18, 1.84, 1.30, 1), (2.02, 3.84, 1.36, 0)), 'chk'); T = [(s, x, y, z, .92) for s, x, y, z, k in T]
    for s in (-1, 1): y = s * (CW - .04) / 2; shutter(q, .62, 1.50, y, s, .70, 1.16); q.box(1.06, y - s * .004, .93, .94, .012, .52, 'blk'); shutter(q, 3.12, 3.84, y, s, .78, 1.20); q.box(3.48, y - s * .004, .99, .78, .012, .48, 'blk')
    q.box(-4.42, 0, .70, .26, .66, .22, 'fend'); [q.box(-4.47, e * .30, .74, .26, .06, .24, 'grl') for e in (-1, 1)]; q.tube((-4.52, -.27, .76), (-4.52, .27, .76), .095, 'chr', 20); [q.tube((-4.52, -.24 + .06 * i, .76), (-4.52, -.20 + .06 * i, .76), .104, 'galvd', 20) for i in range(8)]; q.pipe([(-4.62, 0, .68), (-4.66, 0, .52), (-4.60, 0, .44), (-4.55, 0, .50)], .026, 'redP', 10)
    q.box(-.2, 0, 2.70, 2.9, 1.25, .26, 'galvd'); q.box(-.2, 0, 2.84, 2.96, 1.30, .03, 'alu'); [q.box(-2.0, e * .55, 2.64, .30, .7, .16, 'alu') for e in (-1, 1)]; [q.pipe([(x - .09, e * 1.02, 2.62), (x - .09, e * 1.02, 2.78), (x, e * 1.02, 2.86), (x + .09, e * 1.02, 2.78), (x + .09, e * 1.02, 2.62)], .024, 'alu', 10) for x in (-1.9, 1.5) for e in (-1, 1)]
    def arm(p0, p1, w, h0, h1, m):
        A, B = Vector(p0), Vector(p1); u = (B - A).normalized(); n = Vector((-u.z, 0, u.x)); q.raw([c + n * e * h + Vector((0, f * w, 0)) for c, h in ((A, h0), (B, h1)) for e, f in ((-1, -1), (-1, 1), (1, 1), (1, -1))], [(0, 1, 2, 3)[::-1], (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m)
    q.box(2.95, 0, 2.62, 1.05, 1.20, .18, 'blk'); q.tube((2.75, 0, 2.68), (2.75, 0, 3.02), .25, 'blk', 26); arm((2.66, 0, 2.98), (2.72, 0, 3.34), .17, .17, .15, 'fend'); arm((2.66, 0, 3.26), (3.95, 0, 3.72), .145, .175, .145, 'orB'); arm((3.10, 0, 3.47), (3.62, 0, 3.66), .175, .11, .10, 'orD'); [q.tube((x, -.20, z), (x, .20, z), r, m, 20) for x, z, r, m in ((2.70, 3.28, .12, 'blk'), (3.92, 3.71, .12, 'blk'), (3.25, 3.48, .07, 'amb'), (3.60, 3.60, .07, 'amb'))]; q.tube((2.92, 0, 2.98), (3.66, 0, 3.46), .060, 'blk', 16); q.tube((3.40, 0, 3.29), (3.72, 0, 3.50), .036, 'chr', 14)
    arm((3.94, 0, 3.74), (4.34, 0, 3.66), .12, .13, .10, 'fend'); arm((4.32, 0, 3.72), (4.36, 0, 3.26), .11, .10, .08, 'blk'); [q.pipe([(2.60, e * .10, 3.06), (2.42, e * .12, 3.30), (2.56, e * .12, 3.52), (2.84, e * .10, 3.44)], .028, 'blk', 10) for e in (-1, 1)]; q.tube((4.36, 0, 3.26), (4.36, 0, 3.06), .016, 'chr', 8); q.pipe([(4.36, 0, 3.06), (4.44, 0, 2.98), (4.42, 0, 2.86), (4.33, 0, 2.84), (4.28, 0, 2.90)], .034, 'redP', 10)
    return fin_(q, sh, T, 'resc', ((4.075, 0, 1.66, .55, (90, 0, 90), 'redP'),))
def lineup3():
    k = E('ONE', 'pump'); me = dict(pump=pumpT, resc=rescT, tank=tankT, bus=busT, cmd=cmdT)[k](); put(me, 0, 0, 0, 0); L = dict(cmd=5.1, bus=7, pump=8.4, resc=8.6, tank=10)[k]; D = L / 8.4; return ((11.5 if E('REAR') else -10.8) * D, (-7.6 if E('REAR') else -11.6) * D, (4.6 if E('REAR') else 6.6) * D), (-.1, 0, 1.25), 40

def glow3(k=.11):      # 해 진 뒤 그늘에서도 주황 · 빨강이 죽지 않게 도장면만 살짝 밝힌다(레퍼런스 차체색에 맞춤)
    n_ = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or not __import__('re').match(r'(pump|resc|bus|tank|cmd)', o.data.name): continue
        for m in o.data.materials:
            p = m and m.use_nodes and m.node_tree.nodes.get('Principled BSDF')
            if not p or m.name in n_ or not m.name.startswith(('orB', 'orD', 'cab', 'rdB', 'rdD', 'redP', 'whiteP', 'yelP', 'shu', 'cmd')): continue
            n_.append(m.name); b, e = p.inputs['Base Color'], p.inputs['Emission Color']
            if p.inputs['Emission Strength'].default_value > .01: continue
            if b.is_linked: m.node_tree.links.new(b.links[0].from_socket, e)
            else: e.default_value = b.default_value
            p.inputs['Emission Strength'].default_value = k
    print('도장', n_, sorted({m.name for o in bpy.data.objects if o.type == 'MESH' and o.data.name.startswith(('cmd', 'pump')) for m in o.data.materials if m}), flush=True)
