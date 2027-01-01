"""13쪽 배경(2027-01-01 사용자 요청 「거시적 시점으로 … 지금 그림들을 잘 풀어서」): 위에서 내려다본 공장 현장 하나에 주요행동지표 다섯 장면을 모두 놓고 불 · 연기 · 물줄기 · 경광등 · 젖은 바닥 빛만 8초 되풀이.
  python macro13.py plate | still | <몇째> <갈래 수>   → z13/o/, 자리만 밝히는 덮개 = spot()"""
import sys, os, cv2, math, numpy as np
cv2.setNumThreads(1); S = '/tmp/claude-0/s/181949613437/scratchpad/z13/'; F = np.float32; W, H, FPS = 1920, 1080, 30; NF = 240; TP = 6.2832; w8 = TP / 8; Y, X = np.mgrid[0:H, 0:W].astype(F); bl = lambda m, s: cv2.GaussianBlur(F(m), (0, 0), s)
BX = {'c6': (1340, 0, 1900, 420), 't': (1440, 320, 1920, 960), 'c1': (1020, 320, 1500, 680), 'c2': (700, 470, 1084, 758), 'c3': (1140, 680, 1620, 1040)}; UP = 2.5      # 확대해도 선명하게 2.5배 바탕
def plate():      # 크게 다시 그린 조각을 제자리에 넣은 2.5배 바탕(plate4.png)과 그 축소판(plate.png)
    a = cv2.resize(F(cv2.imread(S + 'scene1.png')), None, fx=UP, fy=UP, interpolation=cv2.INTER_LANCZOS4); a = np.clip(a + (a - cv2.GaussianBlur(a, (0, 0), 1.6)) * .5, 0, 255); q = lambda v: int(round(v * UP))
    for k, b_ in BX.items():
        if not os.path.exists(S + k + '/out.png'): print('없음', k); continue
        x0, y0, x1, y1 = map(q, b_); w, h = x1 - x0, y1 - y0; c = F(cv2.resize(cv2.imread(S + k + '/out.png'), (w, h), interpolation=cv2.INTER_AREA)); b = a[y0:y1, x0:x1].copy(); g = lambda z: cv2.cvtColor(np.uint8(z), cv2.COLOR_BGR2GRAY); M = np.eye(2, 3, dtype=F)
        try: _, M = cv2.findTransformECC(g(b), g(c), M, cv2.MOTION_AFFINE, (3, 60, 1e-5), None, 9); c = cv2.warpAffine(c, M, (w, h), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        except cv2.error: print(k, '맞춤 실패')
        print(k, np.round(M[:, 2], 2).tolist()); lo = lambda z: cv2.GaussianBlur(z, (0, 0), 70); c = c + (lo(b) - lo(c)) * .8; m = np.zeros((h, w), F); m[34:-34, 34:-34] = 1
        if b_[1] == 0: m[:34] = m[34]
        if b_[2] == 1920: m[:, -34:] = m[:, -35:-34]
        if k == 'c1': m[q(497 - 320):, q(1425 - 1020):] = 0      # 물탱크차는 이 조각에서 뺀다(문의 119 첫 글자가 지워졌다)
        if k == 't': m[34:-34, 11:] = 1      # 예전 거울이 비치지 않게 왼쪽 끝까지
        m = cv2.GaussianBlur(m, (0, 0), 5 if k == 't' else 14)
        if k == 'c3': z = np.ones((h, w), F); cv2.fillPoly(z, [np.int32([(q(u - 1140), q(v - 680)) for u, v in ((1430, 600), (1630, 600), (1630, 768), (1601, 768), (1596, 752), (1564, 705), (1438, 680))])], 0.); m *= cv2.GaussianBlur(z, (0, 0), 1.5)      # 천막 지붕 위쪽(물탱크차 앞바퀴 · 범퍼)은 덮지 않는다
        m = m[..., None]; a[y0:y1, x0:x1] = b * (1 - m) + np.clip(c, 0, 255) * m
    cv2.imwrite(S + 'plate4.png', a, [16, 1]); cv2.imwrite(S + 'plate.png', cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA))
def reg(Ps, b): m = np.zeros((H, W), F); [cv2.fillPoly(m, [np.int32(P)], 1.) for P in Ps]; return bl(m, b) if b else m
box = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]; rs = np.random.RandomState(5)
def tile(s):
    n = np.zeros((H, W), F)
    for o in range(3):
        for (a, b), q in zip(rs.randint(-3, 4, (12, 2)), rs.rand(12) * TP): n += np.sin(TP * (a * X + b * Y) / (s / (o + 1)) + q) / (o + 1) / (1 + abs(a) + abs(b))
    return n / n.std()
class Live:
    def __init__(s, I):
        s.I = I; B, G, R = I[..., 0], I[..., 1], I[..., 2]; hot = np.clip((R - B - 70) / 60, 0, 1) * np.clip((R - 150) / 50, 0, 1); s.N1, s.N2 = tile(240), tile(240)
        fr = reg([[(1345, 190), (1400, 110), (1580, 60), (1730, 15), (1800, 20), (1760, 110), (1690, 195), (1560, 196), (1480, 186)], box(1112, 194, 1202, 228), box(1250, 192, 1370, 228), box(1424, 194, 1512, 228), box(1548, 194, 1672, 228), box(1738, 190, 1876, 228)], 4); s.MF = np.clip(fr * np.clip(bl(hot, 4) * 2, 0, 1), 0, 1); s.top = np.clip((196 - Y) / 30, 0, 1)
        dk = np.clip((105 - (R + G + B) / 3) / 40, 0, 1); s.MS = np.clip(bl(dk, 8) * 1.6, 0, 1) * reg([[(1450, 90), (1500, -20), (1930, -20), (1930, 130), (1800, 150), (1740, 120), (1640, 60), (1520, 110)]], 10) * (1 - s.MF)
        warm = bl(np.clip((R - B - 12) / 60, 0, 1), 3) + bl(np.clip((R - G - 40) / 60, 0, 1), 3) * .5; gr = reg([[(600, 440), (1060, 462), (1360, 470), (1520, 505), (1930, 470), (1930, 850), (1700, 850), (1560, 1090), (600, 1090)]], 6)
        body = reg([box(745, 480, 1030, 685), box(725, 655, 1060, 770), box(1150, 470, 1290, 705), box(1140, 650, 1610, 1060), box(1440, 480, 1900, 725), box(1400, 342, 1815, 505), box(1640, 715, 1870, 940), box(1060, 330, 1275, 495), box(1330, 360, 1470, 490)], 8); s.MR = np.clip(warm, 0, 1) * gr * (1 - body)
        f2 = bl(np.clip((G - 80) / 60, 0, 1) * np.clip((R - 190) / 40, 0, 1), .8)[..., None]; s.IF = I * f2 + F([12, 40, 130]) * (1 - f2)
        (x0, y0), (x1, y1) = (1349, 383), (1262, 327); d = np.hypot(x1 - x0, y1 - y0); s.d = ((x1 - x0) / d, (y1 - y0) / d); U = (X - x0) * s.d[0] + (Y - y0) * s.d[1]; V = -(X - x0) * s.d[1] + (Y - y0) * s.d[0]; s.MJ = np.clip(U / 6, 0, 1) * np.clip((d + 12 - U) / 24, 0, 1) * np.clip(1.2 - np.abs(V) / (3 + .25 * np.maximum(U, 0)), 0, 1)
        s.L = [(1572, 374, 27, 9, 0, 12), (1530, 518, 28, 7, 2.2, -9)]
    def flow(s, src, m, vx, vy, n, t, jt=0, a=0, b=0):
        o = 0
        for q in (0, .5): p = (t * n / 8 + q) % 1; d = p - .5; o = o + (1 - abs(2 * p - 1)) * cv2.remap(src, F(X - m * (vx * d + jt * a)), F(Y - m * (vy * d + jt * b)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return o
    def __call__(s, t):
        t %= 8; ro = lambda n, v: np.roll(n, -int(round(v * t)) % 240, 0); a, b = ro(s.N1, 210), ro(s.N2, 150); o = s.I.copy(); q = s.flow(s.I, s.MS, 34, -52, 3, t, 5, a * .2, b * .2); o += (q - o) * s.MS[..., None]
        q = s.flow(s.IF, s.MF * (.35 + .65 * s.top), 14, -34, 11, t, 2.6, a, b * .6); fl = 1 + .13 * np.sin(w8 * 9 * t + X / 110) * np.sin(w8 * 5 * t + 1) + .08 * a * s.MF; o += (q * fl[..., None] - o) * s.MF[..., None]; g = .5 + .5 * math.sin(w8 * 9 * t) * math.sin(w8 * 5 * t + 1)
        for x, y, r, k in ((1600, 150, 210, .22), (1210, 370, 190, .15)): o += o * (np.exp(-((X - x) ** 2 + (Y - y) ** 2) / r ** 2) * k * (g - .35))[..., None] * F([.25, .75, 1.5])
        o *= (1 + s.MR * (.13 * np.sin(w8 * 10 * t + X / 60 + b) + .09 * ro(s.N1, 60)))[..., None]; q = s.flow(o, s.MJ, s.d[0] * 30, s.d[1] * 30, 20, t, .6, a, b); o += (q - o) * s.MJ[..., None]
        for x, y, rx, ry, ph, n in s.L: k = max(0, math.sin(w8 * n * t + ph)) ** 1.5; d = ((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2; o += ((np.exp(-d) * .9 + .20 * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (70 ** 2))) * k)[..., None] * F((60, 60, 255))
        for i, (x, y, v, ph) in enumerate(s.sp): u = (t * v / 8 + ph) % 1; e = math.sin(math.pi * u) ** .7; px, py = x + 60 * u + 9 * math.sin(TP * (u * 2 + ph)), y - 150 * u; o[max(0, int(py) - 5):int(py) + 6, int(px) - 5:int(px) + 6] += (np.exp(-((X - px) ** 2 + (Y - py) ** 2)[max(0, int(py) - 5):int(py) + 6, int(px) - 5:int(px) + 6] / 1.7) * e)[..., None] * F([60, 150, 255])      # 불티
        return np.uint8(np.clip(o, 0, 255))
    sp = [(1400 + rs.rand() * 300, 90 + rs.rand() * 90, rs.randint(2, 5), rs.rand()) for _ in range(26)]
SP = {1: (1210, 590, 105, 130), 2: (1260, 418, 225, 95), 3: (1665, 640, 240, 300), 4: (1375, 865, 250, 210), 5: (890, 625, 185, 165)}      # 지표마다 밝히는 자리: 가운데 · 반너비 · 반높이
CX, CY = 1310, 560      # 확대했을 때 대상이 놓이는 화면 자리(왼쪽은 글 판)
CAM = {0: (1310, 560, 1.), 1: (1215, 560, 2.35), 2: (1262, 400, 2.15), 3: (1640, 640, 1.52), 4: (1375, 850, 1.95), 5: (893, 610, 2.2)}; CAM[6] = CAM[0]
def view(c):      # (가운데 x, y, 배율) → 그림 안에서 벗어나지 않게 자른 왼쪽 위 자리와 배율
    x, y, z = c; return min(max(x - CX / z, 0), W - W / z), min(max(y - CY / z, 0), H - H / z), z
ss = lambda u: u * u * u * (u * (6 * u - 15) + 10); E = lambda t, a, b: float(ss(min(1, max(0, (t - a) / (b - a)))))
OUT, IN = .95, 1.15      # 물러나는 시간 · 들어가는 시간
def cam(k, t):      # k 번째 지표로 가는 길: 앞 자리에서 물러났다가(현장 전체가 다시 보이고) 새 자리로 들어간다
    mix = lambda a, b, u: (lambda z: (lambda s: (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, z))((1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]) if abs(a[2] - b[2]) > 1e-3 else u))(math.exp(math.log(a[2]) * (1 - u) + math.log(b[2]) * u)); V = lambda i: view(CAM[i]); wide = view((1310, 560, 1.0))
    if k == 0: return mix(view((1310, 560, 1.07)), V(0), E(t, 0, 2.2))
    if k == 1: return mix(V(0), V(1), E(t, 0, IN + .1))
    if k == 6: return mix(V(5), V(0), E(t, 0, 1.3))
    return mix(V(k - 1), wide, E(t, 0, OUT)) if t < OUT else mix(wide, V(k), E(t, OUT, OUT + IN))
LEAD = {0: 2.3, 1: 1.6, 6: 1.6}; lead = lambda k: LEAD.get(k, 2.4)
def dim(k):      # 그 자리만 남기고 어둡게 · 둘레에 얇은 빛
    x, y, a, b = SP[k]; d = (np.abs((X - x) / a) ** 2.6 + np.abs((Y - y) / b) ** 2.6) ** (1 / 2.6); al = np.clip((d - .98) / .42, 0, 1); al = al * al * (3 - 2 * al)
    if k == 3: al = 1 - reg([[(1330, 345), (1930, 330), (1930, 960), (1650, 965), (1622, 765), (1598, 752), (1564, 704), (1425, 676), (1430, 505), (1330, 490)]], 16)      # 천막은 어둡게 두고 차 · 수관 · 소화전만
    if k == 1: al = np.maximum(al, reg([[(1135, 722), (1381, 664), (1625, 722), (1625, 1090), (1135, 1090)]], 7))      # 아래 천막은 어둡게
    return al * .66
def drone(k, t):      # 드론답게: 날아가는 동안 진행 쪽으로 기울고(요 · 피치), 도착하면 아주 작게 떠서 흔들린다(8초 주기라 되풀이 이음이 없다). 그림 좌표 → 화면 좌표 3×3
    x, y, z = cam(k, t); T_ = lead(k); f = lambda a, b: math.sin(math.pi * min(1, max(0, (t - a) / (b - a)))) ** 2; sg = 1 if CAM[k][0] >= CAM[max(0, k - 1)][0] else -1
    if k in (0, 6): e_ = 1.9 if k == 0 else 1.45; yaw, pit = -.9 * f(0, e_) * sg, .00005 * f(0, e_)
    elif k == 1: yaw, pit = 1.7 * f(0, IN + .1) * sg, -.00010 * f(0, IN + .1)
    else: yaw, pit = (-1.1 * f(0, OUT) + 1.9 * f(OUT, OUT + IN)) * sg, .00008 * f(0, OUT) - .00011 * f(OUT, OUT + IN)
    g = (t - T_) % 8; on = E(t, T_ - .5, T_) if k else E(t, 1.6, T_); hv = on * (.45 + .55 * min(1, (z - 1) / .5)); hx, hy, hz = 5.5 * math.sin(w8 * g) * hv, 4.5 * math.sin(w8 * 2 * g + .7) * hv, 1 + .006 * hv * (1 + math.sin(w8 * g - 1.2)); hx -= 0; z2 = hz * (1 + abs(yaw) * .020 + abs(pit) * 620)
    a = math.radians(yaw); c, s = math.cos(a) * z2, math.sin(a) * z2; A = np.float64([[z, 0, -x * z], [0, z, -y * z], [0, 0, 1]]); R = np.float64([[c, -s, W / 2 - c * W / 2 + s * H / 2 + hx], [s, c, H / 2 - s * W / 2 - c * H / 2 + hy], [0, 0, 1]]); C = np.float64([[1, 0, W / 2], [0, 1, H / 2], [0, 0, 1]]); P = np.float64([[1, 0, 0], [0, 1, 0], [0, pit, 1]]); return C @ P @ np.linalg.inv(C) @ R @ A
def clip(k, n, st={}):
    if not st: st['P'] = cv2.imread(S + 'plate4.png'); st['p'] = F(cv2.imread(S + 'plate.png')); st['D'] = {i: dim(i) for i in SP}
    t = n / FPS; lt = (t - lead(k)) % 8; L = F(cv2.imread(S + f'o/{int(round(lt * FPS)) % NF:04d}.png')); z = cam(k, t)[2]; m = drone(k, t); up = np.diag([1 / UP, 1 / UP, 1.]); BR = cv2.BORDER_REFLECT_101
    if 'B' not in st: st['B'] = cv2.GaussianBlur(st['P'], (0, 0), .8); st['C'] = cv2.resize(st['P'], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    if z < 1.45: o = F(cv2.warpPerspective(st['C'], m @ np.diag([2 / UP, 2 / UP, 1.]), (W, H), flags=cv2.INTER_CUBIC, borderMode=BR))
    else: o = F(cv2.warpPerspective(st['P'] if z > 1.85 else st['B'], m @ up, (W, H), flags=cv2.INTER_CUBIC, borderMode=BR))
    o += cv2.warpPerspective(L - st['p'], m, (W, H), flags=cv2.INTER_LINEAR, borderMode=BR)
    q = [(drone(k, t + d) @ np.float64([(x_ + W / 2 / z) for x_ in cam(k, t)[:1]] + [cam(k, t)[1] + H / 2 / z, 1])) for d in (-.008, .008)]; q = [(v[:2] / v[2]) for v in q]; v_ = np.hypot(*(q[1] - q[0])); dz = abs(cam(k, t + .008)[2] - cam(k, max(0, t - .008))[2]) / z
    if v_ + dz * 500 > 5:      # 빠르게 날 때만 카메라 흐림(다섯 번 겹침)
        for d in (-.007, -.0035, .0035, .007): o += F(cv2.warpPerspective(st['C'], drone(k, max(0, t + d)) @ np.diag([2 / UP, 2 / UP, 1.]), (W, H), flags=cv2.INTER_LINEAR, borderMode=BR)) + cv2.warpPerspective(L - st['p'], m, (W, H), flags=cv2.INTER_LINEAR, borderMode=BR)
        o /= 5
    e = np.zeros((H, W), F)
    if 1 <= k <= 5: e = e + st['D'][k] * E(t, lead(k) - .75, lead(k))
    if 2 <= k <= 6: e = e + st['D'][k - 1] * (1 - E(t, 0, .6))
    if e.max() > 0: e = cv2.warpPerspective(e, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]; o = o * (1 - e) + F([29, 14, 9]) * e
    return np.uint8(np.clip(o, 0, 255))
def at(k, X_, Y_): x, y, z = view(CAM[k]); return round((X_ - x) * z), round((Y_ - y) * z)      # 그림 속 자리 → 그 지표 화면 속 자리(교안 이름표용)
if __name__ == '__main__':
    os.makedirs(S + 'o', exist_ok=True); A = sys.argv
    if A[1] == 'plate': plate()
    elif A[1] == 'live':      # live <몇째> <갈래 수>
        L = Live(F(cv2.imread(S + 'plate.png'))); a, b = int(A[2]), int(A[3])
        for n in range(a, NF, b): cv2.imwrite(S + f'o/{n:04d}.png', L(n / FPS), [16, 1])
    elif A[1] == 'still': q = [cv2.resize(clip(*map(int, s.split(':'))), (940, 529), interpolation=cv2.INTER_AREA) for s in A[2:]]; q += [q[0] * 0] * (len(q) % 2); cv2.imwrite(S + '../out/k.jpg', np.vstack([np.hstack(q[i:i + 2]) for i in range(0, len(q), 2)]), [1, 92])
    elif A[1] == 'clip':      # clip <번호> … : 영상까지 바로 묶는다
        import subprocess
        for k in map(int, A[2:]):
            N = int(round((lead(k) + 8) * FPS)); f = S + f'../med/command-v-macro{k}-c'; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'medium', '-crf', '22', '-maxrate', '2800k', '-bufsize', '5600k', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f + '.mp4'], stdin=subprocess.PIPE)
            for n in range(N):
                o = clip(k, n); p.stdin.write(o.tobytes())
                if n == 0: cv2.imwrite(f + '.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 86])
            p.stdin.close(); print(k, N, 'ffmpeg', p.wait())
