"""단면 두 컷(firstin-g-cut2 · cut3)의 파란 지휘관 헬멧 → 청록, 빨간 호스 → 다른 장면과 같은 크림색. 모양은 그대로.
쓰기: python cuttint.py <받은 PNG 폴더> <저장 폴더>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, DST = sys.argv[1:3]
HELM = [(1270, 770, 1410, 850)]
HOSE = {   # 호스가 지나는 자리(차 · 경광등 · 불은 뺌)
 'firstin-g-cut2': [[(1415, 425), (1600, 425), (1600, 660), (1564, 680), (1563, 692), (1557, 702), (1549, 709), (1540, 711), (1533, 707), (1500, 690), (1500, 560), (1415, 490)],
                   [(1405, 712), (1506, 716), (1505, 721), (1489, 728), (1480, 735), (1474, 742), (1455, 790), (1405, 790)]],
 'firstin-g-cut3': [[(1160, 455), (1600, 455), (1600, 660), (1574, 680), (1573, 696), (1567, 706), (1559, 714), (1549, 716), (1543, 709), (1500, 690), (1500, 560), (1480, 500), (1160, 500)],
                   [(1650, 798), (1666, 802), (1674, 818), (1682, 840), (1690, 865), (1700, 886), (1700, 902), (1688, 898), (1672, 862), (1650, 822)]]}
for n, polys in HOSE.items():
    im = Image.open('%s/%s.png' % (SRC, n)).convert('RGB'); a = np.asarray(im).astype(np.float32)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]; hi, lo = a.max(2), a.min(2)
    soft = lambda m: np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))).astype(np.float32)[..., None] / 255
    box = np.zeros(hi.shape, bool)
    for x0, y0, x1, y1 in HELM: box[y0:y1, x0:x1] = 1
    m = soft(np.clip((B - R - 12) / 40, 0, 1) * box)
    teal = np.dstack([.06 * hi + .80 * lo, .66 * hi + .55 * lo, .63 * hi + .55 * lo])      # acts2.py 의 청록과 같은 식
    a = a * (1 - m) + teal * m
    reg = Image.new('L', im.size, 0); d = ImageDraw.Draw(reg)
    for p in polys: d.polygon(p, fill=255)
    red = (R - np.maximum(G, B) - 22) / 40 * (G - B < 42)      # 방화복 노랑 · 주황 띠는 뺌
    m2 = soft(np.clip(red, 0, 1) * (np.asarray(reg) > 0))
    s = np.clip(.30 + .62 * hi / 215 + .25 * lo / 160, 0, 1.03)[..., None]
    a = a * (1 - m2) + np.float32([240, 230, 210]) * s * m2
    out = Image.fromarray(a.clip(0, 255).round().astype(np.uint8)); out.save('%s/%s-c.jpg' % (DST, n), quality=93, subsampling=0)
    ch = np.abs(np.asarray(out).astype(int) - np.asarray(im)).max(2) > 24; ys, xs = np.nonzero(ch); print(n, 'changed px', ch.sum(), 'box', xs.min(), ys.min(), xs.max(), ys.max())
