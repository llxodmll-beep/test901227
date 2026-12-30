"""계산한 불 조각(투명 60장)에 잔 불꽃 결과 대비를 넣는다(2026-12-30 「처음 거실 불도 같은 결로」). detail.py <그림 폴더> <나올 폴더> <배율> [세기 1] [시험 장 …]"""
import sys, os, glob, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
F = np.float32; c_ = lambda a: np.clip(a, 0, 1)
def tile(sx, sy, seed): r = np.random.default_rng(seed).standard_normal((512, 512)).astype(F); r = cv2.GaussianBlur(np.tile(r, (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[512:1024, 512:1024]; return r / r.std()
N = [tile(16, 24, 1), tile(16, 24, 2), tile(5, 9, 3), tile(5, 9, 4), tile(3.2, 13, 5), tile(9, 34, 6)]
D, O, K = sys.argv[1], sys.argv[2], float(sys.argv[3]); G = float(sys.argv[4]) if len(sys.argv) > 4 else 1.; L = sorted(glob.glob(D + '/*.png')); n = len(L); BOX = 'mini' not in D      # 방 안 조각은 벽 · 천장 · 바닥 앞선 가까이에서 흔들지 않는다
if BOX: A_ = np.max([cv2.imread(p, -1)[..., 3] for p in L[::6]], 0); A_ = cv2.resize(A_, None, fx=K, fy=K); ED = np.clip((cv2.distanceTransform(np.pad((A_ > 4).astype(np.uint8), 1), cv2.DIST_L2, 5)[1:-1, 1:-1] - 1) / (14 * K), 0, 1).astype(F); EA = np.clip(ED * 5, 0, 1)[..., None]
def one(i):
    q = cv2.imread(L[i], -1).astype(F) / 255; q[..., :3] *= q[..., 3:]; q = cv2.resize(q, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); H, W = q.shape[:2]; y, x = np.mgrid[0:H, 0:W].astype(F); u = i / n
    s = lambda t, turns, k=1.: cv2.remap(t, ((x * k + 20 * np.sin(2 * np.pi * u)) % 512).astype(F), ((y * k + 512 * turns * u) % 512).astype(F), 1, borderMode=cv2.BORDER_WRAP)      # turns 번 돌아 제자리 → 이음매 없음
    lum = c_(q[..., 2] * 1.25 - .10) * (q[..., 2] > q[..., 0]); w = c_(cv2.GaussianBlur(lum, (0, 0), 7) * 2)
    if BOX: w = w * ED
    r = cv2.remap(q, (x + (7 * s(N[0], 3) + 3.2 * s(N[2], 4)) * G * w).astype(F), (y + (10 * s(N[1], 3) + 4.5 * s(N[3], 4)) * G * w).astype(F), 1, borderMode=cv2.BORDER_REPLICATE); r = np.clip(r, 0, 1)
    rid = .5 * (1 - 1.25 * abs(s(N[4], 4))) + .5 * (1 - 1.25 * abs(s(N[5], 3))); a = r[..., 3:]; c = r[..., :3] / np.maximum(a, 1e-3); hot = c_((c[..., 2] - c[..., 0] - .18) / .45) * c_(c[..., 2] * 1.4 - .3)      # 불인 곳(붉은 쪽)
    v = c_(c[..., 1] * .8 + .2 * c[..., 2]); e = c_((v - (.20 if 'full' in D else .12)) / .72) ** (1.45 if 'full' in D else 1.15) * (1 + .42 * G * rid); e = np.clip(e, 0, 1.15); P = F([[0, 10, 20, 54], [.30, 18, 78, 190], [.60, 30, 126, 236], [.90, 44, 172, 250], [1.15, 84, 212, 255]]); f = np.dstack([np.interp(e, P[:, 0], P[:, j]) for j in (1, 2, 3)]) / 255
    h = hot[..., None]; c = c * (1 - h) + f * h; b = cv2.GaussianBlur(c, (0, 0), 2.6); c = c_(c + .45 * (c - b)); a = c_(a * (1 - h * .55 * c_(.34 - e)[..., None] / .34)); o = np.dstack([c, a]); cv2.imwrite('%s/%03d.png' % (O, i), (o * 255).round().astype(np.uint8))
if __name__ == '__main__':
    cv2.setNumThreads(1); os.makedirs(O, exist_ok=True)
    with ProcessPoolExecutor(4) as e: list(e.map(one, [int(v) for v in sys.argv[5:]] or range(n)))
