# 38장: 스포트라이트 드론이 떠올라 건물을 360도 돌며 삼각형 스캔 빛으로 벽을 훑어 촬영하는 움직이는 그림 (2026-12-25 사용자 요청)
# 뒤로 돌 때는 작아지고 건물에 가린다. 한 번 재생하고 마지막 자리에 떠 있다. 좌표 = 장(1920x1080), 저장 상자 = BOX
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/'; BOX = (380, 114, 1290, 850); W, H = BOX[2] - BOX[0], BOX[3] - BOX[1]; FPS = 14
dr = cv2.imread(M + 'firstin-s-drone2.png', -1).astype(np.float32) / 255.; LAMP = (432 / 1100, 490 / 650)
t = cv2.imread(M + 'firstin-g-entry-top-n.png', -1)[..., 3]; mask = np.zeros((1080, 1920), np.uint8)       # 건물 가림(장 좌표로)
PX0, PSC = -205, .8; x, y, w, h = PX0 + 880 * PSC, 0, 840 * PSC, 560 * PSC; mask[0:int(h), int(x):int(x) + int(w)] = cv2.resize(t, (int(w), int(h)))
hide = mask[BOX[1]:BOX[3], BOX[0]:BOX[2], None].astype(np.float32) / 255.
OX, OY, RX, RY = 835, 262, 352, 104; PAD = (459, 775); ST = (OX - RX, OY)
ease = lambda u: u * u * (3 - 2 * u)
def over(d, c, a):                                                    # 색 c(BGR 0~1) · 투명도 a 를 위에 얹기
    a = a[..., None] if a.ndim == 2 else a; na = a + d[..., 3:] * (1 - a); d[..., :3] = np.where(na > 1e-4, (c * a + d[..., :3] * d[..., 3:] * (1 - a)) / np.maximum(na, 1e-4), 0); d[..., 3:] = na
def drone(d, x, y, w, tilt):
    k = w / dr.shape[1]; A = cv2.getRotationMatrix2D((dr.shape[1] / 2, dr.shape[0] / 2), tilt, k); A[:, 2] += (x - BOX[0] - dr.shape[1] / 2, y - BOX[1] - dr.shape[0] / 2)
    pm = np.dstack([dr[..., :3] * dr[..., 3:], dr[..., 3:]]); s = cv2.warpAffine(cv2.GaussianBlur(pm, (0, 0), max(.1, 0.22 / k)), A, (W, H), flags=cv2.INTER_LINEAR); al = s[..., 3:]; over(d, s[..., :3] / np.maximum(al, 1e-4), al)
def poly(p, v=255):
    m = np.zeros((H * 2, W * 2), np.uint8); cv2.fillPoly(m, [np.int32([((x - BOX[0]) * 2, (y - BOX[1]) * 2) for x, y in p])], v, cv2.LINE_AA); return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
def line(p, q, th):
    m = np.zeros((H * 2, W * 2), np.uint8); f = lambda a: (int((a[0] - BOX[0]) * 2), int((a[1] - BOX[1]) * 2)); cv2.line(m, f(p), f(q), 255, th, cv2.LINE_AA); return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
CY, WH = np.float32([1., .93, .25]), np.float32([1, 1, .9]); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def beam(d, L, th, k, tm):
    c, s = np.cos(th), np.sin(th); bx = float(np.clip(830 + 212 * c + 150 * max(0, s), 606, 1052)); slope = 46 * s                     # 벽에 닿는 세로 줄(건물 둘레를 따라 옮겨 간다)
    top, bot = (bx, 208 + slope), (bx, 470 + slope); far = np.hypot(xx + BOX[0] - L[0], yy + BOX[1] - L[1]); far = far / max(60, abs(bx - L[0]) + 120)
    a = poly([L, top, bot]); over(d, CY, a * np.clip(.46 - .20 * far, .16, .46) * k)
    for e in (top, bot): over(d, CY, line(L, e, 4) * .85 * k)
    g = line(top, bot, 7); over(d, CY, np.clip(cv2.GaussianBlur(g, (0, 0), 7) * 3, 0, .7) * k); over(d, WH, g * .95 * k)
    v = .5 - .5 * np.cos(tm * 2 * np.pi / 1.5); q = (bx, top[1] + (bot[1] - top[1]) * v)     # 위아래로 훑는 줄
    over(d, WH, line(L, q, 5) * .8 * k); r = np.zeros((H, W), np.float32); cv2.circle(r, (int(q[0] - BOX[0]), int(q[1] - BOX[1])), 7, 1, -1, cv2.LINE_AA); over(d, WH, np.clip(r + cv2.GaussianBlur(r, (0, 0), 6) * 2, 0, 1) * k)
T1, T2, T3 = 2.0, 12.5, 13.6
def frame(i):
    tm = i / FPS; d = np.zeros((H, W, 4), np.float32); bob = 3 * np.sin(tm * 2.6)
    if tm < T1: u = ease(tm / T1); th = np.pi; X, Y = PAD[0] + (ST[0] - PAD[0]) * u, PAD[1] + (ST[1] - PAD[1]) * u; z = 1.; k = np.clip((tm - 1.5) / .5, 0, 1)
    else:
        u = min(1, (tm - T1) / (T2 - T1)); v = u / .62 * .5 if u < .62 else .5 + (u - .62) / .38 * .5; th = np.pi - 2 * np.pi * v; X, Y = OX + RX * np.cos(th), OY + RY * np.sin(th); z = .8 + .22 * np.sin(th); z = z if tm < T2 else .8; k = 1.
        z = z * min(1, (tm - T1) / .8) + 1. * (1 - min(1, (tm - T1) / .8))
    back = np.sin(th) < -.02 and tm > T1; w = 212 * z; tilt = -7 * np.sin(th) if tm > T1 else 0; Y += bob
    L = (X - w / 2 + w * LAMP[0], Y + w * .59 * (LAMP[1] - .5))
    if k > 0: beam(d, L, th, k, tm)
    drone(d, X, Y, w, tilt)
    if back: d[..., 3:] *= 1 - hide
    return Image.fromarray((np.dstack([d[..., 2::-1], d[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA')
import multiprocessing as mp; cv2.setNumThreads(1)
with mp.Pool() as po: fr = po.map(frame, range(int(T3 * FPS)), 4)
fr[0].save(M + 'firstin-s-orbit.webp', save_all=True, append_images=fr[1:], duration=round(1000 / FPS), loop=1, quality=62, method=2, minimize_size=False)
print(len(fr), 'BOX', BOX)
