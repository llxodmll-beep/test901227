"""흰 구급차(iso/s-amb3d-e.png) 옆면 아래의 노란 얼룩 · 살색 자국을 지운다 → iso/s-amb3d-f.png (정기 11회차, 2026-12-30).
옆 문짝의 깨끗한 색을 같은 높이에서 줄마다 가져와 메운다."""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taestep', 'media', 'iso', '')
a = np.array(Image.open(M + 's-amb3d-e.png').convert('RGBA')).astype(np.float32); H = a.shape[0]
h = cv2.cvtColor(a[..., :3].astype(np.uint8), cv2.COLOR_RGB2HSV); w = np.zeros(a.shape[:2], np.uint8); w[148:181, 50:104] = 1
s = ((h[..., 1] > 14) & (h[..., 2] > 150) & (w > 0)).astype(np.uint8); s = cv2.dilate(cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)) & w
src = np.median(a[:, 109:128, :3], 1); src = cv2.GaussianBlur(src[:, None], (1, 5), 0)[:, 0]; o = a.copy()
for y, x in zip(*np.where(s)):
    v = min(H - 1., y + (108 - x) * .055); i = int(v); f = v - i; o[y, x, :3] = src[i] * (1 - f) + src[min(H - 1, i + 1)] * f
k = cv2.GaussianBlur(s.astype(np.float32), (0, 0), .7)[..., None]; o[..., :3] = np.where(s[..., None] > 0, o[..., :3], a[..., :3] * (1 - k) + cv2.GaussianBlur(o[..., :3], (0, 0), 1) * k)
Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(M + 's-amb3d-f.png')
