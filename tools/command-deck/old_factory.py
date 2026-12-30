"""4 · 5쪽 바탕 그림의 새것 같은 공장을 오래 쓰고 그을린 건물로(2026-12-30 사용자 지적 「공장 건물이 너무 깨끗하지 않아」).
건물만 다시 그린 두 조각(R 불난 공장 · L 옆 공장)을 원래 그림에 맞춰 얹는다. 사람 · 차 · 수관 · 문 안쪽은 원래 그림 그대로.
python3 old_factory.py <원래 3344x1882> <R.png> <L.png> <나올 그림>"""
import sys, cv2, numpy as np
A = cv2.imread(sys.argv[1]).astype(np.float32); H, W = A.shape[:2]; K = W / 2576; G = lambda m, s: cv2.GaussianBlur(m, (0, 0), s)
def piece(f, x0, y0, x1, y1):
    b = cv2.imread(f); b = cv2.resize(b, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); a = A[y0:y1, x0:x1]
    e = lambda im: cv2.resize(np.hypot(cv2.Sobel(G(im.mean(2), 2), 5, 1, 0), cv2.Sobel(G(im.mean(2), 2), 5, 0, 1)), None, fx=.5, fy=.5); M = np.eye(2, 3, dtype=np.float32)
    try: c, M = cv2.findTransformECC(e(a), e(b), M, cv2.MOTION_AFFINE, (3, 80, 1e-5), None, 5); print(f, 'ECC', round(c, 3), M.round(3).tolist())
    except cv2.error as x: print('ECC 실패', x)
    M[:, 2] *= 2; b = cv2.warpAffine(b, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); s = b - G(b, 1.6); o = A.copy(); o[y0:y1, x0:x1] = (b + s * .5).clip(0, 255); return o
R, L = piece(sys.argv[2], 1360, 110, 3344, 1226), piece(sys.argv[3], 0, 60, 1680, 1005)
P = lambda q: np.array([[round(x * K), round(y * K)] for x, y in q], np.int32)
def poly(q, s): m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [P(q)], 1); return G(m, s)
# 파란 지붕: 원래 색기를 조금 돌려준다
rf = poly([(1098, 138), (1935, 132), (1800, 315), (1160, 345), (1075, 225)], 6)[..., None]; q = cv2.cvtColor(R / 255, cv2.COLOR_BGR2LAB); a = cv2.cvtColor(A / 255, cv2.COLOR_BGR2LAB); q[..., 1:] = q[..., 1:] * .58 + a[..., 1:] * .42; R = R * (1 - rf) + cv2.cvtColor(q, cv2.COLOR_LAB2BGR) * 255 * rf
mL = poly([(-20, 60), (1075, 60), (1075, 715), (760, 715), (700, 738), (-20, 738)], 9); mR = poly([(1055, 95), (2600, 95), (2600, 690), (2440, 696), (2060, 712), (1880, 709), (1200, 709), (1190, 716), (1055, 716)], 5)
door = poly([(1664, 490), (2030, 490), (2030, 724), (1664, 724)], 4); crew = poly([(1695, 605), (2005, 605), (2005, 735), (1695, 735)], 5); mR = mR * (1 - np.maximum(door, crew))
o = A * (1 - mL[..., None]) + L * mL[..., None]; o = o * (1 - mR[..., None]) + R * mR[..., None]; cv2.imwrite(sys.argv[4], o.clip(0, 255).astype(np.uint8))
