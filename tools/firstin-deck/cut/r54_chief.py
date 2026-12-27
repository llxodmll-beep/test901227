"""지휘팀장(상급지휘관)의 빨간 헬멧 -> 청록 (2026-12-28 사용자 승인). 원본은 두고 새 이름으로 넣는다.
빨강은 구조대원 헬멧 색이라 헷갈렸다. 헬멧 상자 안의 빨강만 바꾸고 형광 조각 · 목 가리개 · 뒤 지휘차는 그대로."""
import os
import cv2
import numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(__file__), '../../../taestep/media/')
JOBS = [('firstin-g-handover2-n-i-c13h.jpg', 'firstin-g-handover2-n-i-c13t.jpg', (1581, 807, 1614, 835)),
        ('firstin-g-handover2-n-i-c14h.jpg', 'firstin-g-handover2-n-i-c14t.jpg', (1581, 807, 1614, 835)),
        ('firstin-g-handover2-i-c9h.jpg', 'firstin-g-handover2-i-c9t.jpg', (1581, 801, 1614, 830)),
        ('firstin-s-lit-hand-v.webp', 'firstin-s-lit-hand-w.webp', (681, 162, 714, 191))]
for a, b, (x0, y0, x1, y1) in JOBS:
    im = Image.open(M + a); al = im.getchannel('A') if im.mode == 'RGBA' else None
    n = np.array(im.convert('RGB')); c = n[y0:y1, x0:x1]
    h = cv2.cvtColor(c, cv2.COLOR_RGB2HSV).astype(float); H, S, V = h[..., 0], h[..., 1], h[..., 2]
    yy, xx = np.mgrid[y0:y1, x0:x1]              # 헬멧 둘레 타원 (얼굴 · 목 가리개 · 지휘차는 밖)
    cx, cy = x0 + 16.7, y0 + 13.6
    ell = ((xx - cx) / 15) ** 2 + ((yy - cy) / 13.4) ** 2 < 1
    hue = np.where(H > 90, H - 180, H)           # 빨강 = 0 둘레
    red = ell & (hue > -22) & (hue < 9) & (S > 85) & (V > 30)
    edge = ell & (hue >= 9) & (hue < 24) & (S > 120) & (yy < cy + 8)   # 형광 조각 가장자리의 주황 번짐
    e = cv2.cvtColor(np.stack([np.full_like(H, 30), S, V], -1).astype('uint8'), cv2.COLOR_HSV2RGB)
    c = np.where(edge[..., None], e, c)
    m = np.where(red, 1, np.where(edge, ((24 - hue) / 13).clip(0, 1), 0))[..., None]
    r2 = ((xx - cx) / 15) ** 2 + ((yy - cy) / 13.4) ** 2              # 둘레에 번진 붉은 테 -> 길바닥 색
    ring = ~ell & (r2 < 1.9) & (hue > -48) & (hue < 9) & ((yy < cy + 3) | (xx > cx + 8)) & (yy < cy + 13)
    g = c.mean(-1, keepdims=True) * (np.array([.97, .96, 1.18]) if 'lit' not in a else np.array([1., 1., 1.]))
    c = np.where(ring[..., None], g, c)
    t = np.stack([np.full_like(H, 88 if 'lit' in a else 95), np.minimum(S * .92, 205), V * .66], -1).clip(0, 255).astype('uint8')
    t = cv2.cvtColor(t, cv2.COLOR_HSV2RGB)
    n[y0:y1, x0:x1] = (c * (1 - m) + t * m).round().astype('uint8')
    o = Image.fromarray(n)
    if al is not None: o.putalpha(al); o.save(M + b, quality=95, method=6)
    else: o.save(M + b, quality=91, subsampling=0)
    print(b, int(red.sum()))
