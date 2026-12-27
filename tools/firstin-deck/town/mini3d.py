"""입체 동네를 교안의 미니어처 그림(firstin-g-*)과 같은 모습으로(2026-12-27 사용자 요청: "출동중 영상이든 화면, 드론 영상송출 등 최대한 기본 베이스는 미니어처 싱크로율형태와 맞게 완성도 높혀줘").
그림에서 옮긴 것: 남회색 기와(모임지붕 · 박공지붕), 연보랏빛 돌 블록 벽 · 옅은 벽돌, 정사각 보도블록, 잎이 자잘하고 끝이 밝은 나무, 담장 밑 화단과 수국, 전깃줄, 푸른 저녁빛.
town.py 가 MINI=1 일 때 세 번 부른다: mini_parts()(조각 만들기 전) · mini_town()(바닥을 굳히기 전) · mini_light()(빛을 놓은 뒤). 조각 파일은 LIB 를 따로 쓴다."""
def tiled(k, c1, c2, mor, w, h, off=.5, flat_=False, ms=.018, rough=.85, bump=.35):
    """블록 줄눈. flat_ = 바닥(x, y), 아니면 벽(x + y, z)"""
    m = M[k]; t = m.node_tree; b = t.nodes['Principled BSDF']; tc = t.nodes.new('ShaderNodeTexCoord'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); cb = t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(tc.outputs['Object'], sp.inputs[0])
    if flat_: t.links.new(sp.outputs['X'], cb.inputs[0]); t.links.new(sp.outputs['Y'], cb.inputs[1])
    else: a = t.nodes.new('ShaderNodeMath'); t.links.new(sp.outputs['X'], a.inputs[0]); t.links.new(sp.outputs['Y'], a.inputs[1]); t.links.new(a.outputs[0], cb.inputs[0]); t.links.new(sp.outputs['Z'], cb.inputs[1])
    r = t.nodes.new('ShaderNodeTexBrick'); r.offset = off; r.inputs['Scale'].default_value = 1; r.inputs['Brick Width'].default_value = w; r.inputs['Row Height'].default_value = h; r.inputs['Mortar Size'].default_value = ms; r.inputs['Mortar Smooth'].default_value = .3
    for n, c in (('Color1', c1), ('Color2', c2), ('Mortar', mor)): r.inputs[n].default_value = lin(c)
    for l in list(b.inputs['Base Color'].links): t.links.remove(l)
    t.links.new(cb.outputs[0], r.inputs['Vector']); t.links.new(r.outputs['Color'], b.inputs['Base Color']); bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .03; bp.invert = True; t.links.new(r.outputs['Fac'], bp.inputs['Height']); t.links.new(bp.outputs['Normal'], b.inputs['Normal']); b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = 0
_mats0 = mats
def mats():
    _mats0()
    C = dict(org='D94E16', org2='B9430F', roofg='6E7285', tileg='333A4F', tiler='8A4A40', cream='D8D4DC', frame='EAE7EA', stone='D2CAD0', stone2='B5AEBB', belt='6A7088', wall='C6C0CB', curb='D3D0DA', road='50546C', line='EFEDF2', walk='BDBACB', ground='A9A7BA', leaf='3C6A1C', leaf2='6C962A', trunk='6B4C38', pole='A9A8B2', door='5A3E33', curt='4E7DA6', wdark='1C2D45')
    for k, c in C.items(): M[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin(c)
    for k, c in (('leaf3', 'A6C244'), ('fpink', 'DDA6CB'), ('fwhite', 'E9E6F2'), ('fviol', 'B48FD0'), ('soil', '4A3C36'), ('wire', '20222C')): M[k] = mat(k, c, .8, 0, 0)
    tiled('brick', 'B7917C', 'A67F6C', 'C9B8AE', .46, .15, ms=.014); tiled('stone', 'D4CCD3', 'CBC3CC', 'AFA7B4', 1.1, .5, ms=.014, bump=.25); tiled('cream', 'DBD8DF', 'D3CFD9', 'B9B4C2', .95, .42, ms=.012, bump=.22); tiled('wall', 'C9C4CF', 'BFB9C7', '9C96A6', .8, .4, ms=.014)
    tiled('walk', 'C3C0D0', 'B9B6C7', '9592A6', .62, .62, 0, True, .014); tiled('ground', 'AFADBF', 'A6A4B7', '8C899D', .9, .9, 0, True, .014)
    for q, c in zip([n for n in M['road'].node_tree.nodes if n.type == 'VALTORGB'][0].color_ramp.elements, ('515671', '62678A')): q.color = lin(c)      # 푸른 회색 아스팔트
    # 커튼 친 밝은 창: 세로 주름
    t = M['win'].node_tree; b = t.nodes['Principled BSDF']; tc = t.nodes.new('ShaderNodeTexCoord'); w = t.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'DIAGONAL'; w.inputs['Scale'].default_value = 1.5; w.inputs['Distortion'].default_value = .8; mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 0); r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('F0982A'); r.color_ramp.elements[1].color = lin('FFD873')
    t.links.new(tc.outputs['Object'], mp.inputs[0]); t.links.new(mp.outputs[0], w.inputs['Vector']); t.links.new(w.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .95
def mraw(vs, fs, m, name='rw'): me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update(); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o
def tiles(a, b, c, d, m, gap=.44, r=.105):
    """기와 한 면: a → b = 처마, d → c = 용마루(a 쪽이 d). 골을 따라 반원 기와 + 가로 겹침"""
    a, b, c, d = map(Vector, (a, b, c, d)); e = (b - a).normalized(); L = (b - a).length; n = e.cross(d - a).normalized(); n = n if n.z > 0 else -n; up = n.cross(e).normalized(); up = up if up.z > 0 else -up; h = (d - a).dot(up); x0, x1 = (d - a).dot(e), (c - a).dot(e); vs, fs = [a, b, c, d], [(0, 1, 2, 3)]
    def top(x): return h * (x / x0 if x < x0 and x0 > 1e-6 else (L - x) / (L - x1) if x > x1 and L - x1 > 1e-6 else 1)
    k = int(L / gap); xs = [(i + .5) * L / k for i in range(k)]
    for x in xs:
        t = top(x); q = int(max(1, t / .42)); 
        for j in range(q):      # 기왓장마다 아래쪽이 살짝 들려 겹쳐 보인다
            s0, s1 = t * j / q, t * (j + 1) / q; i0 = len(vs)
            for s, z in ((s0, r * 1.35), (s1, r * .75)): p = a + e * x + up * s; vs += [p - e * r * 1.5, p - e * r * .8 + n * z, p + e * r * .8 + n * z, p + e * r * 1.5]
            fs += [(i0 + u, i0 + u + 1, i0 + u + 5, i0 + u + 4) for u in range(3)] + [(i0, i0 + 1, i0 + 2, i0 + 3)]
    return mraw(vs, fs, m)
def ridge(p, q, m, r=.13): p, q = Vector(p), Vector(q); o = cyl(0, 0, 0, r, (q - p).length + .1, m, .03, v=10); o.location = (p + q) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (q - p).to_track_quat('Z', 'Y'); return o
def hiproof(W, D, z, rise, m):
    """모임지붕(긴 쪽 = x)"""
    x, y = W / 2, D / 2; g = max(0, x - y) + .3; A, B, C_, D4, P, Q = (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z), (-g, 0, z + rise), (g, 0, z + rise)
    o = [tiles(A, B, Q, P, m), tiles(C_, D4, P, Q, m), tiles(B, C_, Q, Q, m), tiles(D4, A, P, P, m), ridge(P, Q, m)] + [ridge(a, b, m, .11) for a, b in ((A, P), (D4, P), (B, Q), (C_, Q))]; return o + [box(0, 0, z - .06, W, D, .14, M['frame'], .02), box(0, 0, z - .2, W - .5, D - .5, .2, M['stone2'], .02)]
def cwin(x, z, w, h, y, **k): return window(x, z, w, h, y, **k)
def lowhip(m='tileg', wall_='cream', lit=(1, 1, 0)):
    """단층 모임지붕집"""
    W, D, H = 8.6, 7.2, 3.1; o = [box(0, 0, H / 2, W, D, H, M[wall_], .05), box(0, 0, .2, W + .1, D + .1, .4, M['stone2'], .03)] + hiproof(W + 1.5, D + 1.5, H + .1, 2.1, M[m]); k = 0
    for x in (-2.6, 1.0): o += window(x, 1.65, 1.9, 1.35, -D / 2, lit=lit[k % 3]); k += 1
    for s in (-1, 1): o += window(-1.4, 1.65, 1.5, 1.2, s * W / 2, lit=lit[k % 3], s=s, axis='y'); k += 1; o += window(s * 2, 1.65, 1.5, 1.2, D / 2, lit=lit[k % 3], s=1)
    return join(o + [box(3.1, -D / 2 - .02, 1.15, 1.05, .12, 2.2, M['door'], .03), box(3.1, -D / 2 - .7, .1, 1.9, 1.3, .2, M['stone2'], .03)], 'lowhip')
def gable(red=0, lit=(0, 1, 0, 1)):
    """2층 주택: red = 붉은 기와 + 흰 벽, 아니면 남회색 기와 + 벽돌"""
    W, D = 8, 7; w = M['cream'] if red else M['brick']; T_ = M['tiler' if red else 'tileg']; o = [box(0, 0, 1.45, W, D, 2.9, M['brick'], .05), box(0, 0, 4.25, W, D, 2.7, w, .05), box(0, 0, 2.9, W + .12, D + .12, .16, M['stone2'], .02), box(0, 0, 5.6, W + .16, D + .16, .16, M['frame'], .02)]
    X, Y, z0, z1 = W / 2 + .75, D / 2 + .6, 5.38, 7.7; o += [poly([(-W / 2, 5.55), (0, 7.45), (W / 2, 5.55)], D - .1, w, bev=.02), tiles((-X, -Y, z0), (-X, Y, z0), (0, Y, z1), (0, -Y, z1), T_), tiles((X, -Y, z0), (X, Y, z0), (0, Y, z1), (0, -Y, z1), T_), ridge((0, -Y, z1), (0, Y, z1), T_, .16)]
    a = math.degrees(math.atan2(z1 - z0, X)); L = math.hypot(X, z1 - z0); o += [box(s * X / 2, q * (Y - .04), (z0 + z1) / 2 - .1, L, .1, .24, M['frame'], .02, (0, s * a, 0)) for s in (-1, 1) for q in (-1, 1)]; k = 0
    for z in (1.6, 4.3):
        for x in (-2.2, 2.2):
            if z < 2 and x > 0: continue
            o += window(x, z, 1.7, 1.25, -D / 2, lit=lit[k % 4]); k += 1
        for s in (-1, 1): o += window(.3, z, 1.6, 1.2, s * W / 2, lit=lit[(k + (s > 0)) % 4], s=s, axis='y'); o += window(s * 1.9, z, 1.4, 1.2, D / 2, lit=lit[(k + 1) % 4], s=1)
    return join(o + [box(1.9, -D / 2 - .02, 1.15, 1.1, .12, 2.2, M['door'], .03), tiles((.75, -D / 2 - 1.15, 2.45), (3.05, -D / 2 - 1.15, 2.45), (3.05, -D / 2, 2.95), (.75, -D / 2, 2.95), T_, .3, .06)], 'gable')
def leaves(rnd, blobs, c0, r0, n, sz, tones=('leaf', 'leaf2', 'leaf3')):
    """잎 무더기: 안쪽 · 아래는 짙고 빛을 받는 위쪽 끝은 밝다"""
    B = {k: ([], []) for k in tones}
    for i in range(n):
        bx, by, bz, br = blobs[rnd.randrange(len(blobs))]; z = rnd.uniform(-1, 1); t = rnd.uniform(0, 2 * math.pi); q = math.sqrt(1 - z * z); v = Vector((q * math.cos(t), q * math.sin(t), z)); p = Vector((bx, by, bz)) * r0 + v * r0 * br * rnd.uniform(.88, 1.06); p.z += c0
        d = (v + Vector((rnd.uniform(-.7, .7), rnd.uniform(-.7, .7), rnd.uniform(-.1, .9)))).normalized(); u = d.orthogonal().normalized(); u = (u * math.cos(t * 3) + d.cross(u) * math.sin(t * 3)).normalized(); w = d.cross(u); s = sz * rnd.uniform(.75, 1.25)
        g = z * .75 + rnd.uniform(-.45, .45); vs, fs = B[tones[2] if g > .52 else tones[1] if g > -.12 else tones[0]]; b = len(vs); vs += [p + u * s, p + w * s * .55 + d * s * .2, p - u * s, p - w * s * .55 + d * s * .2]; fs.append((b, b + 1, b + 2, b + 3))
    return [mraw(vs, fs, M[k], 'lv') for k, (vs, fs) in B.items() if fs]
def tree(h=4.2, seed=0):
    rnd = random.Random(seed); r0, c0 = h * .31, h * .68; blobs = [(0, 0, 0, .9)] + [(math.cos(i * 2.4) * .62 * math.sqrt(1 - z * z), math.sin(i * 2.4) * .62 * math.sqrt(1 - z * z), z * .62, rnd.uniform(.40, .56)) for i, z in enumerate([-.55 + 1.5 * j / 17 for j in range(18)])]
    o = [cyl(0, 0, h * .24, .12, h * .5, M['trunk'], .02, v=10), ball(0, 0, c0, r0 * .8, M['leaf'])] + leaves(rnd, blobs, c0, r0, 7600, h * .023) + [box(0, 0, .03, 1.5, 1.5, .1, M['curb'], .02), box(0, 0, .06, 1.24, 1.24, .1, M['soil'], .02)]
    for i in range(4): a = i * 1.6 + .4; q = cyl(math.cos(a) * r0 * .3, math.sin(a) * r0 * .3, h * .5, .045, h * .22, M['trunk'], .01, (math.degrees(-math.sin(a) * .6), math.degrees(math.cos(a) * .6), 0), 8); o.append(q)
    return join(o, 'tree')
def hedge(L=5, seed=1):
    """담장 밑 화단: 둥근 관목이 이어진다"""
    rnd = random.Random(seed); n = int(L / .62); bl = [((-L / 2 + .35 + i * (L - .7) / (n - 1)), rnd.uniform(-.1, .1), 0, rnd.uniform(.44, .6)) for i in range(n)]
    return join([box(0, 0, .1, L, 1.0, .24, M['curb'], .03), box(0, 0, .16, L - .16, .84, .2, M['soil'], .02)] + [ball(x, y, .55, r * .8, M['leaf']) for x, y, z, r in bl] + leaves(rnd, bl, .55, 1.0, int(L * 420), .075), 'hedge')
def hydra(c='fpink', seed=3):
    """수국 한 무더기"""
    rnd = random.Random(seed); bl = [(rnd.uniform(-.7, .7), rnd.uniform(-.45, .45), rnd.uniform(-.1, .15), rnd.uniform(.4, .55)) for _ in range(6)]; o = [ball(x, y, z + .5, r * .82, M['leaf']) for x, y, z, r in bl] + leaves(rnd, bl, .5, 1.0, 1300, .075)
    for i in range(26):
        x, y, z, r = bl[i % 6]; t = rnd.uniform(0, 6.28); e = rnd.uniform(.15, 1.4); v = Vector((math.cos(t) * math.cos(e), math.sin(t) * math.cos(e), math.sin(e))); p = Vector((x, y, z + .5)) + v * r * 1.02; q = leaves(rnd, [(0, 0, 0, 1)], 0, rnd.uniform(.13, .18), 70, .045, (c, c, 'fwhite'))
        for j in q: j.location = p
        o += q
    return join(o, 'hydra')
_flat0 = flat
def flat(fl=3, m='stone', lit=(1, 0, 0, 1, 0)):
    """평지붕 다세대 + 옥상 화분"""
    me = _flat0(fl, m, lit); H = fl * 2.9; o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o); rnd = random.Random(fl); q = [o]
    for x, y in ((-4.2, -3.2), (-1.4, -3.3), (1.2, -3.3), (4.2, -1.2), (-4.3, .4)): q += [box(x, y, H + .25, 1.0, .6, .45, M['stone2'], .04), ball(x, y, H + .75, .36, M['leaf'])] + leaves(rnd, [(0, 0, 0, 1)], 0, .42, 260, .07); [setattr(z, 'location', (x, y, H + .78)) for z in q[-3:] if z.name.startswith('lv')]
    return join(q, 'flat')
def mini_parts(K): K.update(h1=lowhip(), h2=lowhip('tileg', 'cream', (0, 1, 1)), h3=lowhip('tiler', 'cream', (1, 0, 1)), g3=gable(0, (1, 0, 1, 0)), hy1=hydra('fpink', 3), hy2=hydra('fwhite', 5), hy3=hydra('fviol', 8), sh=hedge(3.2, 9), w4=wallrow(4, False))
def mini_town():
    """집 둘레의 담장 · 화단 · 수국, 전봇대 사이 전깃줄"""
    bpy.context.view_layer.update(); rf = random.Random(23); HK = {K[k]: k for k in K if k in ('g1', 'g2', 'g3', 'h1', 'h2', 'h3', 'f2', 'f3', 'f4')}; ob = list(bpy.context.scene.objects); H = [(o.location.x, o.location.y) for o in ob if o.data in HK or o.data is K.get('villa')]; T = [(o.location.x, o.location.y) for o in ob if o.data in (K['t1'], K['t2'], K['hd'], K['c1'], K['c2'], K['c3'])]
    if MODE == 'loop': ok = lambda x, y: abs(x) > 8.2
    else: bk = 'ev' in K; ok = lambda x, y: abs(y + 13) > 8.2 and abs(x - 62) > 8.2 and not (abs(x + 9.6) < 3.4 and -9 < y < 17) and not (abs(x) < 7.6 and abs(y) < 6.6) and not (bk and abs(x - .6) < 6.6 and 4 < y < 14.2) and not (MODE == 'feed' and abs(x - 24.5) < 7 and y > -8)
    far = lambda L, x, y, d: all((x - a) ** 2 + (y - b) ** 2 > d * d for a, b in L); n = 0
    for hx, hy in H:
        if MODE != 'loop' and math.hypot(hx, hy) > 78: continue
        for i in range(15):
            a = rf.uniform(0, 6.283); r = rf.uniform(5.4, 7.6); x, y = hx + r * math.cos(a), hy + r * math.sin(a)
            if not ok(x, y) or not far(T, x, y, 1.75) or min((abs(x - p) - 5.0 if abs(x - p) > abs(y - q) else abs(y - q) - 4.7) for p, q in H if abs(p - x) < 12 and abs(q - y) < 12) < 0: continue
            place(K[rf.choice(('hy1', 'hy2', 'hy3', 'sh', 'sh', 'sh', 'hy1'))], x, y, 0, rf.choice((0, 90)) + rf.uniform(-8, 8), rf.uniform(.85, 1.15)); T.append((x, y)); n += 1
    PL = [o for o in ob if o.data is K['pole']]; vs, fs = [], []
    for i, a in enumerate(PL):
        for b in PL[i + 1:]:
            d = Vector(b.location) - Vector(a.location)
            if not 12 < d.length < 32 or min(abs(d.x), abs(d.y)) > .6: continue
            for off in (-.85, .3, .85):
                s = Vector((-d.y, d.x, 0)).normalized() * off; P_ = [Vector(a.location) + d * (j / 12) + s + Vector((0, 0, 8.72 - 1.1 * 4 * (j / 12) * (1 - j / 12))) for j in range(13)]
                for p, q in zip(P_, P_[1:]): c = len(vs); w = Vector((0, 0, .022)); u = Vector((-d.y, d.x, 0)).normalized() * .022; vs += [p - w, p + u, p + w, p - u, q - w, q + u, q + w, q - u]; fs += [(c + e, c + (e + 1) % 4, c + 4 + (e + 1) % 4, c + 4 + e) for e in range(4)]
    if fs: mraw(vs, fs, M['wire'], 'wire')
    print('화단', n, '전깃줄', len(fs) // 48, flush=True)
def mini_light():
    """그림의 빛: 구름 낀 푸른 저녁, 그림자는 짙은 남보라, 벽의 앞면이 고르게 밝다"""
    e = rp.color_ramp.elements
    for q, c in zip(e, ('B3AAD0', '9A98CC', '7480BC')): q.color = lin(c)
    bg.inputs[1].default_value = .80; l.energy = 1.35; l.angle = R(9); l.color = (.90, .86, 1.0); so.rotation_euler = (R(46), R(-24), R(24)); s.view_settings.exposure = .16; s.view_settings.look = 'None'
    m = s.view_settings; m.use_curve_mapping = True; c = m.curve_mapping.curves[3]; c.points.new(.22, .165); c.points.new(.72, .755); m.curve_mapping.update()      # 그림처럼 그늘은 깊고 밝은 면은 또렷하게
