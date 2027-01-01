"""선착대장 교안 차량 앞문에 인천소방 로고(2027-01-01 사용자 승인 「선착대장만 먼저」). 규칙은 지휘대장과 같다:
보이는 앞문에 하나, 그 문의 노란 칸은 비우고 119 · 흰 띠 · 손잡이는 남긴다. 로고는 원본(ref-logo/incheon-119.png)을 그대로 입힌다.
TPL = 차종별 본(그림 · 본 상자 · 문 띠 다각형 · 손잡이 · 로고 가운데 · 가로 · 세로). 같은 차가 나오는 다른 그림은 find() 로 자리 · 배율을 찾아 같은 자리에 얹는다."""
import cv2, numpy as np, os
M = os.environ.get('SRC', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taestep', 'media')) + '/'; F = np.float32
def logo():
    g = cv2.imread(M + 'ref-logo/incheon-119.png', -1); g = cv2.cvtColor(g[..., :3], cv2.COLOR_BGR2BGRA) if g.shape[2] == 4 and g[..., 3].min() == 255 or g.shape[2] == 3 else g
    g = cv2.resize(g, None, fx=4, fy=4, interpolation=3); w = np.uint8((g[..., :3].min(2) > 236) * 255); h, W = w.shape; o = cv2.copyMakeBorder(w, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=255); cv2.floodFill(o, None, (0, 0), 77)
    m = np.uint8((o[1:-1, 1:-1] != 77) * 255); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); r = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(2, (21, 21))), (0, 0), 1.4); a = m[..., None] / 255.
    y, x = np.where(m > 0); q = np.dstack([g[..., :3] * a + 255 * (1 - a), r]); return F(q[max(0, y.min() - 12):y.max() + 12, max(0, x.min() - 12):x.max() + 12])
INC = None
def put(I, c, u, v, poly=None, keep=None, lit=.95, blur=.35, hide=None):
    """I = BGR(A) 그림. poly = 문의 띠 자리(다각형), keep = 손잡이 네모, hide = 차 앞에 선 사람(다각형 · 그대로 둔다)"""
    global INC
    if INC is None: INC = logo()
    I0 = I; I = I.copy(); H, W = I.shape[:2]; B = F(I[..., :3]); hm = np.zeros((H, W), np.uint8)
    if hide is not None: cv2.fillPoly(hm, [np.int32(np.round(F(hide) * 16))], 255, cv2.LINE_AA, 4)
    if poly is not None:
        k = 8; x0, y0 = np.int32(np.min(poly, 0)) - 6; x1, y1 = np.int32(np.max(poly, 0)) + 7; x0, y0 = max(0, x0), max(0, y0); R = B[y0:y1, x0:x1]; h, w = R.shape[:2]
        m = np.zeros((h * k, w * k), np.uint8); cv2.fillPoly(m, [np.int32((F(poly) - (x0, y0)) * k)], 255); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.
        b, g, r = R[..., 0], R[..., 1], R[..., 2]; mx = R.max(2); yel = np.clip((g / np.maximum(r, 1) - .50) / .14, 0, 1) * (mx > 70) * (b < .75 * g)      # 노란 칸
        red = np.clip((.25 - g / np.maximum(r, 1)) / .06, 0, 1) * (mx > 90) if REDCHK[0] else 0; t = np.maximum(yel, red); T = cv2.dilate(F(t), np.ones((3, 3))) * m
        ok = (m > .5) & (cv2.dilate(F(t), np.ones((3, 3))) < .1) & (mx > .7 * np.percentile(mx[m > .5], 60))
        ok &= hm[y0:y1, x0:x1] < 9
        if keep: ok[max(0, keep[1] - y0):keep[3] - y0, max(0, keep[0] - x0):keep[2] - x0] = False
        ring = cv2.dilate(F(m), np.ones((5, 5))) > .1; ok2 = ring & (t < .05) & (mx > .7 * np.percentile(mx[m > .5], 60)) & (g < .5 * r) & (r > 60); ok |= ok2 & (hm[y0:y1, x0:x1] < 9)
        yy, xx = np.nonzero(ok); A = np.c_[np.ones(len(xx)), xx / w, yy / h]; Y = R[yy, xx]
        for _ in range(3): q, *_z = np.linalg.lstsq(A, Y, rcond=None); e = np.abs(Y - A @ q).sum(1); s = e < np.percentile(e, 85); A, Y = A[s], Y[s]
        t_ = np.clip((np.median(Y[:, 2]) - 175) / 45, 0, 1)
        if TINT[0] == NIGHT: TINT[0] = tuple(NIGHT[i] * (1 - t_) + t_ for i in range(3))      # 밝은 장면이면 로고도 밝게
        gy, gx = np.mgrid[:h, :w]; P = F(np.dstack([q[0, i] + q[1, i] * gx / w + q[2, i] * gy / h for i in range(3)])); dark = np.clip((mx - .45 * P.max(2)) / (.3 * P.max(2)), 0, 1)
        a = np.clip(m * np.where(t > .05, 1, .0), 0, 1); a = np.maximum(a, T); a = a * dark
        if keep: a[max(0, keep[1] - y0):keep[3] - y0, max(0, keep[0] - x0):keep[2] - x0] *= 0
        a = cv2.GaussianBlur(F(a), (0, 0), .5)[..., None]; B[y0:y1, x0:x1] = R * (1 - a) + P * a
    S = 6; h, w = INC.shape[:2]; c, u, v = map(np.float64, (c, u, v)); r = int(max(np.abs(u).sum(), np.abs(v).sum())) + 4; X0, Y0 = int(c[0]) - r, int(c[1]) - r; n = 2 * r; o = (c - u / 2 - v / 2 - (X0, Y0)) * S
    A = np.float64([[u[0] / w * S, v[0] / h * S, o[0]], [u[1] / w * S, v[1] / h * S, o[1]]]); al = INC[..., 3:] / 255; L = cv2.warpAffine(cv2.GaussianBlur(np.dstack([INC[..., :3] * al, al]), (0, 0), max(.1, w / np.hypot(*u) / S / 2.2)), A, (n * S, n * S)); L = cv2.GaussianBlur(cv2.resize(L, (n, n), interpolation=cv2.INTER_AREA), (0, 0), blur)
    a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0 + n), min(H, Y0 + n); L = L[b0 - Y0:b1 - Y0, a0 - X0:a1 - X0]
    D = B[b0:b1, a0:a1]; tint = F(TINT[0]); B[b0:b1, a0:a1] = D * (1 - L[..., 3:]) + L[..., :3] * lit * tint; k_ = hm[..., None] / 255.; I[..., :3] = np.uint8(np.clip(B * (1 - k_) + F(I0[..., :3]) * k_, 0, 255)); return I
REDCHK = [False]; TINT = [(1, 1, 1)]; NIGHT = (.98, .84, .84)      # 저녁 장면은 흰 띠와 같은 보랏빛
TPL = {
 'rpump': ('firstin-s-dx-wait1-a.webp', (725, 520, 830, 640), [(736, 555), (765, 565), (798, 592), (798, 614), (770, 602), (736, 578)], None, (781, 599), (20, 10), (0, 23), NIGHT, False),
 'rtank': ('firstin-s-dx-wait1-a.webp', (365, 230, 470, 390), [(366, 282), (400, 299), (445, 327), (445, 352), (410, 337), (366, 307)], None, (430, 335), (18, 9), (0, 21), NIGHT, False),
 'pump': ('firstin-s-dx-pump-iba.webp', (325, 300, 500, 470), [(337, 402), (392, 388), (469, 368), (469, 402), (400, 430), (337, 444)], None, (384, 413), (44, -12), (0, 46), NIGHT, False),
 'tank': ('firstin-s-keytank3-k.webp', (225, 300, 325, 440), [(231, 360), (262, 350), (309, 334), (309, 358), (262, 376), (231, 391)], None, (251, 374), (27, -10), (0, 29), NIGHT, False),
 'pump24': ('firstin-s-pump-e-dl-k.webp', (262, 325, 345, 430), [(271, 386), (300, 372), (334, 358), (334, 376), (300, 392), (271, 404)], None, (287, 389), (25, -8), (0, 27), NIGHT, False),
 'tank24': ('firstin-s-tank-e-dl-k.webp', (246, 295, 325, 400), [(256, 353), (285, 340), (311, 328), (311, 346), (285, 358), (256, 370)], None, (271, 356), (23, -8), (0, 25), NIGHT, False),
 'van': ('firstin-s-van-dl-k.webp', None, None, None, (325, 276), (29, -4), (0, 31), NIGHT, False),
 'vanb': ('firstin-s-van-dl-k.webp', (290, 225, 400, 345), None, None, (325, 276), (29, -4), (0, 31), NIGHT, False),
 'latep': ('firstin-s-late-pump-f-k.webp', None, [(597, 490), (647, 518), (647, 540), (597, 510)], None, (625.5, 524.5), (22, 10), (0, 25), NIGHT, False),
 'latet': ('firstin-s-late-tank-f-k.webp', None, [(318, 284), (367, 314), (367, 339), (318, 308)], None, (346, 323.5), (22, 10), (0, 24), NIGHT, False),
 'sidep': ('firstin-s-side-pump-a.webp', (655, 130, 880, 350), [(664, 250), (839, 256), (839, 302), (664, 294)], None, (771, 276), (54, 1), (0, 56), (1, 1, 1), False),
 'sidet': ('firstin-s-side-tank-a.webp', (695, 50, 915, 270), [(754, 188), (901, 194), (901, 238), (754, 230)], None, (842, 212), (47, 1), (0, 49), (1, 1, 1), False),
 'icon': ('firstin-s-i50-01-sa.webp', (60, 100, 160, 200), [(101, 151), (147, 150), (147, 169), (101, 173)], None, (118, 162), (20, -1), (0, 22), (1, 1, 1), True),
 'resq': ('firstin-s-dx-resq-jba.webp', None, [(237, 347), (313, 326), (313, 366), (237, 385)], None, (270, 363), (32, -8), (0, 34), (.97, .93, .94), True),
 'aerial': ('firstin-s-aerial-e-k.webp', (140, 185, 215, 305), [(151, 250), (197, 234), (197, 252), (151, 272)], None, (165, 260), (17, -5), (0, 19), NIGHT, True)}
def draw(I, k, s=1., o=(0, 0), **kw):
    """본 k 를 배율 s 로, 본 상자의 왼쪽 위가 o 인 자리에"""
    _, bx, poly, keep, c, u, v, tint, rc = TPL[k]; b = np.float64(bx[:2] if bx and (s != 1 or tuple(o) != (0, 0)) else (0, 0)); f = lambda p: (np.float64(p) - b) * s + o; REDCHK[0] = rc; TINT[0] = kw.pop('tint', tint)
    return put(I, f(c), np.float64(u) * s, np.float64(v) * s, None if poly is None else f(poly), None if keep is None else [int(round(t)) for t in np.r_[f(keep[:2]), f(keep[2:])]], **kw)
def one(a):
    n, L_, out = a; I0 = cv2.imread(M + n, -1); I = I0; C = []
    for q in L_:
        if q[0] == 'tpl':
            k, s, o = q[1:]; bx = TPL[k][1]; o = o if o else (bx[:2] if bx else (0, 0)); I = draw(I, k, s, o); b = np.float64(bx[:2] if bx else (0, 0)) if s != 1 or bx else np.zeros(2); C.append([*((np.float64(TPL[k][4]) - b) * s + o), TPL[k][6][1] * s])
        else:
            poly, c, u, v, t, rc = q[1:7]; REDCHK[0] = bool(rc); TINT[0] = NIGHT if t == 'N' else tuple(t); I = put(I, c, u, v, poly, hide=q[7] if len(q) > 7 else None); C.append([*c, v[1]])
    o = n.rsplit('.', 1)[0] + '-in.webp'; os.makedirs(os.path.dirname(os.path.join(out, o)), exist_ok=True); cv2.imwrite(os.path.join(out, o), I, [cv2.IMWRITE_WEBP_QUALITY, 94]); return n, o, C, I0, I
if __name__ == '__main__':      # python logo_incheon.py <나갈 폴더> [확대표.jpg] [자리 표.json — 레퍼런스 교안은 logo_incheon_iso.json]
    import json, sys; from multiprocessing import Pool
    P = json.load(open(sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(os.path.abspath(__file__))[0] + '.json')); os.makedirs(sys.argv[1], exist_ok=True); Z = []
    for n, o, C, a, b in Pool(4).imap(one, [(n, l, sys.argv[1]) for n, l in P.items()], 1):
        for x, y, d in C:
            r = max(14, int(d * 1.5)); y0, x0 = max(0, int(y - r)), max(0, int(x - r)); f = lambda i: (lambda q: q[..., :3] if q.shape[2] == 3 else np.uint8(q[..., :3] * (q[..., 3:] / 255.) + 130 * (1 - q[..., 3:] / 255.)))(i[y0:y0 + 2 * r, x0:x0 + 2 * r]); q = np.vstack([cv2.resize(f(i), (190, 190), interpolation=3) for i in (a, b)]); cv2.putText(q, '%s %d' % (n.replace('iso/', '').replace('t-firstin-', '')[:20], d), (2, 12), 0, .38, (0, 255, 255)); Z.append(q)
    print(len(P), len(Z))
    if len(sys.argv) > 2:
        while len(Z) % 10: Z.append(Z[0] * 0)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(Z[i:i + 10]) for i in range(0, len(Z), 10)]), [1, 92])
