"""V4 25장: 대원이 네 구간을 뛰어올라 정상에서 앞을 가리키면 「공기호흡기 착용 마스터」 표식이 붙는 영상 다섯 토막(클릭마다 하나).
움직임 · 자세는 「실기평가표 해설」 8장(tools/firstin-deck/town/run_comp.py)을 따랐다. 헬멧만 진압대원의 검정.
WORK 폴더: st/(climb25_bg.py 결과) · clean.png(25장 바탕만 캡처). python3 climb25_comp.py <토막 1~5> [k 초,초,…] → WORK/f<토막>/*.png
묶기: ffmpeg -framerate 30 -i f1/%04d.png -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart scba-climb-1a.mp4 · 멈춘 그림 = 각 토막 첫 장(무손실 webp)"""
import cv2, numpy as np, json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', ''); S = os.environ['WORK'] + '/'; FPS = 30; Y0, HH = 94, 556
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); ease = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0., min(1., u)))
J = json.load(open(S + 'st/geo.json')); K = 1664 / (J['plat'][1][0] - J['left'][0]); OX, OY = 128 - J['left'][0] * K, 640 - J['left'][1] * K; to = lambda p: (OX + p[0] * K, OY + p[1] * K)
clean = cv2.imread(S + 'clean.png').astype(np.float32)[Y0:Y0 + HH]
def st(n):
    a = cv2.imread(S + 'st/st_%02d.png' % n, -1).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; a[..., 3] /= 255; a = cv2.GaussianBlur(a, (0, 0), .45); return cv2.warpAffine(a, np.float32([[K, 0, OX], [0, K, OY - Y0]]), (1920, HH), flags=cv2.INTER_LINEAR)
_c = {}
def bg(n):
    if n not in _c: a = st(n); _c[n] = clean * (1 - a[..., 3:]) + a[..., :3]
    return _c[n]
# ── 인물 조각: 헬멧 폭을 맞추고 파랑 → 검정 ──
SP = {}
for k, f in dict(run1='run1-u', run2='run2-u', run3='run3-u', run4='run4-u', leap='leap-u', land='land-u', rise='rise-u', point='point-l-u', stand='u-k').items():
    a = cv2.imread(R + 'taestep/media/iso/fig-cmdr-%s.webp' % f, -1).astype(np.float32); h = cv2.cvtColor(a[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); hh = a.shape[0]
    if k == 'stand': a[..., 3] = G(cv2.erode(a[..., 3], np.ones((5, 5))), .8); a[..., :3] = ((a[..., :3] - 100) * 1.10 + 102) * np.float32([.94, 1.0, 1.05]); a = a.clip(0, 255)      # 가장자리 흰 테 깎기 · 다른 자세와 색 맞추기
    m = ((h[..., 0] > 92) & (h[..., 0] < 122) & (h[..., 1] > 70)).astype(np.float32); m[int(hh * .32):] = 0; core = m * (a[..., 3] > 200); xs = np.where(core.sum(0) > hh * .006)[0]; hw = xs[-1] - xs[0]
    m = G(cv2.dilate(m, np.ones((3, 3))), .8)[..., None]; lo = a[..., :3].min(2, keepdims=True); v = a[..., :3].max(2, keepdims=True); blk = np.clip(lo * .62 + (v / 255) ** 1.6 * 46 + 6, 0, 255) * np.float32([1.05, 1.0, .97]); a[..., :3] = a[..., :3] * (1 - m) + blk * m
    s = 43. / hw * (1.12 if k == 'stand' else 1); b = np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3] / 255]); b = cv2.resize(G(b, max(.01, .5 / s * .42)), None, fx=s, fy=s, interpolation=cv2.INTER_AREA); al = b[..., 3]; bot = np.where(al.max(1) > .5)[0][-1]
    n = al.shape[0]; bx = np.average(np.arange(al.shape[1]), weights=al[int(n * .25):int(n * .5)].sum(0)); bx = np.where(al[bot - 12:bot + 1].max(0) > .5)[0][[0, -1]].mean() if k in ('point', 'stand', 'land') else bx; SP[k] = (b, bx, bot)
def put(im, k, x, y, al=1., sx=1., sy=1., blur=0):
    b, bx, bot = SP[k]; b = cv2.blur(b, (blur, 1)) if blur else b
    w = cv2.warpAffine(b, np.float32([[sx, 0, x - bx * sx], [0, sy, y - Y0 - bot * sy]]), (1920, HH), flags=cv2.INTER_LINEAR); im[:] = im * (1 - w[..., 3:] * al) + w[..., :3] * al
def ell(im, x, y, rx, ry, col, a, s): m = np.zeros((HH, 1920), np.float32); cv2.ellipse(m, (int(x), int(y - Y0)), (max(1, int(rx)), max(1, int(ry))), 0, 0, 360, 1, -1); im[:] = im * (1 - G(m, s)[..., None] * a) + np.float32(col) * G(m, s)[..., None] * a
SH, DU = (8, 7, 8), (205, 208, 214)
P = [(lambda q: (q[0], q[1] + 7))(to(p)) for p in J['top']]; LX = [P[4 + 5 * i] for i in range(4)]; PL = (lambda q: (q[0], q[1] + 8))(to(J['man']))
def ground(x):      # x 에서 딛고 있는 단의 높이(단 사이는 짧게 이어 준다)
    if x < P[0][0] - 24: return P[0][1] + 13 + min(6, (P[0][0] - 24 - x) * .05)
    for j in range(20):
        half = 69 if j % 5 == 4 else 19
        if x <= P[j][0] + half: y1 = P[j][1]; y0 = P[j - 1][1] if j else y1 + 13; return y0 + (y1 - y0) * ease((x - (P[j][0] - half)) / 14 + .5)
    return P[19][1]
def lit(x): return sum(1 for j in range(20) if x >= P[j][0] - (69 if j % 5 == 4 else 19) + 6)
C = int(sys.argv[1]); V = 285.
X0 = -90. if C == 1 else LX[C - 2][0]; T0 = .06 if C == 1 else .14
if C < 5: XJ, X1, Y1 = P[5 * C - 2][0], *LX[C - 1]; TJ = T0 + (XJ - X0) / V; TLN = TJ + .50; END = TLN + .95; AP = 62
else: XJ, X1, Y1 = LX[3][0] + 62, *PL; TJ = T0 + (XJ - X0) / V; TLN = TJ + .72; AP = 38
TR = TLN + .42; TPO = TR + .34; TPS = TPO + .25; THIT = TPS + .85
if C == 5: END = THIT + 2.6
N = int(END * FPS); YJ = ground(XJ)
hits = []; prev = 5 * (C - 1)
for q in range(int(TJ * 240)):
    n = lit(X0 + max(0, q / 240 - T0) * V)
    if n > prev: hits.append((n, q / 240)); prev = n
if C < 5: hits.append((5 * C, TLN))
rng = np.random.default_rng(5); SPK = [(rng.uniform(0, 6.28), rng.uniform(120, 560), rng.uniform(2, 5), rng.uniform(.5, 1.4)) for _ in range(70)]
_p = cv2.imread(R + 'taestep/media/scba-badge-master-a.png', -1).astype(np.float32); PCH = np.dstack([_p[..., :3] * _p[..., 3:] / 255, _p[..., 3] / 255]); PH, PW = PCH.shape[:2]; PSM = [PCH] + [cv2.resize(PCH, (PW // k, PH // k), interpolation=cv2.INTER_AREA) for k in (2, 4)]; PBK = PCH.copy(); PBK[..., :3] = np.float32([30, 28, 27]) * PBK[..., 3:]; _i = np.zeros((PH, PW), np.uint8); cv2.rectangle(_i, (26, 26), (PW - 27, PH - 27), 255, -1); _i = G(_i.astype(np.float32) / 255, 2)[..., None]; PBK[..., :3] = PCH[..., :3] * (1 - _i) + PBK[..., :3] * _i      # 뒷면도 금테
A_, B_, C_, D_ = [np.float32(to(p)) for p in J['plat']]; q_ = lambda u, v: (A_ * (1 - u) + B_ * u) * (1 - v) + (D_ * (1 - u) + C_ * u) * v; QD = np.float32([q_(.055, .165), q_(.945, .165), q_(.945, .84), q_(.055, .84)]); QC = QD.mean(0)
def badge(im, u, z):
    e = min(1, u); k = 1 - (1 - e) ** 3; th = (1 - k) * 3 * np.pi; sc = .10 + .90 * k if z < 0 else 1 + .045 * np.exp(-z * 9) * np.cos(z * 34); off = np.float32([(1 - k) * 120, -(1 - k) * 300 - 50 * np.sin(np.pi * e) * (1 - e)]); fc = np.cos(th) >= 0; pts = []
    if abs(np.cos(th)) < .03: return
    ux = (QD[1] + QD[2] - QD[0] - QD[3]) / 4; uy = (QD[2] + QD[3] - QD[0] - QD[1]) / 4
    for X, Y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): per = 1 / (1 + .42 * X * np.sin(th) * (sc if z < 0 else 0)); pts.append(QC + off + (ux * X * np.cos(th) + uy * Y) * per * sc)
    pts = np.float32(pts); al = min(1, e * 5); w = np.linalg.norm(pts[1] - pts[0]); src = (PSM[0] if w * 2 > 1000 else PSM[1] if w * 2 > 500 else PSM[2]) if fc else PBK; h_, w_ = src.shape[:2]
    if fc and .12 < z < .87: v = (z - .12) / .75; gx = np.arange(w_, dtype=np.float32)[None] + np.arange(h_, dtype=np.float32)[:, None] * .6; src = src.copy(); src[..., :3] += np.exp(-((gx - (v * 1.6 - .2) * w_) / (.055 * w_)) ** 2)[..., None] * src[..., 3:] * np.float32([190, 215, 235]) * .5
    ox, oy = 1160, Y0; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w_, 0], [w_, h_], [0, h_]]), (pts - np.float32([ox, oy])) * 2); W = cv2.resize(cv2.warpPerspective(src, M, (760 * 2, HH * 2)), (760, HH), interpolation=cv2.INTER_AREA); r = im[:, ox:ox + 760]
    s = G(np.roll(np.roll(W[..., 3], int(7 * k), 0), 4, 1), 6)[..., None] * .6 * k * al; r[:] = r * (1 - s) + np.float32([8, 7, 7]) * s; r[:] = r * (1 - W[..., 3:] * al) + W[..., :3].clip(0, 255) * al
def frame(q):
    t = q / FPS; n0 = 5 * (C - 1); im = bg(n0).copy()
    for i, (n, h) in enumerate(hits):
        if t >= h:
            e = min(1, (t - h) / .09); a, b = bg(hits[i - 1][0] if i else n0), bg(n); im = a * (1 - e) + b * e; k = np.exp(-(t - h) * 7) * e; d = np.clip(b - a, 0, None); im = im + d * .45 * k + G(d, 14) * .7 * k
    if C == 5 and t >= TLN: e = min(1, (t - TLN) / .12); im = bg(20) * (1 - e) + bg(21) * e
    sk = 0
    if C == 5 and t > TPS: badge(im, (t - TPS) / (THIT - TPS), t - THIT)
    if t < T0 and C > 1: ell(im, X0, LX[C - 2][1] + 1, 50, 7, SH, .5, 5); put(im, 'stand', X0, LX[C - 2][1] + 2)
    elif t < TJ:
        x = X0 + (t - T0) * V; y = ground(x); ph = (t - T0) / .112; pose = 'run%d' % (int(ph) % 4 + 1); hop = 8 * np.sin(np.pi * (ph % 1)); ell(im, x + 4, y + 2, 40, 6, SH, .5, 5)
        for g, al in ((26, .10), (13, .18)): put(im, pose, x - g, ground(x - g) - hop, al, blur=27)
        put(im, pose, x, y - hop)
        for n, h in hits:
            e = (t - h) / .3
            if 0 < e < 1: [ell(im, P[n - 1][0] - 12 - r * 40 * e, P[n - 1][1] - 3 - 6 * e * r, 8 + 12 * e, 4 + 5 * e, DU, .26 * (1 - e), 4) for r in (.4, 1.)]
    elif t < TLN:
        w = (t - TJ) / (TLN - TJ); f = lambda w: (XJ + (X1 - XJ) * w, YJ + (Y1 - YJ) * w - AP * 4 * w * (1 - w)); x, y = f(w); ell(im, x, YJ + (Y1 - YJ) * w + 3, 40 * (1 - .3 * np.sin(np.pi * w)), 6, SH, .38, 6)
        for g, al in ((.24, .11), (.12, .2)): put(im, 'leap', *f(max(0, w - g)), al, blur=41)
        put(im, 'leap', x, y)
    else:
        e = t - TLN; ell(im, X1, Y1 + 1, 74 if C == 5 else 52, 9 if C == 5 else 7, SH, .55, 5)
        if e < .5: z = e / .5; [ell(im, X1 + s * ((44 if C == 5 else 30) + (130 if C == 5 else 62) * z * r), Y1 - 4 - 14 * z * r, 14 + 20 * z, 7 + 9 * z, DU, (.42 if C == 5 else .28) * (1 - z), 6) for s in (-1, 1) for r in (.5, 1.)]
        if C < 5:
            if e < .20: sq = 1 - .10 * np.exp(-e * 16); put(im, 'rise', X1, Y1 + 2, 1, 2 - sq, sq)
            else: put(im, 'stand', X1, Y1 + 2, 1, 1, 1 - .03 * np.exp(-(e - .20) * 12))
        else:
            if e < .55: z = e / .55; o = im.copy(); cv2.ellipse(o, (int(PL[0]), int(PL[1] - Y0)), (int(56 + 200 * z), int(8 + 26 * z)), 0, 0, 360, (150, 205, 245), max(1, int(6 * (1 - z))), cv2.LINE_AA); im = im * z + o * (1 - z)
            if t < TR: sq = 1 - .12 * np.exp(-e * 13); put(im, 'land', X1, Y1 + 4, 1, 2 - sq, sq)
            elif t < TPO: z = (t - TR) / .34; put(im, 'rise', X1, Y1 + 4, 1, 1, .97 + .03 * ease(z))
            else: z = t - TPO; put(im, 'point', X1 - 2, Y1 + 4, 1, 1 + .05 * np.exp(-z * 10) * np.cos(z * 26), 1 + .005 * np.sin(z * 2.1))
            if t > THIT:
                z = t - THIT; ell(im, QC[0], QC[1], 280, 90, (92, 164, 232), .20 * np.exp(-z * 5), 46)
                for a, v, s, l in SPK:
                    if z < l: cv2.circle(im, (int((QC[0] + np.cos(a) * v * (1 - np.exp(-z * 3))) * 8), int((QC[1] - Y0 + np.sin(a) * v * .5 * (1 - np.exp(-z * 3)) + 110 * z * z) * 8)), max(4, int(s * (1 - z / l) * 8)), (130, 196, 246), -1, cv2.LINE_AA, 3)
                sk = 6 * np.exp(-z * 9) * np.sin(z * 70)
            sk += 5 * np.exp(-e * 10) * np.sin(e * 75)
    if abs(sk) > .4: im = cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, sk]]), (1920, HH), borderMode=cv2.BORDER_REPLICATE)
    return im.clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    print(C, 'land', round(TLN, 2), 'hit', round(THIT, 2), 'end', round(END, 2), 'P', [tuple(round(v) for v in p) for p in LX], PL)
    if len(sys.argv) > 2:
        ks = [float(v) for v in sys.argv[3].split(',')]; cv2.imwrite(S + 'k%d.png' % C, np.vstack([frame(min(N - 1, int(k * FPS))) for k in ks]))
    else:
        d = S + 'f%d' % C; os.makedirs(d, exist_ok=True)
        for q in range(N): cv2.imwrite(d + '/%04d.png' % q, frame(q), [cv2.IMWRITE_PNG_COMPRESSION, 1])
