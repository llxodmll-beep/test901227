"""17장 「3 진화 뒤」 — 창 하나에만 옅게 있던 그을음을 위층 · 옥상 턱까지 크게 번지게(2026-12-26 사용자 요청 「그을음 더 심하게」) → iso/s-fire-c-burnt2.jpg
바탕 = 16장 건물 그림(s-sec-b-c-bldg.jpg)의 불난 창 둘레. python3 tools/iso-ref/soot.py"""
import cv2, numpy as np, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../taestep/media/iso/'); X, Y, CW, CH, K = 352, 192, 470, 309, 3
o = cv2.imread(R + 's-sec-b-c-bldg.jpg')[Y:Y + CH, X:X + CW]; im = cv2.resize(o, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32); im += (im - cv2.GaussianBlur(im, (0, 0), 2.2)) * .4
H, W = im.shape[:2]; yy, xx = np.mgrid[:H, :W].astype(np.float32); xx = xx / K + X; yy = yy / K + Y; rng = np.random.default_rng(11); G = cv2.GaussianBlur
def noise(sx, sy): v = G(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=sx * K, sigmaY=sy * K); return v / v.std()
n1, n2, n3 = noise(15, 20), noise(5, 11), noise(1.3, 4); wl, wr = 414., 538.; top = 399 - (xx - wl) * .115; bot = top + 79; cx = 478.
u = np.clip((top - yy) / 185, 0, 1.3); mid = cx + 34 * u; hw = 72 + 62 * u ** .75 + 8 * n1 + 4 * n2; edge = np.clip((hw - np.abs(xx - mid)) / (20 + 44 * u) + .12, 0, 1); edge = edge * edge * (3 - 2 * edge)
plume = edge * (yy < top + 6) * np.clip(1.22 - .42 * u + .09 * n1, 0, 1)                      # 창 위로 치솟은 자국
d = np.hypot(np.maximum(np.maximum(wl - xx, xx - wr), 0), np.maximum(np.maximum(top - yy, yy - bot), 0) * 1.2) + 9 * n1 + 4 * n2; halo = np.clip(1 - d / 58, 0, 1) ** 1.1 * .96
drip = np.clip(1 - np.maximum(yy - bot, 0) / 62, 0, 1) * (yy > bot - 2) * np.clip((noise(2.2, 26) + .1) / 1.7, 0, 1) * (xx > wl - 8) * (xx < wr + 8) * .72      # 물에 씻겨 흘러내린 자국
a = np.clip(1 - (1 - plume * .95) * (1 - halo) * (1 - drip), 0, 1) * np.clip(1 + .08 * n2 + .07 * n3, .6, 1.2)
P = lambda q: G(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32((np.float32(q) - (X, Y)) * K)], 255, cv2.LINE_AA), (0, 0), 2.).astype(np.float32) / 255
hole = P([(427, 405), (527, 393), (527, 455), (427, 467)]); up = P([(419, 263), (528, 250), (528, 319), (419, 331)]); a = np.clip(G(a.astype(np.float32), (0, 0), 1.4), 0, .94)
im = im * (1 - hole[..., None] * .35); a = a * (1 - hole) ; a = np.maximum(a * (1 - up * .10), up * .0); a = a[..., None]; res = im * (1 - a) + (im * .09 + np.float32([17, 19, 22])) * a
# 가는 연기 — 그을음에 묻히지 않게 다시 얹는다
sm = np.zeros((H, W), np.float32)
for k, s in ((0, 5.), (1, 3.)):
    for t in np.linspace(0, 1, 260): x = 482 + 46 * t + 9 * np.sin(t * 6 + k * 1.7) * (.3 + t); y = 445 - 190 * t; cv2.circle(sm, (int((x - X) * K), int((y - Y) * K)), int((s + 9 * t) * K / 2), float(.30 * (1 - t) ** .8 + .02), -1)
sm = G(sm, (0, 0), 4.5 * K) * np.clip(1 + .32 * noise(5, 7), .3, 1.6); sm = np.clip(sm * 1.5, 0, .55)[..., None]; res = res * (1 - sm) + np.float32([196, 192, 190]) * sm
res = cv2.resize(res.clip(0, 255).astype(np.uint8), (1052, 692), interpolation=cv2.INTER_AREA); cv2.imwrite(R + 's-fire-c-burnt2.jpg', res, [1, 92])
