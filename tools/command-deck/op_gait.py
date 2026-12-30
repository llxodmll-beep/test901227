"""실제 사람 걸음의 관절 각도(정상 보행 평균값: 엉덩 · 무릎 · 발목)로 뼈대를 만들어 자세 안내 그림을 뽑는다. 안내 그림대로 대원을 그리고, 디딘 발이 땅에 붙어 있도록 나아간 거리도 여기서 구한다.
  python op_gait.py <이름> <방향도> <첫위상(0|.5)>  방향도: 0 = 화면 쪽(카메라로 다가옴), 90 = 화면 오른쪽, 180 = 멀어짐, 270 = 왼쪽"""
import numpy as np, cv2, sys, os
F = np.float64; S = os.environ.get('OPS', '/tmp/claude-0/s/181949613437/scratchpad/op/')
P = np.arange(0, 101, 10) / 100      # 한 걸음 주기 0(발뒤꿈치 닿음)~1, 60%에서 발끝이 떨어진다
HIP = [28, 25, 17, 8, -2, -9, -7, 8, 23, 30, 28]; KNEE = [5, 17, 15, 8, 5, 12, 36, 60, 53, 20, 5]; ANK = [0, -5, 4, 8, 10, 3, -17, -9, 0, 1, 0]
def cyc(T, p):      # 주기적인 부드러운 보간
    T = np.array(T[:-1], F); n = len(T); k = np.fft.rfft(T); f = np.arange(len(k)); w = np.exp(2j * np.pi * f * (p % 1)); r = (k * w).real; r[1:] *= 2; r[-1] /= 2 if n % 2 == 0 else 1; return r.sum() / n
D2 = np.pi / 180; TH, SK, FT, HE = .43, .43, .17, .07      # 허벅지 · 정강이 · 발 길이(m), 키 1.75
def leg(p, hip):      # 옆에서 본 (앞, 위) 좌표. 반환: 엉덩 · 무릎 · 발목 · 뒤꿈치 · 발끝
    h, k, a = cyc(HIP, p) * D2 * .86, cyc(KNEE, p) * D2, cyc(ANK, p) * D2; d = lambda t: np.array([np.sin(t), -np.cos(t)])
    K = hip + TH * d(h); A = K + SK * d(h - k); f = h - k + a; u = np.array([np.cos(f), np.sin(f)]); n = np.array([np.sin(f), -np.cos(f)]); return hip, K, A, A + n * .09 - u * .06, A + n * .09 + u * FT
def pose(p):
    """p = 오른발 위상. 3차원 점(앞 x, 왼쪽 y, 위 z)"""
    J = {}; low = 9
    for s, q, y in (('R', p, -.095), ('L', p + .5, .095)):
        L = leg(q, np.array([0., 0.])); J[s] = [np.array([a[0], y, a[1]]) for a in L]; low = min(low, L[3][1], L[4][1])
    yaw = 5 * D2 * np.cos(2 * np.pi * p); lean = .055; hz = -low
    for s in 'RL': J[s] = [a + np.array([0, 0, hz]) for a in J[s]]
    pel = np.array([0, 0, hz]); ch = pel + np.array([lean * .5, 0, .50]); J['pel'], J['ch'] = pel, ch; J['neck'] = ch + np.array([.012, 0, .05]); J['head'] = ch + np.array([.045, 0, .21])
    for s, y, q in (('R', -.21, p + .5), ('L', .21, p)):      # 팔은 반대쪽 다리와 함께, 작게
        a = (3 + 17 * np.cos(2 * np.pi * (q - .02))) * D2; e = (20 + 9 * np.cos(2 * np.pi * (q - .10))) * D2; sh = ch + np.array([-y * np.sin(yaw) * -1, y, -.02]); E = sh + .29 * np.array([np.sin(a), .10 * np.sign(y), -np.cos(a)]); W = E + .27 * np.array([np.sin(a + e), -.03 * np.sign(y), -np.cos(a + e)]); J['a' + s] = [sh, E, W]
    return J
def advance(n=16):      # 디딘 발(더 낮은 뒤꿈치 · 발끝)이 미끄러지지 않게 한 단계마다 몸이 나아간 거리(m)
    def foot(p, s):
        J = pose(p)[s]; return J[3], J[4]
    m = 40; d = np.zeros(n)
    for i in range(n):
        for j in range(m):
            p0, p1 = (i + j / m) / n, (i + (j + 1) / m) / n; b = min(((foot(p0, s)[k][2], s, k) for s in 'RL' for k in (0, 1))); d[i] += foot(p0, b[1])[b[2]][0] - foot(p1, b[1])[b[2]][0]
    return d
def cam(v, az, el):      # 직교 투영(살짝 내려다봄). az 0 = 카메라로
    a = az * D2; x, y, z = v; # 앞방향 → 화면: az 0 은 화면 앞(가까이), 90 은 오른쪽
    X = x * np.sin(a) + y * np.cos(a); Dn = x * np.cos(a) - y * np.sin(a); e = el * D2; return np.array([X, z * np.cos(e) - Dn * np.sin(e), Dn * np.cos(e) + z * np.sin(e)])
COL = dict(R=(70, 90, 225), L=(215, 130, 60), aR=(120, 150, 250), aL=(245, 185, 120), b=(170, 175, 180), h=(90, 95, 100))
def draw(im, J, cx, gy, sc, az, el, extra=()):
    C = []
    def cap(a, b, r0, r1, c): C.append((a, b, r0, r1, c))
    for s in 'RL':
        h, k, a, he, to = J[s]; cap(h, k, .098, .082, COL[s]); cap(k, a, .080, .062, COL[s]); cap(he + np.array([.02, 0, .045]), to + np.array([-.03, 0, .035]), .050, .042, tuple(int(v * .5) for v in COL[s])); sh, e, w = J['a' + s]; cap(sh, e, .066, .056, COL['a' + s]); cap(e, w, .052, .042, COL['a' + s]); cap(w, w + (w - e) * .22, .048, .044, (60, 60, 60))
    cap(J['pel'] + [0, 0, .02], J['ch'] - [0, 0, .06], .150, .175, COL['b']); cap(J['ch'] + [-.02, -.09, -.04], J['ch'] + [-.02, .09, -.04], .13, .13, COL['b']); cap(J['ch'] + [-.23, 0, .02], J['ch'] + [-.22, 0, -.36], .075, .075, (200, 205, 210)); cap(J['neck'], J['head'], .06, .118, (150, 180, 215)); cap(J['head'] + [0, 0, .05], J['head'] + [-.015, 0, .06], .135, .135, COL['h']); cap(J['head'] + [.10, 0, 0], J['head'] + [.13, 0, 0], .03, .03, (40, 40, 200))
    for e in extra: C.append(e)
    B = []
    for a, b, r0, r1, c in C:
        for t in np.linspace(0, 1, 26): q = cam(np.asarray(a) * (1 - t) + np.asarray(b) * t, az, el); B.append((q[2], q[0], q[1], r0 + (r1 - r0) * t, c))
    B.sort(key=lambda v: v[0]); L = 8
    for d, x, y, r, c in B:
        for m, o in ((.62, 0), (.82, .16), (1., .30)): cv2.circle(im, (int((cx + (x - r * o * .6) * sc) * L), int((gy - (y + r * o * .6) * sc) * L)), int(r * (1 - o) * sc * L), tuple(int(v * m) for v in c), -1, cv2.LINE_AA, 3)
def sheet(az, off, el=13, n=8, step=2):
    im = np.full((1024, 1536, 3), (255, 0, 255), np.uint8); sc = 440 / 1.86
    for i in range(8): draw(im, pose((i * step + off) / 16), 192 + 384 * (i % 4), 482 + 512 * (i // 4), sc, az, el)
    return im
if __name__ == '__main__':
    n, az = sys.argv[1], float(sys.argv[2])
    for o in (0, 1): cv2.imwrite(S + f'guide_{n}{o}.png', sheet(az, o))
    d = advance(); print(n, '한 주기 나아간 거리', round(d.sum(), 2), 'm · 단계마다', np.round(d, 3))
