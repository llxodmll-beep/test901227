"""구급대원 2명 그림(obj-p-medic.jpg)에서 앞모습 대원을 오려 15장 · 39장이 쓰는 판을 만든다(2026-12-25 "25장 복장으로 맞춰줘").
objz-p-medic.jpg = 15장 칸용(배경째, 세로 0.45) · fig-medic.png = 39장용(인물만, 투명 바탕). 이미 있으면 덮어쓰지 않는다.
쓰기: python3 tools/iso-ref/medic.py (opencv 필요)"""
import os
import numpy as np, cv2
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep", "media", "iso")
im = Image.open(os.path.join(R, "obj-p-medic.jpg")).convert("RGB")
def out(n, i, **k):
    p = os.path.join(R, n)
    if os.path.exists(p): print("이미 있음", n)
    else: i.save(p, **k); print(n, i.size)
out("objz-p-medic.jpg", im.crop((334, 8, 764, 964)), quality=93)
X0, Y0, X1, Y1 = 345, 12, 765, 915
a = np.asarray(im)[Y0:Y1, X0:X1][:, :, ::-1].copy(); h, w = a.shape[:2]
full = np.asarray(im).astype(int); bg = full[Y0:Y1, 180:240].mean(1)[:, None, :]      # 줄마다 배경색
rgb = a[:, :, ::-1].astype(int); d = np.abs(rgb - bg).sum(2); v = rgb.max(2); sat = v - rgb.min(2)
m = np.full((h, w), cv2.GC_PR_FGD, np.uint8)
m[d < 26] = cv2.GC_BGD
yy = np.arange(h)[:, None] + Y0
floor = yy > 690                                                                   # 아래쪽: 그림자 · 받침(회색)
m[floor & (d >= 26)] = cv2.GC_PR_BGD
m[floor & (v < 62)] = cv2.GC_FGD                                                      # 신발 · 바지는 어둡다
# 장화는 받침과 밝기가 비슷해 저절로 갈리지 않는다 → 윤곽을 짚어 안쪽은 몸, 바깥은 배경으로 못박는다(원본 좌표)
BOOT = [[(499, 826), (554, 826), (561, 850), (571, 878), (571, 893), (545, 897), (514, 892), (499, 876), (498, 852)],
        [(612, 806), (676, 803), (692, 818), (724, 841), (727, 858), (712, 866), (668, 866), (640, 857), (611, 855)]]
bt = np.zeros((h, w), np.uint8)
for q in BOOT: cv2.fillPoly(bt, [np.array(q) - (X0, Y0)], 1)
near = cv2.dilate(bt, np.ones((7, 7), np.uint8)); core = cv2.erode(bt, np.ones((5, 5), np.uint8))
low = np.broadcast_to(yy > 800, (h, w))
m[low & (near == 0) & (v > 60)] = cv2.GC_BGD
m[low & (yy > 832) & (near == 0)] = cv2.GC_BGD
m[core == 1] = cv2.GC_FGD
cv2.fillPoly(m, [np.array([(497, 770), (554, 770), (556, 828), (498, 828)]) - (X0, Y0)], cv2.GC_FGD)      # 앞쪽 다리 바지 끝단(장화와 이어지게)
m[:, :3] = m[:, -3:] = m[:2] = cv2.GC_BGD
cv2.grabCut(a, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
f = ((m == 1) | (m == 3)).astype(np.uint8)
f = cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lb, st, _ = cv2.connectedComponentsWithStats(f); f = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8)
n, lb, st, _ = cv2.connectedComponentsWithStats(1 - f)                                # 몸 안의 작은 구멍만 메운다(손잡이 사이 등 큰 틈은 둔다). 머리 쪽은 전조등까지 모두 메운다
for i in range(1, n):
    if st[i, 4] < 60 or st[i, 1] + st[i, 3] < 150: f[lb == i] = 1
al = cv2.GaussianBlur(cv2.erode(f, np.ones((3, 3), np.uint8)) * 255, (0, 0), 0.9)
o = Image.fromarray(np.dstack([a[:, :, ::-1], al])); o = o.crop(o.getchannel("A").getbbox())
out("fig-medic.png", o, optimize=True)
