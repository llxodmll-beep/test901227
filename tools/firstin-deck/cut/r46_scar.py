"""40쪽 낙하물이 떨어진 뒤 B방면 벽에 남는 자국(2026-12-27 사용자 요청 「낙하 되면 B면 벽면에 외장재 빠진 흔적이 실감나게」).
벽면은 배경(firstin-g-entry-nw-h-c9h.jpg)의 3층 뒤쪽 창 옆. 벽 기울기(가로 1에 세로 1.02)를 편 평면에서 그리고 다시 기울인다.
  → firstin-s-scar-a.webp(처음 떨어진 자리) · -b.webp(또 떨어져 넓어진 자리). 배경 좌표 네모 = BOX"""
import os, cv2, numpy as np
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../taestep/media/'); BOX = (586, 396, 668, 640); K = 10; SL = 1.02; X1 = 662      # 배경 1px = K px, X1 = 건물 모서리
W, H = (BOX[2] - BOX[0]) * K, (BOX[3] - BOX[1]) * K; FH = H + 400; rng = np.random.RandomState(4)
def fbm(h, w, ss, seed): r = np.random.RandomState(seed); return sum(a * (lambda q: q / q.std())(cv2.GaussianBlur(r.randn(h, w).astype(np.float32), (0, 0), s)) for s, a in ss)
gx = lambda x: (x - BOX[0]) * K; gy = lambda y: (y - BOX[1]) * K      # 편 평면의 y = 모서리(X1)에서 본 배경 y
def mask(polys, j=5, seed=1):
    m = np.zeros((FH, W), np.float32); r = np.random.RandomState(seed)
    for p in polys:
        o = []
        for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
            n = max(2, int(np.hypot(c - a, d - b) * K / 16)); [o.append((gx(a + (c - a) * i / n) + r.randn() * j * (i > 0), gy(b + (d - b) * i / n) + r.randn() * j * (i > 0))) for i in range(n)]
        t = np.zeros((FH, W), np.uint8); cv2.fillPoly(t, [np.int32(np.float32(o) * 8)], 255, cv2.LINE_AA, 3); m = np.maximum(m, t / 255.)
    return m
# 편 평면(배경 px): 3층 벽 = y 482~574, 창 = x 609~621 · y 497~530. 타일 줄눈 x 633 · 649, y 500 · 519 · 538 · 556
A_ = [[(625, 503), (633, 501), (634, 493), (648, 491), (650, 500), (659, 502), (658, 517), (654, 522), (660, 535), (659, 554), (650, 553), (648, 569), (634, 570), (633, 557), (626, 555), (624, 538), (628, 530), (623, 518)]]
B_ = A_ + [[(634, 552), (633, 571), (603, 570), (604, 560), (611, 556), (612, 545), (620, 541), (626, 543)], [(627, 588), (640, 586), (650, 589), (651, 604), (641, 609), (640, 620), (628, 617), (629, 604), (624, 599)]]
def build(polys, name, win):
    m = mask(polys, 4.5); L = np.zeros((FH, W, 4), np.float32); yy, xx = np.mgrid[0:FH, 0:W]
    def over(col, a): a = a[..., None]; L[..., :3] = L[..., :3] * (1 - a) + np.float32(col) * a if np.ndim(col) < 3 else L[..., :3] * (1 - a) + col * a; L[..., 3:] = L[..., 3:] * (1 - a) + a
    big = cv2.GaussianBlur(cv2.dilate(m, np.ones((41, 41))), (0, 0), 26); n0 = fbm(FH, W, ((60, 1), (22, .6), (8, .35)), 3) / 1.3
    over((38, 32, 40), np.clip(big * (.42 + .20 * n0), 0, .62) * (1 - m))      # 둘레의 먼지 · 그을음
    st = cv2.GaussianBlur(m, (1, 1), 0); st = np.maximum.accumulate(st * np.float32(1), 0) * 0
    for x in range(0, W, 7):      # 아래로 흘러내린 먼지 줄
        c = np.nonzero(m[:, x] > .5)[0]
        if len(c) and rng.rand() < .75: l = int(rng.uniform(60, 420)); y = c.max(); q = np.linspace(1, 0, l) ** 1.4 * rng.uniform(.12, .42); e = min(FH, y + l); st[y:e, max(0, x - 3):x + 4] = np.maximum(st[y:e, max(0, x - 3):x + 4], q[:e - y, None])
    over((52, 45, 52), cv2.GaussianBlur(st, (0, 0), 3) * (1 - m))
    g = fbm(FH, W, ((50, .8), (14, .6), (4, .5), (1.4, .5)), 8); con = np.float32([104, 97, 106]) + g[..., None] * np.float32([11, 11, 11])      # 드러난 콘크리트
    for y in np.arange(486, 640, 9.6):      # 외장재를 물던 가로 철물
        t = np.clip(1 - np.abs(yy - gy(y)) / 9, 0, 1)[..., None]; con = con * (1 - .8 * t) + (np.float32([150, 148, 158]) - 60 * (yy > gy(y) + 2)[..., None]) * .8 * t
    for x in np.arange(605, 662, 8):
        for y in np.arange(490, 640, 9.6):      # 접착 모르타르 덩이
            if rng.rand() < .26: continue
            c = (int(gx(x + rng.uniform(-1.4, 1.4))), int(gy(y + 4.6 + rng.uniform(-1, 1)))); d = np.zeros((FH, W), np.uint8); r0 = rng.uniform(17, 29); cv2.ellipse(d, c, (int(r0), int(r0 * rng.uniform(.75, 1.05))), 0, 0, 360, 255, -1, cv2.LINE_AA); d = np.clip(cv2.GaussianBlur(d.astype(np.float32) / 255, (0, 0), 3) * 1.6 - .3 + .10 * g, 0, 1); sh = np.roll(np.roll(d, 7, 0), 5, 1); con = con * (1 - .45 * np.clip(sh - d, 0, 1)[..., None]); lit = 158 + g * 9 - (yy - c[1]) * .7; con = con * (1 - d[..., None]) + (lit[..., None] * np.float32([1., .96, .97])).clip(60, 205) * d[..., None]
    dx, dy = 13, 24; inn = np.clip(m - np.roll(np.roll(m, dy, 0), dx, 1), 0, 1); con = con * (1 - .66 * cv2.GaussianBlur(inn, (0, 0), 7)[..., None] * 1.0); con = con * (1 - .30 * np.clip(cv2.GaussianBlur(m, (0, 0), 34) * -1 + .85, 0, 1)[..., None])
    con = cv2.medianBlur(con.clip(34, 200).astype(np.uint8), 5).astype(np.float32) * np.float32([1.02, .90, 1.0])      # 저녁빛 벽과 같은 보랏빛으로
    L[..., :3] = L[..., :3] * (1 - m[..., None]) + con * m[..., None]; L[..., 3:] = L[..., 3:] * (1 - m[..., None]) + m[..., None]
    lip = np.clip(m - np.roll(np.roll(m, -11, 0), -7, 1), 0, 1); lip = cv2.GaussianBlur(lip, (0, 0), .8); tc = np.float32([198, 164, 178]) + g[..., None] * 7; L[..., :3] = L[..., :3] * (1 - lip[..., None]) + tc * lip[..., None]      # 아래 · 오른쪽 가장자리에 타일 두께가 밝게 보인다
    ed = np.clip(cv2.dilate(m, np.ones((5, 5))) - m, 0, 1); over((58, 44, 54), ed * .75)
    ck = np.zeros((FH, W), np.uint8); r = np.random.RandomState(12)      # 금: 가장자리에서 옆 타일로
    for p in polys:
        for i in range(0, len(p), 2):
            x, y = gx(p[i][0]), gy(p[i][1]); cx, cy = np.mean([[gx(q[0]), gy(q[1])] for q in p], 0); an = np.arctan2(y - cy, x - cx); q = [(x, y)]
            for _ in range(r.randint(3, 7)): an += r.randn() * .45; l = r.uniform(14, 34); q.append((q[-1][0] + np.cos(an) * l, q[-1][1] + np.sin(an) * l))
            [cv2.line(ck, tuple(int(v * 8) for v in a), tuple(int(v * 8) for v in b), 255, max(1, 5 - k_), cv2.LINE_AA, 3) for k_, (a, b) in enumerate(zip(q, q[1:]))]
    ck = cv2.GaussianBlur(ck, (0, 0), .9).astype(np.float32) / 255 * (1 - m); over((62, 46, 58), ck * .85); hl = np.clip(np.roll(np.roll(ck, 3, 0), 3, 1) - ck, 0, 1); over((236, 204, 208), hl * .45)
    if win:      # 깨진 창: 어두운 구멍 + 남은 유리 조각
        x0, x1, y0, y1 = gx(609.4), gx(620.6), gy(499), gy(528.5); t = np.zeros((FH, W), np.uint8); cv2.rectangle(t, (int(x0), int(y0)), (int(x1), int(y1)), 255, -1); t = t / 255.; over((16, 14, 22), t.astype(np.float32) * .96); gl = np.zeros((FH, W, 4), np.float32); w_, h_ = x1 - x0, y1 - y0
        for p in ([(0, 0), (.62, 0), (.40, .10), (.22, .30), (0, .42)], [(1, .18), (1, .62), (.74, .44), (.82, .30)], [(0, 1), (0, .70), (.20, .82), (.34, .68), (.52, .90), (.80, .78), (1, .92), (1, 1)]):
            q = np.int32([[(x0 + a * w_) * 8, (y0 + b * h_) * 8] for a, b in p]); s = np.zeros((FH, W), np.uint8); cv2.fillPoly(s, [q], 255, cv2.LINE_AA, 3); s = s.astype(np.float32) / 255; over((62, 78, 112), s * .85); e = np.zeros((FH, W), np.uint8); cv2.polylines(e, [q], True, 255, 3, cv2.LINE_AA, 3); over((150, 172, 200), e.astype(np.float32) / 255 * .6)
    F = L.copy(); Mx = np.float32([[1, 0, 0], [SL, 1, -SL * gx(X1)]]); F[..., :3] *= F[..., 3:]; F = cv2.warpAffine(F, Mx, (W, H), flags=cv2.INTER_AREA); keep = np.clip((gx(X1 - .4) - np.arange(W)) / 6., 0, 1)[None, :, None]; F = F * keep; F[..., :3] /= np.maximum(F[..., 3:], .004); F[..., 3] *= 255; im = Image.fromarray(F.clip(0, 255).astype(np.uint8)).resize((W * 4 // K, H * 4 // K), Image.LANCZOS); im.save(M + name, quality=93, method=6); return im
a, b = build(A_, 'firstin-s-scar-a.webp', True), build(B_, 'firstin-s-scar-b.webp', True); print(a.size, BOX)
if 'T' in os.environ:
    p = Image.open(M + 'firstin-g-entry-nw-h-c9h.jpg').convert('RGB').crop((540, 330, 760, 660)).resize((880, 1320), Image.LANCZOS); z = Image.new('RGB', (1770, 1320)); z.paste(p, (0, 0)); z.paste(p, (890, 0)); [z.paste(q, (x + (BOX[0] - 540) * 4, (BOX[1] - 330) * 4), q) for q, x in ((a, 0), (b, 890))]; z.save(os.environ['T'], quality=92)
