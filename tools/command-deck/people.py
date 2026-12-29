"""방화복 대원(레퍼런스: 「소방 레퍼런스」 방화복 · 헬멧 네 방향, 「입체 미니어처 그림체」 17 · 18장).
거리장(SDF)으로 한 벌의 옷을 빚고 반사띠 · 무릎 보호대 · 헬멧 형광 조각은 자리로 색을 나눈다. 앞 = -X. scene.py 가 kit.py 다음에 불러 쓴다."""
import numpy as np
bpy.utils.expose_bundled_modules(); import openvdb as vdb
DXP = .0105
def _grid(lo, hi, d=None): d = d or DXP; ax = [np.arange(a, b, d, dtype=np.float32) for a, b in zip(lo, hi)]; return np.meshgrid(*ax, indexing='ij'), d
def _seg(G, a, b, ra, rb, sx=1.0):
    """둥근 원뿔 막대까지의 거리(sx < 1 = 앞뒤로 납작)"""
    a, b = np.float32(a), np.float32(b); q = b - a; L = max(1e-6, float((q * q).sum())); p = [(G[i] - a[i]) for i in range(3)]; t = np.clip(sum(p[i] * q[i] for i in range(3)) / L, 0, 1); d = [(p[i] - t * q[i]) for i in range(3)]; return np.sqrt((d[0] / sx) ** 2 + d[1] ** 2 + d[2] ** 2) - (ra + (rb - ra) * t)
def _ell(G, c, r): return (np.sqrt(sum(((G[i] - c[i]) / r[i]) ** 2 for i in range(3))) - 1) * min(r)
def _smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def _un(L, k): r = L[0]; [None for q in L[1:] if (r := _smin(r, q, k)) is None]; return r
def _surf(f, lo, d, mats, pick, nm):
    g = vdb.FloatGrid(d * 3); f = np.clip(f, -d * 3, d * 3); g.copyFromArray(f.astype(np.float32)); g.transform = vdb.createLinearTransform([[d, 0, 0, 0], [0, d, 0, 0], [0, 0, d, 0], [*map(float, lo), 1]]); v, t, q = g.convertToPolygons(0.0, 0.0); v = np.asarray(v, np.float64); F_ = [tuple(int(i) for i in r[::-1]) for r in q] + [tuple(int(i) for i in r[::-1]) for r in t]
    me = bpy.data.meshes.new(nm); w = v.copy(); w[:, 0] *= -1; w[:, 1] *= -1; me.from_pydata(w.tolist(), [], F_); [me.materials.append(M[m]) for m in mats]; c = np.array([v[list(r)].mean(0) for r in F_]); me.polygons.foreach_set('material_index', pick(c).astype(np.int32)); me.polygons.foreach_set('use_smooth', [True] * len(F_)); me.update(); me.validate(); bm = __import__('bmesh').new(); bm.from_mesh(me); __import__('bmesh').ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nm, me); bpy.context.collection.objects.link(o); return o
def _bone(c, a, b): a, b = np.array(a, float), np.array(b, float); q = b - a; L = np.linalg.norm(q); t = ((c - a) @ q) / L; tt = np.clip(t, 0, L); return t, np.linalg.norm(c - a - tt[:, None] * q / L, axis=1), L
POSE = dict(      # 발 L · R, 무릎 앞 내밀기, 팔꿈치 · 손 L · R (앞 = +x, 왼쪽 = +y), 윗몸 숙임
 stand=((.03, .13), (-.03, -.13), (.02, .33, 1.20), (.09, .33, .95), (-.01, -.33, 1.20), (.06, -.33, .95), .02),
 walk=((.27, .10), (-.27, -.10), (-.13, .31, 1.21), (.02, .32, 1.00), (.14, -.30, 1.21), (.33, -.24, 1.12), .07),
 brace=((.25, .13), (-.24, -.14), (.18, .32, 1.20), (.47, .12, 1.12), (.06, -.33, 1.16), (.30, -.12, 1.06), .12),
 point=((.08, .13), (-.08, -.13), (.28, .33, 1.44), (.58, .33, 1.52), (-.02, -.33, 1.20), (.14, -.27, 1.00), .03),
 radio=((.05, .13), (-.05, -.13), (.00, .33, 1.20), (.07, .33, .95), (.17, -.32, 1.20), (.20, -.15, 1.47), .02),
 help=((.20, .12), (-.20, -.12), (.05, .40, 1.28), (.22, .52, 1.20), (.14, -.30, 1.21), (.33, -.24, 1.12), .14),
 sit=((.10, .13), (-.05, -.13), (.16, .28, 1.14), (.26, .10, 1.42), (.12, -.30, 1.10), (.30, -.18, .92), .30),
 therm=((.10, .13), (-.05, -.13), (.24, .27, 1.26), (.44, .10, 1.36), (.24, -.27, 1.26), (.44, -.10, 1.36), .05),
 panel=((.10, .13), (-.05, -.13), (.24, .30, 1.28), (.46, .22, 1.36), (.20, -.30, 1.16), (.42, -.18, 1.18), .06))
def walkpose(p):
    """걷는 한 걸음의 p(0~1) 자리 — 딛는 발은 뒤로, 드는 발은 앞으로"""
    ft = lambda q: (.29 * math.cos(q) - .02, .15 * max(0, -math.sin(q))); a, b = 2 * math.pi * p, 2 * math.pi * p + math.pi; (xl, zl), (xr, zr) = ft(a), ft(b); sw = math.cos(a)
    return ((xl, .10, zl), (xr, -.10, zr), (-.04 - .13 * sw, .31, 1.21), (.12 - .20 * sw, .30, 1.03 + .04 * abs(sw)), (-.04 + .13 * sw, -.31, 1.21), (.12 + .20 * sw, -.30, 1.03 + .04 * abs(sw)), .09)
def person(kind='crew', pose='stand', seed=0):
    """kind: crew(진압 · 검정) cmdr(지휘관 · 파랑) resc(구조 · 빨강) work(공장 작업자) · 끝에 M 을 붙이면 면체를 쓴다"""
    mask = kind.endswith('M'); kind = kind.rstrip('M'); WK_ = kind == 'work'; CT = 'wkcl' if WK_ else 'coat'
    fl, fr, el, hl, er, hr, ln = walkpose(int(pose[1:]) / 10) if pose[0] == 'w' and pose[1:].isdigit() else (walkpose(int(pose[1:]) / 10)[:2] + POSE['therm'][2:]) if pose[0] == 't' and pose[1:].isdigit() else POSE[pose]
    if WK_ and pose[0] == 'w' and pose[1:].isdigit(): ln = .20
    lf = {1: fl[2] if len(fl) > 2 else 0, -1: fr[2] if len(fr) > 2 else 0}; hm = dict(crew='hblk', cmdr='hblu', resc='hred', work='hyel')[kind]; bd = 'refo' if kind == 'cmdr' else 'refl'; O_ = []; rs = np.random.RandomState(seed + 3)
    hip = lambda s: (0, s * .095, .93); ank = {1: (fl[0] - .02, fl[1], .10 + lf[1]), -1: (fr[0] - .02, fr[1], .10 + lf[-1])}; kn = {s: tuple((np.array(hip(s)) + np.array(ank[s])) / 2 + np.array((.035 + .10 * abs(ank[s][0]) + 1.1 * lf[s], s * .012, .02))) for s in (1, -1)}
    ch = np.array((ln, 0, 1.38)); sh = {s: (ln - .005, s * .195, 1.435) for s in (1, -1)}; E_ = {1: el, -1: er}; Hn = {1: hl, -1: hr}; lo, hi = (-.62, -.52, -.02), (.78, .52, 2.02)
    def wr(G, a=.006, k=1.0): return a * (np.abs(np.sin(G[2] * 34 * k + 1.7 * np.sin(G[1] * 19 + seed) + 1.6 * np.sin(G[0] * 23))) ** 3 * -1.1 + np.abs(np.sin(G[2] * 21 * k - G[1] * 27 + 2.0 * np.sin(G[0] * 17 + 1.3))) ** 4 * -.9 + .5)
    # 바지
    G, d = _grid(lo, (.6, .5, 1.06)); f = _un([_seg(G, (0, -.045, .93), (0, .045, .93), .122, .122, .92)] + [q for s in (1, -1) for q in (_seg(G, hip(s), kn[s], .102, .086), _seg(G, kn[s], ank[s], .086, .084))], .05); f = f + wr(G, .0055); f = np.maximum(f, .085 + np.where(G[1] > 0, lf[1], lf[-1]) - G[2])
    for s in (1, -1): f = _smin(f, _ell(G, (kn[s][0] * .45 - .01, s * .172, .69), (.075, .035, .085)), .015)      # 옆 주머니
    def pk(c):
        r = np.zeros(len(c), int)
        for s in (1, -1):
            t, D, L = _bone(c, kn[s], ank[s]); m = (np.sign(c[:, 1]) == s) & (c[:, 2] < kn[s][2]); u = L - t; r[m & (u > .10) & (u < .205)] = 1; r[m & (u > .135) & (u < .17)] = 2; t2, D2, L2 = _bone(c, hip(s), kn[s]); k = (np.sign(c[:, 1]) == s) & (np.abs(c[:, 2] - kn[s][2] - .01) < .095) & (c[:, 0] > kn[s][0] + .035); r[k] = 3
        return r
    O_.append(_surf(f, lo, d, [CT, bd, 'refs', 'kneep'] if not WK_ else [CT] * 4, pk, 'tr'))
    # 윗옷
    G, d = _grid((-.45, -.52, .70), (.74, .52, 1.66)); L_ = [_seg(G, (0, -.03, .78), (ln * .5, -.02, 1.10), .200, .160, .86), _seg(G, (0, .03, .78), (ln * .5, .02, 1.10), .200, .160, .86), _seg(G, (ln * .5, 0, 1.10), ch, .176, .184, .82), _seg(G, (ln, -.11, 1.425), (ln, .11, 1.425), .098, .098, 1.0)]; L_ += [q for s in (1, -1) for q in (_seg(G, sh[s], E_[s], .084, .071), _seg(G, E_[s], np.array(Hn[s]) - (np.array(Hn[s]) - np.array(E_[s])) * .16, .071, .063))]; f = _un(L_, .06); f = _smin(f, _seg(G, (ln + .005, 0, 1.50), (ln + .012, 0, 1.585), .098, .094), .02) + wr(G, .0050, .95); f = np.maximum(f, np.maximum(.795 - G[2], G[2] - 1.60))
    for s in (1, -1): f = np.maximum(f, _seg(G, Hn[s], np.array(Hn[s]) + (np.array(Hn[s]) - np.array(E_[s])) * .5, -.03, -.03) * -1 - .06) if 0 else f
    f = _smin(f, _ell(G, (.155, .095, .90), (.02, .065, .055)), .012); f = _smin(f, _ell(G, (.155, -.095, .90), (.02, .065, .055)), .012)
    def pj(c):
        r = np.zeros(len(c), int); arm = np.full(len(c), 9.0); A = np.zeros(len(c), int)
        for s in (1, -1):
            for n, (a, b) in enumerate(((sh[s], E_[s]), (E_[s], Hn[s]))): t, D, L = _bone(c, a, b); dd = D - (.083 if n == 0 else .07); m = dd < arm; arm = np.where(m, dd, arm); u = t - (L * .42 if n == 0 else L * .52); A = np.where(m, np.where(np.abs(u) < .018, 2, np.where(np.abs(u) < .054, 1, 0)), A)
        ax = np.interp(c[:, 2], [.86, 1.12, 1.38], [0, ln * .5, ln]); tor = np.sqrt(((c[:, 0] - ax) / .84) ** 2 + c[:, 1] ** 2) - np.interp(c[:, 2], [.8, 1.1, 1.38], [.225, .178, .184]); T_ = np.zeros(len(c), int)
        for z in (.862, 1.255): T_ = np.where(np.abs(c[:, 2] - z) < .017, 2, np.where(np.abs(c[:, 2] - z) < .052, 1, T_))
        T_ = np.where(np.abs(c[:, 2] - 1.065) < .026, 3, T_); T_ = np.where((np.abs(c[:, 1]) < .006) & (c[:, 0] > ax) & (c[:, 2] < 1.5) & (T_ == 0), 4, T_); return np.where((tor < arm + .012) & (c[:, 2] < 1.44), T_, np.where(arm < .05, A, 0))
    O_.append(_surf(f, (-.45, -.52, .70), d, [CT, bd, 'refs', 'blk', 'seam'] if not WK_ else [CT, CT, 'refs', 'blk', CT], pj, 'jk'))
    # 장갑 · 장화
    for s in (1, -1):
        h = np.array(Hn[s]); dr = h - np.array(E_[s]); dr /= np.linalg.norm(dr); l0 = h - .13; G, d = _grid(l0, h + .15, .0075); sd = np.cross(dr, (0, 0, 1.0)); sd = sd / max(.2, np.linalg.norm(sd)); cur = np.array((.35, 0, 0)) if pose in ('radio', 'brace', 'panel') else np.array((.1, 0, -.1)); f = _un([_seg(G, h - dr * .06, h + dr * .02, .052, .044)] + [_seg(G, h + dr * .035 + sd * w, h + dr * (.098 - abs(w) * .5) + sd * w * 1.1 + cur * .06, .0155, .0145) for w in (-.028, -.009, .010, .029)] + [_seg(G, h + sd * .03 * s, h + dr * .035 + sd * .055 * s + cur * .05, .015, .013)], .012); O_.append(_surf(f, l0, d, ['glove'], lambda c: np.zeros(len(c)), 'gl'))
        a = (ank[s][0], ank[s][1], .10); l0 = (a[0] - .16, a[1] - .1, -.01); G, d = _grid(l0, (a[0] + .28, a[1] + .1, .24), .008); f = _un([_seg(G, (a[0], a[1], .06), (a[0], a[1], .17), .058, .056), _ell(G, (a[0] + .075, a[1], .055), (.125, .052, .050)), _ell(G, (a[0] - .02, a[1], .045), (.08, .053, .05))], .03); f = np.minimum(np.maximum(f, .022 - G[2]), np.maximum(f - .008, np.abs(G[2] - .012) - .014)); O_.append(_surf(f, l0, d, ['boot', 'sole'], lambda c: (c[:, 2] < .024).astype(int), 'bt')); O_[-1].location.z += lf[s]
    # 머리 · 헬멧
    hd = np.array((ln * 1.25 + .012, 0, 1.70)); l0 = hd - (.24, .22, .27); G, d = _grid(l0, hd + (.24, .22, .22), .0075); X, Y, Z = (G[i] - hd[i] for i in range(3)); f = _un([_ell(G, hd + (.0, 0, .0), (.098, .078, .118)), _ell(G, hd + (.022, 0, -.065), (.070, .056, .058)), _seg(G, hd + (-.012, 0, -.08), hd + (-.02, 0, -.17), .058, .062)], .03); f = _un([f, _ell(G, hd + (.103, 0, -.022), (.018, .013, .024)), _ell(G, hd + (.09, 0, -.07), (.012, .025, .010))], .012)
    def ph(c): q = c - hd; e = (np.abs(np.abs(q[:, 1]) - .033) < .014) & (np.abs(q[:, 2] - .008) < .0065) & (q[:, 0] > .06); b = (np.abs(np.abs(q[:, 1]) - .034) < .021) & (np.abs(q[:, 2] - .031) < .0055) & (q[:, 0] > .05); m = (np.abs(q[:, 1]) < .021) & (np.abs(q[:, 2] + .068) < .0045) & (q[:, 0] > .05); st = (np.abs(q[:, 0] + q[:, 2] * .35 - .012) < .010) & (np.abs(q[:, 1]) > .03) & (q[:, 2] < .04); u = q[:, 2] < -.128; return np.where(st | u, 3, np.where(e | b, 1, np.where(m, 2, 0)))
    O_.append(_surf(f, l0, d, ['skin', 'hair', 'lip', 'blk'], ph, 'hd'))
    c0 = np.array((-.012, 0, .045)); xx, yy, zz = X - c0[0], Y, Z - c0[2]; rr = np.sqrt((xx / .154) ** 2 + (yy / .130) ** 2 + (zz / .145) ** 2); low = -.055 - .030 * np.clip(-xx / .15, 0, 1) + .050 * np.clip(xx / .15, 0, 1) ** 1.5; sh_ = (rr - 1) * .13; sh_ = sh_ - .012 * np.exp(-(yy / .014) ** 2) * (zz > 0); ring = np.sqrt((xx / .151) ** 2 + (yy / .127) ** 2); br = np.maximum(np.abs(ring - 1) * .135 - .010, np.abs(zz - low) - .008); f = _smin(np.maximum(np.maximum(sh_, -(sh_ + .016)), low - zz), br, .012)
    def pc(c):
        q = c - hd - c0; a = np.degrees(np.arctan2(np.abs(q[:, 1]), q[:, 0])); z = q[:, 2]; w = (z > -.005) & (z < .036); k = (z - .015) * 160; out = np.sqrt((q[:, 0] / .154) ** 2 + (q[:, 1] / .130) ** 2 + (z / .145) ** 2) > .975; return ((w & ((a > 46 + k * 2) & (a < 76) | (a > 97 - k) & (a < 112 - k) | (a > 119 - k) & (a < 171))) & out).astype(int)
    O_.append(_surf(f, l0, d, [hm, 'refl' if not WK_ else hm], pc, 'hm'))
    v = np.clip(-(Z + .015) / .15, 0, 1); rb = .118 + .045 * v; rg = np.sqrt((X + .012) ** 2 + (Y * 1.06) ** 2); an = np.degrees(np.arctan2(np.abs(Y), X + .012)); f = np.maximum(np.maximum(np.abs(rg - rb - .004 * np.sin(an * .22)) - .007, np.abs(Z + .085) - .075), (78 - an) * .0022); None if WK_ else O_.append(_surf(f, l0, d, ['nape'], lambda c: np.zeros(len(c)), 'np'))
    q = MB(); W3 = lambda p: (-p[0], -p[1], p[2])
    if mask:      # 면체: 검은 틀 · 투명창 · 흡기구와 호스
        m_ = hd + np.array((.062, 0, -.022)); q.ball(*W3(m_), .082, 'blk', (.72, .84, 1.12), 20, 12); q.ball(*W3(m_ + np.array((.012, 0, .022))), .078, 'glsM', (.72, .80, .74), 20, 12); a_ = hd + np.array((.118, 0, -.085)); q.tube(W3(a_), W3(a_ + np.array((.045, 0, -.012))), .030, 'fend', 14)
        if not WK_: q.pipe([W3(p_) for p_ in (a_ + np.array((.02, -.02, -.02)), hd + np.array((.13, -.09, -.22)), hd + np.array((.06, -.18, -.33)), hd + np.array((-.08, -.21, -.36)))], .013, 'blk', 8)
    if WK_:
        me = (O_.append(put(q.mesh('gear', .004, 1))) if q.v else None, join(O_, 'man_work_%s' % pose))[1]; return me
    p = hd + c0 + np.array((.146, 0, .058)); q.ball(*W3(p), .017, 'gold', (.55, .8, 1.1), 10, 6); [q.ball(*W3(p + np.array((-.004, s * .024, .006))), .02, 'gold', (.35, 1.1, .5), 10, 6) for s in (1, -1)]
    # 공기호흡기: 은색 용기 · 등판 · 멜빵 · 게이지 (지휘관도 레퍼런스대로 멘다)
    bx = lambda z: np.interp(z, [.86, 1.12, 1.38], [0, ln * .5, ln]) - .165; T0 = lambda z, dx, y=0: W3((bx(z) - dx, y, z))
    q.tube(T0(1.02, .092), T0(1.40, .092), .076, 'cyls', 24); q.ball(*T0(1.40, .092), .076, 'cyls', (1, 1, .85), 24, 8, 0); q.ball(*T0(1.02, .092), .076, 'cyls', (1, 1, .7), 24, 9); q.tube(T0(.93, .092), T0(.98, .092), .024, 'silv', 12); q.tube(T0(.945, .092, -.05), T0(.945, .092, .05), .021, 'blk', 12)
    for z in (1.12, 1.33): q.tube(T0(z - .016, .092), T0(z + .016, .092), .081, 'blk', 24)
    q.box(*T0(1.22, .008), .035, .20, .46, 'blk'); q.box(*T0(1.04, .012), .06, .29, .09, 'blk')
    for s in (1, -1):
        fx = lambda z, y: np.interp(z, [.86, 1.12, 1.38, 1.5], [0, ln * .5, ln, ln]) + .82 * math.sqrt(max(0, .190 ** 2 - y * y)) + .006
        P = [(bx(1.38) - .0, s * .085, 1.40), (ln - .07, s * .108, 1.525), (ln + .02, s * .115, 1.538), (ln + .085, s * .115, 1.505), (fx(1.42, .115) - .02, s * .118, 1.42), (fx(1.30, .12), s * .122, 1.30), (fx(1.18, .13), s * .135, 1.18), (fx(1.09, .15) - .01, s * .155, 1.09)]; q.pipe([W3(p_) for p_ in P], .021, 'blk', 8)
    z = 1.335; q.box(*W3((fx(z, 0) + .002, 0, z)), .014, .24, .024, 'blk'); q.box(*W3((fx(z, 0) + .012, 0, z)), .014, .045, .034, 'trimg'); z = 1.065; q.box(*W3((fx(z, 0) + .004, 0, z)), .02, .075, .05, 'trimg')
    q.box(*W3((fx(1.33, .12) + .022, -.122, 1.315)), .035, .042, .095, 'tento'); g = (fx(1.38, .12) + .03, -.122, 1.385); q.tube(W3(g), W3((g[0] + .014, g[1], g[2])), .025, 'blk', 16); q.tube(W3((g[0] + .012, g[1], g[2])), W3((g[0] + .018, g[1], g[2])), .020, 'whiteP', 16)
    if pose == 'radio': h = np.array(Hn[-1]) + (.045, 0, .03); q.box(*W3(h), .032, .05, .125, 'blk'); q.tube(W3(h + (0, .014, .06)), W3(h + (0, .014, .20)), .006, 'blk', 6)
    if pose == 'therm' or (pose[0] == 't' and pose[1:].isdigit()):      # 열화상카메라: 두 손으로 들고 화면을 본다
        h = np.array((.50, 0, 1.40)); q.box(*W3(h), .10, .15, .13, 'blk'); q.box(*W3(h + (-.053, 0, .004)), .008, .12, .092, 'therS'); q.box(*W3(h + (0, 0, -.10)), .05, .045, .09, 'fend'); q.tube(W3(h + (.05, 0, .01)), W3(h + (.07, 0, .01)), .030, 'chr', 12)
    O_.append(put(q.mesh('gear', .004, 1))); me = join(O_, 'man_%s_%s' % (kind, pose)); return me
def pmats():
    for k, v in dict(refo=('FF6A1C', .6, 0, 0), kneep=('2A2B2E', .9, 0, 0), seam=('8B6637', .85), glove=('1D1E20', .8, 0, 0), boot=('141517', .42, 0, .3), sole=('0B0B0C', .9), hair=('17120F', .7, 0, 0), lip=('B9705C', .55), nape=('A87C42', .95, 0, 0), gold=('D9A93A', .3, .7)).items(): M[k] = mat(k, *v)
    M['refl'] = mat('refl', 'CDEB2C', .6, 0, 0); M['coat'] = mat('coat', 'B58C58', .95, 0, 0); M['skin'] = mat('skin', 'D9A47F', .55, 0, 0)
    M['refs'] = mat('refs', 'DDE0E2', .5, 0, 0)
    M['wkcl'] = mat('wkcl', '707B80', .9, 0, 0); M['hyel'] = mat('hyel', 'F0B51E', .35, 0, .3); M['glsM'] = mat('glsM', '3A4A55', .08, .2, .6); M['therS'] = mat('therS', 'FF7A2A', .4, 0, 0, 2.2)
    t = M['coat'].node_tree; N, L = t.nodes, t.links; tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 260; n.inputs['Detail'].default_value = 2; b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .25; b.inputs['Distance'].default_value = .002; L.new(tc.outputs['Object'], n.inputs['Vector']); L.new(n.outputs['Fac'], b.inputs['Height']); L.new(b.outputs[0], N['Principled BSDF'].inputs['Normal'])
