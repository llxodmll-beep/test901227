"""33쪽 첫 장면(2027-01-03 사용자 지시 「드론띄우는 모습, 효과 그로인해 위험성 파악하는 정보를 획득」): 조종 대원이 드론을 띄우고, 지휘대장 모니터가 켜진다.
  그린 바탕(t33/base.png) 위에 창 불 · 연기 · 물줄기 · 경광등 · 바닥 빛을 움직이고 3D 로 그린 드론(t33/dr)을 날린다. 6초 비행 + 4초 되풀이.
  python launch33.py still <초…> | <시작> <간격> → t33/o/%04d.jpg      push <시작> <간격> → t33/p (모니터 속으로 들어가 드론 영상이 화면을 채움, 24장)"""
import sys, os, math, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import launch33_path as LP
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/t33'); F = np.float32; W, H = 1456, 1080; R, N = LP.R, LP.N; LC = 4.
I0 = F(cv2.imread('base.png')); Y, X = np.mgrid[0:H, 0:W].astype(F); B, G, Rr = I0[..., 0], I0[..., 1], I0[..., 2]
def pg(P, bl=1.5): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); return cv2.GaussianBlur(F(m) / 255, (0, 0), bl) if bl else F(m) / 255
rs = np.random.RandomState(4)
def nz(s, k=3):
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        for _ in range(7): a, b = rs.randint(-s * 2 ** o, s * 2 ** o + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = nz(3), nz(4), nz(7); smp = lambda T, u, v, sc: cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR)
RL = [(0, 340), (1030, 282), (1060, 272), (1120, 266), (1170, 262), (1230, 262), (1290, 268), (1330, 220), (1456, 218)]; yr = np.interp(np.arange(W), [p[0] for p in RL], [p[1] for p in RL]).astype(F)
SM = pg([(1085, 285), (1100, 200), (1140, 110), (1210, 30), (1250, -40), (1500, -40), (1500, 60), (1400, 130), (1330, 180), (1290, 275)], 16) * np.clip((yr - 2 - Y) / 10, 0, 1)
WIN = [(1040, 312, 1148, 362), (1188, 308, 1306, 358)]; WA = np.maximum.reduce([pg([(a, b), (c, b), (c, d), (a, d)], 2) for a, b, c, d in WIN]); HOT = np.clip((Rr - B - 60) / 80, 0, 1); WA = WA * np.clip(cv2.GaussianBlur(HOT, (0, 0), 3) * 1.6, 0, 1)
JETS = [((1073, 455), (1085, 400), (1124, 350)), ((1306, 458), (1290, 405), (1240, 352))]; JU, JM = np.zeros((H, W), F), np.zeros((H, W), F)
for a, b, c in JETS:
    L = 0; pr = np.array(a, float)
    for t in np.linspace(0, 1, 120):
        p = (1 - t) ** 2 * np.array(a) + 2 * t * (1 - t) * np.array(b) + t * t * np.array(c); L += np.hypot(*(p - pr)); pr = p; r = 4 + 20 * t; y0, x0 = int(p[1] - r), int(p[0] - r); s = np.s_[y0:y0 + int(2 * r) + 2, x0:x0 + int(2 * r) + 2]; k = np.clip(1.2 - np.hypot(X[s] - p[0], Y[s] - p[1]) / r, 0, 1); q = k > JM[s]; JU[s] = np.where(q, L, JU[s]); JM[s] = np.maximum(JM[s], k)
JA = np.clip((I0.min(2) - 105) / 90, 0, 1) * np.clip(JM * 1.8, 0, 1)
RF = np.clip((Y - 500) / 40, 0, 1) * np.clip((Rr - B - 40) / 90, 0, 1); ppl = pg([(700, 480), (990, 480), (1000, 560), (960, 1000), (700, 1000)], 3) + pg([(990, 575), (1215, 575), (1215, 740), (1215, 1000), (980, 1000)], 3) + pg([(270, 530), (390, 530), (390, 900), (270, 900)], 3) + pg([(400, 730), (710, 730), (710, 930), (400, 930)], 5) + pg([(455, 620), (635, 620), (635, 760), (455, 760)], 3) + pg([(20, 400), (440, 400), (440, 590), (20, 590)], 3) + pg([(760, 400), (1390, 400), (1390, 560), (760, 560)], 3); RF *= np.clip(1 - ppl, 0, 1)
BC = [(330, 424, 0.), (370, 424, .5), (800, 423, .25), (842, 423, .75)]; BG = [(np.exp(-((X - x) ** 2 + (Y - y) ** 2 * 1.4) / (2 * 9 ** 2)), np.exp(-((X - x) ** 2 + (Y - y) ** 2 * 1.3) / (2 * 42 ** 2)), p) for x, y, p in BC]
# 모니터
Q4 = F([(1019, 594), (1185, 596), (1184, 708), (1006, 706)]); SC = np.clip((F(I0[..., 0]) - I0[..., 2] * 1.25 - 20) / 24, 0, 1) * pg(Q4 + F([(-4, -4), (4, -4), (4, 4), (-4, 4)]), 0); u_ = np.uint8(SC > .5); u_ = cv2.morphologyEx(u_, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); SC = cv2.GaussianBlur(F(u_), (0, 0), .8)
FEED = {}
def feed(i):
    if i not in FEED: FEED[i] = F(cv2.imread('../r33/a4/%04d.jpg' % i) if os.path.exists('../r33/a4/%04d.jpg' % i) else cv2.imread('site_a.png'))
    return FEED[i]
def src43(im, z=1.):      # 4:3 드론 화면을 모니터 비율(약 3:2)에 맞춰 자른다
    h, w = im.shape[:2]; cw, ch = w / z, w / z / (176 / 112); return F([((w - cw) / 2, (h - ch) / 2), ((w + cw) / 2, (h - ch) / 2), ((w + cw) / 2, (h + ch) / 2), ((w - cw) / 2, (h + ch) / 2)])
def monitor(o, t):
    k = float(np.clip((t - 3.0) / .35, 0, 1))
    if k <= 0: return o
    z = 1 + 1.3 * (1 - float(LP.sm((t - 3.0) / 2.6))); f = feed(0); im = cv2.resize(f, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); P = src43(im, z); w = cv2.warpPerspective(im, cv2.getPerspectiveTransform(P, Q4), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    fl = 1. if t > 3.5 else .75 + .25 * math.sin(t * 60); m = (SC * k)[..., None]; o = o * (1 - m) + (w * 1.12 * fl + 6) * m; return o + (cv2.GaussianBlur(SC, (0, 0), 26) * (1 - SC) * k)[..., None] * F([46, 30, 22])
def smoke(t):
    o = 0; T = 2.
    for k in (0, .5):
        ph = (t / T + k) % 1; w = 1 - abs(2 * ph - 1); w = w * w * (3 - 2 * w); d = (ph - .5) * T; s = F(np.clip((yr - Y) / 60, 0, 1)); n = smp(T1, X, Y + 60 * (t % LC) / LC * 2.56 * 0, 260); dx = (26 + 10 * n) * s * d; dy = -(44 + 9 * n) * s * d; wob = smp(T2, X + 128 * 0, Y, 120) * 2.6 * s * math.sin(2 * math.pi * (t / LC) + 3 * k); o = o + cv2.remap(I0, F(X - dx + wob), F(np.minimum(Y - dy, yr - 2)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * w
    return o
def wfire(t):
    o = 0; T = .5
    for k in (0, .5):
        ph = (t / T + k) % 1; w = 1 - abs(2 * ph - 1); d = (ph - .5) * T; n = smp(T3, X, Y, 90); dy = 62 * d * (1 + .35 * n); dx = 7 * d * smp(T2, X, Y, 60) + 1.6 * np.sin(2 * math.pi * (t * 2 + Y / 46)); o = o + cv2.remap(I0, F(X + dx), F(np.clip(Y + dy, 306, 362)), cv2.INTER_LINEAR) * w
    return o
def drone(o, i):
    t = i / R; x, y, s, el = LP.pos(t); d = cv2.imread('dr/%04d.png' % i, -1)
    if d is None: return o
    d = F(d); d[..., :3] *= d[..., 3:] / 255; z = s * 2.35 / d.shape[1]; h, w = d.shape[:2]; M = F([[z, 0, x - w / 2 * z], [0, z, y - h / 2 * z]]); q = cv2.warpAffine(cv2.GaussianBlur(d, (0, 0), max(.01, .42 / z)) if z < .7 else d, M, (W, H), flags=cv2.INTER_AREA if z < .5 else cv2.INTER_LINEAR)
    up = float(np.clip((790 - y) / 236, 0, 1)); v = float(np.clip((t - .25) / .8, 0, 1) * np.clip(1 - (t - 2.4) / 1.2, 0, 1)); sh = .62 * (1 - .8 * up) * float(np.clip(1 - (t - 2.5) / 1., 0, 1)); r = 58 + 46 * up; e = np.exp(-(((X - 545) / r) ** 2 + ((Y - 834) / (r * .42)) ** 2) * 1.6); o = o * (1 - sh * e)[..., None]
    if v > 0:      # 프로펠러 바람에 젖은 바닥이 퍼져 나간다
        rr = np.hypot(X - 545, (Y - 836) * 2.3); k = np.exp(-((rr - 150) / 95) ** 2) * (Y > 745); rp = np.sin(rr / 7.5 - t * 34 + 1.2 * smp(T1, X, Y, 140)); o = o * (1 + .17 * v * (1 - .55 * up) * k * rp)[..., None]
    o = o * (1 - q[..., 3:] / 255) + q[..., :3] * F([.90, .89, .94])
    for sx, c, ph in ((-.60, (60, 60, 255), 0), (.60, (90, 255, 110), .5)):      # 항법등
        b = .5 + .5 * max(0, math.cos(2 * math.pi * (t * 1. + ph))) ** 2; lx, ly = x + sx * s, y - .02 * s; g = np.exp(-((X - lx) ** 2 + (Y - ly) ** 2) / (2 * (s * .07 + 1.5) ** 2)); o = o + (g * b * .55)[..., None] * F(c)
    return o
def frame(i, dr=True):
    t = i / R; m = SM[..., None]; o = I0 * (1 - m) + smoke(t) * m; w = WA[..., None]; fl = .5 * math.sin(2 * math.pi * 2.25 * t) * math.sin(2 * math.pi * 1.25 * t + 1) + .3 * math.sin(2 * math.pi * 3.5 * t + 2) + .2 * math.sin(2 * math.pi * 5.75 * t)
    o = o * (1 - w) + wfire(t) * w * (1 + .16 * fl); j = JA; o = o * (1 - j * (.13 + .13 * np.sin(JU / 5.2 - t * 2 * math.pi * 9 + 1.3 * smp(T3, X, Y, 70))) + j * .10 * np.sin(JU / 11 - t * 2 * math.pi * 5))[..., None]
    o = o * (1 + RF * (.11 * fl * (X > 900) + .10 * np.sin(Y / 9. - 2 * math.pi * t * 1.5 + 2.2 * smp(T1, X, Y * 3, 180))))[..., None]
    for g1, g2, p in BG: b = max(0, math.cos(2 * math.pi * (t * 1.25 + p))) ** 3; o = o * (1 - .30 * g1 * (1 - b))[..., None] + (g1 * b)[..., None] * F([50, 60, 150]) + (g2 * b)[..., None] * F([10, 8, 66])
    o = monitor(o, t); return drone(o, i) if dr else o
def push(k, n=30):      # 모니터가 다가와 화면을 채운다 → 드론 영상 첫 장
    u = float(LP.sm((k + 1) / n)) ; b = frame(N - 1); full = F([(0, 0), (W, 0), (W, H), (0, H)]); im = feed(min(k, 0) if 0 else 0); z0 = src43(im, 1.); fr = z0 * (1 - u) + full * u if 0 else None
    # 모니터 네 귀 → 드론 화면(1456 × 1080)에서 모니터에 보이던 네모가 제자리에 오도록
    a = Q4 * (1 - u) + z0 * u if 0 else None; w0 = Q4[1, 0] - Q4[0, 0]; s = (W / w0) ** u; lam = (s - 1) / (W / w0 - 1); D4 = Q4 + (z0 - Q4) * lam; M = cv2.getPerspectiveTransform(Q4, F(D4)); o = cv2.warpPerspective(b, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); v = cv2.warpPerspective(im, cv2.getPerspectiveTransform(z0, F(D4)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = cv2.warpPerspective(SC, M, (W, H)); e = float(np.clip((u - .80) / .2, 0, 1)); m = np.maximum(m, e)[..., None]; v = v * (1.12 - .12 * u) + 6 * (1 - u); return o * (1 - m) + v * m
if __name__ == '__main__':
    a = sys.argv[1:]; wr = lambda f, o: cv2.imwrite(f, np.uint8(np.clip(o, 0, 255)), [1, 96])
    if a[0] == 'still': [wr('st_%s.jpg' % t, frame(int(float(t) * R))) for t in a[1:]]
    elif a[0] == 'pstill': [wr('ps_%s.jpg' % k, push(int(k))) for k in a[1:]]
    elif a[0] == 'push': os.makedirs('p', exist_ok=True); [wr('p/%04d.jpg' % k, push(k)) for k in range(int(a[1]), 30, int(a[2]))]
    else: os.makedirs('o', exist_ok=True); [wr('o/%04d.jpg' % i, frame(i)) for i in range(int(a[0]), N, int(a[1]))]
