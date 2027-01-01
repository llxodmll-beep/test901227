"""표지 뒤쪽 굴절 사다리를 왼쪽으로 옮기고 지붕선까지 잇는다(2027-01-02 사용자 지적: 불꽃에 가려 공중에 끊겨 보임). cv/base1.png → cv/base.png"""
import os, sys, cv2, numpy as np
os.environ['SH'] = '0'; os.environ['BASE'] = 'base1.png'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cover_live as L
F = np.float32; J = L.J.copy(); H, W = J.shape[:2]; DX = -58; X, Y = L.X, L.Y; S0 = L.S0
# 사다리 떼기: 안쪽 모양 + 바탕과의 차이
P = np.maximum.reduce([L.pl([(1284, 254), (1302, 168)], 31, .8), L.pl([(1303, 163), (1374, 124)], 25, .8), L.pg([(1365, 103), (1408, 103), (1408, 138), (1365, 138)], .8), L.pg([(1291, 150), (1322, 150), (1322, 176), (1291, 176)], .8)])
df = np.abs(J - S0).max(2); A = np.clip(P * 1.2, 0, 1) * np.clip((df - 10) / 26, 0, 1); core = np.maximum(L.pl([(1288, 250), (1306, 172)], 13, .8), L.pl([(1306, 160), (1372, 128)], 9, .8)); A = np.maximum(A, core)
JA = L.JA * (1 - np.clip(A * 2, 0, 1)); only = np.clip((X - 1400) / 6, 0, 1) * np.clip((Y - 120) / 5, 0, 1); d = np.clip((X + .0 - (1400 + (Y - 125) * 1.05)) / 1., -400, 400)
# 뒤 사다리의 물줄기만(다른 두 줄기와 떨어진 곳)
jm = np.zeros((H, W), F); a, b, c = map(lambda q: np.array(q, float), L.JET[1][:3])
for t in np.linspace(0, 1, 120): p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c; cv2.circle(jm, (int(p[0]), int(p[1])), int((7 + 67 * t) * .60), 1., -1, cv2.LINE_AA)
jr = np.zeros((H, W), F); a, b, c = map(lambda q: np.array(q, float), L.JET[2][:3])      # 오른쪽 사다리차 물줄기는 건드리지 않는다
for t in np.linspace(0, 1, 120): p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c; cv2.circle(jr, (int(p[0]), int(p[1])), int((8 + 44 * t) * .62), 1., -1, cv2.LINE_AA)
jm = cv2.GaussianBlur(jm, (0, 0), 2) * (1 - cv2.GaussianBlur(jr, (0, 0), 2)) * np.clip((272 - Y) / 14, 0, 1); J2 = JA * jm
# 기둥 잇기: 곧은 마디(y 196~246)를 기울기대로 아래로 이어 붙인다
B, BA = J.copy(), A.copy(); cut = 246; sl = (1284 - 1302) / (254 - 168.); n = 46
for y in range(cut, 330):
    k = (y - cut) % (2 * n); ys = cut - 1 - (k if k < n else 2 * n - 1 - k); dx = sl * (ys - y); M = F([[1, 0, -dx], [0, 1, 0]]); B[y] = cv2.warpAffine(J[ys:ys + 1], M, (W, 1)); BA[y] = cv2.warpAffine(A[ys:ys + 1], M, (W, 1))
warm = np.clip((Y - 215) / 90, 0, 1)[..., None]; B = B * (1 - warm * F([.42, .24, .06]))      # 아래로 갈수록 불빛을 받는다
sh = lambda I: cv2.warpAffine(I, F([[1, 0, DX], [0, 1, 0]]), (W, H)); rf = np.clip(L.yr + 1 - Y, 0, 1)[..., None]
_old = np.clip(cv2.GaussianBlur(cv2.dilate(np.maximum(np.maximum(P, core), np.clip(jm * 1.4, 0, 1) * (L.JA > .03)), np.ones((7, 7))), (0, 0), 2) * 1.3, 0, 1)[..., None] * rf
# 새 바탕: 실제 화재 사진 같은 불 · 연기(r1)와 문 안쪽 공장(d1)
bg = F(cv2.imread('clean0.png')); Rf = F(cv2.resize(cv2.imread('r1/out.png'), (871, 490), interpolation=cv2.INTER_AREA)); m = np.zeros((H, W), F); m[:, 1085:] = 1; m *= np.clip(L.yr + 2 - Y, 0, 1)
hole = L.pg([(1168, 300), (1330, 292), (1400, 262), (1500, 270), (1610, 305), (1560, 322), (1480, 328), (1400, 346), (1310, 340), (1230, 316)], 4); m = np.maximum(np.clip(m * np.clip((X - 1070) / 50, 0, 1), 0, 1), hole)[..., None]; Z = bg.copy(); d = J[10:80, 990:1070].reshape(-1, 3).mean(0) - Rf[10:80, 41:131].reshape(-1, 3).mean(0); k = np.clip(1.6 - Rf[..., 1:].max(2) / 16, 0, 1); k = cv2.GaussianBlur(k, (0, 0), 3)[..., None]; print('하늘 색 맞춤', d); Rf = np.clip(Rf + d * k, 0, 255); Z[:490, 1049:] = Rf; bg = bg * (1 - m) + Z * m
Df = F(cv2.resize(cv2.imread('d1/out.png'), (224, 126), interpolation=cv2.INTER_AREA)); Df = np.clip(Df + .5 * (Df - cv2.GaussianBlur(Df, (0, 0), 1.0)), 0, 255); m = np.zeros((126, 224), F); m[24:116, 75:181] = 1; m = cv2.GaussianBlur(m, (0, 0), .7)[..., None]; bg[357:483, 1204:1428] = bg[357:483, 1204:1428] * (1 - m) + Df * m
q = L.lad0 if hasattr(L, 'lad0') else None; lad = L.pl([(1530, 400), (1655, 275)], 42)[..., None] * np.clip(np.abs(J - S0).max(2) / 30, 0, 1)[..., None]; cv2.imwrite('base_bg.png', np.uint8(np.clip(bg, 0, 255)))
wat = lambda I, a: I * np.clip(a * 1.6 - .5, 0, 1)[..., None] + F([240, 231, 228]) * (1 - np.clip(a * 1.6 - .5, 0, 1))[..., None]
oj = np.zeros((H, W), F); cv2.polylines(oj, [np.int32([(1406, 130), (1470, 160), (1530, 232), (1560, 290)])], False, 1., 96); jn = np.zeros((H, W), F); [cv2.circle(jn, (int((1 - t) ** 2 * 1646 + 2 * t * (1 - t) * 1560 + t * t * 1478), int((1 - t) ** 2 * 250 + 2 * t * (1 - t) * 250 + t * t * 322)), int(5 + 15 * t), 1., -1, cv2.LINE_AA) for t in np.linspace(0, 1, 120)]; oj = cv2.GaussianBlur(oj, (0, 0), 2) * (1 - np.clip(cv2.GaussianBlur(jn, (0, 0), 1.5) * 1.4, 0, 1)); oth = np.clip(L.JA * (1 - np.clip(oj * 1.5, 0, 1)) * (1 - np.clip(jm * 1.5, 0, 1)) * 1.1, 0, 1)[..., None]      # 그대로 둘 왼쪽 · 오른쪽 물줄기는 사다리 앞에
ba, bb = sh(BA)[..., None] * rf, sh(B); O = bg * (1 - ba) + bb * ba; ja = sh(J2)[..., None] * rf; O = O * (1 - ja) + np.minimum(sh(wat(J, J2)) + 4, 255) * ja; O = O * (1 - oth) + wat(J, oth[..., 0]) * oth
cv2.imwrite('base.png', np.uint8(np.clip(O, 0, 255)))
