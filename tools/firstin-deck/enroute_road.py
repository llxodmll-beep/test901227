# -*- coding: utf-8 -*-
"""19쪽 「출동중 상황관리」 바탕(2026-12-27 사용자 요청): 펌프차 앞을 막던 경계석 · 나무 · 집을 걷어 길을 잇고, 구급차까지 세 대가 함께 달리게 한다.
    python3 tools/firstin-deck/enroute_road.py   → taestep/media/firstin-g-enroute-f-g.jpg   (원본 firstin-g-enroute-f-e.jpg 는 그대로)"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taestep', 'media', '')
K = 1920 / 1672; W, H = 1920, 1080
im = Image.open(M + 'firstin-g-enroute-f-e.jpg').convert('RGB').resize((W, H), Image.LANCZOS)
rng = np.random.default_rng(7)
P = lambda *q: [(x * K, y * K) for x, y in q]
def mask(polys, blur=0):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for p in polys: d.polygon(P(*p), fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur)) if blur else m
A = np.asarray(im).astype(np.float32)
D = np.array([1, -.437]); D /= np.hypot(*D)          # 찻길 방향
# 1) 원래 두 차를 지운다 — 찻길 방향으로 나란한 줄(보도 · 경계석 · 흰 선 · 아스팔트)을 따라 옆에서 가져온다
base = np.median(A[int(780 * K):int(830 * K), int(830 * K):int(880 * K)].reshape(-1, 3), 0)
n = np.asarray(Image.fromarray((rng.normal(128, 46, (H, W)).clip(0, 255)).astype('uint8')).filter(ImageFilter.GaussianBlur(.7))).astype(np.float32) - 128
tile = np.repeat(n[..., None] * .13, 3, 2)
trucks = [[(845, 690), (900, 650), (940, 622), (995, 618), (1000, 590), (1130, 556), (1225, 580), (1250, 720), (1215, 790), (1040, 850), (985, 862), (845, 800)],
          [(1268, 505), (1308, 478), (1350, 452), (1405, 450), (1410, 430), (1560, 388), (1625, 405), (1650, 520), (1610, 585), (1440, 645), (1400, 655), (1268, 610)]]
mt = np.asarray(mask(trucks)) > 0
# 나무 · 집이 찻길 위로 넘어온 자리에서는 가져오지 않는다
bad = mt | (np.asarray(mask([[(690, 480), (850, 480), (850, 700), (690, 700)], [(1180, 330), (1300, 330), (1300, 523), (1180, 523)], [(850, 500), (1100, 520), (1100, 575), (850, 640)], [(1545, 360), (1625, 360), (1625, 398), (1545, 398)], [(1210, 495), (1285, 495), (1285, 536), (1210, 536)]])) > 0)
B = A.copy(); ys, xs = np.nonzero(mt)
for y, x in zip(ys, xs):
    c = []
    for s in (1, -1):
        for t in range(4, 520, 4):
            u, v = x + D[0] * t * s, y + D[1] * t * s
            if not (0 <= u < W - 1 and 0 <= v < H - 1): break
            if not bad[int(v), int(u)]: c.append((t, s)); break
    if c:
        t, s = min(c); t += rng.integers(3, 34) if y > 748 - (x - 1180) * .432 + 12 else 2      # 아스팔트만 섞고, 보도 · 경계석 줄은 그대로 잇는다
        u = min(max(x + D[0] * t * s, 0), W - 1); v = min(max(y + D[1] * t * s, 0), H - 1); p = A[int(v), int(u)]
        if y > 748 - (x - 1180) * .432 + 12 and abs(p.mean() - base.mean()) > 14: p = base + tile[y, x]      # 흰 선 · 그림자 조각은 아스팔트로
        B[y, x] = p
# 2) 길을 막은 경계석 · 그 앞 나무 · 집 모서리 → 아스팔트로 잇는다
open_ = [[(500, 760), (690, 768), (705, 772), (735, 778), (980, 941), (520, 941)]]
a = np.asarray(mask(open_, 5)).astype(np.float32)[..., None] / 255
B = B * (1 - a) + (base + tile) * a
# 3) 왼쪽 모퉁이: 보도 끝 + 경계석, 원래 있던 가로수를 그 위에 다시 심는다
im = Image.fromarray(np.clip(B, 0, 255).astype('uint8')); S = 3; lay = Image.new('RGBA', (W * S, H * S)); d = ImageDraw.Draw(lay); q = lambda *p: [(x * K * S, y * K * S) for x, y in p]
walk = tuple(int(v) for v in np.median(A[int(716 * K):int(732 * K), int(700 * K):int(738 * K)].reshape(-1, 3), 0))
sh = lambda c, k: tuple(int(v * k) for v in c)
d.polygon(q((493, 772), (512, 764), (528, 772), (640, 941), (493, 941)), fill=sh(walk, .97) + (255,))
for t in range(0, 7): d.line(q((493, 790 + t * 26), (540 + t * 17, 790 + t * 26)), fill=sh(walk, .82) + (255,), width=3)
d.line(q((505, 766), (516, 764), (530, 774), (641, 941)), fill=sh(walk, .62) + (255,), width=26, joint='curve'); d.line(q((502, 764), (515, 761), (530, 770), (643, 941)), fill=sh(walk, 1.13) + (255,), width=15, joint='curve')
lay = lay.resize((W, H), Image.LANCZOS)
keep = mask([[(400, 700), (492, 700), (492, 941), (400, 941)]]); im.paste(lay, (0, 0), lay)
x0, y0, x1, y1 = [int(v * K) for v in (484, 800, 612, 941)]; t = A[y0:y1, x0:x1]; g = ((t[..., 1] > t[..., 2] + 6) * 255).astype('uint8')
g = Image.fromarray(g).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(.8)); im.paste(Image.fromarray(t.astype('uint8')), (x0, y0), g)
# 4) 펌프차 → 물탱크차 → 구급차 (바퀴 닿는 자리 = 같은 차로)
im = im.convert('RGBA')
for name, box, wheel, w, X in (('amb3', (81, 21, 579), (302, 474), 226, 1738), ('tank-e', (161, 165, 360), (282, 412), 322, 1408), ('pump-e', (163, 160, 381), (284, 452), 300, 1088)):
    sp = Image.open(M + 'firstin-s-%s-dl.png' % name).convert('RGBA'); k = w / box[2]; sp = sp.resize((round(sp.width * k), round(sp.height * k)), Image.LANCZOS)
    Y = 944 - (X - 1188) * .455; im.alpha_composite(sp, (round(X - wheel[0] * k), round(Y - wheel[1] * k)))
im.convert('RGB').save(M + 'firstin-g-enroute-f-g.jpg', quality=88, optimize=True, progressive=True)
