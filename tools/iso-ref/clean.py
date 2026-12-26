"""깨진 인물 조각(공기통 · 신발 · 무릎)을 온전한 원본에서 다시 만든다 — iso/fig-*-c.png(정면 · 뒷모습) · iso/s-*-c.png(방수조 · 걷기 띠) · 저녁 판 -cd. 2026-12-26 사용자 요청.
원래 조각(firstin-s-* · fig-*-b)은 다른 교안이 쓰므로 그대로 둔다. 이미 있는 판도 다시 만든다(같은 입력 → 같은 결과).
준비(한 번): 임시 폴더에서 npm i @imgly/background-removal-node, 원본을 아래 SRC 대로 잘라 <폴더>/<이름>.png 로 두고 node cutout.mjs <이름…> → <이름>-o.png. 장면에서 온 것(bk · cz · cr)은 sharpen.cjs 로 4배 키운 뒤.
쓰기: python3 tools/iso-ref/clean.py <폴더>"""
import sys, os
import numpy as np, cv2
D = sys.argv[1]; R = "taestep/media/iso/"
SRC = {  # 이름: (원본, 판, 자른 자리)
 "r8": "obj-p-rescue @8edeaa5", "w8": "obj-p-crew @8edeaa5", "m8": "obj-p-cmdr @8edeaa5", "rb": "obj-p-rescue @0e64d73(뒷모습)", "crew": "obj-p-crew 지금 판 (790,130,1190,800)",
 "mobile": "obj-p-mobile", "active": "obj-p-active", "duty": "obj-p-duty", "dress": "obj-p-dress",
 "bk": "firstin-g-assign (1192,822,1290,1030) ×4", "cz": "firstin-g-arrive (1640,840,1770,1080) ×4", "cr": "firstin-g-cmd (1268,780,1410,1080) ×4"}
def big(q):
    k, L, st, _ = cv2.connectedComponentsWithStats(q.astype(np.uint8)); return L == 1 + st[1:, 4].argmax()
def load(n, pad=None, boot=None, at=None):
    """pad = (높이 비율, 밝기): 그 높이 아래에서 받침(회색)을 지우고 검은 신발 · 바지만 남긴다. at: 자른 자리(왼쪽 위)를 원본 좌표로 돌려준다. boot: 배경 제거가 놓친 신발의 다각형"""
    a = cv2.imread(D + "/%s-o.png" % n, -1); o = cv2.imread(D + "/%s.png" % n); al = a[..., 3].astype(np.float32); H, W = al.shape
    if boot is not None:
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(boot)], 255); al = np.maximum(al, cv2.GaussianBlur(m, (0, 0), 1.5))
    al = np.clip((al - 110) / 120, 0, 1)
    if pad:
        ys = np.nonzero((al > .5).sum(1) > 3)[0]; y = int(ys.min() + (ys.max() - ys.min()) * pad[0]); hs = cv2.cvtColor(cv2.GaussianBlur(o, (0, 0), 1.), cv2.COLOR_BGR2HSV)[y:]
        q = ((hs[..., 2] < pad[1]) | ((hs[..., 1] > 78) & (hs[..., 2] > 90))) & (al[y:] > .15)
        q = cv2.morphologyEx(cv2.morphologyEx(q.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))), cv2.MORPH_CLOSE, np.ones((9, 9)))
        k, L, st, _ = cv2.connectedComponentsWithStats(q); q = np.isin(L, [i for i in range(1, k) if st[i, 4] > 350]).astype(np.uint8)
        k, L, st, _ = cv2.connectedComponentsWithStats(cv2.copyMakeBorder(1 - q, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1), connectivity=4); q[np.isin(L, [i for i in range(1, k) if st[i, 4] < 400])[1:-1, 1:-1]] = 1        # 신발 속 구멍
        al[y:] = cv2.GaussianBlur(q.astype(np.float32), (0, 0), .9)
    k, L, st, _ = cv2.connectedComponentsWithStats(cv2.copyMakeBorder((al < .6).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1), connectivity=4); al[np.isin(L, [i for i in range(1, k) if st[i, 4] < 160])[1:-1, 1:-1]] = 1        # 압력계 유리처럼 속에 뚫린 작은 구멍
    al = al * cv2.dilate(big(al > .5).astype(np.uint8), np.ones((3, 3)))
    core = cv2.erode((al > .95).astype(np.uint8), np.ones((3, 3))); rim = ((cv2.dilate((al > .02).astype(np.uint8), np.ones((5, 5))) > 0) & (core == 0)).astype(np.uint8)
    rgb = cv2.inpaint(o, rim, 3, cv2.INPAINT_TELEA)                          # 가장자리에 밴 배경색(하늘색 테)을 안쪽 색으로 바꾼다
    s = np.dstack([rgb, (al * 255).astype(np.uint8)]); ys, xs = np.nonzero(al > .02); c = s[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; return c if at is None else (c, at[0] + xs.min(), at[1] + ys.min())
def small(s, h): k = h / s.shape[0]; return unpre(cv2.resize(pre(s), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)) if k < 1 else s
def pre(s): s = s.astype(np.float32); return np.dstack([s[..., :3] * s[..., 3:] / 255, s[..., 3]])
def unpre(s): a = s[..., 3:] / 255; return np.dstack([np.where(a > .004, s[..., :3] / np.maximum(a, .004), 0), s[..., 3]]).clip(0, 255).astype(np.uint8)
GR = np.float32([.87, .64, .62])
def dusk(s, k=1.2, kp=.22):                                                  # tools/firstin-deck/cut/dusk.py 의 저녁 색과 같은 식
    f = s[..., :3].astype(np.float32) / 255; g = f.mean(2, keepdims=True); d = np.clip((f * .8 + g * .2) ** 1.12 * GR * k, 0, 1); return np.dstack([(d * (1 - kp) + f * kp) * 255, s[..., 3]]).clip(0, 255).astype(np.uint8)
def save(n, s, night=True):
    cv2.imwrite(R + n + ".png", s, [cv2.IMWRITE_PNG_COMPRESSION, 9]); print(n, s.shape[1::-1])
    if night: cv2.imwrite(R + n + "d.png", dusk(s), [cv2.IMWRITE_PNG_COMPRESSION, 9])
over = lambda d, s: s + d * (1 - s[..., 3:] / 255.)
def shade(H, W, cs): m = np.zeros((H, W), np.float32); [cv2.ellipse(m, c, r, 0, 0, 360, 95, -1) for c, r in cs]; z = np.zeros((H, W, 4), np.float32); z[..., 3] = cv2.GaussianBlur(m, (0, 0), 7); return z
def ground(s, h=660):
    s = pre(small(s, h)); H, W = s.shape[:2]; c = shade(H + 40, W + 60, [((W // 2 + 30, H - 6), (int(W * .44), 15))]); c[6:6 + H, 30:30 + W] = over(c[6:6 + H, 30:30 + W], s); return unpre(c)
F = dict(cmdr=load("m8"), crew=load("w8"), rescue=load("r8", (.80, 72)), mobile=load("mobile"), active=load("active"), duty=load("duty", (.85, 84)), dress=load("dress", (.89, 66)))
for k, s in F.items(): save("fig-%s-c" % k, small(s, 760), False)
crew2, cx, cy = load("crew", at=(790, 130)); save("fig-crew2-c", small(crew2, 760), False)
back = load("bk", boot=[(238, 728), (322, 722), (324, 748), (316, 776), (296, 793), (262, 794), (246, 778), (243, 752)])
for k, s in (("crew-back", back), ("rescue-back", load("rb")), ("cmdr-back", load("cz")), ("cmdr-back2", load("cr")), ("cmdr-front", F["cmdr"]), ("crew-front", crew2), ("rescue-front", F["rescue"])): save("s-%s-c" % k, ground(s))
# ── 걷기 띠: [선 자세 1 + 걷기 8], 한 컷 380×664, 오른쪽을 본다. 다리는 허벅지 · 정강이로 나눈다
def sheet(man, G, out, ref):
    k0 = 2.; h = int(ref * k0); man = pre(cv2.resize(man, (round(man.shape[1] * h / man.shape[0]), h), interpolation=cv2.INTER_AREA if man.shape[0] > h else cv2.INTER_CUBIC)); P = 280
    pm = cv2.copyMakeBorder(man, 80, 120, P, P, cv2.BORDER_CONSTANT); H1, W1 = pm.shape[:2]; o = lambda p: [(x * k0 + P, y * k0 + 80) for x, y in p]
    al = pm[..., 3] > 90; mid = (o([G['lh']])[0][0] + o([G['rh']])[0][0]) / 2; hip = int(o([G['lh']])[0][1]); gap = np.full(H1, np.nan)        # 줄마다 두 다리 사이 틈의 가운데
    for y in range(hip + 20, int(80 + G['foot'] * k0) - 90):
        z = np.nonzero(~al[y, int(mid - 70):int(mid + 90)])[0]
        if len(z): g = np.split(z, np.nonzero(np.diff(z) > 1)[0] + 1); g = max(g, key=len); gap[y] = int(mid - 70) + g.mean() if len(g) > 2 else np.nan
    ok = np.nonzero(~np.isnan(gap))[0]; ok = ok[ok >= next(y for y in ok if np.isfinite(gap[y:y + 25]).all())]; line = np.interp(np.arange(H1), ok, gap[ok]); xx = np.arange(W1)[None]; yy = np.arange(H1)[:, None]
    knee = {}
    for sd, key in ((-1, 'lk'), (1, 'rk')):
        y = int(o([G[key]])[0][1]); r = np.nonzero(al[y] & ((xx[0] - line[y]) * sd > 0) & (abs(xx[0] - o([G[key]])[0][0]) < 110))[0]; knee[sd] = ((r.min() + r.max()) / 2., float(y), (r.max() - r.min()) / 2. - 1)
    def part(p, sd=0, up=0):
        m = np.zeros((H1, W1), np.uint8); cv2.fillPoly(m, [np.int32(o(p))], 255)
        if sd:
            m[(xx - line[:, None]) * sd < 0] = 0; kx, ky, r = knee[sd]; m[((yy - ky) * up > 0) & (np.hypot(xx - kx, yy - ky) > r)] = 0       # 무릎은 둥글게 — 굽혀도 모서리가 삐져나오지 않는다
        q = (m > 0) & (pm[..., 3] > 60); m = m * cv2.dilate(big(q).astype(np.uint8), np.ones((3, 3))); return pm * (cv2.GaussianBlur(m, (0, 0), 1.2)[..., None] / 255.)
    pa = dict(LT=part(G['LT'], -1, 1), LS=part(G['LS'], -1, -1), RT=part(G['RT'], 1, 1), RS=part(G['RS'], 1, -1), TO=part(G['TO']))
    def rot(im, c, a, dy=0): A = cv2.getRotationMatrix2D(o([c])[0], a, 1); A[1, 2] += dy; return cv2.warpAffine(im, A, (W1, H1), flags=cv2.INTER_LINEAR), A
    def leg(T, S, hip, knee, th, kn, dy):
        t, A = rot(T, hip, th, dy); s0 = knee[:2]; k = A @ np.float64([*s0, 1]); B = cv2.getRotationMatrix2D(s0, th - kn, 1); B[:, 2] += k - s0; return cv2.warpAffine(S, B, (W1, H1), flags=cv2.INTER_LINEAR), t
    res = np.zeros((664, 496 * 9, 4), np.float32); k = 572 / (ref * k0 * 1.0)
    for f in range(9):
        p = (f - 1) / 8 * 2 * np.pi; w = 0 if f == 0 else 1; dy = 12 * w * abs(np.sin(p)); d = np.zeros_like(pm); sw = lambda q: (18 * np.sin(q) * w, (26 * max(0, np.cos(q)) + 4) * w)
        if f == 0: d = pm.copy()
        else:
            for T, S_, hp, kn_, q in (('RT', 'RS', G['rh'], knee[1], p + np.pi), ('LT', 'LS', G['lh'], knee[-1], p)): a, b = sw(q); s, t = leg(pa[T], pa[S_], hp, kn_, a, b, dy); d = over(d, s); d = over(d, t)
            d = over(d, rot(pa['TO'], G['c'], 1.2 * np.sin(p) * w, dy)[0])
        n = cv2.resize(d, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); cw = int((P + G['c'][0] * k0) * k); foot = int((80 + G['foot'] * k0) * k); c = shade(664, 496, [((250, 624), (112, 17))])
        x, y = 248 - cw, 628 - foot; X0, X1, Y0, Y1 = max(0, x), min(496, x + n.shape[1]), max(0, y), min(664, y + n.shape[0]); c[Y0:Y1, X0:X1] = over(c[Y0:Y1, X0:X1], n[Y0 - y:Y1 - y, X0 - x:X1 - x]); res[:, f * 496:(f + 1) * 496] = c
    save(out, unpre(np.hstack([res[:, f * 496 + 58:f * 496 + 438] for f in range(9)])))          # 한 컷 380×664
sheet(F["rescue"], dict(LT=[(30, 325), (130, 325), (130, 480), (30, 480)], LS=[(0, 390), (150, 390), (150, 610), (0, 610)], RT=[(90, 325), (200, 325), (200, 480), (90, 480)], RS=[(80, 390), (225, 390), (225, 610), (80, 610)],
    TO=[(0, 0), (229, 0), (229, 368), (186, 368), (180, 350), (165, 375), (118, 375), (112, 350), (48, 350), (40, 352), (0, 352)], lh=(78, 345), lk=(72, 432), rh=(145, 345), rk=(150, 432), c=(112, 340), foot=592), "s-walk-rescue-c", 600)
sheet(F["cmdr"], dict(LT=[(20, 325), (150, 325), (150, 485), (20, 485)], LS=[(15, 385), (150, 385), (150, 610), (15, 610)], RT=[(90, 325), (212, 325), (212, 485), (90, 485)], RS=[(80, 385), (245, 385), (245, 610), (80, 610)],
    TO=[(0, 0), (250, 0), (250, 342), (200, 342), (190, 340), (62, 348), (58, 364), (18, 364), (0, 340)], lh=(80, 345), lk=(75, 435), rh=(160, 345), rk=(168, 430), c=(118, 335), foot=594), "s-walk-cmdr-c", 600)
qx, qy = cx - 800, cy - 143; O = lambda v: [(x - qx, y - qy) for x, y in v]; one = lambda x, y: (x - qx, y - qy)          # 관절 자리는 tools/firstin-deck/cut/walk_ref.py 의 것(원본 800,143 기준)
sheet(crew2, dict(LT=O([(60, 318), (170, 318), (170, 480), (60, 480)]), LS=O([(50, 388), (170, 388), (170, 600), (50, 600)]), RT=O([(115, 318), (225, 318), (225, 480), (115, 480)]), RS=O([(110, 388), (270, 388), (270, 600), (110, 600)]),
    TO=O([(0, 0), (358, 0), (358, 330), (222, 333), (210, 345), (74, 345), (60, 322), (0, 322)]), rh=one(180, 335), rk=one(178, 432), lh=one(105, 335), lk=one(100, 434), c=one(150, 330), foot=566 - qy), "s-walk-crew-c", crew2.shape[0])
z = cv2.imread(R + "s-walk-crew-c.png", -1); q = np.max([z[:, i * 380:(i + 1) * 380, 3] for i in range(9)], 0) > 20; xs, ys = np.nonzero(q.any(0))[0], np.nonzero(q.any(1))[0]
for i in range(9): cv2.imwrite(R + "walk4-%d.png" % i, z[ys[0]:ys[-1] + 1, i * 380 + xs[0]:i * 380 + xs[-1] + 1], [cv2.IMWRITE_PNG_COMPRESSION, 9])
# ── 방수조 · 선 자세: 진압대원을 좌우로 뒤집어 둘 세우고 호스를 잇는다(tools/firstin-deck/cut/nozzle.py 와 같은 구성, 신발이 온전한 판)
from math import comb
man = pre(crew2[:, ::-1]); mh, mw = man.shape[:2]; W, H = mw + 330, mh + 60; c = shade(H, W, [((int(mw * .62), mh - 8), (100, 17)), ((int(mw * .62) + 176, mh - 12), (100, 17))])
def put(s, x, y): c[y:y + s.shape[0], x:x + s.shape[1]] = over(c[y:y + s.shape[0], x:x + s.shape[1]], s)
def hose(p, w):
    p = np.float32(p); t = np.linspace(0, 1, 200)[:, None]; n = len(p) - 1; q = sum(comb(n, i) * t ** i * (1 - t) ** (n - i) * p[i] for i in range(n + 1)); q = (q * 8).astype(np.int32)
    for ww, col in ((w + 3, (96, 112, 128)), (w, (176, 198, 214)), (w - 10, (214, 230, 240))): L = np.zeros((H, W), np.uint8); cv2.polylines(L, [q], False, 255, ww, cv2.LINE_AA, 3); put(np.dstack([np.full((H, W, 3), col, np.float32) * (L[..., None] / 255.), L.astype(np.float32)]), 0, 0)
hx, hy = int(mw * .60), int(mh * .50)                                        # 손 뒤(허리 옆)
hose([(hx + 200, hy + 6), (hx + 262, hy + 40), (hx + 268, mh - 120), (hx + 292, mh - 18), (W + 20, mh - 22)], 22)
put(man, 172, 0); hose([(hx + 8, hy), (hx + 60, hy + 26), (hx + 104, hy + 26), (hx + 150, hy + 2)], 20); put(man, 0, 4); save("s-nozzle-c", unpre(c))
# ── 드론 조각: 다리 · 팔 밑에 남은 하늘색 바탕을 지운다(기체는 무채색이라 색으로 가른다)
for n, o in (("firstin-s-drone", "s-drone-c"), ("firstin-s-drone2", "s-drone2-c")):
    a = cv2.imread("taestep/media/%s.png" % n, -1); f = a.astype(int); sky = ((f[..., 0] - f[..., 2] > 14) & (f[..., :3].max(2) > 188) & (a[..., 3] > 60)).astype(np.uint8); k, L, st, _ = cv2.connectedComponentsWithStats(sky); sky = np.isin(L, [i for i in range(1, k) if st[i, 4] > 22]).astype(np.uint8)
    m = cv2.GaussianBlur(cv2.dilate(sky, np.ones((3, 3))).astype(np.float32), (0, 0), .6); al = a[..., 3] * (1 - m); al = al * cv2.dilate(big(al > 90).astype(np.uint8), np.ones((3, 3))); a[..., 3] = al.astype(np.uint8); save(o, a, False)
# ── 「실기평가표 해설」 교안용 저녁 판: 예전 조각과 판 크기 비율 · 발 자리가 같아 주소만 바꾸면 된다
def like(old, s, out, foot=None):
    o = cv2.imread("taestep/media/%s.png" % old, -1); H, W = o.shape[0] * 2, o.shape[1] * 2; v = cv2.cvtColor(o[..., :3], cv2.COLOR_BGR2GRAY); q = big((o[..., 3] > 225)); ys, xs = np.nonzero(q); y0, y1 = ys.min() * 2, ys.max() * 2 + 2; cx = xs.min() + xs.max() + 1
    s = pre(cv2.resize(unpre(pre(s)), (round(s.shape[1] * (y1 - y0) / s.shape[0]), y1 - y0), interpolation=cv2.INTER_AREA)); h, w = s.shape[:2]; c = shade(H + 40, W, [((cx, min(y1 - 6, H)), (int(w * .42), 14))])[:H]; x = min(max(0, cx - w // 2), W - w); c[y0:y1, x:x + w] = over(c[y0:y1, x:x + w], s)
    s = dusk(unpre(c)); cv2.imwrite(R + out + ".png", s, [cv2.IMWRITE_PNG_COMPRESSION, 9]); print(out, s.shape[1::-1])
f = back.astype(np.float32); V = f[..., :3].max(2); h = f.shape[0]; m = ((V < 150) & (f[..., 3] > 40) & (f[..., :3].max(2) - f[..., :3].min(2) < 40)).astype(np.uint8); m[int(h * .185):] = 0      # 빨간 헬멧(구조대원)
m = cv2.morphologyEx(big(m).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25))); g = f[..., :3].mean(2); red = (np.float32((48, 38, 200)) * np.clip(.78 + (g - 35) / 90, .6, 1.5)[..., None]).clip(0, 245); w = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.4)[..., None]; rit = f.copy(); rit[..., :3] = f[..., :3] * (1 - w) + red * w
like("firstin-s-ffs3-d", back, "s-back-ff-cd"); like("firstin-s-rb0-d", rit.astype(np.uint8), "s-back-rit-cd"); like("firstin-s-cmdr2-d", load("cr"), "s-back-cmdr-cd")
