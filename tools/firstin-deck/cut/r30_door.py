"""문 개방 장면 영상(2026-12-26 사용자 요청 "도어엔트리 절차 … 하지 않을때 폭발로 화세가 강해지고, 대원부상 … RIT 를 활용"): 입체로 지은 현관문 단면(town/door3d.py) 위에 불 · 연기 · 대원을 얹어 토막 영상으로 묶는다.
  DOR=<door3d.py 결과 폴더> DRAGCACHE=<걸음 저장 파일> python3 r30_door.py <l0|c1|l1|c2|l2|c3|l3|c4|l4> [초 …]   → firstin-v-door-<토막>.mp4 + .jpg(첫 화면). 초를 주면 그 때만 시험 그림(TO=폴더)
  l = 되풀이(2.44초), c = 클릭하면 한 번 도는 영상. c 의 끝 = 다음 l 의 처음 상태."""
import sys, os, math, json, pickle, subprocess
import numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)) + '/../../../taestep/media/'; DOR = os.environ['DOR'] + '/'; W, H, FPS, LN = 1456, 1080, 25, 61
ID, TS = sys.argv[1], [float(q) for q in sys.argv[2:]]; cv2.setNumThreads(1); rng = np.random.RandomState(7)
E = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1))); ramp = lambda t, a, b: E((t - a) / (b - a)); lin = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1))
def pre(a): a = a.astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a
def rd(n): return pre(np.asarray(Image.open(R + n).convert('RGBA')))
def seq(n):
    a = Image.open(R + n); o = []
    for i in range(a.n_frames): a.seek(i); o.append(pre(np.asarray(a.convert('RGBA'))))
    return o
J = json.load(open(DOR + 'door.json')); V = lambda k: np.float32(J[k]); O = V('fl'); EX = (V('fr') - O) / 4.6; EY = (V('bl') - O) / 2.9; EZ = (V('tfl') - O) / 2.5
def P(x, y, z=0): return tuple(O + EX * x + EY * y + EZ * z)
BGC = np.float32([58, 55, 83])
def plate(n): a = pre(np.asarray(Image.open(DOR + n + '.png').convert('RGBA').resize((W, H), 1))); f = (a[..., :3] + BGC * (1 - a[..., 3:] / 255)).clip(0, 255).astype(np.uint8); m = np.zeros((H, W), np.uint8); c = (int(J['tbl'][0]), int(J['tbl'][1])); m[c[1] - 40:c[1] + 6, c[0] - 26:c[0] + 26] = (f[c[1] - 40:c[1] + 6, c[0] - 26:c[0] + 26].max(2) < 40) * 255; return cv2.inpaint(f, cv2.dilate(m, np.ones((5, 5))), 4, cv2.INPAINT_TELEA).astype(np.float32)      # 벽 모서리의 검은 점을 메운다
PL = {}
def pl(n):
    if n not in PL: PL[n] = plate(n)
    return PL[n]
ANGS = [(0, 'a00'), (5, 'a05'), (10, 'a10'), (15, 'a15'), (35, 'a35'), (65, 'a65'), (95, 'a95')]
def door(a, hot=0, cool=0):      # 문 각도 → 바탕 그림. hot = 방 전체가 타는 판, cool = 불이 잡힌 판
    for (p, n), (q, m) in zip(ANGS, ANGS[1:]):
        if a <= q: u = (a - p) / (q - p); f = pl(n) if u < .02 else pl(m) if u > .98 else pl(n) * (1 - u) + pl(m) * u; break
    if hot > 0: f = f * (1 - hot) + pl('f95') * hot
    if cool > 0: f = f * (1 - cool) + pl('a50') * cool
    return f.copy()
def blit(f, s, x, y, a=1., mask=None):      # 미리 곱한 조각 s 의 왼쪽 위를 (x, y)에
    x, y = int(round(x)), int(round(y)); h, w = s.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    q = s[y0 - y:y1 - y, x0 - x:x1 - x]
    if mask is not None: q = q * mask[y0:y1, x0:x1, None]
    if a < 1: q = q * a
    f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - q[..., 3:] / 255) + q[..., :3]
def tf(s, k, ang=0, flip=False, kx=1.):      # 크기 · 돌리기(시계 방향 도)
    if flip: s = s[:, ::-1]
    h, w = s.shape[:2]; c, n = math.cos(math.radians(ang)), math.sin(math.radians(ang)); M = np.float32([[c * k * kx, -n * k], [n * k * kx, c * k]]); C = np.float32([[0, 0], [w, 0], [0, h], [w, h]]) @ M.T; mn = C.min(0); sz = np.ceil(C.max(0) - mn).astype(int) + 2
    if k < .8: s = cv2.GaussianBlur(s, (0, 0), .4 / k)
    return cv2.warpAffine(s, np.float32([[M[0, 0], M[0, 1], 1 - mn[0]], [M[1, 0], M[1, 1], 1 - mn[1]]]), (int(sz[0]), int(sz[1])), flags=cv2.INTER_LINEAR), lambda ax, ay: (np.float32([ax, ay]) @ M.T - mn + 1)
def glow(f, x, y, r, col, a):      # 빛(스크린 합성)
    x0, y0, x1, y1 = [int(v) for v in (max(0, x - r), max(0, y - r), min(W, x + r), min(H, y + r))]
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 2 * a; f[y0:y1, x0:x1] = 255 - (255 - f[y0:y1, x0:x1]) * (1 - g[..., None] * np.float32(col) / 255)
def poly(pts, blur=1.2): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(pts) * 8)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m, (0, 0), blur).astype(np.float32) / 255
ROOM = poly([J['tfl'], J['tbl'], J['tbr'], J['tfr'], J['fr'], J['fl']]); DOORP = poly([J['d0'], J['dt0'], J['dt1'], J['d1']], .8); LEFT = np.zeros((H, W), np.float32); LEFT[:, :int(J['fr'][0]) - 5] = 1; INSIDE = np.maximum(LEFT, DOORP)
HALL = poly([J['tfr'], J['tbr'], P(8.5, 2.9, 2.5), P(8.5, 2.9), P(8.5, 0), J['fr']])
# ── 연기: 흐르는 얼룩 두 겹 ──
def fbm(n=1024):
    o = np.zeros((n, n), np.float32)
    for s, w in ((90, 1.), (42, .6), (18, .32), (8, .14)): q = cv2.GaussianBlur(np.tile(rng.randn(n, n).astype(np.float32), (3, 3)), (0, 0), s)[n:2 * n, n:2 * n]; o += q / q.std() * w
    return np.clip(o / o.std() * .22 + .5, 0, 1)
NZ = [fbm(), fbm()]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); Mi = np.linalg.inv(np.float32([[EX[0], EZ[0]], [EX[1], EZ[1]]]))
def noise(t, L): a, b = [np.take(np.take(NZ[i], (np.arange(H) * 1 + int(round(vy * t / L * 1024))) % 1024, 0), (np.arange(W) + int(round(vx * t / L * 1024))) % 1024, 1) for i, (vx, vy) in enumerate(((1, 0), (-1, 1)))]; return (a + b) / 2
def zmap(depth): m = O + EY * depth; return Mi[1, 0] * (xx - m[0]) + Mi[1, 1] * (yy - m[1])      # 그 깊이로 볼 때의 높이(m)
ZR, ZH = zmap(1.45), zmap(1.6)
def smoke(f, mask, Z, zs, dens, t, L, col=(30, 27, 30), warm=0):      # zs 높이 위로 고인 연기
    n = noise(t, L); a = np.clip((Z - zs + (n - .5) * 1.1) / .55, 0, 1); a = a * a * (3 - 2 * a) * dens * mask * (.72 + .5 * n); a = np.clip(a, 0, .97)[..., None]; c = np.float32(col) + (n[..., None] - .4) * 60 + np.float32([70, 24, 4]) * warm * np.clip(1.5 - Z, 0, 1)[..., None]; f[:] = f * (1 - a) + c * a
PUFF = []      # 부드러운 연기 덩이
for i in range(5):
    n = 220; q = np.hypot(*(np.mgrid[0:n, 0:n] - n / 2)) / (n / 2); z = NZ[i % 2][i * 150:i * 150 + n, i * 90:i * 90 + n]; a = np.clip((1 - q) * 1.5 + (z - .5) * 1.4, 0, 1) * np.clip((1 - q) * 4, 0, 1); s = np.zeros((n, n, 4), np.float32); s[..., 3] = a * 255; s[..., :3] = (np.float32([46, 42, 46]) + (z[..., None] - .5) * 90).clip(8, 120) * a[..., None]; PUFF.append(s)
def leak(f, t, L, amt=1., n=9, top=.0):      # 문 위 틈으로 새어 나오는 연기(되풀이되게)
    for i in range(n): u = (t / L + i / n) % 1; x, y = P(4.72 + u * .5, .7 + (i * .37 % 1) * .95, 2.05 + u * .5 + top); s, _ = tf(PUFF[i % 5], (.12 + .42 * u) * (.8 + .4 * amt), i * 70 + u * 50); blit(f, s, x - s.shape[1] / 2, y - s.shape[0] / 2, .62 * amt * math.sin(math.pi * u))
# ── 불 ──
RF, WF, FV = seq('firstin-s-roomfire.webp'), seq('firstin-s-winfire2f.webp'), seq('firstin-s-flamev.webp')
def feather(S_):      # 밑이 자른 듯 곧은 것을 풀어 준다
    h, w = S_[0].shape[:2]; y = np.arange(h)[:, None] / h; x = np.abs(np.arange(w)[None] / w - .5) * 2; m = np.clip((1.0 - y + .10 * np.sin(np.arange(w)[None] / w * 23)) / .34, 0, 1) * np.clip((1 - x) / .16, 0, 1); return [q * m[..., None] for q in S_]
WB, RB = feather(WF), feather(RF)
def fire(f, S_, i, x, y, k, a=1., mask=None, ang=0, kx=1., flip=False): s, q = tf(S_[int(i) % 61], k, ang, flip, kx); h, w = S_[0].shape[:2]; c = q(w / 2, h * .96); blit(f, s, x - c[0], y - c[1], a, mask)
def roomfire(f, i, k, all_=0):      # k = 히터 · 소파 쪽 불 크기, all_ = 방 전체
    m = ROOM; x, y = P(1.35, 1.75); glow(f, x, y - 90 * k, 330 * k + 90, (255, 120, 30), .55 + .08 * math.sin(i * 2 * math.pi * 3 / 61))
    if all_ > 0:
        for j, (a, b, z, kk, S_) in enumerate(((.5, 2.4, .1, .95, WB), (2.0, 2.6, .2, 1.15, WB), (3.4, 2.6, .1, 1.05, WB), (4.1, 1.7, 0, .8, RB), (.8, 1.2, 0, .9, RB), (2.7, 1.0, 0, 1.0, RB))): x, y = P(a, b, z); fire(f, S_, i + j * 13, x, y, kk * (.35 + .65 * all_), min(1, all_ * 1.4), m, flip=j % 2 == 1)
    if k > .02: x, y = P(1.3, 1.75, .0); fire(f, RF, i, x, y, .92 * k, min(1, k * 2.4), m); x, y = P(2.2, 2.3, .45); fire(f, RF, i + 27, x, y, .62 * k, min(1, k * 2), m, flip=True)
# ── 대원 ──
_e = rd('firstin-s-en24-d-v.webp'); EN = [_e[:, i * 265:i * 265 + 265] for i in range(25)]; KP = .92; _b = rd('firstin-s-en-d2.png'); BR = _b[:, 265:530]
def shadow(f, x, y, w, a=.42): s = np.zeros((60, int(w) + 40, 4), np.float32); cv2.ellipse(s, (s.shape[1] // 2, 30), (int(w / 2), 11), 0, 0, 360, (0, 0, 0, 255 * a), -1); blit(f, cv2.GaussianBlur(s, (0, 0), 6), x - s.shape[1] / 2, y - 30)
def crew(f, s, x, y, k=1., flip=False, ang=0, mask=None, a=1., low=0):      # 발 자리(x, y), low = 몸을 낮춘 정도
    if mask is None: shadow(f, x + 4, y - 3, 128 * k, .42 * a)
    h = s.shape[0]; foot = 301 if h < 320 else 330
    if low: s = cv2.warpAffine(s, np.float32([[1, 0, 0], [0, 1 - low, foot * low]]), (s.shape[1], h), flags=cv2.INTER_LINEAR)
    o, q = tf(s, KP * k, ang, flip); c = q(130, foot); blit(f, o, x - c[0], y - c[1], a, mask)
def hosep(pts, n=90):
    p = np.float32(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = np.linspace(0, d[-1], n)
    q = np.float32([np.interp(t, d, p[:, i]) for i in (0, 1)]).T
    for _ in range(26): q[1:-1] = (q[:-2] + q[2:] + 2 * q[1:-1]) / 4
    return q
def hose(f, pts, t, flow=0, wd=9):
    q = hosep(pts); L = np.zeros((H, W, 4), np.float32); c = lambda v: np.int32(np.float32(v) * 8); line = lambda p, col, w: cv2.polylines(L, [c(p)], False, col, w, cv2.LINE_AA, 3)
    line(q + [2, 5], (0, 0, 0, 90), wd + 5); L = cv2.GaussianBlur(L, (0, 0), 2.2); line(q, (92, 84, 88, 255), wd + 3); line(q, (214, 203, 196, 255), wd); line(q - [0, wd * .22], (243, 236, 230, 255), max(2, wd // 3))
    if flow > 0:
        g = len(q) // 9
        for j in range(9): a = int((j + (1 - (t * 1.2) % 1)) * g); seg = q[a:a + 4]; seg = seg if len(seg) > 1 else None; seg is not None and line(seg, tuple(np.float32([110, 214, 245, 255]) * [1, 1, 1, 1]), max(3, wd // 2))
    blit(f, L, 0, 0)
JT = seq('firstin-s-waterb.webp')
def jet(f, x, y, tx, ty, i, a=1., fat=1., mask=None):      # 관창(x, y) → (tx, ty)
    L = math.hypot(x - tx, y - ty); k = L / 352; ang = math.degrees(math.atan2(y - ty, x - tx)); s = JT[int(i) % len(JT)]; o, q = tf(cv2.resize(s, None, fx=1, fy=fat), k, ang + 4); c = q(434, 142 * fat); blit(f, o, x - c[0], y - c[1], a, mask)
_c = pickle.load(open(os.environ['DRAGCACHE'], 'rb')); RW, RX, RW2, RHOLD, RREST = _c[0], np.asarray(_c[1]) / .43, _c[2], _c[3], _c[4]
RW = [pre(q) if q.max() > 260 else q for q in RW]; BGR = lambda s: s[..., [2, 1, 0, 3]]      # 저장된 걸음은 BGR(미리 곱함)
def resc(f, s, x, y, right, k=.92): o, q = tf(BGR(s), k, 0, right); c = q(103 if not right else 213 - 103, 333 if s.shape[0] > 320 else 303); blit(f, o, x - c[0], y - c[1])
def nohose(s):      # 쓰러진 사람: 관창 · 호스 꼬리를 떼어 낸다
    s = s.copy(); m = np.ones(s.shape[:2], np.float32); m[100:158, :78] = 0; m[135:190, 212:] = 0; return s * cv2.GaussianBlur(m, (0, 0), 1)[..., None]
LY = nohose(EN[0])
def lying(f, x, y, ang=90, a=1.):      # (x, y) = 등이 닿은 바닥 가운데, ang 90 = 누움(머리 오른쪽)
    if ang > 60: shadow(f, x, y + 4, 250, .5 * a)
    o, q = tf(LY, KP, ang); c = q(190 - 18 * (ang < 80), 170); blit(f, o, x - c[0], y - c[1], a)
def strap(f, a, b, sag=6): p = np.float32([(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u)) for u in np.linspace(0, 1, 14)]); L = np.zeros((H, W, 4), np.float32); cv2.polylines(L, [np.int32(p * 8)], False, (232, 104, 40, 255), 5, cv2.LINE_AA, 3); blit(f, L, 0, 0)
# ── 자리 ──
N1, H1 = P(5.55, 2.25), P(6.5, 2.35)      # 문 옆(측면) 대기: 관창 · 보조
HD = P(5.25, .28)                         # 손잡이 쪽 — 문을 여는 사람
OUTH = [P(7.2, 1.2), P(7.6, .5), P(7.9, -.1), (P(8.2, -.5)[0] + 60, P(8.2, -.5)[1] + 40)]
TIP = lambda x, y, k=1.: (x - 122 * KP * k, y - 172 * KP * k)      # 관창 끝
TAIL = lambda x, y, k=1.: (x + 116 * KP * k, y - 136 * KP * k)      # 호스 꼬리
CYC = 22; STEP = 9.4      # 걸음 한 바퀴 장 수 · 장마다 나아가는 px
walk = lambda d: EN[int(d / STEP) % 24]
IN1, IN2 = P(3.35, 1.15), P(4.15, .75)      # 방 안
def hosecrew(f, n, h, t, flow, k=1.):      # 관창수 → 보조 → 바닥 → 계단
    a = TAIL(*n); g = (h[0] - 40, h[1] - 150); b = TAIL(*h); hose(f, [a, ((a[0] + g[0]) / 2, max(a[1], g[1]) + 12), g], t, flow); hose(f, [b, (b[0] + 34, b[1] + 30), (b[0] + 52, h[1] - 20), (b[0] + 30, h[1] + 34)] + [q for q in OUTH if q[0] > b[0] + 10 or q[1] > h[1] + 60][-3:], t, flow)
def frame(id_, t):
    """그 토막의 t 초 화면"""
    L = LN / FPS; i = int(round(t * FPS)); lt = t % L
    if id_ in ('l0', 'c1', 'l1'):
        f = door(0); roomfire(f, i, .85); smoke(f, ROOM, ZR, 1.25, .93, lt, L, warm=.6); leak(f, lt, L)
        if id_ != 'l0':
            for (gx, gy), dl, tail in ((H1, .55, 1), (N1, 0, 0)) if 0 else ((H1, .5, 1), (N1, 0, 0)):
                pass
            T = 2.6; q = [(N1, 0), (H1, .45)]; pos = []
            for (gx, gy), dl in q:
                sx, sy = P(8.75, 2.5); u = 1 if id_ == 'l1' else 1 - (1 - lin(t, .1 + dl, T + dl)) ** 1.6; pos.append((sx + (gx - sx) * u, sy + (gy - sy) * u, u))
            n, h = pos; fl = 1 if id_ == 'l1' else ramp(t, 3.2, 3.6); vis = lambda u: float(np.clip(u * 9, 0, 1))
            if n[2] > .3: hosecrew(f, n, h, lt, fl)
            for (x, y, u), dl in ((h, .45), (n, 0)): s = BR if u >= .999 else walk((1 - u) * 500 * -1 % 100000); lw = 0 if id_ == 'c1' and u < 1 else .10 * (1 if id_ == 'l1' else ramp(t, T + dl, T + dl + .5)); crew(f, s, x, y, low=lw, a=vis(u))
        return f
    if id_ in ('c2', 'l2'):
        en = id_ == 'l2'; g = lambda *k: float(np.interp(t, k[::2], k[1::2])); ang = 65 if en else g(1.15, 0, 1.55, 15, 3.0, 15, 3.35, 0, 4.3, 0, 4.65, 15, 6.1, 15, 6.4, 0, 7.4, 0, 8.0, 65); k = .22 if en else g(0, .85, 1.7, .9, 3.0, .74, 4.7, .74, 6.1, .5, 8.8, .5, 10.4, .22); cool = 0 if not en and t < 9.2 else 1 if en else ramp(t, 9.2, 10.6)
        f = door(ang, 0, cool * .75); roomfire(f, i, k); smoke(f, ROOM, ZR, 1.7 if en else g(0, 1.25, 3, 1.35, 6, 1.5, 9, 1.55, 10.6, 1.7), .55 if en else g(0, .93, 6, .82, 10.6, .55), lt, L, col=(58, 55, 60) if cool > .5 else (30, 27, 30), warm=.6 * (1 - cool)); leak(f, lt, L, .5 if en else 1 + (.9 if 10 < ang < 30 else 0) - .5 * cool)
        if 8 < ang < 30: u = (ang - 8) / 7; x, y = P(4.62, .75, 1.95); fire(f, FV, i * 1.4, x + 26, y + 30, .34 * u * (.8 + .2 * math.sin(i)), .9, None, 62)      # 위 틈으로 불꽃이 핥고 나온다
        if en: n, h, un, uh = IN1, IN2, 1, 1
        else:
            un, uh = ramp(t, 8.1, 9.9), ramp(t, 8.7, 10.5); way = lambda A, B, u: (lambda M_: (A[0] + (M_[0] - A[0]) * u * 2, A[1] + (M_[1] - A[1]) * u * 2) if u < .5 else (M_[0] + (B[0] - M_[0]) * (u * 2 - 1), M_[1] + (B[1] - M_[1]) * (u * 2 - 1)))(P(4.95, 1.15))
            n = way(N1, IN1, un); ho = ramp(t, .1, 1.0); h0 = (H1[0] + (HD[0] - H1[0]) * ho, H1[1] + (HD[1] - H1[1]) * ho); h = way(h0, IN2, uh)
        j1 = 1 if (en or 1.75 < t < 2.85 or 4.85 < t < 5.95 or t > 9.9) else 0; ins = lambda u: INSIDE if u > .52 else None
        if en or un > .5: hose(f, [TAIL(*n), P(4.7, 1.0, .5), P(5.4, 1.1), P(6.6, 1.2)] + OUTH, lt, 1)
        else: hose(f, [TAIL(*n), (TAIL(*n)[0] + 40, TAIL(*n)[1] + 40), P(6.6, 1.9), P(7.2, 1.2)] + OUTH[1:], lt, 1)
        fr = lambda u, a, b: walk(u * 260) if 0 < u < 1 else BR
        D = [(n, un, fr(un, 0, 0)), (h, uh, walk(ramp(t, .1, 1.0) * 300) if not en and t < 1.0 else fr(uh, 0, 0))]
        for (x, y), u, s in sorted(D, key=lambda q: q[0][1]):
            if s is D[1][2] and u <= .02: s = nohose(s)
            crew(f, s, x, y, k=.93 if u > .52 else 1, low=.10, mask=ins(u))
        if j1:
            x, y = TIP(*n); y += 14
            if en or un > .9: tx, ty = P(1.55, 1.75, .45); jet(f, x, y, tx, ty, i, .95, 1.0, ROOM)
            else: tx, ty = P(3.0, 1.0, 1.75); jet(f, x, y, tx, ty, i, .95, .8, np.maximum(LEFT, np.maximum(DOORP, HALL * (xx > J['d0'][0]))))
        return f
    # ── 건너뛰면 ──
    N3, H3 = P(5.55, 1.05), P(6.5, 1.2); LYP = P(6.55, .95); HB = P(7.15, 1.75); TB = 2.5; tt = t if id_ == 'c3' else 99
    hot = ramp(tt, TB - .05, TB + .25); al = ramp(tt, TB - .1, TB + .5); f = door(95 * ramp(tt, .7, 1.05), hot); roomfire(f, i, .85 + .5 * ramp(tt, 1.2, TB), al)
    smoke(f, ROOM, ZR, float(np.interp(tt, [0, 1, TB - .4, TB, 99], [1.0, 1.0, .8, 1.75, 1.75])), .95 - .2 * al, lt, L, warm=1)
    if tt < 1.1: leak(f, lt, L, 1.2)
    if 1.1 < tt < TB + .1:      # 새 공기가 바닥으로 빨려 든다
        for j in range(16):
            u = (tt * 1.5 + j / 16) % 1; a = math.sin(math.pi * u) * ramp(tt, 1.1, 1.4); x0, y0, z0 = 7.3 - 4.6 * u, .5 + (j * .61 % 1) * 1.5, .15 + (j * .37 % 1) * .8; p, q = P(x0, .9 + (y0 - .9) * min(1, abs(x0 - 4.6) / 1.6 + .25), z0), P(x0 + .5, .9 + (y0 - .9) * min(1, abs(x0 + .5 - 4.6) / 1.6 + .25), z0); Ls = np.zeros((H, W, 4), np.float32); cv2.line(Ls, tuple(int(v * 8) for v in p), tuple(int(v * 8) for v in q), (196, 232, 255, 255), 5, cv2.LINE_AA, 3); blit(f, cv2.GaussianBlur(Ls, (0, 0), 1.4), 0, 0, .8 * a, np.maximum(HALL * (xx > J['d0'][0]), INSIDE))
        k = (tt - 1.1) / (TB - 1.1); x, y = P(4.62, 1.2, 1.7); [blit(f, tf(PUFF[j], .5 + .5 * k, j * 60 + tt * 30)[0], x - 60 + j * 26, y - 90 - j * 12, .7 * k) for j in range(3)]
    if id_ in ('c4', 'l4', 'l3') or tt > TB: sm = ramp(tt, TB + .1, TB + 1.6); smoke(f, HALL, ZH, 2.6 - 1.05 * sm, .9 * sm, lt, L, col=(34, 30, 33)); x, y = P(4.7, 1.2, 1.35); fire(f, FV, i, x + 58, y + 84, 1.05 * al, .95 * al * (1 if tt > TB + 1.1 else 0) + 0, None, 34)
    kb = lin(tt, TB, TB + .55); kb = 1 - (1 - kb) ** 2
    if id_ in ('l3', 'c3'):
        nx, ny = N3[0] + (LYP[0] - N3[0]) * kb, N3[1] + (LYP[1] - N3[1]) * kb - 70 * math.sin(math.pi * kb); hx, hy = H3[0] + (HB[0] - H3[0]) * kb, H3[1] + (HB[1] - H3[1]) * kb - 34 * math.sin(math.pi * kb)
        hose(f, [TAIL(*H3) if kb < .1 else TAIL(hx, hy), P(7.4, 1.3)] + OUTH[1:], lt, 1)
        if kb == 0: hose(f, [TAIL(*N3), ((TAIL(*N3)[0] + H3[0]) / 2, TAIL(*N3)[1] + 20), (H3[0] - 40, H3[1] - 150)], lt, 1)
        crew(f, EN[0] if kb == 0 else BR, hx, hy, ang=14 * math.sin(math.pi * kb), low=.0 if kb == 0 else .12 * kb)
        if kb == 0: crew(f, EN[0], *N3)
        elif kb < 1: lying(f, nx, ny - 40 * (1 - kb), 12 + 78 * kb)
        else: lying(f, *LYP)
    else:      # RIT: 달려와 어깨끈을 잡고 계단 쪽으로 끌어낸다. 보조는 물로 막는다
        t4 = t if id_ == 'c4' else 99; Rin = lin(t4, 1.0, 3.3); Rin = 1 - (1 - Rin) ** 1.5; dr = lin(t4, 4.4, 8.6); dr = dr * dr * (3 - 2 * dr) * .4 + dr * .6; END = P(8.0, 2.35); S0 = P(9.0, 2.5)
        lx, ly = LYP[0] + (END[0] - LYP[0] - 150) * dr, LYP[1] + (END[1] - LYP[1] + 30) * dr; ga, gb = (lx + 196, ly + 8), (lx + 218, ly - 34)
        hose(f, [TAIL(*HB), P(7.6, 1.6), P(7.9, .9)] + OUTH[2:], lt, 1)
        x, y = TIP(*HB); y += 14; tx, ty = P(4.9, 1.2, 1.35); on = ramp(t4, 1.6, 1.9)
        def B():
            for (gx, gy), dl, W_ in ((gb, .35, RW2), (ga, 0, RW)):
                u = 1 if t4 > 90 else 1 - (1 - lin(t4, 1.0 + dl, 3.3 + dl)) ** 1.5
                if t4 < 1.0 + dl: continue
                px, py = S0[0] + (gx - S0[0]) * u, S0[1] + (gy - S0[1]) * u
                if u < 1: resc(f, W_[10 + int(t4 * FPS * 1.5) % 76], px, py, False)
                elif t4 < 4.4: resc(f, RHOLD[2 if t4 > 3.8 else 1], px, py, False)
                elif t4 < 8.6: dd = (LYP[0] - lx) * -1 / .92; jx = int(np.searchsorted(RX, dd)) % len(W_); strap(f, (lx + 104, ly - 22), (px + 16, py - 128)); resc(f, W_[max(8, min(jx, len(W_) - 1))], px, py, True)
                else: strap(f, (lx + 104, ly - 22), (px + 16, py - 128)); resc(f, RREST, px, py, True)
        A = lambda: (crew(f, BR, *HB, low=.10), jet(f, x, y, tx, ty, i, .95 * on, 1.25) if on > 0 else None)
        A() if HB[1] < ly else None; lying(f, lx, ly); B(); A() if HB[1] >= ly else None
    if TB - .05 <= tt < TB + 1.5:      # 터진다: 불덩이가 문으로 쏟아져 나온다
        u = tt - TB; ox, oy = P(4.65, 1.2, 1.0); glow(f, ox + 120, oy, 760, (255, 176, 80), max(0, 1.15 * math.exp(-u * 2.6)))
        for j in range(9):
            v = max(0, u - (j % 3) * .05); sp = 1 - math.exp(-v * 4.2); an = (-34, -12, 10, 26, -50, 0, 40, -22, 18)[j]; r = (330, 420, 380, 260, 250, 520, 200, 470, 330)[j] * sp; x, y = ox + r * math.cos(math.radians(an)), oy + r * .8 * math.sin(math.radians(an)) - 40 * v; fire(f, (WB, RB)[j % 2], i * 1.5 + j * 9, x, y + 130 * sp, .25 + 1.05 * sp, max(0, 1 - max(0, v - .45) / .75), None, an * .6 + 20, 1.1, j % 2 == 1)
        for j in range(7): v = max(0, u - .25); s, _ = tf(PUFF[j % 5], .5 + 1.9 * (1 - math.exp(-v * 2)), j * 51 + v * 40); blit(f, s, ox + 60 + j * 78 - s.shape[1] / 2, oy - 150 - 60 * v - (j % 3) * 34 - s.shape[0] / 2, .8 * min(1, v * 3) * max(0, 1 - v / 1.3))
        for j in range(60):      # 불티
            a = rng_a[j]; r = rng_r[j] * (1 - math.exp(-u * 3)); x, y = ox + r * math.cos(a), oy + r * math.sin(a) + 190 * u * u; b = max(0, 1 - u / 1.3)
            if b > 0 and 0 < x < W - 4 and 0 < y < H - 4: glow(f, x, y, 9, (255, 190, 90), 1.6 * b)
        if -.02 <= u < .16: f[:] = f + (np.float32([255, 236, 200]) - f) * (.82 * (1 - u / .16))
        k = 13 * math.exp(-max(0, u) * 4); f = cv2.warpAffine(f, np.float32([[1, 0, k * math.sin(i * 2.4)], [0, 1, k * math.cos(i * 3.1)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return f
rng_a = rng.uniform(-1.1, .5, 60); rng_r = rng.uniform(180, 720, 60)
DUR = dict(c1=3.9, c2=10.8, c3=5.4, c4=9.2)
if TS:
    for t in TS: cv2.imwrite('%s/%s_%05.2f.jpg' % (os.environ['TO'], ID, t), frame(ID, t).clip(0, 255).astype(np.uint8)[..., ::-1])
    sys.exit()
n = LN if ID[0] == 'l' else int(DUR[ID] * FPS); o = R + 'firstin-v-door-' + ID
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3400k', '-bufsize', '6800k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    q = frame(ID, i / FPS).clip(0, 255).astype(np.uint8); p.stdin.write(q.tobytes())
    if i == 0: Image.fromarray(q).save(o + '.jpg', quality=88)
p.stdin.close(); p.wait(); print(ID, n, os.path.getsize(o + '.mp4') // 1024, 'KB')
