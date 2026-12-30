"""문 개방 영상 11판(2026-12-30 사용자 「백드레프트 나오고나서 거실 화재가 부자연스러워 … 고퀄리티 화재로」): 터진 뒤의 불(거실 · 문 · 복도)을 그림에서 유체 계산(flashsim.py → flashcut.py)으로 바꿈. 터짐 → 방 전체 연소 → 구조가 한 번의 계산으로 이어진다. 바뀐 토막 = c3 · l3 · c4 · l4. FLASH = 계산 폴더. firstin-v-door12-*(11판 = 결을 살리기 전)
r89_door9.py 의 다듬은 판(2026-12-30 사용자 「조금만 더 디테일 신경쓰고 보완해서 마무리해」): 팔이 어깨를 축으로 손잡이까지 내려감, 앉고 설 때 두 자세의 머리 · 발을 맞춰 이음(morph), 호스가 관창 뒤에서 꺾이지 않음(trail), 쓰러진 대원 용기 은색. firstin-v-door10-*
r87_door6.py 의 헬멧 고침판(2026-12-30 사용자 지시 「헬멧 디테일 레퍼런스 참고해서 보강 보완해」): 대원 그림만 cut/door7/(레퍼런스 교안 ref-008 의 실물 헬멧 사진 기준), 바탕 · 불은 door6/ 를 함께 쓴다.
  옆면 반사 조각 = 앞쪽 사다리꼴 1 + 뒤쪽 기울어진 2, 정수리 능선, 옆 세모 부착대, 새매는 이마 앞쪽 끝에만
문 개방 장면 영상 2판(2026-12-30 사용자 요청 「이자료 활용하는거 어때 … 헬멧이나 디테일은 지금 만들어놓은걸로」 · 방은 3층 거실 전기히터로): 사용자가 준 구도의 거실 · 복도 단면 위에 불 · 연기 · 대원을 얹어 토막 영상으로 묶는다.
  python3 r87_door6.py <l0|c1|l1|c2|l2|c3|l3|c4|l4> [초 …]   → firstin-v-door6-<토막>.mp4 + .webp(첫 화면). 초를 주면 그때만 시험 그림(TO=폴더)
  l = 되풀이(2.44초), c = 클릭하면 한 번 도는 영상(길이는 r30 과 같다). 바탕 · 대원 · 불 그림은 옆 폴더 door6/"""
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('SRC', HERE + '/door6/'); OUT = os.environ.get('TO', HERE + '/../../../taestep/media/'); W, H, FPS, LN = 1456, 1080, 25, 61
ID, TS = sys.argv[1], [float(q) for q in sys.argv[2:]]; cv2.setNumThreads(1); rng = np.random.RandomState(7); F = np.float32
DUR = dict(c1=3.9, c2=10.8, c3=8.6, c4=9.2)
E = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1))); ramp = lambda t, a, b: E((t - a) / (b - a)); lin = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1))
def pre(a): a = a.astype(F); a[..., :3] *= a[..., 3:] / 255; return a
S7 = os.environ.get('SRC7', HERE + '/door7/'); rd = lambda n: pre(np.asarray(Image.open((S7 if os.path.exists(S7 + n + '.webp') else SRC) + n + '.webp').convert('RGBA'))); pl = lambda n: np.asarray(Image.open(SRC + n + '.webp').convert('RGB')).astype(F)
ROOM_, WIDE, BLAZE = pl('room'), pl('wide'), pl('blaze'); yy, xx = np.mgrid[0:H, 0:W].astype(F)
def poly(pts, blur=1.): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(F(pts) * 8)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m, (0, 0), blur).astype(F) / 255
LIV = poly([(26, 122), (724, 122), (708, 171), (622, 369), (622, 984), (26, 984)], .9)      # 거실에서 보이는 자리
OPN = poly([(693, 356), (739, 320), (739, 733), (693, 851)], .8)      # 문구멍
FRM = poly([(686, 346), (757, 288), (757, 738), (690, 872)], .8)
wallx = lambda y: 694 + (850 - y) * .487      # 발 높이 y 에서 문이 난 벽이 있는 x
def through(y): return np.maximum(np.maximum(np.clip((xx - wallx(y)) * .8 + .5, 0, 1), OPN), LIV)      # 문을 지나는 사람 · 호스가 보이는 자리
BASE = ROOM_ * (1 - FRM[..., None]) + WIDE * FRM[..., None]      # 문짝만 없는 바탕
def tf(s, k, ang=0, flip=False, kx=1.):
    if flip: s = s[:, ::-1]
    h, w = s.shape[:2]; c, n = math.cos(math.radians(ang)), math.sin(math.radians(ang)); M = F([[c * k * kx, -n * k], [n * k * kx, c * k]]); C = F([[0, 0], [w, 0], [0, h], [w, h]]) @ M.T; mn = C.min(0); sz = np.ceil(C.max(0) - mn).astype(int) + 2
    if k < .8: s = cv2.GaussianBlur(s, (0, 0), .36 / k)
    return cv2.warpAffine(s, F([[M[0, 0], M[0, 1], 1 - mn[0]], [M[1, 0], M[1, 1], 1 - mn[1]]]), (int(sz[0]), int(sz[1])), flags=cv2.INTER_LINEAR if k < 1 else cv2.INTER_CUBIC), lambda ax, ay: F([ax, ay]) @ M.T - mn + 1
def blit(f, s, x, y, a=1., mask=None):
    xi, yi = int(math.floor(x)), int(math.floor(y)); fx, fy = x - xi, y - yi
    if fx > .02 or fy > .02: s = cv2.warpAffine(s, F([[1, 0, fx], [0, 1, fy]]), (s.shape[1] + 1, s.shape[0] + 1))
    h, w = s.shape[:2]; x0, y0, x1, y1 = max(0, xi), max(0, yi), min(W, xi + w), min(H, yi + h)
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    q = s[y0 - yi:y1 - yi, x0 - xi:x1 - xi]
    if mask is not None: q = q * mask[y0:y1, x0:x1, None]
    if a < 1: q = q * a
    q = q.clip(0, 255); f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - q[..., 3:] / 255) + q[..., :3]
def screen(f, s, x, y, a=1., mask=None):      # 검은 바탕 불 그림 → 빛으로 얹는다(그을음은 살짝 덮는다)
    q = np.dstack([s, np.clip(s.max(-1) * 1.35, 0, 255)]); blit(f, q, x, y, a, mask)
def glow(f, x, y, r, col, a, mask=None):
    if a <= 0: return
    g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 2 * a
    g = g.astype(F)
    if mask is not None: g = g * mask
    f[:] = 255 - (255 - f) * (1 - g[..., None] * F(col) / 255)
# ── 문짝: 각도에 따라 네 모서리를 셈해서 붙인다 ──
OUTQ, INQ = F([(694, 356), (748, 306), (748, 734), (694, 849)]), F([(882, 285), (752, 320), (752, 736), (882, 797)])      # 바깥 면(닫힌 그림) · 안쪽 면(열린 그림): 손잡이 쪽 위, 경첩 쪽 위, 경첩 쪽 아래, 손잡이 쪽 아래
def door(f, a):
    r = math.radians(a); c, s = math.cos(r), math.sin(r); top, bot = F([749 - 55 * c + 158 * s, 306 + 50 * c - 34 * s]), F([749 - 55 * c + 158 * s, 735 + 114 * c + 33 * s]); ht, hb = F([750, 306 + 13 * min(1, a / 60)]), F([750, 735]); outer = top[0] < 750
    sh = np.zeros((H, W), np.uint8)
    if a > 1: cv2.fillPoly(sh, [np.int32(F([hb, bot, bot + (16, 20), hb + (8, 8)]) * 8)], 255, cv2.LINE_AA, 3); f *= 1 - (cv2.GaussianBlur(sh, (0, 0), 7).astype(F) / 255 * .34)[..., None]
    Q = F([top, ht, hb, bot]); A = ROOM_ if outer else WIDE; M = cv2.getPerspectiveTransform(OUTQ if outer else INQ, Q)
    if abs(top[0] - 750) > 2.5:
        g = cv2.warpPerspective(A, M, (W, H), flags=cv2.INTER_LINEAR); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(Q * 8)], 255, cv2.LINE_AA, 3); m = m.astype(F)[..., None] / 255; lit = 1 - .13 * math.sin(r * 2) if a > 1 else 1; f[:] = f * (1 - m) + g * lit * m
    if a > 1:      # 문짝 두께
        th = 3 + 7 * s; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(F([top, top + (th, 1), bot + (th, 1), bot]) * 8)], 255, cv2.LINE_AA, 3); m = m.astype(F)[..., None] / 255; f[:] = f * (1 - m) + F([138, 132, 130]) * m
# ── 연기 ──
def fbm(n=1024):
    o = np.zeros((n, n), F)
    for s, w in ((90, 1.), (42, .6), (18, .32), (8, .14)): q = cv2.GaussianBlur(np.tile(rng.randn(n, n).astype(F), (3, 3)), (0, 0), s)[n:2 * n, n:2 * n]; o += q / q.std() * w
    return np.clip(o / o.std() * .22 + .5, 0, 1)
NZ = [fbm(), fbm()]
def noise(ph, k=1): a, b = [np.take(np.take(NZ[i], (np.arange(H) + int(round(vy * ph * 1024))) % 1024, 0), (np.arange(W) + int(round(vx * ph * 1024))) % 1024, 1) for i, (vx, vy) in enumerate(((k, 0), (-k, k)))]; return (a + b) / 2
def smoke(f, mask, low, dens, ph, col=(26, 22, 22), warm=0., soft=120, k=1, top=0.):      # low = 연기 밑면의 y
    n = noise(ph, k); a = np.clip((low - yy + (n - .5) * 210) / soft, 0, 1); a = np.clip(a * a * (3 - 2 * a) * dens * mask * (.74 + .5 * n), 0, .975)[..., None]; c = F(col) + (n[..., None] - .4) * 58 + F([92, 38, 8]) * warm * np.clip((yy - 330) / 420, 0, 1)[..., None] * (.5 + n[..., None]); f[:] = f * (1 - a) + c * a
PUFF = []
for i in range(6):
    n = 240; q = np.hypot(*(np.mgrid[0:n, 0:n] - n / 2)) / (n / 2.15); z = NZ[i % 2][i * 130:i * 130 + n, i * 90:i * 90 + n]; a = np.clip((1 - q) * 1.5 + (z - .5) * 1.4, 0, 1) * np.clip((1 - q) * 2.2, 0, 1); s = np.zeros((n, n, 4), F); s[..., 3] = a * 255; s[..., :3] = (F([40, 35, 35]) + (z[..., None] - .5) * 95).clip(8, 120) * a[..., None]; PUFF.append(s)
def leak(f, ph, amt, n=14, spread=1.):      # 문틈 위로 새어 복도 천장에 퍼지는 연기
    if amt <= 0: return
    for i in range(n): u = (ph * 1 + i / n) % 1; x = 712 + 330 * spread * u ** 1.1 + (i * 37 % 30); y = 372 - 175 * u ** .55 + (i * 53 % 26); s, _ = tf(PUFF[i % 6], (.16 + .85 * u) * (.7 + .4 * amt), i * 70 + u * 40); blit(f, s, x - s.shape[1] / 2, y - s.shape[0] / 2, .60 * min(1, amt) * math.sin(math.pi * u) ** .8, HALL)
HALL = np.clip(poly([(709, 171), (785, 232), (1160, 232), (1160, 200), (1428, 120), (1428, 984), (560, 984), (690, 850), (690, 356)], 1.2) + poly([(709, 171), (724, 122), (1428, 122), (1428, 984), (690, 984), (690, 340)], 1.2), 0, 1) * (1 - LIV)
# ── 불 ──
def flow(img, m, dx, dy, ph, cyc=3):      # 그림 속 불길을 끊김 없이 흐르게(두 겹을 번갈아)
    o = 0; w_ = 0; m = m.astype(F); img = img.astype(F)
    for k in (0, .5): u = (ph * cyc + k) % 1; w = 1 - abs(2 * u - 1); wob = 7 * np.sin((yy[:m.shape[0], :m.shape[1]] / 46 + xx[:m.shape[0], :m.shape[1]] / 80 + 2 * math.pi * ph * 2)); o = o + w * cv2.remap(img, (xx[:m.shape[0], :m.shape[1]] - (dx * (u - .5) + wob) * m).astype(F), (yy[:m.shape[0], :m.shape[1]] - (dy * (u - .5)) * m).astype(F), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); w_ += w
    return o / w_
os.environ.setdefault('D6', SRC); sys.path.append(HERE + '/../town/sim'); import flashcut as X; JET = pl('fjet')
def raw(i): return X.draw(X.load(i), 3.2 + 2.8 * min(1, max(0, (i - 20) / 30)), min(1, max(0, (i - 14) / 36)), i)
def fire(id_, t):      # 계산 장 번호: c3 = 터진 뒤 0~84(처음은 빠르게), l3 = 85~145 되풀이, c4 = 85~314, l4 = 315~375 되풀이
    k = int(round(t * FPS))
    if id_ == 'c3': k = max(0, k - 140); return raw(k + int(round(10 * (1 - math.exp(-k / 5)))))
    if id_ == 'c4': return raw(85 + k)
    k = NOW[0]; B = 85 if id_ == 'l3' else 315; A = raw(B + k)
    if k < LN - 18: return A
    u = (k - LN + 19) / 19; u = u * u * (3 - 2 * u); C = raw(B + k - LN); return tuple(p * (1 - u) + q * u for p, q in zip(A, C))
NOW = [0]
_fl = BLAZE[640:900, 60:620]; _cut = lambda x0, y0, x1, y1: BLAZE[y0:y1, x0:x1].copy()
FLM = JET[:, :560]      # 작은 불꽃은 불길 그림을 세워서 쓴다
_v = cv2.rotate(cv2.resize(JET, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.ROTATE_90_COUNTERCLOCKWISE); _v = _v * np.clip((_v.shape[0] - np.arange(_v.shape[0]))[:, None, None] / 46, 0, 1)      # 540×360, 밑이 뿌리
def flame(f, x, y, h, ph, i=0, a=1., mask=None):      # (x, y) = 뿌리
    if h < 6 or a <= 0: return
    q = flow(_v, np.ones(_v.shape[:2], F) * np.clip((_v.shape[0] - np.arange(_v.shape[0]))[:, None] / 160, .1, 1), 0, -90, (ph + i * .17) % 1, 3); k = h / 520 * (1 + .07 * math.sin(2 * math.pi * (ph * 4 + i * .3))); q = cv2.resize(q[:, ::-1] if i % 2 else q, None, fx=k * 1.35, fy=k, interpolation=cv2.INTER_AREA); screen(f, q, x - q.shape[1] * .5, y - q.shape[0], a, mask)
def ember(f, ph, k):      # 히터 둘레와 소파의 불씨 · 작은 불꽃. k = 0(꺼짐) ~ 1(평소) ~ 3(번짐)
    glow(f, 230, 660, 210 + 60 * k, (255, 120, 36), (.30 + .18 * min(k, 2)) * (1 + .1 * math.sin(2 * math.pi * ph * 5)), LIV)
    for i, (x, y, h, a) in enumerate(((276, 730, 190, 1), (338, 706, 130, .95), (206, 742, 116, .9), (430, 650, 120, .85), (530, 700, 100, .8))): flame(f, x, y, h * min(1.9, k) * (1 if i < 3 else max(0, k - .7) * 1.2), ph, i, a, LIV)
# ── 대원 ──
W1, W2 = rd('w1'), rd('w2'); CELL = lambda q: [q[i // 12 * 800:i // 12 * 800 + 800, i % 12 * 800:i % 12 * 800 + 800] for i in range(24)]; W1, W2 = CELL(W1), CELL(W2); P1, P2, P2C, P4, P6, P6B = [rd(n) for n in ('p1', 'p2', 'p2c', 'p4', 'p6', 'p6b')]
def bbox(s): a = s[..., 3] > 60; y = np.flatnonzero(a.any(1)); x = np.flatnonzero(a.any(0)); return x[0], y[0], x[-1], y[-1]
B1 = bbox(P1); HC = (1000, 902)      # 관창수 그림에 함께 그려진 호스를 여기서 끊고 이어 그린다
_m = np.ones(P1.shape[:2], F); _m[760:, HC[0]:] = 0; _m[:, HC[0] + 60:] = 0; _q = np.clip((HC[0] - np.arange(P1.shape[1])) / 8., 0, 1); P1 = P1 * _m[..., None]
def shadow(f, x, y, w, a=.45, mask=None): s = np.zeros((90, int(w) + 60, 4), F); cv2.ellipse(s, (s.shape[1] // 2, 45), (int(w / 2), 15), 0, 0, 360, (12, 6, 4, 255 * a), -1); s[..., :3] *= a; blit(f, cv2.GaussianBlur(s, (0, 0), 9), x - s.shape[1] / 2, y - 45, 1., mask)
ALN = None      # 앉고 서는 사이: (발 y, 세로 비율, 옮길 x, 옮길 y) — 두 자세의 머리와 발을 맞춰 한 사람으로 보이게
def al(p): return (p[0] + ALN[2], ALN[0] + (p[1] - ALN[0]) * ALN[1] + ALN[3]) if ALN else p
def morph(A, B, e, new):      # A, B = 자세의 (머리 x, 머리 y, 발 y). e 0 → 1
    global ALN
    if A is None: ALN = None; return
    C = [a + (b - a) * e for a, b in zip(A, B)]; S = B if new else A; ALN = (S[2], (C[2] - C[1]) / (S[2] - S[1]), C[0] - S[0], C[2] - S[2])
def put(f, s, ax, ay, x, y, k, a=1., mask=None, ang=0, flip=False, lit=1.):      # 그림 속 (ax, ay)를 화면 (x, y)에
    o, q = tf(s, k, ang, flip); c = q(s.shape[1] - 1 - ax if flip else ax, ay)
    if ALN: sy = ALN[1]; o = cv2.resize(o, (o.shape[1], max(2, int(round(o.shape[0] * sy)))), interpolation=cv2.INTER_AREA); c = F([c[0], c[1] * sy]); x, y = al((x, y))
    o = o.copy(); o[..., :3] *= lit; blit(f, o, x - c[0], y - c[1], a, mask)
def nozzle(f, x, y, k=.40, a=1., mask=None, lit=1.):      # 무릎 꿇은 관창수, (x, y) = 앞발 바닥. 돌려주는 값 = 관창 끝, 호스 이을 자리
    ax, ay = 300, B1[3] - 6; shadow(f, x + 130 * k / .4, y - 6, 330 * k / .4, .5 * a, mask); put(f, P1, ax, ay, x, y, k, a, mask, lit=lit); q = lambda u, v: (x + (u - ax) * k, y + (v - ay) * k); return q(56, 338), q(HC[0] - 8, HC[1] + 27)
def walk(f, S, x, y, k, i, a=1., mask=None, lit=1., bob=0): shadow(f, x + 8, y - 4, 210 * k, .45 * a, mask); put(f, S[int(i) % 24], 370, 784, x, y + bob, k / 2, a, mask, lit=lit); q = lambda u, v: (x + (u - 185) * k, y + (v - 392) * k); return q(78, 196), q(253, 259)
def hand2(f, S, hx, hy, k, a=1., mask=None):      # 문 짚은(잡은) 보조: 손 = (hx, hy)
    hl = (76, 372) if S is P2 else (69, 634); x, y = hx - hl[0] * k, hy - hl[1] * k; shadow(f, x + 720 * k, y + 1178 * k, 640 * k, .45 * a, mask); put(f, S, 0, 0, x, y, k, a, mask)
def curve(pts, n=220):
    p = [F(q) for q in pts]; p = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, 24, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o = F(o + [p[-2]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; t = np.linspace(0, d[-1], n); return F([np.interp(t, d, o[:, i]) for i in (0, 1)]).T
from scipy.spatial import cKDTree
def hose(f, pts, r=7.4, mask=None, a=1.):
    q = curve(pts); m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.int32(q * 8)], False, 255, int(r * 3) + 5, cv2.LINE_8, 3); s = np.zeros((H, W, 4), F); cv2.polylines(s, [np.int32((q + (3, 9)) * 8)], False, (0, 0, 0, 130), int(r * 2.1), cv2.LINE_8, 3); s = cv2.GaussianBlur(s, (0, 0), 4.5)
    ys, xs = np.nonzero(m); P = F([xs, ys]).T; tg = np.gradient(q, axis=0); tg /= np.maximum(np.hypot(*tg.T), 1e-6)[:, None]; _, k = cKDTree(q).query(P); v = P - q[k]; side = v[:, 0] * -tg[k, 1] + v[:, 1] * tg[k, 0]; up = np.where(tg[k, 0] >= 0, side, -side) / r; d = np.hypot(*v.T); arc = k * 3.0 + (v * tg[k]).sum(1)
    lit = np.interp(up, [-1, -.7, -.3, .2, .7, 1], [.86, 1.04, 1.08, .97, .74, .52]) * (1 + .016 * np.sin(arc * 1.9 + up * 3) + .02 * np.sin(arc * .7)); A = np.clip(r - d + .5, 0, 1); L = np.zeros((H, W, 4), F); L[ys, xs, 3] = 255 * A; L[ys, xs, :3] = F([238, 217, 206]) * lit[:, None] * A[:, None]; blit(f, s * (1 - L[..., 3:] / 255) + L, 0, 0, a, mask)
def lever(a):      # 문이 a 도 열렸을 때 손잡이(둥근 받침)의 화면 자리
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x = 750 + .8 * (-1 - 55 * c + 158 * s); t = .8 * (306 + 50 * c - 34 * s) + .2 * (306 + 13 * min(1, a / 60)); b = .8 * (735 + 114 * c + 33 * s) + .2 * 735; return x, t + (b - t) * .545
def grip(f, a, k=.30, al=1., mask=None): hand2(f, P2C, *lever(a), k, al, mask)      # 보조가 손잡이를 쥔 채 문을 따라 움직인다
_am = np.zeros(P2C.shape[:2], np.uint8); cv2.fillPoly(_am, [np.int32([(0, 380), (500, 380), (520, 470), (490, 560), (0, 800)])], 255); _am = cv2.GaussianBlur(_am, (0, 0), 6).astype(F)[..., None] / 255
ARM = P2C * _am; BODY = P2C * (1 - np.clip(_am * 1.0, 0, 1)); _st = np.zeros(P2C.shape[:2], F); _c = ARM[..., :3]; ARM[:, :94] = 0      # 손잡이 쇠를 뺀 팔
_lv = np.zeros(P2C.shape[:2], bool); _lv[608:665, 196:240] = True; _lv &= _c.min(-1) > 95; ARM[_lv] = 0
_sm = np.zeros(P2C.shape[:2], np.uint8); cv2.fillPoly(_sm, [np.int32([(430, 395), (600, 380), (620, 600), (440, 590)])], 255); SHO = P2C * cv2.GaussianBlur(_sm, (0, 0), 7).astype(F)[..., None] / 255
def swing(f, x, y, u, k=.30):      # 문을 짚던 팔이 어깨를 축으로 손잡이까지 내려간다(u 0 → 1). (x, y) = 그림 왼쪽 위
    a = 34 * (1 - u); M = cv2.getRotationMatrix2D((535, 470), -a, 1.); L = cv2.warpAffine(ARM, M, (ARM.shape[1], ARM.shape[0]), flags=cv2.INTER_LINEAR); B = BODY * (1 - L[..., 3:] / 255) + L; B = np.where(_am > .02, np.maximum(B, 0), B); B = B * (1 - SHO[..., 3:] / 255) + SHO; shadow(f, x + 720 * k, y + 1178 * k, 640 * k, .45); put(f, B, 0, 0, x, y, k)
AJ = 19; NX = 822      # 조금 연 각도, 관창수의 자리(관창 끝이 열린 틈 안에 든다)
def trail(q, y):      # 걷는 관창수 뒤로 끌리는 호스
    fx = max(q[0] + 118, 1000); return [q, (q[0] + 30, q[1] + 15), (q[0] + 62, q[1] + 52), (fx - 18, y - 34), (fx + 48, y + 14), ((fx + 48 + 1290) / 2 + 8, (y + 14 + 972) / 2 + 10), (1290, 1010)]
OUTP = [(1204, 922), (1262, 958), (1290, 1010)]; FLOOR = poly([(0, 0), (W, 0), (W, 984), (0, 984)], .8)
def carry(q): return [q, (q[0] + 40, q[1] + 6)] + OUTP
# ── 물 ──
_j = np.random.RandomState(3); JL = [(_j.uniform(-1, 1), _j.rand(), _j.uniform(.07, .17), _j.uniform(.5, 1), int(_j.choice((9, 10, 11, 12)))) for _ in range(120)]; JD = [(_j.uniform(-1, 1), _j.rand(), _j.uniform(.4, 1), int(_j.choice((5, 6, 7))), _j.uniform(1.2, 3.)) for _ in range(90)]; SP = [(_j.uniform(-2.9, -.2), _j.uniform(.4, 1), _j.rand(), int(_j.choice((4, 5, 6))), _j.uniform(1.2, 3.)) for _ in range(60)]
def jet(f, p, q, ph, a=1., mask=None, fat=1., steam=1.):
    if a <= 0: return
    (x, y), (tx, ty) = p, q; D = math.hypot(tx - x, ty - y); nx, ny = -(ty - y) / D, (tx - x) / D; nx, ny = (-nx, -ny) if ny > 0 else (nx, ny); sag = D * .06; w = lambda u: (4.6 + D * .055 * u ** 1.35) * fat; reach = min(1, a * 1.6); pt = lambda u, o=0.: (x + (tx - x) * u + nx * (2.4 * sag * u * (1 - u) - o * w(u)), y + (ty - y) * u + ny * (2.4 * sag * u * (1 - u) - o * w(u))); q8 = lambda p: (int(p[0] * 8), int(p[1] * 8))
    U = np.linspace(0, reach, 40); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(F([pt(u, 1) for u in U] + [pt(u, -1) for u in U][::-1]) * 8)], 255, cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), 1.).astype(F) / 255; uu = np.clip(((xx - x) * (tx - x) + (yy - y) * (ty - y)) / D ** 2, 0, 1); b = m * (.72 - .42 * uu ** .8); L = np.dstack([F([188, 218, 238]) * b[..., None], b * 255]).astype(F); K = np.zeros((H, W), np.uint8)
    for o, p0, ln, br, sp in JL:
        u = (p0 + ph * sp) % 1; u1 = min(reach, u + ln)
        if u < reach: v = int(255 * br * min(1, (1.04 - u) * 3)); [cv2.line(K, q8(pt(u + (u1 - u) * k / 4, o * .86)), q8(pt(u + (u1 - u) * (k + 1) / 4, o * .86)), v, 2, cv2.LINE_AA, 3) for k in range(4)]
    for o, p0, br, sp, r_ in JD:
        u = (p0 + ph * sp) % 1
        if .22 < u < reach: c = pt(u, o * (1 + .5 * u)); cv2.circle(K, q8((c[0], c[1] + 30 * (u - .22) ** 2)), int(r_ * 8), int(235 * br * min(1, (u - .22) * 4)), -1, cv2.LINE_AA, 3)
    if reach >= 1:
        for an, v, p0, sp, r_ in SP: u = (p0 + ph * sp) % 1; R0 = 40 + 80 * v; cv2.circle(K, q8((tx + math.cos(an) * R0 * u, ty + math.sin(an) * R0 * u * .8 + 70 * u * u)), int(r_ * (1 - .4 * u) * 8), int(245 * (1 - u) ** .8), -1, cv2.LINE_AA, 3)
        for k in range(9): u = (ph * 2 + k / 9) % 1; s, _ = tf(PUFF[k % 6], .25 + 1.15 * u, k * 77 + u * 40, kx=1.25); s = s.copy(); s[..., :3] = s[..., 3:] * F([.74, .72, .70]); blit(f, s, tx + (((k * 53 % 9) / 9 - .55) * 420 * u + (k * 71 % 9 - 4) * 9) - s.shape[1] / 2, ty + 14 - 90 * u - s.shape[0] / 2, .27 * steam * min(1, a) * math.sin(math.pi * u) ** .8, mask)
    K = cv2.GaussianBlur(K, (0, 0), .7).astype(F)[..., None] * F([.94, .98, 1., 1.]); L = L * (1 - K[..., 3:] / 255) + K; blit(f, L, 0, 0, min(1, a * 1.4), mask)
JMASK = np.maximum(LIV, OPN)
# ── 장면 ──
def scene(id_, t, ph):      # t = 토막 안의 초, ph = 되풀이 위상(토막 끝 = 다음 되풀이의 처음)
    f = BASE.copy(); hot = 0.
    if id_ in ('l0', 'c1', 'l1', 'c2', 'l2'):
        if id_ == 'c2': ang = AJ * (ramp(t, .95, 1.35) - ramp(t, 3.0, 3.35) + ramp(t, 4.25, 4.55) - ramp(t, 6.0, 6.3)) + 78 * ramp(t, 7.05, 7.85); w = ramp(t, 1.65, 1.8) - ramp(t, 2.8, 2.95) + ramp(t, 4.75, 4.9) - ramp(t, 5.75, 5.9); cool = .28 * ramp(t, 1.9, 3.) + .72 * ramp(t, 4.9, 7.2)
        else: ang, w, cool = (78, 0, 1) if id_ == 'l2' else (0, 0, 0)
        low = 700 - 330 * cool; k = .8 - .45 * cool
        ember(f, ph, k); smoke(f, LIV, low, 1. - .42 * cool, ph, warm=.8 - .4 * cool)
        if ang > .5: f[:] = f * (1 - OPN[..., None] * .5) + (F([54, 30, 16]) * (1 + .3 * math.sin(2 * math.pi * ph * 2)))[None, None] * OPN[..., None] * .5 * (1 - .5 * cool); smoke(f, OPN, 560 - 160 * cool, .8 * (1 - .6 * cool), ph)
        go = ramp(t, 7.9, 9.9) if id_ == 'c2' else 1. if id_ == 'l2' else 0.
        # 보조
        def helper():
            if id_ == 'l0': return
            if id_ == 'c1':
                u = lin(t, .3, 2.1)
                v = lin(t, 2.1, 2.36)
                A, B, e = (876, 404, 815), (887, 431, 770), E(v)
                if v > 0: morph(A, B, e, False)
                if v < 1: walk(f, W2, 1330 - 434 * u, 820 - 6 * u, 1.13, t * 24 / .82 if u < 1 else 2.1 * 24 / .82, a=min(1, t * 3) * min(1, 2 - 2 * v))
                if v > 0: morph(A, B, e, True) if v < 1 else morph(None, 0, 0, 0); hand2(f, P2, 715, 520, .30, min(1, 2 * v)); morph(None, 0, 0, 0)
                return
            if id_ == 'c2' and .6 < t < 7.9:
                u = ramp(t, .6, .92); x0, y0 = 715 - 76 * .30, 520 - 372 * .30; hx, hy = lever(0); x1, y1 = hx - 69 * .30, hy - 634 * .30
                if u < 1: swing(f, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, u)
                else: grip(f, ang)
            elif go == 0: hand2(f, P2, 715, 520 + .8 * math.sin(2 * math.pi * ph), .30)
            else:
                v = lin(t, 7.9, 8.14) if id_ == 'c2' else 1; A, B, e = (1040, 387, 729), (1013, 388, 798), E(v)
                if v < 1: morph(A, B, e, False); grip(f, ang, al=min(1, 2 - 2 * v)); morph(A, B, e, True)
                walk(f, W2, 1032, 800, 1.13, 8, min(1, 2 * v), bob=.8 * math.sin(2 * math.pi * ph)); morph(None, 0, 0, 0)
        if ang < 30: door(f, ang); helper()
        else: helper(); door(f, ang)
        if id_ == 'l0': return f
        # 관창수
        if id_ == 'c1':
            u = lin(t, 0., 1.7); cx, cy = 1260 - 350 * u, 925 - 35 * u; v = lin(t, 1.7, 1.94)
            A, B, e = (884, 458, 886), (885, 532, 894), E(v)
            if v > 0: morph(A, B, e, False)
            if v < 1: q = min(1, 2 - 2 * v); tip, tail = walk(f, W1, cx, cy, 1.46, t * 24 / .82 if u < 1 else 1.7 * 24 / .82, a=min(1, t * 3) * q); hose(f, trail(al(tail), cy), 6.6, FLOOR, q if v == 0 else (1 - v))
            if v > 0: morph(A, B, e, True) if v < 1 else morph(None, 0, 0, 0); q = min(1, 2 * v); tip, tail = nozzle(f, NX + 36 - 12 * ramp(t, 1.94, 2.2), 892, a=q); hose(f, carry(al(tail)), 6.6 + 2.5 * ramp(t, 2.7, 3.5), FLOOR, q); morph(None, 0, 0, 0)
        elif go == 0:
            tip, tail = nozzle(f, NX + 24 * (1 - min(1, ang / AJ)), 892 + .8 * math.sin(2 * math.pi * ph + 1)); hose(f, carry(tail), 9.1, FLOOR); jet(f, tip, (300, 330), ph * 1.0 + t * .6 if id_ == 'c2' else ph, w, JMASK * 1.0 if 0 else np.maximum(JMASK, (xx > 700) * (xx < tip[0] + 2) * 1.0), steam=1.2)
        elif go < 1:
            q = go / .36; v = lin(t, 7.9, 8.14); x = 869 - 389 * go; y = 892 - 80 * E(q) if q < 1 else 812 + 90 * E((go - .36) / .64); M = through(y); A, B, e = (849, 532, 894), (843, 448, 890), E(v)
            if v < 1: morph(A, B, e, False); nozzle(f, NX, 892, a=min(1, 2 - 2 * v)); morph(A, B, e, True)
            tip, tail = walk(f, W1, x, y, 1.44 + .06 * abs(1 - q), 389 * go / 200 * 24, min(1, 2 * v) if v < 1 else 1, mask=M); tail = al(tail); morph(None, 0, 0, 0)
            pts = [tail, (tail[0] + 30, tail[1] + 15), (tail[0] + 62, tail[1] + 52), (tail[0] + 104, y - 26), (max(tail[0] + 176, 960), 884)] + OUTP if tail[0] > 742 else [(676, 800), (742, 812), (830, 846), (980, 884)] + OUTP; hose(f, pts, 9.1 - 1.7 * v, (through(806) if tail[0] < 742 else M) * FLOOR, min(1, .3 + v))
        else:
            tip, tail = nozzle(f, 440, 906 + .8 * math.sin(2 * math.pi * ph + 1), .41, mask=LIV); hose(f, [(676, 800), (742, 812), (830, 846), (980, 884)] + OUTP, 7.4, through(806) * FLOOR * (1 - LIV)); jet(f, tip, (176, 470), ph, (ramp(t, 10.1, 10.4) if id_ == 'c2' else 1), LIV, fat=1.1, steam=.62)
        return f
    # ── 건너뛰면: 백드래프트 ──
    TB = 5.6; tt = t if id_ == 'c3' else 99; op = 78 * ramp(tt, 1.0, 1.5); air = ramp(tt, 1.8, 2.6) * (1 - ramp(tt, 5.2, 5.6)); hot = ramp(tt, TB - .02, TB + .22); grow = ramp(tt, 4.4, 5.5)
    if hot < 1: ember(f, ph, .45 + .15 * air + 1.6 * grow); smoke(f, LIV, 800 - 40 * air - 60 * grow, 1.04, ph, warm=.9 + 1.2 * grow)
    if air > 0:      # 찬 공기: 문 아래에서 바닥을 타고 안쪽으로
        fr = ramp(tt, 1.8, 4.2); L = np.zeros((H, W), np.uint8); R = np.random.RandomState(5)
        for i in range(70):
            y0, s0, sp, ln = R.uniform(800, 965), R.rand(), R.uniform(.55, 1.), R.uniform(40, 120); u = (s0 + tt * .42 * sp) % 1; x = 960 - u * 900
            if x > 960 - 930 * fr - 40: yy_ = y0 + (820 - y0) * max(0, 1 - abs(x - 705) / 190) * .8; c = int(210 * math.sin(math.pi * u) ** .6); cv2.line(L, (int(x * 8), int(yy_ * 8)), (int((x + ln) * 8), int((yy_ + (y0 - yy_) * .2) * 8)), c, 2, cv2.LINE_AA, 3)
        band = np.clip((yy - 780) / 90, 0, 1) * np.clip((xx - (930 - 930 * fr)) / 120, 0, 1) * np.clip((980 - xx) / 200, 0, 1) * np.maximum(LIV, through(840) * (xx > 600)) * (yy < 984); a = (cv2.GaussianBlur(L, (0, 0), 1.1).astype(F) / 255 * .8 + .20 * band * (.6 + .8 * noise(ph, 2))) * air * np.maximum(LIV, through(840)); f[:] = f * (1 - a[..., None]) + F([176, 214, 240]) * a[..., None]
    FR = None
    if hot > 0:
        c_, FR, lum = fire(id_, t); b = X.tone(c_); g_ = lambda s: cv2.GaussianBlur(b, (0, 0), s); b = X.c_(b + .55 * (b - g_(3)) + .40 * (b - g_(24))); b = b * (1 - .30 * (1 - b.max(2, keepdims=True))) - .035; b = X.c_(b)[..., ::-1] * 255; m = (LIV * hot)[..., None]; f[:] = f * (1 - m) + b * m; d_ = np.zeros_like(f); d_[320:860, 688:744] = cv2.resize(b[250:790, 480:600], (56, 540), interpolation=cv2.INTER_AREA); f[:] = f * (1 - OPN[..., None] * hot) + d_ * OPN[..., None] * hot
        glow(f, 760, 430, 700, (255, 146, 58), min(.62, .17 * lum) * hot, HALL)
    elif op > 2: f[:] = f * (1 - .6 * OPN[..., None]) + F([60 + 150 * grow, 30 + 66 * grow, 14 + 8 * grow]) * .6 * OPN[..., None]; smoke(f, OPN, 700, .75 * (1 - .6 * grow), ph)
    out = ramp(tt, 1.4, 3.2)
    TK = TB + .24; kick = ramp(tt, TK, TK + .45)      # 불길이 덮는 순간 넘어진다
    # 문 뒤에 선 보조
    if op < 30: door(f, op)
    if tt < TK + .10: grip(f, op, .32)
    if op >= 30: door(f, op)
    HM_ = np.maximum(HALL, OPN)[..., None]; near = 1 - ramp(tt, TB + .75, TB + 1.35)      # 터질 때는 대원 앞까지 덮고, 그 뒤에는 천장 쪽으로만 흐른다
    def hallfire(w): lo = np.clip((640 - yy) / 170, 0, 1)[..., None]; f[:] = X.over(f[..., ::-1] / 255, FR * HM_ * (near + (1 - near) * lo) * w)[..., ::-1] * 255
    if FR is not None: hallfire(1.)
    heat = 1 + .22 * hot
    if tt < TK + .10:      # 관창수: 물도 안 쏘고 문 앞에 선 채
        go = ramp(tt, 2.0, 3.4); x, y = 932 - 112 * go, 915 - 40 * go; tip, tail = walk(f, W1, x, y, 1.48, 8 if go in (0, 1) else 8 + 112 * go / 178 * 24 * 1.07, mask=through(y)); hose(f, trail(tail, y), 6.6, FLOOR)
    if tt > TK:      # 쓰러진 대원 · 주저앉은 대원
        s = 1 - kick; q = min(1, (tt - TK) * 8); x4, y4 = 1062 - 70 * s, 742 - 30 * math.sin(math.pi * kick) * (s > 0)
        T4 = t if id_ == 'c4' else 99 if id_ == 'l4' else -1; up = ramp(T4, 2.7, 3.2); lift = ramp(T4, 4.6, 4.8); q0 = q; q = q * (1 - up)
        if q > .02: shadow(f, x4, y4 - 6, 350, .5); put(f, P4, 620, 1170, x4, y4, .315, q, None, -8 * s, lit=heat * .97)
        q = q0 * (1 - lift)
        def cover():
            if up > 0: tip, tail = nozzle(f, 872, 806 + .8 * math.sin(2 * math.pi * ph), .375, up, lit=heat); hose(f, [tail, (tail[0] + 46, tail[1] + 6), (1290, 850), (1345, 930), (1330, 1010)], 8.4, FLOOR, up); JT[:] = [tip]
        if T4 > 0: cover()
        PR = PRONE; xp, yp = 985 - 60 * s, 905 - 36 * math.sin(math.pi * kick) * (s > 0)
        if q > .02: shadow(f, xp, yp - 8, 420, .5); put(f, PR, PR.shape[1] / 2, PR.shape[0] - 40, xp, yp, .445, q, None, 10 * s, lit=heat)
        if up < 1: hose(f, [(770, 958), (880, 962), (1010, 952), (1130, 958), (1230, 974), (1290, 1010)], 6.8, FLOOR, 1 - up); put(f, NZL, 0, NZL.shape[0] / 2, 700, 956, .40, 1 - up)
        def rit():
            if T4 < 1.7 or T4 > 9.1: return
            if lift < 1:
                for x1, y1, d in ((1280, 884, 0), (905, 888, .1)): u = lin(T4, 1.7 + d, 4.2); x = 1540 - (1540 - x1) * u; walk(f, W3, x, y1 + 30, 1.5, 8 if u >= 1 else (1540 - x1) * u / 205 * 24, 1 - lift, RIGHT, lit=heat)
            if lift > 0: v = lin(T4, 5.0, 9.0); x = 1085 + 850 * v; i_ = (850 * v / 150) % 2; i_ = i_ if i_ < 1 else 2 - i_; shadow(f, x + 10, 912, 520, .45 * lift, RIGHT); put(f, CAR[int(round(i_ * 8))], 768, 958, x, 918, .49, lift, RIGHT, lit=heat)
        if T4 > 0: rit()
    amt = out * .55 + hot * 1.0
    leak(f, ph, amt, 18 if hot else 14, 1 + .8 * hot)
    if hot > 0: smoke(f, HALL, 300 + 60 * ramp(tt, TB, TB + 1.4), .93 * ramp(tt, TB, TB + 1.), ph, soft=90)
    if FR is not None and near > 0: hallfire(near)
    fl = max(0, 1 - abs(tt - TB - .06) / .16)
    if fl > 0: f[:] = 255 - (255 - f) * (1 - .55 * fl * F([1, .93, .78]))
    if id_ in ('c4', 'l4') and JT: jet(f, JT[0], (716, 446), ph + 0., ramp(t if id_ == 'c4' else 99, 3.4, 3.7), None, steam=1.1)
    if 1:
        if 0 < tt - TB < .7: d = 9 * math.exp(-(tt - TB) * 5); f[:] = cv2.warpAffine(f, F([[1, 0, d * math.sin(tt * 90)], [0, 1, d * math.cos(tt * 77)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        return f
    return f
_p = np.asarray(Image.open(S7 + 'prone.webp').convert('RGBA')); PRONE = pre(_p)[:, ::-1].copy(); _c = PRONE[..., :3]; _w = np.clip((np.minimum(_c[..., 0], _c[..., 1]) - 70) / 60, 0, 1) * (1 - np.clip((_c[..., 1] - _c[..., 0] * .93) / 14, 0, 1)) * np.clip((100 - _c[..., 0] + _c[..., 2]) / 20, 0, 1); PRONE[..., :3] *= 1 - _w[..., None] * (1 - F([.92, .75, .54])); _b = np.clip((_c[..., 2] - _c[..., 0] - 4) / 10, 0, 1) * (_c.max(-1) < 120); _g = _c.mean(-1, keepdims=True) * .72; PRONE[..., :3] = PRONE[..., :3] * (1 - _b[..., None]) + _g * _b[..., None]      # 옷 색 · 헬멧 색을 다른 대원과 맞춘다
_t = np.zeros(PRONE.shape[:2], np.uint8); cv2.ellipse(_t, (1000 - 604, 40), (142, 50), 0, 0, 360, 255, -1); _t = cv2.GaussianBlur(_t, (0, 0), 3).astype(F) / 255 * (1 - np.clip((np.minimum(PRONE[..., 0], PRONE[..., 1]) - PRONE[..., 2] * 1.6 - 14) / 30, 0, 1)); _s = PRONE[..., :3].mean(-1, keepdims=True) * F([1.0, 1.01, 1.03]) * 1.06; PRONE[..., :3] = PRONE[..., :3] * (1 - _t[..., None]) + np.minimum(_s, PRONE[..., 3:]) * _t[..., None]
_n = pre(np.asarray(Image.open(SRC + 'p1.webp').convert('RGBA'))); NZL = cv2.warpAffine(_n, cv2.getRotationMatrix2D((120, 365), 24, 1.), (260, 460))[290:440, 30:200] if 1 else 0
JT = []; RIGHT = poly([(0, 0), (1428, 0), (1428, 1080), (0, 1080)], .8); W3 = CAR = None
def rescue():
    global W3, CAR
    a = rd('w3'); W3 = CELL(a); A, B = P6, P6B; g = [cv2.cvtColor((q[..., :3] + 90 * (1 - q[..., 3:] / 255)).clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY) for q in (A, B)]; D = cv2.DISOpticalFlow_create(2); Y, X = np.mgrid[0:A.shape[0], 0:A.shape[1]].astype(F); a_, b_ = D.calc(g[0], g[1], None), D.calc(g[1], g[0], None); CAR = [cv2.remap(A, X - a_[..., 0] * k / 8 * .8, Y - a_[..., 1] * k / 8 * .8, 1) if k < 4.5 else cv2.remap(B, X - b_[..., 0] * (1 - k / 8) * .8, Y - b_[..., 1] * (1 - k / 8) * .8, 1) for k in range(9)]
if ID in ('c4',): rescue()
def frame(id_, i):
    NOW[0] = i; n = int(round(DUR[id_] * FPS)) if id_[0] == 'c' else LN; ph = ((i - n) / LN) % 1 if id_[0] == 'c' else i / LN; return scene(id_, i / FPS if id_[0] == 'c' else 99., ph)
def one_(i): return frame(ID, i).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    if TS:
        for t in TS: Image.fromarray(frame(ID, int(round(t * FPS))).clip(0, 255).astype(np.uint8)).save(OUT + '/%s-%05.2f.jpg' % (ID, t), quality=90)
        sys.exit()
    n = int(round(DUR[ID] * FPS)) if ID[0] == 'c' else LN; o = OUT + '/firstin-v-door12-' + ID
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3000k', '-bufsize', '6000k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o + '.mp4'], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    global_ = Pool(int(os.environ.get('P', 4)))
    for i, q in enumerate(global_.imap(one_, range(n))):
        p.stdin.write(q.tobytes())
        if i == 0: Image.fromarray(q).save(o + '.webp', quality=84)
    global_.terminate(); global_.join(); p.stdin.close(); p.wait(); print(ID, n, os.path.getsize(o + '.mp4') // 1024, 'KB')
