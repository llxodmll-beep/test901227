# 3차 보완: 급수 호스(물이 흐르는 빛) · 굵은 물줄기 · 외장재 낙하 · 복식사다리   python3 tools/firstin-deck/cut/r3_fx.py [이름 …]
import cv2, numpy as np, sys, os
from PIL import Image
M = 'taestep/media/firstin-s-'; ONLY = sys.argv[1:]; im = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')
def save(fr, n, ms, q=84, loop=0): fr[0].save(M + n + '.webp', save_all=True, append_images=fr[1:], duration=ms, loop=loop, quality=q, method=4); print(n, len(fr), fr[0].size, os.path.getsize(M + n + '.webp') // 1024, 'KB')
def over(d, col, al): al = al[..., None]; A = al + d[..., 3:] * (1 - al); d[..., :3] = np.where(A > .001, (np.float32(col) * al + d[..., :3] * d[..., 3:] * (1 - al)) / np.maximum(A, .001), 0); d[..., 3:] = A; return d
def spline(p, n=220):
    p = np.float32([p[0]] + list(p) + [p[-1]]); o = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n // (len(p) - 3), endpoint=False): a, b, c, d = p[i - 1:i + 3]; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(p[-2]); return np.float32(o)
def hose(name, pts, w=13, frames=16, S=3):
    """예전 그림 좌표의 길 pts 를 따라 놓인 소방호스. 상자 = 둘레 30px"""
    c = spline(pts); x0, y0 = c.min(0) - 30; x1, y1 = c.max(0) + 30; W, H = int(x1 - x0), int(y1 - y0); q = ((c - (x0, y0)) * S); seg = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; fr = []
    def line(off, th, sel=None):
        L = np.zeros((H * S, W * S), np.uint8); r = np.int32((q + np.float32(off) * S) * 8); [cv2.line(L, tuple(r[i]), tuple(r[i + 1]), 255, max(1, int(th * S)), cv2.LINE_AA, 3) for i in range(len(r) - 1) if sel is None or sel[i]]; return cv2.resize(L, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    base = np.zeros((H, W, 4), np.float32); over(base, (20, 18, 34), cv2.GaussianBlur(line((-3, 7), w), (0, 0), 3) * .55)
    for off, th, col in (((0, 0), w + 2.5, (96, 80, 72)), ((0, 0), w, (206, 186, 160)), ((-.8, -1.6), w * .62, (238, 224, 202)), ((-1, -3), w * .22, (255, 250, 238))): over(base, col, line(off, th))
    for e in (0, -1):                                                              # 결합구
        L = np.zeros((H * S, W * S), np.uint8); a = q[0] if e == 0 else q[-1]; cv2.circle(L, tuple(np.int32(a)), int(w * .72 * S), 255, -1, cv2.LINE_AA); over(base, (150, 156, 168), cv2.resize(L, (W, H), interpolation=cv2.INTER_AREA) / 255.); cv2.circle(L, tuple(np.int32(a)), int(w * .72 * S), 0, -1); cv2.circle(L, tuple(np.int32(a)), int(w * .4 * S), 255, -1, cv2.LINE_AA); over(base, (226, 230, 238), cv2.resize(L, (W, H), interpolation=cv2.INTER_AREA) / 255.)
    for f in range(frames):                                                        # 물이 흐르는 하늘빛 마디
        d = base.copy(); u = ((seg / 74 - f / frames) % 1)[:-1]; g = line((0, -.5), w * .5, u < .34); over(d, (120, 214, 255), cv2.GaussianBlur(g, (0, 0), 1.6) * .95); over(d, (236, 252, 255), cv2.GaussianBlur(line((0, -1), w * .2, (u > .1) & (u < .28)), (0, 0), .8)); fr.append(im(d * np.float32([1, 1, 1, 255])))
    save(fr, name, 55); print('  상자', [round(float(v), 1) for v in (x0, y0, W, H)])
if not ONLY or 'hose' in ONLY:
    hose('hose1', [(2250, 497), (2236, 560), (2262, 630), (2200, 684), (2120, 664), (2098, 634)]); hose('hose2', [(1932, 700), (1938, 748), (1968, 792), (1938, 846), (1880, 852), (1838, 812)])
if not ONLY or 'water' in ONLY:                                                     # 굵은 물줄기: 오른쪽 관창 → 왼쪽 불
    N, w, h = 24, 480, 330; rng = np.random.default_rng(7); fr = []; x0, y0, x1 = 470, 150, 128
    P = [(rng.random(), rng.normal() * .52, rng.random() * .6 + .4, rng.integers(1, 4)) for _ in range(1150)]; V = [(rng.random(), rng.normal() * 40, rng.random() * 22 + 14) for _ in range(64)]; arc = lambda t: (x0 + (x1 - x0) * t, y0 - 104 * t * (1 - t) + 14 * t)
    for f in range(N):
        A = np.zeros((h * 2, w * 2), np.float32); T = f / N
        for t in np.linspace(0, 1, 110): x, y = arc(t); cv2.circle(A, (int(x * 2), int(y * 2)), int(9 + 34 * t ** 1.15), .62 + .30 * (1 - t), -1, cv2.LINE_AA)
        A = cv2.GaussianBlur(A, (0, 0), 5); B = np.zeros_like(A)
        for p, s, l, z in P: t = (p + T * z) % 1; t2 = min(1.05, t + .05 * l); r = lambda q: 5 + 36 * q ** 1.25; xa, ya = arc(t); xb, yb = arc(t2); cv2.line(B, (int(xa * 2), int((ya + s * r(t)) * 2)), (int(xb * 2), int((yb + s * r(t2)) * 2)), .6 + .4 * l, 2 if t < .4 else 3, cv2.LINE_AA)
        B = cv2.GaussianBlur(B, (0, 0), 1.0); C = np.zeros_like(A)
        for p, s, r in V: t = (p + T) % 1; L = np.zeros_like(A); cv2.circle(L, (int((x1 - 4 + s * .8 - 26 * t) * 2), int((y0 + 24 - 130 * t + s * .3) * 2)), int(r * (1 + t) * 1.3), 1, -1); C += L * np.sin(np.pi * t) * .5
        C = .80 * (1 - np.exp(-.7 * cv2.GaussianBlur(C, (0, 0), 11))); al = np.clip(np.maximum(A * .95 + B * .8, C), 0, 1); mx = np.clip(B * 1.1 + C * .9, 0, 1)[..., None]; col = np.float32([150, 206, 244]) * (1 - mx) + 255 * mx
        yy, xx = np.mgrid[0:h * 2, 0:w * 2]; al = al * np.clip(np.minimum(xx / 70., np.minimum(yy, h * 2 - yy) / 50.), 0, 1)
        fr.append(im(cv2.resize(np.dstack([col, al * 255]), (w, h), interpolation=cv2.INTER_AREA)))
    save(fr, 'waterb', 42, 80)
if not ONLY or 'debris' in ONLY:                                                    # 외장재 · 유리가 떨어져 부서지고 먼지가 인다(한 번 재생, 잔해는 남는다). 상자 420x560 = 예전 그림 px
    W, H, N, S = 420, 560, 54, 2; rng = np.random.default_rng(21); GY = 452; fr = []; K = []
    for i in range(46):
        big = i < 11; glass = i % 3 == 2; sz = rng.uniform(15, 27) if big else rng.uniform(4, 10); n = 4 if big and not glass else rng.integers(3, 6); an = np.sort(rng.uniform(0, 2 * np.pi, n)) if glass else np.linspace(0, 2 * np.pi, n, endpoint=False) + rng.uniform(-.25, .25, n)
        K.append(dict(p=np.c_[np.cos(an), np.sin(an) * (.62 if not glass else 1)] * sz, x=rng.uniform(150, 262), y=rng.uniform(24, 96), vx=rng.uniform(-46, 34), t0=(rng.uniform(0, .2) if i % 2 else rng.uniform(.35, .75)), rot=rng.uniform(-7, 7), g=glass, gy=GY + rng.uniform(-34, 62), sz=sz, c=rng.uniform(.82, 1.08), hit=None))
    dust = [(rng.uniform(-105, 105), rng.uniform(16, 38), rng.uniform(0, .5), rng.uniform(.6, 1.3)) for _ in range(46)]
    for f in range(N):
        t = f / 20.; d = np.zeros((H * S, W * S, 4), np.float32)
        def poly(pts, col, a, bl=0):                                                # 조각 둘레만 계산한다
            q = np.float32(pts) * S; x0, y0 = np.maximum(np.int32(q.min(0)) - 4 - bl * 3, 0); x1, y1 = np.int32(q.max(0)) + 5 + bl * 3; x1, y1 = min(x1, W * S), min(y1, H * S)
            if x1 <= x0 or y1 <= y0: return
            L = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(L, [np.int32((q - (x0, y0)) * 8)], 255, cv2.LINE_AA, 3); L = L.astype(np.float32) / 255 * a; over(d[y0:y1, x0:x1], col, cv2.GaussianBlur(L, (0, 0), bl) if bl else L)
        for k in sorted(K, key=lambda k: k['gy']):
            u = t - k['t0']
            if u < 0: continue
            y = k['y'] + .5 * 1150 * u * u; x = k['x'] + k['vx'] * u; r = k['rot'] * u; tf = np.sqrt(2 * (k['gy'] - k['y']) / 1150)
            if u > tf:                                                              # 바닥에서 한 번 튀고 눕는다
                v = u - tf; b = .30 if k['sz'] > 12 else .5; tb = .30 * (1 + b); r = k['rot'] * (tf + min(v, tb) * .6); x = k['x'] + k['vx'] * tf + k['vx'] * min(v, tb) * 1.6; y = k['gy'] - (120 * b * max(0, 1 - ((v / tb) * 2 - 1) ** 2) if v < tb else 0); vy = 0
            else: vy = 1150 * u
            c_, s_ = np.cos(r), np.sin(r); q = k['p'] @ np.float32([[c_, s_], [-s_, c_]]); q[:, 1] *= .62 if u > tf else 1; q = q + (x, y)
            if u > tf: poly(q + (-2, 4), (16, 14, 28), .5, 3)
            if vy > 250:
                for z in (1, 2, 3): poly(q - (k['vx'] * .012 * z, vy * .012 * z), (196, 214, 226) if k['g'] else (150, 134, 128), .16)
            if k['g']: poly(q, (178, 222, 238), .80); poly(q * .55 + q.mean(0) * .45 + (-1, -1), (246, 254, 255), .75)
            else: e = np.float32([1, 3.4]) * min(1, k['sz'] / 12); poly(q + e, np.float32([92, 78, 76]) * k['c'], 1); poly(q, np.float32([206, 184, 172]) * k['c'], 1); poly(q * .7 + q.mean(0) * .3 - (1, 1), np.float32([222, 202, 190]) * k['c'], .8)
        DA = []
        for x, r, t0, sp in dust:
            u = t - .72 - t0
            if u <= 0 or u > 1.7: continue
            a = np.sin(np.pi * min(1, u / 1.7) ** .6) * .34; cv2.circle(DL, (int(200 + x * (.4 + sp * u)), int(GY + 18 - 40 * u * sp)), int(r * (.7 + u)), 1, -1) if 0 else DA.append((200 + x * (.4 + sp * u), GY + 18 - 40 * u * sp, r * (.7 + u), a))
        if DA:
            D = np.ones((H, W), np.float32)
            for x, y, r, a in DA: L = np.zeros((H, W), np.float32); cv2.circle(L, (int(x), int(y)), int(r), 1, -1); D *= 1 - a * L
            over(d, (178, 164, 164), cv2.GaussianBlur(1 - D, (0, 0), 7).repeat(S, 0).repeat(S, 1))
        p = np.dstack([d[..., :3] * d[..., 3:], d[..., 3]]); p = cv2.resize(p, (W, H), interpolation=cv2.INTER_AREA); a = p[..., 3:]; xx = np.arange(W)[None, :, None]; a_ = np.clip(np.minimum(xx, W - 1 - xx) / 60., 0, 1); p = p * a_; a = p[..., 3:]; fr.append(im(np.dstack([np.where(a > .003, p[..., :3] / np.maximum(a, .003), 0), a * 255])))
    save(fr, 'debris', 50, 84, 1)
if not ONLY or 'ladder' in ONLY:                                                    # 복식사다리(두 단을 겹쳐 편 것): 아래 = 인도, 위 = 3층 창턱. 상자 110x350
    S = 4; W, H = 110, 350; d = np.zeros((H * S, W * S, 4), np.float32); B0, B1 = (22, 338), (62, 344); T0, T1 = (58, 8), (92, 12)
    L_ = lambda a, b, w, col, al=1: over(d, col, (lambda q: (cv2.line(q, tuple(np.int32(np.float32(a) * S)), tuple(np.int32(np.float32(b) * S)), 255, max(1, int(w * S)), cv2.LINE_AA), q)[1])(np.zeros((H * S, W * S), np.uint8)).astype(np.float32) / 255 * al)
    lp = lambda a, b, t: np.float32(a) + (np.float32(b) - np.float32(a)) * t
    sh = d.copy()
    for a, b in ((B0, T0), (B1, T1)): L_(np.float32(a) + (9, 2), np.float32(b) + (12, 6), 5, (18, 16, 30), .42)
    d[..., 3] = cv2.GaussianBlur(d[..., 3], (0, 0), 7)
    for a, b, t0, t1, w in ((B0, T0, 0, .60, 5.4), (B1, T1, 0, .60, 5.4), (B0, T0, .42, 1, 4.2), (B1, T1, .42, 1, 4.2)):
        ins = np.float32([3.6, 0]) * (1 if a is B0 else -1) if t0 else np.float32([0, 0]); p, q = lp(a, b, t0) + ins, lp(a, b, t1) + ins; L_(p, q, w + 1.6, (58, 60, 74)); L_(p, q, w, (188, 192, 204)); L_(p - (1, 0), q - (1, 0), w * .35, (244, 246, 252))
    for i in range(1, 22):
        t = i / 22.; p, q = lp(B0, T0, t), lp(B1, T1, t); L_(p + (0, 1.6), q + (0, 1.6), 3.4, (60, 62, 76)); L_(p, q, 2.8, (206, 210, 220)); L_(p - (0, .8), q - (0, .8), .9, (250, 251, 255))
    for a in (B0, B1): L_(np.float32(a) - (4, 0), np.float32(a) + (4, 1), 6, (34, 34, 40))
    a = d[..., 3:]; p = cv2.resize(np.dstack([d[..., :3] * a, a]), (W * 2, H * 2), interpolation=cv2.INTER_AREA); a = p[..., 3:]; im(np.dstack([np.where(a > .003, p[..., :3] / np.maximum(a, .003), 0), a * 255])).save(M + 'ladder.png'); print('사다리', W, H)
