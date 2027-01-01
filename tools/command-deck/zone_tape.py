"""28쪽 파이어라인: 노란 바탕 · 검은 글씨 띠를 받침대 사이에 늘어뜨리고 바람에 흔들리게 그린다(8초 되풀이). 글자는 글꼴로 찍어 또렷하다. 무늬는 설명용이며 표준 도안이 아니다."""
import sys, cv2, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/181949613437/scratchpad/z8'); from tape import tex
F = np.float32; T0 = tex(120); TP = 6.2832
class Tape:
    def __init__(s, pts, hh, sag, H, W, wind=1., off=0., seed=0):      # pts = 받침대 꼭대기(x, y), hh = 띠 반 높이(px)
        s.P, s.hh, s.sag, s.H, s.W, s.w, s.off = np.array(pts, float), hh, sag, H, W, wind, off; k = 2.6 * hh / 120; s.k = k; s.T = cv2.resize(T0, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s.r = np.random.RandomState(seed).rand(20) * TP; s.X = np.arange(W, dtype=F)
    def draw(s, o, t, upto=None, shade=1.):
        X, P, hh = s.X, s.P, s.hh; y = np.full(s.W, -999., F); a = np.zeros(s.W, F); sl = np.zeros(s.W, F); w = TP / 8
        for j in range(len(P) - 1):
            (x0, y0), (x1, y1) = P[j], P[j + 1]; m = (X >= x0) & (X <= x1); u = (X[m] - x0) / (x1 - x0); b = 4 * u * (1 - u); g = .62 + .38 * np.sin(w * 2 * t + s.r[j]); A = hh * .42 * s.w * (x1 - x0) / 700
            wv = lambda u: A * g * (np.sin(TP * 1.5 * u - w * 7 * t + s.r[j + 5]) + .55 * np.sin(TP * 3.1 * u - w * 11 * t + s.r[j + 9]) + .25 * np.sin(TP * 6.3 * u - w * 17 * t + s.r[j + 3]))
            y[m] = y0 + (y1 - y0) * u + s.sag * b * (1 + .10 * np.sin(w * 3 * t + s.r[j])) + wv(u) * np.minimum(1, b * 1.6); sl[m] = (wv(u + .004) - wv(u - .004)) / (.008 * (x1 - x0)) * np.minimum(1, b * 1.6); a[m] = 1
        if upto is not None: a *= np.clip((upto - X) / 6, 0, 1)
        tw = np.clip(1 - np.abs(sl) * 1.1, .72, 1); h = hh * tw; Y0, Y1 = int(max(0, y[a > 0].min() - 3 * hh)), int(min(s.H, y[a > 0].max() + 3.4 * hh)); Yg = np.arange(Y0, Y1, dtype=F)[:, None]; v = (Yg - y[None]) / h[None]
        al = np.clip((1 - np.abs(v)) * h[None] + .5, 0, 1) * a[None]; L = np.r_[0, np.cumsum(np.hypot(1, np.diff(np.where(a > 0, y, y[a > 0][0]))))]; u = np.zeros(s.W, F); N = s.T.shape[1]      # 받침대 사이마다 글자 한 벌이 온전히 들어간다(받침대 자리는 빗금)
        for j in range(len(P) - 1):
            m = np.where((X >= P[j, 0]) & (X <= P[j + 1, 0]))[0]
            if len(m): n_ = max(1, round((P[j + 1, 0] - P[j, 0]) / (N * .8))); l0 = L[m[0]] - max(0, X[m[0]] - P[j, 0]); ln = (P[j + 1, 0] - P[j, 0]) * 1.004; u[m] = ((L[m] - l0) / ln * n_ * N + .035 * N) % N
        q = cv2.remap(np.hstack([s.T, s.T[:, :8]]), np.repeat(F(u)[None], len(Yg), 0), F((v + 1) / 2 * (s.T.shape[0] - 1)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        lt = (.86 + 1.5 * sl[None] * s.w - .16 * v) * shade; spec = np.clip(sl[None] * 5 - .55, 0, 1) * .22; q = q * np.clip(lt, .45, 1.25)[..., None] + 255 * spec[..., None] * F([.75, .9, 1])
        sh = cv2.GaussianBlur(al, (0, 0), max(.8, hh * .32)); sh = np.roll(sh, max(1, int(hh * .45)), 0); R = o[Y0:Y1]; R *= (1 - .42 * sh * (1 - al))[..., None]; R *= (1 - al)[..., None]; R += q * al[..., None]; s.y = y; return o
def knot(o, x, y, hh):      # 받침대에 띠가 감긴 자리: 살짝 어두운 주름과 검은 고리
    H, W = o.shape[:2]; r = hh * 1.9; x0, x1, y0, y1 = max(0, int(x - r)), min(W, int(x + r)), max(0, int(y - r)), min(H, int(y + r))
    if x1 <= x0: return
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(F); c = np.clip(hh * .62 - np.abs(gx - x) + .5, 0, 1) * np.clip(hh * 1.18 - np.abs(gy - y) + .5, 0, 1); n = .62 + .5 * np.sqrt(np.clip(1 - ((gx - x) / (hh * .7)) ** 2, 0, 1)); o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - c[..., None]) + F([30, 29, 30]) * n[..., None] * c[..., None]
if __name__ == '__main__':
    S = '/tmp/claude-0/s/181949613437/scratchpad/'; K = 1456 / 1448; I = F(cv2.resize(cv2.imread(S + 'z8/plate.png'), (1456, 1092), interpolation=cv2.INTER_LANCZOS4)); q = []
    for t in (0, 1.3, 3.1):
        o = I.copy(); far = Tape([(x * 1.532 * K, y * 1.532 * K) for x, y in ((420, 268), (520, 268), (619, 268), (701, 265.5), (764, 263), (837, 261), (904, 259), (965, 257))], 4.2, 3, 1092, 1456, .5); far.draw(o, t); T = Tape([(-560, 704), (60 * K, 704), (673 * K, 704), (1388 * K, 704), (2000, 704)], 19, 20, 1092, 1456, 1., 380); T.draw(o, t)
        for x in (60, 673, 1388): knot(o, x * K, 704, 19)
        q.append(o)
    cv2.imwrite(S + 'out/k.jpg', np.vstack([q[0][280:1000], cv2.resize(np.hstack([q[1][600:860, :728], q[2][600:860, 728:]]), (1456, 260))]))
