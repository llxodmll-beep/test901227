"""40쪽 B 「전기차를 먼저 막는다」 — 질식소화덮개 · 이동식 소화수조(2026-12-27 사용자 요청). 입체 모형 = town/evcover3d.py 렌더(그림판 1100×900 의 60%, 전기차 그림 왼쪽 위 = 200,190).
  EVC=<덮개 폴더> EVP=<수조 폴더 1:2:…> python3 r50_evops.py [시험 그림]
  → firstin-s-lens-cover.webp(덮개를 씌움, 한 번) · firstin-s-lens-pool.webp(수조를 세우고 물을 채움, 한 번) · firstin-s-covered.webp(현장 그림 위에 놓는 덮인 전기차) · firstin-s-ch-ev.webp(선택 상자 띠: 방수 → 덮개 → 수조 되풀이)
  순서는 YTN 2024-08-08 소방 훈련 보도(물 → 덮개 → 수조) — 세부 절차는 확인 필요"""
import os, sys, glob, math, cv2, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(HERE, 'r20_ev.py'), encoding='utf-8').read(); av = sys.argv; sys.argv = ['x']; exec(compile(src[:src.index("if __name__ == '__main__' and 'burnt'")], 'r20', 'exec')); sys.argv = av
BX0, BY0 = [int(round(v)) for v in A(-200, -190)]      # 렌더 그림판이 놓이는 자리(도화지 px)
TONE = np.float32([.84, .79, .93]); rd = lambda p: np.array(Image.open(p).convert('RGBA')).astype(np.float32)
CV = [rd(p) for p in sorted(glob.glob(os.environ['EVC'] + '/cover_*.png'))]; PF = {}
for d in os.environ['EVP'].split(':'):
    for p in glob.glob(d + '/pool_*.png'): PF[int(p[-7:-4])] = p
PL = [rd(PF[k]) for k in sorted(PF) if k % 2 == 0]; PK = [k for k in sorted(PF) if k % 2 == 0]
def split(r, j=99):      # 그림자(검은 화소)와 물건을 나눈다
    lum = r[..., :3].max(2); o = np.clip((lum - 26) / 26, 0, 1); a = r[..., 3] / 255; k = cv2.morphologyEx((o * a > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); k2 = cv2.morphologyEx((o * a > .3).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((19, 19), np.uint8)) * (np.mgrid[0:r.shape[0], 0:r.shape[1]][0] > 250) * (j < 36); k = np.maximum(k, k2.astype(np.uint8)); hole = (k > 0) & (o * a < .9); c = r[..., :3].copy()
    if hole.any(): c = cv2.inpaint(c.clip(0, 255).astype(np.uint8), cv2.dilate(hole.astype(np.uint8), np.ones((3, 3))), 3, cv2.INPAINT_TELEA).astype(np.float32) * .45 + c * .0 + cv2.GaussianBlur(cv2.inpaint(c.clip(0, 255).astype(np.uint8), cv2.dilate(hole.astype(np.uint8), np.ones((3, 3))), 3, cv2.INPAINT_TELEA).astype(np.float32), (0, 0), 1) * .40; full = r[..., :3]; w = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), .8)[..., None]; c = full * (1 - w) + c * w
    al = np.maximum(o * a, np.where(hole, 1, 0)); al = np.maximum(al, np.where(k > 0, a, 0))
    if j < 36:      # 바닥에 깔린 첫 자락의 거뭇한 얼룩(모형이 바닥과 맞닿은 자국)을 둘레 천 색으로
        on = al > .5; h_ = len(al); bt = np.where(on.any(0), h_ - 1 - on[::-1].argmax(0), 0); yy_ = np.arange(h_)[:, None]; fl = on & (yy_ > bt - 62) & (yy_ < bt - 2) & (yy_ > 300); u8 = c.clip(0, 255).astype(np.uint8); md = cv2.GaussianBlur(cv2.medianBlur(u8, 25), (0, 0), 2).astype(np.float32); bad = fl & (c.max(2) < md.max(2) * .90) & (md.max(2) > 90); w = np.clip(cv2.GaussianBlur(cv2.dilate(bad.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .9), 0, 1)[..., None]; c = c * (1 - w) + md * w
    s = a * (1 - al); top = np.clip(np.arange(len(al)) / 16., 0, 1)[:, None]; al = al * top
    if j < 22: q = np.zeros(al.shape, np.float32); q[236:282, :112] = 1; s = s * (1 - np.clip(cv2.GaussianBlur(q, (0, 0), 9) * 1.5, 0, 1))      # 차 뒤에 뻗친 막대 그림자
    return c, al, s
def seal(c, al, w, foot):      # 자락이 바닥까지 닿게 아래쪽을 늘인다(w = 0~1)
    if w <= 0: return c, al
    h, W_ = al.shape; yy = np.arange(h, dtype=np.float32); mx = np.tile(np.arange(W_, dtype=np.float32), (h, 1)); my = np.tile(yy[:, None], (1, W_)); on = al > .5; bot = np.where(on.any(0), h - 1 - on[::-1].argmax(0), 0).astype(np.float32); tgt = np.maximum(foot, bot); xs = np.arange(W_); use = (xs > 92) & (xs < 600) & (bot > 0); d = np.where(use, tgt - bot, 0); d = cv2.GaussianBlur(d[None].astype(np.float32), (0, 0), 7)[0] * w; b = cv2.GaussianBlur(bot[None], (0, 0), 2)[0]; H0 = 95.
    y1 = b + d; y0 = b - H0; t = np.clip((my - y0) / np.maximum(y1 - y0, 1), 0, 1.4); m2 = np.where((my > y0) & (d > .5), y0 + t * H0, my).astype(np.float32); return cv2.remap(c, mx, m2, cv2.INTER_LINEAR), cv2.remap(al, mx, m2, cv2.INTER_LINEAR)
ea = car[..., 3]; FT = np.where((ea > 60).any(0), H - 1 - (ea > 60)[::-1].argmax(0), 0).astype(np.float32); foot = np.zeros(660, np.float32); foot[:] = [FT[min(BX0 + i, W - 1)] - BY0 + 3 if 0 <= BX0 + i < W else 0 for i in range(660)]; foot = cv2.dilate(foot[None], np.ones((1, 41)))[0]
def paste(L, c, al, sh):
    h, w = al.shape; x0, y0, x1, y1 = max(BX0, 0), max(BY0, 0), min(BX0 + w, W), min(BY0 + h, H); s = (slice(y0 - BY0, y1 - BY0), slice(x0 - BX0, x1 - BX0)); d = L[y0:y1, x0:x1]; d *= 1 - (sh[s] * .85)[..., None]; L[y0:y1, x0:x1] = d * (1 - al[s][..., None]) + c[s] * TONE * al[s][..., None]
soot = nz(702, 40, 9); _t = cv2.resize(soot[:493], (e2.shape[1], e2.shape[0])); T_ = np.zeros((H, W), np.float32); T_[y0:y0 + e2.shape[0], x0:x0 + e2.shape[1]] = _t
def base(i, fk, sk, carw=1.):      # fk = 불 세기, sk = 연기 세기
    t = (i % N) / N; L = BG.copy(); o = np.zeros((H, W, 4), np.float32)
    if sk > .02: smoke(o, t, False); o *= sk; L = L * (1 - o[..., 3:]) + o[..., :3]
    c = car[..., :3] * np.float32([.66, .60, .80]); lo = np.clip((np.mgrid[0:H, 0:W][0] / K - OY - 150) / 260 + .22 * T_, 0, 1)[..., None] * .72; c = c * (1 - lo) + c.mean(2, keepdims=True) * .30 * lo; a = CA[..., None] * carw; L = L * (1 - a) + c * a
    return L, t
def front(L, i, fk, sk):
    if fk > .02: f = np.zeros((H, W, 4), np.float32); fire(f, i % N); f *= fk; L = L * (1 - f[..., 3:]) + f[..., :3]
    if sk > .02: f = np.zeros((H, W, 4), np.float32); smoke(f, (i % N) / N, True); f *= sk; L = L * (1 - f[..., 3:]) + f[..., :3]
    return L
ez = lambda u: float(np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1)))
def cover(i, j):
    fk = .85 * (1 - ez(j / 16)); sk = .75 * (1 - .8 * ez((j - 8) / 26)); L, t = base(i, fk, sk); L = front(L, i, fk, 0); c, al, sh = split(CV[j], j); c, al = seal(c, al, ez((j - 27) / 14), foot); paste(L, c, al, sh); return front(L, i, 0, sk * .5)
def pool(i, j):
    k = PK[j]; sk = .16 * (1 - ez((k - 14) / 30)); L, t = base(i, 0, sk, 0); c, al, sh = split(PL[j])
    if k < 10: c0, a0, s0 = split(CV[-1]); c0, a0 = seal(c0, a0, 1, foot); paste(L, c0, a0 * (1 - ez(k / 9)), s0 * (1 - ez(k / 9)))
    paste(L, c, al, sh); L = front(L, i, 0, sk)
    if 13 <= k <= 47: hose(L, i, ez((k - 13) / 3) * (1 - ez((k - 44) / 3)))
    return L
def hose(L, i, a):      # 물을 채우는 물줄기: 오른쪽 위에서 수조로
    o = np.zeros((H, W), np.float32); r = np.random.default_rng(i); p0, p1 = np.float32(A(845, -90)), np.float32(A(690, 214)); u = np.linspace(0, 1, 40); X = p0[0] + (p1[0] - p0[0]) * u; Y = p0[1] + (p1[1] - p0[1]) * u ** 1.9
    for s in range(5): q = np.int32(np.stack([X + (s - 2) * 1.7 * (1 + u) + r.normal(0, .6, 40), Y + r.normal(0, .5, 40)], 1) * 8); cv2.polylines(o, [q], False, float(.5 + .5 * r.random()), 2, cv2.LINE_AA, 3)
    for s in range(70): v = r.random(); x, y = p1[0] + r.normal(0, 11), p1[1] - abs(r.normal(0, 9)); cv2.circle(o, (int(x * 8), int(y * 8)), int((.6 + 1.5 * v) * 8), .9, -1, cv2.LINE_AA, 3)
    g = np.clip(cv2.GaussianBlur(o, (0, 0), .8) + cv2.GaussianBlur(o, (0, 0), 4) * .5, 0, .95)[..., None] * a; L[:] = L * (1 - g) + np.float32([226, 240, 252]) * g
def wet(i):      # 방수 단계: 불이 난 전기차에 물줄기가 쏟아지고 김이 오른다
    L, t = base(i, .9, .8); L = front(L, i, .8, 0); o = np.zeros((H, W), np.float32); r = np.random.default_rng(i); p0, p1 = np.float32(A(860, -40)), np.float32(A(330, 330)); u = np.linspace(0, 1, 60); X = p0[0] + (p1[0] - p0[0]) * u; Y = p0[1] + (p1[1] - p0[1]) * u ** 1.7
    for s in range(16): w = r.normal(0, 1); q = np.int32(np.stack([X + w * (2 + 9 * u) + r.normal(0, .5, 60), Y + w * (1 + 5 * u) + r.normal(0, .5, 60)], 1) * 8); cv2.polylines(o, [q], False, float(.25 + .35 * r.random()), 2 if s % 3 else 3, cv2.LINE_AA, 3)
    for s in range(420): a, v = r.uniform(0, 6.283), abs(r.normal(0, 1)); x, y = p1[0] + math.cos(a) * v * 46, p1[1] + math.sin(a) * v * 22 - 12 * v; cv2.circle(o, (int(x * 8), int(y * 8)), int((.5 + 1.3 * r.random()) * 8), float(r.uniform(.4, .9)), -1, cv2.LINE_AA, 3)
    g = np.exp(-(((np.mgrid[0:H, 0:W][1] - p1[0]) / 85) ** 2 + ((np.mgrid[0:H, 0:W][0] - p1[1] + 14) / 42) ** 2)) * (.42 + .10 * np.sin(6.283 * t * 4)); g = np.clip(cv2.GaussianBlur(o, (0, 0), .7) + cv2.GaussianBlur(o, (0, 0), 5) * .6 + g, 0, .92)[..., None].astype(np.float32); return cut(front(L * (1 - g) + np.float32([228, 240, 252]) * g, i, 0, .5))
cut = lambda L: L.clip(0, 255).astype(np.uint8)[LC[1]:LC[3], LC[0]:LC[2]]
JC = list(range(len(CV))); RP = [j for j, k in enumerate(PK) if k >= 46]; JP_ = list(range(len(PL))) + RP * 3
def job(a):
    f, i, j = a
    return wet(i) if f == 'w' else cut((cover if f == 'c' else pool)(i, j))
def save(fr, n, d, loop, q=80): f = [Image.fromarray(x) for x in fr]; f[0].save(M + n + '.webp', save_all=True, append_images=f[1:], duration=d, loop=loop, quality=q, method=4); print(n, f[0].size, len(f), os.path.getsize(M + n + '.webp') // 1024, 'KB')
if __name__ == '__main__':
    if len(sys.argv) > 1:
        J = [('w', 10, 0), ('c', 8, 8), ('c', 16, 17), ('c', 28, 27), ('c', 40, len(CV) - 1), ('p', 3, 2), ('p', 20, 9), ('p', 40, len(PL) - 1)]
        with ProcessPoolExecutor(3) as P: r = list(P.map(job, J))
        h, w = r[0].shape[:2]; z = Image.new('RGB', (w * 4, h * 2)); [z.paste(Image.fromarray(x), (n % 4 * w, n // 4 * h)) for n, x in enumerate(r)]; z.save(sys.argv[1], quality=90); sys.exit()
    with ProcessPoolExecutor(3) as P: C = list(P.map(job, [('c', n, j) for n, j in enumerate(JC)])); Q = list(P.map(job, [('p', n + len(JC), j) for n, j in enumerate(JP_)]))
    save([C[0]] * 3 + C, 's-lens-cover', [70] * (len(C) + 2) + [4000], 1); save(Q, 's-lens-pool', [85] * (len(Q) - 1) + [4000], 1)
    c, al, sh = split(CV[-1]); c, al = seal(c, al, 1, foot); X = (np.arange(660) + BX0) / K - OX; po = np.clip(np.minimum(X - PO[0], PO[1] - X) * K + .5, 0, 1); a = np.maximum(al, sh * .8) * (1 - po); g = np.where(al[..., None] > .02, c * TONE * .92, 12); Image.fromarray(np.dstack([g, a * 255]).clip(0, 255).astype(np.uint8), 'RGBA').save(M + 's-covered.webp', quality=92)
    # 선택 상자 B 의 세 칸(172×180 ×2): 물 → 덮개 → 수조
    with ProcessPoolExecutor(3) as P: G_ = list(P.map(wet, range(0, N, 2)))
    pn = lambda L, x: cv2.resize(L[24:, x:x + 459], (344, 360), interpolation=cv2.INTER_AREA)
    def card(fr, n, d, q=80):
        m = Image.new('L', (344 * 4, 360 * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, 344 * 4 - 1, 360 * 4 - 1), 72, 255); m = m.resize((344, 360), Image.LANCZOS); f = []
        for x in fr: im = Image.fromarray(x); im.putalpha(m); f.append(im)
        f[0].save(M + 's-ch-%s.webp' % n, save_all=True, append_images=f[1:], duration=d, loop=0, quality=q, method=4); print(n, len(f), os.path.getsize(M + 's-ch-%s.webp' % n) // 1024, 'KB')
    card([pn(x, 60) for x in G_], 'ev1', 100); c2 = [pn(x, 60) for x in C[::2]]; card(c2, 'ev2', [140] * (len(c2) - 1) + [2200]); c3 = [pn(x, 70) for x in Q[::2]]; card(c3, 'ev3', [150] * (len(c3) - 1) + [1200])
