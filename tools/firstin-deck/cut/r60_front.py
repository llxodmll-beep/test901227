"""19쪽(6 · 7쪽도 같은 배경) 펌프차 · 물탱크차 앞머리를 온전하게(2026-12-28 사용자 지적 「앞쪽 뭔가 짤린거 같아」).
처음 받은 그림(firstin-g-arrive.jpg)에는 온전한데, 배경에 옮겨 오릴 때 펌프차 앞 범퍼 왼쪽과 거울이 잘려 나갔고 물탱크차 앞은 지휘관에 가려져 있었다.
→ 앞머리는 처음 그림에서 다시 가져와 저녁 색으로 맞추고, 지휘관은 두 차 사이 빈 길로 옮긴다. 사용: python3 tools/firstin-deck/cut/r60_front.py 미리보기.jpg"""
import sys, cv2, numpy as np
M = 'taestep/media/'; d = cv2.imread(M + 'firstin-g-arrive2-n-h-c6h-u.jpg').astype(np.float32); a = cv2.imread(M + 'firstin-g-arrive.jpg'); H, W = d.shape[:2]
w = cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, 4.86]]), (W, H), flags=cv2.INTER_CUBIC).astype(np.float32); o = d.copy(); G = lambda m, s: cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)
def poly(p, blur=.7):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(p) * 16)], 255, cv2.LINE_AA, 4); return (G(m, blur) if blur else m.astype(np.float32)) / 255
def fit(m):                                        # 낮 색 → 저녁 색(둘 다 온전한 차 안쪽에서 맞춘다)
    X, Y = w[m > .9] / 255, d[m > .9]; return np.linalg.lstsq(np.c_[X, X * X, np.ones(len(X))], Y, rcond=None)[0]
def tone(c): x = w / 255; return np.clip(np.concatenate([x, x * x, np.ones_like(x[..., :1])], -1) @ c, 0, 255)
def lay(m, c): global o; o = o * (1 - m[..., None]) + c * m[..., None]
def road(m, dx, dy):                               # 옆 아스팔트로 메운다
    lay(m, np.roll(o, (dy, dx), (0, 1)))
def shade(m, ref):                                 # 처음 그림의 차 밑 그늘만 옮긴다
    g = G(w.mean(-1), 1.6); lay(m, o * (np.clip(g / ref, .1, 1) ** 1.5)[..., None])
# ── 지휘관을 오려 낸다
x0, y0, x1, y1 = 1425, 798, 1535, 1015; c = d[y0:y1, x0:x1].astype(np.uint8); g = np.full(c.shape[:2], cv2.GC_BGD, np.uint8); g[12:204, 14:98] = cv2.GC_PR_BGD
P = np.float32([[1474, 814], [1498, 816], [1501, 840], [1512, 856], [1517, 880], [1509, 905], [1510, 984], [1490, 986], [1484, 940], [1481, 998], [1448, 998], [1459, 975], [1459, 925], [1451, 924], [1444, 916], [1445, 895], [1451, 872], [1456, 850], [1462, 830]]) - [x0, y0]
m = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(P)], 1); g[cv2.dilate(m, np.ones((9, 9))) > 0] = cv2.GC_PR_FGD; g[cv2.erode(m, np.ones((9, 9))) > 0] = cv2.GC_FGD
g[:852 - y0, :1467 - x0] = cv2.GC_BGD; g[852 - y0:930 - y0, :1441 - x0] = cv2.GC_BGD; g[895 - y0:922 - y0, 1446 - x0:1456 - x0] = cv2.GC_FGD
cv2.grabCut(c, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK); f = ((g == 1) | (g == 3)).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(f); f = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
CM = np.zeros((H, W), np.float32); CM[y0:y1, x0:x1] = G(f * 255, .6) / 255
# ── 물탱크차 앞: 사람 자리를 아스팔트로 메우고, 차 앞머리와 그늘을 처음 그림에서
hole = np.clip(G(cv2.dilate(CM, np.ones((13, 13))), 1.5) * 1.1, 0, 1); T_ = poly([(1528, 700), (1600, 700), (1600, 770), (1545, 800), (1545, 855), (1500, 800), (1500, 740)]); ct = fit(poly([(1470, 700), (1540, 690), (1548, 850), (1530, 862), (1512, 830), (1500, 800), (1462, 770)], 0))
low = np.zeros((H, W), np.float32); low[904:, :] = 1; low = G(low, 3); road(hole * low, -76, 0); road(hole * (1 - low), -62, -98)
TB = poly([(1463, 740), (1462, 803), (1465, 812), (1461, 820), (1461, 832), (1466, 842), (1480, 852), (1500, 862), (1516, 869), (1528, 870), (1529, 845), (1531, 790), (1500, 740)])
ref = np.median(w[905:930, 1480:1560].mean(-1)); sh = G(poly([(1448, 835), (1462, 880), (1500, 896), (1600, 900), (1600, 850), (1470, 800)], 0), 5) * np.maximum(hole, poly([(1440, 800), (1556, 800), (1556, 905), (1440, 905)], 9)); shade(np.clip(sh, 0, 1), ref); lay(TB * np.clip(np.maximum(hole, G(CM > .1, 6) * 2) + poly([(1440, 805), (1480, 790), (1480, 860), (1440, 860)], 3), 0, 1), tone(ct))
# ── 펌프차 앞: 거울 자리의 하얀 칸을 메우고, 범퍼 · 거울 · 그늘을 처음 그림에서
cp = fit(poly([(985, 838), (1015, 855), (1008, 905), (1016, 955), (1022, 978), (1005, 970), (992, 955), (985, 925), (974, 895), (975, 870)], 0))
ML = poly([(940, 822), (976, 826), (977.5, 830), (966, 868), (962, 874), (940, 878)], .8); road(ML, 40, 14); ref = np.median(w[985:1005, 960:975].mean(-1))
shade(G(poly([(950, 915), (948, 940), (960, 968), (985, 990), (1015, 999), (1035, 999), (1035, 975), (975, 915)], 0), 3) / 1.0, ref)
lay(poly([(966, 870), (964, 878), (963.6, 903), (966, 910), (967, 916), (963.4, 920), (962, 927), (963, 935), (966, 942), (975, 952), (985, 961), (1000, 972), (1012, 979), (1024, 981), (1024, 905), (1000, 875), (975, 866)]), tone(cp))
lum = w.mean(-1); lay(np.clip((150 - lum) / 70, 0, 1) * poly([(945, 827), (977, 826), (978, 830), (966, 868), (964, 873), (945, 873)], .5), tone(cp))
# ── 지휘관을 두 차 사이 빈 길로
DX, DY = -38, 5; A2 = np.float32([[1, 0, DX], [0, 1, DY]]); cm = cv2.warpAffine(CM, A2, (W, H)); cd = cv2.warpAffine(d, A2, (W, H)); s = np.zeros((H, W), np.float32); cv2.ellipse(s, (1492 + DX, 992 + DY), (40, 8), 6, 0, 360, 1, -1); o *= (1 - .42 * G(s, 5))[..., None]; lay(cm, cd)
o = np.clip(o, 0, 255).astype(np.uint8); cv2.imwrite(M + 'firstin-g-arrive2-n-h-c7h-u.jpg', o, [cv2.IMWRITE_JPEG_QUALITY, 95])
cv2.imwrite(sys.argv[1], np.vstack([cv2.resize(np.hstack([x[770:1040, 920:1180], x[770:1040, 1380:1670]]), None, fx=3.4, fy=3.4, interpolation=cv2.INTER_CUBIC) for x in (d.astype(np.uint8), o)]), [cv2.IMWRITE_JPEG_QUALITY, 93])
