# 소방차 운전실에서 본 출동 영상(2026-12-25 사용자 요청): 그림 한 장을 길(바닥) · 양옆(벽) · 하늘(먼 곳) · 빌라(정면)로 나눠 원근에 맞게 앞으로 달린다
#   python3 tools/firstin-deck/cut/r3_pov.py [test 그림이름] → firstin-v-povgo.mp4(계속 도는 주행 — 곧은 길 → 굽은 길 · 연기) · firstin-v-povarr.mp4(불난 빌라 앞 도착 · 정지)
import cv2, numpy as np, sys, subprocess, multiprocessing as mp
M = 'taestep/media/firstin-'; W, H, FPS = 1920, 1080, 30; SC = 1920 / 955.
rd = lambda n: cv2.resize(cv2.imread(M + 'g-' + n + '.jpg'), (W, H), interpolation=cv2.INTER_LANCZOS4)
IM = {n: rd(n) for n in ('pov1', 'pov2', 'pov3')}; IM['pov1m'] = IM['pov1'][:, ::-1].copy()      # 뒤집은 길 = 다른 골목처럼
VP = {'pov1': (477 * SC, 290 * SC), 'pov1m': (W - 477 * SC, 290 * SC), 'pov2': (477 * SC, 290 * SC), 'pov3': (479 * SC, 296 * SC)}
WX = 760 * SC; ZB = 8.4; BR = (386 * SC, 78 * SC, 602 * SC, 322 * SC)      # 벽까지 거리 · 빌라 거리와 네모
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
# 주차된 차: 벽에 붙여 늘이면 옆으로 넓적해지므로 따로 오려 정면 판으로 놓는다 — (네모 x0 y0 x1 y1, 바퀴가 닿는 y)
CARS = {'pov1': [(268, 284, 354, 349, 345), (366, 286, 407, 320, 318), (551, 286, 604, 330, 327)], 'pov2': [(268, 284, 353, 349, 345), (546, 286, 604, 330, 327)], 'pov3': [(257, 288, 344, 353, 350), (348, 294, 392, 332, 329), (580, 295, 626, 334, 331), (641, 300, 728, 367, 363)]}
CLONE = {'pov1': (2.2, 3.7, 1.85), 'pov2': (2.2, 1.85), 'pov3': (2.0, 3.15, 2.6, 1.66)}
CAR, BG, SKY, SKM = {}, {}, {}, {}
for n in ('pov1', 'pov2', 'pov3'):
    a = IM[n]; b = a.astype(np.float32); L = []
    for (x0, y0, x1, y1, yb), sc in zip(CARS[n], CLONE[n]):
        X0, Y0, X1, Y1 = [int(v * SC) for v in (x0 - 6, y0 - 5, x1 + 6, y1 + 5)]; c = a[Y0:Y1, X0:X1]; g = np.full(c.shape[:2], 0, np.uint8); cv2.grabCut(c, g, (8, 7, X1 - X0 - 16, Y1 - Y0 - 14), np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT)
        q = ((g == 1) | (g == 3)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((13, 13))); k, lab, st, _ = cv2.connectedComponentsWithStats(q); q = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8); cs, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q[:] = 0; cv2.drawContours(q, [cv2.convexHull(max(cs, key=cv2.contourArea))], -1, 1, -1)
        L.append((X0, Y0, np.dstack([c.astype(np.float32), cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.0)]), (H - VP[n][1]) / (yb * SC - VP[n][1])))
        hole = np.zeros((H, W), np.float32); hole[Y0 - 4:Y1 + 6, X0 - 4:X1 + 4] = 1; hole = cv2.GaussianBlur(cv2.erode(hole, np.ones((5, 5))), (0, 0), 2.5)[..., None]
        mx, my = VP[n][0] + (gx - VP[n][0]) * sc, (293 * SC + np.abs(VP[n][1] + (gy - VP[n][1]) * sc - 293 * SC)).astype(np.float32); src = cv2.remap(cv2.GaussianBlur(a, (0, 0), sc * .3), mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); b = b * (1 - hole) + src * hole
    CAR[n] = sorted(L, key=lambda t: -t[3])
    # 하늘: 멀어서 움직이지 않는다. 전깃줄 · 집은 앞쪽
    h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 112) & (h[..., 0] < 168) & (h[..., 1] > 95) & (h[..., 2] > 60)).astype(np.uint8); m[int(285 * SC):] = 0
    if n == 'pov2': m[int(70 * SC):int(190 * SC), int(372 * SC):int(522 * SC)] = 1; m[int(190 * SC):int(226 * SC), int(372 * SC):int(420 * SC)] = 1      # 연기 자리만(옆집 지붕까지 덮으면 지붕 조각이 하늘에 뜬다)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); f = a.copy(); fill = np.float32([np.median(a[y][m[y] > 0], 0) if m[y].sum() > 60 else (np.nan,) * 3 for y in range(H)]); ok = np.nonzero(~np.isnan(fill[:, 0]))[0]; fill = np.stack([np.interp(np.arange(H), ok, fill[ok, j]) for j in range(3)], 1); fill = cv2.GaussianBlur(fill.reshape(H, 1, 3), (1, 61), 0).reshape(H, 3)
    a_ = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((17, 17))), (0, 0), 3) if n != 'pov2' else cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((9, 9)))      # 끊긴 전깃줄을 하늘에서 지운다
    k = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((31, 31))) if n != 'pov2' else m, np.ones((13, 13))).astype(np.float32), (0, 0), 5); w = np.clip(k * 1.0, 0, 1)[..., None]; smooth = cv2.GaussianBlur(a_.astype(np.float32) * w, (0, 0), 14) / np.maximum(cv2.GaussianBlur(w[..., 0], (0, 0), 14), 1e-3)[..., None]; near = np.clip(cv2.GaussianBlur(w[..., 0], (0, 0), 14) * 3, 0, 1)[..., None]
    if n != 'pov3':      # 가로등 · 전봇대 · 전깃줄이 선 왼쪽 하늘은 색만 남긴다(불빛이 하늘에 떠 있지 않게)
        q = (np.clip((np.interp(gy, [0, 320, 345, 385, 400], [748, 748, 782, 782, 757]) - gx) / 14, 0, 1) if n == 'pov2' else np.clip((1000 - gx) / 160, 0, 1))[..., None].astype(np.float32); w = w * (1 - q); smooth = smooth * (1 - q) + fill[:, None] * q
    base = fill[:, None] * (1 - near) + smooth * near; SKY[n] = (a_ * w + base * (1 - w)).astype(np.float32)
    if n == 'pov3':      # 빌라와 옆으로 흐르는 연기를 뺀 배경
        for x0, y0, x1, y1 in (BR, (598 * SC, 40 * SC, 668 * SC, 165 * SC)): X0, Y0, X1, Y1 = int(x0) - 6, int(y0) - 34 * 2, int(x1) + 8, int(min(y1, 318 * SC)); b[Y0:Y1, X0:X1] = fill[Y0:Y1, None]; m[Y0:Y1, X0:X1] = 1; SKY[n][Y0:Y1, X0:X1] = fill[Y0:Y1, None]
        q = 100; L0, R0 = int(BR[0]) - 6, int(BR[2]) + 8; E = int(326 * SC)
        Q = int(185 * SC)      # 지붕보다 위(전봇대 끝)는 비추지 않는다
        for A in (b, m): A[Q:E, R0 - q:R0] = A[Q:E, R0:R0 + q][:, ::-1]; A[Q:E, L0:L0 + q] = A[Q:E, L0 - q:L0][:, ::-1]
    BG[n] = b.astype(np.float32); SKM[n] = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)
for D_ in (BG, SKY, SKM): D_['pov1m'] = D_['pov1'][:, ::-1].copy()
CAR['pov1m'] = [(W - X0 - c.shape[1], Y0, c[:, ::-1].copy(), z) for X0, Y0, c, z in CAR['pov1']]
def frames(p):
    from PIL import Image
    im = Image.open(p); o = []; [(im.seek(i), o.append(cv2.cvtColor(np.array(im.convert('RGBA')), cv2.COLOR_RGBA2BGRA).astype(np.float32))) for i in range(im.n_frames)]; return o
FL = frames(M + 's-flamev.webp')
def over(o, c, x, y, s):
    """조각 c(BGRA, 알파 0~1)를 왼쪽 위 x · y, 배율 s 로 얹는다"""
    if x > W or y > HV or x + c.shape[1] * s < 0: return o
    p = np.dstack([c[..., :3] * c[..., 3:], c[..., 3]]); L = cv2.warpAffine(p, np.float32([[s, 0, x], [0, s, y]]), (W, HV), flags=cv2.INTER_CUBIC).clip(0, None); al = L[..., 3:].clip(0, 1); return o * (1 - al) + L[..., :3]
LEN = 3.4; HV = 800; GX, GY = gx, gy; gx, gy = gx[:HV], gy[:HV]
R = lambda a, u, v, f=cv2.INTER_CUBIC: cv2.remap(a, u.astype(np.float32), v.astype(np.float32), f, borderMode=cv2.BORDER_REPLICATE)
def layer(n, d, ox, oy, fr, sky):
    vx, vy = VP[n]; x = gx - vx - ox; y = gy - vy - oy; HG = H - vy; zg = np.where(y > 1, HG / np.maximum(y, 1), 1e4); zw = WX / np.maximum(np.abs(x), .5); z = np.minimum(np.minimum(zg, zw), 60); k = z / np.maximum(z + d, .8); u, v = vx + x * k, vy + y * k
    o = R(BG[n], u, v); m = np.maximum(R(SKM[n], u, v, cv2.INTER_LINEAR), np.clip(-v / 3, 0, 1))[..., None]; o = o * (1 - m) + sky * m
    if n == 'pov3':
        kb = (ZB - d) / ZB; bx, by = vx + x * kb, vy + y * kb; a = R(IM[n].astype(np.float32), bx, by) if kb < 1.2 else R(cv2.GaussianBlur(IM[n], (0, 0), kb * .35).astype(np.float32), bx, by); e = 1.5 * max(1, kb); box = lambda x0, x1, y0, y1: np.clip((bx - x0 * SC) / e, 0, 1) * np.clip((x1 * SC - bx) / e, 0, 1) * np.clip((by - y0 * SC) / e, 0, 1) * np.clip((y1 * SC - by) / e, 0, 1)
        ib = np.maximum(box(386, 602, 105, 322), np.maximum(box(490, 546, 80, 107), box(444, 480, 95, 107)))
        sm = np.clip((bx - 596 * SC) / 8, 0, 1) * np.clip((668 * SC - bx) / 40, 0, 1) * np.clip((by - 44 * SC) / 30, 0, 1) * np.clip((165 * SC - by) / 30, 0, 1); sm = cv2.GaussianBlur((sm * np.clip((110 - a[..., 0]) / 60, 0, 1)).astype(np.float32), (0, 0), 2) * (bx > 602 * SC); w = np.maximum(ib, sm)[..., None]; o = o * (1 - w) + a * w
        f = FL[fr // 2 % len(FL)]; f = np.dstack([f[..., :3], f[..., 3] / 255]); s = 62 * SC / f.shape[1] / kb; o = over(o, f, vx + ox + (412 * SC - vx) / kb, vy + oy + (216 * SC - vy) / kb - f.shape[0] * s * .93, s)
    return o, z, zg < zw
def world(sc, d, px=0., py=0., yaw=0., fr=0, sky=None):
    """sc = 차례로 이어진 길 이름들(한 칸 LEN). 앞 칸은 멀리 작게 보이다가 다가온다. sky = (이름, 이름, 섞는 정도)"""
    ox, oy = px + yaw, py; a, b, t = sky; S_ = lambda n: R(SKY[n], gx - ox * .5, gy - oy); s0 = S_(a) if t <= 0 or a == b else S_(b) if t >= 1 else S_(a) * (1 - t) + S_(b) * t
    i = min(int(max(d, 0) / LEN), len(sc) - 1); o, z, _ = layer(sc[i], d - i * LEN, ox, oy, fr, s0); cars = []
    for j in range(i, min(i + 3, len(sc))):
        dj = d - j * LEN
        if j > i:
            o2, _, g_ = layer(sc[j], dj, ox, oy, fr, s0); seam = np.where(g_, 1.03, 1.63) - dj; w = np.clip((z - seam) / (np.where(g_, .22, .012) * np.maximum(seam, 1)), 0, 1)[..., None]; o = o * (1 - w) + o2 * w
        for X0, Y0, c, zc in CAR[sc[j]]:
            if zc - dj > .55 and (j == len(sc) - 1 or zc < LEN + 1.62): cars.append((zc - dj, zc, X0, Y0, c, VP[sc[j]]))
    for zz, zc, X0, Y0, c, (vx, vy) in sorted(cars, key=lambda t: -t[0]): q = zc / zz; o = over(o, c, vx + ox + (X0 - vx) * q, vy + oy + (Y0 - vy) * q, q)
    return o
def blurw(sc, d, v, dyaw=0., yaw=0., **k):
    """v = 한 프레임에 가는 거리: 빠를수록 가까운 곳이 흐려진다"""
    q = 6 if abs(dyaw) > 6 else 4 if v > .012 else 1; return sum(world(sc, d + v * .6 * i / q, yaw=yaw + dyaw * .8 * i / q, **k) for i in range(q)) / q
CAB = cv2.resize(cv2.imread(M + 'o-cab.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)
g = (CAB.min(2) > 225).astype(np.uint8); k_, lab, st, _ = cv2.connectedComponentsWithStats(g); g = np.isin(lab, [i for i in range(1, k_) if st[i, 4] > 250 and st[i, 1] < 790]).astype(np.uint8); g = cv2.dilate(g, np.ones((5, 5))); GL = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 1.1)[..., None]
# 속도계 · 회전계: 그림 속 바늘을 지우고 새로 그려 움직인다
GA = [(281, 923), (509, 923)]; r_ = CAB[..., 2].astype(int) - CAB[..., 1]; nd = np.zeros((H, W), np.uint8)
for cx, cy in GA: cv2.circle(nd, (cx, cy), 82, 1, -1)
nd = cv2.dilate(((r_ > 38) & (nd > 0)).astype(np.uint8), np.ones((7, 7))); CAB = cv2.inpaint(CAB, nd, 5, cv2.INPAINT_TELEA).astype(np.float32)
def cab(o, sp, rp, fr, st=1.):
    """sp · rp = 바늘(0~1)"""
    c = CAB.copy(); t = fr / FPS; o = np.vstack([o, np.zeros((H - HV, W, 3), o.dtype)])
    for (cx, cy), v in zip(GA, (sp, rp)):
        a = np.radians(215 - 250 * v); cv2.line(c, (int((cx - 12 * np.cos(a)) * 8), int((cy + 12 * np.sin(a)) * 8)), (int((cx + 66 * np.cos(a)) * 8), int((cy - 66 * np.sin(a)) * 8)), (48, 62, 226), 5, cv2.LINE_AA, 3); cv2.circle(c, (cx, cy), 10, (38, 36, 36), -1, cv2.LINE_AA)
    # 경광등이 길 · 담벼락에 번갈아 비친다
    L = max(0, np.sin(t * 2 * np.pi * 1.5)) ** 2; Rr = max(0, -np.sin(t * 2 * np.pi * 1.5)) ** 2; low = np.clip((GY - 480) / 500, 0, 1); q = (np.clip((1050 - GX) / 1050, 0, 1) * L + np.clip((GX - 870) / 1050, 0, 1) * Rr) * (.35 + low) * st; o = o + np.dstack([q * 6, q * 10, q * 62])
    return (o * GL + c * (1 - GL)).clip(0, 255).astype(np.uint8)
bob = lambda fr, k=1.: (k * (1.6 * np.sin(fr * .31) + 1.0 * np.sin(fr * .83)), k * (2.4 * np.sin(fr * .47) + 1.5 * np.sin(fr * 1.13)))
ease = lambda u: u * u * (3 - 2 * u)
V = 1.28 / FPS
# 주행(계속 돌기): 골목 네 칸 → 굽은 길(연기) → 굽은 길을 따라 고개를 돌리며 다시 골목으로
ROAD = ['pov1', 'pov1m', 'pov1', 'pov1m', 'pov2']; NGO, NT = 408, 14
def go(fr):
    f_ = fr % NGO; ph = 2 * np.pi * f_ / NGO; b = dict(px=1.7 * np.sin(ph * 9) + np.sin(ph * 25), py=2.4 * np.sin(ph * 14) + 1.4 * np.sin(ph * 33)); D = lambda f: V * f; T = lambda f: np.clip((D(f) - 1.6 * LEN) / 2.0, 0, 1)
    Y = lambda f: 0 if f < NGO - 46 else 620 * ((f - NGO + 46) / 46.) ** 2.2
    o = blurw(ROAD, D(f_), V, yaw=Y(f_), dyaw=Y(f_ + 1) - Y(f_), sky=('pov1', 'pov2', T(f_)), **b)
    if f_ >= NGO - NT:       # 고개가 빠르게 도는 동안 새 골목으로
        t = f_ - NGO; Y2 = lambda f: -520 * (-f / 26.) ** 2 if f < 0 else 0; w = ease((t + NT + 1) / (NT + 1)); o = o * (1 - w) + blurw(ROAD, 0, V, yaw=Y2(t), dyaw=Y2(t + 1) - Y2(t), sky=('pov1', 'pov1', 0), **b) * w
    sp = .47 + .02 * np.sin(ph * 3) - .07 * np.exp(-((f_ - NGO + 24) / 30.) ** 2); return cab(o, sp, .42 + .05 * np.sin(ph * 6), f_)
# 도착: 멀리 보이던 불난 빌라가 다가오고 속도를 줄여 그 앞에 멈춘다
END = 2 * LEN + 1.75; TB = 96; T0 = int((END - V * TB / 2) / V); NA = T0 + TB + 36
def arr(fr):
    u = min(1, max(0, (fr - T0) / TB)); d = V * min(fr, T0) + V * TB * (u - u * u / 2); b = bob(fr, 1 - u); o = blurw(['pov1', 'pov1m', 'pov3'], d, V * (1 - u), px=b[0], py=b[1], fr=fr, sky=('pov1', 'pov1', 0))
    return cab(o, .47 * (1 - u) ** .9, .16 + .26 * (1 - u), fr)
def job(a): return globals()[a[0]](a[1])
if __name__ == '__main__':
    cv2.setNumThreads(1)
    if 'test' in sys.argv:
        with mp.Pool() as po: o = po.map(job, [('go', 0), ('go', 45), ('go', 135), ('go', 240), ('go', 345), ('go', 300), ('go', 380), ('arr', 150), ('arr', 180), ('arr', 205), ('arr', 230), ('arr', NA - 1)])
        o = [cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA) for x in o]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(o[i:i + 3]) for i in range(0, len(o), 3)]), [1, 90]); raise SystemExit
    for nm, fn, N in [v for v in (('povgo', 'go', NGO), ('povarr', 'arr', NA)) if len(sys.argv) < 2 or v[0] in sys.argv]:
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-maxrate', '2600k', '-bufsize', '5200k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', M + 'v-%s-b.mp4' % nm], stdin=subprocess.PIPE)
        with mp.Pool() as po:
            for i, f in enumerate(po.imap(job, [(fn, i) for i in range(N)], 2)):
                p.stdin.write(f.tobytes())
                if fn == 'go' and i == 0: cv2.imwrite(M + 'v-%s-b.jpg' % nm, f, [1, 88])
        p.stdin.close(); p.wait(); print(nm, N / FPS, '초')
