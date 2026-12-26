# 구급차 · 임시의료소 새로 심기(2026-12-26 사용자 요청 「23쪽 구급차 타이어가 잘린 것 같다 · 임시의료소도 보완」 · 「24쪽 지휘관 뒷모습 화질」)
# ① 예전 구급차 · 천막 자리를 빈 도로(street 그림)로 되돌리고 ② 바퀴 · 발판이 온전한 구급차(그림자 포함)와 3D 천막(town/tent3d.py)을 심는다 ③ cmd 그림에서 지휘관을 지운다(교안이 움직이는 지휘관을 따로 얹음)
#   python3 tools/firstin-deck/cut/r16_med.py [이름 일부] → firstin-g-*-c9.jpg · firstin-s-amb3-dl.png · firstin-s-tent3-dl.png
import cv2, numpy as np, sys
ONLY = sys.argv[1] if len(sys.argv) > 1 else ''
sys.argv = ['x', '/tmp/claude-0/s/007334237680/scratchpad/w8/o']; exec(open('tools/firstin-deck/cut/r3_bake.py', encoding='utf-8').read().split("st, rq = rd(")[0])
sys.path.insert(0, 'tools/firstin-deck/cut'); from r3_amb import ambcut
def spd(s, k, kp=0): f = s[..., :3].astype(np.float32); d = grade(f.clip(0, 255).astype(np.uint8), k) * 255; return np.dstack([d * (1 - kp) + f * kp, s[..., 3]]).clip(0, 255).astype(np.float32)
pm = lambda a: np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]]).astype(np.float32)
over = lambda b, t: t + b * (1 - t[..., 3:].clip(0, 255) / 255)
K = 2      # 조각은 두 배로 만들어 놓고 줄여 쓴다
def blob(sh, P, a, s, col=(26, 12, 10)): q = np.zeros(sh, np.uint8); cv2.fillPoly(q, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4); q = cv2.GaussianBlur(q, (0, 0), s).astype(np.float32) / 255 * a; return np.dstack([q * c for c in col] + [q * 255])
# 구급차: 너비 290(예전 좌표) · 왼쪽 위 = (325, 890)
AW = 290; am = pm(spd(ambcut(), 1.08, .08)); am = cv2.resize(am, (AW * K, round(am.shape[0] * AW * K / am.shape[1])), interpolation=cv2.INTER_AREA); AH = am.shape[0]
Ac = np.zeros(((AH + 60 * K), (AW + 80) * K, 4), np.float32); ox = 40 * K; u = AW * K / 980.; pt = lambda x, y: (ox + (x - 357) * u, 10 * K + (y - 27) * u)      # 원본 그림 좌표 → 판
Ac = over(Ac, blob(Ac.shape[:2], [pt(362, 690), pt(560, 772), pt(700, 792), pt(760, 780), pt(940, 700), pt(1210, 604), pt(1290, 560), pt(1335, 470), pt(1200, 480), pt(700, 640), pt(420, 640)], .78, 3.2 * K)); Ac = over(Ac, blob(Ac.shape[:2], [pt(300, 660), pt(420, 742), pt(600, 780), pt(720, 798), pt(800, 770), pt(700, 640), pt(380, 600)], .34, 9 * K))
for cx, cy, rx in ((722, 784, 50), (1214, 595, 46)): e = np.zeros(Ac.shape[:2], np.float32); cv2.ellipse(e, tuple(int(v) for v in pt(cx, cy)), (int(rx * u), int(13 * u)), -8, 0, 360, .9, -1, cv2.LINE_AA); e = cv2.GaussianBlur(e, (0, 0), 1.6 * K); Ac = over(Ac, np.dstack([e * 20, e * 10, e * 8, e * 255]))
t = np.zeros_like(Ac); t[10 * K:10 * K + AH, ox:ox + AW * K] = am; Ac = over(Ac, t); A0 = (325 - 40, 890 - 10)
# 의료소: 천막(렌더 420 × 420 × 3배) + 처치받는 환자와 구급대원 + 가방 든 구급대원
TS_ = .94; tn = cv2.imread('tools/firstin-deck/town/tent3d.png', -1).astype(np.float32); tn = cv2.resize(pm(tn), (420 * K, 420 * K), interpolation=cv2.INTER_AREA); tn[..., :3] *= np.float32([.90, .84, .84]); sh = tn.shape[:2]; q = lambda x, y: (x * K, y * K)
Tc = blob(sh, [q(56, 262), q(296, 204), q(372, 312), q(374, 322), q(128, 382), q(120, 372)], .62, 5 * K); Tc = over(Tc, tn)
SITP = [(1437, 850), (1435, 815), (1450, 795), (1478, 791), (1504, 801), (1514, 825), (1507, 862), (1528, 905), (1533, 908), (1530, 860), (1548, 798), (1570, 780), (1595, 778), (1618, 798), (1627, 850), (1647, 890), (1653, 940), (1656, 990), (1660, 1086), (1641, 1082), (1632, 1004), (1614, 1022), (1619, 1100), (1600, 1109), (1560, 1107), (1550, 1088), (1546, 1109), (1480, 1113), (1482, 1087), (1472, 1087), (1475, 1131), (1455, 1131), (1451, 1106), (1402, 1101), (1386, 1127), (1369, 1121), (1384, 1032), (1383, 1010), (1378, 960), (1383, 900), (1400, 870)]
sit = cv2.imread(RM + 'iso/e-tent.jpg'); g_ = np.zeros(sit.shape[:2], np.uint8); cv2.fillPoly(g_, [np.int32([((135 + (x - 1330) / 3.5) * 16, (105 + (y - 760) / 3.5) * 16) for x, y in SITP])], 255, cv2.LINE_AA, 4); sit = np.dstack([sit.astype(np.float32), g_.astype(np.float32)]); med = cutc(cv2.imread(RM + 'iso/e-medics.jpg'), [(232, 104), (252, 60), (266, 28), (298, 28), (322, 84), (330, 156), (282, 199), (256, 196)], er=1, close=3)
def person(Tc, s, box, cx, fy, h, kp=.35):
    x0, y0, x1, y1 = box; s = s[y0:y1, x0:x1].astype(np.float32); ys = np.nonzero(s[..., 3].max(1) > 120)[0]; xs = np.nonzero(s[..., 3].max(0) > 120)[0]; s = s[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; k = h * K / s.shape[0]; s = cv2.resize(pm(spd(s, 1.12, kp)), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA).clip(0, 255); H, W = s.shape[:2]; x, y = int(cx * K - W / 2), int(fy * K - H)
    e = np.zeros(Tc.shape[:2], np.float32); cv2.ellipse(e, (int(cx * K), int((fy - 3) * K)), (int(W * .46), int(6 * K)), -10, 0, 360, .55, -1); e = cv2.GaussianBlur(e, (0, 0), 3 * K); Tc = over(Tc, np.dstack([e * 20, e * 12, e * 10, e * 255])); L = np.zeros_like(Tc); L[y:y + H, x:x + W] = s; return over(Tc, L)
Tc = person(Tc, sit, (140, 108, 236, 216), 276, 330, 92); T0 = (617, 728)
MD = np.zeros((190 * K, 130 * K, 4), np.float32); MD = person(MD, med, (228, 22, 334, 202), 65, 178, 132, .3)      # 천막 앞으로 걸어오는 구급대원(따로 쓰는 조각)
wr = lambda n, L: cv2.imwrite(M + n, np.dstack([L[..., :3] / np.maximum(L[..., 3:] / 255, .004), L[..., 3]]).clip(0, 255).astype(np.uint8))
wr('s-amb3-dl.png', Ac); wr('s-tent3-dl.png', Tc)
def lay(a, L, x, y, s, k, ox, oy, blur=0):
    m = np.float32([[s / K * k, 0, x * k + ox], [0, s / K * k, y * k + oy]]); f = s / K * k; L = cv2.GaussianBlur(L, (0, 0), max(.01, .5 / f - .45)); L = cv2.warpAffine(L, m, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR).clip(0, 255); return a * (1 - L[..., 3:] / 255) + L[..., :3]
def green(b): h = cv2.cvtColor(b.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV); return ((h[..., 0] > 26) & (h[..., 0] < 62) & (h[..., 1] > 70)).astype(np.uint8)
kw = 2500 / (SW - 290); kf = .683 * 1672 / 1920
TR = {'n': (1, 0, 5), 'nw': (kw, -290 * kw, 205 * kw), 'f': (kf, -79 * 1672 / 1920, 87 * 1672 / 1920)}
DN, DF = cv2.imread(M + 'g-street-n-h-c6.jpg').astype(np.float32), cv2.imread(M + 'g-street-w-f-h-c6.jpg').astype(np.float32)
def donor(kind, sh):
    if kind == 'n': return DN
    if kind == 'f': return DF
    k, ox, oy = TR['nw']; return cv2.warpAffine(cv2.GaussianBlur(DN, (0, 0), .35), np.float32([[k, 0, ox], [0, k, oy - 5 * k]]), (sh[1], sh[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
OLD = [[(322, 1010), (330, 960), (440, 880), (600, 888), (628, 960), (622, 1040), (470, 1128), (330, 1110)], [(612, 1022), (606, 900), (640, 850), (740, 806), (800, 812), (900, 880), (906, 1022), (760, 1045)]]
def bake(src, out, kind, amb=True, cmdr=False):
    a = cv2.imread(M + 'g-' + src).astype(np.float32); k, ox, oy = TR[kind]; D = donor(kind, a.shape); H, W = a.shape[:2]; f = lambda P: np.int32([[(x * k + ox) * 16, (y * k + oy) * 16] for x, y in P]); g = np.zeros((H, W), np.uint8)
    for P in OLD if amb else OLD[1:]: cv2.fillPoly(g, [f(P)], 255, cv2.LINE_AA, 4)
    if cmdr: cv2.fillPoly(g, [f([(1236, 900), (1284, 880), (1282, 762), (1404, 762), (1408, 985), (1440, 1000), (1444, 1085), (1240, 1085), (1232, 990)])], 255, cv2.LINE_AA, 4)
    g = cv2.GaussianBlur(cv2.dilate(g, np.ones((5, 5))), (0, 0), 4 * k).astype(np.float32)[..., None] / 255; a = a * (1 - g) + D * g; base = a.copy()
    if amb: a = lay(a, Ac, *A0, 1, k, ox, oy)
    a = lay(a, Tc, *T0, TS_, k, ox, oy)
    # 앞쪽 나무는 다시 맨 앞
    z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [f([(520, 1120), (560, 1062), (640, 1040), (860, 1040), (900, 1130), (900, 1200), (500, 1200)])], 1, cv2.LINE_8, 4); z = cv2.GaussianBlur((cv2.morphologyEx(green(D) & z, cv2.MORPH_CLOSE, np.ones((5, 5)))).astype(np.float32), (0, 0), .8)[..., None]; a = a * (1 - z) + base * z
    if cmdr:      # 오른쪽 나무 꼭대기(대원 다리 앞)도 온전한 나무로
        z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [f([(1640, 860), (1800, 860), (1800, 1000), (1640, 1000)])], 1, cv2.LINE_8, 4); z = cv2.GaussianBlur((cv2.morphologyEx(green(D) & z, cv2.MORPH_CLOSE, np.ones((5, 5)))).astype(np.float32), (0, 0), .8)[..., None]; a = a * (1 - z) + D * z
    cv2.imwrite(M + 'g-' + out, a.clip(0, 255).astype(np.uint8), [1, 88]); print(out)
JOBS = [('cmd-n-i-c6', 'n', 1, 1), ('cmd-n-i-c7', 'n', 1, 1), ('entry-n-i-c6', 'n', 1, 0), ('entry-n-i-c7', 'n', 1, 0), ('handover2-n-i-c7', 'n', 1, 0), ('rescue-n-i-c7', 'n', 1, 0), ('cmd-w-f-i-c6', 'f', 1, 1), ('cmd-w-f-i-c7', 'f', 1, 1), ('entry-w-f-i-c6', 'f', 1, 0),
        ('cmd0-nw-h-c6', 'nw', 0, 0), ('entry-nw-h-c6', 'nw', 0, 0), ('request2-nw-h-c6', 'nw', 0, 0), ('assign-nw-h-c8', 'nw', 0, 0), ('deploy-nw-h-c8', 'nw', 0, 0), ('deploy2-nw-h-c8', 'nw', 0, 0)]
NEW = {n: n[:-1] + {'6': '9', '7': '10', '8': '9'}[n[-1]] for n, *_ in JOBS}      # -c6 → -c9 · -c7(불 꺼짐) → -c10 · -c8 → -c9
if __name__ == '__main__':
    for n, kd, am_, cm_ in JOBS:
        if ONLY in n: bake(n + '.jpg', NEW[n] + '.jpg', kd, bool(am_), bool(cm_))
    if ONLY in 'entry-i-c6':
        for n in ('entry', 'handover2'): d = cv2.imread(M + 'g-%s-n-i-%s.jpg' % (n, 'c9' if n == 'entry' else 'c10')); a = cv2.imread(M + 'g-%s-i-c6.jpg' % n).astype(np.float32); s = d[5:1085, :1920].astype(np.float32); g = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(g, [np.int32([(300, 860), (620, 700), (960, 700), (1020, 1000), (1000, 1079), (300, 1079)])], 1.0); g = cv2.GaussianBlur(g, (0, 0), 5)[..., None]; cv2.imwrite(M + 'g-%s-i-c9.jpg' % n, (a * (1 - g) + s * g).clip(0, 255).astype(np.uint8), [1, 88])
