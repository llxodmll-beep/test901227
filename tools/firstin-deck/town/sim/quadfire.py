"""창 네 모서리를 짚어 준 정지 그림에 계산한 불을 얹는다(2026-12-30): 11쪽 건물 모형 · 상황 아이콘.  python3 quadfire.py <win 계산> <나올 폴더>"""
import sys, glob, numpy as np, cv2, vidfire as V, firecut
from PIL import Image
import refire
F = np.float32; c_ = lambda a: np.clip(a, 0, 1); firecut.L_ = sorted(glob.glob(sys.argv[1] + '/f*.npz')); HX, HZ = V.HX, V.HZ
def lay(im, Q, n, soot=0, tall=0, S=13, SS=4, lean=None):      # im = RGBA 0~1
    H0, W0 = im.shape[:2]; W, H = W0 * SS, H0 * SS; M = cv2.getPerspectiveTransform(F([(-HX, HZ), (HX, HZ), (HX, 0), (-HX, 0)]), F(Q)); MI = np.linalg.inv(M); v, u = np.mgrid[0:H, 0:W].astype(F); px, py = (u + .5) / SS, (v + .5) / SS; w0 = np.linalg.norm(F(Q[1]) - F(Q[0])); hole = np.zeros((H, W), np.uint8); cv2.fillPoly(hole, [np.int32(F(Q) * SS * 16)], 255, cv2.LINE_AA, 4); hole = hole.astype(F)[..., None] / 255; C = dict(firecut.SC['win'], S=S); C['lean'] = lean or C['lean']; L, h = firecut.layers('win', C, n); X0, X1, Y0, Y1, Z0, Z1 = firecut.BOX['win']; c = np.zeros((H, W, 4), F)
    for y, g in L:
        q = max(0, -y); d = MI[2, 0] * px + MI[2, 1] * (py - q * w0 * .12) + MI[2, 2]; x = (MI[0, 0] * px + MI[0, 1] * (py - q * w0 * .12) + MI[0, 2]) / d; z = (MI[1, 0] * px + MI[1, 1] * (py - q * w0 * .12) + MI[1, 2]) / d; q_ = np.clip(z - 1.55, 0, None); x = x - C['lean'] * q_ ** 1.06; x = -.05 * q_ + (x + .05 * q_) / (1 + (.24 * np.clip(q_ - 1.9, 0, None) if tall else 0)); r = np.maximum(cv2.remap(g, ((x - X0) / h - .5).astype(F), ((z - Z0) / h - .5).astype(F), cv2.INTER_LINEAR), 0); r = r * hole if y >= 0 else r; c = c * (1 - np.minimum(r[..., 3:], 1)) + r
    d = MI[2, 0] * px + MI[2, 1] * py + MI[2, 2]; z = (MI[1, 0] * px + MI[1, 1] * py + MI[1, 2]) / d; x = (MI[0, 0] * px + MI[0, 1] * py + MI[0, 2]) / d
    if not tall: c = c * c_((3.6 - z) / 1.3)[..., None].astype(F)
    c = cv2.resize(c, (W0 * 2, H0 * 2), interpolation=cv2.INTER_AREA); o = firecut.out(c, C).astype(F) / 255; ds = lambda q: cv2.resize(q.astype(F), (W0, H0), interpolation=cv2.INTER_AREA)[..., None]; hl, z = ds(hole[..., 0]), ds(z); b = np.dstack([im[..., :3] * im[..., 3:], im[..., 3:]])
    if soot: vz = (z - HZ) / (soot * HZ); wl = ds(c_((1.05 * HX - abs(x)) / (.05 * HX))) * c_((vz + .06) / .06) * c_((1 - vz) / .05); b[..., :3] = b[..., :3] * (1 - wl) + F([.30, .29, .32]) * wl
    b[..., :3] = b[..., :3] * (1 - hl) + (F([.045, .055, .085]) + c_(1 - z / HZ) * F([.03, .12, .34])) * hl; b = b * (1 - o[..., 3:]) + np.dstack([o[..., :3] * o[..., 3:], o[..., 3:]]); a = b[..., 3:]; return np.dstack([b[..., :3] / np.maximum(a, 1e-3), a])
rd = lambda n: cv2.cvtColor(np.asarray(Image.open(refire.M_ + n + '.webp').convert('RGBA')), cv2.COLOR_RGBA2BGRA).astype(F) / 255
sv = lambda n, q: Image.fromarray((c_(q) * 255).round().astype(np.uint8)[..., [2, 1, 0, 3]]).save('%s/firstin-%s-w.webp' % (sys.argv[2], n), quality=90, method=6)
if __name__ == '__main__':
    sv('s-how-villa', lay(rd('s-how-villa'), [(101.6, 226), (170, 244.4), (170, 292.6), (102, 274.4)], 60, soot=.5, tall=1, S=18))
    v = Image.open(sys.argv[2] + '/firstin-s-how-villa-w.webp').convert('RGBA'); v = v.crop(v.getbbox())      # 상황 아이콘 · 지표 그림의 건물도 같은 건물로(풍선 같던 연기를 없앤다)
    def fit(im, b):
        k = min((b[2] - b[0]) / v.width, (b[3] - b[1]) / v.height); q = v.resize((round(v.width * k), round(v.height * k)), Image.LANCZOS); im.alpha_composite(q, (round((b[0] + b[2] - q.width) / 2), round(b[3] - q.height)))
    i = Image.open(refire.M_ + 's-i50-47-sn.webp').convert('RGBA'); i = Image.new('RGBA', i.size, i.getpixel((8, 8))); fit(i, (28, 22, 272, 282)); i.convert('RGB').save(sys.argv[2] + '/firstin-s-i50-47-sn-w.webp', quality=92, method=6)
    for n, c, b in (('s-ind-assess-q', (400, 2, 600, 244), (392, 14, 602, 234)), ('s-ind-plan-q', (412, 2, 580, 208), (398, 10, 590, 202))):
        i = Image.open(refire.M_ + n + '.webp').convert('RGBA'); a = np.asarray(i).copy(); x0, y0, x1, y1 = c; a[y0:y1, x0:x1] = a[y0:y1, x1 + 8:x1 + 9]; i = Image.fromarray(a); fit(i, b); i.save('%s/firstin-%s-w.webp' % (sys.argv[2], n), quality=92, method=6)
