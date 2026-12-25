# 38장: 스포트라이트 드론이 떠올라 건물을 360도 돌고 옥상 높이에 멈춰 조명을 비춘다. 돌 때는 삼각형 스캔 빛으로 벽을 훑어 촬영하는 움직이는 그림 (2026-12-25 사용자 요청)
# 뒤로 돌 때는 작아지고 건물에 가린다. 한 번 재생하고 마지막 자리에 떠 있다. 좌표 = 장(1920x1080), 저장 상자 = BOX
import cv2, numpy as np
from PIL import Image
M = 'taestep/media/'; BOX = (380, 0, 1290, 860); W, H = BOX[2] - BOX[0], BOX[3] - BOX[1]; FPS = 14
dr = cv2.imread(M + 'firstin-s-drone2.png', -1).astype(np.float32) / 255.; LAMP = (432 / 1100, 490 / 650)
t = cv2.imread(M + 'firstin-g-entry-top-n.png', -1)[..., 3]; mask = np.zeros((1080, 1920), np.uint8)       # 건물 가림(장 좌표로)
PX0, PSC = -205, .8; x, y, w, h = PX0 + 880 * PSC, 0, 840 * PSC, 560 * PSC; mask[0:int(h), int(x):int(x) + int(w)] = cv2.resize(t, (int(w), int(h)))
hide = mask[BOX[1]:BOX[3], BOX[0]:BOX[2], None].astype(np.float32) / 255.
OX, OY, RX, RY = 835, 262, 352, 104; PAD = (531, 800); ST = (OX, OY + RY)      # 앞(A방면) 하늘에서 시작해 A → B → C → D방면 순서로 돈다(모니터 영상 r3_view360.py 와 같은 시간)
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
T1, T2, T3, T4 = 1.8, 9.6, 11.2, 12.6; HV = (520, 58); ROOF = (806, 112, 168, 56); GND = (907, 680, 320, 122)
def cone(d, L, E, k):
    """스포트라이트: 드론 등에서 타원 자리로 퍼지는 빛기둥"""
    t = np.linspace(0, 2 * np.pi, 60); pts = np.float32([L] + [(E[0] + E[2] * np.cos(a), E[1] + E[3] * np.sin(a)) for a in t]); hl = cv2.convexHull(pts)[:, 0]
    a = cv2.GaussianBlur(poly(hl), (0, 0), 5); far = np.hypot(xx + BOX[0] - L[0], yy + BOX[1] - L[1]) / np.hypot(E[0] - L[0], E[1] - L[1]); WM = np.float32([.80, .95, 1.])
    over(d, WM, a * np.clip(.52 - .36 * far, .10, .52) * k); g = np.zeros((H, W), np.float32); cv2.ellipse(g, (int(E[0] - BOX[0]), int(E[1] - BOX[1])), (int(E[2]), int(E[3])), 0, 0, 360, 1, -1); over(d, WM, cv2.GaussianBlur(g, (0, 0), 14) * .10 * k)
    r = np.zeros((H, W), np.float32); cv2.circle(r, (int(L[0] - BOX[0]), int(L[1] - BOX[1])), 9, 1, -1, cv2.LINE_AA); over(d, np.float32([1, 1, 1]), np.clip(r + cv2.GaussianBlur(r, (0, 0), 9) * 3, 0, 1) * k)
def frame(i):
    tm = i / FPS; d = np.zeros((H, W, 4), np.float32); bob = 3 * np.sin(tm * 2.6)
    if tm < T1: u = ease(tm / T1); th = np.pi / 2; X, Y = PAD[0] + (ST[0] - PAD[0]) * u, PAD[1] + (ST[1] - PAD[1]) * u; z = 1.; k = np.clip((tm - 1.5) / .5, 0, 1)
    else:
        u = min(1, (tm - T1) / (T2 - T1)); v = u / .36 * .25 if u < .36 else (.25 + (u - .36) / .30 * .5 if u < .66 else .75 + (u - .66) / .34 * .25); th = np.pi / 2 + 2 * np.pi * v; X, Y = OX + RX * np.cos(th), OY + RY * np.sin(th); z = .8 + .22 * np.sin(th); k = 1.
        z = z * min(1, (tm - T1) / .8) + 1. * (1 - min(1, (tm - T1) / .8))
    if tm > T2: u = ease(min(1, (tm - T2) / (T3 - T2))); X, Y = ST[0] + (HV[0] - ST[0]) * u, ST[1] + (HV[1] - ST[1]) * u - 60 * np.sin(np.pi * u); z = 1.02 - .22 * u
    k *= 1 - np.clip((tm - T2 + .5) / .5, 0, 1); th2 = th
    if tm > T1: k *= np.clip(1 + np.sin(th) / .22, 0, 1)      # 건물 뒤로 넘어가면 촬영 빛을 거둔다(벽 옆에 조각이 남던 것)
    back = tm < T2 and np.sin(th) < -.02 and tm > T1; w = 212 * z; tilt = -7 * np.sin(th) if tm > T1 else 0; Y += bob
    L = (X - w / 2 + w * LAMP[0], Y + w * .59 * (LAMP[1] - .5))
    if k > 0: beam(d, L, th, k, tm)
    k2 = np.clip((tm - T3) / .7, 0, 1)
    if k2 > 0: cone(d, L, ROOF, k2)
    drone(d, X, Y, w, tilt)
    if back: d[..., 3:] *= 1 - hide
    return Image.fromarray((np.dstack([d[..., 2::-1], d[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA')
import multiprocessing as mp; cv2.setNumThreads(1)
with mp.Pool() as po: fr = po.map(frame, range(int(T4 * FPS)), 4)
fr[0].save(M + 'firstin-s-orbit3.webp', save_all=True, append_images=fr[1:], duration=round(1000 / FPS), loop=1, quality=62, method=2, minimize_size=False)
print(len(fr), 'BOX', BOX)

# 땅을 비추는 모습(낙하물 · 뒤 장면): 드론은 옥상 높이에 떠 있고 빛만 일렁인다
def hold(i):
    d = np.zeros((H, W, 4), np.float32); w = 170; X, Y = HV[0], HV[1] + 3 * np.sin(i / 20 * 2 * np.pi); L = (X - w / 2 + w * LAMP[0], Y + w * .59 * (LAMP[1] - .5)); cone(d, L, GND, 1 + .06 * np.sin(i / 20 * 2 * np.pi)); drone(d, X, Y, w, 0); return Image.fromarray((np.dstack([d[..., 2::-1], d[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA')
with mp.Pool() as po: fr = po.map(hold, range(20), 2)
fr[0].save(M + 'firstin-s-spot.webp', save_all=True, append_images=fr[1:], duration=110, loop=0, quality=66, method=2)
