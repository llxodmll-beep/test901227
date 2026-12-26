# 걷기 12컷(2026-12-26 사용자 요청 「들것 · 구조대원처럼 전체를 자연스럽게」): 옆모습 대원(방수조 en · 구조대원 re)을 허벅지 · 정강이 · 장화 · 팔로 나눠
# 무릎과 발목이 굽는 걸음을 만든다. 띠 = [선 자세 1 + 걷는 12컷], 디딘 발은 늘 땅에 붙는다. → firstin-s-en12(-d).webp · firstin-s-re12(-d).webp · firstin-s-rerun12.webp(표지, 그림자)
import cv2, numpy as np, os, sys, math
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); OUT = sys.argv[1] if len(sys.argv) > 1 else M
q, N, PAD = 3, int(os.environ.get('N', 12)), 34      # PAD = 다리를 세우면 키가 커지는 만큼 위로 더한 여백(px)
RIG = {
 'en': dict(w=265, up=[(0, 0), (265, 0), (265, 182), (228, 182), (196, 168), (190, 166), (181, 177), (140, 184), (121, 181), (119, 170), (106, 167), (96, 161), (78, 157), (0, 152)],
   near=dict(hip=(160, 176), knee=(198, 226), ank=(238, 262),
     thigh=[(128, 188), (138, 160), (176, 160), (190, 174), (201, 187), (207, 208), (216, 218), (212, 240), (194, 248), (178, 240), (160, 218), (142, 194)],
     shin=[(206, 204), (222, 212), (238, 228), (249, 251), (238, 269), (220, 274), (204, 260), (190, 248), (182, 232), (190, 212)],
     boot=[(246, 250), (258, 268), (254, 281), (249, 285), (249, 297), (238, 303), (214, 301), (212, 288), (221, 279), (218, 268), (238, 264)]),
   far=dict(hip=(120, 172), knee=(74, 206), ank=(64, 264),
     thigh=[(94, 163), (104, 150), (128, 150), (146, 186), (118, 202), (97, 211), (90, 224), (74, 223), (50, 217), (50, 196), (60, 176), (78, 160)],
     shin=[(50, 204), (72, 194), (92, 206), (96, 214), (93, 238), (87, 264), (80, 272), (58, 269), (47, 261), (47, 240), (49, 218)],
     boot=[(45, 260), (62, 263), (82, 268), (83, 291), (62, 295), (40, 303), (18, 301), (16, 288), (24, 279), (38, 273)]),
   gait=(9, 25, 16, 44), stand=((14, 14), (-16, 12))),
 're': dict(w=213, up=[(0, 0), (213, 0), (213, 172), (141, 172), (141, 196), (126, 202), (112, 197), (107, 178), (100, 176), (84, 171), (0, 171)],
   near=dict(hip=(115, 176), knee=(79, 222), ank=(58, 266),
     thigh=[(93, 177), (104, 160), (136, 160), (141, 186), (130, 200), (107, 208), (97, 226), (89, 238), (58, 231), (61, 210), (74, 190)],
     shin=[(61, 214), (80, 206), (98, 214), (92, 236), (83, 253), (73, 278), (52, 270), (38, 261), (45, 245), (54, 230)],
     boot=[(40, 260), (70, 273), (63, 285), (61, 302), (44, 299), (28, 289), (11, 279), (11, 271), (20, 264), (34, 267)]),
   far=dict(hip=(124, 176), knee=(145, 224), ank=(171, 258),
     thigh=[(104, 160), (141, 160), (143, 195), (149, 212), (160, 219), (150, 240), (134, 240), (115, 223), (106, 208)],
     shin=[(140, 204), (150, 210), (167, 226), (185, 249), (173, 264), (160, 271), (146, 259), (129, 239), (126, 222)],
     boot=[(183, 246), (200, 264), (197, 270), (188, 279), (184, 291), (170, 298), (150, 295), (150, 284), (163, 277), (160, 268), (174, 261)]),
   gait=(2, 23, 7, 50), stand=((9, 4), (-9, 5)),
   narm=dict(sh=(124, 92), a0=23, p=[(105, 90), (112, 82), (124, 79), (136, 85), (144, 106), (154, 126), (164, 145), (167, 164), (178, 176), (172, 191), (160, 195), (151, 184), (149, 170), (137, 156), (127, 136), (116, 122), (106, 108)]),
   farm=dict(sh=(94, 98), a0=-52, p=[(76, 106), (96, 100), (92, 128), (82, 140), (56, 149), (40, 157), (26, 152), (26, 134), (40, 128), (55, 125), (72, 113)])),
}
FEET = []      # 마지막 build 의 발목 자리(가까운 발 x · y, 먼 발 x · y)
def pitch(f): return np.interp(f, [0, .08, .38, .5, .6, .75, .9, 1], [14, 0, 0, -16, -36, -14, 8, 14])
def build(k, src, run=False, talk=None, seq=None):      # seq = [(걸음 자리 0~1, 달리기 비율 0~1, 선 자세 비율 0~1), …] — 달리다 늦추고 멈추는 이어진 동작(r19_in.py)
         # talk = [(먼 팔 각도, 가까운 팔 각도, 고개 각도), …] — 선 자세로 말하는 몸짓(r17_talk.py)
    R = RIG[k]; HP = 24 if run else 0; w0 = R['w']; A = np.asarray(Image.open(M + src).convert('RGBA')).astype(np.float32); H0 = A.shape[0]
    w = w0; fr = lambda n: cv2.resize(np.dstack([A[:, w * n:w * n + w, :3] * A[:, w * n:w * n + w, 3:] / 255, A[:, w * n:w * n + w, 3:] / 255]), None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC)
    pad = lambda x: cv2.copyMakeBorder(x, PAD * q, PAD * q, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    F = fr(1).clip(0, 255); F[..., 3] = F[..., 3].clip(0, 1); H, W = F.shape[:2]
    pm = lambda p, s=1.1: cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32(np.array(p) * q)], 255), (0, 0), s * q / 3).astype(np.float32)[..., None] / 255
    white = (F[..., :3].min(2) > 205 * F[..., 3]) & (F[..., 3] > .3); ys, xs = np.mgrid[:H, :W] / q      # 팔 사이 · 용기 옆에 남은 흰 배경 조각은 비운다
    z = ((xs > 80) & (xs < 106) & (ys > 108) & (ys < 134)) if k == 'en' else ((xs > 126) & (xs < 150) & (ys > 72) & (ys < 90)) | ((xs > 145) & (xs < 170) & (ys > 135) & (ys < 150))
    hole = cv2.dilate((white & z).astype(np.uint8), np.ones((5, 5))); F0 = F.copy(); F *= (1 - cv2.GaussianBlur(hole.astype(np.float32), (0, 0), .8))[..., None]
    um = pm(R['up']); tan = np.median(F0[int((200 if k == 're' else 178) * q):int((214 if k == 're' else 190) * q), int((72 if k == 're' else 104) * q):int((86 if k == 're' else 122) * q)].reshape(-1, 4), 0); tan[3] = 1
    over = lambda b, t: t + b * (1 - t[..., 3:])
    G = F0.copy(); cov = pm(R['up'], .6); fill = np.empty_like(G); fill[:] = tan; tx = (np.random.default_rng(3).normal(0, 3, (H, W, 1))).astype(np.float32); fill[..., :3] += tx; G = G * (1 - cov) + fill * cov      # 윗옷 · 로프에 가린 허벅지 윗부분은 바지 천으로 채운다
    body = F * um
    if 'narm' in R:
        B = fr(3).clip(0, 255); B[..., 3] = B[..., 3].clip(0, 1); B = cv2.warpAffine(B, np.float32([[1, 0, 4 * q], [0, 1, -1 * q]]), (W, H)); bw = (B[..., :3].min(2) > 205 * B[..., 3]) & (B[..., 3] > .3) & z; B *= (1 - cv2.GaussianBlur(cv2.dilate(bw.astype(np.uint8), np.ones((5, 5))).astype(np.float32), (0, 0), .8))[..., None]
        am = pm([(a, b) for a, b in R['narm']['p']], 1.6); grow = cv2.dilate(am, np.ones((7, 7)))[..., None]; right = (xs > 148) & (ys > 142); B = B * (~right)[..., None]
        body = F * (1 - grow) + B * grow; body *= um; fa = pm(R['farm']['p']); lft = cv2.dilate(fa, np.ones((5, 5)))[..., None] * (xs < 82 + (ys < 118) * -4)[..., None]; body *= 1 - lft
        NA = F * pm(R['narm']['p']); FA = F * pm(R['farm']['p'])
    seg = {s: {p: (G * pm(R[s][p])) for p in ('thigh', 'shin', 'boot')} for s in ('near', 'far')}
    ang = lambda a, b: math.degrees(math.atan2(a[0] - b[0], b[1] - a[1]))      # 아래 = 0, 앞(왼쪽) = +
    def place(L, a, to, deg):      # L 의 점 a 를 to 로 옮기며 deg 만큼 앞으로 돌린다(앞 = 화면에서 시계 방향)
        m = cv2.getRotationMatrix2D((a[0] * q, (a[1] + PAD) * q), -deg, 1); m[0, 2] += (to[0] - a[0]) * q; m[1, 2] += (to[1] - a[1]) * q; return cv2.warpAffine(L, m, (W, H1), flags=cv2.INTER_LINEAR)
    LN = [9 if run else 0]
    def tilt(L): LEAN = LN[0]; m = cv2.getRotationMatrix2D((118 * q, (176 + PAD) * q), LEAN, 1); return cv2.warpAffine(L, m, (W, H1), flags=cv2.INTER_LINEAR) if LEAN else L
    def leg(s, th, fl, pt, dk):
        J = R[s]; hip = J['hip']; hx = (R['near']['hip'][0] + R['far']['hip'][0]) / 2; hip2 = (hx + (3 if s == 'far' else -3) * (1 if k == 're' else -1), hip[1]); d = lambda v, a, l: (v[0] - math.sin(math.radians(a)) * l, v[1] + math.cos(math.radians(a)) * l)
        l1, l2 = math.dist(hip, J['knee']), math.dist(J['knee'], J['ank']); kn = d(hip2, th, l1); an = d(kn, th - fl, l2)
        b0 = -22 if (k, s) == ('re', 'near') else 14 if (k, s) == ('re', 'far') else 0      # 원래 그림의 장화 기울기(앞코 들림 = -)
        o = np.zeros((H1, W, 4), np.float32); o = over(o, place(seg[s]['boot'], J['ank'], an, pt + (b0 if b0 else 0)))
        o = over(o, place(seg[s]['shin'], J['knee'], kn, th - fl - ang(J['knee'], J['ank']))); cap = np.zeros((H1, W, 4), np.float32); c = np.array(tan) * .97; c[3] = 1
        cv2.circle(cap, (int(hip2[0] * q), int((hip2[1] + 4 + PAD) * q)), int((23 if k == 'en' else 21) * q), [float(v) for v in c], -1, cv2.LINE_AA); o = over(o, cap)
        o = over(o, place(seg[s]['thigh'], hip, hip2, th - ang(hip, J['knee']))); o[..., :3] *= dk; return o, an
    body = pad(body); H1 = H + 2 * PAD * q; seg = {a: {b: pad(v) for b, v in d.items()} for a, d in seg.items()}
    if 'narm' in R: NA, FA = pad(NA), pad(FA)
    c0, amp, f0, f1 = (10, 36, 16, 78) if run else R['gait']; out = []; ax = []
    for t_, n in enumerate([v[0] % 1 * N for v in seq] if seq else range(-1, N) if talk is None else [-1] * len(talk)):
        sr, ss = seq[t_][1:] if seq else (1 if run else 0, 0); mixv = lambda x, y, u: x + (y - x) * u
        if seq: c0, amp, f0, f1 = [mixv(x, y, sr) for x, y in zip(R['gait'], (10, 36, 16, 78))]; LN[0] = 9 * sr * (1 - ss)
        o = np.zeros((H1, W, 4), np.float32); info = {}
        for s, off, dk in (('far', .5, .80), ('near', 0, 1)):
            f = (n / N + off) % 1
            if n < 0: th, fl = R['stand'][0 if s == 'near' else 1]; pt = 0
            else: th = c0 + amp * math.cos(2 * math.pi * f); fl = f0 + (f1) * math.exp(-((f - .72) / .12) ** 2) + 8 * math.exp(-((f - .13) / .08) ** 2); pt = float(pitch(f))
            if ss: S0 = R['stand'][0 if s == 'near' else 1]; th, fl, pt = mixv(th, S0[0], ss), mixv(fl, S0[1], ss), pt * (1 - ss)
            info[s] = leg(s, th, fl, pt, dk)
        a = math.cos(2 * math.pi * max(n, 0) / N) if n >= 0 else .15; a = mixv(a, .15, ss)
        if 'narm' in R: x = tilt(place(FA, R['farm']['sh'], R['farm']['sh'], -30 + mixv(24, 34, sr) * -a if talk is None else talk[t_][0])); x[..., :3] *= .85; o = over(o, x)
        lg = over(info['far'][0], info['near'][0]); low = np.where(lg[..., 3].max(1) > .5)[0].max() / q; o2 = over(o, lg) if k == 'en' else over(info['far'][0], over(o, info['near'][0])); o = o2
        o = over(o, tilt(body))
        if 'narm' in R: o = over(o, tilt(place(NA, R['narm']['sh'], R['narm']['sh'], 19 - mixv(21, 36, sr) * a if talk is None else talk[t_][1])))
        if talk is not None and talk[t_][2]:      # 고개 끄덕임: 목 아래로 갈수록 0
            yy, xx = np.mgrid[:H1, :W].astype(np.float32); u = np.clip((92 + PAD - yy / q) / 22, 0, 1); u = u * u * (3 - 2 * u); rd = math.radians(talk[t_][2]); o = cv2.remap(o, xx - u * (yy - (88 + PAD) * q) * math.sin(rd), yy + u * (xx - 122 * q) * math.sin(rd), cv2.INTER_LINEAR)
        dy = (H0 + PAD - 4) - low; o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, dy * q]]), (W, H + PAD * q)); out.append(o); ax.append((round(info['near'][1][0], 1), round(dy, 1))); FEET.append([v for q_ in ('near', 'far') for v in info[q_][1]])
    print(k, src, '디딘 발 이동(x, 몸 높이)', [(float(a), float(b)) for a, b in ax]) if '-d' not in src else None
    FEET[:-len(out)] = []
    st = np.hstack([cv2.resize(f, (w, H0 + PAD), interpolation=cv2.INTER_AREA) for f in out]); al = st[..., 3:].clip(0, 1); return np.dstack([st[..., :3] / np.maximum(al, .004), al * 255]).clip(0, 255).astype(np.uint8)
from multiprocessing import Pool
def job(j):
    k, sfx = j
    if 1:
        a = build(k, 'firstin-s-%s%s.png' % (k, sfx)); Image.fromarray(a).save(OUT + 'firstin-s-%s%d%s.webp' % (k, N, sfx), quality=92, method=4); Image.fromarray(a[:, :RIG[k]['w']]).save(OUT + 'firstin-s-%s%ds%s.webp' % (k, N, sfx), quality=92, method=4)      # s = 선 자세 한 컷
        if (k, sfx) == ('re', '-d'):
            a = build(k, 'firstin-s-re-d.png', True)      # 표지: 발밑 그림자를 더한 판
            h, W = a.shape[:2]; w = W // (N + 1); s = np.zeros((h + 12, W), np.float32); [cv2.ellipse(s, (w * i + 112, h - 4), (78, 11), 0, 0, 360, .45, -1) for i in range(N + 1)]; s = cv2.GaussianBlur(s, (0, 0), 6)
            o = Image.fromarray(np.dstack([np.full((h + 12, W), v, np.uint8) for v in (8, 10, 26)] + [(s * 255).astype(np.uint8)])); o.alpha_composite(Image.fromarray(a), (0, 0)); o.save(OUT + 'firstin-s-rerun%d.webp' % N, quality=92, method=4)

if __name__ == '__main__':
    cv2.setNumThreads(1)
    with Pool(int(os.environ.get('P', 4))) as P: P.map(job, [(k, x) for k in ('en', 're') for x in ('', '-d')])
