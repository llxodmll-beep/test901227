"""15쪽 바닥 좌표(m): x 오른쪽, z 카메라에서 먼 쪽. 눈높이 3.2 · 지평선 322 · 초점 1400(1664×936 화면).
사람의 발이 차 바닥 자리에 들어가면 멈춘다(차를 뚫고 나오는 장면이 만들어지지 않게)."""
import math
F_, X0, HZ, EYE = 1400., 962., 322., 3.2
scr = lambda x, z: (X0 + F_ * x / z, HZ + F_ * EYE / z)
gnd = lambda px, py: ((px - X0) * EYE / (py - HZ), F_ * EYE / (py - HZ))
BOX = {}      # 이름 → 바닥 네 꼭짓점(m)
def block(n, *P): BOX[n] = [gnd(*p) for p in P]
def inside(P, x, z):
    c = False
    for i in range(len(P)):
        (a, b), (d, e) = P[i], P[i - 1]
        if (b > z) != (e > z) and x < (d - a) * (z - b) / (e - b) + a: c = not c
    return c
def dist(P, x, z):
    m = 9e9
    for i in range(len(P)):
        (a, b), (c, d) = P[i - 1], P[i]; k = max(0, min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2))); m = min(m, math.hypot(a + (c - a) * k - x, b + (d - b) * k - z))
    return m
def check(who, x, z, r=.24, skip=()):
    for n, P in BOX.items():
        if n not in skip and (inside(P, x, z) or dist(P, x, z) < r): raise SystemExit(f'{who} 이(가) {n} 자리와 겹침: ({x:.2f}, {z:.2f})')
class Path:      # 꺾인 길을 둥글게 이어 거리(m)로 자리를 찾는다
    def __init__(s, *P, who='', skip=(), r=.24):
        n = 60; Q = []; pad = [tuple(2 * a - b for a, b in zip(P[0], P[1]))] + list(P) + [tuple(2 * a - b for a, b in zip(P[-1], P[-2]))]
        for i in range(1, len(pad) - 2):
            for j in range(n):
                t = j / n; a, b, c, d = pad[i - 1:i + 3]; Q.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
        Q.append(P[-1]); s.Q = Q; s.L = [0]
        for a, b in zip(Q, Q[1:]): s.L.append(s.L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        s.len = s.L[-1]
        for q in Q: check(who, *q, r=r, skip=skip)
    def at(s, d):
        d = min(max(d, 0), s.len); i = 0
        while i < len(s.L) - 2 and s.L[i + 1] < d: i += 1
        k = (d - s.L[i]) / max(1e-6, s.L[i + 1] - s.L[i]); a, b = s.Q[i], s.Q[i + 1]; return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
