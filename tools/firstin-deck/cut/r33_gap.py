"""걷는 대원 조각(en24)의 팔과 가슴 사이에 남은 흰 · 하늘색 바탕을 그늘색으로(2026-12-27). en24-d-v → en24-d-w"""
import cv2, numpy as np
from PIL import Image
for a, b in (('en24-d-v', 'en24-d-w'),):
    s = np.asarray(Image.open('taestep/media/firstin-s-%s.webp' % a).convert('RGBA')).copy()
    for i in range(25): q = s[108:144, i * 265 + 82:i * 265 + 106]; m = (q[..., 3] > 40) & (q[..., :3].min(-1) > 130); q[cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = (34, 32, 36, 255)
    Image.fromarray(s).save('taestep/media/firstin-s-%s.webp' % b, quality=90, method=6)
