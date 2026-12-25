"""펌프차 조각(firstin-s-pump.png)의 뚫린 지붕을 같은 장면에서 다시 오린 판(-c)으로 메운다 → media/iso/car-pump.png
2026-12-25 사용자 지시("도착한 거 넓적한 거 수정 · 출동 차량과 동일하게"): 비틀어 만든 도착 판(-b)은 쓰지 않는다. 이미 있으면 덮어쓰지 않는다."""
import os
import numpy as np, cv2
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep", "media")
a = np.asarray(Image.open(os.path.join(R, "firstin-s-pump.png")).convert("RGBA")).astype(np.float32)
c = np.asarray(Image.open(os.path.join(R, "firstin-s-pump-c.png")).convert("RGBA")).astype(np.float32)
t = a[170:280, 60:330, :3]                                             # 두 판 모두 온전한 차체로 자리를 맞춘다
v, _, loc, _ = cv2.minMaxLoc(cv2.matchTemplate(c[:, :, :3], t, cv2.TM_SQDIFF)); dx, dy = loc[0] - 60, loc[1] - 170
print("옮김", dx, dy, "오차 %.1f" % (v / t.size))
h, w = a.shape[:2]; P = 12
o = np.zeros((h + P, w, 4), np.float32); o[P:] = a                      # 위쪽 난간이 잘리지 않게 여백
c2 = cv2.warpAffine(c, np.float32([[1, 0, -dx], [0, 1, -dy + P]]), (w, h + P))
roof = np.zeros((h + P, w), np.uint8); cv2.fillPoly(roof, [np.array([(118, 62), (200, 30), (285, 0), (400, 0), (400, 62), (270, 100), (215, 100), (150, 78)]) + (0, P)], 1)
ca = (c2[:, :, 3] / 255 * roof)[:, :, None]; oa = o[:, :, 3:] / 255
al = oa + ca * (1 - oa); rgb = (o[:, :, :3] * oa + c2[:, :, :3] * ca * (1 - oa)) / np.maximum(al, 1e-4)
im = Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8)); p = os.path.join(R, "iso", "car-pump.png")
if os.path.exists(p): print("이미 있음")
else: im.save(p, optimize=True); print(im.size)
