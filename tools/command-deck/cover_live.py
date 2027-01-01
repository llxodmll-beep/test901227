"""표지(2쪽) 움직이는 그림(2027-01-02 사용자 요청): 불 · 연기 · 물줄기 · 경광등 · 바닥 빛 + 공장을 도는 드론 + 그 드론 자리에서 본 모니터 영상(같은 각도). 16초(24장/초 · 384장) 이음매 없는 되풀이.
  바탕 cv/base.png · 드론 시점 cv/orb/f · 드론 모형 cv/dr/f.   python cover_live.py still 번호… | 처음 간격   → cv/o/%04d.png"""
import sys, os, json, math, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/cv'); F = np.float32; W, H, N, FPS = 1920, 1080, 384, 24
SH = int(os.environ.get('SH', -58)); J = F(cv2.imread(os.environ.get('BASE', 'base.png')))      # SH = 뒤쪽 사다리를 왼쪽으로 옮긴 만큼(cover_boom.py)
Y, X = np.mgrid[0:H, 0:W].astype(F); B, G, R = J[..., 0], J[..., 1], J[..., 2]
RL = np.array([(0, 297), (1060, 297), (1100, 299), (1190, 307), (1215, 307), (1260, 304), (1300, 298), (1340, 295), (1370, 290), (1390, 280), (1410, 271), (1435, 268), (1460, 276), (1475, 283), (1500, 290), (1530, 299), (1560, 304), (1605, 307), (1630, 311), (1655, 307), (1690, 310), (1740, 314), (1800, 321), (1900, 341), (1920, 345)], F)
yr = np.interp(np.arange(W), RL[:, 0], RL[:, 1]).astype(F)
def pl(P, w, bl=1.2): m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.int32(P)], False, 255, w, cv2.LINE_AA); return cv2.GaussianBlur(F(m) / 255, (0, 0), bl)
def pg(P, bl=1.2): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); return cv2.GaussianBlur(F(m) / 255, (0, 0), bl)
# 붐 · 바스켓 · 사다리는 제자리
BO = np.maximum.reduce([pl([(1289 + SH, 262), (1302 + SH, 165)] if not SH else [(1278 + SH, 325), (1302 + SH, 165)], 30), pl([(1302 + SH, 163), (1372 + SH, 127)], 22), pg([(1366 + SH, 102), (1410 + SH, 102), (1410 + SH, 138), (1366 + SH, 138)]), pg([(1040, 220), (1083, 220), (1083, 258), (1040, 258)]), pl([(1530, 400), (1655, 275)], 42), pg([(1640, 244), (1688, 244), (1688, 286), (1640, 286)])])
# 물줄기 셋: 관창 → 떨어지는 곳
JET = [((1082, 237), (1160, 240), (1252, 303), 7, 44), ((1406 + SH, 130), (1470 + SH, 160), (1556 + SH, 268), 7, 74), ((1650, 250), (1560, 250), (1478, 322), 8, 50)]
JM, JU = np.zeros((H, W), F), np.zeros((H, W), F)
for a, b, c, w0, w1 in JET:
    a, b, c = map(lambda p: np.array(p, float), (a, b, c)); L = 0; pr = a
    for t in np.linspace(0, 1, 90):
        p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c; L += np.hypot(*(p - pr)); pr = p; r = (w0 + (w1 - w0) * t) * .62; y0, y1, x0, x1 = int(p[1] - r - 2), int(p[1] + r + 3), int(p[0] - r - 2), int(p[0] + r + 3); D = np.hypot(X[y0:y1, x0:x1] - p[0], Y[y0:y1, x0:x1] - p[1]); k = np.clip(1.25 - D / r, 0, 1); q = k > JM[y0:y1, x0:x1]; JU[y0:y1, x0:x1][q] = L; JM[y0:y1, x0:x1] = np.maximum(JM[y0:y1, x0:x1], k)
JW = cv2.GaussianBlur(F(JM > 0), (0, 0), 3) + 1e-4; JU = cv2.GaussianBlur(JU * (JM > 0), (0, 0), 3) / JW; JG = np.hypot(cv2.Sobel(JU, -1, 1, 0, ksize=3) / 8, cv2.Sobel(JU, -1, 0, 1, ksize=3) / 8); JG = cv2.GaussianBlur(np.clip(2.6 - JG * 1.5, 0, 1), (0, 0), 4) ** 2; JA = np.clip((np.minimum(np.minimum(R, G), B) - 62) / 95, 0, 1) * np.clip(JM * 1.8, 0, 1) * (1 - np.clip(BO * (1 - F((Y > 250) & (X > 1180) & (X < 1262)) * (SH != 0)) * 1.2, 0, 1)); JA = cv2.GaussianBlur(JA, (0, 0), .6)
# 불 · 연기 바탕: 붐과 물줄기를 지우고 지붕선 아래는 위를 접어 채운다
ym = np.where(Y > yr - 3, 2 * (yr - 3) - Y, Y); rf = lambda I: cv2.remap(I, X, F(np.clip(ym, 0, H)), cv2.INTER_LINEAR); mk = F((cv2.dilate(np.maximum(BO, np.clip(JA * 3, 0, 1)), np.ones((5, 5))) > .15) & (X > 1000)); S0 = F(cv2.inpaint(np.uint8(rf(J)), np.uint8(rf(mk) > .05) * np.uint8(Y < 420) * 255, 6, cv2.INPAINT_TELEA)); y9 = 352; SK = F([46, 2, 1]); b0, g0, r0 = S0[..., 0], S0[..., 1], S0[..., 2]

if SH and os.path.exists('base_bg.png'): S0 = F(cv2.imread('base_bg.png')); c0 = cv2.GaussianBlur(cv2.dilate(np.maximum(pg([(1632, 240), (1692, 240), (1692, 292), (1632, 292)]), pl([(1560, 370), (1655, 275)], 46)), np.ones((7, 7))), (0, 0), 3)[..., None]; c0 = np.clip(c0 * 1.3, 0, 1); S0 = S0 * (1 - c0) + cv2.warpAffine(S0, F([[1, 0, -84], [0, 1, -3]]), (W, H)) * c0; S0 = F(cv2.remap(S0, X, F(np.clip(ym, 0, H)), cv2.INTER_LINEAR)); b0, g0, r0 = S0[..., 0], S0[..., 1], S0[..., 2]      # 사다리 · 물줄기가 없는 새 불 · 연기
S0[:, :1085] = J[:, :1085]; hot = np.clip((r0 - b0 - 60) / 70, 0, 1) * np.clip((r0 - 120) / 60, 0, 1); HM = np.clip(cv2.GaussianBlur(cv2.dilate(hot, np.ones((9, 9))), (0, 0), 9) * 1.5, 0, 1); big = cv2.GaussianBlur(hot, (0, 0), 12); HM *= np.clip(big * 5, 0, 1)
smk = np.clip((np.minimum(r0, g0) - 9) / 22, 0, 1); smk = cv2.GaussianBlur(cv2.morphologyEx(smk, cv2.MORPH_CLOSE, np.ones((45, 45))), (0, 0), 7); smk[:, :1090] = 0; smk *= np.clip((X - 1090) / 50, 0, 1)
SM_ = np.clip(cv2.GaussianBlur(cv2.dilate(smk, np.ones((21, 21))), (0, 0), 14), 0, 1) * np.clip((X - 1092) / 40, 0, 1); HM *= np.clip((X - 1092) / 30, 0, 1)
rs = np.random.RandomState(3)
def tile(s, k=5):      # 양쪽이 이어지는 결(1024 네모)
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        f = s * 2 ** o
        for _ in range(7): a, b = rs.randint(-f, f + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = tile(3), tile(3), tile(9, 3)
def warm(I, m): return I * np.dstack([np.where(m < 1, m ** 2.2, m), np.where(m < 1, m ** 1.5, m), m])      # 어두워질 때 붉은 쪽으로(푸르스름해지지 않게)
def smp(T, u, v, sc): return cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR)
Q = 4; yq, xq = np.mgrid[0:(y9 + Q) // Q, 0:W // Q].astype(F); yq *= Q; xq *= Q
def eddy(t, L):      # 기류: 위로 흐르는 소용돌이(퍼텐셜의 회전). L = [(결, 크기 px, 세기 px/s, 오르는 빠르기 px/s)]
    u = v = 0
    for T, sc, am, vs in L:
        p = smp(T, xq, yq + vs * t, sc); gx = cv2.Sobel(p, -1, 1, 0, ksize=3) / 8; gy = cv2.Sobel(p, -1, 0, 1, ksize=3) / 8; k = am * sc / Q * .055; u = u + gy * k; v = v - gx * k
    return u, v
def flow(t, T, vel, n):      # 지금 자리에서 기준 시각까지 기류를 거슬러(또는 앞서) 따라가 그림을 읽는다. 두 갈래를 번갈아 섞음
    o = 0; sm_ = lambda a: a * a * (3 - 2 * a)
    for k in (0, .5):
        tk = T * (math.floor(t / T - k + .5) + k); w = sm_(max(0, 1 - 2 * abs(t - tk) / T))
        if w < .004: continue
        mx, my = xq.copy(), yq.copy(); dt = (tk - t) / n
        for s in range(n):
            u, v = vel(t + dt * (s + .5)); g = lambda q: cv2.remap(F(q), mx / Q, my / Q, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); mx = F(mx + g(u) * dt); my = F(my + g(v) * dt)
        up = lambda q: cv2.resize(q, (W, q.shape[0] * Q), interpolation=cv2.INTER_LINEAR)[:y9]; dx, dy = up(mx - xq), up(my - yq)
        o = o + cv2.remap(S0, X[:y9] + dx, Y[:y9] + dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) * w
    return np.clip(o, 0, 255)
hq = np.clip((F(np.interp(xq[0], np.arange(W), yr))[None] - yq) / 90, 0, 1)      # 지붕에서 높을수록 빨리
LF = [(T1, 120., 27, 120), (T2, 60., 7, 120)]; LS = [(T2, 240., 5, 15.), (T1, 120., 2., 15.)]
def vf(t): u, v = eddy(t, LF); return (24 + u) * (.45 + .75 * hq), (-118 * (.38 + .8 * hq) + v * (.5 + .6 * hq))
def vs_(t): u, v = eddy(t, LS); return 15 + u, -13 + v
def red(I): q = I[..., 2] / 255; I[..., 1] = np.minimum(I[..., 1], I[..., 2] * (.30 + .58 * q ** 2.2)); I[..., 0] = np.minimum(I[..., 0], np.maximum(I[..., 1] * .75, 20 * q)); return I      # 불빛은 붉은색 → 주황 → 노랑으로만
# 바닥 빛
ex = np.zeros((H, W), F)
for x0, y0, x1, y1 in ((560, 450, 698, 785), (660, 585, 945, 855), (985, 370, 1285, 920), (1240, 500, 1500, 940), (1550, 535, 1842, 830)): ex[y0:y1, x0:x1] = 1
FW = cv2.GaussianBlur(np.clip((R - B - 12) / 50, 0, 1), (0, 0), 2) * np.clip((Y - 532) / 14, 0, 1) * (1 - cv2.GaussianBlur(ex, (0, 0), 7))
WIN = np.maximum(pg([(1305, 380), (1388, 380), (1388, 474), (1305, 474)], 3), pg([(1696, 350), (1824, 352), (1824, 382), (1696, 382)], 3)) * np.clip((R - 120) / 60, 0, 1) * (1 - BO)
BEA = [((752, 406), 30, 0), ((1004, 427), 24, .5), ((1452, 418), 26, .25), ((1592, 429), 24, .75), ((1693, 422), 26, .4)]
# 모니터
gm = F((G > 120) & (B < .62 * G) & (R < .62 * G) & (X > 1240) & (X < 1500) & (Y > 500) & (Y < 700)); gm = cv2.morphologyEx(gm, cv2.MORPH_CLOSE, np.ones((5, 5))); gm = cv2.dilate(gm, np.ones((3, 3))); ys, xs = np.where(gm > 0); mx0, mx1, my0, my1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; GA = cv2.GaussianBlur(gm, (0, 0), .8)[my0 - 2:my1 + 2, mx0 - 2:mx1 + 2, None]
c_ = np.uint8(gm) * 255; qd = cv2.boxPoints(cv2.minAreaRect(cv2.findNonZero(c_))); print('모니터', mx0, mx1, my0, my1) if __name__ == '__main__' else 0
def corner(sx, sy): k = np.argmax(sx * xs + sy * ys); return (xs[k] - mx0 + 2., ys[k] - my0 + 2.)
Q4 = F([corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)]); cn = Q4.mean(0); Q4 = cn + (Q4 - cn) * 1.035
C = json.load(open('orb/f/cam.json')); OW, OH, OF = C['W'], C['H'], C['f']; M_ = np.array(C['cam']); TG = dict(A=(7.5, -1, 8.6), B=(-4, 1, 8.8), C=(3, 2, 8.8))
rp = np.random.RandomState(8); HL = ((-2., 1., 3.2), (6., -1., 2.9), (13.5, .5, 2.))
FP = [(HL[k % 3], rp.uniform(0, 6.28), rp.rand() ** .5, [24, 32, 48][rp.randint(3)], rp.randint(999), rp.uniform(.7, 1.3), rp.randint(4)) for k in range(150)]
SP = [(HL[k % 3], rp.uniform(0, 6.28), rp.rand() ** .5, [128, 192][rp.randint(2)], rp.randint(999), rp.uniform(.8, 1.25), rp.randint(4)) for k in range(130)]
yy, xx = np.mgrid[-1:1:64j, -1:1:64j]; PF = []
for k in range(4): n = cv2.resize(rs.standard_normal((7, 7)).astype(F), (64, 64), interpolation=cv2.INTER_CUBIC); PF.append(F(np.clip(1.15 - np.hypot(xx, yy) * 1.15 + n * .22 * np.clip(1 - np.hypot(xx, yy), 0, 1) * 1.6, 0, 1) ** 1.2 * np.clip((1 - np.hypot(xx, yy)) * 4, 0, 1)))
def prj(m, p): q = m[:3, :3] @ np.asarray(p, float) + m[:3, 3]; return OW / 2 + OF * q[0] / -q[2], OH / 2 - OF * q[1] / -q[2], OF / -q[2]
def puff(I, x, y, r, c, a, k, add=0):
    d = int(max(4, 2 * r)); x0, y0 = int(x - d / 2), int(y - d / 2); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(OW, x0 + d), min(OH, y0 + d)
    if a1 <= a0 or b1 <= b0: return
    s = cv2.resize(PF[k], (d, d), interpolation=cv2.INTER_AREA)[b0 - y0:b1 - y0, a0 - x0:a1 - x0, None] * a; z = I[b0:b1, a0:a1]; I[b0:b1, a0:a1] = z + s * c if add else z * (1 - s) + s * c
def orb(i):      # 두 장마다 뽑아 둔 것 사이는 움직임을 따라 메운다
    rd = lambda k: cv2.imread('orb/f/%04d.png' % (k % N))
    if i % 2 == 0: return F(rd(i))
    a, b = rd(i - 1), rd(i + 1); g = lambda q: cv2.cvtColor(q, cv2.COLOR_BGR2GRAY); fl = cv2.calcOpticalFlowFarneback(g(a), g(b), None, .5, 4, 21, 4, 7, 1.5, 0); y, x = np.mgrid[0:OH, 0:OW].astype(F); return (F(cv2.remap(a, x - fl[..., 0] / 2, y - fl[..., 1] / 2, 1, borderMode=1)) + F(cv2.remap(b, x + fl[..., 0] / 2, y + fl[..., 1] / 2, 1, borderMode=1))) / 2
def screen(i):      # 드론이 보는 화면
    I = orb(i); I = np.clip(I * 1.28 + 4, 0, 255); m = M_[i]
    for (hx, hy, hr), an, rr, L, ph, sz, k in FP:
        u = ((i + ph) % L) / L; x, y = hx + 1.3 * hr * rr * math.cos(an) + 1.8 * u * u, hy + hr * rr * math.sin(an) * .9; z = 7.6 + 6.2 * u * sz; U, V, s = prj(m, (x, y, z)); c = F([16 + 70 * (1 - u) ** 4, 62 + 128 * (1 - u) ** 1.6, 255]); puff(I, U, V, s * 2.1 * sz * (1 - .6 * u), c, .72 * min(1, u * 6) * (1 - u) ** .6, k)
    I = np.minimum(I, 255); L_ = []
    for (hx, hy, hr), an, rr, L, ph, sz, k in SP:
        u = ((i + ph) % L) / L; p = (hx + hr * rr * math.cos(an) + 27 * u ** 1.3, hy + hr * rr * math.sin(an) + 3 * u, 11.5 + 15 * u ** .8 * sz); U, V, s = prj(m, p); L_.append((s, U, V, s * (2.4 + 6.4 * u) * sz, u, k))
    for s, U, V, r, u, k in sorted(L_): w = max(0, 1 - u * 5); puff(I, U, V, r, F([44 + 20 * u, 38 + 14 * u, 44 + 8 * u + 90 * w]), .62 * min(1, u * 7) * (1 - u) ** .6, k)
    lay = np.zeros((OH, OW), F)
    for k in 'ABC':
        a, b = np.array(C['tip'][k]), np.array(TG[k], float); mid = (a + b) / 2; mid[2] = max(a[2], b[2]) + 1.6; n = 34; pv = None
        for j in range(n + 1):
            t = j / n; p = (1 - t) ** 2 * a + 2 * t * (1 - t) * mid + t * t * b; U, V, s = prj(m, p); w = max(1, int(round(s * (.28 + .75 * t)))); v = .92 + .08 * math.sin(6.2832 * (t * 5 - i / 16. + ord(k) * .3))
            if pv: cv2.line(lay, pv, (int(U * 8), int(V * 8)), v * (1 - .25 * t), w, cv2.LINE_AA, 3)
            pv = (int(U * 8), int(V * 8))
        for j in range(3): U, V, s = prj(m, b + [0, 0, .6]); u = ((i + j * 16) % 48) / 48; puff(I, U, V - s * 2.2 * u, s * (1.4 + 2. * u), F([236, 228, 224]), .42 * (1 - u) * min(1, u * 5), j)
    a = np.clip(cv2.GaussianBlur(lay, (0, 0), .8), 0, 1)[..., None] * .93; I = I * (1 - a) + F([255, 248, 242]) * a; return np.clip(I, 0, 255)
re_ = np.random.RandomState(12); EM = [(re_.uniform(1120, 1830), re_.uniform(1, 2.6), re_.rand(), (1.6, 2., 3.2)[re_.randint(3)], re_.uniform(70, 230), re_.uniform(.7, 1.25)) for _ in range(46)]
def frame(i):
    t = i / FPS; O = J.copy(); sm = flow(t, 4., vs_, 10); fi = flow(t, .8, vf, 8)
    fl = 1 + .09 * smp(T3, X[:y9], Y[:y9] + 260 * t, 130.) + .05 * math.sin(6.2832 * 2.25 * t) + .04 * math.sin(6.2832 * 3.625 * t + 1); sm = sm * (1 + np.clip((sm[..., 2:] - sm[..., :1] - 8) / 40, 0, 1) * .5 * (fl[..., None] - 1) * 1.6); hm = HM[:y9, :, None]; f = red(warm(fi, np.clip(fl, .8, 1.2))); z = sm * (1 - hm) + np.minimum(f, 255) * hm; a = np.maximum(SM_[:y9], HM[:y9])[..., None] * np.clip(yr - 1 - Y[:y9], 0, 1)[..., None]; O[:y9] = O[:y9] * (1 - a) + z * a
    for q0, hz, ph, L_, hh, sz in EM:      # 불티: 지붕에서 떠올라 흔들리며 꺼진다
        p = (t / L_ + ph) % 1; ex_ = q0 + 46 * p + 9 * math.sin(6.2832 * (p * hz + ph)); ey_ = np.interp(ex_, RL[:, 0], RL[:, 1]) - 8 - hh * p ** .85; a = min(1, p * 8) * (1 - p) ** .7; x0, y0 = int(ex_), int(ey_)
        if y0 < 6: continue
        s = np.s_[y0 - 5:y0 + 6, x0 - 5:x0 + 6]; O[s] += (np.exp(-((X[s] - ex_) ** 2 + ((Y[s] - ey_) * .8) ** 2) / (2 * sz * sz)) * a)[..., None] * F([40, 120, 255])
    # 드론
    an = -math.pi / 2 - 2 * math.pi * i / N; cx, sy = math.cos(an), math.sin(an); d = 75 + 15 * sy; x = 1400 + 1690 * 19.5 * cx / d; y = 468 - 1690 * 14. / d + 5 * math.sin(6.2832 * 3 * i / N); sc = 1690 / d / 27.7 * .60; D = cv2.imread('dr/f/%04d.png' % (i // 2 * 2), -1); dw, dh = int(320 * sc), int(240 * sc); A = cv2.warpAffine(cv2.GaussianBlur(F(D) * np.dstack([F(D[..., 3:]) / 255] * 3 + [np.ones_like(D[..., 3:], F)]), (0, 0), .35 / sc), np.float64([[sc, 0, x - int(x) + 0], [0, sc, y - int(y)]]), (dw + 2, dh + 2), flags=cv2.INTER_AREA)
    x0, y0 = int(x) - dw // 2, int(y) - dh // 2; xa, xb = max(0, x0), min(W, x0 + dw + 2); ya, yb = max(0, y0), min(H, y0 + dh + 2); A = A[ya - y0:yb - y0, xa - x0:xb - x0]; al = A[..., 3:] / 255; col = np.minimum(A[..., :3] * np.float32([.98, .95, .97]), 255); far = np.clip(sy * 4 + .3, 0, 1); hide = 1 - far * .38 * np.clip(SM_[ya:yb, xa:xb, None] * 1.3, 0, 1)
    O[ya:yb, xa:xb] = O[ya:yb, xa:xb] * (1 - al * hide) + col * hide
    for lx, ly, c, ph in ((-.33, .02, (60, 60, 255), 0), (.33, .02, (90, 255, 110), .5)):      # 좌우 항행등
        v = 1 if (t * 1.5 + ph) % 1 < .22 else .25; qx, qy, rr = x + lx * 320 * sc * .78, y + ly * 240 * sc, max(5, int(26 * sc)); s = np.s_[max(0, int(qy) - rr * 2):int(qy) + rr * 2, int(qx) - rr * 2:int(qx) + rr * 2]; O[s] += (np.exp(-((X[s] - qx) ** 2 + (Y[s] - qy) ** 2) / (2 * (rr * .45) ** 2)) * v * .8)[..., None] * F(c)
    # 붐 · 물줄기
    k = (np.clip(BO[:y9] * 1.3, 0, 1) * np.clip((R[:y9] + G[:y9] + B[:y9] - 150) / 130, 0, 1) * np.clip(1.5 - np.abs(R[:y9] - B[:y9]) / 110, 0, 1))[..., None] * np.clip(yr + 90 - Y[:y9], 0, 1)[..., None]
    if far < 1: k[max(0, ya):yb, xa:xb] *= 1 - al[:max(0, y9 - ya)] * (1 - far)
    O[:y9] = O[:y9] * (1 - k) + J[:y9] * k
    u = JU[:y9]; s1 = smp(T3, u * 1.0 - 330 * t, Y[:y9] * 1.6 + X[:y9] * .4, 110.) * JG[:y9]; s2 = smp(T1, u - 270 * t, Y[:y9] * 2.2, 90.) * JG[:y9]; a = np.clip(JA[:y9] * (.96 + .07 * s1 + .05 * s2), 0, 1)[..., None]
    if far < 1: a[ya:min(yb, y9), xa:xb] *= 1 - al[:max(0, y9 - ya)] * (1 - far)
    jc = np.clip(J[:y9] + F([16, 14, 13]) + 13 * np.clip(s1, -2, 2)[..., None], 0, 255); O[:y9] = O[:y9] * (1 - a) + jc * a
    for (qx, qy), r, ph in (((1248, 300), 46, 0), ((1552 + SH, 272), 52, .3), ((1484, 318), 50, .6)):      # 물이 닿아 피어오르는 김
        for j in range(3):
            q = (t / 2. + ph + j / 3) % 1; px, py, pr = qx + 16 * q, qy - 44 * q, r * (.45 + .75 * q); xa2, xb2, ya2, yb2 = int(px - pr), int(px + pr), int(py - pr), int(py + pr); pp = cv2.resize(PF[j], (xb2 - xa2, yb2 - ya2))[..., None] * .26 * math.sin(math.pi * q); O[ya2:yb2, xa2:xb2] = O[ya2:yb2, xa2:xb2] * (1 - pp) + F([222, 212, 214]) * pp
    # 바닥 빛 · 창 안 불 · 경광등
    n = smp(T1, X * .9, Y * .45 - 75 * t, 300.) * .6 + smp(T3, X * 1.3 + 20 * t * 0, Y * .8 - 150 * t, 200.) * .5; O = warm(O, 1 + .20 * FW * np.clip(n, -1.6, 1.8)); w = .85 + .17 * smp(T1, X[340:480] * 1., Y[340:480] + 180 * t, 120.); O[340:480] = warm(O[340:480], 1 + WIN[340:480] * np.clip(w - .88, -.28, .2))
    for (bx, by), r, ph in BEA:
        v = max(0, math.sin(6.2832 * (t * 1.25 + ph))) ** 3; rr = r * 4; s = np.s_[by - rr:by + rr, bx - rr:bx + rr]; dd = (X[s] - bx) ** 2 + ((Y[s] - by) * 1.35) ** 2; O[s] += (np.exp(-dd / (2 * (r * .62) ** 2)) * 105 * v + np.exp(-dd / (2 * (r * 1.7) ** 2)) * 46 * v)[..., None] * F([.22, .12, 1.])
    # 모니터
    V = screen(i); h_, w_ = my1 - my0 + 4, mx1 - mx0 + 4; S = F([(0, 0), (OW, 0), (OW, OH), (0, OH)]); ar = np.hypot(*(Q4[1] - Q4[0])) / np.hypot(*(Q4[3] - Q4[0])); cw = OH * ar
    if cw < OW: S[[0, 3], 0] = (OW - cw) / 2; S[[1, 2], 0] = (OW + cw) / 2
    else: ch = OW / ar; S[[0, 1], 1] = (OH - ch) / 2; S[[2, 3], 1] = (OH + ch) / 2
    V = cv2.warpPerspective(cv2.GaussianBlur(V, (0, 0), .55), cv2.getPerspectiveTransform(S, F(Q4)), (w_, h_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if (i // 12) % 2 == 0: cv2.circle(V, (w_ - 20, 20), 4, (40, 40, 255), -1, cv2.LINE_AA)
    s = np.s_[my0 - 2:my1 + 2, mx0 - 2:mx1 + 2]; E_ = O[s]; sp = np.clip(E_[..., 1] - np.maximum(E_[..., 0], E_[..., 2]), 0, 255); E_[..., 1] -= sp; O[s] = E_ * (1 - GA) + V * GA
    return np.uint8(np.clip(O, 0, 255))
if __name__ == '__main__':
    if sys.argv[1] == 'still': [cv2.imwrite('st_%04d.jpg' % int(i), frame(int(i)), [1, 93]) for i in sys.argv[2:]]
    else:
        os.makedirs('o', exist_ok=True)
        for i in range(int(sys.argv[1]), N, int(sys.argv[2])):
            if not os.path.exists('o/%04d.png' % i): cv2.imwrite('o/%04d.png' % i, frame(i), [16, 1])
