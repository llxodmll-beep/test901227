"""33쪽 드론 위험성 평가 영상(2027-01-03 사용자 요청: 드론으로 한 바퀴 → 열화상 → 붕괴 징조 → 긴급탈출). 21쪽 드론 장면의 낱장(o21/f)에 지붕이 처진 부분(r33/f, risk33_shot.py)을 끼워 쓴다.
  a = 일반 카메라로 A → B → C → D 를 돌아 D·A 모서리 위에서 멈춤(11초 + 머무름 5초)   b = 같은 자리에서 열화상으로 바꿈(8초, 처음 3초 뒤 되풀이)
  python risk33_post.py still a 3.2 b 4 …| a <몇째> <갈래> | b <몇째> <갈래> → r33/a · r33/b (1456 × 1080)"""
import sys, os, json, math, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import orb21_post as P; from PIL import Image, ImageDraw
F32 = np.float32; W, H, NW, NH = P.W, P.H, P.NW, P.NH; D = P.SP + 'r33/'; 1; CW = 1456; G1 = 320.; LA, LAH = 11., 5.; NA, NB, R = int((LA + 6.5) * 30), 330, 30      # 12.5초(다가서기가 끝난 뒤)부터 5초를 되풀이
AV = sorted(int(os.path.basename(f)[4:8]) for f in glob.glob(D + 'f/orb_*.npz')); _k0 = P.key; _kk = {}
def key(k):
    if k not in _kk:
        c, z, l, r = _k0(k); q = np.load(D + 'f/orb_%04d.npz' % k); b = json.load(open(D + 'f/orb_%04d.json' % k))['box']; x0, x1, y0, y1 = (int(round(v)) for v in (b[0] * NW, b[1] * NW, (1 - b[3]) * NH, (1 - b[2]) * NH)); m = np.zeros((NH, NW), F32); m[y0 + 2:y1 - 2, x0 + 2:x1 - 2] = 1; m = np.where(m > 0, np.clip(cv2.distanceTransform(np.uint8(np.pad(m, 1, mode='edge')), cv2.DIST_L2, 3)[1:-1, 1:-1] / 10, 0, 1), 0)[..., None].astype(F32); n = np.nan_to_num(q['c'].astype(F32)); n = n / (1 + np.maximum(0, n.max(2, keepdims=True) - 1.5) / 2.2)
        c, z = c * (1 - m) + n * m, np.where(m[..., 0] > .5, np.minimum(q['z'].astype(F32), 900), z)
        if os.path.exists(D + 'l/orb_%04d.npz' % k):      # 사다리차 · 복식사다리 둘레(risk33_shot.py LAD=1)
            q = np.load(D + 'l/orb_%04d.npz' % k); b = json.load(open(D + 'l/orb_%04d.json' % k))['box']; x0, x1, y0, y1 = (int(round(v)) for v in (b[0] * NW, b[1] * NW, (1 - b[3]) * NH, (1 - b[2]) * NH)); m = np.zeros((NH, NW), F32); m[y0 + 2:y1 - 2, x0 + 2:x1 - 2] = 1; m = np.where(m > 0, np.clip(cv2.distanceTransform(np.uint8(np.pad(m, 1, mode='edge')), cv2.DIST_L2, 3)[1:-1, 1:-1] / 6, 0, 1), 0)[..., None].astype(F32); n = np.nan_to_num(q['c'].astype(F32)); n = n / (1 + np.maximum(0, n.max(2, keepdims=True) - 1.5) / 2.2); c, z = c * (1 - m) + n * m, np.where(m[..., 0] > .5, np.minimum(q['z'].astype(F32), 900), z)
        _kk[k] = (c, z, l, r)
        while len(_kk) > 3: _kk.pop(next(iter(_kk)))
    return _kk[k]
P.key = key; _g = P.glob.glob
class _G:      # base() 가 낱장 목록을 볼 때 새로 찍은 번호만 보게 한다
    glob = staticmethod(lambda p: [D + 'f/orb_%04d.npz' % k for k in AV] if p.endswith('f/orb_*.npz') else _g(p))
P.glob = _G
# 연기: 공장 한 동 화재만큼. 처진 지붕의 틈 · 창 · 문에서
P.EM[0].update(p=(12.6, .4, 8.9), al=.66, life=6.4, path=lambda a: ((.45 * a + .035 * a * a, .08 * a, 2.5 * a - .08 * a * a), .62 + .50 * a ** .88)); P.EM[1].update(al=.5); P.EM[2].update(al=.5)
P.EM.append(dict(p=(9.2, -3.2, 8.6), rate=5., life=3.2, path=lambda a: ((.5 * a + .1 * a * a, .05 * a, 1.9 * a), .35 + .55 * a), al=.42, warm=.9, sx=1.8))
import inspect      # 창 불: 앞벽이 밖으로 밀려난 만큼 함께 옮긴다(risk33_scene.py 의 warp 와 같은 식)
wy = lambda x, z: -12.25 - 1.15 * math.exp(-((x - 12) / 4.6) ** 2) * max(0, min(1, (z - .6) / 6.)) ** 1.4
_s = inspect.getsource(P.fire)
for a_, z_ in (('- 1.7', 6.05), ('+ 1.7', 6.05), ('+ 1.7', 4.15), ('- 1.7', 4.15)): _s = _s.replace('(x %s, -12.25, %s)' % (a_, z_), '(x %s, wy(x, %s), %s)' % (a_.replace('1.7', '1.95'), z_, {6.05: 6.2, 4.15: 4.0}[z_]))
P.wy = wy; exec(_s, P.__dict__)
ease = P.ease
def ang(t): u = min(1., t / LA); u = u * u * u * (u * (6 * u - 15) + 10) * .55 + u * .45 if 0 else None; return G1 * _tau(t)
_v = np.minimum(1, np.minimum(np.arange(0, 1.0001, .001) / .12, (1 - np.arange(0, 1.0001, .001)) / .22).clip(0, 1)); _v = _v * _v * (3 - 2 * _v); _c = np.cumsum(_v); _c /= _c[-1]
def _tau(t): return float(np.interp(t / LA, np.arange(0, 1.0001, .001), _c))
def wpos(z, l, r): X = (P.XX if 0 else np.arange(W)[None].repeat(H, 0).astype(F32) - W / 2 + .5) / (P.OP.LENS / 36 * W); Y = -(np.arange(H)[:, None].repeat(W, 1).astype(F32) - H / 2 + .5) / (P.OP.LENS / 36 * W); return np.stack([X * z, Y * z, -z], -1) @ r.T.astype(F32) + l.astype(F32)
rs = np.random.RandomState(5); NZ = F32(sum(cv2.resize(rs.standard_normal((n, n)), (1024, 1024), interpolation=cv2.INTER_CUBIC) / k for n, k in ((12, 1), (30, 2), (80, 4)))); NZ /= NZ.std()
def nz(x, y): return cv2.remap(NZ, F32(np.mod(x * 18 + 500, 1023)), F32(np.mod(y * 18 + 500, 1023)), cv2.INTER_LINEAR)
def scorch(im, q):      # 불길이 닿은 지붕의 그을음
    x, y, h = q[..., 0], q[..., 1], q[..., 2]; d = np.hypot((x - 12.5) / 5.4, (y + .6) / 6.2) + .16 * nz(x, y); m = np.clip((1.12 - d) / .62, 0, 1) * ((h > 6.1) & (np.abs(y) < 14.4) & (x < 21.6) & (x > -3)); m = m * m * (3 - 2 * m); return im * (1 - m[..., None] * F32([.86, .72, .56])) + F32([14, 20, 34]) * (m * .55)[..., None]
_ss = inspect.getsource(P.smoke).replace('if d > 2: u = a', 'if d > 2: nr_ = max(0., min(1., (d - 22) / 16)); u = a').replace("* e['al'], a,", "* e['al'] * nr_, a,"); assert 'nr_, a' in _ss; exec(_ss, P.__dict__)      # 드론 가까이 온 연기는 옅게: 화면을 덮지 않는다
_sc = P.smoke
def smoke(im, z, l, r, t):
    q = wpos(z, l, r); im[:] = scorch(im, q); logos(im, z, l, r); G = P._GG = []; x, y, h = q[..., 0], q[..., 1], q[..., 2]; k = np.exp(-(((x - 12.3) / 2.2) ** 2 + ((y + .3) / 2.8) ** 2)) * ((h > 6.1) & (np.abs(y) < 12)); n = cv2.GaussianBlur(F32(np.clip(nz(x * 2.3, y * 2.3) * .6 + .1, 0, 1) * k), (0, 0), 2.5); k = 1; im += (k * n)[..., None] * F32([20, 110, 255]) * (1.0 + .25 * math.sin(t * 9) + .15 * math.sin(t * 21)); _sc(im, z, l, r, t)
P.smoke = smoke
# 인천소방 로고: 차 네 대의 운전석 쪽 앞문에 하나씩(그 자리의 노란 띠는 차체색으로)
LOGO = cv2.imread('/home/user/wt-fix/taestep/media/ref-logo/incheon-119.png', -1); _h, _w = LOGO.shape[:2]; _y, _x = np.mgrid[0:_h, 0:_w]; LA_ = np.clip(.49 * min(_h, _w) - np.hypot(_x - _w / 2 + .5, _y - _h / 2 + .5), 0, 1).astype(F32)
DOORS = []      # (가운데 자리, 반지름 m, 차체색 BGR) — A방면 그림에서 잰 자리
def doors():
    if not DOORS:
        c, z, l, r = P.base(0.); im = cv2.resize(P.tone(c)[..., ::-1].astype(F32), (W, H)); z = cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST); q = wpos(z, l, r)
        for (x, y), rad, bc in (((283, 776), .33, (262, 790)), ((450, 954), .25, None), ((690, 954), .34, (262, 790)), ((1199, 954), .34, (262, 790))): DOORS.append((q[y, x].astype(float), rad, None if bc is None else np.median(im[bc[1] - 1:bc[1] + 2, bc[0] - 1:bc[0] + 2].reshape(-1, 3), 0)))
        DOORS.append((np.array((-30.35, -25.80, 1.62)), .36, DOORS[0][2]))      # 사다리차
    return DOORS
def logos(im, z, l, r):
    for p, rad, col in doors():
        if l[1] > p[1] - 6: continue
        X, Y, d = P.proj(p, l, r)
        if not (4 < X < W - 4 and 4 < Y < H - 4) or z[int(Y), int(X)] < d - .6: continue
        for s, src, al in ((1.2, None, None), (1., LOGO, LA_)):
            if src is None and col is None: continue      # 지휘차의 흰 띠는 지우지 않는다
            C = [p + np.array((a * rad * s, -.03, b * rad * (s if src is not None else .62))) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; x, y, _ = P.proj(np.array(C), l, r); M = cv2.getPerspectiveTransform(F32([(0, 0), (64, 0), (64, 64), (0, 64)]), F32(np.stack([x, y], 1))); a0, b0, a1, b1 = int(min(x)) - 3, int(min(y)) - 3, int(max(x)) + 4, int(max(y)) + 4
            if a0 < 0 or b0 < 0 or a1 > W or b1 > H: continue
            M = np.float64([[1, 0, -a0], [0, 1, -b0], [0, 0, 1]]) @ M; S = (a1 - a0, b1 - b0)
            if src is None: m = cv2.warpPerspective(np.ones((64, 64), F32), M, S)[..., None]; im[b0:b1, a0:a1] = im[b0:b1, a0:a1] * (1 - m) + F32(col) * m
            else: g = cv2.resize(src[..., :3], (64, 64), interpolation=cv2.INTER_AREA).astype(F32); m = cv2.warpPerspective(cv2.resize(al, (64, 64), interpolation=cv2.INTER_AREA), M, S)[..., None]; im[b0:b1, a0:a1] = im[b0:b1, a0:a1] * (1 - m) + cv2.warpPerspective(g, M, S, borderMode=cv2.BORDER_REPLICATE) * .9 * m
# ── 열화상: 화소마다 실제 자리(깊이)로 온도를 정한다. 색은 높고 낮음만 보이고 숫자는 쓰지 않는다
PAL = np.array([(6, 4, 20), (34, 10, 76), (92, 20, 120), (164, 34, 104), (220, 66, 54), (246, 122, 22), (253, 190, 40), (255, 240, 150), (255, 255, 246)], float)[:, ::-1]; PX = np.linspace(0, 1, len(PAL))
MAN = ((1.6, -18.6), (3.6, -18.), (-6.6, -21.2), (-5.1, -20.7), (-3.5, -17.9), (9.5, -18.1), (-3., -16.5), (9.95, -16.7), (-3.6, -21.3), (-2.1, -20.7))
CAR = ((-32.2, -25.9, -18.1, -23.1), (-20.9, -18.3, -14., -14.9), (-13.2, -26.6, -10.4, -23.), (-6.8, -26.6, -2.6, -22.6), (5.2, -26.6, 8.6, -22.6))
def heat(im, z, l, r, t):
    q = wpos(z, l, r); x, y, h = q[..., 0], q[..., 1], q[..., 2]; g = cv2.GaussianBlur(cv2.cvtColor(np.uint8(np.clip(im, 0, 255)), cv2.COLOR_BGR2GRAY).astype(F32), (0, 0), 1.2) / 255; T = .10 + .10 * g; n = nz(x, y); roof = (h > 6.0) & (np.abs(y) < 14.4) & (np.abs(x) < 21.5); wall = (np.abs(x) < 21.4) & (np.abs(y) < 14.2) & (h > .05) & ~roof
    d = np.hypot((x - 12.4) / 6.0, (y + .4) / 7.2); w_ = .03 * math.sin(t * 2.1) ; a = np.exp(-(d * 1.25) ** 2) * (.92 + .07 * n * np.clip(1 - d, 0, 1)) + .24 * np.exp(-((x - 7) / 11) ** 2); T = np.where(roof, .20 + .80 * a + w_ * a + .5 * (g - cv2.GaussianBlur(g, (0, 0), 6)), T)
    f = y < -11; b = .78 * np.exp(-((x - 12) / 4.6) ** 2) * np.clip(h / 6.5, 0, 1) ** .8 + .30 * np.exp(-((x + 4) / 3.) ** 2) * np.clip(h / 4.5, 0, 1); T = np.where(wall & f, .20 + b + .05 * n * b, T); T = np.where(wall & (x > 20.6), .20 + .34 * np.clip(h / 7, 0, 1) * np.exp(-(y / 8) ** 2), T)
    for wx in (9.6, 14.4): T = np.where(wall & f & (np.abs(x - wx) < 1.75) & (h > 4.) & (h < 6.2), .99 - .05 * np.abs(nz(x * 3, h * 3 + t * 3)), T)
    T = np.where((x > -6.6) & (x < -.8) & (y > -12.2) & (y < 6) & (h < 4.4) & (h > -1) & ~roof, .52 + .16 * np.clip(h / 4, 0, 1), T)
    gr = h < .12; T = np.where(gr, .10 + .06 * g + .22 * np.exp(-((x - 12) / 5) ** 2 - ((y + 14.5) / 2.2) ** 2), T)
    for mx, my in MAN: T = np.where((np.hypot(x - mx, y - my) < .8) & (h > .1) & (h < 2.5), .44 + .10 * np.clip(h / 2.2, 0, 1), T)
    for x0, y0, x1, y1 in CAR: T = np.where((x > x0) & (x < x1) & (y > y0) & (y < y1) & (h > .3) & (h < 2.2), .38, T)
    T = np.where(z > 300, .05, T); S = np.zeros((H, W, 3), F32)      # 연기는 열화상에 옅은 더운 기운으로만
    E0 = P.EM; P.EM = [E0[0]]; _sc(S, z, l, r, t); P.EM = E0; T = np.maximum(T, T * .0 + .62 * np.clip(cv2.GaussianBlur(S.max(2), (0, 0), 5) / 105, 0, .8) * np.clip((H * .46 - np.arange(H)[:, None]) / 200 + .55, 0, 1)); T = cv2.GaussianBlur(F32(T), (0, 0), 2.2); T += F32(np.random.RandomState(int(t * 30) % 97).standard_normal((H // 3, W // 3)).repeat(3, 0).repeat(3, 1)) * .008
    e = np.clip(np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 1.4), -1, ksize=3)) * 1.6, 0, .11); T = np.clip(T + e * (T < .7), 0, 1); o = np.stack([np.interp(T, PX, PAL[:, c]) for c in range(3)], -1).astype(F32); return o
def crop(im, s=1., fx=.5, fy=.5):
    w, h = CW / s, H / s; x = np.clip(W * fx - w / 2, 0, W - w); y = np.clip(H * fy - h / 2, 0, H - h); return cv2.warpAffine(im, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (CW, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), (x, y, s)
ZM = (1.16, .452, .47)      # 멈춰 서서 들여다보는 크기
def hud(im, g, t, mode):
    L = Image.fromarray(np.uint8(np.clip(im, 0, 255))[..., ::-1]).convert('RGBA'); q = Image.new('RGBA', L.size); d = ImageDraw.Draw(q); wh = (255, 255, 255, 190)
    for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)): cx, cy = 34 + sx * (CW - 68), 34 + sy * (H - 68); d.line((cx, cy, cx + (60 if not sx else -60), cy), fill=wh, width=4); d.line((cx, cy, cx, cy + (60 if not sy else -60)), fill=wh, width=4)
    X, Y, SX, SY, A = 1296, 190, 56, 34, 108; d.ellipse((X - A, Y - A, X + A, Y + A), fill=(10, 17, 38, 226), outline=(255, 255, 255, 70), width=2); d.rectangle((X - SX, Y - SY, X + SX, Y + SY), fill=(30, 74, 150, 255), outline=(200, 206, 220, 255), width=2)
    i = int((g + 45) // 90) % 4
    for k, (c, ux, uy) in enumerate((('A', 0, 1), ('B', -1, 0), ('C', 0, -1), ('D', 1, 0))): d.text((X + ux * SX * .66, Y + uy * SY * .5), c, font=P.F(26), fill=(255, 190, 120, 255) if k == i else (210, 218, 236, 255), anchor='mm')
    ph = math.radians(-90 - g); dx, dy = X + 84 * math.cos(ph), Y - 84 * math.sin(ph); a0 = math.degrees(math.atan2(Y - dy, X - dx)); f = Image.new('RGBA', L.size); ImageDraw.Draw(f).pieslice((dx - 72, dy - 72, dx + 72, dy + 72), a0 - 27, a0 + 27, fill=(255, 196, 120, 96)); q = Image.alpha_composite(q, f); d = ImageDraw.Draw(q); d.arc((X - 98, Y - 98, X + 98, Y + 98), 90, 90 + max(.1, g), fill=(255, 164, 92, 255), width=5); d.ellipse((dx - 11, dy - 11, dx + 11, dy + 11), fill=(255, 255, 255, 255)); d.ellipse((dx - 7, dy - 7, dx + 7, dy + 7), fill=(255, 106, 26, 255))
    if mode:      # 열화상 색 막대
        x0, y0, w, h = 1392, 420, 20, 330; [d.line((x0, y0 + k, x0 + w, y0 + k), fill=tuple(int(np.interp(1 - k / h, PX, PAL[:, c])) for c in (2, 1, 0)) + (255,)) for k in range(h)]; d.rectangle((x0, y0, x0 + w, y0 + h), outline=(255, 255, 255, 230), width=2); d.text((x0 + 10, y0 - 24), '높음', font=P.F(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(10, 12, 30, 230)); d.text((x0 + 10, y0 + h + 26), '낮음', font=P.F(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(10, 12, 30, 230))
    return np.asarray(Image.alpha_composite(L, q).convert('RGB'))[..., ::-1]
T0 = 7.
def view(t): u = ease((t - LA + 1.2) / 2.6); return 1 + (ZM[0] - 1) * u, .5 + (ZM[1] - .5) * u, .5 + (ZM[2] - .5) * u
_cl = []
def clean(): _cl or _cl.append(np.asarray(P.scene(G1, 0, 0)[0].convert('RGB'))[..., ::-1].astype(F32)); return _cl[0]
def shot(g, t): im, z, l, r = P.scene(g, t); return np.asarray(im.convert('RGB'))[..., ::-1].astype(F32), z, l, r
def tail(im, g, t, i, N, L):      # 마지막 18장은 되풀이 시작으로 이어지게 섞는다
    a = (i - N + 19) / 19; return im if a <= 0 else im * (1 - a) + shot(g, t - L)[0] * a
def fa(i): t = i / R; g = ang(t); im, *_ = shot(g, T0 + t); im = tail(im, g, T0 + t, i, NA, LAH); return hud(crop(im, *view(t))[0], g, t, 0)
u_ = lambda t: ease((t - .3) / 1.2)
def fb(i):      # 일반 화면 위로 열화상이 왼쪽에서 오른쪽으로 덮인다(0.3~1.5초)
    t = i / R; t2 = T0 + LA + LAH + t; im, z, l, r = shot(G1, t2); im = im if u_(t) < 1 else im * 0; u = ease((t - .3) / 1.2)
    if u > 0: h = heat(clean(), z, l, r, t2); a_ = (i - NB + 19) / 19; h = h if a_ <= 0 else h * (1 - a_) + heat(clean(), z, l, r, t2 - 8.) * a_; k = np.clip((u * (W + 300) - 150 - np.arange(W)) / 90, 0, 1)[None, :, None]; e = np.exp(-((np.arange(W) - (u * (W + 300) - 150)) / 7.) ** 2)[None, :, None] * (0 < u < 1); im = im * (1 - k) + h * k + F32([190, 220, 255]) * e
    return hud(crop(im, *view(99))[0], G1, t, u > .5)
# ── 탈출: 마당이 빈 바탕(go/bgs) 위에 뛰는 사람(go/%04d − go/bg)을 얹는다. 물줄기는 멈추고 지붕 불은 조금 커진다
NC, LC, RC = 346, 214, 24            # 장 수 · 되풀이 시작 · 초당
def setc():
    doors(); q = np.load(D + 'go4/bgs.npz');      # 로고 자리는 바탕을 바꾸기 전에 A방면 그림에서 잰다
    c = np.nan_to_num(q['c'].astype(F32)); c = c / (1 + np.maximum(0, c.max(2, keepdims=True) - 1.5) / 2.2); l, r = P.camera(G1); P.base = lambda g, _b=(c, np.minimum(q['z'].astype(F32), 900), l, r): _b; P.JET = ()
    P.EM.append(dict(p=(12.5, .2, 8.5), rate=34., life=.9, path=lambda a: ((.25 * a, .05 * a, 2.1 * a), .55 - .30 * a), al=.55, warm=6., sx=2.0)); P.EM.append(dict(p=(12.0, -2.4, 8.3), rate=16., life=.7, path=lambda a: ((.2 * a, 0, 1.7 * a), .42 - .25 * a), al=.5, warm=6., sx=1.2))
def tn(c): c = np.nan_to_num(c.astype(F32)); c = c / (1 + np.maximum(0, c.max(2, keepdims=True) - 1.5) / 2.2); return P.tone(c)[..., ::-1].astype(F32) * 1.0
_bg = []
def fc(i):
    t = T0 + LA + LAH + 11 + i / RC; im, *_ = shot(G1, t); e = NC - 18
    if i >= e: a = (i - e + 1) / 19; im = im * (1 - a) + shot(G1, t - (NC - LC) / RC)[0] * a
    v, (x, y, s) = crop(im, *view(99)); j = i if i < LC else LC + (i - LC) % 26
    if not _bg: _bg.extend((tn(np.load(D + 'go4/bg.npz')['c']), np.load(D + 'go4/bg.npz')['box']))
    q = np.load(D + 'go4/%04d.npz' % j); b = q['box']; B_ = _bg[1]; d = cv2.GaussianBlur(tn(q['c']) - _bg[0][b[1] - B_[1]:b[3] - B_[1], b[0] - B_[0]:b[2] - B_[0]], (0, 0), .5); d *= np.clip((np.abs(d).max(2, keepdims=True) - 3) / 5, 0, 1); e_ = np.minimum(np.minimum(np.arange(d.shape[1]), np.arange(d.shape[1])[::-1])[None], np.minimum(np.arange(d.shape[0]), np.arange(d.shape[0])[::-1])[:, None]).clip(0, 8) / 8; d = d * 1.12 * F32(e_)[..., None]; ox, oy = b[0] - x * s, b[1] - y * s; M = np.float32([[1, 0, ox], [0, 1, oy]]); return hud(v + cv2.warpAffine(d, M, (CW, H)), G1, t, 0)
if __name__ == '__main__':
    if 'c' in sys.argv[1:4]: setc()
    if sys.argv[1] == 'still':
        for m, t in zip(sys.argv[2::2], sys.argv[3::2]): cv2.imwrite(D + 'st_%s_%s.jpg' % (m, t), fc(int(float(t) * RC)) if m == 'c' else (fa if m == 'a' else fb)(int(float(t) * R)), [1, 94])
    elif sys.argv[1] == 'plate': im, z, l, r = shot(G1, 30.); cv2.imwrite(D + 'plate.png', crop(im, *view(99))[0]); print({k: [round(float((a - o) * ZM[0])) for a, o in zip(P.proj(p, l, r)[:2], crop(im, *view(99))[1][:2])] for k, p in dict(sag=(12.5, 0, 8.3), wall=(12, -13.2, 7.), win=(9.6, -12.8, 5.1), edge=(12.5, -6, 7.9), door=(-4, -12.4, 3), cmdr=(3.6, -18, 2.3), crew=(-3.2, -17, 2)).items()})
    else:
        m, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); N = dict(a=NA, b=NB, c=NC)[m]; os.makedirs(D + m + '4', exist_ok=True)
        for i in range(k, N, n):
            o = D + '%s4/%04d.jpg' % (m, i)
            if not os.path.exists(o): cv2.imwrite(o, dict(a=fa, b=fb, c=fc)[m](i), [1, 96])
