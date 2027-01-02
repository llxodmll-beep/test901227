# -*- coding: utf-8 -*-
"""3부 3 · 5 · 6단계 표지 배경(cvx/bg*.png 1920×1080)의 불 · 연기 · 김 · 바닥 빛이 흐르는 8초 되풀이. python stage_live.py <bg3|bg5|bg6> still 번호… | <시작> <간격> → cvx/o_<k>/%04d.jpg (192장)"""
import sys, os, math, cv2, numpy as np
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/181949613437/scratchpad/cvx'); F = np.float32; W, H, N = 1920, 1080, 192; K = sys.argv[1]; I = F(cv2.resize(cv2.imread(K + '.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)); I = np.clip(I, 0, 255); Y, X = np.mgrid[0:H, 0:W].astype(F); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
def pg(P, b): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(x * 3, y * 3) for x, y in P])], 255); return bl(F(m) / 255, b)
# 자리는 640×360 좌표
SM = {'bg3': [(478, 112), (466, 60), (500, 0), (645, -20), (645, 120), (600, 132), (560, 128)], 'bg5': [(536, 78), (508, 20), (510, -20), (645, -20), (645, 50), (600, 78)], 'bg6': [(508, 150), (500, 60), (545, 0), (640, -10), (640, 170), (560, 175)]}[K]
FR = {'bg3': [(392, 205), (392, 150), (470, 110), (480, 95), (600, 110), (610, 200), (480, 212)], 'bg5': [(532, 112), (532, 52), (610, 48), (610, 112)], 'bg6': None}[K]; BODY = {'bg3': [(300, 180, 415, 360), (415, 192, 620, 335)], 'bg5': [(355, 55, 625, 360), (325, 125, 400, 235)], 'bg6': [(318, 160, 500, 360), (566, 152, 640, 250)]}[K]
B, G, R = I[..., 0], I[..., 1], I[..., 2]; hot = np.clip((R - B - 80) / 70, 0, 1) * np.clip((R - 140) / 60, 0, 1); HM = np.zeros((H, W), F) if FR is None else np.clip(bl(cv2.dilate(hot, np.ones((9, 9))), 4) * 1.4, 0, 1) * pg(FR, 5)
body = np.zeros((H, W), F)
for x0, y0, x1, y1 in BODY: body[y0 * 3:y1 * 3, x0 * 3:x1 * 3] = 1
body = bl(body, 9)
dark = np.clip((95 - (R + G + B) / 3) / 30, 0, 1) * np.clip(1 - (np.maximum(B, R) - np.minimum(G, np.minimum(R, B)) - 18) / 26, 0, 1) if K != 'bg6' else np.clip((np.minimum(np.minimum(R, G), B) - 62) / 50, 0, 1)
S = F(np.clip(bl(dark, 14) * 1.7, 0, 1) * pg(SM, 16) * (1 - HM) * (1 - body if K == 'bg6' else 1))
if K == 'bg5': HM *= 1 - np.clip(body - pg([(530, 112), (530, 48), (640, 48), (640, 112)], 3), 0, 1); S *= 1 - pg([(435, 60), (500, 50), (530, 90), (530, 160), (435, 160)], 5)
if K == 'bg3': HM *= 1 - pg([(415, 194), (640, 194), (640, 340), (415, 340)], 3)
rs = np.random.RandomState(5)
def tile(s, k=5):
    n = np.zeros((512, 512), F); y, x = np.mgrid[0:512, 0:512] / 512.
    for o in range(k):
        for _ in range(7): a, b = rs.randint(-s * 2 ** o, s * 2 ** o + 1, 2); n += F(np.sin(6.2832 * (a * x + b * y + rs.rand())) / 1.7 ** o)
    return F(n / n.std())
T1, T2, T3 = tile(3), tile(3), tile(9, 3); smp = lambda T, u, v, sc: cv2.remap(T, F(np.mod(u / sc, 1) * 511), F(np.mod(v / sc, 1) * 511), cv2.INTER_LINEAR); Q = 4
def rect(m): y, x = np.where(m > .01); return np.s_[max(0, y.min() // Q * Q):min(H, (y.max() // Q + 1) * Q), x.min() // Q * Q:min(W, (x.max() // Q + 1) * Q)]
def flow(r, t, T, LV, base, n):
    y0, y1, x0, x1 = r[0].start, r[0].stop, r[1].start, r[1].stop; yq, xq = np.mgrid[y0:y1:Q, x0:x1:Q].astype(F); o = 0
    def vel(tt):
        u = v = 0
        for Tt, sc, am, vs in LV: p = smp(Tt, xq, yq + vs * tt, sc); k = am * sc / Q * .055; u = u + cv2.Sobel(p, -1, 0, 1, ksize=3) / 8 * k; v = v - cv2.Sobel(p, -1, 1, 0, ksize=3) / 8 * k
        return base[0] + u, base[1] + v
    for k in (0, .5):
        tk = T * (math.floor(t / T - k + .5) + k); w = max(0, 1 - 2 * abs(t - tk) / T); w = w * w * (3 - 2 * w)
        if w < .004: continue
        mx, my = xq.copy(), yq.copy(); dt = (tk - t) / n
        for j in range(n): u, v = vel(t + dt * (j + .5)); g = lambda a: cv2.remap(F(a), F((mx - x0) / Q), F((my - y0) / Q), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); mx, my = F(mx + g(u) * dt), F(my + g(v) * dt)
        z = lambda a: cv2.resize(a, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR); o = o + cv2.remap(I, X[r] + z(mx - xq), Y[r] + z(my - yq), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101) * w
    return np.clip(o, 0, 255)
def warm(I, m): return I * np.dstack([np.where(m < 1, m ** 2.2, m), np.where(m < 1, m ** 1.5, m), m])
def red(I): k = I[..., 2] / 255; I[..., 1] = np.minimum(I[..., 1], I[..., 2] * (.30 + .58 * k ** 2.2)); I[..., 0] = np.minimum(I[..., 0], np.maximum(I[..., 1] * .75, 20 * k)); return I
RS = rect(S); RF = rect(HM) if FR else None; FL = bl(np.clip((R - B - 10) / 60, 0, 1), 3) * np.clip((Y - 640) / 60, 0, 1) * (1 - body)
def frame(i):
    t = i / 24.; Z = I.copy(); s = flow(RS, t, 4., [(T2, 240., 5, 30.), (T1, 120., 2, 15.)], (13, -14), 8); m = S[RS][..., None]; Z[RS] = Z[RS] * (1 - m) + s * m
    if RF: f = flow(RF, t, .8, [(T1, 60., 13, 90), (T2, 40., 5, 90)], (4, -40), 6); fl = 1 + .12 * smp(T3, X[RF], Y[RF] + 180 * t, 90.) + .05 * math.sin(6.2832 * 2.625 * t) + .04 * math.sin(6.2832 * 4.125 * t + 2); f = np.minimum(red(warm(f, np.clip(fl, .78, 1.25))), 255); m = HM[RF][..., None]; Z[RF] = Z[RF] * (1 - m) + f * m
    return np.uint8(np.clip(warm(Z, 1 + FL * (.13 * smp(T1, X, Y * .6 - 75 * t, 150.))), 0, 255))
if __name__ == '__main__':
    st = sys.argv[2] == 'still'; os.makedirs('o_' + K, exist_ok=True)
    for i in ([int(v) for v in sys.argv[3:]] if st else range(int(sys.argv[2]), N, int(sys.argv[3]))): cv2.imwrite('st_%s_%03d.png' % (K, i) if st else 'o_%s/%04d.jpg' % (K, i), frame(i), [] if st else [1, 97])
    if st: cv2.imwrite('mk_%s.png' % K, np.uint8(np.dstack([S, body * .5, HM]) * 255))
