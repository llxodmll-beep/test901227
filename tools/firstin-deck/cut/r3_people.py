# 3차 보완(2026-12-25 사용자 요청): 구조대원 · 현장지휘관 걷기 컷 — 미니어처 레퍼런스 인물(iso/fig-*-b.png)의 다리를 허벅지 · 정강이로 나눠 걷게 한다
#   python3 tools/firstin-deck/cut/r3_people.py → taestep/media/firstin-s-rs.png(구조대원) · firstin-s-cm.png(지휘관) · firstin-s-climb.png(계단 오르는 지휘관)
# 걷기 컷 틀은 firstin-s-ff4.png 와 같다: 한 컷 248x332, [서 있음 1 + 걷기 8], 오른쪽을 본다
import cv2, numpy as np, subprocess, sys
M = 'taestep/media/'
def load(n):
    a = cv2.imread(M + n, -1); al = a[..., 3]; q = (al > 60).astype(np.uint8)                      # 안쪽에 뚫린 자리(반사띠 · 신발)를 메운다
    inv = cv2.copyMakeBorder(1 - q, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1); k, lab, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    hole = np.zeros_like(q)
    for i in range(1, k):
        if lab[0, 0] != i and st[i, 4] < 260: hole[lab[1:-1, 1:-1] == i] = 1
    rgb = cv2.inpaint(a[..., :3], cv2.dilate(hole, np.ones((3, 3))), 3, cv2.INPAINT_TELEA); al = np.maximum(al, hole * 255); return np.dstack([rgb, al])
over = lambda d, s: s + d * (1 - s[..., 3:] / 255.)
def sheet(src, out, G, flip=False):
    man = load(src)
    if flip: man = man[:, ::-1]
    man = man.astype(np.float32); al = man[..., 3:] / 255; pm = np.dstack([man[..., :3] * al, man[..., 3:]]); P = 140
    pm = cv2.copyMakeBorder(pm, 40, 60, P, P, cv2.BORDER_CONSTANT); H1, W1 = pm.shape[:2]; o = lambda p: [(x + P, y + 40) for x, y in p]
    def part(p):
        m = np.zeros((H1, W1), np.uint8); cv2.fillPoly(m, [np.int32(o(p))], 255); return pm * (cv2.GaussianBlur(m, (0, 0), .8)[..., None] / 255.)
    pa = {k: part(G[k]) for k in ('LT', 'LS', 'RT', 'RS', 'TO')}
    def rot(im, c, a, dy=0):
        A = cv2.getRotationMatrix2D(o([c])[0], a, 1); A[1, 2] += dy; return cv2.warpAffine(im, A, (W1, H1), flags=cv2.INTER_LINEAR), A
    def leg(T, S, hip, knee, th, kn, dy):
        t, A = rot(T, hip, th, dy); k = A @ np.float64([*o([knee])[0], 1]); s0 = o([knee])[0]; B = cv2.getRotationMatrix2D((float(s0[0]), float(s0[1])), th - kn, 1); B[:, 2] += k - s0
        return cv2.warpAffine(S, B, (W1, H1), flags=cv2.INTER_LINEAR), t
    res = np.zeros((332, 248 * 9, 4), np.float32)
    for f in range(9):
        p = (f - 1) / 8 * 2 * np.pi; d = np.zeros_like(pm); w = 0 if f == 0 else 1; dy = 7 * w * abs(np.sin(p))
        sw = lambda q: (20 * np.sin(q) * w, (34 * max(0, np.cos(q)) + 5) * w)
        for T, S, hip, knee, q in (('RT', 'RS', G['rh'], G['rk'], p + np.pi), ('LT', 'LS', G['lh'], G['lk'], p)):
            a, b = sw(q); s, t = leg(pa[T], pa[S], hip, knee, a, b, dy); d = over(d, s); d = over(d, t)
        d = over(d, rot(pa['TO'], G['c'], 1.2 * np.sin(p) * w, dy)[0])
        k = 286 / 560.; n = cv2.resize(d, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); cw = int((P + G['c'][0]) * k); foot = int((40 + G['foot']) * k)
        c = np.zeros((332, 248, 4), np.float32); sh = np.zeros((332, 248), np.float32); cv2.ellipse(sh, (126, 312), (56, 9), 0, 0, 360, 95, -1); c[..., 3] = cv2.GaussianBlur(sh, (0, 0), 3)
        x, y = 124 - cw, 314 - foot; X0, X1 = max(0, x), min(248, x + n.shape[1]); Y0, Y1 = max(0, y), min(332, y + n.shape[0])
        z = c[Y0:Y1, X0:X1]; c[Y0:Y1, X0:X1] = over(z, n[Y0 - y:Y1 - y, X0 - x:X1 - x]); res[:, f * 248:(f + 1) * 248] = c
    a = res[..., 3:] / 255; rgb = np.where(a > .004, res[..., :3] / np.maximum(a, .004), 0); cv2.imwrite(M + out, np.dstack([rgb, res[..., 3]]).clip(0, 255).astype(np.uint8))
sheet('iso/fig-rescue-b.png', 'firstin-s-rs.png', dict(
    LT=[(30, 325), (116, 325), (112, 380), (108, 450), (30, 450)], LS=[(5, 420), (112, 420), (108, 600), (0, 600)],
    RT=[(108, 325), (200, 325), (200, 450), (112, 450), (110, 380)], RS=[(108, 420), (205, 420), (210, 600), (108, 600)],
    TO=[(0, 0), (229, 0), (229, 368), (186, 368), (180, 350), (165, 375), (118, 375), (112, 350), (48, 350), (40, 352), (0, 352)],
    lh=(78, 345), lk=(72, 432), rh=(145, 345), rk=(150, 432), c=(112, 340), foot=592))
sheet('iso/fig-cmdr-b.png', 'firstin-s-cm.png', dict(
    LT=[(20, 325), (118, 325), (110, 362), (104, 455), (20, 455)], LS=[(15, 425), (114, 425), (112, 600), (15, 600)],
    RT=[(110, 325), (210, 325), (212, 450), (124, 450), (120, 362)], RS=[(108, 420), (222, 420), (235, 600), (112, 600)],
    TO=[(0, 0), (250, 0), (250, 342), (200, 342), (190, 340), (62, 348), (58, 364), (18, 364), (0, 340)],
    lh=(80, 345), lk=(75, 435), rh=(160, 345), rk=(168, 430), c=(118, 335), foot=594))
# 계단 오르는 자세 4컷(PC 세션 커밋 36a8f64 firstin-walk4.png, 흰 바탕) → [선 자세 1 + 오르는 컷 8]. 다리를 드는 컷과 딛는 컷이 번갈아 나온다
r = subprocess.run(['git', 'show', 'origin/claude/firstin-plates:taestep/media/firstin-walk4.png'], capture_output=True).stdout; w4 = cv2.imdecode(np.frombuffer(r, np.uint8), 1)
f = w4.astype(np.int32); q = ((f.min(2) < 236) | (f.max(2) - f.min(2) > 14)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5)))
k, lab, st, _ = cv2.connectedComponentsWithStats(q); ids = sorted(np.argsort(-st[1:, 4])[:4] + 1, key=lambda i: st[i, 0]); print('오르는 자세', [tuple(st[i]) for i in ids]); F = []
for i in ids:
    x, y, w, h, _ = st[i]; m = (lab[y:y + h, x:x + w] == i).astype(np.uint8); inv = cv2.copyMakeBorder(1 - m, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1); n2, l2, s2, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    for j in range(1, n2):
        if j != l2[0, 0] and s2[j, 4] < 900: m[l2[1:-1, 1:-1] == j] = 1
    al = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))).astype(np.float32), (0, 0), .9); F.append((np.dstack([w4[y:y + h, x:x + w], al * 255]).astype(np.float32), h, w))
cm = cv2.imread(M + 'firstin-s-cm.png', -1)
CW, CH = 440, 640; res = np.zeros((CH, CW * 9, 4), np.float32)
stand = cv2.resize(cm[:, :248], None, fx=CH / 332., fy=CH / 332., interpolation=cv2.INTER_CUBIC); ox = (CW - stand.shape[1]) // 2
z = np.zeros((CH, CW, 4), np.float32); a0 = max(0, -ox); z[:, max(0, ox):max(0, ox) + stand.shape[1] - 2 * a0] = stand[:, a0:stand.shape[1] - a0]; res[:, :CW] = z
hmax = max(h for _, h, _ in F)
for c, j in enumerate((1, 1, 0, 0, 3, 3, 2, 2)):
    s, h, w = F[j]; k = 552. / hmax; s = np.dstack([s[..., :3] * s[..., 3:] / 255, s[..., 3]]); n = cv2.resize(s, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a = n[..., 3:] / 255
    rgb = np.where(a > .004, n[..., :3] / np.maximum(a, .004), 0); n = np.dstack([rgb, n[..., 3]]); x = (CW - n.shape[1]) // 2; y = 606 - n.shape[0]; res[y:y + n.shape[0], (c + 1) * CW + x:(c + 1) * CW + x + n.shape[1]] = n
cv2.imwrite(M + 'firstin-s-climb.png', cv2.resize(res.clip(0, 255), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA).astype(np.uint8))
