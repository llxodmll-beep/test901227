"""15쪽 「오늘의 현장」 2판(2026-12-30 사용자 지시: 22쪽 불 · 연기 응용, 사람 움직임을 실제처럼, 선착대가 먼저 도착해 초기진압 중, 소방차도 실제처럼)
  v0 옅은 연기 → v1 창밖 불길 → v3 펌프차 · 물탱크차 도착, 선착대장 하차, 수관 전개, 방수 시작 → v4 진압이 이어지는 가운데 지휘차 · 구조공작차 · 구조버스 도착, 지휘대장이 내려 걸어와 돌아서서 지휘
  python op_scene2.py v3 [초 …]   초를 주면 그때만 시험 그림. 영상은 되풀이 6초(150장)"""
import os, sys, math, subprocess, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor
import op_fire as O, op_scene as A
S, F, W, H = O.S, np.float32, 1664, 936; VER = os.environ.get('VER', 'b'); OUT = os.environ.get('TO', S + '../med/'); FPS = 25; cv2.setNumThreads(1)
E, lin, ramp, put, lamp, SP, VP = A.E, A.lin, A.ramp, A.put, A.lamp, A.SP, A.VP; TAU = 2 * math.pi; LOOPT = 6.
# ── 사람: 단계 그림을 시간에 맞춰 놓는다 ──
MV = {}
for n in ('cmdwalk', 'cmdturn', 'offwalk', 'offtalk', 'attwalk', 'attack', 'oper', 'operwalk'):
    q = np.load(S + f'mv_{n}.npz'); MV[n] = (q['f'].astype(F), q['foot'].astype(F))
HZ_ = 322
def hend(n, i, x, y, h=None, flip=False):      # 그 자세에서 수관이 땅에 닿는 끝
    r, ft = MV[n]; a = r[int(i) % len(r)][..., 3]; s = (h or tall(y)) / 430; fy = int(ft[1]); q = a[fy - 100:fy + 6]; ys, xs = np.nonzero(q > 140); k = xs > xs.max() - 7; return x + (xs[k].mean() - ft[0] - 3) * s * (-1 if flip else 1), y + (ys[k].mean() - 100 - 3) * s
tall = lambda y: .545 * (y - HZ_)      # 그 자리에 선 사람 키(눈높이선 기준 원근)
def man(f, n, i, x, y, h=None, a=1., lean=0., breath=0., clip=None, flip=False):
    r, ft = MV[n]; r = r[int(i) % len(r)]
    if flip: r = r[:, ::-1]; ft = F([r.shape[1] - 1 - ft[0], ft[1]])
    h = h or tall(y); s = h / 430; hh, ww = r.shape[:2]; x0, y0 = x - ft[0] * s, y - ft[1] * s; M = F([[s, -lean * s, x0 + lean * ft[1] * s], [0, s * (1 + breath), y0 - breath * s * ft[1]]])
    X0, Y0, X1, Y1 = int(max(0, x0 - 12)), int(max(0, y0 - 12)), int(min(W, x0 + ww * s + 12)), int(min(H, y0 + hh * s + 14))
    if X1 <= X0 or Y1 <= Y0: return
    M[:, 2] -= F([X0, Y0]); q = cv2.GaussianBlur(r, (0, 0), .36 / s) if s < .8 else r; q = cv2.warpAffine(q, M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR if s < 1 else cv2.INTER_CUBIC).clip(0, 255) * a
    # 그림자: 발밑에 납작하게
    yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(F); wd = h * (.20 if n != 'attack' else .42); cx = x if n != 'attack' else x + h * .32; sh = np.exp(-(((xx - cx - h * .04) / wd) ** 2 + ((yy - y + h * .012) / (h * .030)) ** 2)) * .55 * a
    g = f[Y0:Y1, X0:X1]
    if clip is not None: q = q * clip[Y0:Y1, X0:X1, None]; sh = sh * clip[Y0:Y1, X0:X1]
    g *= (1 - sh)[..., None]; g *= 1 - q[..., 3:] / 255; g += q[..., :3]
# ── 차량: 바퀴는 돌고, 차체는 바퀴 위에서 숙고 흔들린다 ──
WHEEL = dict(pump=[(295, 805, 19, 45), (446, 723, 15, 33)], cmdcar=[(851, 600, 7, 15), (884, 577, 5.5, 13)], rescue=[(903, 449, 6, 14), (929, 433, 5, 11)])
GROUND = dict(pump=835, cmdcar=615, rescue=470); HEAD = dict(pump=[(33, 760, 1.), (222, 757, 1.)], cmdcar=[(757, 566, .42), (830, 566, .42)], rescue=[(818, 428, .3), (884, 427, .3), (948, 397, .22)])
def spin(rgba, at, name, ang, blur):
    if abs(ang) < 1e-3 and blur < .01: return rgba
    o = rgba.copy()
    for cx, cy, rx, ry in WHEEL[name]:
        cx, cy = cx - at[0], cy - at[1]; rx, ry = rx * .80, ry * .80; x0, y0, x1, y1 = int(cx - rx - 2), int(cy - ry - 2), int(cx + rx + 3), int(cy + ry + 3); x0, y0 = max(0, x0), max(0, y0); yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); u, v = (xx - cx) / rx, (yy - cy) / ry; m = np.clip((1 - np.hypot(u, v)) * 6, 0, 1)[..., None]; acc = 0; k = max(1, int(1 + blur * 10))
        for j in range(k): b = ang + blur * (j / k - .5) * 2.2; c, s = math.cos(b), math.sin(b); acc = acc + cv2.remap(rgba, cx + (u * c - v * s) * rx, cy + (u * s + v * c) * ry, cv2.INTER_LINEAR)
        p = o[y0:y1, x0:x1]; p[:] = p * (1 - m) + acc / k * m
    return o
def car(f, name, d, t, stop, jolt, dx=0., a=1., D0=9., Rw=.5):
    """d = 멈출 자리까지 남은 거리(m), stop = 멈춘 지 몇 초(달리는 동안 음수), jolt = 제동으로 앞이 숙은 정도"""
    s = D0 / (D0 + d); r, sh, at = SP[name]; hh, ww = sh.shape; blur = min(.9, max(0, d) * .06) if stop < 0 else 0; q = spin(r, at, name, -d / Rw, blur)
    pitch = jolt if stop < 0 else -jolt * math.exp(-stop * 3.2) * math.cos(stop * 9.5) * -1; heave = (.9 * math.sin(d * 2.3) + .5 * math.sin(d * 5.1)) * min(1, d / 4) * .7
    idle = .22 * math.sin(t * TAU * 11) if stop > .6 else 0      # 시동 켠 채 서 있는 떨림
    yy, xx = np.mgrid[0:hh, 0:ww].astype(F); gy = GROUND[name] - at[1]; up = np.clip((gy - yy) / (gy * .42), 0, 1); up = up * up * (3 - 2 * up); k = ww / 520
    dy = up * (heave * k + idle * k + pitch * 7.5 * k * ((ww * .5 - xx) / ww + .15)); dxp = up * (-pitch * 3.2 * k + heave * .5 * k); q = cv2.remap(q, xx - dxp, yy - dy, cv2.INTER_LINEAR)
    old = SP[name]; SP[name] = (q, sh, at); put(f, name, s, dx=dx * s, a=a); SP[name] = old
    for x, y, z in HEAD[name]:      # 전조등: 눈부심 + 앞바닥에 떨어지는 빛
        px, py = VP + (F([x, y]) - VP) * s; px += dx * s; R = max(3, 34 * z * s); wide = R * 4.2; x0, y0, x1, y1 = int(max(0, px - wide * 1.6)), int(max(0, py - wide)), min(W, int(px + wide * 1.6) + 1), min(H, int(py + wide * 1.7) + 1)
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(F); g = np.exp(-(((xx - px) ** 2 + (yy - py) ** 2) / (R * R * .55))) * .55 + np.exp(-(((xx - px + R * .5) / (R * 2.3)) ** 2 + ((yy - py - R * 2.5) / (R * .85)) ** 2)) * .20; b = f[y0:y1, x0:x1]; f[y0:y1, x0:x1] = 255 - (255 - b) * (1 - (g * a)[..., None] * F([190, 225, 255]) / 255)
    return s
def drive(t, a, T, far):      # a 에서 출발해 T 초 뒤 멈춤: 달려오다 일정하게 줄이고, 끝에 살짝 풀며 선다 → (남은 거리, 멈춘 뒤 시간, 숙임)
    u = lin(t, a, a + T); br = .42
    if u < br: d = far * (1 - u * (1 / (br + (1 - br) / 2.3))) ; j = 0
    else: v = 1 / (br + (1 - br) / 2.3); d1 = far * (1 - br * v); w = (1 - u) / (1 - br); d = d1 * w ** 2.3; j = E((u - br) / .18) * (1 if u < .94 else (1 - u) / .06 * .5 + .5)
    return d, t - a - T, j
# ── 수관과 물 ──
def tube(f, P, w0, w1, prog=1., clip=None, seed=0):
    P = F(P); n = 90; u = np.linspace(0, 1, n); k = len(P) - 1; i = np.minimum((u * k).astype(int), k - 1); v = (u * k - i)[:, None]; pad = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); a, b, c, d = pad[i], pad[i + 1], pad[i + 2], pad[i + 3]
    q = .5 * (2 * b + (c - a) * v + (2 * a - 5 * b + 4 * c - d) * v ** 2 + (3 * b - a - 3 * c + d) * v ** 3); m = max(2, int(n * prog)); K = 3; L = np.zeros((570 * K, 620 * K, 4), np.uint8); of = F([380, 330]); wd = (w0 + (w1 - w0) * u) * K; q = (q - of) * K; of = F([0, 0]); SHF = np.zeros(L.shape[:2], np.uint8)
    for j in range(m - 1):
        p0, p1 = tuple(int(z * 8) for z in q[j] - of), tuple(int(z * 8) for z in q[j + 1] - of); s0, s1 = (p0[0] + 48, p0[1] + int(wd[j] * 5)), (p1[0] + 48, p1[1] + int(wd[j] * 5)); cv2.line(SHF, s0, s1, 150, max(1, int(round(wd[j] * 1.1))), cv2.LINE_AA, 3)
    for sc, col, of2 in ((1., (88, 100, 116), 0), (.74, (144, 160, 182), -.10), (.34, (190, 204, 220), -.22)):
        for j in range(m - 1): p0 = q[j] - of + F([0, of2 * wd[j]]); p1 = q[j + 1] - of + F([0, of2 * wd[j]]); cv2.line(L, tuple(int(z * 8) for z in p0), tuple(int(z * 8) for z in p1), (*col, 255), max(1, int(round(wd[j] * sc))), cv2.LINE_AA, 3)
    L = cv2.resize(L, (620, 570), interpolation=cv2.INTER_AREA); SHF = cv2.resize(SHF, (620, 570), interpolation=cv2.INTER_AREA); g = f[330:900, 380:1000]; c_ = 1 if clip is None else clip[330:900, 380:1000, None]; g *= 1 - cv2.GaussianBlur(SHF, (0, 0), 1.6).astype(F)[..., None] / 255 * .6 * c_; al = L[..., 3:].astype(F) / 255 * c_; g[:] = g * (1 - al) + L[..., :3].astype(F) * al
RS = np.random.RandomState(3); JT = RS.rand(520, 5).astype(F)
def jet(f, t, noz, tgt, on, h):      # 물줄기: 물방울 무리가 빠르게 흐르고, 끝에서 흩어지며 흰 김이 인다
    if on <= 0: return
    n, T = F(noz), F(tgt); mid = (n + T) / 2 + F([4, -26]); L = np.zeros((420, 420), F); of = F([400, 160]); B = lambda u: (1 - u) ** 2 * n + 2 * u * (1 - u) * mid + u * u * T
    reach = min(1, on * 1.6); big = np.zeros((420 * 2, 420 * 2), np.uint8)
    for a, b, c, d, e in JT:
        u = (a + t * (3 if b < .5 else 4)) % 1.
        if u > reach: continue
        sp = (1.0 + 8.5 * u ** 1.7) * h / 110; p = B(u) + F([(c - .5) * sp * 2, (d - .5) * sp * 2]); u2 = max(0, u - .05 - .03 * e); p2 = B(u2) + F([(c - .5), (d - .5)]) * ((1.0 + 8.5 * u2 ** 1.7) * h / 110 * 2); cv2.line(big, tuple(int(z * 16) for z in p - of), tuple(int(z * 16) for z in p2 - of), int(90 + 165 * e * (1 - .45 * u)), 1, cv2.LINE_AA, 3)
    m = cv2.resize(big, (420, 420), interpolation=cv2.INTER_AREA).astype(F) / 255; soft = cv2.GaussianBlur(m, (0, 0), 1.6) * 1.5; m = np.clip(m * .62 + soft * .55, 0, .88)[..., None]; g = f[160:580, 400:820]; g[:] = g * (1 - m) + F([250, 244, 236]) * m
    w = min(1, max(0, (on - .5) * 2))
    if w <= 0: return
    for ph, sc, dx, dy, ang, al in ((20, .20, 0, 2, 8, .62), (95, .27, 18, -16, 24, .45), (58, .18, -17, -4, -14, .5)):      # 흰 김: 계산된 연기 결을 희게
        q = O.sim('p', (int(round(t / LOOPT * 150)) + ph) % 150)['p']; hh, ww = q.shape[:2]; sc = sc * h / 118 * w; c, s_ = math.cos(math.radians(ang)) * sc, math.sin(math.radians(ang)) * sc; bx, by = T[0] + dx, T[1] + dy; M = F([[c, -s_, bx - c * ww / 2 + s_ * 212], [s_, c, by - s_ * ww / 2 - c * 212]]); r = cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), 5), M, (W, 330), flags=cv2.INTER_LINEAR); a = r[..., 3:] / 255; lum = np.clip(r[..., :3].mean(-1, keepdims=True) / np.maximum(r[..., 3:], 1) * 255 / 78, .55, 1.25); f[:330] = f[:330] * (1 - a * al) + F([214, 206, 202]) * lum.clip(0, 1.12) * a * al
    return
    s = 0
    for k in range(9): p = (t * 2 + k / 9) % 1.; x, y, r = T[0] + 26 * math.sin(k * 2.4) + 34 * p, T[1] + 6 - 74 * p + 5 * math.cos(k), (9 + 27 * p) * h / 110; s = s + np.exp(-(((xx - x) / r) ** 2 + ((yy - y) / (r * .82)) ** 2)) * (1 - p) ** 1.1 * min(1, p * 6)
    s = np.clip(s * (.62 + .22 * A.O.n1[160:330, 400:820].mean()), 0, .80)[..., None] * w; g[:] = g * (1 - s) + F([226, 220, 216]) * s
# ── 장면 ──
yy_, xx_ = np.mgrid[0:H, 0:W].astype(F); PUMPM = np.zeros((H, W), F); _r, _s, _at = SP['pump']; _x, _y = _at.astype(int); PUMPM[_y:_y + _r.shape[0], _x:_x + _r.shape[1]] = _r[..., 3] / 255; BEHIND = 1 - PUMPM
OFF, TEAM, BOSS = (560, 806), (604, 548), (700, 846)
OPQ = [0, 0, 1, 1, 2, 2, 1, 1, 0, 0, 0, 3, 4, 4, 4, 3, 3, 5, 5, 5, 6, 0, 7, 7]; OTQ = [15, 14, 14, 15, 14, 13, 12, 0, 1, 2, 3, 4, 4, 5, 4, 4, 6, 7, 8, 9, 10, 10, 10, 9, 8, 11, 12, 13, 14, 15]; ATQ = [0, 0, 0, 7, 7, 7, 5, 5, 5, 7, 7, 0, 0, 2, 2, 2, 0, 0]
seq = lambda Q, t: Q[int(t / LOOPT * len(Q)) % len(Q)]
CDUR = 9.
def first(f, t, held):
    """held = 이미 방수 중(4번째 토막). t 는 이 토막의 시간"""
    q = 99. if held else t
    d, st, j = (0., 9., 0.) if held else drive(q, 0, 3.3, 46.); team_in = lin(q, 4.5, 7.7); wet = 1. if held else lin(q, 8.2, 9.0)
    # 멀리 있는 것부터: 진압대 → 수관 → 선착대장(펌프차 뒤) → 펌프차
    if q > 4.5:
        if team_in < 1:      # 펌프차 뒤에서 수관을 메고 나와 창 아래로
            pt = lambda u: (lambda z: (425 + (TEAM[0] + 20 - 425) * u, HZ_ + 1 / z))(1 / (668 - HZ_) + (1 / (TEAM[1] - HZ_) - 1 / (668 - HZ_)) * u)
            ph = (q - 4.5) / .86 * 16; (x, y), (x2, y2) = pt(team_in), pt(team_in - .20); e1, e2 = hend('attwalk', ph + 7, x2, y2, flip=True), hend('attwalk', ph, x, y, flip=True)
            tube(f, [(430, 742), (470, 735), ((470 + e1[0]) / 2 + 30 * team_in, (735 + e1[1]) / 2 + 20), e1], 9, 5.6, 1., BEHIND); tube(f, [e1, ((e1[0] + e2[0]) / 2, max(e1[1], e2[1]) + 4), e2], 5.4, 5.2, 1., BEHIND)
            man(f, 'attwalk', ph, x, y, clip=BEHIND, flip=True); man(f, 'attwalk', ph + 7, x2, y2, clip=BEHIND, flip=True)
        else:
            wob = 2.2 * math.sin(t * TAU * 1.5) * wet; i = seq(ATQ, t) if wet else 0; h = tall(TEAM[1]) * 1.06; e = hend('attack', i, *TEAM, h); st_ = E(lin(q, 7.7, 9.0)); mix = lambda a_, b_: (a_[0] + (b_[0] - a_[0]) * st_, a_[1] + (b_[1] - a_[1]) * st_); fat = 7.6 + 1.9 * st_; tube(f, [(470, 742), mix((505, 706), (520, 716 + wob)), mix((560, 652), (640, 690)), mix((625, 600), (712, 632 - wob)), mix((e[0] - 6, e[1] + 14), (e[0] + 14, e[1] + 24)), e], fat, 5.4, 1., BEHIND); rec = .010 * math.sin(t * TAU * 5) * wet
            man(f, 'attack', i, *TEAM, h=h, lean=rec)
            r, ft = MV['attack']; a_ = r[i][..., 3]; ys, xs = np.nonzero(a_[:, :200] > 128); k = xs.argmin(); s = h / 430; noz = (TEAM[0] + (xs[k] - ft[0]) * s, TEAM[1] + (ys[k] - ft[1]) * s); swp = 15 * math.sin(t * TAU / LOOPT * 2); jet(f, (t / LOOPT * 6) % 1. * 1., noz, (531 + swp, 252), wet, h)
    w = lin(q, 3.7, 5.7)
    if 0 < w < 1: x = 440 + (OFF[0] - 440) * w; man(f, 'offwalk', (q - 3.7) / 1.0 * 16, x, OFF[1] - 26 * (1 - w), clip=None if x > 545 else BEHIND)
    sc = car(f, 'pump', d, t, st, j, dx=150 * (1 - E(lin(q, 1.0, 3.0))) * 1.)
    lamp(f, [(108 + 0, 520), (213, 520)], sc, t)
    ow = lin(q, 4.7, 6.7)
    if 0 < ow < 1: man(f, 'operwalk', (q - 4.7) / .98 * 16, -70 + 506 * ow, 852 - 26 * ow, h=262 - 16 * ow)
    if ow >= 1: man(f, 'oper', seq(OPQ, t) if q > 7.2 else 0, 436, 826, h=246, breath=.004 * math.sin(t * TAU / 3))
    if q > 6.7: put(f, 'hose', wipe=672 + 280 * ramp(q, 6.7, 7.7))
    k, st2, j2 = drive(q, 1.5, 3.2, 1.) if not held else (0, 9, 0)
    if q > 1.5: put(f, 'tank', dx=-300 * k + (0 if st2 < 0 else 0), dy=88 * k + (2.2 * math.exp(-st2 * 3) * math.cos(st2 * 9) if st2 > 0 else j2 * 2.2))
    if w >= 1: man(f, 'offtalk', seq(OTQ, t) if q > 6.2 else 15, *OFF, breath=.004 * math.sin(t * TAU / 3))
def second(f, t):
    d, st, j = drive(t, .55, 3.5, 17.); s = car(f, 'rescue', d, t, st, j, a=lin(t, .55, .8), D0=17); lamp(f, [(836, 358), (873, 358), (938, 320), (958, 320)], s, t, 13, .75, .2)
    # 지휘대장은 차 왼쪽(조수석)에서 내린다: 차보다 먼저 그려 차체에 가린다
    if 4.0 < t < 4.9: boss(f, t)
    d, st, j = drive(t, 0, 3.4, 27.); s = car(f, 'cmdcar', d, t, st, j, a=lin(t, 0, .2), D0=11); lamp(f, [(784, 481), (824, 481)], s, t, 15, .85, .35)
WALK0, WALK1 = 4.0, 7.6
def boss(f, t):
    if t < WALK0: return
    u = lin(t, WALK0, WALK1)
    if u < 1:      # 거리로 셈한 걸음: 화면에서는 가까워질수록 빨라 보인다
        z0, z1 = 1 / (604 - HZ_), 1 / (BOSS[1] - HZ_); y = HZ_ + 1 / (z0 + (z1 - z0) * u); v = (y - 604) / (BOSS[1] - 604); x = 768 + (BOSS[0] - 768) * min(1, v * .55 + .45 * lin(u, 0, .35)); man(f, 'cmdwalk', (t - WALK0) / .90 * 16, x, y); return
    k = (t - WALK1) / 1.75 * 15
    if k < 15: man(f, 'cmdturn', k, *BOSS); return
    q = (t - CDUR) % LOOPT if t >= CDUR + .5 else 0.; i = 15      # 가리킴 → 팔을 내리고 무전 → 다시 가리킴
    if 1.8 < q < 2.4: i = 15 - (q - 1.8) / .6 * 6
    elif 2.4 <= q < 4.4: i = 9 if q < 4.0 else 9
    elif 4.4 <= q < 5.0: i = 9 + (q - 4.4) / .6 * 6
    man(f, 'cmdturn', i, *BOSS, breath=.004 * math.sin(t * TAU / 3))
DUR = dict(v0=6, v1=10, v3=16, v4=16); LOOP = dict(v0=0, v1=4, v3=10, v4=10); CDUR = 10.
def frame(k, t):
    p = (t / LOOPT) % 1
    if k == 'v0': f = O.fire2(A.BASE0.copy(), p, .42, 0, 250)
    elif k == 'v1': f = O.fire2(A.BASE0.copy(), p, .42 + .58 * ramp(t, 0, 1.4), max(.02, ramp(t, .1, 3.2)), 250 + 560 * lin(t, .1, 3.7) ** 1.25)
    else:
        f = O.fire2(O.WORK.copy(), p, wet=1. if k == 'v4' else ramp(t, 8.9, 10.))
        if k == 'v4': second(f, t)
        first(f, t, k == 'v4')
        if k == 'v4' and t >= 4.9: boss(f, t)
    f = cv2.resize(f.clip(0, 255), (1920, 1080), interpolation=cv2.INTER_CUBIC); f = f + .35 * (f - cv2.GaussianBlur(f, (0, 0), 1.3)); return f.clip(0, 255).astype(np.uint8)
def job(a): return frame(*a).tobytes()
if __name__ == '__main__':
    k, ts = sys.argv[1], [float(v) for v in sys.argv[2:]]
    if ts:
        os.makedirs(S + 'st', exist_ok=True)
        for t in ts: cv2.imwrite(S + f'st/{k}-{t:05.2f}.jpg', frame(k, t), [1, 93])
        sys.exit()
    o = f'{OUT}command-v-now-{k}-{VER}'; cv2.imwrite(o + '.webp', frame(k, 0), [cv2.IMWRITE_WEBP_QUALITY, 86]); tmp = S + f'enc-{k}-{os.getpid()}.mp4'
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {FPS} -i - -c:v libx264 -preset slow -crf 21 -maxrate 3000k -bufsize 9000k -g 250 -keyint_min 25 -force_key_frames {LOOP[k]} -x264-params aq-mode=3:aq-strength=1.1:scenecut=0:mbtree=0:deblock=-1,-1 -pix_fmt yuv420p -movflags +faststart {tmp}'.split(), stdin=subprocess.PIPE)
    with ProcessPoolExecutor(int(os.environ.get('N', 4))) as e:
        for b in e.map(job, [(k, i / FPS) for i in range(DUR[k] * FPS)], chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait(); os.replace(tmp, o + '.mp4'); print(o, os.path.getsize(o + '.mp4') // 1024, 'KB')
