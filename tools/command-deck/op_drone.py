"""15쪽 3판 카메라 콘티(2026-12-30 사용자 지시: 드론이 따라가며 찍는 출동 → 지붕을 뚫고 안을 보여 줌 → 스윽 옮겨 지휘권 이양).
멀리서 비스듬히 내려다보는 한 가지 각도(축측)로 처음부터 끝까지 찍는다: 화면을 밀고 당기는 것 = 카메라가 움직이는 것이라 어디서도 끊기지 않는다.
바닥 좌표(m) u = 길을 따라 오른쪽, v = 공장 벽(0)에서 앞쪽, z = 높이.   python op_drone.py <mp4> | python op_drone.py still <초…>"""
import os, math, os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
A, B = math.radians(25), math.radians(36); ca, sa, cp, sp = math.cos(A), math.sin(A), math.cos(B), math.sin(B); W, H, SS, FPS = 1280, 720, 2, 20
prj = lambda u, v, z=0.: (u * ca + v * sa, (v * ca - u * sa) * sp - z * cp)
E = lambda t, a, b: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1, max(0, (t - a) / (b - a))))
FT = lambda z: ImageFont.truetype('/home/user/test901227/.claude/skills/bookforge/assets/fonts/Pretendard-Bold.ttf', z)
TS, END = 11., 38.      # 지휘차가 서는 때
PATH = __import__('os').environ.get('CAMP', 'd'); VEL = dict(c=14., d=11.5)
def travel(t, u1, lag=0.):      # 서는 자리까지 남은 거리: 9 m/s 로 오다가 4초 동안 일정하게 줄여 선다
    q = TS + lag - t; v_ = VEL[PATH]; return u1 + (0 if q <= 0 else v_ / 8 * q * q if q < 4 else v_ * (q - 2))
LV = 11.6; NO = set(os.environ.get('NO', '').split(',')); LAG = dict(cmd=0, res=.2, bus=.4); STOP = dict(cmd=23., res=31., bus=41.5)
import os, numpy as np, cv2; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import op_gait as GT
FIRE = math.atan2(-9, 5); OFF1 = GT.Walk([(14.2, 8.3), (14.35, 9.5), (15.3, 10.9)], 21.4, face0=FIRE, face1=math.atan2(.75, 1.6)); BOSS = GT.Walk([(23.9, 14.3), (21.7, 14.1), (18.9, 13.), (16.9, 11.65)], 18.6, face0=math.atan2(1, -1.2), face1=math.atan2(-.75, -1.6)); OFF2 = GT.Walk([(15.3, 10.9), (15.4, 9.6), (16.3, 8.6), (17.6, 8.1)], 31.5, face0=math.atan2(.75, 1.6), face1=math.atan2(-6, 4))
az_ = lambda h: math.degrees(math.atan2(math.cos(h) * ca + math.sin(h) * sa, math.sin(h) * ca - math.cos(h) * sa))
# 주정차 차량(2026-12-30 사용자 지시 「출동로에 주정차들 트럭도 있고」): (종류, u 시작, v 시작, 앞 방향 +1=우리 쪽 · -1=현장 쪽, 비상등)
KIND = dict(cargo=(5.1, 1.75, 1.95, (46, 96, 176)), cargo2=(7.6, 2.2, 2.5, (232, 232, 226)), boxt=(7.2, 2.2, 3.1, (236, 236, 230)), wing=(9.6, 2.4, 3.6, (206, 214, 222)), trail=(13.4, 2.4, 3.7, (176, 74, 52)), van=(5., 1.8, 2., (66, 72, 82)), sedan=(4.6, 1.75, 1.4, (196, 200, 206)), suv=(4.7, 1.85, 1.7, (52, 60, 74)), taxi=(4.6, 1.75, 1.45, (238, 146, 40)), fork=(2.6, 1.2, 2.1, (240, 182, 36)))
PARK = [('sedan', 197, 2.7, -1, 0), ('wing', 184, 2.7, -1, 0), ('boxt', 160, 2.7, -1, 0), ('cargo', 152, 2.7, -1, 0), ('boxt', 125, 2.7, -1, 1), ('cargo', 118.4, 2.7, -1, 0), ('fork', 114.6, 3., -1, 0), ('van', 98, 2.7, -1, 0), ('suv', 91, 2.7, -1, 0), ('boxt', 63, 2.7, -1, 0), ('sedan', 56, 2.7, -1, 0), ('cargo', -21, 2.7, -1, 0), ('sedan', -30, 2.7, -1, 0), ('wing', -46, 2.7, -1, 0), ('van', -64, 2.7, -1, 0),
        ('suv', 203, 12.2, 1, 0), ('cargo', 195, 12.3, 1, 0), ('sedan', 187.5, 12.3, 1, 0), ('taxi', 176, 12.3, 1, 0), ('cargo', 162, 12.3, 1, 0), ('cargo2', 140, 11.95, 1, 1), ('sedan', 132, 12.3, 1, 0), ('cargo', 124, 12.3, 1, 1), ('taxi', 116, 12.3, 1, 0), ('suv', 107.5, 12.2, 1, 0), ('cargo', -40, 12.3, 1, 0), ('boxt', -52, 11.9, 1, 0), ('sedan', -62, 12.3, 1, 0)]      # 카메라 쪽(왼쪽)에는 낮은 차만 — 출동대를 가리지 않게
def parked(box, g, t):      # 두 화면이 함께 쓴다: box(u0,u1,v0,v1,z0,z1,색)
    def one(n, u, v, d, hz):
        l, w_, z, c = KIND[n]; U = lambda a: u + a if d < 0 else u + l - a; bx = lambda a, b, z0, z1, k, i=0.: box(min(U(a), U(b)), max(U(a), U(b)), v + i, v + w_ - i, z0, z1, k); G = (30, 36, 48); W_ = [(30, 30, 32)]
        g([(u - .2, v - .15, 0), (u + l + .2, v - .15, 0), (u + l + .2, v + w_ + .15, 0), (u - .2, v + w_ + .15, 0)], (0, 0, 0, 80)); cab = 1.6 if n in ('cargo',) else 2.1
        parts = []
        if n == 'cargo': parts = [(cab + .1, l, .55, .95, (120, 126, 134)), (cab + .5, l - .3, .95, 1.75, (188, 146, 92)), (0, cab, .4, z, c)]
        elif n == 'cargo2': parts = [(cab + .1, l, .7, 1.2, (92, 100, 112)), (cab + .4, l - .2, 1.2, 2.3, (70, 128, 88)), (0, cab, .5, z, c)]
        elif n in ('boxt', 'wing', 'trail'): parts = [(cab + .15, l, .75, z, c if n != 'boxt' else (240, 240, 236)), (0, cab, .5, 2.6, {'boxt': (70, 118, 190), 'wing': (236, 236, 232), 'trail': (60, 74, 98)}[n])]
        elif n == 'fork': parts = [(.9, 2.6, .3, 1.1, c), (1., 2.3, 2., 2.1, (40, 42, 46)), (0, .8, .5, 1.3, (190, 148, 96))]
        elif n == 'van': parts = [(0, l, .35, z, c)]
        else: parts = [(0, l, .3, z * .62, c), (l * .24, l * .84, z * .62, z, G)]
        for a, b, z0, z1, k in sorted(parts, key=lambda p: -abs(U(p[0]) * 0 + (U((p[0] + p[1]) / 2) - 999))): bx(a, b, z0, z1, k, .12 if k == G else 0)
        if n in ('cargo', 'cargo2', 'boxt', 'wing', 'trail', 'van'): tp = z if n in ('cargo', 'cargo2', 'van') else 2.6; e = U(-.01); g([(e, v + .15, tp * .58), (e, v + w_ - .15, tp * .58), (e, v + w_ - .15, tp * .9), (e, v + .15, tp * .9)], G) if d > 0 else None; s = v + w_ + .02; g([(U(.25), s, tp * .58), (U(1.3), s, tp * .58), (U(1.3), s, tp * .88), (U(.25), s, tp * .88)], G)
        for a in (.18, .8): x = U(l * a); g([(x + .42 * math.cos(m * .5236), v + w_ + .03, .42 + .42 * math.sin(m * .5236)) for m in range(12)], (24, 24, 26))
        if hz and int(t * 3) % 2:
            for y in (v + .05, v + w_ - .35): e = u + l + .03; g([(e, y, .75), (e, y + .3, .75), (e, y + .3, 1.05), (e, y, 1.05)], (255, 176, 32))
    return [((3 if v < 8 else 5) * 1e4 + u + KIND[n][0] / 2, (lambda q=(n, u, v, d, hz): one(*q))) for n, u, v, d, hz in PARK]
lane = lambda u: 5.6 + 2. * E(-u, -160, -142) * (1 - E(-u, -110, -97)) + 6. * E(-u, -99, -62)      # 오른쪽 차로 → 세워 둔 트레일러를 비켜 → 현장 앞에서 공장과 먼 쪽
CAMK = [(8.2, 23.6, -4.2, 2, 23.2), (11.2, 22, -4.5, 2, 21), (13.8, 25., -4.6, 0, 86), (17.2, 25., -4.6, 0, 86), (20.8, 20., 4.6, 1.2, 50), (23.6, 19.2, 6.0, 1.2, 60), (26., 17.6, 7.5, 1.1, 90), (30.6, 17.5, 7.8, 1.1, 94), (34.6, 20., 4.3, 1.4, 49), (42, 20., 4.3, 1.4, 49)]
def cam(t):
    def at(k): _, u, v, z, s = k; u = travel(t, STOP['cmd']) + 15.5 if u == 'cmd' else u; return (*prj(u, v, 0 if v == 9 else z), math.log(s)) if not isinstance(k[1], str) else (*prj(u, 5.5, 0), math.log(s))
    for a, b in zip(CAMK, CAMK[1:]):
        if t <= b[0]: k = E(t, a[0], b[0]); p, q = at(a), at(b); return tuple(x + (y - x) * k for x, y in zip(p[:2], q[:2])) + (math.exp(p[2] + (q[2] - p[2]) * k),)
    p = at(CAMK[-1]); return p[0], p[1], math.exp(p[2])
CAP = [(0, 6.6, '① 출동: 드론이 뒤에서 따라가고, 앞에 검은 연기가 보인다'), (6.6, 9.1, '② 드론이 앞질러 연기 속을 지나 공장 위로'), (9.1, 11.4, '③ 도착: 불 난 공장, 선착대가 이미 진압 중'), (11.4, 17.4, '④ 지붕을 뚫고 안으로: 고립된 작업자 2명'), (17.4, 24.4, '⑤ 스윽 물러나 길로: 지휘대장이 내려 걸어온다'), (24.4, 31.2, '⑥ 마주 보고 대면보고 · 지휘권 이양'), (31.2, 99, '⑦ 지휘대장이 지휘, 선착대장은 단위지휘관으로')]
CUT = 8.3      # 연기가 화면을 다 덮는 때: 뒤에서 보는 화면 → 공장 위 화면
HALLS = ((172, 206, 17, 6.5, (150, 152, 156), (96, 108, 126)), (138, 168, 19, 8, (170, 158, 142), (120, 92, 80)), (106, 134, 16, 6, (140, 150, 162), (84, 104, 134)), (78, 102, 18, 7.5, (176, 170, 158), (92, 96, 104)), (50, 74, 17, 6.2, (152, 148, 140), (84, 104, 120)), (0, 44, 20, 7.2, (178, 168, 156), (76, 100, 144)), (-46, -6, 18, 6.6, (150, 152, 158), (90, 104, 124)), (-100, -52, 17, 6.4, (152, 150, 146), (88, 100, 118)))
# 산업단지(2026-12-30 사용자 지시 「주변 배경은 산업단지 공업단지 느낌으로」): (종류, u, v, 크기…). 길 왼쪽 가까운 곳은 낮은 야적장만 두어 출동대를 가리지 않는다
BACK = [('hall', u, u + l, v, v + d, z, c) for u, l, v, d, z, c in ((196, 50, -62, 32, 11, 0), (146, 44, -66, 36, 9.5, 1), (100, 40, -62, 32, 12, 2), (52, 42, -64, 34, 10, 3), (-8, 54, -72, 34, 13, 1), (-70, 56, -64, 34, 10.5, 0), (-140, 62, -66, 36, 12, 2), (120, 70, -118, 40, 15, 3), (20, 80, -124, 42, 17, 0), (-90, 90, -122, 44, 16, 1), (-230, 80, -70, 40, 13, 3))]
BACK += [('stack', u, v, h_, r_) for u, v, h_, r_ in ((78, -84, 27, 1.2), (72, -84, 27, 1.2), (-90, -96, 36, 1.8), (-190, -90, 44, 2.4))] + [('silo', u, v, h_, r_) for u, v, h_, r_ in ((96, -34, 14, 3), (89, -34, 14, 3), (-58, -34, 15, 3.4), (-66, -34, 15, 3.4), (-74, -34, 15, 3.4))]
LEFT = [('hall', u, u + l, v, v + d, z, c) for u, l, v, d, z, c in ((60, 62, 58, 36, 9, 2), (-10, 58, 56, 34, 10, 0), (-84, 62, 58, 38, 9, 3), (-170, 70, 54, 40, 11, 1), (-280, 90, 40, 50, 12, 2))] + [('stack', u, v, h_, r_) for u, v, h_, r_ in ((-90, 82, 30, 1.6), (-200, 66, 40, 2.2))] + [('hall', u, u + l, v, v + d, z, c) for u, l, v, d, z, c in ((40, 26, 33, 12, 4.2, 1), (-56, 26, 32, 13, 4.6, 3))]
YARD = [('box', u, u + 12.2, v, v + 2.4, z, c) for u, v, z, c in ((150, 22, 2.6, 0), (150, 25, 2.6, 1), (136, 22, 2.6, 2), (92, 23, 2.6, 3), (92, 26, 5.2, 0), (78, 23, 2.6, 1), (78, 26, 2.6, 2), (30, 24, 5.2, 1), (30, 27, 5.2, 3), (16, 24, 2.6, 0), (-60, 22, 5.2, 2), (-60, 25, 5.2, 0), (-74, 22, 5.2, 1))] + [('silo', u, v, 5.5, 4.5) for u, v in ((-16, 32), (-28, 32), (-16, 43), (-28, 43), (-110, 30), (-122, 30))] + [('box', u, u + 4.6, v, v + 1.8, 1.5, 4 + (k + j) % 4) for j, v in enumerate((20.5, 27.5)) for k, u in enumerate((104, 109.5, 115, 120.5)) for u in [u]]
HC = ((158, 164, 170), (176, 168, 152), (146, 158, 172), (166, 160, 154)); HR = ((92, 104, 120), (86, 108, 132), (112, 96, 88), (98, 104, 108)); BC = ((176, 74, 52), (58, 98, 150), (84, 120, 92), (196, 146, 60), (206, 210, 214), (54, 62, 76), (150, 40, 44), (236, 236, 232))
GEO = None      # 목록을 넣으면 그리지 않고 카메라와 면(세계 좌표)만 담는다: op_film.py 가 쓴다
OVR = None      # 길 카메라: c = 3판(멀리), d = 4판(가까이) · OVR = (눈, 보는 곳, 화각)이면 그 자리에서 본다
def _c(t):
    k = E(t, 5.8, CUT + .5); cu = travel(t, STOP['cmd']); lp = lambda a, b: a + (b - a) * k; lo = 1 - E(t, .2, 3.4)
    C = np.array([lp(cu + 56 - .3 * t - 13 * lo, 47), lp(38 - 13 * lo, -4), lp(17.5 + .2 * t - 8.5 * lo, 21)]); L = np.array([lp(cu - 26, 24), lp(-6, -11), lp(2.2 + 1.2 * lo, 17)])
    return C, L, .78
def _d(t):      # 출동대 바로 뒤 옆 위에 붙어 가며 앞의 불난 공장을 함께 담는다
    k = E(t, 5.6, CUT + .5); cu = travel(t, STOP['cmd']); lp = lambda a, b: a + (b - a) * k; lo = 1 - E(t, .3, 4.2)
    return np.array([lp(cu + 43 - 7 * lo, 47), lp(27 - 5 * lo, -4), lp(11.5 - 5. * lo, 21)]), np.array([lp(cu - 26, 24), lp(-6.5 + 1.5 * lo, -11), lp(3.4 + 1.4 * lo, 17)]), .80
def chase(t):
    """출동대 뒤쪽 위에서 앞(불 난 공장)을 보며 따라가는 드론. 끝에는 앞질러 연기 속으로 들어간다."""
    w, h = W * SS, H * SS; C, L, FO_ = (OVR if OVR is not None else (_c if PATH == 'c' else _d)(t)); f = L - C; f /= np.linalg.norm(f); rt = -np.cross(f, [0, 0, 1.]); rt /= np.linalg.norm(rt); up = np.array([0, 0, 1.]) - f * f[2]; up /= np.linalg.norm(up); Fo = w * FO_; X0, Y0 = w * .5, h * .5
    I = Image.new('RGB', (w, h)); a = np.array(I); hz = Y0 + Fo * f[2] / math.hypot(f[0], f[1]); y = np.arange(h); q = np.clip(y / max(hz, 1), 0, 1)[:, None]; sky = np.array([58, 92, 156]) * (1 - q) + np.array([236, 184, 150]) * q; a[:] = np.where(y[:, None] < hz, sky, np.array([112, 116, 112]))[:, None]; I = Image.fromarray(a.astype(np.uint8)); D = ImageDraw.Draw(I, 'RGBA')
    vw = lambda p: (lambda d: (float(d @ rt), float(d @ up), float(d @ f)))(np.array(p, float) - C); sc = lambda v: (X0 + Fo * v[0] / v[2], Y0 - Fo * v[1] / v[2])
    if GEO is not None: GEO.append((C, rt, up, f, FO_))
    def g(Q, c):
        if GEO is not None: GEO.append([tuple(map(float, (*q, 0)[:3])) for q in Q]); return
        V = [vw((*q, 0)[:3]) for q in Q]; o = []
        for a_, b_ in zip(V, V[1:] + V[:1]):
            if a_[2] > .5: o.append(a_)
            if (a_[2] > .5) != (b_[2] > .5): m = (a_[2] - .5) / (a_[2] - b_[2]); o.append(tuple(x + (z - x) * m for x, z in zip(a_, b_)))
        if len(o) > 2: D.polygon([sc(v) for v in o], fill=c)
    fl = lambda a_, b_, c_, d_, col, z=0: g([(a_, c_, z), (b_, c_, z), (b_, d_, z), (a_, d_, z)], col); dim = lambda c, m: tuple(int(x * m) for x in c)
    s_ = np.random.RandomState(8); hx = (54 - math.degrees(math.atan2(rt[0], rt[1]))) * 0
    for i in range(46): x = (i / 45 - .5) * w * 1.15 + X0; hh = h * (.008 + .02 * s_.rand()); D.rectangle((x - w * .012, hz - hh, x + w * .016, hz + 4), fill=(128, 128, 140)); i % 7 == 3 and D.rectangle((x, hz - h * (.05 + .03 * s_.rand()), x + w * .0022, hz), fill=(136, 128, 138))      # 멀리 보이는 단지의 공장 · 굴뚝
    [D.polygon([(X0 + (i / 24 - .5) * w * 1.1, hz - h * (.018 + .014 * math.sin(i * 1.3 + 1) + .008 * math.sin(i * 2.9))) for i in range(25)] + [(w * 1.05, hz + 2), (-w * .05, hz + 2)], fill=(104, 126, 118))]
    fl(-600, 260, -260, 220, (122, 122, 120)); fl(-600, 260, -29, -21, (92, 94, 98)); fl(-600, 260, 46, 53, (92, 94, 98))
    for a_ in (170, 70, 4, -100): fl(a_, a_ + 6.5, 16.8, 47, (100, 102, 106))      # 뒷길 · 샛길
    fl(-400, 260, 2.6, 14.2, (70, 72, 78)); fl(-400, 260, 0, 2.6, (134, 136, 140)); fl(-400, 260, 14.2, 16.8, (134, 136, 140)); [fl(a_, a_ + 3, 8., 8.25, (240, 188, 40)) for a_ in range(-120, 200, 6)]
    def box(u0, u1, v0, v1, z0, z1, c):
        for n, Q, m in (((1, 0, 0), [(u1, v0, z0), (u1, v1, z0), (u1, v1, z1), (u1, v0, z1)], .78), ((-1, 0, 0), [(u0, v0, z0), (u0, v1, z0), (u0, v1, z1), (u0, v0, z1)], .7), ((0, 1, 0), [(u0, v1, z0), (u1, v1, z0), (u1, v1, z1), (u0, v1, z1)], 1.), ((0, -1, 0), [(u0, v0, z0), (u1, v0, z0), (u1, v0, z1), (u0, v0, z1)], .85), ((0, 0, 1), [(u0, v0, z1), (u1, v0, z1), (u1, v1, z1), (u0, v1, z1)], 1.12)):
            if np.dot(n, C - np.array(Q[0], float)) > 0: g(Q, tuple(min(255, x) for x in dim(c, m)))
    def hall(u0, u1, d, z, c, rc, fire):
        box(u0, u1, -d, 0, 0, z, c); C[0] > u1 and g([(u1, 0, z), (u1, -d / 2, z + 2.6), (u1, -d, z)], dim(c, .78)); C[2] > z and (g([(u0, -d, z), (u1, -d, z), (u1, -d / 2, z + 2.6), (u0, -d / 2, z + 2.6)], dim(rc, .8)), g([(u0, 0, z), (u1, 0, z), (u1, -d / 2, z + 2.6), (u0, -d / 2, z + 2.6)], rc))
        if fire and C[2] < z:      # 눈높이에서 본 불 난 공장: 공장 위 장면과 같은 창 · 입구
            [g([(a_, .02, 4.7), (a_ + 3.4, .02, 4.7), (a_ + 3.4, .02, 6.2), (a_, .02, 6.2)], (54, 60, 72)) for a_ in (1.5, 6.2, 10.9, 15.6, 20.3, 25., 29.7, 34.4, 39.1)]; g([(20.4, .02, 0), (27.2, .02, 0), (27.2, .02, 4), (20.4, .02, 4)], (30, 30, 34)); g([(20.4, .02, 3.5), (27.2, .02, 3.5), (27.2, .02, 4), (20.4, .02, 4)], (120, 124, 130)); return
        for a_ in range(int(u0) + 2, int(u1) - 4, 5): hot = fire and a_ > 18 and 'fire' not in NO; g([(a_, .02, z - 2.5), (a_ + 3.2, .02, z - 2.5), (a_ + 3.2, .02, z - 1), (a_, .02, z - 1)], (255, 146, 36) if hot else (54, 60, 72))
    def smoke():
        if 'smoke' in NO: return
        for i in range(46):
            q = (t * .06 + i / 46) % 1; p = (33 + 3 * math.sin(i * 2.4) + 34 * q * q, -9 + 2.5 * math.sin(i * 1.7), 7 + 62 * q); v = vw(p)
            if v[2] < 1: continue
            x, y_ = sc(v); R_ = (2.8 + 15 * q ** .8) * Fo / v[2]; o = int(205 * (1 - q) ** .55 * min(1, q * 14)); D.ellipse((x - R_, y_ - R_ * .85, x + R_, y_ + R_ * .85), fill=(40 + int(60 * max(0, .12 - q) * 8), 36, 40, o))
        for i in range(5): z = 3.5 + 1.5 * math.sin(t * 9 + i * 2); a_ = 25 + 4 * i; g([(a_ - 1.8, -8, 8.6), (a_ + 1.8, -8, 8.6), (a_ + .4, -8, 8.6 + z)], (255, 132, 32, 235))
    def tree(u, v): x = vw((u, v, 0)); x[2] > 2 and 'cast' not in NO and (g([(u - .15, v, 0), (u + .15, v, 0), (u + .15, v, 1.2), (u - .15, v, 1.2)], (96, 74, 52)), (lambda c_, R_: D.ellipse((c_[0] - R_, c_[1] - R_, c_[0] + R_, c_[1] + R_), fill=(74, 128, 66)))(sc(vw((u, v, 1.7))), .9 * Fo / x[2]))
    def car(n):
        l, w_, z, c = dict(cmd=(5.1, 1.9, 2., (204, 32, 32)), res=(7.9, 2.4, 3.1, (238, 112, 28)), bus=(7.4, 2.3, 2.8, (240, 124, 36)))[n]; u = travel(t, STOP[n], LAG[n]); LV = lane(u); fl(u - .3, u + l + .3, LV - .2, LV + .2 + w_, (0, 0, 0, 90)); box(u, u + l, LV, LV + w_, .35, z, c); g([(u + l + .01, LV + .2, z * .56), (u + l + .01, LV - .2 + w_, z * .56), (u + l + .01, LV - .2 + w_, z * .9), (u + l + .01, LV + .2, z * .9)], (28, 32, 42)); g([(u + .5, LV + .01 + w_, z * .58), (u + l * (.92 if n != 'res' else .25), LV + .01 + w_, z * .58), (u + l * (.92 if n != 'res' else .25), LV + .01 + w_, z * .88), (u + .5, LV + .01 + w_, z * .88)], (28, 32, 42)); on = int(t * 5 + len(n)) % 2
        for q in (.18, .8): g([(u + l * q + .45 * math.cos(m * .5236), LV + .02 + w_, .45 + .45 * math.sin(m * .5236)) for m in range(12)], (22, 22, 24))
        for y_ in (LV + .1, LV - .25 + w_): g([(u + l + .02, y_, .8), (u + l + .02, y_ + .25, .8), (u + l + .02, y_ + .25, 1.1), (u + l + .02, y_, 1.1)], (255, 50, 40))
        box(u + .5, u + .9, LV + .2, LV - .2 + w_, z, z + .32, (255, 70, 70) if on else (150, 20, 20))
        if n == 'res': box(u + l - 3.4, u + l - .6, LV + .9, LV + 1.5, z, z + .8, (244, 132, 30))
    O = [((a_ + b_) / 2 if C[2] > 4 else -abs((a_ + b_) / 2 - 22), (lambda q=q, i=i: hall(*q, i == 5))) for i, q in enumerate(HALLS) for a_, b_ in [q[:2]]] + [(33.5, smoke)] + [(u + 6e4, lambda u=u: tree(u, 15.6)) for u in range(-90, int(travel(t, STOP['cmd'])) + 34, 13)] + [] if 'cast' in NO else [((a_ + b_) / 2, (lambda q=q, i=i: hall(*q, i == 5))) for i, q in enumerate(HALLS) for a_, b_ in [q[:2]]] + [(33.5, smoke)] + [(u + 6e4, lambda u=u: tree(u, 15.6)) for u in range(-90, int(travel(t, STOP['cmd'])) + 34, 13)] + [(travel(t, STOP[n], LAG[n]) + 3 + 4e4, lambda n=n: car(n)) for n in STOP] + [(10 + 3e4, lambda: (box(-1.4, 6.2, 3.5, 5.9, .35, 3., (226, 92, 24)), box(7.7, 14.7, 3.5, 5.9, .35, 3., (236, 106, 26))))]
    def cyl(u, v, z, R_, c, band=0):
        A_ = [2 * math.pi * k / 14 for k in range(15)]
        for a_, b_ in zip(A_, A_[1:]):
            m = (a_ + b_) / 2
            if math.cos(m) * (C[0] - u) + math.sin(m) * (C[1] - v) > R_ * .9:
                sh = .72 + .34 * max(0, math.cos(m - 1.1)); lv = [0, z] if not band else [0, z * .72, z * .8, z * .88, z * .96, z]
                for j, (p_, q_) in enumerate(zip(lv, lv[1:])): g([(u + R_ * math.cos(a_), v + R_ * math.sin(a_), p_), (u + R_ * math.cos(b_), v + R_ * math.sin(b_), p_), (u + R_ * math.cos(b_), v + R_ * math.sin(b_), q_), (u + R_ * math.cos(a_), v + R_ * math.sin(a_), q_)], dim((186, 104, 92) if band and j % 2 else c, sh))
        if C[2] > z: g([(u + R_ * math.cos(a_), v + R_ * math.sin(a_), z) for a_ in A_[:-1]], dim(c, 1.08))
    def site(o):
        if o[0] == 'hall':
            _, u0, u1, v0, v1, z, c = o; c_ = HC[c]; box(u0, u1, v0, v1, 0, z, c_); vm = (v0 + v1) / 2
            for a_, b_, k in ((v0, vm, .82), (v1, vm, 1.)) if C[1] > vm else ((v1, vm, 1.), (v0, vm, .82)): g([(u0, a_, z), (u1, a_, z), (u1, b_, z + 3), (u0, b_, z + 3)], dim(HR[c], k))
            g([(u1, v0, z), (u1, v1, z), (u1, vm, z + 3)], dim(c_, .78)); f_ = v1 + .02 if C[1] > v1 else v0 - .02
            if v0 - .5 < C[1] < v1 + .5: return
            g([(u0 + 1, f_, z * .62), (u1 - 1, f_, z * .62), (u1 - 1, f_, z * .78), (u0 + 1, f_, z * .78)], (66, 76, 92))
            for a_ in range(int(u0) + 5, int(u1) - 8, 14): g([(a_, f_, 0), (a_ + 5, f_, 0), (a_ + 5, f_, 4.4), (a_, f_, 4.4)], (104, 112, 122))
        elif o[0] == 'box': _, u0, u1, v0, v1, z, c = o; box(u0, u1, v0, v1, 0, z, BC[c])
        elif o[0] == 'stack': cyl(o[1], o[2], o[3], o[4], (176, 172, 168), o[3] > 38)
        else: cyl(o[1], o[2], o[3], o[4], (212, 214, 212))
    mid = lambda o: (o[1] + o[2]) / 2 if o[0] in ('hall', 'box') else o[1]
    O += [((-3 if o[2 if o[0] in ('stack', 'silo') else 3] < -100 else -2) * 1e4 + mid(o), lambda o=o: site(o)) for o in BACK] + [((-4e4 if o[3] > 46 or o[0] == 'stack' else 7e4 if C[1] > 46 else -1e4) + mid(o), lambda o=o: site(o)) for o in LEFT] + [(6.5e4 + u, lambda u=u: box(u, u + 11.4, 17.3, 17.5, 0, 1.3, (150, 154, 152))) for u in range(-120, 200, 12) if u not in (0, 72, 168)] + [((7e4 if C[1] > 46 else -1e4) + mid(o), lambda o=o: site(o)) for o in sorted(YARD, key=lambda o: o[2] if o[0] == 'silo' else o[3])]
    def pole(u):
        g([(u - .14, 1.2, 0), (u + .14, 1.2, 0), (u + .14, 1.2, 9), (u - .14, 1.2, 9)], (150, 150, 148)); g([(u, .4, 8.4), (u, 2., 8.4), (u, 2., 8.6), (u, .4, 8.6)], (96, 92, 88))
        for y in (.5, 1.9):
            V = [vw((u - 26 * i / 8, y, 8.5 - 1.1 * math.sin(math.pi * i / 8))) for i in range(9)]; Q = [sc(v) for v in V if v[2] > 1]; len(Q) > 1 and D.line(Q, fill=(40, 42, 48), width=3)
    if 'cast' not in NO: O += [(u + 2e4, lambda u=u: pole(u)) for u in range(-104, int(travel(t, STOP['cmd'])) + 50, 26)] + parked(box, g, t)
    for u, fn in sorted(O, key=lambda x: x[0]): fn()
    return I
def cover(I, t):      # 화면을 덮는 연기
    o = E(t, CUT - .75, CUT + .1) * (1 - E(t, CUT - .1, CUT + .75))
    if o <= 0: return I
    w, h = I.size; s = np.random.RandomState(3); n = cv2.resize(cv2.GaussianBlur(s.rand(36, 64).astype(np.float32), (0, 0), 2.2), (int(w * 1.5), int(h * 1.5)), interpolation=cv2.INTER_CUBIC); n = (n - n.min()) / (n.max() - n.min()); x = int((t - CUT + 1.2) / 2.4 * w * .5); n = n[int(h * .2):int(h * .2) + h, max(0, min(x, w // 2)):][:, :w]; a = np.clip((o * 1.75 - n) / .55, 0, 1)[..., None]; c = np.array([44, 40, 44]) + 26 * (n[..., None] - .5); return Image.fromarray((np.array(I) * (1 - a) + c * a).clip(0, 255).astype(np.uint8))
def foot(I, t):
    w, h = I.size; D = ImageDraw.Draw(I, 'RGBA'); s = next(s for a, b, s in CAP if a <= t < b); f = FT(20 * SS); D.rounded_rectangle((20, h - 54 * SS, 50 + f.getlength(s), h - 14 * SS), 10, fill=(9, 14, 29, 225)); D.text((34, h - 34 * SS), s, font=f, fill='white', anchor='lm'); return I.resize((W, H), 1)
def frame(t):
    if t < CUT: I = chase(t); return I if 'cast' in NO else foot(cover(I, t), t)
    cx, cy, S = cam(t); S *= SS; w, h = W * SS, H * SS; I = Image.new('RGB', (w, h), (86, 104, 84)); D = ImageDraw.Draw(I, 'RGBA'); PX = 1 if 'cast' in NO else 1 - .349 * E(t, 9.7, 11.4); X0 = w * PX / 2      # 오른쪽 35%는 글 상자
    P = lambda u, v, z=0.: (X0 + (prj(u, v, z)[0] - cx) * S, h * .52 + (prj(u, v, z)[1] - cy) * S)
    g = lambda Q, c, o=None: D.polygon([P(*q) for q in Q], fill=c, outline=o); fl = lambda a, b, c, d, col, z=0: g([(a, c, z), (b, c, z), (b, d, z), (a, d, z)], col)
    fl(-60, 220, 2.6, 14.2, (70, 72, 78)); fl(-60, 220, 0, 2.6, (134, 136, 140)); fl(-60, 220, 14.2, 16.8, (134, 136, 140)); fl(-160, 260, -160, 0, (122, 122, 120)); fl(-160, 260, 16.8, 120, (122, 122, 120)); fl(-160, 260, -29, -21, (92, 94, 98))
    for a in range(-60, 200, 6): fl(a, a + 3, 8.0, 8.2, (240, 188, 40))
    dim = lambda c, k: tuple(int(x * k) for x in c)
    def box(u0, u1, v0, v1, z, c, a=255, z0=0): g([(u0, v0, z), (u1, v0, z), (u1, v1, z), (u0, v1, z)], (*dim(c, 1.1), a)); g([(u0, v1, z0), (u1, v1, z0), (u1, v1, z), (u0, v1, z)], (*c, a)); g([(u0, v0, z0), (u0, v1, z0), (u0, v1, z), (u0, v0, z)], (*dim(c, .72), a))
    def hall(u0, u1, d, z, c, rc): box(u0, u1, -d, 0, z, c); g([(u0, 0, z), (u1, 0, z), (u1, -d / 2, z + 2.6), (u0, -d / 2, z + 2.6)], rc); g([(u0, -d, z), (u1, -d, z), (u1, -d / 2, z + 2.6), (u0, -d / 2, z + 2.6)], dim(rc, .8)); g([(u0, 0, z), (u0, -d / 2, z + 2.6), (u0, -d, z)], dim(c, .72)); [g([(a, 0, z - 2.5), (a + 3.2, 0, z - 2.5), (a + 3.2, 0, z - 1), (a, 0, z - 1)], (54, 60, 72)) for a in range(int(u0) + 2, int(u1) - 4, 5)]
    for o in sorted((o for o in BACK if o[0] == 'hall' and o[3] > -100), key=lambda o: -o[1]):
        _, u0, u1, v0, v1, z, c = o; vm = (v0 + v1) / 2; box(u0, u1, v0, v1, z, HC[c]); g([(u0, v0, z), (u1, v0, z), (u1, vm, z + 3), (u0, vm, z + 3)], dim(HR[c], .82)); g([(u0, v1, z), (u1, v1, z), (u1, vm, z + 3), (u0, vm, z + 3)], HR[c]); g([(u0, v0, z), (u0, vm, z + 3), (u0, v1, z)], dim(HC[c], .72))
    for a, b, d, z, c, rc in ((172, 206, 17, 6.5, (150, 152, 156), (96, 108, 126)), (138, 168, 19, 8, (170, 158, 142), (120, 92, 80)), (106, 134, 16, 6, (140, 150, 162), (84, 104, 134)), (78, 102, 18, 7.5, (176, 170, 158), (92, 96, 104)), (50, 74, 17, 6.2, (152, 148, 140), (84, 104, 120)), (-46, -6, 18, 6.6, (150, 152, 158), (90, 104, 124))): hall(a, b, d, z, c, rc)
    # 불 난 공장: 지붕이 열리면 안이 보인다
    op = E(t, 11.4, 13.2) * (1 - E(t, 17.3, 19.2)); FU, D_, Z = 44, 20, 7.2
    fl(0, FU, -D_, 0, (92, 90, 88)); g([(0, -D_, 0), (FU, -D_, 0), (FU, -D_, Z), (0, -D_, Z)], (150, 142, 132)); g([(FU, -D_, 0), (FU, 0, 0), (FU, 0, Z), (FU, -D_, Z)], (128, 120, 112))
    fk = lambda i: .75 + .25 * math.sin(t * 11 + i * 2.1)
    for i, (a, v, s) in enumerate(() if 'fire' in NO else ((32, -12, 3.2), (36, -9, 3.6), (39, -14, 3.0), (30, -16, 2.6))): z = s * fk(i); g([(a - 1.6, v, 0), (a + 1.6, v, 0), (a + .4, v, z)], (255, 130, 30)); g([(a - .8, v, 0), (a + .8, v, 0), (a + .1, v, z * .6)], (255, 214, 90))
    for a, v in ((6, -14), (12, -14), (6, -8), (12, -8)): box(a, a + 3.4, v, v + 1.6, 1.5, (96, 116, 138))
    def man(u, v, col, mv=False, d=0., helm=None, arm=0, suit=(198, 160, 106)):
        x, y = P(u, v); m = S * .90; ph = math.sin(d / 1.36 * 2 * math.pi) * .26 if mv else .07; D.ellipse((x - .32 * m, y - .12 * m, x + .32 * m, y + .12 * m), fill=(0, 0, 0, 90)); lw = max(2, int(.17 * m)); hip = (x, y - .80 * m)
        for q in (ph, -ph): D.line([hip, (x + q * .5 * m + .01 * m, y - .40 * m), (x + q * m, y - (.06 if q * ph > 0 else 0) * m)], fill=dim(suit, .86), width=lw)
        D.rounded_rectangle((x - .23 * m, y - 1.42 * m, x + .23 * m, y - .72 * m), .1 * m, fill=suit); D.line([(x - .27 * m, y - 1.3 * m), (x - (.29 + ph * .3) * m, y - .8 * m)], fill=dim(suit, .8), width=lw)
        D.line([(x + .27 * m, y - 1.3 * m), (x + (.27 if not arm else .62 * arm) * m, y - (.8 if not arm else 1.42) * m)], fill=dim(suit, .8), width=lw); D.ellipse((x - .15 * m, y - 1.72 * m, x + .15 * m, y - 1.40 * m), fill=(224, 180, 148)); D.pieslice((x - .18 * m, y - 1.80 * m, x + .18 * m, y - 1.40 * m), 180, 360, fill=col)
    NV = (52, 66, 100); 'cast' in NO or man(22.8, -5.2, (250, 204, 30), suit=NV, arm=0 if int(t * 2.5) % 2 else 1); 'cast' in NO or man(24.4, -5.6, (250, 204, 30), suit=NV, arm=1 if int(t * 2.5) % 2 else 0)
    box(20.6, 27, -2.9, -2.0, .7, (112, 74, 46))
    for i, a in enumerate(() if 'fire' in NO else (21.4, 23.2, 24.9, 26.4)): z = .7 + .8 * fk(i + 4); g([(a - .5, -2.2, .5), (a + .5, -2.2, .5), (a + .1, -2.2, z + .3)], (255, 140, 30))
    al = int(255 * (1 - op)); wa = int(255 * (1 - op)); L = Image.new('RGBA', (w, h)); D0 = D; D = ImageDraw.Draw(L)
    def g(Q, c, o=None): D.polygon([P(*q) for q in Q], fill=(*c[:3], c[3] if len(c) > 3 else 255), outline=o)
    wl = lambda a, b, z0, z1, c: g([(a, 0, z0), (b, 0, z0), (b, 0, z1), (a, 0, z1)], (*c, wa)); C = (178, 168, 156); wl(0, 20.4, 0, Z, C); wl(27.2, FU, 0, Z, C); wl(20.4, 27.2, 4, Z, C); wl(20.4, 27.2, 3.5, 4, (120, 124, 130)); g([(0, -D_, 0), (0, 0, 0), (0, 0, Z), (0, -D_, Z)], (*dim(C, .72), wa))
    if op: C2 = (150, 140, 130, 255); g([(0, 0, 0), (20.4, 0, 0), (20.4, 0, .9), (0, 0, .9)], C2); g([(27.2, 0, 0), (FU, 0, 0), (FU, 0, .9), (27.2, 0, .9)], C2); g([(0, 0, .9), (20.4, 0, .9), (20.4, -.3, .9), (0, -.3, .9)], (236, 120, 40, 255)); g([(27.2, 0, .9), (FU, 0, .9), (FU, -.3, .9), (27.2, -.3, .9)], (236, 120, 40, 255))
    for i, a in enumerate((1.5, 6.2, 10.9, 15.6, 20.3, 25., 29.7, 34.4, 39.1)): wl(a, a + 3.4, 4.7, 6.2, (54, 60, 72) if i < 4 or 'fire' in NO else (255, 140, 30))
    if al:
        g([(0, -D_, Z), (FU, -D_, Z), (FU, -D_ / 2, Z + 2.8), (0, -D_ / 2, Z + 2.8)], (60, 80, 116, al)); g([(0, 0, Z), (FU, 0, Z), (FU, -D_ / 2, Z + 2.8), (0, -D_ / 2, Z + 2.8)], (76, 100, 144, al)); g([(0, 0, Z), (0, -D_ / 2, Z + 2.8), (0, -D_, Z)], (*dim(C, .72), al))
        for a in range(4, 44, 6): g([(a, -D_ / 2, Z + 2.8), (a + 1, -D_ / 2, Z + 2.8), (a + 1, -D_ / 2, Z + 3.7), (a, -D_ / 2, Z + 3.7)], (190, 194, 198, al))
    I.paste(L, (0, 0), L); D = ImageDraw.Draw(I, 'RGBA'); g = lambda Q, c, o=None: D.polygon([P(*q) for q in Q], fill=c, outline=o)
    for i in range(46 if 'smoke' not in NO else 0):      # 연기: chase 와 같은 기둥
        q = (t * .06 + i / 46) % 1; x, y = P(33 + 3 * math.sin(i * 2.4) + 34 * q * q, -9 + 2.5 * math.sin(i * 1.7), 7 + 62 * q); r = (2.8 + 15 * q ** .8) * S; o = int(205 * (1 - q) ** .55 * min(1, q * 14) * (1 - .97 * op)); D.ellipse((x - r, y - r * .85, x + r, y + r * .85), fill=(40, 36, 40, o))
        q = (t * .11 + i / 16) % 1; x, y = P(33 + 3 * math.sin(i * 2.4) + 20 * q * q, -9, 8 + 24 * q); r = (2.2 + 6.5 * q) * S; o = int(150 * (1 - q) ** .8 * min(1, q * 8) * (1 - .93 * op)); D.ellipse((x - r, y - r * .8, x + r, y + r * .8), fill=(44, 42, 46, o))
    if 'cast' in NO: return I.resize((W * SS, H * SS), 1)
    line = lambda Q, c, wd: D.line([P(*q) for q in Q], fill=c, width=max(2, int(wd * S)), joint='curve')
    line([(5.6, 6.1), (6.6, 7.3), (8.4, 7.3), (9.1, 6.1)], (228, 212, 184), .16); line([(10.8, 6.1), (12, 7.3), (15.4, 7.4), (18.2, 6.4), (19.7, 5.7)], (228, 212, 184), .12)
    if op < .5: line([(20.5 + (31.2 - 20.5) * k / 12, 5.1 - 5.1 * k / 12, 1.35 + 4.1 * k / 12 + .9 * math.sin(math.pi * k / 12)) for k in range(13)], (236, 244, 250, 220), .16)
    def car(n):
        l, w_, z, c = dict(cmd=(5.1, 1.9, 2., (204, 32, 32)), res=(7.9, 2.4, 3.1, (238, 112, 28)), bus=(7.4, 2.3, 2.8, (240, 124, 36)))[n]; u = travel(t, STOP[n], LAG[n]); LV = lane(u); fl(u - .2, u + l + .2, LV - .2, LV + .2 + w_, (0, 0, 0, 70)); box(u, u + l, LV, LV + w_, z, c, z0=.35); g([(u, LV + .15, z * .55), (u, LV - .15 + w_, z * .55), (u, LV - .15 + w_, z * .92), (u, LV + .15, z * .92)], (28, 32, 42)); g([(u + .5, LV + w_, z * .58), (u + l * (.9 if n != 'res' else .25), LV + w_, z * .58), (u + l * (.9 if n != 'res' else .25), LV + w_, z * .88), (u + .5, LV + w_, z * .88)], (28, 32, 42)); on = int(t * 5 + len(n)) % 2; box(u + .5, u + .9, LV + .3, LV - .3 + w_, z + .3, (255, 60, 60) if on else (150, 20, 20), z0=z)
        for q in (.18, .8): x, y = P(u + l * q, LV + w_, .45); r = .45 * S; D.ellipse((x - r * .9, y - r, x + r * .9, y + r), fill=(24, 24, 26)); D.ellipse((x - r * .45, y - r * .5, x + r * .45, y + r * .5), fill=(170, 170, 174))
    box(-1.4, 6.2, 3.5, 5.9, 3., (226, 92, 24), z0=.35); box(7.7, 14.7, 3.5, 5.9, 3., (236, 106, 26), z0=.35); g([(8.9, 5.9, .8), (11.4, 5.9, .8), (11.4, 5.9, 2.4), (8.9, 5.9, 2.4)], (190, 194, 198))
    O = []; K = (34, 34, 36); BL = (43, 127, 201); add = lambda u, v, fn: O.append((v * ca - u * sa, fn)); add(20.3, 5.3, lambda: man(20.3, 5.3, K, arm=1)); add(19.2, 5.8, lambda: man(19.2, 5.8, K)); add(10.2, 6.6, lambda: man(10.2, 6.6, K))
    def body(w, tt, arm=0):      # 걸음 뼈대로 그리는 두 지휘관
        u, v, h, ph, am, _ = w.at(tt); am = am if w.t0 < tt < w.T else 0; h += ((FIRE - h + math.pi) % (2 * math.pi) - math.pi) * E(tt, 32.2, 33.8) if w is BOSS else 0; J = GT.pose(ph, am); x, y = P(u, v); m = S * 1.04; r = int(1.5 * m); X, Y = int(x) - r, int(y) - int(2.0 * m); q = np.array(I.crop((X, Y, X + 2 * r, Y + int(2.4 * m))))[:, :, ::-1].copy(); cv2.ellipse(q, (r, int(2.0 * m)), (int(.33 * m), int(.17 * m)), 0, 0, 360, (46, 42, 40), -1, cv2.LINE_AA)
        if arm:
            sh = J['aL'][0]; e = arm; a = math.radians(10 + 70 * e); E_ = sh + .29 * np.array([math.sin(a), .25 * e, -math.cos(a)]); W_ = E_ + .27 * np.array([math.sin(a + .25), .2 * e, -math.cos(a + .25)]); J['aL'] = [sh, E_, W_]
        GT.COL.update(R=(118, 178, 216), L=(126, 188, 226), aR=(122, 182, 220), aL=(130, 192, 230), b=(120, 180, 220), h=(201, 127, 43)); GT.draw(q, J, x - X, y - Y, m, az_(h), 36); I.paste(Image.fromarray(q[:, :, ::-1]), (X, Y))
    pul = lambda a, b: E(t, a, a + .8) * (1 - E(t, b, b + .8)); wk = OFF1 if t < 31.4 else OFF2; u, v = wk.at(t)[:2]; add(u, v, lambda: body(wk, t, max(pul(12.5, 14), pul(17.6, 19.6), pul(26.6, 28.4), pul(OFF2.T + .4, 99))))
    if t > 18.2: u2, v2 = BOSS.at(t)[:2]; add(u2, v2, lambda: body(BOSS, t, max(pul(29.4, 30.4), pul(33.4, 35.4))))
    for n, s in (('bus', 40), ('res', 29), ('cmd', 20)): add(travel(t, STOP[n]) + 2, lane(travel(t, STOP[n], LAG[n])) + .6, lambda n=n: car(n))
    for _, fn in sorted(O, key=lambda x: x[0]): fn()
    if t > 34.5: 
        for q, s, ox in ((BOSS.at(t), '지휘대장', 1.9), (OFF2.at(t), '단위지휘관(선착대장)', -3.2)): x, y = P(q[0], q[1], .9 if ox > 0 else 1.); x += ox * S; f = FT(17 * SS); l = f.getlength(s) / 2 + 14; D.rounded_rectangle((x - l, y - 16 * SS, x + l, y + 12 * SS), 8, fill=(200, 80, 15)); D.text((x, y - 2 * SS), s, font=f, fill='white', anchor='mm')
    I = cover(I, t); D = ImageDraw.Draw(I, 'RGBA'); D.rectangle((w * PX, 0, w, h), fill=(9, 14, 29, 255)); D.text((w * (PX + .1745), h * .48), '글 상자 자리', font=FT(20 * SS), fill=(130, 144, 170), anchor='mm')
    return foot(I, t)
job = lambda i: None
def job(i): return frame(i / FPS).tobytes()
if __name__ == '__main__':
    from shapely.geometry import Point, box as bx; C_ = dict(펌프차=(7.7, 14.7, 3.5, 5.9), 물탱크차=(-1.4, 6.2, 3.5, 5.9), 지휘차=(23, 28.1, LV, LV + 1.9), 구조공작차=(31, 38.9, LV, LV + 2.4))
    for n, w in (('선착대장 → 만남', OFF1), ('지휘대장 → 만남', BOSS), ('선착대장 → 진압대', OFF2)):
        m, k = min((bx(a, c, b, d).distance(Point(*q)), k) for k, (a, b, c, d) in C_.items() for q in w.R[::10, :2]); print(n, '%.1f~%.1f초 · %.1f m · 차와 가장 가까울 때 %.2f m (%s)' % (w.t0, w.T, w.len, m, k)); assert m > .4
    if sys.argv[1] == 'plate':
        for a in sys.argv[3:]: frame(float(a)).save(f'{sys.argv[2]}_{a}.png')
        sys.exit()
    if sys.argv[1] == 'still':
        T = list(map(float, sys.argv[2:])); S_ = Image.new('RGB', (1500, 424 * -(-len(T) // 2)))
        for i, t in enumerate(T): S_.paste(frame(t).resize((746, 420)), (i % 2 * 752, i // 2 * 424))
        S_.save('/tmp/claude-0/s/181949613437/scratchpad/out/k.jpg', quality=92); sys.exit()
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart {sys.argv[1]}'.split(), stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as e:
        for b in e.map(job, range(int(END * FPS)), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait()
