"""15쪽 로고 · 헬멧 붙이기 2단계(2027-01-01 사용자 요청 「모든 차량 운전석 문에 인천소방 로고 · 헬멧 새매 제대로 · 다른 화면에서도 위치가 어긋나지 않게」).
  로고 · 새매는 레퍼런스 원본(media/ref-logo)을 그대로 입힌다. 차마다 기준 장에서 한 번만 고쳐 두고(문의 노란 칸 떼기 · 옛 새매 지우기 · 로고), uv_follow.py 가 잰 자리로 모든 장에 붙인다.
  badge(I,i) = 구조버스 색까지 바꾼 낱장 I 에 붙인다.   python uv_badge.py build → lg/spr.pkl   |   check → out/k.jpg"""
import cv2, numpy as np, os, sys, json, pickle
cv2.setNumThreads(1); F = np.float32; R = '/tmp/claude-0/s/181949613437/scratchpad/'; L = R + 'lg/'; rd = lambda f: cv2.imread(f, -1)
T = (.97, .98, 1.)
FADE = [(223, 225), (319, 322), (418, 421), (568, 572), (985, 987), (1184, 1186), (1291, 1293), (1512, 1517), (1614, 1618)]
SMALL = [('pumpM', 1570, (325, 345, 395, 400))]      # 멀리 선 지휘관 헬멧: 같은 진한 파랑으로
# 이름: (로고 가운데, 가로 벡터, 세로 벡터, 노란 칸을 뗄 네모, 문 손잡이 x 범위)
V = {'cmdA': ((1773, 402), (13, -4), (0, 13)), 'pumpA': ((1577, 511), (15, -4), (0, 18), [(1565, 508), (1594, 496), (1594, 513), (1565, 528)], (0, 0)), 'resA': ((1341, 649), (17, -6), (0, 22), [(1301, 648), (1351, 633), (1351, 656), (1301, 673)], (1322, 1331)), 'busA': ((869, 862), (17, -6), (0, 18)),
 'cmdB': ((660, 808), (41, -15), (2, 46)), 'pumpB': ((1156, 565), (27, -10), (0, 33), [(1128, 562), (1186, 536), (1188, 568), (1131, 592)], (1170, 1183)), 'resB': ((1530, 402), (19, -7), (0, 24), [(1514, 392), (1572, 376), (1572, 404), (1514, 418)], (1538, 1551)), 'busB': ((1846, 290), (19, -6), (0, 23)),
 'pumpC': ((520, 938), (26, -8), (0, 30), [(496, 934), (555, 903), (555, 930), (496, 962)], (538, 552)), 'pumpD': ((128, 475), (20, -3), (0, 24), [(111, 468), (155, 460), (155, 479), (111, 487)], (142, 154)), 'cmdD': ((1270, 568), (47, -19), (3, 54)), 'pump2D': ((1547, 443), (17, -6), (0, 23), [(1531, 438), (1564, 424), (1564, 446), (1531, 460)], (1556, 1562)), 'resD': ((1722, 420), (12, -3), (0, 16), [(1710, 415), (1735, 406), (1735, 423), (1710, 433)], (0, 0)), 'busD': ((1850, 396), (11, -3), (0, 13)),
 'pumpE': ((483, 657), (21, -8), (0, 25), [(465, 654), (510, 635), (510, 659), (465, 678)], (498, 509)), 'cmdE': ((711, 907), (32, -11), (2, 37)), 'pump2E': ((1134, 757), (24, -9), (0, 30), [(1111, 756), (1160, 737), (1160, 763), (1111, 781)], (1148, 1159)), 'resE': ((1509, 611), (17, -6), (0, 23), [(1496, 605), (1543, 591), (1543, 613), (1496, 627)], (1518, 1528)), 'busE': ((1748, 525), (19, -7), (0, 22)),
 'pumpG': ((381, 398), (16, -2), (0, 19), [(367, 392), (398, 387), (398, 401), (367, 406)], (390, 397)), 'cmdG': ((1427, 426), (27, -9), (1, 31)), 'pump2G': ((1577, 371), (13, -4), (0, 18), [(1565, 371), (1590, 359), (1590, 375), (1565, 387)], (0, 0)), 'resG': ((1759, 349), (10, -3), (0, 13), [(1750, 344), (1771, 337), (1771, 352), (1750, 360)], (0, 0)), 'busG': ((1887, 329), (9, -2), (0, 12)),
 'pumpH': ((188, 493), (24, -4), (0, 29), [(167, 488), (214, 478), (214, 499), (167, 509)], (202, 212)), 'pumpI': ((155, 467), (22, -3), (0, 26), [(137, 462), (180, 452), (180, 473), (137, 481)], (170, 179)),
 'pumpI2': ((134, 467), (21, -3), (0, 25), [(114, 463), (161, 450), (161, 480), (114, 491)], (153, 161)),
 'cmdJ': ((680, 486), (30, -7), (1, 34)), 'pump2J': ((901, 416), (17, -5), (0, 23), [(886, 410), (914, 399), (914, 425), (886, 433)], (0, 0)), 'resJ': ((1090, 405), (13, -4), (0, 17), [(1079, 400), (1101, 393), (1101, 413), (1079, 419)], (0, 0)), 'busJ': ((1255, 392), (12, -3), (0, 15)),
 'cmdL': ((302, 256), (28, -2), (0, 29)), 'pumpL': ((711, 214), (23, -2), (0, 26), [(689, 206), (736, 195), (736, 214), (689, 227)], (726, 735)), 'resL': ((1064, 214), (19, -1), (0, 22), [(1046, 204), (1103, 197), (1103, 213), (1046, 224)], (1081, 1088)), 'busL': ((1405, 210), (25, -1), (0, 26)),
 'pumpM': ((118, 431), (22, -3), (0, 27), [(99, 427), (142, 415), (142, 437), (99, 447)], (132, 141)), 'pumpN': ((345, 705), (22, -9), (0, 26), [(326, 695), (380, 672), (380, 697), (364, 702), (349, 713), (340, 724), (326, 727)], (368, 379)), 'cmdN': ((519, 1002), (29, -10), (2, 33)), 'pump2N': ((908, 908), (25, -9), (0, 29), [(885, 902), (940, 883), (940, 909), (885, 927)], (926, 938)), 'resN': ((1446, 753), (19, -7), (0, 24), [(1430, 747), (1483, 729), (1483, 751), (1430, 769)], (1457, 1467)), 'busN': ((1712, 654), (18, -7), (0, 20))}
GOLD = {'cmdB': (624, 772, 700, 838), 'cmdD': (1240, 540, 1298, 602), 'cmdE': (680, 882, 744, 934), 'cmdG': (1402, 402, 1448, 452), 'cmdN': (494, 980, 546, 1024)}      # 지휘차의 옛 새매 자리
B119 = {'busB': (1850, 274, -.355, 305.6, -.325, 1856, 1893, 19), 'busD': (1845, 391, -.28, 408, -.27, 1854, 1878, 12), 'busE': (1735, 513, -.40, 541, -.426, 1762, 1788, 16), 'busG': (1885, 322, -.27, 337, -.27, 1891, 1906, 7), 'busJ': (1250, 383, -.24, 402, -.22, 1261, 1283, 10), 'busN': (1700, 648, -.40, 671, -.42, 1726, 1755, 13)}      # 119 를 뒤로: 띠의 위 · 아래 선, 글자 x 범위, 옮길 거리
W_ = 1920; H_ = 1080
def put(B, spr, c, u, v, lit=.95, blur=.45):
    h, w = spr.shape[:2]; c, u, v = map(lambda q: np.array(q, float), (c, u, v)); s = 4; S = F(spr); S[..., :3] *= S[..., 3:] / 255; k = max(1, int(w / max(np.linalg.norm(u) * s, 1))); S = cv2.blur(S, (k, k)) if k > 1 else S; q = F([c - u / 2 - v / 2, c + u / 2 - v / 2, c + u / 2 + v / 2, c - u / 2 + v / 2]); x0, y0 = np.floor(q.min(0) - 6).astype(int); x1, y1 = np.ceil(q.max(0) + 6).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W_), min(y1, H_)
    P = cv2.warpPerspective(S, cv2.getPerspectiveTransform(F([[0, 0], [w, 0], [w, h], [0, h]]), F((q - [x0, y0]) * s)), ((x1 - x0) * s, (y1 - y0) * s), flags=1); P = cv2.GaussianBlur(cv2.resize(P, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA), (0, 0), blur); a = P[..., 3:] / 255; B[y0:y1, x0:x1] = np.clip(F(B[y0:y1, x0:x1]) * (1 - a) + P[..., :3] * lit * F(T), 0, 255).astype(np.uint8)
def ungold(B, b):
    x0, y0, x1, y1 = b; Q = B[y0:y1, x0:x1]; h = cv2.cvtColor(Q, cv2.COLOR_BGR2HSV); m = np.uint8(((h[..., 0] > 8) & (h[..., 0] < 34) & (h[..., 1] > 75)) * 255); B[y0:y1, x0:x1] = cv2.inpaint(Q, cv2.dilate(m, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA)
def plain(B, poly, hx):      # 문의 노란 칸 떼기(손잡이는 살린다)
    O = F(B.copy()); m = np.zeros((H_, W_), np.uint8); cv2.fillPoly(m, [np.int32(poly)], 255); x, y, w, h = cv2.boundingRect(np.int32(poly)); s = slice(max(0, y - 12), y + h + 12), slice(max(0, x - 12), min(W_, x + w + 12)); Q = B[s]; z = cv2.cvtColor(Q, cv2.COLOR_BGR2HSV); k = cv2.dilate(np.uint8(((z[..., 0] >= 12) & (z[..., 0] <= 42) & (z[..., 1] > 80) & (z[..., 2] > 85)) * 255), np.ones((3, 3), np.uint8)) & m[s]
    q = cv2.inpaint(Q, k, 5, cv2.INPAINT_TELEA); zq = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); gd = (z[..., 0] < 11) & (z[..., 1] > 190) & (z[..., 2] > 150) & (m[s] > 0); gr = F((k > 0) & ((zq[..., 1] < 175) | (zq[..., 2] < 120)))
    if gd.sum() > 20 and hx[0] and gr.any(): w = cv2.GaussianBlur(cv2.dilate(gr, np.ones((3, 3))), (0, 0), 1)[..., None] * F(k > 0)[..., None]; q = np.uint8(F(q) * (1 - w) + np.median(Q[gd], 0) * .93 * w)
    g = cv2.bilateralFilter(cv2.GaussianBlur(q, (0, 0), 1.2), 9, 40, 7); a = cv2.GaussianBlur(F(m[s] > 0), (0, 0), 1.2)[..., None]; a *= 1 - cv2.GaussianBlur(F(z[..., 2] < 90), (0, 0), .8)[..., None]; B[s] = np.uint8(np.clip(F(q) * (1 - a) + F(g) * a, 0, 255))
    X = np.arange(W_)[None]; a = (np.clip((125 - O.max(2)) / 45, 0, 1) * (m > 0) * ((X >= hx[0]) & (X <= hx[1])))[..., None]; B[:] = np.uint8(F(B) * (1 - a) + O * a * .8)
def move119(B, p):      # 119 를 뒤로 옮긴다. 비운 자리는 글자 앞뒤의 깨끗한 띠 단면을 이어 채워 흰 띠와 주황 선이 끊기지 않는다
    x0, t0, ts, b0, bs, xa, xb, dx = p; O = F(B.copy()); xa -= 2; xb += 2; tp = lambda x: t0 + ts * (x - x0); bt = lambda x: b0 + bs * (x - x0); N = 61; ql = np.linspace(-.35, 1.35, N)
    def prof(cs): return np.median([cv2.remap(O, np.full((N, 1), c, F), F(tp(c) + ql * (bt(c) - tp(c)))[:, None], 1)[:, 0] for c in cs], 0)
    A, Z = prof(range(xa - 4, xa)), prof(range(min(xb + 1, 1911), min(xb + 5, 1916))); Cn = O.copy(); al = np.zeros((H_, W_), F)
    for x in range(xa, xb + 1):
        y = np.arange(int(tp(x)) - 4, int(bt(x)) + 5); q = (y - tp(x)) / (bt(x) - tp(x)); u = (x - xa) / (xb - xa); P = A * (1 - u) + Z * u; Cn[y, x] = np.stack([np.interp(q, ql, P[:, c]) for c in range(3)], 1); al[y, x] = np.clip((np.abs(O[y, x] - Cn[y, x]).sum(1) - 45) / 90, 0, 1) * np.clip(np.minimum(q - .06, .94 - q) / .08, 0, 1)
    m = np.clip(cv2.GaussianBlur(cv2.dilate(np.uint8(al > .05), np.ones((3, 3), np.uint8)) * 1., (0, 0), .7), 0, 1)[..., None]; B[:] = np.uint8(np.clip(O * (1 - m) + Cn * m, 0, 255)); Q = cv2.warpAffine(np.dstack([O * al[..., None], al]), np.float64([[1, 0, dx], [0, 1, (ts + bs) / 2 * dx]]), (W_, H_)); B[:] = np.uint8(np.clip(F(B) * (1 - Q[..., 3:]) + Q[..., :3], 0, 255))
# 헬멧: 이름 → (그림 폴더, 새매: 껍데기 가운데 x · 반지름 · 새매 y · x · 기울기 · 휨(그림 픽셀), 머리 둘레 네모(그림 픽셀))
HM = {'hB3': ('hc', (825, 275, 314, 722, 0, .04), (490, 90, 1180, 640)), 'hO1': ('hs', (660, 197, 243, 796, -.10, .05), (410, 90, 930, 500)), 'kO': ('hf', (1426, 121.5, 67, 1353, -.02, .05), (1250, 0, 1600, 250)), 'kF': ('hf', (567, 83.5, 400, 526, -.2, .05), (460, 320, 690, 500)), 'kG': ('hf', None, (130, 330, 350, 500)),
 'hB1': ('hB1', None, (430, 220, 1140, 760)), 'hO2': ('hO2', None, (340, 110, 980, 590)), 'hB2': ('hB2', None, (300, 0, 960, 450)), 'hO3': ('hO3', None, (200, 0, 1160, 640)), 'hL': ('hL', None, (500, 170, 1480, 941)), 'hM': ('hM', (910, 176, 420, 907, 0, .05), (650, 240, 1120, 600)), 'gO': ('gO', (706, 200, 436, 862, -.12, .05), (480, 340, 970, 740))}
def wrap(J, cx, r, y0, x0, tilt, curve, a=21, lit=1.05):
    K = F(rd(L + 'hawk.png')); K[..., :3] *= K[..., 3:] / 255; t0 = np.arcsin(np.clip((x0 - cx) / r, -.95, .95)); aa = np.radians(a); h = 2 * aa * r * K.shape[0] / K.shape[1]; z = 4; X0, X1, Y0, Y1 = int(x0 - r * .5), int(x0 + r * .5), max(0, int(y0 - h)), int(y0 + h); X, Y = np.meshgrid(np.arange((X1 - X0) * z) / z + X0, np.arange((Y1 - Y0) * z) / z + Y0); rr = r * (1 - .16 * np.clip((y0 - Y) / r, -1, 1)); s = (X - cx) / rr; th = np.arcsin(np.clip(s, -.999, .999)); yc = y0 + tilt * (X - x0) + curve * r * (np.cos(t0) - np.cos(th)); u = ((th - t0) / (2 * aa) + .5) * K.shape[1]; v = ((Y - yc) / h + .5) * K.shape[0]; k = max(1, int(K.shape[1] / (2 * aa * r * z))); S = cv2.blur(K, (k, k)) if k > 1 else K
    P = cv2.remap(S, F(u), F(v), 1, borderMode=cv2.BORDER_CONSTANT); P[np.abs(s) > .995] = 0; P[..., :3] *= F(.72 + .36 * np.cos(th + .15))[..., None] * lit; P = cv2.resize(P, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA); al = P[..., 3:] / 255; B = F(J[Y0:Y1, X0:X1]); d = cv2.GaussianBlur(np.roll(al[..., 0], max(1, int(h / 45)), 0), (0, 0), max(.8, h / 40))[..., None]; J[Y0:Y1, X0:X1] = np.uint8(np.clip(B * (1 - .6 * d) * (1 - al) + P[..., :3], 0, 255))
def soft(D, r1, r2, g): m = cv2.morphologyEx(np.uint8(D * 255), cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (r1, r1))); return cv2.GaussianBlur(F(cv2.dilate(m, cv2.getStructuringElement(2, (r2, r2))) > 0), (0, 0), g)
def helm(k):
    d, e, b = HM[k]; C = json.load(open(L + 'crops.json')); i, a0, b0, a1, b1 = C[d]; S = rd(f'{L}{d}/scene.png'); O = cv2.resize(rd(f'{L}{d}/out.png')[..., :3], (S.shape[1], S.shape[0]), interpolation=3); g = lambda q: cv2.cvtColor(q, cv2.COLOR_BGR2GRAY); s = 1672 / (a1 - a0)
    top = {'hB2': (430, 800), 'kO': (1320, 1570)}.get(k)
    if top:      # 조각 위로 몇 줄 걸친 옛 헬멧 테두리까지 하늘로 바꾼다
        e0 = 24; z = cv2.imread(R + f'usr/fr/{i + 1:04d}.jpg')[b0 - e0:b0, a0:a1]; y_ = z.copy(); y_[11:] = z[10 - np.arange(13) % 11]; p_ = int(round(e0 * s)); g2 = lambda q: cv2.resize(q, (S.shape[1], p_), interpolation=cv2.INTER_CUBIC); S = np.vstack([g2(z), S]); O = np.vstack([g2(y_ if k == 'hB2' else z * 0 + np.uint8([92, 84, 88])), O]); b0 -= e0; b = (b[0], 0, b[2], b[3] + p_); e = e and (e[0], e[1], e[2] + p_, *e[3:])
    m = np.full(S.shape[:2], 255, np.uint8); m[b[1]:b[3], b[0]:b[2]] = 0
    try: _, M = cv2.findTransformECC(g(S), g(O), np.eye(2, 3, dtype=F), cv2.MOTION_AFFINE, (3, 60, 1e-5), m, 5); O = cv2.warpAffine(O, M, (S.shape[1], S.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE) if np.abs(M - np.eye(2, 3)).max() < 12 else O
    except cv2.error: pass
    hs = cv2.cvtColor(S, cv2.COLOR_BGR2HSV), cv2.cvtColor(O, cv2.COLOR_BGR2HSV); D = cv2.GaussianBlur(np.abs(F(S) - F(O)).sum(2), (0, 0), 2) > 42; sk = [(z[..., 0] < 16) & (z[..., 1] > 60) & (z[..., 1] < 190) & (z[..., 2] > 60) for z in hs]; D &= ~(sk[0] & sk[1]); q = np.zeros_like(D); q[b[1]:b[3], b[0]:b[2]] = 1; D &= q; n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(np.uint8(D), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))); D = lb == 1 + np.argmax(st[1:, 4]); c, _ = cv2.findContours(cv2.morphologyEx(np.uint8(D), cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (25, 25))), cv2.RETR_EXTERNAL, 2); f = np.zeros(D.shape, np.uint8); cv2.drawContours(f, c, -1, 1, -1); J = O.copy()
    if k == 'kO':      # 새 헬멧 꼭대기를 옛 꼭대기 높이까지 조금 늘여 덮는다(뒤 벽이 따로 움직여 벽을 그려 넣을 수 없다)
        bl = lambda I: (lambda h: (h[..., 0] > 98) & (h[..., 0] < 120) & (h[..., 1] > 125) & (h[..., 2] > 85))(cv2.cvtColor(I, cv2.COLOR_BGR2HSV)); tp_ = lambda m_: np.array([np.median([(np.where(m_[6:, x])[0][:1] + 6).tolist() or [0] for x in range(x_ - 4, x_ + 5)]) for x_ in (1400, 1425, 1450)]).min(); lo = p_ + 70; yo, yn = tp_(bl(S)), tp_(bl(O)); c_ = (lo - yn) / (lo - yo + 9); print('kO 꼭대기', yo, yn, round(c_, 3)); Y, X = np.mgrid[0:J.shape[0], 0:J.shape[1]].astype(F); J = cv2.remap(J, X, np.where(Y < lo, lo - (lo - Y) * F(c_), Y).astype(F), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); mo = np.uint8(bl(J)) * 255; mo[lo:] = 0; mo[:, :1290] = 0; mo[:, 1560:] = 0; mo = cv2.morphologyEx(mo, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n_, l_, s_, _ = cv2.connectedComponentsWithStats(mo); hm = np.uint8(l_ == 1 + np.argmax(s_[1:, 4])); q_, _ = cv2.findContours(hm, cv2.RETR_EXTERNAL, 2); cv2.drawContours(hm, q_, -1, 1, -1); old = np.uint8(bl(S)); old[lo:] = 0; old[:, :1290] = 0; old[:, 1560:] = 0; old[lo - 4:lo, 1292:1558] = 1; q_, _ = cv2.findContours(cv2.morphologyEx(old, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, 2); old[:] = 0; cv2.drawContours(old, [cv2.convexHull(max(q_, key=cv2.contourArea))], -1, 1, -1); f[:p_ + 14] = 0; f[(hm > 0) & ((old > 0) | (np.arange(len(f))[:, None] > p_ + 30))] = 1; w_ = np.uint8((hm > 0) & (f > 0)); w_[lo:] = 0; q_, _ = cv2.findContours(w_, cv2.RETR_EXTERNAL, 2); cv2.drawContours(w_, [cv2.convexHull(max(q_, key=cv2.contourArea))], -1, 1, -1); f[w_ > 0] = 1      # 윤곽을 둥글게
    if e: wrap(J, *e)
    if k == 'hB2': J[p_ - 4:p_ + 4] = cv2.GaussianBlur(J, (0, 0), 3)[p_ - 4:p_ + 4]; f[int(p_ * .4):p_ + 6, top[0]:top[1]] = 1
    sil = None
    a = soft(f > 0, 3, 7, 2.5) if k != 'kO' else np.where(np.arange(len(f))[:, None] < p_ + 14, cv2.GaussianBlur(F(f > 0), (0, 0), 1.3), soft(f > 0, 3, 7, 2.5)).astype(F); x0, y0, x1, y1 = max(0, b[0] - 20), max(0, b[1] - 20), b[2] + 20, min(S.shape[0], b[3] + 20); return dict(i=i, o=S[y0:y1, x0:x1], e=J[y0:y1, x0:x1], a=a[y0:y1, x0:x1], sil=None if sil is None else sil[y0:y1, x0:x1], S=np.float64([[1 / s, 0, a0 + x0 / s + .5 / s - .5], [0, 1 / s, b0 + y0 / s + .5 / s - .5]]))
def build():
    import uv_comp as C, uv_follow as U; Z = {}; n = {}; G = lambda i: n.setdefault(i, C.bus(C.raw(i), i)); G.__self__ if 0 else None; LG = rd(L + 'inc.png')
    for k, v in V.items():
        i0, b, *_ = U.TR[k]; O = G(i0); B = O.copy()
        if len(v) > 3: plain(B, v[3], v[4])
        if k in GOLD: ungold(B, GOLD[k])
        if k in B119: move119(B, B119[k])
        put(B, LG, *v[:3], lit=.9 if k[-1] in 'LJ' else .95, blur=.45 if k[-1] not in 'LJ' else .7); D = np.abs(F(B) - F(O)).sum(2) > 6; a = soft(D, 5, 5, 1.); y, x = np.where(a > .01); x0, y0, x1, y1 = max(0, x.min() - 3), max(0, y.min() - 3), x.max() + 4, y.max() + 4; Z[k] = dict(i=i0, o=O[y0:y1, x0:x1], e=B[y0:y1, x0:x1], a=a[y0:y1, x0:x1], S=np.float64([[1, 0, x0], [0, 1, y0]]))
    for k in HM: Z[k] = helm(k)
    for k in Z: q = np.load(f'{L}tr/{k}.npz'); Z[k]['M'] = {int(i): m for i, m, c in zip(q['i'], q['M'], q['n'])}; Z[k]['n'] = {int(i): int(c) for i, c in zip(q['i'], q['n'])}
    q = np.load(L + 'tr/hB2b.npz'); _, bx, *_ = U.TR['hB2']; p = 24; A = cv2.copyMakeBorder(U.rd(1100), p, p, p, p, cv2.BORDER_CONSTANT, value=0)[bx[1]:bx[3] + 2 * p, bx[0]:bx[2] + 2 * p]; m = np.zeros_like(A); m[p:-p, p:-p] = 255; pt = cv2.goodFeaturesToTrack(A, 350, .008, 4, mask=m); M = np.float64([[.93, 0, 1425 - .93 * 1395], [0, .93, 124 - .93 * 160]])      # 나갔다 돌아온 헬멧: 1100장 ↔ 1170장을 잇고 거기서 다시 따라간다
    for _ in range(6): N, c, d = U.step(A, pt, U.rd(1170), M, bx, p); M = N if N is not None else M
    print('1100 → 1170', c, round(d, 2), M.round(3).tolist()); Z['hB2']['M'] = {i: v for i, v in Z['hB2']['M'].items() if Z['hB2']['n'][i] >= 12} | {int(i): (H3(v) @ H3(M))[:2] for i, v, c in zip(q['i'], q['M'], q['n']) if c >= 12}; Z['hB2']['n'] = {i: 99 for i in Z['hB2']['M']}
    [Z['hB2']['M'].pop(i, None) for i in (1082, 1083, 1084, 1085)]      # 연기에 가린 세 장
    for k in ('pumpI', 'pumpI2'): Z[k]['M'] = {i: m for i, m in Z[k]['M'].items() if Z[k]['n'].get(i, 0) >= 12}      # 사람 뒤 · 화면 밖에 있는 장은 붙이지 않는다
    for k in Z:      # 겹쳐 바뀌는 몇 장: 앞뒤 장면의 움직임을 그대로 잇는다
        M = Z[k]['M']; Z[k]['x'] = set()
        for s, e in FADE:
            for z, d, js in ((s - 1, -3, range(s, e + 1)), (e + 1, 3, range(s, e + 1))):
                if z in M and z + d in M and Z[k]['n'].get(z, 99) >= 12: [(M.__setitem__(j, M[z] + (M[z] - M[z + d]) * (j - z) / -d * 1.), Z[k]['x'].add(j)) for j in js if j not in M or j in Z[k]['x']]
    for k in Z:      # 처음 · 끝의 못 맞춘 몇 장은 이어 간다
        M, N = Z[k]['M'], Z[k]['n']; g = sorted(i for i in M if N.get(i, 99) >= 12)
        for i in range(min(M), max(M) + 1):
            if i not in Z[k]['x'] and k not in ('hB2', 'pumpI', 'pumpI2') and N.get(i, 0) < 12: p = g[:2] if i < g[0] else g[-2:] if i > g[-1] else None; M[i] = M[p[0]] + (M[p[1]] - M[p[0]]) * (i - p[0]) / (p[1] - p[0]) if p else M[i]
    pickle.dump(Z, open(L + 'spr.pkl', 'wb'))
def deep(I, x0, y0, x1, y1):      # 밝은 파랑 헬멧 → 새 헬멧과 같은 진한 파랑
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W_, x1), min(H_, y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return
    Q = I[y0:y1, x0:x1]; h = cv2.cvtColor(Q, cv2.COLOR_BGR2HSV); a = cv2.GaussianBlur(F((h[..., 0] > 98) & (h[..., 0] < 118) & (h[..., 1] > 130) & (h[..., 2] > 95)), (0, 0), .7)[..., None]; h = F(h); h[..., 0] += 4; h[..., 1] = np.minimum(255, h[..., 1] * 1.18); h[..., 2] *= .74; J = F(cv2.cvtColor(np.uint8(h), cv2.COLOR_HSV2BGR)); I[y0:y1, x0:x1] = np.uint8(F(Q) * (1 - a) + J * a)
Z = None; H3 = lambda M: np.vstack([M, [0, 0, 1]])
def one(I, i, k):
    s = Z[k]; M = s['M'].get(i)
    if M is None: return
    A = (H3(M) @ H3(s['S']))[:2]; h, w = s['a'].shape; c = A @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1.]]); x0, y0 = np.floor(c.min(1)).astype(int); x1, y1 = np.ceil(c.max(1)).astype(int) + 1; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W_, x1), min(H_, y1)
    if x1 - x0 < 3 or y1 - y0 < 3: return
    A = A.copy(); A[:, 2] -= (x0, y0); z = np.sqrt(abs(np.linalg.det(A[:, :2]))); g = lambda q: cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), .45 / z) if z < .8 else q, A, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); o, e = F(g(s['o'])), F(g(s['e'])); a = cv2.warpAffine(s['a'], A, (x1 - x0, y1 - y0), flags=1); B = F(I[y0:y1, x0:x1]); t = a > .5
    if t.sum() < 12: return
    if i in s['x']:      # 두 장면이 겹친 장: 이 장면이 비치는 만큼만 바꾼 몫을 더한다
        hp = lambda q: (q - cv2.GaussianBlur(q, (0, 0), 6)).mean(2)[t]; p = hp(o); w = float(np.clip((hp(B) * p).sum() / max((p * p).sum(), 1), 0, 1)); I[y0:y1, x0:x1] = np.clip(B + (e - o) * w * a[..., None], 0, 255).astype(np.uint8); return
    K = np.clip(np.median(B[t] + 4, 0) / (np.median(o[t], 0) + 4), .05, 1.5); K = K * 0 + K.mean() if k[0] in 'hk' else K; r = np.abs(B - o * K).mean(2); sg = max(2., .05 * (x1 - x0)) if k[0] in 'hk' or k == 'gO' else 2.5; r = cv2.GaussianBlur(r, (0, 0), sg); v = 1 - np.clip((r - 22) / 22, 0, 1); a = (a * v)[..., None]
    if s.get('sil') is not None:      # 새 헬멧보다 위로 나온 옛 꼭대기: 바로 위 벽을 아래로 이어 덮는다
        q = cv2.warpAffine(s['sil'], A, (x1 - x0, y1 - y0), flags=1) > 60; yy = np.where(q.any(0), q.argmax(0), 0); Bo = B.copy(); ym = np.float32(yy); ix = np.where(yy > 0)[0]; G = np.zeros(B.shape[:2], F)
        if len(ix) > 20:
            fit = np.polyval(np.polyfit(ix, yy[ix], 4), ix)
            for x, y in zip(ix, fit):
                y = int(max(6, min(y, yy[x]) - 3)); d = np.arange(0, 26); d = d[y + d < B.shape[0]]; B[y + d, x] = Bo[y - 1 - d % min(y, 9), x]; G[y + d, x] = 1
            G = cv2.GaussianBlur(G, (0, 0), .8)[..., None]; B = Bo * (1 - G) + B * G
    I[y0:y1, x0:x1] = np.clip(B * (1 - a) + e * K * a, 0, 255).astype(np.uint8)
def badge(I, i):
    global Z
    if Z is None: Z = pickle.load(open(L + 'spr.pkl', 'rb'))
    for k in Z: one(I, i, k)
    if 1614 <= i <= 1787:      # 하늘에서 본 장면: 뛰거나 서 있는 작은 지휘관(지붕은 크기로 거른다)
        h = cv2.cvtColor(I, cv2.COLOR_BGR2HSV); n, _, st, _ = cv2.connectedComponentsWithStats(np.uint8((h[..., 0] > 98) & (h[..., 0] < 114) & (h[..., 1] > 125) & (h[..., 2] > 150)))
        for x, y, w, hh, ar in st[1:]:
            if 40 < ar < 900 and w < 45 and hh < 45 and y > 505: deep(I, x - 3, y - 3, x + w + 3, y + hh + 3)
    for k, j, b in SMALL:
        M = Z[k]['M']
        if i in M and j in M: A = H3(M[i]) @ np.linalg.inv(H3(M[j])); p = A @ np.array([[b[0], b[2]], [b[1], b[3]], [1, 1.]]); deep(I, *np.int32([p[0, 0], p[1, 0], p[0, 1], p[1, 1]]))
    return I
if __name__ == '__main__':
    if sys.argv[1] == 'build': build()
