# 사용자 PC(이미지 생성 세션)가 그린 그림 9장(claude/firstin-plates e295abd)을 교안 조각으로: python3 tools/firstin-deck/cut/r3_new9.py <그림 폴더>
import sys; SRC = sys.argv[1]
import cv2, numpy as np, random
exec(open('tools/firstin-deck/cut/r3_bake.py', encoding='utf-8').read().split("st, rq = rd(")[0])
G_ = M + 'g-'; S_ = M + 's-'
def spd(s, k=1.2, kp=.22): f = s[..., :3].astype(np.float32); d = grade(f.clip(0, 255).astype(np.uint8), k) * 255; return np.dstack([d * (1 - kp) + f * kp, s[..., 3]]).clip(0, 255).astype(np.uint8)
def cutw(n):
    """흰 바탕을 뗀다(바깥에서 이어진 흰색만 — 반사띠 · 유리의 흰색은 남긴다)"""
    a = cv2.imread(SRC + n + '.png'); w = (a.min(2) > 240).astype(np.uint8); k, lab = cv2.connectedComponents(w, connectivity=4); b = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); bg = np.isin(lab, b[b > 0]); cs, _, st, _ = cv2.connectedComponentsWithStats((w & ~bg).astype(np.uint8)), 0, 0, 0
    n_, l2, s2, _ = cs; big = [i for i in range(1, n_) if s2[i, 4] > 900]                                  # 팔 · 다리 사이에 갇힌 흰 바탕
    bg |= np.isin(l2, big) if HOLES.get(n) else False
    m = cv2.GaussianBlur(cv2.erode((~bg).astype(np.uint8), np.ones((3, 3))).astype(np.float32), (0, 0), 1.0)[..., None]; f = a.astype(np.float32); f = np.where(m > .02, (f - 255 * (1 - m)) / np.maximum(m, .3), f); return np.dstack([f.clip(0, 255), m * 255])
HOLES = {'o-nozzle': 1, 'o-entry4': 1, 'o-rescue4': 1}
def scale(s, k): al = s[..., 3:] / 255; p = np.dstack([s[..., :3] * al, s[..., 3]]); p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); al = p[..., 3:] / 255; return np.dstack([np.where(al > .003, p[..., :3] / np.maximum(al, .003), 0), p[..., 3]])
def crop(s): ys, xs = np.where(s[..., 3] > 6); return s[ys.min():ys.max() + 1, xs.min():xs.max() + 1], (xs.min(), ys.min())
def wr2(n, s): cv2.imwrite(S_ + n + '.png', s.clip(0, 255).astype(np.uint8)); cv2.imwrite(S_ + n + '-d.png', spd(s)); print(n, s.shape)
z, o = crop(cutw('o-nozzle')); print('관창 끝', (232 - o[0]) / z.shape[1], (440 - o[1]) / z.shape[0]); wr2('team', scale(z, .5))
def sheet(n, out, stand, H=300):
    s = cutw(n); k, lab, st, _ = cv2.connectedComponentsWithStats((s[..., 3] > 40).astype(np.uint8)); ids = sorted([i for i in range(1, k) if st[i, 4] > 9000], key=lambda i: st[i, 0]); print(n, len(ids)); C = []
    for i in ids: x, y, w, h = st[i, :4]; m = cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5))); f = s.copy(); f[..., 3] *= m; f = f[y - 2:y + h + 2, x - 2:x + w + 2]; al = f[:int(h * .5), :, 3]; C.append((f, (al.sum(0) * np.arange(al.shape[1])).sum() / al.sum()))
    L = max(c for f, c in C); R = max(f.shape[1] - c for f, c in C); H0 = max(f.shape[0] for f, c in C); cw, ch = int(L + R) + 8, H0 + 8; o = []
    for f, c in C: t = np.zeros((ch, cw, 4), np.float32); x = int(L - c) + 4; y = ch - 4 - f.shape[0]; t[y:y + f.shape[0], x:x + f.shape[1]] = f; o.append(t)
    k = H / H0; o = [scale(t, k) for t in o]; wr2(out, np.hstack([o[stand]] + o)); wr2(out + '0', o[stand]); print('  컷', o[0].shape, '키', H)
sheet('o-entry4', 'en', 1); sheet('o-rescue4', 're', 3)
# 전기차: 골목 방향(오른쪽 아래)으로 좌우를 뒤집고 번호판 글자는 바로 세운다
e = cutw('o-ev'); W = e.shape[1]; q = np.float32([(291.5, 686), (468, 731), (467.5, 794), (291.5, 750)]); f = e[:, ::-1].copy(); q2 = np.float32([(W - 1 - x, y) for x, y in (q[1], q[0], q[3], q[2])]); P = cv2.getPerspectiveTransform(q, q2)
w = cv2.warpPerspective(e[..., :3], P, (W, e.shape[0]), flags=cv2.INTER_CUBIC); m = np.zeros(e.shape[:2], np.uint8); c = q2.mean(0); cv2.fillPoly(m, [np.int32((c + (q2 - c) * 1.03) * 16)], 255, cv2.LINE_AA, 4); m = m[..., None] / 255.; f[..., :3] = f[..., :3] * (1 - m) + w * m; f, _ = crop(f); wr2('ev', scale(f, .55))
full = np.full(f.shape[:2] + (3,), (88, 80, 78), np.float32); a = f[..., 3:] / 255; full = full * (1 - a) + f[..., :3] * a; h_, w_ = f.shape[:2]; cv2.imwrite(S_ + 'lens-ev.jpg', cv2.resize(full[int(h_ * .30):, int(w_ * .30):].clip(0, 255).astype(np.uint8), None, fx=.75, fy=.75), [1, 90])
c = cv2.imread(SRC + 'o-control.png'); cv2.imwrite(G_ + 'control2.jpg', c[20:925, 50:1610], [1, 90])
l = cv2.imread(SRC + 'o-ladderup.png'); cv2.imwrite(S_ + 'lens-ladder.jpg', l[0:930, 560:1080], [1, 90])
v = cv2.imread(SRC + 'g-evalroom2.jpg'); cv2.imwrite(G_ + 'evalroom2.jpg', v, [1, 92])
# 진압 뒤 · 출동 중 배경(저녁)
def night2(n, out, off=()):
    a = cv2.imread(SRC + n + '.jpg'); f = a.astype(np.float32) / 255; d = grade(a); H, W = a.shape[:2]; g = glass(a).astype(np.uint8)
    for o in off: g[o[1]:o[3], o[0]:o[2]] = 0
    g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((4, 4))); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((5, 5))); k, lab, st, _ = cv2.connectedComponentsWithStats(g); random.seed(5); on = [i for i in range(1, k) if 90 < st[i, 4] < 2600 and .35 < st[i, 2] / st[i, 3] < 3.2 and st[i, 4] / (st[i, 2] * st[i, 3]) > .70 and random.random() < .42]; q = np.isin(lab, on).astype(np.uint8); print(out, '켜는 창', len(on))
    gg = f.mean(2, keepdims=True); m = soft(q, .9); d = d * (1 - m) + np.float32([.40, .76, 1.]) * (.70 + .55 * gg) * m; d += soft(q, 13) * np.float32([.07, .19, .30]); cv2.imwrite(G_ + out + '-e.jpg', (d.clip(0, 1) * 255).astype(np.uint8), [1, 88])
night2('g-after-f', 'after-f', [(860, 0, 1400, 700), (620, 350, 760, 480), (390, 70, 510, 170)]); night2('g-enroute-f', 'enroute-f', [(270, 150, 340, 210), (400, 390, 480, 460), (1130, 780, 1480, 941)])
