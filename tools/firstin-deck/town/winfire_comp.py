"""불 난 창 — ③ 합성: 벽 그림 위에 계산한 불꽃 · 연기를 깊이 순서대로 겹친다. 방 안의 불은 창 구멍으로만 보이고, 창밖으로 나온 불길 · 연기는 벽 앞을 지난다.
쓰는 법: python3 winfire_comp.py <계산 폴더> <벽 폴더> <나올 폴더> [시작 끝]   → e0000.jpg …(1200×938, 120장 = 4초 이음매 없음)"""
import sys, os, glob, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from winfire3d import X0, X1, Y0, Y1, Z0, Z1, WT, HX, HZ
CAM, AIM, LENS = np.array((-1.9, -9.0, .75)), np.array((.12, 0, 1.42)), 72.0; LOOP, XF = 120, 24; cv2.setNumThreads(2)
A_, W_, O_ = sys.argv[1:4]; L = sorted(glob.glob(A_ + '/f*.npz')); os.makedirs(O_, exist_ok=True)
lin = lambda n: (cv2.imread(W_ + '/' + n + '.png').astype(np.float32) / 255) ** 2.2; AMB, LIT = lin('amb'), lin('lit'); H, W = AMB.shape[:2]; F = LENS / 36 * W
k = AIM - CAM; k = k / np.linalg.norm(k); rx = np.cross(k, (0, 0, 1)); rx /= np.linalg.norm(rx); up = np.cross(rx, k); RT = np.stack([rx, -up, k])
def pt(x, y, z): q = RT @ (np.array((x, y, z)) - CAM); return (W / 2 + F * q[0] / q[2], H / 2 + F * q[1] / q[2])
def homo(y, src): return cv2.getPerspectiveTransform(np.float32(src), np.float32([pt(X0, y, Z0), pt(X1, y, Z0), pt(X1, y, Z1), pt(X0, y, Z1)]))
def hole(y, b=1.): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.array([pt(-HX, y, 0), pt(HX, y, 0), pt(HX, y, HZ), pt(-HX, y, HZ)]) * 16))], 255, cv2.LINE_AA, 4); return m.astype(np.float32) / 255
HOLE = np.minimum(hole(0), hole(WT))
FRAME = np.zeros((H, W), np.uint8)      # 창틀 · 세로살은 방 안의 불 앞에 있다
for a, b, c, d in ((-HX - .1, HX + .1, -.1, .085), (-HX - .1, HX + .1, HZ - .085, HZ + .1), (-HX - .1, -HX + .085, 0, HZ), (HX - .085, HX + .1, 0, HZ), (-.33, -.26, 0, HZ)): cv2.fillPoly(FRAME, [np.int32(np.round(np.array([pt(a, .05, c), pt(b, .05, c), pt(b, .05, d), pt(a, .05, d)]) * 16))], 255, cv2.LINE_AA, 4)
for p in (((-1.135, .085), (-.93, .085), (-1.0, .22), (-1.135, .47)), ((-.33, .085), (-.52, .085), (-.33, .36)), ((1.135, 1.595), (1.135, 1.18), (1.04, 1.40), (.86, 1.595)), ((1.135, .085), (1.135, .30), (.98, .085)), ((-1.135, 1.595), (-1.135, 1.36), (-.98, 1.595))): cv2.fillPoly(FRAME, [np.int32(np.round(np.array([pt(x, .08, z) for x, z in p]) * 16))], 190, cv2.LINE_AA, 4)
FRAME = FRAME.astype(np.float32) / 255 * HOLE
def noise(n, s, rs): return cv2.resize(rs.rand(s, s).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)
def soot():      # 창 윗변에서 시작해 위로 퍼지며 옅어지는 그을음
    n = 600; rs = np.random.RandomState(8); v, u = np.mgrid[0:n, 0:n].astype(np.float32) / n; x, z = X0 + (X1 - X0) * u, Z0 + (Z1 - Z0) * v; f = noise(n, 9, rs) * .5 + noise(n, 26, rs) * .3 + noise(n, 70, rs) * .2; t = z - HZ; wd = 1.25 + .30 * np.clip(t, 0, 3) + (f - .5) * .9
    a = 1 / (1 + np.exp((np.abs(x - .06 * t) - wd + .12) / .13)) * np.exp(-np.clip(t, 0, 9) / 2.1) * np.clip((t + .10) / .12, 0, 1); s = np.exp(-((np.abs(x) - HX) / .16) ** 2) * np.clip((z - .35) / 1.1, 0, 1) * (z <= HZ + .05) * .75      # 옆 창틀 위쪽도
    return cv2.warpPerspective(np.clip(np.maximum(a, s) * (.72 + .7 * f), 0, .93), homo(0, [(0, 0), (n, 0), (n, n), (0, n)]), (W, H))
SOOT = soot()[..., None]; WALL = SOOT * (1 - HOLE[..., None])
def frame(i):
    q = np.load(L[i]); Y, S = q['Y'].astype(np.float32) / 255, q['S'].astype(np.float32) / 255 * 1.6; nz, ny, nx = Y.shape; h = (X1 - X0) / nx; ys = Y0 + h * (np.arange(ny) + .5)
    fire = np.clip(Y - .03, 0, 1); g = cv2.resize(fire.sum(1), (W // 8, H // 8)); pw = float(fire.sum()) * h ** 3; out = float(fire[:, ys < 0].sum()) * h ** 3; fl = .80 + .20 * np.sin(i * .9) * np.sin(i * .37 + 1) + min(.35, out * .25)
    c = AMB * (1 - .93 * WALL) + LIT * (1 - .80 * WALL) * fl * np.float32((.8, .95, 1.05)); bg = c.copy()
    s2 = np.cumsum(S[::-1], 0)[::-1] * h; lt = np.exp(-3.2 * s2)      # 위에서 드는 저녁빛
    G = np.stack([cv2.GaussianBlur(fire[:, j], (0, 0), .16 / h) for j in range(ny)], 1); G = .5 * G + .25 * (np.roll(G, 3, 1) + np.roll(G, -3, 1)); G = np.maximum(G, .7 * np.concatenate([G[:4], G[:-4]]))      # 불 가까운 연기는 밑에서 붉게 물든다
    src = [(0, 0), (nx, 0), (nx, nz), (0, nz)]; near = np.clip(Y, 0, 1)
    for j in range(ny - 1, -1, -1):
        y = ys[j]
        if 0 < y < WT and not fire[:, j].any() and S[:, j].max() < .02: continue
        e = near[:, j]; k_ = np.clip((e - .04) / .5, 0, 1) ** 1.25; hot = np.clip((e - .22) / .5, 0, 1); em = np.dstack([.02 + .06 * hot, .20 + .34 * hot, 1.0 + .15 * hot]) * (k_ * h * 17)[..., None]      # 푸른 · 초록 · 붉은
        o = 1 - np.exp(-(S[:, j] * 12 + e * 2.2) * h); L_ = lt[:, j]; gl = np.clip(G[:, j] * 2.2, 0, 1.2); sc = np.float32((.013, .010, .011)) + L_[..., None] * np.float32((.070, .056, .062)) * (.25 if y > 0 else 1) + gl[..., None] * np.float32((.006, .050, .22))
        p = np.dstack([sc * o[..., None] + em, o]).astype(np.float32); M = homo(y, src); T = np.float32([[1, 0, .5], [0, 1, .5], [0, 0, 1]]); r = cv2.warpPerspective(p, M @ T, (W, H), flags=cv2.INTER_LINEAR)
        if y > 0: r *= HOLE[..., None]
        if j + 1 < ny and ys[j + 1] > .05 >= y: c = c * (1 - FRAME[..., None]) + bg * .8 * FRAME[..., None]      # 창틀을 불 앞에 다시 세운다
        c = c * (1 - r[..., 3:]) + r[..., :3]
    b = cv2.GaussianBlur(cv2.resize(np.clip(c - .55, 0, 1.6), (W // 4, H // 4)), (0, 0), 9 * W / 1200); c += cv2.resize(b, (W, H)) * np.float32((.10, .16, .30))
    c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); c = np.clip(c, 0, 1) ** (1 / 2.2); g = c.mean(2, keepdims=True); return np.clip(g + (c - g) * 1.12, 0, 1) * 255
if __name__ == '__main__':
    a, b = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, LOOP)
    for q in range(a, b):
        c = frame(q + XF) if len(L) >= LOOP + XF else frame(q)
        if len(L) >= LOOP + XF and q >= LOOP - XF: u = (q - LOOP + XF + 1) / (XF + 1); u = u * u * (3 - 2 * u); c = c * (1 - u) + frame(q + XF - LOOP) * u
        cv2.imwrite('%s/e%04d.jpg' % (O_, q), c.astype(np.uint8), [1, 95])
