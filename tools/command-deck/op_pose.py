"""15쪽 사람 동작: 동작 그림(4×2, 자홍 바탕)과 사이 동작 그림(_m)을 오려 번갈아 놓는다(16단계) → op/mv_<이름>.npz. 발바닥 = 땅, 헬멧 = 좌우 기준. 색은 원래 인물 그림에 맞춘다."""
import os, sys, numpy as np, cv2
S = os.environ.get('OPS', '/tmp/claude-0/s/181949613437/scratchpad/op/'); F = np.float32; HT = 430
def key(a):
    a = a.astype(F); b, g, r = a[..., 0], a[..., 1], a[..., 2]; m = np.minimum(b, r) - g; al = 1 - np.clip((m - 40) / 150, 0, 1); al[m > 185] = 0; sp = np.clip(m, 0, None) * (m > 12); c = a.copy(); c[..., 0] -= sp * .95; c[..., 2] -= sp * .95; return np.clip(c, 0, 255), al
def cells(n):
    a = cv2.imread(S + f'p_{n}/out.png'); c, al = key(a); H, W = al.shape; k, lb, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); o = [[] for _ in range(8)]; R = []
    big = [i for i in range(1, k) if st[i, 4] > 4000]
    for i in range(1, k):
        if st[i, 4] < 60: continue
        cx, cy = st[i, 0] + st[i, 2] / 2, st[i, 1] + st[i, 3] / 2; o[min(3, int(cx / W * 4)) + 4 * min(1, int(cy / H * 2))].append(i)
    for L in o:
        m = np.isin(lb, L); ys, xs = np.nonzero(m); m = cv2.dilate(m.astype(np.uint8), np.ones((5, 5))); x0, x1, y0, y1 = max(0, xs.min() - 3), xs.max() + 4, max(0, ys.min() - 3), ys.max() + 4; R.append((np.dstack([c, np.full(al.shape, 255.)])[y0:y1, x0:x1] * (al * m)[y0:y1, x0:x1, None], xs, ys, x0, y0))
    return R
def tan(q): m = (q[..., 3] > 200) & (q[..., 2] > 120) & (q[..., 2] > q[..., 0] * 1.45) & (q[..., 1] > q[..., 0] * 1.1) & (q[..., 2] < q[..., 1] * 1.55) & (q[..., 2] < q[..., 0] * 2.6); return np.median(q[m][:, :3], 0)
def helm(a, xs, ys, who):      # 헬멧 가운데 x (파란 헬멧 = 파란색, 검정 = 맨 위 13%)
    if who == 'blue': m = (a[..., 3] > 200) & (a[..., 0] > a[..., 2] * 1.7) & (a[..., 0] > 90); u = np.nonzero(m)[1]; return np.percentile(u, 3) / 2 + np.percentile(u, 97) / 2, np.percentile(u, 97) - np.percentile(u, 3)
    t = ys.min() + (ys.max() - ys.min()) * .13; u = xs[(ys < t)] - xs.min() + 3; return np.median(u), 0
SPEC = dict(cmdwalk=('blue', 'cmdr'), cmdturn=('blue', 'cmdr'), offwalk=('blue', 'offi'), offtalk=('blue', 'offi'), attwalk=('blk', 'oper'), oper=('blk', 'oper'), operwalk=('blk', 'oper'), attack=('team', 'oper'))
def main(n):
    who, col = SPEC[n]; K = cells(n); Q = cells(n + '_m') if os.path.exists(S + f'p_{n}_m/out.png') else None; R = [r for p in zip(K, Q) for r in p] if Q else K; k = HT / np.median([q[2].max() - q[2].min() for q in K]); w = int(max(q[0].shape[1] for q in R) * k) + 160; h = HT + 80; T0 = tan(np.load(S + f'sp_{col}.npz')['rgba'].astype(F)); O = []; ref = None
    for i, (a, xs, ys, x0, y0) in enumerate(R):
        g = np.clip(T0 / tan(a), .8, 1.25); a = a.copy(); wt = np.clip((a[..., 2] - a[..., 0] * 1.15) / 40, 0, 1)[..., None]; hb = np.clip((a[..., 0] - a[..., 2] * 1.25) / 30, 0, 1) * (a[..., 0] > 60); hm = np.median(a[hb > .9][:, :3], 0) if who == 'blue' and (hb > .9).sum() > 200 else None; HB = F([205, 98, 28])
        if hm is not None: a[..., :3] = a[..., :3] * (1 + (np.clip(HB / hm, .3, 1.4) * F([1, 1, 1]) - 1) * hb[..., None])
        dk = np.clip((105 - a[..., :3].max(-1)) / 40, 0, 1)[..., None] * (a[..., 3:] / 255); a[..., :3] = a[..., :3] * (1 - dk) + a[..., :3].mean(-1, keepdims=True) * dk * F([1.06, 1, .98]) + 0; a[..., :3] = np.minimum(a[..., :3] * (1 + (g - 1) * wt), a[..., 3:]); gy = ys.max() - y0
        if who == 'team': cx = 0
        else: cx = helm(a, xs, ys, who)[0]
        A = lambda tx: cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), .45 / k) if k < .8 else a, F([[k, 0, tx], [0, k, h - 26 - gy * k]]), (w, h), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 255)
        if who == 'team':      # 두 사람: 뒷사람 몸통이 겹치게 좌우를 맞춘다
            f = A(60)
            if ref is None: ref = f
            else: s = lambda q: q[h // 5: h * 3 // 5, w // 2 - 60:, 3]; best = min(range(-60, 61, 3), key=lambda d: np.abs(s(ref) - s(np.roll(f, d, 1))).mean()); f = np.roll(f, best, 1)
        else: f = A(w / 2 - cx * k)
        O.append(f)
    if n == 'cmdturn': O[14], O[15] = O[15], O[14]      # 팔을 거의 든 그림이 다 든 그림보다 먼저
    O = np.stack(O).astype(np.uint8); np.savez_compressed(S + f'mv_{n}.npz', f=O, foot=np.array([w / 2, h - 26])); print(n, O.shape)
    T = [np.clip(q[..., :3].astype(F) + F([112, 100, 96]) * (1 - q[..., 3:].astype(F) / 255), 0, 255).astype(np.uint8) for q in O]; g = np.hstack(T); cv2.imwrite(S + f'mv_{n}.jpg', cv2.resize(g, None, fx=1900 / g.shape[1], fy=1900 / g.shape[1], interpolation=3), [1, 92])
if __name__ == '__main__':
    for n in sys.argv[1:]: main(n)
