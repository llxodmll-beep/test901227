"""28쪽: 걷는 네 사람(안내 대원 · 작업자 · 남 · 여). 그린 열여섯 자세 사이를 움직임 따라 이어 붙여(광학 흐름) 한 주기 32단계로 만든다 → z8/walk_<이름>.npz, 디딘 발 사이 거리(보폭)도 잰다."""
import cv2, numpy as np, sys
S = '/tmp/claude-0/s/181949613437/scratchpad/z8/'; F = np.float32; M = 2; NM = ('guide', 'worker', 'man', 'woman')
def cut(f):
    a = F(cv2.imread(f)); b, g, r = a[..., 0].copy(), a[..., 1], a[..., 2].copy(); mn = np.minimum(r, b) - g; al = cv2.GaussianBlur(cv2.erode(1 - np.clip((mn - 40) / 130, 0, 1), np.ones((3, 3))), (0, 0), .7); sp = np.maximum(mn, 0) * (mn > 12); k = (1 - al > .02) | (cv2.erode(F(al), np.ones((5, 5))) < .98); a[..., 0] -= sp * k; a[..., 2] -= sp * .6 * k
    n, L, st, _ = cv2.connectedComponentsWithStats(np.uint8(al > .5)); I = sorted([i for i in range(1, n) if st[i][4] > 12000], key=lambda i: st[i][0]); assert len(I) == 4, (f, len(I)); B = max(st[i][1] + st[i][3] for i in I); o = []
    for i in I:
        x, y, w, h = st[i][:4]; q = cv2.dilate(np.uint8(L == i), np.ones((7, 7))); hd = L[y:y + int(h * .13), x:x + w] == i; tr = L[y + int(h * .26):y + int(h * .42), x:x + w] == i; cx = x + (.5 * np.average(np.arange(w), weights=hd.sum(0)) + .5 * np.average(np.arange(w), weights=tr.sum(0)))      # 머리 · 몸통 가운데
        c = np.zeros((900, 560, 4), F); m = (al * q)[..., None]; z = np.dstack([np.clip(a, 0, 255) * m, 255 * m]); T = np.float64([[1, 0, 280 - cx], [0, 1, 880 - (y + h)]]); o.append((cv2.warpAffine(z, T, (560, 900), flags=cv2.INTER_CUBIC).clip(0, 255), h))
    return o
def mid(a, b, n):
    g = lambda q: np.uint8(np.clip(cv2.cvtColor(q[..., :3] + (255 - q[..., 3:]) * .5, cv2.COLOR_BGR2GRAY), 0, 255)); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); f, r = d.calc(g(a), g(b), None), d.calc(g(b), g(a), None); Y, X = np.mgrid[0:900, 0:560].astype(F); o = []
    for j in range(1, n):
        t = j / n; p = cv2.remap(a, X - t * f[..., 0], Y - t * f[..., 1], cv2.INTER_LINEAR); q = cv2.remap(b, X - (1 - t) * r[..., 0], Y - (1 - t) * r[..., 1], cv2.INTER_LINEAR); e = np.clip((t - .5) * 2.2 + .5, 0, 1); o.append(p * (1 - e) + q * e)
    return o
if __name__ == '__main__':
    V = []
    for n in sys.argv[1:] or NM:
        R = [cut(S + f'w_{n}{k}.png') for k in 'AB'] + [cut(S + f'{n}{k}/out.png') for k in 'CD']; h = np.median([q[1] for r in R[:2] for q in r]); G = []
        for r in R:      # 장마다 조금 다른 키를 맞춘다(발바닥 줄 기준)
            k = h / np.median([q[1] for q in r]); G.append([cv2.warpAffine(q[0], np.float64([[k, 0, 280 * (1 - k)], [0, k, 880 * (1 - k)]]), (560, 900), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 255) for q in r])
        A, B, C_, D_ = G; P = [q for k in range(4) for q in (A[k], C_[k], B[k], D_[k])]; N = len(P)
        Ht = [float(np.where(q[..., 3].max(1) > 128)[0][0]) for q in P]; Hs = [float(np.mean([Ht[(i + d) % N] for d in (-2, -1, 0, 1, 2)])) for i in range(N)]      # 머리 높이가 튀지 않게 고른다
        P = [cv2.warpAffine(q, np.float64([[1, 0, 0], [0, (880 - b) / (880 - a), 880 * (1 - (880 - b) / (880 - a))]]), (560, 900), flags=cv2.INTER_LINEAR) for q, a, b in zip(P, Ht, Hs)]; Q = []; print(n, h)
        for k in range(N): Q.append(P[k]); Q += mid(P[k], P[(k + 1) % N], M)
        ft = P[0][855:880, :, 3].max(0) > 128; x = np.where(ft)[0]; step = float(x.max() - x.min()); print('  발 벌림', step); np.savez(S + f'walk_{n}.npz', Q=np.uint8(np.clip(Q, 0, 255)), h=h, step=step)
        V.append(np.hstack([cv2.resize(q[..., :3] + (255 - q[..., 3:]) * F([.35, .3, .3]), (118, 190)) for q in Q[:16]]))
    cv2.imwrite(S + '../out/k.jpg', np.vstack(V))
