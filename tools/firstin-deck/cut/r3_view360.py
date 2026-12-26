# 38장부터: 드론 영상송출장비(모니터 + 받침대)와 그 화면에 나오는 360도 영상 — A → B → C → D방면 → 옥상층 (2026-12-25 사용자 요청)
# 건물은 우리 현장 그림(firstin-g-after-f-e · firstin-g-cmd-n-h)의 벽면을 펴서 상자에 입혀 돌린다. C방면(뒤) · D방면은 그림에 없는 면이라 A · B 벽면을 응용한 가상 모습
#   python3 tools/firstin-deck/cut/r3_view360.py → firstin-s-view360.webp(한 번 돌고 옥상에서 멈춤) · firstin-s-mon.webp(모니터 + 받침대, 같은 영상) · firstin-s-monl.webp(모니터, 계속 돎)
#   … r3_view360.py empty → firstin-s-monl2.webp: 구조가 끝난 뒤(44 · 46쪽) — 창가와 옥상에 구조대상자가 없는 판(2026-12-26 사용자 요청)
import cv2, numpy as np, sys, multiprocessing as mp
#   … r3_view360.py out → firstin-s-monl3.webp: 불까지 꺼진 뒤(44 · 46쪽)
OUTF = 'out' in sys.argv; EMPTY = OUTF or 'empty' in sys.argv
from PIL import Image, ImageDraw, ImageFont
M = 'taestep/media/firstin-'; a = cv2.imread(M + 'g-after-f-e.jpg'); n = cv2.imread(M + 'g-cmd-n-h.jpg'); FT = lambda z: ImageFont.truetype('.claude/skills/bookforge/assets/fonts/Pretendard-Black.ttf', z)
def rect(im, q, w, h): return cv2.warpPerspective(im, cv2.getPerspectiveTransform(np.float32(q), np.float32([(0, 0), (w, 0), (w, h), (0, h)])), (w, h), flags=cv2.INTER_CUBIC)
FQ = [(976, 199), (1387, 164), (1382, 591), (976, 665)]
F = rect(a, FQ, 560, 560); S = rect(a, [(867, 93), (975, 199), (975, 665), (869, 535)], 440, 560); V = rect(n, [(x * 1.1495 + .2, y * 1.1495 - 8 + 5) for x, y in FQ], 560, 560)
F2, S2 = F[312:424].copy(), S[306:428].copy(); S[428:560] = cv2.resize(S2, (440, 132))                              # 화단에 가린 1층은 2층으로
C = F.copy(); C[165:306] = cv2.resize(F2, (560, 141)); C[424:560] = cv2.resize(F2, (560, 136)); C[128:168, 40:240] = C[128:168, 300:500]; D = S[:, ::-1].copy()     # C(뒤) = 창만 있는 벽 · D = B 를 뒤집은 벽
A = F.copy(); A[44:150, 60:214] = rect(cv2.imread(M + 'g-cmd-n-i-c4.jpg'), [(x * 1.1495 + .2, y * 1.1495 - 8 + 5) for x, y in FQ], 560, 560)[44:150, 60:214] if EMPTY and not OUTF else F[44:150, 60:214] if OUTF else V[44:150, 60:214]                                                                    # 4층 창가 구조대상자
if OUTF: A[:430] = rect(cv2.imread(M + 'g-cmd-n-i-c5.jpg'), [(x * 1.1495 + .2, y * 1.1495 - 8 + 5) for x, y in FQ], 560, 560)[:430]      # 크게 번진 그을음
lift = lambda t, k: (t.astype(np.float32) * k).clip(0, 255).astype(np.uint8); A, S, C, D = lift(A, 1.25), lift(S, 1.3), lift(C, 1.12), lift(D, 1.3)
R = rect(a, [(867, 92), (1222, 55), (1389, 163), (975, 199)], 560, 440); t = R[230:390, 40:300]; fl = np.tile(np.vstack([np.hstack([t, t[:, ::-1]]), np.hstack([t[::-1], t[::-1, ::-1]])]), (2, 2, 1))[:440, :560]; R2 = np.full_like(R, (205, 190, 196)); R2[22:418, 22:538] = fl[22:418, 22:538]; R2 = lift(R2, 1.25)
P1 = lift(rect(a, [(1091, 70), (1191, 57), (1191, 112), (1092, 121)], 200, 110), 1.25); P2 = np.hstack([P1[:, :70], P1[:, 69::-1], P1[:, :60]]); PT = lift(np.full((60, 60, 3), (150, 128, 130), np.uint8), 1.1)
# 나무 조각
dn = cv2.imread(M + 'g-deploy-nw-h.jpg'); kw = 2500 / 3130; x0, y0, x1, y1 = [int(v) for v in ((1915 - 290) * kw, (735 + 205) * kw, (2130 - 290) * kw, (955 + 205) * kw)]; tr = dn[y0:y1, x0:x1]; hv = cv2.cvtColor(tr, cv2.COLOR_BGR2HSV); g = ((hv[..., 0] > 22) & (hv[..., 0] < 75) & (hv[..., 1] > 70)).astype(np.uint8); g = cv2.morphologyEx(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((9, 9))); nn, lab, st, _ = cv2.connectedComponentsWithStats(g); g = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8); cx = tr.shape[1] // 2; g[int(tr.shape[0] * .6):, cx - 6:cx + 5] = 1; TREE = np.dstack([tr, cv2.GaussianBlur(g * 255, (0, 0), .8)])
def frames(p): im = Image.open(p); o = []; [(im.seek(i), o.append(cv2.cvtColor(np.array(im.convert('RGBA')), cv2.COLOR_RGBA2BGRA))) for i in range(im.n_frames)]; return o
FL, SM = frames(M + 's-flamev.webp'), frames(M + 's-smokev.webp'); MAN = cv2.imread(M + 's-roofman2.png', -1); PUMP = cv2.imread(M + 's-pump-c.png', -1)
W, H, FPS, T1, T2, T3, T4 = 640, 430, 14, 1.8, 9.6, 11.2, 12.6; ease = lambda u: u * u * (3 - 2 * u); BW, BD, BH = 5.6, 4.4, 5.6
def orb(tm):
    """드론 방위각(라디안, 앞 = π/2 → 왼쪽 B → 뒤 C → 오른쪽 D → 앞) — orbit2.py 와 같은 값"""
    u = np.clip((tm - T1) / (T2 - T1), 0, 1); v = u / .36 * .25 if u < .36 else (.25 + (u - .36) / .30 * .5 if u < .66 else .75 + (u - .66) / .34 * .25); return np.pi / 2 + 2 * np.pi * v
def cam(tm):
    th = orb(tm); r, z, tz = 12.2, 6.4, 2.75
    if tm < T1: u = ease(tm / T1); z = 1.0 + 5.4 * u; r = 14.5 - 2.3 * u; tz = 2.2 + .55 * u
    if tm > T2: u = ease(min(1, (tm - T2) / (T3 - T2))); z += 5.6 * u; r -= 4.6 * u; tz += 2.4 * u; th += .28 * u
    return np.float64([r * np.cos(th), -r * np.sin(th), z]), np.float64([0, 0, tz]), th
def proj(c, t):
    f = t - c; f /= np.linalg.norm(f); s = np.cross(f, [0, 0, 1]); s /= np.linalg.norm(s); u = np.cross(s, f); fo = 590
    def p(X):
        d = np.float64(X) - c; z = d @ f; return np.array([W / 2 + fo * (d @ s) / max(z, .05), H / 2 - fo * (d @ u) / max(z, .05), z])
    return p
def quad(d, tex, q, p, al=1.):
    v = np.array([p(x) for x in q])
    if (v[:, 2] < .3).any(): return
    h, w = tex.shape[:2]; m = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(v[:, :2] * 2)); b = v[:, :2] * 2; x0, y0 = np.maximum(np.floor(b.min(0)) - 3, 0).astype(int); x1, y1 = np.minimum(np.ceil(b.max(0)) + 4, (W * 2, H * 2)).astype(int)      # 그 면이 놓이는 자리만 그린다(빠르게)
    if x1 <= x0 or y1 <= y0: return
    L = cv2.warpPerspective(tex, np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ m, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    k = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(k, [np.int32((b - (x0, y0)) * 16)], 255, cv2.LINE_AA, 4); k = k[..., None] / 255. * al; d[y0:y1, x0:x1] = d[y0:y1, x0:x1] * (1 - k) + L[..., :3] * k
def box(d, c, p, o, s, tx, al=1.):
    """o = 바닥 가운데, s = (너비, 깊이, 높이), tx = 앞 · 왼쪽 · 뒤 · 오른쪽 · 위"""
    x, y, z = o; a_, b_, h = s[0] / 2, s[1] / 2, s[2]; X0, X1, Y0, Y1 = x - a_, x + a_, y - b_, y + b_; Z = z + h
    if c[1] < Y0: quad(d, tx[0], [(X0, Y0, Z), (X1, Y0, Z), (X1, Y0, z), (X0, Y0, z)], p, al)
    if c[0] < X0: quad(d, tx[1], [(X0, Y1, Z), (X0, Y0, Z), (X0, Y0, z), (X0, Y1, z)], p, al)
    if c[1] > Y1: quad(d, tx[2], [(X1, Y1, Z), (X0, Y1, Z), (X0, Y1, z), (X1, Y1, z)], p, al)
    if c[0] > X1: quad(d, tx[3], [(X1, Y0, Z), (X1, Y1, Z), (X1, Y1, z), (X1, Y0, z)], p, al)
    if c[2] > Z: quad(d, tx[4], [(X0, Y1, Z), (X1, Y1, Z), (X1, Y0, Z), (X0, Y0, Z)], p, al)
def bill(d, sp, X, hw, p, ax=.5, ay=1., al=1.):
    """늘 카메라를 보는 조각. X = 닿는 자리, hw = 높이(단위)"""
    v = p(X); s = 590 * hw / v[2] * 2 / sp.shape[0]
    if v[2] < .5: return
    m = np.float32([[s, 0, v[0] * 2 - sp.shape[1] * s * ax], [0, s, v[1] * 2 - sp.shape[0] * s * ay]]); q = sp.astype(np.float32); q = np.dstack([q[..., :3] * q[..., 3:] / 255, q[..., 3] / 255]); L = cv2.warpAffine(q, m, (W * 2, H * 2), flags=cv2.INTER_AREA); d[:] = d * (1 - L[..., 3:] * al) + L[..., :3] * al
# 바닥: 앞 = 도로 · 인도, 나머지 = 골목과 마당
GS = 1600; gd = np.zeros((GS, GS, 3), np.float32) + np.float32([98, 84, 80]); u2 = lambda x, y: (int((x + 20) * GS / 40), int((20 - y) * GS / 40)); rc = lambda x0, y0, x1, y1, c: cv2.rectangle(gd, u2(x0, y1), u2(x1, y0), c, -1)
rc(-20, -20, 20, -9.6, (150, 134, 138)); rc(-20, -4.4, 20, -3.0, (158, 142, 146)); rc(-3.6, -3.0, 3.6, 3.6, (128, 112, 114)); rc(4.2, -3, 20, 20, (150, 134, 138)); rc(-20, -3, -7.2, 20, (150, 134, 138)); rc(-3.6, 3.6, 20, 20, (120, 112, 112))
for x in range(-20, 20, 4): rc(x, -6.95, x + 1.8, -6.75, (214, 200, 204))
rc(-20, -4.55, 20, -4.4, (214, 200, 204)); gd += np.random.default_rng(3).normal(0, 5, (GS, GS, 1)); gd = gd.clip(0, 255).astype(np.uint8)
HB = [(8.4, 0, 4.4, 4.4, 3.7), (-10.2, .6, 4.2, 5, 3.2), (0.4, 9.4, 6, 4, 3.2), (8.2, 9.4, 5, 4.4, 4.4), (-9, 9.6, 5, 4.4, 4), (-1.5, -12.6, 6, 4, 2.6), (7.5, -12.8, 5, 4, 3), (-10, -12.6, 5, 4, 3.4), (16, 2, 5, 6, 4), (-17, 2, 5, 6, 4), (1, 16.5, 8, 5, 5), (12, 16.5, 7, 5, 4), (-12, 16.5, 7, 5, 5)]
TR_ = [(-3.6, 2.9), (-3.7, .9), (3.7, 1.4), (3.8, 3.2), (-1.8, 3.4), (1.6, 3.5), (5.2, -3.8), (-5.6, -3.8), (4.6, 6.4), (-5.6, 6), (12, -3.8), (-12, -3.8)]
def scene(tm):
    c, t, th = cam(tm); p = proj(c, t); d = np.zeros((H * 2, W * 2, 3), np.float32); yy = np.linspace(0, 1, H * 2)[:, None, None]; d += np.float32([120, 88, 92]) * (1 - yy) + np.float32([150, 116, 128]) * yy
    # 바닥은 카메라 앞쪽만 잘게 나눠 입힌다
    N = 20
    for i in range(N):
        for j in range(N):
            X, Y = -20 + i * 2, 20 - j * 2; q = [(X, Y, 0), (X + 2, Y, 0), (X + 2, Y - 2, 0), (X, Y - 2, 0)]; v = np.array([p(x) for x in q])
            if v[:, 2].min() < .4 or v[:, 0].max() < -80 or v[:, 0].min() > W + 80 or v[:, 1].min() > H + 60: continue
            s = GS // N; e = 1.012; m = np.array(q); mm = m.mean(0); quad(d, gd[j * s:(j + 1) * s, i * s:(i + 1) * s], mm + (m - mm) * e, p)
    items = []; dc = np.hypot(c[0], c[1])
    for i, (x, y, w, dd, h) in enumerate(HB):
        dist = np.hypot(c[0] - x, c[1] - y); al = np.clip((dist - dc + 1.) / 2.5, 0, 1); k = [.80, .72, .86, .76][i % 4]; tx = [lift(C, k), lift(S, k), lift(C, k * .95), lift(D, k), lift(PT, .85)]
        if al > 0: items.append((dist, lambda x=x, y=y, w=w, dd=dd, h=h, tx=tx, al=al: box(d, c, p, (x, y, 0), (w, dd, h), tx, al)))
    for x, y in TR_:
        dist = np.hypot(c[0] - x, c[1] - y); al = np.clip((dist - dc + 4.6) / 2, 0, 1); items.append((dist, lambda x=x, y=y, al=al: bill(d, TREE, (x, y, 0), 1.9, p, al=al)))
    def main():
        box(d, c, p, (0, 0, 0), (BW, BD, BH), [A, S, C, D, R2]); q = int(tm * 14)
        if c[1] < -BD / 2 - .5 and not OUTF:      # 3층 화점(앞면)
            vis = float(np.clip((-c[1] - BD / 2) / 3, 0, 1)); fx = -BW / 2 + BW * 142 / 560; bill(d, FL[q % len(FL)], (fx, -BD / 2 - .05, BH * (1 - 276 / 560)), 1.5, p, al=vis)
        bx = (-BW / 2 + BW * 142 / 560)
        if not OUTF: bill(d, SM[q % len(SM)], (bx, -BD / 2 - .1, BH * .60), 3.6, p, ax=.25, al=.75 if c[1] < -2 else .45)
        roof = [(np.hypot(c[0] - .55, c[1] - .75), lambda: box(d, c, p, (.55, .85, BH), (1.6, 1.3, .95), [P1, P2, P2, P2, PT]))]
        for x in (-1.5, -.8): roof.append((np.hypot(c[0] - x, c[1] - .9), lambda x=x: box(d, c, p, (x, .9, BH), (.42, .42, .42), [lift(PT, 1.35)] * 5)))
        if not EMPTY: roof.append((np.hypot(c[0] + 1.1, c[1] + 1.35), lambda: bill(d, MAN, (-1.1, -1.35, BH), 1.25, p, al=float(np.clip((tm - T2) / .8, 0, 1)))))
        [f() for _, f in sorted(roof, key=lambda z: -z[0])] if c[2] > BH - .3 else None
    items.append((dc, main))
    if c[1] < -3: items.append((np.hypot(c[0] + .9, c[1] + 5.6), lambda: bill(d, PUMP, (-.6, -5.9, 0), 2.1, p, al=float(np.clip((-c[1] - 6) / 3, 0, 1)))))
    [f() for _, f in sorted(items, key=lambda z: -z[0])]
    return cv2.resize(d, (W, H), interpolation=cv2.INTER_AREA).clip(0, 255), th
def hud(im, tm, th):
    dg = np.degrees(th - np.pi / 2) % 360; up = tm > T2 + .7; nm = '옥상층' if up else 'ABCD'[int(((dg + 45) % 360) // 90)] + '방면'
    i = Image.fromarray(im.astype(np.uint8)[..., ::-1]).convert('RGBA'); o = Image.new('RGBA', i.size); g = ImageDraw.Draw(o); f = FT(46); w = g.textlength(nm, f)
    g.rounded_rectangle((16, 14, 16 + w + 40, 80), 8, (10, 14, 26, 215)); g.rectangle((16, 14, 25, 80), fill=(255, 122, 40, 255) if up else (47, 180, 194, 255)); g.text((40, 16), nm, (255, 255, 255, 255), f)
    if up and not EMPTY: s = '구조대상자 1명'; f2 = FT(38); w = g.textlength(s, f2); g.rounded_rectangle((16, H - 72, 16 + w + 32, H - 14), 8, (232, 89, 12, 235)); g.text((32, H - 69), s, (255, 255, 255, 255), f2)
    # 도는 자리 표시: 네모 = 건물, 점 = 드론
    X, Y = W - 74, H - 74; g.ellipse((X - 62, Y - 62, X + 62, Y + 62), (10, 14, 26, 200)); g.rectangle((X - 24, Y - 19, X + 24, Y + 19), (196, 186, 190, 255)); f3 = FT(26); [g.text((X + x, Y + y), s, (255, 255, 255, 255) if nm[0] == s else (150, 160, 180, 255), f3, anchor='mm') for s, x, y in (('A', 0, 33), ('B', -38, 0), ('C', 0, -34), ('D', 38, 0))]
    q = (X, Y) if up else (X + 60 * np.cos(th), Y + 60 * np.sin(th)); g.ellipse((q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9), (255, 122, 40, 255), (255, 255, 255, 255), 2); return Image.alpha_composite(i, o).convert('RGB')
def fr(i): tm = i / FPS; im, th = scene(tm); return hud(im, tm, th)
# 모니터 + 받침대(미니어처 레퍼런스 obj-d-s-monitor.jpg)
def monitor():
    b = cv2.imread('taestep/media/iso/obj-d-s-monitor.jpg'); c = cv2.resize(b[704:904, 1268:1430], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); w_ = c.shape[1]; k_ = 2 * (1349 - 1268) * 3; c[270:310, k_ - 40:k_ - 20] = c[270:310, 40:20:-1]; hs = c.max(2); m = np.zeros(c.shape[:2], np.uint8); q = lambda L: np.int32([((x - 1268) * 3, (y - 704) * 3) for x, y in L])
    cv2.fillPoly(m, [q([(1275, 712), (1277, 710), (1420, 713), (1423, 716), (1422, 803), (1419, 806), (1278, 805), (1275, 803)])], 255, cv2.LINE_AA); leg = np.zeros_like(m); cv2.fillPoly(leg, [q([(1336, 804), (1360, 804), (1360, 824), (1393, 868), (1391, 877), (1352, 850), (1354, 899), (1340, 899), (1343, 850), (1303, 875), (1300, 866), (1336, 824)])], 1)
    dk = cv2.morphologyEx(((hs < 78) & (leg > 0)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))); m = np.maximum(m, dk * 255); m = cv2.GaussianBlur(m, (0, 0), 1.2); c = (c.astype(np.float32) * np.float32([1.0, .86, .84])).clip(0, 255).astype(np.uint8); return c, m, q([(1282, 720), (1415, 723), (1415, 797), (1282, 796)])
def onmon(im, c, m, q):
    v = np.array(im)[..., ::-1]; h, w = c.shape[:2]; K = cv2.getPerspectiveTransform(np.float32([(0, 0), (W, 0), (W, H), (0, H)]), np.float32(q)); L = cv2.warpPerspective(v, K, (w, h), flags=cv2.INTER_AREA); k = np.zeros((h, w), np.uint8); cv2.fillPoly(k, [q], 255, cv2.LINE_AA); k = k[..., None] / 255.; o = c * (1 - k) + np.clip(L * 1.12, 0, 255) * k; o = np.dstack([o[..., ::-1], m]).clip(0, 255).astype(np.uint8); return Image.fromarray(o, 'RGBA').resize((w * 2 // 3, h * 2 // 3), Image.LANCZOS)
if __name__ == '__main__':
    cv2.setNumThreads(1)
    if 'test' in sys.argv:
        with mp.Pool() as po: L = po.map(fr, [int(t * FPS) for t in (.4, 1.9, 3.2, 4.6, 5.8, 6.9, 8.2, 9.6, 12.3)])
        o = Image.new('RGB', (W * 3, H * 3)); [o.paste(x, ((i % 3) * W, (i // 3) * H)) for i, x in enumerate(L)]; o.save(sys.argv[2]); x = onmon(L[8], *monitor()); z = Image.new('RGBA', x.size, (110, 100, 130, 255)); Image.alpha_composite(z, x).convert('RGB').save(sys.argv[2].replace('.jpg', '-m.jpg')); raise SystemExit
    with mp.Pool() as po: L = po.map(fr, range(int(T4 * FPS)), 4)
    sv = lambda n, L, loop, q: (L[0].save(M + 's-%s.webp' % n, save_all=True, append_images=L[1:], duration=round(1000 / FPS), loop=loop, quality=q, method=4), print(n, len(L), L[0].size))
    if EMPTY: mo = monitor(); sv('monl3' if OUTF else 'monl2', [onmon(x, *mo) for x in L[int(T1 * FPS):]], 0, 66); raise SystemExit
    mo = monitor(); sv('view360', L, 1, 70); ms = [onmon(x, *mo) for x in L]; sv('mon', ms, 1, 66); sv('monl', ms[int(T1 * FPS):], 0, 66)
