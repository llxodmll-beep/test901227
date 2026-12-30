"""17쪽 「출동 중」 2판(2026-12-30): 옆에서 함께 달리는 카메라. 지휘차를 가까이 잡았다가 물러나면 뒤의 구조공작차 · 구조버스와, 앞쪽 하늘의 연기가 드러난다. 5초부터 6초 되풀이.
  python op_go.py            영상 + 첫 화면(p) · 마지막 화면(e)      python op_go.py 0 1.5 4 …   그때만 시험 그림"""
import os, sys, math, subprocess, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
import op_fire as O
from op_pose import key
F = np.float32; W, H = 1920, 1080; SC = '/tmp/claude-0/s/181949613437/scratchpad/'; G = SC + 'gof/'; FPS, T0, P, V = 25, 5, 6., 14.; LP = P * V; cv2.setNumThreads(1); TAU = 2 * math.pi
FOC, EYE, HZ, ZC = 1000., 2.8, 742., 17.5; PX = FOC / ZC      # 차 옆면까지 17.5 m
E = lambda u: (lambda v: v * v * v * (v * (6 * v - 15) + 10))(min(1., max(0., u)))
R = np.random.RandomState(5)
def load(n):
    c, a = key(cv2.imread(G + f'g_{n}/out.png')); a = cv2.erode(a, np.ones((3, 3))); return np.dstack([c * a[..., None], a * 255]).astype(F)
# ── 차 ──
CAR = {}
for n, k, L, wh in (('cmd', 'cmdS', 5.15, [(373, 764, 116), (1363, 767, 113)]), ('res', 'resS', 7.9, [(401, 787, 118), (1267, 787, 116)]), ('bus', 'busS', 7.4, [(457, 717, 106), (1577, 717, 105)])):
    q = load(k)
    if n == 'res':      # 달릴 때는 장비함 셔터를 닫는다
        x0, x1, y0, y1 = 716, 1088, 366, 652; s = q[366:652, 180:300].copy(); s = cv2.resize(s.mean(1, keepdims=True), (x1 - x0, y1 - y0)); u = np.linspace(0, 1, x1 - x0)[None, :, None]; s[..., :3] *= .93 + .10 * np.sin(u * 3.0) ; s[..., 3] = 255; s[:, :4, :3] *= .5; s[:, -4:, :3] *= .5; s[-7:, :, :3] *= .55; q[y0:y1, x0:x1] = s
    m = q[..., 3] > 128; xs = np.nonzero(m.any(0))[0]; gy = np.nonzero(m.any(1))[0][-1] - 5; CAR[n] = dict(q=q, L=L, x0=xs[0], x1=xs[-1], gy=gy, wh=wh, k=L / (xs[-1] - xs[0]))
GAP = 2.3; XC = {}; x = 12.6      # 앞(오른쪽)에서부터 지휘차 → 구조공작차 → 구조버스
for n in ('cmd', 'res', 'bus'): XC[n] = x; x -= CAR[n]['L'] + GAP
LAMP = dict(cmd=[(930, 224), (1105, 224)], res=[(1245, 213), (1368, 213)], bus=[(1530, 90), (1625, 90)]); HEADL = dict(cmd=[(1548, 600), (1573, 731)], res=[(1525, 620), (1540, 727)], bus=[(1852, 592)])
# ── 길가 공장: 세 채를 차례 바꿔 여섯 채로, 되풀이 길이 = 6초 달린 거리 ──
fac = load('fac1'); fh, fw = fac.shape[:2]; PM = fw / 44.; ga = (fac[..., 3] > 60).sum(0); cut = [0] + [int(np.argmin(ga[a:b]) + a) for a, b in ((640, 760), (1420, 1530))] + [fw]
B = [fac[:, a + (5 if a else 0):b - 4] for a, b in zip(cut, cut[1:])]; seqB = [B[0], B[1], B[2], B[1][:, ::-1] * F([1.05, .97, .90, 1]), B[0][:, ::-1] * F([.92, .96, 1.0, 1])]
gap = max(1, int((LP * PM - sum(b.shape[1] for b in seqB)) / len(seqB))); TEX = np.zeros((fh, int(LP * PM), 4), F); x = 0
for b in seqB:
    w = min(b.shape[1], TEX.shape[1] - x); TEX[:, x:x + w] = b[:, :w]; x += b.shape[1] + gap
hw = int(3.1 * PM); wx_ = np.arange(TEX.shape[1]); wall = np.repeat(F([112, 114, 118])[None, None] * (1 + .05 * np.sin(wx_ / 31.)[None, :, None]) * np.where(wx_ % 98 < 4, .72, 1.)[None, :, None], hw, 0) * (1 - .22 * np.linspace(0, 1, hw)[:, None, None] ** 3); wall[:8] *= 1.18; wall[8:13] *= .7
lo = TEX[-hw:]; al = np.clip((lo[..., 3:] - 128) / 127, 0, 1); cl = np.where(lo[..., 3:] > 1, lo[..., :3] / np.maximum(lo[..., 3:], 1) * 255, 0); TEX[-hw:] = np.dstack([wall * (1 - al) + cl * al, np.full(lo.shape[:2], 255)])
TEX[..., :3] *= .90
# 먼 공장 줄: 같은 재료를 작고 푸르게
FAR = cv2.resize(TEX, None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA); FAR = np.roll(FAR, 400, 1); FAR[..., :3] = FAR[..., :3] * .42 + F([118, 92, 80]) * FAR[..., 3:] / 255 * .55
# ── 전봇대와 전선(길 건너 보도) ──
QM = 60.; QH = int(10.6 * QM); QW = int(LP * QM); POLE = np.zeros((QH, QW, 4), F); LN_ = np.zeros((QH, QW), np.uint8); ps = [int(QW * (a + .5) / 3) for a in range(3)]
for a in range(4):
    x0 = ps[a] if a < 3 else ps[0] + QW; xa = ps[a - 1] if a else ps[2] - QW
    for yy0 in (.62, .62, 1.5): 
        for dx in ((-.8, .8) if yy0 < 1 else (0,)):
            u = np.linspace(0, 1, 80); X = xa + (x0 - xa) * u + dx * QM * .6; Y = yy0 * QM + 4 * (.55 * QM) * u * (1 - u); cv2.polylines(LN_, [np.int32(np.stack([X * 8, Y * 8], 1))], False, 255, 2, cv2.LINE_AA, 3)
POLE[..., :3] = F([44, 38, 36]); POLE[..., 3] = LN_ * .85; POLE[..., :3] *= POLE[..., 3:] / 255
for x0 in ps:
    def bar(a, b, c, d, col, vert=True):
        n = (b - a) if vert else (d - c); g = np.sin(np.linspace(.35, 2.6, max(1, n))); g = (.45 + .6 * g); q = (g[None, :, None] if vert else g[:, None, None]) * F(col); POLE[c:d, a:b] = np.dstack([np.broadcast_to(q, (d - c, b - a, 3)), np.full((d - c, b - a), 255)])
    for yy0 in (.75, 1.6): bar(x0 - int(1.0 * QM), x0 + int(1.0 * QM), int(yy0 * QM), int(yy0 * QM) + 8, (92, 88, 86), False)
    for dx in (-.85, -.45, .45, .85): bar(x0 + int(dx * QM) - 4, x0 + int(dx * QM) + 4, int(.5 * QM), int(.75 * QM), (190, 190, 186))
    bar(x0 + 9, x0 + 9 + int(.55 * QM), int(2.1 * QM), int(3.0 * QM), (120, 118, 112)); bar(x0 - 10, x0 + 10, int(.3 * QM), QH, (150, 150, 152)); 
    for q in range(6): POLE[QH - 70 - q * 22:QH - 59 - q * 22, x0 - 10:x0 + 10, :3] = F([30, 176, 226]) if q % 2 else F([34, 34, 36])
# ── 하늘 · 산 ──
SKY = np.zeros((H, W, 3), F); y = np.arange(H, dtype=F); 
for c, (a, b, d) in enumerate(((128, 196, 170), (70, 136, 178), (42, 104, 226))): SKY[..., c] = np.interp(y, [0, 430, 700, H], [a, b, d, d])[:, None]
xx = np.arange(W, dtype=F)
for amp, base, col, s in ((46, 650, (150, 122, 112), 1.), (34, 684, (116, 94, 86), 2.3)):
    r = base - amp * (.5 + .5 * np.sin(xx / 260 * s + s)) - amp * .5 * np.sin(xx / 97 * s + 2 * s) - 5 * np.sin(xx / 21 + s); m = np.clip(y[:, None] - r[None], 0, 1)[..., None]; SKY = SKY * (1 - m) + F(col) * (1 + .10 * O.noise(H, W, 9, int(s * 7))[..., None] if False else 1) * m
# ── 바닥: 거리마다 다른 빠르기로 흐른다 ──
def wnoise(h, w, s):      # 가장자리가 이어지는 잡음
    n = cv2.GaussianBlur(np.tile(R.randn(h, w).astype(F), (3, 3)), (0, 0), s)[h:2 * h, w:2 * w]; return n / n.std()
NZ = wnoise(512, 4096, 1.1); N2 = cv2.resize(wnoise(64, 256, 2), (4096, 512))
def ground(cx, zoom, hz, off, w, h):
    yy = np.arange(h, dtype=F); g = np.zeros((h, w, 3), F); d = np.maximum((yy - hz) / zoom, 1e-3); z = FOC * EYE / d; X = (np.arange(w, dtype=F)[None] - cx) * z[:, None] / (FOC * zoom) + off; Z = np.repeat(z[:, None], w, 1)
    u = (X % LP) / LP * 4096; v = (Z * 26) % 512; n = cv2.remap(NZ, F(u), F(v), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); n2 = cv2.remap(N2, F(u), F(v), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); bl = np.clip(1.2 - 12 / Z, .25, 1); r = 60 + 3.2 * n * bl + 2.6 * n2; g[:] = r[..., None] * F([1.18, 1.0, .97])
    trk = np.exp(-((Z - 17.4) / .35) ** 2) + np.exp(-((Z - 19.3) / .35) ** 2); g *= (1 - .10 * trk)[..., None]; e = lambda a, b: np.clip((Z - a) * FOC * zoom * EYE / Z ** 2 + .5, 0, 1) * np.clip((b - Z) * FOC * zoom * EYE / Z ** 2 + .5, 0, 1)
    mix = lambda m, c: g * (1 - m[..., None]) + F(c) * (1 + .05 * n[..., None]) * m[..., None]
    g = mix(e(12.6, 12.8) * .9, (205, 205, 200)); g = mix(e(24.5, 24.7) * .9, (200, 200, 196)); ds = ((X % 8.4) < 4.2).astype(F); ds = cv2.blur(ds, (max(1, int(V / FPS * .35 * PX * zoom)), 1)); g = mix(e(20.7, 20.9) * ds, (52, 178, 236))
    for a, b, k in ((3, 11.6, 1.), (25.2, 29.2, .9)):      # 보도
        t = np.clip(np.minimum(np.abs((X % .7) - .35) * -1 + .35, 9) / .03, 0, 1); t2 = np.clip((.35 - np.abs((Z % .6) - .3) - .0) / .05, 0, 1); f = (118 + 5 * n2) * k * (.86 + .14 * np.minimum(t, t2)); m = e(a, b); g = g * (1 - m[..., None]) + f[..., None] * F([1.06, 1, .98]) * m[..., None]
    g = mix(e(11.6, 11.9), (150, 144, 140)); g = mix(e(11.9, 12.02), (74, 68, 64)); g = mix(e(25.0, 25.2), (120, 114, 110)); return g
def over(f, r):  f *= 1 - r[..., 3:] / 255; f += r[..., :3]
def strip(f, tex, z, m, cx, zoom, hz, off, base=None):      # 길과 나란한 벽 한 겹
    h, w = f.shape[:2]; s = FOC * zoom / z / m; y1 = hz + FOC * zoom * EYE / z if base is None else base; n = max(1, V / FPS * .32 * FOC * zoom / z); A = tex
    X = (np.arange(w, dtype=F) - cx) * z / (FOC * zoom) + off; u = (X * m) % A.shape[1]; v = (np.arange(h, dtype=F) - y1) / s + A.shape[0]; y0 = max(0, int(y1 - A.shape[0] * s)); y2 = min(h, int(y1) + 1)
    if y2 <= y0: return
    src = cv2.GaussianBlur(A, (0, 0), sigmaX=max(.01, n / s / 3.4), sigmaY=max(.01, .33 / s if s < 1 else .01)) if False else A
    r = cv2.remap(src, F(np.repeat(u[None], y2 - y0, 0)), F(np.repeat(v[y0:y2, None], w, 1)), cv2.INTER_LINEAR if s > .7 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT); r = cv2.blur(r, (max(1, int(round(n))), 1)); over(f[y0:y2], r)
_yy, _xx = np.mgrid[0:O.Y1, 0:O.W].astype(F); DIRT = np.clip(np.maximum(np.maximum((500 - _xx) / 60, np.exp(-((_xx - 752) / 26) ** 2) * (_yy > 110)), (_yy > 150) * (_xx > 700)), 0, 1).astype(F); DIRT = np.clip(cv2.GaussianBlur(DIRT, (0, 0), 16) * 1.25, 0, 1)[..., None]; EDGE = np.clip((_xx - 415) / 90, 0, 1); EDGE = EDGE * EDGE * (3 - 2 * EDGE)      # 15쪽 그림의 전선 · 전봇대 자국 지우기
def puff(f, t, x, y, sc, ang, ph, al, warm=0.):
    h, w = f.shape[:2]; s = O.sim('p', (int(round(t / P * 150)) + ph) % 150)['p']; hh, ww = s.shape[:2]; c, n = math.cos(math.radians(ang)) * sc, math.sin(math.radians(ang)) * sc; M = F([[c, -n, x - c * ww / 2 + n * 212], [n, c, y - n * ww / 2 - c * 212]]); r = cv2.warpAffine(s, M, (w, h)) * al; r[..., :3] = r[..., :3] * F([.80, .70, .70]); f *= 1 - r[..., 3:] / 255; f += r[..., :3]
def smoke(f, t, x, y, k):      # 앞쪽 하늘의 불 난 공장: 15쪽과 같은 연기 기둥, 바람을 받아 차들 위로 흘러온다. y = 연기가 솟는 자리(지붕 뒤)
    h, w = f.shape[:2]; p = (t / P) % 1; c1, a1 = O.smoke((p * 2) % 1); c1, a1 = c1.astype(F), a1.astype(F); cb, ab = cv2.GaussianBlur(c1, (0, 0), 9), cv2.GaussianBlur(a1, (0, 0), 9); c1 = (c1 * (1 - DIRT) + cb * DIRT) * EDGE[..., None]; a1 = (a1 * (1 - DIRT[..., 0]) + ab * DIRT[..., 0]) * EDGE; s = 2.3 * k; M = F([[-s, 0, x + 566 * s], [0, s, y - 40 * k - 262 * s]]); yy, x_ = np.mgrid[0:h, 0:w].astype(F)
    a = cv2.warpAffine(a1, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 1); c = cv2.warpAffine(c1, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 255); f[:] = f * (1 - a[..., None]) + c
    for dx, dy, sc, ang, ph, al, wm in ((120, -190, 1.15, 8, 60, .9, .1), (70, -60, .95, -4, 10, .95, .5), (-70, -70, .95, -16, 85, .95, .6), (0, 10, .9, 3, 40, .95, 1.), (-120, -10, .7, -8, 120, .85, .9), (110, 20, .7, 6, 100, .85, .9)): puff(f, t, x + dx * k, y + dy * k, sc * k, ang, ph, al, wm)
    fl = 1 + .10 * math.sin(TAU * p * 39) + .06 * math.sin(TAU * p * 55); lum = f.mean(2) / 255; d = np.hypot((x_ - x) / (250 * k), np.minimum(yy - y - 20 * k, 0) / (190 * k)); g = np.exp(-(d * 1.25) ** 2) * (.30 + 1.5 * np.clip(lum - .10, 0, .4)) * fl + np.exp(-(((x_ - x) / (210 * k)) ** 2 + ((yy - y - 30 * k) / (62 * k)) ** 2)) * .55 * fl; f[:] = 255 - (255 - f) * (1 - np.clip(g, 0, 1)[..., None] * F([18, 92, 246]) / 255)
def lit(f, x, y, r, c, k):
    x0, y0, x1, y1 = int(max(0, x - 3 * r)), int(max(0, y - 3 * r)), int(min(f.shape[1], x + 3 * r + 1)), int(min(f.shape[0], y + 3 * r + 1))
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); d = np.hypot(xx - x, yy - y) / r; g = (np.exp(-(d * 2.4) ** 2) * .75 + np.exp(-(d * .95) ** 2) * .30) * k; b = f[y0:y1, x0:x1]; b[:] = 255 - (255 - b) * (1 - np.clip(g, 0, 1)[..., None] * F(c) / 255)
def wheel(q, wh, t):      # 달리는 바퀴: 살은 번지고 큰 명암만 천천히 돈다
    o = q.copy()
    for i, (cx, cy, r) in enumerate(wh):
        r = int(r * .70); y0, x0 = int(cy - r), int(cx - r); d = q[y0:y0 + 2 * r, x0:x0 + 2 * r]; pol = cv2.warpPolar(d, (r, 360), (r, r), r, cv2.WARP_POLAR_LINEAR); K = 61; pb = np.vstack([pol[-K:], pol, pol[:K]]); pb = cv2.blur(pb, (1, K))[K:-K]; pb = np.roll(pb, int(t * 360 * 3 / P * 5) % 360, 0) * .6 + pb.mean(0, keepdims=True) * .4; back = np.nan_to_num(cv2.warpPolar(pb.astype(F), (2 * r, 2 * r), (r, r), r, cv2.WARP_POLAR_LINEAR | cv2.WARP_INVERSE_MAP | cv2.WARP_FILL_OUTLIERS)).clip(0, 255); yy, xx = np.mgrid[0:2 * r, 0:2 * r]; m = np.clip((r - 3 - np.hypot(xx - r, yy - r)) / 5, 0, 1)[..., None]; o[y0:y0 + 2 * r, x0:x0 + 2 * r] = d * (1 - m) + back * m
    return o
def car(f, n, t, cx, zoom, hz, off):
    c = CAR[n]; i = 'cmd res bus'.split().index(n); s = c['k'] * PX * zoom; gy = hz + FOC * zoom * EYE / ZC; X = XC[n] + (.22 * math.sin(TAU * t / P + 1.7 * i) if i else 0); xr = cx + X * PX * zoom; q = wheel(c['q'], c['wh'], t + i * .13); hh, ww = q.shape[:2]
    heave = (.010 * math.sin(TAU * (t * 8 / P + i * .3)) + .006 * math.sin(TAU * (t * 19 / P + i * .7))) / c['k'] * (1.25 if n != 'cmd' else 1); pit = .0022 * math.sin(TAU * (t * 11 / P + i * .45)); yy, xx = np.mgrid[0:hh, 0:ww].astype(F); wy = min(w[1] - w[2] * 1.02 for w in c['wh']); up = np.clip((c['gy'] - yy) / (c['gy'] - wy), 0, 1); wm = np.zeros((hh, ww), F)
    for a, b, r in c['wh']: wm = np.maximum(wm, np.clip((r * 1.02 - np.hypot(xx - a, yy - b)) / 5, 0, 1))
    body = cv2.remap(q, xx, F(yy - (heave + pit * (xx - ww / 2)) * up), cv2.INTER_LINEAR); q = body * (1 - wm[..., None]) + q * wm[..., None]
    if s < .8: q = cv2.GaussianBlur(q, (0, 0), .36 / s)
    M = F([[s, 0, xr - c['x1'] * s], [0, s, gy - c['gy'] * s]]); h, w = f.shape[:2]
    y_, x_ = np.mgrid[int(gy - 40 * zoom):int(min(h, gy + 44 * zoom)), 0:w].astype(F); L = c['L'] * PX * zoom; mid = xr - L / 2; e = np.clip((L / 2 - np.abs(x_ - mid)) / (26 * zoom) + .5, 0, 1); sh = e * np.maximum(np.exp(-((y_ - gy + 7 * zoom) / (8.5 * zoom)) ** 2) * .80, np.exp(-((y_ - gy + 4 * zoom) / (17 * zoom)) ** 2) * .34); b = f[int(gy - 40 * zoom):int(min(h, gy + 44 * zoom))]; b *= 1 - sh[..., None]
    over(f, cv2.warpAffine(q, M, (w, h), flags=cv2.INTER_LINEAR).clip(0, 255)); at = lambda p: (M[0, 2] + p[0] * s, M[1, 2] + p[1] * s)
    for j, p in enumerate(LAMP[n]):
        on = max(0, math.sin(TAU * (t * 12 / P + i * .37 + j * .5))) ** 1.5; x, y = at(p); lit(f, x, y, 30 * zoom, (50, 50, 255), .95 * on); lit(f, x, y - 10 * zoom, 120 * zoom, (40, 40, 235), .26 * on); lit(f, x, gy + 14 * zoom, 90 * zoom, (40, 40, 210), .10 * on)
    for p in HEADL[n][:1]: x, y = at(p); lit(f, x + 5 * zoom, y, 26 * zoom, (195, 228, 255), .85)
    x, y = at(HEADL[n][0]); X0, X1, Y0, Y1 = int(max(0, x - 10)), int(min(w, x + 330 * zoom)), int(max(0, gy - 50 * zoom)), int(min(h, gy + 60 * zoom))
    if X1 > X0:
        yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(F); u = (xx - x) / (330 * zoom); g = np.clip(u * 7, 0, 1) * np.clip(1 - u, 0, 1) ** 1.6 * np.exp(-((yy - gy - 1 * zoom) / ((9 + 20 * np.clip(u, 0, 1)) * zoom)) ** 2) * .42; b = f[Y0:Y1, X0:X1]; b[:] = 255 - (255 - b) * (1 - g[..., None] * F([165, 210, 250]) / 255)
def frame(t):
    k = E((t - 1.2) / 3.4); zoom = 1.72 + (1. - 1.72) * k; fx = 9.6 + (0. - 9.6) * k; ex = .25 * (1 - k) * math.sin(t * 1.1); hz = 735 + (HZ - 735) * k + 1.2 * math.sin(TAU * t * 5 / P) * (1 - .5 * k); vis = 937 + (1040 - 937) * (1 - k); cx = vis - (fx + ex) * PX * zoom; off = V * t; back = V * t
    f = cv2.warpAffine(SKY, F([[1 + .12 * (1 - k), 0, -cx * .02 - 60], [0, 1 + .12 * (1 - k), hz - 742 * (1 + .12 * (1 - k))]]), (W, H), borderMode=cv2.BORDER_REPLICATE).copy()
    sx = 1470 + (1 - k) * 210; smoke(f, t, sx, hz - 128 * zoom ** .9, 1. + .22 * (1 - k))
    strip(f, FAR, 50, PM * .42, cx, zoom, hz, off, base=hz + 6)
    g = ground(cx, zoom, hz, off, W, H); m = np.clip(np.arange(H) - (hz + FOC * zoom * EYE / 60) + .5, 0, 1).astype(F)[:, None, None]; f = f * (1 - m) + g * m
    strip(f, TEX, 29.2, PM, cx, zoom, hz, off); strip(f, POLE, 26.2, QM, cx, zoom, hz, off)
    for i, n in enumerate(('cmd', 'res', 'bus')):      # 경광등 불빛이 건물 벽을 훑는다
        on = max(0, math.sin(TAU * (t * 12 / P + i * .37))) ** 1.5; lit(f, cx + (XC[n] - 1.5) * PX * zoom * .8 + 0, hz - 20 * zoom, 190 * zoom, (40, 40, 220), .16 * on)
    for n in ('bus', 'res', 'cmd'): car(f, n, t, cx, zoom, hz, off)
    v = np.linspace(0, 1, H, dtype=F)[:, None, None]; f *= 1 - .28 * np.clip((v - .78) / .22, 0, 1) ** 1.3; f = f + .30 * (f - cv2.GaussianBlur(f, (0, 0), 1.3)); return f.clip(0, 255).astype(np.uint8)
job = lambda i: None
def job(i): return frame(i / FPS).tobytes()
if __name__ == '__main__':
    if len(sys.argv) > 1:
        for a in sys.argv[1:]: cv2.imwrite(G + f't-{float(a):05.2f}.jpg', frame(float(a)), [1, 93])
        sys.exit()
    o = SC + 'med/command-v-go-'; n = int((T0 + P) * FPS); cv2.imwrite(o + 'p-b.webp', frame(0), [cv2.IMWRITE_WEBP_QUALITY, 88]); cv2.imwrite(o + 'e-b.webp', frame(T0 + P - 1 / FPS), [cv2.IMWRITE_WEBP_QUALITY, 88]); tmp = G + 'enc.mp4'
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset slow -crf 23 -maxrate 3400k -bufsize 10000k -g 250 -keyint_min 25 -force_key_frames {T0} -x264-params aq-mode=3:scenecut=0 -pix_fmt yuv420p -movflags +faststart {tmp}'.split(), stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as e:
        for b in e.map(job, range(n), chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait(); os.replace(tmp, o + 'b.mp4'); print('끝', os.path.getsize(o + 'b.mp4') // 1024, 'KB')
