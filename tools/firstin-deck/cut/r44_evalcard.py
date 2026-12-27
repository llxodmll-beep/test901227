"""9쪽 「관찰 방식」 칸: 기동복 평가자(화면을 보며 무전)와 평가관실이 한 장에 있는 평가실 그림(firstin-g-evalroom3)에서 바탕만 걷어 낸다(2026-12-27 사용자 요청)."""
import os, numpy as np, cv2
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); a = cv2.imread(M + 'firstin-g-evalroom3.jpg'); h, w = a.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8)
for p in ((5, 5), (w - 6, 5), (5, h - 6), (w - 6, h - 6)): cv2.floodFill(a.copy(), m, p, 0, (5,) * 3, (5,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY)
k = (m[1:-1, 1:-1] == 0).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); k = cv2.erode(k, np.ones((5, 5), np.uint8)); al = cv2.GaussianBlur(k * 255., (0, 0), 1.6)
y, x = np.where(k); b = (x.min() - 4, y.min() - 4, x.max() + 5, y.max() + 5); im = Image.fromarray(np.dstack([a[..., ::-1], al.astype(np.uint8)])).crop(b); im = im.resize((1500, round(1500 * im.height / im.width)), Image.LANCZOS); im.save(M + 'firstin-s-how-room-a.webp', quality=88, method=6); print(b, im.size)
