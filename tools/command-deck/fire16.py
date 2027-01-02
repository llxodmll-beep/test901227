# -*- coding: utf-8 -*-
"""16쪽 전경의 공장 안 불길(2027-01-02 사용자 「창고는 고정하고 화염만 움직이게」): 그림을 미는 대신 기체 흐름을 계산한 불을 따로 얹는다.
  a = 작업자 앞 바닥 불띠(높낮이가 다른 무더기) · b = 오른쪽 선반 칸칸의 불 · c = 두 창에서 처마를 넘는 불
  python fire16.py <a|b|c> [시험 걸음 수]  → s16/sim/<이름>_%03d.npy (H, W, 4: 미리 곱한 색 + 덮는 정도, 아래 줄이 0). 8초(192장) 이음매 없음. 보기용 계산이며 화재 예측이 아니다"""
import sys, os, math, time, numpy as np, cv2
from numba import njit, prange, set_num_threads
from scipy.fft import dctn, idctn
from scipy.ndimage import gaussian_filter
os.chdir('/tmp/claude-0/s/181949613437/scratchpad/'); F = np.float32; K = sys.argv[1]; TEST = int(sys.argv[2]) if len(sys.argv) > 2 else 0; set_num_threads(2); DX, DT, WARM, LOOP, XF = .04, 1 / 24., 44, 192, 30
SZ = dict(a=(8.2, 1.2, 3.6), b=(4.4, 1.4, 4.6), c=(4.6, 1.2, 5.2))[K]; N = tuple(int(round(q / DX)) for q in SZ); rs = np.random.RandomState(dict(a=1, b=2, c=3)[K])
@njit(parallel=True, fastmath=True, cache=True)
def adv(q, u, v, w, k, out):
    nx, ny, nz = q.shape
    for i in prange(nx):
        for j in range(ny):
            for l in range(nz):
                x = min(max(i - k * u[i, j, l], 0.), nx - 1.001); y = min(max(j - k * v[i, j, l], 0.), ny - 1.001); z = min(max(l - k * w[i, j, l], 0.), nz - 1.001); a, b, c = int(x), int(y), int(z); fx, fy, fz = x - a, y - b, z - c
                out[i, j, l] = ((q[a, b, c] * (1 - fx) + q[a + 1, b, c] * fx) * (1 - fy) + (q[a, b + 1, c] * (1 - fx) + q[a + 1, b + 1, c] * fx) * fy) * (1 - fz) + ((q[a, b, c + 1] * (1 - fx) + q[a + 1, b, c + 1] * fx) * (1 - fy) + (q[a, b + 1, c + 1] * (1 - fx) + q[a + 1, b + 1, c + 1] * fx) * fy) * fz
@njit(parallel=True, fastmath=True, cache=True)
def lim(q, r, u, v, w, k, out):
    nx, ny, nz = q.shape
    for i in prange(nx):
        for j in range(ny):
            for l in range(nz):
                a = int(min(max(i - k * u[i, j, l], 0.), nx - 1.001)); b = int(min(max(j - k * v[i, j, l], 0.), ny - 1.001)); c = int(min(max(l - k * w[i, j, l], 0.), nz - 1.001)); lo = 1e9; hi = -1e9
                for d in range(8): t = q[a + (d & 1), b + (d >> 1 & 1), c + (d >> 2)]; lo = min(lo, t); hi = max(hi, t)
                out[i, j, l] = min(max(r[i, j, l], lo), hi)
def advect(q, U, k):
    a, b, c = (np.empty_like(q) for _ in range(3)); adv(q, *U, k, a); adv(a, *U, -k, b); lim(q, a + .5 * (q - b), *U, k, c); return c
grad = lambda p: [np.gradient(p, axis=i).astype(F) for i in range(3)]
ks = np.meshgrid(*[2 - 2 * np.cos(np.pi * (np.arange(n) + .5) / n) for n in N], indexing='ij'); LAP = -sum(ks).astype(F)
def project(U): d = sum(np.gradient(q, axis=i) for i, q in enumerate(U)).astype(F); p = idctn(dctn(d, type=4, workers=2) / LAP, type=4, workers=2).astype(F); return [q - h for q, h in zip(U, grad(p))]
X, Y, Z = [q.astype(F) for q in np.meshgrid(*[(np.arange(n) + .5) * DX for n in N], indexing='ij')]; YC = SZ[1] / 2
# 불씨: (x, z, 가로 반지름, 세기, 두께, 흔들리는 빠르기)
if K == 'a': S = [(x + rs.uniform(-.12, .12), .45, rs.uniform(.16, .42), f, .10, rs.uniform(1.2, 3.1)) for x, f in zip(np.linspace(.35, 7.8, 15), (.35, .75, .25, .85, .45, .2, .5, .25, .7, .35, .9, .6, .8, 1.0, .95))]
if K == 'b': S = [(x, z, r, f, .10, rs.uniform(1.3, 3.2)) for x, z, r, f in ((.7, .5, .3, .7), (1.5, .45, .45, 1.0), (2.5, .4, .5, 1.2), (3.5, .4, .45, 1.1), (1.1, 1.35, .22, .5), (2.1, 1.45, .32, .8), (3.1, 1.55, .36, .9), (1.9, 2.35, .2, .45), (2.8, 2.5, .3, .7), (3.6, 2.6, .25, .6))]
if K == 'c': S = [(x, .45, .33, f, .22, rs.uniform(1.5, 3.3)) for x, f in ((.75, .8), (1.25, 1.0), (2.45, .9), (2.95, 1.1))]
U = [np.zeros(N, F) for _ in range(3)]; T, D, B = (np.zeros(N, F) for _ in range(3)); UP = F({'a': .8, 'b': 1.3, 'c': 1.5}[K]); WX = {'a': .25, 'b': .2, 'c': .55}[K]; ed = np.clip(np.minimum(np.minimum(X, SZ[0] - X) / .25, (SZ[2] - Z) / .5), 0, 1); R = {}; t0 = time.time(); NT = TEST or WARM + LOOP + XF
def render(B, T, D):
    nx, ny, nz = N; c = np.zeros((nz, nx, 3), F); al = np.zeros((nz, nx, 1), F)
    for j in range(ny - 1, -1, -1):
        e = B[:, j].T; t = T[:, j].T; d = D[:, j].T; k = np.clip((e - .03) / .45, 0, 1) ** 1.3; h = np.clip((e - .30) / .9, 0, 1) * np.clip(t / 1.1, .4, 1); em = np.dstack([.012 + .13 * h * h, .15 + .50 * h, 1.0 + .25 * h]) * (k * DX * 5.2)[..., None]; a = (1 - np.exp(-(d * 5.0 + e * 3.0) * DX))[..., None]; c = c * (1 - a) + em + a * F((.020, .018, .020)); al = 1 - (1 - al) * (1 - a)
    return np.dstack([c, al]).astype(F)
for n in range(1, NT + 1):
    t = n * DT; s = np.zeros(N, F)
    for i, (x, z, r, f, th, w) in enumerate(S):
        p = .78 + .34 * math.sin(t * w + i * 2.1) + .30 * math.sin(t * w * 2.37 + i * 1.3) + .18 * math.sin(t * w * 4.1 + i); p = max(.2, p); q = (X - x - .10 * math.sin(t * 2.1 * w + i)) ** 2 / (r * r) + (Y - YC - .22 * math.sin(i * 2.4)) ** 2 / .07 + (Z - z) ** 2 / (th * th); s += f * p * np.exp(-q)
    s *= np.clip(.75 + .6 * np.sin(X * 9.1 + 2.2 * np.sin(Y * 7 + t * 5.3) + t * 6.7) * np.sin(Y * 8.3 + 1.6 * np.sin(X * 6.1 - t * 4.9) - t * 5.1), .05, 1.4); s = s.astype(F)
    B = np.minimum(B + s * DT * (17 if K == 'a' else 19), 1.7); T = np.maximum(T, s * 1.5); b = np.minimum(B, DT * ((1.25 if K == 'a' else .95) + .3 * np.minimum(T, 2))); B = B - b; T = (T + b * 1.2) * math.exp(-DT * 2.6); D = D * math.exp(-DT * 1.4) + b * .07
    U[2] = U[2] + DT * (T * (2.2 if K == 'a' else 2.9)); U[0] = U[0] + DT * .7 * (WX * (1 + .5 * math.sin(t * .9)) - U[0]); g = [grad(q) for q in U]; w = [g[2][1] - g[1][2], g[0][2] - g[2][0], g[1][0] - g[0][1]]; m = np.sqrt(sum(q * q for q in w)); G = grad(m); L = np.sqrt(sum(q * q for q in G)) + 1e-5; G = [q / L for q in G]; e = DT * 3.6 * np.clip(B + T, 0, 1)
    U = [U[0] + e * (G[1] * w[2] - G[2] * w[1]), U[1] + e * (G[2] * w[0] - G[0] * w[2]), U[2] + e * (G[0] * w[1] - G[1] * w[0])]; U = [np.clip(q, -5.5, 5.5).astype(F) for q in project([q.astype(F) for q in U])]; U[2][:, :, 0] = np.maximum(U[2][:, :, 0], 0); k = DT / DX; V = U; U = [advect(q, V, k) for q in V]; U = [q * math.exp(-DT * .55) for q in U]; V = [V[0], V[1], V[2] + UP]; T, D, B = (np.maximum(advect(q.astype(F), V, k), 0) * ed for q in (T, D, B))      # UP: 더운 공기가 위로 빠지는 몫(상자에 차서 불이 눌리지 않게); B = B * .86 + .14 * gaussian_filter(B, .9, mode='nearest'); T = T * .88 + .12 * gaussian_filter(T, .9, mode='nearest'); T, D, B = (q.astype(F) for q in (T, D, B))
    if n > WARM or TEST: R[n] = render(B, T, D)
    if n % 20 == 0: print(K, n, round(time.time() - t0, 1), 'B %.2f T %.2f v %.1f' % (B.max(), T.max(), max(np.abs(q).max() for q in U)), flush=True)
def show(q, W=900): c = np.clip(1 - np.exp(-q[::-1, :, :3] * 1.9), 0, 1) ** (1 / 2.0) * 255; return cv2.resize(c, (W, int(W * q.shape[0] / q.shape[1])), interpolation=cv2.INTER_CUBIC).clip(0, 255).astype(np.uint8)
if TEST: L = [R[int(NT * k)] for k in (.4, .6, .8, 1)]; r = [show(q) for q in L]; cv2.imwrite(f's16/t_{K}.jpg', np.vstack([np.hstack(r[:2]), np.hstack(r[2:])]), [1, 92])
else:
    os.makedirs('s16/sim', exist_ok=True)
    for i in range(LOOP):
        q = R[WARM + XF + i + 1]
        if i >= LOOP - XF: u = (i - LOOP + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); q = q * (1 - u) + R[WARM + 1 + i - LOOP + XF] * u
        np.save(f's16/sim/{K}_{i:03d}.npy', q.astype(np.float16))
