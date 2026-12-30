"""3쪽 평가관 모니터 속 불도 같은 불로(2026-12-30). 모니터마다 큰 그림(cmd-n)과 자리를 맞춘 뒤 cut/win 조각을 얹는다. python3 judges.py <원본 mp4> <cut/win> <나올 폴더>"""
import sys, os, glob, numpy as np, cv2, refire
from PIL import Image
F = np.float32; c_ = lambda a: np.clip(a, 0, 1); M = refire.M_; base = np.asarray(Image.open(M + 'g-cmd-n-i-c9h-k.webp').convert('RGB'))[..., ::-1].copy(); os.makedirs(sys.argv[3], exist_ok=True)
v = cv2.VideoCapture(sys.argv[1]); f0 = v.read()[1]; v.set(1, 0); H, W = f0.shape[:2]; P = []
for x0, y0, x1, y1 in ((80, 0, 500, 290), (520, 0, 975, 290)):
    m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = 255; A, n = refire.reg(f0, base, m); print(n, A); B = cv2.warpAffine(base, A, (W, H), flags=cv2.INTER_AREA).astype(F) / 255
    X_, Y_, X2, Y2 = (87, 41, 459, 280) if x0 < 300 else (540, 41, 945, 281); s = np.zeros((H, W), np.uint8); s[Y_:Y2, X_:X2] = 255; z = np.hypot(A[0, 0], A[1, 0])
    poly = lambda p, b: cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(F(p) @ A[:, :2].T + A[:, 2])], 255).astype(F) / 255, (0, 0), b)
    o = poly([(1160, 505), (1330, 500), (1340, 440), (1450, 330), (1600, 150), (1760, 6), (1340, 6), (1330, 120), (1290, 250), (1296, 340), (1180, 372), (1150, 400)], 5); w = poly([(1186, 418), (1300, 405), (1300, 480), (1186, 490)], .5); P.append((A, B, s.astype(F)[..., None] / 255, o[..., None], w[..., None], z))
S = [cv2.imread(q, -1).astype(F) / 255 for q in sorted(glob.glob(sys.argv[2] + '/*.png'))]; N = int(v.get(7)); X0, Y0, X1, Y1 = 1090, -170, 1770, 510
for f in range(N):
    im = v.read()[1].astype(F) / 255; u = f * 120 / N % 60; q = S[int(u)] * (1 - u % 1) + S[(int(u) + 1) % 60] * (u % 1)
    for A, B, s, o, w, z in P:
        a = q[..., 3:]; k = (X1 - X0) / q.shape[1]; r = c_(cv2.warpAffine(np.dstack([q[..., :3] * a, a]), A @ np.vstack([F([[k, 0, X0], [0, k, Y0]]), [0, 0, 1]]), (W, H), flags=cv2.INTER_AREA)); df = cv2.GaussianBlur(np.abs(im - B).max(2), (0, 0), 1.2)[..., None]; m = o; n = im * (1 - m) + B * m; n = n * (1 - w * .9) + F([.06, .09, .18]) * w * .9; n = n * (1 - r[..., 3:]) + r[..., :3]; im = im * (1 - s) + n * s
    cv2.imwrite('%s/%05d.png' % (sys.argv[3], f), (c_(im) * 255).round().astype(np.uint8), [16, 1])
