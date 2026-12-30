"""40쪽 돌발의 전기차 불을 22쪽과 같은 결로(2026-12-30): 뿜는 불줄기는 색만 가라앉히고, 옛 불꽃 · 솜 같은 연기 대신 계산한 불 · 연기(town/firesim.py ev → firecut.py evf · evb)를 차 밑 · 차 뒤에 놓는다.
  python3 r91_evfire.py <evf 그림 폴더> <evb 그림 폴더> <나올 폴더> [test]   → s-simev.webp(현장 조각) · s-lens-simev.webp(확대 화면) · s-simevcard.webp(카드)"""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.environ.get('CUT', '.'))
import r20_ev as RV; from r20_ev import *
FD, BD, OUT_ = sys.argv[1:4]; F_ = np.float32
RV.COL = np.array([[88, 12, 0], [206, 66, 10], [250, 132, 28], [255, 190, 78], [255, 228, 150]], F_); RV.FR = [np.zeros((8, 8, 4), F_)] * N      # 옛 불꽃은 쓰지 않는다
def rd(d, i): q = cv2.imread('%s/%03d.png' % (d, (i % N) * 2), -1).astype(F_); a = q[..., 3:] / 255; return np.dstack([q[..., 2::-1] * a, a])
def put(dst, q, M, al=1.):      # q: 640×560 자리 그림(차 폭 방향 100px = 1m, 바닥 y = 556) → 전기차 그림 px 의 affine M → 도화지
    s = 640 / q.shape[1]; A_ = F_([[M[0][0] * s, M[0][1] * s, M[0][2]], [M[1][0] * s, M[1][1] * s, M[1][2]]]); A_[0, 2] += OX; A_[1, 2] += OY; r = cv2.warpAffine(q, A_ * K, (W, H), flags=cv2.INTER_LINEAR) * al; dst[:] = dst * (1 - r[..., 3:]) + r
MN = []
for _i in range(N): _q = cv2.imread(os.environ['MINI'] + '/%03d.png' % (_i * 2), -1).astype(F_); _a = _q[..., 3:] / 255; MN.append(np.dstack([_q[..., 2::-1] * _a, _a]))
def back(o, i): put(o, rd(BD, i), [[1.30, .0, -110], [.02, 1.38, -420]]); put(o, rd(BD, i + 31)[:, ::-1], [[1.05, 0, 60], [0, 1.15, -270]], .75)
def flame(o, i, x, y, w, h, dx=0, dy=-1, al=1.):      # 거실 불꽃 조각(420×420, 밑동 = (210, 408))을 (x, y) 에서 (dx, dy) 쪽으로 세운다
    q = MN[i % N]; s_ = 420 / q.shape[1]; a, b = w / 420 * s_, h / 420 * s_; px, py = 210 / s_, 408 / s_; M = F_([[-dy * a, -dx * b, 0], [dx * a, -dy * b, 0]]); M[0, 2] = x - M[0, 0] * px - M[0, 1] * py + OX; M[1, 2] = y - M[1, 0] * px - M[1, 1] * py + OY; r = cv2.warpAffine(q, M * K, (W, H), flags=cv2.INTER_AREA) * al; o[:] = o * (1 - r[..., 3:]) + r
def front(o, i):
    put(o, rd(BD, i + 13), [[1.0, 0, -70], [.30, .62, -40]], .10); g = np.zeros((H, W), F_)
    for x, y in ((90, 350), (240, 400), (400, 470), (600, 470)): X, Y = A(x, y); yy_, xx_ = np.mgrid[:H, :W].astype(F_); g = np.maximum(g, np.exp(-((xx_ - X) / (150 * K)) ** 2 - ((yy_ - Y) / (62 * K)) ** 2))
    g = g * (.34 + .05 * np.sin(6.283 * i / N * 5))[..., None] if 0 else g * (.34 + .05 * np.sin(6.283 * i / N * 5)); over(o, np.full((H, W, 3), (255, 120, 40), F_), g, 0, 0)      # 바닥에 번지는 불빛
    for n, ((x, y), (dx, dy), L) in enumerate(JET): d = np.hypot(dx, dy * .62 - .10); flame(o, i * 1 + n * 17, x, y, 120, L * (.92 + .10 * np.sin(6.283 * (i / N * 3 + n * .21))), dx / d, (dy * .62 - .10) / d, .95)      # 옆 · 앞으로 뿜는 불
    for x, y, w, h, k in ((70, 338, 150, 190, 44), (175, 372, 210, 250, 0), (305, 418, 190, 210, 21), (600, 462, 170, 170, 9), (490, 482, 190, 210, 37)): flame(o, i + k, x, y, w, h)
def one(i):
    t = i / N; ov = np.zeros((H, W, 4), F_); back(ov, i); keep = ov.copy(); ov = ov * (1 - CA)[..., None]; f = np.zeros((H, W, 4), F_); front(f, i)
    fl = .85 + .15 * np.sin(6.283 * t * 5); g = np.clip((np.mgrid[0:H, 0:W][0] / K - OY - 120) / 330, 0, 1)[..., None] * fl; c = car[..., :3] / 255; c = np.clip(c * F_([.66, .60, .80]) * (1 - .25 * g) + c * F_([1.0, .42, .10]) * g * .62, 0, 1) * 255
    L = BG.copy(); L = L * (1 - keep[..., 3:]) + keep[..., :3]; L = L * (1 - CA[..., None]) + c * CA[..., None]; L = L * (1 - f[..., 3:]) + f[..., :3]
    # 카드: 차까지 한 장, 가장자리는 옅게
    e_ = np.zeros((H, W, 4), F_); e_[..., 3] = cv2.GaussianBlur(sh, (0, 0), 9) * .5; e_ = e_ * (1 - keep[..., 3:]) + keep; c2 = np.clip(car[..., :3] / 255 * F_([.80, .78, .92]) * (1 - .2 * g) + car[..., :3] / 255 * F_([1., .42, .10]) * g * .5, 0, 1) * 255; e_[..., :3] = e_[..., :3] * (1 - CA[..., None]) + c2 * CA[..., None]; e_[..., 3] = e_[..., 3] * (1 - CA) + CA; e_ = e_ * (1 - f[..., 3:]) + f; e_ = e_[LC[1]:LC[3], LC[0]:LC[2]]; h, w = e_.shape[:2]; y, x = np.mgrid[:h, :w].astype(F_); z = np.clip(np.minimum(np.minimum(x / 46, (w - 1 - x) / (30 + 150 * np.clip(1 - y / (h * .5), 0, 1))), np.minimum(y / 170, (h - 1 - y) / 26)), 0, 1); e_ = cv2.resize(e_ * (z * z * (3 - 2 * z))[..., None], (440, 370), interpolation=cv2.INTER_AREA)
    ov = ov * (1 - f[..., 3:]) + f; ed = np.ones((H, W), F_); px = [A(v, 0)[0] for v in PO]; X = np.arange(W, dtype=F_); ed *= 1 - np.clip(np.minimum(X - px[0] + .5, px[1] - X + .5), 0, 1); y, x = np.mgrid[:H, :W].astype(F_); q = np.clip(np.minimum(np.minimum(x, W - 1 - x) / 60, np.minimum(y / 130, (H - 1 - y) / 8)), 0, 1); ov = ov * (ed * q * q * (3 - 2 * q))[..., None]
    un = lambda o: np.dstack([np.where(o[..., 3:] > 1e-3, o[..., :3] / np.maximum(o[..., 3:], 1e-3), 0).clip(0, 255), o[..., 3:] * 255]).clip(0, 255).astype(np.uint8)
    return un(cv2.resize(ov, None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA)), L.clip(0, 255).astype(np.uint8)[LC[1]:LC[3], LC[0]:LC[2]], un(e_)
if __name__ == '__main__':
    T = 'test' in sys.argv
    with ProcessPoolExecutor(3) as P: r = list(P.map(one, [3, 33] if T else range(N)))
    if T:
        z = Image.new('RGB', (1900, 1000), (92, 84, 116))
        for j, (o, l, c) in enumerate(r): o = Image.fromarray(o); z.paste(o, (j * 460, 0), o); z.paste(Image.fromarray(l), (j * 610, 495)); c = Image.fromarray(c); z.paste(c, (940 + j * 450, 60), c)
        z.save(OUT_ + '/test.jpg', quality=90); print(o.size, l.shape)
    else:
        for n, k, ql, aq in (('s-simev', 0, 46, 70), ('s-lens-simev', 1, 62, 100), ('s-simevcard', 2, 54, 80)): f = [Image.fromarray(x[k]) for x in r]; f[0].save('%s/firstin-%s.webp' % (OUT_, n), save_all=True, append_images=f[1:], duration=67, loop=0, quality=ql, alpha_quality=aq, method=4); print(n, f[0].size, os.path.getsize('%s/firstin-%s.webp' % (OUT_, n)) // 1024, 'KB')
