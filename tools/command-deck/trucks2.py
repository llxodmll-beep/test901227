"""소방차 2판(2026-12-29 사용자 요청 「소방차들도 적용」 — 기준: 「입체 미니어처 그림체」 7 · 8장, 「아이콘 50종」 1~4번, 「소방 레퍼런스」 5 · 8 · 17장 실물 사진).
trucks.py · people2.py 다음에 불러 쓰면 공통 부품(운전실 · 바퀴 · 셔터 · 경광등 · 바둑 띠)이 바뀌어 특수차까지 함께 좋아진다. 앞 = -X, 단위 m, 치수는 가정."""
XO = []      # 따로 빚은 겉껍데기 · 둥근 물건(fin_ 이 함께 묶는다)
def _sk3(*a, **k):
    o = _skin(*a, **k); n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v[:, :2] *= -1; o.data.vertices.foreach_set('co', v.ravel()); o.data.update(); return o
def _poly(X, Z, P):
    """2차원 다각형까지의 부호 거리"""
    P = np.array(P, np.float32); d = np.full(X.shape, 1e9, np.float32); s = np.ones(X.shape, np.float32); n = len(P)
    for i in range(n):
        a, b = P[i], P[i - 1]; ex, ez = b - a; wx, wz = X - a[0], Z - a[1]; t = np.clip((wx * ex + wz * ez) / (ex * ex + ez * ez), 0, 1); d = np.minimum(d, (wx - ex * t) ** 2 + (wz - ez * t) ** 2); c1, c2, c3 = Z >= a[1], Z < b[1], ex * wz > ez * wx; s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
    return s * np.sqrt(d)
_rr = lambda u, v, cu, cv, hu, hv, r: (lambda a, b: np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2) + np.minimum(np.maximum(a, b), 0) - r)(np.abs(u - cu) - hu + r, np.abs(v - cv) - hv + r)
def rect(q, x, y, z, sx, sy, sz, m, r=None): q.box(x, y, z, sx, sy, sz, m, r)
def lathe(q, x, y, z, P, m, n=48, s=1):
    """바퀴 축(y)을 도는 회전체. P = [(반지름, 바깥쪽 거리)]"""
    k = len(P); q.raw([(x + r * math.cos(2 * math.pi * j / n), y + s * d, z + r * math.sin(2 * math.pi * j / n)) for r, d in P for j in range(n)], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)], m)
def wheelT(q, x, s, dual=False, r=.53, W=None):
    CW = W or globals()['CW']
    if WH is not None: WH.append((x, s, dual, r, CW)); return
    y = s * CW / 2; k = r / .53; w = .30 * k; L = lambda P, m, n=48: lathe(q, x, y, r, [(a * k, b * k) for a, b in P], m, n, s)
    tyre = [(.33, -.300), (.40, -.318), (.47, -.312), (.515, -.290), (.530, -.262), (.530, -.060), (.515, -.030), (.47, -.008), (.42, .004), (.375, .002), (.335, -.012), (.325, -.03)]; L(tyre, 'rub', 56); L([(.445, -.001), (.450, .006), (.462, .006), (.467, -.002)], 'rub', 56)
    for i in range(44): t = 2 * math.pi * i / 44; [q.box(x + (r + .000) * math.cos(t + o), y + s * d * k, r + (r + .000) * math.sin(t + o), .012 * k, .075 * k, .030 * k, 'rub', (0, -math.degrees(t + o), 0)) for d, o in ((-.085, 0), (-.235, 0), (-.160, .07))]
    if dual: L([(.330, -.012), (.318, .004), (.300, .002), (.285, -.05), (.265, -.135), (.225, -.150), (.150, -.150)], 'whl'); hub = -.150; hr = .20
    else: L([(.330, -.012), (.318, .006), (.300, .004), (.285, -.035), (.262, -.045), (.215, -.018), (.150, -.010)], 'whl'); hub = -.010; hr = .185
    q.tube((x, y + s * (hub - .02) * k, r), (x, y + s * (hub + .004) * k, r), .152 * k, 'whl', 32); q.tube((x, y + s * hub * k, r), (x, y + s * (hub + .070) * k, r), .078 * k, 'chr', 26, .066 * k); q.tube((x, y + s * (hub + .07) * k, r), (x, y + s * (hub + .082) * k, r), .050 * k, 'blk', 22)
    for i in range(10):
        t = 2 * math.pi * i / 10; p = lambda R_, d: (x + R_ * k * math.cos(t), y + s * (hub + d) * k, r + R_ * k * math.sin(t)); q.tube(p(.122, 0), p(.122, .034), .0165 * k, 'chr', 6)
        u = lambda R_, d: (x + R_ * k * math.cos(t + .314), y + s * (hub + d) * k, r + R_ * k * math.sin(t + .314)); q.tube(u(hr + .030, -.022), u(hr + .030, (-.004 if not dual else .006)), .029 * k, 'blk', 14)
def arch(q, x, s, m='fend', w=.3):
    """둥근 흙받이: 바깥 테두리를 말아 올린다"""
    y = s * (CW / 2 + .012); n = 22; sec = ((-w, .655), (0, .655), (.022, .668), (.026, .690), (.010, .712), (-.03, .716), (-w, .716)); vs = [(x + R_ * math.cos(t), y + s * d, .53 + R_ * math.sin(t)) for t in [math.pi * (-.02 + 1.04 * i / n) for i in range(n + 1)] for d, R_ in sec]; k = len(sec); q.raw(vs, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n) for j in range(k)] + [tuple(range(k)), tuple(n * k + j for j in range(k))], m)
def chk(q, x0, x1, y, z, h=.13, rows=2, s=1):
    """바둑 띠(반사지): 면에 붙은 얇은 판"""
    n = max(2, round((x1 - x0) / (h * 1.7))); sg = 1 if y > 0 else -1; w = (x1 - x0) / n
    for i in range(n):
        for j in range(rows): a, b, c, d = x0 + i * w, x0 + (i + 1) * w, z + j * h, z + (j + 1) * h; q.raw([(a, y + sg * .004, c), (b, y + sg * .004, c), (b, y + sg * .004, d), (a, y + sg * .004, d)], [(0, 1, 2, 3) if sg < 0 else (3, 2, 1, 0)], 'yelP' if (i + j) % 2 else 'redP')
def shutter(q, x0, x1, y, s, z0, z1, slat=.058):
    """은색 롤 셔터: 볼록한 살 · 알루미늄 틀 · 아래 손잡이 봉"""
    n = max(3, round((z1 - z0) / slat)); h = (z1 - z0) / n; row = [(z0 + (i + u) * h, d) for i in range(n) for u, d in ((0, 0), (.10, .008), (.45, .0125), (.80, .008), (.94, 0))] + [(z1, 0)]; vs = [(x, y + s * (d + .004), z) for z, d in row for x in (x0, x1)]; q.raw(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) if s < 0 else (2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i) for i in range(len(row) - 1)], 'shu')
    f = .034; [q.box(x, y + s * .008, (z0 + z1) / 2, f, .040, z1 - z0 + 2 * f, 'alu') for x in (x0 - f / 2, x1 + f / 2)]; q.box((x0 + x1) / 2, y + s * .010, z1 + f * .9, x1 - x0 + 2 * f, .050, f * 1.8, 'alu'); q.box((x0 + x1) / 2, y + s * .008, z0 - f / 2, x1 - x0 + 2 * f, .040, f, 'alu')
    q.box((x0 + x1) / 2, y + s * .020, z0 + .045, x1 - x0 - .02, .022, .060, 'alu'); q.tube((x0 + .10, y + s * .050, z0 + .050), (x1 - .10, y + s * .050, z0 + .050), .013, 'chr', 10); [q.box(x, y + s * .036, z0 + .050, .03, .030, .040, 'blk') for x in (x0 + .10, x1 - .10)]
def pumppanel(q, x0, x1, y, s, z0, z1):
    """펌프 조작반: 압력계 · 밸브 손잡이 · 방수구"""
    w, h = x1 - x0, z1 - z0; cx = (x0 + x1) / 2; P = lambda u, v: (x0 + u * w, z0 + v * h); q.box(cx, y + s * .004, (z0 + z1) / 2, w, .02, h, 'alu'); [q.box(x, y + s * .012, (z0 + z1) / 2, .03, .05, h + .06, 'alu') for x in (x0, x1)]; q.box(cx, y + s * .012, z1, w, .05, .03, 'alu')
    for u in (.27, .73): x, z = P(u, .86); q.tube((x, y, z), (x, y + s * .055, z), .095, 'chr', 30); q.tube((x, y + s * .055, z), (x, y + s * .058, z), .080, 'whiteP', 28); q.box(x + .02, y + s * .060, z + .02, .075, .004, .010, 'redP', (0, -40, 0)); [q.box(x + .064 * math.sin(a), y + s * .0595, z + .064 * math.cos(a), .006, .003, .016, 'blk', (0, math.degrees(a), 0)) for a in np.linspace(-2.2, 2.2, 9)]
    for i in range(4): x, z = P(.16 + .227 * i, .665); q.tube((x, y, z), (x, y + s * .085, z), .012, 'chr', 8); q.ball(x, y + s * .095, z, .024, ('redP', 'yelP', 'redP', 'blk')[i], n=14, k=8)
    x, z = P(.5, .52); q.box(x, y + s * .018, z, w * .7, .012, h * .09, 'blk'); [q.tube((x + (i - 2) * w * .13, y + s * .02, z), (x + (i - 2) * w * .13, y + s * .032, z), .014, ('ledG', 'ledR', 'amb', 'ledG', 'whiteP')[i], 12) for i in range(5)]
    for u, v, r in ((.27, .335, .075), (.73, .335, .075), (.5, .125, .115)): x, z = P(u, v); q.tube((x, y, z), (x, y + s * .11, z), r * .78, 'chr', 26); q.tube((x, y + s * .085, z), (x, y + s * .17, z), r, 'chr', 26); q.tube((x, y + s * .17, z), (x, y + s * .195, z), r * .92, 'redP' if r < .1 else 'blk', 26); [q.box(x + r * 1.05 * math.cos(t), y + s * .13, z + r * 1.05 * math.sin(t), .035, .04, .035, 'chr', (0, -math.degrees(t), 0)) for t in (0, 2.09, 4.19)]
def coup(q, p, d, r=.075, m='fend'):
    """수관 연결 쇠: 판에서 나온 관 → 고리(돌기 셋) → 수관 끝 물림쇠. p 에서 d 쪽으로 .26"""
    p, d = Vector(p), Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); at = lambda k: p + d * k
    q.tube(at(-.02), at(.012), r * 1.7, 'alu', 30); q.tube(at(0), at(.09), r * .82, m, 28); q.tube(at(.08), at(.135), r * 1.12, 'chr', 30); [q.tube(at(.108) + (u * math.cos(t) + v * math.sin(t)) * r, at(.108) + (u * math.cos(t) + v * math.sin(t)) * r * 1.42, .017, 'chr', 10) for t in (.3, 2.4, 4.5)]; q.tube(at(.135), at(.20), r * 1.0, 'blk', 28); q.tube(at(.20), at(.26), r * .90, 'chr', 28)
BAY = (-.90, .44, .66, 2.06, .42)      # 펌프차 조작반 칸(차 좌표): 앞 · 뒤 · 아래 · 위 · 깊이
def pumpbay(q, u0, u1, y, s, z0, z1, D):
    """셔터를 올린 조작반 칸(사용자 실물 사진 2026-12-30): 말려 올라간 셔터 · 안쪽 스테인리스 판 · 압력계 둘 · 방수구와 손잡이 · 굽은 관 + 빨간 분기관 · 말아 둔 수관 · 내린 발판"""
    w = u1 - u0; cx = (u0 + u1) / 2; yb = y - s * D; X = lambda u: u0 + u * w; o = lambda d: yb + s * d
    q.box(cx, yb + s * .006, (z0 + z1) / 2, w, .012, z1 - z0, 'fend'); [q.box(x, y - s * D / 2, (z0 + z1) / 2, .014, D, z1 - z0, 'fend') for x in (u0 + .007, u1 - .007)]; q.box(cx, y - s * D / 2, z0 + .012, w, D, .024, 'tread'); q.box(cx, y - s * D / 2, z1 - .007, w, D, .014, 'fend')
    q.tube((u0 + .03, y - s * .16, z1 - .10), (u1 - .03, y - s * .16, z1 - .10), .085, 'shu', 28); q.box(cx, y - s * .03, z1 - .035, w - .04, .03, .075, 'alu'); [q.box(X(u), y + s * .012, z1 - .05, .05, .035, .06, 'blk') for u in (.08, .36, .64, .92)]; [q.box(X(u), y + s * .032, z1 - .05, .035, .006, .02, 'redP') for u in (.08, .36, .64, .92)]
    [q.box(x, y + s * .010, (z0 + z1) / 2, .040, .045, z1 - z0 + .04, 'alu') for x in (u0 - .01, u1 + .01)]; q.box(cx, y + s * .010, z1 + .02, w + .06, .05, .045, 'alu')
    a, b = X(.17), X(.985); zp0, zp1 = z0 + .20, z1 - .24; q.box((a + b) / 2, o(.030), (zp0 + zp1) / 2, b - a, .036, zp1 - zp0, 'alu'); [q.tube((x, o(.046), z), (x, o(.053), z), .008, 'chr', 8) for x in np.linspace(a + .03, b - .03, 7) for z in (zp0 + .03, zp1 - .03)]
    # 왼쪽 어두운 칸: 표시창 · 글쇠판
    q.box(X(.085), o(.05), zp1 - .20, .15, .06, .10, 'galvd'); q.box(X(.085), o(.083), zp1 - .195, .11, .006, .045, 'blk'); [q.box(X(.085) + e, o(.088), zp1 - .195, .014, .004, .028, 'ledR') for e in (-.030, -.006, .018, .042)]; q.box(X(.085), o(.05), zp1 - .52, .15, .05, .20, 'galvd'); [q.box(X(.085) + (i - 1.5) * .032, o(.078), zp1 - .45 - j * .035, .020, .006, .020, ('whiteP', 'blk')[(i + j) % 2]) for i in range(4) for j in range(4)]
    for u in (.46, .62):      # 압력계
        x, z = X(u), zp1 - .13; q.tube((x, o(.03), z), (x, o(.085), z), .082, 'chr', 32); q.tube((x, o(.085), z), (x, o(.089), z), .069, 'whiteP', 30); q.box(x + .014, o(.092), z + .012, .062, .004, .008, 'redP', (0, -40, 0)); [q.box(x + .054 * math.sin(k), o(.091), z + .054 * math.cos(k), .005, .003, .014, 'blk', (0, math.degrees(k), 0)) for k in np.linspace(-2.2, 2.2, 9)]
    q.box(X(.83), o(.052), zp1 - .11, .17, .008, .075, 'blk'); [q.box(X(.83) + (i - 2) * .030, o(.058), zp1 - .095 - j * .032, .019, .006, .018, ('redP', 'ledG', 'amb', 'whiteP', 'redP')[(i + j) % 5]) for i in range(5) for j in range(2)]; q.box(X(.83), o(.052), zp0 + .37, .24, .008, .10, 'blk'); [q.box(X(.83), o(.058), zp0 + .40 - i * .02, .20, .003, .005, 'amb') for i in range(4)]; q.box(X(.27), o(.052), zp1 - .13, .10, .008, .06, 'blk'); q.tube((X(.27), o(.03), zp1 - .26), (X(.27), o(.09), zp1 - .26), .030, 'blk', 18); q.box(X(.27), o(.10), zp1 - .26, .016, .02, .075, 'chr', (0, 30, 0))
    for u, v, c in ((.47, .60, 0), (.83, .60, 1), (.27, .17, 1), (.83, .13, 1)):      # 방수구: 가로 홈 손잡이 + 구멍
        x, z = X(u), zp0 + v * (zp1 - zp0); q.box(x, o(.052), z + .135, .20, .010, .032, 'blk'); q.tube((x + .02, o(.05), z + .135), (x + .13, o(.13), z + .135), .010, 'chr', 10); q.ball(x + .135, o(.135), z + .135, .024, 'blk', n=16, k=10); q.box(x, o(.052), z + .178, .13, .006, .022, 'amb')
        q.tube((x, o(.03), z), (x, o(.05), z), .080, 'galvd', 28); q.tube((x, o(.05), z), (x, o(.15), z), .056, 'fend', 28)
        if c: q.tube((x, o(.15), z), (x, o(.175), z), .064, 'blk', 28); [q.box(x + e * .05, o(.182), z, .03, .016, .022, 'chr') for e in (-1, 1)]
    q.tube((X(.60), o(.03), zp0 + .30), (X(.60), o(.12), zp0 + .30), .075, 'blk', 30); q.tube((X(.60), o(.12), zp0 + .30), (X(.60), o(.135), zp0 + .30), .060, 'chr', 30); q.box(X(.60), o(.142), zp0 + .30, .085, .014, .020, 'blk')
    x, z = X(.47), zp0 + .60 * (zp1 - zp0)      # 쓰는 방수구: 굽은 관 → 연결 고리 → 빨간 분기관 → 수관 둘
    q.pipe([(x, o(.13), z), (x, o(.20), z), (x, o(.265), z - .035), (x, o(.29), z - .10), (x, o(.30), z - .16)], .050, 'fend', 24); q.tube((x, o(.297), z - .150), (x, o(.302), z - .185), .062, 'chr', 28); q.tube((x, o(.302), z - .185), (x, o(.306), z - .225), .064, 'blk', 28); q.tube((x, o(.306), z - .220), (x, o(.312), z - .290), .058, 'redP', 28)
    for e in (-1, 1): q.tube((x + e * .012, o(.311), z - .265), (x + e * .072, o(.325), z - .345), .040, 'redP', 24); q.tube((x + e * .072, o(.325), z - .345), (x + e * .086, o(.332), z - .400), .047, 'blk', 24); q.tube((x + e * .086, o(.332), z - .400), (x + e * .090, o(.336), z - .425), .050, 'chr', 24); q.tube((x + e * .03, o(.355), z - .285), (x + e * .100, o(.375), z - .315), .010, 'chr', 10); q.ball(x + e * .105, o(.376), z - .317, .017, 'blk', n=12, k=8)
    # 바닥에 말아 둔 수관
    for xx, rr in ((X(.10), .135), (X(.80), .12)): [q.tube((xx + k * .0, o(.17 + .0 * k), z0 + .024 + rr), (xx, o(.25), z0 + .024 + rr), rr - k * .026, ('hoseT', 'galvd')[k % 2], 30) for k in range(1)]; [q.tube((xx, o(.25), z0 + .024 + rr), (xx, o(.2505 + .001 * k), z0 + .024 + rr), rr - k * .022, ('hoseT', 'galvd')[k % 2], 30) for k in range(1, 5)]
    # 내린 발판
    zs = .50; q.box(cx, y + s * .27, zs, w * .78, .50, .045, 'tread'); [q.box(cx, y + s * dy, zs + .025, w * .66, .085, .006, 'nonslip') for dy in (.20, .38)]; q.box(cx, y + s * .522, zs, w * .78, .010, .060, 'alu'); [(q.box(X(u), y + s * .015, zs + .06, .10, .05, .10, 'redP'), q.tube((X(u) - .05, y + s * .035, zs + .03), (X(u) + .05, y + s * .035, zs + .03), .014, 'chr', 10)) for u in (.24, .76)]
def pumpout(wx, wy, wz):
    """분기관 두 끝의 현장 좌표(차를 rot 0 으로 놓았을 때, 문은 -y 쪽)"""
    u0, u1, z0, z1, D = BAY; y = -(CW - .04) / 2 + D; x = u0 + .47 * (u1 - u0); zp0, zp1 = z0 + .20, z1 - .24; z = zp0 + .60 * (zp1 - zp0); return [(wx + x + e * .090, wy + y - .336, wz + z - .420) for e in (-1, 1)]
def lightbar(q, x, z, w=1.70, d=.30, m='lbar2'):
    """경광등: 검은 받침 · 붉은 투명 덮개 · 속 반사경과 등"""
    q.box(x, 0, z + .025, d * .9, w * .98, .05, 'blk'); [q.box(x, sy * w * .36, z - .02, d * .5, .08, .06, 'blk') for sy in (-1, 1)]
    for a, b, mm in ((-.5, -.13, m), (.13, .5, m), (-.12, .12, 'lbw')):
        y0, y1 = a * w, b * w; n = 9; ov = [(.5 * d * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)), .155 * abs(math.sin(t)) ** .55) for t in [math.pi * i / (2 * n) for i in range(2 * n + 1)]]; ys = [(y0, .86), (y0 + .03, .97), (y0 + .07, 1), (y1 - .07, 1), (y1 - .03, .97), (y1, .86)] if abs(a) == .5 or b == .5 else [(y0, 1), (y1, 1)]; k = len(ov); q.raw([(x + px * f, yy, z + .05 + pz * f) for yy, f in ys for px, pz in ov], [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(len(ys) - 1) for j in range(k - 1)] + [tuple(range(k))[::-1], tuple((len(ys) - 1) * k + j for j in range(k))], mm)
        if mm == m: [(q.box(x, yy, z + .10, d * .5, .008, .08, 'chr'), q.tube((x - d * .30, yy + .05, z + .11), (x - d * .32, yy + .05, z + .11), .026, 'ledR', 10)) for yy in np.linspace(y0 + .08, y1 - .12, 4)]
def eagleT(q, x, y, z, w, tilt=0):
    on, hh_, W_, H_ = _emblem(); sc = w / W_; id_, vs, fs = {}, [], []
    def vid(i, j):
        if (i, j) not in id_: id_[i, j] = len(vs); zz = (H_ / 2 - j) * sc; vs.append((x - .010 - 1.1 * sc / .0005 * float(hh_[min(j, H_ - 1), min(i, W_ - 1)]) + zz * tilt, y + (W_ / 2 - i) * sc, z + zz))
        return id_[i, j]
    for j in range(H_ - 1):
        for i in range(W_ - 1):
            if on[j, i]: fs.append((vid(i, j), vid(i, j + 1), vid(i + 1, j + 1), vid(i + 1, j)))
    q.raw(vs, fs, 'gold')
def wrapbar(q, x0, W, sec, m, x1=.55, R_=.26):
    """운전실 앞을 감싸는 띠(범퍼 · 차양). sec = [(앞으로 나온 정도, z)]"""
    P = [(x0 + x1, W / 2, 0, 1)] + [(x0 + R_ - R_ * math.sin(t), W / 2 - R_ + R_ * math.cos(t), -math.sin(t), math.cos(t)) for t in [math.pi / 2 * i / 8 for i in range(9)]]; P = P + [(x0 - .015, 0, -1, 0)] + [(a, -b, c, -d) for a, b, c, d in P[::-1]]; k = len(sec); q.raw([(a + c * o, b + d * o, z) for a, b, c, d in P for o, z in sec], [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(len(P) - 1) for j in range(k)] + [tuple(range(k)), tuple((len(P) - 1) * k + j for j in range(k))[::-1]], m)
def cabT(q, sh, x0, Lc=2.35, col='orB', band='chk', crew=True, top=2.92):
    """운전실: 모서리가 둥근 한 덩어리로 빚고 유리 · 고무 · 문 틈 · 바둑 띠는 자리로 나눈다"""
    W = CW - .02; x1 = x0 + Lc; ax = x0 + 1.32; zb, zt = 1.60, top - .34; fx = lambda z: x0 + np.interp(z, [.55, 1.0, 1.50, top - .20, top], [.03, .0, .015, .36, .60]); d = .0165; lo = (x0 - .08, -W / 2 - .08, .50); G, d = _gr(lo, (x1 + .06, W / 2 + .08, top + .08), d); X, Y, Z = G; aY = np.abs(Y)
    prof = [(x0 + .03, .56), (x0, 1.0), (x0 + .015, 1.50), (x0 + .36, top - .20), (x0 + .62, top - .03), (x0 + 1.0, top), (x1, top), (x1, .70), (x0 + .40, .56)]; g2 = _poly(X[:, 0, :], Z[:, 0, :], prof)[:, None, :]; wz = W / 2 - .055 * np.maximum(0, Z - 1.55) / 1.3; R_ = .27; px = fx(Z).astype(np.float32); u, v = px + R_ - X, aY - (wz - R_); plan = np.where((u > 0) & (v > 0), np.sqrt(u * u + v * v) - R_, np.maximum(u, v) - R_); k = .085; f = np.maximum(g2, plan); h = np.maximum(k - np.abs(g2 - plan), 0) / k; f = f + h * h * k * .25; f = np.maximum(f, X - x1)
    def zones(p):
        X, Y, Z = p; aY = np.abs(Y); front = (X - fx(Z)) < .30; side = aY > W / 2 - .16; ws = np.where(front, _rr(Y, Z, 0, (zb + .06 + top - .27) / 2, 1.085 - .035 * (Z - 1.6), (top - .27 - zb - .06) / 2, .10), 9); bx = x0 + 1.33; aw = [(x0 + .30, zb + .06), (x0 + .335, zb + .06), (x0 + .60, zt), (bx, zt), (bx, zb + .02), (x0 + .32, zb + .02)]; g = np.where(side & ~(X < x0 + .27), _poly(X, Z, [(x0 + .37, zb + .05), (x0 + .63, zt), (bx, zt), (bx, zb + .05)]) , 9)
        if crew and Lc > 2: x_, xe = x0 + 1.47, min(x0 + 1.47 + .82, x1 - .12); g = np.minimum(g, np.where(side, _rr(X, Z, (x_ + xe) / 2, (zb + .05 + zt) / 2, (xe - x_) / 2, (zt - zb - .05) / 2, .07), 9))
        gl = np.minimum(ws, g - .012); dr = np.where(side, np.abs(_rr(X, Z, x0 + .845, 1.80, .555, .905 if top > 2.8 else .72, .10)), 9)
        if crew and Lc > 2: dr = np.minimum(dr, np.where(side, np.abs(_rr(X, Z, (x0 + 1.44 + x1 - .06) / 2, 1.80, (x1 - x0 - 1.50) / 2, .95 if top > 2.8 else .72, .09)), 9))
        gp = np.minimum(dr, np.where(front & (aY < 1.0), np.abs(Z - 1.265 - 0), 9)); gr = np.where(front, _rr(Y, Z, 0, 1.075, .66, .135, .05), 9); hl_ = np.where((X - x0) < .34, _rr(aY + .55 * np.maximum(X - fx(Z), 0), Z, .965, 1.00, .235, .125, .05), 9); return gl, gp, gr, hl_
    gl, gp, gr, hl_ = zones(G); f = f + .012 * sst(.004, -.008, gl) - .006 * sst(.040, .030, gl) * (gl > 0) + .010 * np.exp(-(gp / .010) ** 2) + .035 * sst(.004, -.012, gr) + .030 * sst(.004, -.012, hl_); ra = np.sqrt((X - ax) ** 2 + (Z - .53) ** 2); f = np.maximum(f, np.where(aY > .55, .655 - ra, -9)); f = np.maximum(f, .56 - Z)
    cu = lambda p: ((p[0] - x0) - (W / 2 - np.abs(p[1]))) / .205; attr = dict(gl=lambda p: np.minimum(zones(p)[0], 2), dk=lambda p: np.minimum(np.minimum(zones(p)[2], zones(p)[3]), 2), gp=lambda p: np.minimum(zones(p)[1], 2), bz=lambda p: np.where((band == 'chk') & (np.abs(p[1]) > W / 2 - .20) & (np.abs(p[0] - x0 - .845) < .575), 2, np.abs(p[2] - 1.41) - .115), cu=cu, cv=lambda p: (p[2] - 1.41) / .115)
    XO.append(_sk3(f, lo, d, {'orB': 'cabO', 'rdB': 'cabR'}[col] + ({'chk': 'C', None: 'N'}.get(band, 'W')), 'cab', attr)); rm = MB()
    # 앞얼굴: 그릴 살 · 전조등 · 새매 · 범퍼 · 번호판
    [rm.box(x0 + .012, 0, .985 + .060 * i, .030, 1.24, .024, 'fend') for i in range(4)]; q.box(x0 - .010, 0, 1.225 - .30 + .0, .016, 1.30, .014, 'chr')
    for s in (-1, 1):
        for y_, r_ in ((.845, .078), (1.035, .070)): xx = x0 + (.030 if y_ < .9 else .055); q.tube((xx + .02, s * y_, 1.0), (xx - .022, s * y_, 1.0), r_, 'chr', 28); q.ball(xx - .022, s * y_, 1.0, r_ * .90, 'hlam', (.34, 1, 1), 24, 10)
        q.tube((x0 + .16, s * 1.165, .97), (x0 + .16, s * 1.215, .97), .05, 'amb', 18) if 0 else q.box(x0 + .135, s * (W / 2 - .045), .985, .10, .06, .15, 'amb'); q.box(x0 - .055, s * .80, .665, .03, .24, .095, 'blk'); q.tube((x0 - .05, s * .80, .665), (x0 - .085, s * .80, .665), .040, 'hlam', 20); q.box(x0 - .072, s * .56, .665, .02, .12, .06, 'ledB')
    wrapbar(rm, x0, W, ((-.02, .56), (.045, .57), (.060, .62), (.060, .74), (.045, .79), (-.02, .81)), col, .60); wrapbar(rm, x0, W, ((-.05, .40), (.030, .42), (.040, .47), (.035, .545), (-.05, .555)), 'fend', .60); eagleT(q, x0 - .006, 0, 1.43, .40)
    q.box(x0 - .078, 0, .665, .012, .52, .125, 'whiteP'); q.box(x0 - .086, 0, .665, .004, .44, .012, 'galvd'); q.box(x0 + .75, 0, .52, 1.1, W - .55, .22, 'blk'); [q.pipe([(x0 - .03, s * .34, .50), (x0 - .10, s * .34, .50), (x0 - .10, s * .42, .50), (x0 - .03, s * .42, .50)], .014, 'blk', 8) for s in (-1, 1)]
    # 앞유리 위 검은 이마판(작은 차폭등) · 와이퍼
    zf = top - .165; a_, c_ = float(fx(zf - .09)), float(fx(zf + .09)); w2 = W / 2 - .13; rm.raw([(a_ - .045, -w2, zf - .10), (a_ - .045, w2, zf - .10), (c_ - .040, w2 - .03, zf + .085), (c_ - .040, -w2 + .03, zf + .085), (a_ + .10, -w2, zf - .10), (a_ + .10, w2, zf - .10), (c_ + .12, w2 - .03, zf + .085), (c_ + .12, -w2 + .03, zf + .085)], [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (0, 4, 5, 1)[::-1], (3, 2, 6, 7)[::-1], (0, 3, 7, 4)[::-1], (1, 5, 6, 2)[::-1]], 'fend'); [q.box((a_ + c_) / 2 - .046, s * (w2 - .16), zf, .02, .13, .055, 'hlam', (0, 30, 0)) for s in (-1, 1)]
    for y in (-.62, .16): p = Vector((float(fx(1.66)) - .030, y, 1.665)); e = Vector((float(fx(1.98)) - .028, y + .44, 1.98)); q.tube(p, e, .010, 'blk', 8); m_ = p.lerp(e, .62); dv = Vector((float(fx(2.12) - fx(1.72)), .10, .40)); q.tube(e - dv * .5, e + dv * .42, .012, 'rub', 6)
    for s in (-1, 1):
        y = s * W / 2; H_ = ((x0 + 1.20, 1.55),) + (((x1 - .24, 1.55),) if crew and Lc > 2 else ()); [(q.box(x, y + s * .004, z, .20, .012, .07, 'blk'), rm.box(x, y + s * .028, z + .012, .17, .028, .030, 'blk')) for x, z in H_]
        # 거울: 위아래 팔 + 큰 거울 + 넓게 보는 작은 거울
        xm, ym = x0 - .13, y + s * .20; q.pipe([(x0 + .30, y - s * .05, 2.42), (x0 + .02, y + s * .13, 2.46), (xm, ym, 2.44), (xm, ym, 1.92), (x0 + .05, y + s * .12, 1.80), (x0 + .24, y - s * .01, 1.78)], .017, 'blk', 10); rm.box(xm + .005, ym + s * .01, 2.19, .115, .235, .42, 'blk'); q.box(xm + .066, ym + s * .01, 2.19, .006, .19, .37, 'chr'); rm.box(xm + .005, ym + s * .01, 1.87, .105, .215, .15, 'blk'); q.box(xm + .060, ym + s * .01, 1.87, .006, .17, .11, 'chr')
        arch(q, ax, s); wheelT(q, ax, s); xs = x0 + 2.05 if Lc > 2.4 else x1 - .15; [(rm.box(xs + .02, y - s * .15, z_, min(.60, x1 - xs + .25), .28, .045, 'tread'), q.box(xs + .02, y - s * .02, z_ + .001, min(.58, x1 - xs + .23), .012, .030, 'yelP')) for z_ in (.52, .80)] if Lc > 2.4 else None; q.tube((x0 + 1.42, y + s * .045, 1.72), (x0 + 1.42, y + s * .045, 2.35), .014, 'chr', 8); q.box(x0 + .42, y - s * .10, .66, .34, .22, .045, 'tread'); q.box(x0 + .30, y + s * .002, 1.15, .07, .016, .045, 'amb')
        q.box(ax, y - s * .33, .80, 1.24, .04, .60, 'blk')
    lightbar(q, x0 + .92, top - .005); q.tube((x0 + 1.5, .7, top), (x0 + 1.55, .7, top + .55), .007, 'blk', 6); [(q.tube((x0 + 1.35, sy * .5, top + .06), (x0 + 1.02 + .33, sy * .5, top + .06), .05, 'chr', 14)) for sy in ()]; XO.append(put(rm.mesh('cabr', .016, 3, smooth=50)))
def body(q, sh, a, b, z1, axles, col, dk, shut_, band='chk', z0=.60, rear=True, bay=None):
    """몸통. shut_ = [(시작, 끝, 아래 높이, 0 셔터 · 1 셔터+119 · 2 펌프 조작반)]"""
    W = CW - .04; ar = sorted(axles, reverse=True); P = [(a, z1), (b, z1), (b, z0)]
    if ar: P += [(ar[0] + .66 * math.cos(t), max(z0, .53 + .66 * math.sin(t))) for t in np.linspace(.12, math.pi / 2, 9)] + [(ar[-1] - .66 * math.sin(t), max(z0, .53 + .66 * math.cos(t))) for t in np.linspace(0, math.pi / 2 - .12, 9)]
    P += [(a, z0)]
    if bay: u0, u1, bz0, bz1, D = bay; sh.prism(P, -W / 2 + D, W / 2, col); yy = (-W / 2, -W / 2 + D + .05); sh.prism([(a, z1), (u0 - .012, z1), (u0 - .012, z0), (a, z0)], *yy, col) if u0 - a > .06 else None; sh.prism([(u1 + .012, z1)] + P[1:-1] + [(u1 + .012, z0)], *yy, col); sh.prism([(u0 - .02, z1), (u1 + .02, z1), (u1 + .02, bz1), (u0 - .02, bz1)], *yy, col); sh.prism([(u0 - .02, bz0), (u1 + .02, bz0), (u1 + .02, z0 - .06), (u0 - .02, z0 - .06)], *yy, col)
    else: sh.prism(P, -W / 2, W / 2, col)
    q.box((a + b) / 2, 0, .62, b - a, 1.1, .3, 'blk'); q.box((a + b) / 2, 0, z1 + .012, b - a - .1, W - .14, .03, 'tread'); n = int((b - a) / .11); m = 16; [q.box(a + .1 + (i + .5) * (b - a - .2) / n, -W / 2 + .2 + (j + .5 + .5 * (i % 2)) * (W - .4) / m, z1 + .029, .055, .012, .005, 'chr', (0, 0, 45 if (i + j) % 2 else -45)) for i in range(n) for j in range(m)]; T = []
    for s in (-1, 1):
        y = s * W / 2
        for u0, u1, zb, t in shut_:
            zt = z1 - .36
            if t == 2:
                if bay and s < 0: pumpbay(q, *bay[:2], y, s, *bay[2:]); continue
                if not bay: pumppanel(q, u0, u1, y, s, zb, zt); continue
            q.box((u0 + u1) / 2, y - s * .004, (zb + zt) / 2, u1 - u0 + .05, .012, zt - zb + .05, 'blk'); shutter(q, u0, u1, y, s, zb, zt)
            if t: T.append((s, (u0 + u1) / 2, y + s * .020, (zb + zt) / 2 + .04, min(1.05, (zt - zb) * 1.05, (u1 - u0) * .5)))
        if band == 'chk': chk(q, a + .02, b - .02, y + s * .0, z1 - .285, .125, 2)
        x = a + .16
        while x < b - .3:      # 아래 수납문: 틈 · 손잡이 · 반사기
            w_ = min(.92, b - .12 - x)
            if not any(x - .74 < k < x + w_ + .74 for k in axles) and w_ > .4 and not any(t == 2 and u0 - .1 < x + w_ / 2 < u1 + .1 for u0, u1, zb, t in shut_): zc, hz_ = z0 + .115, .15; [q.box(x + w_ / 2, y + s * .002, zc + e * hz_ / 2, w_, .008, .008, dk) for e in (-1, 1)]; [q.box(xx, y + s * .002, zc, .008, .008, hz_, dk) for xx in (x, x + w_)]; q.box(x + w_ - .12, y + s * .008, zc, .11, .014, .055, 'chr'); q.box(x + w_ - .12, y + s * .016, zc, .07, .006, .020, 'blk'); q.box(x + .09, y + s * .008, zc, .10, .014, .045, 'amb')
            x += 1.0
        ed = [a] + [v for k in sorted(axles) for v in (k - .72, k + .72)] + [b]; [q.box((u + v) / 2, y + s * .004, z0 + .012, v - u, .012, .030, 'refs2' if 'refs2' in M else 'whiteP') for u, v in zip(ed[::2], ed[1::2]) if v > u + .05]
        for k in axles: wheelT(q, k, s, True); q.box(k, y - s * .40, .85, 1.26, .03, .66, 'blk')
        [arch(q, k, s, 'alu' if len(axles) == 1 else 'fend', .10) for k in axles]
        q.box((a + b) / 2, y + s * .004, z1 - .012, b - a, .035, .030, 'alu'); q.tube((a + .15, y - s * .08, z1 + .24), (b - .15, y - s * .08, z1 + .24), .021, 'chr', 12); m_ = max(3, int((b - a) / .9)); [q.tube((a + .15 + (b - a - .3) * i / m_, y - s * .08, z1), (a + .15 + (b - a - .3) * i / m_, y - s * .08, z1 + .24), .016, 'chr', 10) for i in range(m_ + 1)]
        for xx in (a + .22, b - .22): q.box(xx, y + s * .018, z1 - .055, .20, .036, .085, 'blk'); q.box(xx, y + s * .038, z1 - .055, .17, .010, .060, 'ledR')      # 옆 경고등
        q.box(b + .02, s * 1.03, 1.42, .05, .21, .56, 'blk'); [q.tube((b + .045, s * 1.03, z_), (b + .062, s * 1.03, z_), .078, m2, 24) for z_, m2 in ((1.60, 'ledR'), (1.42, 'amb'), (1.24, 'whiteP'))]
    if rear:
        zt = z1 - .24; vs, k = [], 0; n = int((zt - 1.0) / .058); h = (zt - 1.0) / n; row = [(1.0 + (i + u_) * h, d) for i in range(n) for u_, d in ((0, 0), (.1, .008), (.45, .0125), (.8, .008), (.94, 0))] + [(zt, 0)]; q.raw([(b + .008 + d, yy, z) for z, d in row for yy in (-.76, .76)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(row) - 1)], 'shu'); [q.box(b + .012, sy * .78, (1.0 + zt) / 2, .04, .04, zt - .92, 'alu') for sy in (-1, 1)]; q.box(b + .012, 0, zt + .03, .05, 1.60, .06, 'alu'); q.box(b + .030, 0, 1.05, .022, 1.5, .06, 'alu'); q.tube((b + .06, -.5, 1.05), (b + .06, .5, 1.05), .013, 'chr', 10)
        h = .26; k = 12; w_ = W / k; q.box(b + .004, 0, .70 + h / 2, .010, W - .06, h, 'redP')
        for i in range(k): sg = 1 if i < k / 2 else -1; y0 = -W / 2 + i * w_; c = lambda v: min(W / 2 - .03, max(-W / 2 + .03, v)); q.raw([(b + .012, c(y0), .70), (b + .012, c(y0 + w_), .70), (b + .012, c(y0 + w_ + sg * .16), .70 + h), (b + .012, c(y0 + sg * .16), .70 + h)], [(0, 1, 2, 3)], 'yelP' if i % 2 else 'redP')
        q.box(b + .13, 0, .55, .26, W - .06, .10, 'tread'); q.box(b + .262, 0, .55, .012, W - .10, .07, 'yelP'); [q.tube((b + .075, s * .86, 1.05), (b + .075, s * .86, z1 + .1), .018, 'chr', 10) for s in (-1, 1)]; q.box(b + .02, 0, .50, .02, .52, .12, 'whiteP')
    return T
def fin_(q, sh, T, nm, extra=()):
    o = [put(q.mesh(nm + 'd', .006, 2, smooth=40)), put(sh.mesh(nm + 's', .035, 4, smooth=50))] + XO; XO.clear()
    for s, x, y, z, k in T: o.append(text('119', x, y, z, k, M['redP'], (90, 0, 0 if s < 0 else 180), .28, .004))
    for x, y, z, k, rot, m in extra: x = x - (.052 if nm != 'pump' and rot[2] == 90 else 0); o.append(text('119', x, y, z, k, M[m], rot, .28, .004))
    return join(o, nm)
def ladder2(q, x0, x1, y0, y1, z):
    """지붕에 얹은 접이 사다리(두 겹) · 받침 · 고정 띠"""
    for dz, e in ((0, 0), (.085, .05)): [(q.box((x0 + x1) / 2, y, z + dz, x1 - x0 - e * 4, .032, .070, 'alu')) for y in (y0 + e, y1 - e)]; n = int((x1 - x0) / .33); [q.tube((x0 + .16 + e * 2 + i * .33, y0 + e, z + dz), (x0 + .16 + e * 2 + i * .33, y1 - e, z + dz), .017, 'chr', 10) for i in range(n - 1)]
    for x in (x0 + .5, x1 - .5): q.box(x, (y0 + y1) / 2, z - .13, .07, y1 - y0 + .16, .06, 'alu'); [q.box(x, y, z - .22, .07, .05, .20, 'alu') for y in (y0, y1)]; q.box(x, (y0 + y1) / 2, z + .13, .055, y1 - y0 + .05, .014, 'tento')
def monitor(q, x, y, z, k=1.25, aim=-1):
    """지붕 방수포(붉은 색)"""
    q.T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.pi if aim < 0 else 0, 4, 'Z') @ Matrix.Scale(k, 4); q.tube((0, 0, 0), (0, 0, .05), .17, 'blk', 28); q.tube((0, 0, .05), (0, 0, .20), .085, 'chr', 22); q.ball(0, 0, .26, .115, 'redP', n=26, k=14); [q.tube((0, s * .10, .26), (0, s * .15, .26), .062, 'redP', 20) for s in (-1, 1)]; q.pipe([(-.02, 0, .26), (-.12, 0, .36), (.04, 0, .46), (.22, 0, .47)], .058, 'redP', 18); q.tube((.20, 0, .47), (.62, 0, .52), .056, 'redP', 24, .048); [q.tube((.34 + i * .03, 0, .487 + i * .0036), (.35 + i * .03, 0, .488 + i * .0036), .062, 'blk', 24) for i in range(3)]; q.tube((.62, 0, .52), (.80, 0, .541), .060, 'blk', 24, .088); q.tube((.80, 0, .541), (.812, 0, .5425), .074, 'chr', 24); q.pipe([(-.10, 0, .30), (-.34, 0, .24), (-.40, .10, .24)], .014, 'blk', 8); q.T = Matrix.Identity(4)
def reel(q, x, y, z, r=.20, w=.46):
    """호스 감개"""
    [q.tube((x, y + e * w / 2, z + r), (x, y + e * (w / 2 + .02), z + r), r, 'redP', 30) for e in (-1, 1)]; [q.tube((x, y - w / 2 + .03 + i * (w - .06) / 9 - .02, z + r), (x, y - w / 2 + .03 + i * (w - .06) / 9 + .02, z + r), r * .84, 'blk' if i % 2 else 'fend', 28) for i in range(10)]; [q.box(x, y + e * (w / 2 + .04), z + r * .5, .06, .02, r, 'galvd') for e in (-1, 1)]
def pumpT(bay=None):
    """펌프차: 두 줄 운전실 · 펌프 조작반 · 은색 셔터 붉은 119 · 지붕 사다리 · 방수포 · 호스 감개"""
    q, sh = MB(), MB(); cabT(q, sh, -4.2, 3.10); a, b = -1.02, 4.2; T = body(q, sh, a, b, 2.42, (2.45,), 'orB', 'orD', ((-.90, .44, .74, 2), (.60, 1.62, 1.0, 1), (1.78, 3.98, 1.40, 0)), 'chk', bay=bay)
    T = [(s, 1.11, y, z, .52) for s, x, y, z, k in T if .6 < x < 1.6]; ladder2(q, -.2, 4.35, .40, .92, 2.80); monitor(q, -.35, -.25, 2.45, 1.2); reel(q, 1.35, -.55, 2.46); q.box(2.9, -.55, 2.58, 1.5, .72, .28, 'alu'); [q.box(2.9 + e * .45, -.55, 2.725, .05, .74, .012, 'blk') for e in (-1, 1)]; q.box(2.9, -.915, 2.60, .14, .02, .06, 'blk')
    q.tube((-.75, .75, 2.42), (-.75, .75, 2.86), .025, 'chr', 10); [q.box(-.75, .75 + e * .13, 2.92, .13, .20, .15, 'blk') for e in (-1, 1)]; [q.box(-.82, .75 + e * .13, 2.92, .012, .17, .12, 'hlam') for e in (-1, 1)]
    return fin_(q, sh, T, 'pump', ((4.224, 0, 1.60, .55, (90, 0, 90), 'redP'),))
def _hull(prof, W, tz, R_, bow, k, lo, hi, d, ax, ra, r0=.0):
    """승합차 · 버스 겉껍데기: 옆모습(prof) × 위에서 본 둥근 네모 × 바퀴 자리. 거리장 함수를 돌려준다"""
    x0 = min(p[0] for p in prof) - r0; x1 = max(p[0] for p in prof) + r0
    def fn(p):
        X, Y, Z = p; aY = np.abs(Y); w = W - tz(Z); Xb = X - bow[0] * (aY / W) ** 2.6 * np.clip((bow[1] - X) / bow[2], 0, 1); g = _poly(Xb, Z, prof) - r0; mid = (x0 + x1) / 2; R = np.where(X < mid, R_[0], R_[1]); u = np.where(X < mid, x0 + R - X, X - (x1 - R)); v = aY - (w - R); pl = np.where((u > 0) & (v > 0), np.sqrt(u * u + v * v) - R, np.maximum(u, v) - R); f = np.maximum(g, pl); h = np.maximum(k - np.abs(g - pl), 0) / k; f = f + h * h * k * .25
        for a in ax: q_ = np.sqrt((X - a) ** 2 + (Z - ra[0]) ** 2) - ra[1]; s_ = aY > W * .55; f = f - .020 * np.exp(-((q_ - .03) / .035) ** 2) * s_ * (Z > ra[0] - .1); f = np.where(s_, np.maximum(f, -q_), f)
        return f
    return fn
def _patch(fn, zone, off, m, lo, hi, d=.011):
    """겉면을 그대로 따라 붙는 조각(전조등 · 그릴 살)"""
    G, d = _gr(lo, hi, d); o = _sk3(np.maximum(np.maximum(fn(G) - off, -(fn(G) + .03)), zone(G)), lo, d, m, 'pat', {}); XO.append(o)
def cmdT(board=True):
    """재난지휘차(소형 승합): 둥근 앞코 · 곡면 유리 · 감싸는 전조등 · 흰 띠와 붉은 119 · 지붕 경광등과 전광판"""
    q, rm = MB(), MB(); W = .95; ax = (-1.62, 1.48); r = .35; prof = [(-2.46, .36), (-2.51, .52), (-2.50, .70), (-2.38, .86), (-2.05, .97), (-1.50, 1.09), (-.60, 1.79), (-.28, 1.87), (2.22, 1.87), (2.40, 1.77), (2.49, 1.12), (2.49, .46), (2.42, .36)]
    tz = lambda Z: .16 * np.clip((Z - 1.02) / .88, 0, 1.2) ** 1.15 + .03 * np.clip((.55 - Z) / .25, 0, 1); lo, hi = (-2.68, -1.04, .26), (2.62, 1.04, 2.0); fn = _hull(prof, W, tz, (.46, .16), (.17, -.35, .9), .13, lo, hi, .0165, ax, (.36, .43), .05); G, d = _gr(lo, hi, .0165); ws = lambda Z: -1.50 + (Z - 1.09) * .90 / .70
    def zones(p):
        X, Y, Z = p; aY = np.abs(Y); w = W - tz(Z); sd = aY > w - .10; fr = (X < ws(Z) + .30) & (aY < w - .055) & (X < -.35); t = np.clip((Z - 1.15) / .66, 0, 1)
        gl = np.where(fr, _rr(Y * (1 + .10 * t), Z, 0, 1.475, .80, .315, .07), 9); s = np.minimum(_poly(X, Z, [(-1.18, 1.17), (-.56, 1.70), (-.45, 1.74), (.02, 1.75), (.02, 1.17)]), np.minimum(_rr(X, Z, .59, 1.46, .515, .29, .04), _rr(X, Z, 1.69, 1.46, .525, .29, .06))); gl = np.minimum(gl, np.where(sd & ~(X < ws(Z) + .10), s, 9)); gl = np.minimum(gl, np.where((X > 2.3) & (aY < .70), _rr(Y, Z, 0, 1.47, .62, .25, .07), 9))
        gp = np.where(sd, np.minimum(np.abs(_poly(X, Z, [(-1.12, .46), (-1.12, 1.10), (-.48, 1.80), (.05, 1.80), (.05, .46)])), np.abs(_rr(X, Z, .59, 1.13, .54, .67, .04))), 9); gp = np.minimum(gp, np.where((X < -1.45) & (aY < .78), np.abs(aY - .74 + .10 * (X + 2.4)), 9)); gp = np.minimum(gp, np.where((X > 2.3) & (aY < .85), np.abs(_rr(Y, Z, 0, 1.10, .80, .72, .06)), 9))
        dk = np.where(X < -2.0, np.minimum(_rr(Y, Z, 0, .745, .40, .115, .05), _rr(Y, Z, 0, .435, .56, .050, .03)), 9); return gl, gp, dk
    def band(p):
        X, Y, Z = p; b = np.minimum(_poly(X, Z, [(-2.10, .965), (-1.25, 1.07), (2.9, 1.07), (2.9, .76), (-1.05, .72), (-1.30, .78)]), np.abs(Z - .675) - .016); sl = np.maximum(np.maximum(np.abs(Z - .50) - .075, np.abs(X + .02) - .92), np.abs((X - .55 * (Z - .5)) % .19 - .095) - .045); b = np.minimum(np.where(X > -1.1, b, _poly(X, Z, [(-2.10, .965), (-1.25, 1.07), (2.9, 1.07), (2.9, .76), (-1.05, .72), (-1.30, .78)])), sl); return np.where((np.abs(Y) > W - .20) & (X < 2.44), b, 9)
    gl, gp, dk = zones(G); f = fn(G); f = f + .009 * sst(.004, -.008, gl) + .009 * np.exp(-(gp / .010) ** 2) + .025 * sst(.004, -.012, dk); XO.append(_sk3(f, lo, d, 'cabRW', 'cmds', dict(gl=lambda p: np.minimum(zones(p)[0], 2), gp=lambda p: np.minimum(zones(p)[1], 2), dk=lambda p: np.minimum(zones(p)[2], 2), bz=lambda p: np.minimum(band(p), 2))))
    # 겉면을 따라 붙는 전조등 · 그릴 · 테
    lp = lambda o: (lambda p: _poly(np.abs(p[1]) + .78 * np.maximum(p[0] + 2.44, 0), p[2], [(.47, .66), (.52, .83), (.80, .915), (1.22, .965), (1.16, .82), (.90, .665)]) + o); L0, L1 = (-2.66, -1.02, .56), (-1.80, 1.02, 1.02); _patch(fn, lp(-.016), .004, 'blk', L0, L1); _patch(fn, lp(.010), .010, 'lens', L0, L1); [_patch(fn, (lambda c, h, r_: lambda p: np.sqrt((np.abs(p[1]) + .78 * np.maximum(p[0] + 2.44, 0) - c) ** 2 + (p[2] - h) ** 2) - r_)(c, h, r_), .016, m_, L0, L1) for c, h, r_, m_ in ((.68, .775, .068, 'hlam'), (.87, .800, .060, 'hlam'), (1.06, .845, .038, 'amb'))]
    g_ = lambda p: np.maximum(_rr(p[1], p[2], 0, .745, .395, .110, .04), np.minimum(np.abs((p[2] - .745) % .072 - .036) - .011, -_rr(p[1], p[2], 0, .745, .368, .085, .03))); _patch(fn, g_, .006, 'chr', (-2.66, -.45, .60), (-2.2, .45, .90)); _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .68, .47, .09, .04, .03), .006, 'hlam', (-2.66, -.80, .40), (-2.0, .80, .54)); _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .83, 1.02, .075, .22, .04), .010, 'ledR', (2.30, -1.0, .76), (2.62, 1.0, 1.28))
    q.box(-2.570, 0, .565, .014, .46, .105, 'whiteP'); q.box(-2.580, 0, .565, .004, .38, .012, 'galvd'); q.box(2.550, 0, .62, .014, .46, .105, 'whiteP'); q.box(0, 0, .42, 4.4, 1.3, .16, 'blk'); eagleT(q, -2.43, 0, .925, .16, 1.6)
    for s in (-1, 1):
        y = s * W; [q.box(x, y + s * .012, 1.105, .16, .022, .034, 'rdB') for x in (-.12, .22)]; rm.box(-1.20, y + s * .115, 1.24, .13, .20, .155, 'blk'); q.box(-1.132, y + s * .115, 1.24, .005, .165, .12, 'chr'); q.tube((-1.15, y - s * .03, 1.17), (-1.19, y + s * .08, 1.20), .022, 'blk', 10); [q.box(a, s * .62, .60, .84, .03, .46, 'blk') for a in ax]; [wheelT(q, x, s, False, r, 1.88) for x in ax]
        q.tube((.05, s * .66, 1.965), (2.05, s * .66, 1.965), .016, 'blk', 10); [q.box(x, s * .66, 1.935, .08, .035, .06, 'blk') for x in (.10, 1.05, 2.0)]
    for y in (-.52, .10): p = Vector((ws(1.16) - .085 + .05 * abs(y), y, 1.165)); e = p + Vector((.32, .40, .235)); q.tube(p, e, .008, 'blk', 8)
    lightbar(q, -.05, 1.915, 1.30, .26); (rm.box(1.02, 0, 2.12, .30, 1.10, .30, 'fend'), q.box(1.175, 0, 2.12, .008, 1.00, .22, 'rub'), [q.box(1.02, sy * .4, 1.95, .20, .06, .08, 'blk') for sy in (-1, 1)]) if board else None; [q.tube((x, .5, 1.90), (x + .10, .5, 2.55), .006, 'blk', 6) for x in (1.75, 2.1)]
    o = [put(q.mesh('cmdd', .004, 2, smooth=40)), put(rm.mesh('cmdr', .030, 3, smooth=50))] + XO; XO.clear()
    for s in (-1, 1): rt = (90, 0, 0 if s < 0 else 180); o.append(text('119', .62, s * (W + .008), .915, .40, M['redP'], rt, .28, .003))
    return join(o, 'cmd')
def lifeT():
    """생활안전차: 지휘차와 같은 빨간 승합 + 지붕 짐받이와 장비 상자(전광판 없음)"""
    me = cmdT(False); q = MB(); z = 2.10; q.pipe([(.40, -.60, z), (.40, .60, z), (2.15, .60, z), (2.15, -.60, z), (.40, -.60, z)], .018, 'blk', 10); [q.tube((x, -.60, 1.99), (x, .60, 1.99), .015, 'blk', 10) for x in np.linspace(.45, 2.10, 7)]; [q.tube((x, sy * .60, 1.90), (x, sy * .60, z), .015, 'blk', 10) for x in (.45, 1.28, 2.10) for sy in (-1, 1)]
    [(q.box(x, y, 2.09, w, d_, .17, m), q.box(x, y, 2.18, w + .02, d_ + .02, .02, 'blk'), [q.box(x + e * w * .3, y - d_ / 2 - .005, 2.13, .05, .015, .05, 'chr') for e in (-1, 1)]) for x, y, w, d_, m in ((.85, -.20, .62, .62, 'fend'), (1.62, .12, .70, .50, 'orB'))]
    return join([put(me), put(q.mesh('rack', .006, 2))], 'life')
def busT():
    """구조버스(사용자가 준 실물 사진): 25인승급 · 주황 · 바둑 띠 · 검은 창 띠 · 뒤창 형광 119 · 지붕 사다리 · 오른쪽 접이문"""
    q, rm = MB(), MB(); W = 1.03; ax = (-2.12, 1.82); r = .43; prof = [(-3.40, .42), (-3.46, .60), (-3.44, 1.05), (-3.35, 1.42), (-2.98, 2.42), (-2.78, 2.60), (-2.45, 2.68), (2.95, 2.68), (3.25, 2.58), (3.40, 2.36), (3.46, 1.2), (3.44, .60), (3.38, .42)]
    tz = lambda Z: .06 * np.clip((Z - 1.5) / 1.2, 0, 1.1) ** 1.3; lo, hi = (-3.64, -1.12, .30), (3.62, 1.12, 2.82); fn = _hull(prof, W, tz, (.36, .20), (.10, -2.0, .8), .16, lo, hi, .019, ax, (.43, .53), .06); G, d = _gr(lo, hi, .019); ws = lambda Z: -3.41 + np.clip(Z - 1.42, 0, 9) * .37
    wx = ((-2.62, -2.10), (-2.04, -1.28), (-1.22, -.42), (-.36, .62), (.68, 1.88), (1.94, 3.12))
    def zones(p):
        X, Y, Z = p; aY = np.abs(Y); w = W - tz(Z); sd = aY > w - .10; fr = (X < ws(Z) + .28) & (aY < w - .045); gl = np.where(fr, _rr(Y, Z, 0, 1.96, .90, .43, .10), 9); s = _poly(X, Z, [(-2.86, 1.62), (-2.60, 2.30), (-2.10, 2.30), (-2.10, 1.62)])
        for a, b in wx[1:]: s = np.minimum(s, _rr(X, Z, (a + b) / 2, 1.96, (b - a) / 2, .34, .035))
        gl = np.minimum(gl, np.where(sd & ~(X < ws(Z) + .12), s, 9)); gl = np.minimum(gl, np.where((X > 3.2) & (aY < .85), _rr(Y, Z, 0, 1.98, .72, .33, .08), 9)); gp = np.where(sd, np.abs(_rr(X, Z, -.82, 1.42, .43, .95, .03)), 9); gp = np.where(Y > 0, gp, 9); gp = np.minimum(gp, np.where(sd, np.where(Y < 0, np.abs(_rr(X, Z, -2.45, 1.45, .43, .90, .05)), 9), 9)); gp = np.where((Y > 0) & sd & (np.abs(X + .82) < .008) & (Z > .5) & (Z < 2.36), 0, gp)
        for a, b in ((-1.45, .1), (.18, 1.15), (2.45, 3.1)): gp = np.minimum(gp, np.where(sd & ~((Y > 0) & (X < -.35)), np.abs(_rr(X, Z, (a + b) / 2, .80, (b - a) / 2, .20, .03)), 9))
        gp = np.minimum(gp, np.where((X > 3.2) & (aY < .9), np.abs(_rr(Y, Z, 0, 1.45, .84, .94, .06)), 9)); dk = np.where(X < -3.1, np.minimum(_rr(Y, Z, 0, .90, .42, .075, .04), _rr(Y, Z, 0, .55, .62, .045, .03)), 9); return gl, gp, dk
    cu = lambda p: np.where(np.abs(p[1]) > W - .16, p[0] - 0, np.sign(p[0]) * 3.36 + np.sign(p[0]) * (W - np.abs(p[1]))) / .20; gl, gp, dk = zones(G); f = fn(G) + .009 * sst(.004, -.008, gl) + .010 * np.exp(-(gp / .011) ** 2) + .025 * sst(.004, -.012, dk); XO.append(_sk3(f, lo, d, 'cabOC', 'buss', dict(gl=lambda p: np.minimum(zones(p)[0], 2), gp=lambda p: np.minimum(zones(p)[1], 2), dk=lambda p: np.minimum(zones(p)[2], 2), bz=lambda p: np.where((np.abs(p[1]) > W - .20) & (np.abs(p[0] + 2.45) < .44), 2, np.abs(p[2] - 1.30) - .10), cu=cu, cv=lambda p: (p[2] - 1.30) / .10)))
    lp = lambda o: (lambda p: _poly(np.abs(p[1]) + .8 * np.maximum(p[0] + 3.46, 0), p[2], [(.55, .80), (.58, 1.02), (.92, 1.10), (1.22, 1.13), (1.18, .92), (.95, .80)]) + o); L0, L1 = (-3.62, -1.10, .72), (-2.95, 1.10, 1.18); _patch(fn, lp(-.018), .004, 'blk', L0, L1); _patch(fn, lp(.012), .012, 'lens', L0, L1); [_patch(fn, (lambda c, h, r_: lambda p: np.sqrt((np.abs(p[1]) + .8 * np.maximum(p[0] + 3.46, 0) - c) ** 2 + (p[2] - h) ** 2) - r_)(c, h, r_), .018, m_, L0, L1) for c, h, r_, m_ in ((.70, .930, .080, 'hlam'), (.90, .945, .074, 'hlam'), (1.08, .985, .044, 'amb'))]; _patch(fn, lambda p: np.maximum(_rr(p[1], p[2], 0, .90, .41, .068, .03), np.abs((p[2] - .90) % .056 - .028) - .010), .006, 'chr', (-3.62, -.46, .80), (-3.2, .46, 1.0)); _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .90, .98, .065, .24, .03), .010, 'ledR', (3.25, -1.08, .70), (3.62, 1.08, 1.26)); _patch(fn, lambda p: _rr(np.abs(p[1]), p[2], .78, .55, .07, .04, .03), .006, 'hlam', (-3.62, -.90, .48), (-3.0, .90, .62))
    _patch(fn, lambda p: np.maximum(np.maximum(np.abs(p[2] - .665) - .016, np.abs(p[0]) - 3.25), np.minimum.reduce([-(np.abs(p[0] - a) - .60) for a in ax])), .010, 'rub', (-3.35, -1.10, .62), (3.35, 1.10, .71), .014)
    q.box(-3.560, 0, .72, .014, .50, .11, 'whiteP'); q.box(-3.570, 0, .72, .004, .42, .012, 'galvd'); q.box(3.53, 0, .60, .014, .50, .11, 'whiteP'); q.box(0, 0, .50, 6.2, 1.4, .20, 'blk'); eagleT(q, -3.515, 0, 1.30, .30); [q.raw([(3.528, c(y0), .74), (3.528, c(y0 + .15), .74), (3.528, c(y0 + .15 + g_ * .14), 1.10), (3.528, c(y0 + g_ * .14), 1.10)], [(0, 1, 2, 3)], 'yelP' if k % 2 else 'redP') for k in range(10) for y0, g_, c in ((-.75 + k * .15, 1 if k < 5 else -1, lambda v: min(.75, max(-.75, v))),)]
    for y in (-.62, .10): p = Vector((ws(1.56) - .085, y, 1.56)); q.tube(p, p + Vector((.135, .50, .37)), .011, 'blk', 8)
    for s in (-1, 1):
        q.pipe([(-2.98, s * .93, 2.36), (-3.30, s * 1.10, 2.40), (-3.42, s * 1.18, 2.30)], .020, 'blk', 10); rm.box(-3.42, s * 1.19, 2.08, .13, .20, .42, 'blk'); q.box(-3.352, s * 1.19, 2.08, .005, .165, .37, 'chr'); [q.box(a, s * .66, .72, 1.02, .03, .56, 'blk') for a in ax]; [wheelT(q, x, s, x > 0, r, 2.04) for x in ax]; [q.box(x, s * (W + .006), .93, .12, .018, .045, 'amb') for x in (-1.35, .15, 2.75)]; q.box(-2.78 if s < 0 else -.50, s * (W + .010), 1.46, .16, .022, .038, 'blk')
        for x in (-1.75, 2.75): q.box(x, s * (W - .055), 2.53, .22, .05, .11, 'ledR'); q.box(x + .24, s * (W - .055), 2.53, .18, .05, .11, 'hlam')
    lightbar(q, -2.35, 2.735, 1.55, .32); rm.box(-.95, 0, 2.83, 1.45, 1.15, .20, 'whiteP'); [q.box(-1.35 + .20 * i, 0, 2.934, .07, .85, .006, 'fend') for i in range(5)]; q.box(1.75, 0, 2.755, 3.0, 1.45, .02, 'tread')
    for s in (-1, 1): q.tube((.25, s * .74, 2.98), (3.20, s * .74, 2.98), .022, 'chr', 12); [q.tube((x, s * .74, 2.72), (x, s * .74, 2.98), .017, 'chr', 10) for x in np.linspace(.25, 3.20, 5)]
    ladder2(q, .20, 3.35, -.42, .10, 3.04); [q.tube((3.56, y, .95), (3.50, y, 2.80), .018, 'chr', 10) for y in (.50, .82)]; [q.tube((3.55 - .008 * i, .50, 1.05 + i * .28), (3.55 - .008 * i, .82, 1.05 + i * .28), .014, 'chr', 8) for i in range(6)]
    o = [put(q.mesh('busd', .004, 2, smooth=40)), put(rm.mesh('busr', .035, 4, smooth=50))] + XO; XO.clear()
    for s in (-1, 1): rt = (90, 0, 0 if s < 0 else 180); o.append(text('119', 2.62, s * (W - .012), 1.88, .40, M['neon'], rt, .28, .004)); o.append(text('119', 1.02 if s > 0 else .10, s * (W + .008), 1.05, .30, M['whiteP'], rt, .28, .003)); o.append(ktext('구조대', .28 if s > 0 else .86, s * (W + .008), 1.045, .26, M['whiteP'], rt))
    o.append(text('119', 3.50, 0, 1.96, .34, M['neon'], (90, 0, 90), .28, .004)); return join(o, 'bus')
def tmats2():
    for k, v in dict(nonslip=('1E6B45', .8), whl=('C3C7CB', .32, .55), alu=('C9CDD1', .34, .55), shu=('B9BEC3', .36, .35), rub=('17181A', .78), fend=('1E2023', .5), redP=('D21E1C', .32, 0, .3), yelP=('FFD400', .34, 0, .15), gls=('10181F', .04, 0, 1), hlam=('F6F9FC', .08, 0, 1), lens=('8E9CA8', .06, .35, 1), amb=('F08A12', .22, 0, .5), ledR=('E01418', .2, 0, .5), ledG=('2FBF4A', .3), ledB=('1F48C8', .2, 0, .5), orB=('E2470F', .26, 0, .6), orD=('9E3A10', .5), chr=('DADDE0', .16, .92)).items(): M[k] = mat(k, *v)
    G_ = lambda h: tuple([((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)] + [1])
    for base, h in (('cabO', 'E2470F'), ('cabR', 'B3121F')):
        for md in 'CWN':
            x = M[base + md] = mat(base + md, h, .24, 0, .7); N, L = x.node_tree.nodes, x.node_tree.links; p = N['Principled BSDF']; At = lambda n: (lambda a: (setattr(a, 'attribute_name', n), a.outputs['Fac'])[1])(N.new('ShaderNodeAttribute'))
            def step(v, lim, e=.0016): r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lim + e; r.inputs['From Max'].default_value = lim - e; L.new(v, r.inputs['Value']); return r.outputs[0]
            def mx(f_, A, B_, t='RGBA'):
                m = N.new('ShaderNodeMix'); m.data_type = t; i, j, o = (6, 7, 2) if t == 'RGBA' else (2, 3, 0); L.new(f_, m.inputs[0])
                for k_, v in ((i, A), (j, B_)): L.new(v, m.inputs[k_]) if hasattr(v, 'links') else setattr(m.inputs[k_], 'default_value', v)
                return m.outputs[o]
            def ma(op, a, b=None): m = N.new('ShaderNodeMath'); m.operation = op; [L.new(v, m.inputs[i]) if hasattr(v, 'links') else setattr(m.inputs[i], 'default_value', v) for i, v in enumerate((a, b)) if v is not None]; return m.outputs[0]
            c = G_(h)
            if md != 'N':
                bc = G_('F1F1EC')
                if md == 'C': sg = ma('MULTIPLY', ma('SINE', ma('MULTIPLY', At('cu'), math.pi)), ma('SIGN', At('cv'))); bc = mx(ma('GREATER_THAN', sg, 0), G_('D21E1C'), G_('FFD400'))
                c = mx(step(At('bz'), 0), c, bc)
            c = mx(step(At('gp'), .006), c, G_('24110B')); gl = At('gl'); c = mx(step(gl, .034), c, G_('0E0F11')); c = mx(step(gl, 0), c, G_('0E161D')); dk_ = step(At('dk'), .004); c = mx(dk_, c, G_('141518')); L.new(c, p.inputs['Base Color']); L.new(mx(step(gl, 0), mx(step(gl, .034), .24, .7, 'FLOAT'), .035, 'FLOAT'), p.inputs['Roughness'])
tmats2()
