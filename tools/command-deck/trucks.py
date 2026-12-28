"""특수차 · 물탱크차: 「소방 레퍼런스」 실물 사진(14 고가 · 15 굴절 · 16 소형 · 13 무인방수 · 8 물탱크)과 「입체 미니어처」 10 · 11장의 모양 · 도색을 따른다.
고가 · 굴절 · 물탱크 = 주황 + 노랑/빨강 바둑 띠 + 은색 셔터의 붉은 119, 소형사다리 · 무인방수 = 빨강(소형은 흰 띠). 치수는 가정(site.py). 앞 = -X."""
def tmats():
    for k, v in dict(orB=('F0621A', .3, 0, .6), orD=('C24A10', .45), rdB=('B3121F', .3, 0, .6), rdD=('860D17', .45), fend=('2B2D31', .6), gls=('1B2833', .06, 0, 1), chr=('D5D8DB', .2, .85), hlam=('F3F6FA', .12, 0, 1), amb=('F39A1E', .3), lbar=('E31B23', .15, 0, 1), lbw=('EDEFF2', .2), shu=('C9CDD0', .38, .35, .1), tread=('AEB3B7', .4, .5, 0), boomW=('EDEDE8', .4, 0, .3), rub=('121315', .7, 0, 0)).items(): M[k] = mat(k, *v)
    M['lbar2'] = mat('lbar2', 'E0141C', .2, 0, .8, .35)
CW = 2.46
def wheelT(q, x, s, dual=False, r=.53):
    y = s * CW / 2; q.tube((x, y - s * .40, r), (x, y - s * .02, r), r, 'rub', 32); q.tube((x, y - s * .36, r), (x, y - s * .06, r), r + .008, 'rub', 32)
    a, b = (y - s * .20, y - s * .012) if not dual else (y - s * .24, y - s * .014); q.tube((x, a, r), (x, b, r), r * .64, 'chr', 28); q.tube((x, b, r), (x, b + s * .006, r), r * .50, 'galvd', 24); q.tube((x, b, r), (x, b + s * .07, r), r * .20, 'chr', 16)
    for i in range(10): t = i * math.pi / 5; q.tube((x + r * .34 * math.cos(t), b, r + r * .34 * math.sin(t)), (x + r * .34 * math.cos(t), b + s * .03, r + r * .34 * math.sin(t)), .022, 'chr', 6); q.tube((x + r * .52 * math.cos(t + .3), b + s * .001, r + r * .52 * math.sin(t + .3)), (x + r * .52 * math.cos(t + .3), b + s * .009, r + r * .52 * math.sin(t + .3)), .035, 'blk', 8)
def arch(q, x, s, m='fend', w=.3):
    y = s * (CW / 2 + .015); P = [(x + .70 * math.cos(t), .53 + .70 * math.sin(t)) for t in [math.pi * i / 12 for i in range(13)]]; [q.box((a[0] + b[0]) / 2, y - s * w / 2, (a[1] + b[1]) / 2, math.dist(a, b) + .02, w, .06, m, (0, -math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), 0)) for a, b in zip(P, P[1:])]
def chk(q, x0, x1, y, z, h=.13, rows=2, s=1):
    n = max(2, round((x1 - x0) / (h * 1.5)));
    for i in range(n):
        for j in range(rows): q.box(x0 + (i + .5) * (x1 - x0) / n, y, z + (j + .5) * h, (x1 - x0) / n, .02, h, 'yelP' if (i + j) % 2 else 'redP')
def cabT(q, sh, x0, Lc=2.35, col='orB', band='chk', crew=True, top=2.92):
    """운전실: 둥근 겉껍데기(sh) + 유리 · 문 · 거울 · 그릴 · 전조등(q)"""
    W = CW - .04; x1 = x0 + Lc; ax = x0 + 1.32
    prof = [(x0 + .03, .95), (x0, 1.42), (x0 + .05, 1.62), (x0 + .40, 2.62), (x0 + .62, top - .05), (x0 + .95, top), (x1, top), (x1, .72), (ax + .72, .72), (ax + .62, 1.0), (ax + .32, 1.24), (ax, 1.31), (ax - .32, 1.24), (ax - .62, 1.0), (ax - .72, .95)]; sh.prism(prof, -W / 2, W / 2, col)
    q.box(x0 + .28, 0, .66, .60, W - .02, .46, 'fend'); q.box(x0 - .03, 0, .60, .10, W - .3, .20, col); q.box(x0 - .085, 0, .60, .012, .54, .13, 'whiteP'); q.box(x0 + .62, 0, .52, 1.0, W - .5, .2, 'blk')      # 범퍼 · 번호판
    for s in (-1, 1): q.box(x0 + .01, s * .92, .86, .13, .42, .24, 'fend'); q.box(x0 - .045, s * .94, .87, .04, .34, .17, 'hlam'); q.box(x0 - .04, s * 1.13, .87, .06, .07, .15, 'amb'); q.box(x0 - .035, s * .82, .60, .03, .22, .10, 'hlam')
    q.box(x0 - .012, 0, 1.06, .05, 1.36, .40, 'blk'); [q.box(x0 - .045, 0, .92 + .09 * i, .03, 1.26, .032, 'fend') for i in range(4)]; q.ball(x0 - .045, 0, 1.46, .085, 'gold', (.25, 1, .9), 12, 6); [q.ball(x0 - .035, s * .13, 1.49, .10, 'gold', (.15, 1.1, .42), 10, 5) for s in (-1, 1)]
    if band == 'chk': [q.box(x0 - .012 + .0, -W / 2 + (i + .5) * W / 14, 1.30 + .11 * j, .03, W / 14, .11, 'yelP' if (i + j) % 2 else 'redP') for i in range(14) for j in range(2) if not (5 < i < 8 and j == 1)]
    elif band: q.box(x0 + .002, 0, 1.36, .03, W - .1, .22, 'whiteP')
    # 앞유리: 기운 면에 얹는다
    a, b = Vector((x0 + .05, 0, 1.62)), Vector((x0 + .40, 0, 2.62)); d = (b - a).normalized(); n = Vector((-d.z, 0, d.x)); wq = lambda u0, u1, w0, w1, off, m: q.raw([a + d * u + n * o_ + Vector((0, y, 0)) for o_ in (off - .02, off) for u, y in ((u0, -w0), (u0, w0), (u1, w1), (u1, -w1))], [(4, 7, 6, 5), (0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m); L = (b - a).length; wq(.02, L - .02, 1.13, 1.08, .012, 'rub'); wq(.09, L - .09, 1.06, 1.02, .020, 'gls')
    for y in (-.62, .12): p = a + d * .10 + n * .04 + Vector((0, y, 0)); q.tube(p, p + d * .30 + Vector((0, .42, 0)), .012, 'blk', 6)      # 와이퍼
    q.box(x0 + .33, 0, 2.74, .30, W - .16, .05, 'fend', (0, -16, 0))
    for s in (-1, 1):
        y = s * W / 2; side = lambda P, o_, m: q.raw([(x, y + s * k, z) for k in (o_ - .02, o_) for x, z in P], [tuple(range(len(P))), tuple(range(2 * len(P) - 1, len(P) - 1, -1))] + [(i, len(P) + i, len(P) + (i + 1) % len(P), (i + 1) % len(P)) for i in range(len(P))], m)
        d1 = [(x0 + .34, 1.70), (x0 + .60, 2.50), (x0 + 1.32, 2.50), (x0 + 1.32, 1.70)]; side(d1, .012, 'rub'); side([(x0 + .42, 1.76), (x0 + .65, 2.44), (x0 + 1.26, 2.44), (x0 + 1.26, 1.76)], .020, 'gls')
        if crew and Lc > 2: x_ = x0 + 1.46; w_ = min(.72, x1 - x_ - .12); side([(x_, 1.70), (x_, 2.50), (x_ + w_, 2.50), (x_ + w_, 1.70)], .012, 'rub'); side([(x_ + .06, 1.76), (x_ + .06, 2.44), (x_ + w_ - .06, 2.44), (x_ + w_ - .06, 1.76)], .020, 'gls')
        for x in (x0 + .27, x0 + 1.39, x1 - .04): q.box(x, y + s * .003, 1.95 if x > x0 + .3 else 1.4, .014, .012, 1.35 if x > x0 + .3 else .7, 'rub')
        q.box(x0 + 1.22, y + s * .03, 1.60, .17, .03, .045, 'blk'); (q.box(x1 - .2, y + s * .03, 1.60, .17, .03, .045, 'blk') if crew else None)
        if band == 'chk': chk(q, x0 + .08, x1 - .02, y + s * .006, 1.36, .10, 2)
        elif band: q.box((x0 + .1 + x1) / 2, y + s * .004, 1.46, Lc - .12, .02, .30, 'whiteP')
        q.tube((x0 + .22, y, 2.52), (x0 - .10, y + s * .24, 2.50), .022, 'blk', 8); q.tube((x0 + .16, y, 1.86), (x0 - .10, y + s * .24, 1.90), .018, 'blk', 8); q.box(x0 - .08, y + s * .25, 2.20, .12, .22, .58, 'blk'); q.box(x0 - .015, y + s * .25, 2.22, .012, .18, .48, 'chr'); q.box(x0 - .08, y + s * .25, 1.80, .11, .20, .16, 'blk')
        arch(q, ax, s); wheelT(q, ax, s); q.box(x0 + 2.12 if Lc > 2.2 else x1 - .12, y - s * .13, .62, .42, .26, .05, 'tread'); q.box(x0 + .46, y - s * .1, .70, .34, .2, .05, 'tread')
    q.box(x0 + .85, 0, top + .04, .30, 1.70, .05, 'blk'); [q.box(x0 + .85, s * .56, top + .15, .29, .58, .19, 'lbar2') for s in (-1, 1)]; q.box(x0 + .85, 0, top + .14, .27, .50, .16, 'lbw'); q.tube((x0 + 1.5, .7, top), (x0 + 1.55, .7, top + .7), .008, 'blk', 5)
def body(q, sh, a, b, z1, axles, col, dk, shut_, band='chk', z0=.60, rear=True):
    """몸통. shut_ = [(시작, 끝, 아래 높이, '119' 여부)]"""
    W = CW - .04; pts = [(a, z0), (a, z1), (b, z1), (b, z0)]
    ar = sorted(axles, reverse=True); P = [(a, z1), (b, z1), (b, z0)]
    if ar: r0, r1 = ar[-1] - .74, ar[0] + .74; P += [(r1, z0), (r1 - .10, 1.0), (r1 - .36, 1.22), (r0 + .36, 1.22), (r0 + .10, 1.0), (r0, z0)]
    P += [(a, z0)]; sh.prism(P, -W / 2, W / 2, col); q.box((a + b) / 2, 0, .62, b - a, 1.1, .3, 'blk'); q.box((a + b) / 2, 0, z1 + .012, b - a - .1, W - .14, .03, 'tread')
    n = int((b - a) / .16); [q.box(a + (i + .5) * (b - a) / n, (.0), z1 + .03, .02, W - .3, .008, 'galvd') for i in range(n)]; T = []
    for s in (-1, 1):
        y = s * W / 2
        for u0, u1, zb, t in shut_:
            zt = z1 - .38; q.box((u0 + u1) / 2, y + s * .004, (zb + zt) / 2, u1 - u0 + .07, .03, zt - zb + .07, dk); n = int((zt - zb) / .055); [q.box((u0 + u1) / 2, y + s * .018, zb + (i + .5) * (zt - zb) / n, u1 - u0, .022, (zt - zb) / n * .80, 'shu') for i in range(n)]; q.box((u0 + u1) / 2, y + s * .032, zb + .06, (u1 - u0) * .5, .025, .03, 'blk')
            if t: T.append((s, (u0 + u1) / 2, y + s * .036, (zb + zt) / 2 + .03, min(1.05, (zt - zb) * 1.12, (u1 - u0) * .5)))
        if band == 'chk': chk(q, a + .03, b - .03, y + s * .006, z1 - .30, .13, 2)
        x = a + .2
        while x < b - .3:      # 아래 수납문 · 옆 표시등
            w_ = min(.95, b - .1 - x)
            if not any(x - .8 < k < x + w_ + .8 for k in axles) and w_ > .4: q.box(x + w_ / 2, y + s * .004, z0 + .14, w_, .02, .012, dk); q.box(x + w_, y + s * .004, z0 + .22, .012, .02, .34, dk); q.box(x + w_ - .14, y + s * .012, z0 + .28, .10, .02, .05, 'chr'); q.box(x + .1, y + s * .010, z0 + .06, .12, .02, .05, 'amb')
            x += 1.0
        q.box((a + b) / 2, y + s * .002, z0 + .02, b - a, .03, .035, 'refs2' if 'refs2' in M else 'whiteP')
        for k in axles: wheelT(q, k, s, True)
        if ar: [arch(q, k, s, 'fend', .10) for k in axles]
        q.tube((a + .15, y - s * .08, z1 + .22), (b - .15, y - s * .08, z1 + .22), .02, 'chr', 8); m_ = max(3, int((b - a) / .9)); [q.tube((a + .15 + (b - a - .3) * i / m_, y - s * .08, z1), (a + .15 + (b - a - .3) * i / m_, y - s * .08, z1 + .22), .015, 'chr', 6) for i in range(m_ + 1)]
        q.box(b + .02, s * 1.03, 1.42, .06, .20, .50, 'blk'); q.box(b + .055, s * 1.03, 1.54, .02, .16, .20, 'redP'); q.box(b + .055, s * 1.03, 1.32, .02, .16, .18, 'amb')
    if rear:
        q.box(b + .015, 0, 1.52, .03, 1.62, z1 - 1.30, dk); zt = z1 - .22; n = int((zt - 1.0) / .06); [q.box(b + .03, 0, 1.0 + (i + .5) * (zt - 1.0) / n, .025, 1.52, .046, 'shu') for i in range(n)]
        h = .26; k = 12; w_ = W / k; q.box(b + .008, 0, .70 + h / 2, .016, W, h, 'redP')
        for i in range(k):      # 뒤 사선 띠
            sg = 1 if i < k / 2 else -1; y0 = -W / 2 + i * w_; q.raw([(b + .02, y0 + max(0, 0) , .70), (b + .02, y0 + w_, .70), (b + .02, min(W / 2, max(-W / 2, y0 + w_ + sg * .16)), .70 + h), (b + .02, min(W / 2, max(-W / 2, y0 + sg * .16)), .70 + h)], [(0, 1, 2, 3)], 'yelP' if i % 2 else 'redP')
        q.box(b + .12, 0, .55, .24, W - .06, .13, 'tread'); [q.tube((b + .07, s * .84, 1.05), (b + .07, s * .84, z1 + .1), .02, 'chr', 8) for s in (-1, 1)]
    return T
def legs(q, xs, ext, col, W=CW):
    """세로 기둥형 아우트리거(레퍼런스 고가 · 굴절): 검은 가로 보 + 도색 기둥 + 은색 다리 + 받침판"""
    for x in xs:
        for s in (-1, 1): Y = s * (W / 2 + ext - .14); q.box(x, s * (W / 2 + ext - .1) / 2, .98, .24, W / 2 + ext - .1, .22, 'blk'); q.box(x, Y, 1.20, .27, .25, 1.30, col); q.box(x, Y, 1.87, .22, .20, .06, 'blk'); q.tube((x, Y, .10), (x, Y, .60), .075, 'chr', 16); q.tube((x, Y, .05), (x, Y, .12), .24, 'fend', 20, .12); q.box(x, Y, .02, .62, .62, .06, 'wood'); q.box(x, Y + s * .128, 1.62, .16, .01, .20, 'whiteP'); [q.box(x, Y + s * .128, .70 + .10 * i, .27, .012, .10, 'yelP' if i % 2 else 'redP') for i in range(4)]
def deckT(q, x, z, yaw, big=1.0):
    """회전대 · 세움 지지대 · 조작대"""
    q.tube((x, 0, z), (x, 0, z + .12), .98 * big, 'blk', 44); q.tube((x, 0, z + .12), (x, 0, z + .26), .86 * big, 'boomW', 44); [q.tube((x + .90 * big * math.cos(t), .90 * big * math.sin(t), z + .12), (x + .90 * big * math.cos(t), .90 * big * math.sin(t), z + .15), .03, 'chr', 6) for t in (2 * math.pi * i / 22 for i in range(22))]
    q.T = Matrix.Translation((x, 0, z + .26)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z')
    for s in (-1, 1): q.prism([(-.80, 0), (.60, 0), (.30, .42), (.02, 1.08), (-.36, 1.08), (-.66, .55)], s * .54 - .06, s * .54 + .06, 'boomW'); q.tube((-.17, s * .46, .90), (-.17, s * .66, .90), .15, 'boomW', 20); q.tube((-.17, s * .66, .90), (-.17, s * .69, .90), .09, 'chr', 16); q.tube((.25, s * .46, .22), (.25, s * .66, .22), .09, 'chr', 14)
    q.box(-.86, -.15, .42, .55, .75, .74, 'boomW'); [q.box(-1.14, -.15, .20 + .09 * i, .02, .6, .035, 'galvd') for i in range(6)]
    q.box(-.05, .98, .06, .95, .62, .07, 'tread'); q.box(.34, .98, .55, .16, .5, .32, 'fend', (0, 28, 0)); q.box(.30, .98, .70, .10, .36, .02, 'scr'); q.box(-.24, .98, .38, .36, .36, .08, 'blk'); q.box(-.42, .98, .64, .08, .36, .46, 'blk'); [q.tube((a_, 1.27, .06), (a_, 1.27, .95), .016, 'chr', 6) for a_ in (-.48, .0, .40)]; q.tube((-.48, 1.27, .95), (.40, 1.27, .95), .018, 'chr', 6); q.T = Matrix.Identity(4)
def lad(q, L, w, h, m='boomW'):
    """상자 난간 사다리 한 단: 굵은 아래 보 · 위 난간 · 빗살 · 디딤대"""
    n = max(4, int(L / .72))
    for s in (-1, 1):
        q.box(L / 2, s * w / 2, 0, L, .075, .15, m); q.box(L / 2, s * w / 2, h, L, .06, .075, m)
        for i in range(n): a, b, c = L * i / n, L * (i + .5) / n, L * (i + 1) / n; q.tube((a, s * w / 2, .05), (b, s * w / 2, h), .024, m, 8, cap=False); q.tube((b, s * w / 2, h), (c, s * w / 2, .05), .024, m, 8, cap=False)
    [q.tube((L * (i + .5) / (n * 2), -w / 2, .04), (L * (i + .5) / (n * 2), w / 2, .04), .022, 'chr', 8, cap=False) for i in range(n * 2)]; [q.box(x, 0, -.05, .10, w + .10, .07, m) for x in (.1, L / 2, L - .1)]
def gun(q, x=0, y=0, z=0):
    """방수포: 받침 · 두 갈래 관 · 붉은 관창"""
    q.tube((x, y, z), (x, y, z + .16), .075, 'chr', 14); q.ball(x, y, z + .22, .11, 'redP', n=16, k=9); q.pipe([(x - .02, y - .11, z + .22), (x + .05, y - .16, z + .30), (x + .22, y - .11, z + .34), (x + .34, y, z + .36)], .042, 'chr'); q.pipe([(x - .02, y + .11, z + .22), (x + .05, y + .16, z + .30), (x + .22, y + .11, z + .34), (x + .34, y, z + .36)], .042, 'chr'); q.tube((x + .32, y, z + .36), (x + .66, y, z + .40), .058, 'chr', 14, .05); q.tube((x + .64, y, z + .40), (x + .86, y, z + .425), .07, 'redP', 16, .095); q.tube((x + .86, y, z + .425), (x + .93, y, z + .433), .10, 'blk', 16)
def bskt(q, a=1.05, b=2.0):
    q.box(a / 2, 0, .04, a, b, .08, 'tread'); q.box(a / 2, 0, .30, a + .02, b + .02, .06, 'boomW')
    for z in (.62, 1.08): [q.tube((0, s * b / 2, z), (a, s * b / 2, z), .026, 'boomW', 8) for s in (-1, 1)]; [q.tube((x, -b / 2, z), (x, b / 2, z), .026, 'boomW', 8) for x in (0, a)]
    [q.tube((x, y, .04), (x, y, 1.08), .028, 'boomW', 8) for x in (0, a) for y in (-b / 2, -b / 6, b / 6, b / 2)]; n = 10
    for i in range(n): [q.box(a + .035, -b / 2 + (i + .5) * b / n, .10 + .10 * j, .02, b / n, .10, 'yelP' if (i + j) % 2 else 'redP') for j in range(2)]
    q.box(a + .03, .36, .62, .02, .72, .40, 'whiteP'); q.box(.22, -b / 2 + .25, .85, .22, .34, .4, 'fend'); gun(q, a - .10, -.45, 1.02); [q.tube((a + .02, s * (b / 2 - .08), 1.08), (a + .10, s * (b / 2 - .08), 1.12), .06, 'lbw', 10) for s in (-1, 1)]
def fin_(q, sh, T, nm, extra=()):
    o = [put(q.mesh(nm + 'd', .010, 2)), put(sh.mesh(nm + 's', .055, 4, smooth=50))]
    for s, x, y, z, k in T: o.append(text('119', x, y, z, k, M['redP'], (90, 0, 0 if s < 0 else 180), .28, .012))
    for x, y, z, k, rot, m in extra: o.append(text('119', x, y, z, k, M[m], rot, .28, .012))
    return join(o, nm)
def piston(q, a, b, r=.11): m = a.lerp(b, .55); q.tube(a, m, r, 'boomW', 16); q.tube(m, b, r * .62, 'chr', 14); q.tube(m - (b - a).normalized() * .05, m, r * 1.15, 'blk', 16)
def aerialT(yaw=112, el=61, ext=(9.6, 8.2, 7.6, 6.8), out=(0, 6.2, 5.6, 5.0)):
    q, sh = MB(), MB(); cabT(q, sh, -6.7, 2.35); T = body(q, sh, -3.95, 6.7, 2.16, (3.1, 4.45), 'orB', 'orD', ((-3.72, -2.35, .78, 0), (-2.10, -.72, .78, 0), (-.45, 2.05, 1.02, 1), (2.45, 5.15, 1.36, 0), (5.42, 6.52, .78, 0))); q.box(-4.16, 0, 1.4, .36, 2.0, 1.5, 'fend'); legs(q, (-4.15, .0 + 2.22, 6.35), 1.6, 'orB') if 0 else legs(q, (-4.15, 6.0), 1.6, 'orB'); tx = 4.2; deckT(q, tx, 2.2, yaw)
    q.box(-2.9, 0, 2.45, .16, 1.3, .55, 'boomW'); q.box(-2.9, 0, 2.75, .4, 1.5, .08, 'boomW'); q.box(-1.2, .62, 2.36, 1.6, .7, .34, 'tread'); q.box(-1.2, -.62, 2.36, 1.6, .7, .34, 'tread')
    B = boomT(tx, 0, 3.38, yaw, el); x = -1.2; ws = (1.06, .90, .75, .61); hs = (.66, .56, .47, .39)
    for i, (L, o) in enumerate(zip(ext, out)): x += o; q.T = B @ Matrix.Translation((x, 0, .085 * i)); lad(q, L, ws[i], hs[i])
    X = x + ext[-1]; tip = B @ Vector((X, 0, .25)); q.T = Matrix.Identity(4); piv = Matrix.Translation((tx, 0, 2.70)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); [piston(q, piv @ Vector((.55, s * .36, 0)), B @ Vector((3.0, s * .36, -.06)), .12) for s in (-1, 1)]
    q.pipe([B @ Vector((-.9, .0, -.13)), B @ Vector((X * .97, 0, .12))], .055, 'chr'); [q.box(*(B @ Vector((x_, .62, .3))), .3, .1, .3, 'fend') for x_ in (0.2,)]; bz = Matrix.Translation(tip) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz @ Matrix.Translation((.05, 0, -.55)); bskt(q); q.T = Matrix.Identity(4); return fin_(q, sh, T, 'aerial', ((6.785, 0, 1.52, .62, (90, 0, 90), 'redP'),)), bz @ Vector((1.95, -.45, .90))
def miniT(yaw=88, el=48):
    q, sh = MB(), MB(); cabT(q, sh, -4.0, 2.1, 'rdB', 'wht', True, 2.62); T = []; W = CW - .04; body(q, sh, -1.82, 4.0, 1.92, (2.35,), 'rdB', 'rdD', (), None); sh.box(-.35, 0, 2.12, 2.9, W - .1, .46, 'rdB'); q.box(-.35, 0, 2.38, 2.86, W - .16, .06, 'tread'); [q.box(-.35, s * .55, 2.45, 2.7, .75, .10, 'shu') for s in (-1, 1)]; q.tube((-1.6, .9, 2.4), (-1.6, .9, 2.95), .025, 'chr', 8); q.box(-1.6, .9, 3.02, .12, .26, .20, 'lbw')
    for s in (-1, 1):
        y = s * W / 2; q.box(1.09, y + s * .004, 1.46, 5.8, .02, .34, 'whiteP'); [q.box(1.09, y + s * .005, z, 5.8, .02, .025, 'whiteP') for z in (1.24, 1.68)]; [q.box(x, y + s * .012, 1.35, .014, .02, 1.05, 'rdD') for x in (-1.0, -.1, .8, 1.55)]; [q.box(x, y + s * .02, 1.16, .16, .03, .05, 'chr') for x in (-1.2, -.3, .6)]; T.append((s, .28, y + s * .022, 1.46, .56)); [q.box(-1.6 + i * .5, y + s * .01, .64, .22, .02, .05, 'redP' if i % 2 else 'whiteP') for i in range(6)]
    legs(q, (-1.45, 3.45), 1.0, 'rdB'); tx = 2.9; deckT(q, tx, 1.94, yaw, .8); B = boomT(tx, 0, 3.05, yaw, el); x = -.9
    for i, (L, o) in enumerate(((6.0, 0), (5.4, 3.9), (4.8, 3.6))): x += o; q.T = B @ Matrix.Translation((x, 0, .075 * i)); lad(q, L, .82 - .13 * i, .48 - .07 * i)
    q.T = Matrix.Identity(4); tip = B @ Vector((x + 4.8, 0, .1)); piv = Matrix.Translation((tx, 0, 2.45)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); [piston(q, piv @ Vector((.45, s * .28, 0)), B @ Vector((2.2, s * .28, -.05)), .085) for s in (-1, 1)]; q.pipe([B @ Vector((-.6, 0, -.1)), B @ Vector((x + 4.6, 0, .02))], .045, 'chr'); bz = Matrix.Translation(tip) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz; gun(q); q.T = Matrix.Identity(4); return fin_(q, sh, T, 'mini', ((4.075, 0, 1.42, .42, (90, 0, 90), 'redP'),)), bz @ Vector((.96, 0, .44))
def knuckT(yaw=-62, a1=68, a2=-18):
    q, sh = MB(), MB(); cabT(q, sh, -5.75, 2.35); T = body(q, sh, -3.05, 5.75, 2.16, (2.5, 3.85), 'orB', 'orD', ((-2.62, -1.30, .78, 0), (-1.02, 1.55, 1.02, 1), (1.85, 4.45, 1.36, 0), (4.72, 5.55, .78, 0))); legs(q, (-3.2, 5.1), 1.5, 'orB'); tx = 3.4; deckT(q, tx, 2.2, yaw); B = boomT(tx, 0, 3.35, yaw, a1); L1, L2 = 9.5, 8.6
    def arm(T4, L, w, h): q.T = T4; q.box(L / 2, 0, 0, L - .2, w, h, 'boomW'); [q.box(x, 0, 0, .10, w + .05, h + .05, 'boomW') for x in (.5, L * .5, L - .5)]; [(q.tube((x, -w * .72, 0), (x, w * .72, 0), h * .68, 'boomW', 28), q.tube((x, -w * .78, 0), (x, w * .78, 0), h * .30, 'chr', 20)) for x in (0, L)]; q.pipe([(.3, w * .72, h * .3), (L - .3, w * .72, h * .3)], .05, 'chr'); q.pipe([(.4, -w * .66, h * .1), (L - .4, -w * .66, h * .1)], .025, 'blk'); q.T = Matrix.Identity(4)
    arm(B, L1, .52, .60); e = B @ Vector((L1, 0, 0)); B2 = boomT(*e, yaw, a2); arm(B2, L2, .40, .46); t = B2 @ Vector((L2, 0, 0)); piv = Matrix.Translation((tx, 0, 2.70)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); piston(q, piv @ Vector((.6, 0, 0)), B @ Vector((3.2, 0, -.30)), .15); piston(q, B @ Vector((L1 - 2.8, 0, -.32)), B2 @ Vector((1.8, 0, -.24)), .11)
    bz = Matrix.Translation(t) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz @ Matrix.Translation((.20, 0, -.5)); bskt(q, 1.0, 1.7); q.T = Matrix.Identity(4); return fin_(q, sh, T, 'knuckle', ((5.835, 0, 1.52, .62, (90, 0, 90), 'redP'),)), bz @ Vector((2.05, -.45, .95))
def towerT(yaw=-151, els=(72, 34, 2, -22), Ls=(8.6, 7.6, 6.0, 4.0)):
    """무인방수차: 빨강 4축 · 운전실 바로 뒤 회전대 · 꺾이는 흰 붐 네 마디 + 송수관, 바스켓 없음"""
    q, sh = MB(), MB(); x0 = -6.0; cabT(q, sh, x0, 1.95, 'rdB', None, False); W = CW - .04; T = []; a, b = -3.0, 6.0; [wheelT(q, k, s, k > 0) for k in (-2.75, 2.55, 3.95) for s in (-1, 1)]; [arch(q, k, s, 'fend', .3) for k in (-2.75, 2.55, 3.95) for s in (-1, 1)]
    q.box(1.0, 0, .80, 9.9, 1.0, .36, 'blk'); sh.box(-3.0, 0, 1.52, 2.0, W, .56, 'rdB'); sh.prism([(-2.0, 1.28), (-2.0, 1.86), (4.6, 1.60), (4.6, 1.28)], -W / 2, W / 2, 'rdB'); sh.box(5.35, 0, 1.50, 1.30, W, 1.62, 'rdB'); q.box(1.2, 0, 1.76, 6.6, 1.3, .06, 'tread')
    for s in (-1, 1):
        y = s * W / 2; T.append((s, -.35, y + s * .02, 1.55, .66)); q.box(1.7, y + s * .006, 1.24, 6.0, .03, .06, 'chr'); [q.box(-.9 + i * .45, y + s * .012, 1.31, .22, .02, .05, 'redP' if i % 2 else 'whiteP') for i in range(12)]; q.box(-1.0, y - s * .22, .82, 1.35, .42, .48, 'fend'); [q.box(-1.0, y - s * .02, z, 1.5, .05, .07, 'chr') for z in (.62, 1.06)]; q.box(.75, y - s * .14, .86, 1.15, .30, .60, 'rdB'); q.box(.75, y + s * .015, 1.0, .14, .03, .05, 'chr'); q.box(5.35, y + s * .008, 1.62, .72, .03, 1.02, 'shu'); [q.box(5.35, y + s * .02, 1.18 + i * .08, .68, .02, .02, 'galvd') for i in range(12)]; [q.box(-3.6 + i * .5, y + s * .012, 1.60, .16, .02, .10, 'chr') for i in range(3)]
        q.box(6.02, s * 1.0, 1.35, .05, .2, .4, 'redP')
    q.box(6.1, 0, .6, .2, W - .1, .14, 'tread'); legs(q, (-3.95, 5.0), 1.1, 'rdB'); tx = -3.0; deckT(q, tx, 1.82, yaw, 1.0); P = Vector((tx, 0, 2.98)); ws = (.46, .38, .30, .22); hs = (.62, .50, .38, .28); ln_ = []
    for i, (e, L) in enumerate(zip(els, Ls)):
        B = boomT(*P, yaw, e); q.T = B; w_, h_ = ws[i], hs[i]; q.prism([(0, -h_ / 2), (0, h_ / 2), (L, h_ * .36), (L, -h_ * .36)], -w_ / 2, w_ / 2, 'boomW'); [q.box(L * t, 0, 0, .08, w_ + .06, h_ + .04, 'boomW') for t in (.12, .5, .88)]; [(q.tube((x_, -w_ * .8, 0), (x_, w_ * .8, 0), h_ * .56, 'boomW', 24), q.tube((x_, -w_ * .86, 0), (x_, w_ * .86, 0), h_ * .25, 'chr', 16)) for x_ in (0, L)]; q.pipe([(.25, w_ * .95, h_ * .30), (L - .25, w_ * .95, h_ * .30)], .062, 'boomW'); [q.tube((L * t, w_ * .95, h_ * .30), (L * t + .08, w_ * .95, h_ * .30), .085, 'chr', 14) for t in (.2, .5, .8)]; q.T = Matrix.Identity(4); N_ = B @ Vector((L, 0, 0)); piston(q, B @ Vector((L * .60, 0, -h_ * .55)), B @ Vector((L * .93, 0, -h_ * .5)), .07); P = N_
    piv = Matrix.Translation((tx, 0, 2.35)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); piston(q, piv @ Vector((.6, 0, 0)), boomT(tx, 0, 2.98, yaw, els[0]) @ Vector((2.8, 0, -.30)), .14); bz = Matrix.Translation(P) @ Matrix.Rotation(math.radians(yaw), 4, 'Z'); q.T = bz; gun(q, .05, 0, -.05); q.box(.05, .24, .25, .22, .12, .12, 'fend'); q.T = Matrix.Identity(4); return fin_(q, sh, [], 'tower', [(x_, y_, z_, k_, (90, 0, 0 if s_ < 0 else 180), 'whiteP') for s_, x_, y_, z_, k_ in T]), bz @ Vector((1.0, 0, .40))
def tankT():
    q, sh = MB(), MB(); cabT(q, sh, -5.0, 2.35); W = CW - .04; a, b = -2.5, 5.0; T = body(q, sh, a, b, 1.98, (2.1, 3.45), 'orB', 'orD', ((-2.32, -1.42, .78, 0), (-1.32, -.42, .78, 0), (-.12, 3.9, 1.08, 1)), 'chk'); T = [(s, .85, y, z, .5) for s, x, y, z, k in T]
    n = 14; pr = [(-W / 2 + .02, 1.94)] + [(-math.cos(math.pi * i / n) * (W / 2 - .02) * (1 if i in (0, n) else 1), 1.96 + .86 * math.sin(math.pi * i / n) ** .55) for i in range(n + 1)] + [(W / 2 - .02, 1.94)]; sh.raw([(x, y, z) for x in (a, b - .05) for y, z in pr], [tuple(range(len(pr))), tuple(range(2 * len(pr) - 1, len(pr) - 1, -1))] + [(i, len(pr) + i, len(pr) + i + 1, i + 1) for i in range(len(pr) - 1)], 'orB')
    q.box(1.2, 0, 2.84, 6.6, 1.05, .05, 'tread'); [(q.tube((x, 0, 2.86), (x, 0, 2.95), .34, 'chr', 28), q.tube((x, 0, 2.95), (x, 0, 2.98), .28, 'tread', 24)) for x in (-1.0, 3.2)]; q.box(1.1, 0, 2.95, .62, .32, .16, 'redP'); [q.tube((-2.1, s * .60, 3.08), (4.6, s * .60, 3.08), .02, 'chr', 8) for s in (-1, 1)]; [q.tube((-2.1 + i * 6.7 / 8, s * .60, 2.84), (-2.1 + i * 6.7 / 8, s * .60, 3.08), .016, 'chr', 6) for i in range(9) for s in (-1, 1)]; [q.tube((5.06, y, .8), (5.06, y, 3.0), .022, 'chr', 8) for y in (.55, .90)]; [q.tube((5.06, .55, z), (5.06, .90, z), .016, 'chr', 6) for z in (1.0, 1.3, 1.6, 1.9, 2.2, 2.5, 2.8)]
    return fin_(q, sh, T, 'tank', ((5.075, -.18, 1.52, .55, (90, 0, 90), 'redP'),))
def lineup():
    tmats(); L = [(tankT(), -21), (aerialT(180, 9, out=(0, 1.6, 1.4, 1.2))[0], -7), (miniT(180, 24)[0], 5), (knuckT(180, 18, -8)[0], 15.5), (towerT(0, (12, 6, 0, -6))[0], 28)]
    k = os.environ.get('ONE'); 
    if k: put(L[int(k)][0], 0, 0, 0, 0); return (-10.5, -12.5, 6.2), (-.6, 0, 1.9), 34
    [put(m, x, 0, 0, 58) for m, x in L]; return (3, -48, 17), (3, 0, 2), 30
