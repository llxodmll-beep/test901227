"""26쪽 드론 한 바퀴 영상에서 옥상 구조대상자를 지운다(2026-12-28 검사 대비 — 40쪽에서 처음 발견하는 사람이 26쪽에 이미 보이던 것).
비행 길(town/orbpath.py)로 그 사람이 놓인 자리를 장마다 셈하고, 사람 없이 3D 로 다시 그린 배경(town/roofbg.py)을 자리 · 색을 맞춰 그 모양만 메운다. 번진 자국이 남지 않는다.
    from r81_noroof import wipe;  wipe(그림(BGR), 배경 폴더, 각도 또는 None, 초 또는 None) → 그림"""
import os, sys, math, glob, json, numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_ + '/../town'); import orbpath as O
MAN = cv2.imread(H_ + '/../../../taestep/media/firstin-s-roofman2.png', -1); AL = (MAN[..., 3] > 20).astype(np.uint8) * 255
P0 = np.array([-2.8, -2.0, 12.06]); HM = 1.9; WM = HM * MAN.shape[1] / MAN.shape[0]; IDX = {}


def sec(g):
    lo, hi = 0, O.TOTAL
    for _ in range(40): lo, hi = ((lo + hi) / 2, hi) if O.deg((lo + hi) / 2) < g else (lo, (lo + hi) / 2)
    return lo


def view(t, W, H):
    p = np.array(O.cam(t)[0]); f = np.array([0, -.4, 5.0]) - p; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f)
    return p, lambda q: (lambda v: (W / 2 + (v @ r) / (v @ f) * 28 / 36 * W, H / 2 - (v @ u) / (v @ f) * 28 / 36 * W))(np.array(q) - p)


def quad(t, W, H):
    p, pj = view(t, W, H); a = math.atan2(p[1] - P0[1], p[0] - P0[0]) + math.pi / 2; e = np.array([math.cos(a), math.sin(a), 0]); L = P0 - e * WM / 2; R = P0 + e * WM / 2; z = np.array([0, 0, HM])
    return np.float32([pj(L), pj(R), pj(R + z), pj(L + z)])


def wipe(im, D, g=None, t=None):
    if D not in IDX: IDX[D] = sorted((float(os.path.basename(f)[1:-4]), f) for f in glob.glob(D + '/b*.jpg'))
    H, W = im.shape[:2]; t = sec(g) if t is None else min(t, O.TOTAL); g = O.deg(t) if g is None else g; h, w = AL.shape; q = quad(t, W, H)
    m = cv2.warpPerspective(AL, cv2.getPerspectiveTransform(np.float32([[0, h], [w, h], [w, 0], [0, 0]]), q), (W, H)); k = max(3, round(W / 300)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
    bg, f = min(IDX[D], key=lambda x: abs(x[0] - g)); b = cv2.imread(f); X0, X1, Y0, Y1 = json.load(open(f[:-4] + '.json')); x0, x1, y0, y1 = [round(v) for v in (X0 * W, X1 * W, (1 - Y1) * H, (1 - Y0) * H)]; full = cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA); have = np.zeros((H, W), np.uint8); have[y0 + 3:y1 - 3, x0 + 3:x1 - 3] = 255
    A = cv2.getPerspectiveTransform(quad(sec(bg), W, H), q)[:2, :].copy(); s = np.eye(2, 3, dtype=np.float32); s[:, 2] = q.mean(0) - quad(sec(bg), W, H).mean(0)      # 가장 가까운 각도의 배경을 이 장의 자리로
    ys, xs = np.where(m); p = round(W / 24); a0, a1, c0, c1 = max(0, ys.min() - p), min(H, ys.max() + p), max(0, xs.min() - p), min(W, xs.max() + p); c = im[a0:a1, c0:c1]; mc = m[a0:a1, c0:c1]
    s[:, 2] = -s[:, 2]; T = np.float32([[1, 0, c0 + s[0, 2]], [0, 1, a0 + s[1, 2]]]); size = (c1 - c0, a1 - a0); fl = cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP
    G = lambda x: cv2.GaussianBlur(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
    try: _, T2 = cv2.findTransformECC(G(c), G(full), T.copy(), cv2.MOTION_AFFINE, (3, 60, 1e-5), 255 - mc, 3); T = T2 if abs(T2 - T)[:, 2].max() < W / 60 else T
    except cv2.error: pass
    o = cv2.warpAffine(full, T, size, flags=fl).astype(float); ok = (cv2.warpAffine(have, T, size, flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP) > 0) & (mc == 0)
    d = c.astype(float) - o; near = ok & (cv2.dilate(mc, np.ones((9, 9), np.uint8)) > 0)
    if near.any() and (d.mean(2)[near] < -22).mean() > .3:      # 연기가 앞을 덮은 장: 배경을 비추지 않고 연기 결로 잇는다(이미 안 보이면 그대로)
        hv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); col = (cv2.erode(mc, np.ones((3, 3), np.uint8)) > 0) & (hv[..., 1] > 60) & (hv[..., 2] > 45)
        if col.mean() / max(1e-6, (mc > 0).mean()) < .03: return im
        o = cv2.inpaint(c, mc, 7, cv2.INPAINT_TELEA).astype(float); o = cv2.GaussianBlur(o, (0, 0), W / 500); al = cv2.GaussianBlur(mc, (0, 0), 2)[..., None] / 255.; im = im.copy(); im[a0:a1, c0:c1] = np.clip(o * al + c * (1 - al), 0, 255).astype(np.uint8); return im
    thin = near.any() and (d.mean(2)[near] < -9).mean() > .25      # 옅은 연기 뒤: 가까운 둘레의 어두워진 만큼을 그대로 이어 준다
    far = np.abs(d - np.median(d[near if thin else ok], 0)).max(2) > (55 if thin else 30); wt = (ok & ~far).astype(float); sg = W / (150 if thin else 60); n = cv2.GaussianBlur(wt, (0, 0), sg) + 1e-4; corr = np.dstack([cv2.GaussianBlur(d[..., i] * wt, (0, 0), sg) / n for i in range(3)]); o += corr      # 둘레와의 색 차이를 안쪽까지 부드럽게 이어 준다
    fr = (d.mean(2)[near] < -16).mean() if near.any() else 0; mix = min(1, fr / .3)      # 연기가 걷히는 몇 장은 두 방법을 섞어 툭 튀지 않게
    if mix > .1: o = o * (1 - mix) + cv2.GaussianBlur(cv2.inpaint(c, mc, 7, cv2.INPAINT_TELEA), (0, 0), W / 500).astype(float) * mix
    al = cv2.GaussianBlur(mc, (0, 0), 1.1)[..., None] / 255.; im = im.copy(); im[a0:a1, c0:c1] = np.clip(o * al + c * (1 - al), 0, 255).astype(np.uint8); return im


def one(a):
    f, D, o, g, t = a; cv2.setNumThreads(1); im = wipe(cv2.imread(f), D, g, t); cv2.imwrite(o, im, [cv2.IMWRITE_WEBP_QUALITY, 84] if o.endswith('webp') else [1, 96])


if __name__ == '__main__':      # python3 r81_noroof.py <그림 폴더(장 순서)> <배경 폴더> <나올 폴더> <각도 목록.json | 30(초당 장 수)>
    from concurrent.futures import ProcessPoolExecutor
    I, D, OUT, K = sys.argv[1:5]; F = sorted(glob.glob(I + '/*.*')); os.makedirs(OUT, exist_ok=True); A = json.load(open(K)) if K.endswith('.json') else None; x = F[0][F[0].rindex('.'):]
    J = [(f, D, '%s/d%07.2f%s' % (OUT, A[i], x) if A else OUT + '/' + os.path.basename(f), A[i] % 360 if A else None, None if A else i / float(K)) for i, f in enumerate(F)]
    with ProcessPoolExecutor(3) as ex: list(ex.map(one, J, chunksize=4)); print(len(J), '장')
