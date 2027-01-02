"""25쪽 통제선을 28쪽과 같은 파이어라인으로(2027-01-02 사용자 요청): 고깔 · 빗금 띠를 지운 바탕(s25/a)에 검은 차단봉, 그 사이에 tape.py 무늬 띠를 원근에 맞춰 건다. 앞 판 영상의 다른 움직임은 그대로.
  python strat_line.py → s25/o/%04d.jpg · still → s25/st.png"""
import sys, os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from tape import tex
os.chdir('/tmp/claude-0/s/181949613437/scratchpad/'); F = np.float32; W, H = 1456, 1080; TP = 6.2832
T = F(tex(120)); TW = T.shape[1]; T = np.hstack([T, T[:, :8]]); MIP = [cv2.resize(T, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for k in (.30, .23, .19)]
cap = cv2.VideoCapture('med/command-v-strat-b.mp4'); V = []
while 1:
    ok, im = cap.read()
    if not ok: break
    V.append(im)
N = len(V); M = F(np.median(np.stack(V[::max(1, N // 9)]), 0)); C = F(cv2.imread('s25/a/out.png')); Y, X = np.mgrid[0:H, 0:W].astype(F)
q = np.zeros((H, W), np.uint8); cv2.fillPoly(q, [np.int32([(945, 668), (1150, 622), (1215, 604), (1380, 578), (1500, 560), (1500, 760), (1350, 800), (1130, 860), (945, 870)])], 255); A = cv2.GaussianBlur(F(q) / 255, (0, 0), 7)[..., None]
d = np.median((M - C)[(A[..., 0] > .05) & (A[..., 0] < .5)], 0); print('장', N, '색 맞춤', d.round(1)); C = C + d
P = [(1025, 700, 14.5), (1283, 644, 11.), (1413, 613, 8.8), (1560, 580, 7.2)]; SAG = (9, 4, 3); xs = np.arange(W, dtype=F); R_ = np.random.RandomState(2).rand(3, 4) * TP; w = TP / N * 30 / 30
def line(o, i):
    for j in range(3):
        SC = MIP[j]; kk = SC.shape[1] / T.shape[1]; (x0, y0, h0), (x1, y1, h1) = P[j], P[j + 1]; m = (xs >= x0) & (xs <= min(x1, W - 1)); x = xs[m]; u = (x - x0) / (x1 - x0); z0, z1 = 1 / h0, 1 / h1; up = u * h1 / (h0 * (1 - u) + h1 * u); b = 4 * u * (1 - u); a = R_[j]
        wv = lambda v: (.13 * (h0 + h1) / 2) * (np.sin(TP * 1.5 * v - w * 7 * i + a[0]) + .55 * np.sin(TP * 3.1 * v - w * 11 * i + a[1])) * np.minimum(1, 6 * v * (1 - v))
        yc = y0 + (y1 - y0) * u + SAG[j] * b + wv(u); hh = (h0 + (h1 - h0) * u); sl = (wv(u + .01) - wv(u - .01)) / (.02 * (x1 - x0)); t0, t1 = int(yc.min() - 30), int(yc.max() + 34); G = np.arange(t0, t1, dtype=F)[:, None]; v = (G - yc[None]) / hh[None]
        al = np.clip((1 - np.abs(v)) * hh[None] + .5, 0, 1); tu = np.repeat(F((.035 + up * .955) * TW * kk)[None], len(G), 0); q_ = cv2.remap(SC, tu, F((v + 1) / 2 * (SC.shape[0] - 1)), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        q_ = q_ * np.clip(.80 + 2.4 * sl[None] - .14 * v, .5, 1.1)[..., None] * F([.9, .93, 1.]); xa, xb = int(x[0]), int(x[-1]) + 1; r = o[t0:t1, xa:xb]; sh = np.roll(cv2.GaussianBlur(al, (0, 0), 3), 6, 0); r *= (1 - .3 * sh * (1 - al))[..., None]; r *= (1 - al)[..., None]; r += q_ * al[..., None]
    for x, y, h in P[:3]: x0, x1, y0, y1 = int(x - h * .42), int(x + h * .42) + 1, int(y - h * 1.15), int(y + h * 1.15) + 1; g = np.clip(1 - ((X[y0:y1, x0:x1] - x) / (h * .6)) ** 2, 0, 1); o[y0:y1, x0:x1] = F([34, 32, 33]) * (.55 + .8 * g)[..., None]
    return o
def frame(i): o = F(V[i]); o = o * (1 - A) + C * A; k = 4; return np.uint8(np.clip(line(o, i), 0, 255))
if 'still' in sys.argv: a = frame(0); cv2.imwrite('s25/st.png', a); cv2.imwrite('out/k.jpg', np.vstack([a, cv2.resize(a[560:880, 980:1456], (1456, 979), interpolation=3)]), [1, 93])
else:
    os.makedirs('s25/o', exist_ok=True)
    for i in range(N): cv2.imwrite('s25/o/%04d.jpg' % i, frame(i), [1, 97])
