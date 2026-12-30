"""문 개방 장면의 백드래프트와 그 뒤 거실 화재(2026-12-30 사용자 「거실 화재가 부자연스러워 … 고퀄리티 화재로」): 거실 · 문 · 복도를 한 공간으로 놓은 3차원 유체 계산.
  python3 flashsim.py <나올 폴더> <칸 크기 m> <장 수>   → f0000.npz …(Y 불꽃 · S 연기, z·y·x). 0장 = 터지는 순간, 25장 = 1초
  x 0~2.4 거실, 2.4 = 문이 난 벽, 그 오른쪽 복도(끝은 열림) · y 0 = 보는 쪽 ~ 2.2 = 뒤 벽 · z 0~2.5"""
import sys, os, time, numpy as np
from winfire3d import mc, edge, project, confine
F = np.float32; XP, XE, D, HH = 2.4, 5.3, 2.2, 2.5
def main(O, h, N):
    os.makedirs(O, exist_ok=True); n = [int(round(q / h)) for q in (HH, D, XE)]; z, y, x = [q.astype(F) for q in np.meshgrid(*[h * (np.arange(k) + .5) for k in n], indexing='ij')]; c_ = lambda a: np.clip(a, 0, 1); bx = lambda a, b, c, d, e, f: (x > a) & (x < b) & (y > c) & (y < d) & (z > e) & (z < f)
    s = np.zeros(x.shape, bool); s[0] = s[-1] = True; s[:, 0] = s[:, -1] = True; s[..., 0] = True
    s |= (abs(x - XP) < max(.05, .8 * h)) & ~((y > 1.0) & (y < 1.86) & (z < 1.85))      # 문이 난 벽
    s |= bx(.62, 1.9, 1.6, 2.2, 0, .42) | bx(.62, 1.9, 2.0, 2.2, 0, .78) | bx(0, .32, .35, 1.9, 0, .45) | bx(.8, 1.7, 1.05, 1.45, .30, .38)      # 소파 · 장식장 · 탁자
    liv = (x < XP) & ~s; nt = lambda t, k, sd: sum(np.sin(R[sd][0][i, 0] * k * x + R[sd][1][i, 0] + R[sd][2][i] * t) * np.sin(R[sd][0][i, 1] * k * y + R[sd][1][i, 1] - R[sd][2][i] * t * .8) * np.sin(R[sd][0][i, 2] * k * z + R[sd][1][i, 2] - R[sd][2][i] * t * 1.2) for i in range(9)) / 2.2
    R = [(lambda r: (r.uniform(1.5, 6, (9, 3)), r.uniform(0, 6.28, (9, 3)), r.uniform(1.5, 7, 9)))(np.random.RandomState(q)) for q in (3, 8)]
    zone = np.maximum.reduce([1. * bx(.6, 1.92, 1.45, 2.15, .40, .66), 1. * bx(.6, 1.92, 1.80, 2.2, .76, 1.0), .85 * bx(.45, 2.0, 1.98, 2.2, .8, 1.95), 1. * bx(0, .40, .4, 1.9, .43, .68), .95 * bx(.8, 1.7, .95, 1.5, .36, .54), .66 * bx(.3, 2.15, .6, 1.8, 0, .16)]).astype(F) * ~s
    roll = (.62 * bx(.15, 2.3, .5, 2.1, 1.75, 2.2) * ~s).astype(F); FL = .74      # 천장 아래로 구르는 불
    nz, ny, nx = s.shape; print(s.shape, s.size, flush=True); w, v, u = np.zeros((nz + 1, ny, nx), F), np.zeros((nz, ny + 1, nx), F), np.zeros((nz, ny, nx + 1), F); p, Y, T, S = (np.zeros(s.shape, F) for _ in range(4)); SUB = 2; dt = 1 / 25 / SUB; g = dt / h; t0 = time.time()
    S += (liv * c_((z - .6) / .9) * 1.0).astype(F); T += (liv * c_((z - .5) / 1.2) * .5).astype(F)
    sp = (1 - .25 * c_((x - XE + .5) / .5) ** 2).astype(F)
    for f in range(N):
        for r in range(SUB):
            t = (f + r / SUB) / 25; a = (np.maximum(zone * c_(FL + .8 * nt(t, 1., 0)), roll * c_(-.25 + 1.3 * nt(t * 1.3, .8, 1))) * min(1, .3 + t * 2)).astype(F); src = a * F(.12)
            if t < .55:      # 쌓였던 가스에 한꺼번에 불이 붙는다: 문 쪽에서 안으로 번지며 부피가 커진다
                fr = c_((x - (XP - 6.5 * t)) / .35) * liv * c_((.55 - t) / .25); b = (fr * c_(.55 + .8 * nt(t, 1.3, 1)) * .95).astype(F); a = np.maximum(a, b); src = src + b * F(.13)
            Y = np.maximum(Y, a); T = np.maximum(T, a); q = c_((z - .5) / .8) * liv; S = np.maximum(S, (q * .16).astype(F)); src = src + Y * F(.010)
            b = (F(11.) * T + F(1.8) * np.minimum(S, 1.)) * dt; w[1:-1] += .5 * (b[1:] + b[:-1]); confine(w, v, u, F(.07))
            edge(w, v, u, s); project(w, v, u, s, src.astype(F), p, 40, F(1.8)); edge(w, v, u, s); Y, T, S = (mc(c, w, v, u, F(g), 0., 0., 0.) for c in (Y, T, S)); w, v, u = mc(w, w, v, u, F(g), -.5, 0., 0.), mc(v, w, v, u, F(g), 0., -.5, 0.), mc(u, w, v, u, F(g), 0., 0., -.5)
            burn = np.minimum(Y, dt * .50 * (.34 + Y)).astype(F); Y = Y - burn; S = S + burn * F(.75); T = T * F(1 - dt * .8); S = S * F(1 - dt * .8)
            for c in (Y, T, S): c[s] = 0
            u[..., 1:-1] *= .5 * (sp[..., 1:] + sp[..., :-1])
            for c in (w, v, u): np.clip(c, -8, 8, out=c)
        np.savez_compressed('%s/f%04d.npz' % (O, f), Y=(c_(Y) * 255).astype(np.uint8), S=(c_(S / 1.6) * 255).astype(np.uint8))
        if f % 20 == 0: print(f, round(time.time() - t0, 1), 's |u|', round(float(np.abs(u).max()), 2), 'Y', round(float(Y.sum())), 'S', round(float(S.sum())), flush=True)
if __name__ == '__main__': a = sys.argv; main(a[1], float(a[2]), int(a[3]))
