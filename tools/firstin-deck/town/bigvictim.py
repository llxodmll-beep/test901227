"""25쪽 끝 확대 창의 구조대상자(2026-12-27 사용자 요청 「확대했을때 화질 이정도는 너무 안좋아」): 크게 다시 뽑은 창문(town.py zoomv) + 고화질 인물 → 1520×912
    python3 bigvictim.py <zoomv.jpg> <나올 그림>"""
import os, sys, cv2, numpy as np
from PIL import Image, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'taestep', 'media', '')
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32); H, W = im.shape[:2]; x0, y0, x1, y1 = 253, 187, 1187, 801; R = 2
yy, xx = np.mgrid[:H, :W].astype(np.float32); u, v = (xx - x0) / (x1 - x0), (yy - y0) / (y1 - y0)
# 방 안: 위는 연기로 어둡고 아래 · 오른쪽은 불빛이 돈다
rng = np.random.default_rng(4); n = sum(cv2.resize(rng.random((k * 2 // 3 + 2, k + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * a for k, a in ((4, .5), (9, .3), (20, .2)))
warm = np.clip(.15 + .75 * v + .25 * (n - .5), 0, 1)[..., None]; room = np.float32([34, 24, 26]) * (1 - warm) + np.float32([150, 78, 44]) * warm; sm = np.clip((.62 - v) * 1.7 + (n - .5) * 1.3, 0, .9)[..., None]; room = room * (1 - sm) + np.float32([30, 27, 32]) * sm
m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (x0, y0), (x1, y1), 255, -1); m = cv2.GaussianBlur(m, (0, 0), 1.0)[..., None] / 255.; o = im * (1 - m) + room * m
e = np.minimum.reduce([(xx - x0) / 46, (x1 - xx) / 60, (yy - y0) / 60]); o *= 1 - (np.clip(1 - e, 0, 1) * .45)[..., None] * m      # 창틀이 드리운 그늘
f = Image.open(M + 'iso/fig-victim.png').convert('RGBA'); f = f.crop(f.getbbox()); fh = 800; f = f.resize((round(f.width * fh / f.height), fh), Image.LANCZOS); a = np.asarray(f).astype(np.float32); al = a[..., 3:] / 255
X, Y = (x0 + x1) // 2 - f.width // 2, y0 + 40; L = np.zeros((H, W, 4), np.float32); h = min(H - Y, a.shape[0]); L[Y:Y + h, X:X + a.shape[1]] = np.dstack([a[:h, :, :3], a[:h, :, 3:]]); A = L[..., 3:] / 255; A = A * (yy < y1 - 1)[..., None]
c = L[..., :3] * (np.float32([1.02, .93, .88]) + np.float32([.12, .0, -.08]) * np.clip(v, 0, 1)[..., None]); sh = cv2.GaussianBlur(np.roll(A[..., 0], (14, 18), (0, 1)), (0, 0), 16)[..., None] * m; o *= 1 - .35 * sh * (1 - A); o = o * (1 - A) + c * A
w = 1200; cx, cy = (x0 + x1) // 2, 500; hh = int(w * .6); o = Image.fromarray(o.clip(0, 255).astype(np.uint8)).crop((cx - w // 2, cy - hh // 2, cx + w // 2, cy + hh // 2)).resize((1520, 912), Image.LANCZOS); o.save(sys.argv[2], quality=95)
