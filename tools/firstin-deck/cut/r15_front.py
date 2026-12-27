# 앞쪽 나무 · 주차 차 · 집을 따로 떼어 달리는 차 위에 얹는다 — 차가 나무를 밟고 지나가지 않게(2026-12-26 사용자 요청)
# → firstin-s-front-<판>.webp (예전 좌표 X0,Y0 에서 시작하는 투명 그림)
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/firstin-'; g = lambda a, s: cv2.GaussianBlur(a.astype(np.float32), (0, 0), s); kw = 2500 / 3130; X0, Y0, X1, Y1 = 1180, 560, 2460, 1230
POLY = [[(1428, 1088), (1452, 1068), (1497, 1035), (1530, 1023), (1580, 1022), (1620, 1034), (1632, 1062), (1628, 1086), (1560, 1130), (1480, 1160), (1440, 1140)],            # 흰 승용차
        [(1782, 984), (1800, 962), (1838, 925), (1870, 907), (1930, 905), (1968, 922), (1984, 950), (1976, 985), (1900, 1010), (1850, 1030), (1790, 1012)],                          # 회색 승용차
        [(2318, 737), (2540, 632), (2540, 1230), (1980, 1230), (1976, 990), (2212, 864), (2335, 905), (2330, 760)]]
def front(n, out, X1=X1, POLY=POLY):
    im = cv2.imread(M + 'g-' + n + '.jpg').astype(np.float32)
    if '-nw-' in n: im = cv2.warpAffine(im, np.float64([[1 / kw, 0, 290 - X0], [0, 1 / kw, -200 - Y0]]), (X1 - X0, Y1 - Y0), flags=cv2.INTER_CUBIC)
    else: im = im[Y0:Y1, X0:X1]
    h = cv2.cvtColor(im.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV); yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32); edge = 1062 - (xx - 1190) * .243 * 1.0      # 큰길 아래쪽 가장자리
    leaf = ((h[..., 0] > 24) & (h[..., 0] < 55) & (h[..., 1] > 80)).astype(np.uint8); leaf[(yy < edge - 120) | ((xx > 1640) & (xx < 1782) & (yy < 887))] = 0; leaf = cv2.morphologyEx(leaf, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); c, l, st, ce = cv2.connectedComponentsWithStats(leaf)
    m = np.isin(l, [i for i in range(1, c) if st[i, 4] > 1500]).astype(np.uint8)
    for P in POLY: cv2.fillPoly(m, np.int32([[((x - X0) * 16, (y - Y0) * 16) for x, y in P]]), 1, cv2.LINE_8, 4)
    a = g(cv2.erode(m, np.ones((2, 2), np.uint8)), .8) * np.clip((X1 - 6 - xx) / 1, 0, 1)
    Image.fromarray(np.dstack([im[..., ::-1].clip(0, 255), a.clip(0, 1) * 255]).astype(np.uint8), 'RGBA').save(M + 's-front-%s.webp' % out, quality=88); return im, a
# 넓은 바탕(-nw-)용: 빨간 지붕 집이 오른쪽에서 잘려 사다리차가 지붕을 덮던 것 — 지붕 끝까지 넓힌다(2026-12-27)
WIDE = POLY[:2] + [[(2318, 737), (2546, 629), (2584, 661), (2617, 688), (2700, 735), (2700, 1230), (1980, 1230), (1976, 990), (2212, 864), (2335, 905), (2330, 760)]]
if __name__ == '__main__':
    for n, o in (('entry-nw-h-c9', 'entryw'), ('assign-nw-h-c9', 'assignw')): front(n, o, 2700, WIDE)
    import sys; sys.exit()      # 아래 넷은 이미 만든 것(다시 만들 때만 이 줄을 뺀다)
    for n, o in (('street-n-h-c6', 'street'), ('entry-n-i-c7', 'entry'), ('deploy2-nw-h-c8', 'deploy'), ('assign-nw-h-c8', 'assign')):
        front(n, o)
