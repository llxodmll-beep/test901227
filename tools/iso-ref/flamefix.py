"""불꽃 조각(firstin-s-flame.png)에 딸려 온 창틀 자국을 지우고 불꽃만 남긴 판(iso/fig-flame.png)을 만든다."""
import numpy as np, cv2
from PIL import Image
i = Image.open('taestep/media/firstin-s-flame.png').convert('RGBA')
k = 3; i = i.resize((i.width * k, i.height * k), Image.LANCZOS)
a = np.asarray(i).astype(np.float32); al = a[:, :, 3]
warm = a[:, :, 0] - a[:, :, 2]                                  # 불꽃 = 붉은 기 - 푸른 기가 큼, 창틀 자국 = 무채색
core = ((al > 70) & (warm > 90)).astype(np.uint8)
n, lb, st, _ = cv2.connectedComponentsWithStats(core)
big = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8)
fill = cv2.morphologyEx(big, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))   # 불꽃 속 밝은 점은 남긴다
m = cv2.GaussianBlur(cv2.dilate(fill, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 3)
h, w = al.shape; x = np.arange(w)
m *= np.clip(np.minimum(x, w - 1 - x) / 18, 0, 1)[None, :]      # 좌우 끝은 부드럽게 사라지게
m *= np.clip((h - 1 - np.arange(h)) / 9, 0, 1)[:, None]
al2 = al * m
# 불꽃 속 가장 밝은 점은 반쯤 비쳐 어두운 바탕에서 회색으로 보인다 → 노란 불빛으로 채운다
hot = (al > 40) & (a[:, :, 1] > 170) & (cv2.erode(fill, np.ones((9, 9), np.uint8), borderValue=0) > 0)
hot &= ~((np.arange(h)[:, None] > h * .945) & (np.arange(w)[None, :] > w * .24))   # 창틀 윗면은 불꽃이 아니다
sp = cv2.GaussianBlur(hot.astype(np.float32), (0, 0), 1.2)
a[:, :, 2] = np.minimum(a[:, :, 2], a[:, :, 1] * (1 - .45 * sp)); a[:, :, 0] = np.maximum(a[:, :, 0], 250 * sp)
al2 = np.maximum(al2, 255 * sp)
# 맨 아래 창틀 선(무채색)
low = np.arange(h)[:, None] > h * .8
al2 = np.where(low & ~hot, al2 * np.clip((warm - 70) / 80, 0, 1) ** 1.5, al2); al2[al2 < 14] = 0
o = Image.fromarray(np.dstack([a[:, :, :3], al2]).clip(0, 255).astype(np.uint8))
o = o.crop(o.getchannel('A').getbbox()); o.save('taestep/media/iso/fig-flame.png', optimize=True)
b = np.asarray(o)[:, :, 3]; print(o.size, '가장자리 최대', b[:, 0].max(), b[:, -1].max(), b[0].max(), b[-1].max())
