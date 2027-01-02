# -*- coding: utf-8 -*-
"""19쪽 왼쪽 그림(2027-01-02 사용자 요청 「지휘차가 아니라 현장이 먼저 보이게」): 불난 공장 안 작업자 2명 고립 + 작게 도착하는 지휘차. 불은 그려 둔 불꽃 세 장을 이어 흘리고(wide16.py 3판과 같은 방식) 연기만 천천히 오른다. 나머지는 고정.
  python hero19.py still 번호… | <시작> <간격>   → e19/o/%04d.jpg (192장, 24장/초, 처음과 끝이 이어진다)"""
import sys, os, math, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/'); F = np.float32; W, H, N = 840, 1296, 192; Y, X = np.mgrid[0:H, 0:W].astype(F); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s); w_ = round(1536 * W / H); x0 = (1024 - w_) // 2
ld = lambda p: F(cv2.resize(cv2.imread(p)[:, x0:x0 + w_], (W, H), interpolation=cv2.INTER_AREA)); B = ld('e19/hero_logo.png'); P = lambda p, b: bl(F(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32([((x - x0) * W / w_, y * H / 1536) for x, y in p])], 255)) / 255, b)
rs = np.random.RandomState(3)
def tile(s, k=5):
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        f = s * 2 ** o
        for _ in range(7): a, b = rs.randint(-f, f + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = tile(3), tile(3), tile(9, 3); smp = lambda T, u, v, sc: cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR)
RK = P([(690, 400), (880, 395), (1024, 415), (1024, 800), (880, 740), (735, 690), (690, 560)], 3); K = 1.0
def lay(p):
    q = ld(p); d = q - B; m = np.clip((d.max(2) - 14) / 40, 0, 1) * np.clip((q[..., 2] - q[..., 0] - 40) / 55, 0, 1) * RK; m = np.clip(bl(m, .8) * 1.3, 0, 1); k = cv2.dilate(m, np.ones((13, 13))) > .25; h = np.zeros((H, W), F)
    for y in range(H - 2, -1, -1): h[y] = np.where(k[y], h[y + 1] + 1, 0)
    return q, m, np.minimum(bl(h, 8), 150)
LY = [lay('e19/%s/out.png' % k) for k in ('f1', 'f2', 'f3')]; SEQ = ((0, 2, 1, 0, 1, 2, 0, 1), (1, 0, 2, 1, 2, 0, 1, 2)); BASE = np.minimum.reduce([l[0] for l in LY]); BK = np.maximum.reduce([l[1] for l in LY]); BK = np.clip(bl(cv2.dilate(BK, np.ones((9, 9))), 4), 0, 1)[..., None]; BG = B * (1 - BK * .55) + np.minimum(BASE, B) * BK * .55      # 불타는 선반은 그을린 바탕
SM = P([(540, -10), (1034, -10), (1034, 262), (900, 250), (860, 300), (760, 300), (560, 296)], 9) * np.clip((112 - B.mean(2)) / 40, 0, 1); SM = bl(SM * (np.ptp(B, 2) < 60), 5)
def tongues(t):
    C = np.zeros((H, W, 3), F); A = np.zeros((H, W), F)
    for s in (0, 1):
        v = t + s * .5; n = int(math.floor(v)) % 8; f = v - math.floor(v); w = 1 - abs(2 * f - 1); w = w * w * (3 - 2 * w)
        if w < .004: continue
        q, m, h = LY[SEQ[s][n]]; hh = h / 75; up = (f - .5) * (14 + 62 * hh); sway = (smp(T1, X + 90 * s, Y + 125 * t, 250.) * 5 + smp(T3, X + 40 * s, Y + 125 * t, 125.) * 2) * np.clip(hh, .12, 1.6); mx, my = F(X + sway), F(Y + up); r = lambda a: cv2.remap(a, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        e = smp(T2, X + 60 * s, Y + 125 * t, 250.); a = np.clip(np.clip(r(m), 0, 1) * np.clip(1.35 + .32 * e - hh * .16 * (1.9 - f), 0, 1) * w, 0, 1); C += np.clip(r(q), 0, 255) * np.dstack([a ** 1.8, a ** 1.35, a ** .6]); A += a
    return C, np.clip(A, 0, 1)
WK = P([(240, 540), (420, 530), (560, 480), (690, 400), (760, 420), (720, 560), (760, 880), (560, 900), (240, 900)], 4)      # 작업자: 불빛만 받는다
def frame(i):
    t = i / 24.; Z = BG.copy(); o = np.zeros_like(Z)
    for s in (0, 1):
        v = t / 4 + s * .5; f = v - math.floor(v); w = 1 - abs(2 * f - 1); w = w * w * (3 - 2 * w); n = smp(T1, X, Y + 37.5 * t, 300.) * 5; o += cv2.remap(B, F(X - (f - .5) * 26 + n), F(Y + (f - .5) * 64 + n * .6), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) * w
    Z = Z * (1 - SM[..., None]) + np.minimum(o, 120) * SM[..., None]; q, m = tongues(t); m = m * RK; q = q * RK[..., None]; pw = .86 + .07 * math.sin(6.2832 * t * 1.25) + .05 * math.sin(6.2832 * t * 2.875 + 1); gl = (bl(q, 70) * .9 + bl(q, 16) * .25) / 255 * pw; gl *= (1 - .35 * WK)[..., None]
    Z = (Z + (Z + 8) * gl * F([.25, .8, 1.9])) * (1 - .72 * m[..., None]); Z = 255 - (255 - np.clip(Z, 0, 255)) * (255 - np.clip(q, 0, 255)) / 255
    for (x, y), k in (((752, 950), 0), ((806, 944), .5)): a = .5 + .5 * math.sin(6.2832 * (1.5 * t + k)); x, y = (x - x0) * W / w_, y * H / 1536; Z += (np.exp(-(((X - x) / 20) ** 2 + ((Y - y) / 10) ** 2)) * 60 * (a - .3) + np.exp(-(((X - x) / 34) ** 2 + ((Y - y - 120) / 90) ** 2)) * 22 * (a - .4))[..., None] * F([.15, .15, 1])
    return np.uint8(np.clip(Z, 0, 255))
if __name__ == '__main__':
    st = sys.argv[1] == 'still'; os.makedirs('e19/o', exist_ok=True)
    for i in ([int(k) for k in sys.argv[2:]] if st else range(int(sys.argv[1]), N, int(sys.argv[2]))): cv2.imwrite(('e19/st_%03d.png' if st else 'e19/o/%04d.jpg') % i, frame(i), [] if st else [1, 97])
