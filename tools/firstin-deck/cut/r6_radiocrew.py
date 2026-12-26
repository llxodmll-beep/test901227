# 44쪽 무전 장면(2026-12-26 사용자 요청): 레퍼런스 진압대원 2인 1조(관창)를 화단 위가 아니라 인도 위에 세우고, 호스를 인도를 따라 펌프차 뒤까지 잇는다
#   python3 -I tools/firstin-deck/cut/r6_radiocrew.py <s-nozzle-c.png> [바탕 캡처 1920×1080] [확인 그림]   → firstin-s-radiocrew.webp   ※ 좌표 = 화면 px(1920 기준), 상자 BOX
import cv2, numpy as np, sys
from PIL import Image
Z = 4; BOX = (744, 504, 984, 652); W, H = (BOX[2] - BOX[0]) * Z, (BOX[3] - BOX[1]) * Z; G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); sc = .2185; X, Y = 755, 634 - 535 * sc
P = lambda L: np.float32([((x - BOX[0]) * Z, (y - BOX[1]) * Z) for x, y in L]); q = lambda u, v: (X + u * sc, Y + v * sc)
t = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32); th, tw = t.shape[:2]; yy, xx = np.mgrid[0:th, 0:tw]
al = t[..., 3].copy(); al[(xx > 405) & (yy > 322)] = 0; al[(xx > 393) & (yy > 300) & (yy <= 322) & (t[..., :3].min(2) > 120)] = 0; al[(yy > 500) & (al < 235) & (t[..., :3].max(2) < 70)] = 0      # 꼬리 호스 · 옛 그림자는 빼고 새로 그린다
al[(xx > 388) & (yy > 330) & (yy < 520) & (t[..., 2] > 150) & (t[..., :3].max(2) - t[..., :3].min(2) < 40)] = 0
c = t[..., :3] * np.float32([1.02, .97, .92]); T = np.dstack([c * al[..., None] / 255, al / 255]); T = cv2.warpAffine(G(T, .35), np.float32([[sc * Z, 0, (X - BOX[0]) * Z], [0, sc * Z, (Y - BOX[1]) * Z]]), (W, H), flags=cv2.INTER_AREA)
A = np.zeros((H, W, 4), np.float32)
def add(col, m):
    global A; m = m[..., None]; A[..., :3] = A[..., :3] * (1 - m) + np.float32(col) * m; A[..., 3:] = A[..., 3:] * (1 - m) + m
sh = np.zeros((H, W), np.uint8)
for u, v, a in ((110, 505, 12), (205, 532, 12), (285, 503, 12), (372, 530, 13)): x, y = P([q(u, v)])[0]; cv2.ellipse(sh, (int(x + 10), int(y)), (a * Z, int(3.4 * Z)), -8, 0, 360, 255, -1)
add((38, 30, 42), G(sh.astype(np.float32) / 255, 6) * .5)
# 호스
K = np.float32([q(388, 296), q(408, 345), (848.5, 599), (858, 607.5), (874, 609), (900, 607), (928, 608), (952, 612), (976, 613)]); o = []; p = np.vstack([2 * K[0] - K[1], K, 2 * K[-1] - K[-2]])
for i in range(1, len(p) - 2):
    for k in np.linspace(0, 1, 50, endpoint=False): a, b, d, e = p[i - 1:i + 3]; o.append(.5 * (2 * b + (d - a) * k + (2 * a - 5 * b + 4 * d - e) * k * k + (3 * b - a - 3 * d + e) * k ** 3))
C = P(o); tn = np.gradient(C, axis=0); tn /= np.linalg.norm(tn, axis=1, keepdims=True) + 1e-6; nr = np.c_[-tn[:, 1], tn[:, 0]]; nr *= -np.sign(nr[:, 1:] + 1e-6); seg = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; wd = 5.0 * Z
def ln(off, k): L = np.zeros((H, W), np.uint8); cv2.polylines(L, [np.int32((C + nr * wd * off) * 8)], False, 255, max(1, int(wd * k)), cv2.LINE_AA, 3); return L.astype(np.float32) / 255
body = ln(0, 1); add((30, 24, 34), G(np.roll(ln(0, 1.1), 7, 0), 6) * .5); add((96, 84, 84), G(ln(0, 1.2), .7)); add((190, 178, 172), body); add((150, 138, 136), G(ln(-.27, .34), 1.4) * .8 * body); add((226, 216, 208), G(ln(.2, .28), 1.4) * .9 * body)
wv = np.zeros((H, W), np.uint8)
for d in np.arange(0, seg[-1], 5.5): j = min(int(np.searchsorted(seg, d)), len(C) - 1); cv2.line(wv, tuple(np.int32(C[j] + nr[j] * wd * .45 + tn[j] * 2)), tuple(np.int32(C[j] - nr[j] * wd * .45 - tn[j] * 2)), 255, 1, cv2.LINE_AA)
add((122, 108, 106), wv.astype(np.float32) / 255 * .3 * body)
j = int(np.searchsorted(seg, seg[-1] * .66))
for a, k, col in ((22, 1.42, (48, 48, 56)), (18, 1.28, (168, 172, 182)), (6, 1.4, (206, 210, 218))): L = np.zeros((H, W), np.uint8); pts = [C[j] + nr[j] * wd * k / 2 * s1 + tn[j] * a * s2 for s1, s2 in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; cv2.fillPoly(L, [np.int32(np.float32(pts) * 8)], 255, cv2.LINE_AA, 3); add(col, L.astype(np.float32) / 255)
trk = np.zeros((H, W), np.uint8); cv2.fillPoly(trk, [np.int32(P([(973, 500), (972.5, 580), (968.5, 600), (965, 625), (964, 660), (1000, 660), (1000, 500)]))], 255, cv2.LINE_AA); A *= (1 - trk[..., None].astype(np.float32) / 255)      # 펌프차 앞머리 뒤로 들어간다
A = A * (1 - T[..., 3:]) + T; a = A[..., 3:]; im = Image.fromarray(np.dstack([np.where(a > .004, A[..., :3] / np.maximum(a, .004), 0), a * 255]).clip(0, 255).astype(np.uint8), 'RGBA'); im.resize((W * 3 // 4, H * 3 // 4), Image.LANCZOS).save('taestep/media/firstin-s-radiocrew.webp', quality=92, method=6); print('BOX', BOX)
if len(sys.argv) > 3: b = Image.open(sys.argv[2]).convert('RGB').crop(BOX).resize((W, H), 3); b.paste(im, (0, 0), im); b.save(sys.argv[3])
