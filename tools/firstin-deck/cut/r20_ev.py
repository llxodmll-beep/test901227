# 39쪽 돌발 딜레마(2026-12-26 사용자 요청 "낙하물 있을때 옆에 전기차 열폭주"): B방면 골목 전기차의 열폭주 — 차 밑에서 옆 · 앞으로 뿜는 불줄기, 잿빛 흰 연기.
# → firstin-s-evfire.webp(현장 그림 위에 얹는 투명 조각 — 전봇대 자리는 비워 둔다) · firstin-s-lens-ev.webp(확대 화면). 3초 되풀이, 이음매 없음.
# 실제 전기차 화재를 재현한 그림이 아니라 상황을 알아보게 하는 연출이다.
import sys, cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
M = '/home/user/test901227/taestep/media/firstin-'; K = .6; OX, OY = 250, 760; W, H = int(1200 * K), int(1330 * K); N = 60
rg = np.random.default_rng(11)
def nz(n, s, seed):
    r = np.random.default_rng(seed); f = np.fft.fft2(r.standard_normal((n, n))); k = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]); a = np.real(np.fft.ifft2(f * np.exp(-(k * s) ** 2))); return ((a - a.mean()) / a.std()).astype(np.float32)
yy, xx = np.mgrid[-1:1:128j, -1:1:128j].astype(np.float32); R = np.hypot(xx, yy)
PUFF = []
for i in range(6):      # 연기 한 덩이: 가장자리가 울퉁불퉁하고 왼쪽 위가 밝다
    n = nz(128, 34, i); q = nz(128, 17, i + 50); a = np.clip((1 - R - .16 * n - .05 * q) * 1.7, 0, 1) * np.clip((1 - R) * 4, 0, 1); a = a * a * (3 - 2 * a); l = np.clip(.72 - .26 * yy - .12 * xx + .05 * n + .03 * q, .4, 1.06); PUFF.append(np.dstack([l, a]))
A = lambda x, y: ((x + OX) * K, (y + OY) * K)      # 전기차 그림 px → 도화지 px
SM = [dict(p=rg.random(), x=rg.uniform(20, 640), f=rg.random() < .26, r=rg.uniform(70, 135), v=rg.uniform(.85, 1.2), d=rg.uniform(-1, 1), rot=rg.uniform(0, 360), w=rg.uniform(-60, 60), t=int(rg.integers(6))) for _ in range(210)]
# 불줄기 나오는 곳(전기차 그림 px)과 방향: 옆 문턱 밑 3 · 앞 범퍼 밑 2
JET = [((150, 345), (-.80, .50), 330), ((235, 378), (-.70, .62), 430), ((310, 408), (-.62, .70), 350), ((480, 462), (.10, .92), 230), ((610, 440), (.62, .66), 290)]
JP = [dict(j=int(rg.integers(5)), p=rg.random(), c=int(rg.integers(2, 5)), s=rg.uniform(-1, 1), v=rg.uniform(.7, 1.15), r=rg.uniform(5, 11)) for _ in range(900)]
FL = Image.open(M + 's-flamev.webp'); FR = []
for i in range(N): FL.seek(i); FR.append(np.array(FL.convert('RGBA')).astype(np.float32))
def over(dst, rgb, a, x, y, inv=False):
    h, w = a.shape; x0, y0 = int(round(x)), int(round(y)); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0: return
    s = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0)); q = a[s][..., None]; d = dst[Y0:Y1, X0:X1]; d[..., :3] = d[..., :3] * (1 - q) + rgb[s] * q; d[..., 3:] = d[..., 3:] * (1 - q) + q      # 곱한 알파
def smoke(d, t, front):
    L = sorted(((t + s['p']) % 1, i) for i, s in enumerate(SM) if s['f'] == front)[::-1]
    for u, i in L:
        s = SM[i]; x = s['x'] + (150 if not front else 40) * u ** 1.2 + s['d'] * 70 * u + (120 if not front else 0); yb = (150 if not front else 340 + (s['x'] - 150) * .30); y = yb - (840 if not front else 420) * s['v'] * u ** .9; r = s['r'] * (.45 + 1.35 * u ** .7) * K
        a = min(u * 9, 1) * (1 - u) ** .8 * (.60 if not front else .20); n = max(int(2 * r), 8); m = cv2.resize(PUFF[s['t']], (n, n), interpolation=cv2.INTER_AREA)
        c = np.float32([224, 219, 232]) * (1 - u * .50) + np.float32([28, 14, 4]) * max(0, 1 - u * 7); X, Y = A(x, y); over(d, m[..., :1] * c, m[..., 1] * a, X - r, Y - r)
STOP = np.array([0, .22, .5, .78, 1.0]); COL = np.array([[120, 14, 0], [226, 66, 8], [255, 146, 28], [255, 222, 120], [255, 252, 236]], np.float32)
def fire(d, i):
    t = i / N; h = np.zeros((H, W), np.float32)
    for q in JP:
        (x, y), (dx, dy), L = JET[q['j']]; u = (t * q['c'] + q['p']) % 1; g = L * q['v'] * (.88 + .18 * np.sin(6.283 * (t * 5 + q['j'] * .21))) * (1 - (1 - u) ** 1.7); sp = q['s'] * (3 + 30 * u + 9 * np.sin(6.283 * (t * 3 + u * 1.7 + q['j'] * .3))); px, py = x + dx * g - dy * sp, y + dy * g * .62 + dx * sp * .5 - 95 * u ** 2.4
        X, Y = A(px, py); r = q['r'] * (.55 + 1.7 * u) * K; k = int(r * 3) + 2; ix, iy = int(X), int(Y)
        if k < ix < W - k and k < iy < H - k:
            gy, gx = np.mgrid[iy - k:iy + k + 1, ix - k:ix + k + 1]; al = (gx - X) * dx + (gy - Y) * dy * .62; ac = -(gx - X) * dy * .62 + (gy - Y) * dx; h[iy - k:iy + k + 1, ix - k:ix + k + 1] += (1 - u) ** 1.5 * .30 * np.exp(-(al / (r * 2.6)) ** 2 - (ac / (r * .62)) ** 2)
    e = 1 + .30 * cv2.resize(np.roll(NN, (i * 7) % 420, 0)[:H, :W] if NN.shape[0] >= H else NN, (W, H)); h = np.clip(1 - np.exp(-h * 1.05 * e), 0, 1)
    f = np.dstack([np.interp(h, STOP, COL[:, c]) for c in range(3)]).astype(np.float32); a = np.clip((h - .10) / .30, 0, 1); g = cv2.GaussianBlur(h, (0, 0), 26) * 1.3      # 둘레 바닥에 번지는 불빛
    over(d, np.full((H, W, 3), (255, 120, 40), np.float32), np.clip(g, 0, .5), 0, 0); over(d, f, a, 0, 0)
    for n, (x, y, w, fl, o) in enumerate(((170, 356, 210, 0, 0), (300, 402, 190, 1, 21), (520, 474, 180, 0, 37), (640, 448, 150, 1, 9), (60, 330, 140, 0, 44))):      # 차 밑에서 타오르는 실제 불꽃(레퍼런스 AI 영상)
        b = FR[(i + o) % N]; b = b[:, ::-1] if fl else b; w2 = int(w * K); b = cv2.resize(b, (w2, w2), interpolation=cv2.INTER_AREA); X, Y = A(x, y); over(d, b[..., :3], b[..., 3] / 255 * .95, X - w2 / 2, Y - w2 * .72)
NN = np.vstack([nz(420, 10, 5)] * 4); NN = np.hstack([NN, NN])
ev = np.array(Image.open(M + 's-ev.png').convert('RGBA')).astype(np.float32)
car = np.zeros((H, W, 4), np.float32); e2 = cv2.resize(ev, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); x0, y0 = [int(v) for v in A(0, 0)]; car[y0:y0 + e2.shape[0], x0:x0 + e2.shape[1]] = e2; CA = car[..., 3] / 255
def frame(i):
    t = i / N; ov = np.zeros((H, W, 4), np.float32); smoke(ov, t, False); keep = ov.copy(); ov *= (1 - CA)[..., None]      # 뒤쪽 연기는 차에 가린다
    f = np.zeros((H, W, 4), np.float32); smoke(f, t, True); fire(f, i)
    # 확대 화면: 배경 → 뒤 연기 → 차(저녁 색 + 아래쪽 불빛) → 앞 연기 · 불
    fl = .85 + .15 * np.sin(6.283 * t * 5); g = np.clip((np.mgrid[0:H, 0:W][0] / K - OY - 120) / 330, 0, 1)[..., None] * fl; c = car[..., :3] / 255; c = np.clip(c * np.float32([.66, .60, .80]) * (1 - .25 * g) + c * np.float32([1.0, .42, .10]) * g * .62, 0, 1) * 255
    L = BG.copy(); L = L * (1 - keep[..., 3:]) + keep[..., :3]; L = L * (1 - CA[..., None]) + c * CA[..., None]; L = L * (1 - f[..., 3:]) + f[..., :3]
    ov = ov * (1 - f[..., 3:]) + f; ed = np.ones((H, W), np.float32); px = [A(v, 0)[0] for v in PO]; X = np.arange(W, dtype=np.float32); ed *= 1 - np.clip(np.minimum(X - px[0] + .5, px[1] - X + .5), 0, 1)      # 앞에 선 전봇대
    top = np.clip(np.arange(H, dtype=np.float32) / 90, 0, 1)[:, None]; ov = ov * (ed * top)[..., None]; a = ov[..., 3:]; rgb = np.where(a > 1e-3, ov[..., :3] / np.maximum(a, 1e-3), 0)
    ov = np.dstack([rgb.clip(0, 255), a * 255]).clip(0, 255).astype(np.uint8); return cv2.resize(ov, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA), L.clip(0, 255).astype(np.uint8)[LC[1]:LC[3], LC[0]:LC[2]]
S0 = 172 / 702.; PO = ((753.5 - 740) / S0, (777.5 - 740) / S0)
sc = np.array(Image.open(M + 'g-entry-n-i-c9.jpg')).astype(np.float32); BG = cv2.warpAffine(sc, np.float32([[K / S0, 0, (OX - 740 / S0) * K], [0, K / S0, (OY - 579 / S0) * K]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); 
# 배경의 전봇대 · 작은 차는 지우고 흐리게(가까이 당겨 본 느낌)
m = np.zeros((H, W), np.uint8); m[:, int(A(PO[0] - 14, 0)[0]):int(A(PO[1] + 14, 0)[0])] = 255; q = cv2.resize(BG, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).astype(np.uint8); BG = cv2.resize(cv2.inpaint(q, cv2.resize(m, q.shape[1::-1], interpolation=0), 5, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
sh = np.zeros((H, W), np.float32); cv2.fillPoly(sh, [np.int32([A(*p) for p in ((10, 350), (100, 340), (330, 420), (400, 500), (700, 440), (700, 480), (420, 530), (310, 500), (20, 385))])], 1.); BG = cv2.GaussianBlur(BG, (0, 0), 5) * (1 - .6 * cv2.GaussianBlur(sh, (0, 0), 9))[..., None]
LC = [int(v) for v in (*A(-190, -270), *A(810, 590))]
def burnt():
    """41쪽부터: 불이 꺼진 뒤의 전기차(그을리고 창이 검은 차체 + 바닥 그을음) → firstin-g-*-c11 · c12"""
    k = .683 * 1672 / 1920; I_ = (1, 0, 0); Wf = (k, -79 * 1672 / 1920, 87 * 1672 / 1920 - 5 * k); Z = (1.8, -689 * 1.8, None)
    al = cv2.dilate(cv2.copyMakeBorder(ev[..., 3] / 255, 12, 12, 12, 12, cv2.BORDER_CONSTANT), np.ones((9, 9)))      # 밝은 테가 남지 않게 조금 넓게
    q = nz(702, 40, 9)[:493]; q2 = nz(702, 6, 10)[:493]
    for n, v, (a, tx, ty) in (('entry-n-i', 'c9 c10', I_), ('rescue-n-i', 'c10', I_), ('handover2-n-i', 'c10', I_), ('cmd-n-i', 'c10', I_), ('cmd-w-f-i', 'c10', Wf), ('cutz2-n-h', 'c6 c7', Z)):
        for c in v.split():
            im = cv2.imread(M + 'g-%s-%s.jpg' % (n, c)).astype(np.float32); h, w = im.shape[:2]
            T = np.float32([[S0 * a, 0, 740 * a + tx], [0, S0 * a, 579 * a + ty]]) if n[:4] != 'cutz' else np.float32([[S0 * 1.8, 0, (740 - 689) * 1.8], [0, S0 * 1.8, (579 - 5 - 153) * 1.8 + 5]])
            wp = lambda m: cv2.warpAffine(m.astype(np.float32), T, (w, h), flags=cv2.INTER_AREA); m = cv2.warpAffine(al.astype(np.float32), np.float32([[T[0, 0], 0, T[0, 2] - 12 * T[0, 0]], [0, T[1, 1], T[1, 2] - 12 * T[1, 1]]]), (w, h), flags=cv2.INTER_AREA); ql, qf = wp(q), wp(q2)
            y_, x_ = np.mgrid[0:h, 0:w].astype(np.float32); X = (x_ - T[0, 2]) / T[0, 0]; Y = (y_ - T[1, 2]) / T[1, 1]; po = np.clip(np.minimum(X - PO[0], PO[1] - X) * T[0, 0] + .5, 0, 1); m = m * (1 - po)
            gr = np.clip(1.25 - np.hypot((X - 340) / 520, (Y - 400) / 230), 0, 1) ** .8 * .62 * (1 - po) * (1 - m); im *= 1 - gr[..., None]
            L = im.mean(2) / 255; t = (L ** 1.5 * 74 + 13 + 5 * ql + 2 * qf).clip(6, 90)[..., None] * np.float32([1.0, .90, .95]); im = im * (1 - m[..., None]) + t * m[..., None]
            o = {'c9': 'c11', 'c6': 'c11', 'c10': 'c12', 'c7': 'c12'}[c]; cv2.imwrite(M + 'g-%s-%s.jpg' % (n, o), im.clip(0, 255), [1, 92])
if __name__ == '__main__' and 'burnt' in sys.argv: burnt(); raise SystemExit
if __name__ == '__main__':
    T = 'test' in sys.argv; I = [5, 35] if T else range(N)
    with ProcessPoolExecutor(3) as P: r = list(P.map(frame, I))
    if T:
        z = Image.new('RGB', (1500, 1100), (92, 84, 116)); 
        for j, (o, l) in enumerate(r): o = Image.fromarray(o); z.paste(o, (j * 480, 0), o); z.paste(Image.fromarray(l), (j * 610, 560))
        z.save('/tmp/claude-0/s/007334237680/scratchpad/z.jpg', quality=90); print(o.size, l.shape)
    else:
        for n, k, ql in (('s-evfire', 0, 40), ('s-lens-ev', 1, 66)): f = [Image.fromarray(x[k]) for x in r]; f[0].save(M + n + '.webp', save_all=True, append_images=f[1:], duration=50, loop=0, quality=ql, method=4); import os; print(n, f[0].size, os.path.getsize(M + n + '.webp') // 1024, 'KB')
