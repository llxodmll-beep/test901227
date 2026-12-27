"""42쪽 클릭 3 — 구조대원 2명이 구조대상자(민간)를 들것에 태워 주출입구로 들고 나온다 → 마중 나온 구급대원 2명이 들것째 넘겨받는다 → 임시의료소로(2026-12-27 사용자 요청)
원본 = 사용자 PC(Codex)가 그린 firstin-s-rescarry-sheet.png(8칸 768px · 걸음) + firstin-s-litter-handover-sheet.png(6칸 512px · 인계). SRC=<원본 폴더>
  python3 r51_litter.py [초 …] → 초를 주면 TO 폴더에 시험 그림, 없으면 firstin-s-litter.webp(한 번 · 앞에 LEAD 만큼 기다림)"""
import os, sys, math, cv2, numpy as np
from PIL import Image
_D = os.path.dirname(os.path.abspath(__file__)); RM = _D + '/../../../taestep/media/'; SRC = os.environ['SRC'] + '/'; ARGS = sys.argv[1:]
BX, BY, BW, BH, SS = 440, 480, 520, 360, 2.0; MS = 50; LEAD = float(os.environ.get('LEAD', 5.19)); K1, K2 = .236, .384; cv2.setNumThreads(2)
def rd(n): a = np.array(Image.open(SRC + n).convert('RGBA')).astype(np.float32); a[..., 3] = np.where(a[..., 3] < 40, 0, a[..., 3]); a[..., :3] *= a[..., 3:] / 255 * np.float32([.95, .92, .97]); return a
A, B = rd('firstin-s-rescarry-sheet.png'), rd('firstin-s-litter-handover-sheet.png')
def poly(a, pts, blur=.7): m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.float32(pts) * 8))], 255, cv2.LINE_AA, 3); return a * (cv2.GaussianBlur(m.astype(np.float32), (0, 0), blur) / 255)[..., None]
def big(a, n=400):      # 동떨어진 작은 조각을 지운다
    c, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 30).astype(np.uint8)); keep = np.r_[False, st[1:, 4] >= n][l]; return a * cv2.dilate(keep.astype(np.uint8), np.ones((3, 3)))[..., None]
def navy(a): return big(a * (1 - ((a[..., 2] > 135) & (a[..., 2] > a[..., 0] + 48)))[..., None], 300)      # 바지에 딸려 온 들것 · 신발 조각
class P:      # 조각: 원본 그림 · 기준점(원본 px) · 원본 px → 화면 px
    def __init__(s, a, ax, ay, k): ys, xs = np.nonzero(a[..., 3] > 2); x0, y0, x1, y1 = max(0, xs.min() - 4), max(0, ys.min() - 4), xs.max() + 5, ys.max() + 5; s.a, s.ax, s.ay, s.k = a[y0:y1, x0:x1], ax - x0, ay - y0, k
def over(o, w): return o * (1 - w[..., 3:] / 255) + w
W, H = int(BW * SS), int(BH * SS)
def draw(p, x, y, z=1., sx=1., flip=False):
    k = p.k * z * SS; kx = k * sx * (-1 if flip else 1); a = p.a if k > .7 else cv2.GaussianBlur(p.a, (0, 0), .35 / k); return cv2.warpAffine(a, np.float32([[kx, 0, (x - BX) * SS - p.ax * kx], [0, k, (y - BY) * SS - p.ay * k]]), (W, H), flags=cv2.INTER_LINEAR if k > .5 else cv2.INTER_AREA)
_dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _gx, _gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
def morph(a, b, u):      # 두 자세 사이를 움직임으로 잇는다
    if u < .02: return a
    if u > .98: return b
    g = [np.clip(q[..., :3].mean(2) * .8 + (255 - q[..., 3]) * .9, 0, 255).astype(np.uint8) for q in (a, b)]; f, r = _dis.calc(g[0], g[1], None), _dis.calc(g[1], g[0], None); w = lambda q, fl, t: cv2.remap(q, _gx - fl[..., 0] * t, _gy - fl[..., 1] * t, cv2.INTER_LINEAR); v = E((u - .5) * 3 + .5); return w(a, f, u) * (1 - v) + w(b, r, 1 - u) * v
def shadow(o, pts):
    q = np.zeros((H, W), np.float32)
    for x, y, rx in pts: cv2.ellipse(q, (int((x - BX) * SS), int((y - BY) * SS)), (int(rx * SS), int(rx * .30 * SS)), -8, 0, 360, .5, -1)
    q = cv2.GaussianBlur(q, (0, 0), 3.2 * SS); w = np.zeros((H, W, 4), np.float32); w[..., :3] = np.float32([10, 10, 28]) * q[..., None]; w[..., 3] = q * 255; return over(o, w)
# ── 구조대원 걸음 8칸(기준점 = 들것 앞 모서리) ──
CO = (300, 488); RC = [P(np.pad(A[i // 4 * 768:i // 4 * 768 + 768, i % 4 * 768:i % 4 * 768 + 768], ((0, 0), (0, 0), (0, 0))), *CO, K1) for i in range(8)]; FOOT = (-24, 50); REAR = (68, 23)      # 기준점에서 본 앞 · 뒤 대원 발
# ── 인계 그림에서 오린 조각 ──
C6 = (1160, 885)
F6 = P(poly(B, [(1030, 650), (1120, 650), (1146, 735), (1146, 806), (1143, 828), (1138, 842), (1126, 856), (1122, 884), (1108, 888), (1084, 876), (1060, 866), (1040, 850), (1030, 800)]), *C6, K2)
L6 = P(poly(B, [(1120, 800), (1150, 790), (1200, 752), (1240, 742), (1280, 737), (1290, 726), (1302, 718), (1322, 717), (1334, 727), (1341, 745), (1352, 760), (1356, 780), (1352, 800), (1330, 818), (1230, 852), (1190, 882), (1160, 890), (1118, 884)]), *C6, K2)
R6 = P(poly(B, [(1344, 752), (1335, 728), (1327, 718), (1331, 706), (1329, 694), (1328, 684), (1326, 674), (1327, 664), (1332, 655), (1342, 648), (1354, 646), (1366, 648), (1375, 655), (1381, 666), (1382, 674), (1374, 682), (1372, 692), (1386, 704), (1398, 718), (1408, 738), (1416, 745), (1416, 790), (1410, 806), (1402, 822), (1396, 830), (1346, 826), (1338, 812), (1332, 800), (1352, 782), (1350, 762)]), *C6, K2)
LF = [P(navy(poly(B, q)), ax, ay, K2) for q, ax, ay in (([(570, 836), (612, 846), (614, 885), (642, 895), (700, 930), (700, 1024), (515, 1024), (515, 970)], 616, 833), ([(1086, 862), (1096, 862), (1112, 888), (1140, 886), (1165, 900), (1165, 990), (1080, 1014), (1020, 1012), (1020, 980), (1060, 950)], 1106, 838), ([(62, 832), (114, 843), (119, 878), (150, 886), (182, 960), (182, 990), (40, 1014), (40, 985)], 108, 838))]
LR = [P(navy(poly(B, q)), ax, ay, K2) for q, ax, ay in (([(866, 814), (884, 800), (960, 785), (985, 880), (985, 935), (830, 960), (828, 930), (862, 880)], 912, 797), ([(1342, 818), (1346, 808), (1414, 790), (1410, 830), (1455, 890), (1455, 935), (1330, 966), (1280, 962), (1280, 940), (1332, 905)], 1376, 800), ([(374, 814), (400, 796), (462, 775), (450, 900), (445, 948), (355, 920), (352, 895), (376, 880)], 419, 782))]
HF, HR = (-54, -47), (216, -85)      # 앞 · 뒤 구급대원 허리 자리(기준점에서, 인계 그림 px)
E1 = P(poly(B, [(22, 55), (132, 55), (124, 200), (125, 243), (112, 243), (109, 230), (106, 262), (62, 266), (60, 236), (57, 278), (22, 278)]), 90, 214, K2)      # 마중 나오는 구급대원 상체(오른쪽을 봄)
F2 = P(poly(B, [(670, 215), (680, 197), (695, 189), (713, 193), (724, 208), (726, 226), (718, 236), (723, 244), (743, 257), (754, 275), (765, 310), (768, 345), (757, 382), (745, 395), (754, 430), (760, 474), (736, 480), (732, 502), (682, 507), (680, 490), (698, 475), (694, 400), (693, 380), (676, 378), (655, 366), (650, 352), (656, 338), (664, 328), (669, 312), (672, 290), (677, 262), (674, 245), (674, 232)]), 700, 368, K2)
R2 = P(poly(B, [(864, 98), (870, 80), (884, 71), (900, 72), (915, 84), (922, 102), (917, 110), (926, 120), (946, 138), (957, 165), (963, 200), (957, 240), (947, 290), (945, 350), (944, 376), (900, 386), (872, 352), (876, 332), (891, 325), (888, 262), (874, 264), (866, 256), (866, 236), (882, 224), (868, 212), (862, 205), (864, 176), (868, 150), (873, 128), (868, 110)]), 876, 246, K2)
_s = poly(B, [(636, 520), (712, 520), (732, 545), (752, 566), (764, 600), (763, 690), (757, 716), (747, 748), (720, 768), (705, 773), (698, 800), (657, 800), (657, 778), (664, 768), (662, 712), (648, 706), (645, 690)]); _yy = np.arange(_s.shape[0])[:, None]; _s *= (1 - ((_yy > 700) & (_s[..., 2] > 70) & (_s[..., 1] < _s[..., 2] * .66)))[..., None]; _b = np.zeros_like(_s); _s = big(_s); _q = _s[750:800, 658:697][:, ::-1]; _b[744:794, 714:753] = _q; ST = P(big(over(_b, _s)), 700, 790, K2)      # 서 있는 구조대원 — 들것에 가린 오른발은 왼발을 뒤집어 채운다
E = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1))); lerp = lambda a, b, u: a + (b - a) * u; dep = lambda y: float(np.interp(y, [600, 800], [.96, 1.06]))
def way(P_, u):      # 꺾은 길을 고른 빠르기로
    P_ = np.float32(P_); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; return float(np.interp(u * d[-1], d, P_[:, 0])), float(np.interp(u * d[-1], d, P_[:, 1])), float(u * d[-1])
def rl(x): return 615 + max(0, 884 - x) * .30      # 앞 대원 발의 높이
X0, X1 = 944, 712; TA, TB = .15, 3.75; HP = (X1 - FOOT[0], rl(X1) - FOOT[1]); STEP = 55 / 4
T_ALL, T_REL, T_PIV, T_GO, T_END = 4.0, 4.75, 5.35, 5.8, 8.1; GOAL = (604 - FOOT[0], 748 - FOOT[1])
AF, AR = (HP[0] - 2, HP[1] + 3), (HP[0] + 78, HP[1] - 41)      # 앞 · 뒤 구급대원이 잡는 자리
OPEN = np.zeros((H, W), np.float32); _px = _gx / SS + BX; _py = _gy / SS + BY; OPEN[(_px < 844) | ((_px < 923) & (_py > 486))] = 1; OPEN = cv2.GaussianBlur(OPEN, (0, 0), 1)[..., None]
def legs(set_, ph, x, y, z=1., flip=False, still=False, sx=1.):
    j = int(ph) % 3; f = ph - int(ph); a = draw(set_[2] if still else set_[j], x, y, z, sx, flip); return a if still else morph(a, draw(set_[(j + 1) % 3], x, y, z, sx, flip), f)
def comer(o, x, y, d, z, still=False, sx=1.):      # 마중 나오는 구급대원: x · y = 발
    z *= dep(y); hy = y - 160 * K2 * z; bob = 0 if still else 1.3 * abs(math.sin(math.pi * d / 58)); return over(over(o, legs(LF, d / 58 * 3, x, hy - bob - 7 * K2 * z, z, True, still, sx)), draw(E1, x, hy - bob + 1, z * 1.08, sx))
def turn(t, a, b, D=.2): u = t / D; return (0, 1 - .42 * E(u * 2)) if u < .5 else (1, .58 + .42 * E(u * 2 - 1))
PA, PB = [(648, 778), (700, 742), (AF[0] + 8, AF[1] + 53)], [(600, 806), (724, 782), (822, 706), (AR[0] + 15, AR[1] + 53)]
# 배경에 서 있는 현장지휘관은 이 사람들보다 앞에 있다 → 그 자리는 비운다(r29 와 같은 방법)
_g = cv2.imread(RM + 'firstin-g-rescue-n-i-c12h.jpg'); _k = 2128 / 2660.; _r = (int((832 + 205) / _k), int((616 + 4) / _k), int(92 / _k), int(174 / _k)); _p = 30; _q = _g[_r[1] - _p:_r[1] + _r[3] + _p, _r[0] - _p:_r[0] + _r[2] + _p]
_m = np.zeros(_q.shape[:2], np.uint8); cv2.grabCut(_q, _m, (_p, _p, _r[2], _r[3]), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT); _m = cv2.morphologyEx(((_m == 1) | (_m == 3)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); _n, _l, _st, _ = cv2.connectedComponentsWithStats(_m); _m = (_l == 1 + _st[1:, 4].argmax()).astype(np.float32)
_f = np.zeros(_g.shape[:2], np.float32); _f[_r[1] - _p:_r[1] + _r[3] + _p, _r[0] - _p:_r[0] + _r[2] + _p] = _m; HOLE = cv2.warpAffine(cv2.GaussianBlur(_f, (0, 0), .8), np.float32([[_k * SS, 0, (-205 - BX) * SS], [0, _k * SS, (-4 - BY) * SS]]), (W, H), flags=cv2.INTER_AREA)[..., None]
def scene(t):
    o = np.zeros((H, W, 4), np.float32)
    if t < .02: return o
    # 1) 구조대원 + 들것
    if t < T_REL + .2:
        u = float(np.clip((t - TA) / (TB - TA), 0, 1)); u = u if u < .85 else .85 + .15 * math.sin((u - .85) / .15 * math.pi / 2) ; x = lerp(X0, X1, u); y = rl(x); d = X0 - x; ph = d / STEP; j = int(ph) % 8; z = lerp(.93, 1, E((884 - x) / 140)); px, py = x - FOOT[0] * z, y - FOOT[1] * z; stop = u >= .999
        bob = 0 if stop else 1.0 * math.sin(math.pi * d / 55 * 2); f = draw(RC[2], px, py, z); q = morph(draw(RC[j], px, py + bob, z), draw(RC[(j + 1) % 8], px, py + bob, z), ph - int(ph)) if not stop else f
        if TB - .3 < t < TB + .001: q = morph(q, draw(RC[2], px, py, z), E((t - TB + .3) / .3))
        g = shadow(np.zeros_like(o), [(x + 4, y - 4, 30), (px + REAR[0], py + REAR[1] - 2, 26)]); g = over(g, q) * OPEN
    rel = E((t - T_REL) / .2)
    mv = E((t - T_REL - .1) / .8); s1, s2 = (lerp(HP[0] - 16, HP[0] + 2, mv), lerp(HP[1] + 44, HP[1] + 6, mv)), (lerp(HP[0] + 66, HP[0] + 76, mv), lerp(HP[1] + 22, HP[1] + 2, mv)); st = lambda q, fl: draw(ST, q[0], q[1] - (1.6 * abs(math.sin(math.pi * 2 * mv)) if 0 < mv < 1 else 0), .985 * dep(q[1]), flip=fl)
    if t >= T_REL: o = shadow(o, [(*s1, 22), (*s2, 22)]); sr = over(st(s2, True), st(s1, False)); o = over(o, sr)
    elif t < T_REL: o = over(o, g)
    # 2) 구급대원
    ga, gb = (t - .5) / 3.0, (t - .8) / 3.05; fade = float(np.clip(t / .4, 0, 1))
    if t < T_REL: pass
    else:
        w = float(np.clip((t - T_GO) / (T_END - T_GO), 0, 1)); w = w * w * (3 - 2 * w) * .4 + w * .6; cx, cy = lerp(HP[0], GOAL[0], w), lerp(HP[1], GOAL[1], w); L = math.hypot(GOAL[0] - HP[0], GOAL[1] - HP[1]) * w; go = 0 < w < 1; ph = 2 + L / 58 * 3; b = 1.1 * abs(math.sin(math.pi * L / 58)) if go else 0
        z = 1 + .05 * w
        def leg(S_, h, off): return legs(S_, ph + off, cx + h[0] * K2 * z, cy + h[1] * K2 * z - b, z, still=not go)
        if t >= T_PIV: o = shadow(o, [(cx - 22, cy + 48, 28), (cx + 74, cy + 28, 26)])
        lit = draw(L6, cx, cy - b, z)
        if t >= T_PIV + .13: o = over(o, over(leg(LR, HR, 1.5), draw(R6, cx, cy - b, z)))
        o = over(o, lit)
    if T_REL <= t < T_REL + .2: o = over(o, g * (1 - rel))
    if t < T_ALL + .1 or t < T_PIV + .3:
        ang = lambda pth, u: way(pth, E(u) * .35 + float(np.clip(u, 0, 1)) * .65)
        # 뒤쪽을 잡을 사람
        if gb < 1: x, y, d = ang(PB, gb); o = shadow(o, [(x, y - 2, 19)]) if fade == 1 else o; o = over(o, comer(np.zeros_like(o), x, y, d, 1., gb <= 0) * fade)
        elif t < T_PIV + .13:
            k, sx = turn(t - (.55 + 3.3), 0, 1) if t < .55 + 3.3 + .26 else (1, 1); o = shadow(o, [(PB[-1][0], PB[-1][1] - 2, 19)]); o = over(o, comer(np.zeros_like(o), *PB[-1][:2], 0, 1., True, sx) if k == 0 else draw(R2, *AR, 1., sx))
        if ga < 1: x, y, d = ang(PA, ga); o = shadow(o, [(x, y - 2, 20)]) if fade == 1 else o; o = over(o, comer(np.zeros_like(o), x, y, d, 1.02, ga <= 0) * fade)
        elif t < T_PIV + .13:
            k, sx = turn(t - 3.5, 0, 1) if t < 3.76 else (1, 1); sx *= 1 - .42 * E((t - T_PIV) / .13); o = shadow(o, [(PA[-1][0], PA[-1][1] - 2, 20)]); o = over(o, comer(np.zeros_like(o), *PA[-1][:2], 0, 1.02, True, sx) if k == 0 else draw(F2, *AF, 1.02, sx))
    if t >= T_PIV + .13: sx = .58 + .42 * E((t - T_PIV - .13) / .14); f_ = over(leg(LF, HF, 0), draw(F6, cx, cy - b, z)); o = over(o, f_ if sx > .99 else cv2.warpAffine(f_, np.float32([[sx, 0, (cx - 20 - BX) * SS * (1 - sx)], [0, 1, 0]]), (W, H)))
    return o * (1 - HOLE)
END = T_END + .5; N_ = int(END * 1000 / MS) + 1
def un(a): q = a.copy(); q[..., :3] = q[..., :3] * 255 / np.maximum(q[..., 3:], 1); return Image.fromarray(q.clip(0, 255).astype(np.uint8), 'RGBA')
if __name__ == '__main__':
    if ARGS:
        for t in ARGS: un(scene(float(t))).save(os.environ['TO'] + '/l_%05.2f.png' % float(t))
        sys.exit()
    fr = [un(scene(i * MS / 1000)) for i in range(N_)]; nm = os.environ.get('OUT', RM + 'firstin-s-litter.webp'); fr[0].save(nm, save_all=True, append_images=fr[1:], duration=[int(LEAD * 1000)] + [MS] * (len(fr) - 1), loop=1, quality=78, method=3, alpha_quality=86); print(fr[0].size, len(fr), os.path.getsize(nm) // 1024, 'KB', '때', dict(나옴=TA, 멈춤=TB, 함께잡음=T_ALL, 손놓음=T_REL, 출발=T_GO, 도착=T_END))
