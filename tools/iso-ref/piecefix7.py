"""해설집 고가사다리차(저녁) 조각의 가장자리 다듬기 — 바구니 둘레의 나뭇잎 조각과 바퀴 밑 도로 조각을 지운다(원본은 그대로, 새 이름).
쓰기: python3 tools/iso-ref/piecefix7.py → media/iso/s-aerial-e.png"""
import cv2, numpy as np
M = "taestep/media/"
im = cv2.imread(M + "firstin-s-aerial.png", cv2.IMREAD_UNCHANGED).astype(np.float32); b, g, r, a = cv2.split(im); H, W = a.shape
hsv = cv2.cvtColor(im[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); h, s, v = [c.astype(int) for c in cv2.split(hsv)]
near = cv2.dilate((a < 40).astype(np.uint8), np.ones((27, 27))) > 0
leaf = near & (a > 0) & (h > 24) & (h < 92) & (s > 45) & (v < 150); leaf[int(H * .62):] = False
leaf = cv2.dilate(cv2.morphologyEx(leaf.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2))), np.ones((3, 3))) > 0
# 도로: 차 밑의 어두운 무채색 푸른 회색이 바깥에서 이어진 곳 → 부드러운 그림자로
road = ((abs(r - g) < 16) & (b - r < 45) & (b - r > 4) & (v > 34) & (v < 112) & (a > 0)).astype(np.uint8)
seed = np.zeros((H + 2, W + 2), np.uint8); out = (a < 60).astype(np.uint8) | road
yy, xx = np.mgrid[:H, :W]
low = yy > H * .60 + (1 - xx / W) * H * .33
q = out * low.astype(np.uint8); n, lab = cv2.connectedComponents(q); keep = np.unique(lab[-1][q[-1] > 0]); rd = np.isin(lab, keep) & (road > 0) & low
rd = cv2.morphologyEx(rd.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))) > 0
al = a.copy(); al[leaf] = 0; al[rd] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats((al > 60).astype(np.uint8)); big = 1 + st[1:, 4].argmax(); al[(lab != big) & (cv2.dilate((lab == big).astype(np.uint8), np.ones((3, 3))) == 0)] = 0
body = cv2.GaussianBlur(al, (0, 0), .7); body = np.minimum(body, al + 90)
sh = np.zeros((H, W), np.float32); sh[a > 200] = 1; sh = np.roll(sh, 10, 0) * (yy > H * .45); sh = cv2.GaussianBlur(sh, (0, 0), 9) * 105
A = body + sh * (1 - body / 255); k = body / np.maximum(A, 1)
o = cv2.merge([b * k + 24 * (1 - k), g * k + 16 * (1 - k), r * k + 18 * (1 - k), A]); cv2.imwrite(M + "iso/s-aerial-e.png", o.clip(0, 255).astype(np.uint8))
# 후착 펌프차 · 물탱크차: 그림자가 조각 끝에서 네모나게 잘려 보이던 것 → 끝으로 갈수록 사라지게(차체는 그대로)
for k in ("pump", "tank"):
    p = cv2.imread(M + "firstin-s-late-%s-d.png" % k, cv2.IMREAD_UNCHANGED); y, x = np.where(p[..., 3] > 12); p = p[y.min():y.max() + 1, x.min():x.max() + 1]; H, W = p.shape[:2]; yy, xx = np.mgrid[:H, :W]
    al = p[..., 3].astype(np.float32); d = np.minimum.reduce([xx, W - 1 - xx, yy, H - 1 - yy]) / (W * .16); s = np.clip(d, 0, 1); s = s * s * (3 - 2 * s)
    car = cv2.GaussianBlur(cv2.dilate((al > 200).astype(np.float32), np.ones((3, 3))), (0, 0), 1); p[..., 3] = (al * np.maximum(car, s)).clip(0, 255); cv2.imwrite(M + "iso/s-late-%s-e.png" % k, p)
