"""15쪽 4판 눈높이 장면(26초~): 길 위 1 m 높이에서 두 지휘관을 가까이 · 뒤에 불타는 공장. 대면보고 → 지휘권 이양 → 지휘대장이 지휘, 선착대장은 단위지휘관으로 진압대 쪽.
  python op_low.py still <초…>"""
import os, sys, math, numpy as np, cv2
import op_film as A, op_film2 as B, op_fx as X
from op_film import D, F, W, H, FPS, G, SP, E, over, glow, on, Cam, depth, quad, f4, winq
sys.path.insert(0, SP); C0, L0, K0 = np.array((13.6, 15.3, 1.0)), np.array((29., -3.1, 4.)), .72
TC = 26.; S_ = {}; yy, xx = np.mgrid[0:H, 0:W].astype(F); HP = 1.86      # 서 있는 사람 키(m, 헬멧 · 신발 포함)
def view(t):
    k = E(t, TC - .5, 31.); o = 1 - E(t, TC, 31.4); g = E(t, 32., 39.); C = C0 + np.array((.42, -.55, .02)) * k + np.array((.10, -.12, 0)) * g + np.array((.03 * math.sin(t * .9), .02 * math.sin(t * .7 + 1), .012 * math.sin(t * 1.3))); L = L0 + np.array((0, 0, -.75)) * k + np.array((0, 0, .1)) * g
    th = .185 * E(t, 33., 36.); d = L - C; L = C + np.array((d[0] * math.cos(th) - d[1] * math.sin(th), d[1] * math.cos(th) + d[0] * math.sin(th), d[2])); return C, L, K0 * 1.03      # 지시할 때: 모여 선 대원 쪽으로 천천히 돌린다
TB = 35.5; BP = lambda t, d=0: X.burst(t - TB - d, .10, .22, .85) * (1 - E(t, 36.3, 36.68))      # 불길이 확 터지는 순간: 되풀이가 시작되기 전에 잦아든다
TH = 29.5      # 「지휘권」 표찰이 넘어가는 때
LP, PER = 413 / 24 + 20, 584 / 24 - 20      # 되풀이 시작 · 한 바퀴: 이 뒤의 자세는 모두 이 박자로 돌아 이음매가 없다
def cyc(c, seq, t, t0=LP, f=.11):      # seq = [(칸, 초), …] 합이 한 바퀴
    x = (t - t0) % PER; a = 0
    for i, (k, d) in enumerate(seq):
        if x < a + d: b = seq[i - 1][0]; u = (x - a) / f; return [(c[k], 1.)] if u >= 1 or b == k else [(c[b], 1 - u), (c[k], u)]
        a += d
    return [(c[seq[-1][0]], 1.)]
# 지시를 듣는 진압대원 여섯: (자리 u, v, 도착 시각, 그림, 줄, 박자 어긋남)
MEN = [(21.28, 8.29, 34.3, 'lfa', 0, 0.0), (21.8, 8.93, 34.8, 'lfb', 1, 1.8), (22.33, 9.57, 35.3, 'lfc', 0, 3.2), (22.54, 7.81, 34.55, 'lfb', 0, 1.1), (23.13, 8.52, 35.05, 'lfc', 1, 2.6), (23.65, 9.15, 35.6, 'lfa', 1, 0.4)]
def billow(t, cut=.42):      # 연기 기둥에서 좁은 밑동을 지운 것: 넓게 뭉게뭉게 오르는 몸통만
    q = A.plume(t); hh = q.shape[0]; y = np.arange(hh) / hh; w = np.clip((1 - y) / cut, 0, 1); w = w * w * (3 - 2 * w) * np.clip(y / .30, 0, 1); return F(q * w[:, None, None])
def smoke(I, t, x, y, h, wd, al, dim, m=None):
    """(x, y)에서 위로 h 점. 좁은 밑동은 이 점보다 아래에 숨는다"""
    q = billow(t); hh, ww = q.shape[:2]; k = h / hh; M = np.float64([[k * wd, 0, x - k * wd * ww * .40], [0, k, y - k * hh * .80]])
    if m is None: return over(I, q, M, F(dim), al)
    r = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); a = r[..., 3:] / 255 * m[..., None] * al; I *= 1 - a; I += r[..., :3] * m[..., None] * al * F(dim)
def reg(L, gain=None):
    """다리(움직이지 않는 곳)를 견줘 칸마다 같은 자리에 서게 한다"""
    a = L[0]; h = int(a['h']); pad = 60
    def leg(c): q = np.zeros((int(h * .52), int(h * 1.0)), F); x, y = int(round(c['a'][0])), int(round(c['a'][1])); g = c['q'][..., :3].mean(2) + c['q'][..., 3] * .4; X0, Y0 = x - q.shape[1] // 2, y - q.shape[0] + 8; ys, xs = slice(max(0, Y0), min(g.shape[0], Y0 + q.shape[0])), slice(max(0, X0), min(g.shape[1], X0 + q.shape[1])); q[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0] = g[ys, xs]; return q
    b = leg(a)[pad:-20, pad:-pad]
    for c in L[1:]: _, s, _, p = cv2.minMaxLoc(cv2.matchTemplate(leg(c), b, cv2.TM_CCOEFF_NORMED)); c['a'] = (c['a'][0] + p[0] - pad, c['a'][1] + p[1] - pad); os.environ.get('SAY') and print(round(s, 2), p[0] - pad, p[1] - pad)
def tone(L, ref):      # 같은 옷이 장면마다 다른 색으로 보이지 않게: 바지 색을 맞춘다
    f = lambda c: (lambda q: q[q[..., 3] > 250][:, :3].mean(0))(c['q'][int(c['q'].shape[0] * .55):int(c['q'].shape[0] * .75)]); g = np.clip(ref / np.mean([f(c) for c in L], 0), .7, 1.4)
    for c in L: c['q'][..., :3] = np.minimum(c['q'][..., :3] * F(g), c['q'][..., 3:])
def geo(c): D.OVR = c; D.GEO = []; D.chase(28.); q = D.GEO; D.GEO = None; D.OVR = None; return q[0], q[1:]
class V:
    """세계 한 점 → 화면. S = 그 자리의 1 m(점)"""
    def __init__(s, cam, u=16., w_=11., S=None): s.cam = cam; s.S = S or cam.F / cam.vw([(u, w_, 1.)])[0, 2]
    def __call__(s, u, v, z=0.): return tuple(s.cam.sc([(u, v, z)])[0][0])
    def at(s, u, v): return V(s.cam, u, v)
def orange(q):      # 팔 · 몸통의 띠에 섞인 연두를 주황으로(지휘관 띠 = 주황). 헬멧은 그대로
    c = q[..., :3]; hh = q.shape[0]; b, g, r = c[..., 0], c[..., 1], c[..., 2]; m = np.clip((np.minimum(g, r) - b - 60) / 40, 0, 1) * np.clip((g / np.maximum(r, 1) - .80) / .08, 0, 1); m[:int(hh * .17)] = 0; m = cv2.GaussianBlur(F(m), (0, 0), .8)[..., None]; l = np.maximum(r, g)[..., None]; q[..., :3] = c * (1 - m) + l * F([.16, .47, 1.]) * m; return q
def load():
    if S_: return S_
    a = cv2.resize(cv2.imread(G + 'lo/out.png'), (2560, 1440), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(a, (0, 0), 1.6); a = cv2.addWeighted(a, 1.3, b, -.3, 0); c, p = geo((C0, L0, K0)); S_['pc'] = Cam(c, 2560, 1440); S_['im'] = a; S_['geo'] = p
    for n in ('lrep', 'llis', 'lcmd', 'ltrn', 'lwlb', 'ljet'):
        S_[n] = B.fig(n); w = cv2.imread(G + n + '/out.png').shape[1]; hs = np.median([c['h'] for c in S_[n]])
        for c in S_[n]: c['pm'] = hs / HP if n != 'ljet' else .1435 * w; c['q'] = orange(c['q']) if n != 'ljet' else c['q']
    for n in ('lfa', 'lfb', 'lfc', 'lfj', 'lord'):
        S_[n] = B.fig(n); r = [S_[n][:4], S_[n][4:]] if n in ('lfa', 'lfb', 'lfc') else [S_[n]]
        for g in r:
            hs = np.median([c['h'] for c in g])
            for c in g: c['pm'] = hs / HP * (1.03 if n == 'lfj' else 1)
            n != 'lfj' and reg(g)
    for c in S_['lord']: c['q'] = orange(c['q'])
    S_['rtrn'] = B.fig('ltrn', True); hs = np.median([c['h'] for c in S_['rtrn']])
    for c in S_['rtrn']: c['pm'] = hs / HP; c['q'] = orange(c['q'])
    [reg(S_[n]) for n in ('lrep', 'llis', 'lcmd', 'ljet')]; q = S_['lrep'][0]['q']; h = q.shape[0]; q = q[int(h * .55):int(h * .75)]; ref = q[q[..., 3] > 250][:, :3].mean(0); [tone(S_[n], ref) for n in ('llis', 'lcmd', 'ltrn', 'lwlb', 'rtrn', 'lord')]; [tone(g, ref) for n in ('lfa', 'lfb', 'lfc') for g in (S_[n][:4], S_[n][4:])]; tone(S_['lfj'], ref)
    q = S_['ljet'][0]['q'].copy(); al = q[..., 3] > 128; Y, X = np.nonzero(al); R_ = X > X.max() - 4; S_['nz'] = (float(X[R_].mean()) - 3, float(Y[X > X.max() - 14].min()) + 5); hose = al & (q[..., :3].min(2) > 135); Y, X = np.nonzero(hose); k = X < X.min() + 6; S_['he'] = (float(X[k].mean()), float(Y[k].mean()))
    for n, lx in (('lrep', 1.), ('llis', .55), ('lcmd', .55), ('ltrn', .55), ('rtrn', 1.), ('lwlb', .9), ('ljet', .7), ('lord', .55), ('lfa', -.3), ('lfb', -.3), ('lfc', -.3), ('lfj', -.3)):
        for c in S_[n]: c['q'] = A.relief(c['q'], lx, -.75, .24, .62)
    return S_
def ground(cam):
    S = load(); z = depth(cam, S['geo'], .5); z = cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST); rx, ry = (xx + .5 - W / 2) / cam.F, -(yy + .5 - H / 2) / cam.F; sky = z == 0; Z = np.where(sky, 1., z)[..., None]; X = (rx[..., None] * F(cam.rt) + ry[..., None] * F(cam.up) + F(cam.f)) * Z + np.where(sky[..., None], 0, F(cam.C)); pc = S['pc']; d = X - np.where(sky[..., None], 0, F(pc.C)); vz = np.maximum(d @ F(pc.f), .3); mx, my = pc.w / 2 + pc.F * (d @ F(pc.rt)) / vz - .5, pc.h / 2 - pc.F * (d @ F(pc.up)) / vz - .5; return cv2.remap(S['im'], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(F), z
def pose(c, seq, t, t0, per, f=.11):
    """자세 차례를 넘긴다: 바뀌는 순간만 0.11초 겹쳐 이어 뚝 끊기지 않게"""
    x = max(0, (t - t0) / per); i = min(int(x), len(seq) - 1); a = seq[i]; b = seq[max(0, i - 1)]; k = min(1, (x - i) * per / f) if i < len(seq) and x < len(seq) else 1; return [(c[a], 1.)] if k >= 1 or a == b else [(c[b], 1 - k), (c[a], k)]
def put(I, v, L, u, w_, t, ph=0., dim=1.):
    v = v.at(u, w_); x, y = v(u, w_); A.cast(I, L[-1][0]['q'], np.float64([[v.S / L[-1][0]['pm'], 0, x - L[-1][0]['a'][0] * v.S / L[-1][0]['pm']], [0, v.S / L[-1][0]['pm'], y - L[-1][0]['a'][1] * v.S / L[-1][0]['pm']]]), (x, y), -.34, .30, .55, .035 * v.S); br = 1 + .0035 * math.sin(t * 1.9 + ph); s0 = v.S; B.shadow(I, v, u, w_, .44, .55); B.shadow(I, v, u + .25, w_ + .1, .7, .25); n = 1500; big = None
    for c, k in L:
        s = s0 / c['pm']; M = np.float64([[s, 0, x - c['a'][0] * s], [0, s * br, y - c['a'][1] * s * br]])
        if len(L) == 1: over(I, c['q'], M, dim)
        else:
            h, w = c['q'].shape[:2]
            if big is None: X0, Y0 = int(x - 1.4 * s0), int(y - 2.2 * s0); big = np.zeros((int(2.5 * s0), int(2.8 * s0), 4), F)
            M2 = M.copy(); M2[:, 2] -= (X0, Y0); big += cv2.warpAffine(c['q'], M2, (big.shape[1], big.shape[0]), flags=cv2.INTER_LINEAR) * k
    if big is not None: over(I, big, np.float64([[1, 0, X0], [0, 1, Y0]]), dim)
    return x, y - 1.86 * s0, s0
def frame(t):
    S = load(); C, L, k = view(t); cam = Cam(geo((C, L, k))[0]); I, z = ground(cam); v = V(cam); fl = .86 + .14 * math.sin(t * 15) * math.sin(t * 9.3 + 1); sc = lambda *p: v(*p)
    sky = cv2.GaussianBlur((z == 0).astype(F), (0, 0), .9); I *= F([.90, .90, .95]); s3 = sky[..., None]; g3 = I.mean(2, keepdims=True); I = I * (1 - .55 * s3) + (g3 * F([1.02, .97, 1.0])) * .55 * s3
    # 지붕 뒤로 오르는 큰 연기 기둥: 건물 뒤
    for (u, w_, h, al, ph, wd) in ((46, -16, 50, .85, 2.2, 1.15), (24, -12, 46, .85, 3.1, 1.2), (38, -11, 52, .95, 1.7, 1.2), (31, -9.4, 60, 1., 0, 1.25)):
        vv = v.at(u, w_); x, y = sc(u, w_, 6.5); L_ = np.zeros((H, W, 3), F); a = I.copy(); smoke(I, t * 1.05 + 5 + ph, x, y, h * vv.S, wd, al, (.74, .72, .76), sky); lit = np.exp(-np.clip(y - yy, 0, None) / (4.2 * vv.S))[..., None] * fl * sky[..., None] * np.exp(-((xx - x) / (7 * vv.S)) ** 2)[..., None]; I = I + F([4, 38, 100]) * lit * al
    x, y = sc(31, 0, 7.6); vv = v.at(31, 0); T = np.zeros((H, W, 3), F); glow(T, x, y, 4.2 * vv.S, (.03, .28, .85), .30 * fl); I = 255 - (255 - I) * (1 - T / 255 * sky[..., None])
    # 입구 안: 이어진 낮은 불길(넘어진 선반 뒤 · 앞), 연기
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([[c * 16 for c in sc(*p)] for p in ((20.45, 0, 0), (27.15, 0, 0), (27.15, 0, 3.5), (20.45, 0, 3.5))])], 255, cv2.LINE_AA, 4); m = F(m) / 255
    T = I.copy(); vv = v.at(24, -2); x, y = sc(23.8, -3, .8); glow(T, x, y, 2.3 * vv.S, (.03, .26, .80), .55 * fl)
    for i, (u, w_, wd, ht) in enumerate(((22.2, -5, 3.3, .62), (25.6, -5.5, 3.6, .72), (24., -4, 3.0, .50), (21.6, -2.6, 2.3, .40), (23.3, -2.4, 2.6, .46), (25., -2.5, 2.4, .42), (26.5, -2.7, 2.2, .44))):
        sx = wd / 2.44; q = f4(int(t * 25 + i * 53), True); q = q[:, ::-1] if i % 2 else q; quad(T, q, [sc(u + a * sx, w_, .12 + b * ht) for a, b in ((-2.85, 5), (2.85, 5), (2.85, -.45), (-2.85, -.45))])
    for i in range(3): vs = v.at(22 + 2 * i, -2); x, y = sc(22 + 2.2 * i, -2, 3.0); smoke(T, t * 1.3 + i * 2.1, x, y, 5 * vs.S, 1.3, .8, (.62, .60, .62))
    I = I * (1 - m[..., None]) + T * m[..., None]
    for i, u in enumerate((22., 25.8)): vs = v.at(u, .3); x, y = sc(u, .3, 3.9); smoke(I, t * 1.2 + 3 + i * 1.9, x, y, 7 * vs.S, 1.1, .5, (.7, .68, .7))      # 입구 위로 새어 오르는 연기
    # 창불: 먼 창부터
    for i, (a0, ht, al) in enumerate(((39.1, 1.1, 1.), (34.4, 1.25, 1.), (29.7, 1.35, 1.), (25., 1.05, 1.), (20.3, .8, .9))):
        ht = ht * (1 + BP(t, .06 * i) * (.55, .75, .95, .75, .5)[i])
        q = f4(int(t * 25 + i * 37)); q = q[:, ::-1] if i % 2 else q; vs = v.at(a0 + 1.7, 0); x, y = sc(a0 + 1.7, .2, 5.3); Q = [(2 * a0 + 3.4 - p[0], *p[1:]) if i % 2 else p for p in winq(a0, 3.4, 4.7, ht)]; Q = [Q[1], Q[0], Q[3], Q[2]] if i % 2 else Q; quad(I, q, [sc(*p) for p in Q], al); glow(I, x, y, 2.4 * vs.S, (.02, .20, .62), .34 * fl); xg, yg = sc(a0 + 1.7, 3.2, 0); glow(I, xg, yg, 1.7 * vs.S, (.02, .16, .46), .16 * fl)
        x, y = sc(a0 + 1.9, .4, 4.7 + 3.6 * ht); smoke(I, t * 1.15 + i * 1.3, x, y, 12 * vs.S, 1.0, .80 * al, (.66, .63, .66))
    # 길에 번지는 불빛
    hz = B.HAZE(); q = cv2.warpAffine(hz, np.float64([[2.6, 0, -200 - 30 * (t - TC)], [0, 1.5, 120]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); x, yk = sc(24, 2.2, .4); a = q * np.exp(-((yy - yk) / (1.1 * v.at(24, 2.2).S)) ** 2) * .42; I = I * (1 - a[..., None]) + F([92, 104, 124]) * a[..., None]
    I = cv2.GaussianBlur(I, (0, 0), 1.15) * .72 + I * .28      # 뒤는 살짝 흐리게(앞의 두 사람과 거리가 느껴지게)
    # 사람: 먼 쪽부터
    J = []; far = lambda u, w_: float(cam.vw([(u, w_, 1)])[0, 2]); add = lambda u, w_, f: J.append((-far(u, w_), f)); TG = {}
    def crew(team, ph, hose, tgt, k=1.):      # 2인 1조 진압대
        c = S['ljet'][[0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1][int(t * 7 + ph) % 14]]; vt = v.at(*team); ks = vt.S * 1.06 / c['pm']; x, y = vt(*team); x += .010 * vt.S * math.sin(t * 19 + ph); o = (x - S['ljet'][0]['a'][0] * ks, y - S['ljet'][0]['a'][1] * ks); M = np.float64([[ks, 0, o[0]], [0, ks, o[1]]])
        def f():
            A.cast(I, c['q'], M, (x, y), -.30, .28, .5, .04 * vt.S); [B.shadow(I, vt, team[0] + d, team[1], .55, .5) for d in (-.75, -.1, .55)]; B.tube(I, vt, hose, .085, (o[0] + S['he'][0] * ks, o[1] + S['he'][1] * ks)); over(I, c['q'], M, .95 * k); B.water(I, v.at(team[0] + 5, team[1] - 2.4), t + ph * .13, (o[0] + S['nz'][0] * ks, o[1] + S['nz'][1] * ks), tgt)
        add(*team, f)
    crew((21.2, 3.5), 5, [(11.6, 5.7, .06), (13.8, 5.4, .05), (16.8, 4.3, .05), (19.8, 3.8, .05)], (36.1, .1, 5.5), .92)
    crew((18.1, 5.6), 0, [(11.8, 6.6, .06), (13.4, 7.0, .05), (15., 6.6, .05), (16.6, 5.95, .05)], (31.4, .1, 5.5)); T0, T1, T2 = TC, 31., 31.9; O2 = B.OF2
    def offi():
        if t < T1: p = [1, 2, 1, 2, 3, 4, 5, 4, 5, 2, 1, 6, 6, 7, 0]; return put(I, v, pose(S['lrep'], p, t, T0 - .3, (T1 - T0 + .3) / len(p)), 15.3, 10.9, t)
        if t < O2.t0 + .1: return put(I, v, pose(S['rtrn'], [1, 2, 3, 4, 5], t, T1, (O2.t0 + .1 - T1) / 5, .08), 15.3, 10.9, t)
        if t < O2.T: q = O2.at(t); ph = (q[3] % 1) * 8; return put(I, v, [(S['lwlb'][int(ph) % 8], 1.)], q[0], q[1], t)
        return put(I, v, pose(S['lcmd'], [0, 0, 0], t, O2.T, .5) if t < LP else cyc(S['lcmd'], [(0, .9), (4, .12), (5, 1.0), (6, .3), (0, 1.0), (7, .68), (0, .3)], t), *O2.at(O2.T)[:2], t)
    def boss():
        if t < 31.4: p = [0, 1, 0, 3, 3, 4, 3, 5, 2, 5, 2, 6]; return put(I, v, pose(S['llis'], p, t, T0 - .3, (31.4 - T0 + .3) / len(p)), 16.9, 11.65, t, 2)
        if t < 32.6: return put(I, v, pose(S['ltrn'], list(range(8)), t, 31.4, .15, .07), 16.9, 11.65, t, 2)
        if t < 34.6: return put(I, v, pose(S['lcmd'], [0, 1, 2, 3], t, 32.6, .5), 16.9, 11.65, t, 2)
        if t < LP: return put(I, v, pose(S['lord'], [0, 0, 1, 1, 0, 0], t, 34.6, .43), 16.9, 11.65, t, 2)
        return put(I, v, cyc(S['lord'], [(0, .25), (1, .10), (2, .10), (3, .10), (4, 1.05), (5, .65), (4, .45), (3, .10), (2, .10), (6, .75), (7, .40), (0, .25)], t), 16.9, 11.65, t, 2)
    def man(u, w_, ta, n, r, ph):
        q = ta - t
        if q > 0:      # 급히 뛰어와 멈춘다
            d = 2.9 * (q - .15) if q > .3 else 2.9 * q * q / .6; c = S['lfj'][int(math.floor(-(q - .3) * 2.9 / 1.75 * 8)) % 8 if q > .3 else (0 if q > .2 else 1)]      # 마지막 한 걸음: 발을 디디며 속도를 줄인다
            return put(I, v, [(c, 1.)] if q > .09 else [(c, q / .09), (S[n][4 * r], 1 - q / .09)], u + d * .93, w_ + d * .36, t, ph, .96)
        if TB + .12 + .1 * (ph % 1) < t < 36.62: return put(I, v, [(S[n][4 * r + 2], 1.)], u, w_, t, ph, .96)      # 터지는 소리에 모두 올려다본다
        put(I, v, cyc(S[n][4 * r:4 * r + 4], [(0, .9), (3, .8), (0, .5), (2, .9), (0, .4), (1, .35), (0, .45)], t, LP + ph), u, w_, t, ph, .96)
    if t > 32.2: [add(m[0], m[1], lambda m=m: man(*m)) for m in MEN]
    ou = O2.at(t)[:2] if t > O2.t0 else (15.3, 10.9); add(*ou, lambda: TG.update(o=offi())); add(16.9, 11.65, lambda: TG.update(b=boss()))
    for _, f in sorted(J, key=lambda q: q[0]): f()
    # 얼굴 · 옷에 번지는 불빛(화면 전체에 옅게), 불티 · 재
    I = I + (I * F([.0, .05, .16]) * fl * np.clip(1.2 - np.hypot((xx - W * .5) / (W * .5), (yy - H * .35) / (H * .7)), 0, 1)[..., None]); R = np.random.RandomState(5)
    for i in range(80): a, b, c_, s = R.rand(4); x = ((a * 1.3 + .05 * math.sin(t * (1 + c_) + i) + t * (.02 + .05 * s)) % 1.3 - .15) * W; y = ((b - t * (.05 + .12 * c_)) % 1.) * H; r = .9 + 2.6 * s ** 3; glow(I, x, y, r, (.08, .45, 1.), .9 * (.5 + .5 * math.sin(t * 9 + i))) if i % 5 < 3 else A.shade2(I, x, y, r, .45)
    b = BP(t)
    if b > .01:
        x, y = sc(30.5, .3, 5.6); vs = v.at(30.5, .3); I = X.lit(I, (x, y), 12 * vs.S, b * .8); R2 = np.random.RandomState(21); q = t - TB
        for i in range(90): a, c_, e_, s = R2.rand(4); an = -math.pi / 2 + (a - .5) * 2.6; d = (4 + 15 * c_) * vs.S * (1 - math.exp(-q * 1.7)); xx_ = x + (e_ - .5) * 17 * vs.S + math.cos(an) * d; yy_ = y + math.sin(an) * d * .8 + 3.2 * vs.S * q * q; X.spark(I, xx_, yy_, math.cos(an) * d * .05, math.sin(an) * d * .04 + 3.2 * vs.S * q * .10, max(1., .030 * (.5 + s) * vs.S), min(1, b * 2.2) * (.5 + .5 * c_))
    I = tags(I, TG, t); g = 1 - .20 * np.clip(np.hypot((xx - W * .33) / (W * .62), (yy - H / 2) / (H * .74)) - .55, 0, 1); return fin(I * g[..., None], t, v)
from PIL import Image, ImageDraw
def tags(I, TG, t):
    f = D.FT(34); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = min(1, max(0, (t - TC - .3) / .5)); k = E(t, 31.6, 32.1)
    for q, s, c, a in ((TG['b'], '지휘대장', (178, 62, 12), 1), (TG['o'], '선착대장', (40, 58, 92), 1 - k), (TG['o'], '단위지휘관(선착대장)', (40, 58, 92), k)):
        if a * o <= .01: continue
        x, y = q[0], q[1] - 30; l = f.getlength(s) / 2 + 20; x = max(x, l + 12); k_ = int(240 * a * o); d.rounded_rectangle((x - l, y - 28, x + l, y + 24), 8, fill=(*c, k_)); d.text((x, y - 2), s, font=f, fill=(255, 255, 255, int(255 * a * o)), anchor='mm')
    # 「지휘권」 표찰: 선착대장 머리 위에서 지휘대장에게 넘어간다
    k = E(t, TH, TH + .95); p, q = TG['o'], TG['b']; a = np.array((p[0], p[1] - 92)); b = np.array((q[0], q[1] - 92)); c = a + (b - a) * k + np.array((0, -110 * math.sin(math.pi * k))); z = t - TH - .95; X.chip(d, *c, '지휘권', o, 1 + .22 * math.sin(math.pi * k) + (.20 * math.exp(-z * 5) * math.cos(z * 16) if z > 0 else 0))
    m = np.asarray(im, F); a = m[..., 3:] / 255; return I * (1 - a) + m[..., 2::-1] * a
def fin(I, t, v):
    if t < TC + .7: k = 1 - min(1, (t - TC) / .7); I = X.zoomblur(I, v(16.1, 11.3, 1.3), 1 + .55 * k ** 2.2, .13 * k ** 2)      # 파고든 끝: 제 크기로 또렷해진다
    return np.clip(X.shake(I, t, TB + .04, 13, .8), 0, 255).astype(np.uint8)
