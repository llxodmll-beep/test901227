# 41쪽 끝: 구조대원 2명이 구조대상자를 어깨동무로 부축해 걸어 나온다(2026-12-26 사용자 요청) → firstin-s-aid12.webp [선 컷 1 + 걷는 12컷]
# 원본 iso/act-rescue.jpg 에서 세 사람을 오려 다리를 번갈아 내딛게 하고, 부축하는 두 사람의 헬멧을 구조대원 색(빨강)으로. 배경은 세 사람을 지운 빈 출입문 → firstin-g-rescue-n-i-c4.jpg
import cv2, numpy as np, sys, os
N = int(os.environ.get('N', 12))
from PIL import Image
M = 'taestep/media/'; OUT = sys.argv[1] if len(sys.argv) > 1 else M; Q = 3
A = cv2.imread(M + 'iso/act-rescue.jpg'); B = cv2.imread(M + 'firstin-g-rescue-n-i-c3.jpg'); H, W = A.shape[:2]
# 1) 저녁 색: 같은 사람이 있는 현장 그림과 견주어 색 변환을 구한다
best = (-1,)
for k in np.arange(.44, .52, .005):
    t = cv2.resize(A[70:320, 165:395], None, fx=k, fy=k, interpolation=3); r = cv2.matchTemplate(B[630:790, 1290:1460], t, cv2.TM_CCOEFF_NORMED); v, p = cv2.minMaxLoc(r)[1::2]
    if v > best[0]: best = (v, k, p[0] + 1290 - 165 * k, p[1] + 630 - 70 * k)
v, K, OX, OY = best; print('맞춤', best)
OL = [(208, 102), (209, 92), (214, 82), (222, 76), (231, 74), (240, 77), (247, 84), (250, 95), (270, 97), (272, 88), (277, 81), (284, 78), (292, 77), (300, 80), (306, 88), (308, 95), (316, 93), (317, 84), (322, 75), (329, 69), (337, 67), (346, 69), (353, 75), (358, 86), (360, 97), (366, 102), (371, 114), (383, 130), (389, 150), (390, 170), (385, 186), (376, 192), (374, 215), (372, 250), (371, 268), (362, 275), (351, 273), (349, 285), (347, 296), (336, 299), (323, 292), (325, 276), (324, 232), (313, 215), (311, 245), (302, 275), (305, 310), (300, 323), (290, 322), (281, 305), (278, 285), (277, 268), (268, 275), (256, 270), (251, 250), (251, 215), (246, 185), (238, 190), (237, 205), (235, 240), (235, 290), (242, 308), (236, 317), (222, 316), (210, 297), (207, 270), (206, 245), (201, 255), (198, 269), (184, 271), (174, 258), (174, 240), (176, 205), (172, 195), (167, 172), (169, 155), (177, 132), (175, 122), (190, 105), (203, 100)]
def mk(P, q=Q, soft=1.1): m = np.zeros((H * q, W * q), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(P) * q)], 255, cv2.LINE_AA); return cv2.GaussianBlur(m, (0, 0), soft).astype(np.float32) / 255
G = cv2.resize(A, None, fx=Q, fy=Q, interpolation=cv2.INTER_CUBIC); ow = mk(OL, 1, .5) > .9
S = cv2.warpAffine(B, np.float32([[K, 0, OX], [0, K, OY]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
X = np.c_[cv2.GaussianBlur(A, (0, 0), 1.2)[ow], np.ones(ow.sum())].astype(np.float32); C = np.linalg.lstsq(X, S[ow].astype(np.float32), rcond=None)[0]
G = G.astype(np.float32)
for (cx, cy, rx, ry, yb) in ((230, 92, 20.5, 18, 109), (337, 85.5, 21, 18.5, 101)):      # 헬멧 → 구조대원 빨강
    m = np.zeros((H * Q, W * Q), np.uint8); cv2.ellipse(m, (int(cx * Q), int(cy * Q)), (int(rx * Q), int(ry * Q)), 0, 0, 360, 255, -1); m[int(yb * Q):] = 0; m = cv2.GaussianBlur(m, (0, 0), 1.6).astype(np.float32)[..., None] / 255
    L = G.mean(2, keepdims=True) / 255; yy, xx = np.mgrid[0:H * Q, 0:W * Q] / Q; sh = np.clip(.95 - .45 * np.hypot((xx - cx + 5) / rx, (yy - cy + 7) / ry), .35, 1)[..., None]
    red = np.float32([52, 56, 300]) * sh * (.75 + .5 * L) + np.clip(L - .45, 0, 1) * 330; G = G * (1 - m) + red.clip(0, 255) * m
G = ((np.dstack([G, np.ones(G.shape[:2] + (1,), np.float32)]) @ C) * np.float32([1.12, 1.30, 1.36])).clip(0, 255)      # 드론 조명을 받는 자리라 조금 밝고 따뜻하게
al = np.clip((cv2.GaussianBlur(mk(OL), (0, 0), 5) - .5) * 4 + .5, 0, 1)      # 모서리를 둥글게
# 2) 다리 조각: (앞으로 내디딘 다리, 뒤에 든 다리, 골반 가운데 x, 엉덩이 높이)
LEG = [([(205, 196), (234, 196), (238, 250), (238, 290), (245, 310), (238, 320), (220, 319), (207, 300), (205, 250)], [(172, 200), (207, 200), (207, 246), (202, 262), (199, 273), (180, 273), (170, 255)], 206, 203),
       ([(276, 188), (308, 186), (315, 225), (312, 252), (303, 280), (308, 312), (302, 326), (288, 325), (278, 305), (276, 282), (284, 250), (279, 222)], [(247, 188), (277, 188), (280, 222), (281, 250), (276, 272), (264, 278), (252, 266), (248, 240)], 279, 190),
       ([(322, 196), (349, 196), (350, 280), (350, 297), (338, 302), (320, 296), (322, 275), (322, 225)], [(349, 194), (377, 192), (376, 220), (374, 252), (373, 270), (362, 278), (350, 276), (349, 250)], 349, 199)]
legs = np.zeros_like(al)
for F_, B_, _, _ in LEG: legs = np.maximum(legs, np.maximum(mk(F_), mk(B_)))
hip = np.ones_like(al); hy = np.zeros(W * Q); xs = np.arange(W * Q) / Q
hy = np.where(xs < 243, 208, np.where(xs < 311, 197, np.where(xs < 328, 216, 206))); hy = cv2.GaussianBlur(hy.astype(np.float32).reshape(1, -1), (0, 0), 14)[0]      # 엉덩이까지는 몸에 붙여 둔다(다리와 겹쳐 틈이 없게)
yy = np.mgrid[0:H * Q, 0:W * Q][0] / Q; body = al * np.clip((hy[None] - yy) / 3 + .5, 0, 1); hand = mk([(176, 193), (192, 193), (194, 212), (180, 212)]) * al; body = np.maximum(body, hand)
def warp(img, a, m): return cv2.warpAffine(np.dstack([img * a[..., None] / 255, a]), m.astype(np.float32), (W * Q, H * Q), flags=cv2.INTER_LINEAR)
def put(d, s): return s + d * (1 - s[..., 3:])
def limb(P, cx, hy_, k, mir, dy):
    s = -1 if mir else 1; return warp(G, mk(P) * al, np.array([[s, 0, (2 * cx * Q if mir else 0)], [0, k, hy_ * Q * (1 - k) + dy * Q]]))
def pose(f, still=False):
    d = np.zeros((H * Q, W * Q, 4), np.float32); th = 2 * np.pi * f
    for n, (F_, B_, cx, hy_) in enumerate(LEG):
        ph = th + (0, .5, .25)[n]; dy = 0 if still else (1 - abs(np.cos(ph))) * -2.2      # 두 발이 모일 때 몸이 조금 뜬다
        L = []
        for side in (0, 1):      # 0 = 원래 앞에 있던 쪽
            u = .5 + .5 * np.cos(ph + np.pi * side); mir = side == 1 
            a = float(u > .5); fk = .74 + .26 * u; bk = 1.0 + .22 * u
            f1, b1 = limb(F_, cx, hy_, fk, mir, dy), limb(B_, cx, hy_, bk, side == 0, dy)
            L.append((u, f1 * a + b1 * (1 - a)))
        for u, s in sorted(L, key=lambda q: q[0]): sh = .78 + .22 * u; s = s.copy(); s[..., :3] *= sh; d = put(d, s)
    sway = 0 if still else 1.1 * np.sin(th); R = cv2.getRotationMatrix2D((280 * Q, 210 * Q), sway, 1); R[1, 2] += 0 if still else -(1 - abs(np.cos(th + .2))) * 2.2 * Q
    return put(d, warp(G, body, R))
CX0, CX1, CY0, CY1 = 150, 410, 58, 326; cells = [pose(0 if N == 12 else .25, True)] + [pose((i + .4) / N) for i in range(N)]; out = []
for c in cells:
    c = c[CY0 * Q:CY1 * Q, CX0 * Q:CX1 * Q]; c = cv2.resize(c, (CX1 - CX0, CY1 - CY0), interpolation=cv2.INTER_AREA); a = c[..., 3:]; sd = np.zeros(c.shape[:2], np.float32); cv2.ellipse(sd, (130, 250), (100, 13), 0, 0, 360, .42, -1); sd = cv2.GaussianBlur(sd, (0, 0), 6)[..., None]
    o = a + sd * (1 - a); rgb = np.where(o > 1e-3, (c[..., :3] + np.float32([.16, .10, .10]) * sd * (1 - a)) / np.maximum(o, 1e-3), 0); out.append((np.dstack([rgb[..., ::-1], o]).clip(0, 1) * 255).astype(np.uint8))
Image.fromarray(np.hstack(out), 'RGBA').save(OUT + 'firstin-s-aid%d.webp' % N, quality=86, method=4)
if N != 12: sys.exit()      # 컷 수만 바꿔 만들 때는 띠만
# 3) 빈 출입문: 문턱이 기울어진 만큼 눕혀 놓고 좌우의 성한 자리를 이어 메운다
m = cv2.warpAffine((mk(OL, 1, .5) * 255).astype(np.uint8), np.float32([[K, 0, OX], [0, K, OY]]), (B.shape[1], B.shape[0])); m = cv2.dilate(m, np.ones((7, 7))); cv2.fillPoly(m, [np.int32([(1311, 740), (1330, 733), (1408, 726), (1416, 738), (1418, 752), (1400, 772), (1385, 778), (1330, 776), (1322, 768)])], 255); x0, y0, x1, y1 = 1285, 560, 1470, 800; SL = -.17
sh = np.float32([[1, 0, 0], [-SL, 1, 0]]); P = B[y0:y1, x0:x1].copy(); gy, gx = np.mgrid[y0:y1, x0:x1]; Pm = m[y0:y1, x0:x1]; hh = y1 - y0 + 60; T = np.float32([[1, 0, 0], [-SL, 1, 0]]); p = cv2.warpAffine(P, T, (x1 - x0, hh), borderMode=1).astype(np.float32); pm = cv2.warpAffine(Pm, T, (x1 - x0, hh)) > 10; 
for y in range(hh):
    ok = np.where(~pm[y])[0]; bad = np.where(pm[y])[0]
    if len(bad) and len(ok) > 4:
        l = ok[ok < bad[0]][-5:]; r = ok[ok > bad[-1]][:5]; cl = np.median(p[y, l], 0) if len(l) else None; cr = np.median(p[y, r], 0) if len(r) else None; cl = cr if cl is None else cl; cr = cl if cr is None else cr; t = ((bad - bad[0]) / max(1, bad[-1] - bad[0]))[:, None]; p[y, bad] = cl * (1 - t) + cr * t
np.random.seed(3); f = cv2.GaussianBlur(p, (0, 0), 1.2) + cv2.GaussianBlur(np.random.normal(0, 7, p.shape[:2]).astype(np.float32), (0, 0), .8)[..., None]; back = cv2.warpAffine(f, np.float32([[1, 0, 0], [SL, 1, 0]]), (x1 - x0, y1 - y0), borderMode=1); floor = 741 - .17 * (gx - 1310); dk = np.clip((floor - gy) / 5, 0, 1) * np.clip((1412 - gx) / 3, 0, 1); back = back * (1 - dk[..., None]) + np.float32([20, 13, 14]) * (1 + .5 * np.clip((gy - 690) / 45, 0, 1))[..., None] * dk[..., None]; w = cv2.GaussianBlur(Pm, (0, 0), 1.2)[..., None] / 255.
B[y0:y1, x0:x1] = (P * (1 - w) + back * w).clip(0, 255); Image.fromarray(B[..., ::-1]).save(OUT + 'firstin-g-rescue-n-i-c4.jpg', quality=90)
# 4) 드론 조명을 받은 그림(s-lit-resc)에도 예전 세 사람이 남아 있어 같은 자리를 빈 출입문으로 바꾼다 → firstin-s-lit-resc2.webp
Li = np.array(Image.open(M + 'firstin-s-lit-resc.webp').convert('RGBA')).astype(np.float32); O = cv2.imread(M + 'firstin-g-rescue-n-i-c3.jpg').astype(np.float32)[645:645 + Li.shape[0], 900:1900, ::-1]; N = B[645:645 + Li.shape[0], 900:1900, ::-1].astype(np.float32)
df = cv2.GaussianBlur((np.abs(O - N).max(2) > 6).astype(np.float32), (0, 0), 1); near = np.zeros(df.shape, bool); near[0:150, 370:560] = True; q = near & (df < .01) & (Li[..., 3] > 60)
c = np.linalg.lstsq(np.c_[O[q], np.ones(q.sum())], Li[..., :3][q], rcond=None)[0]; T_ = (np.dstack([N, np.ones(df.shape, np.float32)]) @ c).clip(0, 255); w = np.clip(cv2.GaussianBlur(cv2.dilate((df > .05).astype(np.float32), np.ones((5, 5))), (0, 0), 1.2), 0, 1)[..., None]
Li[..., :3] = Li[..., :3] * (1 - w) + T_ * w; Image.fromarray(Li.clip(0, 255).astype(np.uint8), 'RGBA').save(OUT + 'firstin-s-lit-resc2.webp', quality=88)
