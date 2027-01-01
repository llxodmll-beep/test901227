"""위에서 본 장면의 앉은 구조대 두 명: 새 헬멧 그림(x7/kn1, 분홍 바탕)을 따서 예전 자리 · 크기에 놓는다 → x7/kn2.png"""
import cv2, numpy as np
S = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32; P = F(cv2.imread(S + 'x6/plate/out.png')); A = F(cv2.imread(S + 'x7/kn1/out.png')); b, g, r = A[..., 0], A[..., 1], A[..., 2]
mn = np.minimum(r, b) - g; al = cv2.GaussianBlur(cv2.erode(1 - np.clip((mn - 40) / 130, 0, 1), np.ones((3, 3))), (0, 0), .8); sp = np.maximum(mn, 0) * (mn > 12); A[..., 0] -= sp; A[..., 2] -= sp * .6
n, L, st, _ = cv2.connectedComponentsWithStats(np.uint8(al > .5)); I = sorted([i for i in range(1, n) if st[i][4] > 6000], key=lambda i: st[i][0]); print([st[i][:4].tolist() for i in I]); k = 1448 / 900; H, W = P.shape[:2]
for i, (x0, x1, y0, y1) in zip(I[-2:], ((356, 409, 123, 196), (417, 467, 135, 207))):
    x, y, w, h = st[i][:4]; s = (y1 - y0) * k / h; cx, by = (x0 + x1) / 2 * k, y1 * k; M = np.float64([[s, 0, cx - s * (x + w / 2)], [0, s, by - s * (y + h)]]); m = al * cv2.dilate(np.uint8(L == i), np.ones((5, 5))); q = np.dstack([A * m[..., None], m * 255]); q = cv2.GaussianBlur(q, (0, 0), .45 / s * .8)
    t = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LINEAR); gy, gx = np.mgrid[0:H, 0:W].astype(F); P *= (1 - .5 * np.exp(-((gx - cx) / (.45 * w * s)) ** 2 - ((gy - by + 6) / 9) ** 2))[..., None]; a = t[..., 3:] / 255; P = P * (1 - a) + t[..., :3] * .96
cv2.imwrite(S + 'x7/kn2.png', np.uint8(np.clip(P, 0, 255)))
