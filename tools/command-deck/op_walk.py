"""걸음 시험: 배치도 위에서 사람이 길을 따라 걷는다. 걸음 단계는 시간이 아니라 '나아간 거리'로 정해 디딘 발이 미끄러지지 않는다.
  python op_walk.py <걸음 이름> <길 이름> <나올 mp4> [배경]   걸음 그림은 op3/guide_<이름>0/1.png(마네킹) 또는 op3/<이름>0/1/out.png"""
import os, sys, math, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import op_plan as P
S = P.SC; STEP = np.array([.175, .113, .042, .024, .05, .07, .083, .126] * 2); CYC = STEP.sum(); CUM = np.r_[0, np.cumsum(STEP)]
def cells(n):
    o = [None] * 16
    for h in (0, 1):
        f = S + f'{n}{h}/out.png'; f = f if os.path.exists(f) else S + f'guide_{n}{h}.png'; a = cv2.imread(f); hh, ww = a.shape[:2]
        for i in range(8):
            q = a[i // 4 * hh // 2:(i // 4 + 1) * hh // 2, i % 4 * ww // 4:(i % 4 + 1) * ww // 4].astype(np.float32); b, g, r = cv2.split(q); m = np.clip(1 - (np.minimum(b, r) - g - 60) / 120, 0, 1); q = np.dstack([q, m * 255]); q[..., :3] *= m[..., None]; o[i * 2 + h] = q
    ys = [np.nonzero((q[..., 3] > 128).any(1))[0] for q in o]; tall = np.median([y[-1] - y[0] for y in ys]); out = []
    for q, y in zip(o, ys):
        m = q[..., 3] > 128; top = m[y[0]:y[0] + int(tall * .4)]; x = np.nonzero(top)[1].mean(); out.append((q, x, y[-1], tall))
    return out
def smooth(P_, n=80):
    P_ = [tuple(2 * a - b for a, b in zip(P_[0], P_[1]))] + list(P_) + [tuple(2 * a - b for a, b in zip(P_[-1], P_[-2]))]; Q = []
    for i in range(1, len(P_) - 2):
        for j in range(n): t = j / n; a, b, c, d = P_[i - 1:i + 3]; Q.append([.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)])
    Q = np.array(Q + [list(P_[-2])]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; return Q, L
def dist(t, L, v=1.25, a=.9):      # 서서히 출발하고 서서히 멈춘다(m)
    ta = v / a; da = v * ta / 2; T = 2 * ta + (L - 2 * da) / v
    return (a * t * t / 2 if t < ta else da + v * (t - ta) if t < T - ta else L - a * max(0, T - t) ** 2 / 2), T
def put(f, q, x, y, u, v, h=1.8):
    s = h * P.size(u, v) / q[3]; X, Y = P.pr(u, v); M = np.float32([[s, 0, X - q[1] * s], [0, s, Y - q[2] * s]]); r = cv2.warpAffine(cv2.GaussianBlur(q[0], (0, 0), max(.01, .4 / s)), M, (f.shape[1], f.shape[0]), flags=cv2.INTER_LINEAR); f *= 1 - r[..., 3:] / 255; f += r[..., :3]
if __name__ == '__main__':
    n, path, out = sys.argv[1:4]; C = cells(n); Q, L = smooth(P.PATH[path]); bg = cv2.imread(sys.argv[4] if len(sys.argv) > 4 else S + 'plan_walk.png').astype(np.float32); bg = cv2.resize(bg, (P.W, P.H)); T = dist(0, L[-1])[1]; FPS = 25; p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1082x936 -r {FPS} -i - -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart {out}'.split(), stdin=subprocess.PIPE)
    from shapely.geometry import Point, Polygon; bad = 0; mn = 9
    for i in range(int((T + 1.2) * FPS)):
        d, _ = dist(min(i / FPS, T), L[-1]); u, v = (np.interp(d, L, Q[:, k]) for k in (0, 1)); mn = min(mn, *(Polygon(q).distance(Point(u, v)) for q, *_ in P.CAR.values())); k = int(np.searchsorted(CUM, d % CYC, 'right') - 1) % 16; f = bg.copy(); x, y = P.pr(u, v); m = P.size(u, v); sh = np.zeros(f.shape[:2], np.float32); cv2.ellipse(sh, (int(x), int(y)), (int(.38 * m), int(.1 * m)), 0, 0, 360, .45, -1); f *= 1 - cv2.GaussianBlur(sh, (0, 0), .05 * m)[..., None]; put(f, C[k], 0, 0, u, v); p.stdin.write(f[:, :1082].clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print(path, '%.1f초 · %.1f m · 차와 가장 가까울 때 %.2f m' % (T, L[-1], mn))
