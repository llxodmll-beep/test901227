"""23장 05 구급 표지의 의료소: 낮으로 다시 뽑은 해설집 천막(tent_day.py)에 구급대원 · 환자를 앉히고 다른 표지와 같은 하늘 · 연보라 바탕에 얹는다.
  python3 tools/iso-ref/tent_comp.py <천막 PNG> <사람 PNG>  → iso/s-sec-e-tent3.jpg"""
import sys, cv2, numpy as np
from acts2 import M, g_
W, H = (1660, 1240) if len(sys.argv) < 4 else (1130, 500); t = cv2.imread(sys.argv[1], -1).astype(np.float32); p = cv2.imread(sys.argv[2], -1).astype(np.float32)
yy, xx = np.mgrid[:H, :W].astype(np.float32); u = (yy / H * .75 + xx / W * .25)[..., None]; bg = np.float32([255, 214, 184]) * (1 - u) + np.float32([240, 215, 207]) * u      # #B8D6FF → #CFD7F0
def over(dst, s, x, y):
    h, w = s.shape[:2]; a = s[..., 3:] / 255; dst[y:y + h, x:x + w, :3] = dst[y:y + h, x:x + w, :3] * (1 - a) + s[..., :3] * a
    if dst.shape[2] == 4: dst[y:y + h, x:x + w, 3:] = np.maximum(dst[y:y + h, x:x + w, 3:], s[..., 3:])
s0 = cv2.fillPoly(np.zeros(p.shape[:2], np.uint8), [np.int32([(292, 246), (295, 205), (318, 212), (318, 240), (300, 251)])], 255); q = p[..., 3]; q[(s0 > 0) & (p[..., :3].max(2) > 0)] = 255
sx, sy = 1190, 1268; k = .98; P = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).clip(0, 255); x, y = int(sx - 190 * k), int(sy - 345 * k)
sh = g_(P[..., 3], 9) * .45; layer = t.copy(); h, w = sh.shape; b = layer[y + 14:y + 14 + h, x + 8:x + 8 + w, :3]; b *= 1 - (sh[:b.shape[0], :b.shape[1], None] / 255) * .55
inner = layer.copy(); over(inner, P, x, y); keep = np.zeros(t.shape[:2], np.float32)      # 앞 처마 · 기둥은 사람보다 앞
hsv = cv2.cvtColor(t[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); r = int(t.shape[0] * .52); eave = ((hsv[..., 0] < 14) & (hsv[..., 1] > 120)) | (hsv[..., 1] < 40); keep[:r] = eave[:r]; keep = g_(keep, .8)[..., None]; inner = inner * (1 - keep) + t * keep
bb = cv2.boundingRect((t[..., 3] > 8).astype(np.uint8)); c = inner[bb[1]:bb[1] + bb[3], bb[0]:bb[0] + bb[2]]; f = min(W * .904 / bb[2], H * .911 / bb[3]); c = cv2.resize(c, None, fx=f, fy=f, interpolation=cv2.INTER_AREA).clip(0, 255); o = bg.copy(); X, Y = (W - c.shape[1]) // 2, (H - c.shape[0]) // 2
a = np.zeros((H, W), np.float32); a[Y:Y + c.shape[0], X:X + c.shape[1]] = c[..., 3]; o *= 1 - (g_(np.roll(a, 26, 0), 22) / 255 * .28)[..., None]; over(o, c, X, Y); cv2.imwrite(M + 'iso/' + (sys.argv[3] if len(sys.argv) > 3 else 's-sec-e-tent3') + '.jpg', o.clip(0, 255).astype(np.uint8), [1, 91])
