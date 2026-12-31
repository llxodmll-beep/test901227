"""21쪽 드론의 비행 길: A 앞에서 시계 방향으로 B → C → D → A. 방면 앞에서 느려지고 모서리에서 빨라진다(선착대장 해설집 orbpath.py 와 같은 결)."""
import math
Q, A_, R0, R1, LENS = 4.6, .66, 1.3, 2.2, 27
TOTAL = 4 * Q + (R0 + R1) / 2; N = int(round(TOTAL * 30)) + 12
def tau(t):
    f = lambda u: u ** 3 - u ** 4 / 2; t = max(0, min(TOTAL, t)); a = R0 * f(min(1, t / R0)) + max(0, t - R0); e = max(0, t - (TOTAL - R1)); return a - (e - (R1 * (.5 - f(1 - e / R1))))
def deg(t): u = tau(t) / Q; return 90 * (u - A_ * math.sin(2 * math.pi * u) / (2 * math.pi))
def cam_deg(g):
    """방면마다 거리를 달리한다: 긴 면(A · C)은 멀리, 짧은 면(B · D)은 조금 가까이"""
    a = math.radians(-90 - g); k = .5 - .5 * math.cos(math.radians(2 * g)); c = .5 - .5 * math.cos(math.radians(4 * g)); f = max(0, math.cos(math.radians(g))) ** 2; r = 47 - 3 * k + 3 * c + 5.5 * f; return (r * math.cos(a), r * math.sin(a), 25 + 2.5 * c + 1.5 * f), (0, -2.6 * f, 1.6)
def cam(t): return cam_deg(deg(t))
def zoom(t): u = t / 6.; return (5.6 + .9 * u, 22.4 - 1.0 * u, 5.2 - .4 * u), (10.2, 13.6, 1.35)
def zoomb(t): return (-25.4, -16.5, 5.4), (-25.2, 6, 1.2)      # B방면 골목: 옆 공장과의 사이
def top(t): return (1.5, -3.6, 62), (1.5, -3.0, 0)      # 위에서 본 방면도(북쪽이 위)
def top2(t): return (.8, -6.2, 64), (.8, -5.7, 0)      # 21쪽 첫 화면(전체 화면): 길에 선 차까지 다 보이게
def topw(t): return (0, -13, 118), (0, -12.4, 0)      # 29쪽 구역: 넓게
def side(t): return (150, -13.5, 9), (0, -13.5, 6.2)      # 29쪽 거리: D방면에서 옆으로(왼쪽 = 길 쪽), 긴 렌즈 · 차와 사람 숨김
