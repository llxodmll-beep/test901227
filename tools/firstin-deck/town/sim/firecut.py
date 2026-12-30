"""계산한 불 · 연기(firesim.py)를 투명한 움직이는 조각으로(2026-12-30). 색 · 연기 음영은 22쪽 불(winfire_comp.py)과 같은 식.
쓰는 법: python3 firecut.py <win|front|room|mini|ev> <계산 폴더> <나올 폴더> [장 …]   → <이름>/000.png …(120장 = 4초 이음매 없음 → 둘에 하나씩 60장)
 win = 큰 그림의 3층 창(긴 연기를 오른쪽으로 눕히고, 바로 위 4층 구조대상자 창은 비켜 간다) · front = 표지의 정면 창 · room = 단면 거실 · mini = 작은 불꽃 · ev = 전기차 밑 불과 연기"""
import sys, os, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
from firesim import BOX, HX, HZ, WT
F = np.float32; LOOP, XF, SS = 120, 24, 2; cv2.setNumThreads(1); c_ = lambda a: np.clip(a, 0, 1)
# 바탕 그림 px: 창 안쪽 네 모서리(왼위 · 오위 · 오아래 · 왼아래), 도화지(x0, y0, x1, y1), 앞으로 나온 1m 가 옮겨 보이는 px, 눕히기
SC = dict(win=dict(k='win', q=[(1186, 418), (1300, 405), (1300, 480), (1186, 490)], b=(1090, -170, 1770, 510), dep=(-13, 16), lean=.60, up=1.62, S=13, e=15, w=680),
          big=dict(k='win', q=[(1186, 418), (1300, 405), (1300, 480), (1186, 490)], b=(1090, -170, 1770, 510), dep=(-13, 16), lean=.60, up=1.62, S=13, e=11, w=680),      # 위층으로 번지는 큰 불(firesim BIG=1)
          front=dict(k='win', q=[(1191, 283), (1306, 284), (1306, 381), (1191, 379)], b=(1080, -330, 1780, 400), dep=(0, 14), lean=.60, up=1.62, S=13, e=15, w=680),
          room=dict(k='room', q=None, b=(776, 370, 1256, 645), S=13, e=10.5, w=560), full=dict(k='room', q=None, b=(776, 370, 1316, 645), S=11, e=8, w=1080), mini=dict(k='room', q=None, b=(0, 0, 420, 420), S=2, e=11, w=300), evf=dict(k='ev', q=None, b=(0, 0, 640, 560), S=2.4, e=26, w=560), evb=dict(k='ev', q=None, b=(0, 0, 640, 560), S=13, e=0, w=560))
def layers(K, C, i):
    q = np.load(L_[i]); X0, X1, Y0, Y1, Z0, Z1 = BOX[C['k']]; Y, D = q['Y'].astype(F) / 255, q['S'].astype(F) / 255 * 1.6; nz, ny, nx = Y.shape; h = (X1 - X0) / nx; xs, ys, zs = X0 + h * (np.arange(nx) + .5), Y0 + h * (np.arange(ny) + .5), Z0 + h * (np.arange(nz) + .5); t = 2 * np.pi * i / LOOP; ZZ, XX = np.meshgrid(zs, xs, indexing='ij')
    if C['k'] == 'win':
        ed = c_(np.minimum(XX - X0, X1 - XX) / .7); wob = .5 + .3 * np.sin(XX * 2.1 + t) + .3 * np.sin(XX * 4.3 - 2 * t + 1); top = c_((8.6 + .7 * wob - ZZ) / 3.6) ** 1.6
        lim = -1.6 + 1.55 * c_((ZZ - 1.66) / .75) - .75 * c_((ZZ - 3.8) / 1.6) + .14 * np.sin(ZZ * 5 - 3 * t) + .10 * np.sin(ZZ * 9.7 - 5 * t + 2); vic = c_((XX - lim) / .75) ** 1.2      # 4층 구조대상자 창은 연기가 비켜 간다
        m = (ed * top)[:, None] * np.where((ys < .02)[None, :, None], vic[:, None], 1).astype(F); Y, D = Y * np.where((ys < .02)[None, :, None], vic[:, None], 1).astype(F), D * m
    if K in ('room', 'mini'): Y = Y * (1 - .55 * np.exp(-(ZZ / .30) ** 2) * (.75 + .25 * np.sin(XX * 6 + 3 * t)))[:, None]
    if K == 'room': D = D * (c_((X1 - .1 - XX) / 1.3) * c_((ZZ - .35 - .10 * np.sin(XX * 2.3 + t) - .07 * np.sin(XX * 5 - 2 * t)) / 1.25) ** 1.3)[:, None] * 1.5; Y = Y * c_(ZZ / .10 + .15)[:, None]
    if K == 'full': g = c_((3.38 - XX) / .45)[:, None]; Y = Y * g * c_(ZZ / .10 + .1)[:, None]; D = D * g * (c_((ZZ - .3) / 1.2))[:, None]; Y = np.clip((Y - .13) / .76, 0, 1) ** 1.2      # 방 전체 연소
    if K == 'mini': g = (c_(1 - (abs(XX + .55) / 1.05) ** 4) * c_((2.35 - ZZ) / .9))[:, None]; g = g * c_((ZZ - .02 - .34 * (abs(XX + .55) / 1.0) ** 2.2) / .60)[:, None]; Y, D = Y * g, D * g * c_((ZZ - .5) / 1.)[:, None]
    if C['k'] == 'ev': g = (c_(np.minimum(XX - X0, X1 - XX) / .8) * c_((5.3 - ZZ + .25 * np.sin(XX * 3 + t)) / 2.4))[:, None]; D = D * g; Y = Y * c_(ZZ / .10 + .15)[:, None] * (1 - .35 * np.exp(-(ZZ / .3) ** 2))[:, None]
    q2 = D.copy()
    for a in range(nz - 2, -1, -1): u = np.roll(q2[a + 1], 1, 1); q2[a] += .95 * (.5 * u + .5 * np.roll(u, 1, 0))
    lt = np.exp(-8.5 * (q2 - D) * h) * .88 + .12; B_ = cv2.GaussianBlur(np.minimum(D, 1.2).transpose(0, 2, 1), (0, 0), max(.07 / h, .8)).transpose(0, 2, 1); gz, gy, gx = np.gradient(B_); nn = np.sqrt(gz ** 2 + gy ** 2 + gx ** 2) + .012; lam = c_(.42 - (.62 * gz - .52 * gx - .58 * gy) / nn * .62); lt = .30 * lt + 1.0 * lam ** 1.6 * (.35 + .65 * lt ** .35)      # 덩어리의 왼쪽 위 · 앞면이 밝고 뒤 · 아래가 어둡다
    fire = np.clip(Y - .03, 0, 1); G = np.stack([cv2.GaussianBlur(fire[:, j], (0, 0), .16 / h) for j in range(ny)], 1); G = np.maximum(G, .7 * np.concatenate([G[:4], G[:-4]])); o = []
    for j in range(ny - 1, -1, -1):
        e = Y[:, j]; y = ys[j]; ins = C['k'] == 'win' and y > 0; k = np.clip((e - .04) / .5, 0, 1) ** 1.25; hot = np.clip((e - .22) / .5, 0, 1); em = np.dstack([.02 + .06 * hot, .20 + .34 * hot, 1. + .15 * hot]) * (k * h * C['e'])[..., None]
        a = 1 - np.exp(-(D[:, j] * C['S'] + e * 2.2) * h); gl = np.clip(G[:, j] * 2.2, 0, 1.2); sc = F((.014, .011, .012)) + lt[:, j][..., None] * F((.086, .074, .077)) * (.10 if ins else 1.35 if K == 'evb' else 1) + gl[..., None] * F((.006, .05, .22)); o.append((y, np.dstack([sc * a[..., None] + em, a]).astype(F)))
    r = []; G_ = C.get('grp', 3)      # 비스듬히 내려다보는 장면은 켜를 잘게(1) — 빗금이 생기지 않게
    for n in range(0, len(o), G_):
        g = np.zeros_like(o[0][1]); y = np.mean([q[0] for q in o[n:n + G_]])
        for _, p in o[n:n + G_]: g = g * (1 - p[..., 3:]) + p
        r.append((y, g))
    return r, h
def draw(K, C, i):
    b = C['b']; s = SS * C['w'] / (b[2] - b[0]); W, H = round((b[2] - b[0]) * s), round((b[3] - b[1]) * s); L, h = layers(K, C, i); X0, X1, Y0, Y1, Z0, Z1 = BOX[C['k']]; c = np.zeros((H, W, 4), F); nz, nx = L[0][1].shape[:2]
    if C['q']:
        M = cv2.getPerspectiveTransform(F([(-HX, HZ), (HX, HZ), (HX, 0), (-HX, 0)]), F(C['q'])); v, u = np.mgrid[0:H, 0:W].astype(F); px, py = (u + .5) / s + b[0], (v + .5) / s + b[1]; MI = np.linalg.inv(M); hole = np.zeros((H, W), np.uint8); cv2.fillPoly(hole, [np.int32((F(C['q']) - F(b[:2])) * s * 16)], 255, cv2.LINE_AA, 4); hole = hole.astype(F)[..., None] / 255
    for y, g in L:
        if C['q']:
            qx, qy = px + y * C['dep'][0] * (y < 0), py + y * C['dep'][1] * (y < 0); d = MI[2, 0] * qx + MI[2, 1] * qy + MI[2, 2]; x, z = (MI[0, 0] * qx + MI[0, 1] * qy + MI[0, 2]) / d, (MI[1, 0] * qx + MI[1, 1] * qy + MI[1, 2]) / d
            if y < 0: z = np.where(z > 2.2, 2.2 + (z - 2.2) / C['up'], z); q = np.clip(z - 1.55, 0, None); x = x - C['lean'] * q ** 1.06; wd = 1 + .24 * np.clip(q - 1.9, 0, None); ax = -.05 * q; x = ax + (x - ax) / wd      # 위로 갈수록 넓게 퍼진다
            r = cv2.remap(g, ((x - X0) / h - .5).astype(F), ((z - Z0) / h - .5).astype(F), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
            if y >= 0: r = r * hole
        else:
            if K in ('room', 'full'): qx = 88. if K == 'full' else 78.5; A = F([[h * qx, 0, 781], [h * -4.5 * (1.27 if K == 'full' else 1), -h * 90, 635 - 22 * y]])      # 뒤로 갈수록 위로
            if K == 'mini': A = F([[h * 175, 0, (2.6 - .55 + .0) * 0 - (-.55 - X0) * 175 + 210], [0, -h * 170, 412 - 6 * y]])
            if C['k'] == 'ev': A = F([[h * 100, 0, 0], [0, -h * 100, 556 + 14 * y]])
            A = A.copy(); A[:, 2] = (A[:, 2] - F(b[:2])) * s; A[:, :2] *= s; r = cv2.warpAffine(g, A, (W, H), flags=cv2.INTER_CUBIC)
        r = np.maximum(r, 0); c = c * (1 - np.minimum(r[..., 3:], 1)) + r
    if K == 'full': L = cv2.GaussianBlur(c[..., :3], (0, 0), 45 * s); k_ = c_((1307 - (np.arange(W) + .5) / s - b[0]) / 14)[None, :, None] * .80; c = np.dstack([F([.006, .007, .010]) * k_ + L * .10 * k_, np.full((H, W, 1), 1., F) * k_]) * (1 - np.minimum(c[..., 3:], 1)) + c      # 그을린 방
    if K in ('room', 'full'): v, u = np.mgrid[0:H, 0:W].astype(F); px, py = (u + .5) / s + b[0], (v + .5) / s + b[1]; c = c * (c_((py - (411 - .061 * (px - 787))) / 1.5) * c_((px - 782) / 1.5) * c_((((634 - .072 * (px - 787)) if K == 'full' else 637 - .057 * (px - 787)) - py) / 1.5))[..., None].astype(F)      # 천장 · 왼쪽 벽 · 바닥 앞선 안쪽만
    return c
def out(q, C):
    c, a = q[..., :3], q[..., 3:]; c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); g = c.mean(2, keepdims=True); c = np.clip(g + (c - g) * 1.12, 0, None); a = np.clip(np.maximum(a, np.clip(c.max(2, keepdims=True) * 1.5, 0, 1)), 0, 1); c = np.clip(c / np.maximum(a, 1e-3), 0, 1) ** (1 / 2.2) * a
    q = cv2.resize(np.dstack([c, a]).astype(F), None, fx=1 / SS, fy=1 / SS, interpolation=cv2.INTER_AREA); a = q[..., 3:]; return (np.dstack([q[..., :3] / np.maximum(a, 1e-3), a]).clip(0, 1) * 255).round().astype(np.uint8)
def one(i):
    n = i + XF; c = draw(K, C, n)
    if i >= LOOP - XF: u = (i - LOOP + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); c = c * (1 - u) + draw(K, C, n - LOOP) * u
    cv2.imwrite('%s/%03d.png' % (O, i), out(c, C))
if __name__ == '__main__':
    K, D_, O = sys.argv[1:4]; C = SC[K]; L_ = sorted(glob.glob(D_ + '/f*.npz')); O += '/' + K; os.makedirs(O, exist_ok=True); N = [int(v) for v in sys.argv[4:]] or range(0, LOOP, 2)
    with ProcessPoolExecutor(int(os.environ.get('P', 3))) as e: list(e.map(one, N))
