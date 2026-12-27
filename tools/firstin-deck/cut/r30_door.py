"""문 개방 장면 영상(2026-12-26 사용자 요청 "도어엔트리 절차 … 하지 않을때 폭발로 화세가 강해지고, 대원부상 … RIT 를 활용"): 입체로 지은 현관문 단면(town/door3d.py) 위에 불 · 연기 · 대원을 얹어 토막 영상으로 묶는다.
  DOR=<door3d.py 결과 폴더> DRAGCACHE=<걸음 저장 파일> python3 r30_door.py <l0|c1|l1|c2|l2|c3|l3|c4|l4> [초 …]   → firstin-v-door2-<토막>.mp4 + .jpg(첫 화면). 초를 주면 그 때만 시험 그림(TO=폴더)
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
# 호스 잇기(2026-12-27 사용자 지적 "대원이 들고있는 소방호스가 불완전해"): 조각마다 호스가 끝나는 점을 재어 거기서 이어 그린다. 관창은 관창수만, 보조는 같은 호스를 잡는다
CUTX = 206; HP = {}
def dark(s):      # 팔과 가슴 사이에 남은 바탕 조각(흰 · 하늘색)을 그늘로
    q = s[112:140, 84:104]; m = (q[..., 3] > 40) & (q[..., :3].min(-1) > 130); q[cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = (30, 29, 34, 255); return s
def cy(s, x0, x1, y0, y1): a = s[y0:y1, x0:x1, 3]; w = a.sum(); return y0 + float((a * np.arange(y1 - y0)[:, None]).sum() / max(w, 1))
def cutend(s): t, n = cy(s, CUTX - 3, CUTX + 3, 128, 200), cy(s, 14, 26, 100, 165); m = np.ones(s.shape[:2], np.float32); m[120:200, CUTX:] = np.clip(1 - np.arange(265 - CUTX) / 5., 0, 1); s = s * m[..., None]; HP[id(s)] = (t, n); return s
def grab(s, bare=False):      # 관창을 없앤 보조. bare = 호스도 놓은 모습
    t, n = HP[id(s)]; s = s.copy(); s[int(n) - 26:int(n) + 26, :40] = 0; s[int(n) - 26:int(n) + 26, 40:43] *= .5; b = s[..., :3].clip(0, 255).astype(np.uint8)
    if bare: m = np.zeros(s.shape[:2], np.uint8); m[int(t) - 22:int(t) + 9, 158:192] = ((b.min(-1) > 118) & (b.max(-1).astype(int) - b.min(-1) < 62))[int(t) - 22:int(t) + 9, 158:192]; m = cv2.dilate(m, np.ones((5, 5), np.uint8)); s[..., :3] = np.where(m[..., None] > 0, cv2.inpaint(b, m, 5, cv2.INPAINT_TELEA), s[..., :3]); s[int(t) - 26:int(t) + 26, 186:] *= (s[int(t) - 26:int(t) + 26, 186:, :3].min(-1) < 105)[..., None]
    else:      # 두 손 사이 = 관창 대신 호스
        L = np.zeros(s.shape, np.float32)
        for c, w in ((np.float32([96, 86, 88, 255]), 12), (np.float32([206, 192, 186, 255]), 9), (np.float32([236, 226, 220, 255]), 4)): cv2.line(L, (66 * 8, int((n + 2 - (w == 4) * 2) * 8)), (88 * 8, int((n + 7 - (w == 4) * 2) * 8)), c.tolist(), w, cv2.LINE_AA, 3)
        s = s * (1 - L[..., 3:] / 255) + L
    HP[id(s)] = (t, n); return s
EN = [cutend(dark(q.copy())) for q in EN]; BR = cutend(dark(BR.copy())); ENG, BRG = [grab(q) for q in EN], grab(BR); ENB, BRB = [grab(q, True) for q in EN], grab(BR, True); HP = {k: v for k, v in HP.items()}
def at(s, px, py, x, y, k=1., low=0, ang=0): foot = 301 if s.shape[0] < 320 else 330; dx, dy = (px - 130) * KP * k, (py - foot) * (1 - low) * KP * k; a = math.radians(ang); return (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a))
def tail(s, *q, **k): return at(s, CUTX - 4, HP[id(s)][0] - .5, *q, **k)
def hand(s, *q, **k): return at(s, 46, HP[id(s)][1] + 1, *q, **k)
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
def hose(f, pts, t, flow=0, wd=9, mask=None):
    q = pts if isinstance(pts, np.ndarray) else hosep(pts); L = np.zeros((H, W, 4), np.float32); c = lambda v: np.int32(np.float32(v) * 8); line = lambda p, col, w: cv2.polylines(L, [c(p)], False, col, w, cv2.LINE_AA, 3)
    line(q + [3, 6], (0, 0, 0, 105), wd + 5); L = cv2.GaussianBlur(L, (0, 0), 3); line(q, (104, 92, 92, 255), wd + 2); line(q, (184, 168, 162, 255), wd); line(q - [.6, wd * .12], (212, 199, 192, 255), wd - 3); line(q - [1, wd * .24], (238, 230, 224, 255), max(2, wd // 3))
    if flow > 0:      # 물이 지나가는 빛(끊긴 토막이 아니라 옅은 물결)
        s = np.linspace(0, 1, len(q)) * np.hypot(*np.diff(q, axis=0).T).sum() / 74; G = np.zeros((H, W), np.float32)
        for j in range(len(q) - 1):
            v = max(0, math.cos(2 * math.pi * (s[j] + t / (LN / FPS) * 3))) ** 5
            if v > .04: cv2.line(G, tuple(int(k) for k in c(q[j])), tuple(int(k) for k in c(q[j + 1])), v, wd - 3, cv2.LINE_AA, 3)
        G = np.minimum(cv2.GaussianBlur(G, (0, 0), 1.2), 1)[..., None] * .62 * min(1, flow); L[..., :3] = L[..., :3] * (1 - G) + np.float32([120, 206, 240]) * G * L[..., 3:] / 255
    L *= FADE[..., None]; blit(f, L, 0, 0, 1., mask)
Fi = np.linalg.inv(np.float32([[EX[0], EY[0]], [EX[1], EY[1]]])); fl = lambda x, y: Fi @ (np.float32([x, y]) - O)      # 화면 → 바닥 좌표(m)
_r = cv2.GaussianBlur(pl('a00'), (0, 0), .6).mean(-1); RAIL = np.clip((86 - _r) / 14, 0, 1) * poly([P(7.72, .02), P(7.72, 1.75), P(7.72, 1.75, 1.25), P(7.72, .02, 1.25), P(8.3, .02, 1.25), P(8.3, .02)], .5) if 1 else 0
def railover(f, b): f[:] = f * (1 - RAIL[..., None]) + b * RAIL[..., None]      # 난간은 층계참 앞쪽에 있다 — 대원 · 호스보다 앞
def drop(p, y, lead=1.):      # 꼬리 → 바닥에 닿기까지 늘어지는 자리
    return [p, (p[0] + 26 * lead, p[1] + 9), (p[0] + 50 * lead, p[1] + 40), (p[0] + 62 * lead, (p[1] + y) / 2 + 22), (p[0] + 74 * lead, y - 4)]
JT = seq('firstin-s-waterb.webp')
def jet(f, x, y, tx, ty, i, a=1., fat=1., mask=None):      # 관창(x, y) → (tx, ty)
    L = math.hypot(x - tx, y - ty); k = L / 352; ang = math.degrees(math.atan2(y - ty, x - tx)); s = JT[int(i) % len(JT)]; o, q = tf(cv2.resize(s, None, fx=1, fy=fat), k, ang + 4); c = q(434, 142 * fat); blit(f, o, x - c[0], y - c[1], a, mask)
_c = pickle.load(open(os.environ['DRAGCACHE'], 'rb')); RW, RX, RW2, RHOLD, RREST = _c[0], np.asarray(_c[1]) / .43, _c[2], _c[3], _c[4]
RW = [pre(q) if q.max() > 260 else q for q in RW]; BGR = lambda s: s[..., [2, 1, 0, 3]]      # 저장된 걸음은 BGR(미리 곱함)
def resc(f, s, x, y, right, k=.92): o, q = tf(BGR(s), k, 0, right); c = q(103 if not right else 213 - 103, 333 if s.shape[0] > 320 else 303); blit(f, o, x - c[0], y - c[1])
def nohose(s):      # 쓰러진 사람: 관창 · 호스 꼬리를 떼어 낸다
    s = s.copy(); m = np.ones(s.shape[:2], np.float32); m[100:158, :78] = 0; m[135:190, 212:] = 0; return s * cv2.GaussianBlur(m, (0, 0), 1)[..., None]
LY = nohose(ENB[0])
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
sst = lambda v, a, b: (lambda k: k * k * (3 - 2 * k))(max(0., min(1., (v - a) / (b - a))))
def even(q, n=150): q = np.float32(q); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.linspace(0, d[-1], n); return np.float32([np.interp(t, d, q[:, i]) for i in (0, 1)]).T
def tofloor(p, y, x=None):      # 꼬리에서 바닥을 지나 난간 뒤로 돌아 계단으로. (x, y) = 발 자리. 계단 옆에서 쓰는 길과 멀리서 쓰는 길을 서서히 섞는다(한 장 만에 툭 옮겨 가던 것 — 2026-12-27)
    u, v = fl(p[0] - 70 if x is None else x, y); w_ = sst(u + 1.0, 7.55, 8.15); q = STAIR[1]; near = [p, (p[0] + 24, p[1] + 9), (max(p[0] + 34, q[0] - 6) if q[0] > p[0] else (p[0] + 30), p[1] * .5 + q[1] * .5), q] + FALL
    if w_ >= 1: return hosep(near)
    e = P(min(u + 1.0, 7.8), min(v, 2.45) - .05); w_ = max(w_, 1 - sst(e[0] - p[0], 26, 70) if u + 1.0 > 7.2 else 0); g = P(7.95, 1.93); w = max(e[0] - p[0], 30); m = P((min(u + 1.0, 7.8) + 7.95) / 2, (min(v, 2.45) + 1.93) / 2 - .1); far = hosep([p, (p[0] + w * .42, p[1] + 14), (p[0] + w * .74, p[1] * .45 + e[1] * .55), e] + ([m] if 7.95 - u - 1.0 > .9 else []) + [g] + STAIR[1:] + FALL)
    return far if w_ <= 0 else far * (1 - w_) + hosep(near) * w_
def crewpath(sn, n, sh, h, ln=0, lh=0, kn=1., kh=1.):      # 관창수의 호스 → 보조의 손
    a, g, b = tail(sn, *n, low=ln, k=kn), hand(sh, *h, low=lh, k=kh), tail(sh, *h, low=lh, k=kh); dx = g[0] - a[0]; w_ = sst(dx, 6, 46)
    A = hosep([a, (a[0] + dx * .5, max(a[1], g[1]) + min(26, max(dx, 0) * .16)), g]); B = hosep([a, (a[0] + 26, a[1] + 12), (max(a[0], g[0]) + 20, g[1] + 14), (g[0] + 14, g[1] + 5)]); return A * w_ + B * (1 - w_), b
def hosecrew(f, sn, n, sh, h, t, flow, ln=0, lh=0):      # 관창수의 호스 → 보조의 손 → 바닥 → 계단 (한 줄)
    q, b = crewpath(sn, n, sh, h, ln, lh); hose(f, tofloor(b, h[1], h[0]), t, flow); hose(f, q, t, flow)
def mx(a, b, w):      # 두 자세를 서서히 잇는다(발 자리를 맞춰 섞음). 호스가 닿는 자리도 함께 옮긴다
    if w <= .01: return a
    if w >= .99: return b
    fa, fb = [301 if q.shape[0] < 320 else 330 for q in (a, b)]; A, B = (a, b) if fa >= fb else (b, a); u = w if fa >= fb else 1 - w; d = abs(fa - fb); q = np.zeros(A.shape, np.float32); hh = min(A.shape[0] - d, B.shape[0]); ww = min(A.shape[1], B.shape[1]); q[d:d + hh, :ww] = B[:hh, :ww]; wa, wb = min(1, 2 * (1 - u)), min(1, 2 * u); o = (A * wa + q * wb * (1 - A[..., 3:] / 255 * wa)) if u < .5 else (q * wb + A * wa * (1 - q[..., 3:] / 255 * wb)); ha, hb = HP.get(id(A)), HP.get(id(B)); hb = hb and (hb[0] + d, hb[1] + d); HP[id(o)] = (ha[0] * (1 - u) + hb[0] * u, ha[1] * (1 - u) + hb[1] * u) if ha and hb else (ha or hb); return o
def wk(A_, v): i = math.floor(v); return mx(A_[i % 24], A_[(i + 1) % 24], sst(v - i, .3, .7))      # 걸음 사이도 잇는다
def frame(id_, t):
    """그 토막의 t 초 화면"""
    L = LN / FPS; i = int(round(t * FPS)) + (-int(DUR[id_] * FPS) % LN if id_[0] == 'c' else 0); lt = i % LN / FPS      # 토막의 끝이 되풀이 영상의 첫 장과 같은 불꽃 · 연기 박자가 되게(이어질 때 불꽃이 툭 바뀌던 것)
    if id_ in ('l0', 'c1', 'l1'):
        f = door(0); roomfire(f, i, .85); smoke(f, ROOM, ZR, 1.25, .93, lt, L, warm=.6); leak(f, lt, L); base = f.copy()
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
            for s, x, y, lw, v in D: crew(f, s, x, y, low=lw, a=v)
            railover(f, base)
        return f
    if id_ in ('c2', 'l2'):
        en = id_ == 'l2'; g = lambda *k: float(np.interp(t, k[::2], k[1::2])); ang = 65 if en else g(1.15, 0, 1.55, 15, 3.0, 15, 3.35, 0, 4.3, 0, 4.65, 15, 6.1, 15, 6.4, 0, 7.4, 0, 8.0, 65); k = .22 if en else g(0, .85, 1.7, .9, 3.0, .74, 4.7, .74, 6.1, .5, 8.8, .5, 10.4, .22); cool = 0 if not en and t < 9.2 else 1 if en else ramp(t, 9.2, 10.6)
        f = door(ang, 0, cool * .75); roomfire(f, i, k); smoke(f, ROOM, ZR, 1.7 if en else g(0, 1.25, 3, 1.35, 6, 1.5, 9, 1.55, 10.6, 1.7), .55 if en else g(0, .93, 6, .82, 10.6, .55), lt, L, col=(58, 55, 60) if cool > .5 else (30, 27, 30), warm=.6 * (1 - cool)); leak(f, lt, L, .5 if en else 1 + (.9 if 10 < ang < 30 else 0) - .5 * cool)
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
        def cut2(q):      # 문턱 앞은 방 안(벽에 가림), 뒤는 층계참
            j = next((i_ for i_ in range(len(q)) if q[i_][0] >= sill[0] - 2), len(q)); hose(f, q[:j + 1], lt, 1, mask=INSIDE) if j > 2 else None; hose(f, q[max(0, j - 1):], lt, 1) if j < len(q) - 2 else None
        wi, wg = 1 if en else sst(sill[0] - a_[0], -30, 30), 1 if en else max(sst(uh, .06, .30), 1 - sst(t, 0, .35)); inn = even(np.r_[hosep([a_, (a_[0] + 30, a_[1] + 30), (sill[0] - 6, sill[1] - 22), sill]), hosep(out)]) if wi > 0 else 0; dirn = (even(tofloor(a_, n[1], n[0])) if wi < 1 else 0) * (1 - wi) + inn * wi
        if wg > 0:
            q1, b_ = crewpath(D[0][2], n, D[1][2], h, .10, .10, kn, kh); wh = 1 if en else sst(sill[0] - b_[0], -30, 30); r1 = even(tofloor(b_, h[1], h[0])) if wh < 1 else 0; r2 = even(np.r_[hosep([b_, (b_[0] + 24, b_[1] + 14), (sill[0] - 8, sill[1] - 34), sill]), hosep(out)]) if wh > 0 else 0; r_ = r1 * (1 - wh) + r2 * wh
            if wg >= 1: cut2(r_); cut2(q1) if un > .52 else hose(f, q1, lt, 1)
            else: cut2(dirn * (1 - wg) + even(np.r_[q1, r_]) * wg)
        else: cut2(dirn)
        for (x, y), u, s in sorted(D, key=lambda q: q[0][1]):
            crew(f, s, x, y, k=big(u), low=.10, mask=ins(u))
        if j1:
            x, y = TIP(*n); y += 14
            if en or un > .9: tx, ty = P(1.55, 1.75, .45); jet(f, x, y, tx, ty, i, .95, 1.0, ROOM)
            else: tx, ty = P(3.0, 1.0, 1.75); jet(f, x, y, tx, ty, i, .95, .8, np.maximum(LEFT, np.maximum(DOORP, HALL * (xx > J['d0'][0]))))
        railover(f, base); return f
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
    base = f.copy(); kb = lin(tt, TB, TB + .55); kb = 1 - (1 - kb) ** 2
    if id_ in ('l3', 'c3'):
        nx, ny = N3[0] + (LYP[0] - N3[0]) * kb, N3[1] + (LYP[1] - N3[1]) * kb - 70 * math.sin(math.pi * kb); hx, hy = H3[0] + (HB[0] - H3[0]) * kb, H3[1] + (HB[1] - H3[1]) * kb - 34 * math.sin(math.pi * kb)
        if kb == 0: hosecrew(f, EN[0], N3, ENG[0], H3, lt, 1)
        else: hose(f, tofloor(tail(BR, hx, hy, low=.12 * kb, ang=14 * math.sin(math.pi * kb)), hy, hx), lt, 1)
        crew(f, ENG[0] if kb == 0 else BR, hx, hy, ang=14 * math.sin(math.pi * kb), low=.0 if kb == 0 else .12 * kb)
        if kb == 0: crew(f, EN[0], *N3)
        elif kb < 1: lying(f, nx, ny - 40 * (1 - kb), 12 + 78 * kb)
        else: lying(f, *LYP)
    else:      # RIT: 달려와 어깨끈을 잡고 계단 쪽으로 끌어낸다. 보조는 물로 막는다
        t4 = t if id_ == 'c4' else 99; Rin = lin(t4, 1.0, 3.3); Rin = 1 - (1 - Rin) ** 1.5; dr = lin(t4, 4.4, 8.6); dr = dr * dr * (3 - 2 * dr) * .4 + dr * .6; END = P(8.0, 2.35); S0 = P(9.0, 2.5)
        lx, ly = LYP[0] + (END[0] - LYP[0] - 150) * dr, LYP[1] + (END[1] - LYP[1] + 30) * dr; ga, gb = (lx + 196, ly + 8), (lx + 218, ly - 34)
        hose(f, tofloor(tail(BR, *HB, low=.10), HB[1], HB[0]), lt, 1)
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
    railover(f, base)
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
n = LN if ID[0] == 'l' else int(DUR[ID] * FPS); o = os.environ.get('OUTD', R) + '/firstin-v-door3-' + ID
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3400k', '-bufsize', '6800k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    q = frame(ID, i / FPS).clip(0, 255).astype(np.uint8); p.stdin.write(q.tobytes())
    if i == 0: Image.fromarray(q).save(o + '.jpg', quality=88)
p.stdin.close(); p.wait(); print(ID, n, os.path.getsize(o + '.mp4') // 1024, 'KB')
