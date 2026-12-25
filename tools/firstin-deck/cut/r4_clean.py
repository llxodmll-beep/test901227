# 4차 보완(2026-12-26 사용자 요청 "가만히 있는 불 · 배경에 있는 연기는 제거"): 현장 그림에 그려져 있던 불 · 연기를 지우고 타고 난 빈 창으로 바꾼다 → firstin-g-<이름>-c.jpg
#   python3 tools/firstin-deck/cut/r4_clean.py [확인 그림 경로]
import cv2, numpy as np, sys
M = 'taestep/media/firstin-g-'; rd = lambda n: cv2.imread(M + n + '.jpg'); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
NB, NW = (0, -5, 2660, 1360), (290, -205, 3130, 1765); FILL = (.683, -79, 87)
def T0(n, w, h):
    """예전 좌표(1920) → 그 그림 화소"""
    if '-nw' in n: b = NW; k = w / b[2]; return np.float64([[k, 0, -b[0] * k], [0, k, -b[1] * k], [0, 0, 1]])
    if '-n-' in n: return np.float64([[1, 0, 0], [0, 1, 5], [0, 0, 1]])
    if '-w-f' in n: k = w / 1920; return np.float64([[FILL[0] * k, 0, FILL[1] * k], [0, FILL[0] * k, FILL[2] * k], [0, 0, 1]])
    return np.eye(3)
def poly(shape, pts, blur): m = np.zeros(shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.round(pts))], 1.); return G(m, blur)
def ecc(ref, mov, W, mask):
    g = lambda a: G(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32), 1.0); hp = lambda a: a - G(a, 9)
    try: return cv2.findTransformECC(hp(g(ref)), hp(g(mov)), W.astype(np.float32), cv2.MOTION_AFFINE, (3, 80, 1e-6), mask, 5)
    except cv2.error as e: print('ecc', e.err); return 0, W.astype(np.float32)
C = lambda pts: [(x / 1.3929 + 960, y / 1.3932 + 20 - 5) for x, y in pts]       # 확대해 본 그림(960,20 · 1.393배) → 예전 좌표
# ── 1. 깨끗한 건물(기증 판): arrive2-n-h 에서 작은 불 · 연기만 지움 ──
D, A = rd('arrive2-n-h'), rd('after-n-i'); X0, Y0, X1, Y1 = 1090, 40, 1600, 600; d, a = D[Y0:Y1, X0:X1].astype(np.float32), A[Y0:Y1, X0:X1]
mk = np.full(d.shape[:2], 255, np.uint8); cv2.fillPoly(mk, [np.int32([(x - X0, y + 5 - Y0) for x, y in C([(300, 330), (620, 330), (620, 660), (300, 660)])])], 0)
cc, W = ecc(D[Y0:Y1, X0:X1], a, np.eye(2, 3), mk); a = cv2.warpAffine(a, W, (d.shape[1], d.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); print('after 맞춤', cc, W.round(3).tolist())
OFF = lambda pts: [(x - X0, y + 5 - Y0) for x, y in pts]
# after 그림의 옅은 김을 지운다: 벽은 오른쪽 벽 결로, 창 안은 어둡게
wsp = cv2.fillPoly(np.zeros(d.shape[:2], np.uint8), [np.int32(OFF(C([(395, 480), (520, 460), (520, 545), (480, 560), (380, 545)])))], 255)
sh = cv2.warpAffine(a, np.float32([[1, 0, -62], [0, 1, 6.2]]), (d.shape[1], d.shape[0]), borderMode=cv2.BORDER_REPLICATE); k = G(wsp.astype(np.float32) / 255, 7)[..., None]; a = a * (1 - k) + sh * k
def mv(a, pts, dx, dy, bl=1.2): m = poly(a.shape, OFF(C(pts)), bl)[..., None]; return a * (1 - m) + cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REPLICATE) * m
# 김을 지우며 함께 사라진 오른쪽 위 창틀을 왼쪽 · 아래 창틀로 다시 잇는다
for q0_, q1_ in ((392, 446), (440, 486)): a = mv(a, [(q0_, 530 - (q0_ - 392) * .09), (q1_, 530 - (q1_ - 392) * .09), (q1_, 556 - (q1_ - 392) * .09), (q0_, 556 - (q0_ - 392) * .09)], 34, -3.1)
a = mv(a, [(466, 536), (487, 534), (487, 580), (466, 582)], 0, -34)
lum = lambda im: im.mean(2); valid = np.ones(d.shape[:2], np.float32); cv2.fillPoly(valid, [np.int32(OFF(C([(290, 330), (640, 330), (640, 670), (290, 670)])))], 0); valid[(lum(d) < 95) | (lum(a) < 95)] = 0
yy, xx = np.mgrid[0:d.shape[0], 0:d.shape[1]].astype(np.float32); u, v = xx / 510 - .5, yy / 560 - .5; B = np.stack([np.ones_like(u), u, v, u * u, u * v, v * v, u ** 3, v ** 3, u * u * v, u * v * v], -1); sel = valid > 0
tone = np.stack([(B @ np.linalg.lstsq(B[sel], np.log((d[..., c][sel] + 1) / (a[..., c][sel] + 1)), rcond=None)[0]) for c in range(3)], -1); at = a * np.exp(np.clip(tone, -.6, .6))
P = poly(d.shape, OFF(C([(308, 532), (420, 505), (440, 483), (486, 478), (506, 430), (526, 396), (590, 396), (600, 480), (540, 590), (492, 668), (300, 668)])), 5)[..., None]; dd = d * (1 - P) + at * P
# 창 안: 타고 난 어둠 + 아래쪽 잉걸불 빛
Q = OFF(C([(322, 556), (470, 541), (470, 632), (322, 648)])); q = poly(d.shape, Q, 1.6)[..., None]; q0 = np.float32(Q); h = ((yy - (q0[3][1] + (xx - q0[3][0]) * (q0[2][1] - q0[3][1]) / (q0[2][0] - q0[3][0]))) / (q0[3][1] - q0[0][1]) + 1).clip(0, 1)
ins = np.float32([14, 13, 18]) + (h ** 2.2)[..., None] * np.float32([10, 44, 120]) ; dd = dd * (1 - q) + (ins * .9 + dd * .1) * q
_m = poly(d.shape, OFF(C([(470, 400), (530, 392), (530, 492), (440, 500), (440, 482), (470, 478)])), 2.2)[..., None]; dd = dd * (1 - _m) + cv2.warpAffine(dd.astype(np.float32), np.float32([[1, 0, -46], [0, 1, 4.0]]), (d.shape[1], d.shape[0]), borderMode=cv2.BORDER_REPLICATE) * _m      # 4층 창 옆에 남은 옅은 연기
D2 = D.copy(); D2[Y0:Y1, X0:X1] = dd.clip(0, 255); QW = C([(322, 556), (470, 541), (470, 632), (322, 648)]); print('창(예전 좌표)', np.round(QW, 1).tolist())
# ── 2. 나머지 그림에 옮겨 심기 ──
BIG = C([(296, 520), (372, 500), (408, 474), (480, 472), (482, 400), (490, 290), (540, 180), (664, 60), (672, -30), (925, -30), (915, 150), (840, 262), (775, 330), (735, 470), (640, 520), (560, 600), (500, 680), (296, 680)])
SMALL = C([(296, 530), (372, 505), (420, 490), (430, 440), (510, 392), (600, 392), (610, 480), (550, 590), (500, 680), (296, 680)])
OUT = ['cmd-n-i', 'arrive2-n-h', 'entry-n-i', 'street-n-h', 'handover2-n-i', 'rescue-n-i', 'cmd-w-f-i', 'entry-w-f-i', 'street-w-f-h', 'cmd0-nw-h', 'entry-nw-h', 'deploy-nw-h', 'deploy2-nw-h', 'assign-nw-h', 'request2-nw-h', 'entry-i', 'handover2-i']; tn = []
AN = A.copy(); a0 = a.copy(); a0 = a0 * (1 - q) + (np.float32([14, 13, 18]) + (h ** 3)[..., None] * np.float32([6, 18, 40])) * q; AN[Y0:Y1, X0:X1] = a0.clip(0, 255)
def main():
    for n in OUT:
        im = rd(n); H, Wd = im.shape[:2]; t = T0(n, Wd, H); S = AN if n[:6] == 'rescue' else D2; m0 = t @ np.linalg.inv(np.float64([[1, 0, 0], [0, 1, 5], [0, 0, 1]])); kx = m0[0, 0]
        x0, y0 = t[:2] @ np.float64([950, 20, 1]); x1, y1 = t[:2] @ np.float64([1660, 610, 1]); x0, y0, x1, y1 = [int(v) for v in (max(0, x0), max(0, y0), min(Wd, x1), min(H, y1))]; sub = im[y0:y1, x0:x1]
        tp = lambda pts: (np.float64([(x, y, 1) for x, y in pts]) @ t[:2].T) - (x0, y0); big = n[:6] not in ('arrive', 'street', 'rescue'); pts = tp(BIG if big else SMALL)
        src = G(S, .42 / kx) if kx < .95 else S; inv = np.linalg.inv(np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ m0)[:2]; mk = np.full(sub.shape[:2], 255, np.uint8); cv2.fillPoly(mk, [np.int32(pts)], 0); cv2.fillPoly(mk, [np.int32(tp(C([(300, 340), (480, 340), (480, 480), (300, 480)])))], 0)
        wp = lambda im_, W_: cv2.warpAffine(im_, W_, (sub.shape[1], sub.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE); cc, W = ecc(sub, wp(src, inv), np.eye(2, 3), mk) if n != 'arrive2-n-h' else (1, np.eye(2, 3)); W = (np.vstack([inv, [0, 0, 1]]) @ np.vstack([W, [0, 0, 1]]))[:2]; w = wp(src, W).astype(np.float32)
        # 둘레 밝기 맞춤
        s = sub.astype(np.float32); ok = (mk > 0).astype(np.float32) * (np.abs(s - w).max(2) < 40); num, den = G(np.dstack([s * ok[..., None], ok]), 26 * kx), G(np.dstack([w * ok[..., None], ok]), 26 * kx); gain = ((num[..., :3] + 1) / (den[..., :3] + 1)).clip(.8, 1.25)
        P = poly(sub.shape, pts, 5 * kx + .6)[..., None]; o = s * (1 - P) + (w * gain) * P; im = im.copy(); im[y0:y1, x0:x1] = o.clip(0, 255); cv2.imwrite(M + n + '-c.jpg', im, [1, 93]); print(n, round(cc, 3))
        c = im[y0:y1, x0:x1]; tn.append(cv2.resize(c, (480, 400), interpolation=cv2.INTER_AREA))
    while len(tn) % 4: tn.append(np.zeros((400, 480, 3), np.uint8))
    if len(sys.argv) > 1: cv2.imwrite(sys.argv[1], np.vstack([np.hstack(tn[i:i + 4]) for i in range(0, len(tn), 4)]), [1, 88])

def cutz():
    """단면 그림(cutz2-n-h): 3층 바닥의 불 · 4층을 뚫고 오르던 연기를 지운다. 같은 모양인 2층 방을 맞춰 옮겨 채운다"""
    im = rd('cutz2-n-h'); o = im.astype(np.float32); H, W_ = o.shape[:2]; yy, xx = np.mgrid[0:H, 0:W_].astype(np.float32); L = lambda a, b: a + (np.arange(W_, dtype=np.float32) - 780) * (b - a) / 532
    # 층마다 잰 선(x 780 → 1312): 천장선 · 걸레받이 아래 · 바닥 앞선 · 슬래브 아래
    F2, F3, F4 = [L(*v) for v in ((657, 621), (804, 758), (876, 827), (897, 846))], [L(*v) for v in ((430, 394), (581, 548), (638, 596), (657, 617))], [L(*v) for v in ((184, 154), (348, 322), (386, 357), (408, 380))]
    k = poly(o.shape, [(1000, 628), (1120, 622), (1120, 664), (1000, 672)], 4)[..., None]; s2 = o * (1 - k) + cv2.warpAffine(o, np.float32([[1, 0, -130], [0, 1, 9]]), (W_, H)) * k      # 2층 등은 옮기지 않게 지워 둔다
    def room(F):
        my = yy.copy()
        for a0, a1, b0, b1 in zip(F[:3], F[1:], F2[:3], F2[1:]): m = (yy >= a0) & (yy < a1); my = np.where(m, b0 + (yy - a0) / (a1 - a0) * (b1 - b0), my)
        my = np.where(yy < F[0], F2[0] + 3, my); a = cv2.remap(s2, xx, my.astype(np.float32), cv2.INTER_CUBIC); return a
    def tone(a, holes, box):                                                             # 둘레 밝기 맞춤
        x0, y0, x1, y1 = box; ok = np.zeros((H, W_), np.float32); ok[y0:y1, x0:x1] = 1
        for q in holes: cv2.fillPoly(ok, [np.int32(q)], 0)
        ok *= np.abs(a - o).max(2) < 50; num, den = G(np.dstack([o * ok[..., None], ok]), 60), G(np.dstack([a * ok[..., None], ok]), 60); return a * ((num[..., :3] + .5) / (den[..., :3] + .5)).clip(.7, 1.35)
    sm4 = [(1050, 420), (1070, 330), (1110, 260), (1130, 60), (1430, 60), (1430, 180), (1330, 330), (1270, 420)]; vic = [(930, 390), (930, 260), (1105, 230), (1105, 290), (1040, 390)]
    r4 = tone(room(F4), [sm4, vic], (790, 190, 1420, 400)); r3 = tone(room(F3), [[(780, 380), (1250, 370), (1190, 480), (1150, 640), (780, 640)]], (790, 400, 1420, 610)); out = o.copy()
    sh = cv2.warpAffine(o, np.float32([[1, 0, 240], [0, 1, -14.5]]), (W_, H), borderMode=cv2.BORDER_REPLICATE)
    m = poly(o.shape, [(1150, -20), (1440, -20), (1440, 146), (1330, 152), (1108, 164), (1110, 128)], 3)[..., None]; out = out * (1 - m) + sh * m       # 지붕 · 천장
    lam = poly(o.shape, [(1150, 118), (1300, 108), (1300, 165), (1150, 175)], 4)[..., None]; out = out * (1 - lam) + cv2.warpAffine(out, np.float32([[1, 0, -150], [0, 1, 9]]), (W_, H), borderMode=cv2.BORDER_REPLICATE) * lam   # 함께 옮겨 온 등을 지움
    m = poly(o.shape, [(1430, -20), (1560, -20), (1560, 62), (1430, 72)], 3)[..., None]; out = out * (1 - m) + cv2.warpAffine(out, np.float32([[1, 0, 200], [0, 1, -12]]), (W_, H), borderMode=cv2.BORDER_REPLICATE) * m
    m = poly(o.shape, [(1048, 408), (1066, 330), (1112, 286), (1126, 168), (1330, 156), (1428, 150), (1415, 215), (1400, 340), (1330, 390)], 6)[..., None] * np.clip((yy - (F4[0] - 1)) / 2, 0, 1)[..., None]; out = out * (1 - m) + r4 * m
    m = poly(o.shape, [(780, 440), (960, 440), (1010, 408), (1250, 392), (1240, 420), (1205, 540), (1170, 632), (780, 655)], 6)[..., None] * np.clip((yy - (F3[0] - 1)) / 2, 0, 1)[..., None] * (xx > 784)[..., None]; out = out * (1 - m) + r3 * m
    m = poly(o.shape, [(990, 392), (1260, 372), (1260, 398), (990, 418)], 3)[..., None]; out = out * (1 - m) + cv2.warpAffine(out, np.float32([[1, 0, -270], [0, 1, 17]]), (W_, H), borderMode=cv2.BORDER_REPLICATE) * m if False else out
    # 불 자리: 벽 그을음 + 불빛
    inr = poly(o.shape, [(782, 408), (1430, 372), (1430, 590), (782, 628)], 3); g = lambda x, y, a, b: np.exp(-(((xx - x) / a) ** 2 + ((yy - y) / b) ** 2))
    soot = (g(985, 470, 120, 85) * .62 * inr)[..., None]; out = out * (1 - soot) + np.float32([22, 22, 26]) * soot; out += (g(975, 560, 190, 95) * inr)[..., None] * np.float32([-6, 38, 96]); cv2.imwrite(M + 'cutz2-n-h-c.jpg', out.clip(0, 255), [1, 93])
ONLY = sys.argv[2] if len(sys.argv) > 2 else ''
if not ONLY: main(); cutz()
def front():
    """표지 그림(front-d): 같은 모양의 아래층을 옮겨 불 · 연기를 지운다. 층 선은 x 1140 → 1600 에서 잰 값"""
    o = rd('front-d').astype(np.float32); H, W = o.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); L = lambda a, b: a + (np.arange(W, dtype=np.float32) - 1140) * (b - a) / 460
    B34, W3, B23, W2, E2, W4 = L(229, 248), L(249, 267), L(401.5, 411.5), L(421.5, 431), L(561, 561), L(73, 102)
    def lay(dst, src): my = yy.copy(); [None for _ in ()]; a0, a1 = dst; b0, b1 = src; my = b0 + (yy - a0) / (a1 - a0) * (b1 - b0); return cv2.remap(o, xx, my.astype(np.float32), cv2.INTER_CUBIC)
    band = lambda a0, a1: (np.clip(yy - a0 + .5, 0, 1) * np.clip(a1 - yy + .5, 0, 1))[..., None]
    def match(a, m, s=40):                                                              # 둘레 밝기에 맞춤
        ok = (1 - np.clip(poly(o.shape, SMK, 6) * 1.2, 0, 1)) * (np.abs(a - o).max(2) < 60); n, d = G(np.dstack([o * ok[..., None], ok]), s), G(np.dstack([a * ok[..., None], ok]), s); return a * ((n[..., :3] + .6) / (d[..., :3] + .6)).clip(.75, 1.3)
    SMK = [(1180, 262), (1262, 224), (1300, 212), (1318, 100), (1334, 36), (1400, -20), (1640, -20), (1620, 60), (1545, 110), (1500, 180), (1470, 250), (1420, 300), (1370, 340), (1330, 400), (1180, 400)]
    a3 = match(lay((W3, B23), (W2, E2)), None); a4 = match(lay((W4, B34), (W2, E2)), None); a4b = match(lay((W4, B34), (W3, B23)), None); kx = np.clip((xx - 1425) / 14, 0, 1)[..., None]; a4 = a4 * (1 - kx) + a4b * kx; ab = match(lay((B34, W3), (B23, W2)), None)
    m = poly(o.shape, SMK, 5)[..., None]; m[...] = np.clip(m * 1.15, 0, 1); out = o.copy()
    vic = poly(o.shape, [(1186, 95), (1312, 100), (1316, 212), (1186, 208)], 2)[..., None]
    out = out * (1 - m * band(W3, B23)) + a3 * m * band(W3, B23); out = out * (1 - m * band(B34, W3)) + ab * m * band(B34, W3); mm = m * band(W4, B34) * (1 - vic); out = out * (1 - mm) + a4 * mm
    top = L(33, 71); mc = m * band(top, W4); cor = cv2.warpAffine(o, np.float32([[1, 0, 200], [0, 1, 12.6]]), (W, H), borderMode=cv2.BORDER_REPLICATE); cor2 = cv2.warpAffine(cor, np.float32([[1, 0, 200], [0, 1, 12.6]]), (W, H), borderMode=cv2.BORDER_REPLICATE); k = np.clip((xx - 1335) / 10, 0, 1)[..., None]; out = out * (1 - mc) + cor * mc
    sky = np.broadcast_to(np.median(o[:, 1180:1300], 1)[:, None], o.shape).copy(); g0 = L(33, 71)[None] ; sky2 = np.zeros_like(o); r0 = np.median(o[0:28, 1180:1300], (0, 1)); sky2[:] = r0; ms = np.clip(poly(o.shape, [(1320, -30), (1760, -30), (1700, 90), (1320, 90)], 16) * 1.1, 0, 1)[..., None] * np.clip(top - yy + .5, 0, 1)[..., None]; out = out * (1 - ms) + sky2 * ms
    v = poly(o.shape, [(1240, 213), (1324, 214), (1324, 226), (1240, 225)], 1.5)[..., None]; out = out * (1 - v) + cv2.warpAffine(out, np.float32([[1, 0, -92], [0, 1, -3.4]]), (W, H), borderMode=cv2.BORDER_REPLICATE) * v      # 겹쳐 나온 창턱
    v = poly(o.shape, [(1536, 62), (1604, 66), (1604, 112), (1520, 106)], 4)[..., None]; out = out * (1 - v) + cv2.warpAffine(out, np.float32([[1, 0, 90], [0, 1, 6.4]]), (W, H), borderMode=cv2.BORDER_REPLICATE) * v      # 난간에 남은 연기
    # 창: 틀은 그을리고 안은 어둡게
    f = lambda x, u: float(W3[int(x)] + u * (B23[int(x)] - W3[int(x)])); q = [(1194, f(1194, .243)), (1303, f(1303, .243)), (1303, f(1303, .808)), (1194, f(1194, .808))]; print('표지 창', np.round(q, 1).tolist())
    ex = lambda d: [(q[0][0] - d, q[0][1] - d), (q[1][0] + d, q[1][1] - d), (q[2][0] + d, q[2][1] + d), (q[3][0] - d, q[3][1] + d)]
    s1 = (poly(o.shape, ex(13), 7) * .62)[..., None]; s2 = (poly(o.shape, [(1190, 292), (1310, 294), (1330, 252), (1300, 238), (1215, 236)], 10) * .5)[..., None]; out = out * (1 - s1) + np.float32([26, 24, 30]) * s1; out = out * (1 - s2) + np.float32([26, 24, 30]) * s2
    p = poly(o.shape, q, 1.2)[..., None]; h = np.clip((yy - q[0][1]) / (q[3][1] - q[0][1]), 0, 1)[..., None]; out = out * (1 - p) + (np.float32([14, 13, 18]) + h ** 2.2 * np.float32([10, 44, 120])) * p; cv2.imwrite(M + 'front-d-c.jpg', out.clip(0, 255), [1, 93])
front()
