"""운전실에서 본 출동 길 — 3판(2026-12-27 사용자 요청: "출동 달리는 길 디테일 살려주고 주변 주차 차량이 너무비슷해 트럭이랑 등등 다르게 … 자연스럽게 계속 돌려봐서").
r3_pov.py(그림 한 장을 길 · 벽 · 하늘로 나눠 달리기)를 바탕으로
 ① 주차 차량 8종(1톤 화물차 · 탑차 · 택시 · 승합차 · SUV · 승용차 · 해치백 2)을 town/cars3d.py 가 거리마다 다른 각도로 뽑은 조각으로 세우고, 바퀴 밑 그림자를 넣는다
 ② 네 칸 길이가 정확히 이어져 첫 장과 끝 장이 같다(고개를 홱 돌려 이어 붙이던 자리를 없앰)
 ③ 길바닥: 횡단보도 · 정지선 · 맨홀 · 덧씌운 아스팔트 · 가로등 불빛, 앞쪽 하늘에 피어오르는 연기와 붉은 기운
쓰는 법: CARDIR=<cars3d 결과 폴더> python3 tools/firstin-deck/cut/r24_pov.py [test 그림이름 | povgo | povarr]"""
import os, sys, json; _a = sys.argv; sys.argv = ['x']; __file__ = os.path.abspath(__file__)
src = open(os.path.join(os.path.dirname(__file__), 'r3_pov.py'), encoding='utf-8').read(); exec(src[:src.index("if __name__ == '__main__':")]); sys.argv = _a
CD = os.environ['CARDIR'] + '/'; HG = H - VP['pov1'][1]; PER = 4 * LEN; N1 = 320; V = PER / N1
LENS_ = dict(cargo=1.28, boxt=1.46, taxi=1.18, van=1.28, suv=1.18, sedan=1.18, hatch=1.05, kei=1.05); LEFT = ('boxt', 'hatch', 'van', 'kei')
SP = {}
def paste(o, a, x, y, s, hz=0., ew=1.):
    """차 조각(8비트 BGRA)을 화면에 걸치는 만큼만 계산해 얹는다. hz = 멀수록 섞이는 저녁 빛, ew = 멀리서 서서히 나타남"""
    X0, Y0 = max(0, int(x)), max(0, int(y)); X1, Y1 = min(W, int(x + a.shape[1] * s) + 2), min(o.shape[0], int(y + a.shape[0] * s) + 2)
    if X1 - X0 < 2 or Y1 - Y0 < 2: return o
    sx0, sy0 = max(0, int((X0 - x) / s) - 2), max(0, int((Y0 - y) / s) - 2); a = a[sy0:int((Y1 - y) / s) + 3, sx0:int((X1 - x) / s) + 3].astype(np.float32); al = a[..., 3:] / 255 * ew; c = a[..., :3] * (1 - hz) + np.float32([128, 92, 118]) * hz
    L = cv2.warpAffine(np.dstack([c * al, al]), np.float32([[s, 0, x + sx0 * s - X0], [0, s, y + sy0 * s - Y0]]), (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR); q = o[Y0:Y1, X0:X1]; o[Y0:Y1, X0:X1] = q * (1 - L[..., 3:]) + L[..., :3]; return o
BASE = dict(boxt=0, van=.10, suv=.75, hatch=.80, taxi=.85, cargo=.70, sedan=0, kei=.38)      # 차 칠의 진하기(0 = 흰 차)
def tone(a, n_=''):      # 길 그림의 또렷한 색에 맞춘다. 옆면이 저녁빛에 희뿌옇게 바래던 것을 차 칠의 진하기로 되돌린다(2026-12-27)
    c = a[..., :3]; al = a[..., 3] > 128; g = c.mean(2, keepdims=True); mx, mn = c.max(2, keepdims=True), c.min(2, keepdims=True); sat = (mx - mn) / np.maximum(mx, 1); t = BASE.get(n_, 0); k = 1.22
    if t > .3: k = np.clip(t / np.maximum(sat, .12), 1.22, 2.3); k = np.where((sat > .13) & (c[..., 2:3] >= c[..., :1] if n_ != 'suv' and n_ != 'cargo' and n_ != 'kei' else c[..., :1] >= c[..., 2:3] - 14), k, 1.22)
    elif t == 0: c = c * np.float32([1.05, 1.02, .955]); k = .92      # 흰 차가 분홍으로 물들지 않게
    c = g + (c - g) * k; c = 255 * np.clip(c / 255, 0, 1) ** 1.30; n = a.shape[0]; c = c * np.linspace(1.03, .90, n)[:, None, None]; return np.dstack([c.clip(0, 255), a[..., 3]]).astype(np.uint8)
for n in list(LENS_):
    if not os.path.exists(CD + n + '.json'): print('아직 없음', n); continue
    J = json.load(open(CD + n + '.json')); SP[n] = sorted([(f[0], f[1], f[2], f[3], f[4], tone(cv2.resize(cv2.imread(CD + '%s_%02d.png' % (n, int(k)), -1).astype(np.float32), (max(2, round(f[3])), max(2, round(f[4]))), interpolation=cv2.INTER_AREA), n) if f[3] > 30 else tone(cv2.imread(CD + '%s_%02d.png' % (n, int(k)), -1).astype(np.float32), n)) for k, f in J.items() if f], key=lambda t: t[0])
# 한 바퀴(13.6) 안의 주차 자리 — 왼쪽 · 오른쪽이 서로 엇갈리고 같은 차가 이어 나오지 않는다
PARK = [('boxt', 2.30), ('kei', 5.10), ('van', 8.45), ('hatch', 11.75), ('suv', 1.05), ('cargo', 4.35), ('taxi', 7.05), ('sedan', 10.45)]
PARK = [(n, round(z / V) * V) for n, z in PARK]      # 차 자리를 영상 한 장 간격에 맞춘다 — 모든 장이 그 거리에서 뽑은 그림을 그대로 쓴다(cars3d.py GRID=1, 2026-12-27 「주차 차량이 흔들린다」)
CROSS, HOLES, PATCH = 6.35, [(-.95, 2.9), (.72, 5.2), (-.62, 9.6), (1.15, 12.4)], [(-1.75, -.55, 3.7, 4.55), (.35, 1.7, 8.1, 8.75), (-1.2, -.3, 11.1, 12.0)]
sm = lambda a, e: np.clip(a / e + .5, 0, 1)
def ground(o, d, ox, oy, cross=True, end=1e9):
    """길바닥에 그리는 것 — l = 옆(카메라 높이 1), s = 앞으로 간 거리"""
    vx, vy = VP['pov1']; t0 = max(0, int(vy + oy + 24)); full = o; o = full[t0:]; y = gy[t0:] - np.float32(vy + oy); gx_ = gx[t0:]; g = y > 26; z = HG / np.maximum(y, 26); l = (gx_ - np.float32(vx + ox)) / np.maximum(y, 26); s = np.float32(d) + z; q = s % PER if end > 1e8 else s; ez = z * z / HG * 1.2 + .004; el = 1.2 / np.maximum(y, 26) + .004; road = sm(1.84 - np.abs(l), el) * g; k = np.zeros_like(y); w = np.zeros_like(y)
    fade = np.clip((9 - z) / 4, 0, 1)
    for a, b, s0, s1 in PATCH: k = np.maximum(k, sm(l - a, el) * sm(b - l, el) * sm(q - s0, ez) * sm(s1 - q, ez) * .20)
    seam = np.zeros_like(y)
    for a, b, s0, s1 in PATCH: seam = np.maximum(seam, sm(l - a, el) * sm(b - l, el) * sm(q - s0, ez) * sm(s1 - q, ez) * (1 - sm(l - a - .03, el) * sm(b - .03 - l, el) * sm(q - s0 - .02, ez) * sm(s1 - .02 - q, ez)) * .34)
    k = np.maximum(k, seam)
    if cross:      # 횡단보도 — 가운데 차선을 덮고 세로 줄을 긋는다
        c = sm(q - CROSS + .12, ez) * sm(CROSS + .98 - q, ez) * road * fade; base = np.float32([92, 78, 74]); o = o * (1 - c[..., None] * .92) + base * c[..., None] * .92
        st = np.clip((np.abs(((l + 1.8) % .60) - .30) * -1 + .165) / el + .5, 0, 1) * sm(q - CROSS, ez) * sm(CROSS + .80 - q, ez) * road * fade; sl = sm(q - CROSS + .62, ez) * sm(CROSS - .50 - q, ez) * sm(-l - .06, el) * road * fade * 0 + sm(q - CROSS + .62, ez) * sm(CROSS - .50 - q, ez) * sm(l - .06, el) * road * fade; w = np.maximum(st, sl) * .80
    o = o * (1 - (k * road * fade)[..., None]); wear = .90 + .10 * np.sin(l * 37 + q * 5) * np.sin(q * 61); o = o * (1 - (w * wear)[..., None]) + np.float32([214, 212, 218]) * (w * wear)[..., None]
    for lx, sz in HOLES:      # 맨홀
        r = np.hypot((l - lx) / .27, ((q - sz + PER / 2) % PER - PER / 2) / .105); er = np.maximum(el / .27, ez / .105); m = sm(1 - r, er) * road * fade; rim = m * (1 - sm(.86 - r, er)); pat = .5 + .5 * np.sign(np.sin(l * 70) * np.sin((q - sz) * 180)); o = o * (1 - m[..., None] * .55) + np.float32([62, 58, 60]) * (m * .55)[..., None]; o = o + ((pat * 13 - 5) * m * np.clip(2.6 - z, 0, 1) + rim * 26)[..., None]
    full[t0:] = o; return full
def cars_at(o, d, ox, oy, park, wrap=True):
    vx, vy = VP['pov1']; t0 = max(0, int(vy + oy + 12)); y = gy[t0:] - np.float32(vy + oy); Z = np.float32(HG) / np.maximum(y, 14); l = (gx[t0:] - np.float32(vx + ox)) / np.maximum(y, 14); L = []
    for n, s0 in park:
        for t in (range(-1, 3) if wrap else (0,)):
            zz = s0 + t * PER - d
            if -.52 < zz < 13.4: L.append((zz, n))
    for zz, n in sorted(L, reverse=True):
        if n not in SP: continue
        sd = -1 if n in LEFT else 1; a = sd * l; e = .10; sh = np.clip((a - 1.98) / .16, 0, 1) * np.clip((3.75 - a) / .2, 0, 1) * np.clip((Z - zz + .05) / (.07 + .03 * Z), 0, 1) * np.clip((zz + LENS_[n] + .05 - Z) / (.07 + .03 * Z), 0, 1) * (y > 14); o[t0:] = o[t0:] * (1 - (sh * .62)[..., None])      # 차 밑 그림자
        S_ = SP[n]; hz = float(np.clip((zz - 3.5) / 9, 0, .45)); ew = float(np.clip((13.4 - zz) / .9, 0, 1)); k = min(max(int(np.searchsorted([t[0] for t in S_], zz)), 1), len(S_) - 1); A, B = S_[k - 1], S_[k]; u = min(1, max(0, (zz - A[0]) / (B[0] - A[0])))
        if zz < 2.6 or u < .02 or u > .98: A, u = (A if u < .5 else B), 0      # 가까운 차는 모든 장을 뽑아 두었다
        sc = lambda f: (f[0] + .62) / max(zz + .62, .12) if zz < 1.2 else f[0] / zz
        if u == 0: q = sc(A); o = paste(o, A[5], vx + ox + A[1] * q, vy + oy + A[2] * q, q * A[3] / A[5].shape[1], hz, ew)
        else:      # 먼 차는 앞뒤 두 장을 같은 크기로 맞춰 서서히 섞는다(툭 바뀌지 않게)
            qa, qb = sc(A), sc(B); x0, y0 = min(A[1] * qa, B[1] * qb), min(A[2] * qa, B[2] * qb); w_, h_ = int(max((A[1] + A[3]) * qa, (B[1] + B[3]) * qb) - x0) + 3, int(max((A[2] + A[4]) * qa, (B[2] + B[4]) * qb) - y0) + 3; fx, fy = float(np.floor(vx + ox + x0)), float(np.floor(vy + oy + y0)); c = 0
            for f, q, wt in ((A, qa, 1 - u), (B, qb, u)): t = q * f[3] / f[5].shape[1]; m = f[5].astype(np.float32); al = m[..., 3:] / 255; c = c + wt * cv2.warpAffine(np.dstack([m[..., :3] * al, al]), np.float32([[t, 0, vx + ox + f[1] * q - fx], [0, t, vy + oy + f[2] * q - fy]]), (w_ + 1, h_ + 1), flags=cv2.INTER_AREA if t < .6 else cv2.INTER_LINEAR)
            X0, Y0, X1, Y1 = max(0, int(fx)), max(0, int(fy)), min(W, int(fx) + w_ + 1), min(o.shape[0], int(fy) + h_ + 1)
            if X1 - X0 > 1 and Y1 - Y0 > 1: c = c[Y0 - int(fy):Y1 - int(fy), X0 - int(fx):X1 - int(fx)] * ew; al = c[..., 3:]; c = c[..., :3] * (1 - hz) + np.float32([128, 92, 118]) * hz * al; o[Y0:Y1, X0:X1] = o[Y0:Y1, X0:X1] * (1 - al) + c
    return o
PL = frames(M + 's-smokev.webp')
def skyfx(sky, fr, n, k=1., x=.0):
    """먼 곳에서 피어오르는 연기 + 밑동의 붉은 기운(집 뒤에서 올라온다). n = 되풀이 장 수"""
    nf = len(PL); cyc = max(1, round(n / 30 * 12 / nf)); u = (fr % n) / n * cyc * nf; i = int(u); f = u - i; p, q = PL[i % nf], PL[(i + 1) % nf]; a = p * (1 - f) + q * f; al = a[..., 3:] / 255 * .95; c = a[..., :3] * .55 + np.float32([44, 26, 34]) * .45; o = sky.copy(); s = 330 * k / a.shape[0]; X, Y = VP['pov1'][0] + 148 + x, VP['pov1'][1] - 330 * k + 6
    o = over(o, np.dstack([c, al]).astype(np.float32), X, Y, s); g = np.exp(-(((gx - X - 66 * k) / (120 * k)) ** 2 + ((gy - VP['pov1'][1] + 28) / (52 * k)) ** 2)) * (.62 + .10 * np.sin(2 * np.pi * fr / n * 24) + .06 * np.sin(2 * np.pi * fr / n * 41)); return o + np.dstack([g * 18, g * 62, g * 150])
_SK = {}
def skyc(fr, n, sk, ox, oy):
    k = (fr, n, sk, ox, oy)
    if k not in _SK: _SK.clear(); _SK[k] = R((skyfx(SKY['pov1'][:HV], fr, n, sk) if sk else SKY['pov1']).astype(np.float32), gx - ox * .5, gy - oy)
    return _SK[k]
def world3(sc, d, px=0., py=0., fr=0, n=N1, park=PARK, wrap=True, sk=1., cross=True):
    ox, oy = px, py; s0 = skyc(fr, n, sk, ox, oy); i = int(d / LEN) if wrap else min(int(d / LEN), len(sc) - 1); at = lambda j: sc[j % len(sc)] if wrap else sc[j]; far = 6; hi = i + far if wrap else min(i + far, len(sc)); new = np.clip((d / LEN - i) / .6, 0, 1); new = new * new * (3 - 2 * new);      # 먼 구간을 여섯까지 잇고 맨 끝 구간은 서서히 나타나게(2.7초마다 전봇대가 툭 바뀌던 것, 2026-12-27)
    o, z, _ = layer(at(i), d - i * LEN, ox, oy, fr, s0)
    for j in range(i + 1, hi): dj = d - j * LEN; o2, _, g_ = layer(at(j), dj, ox, oy, fr, s0); seam = np.where(g_, 1.03, 1.63) - dj; w = np.clip((z - seam) / (np.where(g_, .22, .012) * np.maximum(seam, 1)), 0, 1)[..., None] * (new if j == i + far - 1 else 1); o = o * (1 - w) + o2 * w
    o = ground(o, d, ox, oy, cross=cross, end=1e9 if wrap else 1); return cars_at(o.astype(np.float32), d, ox, oy, park, wrap)
def blur3(sc, d, v, **k): q = 4 if v > .012 else 1; return sum(world3(sc, d + v * .55 * i / q, **k) for i in range(q)) / q
ROAD3 = ['pov1', 'pov1m', 'pov1', 'pov1m']
def go(fr):
    f_ = fr % N1; ph = 2 * np.pi * f_ / N1; o = blur3(ROAD3, V * f_, V, px=1.8 * np.sin(ph * 4), py=1.6 * np.sin(ph * 9) + .5 * np.sin(ph * 17), fr=f_)
    return cab(o, .47 + .025 * np.sin(ph * 3), .42 + .05 * np.sin(ph * 5), f_)
END = 2 * LEN + 1.75; TB = 96; T0 = int((END - V * TB / 2) / V); NA = T0 + TB + 36; PARKA = [(n, round(z / V) * V) for n, z in (('boxt', 2.30), ('kei', 5.10), ('suv', 1.05), ('cargo', 4.35), ('taxi', 6.75))]
def arr(fr):
    u = min(1, max(0, (fr - T0) / TB)); d = V * min(fr, T0) + V * TB * (u - u * u / 2); b = bob(fr, 1 - u); o = blur3(['pov1', 'pov1m', 'pov3'], d, V * (1 - u), px=b[0], py=b[1], fr=fr, park=PARKA, wrap=False, sk=0, cross=False); return cab(o, .47 * (1 - u) ** .9, .16 + .26 * (1 - u), fr)
if __name__ == '__main__':
    cv2.setNumThreads(1); np_ = int(os.environ.get('NP', 4))
    if 'test' in sys.argv:
        L = [('go', int(v)) if not v.startswith('a') else ('arr', int(v[1:])) for v in sys.argv[3:]]
        with mp.Pool(np_) as po: o = po.map(job, L)
        o = [cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA) for x in o]; o += [o[-1] * 0] * (-len(o) % 2); cv2.imwrite(sys.argv[2], np.vstack([np.hstack(o[i:i + 2]) for i in range(0, len(o), 2)]), [1, 90]); raise SystemExit
    for nm, fn, N in [v for v in (('povgo', 'go', N1), ('povarr', 'arr', NA)) if len(sys.argv) < 2 or v[0] in sys.argv]:
        out = (os.environ['OUTD'] + '/firstin-' if os.environ.get('OUTD') else M) + 'v-%s-f.mp4' % nm; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '3000k', '-bufsize', '6000k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        with mp.Pool(np_) as po:
            for i, f in enumerate(po.imap(job, [(fn, i) for i in range(N)], 2)):
                p.stdin.write(f.tobytes())
                if i == 0: cv2.imwrite(out[:-4] + '.jpg', f, [1, 88])
        p.stdin.close(); p.wait(); print(nm, N / FPS, '초')
