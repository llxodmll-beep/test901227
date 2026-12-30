"""표지(2쪽) · 「평가관은 무엇을 보는가」(4쪽, 바탕 구도는 scene.py CUT=ask CAMV 로 그린 3D 한 장) 그림을 살아 움직이게: 불길 · 연기는 바람 쪽으로 흐르고, 불티가 날고, 경광등이 돌고, 불빛이 땅에서 일렁인다. 사람 · 건물 · 차는 그대로.
python3 cover_move.py <그림 1672x941> <나올 폴더> [미리보기 장 수, 0 = 모두] [cover | ask | who | how]  → 8초(24장/초) 이음매 없는 반복"""
import sys, os, math
import numpy as np, cv2
cv2.setNumThreads(2)
SRC, OUT = sys.argv[1:3]; NM = sys.argv[4] if len(sys.argv) > 4 else 'cover'; HOW = NM == 'how'; WHO = NM in ('who', 'how'); ASK = NM in ('ask', 'who', 'how'); PV = int(sys.argv[3]) if len(sys.argv) > 3 else 0; N = 192; W, H = 1920, 1080; os.makedirs(OUT, exist_ok=True); K = W / 1672
im = cv2.resize(cv2.imread(SRC), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
P = lambda L: np.array([[round(x * K), round(y * K)] for x, y in L], np.int32)
def poly(L, bl): m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [P(L)], 1); return cv2.GaussianBlur(m, (0, 0), bl) if bl else m
def noise(s, seed): r = np.random.default_rng(seed); return cv2.resize(r.standard_normal((H // s + 3, W // s + 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
B, G, R = im[..., 0], im[..., 1], im[..., 2]; hot = np.clip((R - B - 70) / 90, 0, 1) * np.clip((R - 120) / 70, 0, 1); hot = cv2.GaussianBlur(hot, (0, 0), 5)
# 하늘(지붕선 위) — 지붕선에서 멀수록 많이 흐르고, 지붕을 끌어오지 않는다
ROOF = [(1325, 345), (1400, 345), (1460, 330), (1560, 310), (1640, 290), (1672, 282)] if HOW else [(1205, 256), (1440, 243), (1672, 232)] if WHO else [(1165, 206), (1500, 203), (1512, 208), (1672, 206)] if ASK else [(600, 262), (625, 246), (788, 134), (985, 172), (1150, 196), (1200, 212), (1290, 232), (1370, 232), (1440, 205), (1480, 184), (1590, 170), (1680, 184)]
sky = poly([(1412, -10), (1402, 60), (1430, 85), (1500, 118), (1492, 185), (1450, 200), (1400, 240), (1360, 300), (1325, 335)] + ROOF + [(1690, -10)] if HOW else [(1398, -10), (1392, 62), (1345, 112), (1343, 166), (1290, 197), (1250, 230)] + ROOF + [(1690, -10)] if WHO else [(1300, -10), (1255, 60), (1235, 140)] + ROOF + [(1690, -10)] if ASK else [(560, -10)] + [(560, 262)] + ROOF + [(1690, -10)], 0); d = cv2.distanceTransform((sky > .5).astype(np.uint8), cv2.DIST_L2, 5).astype(np.float32)
ry = np.interp(X[0], [p[0] * K for p in ROOF], [p[1] * K for p in ROOF]); up = np.clip(ry[None, :] - Y, 0, 999)
lum = im.mean(2); smoke = np.clip((X - (1322 if HOW else 1200 if WHO else 1175 if ASK else 610) * K) / 60, 0, 1) * (sky > .5)
sp = (46 + 92 * hot) * smoke; sp = np.minimum(sp, up * .62); sp = np.minimum(sp, d * .8) if ASK else sp      # 한 바퀴(2초)에 움직이는 거리
ang = np.deg2rad(-52 + 9 * noise(170, 3)); fx, fy = np.cos(ang) * sp, np.sin(ang) * sp; fx, fy = cv2.GaussianBlur(fx, (0, 0), 4), cv2.GaussianBlur(fy, (0, 0), 4)
n1, n2, n3, n4 = noise(34, 5), noise(34, 6), noise(60, 7), noise(60, 8)
box = lambda a, b, c, e: poly([(a, b), (c, b), (c, e), (a, e)], 2)
inner = box(1225, 364, 1290, 397) + box(1317, 378, 1377, 400) + box(1405, 350, 1457, 388) + box(1480, 335, 1541, 385) + box(1563, 326, 1623, 370) if HOW else box(1260, 260, 1334, 308) + box(1360, 254, 1432, 306) + box(1453, 246, 1529, 300) + box(1560, 242, 1634, 292) if WHO else box(1192, 219, 1295, 279) + box(1334, 217, 1430, 278) + box(1467, 215, 1562, 278) + box(1597, 220, 1672, 274) if ASK else poly([(1052, 322), (1200, 322), (1236, 262), (1395, 262), (1395, 300), (1330, 352), (1306, 440), (1306, 470), (1052, 470)], 5) + poly([(1434, 250), (1622, 224), (1622, 268), (1434, 296)], 3); inner = np.clip(inner, 0, 1) * hot      # 셔터문 · 창 안쪽 불
crew = box(1260, 472, 1345, 580) + box(1440, 468, 1535, 572) + box(900, 480, 1250, 700) + box(1340, 660, 1445, 860) + box(1495, 675, 1620, 850) if HOW else box(1078, 415, 1150, 515) + box(1395, 398, 1478, 500) + box(655, 462, 1022, 630) + box(780, 700, 945, 832) + box(970, 762, 1285, 941) + box(1225, 525, 1620, 865) if WHO else box(1340, 700, 1535, 860) + box(1500, 500, 1600, 612) + box(970, 550, 1215, 672) + box(1100, 392, 1300, 478) + box(940, 650, 1300, 850) if ASK else poly([(985, 420), (1460, 405), (1460, 710), (985, 710)], 3) + poly([(735, 262), (1090, 262), (1090, 400), (1020, 870), (735, 870)], 3); crew = np.clip(crew, 0, 1)
ground = np.clip((Y / K - (590 if HOW else 440 if WHO else 480 if ASK else 585)) / 40, 0, 1) * hot * (1 - .75 * crew)
rng = np.random.default_rng(11); E = [(rng.uniform(1370, 1660) if HOW else rng.uniform(1330, 1660) if WHO else rng.uniform(1200, 1660) if ASK else rng.uniform(1000, 1660), rng.uniform(110, 325) if HOW else rng.uniform(70, 235) if WHO else rng.uniform(40, 215) if ASK else rng.uniform(150, 330), rng.uniform(150, 420), rng.uniform(-70, -28), rng.uniform(0, 1), rng.integers(1, 4), rng.uniform(.9, 2.3), rng.uniform(0, 6.28)) for _ in range(150)]
def glow(cx, cy, rad): return np.exp(-(((X - cx * K) ** 2 + ((Y - cy * K) * 1.25) ** 2) / (2 * (rad * K) ** 2)))
BC = [((903, 510), 12, 44, 0), ((944, 526), 12, 44, .5)] if HOW else [((722, 489), 13, 44, 0), ((1318, 613), 14, 48, .5), ((1115, 795), 13, 46, .25)] if WHO else [((652, 484), 12, 42, 0), ((655, 506), 12, 42, .5), ((1102, 672), 13, 46, .25), ((1128, 700), 13, 46, .75), ((250, 522), 11, 36, .4)] if ASK else [((702, 497), 17, 55, 0), ((1420, 394), 20, 70, .5), ((1470, 390), 20, 70, .0)]; BG = [(glow(*c, a), glow(*c, b), ph) for c, a, b, ph in BC]
def jt(p, q):
    J0, J1 = np.array(p) * K, np.array(q) * K; L_ = np.linalg.norm(J1 - J0); JD = (J1 - J0) / L_; js = (X - J0[0]) * JD[0] + (Y - J0[1]) * JD[1]; jd = np.abs((X - J0[0]) * -JD[1] + (Y - J0[1]) * JD[0]); return js, jd, np.clip((im.min(2) - 165) / 40, 0, 1) * np.clip(js / 8, 0, 1) * np.clip((L_ + 34 - js) / 30, 0, 1) * (jd < 24) * (1 - hot)
if HOW: (js, jd, jet), (s2, d2, j2) = jt([1514, 466], [1580, 356]), jt([1322, 480], [1412, 376]); q_ = X < 1440 * K; js, jd, jet = np.where(q_, s2, js), np.where(q_, d2, jd), np.where(q_, j2, jet)
elif WHO: (js, jd, jet), (s2, d2, j2) = jt([1463, 406], [1556, 274]), jt([1130, 424], [1268, 342]); q_ = X < 1330 * K; js, jd, jet = np.where(q_, s2, js), np.where(q_, d2, jd), np.where(q_, j2, jet)      # 물줄기 둘
else: js, jd, jet = jt([1150, 402], [1300, 322]) if ASK else (0, 0, None)
solid = ((sky < .5)).astype(np.float32)
def rm(dx, dy): return cv2.remap(im, X + dx.astype(np.float32), Y + dy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
sel = range(N) if not PV else [round(i * N / PV) for i in range(PV)]
for f in sel:
    t = f / N; a = 2 * math.pi * t; o = np.zeros_like(im); ws = 0; C = 4      # 8초에 4바퀴
    wob = (n1 * math.sin(a * 6) + n2 * math.cos(a * 6)) * 3.2 * hot * smoke + (n3 * math.sin(a * 2) + n4 * math.cos(a * 2)) * 2.2 * smoke; wob = np.clip(wob, -up * .3, up * .3)
    for k in (0, .5):
        p = (t * C + k) % 1; w = 1 - abs(2 * p - 1); o += w * rm(-fx * (p - .5) + wob, -fy * (p - .5) + wob * .6); ws += w
    o /= ws; m = np.clip(up / 14, 0, 1)[..., None] * smoke[..., None]; o = im * (1 - m) + o * m
    iw = (n1 * math.sin(a * 8) + n2 * math.cos(a * 8)) * 2.6 * inner; q = rm(iw, iw * .8 + inner * 2.4 * math.sin(a * 5)); o = o * (1 - inner[..., None]) + q * inner[..., None]
    fl = .5 * math.sin(a * 9) * math.sin(a * 5 + 1) + .3 * math.sin(a * 14 + 2) + .2 * math.sin(a * 23)
    o *= (1 + .15 * fl * np.clip(hot * smoke * .8 + inner * 1.2, 0, 1) + .16 * fl * ground * (1 + .5 * n1 * math.sin(a * 6) + .5 * n2 * math.cos(a * 6)))[..., None]
    o[..., 2] += 9 * (fl + .4) * hot * crew * solid
    for g1, g2, ph in BG:      # 경광등: 한 바퀴 1초, 번갈아
        b = max(0, math.cos(2 * math.pi * (t * 8 + ph))) ** 3; o[..., 2] += (150 * g1 + 62 * g2) * b; o[..., 1] += (46 * g1 + 5 * g2) * b; o[..., 0] += (40 * g1 + 8 * g2) * b
        o *= (1 - .22 * g1 * (1 - b))[..., None]
    if ASK:      # 물줄기: 물결이 관창에서 창으로 달려간다
        o *= (1 - jet * .10 * (.5 + .5 * np.sin(js / 11 - a * 40 + n1 * 1.5 + jd * .12)) - jet * .07 * (.5 + .5 * np.sin(js / 5.2 - a * 72 + n2 * 1.5)))[..., None]
    L = np.zeros((H, W), np.float32)
    for x0, y0, dist, an, ph, cyc, r, tw in E:
        u = (t * cyc * 2 + ph) % 1; an_ = math.radians(an); x = (x0 + math.cos(an_) * dist * u + 10 * math.sin(tw + u * 9)) * K; y = (y0 + math.sin(an_) * dist * u) * K; br = min(1, u * 8) * (1 - u) ** .7 * (.65 + .35 * math.sin(tw + a * 11 * cyc))
        if 0 <= x < W and 0 <= y < H: vx, vy = math.cos(an_) * 5 * r, math.sin(an_) * 5 * r; cv2.line(L, (int((x - vx) * 8), int((y - vy) * 8)), (int(x * 8), int(y * 8)), float(br), max(1, round(r)), cv2.LINE_AA, 3)
    L = np.clip(L + 1.1 * cv2.GaussianBlur(L, (0, 0), 3.5), 0, 1) * np.where(Y < ry[None, :] + 30, 1, .2 if ASK else .35) * np.clip(1 - crew, 0, 1); o += L[..., None] * np.array([40, 150, 255], np.float32)
    cv2.imwrite('%s/c_%04d.png' % (OUT, f), np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
