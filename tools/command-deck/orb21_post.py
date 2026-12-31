"""21쪽 드론 한 바퀴 마무리: 2.5도마다 뽑은 144장(orb21_shot.py DEG=1)을 깊이로 다시 비춰 30장/초로 잇고, 연기 · 불 · 물줄기 · 경광등 · 방면 이름 · 드론 위치판 · 확대 창을 얹는다.
  python orb21_post.py still 3.2 8 …(초) | v <몇째> <갈래>(낱장 o21/c) | fine <몇째> <갈래>(끌어 돌리기 묶음용 o21/g) | fx"""
import sys, os, math, json, glob
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_, '/home/user/wt-fix/tools/firstin-deck/town']; import orb21_path as OP, puff
SP = '/tmp/claude-0/s/181949613437/scratchpad/'; D = SP + 'o21/'; F32 = np.float32; W, H = 1920, 1080; NW, NH = 1440, 810; R = 30; N = OP.N
FT = '/home/user/wt-fix/.claude/skills/bookforge/assets/fonts/Pretendard-%s.ttf'; _f = {}
def F(s, w='Black'): return _f.setdefault((s, w), ImageFont.truetype(FT % w, s))
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
def camera(g):
    """방위각 → 자리 · 회전(열 = 오른쪽, 위, 뒤)"""
    l, t = map(np.array, OP.cam_deg(g)); b = l - t; b = b / np.linalg.norm(b); r = np.cross([0, 0, 1], b); r /= np.linalg.norm(r); return l.astype(float), np.stack([r, np.cross(b, r), b], 1)
FOC = OP.LENS / 36 * NW; YY, XX = np.mgrid[0:NH, 0:NW].astype(F32); RX, RY = (XX - NW / 2 + .5) / FOC, -(YY - NH / 2 + .5) / FOC; STEP = 2.5; NK = 144; _c = {}
def key(k):
    k %= NK
    if k not in _c:
        q = np.load(D + 'f/orb_%04d.npz' % k); z = np.minimum(q['z'].astype(F32), 900); c = np.nan_to_num(q['c'].astype(F32)); f2 = D + 'dr/orb_%04d.npz' % k
        if os.path.exists(f2):
            q = np.load(f2); b = json.load(open(f2[:-3] + 'json'))['box']; x0, x1, y0, y1 = (int(round(v)) for v in (b[0] * NW, b[1] * NW, (1 - b[3]) * NH, (1 - b[2]) * NH)); m = np.zeros((NH, NW), F32); m[y0 + 1:y1 - 1, x0 + 1:x1 - 1] = 1; e = 22; M_ = np.minimum(1, np.minimum(np.where(x0 > 1, np.arange(NW) - x0, 99)[None], np.minimum(np.where(x1 < NW - 1, x1 - 1 - np.arange(NW), 99)[None], np.minimum(np.where(y0 > 1, np.arange(NH) - y0, 99)[:, None], np.where(y1 < NH - 1, y1 - 1 - np.arange(NH), 99)[:, None]))) / e).clip(0, 1) * m; M_ = M_[..., None].astype(F32); c = c * (1 - M_) + np.nan_to_num(q['c'].astype(F32)) * M_; z = np.where(M_[..., 0] > .5, np.minimum(q['z'].astype(F32), 900), z)
        c = c / (1 + np.maximum(0, c.max(2, keepdims=True) - 1.5) / 2.2); l, r = camera(k * STEP); _c[k] = (c, z, l, r)
        while len(_c) > 4: _c.pop(next(iter(_c)))
    return _c[k]
def world(z, l, r): return np.stack([RX * z, RY * z, -z], -1).reshape(-1, 3) @ r.T.astype(F32) + l.astype(F32)
def toscr(P, l, r): v = (P - l.astype(F32)) @ r.astype(F32); d = np.maximum(-v[:, 2], .1); return v[:, 0] / d * FOC + NW / 2 - .5, -v[:, 1] / d * FOC + NH / 2 - .5, d
def base(g):
    """두 이웃 장을 깊이로 다시 비춘다"""
    AV = sorted(int(os.path.basename(f)[4:8]) for f in glob.glob(D + 'f/orb_*.npz')); u = (g % 360) / STEP; a = max(k for k in AV if k <= u + 1e-6); b = min([k for k in AV if k > u + 1e-6] + [NK]); u = (u - a) / (b - a); l, r = camera(g)
    if u < 1e-3: c, z, *_ = key(a); return c, z, l, r
    K = [key(a), key(b)]; Z = np.full(NW * NH, 1e4, F32)
    for c, z, l0, r0 in K:
        x, y, d = toscr(world(z, l0, r0), l, r); x, y = np.rint(x).astype(int), np.rint(y).astype(int); ok = (x >= 0) & (x < NW) & (y >= 0) & (y < NH); np.minimum.at(Z, y[ok] * NW + x[ok], d[ok])
    Z = Z.reshape(NH, NW); E = cv2.erode(Z, np.ones((3, 3))); Z = np.where(Z > E * 1.04 + .3, E, Z)      # 앞면 사이로 새어 보이는 뒤 점을 앞면으로
    for _ in range(12):
        if Z.max() < 9e3: break
        Z = np.where(Z > 9e3, cv2.erode(Z, np.ones((3, 3))), Z)
    P = world(Z, l, r); num = np.zeros((NH, NW, 3), F32); den = np.full((NH, NW, 1), 1e-5, F32)
    for (c, z, l0, r0), w in zip(K, (1 - u, u)):
        x, y, d = (v.reshape(NH, NW).astype(F32) for v in toscr(P, l0, r0)); zs = cv2.remap(z, x, y, 0, borderMode=cv2.BORDER_REPLICATE); inn = ((x > -1) & (x < NW) & (y > -1) & (y < NH)).astype(F32); e = np.abs(zs - d) / (d * .012 + .12); m = (np.exp(-e * e) + 2e-4) * (w + .02) * (inn + 1e-3); m = m[..., None]; num += cv2.remap(c, x, y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * m; den += m
    return np.maximum(num / den, 0), Z, l, r
def tone(c):
    x = c * 1.18; x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14) if 0 else x * (1 + x / 7.) / (1 + x); x = np.clip(x, 0, 1) ** (1 / 2.2); g = x.mean(2, keepdims=True); x = g + (x - g) * 1.12; x = np.clip(x, 0, 1); x = x * .55 + (x * x * (3 - 2 * x)) * .45; return x * F32([1.02, 1.0, 1.03]) * 255
# ── 얹는 것들(1920 × 1080, BGR) ──
S = lambda v: OP.LENS / 36 * W
def proj(p, l, r): v = (np.asarray(p, float) - l) @ r; d = -v[..., 2]; k = OP.LENS / 36 * W; return W / 2 + v[..., 0] / np.maximum(d, .1) * k, H / 2 - v[..., 1] / np.maximum(d, .1) * k, d
WF = sorted(glob.glob(SP + 'wf/e/e*.jpg')); VF = None
def fires():
    """창 불: 선착대장 해설집에서 쓰는 창 불 영상의 창 안쪽"""
    global VF
    if VF is None:
        c = cv2.VideoCapture('/home/user/wt-fix/taestep/media/firstin-v-dx-fire-b.mp4'); VF = []
        while 1:
            ok, a = c.read()
            if not ok: break
            a = cv2.resize(a[385:738, 246:778], (374, 209), interpolation=cv2.INTER_AREA).astype(F32); a = np.clip(a * 1.12 + F32([4, 26, 60]) * (.6 + .4 * np.linspace(0, 1, 209)[:, None, None]), 0, 255); VF.append(a)
    return VF
def fire(im, z, l, r, t, G):
    if l[1] > -12.6: return
    V = fires(); n = len(V)
    for i, (x, o) in enumerate(((9.6, 0), (14.4, 47))):
        a = V[(int(t * 30) + o) % n]; a = a[:, ::-1].copy() if i else a.copy(); h, w = a.shape[:2]; [cv2.rectangle(a, (int(w * k / 4) - 2, 0), (int(w * k / 4) + 2, h), (26, 26, 34), -1) for k in (1, 2, 3)]; cv2.rectangle(a, (0, h // 2 - 2), (w, h // 2 + 2), (26, 26, 34), -1)
        C = [(x - 1.7, -12.25, 6.05), (x + 1.7, -12.25, 6.05), (x + 1.7, -12.25, 4.15), (x - 1.7, -12.25, 4.15)]; X, Y, d = proj(C, l, r); M = cv2.getPerspectiveTransform(F32([(0, 0), (w, 0), (w, h), (0, h)]), F32(np.stack([X, Y], 1))); q = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_AREA); m = cv2.warpPerspective(np.ones((h, w), F32), M, (W, H)) * np.clip((z - d.mean() + 1.2) / .4, 0, 1); m = m[..., None]; im[:] = im * (1 - m) + q * m
        fl = 1 + .22 * math.sin(t * 11 + i * 2) + .14 * math.sin(t * 23.7 + i); cx, cy = X.mean(), Y.mean(); fc = max(0, -(l[1] + 12) / np.linalg.norm(l - np.array([x, -12, 5]))); G.append((cx, cy, 95 * fc, F32([10, 70, 170]) * .55 * fl * fc)); gx, gy, _ = proj((x, -15.2, 0), l, r); G.append((gx, gy, 130 * fc, F32([6, 50, 130]) * .28 * fl * fc))
EM = [      # 연기: 자리 · 초당 덩어리 · 수명 · 길 · 짙기 · 불빛. 바람은 동쪽(D방면)으로
    dict(p=(15.4, 0, 11.0), rate=9., life=9.5, path=lambda a: ((.9 * a + .055 * a * a, .10 * a, 3.0 * a - .10 * a * a), .75 + .78 * a ** .88), al=.93, warm=.25),
    dict(p=(9.8, -12.5, 6.1), rate=8., life=3.4, path=lambda a: ((.30 * a + .1 * a * a, -.55 * (1 - math.exp(-a / .4)) + .15 * a, 2.1 * a), .40 + .52 * a), al=.62, warm=1.), dict(p=(14.6, -12.5, 6.1), rate=8., life=3.4, path=lambda a: ((.30 * a + .1 * a * a, -.55 * (1 - math.exp(-a / .4)) + .15 * a, 2.1 * a), .40 + .52 * a), al=.62, warm=1.),
    dict(p=(-4, -12.4, 4.2), rate=7., life=3.8, path=lambda a: ((.25 * a + .1 * a * a, -2.2 * (1 - math.exp(-a / .5)), .25 + 1.75 * a), .55 + .55 * a), al=.36, warm=.35, sx=2.6),
    dict(p=(-3.7, -10.35, .75), rate=16., life=.75, path=lambda a: ((.10 * a, .05 * a, 1.25 * a), .24 - .08 * a), al=.40, warm=5., sx=1.3)]      # 문 안 무너진 상자에 붙은 작은 불
def inglow(z, l, r, t, G):
    """문 안 불빛: 문이 보이는 각도에서만"""
    if l[1] > -12.6: return
    X, Y, d = proj((-3.7, -10.6, 1.0), l, r); fl = 1 + .20 * math.sin(t * 9.3) + .15 * math.sin(t * 21.1)
    if 0 < X < W and 0 < Y < H and z[int(Y), int(X)] > d - 1.6: G.append((X, Y, 70, F32([10, 70, 170]) * .42 * fl))
def smoke(im, z, l, r, t):
    sp = puff.sprites(); fo = OP.LENS / 36 * W; L = []; t += 20
    for ei, e in enumerate(EM):
        for i in range(int(math.floor((t - e['life']) * e['rate'])) + 1, int(math.floor(t * e['rate'])) + 1):
            a = min(max(0., t - i / e['rate']), e['life']); j = np.random.RandomState((((i + ei * 131) % 480) * 7919 + 13) % 99991).uniform(-1, 1, 8); (x, y, h), rr = e['path'](a); w = .14 + .26 * a * (.6 if ei else 1); x += j[0] * e.get('sx', .4 if ei == 0 else 1.0) + w * .6 * math.sin(.9 * a + j[1] * 3.1); y += j[2] * .22 + w * .4 * math.sin(.8 * a + j[3] * 3.1); h += j[4] * .3 * min(1, a / .8); rr *= 1 + .22 * j[5]
            X, Y, d = proj(np.array(e['p']) + (x, y, h), l, r)
            if d > 2: u = a / e['life']; L.append((float(d), float(X), float(Y), rr * 1.28 / d * fo, min(1, a / .22) * (1 - max(0, u - .5) / .5) ** 1.3 * e['al'], a, i + ei, j, e['warm']))
    for d, X, Y, Rr, al, a, i, j, wm in sorted(L, reverse=True, key=lambda q: q[0]):
        x0, x1, y0, y1 = max(0, int(X - Rr * 1.45)), min(W, int(X + Rr * 1.45) + 1), max(0, int(Y - Rr * 1.45)), min(H, int(Y + Rr * 1.45) + 1)
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        s = sp[i % len(sp)]; n = s.shape[0]; M = cv2.getRotationMatrix2D((n / 2, n / 2), 38 * j[6] + 9 * j[7] * a, 2 * Rr / n); M[0, 2] += X - n / 2 - x0; M[1, 2] += Y - n / 2 - y0; q = cv2.warpAffine(s, M, (x1 - x0, y1 - y0)); g = Rr / 1.28 / fo * d; k = al * np.clip((z[y0:y1, x0:x1] - d + .30 * g) / (.75 * g), 0, 1); o = q[..., 0:1] * k[..., None]
        warm = math.exp(-a / .7) * wm; c = (q[..., 0:1] * F32((26, 21, 22)) + q[..., 1:2] * F32((74, 58, 60)) + q[..., 2:3] * F32((14, 62, 150)) * (warm + .04)) * k[..., None]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - o) + c
JET = (((-3.05, -15.75, 1.62), (-3.9, -10.75, .75), .55), ((9.95, -15.95, 1.62), (9.7, -12.35, 4.9), .55))
def water(im, z, l, r, t):
    """관창에서 목표까지 흩어지는 물줄기"""
    A = np.zeros((H, W), F32); k0 = OP.LENS / 36 * W
    for ji, (p, q, sag) in enumerate(JET):
        p, q = np.array(p), np.array(q); n = 420; rs = np.random.RandomState(3 + ji); ph = rs.rand(n); J = rs.normal(size=(n, 3)); u = (ph + t * 3.1) % 1; u = u ** .92; P = p + (q - p) * u[:, None] + J * (.022 + .15 * u[:, None] ** 1.3); P[:, 2] += sag * 4 * u * (1 - u) * .55; X, Y, d = proj(P, l, r); vis = np.clip((z[np.clip(Y, 0, H - 1).astype(int), np.clip(X, 0, W - 1).astype(int)] - d + .5) / .4, 0, 1)
        for x, y, dd, uu, v in zip(X, Y, d, u, vis):
            if v > .05 and 0 < x < W and 0 < y < H: cv2.circle(A, (int(x * 16), int(y * 16)), int(max(.8, (.045 + .10 * uu) * k0 / dd) * 16), float(.55 * v), -1, cv2.LINE_AA, 4)
        v = np.linspace(0, 1, 24); P = p + (q - p) * v[:, None]; P[:, 2] += sag * 4 * v * (1 - v) * .55; X, Y, d = proj(P, l, r); ok = z[np.clip(Y, 0, H - 1).astype(int), np.clip(X, 0, W - 1).astype(int)] > d - .5; B = np.zeros((H, W), F32)
        for i in range(23):
            if ok[i] and ok[i + 1]: cv2.line(B, (int(X[i] * 16), int(Y[i] * 16)), (int(X[i + 1] * 16), int(Y[i + 1] * 16)), float(.80 - .35 * v[i]), max(1, int((.06 + .17 * v[i]) * k0 / d[i])), cv2.LINE_AA, 4)
        A = np.maximum(A, B); X, Y, d = proj(q, l, r)      # 부딪쳐 튀는 물보라
        if z[int(np.clip(Y, 0, H - 1)), int(np.clip(X, 0, W - 1))] > d - 1.: rs = np.random.RandomState(int(t * 30) + ji); [cv2.circle(A, (int((X + a * .55 * k0 / d) * 16), int((Y + b * .42 * k0 / d) * 16)), int(max(1., .09 * k0 / d) * 16), .32, -1, cv2.LINE_AA, 4) for a, b in rs.normal(size=(34, 2))]
    A = cv2.GaussianBlur(A, (0, 0), 1.5)[..., None]; im[:] = im * (1 - A) + F32([250, 240, 232]) * A
BC = ((-19.7, -16.6, 3.5, .0), (-12.4, -23.9, 2.5, .3), (-6.3, -23.9, 3.5, .55), (5.9, -23.9, 3.25, .8))
def beacon(im, z, l, r, t, G):
    for x, y, h, o in BC:
        X, Y, d = proj((x, y, h), l, r)
        if not (0 < X < W and 0 < Y < H) or z[int(Y), int(X)] < d - 2.2: continue
        a = max(0, math.sin((t * 1.5 + o) * 2 * math.pi)) ** 2 * .9 + .12; k = OP.LENS / 36 * W / d; G.append((X, Y, 1.5 * k, F32([26, 22, 255]) * .85 * a)); G.append((X, Y, .45 * k, F32([120, 110, 255]) * .8 * a)); g, e, _ = proj((x, y - 2.0, 0), l, r); G.append((g, e, 2.6 * k, F32([10, 8, 170]) * .20 * a))
def glow(im, G):
    q = 4; A = np.zeros((H // q, W // q, 3), F32); yy, xx = np.mgrid[0:H // q, 0:W // q].astype(F32)
    for x, y, s, c in G:
        if s > 2: A += np.exp(-((xx - x / q) ** 2 + (yy - y / q) ** 2) / (2 * (s / q) ** 2))[..., None] * c
    hi = np.clip(cv2.resize(im, (W // q, H // q), interpolation=cv2.INTER_AREA) - 176, 0, 80); A += cv2.GaussianBlur(hi, (0, 0), 4) * .55 + cv2.GaussianBlur(hi, (0, 0), 14) * .85; im += cv2.resize(A, (W, H))
VY, VX = np.mgrid[-1:1:H * 1j, -1:1:W * 1j].astype(F32); VIG = (1 - .30 * np.clip(VX * VX * .8 + VY * VY - .55, 0, 1))[..., None]
def scene(g, t, fx=1):
    c, z, l, r = base(g); im = cv2.resize(tone(c)[..., ::-1].astype(F32), (W, H), interpolation=cv2.INTER_LANCZOS4); im = im * 1.32 - cv2.GaussianBlur(im, (0, 0), 1.4) * .32; z = cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST); G = []
    if fx: fire(im, z, l, r, t, G); inglow(z, l, r, t, G); smoke(im, z, l, r, t); water(im, z, l, r, t); beacon(im, z, l, r, t, G)
    glow(im, G); return Image.fromarray(np.clip(im * VIG, 0, 255).astype(np.uint8)[..., ::-1]).convert('RGBA'), z, l, r
# ── 이름표(선착대장 해설집 21쪽과 같은 결) ──
K = 'ABCD'; COL = dict(A=(255, 106, 26), B=(63, 160, 224), C=(178, 132, 240), D=(38, 178, 160)); SUB = dict(A='주출입구 · 주도로 쪽', B='왼쪽 옆면 · 옆 공장', C='뒷면', D='오른쪽 옆면 · 빈터')
FACE = dict(A=(3.4, -12.6, 4.5), B=(-20.6, 0, 3.0), C=(-1.4, 12.6, 4.2), D=(20.6, 0, 3.0)); NRM = dict(A=(0, -1), B=(-1, 0), C=(0, 1), D=(1, 0)); when = lambda g: next((q / R for q in range(N) if OP.deg(q / R) >= g), N / R); CH = [0] + [when(90 * j - 42) for j in range(1, 5)]
def bar(i, a, dy):
    c = K[i % 4]; tx = SUB[c] if i < 4 else 'A에서 시계 방향으로 B · C · D'; q = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(q); y = 150 + dy; d.rounded_rectangle((60, y, 268 + F(40, 'Bold').getlength(tx) + 36, y + 108), 12, fill=(10, 17, 38, 232)); d.rounded_rectangle((60, y, 236, y + 108), 12, fill=COL[c] + (255,)); d.text((148, y + 54), c + '방면', font=F(46), fill=(255, 255, 255, 255), anchor='mm'); d.text((268, y + 54), tx, font=F(40, 'Bold'), fill=(255, 255, 255, 255), anchor='lm')
    if a < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v * a)))
    return q
BARS = {}
def pic(n):
    if n == 'drum': q = np.load(sorted(glob.glob(D + 'z/orb_*.npz'))[-1]); a = tone(np.nan_to_num(q['c'].astype(F32))); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if n == 'gap': return Image.open(D + 'tex/gap.jpg').convert('RGB')
    return Image.open(SP + 'usr/fr/0701.jpg').convert('RGB').crop((330, 40, 1610, 860))
INS = ((68, 113, 'gap', (-21.9, 4.6, 1.0), 'B방면 · 옆 공장 사이에 쌓인 적재물', 'B', (60, 300)), (157, 207, 'drum', (10.6, 14.2, 1.6), 'C방면 · 쌓아 둔 드럼통(가연물)', 'C', (1140, 560)))
END = (354, 'work', (-4, -12.4, 2.2), 'A방면 안 · 작업자 2명', 'A'); PIC = {}
def inset(im, g, t, l, r):
    def draw(im, a, u, nm, pt, cap, c, xy):
        w, h = 720, 440 if nm != 'work' else 420; f = PIC.setdefault(nm, pic(nm)); s = 1 + .12 * u; k = max(w / f.width, h / f.height); fw, fh = w / k / s, h / k / s; f = f.crop((int((f.width - fw) / 2), int((f.height - fh) / 2), int((f.width + fw) / 2), int((f.height + fh) / 2))).resize((w, h), Image.LANCZOS); L = Image.new('RGBA', im.size); e = ImageDraw.Draw(L); X0, Y0 = xy; x, y, _ = proj(pt, l, r); cl = COL[c]
        cw = F(36, 'Bold').getlength('위험요소') + 36 if nm != 'work' else F(36, 'Bold').getlength('구조대상자') + 36; ax = X0 + w if x > X0 + w / 2 else X0; e.line((ax, Y0 + h - 30, x, y), fill=cl + (240,), width=4); rr = 15 + 26 * ((t * 1.1) % 1); e.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(230 * (1 - (t * 1.1) % 1))), width=4); e.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(255, 255, 255, 255)); e.ellipse((x - 8, y - 8, x + 8, y + 8), fill=cl + (255,))
        e.rectangle((X0 - 5, Y0 - 5, X0 + w + 5, Y0 + h + 69), fill=(10, 17, 38, 240)); L.paste(f, (X0, Y0)); m = 34      # 드론 화면처럼 네 모서리 꺾쇠
        for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)): cx, cy = X0 + 20 + sx * (w - 40), Y0 + 20 + sy * (h - 40); e.line((cx, cy, cx + (m if not sx else -m), cy), fill=(255, 255, 255, 235), width=4); e.line((cx, cy, cx, cy + (m if not sy else -m)), fill=(255, 255, 255, 235), width=4)
        e.rounded_rectangle((X0 + w - cw - 34, Y0 + 32, X0 + w - 34, Y0 + 88), 8, fill=(214, 58, 30, 245)); e.text((X0 + w - 34 - cw / 2, Y0 + 60), '위험요소' if nm != 'work' else '구조대상자', font=F(36, 'Bold'), fill=(255, 255, 255, 255), anchor='mm'); e.rectangle((X0 - 5, Y0 - 5, X0 + w + 4, Y0 + h + 68), outline=cl + (255,), width=5); e.rectangle((X0, Y0 + h, X0 + 12, Y0 + h + 63), fill=cl + (255,)); e.text((X0 + 32, Y0 + h + 32), cap, font=F(36, 'Bold'), fill=(255, 255, 255, 255), anchor='lm')
        if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
        return Image.alpha_composite(im, L)
    for g0, g1, nm, pt, cap, c, xy in INS:
        if g0 < g < g1: t0, t1 = when(g0), when(g1); im = draw(im, ease((t - t0) / .45) * ease((t1 - t) / .4), (t - t0) / (t1 - t0), nm, pt, cap, c, xy)
    if g > END[0]: t0 = when(END[0]); im = draw(im, ease((t - t0) / .5), min(1, (t - t0) / 3), *END[1:], (60, 290))
    return im
def label(im, l, r, g, t, drag=0):
    L = Image.new('RGBA', im.size); i = sum(t >= c for c in CH) - 1 if not drag else int((g + 45) // 90) % 4; cur = K[i % 4]; seen = K if drag else K[:min(4, i + 1)]
    for j in range(5):
        if (j == 4 if drag else t < CH[j] or (j == 0 and i > 1)): continue
        c = K[j % 4]; p = FACE[c]; v = l[:2] - np.array(p[:2]); fc = (v @ np.array(NRM[c])) / np.linalg.norm(v); a = ease((fc - .34) / .35) * ease((t - CH[j]) / .4 if j and not drag else 1)
        if a <= .02: continue
        x, y, _ = proj(p, l, r); rr = 74 * (1 + .22 * (1 - ease((t - CH[j]) / .5 if j and not drag else 1))); q = Image.new('RGBA', im.size); e = ImageDraw.Draw(q); al = int(255 * a); e.ellipse((x - rr - 9, y - rr - 9, x + rr + 9, y + rr + 9), outline=(255, 255, 255, int(al * .55)), width=4); e.ellipse((x - rr, y - rr, x + rr, y + rr), fill=COL[c] + (int(al * .93),)); e.text((x, y - 2), c, font=F(int(rr * 1.39)), fill=(255, 255, 255, al), anchor='mm'); L = Image.alpha_composite(L, q)
    u = ease((t - CH[i]) / .35) if i and not drag else 1; L = Image.alpha_composite(L, BARS.setdefault(i, bar(i, 1, 0)) if u >= 1 else bar(i, u, 22 * (1 - u))); d = ImageDraw.Draw(L)
    X, Y, SX, SY = 1706, 268, 92, 56; d.ellipse((X - 178, Y - 178, X + 178, Y + 178), fill=(10, 17, 38, 226), outline=(255, 255, 255, 70), width=2); d.rectangle((X - SX, Y - SY, X + SX, Y + SY), fill=(30, 74, 150, 255), outline=(200, 206, 220, 255), width=2); d.line((X - SX, Y, X + SX, Y), fill=(120, 150, 205, 255), width=2)
    for c, (ux, uy) in dict(A=(0, 1), B=(-1, 0), C=(0, -1), D=(1, 0)).items():
        on = c in seen; cl = COL[c] if on else (96, 104, 126); hx, hy = X + ux * SX, Y + uy * SY; d.line((hx - abs(uy) * SX, hy - abs(ux) * SY, hx + abs(uy) * SX, hy + abs(ux) * SY), fill=cl + (255,), width=12 if c == cur else 8); d.text((X + ux * SX * .68, Y + uy * SY * .52), c, font=F(38 if c == cur else 32), fill=(255, 255, 255, 255) if on else (150, 158, 178, 255), anchor='mm')
    ph = math.radians(-90 - g); dx, dy = X + 142 * math.cos(ph), Y - 142 * math.sin(ph); a0 = math.degrees(math.atan2(Y - dy, X - dx)); fan = Image.new('RGBA', im.size); ImageDraw.Draw(fan).pieslice((dx - 120, dy - 120, dx + 120, dy + 120), a0 - 27, a0 + 27, fill=(255, 196, 120, 90)); L = Image.alpha_composite(L, fan); d = ImageDraw.Draw(L); d.arc((X - 164, Y - 164, X + 164, Y + 164), 90, 90 + (359.9 if drag else max(.1, min(359.9, g))), fill=(255, 164, 92, 255), width=6)
    d.ellipse((dx - 15, dy - 15, dx + 15, dy + 15), fill=(255, 255, 255, 255)); d.ellipse((dx - 9, dy - 9, dx + 9, dy + 9), fill=(255, 106, 26, 255)); d.text((X, Y - 206), '드론 위치', font=F(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(10, 17, 38, 220)); return Image.alpha_composite(im, L)
def frame(t): g = OP.deg(t); im, z, l, r = scene(g, t); return inset(label(im, l, r, g, t), g, t, l, r).convert('RGB')
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'top':      # 21쪽 첫 화면: 위에서 본 공장 8초(이음매 없이 되풀이). top <몇째> <갈래> → o21/t
        q_ = np.load(D + 'zu/orb_0000.npz'); j = json.load(open(D + 'zu/orb_0000.json')); l, r = np.array(j['loc']), np.array(j['rot']); B0 = cv2.resize(tone(np.nan_to_num(q_['c'].astype(F32)) * 1.08)[..., ::-1].astype(F32), (W, H)); z = cv2.resize(np.minimum(q_['z'].astype(F32), 900), (W, H), interpolation=cv2.INTER_NEAREST)
        os.makedirs(D + 't', exist_ok=True); k, n = int(sys.argv[2]), int(sys.argv[3]); LN = 240; X_ = 36
        def one(t):
            im = B0.copy(); G = []; smoke(im, z, l, r, t); water(im, z, l, r, t); beacon(im, z, l, r, t, G); [G.append((*proj((x, -14.2, 0), l, r)[:2], 60, F32([8, 70, 190]) * (.62 + .13 * math.sin(t * 11 + x) + .08 * math.sin(t * 23.7 + x)))) for x in (9.6, 14.4)]; glow(im, G); return np.clip(im * 1.06, 0, 255)
        if not k: print({n_: [round(float(v)) for v in proj(p, l, r)[:2]] for n_, p in dict(A=(2.6, -14.6, 0), B=(-24.5, 0, 0), C=(-1.4, 15.2, 0), D=(25, -3, 0), door=(-4, -13.6, 0), drum0=(7.6, 12.8, 0), drum1=(15.4, 16, 0), road=(16, -27, 0), roof0=(-20, -12, 7), roof1=(20, 12, 7)).items()})
        for q in range(k * LN // n, (k + 1) * LN // n):
            im = one(q / R + 6)
            if q >= LN - X_: a = (q - LN + X_ + 1) / (X_ + 1); im = im * (1 - a) + one((q - LN) / R + 6) * a
            cv2.imwrite(D + 't/%05d.jpg' % q, im.astype(np.uint8), [1, 95])
    elif m == 'fx':      # 발표 화면용 불 그림 60장 · 끝 확대 창 · 이름 줄 폭
        A = Image.new('RGB', (1600, 896))
        for i in range(60): a = fires()[i * 2].copy(); h, w = a.shape[:2]; [cv2.rectangle(a, (int(w * k / 4) - 2, 0), (int(w * k / 4) + 2, h), (26, 26, 34), -1) for k in (1, 2, 3)]; cv2.rectangle(a, (0, h // 2 - 2), (w, h // 2 + 2), (26, 26, 34), -1); A.paste(Image.fromarray(a[..., ::-1].astype(np.uint8)).resize((200, 112), Image.LANCZOS), (i % 8 * 200, i // 8 * 112))
        A.save(SP + 'med/command-fx21-fire-a.webp', quality=86, method=6); t = (N - 1) / R; g = OP.deg(t); inset(Image.new('RGBA', (W, H)), g, t, *camera(g)).save(SP + 'med/command-s-orbend21-a.webp', quality=88, method=6); print([round(268 + F(40, 'Bold').getlength(SUB[c]) + 36 - 60) for c in K])
    elif m == 'parts':      # B방면 확대 그림 · 위에서 본 방면도(21쪽 바탕)
        q = np.load(D + 'zb/orb_0000.npz'); Image.fromarray(np.clip(tone(np.nan_to_num(q['c'].astype(F32)) * 1.25), 0, 255).astype(np.uint8)).save(D + 'tex/gap.jpg', quality=95)
        q = np.load(D + 'zt/orb_0000.npz'); j = json.load(open(D + 'zt/orb_0000.json')); l, r = np.array(j['loc']), np.array(j['rot']); im = cv2.resize(tone(np.nan_to_num(q['c'].astype(F32)))[..., ::-1].astype(F32), (W, H), interpolation=cv2.INTER_LANCZOS4); z = cv2.resize(np.minimum(q['z'].astype(F32), 900), (W, H), interpolation=cv2.INTER_NEAREST); G = []; smoke(im, z, l, r, 4.); water(im, z, l, r, 4.); beacon(im, z, l, r, 4.1, G); [G.append((*proj((x, -14.2, 0), l, r)[:2], 60, F32([8, 70, 190]) * .7)) for x in (9.6, 14.4)]; glow(im, G); cv2.imwrite(D + 'top.png', np.clip(im * 1.12, 0, 255).astype(np.uint8)); print([tuple(round(float(v)) for v in proj(p, l, r)[:2]) for p in ((0, -12, 7), (0, 12, 7), (-20, 0, 7), (20, 0, 7), (-4, -12, 0), (10.6, 14.4, 1))])
    elif m == 'still': [frame(float(a)).save(D + 's_%05.2f.jpg' % float(a), quality=94) for a in sys.argv[2:]]
    else:
        k, n = int(sys.argv[2]), int(sys.argv[3])
        if m == 'v': os.makedirs(D + 'c', exist_ok=True); [frame(q / R).save(D + 'c/%05d.jpg' % q, quality=96, subsampling=0) for q in range(k * N // n, (k + 1) * N // n) if not os.path.exists(D + 'c/%05d.jpg' % q)]
        else:      # fine: 끌어 돌리기용 0.5도 720장(불 · 연기 · 물 · 경광등 없이 — taestep/ts/orbit-fx21.js 가 그때그때 그린다)
            os.makedirs(D + 'g', exist_ok=True)
            for q in range(k * 720 // n, (k + 1) * 720 // n):
                g = q / 2; o = D + 'g/d%07.2f.jpg' % g
                if not os.path.exists(o): im, z, l, r = scene(g, 0, 0); label(im, l, r, g, 0, 1).convert('RGB').resize((1600, 900), Image.LANCZOS).save(o, quality=96, subsampling=0)
