"""15쪽(2027-01-01 사용자 요청 「지휘대장이 차에서 내려서 걸어올때 자연스럽게 보는 방향 걸어오는 방향도」): 정면을 보고 걷던 사람을 지우고, 차문 옆에서 선착대장 쪽으로 곧장 걸어와 마주 서는 걸음으로 바꾼다.
  python uv_walk.py clean  → 사람 · 이름표 없는 바탕(w15/cleanW.png)   |   cut → 걸음 32단계(w15/cmdwalk.npz)   |   still <장…>"""
import cv2, numpy as np, sys, os, math
cv2.setNumThreads(2); R = '/tmp/claude-0/s/181949613437/scratchpad/'; S = R + 'w15/'; F = np.float32; W, H = 1920, 1080; rd = lambda i: cv2.imread(R + f'usr/fr/{i + 1:04d}.jpg')
TR = {834: (1900, 600, 2100, 1080), 838: (1690, 540, 1940, 1080), 842: (1400, 440, 1620, 880), 846: (1270, 430, 1460, 790), 850: (1225, 435, 1405, 745), 862: (1235, 440, 1360, 740), 880: (1185, 435, 1345, 750), 900: (1145, 435, 1310, 775), 920: (1080, 435, 1255, 810), 940: (1020, 435, 1215, 865), 960: (955, 445, 1195, 940), 986: (900, 445, 1105, 1030)}      # 원래 사람이 있는 자리
LB = {862: (1120, 330, 1400, 440), 900: (1110, 325, 1370, 440), 920: (1070, 322, 1300, 440), 940: (1025, 322, 1270, 440), 960: (965, 318, 1195, 440), 986: (930, 330, 1150, 445)}
at = lambda D, i: [float(np.interp(i, list(D), [v[k] for v in D.values()])) for k in range(4)]
def mask(i, pad=14, full=0):
    m = np.zeros((H, W), np.uint8); x0, y0, x1, y1 = at(TR, i); cv2.rectangle(m, (int(x0 - 45), int(y0 - pad)), (int(x1 + 60), int(y1 + 60 + pad)), 255, -1); cv2.rectangle(m, (int(x0 - 30), int(y1)), (int(x1 + 45), H), 255, -1) if full else 0
    if i >= 858: x0, y0, x1, y1 = at(LB, i); x0 -= 55; cv2.rectangle(m, (int(x0), int(y0)), (int(x1), int(y1)), 255, -1)
    return m
Z = np.load(S + 'hW.npz') if os.path.exists(S + 'hW.npz') else None; HW = lambda i: Z['H'][int(np.where(Z['i'] == i)[0][0])]
def clean():
    A, B = [], []
    for i in list(range(848, 984, 5)):
        h = np.linalg.inv(HW(i)); A.append(cv2.warpPerspective(rd(i), h, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)); ok = cv2.warpPerspective(255 - mask(i), h, (W, H), flags=cv2.INTER_NEAREST); B.append(ok > 127)
    A, B = np.array(A), np.array(B); n = B.sum(0); print('낱장', len(A), '가려지지 않은 장이 가장 적은 곳', n.min()); o = np.zeros((H, W, 3), F)
    for y in range(0, H, 90): q = np.ma.masked_array(A[:, y:y + 90].astype(F), np.repeat(~B[:, y:y + 90, :, None], 3, 3)); o[y:y + 90] = np.ma.median(q, 0).filled(0)
    cv2.imwrite(S + 'cleanW.png', o); cv2.imwrite(S + 'cleanN.png', np.uint8(n * 8))
CW_, CH_, BY = 560, 940, 900
def cut(f):      # 분홍 바탕의 네 사람을 떼어 머리 · 몸통 가운데와 발바닥 줄에 맞춘다
    a = F(cv2.imread(f)); b, g, r = a[..., 0].copy(), a[..., 1], a[..., 2].copy(); mn = np.minimum(r, b) - g; al = cv2.GaussianBlur(cv2.erode(1 - np.clip((mn - 40) / 130, 0, 1), np.ones((3, 3))), (0, 0), .7); sp = np.maximum(mn, 0) * (mn > 12); k = (1 - al > .02) | (cv2.erode(F(al), np.ones((5, 5))) < .98); a[..., 0] -= sp * k; a[..., 2] -= sp * .6 * k
    n, L, st, _ = cv2.connectedComponentsWithStats(np.uint8(al > .5)); I = sorted([i for i in range(1, n) if st[i][4] > 12000], key=lambda i: st[i][0]); assert len(I) == 4, (f, len(I)); o = []
    for i in I:
        x, y, w, h = st[i][:4]; q = cv2.dilate(np.uint8(L == i), np.ones((7, 7))); hd = L[y:y + int(h * .13), x:x + w] == i; tr = L[y + int(h * .26):y + int(h * .42), x:x + w] == i; cx = x + .5 * np.average(np.arange(w), weights=hd.sum(0)) + .5 * np.average(np.arange(w), weights=tr.sum(0)); m = (al * q)[..., None]
        o.append((cv2.warpAffine(np.dstack([np.clip(a, 0, 255) * m, 255 * m]), np.float64([[1, 0, CW_ / 2 - cx], [0, 1, BY - (y + h)]]), (CW_, CH_), flags=cv2.INTER_CUBIC).clip(0, 255), h))
    return o
def mid(a, b, n):
    g = lambda q: np.uint8(np.clip(cv2.cvtColor(q[..., :3] + (255 - q[..., 3:]) * .5, cv2.COLOR_BGR2GRAY), 0, 255)); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); f, r = d.calc(g(a), g(b), None), d.calc(g(b), g(a), None); Y, X = np.mgrid[0:CH_, 0:CW_].astype(F); o = []
    for j in range(1, n): t = j / n; p = cv2.remap(a, X - t * f[..., 0], Y - t * f[..., 1], 1); q = cv2.remap(b, X - (1 - t) * r[..., 0], Y - (1 - t) * r[..., 1], 1); e = np.clip((t - .5) * 2.2 + .5, 0, 1); o.append(p * (1 - e) + q * e)
    return o
def sprites(src, out):
    G = {k: cut(src(k)) for k in ('00', '01', '10', '11')}; h = np.median([q[1] for v in G.values() for q in v]); P = [None] * 16
    for k, v in G.items():
        z = h / np.median([q[1] for q in v])
        for c in range(4): P[(int(k[1]) * 4 + c) * 2 + int(k[0])] = cv2.warpAffine(v[c][0], np.float64([[z, 0, CW_ / 2 * (1 - z)], [0, z, BY * (1 - z)]]), (CW_, CH_), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC).clip(0, 255)
    T = [float(np.where(q[..., 3].max(1) > 128)[0][0]) for q in P]; U = [np.mean([T[(i + d) % 16] for d in (-2, -1, 0, 1, 2)]) for i in range(16)]      # 머리 높이가 튀지 않게
    P = [cv2.warpAffine(q, np.float64([[1, 0, 0], [0, (BY - b) / (BY - a), BY * (1 - (BY - b) / (BY - a))]]), (CW_, CH_)) for q, a, b in zip(P, T, U)]; Q = []
    for k in range(16): Q.append(P[k]); Q += mid(P[k], P[(k + 1) % 16], 2)
    if os.path.exists(S + 'm1/out.png') and 'pg' not in src('00'):      # 다리가 비치던 네 곳은 직접 그린 중간 동작으로
        m = cut(S + 'm1/out.png'); z = h / np.median([q[1] for q in m])
        for k, (q, _) in zip((5, 7, 12, 13), m): q = cv2.warpAffine(q, np.float64([[z, 0, CW_ / 2 * (1 - z)], [0, z, BY * (1 - z)]]), (CW_, CH_)).clip(0, 255); a_ = float(np.where(q[..., 3].max(1) > 128)[0][0]); b_ = (U[k] + U[(k + 1) % 16]) / 2; Q[2 * k + 1] = cv2.warpAffine(q, np.float64([[1, 0, 0], [0, (BY - b_) / (BY - a_), BY * (1 - (BY - b_) / (BY - a_))]]), (CW_, CH_))
    np.savez(out, Q=np.uint8(np.clip(Q, 0, 255)), h=h); return Q, h
ADV = np.array([.175, .113, .042, .024, .05, .07, .083, .126] * 2); CUM = np.r_[0, np.cumsum(ADV)]      # op_gait.advance(): 디딘 발이 밀리지 않는 단계마다의 거리(m)
A0, A1 = (1222., 508., 199.), (715., 838., 426.); I0, I1 = 834, 985; FL = 1100.; D0 = np.hypot(1.75 * ((A0[0] - 960) / A0[2] - (A1[0] - 960) / A1[2]), 1.75 * FL * (1 / A0[2] - 1 / A1[2]))
def where(i):      # 낱장 → 기준 장의 발 자리 · 키 · 나아간 거리(땅 위에서 고른 빠르기, 끝에서 조금 늦춤)
    u = np.clip((i - I0) / (I1 - I0), 0, 1); u = u - .10 * max(0, (u - .72) / .28) ** 2 * .5; s = 1 / A0[2] + (1 / A1[2] - 1 / A0[2]) * u; h = 1 / s; X0 = (A0[0] - 960) / A0[2]; X1 = (A1[0] - 960) / A1[2]; x = 960 + (X0 + (X1 - X0) * u) * h; y = A0[1] + (A1[1] - A0[1]) * (h - A0[2]) / (A1[2] - A0[2]); return x, y, h, D0 * u
def phase(d): d = (d + .35) % CUM[-1]; return float(np.interp(d, CUM, np.arange(17)))
C = {}
def comp(i):
    """원본 i 장에서 정면으로 걷던 사람을 지우고 새 걸음을 넣는다 → (그림, 머리 위 자리)"""
    if not C: C['c'] = cv2.imread(S + 'cleanW.png'); z = np.load(S + os.environ.get('WK', 'cmdwalk.npz')); C['Q'], C['h'] = z['Q'], float(z['h'])
    I = F(rd(i)); M = HW(i); c = F(cv2.warpPerspective(C['c'], M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)); m0 = mask(i, full=1); m = cv2.GaussianBlur(F(cv2.dilate(m0, np.ones((9, 9)))) / 255, (0, 0), 7)[..., None]; ring = (cv2.dilate(m0, np.ones((61, 61))) > 0) & (m0 == 0); gain = np.clip((I[ring].mean(0) + 4) / (c[ring].mean(0) + 4), .9, 1.1) if ring.sum() > 500 else 1; I = I * (1 - m) + c * gain * m
    x, y, h, d = where(i); p = phase(d) * 2; a = int(p) % 32; f = C['Q'][(a + (p - int(p) > .5)) % 32]; f = F(f); k = h / C['h']; g = lambda ox, oy: M @ np.float64([[k, 0, x - CW_ / 2 * k + ox], [0, k, y - BY * k + oy], [0, 0, 1]])
    s = cv2.warpPerspective(np.pad(f, ((0, 0), (0, 0), (0, 0))), g(0, 0), (W, H), flags=cv2.INTER_AREA)
    fy, fx = cv2.perspectiveTransform(np.float64([[[x, y]]]), M)[0, 0][::-1]; hs = h * np.sqrt(abs(np.linalg.det(M[:2, :2]))); Y, X = np.mgrid[0:H, 0:W].astype(F)
    sh = np.exp(-(((X - fx) / (hs * .17)) ** 2 + ((Y - fy + hs * .012) / (hs * .036)) ** 2)) * .62; I *= (1 - sh)[..., None]      # 발밑 그늘
    rf = cv2.warpPerspective(f[::-1], M @ np.float64([[k, 0, x - CW_ / 2 * k], [0, k * .9, y - (CH_ - BY) * k * .9 - 2], [0, 0, 1]]), (W, H)); rf = cv2.GaussianBlur(rf, (0, 0), 1 + hs / 90, sigmaY=1 + hs / 40); q = rf[..., 3:] / 255 * (.30 * np.clip(1 - (Y - fy) / (hs * .75), 0, 1))[..., None]; I = I * (1 - q) + rf[..., :3] * .55 * .30 * np.clip(1 - (Y - fy) / (hs * .75), 0, 1)[..., None]      # 젖은 바닥에 비친 모습
    o = I * (1 - s[..., 3:] / 255) + s[..., :3]; top = cv2.perspectiveTransform(np.float64([[[x - .02 * h, y - h * 1.0]]]), M)[0, 0]; return np.uint8(np.clip(o, 0, 255)), top
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'clean': clean()
    if k == 'cut': Q, h = sprites(lambda k: S + (f'w{k}/out.png' if len(sys.argv) < 3 else f'pg{k}.png'), S + ('cmdwalk.npz' if len(sys.argv) < 3 else 'doll.npz')); print('키', h, '길', round(D0, 2), 'm', round(D0 / ((I1 - I0) / 30), 2), 'm/s'); cv2.imwrite(R + 'out/k.jpg', np.vstack([np.hstack([cv2.resize(q[..., :3] + (255 - q[..., 3:]) * F([.35, .3, .3]), (224, 376)) for q in Q[j:j + 8]]) for j in (0, 8, 16, 24)]))
    if k == 'still':
        q = [cv2.resize(comp(int(i))[0], (960, 540), interpolation=cv2.INTER_AREA) for i in sys.argv[2:]]; q += [q[0] * 0] * (len(q) % 2); cv2.imwrite(R + 'out/k.jpg', np.vstack([np.hstack(q[j:j + 2]) for j in range(0, len(q), 2)]), [1, 92])
