"""26쪽 영상 2판(2026-12-31 사용자 요청): 바깥(24쪽 장면)에서 대원들을 뒤따라 셔터로 파고든다 → 안에서 넓게 본 공장으로 대원들이 달려 들어온다 → 진압대가 자리 잡고 방수 → 구조대가 작업자에게 → 지금의 26쪽 그림에서 8초 되풀이.
  마지막 그림(x4/e1)을 끝 장면으로 두고 사람 없는 배경(x5/empty · outempty) · 물러선 배경(x5/wide) · 달리는 네 자세(x5/<이름>)를 얹었다. 다리만 좌우로 뒤집어 양발 걸음을 만든다.
  python run_prio.py still 초 초 … | <몇째> <갈래 수>     (낱장 x5/o/)"""
import sys, os, cv2, math, numpy as np
cv2.setNumThreads(1); S = '/tmp/claude-0/s/181949613437/scratchpad/'; HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(S + 'x4'); F = np.float32; W, H = 1456, 1080; K = 1456 / 1448
TA, TB, FPS = 3.4, 7.4, 30; SK = 37 / 30; T0 = TA + TB - SK; NF = int(round((T0 + 8) * FPS)); ss = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1)); E = lambda t, a, b: float(ss((t - a) / (b - a)))
def live(f, img, jet):      # 불 · 연기 · 바닥 빛이 흐르는 도구를 다른 그림으로 돌린다
    t = open(os.path.join(HERE, f), encoding='utf8').read().split("if __name__")[0]; base = {'live_prio.py': "'../x7/h1/out.png'", 'live_strat.py': "'s3/out.png'"}[f]; assert base in t; t = t.replace(base, repr(img)).replace('[:1080]', '')
    if not jet: t = t.replace("rs = np.random.RandomState(4)", "MJ = MJ * 0; rs = np.random.RandomState(4)", 1)
    g = {'__name__': 'x', '__file__': f}; exec(t, g); return g
rd = lambda p: F(cv2.imread(p)); fit = lambda a: cv2.resize(a, (1456, 1092), interpolation=cv2.INTER_LANCZOS4)
E1, EM = fit(rd('../x7/h1/out.png')), fit(rd('../x5/empty/out.png')); YY, XX = np.mgrid[0:1092, 0:1456].astype(F); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
def poly(P, b): m = np.zeros((1092, 1456), F); cv2.fillPoly(m, [np.int32(np.array(P) * K)], 1.); return bl(m, b)
D = bl(np.abs(E1 - EM).max(2), 1.5); CREW = poly([(85, 345), (300, 340), (560, 395), (660, 400), (700, 500), (720, 505), (795, 375), (910, 375), (920, 470), (1052, 465), (1052, 545), (925, 560), (915, 735), (660, 735), (560, 730), (380, 735), (85, 705)], 2)
df = np.uint8((D > 26) & (CREW > .5)); df = cv2.morphologyEx(cv2.morphologyEx(df, cv2.MORPH_CLOSE, np.ones((13, 13))), cv2.MORPH_OPEN, np.ones((5, 5))); n, L, st, _ = cv2.connectedComponentsWithStats(df); df = np.isin(L, [i for i in range(1, n) if st[i][4] > 1500]); DF = np.clip(bl(cv2.dilate(np.uint8(df), np.ones((5, 5))), 1.6), 0, 1)
JR = poly([(150, 425), (120, 432), (-20, 340), (-20, 150), (40, 170), (165, 400)], 9); PM = np.clip(bl(cv2.dilate(np.uint8((DF > .1) | (JR > .3)), np.ones((21, 21))), 7), 0, 1)[..., None]      # 사람 · 물줄기 자리만 빈 배경으로
os.makedirs('../x5/tmp', exist_ok=True); P_ = '../x5/tmp/plate_%d.png' % os.getpid(); cv2.imwrite(P_, np.uint8(np.clip(E1 * (1 - PM) + EM * PM, 0, 255)))
PL, EL, OUT = live('live_prio.py', P_, 0), live('live_prio.py', '../x7/h1/out.png', 1), live('live_strat.py', '../x7/out/out.png', 0); os.remove(P_); MH = DF * (XX < 469 * K); MJ = np.clip(EL['MJ'] * 1.5 + JR * .9, 0, 1)
# 물러선 배경: 가운데가 E1 과 겹치게 맞춘다
WI = rd('../x5/wide/out.png'); o_ = cv2.ORB_create(4000); a8, b8 = np.uint8(E1), np.uint8(cv2.resize(WI[300:870, 344:1104], None, fx=1.9, fy=1.9)); k1, d1 = o_.detectAndCompute(a8, None); k2, d2 = o_.detectAndCompute(b8, None); mt = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, True).match(d2, d1), key=lambda m: m.distance)[:900]
A2, inl = cv2.estimateAffinePartial2D(F([k2[m.queryIdx].pt for m in mt]), F([k1[m.trainIdx].pt for m in mt]), ransacReprojThreshold=4); WM = A2 @ np.float64([[1.9, 0, -344 * 1.9], [0, 1.9, -300 * 1.9], [0, 0, 1]])      # wide → 화면 K 좌표
WJ = WI.copy(); WI = rd('../x5/wide2/out.png'); wJ = np.zeros(WI.shape[:2], F); cv2.fillPoly(wJ, [np.int32([(150, 350), (260, 360), (425, 500), (410, 535), (330, 480), (200, 420)])], 1.); wJ = np.clip(cv2.GaussianBlur(wJ, (0, 0), 12) * np.clip((WJ.min(2) - 95) / 60, 0, 1), 0, 1); wJ = cv2.GaussianBlur(wJ, (0, 0), 3)[..., None]      # WJ = 물줄기가 그려진 판, 방수 뒤에만 비친다
wR, wG, wB = WI[..., 2], WI[..., 1], WI[..., 0]; wf = np.clip((wG - 105) / 40, 0, 1) * np.clip((wR - 200) / 30, 0, 1) * np.clip((wR - wB - 105) / 40, 0, 1); wf[600:] = 0; wf[:, 520:] = 0; MW = np.clip(cv2.GaussianBlur(cv2.dilate(wf, np.ones((5, 5))), (0, 0), 3) * 1.4, 0, 1); f2 = cv2.GaussianBlur(np.clip((wG - 70) / 60, 0, 1) * np.clip((wR - 185) / 40, 0, 1) * np.clip(cv2.GaussianBlur(wf, (0, 0), 5) * 3, 0, 1), (0, 0), .8)[..., None]; WF = WI * f2 + F([14, 48, 150]) * (1 - f2); wY, wX = np.mgrid[0:WI.shape[0], 0:WI.shape[1]].astype(F)
def wide(t, jet=0.):
    o = 0
    for q in (0, .5): p = (t * 1.4 + q) % 1; d = p - .5; o = o + (1 - abs(2 * p - 1)) * cv2.remap(WF, F(wX - MW * (3 * d + 2 * np.sin(wY / 17 + t * 9))), F(wY + MW * 26 * d), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    o = WI + (o * (1 + .10 * np.sin(t * 11 + 1) * np.sin(t * 7)) - WI) * MW[..., None]; return o + (WJ - o) * wJ * jet if jet > 0 else o
FE = np.clip(np.minimum(np.minimum(XX, 1456 - XX), np.minimum(YY, 1092 - YY)) / 70, 0, 1); FE = FE * FE * (3 - 2 * FE)
# 달리는 조각
def cut(n):
    a = rd('../x7/%s/out.png' % n); b, g, r = a[..., 0].copy(), a[..., 1], a[..., 2].copy(); mn = np.minimum(r, b) - g; k = np.clip((mn - 40) / 130, 0, 1); al = cv2.GaussianBlur(cv2.erode(1 - k, np.ones((3, 3))), (0, 0), .7); sp = np.maximum(mn, 0) * (mn > 12); a[..., 0] -= sp; a[..., 2] -= sp * .6 * (k > 0)
    N, L, st, _ = cv2.connectedComponentsWithStats(np.uint8(al > .5)); I = sorted([i for i in range(1, N) if st[i][4] > 9000], key=lambda i: st[i][0])[:4]; T = min(st[i][1] for i in I); Bt = max(st[i][1] + st[i][3] for i in I); out = []
    for i in I:
        x, y, w, h = st[i][:4]; q = cv2.dilate(np.uint8(L == i), np.ones((7, 7))); col = L[y + int(h * .08):y + int(h * .42), x:x + w] == i; x0 = x + int(np.average(np.arange(w), weights=col.sum(0))) - 240; c = np.zeros((Bt - T + 12, 480, 4), F); s0, s1 = max(0, x0), min(a.shape[1], x0 + 480); m = (al * q)[..., None]; z = np.dstack([np.clip(a, 0, 255) * m, 255 * m])[T - 4:Bt + 8, s0:s1]; c[:z.shape[0], s0 - x0:s0 - x0 + z.shape[1]] = z; out.append(c)
    return out
def cycle(n, w=.50):      # 네 자세 + 반대쪽 발 네 자세. 로프를 든 대원은 뒤집으면 로프 · 다리가 찢겨 반대쪽을 따로 그렸다(<이름>m)
    P = cut(n)
    if os.path.exists('../x7/%sm/out.png' % n): M = cut(n + 'm'); h = max(P[0].shape[0], M[0].shape[0]); return [np.vstack([a, np.zeros((h - a.shape[0], 480, 4), F)]) for a in P + M]
    w = dict(rback=.535, tra=.515).get(n, w); h = P[0].shape[0]; Y, X = np.mgrid[0:h, 0:480].astype(F); o = []
    for A in P:
        row = A[int(h * (w - .02)):int(h * (w + .02)), 90:390, 3].sum(0); RP = np.zeros((h, 480, 1), F)
        if n in ('rback', 'tra'):      # 로프는 오른손에 그대로 두고 다리만 뒤집는다. 로프 = 초록이 빨강의 절반 아래(방화복은 0.6쯤)
            al = np.maximum(A[..., 3], 1) / 255; q = np.uint8((A[..., 2] / al > 130) & (A[..., 1] < .50 * A[..., 2]) & (Y > .42 * h) & (Y < .80 * h) & (X > 285) & (A[..., 3] > 60)); q = cv2.morphologyEx(cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((11, 11))); nn, LL, ss_, _ = cv2.connectedComponentsWithStats(q); q = np.isin(LL, [i for i in range(1, nn) if ss_[i][4] > 300]); RP = np.clip(bl(cv2.dilate(np.uint8(q), np.ones((5, 5))), 1), 0, 1)[..., None]
        leg = A * (1 - RP); nn, LL, ss_, _ = cv2.connectedComponentsWithStats(np.uint8((leg[..., 3] > 25) & (Y > h * (w - .01)))); leg = leg * np.where((LL > 0) & (ss_[LL, 4] < 1500), 0, 1)[..., None]; row = leg[int(h * (w + .0)):int(h * (w + .04)), 90:390, 3].sum(0); c = 90 + (np.arange(300) * row).sum() / row.sum(); m = np.clip((Y - h * w) / 8 + .5, 0, 1)[..., None]; q = A * (1 - m) + cv2.warpAffine(leg, np.float64([[-1, 0, 2 * c], [0, 1, 0]]), (480, h)) * m; rp = A * RP * m; o.append(q * (1 - rp[..., 3:] / 255) + rp)
    return P + o
SP = {n: cycle(n) for n in ('hose1', 'hose2', 'res1', 'res2', 'bback', 'rback')}; HG = {n: np.where(SP[n][0][..., 3].max(1) > 128)[0].ptp() if hasattr(np.ndarray, 'ptp') else np.ptp(np.where(SP[n][0][..., 3].max(1) > 128)[0]) for n in SP}
def put(o, n, ph, x, y, h, al=1., dim=1., sq=1.):      # 발 (x, y), 선 키 h. 젖은 바닥에 비친 모습과 그림자
    A = SP[n][int(ph * 8) % 8]; s = h / HG[n]; b = A.shape[0] - 8; R = int(.34 * h); cv2_e = lambda r1, r2, a: None
    x0, x1, y0, y1 = int(x - R), int(x + R), int(y - .12 * h), int(y + .12 * h); x0, x1, y0, y1 = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if x1 > x0 and y1 > y0: gy, gx = np.mgrid[y0:y1, x0:x1].astype(F); o[y0:y1, x0:x1] *= (1 - .55 * al * np.exp(-((gx - x) / (.15 * h)) ** 2 - ((gy - y) / (.030 * h)) ** 2))[..., None]
    for M, a in ((np.float64([[s, 0, x - s * 240], [0, -s * .8, y + s * .8 * b]]), .06), (np.float64([[s, 0, x - s * 240], [0, s * sq, y - s * sq * b]]), 1.)):
        t = cv2.warpAffine(A, M, (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR); m = t[..., 3:] / 255 * a * al; o *= 1 - m; o += t[..., :3] * F([.98, 1.04, 1.04]) * dim * a * al
def tube(o, P, wd):      # 호스: 점마다 굵기
    P = np.array(P, float); u = np.linspace(0, 1, 120); k = len(P) - 1; i = np.minimum((u * k).astype(int), k - 1); t = (u * k - i)[:, None]; p = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]; q = .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3); w = np.interp(u, np.linspace(0, 1, k + 1), wd)
    for of, wm, col, al in ((.32, 1.15, (12, 14, 18), .5), (0, 1., (88, 106, 134), 1), (-.10, .72, (140, 162, 192), 1), (-.22, .30, (186, 206, 230), 1)):
        m = np.zeros((H, W), np.uint8)
        for j in range(119): cv2.line(m, tuple(np.int32((q[j] + (0, of * w[j])) * 16)), tuple(np.int32((q[j + 1] + (0, of * w[j + 1])) * 16)), 255, max(1, int(round(wm * w[j]))), cv2.LINE_AA, 4)
        m = F(m)[..., None] / 255 * al; o *= 1 - m; o += F(col) * m
rs = np.random.RandomState(9); SM = sum(cv2.resize(F(rs.rand(5 * k, 7 * k)), (W, H), interpolation=cv2.INTER_CUBIC) / k ** .8 for k in (1, 2, 4, 8, 16)); SM = (SM - SM.min()) / np.ptp(SM)
def smoke(o, k, t):      # 문 안 연기를 지나는 순간
    if k <= 0: return o
    z = 1 + .8 * t; n = cv2.warpAffine(SM, np.float64([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H), borderMode=cv2.BORDER_REFLECT); a = np.clip(k * 1.75 - n * .75, 0, 1)[..., None]; return o * (1 - a) + (F([26, 24, 27]) + F([22, 30, 52]) * n[..., None]) * a
CX, HZ = 775 * K, 455 * K
def shotA(t):      # 바깥: 대원들을 뒤따라 셔터로
    i = int(round(t * FPS)); b = OUT['frame'](i % 240).astype(F); z = 1.0 + .46 * t + 1.5 * max(0, (t - 2.1) / (TA - 2.1)) ** 2; cx, cy = 728 + (CX - 10 - 728) * E(t, 0, 1.9), 540 + (468 * K - 540) * E(t, 0, 1.9); jy = 3.2 * np.sin(t * 2 * np.pi * 2.6) * min(1, t * 2); M = np.float64([[z, 0, 728 - z * cx], [0, z, 540 - z * cy + jy]]); o = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); Q = lambda x, y: (z * x + M[0, 2], z * y + M[1, 2]); L = []
    C_ = 525 * K; G = lambda Z, X: Q(X * C_ / Z + CX, HZ + C_ / Z)
    # 안에서 진압대는 불 쪽(밖에서 보면 오른쪽), 구조대는 작업자 쪽(왼쪽) — 들어갈 때부터 그 자리로 뛴다
    for n, Z0, X, ph, v in (('bback', 2.44, .46, 0, 1.06), ('bback', 2.16, .98, .37, .98), ('rback', 2.32, -.12, .62, 1.06), ('rback', 2.04, -.62, .15, .96)): Z = Z0 + v * t; q = C_ / Z; L.append((Z, n, X * (1 - .30 * E(t, .6, 2.8)), 1.66 * q * z, ph + t * 1.55))
    L.sort(reverse=True); man = [l for l in L if l[1] == 'bback']; far, near = man; wd = lambda Z: .050 * 1.66 * C_ / Z * z
    def hip(l, dx, dy): p = G(l[0], l[2]); return p[0] + dx * l[3], p[1] - dy * l[3]
    for l in L:
        Z, n, x, h, ph = l; X, Y = G(Z, x)
        if l is near:      # 수관은 오른쪽 옆구리에 끼고, 몸 뒤 바닥으로 끌려온다(몸을 가리지 않는다)
            s = .012 * h * math.sin(6.2832 * ph * 2); a, b = hip(far, .11, .46), hip(near, .10, .47); tube(o, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .05 * h + s), b], [wd(far[0]), wd((far[0] + Z) / 2), wd(Z)])
            # 옆구리 → 무릎 뒤 → 바닥: 높이를 차츰 낮춰 꺾이지 않게 하고, 통제선 고깔 왼쪽으로 지나간다
            pz = [1., .965, .92, .865, .80, .70, .59, .48, .38, .29, .21, .15]; ht = [.47, .40, .27, .13, .035, 0, 0, 0, 0, 0, 0, 0]
            px = [x + .10, x + .20, x + .235, x + .225, x + .19]; u = np.linspace(0, 1, 7); px += list((x + .13) * (1 - u) + .02 * u + .07 * np.sin(5.2 * u))
            P = [(G(Z * a, q)[0], G(Z * a, q)[1] - c * h / a + (s if 0 < k < 4 else 0)) for k, (a, q, c) in enumerate(zip(pz, px, ht))]
            tube(o, P, [wd(Z * a) for a in pz])
        put(o, n, ph, X, Y, h, min(1, max(.0, (8.6 - Z) / 1.2)), .55 + .45 * max(0, 1 - .035 * max(0, Z - 3.4) ** 1.4))
    return smoke(o * (1 - .35 * E(t, 2.5, TA)), E(t, 2.55, TA), t - 2.5)
HB = 432 * K; FD = 507 * K; DX = 712 * K      # 안쪽: 눈높이, 문턱
RUN = (('hose1', -.25, 3.55, 212, 690, 0.), ('hose2', .0, 3.75, 384, 697, .4), ('res2', .45, 4.9, 578, 695, .15), ('res1', .20, 4.75, 800, 722, .6))
HOSE = [(466, 668, 17), (482, 640, 15), (489, 606, 12), (478, 586, 11), (492, 566, 9), (540, 536, 7), (604, 514, 4)]      # 자리 잡은 뒤의 수관 길(그림 좌표 x, y, 굵기) — 그림이 나오는 동안 이어 준다
def pos(t, a, b, fx, fy):      # 깊이로 고르게 달려와 끝에서 멈춘다
    u = np.clip((t - a) / (b - a), 0, 1); u = u if u < .8 else .8 + .2 * (1 - (1 - (u - .8) / .2) ** 1.6); q0, q1 = 118 * K, fy * K - HB; q = 1 / ((1 - u) / q0 + u / q1); s = ss(u * 1.05); dx = (662 if fy in (690, 697) else 752) * K; return dx + (fx * K - dx) * (q - q0) / (q1 - q0) * (.55 + .45 * s), HB + q, 1.68 * q
def shotB(t, i0):
    i = int(round((t - TB) * FPS)) % 240; z = .74 + .26 * E(t, 1.5, 6.9); cy = 470 + 70 * E(t, 1.5, 6.9); k = 1 - E(t, 4.5, 6.8); jx, jy = 2.4 * k * np.sin(t * 5.1), 2.4 * k * np.sin(t * 6.7 + 1); M = np.float64([[z, 0, 728 - z * 728 + jx], [0, z, 540 - z * cy + jy]]); f = cv2.INTER_AREA if z < .98 else cv2.INTER_LINEAR; wa = lambda a, bm=cv2.BORDER_CONSTANT: cv2.warpAffine(a, M, (W, H), flags=f, borderMode=bm); Q = lambda x, y: (z * x + M[0, 2], z * y + M[1, 2])
    pl, el = PL['frame'](i).astype(F), EL['frame'](i).astype(F); hs = E(t, 3.62, 3.78); rs_ = E(t, 4.95, 5.11); al_ = E(t, 5.25, 5.7); fr = np.clip((E(t, 4.05, 4.5) * 1.25 * EL['Ln'] - EL['U']) / 40, 0, 1) * (t > 4.05); m = MH * E(t, 3.60, 3.68) * (1 - np.clip(MJ * 2.2, 0, 1) * (1 - fr))      # 물이 나오기 전에는 관창 끝 물줄기를 감춘다
    m = np.float32(m); mj = np.clip(MJ * fr, 0, 1); m = np.maximum(np.maximum(m, mj), np.maximum(DF * (XX >= 469 * K) * E(t, 4.93, 5.01), al_))[..., None]; c = pl * (1 - m) + el * m
    if z < .999: MM = M @ np.vstack([WM, [0, 0, 1]]); g = E(t, 6.3, 6.9); w = cv2.warpAffine(wide(t, E(t, 4.42, 4.75)), MM, (W, H), flags=cv2.INTER_AREA if MM[0, 0] < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); a = wa(FE)[..., None]; o = w * (1 - a) + wa(c, cv2.BORDER_REPLICATE) * a
    else: o = c[:H].copy()
    X = {n: pos(t, a, b, fx, fy) for n, a, b, fx, fy, ph in RUN}
    if t > RUN[0][1] and rs_ < 1:      # 호스: 뛰는 동안은 손에서 문까지, 자리 잡으면 그림 속 길 그대로
        # 수관은 대원 뒤로 끌려온다: 관창 → 몸 뒤 → 둘째 대원 옆구리 → 등 뒤 바닥 → 불 쪽 선반을 따라 문 왼쪽 끝. 대원보다 먼저 그려 몸을 가리지 않고, 구조대 길과 겹치지 않는다
        hw = lambda y: max(1.2, .062 * 1.68 * (y - HB) * z); sw = .012 * math.sin(t * 19)
        if hs < .5:
            x1, y1, h1 = X['hose1']; x2, y2, h2 = X['hose2']; r2 = t > RUN[1][1]; P = [(x1 - .06 * h1, y1 - .46 * h1), (x1 + .10 * h1, y1 - .42 * h1)]; w_ = [.056 * h1 * z] * 2
            k_ = np.clip((606 * K - x2) / (.42 * h2), .30, .80)      # 문 가까이에서는 뒤로 끌리는 폭을 줄인다
            if r2: P += [((x1 + x2) / 2, ((y1 - .38 * h1) + (y2 - .40 * h2)) / 2 + sw * h2), (x2 + .02 * h2, y2 - .44 * h2), (x2 + .15 * h2 * k_, y2 - .375 * h2), (x2 + .26 * h2 * k_, y2 - .27 * h2), (x2 + .37 * h2 * k_, y2 - .205 * h2)]; w_ += [.054 * h2 * z] * 4 + [.050 * h2 * z]
            else: P += [(x1 + .20 * h1, y1 - .2 * h1), (x1 + .24 * h1, y1 - .075 * h1)]; w_ += [.056 * h1 * z] * 2
            e = P[-1]; U = (.30, .55, .78, 1.); DL = 604 * K; P += [(e[0] + (DL - e[0]) * u + 9 * math.sin(6.28 * u) * (1 - u), e[1] + (512 * K - e[1]) * (1 - (1 - u) ** 1.25)) for u in U]; w_ += [min(w_[-1], hw(p[1])) for p in P[-4:]]; tube(o, [Q(*p) for p in P], w_)
        elif rs_ < 1: o2 = o.copy(); tube(o2, [Q(x * K, y * K) for x, y, _ in HOSE], [q * z for *_, q in HOSE]); o = o * rs_ + o2 * (1 - rs_)
    for n, a, b, fx, fy, ph in sorted(RUN, key=lambda r: X[r[0]][1]):
        g = 1 - (hs if n[0] == 'h' else rs_)
        if t <= a or g <= 0: continue
        x, y, h = X[n]; sx, sy = Q(x, y); s_ = np.clip((b - t) / .5, 0, 1); put(o, n, ph + (min(t, b) - a) * 1.5, sx, sy, h * z, g * min(1, (t - a) * 6), .62 + .38 * min(1, (y - FD) / (150 * K)), 1 - .30 * (1 - g))
    if 4.2 < t < 6.2:      # 물이 닿는 순간의 김
        for j in range(6): p = (t * 1.3 + j / 6) % 1; x, y = Q((20 + 45 * j % 110) * K, (235 - 120 * p) * K); r = (30 + 70 * p) * z; gy, gx = np.mgrid[0:H, 0:int(460 * z) + 60].astype(F); o[:, :gx.shape[1]] += (F([225, 220, 216]) - o[:, :gx.shape[1]]) * (np.exp(-((gx - x) ** 2 + (gy - y) ** 2) / r ** 2) * .30 * (1 - p) * min(1, (t - 4.2) * 3) * (1 - E(t, 5.6, 6.2)))[..., None]
    t -= SK; return smoke(o, 1 - E(t, 0, .7), .9 - t) if t < .7 else o
def frame(n):
    t = n / FPS
    if t < TA: o = shotA(t)
    elif t < T0: o = shotB(t - TA + SK, n)      # 안쪽 장면은 앞 1.2초를 건너뛰어 대원이 이미 가까이 와 있는 때부터
    else: return EL['frame'](n - int(round(T0 * FPS)))[:H]
    return np.uint8(np.clip(o, 0, 255))
if __name__ == '__main__':
    os.makedirs('../x5/o', exist_ok=True)
    if sys.argv[1] == 'still':
        q = [cv2.resize(frame(int(float(t) * FPS)), (728, 540), interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]; q += [q[0] * 0] * (-len(q) % 3); cv2.imwrite('../out/k.jpg', np.vstack([np.hstack(q[k:k + 3]) for k in range(0, len(q), 3)]), [1, 92]); print('맞춤', A2.round(3).tolist(), int(inl.sum()), NF)
    else:
        a, b = map(int, sys.argv[1:3])
        for n in range(a, NF, b):      # 셋째 값이 있으면 그 장부터
            if len(sys.argv) > 3 and n < int(sys.argv[3]): continue
            if os.path.exists(f'../x5/o/{n:04d}.png'): continue
            if n >= round(T0 * FPS): import shutil; shutil.copy('r/%04d.png' % (n - round(T0 * FPS)), f'../x5/o/{n:04d}.png')      # 되풀이 구간은 live_prio.py 낱장 그대로
            else: cv2.imwrite(f'../x5/o/{n:04d}.png', frame(n), [16, 1])
