# -*- coding: utf-8 -*-
"""4 · 8 · 11쪽(과 같은 바탕을 쓰는 5 · 6 · 7 · 9 · 10쪽) 현장 바탕을 실사 화염 · 검은 연기 · 깊이 있는 공장 내부로(2027-01-02 사용자 요청) + 차량 앞문에 인천소방 로고.
  앞 판 영상(경광등 · 바닥 빛이 움직이는 것)은 그대로 두고, 공장 자리만 새 그림(ak/<장면>/out.png)으로 바꿔 움직인다. 8초 · 192장 되풀이 → 모든 주기는 8초의 약수.
  python scene_live.py <ask|who|how> still 번호… | <시작> <간격>   → ak/o_<장면>/%04d.png"""
import sys, os, math, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from logo_door import door
cv2.setNumThreads(1); SP = '/tmp/claude-0/s/181949613437/scratchpad/'; os.chdir(SP + 'ak'); F = np.float32; W, H, N, FPS = 1920, 1080, 192, 24
# crop = 새 그림이 놓이는 네모 / 아래 점은 모두 새 그림(1672×941) 좌표
CF = {
 'ask': dict(v='ask-d', im='a2', crop=(960, 0, 960, 540), feather=(26, 14), rl=[(0, 430), (586, 419), (699, 408), (777, 394), (901, 377), (992, 341), (1037, 349), (1054, 377), (1127, 411), (1217, 417), (1296, 389), (1352, 389), (1386, 408), (1672, 411)],
   sm=[(930, -60), (870, 70), (800, 150), (710, 300), (600, 416), (1672, 420), (1740, 420), (1740, -60)], win=[(700, 412, 926, 560), (990, 412, 1196, 556), (1250, 400, 1672, 556)], door=(500, 628, 968, 800), floor=(500, 800, 968, 941),
   jet=[((606, 815), (690, 735), (815, 662), 8, 46), ((845, 814), (900, 775), (965, 732), 8, 40)],
   logo=[((905, 674, 689, 973, 669, 686), (955, 668, 969, 674), (924, 687), (28, -1.5), (0, 29)), (None, None, (1262, 903), (22, -2.5), (.5, 21.5))]),
 'who': dict(v='who-b', im='w1', crop=(854, 0, 1066, 600), feather=(20, 14), rl=[(0, 480), (740, 474), (930, 452), (1100, 436), (1300, 440), (1600, 440), (1672, 436)],
   sm=[(1260, -60), (1230, 90), (1170, 200), (1060, 290), (980, 360), (930, 420), (900, 450), (1672, 450), (1740, 450), (1740, -60)], win=[(932, 440, 1068, 556), (1110, 430, 1246, 556), (1284, 430, 1412, 545), (1470, 430, 1612, 535)], door=(566, 615, 966, 756), floor=(715, 770, 966, 860),
   jet=[((697, 775), (770, 705), (875, 643), 8, 44), ((1293, 725), (1352, 620), (1465, 493), 8, 50)],
   logo=[((803, 653, 667, 853, 648, 660), None, (819, 667), (24, -2.5), (0, 26)), ((1496, 806, 824, 1553, 798, 817), (1538, 799, 1554, 809), (1517, 819), (27, -4), (0, 28)), (None, None, (1281, 1017), (23, -4.5), (.5, 23))]),
 'how': dict(v='how-a', im='h1', crop=(800, 40, 1120, 630), feather=(20, 14), rl=[(0, 500), (880, 520), (1000, 556), (1075, 572), (1200, 546), (1330, 503), (1500, 440), (1672, 416)],
   sm=[(1310, -60), (1320, 110), (1270, 230), (1190, 330), (1090, 400), (1030, 470), (1075, 566), (1200, 560), (1740, 440), (1740, -60)], win=[(902, 530, 1015, 625), (1055, 540, 1170, 630), (1206, 470, 1310, 606), (1340, 470, 1455, 595), (1480, 440, 1605, 575)], door=(752, 668, 986, 770), floor=(820, 770, 960, 790),
   jet=[((1073, 767), (1125, 665), (1228, 600), 8, 42), ((1398, 744), (1432, 635), (1522, 568), 8, 46)],
   logo=[((1030, 709, 724, 1099, 700, 718), ((1040, 690, 1056, 711), (1085, 699, 1100, 714)), (1047, 728), (32, -3), (0, 33))])}
K = sys.argv[1]; C = CF[K]; cx, cy, cw, ch = C['crop']; s_ = cw / 1672.; P_ = lambda p: (cx + p[0] * s_, cy + p[1] * s_)
Y, X = np.mgrid[0:H, 0:W].astype(F)
def pg(P, bl=1.2): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); return cv2.GaussianBlur(F(m) / 255, (0, 0), bl)
def box(b, bl): x0, y0, x1, y1 = b; return pg([P_((x0, y0)), P_((x1, y0)), P_((x1, y1)), P_((x0, y1))], bl)
M0 = cv2.imread('med_%s.png' % K)
new = cv2.resize(cv2.imread(C['im'] + '/out.png'), (cw, ch), interpolation=cv2.INTER_AREA)
# 바탕 J: 공장 자리는 새 그림. 왼쪽 · 아래 가장자리를 부드럽게 잇고 색을 맞춘다
E = np.zeros((H, W), F); fx, fy = C['feather']; E[cy:cy + ch, cx:cx + cw] = np.clip((X[cy:cy + ch, cx:cx + cw] - cx) / fx, 0, 1) * np.clip((cy + ch - 2 - Y[cy:cy + ch, cx:cx + cw]) / fy, 0, 1)
NW = F(M0).copy(); d = (F(M0[cy + 20:cy + ch - 20, cx:cx + 90]) - F(new[20:ch - 20, :90])).reshape(-1, 3); d = np.median(d, 0); print(K, '색 맞춤', d.round(1)) if 'still' in sys.argv else 0
NW[cy:cy + ch, cx:cx + cw] = F(new)
if cy:      # 그림 위쪽 남는 줄: 새 연기를 접어 잇는다(왼쪽 하늘은 원래 것)
    t = cy + 1; w_ = pg([P_((1180, 60)), P_((1740, 60)), P_((1740, -200)), P_((1200, -200))], 24)[:t, :, None]; up = NW[t:2 * t][::-1]; NW[:t] = NW[:t] * (1 - w_) + up * w_; E[:t] = np.maximum(E[:t], w_[..., 0]); u = np.clip((Y - cy) / 16, 0, 1); sky = pg([P_((0, -40)), P_((1180, -40)), P_((1180, 40)), P_((0, 40))], 6) * (Y >= cy); E *= 1 - sky * (1 - u)
ey = E[..., None]; yr = np.interp(np.arange(W), [P_(p)[0] for p in C['rl']], [P_(p)[1] for p in C['rl']]).astype(F); y9 = int(yr[cx:].max()) + 8
B, G, R = NW[..., 0], NW[..., 1], NW[..., 2]
# 지붕 위 불 · 연기: 지붕선 아래는 위를 접어 채운 판에서 읽는다
SM = pg([P_(p) for p in C['sm']], 15 * s_ / .6); SM = np.clip(SM * 1.15 - .1, 0, 1); ym = np.where(Y > yr - 3, 2 * (yr - 3) - Y, Y); S0 = F(cv2.remap(NW, X, F(np.clip(ym, 0, H)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
xl = [P_(p)[0] for p in C['sm']]; hotf = lambda I: np.clip((I[..., 2] - I[..., 0] - 60) / 70, 0, 1) * np.clip((I[..., 2] - 120) / 60, 0, 1)
hot = hotf(S0); HM = np.clip(cv2.GaussianBlur(cv2.dilate(hot, np.ones((7, 7))), (0, 0), 7) * 1.5, 0, 1) * np.clip(cv2.GaussianBlur(hot, (0, 0), 10) * 5, 0, 1)
ab = np.clip((yr + 2 - Y) / 6, 0, 1)      # 지붕선 위
# 창 · 문 안의 불
WA = np.maximum.reduce([box(b, 2.5) for b in C['win']]) * (1 - ab); DA = box(C['door'], 3); h2 = hotf(NW); h2 = np.clip(cv2.GaussianBlur(cv2.dilate(h2, np.ones((5, 5))), (0, 0), 3.5) * 1.5, 0, 1); WA *= h2; DA *= h2; FL = box(C['floor'], 6) * np.clip((R - B - 40) / 90, 0, 1)
# 물줄기
JM, JU = np.zeros((H, W), F), np.zeros((H, W), F); END = []
for a, b, c, w0, w1 in C['jet']:
    a, b, c = (np.array(P_(p)) for p in (a, b, c)); w0 *= s_; w1 *= s_; L = 0; pr = a; END.append((c, w1))
    for t in np.linspace(0, 1, 90):
        p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c; L += np.hypot(*(p - pr)); pr = p; r = (w0 + (w1 - w0) * t) * .75 + 1; y0, y1, x0, x1 = int(p[1] - r - 2), int(p[1] + r + 3), int(p[0] - r - 2), int(p[0] + r + 3); D = np.hypot(X[y0:y1, x0:x1] - p[0], Y[y0:y1, x0:x1] - p[1]); k = np.clip(1.25 - D / r, 0, 1); q = k > JM[y0:y1, x0:x1]; JU[y0:y1, x0:x1][q] = L; JM[y0:y1, x0:x1] = np.maximum(JM[y0:y1, x0:x1], k)
JW = cv2.GaussianBlur(F(JM > 0), (0, 0), 3) + 1e-4; JU = cv2.GaussianBlur(JU * (JM > 0), (0, 0), 3) / JW
JA = cv2.GaussianBlur(np.clip((np.minimum(np.minimum(R, G), B) - 70) / 95, 0, 1) * np.clip(JM * 1.6, 0, 1), (0, 0), .5); jx = np.clip(cv2.GaussianBlur(cv2.dilate(JA, np.ones((3, 3))), (0, 0), 1) * 2, 0, 1); WA *= 1 - jx; DA *= 1 - jx
rs = np.random.RandomState(3)
def tile(s, k=5):
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        f = s * 2 ** o
        for _ in range(7): a, b = rs.randint(-f, f + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = tile(3), tile(3), tile(9, 3)
smp = lambda T, u, v, sc: cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR)
def warm(I, m): return I * np.dstack([np.where(m < 1, m ** 2.2, m), np.where(m < 1, m ** 1.5, m), m])
def red(I): q = I[..., 2] / 255; I[..., 1] = np.minimum(I[..., 1], I[..., 2] * (.30 + .58 * q ** 2.2)); I[..., 0] = np.minimum(I[..., 0], np.maximum(I[..., 1] * .75, 20 * q)); return I
Q = 4; yb_ = int(max(P_(b[2:])[1] for b in C['win'] + [C['door']])) + 20; yq, xq = np.mgrid[0:(yb_ + Q) // Q, cx // Q:W // Q].astype(F); yq *= Q; xq *= Q; X0 = cx // Q * Q
def eddy(t, L):
    u = v = 0
    for T, sc, am, vs in L: p = smp(T, xq, yq + vs * t, sc); gx = cv2.Sobel(p, -1, 1, 0, ksize=3) / 8; gy = cv2.Sobel(p, -1, 0, 1, ksize=3) / 8; k = am * sc / Q * .055; u = u + gy * k; v = v - gx * k
    return u, v
def flow(SR, t, T, vel, n):      # 기류를 따라 그림을 거슬러 읽고, 두 갈래를 번갈아 섞는다
    o = 0; h_ = yq.shape[0] * Q; XS, YS = X[:h_, X0:], Y[:h_, X0:]
    for k in (0, .5):
        tk = T * (math.floor(t / T - k + .5) + k); w = max(0, 1 - 2 * abs(t - tk) / T); w = w * w * (3 - 2 * w)
        if w < .004: continue
        mx, my = xq.copy(), yq.copy(); dt = (tk - t) / n
        for j in range(n):
            u, v = vel(t + dt * (j + .5)); g = lambda q: cv2.remap(F(q), (mx - X0) / Q, my / Q, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); mx = F(mx + g(u) * dt); my = F(my + g(v) * dt)
        up = lambda q: cv2.resize(q, (W - X0, h_), interpolation=cv2.INTER_LINEAR); o = o + cv2.remap(SR, XS + up(mx - xq), YS + up(my - yq), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) * w
    return np.clip(o, 0, 255)
hq = np.clip((F(np.interp(xq[0], np.arange(W), yr))[None] - yq) / 90, 0, 1)
LF = [(T1, 120., 27, 120), (T2, 60., 7, 120)]; LS = [(T2, 240., 5, 30.), (T1, 120., 2., 15.)]; LW = [(T1, 60., 16, 90), (T2, 40., 5, 90)]
def vf(t): u, v = eddy(t, LF); return (24 + u) * (.45 + .75 * hq), (-118 * (.38 + .8 * hq) + v * (.5 + .6 * hq))
def vs_(t): u, v = eddy(t, LS); return 15 + u, -13 + v
def vw(t): u, v = eddy(t, LW); return 5 + u, -34 + v      # 창 · 문 안: 창틀이 흔들려 보이지 않게 작게
yy, xx = np.mgrid[-1:1:64j, -1:1:64j]; PF = [F(np.clip(1.15 - np.hypot(xx, yy) * 1.15 + cv2.resize(rs.standard_normal((7, 7)).astype(F), (64, 64), interpolation=cv2.INTER_CUBIC) * .35 * np.clip(1 - np.hypot(xx, yy), 0, 1), 0, 1) ** 1.2 * np.clip((1 - np.hypot(xx, yy)) * 4, 0, 1)) for _ in range(3)]
re_ = np.random.RandomState(12); xa_ = P_((700 if K == 'ask' else 950 if K == 'who' else 1100, 0))[0]; EM = [(re_.uniform(xa_, 1900), re_.uniform(1, 2.6), re_.rand(), (1.6, 2., 8 / 3.)[re_.randint(3)], re_.uniform(60, 210), re_.uniform(.7, 1.2)) for _ in range(38)]
# 로고: 바뀐 만큼만 더한다(경광등 · 비 오는 길 움직임은 그대로)
LG = M0.copy()
for q in C['logo']: LG = door(LG, *q)
LGD = F(LG) - F(M0); ly, lx = np.where(np.abs(LGD).sum(2) > 0); LB = np.s_[ly.min():ly.max() + 1, lx.min():lx.max() + 1]
GL = None
if K == 'ask':      # 지운 차의 경광등 빛이 길바닥에 남아 있던 자리: 양옆 길바닥으로 메운다
    GL = np.s_[470:636, 655:835]; a_ = F(M0[470:636, 637:655]).mean(1)[:, None]; b_ = F(M0[470:636, 835:853]).mean(1)[:, None]; k = np.linspace(0, 1, 180)[None, :, None]; lo = cv2.GaussianBlur(a_ * (1 - k) + b_ * k, (0, 0), 2); src = F(M0[318:484, 596:776]); src = src - cv2.GaussianBlur(src, (0, 0), 6); GP = lo + src * .8; gm = np.zeros((166, 180), F); gm[12:-12, 12:-12] = 1; GM = cv2.GaussianBlur(gm, (0, 0), 6)[..., None]
def frame(i, old):
    t = i / FPS; D_ = F(old) - M0; q = np.clip((cv2.GaussianBlur(np.abs(D_).max(2), (0, 0), 2.5) - 3.5) / 5, 0, 1)[..., None]; O = M0 + D_ * q; O[LB] += LGD[LB]      # 멈춰 있는 곳은 정지 그림 그대로(앞 판 영상의 압축 잡음이 되풀이 때 튀지 않게)
    if GL: e_ = np.clip((O[GL][..., 2:] - np.maximum(O[GL][..., 1:2], O[GL][..., :1]) + 6) / 14, 0, 1); e_ = cv2.GaussianBlur(cv2.dilate(e_[..., 0], np.ones((9, 9))), (0, 0), 5)[..., None] * GM; e_[:, :, 0] *= np.clip((628 - Y[GL]) / 14, 0, 1); O[GL] = O[GL] * (1 - e_) + GP * e_
    Z = NW.copy(); h_ = yq.shape[0] * Q; A = np.s_[:h_, X0:]
    sm = flow(S0, t, 4., vs_, 10); fi = flow(S0, t, .8, vf, 8); fl = 1 + .09 * smp(T3, X[A], Y[A] + 260 * t, 130.) + .05 * math.sin(6.2832 * 2.25 * t) + .04 * math.sin(6.2832 * 3.625 * t + 1)
    sm = sm * (1 + np.clip((sm[..., 2:] - sm[..., :1] - 8) / 40, 0, 1) * .8 * (fl[..., None] - 1)); hm = HM[A][..., None]; f = red(warm(fi, np.clip(fl, .8, 1.2))); z = sm * (1 - hm) + np.minimum(f, 255) * hm; a = (SM[A] * ab[A])[..., None]; Z[A] = Z[A] * (1 - a) + z * a
    wi = flow(NW, t, .8, vw, 6); fw = 1 + .13 * smp(T3, X[A], Y[A] + 180 * t, 90.) + .05 * math.sin(6.2832 * 2.625 * t) + .04 * math.sin(6.2832 * 4.125 * t + 2); wi = np.minimum(red(warm(wi, np.clip(fw, .76, 1.24))), 255); a = np.maximum(WA, DA)[A][..., None]; Z[A] = Z[A] * (1 - a) + wi * a
    Z = warm(Z, 1 + FL * (.10 * smp(T1, X, Y * .6 - 75 * t, 150.) + .06 * math.sin(6.2832 * 2.25 * t)))
    for q0, hz, ph, L_, hh, sz in EM:
        p = (t / L_ + ph) % 1; ex_ = q0 + 46 * p + 9 * math.sin(6.2832 * (p * hz + ph)); ey_ = np.interp(ex_, np.arange(W), yr) - 8 - hh * p ** .85; a = min(1, p * 8) * (1 - p) ** .7; x0, y0 = int(ex_), int(ey_)
        if y0 < 6 or x0 > W - 7: continue
        q = np.s_[y0 - 5:y0 + 6, x0 - 5:x0 + 6]; Z[q] += (np.exp(-((X[q] - ex_) ** 2 + ((Y[q] - ey_) * .8) ** 2) / (2 * sz * sz)) * a)[..., None] * F([40, 120, 255])
    s1 = smp(T3, JU - 330 * t, Y * 1.6 + X * .4, 110.); s2 = smp(T1, JU - 270 * t, Y * 2.2, 90.); a = np.clip(JA * (.9 + .12 * s1 + .08 * s2), 0, 1)[..., None]; Z = Z * (1 - a * .9) + np.clip(NW + 12 + 16 * np.clip(s1, -2, 2)[..., None], 0, 255) * a * .9
    for n_, (c, w1) in enumerate(END):      # 물이 닿아 피어오르는 김
        for j in range(3):
            q = (t / 2. + n_ * .4 + j / 3) % 1; r = w1 * 1.1; px, py, pr = c[0] + 9 * q, c[1] - 26 * q, r * (.45 + .75 * q); x0, x1, y0, y1 = int(px - pr), int(px + pr), int(py - pr), int(py + pr); pp = cv2.resize(PF[j], (x1 - x0, y1 - y0))[..., None] * .20 * math.sin(math.pi * q); Z[y0:y1, x0:x1] = Z[y0:y1, x0:x1] * (1 - pp) + F([212, 204, 210]) * pp
    return np.uint8(np.clip(O * (1 - ey) + Z * ey, 0, 255))
if __name__ == '__main__':
    st = sys.argv[2] == 'still'; want = [int(i) for i in sys.argv[3:]] if st else list(range(int(sys.argv[2]), N, int(sys.argv[3]))); os.makedirs('o_' + K, exist_ok=True); cap = cv2.VideoCapture(SP + 'med/command-v-%s.mp4' % C['v'])
    for i in range(max(want) + 1):
        ok, im = cap.read()
        if i in want: cv2.imwrite('st_%s_%03d.jpg' % (K, i) if st else 'o_%s/%04d.jpg' % (K, i), frame(i, im), [1, 94] if st else [1, 97])
