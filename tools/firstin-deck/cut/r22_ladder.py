# 41쪽 클릭 2(2026-12-26 사용자 요청): RIT 구조대원 2명이 접은 복식사다리를 함께 메고 뛰어와 → 벽에 세우고 → 한 명은 밑을 잡고 한 명은 줄을 당겨 윗단을 뽑아 올린 뒤 → 현장지휘관 옆으로 가 임무대기
#   python3 tools/firstin-deck/cut/r22_ladder.py [장번호…] → firstin-s-rit-ladder.webp(한 번) · 장번호를 주면 그 장만 시험 그림으로
import sys, os, types, math
ARGS = sys.argv[1:]; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); rd = lambda n: open(os.path.join(D, n), encoding='utf-8').read()
SV = lambda s: s.replace('firstin-s-re-d.png', 'firstin-s-re-d3.png').replace('s-rescue-back-cd.png', 's-rescue-back-ed3.png').replace('r16_cmdr.nomark(', '(')      # 은색 용기 · 레퍼런스 헬멧 원본(r23_helmet.py)
for n in ('r8_gait', 'r17_talk'): m = types.ModuleType(n); m.__file__ = os.path.join(D, n + '.py'); sys.argv = ['x']; exec(compile(SV(rd(n + '.py')), m.__file__, 'exec'), m.__dict__); sys.modules[n] = m
import r17_talk as t17, r8_gait
from r17_talk import *
BX, BY, BW, BH, S = 540, 290, 480, 520, 1.45      # 화면 좌표의 네모(1920×1080) · 배율
MS = 40; KS, KB = .525, .262      # 옆모습 · 뒷모습 크기(키 155px)
def put(o, L, k, ax, ay, x, y, sq=1):      # L 의 점(ax, ay)을 화면 (x, y)에
    z = k * S; m = np.float32([[z * sq, 0, (x - BX) * S - ax * z * sq], [0, z, (y - BY) * S - ay * z]]); L = cv2.GaussianBlur(L, (0, 0), max(.01, .42 / z - .3)) if z < .85 else L
    return over(o, cv2.warpAffine(L, m, (int(BW * S), int(BH * S)), flags=cv2.INTER_LINEAR).clip(0, 255))
def strip(P, talk=None):
    a = r8_gait.build('re', 'firstin-s-re-d3.png', False, talk, None if talk else P); F = np.array(r8_gait.FEET); w = 213; h = a.shape[0]; fr = []
    for i in range(a.shape[1] // w):
        s = np.zeros((h + 12, w, 4), np.float32); sh = np.zeros((h + 12, w), np.float32); cv2.ellipse(sh, (112, h - 4), (78, 11), 0, 0, 360, .45, -1); sh = cv2.GaussianBlur(sh, (0, 0), 6); s[..., :3] = np.float32([26, 10, 8]) * sh[..., None]; s[..., 3] = sh * 255; t = np.zeros_like(s); t[:h] = pre(a[:, i * w:(i + 1) * w, [2, 1, 0, 3]].copy()); fr.append(over(s, t))
    x = [0.0]
    for i in range(1, len(F)): j = 0 if F[i][1] + F[i - 1][1] > F[i][3] + F[i - 1][3] else 1; x.append(x[-1] + max(0, F[i][2 * j] - F[i - 1][2 * j]))
    return fr, np.array(x) * KS
def smooth(x, n0=0): v = np.diff(x, prepend=0); v[0] = v[1]; v = np.convolve(np.pad(v, 3, 'edge'), np.ones(7) / 7, 'valid'); return np.cumsum(v)
def runin(ph0):      # 뛰어 들어와 걸음을 늦추고 선다
    P, ph = [], ph0
    for i in range(44): P.append((ph, 1, 0)); ph += MS / 470
    for i in range(16): u = E((i + 1) / 16); ph += MS / (470 + 480 * u); P.append((ph, 1 - u, 0))
    end = math.ceil(ph * 2) / 2 + .02
    for i in range(8): u = E((i + 1) / 8); P.append((ph + (end - ph) * u, 0, u))
    f, x = strip(P); x = smooth(x); return f, x - x[-1]
def walk(n, ph0=.02):      # 서 있다가 걸어가 선다(n = 걷는 장)
    P, ph = [], ph0
    for i in range(6): P.append((ph0, 0, 1 - E((i + 1) / 6)))
    for i in range(n): ph += MS / (900 - 120 * math.sin(math.pi * i / n)); P.append((ph, 0, 0))
    end = math.ceil(ph * 2) / 2 + .02
    for i in range(8): u = E((i + 1) / 8); P.append((ph + (end - ph) * u, 0, u))
    f, x = strip(P); return f, smooth(x)
def curve(P, a): return np.interp(a, np.linspace(0, 1, len(P)), P)
# ── 사다리 ──
L0 = pre(cv2.imread(RM + 'firstin-s-ladder.png', -1)); LS = .448; CUT = 283; FT = (78, 684)      # 윗단이 아랫단에 물리는 줄 · 두 발 가운데
UPR = L0.copy(); UPR[CUT:] = 0; LOW = L0.copy(); LOW[:CUT - 8] = 0
NS = [q * np.clip((q[..., 3:] - 150) / 60, 0, 1) for q in (UPR, LOW)]      # 벽 그림자를 뺀 판(메고 오거나 세우는 동안)
AX = np.float32([(1060 - 1005) / 533, -1]); AX /= np.linalg.norm(AX)      # 원래 그림의 기운 쪽
def ladder(o, x, y, ang, ext, sq=1, wall=0):      # 발 자리(x, y) · 기울기(도, 90 = 곧게) · 뽑힌 정도 0~1
    z = LS * S; a0 = math.degrees(math.atan2(-AX[1], AX[0])); r = math.radians(ang - a0); c, s = math.cos(r), math.sin(r)
    B = np.float32([[c, s], [-s, c]]) @ (np.eye(2, dtype=np.float32) + (sq - 1) * np.outer([-AX[1], AX[0]], [-AX[1], AX[0]]).astype(np.float32)) * z
    for L, d in ((NS[0] * (1 - wall) + UPR * wall, (1 - ext) * 205), (NS[1] * (1 - wall) + LOW * wall, 0)):
        p = np.float32(FT) + AX * d; t = np.float32([(x - BX) * S, (y - BY) * S]) - B @ p; m = np.float32([[B[0, 0], B[0, 1], t[0]], [B[1, 0], B[1, 1], t[1]]]); o = over(o, cv2.warpAffine(cv2.GaussianBlur(L, (0, 0), .55), m, (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR).clip(0, 255))
    return o
R = duskarm(Act(cv2.imread(RM + 'iso/s-rescue-back-ed3.png', -1), True))
dep = lambda y: float(np.interp(y, [660, 778], [.87, 1]))      # 건물 쪽으로 갈수록 조금 작게
back = lambda o, x, y, sq=1, flip=False, **q: put(o, R.frame(**q)[:, ::-1] if flip else R.frame(**q), KB * dep(y), R.W - 162 - PL if flip else 162 + PL, 600 + PT, x, y, sq)
side = lambda o, f, x, y, right, sq=1: put(o, f[:, ::-1] if right else f, KS * dep(y), 110 if right else 103, 333, x, y, sq)
# ── 짜임(초) ──
A1, B1 = (902, 676), (790, 706)      # 뛰어와 서는 자리: 앞사람 · 뒷사람
B2 = (990, 738); A3, B3 = (814, 778), (870, 766)      # 줄 당기는 자리 · 지휘관 옆 임무대기 자리
BASE = (944, 634); LEAN = 81.4
fa, xa = runin(.1); fb, xb = runin(.55); n1 = len(fa); T1 = .25 + n1 * MS / 1000; T2 = T1 + 1.35; T3 = T2 + .95; T4 = T3 + 2.4; T5 = T4 + .35      # 멈춤 · 다 세움 · 당기기 시작 · 다 뽑음 · 걷기 시작
hold = [strip(None, [g])[0][0] for g in ((20, 55, 0), (40, 78, 2), (54, 92, 4))]; rest = strip(None, [(-33, 16, 0)])[0][0]
fw, xw = walk(26); fv, xv = walk(26, .52); fu, xu = walk(18, .02); fr2, _ = walk(12, .3); NW = len(fw)
way = lambda x0: (lambda x: np.interp(x, [-420, -150, 0], [40, 20, 0]))(x0)      # 길을 따라 비스듬히(왼쪽일수록 아래)
def base():      # 빈 판
    return np.zeros((int(BH * S), int(BW * S), 4), np.float32)
def turn(t, a, b):      # 0.22초 돌아서기: a → b
    u = t / .22; return (a, 1 - .32 * min(1, u * 2)) if u < .5 else (b, .70 + .30 * min(1, u * 2 - 1))
def scene(t):
    o = base(); i = int((t - .25) * 1000 / MS)
    if t < .25: return o
    if t < T1:      # 메고 뛰어오기
        i = min(i, n1 - 1); ax, bx = A1[0] + xa[i], B1[0] + xb[i]; ay, by = A1[1] + way(xa[i]) , B1[1] + way(xb[i]) * .8
        bob = 1.6 * math.sin(i * MS / 470 * 4 * math.pi); o = side(o, fa[i], ax, ay, True); o = side(o, fb[i], bx, by, True)
        fx_, fy_, gx_, gy_ = ax + 24, ay - 112 * dep(ay) + bob, bx - 12, by - 112 * dep(by) - bob; return ladder(o, fx_, fy_, math.degrees(math.atan2(fy_ - gy_, gx_ - fx_)) % 360, 0, .62)
    u = (t - T1) / (T2 - T1)
    if t < T2:      # 발을 바닥에 대고 일으켜 세우기
        d = E(u / .5); e = E(u ** 1.15); s0 = (A1[0] + 24, A1[1] - 112 * dep(A1[1])); a0 = math.degrees(math.atan2(s0[1] - (B1[1] - 112 * dep(B1[1])), B1[0] - 12 - s0[0])) % 360
        x, y = s0[0] + (BASE[0] - s0[0]) * d, s0[1] + (BASE[1] - s0[1]) * d; k = min(NW - 1, int(u * len(fu))); bx = B1[0] + (872 - B1[0]) * xu[min(k, len(xu) - 1)] / xu[-1]
        o = ladder(o, x, y, a0 + (LEAN - a0) * e + 1.2 * math.sin(math.pi * min(1, max(0, (u - .85) / .15))), 0, .62 + .38 * e, e ** 6); o = side(o, hold[min(2, int(u * 5))], A1[0], A1[1], True); return side(o, fu[min(k, len(fu) - 1)], bx, B1[1] + 4 * u, True)
    pulls = [(0, .5), (.55, 1.05), (1.1, 1.6), (1.65, 2.2)]; q = t - T3; ext = 0; up = 0
    for j, (a, b) in enumerate(pulls):
        w = max(0, min(1, (q - a) / (b - a))); g = E((w - .35) / .65); ext += g / 4
        if a <= q < b + .05: up = 100 + 52 * E(w / .32) if w < .32 else 152 - 62 * g
    if t >= T4: up = max(0, 90 * (1 - E((t - T4) / .25)))
    lad = lambda o: ladder(o, BASE[0], BASE[1], LEAN + (.35 * math.sin(q * 11) if 0 < q < 2.2 else 0), ext, 1, 1)
    if t < T3:      # 앞으로 돌아 나와 사다리 앞에 선다
        v = (t - T2) / .95; w = E(v / .8); x, y = 872 + (B2[0] - 872) * w, B1[1] + 4 + (B2[1] - B1[1] - 4) * math.sin(w * math.pi / 2); o = side(lad(o), hold[2], A1[0], A1[1], True)
        if v < .8: return side(o, fr2[min(len(fr2) - 1, int(v / .8 * len(fr2)))], x, y, True)
        f, z = turn((v - .8) / .2 * .22, 0, 1); return side(o, rest, x, y, True, z) if f == 0 else back(o, x, y, z, flip=True, up=100 * E((v - .9) / .1))
    if t < T5: return back(side(lad(o), hold[2] if t < T4 else hold[1] if t < T4 + .12 else hold[0] if t < T4 + .24 else rest, A1[0], A1[1], True), *B2, flip=True, up=up, tip=5 * min(1, up / 90), head=1.5)
    o = lad(o); L = []      # 지휘관 옆으로 걸어가 건물을 보고 선다
    for (x0, y0), (x1, y1), f, xs, d, was in ((A1, A3, fw, xw, 0, 'side'), (B2, B3, fv, xv, .35, 'back')):
        s = t - T5 - d; n = len(f)
        if s < 0: L.append((y0, lambda o, x0=x0, y0=y0, was=was: back(o, x0, y0, flip=True) if was == 'back' else side(o, rest, x0, y0, True))); continue
        if s < .22: g, z = turn(s, 0, 1); L.append((y0, lambda o, g=g, z=z, x0=x0, y0=y0, was=was: (back(o, x0, y0, z, True) if was == 'back' else side(o, rest, x0, y0, True, z)) if g == 0 else side(o, rest, x0, y0, False, z))); continue
        i = int((s - .22) * 1000 / MS)
        if i < n: w = xs[i] / xs[-1]; x, y = x0 + (x1 - x0) * w, y0 + (y1 - y0) * w; L.append((y, lambda o, i=i, f=f, x=x, y=y: side(o, f[i], x, y, False))); continue
        s2 = s - .22 - n * MS / 1000
        if s2 < .22: g, z = turn(s2, 0, 1); L.append((y1, lambda o, g=g, z=z, x1=x1, y1=y1: side(o, rest, x1, y1, False, z) if g == 0 else back(o, x1, y1, z))); continue
        L.append((y1, lambda o, x1=x1, y1=y1, s2=s2, d=d: back(o, x1, y1, tip=4 * math.sin(min(1, s2 / .9) * math.pi) , head=(2 if d else -2) * math.sin(min(1, s2 / 1.6) * 2 * math.pi))))
    for y, g in sorted(L, key=lambda q_: q_[0]): o = g(o)
    return o
END = T5 + .35 + .44 + NW * MS / 1000 + 1.7; N_ = int(END * 1000 / MS) + 1
if __name__ == '__main__':
    print('때(초)', dict(멈춤=round(T1, 2), 세움=round(T2, 2), 당김=round(T3, 2), 뽑음=round(T4, 2), 걷기=round(T5, 2), 끝=round(END, 2)), '달린 길', round(-xa[0]), '걸은 길', round(xw[-1]), round(math.dist(A1, A3)), round(math.dist(B2, B3)))
    if ARGS:
        for t in ARGS: cv2.imwrite(os.environ['TO'] + 'r22_%05.2f.png' % float(t), un(scene(float(t))))
        sys.exit()
    from multiprocessing.pool import ThreadPool
    cv2.setNumThreads(1); fr = [un(scene(i * MS / 1000)) for i in range(N_)]
    im = [Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGRA2RGBA)) for f in fr]; n = RM + 'firstin-s-rit-ladder.webp'; im[0].save(n, save_all=True, append_images=im[1:], duration=MS, loop=1, quality=70, method=3, alpha_quality=82); print(im[0].size, len(im), os.path.getsize(n) // 1024, 'KB')
