"""16 · 17쪽 출동 영상 묶기: 낱장(town_street · town_arrive) + 하늘 연기(town_plume) + 운전석 그림 → mp4.
python town_cut.py <wide|desc|pov1|pov2|radio|arrive> [still 장번호 …]     24장/초 · 반복 구간은 loopAt 부터"""
import sys, os, json, math, subprocess; import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import town_post as T
S = '/tmp/claude-0/s/181949613437/scratchpad/'; F = S + os.environ.get('FDIR', 'c16/fr/'); A = S + os.environ.get('ADIR', 'c16/ar/'); cv2.setNumThreads(1)
_P = {}
def pl(n):
    if n not in _P:
        if len(_P) > 8: _P.pop(next(iter(_P)))
        _P[n] = T.load(S + 'c16/pl/pl_%04d.png' % n)
    return _P[n]
def at(s):      # 걸음 s 의 연기(두 걸음 간격 그림 사이를 잇는다)
    s = min(348, max(206, s)); a = int(s // 2 * 2); u = (s - a) / 2; return pl(a) if u < .02 or a >= 348 else pl(a) * (1 - u) + pl(a + 2) * u
def blend(p, q, k):      # 두 연기를 바꿔 갈 때 가장자리가 비쳐 겹치지 않게: 윤곽은 두 모양의 사이로 옮겨 가고 속만 섞는다
    sd = lambda a: (lambda m: cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - m, cv2.DIST_L2, 5))((a > .5).astype(np.uint8))
    A, B = p[..., 3], q[..., 3]; s = sd(A) * k + sd(B) * (1 - k); e = np.clip(s / 5 + .5, 0, 1); c = A * k + B * (1 - k); df = cv2.GaussianBlur(cv2.dilate(np.clip((np.abs(A - B) - .25) / .35, 0, 1), np.ones((17, 17), np.uint8)), (0, 0), 4); al = c * (1 - df) + e * np.maximum(A, B) * df
    col = (p[..., :3] * k + q[..., :3] * (1 - k)) / np.maximum(c, 1e-3)[..., None]; return np.dstack([np.where(c[..., None] > .004, col, 0) * al[..., None], al])
def loop(f, L=144, X=36, r=.4, s0=276):      # 이음매 없는 연기 반복
    f %= L; p = at(s0 + r * f)
    if f < X: k = f / X; k = k * k * (3 - 2 * k); p = blend(p, at(s0 + r * (f + L)), k)
    return p
def up(o, W, H): o = cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(o, 1.45, cv2.GaussianBlur(o, (0, 0), 1.2), -.45, 0).astype(np.float32)      # RGB
def town(k, f, W, H, sm, g=1.0, base=(150, 10, 0)): return up(T.comp(F + '%s_%04d.png' % (k, f), sm, g, base)[0], W, H)
# 운전석: 초록 창을 뚫고 계기판 바늘을 달리는 값으로
def cab():
    a = cv2.imread(S + 'c16/cab4/out.png').astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]; k = np.clip((g - np.maximum(r, b) - 25) / 120, 0, 1); k[628:] = 0; k = cv2.GaussianBlur(k, (0, 0), .7); g2 = np.minimum(g, np.maximum(r, b) + 6); g2[628:] = g[628:];      # 단말기 지도의 초록 공원은 창이 아니므로 그대로 둔다
    c = np.dstack([b, g2, r]); c = np.where(k[..., None] > .02, np.minimum(c, 60 * np.ones_like(c)), c)
    for cx, cy in ((227, 721), (382, 721)): y, x = np.mgrid[0:c.shape[0], 0:c.shape[1]]; d = np.hypot(x - cx, y - cy); m = cv2.dilate(((c[..., 2] > c[..., 1] + 28) & (d < 60)).astype(np.uint8), np.ones((13, 13), np.uint8)); c = cv2.inpaint(c.clip(0, 255).astype(np.uint8), m, 4, cv2.INPAINT_TELEA).astype(np.float32)
    return c[..., ::-1].copy(), k[..., None]
def needle(c, f):
    for cx, cy, an, q in ((227, 721, -28, 2.2), (382, 721, -60, 1.5)):
        b = cv2.resize(c[cy - 70:cy + 70, cx - 70:cx + 70].clip(0, 255).astype(np.uint8), None, fx=4, fy=4, interpolation=3); t = math.radians(an + q * math.sin(2 * math.pi * f / 48) + q * .5 * math.sin(2 * math.pi * f / 36 + 1)); e = (280 + int(200 * math.sin(t)), 280 - int(200 * math.cos(t))); cv2.line(b, (280, 280), e, (225, 48, 40), 11, cv2.LINE_AA); cv2.circle(b, (280, 280), 22, (42, 38, 38), -1, cv2.LINE_AA); c[cy - 70:cy + 70, cx - 70:cx + 70] = cv2.resize(b, (140, 140), interpolation=cv2.INTER_AREA)
    return c
TX0, TY0, TX1, TY1 = 600, 653, 757, 757      # 태블릿 화면
RT = np.float32([(606, 795), (682, 791), (692, 785), (694, 766), (744, 760), (752, 752), (754, 726), (790, 720)])      # 단말기 지도의 주황 길(레퍼런스 50종 17번 모양)
def tablet(c, f, mode):      # 지금 자리: 차가 달린 만큼 길을 따라가고, 되풀이 구간에서는 제자리에서 깜빡인다
    u = .16 + .0 * f if mode != 'map' else .40 + .36 * (lambda x: x * x * (3 - 2 * x))(min(1, f / 144)); L = np.r_[0, np.cumsum(np.hypot(*np.diff(RT, axis=0).T))]; s = u * L[-1]; x, y = np.interp(s, L, RT[:, 0]), np.interp(s, L, RT[:, 1])
    x0, y0 = int(x) - 30, int(y) - 30; q = cv2.resize(c[y0:y0 + 60, x0:x0 + 60], (240, 240), interpolation=cv2.INTER_CUBIC); p = (int((x - x0) * 4), int((y - y0) * 4)); w = (f % 36) / 36; h = q.copy(); cv2.circle(h, p, int(36 + 46 * w), (40, 120, 235), -1, cv2.LINE_AA); q = q * (1 - .45 * (1 - w)) + h * .45 * (1 - w)
    cv2.circle(q, p, 37, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(q, p, 26, (28, 104, 226), -1, cv2.LINE_AA); c[y0:y0 + 60, x0:x0 + 60] = cv2.resize(q, (60, 60), interpolation=cv2.INTER_AREA); return c
CB = CK = None
def inside(v, f, mode, a=1.0):
    """v = 1456×1080 바깥(창 자리에 맞춤), a = 운전석이 나타나는 정도(들어가는 순간 커졌다 제자리)"""
    global CB, CK
    if CB is None: CB, CK = cab()
    c = tablet(needle(CB.copy(), f), f, mode); k = CK; w = 2 * math.pi * f / 144; z = 1 + .22 * (1 - a) ** 1.5; M = np.float32([[z, 0, 728 * (1 - z) + 1.2 * math.sin(3 * w)], [0, z, 560 * (1 - z) + 1.6 * math.sin(5 * w)]])
    c = cv2.warpAffine(c, M, (1456, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); k = cv2.warpAffine(k, M, (1456, 1080), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]; k = 1 - (1 - k) * a; return v * k + c * (1 - k)
def unstrip(o, k, y0):      # 차 안으로 들어가며 주황 길 띠를 서서히 지운다(운전석에서는 안 보이므로)
    if k <= 0: return o
    y0 = int(y0) - 40; s = o[y0:]; m = ((s[..., 0] > 185) & (s[..., 1] > 60) & (s[..., 0] - s[..., 2] > 70) & (s[..., 0] - s[..., 1] > 40)).astype(np.uint8); m[:, :560] = 0; m[:, 900:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((61, 31), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return o
    b = (lb == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); b = cv2.dilate(b, np.ones((9, 13), np.uint8)); fill = s.copy()
    for y in np.where(b.any(1))[0]:
        x = np.where(b[y])[0]; l, r_ = max(x[0] - 1, 0), min(x[-1] + 1, s.shape[1] - 1); L_, R_ = s[y, max(0, l - 8):l + 1].mean(0), s[y, r_:r_ + 9].mean(0); u = ((np.arange(l, r_ + 1) - l) / (r_ - l))[:, None]; fill[y, l:r_ + 1] = L_ * (1 - u) + R_ * u
    fill = cv2.GaussianBlur(fill, (0, 0), 3); w = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 2)[..., None] * k; o = o.copy(); o[y0:] = s * (1 - w) + fill * w; return o
def pane(f, sm, g): o = np.zeros((1080, 1456, 3), np.float32); o[:620] = town('pov', f % 144, 1456, 620, sm, g); return o
def waves(o, f, x, y):      # 지휘차에서 뒤차로 퍼지는 무전 물결
    L_ = np.zeros(o.shape[:2], np.float32)
    for i in range(3):
        u = ((f / 48 + i / 3) % 1); r = 30 + 330 * u; t = np.zeros(o.shape[:2], np.uint8); cv2.ellipse(t, (int(x), int(y)), (int(r), int(r * .62)), 0, -62, 22, 255, 9, cv2.LINE_AA); L_ = np.maximum(L_, t / 255. * min(1, u * 5) * (1 - u) ** .8)
    L_ = L_[..., None]; return o * (1 - L_ * .9) + np.float32((255, 150, 64)) * L_ * .9
# 도착: 불 장면 × (차 장면 ÷ 차 없는 장면)
_V = {}
def im(p): return cv2.imread(p)[..., ::-1].astype(np.float32)
def vol(t):
    a = int(t // 2 * 2); r = []
    for n in (a, min(142, a + 2)):
        if n not in _V: 
            if len(_V) > 6: _V.pop(next(iter(_V)))
            _V[n] = im(A + 'vol_%04d.png' % n)
        r.append(_V[n])
    u = (t - a) / 2; return r[0] * (1 - u) + r[1] * u
TH = None
def thin(v):      # 지붕 위 연기를 공장 한 동 화재만큼만 남긴다: 불난 자리에서 한 줄기로 올라가 오른쪽으로 눕고, 위로 갈수록 옅다
    global TH
    if TH is None:
        p = im(A + 'plain_0000.png'); h, w = p.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); x = x * 1456 / w; y = y * 1080 / h; u = np.clip((500 - y) / 470, 0, 1); n = cv2.remap(T.NZ, x % 1023, (y * .8) % 511, cv2.INTER_LINEAR) - .5; d = np.abs(x + 90 * n - (800 + 95 * u + 60 * u * u)) / (62 + 95 * u); k = np.clip(1.5 - d, 0, 1); k = k * k * (3 - 2 * k) * (.95 - .62 * u) * np.clip((y + 60 * n - 70) / 170, 0, 1)
        TH = (p, np.maximum(cv2.GaussianBlur(k, (0, 0), 3), np.clip((y - 505) / 30, 0, 1))[..., None])
    p, k = TH; return v * k + p * (1 - k)
def arrive(f):
    P, X, S0 = 72, 26, 44; t = f % P; v = vol(S0 + t)      # 연기가 다 피어오른 44~142 걸음만 쓴다(처음 걸음은 연기가 작아 되풀이할 때마다 줄어 보였다)
    if t < X and f >= P: k = t / X; k = k * k * (3 - 2 * k); v = v * k + vol(S0 + t + P) * (1 - k)
    v = thin(v)
    c = f if f < 120 else 120 + (f - 120) % 24; c_ = im(A + 'car_%04d.png' % c); p = im(A + 'plain_0000.png'); m = cv2.GaussianBlur(cv2.imread(A + 'car_%04d_m.png' % c, 0).astype(np.float32) / 255, (0, 0), .8)[..., None]; r = cv2.GaussianBlur((c_ + 6) / (p + 6), (0, 0), 1.2).clip(.35, 2.6); o = v * r * (1 - m) + c_ * m
    o = up(T.grade(o), 1456, 1080); z = 1 + .05 * min(1, f / 110) * (2 - min(1, f / 110)); M = np.float32([[z, 0, 860 * (1 - z)], [0, z, 560 * (1 - z)]]); return cv2.warpAffine(o, M, (1456, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
WB = dict(g=.36, base=(95, 14, -8))
def frame(n, f):
    if n == 'wide':      # 왼쪽은 장 바탕색(#0B1121)으로 풀린다(글 자리)
        o = town('wide', f % 144, 1670, 940, loop(f), **WB); k = np.clip((np.arange(1670) - 60) / 400, 0, 1); k = (k * k * (3 - 2 * k))[None, :, None]; return o * k + np.float32([11, 17, 33]) * (1 - k) + np.random.RandomState(f).uniform(-.5, .5, o.shape[:2] + (1,)) * (1 - k)
    if n == 'desc': u = min(1, max(0, f / 84)); u = u * u * (3 - 2 * u); return town('desc', f if f < 228 else f - 144, 1456, 1080, loop(f), .36 + .2 * u, tuple(a + (b - a) * u for a, b in zip((95, 14, -8), (150, 10, 0))))
    if n == 'pov1':      # 지휘차 지붕을 넘어 차 안으로 → 달리는 운전석
        if f < 34:
            o = town("swoop", f, 1456, 1080, loop(f + 84), .56); o = unstrip(o, min(1, max(0, (f - 16) / 17)), o.shape[0] * .383 + 40); a = min(1, max(0, (f - 22) / 12)); return inside(o, f, 'card', a * a * (3 - 2 * a)) if a > 0 else o
        if f < 60:      # 막 들어온 1초는 카메라가 미끄러져 오는 낱장(GLIDE)
            o = np.zeros((1080, 1456, 3), np.float32); o[:620] = up(T.comp(S + 'c16/gl/pov_%04d.png' % (f - 34), loop(f + 84), .56, (150, 10, 0))[0], 1456, 620); return inside(o, f - 34, 'card')
        return inside(pane(f - 34, loop(f + 84), .56), f - 34, 'card')
    if n == 'pov2': u = min(1, f / 130); u = u * u * (3 - 2 * u); return inside(pane(f, loop(f + 118), .56 + .3 * u), f, 'map')      # 6초 동안 연기가 가까워진다
    if n == 'radio':
        o = town('radio', f % 144, 1456, 1080, None); J = json.load(open(F + 'radio_%04d.json' % (f % 144))); p = J['L']['지휘차']; return waves(o, f, p[0] * 1456, (1 - p[1]) * 1080 + 20)
    return arrive(f)
LEN = dict(wide=145, desc=228, pov1=204, pov2=288, radio=145, arrive=264)      # wide · radio 는 마지막에 0번을 한 장 더(되풀이가 1번 장부터라)
if __name__ == '__main__':
    n = sys.argv[1]; D = S + 'c16/out_' + n; os.makedirs(D, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'still':
        for f in map(int, sys.argv[3:]): cv2.imwrite('%s/s_%04d.png' % (D, f), frame(n, f)[..., ::-1].clip(0, 255).astype(np.uint8))
        sys.exit()
    k, K = map(int, sys.argv[2].split('/')) if len(sys.argv) > 2 else (0, 1)
    for f in range(LEN[n] * k // K, LEN[n] * (k + 1) // K): cv2.imwrite('%s/%04d.jpg' % (D, f), frame(n, f)[..., ::-1].clip(0, 255).astype(np.uint8), [1, 97])
