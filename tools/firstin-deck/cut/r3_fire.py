# 3차 보완: 불꽃 · 검은 연기를 모션 레퍼런스 47장 「AI 영상」(media/dronecenter-v-fire.mp4)에서 그대로 떠 온다(투명 배경 · 이어 도는 움직이는 WebP)
#   python3 tools/firstin-deck/cut/r3_fire.py → firstin-s-flamev.webp · firstin-s-smokev.webp
import cv2, numpy as np, os
from PIL import Image
M = 'taestep/media/'; c = cv2.VideoCapture(M + 'dronecenter-v-fire.mp4'); V = []
while True:
    ok, f = c.read()
    if not ok: break
    V.append(f)
V = V[::2]; print(len(V), V[0].shape)                              # 초당 12장
def loop(L, n):                                                     # 끝 n장을 처음 n장으로 서서히 이어 끊김 없이 돈다
    L = [a.astype(np.float32) for a in L]; k = len(L) - n
    P = lambda a: np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]])
    def U(a): al = a[..., 3:] / 255; return np.dstack([np.where(al > .01, a[..., :3] / np.maximum(al, .01), 0), a[..., 3]])
    return [L[i] if i >= n else U(P(L[k + i]) * (1 - i / n) + P(L[i]) * (i / n)) for i in range(k)]
def save(fr, out, q): fr = [Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)[..., [2, 1, 0, 3]], 'RGBA') for a in fr]; fr[0].save(M + out, save_all=True, append_images=fr[1:], duration=83, loop=0, quality=q, method=4); print(out, len(fr), fr[0].size, os.path.getsize(M + out) // 1024, 'KB'); return fr
# 불꽃: 가운데 큰 불기둥(원본 x 745~985, y 55~290). 주황 · 노랑만 남기고, 밑동은 둥글게 풀린다
X0, Y0, X1, Y1 = 740, 48, 985, 292; H, W = Y1 - Y0, X1 - X0; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fr = []
edge = np.clip(np.minimum(np.minimum(xx, W - 1 - xx) / 34, np.minimum(yy, H - 1 - yy) / 26), 0, 1) ** .8
for f in V:
    a = f[Y0:Y1, X0:X1].astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]
    al = np.clip((r - .62 * b - .25 * g - 56) / 88, 0, 1) * np.clip((r - 105) / 70, 0, 1) * np.clip((r - b - 84) / 46, 0, 1); al = np.maximum(al, np.clip((g - 178) / 40, 0, 1) * np.clip((r - 225) / 20, 0, 1) * np.clip((r - b - 14) / 30, 0, 1)); al = np.maximum(al, cv2.morphologyEx(al.astype(np.float32), cv2.MORPH_CLOSE, np.ones((9, 9))) * .9 * (r > 200)); al = cv2.GaussianBlur(al, (0, 0), .8) * edge
    fr.append(np.dstack([np.clip(a * np.float32([.9, 1.08, 1.12]) + np.float32([0, 6, 14]), 0, 255), al * 255]))
A = save(loop(fr, 12), 'firstin-s-flamev.webp', 82)
# 연기: 큰 연기 덩어리(원본 x 380~760, y 0~240)를 같은 비율로 가져와, 창에서 오른쪽 위로 피어오르는 기둥 모양으로만 오려 낸다(결을 늘리거나 누르지 않는다)
W, H, SC = 420, 470, .50; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); v = 1 - yy / H
cx = W * (.24 + .46 * v ** 1.05); wd = W * (.085 + .20 * v ** .85); u = (xx - cx) / wd
mx = (575 + (xx - W / 2) * SC).astype(np.float32); my = (238 - (H - yy) * SC).astype(np.float32); my = np.clip(my, 1, 400); fr = []; rng = np.random.default_rng(3)
F2 = np.fft.fft2(rng.standard_normal((H * 2, W))); ky, kx = np.fft.fftfreq(H * 2)[:, None], np.fft.fftfreq(W)[None]; n0 = np.real(np.fft.ifft2(F2 * np.exp(-((ky ** 2 + kx ** 2) * (2 * np.pi * 15) ** 2) / 2))).astype(np.float32); n0 /= n0.std()
Fn = len(V) - 12
for i, f in enumerate(V):
    s = f.astype(np.float32); g = s @ np.float32([.3, .5, .2]); hot = np.clip((s[..., 2] - s[..., 0] - 22) / 40, 0, 1); hot = cv2.GaussianBlur(hot, (0, 0), 2); g = g * (1 - hot) + 46 * hot
    t0 = np.roll(n0, -int(round(i / Fn * H * 2)) % (H * 2), 0)[:H]
    d = cv2.remap(g, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); lo = cv2.GaussianBlur(d, (0, 0), 46); d = np.clip(40 + 26 * v + (d - lo) * 1.75, 10, 168); z = np.clip((v - .20) / .14, 0, 1); d = d * z + (30 + 14 * np.clip(t0 * .5 + .5, 0, 1)) * (1 - z)
    t = np.roll(n0, -int(round(i / Fn * H * 2)) % (H * 2), 0)[:H]; w = u + t * .20 * np.clip(v * 3, .3, 1)
    al = np.clip(1.32 - np.abs(w) ** 1.7, 0, 1) * np.clip(v * 11, 0, 1) * np.clip((1 - v) * 3.0, 0, 1) ** .8 * (1 - .30 * v); al = cv2.GaussianBlur(al.astype(np.float32), (0, 0), 2.2)
    fr.append(np.dstack([d * 1.04, d, d, al * 240]).astype(np.float32))
B = save(loop(fr, 12), 'firstin-s-smokev.webp', 74)
bg = Image.new('RGB', (1900, 760), (120, 92, 88))
for j in range(6): a = A[j * 9]; bg.paste(a, (j * 250, 0), a); b = B[j * 9].resize((315, 352)); bg.paste(b, (j * 316, 330), b)
bg.save('/tmp/claude-0/s/007334237680/scratchpad/r3/fire.jpg', quality=88)
