"""26쪽 장면(공장 안에서 셔터 쪽을 본 구조, x4/e1/out.png)을 살린 8초 되풀이 영상: 선반 불 · 천장 연기 · 물줄기 · 바닥 빛 · 밖의 경광등 · 작업자가 흔드는 손.
  불은 노란 불꽃 자리만 흘리고 주황 선반 가로대는 그대로 둔다(가로대도 주황이라 색만으로 고르면 함께 출렁인다).   python live_prio.py still | <몇째> <갈래 수>  (낱장 x4/r/)"""
import sys, os, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/x4'); F = np.float32; W, H, N = 1456, 1092, 240; K = W / 1448; TP = 6.2832
I = F(cv2.resize(cv2.imread('../x7/h1/out.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)); Y, X = np.mgrid[0:H, 0:W].astype(F); B, G, R = I[..., 0], I[..., 1], I[..., 2]
bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
def reg(P, b): m = np.zeros((H, W), F); cv2.fillPoly(m, [np.int32(np.array(P) * K)], 1.); return bl(m, b) if b else m
u8 = lambda a: np.uint8(np.clip(a, 0, 255))
# 손 흔드는 팔: 따로 떼어 어깨를 축으로 돌린다
PV = (1088 * K, 428 * K); bx = np.s_[int(290 * K):int(480 * K), int(945 * K):int(1125 * K)]
g = np.full((H, W), cv2.GC_BGD, np.uint8); g[reg([(950, 300), (1016, 300), (1024, 362), (1062, 385), (1098, 400), (1100, 455), (1070, 452), (1015, 405), (980, 378), (952, 366)], 0) > .5] = cv2.GC_PR_FGD
for p, q in (((966, 352), (984, 357)), ((968, 331), (986, 345)), ((975, 319), (991, 340)), ((988, 314), (998, 340)), ((1007, 333), (1006, 352))): cv2.line(g, tuple(int(v * K) for v in p), tuple(int(v * K) for v in q), cv2.GC_FGD, 3)      # 손가락 다섯을 빠뜨리지 않는다
g[reg([(985, 335), (1008, 335), (1016, 372), (1090, 415), (1085, 432), (1012, 385), (985, 360)], 0) > .5] = cv2.GC_FGD; m1, m2 = np.zeros((1, 65)), np.zeros((1, 65)); gb = g[bx].copy(); cv2.grabCut(u8(I)[bx].copy(), gb, None, m1, m2, 6, cv2.GC_INIT_WITH_MASK)
ARM = np.zeros((H, W), F); ARM[bx] = np.isin(gb, (1, 3)); ARM = bl(ARM, .9); hole = np.uint8((cv2.dilate(ARM, np.ones((5, 5))) > .1) & (X < 1078 * K)) * 255; BG = F(cv2.inpaint(u8(I), hole, 5, cv2.INPAINT_TELEA)); PRE = I * ARM[..., None]
def wave(o, t):
    a = 5.2 * np.sin(TP * 6 * t / 8) * (.65 + .35 * np.sin(TP * t / 8)); M = cv2.getRotationMatrix2D(PV, a, 1.); m = cv2.warpAffine(ARM, M, (W, H))[..., None]; c = cv2.warpAffine(PRE, M, (W, H)); return o * (1 - m) + c
# 불
fire = np.clip((G - 118) / 35, 0, 1) * np.clip((R - 212) / 25, 0, 1) * np.clip((R - B - 115) / 40, 0, 1) * reg([(-20, -20), (180, 60), (265, 150), (300, 350), (330, 420), (200, 400), (130, 480), (-20, 480)], 4) * (1 - reg([(195, 340), (300, 340), (330, 480), (140, 480), (150, 415)], 2))
MF = np.clip(bl(cv2.dilate(F(fire), np.ones((5, 5))), 3.2) * 1.45, 0, 1); f2 = bl(np.clip((G - 72) / 60, 0, 1) * np.clip((R - 190) / 40, 0, 1) * np.clip(bl(fire, 5) * 3, 0, 1), .8)[..., None]; IF = I * f2 + F([14, 48, 150]) * (1 - f2)      # 불꽃 사이는 검붉게 두어 결이 남는다
dark = bl(np.clip((125 - (R + G + B) / 3) / 40, 0, 1) * np.clip(1 - np.abs(R - B) / 60, 0, 1), 7); MS = np.clip(dark * 1.4, 0, 1) * reg([(70, -40), (665, -40), (668, 60), (700, 110), (690, 165), (500, 185), (430, 110), (300, 95), (170, 70)], 12) * .9
A0, A1 = np.array([141, 414.]) * K, np.array([-30, 170.]) * K; D = (A1 - A0) / np.hypot(*(A1 - A0)); U = (X - A0[0]) * D[0] + (Y - A0[1]) * D[1]; V = -(X - A0[0]) * D[1] + (Y - A0[1]) * D[0]; Ln = np.hypot(*(A1 - A0)); MJ = np.clip(U / 10, 0, 1) * np.clip(1.25 - np.abs(V) / (7 + .23 * np.maximum(U, 0)), 0, 1)
warm = bl(np.clip((R - B - 10) / 60, 0, 1), 3); bd = np.zeros((H, W), F)
for x0, y0, x1, y1 in ((85, 340, 920, 738), (840, 300, 1448, 795), (0, 500, 85, 670)): bd[int(y0 * K):int(y1 * K), int(x0 * K):int(x1 * K)] = 1
MR = warm * np.clip((Y - 672 * K) / 40, 0, 1) * (1 - bl(bd, 7)); rs = np.random.RandomState(4)
def tile(s):
    n = np.zeros((H, W), F)
    for o in range(3):
        k = rs.randint(-3, 4, (14, 2)); p = rs.rand(14) * TP; a = 1 / (1 + np.abs(k).sum(1))
        for (kx, ky), ph, q in zip(k, p, a): n += q * np.sin(TP * (kx * X + ky * Y) / (s / (o + 1)) + ph) / (o + 1)
    return n / n.std()
T1, T2 = tile(240), tile(240)
def roll(n, v, t): d = v * t % 240; i = int(d); f = d - i; return np.roll(n, -i, 0) * (1 - f) + np.roll(n, -i - 1, 0) * f
def flow(src, m, vx, vy, n, T, jit, t, ph0=0.):
    o = 0
    for q in (0, .5): p = (t * n / 8 + q + ph0) % 1; o = o + (1 - abs(2 * p - 1)) * cv2.remap(src, F(X - m * (vx * (p - .5) + jit * T[0])), F(Y - m * (vy * (p - .5) + jit * T[1])), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o
EMB = rs.rand(40, 6); STR = rs.rand(620, 5)
def dot(o, x, y, r, al, c, wide=.22):
    q = int(r * 5) + 3; x0, y0 = max(0, int(x) - q), max(0, int(y) - q); x1, y1 = min(W, int(x) + q), min(H, int(y) + q)
    if x1 <= x0 or y1 <= y0: return
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(F); d = (gx - x) ** 2 + (gy - y) ** 2; o[y0:y1, x0:x1] += ((np.exp(-d / (r * r)) + wide * np.exp(-d / (r * r * 7)))[..., None] * al) * F(c)
def frame(i):
    t = i / 30; o = wave(BG.copy(), t); a, b = roll(T1, 210, t), roll(T2, 150, t); g_ = .5 + .5 * np.sin(TP * 9 * t / 8) * np.sin(TP * 5 * t / 8 + 1)
    q = flow(I, MS, 44, -14, 3, (a * .2, b * .2), 6, t); o += (q - o) * MS[..., None]
    q = flow(IF, MF, 5, -34, 11, (a, b * .6), 2.6, t); fl = 1 + .13 * np.sin(TP * (9 * t / 8 + X / 700)) * np.sin(TP * 5 * t / 8 + 1) + .10 * a; q = q * fl[..., None]; q[..., 1] = np.minimum(q[..., 1], .62 * q[..., 2] + 1.15 * np.maximum(q[..., 2] - 195, 0)); o += (q - o) * MF[..., None]      # 어두워질 때 녹색이 돌지 않게
    for cx, cy, r, k in ((110, 170, 260, .15), (240, 330, 170, .12)): e = np.exp(-((X - cx * K) ** 2 + (Y - cy * K) ** 2) / (r * K) ** 2) * k * (g_ - .35); o += o * e[..., None] * F([.25, .75, 1.5])
    q = flow(o, MJ, float(D[0]) * 60, float(D[1]) * 60, 22, (a, b), .8, t); o += (q - o) * MJ[..., None]; L = np.zeros((H, W), np.uint8)
    for s, c, d, e, h in STR:
        u = (s + t * (10 + round(6 * h)) / 8) % 1; u2 = max(0, u - .05 - .04 * d); pt = lambda uu: (lambda ss: (int((A0[0] + D[0] * uu * Ln - D[1] * ss) * 16), int((A0[1] + D[1] * uu * Ln + D[0] * ss) * 16)))((3 + .23 * uu * Ln) * (c - .5) * 1.5); cv2.line(L, pt(u2), pt(u), int((70 + 140 * e) * (1 - .5 * u)), 1 + (h > .7), cv2.LINE_AA, 4)
    k = (F(L) / 255 * np.clip(MJ * 1.6, 0, 1))[..., None]; o = o * (1 - k) + F([252, 246, 240]) * k
    q = cv2.remap(o, F(X + MR * 2.6 * np.sin(TP * (Y / 19 - t)) * np.clip((Y - 700) / 300, .25, 1)), Y, cv2.INTER_LINEAR); o += (q - o) * MR[..., None]; o *= (1 + MR * .16 * (g_ - .5))[..., None]
    for j, x in enumerate((678, 705)): dot(o, x * K, 461 * K, 4.5, 1.1 * max(0, np.sin(TP * (12 * t / 8 + j / 2))) ** 2, (70, 60, 255), .35)      # 밖의 경광등
    for s, c, d, e, h, z in EMB: n = 1 + int(2 * e); u = (s + n * t / 8) % 1; x, y = (130, 190) if z < .5 else (235, 300); dot(o, (x + 90 * (c - .5) + 70 * u * (h + .3) + 8 * np.sin(TP * (2 * u + d))) * K, (y - 190 * u) * K, 1.1 + 1.1 * h, np.sin(np.pi * u) ** .7 * .9, (50, 150, 255))
    return u8(o)[:1080]
if __name__ == '__main__':
    os.makedirs('r', exist_ok=True)
    if sys.argv[1] == 'still':
        q = [frame(i) for i in (0, 10, 22, 61)]; cv2.imwrite('st3.jpg', np.vstack([np.hstack([z[0:560, 0:760] for z in q[:2]]), np.hstack([z[0:560, 0:760] for z in q[2:]]), np.hstack([z[280:560, 900:1280] for z in q])]))
    else: a, b = map(int, sys.argv[1:3]); [cv2.imwrite(f'r/{i:04d}.png', frame(i), [16, 1]) for i in range(a * N // b, (a + 1) * N // b)]
