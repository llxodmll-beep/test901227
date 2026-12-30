"""21쪽 운전석 영상(povgo)의 지붕 너머 연기를 계산한 연기로(2026-12-31 사용자 요청 「21쪽이랑 40쪽 드론 화면 불도 같은 결로 맞춰줘」).
영상을 처음부터 다시 그리지 않고, r24_pov.py 의 길 · 집을 검은 하늘 / 흰 하늘로 두 번 그려 「하늘이 보이는 자리」를 구한 뒤 그 자리에서만 옛 연기를 빼고 새 연기를 넣는다 — 집 · 나무 · 전봇대 · 차 뒤로 가려지는 모양이 그대로 남는다.
쓰는 법: PLUME=<firecut.py win 그림 폴더(60장)> python3 r94_povsmoke.py <나올 폴더> [장 …]   → 00000.png …(320장). 묶기: town/sim/join.sh"""
import sys, os, glob; A_ = sys.argv; os.environ.setdefault('CARDIR', '/nonexistent'); sys.argv = ['x']; HERE_ = os.path.dirname(os.path.abspath(__file__)); __file__ = HERE_ + '/r24_pov.py'
src = open(__file__, encoding='utf-8').read(); exec(src[:src.rindex("if __name__ == '__main__':")]); sys.argv = A_; cv2.setNumThreads(1)
SRCV = M + 'v-povgo-f.mp4'; PF = sorted(glob.glob(os.environ['PLUME'] + '/*.png')); CYC = 2      # 한 바퀴(10.7초)에 연기 되풀이 두 번 — 멀리 있는 큰 연기는 느리게 움직인다
def plume(u):
    u = u % len(PF); i = int(u); f = u - i; g = lambda k: cv2.imread(PF[k % len(PF)], -1).astype(np.float32); p, q = g(i), g(i + 1); r = lambda a: np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]]); a = r(p) * (1 - f) + r(q) * f; h = int(a.shape[0] * .82); a = a[:h]      # 창 속 불은 집에 가려 안 보인다
    y = np.arange(h)[:, None, None] / h; al = a[..., 3:] / 255; return np.dstack([a[..., :3] / np.maximum(al, 1e-3), al * np.clip((1 - y) / .06, 0, 1)]).astype(np.float32)
def skynew(fr):
    """하늘 + 계산한 연기(누운 것을 세우고 짙게) + 밑동의 불빛"""
    c = plume((fr % N1) / N1 * CYC * len(PF)); h, w = c.shape[:2]; al = (1 - (1 - np.clip(c[..., 3:], 0, 1)) ** 2.6) * .97; yy = np.arange(h)[:, None, None] / h; t = 2 * np.pi * fr / N1; fl = 1 + .10 * np.sin(t * 24) + .07 * np.sin(t * 41 + 1) + .05 * np.sin(t * 67 + 2); far = np.clip((.62 - yy) / .62, 0, 1)
    c = c[..., :3]; g_ = c.mean(2, keepdims=True); m_ = cv2.GaussianBlur(np.dstack([g_ * al, al]), (0, 0), 26); m_ = m_[..., :1] / np.maximum(m_[..., 1:], 1e-3); c = np.clip(41 + (g_ - m_) * 2.9 + (m_ - 60) * .5, 13, 118) * np.float32([1.05, .97, .99]); al = al * np.clip(np.minimum(np.arange(w), w - 1 - np.arange(w)) / 90, 0, 1)[None, :, None]; c = c * (1 - .06 - .20 * far) + np.float32([104, 54, 70]) * (.06 + .20 * far); c = c + np.float32([8, 66, 170]) * (np.clip((yy - .46) / .54, 0, 1) ** 1.5 * 1.15 * fl)      # 위로 갈수록 저녁빛에 섞이고, 아래쪽은 불빛을 받는다
    s = 480 / h; X, Y = VP['pov1'][0] + 96, VP['pov1'][1] - 36; o = SKY['pov1'][:HV].astype(np.float32); g = np.exp(-(((gx - X - 40) / 140) ** 2 + ((gy - Y - 10) / 92) ** 2)) * 1.05 * fl; o = o + np.dstack([g * 6, g * 62, g * 150])
    p = np.dstack([c * al, al]).astype(np.float32); k = .46; L = cv2.warpAffine(p, np.float32([[s, k * s, X - 55 * s - k * h * s], [0, s, Y - h * s]]), (W, HV), flags=cv2.INTER_CUBIC).clip(0, None); a = L[..., 3:].clip(0, 1); return o * (1 - a) + L[..., :3]
_c = {}
def chain(s0f, fr):
    """r24 go() 와 같은 카메라 흔들림 · 끌림으로 하늘만 바꿔 그린다(길바닥 · 차는 하늘과 무관)"""
    f_ = fr % N1; ph = 2 * np.pi * f_ / N1; ox, oy = 1.8 * np.sin(ph * 4), 1.6 * np.sin(ph * 9) + .5 * np.sin(ph * 17); s0 = R(s0f.astype(np.float32), gx - ox * .5, gy - oy); tot = 0
    for q in range(4):
        d = V * f_ + V * .55 * q / 4; i = int(d / LEN); at = lambda j: ROAD3[j % 4]; new = np.clip((d / LEN - i) / .6, 0, 1); new = new * new * (3 - 2 * new); o, z, _ = layer(at(i), d - i * LEN, ox, oy, f_, s0)
        for j in range(i + 1, i + 6): dj = d - j * LEN; o2, _, g_ = layer(at(j), dj, ox, oy, f_, s0); seam = np.where(g_, 1.03, 1.63) - dj; w = np.clip((z - seam) / (np.where(g_, .22, .012) * np.maximum(seam, 1)), 0, 1)[..., None] * (new if j == i + 5 else 1); o = o * (1 - w) + o2 * w
        tot = tot + o / 4
    return tot
def job2(a):
    fr, im = a; S0 = SKY['pov1'][:HV].astype(np.float32); old = skyfx(S0, fr, N1, 1.).astype(np.float32); new = skynew(fr); A = chain(old, fr); B = chain(new, fr); d = (B - A) * GL[:HV]; f = im[:HV].astype(np.float32); ref = A * GL[:HV]      # 차 안 틀(GL)에 가려지는 몫까지
    car = np.abs(cv2.GaussianBlur(f - ref - (cv2.GaussianBlur(f - ref, (0, 0), 25)), (0, 0), 2)).max(2); keep = 1 - cv2.GaussianBlur(cv2.dilate((car > 26).astype(np.float32), np.ones((9, 9))), (0, 0), 2)      # 앞을 지나는 차
    if os.environ.get('NOCAR'): keep = 1
    else: keep = keep[..., None]
    o = im.copy(); o[:HV] = (f + d * keep).clip(0, 255).round().astype(np.uint8); return fr, o
if __name__ == '__main__':
    O = sys.argv[1]; os.makedirs(O, exist_ok=True); S = set(int(v) for v in sys.argv[2:]) or set(range(N1)); v = cv2.VideoCapture(SRCV)
    def it():
        for i in range(N1):
            ok, a = v.read()
            if ok and i in S: yield i, a
    with mp.Pool(int(os.environ.get('P', 3))) as po:
        for f, a in po.imap(job2, it(), 1): cv2.imwrite('%s/%05d.png' % (O, f), a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
