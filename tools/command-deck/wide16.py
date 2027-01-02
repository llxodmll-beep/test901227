# -*- coding: utf-8 -*-
"""16쪽 마지막 구간(2027-01-02 사용자 승인 시안): 앞 영상(now-d2)의 끝 화면에서 뒤로 빠지며 공장 안 · 불 · 연기가 드러난다(3초), 그다음 8초 되풀이.
  python wide16.py still 번호… | <시작> <간격>   → s16/o/%04d.jpg (264장, 24장/초)"""
import sys, os, math, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/'); F = np.float32; BW, BH, N0, N = 2400, 1350, 72, 264
Y, X = np.mgrid[0:BH, 0:BW].astype(F); up = lambda im: F(cv2.resize(im, (BW, BH), interpolation=cv2.INTER_CUBIC)); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
OG = cv2.imread('out/end16.png'); FX = up(cv2.imread('s16/fx1/out.png')); P0 = up(cv2.imread('s16/P0.png')); SC = 920 / 1672.; q = lambda x, y: (640 + x * SC, 180 + y * SC)
def pg(p, b, tr=q): m = np.zeros((BH, BW), np.uint8); cv2.fillPoly(m, [np.int32([tr(*a) for a in p])], 255, cv2.LINE_AA); return bl(F(m) / 255, b)
ON = np.zeros((BH, BW, 3), F); ON[120:1200, :1920] = OG      # 끝 화면을 원래 크기 그대로
IN = (X < 1920) * (Y >= 120) * (Y < 1200); OLD = np.where(IN[..., None], ON, P0)
ew = np.clip((Y - 150) / 90, 0, 1) * np.clip((1180 - Y) / 60, 0, 1) * np.clip((1895 - X) / 90, 0, 1)
# 공장 안 · 창의 불: 그린 원본(1672)에서 바로 옮겨 또렷하게
sys.path.insert(0, 's16'); c = cv2.imread('s16/cut1/out.png'); cr = cv2.imread('s16/crop.png')
if os.path.exists('s16/M2.npy'): M2 = np.load('s16/M2.npy')
else:
    o = cv2.SIFT_create(6000); k1, d1 = o.detectAndCompute(c, None); k2, d2 = o.detectAndCompute(cr, None); m = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < .72 * b.distance]; M2, _ = cv2.findHomography(F([k1[i.queryIdx].pt for i in m]), F([k2[i.trainIdx].pt for i in m]), cv2.RANSAC, 3); np.save('s16/M2.npy', M2)
TM = np.array([[SC, 0, 640], [0, SC, 180], [0, 0, 1.]]) @ M2; CB = F(cv2.resize(cv2.warpPerspective(c, np.diag([2, 2, 1.]) @ TM, (BW * 2, BH * 2), flags=cv2.INTER_CUBIC), (BW, BH), interpolation=cv2.INTER_AREA))
# 2판(2027-01-02 사용자 「창고는 고정하고 화염만 움직이게」): 불을 뺀 바탕(s16/<PLATE>/out.png)을 고정해 깔고, 계산한 불(fire16.py)만 얹는다
CF = CB; _p = cv2.imread(os.environ.get('PLATE', 's16/plate0.png')); _p = cv2.resize(_p, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_AREA); CB = F(cv2.resize(cv2.warpPerspective(_p, np.diag([2, 2, 1.]) @ TM, (BW * 2, BH * 2), flags=cv2.INTER_CUBIC), (BW, BH), interpolation=cv2.INTER_AREA))
roof = pg([(262, 452), (1060, 370), (1400, 350), (1630, 520), (1060, 700), (975, 700), (960, 655), (370, 770)], 1.6); win = pg([(1060, 560), (1350, 540), (1350, 690), (1180, 745), (1060, 760)], 3); RW = np.maximum(roof, win)
df = FX - P0; SA = np.clip((bl(-df.mean(2), 5) - 6) / 30, 0, 1); SA = np.clip(np.maximum(SA, bl(np.abs(df).max(2) > 26, 6) * 1.1), 0, 1) * pg([(930, -360), (2300, -360), (2300, 60), (1560, 300), (1420, 470), (1000, 470), (960, 300)], 22); SA = np.maximum(SA, pg([(1090, 60), (1260, 60), (1330, 330), (1250, 430), (1050, 420), (1040, 250)], 20))
# 연기는 공장 한 동 화재만큼만(2027-01-03 사용자 「저 정도면 국가소방동원령 수준」): 환풍기에서 한 줄기로 올라가 오른쪽으로 누우며 위로 갈수록 옅다
_u = np.clip((350 - Y) / 300, 0, 1); _n = cv2.resize(cv2.GaussianBlur(F(np.random.RandomState(5).rand(68, 120)), (0, 0), 1.2), (BW, BH), interpolation=cv2.INTER_CUBIC); _n = (_n - _n.mean()) / _n.std(); _d = np.abs(X + 16 * _n - (1205 + 150 * _u + 130 * _u * _u)) / (46 + 74 * _u); THN = np.clip(1.5 - _d, 0, 1); THN = THN * THN * (3 - 2 * THN) * (.9 - .55 * _u) * np.clip((Y + 24 * _n - 75) / 110, 0, 1); _k = bl(np.maximum(THN, np.clip((Y - 372) / 40, 0, 1)), 4); _r = np.clip(SA * 2.2, 0, 1) * (1 - _k); _r = np.maximum(_r, np.clip(1 - _k, 0, 1) * pg([(930, -400), (2700, -400), (2700, 120), (1500, 330), (1060, 330), (980, 200)], 26)); FX = FX * (1 - _r[..., None]) + P0 * _r[..., None]; SA = SA * _k
NW = FX * (1 - ew[..., None]) + ON * ew[..., None]; NW = NW * (1 - SA[..., None]) + FX * SA[..., None]; NW = NW * (1 - RW[..., None]) + CB * RW[..., None]
TOP = np.maximum(RW, SA)
# 움직임
rs = np.random.RandomState(3)
def tile(s, k=5):
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        f = s * 2 ** o
        for _ in range(7): a, b = rs.randint(-f, f + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = tile(3), tile(3), tile(9, 3); smp = lambda T, u, v, sc: cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR)
RS = np.s_[0:600, 1060:2400]; RF = np.s_[300:620, 760:1440]; Q = 4
def flow(SR, R, t, T, LV, base, n):
    y0, y1, x0, x1 = R[0].start, R[0].stop, R[1].start, R[1].stop; yq, xq = np.mgrid[y0:y1:Q, x0:x1:Q].astype(F); o = 0; h, w_ = y1 - y0, x1 - x0
    def vel(tt):
        u = v = 0
        for Tt, sc, am, vs in LV: p = smp(Tt, xq, yq + vs * tt, sc); k = am * sc / Q * .055; u = u + cv2.Sobel(p, -1, 0, 1, ksize=3) / 8 * k; v = v - cv2.Sobel(p, -1, 1, 0, ksize=3) / 8 * k
        return base[0] + u, base[1] + v
    for k in (0, .5):
        tk = T * (math.floor(t / T - k + .5) + k); w = max(0, 1 - 2 * abs(t - tk) / T); w = w * w * (3 - 2 * w)
        if w < .004: continue
        mx, my = xq.copy(), yq.copy(); dt = (tk - t) / n
        for j in range(n): u, v = vel(t + dt * (j + .5)); g = lambda a: cv2.remap(F(a), (mx - x0) / Q, (my - y0) / Q, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); mx, my = F(mx + g(u) * dt), F(my + g(v) * dt)
        r = lambda a: cv2.resize(a, (w_, h), interpolation=cv2.INTER_LINEAR); o = o + cv2.remap(SR, X[R] + r(mx - xq), Y[R] + r(my - yq), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) * w
    return np.clip(o, 0, 255)
def warm(I, m): return I * np.dstack([np.where(m < 1, m ** 2.2, m), np.where(m < 1, m ** 1.5, m), m])
def red(I): k = I[..., 2] / 255; I[..., 1] = np.minimum(I[..., 1], I[..., 2] * (.30 + .58 * k ** 2.2)); I[..., 0] = np.minimum(I[..., 0], np.maximum(I[..., 1] * .75, 20 * k)); return I
_F = NW * (1 - RW[..., None]) + CF * RW[..., None]; hot = np.clip((_F[..., 2] - _F[..., 0] - 90) / 70, 0, 1) * np.clip((_F[..., 2] - 150) / 60, 0, 1) * np.maximum(RW, pg([(1000, 250), (1420, 250), (1420, 760), (1000, 760)], 4)); HM = np.clip(bl(cv2.dilate(hot, np.ones((7, 7))), 3.5) * 1.35, 0, 1)
_KEEP = pg([(690, 535), (850, 515), (850, 660), (690, 660)], 4); HM *= 1      # 작업자 몸은 움직이지 않는다
SMV = SA * (1 - HM) * np.clip(1 - pg([(1120, 440), (1240, 440), (1240, 560), (1120, 560)], 3), 0, 1)      # 환풍기는 그대로
KM = (80, 91, 255); J = [((812, 568), (880, 455), 34), ((1068, 524), (1010, 455), 24)]; JT = lambda p: (p[0] * 1.25, p[1] * 1.25)
JM = np.zeros((BH, BW), F); JU = np.zeros((BH, BW), F)
for a, b, w in J:
    a, b = np.array(JT(a)), np.array(JT(b)); d = b - a; L = np.hypot(*d); d /= L; s = (X - a[0]) * d[0] + (Y - a[1]) * d[1]; n = np.abs(-(X - a[0]) * d[1] + (Y - a[1]) * d[0]); m = np.clip(1.3 - n / (5 + w * np.clip(s / L, 0, 1)), 0, 1) * np.clip(s / 8, 0, 1) * np.clip((L * 1.15 - s) / 30, 0, 1); g = m > JM; JU[g] = s[g]; JM = np.maximum(JM, m)
JM = JM * np.clip((NW.min(2) - 75) / 80, 0, 1); JM = bl(JM, 1)
BL = np.zeros((BH, BW), F); RD = np.clip((NW[..., 2] - np.maximum(NW[..., 1], NW[..., 0]) - 70) / 70, 0, 1)
CAR = [(425, 595, 1), (548, 560, 2), (500, 770, 3), (735, 745, 4), (1040, 658, 5)]; LT = [F(np.exp(-(((X - x * 1.25) / 62) ** 2 + ((Y - y * 1.25) / 34) ** 2))) for x, y, _ in CAR]; RR = [F(np.exp(-(((X - x * 1.25) / 110) ** 2 + ((Y - (y + 130) * 1.25) / 120) ** 2))) * RD for x, y, _ in CAR]
FB = np.s_[330:640, 830:1470]; FX0, FY0 = FB[1].start, FB[0].start; FH, FW = 310, 640
FP = dict(a=(872, 592, 43.5, -5.6, 36), b=(1124, 522, 33, 7.5, 30), c=(1224, 582, 36.5, -6.5, 25))      # 그림 속 자리: 왼쪽 아래 x, y · 1m 가로 · 1m 마다 내려가는 양 · 1m 세로
RIN = pg([(262, 440), (1060, 360), (1400, 340), (1640, 515), (1060, 690), (975, 700), (960, 655), (370, 775)], 2)[FB]
def fires(t):
    O = np.zeros((FH, FW, 4), F); i = (t * 24) % 192; a = int(i); u = i - a
    for k in 'bac':
        q = F(np.load(f's16/sim/{k}_{a:03d}.npy', mmap_mode='r'))
        if u > .02: q = q * (1 - u) + F(np.load(f's16/sim/{k}_{(a + 1) % 192:03d}.npy', mmap_mode='r')) * u
        x, y, sx, sl, sz = FP[k]; M = F([[sx * .04, 0, x - FX0], [sl * .04, -sz * .04, y - FY0]]); l = cv2.warpAffine(q, M, (FW, FH), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0)); l = np.maximum(l, 0)
        if k != 'c': l = l * RIN[..., None]
        O = O * (1 - l[..., 3:]) + l
    return O
def burn(Z, t, g):
    L = fires(t); R_ = Z[FB]; lum = cv2.GaussianBlur(L[..., :3], (0, 0), 26) * .9 + cv2.GaussianBlur(L[..., :3], (0, 0), 7) * .35; c = 255 * (1 - np.exp(-L[..., :3] * 2.0)) ** .62; k = np.clip(L[..., 2:3] * 1.6, 0, 1); o = R_ * (1 - .55 * L[..., 3:]) ; o = o + (o + 14) * lum * F([.25, .9, 2.1]); o = o * (1 - k * .8) + c * (1 - .15 * (1 - k)); Z[FB] = R_ * (1 - g) + np.clip(o, 0, 255) * g
def big(t, a):
    Z = NW.copy(); s = flow(NW, RS, t, 4., [(T2, 240., 5, 30.), (T1, 120., 2, 15.)], (15, -13), 8); m = SMV[RS][..., None]; Z[RS] = Z[RS] * (1 - m) + s * m
    burn(Z, t, 1.)
    if a < 1: m = (TOP * (1 - a))[..., None]; m = np.maximum(m, (1 - ew)[..., None] * 0 + m); Z = Z * (1 - m) + OLD * m
    Z += (JM * 11 * np.clip(smp(T1, JU - 300 * t, Y * .3, 300.), -2, 2))[..., None]
    for (x, y, k), l, r in zip(CAR, LT, RR): e = a * (.5 + .5 * math.sin(6.2832 * (1.5 * t + k * .37))); Z += (l * RD * 70 * (e - .35) + l * 26 * e)[..., None] * F([.25, .25, 1]) + (r * 46 * (e - .4))[..., None] * F([.2, .2, 1])
    return Z
def frame(i):
    t = (i - N0) / 24. % 8; u = min(1, i / (N0 - 4.)); e = u * u * u * (u * (6 * u - 15) + 10); a = np.clip((i / 24. - .7) / 1.7, 0, 1); a = a * a * (3 - 2 * a)
    Z = big(t, a) if i else OLD; w = 1920 + 480 * e; s = w / 1920; return np.uint8(np.clip(cv2.warpAffine(Z if s < 1.02 else bl(Z, .32 * (s - 1) * 4), F([[s, 0, 0], [0, s, 120 * (1 - e)]]), (1920, 1080), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), 0, 255))
if __name__ == '__main__':
    st = sys.argv[1] == 'still'; os.makedirs('s16/o', exist_ok=True)
    for i in ([int(k) for k in sys.argv[2:]] if st else range(int(sys.argv[1]), N, int(sys.argv[2]))): cv2.imwrite(('s16/st_%03d.png' if st else 's16/o/%04d.jpg') % i, frame(i), [] if st else [1, 97])
