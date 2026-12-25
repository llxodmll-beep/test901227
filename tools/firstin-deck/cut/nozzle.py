# 방수조(관창수 + 보조) 조각과 움직이는 물줄기 — 2026-12-25 사용자 요청 "화재진압대원 레퍼런스 미니어처로 · 방수하는 모습도 보완"
# 대원 = 미니어처 레퍼런스의 진압대원(taestep/media/iso/obj-p-crew.jpg, 면체 착용 · 관창을 든 자세)을 오려 좌우로 뒤집은 것
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/'
im = cv2.imread(M + 'iso/obj-p-crew.jpg'); a = im[143:779, 800:1158].copy()
g = np.full(a.shape[:2], cv2.GC_PR_BGD, np.uint8)
g[20:560, 40:305] = cv2.GC_PR_FGD; g[:20] = 0; g[566:] = 0; g[:, :36] = 0; g[:, 306:] = 0; g[330:, 218:] = 0; g[300:, :66] = 0; g[:115, 208:] = 0; g[:118, :90] = 0
poly = lambda p, v: cv2.fillPoly(g, [np.int32(p)], v)
poly([(110, 60), (190, 55), (195, 110), (170, 128), (120, 110)], 1); poly([(75, 180), (200, 150), (235, 250), (205, 330), (85, 320)], 1)
poly([(85, 340), (200, 340), (195, 480), (155, 490), (145, 400), (118, 490), (80, 490)], 1); poly([(50, 140), (85, 130), (85, 260), (55, 260)], 1)
poly([(80, 522), (125, 525), (132, 556), (90, 550)], 1); poly([(160, 505), (205, 500), (228, 525), (165, 520)], 1); poly([(185, 285), (290, 262), (295, 285), (190, 305)], 1)
hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int); sky = (a[..., 0].astype(int) - a[..., 2] > 22) & (a[..., 2] > 130); g[sky] = 0
stone = (hsv[..., 1] < 32) & (hsv[..., 2] > 88) & (np.arange(a.shape[0])[:, None] > 486); g[stone] = 0
cv2.grabCut(a, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
q = ((g == 1) | (g == 3)).astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(q); q = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5))); al = cv2.GaussianBlur(cv2.erode(q, np.ones((3, 3))).astype(np.float32), (0, 0), .9)
man = np.dstack([a, (al * 255).astype(np.uint8)])[:, ::-1]                       # 왼쪽을 겨눈다
cv2.imwrite('/tmp/man.png', man)
W, H = 640, 640; out = np.zeros((H, W, 4), np.float32)
def put(s, x, y, dim=1.):
    r = np.s_[y:y + s.shape[0], x:x + s.shape[1]]; al = s[..., 3:].astype(np.float32) / 255
    out[r][..., :3] = s[..., :3] * dim * al + out[r][..., :3] * (1 - al); out[r][..., 3:] = al + out[r][..., 3:] * (1 - al)
def hose(p, w=24):
    p = np.float32(p); t = np.linspace(0, 1, 160)[:, None]; n = len(p) - 1
    from math import comb
    c = sum(comb(n, i) * t ** i * (1 - t) ** (n - i) * p[i] for i in range(n + 1)).astype(np.int32)
    for ww, col in ((w + 4, (96, 112, 128)), (w, (176, 198, 214)), (w - 12, (214, 230, 240))):
        L = np.zeros((H, W), np.uint8); cv2.polylines(L, [c], False, 255, ww, cv2.LINE_AA); s = np.dstack([np.full((H, W, 3), col, np.uint8), L]); put(s, 0, 0)
sh = np.zeros((H, W), np.uint8)
for cx in (205, 385): cv2.ellipse(sh, (cx, 566), (105, 20), -4, 0, 360, 255, -1)
sh = cv2.GaussianBlur(sh, (0, 0), 9); put(np.dstack([np.zeros((H, W, 3), np.uint8), (sh * .42).astype(np.uint8)]), 0, 0)
hose([(395, 340), (470, 380), (520, 470), (560, 590), (636, 582)])                # 보조 뒤로 이어지는 호스
put(man[:, :], 190, 4, .94); hose([(225, 300), (300, 330), (330, 330), (392, 318)], 22)
put(man, 10, 0)
o = out.copy(); o[..., 3] *= 255; o = np.clip(o, 0, 255).astype(np.uint8); cv2.imwrite(M + 'firstin-s-nozzle.png', cv2.resize(o, (480, 480), interpolation=cv2.INTER_AREA))
# ── 물줄기: 오른쪽 끝(관창)에서 왼쪽 불로. 가운데 굵은 줄 + 퍼지는 물보라 + 불에 닿는 자리의 수증기. 24컷이 이어진다
N, w, h = 24, 440, 260; rng = np.random.default_rng(7); fr = []
x0, y0, x1 = 432, 118, 120
P = [(rng.random(), rng.normal() * .5, rng.random() * .6 + .4, rng.integers(1, 3)) for _ in range(420)]
V = [(rng.random(), rng.normal() * 34, rng.random() * 17 + 9) for _ in range(40)]
arc = lambda t: (x0 + (x1 - x0) * t, y0 - 46 * t * (1 - t) * 2 + 10 * t)
for f in range(N):
    A = np.zeros((h * 2, w * 2), np.float32); T = f / N
    for t in np.linspace(0, 1, 90):
        x, y = arc(t); cv2.circle(A, (int(x * 2), int(y * 2)), int(4 + 11 * t ** 1.3), .30 + .28 * (1 - t), -1, cv2.LINE_AA)
    A = cv2.GaussianBlur(A, (0, 0), 3)
    B = np.zeros_like(A)
    for p, s, l, z in P:
        t = (p + T * z) % 1; t2 = min(1.05, t + .045 * l); r = 3 + 22 * t ** 1.4; xa, ya = arc(t); xb, yb = arc(t2)
        cv2.line(B, (int(xa * 2), int((ya + s * r) * 2)), (int(xb * 2), int((yb + s * (3 + 22 * t2 ** 1.4)) * 2)), .55 + .45 * l, 2 if t < .5 else 3, cv2.LINE_AA)
    B = cv2.GaussianBlur(B, (0, 0), 1.1); C = np.zeros_like(A)
    for p, s, r in V:
        t = (p + T) % 1; al = np.sin(np.pi * t) * .5; L = np.zeros_like(A); cv2.circle(L, (int((x1 - 6 + s * .8 - 16 * t) * 2), int((y0 + 14 - 96 * t + s * .25) * 2)), int(r * (1 + t) * 1.25), 1, -1); C = np.maximum(C, 0) + L * al
    C = .62 * (1 - np.exp(-.75 * cv2.GaussianBlur(C, (0, 0), 9)))
    al = np.clip(np.maximum(A * .9 + B, C), 0, 1); mixw = np.clip(B * 1.1 + C, 0, 1)[..., None]
    col = np.float32([196, 228, 250]) * (1 - mixw) + 255 * mixw
    s = cv2.resize(np.dstack([col, al * 255]), (w, h), interpolation=cv2.INTER_AREA); fr.append(Image.fromarray(np.clip(s, 0, 255).astype(np.uint8), 'RGBA'))
fr[0].save(M + 'firstin-s-water.webp', save_all=True, append_images=fr[1:], duration=45, loop=0, quality=80, method=4)
