"""문 개방 장면 영상(2026-12-26 사용자 요청 "도어엔트리 절차 … 하지 않을때 폭발로 화세가 강해지고, 대원부상 … RIT 를 활용"): 입체로 지은 현관문 단면(town/door3d.py) 위에 불 · 연기 · 대원을 얹어 토막 영상으로 묶는다.
  DOR=<door3d.py 결과 폴더> DRAGCACHE=<걸음 저장 파일> python3 r30_door.py <l0|c1|l1|c2|l2|c3|l3|c4|l4> [초 …]   → firstin-v-door2-<토막>.mp4 + .jpg(첫 화면). 초를 주면 그 때만 시험 그림(TO=폴더)
  l = 되풀이(2.44초), c = 클릭하면 한 번 도는 영상. c 의 끝 = 다음 l 의 처음 상태."""
import sys, os, math, json, pickle, subprocess
import numpy as np, cv2
from PIL import Image
from scipy.spatial import cKDTree as KD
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
# 호스 잇기(2026-12-27 사용자 지적 "대원이 들고있는 소방호스가 불완전해"): 조각마다 호스가 끝나는 점을 재어 거기서 이어 그린다. 관창은 관창수만, 보조는 같은 호스를 잡는다
def tube(shape, q, R_, s0=0., cp=None, t=0, flow=0):      # 수관(2026-12-27 사용자 요청 「연결된 수관 디테일」): 점마다 가운데 선까지의 거리를 재어 둥근 그늘 · 짠 천의 결 · 색 줄 · 은색 결합구를 그린다
    q = np.float32(q); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; n = max(4, int(d[-1] / .6)); u = np.linspace(0, d[-1], n); c = np.float32([np.interp(u, d, q[:, k]) for k in (0, 1)]).T; tg = np.gradient(c, axis=0); tg /= np.maximum(np.hypot(*tg.T), 1e-6)[:, None]
    h_, w_ = shape[:2]; m = np.zeros((h_, w_), np.uint8); cv2.polylines(m, [np.int32(c * 8)], False, 255, int(R_ * 2.9) + 5, cv2.LINE_8, 3); ys, xs = np.nonzero(m); L = np.zeros((h_, w_, 4), np.float32)
    if not len(ys): return L
    P_ = np.float32([xs, ys]).T; _, k = KD(c).query(P_); v = P_ - c[k]; side = v[:, 0] * -tg[k, 1] + v[:, 1] * tg[k, 0]; al_ = v[:, 0] * tg[k, 0] + v[:, 1] * tg[k, 1]; dist = np.hypot(*v.T); ss = u[k] + s0 + np.clip(al_, -1, 1); up = np.where(tg[k, 0] >= 0, side, -side) / R_; up = np.where(np.abs(tg[k, 0]) < .25, side * np.sign(tg[k, 1] + 1e-6) * -1 / R_ * .6 + up * .4, up)      # up: -1 = 빛 받는 위쪽, 1 = 그늘진 아래쪽
    Rr = np.full(len(ys), R_, np.float32); met = np.zeros(len(ys), bool); x_ = None
    if cp is not None: x_ = ss - cp; a_ = np.abs(x_); met = a_ < 11.5; Rr = np.where(met, R_ * np.where(a_ < 2.0, 1.36, np.where(a_ > 8.5, 1.12, 1.26)), Rr)
    up = up * R_ / Rr; e = np.clip(up, -1, 1); lit = np.interp(e, [-1, -.72, -.38, 0, .45, .8, 1], [.80, 1.06, 1.13, 1.0, .82, .62, .46]); col = np.float32([190, 176, 172]) * lit[:, None]
    weave = .055 * np.sin(2 * np.pi * (ss + side * .8) / 3.4) + .035 * np.sin(2 * np.pi * (ss - side * .8) / 3.4); col *= (1 + weave * (1 - e * e))[:, None]; sp = np.clip(1 - np.abs(e + .42) / .16, 0, 1) * .55; col = col * (1 - sp[:, None]) + np.float32([250, 244, 240]) * sp[:, None]
    st = np.clip(1.25 - np.abs(e - .16) / .13, 0, 1) * .62; col = col * (1 - st[:, None]) + np.float32([196, 74, 44]) * lit[:, None] * st[:, None]      # 옆면의 붉은 줄
    if flow > 0: g_ = np.maximum(0, np.cos(2 * np.pi * (ss / 74 + t / (LN / FPS) * 3))) ** 6 * .20 * min(1, flow); col = col * (1 - g_[:, None]) + np.float32([222, 240, 250]) * g_[:, None]
    if cp is not None and met.any():
        a_ = np.abs(x_); ml = np.interp(e, [-1, -.7, -.42, -.15, .25, .6, 1], [.52, .95, 1.38, .92, .66, .50, .30]); mc = np.float32([176, 180, 190]) * ml[:, None]; gr = np.where(np.abs(a_ - 2.6) < .9, .42, np.where(np.abs(a_ - 8.4) < .8, .5, 1.)); lug = np.where((np.abs(x_ - 5.2) < 1.8) & (np.abs(e) < .30), .55, 1.); mc = mc * (gr * lug)[:, None]; w = np.clip((11.5 - a_) / 1., 0, 1)[:, None]; col = col * (1 - w) + mc * w
    A_ = np.clip(Rr - dist + .5, 0, 1) * np.where(dist > Rr - 1.1, .96, 1); L[ys, xs, 3] = 255 * A_; L[ys, xs, :3] = col.clip(0, 255) * A_[:, None]; return L
CUTX = 206; HP = {}
def dark(s):      # 팔과 가슴 사이에 남은 바탕 조각(흰 · 하늘색 · 빈 구멍)을 부드러운 그늘로
    q = s[110:142, 82:106].copy(); r = q[..., :3] / np.maximum(q[..., 3:] / 255, .02); m = ((q[..., 3] < 235) | ((r.min(-1) > 118) & (r.max(-1) - r.min(-1) < 60)) | (r.max(-1) < 12)).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]; s[110:142, 82:106] = q * (1 - m) + np.float32([33, 31, 37, 255]) * m; return s
def cy(s, x0, x1, y0, y1): a = s[y0:y1, x0:x1, 3]; w = a.sum(); return y0 + float((a * np.arange(y1 - y0)[:, None]).sum() / max(w, 1))
def cutend(s): t, n = cy(s, CUTX - 3, CUTX + 3, 128, 200), cy(s, 14, 26, 100, 165); m = np.ones(s.shape[:2], np.float32); m[120:200, CUTX:] = np.clip(1 - np.arange(265 - CUTX) / 5., 0, 1); s = s * m[..., None]; HP[id(s)] = (t, n); return s
def grab(s, bare=False):      # 관창을 없앤 보조 — 수관을 두 손으로 받친다. bare = 수관도 놓은 모습(문을 여는 사람)
    t, n = HP[id(s)]; s = s.copy(); a0 = int(n) - 26; s[a0:a0 + 52, :40] = 0; s[a0:a0 + 52, 40:43] *= .5
    b = s[..., :3].clip(0, 255).astype(np.uint8); m = np.zeros(s.shape[:2], np.uint8); y0, y1 = int(n) - 12, int(n) + 18; m[y0:y1, 74:92] = (b.min(-1) > 84)[y0:y1, 74:92]; m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; s = s * (1 - m) + np.float32([36, 35, 42, 255]) * m * (s[..., 3:] / 255)      # 관창 뒤 은색 고리 → 장갑 그늘
    if bare:      # 옆구리로 나가던 수관을 지운다: 몸 위는 옷으로 메우고 몸 밖은 비운다
        L = np.zeros(s.shape[:2], np.uint8); cv2.line(L, (150, int(t) - 22), (212, int(t) + 3), 255, 19); out = L.copy(); out[:, :188] = 0; inn = L.copy(); inn[:, 188:] = 0; b = s[..., :3].clip(0, 255).astype(np.uint8); lum = b.astype(int); inn = cv2.dilate(((inn > 0) & (lum.max(-1) - lum.min(-1) < 48) & (lum.min(-1) > 52)).astype(np.uint8), np.ones((3, 3), np.uint8)); s[..., :3] = np.where(inn[..., None] > 0, cv2.inpaint(b, inn, 4, cv2.INPAINT_TELEA), s[..., :3]); s = s * (1 - cv2.GaussianBlur((out > 0).astype(np.float32), (0, 0), .7)[..., None])
    else:
        L = tube(s.shape, np.float32([(37, n - 4), (52, n - 1), (70, n + 3), (92, n + 9)]), 6.3); L[:, :39] *= np.clip((np.arange(39) - 36.) / 2, 0, 1)[None, :, None]; s = s * (1 - L[..., 3:] / 255) + L
        G = np.zeros(s.shape, np.float32)      # 앞손 손가락이 수관을 감싼다
        for k_, x in enumerate((49, 54.5, 60, 65.5)): p0, p1 = (x + 1.5, n - 8 + k_ * .9), (x - 1.0, n + 7 + k_ * .9); [cv2.line(G, (int((p0[0] - o_) * 8), int(p0[1] * 8)), (int((p1[0] - o_) * 8), int(p1[1] * 8)), c, w_, cv2.LINE_8, 3) for c, w_, o_ in (((20, 19, 24, 255), 7, 0), ((44, 43, 51, 255), 5, 0), ((72, 71, 82, 255), 1, .8))]
        G = cv2.GaussianBlur(G, (0, 0), .65); s = s * (1 - G[..., 3:] / 255) + G
    HP[id(s)] = (t, n); return s
EN = [cutend(dark(q.copy())) for q in EN]; BR = cutend(dark(BR.copy())); ENG, BRG = [grab(q) for q in EN], grab(BR); ENB, BRB = [grab(q, True) for q in EN], grab(BR, True); HP = {k: v for k, v in HP.items()}
def at(s, px, py, x, y, k=1., low=0, ang=0): foot = 301 if s.shape[0] < 320 else 330; dx, dy = (px - 130) * KP * k, (py - foot) * (1 - low) * KP * k; a = math.radians(ang); return (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a))
def tail(s, *q, **k): return at(s, CUTX - 4, HP[id(s)][0] - .5, *q, **k)
def hand(s, *q, **k): return at(s, 38, HP[id(s)][1] - 4, *q, **k)
def shadow(f, x, y, w, a=.42): s = np.zeros((60, int(w) + 40, 4), np.float32); cv2.ellipse(s, (s.shape[1] // 2, 30), (int(w / 2), 11), 0, 0, 360, (0, 0, 0, 255 * a), -1); blit(f, cv2.GaussianBlur(s, (0, 0), 6), x - s.shape[1] / 2, y - 30)
def crew(f, s, x, y, k=1., flip=False, ang=0, mask=None, a=1., low=0):      # 발 자리(x, y), low = 몸을 낮춘 정도
    if mask is None: shadow(f, x + 4, y - 3, 128 * k, .42 * a)
    h = s.shape[0]; foot = 301 if h < 320 else 330
    if low: s = cv2.warpAffine(s, np.float32([[1, 0, 0], [0, 1 - low, foot * low]]), (s.shape[1], h), flags=cv2.INTER_LINEAR)
    o, q = tf(s, KP * k, ang, flip); c = q(130, foot); blit(f, o, x - c[0], y - c[1], a, mask)
def hosep(pts, n=150):      # 점을 지나는 매끈한 곡선(카디널)
    p = [np.float32(q) for q in pts]; p = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, 24, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o = np.float32(o + [p[-2]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; t = np.linspace(0, d[-1], n); q = np.float32([np.interp(t, d, o[:, i]) for i in (0, 1)]).T
    for _ in range(12): q[1:-1] = (q[:-2] + q[2:] + 2 * q[1:-1]) / 4
    return q
EDGE = P(8.5, 1.95); FALL = [P(8.56, 1.93, -.30), P(8.56, 1.93, -1.25)]      # 계단으로 내려가는 자리: 난간이 끝난 오른쪽 트인 곳 → 아래로
STAIR = [P(8.12, 1.92), P(8.46, 1.95)]
FADE = 1 - np.clip((yy - EDGE[1] - 34) / 62, 0, 1) * (np.abs(xx - EDGE[0]) < 60)
def hose(f, pts, t, flow=0, wd=None, mask=None, cp=None, s0=0.):
    q = pts if isinstance(pts, np.ndarray) else hosep(pts); L = np.zeros((H, W, 4), np.float32); cv2.polylines(L, [np.int32((q + [4, 8]) * 8)], False, (0, 0, 0, 120), 15, cv2.LINE_8, 3); L = cv2.GaussianBlur(L, (0, 0), 3.4); K_ = tube((H, W), q, 5.9, s0, cp, t, flow); L = L * (1 - K_[..., 3:] / 255) + K_
    L *= FADE[..., None]; blit(f, L, 0, 0, 1., mask)
Fi = np.linalg.inv(np.float32([[EX[0], EY[0]], [EX[1], EY[1]]])); fl = lambda x, y: Fi @ (np.float32([x, y]) - O)      # 화면 → 바닥 좌표(m)
_r = cv2.GaussianBlur(pl('a00'), (0, 0), .6).mean(-1); RAIL = np.clip((86 - _r) / 14, 0, 1) * poly([P(7.72, .02), P(7.72, 1.75), P(7.72, 1.75, 1.25), P(7.72, .02, 1.25), P(8.3, .02, 1.25), P(8.3, .02)], .5) if 1 else 0
def railover(f, b): f[:] = f * (1 - RAIL[..., None]) + b * RAIL[..., None]      # 난간은 층계참 앞쪽에 있다 — 대원 · 호스보다 앞
def drop(p, y, lead=1.):      # 꼬리 → 바닥에 닿기까지 늘어지는 자리
    return [p, (p[0] + 26 * lead, p[1] + 9), (p[0] + 50 * lead, p[1] + 40), (p[0] + 62 * lead, (p[1] + y) / 2 + 22), (p[0] + 74 * lead, y - 4)]
NTIP = {}
def tip(s, x, y, k=1., low=0):      # 관창 끝 한가운데(그 조각의 관창 머리를 재서) — 물은 꼭 여기서 나온다
    if id(s) not in NTIP: c = s[100:165, 3:9, 3].sum(1); NTIP[id(s)] = 100 + float((c * np.arange(65)).sum() / max(c.sum(), 1))
    return at(s, 5.5, NTIP[id(s)], x, y, k=k, low=low)
_j = np.random.RandomState(3); JL = [(_j.uniform(-1, 1), _j.rand(), _j.uniform(.07, .17), _j.uniform(.5, 1), int(_j.choice((9, 10, 11, 12)))) for _ in range(95)]; JD = [(_j.uniform(-1, 1), _j.rand(), _j.uniform(.4, 1), int(_j.choice((5, 6, 7))), _j.uniform(1.0, 2.5)) for _ in range(70)]; SP = [(_j.uniform(-2.9, -.2), _j.uniform(.4, 1), _j.rand(), int(_j.choice((4, 5, 6))), _j.uniform(1., 2.6)) for _ in range(46)]
def jet(f, x, y, tx, ty, i, a=1., fat=1., mask=None):      # 물줄기(2026-12-27 새로 그림): 관창 끝에서 굵기 그대로 곧게 → 멀어지며 갈라지고 → 부딪혀 튀고 김이 오른다. 61장(되풀이) 주기
    if a <= 0: return
    D_ = math.hypot(tx - x, ty - y); nx, ny = -(ty - y) / D_, (tx - x) / D_; nx, ny = (-nx, -ny) if ny > 0 else (nx, ny); sag = D_ * .085; ph = (i % LN) / LN; w = lambda u: (3.3 + D_ * .068 * u ** 1.35) * fat; g = min(1, a * 1.02)
    pt = lambda u, o=0.: (x + (tx - x) * u + nx * (4 * sag * u * (1 - u) * .6 - o * w(u)), y + (ty - y) * u + ny * (4 * sag * u * (1 - u) * .6 - o * w(u)))
    U = np.linspace(0, 1, 40); e1, e2 = [pt(u, 1) for u in U], [pt(u, -1) for u in U]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(e1 + e2[::-1]) * 8)], 255, cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), .8).astype(np.float32) / 255
    bx0, by0, bx1, by1 = int(max(0, min(x, tx) - 190)), int(max(0, min(y, ty) - 210)), int(min(W, max(x, tx) + 190)), int(min(H, max(y, ty) + 130)); Y, X = np.mgrid[by0:by1, bx0:bx1]; uu = np.clip(((X - x) * (tx - x) + (Y - y) * (ty - y)) / D_ ** 2, 0, 1); L = np.zeros((H, W, 4), np.float32)
    body = m[by0:by1, bx0:bx1] * (.80 - .52 * uu ** .8); L[by0:by1, bx0:bx1, 3] = body * 255; L[by0:by1, bx0:bx1, :3] = np.float32([176, 214, 238]) * body[..., None]
    K_ = np.zeros((H, W), np.uint8); q8 = lambda p: (int(p[0] * 8), int(p[1] * 8))
    for o, p0, ln, br, sp in JL:      # 물살 결
        u = (p0 + ph * sp) % 1; u1 = min(1, u + ln); v = br * min(1, (1.04 - u) * 3); c = int(255 * v); [cv2.line(K_, q8(pt(u + (u1 - u) * k / 4, o * .86)), q8(pt(u + (u1 - u) * (k + 1) / 4, o * .86)), c, 2 if br > .72 else 1, cv2.LINE_AA, 3) for k in range(4)]
    u = np.linspace(0, .62, 26); [cv2.line(K_, q8(pt(a0, -.12)), q8(pt(b0, -.12)), 255 if a0 < .3 else int(255 * (1 - (a0 - .3) / .36)), 3 if a0 < .34 else 2, cv2.LINE_AA, 3) for a0, b0 in zip(u, u[1:])]      # 한가운데 굵은 물심
    for o, p0, br, sp, r_ in JD:      # 갈라져 떨어지는 물방울
        u = (p0 + ph * sp) % 1
        if u > .22: q = pt(u, o * (1.0 + .5 * u)); c = int(235 * br * min(1, (u - .22) * 4)); cv2.circle(K_, q8((q[0], q[1] + 26 * (u - .22) ** 2 * (1 + abs(o)))), int(r_ * 8), c, -1, cv2.LINE_AA, 3)
    for an, v, p0, sp, r_ in SP:      # 부딪혀 튀는 물
        u = (p0 + ph * sp) % 1; R0 = (26 + 60 * v) * (D_ / 260) ** .5; q = (tx + math.cos(an) * R0 * u, ty + math.sin(an) * R0 * u * .8 + 62 * u * u); c = int(245 * (1 - u) ** .8); cv2.circle(K_, q8(q), int(r_ * (1 - .4 * u) * 8), c, -1, cv2.LINE_AA, 3)
    K_ = cv2.GaussianBlur(K_, (0, 0), .55).astype(np.float32)[..., None] * np.float32([.93, .975, 1., 1.]); L = L * (1 - K_[..., 3:] / 255) + K_
    for k in range(9):      # 김
        u = (ph * 2 + k / 9) % 1; s_, _ = tf(PUFF[k % 5], (.16 + .62 * u) * (D_ / 260) ** .4, k * 77 + u * 40); s_ = s_.copy(); s_[..., :3] = s_[..., 3:] * np.float32([.90, .93, .97]); blit(f, s_, tx + (k * 37 % 50 - 25) - s_.shape[1] / 2, ty - 20 - 120 * u - s_.shape[0] / 2, .50 * g * math.sin(math.pi * u) ** .8, mask)
    blit(f, L, 0, 0, g, mask); gl = np.zeros((26, 26, 4), np.float32); cv2.circle(gl, (13, 13), 5, (230, 244, 255, 255), -1); blit(f, cv2.GaussianBlur(gl, (0, 0), 2.2), x - 13, y - 13, .8 * g)      # 관창 입구에서 물이 터져 나오는 자리
_c = pickle.load(open(os.environ['DRAGCACHE'], 'rb')); RW, RX, RW2, RHOLD, RREST = _c[0], np.asarray(_c[1]) / .43, _c[2], _c[3], _c[4]
RW = [pre(q) if q.max() > 260 else q for q in RW]; BGR = lambda s: s[..., [2, 1, 0, 3]]      # 저장된 걸음은 BGR(미리 곱함)
from r37_mask import wear
RW, RW2 = [BGR(wear(BGR(q))) for q in RW], [BGR(wear(BGR(q if q.max() > 260 else q))) for q in RW2]; RHOLD = [BGR(wear(BGR(q))) for q in RHOLD]; RREST = BGR(wear(BGR(RREST)))      # RIT 도 면체를 쓰고 들어간다(2026-12-27 사용자 지시)
def resc(f, s, x, y, right, k=.92): o, q = tf(BGR(s), k, 0, right); c = q(103 if not right else 213 - 103, 333 if s.shape[0] > 320 else 303); blit(f, o, x - c[0], y - c[1])
sst = lambda v, a, b: (lambda k: k * k * (3 - 2 * k))(max(0., min(1., (v - a) / (b - a))))
def _cut(s, pts, blur=.8): m = np.zeros(s.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.float32(pts) * 8)], 255, cv2.LINE_AA, 3); return s * cv2.GaussianBlur(m, (0, 0), blur)[..., None].astype(np.float32) / 255
def _place(C, s, k, ang, p, at_): o, q = tf(s, k, ang); c = q(*p); x, y = at_[0] - c[0], at_[1] - c[1]; xi, yi = int(math.floor(x)), int(math.floor(y)); o = cv2.warpAffine(o, np.float32([[1, 0, x - xi], [0, 1, y - yi]]), (o.shape[1] + 1, o.shape[0] + 1)); h, w = o.shape[:2]; C[yi:yi + h, xi:xi + w] = C[yi:yi + h, xi:xi + w] * (1 - o[..., 3:] / 255) + o
def laid():
    """쓰러진 대원(2026-12-27 사용자 요청 「발목이 끊어져있는거 같아 · 디테일 살려서 눕혀줘」): 바로 누운 자세 — 등에 멘 용기가 바닥에 닿아 윗몸이 조금 들리고, 한쪽 다리는 뻗고 한쪽 무릎은 세웠다. 다리 · 신발이 온전한 조각(BR)을 엉덩이 관절에서 나누어 눕힌다"""
    k = 2.; C = np.zeros((1720, 2100, 4), np.float32); hip = (420 + 600, 344 + 600)      # 바닥 = 460
    back = _cut(BR, [(104, 158), (176, 156), (232, 210), (240, 305), (178, 305), (170, 236), (118, 190)]); front = _cut(BR, [(150, 140), (96, 140), (30, 180), (0, 270), (0, 304), (92, 304), (100, 240), (112, 214), (150, 186)])
    _place(C, back, k, 121, (128, 164), (hip[0] + 6, hip[1] + 16)); _place(C, front, k, 47, (122, 168), (hip[0] + 8, hip[1] - 4))
    top = _cut(BRB, [(0, 0), (265, 0), (265, 104), (177, 112), (172, 132), (179, 146), (150, 160), (118, 165), (104, 160), (96, 141), (78, 141), (87, 126), (91, 108), (93, 90), (70, 84), (0, 86)]); _place(C, top, k, 106, (140, 156), (hip[0], hip[1] + 2))
    return C[600:1120, 600:1500]
LYS = laid(); LYH = (560, 474)      # 등 밑 바닥
def lying(f, x, y, ang=90, a=1.):      # (x, y) = 등이 닿은 바닥 가운데, ang 90 = 누움(머리 오른쪽)
    if ang > 60: shadow(f, x - 26, y - 1, 236, .5 * a); shadow(f, x + 20, y - 3, 110, .5 * a)
    w = sst(ang, 62, 86)
    if w < 1: o, q = tf(BRB, KP, min(ang, 84)); c = q(190 - 18 * (ang < 80), 170); blit(f, o, x - c[0], y - c[1], a * min(1, 2 * (1 - w)))
    if w > 0: o, q = tf(LYS, KP / 2, ang - 90); c = q(*LYH); blit(f, o, x - c[0], y - c[1], a * min(1, 2 * w))
def strap(f, a, b, sag=6): p = np.float32([(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u)) for u in np.linspace(0, 1, 14)]); L = np.zeros((H, W, 4), np.float32); cv2.polylines(L, [np.int32(p * 8)], False, (232, 104, 40, 255), 5, cv2.LINE_AA, 3); blit(f, L, 0, 0)
# ── 자리 ──
N1, H1 = P(5.55, 2.25), P(6.5, 2.35)      # 문 옆(측면) 대기: 관창 · 보조
HD = P(5.25, .28)                         # 손잡이 쪽 — 문을 여는 사람
OUTH = [P(7.2, 1.2), P(7.6, .5), P(7.9, -.1), (P(8.2, -.5)[0] + 60, P(8.2, -.5)[1] + 40)]
TIP = lambda x, y, k=1.: (x - 122 * KP * k, y - 172 * KP * k)      # 관창 끝
TAIL = lambda x, y, k=1.: (x + 116 * KP * k, y - 136 * KP * k)      # 호스 꼬리
CPD = 128      # 결합구 자리 = 보조 뒤로 이만큼(수관에 붙어 함께 움직인다)
CYC = 22; STEP = 9.4      # 걸음 한 바퀴 장 수 · 장마다 나아가는 px
walk = lambda d: EN[int(d / STEP) % 24]
IN1, IN2 = P(3.35, 1.15), P(4.15, .75)      # 방 안
def even(q, n=150): q = np.float32(q); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.linspace(0, d[-1], n); return np.float32([np.interp(t, d, q[:, i]) for i in (0, 1)]).T
def tofloor(p, y, x=None):      # 꼬리에서 바닥을 지나 난간 뒤로 돌아 계단으로. (x, y) = 발 자리. 계단 옆에서 쓰는 길과 멀리서 쓰는 길을 서서히 섞는다(한 장 만에 툭 옮겨 가던 것 — 2026-12-27)
    u, v = fl(p[0] - 70 if x is None else x, y); w_ = sst(u + 1.0, 7.55, 8.15); q = STAIR[1]; near = [p, (p[0] + 24, p[1] + 9), (max(p[0] + 34, q[0] - 6) if q[0] > p[0] else (p[0] + 30), p[1] * .5 + q[1] * .5), q] + FALL
    if w_ >= 1: return hosep(near)
    e = P(min(u + 1.0, 7.8), min(v, 2.45) - .05); w_ = max(w_, 1 - sst(e[0] - p[0], 26, 70) if u + 1.0 > 7.2 else 0); g = P(7.95, 1.93); w = max(e[0] - p[0], 30); m = P((min(u + 1.0, 7.8) + 7.95) / 2, (min(v, 2.45) + 1.93) / 2 - .1); far = hosep([p, (p[0] + w * .42, p[1] + 14), (p[0] + w * .74, p[1] * .45 + e[1] * .55), e] + ([m] if 7.95 - u - 1.0 > .9 else []) + [g] + STAIR[1:] + FALL)
    return far if w_ <= 0 else far * (1 - w_) + hosep(near) * w_
def crewpath(sn, n, sh, h, ln=0, lh=0, kn=1., kh=1.):      # 관창수의 호스 → 보조의 손
    a, g, b = tail(sn, *n, low=ln, k=kn), hand(sh, *h, low=lh, k=kh), tail(sh, *h, low=lh, k=kh); dx = g[0] - a[0]; w_ = sst(dx, 6, 46)
    A = hosep([a, (a[0] + dx * .5, max(a[1], g[1]) + min(26, max(dx, 0) * .16)), g]); B = hosep([a, (a[0] * .67 + g[0] * .33 + 4, a[1] * .67 + g[1] * .33 + 1), (a[0] * .33 + g[0] * .67 + 8, a[1] * .33 + g[1] * .67 + 2), (g[0] + 12, g[1] + 2)]); return A * w_ + B * (1 - w_), b
def hosecrew(f, sn, n, sh, h, t, flow, ln=0, lh=0):      # 관창수의 호스 → 보조의 손 → 바닥 → 계단 (한 줄)
    q, b = crewpath(sn, n, sh, h, ln, lh); hose(f, tofloor(b, h[1], h[0]), t, flow, cp=CPD); hose(f, q, t, flow)
def mx(a, b, w):      # 두 자세를 서서히 잇는다(발 자리를 맞춰 섞음). 호스가 닿는 자리도 함께 옮긴다
    if w <= .01: return a
    if w >= .99: return b
    fa, fb = [301 if q.shape[0] < 320 else 330 for q in (a, b)]; A, B = (a, b) if fa >= fb else (b, a); u = w if fa >= fb else 1 - w; d = abs(fa - fb); q = np.zeros(A.shape, np.float32); hh = min(A.shape[0] - d, B.shape[0]); ww = min(A.shape[1], B.shape[1]); q[d:d + hh, :ww] = B[:hh, :ww]; wa, wb = min(1, 2 * (1 - u)), min(1, 2 * u); o = (A * wa + q * wb * (1 - A[..., 3:] / 255 * wa)) if u < .5 else (q * wb + A * wa * (1 - q[..., 3:] / 255 * wb)); ha, hb = HP.get(id(A)), HP.get(id(B)); hb = hb and (hb[0] + d, hb[1] + d); HP[id(o)] = (ha[0] * (1 - u) + hb[0] * u, ha[1] * (1 - u) + hb[1] * u) if ha and hb else (ha or hb); return o
def wk(A_, v): i = math.floor(v); return mx(A_[i % 24], A_[(i + 1) % 24], sst(v - i, .3, .7))      # 걸음 사이도 잇는다
GHOST = .40
KS, ZS = .30, .62      # 산소가 모자란 방(백드래프트 앞 상태 — 현장지휘론 p.166 · 한국안전학회지 30(6) 2015): 불꽃은 사그라들고 뜨거운 가연성 가스가 낮게까지 찬다
def breath(t): return .62 + .55 * math.sin(2 * math.pi * t / (LN / FPS))      # 틈으로 연기가 들락날락(숨 쉬듯)
def starved(f, i, lt, k=KS, zs=ZS, amt=1.): roomfire(f, i, k); smoke(f, ROOM, ZR, zs, .95, lt, LN / FPS, warm=.8); leak(f, lt, LN / FPS, max(.12, breath(lt)) * amt)
XR = lambda d: Mi[0, 0] * (xx - (O + EY * d)[0]) + Mi[0, 1] * (yy - (O + EY * d)[1])      # 그 깊이로 볼 때의 가로 자리(m)
XM = XR(1.45); from PIL import ImageDraw, ImageFont
_ft = ImageFont.truetype(R + '../../.claude/skills/bookforge/assets/fonts/Pretendard-Bold.ttf', 31)
def note(f, x, y, txt, col, a, dx=0):      # 장면 속 이름표 + 흐르는 쪽 화살표(dx = -1 왼쪽, 1 오른쪽)
    if a <= 0: return
    w = int(_ft.getlength(txt)) + 34 + (62 if dx else 0); im = Image.new('RGBA', (w, 54)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, 53), 8, fill=(8, 13, 28, 232)); tx = 17 + (62 if dx < 0 else 0); d.text((tx, 27), txt, font=_ft, fill=(255, 255, 255, 255), anchor='lm')
    if dx: x0, x1 = (62, 16) if dx < 0 else (w - 62, w - 16); d.line((x0, 27, x1, 27), fill=col + (255,), width=6); d.polygon([(x1 + dx * 4, 27), (x1 - dx * 16, 14), (x1 - dx * 16, 40)], fill=col + (255,))
    blit(f, pre(np.asarray(im)), x - w / 2, y - 27, a)
def coldair(f, t, xf, a, mixv=0):      # 찬 공기 층: 문에서 들어와 바닥을 타고 xf 까지 나아간다(중력흐름). 앞머리가 도톰하고 위쪽 경계는 연기와 섞인다
    n = noise(t * 1.6, 1.0); hgt = .62 + .10 * np.sin(XM * 3.1 + t * 5) + (n - .5) * (.5 + .9 * mixv); d = np.clip((XM - xf) / .75, 0, 1); d = 1 - (1 - d) ** 2.4; head = np.exp(-((XM - xf - .75) / .5) ** 2) * .16; h_ = (hgt + head) * np.sqrt(d); m = np.clip(d * 4, 0, 1) * np.clip((h_ - ZR) / .30, 0, 1) * np.clip((ZR + .25) / .12, 0, 1) * np.maximum(ROOM, DOORP) * a * (.46 + .30 * n) * (1 - .45 * mixv); f[:] = f * (1 - m[..., None]) + np.float32([150, 205, 246]) * m[..., None]; return h_
def frame(id_, t):
    """그 토막의 t 초 화면"""
    L = LN / FPS; i = int(round(t * FPS)) + (-int(DUR[id_] * FPS) % LN if id_[0] == 'c' else 0); lt = i % LN / FPS      # 토막의 끝이 되풀이 영상의 첫 장과 같은 불꽃 · 연기 박자가 되게(이어질 때 불꽃이 툭 바뀌던 것)
    if id_ in ('l0', 'c1', 'l1'):
        f = door(0); starved(f, i, lt); base = f.copy()
        if id_ != 'l0':
            T = 2.6; q = [(N1, 0), (H1, .45)]; pos = []
            for (gx, gy), dl in q:
                sx, sy = P(8.75, 2.5); u = 1 if id_ == 'l1' else 1 - (1 - lin(t, .1 + dl, T + dl)) ** 1.6; pos.append((sx + (gx - sx) * u, sy + (gy - sy) * u, u))
            n, h = pos; fl = 1 if id_ == 'l1' else ramp(t, 3.2, 3.6); vis = lambda u: float(np.clip(u * 9, 0, 1))
            D = []
            for (x, y, u), dl, A_, B_ in ((h, .45, ENG, BRG), (n, 0, EN, BR)): s = B_ if id_ == 'l1' else mx(wk(A_, -(1 - u) * 500 / STEP), B_, sst(t, T + dl - .12, T + dl + .08)); lw = 0 if id_ == 'c1' and u < 1 else .10 * (1 if id_ == 'l1' else ramp(t, T + dl, T + dl + .5)); D.append((s, x, y, lw, vis(u)))
            (sh, hx, hy, lh, vh), (sn, nx, ny, ln_, vn) = D
            if h[2] > .1: hosecrew(f, sn, (nx, ny), sh, (hx, hy), lt, fl, ln_, lh)
            elif n[2] > .02: hose(f, tofloor(tail(sn, nx, ny, low=ln_), ny, nx), lt, fl)
            for s, x, y, lw, v in sorted(D, key=lambda q: q[2]): crew(f, s, x, y, low=lw, a=v)      # 화면 아래쪽에 선(가까운) 사람을 나중에 — 보조의 다리가 관창수 다리 앞(2026-12-27 사용자 지적)
            railover(f, base)
        return f
    if id_ in ('c2', 'l2'):
        en = id_ == 'l2'; g = lambda *k: float(np.interp(t, k[::2], k[1::2])); ang = 65 if en else g(1.15, 0, 1.55, 15, 3.0, 15, 3.35, 0, 4.3, 0, 4.65, 15, 6.1, 15, 6.4, 0, 7.4, 0, 8.0, 65); k = .16 if en else g(0, KS, 1.3, KS, 1.75, .46, 3.0, .28, 4.75, .36, 6.1, .22, 8.8, .24, 10.4, .16); cool = 0 if not en and t < 9.2 else 1 if en else ramp(t, 9.2, 10.6)
        f = door(ang, 0, cool * .75); roomfire(f, i, k); smoke(f, ROOM, ZR, 1.7 if en else g(0, ZS, 1.4, ZS, 3, .85, 4.6, .9, 6.1, 1.2, 9, 1.4, 10.6, 1.7), .55 if en else g(0, .95, 4, .9, 6, .82, 10.6, .55), lt, L, col=(58, 55, 60) if cool > .5 else (30, 27, 30), warm=.6 * (1 - cool)); leak(f, lt, L, .5 if en else max(.12, breath(lt)) * (1 - .4 * ramp(t, 3, 7)) + (.9 if 10 < ang < 30 else 0) - .3 * cool)
        base = f.copy()
        if 8 < ang < 30: u = (ang - 8) / 7; x, y = P(4.62, .75, 1.95); fire(f, FV, i * 1.4, x + 26, y + 30, .34 * u * (.8 + .2 * math.sin(i)), .9, None, 62)      # 위 틈으로 불꽃이 핥고 나온다
        if en: n, h, un, uh = IN1, IN2, 1, 1
        else:
            un, uh = ramp(t, 8.1, 9.9), ramp(t, 8.7, 10.5); way = lambda A, B, u: (lambda M_: (A[0] + (M_[0] - A[0]) * u * 2, A[1] + (M_[1] - A[1]) * u * 2) if u < .5 else (M_[0] + (B[0] - M_[0]) * (u * 2 - 1), M_[1] + (B[1] - M_[1]) * (u * 2 - 1)))(P(4.95, 1.15))
            n = way(N1, IN1, un); ho = ramp(t, .1, 1.0); h0 = (H1[0] + (HD[0] - H1[0]) * ho, H1[1] + (HD[1] - H1[1]) * ho); h = way(h0, IN2, uh)
        j1 = 1 if (en or 1.75 < t < 2.85 or 4.85 < t < 5.95 or t > 9.9) else 0; big = lambda u: 1 - .07 * sst(u, .34, .66); FARJ = np.maximum(INSIDE, (xx > P(4.66, .95, .02)[0]).astype(np.float32)); ins = lambda u: FARJ if u > .52 else None      # 문을 지나는 동안 안쪽 문틀은 몸 뒤에 있다
        fr = lambda u, A_, B_: B_ if not 0 < u < 1 else mx(B_, wk(A_, u * 260 / STEP), min(sst(u, 0, .02), sst(1 - u, 0, .012)))
        got = en or uh > .12      # 문을 연 사람이 따라 들어가며 호스를 다시 잡는다
        D = [(n, un, fr(un, EN, BR)), (h, uh, mx(BRB, wk(ENB, ramp(t, .1, 1.0) * 300 / STEP), min(sst(t, .08, .24), 1 - sst(t, .84, 1.0))) if not en and t < 1.1 else fr(uh, ENG if got else ENB, BRG if got else BRB))]
        kn, kh = big(un), big(uh); a_, sill = tail(D[0][2], *n, k=kn, low=.10), P(4.66, .95, .02); out = [sill, P(5.2, 1.0), P(6.1, 1.25), P(7.1, 1.75), P(7.95, 1.93)] + STAIR[1:] + FALL
        # 호스: 문을 여는 동안은 관창수에게서 곧장 바닥으로, 뒤따라 들어가며 보조가 다시 잡으면 그 손을 거쳐 — 길이 바뀔 때마다 서서히 옮긴다
        def cut2(q, cp=None):      # 문턱 앞은 방 안(벽에 가림), 뒤는 층계참
            j = next((i_ for i_ in range(len(q)) if q[i_][0] >= sill[0] - 2), len(q)); s_ = float(np.hypot(*np.diff(q[:max(1, j)], axis=0).T).sum()); (hose(f, q[:j + 1], lt, 1, mask=(1 - INSIDE) * GHOST, cp=cp), hose(f, q[:j + 1], lt, 1, mask=INSIDE, cp=cp)) if j > 2 else None; hose(f, q[max(0, j - 1):], lt, 1, cp=cp, s0=s_) if j < len(q) - 2 else None
        wi, wg = 1 if en else sst(sill[0] - a_[0], -30, 30), 1 if en else max(sst(uh, .06, .30), 1 - sst(t, 0, .35)); inn = even(np.r_[hosep([a_, (a_[0] + 30, a_[1] + 30), (sill[0] - 6, sill[1] - 22), sill]), hosep(out)]) if wi > 0 else 0; dirn = (even(tofloor(a_, n[1], n[0])) if wi < 1 else 0) * (1 - wi) + inn * wi
        if wg > 0:
            q1, b_ = crewpath(D[0][2], n, D[1][2], h, .10, .10, kn, kh); wh = 1 if en else sst(sill[0] - b_[0], -30, 30); r1 = even(tofloor(b_, h[1], h[0])) if wh < 1 else 0; r2 = even(np.r_[hosep([b_, (b_[0] + 24, b_[1] + 14), (sill[0] - 8, sill[1] - 34), sill]), hosep(out)]) if wh > 0 else 0; r_ = r1 * (1 - wh) + r2 * wh
            if wg >= 1: cut2(r_, CPD); cut2(q1) if un > .52 else hose(f, q1, lt, 1)
            else: cut2(dirn * (1 - wg) + even(np.r_[q1, r_]) * wg, CPD + 66)
        else: cut2(dirn, CPD + 66)
        for (x, y), u, s in sorted(D, key=lambda q: q[0][1]):
            if u > .52: crew(f, s, x, y, k=big(u), low=.10, mask=1 - FARJ, a=GHOST)      # 벽에 가린 몸 · 수관은 비쳐 보이게(단면 그림 — 2인 1조가 끊겨 보이지 않게)
            crew(f, s, x, y, k=big(u), low=.10, mask=ins(u))
        if j1:
            x, y = tip(D[0][2], *n, k=kn, low=.10)
            if en or un > .9: tx, ty = P(1.55, 1.75, .45); jet(f, x, y, tx, ty, i, .95, 1.0, ROOM)
            else: tx, ty = P(3.0, 1.0, 1.75); jet(f, x, y, tx, ty, i, .95, .8, np.maximum(LEFT, np.maximum(DOORP, HALL * (xx > J['d0'][0]))))
        railover(f, base); return f
    # ── 건너뛰면 ──
    N3, H3 = P(5.55, 1.05), P(6.5, 1.2); LYP = P(6.55, .95); HB = P(7.15, 1.75); TB = 5.6; TI = 4.55; tt = t if id_ == 'c3' else 99
    # 1.0 활짝 연다 → 1.3~3.5 찬 공기가 바닥을 타고 맞은편 벽까지 → 3.4~4.5 섞인다 → TI 안쪽 불씨에 붙는다 → TB 문 밖으로 터진다
    hot = ramp(tt, TI + .55, TB + .15); al = ramp(tt, TI + .5, TB + .5); fr_ = 1.3 + 3.6 * lin(tt, TI + .1, TB) ** 1.6; f = door(95 * ramp(tt, 1.0, 1.32), hot)
    roomfire(f, i, KS + .16 * ramp(tt, 1.6, 3.6) + 1.0 * ramp(tt, TI, TB), al)
    air = ramp(tt, 1.25, 1.6) * (1 - ramp(tt, TI + .25, TI + .8)); mixv = ramp(tt, 3.3, 4.5); xf = 4.75 - 4.7 * lin(tt, 1.3, 3.5) ** .9; lift = 0
    if air > 0: lift = np.clip((XM - xf) / .5, 0, 1) * .34 * air * (1 - mixv * .6)
    smoke(f, ROOM, ZR, float(np.interp(tt, [0, TI, TB, 99], [ZS, ZS, 1.75, 1.75])) + lift, .95 - .2 * al, lt, L, warm=.8 + .3 * al)
    if tt < 1.15: leak(f, lt, L, max(.12, breath(lt)))
    if air > 0:
        coldair(f, tt, xf, air, mixv)
        for j in range(20):      # 바닥으로 빨려 드는 새 공기(계단 쪽 → 문 → 방 안)
            u = (tt * 1.05 + j / 20) % 1; x0 = 7.5 - 6.6 * u
            if x0 < xf + .3: continue
            a_ = math.sin(math.pi * u) * air; y0, z0 = .45 + (j * .61 % 1) * 1.6, .06 + (j * .37 % 1) * (.75 if x0 > 4.6 else .5); y_ = lambda x: 1.2 + (y0 - 1.2) * min(1, abs(x - 4.6) / 1.6 + .25); p, q = P(x0, y_(x0), z0), P(x0 + .46, y_(x0 + .46), z0); Ls = np.zeros((H, W, 4), np.float32); cv2.line(Ls, tuple(int(v * 8) for v in p), tuple(int(v * 8) for v in q), (206, 236, 255, 255), 4, cv2.LINE_AA, 3); blit(f, cv2.GaussianBlur(Ls, (0, 0), 1.3), 0, 0, .75 * a_, np.maximum(HALL * (xx > J['d0'][0]), INSIDE))
    if 1.15 < tt < TB + .15:      # 위로는 뜨거운 연기가 밀려 나온다
        k_ = ramp(tt, 1.15, 1.9)
        for j in range(15): u = (tt * .62 + j / 15) % 1; x, y = P(4.55 + 2.0 * u, .6 + (j * .37 % 1) * 1.2, 1.85 + .55 * u); s_, _ = tf(PUFF[j % 5], (.26 + .62 * u), j * 70 + u * 60); blit(f, s_, x - s_.shape[1] / 2, y - s_.shape[0] / 2 - 14, .80 * k_ * math.sin(math.pi * min(1, u * 1.05)) ** .8)
        smoke(f, HALL, ZH, 2.55 - .35 * ramp(tt, 1.6, TB), .75 * k_, lt, L, col=(40, 36, 40))
    if TI <= tt < TB + .3:      # 불씨에 붙은 불이 섞인 층을 따라 문 쪽으로 번진다
        x, y = P(1.3, 1.75, .5); v = tt - TI; glow(f, x, y, 200 + 620 * v, (255, 170, 70), min(1.1, .35 + 1.0 * v)); mk = ROOM * np.clip((fr_ + .15 - XM) / .5, 0, 1)
        for j in range(9): q_ = .25 + j * .52; w_ = ramp(fr_, q_ - .25, q_ + .55); (lambda c: fire(f, (WB, RB)[j % 2], i * 1.2 + j * 11, c[0], c[1], (.42 + .55 * w_), w_, np.maximum(ROOM, 0), flip=j % 3 == 1))(P(q_, 1.2 + (j * .47 % 1) * 1.1, .25 + (j * .31 % 1) * .5)) if w_ > 0 else None
    if id_ == 'c3':
        note(f, *P(2.3, .1, .32), '찬 공기', (120, 200, 246), ramp(tt, 1.9, 2.3) * (1 - ramp(tt, 3.5, 3.8)), -1); note(f, P(5.75, .4, 2.62)[0], P(5.75, .4, 2.62)[1], '뜨거운 가스', (255, 150, 90), ramp(tt, 1.9, 2.3) * (1 - ramp(tt, TI, TI + .3)), 1)
        note(f, *P(2.3, .1, .28), '섞이는 층 = 불붙기 좋은 상태', (255, 190, 90), ramp(tt, 3.6, 3.95) * (1 - ramp(tt, TI + .1, TI + .4)))
    if id_ in ('c4', 'l4', 'l3') or tt > TB: sm = ramp(tt, TB + .1, TB + 1.6); smoke(f, HALL, ZH, 2.6 - 1.05 * sm, .9 * sm, lt, L, col=(34, 30, 33)); x, y = P(4.7, 1.2, 1.35); fire(f, FV, i, x + 58, y + 84, 1.05 * al, .95 * al * (1 if tt > TB + 1.1 else 0) + 0, None, 34)
    base = f.copy(); kb = lin(tt, TB, TB + .55); kb = 1 - (1 - kb) ** 2
    if id_ in ('l3', 'c3'):
        nx, ny = N3[0] + (LYP[0] - N3[0]) * kb, N3[1] + (LYP[1] - N3[1]) * kb - 70 * math.sin(math.pi * kb); hx, hy = H3[0] + (HB[0] - H3[0]) * kb, H3[1] + (HB[1] - H3[1]) * kb - 34 * math.sin(math.pi * kb)
        ap = 1 - (1 - lin(tt, 1.5, 3.4)) ** 1.5 if tt < TB else 1; A0, A1 = P(6.3, 1.15), P(7.42, 1.42); n3, h3 = [(p_[0] + (q_[0] - p_[0]) * ap, p_[1] + (q_[1] - p_[1]) * ap) for p_, q_ in ((A0, N3), (A1, H3))]; ws = min(sst(tt, 1.5, 1.7), 1 - sst(tt, 3.2, 3.42)); s1, s2 = mx(BR, wk(EN, -(1 - ap) * 200 / STEP), ws), mx(BRG, wk(ENG, -(1 - ap) * 200 / STEP + 5), ws)
        if kb == 0: hosecrew(f, s1, n3, s2, h3, lt, 1)
        else: hose(f, tofloor(tail(BR, hx, hy, low=.12 * kb, ang=14 * math.sin(math.pi * kb)), hy, hx), lt, 1, cp=CPD)
        if kb == 0: crew(f, s1, *n3); hx, hy = h3
        crew(f, s2 if kb == 0 else BR, hx, hy, ang=14 * math.sin(math.pi * kb), low=.0 if kb == 0 else .12 * kb)
        if kb == 0: pass
        elif kb < 1: lying(f, nx, ny - 40 * (1 - kb), 12 + 78 * kb)
        else: lying(f, *LYP)
    else:      # RIT: 달려와 어깨끈을 잡고 계단 쪽으로 끌어낸다. 보조는 물로 막는다
        t4 = t if id_ == 'c4' else 99; Rin = lin(t4, 1.0, 3.3); Rin = 1 - (1 - Rin) ** 1.5; dr = lin(t4, 4.4, 8.6); dr = dr * dr * (3 - 2 * dr) * .4 + dr * .6; END = P(8.0, 2.35); S0 = P(9.0, 2.5)
        lx, ly = LYP[0] + (END[0] - LYP[0] - 150) * dr, LYP[1] + (END[1] - LYP[1] + 30) * dr; ga, gb = (lx + 206, ly + 10), (lx + 232, ly - 32)
        hose(f, tofloor(tail(BR, *HB, low=.10), HB[1], HB[0]), lt, 1, cp=CPD)
        x, y = tip(BR, *HB, low=.10); tx, ty = P(4.9, 1.2, 1.35); on = ramp(t4, 1.6, 1.9)
        def B():
            for (gx, gy), dl, W_ in ((gb, .35, RW2), (ga, 0, RW)):
                u = 1 if t4 > 90 else 1 - (1 - lin(t4, 1.0 + dl, 3.3 + dl)) ** 1.5
                if t4 < 1.0 + dl: continue
                px, py = S0[0] + (gx - S0[0]) * u, S0[1] + (gy - S0[1]) * u
                if u < 1: resc(f, W_[10 + int(t4 * FPS * 1.5) % 76], px, py, False)
                elif t4 < 4.4: resc(f, RHOLD[2 if t4 > 3.8 else 1], px, py, False)
                elif t4 < 8.6: dd = (LYP[0] - lx) * -1 / .92; jx = int(np.searchsorted(RX, dd)) % len(W_); strap(f, (lx + 58, ly - 40), (px + 16, py - 128)); resc(f, W_[max(8, min(jx, len(W_) - 1))], px, py, True)
                else: strap(f, (lx + 58, ly - 40), (px + 16, py - 128)); resc(f, RREST, px, py, True)
        A = lambda: (crew(f, BR, *HB, low=.10), jet(f, x, y, tx, ty, i, .95 * on, 1.25) if on > 0 else None)
        A() if HB[1] < ly else None; lying(f, lx, ly); B(); A() if HB[1] >= ly else None
    railover(f, base)
    if TB - .05 <= tt < TB + 1.5:      # 터진다: 불덩이가 문으로 쏟아져 나온다
        u = tt - TB; ox, oy = P(4.65, 1.2, 1.0); glow(f, ox + 120, oy, 760, (255, 176, 80), max(0, 1.15 * math.exp(-u * 2.6)))
        for j in range(9):
            v = max(0, u - (j % 3) * .05); sp = 1 - math.exp(-v * 4.2); an = (-34, -12, 10, 26, -50, 0, 40, -22, 18)[j]; r = (330, 420, 380, 260, 250, 520, 200, 470, 330)[j] * sp; x, y = ox + r * math.cos(math.radians(an)), oy + r * .8 * math.sin(math.radians(an)) - 40 * v; fire(f, (WB, RB)[j % 2], i * 1.5 + j * 9, x, y + 130 * sp, .25 + 1.05 * sp, max(0, 1 - max(0, v - .45) / .75), None, an * .6 + 20, 1.1, j % 2 == 1)
        for j in range(7): v = max(0, u - .25); s, _ = tf(PUFF[j % 5], .5 + 1.9 * (1 - math.exp(-v * 2)), j * 51 + v * 40); s = s * np.float32([1.12, .86, .74, 1]); blit(f, s, ox + 60 + j * 78 - s.shape[1] / 2, oy - 150 - 60 * v - (j % 3) * 34 - s.shape[0] / 2, .8 * min(1, v * 3) * max(0, 1 - v / 1.3))
        for j in range(60):      # 불티
            a = rng_a[j]; r = rng_r[j] * (1 - math.exp(-u * 3)); x, y = ox + r * math.cos(a), oy + r * math.sin(a) + 190 * u * u; b = max(0, 1 - u / 1.3)
            if b > 0 and 0 < x < W - 4 and 0 < y < H - 4: glow(f, x, y, 9, (255, 190, 90), 1.6 * b)
        if -.02 <= u < .16: f[:] = f + (np.float32([255, 236, 200]) - f) * (.82 * (1 - u / .16))
        k = 13 * math.exp(-max(0, u) * 4); f = cv2.warpAffine(f, np.float32([[1, 0, k * math.sin(i * 2.4)], [0, 1, k * math.cos(i * 3.1)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return f
rng_a = rng.uniform(-1.1, .5, 60); rng_r = rng.uniform(180, 720, 60)
DUR = dict(c1=3.9, c2=10.8, c3=8.6, c4=9.2)
if TS:
    for t in TS: cv2.imwrite('%s/%s_%05.2f.jpg' % (os.environ['TO'], ID, t), frame(ID, t).clip(0, 255).astype(np.uint8)[..., ::-1])
    sys.exit()
n = LN if ID[0] == 'l' else int(DUR[ID] * FPS); o = os.environ.get('OUTD', R) + '/firstin-v-door4-' + ID
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3400k', '-bufsize', '6800k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    q = frame(ID, i / FPS).clip(0, 255).astype(np.uint8); p.stdin.write(q.tobytes())
    if i == 0: Image.fromarray(q).save(o + '.jpg', quality=88)
p.stdin.close(); p.wait(); print(ID, n, os.path.getsize(o + '.mp4') // 1024, 'KB')
