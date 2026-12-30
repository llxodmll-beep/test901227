"""15쪽 창불 2판(2026-12-30 사용자 「선착대장 22페이지 화염과 연기를 응용」): 선착대장 불 난 창의 기체 흐름 계산(town/winfire3d.py, 174장)을 공장 창 다섯 칸에 원근을 맞춰 입힌다.
  python op_simfire.py [장 …]  → op/sim/<장>.npz(불 · 연기, 미리 곱한 색 + 덮는 정도). 150장(6초) 이음매 없음"""
import os, sys, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
S = os.environ.get('OPS', '/tmp/claude-0/s/181949613437/scratchpad/op/'); SRC = os.environ.get('WF', S + '../wf/full'); F = np.float32; cv2.setNumThreads(1)
X0, X1, Y0, Y1, Z0, Z1 = -2.7, 3.0, -1.6, 1.5, -.45, 5.0; WT, HX, HZ = .24, 1.22, 1.68; LOOP, XF = 150, 24
L = sorted(glob.glob(SRC + '/f*.npz')); BX = (330, 0, 860, 330)      # 그림 속 자리(x0, y0, x1, y1), 1664×936 기준
WIN = [[(428, 230), (481, 236), (481, 281), (428, 278)], [(492, 238), (531, 242), (531, 285), (492, 282)], [(538, 244), (571, 249), (571, 287), (538, 285)], [(577, 250), (605, 254), (605, 289), (577, 287)], [(611, 256), (636, 259), (636, 291), (611, 290)]]
PH = [0, 61, 28, 97, 45]; FL = [0, 1, 0, 1, 0]; SS = 2; BW, BH = (BX[2] - BX[0]) * SS, (BX[3] - BX[1]) * SS
RAW = bool(os.environ.get('PUFF'))
def vol(i):
    q = np.load(L[i]); Y, D = q['Y'].astype(F) / 255, q['S'].astype(F) / 255 * 1.6; nz, ny, nx = Y.shape; h = (X1 - X0) / nx
    xs = X0 + h * (np.arange(nx) + .5); zs = Z0 + h * (np.arange(nz) + .5); ed = np.clip(np.minimum(xs - X0, X1 - xs) / .9, 0, 1)[None, None] * np.clip((Z1 - zs) / 1.5, 0, 1)[:, None, None]; wob = .5 + .5 * np.sin(xs * 3.1 + i * 2 * np.pi / 75) * np.sin(xs * 1.7 + 1.3); top = np.clip((3.9 + .9 * wob[None] - zs[:, None]) / 2.0, 0, 1)[:, None] ** 2.6; Y, D = Y * ed, D * (ed * top if not RAW else 1)
    q2 = D.copy()
    for a in range(nz - 2, -1, -1): u = np.roll(q2[a + 1], 1, 1); q2[a] += .95 * (.5 * u + .5 * np.roll(u, 1, 0))
    lt = np.exp(-8.5 * (q2 - D) * h) * .88 + .12; fire = np.clip(Y - .03, 0, 1); G = np.stack([cv2.GaussianBlur(fire[:, j], (0, 0), .16 / h) for j in range(ny)], 1); G = np.maximum(G, .7 * np.concatenate([G[:4], G[:-4]]))
    return Y, D, lt, G, h
def layers(i, inside):
    """깊이 순서대로 겹쳐 한 장으로(앞면에서 본 모습). 되돌림: 미리 곱한 색 · 덮는 정도, 칸마다 y 로 밀어 겹친다"""
    Y, D, lt, G, h = vol(i); nz, ny, nx = Y.shape; ys = Y0 + h * (np.arange(ny) + .5); o = []
    for j in range(ny - 1, -1, -1):
        y = ys[j]
        if (y > 0) != inside: continue
        e = Y[:, j]; k = np.clip((e - .04) / .5, 0, 1) ** 1.25; hot = np.clip((e - .22) / .5, 0, 1); em = np.dstack([.02 + .06 * hot, .20 + .34 * hot, 1. + .15 * hot]) * (k * h * 24)[..., None]
        a = 1 - np.exp(-(D[:, j] * 15 + e * 2.2) * h); gl = np.clip(G[:, j] * 2.2, 0, 1.2); sc = F((.017, .014, .015)) + lt[:, j][..., None] * F((.062, .054, .056)) * (.07 if inside else 1) + gl[..., None] * F((.006, .05, .22)); o.append((y, np.dstack([sc * a[..., None] + em, a]).astype(F)))
    # 네 겹씩 묶어 겹친 뒤 자리에 놓는다
    out = []
    for n in range(0, len(o), 4):
        g = np.zeros_like(o[0][1]); y = np.mean([q[0] for q in o[n:n + 4]])
        for _, p in o[n:n + 4]: g = g * (1 - p[..., 3:]) + p
        out.append((y, g))
    return out
def place(c, w, L_, flip, clip=None):
    p = (F(WIN[w]) - F(BX[:2])) * SS; ppm = (p[3] - p[0])[1] / HZ; src = F([(0, HZ), (1, HZ), (1, 0), (0, 0)]); src[:, 0] = [-HX, HX, HX, -HX]; M0 = cv2.getPerspectiveTransform(src, p)
    for y, g in L_:
        nz, nx = g.shape[:2]; h = (X1 - X0) / nx; A = np.float64([[h * (-1 if flip else 1), 0, (X0 if not flip else -X0) + (h / 2 if not flip else -h / 2)], [0, h, Z0 + h / 2], [0, 0, 1]])
        T = np.float64([[1, 0, -y * ppm * .62], [0, 1, -y * ppm * .20], [0, 0, 1]]); r = cv2.warpPerspective(g, T @ M0 @ A, (BW, BH), flags=cv2.INTER_LINEAR)
        if clip is not None: r = r * clip[..., None]
        c = c * (1 - r[..., 3:]) + r
    return c
def one(i):
    I, O = np.zeros((BH, BW, 4), F), np.zeros((BH, BW, 4), F)
    for w in range(4, -1, -1):      # 먼 창부터
        k = (i + PH[w]) % LOOP; fr = [(k + XF, 1.)]
        if k >= LOOP - XF: u = (k - LOOP + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); fr = [(k + XF, 1 - u), (k + XF - LOOP, u)]
        m = np.zeros((BH, BW), np.uint8); cv2.fillPoly(m, [np.int32((F(WIN[w]) - F(BX[:2])) * SS * 8)], 255, cv2.LINE_AA, 3); m = m.astype(F) / 255; a, b = 0, 0
        for n, wt in fr: a = a + place(np.zeros_like(I), w, layers(n, True), FL[w], m) * wt; b = b + place(np.zeros_like(O), w, layers(n, False), FL[w]) * wt
        I = I * (1 - a[..., 3:]) + a; O = O * (1 - b[..., 3:]) + b
    def fin(q):
        c = q[..., :3]; al = q[..., 3:]; c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); lum = c.max(2, keepdims=True); al = np.maximum(al, np.clip(lum * 1.3, 0, 1)); c = (np.clip(c / np.maximum(al, 1e-3), 0, 1) ** (1 / 2.2)) * al; q = np.dstack([c, al[..., 0]]) * 255; return cv2.resize(q, (BW // SS, BH // SS), interpolation=cv2.INTER_AREA).clip(0, 255).astype(np.uint8)
    os.makedirs(S + 'sim', exist_ok=True); np.savez_compressed(S + f'sim/{i:03d}.npz', i=fin(I), o=fin(O))
def puff(i):      # 큰 연기 기둥에 얹을 피어오르는 덩어리(불 없이 연기만, 가장자리는 옅게)
    k = i % LOOP; fr = [(k + XF, 1.)]
    if k >= LOOP - XF: u = (k - LOOP + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); fr = [(k + XF, 1 - u), (k + XF - LOOP, u)]
    s = 0
    for n, wt in fr:
        Y, D, lt, G, h = vol(n); nz, ny, nx = D.shape; g = np.zeros((nz, nx, 4), F)
        for j in range(ny - 1, -1, -1):
            a = 1 - np.exp(-D[:, j] * 13 * h); q = np.dstack([(F((.018, .015, .016)) + lt[:, j][..., None] * F((.105, .092, .094))) * a[..., None], a]).astype(F); g = g * (1 - a[..., None]) + q
        s = s + g * wt
    z, x = np.mgrid[0:1:s.shape[0] * 1j, 0:1:s.shape[1] * 1j]; n_ = np.sin(x * 9 + z * 5 + i * 2 * np.pi / 150) * .5 + np.sin(x * 17 - z * 11 - i * 4 * np.pi / 150) * .3; r = np.hypot((x - .5) / .47, (z - .60) / .42) + n_ * .13; e = np.clip((1.02 - r) / .42, 0, 1); s = s * (e * e * (3 - 2 * e))[..., None].astype(F); s = cv2.resize(s, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC).clip(0, 1); al = s[..., 3:]; c = np.clip(s[..., :3] / np.maximum(al, 1e-3), 0, 1) ** (1 / 2.2) * al
    np.savez_compressed(S + f'sim/p{i:03d}.npz', p=(np.dstack([c, al[..., 0]])[::-1] * 255).clip(0, 255).astype(np.uint8))
if __name__ == '__main__':
    N = [int(v) for v in sys.argv[1:]] or range(LOOP)
    with ProcessPoolExecutor(4) as e: list(e.map(puff if os.environ.get('PUFF') else one, N))
