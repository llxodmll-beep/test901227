# 걸어 들어가는 진압대원 컷 — 미니어처 레퍼런스 대원(관창을 든 자세)의 다리를 허벅지 · 정강이로 나눠 걷게 한다
# 컷 9장(서 있음 1 + 걷기 8), 한 컷 248x332, 오른쪽을 본다 → taestep/media/firstin-s-ff4.png (firstin-s-ff3.png 와 같은 틀)
import cv2, numpy as np, os
exec(open('tools/firstin-deck/cut/nozzle.py', encoding='utf-8').read().split("W, H = 640, 640")[0])
man = man[:, ::-1].astype(np.float32); al = man[..., 3:] / 255; pm = np.dstack([man[..., :3] * al, man[..., 3:]]); H0, W0 = pm.shape[:2]
PAD = 140; pm = cv2.copyMakeBorder(pm, 40, 60, PAD, PAD, cv2.BORDER_CONSTANT); H1, W1 = pm.shape[:2]; o = lambda p: [(x + PAD, y + 40) for x, y in p]
def part(p):
    m = np.zeros((H1, W1), np.uint8); cv2.fillPoly(m, [np.int32(o(p))], 255); return pm * (cv2.GaussianBlur(m, (0, 0), .8)[..., None] / 255.)
LT, LS = part([(60, 318), (146, 318), (142, 380), (136, 452), (60, 452)]), part([(50, 425), (140, 425), (150, 600), (50, 600)])
RT, RS = part([(138, 318), (225, 318), (225, 448), (143, 448), (139, 380)]), part([(140, 420), (260, 420), (260, 600), (146, 600)])
TO = part([(0, 0), (358, 0), (358, 330), (222, 333), (210, 345), (74, 345), (60, 322), (0, 322)])
def rot(im, c, a, dy=0):
    A = cv2.getRotationMatrix2D(o([c])[0], a, 1); A[1, 2] += dy; return cv2.warpAffine(im, A, (W1, H1), flags=cv2.INTER_LINEAR), A
def leg(T, S, hip, knee, th, kn, dy):
    t, A = rot(T, hip, th, dy); k = A @ np.float64([*o([knee])[0], 1]); s0 = o([knee])[0]; B = cv2.getRotationMatrix2D((float(s0[0]), float(s0[1])), th - kn, 1); B[:, 2] += k - s0
    return cv2.warpAffine(S, B, (W1, H1), flags=cv2.INTER_LINEAR), t
def over(d, s): return s + d * (1 - s[..., 3:] / 255.)
out = np.zeros((332, 248 * 9, 4), np.float32)
for f in range(9):
    p = (f - 1) / 8 * 2 * np.pi; d = np.zeros_like(pm); w = 0 if f == 0 else 1; dy = 7 * w * abs(np.sin(p))
    sw = lambda q: (21 * np.sin(q) * w, (34 * max(0, np.cos(q)) + 5) * w)             # 엉덩이 각(+ = 앞), 무릎 굽힘(다리가 앞으로 나갈 때)
    for T, S, hip, knee, q in ((RT, RS, (180, 335), (178, 432), p + np.pi), (LT, LS, (105, 335), (100, 434), p)):
        a, b = sw(q); s, t = leg(T, S, hip, knee, a, b, dy); d = over(d, s); d = over(d, t)
    d = over(d, rot(TO, (150, 330), 1.2 * np.sin(p) * w, dy)[0])
    k = 286 / 530.; n = cv2.resize(d, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); cw = int((PAD + 146) * k); foot = int((40 + 566) * k)
    c = np.zeros((332, 248, 4), np.float32); sh = np.zeros((332, 248), np.float32); cv2.ellipse(sh, (126, 312), (56, 9), 0, 0, 360, 95, -1); c[..., 3] = cv2.GaussianBlur(sh, (0, 0), 3)
    x, y = 124 - cw, 312 - foot; X0, X1 = max(0, x), min(248, x + n.shape[1]); Y0_, Y1 = max(0, y), min(332, y + n.shape[0])
    z = c[Y0_:Y1, X0:X1]; c[Y0_:Y1, X0:X1] = over(z, n[Y0_ - y:Y1 - y, X0 - x:X1 - x]); out[:, f * 248:(f + 1) * 248] = c
a = out[..., 3:] / 255; rgb = np.where(a > .004, out[..., :3] / np.maximum(a, .004), 0)
cv2.imwrite('taestep/media/firstin-s-ff4.png', np.dstack([rgb, out[..., 3]]).clip(0, 255).astype(np.uint8))
