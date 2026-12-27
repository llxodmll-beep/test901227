"""51쪽 해설 장의 평가실 그림(2026-12-28 밤 업그레이드): 방 바깥의 밝은 연보라 바탕만 교안의 밤 배경색으로. 방 안은 그대로, 원본 evalroom3 은 다른 쪽이 그대로 쓴다.
  python3 tools/firstin-deck/cut/r53_evalnight.py → firstin-g-evalroom3-nt.jpg"""
import cv2, numpy as np
a = cv2.imread('taestep/media/firstin-g-evalroom3.jpg'); H, W = a.shape[:2]; f = np.zeros((H + 2, W + 2), np.uint8); b = a.copy()
for p in ((2, 2), (W - 3, 2), (2, H - 3), (W - 3, H - 3), (W // 2, 4), (W // 2, H - 5)):
    if not f[p[1] + 1, p[0] + 1]: cv2.floodFill(b, f, p, 0, (3, 3, 3), (3, 3, 3), 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY)
m = f[1:-1, 1:-1]; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5))); print('바깥 비율', round(float((m > 0).mean()), 3)); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))), (0, 0), .9).astype(np.float32)[..., None] / 255
cv2.imwrite('taestep/media/firstin-g-evalroom3-nt.jpg', (a * (1 - m) + np.float32([0x21, 0x11, 0x0B]) * m).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
