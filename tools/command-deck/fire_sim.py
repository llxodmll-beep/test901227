"""공장 화재의 불 · 연기 계산(격자 유체: 부력 · 바람 · 소용돌이 보강). 배경에 굽지 않고 따로 얹으려고 부피 자료(VDB)로 남긴다.
쓰는 법: <bpy 파이썬> tools/command-deck/fire_sim.py <나올 폴더> <한 칸 m> <걸음 수> [남길 걸음 간격]   (numba · scipy 필요)
자리는 site.py 와 같다(불난 공장 남서 모서리 = 0,0). 바람은 서 → 동(D방면 빈터 쪽). 보기용 계산이라 실제 화재 예측이 아니다."""
import sys, os, time, math, numpy as np
from numba import njit, prange, set_num_threads
from scipy.fft import dctn, idctn, dstn, idstn
import bpy; bpy.utils.expose_bundled_modules(); import openvdb as vdb
OUT, DX, NS = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); EV = int(sys.argv[4]) if len(sys.argv) > 4 else NS; os.makedirs(OUT, exist_ok=True)
O = np.array((-6., -10., 6.6)); SZ = np.array((84., 44., 62.)); DOOR = os.environ.get('DOOR') == '1'      # 반쯤 열린 앞 셔터로 새어 나오는 불
if DOOR: O = np.array((2., -5.2, 0.)); SZ = np.array((29., 9.4, 13.))
LOCAL = os.environ.get('LOCAL', '')      # win = 앞면 높은 창으로 내미는 불(공격전략) · in = 공장 안 불(고립 확인) · dust = 무너질 때 먼지
if LOCAL: DOOR = False; O, SZ = dict(win=(np.array((5., -6.4, 0.)), np.array((33., 10., 14.))), **{'in': (np.array((15., .4, 0.)), np.array((24.6, 23.2, 9.)))}, dust=(np.array((8., -19., 0.)), np.array((42., 34., 15.))))[LOCAL]
MODE = os.environ.get('MODE', 'def')      # atk = 지붕은 멀쩡하고 환기구 · 처마로 연기만, crit = 지붕을 뚫고 옆 공장 처마로 번짐
if MODE in ('crit', 'cho') and not DOOR and not LOCAL: O = np.array((-8., -10., 6.6)); SZ = np.array((92., 54., 56.))
N = tuple(int(q) for q in np.round(SZ / DX)); DT = .032 if DOOR or LOCAL in ('win', 'in') else .05; F4 = np.float32
S = [(13, 8, 2.4, 1.0), (17.5, 13, 3.0, 1.2), (22, 7.5, 2.8, 1.15), (26, 13.5, 2.5, 1.0), (19, 4, 1.4, .8), (9.5, 14, 1.5, .7), (30, 9, 1.4, .6)]      # 지붕이 뚫린 곳(x, y, 반지름, 세기)
ZS, FK, SK = 8.4, 1., 1.
if MODE == 'atk': S = [(4.6, 12, 1.0, .55), (14.9, 12, 1.2, .75), (25.1, 12, 1.2, .8), (35.4, 12, .9, .4), (8, -1.0, 1.5, .55), (24, -1.0, 1.7, .7), (19, 5, 1.1, .35)]; ZS, FK, SK = 9.6, 0., 2.0
if MODE == 'crit': S = [(x + 7, y, r * .9, f * 1.05) for x, y, r, f in S] + [(14, 34.2, 1.3, .6), (19.5, 34.6, 1.6, .8), (25, 34.2, 1.3, .65)]      # 불난 곳은 동쪽 절반, 뒤 공장 앞 처마로 번진다
if MODE == 'cho': S = [(x + 7, y, r * 1.1, f * .55) for x, y, r, f in S]; FK, SK = 0., 1.1; ZS = 7.6
NC = int(os.environ.get('NC', 0))      # 이 걸음에 한쪽이 무너진다(불길이 치솟고 앞으로 넓어진다)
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
    """맥코맥 보정 + 이웃값 범위로 묶기(가는 결이 뭉개지지 않게)"""
    nx, ny, nz = q.shape
    for i in prange(nx):
        for j in range(ny):
            for l in range(nz):
                a = int(min(max(i - k * u[i, j, l], 0.), nx - 1.001)); b = int(min(max(j - k * v[i, j, l], 0.), ny - 1.001)); c = int(min(max(l - k * w[i, j, l], 0.), nz - 1.001)); lo = 1e9; hi = -1e9
                for d in range(8): t = q[a + (d & 1), b + (d >> 1 & 1), c + (d >> 2)]; lo = min(lo, t); hi = max(hi, t)
                out[i, j, l] = min(max(r[i, j, l], lo), hi)
def advect(q, U, k):
    a, b, c = (np.empty_like(q) for _ in range(3)); adv(q, *U, k, a); adv(a, *U, -k, b); r = a + .5 * (q - b); lim(q, r, *U, k, c); return c
def grad(p): return [np.gradient(p, axis=i).astype(F4) for i in range(3)]
kx, ky, kz = np.meshgrid(*[2 - 2 * np.cos(np.pi * (np.arange(n) + .5) / n) for n in N], indexing='ij'); LAP = -(kx + ky + kz).astype(F4)
def project(U):
    d = sum(np.gradient(q, axis=i) for i, q in enumerate(U)).astype(F4); p = idctn(dctn(d, type=4, workers=4) / LAP, type=4, workers=4).astype(F4); g = grad(p); return [q - h for q, h in zip(U, g)]
X, Y, Z = np.meshgrid(*[O[i] + (np.arange(N[i]) + .5) * DX for i in range(3)], indexing='ij'); X, Y, Z = (q.astype(F4) for q in (X, Y, Z)); rs = np.random.RandomState(2)
import cv2
def noise3(n, k): g = rs.rand(k, k, k).astype(F4); o = np.stack([cv2.resize(q, (N[2], N[1]), interpolation=cv2.INTER_CUBIC) for q in g]); return cv2.resize(o.reshape(k, -1).T.copy().T, None, fx=1, fy=1).reshape(k, N[1], N[2])[np.linspace(0, k - 1, N[0]).astype(int)]
GAP = ((8., 2.6, 2.58), (24., 2.8, 2.35)); WALL = (Y > -.05) & (Y < .40) if DOOR or LOCAL == 'win' else None
WX = [(20.3, .95), (24.3, 1.0), (28.3, 1.1), (32.3, .9)]
if LOCAL == 'win':
    for x_, _ in WX: WALL &= ~((np.abs(X - x_) < 1.3) & (Z > 5.0) & (Z < 6.35))
    WALL &= ~((np.abs(X - 11.5) < 3.5) & (Z < 4.5)); WALL |= (Y >= .40) & (Z > 7.1); WALL |= (Y > -.5) & (Z > 6.95) & (Z < 7.25)
if DOOR:
    for gx_, gw, gh in GAP: WALL &= ~((np.abs(X - gx_) < gw) & (Z < gh))
    WALL |= (Y >= .40) & (Z > 2.75)      # 실내 천장
WIND = (.5 if DOOR or LOCAL in ('win', 'in') else 1.2 if LOCAL else 3.4) * np.clip((Z - 6) / 16, .25, 1.35); U = [WIND.copy(), np.zeros(N, F4), np.zeros(N, F4)]; T, D, FU = (np.zeros(N, F4) for _ in range(3)); t0 = time.time()
sp = Z > (8.6 + 3 * 0); edge = np.clip(np.minimum(np.minimum(X - O[0], O[0] + SZ[0] - X), np.minimum(np.minimum(Y - O[1], O[1] + SZ[1] - Y), O[2] + SZ[2] - Z)) / 3, 0, 1)
for n in range(1, NS + 1):
    t = n * DT; src = np.zeros(N, F4)
    for i, (x, y, r, f) in enumerate(S):
        q = (X - x - .5 * math.sin(t * 1.7 + i)) ** 2 + (Y - y - .5 * math.cos(t * 1.3 + 2 * i)) ** 2; pul = .75 + .45 * math.sin(t * 2.3 + i * 1.9) * math.sin(t * 1.1 + i); src += f * pul * np.exp(-q / (r * r * .55)) * np.exp(-((Z - ZS) / .9) ** 2)
    if LOCAL:
        src[:] = 0
        if LOCAL == 'win':
            for i, (x_, f_) in enumerate(WX): src += f_ * (np.abs(X - x_) < 1.15) * (np.exp(-((Y - .9) / .7) ** 2) * np.exp(-((Z - 5.5) / .55) ** 2) + .9 * np.exp(-((Y + .15) / .22) ** 2) * np.exp(-((Z - 5.75) / .4) ** 2)) * np.maximum(.1, .62 + .3 * math.sin(t * 3.1 + i * 2) + .35 * np.sin(X * 2.6 + t * 4 + i))
            U[1] = np.where((Y > -.35) & (Y < 1.6) & (Z > 4.9) & (Z < 6.5), U[1] - DT * 8.0, U[1]).astype(F4); sm = (np.abs(X - 11.5) < 3.2) * np.exp(-((Y - .7) / .6) ** 2) * np.exp(-((Z - 4.0) / .35) ** 2) * (.6 + .4 * np.sin(X * 1.7 + t)); D = (D + DT * 1.5 * sm).astype(F4); T = np.maximum(T, .35 * sm).astype(F4); U[1] = np.where((np.abs(X - 11.5) < 3.4) & (Y > -.3) & (Y < 1.2) & (Z > 3.4) & (Z < 4.5), U[1] - DT * 3.0, U[1]).astype(F4)
        if LOCAL == 'in':
            for i, (x_, y_, r_, f_) in enumerate(((24, 8, 1.6, 1.), (28.5, 13, 2.0, 1.1), (31, 6.5, 1.5, .9), (34, 16, 1.5, .8), (26, 18, 1.3, .7), (21.5, 12.5, 1.0, .55))): src += f_ * np.exp(-((X - x_ - .3 * math.sin(t * 1.9 + i)) ** 2 + (Y - y_) ** 2) / (r_ * r_ * .6)) * np.exp(-((Z - 1.0) / .7) ** 2) * (.75 + .4 * math.sin(t * 2.7 + i * 1.7))
        if LOCAL == 'dust' and n <= 34: k_ = math.exp(-((n - 12) / 9.) ** 2); q_ = ((X > 17) & (X < 38) & (Y > -8.5) & (Y < 12)) * np.exp(-((Z - .8) / 1.1) ** 2); D = (D + DT * 4.2 * k_ * q_ * (.5 + .5 * np.sin(X * 1.9 + 2 * np.sin(Y * 1.3)) * np.sin(Y * 1.7 + 1.3 * np.sin(X)))).astype(F4); U[1] = (U[1] + DT * k_ * q_ * np.clip(Y + 1, -5, 5) * (1.3 + 1.6 * np.sin(X * 1.35 + n * .21) * np.sin(X * .47 + 1.1))).astype(F4); U[2] = (U[2] + DT * k_ * q_ * (3.2 + 6.5 * np.sin(X * 1.15 + n * .17) * np.sin(Y * 1.3 - n * .13))).astype(F4); U[0] = (U[0] + DT * k_ * q_ * (np.clip(X - 27, -10, 10) * .5 + 5 * np.sin(Y * 1.1 + n * .19) * np.sin(Z * 1.7 + X * .6))).astype(F4)
        src = np.maximum(src, 0).astype(F4)
    elif NC and n > NC:      # 무너진 뒤: 앞쪽까지 넓게 드러난 불
        g_ = 1 + 1.3 * math.exp(-(n - NC) / 26.); src *= g_; ex_ = min(1, (n - NC) / 12.); src += ex_ * .8 * np.exp(-((X - 27) / 7.5) ** 4) * np.exp(-((Y - 4.5) / 4.) ** 4) * np.exp(-((Z - 7.2) / .8) ** 2) * (.6 + .4 * np.sin(X * 1.1 + t * 2) * np.sin(Y * 1.3 - t * 1.6)); src = src.astype(F4)
    if DOOR:
        src[:] = 0
        for i, (gx_, gw, gh) in enumerate(GAP): src += (np.abs(X - gx_) < gw - .3) * (np.exp(-((Y - 1.3) / .8) ** 2) * (Z < gh - .1) * .8 + 1.1 * np.exp(-((Y + .22) / .22) ** 2) * np.exp(-((Z - gh * .72) / (gh * .30)) ** 2)) * (.50 + .22 * math.sin(t * 3 + i * 2 + 1) + .3 * np.sin(X * 2.2 + t * 4 + i))
        src = np.maximum(src, 0).astype(F4); U[1] = np.where((Y > -.3) & (Y < 2.4) & (Z < 2.6), U[1] - DT * 9.0, U[1]).astype(F4)
    src *= .35 + 1.3 * np.clip(.5 + .5 * np.sin(X * 1.5 + 1.7 * np.sin(Y * 1.1 + t * 2.3) + t * 3.1) * np.sin(Y * 1.8 + 1.4 * np.sin(X * 1.3 - t * 1.9) - t * 2.6), 0, 1); FU = np.minimum(FU + src * DT * 6, 1.6); T = np.maximum(T, src * 1.6)
    burn = np.minimum(FU, DT * (.95 + .35 * np.minimum(T, 2))); FU = FU - burn; T = T + burn * 1.35; D = D + burn * (.20 if DOOR else .30 if LOCAL else .62 * SK) + src * DT * (.25 if DOOR else .35 if LOCAL else .9 * SK)
    T *= math.exp(-DT * .62); U[2] = U[2] + DT * (T * 3.6 + np.minimum(D, 1) * .55); U[0] = U[0] + DT * .22 * (WIND - U[0]); U[1] = U[1] * (1 - DT * .05)
    gx = [grad(q) for q in U]; w = [gx[2][1] - gx[1][2], gx[0][2] - gx[2][0], gx[1][0] - gx[0][1]]; m = np.sqrt(sum(q * q for q in w)); g = grad(m); L = np.sqrt(sum(q * q for q in g)) + 1e-5; g = [q / L for q in g]; e = DT * 5.5 * np.clip(D + FU + T, 0, 1)
    U = [U[0] + e * (g[1] * w[2] - g[2] * w[1]), U[1] + e * (g[2] * w[0] - g[0] * w[2]), U[2] + e * (g[0] * w[1] - g[1] * w[0])]
    U[2][:, :, 0] = np.maximum(U[2][:, :, 0], 0); U = [q.astype(F4) for q in project(U)]; U = [np.clip(q, -18, 18) for q in U]; U = [np.where(WALL, 0, q).astype(F4) for q in U] if WALL is not None else U; k = DT / DX; V = U; U = [advect(q, V, k) for q in V]; T, D, FU = (np.maximum(advect(q.astype(F4), V, k), 0) for q in (T, D, FU)); D *= edge; T *= edge
    if WALL is not None: D[WALL] = 0; T[WALL] = 0; FU[WALL] = 0
    if n % EV == 0 or n == NS:
        fl = np.clip(FU * 1.1 * FK, 0, 2)
        G = []
        for nm, q, tol in (('density', D, .01), ('flame', fl, .01), ('temperature', T, .02)): h = vdb.FloatGrid(); h.copyFromArray(q.astype(F4), tolerance=tol); h.transform = vdb.createLinearTransform([[DX, 0, 0, 0], [0, DX, 0, 0], [0, 0, DX, 0], [*(O + DX / 2), 1]]); h.name = nm; h.gridClass = vdb.GridClass.FOG_VOLUME; G.append(h)
        vdb.write('%s/f_%04d.vdb' % (OUT, n), grids=G); a = np.exp(-D.sum(1) * DX * .5); b = 1 - np.exp(-fl.sum(1) * DX * .8); im = np.dstack([a * 200 + b * 0, a * 200 + b * 120, a * 200 + b * 255]); DOOR and cv2.imwrite('%s/s_%04d.jpg' % (OUT, n), np.clip(255 * (1 - np.exp(-fl.max(0) * 2)).T[::-1], 0, 255).astype(np.uint8)); cv2.imwrite('%s/f_%04d.jpg' % (OUT, n), np.clip(im.transpose(1, 0, 2)[::-1], 0, 255).astype(np.uint8))
    if n % 20 == 0: print(n, round(time.time() - t0, 1), 's 온도 %.2f 연기 %.2f 불 %.2f 속도 %.1f' % (T.max(), D.max(), FU.max(), max(np.abs(q).max() for q in U)), flush=True)
