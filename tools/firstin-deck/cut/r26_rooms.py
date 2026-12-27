"""단면 그림(cutz2)에 네 집(town/rooms3d.py)을 끼운다 + 4층 구조대상자를 온몸으로. 쓰는 법: python r26_rooms.py <rooms 폴더> <나올 폴더> [접미사]
바탕 c6 · c11 · c12 → c13(27 · 31쪽) · c14(41쪽 클릭1) · c15(41쪽 긴급탈출). 원본은 그대로 둔다."""
import cv2, numpy as np, json, sys
RM, OUT = sys.argv[1], sys.argv[2]; M = 'taestep/media/'; X0, X1 = 780, 1434
Q = {4: ((384, 339.5), (141, 86)), 3: ((632.5, 584.5), (411, 373)), 2: ((871, 813), (658.5, 607)), 1: ((1097, 1050), (887, 841))}      # (바닥 앞선 왼 · 오, 천장 앞선 왼 · 오)
def room(n, h, w):
    r = cv2.imread('%s/room%d.png' % (RM, n), -1).astype(np.float32); j = json.load(open('%s/room%d.json' % (RM, n))); (fl, fr), (cl, cr) = Q[n]
    s = np.float32([j['bl'], j['br'], j['tr'], j['tl']]); d = np.float32([(X0, fl), (X1, fr), (X1, cr), (X0, cl)]); a = r[..., 3:] / 255; r[..., :3] *= a; r[..., 3] /= 255
    q = 3; W_ = cv2.warpPerspective(r, np.diag([q, q, 1.]) @ cv2.getPerspectiveTransform(s, d), (w * q, h * q), flags=cv2.INTER_AREA); W_ = cv2.resize(W_, (w, h), interpolation=cv2.INTER_AREA)
    m = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(m, [np.int32([(X0 * 4, fl * 4), (X1 * 4, fr * 4), (X1 * 4, cr * 4), (X0 * 4, cl * 4)])], 255); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)[..., None] / 255.
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); t = (xx - X0) / (X1 - X0); top = yy - (cl + (cr - cl) * t); sh = 1 - .30 * np.exp(-np.clip(top, 0, None) / 20)      # 천장 바로 밑 그늘
    c = W_[..., :3] * sh[..., None]; c = c * .90 * np.float32([.97, .97, 1.0])
    return c, W_[..., 3:], m, top, xx, yy
def put(im):
    h, w = im.shape[:2]; src = cv2.imread(M + 'firstin-g-cutz2-n-h-c12.jpg'); im = im.copy(); im[225:402, 920:1130] = src[225:402, 920:1130]; o = im.astype(np.float32)      # 상반신 그림이 남긴 손까지 걷어 낸다
    for n in (1, 2, 3, 4):
        c, a, m, top, xx, yy = room(n, h, w)
        if n == 3:      # 불이 난 집: 천장에 고인 연기 그을음, 왼쪽은 불빛
            g = np.exp(-((xx - 900) / 230) ** 2) * np.exp(-np.clip(top, 0, None) / 62); g += .55 * np.exp(-((xx - 1120) / 260) ** 2) * np.exp(-np.clip(top, 0, None) / 30); g = np.clip(g, 0, .93)[..., None]
            lit = np.exp(-(((xx - 930) / 210) ** 2 + ((yy - 560) / 85) ** 2))[..., None]; c = c * (.80 + .20 * (1 - lit)); c = c * (1 - .55 * lit) + c * np.float32([.42, .78, 1.42]) * .55 * lit * 1.25; c = c * (1 - g) + np.float32([26, 24, 27]) * g
        if n == 4: g = (.62 * np.exp(-((xx - 1080) / 190) ** 2) * np.exp(-np.clip(top, 0, None) / 34))[..., None]; c = c * (1 - g) + np.float32([62, 60, 64]) * g      # 위로 새어 든 옅은 연기
        k = m * a; o = o * (1 - k) + c * m
    P = np.int32([(1212, 1128), (1217, 1105), (1226, 1078), (1240, 1054), (1258, 1036), (1282, 1023), (1312, 1016), (1350, 1013), (1390, 1011), (1425, 1007), (1448, 1002), (1466, 996)]) * 4      # 1층을 지나 계단으로 가는 호스는 앞에 그대로
    hm = np.zeros((h * 4, w * 4), np.uint8); cv2.polylines(hm, [P], False, 255, 50, cv2.LINE_AA); cv2.rectangle(hm, (1421 * 4, 980 * 4), (1436 * 4, 1060 * 4), 0, -1); hm = cv2.resize(hm, (w, h), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)[..., 1].astype(np.float32); hm = hm / 255. ; sd = cv2.GaussianBlur(np.roll(hm, 5, 0), (0, 0), 3)[..., None] * .35; o = o * (1 - sd * (np.arange(h)[:, None, None] < 1070)); o = o * (1 - hm[..., None]) + src * hm[..., None]
    return o
def full():
    """상반신 그림(iso/fig-victim) 아래에 청바지 다리(firstin-s-roofman2)를 잇는다 → firstin-s-victim-full.png"""
    f = cv2.imread(M + 'iso/fig-victim.png', -1).astype(np.float32); g = cv2.imread(M + 'firstin-s-roofman2.png', -1); g = g[23:374, 27:250]; L = g[193:351].copy()
    f = cv2.resize(f, None, fx=.82, fy=.82, interpolation=cv2.INTER_AREA); sx, sy = 3.55, 3.75; L = cv2.resize(L, None, fx=sx, fy=sy, interpolation=cv2.INTER_CUBIC).astype(np.float32); H, W_ = 1230, 760; o = np.zeros((H, W_, 4), np.float32)
    def lay(o, q, x, y):
        h, w = q.shape[:2]; x0, y0 = max(x, 0), max(y, 0); q = q[y0 - y:H - y, x0 - x:W_ - x]; h, w = q.shape[:2]; p = o[y0:y0 + h, x0:x0 + w]; a = q[..., 3:] / 255; b = p[..., 3:] / 255; n = a + b * (1 - a); p[..., :3] = (q[..., :3] * a + p[..., :3] * b * (1 - a)) / np.maximum(n, 1e-4); p[..., 3:] = n * 255
    sh = L.copy(); t = np.clip(np.arange(L.shape[0]) / 90., 0, 1)[:, None, None]; sh[..., :3] *= .62 + .38 * t; lay(o, sh, -100, 522); lay(o, f, 60, 0); return o
def victim(o, b=None):
    """4층 구조대상자(회색 옷) — 온몸. 발은 바닥 앞쪽"""
    v = full(); q = np.where(v[..., 3] > 20); v = v[q[0].min():q[0].max() + 1, q[1].min():q[1].max() + 1]; hh = 192; ww = round(v.shape[1] * hh / v.shape[0]); a = v[..., 3:] / 255; v[..., :3] *= a; v[..., 3] /= 255; v = cv2.resize(v, (ww, hh), interpolation=cv2.INTER_AREA)
    fx, fy = 1000, 352; x, y = int(fx - ww * .42), fy - hh; h, w = o.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); s = .5 * np.exp(-(((xx - fx) / 38) ** 2 + ((yy - fy + 2) / 7) ** 2)); o *= 1 - s[..., None]
    p = o[y:y + hh, x:x + ww]; o[y:y + hh, x:x + ww] = p * (1 - v[..., 3:]) + v[..., :3] * np.float32([.90, .95, 1.0]); return o
if __name__ == '__main__':
    import os
    cv2.imwrite(OUT + '/vf.png', full().clip(0, 255).astype(np.uint8))
    for s, d, who in (('c6', 'c13', 1), ('c11', 'c14', 1), ('c12', 'c15', 0)):
        o = put(cv2.imread(M + 'firstin-g-cutz2-n-h-%s.jpg' % s))
        if who: o = victim(o)
        cv2.imwrite('%s/firstin-g-cutz2-n-h-%s.jpg' % (OUT, d), o.clip(0, 255).astype(np.uint8), [1, 92])
