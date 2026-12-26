# 39쪽 드론을 더 자연스럽게(2026-12-26 사용자 요청): 날개가 실제로 돌고, 가는 쪽으로 기울고, 건물을 바라보게 몸을 돌리고, 땅에 그림자가 진다. 초당 25장.
# → firstin-s-orbit6.webp(이륙 · 한 바퀴 · 옥상으로) · firstin-s-hover.webp(제자리 비행, 끊김 없이 되풀이) · firstin-s-cone-roof.webp · firstin-s-cone-gnd.webp(빛기둥) — 시간은 모니터 영상(r3_view360.py)과 같다
import cv2, numpy as np, sys, os
from PIL import Image
import multiprocessing as mp
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'orbit2.py'), encoding='utf-8').read().split('def frame(i):')[0]; exec(src)      # 빛 · 가림 · 자리 값은 그대로 쓴다
FPS = 25; TE = 13.3; PAD = (623, 756)      # 이착륙장을 옮긴 자리(r18_lz.py) — 바닥에서는 멀고 작게, 떠오르며 커진다
# 드론은 3D 모형(town/drone3d.py)을 자세마다 뽑아 쓴다. 쓰는 법: r9_drone.py pose <자세.json>  →  drone3d.py 로 뽑기  →  r9_drone.py make <뽑은 폴더> <출력 폴더>
import json
EL = np.radians(27); PU = 400 / 2.35; SPAN = 325; HY = -2 * np.pi - .55      # 제자리에서는 건물 쪽(오른쪽 앞)을 본다
# 2) 길: 떠오름 → 한 바퀴 → 옥상 옆. 이음매가 꺾이지 않게 시간 축으로 부드럽게 고른다
DT = .01; ts = np.arange(0, TE + 1, DT); P = []
for t in ts:
    if t < T1: u = np.clip((t - .35) / (T1 - .35), 0, 1); th = np.pi / 2; X = PAD[0] + (ST[0] - PAD[0]) * ease(u ** 1.5); Y = PAD[1] + (ST[1] - PAD[1]) * ease(u); z = .6 + .4 * ease(u)
    else:
        u = min(1, (t - T1) / (T2 - T1)); v = u / .36 * .25 if u < .36 else (.25 + (u - .36) / .30 * .5 if u < .66 else .75 + (u - .66) / .34 * .25); th = np.pi / 2 + 2 * np.pi * v; X, Y = OX + RX * np.cos(th), OY + RY * np.sin(th); z = .8 + .22 * np.sin(th)
    if t > T2: u = ease(min(1, (t - T2) / (T3 - T2))); X, Y = ST[0] + (HV[0] - ST[0]) * u, ST[1] + (HV[1] - ST[1]) * u - 60 * np.sin(np.pi * u); z = 1.02 - .22 * u
    P.append((X, Y, z, th))
P = np.array(P); gs = lambda a, s: cv2.GaussianBlur(np.pad(a, 400, 'edge').astype(np.float64).reshape(1, -1), (0, 0), s / DT, borderType=cv2.BORDER_REPLICATE)[0, 400:-400]
X, Y, Z = gs(P[:, 0], .16), gs(P[:, 1], .16), gs(P[:, 2], .2); TH = P[:, 3]; hold0 = ts < .35; Y[hold0] = np.minimum(Y[hold0], PAD[1]) * 0 + PAD[1]; X[hold0] = PAD[0]
u2 = ease(np.clip((ts - T2) / (T3 - T2), 0, 1)); YAW = gs(np.where(ts < T1, np.pi / 2, np.pi - TH) * (1 - u2) + HY * u2, .22)
GX = X; GY = gs(np.where(ts < T1, -RX, -RX * np.sin(TH)), .2); LEANX, LEANY = [np.clip(gs(np.gradient(v, DT), .25) * .0008, -.3, .3) for v in (GX, GY)]
def rot(lx, ly, yaw, v):
    an = min(.4, np.hypot(lx, ly)); c, s_ = np.cos(yaw), np.sin(yaw); v = np.array([c * v[0] - s_ * v[1], s_ * v[0] + c * v[1], v[2]])
    if an < 1e-4: return v
    k = np.array([-ly, lx, 0]) / np.hypot(lx, ly); return v * np.cos(an) + np.cross(k, v) * np.sin(an) + k * (k @ v) * (1 - np.cos(an))
def lamp(x, y, w, lx, ly, yaw): q = rot(lx, ly, yaw, (.32, 0, -.26)); k = w / SPAN * PU; return (x + q[0] * k, y - (q[2] * np.cos(EL) + q[1] * np.sin(EL)) * k)
def put3(d, n, x, y, w):
    s = cv2.imread(os.path.join(SRC, '%04d.png' % n), -1).astype(np.float32) / 255; so = np.clip((s[..., 3] - .72) / .2, 0, 1); s[..., 3] = np.where(s[..., 3] > .72, s[..., 3] + (1 - s[..., 3]) * so, s[..., 3]); s[..., :3] = np.where(so[..., None] > .5, np.clip(s[..., :3] ** 1.18, 0, 1), s[..., :3]); e = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(so, cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((5, 5))), (0, 0), .8)[..., None] * .8; o = s[..., 3:] + e * (1 - s[..., 3:]); s = np.dstack([(s[..., :3] * s[..., 3:] + np.float32([.12, .08, .08]) * e * (1 - s[..., 3:])) / np.maximum(o, 1e-4), o]); s[..., :3] *= s[..., 3:]; k = w / SPAN; A = np.float32([[k, 0, x - BOX[0] - 200 * k], [0, k, y - BOX[1] - 150 * k]]); s = cv2.warpAffine(cv2.GaussianBlur(s, (0, 0), max(.1, .3 / k)), A, (W, H), flags=cv2.INTER_LINEAR); al = s[..., 3:]; over(d, s[..., :3] / np.maximum(al, 1e-4), al)
NF = int(TE * FPS); NH = 60
def spin_at(i): t = i / FPS; return 1.24 * i if t > .6 else 1.24 * i * (t / .6)
def frame(i):
    tm = i / FPS; n = int(tm / DT); d = np.zeros((H, W, 4), np.float32); x, y, z, th = X[n], Y[n], Z[n], TH[n]; air = np.clip((tm - .5) / 1.2, 0, 1); y += air * (2.4 * np.sin(tm * 2.62) + 1.1 * np.sin(tm * 5.1 + 1)); x += air * 1.6 * np.sin(tm * 1.9)
    back = np.sin(th) < -.02 and T1 < tm < T2; w = 212 * z
    if np.sin(th) > .1 or tm < T1:      # 땅 그림자: 낮을수록 진하고 작다
        hgt = np.clip((PAD[1] - y) / 430, 0, 1); f = (1 if tm < T1 else np.clip((np.sin(th) - .1) / .4, 0, 1)) * (1 - np.clip((tm - T2) / .5, 0, 1)); g = np.zeros((H, W), np.float32); gy = PAD[1] + 26 + 18 * ease(np.clip((tm - .35) / (T1 - .35), 0, 1)) - 74 * np.clip((x - PAD[0]) / 300, 0, 1); cv2.ellipse(g, (int(x - BOX[0]), int(min(gy, 846))), (int(w * (.36 + .06 * hgt)), int(w * .10)), 0, 0, 360, 1, -1, cv2.LINE_AA); over(d, np.float32([.10, .05, .05]), cv2.GaussianBlur(g, (0, 0), 4 + 7 * hgt) * (.42 - .26 * hgt) * f)
    k = np.clip((tm - 1.5) / .5, 0, 1) * (1 - np.clip((tm - T2 + .5) / .5, 0, 1)); k *= np.clip(1 + np.sin(th) / .22, 0, 1) if tm > T1 else 1
    L = lamp(x, y, w, LEANX[n], LEANY[n], YAW[n])
    if k > 0: beam(d, L, th, k, tm)
    put3(d, i, x, y, w)
    if back: d[..., 3:] *= 1 - hide
    d[..., 3] *= 1 - np.clip((tm - TE + .35) / .3, 0, 1)
    return Image.fromarray((np.dstack([d[..., 2::-1], d[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA')
HB = (400, 0, 640, 150)      # 제자리 비행 조각의 상자(장 좌표)
def hover(i):
    a = i / NH * 2 * np.pi; d = np.zeros((H, W, 4), np.float32); put3(d, NF + i, HV[0] + 1.8 * np.sin(a), HV[1] + 2.6 * np.sin(a) + np.sin(2 * a), 170)
    c = d[:HB[3], HB[0] - BOX[0]:HB[2] - BOX[0]]; return Image.fromarray((np.dstack([c[..., 2::-1], c[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA')
def light(E, name):
    d = np.zeros((H, W, 4), np.float32); cone(d, lamp(HV[0], HV[1], 170, 0, 0, HY), E, 1); Image.fromarray((np.dstack([d[..., 2::-1], d[..., 3]]).clip(0, 1) * 255).astype(np.uint8), 'RGBA').save(OUT + name, quality=80, method=4)
if sys.argv[1] == 'pose':
    P = [dict(yaw=float(YAW[int(i / FPS / DT)]), lean=[float(LEANX[int(i / FPS / DT)]), float(LEANY[int(i / FPS / DT)])], spin=float(spin_at(i))) for i in range(NF)]
    P += [dict(yaw=HY + .03 * float(np.sin(i / NH * 2 * np.pi)), lean=[.02 * float(np.sin(i / NH * 2 * np.pi + 1)), .015 * float(np.cos(i / NH * 2 * np.pi))], spin=i * np.pi * 24 / NH) for i in range(NH)]; json.dump(P, open(sys.argv[2], 'w')); print(len(P)); sys.exit()
SRC, OUT = sys.argv[2], sys.argv[3]
if __name__ == '__main__':
    cv2.setNumThreads(1); light(ROOF, 'firstin-s-cone-roof.webp'); light(GND, 'firstin-s-cone-gnd.webp')
    with mp.Pool(4) as po: hv = po.map(hover, range(NH), 4); fr = po.map(frame, range(NF), 6)
    hv[0].save(OUT + 'firstin-s-hover.webp', save_all=True, append_images=hv[1:], duration=40, loop=0, quality=78, method=2)
    fr[0].save(OUT + 'firstin-s-orbit6.webp', save_all=True, append_images=fr[1:], duration=40, loop=1, quality=58, method=1, minimize_size=False)
    print(len(fr))
