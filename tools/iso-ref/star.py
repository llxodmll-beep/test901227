"""별 아이콘 둘을 매끈하게 다시 만든다(정기 16회차, 2027-01-02). 원본 tongje-icp-star*.png(227px)은 가장자리가 톱니라 같은 모양 · 색을 식으로 그린다.
원본은 그대로 두고 iso/s-star-y.webp(노랑) · iso/s-star-o.webp(주황)를 만든다.   python3 tools/iso-ref/star.py"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "taestep/media/iso/")
S, K = 560, 3; N = S * K
def pts(R, r): a = [-np.pi / 2 + i * np.pi / 5 for i in range(10)]; return np.array([[N / 2 + (R if i % 2 == 0 else r) * np.cos(t) * N, N * .525 + (R if i % 2 == 0 else r) * np.sin(t) * N] for i, t in enumerate(a)], np.int32)
m = np.zeros((N, N), np.uint8); cv2.polylines(m, [pts(.375, .195)], True, 255, int(N * .098), cv2.LINE_AA)      # 굵은 선 별 = 모서리가 둥근 별 고리
d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); w = N * .049; h = np.sqrt(np.clip(1 - (1 - np.clip(d / w, 0, 1)) ** 2, 0, 1)) * w * .8      # 둥근 단면
h = cv2.GaussianBlur(h.astype(np.float32), (0, 0), N * .006); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, scale=.125), cv2.Sobel(h, cv2.CV_32F, 0, 1, scale=.125)
n = np.dstack([-gx, -gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True); L = np.array([-.45, -.62, .64]); L /= np.linalg.norm(L)
df = np.clip((n * L).sum(2), 0, 1); hv = L + [0, 0, 1]; hv = hv / np.linalg.norm(hv); sp = np.clip((n * hv).sum(2), 0, 1) ** 38
for k, lo, hi in (("y", (214, 120, 8), (255, 196, 40)), ("o", (186, 38, 4), (255, 98, 26))):
    c = np.array(lo) + (np.array(hi) - lo) * np.clip(df * 1.15, 0, 1)[..., None] + (255 - np.array(hi)) * (sp * .55)[..., None]
    o = np.dstack([np.clip(c, 0, 255), m]).astype(np.uint8); i = Image.fromarray(o).resize((S, S), Image.LANCZOS); i.crop(i.getchannel("A").getbbox()).save(M + "s-star-%s.webp" % k, quality=92, method=6)
