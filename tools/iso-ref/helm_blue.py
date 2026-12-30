"""지휘관(파랑) 헬멧의 옆면 반사 조각을 실물(ref-008/helmet-teal-*) 배치로 고친다 — 앞쪽 사다리꼴 하나 + 뒤쪽 기운 조각 둘.
그림을 새로 만들지 않고 옛 네모 띠만 지운 뒤 조각을 다시 그린다. 결과 = iso/<이름>-u5.webp (원본은 그대로)."""
import os, sys, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taestep', 'media', '')
N = 1024
# 이름: (띠 가운데 왼쪽 y, 띠 오른쪽 끝 x, y, 앞 조각 끝 x)
SIDE = {'cmdr-leap': (478, 435, 522, 508), 'cmdr-point-l': (482, 450, 497, 520), 'cmdr-point': (474, 520, 498, 588), 'cmdr-rise': (481, 525, 496, 590),
        'cmdr-run1': (475, 435, 520, 500), 'cmdr-run2': (482, 430, 533, 490), 'cmdr-run3': (472, 430, 518, 508), 'cmdr-run4': (477, 445, 520, 508), 'officer': (497, 482, 455, 522)}      # officer = 상급지휘관(firstin-s-meet-r-c, 왼쪽을 봐서 뒤집어 고친다)
LAND = [[(150, 440), (330, 498), (326, 520), (240, 572), (150, 560)], [(850, 452), (742, 508), (746, 528), (795, 572), (850, 562)]]
LANDBOX = [(170, 440, 335, 580), (735, 440, 830, 590)]

def shell(a):
    h = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV)
    b = ((h[..., 0] > 95) & (h[..., 0] < 116) & (h[..., 1] > 95) & (h[..., 2] > 55) & (a[..., 3] > 200)).astype(np.uint8)
    n, l, s, _ = cv2.connectedComponentsWithStats(cv2.dilate(b, np.ones((5, 5)))); return s[1 + s[1:, 4].argmax()][:4]

def poly(P, s=4):
    m = np.zeros((N, N), np.uint8); q = np.array(P, float)
    cv2.fillPoly(m, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    m = cv2.GaussianBlur(m, (0, 0), 5); return np.clip((m.astype(float) - 110) / 35, 0, 1)   # 모서리를 둥글게

def erase(c, al, box, flip=False):
    """옛 띠를 지운다 — 헬멧 옆선에서 같은 거리에 있는 위 · 아래 색을 이어, 옆선의 불빛이 끊기지 않게."""
    x0, y0, x1, y1 = box; w = c[:, ::-1] if flip else c; A = al[:, ::-1] if flip else al
    if flip: x0, x1 = N - x1, N - x0
    h = cv2.cvtColor(w.astype(np.uint8), cv2.COLOR_RGB2HSV); ys = np.arange(y0 - 30, y1 + 30)
    e = np.array([np.argmax(A[y] > 128) for y in ys], float); e = np.poly1d(np.polyfit(ys, e, 2))(ys)
    W = int(x1 - e.min()) + 4; X = (e[:, None] + np.arange(-6, W)[None]).astype(np.float32); Y = np.repeat(ys[:, None], W + 6, 1).astype(np.float32)
    S = cv2.remap(w.astype(np.float32), X, Y, 1); H = cv2.cvtColor(S.astype(np.uint8), cv2.COLOR_RGB2HSV)
    k = ((H[..., 0] > 20) & (H[..., 0] < 75) & (H[..., 1] > 90) & (H[..., 2] > 90)).astype(np.uint8); k[:30] = 0; k[-30:] = 0; k[:, :60] = 0
    k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); cols = np.where(k.any(0))[0]
    T = np.full(S.shape[1], np.nan); B = T.copy()
    for x in cols: r = np.where(k[:, x])[0]; T[x], B[x] = r[0], r[-1]
    i = np.arange(len(T)); g = ~np.isnan(T); g &= (B - T) > 25
    p, q = np.polyfit(i[g], T[g], 1), np.polyfit(i[g], B[g], 1); last = i[g].max()
    R = S.copy(); K = np.zeros(S.shape[:2])
    for x in i[i <= last + 9]:
        t, b = int(max(1, np.polyval(p, x) - 9)), int(min(len(ys) - 2, np.polyval(q, x) + 9)); u = np.linspace(0, 1, b - t + 1)[:, None]
        a0, b0 = S[max(0, t - 5):t + 1, x].mean(0), S[b:b + 6, x].mean(0); R[t:b + 1, x] = a0 * (1 - u) + b0 * u; K[t:b + 1, x] = 1
    R = np.where(K[..., None] > 0, cv2.GaussianBlur(R, (0, 0), 3), R); K = cv2.GaussianBlur(K, (0, 0), 1.5)
    o = w.astype(np.float32).copy()
    for j, y in enumerate(ys):
        xs = np.arange(N, dtype=np.float32); d = xs - e[j] + 6; ok = (d >= 0) & (d < K.shape[1] - 1)
        kk = np.interp(d, np.arange(K.shape[1]), K[j]) * ok
        for ch in range(3): o[y, :, ch] = o[y, :, ch] * (1 - kk) + np.interp(d, np.arange(K.shape[1]), R[j, :, ch]) * kk
    return (o[:, ::-1] if flip else o).copy()

def paint(c, P, base=(203, 232, 14), rim=True, edge=.45):
    """형광 조각: 헬멧의 밝기를 따라가고, 옆선 불빛에서는 주황으로 물들고, 둘레에 얇은 홈을 남긴다."""
    m = poly(P); cx = np.mean([p[1] for p in P]); f = np.zeros((N, N, 3)); f[:] = base
    f *= (1.07 - .16 * np.clip((np.arange(N) - cx) / 90, -.5, .7))[:, None, None]
    if rim: r = np.clip((c[..., 0] - c[..., 2] + 40) / 170, 0, 1)[..., None]; r = cv2.GaussianBlur(r, (0, 0), 3)[..., None]; f = f * (1 - r) + (.45 * np.array([255, 196, 40.]) + .55 * c) * r
    g = np.clip(cv2.GaussianBlur(m, (0, 0), 2.6) * 1.6, 0, 1) * (1 - m); c = c * (1 - (g * edge)[..., None])
    hi = np.clip(m - np.roll(m, 3, 0), 0, 1)[..., None]; f = f + (np.array([240, 250, 130.]) - f) * hi * .5
    return c * (1 - m[..., None]) + np.clip(f, 0, 255) * m[..., None]

def side(k, c, al):
    yl, xr, yr, x1 = SIDE[k]; E = lambda y: np.argmax(al[int(y)] > 128); e = E(yl); s = (yr - yl) / (xr - e); W = x1 - e
    c = erase(c, al, (e, int(min(yl - 48, yr - 60)), xr + 6, int(max(yl + 60, yr + 40)) if yr < yl - 20 else int(yr + 40)))
    def pt(u, v): x = e + u * W; return x, yl + s * (x - e) + v * 45
    for P in ([(.075, -1), (.215, -1), (.15, .92), (.02, .85)], [(.32, -1), (.49, -.98), (.385, .97), (.215, .95)], [(.70, -.92), (1.0, -.80), (.985, -.28), (.66, .98), (.575, .98)]):
        c = paint(c, [pt(*p) for p in P], *([(192, 204, 16)] if k == 'officer' else []))
    return c

def run(k, out=None):
    of = k == 'officer'; f = M + ('firstin-s-meet-r-c.webp' if of else f'iso/fig-{k}-u.webp'); a = np.array(Image.open(f).convert('RGBA')); a = a[:, ::-1].copy() if of else a; x, y, w, h = shell(a); s = int(w * 1.7); X, Y = x + w // 2 - s // 2, y + int(h * .62) - s // 2
    p = s; A = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); cr = A[Y + p:Y + p + s, X + p:X + p + s]
    # 투명한 바깥으로 색이 새지 않게 가장자리 색을 밖으로 늘려 둔다
    B = cv2.inpaint(cr[..., :3].copy(), (cr[..., 3] < 200).astype(np.uint8), 5, cv2.INPAINT_TELEA) if (cr[..., 3] < 200).any() else cr[..., :3]
    c0 = cv2.resize(B, (N, N), interpolation=cv2.INTER_CUBIC).astype(np.float32); al = cv2.resize(cr[..., 3], (N, N))
    hv = cv2.cvtColor(np.clip(c0, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV); al = np.where((hv[..., 1] > 85) | (hv[..., 2] > 235), al, 0).astype(np.uint8)   # 등 뒤 공기통(회색)은 옆선에서 뺀다
    al = cv2.morphologyEx(al, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); al[:, :150] = 0
    if k == 'cmdr-land':
        c = erase(c0, al, LANDBOX[0]); x0, y0, x1, y1 = LANDBOX[1]; h = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV); q = np.zeros((N, N), np.uint8)
        q[y0:y1, x0:x1] = ((h[..., 0] > 20) & (h[..., 0] < 75) & (h[..., 1] > 90))[y0:y1, x0:x1]; q = cv2.dilate(q, np.ones((17, 17), np.uint8)); c = cv2.inpaint(np.clip(c, 0, 255).astype(np.uint8), q, 9, cv2.INPAINT_TELEA).astype(np.float32)
        for P in LAND: c = paint(c, P)
    else: c = side(k, c0, al)
    d = cv2.resize(np.clip(c, 0, 255).astype(np.float32), (s, s), interpolation=cv2.INTER_AREA); m = (np.abs(c - c0).max(2) > 2).astype(np.float32); m = np.clip(cv2.resize(cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 2), (s, s), interpolation=cv2.INTER_AREA), 0, 1)[..., None]
    n = cr.copy().astype(np.float32); n[..., :3] = n[..., :3] * (1 - m) + d * m; A[Y + p:Y + p + s, X + p:X + p + s] = np.round(n); r = A[p:-p, p:-p]; r = r[:, ::-1] if of else r; Image.fromarray(r).save(M + ('firstin-s-meet-r-c-u5.webp' if of else f'iso/fig-{k}-u5.webp'), quality=92, method=6, alpha_quality=100); return r, (X, Y, s)

# 저녁 무전 뒷모습(정지 1 · 움직임 2) — 뒤쪽 기운 조각 둘과 뒷면 띠를 더한다. 좌표는 헬멧 껍데기 네모 안의 비율(hd3 그림에서 잼)
BACK = {'t-firstin-s-cmdr-hd3-d-u.webp': 90, 't-firstin-s-cmdr-act3-d-u-k.webp': 80, 't-firstin-s-cmdr-listen4-u-k.webp': 80,
        '../firstin-s-cmdr-hd3-d-u.webp': 92, '../firstin-s-cmdr-act3-d-u-k.webp': 80, '../firstin-s-cmdr-listen4-l-u-k.webp': 80}   # 아래 셋은 「실기평가표 해설」 두 교안이 쓴다
BX = [[(420, 425), (468, 433), (482, 505), (440, 500)], [(490, 437), (545, 442), (553, 512), (504, 508)], [(612, 444), (742, 428), (742, 490), (614, 514)]]
def back_frame(a, ref):
    x, y, w, h = ref; Z = 6; pad = 10; X, Y = max(0, x - pad), max(0, y - pad); c = a[Y:y + h + pad, X:x + w + pad]; big = cv2.resize(c[..., :3], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC).astype(np.float32); H, W = big.shape[:2]
    hv = cv2.cvtColor(c[..., :3], cv2.COLOR_RGB2HSV); k = (hv[..., 0] > 25) & (hv[..., 0] < 50) & (hv[..., 1] > 110) & (hv[..., 2] > 90) & (c[..., 3] > 200); col = np.median(c[..., :3][k], 0) if k.sum() > 8 else np.array([170, 190, 45])
    f = lambda p: ((x - X + (p[0] - 210) / 590 * w) * Z, (y - Y + (p[1] - 205) / 490 * h) * Z)
    for P in BX:
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array([f(p) for p in P]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = np.clip((cv2.GaussianBlur(m, (0, 0), 4).astype(float) - 100) / 60, 0, 1)
        g = np.clip(cv2.GaussianBlur(m, (0, 0), 3) * 1.5, 0, 1) * (1 - m) * .35; big = big * (1 - g[..., None]); L = cv2.GaussianBlur(big.mean(2), (0, 0), 14); L = (L / max(1, L[m > .5].mean())).clip(.75, 1.2)[..., None]; big = big * (1 - m[..., None]) + np.clip(col * .97 * L, 0, 255) * m[..., None]
    o = a.copy(); o[Y:y + h + pad, X:x + w + pad, :3] = cv2.resize(np.clip(big, 0, 255), (c.shape[1], c.shape[0]), interpolation=cv2.INTER_AREA); return o
def back(n):
    from PIL import ImageSequence
    im = Image.open(M + 'iso/' + n); F, D = [], []
    for f in ImageSequence.Iterator(im): F.append(np.array(f.convert('RGBA'))); D.append(f.info.get('duration', 0))
    B = np.array([shell(a) for a in F], float); G = B.copy()
    if len(F) > 4:   # 프레임마다 떨리지 않게 고르게
        k = np.array([1, 2, 3, 2, 1]) / 9
        for j in range(4): G[:, j] = np.convolve(np.pad(B[:, j], 2, 'edge'), k, 'valid')
        G[:, 2:] = np.median(B[:, 2:], 0)
    R = [Image.fromarray(back_frame(a, np.round(g).astype(int))) for a, g in zip(F, G)]; o = M + 'iso/' + n.replace('.webp', '-u5.webp')
    if len(R) > 1: R[0].save(o, save_all=True, append_images=R[1:], duration=D, loop=im.info.get('loop', 0), quality=BACK[n], method=4, alpha_quality=90)
    else: R[0].save(o, quality=BACK[n], method=6, alpha_quality=100)
    return n, len(R), os.path.getsize(M + 'iso/' + n), os.path.getsize(o), B.min(0).tolist(), B.max(0).tolist(), R[::max(1, len(R) // 6)][:7]
def climb(n='t-firstin-s-climb-u.webp'):   # 계단 오르기 띠 — 첫 칸(선 자세)은 그대로, 여덟 칸의 작은 헬멧
    a = np.array(Image.open(M + 'iso/' + n).convert('RGBA')); h = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2HSV); b = ((h[..., 0] > 95) & (h[..., 0] < 116) & (h[..., 1] > 95) & (h[..., 2] > 55) & (a[..., 3] > 200)).astype(np.uint8)
    _, _, S, _ = cv2.connectedComponentsWithStats(cv2.dilate(b, np.ones((5, 5)))); V = sorted(tuple(v[:4]) for v in S[1:] if v[2] > 28 and v[1] < 40 and v[0] > 120)
    Z = 8
    for x, y, w, hh in V:
        c = a[y:y + hh, x:x + w]; q = cv2.cvtColor(c[..., :3], cv2.COLOR_RGB2HSV); m = ((q[..., 0] > 27) & (q[..., 0] < 88) & (q[..., 1] > 60) & (c[..., 3] > 128)).astype(np.uint8); m[:, int(w * .62):] = 0; m = cv2.dilate(m, np.ones((3, 3)))
        r = np.where(m.any(1))[0]; k = (r[0] + r[-1]) / 2; e = np.argmax(c[int(k), :, 3] > 200) + 1.; L = w * .60 - e
        g = cv2.resize(cv2.inpaint(c[..., :3].copy(), m, 3, cv2.INPAINT_TELEA), None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC).astype(np.float32)
        for P in ([(.06, -1), (.21, -1), (.14, 1), (0, 1)], [(.32, -1), (.50, -1), (.39, 1), (.22, 1)], [(.66, -1.15), (.97, -1.1), (.95, -.6), (.68, .45), (.56, .5)]):
            t = np.zeros(g.shape[:2], np.uint8); cv2.fillPoly(t, [np.round(np.array([((e + u * L) * Z, (k + v * hh * .115) * Z) for u, v in P]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); t = np.clip((cv2.GaussianBlur(t, (0, 0), 3).astype(float) - 100) / 60, 0, 1)[..., None]; g = g * (1 - t) + np.array([196, 226, 28.]) * t
        c[..., :3] = cv2.resize(np.clip(g, 0, 255), (w, hh), interpolation=cv2.INTER_AREA)
    o = M + 'iso/' + n.replace('.webp', '-u5.webp'); Image.fromarray(a).save(o, quality=90, method=6, alpha_quality=100); return V
if __name__ == '__main__':
    climb()
    t = Image.open(M + 'iso/t-fig-cmdr-point-l-u.webp').size
    for n in BACK: back(n)
    for k in ['cmdr-land', *SIDE]: run(k); print(k)
    Image.open(M + 'iso/fig-cmdr-point-l-u5.webp').resize(t, Image.LANCZOS).save(M + 'iso/t-fig-cmdr-point-l-u5.webp', quality=90, method=6, alpha_quality=100)
    for a, b in (('re03', 're02'), ('re0-d3', 're0-d2')):   # 구조대원 옆모습은 해설집에서 이미 고친 판을 쓴다
        m = Image.open(M + f'firstin-s-{a}.png').convert('RGBA'); m.crop(m.getchannel('A').point(lambda v: 255 * (v > 8)).getbbox()).save(M + f'iso/t-firstin-s-{a}.webp', quality=90, method=6, alpha_quality=100)
