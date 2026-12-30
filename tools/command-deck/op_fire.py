"""바탕 그림 네 장은 옆 폴더 now/(bal 완성 · veh 차만 · work 작업자 있는 빈 길 · empty 빈 길). 다시 만들 때는 OPS 폴더에 e_<이름>/out.png 로 풀어 op_cut.py → op_scene.py v0 v1 v3 v4 를 하나씩 돌린다(같은 이름을 둘이 함께 쓰면 영상이 깨진다).
15쪽 「오늘의 현장」: 그림체를 살린 불 · 연기 움직임(4초 되풀이). 그린 연기 덩어리를 기둥 방향으로 흘리고(세 겹 엇갈려 이음), 불길은 위로 흐르는 잡음으로 일렁이게 한다."""
import os, numpy as np, cv2
S = os.environ.get('OPS', '/tmp/claude-0/s/181949613437/scratchpad/op/'); F = np.float32; W, H, LN = 1664, 936, 100
rd = lambda k: cv2.imread(S + f'e_{k}/out.png').astype(F)
BAL, WORK = rd('bal'), rd('work'); Y1 = 330      # 불 · 연기는 위쪽 330줄 안에만 있다
yy, xx = np.mgrid[0:Y1, 0:W].astype(F); rng = np.random.RandomState(5)
P, B = BAL[:Y1], WORK[:Y1]
def poly(p, blur, h=Y1): m = np.zeros((h, W), np.uint8); cv2.fillPoly(m, [np.int32(p)], 255, cv2.LINE_AA); return cv2.GaussianBlur(m, (0, 0), blur).astype(F) / 255
def noise(h, w, sc):      # 이어 붙는 잡음 -1~1
    n = np.fft.fft2(rng.standard_normal((h, w))); ky, kx = np.fft.fftfreq(h)[:, None], np.fft.fftfreq(w)[None]; n = np.real(np.fft.ifft2(n * np.exp(-((ky ** 2 + kx ** 2) * (sc * 4) ** 2)))); return (n / n.std() / 2.2).clip(-1, 1).astype(F)
# 창 다섯 칸(유리) · 불길 자리
WIN = [[(428, 230), (481, 236), (481, 281), (428, 278)], [(492, 238), (531, 242), (531, 285), (492, 282)], [(538, 244), (571, 249), (571, 287), (538, 285)], [(577, 250), (605, 254), (605, 289), (577, 287)], [(611, 256), (636, 259), (636, 291), (611, 290)]]
GL = np.clip(sum(poly(w, .8) for w in WIN), 0, 1)
sat = P.max(2) - P.min(2); hot = np.clip((P[..., 2] - P[..., 0] - 45) / 70, 0, 1) * poly([(415, 150), (700, 130), (700, 300), (415, 300)], 6)
# 연기: 불길을 지우고 색과 진하기로 나눈다
DS = np.abs(P - B).max(2); core = poly([(388, 96), (440, 0), (1030, 0), (900, 60), (800, 110), (740, 160), (700, 214), (640, 250), (420, 226), (400, 180)], 9)
SM = cv2.inpaint(P.astype(np.uint8), (cv2.dilate((hot > .08).astype(np.uint8), np.ones((9, 9))) * 255), 9, cv2.INPAINT_TELEA).astype(F)
sky = poly([(370, 60), (430, 0), (1190, 0), (1120, 60), (960, 100), (830, 128), (742, 172), (640, 200), (440, 160), (380, 118)], 7)
A = np.clip((DS - 30) / 74, 0, 1); A = cv2.morphologyEx(A, cv2.MORPH_OPEN, cv2.getStructuringElement(2, (13, 13))) * sky      # 가는 전깃줄 · 지붕선은 연기로 보지 않는다
A = np.maximum(A, core * np.clip((150 - SM.max(2)) / 60, 0, 1)); A = cv2.GaussianBlur(A, (0, 0), 1.2)
A = A * (1 - poly([(0, 236), (W, 262), (W, Y1), (0, Y1)], 5)); dark = F([62, 54, 52])
SC = np.where(A[..., None] > .25, (SM - (1 - A[..., None]) * B) / np.maximum(A, .25)[..., None], dark).clip(20, 175); SC = SC * np.clip(A * 1.6, 0, 1)[..., None] + dark * (1 - np.clip(A * 1.6, 0, 1)[..., None])
# 흐르는 방향: 창 위에서는 위로, 높아지면 오른쪽으로 눕는다
up = np.clip((250 - yy) / 230, 0, 1); far = np.clip((xx - 640) / 420, 0, 1); k = np.clip(.28 + .55 * up * up + .75 * far, 0, 1.3)
VX, VY = 34 + 62 * k, -(58 - 38 * np.clip(k, 0, 1)); n1, n2 = noise(1024, 2048, 26)[:Y1, :W], noise(1024, 2048, 26)[:Y1, :W]; VX = VX + n1 * 17; VY = VY + n2 * 17
N1, N2, N3 = noise(400, W, 13), noise(400, W, 13), noise(400, W, 34)
def smoke(t):      # t 0~1 되풀이 → 색(미리 곱함) · 진하기
    c = np.zeros((Y1, W, 3), F); a = np.zeros((Y1, W), F); ws = 0
    for j in range(3):
        p = (t + j / 3) % 1; w = (1 - abs(2 * p - 1)) ** 1.3; g = 1 + .10 * (p - .5)
        mx, my = (xx - VX * (p - .5) * 1.25 - 560) / g + 560, (yy - VY * (p - .5) * 1.25 - 230) / g + 230
        aa = cv2.remap(A, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); cc = cv2.remap(SC, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); c += cc * (aa * w)[..., None]; a += aa * w; ws += w
    return c / ws, a / ws
FL = hot * (1 - GL * .9); FC = np.where(hot[..., None] > .05, P, F([10, 60, 190]))
hgt = np.clip((262 + (xx - 540) * .13 - yy) / 90, 0, 1.2)      # 창턱에서 잰 불길 높이
def flame(t, grow=1.):
    o1, o2 = int(round(t * 400 * 6)) % 400, int(round(t * 400 * 3)) % 400
    q = lambda N, o: np.roll(N, -o, 0)[:Y1]
    a1, a2, a3 = q(N1, o1), q(N2, o1), q(N3, o2); s = .25 + hgt
    out_c, out_a, ws = 0, 0, 0
    for j in range(2):      # 위로 길게 흐르는 불꽃을 짧게 되풀이해 이음
        p = (t * 7 + j / 2) % 1; w = 1 - abs(2 * p - 1) + .02; up_ = 26 * (p - .5) * np.clip(hgt * 1.4, 0, 1)
        mx = xx - (a1 * 9 + a3 * 10) * s - up_ * .55; my = yy + up_ + a2 * 8 * s + (1 / max(grow, .05) - 1) * -hgt * 60
        A_ = cv2.remap(FL, mx, my, cv2.INTER_LINEAR); C_ = cv2.remap(FC, mx, my, cv2.INTER_CUBIC); out_c = out_c + C_ * (A_ * w)[..., None]; out_a = out_a + A_ * w; ws += w
    e = np.clip(out_a / ws * (1.12 + .30 * a3 * hgt) , 0, 1) * min(1, grow * 1.6); return out_c / np.maximum(out_a, 1e-3)[..., None] * e[..., None], e
def glass(t):      # 창 안쪽: 자리는 그대로, 밝기만 넘실거림
    a = np.roll(N1, -int(round(t * 400 * 4)) % 400, 0)[:Y1]; b = np.roll(N3, -int(round(t * 400 * 2)) % 400, 0)[:Y1]; return P * (1 + .16 * a + .16 * b)[..., None]
SOOT = poly([(418, 150), (650, 160), (668, 320), (420, 320)], 10) * np.clip(DS / 40, 0, 1) * (1 - core)
def fire(img, t, sm=1., fl=1., front=9999):
    """img(전체 그림)에 연기 sm · 불 fl(0~1)을 얹는다. front = 연기가 퍼져 나간 거리(점화 장면)"""
    f = img[:Y1].copy(); g = GL[..., None]
    if fl > 0: gl = np.clip(fl * 1.8, 0, 1); f = f * (1 - g * gl) + glass(t).clip(0, 255) * g * gl
    c, a = smoke(t)
    if front < 9000: r = np.hypot(xx - 545, (yy - 240) * 1.25); m = np.clip((front - r + 34 * n1) / 70, 0, 1); c, a = c * m[..., None], a * m
    f = f * (1 - a[..., None] * sm) + c * sm
    if fl > 0:
        c, a = flame(t, fl); f = f * (1 - a[..., None]) + c
        w = 1 + .22 * np.sin(2 * np.pi * (t * 9)) * .5 + .12 * np.sin(2 * np.pi * (t * 14 + .3)); r = np.exp(-(((xx - 545) / 170) ** 2 + ((yy - 215) / 62) ** 2)); f = 255 - (255 - f) * (1 - (r * .17 * w * fl)[..., None] * F([40, 120, 255]) / 255)
    img[:Y1] = f; return img
# ── 2판: 선착대장 불 난 창의 기체 계산(op_simfire.py)을 쓴 불 · 연기. t 0~1 = 6초 되풀이 ──
BARS = np.zeros((Y1, W), np.uint8)
for w in WIN:
    a, b, c, e = [F(q) for q in w]; line = lambda p, q: cv2.line(BARS, tuple(int(v * 8) for v in p), tuple(int(v * 8) for v in q), 255, 1, cv2.LINE_AA, 3)
    for u in (1 / 3, 2 / 3): line(a + (b - a) * u, e + (c - e) * u)
    line((a + e) / 2, (b + c) / 2)
    for p, q in ((a, b), (b, c), (c, e), (e, a)): line(p, q)
BARS = (BARS.astype(F) / 255 * .8)[..., None]; SOOTW = cv2.GaussianBlur(poly([(420, 208), (644, 238), (650, 262), (424, 236)], 3), (0, 0), 9) * .75
_q = {}
def sim(n, k):
    if (n, k) not in _q:
        if len(_q) > 24: _q.clear()
        _q[(n, k)] = {a: pcut(b.astype(F), k) if a == 'p' else b.astype(F) for a, b in np.load(S + ('sim/p%03d.npz' if n == 'p' else 'sim/%03d.npz') % k).items()}
    return _q[(n, k)]
def pcut(s, k):      # 창틀 높이에서 생기는 계단을 물결진 경계로 푼다
    y, x = np.mgrid[0:s.shape[0], 0:s.shape[1]].astype(F); w = 10 * np.sin(x * .045 + k * 2 * np.pi / 150) + 6 * np.sin(x * .11 - k * 4 * np.pi / 150); m = np.clip((212 + w - y) / 95, 0, 1) * np.clip(np.minimum(x - 30, 385 - x) / 70, 0, 1); return s * (m * m * (3 - 2 * m))[..., None]
def puffs(f, t, a=1., grow=1.):
    for x, y, sc, ang, ph, al in ((505, 262, .66, 16, 70, .9), (600, 262, .74, 30, 0, .9), (650, 175, .95, 50, 110, .75), (800, 95, .92, 66, 35, .7)):
        s = sim('p', (int(round(t * 150)) + ph) % 150)['p']; h, w = s.shape[:2]; g = min(1., grow * 1.3); c, n = np.cos(np.radians(ang)) * sc * g, np.sin(np.radians(ang)) * sc * g
        M = F([[c, -n, x - c * w / 2 + n * h], [n, c, y - n * w / 2 - c * h]]); r = cv2.warpAffine(s, M, (W, Y1), flags=cv2.INTER_LINEAR) * (al * a); r[..., :3] *= F([1.04, .90, .86]); f = f * (1 - r[..., 3:] / 255) + r[..., :3]
    return f
def fire2(img, t, sm=1., fl=1., front=9999, wet=0.):
    """wet 0~1: 물을 맞은 가운데 창의 불길이 줄고 흰 김이 난다"""
    f = img[:Y1].copy(); k = int(round(t * 150)) % 150
    c1, a1 = smoke((t * 2) % 1)
    if front < 9000: r = np.hypot(xx - 545, (yy - 240) * 1.25); m = np.clip((front - r + 34 * n1) / 70, 0, 1); c1, a1 = c1 * m[..., None], a1 * m
    f = f * (1 - (SOOTW * min(1, fl * 1.5))[..., None]) + F([26, 24, 24]) * (SOOTW * min(1, fl * 1.5))[..., None]
    f = f * (1 - a1[..., None] * sm) + c1 * sm
    if fl > 0:
        f = puffs(f, t, min(1, fl * 1.2) * sm, min(1., fl)); q = sim('o', k); g = GL[..., None]; lit = min(1, fl * 2.2); f = f * (1 - g * lit) + F([20, 24, 34]) * g * lit; x0, x1 = 330, 860; dim = np.ones((Y1, x1 - x0), F)
        if wet > 0: dim = 1 - .72 * wet * np.exp(-((xx[:, x0:x1] - 536) / 44) ** 2)
        for n in 'io':
            r = q[n] * F([fl] * 3 + [fl]) if n == 'i' else q[n] * min(1, fl)
            if n == 'o' and fl < 1: M = F([[1, 0, 0], [0, fl, 262 * (1 - fl)]]); r = cv2.warpAffine(r, M, (x1 - x0, Y1))
            if n == 'o': cool = 1 - np.clip((r[..., 2] - r[..., 0]) / 30, 0, 1)[..., None]; r[..., :3] *= 1 - cool * F([-.02, .10, .14])
            warm = np.clip((r[..., 2] - r[..., 0]) / 60, 0, 1) * (1 - dim); r = r * (1 - warm)[..., None]; b = f[:, x0:x1]; f[:, x0:x1] = b * (1 - r[..., 3:] / 255) + r[..., :3]
            if n == 'i': f = f * (1 - BARS * lit) + F([26, 30, 38]) * BARS * lit
        w = 1 + .16 * np.sin(2 * np.pi * t * 13) + .10 * np.sin(2 * np.pi * (t * 21 + .3)); gl = np.exp(-(((xx - 540) / 165) ** 2 + ((yy - 285) / 46) ** 2)) * .20 + np.exp(-(((xx - 545) / 150) ** 2 + ((yy - 205) / 50) ** 2)) * .10; f = 255 - (255 - f) * (1 - (gl * w * fl)[..., None] * F([30, 110, 255]) / 255)
    img[:Y1] = f; return img
if __name__ == '__main__':
    import sys; from concurrent.futures import ProcessPoolExecutor
    o = S + 'ft/'; os.makedirs(o, exist_ok=True); cv2.setNumThreads(1)
    def one(i): cv2.imwrite(o + f'{i:03d}.png', fire(WORK.copy(), i / LN)[0:420, 300:1240].clip(0, 255).astype(np.uint8))
    with ProcessPoolExecutor(os.cpu_count()) as e: list(e.map(one, range(LN)))
