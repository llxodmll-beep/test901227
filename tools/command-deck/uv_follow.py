"""15쪽 로고 · 새매 붙이기 1단계(2027-01-01): 차와 헬멧을 기준 장에 대고 한 장씩 따라간다. 늘 기준 장과 직접 견줘 밀림이 쌓이지 않는다.
  python uv_follow.py <몇째> <갈래 수>  → lg/tr/<이름>.npz (i, M 2x3, 오차)"""
import cv2, numpy as np, sys, os
cv2.setNumThreads(1); R = '/tmp/claude-0/s/181949613437/scratchpad/'; F = np.float32
# 이름: (기준 장, 기준 장 안의 네모, 첫 장, 끝 장)
TR = {'busA': (60, (500, 740, 1010, 985), 4, 128), 'resA': (60, (1040, 550, 1330, 780), 4, 128), 'pumpA': (60, (1360, 430, 1600, 600), 4, 128), 'cmdA': (60, (1630, 350, 1790, 460), 4, 128),
 'cmdB': (150, (270, 560, 930, 980), 129, 222), 'pumpB': (150, (930, 350, 1410, 640), 129, 222), 'resB': (150, (1390, 220, 1715, 470), 129, 222), 'busB': (150, (1700, 120, 1915, 390), 129, 222),
 'pumpC': (290, (400, 690, 820, 1010), 226, 318),
 'pumpD': (370, (0, 360, 340, 540), 323, 417), 'cmdD': (370, (850, 320, 1480, 800), 323, 417), 'pump2D': (370, (1420, 320, 1660, 530), 323, 417), 'resD': (370, (1650, 320, 1800, 480), 323, 417), 'busD': (370, (1780, 320, 1915, 450), 323, 417),
 'pumpE': (470, (320, 480, 680, 720), 422, 567), 'cmdE': (470, (380, 720, 900, 1040), 422, 567), 'pump2E': (470, (940, 590, 1300, 840), 422, 567), 'resE': (470, (1340, 510, 1660, 710), 422, 567), 'busE': (510, (1600, 380, 1915, 600), 426, 567),
 'pumpG': (870, (250, 290, 560, 450), 835, 984), 'cmdG': (900, (1200, 280, 1560, 520), 835, 984), 'pump2G': (870, (1470, 250, 1690, 430), 835, 984), 'resG': (900, (1690, 260, 1840, 410), 845, 984), 'busG': (900, (1810, 260, 1915, 390), 850, 984),
 'pumpH': (1020, (0, 340, 380, 560), 988, 1053), 'pumpI': (1100, (0, 330, 340, 560), 1082, 1134), 'pumpI2': (1170, (0, 340, 320, 560), 1135, 1183),
 'cmdJ': (1200, (410, 300, 780, 580), 1187, 1290), 'pump2J': (1200, (740, 270, 1020, 480), 1187, 1290), 'resJ': (1200, (1000, 290, 1170, 460), 1187, 1290), 'busJ': (1200, (1120, 290, 1300, 440), 1187, 1290),
 'cmdL': (1410, (60, 60, 560, 390), 1392, 1511), 'pumpL': (1410, (560, 60, 940, 310), 1392, 1511), 'resL': (1410, (950, 90, 1270, 290), 1392, 1511), 'busL': (1410, (1270, 95, 1600, 275), 1392, 1511),
 'pumpM': (1530, (0, 290, 320, 500), 1518, 1613),
 'pumpN': (1680, (180, 480, 620, 770), 1619, 1787), 'cmdN': (1720, (300, 800, 760, 1075), 1619, 1787), 'pump2N': (1680, (700, 730, 1160, 1010), 1619, 1787), 'resN': (1680, (1270, 580, 1700, 810), 1619, 1787), 'busN': (1740, (1560, 480, 1905, 700), 1640, 1787),
 'hO1': (998, (440, 130, 760, 350), 988, 1053), 'hB1': (1010, (1370, 90, 1710, 330), 988, 1053), 'hO2': (1100, (370, 180, 690, 400), 1082, 1183), 'hB2': (1100, (1398, 163, 1652, 400), 1082, 1130), 'hB2b': (1170, (1425, 122, 1662, 380), 1150, 1183), 'hB3': (1275, (1170, 60, 1560, 420), 1187, 1290), 'hO3': (1192, (122, 6, 404, 240), 1187, 1221),
 'hL': (1450, (1560, 190, 1900, 440), 1392, 1511), 'hM': (1570, (870, 250, 1050, 380), 1518, 1613), 'gO': (910, (300, 470, 440, 580), 834, 984), 'kO': (1350, (1060, 30, 1290, 250), 1294, 1391), 'kG': (1350, (385, 255, 520, 365), 1294, 1391), 'kF': (1350, (560, 240, 720, 370), 1294, 1391)}
rd = lambda i: cv2.imread(R + f'usr/fr/{i + 1:04d}.jpg', 0); H3 = lambda M: np.vstack([M, [0, 0, 1]])
def step(A, pts, G, M, b, p):
    """지금 추정 M 으로 낱장을 기준 자리로 되돌려 놓고 남은 어긋남을 잰다"""
    x0, y0 = b[0] - p, b[1] - p; w, h = b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p; I = cv2.invertAffineTransform(M); W = cv2.warpAffine(G, np.float64([[1, 0, -x0], [0, 1, -y0]]) @ H3(I), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0) if 1 else None
    q, s, e = cv2.calcOpticalFlowPyrLK(A, W, pts, None, winSize=(21, 21), maxLevel=3); r, s2, _ = cv2.calcOpticalFlowPyrLK(W, A, q, None, winSize=(21, 21), maxLevel=3); ok = (s.ravel() == 1) & (s2.ravel() == 1) & (np.abs(r - pts).reshape(-1, 2).max(1) < .7)
    if ok.sum() < 8: return None, 0, 99
    D, inl = cv2.estimateAffine2D(q[ok] + F([x0, y0]), pts[ok] + F([x0, y0]), ransacReprojThreshold=1.5, confidence=.999)
    if D is None or inl.sum() < 8: return None, 0, 99
    K = cv2.invertAffineTransform(D); return (H3(M) @ H3(K))[:2], int(inl.sum()), float(np.abs(q[ok] - pts[ok]).mean())
def follow(k):
    i0, b, a, z = TR[k]; p = 24; g = cv2.copyMakeBorder(rd(i0), p, p, p, p, cv2.BORDER_CONSTANT, value=0); A = g[b[1]:b[3] + 2 * p, b[0]:b[2] + 2 * p]; m = np.zeros_like(A); m[p:-p, p:-p] = 255; pts = cv2.goodFeaturesToTrack(A, 350, .008, 4, mask=m); out = {i0: (np.float64([[1, 0, 0], [0, 1, 0]]), len(pts), 0)}
    for st, e in ((1, z + 1), (-1, a - 1)):
        M = out[i0][0]; V = np.zeros((2, 3)); bad = 0
        for i in range(i0 + st, e, st):
            G = rd(i); best = None
            for S in (M + V, M):
                T = S
                for _ in range(3):
                    N, n, d = step(A, pts, G, T, b, p)
                    if N is None: break
                    T = N
                    if d < .15: break
                if N is not None and (best is None or n > best[1] * 1.1): best = (T, n, d)
            if best is None: bad += 1; out[i] = (M + V, 0, 99); M = M + V
            else: V = .5 * V + .5 * (best[0] - M) if np.abs(best[0] - M).max() < 90 else V * 0; M = best[0]; out[i] = best; bad = 0
            if bad > 6: break
    I = sorted(out); os.makedirs(R + 'lg/tr', exist_ok=True); np.savez(R + f'lg/tr/{k}.npz', i=I, M=np.array([out[i][0] for i in I]), n=np.array([out[i][1] for i in I])); n = np.array([out[i][1] for i in I]); print(k, f'{I[0]}~{I[-1]}/{a}~{z}', '점', len(pts), '가장 적은 맞춤', n.min(), '못 맞춘 장', [i for i, c in zip(I, n) if c < 12][:12], flush=True)
if __name__ == '__main__' and sys.argv[1] in TR: follow(sys.argv[1]); sys.exit()
if __name__ == '__main__': a, c = int(sys.argv[1]), int(sys.argv[2]); [follow(k) for j, k in enumerate(TR) if j % c == a]
