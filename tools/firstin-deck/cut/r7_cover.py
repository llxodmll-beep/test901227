# 표지(2026-12-26 사용자 요청 「지휘관 무전 뒷모습 또렷하게」): 배경에 그려진 흐린 지휘관을 지우고(firstin-g-front-d-c3.jpg), 레퍼런스의 무전하는 뒷모습을 저녁 색을 옅게 입혀 따로 세운다(firstin-s-cmdr-radio-d.webp)
import cv2, numpy as np
from PIL import Image
M = '/home/user/test901227/taestep/media/'
im = cv2.imread(M + 'firstin-g-front-d-c2.jpg'); X0, Y0 = 1080, 700
P = lambda *p: np.array([[X0 + a / 3, Y0 + b / 3] for a, b in p], np.float32)
m = np.zeros(im.shape[:2], np.uint8)
for q in (P((570, 195), (705, 195), (712, 330), (770, 380), (822, 480), (812, 690), (775, 700), (800, 1045), (640, 1080), (495, 1060), (530, 700), (455, 720), (450, 610), (500, 470), (545, 350), (565, 330)), P((140, 940), (560, 940), (740, 985), (740, 1050), (400, 1055), (180, 1015))):
    cv2.fillPoly(m, [np.int32(q)], 255)
m = cv2.dilate(m, np.ones((7, 7)))
out = im.copy(); H, W = m.shape
# 인도 · 연석 · 흰 줄: 줄마다 왼쪽과 오른쪽 색을 이어 채운다(선이 거의 가로라 그대로 이어진다)
for y in range(760, 905):
    xs = np.where(m[y] > 0)[0]
    if not len(xs): continue
    a, b = xs[0], xs[-1]; L, R = im[y, a - 14:a - 2], im[y + 0, b + 3:b + 15]
    t = ((np.arange(a, b + 1) - a) / max(1, b - a))[:, None]; l = np.median(L, 0); r = np.median(R, 0); fill = l * (1 - t) + r * t + np.random.default_rng(y).normal(0, 2.4, (b - a + 1, 1))
    out[y, a:b + 1] = np.where(m[y, a:b + 1, None] > 0, fill, out[y, a:b + 1]).clip(0, 255)
# 아스팔트: 옆 깨끗한 바닥의 결을 옮기고 밝기는 둘레에 맞춘다
hole = m.copy(); hole[:905] = 0; ok = (m == 0).astype(np.float32); ok[:880] = 0; low = cv2.GaussianBlur(im.astype(np.float32) * ok[..., None], (0, 0), 26) / np.maximum(cv2.GaussianBlur(ok, (0, 0), 26), 1e-4)[..., None]
src = im.astype(np.float32); hi = src - cv2.GaussianBlur(src, (0, 0), 6); tex = np.roll(hi, -230, 1)
out = np.where(hole[..., None] > 0, (low + tex).clip(0, 255), out).astype(np.uint8)
k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.5)[..., None]; k = np.maximum(k, (m > 0)[..., None]); out = (im * (1 - k) + out * k).astype(np.uint8)
cv2.imwrite(M + 'firstin-g-front-d-c3.jpg', out, [1, 90])
a = np.asarray(Image.open(M + 'iso/s-cmdr-back2-e.png').convert('RGBA')).astype(np.float32); b = np.asarray(Image.open(M + 'iso/s-cmdr-back2-ed.png').convert('RGBA')).astype(np.float32); c = a * .62 + b * .38
Image.fromarray(c.astype(np.uint8)).save(M + 'firstin-s-cmdr-radio-d.webp', quality=92, method=6)
