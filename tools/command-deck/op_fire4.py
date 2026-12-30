"""15쪽 4판 불 조각: 선착대장 22쪽 화염 · 연기 계산(winfire3d, 150장 되풀이)을 벽 없이 앞에서 본 조각으로 → op4/fire4.npy (미리 곱한 색 0~255 · 덮는 정도 0~255)
  창 밖으로 나온 불길과 연기는 벽 앞을, 방 안의 불은 창 구멍으로만."""
import sys, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; sys.path.insert(0, SP + 'snap4/tools/firstin-deck/town'); sys.argv = sys.argv[:1]
import os; os.environ.setdefault('HEAVY', '1')
from winfire3d import X0, X1, Y0, Y1, Z0, Z1, WT, HX, HZ
L = sorted(glob.glob(SP + 'wf/full/f*.npz')); N, XF = 150, 24; cv2.setNumThreads(1); K = 2
def raw(i):
    q = np.load(L[i]); Y, S = q['Y'].astype(np.float32) / 255, q['S'].astype(np.float32) / 255 * 1.6; nz, ny, nx = Y.shape; h = (X1 - X0) / nx; ys = Y0 + h * (np.arange(ny) + .5); xs = X0 + h * (np.arange(nx) + .5); zs = Z0 + h * (np.arange(nz) + .5)
    hole = (np.clip((HX - np.abs(xs)) / .06, 0, 1)[None] * np.clip((HZ - zs) / .06, 0, 1)[:, None] * np.clip(zs / .06, 0, 1)[:, None]).astype(np.float32)
    fire = np.clip(Y - .03, 0, 1); s2 = np.cumsum(S[::-1], 0)[::-1] * h; lt = np.exp(-3.2 * s2); G = np.stack([cv2.GaussianBlur(fire[:, j], (0, 0), .16 / h) for j in range(ny)], 1); G = .5 * G + .25 * (np.roll(G, 3, 1) + np.roll(G, -3, 1)); G = np.maximum(G, .7 * np.concatenate([G[:4], G[:-4]]))
    c = np.zeros((nz * K, nx * K, 3), np.float32); A = np.zeros((nz * K, nx * K, 1), np.float32); up = lambda a: cv2.resize(a, (nx * K, nz * K), interpolation=cv2.INTER_CUBIC)
    for j in range(ny - 1, -1, -1):
        y = ys[j]
        if 0 < y < WT and not fire[:, j].any(): continue
        e = np.clip(up(Y[:, j]), 0, 1); sm = np.clip(up(S[:, j]), 0, None); k_ = np.clip((e - .04) / .5, 0, 1) ** 1.25; hot = np.clip((e - .22) / .5, 0, 1); em = np.dstack([.02 + .06 * hot, .20 + .34 * hot, 1.0 + .15 * hot]) * (k_ * h * 17)[..., None]
        o = 1 - np.exp(-(sm * 9 + e * 1.4) * h); L_ = up(lt[:, j]); gl = np.clip(up(G[:, j]) * 2.2, 0, 1.2); sc = np.float32((.019, .015, .016)) + L_[..., None] * np.float32((.095, .080, .084)) * (.25 if y > 0 else 1) + gl[..., None] * np.float32((.008, .060, .26)); p = sc * o[..., None] + em; o = o[..., None]
        if y > 0: m = up(hole)[..., None]; p = p * m; o = o * m
        c = c * (1 - o) + p; A = A * (1 - o) + o
    return c, A
def fin(c, A):
    c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); al = np.clip(np.maximum(A, c.max(2, keepdims=True) * .9), 0, 1); s = np.clip(c / np.maximum(al, 1e-3), 0, 1) ** (1 / 2.2) * al; h, w = al.shape[:2]; X = np.minimum(np.arange(w), w - 1 - np.arange(w)) / w; Z = (h - np.arange(h)) / h; f = np.clip(X / .10, 0, 1)[None] * np.clip(Z / .22, 0, 1)[:, None]; f = (f * f * (3 - 2 * f))[..., None]      # 위 · 옆은 서서히 사라짐
    return (np.dstack([s, al]) * f * 255).astype(np.uint8)[::-1]
def one(k):
    c, A = raw(k + XF)
    if k >= N - XF: u = (k - N + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); d, B = raw(k + XF - N); c = c * (1 - u) + d * u; A = A * (1 - u) + B * u
    return fin(c, A)
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as e: R = np.stack(list(e.map(one, range(N), chunksize=3)))
    print(R.shape, (X0, X1, Z0, Z1, HX, HZ)); np.save(SP + 'op4/fire4.npy', R)
