"""이미 만든 영상의 불 난 창에 계산한 불 · 연기를 얹는다(2026-12-30). 창 자리는 track.py 가 따라간 값.
쓰는 법: python3 vidfire.py <orbit|follow|arrloop|size> <계산 폴더> <원본 영상> <나올 그림 폴더> [장 …]   → 바뀐 장만 그림으로. 영상으로 묶기는 vidjoin.sh"""
import sys, os, json, glob, numpy as np, cv2, firecut
from concurrent.futures import ProcessPoolExecutor
from firesim import BOX, HX, HZ
F = np.float32; HERE = os.path.dirname(os.path.abspath(__file__)); c_ = lambda a: np.clip(a, 0, 1)
def quads(K):
    J = lambda n: {int(k): F(q) for k, q in json.load(open(HERE + '/' + n + '.json')).items()}; q = {}
    if K == 'orbit':
        q = {**J('tc'), **J('tb'), **J('ta')}; W0 = 130.; return {f: (a + F([(0, 0), (0, 0), (0, 3), (0, 3)]), (1 if f < 300 else -1) * np.sqrt(max(0, 1 - min(1, np.linalg.norm(a[1] - a[0]) / W0) ** 2)), W0) for f, a in q.items()}
    if K == 'follow': return {f: (a, -.35, 95.) for f, a in J('tF').items()}
    if K == 'arrloop': return {f: (F([(304, 353), (388, 363), (392, 417), (310, 411)]), -.35, 95.) for f in range(180)}
    if K == 'feed':      # 40쪽 드론 영상송출 화면(640x430 · 15장/초): 입체 동네의 카메라 값으로 창 자리를 셈한다(feedcam.py)
        import feedcam; o = {}
        for f in range(189):
            P = lambda y: feedcam.proj(f, [(-4.35, y, 8.55), (-1.65, y, 8.55), (-1.65, y, 6.75), (-4.35, y, 6.75)]); a, z = P(-4.6); b, z2 = P(-5.7); vis = feedcam.cam(f / 15)[0][1] < -4.9
            if vis and min(z.min(), z2.min()) > 1: o[f] = (F(a), tuple((b - a).mean(0)), float(max(np.linalg.norm(a[1] - a[0]), np.linalg.norm(a[3] - a[0]) * 1.1)))
        return o
    if K == 'size': return {f: (F([(204, 292), (330, 283), (332, 371), (206, 380)]), .15, 126.) for f in range(120)}
def lay(C, k):
    if k not in CA: CA.clear(); CA[k] = firecut.layers('win', C, k)
    return CA[k]
CA = {}
def one(a):
    f, img, (Q, sd, w0) = a; C = dict(firecut.SC['win'], S=13, **(dict(grp=1) if K_ == 'feed' else {})); H0, W0_ = img.shape[:2]; s = 4 if K_ == 'feed' else 2; x0, y0, x1, y1 = Q[:, 0].min() - .9 * w0, Q[:, 1].min() - 1.5 * w0, Q[:, 0].max() + 1.2 * w0, Q[:, 1].max() + .35 * w0; x0, y0, x1, y1 = [int(v) for v in (max(x0, 0), max(y0, 0), min(x1, W0_), min(y1, H0))]
    if y1 - y0 < 8 or x1 - x0 < 8: return f, None
    W, H = (x1 - x0) * s, (y1 - y0) * s; M = cv2.getPerspectiveTransform(F([(-HX, HZ), (HX, HZ), (HX, 0), (-HX, 0)]), Q); MI = np.linalg.inv(M); v, u = np.mgrid[0:H, 0:W].astype(F); px, py = (u + .5) / s + x0, (v + .5) / s + y0; hole = np.zeros((H, W), np.uint8); cv2.fillPoly(hole, [np.int32((Q - F([x0, y0])) * s * 16)], 255, cv2.LINE_AA, 4); hole = hole.astype(F)[..., None] / 255
    dx, dy = sd if K_ == 'feed' else (sd * w0 * .41, w0 * .41 * .30); k = f * 4 // 3 % firecut.LOOP if K_ == 'arrloop' else f * 2 % firecut.LOOP if K_ == 'feed' else (f - 574) % firecut.LOOP if K_ == 'follow' else f % firecut.LOOP; LL = [(k + firecut.XF, 1.)]      # 도착 영상의 끝 = 이어지는 되풀이 영상의 처음
    if k >= firecut.LOOP - firecut.XF: t = (k - firecut.LOOP + firecut.XF + 1) / (firecut.XF + 1); t = t * t * (3 - 2 * t); LL = [(k + firecut.XF, 1 - t), (k + firecut.XF - firecut.LOOP, t)]
    X0, X1, Y0, Y1, Z0, Z1 = BOX['win']; tot = 0
    for n, wt in LL:
        L, h = lay(C, n); c = np.zeros((H, W, 4), F)
        if K_ == 'feed':      # 켜 사이를 한 번 더 나눠 이어 준다
            L2 = []
            for (ya, ga), (yb, gb) in zip(L, L[1:] + [L[-1]]):
                n_ = 3 if ya < .1 else 1; L2 += [(ya + (yb - ya) * j / n_, (ga * (1 - j / n_) + gb * j / n_) / n_) for j in range(n_)]
            L = L2
        for y, g in L:
            q = max(0, -y); qx, qy = px - q * dx, py - q * dy; d = MI[2, 0] * qx + MI[2, 1] * qy + MI[2, 2]; x, z = (MI[0, 0] * qx + MI[0, 1] * qy + MI[0, 2]) / d, (MI[1, 0] * qx + MI[1, 1] * qy + MI[1, 2]) / d; x = x - C['lean'] * np.clip(z - 1.55, 0, None) ** 1.12
            r = np.maximum(cv2.remap(g, ((x - X0) / h - .5).astype(F), ((z - Z0) / h - .5).astype(F), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT), 0); r = r * np.where(d * np.sign(d[H // 2, W // 2]) > 0, 1, 0)[..., None]
            if y >= 0: r = r * hole
            c = c * (1 - np.minimum(r[..., 3:], 1)) + r
        tot = tot + c * wt
    d = MI[2, 0] * px + MI[2, 1] * py + MI[2, 2]; z = (MI[1, 0] * px + MI[1, 1] * py + MI[1, 2]) / d; fade = c_((3.6 - z) / 1.3)[..., None]; fade = fade * c_(np.minimum(np.minimum(u, W - u) / (.15 * w0 * s), 1))[..., None]; tot = tot * fade.astype(F)      # 위쪽은 원래 있던 연기 기둥으로 이어진다
    o = firecut.out(tot, C).astype(F) / 255; hl = cv2.resize(hole[..., 0], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]; im = img[y0:y1, x0:x1].astype(F) / 255; zz = cv2.resize(z.astype(F), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if K_ in ('orbit', 'follow', 'feed'):      # 화면에 붙은 표시(A 동그라미 · 이름표 선)는 불 앞에 그대로 둔다
        b, g_, r_ = img[y0:y1, x0:x1].astype(int).transpose(2, 0, 1); m = np.zeros(hl.shape[:2], np.uint8)
        if K_ == 'orbit':
            fb, fg, fr = img.astype(int).transpose(2, 0, 1); q = ((abs(fr - 255) < 14) & (abs(fg - 107) < 14) & (abs(fb - 34) < 22)).astype(np.uint8); q[:, 1300:] = 0; q[:200] = 0; q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); ct, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); ct = [a_ for a_ in ct if cv2.contourArea(a_) > 9000]
            if not ct and (80 < f < 96 or 461 < f < 477):      # A 표시가 흐려지며 나타나고 사라지는 동안: 벽에 붙은 자리로 짚는다
                p_ = M @ F([4.0, -.6 if f < 300 else -.77, 1]); full = np.zeros(img.shape[:2], np.uint8); cv2.circle(full, (round(p_[0] / p_[2]), round(p_[1] / p_[2])), 93, float(255 * c_((96 - f) / 5 if f < 300 else (f - 461) / 4)), -1, cv2.LINE_AA); m = full[y0:y1, x0:x1]
            if ct: (cx, cy), rr = cv2.minEnclosingCircle(max(ct, key=cv2.contourArea)); full = np.zeros(img.shape[:2], np.uint8); cv2.circle(full, (round(cx), round(cy)), round(rr) + 5, 255, -1, cv2.LINE_AA); m = full[y0:y1, x0:x1]
        elif K_ == 'feed':      # 방면 이름 · 「구조대상자 1명」 · 나침반은 불 앞에
            full = np.zeros(img.shape[:2], np.uint8); cv2.rectangle(full, (14, 12), (172, 82), 255, -1); cv2.circle(full, (566, 357), 64, 255, -1); q = img[340:430, :290].astype(int); full[340:430, :290] = cv2.morphologyEx(((abs(q[..., 2] - 226) < 24) & (abs(q[..., 1] - 88) < 26) & (q[..., 0] < 60)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)) * 255
            if full[380, 20:270].mean() > 60: cv2.rectangle(full, (15, 356), (274, 418), 255, -1)
            m = full[y0:y1, x0:x1]
        elif f >= 336:
            e = Q - F([(304, 353), (388, 363), (392, 417), (310, 411)]); ex, ey = e.mean(0); cx, cy = 361 + ex - x0, 389 + ey - y0; t = c_((f - 336) / 10) * 255; cv2.circle(m, (round(cx), round(cy)), 10, t, -1, cv2.LINE_AA); cv2.line(m, (round(cx), round(cy)), (m.shape[1], round(cy)), t, 4); cv2.rectangle(m, (round(cx + 90), round(cy - 32)), (m.shape[1], round(cy + 32)), t, -1)
        m = m.astype(F)[..., None] / 255
    else: m = 0
    dark = F([.045, .055, .085]) + c_(1 - zz / HZ)[..., None] * F([.03, .12, .34]); base = im * (1 - hl * .93) + dark * hl * .93      # 옛 불을 지우고 그을린 방 안으로
    xx = cv2.resize(((MI[0, 0] * px + MI[0, 1] * py + MI[0, 2]) / d).astype(F), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); up = HZ * (.60 if K_ == 'size' else .53); vz = (zz - HZ) / up; ok = c_((cv2.resize((d * np.sign(d[H // 2, W // 2])).astype(F), (x1 - x0, y1 - y0)) > 0).astype(F))      # 창 위 검은 틈 → 그을린 벽
    hs = c_((vz + .06) / .06) * c_((1 - vz) / .05) * ok; wk = .87 if K_ == 'feed' else 1.05; wl = c_((wk * HX - abs(xx)) / (.05 * HX)) * hs; so = c_(1 - (abs(xx) - (wk - .05) * HX) / (.35 * HX)) * hs * .5; tone = (F([.20, .19, .24]) + c_(vz)[..., None] * F([.16, .15, .20])) * (.94 + .06 * np.sin(xx * 9)[..., None]); base = base * (1 - so[..., None] * .8) * (1 - wl[..., None]) + tone * wl[..., None]
    q = base * (1 - o[..., 3:]) + o[..., :3] * o[..., 3:]; q = q * (1 - m) + im * m; a = img.copy(); a[y0:y1, x0:x1] = (c_(q) * 255).round().astype(np.uint8); return f, a
if __name__ == '__main__':
    K_, D_, V, O = sys.argv[1:5]; firecut.SS = 4 if K_ == 'feed' else firecut.SS; firecut.L_ = sorted(glob.glob(D_ + '/f*.npz')); os.makedirs(O, exist_ok=True); Q = quads(K_); N = [int(v) for v in sys.argv[5:]] or sorted(Q); v = cv2.VideoCapture(V); J = []
    def it():
        i = 0; S = set(N)
        while True:
            ok, a = v.read()
            if not ok: return
            if i in S and i in Q: yield (i, a, Q[i])
            i += 1
    with ProcessPoolExecutor(int(os.environ.get('P', 3))) as e:
        B = []
        for a in it():
            B.append(e.submit(one, a))
            if len(B) >= 12:
                f, a = B.pop(0).result()
                if a is not None: cv2.imwrite('%s/%05d.png' % (O, f), a)
        for b in B:
            f, a = b.result()
            if a is not None: cv2.imwrite('%s/%05d.png' % (O, f), a)
