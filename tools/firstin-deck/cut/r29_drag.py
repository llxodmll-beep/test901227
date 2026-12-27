# 41쪽 클릭 3(2026-12-26 사용자 요청 "구조대원이 구급대원들 들것에 인계해주면 구급대원들이 이동 · 끌고나오는 모습이 다시 만들더라도 고퀄리티 실감나게"):
#   구조대원 2명이 구조용 띠를 잡고 쓰러진 사람을 문밖으로 끌고 나온다 → 빈 들것을 든 구급대원 2명이 마중 → 들어 올려 들것에 옮긴다 → 구급대원이 임시의료소로 나른다. 한 그림으로 이어진다.
#   TO=<시험 폴더> python3 r29_drag.py [초 …] → firstin-s-drag.webp(한 번) · 초를 주면 그 때만 시험 그림으로
import sys, os
_D = os.path.dirname(os.path.abspath(__file__)); _s = open(os.path.join(_D, 'r22_ladder.py'), encoding='utf-8').read(); _s = _s[:_s.index('# ── 짜임(초) ──')]
_s = _s.replace('BX, BY, BW, BH, S = 540, 290, 480, 520, 1.45', 'BX, BY, BW, BH, S = 440, 500, 520, 340, 1.6').replace('KS, KB = .525, .262', 'KS, KB = .43, .215').replace("dep = lambda y: float(np.interp(y, [660, 778], [.87, 1]))", "dep = lambda y: float(np.interp(y, [600, 740], [.86, 1]))")
__file__ = os.path.join(_D, 'r22_ladder.py'); exec(compile(_s, __file__, 'exec'))
KC = .385      # 들것 조각 크기
LEAD = float(os.environ.get('LEAD', 5.85))      # 클릭한 뒤 기다리는 시간(초) = gen.py safety 의 T3 — 안의 대원 4명이 계단으로 다 내려온 뒤 시작한다
# ── 들것: 9칸 가운데 8칸(680px). 사람 · 빈 들것으로 나눈다. 머리가 왼쪽(끌고 오는 쪽)에 오게 좌우를 뒤집는다 ──
_c = Image.open(RM + 'firstin-s-carry8.webp').convert('RGBA'); CAR = [np.asarray(_c.crop((i * 680, 0, i * 680 + 680, 394)))[..., [2, 1, 0, 3]].astype(np.float32) for i in range(8)]
G = 950 / 765.; poly = lambda pts: np.int32([(x / G * 4, y / G * 4) for x, y in pts])
def fillp(pts, blur=.6): m = np.zeros((394 * 4, 680 * 4), np.uint8); cv2.fillPoly(m, [poly(pts)], 255); return cv2.GaussianBlur(cv2.resize(m, (680, 394), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, (0, 0), blur)
MAN = [(217, 238), (232, 234), (262, 250), (300, 240), (345, 230), (436, 232), (452, 224), (560, 228), (566, 206), (582, 196), (606, 193), (630, 200), (641, 218), (640, 246), (622, 262), (596, 262), (586, 276), (574, 292), (540, 306), (480, 306), (398, 308), (250, 304), (222, 292), (214, 262)]
def man():
    a = CAR[0].copy(); m = fillp(MAN); b, g, r = a[..., 0], a[..., 1], a[..., 2]; yel = np.clip((np.minimum(r, g) - b - 62) / 30, 0, 1); yel[:, int(560 / G):] *= 0; a[..., 3] *= m * (1 - yel)
    xx = np.arange(680)[None] * G; pants = np.repeat(((xx > 258) & (xx < 444)), 394, 0)[..., None] ; hand = ((xx > 392) & (np.arange(394)[:, None] * G > 288))[..., None]; k = pants * (1 - hand); gray = a[..., :3].mean(2, keepdims=True); a[..., :3] = a[..., :3] * (1 - k) + (gray * np.float32([.46, .40, .38]) + 6) * k      # 바지를 4층 구조대상자와 같은 짙은 색으로
    return pre(a)
def empty(i):
    a = CAR[i].copy(); m = fillp([(212, 186), (560, 186), (642, 190), (643, 240), (636, 268), (630, 292), (400, 304), (212, 300)], .8); org = (a[..., 2] > a[..., 1] + 48) & (a[..., 2] > 150) & (np.arange(680)[None] * G > 610); m = np.where(org, 0, m); a[..., 3] *= 1 - m; a = pre(a)
    bd = np.zeros_like(a); t = fillp([(206, 292), (232, 284), (612, 279), (648, 288), (640, 306), (420, 312), (206, 306)], .5); col = np.float32([28, 158, 206]) - np.linspace(0, 46, 394)[:, None, None] * 0; bd[..., :3] = col * t[..., None]; bd[..., 3] = t * 255
    for x in (262, 330, 400, 470, 540, 596): q = fillp([(x - 13, 290), (x + 13, 289.5), (x + 12, 294), (x - 12, 294.5)], .4); bd[..., :3] = bd[..., :3] * (1 - q[..., None] * .8)
    return over(a, bd)
MANL = man()[:, ::-1]; EMP = [empty(i)[:, ::-1] for i in range(8)]; FUL = []
for i in range(8): e = EMP[i][:, ::-1]; FUL.append(over(e, man())[:, ::-1])
def car(o, L, x, y): return put(o, L, KC * dep(y), 680 - 330, 358, x, y)      # 들것 가운데 바닥
def lying(o, x, y, ang, sh=1., ga=0.):      # 누운 사람 — x · y = 발뒤꿈치 자리, ang = 윗몸을 든 각도
    z = KC * S * dep(y); hx, hy = 680 - 224 / G, 300 / G; r = math.radians(ang); c, s = math.cos(r), math.sin(r); B = np.float32([[c, -s], [s, c]]) * z; t = np.float32([(x - BX) * S, (y - BY) * S]) - B @ np.float32([hx, hy])
    if sh > 0: q = np.zeros(o.shape[:2], np.float32); gr = math.radians(ga); cv2.ellipse(q, (int((x - 60 * math.cos(gr) - BX) * S), int((y - 60 * math.sin(gr) + 3 - BY) * S)), (int(66 * S), int(7 * S)), ga, 0, 360, .5 * sh, -1); q = cv2.GaussianBlur(q, (0, 0), 4 * S); w = np.zeros_like(o); w[..., :3] = np.float32([26, 10, 8]) * q[..., None]; w[..., 3] = q * 255; o = over(o, w)
    return over(o, cv2.warpAffine(cv2.GaussianBlur(MANL, (0, 0), .7), np.float32([[B[0, 0], B[0, 1], t[0]], [B[1, 0], B[1, 1], t[1]]]), (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR).clip(0, 255))
def strap(o, a, b, sag=5):
    P = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * 4 * u * (1 - u)) for u in np.linspace(0, 1, 14)]; q = np.zeros(o.shape[:2], np.uint8); cv2.polylines(q, [np.int32([((x - BX) * S * 8, (y - BY) * S * 8) for x, y in P])], False, 255, int(3 * S / 1.6 + .5), cv2.LINE_AA, 3); w = np.zeros_like(o); w[..., :3] = np.float32([38, 96, 214]) * (q[..., None] / 255.); w[..., 3] = q; return over(o, w)
def turn(t, a, b):      # 0.22초 돌아서기
    u = t / .22; return (a, 1 - .32 * min(1, u * 2)) if u < .5 else (b, .70 + .30 * min(1, u * 2 - 1))
# ── 길 ──
WAY = np.float32([(930, 566), (905, 596), (872, 634), (790, 662), (672, 690)]); SG = np.r_[0, np.cumsum(np.hypot(*np.diff(WAY, axis=0).T))]
at = lambda d: (float(np.interp(d, SG, WAY[:, 0])) + min(0, 0), float(np.interp(d, SG, WAY[:, 1])))
D0, GAP = 58, 66      # 처음 나온 자리 · 앞사람과 구조대상자 머리 사이
n = int(os.environ.get('NWALK', 92)); CF = os.environ.get('DRAGCACHE', '')      # 걷는 장 수(끝까지 닿는 만큼) · 한 번 만든 걸음은 저장해 다시 쓴다
if CF and os.path.exists(CF): f1, x1, f2, hold, rest = __import__('pickle').load(open(CF, 'rb'))
else:
    f1, x1 = walk(n); f2, _ = walk(n, .52); hold = [strip(None, [g])[0][0] for g in ((20, 55, 0), (40, 78, 2), (54, 92, 4))]; rest = strip(None, [(-33, 16, 0)])[0][0]
    if CF: __import__('pickle').dump((f1, x1, f2, hold, rest), open(CF, 'wb'))
print('걸은 길', round(float(x1[-1])), '갈 길', round(float(SG[-1] - D0)))
NW = len(f1); T0 = .3; T1 = T0 + NW * MS / 1000; T2 = T1 + 1.15; T3 = T2 + 1.3; T4 = T3 + .55      # 멈춤 · 돌아섬 · 옮김 · 출발
C0, C1, C2 = (606, 806), (744, 752), (606, 806); TA = max(.2, T1 - 3.3); GO = 4.2
def scene(t):
    o = np.zeros((int(BH * S), int(BW * S), 4), np.float32); L = []
    i = int(np.clip((t - T0) * 1000 / MS, 0, NW - 1)); d = D0 + x1[i] / x1[-1] * (SG[-1] - D0); p = at(d); bob = 1.2 * math.sin(i * MS / 900 * 4 * math.pi) if T0 < t < T1 else 0
    vis = lambda q: float(np.clip((q - 30) / 26, 0, 1))
    a, b = (p[0], p[1] + 7), (p[0] + 20, p[1] - 11)      # 앞(아래) · 뒤(위) 사람
    head = at(max(0, d - 36)) if d > 36 else (WAY[0][0] + (36 - d) * .55, WAY[0][1] - (36 - d) * .5); hl = d - 36 - 118; heel = at(hl) if hl > 0 else (WAY[0][0] - hl * .55, WAY[0][1] + hl * .5)      # 끌려오는 사람: 머리가 앞, 발뒤꿈치가 길을 따라 끌린다
    ANG = lambda: math.degrees(math.atan2(heel[1] - head[1] + 26, max(20, heel[0] - head[0])))      # 윗몸을 26px 든 기울기
    if t < T0: return o
    GA = lambda: math.degrees(math.atan2(heel[1] - head[1], max(20, heel[0] - head[0])))
    def fade(fn, k): e = fn(np.zeros_like(o)); return over(o, e * k)
    if t < T1:
        o = fade(lambda z: side(z, f2[i], *b, False), vis(d + 6)); k = vis(d - 96) if d < 160 else 1; ang = float(np.clip(ANG(), -40, 30)) + bob; L_ = 128 * dep(heel[1])
        clip = np.zeros_like(o); e = lying(clip, *heel, ang, 1., GA()); lim = np.interp(d, [80, 200], [942, 1100]); e *= np.clip((lim - (np.arange(o.shape[1]) / S + BX)) / 8, 0, 1)[None, :, None]; o = over(o, e)      # 문틀 뒤에서 나온다
        ra = math.radians(ang); sx, sy = heel[0] - (L_ - 26) * math.cos(ra) - 4, heel[1] - (L_ - 26) * math.sin(ra) - 7; o = strap(o, (b[0] + 13, b[1] - 50 * dep(b[1])), (sx + 4, sy)); o = fade(lambda z: side(z, f1[i], *a, False), vis(d)); o = strap(o, (a[0] + 13, a[1] - 50 * dep(a[1])), (sx, sy + 7))
    else:
        u = E(np.clip((t - T2) / (T3 - T2), 0, 1)); g, z = turn(t - T1, 0, 1) if t < T1 + .22 else (1, 1); pose = hold[min(2, int(np.clip((t - T2) / .3, 0, 1) * 2.99))] if t < T3 else hold[1] if t < T3 + .15 else hold[0] if t < T3 + .3 else rest
        # 뒤쪽 사람은 허리 쪽으로 걸어가 함께 든다(앞쪽 사람 = 머리 · 어깨)
        kw = float(np.clip((t - T1 - .22) / .8, 0, 1)); b2 = (b[0] + 98 * kw, b[1] - 2 * kw); wj = int((t - T1 - .22) * 1000 / MS)
        o = side(o, rest if g == 0 else f2[8 + wj] if 0 < kw < 1 else pose, *b2, g == 1, z)
        if t < T2: MA = (*heel, float(np.clip(ANG(), -40, 30)) * (1 - .6 * E(np.clip((t - T1) / .5, 0, 1))), 1, GA())
        if t < T2: o = lying(o, *MA)
        o = side(o, rest if g == 0 else pose if t >= T2 else rest, a[0] - 2, a[1], g == 1, z)
        if T2 <= t < T3:      # 들어 올려 들것 위로
            tx, ty = C1[0] + 105 * dep(C1[1]), C1[1] - 47 * dep(C1[1]); hx, hy = heel[0] + (tx - heel[0]) * u, heel[1] + (ty - heel[1]) * u - 26 * math.sin(math.pi * u) * (1 - .25 * u); MA = (hx, hy, float(np.clip(ANG(), -40, 30)) * .4 * (1 - u) + 4 * math.sin(math.pi * u), 1 - u, GA() * (1 - u))
    # 들것
    if t > TA:
        if t < T1: w = E(np.clip((t - TA) / (T1 - TA - .15), 0, 1)); q = C0[0] + (C1[0] - C0[0]) * w, C0[1] + (C1[1] - C0[1]) * w; j = int((t - TA) / .085) % 8 if w < .985 else 3; o = over(o, car(np.zeros_like(o), EMP[7 - j], *q) * float(np.clip((t - TA) / .35, 0, 1)))
        elif t < T3: o = car(o, EMP[3], *C1); o = lying(o, *MA) if t >= T2 else o
        elif t < T4: o = car(o, FUL[3], *C1)
        else: s = t - T4; w = np.clip(s / GO, 0, 1); w = w * w * (3 - 2 * w) * .35 + w * .65; j = int(s / .085) % 8 if s < GO else 3; o = car(o, FUL[j], C1[0] + (C2[0] - C1[0]) * w, C1[1] + (C2[1] - C1[1]) * w)
    return o
# 배경에 서 있는 현장지휘관은 이 사람들보다 앞(화면 아래)에 있다 → 그 자리는 비워 뒤로 지나가게 한다
_g = cv2.imread(RM + 'firstin-g-rescue-n-i-c12.jpg'); _k = 2128 / 2660.; _r = (int((832 + 205) / _k), int((616 + 4) / _k), int(92 / _k), int(174 / _k)); _p = 30; _q = _g[_r[1] - _p:_r[1] + _r[3] + _p, _r[0] - _p:_r[0] + _r[2] + _p]
_m = np.zeros(_q.shape[:2], np.uint8); cv2.grabCut(_q, _m, (_p, _p, _r[2], _r[3]), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT); _m = cv2.morphologyEx(((_m == 1) | (_m == 3)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _n, _l, _st, _ = cv2.connectedComponentsWithStats(_m); _m = (_l == 1 + _st[1:, 4].argmax()).astype(np.float32)
_f = np.zeros(_g.shape[:2], np.float32); _f[_r[1] - _p:_r[1] + _r[3] + _p, _r[0] - _p:_r[0] + _r[2] + _p] = _m; HOLE = cv2.warpAffine(cv2.GaussianBlur(_f, (0, 0), .8), np.float32([[_k * S, 0, (-205 - BX) * S], [0, _k * S, (-4 - BY) * S]]), (int(BW * S), int(BH * S)), flags=cv2.INTER_AREA)[..., None]
_scene = scene; scene = lambda t: _scene(t) * (1 - HOLE)
END = T4 + GO + .4; N_ = int(END * 1000 / MS) + 1
if __name__ == '__main__':
    print('때(초)', dict(문밖=T0, 멈춤=round(T1, 2), 들어올림=round(T2, 2), 옮김=round(T3, 2), 출발=round(T4, 2), 끝=round(END, 2)), 'n', n)
    if ARGS:
        for t in ARGS: cv2.imwrite(os.environ['TO'] + '/r29_%05.2f.png' % float(t), un(scene(float(t))))
        sys.exit()
    cv2.setNumThreads(1); fr = [un(scene(i * MS / 1000)) for i in range(N_)]; im = [Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGRA2RGBA)) for f in fr]; nm = RM + 'firstin-s-drag.webp'
    im[0].save(nm, save_all=True, append_images=im[1:], duration=[int(LEAD * 1000)] + [MS] * (len(im) - 1), loop=1, quality=72, method=3, alpha_quality=84); print(im[0].size, len(im), os.path.getsize(nm) // 1024, 'KB')
