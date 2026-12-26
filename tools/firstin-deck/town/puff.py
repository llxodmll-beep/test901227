"""입체 연기(2026-12-26 사용자 요청 「방면 돌고 A방면 돌아올 때 연기가 부자연스러워」): 3층 창에서 피어오르는 연기 덩어리 수십 개를 실제 자리(x, y, z)에 놓고 카메라마다 다시 그린다.
예전 연기는 카메라를 따라 도는 판 한 장이라 벽에 세로로 잘리고 창에서 떨어져 보였다. 여기서는 town.py 가 남긴 깊이(npz)로 건물 뒤로 가려지는 곳을 부드럽게 지운다.
연기 길: 창 오른쪽 위 → 벽에서 떨어져 앞으로 → 위로. 4층 구조대상자(x -3.1 ~ -1.9)를 가리지 않는다."""
import math
import numpy as np
RATE, LIFE = 11.0, 7.4
def path(a):
    """나이(초) → 가운데 자리와 반지름"""
    return (-2.65 + 2.5 * (1 - math.exp(-a / .40)) + .42 * a, -4.85 - .75 * (1 - math.exp(-a / .45)) - .34 * a, 8.5 + 2.55 * (a - .26 * (1 - math.exp(-a / .26))) - .07 * a * a), .42 + .53 * a ** .86
def tube(): return [path(LIFE * i / 8) for i in range(9)]
def _noise(n, k, rs):      # 이어지는 3차원 잡음
    import cv2; g = rs.rand(k, k, k).astype(np.float32); o = np.stack([cv2.resize(g[i], (n, n), interpolation=cv2.INTER_CUBIC) for i in range(k)]); return np.stack([cv2.resize(o[:, i], (n, n), interpolation=cv2.INTER_CUBIC) for i in range(n)], 1)
_SP = None
def sprites(m=14, n=112):
    """뭉게뭉게한 덩어리 그림 m 장: 불투명도 · 위에서 받는 저녁빛 · 아래에서 받는 불빛"""
    global _SP
    if _SP is not None: return _SP
    rs = np.random.RandomState(5); g = np.linspace(-1, 1, n, dtype=np.float32); z, y, x = np.meshgrid(g, g, g, indexing='ij'); out = []
    for i in range(m):
        q = rs.uniform(.82, 1.12, 2); rr = np.sqrt((x * q[0]) ** 2 + (y * q[1]) ** 2 + z * z); f = (_noise(n, 5, rs) * .50 + _noise(n, 10, rs) * .27 + _noise(n, 21, rs) * .15 + _noise(n, 42, rs) * .08)
        d = np.clip((.74 - rr) * 2.1 + (f - .5) * 3.0, 0, 1) * np.clip((.98 - rr) * 6, 0, 1); d = d * d * (3 - 2 * d) * (11 / n * 1.0)
        up = np.exp(-np.cumsum(d, 1) * .85 - np.cumsum(d, 0) * .22); dn = np.exp(-np.cumsum(d[:, ::-1], 1)[:, ::-1] * .9)      # 위(왼쪽 앞)에서 드는 빛 · 아래에서 드는 불빛
        T = np.exp(-np.cumsum(d, 0) * 1.5); w = np.concatenate([np.ones((1, n, n), np.float32), T[:-1]]) - T; out.append(np.dstack([w.sum(0), (w * up).sum(0), (w * dn).sum(0)]).astype(np.float32))
    _SP = out; return out
def add(bgr, z, loc, rot, lens, t, dens=1.0):
    """bgr(uint8) 위에 t 초의 연기를 얹는다. z = 깊이(같은 크기), rot = 카메라 회전 행렬, lens = mm(센서 36)"""
    import cv2
    sp = sprites(); H, W = bgr.shape[:2]; loc, rot = np.array(loc), np.array(rot); F = lens / 36 * W; L = []
    for i in range(int(math.floor((t - LIFE) * RATE)) + 1, int(math.floor(t * RATE)) + 1):
        a = t - i / RATE; rs = np.random.RandomState((i * 7919 + 13) % 99991); j = rs.uniform(-1, 1, 8); (x, y, h), r = path(a); w = .16 + .30 * a
        x += j[0] * (.34 + 1.05 * math.exp(-a / .4)) + w * .62 * math.sin(.9 * a + j[1] * 3.1); y += min(0, j[2] * .25) - .12 + w * .30 * math.sin(.8 * a + j[3] * 3.1); h += j[4] * .35 * min(1, a / .8); r *= 1 + .22 * j[5]
        v = (np.array([x, y, h]) - loc) @ rot; dz = -v[2]
        if dz < 2: continue
        al = min(1, a / .14) * (1 - max(0, a / LIFE - .52) / .48) ** 1.25 * .93 * dens; L.append((dz, W / 2 + v[0] / dz * F, H / 2 - v[1] / dz * F, r * 1.28 / dz * F, al, a, i, j))
    for i in range(int(math.floor((t - 1.1) * 13)) + 1, int(math.floor(t * 13)) + 1):      # 창 윗변에서 새어 나와 처마를 타고 오른쪽으로 흐르는 얇은 연기 — 불길과 큰 연기를 잇는다
        a = t - i / 13; j = np.random.RandomState((i * 6007 + 5) % 99991).uniform(-1, 1, 8); q = a / 1.1; x = -2.95 + 1.15 * j[0] + 1.5 * q ** 1.4; h = 8.15 + .12 * j[1] + .55 * q; v = (np.array([x, -4.95 - .35 * q, h]) - loc) @ rot; dz = -v[2]
        if dz > 2: L.append((dz, W / 2 + v[0] / dz * F, H / 2 - v[1] / dz * F, (.42 + .34 * q) * 1.28 / dz * F, min(1, a / .15) * (1 - q ** 3) * .72 * dens, a * .8, i + 5, j))
    C = np.zeros((H, W, 3), np.float32); A = np.zeros((H, W), np.float32)
    for dz, X, Y, R, al, a, i, j in sorted(L, reverse=True, key=lambda q: q[0]):
        x0, x1, y0, y1 = max(0, int(X - R * 1.45)), min(W, int(X + R * 1.45) + 1), max(0, int(Y - R * 1.45)), min(H, int(Y + R * 1.45) + 1)
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        s = sp[i % len(sp)]; n = s.shape[0]; M = cv2.getRotationMatrix2D((n / 2, n / 2), 38 * j[6] + 9 * j[7] * a, 2 * R / n); M[0, 2] += X - n / 2 - x0; M[1, 2] += Y - n / 2 - y0
        q = cv2.warpAffine(s, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); g = R * 1.28 ** -1 / F * dz; so = np.clip((z[y0:y1, x0:x1] - dz + .30 * g) / (.75 * g), 0, 1); k = al * so * (.97 if j[5] < .6 else .8); o = q[..., 0] * k
        warm = math.exp(-a / .55); c = q[..., 0:1] * np.float32((21, 18, 19)) + q[..., 1:2] * np.float32((84, 74, 76)) + q[..., 2:3] * np.float32((16, 62, 150)) * (.95 * warm + .05 * math.exp(-a / 2)); c *= k[..., None]
        C[y0:y1, x0:x1] = C[y0:y1, x0:x1] * (1 - o[..., None]) + c; A[y0:y1, x0:x1] = A[y0:y1, x0:x1] * (1 - o) + o
    return np.clip(bgr * (1 - A[..., None]) + C, 0, 255).astype(np.uint8)
def soot(bgr, z, loc, rot, lens):
    """창 위 벽의 그을음(벽에 붙어 카메라와 함께 바르게 기운다)"""
    import cv2
    H, W = bgr.shape[:2]; loc, rot = np.array(loc), np.array(rot); F = lens / 36 * W; n = 160; rs = np.random.RandomState(3); f = _noise(n, 7, rs)[60] * .6 + _noise(n, 18, rs)[60] * .4; v, u = np.mgrid[0:1:n * 1j, 0:1:n * 1j]
    c = .40 + .22 * (1 - v); wd = .42 + .16 * (1 - v); a = np.clip(1 - np.abs(u - c) / wd, 0, 1) ** .8 * np.clip(v * 1.5, 0, 1) ** 1.1 * np.clip(.35 + 1.25 * f, 0, 1) * .80; a *= np.clip((1 - v) * 14, 0, 1)
    X, Z = -5.0 + 5.9 * u, 13.0 - 4.65 * v; w_ = np.clip(np.minimum(np.minimum(X + 4.15, -1.75 - X), np.minimum(Z - 9.3, 11.1 - Z)) / .12, 0, 1); a *= 1 - .8 * w_      # 4층 구조대상자 창은 가리지 않는다
    P = []
    for x, h in ((-5.0, 13.0), (.9, 13.0), (.9, 8.35), (-5.0, 8.35)):
        q = (np.array([x, -4.5, h]) - loc) @ rot
        if q[2] > -1: return bgr
        P.append((W / 2 - q[0] / q[2] * F, H / 2 + q[1] / q[2] * F, -q[2]))
    if (loc[1] > -5.5): return bgr
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (n, 0), (n, n), (0, n)]), np.float32([q[:2] for q in P])); m = cv2.warpPerspective(a.astype(np.float32), M, (W, H)); dz = cv2.warpPerspective(np.full((n, n), 1, np.float32), M, (W, H))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.dstack([(xx - W / 2) / F, -(yy - H / 2) / F, -np.ones((H, W), np.float32)]) @ rot.T; dep = (-4.5 - loc[1]) / np.where(np.abs(d[..., 1]) < 1e-4, 1e-4, d[..., 1]); m *= np.clip(1.4 - np.abs(z - dep) / .5, 0, 1) * (dz > 0); m = cv2.GaussianBlur(m, (0, 0), .8)
    return np.clip(bgr * (1 - m[..., None] * np.float32((.80, .86, .88))), 0, 255).astype(np.uint8)
def merge(old, new, b):
    """예전 장(old)에서 다시 그린 네모(new, 연기 없음)만 가장자리를 풀어 바꿔 넣는다"""
    H, W = old.shape[:2]; x0, x1, y0, y1 = b[0] * W, b[1] * W, (1 - b[3]) * H, (1 - b[2]) * H; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); e = 14.0
    m = lambda d, on: np.clip((d - 3) / e, 0, 1) if on else np.ones_like(d); k = m(xx - x0, x0 > 1) * m(x1 - xx, x1 < W - 1) * m(yy - y0, y0 > 1) * m(y1 - yy, y1 < H - 1); return (old * (1 - k[..., None]) + new * k[..., None]).astype(np.uint8)
