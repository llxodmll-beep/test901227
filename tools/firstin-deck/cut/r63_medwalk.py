"""43쪽 클릭 3 들것 장면의 구급대원 걸음 새 판(2026-12-28 사용자 지적 「다리모양 움직임이 너무 어색해」). r51_litter.py 의 그림 · 때를 쓰고, 구급대원의 다리(와 마중 나올 때는 온몸)만 입체 모형의 걸음으로 바꾼다.
  왜 어색했나: 다리 그림이 세 자세뿐이라 두 다리가 엇갈리지 않았고, 오른쪽 위로 가면서 몸은 오른쪽 아래를 봤다(게걸음).
  이제: 디딘 발은 몸이 나아간 만큼 정확히 뒤로 가고(미끄러짐 없음), 몸은 가는 쪽을 보며, 들것 앞에서 발을 옮겨 돌아선 뒤 잡는다.
  1) SRC=<원본> python3 r63_medwalk.py jobs <폴더>  → j0~2.json(렌더 일감)   2) 모형 렌더(걷는 뼈대 모형 — 4쪽 인물 도구와 함께 쓰여 저장소에는 없음)   3) RD=<폴더> SRC=<원본> [TO=<폴더>] python3 r63_medwalk.py [초 …] → firstin-s-litter-b.webp"""
import os, sys, json, math
_D = os.path.dirname(os.path.abspath(__file__)); _a = sys.argv; sys.argv = ['x']; _s = open(_D + '/r51_litter.py', encoding='utf-8').read(); exec(compile(_s[:_s.index("if __name__ == '__main__':")], 'r51', 'exec')); sys.argv = _a
MS = 40; SE = math.sin(math.radians(28)); PM = 80.; GOAL = (584 - FOOT[0], 742 - FOOT[1]); T_CF = 3.98; RD = os.environ.get('RD', _a[2] if len(_a) > 2 and _a[1] == 'jobs' else '')
def curve(P_, n=240):      # 부드러운 길(Catmull-Rom) → 화면 좌표
    P_ = np.float64(P_); P_ = np.vstack([2 * P_[0] - P_[1], P_, 2 * P_[-1] - P_[-2]]); o = []
    for i in range(1, len(P_) - 2):
        a, b, c, d = P_[i - 1:i + 3]
        for u in np.linspace(0, 1, n, endpoint=False): o.append(.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3))
    return np.array(o + [P_[-2]])
def track(P_, t0, t1, L, psi1, way_):      # 때마다: 화면 자리 · 걸음 위상 · 세기 · 방향 · 잡기
    q = curve(P_); g = np.diff(q, axis=0) / [1, -SE]; ds = np.hypot(*g.T); s = np.r_[0, np.cumsum(ds)]; hd = np.degrees(np.unwrap(np.arctan2(g[:, 0], g[:, 1]))); hd = np.convolve(np.pad(hd, 60, mode='edge'), np.ones(121) / 121, 'valid'); hd = np.r_[hd, hd[-1]]; T = t1 - t0
    def f(t):
        u = np.clip((t - t0) / T, 0, 1); k = .80; d = u / (k + (1 - k) / 2) if u < k else (k + (1 - k) * (1 - ((1 - u) / (1 - k)) ** 2) / 2) / (k + (1 - k) / 2); d *= s[-1]      # 끝에서만 늦춘다
        x, y = [float(np.interp(d, s, q[:, i])) for i in (0, 1)]; h = float(np.interp(d, s, hd)); tr = E((t - (t1 - .16)) / .62); amp = float(np.interp(t, [t1 - .22, t1 + .05, t1 + .40, t1 + .50], [1, .55, .42, 0])); ph = d / PM / L + max(0, min(t, t1 + .5) - (t1 - .1)) * 1.5; dl = psi1 - h
        while dl * way_ < 0: dl += 360 * way_
        return x, y, ph, amp, h + dl * tr, E((t - t1 - .12) / .40)
    return f
PSI = math.degrees(math.atan2(GOAL[0] - HP[0], -(GOAL[1] - HP[1]) / SE)); LA, LB, LC = 1.05, 1.20, .95
FA = track([(626, 786), (668, 768), (706, 726), (AF[0] + 6, AF[1] + 54)], .45, 3.45, LA, PSI, -1); FB = track([(660, 806), (742, 778), (806, 712), (AR[0] + 15, AR[1] + 54)], .0, 3.45, LB, PSI, -1)
def carry(t):
    w = float(np.clip((t - T_GO) / (T_END - T_GO), 0, 1)); r = .14; w = (w * w / (2 * r) if w < r else w - r / 2 if w < 1 - r else 1 - r - (1 - w) ** 2 / (2 * r)) / (1 - r); G = math.hypot(GOAL[0] - HP[0], (GOAL[1] - HP[1]) / SE) / PM; amp = float(np.interp(t, [T_GO - .02, T_GO + .32, T_END - .36, T_END + .02], [0, 1, 1, 0])); return w, G * w / LC + .1, amp
name = lambda k, t: '%s_%05d.png' % (k, round(t * 1000)); TS = [i * MS / 1000 for i in range(int((T_END + .5) * 1000 / MS) + 1)]
def jobs():
    J = []
    for t in TS:
        if t <= T_CF + .24:
            for k, f, L in (('a', FA, LA), ('b', FB, LB)): x, y, ph, am, ps, gr = f(t); J.append([RD + '/' + name(k, t), ph, am, gr, ps, 0, L])
        if t >= T_PIV - .01: w, ph, am = carry(t); J += [[RD + '/' + name('f', t), ph, am, 0, PSI, 1, LC], [RD + '/' + name('r', t), ph + .5, am, 0, PSI, 1, LC]]
    [json.dump(J[k::3], open(RD + '/j%d.json' % k, 'w')) for k in range(3)]; print(len(J), '장 · 방향', round(PSI))
def man(k, t, x, y, z=1.):      # 렌더 조각을 발 자리에
    a = np.array(Image.open(RD + '/' + name(k, t))).astype(np.float32); a[..., :3] *= a[..., 3:] / 255 * np.float32([1.0, .95, 1.0]) * (.97 if k in 'ab' else .86)
    if k in 'fr': a *= np.clip((np.arange(400) - (320 - .90 * 160 * math.cos(math.radians(28)))) / 5, 0, 1)[:, None, None]
    return cv2.warpAffine(a, np.float32([[z, 0, (x - BX) * SS - 200 * z], [0, z, (y - BY) * SS - 320 * z]]), (W, H), flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
def scene(t):
    o = np.zeros((H, W, 4), np.float32)
    if t < .02: return o
    if t < T_REL + .2:      # 구조대원 + 들것(r51 그대로)
        u = float(np.clip((t - TA) / (TB - TA), 0, 1)); u = u if u < .85 else .85 + .15 * math.sin((u - .85) / .15 * math.pi / 2); x = lerp(X0, X1, u); y = rl(x); d = X0 - x; ph = d / STEP; j = int(ph) % 8; z = lerp(.93, 1, E((884 - x) / 140)); px, py = x - FOOT[0] * z, y - FOOT[1] * z; stop = u >= .999
        bob = 0 if stop else 1.0 * math.sin(math.pi * d / 55 * 2); f = draw(RC[2], px, py, z); q = morph(draw(RC[j], px, py + bob, z), draw(RC[(j + 1) % 8], px, py + bob, z), ph - int(ph)) if not stop else f
        if TB - .3 < t < TB + .001: q = morph(q, draw(RC[2], px, py, z), E((t - TB + .3) / .3))
        g = shadow(np.zeros_like(o), [(x + 4, y - 4, 30), (px + REAR[0], py + REAR[1] - 2, 26)]); g = over(g, q) * OPEN
    rel = E((t - T_REL) / .2); mv = E((t - T_REL - .1) / .8); s1, s2 = (lerp(HP[0] - 16, HP[0] + 2, mv), lerp(HP[1] + 44, HP[1] + 6, mv)), (lerp(HP[0] + 66, HP[0] + 76, mv), lerp(HP[1] + 22, HP[1] + 2, mv)); st = lambda q, fl: draw(ST, q[0], q[1] - (1.6 * abs(math.sin(math.pi * 2 * mv)) if 0 < mv < 1 else 0), .985 * dep(q[1]), flip=fl)
    if t >= T_REL: o = shadow(o, [(*s1, 22), (*s2, 22)]); o = over(o, over(st(s2, True), st(s1, False)))
    else: o = over(o, g)
    piv = E((t - T_PIV) / .22)      # 잡은 자세 → 드는 자세(접히지 않고 겹쳐 바뀐다)
    if t >= T_PIV:
        w, ph, am = carry(t); cx, cy = lerp(HP[0], GOAL[0], w), lerp(HP[1], GOAL[1], w); z = 1 + .04 * w; b = am * (1.0 + .9 * math.cos(4 * math.pi * (ph - .03))); fx, fy, rx, ry = cx + HF[0] * K2 * z, cy + HF[1] * K2 * z + 62 * z, cx + HR[0] * K2 * z, cy + HR[1] * K2 * z + 62 * z
        sh = shadow(np.zeros_like(o), [(fx, fy - 2, 27), (rx, ry - 2, 25)]); R_ = over(man('r', t, rx, ry, z), draw(R6, cx, cy + b, z)); F_ = over(man('f', t, fx, fy, z), draw(F6, cx, cy + b, z)); lit = draw(L6, cx, cy + b, z)
    if t < T_REL: pass
    elif t < T_PIV: o = over(o, draw(L6, HP[0], HP[1], 1.))
    if T_REL <= t < T_REL + .2: o = over(o, g * (1 - rel))
    if t < T_PIV + .22:
        cf = E((t - T_CF) / .22); fA, fB = float(np.clip((t - .45) / .35, 0, 1)), float(np.clip(t / .35, 0, 1)); L_ = []
        for k, f, sp, z, fd in (('b', FB, lambda: draw(R2, *AR, 1.), 1., fB), ('a', FA, lambda: draw(F2, *AF, 1.02), 1.02, fA)):
            q = np.zeros_like(o); 
            if t <= T_CF + .23: x, y, *_r = f(t); q = man(k, t, x, y, z * dep(y)) * (1 - cf) * fd; o = shadow(o, [(x, y - 1, 19)]) if fd > .6 else o
            if cf > 0: q = q + sp() * cf
            L_.append(q * (1 - piv))
        if t >= T_PIV: o = over(o, sh * piv); o = over(over(over(over(over(o, L_[0]), R_ * piv), lit), L_[1]), F_ * piv)
        else: o = over(over(o, L_[0]), L_[1])
    else: o = over(over(over(over(o, sh), R_), lit), F_)
    return o * (1 - HOLE)
if __name__ == '__main__':
    if _a[1:2] == ['jobs']: jobs(); sys.exit()
    if len(_a) > 1:
        for t in _a[1:]: t = TS[int(np.argmin(np.abs(np.array(TS) - float(t))))]; un(scene(t)).save(os.environ['TO'] + '/l_%05.2f.png' % t)
        sys.exit()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as e: fr = [un(x) for x in e.map(scene, TS, chunksize=6)]
    nm = os.environ.get('OUT', RM + 'firstin-s-litter-b.webp'); fr[0].save(nm, save_all=True, append_images=fr[1:], duration=[int(LEAD * 1000)] + [MS] * (len(fr) - 1), loop=1, quality=80, method=3, alpha_quality=86); print(fr[0].size, len(fr), os.path.getsize(nm) // 1024, 'KB')
