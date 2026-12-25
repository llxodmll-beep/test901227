# 단면 그림 firstin-g-cutz2-n-h-c.jpg → firstin-g-cutz2-n-h-c2.jpg
import os, cv2, numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/firstin-g-')
def cutbase(o):
    """단면 그림의 맨 아래(건물과 차 사이): 문 앞에서 반쯤 잘린 대원 · 화단 조각 · 비쳐 보이던 바닥을 지우고, 1층 바닥과 슬래브 앞면 · 인도를 다시 잇는다(2026-12-26 사용자 지적)"""
    o = o.astype(np.float32); H, W = o.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X = np.arange(W, dtype=np.float32)
    def P(p, s): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(p) * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)[..., None]
    WL = np.interp(X, [740, 900, 1060, 1140, 1205, 1345, 1420], [1322, 1272, 1228, 1205, 1189, 1157, 1140]).astype(np.float32); r = o.copy()
    def walk(im, d): sx = np.clip(X - d, 0, W - 1); return cv2.remap(im, np.broadcast_to(sx, (H, W)).copy(), yy - WL[None] + np.interp(sx, X, WL).astype(np.float32)[None], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    lay = lambda r, a, m: r * (1 - m) + a * m
    def best(x0, x1, y0, y1, lo, hi):      # 보도블록 줄눈이 이어지는 옮김 거리를 찾는다
        f = cv2.GaussianBlur(o, (0, 0), 1); f = f - cv2.GaussianBlur(o, (0, 0), 14); t = f[y0:y1, x0:x1]; c = []
        for d in range(lo, hi):
            u = walk(f, d)[y0:y1, x0:x1]; c.append((-float((u * t).sum() / np.sqrt((u * u).sum() * (t * t).sum())), d))
        return min(c)
    for x0, x1 in ((858, 916), (914, 974), (972, 1032), (1030, 1092), (1090, 1132)):
        c, d = best(x0, x1, 1134, 1164, 60, 330) if x1 < 1100 else best(x0, x1, 1112, 1150, 230, 330); r = lay(r, walk(r, d), P([(x0, 1060), (x1 + 4, 1060), (x1 + 4, 1136), (x0, 1136)], 1.5))      # 화단 자리 → 인도
    m = P([(1127, 1060), (1336, 1060), (1336, 1150), (1302, 1172), (1288, 1206), (1240, 1208), (1226, 1193), (1196, 1193), (1150, 1166), (1127, 1130)], 2.2); hose = P([(1221, 1070), (1209, 1120), (1193, 1160), (1183, 1200), (1180, 1224), (1206, 1224), (1204, 1200), (1212, 1160), (1225, 1120), (1239, 1070)], .8)
    c, d = best(1090, 1127, 1112, 1170, 210, 340); r = lay(r, walk(r, d), m); fr = 1097 - .0735 * (X - 780)[None]; bt = fr + 21 - .002 * (X - 780)[None]
    # 1층 바닥을 앞으로 · 차까지 늘이고 슬래브 앞면(2층 것과 같은 결)을 붙인다
    truck = P([(1376, 1058), (1392, 1057), (1424, 1058), (1428, 1048), (1446, 1031), (1474, 1024), (1484, 1016), (1476, 1004), (1480, 990), (1520, 984), (1640, 1100), (1640, 1300), (1400, 1300), (1396, 1105), (1378, 1090)], .8)
    dk = (o.max(2) < 92).astype(np.float32); dk[:, :1370] = 0; dk[:1052] = 0; org = ((o[..., 2] > o[..., 0] + 40) & (xx > 1405) & (yy > 1000)).astype(np.float32); keep = np.where((xx > 1370) & (xx < 1428) & (yy > 1052), cv2.GaussianBlur(cv2.dilate(np.maximum(dk, org), np.ones((3, 3), np.uint8)), (0, 0), .7), truck[..., 0])[..., None]
    bs = 1030 - .0955 * (X - 782); ed = 1080 - .0712 * (X - 782) - 5; q = np.clip((yy - bs[None]) / (fr - bs[None]), 0, 1); sx = np.where(X < 1388, X, 1388 - (X - 1388) * .6).astype(np.float32); bq = 1030 - .0955 * (sx - 782); eq = 1080 - .0712 * (sx - 782) - 5
    fl = cv2.remap(o, np.broadcast_to(sx, (H, W)).copy(), (bq[None] + q * (eq - bq)[None]).astype(np.float32), cv2.INTER_CUBIC)
    lm = ((xx > 783) & (yy > bs[None] + 1)).astype(np.float32) * np.clip((1396 - xx) / 40, 0, 1); wd = P([(1350, 1036), (1380, 1036), (1402, 1031), (1428, 1015), (1456, 997), (1470, 996), (1500, 996), (1500, 1075), (1350, 1075)], 1.2)[..., 0]
    r = lay(r, fl, (np.maximum(lm, wd * (xx > 1352)) * np.clip(fr - yy + .5, 0, 1))[..., None])
    tr = 780 + np.abs((X - 780 + 500) % 1000 - 500); sl = cv2.remap(o, np.broadcast_to(tr, (H, W)).astype(np.float32).copy(), ((876 - .092 * (tr - 780))[None] + (yy - fr) * 21 / (bt - fr)).astype(np.float32), cv2.INTER_CUBIC)
    sm = (np.clip(yy - fr + .5, 0, 1) * np.clip(bt - yy + .5, 0, 1) * np.clip((xx - 780) / 1.5, 0, 1) * (xx < 1500))[..., None]; r = lay(r, sl, sm)
    sh = (np.clip(yy - bt, 0, 1) * np.exp(-np.clip(yy - bt, 0, 99) / 9) * .42 * (xx > 780) * (xx < 1440))[..., None]; r = r * (1 - sh) + np.float32([40, 30, 34]) * sh       # 슬래브 밑 그늘
    r = lay(r, o, hose * np.clip((yy - 1088) / 5, 0, 1)[..., None])
    # 호스는 바닥 턱을 넘어 1층 바닥을 지나 계단으로 이어진다
    B = [((1221, 1106), (1238, 1062), (1254, 1030), (1318, 1022)), ((1318, 1022), (1370, 1015), (1415, 1022), (1462, 1002))]; pts = []
    for p in B:
        p = np.float32(p)
        for t in np.linspace(0, 1, 160): pts.append(p[0] * (1 - t) ** 3 + 3 * p[1] * t * (1 - t) ** 2 + 3 * p[2] * t * t * (1 - t) + p[3] * t ** 3)
    pts = np.float32(pts)
    def tube(dx, dy, k, s):
        m = np.zeros((H, W), np.uint8)
        for n, (x, y) in enumerate(pts): cv2.circle(m, (int((x + dx) * 16), int((y + dy) * 16)), int((8.2 - 3 * n / len(pts)) * k * 16), 255, -1, cv2.LINE_AA, 4)
        return cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)[..., None]
    for (dx, dy, k, s), c, al in (((2, 4, 1.15, 2.2), (28, 24, 30), .5), ((0, 0, 1.0, .6), (96, 90, 106), 1), ((-.6, -.8, .74, 1.0), (146, 140, 162), 1), ((-1.4, -1.8, .3, 1.2), (178, 174, 194), .9)): r = lay(r, np.float32(c), tube(dx, dy, k, s) * al * np.clip((1108 - yy) / 26, 0, 1)[..., None])
    return lay(r, o, keep)

cv2.imwrite(M + 'cutz2-n-h-c2.jpg', cutbase(cv2.imread(M + 'cutz2-n-h-c.jpg')).clip(0, 255).astype(np.uint8), [1, 90])
