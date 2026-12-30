"""flashsim.py 의 계산을 문 개방 영상의 화면(1456×1080)에 앉힌다. draw(i) → (거실 그림 RGB, 복도로 나오는 불 · 연기 RGBA(곱한 값), 밝기)"""
import os, glob, numpy as np, cv2
from PIL import Image
F = np.float32; W, H = 1456, 1080; c_ = lambda a: np.clip(a, 0, 1); EM = 5.2; DIR = os.environ.get('FLASH', 'sim'); HERE = os.path.dirname(os.path.abspath(__file__)); D6 = os.environ.get('D6', HERE + '/door6/'); XP, D, HH = 2.4, 2.2, 2.5
yy, xx = np.mgrid[0:H, 0:W].astype(F)
def poly(P, b=1.2):
    m = np.zeros((H, W), np.uint8); [cv2.fillPoly(m, [np.int32(F(q) * 8)], 255, cv2.LINE_AA, 3) for q in P]; return cv2.GaussianBlur(m, (0, 0), b).astype(F) / 255
ROOM = np.asarray(Image.open(D6 + 'room.webp').convert('RGB')).astype(F)[..., ::-1] / 255
SOFA = poly([[(285, 625), (290, 606), (312, 602), (330, 552), (590, 552), (598, 590), (640, 590), (640, 722), (285, 722)], [(194, 598), (262, 598), (262, 724), (194, 724)]]); TBL = poly([[(300, 757), (318, 728), (530, 728), (532, 757), (532, 770), (528, 772), (528, 800), (517, 800), (517, 830), (503, 830), (503, 776), (319, 776), (319, 832), (306, 832), (306, 770), (300, 768)]]); CAB = poly([[(20, 706), (100, 640), (121, 622), (167, 622), (167, 730), (72, 830), (20, 806)], [(54, 516), (121, 486), (121, 632), (54, 680)]])
def fr(d): return [255 * (1 - d) + 277 * d, 26 * (1 - d) + 120 * d, 984 * (1 - d) + 690 * d, (862 * (1 - d) + 449 * d) / HH]      # 깊이 d(0 앞 ~ 1 뒤): 가로 px/m, x0, 바닥 y, 세로 px/m
def load(i): q = np.load('%s/f%04d.npz' % (DIR, i)); return q['Y'].astype(F) / 255, q['S'].astype(F) / 255 * 1.6
TH, GN, SK = .10, 1.25, .85
def _tile(sx, sy, seed):      # 이어 붙는 잡음(평균 0 · 퍼짐 1)
    r = np.random.default_rng(seed).standard_normal((512, 512)).astype(F); r = cv2.GaussianBlur(np.tile(r, (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[512:1024, 512:1024]; return r / r.std()
NA = [_tile(16, 24, 1), _tile(16, 24, 2), _tile(5, 9, 3), _tile(5, 9, 4), _tile(3.2, 13, 5), _tile(9, 34, 6)]
def _s(t, v, i, k=1.): return cv2.remap(t, ((xx * k + 37 * np.sin(i * .021)) % 512).astype(F), ((yy * k + v * i) % 512).astype(F), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def detail(i):      # 계산 칸보다 잔 불꽃 결: 위로 흐르는 잡음으로 가장자리를 흔들고(px), 세로 결로 밝기를 나눈다
    dx = 8 * _s(NA[0], 11, i) + 3.6 * _s(NA[2], 16, i); dy = 11 * _s(NA[1], 11, i) + 5 * _s(NA[3], 16, i); rid = .55 * (1 - 1.25 * abs(_s(NA[4], 17, i))) + .45 * (1 - 1.25 * abs(_s(NA[5], 13, i))); big = 1 - 1.15 * abs(_s(NA[5], 9, i, .45)); m = np.clip(.5 + .55 * _s(NA[0], 6, i, .22), 0, 1); rid = rid * (.25 + .75 * m) + big * (.75 - .45 * m); return (xx + dx * (.7 + .6 * m)).astype(F), (yy + dy * (.7 + .6 * m)).astype(F), rid[..., None]
def draw(YS, EM=EM, ST=1., i=0):      # ST 0 = 터지는 순간(가스 불) ~ 1 = 가구가 타는 불
    Y, S = YS; nz, ny, nx = Y.shape; h = HH / nz; zs = h * (np.arange(nz) + .5); xs = h * (np.arange(nx) + .5); LV = (xs < XP)[None, None]
    for q in (Y, S): q[..., 0] = q[..., 1]; q[-1] = q[-2]; q[0] = 0
    LV = (xs < XP)[None, None]; S = S * np.where(LV, .42 + (SK - .42) * ST, .6) * c_((zs - .15) / 1.1)[:, None, None]      # 거실 안은 불이 보이게 연기를 조금 걷는다
    q2 = S.copy()
    for a in range(nz - 2, -1, -1): u = np.roll(q2[a + 1], 1, 1); q2[a] += .93 * (.5 * u + .5 * np.roll(u, 1, 0))
    lt = np.exp(-4.5 * (q2 - S) * h) * .85 + .15; fire = np.clip(Y - .03, 0, 1); G = np.stack([cv2.GaussianBlur(fire[:, j], (0, 0), .14 / h) for j in range(ny)], 1)
    liv = [np.zeros((H, W, 3), F)]; hall = np.zeros((H, W, 4), F); vis = np.zeros((H, W), F); T_ = np.ones((H, W), F); ks = [(1.62, SOFA), (1.1, CAB), (1.04, TBL)]; em_all = np.zeros((H, W, 3), F)
    fl = []      # 뒤 → 앞
    for j in range(ny - 2, 0, -1):
        y = h * (j + .5); d = y / D; e = Y[:, j]; lv = (xs < XP)[None] * ST; k = np.clip((e - .08 - TH * lv) / (.62 - .10 * lv), 0, 1) ** (1.7 + .5 * lv) * (1 + GN * lv); hot = np.clip((e - .34) / .5, 0, 1); em = np.dstack([.02 + .07 * hot, .17 + .33 * hot, 1. + .12 * hot]) * (k * h * EM)[..., None]; a = 1 - np.exp(-(S[:, j] * 6.5 + e * 2.6) * h); gl = np.clip(G[:, j] * 2.2, 0, 1.2)
        sc = F((.014, .012, .013)) + lt[:, j][..., None] * F((.050, .046, .050)) + (gl * (1 - .55 * lv))[..., None] * F((.010, .075, .29)); g = np.dstack([sc * a[..., None] + em, a]).astype(F); fl.append((y, d, g))
    out = []; n = 3
    MX, MY, RD = detail(i); fine = lambda r: (lambda q: np.dstack([q[..., :3] * np.clip(1 + (.10 + .32 * ST) * RD * c_(q[..., 2:3] * 2.2), .3, 2), q[..., 3:]]))(np.maximum(cv2.remap(r, MX, MY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), 0)); veil = np.maximum(np.maximum(SOFA, CAB), TBL)[..., None] * .45 * ST
    for q in range(0, len(fl), n):
        g = np.zeros_like(fl[0][2]); y = np.mean([v[0] for v in fl[q:q + n]])
        for _, _, p in fl[q:q + n]: g = g * (1 - p[..., 3:]) + p
        kx, x0, y0, kz = fr(y / D); A = F([[h * kx, 0, x0 + .5 * h * kx], [0, -h * kz, y0 - .5 * h * kz]]); gL = g.copy(); m_ = int(np.flatnonzero(xs < XP - .12)[-1]); gL = gL[:, :m_ + 1]; gH = g.copy(); gH[:, xs < XP] = 0; w_ = lambda b, m=cv2.BORDER_CONSTANT: np.maximum(cv2.warpAffine(b, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=m), 0); out.append((y, fine(w_(gL, cv2.BORDER_REFLECT_101)) * c_((y0 - yy) / 26)[..., None] * (1 - veil))); r = fine(w_(gH)); hall = hall * (1 - np.minimum(r[..., 3:], 1)) + r
    tot = sum(o[1][..., :3] for o in out); lum = cv2.resize(cv2.GaussianBlur(cv2.resize(tot, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), 9), (W, H)); lum2 = cv2.resize(cv2.GaussianBlur(cv2.resize(tot, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), 28), (W, H)); L = .55 * lum + .9 * lum2
    char = (ROOM.mean(2, keepdims=True) * .6 + ROOM * .4) ** 2.1 * .85; soot = 1 - .55 * c_((620 - yy) / 380)[..., None]; base = char * (F([.03, .035, .05]) + 1.5 * (1 - np.exp(-L * .75))) * soot      # 불빛이 비추는 그을린 방(선형)
    obj = char * (F([.015, .017, .024]) + 2.3 * (1 - np.exp(-L * .7))); c = base
    for y, r in out:
        while ks and y < ks[0][0]: m = ks.pop(0)[1][..., None]; c = c * (1 - m) + obj * m
        c = c * (1 - np.minimum(r[..., 3:], 1)) + r[..., :3]
    ce = c_((285 - yy) / 175 + .10 * np.sin(xx / 61.) + .08 * np.sin(xx / 23. + 1.7))[..., None] * ST; c = c * (1 - .62 * ce) + F([.020, .018, .020]) * ce      # 천장 아래 연기층: 위로 갈수록 어둡다
    refl = np.zeros_like(c); f0 = cv2.GaussianBlur(tot, (0, 0), 14); refl[760:984] = f0[536:760][::-1] * F([.5, .6, .7]) * c_((yy[760:984] - 760) / 120)[..., None] * (1 - TBL[760:984, :, None]); c = c + cv2.GaussianBlur(refl, (0, 0), 12) * .035      # 마룻바닥에 비친 불빛
    return c, hall, float(L[300:900, 60:600].mean())
def over(f, h):      # 복도로 나온 불 · 연기를 얹는다(f 0~1)
    a = np.clip(np.maximum(h[..., 3:], np.clip(h[..., :3].max(2, keepdims=True) * 1.6, 0, 1)), 0, 1); return f * (1 - a) + tone(h[..., :3] / np.maximum(a, 1e-3)) * a
def tone(c): c = np.where(c > .6, .6 + .4 * (1 - np.exp(-(c - .6) / .4)), c); g = c.mean(2, keepdims=True); return c_(np.clip(g + (c - g) * 1.1, 0, None)) ** (1 / 2.2)
