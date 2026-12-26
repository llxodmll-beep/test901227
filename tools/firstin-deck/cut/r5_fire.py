# 5차 보완(2026-12-26 사용자 요청 "화염이 창문 아래선에 딱 맞게 · 그을음 실감 나게"): 창턱에서 바로 타오르는 불 + 창 둘레 · 위쪽 벽의 그을음
#   python3 tools/firstin-deck/cut/r5_fire.py soot|win|front [확인 그림]  → firstin-g-<이름>-c2.jpg · firstin-s-winfire2.webp · firstin-s-winfire2f.webp(표지)
import cv2, numpy as np, sys, os, glob
from PIL import Image
M = 'taestep/media/firstin-'; G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); NB, NW = (0, -5, 2660, 1360), (290, -205, 3130, 1765); FILL = (.683, -79, 87); MODE = sys.argv[1]
QN = np.float32([(1189.5, 414.5), (1297.5, 403), (1297.5, 471.8), (1189.5, 482.8)]); QF = np.float32([(1193.6, 288), (1303.4, 291.4), (1303.4, 378.4), (1193.6, 375.6)])      # 창 안쪽 네 귀: 현장 그림(예전 좌표) · 표지
def T0(n, w):
    if '-nw' in n: k = w / NW[2]; return k, -NW[0] * k, -NW[1] * k
    if '-n-' in n: return 1., 0., 5.
    if '-w-f' in n: k = w / 1920; return FILL[0] * k, FILL[1] * k, FILL[2] * k
    return 1., 0., 0.
def fbm(sh, seed, sx, sy, o=4):
    r = np.random.default_rng(seed); out = np.zeros(sh, np.float32); s = 0
    for j in range(o): a = r.random((max(2, int(sh[0] / sy * 2 ** j)) + 2, max(2, int(sh[1] / sx * 2 ** j)) + 2)).astype(np.float32); out += cv2.resize(a, (sh[1], sh[0]), interpolation=cv2.INTER_CUBIC) * .5 ** j; s += .5 ** j
    return out / s
def soot(front=False):
    """창 둘레 그을음의 짙기(0~1) — 창 좌표의 4배 크기 판. 위로 갈수록 넓어지고 옅어지며 연기 쪽(오른쪽)으로 눕는다"""
    q = QF if front else QN; Z = 4; bx, by = q[0][0] - 75, q[0][1] - 135; W, H = int(300 * Z), int(290 * Z); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = xx / Z + bx, yy / Z + by
    sl = (q[1][1] - q[0][1]) / (q[1][0] - q[0][0]); sb = (q[2][1] - q[3][1]) / (q[2][0] - q[3][0]); top = q[0][1] + (X - q[0][0]) * sl; bot = q[3][1] + (X - q[3][0]) * sb; l, r = q[0][0], q[1][0]
    n1, n2, n3 = fbm((H, W), 3, 130, 170), fbm((H, W), 5, 34, 150), fbm((H, W), 9, 26, 26); up = top - Y; u = np.clip(up / 105, 0, 1.3); ed = 9 + (n1 - .5) * 34
    st = lambda v: np.clip(v, 0, 1) ** 2 * (3 - 2 * np.clip(v, 0, 1)); lean = 26 * u
    fan = st((X - (l - 6 - 10 * u + lean * .35) + ed * .6) / (16 + 26 * u)) * st(((r + 9 + 24 * u + lean) - X + ed * .6) / (16 + 30 * u)); d = np.where(up > -4, fan * np.exp(-np.clip(up, 0, 999) / 46) * (.62 + .75 * n2), 0) * 1.02      # 위쪽 벽: 부채꼴
    out = np.maximum(np.maximum(l - X, X - r), 0); hh = np.clip((bot - Y) / (bot - top), 0, 1); sd = np.where((Y > top - 6) & (Y < bot + 6), np.exp(-out / (6 + 12 * hh * (.5 + n1))) * (.30 + .52 * hh) * (.6 + .8 * n3), 0); d = np.maximum(d, sd * (out > 0) + 0)      # 양옆: 위로 갈수록 짙게
    dn = Y - bot; dr = np.where((dn > 0) & (X > l - 9) & (X < r + 9), np.exp(-dn / (5 + 15 * np.clip(n2 * 2 - .75, 0, 1))) * .5 * (.35 + n2), 0); d = np.maximum(d, dr)                    # 창턱 아래: 흘러내린 자국
    fr = (np.maximum(np.maximum(l - X, X - r), np.maximum(top - Y, Y - bot))); d = np.maximum(d, np.where((fr > 0) & (fr < 13), .34 + .36 * hh + .16 * (n3 - .5), 0) * np.clip((13 - fr) / 4, 0, 1))      # 틀: 그을린 테
    d *= np.clip(np.minimum(np.minimum(xx, W - xx), np.minimum(yy, H - yy)) / 40, 0, 1); d = np.where(fr <= 0, 0, d); return G(np.clip(d, 0, .93), 1.6), (bx, by, Z)
def bake():
    tn = []
    for p in sorted(glob.glob(M + 'g-*-c.jpg')):
        n = os.path.basename(p)[10:-6]
        if n.startswith('cutz2'): continue
        f = n == 'front-d'; im = cv2.imread(p); o = im.astype(np.float32); H, W = o.shape[:2]; k, tx, ty = (1., 0., 0.) if f else T0(n, W); d, (bx, by, Z) = soot(f)
        A = np.float32([[k / Z, 0, bx * k + tx], [0, k / Z, by * k + ty]]); d = G(d, max(.1, .45 * Z / k)); m = cv2.warpAffine(d, A, (W, H), flags=cv2.INTER_LINEAR)
        # 4층 창가 구조대상자 자리는 옅게(사람 · 창이 묻히지 않게)
        v = np.float32([(1180, 85), (1322, 88), (1322, 218), (1180, 214)] if f else [(1180, 268), (1306, 252), (1306, 352), (1180, 366)]) * k + (tx, ty); g = np.zeros((H, W), np.float32); cv2.fillPoly(g, [np.int32(v)], 1.); m = (m * (1 - .85 * G(g, 2.5 * k)))[..., None]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); q = (QF if f else QN) * k + (tx, ty); c = q.mean(0); gl = np.exp(-(((xx - c[0]) / (95 * k)) ** 2 + ((yy - q[2][1]) / (26 * k)) ** 2))[..., None] * (yy > q[3][1] - 40 * k)[..., None]
        r = o * (1 - m) + (o * .10 + np.float32([15, 14, 18])) * m; live = 0. if n.startswith('rescue') else 1.; r = r + live * gl * np.float32([4, 26, 62]) * .55 * (1 - .4 * m)
        # 창 안: 안쪽 위는 검은 연기, 아래는 불빛 — 창턱 선까지 꽉 채운다
        e = 1.2 * k; g = np.zeros((H, W), np.uint8); cv2.fillPoly(g, [np.int32((q + np.float32([(-e, -e), (e, -e), (e, e), (-e, e)])) * 16)], 255, cv2.LINE_AA, 4); g = (g.astype(np.float32) / 255)[..., None]
        bt = q[3][1] + (xx - q[3][0]) * (q[2][1] - q[3][1]) / (q[2][0] - q[3][0]); hh = np.clip(1 - (bt - yy) / (q[3][1] - q[0][1]), 0, 1)[..., None]; r = r * (1 - g) + (np.float32([13, 12, 17]) + hh ** 2.6 * np.float32([14, 62, 168]) * live) * g
        cv2.imwrite(M + 'g-%s-c2.jpg' % n, r.clip(0, 255).astype(np.uint8), [1, 93]); x0, y0, x1, y1 = [int(t) for t in (max(0, c[0] - 150 * k), max(0, c[1] - 170 * k), c[0] + 150 * k, c[1] + 90 * k)]; tn.append(cv2.resize(r[y0:y1, x0:x1].clip(0, 255).astype(np.uint8), (480, 416), interpolation=cv2.INTER_AREA)); print(n)
    while len(tn) % 4: tn.append(np.zeros((416, 480, 3), np.uint8))
    if len(sys.argv) > 2: cv2.imwrite(sys.argv[2], np.vstack([np.hstack(tn[i:i + 4]) for i in range(0, len(tn), 4)]), [1, 88])
def fire(front):
    im = Image.open(M + 's-flamev.webp'); FL = []
    for i in range(im.n_frames): im.seek(i); a = np.asarray(im.convert('RGBA')).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; FL.append(a)
    N = len(FL); Z = 3; q = QF if front else QN; bx, by, bw, bh = (1160, 214, 180, 172) if front else (1160, 322, 170, 172); W, H = bw * Z, bh * Z; q = (q - (bx, by)) * Z; sl = (q[2][1] - q[3][1]) / (q[2][0] - q[3][0]); st = (q[1][1] - q[0][1]) / (q[1][0] - q[0][0])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); sill = q[3][1] + (xx - q[3][0]) * sl; lint = q[0][1] + (xx - q[0][0]) * st; over = lambda b, a: a + b * (1 - a[..., 3:] / 255); L, R = q[0][0], q[1][0]
    side = np.clip((xx - L + 1) / 3, 0, 1) * np.clip((R + 1 - xx) / 3, 0, 1); inn = side * np.clip((sill + 1 - yy) / 2, 0, 1); up = np.clip((lint - yy) / (26 * Z), 0, 1); sp = 10 * Z * up; outs = np.clip((xx - L + sp * .2) / 24, 0, 1) * np.clip((R + sp * 1.4 - xx) / 24, 0, 1); MK = np.where(yy > lint, inn, outs)[..., None]
    g = 1.32 if front else 1.; CP = [(1.08, 1.22 * g, -28, 0, 0), (1.0, 1.48 * g, 92, 20, 0), (1.12, 1.12 * g, 20, 41, 1), (.62, .62, -30, 11, 0), (.6, .55, 60, 33, 1), (.62, .6, 130, 52, 0), (.6, .66, 205, 7, 1), (.55, .5, 15, 46, 1), (.55, .52, 175, 26, 0)]      # 뒤 큰 불 셋 + 창턱을 따라 이어지는 작은 불 여섯
    fr = []
    for i in range(N):
        out = np.zeros((H, W, 4), np.float32); fk = .85 + .1 * np.sin(2 * np.pi * i * 5 / N) + .05 * np.sin(2 * np.pi * i * 11 / N); wv = 6 * np.sin(xx / 21 + 2 * np.pi * i * 3 / N) + 5 * np.sin(xx / 9.5 - 2 * np.pi * i * 4 / N); v = np.clip(1 - (sill - yy + wv) / (24 * Z), 0, 1) * inn
        out = over(out, np.dstack([255 * v ** 1.1, 138 * v ** 1.5, 34 * v ** 2.2, 250 * v ** 1.0]) * fk)
        for sx, sy, x, t, fl in CP:
            s = -.30 if fl else .30; a = FL[(i + t) % N]; a = a[:, ::-1] if fl else a; X = q[3][0] + x; ks = sl + s * sy / sx; y = q[3][1] + x * sl - 238 * sy + (.30 * 245 * sy if fl else 0) + 14; out = over(out, cv2.warpAffine(a, np.float32([[sx, 0, X], [ks * sx, sy, y]]), (W, H), flags=cv2.INTER_LINEAR))
        b = np.clip(1 - np.abs(sill - yy - 3) / 9, 0, 1) * inn * fk; out = over(out, np.dstack([255 * b, 196 * b, 92 * b, 235 * b]))      # 창턱에 닿은 밝은 불뿌리
        out = out * MK; al = out[..., 3:]; fr.append(Image.fromarray(np.dstack([np.where(al > 1, out[..., :3] * 255 / np.maximum(al, 1), 0), al]).clip(0, 255).astype(np.uint8), 'RGBA'))
    o = M + ('s-winfire2f.webp' if front else 's-winfire2.webp'); fr[0].save(o, save_all=True, append_images=fr[1:], duration=83, loop=0, quality=80, method=4); print(o, os.path.getsize(o) // 1024)
    if len(sys.argv) > 2:
        c = cv2.imread(M + ('g-front-d-c2.jpg' if front else 'g-cmd-n-i-c2.jpg')); o5 = 0 if front else 5; c = Image.fromarray(cv2.resize(c[by + o5:by + o5 + bh, bx:bx + bw], (W, H), interpolation=3)[..., ::-1]); S = Image.new('RGB', (W * 3, H)); [(lambda d: (d.paste(fr[i * 19], (0, 0), fr[i * 19]), S.paste(d, (i * W, 0))))(c.copy()) for i in range(3)]; S.save(sys.argv[2], quality=90)
{'soot': bake, 'win': lambda: fire(False), 'front': lambda: fire(True)}[MODE]()
