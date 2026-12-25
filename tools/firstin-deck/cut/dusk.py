# 현장 그림을 해 질 녘으로 — 2026-12-25 사용자 요청 "현장 장면 전체를 해 질 녘으로 바꿔줘"
#   python3 tools/firstin-deck/cut/dusk.py <fill_bg.py 결과 폴더(R.npz)>   → taestep/media/ 에 같은 이름 + '-d' 로 저장(낮 그림은 그대로 둔다)
# 모든 그림이 같은 창에 불을 켠다: 빈 거리 그림에서 켤 창을 한 번 고르고, 그림마다 좌표를 옮겨 그 자리의 유리만 켠다(사람 · 차에 가린 곳은 뺀다)
import cv2, numpy as np, sys
M = 'taestep/media/firstin-'; IN = sys.argv[1]; Y0 = 205; I3 = lambda k, x, y: np.float64([[k, 0, x], [0, k, y]])
ST = np.load(IN + '/R.npz')['street']; SH, SW = ST.shape[:2]
soft = lambda q, s: cv2.GaussianBlur(q.astype(np.float32), (0, 0), s)[..., None]
def glass(a):
    h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); return ((h[..., 0] > 86) & (h[..., 0] < 112) & (h[..., 1] > 62) & (h[..., 2] > 40) & (h[..., 2] < 195)).astype(np.uint8)
def pick():
    q = cv2.morphologyEx(cv2.morphologyEx(glass(ST), cv2.MORPH_CLOSE, np.ones((9, 9))), cv2.MORPH_OPEN, np.ones((9, 9))); k, lab, st, _ = cv2.connectedComponentsWithStats(q); rng = np.random.default_rng(11); L = np.zeros(ST.shape[:2], np.uint8); n = 0
    for x, y, w, h, ar in st[1:]:
        cx, cy = x + w / 2, y + h / 2 - Y0; ours = 985 < cx < 1600 and 30 < cy < 760
        ok = 330 < ar < 9000 and .3 < w / h < 4 and ar / (w * h) > .5
        if ours: ok = ok and ((1080 < cx < 1330 and 520 < cy < 620) or (1380 < cx and 600 < cy))          # 불난 건물은 2층 왼쪽 · 1층 오른쪽만
        else: ok = ok and rng.random() < .5
        if ok: L[y:y + h, x:x + w] = 1; n += 1
    # 주차된 차(창 유리와 색이 같다)
    for x0, y0, x1, y1 in [(1390, 990, 1640, 1140), (1770, 880, 2060, 1060), (2080, 180, 2260, 300), (2360, 270, 2560, 400), (560, 380, 780, 570)]: L[Y0 + y0:Y0 + y1, x0:x1] = 0
    print('켜는 창', n); return L
LIT = pick(); GR = np.float32([.87, .64, .62])
def grade(a, k=1.): a = a.astype(np.float32) / 255; g = a.mean(2, keepdims=True); return np.clip((a * .8 + g * .2) ** 1.12 * GR * k, 0, 1)
def dusk(a, A, fires=(), keep=None, off=None):
    """a 그림, A = 도화지(빈 거리) 좌표 → 그림 좌표, fires = [(x, y, 반지름)] 그림 좌표, keep = 밝게 둘 곳(0~1)"""
    H, W = a.shape[:2]; f = a.astype(np.float32) / 255; d = grade(a); k = A[0, 0]
    base = cv2.warpAffine(ST, A, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); box = cv2.warpAffine(LIT, A, (W, H), flags=cv2.INTER_NEAREST)
    if off: box[off[1]:off[3], off[0]:off[2]] = 0          # 불이 꺼진 뒤의 건물은 창도 꺼 둔다
    same = np.abs(cv2.GaussianBlur(base, (0, 0), 5).astype(np.float32) - cv2.GaussianBlur(a, (0, 0), 5)).max(2) < 34
    q = glass(a) & box & cv2.morphologyEx(same.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); q = cv2.morphologyEx(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5))), cv2.MORPH_OPEN, np.ones((5, 5)))
    g = f.mean(2, keepdims=True); m = soft(q, .9); d = d * (1 - m) + np.float32([.40, .76, 1.]) * (.70 + .55 * g) * m; d += soft(q, 15 * k) * np.float32([.07, .19, .30])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); hs = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    for x, y, r in fires:
        z = np.exp(-(((xx - x) / (r * 3.6)) ** 2 + ((yy - y) / (r * 2.8)) ** 2))[..., None]; d += f * z * np.float32([.02, .15, .34])
        o = (hs[..., 0] < 26) & (hs[..., 1] > 165) & (hs[..., 2] > 190) & (np.abs(xx - x) < r * 1.1) & (np.abs(yy - y) < r * .8); m = soft(o, 1.4 * k); d = d * (1 - m) + f * m
    lamp = ((hs[..., 0] < 4) | (hs[..., 0] > 173)) & (hs[..., 1] > 120) & (hs[..., 2] > 235)                # 켜진 경광등은 밝게
    m = soft(cv2.dilate(lamp.astype(np.uint8), np.ones((3, 3))), 1.5); d = d * (1 - m * .8) + f * m * .8
    if keep is not None: d = d * (1 - keep) + np.clip(f * np.float32([.90, .97, 1.0]), 0, 1) * keep
    return (d.clip(0, 1) * 255).astype(np.uint8)
rd = lambda n: cv2.imread(M + 'g-%s.jpg' % n)
def wr(n, a, q=88): cv2.imwrite(M + 'g-%s-d.jpg' % n, a, [1, q])
if __name__ == '__main__':
    N = I3(1, 0, -(Y0 - 5)); F = lambda A, k: [(A[0, 0] * 1240 + A[0, 2], A[1, 1] * (450 + Y0) + A[1, 2], 88 * k)]      # 불난 3층 창(예전 좌표 1240, 450)
    out = {}
    for n in ('cmd', 'entry', 'street', 'handover', 'arrive2', 'rescue', 'after'):
        d = out[n] = dusk(rd(n + '-n'), N, [] if n in ('after', 'rescue') else F(N, 1), off=(985, 30, 1600, 770) if n == 'after' else None); wr(n + '-n', d)
        if n in ('cmd', 'entry', 'handover'): wr(n, d[5:1085, :1920])                                          # 해설 장의 확대 그림(예전 좌표 그대로)
    kw = 2500 / (SW - 290); NW = I3(kw, -290 * kw, 0)
    for n in ('cmd0', 'entry', 'deploy', 'assign', 'request'): wr(n + '-nw', dusk(rd(n + '-nw'), NW, F(NW, kw)))
    kf = .683 * 1672 / 1920; WF = I3(kf, -79 * 1672 / 1920, 87 * 1672 / 1920 - kf * Y0)
    for n in ('cmd', 'entry', 'street'): wr(n + '-w-f', dusk(rd(n + '-w-f'), WF, F(WF, kf)))
    QK = 1.2516; R2 = I3(QK, -1386 * QK, -(40 + Y0) * QK)
    for n in ('road2', 'enroute2'): wr(n, dusk(rd(n), R2))
    t = cv2.imread(M + 'g-road2-top.png', -1); cv2.imwrite(M + 'g-road2-top-d.png', np.dstack([cv2.imread(M + 'g-road2-d.jpg')[:, :1920], t[..., 3]]))
    # 단면: 방 안은 조명이 켜져 있어 밝게, 바깥만 저녁
    c = rd('cutz2-n'); g = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(g, [np.int32([(778, 122), (1613, 58), (1613, 962), (1470, 1000), (1400, 1035), (782, 1082)])], 1)
    Z = np.float64([[1.8011, 0, -1240.6], [0, 1.8011, -277.0 + Y0 - 1.8011 * Y0 - (Y0 - 5)]]); wr('cutz2-n', dusk(c, Z, keep=soft(g, 1.2)))
    # 표지 · 드론 화면 · 평가실 화면(빈 거리 좌표가 아닌 그림)
    def sky(a, d, low, smoke, fade=None):                                                                                     # 빈 하늘 → 저녁 하늘
        hs = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); q = ((hs[..., 0] > 95) & (hs[..., 0] < 128) & (hs[..., 1] > 12) & (hs[..., 2] > 200)).astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((5, 5))))
        q = np.isin(lab, [i for i in range(1, k) if st[i, 4] > 1500]).astype(np.uint8); H, W = q.shape; t = np.clip(np.arange(H) / low, 0, 1)[:, None, None]
        s = np.float32([92, 52, 44]) * (1 - t) + np.float32([120, 128, 214]) * t ** 1.6 + np.float32([60, 40, 60]) * (t * (1 - t)); m = soft(q, 1.2)
        if fade: m = soft(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25))), 1.2) * np.clip((fade[1] - np.arange(H)) / (fade[1] - fade[0]), 0, 1)[:, None, None] ** 1.3
        d = d * (1 - m) + s * m; p = np.zeros((H, W), np.uint8); cv2.fillPoly(p, [np.int32(smoke)], 1); p = soft(p, 1.5)      # 하늘에 걸친 연기: 밝기로 비침 정도를 구해 저녁 하늘 위에 다시 얹는다
        al = np.clip((238 - a.max(2, keepdims=True).astype(np.float32)) / 150, 0, 1); d = d * (1 - p) + (s * (1 - al) + np.float32([52, 46, 48]) * al) * p
        return (d + np.random.default_rng(1).normal(0, 1.2, d.shape)).clip(0, 255).astype(np.uint8)
    FAR = I3(1, -9000, 0); a = rd('roof-r'); wr('roof-r', sky(a, dusk(a, FAR, [(425, 655, 90)]), 700, [(655, 118), (893, 288), (1000, 270), (1000, 0), (560, 0), (560, 100)]))
    q = rd('qa'); d = dusk(q, FAR, [(980, 320, 40), (1440, 262, 40)]); g = np.zeros(q.shape[:2], np.uint8)
    for p in ([(826, 280), (1272, 246), (1272, 506), (824, 536)], [(1292, 242), (1696, 200), (1696, 462), (1292, 498)]): cv2.fillPoly(g, [np.int32(p)], 1)
    q2 = (q * (1 - soft(g, 1)) + d * soft(g, 1)).astype(np.uint8); wr('qa', q2)
    a = rd('front'); sh = np.clip((np.arange(1920) - 420) / 620, 0, 1)[None, :, None] * .5 + .5; low = np.clip((np.arange(1080) - 520) / 160, 0, 1)[:, None, None]
    wr('front', (1 - low * (1 - sh)) * sky(a, dusk(a, FAR, [(1250, 335, 95)]), 760, [(1120, 0), (1120, 34), (1624, 70), (1700, 60), (1800, 0)], fade=(560, 790)))
    # 바깥에 서는 조각들(사람은 조금 밝게)
    for n, k in (('cmdr', 1.22), ('cmdr2', 1.22), ('ff3', 1.22), ('ffs3', 1.22), ('ff4', 1.22), ('pilot', 1.22), ('pump-b', 1.06), ('tank-b', 1.06), ('van', 1.06)):
        s = cv2.imread(M + 's-%s.png' % n, -1); f = s[..., :3].astype(np.float32); hs = cv2.cvtColor(s[..., :3], cv2.COLOR_BGR2HSV); m = soft(((hs[..., 0] < 4) | (hs[..., 0] > 173)) & (hs[..., 1] > 120) & (hs[..., 2] > 235), 1.2) if k < 1.1 else 0
        d = grade(s[..., :3], k) * 255; o = np.dstack([(d * (1 - m) + f * m).clip(0, 255).astype(np.uint8), s[..., 3]])
        if k < 1.1: o = cv2.copyMakeBorder(o, 150, 150, 150, 150, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))      # 차는 경광등 빛이 번질 여백을 둔다
        cv2.imwrite(M + 's-%s-%s.png' % (n, 'dl' if k < 1.1 else 'd'), o)
