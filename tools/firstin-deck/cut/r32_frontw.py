"""앞집 조각(firstin-s-front-entry.webp)이 붉은 지붕 집 가운데서 잘려 사다리차가 지붕 오른쪽을 덮던 것 → 집 · 뒤 나무까지 넓힌 판(2026-12-27 사용자 요청).
왼쪽 위 자리는 그대로, 너비만 1280 → 1600. 쓰는 법(저장소 맨 위에서): python3 tools/firstin-deck/cut/r32_frontw.py → firstin-s-front-entry-w.webp"""
import cv2, numpy as np
from PIL import Image
M = "taestep/media/firstin-"; W, H = 1600, 670; X0, Y0 = 1180, 555; s = 3130 / 2500
old = np.array(Image.open(M + "s-front-entry.webp").convert("RGBA")).astype(np.float32)
nw = cv2.cvtColor(cv2.imread(M + "g-entry-nw-h-c9.jpg"), cv2.COLOR_BGR2RGB)
im = cv2.warpAffine(nw, np.float64([[s, 0, 290 - X0], [0, s, -205 - Y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
yy, xx = np.mgrid[Y0:Y0 + H, X0:X0 + W]; m = np.zeros((H, W), np.uint8)
P = [(2400, 692), (2541, 629), (2568, 645), (2614, 681), (2664, 711), (2702, 738), (2745, 742), (2780, 768), (2780, 1225), (2400, 1225)]      # 지붕 선 → 마당 담
cv2.fillPoly(m, np.int32([[((x - X0) * 16, (y - Y0) * 16) for x, y in P]]), 1, cv2.LINE_8, 4)
h = cv2.cvtColor(im, cv2.COLOR_RGB2HSV); leaf = ((h[..., 0] > 24) & (h[..., 0] < 62) & (h[..., 1] > 70) & (xx > 2560) & (xx < 2762) & (yy > 600) & (yy < 790)).astype(np.uint8)
leaf = cv2.morphologyEx(leaf, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); c, l, st, _ = cv2.connectedComponentsWithStats(leaf); m |= np.isin(l, [i for i in range(1, c) if st[i, 4] > 800]).astype(np.uint8)
a = cv2.GaussianBlur(cv2.erode(m, np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), .8) * 255
o = np.dstack([im.astype(np.float32), a]); t = np.clip((xx[:, :1280] - 2420) / 16, 0, 1)[..., None]; o[:, :1280] = old * (1 - t) + o[:, :1280] * t
Image.fromarray(o.clip(0, 255).astype(np.uint8), "RGBA").save(M + "s-front-entry-w.webp", quality=88)
