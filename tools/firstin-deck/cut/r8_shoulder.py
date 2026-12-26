# 33쪽 돋보기 ② 펌프 조작 대원: 오른쪽 어깨 · 팔이 비어 셔터가 비쳐 보이던 것을, 온전한 뒷모습 대원(s-back-ff-cd.png)의 오른팔로 메운다
#   python3 -I tools/firstin-deck/cut/r8_shoulder.py → firstin-s-lens-pump-b.webp   (공기통 · 멜빵 · 허리띠는 원래 그림이 앞)
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/'; G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
im = Image.open(M + 'firstin-s-lens-pump.webp'); F = []
for i in range(im.n_frames): im.seek(i); F.append(np.array(im.convert('RGB')).astype(np.float32))
H, W = F[0].shape[:2]; Q = 3
def poly(L, b=.9): m = np.zeros((H * Q, W * Q), np.uint8); cv2.fillPoly(m, [np.int32(np.float32(L) * Q * 16)], 255, cv2.LINE_AA, 4); return cv2.resize(G(m.astype(np.float32) / 255, b * Q), (W, H), interpolation=cv2.INTER_AREA)
c = np.array(Image.open(M + 'iso/s-back-ff-cd.png').convert('RGBA')).astype(np.float32); yy, xx = np.mgrid[0:c.shape[0], 0:c.shape[1]].astype(np.float32)
c[..., 3] *= np.clip((xx - np.interp(yy, [0, 210, 262, 290], [318, 318, 343, 347])) / 3, 0, 1) * (yy > 118) * (yy < 352); c[..., :3] *= c[..., 3:] / 255
SX, SY = .74, .93                                                                  # 몸을 왼쪽으로 튼 자세라 폭을 줄인다. 어깨끈 끝(322, 132) → (519, 119)
R = np.float32([[SX, 0, 519 - 322 * SX], [0, SY, 119 - 132 * SY]]); arm = cv2.warpAffine(G(c, .6), R, (W, H), flags=cv2.INTER_LINEAR).clip(0, 255)
front = np.maximum.reduce([poly([(486, 100), (505, 104), (520, 110), (527, 124), (524, 138), (538, 146), (545, 160), (546, 180), (549, 183), (549, 190), (546, 196), (546, 262), (556, 268), (553, 292), (530, 304), (470, 300), (470, 130)]), poly([(400, 300), (556, 284), (560, 330), (400, 360)])])
al = arm[..., 3] / 255 * (1 - front); sh = np.roll(np.roll(G(arm[..., 3] / 255, 4), 5, 1), 4, 0) * .3 * (1 - front) * (1 - al)
k = al[..., None] / np.maximum(arm[..., 3:] / 255, 1e-3); tone = np.float32([1.1, 1.08, 1.0]); O = [Image.fromarray(((f * (1 - sh[..., None])) * (1 - al[..., None]) + arm[..., :3] * tone * k).clip(0, 255).astype(np.uint8)) for f in F]
O[0].save(M + 'firstin-s-lens-pump-b.webp', save_all=True, append_images=O[1:], duration=60, loop=0, quality=86, method=4); print(O[0].size, len(O))
