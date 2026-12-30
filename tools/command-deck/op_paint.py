"""밑그림(op_guide.py)을 교안 그림체로 다듬는다: 색 맞춤 · 외곽선 · 틈새 그늘 · 때 · 철판 결. python op_paint.py <폴더>  → <차>_p.png(자홍 바탕)"""
import sys, cv2, numpy as np
F = np.float32; d = sys.argv[1]; R = np.random.RandomState(5)
def nz(h, w, k): return cv2.resize(F(R.standard_normal((h // k + 2, w // k + 2))), (w, h), interpolation=cv2.INTER_CUBIC)
for n in sys.argv[2:] or ('tank', 'pump', 'resc', 'bus', 'cmd'):
    a = cv2.imread(f'{d}/{n}_a.png', cv2.IMREAD_UNCHANGED); h, w = a.shape[:2]; al = F(a[..., 3]) / 255; c = F(a[..., :3]); U = lambda x, s: cv2.GaussianBlur(F(x), (0, 0), s)
    fill = np.where(al[..., None] > .5, c, 0); wt = F(al > .5); g0 = fill.mean(2); bg = U(g0, 9) / (U(wt, 9) + 1e-3)      # 둘레 밝기
    hsv = cv2.cvtColor(c / 255, cv2.COLOR_BGR2HSV); H_, S_, V_ = hsv[..., 0], hsv[..., 1], hsv[..., 2]; org = (S_ > .45) & (H_ < 32) & (V_ > .35); red = org & (H_ < 8); H2 = np.where(org & ~red, 19 + (H_ - 14) * .35, H_); isc = n == 'cmd'; H2 = np.where(red & isc, 357., H2); hsv = np.dstack([H2, np.clip(np.where(org, S_ * 1.12, S_), 0, 1), np.where(org, V_ ** 1.18 * .93, np.where(S_ < .25, V_ ** 1.25 * .90, V_))]); c = cv2.cvtColor(F(hsv), cv2.COLOR_HSV2BGR) * 255
    g = c.mean(2) * al; lum = g + 1; ed = np.zeros((h, w), F)      # 모서리 선: 밝기 · 색이 바뀌는 자리
    for ch in range(3): q = U(c[..., ch] * al, .7); ed = np.maximum(ed, np.hypot(cv2.Sobel(q, cv2.CV_32F, 1, 0), cv2.Sobel(q, cv2.CV_32F, 0, 1)))
    ln = np.clip((ed - 34) / 150, 0, 1) ** .8; ln = U(ln, .55); out = np.clip(al - cv2.erode(al, np.ones((5, 5))), 0, 1)
    det = np.clip((g - U(g, 2.2)) / 40, -1, 1); ao = np.clip((U(g, 14) - g) / 110, 0, .55)      # 틈새는 어둡게
    yy, xx = np.mgrid[0:h, 0:w].astype(F); Y, X = np.nonzero(al > .5); low = np.zeros(w, F); bot = np.array([Y[X == x].max() if (X == x).any() else 0 for x in range(w)], F); bot = U(bot[None], 25)[0]; down = np.clip(1 - (bot[None] - yy) / (h * .30), 0, 1) ** 1.6
    dirt = np.clip(.55 + .35 * nz(h, w, 70) + .25 * nz(h, w, 22) + .12 * nz(h, w, 7), 0, 1.3); streak = np.clip(cv2.GaussianBlur(F(R.standard_normal((h, w))), (0, 0), sigmaX=1.1, sigmaY=16) * 5.5, 0, 1) * .5; k = np.clip(down * dirt * .40 + streak * .12, 0, .5)[..., None]
    grain = (nz(h, w, 3) * .012 + nz(h, w, 40) * .022)[..., None]
    c = c * (1 + .34 * det[..., None]) * (1 - .55 * ao[..., None]) * (1 + grain); c = c * (1 - k) + F([70, 84, 98]) * k; c = c * (1 - .62 * ln[..., None]) + F([18, 20, 26]) * .62 * ln[..., None]; c = c * (1 - .80 * U(out, .6)[..., None]) + F([16, 18, 24]) * .80 * U(out, .6)[..., None]
    hi = np.clip((g - cv2.warpAffine(g, np.float32([[1, 0, 1.6], [0, 1, 2.2]]), (w, h))) / 90, 0, 1)[..., None] * F(cv2.erode(al, np.ones((5, 5))))[..., None]; c = c + (255 - c) * hi * .28; c = np.clip(c, 0, 255)
    o = c * al[..., None] + F([255, 0, 255]) * (1 - al[..., None]); cv2.imwrite(f'{d}/{n}_p.png', np.clip(o, 0, 255).astype(np.uint8)); print(n)
