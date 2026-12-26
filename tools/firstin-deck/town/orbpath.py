"""25쪽 드론 한 바퀴의 비행 길(2026-12-26 다시 짬 — 사용자 요청 「더 부드럽게 · 자연스럽게」). town.py 와 post.py 가 함께 쓴다.
속도가 한 번도 꺾이지 않는다: 방면 앞에서 초당 7도까지 느려졌다가 모서리에서 36도까지 물결처럼 빨라진다. 모서리에서는 조금 멀어지며 떠오른다."""
import math
Q, A_, R0, R1 = 4.2, .68, 1.3, 2.2      # 한 방면에 드는 초 · 빠르기 물결 · 출발/멈춤에 드는 초
TOTAL = 4 * Q + (R0 + R1) / 2
def tau(t):
    f = lambda u: u ** 3 - u ** 4 / 2      # smoothstep 의 적분
    t = max(0, min(TOTAL, t)); a = R0 * f(min(1, t / R0)) + max(0, t - R0); e = max(0, t - (TOTAL - R1)); return a - (e - (R1 * (.5 - f(1 - e / R1))))
def deg(t):
    u = tau(t) / Q; return 90 * (u - A_ * math.sin(2 * math.pi * u) / (2 * math.pi))      # A = 0 · B = 90 · C = 180 · D = 270 · A = 360
def cam(t):
    """드론 자리(x, y, z)와 방위각(라디안). A 앞(-Y)에서 시계 방향으로 B(-X) → C → D"""
    g = deg(t); a = math.radians(-90 - g); k = .5 - .5 * math.cos(math.radians(4 * g)); r = 30.4 + 2.2 * k; return (r * math.cos(a) + .3, r * math.sin(a), 22.6 + 2.2 * k), a
def speed(t): return (deg(t + .02) - deg(t - .02)) / .04
