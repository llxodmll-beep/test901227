"""15쪽 6판 연출 효과(2026-12-31 사용자 요청 「연출효과를 더 넣어서 기가막히게」). 근거: 레퍼런스 022(파고들기 · 지시선 · 빠르게-멈춤) · 001/051(카메라)."""
import math, numpy as np, cv2
import op_drone as D
F = np.float32; W, H, E = 1920, 1080, D.E
class _L:      # op_film 이 이 파일을 부르므로 늦게 읽는다
    def __getattr__(s, k): import op_film; return getattr(op_film, k)
A = _L(); glow = lambda *a: A.glow(*a); over = lambda *a, **k: A.over(*a, **k)
from PIL import Image, ImageDraw
SL = (14.3, 16.9)      # 느려지는 구간: 고립된 두 사람을 읽는 동안
def tau(t):      # 화면 속 시간: 느려지는 구간에서는 40 % 빠르기
    n = 60; x = np.linspace(8., t, n) if t > 8 else np.array([t]); w = np.array([E(q, SL[0] - .4, SL[0]) * (1 - E(q, SL[1], SL[1] + .4)) for q in x]); return t - (.60 * float(w.mean()) * (t - 8.) if t > 8 else 0)
def f4s(k, free=False):      # 불 낱장 사이를 이어 느릴 때도 끊기지 않게
    i = int(math.floor(k)); u = k - i; return A.f4(i, free) if u < .04 or not SLOW[0] else A.f4(i, free) * (1 - u) + A.f4(i + 1, free) * u
SLOW = [False]
def zoomblur(I, c, s, bl, n=10):
    """점 c 를 중심으로 s 배 키우고, bl 만큼 바깥으로 번지게(파고드는 느낌)"""
    o = 0
    for i in range(n if bl > .003 else 1): k = s * (1 + bl * i / n); M = np.float64([[k, 0, c[0] * (1 - k)], [0, k, c[1] * (1 - k)]]); o = o + cv2.warpAffine(F(I), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return o / (n if bl > .003 else 1)
yy, xx = np.mgrid[0:H, 0:W].astype(F)
def speed(I, c, a):
    """달리는 느낌: 소실점에서 멀수록 바깥으로 번진다"""
    if a < .002: return I
    b = zoomblur(I, c, 1., a, 8); m = np.clip(np.hypot((xx - c[0]) / W, (yy - c[1]) / H) * 1.7 - .42, 0, 1)[..., None]; return I * (1 - m) + b * m
def shake(I, t, t0, a, d=1.1):
    if not t0 <= t < t0 + d * 2: return I
    q = t - t0; k = a * math.exp(-q * 3.2 / d); return cv2.warpAffine(F(I), np.float64([[1.012, 0, k * math.sin(q * 47) - .006 * W], [0, 1.012, k * math.cos(q * 39) - .006 * H]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) if k > .3 else I
def burst(q, up=.10, hold=.25, dn=.9):      # 확 터졌다가 잦아드는 세기(0~1)
    return 0. if q < 0 else q / up if q < up else 1. if q < up + hold else math.exp(-(q - up - hold) / dn * 3.)
def lit(I, c, r, a, col=(.05, .34, .95)):      # 불길이 번쩍할 때 둘레가 환해진다
    if a > .01: g = np.exp(-(((xx - c[0]) / r) ** 2 + ((yy - c[1]) / r) ** 2))[..., None] * a; J = I * (1 + .30 * g) + F(col) * 62 * g; J = np.where(J > 205, 205 + 50 * (1 - np.exp(-(J - 205) / 50)), J); I = J
    return I
def spark(I, x, y, dx, dy, r, a):      # 튀는 불티: 날아가는 쪽으로 짧은 꼬리
    for k in range(4): glow(I, x - dx * k * .3, y - dy * k * .3, r * (1 - .16 * k), (.10, .52, 1.), a * (1 - .24 * k))
def fireball(I, t, q, x, y, m):
    """지붕이 뚫리며 솟는 불기둥: q = 터진 뒤 지난 초, m = 1 m(점)"""
    b = burst(q, .12, .35, 1.5)
    if b < .02: return I
    I = lit(I, (x, y - 6 * m), 24 * m, b * .55); rise = 19 * (1 - math.exp(-q * 1.7))
    for i, (dx, dy, s, k0) in enumerate(((0, 0, 1.5, 0), (-2.6, -.2, 1.05, 41), (2.8, -.1, 1.1, 83), (-.8, -.55, 1.25, 17), (1.2, -.85, 1.0, 59), (.2, -1.15, .8, 101))):
        al = min(1., b * 1.25) * (1 if dy > -.5 else max(0, 1 - q / 1.6)); f = A.f4(int(t * 27 + k0), True); hh, ww = f.shape[:2]; w_, h_ = 27 * s * m * (.55 + .45 * b), 30 * s * m * (.45 + .55 * b); X, Y = x + dx * m * 1.7, y + 1.2 * m + dy * rise * m; over(I, f, np.float64([[w_ / ww, 0, X - w_ * .474], [0, h_ / hh, Y - h_ * .917]]), dim=F([.72, .90, 1.0]), al=al)
    glow(I, x, y - 7 * m, 8 * m, (.03, .26, .8), .35 * b); R = np.random.RandomState(9)
    for i in range(70):      # 튀는 불티
        a, v_, c, s = R.rand(4); an = -math.pi / 2 + (a - .5) * 2.0; d = (6 + 20 * v_) * m * (1 - math.exp(-q * 1.5)); X, Y = x + math.cos(an) * d, y - 2 * m + math.sin(an) * d + 4.5 * m * q * q * .55; spark(I, X, Y, math.cos(an) * d * .05, math.sin(an) * d * .05, max(1., .10 * (.5 + s) * m), min(1, b * 2) * (.5 + .5 * c))
    return I
def callout(I, L, t):
    """지시선: 점 → 꺾은 선이 그어지고 → 이름판. L = [(가리킬 점, 이름판 가운데, 글, 색, 시작, 끝)]"""
    f = D.FT(40); im = None
    for p, q, s, c, a, b in L:
        k = E(t, a, a + .55); o = 1 - E(t, b - .3, b)
        if k <= 0 or o <= 0: continue
        if im is None: im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        l = f.getlength(s) / 2 + 26; q = (min(q[0], 1222 - l), q[1]); e = (q[0] - l if q[0] > p[0] else q[0] + l, q[1]); mid = (e[0] - (70 if q[0] > p[0] else -70), q[1]); P = [p, mid, e]; n1 = math.hypot(mid[0] - p[0], mid[1] - p[1]); n2 = abs(e[0] - mid[0]); g = k * (n1 + n2); A_ = int(255 * o); r = 11 + 5 * (1 - k)
        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), outline=(255, 255, 255, A_), width=4); d.ellipse((p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4), fill=(255, 255, 255, A_)); u = min(1, g / n1); m1 = (p[0] + (mid[0] - p[0]) * u, p[1] + (mid[1] - p[1]) * u); d.line((p, m1), fill=(255, 255, 255, A_), width=5)
        if g > n1: u = (g - n1) / n2; d.line((mid, (mid[0] + (e[0] - mid[0]) * u, mid[1])), fill=(255, 255, 255, A_), width=5)
        w = E(t, a + .45, a + .85)
        if w > 0: x0, x1 = (e[0], e[0] + 2 * l * w) if q[0] > p[0] else (e[0] - 2 * l * w, e[0]); d.rounded_rectangle((x0, q[1] - 34, x1, q[1] + 32), 8, fill=(*c, int(245 * o))); w > .9 and d.text((q[0], q[1] - 2), s, font=f, fill=(255, 255, 255, int(A_ * (w - .9) / .1)), anchor='mm')
    if im is None: return I
    m = np.asarray(im, F); a = m[..., 3:] / 255; return I * (1 - a) + m[..., 2::-1] * a
def pmask(v, P, blur=.8):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.clip([[c * 16 for c in v(*p)] for p in P], -3e5, 3e5))], 255, cv2.LINE_AA, 4); return F(m) / 255
def shift(I, dy): return cv2.warpAffine(F(I), np.float64([[1, 0, 0], [0, 1, dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
RF = [(-.6, .6, 7.05), (44.6, .6, 7.05), (44.6, -10, 9.85), (44.6, -20.6, 7.05), (-.6, -20.6, 7.05), (-.6, -10, 9.85)]      # 지붕 둘레(세계 m)
def explode(v, I0, I1, op, S):
    """지붕이 뚜껑처럼 통째로 들리고 앞벽 · 옆벽이 땅으로 내려앉아 안이 드러난다. I0 = 닫힌 공장, I1 = 안"""
    e = lambda x: x * x * (3 - 2 * x); cl = lambda x: min(1, max(0, x)); up = 22 * cl(op / .85) ** 2.2; dn = 7.2 * e(cl((op - .18) / .60)); cp = D.cp; px = up * cp * S
    body = pmask(v, [(-.8, 1., 0), (44.8, 1., 0), (44.8, 0, 7.2), (44.8, -21, 0), (44.8, -21, 7.2), (-.8, -21, 7.2), (-.8, -10, 9.9), (-.8, 0, 7.2), (-.8, -21, 0)]); hull = np.zeros((H, W), np.uint8)
    P = np.array([v(*p) for p in ((-.8, 1., 0), (44.8, 1., 0), (44.8, -21, 0), (44.8, -21, 7.2), (44.8, -10, 9.9), (-.8, -10, 9.9), (-.8, -21, 7.2), (-.8, -21, 0))]); hu = cv2.convexHull(F(np.clip(P, -2e4, 2e4))); cv2.fillPoly(hull, [np.int32(hu * 16)], 255, cv2.LINE_AA, 4); M = np.maximum(cv2.GaussianBlur(F(hull) / 255, (0, 0), 1.2), cl((op - .55) / .45))[..., None]; O = I0 * (1 - M) + I1 * M
    # 벽: 그림을 아래로 내리며 땅 높이에서 자른다
    if dn < 7.1:
        J = shift(I0, dn * cp * S)
        for Q in ([(0, -20, 0), (0, 0, 0), (0, 0, 7.2 - dn), (0, -10, 9.8 - dn), (0, -20, 7.2 - dn)], [(0, .05, 0), (44, .05, 0), (44, .05, 7.2 - dn), (0, .05, 7.2 - dn)]): m = pmask(v, Q)[..., None]; O = O * (1 - m) + J * m
        m = pmask(v, [(0, .05, 7.2 - dn), (44, .05, 7.2 - dn), (44, -.25, 7.2 - dn), (0, -.25, 7.2 - dn)])[..., None] * cl(dn * 2); O = O * (1 - m) + F([120, 150, 178]) * m      # 잘린 벽의 두께
    # 지붕: 두께 있는 판이 떠오른다. 밑면은 불빛을 받는다
    al = 1 - e(cl((op - .62) / .30))
    if al > 0:
        sh = pmask(v, [(a, b, 0) for a, b, _ in RF]); O = O * (1 - (.38 * al * cl(up / 3) * cv2.GaussianBlur(sh, (0, 0), max(1, .12 * px + 1)))[..., None]) if up > .05 else O; r = pmask(v, RF); T = F([[1, 0, 0], [0, 1, 0]]); lift = lambda q, d: cv2.warpAffine(q, np.float64([[1, 0, 0], [0, 1, -d]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        th = .55 * cp * S * cl(up / .6)
        if th > .5:
            ed = np.zeros((H, W), F)
            for d in np.linspace(0, th, max(2, int(th / 3) + 2)): ed = np.maximum(ed, lift(r, px - d))
            g = cv2.GaussianBlur(ed, (0, 0), 14)[..., None] * .35 * al * cl(up / 2); O = O + F([10, 80, 190]) * g * .6; O = O * (1 - ed[..., None] * al) + F([52, 74, 118]) * ed[..., None] * al
        rr = lift(r, px)[..., None] * al; Tq = lift(F(I0) * r[..., None], px); O = O * (1 - rr) + Tq * al
    return O
def chip(d, x, y, s, a, k=1.):
    f = D.FT(int(32 * k)); l = f.getlength(s) / 2 + 20 * k; h = 25 * k; d.rounded_rectangle((x - l, y - h, x + l, y + h), 8, fill=(248, 248, 246, int(250 * a)), outline=(222, 92, 24, int(255 * a)), width=4); d.text((x, y - 2), s, font=f, fill=(186, 62, 12, int(255 * a)), anchor='mm')
