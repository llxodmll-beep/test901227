"""15쪽 3판 뒷부분(8.3~38초): 불 난 공장 위 → 지붕이 열리며 안의 작업자 2명 → 길로 옮겨 대면보고 · 지휘권 이양 → 지휘.  한 가지 각도(축측)라 밑판을 옮기고 키우기만 하면 카메라가 된다.
  python op_film2.py still <초…>      python op_film2.py frames <처음> <끝> <폴더>"""
import os, sys, math, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
import op_film as A
from op_film import D, F, W, H, FPS, G, SP, E, over, glow, spr, on, key
import op_gait as GT, op_fx as X, json
prj = D.prj; ca, sa, sp, cp = D.ca, D.sa, D.sp, D.cp; Y0 = H * .52
def cam(t): cx, cy, S = D.cam(t); return cx, cy, S * W / 1280, W * (1 - .349 * E(t, 9.4, 11.1)) / 2
class V:
    def __init__(s, t): s.cx, s.cy, s.S, s.X = cam(t)
    def __call__(s, u, v, z=0.): x, y = prj(u, v, z); return s.X + (x - s.cx) * s.S, Y0 + (y - s.cy) * s.S
# ── 밑판: 'out' 좌표(2560×1440, 11.3초 카메라)로 모두 맞춘다 ──
REF = {'out': 11.3, 'out0': 8.9, 'cut': 11.3, 'near': 22., 'close': 28., 'cutn': 15.5}; PL = {}
def pcam(t):      # 밑판을 뽑을 때의 카메라(글 상자 자리 없이)
    K = {11.3: (18.038522807621803, -9.47982863133262, 21.01535675543073), 8.9: (33.44726766118923, -8.933096638743168, 23.270175542642896)}; return K.get(t) or D.cam(t)
def rel(k):      # 밑판 k 의 점 → out 판의 점
    a, b = pcam(REF[k]), pcam(11.3); s = b[2] / a[2]; X, Y = 1280., 1440 * .52; return np.float64([[s, 0, (a[0] - X / (a[2] * 2) - b[0]) * b[2] * 2 + X], [0, s, (a[1] - Y / (a[2] * 2) - b[1]) * b[2] * 2 + Y]])
def plates():
    if PL: return PL
    for k in REF:
        a = cv2.resize(cv2.imread(G + k + '/out.png'), (2560, 1440), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(a, (0, 0), 1.6); a = cv2.addWeighted(a, 1.3, b, -.3, 0); M = rel(k)
        if k in ('near', 'cutn'):      # 큰 판과 어긋난 만큼 바로잡고 밝기도 맞춘다
            base = PL['out' if k == 'near' else 'cut'][0]; w, h = int(2560 * M[0, 0]), int(1440 * M[0, 0]); x, y = int(M[0, 2]), int(M[1, 2]); T = cv2.GaussianBlur(cv2.cvtColor(base[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY), (0, 0), 1.2); q = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (0, 0), 1.2); R = np.eye(2, 3, dtype=F)
            try: cc, R = cv2.findTransformECC(T, q, R, cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5)
            except cv2.error: cc = 0
            Ri = cv2.invertAffineTransform(R); sc = w / 2560.; M = np.float64([[Ri[0, 0] * sc, Ri[0, 1] * sc, Ri[0, 2] + x], [Ri[1, 0] * sc, Ri[1, 1] * sc, Ri[1, 2] + y]]); m0, m1 = base[y:y + h, x:x + w].reshape(-1, 3).mean(0), a.reshape(-1, 3).mean(0); a = np.clip(a * (m0 / m1) ** .8, 0, 255).astype(np.uint8)
            if os.environ.get('SAY'): print(k, '맞음', round(cc, 3), np.round(R, 3).tolist())
        if k == 'out0': m0 = PL['out'][0][900:1300, 1800:2500].reshape(-1, 3).mean(0); m1 = a[900:1300, 1200:1900].reshape(-1, 3).mean(0); a = np.clip(a * (m0 / m1) ** .8, 0, 255).astype(np.uint8)
        if k == 'close': m0 = PL['near'][0][760:1200, 600:1900].reshape(-1, 3).mean(0); m1 = a[500:1200].reshape(-1, 3).mean(0); a = np.clip(a * (m0 / m1) ** .8, 0, 255).astype(np.uint8)
        f = np.zeros((1440, 2560), np.uint8); f[60:-60, 60:-60] = 255; f = f if k != 'out0' else f * 0 + 255; f[:, :] = f if k != 'out0' else np.where(np.arange(2560) > 1700, 255, 0).astype(np.uint8); PL[k] = (a, M, cv2.GaussianBlur(f, (0, 0), 28))
    return PL
def lay(v, k, inter=cv2.INTER_CUBIC, mask=False):
    a, M, f = PL[k]; b = pcam(11.3); s = v.S / (b[2] * 2); S2 = np.float64([[s, 0, v.X + ((-1280.) / (b[2] * 2) + b[0] - v.cx) * v.S], [0, s, Y0 + ((-1440 * .52) / (b[2] * 2) + b[1] - v.cy) * v.S], [0, 0, 1]]); Q = (S2 @ np.vstack([M, [0, 0, 1]]))[:2]
    return cv2.warpAffine(f, Q, (W, H), flags=cv2.INTER_LINEAR).astype(F)[..., None] / 255 if mask else cv2.warpAffine(a, Q, (W, H), flags=inter if Q[0, 0] > .7 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(F)
yy, xx = np.mgrid[0:H, 0:W].astype(F)
OP = lambda t: min(1, max(0, (t - 10.5) / 2.7)) if t < 15.5 else 1 - min(1, max(0, (t - 17.2) / 2.1))
def ground(t, v):
    plates(); op = OP(t); I = 0
    def stack(a, b, k):
        q = lay(v, a)
        if a == 'out' and v.S < 60: m = lay(v, 'out0', mask=True); q = q * (1 - m) + lay(v, 'out0') * m
        for n, s0, s1 in (b if isinstance(b, list) else [b]):
            w = E(v.S, s0 * 1.5, s1 * 1.5)
            if w > 0: m = lay(v, n, mask=True) * w; q = q * (1 - m) + lay(v, n) * m
        return q
    if op < 1: I = stack('out', [('near', 27, 36), ('close', 66, 80)], 0)
    J = stack('cut', ('cutn', 38, 52), 0) if op > 0 else None
    return I, J, op
# ── 차 조각(이 각도) ──
LM = {'cmd': ('x_cmd', None, [(583, 924, .95, 0, 0), (1252, 709, 4.1, 0, 0), (504, 907, 0, .05, .3), (218, 807, 0, 1.85, .35), (1345, 198, 4.9, .15, 1.9), (714, 390, 1.7, .15, 1.85)]),
      'res': ('x_res', None, [(545, 924, 1.3, 0, 0), (1264, 798, 5.6, 0, 0), (390, 874, 0, .05, .45), (160, 736, 0, 2.35, .5), (667, 412, 2.3, 0, 2.9), (1502, 235, 7.85, 0, 2.9)]),
      'bus': ('x_bus', None, [(471, 936, 1.3, 0, 0), (1294, 760, 5.4, 0, 0), (336, 908, 0, .05, .35), (59, 776, 0, 2.2, .4), (1613, 155, 7.3, .15, 2.7), (395, 390, .6, .1, 2.6)]),
      'tank': ('x_pump', (0, 0, 830, 941), [(276, 768, 1.3, 0, 0), (687, 595, 5.9, 0, 0), (180, 743, 0, .05, .4), (92, 650, 0, 2.35, .5), (760, 222, 7.5, .2, 2.9), (281, 373, 2.3, .2, 2.9)]),
      'pump': ('x_pump', (860, 0, 1672, 941), [(1118, 756, 1.3, 0, 0), (1469, 629, 5.2, 0, 0), (1012, 734, 0, .05, .4), (923, 642, 0, 2.35, .5), (1588, 297, 6.9, 0, 2.75), (1208, 398, 2.3, 0, 2.75)])}
SZ = dict(cmd=(5.1, 1.9), res=(8.1, 2.4), bus=(7.4, 2.3), tank=(9.2, 2.3), pump=(7.9, 2.35)); LAMP = dict(cmd=((565, 280), (720, 345)), res=((365, 290), (490, 365)), bus=((270, 275), (405, 340)), tank=((165, 330), (215, 400)), pump=((995, 320), (1045, 395)))
CARS = {'cmd': ('w_cmd', 'cmd', 1.0), 'res': ('w_res', 'resc', .93), 'bus': ('w_bus', 'bus', 1.06), 'tank': ('w_tank', 'tank', .90), 'pump': ('w_pump', 'pump', .93)}      # 그림 · 밑그림(op_guide.py) · 줄인 비율
LMPT = dict(cmd=((-.12, .40, 2.05), (-.12, -.40, 2.05)), resc=((-3.4, .5, 3.1), (-3.4, -.5, 3.1)), bus=((-2.35, .47, 2.95), (-2.35, -.47, 2.95)), tank=((-4.1, .5, 3.1), (-4.1, -.5, 3.1)), pump=((-3.3, .5, 3.1), (-3.3, -.5, 3.1)))
def wcar(n):
    g, k, f = CARS[n]; J_ = json.load(open(SP + f'op6/{k}.json')); p = SP + f'op4/{g}/out.png' if os.environ.get('CODEX') else SP + f'op6/{k}_p.png'; a = cv2.resize(cv2.imread(p), (J_['w'], J_['h']), interpolation=cv2.INTER_AREA); c, al = key(a); al = cv2.erode(al.astype(F), np.ones((2, 2))); Y, X_ = np.nonzero(al > .5); b = np.array(J_['bbox'], float); s = np.array([(X_.max() + 1 - X_.min()) / (b[2] - b[0]), (Y.max() + 1 - Y.min()) / (b[3] - b[1])]); o = np.array([X_.min(), Y.min()])
    os.environ.get('SAY') and print(n, os.path.basename(os.path.dirname(p)), '밑그림과 견준 크기', np.round(s, 3)); return dict(q=np.dstack([c * al[..., None], al * 255]).astype(F), s=s, o=o, b=b, J=J_, f=f, L=LMPT[k])
BIG = 1.24      # 사람을 조금 크게(2026-12-30 사용자 요청). 걸음은 줄인 길을 걷게 한 뒤 늘려서 디딘 발이 미끄러지지 않게
class Wk:
    def __init__(s, P, t0, v, **k): s.w = GT.Walk([(a / BIG, b / BIG) for a, b in P], t0, v / BIG, **k); s.t0, s.T = s.w.t0, s.w.T
    def at(s, t): q = np.array(s.w.at(t), float); q[:2] *= BIG; return q
FR = math.atan2(-9, 5); D.OFF1 = Wk([(14.2, 8.3), (14.35, 9.5), (15.3, 10.9)], 21.2, 1.35, face0=FR, face1=math.atan2(.75, 1.6)); D.BOSS = Wk([(23.9, 14.3), (21.7, 14.1), (18.9, 13.), (16.9, 11.65)], 18.5, 1.35, face0=math.atan2(1, -1.2), face1=math.atan2(-.75, -1.6)); D.OFF2 = OF2 = Wk([(15.3, 10.9), (15.5, 9.8), (15.9, 8.4), (16.9, 7.0)], 31.6, 1.35, face0=math.atan2(.75, 1.6), face1=math.atan2(-6, 4))
S_ = {}
def fig(n, flip=False):
    """8칸 자세: 조각 · 발 자리 · 키(점)"""
    a = cv2.imread(G + n + '/out.png'); c, al = key(a); h, w = al.shape; o = []; k, lb, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); own = np.zeros(k, int) - 1
    for i in range(1, k):
        if st[i, 4] > 40: own[i] = min(3, int((st[i, 0] + st[i, 2] / 2) / w * 4)) + 4 * min(1, int((st[i, 1] + st[i, 3] / 2) / h * 2))
    lab = cv2.dilate(F(own[lb] + 1), np.ones((5, 5)))
    for i in range(8):
        m = (lab == i + 1) & (al > .02); Y, X = np.nonzero(m & (al > .5)); x0, x1, y0, y1 = X.min() - 3, X.max() + 4, Y.min() - 3, Y.max() + 4; x0, y0 = max(0, x0), max(0, y0); q = np.dstack([c * al[..., None], al * 255])[y0:y1, x0:x1].astype(F) * m[y0:y1, x0:x1, None]
        b = (Y > Y.max() - .10 * (Y.max() - Y.min())); fx = (X[b].min() + X[b].max()) / 2 - x0; fy = Y.max() - y0 - .035 * (y1 - y0); hb = c[y0:y1, x0:x1]; bl = (hb[..., 0] > 110) & (hb[..., 0] > hb[..., 2] * 1.6) & (q[..., 3] > 128); top = np.nonzero(bl.sum(1) > 6)[0]; top = top[0] if len(top) else 0
        if flip: q = q[:, ::-1].copy(); fx = q.shape[1] - 1 - fx
        o.append(dict(q=q, a=(fx, fy), h=fy - top, org=(x0, y0)))
    return o
def load():
    if S_: return S_
    for n in ('turn', 'watch', 'report', 'listen', 'work'): S_[n] = fig(n)
    S_['jet'] = fig('jet', True); S_['rturn'] = fig('turn', True); q = spr('oper2'); m = q[..., 3] > 128; Y, X = np.nonzero(m); S_['oper'] = dict(q=q[Y.min() - 2:Y.max() + 3, X.min() - 2:X.max() + 3], a=((X[Y > Y.max() - 30].min() + X[Y > Y.max() - 30].max()) / 2 - X.min() + 2, Y.max() - Y.min() - 6), h=Y.max() - Y.min() - 6)
    for n, az in (('boss', -91.02), ('offi', 61.62), ('offb', 149.89)):      # 걸음: 안내 그림의 자리와 견줘 칸마다 원점(땅의 한 점)을 정한다
        o = []
        for s in (0, 1):
            C_ = fig(n + str(s)); g = cv2.imread(G + f'guide_{n}{s}.png'); hh = cv2.imread(G + n + f'{s}/out.png').shape[0]; k = hh / g.shape[0]; gm = (g != (255, 0, 255)).any(2)
            for i, c in enumerate(C_):
                r = gm[512 * (i // 4):512 * (i // 4) + 512, 384 * (i % 4):384 * (i % 4) + 384]; Y, X = np.nonzero(r); gb = np.array([X.min() + 384 * (i % 4), Y.min() + 512 * (i // 4), X.max() + 384 * (i % 4), Y.max() + 512 * (i // 4)]) * k; qh, qw = c['q'].shape[:2]; x0, y0 = c['org']; pb = np.array([x0 + 3, y0 + 3, x0 + qw - 4, y0 + qh - 4], float)
                hy = slice(0, max(4, int(.16 * qh))); hx = np.nonzero(c['q'][hy, :, 3].max(0) > 128)[0].mean() + x0; r2 = r[Y.min():Y.min() + max(4, int(.16 * (Y.max() - Y.min())))]; ghx = (np.nonzero(r2.any(0))[0].mean() + 384 * (i % 4)) * k; sy = (pb[3] - pb[1]) / (gb[3] - gb[1]); gx, gy = (192 + 384 * (i % 4)) * k, (482 - 23 * 1.9 + 512 * (i // 4)) * k
                o.append((2 * i + s, dict(q=c['q'], a=(hx + (gx - ghx) * sy - x0, pb[3] - (gb[3] - gy) * sy - y0), pm=220. * k * sy / BIG)))
        S_[n] = [c for _, c in sorted(o, key=lambda q: q[0])]
    for n, k_ in (('turn', .24), ('rturn', .24), ('watch', .24), ('report', .24), ('listen', .24), ('boss', .24), ('offi', .24), ('offb', .24), ('work', .2)):
        for c in S_[n]: c['q'] = A.relief(c['q'], .5, -.8, k_, .45)
    S_['oper']['q'] = A.relief(S_['oper']['q'], .5, -.8, .24, .45)
    for k in CARS: S_[k] = wcar(k); S_[k]['q'] = A.relief(S_[k]['q'], .35, -1., .10, .20, .06)
    return S_
HM = 1.62 * BIG      # 서 있는 사람이 이 각도에서 화면에 보이는 높이(m)
def shadow(I, v, u, w_, r=.42, a=.45):
    x, y = v(u, w_); R = r * v.S; x0, y0, x1, y1 = max(0, int(x - 3 * R)), max(0, int(y - 2 * R)), min(W, int(x + 3 * R)), min(H, int(y + 2 * R))
    if x1 - x0 < 2 or y1 - y0 < 2: return
    b = I[y0:y1, x0:x1]; Yg, Xg = np.mgrid[y0:y1, x0:x1].astype(F); g = np.exp(-(((Xg - x - .12 * R) / R) ** 2 + ((Yg - y) / (R * .5)) ** 2)) * a; b *= 1 - g[..., None]
def put(I, v, c, u, w_, hm=HM, dim=1., sh=.42):
    s = (hm * v.S / c['h']) if 'pm' not in c else v.S / c['pm']; x, y = v(u, w_); M_ = np.float64([[s, 0, x - c['a'][0] * s], [0, s, y - c['a'][1] * s]]); sh and (A.cast(I, c['q'], M_, (x, y), -.42, .26, .42, .035 * v.S), shadow(I, v, u, w_, sh)); over(I, c['q'], M_, dim); return s, x, y
def poly(I, v, Q, a, blur):
    s = np.array([v(*q) for q in Q]); x0, y0 = np.floor(s.min(0) - 3 * blur - 2).astype(int); x1, y1 = np.ceil(s.max(0) + 3 * blur + 2).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.int32((s - (x0, y0)) * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), max(.6, blur)).astype(F)[..., None] / 255; I[y0:y1, x0:x1] *= 1 - a * m
def car(I, v, t, n, u, w_, dyn=True):
    c = S_[n]; J_ = c['J']; l, wd = SZ[n]; q0 = t - 11.2 - D.LAG.get(n, 0); mv = dyn and D.travel(t, 0, 0) > .3; m = v.S; k = J_['k']; f = c['f']; bob = .014 * math.sin(t * 13 + len(n)) if mv else 0; pit = math.radians(.9 * math.exp(-q0 * 2.6) * math.sin(q0 * 8.5)) if dyn and q0 > 0 else math.radians(-.35) * (1 if dyn and -3.5 < q0 <= 0 else 0)      # 서면서 앞으로 숙였다 돌아온다
    ox, oy = v(u - J_['x0'] * f, w_ + wd / 2, 0); r = m * f / k      # 밑그림 1점 = 화면 몇 점(가로 · 세로 같음: 찌그러지지 않는다)
    M = np.float64([[r / c['s'][0], 0, ox + m * f * J_['cx'] - r * J_['w'] / 2 + r * (c['b'][0] - c['o'][0] / c['s'][0])], [0, r / c['s'][1], oy - m * f * J_['cy'] - r * J_['h'] / 2 + r * (c['b'][1] - c['o'][1] / c['s'][1]) - bob * m]])
    P = np.array([[M[0, 2], M[1, 2]], [M[0, 2] + M[0, 0] * J_['w'], M[1, 2]]])
    if P[0, 0] > W + 60 or P[1, 0] < -60: return
    if pit: cx_, cy_ = ox, oy; R_ = np.array([[math.cos(pit), math.sin(pit), 0], [-math.sin(pit), math.cos(pit), 0], [0, 0, 1]]); T_ = np.array([[1, 0, -cx_], [0, 1, -cy_], [0, 0, 1.]]); M = (np.linalg.inv(T_) @ R_ @ T_ @ np.vstack([M, [0, 0, 1]]))[:2]
    poly(I, v, [(u + .1, w_ - .1, 0), (u + l - .1, w_ - .1, 0), (u + l - .05, w_ + wd + .38, 0), (u + .05, w_ + wd + .38, 0)], .66, .15 * m); poly(I, v, [(u + .3, w_ + .2, 0), (u + l - .3, w_ + .2, 0), (u + l - .3, w_ + wd - .05, 0), (u + .3, w_ + wd - .05, 0)], .5, .05 * m); over(I, c['q'], M)
    for i, p in enumerate(c['L']): s = np.array(v(u - J_['x0'] * f + p[0] * f, w_ + wd / 2 - p[1] * f, p[2] * f)); g = on(t + .1 * len(n), i * .5); glow(I, *s, .15 * v.S, (.35, .30, 1.), .95 * g); glow(I, *s, .55 * v.S, (.08, .06, .85), .40 * g); x, y = v(u + 1.2, w_ + (wd + .9 if i else -1.)); glow(I, x, y, 1.1 * v.S, (.05, .04, .62), .26 * g)
    if dyn and D.travel(t, 0, 0) > .05: x, y = v(u - 3.2, w_ + wd / 2); glow(I, x, y, 1.5 * v.S, (.45, .62, .7), .16)
def cat(P, n=80):
    P = np.array(P, float); u = np.linspace(0, 1, n); k = len(P) - 1; i = np.minimum((u * k).astype(int), k - 1); t = (u * k - i)[:, None]; p = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]; return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
def tube(I, v, P, wm=.10, end=None):
    s = np.array([v(*q) for q in cat(P)]); 
    if end is not None: k = np.clip((np.linspace(0, 1, len(s)) - .75) / .25, 0, 1)[:, None]; s = s + (np.array(end) - s[-1]) * k * k * (3 - 2 * k)
    x0, y0 = np.floor(s.min(0) - 30).astype(int); x1, y1 = np.ceil(s.max(0) + 30).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    b = I[y0:y1, x0:x1]; w = wm * v.S; q = np.int32((s - (x0, y0)) * 16)
    def ln(of, wd): m = np.zeros(b.shape[:2], np.uint8); cv2.polylines(m, [q + np.int32([int(of[0] * 16), int(of[1] * 16)])], False, 255, max(1, int(round(wd))), cv2.LINE_AA, 4); return m
    m = cv2.GaussianBlur(ln((.18 * w, .5 * w), w * 1.15), (0, 0), max(.6, .28 * w)).astype(F)[..., None] / 255; b *= 1 - .55 * m
    for of, wd, c in (((0, 0), w, (96, 108, 122)), ((0, -.10 * w), .76 * w, (158, 172, 190)), ((0, -.22 * w), .32 * w, (204, 216, 230))): m = ln(of, wd).astype(F)[..., None] / 255; b *= 1 - m; b += F(c) * m
RS = np.random.RandomState(3); JT = RS.rand(900, 5)
def water(I, v, t, noz, tgt):
    n, T = np.array(noz, float), np.array(v(*tgt)); m = v.S; mid = (n + T) / 2 + np.array([-.3 * m, -1.5 * m]); B = lambda u: (1 - u) ** 2 * n + 2 * u * (1 - u) * mid + u * u * T; x0, y0 = np.floor(np.minimum(np.minimum(n, T), mid) - 1.2 * m).astype(int); x1, y1 = np.ceil(np.maximum(n, T) + 1.2 * m).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    L = np.zeros((y1 - y0, x1 - x0), np.uint8); O_ = np.array([x0, y0])
    for a, b, c, d, e in JT:
        u = (a + t * (1.5 if b < .5 else 2.)) % 1.; r = (.022 + .20 * u ** 1.8) * m; p = B(u) + np.array([c - .5, d - .5]) * 2 * r; u2 = max(0, u - .030 - .02 * e); p2 = B(u2) + np.array([c - .5, d - .5]) * 2 * (.022 + .20 * u2 ** 1.8) * m; cv2.line(L, tuple(np.int32((p - O_) * 16)), tuple(np.int32((p2 - O_) * 16)), int(70 + 170 * e * (1 - .45 * u)), max(1, int(.016 * m)), cv2.LINE_AA, 4)
    k = F(L) / 255; k = np.clip(k * .75 + cv2.GaussianBlur(k, (0, 0), .035 * m) * 1.15, 0, .9)[..., None]; b = I[y0:y1, x0:x1]; b[:] = b * (1 - k) + F([248, 240, 230]) * k
    for i in range(9): p = (t * 1.6 + i / 9) % 1; x, y = T + np.array([(.5 * math.sin(i * 2.4) + .5 * p) * m, (-.2 - 1.5 * p + .15 * math.cos(i)) * m]); steam(I, x, y, (.22 + .6 * p) * m, .34 * (1 - p) * min(1, p * 6))
def steam(I, x, y, r, a, c=(214, 206, 202)):
    R = int(r * 2.5); x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(W, int(x) + R), min(H, int(y) + R)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    Yg, Xg = np.mgrid[y0:y1, x0:x1].astype(F); g = np.exp(-((Xg - x) ** 2 + (Yg - y) ** 2) / (r * r)) * a; b = I[y0:y1, x0:x1]; b[:] = b * (1 - g[..., None]) + F(c) * g[..., None]
def flame(I, k, x, y, w, h, al=1.):
    """계산한 불꽃 k 장을 (가운데 x, 밑 y, 폭, 높이)에: 연기 · 창 모서리를 뺀 불꽃만"""
    q = X.f4s(k, True); hh, ww = q.shape[:2]; glow(I, x, y - .10 * h, .30 * w, (.03, .30, .85), .42 * al); over(I, q, np.float64([[w / ww, 0, x - w * .474], [0, h / hh, y - h * .917]]), al=al)
def plume(I, t, x, y, h, al, k=.985):
    q = A.plume(t + 5); hh, ww = q.shape[:2]; m = h / hh; over(I, q, np.float64([[m, 0, x - m * ww * .315], [0, m, y - m * hh * k]]), F([1.0, .97, .99]), al)
ped = lambda c: c
def step(c, t, t0, T, n): return c[min(n - 1, max(0, int((t - t0) / T * n)))]
def inside(I, v, T, S, fl):      # 공장 안: 안쪽 불 · 연기 · 고립 작업자
    op = 1.; m = v.S; OUT = lambda *a: 0.; t = T
    for i, (u, w_, z) in enumerate(((39, -15, 3.4), (33, -15.5, 3.), (36, -10.5, 3.8), (30.5, -12, 2.8), (27.3, -8.2, 1.9), (28.9, -8.9, 2.4), (18.9, -9.0, 1.7), (20.6, -9.9, 2.2))): x, y = v(u, w_); oi = 1 - OUT(u, w_); glow(I, x, y, 3.0 * m, (.03, .24, .66), .34 * fl * oi); flame(I, (T * 25 + i * 41), x, y, z * m * 2.3, z * m * 1.5, oi); flame(I, (T * 25 + i * 41 + 63), x + .45 * z * m, y + .12 * m, z * m * 1.7, z * m * 1.05, oi)
    for i, (u, w_) in enumerate(((38, -14), (33, -13))): x, y = v(u, w_, 2.); plume(I, T + i * 1.3, x, y, 15 * m, .80 * op)
    for i, (u, w_, z) in enumerate(((28.4, -8.9, 1.2), (19.6, -9.6, 1.1))): x, y = v(u, w_, z); plume(I, T * 1.0 + 2 + i * 1.7, x, y, (8.5 + i) * m, .8 * op * (1 - OUT(u, w_)))
    hz = cv2.warpAffine(HAZE(), np.float64([[3.2, 0, -300 - 34 * T], [0, 3.2, -260 - 9 * T]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)[..., None] * op * np.clip(1.15 - yy[..., None] / H * 1.1, 0, 1); I = I * (1 - .66 * hz) + F([50, 58, 80]) * .66 * hz
    x, y = v(23.5, -5.4); glow(I, x + 2 * m, y - .5 * m, 3.2 * m, (.02, .16, .5), .16 * fl * op)
    WK = [3, 1, 2, 1, 3, 7, 0, 7]; c = S['work'][WK[int(T * 6.5) % 8]]; c = dict(c, h=c['q'].shape[0] * .0 + S['work'][2]['q'].shape[0] * .86); q = c['q']
    k = 1.44 * BIG * m / (S['work'][6]['q'].shape[0] * .90); x, y = v(23.7, -5.5); x += .02 * m * math.sin(T * 3); [shadow(I, v, 23.7 + d, -5.5, .42, .5 * op) for d in (-.55, .55)]; over(I, q, np.float64([[k, 0, x - c['a'][0] * k], [0, k, y - c['a'][1] * k]]), .95, op)
    for i, a in enumerate((20.9, 21.8, 22.7, 23.6, 24.6, 25.5, 26.4)): x, y = v(a, -2.35 - .25 * (i % 2), .42 - .25 * (i % 3 == 1)); flame(I, (T * 25 + i * 33), x, y, (2.5 + .8 * (i % 3 == 1)) * m, (1.35 + .55 * (i % 3 == 1) + .2 * math.sin(i * 2.1)) * m, op); glow(I, x, y, .8 * m, (.03, .25, .7), .30 * fl * op)
    return I
def outside(I, v, T, S, fl):      # 닫힌 공장: 입구 불 · 창불 · 지붕 구멍
    wall = 1.; m = v.S; OUT = lambda *a: 1.; t = T
    # 입구 안 장애물의 약한 불, 창불, 지붕 구멍과 연기 기둥
    x, y = v(23.8, -3.5, 1.); glow(I, x, y, 1.6 * m, (.02, .22, .62), .42 * fl * wall)
    for i, a in enumerate((21.9, 22.6, 23.3, 24., 24.8, 25.6, 26.3)): x, y = v(a, -2.3 - .3 * (i % 2), .55); flame(I, (T * 25 + i * 33), x + .1 * m, y + (.95 - .3 * (i % 2)) * m, (2.2 + .6 * (i % 3 == 1)) * m, (1.2 + .35 * (i % 3 == 1)) * m, wall)
    for i, a0 in enumerate((20.3, 25., 29.7, 34.4, 39.1)): x, y = v(a0 + 1.7, .2, 4.75); wo = OUT(a0 + 1.7, 0, 4.7); glow(I, x, y - .6 * m, 1.9 * m, (.03, .28, .75), .42 * fl * wo); a = math.atan2(-sa * sp, ca); SK(I, T, i, v, a0, wo)
    x, y = v(31, -9.4, 9.7); A.HOLE.__code__; hole(I, v, t, wall)
    return I
def frame(t):
    if t >= 26.:
        import op_low; return op_low.frame(t)
    S = load(); v = V(t); I0, I1, op = ground(t, v); m = v.S; T = X.tau(t); X.SLOW[0] = X.SL[0] - .4 < t < X.SL[1] + .4; fl = .85 + .15 * math.sin(T * 17) * math.sin(T * 11 + 1); Fl = lambda I, T: inside(I, v, T, S, fl)
    if op > 0: I1 = inside(I1.astype(F), v, T, S, fl)
    if op < 1: I0 = outside(I0.astype(F), v, T, S, fl)
    I = I0 if op <= 0 else I1 if op >= 1 else X.explode(v, I0, I1, op, m)
    if op < .5: x, y = v(31, -9.4, 9.7 + 22 * (op / .85) ** 2.2); plume(I, T, x, y, 66 * cp * m * .92, .985 * (1 - min(1, op / .45)))
    # 차 · 사람
    J = []; add = lambda u, w_, f: J.append((w_ * ca - u * sa, f))
    add(-3.4 + 4.6, 5.6, lambda: car(I, v, t, 'tank', -3.4, 3.5, False)); add(7.3 + 3.9, 5.6, lambda: car(I, v, t, 'pump', 7.3, 3.5, False))
    ks = 1.36 * BIG * m / JH(); JP = []
    def crew(team, ph, tgt, hose, k=1.):      # 2인 1조 진압대(관창수 + 보조): 도착할 때 두 조가 함께 방수
        c = S['jet'][[0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1][int(T * 6 + ph) % 14]]; jx, jy = v(*team); jx += .012 * m * math.sin(t * 19 + ph); o = (jx - S['jet'][0]['a'][0] * ks, jy - S['jet'][0]['a'][1] * ks); M = np.float64([[ks, 0, o[0]], [0, ks, o[1]]]); e = HE(); tube(I, v, hose, .095, (o[0] + e[0] * ks, o[1] + e[1] * ks))
        def f(): A.cast(I, c['q'], M, (jx, jy), -.42, .24, .40, .035 * m); shadow(I, v, team[0] - .1, team[1], .5); shadow(I, v, team[0] + .5, team[1] - .55, .5); over(I, c['q'], M, k); n = NZ(); water(I, v, T + ph * .13, (o[0] + n[0] * ks, o[1] + n[1] * ks), tgt)
        add(*team, f)
    tube(I, v, [(5.6, 5.95, .75), (6.0, 6.8, .06), (7.6, 7.2, .05), (9.1, 6.8, .06), (9.45, 5.95, .8)], .115)
    crew((23.0, 3.7), 5, (36.1, .1, 5.5), [(11.4, 5.95, .95), (11.9, 6.3, .3), (13.2, 6.7, .06), (16.4, 5.4, .05), (19.4, 4.6, .05), (22.0, 4.4, .06)], .95)
    crew((19.2, 5.6), 0, (31.3, .1, 5.5), [(10.6, 5.95, .95), (11.0, 6.7, .3), (12.0, 7.6, .06), (14.2, 7.35, .05), (16.6, 6.9, .05), (18.3, 6.3, .06)]); add(10.0, 7.2, lambda: put(I, v, S['oper'], 9.95, 7.0, HM * .97))
    TW = 30.6
    def offi():
        wt = S['watch']; sw = lambda k: wt[k]
        if t < 20.3: return put(I, v, sw([0, 1, 6, 6, 6, 1, 0, 2, 3, 4, 3, 2, 0, 6, 6, 1, 0, 0][int((t - 8.3) / .72) % 18]), 14.2, 8.3)
        if t < 21.4: return put(I, v, step(S['turn'], t, 20.3, 1.1, 8), 14.2, 8.3)
        if t < D_.OFF1.T: q = D_.OFF1.at(t); return put(I, v, S['offi'][int(round((q[3] % 1) * 16)) % 16], q[0], q[1])
        if t < TW: k = [7, 0, 1, 2, 1, 2, 5, 3, 4, 4, 5, 1, 2, 1, 6, 6, 7, 7]; return put(I, v, S['report'][k[min(len(k) - 1, int((t - D_.OFF1.T) / (TW - D_.OFF1.T) * len(k)))]], 15.3, 10.9)
        if t < 31.5: return put(I, v, S['turn'][7 - min(7, int((t - TW) / .9 * 8))], 15.3, 10.9)
        if t < D_.OFF2.T: q = D_.OFF2.at(t); return put(I, v, S['offb'][int(round((q[3] % 1) * 16)) % 16], q[0], q[1])
        return put(I, v, sw([0, 6, 6, 6, 1, 0][int((t - D_.OFF2.T) / .5) % 6]), 17.6, 8.1)
    def boss():
        if t < 18.2: return
        if t < D_.BOSS.t0: return put(I, v, S['listen'][2], 23.9, 14.3)
        if t < D_.BOSS.T: q = D_.BOSS.at(t); return put(I, v, S['boss'][int(round((q[3] % 1) * 16)) % 16], q[0], q[1])
        if t < 31.2: k = [2, 2, 3, 3, 2, 4, 4, 4, 3, 2, 5, 5, 3, 2]; return put(I, v, S['listen'][k[min(len(k) - 1, int((t - D_.BOSS.T) / (31.2 - D_.BOSS.T) * len(k)))]], 16.9, 11.65)
        if t < 32.3: k = 7 - min(7, int((t - 31.2) / 1.1 * 8)); return put(I, v, S['rturn'][k], 16.9, 11.65, HM * (.95 if k < 3 else 1))
        k = [0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 1, 0, 0, 1, 6, 6, 6, 1, 0]; return put(I, v, S['watch'][k[min(len(k) - 1, int((t - 32.3) / .48))]], 16.9, 11.65)
    ou = D_.OFF1.at(t)[:2] if t < 31.45 else D_.OFF2.at(t)[:2]; add(*ou, offi); bu = D_.BOSS.at(t)[:2]; add(*bu, boss)
    for n in D.STOP: u = D.travel(t, D.STOP[n], D.LAG[n]); add(u + SZ[n][0] / 2, D.lane(u) + 1.2, lambda n=n, u=u: car(I, v, t, n, u, D.lane(u)))
    for _, f in sorted(J, key=lambda q: q[0]): f()
    I = tags(I, v, t)
    # 재 · 불티
    R = np.random.RandomState(11)
    for i in range(46): a, b, c_, s = R.rand(4); x = ((a * 1.3 + t * (.05 + .10 * s)) % 1.3 - .15) * W; y = ((b - t * (.02 + .05 * c_)) % 1.) * H; r = .8 + 1.9 * s * s; (glow(I, x, y, r * .8, (.10, .50, 1.), .85) if i % 4 == 0 else A.shade2(I, x, y, r, .45))
    g = 1 - .16 * np.clip(np.hypot((xx - v.X) / (W * .58), (yy - H / 2) / (H * .72)) - .55, 0, 1); I = I * g[..., None] * F([.98, .97, 1.0]); I = A.cover(I, t); ax, ay = v(23.9, -5.5, 1.6); bx, by = v(24.6, -2.3, .9)
    if 12.9 < t < 18: I = X.callout(I, [((ax + .75 * m, ay), (ax + 5.2 * m, ay - 1.3 * m), '고립된 작업자 2명', (178, 62, 12), 13.0, 17.9), ((bx - 1.2 * m, by), (bx - 4.6 * m if 0 else bx + 2.6 * m, by - 1.25 * m), '불로 막힌 입구', (40, 58, 92), 13.35, 17.9)], t)
    if t > ZT - .62: k = min(1, (t - ZT + .62) / .62); I = X.zoomblur(I, v(16.1, 11.4, 1.3), math.exp(1.5 * k ** 2.4), .16 * k ** 2)      # 두 사람 속으로 파고들어 눈높이로
    return np.clip(I, 0, 255).astype(np.uint8)
D_ = D; ZT = 26.
from PIL import Image, ImageDraw
def tags(I, v, t):      # 이름표: 만나는 순간부터 머리 위에 따라다닌다
    o = min(1, max(0, (t - 23.2) / .5))
    if o <= 0: return I
    q = D.OFF1.at(t) if t < 31.45 else D.OFF2.at(t); b = D.BOSS.at(t); f = D.FT(30); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); L = [(b, '지휘대장', (178, 62, 12), 1., .55), (q, '선착대장', (40, 58, 92), 1 - E(t, 31.6, 32.1), -.55), (q, '단위지휘관(선착대장)', (40, 58, 92), E(t, 31.6, 32.1), -.9)]
    for p, s, c, a, ox in L:
        if a * o <= .01: continue
        x, y = v(p[0], p[1]); k = E(t, 33, 35); x += ox * v.S * (1 - .55 * k) + (1.35 * v.S * k if s == '지휘대장' else 0); y -= HM * v.S + 34 - (.75 * v.S * k if s == '지휘대장' else 0); l = f.getlength(s) / 2 + 18; k = int(240 * a * o); d.rounded_rectangle((x - l, y - 25, x + l, y + 21), 8, fill=(*c, k)); d.text((x, y - 2), s, font=f, fill=(255, 255, 255, int(255 * a * o)), anchor='mm')
    m = np.asarray(im, F); a = m[..., 3:] / 255; return I * (1 - a) + m[..., 2::-1] * a
def HAZE():      # 바닥에 옅게 흐르는 연기 결
    if 'hz' not in S_: s = np.random.RandomState(8); n = sum(cv2.resize(F(s.rand(9 * k, 16 * k)), (960, 540), interpolation=cv2.INTER_CUBIC) / k ** .8 for k in (1, 2, 4, 9)); n = cv2.GaussianBlur(n, (0, 0), 5); lo, hi = np.percentile(n, 30), np.percentile(n, 97); S_['hz'] = F(np.clip((n - lo) / (hi - lo), 0, 1))
    return S_['hz']
def SK(I, t, i, v, a0, al):      # 벽면을 따라 기운 창불과 그 연기
    q = X.f4s(t * 25 + i * 37); A.quad(I, q, [v(*p) for p in A.winq(a0, 3.4, 4.7, (1.05, 1.15, 1.3, 1.25, 1.1)[i % 5])], al)
def hole(I, v, t, al):
    A_ = np.linspace(0, 2 * math.pi, 48)[:-1]; q = lambda k: [(31 + 4.6 * k * math.cos(a) * (1 + .16 * math.sin(3 * a + 1) + .07 * math.sin(9 * a)), y, 9.8 - abs(y + 10) * .26) for a in A_ for y in [-9.3 + 3. * k * math.sin(a) * (1 + .2 * math.sin(5 * a))]]; poly(I, v, q(1.7), .60 * al, .9 * v.S); poly(I, v, q(.9), .92 * al, .10 * v.S)
    for i in range(5): x, y = v(28.4 + 1.3 * i, -9.2 + .8 * math.sin(i * 2.), 9.6); glow(I, x, y, (.8 + .2 * math.sin(t * 13 + i * 2.2)) * v.S, (.04, .30, .85), .42 * al)
def JH():      # 관창수 조각: 아래쪽 대원의 헬멧 꼭대기~발 (점)
    if 'JH' not in S_: q = S_['jet'][0]['q']; hh = q.shape[0]; S_['JH'] = hh * .655
    return S_['JH']
def NZ():      # 관창 끝(조각 안의 점)
    if 'NZ' not in S_: q = S_['jet'][0]['q'][..., 3] > 128; Y, X = np.nonzero(q); i = np.argmin(Y); S_['NZ'] = (float(X[Y < Y.min() + 4].mean()), float(Y.min()))
    return S_['NZ']
def HE():      # 수관이 땅에 닿는 끝
    if 'HE' not in S_: q = S_['jet'][0]['q']; m = (q[..., 3] > 200) & (q[..., :3].min(2) > 150); Y, X = np.nonzero(m); k = Y > np.percentile(Y, 97); S_['HE'] = (float(X[k].mean()), float(Y[k].max()))
    return S_['HE']
if __name__ == '__main__':
    a = sys.argv[1:]; load(); plates(); A.sprites(); A.f4(0); import op_low; op_low.load()
    if a[0] == 'still':
        T = list(map(float, a[1:]))
        with ProcessPoolExecutor(4) as e: R_ = list(e.map(frame, T))
        k = 2 if len(T) > 1 else 1; w = 1000 if k == 2 else 1920; h = w * 9 // 16; Z = np.zeros((h * -(-len(T) // k), w * k, 3), np.uint8)
        for i, r in enumerate(R_): Z[i // k * h:i // k * h + h, i % k * w:i % k * w + w] = cv2.resize(r, (w, h), interpolation=cv2.INTER_AREA)
        cv2.imwrite(SP + 'out/k.jpg', Z, [1, 93])
    else:
        x, y, o = int(a[1]), int(a[2]), a[3]; os.makedirs(o, exist_ok=True)
        for i in range(x, y): cv2.imwrite(f'{o}/{i:04d}.png', frame(i / FPS))
