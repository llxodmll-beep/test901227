"""장면마다의 불 · 연기 계산(2026-12-30 사용자 「불, 연기가 보이는거는 22페이지 화염과 연기 흡사하게 … 불의 양 크기에 따라 조절」). winfire3d.py 의 유체 계산을 그대로 쓰고 공간 · 불자리만 바꾼다.
쓰는 법: python3 firesim.py win|room|ev <나올 폴더> [칸 크기] [예열 장] [장 수]   → f0000.npz …(Y 불꽃 · S 연기, z·y·x)
 win = 3층 창에서 뿜어 곧게 오르는(눕히기는 합성에서) 긴 연기 / room = 단면 그림의 거실(천장 아래로 연기가 깔려 오른쪽으로 빠짐) / ev = 차 밑에서 옆으로 뿜는 전기차 불(차 몸통은 막힌 칸)"""
import sys, os, time, numpy as np
from winfire3d import mc, edge, project, confine
F = np.float32
BOX = dict(win=(-3.0, 3.6, -2.2, 1.5, -.45, 9.5), room=(-2.6, 3.4, 0., 1.9, 0., 2.55), ev=(-3.2, 3.2, -1.9, 1.7, 0., 5.6)); HX, HZ, WT = 1.22, 1.68, .24
def main(K, O, h, WARM, N):
    os.makedirs(O, exist_ok=True); X0, X1, Y0, Y1, Z0, Z1 = BOX[K]; n = [int(round((b - a) / h)) for a, b in ((Z0, Z1), (Y0, Y1), (X0, X1))]; z, y, x = [q.astype(F) for q in np.meshgrid(*[a + h * (np.arange(k) + .5) for a, k in zip((Z0, Y0, X0), n)], indexing='ij')]; lay = None; c_ = lambda a: np.clip(a, 0, 1)
    if K == 'win':
        s = ((y > 0) & (y < WT) & ~((abs(x) < HX) & (z > 0) & (z < HZ))) | ((y >= WT) & ((z > HZ + .22) | (z < -.35) | (abs(x) > HX + .75) | (y > 1.42)))
        zone = c_(1 - (abs(x) / (HX + .1)) ** 6) * (y > WT + .02) * (y < 1.25) * (z > -.35) * (z < .12) * ~s; lay = c_((x + .9) / 1.1) * c_((z - .92) / .5) * c_(1 - (abs(x) / (HX + .5)) ** 6) * (y > WT + .02) * ~s
        cool = (y < 0) * c_((HZ * .95 - z) / .5); B, bu, dT, dS, up = (11., 3.2), .30, .40, .03, 2.6
        if os.environ.get('BIG'): B, bu, dT, up = (14., 3.4), .13, .26, 3.2; zone = c_(1 - (abs(x) / (HX + .1)) ** 6) * (y > WT - .1) * (y < 1.0) * (z > -.35) * (z < .16) * ~s; lay = lay * .8      # 창 밖으로 치솟아 위층에 닿는 큰 불(40쪽 B)
    if K == 'room':
        s = np.zeros(x.shape, bool); s[-1] = s[0] = True; s[:, 0] = s[:, -1] = True; s[..., 0] = True      # 천장 · 바닥 · 앞뒤 · 왼쪽 벽, 오른쪽은 열림
        zone = c_(1 - (abs(x + .55) / 1.75) ** 6) * (y > .3) * (y < 1.5) * (z < .17) * ~s; cool = 0 * x; B, bu, dT, dS, up = (8.5, 1.6), .62, .75, .42, 2.0
        if os.environ.get('BIG'):      # 방 전체가 타는 불(28쪽 클릭 5 · 42쪽 클릭 3): 가구 높이마다 불자리, 천장 아래로 구르는 불
            b_ = lambda a, b, c, d, e, f: 1. * ((x > a) & (x < b) & (y > c) & (y < d) & (z > e) & (z < f)); zone = np.maximum.reduce([b_(-2.5, -1.7, .5, 1.7, .3, .55), b_(-1.2, .6, 1.1, 1.8, .4, .65), .9 * b_(-1.3, .7, 1.5, 1.88, .7, 1.7), .42 * b_(-2.2, 2.3, .5, 1.7, 0, .16), .85 * b_(1.0, 1.9, 1.3, 1.85, .3, .6), .8 * b_(2.3, 3.0, 1.5, 1.88, .3, 1.7), .5 * b_(-2.4, 3.1, .3, 1.7, 1.95, 2.25)]) * ~s
            import cv2; g_ = lambda q, a, b: np.stack([cv2.GaussianBlur(v.astype(F), (0, 0), sigmaX=a / h, sigmaY=b / h) for v in q]); zone = np.moveaxis(g_(np.moveaxis(zone, 1, 0), .16, .05), 0, 1) * 1.12; wv = 1 - .30 * c_(np.sin(3.1 * x + 1.) * np.sin(2.3 * x + 4 * y)); zone = zone * wv * ~s      # 네모난 모서리를 푼다
            B, bu, dT, dS, up = (10.5, 1.6), .37, .6, .7, 1.0
    if K == 'ev':
        s = (abs(x) < 2.1) & (abs(y) < .85) & (z > .20) & (z < .85) | (abs(x) < 1.25) & (abs(y) < .75) & (z > .2) & (z < 1.5)
        zone = c_(1 - (abs(x) / 1.9) ** 6) * (y < -.55) * (y > -1.0) * (z < .16) * ~s * (.45 + .55 * np.exp(-((abs(x) - 1.3) / .45) ** 2)); cool = 0 * x; B, bu, dT, dS, up = (8.5, 3.0), 1.1, .8, .05, 3.4
    nz, ny, nx = s.shape; print(K, s.shape, s.size, flush=True); w, v, u = np.zeros((nz + 1, ny, nx), F), np.zeros((nz, ny + 1, nx), F), np.zeros((nz, ny, nx + 1), F); p, Y, T, S = (np.zeros(s.shape, F) for _ in range(4)); SUB = 2; dt = 1 / 30 / SUB; g = dt / h; t0 = time.time()
    rs = np.random.RandomState(4); ph, fr, om = rs.uniform(0, 6.28, (14, 4)), rs.uniform(1.6, 6., (14, 3)), rs.uniform(2., 9., 14); ph2, om2 = rs.uniform(0, 6.28, (8, 3)), rs.uniform(1.2, 4.5, 8); zone = zone.astype(F)
    if K == 'room': dd = X1 - x
    else: dd = np.minimum(np.minimum(x - X0, X1 - x), np.minimum(y - Y0, Z1 - z))
    sp = (1 - .10 * np.clip(1 - dd / .45, 0, 1) ** 2).astype(F); cold = (1 - dt * 5. * cool).astype(F); kk = np.nonzero(zone.any((1, 2)))[0]; q = slice(kk[0], kk[-1] + 1); X_, Y_, Z_ = x[q], y[q], z[q]
    for f in range(-WARM, N):
        for r in range(SUB):
            t = (f + r / SUB) / 30; nn = sum(np.sin(fr[i, 0] * X_ + ph[i, 0] + om[i] * t * .5) * np.sin(fr[i, 1] * Y_ + ph[i, 1] - om[i] * t * .4) * np.sin(fr[i, 2] * Z_ + ph[i, 2] - om[i] * t) for i in range(14)) / 2.6; a = (zone[q] * np.clip((.70 if K == 'room' and os.environ.get('BIG') else .45) + .85 * nn, 0, 1)).astype(F)
            Y[q] = np.maximum(Y[q], a); T[q] = np.maximum(T[q], a); src = np.zeros(s.shape, F); src[q] = a * (.10 if K != 'ev' else .22); src += Y * .012
            if lay is not None: pu = np.clip(.62 + .55 * sum(np.sin(1.9 * (i % 3 + 1) * x + ph2[i, 0] + om2[i] * t * .6) * np.sin(2.6 * z + ph2[i, 1] - om2[i] * t) for i in range(8)) / 2.2, .12, 1.25).astype(F); q_ = (lay * pu).astype(F); S = np.maximum(S, q_ * 1.15); T = np.maximum(T, q_ * .52); src += q_ * .034
            b = (B[0] * T + B[1] * np.minimum(S, 1.) - .05 * S) * dt; w[1:-1] += .5 * (b[1:] + b[:-1]).astype(F); confine(w, v, u, F(.03))
            edge(w, v, u, s); project(w, v, u, s, src, p, 34, F(1.82)); edge(w, v, u, s); Y, T, S = (mc(c, w, v, u, F(g), 0., 0., 0.) for c in (Y, T, S)); w, v, u = mc(w, w, v, u, F(g), -.5, 0., 0.), mc(v, w, v, u, F(g), 0., -.5, 0.), mc(u, w, v, u, F(g), 0., 0., -.5)
            burn = np.minimum(Y, dt * bu * (.40 + Y)).astype(F); Y -= burn; S += burn * F(up); T *= F(1 - dt * dT); S *= F(1 - dt * dS); [c.__setitem__(s, 0) for c in (Y, T, S)]
            w[1:-1] *= .5 * (sp[1:] + sp[:-1]); v[:, 1:-1] *= .5 * (sp[:, 1:] + sp[:, :-1]); w[-3:] = np.maximum(w[-3:], 0); w[0] = 0
            for c in (w, v, u): np.clip(c, -7, 7, out=c)
            S *= cold
        if f >= 0: np.savez_compressed('%s/f%04d.npz' % (O, f), Y=(np.clip(Y, 0, 1) * 255).astype(np.uint8), S=(np.clip(S / 1.6, 0, 1) * 255).astype(np.uint8))
        if f % 20 == 0: print(f, round(time.time() - t0, 1), 's |v|', round(float(np.abs(w).max()), 2), 'Y', round(float(Y.sum())), 'S', round(float(S.sum())), flush=True)
if __name__ == '__main__': a = sys.argv; main(a[1], a[2], float(a[3]), int(a[4]), int(a[5]))
