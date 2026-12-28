"""22쪽 「재난유형 · 위험요인」 칸의 불 난 창(2026-12-28 사용자 요청 「화재가 발생한 창문과 위쪽 좀 더 자연스럽게」) — ① 불 · 연기 계산.
벽에 뚫린 창(가로 2.5 · 세로 1.7m) 안에서 불을 피우면 불길과 연기가 창 윗변으로 말려 나와 벽을 타고 오른다. 벽 · 천장 · 처마를 막힌 칸으로 둔 3차원 유체 계산(numba).
쓰는 법: python3 winfire3d.py <나올 폴더> <칸 크기 m> <예열 장> <장 수>   → f0000.npz …(Y 불꽃 · S 연기, uint8, z·y·x). ② = winfire_wall.py(벽) ③ = winfire_comp.py(합성)"""
import sys, os, time, numpy as np
from numba import njit, prange
X0, X1, Y0, Y1, Z0, Z1 = -2.7, 3.0, -1.6, 1.5, -.45, 5.0; WT = .24; HX, HZ = 1.22, 1.68      # 바깥 = y 음수, 벽 두께 WT, 창 = |x|<HX · 0<z<HZ
def solid_mask(h):
    n = [int(round((b - a) / h)) for a, b in ((Z0, Z1), (Y0, Y1), (X0, X1))]; z, y, x = np.meshgrid(*[a + h * (np.arange(k) + .5) for a, k in zip((Z0, Y0, X0), n)], indexing='ij')
    wall = (y > 0) & (y < WT) & ~((abs(x) < HX) & (z > 0) & (z < HZ)); room = (y >= WT) & ((z > HZ + .22) | (z < -.35) | (abs(x) > HX + .75) | (y > 1.42)); eave = (y > -.13) & (y <= 0) & (z > 3.0) & (z < 3.13)
    return (wall | room | eave), z, y, x
@njit(fastmath=True)
def samp(a, z, y, x):
    nz, ny, nx = a.shape; z = min(max(z, 0.), nz - 1.001); y = min(max(y, 0.), ny - 1.001); x = min(max(x, 0.), nx - 1.001); k, j, i = int(z), int(y), int(x); c, b, d = z - k, y - j, x - i
    p = a[k, j, i] * (1 - d) + a[k, j, i + 1] * d; q = a[k, j + 1, i] * (1 - d) + a[k, j + 1, i + 1] * d; r = a[k + 1, j, i] * (1 - d) + a[k + 1, j, i + 1] * d; s = a[k + 1, j + 1, i] * (1 - d) + a[k + 1, j + 1, i + 1] * d
    return (p * (1 - b) + q * b) * (1 - c) + (r * (1 - b) + s * b) * c
@njit(parallel=True, fastmath=True)
def adv(a, w, v, u, g, oz, oy, ox):      # 반 라그랑주(중간점). a 의 표본 자리 = 칸 가운데 + (oz, oy, ox)
    o = np.empty_like(a)
    for k in prange(a.shape[0]):
        for j in range(a.shape[1]):
            for i in range(a.shape[2]):
                z, y, x = k + oz, j + oy, i + ox; W = samp(w, z + .5, y, x); V = samp(v, z, y + .5, x); U = samp(u, z, y, x + .5); z1, y1, x1 = z - .5 * g * W, y - .5 * g * V, x - .5 * g * U
                W = samp(w, z1 + .5, y1, x1); V = samp(v, z1, y1 + .5, x1); U = samp(u, z1, y1, x1 + .5); o[k, j, i] = samp(a, z - g * W - oz, y - g * V - oy, x - g * U - ox)
    return o
@njit(parallel=True, fastmath=True)
def fixmc(a, f, b, lim):      # 맥코맥 보정: 번진 만큼 되돌리고 이웃 범위를 넘지 않게
    o = np.empty_like(a); nz, ny, nx = a.shape
    for k in prange(nz):
        for j in range(ny):
            for i in range(nx):
                q = f[k, j, i] + .5 * (a[k, j, i] - b[k, j, i]); lo = hi = f[k, j, i]
                for dk, dj, di in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                    c, d, e = k + dk, j + dj, i + di
                    if 0 <= c < nz and 0 <= d < ny and 0 <= e < nx: lo = min(lo, f[c, d, e]); hi = max(hi, f[c, d, e])
                o[k, j, i] = min(max(q, lo - lim), hi + lim)
    return o
def mc(a, w, v, u, g, *o): f = adv(a, w, v, u, g, *o); return fixmc(a, f, adv(f, w, v, u, -g, *o), 0.)
@njit(parallel=True, fastmath=True)
def edge(w, v, u, s):      # 막힌 칸의 면은 흐름 0
    nz, ny, nx = s.shape
    for k in prange(nz):
        for j in range(ny):
            for i in range(nx):
                if s[k, j, i]: w[k, j, i] = 0; w[k + 1, j, i] = 0; v[k, j, i] = 0; v[k, j + 1, i] = 0; u[k, j, i] = 0; u[k, j, i + 1] = 0
@njit(parallel=True, fastmath=True)
def project(w, v, u, s, src, p, it, om):
    nz, ny, nx = s.shape; d = np.empty_like(p)
    for k in prange(nz):
        for j in range(ny):
            for i in range(nx): d[k, j, i] = w[k + 1, j, i] - w[k, j, i] + v[k, j + 1, i] - v[k, j, i] + u[k, j, i + 1] - u[k, j, i] - src[k, j, i]
    for t in range(it):
        for c in range(2):
            for k in prange(nz):
                for j in range(ny):
                    for i in range((k + j + c) & 1, nx, 2):
                        if s[k, j, i]: continue
                        m = 0; q = 0.
                        for dk, dj, di in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                            a, b, e = k + dk, j + dj, i + di
                            if a < 0 or a >= nz or b < 0 or b >= ny or e < 0 or e >= nx: m += 1      # 바깥 = 열림(압력 0)
                            elif not s[a, b, e]: m += 1; q += p[a, b, e]
                        if m: p[k, j, i] += om * ((q - d[k, j, i]) / m - p[k, j, i])
    for k in prange(nz + 1):
        for j in range(ny):
            for i in range(nx): w[k, j, i] -= (p[k, j, i] if k < nz else 0.) - (p[k - 1, j, i] if k > 0 else 0.)
    for k in prange(nz):
        for j in range(ny + 1):
            for i in range(nx): v[k, j, i] -= (p[k, j, i] if j < ny else 0.) - (p[k, j - 1, i] if j > 0 else 0.)
    for k in prange(nz):
        for j in range(ny):
            for i in range(nx + 1): u[k, j, i] -= (p[k, j, i] if i < nx else 0.) - (p[k, j, i - 1] if i > 0 else 0.)
def confine(w, v, u, eps):      # 작은 소용돌이를 살린다
    W, V, U = .5 * (w[1:] + w[:-1]), .5 * (v[:, 1:] + v[:, :-1]), .5 * (u[..., 1:] + u[..., :-1]); D = lambda a, x: np.gradient(a, axis=x)
    oz, oy, ox = D(V, 2) - D(U, 1), D(U, 0) - D(W, 2), D(W, 1) - D(V, 0); m = np.sqrt(oz * oz + oy * oy + ox * ox); g = [D(m, a) for a in range(3)]; n = np.sqrt(sum(q * q for q in g)) + 1e-3; nz_, ny_, nx_ = (q / n for q in g)
    fz, fy, fx = eps * (nx_ * oy - ny_ * ox), eps * (nz_ * ox - nx_ * oz), eps * (ny_ * oz - nz_ * oy); w[1:-1] += .5 * (fz[1:] + fz[:-1]); v[:, 1:-1] += .5 * (fy[:, 1:] + fy[:, :-1]); u[..., 1:-1] += .5 * (fx[..., 1:] + fx[..., :-1])
if __name__ == '__main__':
    O, h, WARM, N = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); os.makedirs(O, exist_ok=True); s, z, y, x = solid_mask(h); nz, ny, nx = s.shape; F = np.float32; print(s.shape, s.size, flush=True)
    w, v, u = np.zeros((nz + 1, ny, nx), F), np.zeros((nz, ny + 1, nx), F), np.zeros((nz, ny, nx + 1), F); p = np.zeros(s.shape, F); Y = np.zeros(s.shape, F); T = Y.copy(); S = Y.copy(); SUB = 2; dt = 1 / 30 / SUB; g = dt / h; t0 = time.time()
    rs = np.random.RandomState(4); ph = rs.uniform(0, 6.28, (14, 4)); fr = rs.uniform(1.6, 6., (14, 3)); om = rs.uniform(2., 9., 14)
    zone = np.clip(1 - np.maximum(abs(x) / (HX + .1), 0) ** 6, 0, 1) * (y > WT + .02) * (y < 1.25) * (z > -.35) * (z < .10) * ~s
    kk = np.nonzero(zone.any((1, 2)))[0]; q = slice(kk[0], kk[-1] + 1); X_, Y_, Z_ = x[q], y[q], z[q]
    for f in range(-WARM, N):
        for r in range(SUB):
            t = (f + r / SUB) / 30; nn = sum(np.sin(fr[i, 0] * X_ + ph[i, 0] + om[i] * t * .5) * np.sin(fr[i, 1] * Y_ + ph[i, 1] - om[i] * t * .4) * np.sin(fr[i, 2] * Z_ + ph[i, 2] - om[i] * t) for i in range(14)) / 2.6
            a = (zone[q] * np.clip(.42 + .30 * (abs(X_) / HX) ** 2 + .85 * nn, 0, 1)).astype(F); Y[q] = np.maximum(Y[q], a); T[q] = np.maximum(T[q], a)
            src = np.zeros(s.shape, F); src[q] = a * .10; src += Y * .012      # 뜨거워 부푸는 양 → 불길을 창밖으로 민다
            b = (7.5 * T - .15 * np.minimum(S, 1.2)) * dt; w[1:-1] += .5 * (b[1:] + b[:-1]).astype(F); confine(w, v, u, F(.03)); edge(w, v, u, s); project(w, v, u, s, src, p, 34, F(1.82)); edge(w, v, u, s)
            Y, T, S = (mc(c, w, v, u, F(g), 0., 0., 0.) for c in (Y, T, S)); w2, v2, u2 = mc(w, w, v, u, F(g), -.5, 0., 0.), mc(v, w, v, u, F(g), 0., -.5, 0.), mc(u, w, v, u, F(g), 0., 0., -.5); w, v, u = w2, v2, u2
            burn = np.minimum(Y, dt * (.36 + .16 * (y < 0)) * (.40 + Y)).astype(F); Y -= burn; S += burn * 1.15; T *= F(1 - dt * .75); S *= F(1 - dt * .30); [c.__setitem__(s, 0) for c in (Y, T, S)]
        if f >= 0: np.savez_compressed('%s/f%04d.npz' % (O, f), Y=(np.clip(Y, 0, 1) * 255).astype(np.uint8), S=(np.clip(S / 1.6, 0, 1) * 255).astype(np.uint8))
        if f % 20 == 0: print(f, round(time.time() - t0, 1), 's  |v|', round(float(np.abs(w).max()), 2), 'Y', round(float(Y[:, y[0, :, 0] < 0].sum()), 0), 'S', round(float(S.sum()), 0), flush=True)
