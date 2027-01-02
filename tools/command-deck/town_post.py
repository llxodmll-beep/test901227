"""town_street.py 가 비워 둔 하늘에 노을 · 구름 · 검은 연기를 깔고 빛깔을 맞춘다. sky(J, W, H) 는 카메라 방향대로 하늘을 계산하므로 어느 구도에서도 자리가 맞는다"""
import numpy as np, cv2, json, math
hx = lambda h: np.float32([int(h[i:i + 2], 16) for i in (0, 2, 4)])
RAMP = [(-1, 'F0A08A'), (0.0, 'F5A58C'), (.05, 'E98F96'), (.13, 'B97FB0'), (.24, '8468AE'), (.42, '57509C'), (1, '33346F')]
def _noise(sd=3, n=1024):
    r = np.random.RandomState(sd); a = np.zeros((n // 2, n), np.float32)
    for k, w in ((4, 1), (8, .6), (16, .35), (32, .2), (64, .1)): q = r.rand(k // 2 + 1, k).astype(np.float32); q = np.concatenate([q, q[:, :1]], 1); a += w * cv2.resize(q, (n, n // 2), interpolation=cv2.INTER_CUBIC)
    return (a - a.min()) / (a.max() - a.min())
NZ = _noise()
def dirs(J, W, H):
    R = np.array(J['rot'], np.float32); f = J['lens'] / 36 * W; x = (np.arange(W) + .5 - W / 2) / f; y = -(np.arange(H) + .5 - H / 2) / f + J['sh'] * 36 / J['lens']; X, Y = np.meshgrid(x, y); d = np.stack([X, Y, -np.ones_like(X)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True); return d @ R.T
def shade(d):
    z = d[..., 2]; c = np.stack([np.interp(z, [a for a, _ in RAMP], [hx(h)[k] for _, h in RAMP]) for k in range(3)], -1)
    az = np.arctan2(d[..., 1], d[..., 0]); u = (az / (2 * math.pi) % 1) * 1023; v = np.clip(z * 2.6, 0, .98) * 511; n = cv2.remap(NZ, u.astype(np.float32), (v * 1.0).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    k = np.clip((n - .50) / .22, 0, 1); k = k * k * (3 - 2 * k) * np.clip((z - .03) / .08, 0, 1) * np.clip((.55 - z) / .3, 0, 1) * .42; w = np.clip(1 - z / .28, 0, 1)[..., None]; cc = np.float32([255, 176, 150]) * w + np.float32([136, 112, 176]) * (1 - w); return c * (1 - k[..., None]) + cc * k[..., None]
def project(J, W, H, p):      # 카메라 기준 방향 벡터 → 화면
    R = np.array(J['rot']); q = R.T @ np.array(p, float); f = J['lens'] / 36 * W; return W / 2 + f * q[0] / -q[2], H / 2 - f * q[1] / -q[2] + J['sh'] * W, f / -q[2]
def put(o, P, x, y, w):      # 연기 조각(RGBA, 밑동 가운데가 x, y) 을 너비 w 로 얹는다. 미리 곱한 알파
    s = w / P.shape[1]; M = np.float32([[s, 0, x - w / 2], [0, s, y - P.shape[0] * s]]); q = cv2.warpAffine(P, M, (o.shape[1], o.shape[0]), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); return o * (1 - q[..., 3:]) + q[..., :3]
def grade(o, sat=1.20, con=1.10):
    g = o.mean(-1, keepdims=True); o = g + (o - g) * sat; o = o / 255; o = np.clip(o, 0, 1); o = o + (con - 1) * (o - .42) * 4 * o * (1 - o); return np.clip(o, 0, 1) * 255
def load(p):      # 연기 한 장: 꼭대기를 들쭉날쭉 흩어지게 하고 미리 곱한 알파로
    P = cv2.imread(p, -1)[..., [2, 1, 0, 3]].astype(np.float32); h, w = P.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); n = cv2.remap(NZ, xx * .30, yy * .30, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP) * .6 + cv2.remap(NZ, (xx * .8) % 1023, (yy * .8) % 511, cv2.INTER_LINEAR) * .4; c = np.abs(xx - w * .52) / (w * .4); k = np.clip((yy - 40 - 300 * np.clip(n - .25, 0, 1) - 130 * c * c) / 150, 0, 1); k = k * k * (3 - 2 * k); al = P[..., 3:] / 255 * k[..., None]; u = np.clip(yy / h, 0, 1)[..., None]; al = al * (.46 + .5 * u ** .7); col = P[..., :3] * .62 + np.float32([118, 104, 122]) * .38 * (1 - .55 * u); return np.dstack([col * al, al])      # 공장 한 동 화재에 맞게(2027-01-03 「국가소방동원령 수준」): 위로 갈수록 옅고 하늘이 비친다
def equirect(p, W=4096):
    """블렌더 환경 그림: 모든 방향의 하늘을 한 장으로"""
    H = W // 2; u = (np.arange(W) + .5) / W; v = (np.arange(H) + .5) / H; a = (u - .5) * 2 * math.pi; e = (.5 - v) * math.pi; A, E_ = np.meshgrid(a, e); d = np.stack([-np.cos(E_) * np.cos(A), np.cos(E_) * np.sin(A), np.sin(E_)], -1).astype(np.float32); im = shade(d); n = W // 12; k = (np.arange(n) / n)[None, :, None]; k = k * k * (3 - 2 * k); im[:, :n] = im[:, :n] * (.5 + k / 2) + im[:, ::-1][:, :n] * (.5 - k / 2); im[:, -n:] = im[:, :n][:, ::-1] * (.5 - k[:, ::-1] / 2) + im[:, -n:] * (.5 + k[:, ::-1] / 2); cv2.imwrite(p, im[..., ::-1].clip(0, 255).astype(np.uint8))
SD = None      # 먼 산 세로 선의 방향(desc 0장에서 잰 자리)
def seam(o, J, fp, W, H):      # 먼 산의 세로 선: 양쪽 밝기 차를 재서 60px 에 걸쳐 풀어 준다
    global SD
    if SD is None:
        J0 = json.load(open(fp[:fp.rindex('/') + 1] + 'desc_0000.json')); f0 = J0['lens'] / 36 * 1092; d = np.array([(629.5 - 546) / f0, -(125 - 405) / f0, -1.]); SD = np.array(J0['rot']) @ d; SD /= np.linalg.norm(SD)
    q = np.array(J['rot']).T @ SD
    if q[2] > -.2: return o
    x, y, _ = project(J, W, H, SD); x0, y0 = int(round(x)), int(round(y))
    if not (80 < x0 < W - 80 and 0 < y0 < H + 20): return o
    m = cv2.imread(fp[:-4] + '_m.png', 0); ya, yb = max(0, y0 - 80), min(H, y0 + 30); S = o[ya:yb]; hill = (m[ya:yb] > 200) & (S[..., 2] > S[..., 1] * .97) & (S.mean(-1) > 45) & (S.mean(-1) < 150)
    best = None
    for c in range(x0 - 6, x0 + 7):      # 선의 정확한 칸
        ok = hill[:, c - 7:c + 7].all(1)
        if ok.sum() < 6: continue
        L_, R_ = S[ok, c - 7:c - 1].mean((0, 1)), S[ok, c + 1:c + 7].mean((0, 1)); g = abs(float((L_ - R_).mean()))
        if best is None or g > best[0]: best = (g, c, L_, R_)
    if best is None or best[0] < .8 or best[0] > 14: return o
    _, c, L_, R_ = best; M = (L_ + R_) / 2; xx = np.arange(W) - c + .5; w = np.clip(1 - np.abs(xx) / 60, 0, 1); w = w * w * (3 - 2 * w); G = np.where(xx[:, None] < 0, M / L_, M / R_); G = 1 + (G - 1) * w[:, None]; S2 = S * np.where(hill[..., None], G[None], 1); n = 2; u = ((np.arange(-n, n + 1) + n + .5) / (2 * n + 1))[None, :, None]; fill = S2[:, c - n - 1:c - n] * (1 - u) + S2[:, c + n + 1:c + n + 2] * u; k = hill[:, c - n - 1:c + n + 2].all(1)      # 경계의 가는 선은 양옆 색으로 잇는다
    S2[k, c - n:c + n + 1] = fill[k]; o = o.copy(); o[ya:yb] = S2; return o
def comp(fp, P=None, k=1.0, base=(150, 10, 0), pre=None):
    o = cv2.imread(fp)[..., ::-1].astype(np.float32); J = json.load(open(fp[:-3] + 'json')); H, W = o.shape[:2]
    o = seam(o, J, fp, W, H)
    if P is not None:
        m = cv2.GaussianBlur(cv2.imread(fp[:-4] + '_m.png', 0).astype(np.float32) / 255, (0, 0), .7)[..., None]; x, y, f = project(J, W, H, base); o = o * (1 - m) + put(o, P, x, y, f * 46 * k) * m
    return grade(o), J
