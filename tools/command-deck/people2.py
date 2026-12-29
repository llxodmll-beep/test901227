"""방화복 대원 2판(2026-12-29 사용자 요청 「소방관 디테일」 — 기준: 「입체 미니어처 그림체」 16 · 17장, 「아이콘 50종」 25~27번, 헬멧 네 방향).
people.py 다음에 불러 쓰면 person() 이 이 판으로 바뀐다. 띠 · 보호대는 점마다 거리를 적어 재질이 또렷하게 나눈다. 앞 = +x 로 빚고 -x 로 내보낸다."""
from scipy.ndimage import map_coordinates as _mc, gaussian_filter as gf
HH_ = globals().get('HH') or H_
person1 = person; HDQ = float(os.environ.get('HDQ', 1))      # 1 = 가까운 장면, 1.5 안팎 = 멀리 보이는 장면
sst = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
nrm = lambda v: np.asarray(v, float) / max(1e-9, np.linalg.norm(v))
W3 = lambda p: (-p[0], -p[1], p[2])
def _gr(lo, hi, d): d *= HDQ; ax = [np.arange(a, b, d, dtype=np.float32) for a, b in zip(lo, hi)]; return np.meshgrid(*ax, indexing='ij'), d
def _rbox(G, c, A, h, r):
    """둥근 모서리 상자. A = 세 축(행)"""
    p = [G[i] - np.float32(c[i]) for i in range(3)]; q = [np.abs(sum(p[i] * np.float32(A[k][i]) for i in range(3))) - np.float32(h[k] - r) for k in range(3)]; return np.sqrt(sum(np.maximum(x, 0) ** 2 for x in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r
def _skin(f, lo, d, mat_, nm, attr=None, col=None):
    g = vdb.FloatGrid(d * 3); g.copyFromArray(np.clip(f, -d * 3, d * 3).astype(np.float32)); g.transform = vdb.createLinearTransform([[d, 0, 0, 0], [0, d, 0, 0], [0, 0, d, 0], [*map(float, lo), 1]]); v, t, q = g.convertToPolygons(0.0, 0.0); v = np.asarray(v, np.float64); F_ = [tuple(int(i) for i in r) for r in q] + [tuple(int(i) for i in r) for r in t]
    me = bpy.data.meshes.new(nm); w = v.copy(); w[:, :2] *= -1; me.from_pydata(w.tolist(), [], F_); me.materials.append(M[mat_]); me.polygons.foreach_set('use_smooth', [True] * len(F_))
    p = [v[:, i] for i in range(3)]
    for k, fn in (attr or {}).items(): a = me.attributes.new(k, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(fn(p), np.float32))
    if col: c = np.ones((len(v), 4), np.float32); c[:, :3] = col(p); a = me.attributes.new('vc', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', c.ravel())
    me.update(); bm = __import__('bmesh').new(); bm.from_mesh(me); __import__('bmesh').ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nm, me); bpy.context.collection.objects.link(o); return o
class Fld:
    """거리장에 빛을 쏘아 겉면 자리와 바깥 방향을 찾는다(멜빵 · 주머니 · 버클을 옷에 붙인다)"""
    def __init__(s, f, lo, d): s.f, s.lo, s.d = f, np.array(lo, float), d
    def at(s, P): return _mc(s.f, ((np.atleast_2d(P) - s.lo) / s.d).T, order=1, mode='nearest')
    def ray(s, o, dr, far=.42):
        o, dr = np.array(o, float), nrm(dr); t = np.linspace(far, 0, 260); v = s.at(o + dr * t[:, None]); k = int(np.argmax(v < 0)); u = t[k] if k == 0 else t[k - 1] + (t[k] - t[k - 1]) * v[k - 1] / (v[k - 1] - v[k]); p = o + dr * u; e = .012; n = nrm([s.at(p + np.eye(3)[i] * e)[0] - s.at(p - np.eye(3)[i] * e)[0] for i in range(3)]); return p, n
def smooth(P, n=60, it=6):
    P = np.array(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Q = np.stack([np.interp(np.linspace(0, L[-1], n), L, P[:, i]) for i in range(P.shape[1])], 1)
    for _ in range(it): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    return Q
def strap(q, P, N, w, th, m, closed=False):
    """납작한 띠: P 를 따라, N 쪽이 바깥. w · th 는 수 또는 목록"""
    P, N = np.array(P), np.array(N); n = len(P); T_ = np.gradient(P, axis=0); 
    if closed: T_ = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    w = np.broadcast_to(w, n); th = np.broadcast_to(th, n); vs = []; sec = ((-1, 0), (-1, .55), (-.86, 1), (.86, 1), (1, .55), (1, 0))
    for p, t, nn, ww, hh in zip(P, T_, N, w, th): t = nrm(t); nn = nrm(nn - t * (nn @ t)); s = np.cross(t, nn); vs += [W3(p + s * a * ww / 2 + nn * (b * hh - .004)) for a, b in sec]
    k = len(sec); R_ = range(n if closed else n - 1); q.raw(vs, [(i * k + j, i * k + (j + 1) % k, ((i + 1) % n) * k + (j + 1) % k, ((i + 1) % n) * k + j) for i in R_ for j in range(k)] + ([] if closed else [tuple(range(k)), tuple((n - 1) * k + j for j in range(k - 1, -1, -1))]), m)
def hoseP(q, P, r, m, rib=0, n=10):
    P = smooth(P, 90 if rib else 40); T_ = np.gradient(P, axis=0); u = None; vs = []; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    for p, t, l in zip(P, T_, L): t = nrm(t); u = nrm(np.cross(t, (0, 0, 1)) if u is None else u - t * (u @ t)); v = np.cross(t, u); rr = r * (1 + (.16 * math.sin(l * rib) if rib else 0)); vs += [W3(p + (u * math.cos(a) + v * math.sin(a)) * rr) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    q.raw(vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)] + [tuple(range(n)), tuple(range((len(P) - 1) * n, len(P) * n))], m)
def frame(c, x, z):
    """c 에 놓고 물건의 앞(+x) · 위(+z)를 맞추는 행렬(MB.T 용, 물건은 앞 = +x 로 그린다)"""
    x = nrm(x); y = nrm(np.cross(z, x)); z = np.cross(x, y); m = Matrix.Identity(4)
    for i, v in enumerate((x, y, z)): m[0][i], m[1][i], m[2][i] = -v[0], -v[1], v[2]
    m[0][3], m[1][3], m[2][3] = -c[0], -c[1], c[2]; return m
def buckle(q, p, n, up, w=.05, h=.036):
    q.T = frame(p + n * .010, n, up); q.box(0, 0, 0, .016, w, h, 'plas'); q.box(.009, 0, 0, .006, w * .42, h * .62, 'blk'); [q.box(.007, s * w * .40, 0, .010, .006, h * 1.12, 'plas') for s in (1, -1)]; q.T = Matrix.Identity(4)
def facemask(q, T, back=False):
    """면체: 고무 테 · 투명창 · 흡기구(붉은 고리) · 옆 조임쇠"""
    q.T = T; n = 40; vs = []; ov = lambda a: (.074 * math.sin(a) * (1 - .16 * max(0, -math.cos(a))), .092 * math.cos(a) - .004)
    P = [np.array((-.030 * abs(math.sin(a)) ** 1.5 + .012, *ov(a))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    P = np.array(P); rv = []
    for i in range(n): t_ = nrm(P[(i + 1) % n] - P[i - 1]); u_ = nrm(np.cross(t_, (1, 0, 0))); v_ = np.cross(t_, u_); rv += [P[i] + (u_ * math.cos(b) + v_ * math.sin(b)) * .0125 for b in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
    q.raw(rv, [(i * 12 + j, i * 12 + (j + 1) % 12, ((i + 1) % n) * 12 + (j + 1) % 12, ((i + 1) % n) * 12 + j) for i in range(n) for j in range(12)], 'blk')
    if back: q.raw([p - (.012, 0, 0) for p in P], [tuple(range(n))], 'visB')
    for j in range(7): vs += [(.012 - .030 * abs(math.sin(a)) ** 1.5 * (1 - j / 6) + .034 * math.sin(j / 6 * math.pi / 2), *(np.array(ov(a)) * math.cos(j / 6 * math.pi / 2) * .97 + np.array((0, .012 * j / 6)))) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    q.raw(vs, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(6) for i in range(n)] + [tuple(6 * n + i for i in range(n))], 'visor')
    q.ball(.020, 0, -.050, .046, 'blk', (.72, .98, .82), 22, 12); q.tube((.040, 0, -.056), (.066, 0, -.064), .031, 'plas', 24, .027); q.tube((.064, 0, -.0635), (.071, 0, -.0655), .0275, 'mred', 24); q.tube((.070, 0, -.065), (.075, 0, -.0665), .021, 'blk', 20); [q.box(.0755, 0, -.0665 + k * .010, .002, .030, .003, 'plas') for k in (-1, 0, 1)]
    [q.tube((.026, s * .036, -.060), (.030, s * .054, -.066), .014, 'plas', 14) for s in (1, -1)]; [q.box(-.012, s * .078, z, .020, .010, .020, 'plas') for s in (1, -1) for z in (.034, -.036)]; q.T = Matrix.Identity(4)
def nozzle(q, a, b):
    """관창: 은색 결합구 · 손잡이 · 붉은 고리 · 톱니 앞머리"""
    a, b = np.array(a, float), np.array(b, float); q.T = frame(a, b - a, (0, 0, 1)); L = np.linalg.norm(b - a); Z = lambda t: (L * t, 0, 0)
    for t0, t1, r, m in ((0, .10, .036, 'silv'), (.09, .13, .040, 'silv'), (.13, .40, .029, 'plas'), (.40, .45, .036, 'silv'), (.45, .50, .034, 'mred'), (.51, .58, .037, 'mred'), (.58, .72, .034, 'plas'), (.72, .80, .042, 'blk'), (.80, 1.0, .052, 'plas')): q.tube(Z(t0), Z(t1), r, m, 28)
    [q.tube((L * t, 0, 0), (L * (t + .012), 0, 0), .0385, 'blk', 28) for t in (.53, .555)]; [q.box(L * .90, .052 * math.cos(k * math.pi / 9), .052 * math.sin(k * math.pi / 9), L * .19, .009, .009, 'blk', (k * 20, 0, 0)) for k in range(18)]; q.tube(Z(1.0), Z(1.004), .043, 'blk', 28); q.tube(Z(1.003), Z(1.012), .026, 'silv', 24); [q.tube((L * 1.004, .035 * math.cos(k), .035 * math.sin(k)), (L * 1.010, .035 * math.cos(k), .035 * math.sin(k)), .0045, 'silv', 8) for k in np.arange(0, 6.28, .628)]
    [q.pipe([(L * .16, s * .036, .0), (L * .18, s * .036, .085), (L * .34, s * .036, .085)], .008, 'plas', 8) for s in (1, -1)]; q.tube((L * .34, -.042, .085), (L * .34, .042, .085), .010, 'plas', 10); q.box(L * .26, 0, -.075, .032, .030, .11, 'plas', (0, -14, 0)); q.T = Matrix.Identity(4)
def radio_(q, T):
    q.T = T; q.box(0, 0, 0, .034, .058, .125, 'plas'); q.box(.019, 0, .020, .006, .044, .050, 'blk'); [q.box(.0225, 0, .004 + k * .009, .002, .036, .003, 'plas') for k in range(5)]; q.box(.018, 0, -.035, .005, .040, .026, 'blk'); q.tube((0, .018, .060), (0, .018, .080), .009, 'blk', 14, .008); q.tube((0, .018, .08), (0, .018, .20), .0065, 'blk', 12, .0045); q.ball(0, .018, .20, .007, 'blk'); q.tube((0, -.014, .060), (0, -.014, .076), .008, 'blk', 14); q.box(0, -.031, .018, .018, .006, .034, 'mred' if 0 else 'blk'); q.T = Matrix.Identity(4)
def _emblem():
    """소방새매(제공 로고)를 도드라진 금판으로"""
    if 'eaglemesh' in K: return K['eaglemesh']
    from PIL import Image as I_
    a = np.asarray(I_.open(HH_ + '/../../taestep/media/ref-logo/fire-symbol.png').convert('RGBA').resize((190, 88), 1)).astype(float) / 255; rgb = a[..., :3] * a[..., 3:] + (1 - a[..., 3:]); gold = np.clip((rgb[..., 0] - rgb[..., 2]) * 1.6, 0, 1); dark = (1 - rgb.max(-1)) if 0 else np.clip(1 - rgb[..., 0], 0, 1); on = np.maximum(gold, np.clip(dark * 1.5, 0, 1)) > .45; h = .0012 + .0022 * gf(gold, .7); H_, W_ = on.shape; id_ = {}; vs, fs, hs = [], [], []
    K['eaglemesh'] = (on, h, W_, H_); return K['eaglemesh']
HEADY = [0.]; RADIO = [False]      # 고개 돌림(도) · 오른손에 무전기(장마다 몸을 새로 만드는 배우용)
def person(kind='crew', pose='stand', seed=0):
    """kind: crew(진압 · 검정) cmdr(지휘관 · 파랑) resc(구조 · 빨강) work(공장 작업자: 작업복 · 노란 안전모) inv(화재조사관: 방화복 위 주황 조끼 · 검정 테두리 · 흰 체크 띠) · 끝에 M = 면체 착용"""
    mask = kind.endswith('M'); kind = kind.rstrip('M'); PP = POSE; WK = kind == 'work'
    fl, fr, el, hl, er, hr, ln = walkpose(int(pose[1:]) / 10) if pose[0] == 'w' and pose[1:].isdigit() else (walkpose(int(pose[1:]) / 10)[:2] + PP['therm'][2:]) if pose[0] == 't' and pose[1:].isdigit() else PP[pose]
    INV = kind == 'inv'; kind = 'crew' if INV else kind
    lf = {1: fl[2] if len(fl) > 2 else 0, -1: fr[2] if len(fr) > 2 else 0}; hm = dict(crew='hblk', cmdr='hblu', resc='hred', work='hyel')[kind]; CL = 'cloW' if WK else 'cloC' if kind == 'cmdr' else 'cloY'; O_ = []; ph0 = seed * 1.7
    hip = lambda s: (0, s * .098, .93); ank = {1: (fl[0] - .02, fl[1], .10 + lf[1]), -1: (fr[0] - .02, fr[1], .10 + lf[-1])}; kn = {s: tuple((np.array(hip(s)) + np.array(ank[s])) / 2 + np.array((.035 + .10 * abs(ank[s][0]) + 1.1 * lf[s], s * .012, .02))) for s in (1, -1)}
    ch = np.array((ln, 0, 1.38)); sh = {s: (ln - .005, s * .205, 1.435) for s in (1, -1)}; E_ = {1: np.array(el, float), -1: np.array(er, float)}; Hn = {1: np.array(hl, float), -1: np.array(hr, float)}
    def bone(p, a, b): a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; t = sum((p[i] - a[i]) * u[i] for i in range(3)); tt = np.clip(t, 0, L); return t, np.sqrt(sum((p[i] - a[i] - tt * u[i]) ** 2 for i in range(3))), L
    def fold(G, k, a, sd):      # 결이 있는 옷 주름: 골은 좁고 등은 둥글게
        w1 = 1.5 * np.sin(G[1] * 15 + sd) + 1.2 * np.sin(G[0] * 19 - sd * 2) + .8 * np.sin(G[2] * 11 + G[1] * 8); r = np.abs(np.sin(G[2] * k + w1)); r2 = np.abs(np.sin(G[2] * k * .62 - G[1] * 21 + 1.4 * np.sin(G[0] * 13 + sd))); return a * (1.0 - 1.15 * r ** .6 + .55 - .75 * r2 ** .6 + .25 * np.sin(G[1] * 41 + G[2] * 13 + sd) * np.sin(G[0] * 37))
    # ── 바지 ──
    def leg(p):      # 띠까지 거리 · 무릎 보호대까지 거리
        bd = np.full(p[0].shape, .5, np.float32); kd = np.full(p[0].shape, .5, np.float32)
        for s in (1, -1):
            t, D, L = bone(p, kn[s], ank[s]); my = p[1] * s > 0; bd = np.where(my & (p[2] < kn[s][2]), np.abs(L - t - .150), bd); ux = p[0] - kn[s][0]; b = p[1] - (kn[s][1] + s * .004); k = np.maximum(np.abs(p[2] - kn[s][2] - .006) - .088, np.abs(b) - .062); k = np.where(ux > .012, k, .05); kd = np.where(my, k, kd)
        return (bd * 0 + .5, kd * 0 + .5) if WK else (bd, kd)
    lo = (min(ank[1][0], ank[-1][0], 0) - .20, -.36, .04); G, d = _gr(lo, (max(kn[1][0], kn[-1][0], ank[1][0], ank[-1][0]) + .20, .36, 1.05), .0062)
    f = _un([_seg(G, (0, -.045, .93), (0, .045, .93), .128, .128, .92)] + [q for s in (1, -1) for q in (_seg(G, hip(s), kn[s], .112, .097), _seg(G, kn[s], ank[s], .095, .101))], .035); m = 0
    for s in (1, -1): m = m + np.exp(-((G[2] - kn[s][2] + .085) / .06) ** 2) * (G[1] * s > 0) * .5 + np.exp(-((G[2] - ank[s][2] - .03) / .05) ** 2) * (G[1] * s > 0) * .5
    f = f + fold(G, 23, .0105, ph0) * (.55 + m); bd, kd = leg(G); f = f - .0035 * sst(.047, .042, bd) - .0055 * sst(.003, -.004, kd); f = np.maximum(f, .075 + np.where(G[1] > 0, lf[1], lf[-1]) - G[2])
    for s in (1, -1):      # 건빵 주머니: 바깥 앞쪽, 덮개는 한 겹 위
        a_, b_ = np.array(hip(s)), np.array(kn[s]); ax = nrm(a_ - b_); n_ = nrm(np.array((.50, s * .86, 0)) - ax * (np.array((.50, s * .86, 0)) @ ax)); tg = np.cross(ax, n_); c = a_ * .42 + b_ * .58 + n_ * .100
        f = _smin(f, _rbox(G, c - ax * .012, (n_, tg, ax), (.026, .073, .082), .010), .007); f = np.minimum(f, _rbox(G, c + ax * .062 + n_ * .007, (n_, tg, ax), (.027, .078, .029), .008))
    O_.append(_skin(f, lo, d, CL, 'tr', dict(bd=lambda p: leg(p)[0], kd=lambda p: leg(p)[1], sd=lambda p: np.abs(p[2] - .098 - np.where(p[1] > 0, lf[1], lf[-1])))))
    # ── 윗옷 ──
    axx = lambda z: np.interp(z, [.86, 1.12, 1.38, 1.6], [0, ln * .5, ln, ln]).astype(np.float32)
    def coat(p):      # 띠 거리 · 박음질 거리
        arm = np.full(p[0].shape, 9., np.float32); A = np.full(p[0].shape, .5, np.float32); S_ = np.full(p[0].shape, .5, np.float32)
        for s in (1, -1):
            for n, (a, b) in enumerate(((sh[s], E_[s]), (E_[s], Hn[s]))): t, D, L = bone(p, a, b); dd = D - (.088 if n == 0 else .076); mm = dd < arm; arm = np.where(mm, dd, arm); A = np.where(mm, np.abs(t - (L * .44 if n == 0 else L * .50)), A); S_ = np.where(mm, np.abs(t - L * .775) if n else .5, S_)
        a0 = axx(p[2]); tor = np.sqrt(((p[0] - a0) / .84) ** 2 + p[1] ** 2) - np.interp(p[2], [.8, 1.1, 1.38], [.232, .184, .190]); T_ = np.minimum(np.abs(p[2] - .858), np.abs(p[2] - 1.245)); fr_ = p[0] > a0 + .05; Q = np.where(fr_ & (p[2] < 1.47), np.minimum(np.abs(np.abs(p[1]) - .034), np.abs(p[1] - .034 + .0) + 0), .5); Q = np.minimum(Q, np.abs(p[2] - .806)); Q = np.minimum(Q, np.where(np.abs(p[1]) < .20, np.abs(p[2] - 1.415 - .10 * np.abs(p[1])), .5)); it = (tor < arm + .012) & (p[2] < 1.44); return np.where(it, T_ * 0 + .5 if WK else T_, np.where((arm < .06) & (not WK), A, .5)), np.where(it, Q, np.where(arm < .06, S_, Q))
    lo = (min(-.27, el[0] - .13, er[0] - .13), -.52, .74); G, d = _gr(lo, (max(.30, hl[0], hr[0]) + .06, .52, 1.66), .0062)
    tor = _un([_seg(G, (0, -.03, .78), (ln * .5, -.02, 1.10), .208, .166, .86), _seg(G, (0, .03, .78), (ln * .5, .02, 1.10), .208, .166, .86), _seg(G, (ln * .5, 0, 1.10), ch, .182, .190, .82), _seg(G, (ln, -.115, 1.425), (ln, .115, 1.425), .100, .100, 1.0)], .06)
    tor = tor + .010 * np.exp(-((G[2] - 1.062) / .030) ** 2) - .006 * np.exp(-((G[2] - 1.135) / .045) ** 2) - .004 * np.exp(-((G[2] - .99) / .04) ** 2); fr_ = G[0] > axx(G[2]) + .04; tor = tor - .0045 * sst(.036, .031, np.abs(G[1])) * fr_ * (G[2] < 1.50)
    FT = Fld(tor.copy(), lo, d); arms = _un([q for s in (1, -1) for q in (_seg(G, sh[s], E_[s], .090, .077), _seg(G, E_[s], Hn[s] - (Hn[s] - E_[s]) * .20, .077, .070))], .035); m = sum(np.exp(-(((G[0] - E_[s][0]) ** 2 + (G[1] - E_[s][1]) ** 2 + (G[2] - E_[s][2]) ** 2) / .10 ** 2)) for s in (1, -1))
    f = _smin(tor + fold(G, 17, .0095, ph0 + 1), arms + fold(G, 27, .0105, ph0 + 2) * (.55 + .8 * m), .035); bd, sd = coat(G); f = f - .0035 * sst(.047, .042, bd) + .0035 * np.exp(-(sd / .0045) ** 2); f = np.maximum(f, np.maximum(.795 - G[2], G[2] - 1.56))
    # 깃: 두꺼운 고리 + 앞 여밈 덮개
    cx, cy = G[0] - ln - .012, G[1]; rc = np.sqrt((cx / 1.06) ** 2 + cy ** 2); zt = 1.585 - .10 * np.clip(cx, 0, .1) ; col_ = np.maximum(np.abs(rc - .098 - .02 * (1.58 - G[2])) - .0085, np.maximum(1.47 - G[2], G[2] - zt)); f = _smin(f, col_ - .003, .010); an = np.arctan2(cy, cx); f = np.minimum(f, np.maximum(np.abs(rc - .112 - .02 * (1.58 - G[2])) - .0065, np.maximum(np.abs(G[2] - 1.532) - .025, np.abs(an - .10) * .11 - .058)) - .002)
    for s in () if INV else (1, -1):      # 아래 앞주머니 + 덮개
        p_, n_ = FT.ray((0, 0, .985), (1, s * .62, 0)); up = nrm(np.array((0, 0, 1.)) - n_ * n_[2]); tg = np.cross(up, n_); f = _smin(f, _rbox(G, p_ - up * .040, (n_, tg, up), (.015, .064, .050), .008), .006); f = np.minimum(f, _rbox(G, p_ + up * .004 + n_ * .007, (n_, tg, up), (.015, .068, .021), .007))
    O_.append(_skin(f, lo, d, CL, 'jk', dict(bd=lambda p: coat(p)[0], sd=lambda p: coat(p)[1], kd=lambda p: np.full(len(p[0]), .5))))
    if INV:      # 화재조사 조끼(참고: 레퍼런스 050 여섯째 장의 화재조사대원)
        fv = tor - .017 + fold(G, 17, .006, ph0 + 1); arm_ = np.abs(G[1]) - (.172 + .05 * np.clip((1.25 - G[2]) / .3, 0, 1)); op_ = np.where(G[0] > axx(G[2]), .012 + .09 * np.clip((G[2] - 1.28) / .2, 0, 1) - np.abs(G[1]), -1.); cut_ = np.maximum(np.maximum(arm_, op_), np.maximum(.905 - G[2], G[2] - 1.505)); O_.append(_skin(np.maximum(fv, cut_), lo, d, 'vest', 'vt')); O_.append(_skin(np.maximum(fv - .003, np.maximum(cut_, -.022 - cut_)), lo, d, 'blk', 'vb')); FT = Fld((tor - .019).copy(), lo, d)
        qv = MB(); R_ = [FT.ray((axx(1.165), 0, 1.165), (math.cos(a), math.sin(a), 0)) for a in np.linspace(.12, 2 * math.pi - .12, 73)]; P = np.array([a for a, b in R_]); N = np.array([nrm((b[0], b[1], 0)) for a, b in R_]); strap(qv, P + N * .002, N, .050, .004, 'whiteP')
        for r_ in range(2):
            for i in range(r_, 72, 2): qv.T = frame(P[i] * .5 + P[i + 1] * .5 + N[i] * .006, N[i], (0, 0, 1)); qv.box(0, 0, .0115 * (1 - 2 * r_), .003, float(np.linalg.norm(P[i + 1] - P[i])) * .95, .019, 'blk')
        qv.T = Matrix.Identity(4); O_.append(put(qv.mesh('vband', .0008, 1)))
    # ── 장갑 ──
    grip = {1: 0, -1: 0}; hold = {}; NZ = None
    RD = pose == 'radio' or RADIO[0]
    if RD: grip[-1] = 1
    if pose in ('noz', 'brace', 'panel') or 'therm' == pose or pose[0] == 't': grip = {1: 1, -1: 1}
    for s in (1, -1):
        h = Hn[s]; dr = nrm(h - E_[s]); pn = np.array((.05, -s, -.1)) if not grip[s] else np.array((.45, .9, .0)) if RD else np.array((.55, -s * .65, .45)); pn = nrm(pn - dr * (pn @ dr)); sv = np.cross(pn, dr); th_ = nrm(sv * (1 if sv[2] > 0 or (abs(sv[2]) < .5 and sv[0] > 0) else -1)); l0 = h - .15; G, d = _gr(l0, h + .17, .0042); c1, c2 = ((.20, .26, .30) if not grip[s] else (1.15, 1.45, .7)), .0
        P_ = [_rbox(G, h + dr * .020, (dr, th_, pn), (.050, .043, .021), .018), _seg(G, h - dr * .10, h - dr * .02, .050, .038)]; fg = []
        for i, w in enumerate((.031, .0105, -.0105, -.030)):
            b = h + dr * (.064 - .004 * abs(i - 1.3)) + th_ * w; a_ = 0; L_ = (.036, .027, .021); r = .0132 if i < 3 else .0118; pr = []
            for j in range(3): a_ += c1[j] * (1 + .10 * i); e = b + (dr * math.cos(a_) + pn * math.sin(a_)) * L_[j] * (1 if i < 3 else .84); pr.append(_seg(G, b, e, r, r * .95)); pr.append(_ell(G, b - pn * .003, (r * 1.10,) * 3)); b = e; r *= .95
            fg.append(_un(pr, .004))
        tb = h + th_ * .036 + dr * .004; te = tb + dr * .034 + th_ * .020 + pn * .016; tf = te + dr * .026 + pn * (.026 if grip[s] else .008); fg.append(_un([_seg(G, tb, te, .0165, .0145), _seg(G, te, tf, .0145, .0125)], .006)); f = _un(P_, .018); g_ = fg[0]
        for x in fg[1:]: g_ = np.minimum(g_, x)
        f = _smin(f, g_, .009); f = np.minimum(f, _rbox(G, h + dr * .018 - pn * .019, (dr, th_, pn), (.024, .025, .006), .005)); t_ = sum((G[i] - h[i]) * dr[i] for i in range(3)); f = f + .003 * np.exp(-((t_ + .046) / .006) ** 2) - .003 * np.exp(-((t_ + .066) / .012) ** 2); f = np.maximum(f, -.10 - t_); O_.append(_skin(f, l0, d, 'glove', 'gl')); hold[s] = (h + dr * .062 + pn * .038, dr, pn, th_)
    # ── 장화 ──
    q = MB()
    for s in (1, -1):
        a = (ank[s][0], ank[s][1], .10); l0 = (a[0] - .15, a[1] - .095, -.012); G, d = _gr(l0, (a[0] + .26, a[1] + .095, .26), .0050); X, Y, Z = G[0] - a[0], G[1] - a[1], G[2]; up_ = _un([_seg(G, (a[0] - .012, a[1], .07), (a[0] - .006, a[1], .165), .057, .050), _seg(G, (a[0] + .01, a[1], .066), (a[0] + .125, a[1], .052), .056, .053), _ell(G, (a[0] + .140, a[1], .056), (.076, .057, .041)), _ell(G, (a[0] - .035, a[1], .055), (.062, .054, .055))], .022); up_ = up_ - .003 * sst(.128, .134, X) - .003 * sst(-.040, -.048, X) * (Z < .11); up_ = np.maximum(up_, .024 - Z); plan = _un([_seg(G, (a[0] - .035, a[1], 0), (a[0] - .035, a[1], .03), .061, .061), _seg(G, (a[0] + .130, a[1], 0), (a[0] + .130, a[1], .03), .067, .067), _seg(G, (a[0] - .03, a[1], .015), (a[0] + .13, a[1], .015), .057, .062)], .03) if 0 else np.sqrt(((X - .052) / .152) ** 2 * 1.0 + 0) * 0 + (np.maximum(np.abs(X - .050) - .100, 0) ** 2 + Y ** 2) ** .5 - .066 + .010 * np.exp(-((X - .035) / .035) ** 2)
        so = np.maximum(plan, np.maximum(-Z, Z - .034)); so = np.maximum(so, -np.maximum(np.maximum(np.abs(((X + .5) % .030) - .015) - .0045, Z - .017), -(plan + .012))); f = np.minimum(up_, so - .001); O_.append(_skin(f, l0, d, 'boot', 'bt')); O_[-1].location.z += lf[s]
        for i in range(5): x0, z0 = a[0] + .080 - i * .021, .108 + lf[s] + i * .0125 + (.012 if i > 2 else 0); [q.tube(W3((x0, a[1] + e * .026, z0 - .006)), W3((x0 - .019, a[1] - e * .026, z0 + .006)), .0042, 'lace', 8) for e in (1, -1)]
    # ── 얼굴 ──
    q0, q, n0 = q, MB(), len(O_)
    hd = np.array((min(ln * 1.25, ln + .03) + .014, 0, 1.712 - .10 * max(0, ln - .12))); HS = 1.10; l0 = hd - (.15, .13, .24); G, d = _gr(l0, hd + (.16, .13, .16), .0036); X, Y, Z = (G[i] - np.float32(hd[i]) for i in range(3)); aY = np.abs(Y); e_ = lambda c, r: (np.sqrt(((X - c[0]) / r[0]) ** 2 + ((aY - c[1]) / r[1]) ** 2 + ((Z - c[2]) / r[2]) ** 2) - 1) * min(r)
    f = _un([e_((0, 0, .012), (.100, .081, .118)), e_((.020, 0, -.058), (.072, .061, .064)), e_((.012, .040, -.062), (.050, .024, .036))], .028); f = _smin(f, e_((.074, 0, -.098), (.018, .024, .016)), .020); f = _smin(f, e_((.066, .040, -.026), (.022, .022, .020)), .024); f = _smin(f, e_((.084, .030, .032), (.014, .030, .008)), .016); f = -_smin(-f, e_((.108, .033, .009), (.017, .021, .0125)), .012)
    f = _smin(f, e_((.080, .033, .008), (.0165, .0165, .0150)), .003)
    for z0, x0, z1, x1, r0, r1 in ((.020, .094, -.022, .1125, .0068, .0098),): f = _smin(f, _seg(G, hd + (x0, 0, z0), hd + (x1, 0, z1), r0, r1), .012)
    f = _smin(f, e_((.103, .0105, -.027), (.0095, .0072, .0068)), .006); f = _smin(f, e_((.0895, 0, -.0545), (.0120, .0225, .0058)), .006); f = _smin(f, e_((.0885, 0, -.0655), (.0115, .0180, .0064)), .005); f = f + .0022 * np.exp(-((Z + .0598) / .0022) ** 2 - (Y / .022) ** 4) * (X > .06); f = _un([f, _seg(G, hd + (-.012, 0, -.09), hd + (-.02, 0, -.22), .058, .064)], .018); f = _smin(f, e_((-.002, .082, -.004), (.018, .009, .030)), .006)
    lc = lambda h_: np.array([((int(h_[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)])
    def fc(p):
        x, y, z = p[0] - hd[0], p[1] - hd[1], p[2] - hd[2]; ay = np.abs(y); n = len(x); C = np.tile(lc('D99C70'), (n, 1)); mx = lambda c, a_: C * (1 - a_[:, None]) + lc(c) * a_[:, None]; fr = x > .045
        C = mx('D08F74', .45 * np.exp(-((ay - .044) / .020) ** 2 - ((z + .026) / .018) ** 2) * fr); C = mx('CC8A70', .4 * np.exp(-(y / .014) ** 2 - ((z + .026) / .012) ** 2) * (x > .09)); C = mx('B98468', .5 * sst(-.105, -.14, z))
        lp = 1 - sst(.8, 1.15, np.sqrt((y / .0225) ** 2 + ((z + .0600) / np.where(z > -.06, .0090 - .0020 * np.exp(-(y / .004) ** 2), .0105)) ** 2)); C = mx('BC6E60', .85 * lp * fr); C = mx('6E3630', (1 - sst(.0008, .0024, np.abs(z + .0598 + .05 * ay ** 1.2 * 0))) * (ay < .021) * fr)
        u = (ay - .033) / .0165; hi_ = .0085 + .0062 * np.clip(1 - u * u, 0, 1) ** .7 + .0010 * u; lo_ = .0085 - .0052 * np.clip(1 - u * u, 0, 1) ** .8 + .0010 * u; ins = sst(-.0006, .0006, np.minimum(hi_ - z, z - lo_)) * (np.abs(u) < 1) * fr; C = mx('E9E4DC', ins); r = np.hypot(ay - .0325, z - .0093); C = mx('3A2418', ins * (1 - sst(.0066, .0078, r))); C = mx('0C0908', ins * (1 - sst(.0032, .0042, r))); C = mx('FFFFFF', ins * (1 - sst(.0010, .0018, np.hypot(ay - .0303, z - .0118))))
        lid = (1 - sst(.0008, .0022, np.abs(z - hi_ - .0006))) * (np.abs(u) < 1.12) * fr; C = mx('1D1512', lid); C = mx('8E5F49', .5 * (1 - sst(.0006, .0018, np.abs(z - hi_ - .0050))) * (np.abs(u) < 1) * fr); C = mx('9A6650', .5 * (1 - sst(.0006, .0016, np.abs(z - lo_ + .0006))) * (np.abs(u) < 1) * fr)
        bu = (ay - .036) / .025; bz = .0295 + .0045 * np.clip(bu + .4, -1.4, 1) - .0050 * np.clip(bu - .25, 0, 1); bh = .0052 * np.clip(1.05 - .55 * np.clip(bu, -1, 1), .1, 1.4); C = mx('17110E', (1 - sst(.7, 1.15, np.abs(z - bz) / bh)) * (1 - sst(.92, 1.06, np.abs(bu))) * fr); C = mx('17110E', sst(.066, .072, ay) * sst(-.018, -.004, z) * (x < .052)); return C
    O_.append(_skin(f, l0, d, 'face', 'hd', col=fc))
    # ── 헬멧(챙 없는 둥근 모양 · 가운데 능선 · 말린 테두리) ──
    l0 = hd - (.24, .20, .20); G, d = _gr(l0, hd + (.22, .20, .22), .0046); c0 = np.array((-.012, 0, .045)); xx, yy, zz = (G[i] - np.float32(hd[i] + c0[i]) for i in range(3)); rr = np.sqrt((xx / .158) ** 2 + (yy / .134) ** 2 + (zz / .148) ** 2); low = -.055 - .034 * sst(.02, -.05, xx) + .066 * np.clip(xx / .15, 0, 1) ** 1.2; sh_ = (rr - 1) * .134; sh_ = sh_ - .011 * sst(.021, .013, np.abs(yy)) * sst(-.03, .02, zz) - .0035 * sst(.012, .004, zz - low - .012); br = np.sqrt((np.abs(np.sqrt((xx / .158) ** 2 + (yy / .134) ** 2) - np.sqrt(np.clip(1 - (low / .148) ** 2, .1, 1))) * .140) ** 2 + (zz - low) ** 2) - .0075; f = _smin(np.maximum(np.maximum(sh_, -(sh_ + .014)), low - zz), br, .008)
    if WK: f = _smin(f, np.maximum(np.maximum(np.abs(zz - low + .10 * np.clip(xx - .13, 0, 1)) - .0055, np.sqrt((np.clip(xx, .02, .9) / .200) ** 2 + (yy / .118) ** 2) * .16 - .16), .10 - xx), .010)      # 안전모 챙
    def hz(p):      # 형광 조각까지의 거리(안쪽 -)
        x, y, z = p[0] - hd[0] - c0[0], p[1] - hd[1], p[2] - hd[2] - c0[2]; a = np.degrees(np.arctan2(np.abs(y), x)); w = np.abs(z - .014) - .0185; k = (z - .014) * 260; g = np.minimum(np.maximum(w, np.maximum(40 + k * .8 - a, a - 72) * .0024), np.maximum(w, np.maximum(86 - k * .5 - a, a - 108 - k * .5) * .0024)); g = np.minimum(g, np.maximum(w, np.maximum(134 - a, a - 171) * .0024)); return g * 0 + .05 if WK else np.where(np.sqrt((x / .158) ** 2 + (y / .134) ** 2 + (z / .148) ** 2) > .97, g, .05)
    O_.append(_skin(f, l0, d, hm + '2', 'hm', dict(hz=hz))); el_ = lambda y, z: hd + c0 + np.array((.158 * math.sqrt(max(0, 1 - (y / .134) ** 2 - (z / .148) ** 2)), y, z))
    # 소방새매
    on, hh_, W_, H_ = _emblem(); id_, vs, fs = {}, [], []; sc_ = .094 / W_
    def vid(i, j):
        if (i, j) not in id_: y, z = (W_ / 2 - i) * sc_, (H_ / 2 - j) * sc_ + .046; b = el_(y, z); n_ = nrm((b - hd - c0) / np.array((.158, .134, .148)) ** 2); b[0] += .009 * 0 ; id_[i, j] = len(vs); vs.append(W3(b + n_ * (.010 * float(sst(.030, .008, abs(y))) + .003 + 1.3 * float(hh_[min(j, H_ - 1), min(i, W_ - 1)]))))
        return id_[i, j]
    for j in range(H_ - 1):
        for i in range(W_ - 1):
            if on[j, i]: fs.append((vid(i, j), vid(i, j + 1), vid(i + 1, j + 1), vid(i + 1, j)))
    if not WK: q.raw(vs, fs, 'gold')
    # 목 덮개(천) · 턱끈
    l0 = hd - (.24, .21, .23); G, d = _gr(l0, hd + (.10, .21, .02), .0052); X, Y, Z = (G[i] - np.float32(hd[i]) for i in range(3)); v = np.clip(-(Z + .02) / .17, 0, 1); an = np.degrees(np.arctan2(np.abs(Y), X + .012)); rg = np.sqrt((X + .012) ** 2 + (Y * 1.05) ** 2); f = np.maximum(np.maximum(np.abs(rg - .121 - .034 * v - .007 * v * np.sin(np.arctan2(Y, X + .012) * 9 + seed)) - .0050, np.abs(Z + .095) - .075), (84 + 6 * v - an) * .0024) - .002; np_ = lambda p: np.minimum(np.abs(p[2] - hd[2] + .160), np.abs(np.degrees(np.arctan2(np.abs(p[1]), p[0] - hd[0] + .012)) - 95) * .0024); WK or O_.append(_skin(f, l0, d, CL, 'np', dict(sd=np_, bd=lambda p: np.full(len(p[0]), .5), kd=lambda p: np.full(len(p[0]), .5))))
    if not mask:
        P = [hd + p_ for p_ in map(np.array, ((.030, .092, .000), (.030, .086, -.050), (.040, .068, -.092), (.062, .034, -.120), (.070, 0, -.127), (.062, -.034, -.120), (.040, -.068, -.092), (.030, -.086, -.050), (.030, -.092, .000)))]; P = smooth(P, 50, 4); C_ = hd + np.array((-.02, 0, -.03)); strap(q, P, [nrm(p_ - C_) for p_ in P], .017, .006, 'blk'); [buckle(q, hd + np.array((.036, s * .082, -.062)), nrm((.35, s, -.2)), (.1, 0, 1), .018, .022) for s in (1,)]
    [q.tube(W3(hd + np.array((-.012, s * .128, -.002))), W3(hd + np.array((-.012, s * .148, -.002))), .020, 'blk', 20, .017) for s in (1, -1)]
    if mask: facemask(q, frame(hd + np.array((.092, 0, -.022)), (1, 0, -.03), (0, 0, 1))); [strap(q, smooth([hd + np.array((.085, s * .080, z)), hd + np.array((.02, s * .100, z + .004)), hd + np.array((-.04, s * .102, z + .008))], 14, 2), [(0, s, 0)] * 14, .014, .005, 'blk') for s in (1, -1) for z in (.012, -.055)]
    O_.append(put(q.mesh('hgear', .0014, 2))); pv = Vector(W3(hd + np.array((-.012, 0, -.135)))); HS = 1.16
    hr_ = Matrix.Rotation(math.radians(HEADY[0]), 3, 'Z')
    for o in O_[n0:]: o.scale = (HS,) * 3; o.rotation_euler[2] = math.radians(HEADY[0]); o.location = pv - hr_ @ (pv * HS)
    q = q0; hs_ = lambda p: np.array(pv[:]) * (-1, -1, 1) + (np.array(p) - np.array(pv[:]) * (-1, -1, 1)) * HS
    if WK: return (put(q.mesh('gear', .002, 1)) and None) if 0 else ([O_.append(put(q.mesh('gear', .002, 1)))] if q.v else None, join(O_, 'man2_work%s_%s' % ('M' * mask, pose)))[1]
    # ── 공기호흡기 ──
    up = nrm((ln * .9 / .52 * .5, 0, 1)); bp, bn = FT.ray((axx(1.24), 0, 1.24), (-1, 0, 0)); bk = nrm(np.cross((0, 1, 0), up)) * -1; bk = bk if bk[0] < 0 else -bk; B0 = bp + bk * .020; q.T = frame(B0, bk, up)      # 물건 앞 = 등 바깥쪽
    q.box(0, 0, .0, .022, .175, .44, 'plas'); q.box(.010, 0, .02, .020, .115, .40, 'blk'); q.box(.006, 0, -.20, .045, .27, .085, 'blk'); [q.box(.008, s * .072, .10, .016, .020, .17, 'plas') for s in (1, -1)]; X0 = .096; q.tube((X0, 0, -.155), (X0, 0, .175), .0745, 'cyl2', 40, cap=False); q.ball(X0, 0, .175, .0745, 'cyl2', (1, 1, .92), 40, 12, 0); [q.ball(X0, 0, -.155, .0745, 'cyl2', (1, 1, .80), 40, 14)]
    for z in (-.075, .105): q.tube((X0, 0, z - .017), (X0, 0, z + .017), .0785, 'blk', 40); q.box(X0 + .078, .030, z, .012, .045, .036, 'plas')
    q.tube((X0, 0, -.245), (X0, 0, -.21), .021, 'silv', 18); q.tube((X0, 0, -.268), (X0, 0, -.240), .026, 'silv', 6); q.tube((X0, .026, -.254), (X0, .066, -.254), .020, 'blk', 14, .023); q.tube((X0, -.02, -.254), (X0 - .05, -.05, -.25), .012, 'silv', 12); q.T = Matrix.Identity(4)
    SP = {}
    for s in (1, -1):      # 어깨 멜빵: 등 → 어깨 위 → 가슴 → 허리
        R_ = [FT.ray((axx(z), s * y, z), (-1, 0, 0)) for y, z in ((.070, 1.30), (.082, 1.38))] + [FT.ray((ln + x, s * y, 1.40), (x * 3.2, 0, 1)) for x, y in ((-.060, .098), (-.030, .105), (0, .110), (.035, .112), (.065, .114))] + [FT.ray((axx(z), s * y, z), (1, 0, 0)) for y, z in ((.114, 1.44), (.114, 1.39), (.116, 1.33), (.120, 1.27), (.128, 1.20), (.140, 1.13), (.150, 1.08))]
        PN = smooth([np.r_[a, b] for a, b in R_], 64, 5); P, N = PN[:, :3] + PN[:, 3:] * .002, PN[:, 3:]; k = np.arange(64) / 63; pad = sst(.10, .16, k) * sst(.66, .60, k); strap(q, P, N, .040 + .032 * pad, .010 + .013 * pad, 'web'); i0, i1 = int(64 * .15), int(64 * .61); strap(q, P[i0:i1] + N[i0:i1] * .020, N[i0:i1], .030, .008, 'plas'); SP[s] = (P, N)
        i = int(64 * .70); t = nrm(P[i + 1] - P[i - 1]); q.T = frame(P[i] + N[i] * .013, N[i], -t); q.box(0, 0, 0, .012, .050, .030, 'plas'); q.box(.007, 0, .004, .004, .034, .006, 'blk'); q.T = Matrix.Identity(4)
    at = lambda s, z: (lambda i: (SP[s][0][i], SP[s][1][i]))(34 + int(np.argmin(np.abs(SP[s][0][34:, 2] - z))))
    def belt(z, w, th, y0=None, n=72):
        A = np.linspace(-math.pi, math.pi, n, endpoint=False) if y0 is None else np.linspace(-y0, y0, 26); R_ = [FT.ray((axx(z), 0, z), (math.cos(a), math.sin(a), 0)) for a in A]; P = np.array([a for a, b in R_]); N = np.array([nrm((b[0], b[1], 0)) for a, b in R_]); strap(q, P + N * .004, N, w, th, 'web', closed=y0 is None); return R_
    belt(1.062, .046, .011); p_, n_ = FT.ray((axx(1.062), 0, 1.062), (1, 0, 0)); buckle(q, p_ + n_ * .010, n_, (0, 0, 1), .074, .052); belt(1.345, .024, .009, .62); p_, n_ = FT.ray((axx(1.345), 0, 1.345), (1, .0, 0)); buckle(q, p_ + n_ * .006, n_, (0, 0, 1), .056, .036)
    for s in (1, -1): p_, n_ = FT.ray((axx(1.05), 0, 1.05), (.55, s * .9, 0)); q.T = frame(p_ + n_ * .026, n_, (0, 0, 1)); q.box(0, 0, -.004, .034, .066, .082, 'blk'); q.box(.018, 0, .018, .006, .068, .034, 'plas'); q.T = Matrix.Identity(4)
    # 손전등(주황 ㄱ자) · 압력계
    p_, n_ = at(-1, 1.335); q.T = frame(p_ + n_ * .036, nrm((1, 0, .12)), (0, 0, 1)); q.box(0, 0, -.030, .036, .038, .130, 'tento'); [q.box(.019, 0, -.050 + k * .013, .003, .026, .005, 'torD') for k in range(5)]; q.tube((-.022, 0, .056), (.030, 0, .056), .027, 'tento', 26); q.tube((.028, 0, .056), (.038, 0, .056), .029, 'plas', 26); q.tube((.037, 0, .056), (.0395, 0, .056), .0235, 'lens', 24); q.ball(.038, 0, .056, .008, 'silv'); q.T = Matrix.Identity(4)
    p1, n1 = at(1, 1.225); p0, n0 = at(1, 1.47); g = p1 + n1 * .040 + np.array((0, .012, 0)); hoseP(q, [SP[1][0][16] + SP[1][1][16] * .028, SP[1][0][24] + SP[1][1][24] * .032, p0 + n0 * .034, at(1, 1.38)[0] + n0 * .040, g + (0, 0, .055), g + (0, 0, .026)], .0065, 'blk'); q.T = frame(g, nrm((1, .15, .25)), (0, 0, 1)); q.tube((-.012, 0, 0), (.012, 0, 0), .030, 'blk', 30); q.tube((.011, 0, 0), (.014, 0, 0), .0255, 'whiteP', 28); [q.box(.0148, .019 * math.sin(a), .019 * math.cos(a), .001, .0022, .006, 'blk', (-math.degrees(a), 0, 0)) for a in np.linspace(-2.2, 2.2, 9)]; q.box(.0152, .004, .006, .0012, .002, .022, 'mred', (-30, 0, 0)); q.ball(.015, 0, 0, .003, 'blk'); q.T = Matrix.Identity(4)
    # 면체: 쓰거나 가슴에 건다
    if mask: m0 = hs_(hd + np.array((.118, .040, -.092))); hoseP(q, [m0, m0 + (.030, .055, -.055), (ln + .165, .170, 1.50), (ln + .11, .180, 1.42), at(1, 1.33)[0] + (.03, .03, 0)], .0135, 'blk', 420)
    elif kind == 'crew':
        p_, n_ = FT.ray((axx(1.30), .030, 1.30), (1, 0, 0)); c = p_ + n_ * .052; T_ = frame(c, nrm((1, .10, .10)), (0, -.10, 1)); facemask(q, T_, True); hoseP(q, [c + (0, .055, .07), c + (-.02, .07, .16), at(1, 1.46)[0] + at(1, 1.46)[1] * .030, SP[1][0][22] + SP[1][1][22] * .034], .009, 'blk'); hoseP(q, [c + (0, -.055, .07), c + (-.02, -.06, .17), (ln + .10, -.075, 1.50), (ln + .05, -.10, 1.555)], .006, 'blk')
    if RD: c, dr, pn, th_ = hold[-1]; radio_(q, frame(c - pn * .006 + np.array((0, 0, .022)), (.80, .60, 0), (0, .10, 1)))
    if pose == 'noz': A_ = hold[-1][0] + (0, 0, .070); u = nrm(hold[1][0] + (0, 0, .018) - A_); a = A_ - u * .135; nozzle(q, a, a + u * .52)
    if pose == 'therm' or (pose[0] == 't' and pose[1:].isdigit()): h = np.array((.50, 0, 1.40)); q.T = frame(h, (1, 0, 0), (0, 0, 1)); q.box(0, 0, 0, .11, .16, .135, 'plas'); q.box(-.056, 0, .004, .008, .128, .096, 'therS'); q.box(0, 0, -.10, .05, .045, .09, 'blk'); q.tube((.05, 0, .01), (.075, 0, .01), .032, 'chr', 20); q.T = Matrix.Identity(4)
    O_.append(put(q.mesh('gear', .0022, 2))); return join(O_, 'man2_%s%s_%s' % (kind, 'M' * mask, pose))
POSE['noz'] = ((.10, .15), (-.08, -.15), (.15, .33, 1.17), (.31, .13, 1.08), (.00, -.36, 1.16), (.15, -.16, 1.00), .03)
def pmats2():
    G_ = lambda h: tuple([((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)] + [1])
    for k, v in dict(vest=('C8420E', .80), plas=('232528', .42, .05), web=('141517', .72), mred=('C8201C', .35, .2), lace=('1C1D1F', .8), torD=('B8480C', .6), visB=('20262C', .5), lens=('F2F4F5', .12, .3), cyl2=('C4C7CA', .30, .85), gold=('E0AE3C', .28, .85), glove=('1A1B1D', .62), boot=('1B1C1E', .66)).items(): M[k] = mat(k, *v)
    M['visor'] = mat('visor', '7F97A8', .05, 0, .8); b = M['visor'].node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value = .30
    x = M['face'] = mat('face', 'E0AC86', .48); N, L = x.node_tree.nodes, x.node_tree.links; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'vc'; p = N['Principled BSDF']; L.new(a.outputs['Color'], p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value = .12; p.inputs['Subsurface Scale'].default_value = .01
    def th(N, L, at_, lim):      # 거리 < lim 이면 1 (가장자리만 살짝 부드럽게)
        a = N.new('ShaderNodeAttribute'); a.attribute_name = at_; r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lim + .0006; r.inputs['From Max'].default_value = lim - .0006; L.new(a.outputs['Fac'], r.inputs['Value']); return r.outputs[0]
    def mixc(N, L, f_, A, B_):
        m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; L.new(f_, m.inputs['Factor'])
        for i, v in ((6, A), (7, B_)): L.new(v, m.inputs[i]) if hasattr(v, 'links') else setattr(m.inputs[i], 'default_value', v)
        return m.outputs[2]
    for nm, bandc in (('cloY', 'D6F51E'), ('cloC', 'FF5F12'), ('cloN', 'D6F51E'), ('cloW', 'D6F51E')):
        WC = nm == 'cloW'; x = M[nm] = mat(nm, 'B58C58', .92); N, L = x.node_tree.nodes, x.node_tree.links; p = N['Principled BSDF']; p.inputs['Specular IOR Level'].default_value = .12; p.inputs['Coat Weight'].default_value = 0; p.inputs['Sheen Weight'].default_value = .15; tc = N.new('ShaderNodeTexCoord'); n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 9; n1.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], n1.inputs['Vector']); c = mixc(N, L, n1.outputs['Fac'], G_('4A5F74' if WC else '9A7A4C'), G_('5E7488' if WC else 'B8945E')); geo = N.new('ShaderNodeNewGeometry'); pr = N.new('ShaderNodeMapRange'); pr.inputs['From Min'].default_value = .44; pr.inputs['From Max'].default_value = .50; pr.inputs['To Min'].default_value = .55; pr.inputs['To Max'].default_value = 0; L.new(geo.outputs['Pointiness'], pr.inputs['Value']); c = mixc(N, L, pr.outputs[0], c, G_('33424F' if WC else '6E4E2A')); s = th(N, L, 'sd', .0030); c = mixc(N, L, s, c, G_('36485A' if WC else '86663C')); c = mixc(N, L, th(N, L, 'bd', .0405), c, G_(bandc)); c = mixc(N, L, th(N, L, 'bd', .0165), c, G_('BFC4C8')); c = mixc(N, L, th(N, L, 'kd', 0), c, G_('2C2D30')); L.new(c, p.inputs['Base Color'])
        vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 420; L.new(tc.outputs['Object'], vo.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .22; b.inputs['Distance'].default_value = .0015; L.new(vo.outputs['Distance'], b.inputs['Height']); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.3); mp.inputs['Rotation'].default_value = (.35, .25, 0); L.new(tc.outputs['Object'], mp.inputs[0]); nw = N.new('ShaderNodeTexNoise'); nw.noise_type = 'RIDGED_MULTIFRACTAL'; nw.inputs['Scale'].default_value = 6.5; nw.inputs['Detail'].default_value = 2.5; nw.inputs['Distortion'].default_value = .7; L.new(mp.outputs[0], nw.inputs['Vector']); b2 = N.new('ShaderNodeBump'); b2.invert = True; b2.inputs['Strength'].default_value = .8; b2.inputs['Distance'].default_value = .016; L.new(nw.outputs['Fac'], b2.inputs['Height']); L.new(b.outputs[0], b2.inputs['Normal']); L.new(b2.outputs[0], p.inputs['Normal'])      # 잔주름
    for nm, h in (('hblk', '1B1C1F'), ('hblu', '2B7FC9'), ('hred', 'C81E1E'), ('hyel', 'F2B705')): x = M[nm + '2'] = mat(nm + '2', h, .20, 0, .5); N, L = x.node_tree.nodes, x.node_tree.links; L.new(mixc(N, L, th(N, L, 'hz', 0), G_(h), G_('D6F51E')), N['Principled BSDF'].inputs['Base Color'])
pmats2()
