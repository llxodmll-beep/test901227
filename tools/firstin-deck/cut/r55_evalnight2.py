"""50 · 53쪽처럼 평가실 그림을 크게 쓰는 장: r53 은 방 테두리가 톱니처럼 거칠다. 바깥 경계를 매끈하게 고르고 남은 연보라 테를 걷는다.
  python3 tools/firstin-deck/cut/r55_evalnight2.py → firstin-g-evalroom3-nt2.jpg (원본 · -nt 는 그대로)"""
import cv2, numpy as np
a = cv2.imread('taestep/media/firstin-g-evalroom3.jpg'); H, W = a.shape[:2]
f = np.zeros((H + 2, W + 2), np.uint8); b = a.copy()
for p in ((2, 2), (W - 3, 2), (2, H - 3), (W - 3, H - 3), (W // 2, 4), (W // 2, H - 5)):
    if not f[p[1] + 1, p[0] + 1]: cv2.floodFill(b, f, p, 0, (3, 3, 3), (3, 3, 3), 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY)
m = f[1:-1, 1:-1]
# 바탕에서 이어진 푸른빛(연보라 그림자)도 바깥으로: 테두리는 따뜻한 회색이라 파랑-빨강 차이가 작다
d = cv2.GaussianBlur(a, (0, 0), 1.5).astype(int); lil = ((d[..., 0] - d[..., 2] > 16) & (d.min(-1) > 95)).astype(np.uint8)
near = cv2.dilate(m, np.ones((61, 61), np.uint8)) > 0
n, lab = cv2.connectedComponents(((m > 0) | ((lil > 0) & near)).astype(np.uint8)); keep = np.unique(lab[m > 0]); out = np.isin(lab, keep[keep > 0])
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); o = cv2.morphologyEx(out.astype(np.uint8) * 255, cv2.MORPH_CLOSE, k); o = cv2.morphologyEx(o, cv2.MORPH_OPEN, k)
s = cv2.GaussianBlur(o.astype(np.float32) / 255, (0, 0), 9)          # 경계를 고르게
s = np.clip((s - .30) / .16, 0, 1)[..., None]                         # 4px 쯤 안쪽에서 부드럽게 끊는다
cv2.imwrite('taestep/media/firstin-g-evalroom3-nt2.jpg', (a * (1 - s) + np.float32([0x21, 0x11, 0x0B]) * s).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
