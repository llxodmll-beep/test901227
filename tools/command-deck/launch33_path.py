"""33쪽 첫 장면: 드론이 이륙장에서 떠올라 눈높이에서 멈췄다가 공장 위로 난다. 6초 비행 + 4초 머무름(되풀이), 24장/초. 자리는 1456 × 1080 그림 좌표."""
import numpy as np, math, json, sys
R, TF, TL = 24, 6., 4.; N = int((TF + TL) * R)
sm = lambda u: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(np.clip(u, 0, 1))
def pos(t):      # (x, y, 1단위 화소, 화면 높이각)
    a = sm((t - .9) / 1.5); x, y, s, el = 545., 790. - 236. * a, 96., 21. - 9. * a; b = sm((t - 2.5) / 3.3); q = (1 - b) ** 2 * np.array((545, 554)) + 2 * b * (1 - b) * np.array((470, 120)) + b * b * np.array((760, 104)) if b > 0 else np.array((x, y))
    k = np.clip((t - 1.8) / 1.2, 0, 1); w = 2 * math.pi * (t - TF) / TL; q = q + k * np.array((5 * math.sin(w), 3.2 * math.sin(2 * w + .6))); return q[0], q[1], s * (1 - b) + 44 * b, el * (1 - b) + -14 * b
def pose(i):
    t = i / R; h = .06; p0, p1, p2 = (np.array(pos(t + d)[:2]) for d in (-h, 0, h)); v = (p2 - p0) / (2 * h); a = (p2 - 2 * p1 + p0) / h ** 2; b = float(sm((t - 2.5) / 3.3)); db = float(sm((t + .2 - 2.5) / 3.3) - sm((t - .2 - 2.5) / 3.3)); t2 = t if t < TF else TF + (t - TF) % TL
    return dict(yaw=math.pi / 2 - .5 * math.sin(math.pi * b), lean=[float(np.clip(v[0] / 900 + a[0] / 2600, -.3, .3)), float(.9 * db)], spin=float(1.13 * i if i < 20 else 1.13 * 20 + (i - 20) * math.pi * 2 * 17 / 96), el=pos(t)[3])
if __name__ == '__main__': json.dump([pose(i) for i in range(N)], open(sys.argv[1], 'w')); print(N, [tuple(round(float(v)) for v in pos(t)) for t in (0, 1.5, 2.5, 4, 5, 6, 8)])
