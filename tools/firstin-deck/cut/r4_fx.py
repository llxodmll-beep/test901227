# 4차 보완(2026-12-26 사용자 요청 "모락모락 연기가 두껍게 길게 · 불꽃을 창문에 딱 맞춰"): AI 영상에서 떠 온 불 · 연기(r3_fire.py)를 겹쳐 새로 만든다
#   python3 tools/firstin-deck/cut/r4_fx.py [확인 그림] → firstin-s-plume.webp(긴 연기 기둥) · firstin-s-winfire.webp(창 모양 불) · firstin-s-roomfire.webp(단면 그림 방 안의 불)
import cv2, numpy as np, sys
from PIL import Image
M = 'taestep/media/firstin-'
def frames(n): im = Image.open(M + n); o = []; [(im.seek(i), o.append(np.asarray(im.convert('RGBA')).astype(np.float32))) for i in range(im.n_frames)]; o = np.stack(o); o[..., :3] *= o[..., 3:] / 255; return o   # 알파 곱한 값
SM, FL = frames('s-smokev.webp'), frames('s-flamev.webp'); N = len(SM); print(SM.shape, FL.shape)
def over(b, a): return a + b * (1 - a[..., 3:] / 255)
def warp(a, sx, sy, x, y, W, H, shear=0, flip=False):
    if flip: a = a[:, ::-1]
    return cv2.warpAffine(a, np.float32([[sx, 0, x], [shear * sx, sy, y]]), (W, H), flags=cv2.INTER_LINEAR)
def fade(H, y0, y1): v = (np.arange(H, dtype=np.float32) - y0) / (y1 - y0); v = v.clip(0, 1); return (v * v * (3 - 2 * v))[:, None, None]
def save(L, out, q, dur=83):
    r = []
    for a in L: al = a[..., 3:]; r.append(Image.fromarray(np.dstack([np.where(al > 1, a[..., :3] * 255 / np.maximum(al, 1), 0), al]).clip(0, 255).astype(np.uint8), 'RGBA'))
    r[0].save(M + out, save_all=True, append_images=r[1:], duration=dur, loop=0, quality=q, method=4); import os; print(out, r[0].size, len(r), os.path.getsize(M + out) // 1024, 'KB'); return r
# ── 긴 연기: 창(왼쪽 아래)에서 나와 위로 갈수록 굵어지며 오른쪽으로 눕는다. 같은 영상을 시간 차를 두고 크게 이어 붙임 ──
W, H = 600, 940; LAY = [(.78, .80, 18, 565, 0, False), (.98, .98, 62, 330, 23, False), (1.12, 1.12, 104, 70, 41, False), (1.22, 1.25, 130, -170, 11, False)]     # (가로배, 세로배, x, y, 시간차, 뒤집기) 아래 → 위
def plume(i):
    out = np.zeros((H, W, 4), np.float32)
    for j, (sx, sy, x, y, t, fl) in reversed(list(enumerate(LAY))):
        a = warp(SM[(i + t) % N], sx, sy, x, y, W, H, flip=fl); h = 470 * sy; k = 1.
        if j: k = 1 - fade(H, y + h * .60, y + h * .97)                                  # 위 덩어리의 밑동은 아래 덩어리 속으로 스며든다
        a = a * k; a2 = a.copy(); a2 = np.roll(warp(SM[(i + t + 30) % N], sx * 1.04, sy, x - 26, y + 14, W, H) * k, 0, 0); b = over(a2, a); out = over(out, b)
    top = fade(H, 0, 170); g = np.float32([.86, .86, .90, 1]); return out * top * g
PL = [plume(i) for i in range(0, N)]; pr = save(PL[::2], 's-plume.webp', 66, 166 // 2 + 42)
# ── 창 모양 불: 예전 좌표 x 1160~1330 · y 330~492 를 3배로. 창 = 1191.2,414.1 · 1297.4,403.3 · 1297.4,468.6 · 1191.2,480.1 ──
Z = 3; bx, by, bw, bh = 1160, 322, 170, 172; Wf, Hf = bw * Z, bh * Z; q = np.float32([(1191.2, 414.1), (1297.4, 403.3), (1297.4, 468.6), (1191.2, 480.1)]); q = (q - (bx, by)) * Z; sl = (q[2][1] - q[3][1]) / (q[2][0] - q[3][0])
yy, xx = np.mgrid[0:Hf, 0:Wf].astype(np.float32); sill = q[3][1] + (xx - q[3][0]) * sl; lint = q[0][1] + (xx - q[0][0]) * sl
side = np.clip((xx - q[0][0]) / 5, 0, 1) * np.clip((q[1][0] - xx) / 5, 0, 1); inwin = side * np.clip((sill - 2 - yy) / 4, 0, 1)
up = np.clip((lint - yy) / (26 * Z), 0, 1); spread = 10 * Z * up; outs = np.clip((xx - q[0][0] - 14 * Z * (1 - up) * 0 + spread * .2) / 24, 0, 1) * np.clip((q[1][0] + spread * 1.4 - xx) / 24, 0, 1)    # 창 위로 넘실거리는 혀
MASK = np.where(yy > lint, inwin, outs)[..., None]
COP = [(1.08, 1.22, -28, 0, False), (1.0, 1.48, 92, 20, False), (1.12, 1.12, 20, 41, True)]                       # (가로배, 세로배, 창 왼쪽에서 x, 시간차, 뒤집기)
def winfire(i):
    out = np.zeros((Hf, Wf, 4), np.float32)
    fk = .85 + .1 * np.sin(2 * np.pi * i * 5 / N) + .05 * np.sin(2 * np.pi * i * 11 / N); v = np.clip(1 - (sill - yy) / (30 * Z), 0, 1) * inwin
    em = np.dstack([255 * v ** 1.3, 120 * v ** 1.8, 26 * v ** 2.4, 235 * v ** 1.2]) * fk; out = over(out, em)                    # 창턱 바로 위 잉걸불
    for sx, sy, x, t, fl in COP:
        s = (.30 if not fl else -.30); a = FL[(i + t) % N]; a = a[:, ::-1] if fl else a; base = 238 if not fl else 238 - 0; X = q[3][0] + x; ks = sl + s * 1.0 * (sy / sx)
        y = q[3][1] + (X - q[3][0]) * sl - (base * sy if not fl else (238 - .30 * 0) * sy) + (0 if not fl else .30 * 245 * sy) + 14; out = over(out, cv2.warpAffine(a, np.float32([[sx, 0, X], [ks * sx, sy, y]]), (Wf, Hf), flags=cv2.INTER_LINEAR))
    return out * MASK
WF = [winfire(i) for i in range(N)]; fr = save(WF, 's-winfire.webp', 80)
# ── 방 안의 불(단면 그림): 바닥에서 타오르는 넓은 불 ──
Wr, Hr = 560, 330
def roomfire(i):
    out = np.zeros((Hr, Wr, 4), np.float32)
    for sx, sy, x, t, fl in ((1.0, 1.05, 20, 0, False), (1.15, 1.25, 150, 17, False), (1.0, 1.0, 290, 38, False), (.95, .9, 60, 49, True), (1.0, .95, 235, 29, True)):
        s = -.30 if fl else .30; a = FL[(i + t) % N]; a = a[:, ::-1] if fl else a; sl_ = -.06; ks = sl_ * 1 + s * sy / sx; y = Hr - 16 + sl_ * (x - 0) - 238 * sy + (.30 * 245 * sy if fl else 0); out = over(out, cv2.warpAffine(a, np.float32([[sx, 0, x], [ks * sx, sy, y]]), (Wr, Hr), flags=cv2.INTER_LINEAR))
    Y, X = np.mgrid[0:Hr, 0:Wr].astype(np.float32); e = np.clip(X / 40, 0, 1) * np.clip((Wr - X) / 40, 0, 1) * np.clip((Hr - 6 - .06 * X - Y) / 10 + 0, 0, 1); return out * e[..., None]
RF = [roomfire(i) for i in range(N)]; rr = save(RF, 's-roomfire.webp', 80)
if len(sys.argv) > 1:
    S = Image.new('RGB', (1960, 1500), (150, 140, 150)); [S.paste(pr[i * 7], (i * 490 - 40, 0), pr[i * 7]) for i in range(4)]
    b = cv2.imread('taestep/media/firstin-g-cmd-n-i-c.jpg')[by + 5:by + 5 + bh, bx:bx + bw]; b = Image.fromarray(cv2.resize(b, (Wf, Hf), interpolation=cv2.INTER_CUBIC)[..., ::-1])
    for i in range(3): c = b.copy(); f = fr[i * 19]; c.paste(f, (0, 0), f); S.paste(c, (i * 520, 950))
    f = rr[5].resize((400, 236)); S.paste(f, (1560, 1000), f); S.save(sys.argv[1], quality=88)
