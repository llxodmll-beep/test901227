"""33쪽 대기 1단계의 후착대(2026-12-26 사용자 요청): 소화전 옆 옆길에 후착 펌프차 + 후착 물탱크차. town/stage3d.py 로 뽑은 그림을 저녁 색으로 맞추고, 앞에 있는 전봇대는 차 위로 다시 덮는다.
쓰는 법: python r27_stage.py <stage3d 폴더> <나올 폴더> → firstin-s-late-pump-d.png · firstin-s-late-tank-d.png(같은 크기 · 제자리) · firstin-s-late-fg.png(전봇대)"""
import sys, cv2, numpy as np
from PIL import Image
def slim(p): a = np.asarray(Image.open(p)).copy(); a[a[..., 3] < 2] = 0; Image.fromarray(a, 'RGBA').save(p, optimize=True)
IN, OUT = sys.argv[1], sys.argv[2]; M = 'taestep/media/'
BX = (1330, 200, 1770, 560); PXB = 26.5; Q = 2      # 넓은 바탕(2500×1410) 속 네모 · 1m = 26.5px
POS = {'pump': (1652, 452), 'tank': (1489, 330)}
def car(k):
    a = Image.open('%s/%s-108.png' % (IN, k)).convert('RGBA'); w = int(700 * PXB / 60 * Q); p = np.asarray(a).astype(np.float32); n = p.shape[0]; yy, xx = np.mgrid[0:n, 0:n] / (n - 1.) * 2 - 1; ed = np.clip((1 - np.maximum(abs(xx), abs(yy))) / .25, 0, 1); p[..., 3] *= np.where(p[..., 3] > 200, 1, ed); al = p[..., 3:] / 255; p[..., :3] *= al; p = cv2.resize(p, (w, w), interpolation=cv2.INTER_AREA); al = np.maximum(p[..., 3:] / 255, 1e-3); c = p[..., :3] / al / 255
    c = np.clip(c, 0, 1) ** 1.22; r, g, b = c[..., 0], c[..., 1], c[..., 2]; red = np.clip((r - g) * 1.6, 0, 1); g = g + red * .07; c = np.stack([r * .84, g * .82, b * .86 + .015], -1)      # 소방차 주황 쪽으로 + 저녁
    o = np.zeros(((BX[3] - BX[1]) * Q, (BX[2] - BX[0]) * Q, 4), np.uint8); x, y = int((POS[k][0] - BX[0]) * Q - w / 2), int((POS[k][1] - BX[1]) * Q - w / 2); t = Image.fromarray(o, 'RGBA'); t.paste(Image.fromarray(np.dstack([c * 255, p[..., 3]]).clip(0, 255).astype(np.uint8), 'RGBA'), (x, y)); return t
if __name__ == '__main__':
    b = cv2.imread(M + 'firstin-g-deploy-nw-h-c9.jpg'); b = cv2.cvtColor(b, cv2.COLOR_BGR2RGB)[BX[1]:BX[3], BX[0]:BX[2]]; b = cv2.resize(b, None, fx=Q, fy=Q, interpolation=cv2.INTER_CUBIC); m = np.zeros(b.shape[:2], np.uint8)
    f = lambda x, y: (int((x - BX[0]) * Q), int((y - BX[1]) * Q)); cv2.fillPoly(m, [np.int32([f(1539.5, 206), f(1554.5, 206), f(1554.5, 540), f(1538.5, 540)])], 255); m = cv2.GaussianBlur(m, (0, 0), .8)
    Image.fromarray(np.dstack([b, m]), 'RGBA').save(OUT + '/firstin-s-late-fg.png', optimize=True)
    # 옆길에 세워 둔 승용차 한 대는 비워 둔다(후착 물탱크차 자리)
    cm = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(cm, [np.int32([f(*v) for v in ((1452, 346), (1464, 338), (1490, 340), (1512, 356), (1518, 376), (1510, 391), (1492, 391), (1470, 374), (1455, 364))])], 255)
    rc = b[f(0, 372)[1]:f(0, 400)[1], f(1566, 0)[0]:f(1600, 0)[0]].reshape(-1, 3).astype(np.float32); q = (rc.mean(0) + cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, b.shape[:2]), (0, 0), 1.6)[..., None] * 9).clip(0, 255).astype(np.uint8)
    Image.fromarray(np.dstack([q, cv2.GaussianBlur(cm, (0, 0), 3)]), 'RGBA').save(OUT + '/firstin-s-late-road.png', optimize=True)
    z = Image.fromarray(b).convert('RGBA'); z.alpha_composite(Image.open(OUT + '/firstin-s-late-road.png')); z.convert('RGB').save(OUT + '/zr.jpg')
    for k in ('tank', 'pump'): t = car(k); t.save(OUT + '/firstin-s-late-%s-d.png' % k, optimize=True); z.alpha_composite(t)
    z.alpha_composite(Image.open(OUT + '/firstin-s-late-fg.png')); z.convert('RGB').resize((1760, 1440)).save(OUT + '/z.jpg', quality=92)
    [slim(OUT + '/firstin-s-late-%s.png' % k) for k in ('fg', 'road', 'tank-d', 'pump-d')]
