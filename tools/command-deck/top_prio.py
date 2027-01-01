"""26쪽 영상 3판의 첫 장면(2027-01-01 사용자 요청): 지붕 없는 공장을 위에서 크게 — 진압대는 방수, 구조대는 셔터를 지나 작업자에게 달려간다. 끝에서 셔터로 내려가며 run_prio.py 의 진입 장면으로 이어진다.
  그림: x6/plate(구조대를 뺀 판) · x5/tra · trb(위에서 본 달리기 네 자세).   python top_prio.py still 초 … | <몇째> <갈래 수>   (낱장 x6/o/)"""
import sys, os, cv2, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import run_prio as P; from PIL import Image, ImageDraw, ImageFont
F = np.float32; W, H = 1456, 1080; K = 1456 / 1448; TP = 6.2832; FPS = 30; TT = 6.4; XF = .40; E = P.E; NT = int(TT * FPS)
I = F(cv2.resize(cv2.imread('../x6/plate/out.png'), (1456, 1092), interpolation=cv2.INTER_LANCZOS4)); h_ = 1092; Y, X = np.mgrid[0:h_, 0:W].astype(F); B, G, R = I[..., 0], I[..., 1], I[..., 2]; bl = P.bl
reg = lambda Q, b: (lambda m: bl(m, b) if b else m)(cv2.fillPoly(np.zeros((h_, W), F), [np.int32(np.array(q) * K) for q in Q], 1.))
fire = np.clip((G - 118) / 35, 0, 1) * np.clip((R - 205) / 25, 0, 1) * np.clip((R - B - 105) / 40, 0, 1) * reg([[(905, 15), (1040, 20), (1290, 235), (1420, 632), (1150, 632), (1000, 330)], [(992, 655), (1130, 655), (1130, 738), (992, 738)], [(1160, 655), (1295, 655), (1295, 738), (1160, 738)]], 2)
MF = np.clip(bl(cv2.dilate(F(fire), np.ones((3, 3))), 2.4) * 1.5, 0, 1); f2 = bl(np.clip((G - 72) / 60, 0, 1) * np.clip((R - 185) / 40, 0, 1) * np.clip(bl(fire, 4) * 3, 0, 1), .7)[..., None]; IF = I * f2 + F([14, 48, 150]) * (1 - f2)
MS = bl(np.clip((130 - (R + G + B) / 3) / 40, 0, 1) * np.clip(1 - np.abs(R - B) / 60, 0, 1), 6) * reg([[(980, -30), (1480, -30), (1480, 190), (1330, 250), (1220, 210), (1090, 110)]], 14) * .95
A0, A1 = np.array([857, 418.]) * K, np.array([1100, 250.]) * K; D = (A1 - A0) / np.hypot(*(A1 - A0)); U = (X - A0[0]) * D[0] + (Y - A0[1]) * D[1]; V = -(X - A0[0]) * D[1] + (Y - A0[1]) * D[0]; Ln = np.hypot(*(A1 - A0)); MJ = np.clip(U / 8, 0, 1) * np.clip(1.25 - np.abs(V + .0009 * U * (Ln - U)) / (4 + .13 * np.maximum(U, 0)), 0, 1) * np.clip((Ln * 1.03 - U) / 30, 0, 1)
MR = bl(np.clip((R - B - 10) / 60, 0, 1), 3) * np.clip(reg([[(540, 110), (885, 110), (1120, 628), (290, 628)], [(540, 672), (880, 672), (880, 820), (540, 820)], [(0, 860), (390, 860), (390, 1092), (0, 1092)], [(980, 860), (1448, 860), (1448, 1092), (980, 1092)]], 4) - reg([[(690, 380), (870, 380), (870, 535), (620, 640), (610, 520)], [(400, 180), (600, 180), (600, 345), (400, 345)]], 5), 0, 1)
WALL = np.clip(reg([[(0, 629), (1448, 629), (1448, 840), (0, 840)]], 0) - reg([[(533, 668), (887, 668), (887, 845), (533, 845)]], 0), 0, 1); WALL = bl(WALL, .6)[:H, :, None]
rs = np.random.RandomState(6); STR = rs.rand(260, 5); EMB = rs.rand(46, 6)
def flow(src, m, vx, vy, n, t, j=0.):
    o = 0
    for q in (0, .5): p = (t * n / 8 + q) % 1; o = o + (1 - abs(2 * p - 1)) * cv2.remap(src, F(X - m * (vx * (p - .5) + j * np.sin(Y / 15 + t * 9))), F(Y - m * (vy * (p - .5) + j * .5 * np.sin(X / 13 - t * 7))), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o
def dot(o, x, y, r, al, c):
    q = int(r * 5) + 3; x0, y0, x1, y1 = max(0, int(x) - q), max(0, int(y) - q), min(W, int(x) + q), min(h_, int(y) + q)
    if x1 > x0 and y1 > y0: gy, gx = np.mgrid[y0:y1, x0:x1].astype(F); d = (gx - x) ** 2 + (gy - y) ** 2; o[y0:y1, x0:x1] += ((np.exp(-d / (r * r)) + .25 * np.exp(-d / (r * r * 7)))[..., None] * al) * F(c)
AR = reg([[(548, 184), (592, 184), (588, 232), (556, 236)]], 3); P.SP.update({n: P.cycle(n) for n in ('tra', 'trb')}); P.HG.update({n: float(np.ptp(np.where(P.SP[n][0][..., 3].max(1) > 128)[0])) for n in ('tra', 'trb')})
SZ = lambda y: (158 + .05 * (y - 320)) * K      # 선 키. 무릎 꿇은 진압대 · 구조대와 맞춘 크기라 안쪽으로 가도 거의 줄지 않는다
KN = F(cv2.resize(cv2.imread('../x6/kn1/out.png'), (1456, 1092), interpolation=cv2.INTER_LANCZOS4))[:H]; dk = np.uint8((bl(np.abs(KN - I[:H]).max(2), 1.2) > 20)) * np.uint8(reg([[(560, 180), (752, 180), (752, 345), (560, 345)]], 0)[:H] > .5); dk = cv2.morphologyEx(cv2.morphologyEx(dk, cv2.MORPH_CLOSE, np.ones((9, 9))), cv2.MORPH_OPEN, np.ones((3, 3))); DK = np.clip(bl(cv2.dilate(dk, np.ones((5, 5))), 1.3), 0, 1)[..., None]; TK = 3.15      # 구조대가 작업자 곁에 앉는 때
def run(t, y0, y1, xs, d):      # 깊이로 고르게 달린다
    u = np.clip((t - d) / (TK - d + .05), 0, 1); q = 1 / ((1 - u) / (y0 + 417) + u / (y1 + 417)); y = q - 417; return float(np.interp(-y, [-v[1] for v in xs], [v[0] for v in xs])), y
R1 = [(552, 665), (540, 560), (560, 450), (614, 322)]; R2 = [(585, 740), (588, 640), (632, 490), (672, 400), (704, 338)]
ft = lambda z: ImageFont.truetype('/home/user/test901227/.claude/skills/bookforge/assets/fonts/Pretendard-Bold.ttf', z)
def plate_(im, x, y, s, c, o, z=38, line=None):
    d = ImageDraw.Draw(im); f = ft(z); l = f.getlength(s) / 2 + 24; x = min(max(x, l + 16), W - l - 16)
    if line: d.line((line[0], line[1], line[0], y), fill=(255, 255, 255, int(255 * o)), width=4); d.ellipse((line[0] - 7, line[1] - 7, line[0] + 7, line[1] + 7), fill=(255, 255, 255, int(255 * o)))
    d.rounded_rectangle((x - l, y - z * .84, x + l, y + z * .84), 8, fill=(*c, int(240 * o))); d.text((x, y - 1), s, font=f, fill=(255, 255, 255, int(255 * o)), anchor='mm')
def top(t):
    o = I.copy(); q = flow(o, AR, 0, 0, 1, t); dx = (7 - 5.2 * E(t, TK - .2, TK + .2)) * np.sin(TP * 1.1 * t); o = cv2.remap(o, F(X - AR * dx * np.clip((236 * K - Y) / 45, 0, 1)), Y, cv2.INTER_LINEAR)
    q = flow(I, MS, 46, -22, 4, t, 2.5); o += (q - o) * MS[..., None]; q = flow(IF, MF, 3, -22, 13, t, 2.0) * (1 + .12 * np.sin(t * 13 + X / 60) * np.sin(t * 8))[..., None]; q[..., 1] = np.minimum(q[..., 1], .62 * q[..., 2] + 1.15 * np.maximum(q[..., 2] - 195, 0)); o += (q - o) * MF[..., None]
    q = flow(o, MJ, float(D[0]) * 34, float(D[1]) * 34, 24, t); o += (q - o) * MJ[..., None]; L = np.zeros((h_, W), np.uint8)
    for s, c, d, e, h in STR:
        u = (s + t * (1.3 + .6 * h)) % 1; pt = lambda uu: (lambda ss: (int((A0[0] + D[0] * uu * Ln - D[1] * ss) * 16), int((A0[1] + D[1] * uu * Ln + D[0] * ss) * 16)))((2 + .13 * uu * Ln) * (c - .5) * 1.4 - .0009 * uu * (1 - uu) * Ln * Ln); cv2.line(L, pt(max(0, u - .06)), pt(u), int((70 + 130 * e) * (1 - .5 * u)), 1, cv2.LINE_AA, 4)
    k = (F(L) / 255 * np.clip(MJ * 1.6, 0, 1))[..., None]; o = o * (1 - k) + F([252, 246, 240]) * k; q = cv2.remap(o, F(X + MR * 1.8 * np.sin(Y / 9 - t * 6)), Y, cv2.INTER_LINEAR); o += (q - o) * MR[..., None]
    for x, y, r, p in ((478, 868, 9, 0), (478, 882, 9, .5), (966, 888, 7, .25), (966, 985, 7, .75)): dot(o, x * K, y * K, r, 1.2 * max(0, math.sin(TP * (1.6 * t + p))) ** 2, (70, 60, 255))
    for s, c, d, e, h, z in EMB: u = (s + t * (.16 + .2 * e)) % 1; dot(o, (1010 + 330 * c + 70 * u * h) * K, (420 * c + 60 - 190 * u) * K, 1. + .9 * h, math.sin(math.pi * u) ** .7 * .9, (50, 150, 255))
    o = o[:H]; c = o.copy(); L = []
    for n, y0, y1, xs, ph, d in (('trb', 655, 322, R1, 0., -.05), ('tra', 735, 338, R2, .45, 0.)): x, y = run(t, y0, y1, xs, d); L.append((y, n, x, ph + t * 1.6))
    g = E(t, TK, TK + .16)
    if t > TK - .04: a = DK * E(t, TK - .04, TK + .06); c = c * (1 - a) + KN * a
    for y, n, x, ph in sorted(L):
        if g < 1: P.put(c, n, ph, x * K, y * K, SZ(y), 1 - g, .96, 1 - .28 * g)
    return o * WALL + c * (1 - WALL), L
def shot(t):
    o, L = top(t); g = E(t, TT - 1.0, TT + .1) ** 1.6; z = 1.0 + .13 * E(t, 0, 5.6) + 1.0 * g; cx, cy = 728 + 6 * E(t, 0, 5), 540 - 50 * E(t, .2, 5.2); tx, ty = 728 * (1 - g) + 779 * g, 540 * (1 - g) + 442 * g; cx, cy = cx * (1 - g) + 714 * g, cy * (1 - g) + 750 * g; M = np.float64([[z, 0, tx - z * cx], [0, z, ty - z * cy]]); o = cv2.warpAffine(F(o), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    if g > .03:      # 내려가는 속도감
        for j in (.5, .25, .125): a = 0;  a = sum(cv2.warpAffine(o, np.float64([[s, 0, (1 - s) * tx], [0, s, (1 - s) * ty]]), (W, H), borderMode=cv2.BORDER_REFLECT) for s in (1 - .05 * g * j, 1 + .05 * g * j)); o = a / 2      # 반씩 겹쳐 줄무늬 없이 번진다
        vb = lambda a, k: cv2.blur(cv2.blur(a, (1, k)), (1, k)); o = vb(o, 1 + 2 * int(14 * g))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ou = 1 - E(t, TT - 1.15, TT - .85); Q = lambda x, y: (z * x * K + M[0, 2], z * y * K + M[1, 2]); N_, O_ = (14, 20, 40), (200, 84, 16)
    k = E(t, .15, .5) * ou; k > 0 and plate_(im, 160, 62, '한눈에 보기', N_, k, 40)
    k = E(t, .8, 1.2) * ou
    if k > 0: p = Q(505, 215); plate_(im, p[0] - 62, p[1] - 92, '작업자 2명', O_, k, 38, p)
    k = E(t, 1.4, 1.8) * ou
    if k > 0: p = Q(818, 393); plate_(im, p[0], p[1] - 84, '진압대', N_, k, 38, p)
    k = E(t, 2.65, 3.0) * ou
    if k > 0: y, n, x, ph = min(L); g = E(t, TK - .6, TK + .1); p = Q(x - 6 * g, y - SZ(y) / K * (1 - .24 * E(t, TK, TK + .16)) - 2); plate_(im, p[0] + 52 * g, p[1] - 78, '구조대', N_, k, 38, p)
    m = np.asarray(im, F); a = m[..., 3:] / 255; return o * (1 - a) + m[..., 2::-1] * a
def frame(n):      # n < NT: 이 장면, 끝 XF 초는 진입 장면의 첫머리와 겹친다
    t = n / FPS; o = shot(t); k = E(t, TT - XF, TT)
    if k > 0: b = lambda a, q: cv2.blur(cv2.blur(F(a), (1, q)), (1, q)); q = lambda s: 1 + 2 * int(60 * s); o = b(o, q(k)) * (1 - k) + b(np.clip(P.shotA(max(0, t - (TT - XF))), 0, 255), q(1 - k)) * k      # 아래로 훑어 내려가듯 위아래로 번지며 바뀐다
    return np.uint8(np.clip(o, 0, 255))
if __name__ == '__main__':
    os.makedirs('../x6/o', exist_ok=True)
    if sys.argv[1] == 'still':
        q = [cv2.resize(frame(int(float(t) * FPS)), (936, 694), interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]; q += [q[0] * 0] * (-len(q) % 2); cv2.imwrite('../out/k.jpg', np.vstack([np.hstack(q[k:k + 2]) for k in range(0, len(q), 2)]), [1, 92])
    else:
        a, b = map(int, sys.argv[1:3])
        for n in range(a, NT, b):
            f = f'../x6/o/{n:04d}.png'
            if not os.path.exists(f): cv2.imwrite(f + '.tmp.png', frame(n), [16, 1]); os.replace(f + '.tmp.png', f)
