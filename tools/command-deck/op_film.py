"""15쪽 3판 「드론 한 번에 이어 찍기」 출동 부분(0~8.75초): 그린 길 밑판(c1~c3)을 콘티의 입체 자리에 입혀 카메라를 움직이고, 차 · 나무 · 전봇대 · 연기 · 불을 콘티 자리에 놓는다.
  python op_film.py still <초…>  → out/k.jpg      python op_film.py frames <처음> <끝> <폴더>   (24장/초)"""
import os, sys, math, numpy as np, cv2
os.environ['NO'] = 'cast,fire,smoke'
from concurrent.futures import ProcessPoolExecutor
import op_drone as D
from op_pose import key; import op_fx as X, op_yard as YD
cv2.setNumThreads(1); F = np.float32; W, H, FPS = 1920, 1080, 24; SP = '/tmp/claude-0/s/181949613437/scratchpad/'; G = SP + 'op4/'; E = D.E
def geom(t, path=None):
    o = D.PATH; D.PATH = path or o; D.GEO = []; D.chase(t); q = D.GEO; D.GEO = None; D.PATH = o; return q[0], q[1:]
class Cam:
    def __init__(s, c, w=W, h=H): s.C, s.rt, s.up, s.f, k = c; s.F = k * w; s.w, s.h = w, h
    def vw(s, P): d = np.asarray(P, float).reshape(-1, 3) - s.C; return np.stack([d @ s.rt, d @ s.up, d @ s.f], 1)
    def sc(s, P): v = s.vw(P); z = np.maximum(v[:, 2:], .3); return np.stack([s.w / 2 + s.F * v[:, 0] / z[:, 0], s.h / 2 - s.F * v[:, 1] / z[:, 0]], 1), v[:, 2]
def clip(V):      # 카메라 앞 + 화면 둘레(너무 큰 좌표가 칠하기를 망치지 않게)로 잘라 낸다
    for n, d in (((0, 0, 1.), .4), ((1., 0, 1.6), 0), ((-1., 0, 1.6), 0), ((0, 1., 1.2), 0), ((0, -1., 1.2), 0)):
        if len(V) < 3: return V
        s = V @ np.array(n) - d; o = []
        for a, b, p, q in zip(V, np.roll(V, -1, 0), s, np.roll(s, -1)):
            if p > 0: o.append(a)
            if (p > 0) != (q > 0): o.append(a + (b - a) * (p / (p - q)))
        V = np.array(o)
    return V
def depth(cam, polys, k=1.):
    """면을 뒤에서 앞으로 칠해 화소마다 앞쪽 거리(하늘 = 0)"""
    w, h = int(cam.w * k), int(cam.h * k); ID = np.zeros((h, w), np.int32); PL = [(0, 0, 1, 1e9)]; f = cam.F * k
    for Q in polys:
        V = clip(cam.vw(Q))
        if len(V) < 3: continue
        n = np.cross(V[1] - V[0], V[2] - V[0]); L = np.linalg.norm(n)
        if L < 1e-9: continue
        n /= L; q = np.stack([w / 2 + f * V[:, 0] / V[:, 2], h / 2 - f * V[:, 1] / V[:, 2]], 1)
        if q[:, 0].max() < 0 or q[:, 0].min() > w or q[:, 1].max() < 0 or q[:, 1].min() > h: continue
        PL.append((*n, n @ V[0])); cv2.fillPoly(ID, [np.int32(np.clip(q, -30000, 30000) * 16)], len(PL) - 1, cv2.LINE_8, 4)
    P = F(PL)[ID]; y, x = np.mgrid[0:h, 0:w].astype(F); r = P[..., 0] * (x + .5 - w / 2) / f - P[..., 1] * (y + .5 - h / 2) / f + P[..., 2]; r = np.where(np.abs(r) < 1e-6, 1e-6, r); z = P[..., 3] / r; z[ID == 0] = 0; z[(z < 0) | (z > 5000)] = 4000; return z
PT = {'n0': (0., 'd'), 'n1': (1.5, 'd'), 'n2': (3., 'd'), 'n3': (4.5, 'd'), 'n4': (6., 'd'), 'n5': (7.1, 'd'), 'm0': 0., 'c1': .3, 'm1': 1.3, 'm2': 2.3, 'm3': 3.4, 'c2': 4.5, 'm4': 5.9, 'm6': 7.1, 'm5': 8.2}; PLT = {}; NB = {}; SKIP = set(os.environ.get('SKIP', '').split(','))
def plates():
    if PLT: return PLT
    for k, t in PT.items():
        t, pth = t if isinstance(t, tuple) else (t, 'c')
        if not os.path.exists(G + k + '/out.png') or k in SKIP: continue
        a = cv2.imread(G + k + '/out.png'); a = cv2.resize(a, (2560, 1440), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(a, (0, 0), 1.6); a = cv2.addWeighted(a, 1.35, b, -.35, 0); c, p = geom(t, pth); cam = Cam(c, 2560, 1440); PLT[k] = (t if pth == 'd' else t + (0 if t > 8 else 30), cam, a, cv2.dilate(depth(cam, p, .5), np.ones((3, 3)))); NB[k] = YD.near(cam, PLT[k][3]); PLT[k] += (k,)
    return PLT
SKY = []
def sky_(rx, ry, cam):
    """하늘: 높이에 따른 색(첫 밑판) + 지평선의 산 · 먼 공장 띠(둘째 밑판) — 가까운 굴뚝이 겹쳐 비치지 않게 따로 만든다"""
    if not SKY:
        t, pc, im, dz, *_ = plates()['c1' if 'c2' not in PLT else 'c2']; ok = cv2.erode((cv2.resize(dz, (pc.w, pc.h), interpolation=cv2.INTER_NEAREST) == 0).astype(np.uint8), np.ones((9, 25)))
        AZ = np.linspace(-60, 60, 3000); EL = np.linspace(-1.5, 40, 1660); a_, e_ = np.meshgrid(np.radians(AZ), np.radians(EL)); h0 = math.atan2(pc.f[1], pc.f[0]); s_ = 1 if np.dot(pc.rt, [-math.sin(h0), math.cos(h0), 0]) > 0 else -1; d = np.stack([np.cos(e_) * np.cos(h0 + s_ * a_), np.cos(e_) * np.sin(h0 + s_ * a_), np.sin(e_)], 2)
        z = d @ pc.f; mx, my = F(pc.w / 2 + pc.F * (d @ pc.rt) / np.maximum(z, .05)), F(pc.h / 2 - pc.F * (d @ pc.up) / np.maximum(z, .05)); inn = (z > .3) & (mx > 2) & (mx < pc.w - 3) & (my > 2) & (my < pc.h - 3); P = cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(F); m = (cv2.remap(ok, mx, my, cv2.INTER_NEAREST) > 0) & inn
        g = np.zeros((len(EL), 3)); n = np.zeros(len(EL)); up = EL > 4.2
        for i in range(len(EL)):
            if m[i].sum() > 60: g[i] = np.median(P[i][m[i]], 0); n[i] = 1
        k = np.nonzero(n)[0]; g = np.stack([np.interp(np.arange(len(EL)), k, g[k, c]) for c in range(3)], 1); top = k[-1]; g[top:] = g[top - 5] + (np.arange(len(EL) - top)[:, None] * (g[top - 5] - g[top - 205]) / 200.) * np.exp(-np.arange(len(EL) - top) / 500.)[:, None]; g = np.stack([np.convolve(np.pad(g[:, c], 12, 'edge'), np.ones(25) / 25, 'valid') for c in range(3)], 1)
        G_ = np.repeat(F(g)[:, None], len(AZ), 1); lo = EL < 4.; B = P.copy()      # 낮은 띠: 빈 곳은 옆의 띠를 옮겨 채운다
        M_ = m & lo[:, None]; col = M_[(EL > -.2) & (EL < 3)].mean(0) > .97; ci = np.nonzero(col)[0]
        idx = np.arange(len(AZ)); 
        if len(ci):
            runs = np.split(ci, np.nonzero(np.diff(ci) > 1)[0] + 1); best = max(runs, key=len); w_ = len(best); tri = np.abs((idx - best[0] + w_) % (2 * w_) - w_).clip(0, w_ - 1); src = best[0] + tri; B = np.where(M_[..., None], P, P[:, src]); 
            for c in idx: pass
        W_ = np.clip((2.9 - EL) / .8, 0, 1)[:, None, None]; G_ = G_ * (1 - W_) + cv2.GaussianBlur(B, (3, 3), .6) * W_; SKY.append((F(G_), h0, s_))
    G_, h0, s_ = SKY[0]; d = rx[..., None] * F(cam.rt) + ry[..., None] * F(cam.up) + F(cam.f); az = np.degrees(np.arctan2(d[..., 1], d[..., 0]) - h0); az = (az + 180) % 360 - 180; el = np.degrees(np.arctan2(d[..., 2], np.hypot(d[..., 0], d[..., 1])))
    return cv2.remap(G_, F((s_ * az + 60) / 120 * 2999), F((el + 1.5) / 41.5 * 1659), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def ground(t):
    c, polys = geom(t); cam = Cam(c); z = depth(cam, polys); y, x = np.mgrid[0:H, 0:W].astype(F); rx, ry = (x + .5 - W / 2) / cam.F, -(y + .5 - H / 2) / cam.F; sky = z == 0; Z = np.where(sky, 1., z)[..., None]
    ray = rx[..., None] * F(cam.rt) + ry[..., None] * F(cam.up) + F(cam.f); X = ray * Z + np.where(sky[..., None], 0, F(cam.C)); acc, ws = np.zeros((H, W, 3)), np.zeros((H, W)); last = None
    dm = min(abs(q[0] - t) for q in plates().values()); P = sorted(plates().values(), key=lambda q: abs(q[0] - t), reverse=True)
    yd = (np.abs(X[..., 2]) < .05) & (X[..., 1] > 17.6) & (X[..., 1] < 46) & ~sky; bad = np.zeros((H, W), F)
    for tp, pc, im, dz, kn in P:
        if (abs(tp - t) < 3 and math.exp(-((abs(tp - t)) ** 2 - dm ** 2) / .22 ** 2) < 1e-14) or (tp > 15 and np.linalg.norm(pc.C - cam.C) > 26) or (3 <= abs(tp - t) and tp < 15): continue
        d = X - np.where(sky[..., None], 0, F(pc.C)); vz = d @ F(pc.f); ok = vz > .4; q = np.where(ok, vz, 1.); mx, my = pc.w / 2 + pc.F * (d @ F(pc.rt)) / q - .5, pc.h / 2 - pc.F * (d @ F(pc.up)) / q - .5
        col = cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(F); edge = np.clip(np.minimum(np.minimum(mx, pc.w - mx), np.minimum(my, pc.h - my)) / 60, 0, 1) * ok
        dd = cv2.remap(dz, mx * .5, my * .5, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); vis = np.where(sky, dd < .5, (np.abs(dd - vz) < .35 + .03 * vz)).astype(F); vis = cv2.GaussianBlur(vis, (0, 0), 1.2)
        sharp = np.clip(np.where(sky, 1, z / q), .15, 1.3) ** 2.5; near = math.exp(-((abs(tp - t)) ** 2 - dm ** 2) / .22 ** 2) if abs(tp - t) < 3 else 2e-4 * (math.exp(-(np.linalg.norm(pc.C - cam.C) / 14) ** 2) + .02) if tp > 15 else 0; wt = edge * vis * sharp * near + 1e-9 * edge * max(near, 1e-9) + 1e-22 * max(near, 1e-9); bb = cv2.remap(NB[kn], mx * .5, my * .5, cv2.INTER_NEAREST) > 0; b2 = yd & bb; bad += np.where(b2, wt, 0); wt = np.where(b2, wt * 1e-7, wt); acc += col * wt[..., None]; ws += wt
    I = F(acc / ws[..., None]); k = np.where(yd, bad / (bad + ws), 0); k = cv2.GaussianBlur(F(k), (0, 0), 7)[..., None] * yd[..., None]; I = I * (1 - k) + YD.floor(X, {q[-1]: q[:4] for q in PLT.values()}) * k; I *= np.where(yd, YD.contact(X), 1)[..., None]; I = F(YD.boxes(I, X, cam)); s = cv2.GaussianBlur(sky.astype(F), (0, 0), .7)[..., None]; return cam, I * (1 - s) + sky_(rx, ry, cam) * s if sky.any() else I, z
# ── 조각 ──
def spr(n, box=None):
    a = cv2.imread(G + n + '/out.png'); a = cv2.resize(a, (1672, 941)) if a.shape[1] > 1500 else a; c, al = key(a); al = cv2.erode(al.astype(F), np.ones((2, 2))); q = np.dstack([c * al[..., None], al * 255]).astype(F)
    if box: m = np.zeros(al.shape, F); m[box[1]:box[3], box[0]:box[2]] = 1; q *= m[..., None]
    return q
# (그림 x, y, 앞에서부터 거리 a, 왼쪽(길 가운데 쪽 반대) 면에서 b, 높이 z)
LM = {'cmd': ('r_cmd', None, [(305, 668, .95, .05, 0), (815, 915, 4.1, .05, 0), (1020, 885, 5.1, .1, .3), (1430, 770, 5.1, 1.85, .3), (1020, 320, 5., .15, 1.85), (1350, 285, 5., 1.75, 1.85)]),
      'res': ('r_res', None, [(335, 690, 1.3, 0, 0), (825, 915, 5.6, 0, 0), (1080, 893, 7.9, 0, .5), (1500, 800, 7.9, 2.4, .5), (1075, 340, 7.85, 0, 2.9), (1465, 290, 7.85, 2.4, 2.9)]),
      'bus': ('r_bus', None, [(250, 712, 1.3, 0, 0), (925, 915, 5.4, 0, 0), (1265, 900, 7.4, 0, .35), (1605, 800, 7.4, 2.3, .35), (1285, 340, 7.3, .1, 2.7), (1565, 250, 7.3, 2.2, 2.7)]),
      'trail-': ('p_r1', (0, 0, 1000, 480), [(145, 385, 1.3, 0, 0), (680, 462, 11., 0, 0), (780, 455, 13.4, 0, .45), (932, 405, 13.4, 2.4, .45), (790, 193, 13.3, 0, 3.7), (929, 155, 13.3, 2.4, 3.7)]),
      'cargo-': ('p_r1', (1050, 150, 1672, 480), [(1297, 428, 4., 0, 0), (1175, 373, .9, 0, 0), (1339, 403, 5.1, 0, .65), (1466, 381, 5.1, 1.75, .65), (1339, 340, 5.1, 0, 1.05), (1467, 314, 5.1, 1.75, 1.05)]),
      'wing-': ('p_r1', (0, 480, 850, 941), [(163, 763, 1.3, 0, 0), (440, 880, 7., 0, 0), (595, 897, 9.6, 0, .45), (749, 855, 9.6, 2.4, .45), (595, 620, 9.5, 0, 3.5), (761, 591, 9.5, 2.4, 3.5)]),
      'boxt-': ('p_r1', (900, 480, 1672, 941), [(1017, 780, 1.2, 0, 0), (1225, 884, 5.2, 0, 0), (1331, 887, 7.2, 0, .5), (1474, 857, 7.2, 2.2, .5), (1323, 633, 7.1, 0, 3.), (1491, 591, 7.1, 2.2, 3.)]),
      'cargo+': ('p_l1', (0, 0, 850, 400), [(400, 319, .9, 0, 0), (249, 262, 3.9, 0, 0), (440, 307, 0, 0, .3), (622, 286, 0, 1.75, .3), (417, 101, .6, .15, 1.9), (563, 97, .6, 1.6, 1.9)]),
      'cargo2+': ('p_l1', (300, 400, 1300, 941), [(860, 867, 1.3, 0, 0), (550, 793, 5.4, 0, 0), (928, 837, 0, 0, .4), (1187, 810, 0, 2.2, .4), (928, 541, .3, .1, 2.4), (1130, 534, .3, 2.1, 2.4)]),
      'taxi+': ('p_l1', (900, 0, 1672, 400), [(1237, 328, .9, 0, 0), (1062, 255, 3.5, 0, 0), (1277, 319, 0, .1, .2), (1487, 303, 0, 1.65, .2), (1213, 111, 2., .25, 1.42), (1365, 108, 1.9, 1.5, 1.42)])}
if os.path.exists(G + 'lm2.py'): exec(open(G + 'lm2.py').read())
SUB = {'van-': 'cargo-', 'suv-': 'cargo-', 'sedan-': 'cargo-', 'fork-': None, 'fork+': None, 'suv+': 'taxi+', 'sedan+': 'taxi+', 'van+': 'cargo+', 'boxt+': 'cargo2+'}
CACHE = {}
def over(I, q, M, dim=1., al=1.):
    """조각(미리 곱한 색 0~255 · 덮는 정도 0~255)을 아핀 M 으로 놓는다"""
    h, w = q.shape[:2]; c = np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1]], float) @ M.T; x0, y0 = np.floor(c.min(0)).astype(int) - 2; x1, y1 = np.ceil(c.max(0)).astype(int) + 2; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    s = math.sqrt(abs(np.linalg.det(M[:, :2])))
    k = 1
    while s * k < .55 and k < 32: k *= 2
    if k > 1:
        kk = (id(q), k)
        if kk not in CACHE: CACHE[kk] = cv2.resize(q, (w // k, h // k), interpolation=cv2.INTER_AREA)
        q = CACHE[kk]; M = M.copy(); M[:, 2] += M[:, :2] @ np.array([(k - 1) / 2, (k - 1) / 2]); M[:, :2] *= k
    M = M.copy(); M[:, 2] -= (x0, y0); r = cv2.warpAffine(q, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); a = r[..., 3:] / 255 * al; b = I[y0:y1, x0:x1]; b *= 1 - a; b += r[..., :3] * al * dim
def fit(cam, L, u, l, v, w, d):
    P = np.array([(u + a if d < 0 else u + l - a, v + w - b, z) for _, _, a, b, z in L]); s, z = cam.sc(P)
    if z.min() < 1.2: return None
    A = np.array([(x, y, 1) for x, y, *_ in L], float); X, *_ = np.linalg.lstsq(A, s, rcond=None); return X.T
def shade(I, cam, Q, a, blur):
    s, z = cam.sc(Q)
    if z.min() < 1: return
    x0, y0 = np.floor(s.min(0) - 3 * blur - 2).astype(int); x1, y1 = np.ceil(s.max(0) + 3 * blur + 2).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2 or x1 - x0 > 4000: return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.int32((s - (x0, y0)) * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), max(.6, blur)).astype(F)[..., None] / 255; I[y0:y1, x0:x1] *= 1 - a * m
def glow(I, x, y, r, col, a):
    R = int(r * 3); x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(W, int(x) + R), min(H, int(y) + R)
    if x1 - x0 < 2 or y1 - y0 < 2 or r < .3: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * a; b = I[y0:y1, x0:x1]; b += (255 - b) * np.clip(g[..., None] * F(col), 0, 1)
SPR = {}
def f4(k, free=False):
    """새 불 조각(op_fire4.py: 선착대장 22쪽과 같은 계산). free = 연기와 창 모서리를 빼고 불꽃만"""
    if 'f4' not in SPR4: SPR4['f4'] = np.load(G + 'fire4.npy', mmap_mode='r')
    q = np.asarray(SPR4['f4'][k % 150], F)
    if free: b = q[..., 2] / 255; w = np.clip((b - .30) / .40, 0, 1); w = w * w * (3 - 2 * w); hh, ww = b.shape; X = np.abs(np.arange(ww) / ww - .474) / .215; Y = np.arange(hh) / hh; w = w * (np.clip((.915 - .10 * X ** 2 + .012 * np.sin(np.arange(ww) * .22 + k * .5) - Y[:, None]) / .07, 0, 1) * np.clip((1.15 - X) / .35, 0, 1)); q = q.copy(); q[..., 1] = np.minimum(q[..., 1], q[..., 2] * .80); q = np.dstack([q[..., :3] * w[..., None], np.maximum(q[..., 2] * .92, q[..., 3] * .35) * w])
    return F(q)
SPR4 = {}
def relief(q, lx, ly, k=.2, rim=.5, s=.045):
    """살짝 입체로(2026-12-30 사용자 요청 「약간 3d 느낌도」): 둥근 몸에 빛이 드는 쪽은 밝게 · 반대쪽은 어둡게, 불 쪽 가장자리에 따뜻한 테두리 빛. (lx, ly) = 빛이 오는 쪽"""
    p = 8; Q = cv2.copyMakeBorder(q, p, p, p, p, cv2.BORDER_CONSTANT); a = Q[..., 3] / 255; r = max(2., s * min(max(q.shape[:2]), 520)); b = cv2.GaussianBlur(a, (0, 0), r); gx, gy = -cv2.Sobel(b, cv2.CV_32F, 1, 0) * r, -cv2.Sobel(b, cv2.CV_32F, 0, 1) * r; n = math.hypot(lx, ly); d = (gx * lx + gy * ly) / n; d = np.clip(d / (np.percentile(np.abs(d[a > .5]), 96) + 1e-4), -1, 1); w = max(1.5, r * .16); M = np.float32([[1, 0, -lx / n * w], [0, 1, -ly / n * w]]); e = np.clip(a - cv2.warpAffine(a, M, (a.shape[1], a.shape[0])), 0, 1); e = cv2.GaussianBlur(F(e), (0, 0), w * .35) * a
    o = Q.copy(); o[..., :3] = Q[..., :3] * (1 + k * d)[..., None] + F([60, 150, 255]) * (e * rim)[..., None]; o[..., :3] = np.minimum(o[..., :3], Q[..., 3:]); return F(o[p:-p, p:-p])
def cast(I, q, M, foot, dx, dy, a, bl, c=.16):
    """조각의 그림자를 땅에 눕힌다: 발을 축으로 위쪽일수록 (dx, dy)로 밀린다"""
    A3 = np.vstack([M, [0, 0, 1]]); fx, fy = foot; S3 = np.array([[1, -dx, dx * fy], [0, -dy, fy + dy * fy], [0, 0, 1.]]); T = (S3 @ A3)[:2]; h, w = q.shape[:2]; P = np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1.]]) @ T.T; x0, y0 = np.floor(P.min(0) - 4 * bl).astype(int); x1, y1 = np.ceil(P.max(0) + 4 * bl).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    T[:, 2] -= (x0, y0); m = cv2.warpAffine(q[..., 3], T, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA) / 255; m = cv2.GaussianBlur(m, (0, 0), max(.8, bl)); yy_ = np.arange(y0, y1)[:, None]; L_ = abs(dy) * h * math.sqrt(abs(np.linalg.det(M[:, :2]))) + 1; m = m * np.clip(1.05 - .75 * np.abs(yy_ - fy) / L_, 0, 1); I[y0:y1, x0:x1] *= 1 - (a * m)[..., None]
def quad(I, q, P, al=1., m=None):
    """조각을 화면 네 점(왼위 · 오른위 · 오른아래 · 왼아래)에 원근까지 맞춰 놓는다. m = 가림판(1 = 보임)"""
    P = F(P); x0, y0 = np.floor(P.min(0)).astype(int) - 1; x1, y1 = np.ceil(P.max(0)).astype(int) + 1; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    h, w = q.shape[:2]; M = cv2.getPerspectiveTransform(F([(0, 0), (w, 0), (w, h), (0, h)]), P - F([x0, y0])); r = cv2.warpPerspective(q, M, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC if P[1, 0] - P[0, 0] > w else cv2.INTER_AREA); a = np.clip(r, 0, 255) * al
    if m is not None: a = a * m[y0:y1, x0:x1, None]
    b = I[y0:y1, x0:x1]; b *= 1 - a[..., 3:] / 255; b += a[..., :3]
def winq(u0, wd, z0, ht, sx=1.393, sz=.95):      # 창 하나(왼쪽 u0, 폭 wd, 아래 z0)에서 나오는 불의 네 점(세계)
    c = u0 + wd / 2; return [(c - 2.7 * sx, .15, z0 + 5. * sz * ht), (c + 3. * sx, .15, z0 + 5. * sz * ht), (c + 3. * sx, .15, z0 - .45 * sz * ht), (c - 2.7 * sx, .15, z0 - .45 * sz * ht)]
def sprites():
    if SPR: return SPR
    for k, (n, b, L) in LM.items():
        if os.path.exists(G + n + '/out.png'): SPR[k] = (spr(n, b), L)
    q = spr('tree'); SPR['tree'] = [q[300:900, a:b] for a, b in ((50, 285), (330, 570), (620, 865), (910, 1160))]; SPR['pole'] = q[25:895, 1225:1355]
    c = cv2.imread(G + 'col/out.png').astype(F); m = c.min(2); a = np.clip((247 - m) / 95, 0, 1); a = cv2.GaussianBlur(a, (0, 0), 1.2); h, w = a.shape; a *= np.clip((h - np.arange(h) - 2) / 40, 0, 1)[:, None]; o = np.clip((c - (1 - a[..., None]) * 255) / np.maximum(a[..., None], .06), 0, 255); SPR['col'] = cv2.resize(np.dstack([o * a[..., None], a * 255]).astype(F), (w * 3 // 4, h * 3 // 4), interpolation=cv2.INTER_AREA)
    SPR['fire'] = np.load(G + 'fire.npy', mmap_mode='r'); r = np.random.RandomState(4); SPR['nz'] = [cv2.resize(cv2.GaussianBlur(r.standard_normal((90, 70)).astype(F), (0, 0), s_), (814, 1086), interpolation=cv2.INTER_CUBIC) for s_ in (2.5, 2.5, 5, 5)]; SPR['nz'] = [n / n.std() for n in SPR['nz']]
    return SPR
def plume(t):      # 밑동을 중심으로 부풀며 오르는 연기: 세 겹을 엇갈려 이음
    q = sprites()['col']; n1, n2, n3, n4 = SPR['nz']; h, w = q.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(F); bx, by = w * .315, h * 1.02; up = np.clip((by - yy) / h, 0, 1); s = 0; ws = 0
    for j in range(3):
        p = (t / 3.4 + j / 3) % 1; wt = (1 - abs(2 * p - 1)) ** 1.2 + 1e-3; g = math.exp(-(p - .5) * .52); mv = (p - .5); mx = bx + (xx - bx) * g + (n1 * 9 + n3 * 14) * mv * 2 * (.25 + up); my = by + (yy - by) * g + (n2 * 9 + n4 * 14) * mv * 2 * (.25 + up); s = s + cv2.remap(q, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * wt; ws += wt
    return s / ws
def HOLE(I, cam, t):      # 지붕을 뚫고 나온 자리: 그을음 → 검은 구멍 → 안쪽 불빛
    A_ = np.linspace(0, 2 * math.pi, 48)[:-1]; q = lambda k: [(31 + 6 * k * math.cos(a) * (1 + .16 * math.sin(3 * a + 1) + .07 * math.sin(9 * a)), y, 9.8 - abs(y + 10) * .26) for a in A_ for y in [-9.3 + 3.2 * k * math.sin(a) * (1 + .2 * math.sin(5 * a))]]; zc = max(4, cam.vw([(31, -9, 9)])[0, 2]); u = cam.F / zc
    shade(I, cam, q(1.75), .62, 1.1 * u); shade(I, cam, q(.92), .93, .10 * u); c, _ = cam.sc([(31, -9.3, 9.6)])
    for i in range(5): d, _ = cam.sc([(27 + 2 * i, -9.2 + .8 * math.sin(i * 2.), 9.6)]); glow(I, *d[0], (1.0 + .25 * math.sin(t * 13 + i * 2.2)) * u, (.10, .50, 1.), .75)
def on(t, k): p = (t * 2.2 + k) % 1; return max(0., 1 - abs(p - .15) / .13) + max(0., 1 - abs(p - .42) / .13)
LAMP = dict(cmd=((480, 122), (700, 100)), res=((330, 55), (480, 45)), bus=((255, 60), (400, 45)))
TF = 3.9      # 달리는 동안 앞 공장 지붕으로 불기둥이 솟는 때
def frame(t):
    S = sprites(); cam, I, z = ground(t); I = I * F([.97, .95, .97]); LD = sorted(((D.travel(t, D.STOP[n], D.LAG[n]), n) for n in D.STOP)); I0 = None
    # 연기 기둥: 앞 건물 뒤로
    q = plume(t + 5); h, w = q.shape[:2]; base, zz = cam.sc([(31, -10, 8.2)]); m = 66. * cam.F / zz[0] / h; hz = np.hypot(cam.rt[0], cam.rt[1]); M = np.array([[m, 0, base[0, 0] - m * w * .315], [0, m, base[0, 1] - m * h * .985]]); L = np.zeros((H, W, 4), F); r = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_AREA if m < 1 else cv2.INTER_LINEAR); vis = cv2.GaussianBlur(((z == 0) | (z > zz[0] - 7)).astype(F), (0, 0), .8)[..., None]
    HOLE(I, cam, t); a = r[..., 3:] / 255 * vis; I = I * (1 - a) + r[..., :3] * vis * F([1.02, .96, .98])
    fl = .85 + .15 * math.sin(t * 17) * math.sin(t * 11 + 1); glow(I, base[0, 0], base[0, 1] - 30 * m, 95 * m * 1.2, (.05, .30, .75), .30 * fl)
    if 0: hole = [(31 + 5.2 * math.cos(a_) * (1 + .18 * math.sin(3 * a_ + 1)), -9.2 + 2.6 * math.sin(a_) * (1 + .22 * math.sin(5 * a_)), 9.55) for a_ in np.linspace(0, 2 * math.pi, 40)[:-1]]
    if 0: J0 = lambda k: [(31 + (x - 31) * k, -9.2 + (y + 9.2) * k, min(9.8, 9.8 - abs(-9.2 + (y + 9.2) * k + 10) * .26)) for x, y, _ in hole]
    # 창불
    for i, a0 in enumerate((36, 31, 26, 21)):
        ht = (1.2, 1.4, 1.3, 1.)[i]; rt = cam.rt * (1 if cam.rt[0] >= 0 else -1); dr = np.array([.62, 0, 0]) + .55 * np.array([rt[0], rt[1], 0]); dr /= np.linalg.norm(dr); dr *= 1.31; c_ = np.array([a0 + 1.6, .75, 4.7]); U_ = np.array([0, 0, .95 * ht]); s, zq = cam.sc([c_ - 2.7 * dr + 5 * U_, c_ + 3. * dr + 5 * U_, c_ + 3. * dr - .45 * U_, c_ - 2.7 * dr - .45 * U_])      # 비스듬히 보아도 납작하지 않게 우리 쪽으로 돌려 세운다
        if zq.min() > 1.5: quad(I, f4(int(t * 25 + i * 37)), s); c0, zc = cam.sc([(a0 + 1.6, .3, 5.6)]); glow(I, *c0[0], 3.0 * cam.F / zc[0], (.03, .24, .66), .38 * fl)
        if zq.min() > 1.5: xs, zs = cam.sc([(a0 + 1.6, .6, 4.7 + 3.4 * ht)]); q = plume(t * 1.2 + i * 1.7); h_ = q.shape[0]; w_ = np.clip((1 - np.arange(h_) / h_) / .42, 0, 1); w_ = w_ * w_ * (3 - 2 * w_) * np.clip(np.arange(h_) / h_ / .38, 0, 1) ** 1.5; q = F(q * w_[:, None, None]); kk = 13 * cam.F / zs[0] / h_; over(I, q, np.float64([[kk, 0, xs[0, 0] - kk * q.shape[1] * .40], [0, kk, xs[0, 1] - kk * h_ * .80]]), F([.72, .69, .72]), .75)
    # 땅 그림자 · 경광등이 길에 비친 빛
    cars = [(D.KIND[n][0], D.KIND[n][1], n, u, v, d, hz_) for n, u, v, d, hz_ in D.PARK]
    for l, w_, n, u, v, d, _ in cars: shade(I, cam, [(u - .25, v - .3, 0), (u + l + .25, v - .3, 0), (u + l + .25, v + w_ + .3, 0), (u - .25, v + w_ + .3, 0)], .55, .22 * cam.F / max(4, cam.vw([(u, v, 0)])[0, 2]))
    SZ = dict(cmd=(5.1, 1.9), res=(7.9, 2.4), bus=(7.4, 2.3))
    for u, n in LD:
        l, w_ = SZ[n]; v = D.lane(u); zc = max(4, cam.vw([(u, v, 0)])[0, 2]); shade(I, cam, [(u - .3, v - .4, 0), (u + l + .3, v - .4, 0), (u + l + .3, v + w_ + .5, 0), (u - .3, v + w_ + .5, 0)], .6, .25 * cam.F / zc)
        for sd, ph in ((-1, 0), (1, .5)): c0, zc = cam.sc([(u + 1, v + w_ / 2 + sd * 2.6, 0)]); zc[0] > 3 and glow(I, *c0[0], 1.5 * cam.F / zc[0], (.05, .04, .62), .30 * on(t + .1 * len(n), ph))
        c0, zc = cam.sc([(u - 6, v + w_ / 2, 0)]); zc[0] > 3 and glow(I, *c0[0], 2.4 * cam.F / zc[0], (.45, .62, .7), .16)      # 앞을 비추는 전조등
    # 조각: 오른쪽 길가 → 전봇대 → 출동대 → 왼쪽 길가 → 나무 (같은 줄에서는 먼 것부터)
    I = X.fireball(I, t, t - TF, base[0, 0], base[0, 1] - .3 * cam.F / zz[0], cam.F / zz[0]) if t > TF else I
    J = []
    for l, w_, n, u, v, d, hz_ in cars:
        k = n + ('-' if d < 0 else '+'); k = k if k in S else SUB.get(k)
        if k is None or k not in S: continue
        def f(k=k, l=l, w_=w_, u=u, v=v, d=d, hz_=hz_):
            q, L_ = S[k]; M = fit(cam, L_, u, l, v, w_, d)
            if M is None: return
            near = max(on(t + .1 * len(n_), .25) * max(0, 1 - abs(uu - u) / 14) for uu, n_ in LD); over(I, q, M, F([1 - .05 * near, 1 - .06 * near, 1 + .16 * near]) * .93)
            if hz_ and (t * 1.6) % 1 < .5:
                for b in (.15, w_ - .15): c0, zc = cam.sc([(u + l, v + b, .8)]); glow(I, *c0[0], .16 * cam.F / zc[0], (.10, .62, 1.), .8)
        J.append(((1 if v < 8 else 4), u, f))
    for u, n in LD:
        def f(u=u, n=n):
            q, L_ = S[n]; l, w_ = SZ[n]; bob = .018 * math.sin(t * 13 + len(n) * 2) + .012 * math.sin(t * 21 + u * .1); M = fit(cam, [(x, y, a, b, z_ + bob) for x, y, a, b, z_ in L_], u, l, D.lane(u), w_, -1)
            if M is None: return
            over(I, q, M)
            for i, p in enumerate(LAMP[n]): s = M @ np.array([*p, 1.]); k = math.sqrt(abs(np.linalg.det(M[:, :2]))); g = on(t + .1 * len(n), i * .5); glow(I, *s, 60 * k, (.35, .30, 1.), .95 * g); glow(I, *s, 210 * k, (.08, .06, .85), .42 * g)
        J.append((3, u, f))
    for i, u in enumerate(range(-104, 190, 26)):
        def f(u=u, i=i):
            c0, zc = cam.sc([(u, 1.3, 0), (u, 1.3, 9.2)])
            if zc.min() < 2: return
            for y in (.55, 2.05):
                V = np.array([(u - 26 * j / 12, y, 8.75 - .9 * math.sin(math.pi * j / 12)) for j in range(13)]); s, zz_ = cam.sc(V); ok = zz_ > 1.5
                if ok.sum() > 1: wd = max(1, int(round(.035 * cam.F / zz_[ok].min()))); B = I[:, :].astype(F); m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.int32(np.clip(s[ok], -8000, 8000) * 16)], False, 255, wd, cv2.LINE_AA, 4); I[m > 0] *= (1 - .78 * (m[m > 0].astype(F) / 255) * min(1, .05 * cam.F / zz_[ok].min() + .25))[:, None]
            q = S['pole']; hh, ww = q.shape[:2]; k = np.hypot(*(c0[1] - c0[0])) / hh; dx = (c0[1] - c0[0]) / hh; over(I, q, np.array([[k, -dx[0], c0[0, 0] - k * ww * .46 + dx[0] * hh], [0, -dx[1], c0[0, 1] + dx[1] * hh]]), .95)
        J.append((2, u, f))
    for i, u in enumerate(range(-90, 230, 13)):
        def f(u=u, i=i):
            c0, zc = cam.sc([(u, 15.6, 0), (u, 15.6, 3.7)])
            if zc.min() < 2.2: return
            q = S['tree'][i % 4]; hh, ww = q.shape[:2]; dx = (c0[1] - c0[0]) / hh; k = np.hypot(*dx) * 1.05; over(I, q, np.array([[k, -dx[0], c0[0, 0] - k * ww * .5 + dx[0] * hh], [0, -dx[1], c0[0, 1] + dx[1] * hh]]), .92)
        J.append((5, u, f))
    # 이미 와 있는 펌프차 · 물탱크차: 멀리서는 뒷모습 구조공작차 조각으로 보이지 않게 작은 상자 그대로 쓰지 않고 뒤에서 본 펌프차 조각(있으면)
    if 'pump-' in S:
        for k, u, l in (('tank-', -1.4, 7.6), ('pump-', 7.7, 7.)): J.append((2.5, u, lambda k=k, u=u, l=l: (lambda M: None if M is None else over(I, S[k][0], M))(fit(cam, S[k][1], u, l, 3.5, 2.4, -1))))
    for *_, f in sorted(J, key=lambda q: q[:2]): f()
    if t > TF: gb = X.burst(t - TF, .1, .3, 1.2); I = I * (1 + F([.0, .05, .11]) * gb)      # 번쩍: 길과 차가 함께 밝아진다
    dv = np.array([-1., 0, 0]); zc = float(dv @ cam.f); c = (W / 2 + cam.F * float(dv @ cam.rt) / zc, H / 2 - cam.F * float(dv @ cam.up) / zc) if zc > .2 else (W / 2, H * .4); I = X.speed(I, c, .015 * (1 - E(t, 5.6, 7.2)) + .05 * E(t, 6.6, 7.6)); I = cv2.warpAffine(F(I), np.float64([[1.008, 0, 2.6 * math.sin(t * 9.1) * math.sin(t * 3.7) - .004 * W], [0, 1.008, 2.4 * math.sin(t * 11.3 + 1) * math.sin(t * 4.9) - .004 * H]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); I = X.shake(I, t, TF + .25, 15, 1.)
    return finish(I, t, cam)
def finish(I, t, cam=None):
    R = np.random.RandomState(11)      # 재 · 불티: 화면 앞을 스친다
    if cam is not None:
        k = E(t, 3.5, 8.2)
        for i in range(70):
            a, b, c, s = R.rand(4); x = ((a * 1.4 + t * (.10 + .22 * s)) % 1.4 - .2) * W; y = ((b + .06 * math.sin(t * (1 + c * 2) + i)) % 1) * H * .92; r = (.8 + 2.4 * s * s) * (1 + .6 * k); hot = i % 5 == 0
            if i / 70 < .15 + .85 * k: glow(I, x, y, r * (.8 if hot else 1), (.10, .50, 1.) if hot else (.0, .0, .0), .9 if hot else 0); hot or shade2(I, x, y, r, .5)
    yy, xx = np.mgrid[0:H, 0:W].astype(F); v = 1 - .20 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .72)) - .55, 0, 1); I = I * v[..., None]; return np.clip(cover(I, t), 0, 255).astype(np.uint8)
def shade2(I, x, y, r, a):
    R = int(r * 2 + 2); x0, y0, x1, y1 = max(0, int(x) - R), max(0, int(y) - R), min(W, int(x) + R), min(H, int(y) + R)
    if x1 - x0 < 2 or y1 - y0 < 2: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); g = np.exp(-(((xx - x) + .5 * (yy - y)) ** 2 + 3 * (yy - y) ** 2) / (r * r)) * a; I[y0:y1, x0:x1] = I[y0:y1, x0:x1] * (1 - g[..., None]) + 58 * g[..., None]
_CQ = []
def COVQ():      # 기둥에서 비치는 곳이 하나도 없는 가장 큰 네모
    if not _CQ:
        a = F(sprites()['col'][..., 3] > 247); s = cv2.integral(a); best = (0,)
        for w in range(240, 700, 20):
            h = int(w * .62); d = s[h:, w:] - s[:-h, w:] - s[h:, :-w] + s[:-h, :-w] if s.shape[0] > h and s.shape[1] > w else None
            if d is None: break
            i = np.unravel_index(np.argmax(d), d.shape)
            if d[i] >= w * h * .997: best = (w, h, *i)
        w, h, y, x = best; _CQ.append(sprites()['col'][y:y + h, x:x + w]); print('덮개', best, flush=True)
    return _CQ[0]
def cover(I, t, C=None):      # 연기 속을 지나는 순간: 연기 기둥 속살이 다가오며 화면을 덮었다가 흩어진다
    if C is None and t < D.CUT: k = np.clip(1 - np.arange(H, dtype=F) / (H * .46), 0, 1)[:, None, None] * .60; g = I.mean(2, keepdims=True); I = I * (1 - k) + (g * F([1.16, 1.02, .92]) + 14) * k      # 하늘 파랑을 눌러 준다
    C = C or D.CUT; o = E(t, C - .95, C - .10) * (1 - E(t, C + .02, C + .85))
    if o <= 0: return I
    q = COVQ(); s = 0; ws = 0
    for j in range(2):
        p = ((t - C + 2) / 1.5 + j / 2) % 1; wt = 1 - abs(2 * p - 1) + .02; k = 3.4 * 570 / q.shape[1] * math.exp((p - .5) * .9); M = np.array([[k, 0, W * .5 - k * q.shape[1] / 2], [0, k, H * .52 - k * q.shape[0] / 2]]); s = s + cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT) * wt; ws += wt
    s = cv2.GaussianBlur(s / ws, (0, 0), 3); lum = s[..., :3].mean(2); n = cv2.GaussianBlur(lum, (0, 0), 30); n = (n - n.min()) / (np.ptp(n) + 1e-3); a = np.clip((o * 1.75 - n) / .6, 0, 1)[..., None]; a = a * a * (3 - 2 * a); return I * (1 - a) + (s[..., :3] * .82 + 6) * a
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0] == 'bare':      # 길만(다시 다듬을 밑그림)
        for a in A[2:]: cv2.imwrite(f'{A[1]}_{a}.png', np.clip(ground(float(a))[1], 0, 255).astype(np.uint8))
        sys.exit()
    if A[0] == 'still':
        T = list(map(float, A[1:])); sprites(); plates(); f4(0)
        with ProcessPoolExecutor(4) as e: R_ = list(e.map(frame, T))
        k = 2 if len(T) > 1 else 1; w = 1000 if k == 2 else 1920; h = w * 9 // 16; Z = np.zeros((h * -(-len(T) // k), w * k, 3), np.uint8)
        for i, r in enumerate(R_): Z[i // k * h:i // k * h + h, i % k * w:i % k * w + w] = cv2.resize(r, (w, h), interpolation=cv2.INTER_AREA)
        cv2.imwrite(SP + 'out/k.jpg', Z, [1, 93])
    else:
        a, b, o = int(A[1]), int(A[2]), A[3]; os.makedirs(o, exist_ok=True); sprites(); plates(); f4(0)
        for i in range(a, b): cv2.imwrite(f'{o}/{i:04d}.png', frame(i / FPS))
