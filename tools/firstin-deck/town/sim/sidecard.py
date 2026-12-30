"""방면 카드(s-dx-sideA · sideB · face)의 불을 새 드론 영상에서 옮긴다(2026-12-30).  python3 sidecard.py <옛 영상(ffv1)> <새 장 폴더> <나올 폴더>"""
import sys, os, glob, numpy as np, cv2, refire
from PIL import Image
F = np.float32; O = {}; v = cv2.VideoCapture(sys.argv[1]); i = 0; W = set(range(0, 105, 6)) | set(range(456, 584, 12)) | {583}
while True:
    ok, a = v.read()
    if not ok: break
    if i in W and os.path.exists('%s/%05d.png' % (sys.argv[2], i)): O[i] = a
    i += 1
for n in ('s-dx-sideA-ia', 's-dx-sideA-ta', 's-dx-sideB-ia', 's-dx-sideB-ta', 's-dx-face-ib', 's-dx-face-tb'):
    a = np.asarray(Image.open(refire.M_ + n + '.webp').convert('RGB'))[..., ::-1].copy(); B = max(((refire.reg(a, O[k]), k) for k in (range(66, 105, 6) if 'sideB' in n else [k for k in O if k < 30 or k > 540])), key=lambda q: q[0][1]); (A, c), k = B; new = cv2.imread('%s/%05d.png' % (sys.argv[2], k)); d = np.abs(new.astype(F) - O[k].astype(F)).max(2); m = cv2.GaussianBlur(cv2.dilate((d > 14).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(F), (0, 0), 1.5); q = lambda z: cv2.warpAffine(z, A, a.shape[1::-1], flags=cv2.INTER_CUBIC); m = np.clip(q(m), 0, 1)[..., None]; r = a * (1 - m) + q(new) * m; Image.fromarray(r.clip(0, 255).astype(np.uint8)[..., ::-1]).save('%s/firstin-%s-w.webp' % (sys.argv[3], n), quality=90, method=6); print(n, k, c, round(float(np.hypot(A[0, 0], A[1, 0])), 2))
