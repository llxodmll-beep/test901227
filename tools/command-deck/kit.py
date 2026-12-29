"""지휘대장 교안의 입체 공장지대 조각: 공장(골함석 벽 · 지붕) · 특수차 · 소품 · 대원. 단위 = m, 차는 -X 쪽이 앞(선착대장 동네의 parts.py 와 같다).
scene.py 가 불러 쓴다. 단독으로 쓰지 않는다."""
import os, sys, math, random, json
from mathutils import Vector, Matrix
class MB:
    """재질마다 점 · 면을 모아 한 번에 그물을 만든다(상자를 하나씩 만들면 느리다)"""
    def __init__(s): s.v, s.f, s.m, s.names, s.T = [], [], [], [], Matrix.Identity(4)
    def mi(s, m):
        if m not in s.names: s.names.append(m)
        return s.names.index(m)
    def raw(s, vs, fs, m):
        b = len(s.v); s.v += [tuple(s.T @ Vector(p)) for p in vs]; k = s.mi(m)
        for f in fs: s.f.append(tuple(b + i for i in f)); s.m.append(k)
    def box(s, x, y, z, sx, sy, sz, m, rot=None):
        q = Matrix.Translation((x, y, z)) @ (Matrix.Rotation(math.radians(rot[2]), 4, 'Z') @ Matrix.Rotation(math.radians(rot[1]), 4, 'Y') @ Matrix.Rotation(math.radians(rot[0]), 4, 'X') if rot else Matrix.Identity(4))
        s.raw([q @ Vector((i * sx / 2, j * sy / 2, k * sz / 2)) for k in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m)
    def tube(s, a, b, r, m, n=10, r2=None, cap=True):
        a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); r2 = r if r2 is None else r2
        s.raw([p + (u * math.cos(t) + w * math.sin(t)) * q for p, q in ((a, r), (b, r2)) for t in (2 * math.pi * i / n for i in range(n))], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + ([tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] if cap else []), m)
    def pipe(s, P, r, m, n=12):
        """꺾이는 관: 모서리를 둥글게"""
        P = [Vector(p) for p in P]; Q = [P[0]]
        for a, b, c in zip(P, P[1:], P[2:]):
            k = min(r * 1.8, (a - b).length * .45, (c - b).length * .45); p, q = b + (a - b).normalized() * k, b + (c - b).normalized() * k; Q += [p * (1 - t) ** 2 + b * 2 * t * (1 - t) + q * t * t for t in (0, .2, .4, .6, .8, 1)]
        Q.append(P[-1])
        u = None; R_ = []
        for i, p in enumerate(Q):
            d = (Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); u = (u - d * u.dot(d)).normalized() if u is not None and (u - d * u.dot(d)).length > 1e-4 else d.orthogonal().normalized(); w = d.cross(u); R_.append([p + (u * math.cos(2 * math.pi * j / n) + w * math.sin(2 * math.pi * j / n)) * r for j in range(n)])
        s.raw([p for q in R_ for p in q], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(Q) - 1) for j in range(n)] + [tuple(range(n)), tuple(range((len(Q) - 1) * n, len(Q) * n))], m)
    def ball(s, x, y, z, r, m, sc=(1, 1, 1), n=14, k=9, z0=-1):
        vs, fs = [], []
        for i in range(k + 1):
            h = math.asin(z0) + (math.pi / 2 - math.asin(z0)) * i / k; vs += [(x + r * sc[0] * math.cos(h) * math.cos(2 * math.pi * j / n), y + r * sc[1] * math.cos(h) * math.sin(2 * math.pi * j / n), z + r * sc[2] * math.sin(h)) for j in range(n)]
        s.raw(vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)] + [tuple(range(n - 1, -1, -1))], m)
    def prism(s, pts, y0, y1, m):
        """xz 윤곽을 y0 ~ y1 로"""
        n = len(pts); s.raw([(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m)
    def sheet(s, o, u, v, L, H, m, pitch=.3, dep=.045, top=.4, rows=1, topf=None, skip=None, warp=None):
        """골함석: o 에서 u 방향 길이 L(골이 늘어서는 쪽), v 방향 높이 H. topf(t) = 자리마다 다른 높이(박공)"""
        o, u, v = Vector(o), Vector(u).normalized(), Vector(v).normalized(); n = u.cross(v).normalized(); k = max(1, round(L / pitch)); p = L / k; xs = []
        for i in range(k): xs += [(i * p, 0), (i * p + p * (1 - top) * .6, 0), (i * p + p * (1 - top) * .6 + p * .09, 1), (i * p + p * .94, 1)]
        xs.append((L, 0)); vs = []
        for j in range(rows + 1):
            for x, d in xs:
                h = (topf(x) if topf else H) * j / rows; q = o + u * x + v * h + n * d * dep; vs.append(q + warp(x, h, q, n) if warp else q)
        c = len(xs); fs = [(j * c + i, j * c + i + 1, (j + 1) * c + i + 1, (j + 1) * c + i) for j in range(rows) for i in range(c - 1)]
        if skip: fs = [f for f in fs if not skip(sum((Vector(vs[i]) for i in f), Vector()) / 4)]
        s.raw(vs, fs, m)
    def mesh(s, name, bev=0, seg=2, soot=None, smooth=35):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f); [me.materials.append(M[n]) for n in s.names]; me.polygons.foreach_set('material_index', s.m); me.update()
        if soot: a = me.attributes.new('soot', 'FLOAT', 'POINT'); a.data.foreach_set('value', [soot(Vector(p)) for p in s.v])
        o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
        if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.use_clamp_overlap = True
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
        if bev: bpy.ops.object.convert(target='MESH')
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth)); me = o.data; me.name = name; bpy.data.objects.remove(o); return me
def put(me, x=0, y=0, z=0, rot=0, s=1): o = bpy.data.objects.new(me.name, me); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler[2] = math.radians(rot); o.scale = (s, s, s); return o
# ── 재질 ──
def weather(m, dirt=.35, streak=.25, soot=False, scale=.35, sat=0):
    """때 · 빗물 자국(세로) · 그을음(soot 값이 있는 그물만)"""
    t = m.node_tree; N, L = t.nodes, t.links; b = N['Principled BSDF']; col = b.inputs['Base Color'].default_value[:]; g = N.new('ShaderNodeNewGeometry')
    def noise(sc, det, vec): n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; L.new(vec, n.inputs['Vector']); return n.outputs['Fac']
    def ramp(f, a, c): r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = a; r.inputs['From Max'].default_value = c; L.new(f, r.inputs['Value']); return r.outputs['Result']
    def mix(f, a, c, k=1):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'
        if k != 1: q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = k; L.new(f, q.inputs[0]); f = q.outputs[0]
        L.new(f, x.inputs['Factor'])
        if isinstance(a, tuple): x.inputs['A'].default_value = a
        else: L.new(a, x.inputs['A'])
        x.inputs['B'].default_value = c; return x.outputs['Result']
    dk = tuple(c * .42 for c in col[:3]) + (1,); c1 = mix(ramp(noise(scale, 9, g.outputs['Position']), .46, .74), col, dk, dirt)
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3.2, 3.2, .12); L.new(g.outputs['Position'], mp.inputs[0]); c2 = mix(ramp(noise(1, 5, mp.outputs[0]), .52, .78), c1, tuple(c * .5 for c in col[:3]) + (1,), streak)
    if soot:
        a = N.new('ShaderNodeAttribute'); a.attribute_name = 'soot'; n = noise(.9, 10, g.outputs['Position']); q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; L.new(a.outputs['Fac'], q.inputs[0]); q.inputs[1].default_value = 1.9; w = N.new('ShaderNodeMath'); w.operation = 'MULTIPLY_ADD'; L.new(n, w.inputs[0]); w.inputs[1].default_value = 1.5; w.inputs[2].default_value = -1.25; L.new(w.outputs[0], q.inputs[2]); f = ramp(q.outputs[0], 0, .75)
        rust = mix(ramp(q.outputs[0], -.25, .15), c2, lin('8A4E2C'), .45); c2 = mix(f, rust, lin('100E0D'), .97); r = N.new('ShaderNodeMath'); r.operation = 'MULTIPLY_ADD'; L.new(f, r.inputs[0]); r.inputs[1].default_value = .4; r.inputs[2].default_value = b.inputs['Roughness'].default_value; L.new(r.outputs[0], b.inputs['Roughness'])
    L.new(c2, b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .03; L.new(noise(14, 4, g.outputs['Position']), bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
def kmats():
    A = dict(wGray=('C9CAC6', .5, .1), wCream=('D9D0BA', .5, .1), wBlue=('8FA9BE', .5, .1), wWhite=('DDDFDD', .5, .1), wTan=('BFB19A', .55, .1), rBlue=('2A63A6', .42, .15), rGray=('7F868D', .42, .3), rGreen=('4B7A63', .45, .15), rRed=('9A4A35', .5, .1), trim=('33659C', .45), trimg=('565D64', .45, .2), conc=('A5A39C', .9), cyard=('8F8E88', .93), galv=('A9AFB4', .34, .75), galvd=('80878D', .4, .7), frp=('B9D3CF', .3, 0, .6), glassf=('23323E', .12, 0, .9), sash=('D3D6D6', .45), doorb=('3C5B78', .5), wood=('B98A55', .85), woodd=('8E6538', .85), drumb=('1F5E9E', .4), drumr=('A8301F', .4), fork=('EFB21A', .35, 0, .5), tire=('17181A', .85), cont1=('B5482E', .5), cont2=('2E6E8E', .5), cont3=('4F7D4A', .5), sack=('E3E1DA', .7), beam=('3A322E', .85, .1), ash=('0E0C0B', 1.), asph=('45484C', .93), asph2=('4F5256', .93), pave=('A8A49C', .9), kerb=('BDBAB2', .85), lineW=('E6E5DE', .75), lineY=('E3AE24', .75), oran=('EC5A12', .3, 0, .6), oran2=('C9480F', .38, 0, .3), silv=('C6CACD', .28, .6), whiteP=('E7E7E3', .35, 0, .4), blk=('1B1D20', .55), yelP=('F5C518', .4), redP=('C8141B', .35, 0, .3), coat=('BE8F4C', .8), refl=('DCEB3C', .5), refs=('D4D8DA', .4), hblk=('17181A', .28, 0, .6), hblu=('2B7FC9', .28, 0, .6), hred=('C4161C', .28, 0, .6), skin=('E2B08C', .6), cyls=('DDE1E4', .3, .25, .6), hoseT=('E2D6B4', .85), tentw=('ECEDEA', .7), tento=('E4601C', .6), wet=('2E3134', .12, 0, .3), screen=('123049', .2))
    for k, v in A.items(): M[k] = mat(k, *v)
    for k in ('wGray', 'wCream', 'wBlue', 'wWhite', 'wTan', 'trim', 'trimg', 'sash', 'galv', 'conc', 'rBlue', 'rGray', 'rGreen', 'rRed', 'galvd', 'doorb'): weather(M[k], soot=True)
    for k, d in (('asph', .35), ('asph2', .3), ('cyard', .45), ('pave', .3), ('cont1', .4), ('cont2', .4), ('cont3', .4)): weather(M[k], d, 0 if k[0] in 'apc' and k[:4] != 'cont' else .3, scale=.16)
    for k, c, e in (('ember', 'FF7A1C', 2.6), ('ember2', 'C2400A', 1.3), ('glow', 'FF6A14', 1), ('scr', '59B7E8', 1.2)): M[k] = mat(k, c, .6, 0, 0, e)
    tiled2('pave', .5, .25)
    t = M['glow'].node_tree; N, L = t.nodes, t.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (.01, .008, .006, 1); g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.8, .8, .5); L.new(g.outputs['Position'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 3; n.inputs['Distortion'].default_value = .5; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); L.new(n.outputs['Fac'], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .30; e[0].color = (.012, .002, .001, 1); e[1].position = .80; e[1].color = (1, .34, .05, 1); q = e.new(.58); q.color = (.30, .035, .004, 1); L.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.3; return M
def tiled2(k, w, h):
    t = M[k].node_tree; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeNewGeometry'); r = t.nodes.new('ShaderNodeTexBrick'); r.inputs['Scale'].default_value = 1; r.inputs['Brick Width'].default_value = w; r.inputs['Row Height'].default_value = h; r.inputs['Mortar Size'].default_value = .012
    for n, c in (('Color1', 'B2ADA4'), ('Color2', 'A19C93'), ('Mortar', '77736C')): r.inputs[n].default_value = lin(c)
    t.links.new(g.outputs['Position'], r.inputs['Vector']); [t.links.remove(l) for l in list(b.inputs['Base Color'].links)]; t.links.new(r.outputs['Color'], b.inputs['Base Color'])
# ── 공장 ──
def turbine(q, x, y, z, r=.42):
    q.tube((x, y, z - .3), (x, y, z + .35), r * .72, 'galvd', 16); q.tube((x, y, z + .35), (x, y, z + .42), r * 1.0, 'galv', 18)
    for i in range(18):      # 돌아가는 날개
        a = 2 * math.pi * i / 18; pts = [(math.cos(a + .5 * t) * r * (1.05 * math.sin(math.pi * (.16 + .74 * t))) , math.sin(a + .5 * t) * r * (1.05 * math.sin(math.pi * (.16 + .74 * t))), .42 + .78 * t * r / .42 * .9) for t in (0, .25, .5, .75, 1)]; pt2 = [(math.cos(a + .5 * t + .27) * r * .9 * math.sin(math.pi * (.16 + .74 * t)), math.sin(a + .5 * t + .27) * r * .9 * math.sin(math.pi * (.16 + .74 * t)), h[2]) for t, h in zip((0, .25, .5, .75, 1), pts)]
        q.raw([(x + a_, y + b_, z + c_) for a_, b_, c_ in pts + pt2], [(j, j + 1, 5 + j + 1, 5 + j) for j in range(4)], 'galv')
    q.ball(x, y, z + .42 + .74 * r / .42 * .9, r * .42, 'galv', (1, 1, .4), 14, 5, 0)
def win(q, x, z, w, h, n=3, lit=0):
    """앞면(-Y, y = 0) 띠창: 틀 · 유리 · 창살 · 물끊기"""
    q.box(x, -.06, z, w + .16, .16, h + .16, 'sash'); q.box(x, -.115, z, w, .08, h, 'glassf')
    for i in range(1, n): q.box(x - w / 2 + w * i / n, -.15, z, .055, .06, h, 'sash')
    q.box(x, -.15, z, w, .05, .05, 'sash'); q.box(x, -.17, z + h / 2 + .14, w + .3, .34, .05, 'trimg'); q.box(x, -.14, z - h / 2 - .1, w + .24, .24, .06, 'sash')
def shut(q, x, w, h, m='galv', open_=0, hood='trimg'):
    n = int(h / .13); z0 = h * open_
    if not open_: q.box(x, -.02, h / 2, w + .1, .05, h, 'galvd')
    if open_: q.box(x, -.045, (z0 + h) / 2, w, .03, h - z0, 'galvd')
    for i in range(n):
        z = (i + .5) * h / n
        if z > z0: q.box(x, -.07, z, w - .04, .07, h / n * .72, m)
    for s in (-1, 1): q.box(x + s * (w / 2 + .1), -.1, h / 2, .2, .22, h, hood); q.box(x + s * (w / 2 + .45), -.55, .5, .16, .16, 1.0, 'yelP'); q.box(x + s * (w / 2 + .45), -.55, .42, .17, .17, .2, 'blk'); q.box(x + s * (w / 2 + .45), -.55, .82, .17, .17, .2, 'blk')
    q.box(x, -.28, h + .22, w + .7, .6, .5, hood); q.box(x, -1.0, h + .56, w + 1.6, 2.0, .09, hood); [q.tube((x + s * (w / 2 + .6), -1.9, h + .52), (x + s * (w / 2 + .6), -.02, h + 1.5), .035, 'galvd', 6) for s in (-1, 1)]
def pdoor(q, x, m='doorb', step=1):
    q.box(x, -.06, 1.08, 1.12, .14, 2.2, 'sash'); q.box(x, -.12, 1.06, .96, .08, 2.06, m); q.box(x, -.17, 1.55, .5, .03, .5, 'glassf'); q.tube((x + .36, -.24, 1.02), (x + .36, -.12, 1.02), .035, 'silv', 8); q.box(x, -.5, 2.4, 1.6, 1.0, .07, 'trimg')
    if step: q.box(x, -.6, .1, 1.6, 1.1, .2, 'conc')
def aircon(q, x, y, z): q.box(x, y, z + .45, .95, .42, .9, 'whiteP'); q.tube((x, y - .2, z + .5), (x, y - .235, z + .5), .33, 'blk', 18); [q.box(x, y - .25, z + .5 + d, .64, .02, .02, 'galv') for d in (-.2, -.1, 0, .1, .2)]; q.box(x, y, z + .02, 1.1, .6, .08, 'galvd')
def factory(name, W, D, H=7.0, ridge='x', wall='wGray', roof='rBlue', tr='trim', seed=0, burnt=None, doors=(('s', .5, 5.0, 4.6),), rise=.2, bare=(), junk=True, wskip=None, plan=None, fell=None, clear=None):
    """W × D, 가운데가 원점. ridge = 용마루가 뻗는 쪽. burnt = 지붕 구멍 함수(그 자리에 판이 없고 뼈대가 드러난다)"""
    q = MB(); rn = random.Random(seed); X, Y = W / 2, D / 2; span = (D if ridge == 'x' else W) / 2; rz = span * rise; up = Vector((0, 0, 1)); rows = 14 if burnt else 1
    op = [(-X + d[1] * W - d[2] / 2, -X + d[1] * W + d[2] / 2, d[3] * d[4]) for d in doors if burnt and d[0] == 's' and len(d) > 4]      # 실제로 뚫린 셔터 자리
    if not burnt: q.box(0, 0, .45, W + .12, D + .12, .9, 'conc')
    else:
        q.box(0, Y - .1, .45, W + .12, .32, .9, 'conc'); [q.box(s * (X - .1), 0, .45, .32, D, .9, 'conc') for s in (-1, 1)]; c_ = [-X] + [v for o_ in sorted(op) for v in o_[:2]] + [X]; [q.box((a + b) / 2, -Y + .1, .45, b - a, .32, .9, 'conc') for a, b in zip(c_[::2], c_[1::2])]
    f = lambda x: H - .9 + rz * (1 - abs(x - span) / span); fl = None
    for o, u, L, g in (((-X, -Y, .9), (1, 0, 0), W, ridge == 'y'), ((X, -Y, .9), (0, 1, 0), D, ridge == 'x'), ((X, Y, .9), (-1, 0, 0), W, ridge == 'y'), ((-X, Y, .9), (0, -1, 0), D, ridge == 'x')): q.sheet(o, u, up, L, H - .9, wall, .34, .05, .42, rows, f if g else fl, skip=(lambda p, s_=(o[1] == -Y and o[0] == -X): (s_ and any(a < p.x < b and p.z < h_ + .15 for a, b, h_ in op)) or bool(wskip and wskip(p))) if op or wskip else None)
    for sx in (-1, 1):
        for sy in (-1, 1): q.box(sx * (X + .03), sy * (Y + .03), H / 2 + .4 if junk != 'open' else 1.9, .34, .34, H - .8 if junk != 'open' else 2.2, tr)
    if junk == 'open': return q      # 단면: 지붕 없이 벽 아래만
    # 지붕: 두 면
    ov = .55; L = (W if ridge == 'x' else D) + 2 * ov; sl = math.hypot(span + ov, (span + ov) * rise); al = math.atan(rise); zr = H + rz + .12
    for s in (-1, 1):
        if ridge == 'x': o, u, v = (-s * L / 2 * -1 * -1, s * (span + ov) * 1, zr - (span + ov) * rise), (s, 0, 0), (0, -s, rise); o = (-s * L / 2, s * (span + ov) * -1 * -1, o[2]) if 0 else ((-L / 2 if s < 0 else L / 2), (-1 if s < 0 else 1) * (span + ov), zr - (span + ov) * rise); u = (1 if s < 0 else -1, 0, 0); v = (0, 1 if s < 0 else -1, rise)
        else: o, u, v = ((span + ov) * -s * -1, (-L / 2 if s > 0 else L / 2), zr - (span + ov) * rise), (0, 1 if s > 0 else -1, 0), (-s, 0, rise)
        wp = None
        if burnt:
            wp = lambda x, h, p, n: (lambda k: n * (-1.5 * k * k + .28 * math.sin(p.x * 2.1 + p.y) * k) + Vector((math.sin(p.y * 1.7) * .16 * k, math.sin(p.x * 1.3) * .2 * k, 0)))(max(0, min(1, 1 - burnt(p) / 2.6)))
        q.sheet(o, u, v, L, sl, roof, .5, .07, .36, 40 if burnt else 1, skip=(lambda p: burnt(p) < .25 + .5 * math.sin(p.x * 5.3) * math.sin(p.y * 3.1)) if burnt else None, warp=wp)
        if ridge == 'x': e = s * (span + ov); [q.box((a + b) / 2, e, zr - (span + ov) * rise - .06, b - a, .2, .2, tr) for a, b in (((-L / 2, -2.6), (17.0, L / 2)) if fell and s < 0 else ((-L / 2, L / 2),))]; q.tube((X - .3, s * (Y + .14), .3), (X - .3, s * (Y + .14), H - .1), .07, 'sash', 8); q.tube((-X + .3, s * (Y + .14), .3), (-X + .3, s * (Y + .14), H - .1), .07, 'sash', 8)
        else: e = s * (span + ov); q.box(e, 0, zr - (span + ov) * rise - .06, .2, L, .2, tr)
        for en in (-1, 1):      # 박공 끝 막음
            c = (en * (L / 2 + .02), s * (span + ov) / 2, zr - (span + ov) * rise / 2 - .04); r_ = (-s * math.degrees(al), 0, 0)
            if ridge == 'x': q.box(*c, .1, sl, .3, tr, r_)
            else: q.box(c[1], c[0], c[2], sl, .1, .3, tr, (0, s * math.degrees(al), 0))
        if not burnt:      # 채광판
            for i in range(1, int(L / 7) + 1):
                a = -L / 2 + i * 7 - 1.5; cz = zr - span * .52 * rise + .05
                if ridge == 'x': q.box(a, s * span * .52, cz, 1.0, span * .55, .05, 'frp', (-s * math.degrees(al), 0, 0))
                else: q.box(s * span * .52, a, cz, span * .55, 1.0, .05, 'frp', (0, s * math.degrees(al), 0))
    nR = int(L / .9)
    for i in range(nR):
        a = -L / 2 + (i + .5) * L / nR; p = Vector((a, 0, zr)) if ridge == 'x' else Vector((0, a, zr))
        if burnt and burnt(p) < 1.0: continue
        q.box(p.x, p.y, zr + .06, L / nR if ridge == 'x' else .8, .8 if ridge == 'x' else L / nR, .1, tr if seed % 2 else roof)
    k = 2 if L < 26 else 3
    for i in range(k + 1):
        a = -L / 2 + L * (i + .5) / (k + 1); p = Vector((a, 0, zr)) if ridge == 'x' else Vector((0, a, zr))
        if not (burnt and burnt(p) < 1.6): turbine(q, p.x, p.y, zr + .1, .5)
    # 뼈대: 불난 공장만
    if burnt:
        for i in range(9):
            if junk == 'open' and 0 < i < 8: continue
            x = -X + W * i / 8; j = (rn.uniform(-.5, .1) if 0 < i < 8 else 0)
            for s in (-1, 1):
                if fell and s < 0 and fell(x, -6): an = math.radians(38 + rn.uniform(-9, 12)); ln_ = span * .94; q.box(x + rn.uniform(-.4, .4), -math.cos(an) * ln_ / 2, H + rz - .3 - math.sin(an) * ln_ / 2, .2, ln_, .34, 'beam', (math.degrees(an), 0, rn.uniform(-6, 6)))
                else: q.box(x, s * span / 2, H + rz / 2 - .15 + j, .2, span * 1.02, .34, 'beam', (-s * math.degrees(al), 0, 0))
        for s in (-1, 1):
            for i in range(1, 8 if junk != 'open' else 1): t = i / 8; [q.box((a + b) / 2, s * span * t, H + rz * (1 - t) + .02, b - a, .1, .16, 'beam') for a, b in (((-X + .15, -2.4), (17.0, X - .15)) if fell and s < 0 else ((-X + .15, X - .15),))]
        q.box(0, 0, .06, W - .6, D - .6, .1, 'ash' if junk else 'conc')
        box_ = q.box
        if clear: q.box = lambda x, y, *a, **k: None if clear(x, y) else box_(x, y, *a, **k)
        for i in range(70 if junk else 0): x, y = rn.uniform(-X + 2, X - 2), rn.uniform(-Y + 2, Y - 2); q.box(x, y, .4 + rn.uniform(0, 1.5), rn.uniform(.6, 3.2), rn.uniform(.1, .7), .12, rn.choice(('beam', 'ash', 'galvd')), (rn.uniform(-40, 40), rn.uniform(-40, 40), rn.uniform(0, 180)))
        for i in range(150 if junk else 0): x, y = rn.uniform(-X + 4, X - 4), rn.uniform(-Y + 5, Y - 3); q.box(x, y, .3 + rn.random() * .4, rn.uniform(.5, 1.7), rn.uniform(.3, 1.1), rn.uniform(.25, 1.0), rn.choice(('ash', 'beam')), (rn.uniform(-16, 16), rn.uniform(-16, 16), rn.uniform(0, 180)))
        for i in range(300 if junk else 0):
            x, y = rn.gauss(7, 6), rn.gauss(-1.6, 3.6)
            if abs(x) < X - 3 and abs(y) < Y - 3: q.box(x, y, .16 + rn.uniform(0, .30), rn.uniform(.08, .42), rn.uniform(.05, .24), .12, rn.choice(('ember', 'ember2', 'ember2', 'ash')), (rn.uniform(-30, 30), rn.uniform(-30, 30), rn.uniform(0, 180)))
    if clear: q.box = box_
    # 면마다 문 · 창(앞면 기준으로 그리고 돌린다)
    for sd, a, L2 in (('s', 0, W), ('e', 90, D), ('n', 180, W), ('w', 270, D)):
        if sd in bare: continue
        dist = (Y if sd in 'sn' else X) + .05; q.T = Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Translation((0, -dist, 0)); used = []
        for d in doors:
            if d[0] == sd: x = -L2 / 2 + d[1] * L2; shut(q, x, d[2], d[3], 'galv', d[4] if len(d) > 4 else 0); used.append((x - d[2] / 2 - 1.4, x + d[2] / 2 + 1.4))
        free = lambda x, w: all(x + w / 2 < u0 or x - w / 2 > u1 for u0, u1 in used); n = int(L2 / 5.6)
        if plan and sd in plan: plan[sd](q); q.T = Matrix.Identity(4); continue
        for i in range(n):
            x = -L2 / 2 + L2 * (i + .5) / n; win(q, x, H - 1.35, 2.9, .95, 4)
            if free(x, 2.4) and rn.random() < .75: win(q, x, 2.2, 2.2, 1.15, 3); used.append((x - 1.5, x + 1.5))
        for _ in range(6):
            x = rn.uniform(-L2 / 2 + 1.2, L2 / 2 - 1.2)
            if free(x, 1.6): pdoor(q, x, rn.choice(('doorb', 'trimg'))); used.append((x - 1.2, x + 1.2)); break
        for _ in range(5):
            x = rn.uniform(-L2 / 2 + 1.5, L2 / 2 - 1.5)
            if free(x, 1.2): aircon(q, x, -.45, 0); used.append((x - .8, x + .8))
        if rn.random() < .8:      # 배기관
            x = rn.uniform(-L2 / 2 + 2, L2 / 2 - 2); q.pipe([(x, .1, 3.6), (x, -.75, 3.6), (x, -.75, H + 1.9 + rz * .4)], .26, 'galv'); q.tube((x, -.75, H + 1.9 + rz * .4), (x, -.75, H + 2.05 + rz * .4), .42, 'galvd', 16, .3); [q.box(x, -.42, z, .62, .7, .06, 'galvd') for z in (4.6, 6.2)]
        q.T = Matrix.Identity(4)
    return q
def rooftop(q, x, y, z):      # 지붕 위 공조기
    q.box(x, y, z + .75, 2.2, 1.6, 1.3, 'galv'); [q.box(x - 1.12, y - .5 + i * .2, z + .75, .04, .12, 1.0, 'galvd') for i in range(6)]; q.tube((x, y, z + 1.4), (x, y, z + 1.5), .5, 'blk', 18); [q.box(x + a, y + b, z + .05, .12, .12, .5, 'trimg') for a in (-.9, .9) for b in (-.6, .6)]
# ── 소품 ──
def pallet(q, x, y, z, m='wood'): [q.box(x, y + d, z + .13, 1.1, .12, .025, m) for d in (-.48, -.24, 0, .24, .48)]; [q.box(x + d, y, z + .07, .1, 1.08, .1, 'woodd') for d in (-.48, 0, .48)]
def pallets(n, seed=0):
    q = MB(); r = random.Random(seed)
    for i in range(n): pallet(q, r.uniform(-.05, .05), r.uniform(-.05, .05), i * .15)
    return q.mesh('pallets')
def load(kind, seed=0):
    q = MB(); r = random.Random(seed); pallet(q, 0, 0, 0)
    if kind == 'sack': [q.box(-.27 + .54 * i, -.36 + .36 * j, .15 + .09 + .17 * k, .52, .35, .16, 'sack', (0, 0, r.uniform(-4, 4))) for k in range(5) for i in range(2) for j in range(3)]
    if kind == 'box': [q.box(-.27 + .54 * i, -.27 + .54 * j, .15 + .22 + .45 * k, .52, .52, .43, 'wood', (0, 0, r.uniform(-2, 2))) for k in range(3) for i in range(2) for j in range(2)]
    if kind == 'drum':
        for i in range(2):
            for j in range(2): x, y, m = -.29 + .58 * i, -.29 + .58 * j, r.choice(('drumb', 'drumb', 'drumr')); q.tube((x, y, .15), (x, y, 1.03), .28, m, 18); [q.tube((x, y, z), (x, y, z + .03), .295, m, 18) for z in (.16, .43, .73, 1.0)]
    return q.mesh('load_' + kind, .012, 1)
def piperack(L=5.5):
    q = MB()
    for x in (-L / 2 + .3, 0, L / 2 - .3): [q.box(x, s * .75, 1.0, .1, .1, 2.0, 'yelP') for s in (-1, 1)]; [q.box(x, 0, z, .1, 1.6, .1, 'yelP') for z in (.25, 1.2)]
    for z in (.3, 1.25): [q.tube((-L / 2, -.62 + .25 * i + .125 * (j % 2), z + .13 + j * .2), (L / 2, -.62 + .25 * i + .125 * (j % 2), z + .13 + j * .2), .115, 'galv', 12, cap=False) for j in range(3) for i in range(5 - j % 2)]
    return q.mesh('rack')
def container(m, L=6.06):
    q = MB(); H, W = 2.59, 2.44
    for s in (-1, 1): q.sheet((-L / 2 * -s * -1 if 0 else (-L / 2 if s < 0 else L / 2), s * W / 2, .15), (1 if s < 0 else -1, 0, 0), (0, 0, 1), L, H - .3, m, .28, .05, .5)
    q.sheet((L / 2, -W / 2, .15), (0, 1, 0), (0, 0, 1), W, H - .3, m, .28, .04, .5); q.box(0, 0, H - .08, L, W, .1, m); q.box(-L / 2, 0, H / 2, .08, W - .1, H - .3, m)
    for a in (-1, 1): [q.box(a * L / 2, b * W / 2, H / 2, .16, .16, H, m) for b in (-1, 1)]; [q.box(0, a * W / 2, z, L, .14, .16, m) for z in (.1, H - .08)]; [q.box(a * L / 2, 0, z, .14, W, .16, m) for z in (.1, H - .08)]
    [q.tube((-L / 2 - .07, y, .2), (-L / 2 - .07, y, H - .2), .025, 'silv', 6) for y in (-.85, -.35, .35, .85)]; return q.mesh('cont', .015, 1)
def forklift():
    q = MB(); q.box(.15, 0, .62, 1.7, 1.05, .6, 'fork'); q.box(.85, 0, .85, .55, 1.0, .75, 'fork'); q.box(.1, 0, 1.0, .5, .5, .18, 'blk'); q.box(.36, 0, 1.3, .14, .5, .5, 'blk')
    for x, y, r in ((-.55, .5, .34), (-.55, -.5, .34), (.72, .48, .27), (.72, -.48, .27)): q.tube((x, y - .12, r), (x, y + .12, r), r, 'tire', 18); q.tube((x, y - .13, r), (x, y + .13, r), r * .5, 'silv', 12)
    [q.tube((a, b, .9), (a * .8, b, 2.15), .035, 'blk', 8) for a in (-.6, .75) for b in (-.45, .45)]; q.box(.06, 0, 2.17, 1.2, 1.05, .06, 'blk'); [q.box(-.85, s * .32, 1.25, .1, .1, 2.3, 'blk') for s in (-1, 1)]; [q.box(-1.45, s * .28, .12, 1.15, .13, .05, 'silv') for s in (-1, 1)]; q.box(-.9, 0, .5, .06, .9, .6, 'blk'); return q.mesh('fork', .03, 2)
def gate(L):
    q = MB(); [q.box(-L / 2 + i * .2, 0, .95, .06, .05, 1.6, 'trimg') for i in range(int(L / .2) + 1)]; [q.box(0, 0, z, L, .08, .1, 'trimg') for z in (.2, 1.0, 1.75)]; return q.mesh('gate')
def fence(L):
    q = MB(); n = max(1, round(L / 2)); q.box(0, 0, .5, L, .2, 1.0, 'conc'); q.box(0, 0, 1.03, L + .04, .28, .08, 'kerb'); [q.box(-L / 2 + L * i / n, 0, .55, .3, .3, 1.15, 'conc') for i in range(n + 1)]; return q.mesh('fence', .02, 1)
def upole():
    q = MB(); q.tube((0, 0, 0), (0, 0, 10.5), .17, 'conc', 14, .12)
    for i in range(6): q.tube((0, 0, .5 + i * .3), (0, 0, .65 + i * .3), .178, 'yelP' if i % 2 else 'blk', 14, cap=False)
    for z in (9.9, 9.1): q.box(0, 0, z, 2.2, .1, .12, 'galvd'); [q.tube((x, 0, z + .06), (x, 0, z + .28), .05, 'whiteP', 8) for x in (-1, -.35, .35, 1)]
    q.tube((.42, 0, 7.2), (.42, 0, 8.2), .27, 'galv', 16); q.tube((-.42, 0, 7.2), (-.42, 0, 8.2), .27, 'galv', 16); q.box(0, 0, 7.6, 1.0, .1, .1, 'galvd'); return q.mesh('upole')
# ── 특수차 ──
def truckbody(q, L, x0, body0, axles, bh=2.35, compart=True):
    """몸통: 셔터 · 바둑 띠 · 바퀴집 · 뒤 범퍼. x0 = 앞면, body0 = 운전실 뒤, 끝 = x0 + L"""
    W = 2.46; x1 = x0 + L; c = (body0 + x1) / 2; l = x1 - body0; q.box(c - .4, 0, .72, l + 1.6, 1.2, .34, 'blk'); q.box(c, 0, (1.02 + bh) / 2, l, W - .04, bh - 1.02, 'oran'); q.box(c, 0, bh + .02, l - .04, W - .1, .05, 'silv')
    seg = []; a = body0 + .12
    while a < x1 - .3:
        b = min(a + 1.25, x1 - .12); seg.append((a, b)); a = b + .12
    for s in (-1, 1):
        y = s * W / 2
        for a, b in seg:
            wh = any(a - .62 < ax < b + .62 for ax in axles); z0 = 1.32 if wh else .62
            q.box((a + b) / 2, y - s * .06, (z0 + bh - .42) / 2 - (0 if wh else 0), b - a + .06, .1, bh - .42 - z0 + .06, 'oran2')
            n = int((bh - .42 - z0) / .09); [q.box((a + b) / 2, y - s * .005, z0 + (i + .5) * (bh - .42 - z0) / n, b - a, .045, .072, 'silv') for i in range(n)]
            q.box((a + b) / 2, y + s * .025, z0 + .1, (b - a) * .5, .03, .035, 'blk')
            if not wh: q.box((a + b) / 2, y - s * .03, .5, b - a, .08, .2, 'oran')
        h = .13; n = int(l / h)
        for i in range(n):
            for j in range(2): q.box(body0 + (i + .5) * l / n, y + s * .012, bh - .33 + j * h, l / n, .025, h, 'yelP' if (i + j) % 2 else 'redP')
        for ax in axles: q.tube((ax, y - s * .42, .52), (ax, y - s * .02, .52), .53, 'tire', 26); q.tube((ax, y - s * .1, .52), (ax, y + s * .0, .52), .33, 'silv', 20); q.tube((ax, y - s * .1, .52), (ax, y + s * .05, .52), .13, 'galvd', 12); [q.tube((ax + .22 * math.cos(t), y, .52 + .22 * math.sin(t)), (ax + .22 * math.cos(t), y + s * .03, .52 + .22 * math.sin(t)), .028, 'blk', 6) for t in (i * math.pi / 4 for i in range(8))]; q.box(ax, y - s * .1, 1.12, 1.3, .24, .08, 'blk')
        q.box(x1 + .03, s * 1.05, 1.5, .08, .2, .6, 'redP'); q.box(x1 + .035, s * 1.05, 1.08, .08, .2, .18, 'yelP')
    for s in (-1, 1):      # 지붕 난간 · 장비함 · 옆 등
        q.tube((body0 + .1, s * 1.12, bh + .32), (x1 - .1, s * 1.12, bh + .32), .025, 'silv', 8); [q.tube((body0 + .1 + (l - .2) * i / 8, s * 1.12, bh), (body0 + .1 + (l - .2) * i / 8, s * 1.12, bh + .32), .018, 'silv', 6) for i in range(9)]
        q.box(body0 + l * .17, s * .78, bh + .17, l * .2, .5, .26, 'galv'); q.box(body0 + l * .17, s * .78, bh + .31, l * .21, .54, .03, 'silv'); [q.box(body0 + .3 + i * (l - .5) / 5, s * W / 2 + s * .02, bh - .02, .16, .04, .08, 'oran' if i % 2 else 'redP') for i in range(6)]
        q.tube((body0 + .3, s * .45, bh + .1), (body0 + l * .34, s * .45, bh + .1), .07, 'hoseT', 10)
    n = int(l / .3); [q.box(body0 + (i + .5) * l / n, 0, bh + .05, .05, W - .5, .015, 'galvd') for i in range(n)]
    n = 12
    for i in range(n): q.box(x1 + .02, -W / 2 + (i + .5) * W / n, .82, .05, W / n, .22, 'yelP' if i % 2 else 'redP')
    q.box(x1 + .02, 0, 1.75, .05, 1.5, 1.1, 'silv'); [q.box(x1 + .05, 0, 1.24 + .09 * i, .02, 1.46, .012, 'galvd') for i in range(12)]; q.box(x1 + .07, 0, 1.26, .04, .6, .05, 'blk'); [q.tube((x1 + .1, a * .86, 1.15), (x1 + .1, a * .86, 2.1), .025, 'silv', 8) for a in (-1, 1)]; q.box(x1 + .1, 0, .6, .18, W - .06, .16, 'silv')
def outrig(q, xs, W=2.46, ext=1.6, col='oran'):
    for x in xs:
        for s in (-1, 1): q.box(x, s * (W / 2 + ext) / 2, .86, .3, W / 2 + ext, .24, col); q.box(x, s * (W / 2 + ext - .1), .9, .34, .34, .5, col); q.tube((x, s * (W / 2 + ext - .1), .12), (x, s * (W / 2 + ext - .1), .9), .085, 'silv', 12); q.tube((x, s * (W / 2 + ext - .1), .06), (x, s * (W / 2 + ext - .1), .14), .3, 'galvd', 16, .22); q.box(x, s * (W / 2 + ext - .1), .03, .75, .75, .07, 'wood'); [q.box(x + (.176 if e else -.176), s * (W / 2 + ext - .1), .75 + .16 * i, .01, .33, .08, 'yelP' if i % 2 else 'redP') for i in range(3) for e in (0, 1)]
def lattice(q, L, w, h, m='whiteP', n=None):
    """상자꼴 사다리 한 단: x 0 → L, 위가 열린 난간 + 디딤대 + 빗살"""
    n = n or int(L / .62); r = .035
    for s in (-1, 1):
        q.box(L / 2, s * w / 2, 0, L, .09, .13, m); q.box(L / 2, s * w / 2, h, L, .06, .07, m)
        for i in range(n + 1): x = L * i / n; q.tube((x, s * w / 2, 0), (x, s * w / 2, h), .022, m, 6, cap=False)
        for i in range(n): a, b = L * i / n, L * (i + 1) / n; q.tube((a, s * w / 2, 0 if i % 2 else h), (b, s * w / 2, h if i % 2 else 0), .022, m, 6, cap=False)
    [q.tube((L * i / (n * 2), -w / 2, .02), (L * i / (n * 2), w / 2, .02), .024, m, 6, cap=False) for i in range(1, n * 2)]
def monitor(q, x, y, z, m='redP'): q.tube((x, y, z), (x, y, z + .3), .07, m, 10); q.tube((x - .15, y, z + .3), (x + .75, y, z + .42), .065, m, 10, .05); q.tube((x + .7, y, z + .41), (x + .95, y, z + .45), .09, 'blk', 12, .07)
def basket(q, sz=(1.0, 2.0), crew=0):
    a, b = sz; q.box(a / 2, 0, .04, a, b, .08, 'galvd')
    for z in (.5, 1.05): [q.box(a / 2, s * b / 2, z, a, .05, .05, 'whiteP') for s in (-1, 1)]; [q.box(x, 0, z, .05, b, .05, 'whiteP') for x in (0, a)]
    [q.box(x, y, .55, .05, .05, 1.05, 'whiteP') for x in (0, a) for y in (-b / 2, 0, b / 2)]
    for i in range(10): q.box(a + .03, -b / 2 + (i + .5) * b / 10, .24, .03, b / 10, .3, 'yelP' if i % 2 else 'redP')
    monitor(q, a - .1, -.4, 1.05)
def boomT(x, y, z, yaw, el): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z') @ Matrix.Rotation(-math.radians(el), 4, 'Y')
def turntable(q, x, z, yaw):
    q.tube((x, 0, z), (x, 0, z + .16), 1.0, 'galvd', 36); q.tube((x, 0, z + .16), (x, 0, z + .3), .85, 'silv', 36); q.T = Matrix.Translation((x, 0, z + .3)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z')
    [q.prism([(-.75, 0), (.55, 0), (.2, .95), (-.35, 1.05)], s * .56 - .07, s * .56 + .07, 'whiteP') for s in (-1, 1)]; q.box(-.7, -.85, .55, .9, .55, 1.0, 'whiteP'); q.box(-.62, .9, .35, .8, .7, .12, 'galvd'); q.box(-.8, .9, .65, .12, .6, .5, 'blk'); q.box(-.2, .9, .7, .3, .6, .5, 'silv'); q.T = Matrix.Identity(4)
def aerial(yaw, el, ext=(9.6, 8.2, 7.6, 6.8), out=(0, 6.2, 5.6, 5.0)):
    """고가사다리차 13.4m: 네 단 사다리를 세우고 바스켓 방수포"""
    q = MB(); truckbody(q, 13.4, -6.7, -4.35, (-5.3, 2.2, 3.55), 2.2); outrig(q, (-3.9, .9, 5.9)); tx = 4.2; turntable(q, tx, 2.24, yaw); q.box(-2.6, 0, 2.5, .5, 1.3, .5, 'silv')
    B = boomT(tx, 0, 3.35, yaw, el); x = -1.2; ws = (1.02, .88, .74, .6); hs = (.62, .52, .44, .36)
    for i, (L, o) in enumerate(zip(ext, out)): x += o; q.T = B @ Matrix.Translation((x, 0, .07 * i)); lattice(q, L, ws[i], hs[i])
    tip = B @ Vector((x + ext[-1], 0, .25)); q.T = Matrix.Identity(4); piv = Matrix.Translation((tx, 0, 2.9)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z')
    for s in (-1, 1): q.tube(piv @ Vector((.9, s * .33, .0)), B @ Vector((3.2, s * .3, -.05)), .13, 'whiteP', 12); q.tube(piv @ Vector((1.3, s * .33, .6)), B @ Vector((3.2, s * .3, -.05)), .08, 'silv', 12)
    q.pipe([B @ Vector((-1, .0, -.12)), B @ Vector((x + ext[-1] * .97, 0, .1))], .06, 'silv'); bz = Matrix.Translation(tip) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz @ Matrix.Translation((.05, 0, -.55)); basket(q); q.T = Matrix.Identity(4); return q, bz @ Vector((1.95, -.4, .95))
def miniladder(yaw, el):
    """소형사다리차 8m"""
    q = MB(); truckbody(q, 8.0, -4.0, -2.0, (-3.0, 2.1), 2.0); outrig(q, (-1.6, 3.4), ext=1.0); tx = 2.9; turntable(q, tx, 2.04, yaw); B = boomT(tx, 0, 3.1, yaw, el); x = -.9
    for i, (L, o) in enumerate(((6.0, 0), (5.4, 3.9), (4.8, 3.6))): x += o; q.T = B @ Matrix.Translation((x, 0, .07 * i)); lattice(q, L, .8 - .13 * i, .46 - .07 * i)
    q.T = Matrix.Identity(4); tip = B @ Vector((x + 4.8, 0, .25)); piv = Matrix.Translation((tx, 0, 2.7)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.tube(piv @ Vector((.7, 0, 0)), B @ Vector((2.3, 0, -.05)), .12, 'whiteP', 12); bz = Matrix.Translation(tip) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz; monitor(q, 0, 0, -.1); q.T = Matrix.Identity(4); return q, bz @ Vector((.95, 0, .35))
def knuckle(yaw, a1, a2):
    """굴절사다리차 11.5m: 상자 팔 두 개 + 바스켓"""
    q = MB(); truckbody(q, 11.5, -5.75, -3.4, (-4.4, 1.6, 2.95), 2.2); outrig(q, (-3.0, 4.9), ext=1.5); tx = 3.4; turntable(q, tx, 2.24, yaw); B = boomT(tx, 0, 3.3, yaw, a1); L1, L2 = 9.5, 8.6; q.T = B; q.box(L1 / 2, 0, 0, L1, .52, .62, 'whiteP'); q.tube((L1, -.42, 0), (L1, .42, 0), .42, 'whiteP', 20); q.box(L1 / 2, .3, .1, L1 * .9, .1, .1, 'silv')
    e = B @ Vector((L1, 0, 0)); B2 = boomT(*e, yaw, a2); q.T = B2; q.box(L2 / 2, 0, 0, L2, .4, .48, 'whiteP'); q.pipe([(0, .3, .1), (L2, .3, .1)], .05, 'silv'); t = B2 @ Vector((L2, 0, 0)); q.T = Matrix.Identity(4); piv = Matrix.Translation((tx, 0, 2.8)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.tube(piv @ Vector((.8, 0, 0)), B @ Vector((3.4, 0, -.3)), .14, 'silv', 12); q.tube(B @ Vector((L1 - 2.4, 0, -.3)), B2 @ Vector((1.7, 0, -.2)), .1, 'silv', 12)
    bz = Matrix.Translation(t) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz @ Matrix.Translation((.1, 0, -.5)); basket(q, (.95, 1.7)); q.T = Matrix.Identity(4); return q, bz @ Vector((1.95, -.4, .95))
def tower(yaw, el):
    """무인방수탑차 12m: 긴 붐 끝에 방수포"""
    q = MB(); truckbody(q, 12, -6, -3.6, (-4.7, 1.9, 3.25), 2.2); outrig(q, (-3.1, 5.2), ext=1.1); tx = 3.6; turntable(q, tx, 2.24, yaw); B = boomT(tx, 0, 3.3, yaw, el); q.T = B; x = 0
    for i, (L, o) in enumerate(((8.5, 0), (7.5, 5.8), (6.5, 5.2))): x += o; q.box(x + L / 2, 0, 0, L, .56 - .12 * i, .66 - .14 * i, 'whiteP')
    q.pipe([(0, .36, .2), (x + 6.5, .3, .2)], .06, 'silv'); q.T = Matrix.Identity(4); t = B @ Vector((x + 6.5, 0, 0)); bz = Matrix.Translation(t) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz; monitor(q, 0, 0, -.1); q.T = Matrix.Identity(4); return q, bz @ Vector((.95, 0, .35))
# ── 대원 ──
def man(kind='crew', pose='stand', seed=0):
    """방화복 대원. kind: crew 검정 · cmdr 파랑 · resc 적색 헬멧. 공기용기는 은색"""
    q = MB(); r = random.Random(seed); hm = dict(crew='hblk', cmdr='hblu', resc='hred')[kind]; st = dict(stand=0, walk=.28, brace=.32, point=.08, radio=.06)[pose]; lean = .12 if pose == 'brace' else 0
    for s in (-1, 1): a = Vector((s * st * (1 if s > 0 else 1.1), s * .115, .1)); h = Vector((-.02, s * .1, .9)); k = (a + h) / 2 + Vector((-.06 * (st > .1), 0, 0)); q.tube(h, k, .098, 'coat', 12, .085); q.tube(k, a, .085, 'coat', 12, .08); q.tube(a + (k - a) * .3, a + (k - a) * .5, .09, 'refl', 12, .092); q.box(a.x - .05, a.y, .06, .29, .12, .12, 'blk')
    c = Vector((-lean, 0, 1.45)); q.tube((0, 0, .82), (-lean * .4, 0, 1.12), .175, 'coat', 16, .185); q.tube((-lean * .4, 0, 1.12), c, .185, 'coat', 16, .2); q.ball(*c, .2, 'coat', (1, 1.06, .55), 14, 6)
    for z, m in ((.88, 'refl'), (1.16, 'refl'), (1.19, 'refs')): x = -lean * .4 * min(1, (z - .8) / .3); q.tube((x, 0, z), (x, 0, z + .045), .194, m, 16)
    for s in (-1, 1):
        sh = c + Vector((0, s * .215, -.01)); el, ha = {'stand': ((.03, s * .3, 1.17), (-.08, s * .28, .92)), 'walk': ((s * .1, s * .29, 1.17), (s * .2 - .1, s * .26, .95)), 'brace': ((-.28, s * .27, 1.2), (-.55 - .1 * s, s * .1, 1.14)), 'point': (((-.3, s * .3, 1.42), (-.62, s * .32, 1.5)) if s > 0 else ((.0, s * .32, 1.18), (-.14, s * .2, 1.02))), 'radio': (((-.16, s * .3, 1.2), (-.2, s * .14, 1.46)) if s > 0 else ((.02, s * .3, 1.17), (-.1, s * .26, .95)))}[pose]
        q.tube(sh, el, .075, 'coat', 10, .066); q.tube(el, ha, .066, 'coat', 10, .058); q.ball(*ha, .055, 'blk', n=8, k=5); e_, h_ = Vector(el), Vector(ha); q.tube(e_.lerp(h_, .5), e_.lerp(h_, .75), .068, 'refl', 10)
        if pose == 'radio' and s > 0: q.box(ha[0], ha[1], ha[2] + .06, .05, .06, .16, 'blk'); q.tube((ha[0], ha[1], ha[2] + .12), (ha[0], ha[1], ha[2] + .3), .008, 'blk', 5)
    hd = c + Vector((-.03 - lean * .3, 0, .24)); q.tube(c + Vector((0, 0, .06)), hd, .06, 'skin', 10); q.ball(*hd, .105, 'skin', (1, .9, 1.12), 14, 8); q.ball(hd.x + .012, 0, hd.z + .03, .148, hm, (1.1, .96, .98), 18, 8, -.12); q.tube((hd.x + .02, 0, hd.z - .1), (hd.x + .02, 0, hd.z + .03), .118, 'coat', 12, .128); q.box(hd.x - .118, 0, hd.z - .01, .03, .17, .15, 'glassf')
    for a in (55, 90, 125, -55, -90, -125): t = math.radians(a); q.box(hd.x + .012 - .158 * math.cos(t), .139 * math.sin(t), hd.z + .055, .012, .07, .035, 'refl', (0, 0, -a if 0 else 180 - a))
    if kind != 'cmdr': q.tube((c.x + .27, 0, .95), (c.x + .27, 0, 1.42), .078, 'cyls', 14); q.ball(c.x + .27, 0, 1.42, .078, 'cyls', (1, 1, .7), 14, 5, 0); q.tube((c.x + .27, 0, .86), (c.x + .27, 0, .95), .03, 'blk', 8); q.box(c.x + .2, 0, 1.18, .05, .26, .5, 'blk'); [q.box(c.x + .27, 0, z, .17, .17, .035, 'blk') for z in (1.08, 1.32)]
    return q.mesh('man_%s_%s' % (kind, pose))
def tent(W, D, H=2.4, m='tentw'):
    q = MB(); X, Y = W / 2, D / 2; [q.tube((a * X, b * Y, 0), (a * X, b * Y, H), .05, 'silv', 8) for a in (-1, 0, 1) for b in (-1, 1)]; k = 8
    for s in (-1, 1): q.raw([(x, s * Y * 1.04, H) for x in (-X * 1.03, X * 1.03)] + [(x, 0, H + 1.15) for x in (X * .8, -X * .8)], [(0, 1, 2, 3)], m); q.raw([(s * X * 1.03, y, H) for y in (-Y * 1.04, Y * 1.04)] + [(s * X * .8, 0, H + 1.15)], [(0, 1, 2)], m)
    for s in (-1, 1): q.box(0, s * Y * 1.04, H - .16, W * 1.03, .03, .34, 'tento'); q.box(s * X * 1.03, 0, H - .16, .03, D * 1.04, .34, 'tento')
    return q
