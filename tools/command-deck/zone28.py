"""28쪽 영상(2027-01-01 사용자 요청 「28쪽도 같은 그림체로」 · 「파이어라인 통제선도 퀄리티 높혀줘」): 드론에서 본 공장에 제1통제선 → 위험구역 → 제2통제선 → 지휘소 → 시민 자리가 차례로 놓이고(6초), 눈높이로 내려와 안내 대원이 시민을 선 밖으로 데려간다(3초), 그 모습이 8초 되풀이된다.
  python zone28.py still 초 초 … | <몇째> <갈래 수>   (낱장 z8/o/)   바탕: z8/plate · h1raw(사람) · top0(빈 마당) · top1(지휘소 · 시민)"""
import sys, os, cv2, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from zone_tape import Tape, knot; from zone_wide import widen, mp
cv2.setNumThreads(1); S = '/tmp/claude-0/s/181949613437/scratchpad/z29/s/'; F = np.float32; W, H, H2, FPS = 1456, 1080, 1092, 30; K = W / 1448; TP = 6.2832; w8 = TP / 8
TA, XF, T0 = 7.4, .4, 10.4; NF = int(round((T0 + 8) * FPS)); ss = lambda u: u * u * (3 - 2 * u); E = lambda t, a, b: float(ss(min(1, max(0, (t - a) / (b - a)))))
rd = lambda f: F(cv2.resize(cv2.imread(S + f), (W, H2), interpolation=cv2.INTER_LANCZOS4)); Y, X = np.mgrid[0:H2, 0:W].astype(F); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
def reg(Ps, b): m = np.zeros((H2, W), F); [cv2.fillPoly(m, [np.int32(np.array(P) * K)], 1.) for P in Ps]; return bl(m, b) if b else m
box = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]; rs = np.random.RandomState(7)
def tile(s):
    n = np.zeros((H2, W), F)
    for o in range(3):
        k = rs.randint(-3, 4, (12, 2)); p = rs.rand(12) * TP
        for (a, b), q in zip(k, p): n += np.sin(TP * (a * X + b * Y) / (s / (o + 1)) + q) / (o + 1) / (1 + abs(a) + abs(b))
    return n / n.std()
N1, N2 = tile(240), tile(240); roll = lambda n, v, t: np.roll(n, -int(round(v * t)) % 240, 0)
class Live:      # 불 · 연기 · 바닥 빛 · 물줄기 · 경광등이 흐르는 바탕
    def __init__(s, I, fire, smoke, body, lamps, jet=None, hy=400):
        B, G, R = I[..., 0], I[..., 1], I[..., 2]; hot = np.clip((R - B - 60) / 60, 0, 1) * np.clip((R - 120) / 60, 0, 1); s.I = I; s.MF = np.clip(reg(fire, 3) * np.clip(bl(hot, 4) * 2, 0, 1), 0, 1)
        dk = np.clip((125 - (R + G + B) / 3) / 40, 0, 1) * np.clip(1 - (np.maximum(B, R) - G) / 30, 0, 1); s.MS = np.clip(bl(dk, 8) * 1.7, 0, 1) * reg(smoke, 9) * (1 - s.MF); warm = bl(np.clip((R - B - 10) / 60, 0, 1), 3); s.MR = warm * np.clip((Y - hy * K) / 40, 0, 1) * (1 - reg(body, 8)); s.L = lamps; s.J = jet
        f2 = bl(np.clip((G - 72) / 60, 0, 1) * np.clip((R - 185) / 40, 0, 1), .8)[..., None]; s.IF = I * f2 + F([14, 46, 145]) * (1 - f2); s.glow = [(np.mean([p[0] for p in P]) * K, np.mean([p[1] for p in P]) * K) for P in fire]
        if jet: (x0, y0), (x1, y1) = np.array(jet) * K; d = np.hypot(x1 - x0, y1 - y0); s.d = ((x1 - x0) / d, (y1 - y0) / d); U = (X - x0) * s.d[0] + (Y - y0) * s.d[1]; V = -(X - x0) * s.d[1] + (Y - y0) * s.d[0]; s.MJ = np.clip(U / 6, 0, 1) * np.clip((d - U) / 20, 0, 1) * np.clip(1.2 - np.abs(V) / (3 + .14 * np.maximum(U, 0)), 0, 1)
    def flow(s, src, m, vx, vy, n, t, jt=0, a=0, b=0):
        o = 0
        for q in (0, .5): p = (t * n / 8 + q) % 1; d = p - .5; o = o + (1 - abs(2 * p - 1)) * cv2.remap(src, F(X - m * (vx * d + jt * a)), F(Y - m * (vy * d + jt * b)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return o
    def __call__(s, t):
        t = t % 8; a, b = roll(N1, 210, t), roll(N2, 150, t); o = s.I.copy(); q = s.flow(s.I, s.MS, 26, -60, 3, t, 6, a * .2, b * .2); o += (q - o) * s.MS[..., None]
        q = s.flow(s.IF, s.MF, 7, -26, 11, t, 2.4, a, b * .6); fl = 1 + .13 * np.sin(w8 * 9 * t + X / 110) * np.sin(w8 * 5 * t + 1) + .09 * a * s.MF; o += (q * fl[..., None] - o) * s.MF[..., None]; g = .5 + .5 * math.sin(w8 * 9 * t) * math.sin(w8 * 5 * t + 1)
        for x, y in s.glow: o += o * (np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (95 * K) ** 2) * .20 * (g - .35))[..., None] * F([.25, .75, 1.5])
        o *= (1 + s.MR * (.13 * np.sin(w8 * 10 * t + X / 60 + b) + .10 * roll(N1, 60, t)))[..., None]
        if s.J: q = s.flow(o, s.MJ, s.d[0] * 30, s.d[1] * 30, 20, t, .6, a, b); o += (q - o) * s.MJ[..., None]
        for x, y, r, c, ph, n in s.L:
            k = max(0, math.sin(w8 * n * t + ph)) ** 1.5; x, y = x * K, y * K; q = int(r * 5); x0, x1, y0, y1 = max(0, int(x) - q), min(W, int(x) + q), max(0, int(y) - q), min(H2, int(y) + q); gy, gx = np.mgrid[y0:y1, x0:x1].astype(F); d = (gx - x) ** 2 + (gy - y) ** 2; o[y0:y1, x0:x1] += ((np.exp(-d / (r * r)) * .9 + .22 * np.exp(-d / (r * r * 5))) * k)[..., None] * F(c)
        return o
RED, AMB, BLU = (60, 60, 255), (40, 130, 255), (255, 110, 40)
# ── 눈높이
PL = rd('plate.png'); PE = rd('h1raw.png')
GR = Live(PL, [[(1100, 268), (1100, 205), (1125, 170), (1180, 172), (1165, 268)], [(1178, 268), (1180, 205), (1205, 172), (1266, 172), (1250, 268)], box(975, 222, 1068, 378)], [[(1066, -10), (1460, -10), (1322, 145), (1226, 182), (1134, 197), (1120, 138)]], [box(125, 340, 480, 945), box(50, 290, 430, 540), box(385, 420, 665, 600), box(10, 650, 110, 880), box(625, 650, 725, 880), box(1340, 650, 1440, 880), box(630, 380, 1440, 455)], [(150, 307, 9, RED, 0, 12), (270, 327, 9, RED, 2, 12), (697, 279, 7, RED, 1, 12)], ((884, 340), (1005, 282)), 400)
FAR = Tape([(x * K, y * K) for x, y in ((645, 402), (797, 402), (949, 402), (1073, 401), (1169, 400), (1283, 399), (1385, 398), (1480, 397))], 4.6, 2, H2, W, .4); NY = 680 * K; NX = (60, 675, 1389); NEAR = Tape([(-560 * K, NY)] + [(x * K, NY) for x in NX] + [(2010 * K, NY)], 16.5, 13, H2, W, .8)
CU = rd('cut4.png'); mg = np.clip((np.minimum(CU[..., 2], CU[..., 0]) - CU[..., 1] - 50) / 120, 0, 1); ca = cv2.GaussianBlur(cv2.erode(F(mg < .5), np.ones((3, 3))), (0, 0), .8)      # 사람만 떼어 낸 그림(분홍 바탕)
sp = np.maximum(np.minimum(CU[..., 2], CU[..., 0]) - CU[..., 1], 0) * (cv2.erode(ca, np.ones((9, 9))) < .98); CU[..., 0] -= sp; CU[..., 2] -= sp * .6; _g = lambda a: cv2.cvtColor(np.uint8(np.clip(a, 0, 255)), cv2.COLOR_BGR2GRAY)
fl = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(_g(CU * ca[..., None] + PE * (1 - ca[..., None])), _g(PE), None); fl = cv2.medianBlur(fl, 5); w_ = bl(ca, 15) + 1e-3; fl = np.dstack([bl(fl[..., c] * ca, 15) / w_ for c in (0, 1)]); print('어긋남', [round(float(np.percentile(np.abs(fl[ca > .9]), q)), 2) for q in (50, 95, 99)])
inn = cv2.GaussianBlur(cv2.erode(ca, np.ones((9, 9))), (0, 0), 2)[..., None]; WP = cv2.remap(PE, X + fl[..., 0], Y + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q_ = ca > .9; gain = WP[q_].mean(0) / CU[q_].mean(0); PE = WP * inn + CU * gain * (1 - inn); MP = ca[..., None]      # 속은 원본 색, 가장자리는 떼어 낸 그림
SP = {n: np.load(S + f'walk_{n}.npz') for n in ('guide', 'worker', 'man', 'woman')}; SP = {n: (z['Q'].astype(F), float(z['h']), (float(z['step']) - .125 * float(z['h'])) * 2) for n, z in SP.items()}
WK = [('woman', 1283, 944, 458, .25, 0), ('man', 1180, 944, 500, .75, 42), ('worker', 1032, 942, 512, .25, 57), ('guide', 772, 938, 556, .75, 0)]; D0 = 660.; TW = 2.5; V = 300.      # 멈추는 자리(가운데 x, 발 y, 키 px, 멈출 때의 걸음 · 두 발이 모인 때, 나란히 걷던 자리에서 더 걷는 거리)
def dist(t): a = .55; u = TW - t; return 0. if u <= 0 else V * (u - a / 2) if u > a else V * u * u / (2 * a)      # 남은 거리: 마지막에 서서히 멈춘다
def people(o, t):
    k = E(t, TW - .07, TW + .07); DD = dist(t)
    if k < 1:
        for n, x, y, h, ph, ex_ in WK:
            D_ = DD * (1 + ex_ / D0)
            Q, hh, stride = SP[n]; s = h * K / hh; p = ph - D_ / (stride * s); A = Q[(int(round(p * len(Q))) if DD > 150 else 2 * int(round(p * len(Q) / 2))) % len(Q)]      # 느려지면 그린 자세만 쓴다
            cx, by = (x - D_) * K, y * K; M = np.float64([[s, 0, cx - s * 280], [0, s, by - s * 880]])
            e = np.exp(-((X - cx) / (.17 * h)) ** 2 - ((Y - by + 4) / (.022 * h)) ** 2); o *= (1 - .5 * (1 - k) * e)[..., None]
            r = cv2.warpAffine(A[::-1], np.float64([[s, 0, cx - s * 280], [0, s * .7, by - 8 - s * .7 * 19]]), (W, H2), flags=cv2.INTER_AREA); m = r[..., 3:] / 255 * .10 * (1 - k) * np.clip(1 - (Y[..., None] - by) / 190, 0, 1); o = o * (1 - m) + r[..., :3] * m / np.maximum(r[..., 3:] / 255, .02) * (r[..., 3:] > 5)
            r = cv2.warpAffine(A, M, (W, H2), flags=cv2.INTER_AREA); kk = 1 - k ** 4; m = r[..., 3:] / 255 * kk; o = o * (1 - m) + r[..., :3] * F([1.0, .99, .97]) * kk      # 서 있는 모습이 위에 다 덮일 때까지 비치지 않게
    if k <= 0: return o
    for x, y, h in ((760, 938, 540), (985, 944, 500), (1130, 944, 490), (1275, 944, 470)): o = o * (1 - .5 * k * np.exp(-((X - x * K) / (.17 * h)) ** 2 - ((Y - y * K + 4) / (.022 * h)) ** 2))[..., None]      # 발밑 그늘
    return o * (1 - MP * k) + PE * MP * k
HAND = [(150, 462, 62, 5.5, 2, 0.), (968, 480, 70, 4.5, 3, 1.2)]      # 안전담당의 손바닥 · 안내 대원의 손
def ground(t):      # t = 눈높이 장면이 시작된 뒤
    g = t + TA - XF - T0; o = GR(g); FAR.draw(o, g % 8); NEAR.draw(o, g % 8); [knot(o, x * K, NY, 16.5) for x in NX]; o = people(o, t); dx = np.zeros((H2, W), F); dy = dx.copy()
    for x, y, r, a, n, ph in HAND: q = np.exp(-(((X - x * K) ** 2 + (Y - y * K) ** 2) / (r * r)) ** 1.5) * (1 if x < 500 else E(t, TW, TW + .5)); dx += q * a * .55 * math.sin(w8 * n * 2 * g + ph); dy += q * a * math.sin(w8 * n * g + ph)
    o = cv2.remap(o, X + dx, Y + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); z = 1 + .10 * (1 - E(t, -.3, 3.0))
    return o if z < 1.0005 else cv2.warpAffine(o, np.float64([[z, 0, (1 - z) * 700], [0, z, (1 - z) * 620]]), (W, H2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# ── 위에서
up = lambda I: F(cv2.resize(I, (W, H2), interpolation=cv2.INTER_LANCZOS4)); R0, R1, RF = [cv2.imread(S + n) for n in ('top0.png', 'top1.png', 'fac.png')]; W0 = widen(R0); P0 = up(W0); ml = lambda L: [mp(p) for p in L]
TO = Live(P0, [ml(q) for q in ([(926, 338), (926, 270), (950, 240), (1002, 240), (992, 338)], [(1004, 338), (1006, 270), (1030, 240), (1082, 240), (1070, 338)], box(752, 275, 828, 365))], [ml([(935, 262), (1004, 107), (1042, -10), (1440, -10), (1226, 153), (1134, 245), (1057, 272)])], [ml(box(300, 360, 600, 500))], [(*mp((359, 382)), 8, RED, 0, 12)], None, 400)
IN = ml([(275, 324), (76, 714), (1373, 714), (1159, 316)]); OU = [(-4, 640), (6, 872), (1442, 872), (1452, 640)]      # 제1통제선은 전과 같은 자리, 마당만 넓다
def along(P, n=500): P = np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, d[-1], n); return np.c_[np.interp(u, d, P[:, 0]), np.interp(u, d, P[:, 1])] * K
def diff(A, B, b, th, lo=None):      # 바탕과 다른 곳만 떼어 낸 자리(부드러운 테두리)
    d = cv2.GaussianBlur(np.abs(F(A) - F(B)).max(2), (0, 0), .8); m = cv2.morphologyEx(np.uint8(d > th), cv2.MORPH_CLOSE, np.ones((5, 5))); z = np.zeros_like(m); z[b[1]:b[3], b[0]:b[2]] = 1; m = m * z; nl, lb, st, _ = cv2.connectedComponentsWithStats(m); m = F(np.isin(lb, [i for i in range(1, nl) if st[i, 4] >= 260])); return np.clip(cv2.GaussianBlur(m, (0, 0), .9) * 1.15, 0, 1)
def move(b, cx, by, s):      # 넓히기 전 그림에서 떼어 새 자리에 놓는다(가운데 x, 발 y, 배율)
    m = diff(R1, R0, b, 24 if b[0] == 1185 else 30); M = np.float64([[s * K, 0, (cx - s * (b[0] + b[2]) / 2) * K], [0, s * K, (by - s * b[3]) * K]]); A = cv2.warpAffine(F(R1) * m[..., None], M, (W, H2), flags=cv2.INTER_AREA); a = cv2.warpAffine(m, M, (W, H2), flags=cv2.INTER_AREA)[..., None]; return A, a, (lambda x, y: ((cx + (x - (b[0] + b[2]) / 2) * s), by + (y - b[3]) * s))
CP, OF, CZ, PC = move((350, 740, 635, 846), 628, 777, .96), move((975, 765, 1130, 870), 1362, 846, .96), move((1185, 901, 1334, 1002), 740, 1008, .92), move((66, 985, 285, 1082), 250, 1083, .92)
FU = 23      # 시설을 이만큼 위로
# 제2통제선 안 시설 넷(긴급구조대응계획 72쪽): 현장응급의료소 · 임시영안소 · 언론브리핑 · 자원대기소
_im = np.array(Image.open('/tmp/claude-0/s/181949613437/scratchpad/lg/inc.png').convert('RGBA')); RF = F(np.r_[RF[FU:], RF[-FU:]])
for lx, ly, lr in ((1005.5, 750 - FU, 5.6),):      # 펌프차 운전석 앞문의 인천소방 로고
    s_ = 2 * lr / _im.shape[1]; L_ = cv2.warpAffine(F(_im), np.float64([[s_, 0, lx - lr], [0, s_, ly - lr * _im.shape[0] / _im.shape[1]]]), (1448, 1086), flags=cv2.INTER_AREA); a_ = L_[..., 3:] / 255; RF = RF * (1 - a_) + L_[..., 2::-1] * .93 * a_
def amb119():      # 우리 119 구급차(레퍼런스 옆모습): 운전석 쪽이 보이게 뒤집되 119 글자와 로고는 바로 세운다
    a = np.array(Image.open('/home/user/wt-fix/taestep/media/iso/firstin-s-side-amb-a-i.webp').convert('RGBA')).astype(F); h, w = a.shape[:2]; b = a[:, ::-1].copy()
    for x0, y0, x1, y1 in ((.085, .315, .265, .485), (.575, .630, .665, .785)):
        x0, x1, y0, y1 = int(x0 * w), int(x1 * w), int(y0 * h), int(y1 * h); p = a[y0:y1, x0:x1]; q = np.minimum(np.minimum(np.arange(x1 - x0), np.arange(x1 - x0)[::-1])[None], np.minimum(np.arange(y1 - y0), np.arange(y1 - y0)[::-1])[:, None]).clip(0, 5)[..., None] / 5.; X0 = w - x1; b[y0:y1, X0:X0 + x1 - x0] = b[y0:y1, X0:X0 + x1 - x0] * (1 - q) + p * q
    return b
RF[640:803 - FU + 12, 203:345] = W0[640:803 - FU + 12, 203:345]; _a = amb119(); _w = 126; _h = round(_a.shape[0] * _w / _a.shape[1]); _a = cv2.resize(_a, (_w, _h), interpolation=cv2.INTER_AREA); ax_, ay_ = 207, 797 - FU - _h
e_ = np.exp(-((np.mgrid[0:1086, 0:1448][1] - ax_ - _w / 2) / (_w * .50)) ** 6 - ((np.mgrid[0:1086, 0:1448][0] - ay_ - _h) / 5.) ** 2); RF *= F(1 - .62 * e_)[..., None]; q_ = _a[..., 3:] / 255; RF[ay_:ay_ + _h, ax_:ax_ + _w] = RF[ay_:ay_ + _h, ax_:ax_ + _w] * (1 - q_) + _a[..., 2::-1] * F([.90, .82, .86]) * q_
def fac(b): m = diff(RF, W0, b, 17); m *= np.clip((803 - FU - np.mgrid[0:1086, 0:1448][0]) / 9, 0, 1).astype(F); return F(up(np.uint8(np.clip(RF, 0, 255)))) * cv2.resize(m, (W, H2))[..., None], cv2.resize(m, (W, H2))[..., None], None
FC = [fac(b) for b in ((55, 635, 340, 790), (352, 635, 480, 790), (775, 660, 952, 790), (970, 660, 1300, 790))]
def rope(o, Q, hh):      # 옆으로 뻗은 띠: 바닥 그림자 · 노란 띠 · 눌려 보이는 글자, 멀수록 가늘게
    if len(Q) < 2: return
    A, B, C = [np.zeros((H2, W), np.uint8) for _ in range(3)]; L = 0.; nx = 0.; q = lambda x, y: (int(x * 16), int(y * 16))
    for (x0, y0), (x1, y1) in zip(Q[:-1], Q[1:]):
        w = hh * (.34 + .66 * (y1 / K - 250) / 632); up = w * 1.5; cv2.line(C, q(x0, y0 + w), q(x1, y1 + w), 255, max(1, round(w)), cv2.LINE_AA, 4); cv2.line(A, q(x0, y0 - up), q(x1, y1 - up), 255, max(2, round(w * 1.7)), cv2.LINE_AA, 4); d = math.hypot(x1 - x0, y1 - y0); L += d
        if (L / w) % 6.2 < 2.2 and (L / w) % .8 < .5: cv2.line(B, q(x0, y0 - up), q(x1, y1 - up), 255, max(1, round(w * .8)), cv2.LINE_AA, 4)      # 옆으로 누운 띠: 글자가 눌려 보이는 모양
    o *= (1 - .45 * bl(C, 1.6) / 255)[..., None]; a = F(A)[..., None] / 255; o *= 1 - a; o += F([14, 190, 245]) * a; b = np.minimum(F(B), F(A))[..., None] / 255 * .9; o *= 1 - b; o += F([24, 24, 26]) * b
FT = {}
def posts(o, P, tip, hh, k):      # 위에서 본 검은 차단봉: 둥근 받침 · 봉 · 머리. 띠가 지나간 데까지만 선다
    A = np.zeros((H2, W), np.uint8); B = A.copy(); C = A.copy(); q = lambda x, y: (int(x * 16), int(y * 16)); P = np.array(P, float) * K; L = [0.] + list(np.cumsum(np.hypot(*np.diff(P, axis=0).T)))
    for j in range(len(P) - 1):
        n = max(1, round((L[j + 1] - L[j]) / (118 if j == 1 else 84)))
        for i in range(n + (j == len(P) - 2)):
            if (L[j] + (L[j + 1] - L[j]) * i / n) > L[-1] * k + 1: continue
            x, y = P[j] + (P[j + 1] - P[j]) * i / n; w = hh * (.34 + .66 * (y / K - 250) / 632); y0 = y + w * 1.5; cv2.ellipse(C, q(x + w * .3, y0 + w * .35), (int(w * 1.35 * 16), int(w * .62 * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); cv2.ellipse(A, q(x, y0), (int(w * 1.05 * 16), int(w * .45 * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); cv2.line(A, q(x, y0), q(x, y - w * 2.9), 255, max(2, round(w * .5)), cv2.LINE_AA, 4); cv2.line(B, q(x - w * .12, y0 - w * .3), q(x - w * .12, y - w * 2.8), 255, 1, cv2.LINE_AA, 4)
    o *= (1 - .5 * bl(C, 1.5) / 255)[..., None]; a = F(A)[..., None] / 255; o *= 1 - a; o += F([40, 36, 36]) * a; o += F([70, 70, 84]) * (F(B)[..., None] / 255) * .6
def line3(o, P, k, hh, t):      # 왼쪽 옆 → 앞(글자가 든 파이어라인) → 오른쪽 옆 차례로 놓인다
    if k <= 0: return
    Q = along(P, 900); n = max(2, int(len(Q) * k)); m = np.zeros((H2, W), np.uint8); cv2.polylines(m, [np.int32(Q[:n])], False, 255, 40); posts(o, P, Q[n - 1], hh, n / 900); (ax, ay), (bx, by) = P[1], P[2]; x = Q[n - 1][0]; fr = np.where((Q[:, 1] >= ay * K - .5))[0]; a, b = fr[0], fr[-1]
    rope(o, Q[:min(n, a + 1)], hh)
    if n > b: rope(o, Q[b:n], hh)
    if n > a:
        if hh not in FT: FT[hh] = Tape([(ax * K + (bx - ax) * K * i / 6, (ay - hh * 1.5) * K) for i in range(7)], hh, 1.5, H2, W, .35)
        FT[hh].draw(o, t, None if n > b else x)
    if k < 1: x, y = Q[n - 1]; e = np.exp(-((X - x) ** 2 + (Y - y + hh) ** 2) / 24 ** 2); o += e[..., None] * F([60, 190, 255]) * .8
ZN = reg([ml([(275, 330), (190, 440), (84, 700), (1365, 700), (1240, 440), (1159, 322), (1152, 440), (1175, 448), (1175, 455), (250, 455), (250, 448), (288, 440)])], 3); ft = lambda z: ImageFont.truetype('/home/user/test901227/.claude/skills/bookforge/assets/fonts/Pretendard-Bold.ttf', z)
def tag(im, x, y, s, a, c, z=34, line=None):
    if a <= 0: return
    lay = Image.new('RGBA', im.size); d = ImageDraw.Draw(lay); f = ft(z); l = f.getlength(s) / 2 + 20; h = z * .86; x = min(max(x, l + 14), W - l - 14); y += 14 * (1 - a); A = int(255 * a)
    if line: d.line((line[0], line[1], x, y), fill=(255, 255, 255, A), width=3); d.ellipse((line[0] - 6, line[1] - 6, line[0] + 6, line[1] + 6), fill=(255, 255, 255, A))
    d.rounded_rectangle((x - l, y - h, x + l, y + h), 8, fill=(*c, int(242 * a))); d.text((x, y), s, font=f, fill=(255, 255, 255, A), anchor='mm'); im.paste(lay, (0, 0), lay)
NV, OG, RD_ = (13, 19, 38), (196, 78, 15), (176, 34, 30)
def top(t):
    o = TO(t); k = E(t, 1.5, 2.1); q = (.5 + .5 * np.sin((X + Y) / 9.)) * .10 + .24; o = o * (1 - (ZN * k * q)[..., None]) + F([40, 40, 235]) * (ZN * k * q)[..., None]; line3(o, IN, E(t, .5, 1.6), 8.5, t)
    for (A_, M, _), a in ((CP, 3.3), (FC[3], 3.65), (FC[0], 4.0), (FC[1], 4.35), (FC[2], 4.7), (OF, 5.05), (PC, 5.05), (CZ, 5.3)):
        e = E(t, a, a + .3)
        if e > 0: o = o * (1 - M * e) + A_ * e
    line3(o, OU, E(t, 2.2, 3.2), 10.5, t)      # 안전담당은 선 안쪽이라 띠가 앞에 온다
    if t > 3.4:
        for (x, y), r, c, ph, t_ in ((CP[2](434, 767), 8, RED, 0, 3.5), (PC[2](162, 1010), 7, BLU, 1, 5.2), (PC[2](180, 1010), 7, RED, 4, 5.2), ((1013, 689), 7, RED, 2, 3.9), ((240, 714), 6, RED, 3, 4.2), ((296, 712), 6, RED, 0, 4.2)): b = max(0, math.sin(w8 * 12 * t + ph)) * E(t, t_, t_ + .5); o += (np.exp(-((X - x * K) ** 2 + (Y - y * K) ** 2) / r ** 2) * b)[..., None] * F(c)
    z = 1.16 - .16 * E(t, 0, 2.6); cx, cy = 728, 440; M = np.float64([[z, 0, cx - z * cx], [0, z, cy - z * cy]]); M[1, 2] = min(M[1, 2], 0); o = cv2.warpAffine(o, M, (W, H2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); w1 = lambda x, y: (z * x * K + M[0, 2], z * y * K + M[1, 2]); w = lambda x, y: w1(*mp((x, y)))
    im = Image.fromarray(np.uint8(np.clip(o[..., ::-1], 0, 255))); a = E(t, 1.7, 2.1)
    if a > 0:      # 벽에서 제1통제선까지: 무너져도 닿지 않는 거리
        d = ImageDraw.Draw(im); x0, y0 = w(900, 470); x1, y1 = w(900, 700); y1 = y0 + (y1 - y0) * a; c = (255, 255, 255)
        for j in range(int((y1 - y0) / 20)): d.line((x0, y0 + 20 * j, x0, y0 + 20 * j + 12), fill=c, width=4)
        d.polygon([(x0, y0 - 8), (x0 - 10, y0 + 10), (x0 + 10, y0 + 10)], fill=c); d.polygon([(x0, y1 + 8), (x0 - 10, y1 - 10), (x0 + 10, y1 - 10)], fill=c)
        tag(im, *w(1068, 585), '무너져도 닿지 않게', E(t, 1.9, 2.3), NV, 32)
    tag(im, *w(560, 585), '위험구역', E(t, 1.6, 2.0), RD_, 36); tag(im, *w(190, 656), '제1통제선', E(t, 1.2, 1.5), OG, 34); tag(im, *w1(104, 930), '제2통제선', E(t, 2.8, 3.1), OG, 34)
    for x, s_, a_ in ((628, '현장지휘소', 3.4), (1128, '자원대기소', 3.8), (190, '현장응급의료소', 4.15), (417, '임시영안소', 4.5), (864, '언론브리핑', 4.85)): tag(im, *w1(x, 808), s_, E(t, a_, a_ + .3), NV, 31)
    tag(im, *w1(262, 676), '보건소', E(t, 4.25, 4.55), (17, 104, 66), 27)
    tag(im, *w1(1310, 930), '제2통제선은 경찰', E(t, 5.2, 5.5), NV, 31); tag(im, *w1(935, 966), '시민은 선 밖', E(t, 5.5, 5.8), NV, 34); tag(im, 128, 48, '한눈에 보기', E(t, .1, .4), NV, 36)
    return F(np.array(im)[..., ::-1])
TS_ = 6.5      # 위에서 본 장면은 여기서 멈춰 되풀이하고, 눈높이 장면은 둘째 영상(2027-01-02 사용자 요청 「통제선 이미지 나올 때 멈추고 클릭하면 질문」)
def frame(n, a=False):
    t = n / FPS
    if a: return np.uint8(np.clip(top(t)[:H], 0, 255))
    if t < TA - XF: o = top(t)
    elif t < TA:      # 아래로 내려가듯 번지며 바뀐다
        k = E(t, TA - XF, TA); b = lambda a, q: cv2.blur(cv2.blur(F(a), (1, q)), (1, q)); q = lambda s: 1 + 2 * int(60 * s); o = b(top(t), q(k)) * (1 - k) + b(np.clip(ground(t - TA + XF), 0, 255), q(1 - k)) * k
    else: o = ground(t - TA + XF)
    return np.uint8(np.clip(o[:H], 0, 255))
if __name__ == '__main__':
    os.makedirs(S + 'o', exist_ok=True)
    if sys.argv[1] == 'still': q = [cv2.resize(frame(int(float(t) * FPS)), (936, 694), interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]; q += [q[0] * 0] * (-len(q) % 2); cv2.imwrite(S + '../out/k.jpg', np.vstack([np.hstack(q[k:k + 2]) for k in range(0, len(q), 2)]), [1, 92]); print(NF, T0)
    else:      # python zone28.py <A|B> <몇째> <갈래 수>
        A_ = sys.argv[1] == 'A'; a, b = map(int, sys.argv[2:4]); n0, n1 = (0, int((TS_ + 8) * FPS)) if A_ else (int(round((TA - XF) * FPS)), NF); D_ = S + '../o%s/' % sys.argv[1]; os.makedirs(D_, exist_ok=True)
        for n in range(n0 + a, n1, b):
            f = D_ + f'{n - n0:04d}.jpg'
            if not os.path.exists(f): cv2.imwrite(D_ + f'tmp{a}.jpg', frame(n, A_), [1, 97]); os.replace(D_ + f'tmp{a}.jpg', f)
