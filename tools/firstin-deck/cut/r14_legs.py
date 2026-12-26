# 35 · 33쪽: 다리가 반투명하게 흐려졌던 지휘관 · 대원을 원본 그림(낮 그림)에서 다시 옮긴다. 길 그림(r13_road.py) 다음에 돌린다 → …-c8.jpg
import cv2, numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__)); import r13_road as r
M, g, kw = r.M, r.g, r.kw; st6 = r.rd('street-n-h-c6'); st6[924:968, 1368:1412] = st6[884:928, 1368:1412]; hsv = lambda a: cv2.cvtColor(a.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
toold = lambda im: cv2.warpAffine(im, np.float64([[1 / kw, 0, 290], [0, 1 / kw, -200]]), (2660, 1360), flags=cv2.INTER_CUBIC)
h = hsv(st6); LEAF = cv2.morphologyEx(((h[..., 0] > 26) & (h[..., 0] < 52) & (h[..., 1] > 90)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); LEAF[:960] = 0
def legs(name, orig, people, outs):
    O = r.rd(orig); base = toold(r.rd(outs[0][0])); L = base.copy(); T = np.zeros(base.shape[:2], np.float32)
    for (bx, by, bw, bh), waist in people:      # 원본에서 몸통 네모(다리는 빼고)와 허리 높이
        t = O[by:by + bh, bx:bx + bw]; best = (-1,)
        for s in np.arange(.84, 1.06, .01):
            q = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); y0, x0 = by - 60, bx - 60; w = base[y0:by + bh + 60, x0:bx + bw + 60]; gq, gw = [cv2.Canny(v.clip(0, 255).astype(np.uint8), 40, 110).astype(np.float32) for v in (q, w)]
            v = cv2.minMaxLoc(cv2.matchTemplate(g(gw, 1.2), g(gq, 1.2), cv2.TM_CCOEFF_NORMED)); best = max(best, (v[1], s, x0 + v[3][0], y0 + v[3][1]))
        c, s, X, Y = best; print(name, (bx, by), round(c, 2), round(s, 2), X, Y); A = np.float64([[s, 0, X - bx * s], [0, s, Y - by * s]]); P = cv2.warpAffine(O, A, (2660, 1360), flags=cv2.INTER_AREA if s < .9 else cv2.INTER_LINEAR)
        yy, xx = np.mgrid[0:1360, 0:2660].astype(np.float32); wy = A[1, 1] * waist + A[1, 2]; x0, x1 = X - 14 * s, X + bw * s + 16 * s; y1 = wy + 118 * s
        # 낮 → 저녁 색: 같은 몸통에서 견주어 맞춘다
        ty, tx = slice(Y + 6, int(wy)), slice(X + 6, int(X + bw * s - 6)); a, b = P[ty, tx].reshape(-1, 3), base[ty, tx].reshape(-1, 3); K = [np.polyfit(np.sort(a[:, i]), np.sort(b[:, i]), 2) for i in range(3)]; D = np.stack([np.polyval(K[i], P[..., i]) for i in range(3)], -1)
        p = hsv(P); m = (((p[..., 1] > 88) & (p[..., 0] < 45)) | (p[..., 2] < 62) | ((p[..., 0] < 22) & (p[..., 1] > 60))).astype(np.uint8); box = ((xx > x0) & (xx < x1) & (yy > wy - 26 * s) & (yy < y1)).astype(np.uint8); m = cv2.morphologyEx(m * box, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lb, stt, _ = cv2.connectedComponentsWithStats(m); m = (lb == 1 + stt[1:, 4].argmax()).astype(np.uint8)
        cs, hi = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); [cv2.drawContours(m, cs, i, 1, -1) for i in range(len(cs)) if hi[0][i][3] >= 0 and cv2.contourArea(cs[i]) < 160]      # 반사띠 구멍 메우기(다리 사이는 남긴다)
        m = g(cv2.erode(m, np.ones((2, 2), np.uint8)).astype(np.float32), .8); up = np.clip((yy - (wy - 8 * s)) / (10 * s), 0, 1); m = m * up
        wipe = g(((xx > x0 - 8) & (xx < x1 + 2) & (yy > wy + 4) & (yy < y1 + 8)).astype(np.float32), 5) * np.clip((yy - wy - 2) / 8, 0, 1)      # 흐린 다리를 지우고 빈 길을 깐다
        foot = Y + (np.where(m[int(wy):int(y1)].max(1) > .5)[0].max() + wy - Y); cx = X + bw * s * .45; sh = np.exp(-(((xx - cx) / (34 * s)) ** 2 + ((yy - foot + 6) / (10 * s)) ** 2)) * .42
        w = wipe[..., None]; L = L * (1 - w) + st6 * (1 - sh[..., None]) * w; L = L * (1 - m[..., None]) + D * m[..., None]; T = np.maximum(T, np.maximum(wipe, m))
    lf = g(cv2.erode(LEAF, np.ones((2, 2), np.uint8)).astype(np.float32), .8)[..., None] * (g(T, 6) > .02)[..., None]; L = L * (1 - lf) + st6 * lf; T = np.clip(np.maximum(T, lf[..., 0]), 0, 1)      # 앞쪽 나무는 사람 앞에
    B = np.float64([[kw, 0, -290 * kw], [0, kw, 200 * kw]])
    for src, dst in outs:
        im = r.rd(src); hh, ww = im.shape[:2]; a = cv2.warpAffine(T.astype(np.float32), B, (ww, hh), flags=cv2.INTER_AREA)[..., None]; q = cv2.warpAffine(L.astype(np.float32), B, (ww, hh), flags=cv2.INTER_AREA); cv2.imwrite(M + dst + '.jpg', (im * (1 - a) + q * a).clip(0, 255), [1, 91])
legs('assign', 'assign', [((1092, 820, 74, 115), 941), ((1205, 834, 78, 110), 946), ((1286, 832, 74, 112), 944)], [('assign-nw-h-c6', 'assign-nw-h-c8')])
legs('deploy', 'deploy', [((1284, 792, 108, 138), 937)], [('deploy-nw-h-c6', 'deploy-nw-h-c8'), ('deploy2-nw-h-c6', 'deploy2-nw-h-c8')])
