"""출동 장면의 야적장 컨테이너: 밑판마다 조금씩 어긋나 조각나 보이던 것을, 골판 철판 면을 그려 화소마다 제 자리에 입힌다. 상자 둘레 바닥의 잔상도 지운다. op_film.ground 가 부른다."""
import numpy as np, cv2, op_drone as D
F = np.float32; TX = {}; BX = [o for o in D.YARD if o[0] == 'box']; S = 64      # S = 1 m 에 몇 점
COL = [(66, 68, 142), (128, 88, 54), (92, 110, 80), (58, 138, 178), (180, 184, 188), (108, 84, 66), (68, 64, 130), (174, 182, 190)]      # B G R
def sheet(c, w, h, kind, sd):
    """골판 한 장: 세로 골 · 테두리 틀 · 모서리 쇠 · 녹 · 때"""
    R = np.random.RandomState(sd); W_, H_ = int(w * S), int(h * S); yy, xx = np.mgrid[0:H_, 0:W_].astype(F); a = yy if kind == 'top' else xx; p = .30 * S; q = (a % p) / p
    sh = np.where(q < .42, 1., np.where(q < .52, .70, np.where(q < .88, .86, 1.16))); sh = cv2.GaussianBlur(F(sh), (0, 0), 1.3); nz = lambda k: cv2.resize(F(R.standard_normal((H_ // k + 2, W_ // k + 2))), (W_, H_), interpolation=cv2.INTER_CUBIC)
    g = {'top': 1.22, 'end': .96, 'side': .80}[kind]; I = F(c) * (sh * g * (1 + .05 * nz(60) + .025 * nz(9)))[..., None]
    if kind != 'top': I *= (1 - .22 * (yy / H_) ** 2)[..., None]
    rust = np.clip(nz(26) * .5 + nz(7) * .5 - 1.35, 0, 1) * .8; st = np.clip(cv2.GaussianBlur(F(R.standard_normal((H_, W_))), (0, 0), sigmaX=1.5, sigmaY=26) * 9 - .7, 0, 1) * .35 * (kind != 'top'); k = np.clip(rust + st, 0, .7)[..., None]; I = I * (1 - k) + F([44, 74, 118]) * k
    e = .13 * S; d = np.minimum(np.minimum(xx, W_ - 1 - xx), np.minimum(yy, H_ - 1 - yy)); fr = F(d < e); fc = F(c) * g * 1.10 * (1 + .04 * nz(14))[..., None]; I = np.where(fr[..., None] > 0, fc, I); ln = np.exp(-((d - e) / 1.6) ** 2) * .55 + np.exp(-(d / 2.2) ** 2) * .5; I *= (1 - ln)[..., None]
    if h > 4 and kind != 'top': m = np.exp(-((yy - H_ / 2) / 2.6) ** 2)[..., None]; I = I * (1 - .75 * m); m = (np.abs(np.abs(yy - H_ / 2) - e * .6) < e * .45)[..., None]; I = np.where(m, fc, I)
    n = int(.24 * S)
    for y, x in ((0, 0), (0, W_ - n), (H_ - n, 0), (H_ - n, W_ - n)): I[y:y + n, x:x + n] = F([58, 82, 112]) * g; cv2.circle(I, (x + n // 2, y + n // 2), n // 4, (24, 28, 34), -1, cv2.LINE_AA)
    return np.clip(I, 0, 255).astype(F)
def tex(c, w, h, k):
    q = (c, round(w, 1), round(h, 1), k)
    if q not in TX: a = sheet(COL[c], w, h, k, abs(hash((c, k))) % 999 if 0 else c * 7 + len(k)); TX[q] = [a] + [cv2.resize(a, None, fx=1 / s, fy=1 / s, interpolation=cv2.INTER_AREA) for s in (2, 4, 8)]
    return TX[q]
def boxes(I, X, cam):
    """X = 화소마다 세계 자리. 그 자리가 컨테이너 면이면 철판을 입힌다"""
    u, v, z = X[..., 0], X[..., 1], X[..., 2]; C = cam.C; H_, W_ = I.shape[:2]
    for _, u0, u1, v0, v1, h, c in BX:
        P = np.array([(a, b, k) for a in (u0, u1) for b in (v0, v1) for k in (0, h)]); s, zz = cam.sc(P)
        if zz.max() < .5: continue
        if zz.min() > 1: x0, y0 = np.maximum(np.floor(s.min(0)).astype(int) - 4, 0); x1, y1 = np.minimum(np.ceil(s.max(0)).astype(int) + 4, (W_, H_))
        else: x0, y0, x1, y1 = 0, 0, W_, H_
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        sl = np.s_[y0:y1, x0:x1]; U, V, Z = u[sl], v[sl], z[sl]; e = .03; inu, inv, inz = (U > u0 - e) & (U < u1 + e), (V > v0 - e) & (V < v1 + e), (Z > -e) & (Z < h + e)
        for k, on, m, a, b, w, d in (('top', C[2] > h, np.abs(Z - h) < e, v1 - V, u1 - U, v1 - v0, u1 - u0), ('end', C[0] > u1, np.abs(U - u1) < e, v1 - V, h - Z, v1 - v0, h), ('side', C[1] < v0, np.abs(V - v0) < e, u1 - U, h - Z, u1 - u0, h), ('side', C[1] > v1, np.abs(V - v1) < e, U - u0, h - Z, u1 - u0, h)):
            M = m & inu & inv & inz
            if not on or not M.any(): continue
            T = tex(c, w, d, k); r = np.linalg.norm(P.mean(0) - C); px = cam.F / max(r, 2); L = int(np.clip(np.floor(np.log2(S / px) + .15), 0, 3)); t_ = T[L]; f = t_.shape[1] / w; q = cv2.remap(t_, F(a * f - .5), F(b * t_.shape[0] / d - .5), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); al = np.clip(cv2.GaussianBlur(F(M), (0, 0), .55), 0, 1)[..., None]; al = np.where(M[..., None], np.maximum(al, .5), al * 0); I[sl] = I[sl] * (1 - al) + q * al
        for a_, r_ in ((.9, .55), (.35, .75)): pass
    return I
def near(pc, dz):
    """밑판에서 컨테이너가 그려진 둘레(어긋난 그림이 번진 곳)"""
    m = np.zeros(dz.shape, np.uint8)
    for _, u0, u1, v0, v1, h, c in BX:
        P = np.array([(a, b, k) for a in (u0 - .3, u1 + .3) for b in (v0 - .3, v1 + .3) for k in (0, h + .2)]); s, z = pc.sc(P)
        if z.min() < 1.: 
            if z.max() < 1: continue
            s = s[z > 1.]
        cv2.fillConvexPoly(m, cv2.convexHull(np.int32(np.clip(s / 2, -9000, 9000))), 255)
    return cv2.dilate(m, np.ones((31, 31), np.uint8))
def contact(X):      # 상자 발치의 그늘
    u, v, z = X[..., 0], X[..., 1], X[..., 2]; g = np.zeros(u.shape, F); G = z < .05
    for _, u0, u1, v0, v1, h, c in BX: d = np.hypot(np.maximum(np.maximum(u0 - u, u - u1), 0), np.maximum(np.maximum(v0 - v, v - v1), 0)); g = np.maximum(g, np.exp(-d / .55) * .55)
    return 1 - g * G
CON = []
def floor(X, PL):
    """빈 바닥 무늬: 밑판의 빈 바닥 색에 맞춘 콘크리트(결 · 얼룩 · 4 m 줄눈)"""
    if not CON:
        s = [];
        for tp, pc, im, dz in PL.values():
            P = np.stack(np.meshgrid(np.arange(46, 74, 1.), np.arange(19, 21, .5)), -1).reshape(-1, 2); q, z = pc.sc(np.c_[P, np.zeros(len(P))]); ok = (z > 3) & (q[:, 0] > 20) & (q[:, 0] < pc.w - 20) & (q[:, 1] > 20) & (q[:, 1] < pc.h - 20); q, z = q[ok], z[ok]
            if len(q): d = dz[(q[:, 1] / 2).astype(int), (q[:, 0] / 2).astype(int)]; k = np.abs(d - z) < .3 + .03 * z; s += list(im[q[k, 1].astype(int), q[k, 0].astype(int)])
        c = np.median(F(s), 0) if len(s) > 20 else F([92, 88, 86]); R = np.random.RandomState(3); n = 768; nz = lambda k: cv2.resize(np.pad(F(R.standard_normal((n // k, n // k))), ((0, 1), (0, 1)), 'wrap'), (n, n), interpolation=cv2.INTER_CUBIC)
        g = 1 + .05 * nz(96) + .05 * nz(24) + .05 * nz(6) + .05 * nz(2); a = np.arange(n) % 128; j = np.exp(-((a - 1.5) / 1.3) ** 2); g *= (1 - .30 * j)[None] * (1 - .30 * j)[:, None]; CON.append(F(c * g[..., None])); print('바닥 색', c)
    a = CON[0]; n = 768; return cv2.remap(a, F((X[..., 0] * 32) % n), F((X[..., 1] * 32) % n), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
